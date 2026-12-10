"""실행 전 채팅 설정 관측과 기존 상태의 손실 없는 이행 검사."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import notifier
from notifier import Watcher


def meta(sid='s1', **extra):
    return {'type': 'session_meta', 'payload': {'id': sid, **extra}}


def context(model='A', effort='medium', timestamp=None, **extra):
    return {'type': 'turn_context', 'timestamp': timestamp,
            'payload': {'model': model, 'effort': effort, **extra}}


def settings(model='A', effort='medium', sid='s1', timestamp=None, **extra):
    return {'type': 'event_msg', 'timestamp': timestamp,
            'payload': {'type': 'thread_settings_applied', 'thread_id': sid,
                        'thread_settings': {'model': model, 'reasoning_effort': effort, **extra}}}


class SelectionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.sessions = self.root / 'sessions'
        self.sessions.mkdir()
        self.work = self.root / 'work'
        self.sent = []
        self.w = Watcher(self.sessions, self.work, self.sent.append)

    def write(self, rows, name='one.jsonl', mode='ab'):
        path = self.sessions / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open(mode) as handle:
            for row in rows:
                handle.write((json.dumps(row, ensure_ascii=False) + '\n').encode('utf-8'))
        return path

    def baseline(self):
        self.write([meta(), settings(), context()])
        self.assertEqual(self.w.poll(), [])

    def test_model_selection_emits_without_turn_and_preserves_source_time(self):
        self.baseline()
        self.write([settings('B', timestamp='2026-10-25T00:00:01Z')])
        self.w.poll()
        self.assertEqual(len(self.sent), 1)
        event = self.sent[0]
        self.assertEqual(event['kind'], 'settings')
        self.assertEqual(event['target'], 's1')
        self.assertEqual(event['before'], {'model': 'A', 'effort': 'medium'})
        self.assertEqual(event['after'], {'model': 'B', 'effort': 'medium'})
        self.assertEqual(event['source_time'], '2026-10-25T00:00:01Z')
        self.assertIn('thread_settings_applied', event['evidence'])
        self.assertNotIn('사용자가 선택', event['reason'])

    def test_effort_selection_emits_without_turn(self):
        self.baseline()
        self.write([settings(effort='xhigh')])
        self.w.poll()
        self.assertEqual([e['after'] for e in self.sent], [{'model': 'A', 'effort': 'xhigh'}])

    def test_combined_selection_repeat_restart_and_same_turn_emit_once(self):
        self.baseline()
        self.write([settings('B', 'high'), settings('B', 'high')])
        self.w.poll()
        self.w = Watcher(self.sessions, self.work, self.sent.append)
        self.write([context('B', 'high'), settings('B', 'high')])
        self.w.poll()
        self.assertEqual([(e['kind'], e['after']) for e in self.sent],
                         [('settings', {'model': 'B', 'effort': 'high'})])

    def test_actual_runtime_difference_and_repeated_selection_keep_distinct_baselines(self):
        self.baseline()
        self.write([settings('B'), context('C'), settings('B'), settings('D')])
        self.w.poll()
        self.assertEqual([(e['kind'], e['before']['model'], e['after']['model']) for e in self.sent],
                         [('settings', 'A', 'B'), ('observed', 'B', 'C'), ('settings', 'B', 'D')])
        self.assertEqual(self.sent[1]['reason'], '확인 불가')

    def test_inherited_parent_and_wrong_thread_settings_are_not_child_changes(self):
        self.w.poll()
        self.write([meta('child', parent_thread_id='parent'), meta('parent'),
                    settings('parent-model', sid='parent'), settings('wrong', sid='other'),
                    settings('child-model', sid='child')])
        self.w.poll()
        self.assertEqual([(e['target'], e['after']['model']) for e in self.sent], [('child', 'child-model')])

    def test_invalid_settings_fields_never_replace_the_valid_selection(self):
        self.baseline()
        self.write([settings(''), settings(None), settings('B', {'bad': True}),
                    {'type': 'event_msg', 'payload': {'type': 'thread_settings_applied',
                     'thread_id': 's1', 'thread_settings': []}}, settings('B')])
        self.w.poll()
        self.assertEqual([(e['before']['model'], e['after']['model']) for e in self.sent], [('A', 'B')])

    def test_settings_partial_utf8_and_lf_wait_for_the_complete_record(self):
        self.baseline()
        row = (json.dumps(settings('모델\u0085이름'), ensure_ascii=False) + '\n').encode('utf-8')
        with (self.sessions / 'one.jsonl').open('ab') as handle:
            handle.write(row[:-3])
        self.w.poll()
        self.assertEqual(self.sent, [])
        with (self.sessions / 'one.jsonl').open('ab') as handle:
            handle.write(row[-3:])
        self.w.poll()
        self.assertEqual(self.sent[0]['after']['model'], '모델\u0085이름')

    def test_timestamped_settings_rotation_copy_does_not_repeat_transitions(self):
        self.w.poll()
        rows = [meta(), settings(timestamp='2026-10-25T00:00:00Z'),
                settings('B', timestamp='2026-10-25T00:00:01Z')]
        self.write(rows)
        self.w.poll()
        self.write(rows, name='copy.jsonl')
        self.w.poll()
        self.assertEqual([e['after']['model'] for e in self.sent], ['A', 'B'])

    def test_first_child_setting_keeps_exact_assignment_reason_and_setting_evidence(self):
        self.w.poll()
        self.write([meta('parent'),
                    {'type': 'response_item', 'payload': {'type': 'message', 'role': 'assistant',
                     'phase': 'commentary', 'content': [{'type': 'output_text', 'text': '오류 경계를 검증하기 위한 배정입니다.'}]}},
                    {'type': 'response_item', 'payload': {'type': 'function_call', 'name': 'spawn_agent',
                     'call_id': 'exact', 'arguments': json.dumps({'task_name': 'deep', 'model': 'A', 'reasoning_effort': 'medium'})}},
                    {'type': 'response_item', 'payload': {'type': 'function_call_output', 'call_id': 'exact',
                     'output': '{"task_name":"/root/deep"}'}}], name='parent.jsonl')
        self.write([meta('child', parent_thread_id='parent', agent_path='/root/deep', agent_role='deep'),
                    settings(sid='child'), {'type': 'event_msg', 'payload': {'type': 'task_started', 'turn_id': 't'}},
                    context(turn_id='t')], name='child.jsonl')
        self.w.poll()
        event = next(e for e in self.sent if e['target'] == 'child')
        self.assertEqual(event['reason_call_id'], 'exact')
        self.assertEqual(event['kind'], 'settings')
        self.assertEqual(event['role'], 'deep')
        self.assertIn('thread_settings_applied', event['configuration_evidence'])
        self.assertEqual(sum(e['target'] == 'child' for e in self.sent), 1)

    def test_changed_setting_cannot_take_a_stale_first_assignment_reason(self):
        self.write([meta('child', parent_thread_id='parent', agent_path='/root/deep'), settings(sid='child')])
        self.w.poll()
        self.w.state['reasons']['parent|/root/deep'] = {'text': '이전 배정 이유', 'call_id': 'old', 'model': 'B'}
        self.write([settings('B', sid='child')])
        self.w.poll()
        self.assertEqual(self.sent[0]['kind'], 'settings')
        self.assertNotEqual(self.sent[0]['reason'], '이전 배정 이유')
        self.assertNotIn('reason_call_id', self.sent[0])

    def test_active_collaboration_mode_selection_takes_precedence(self):
        self.baseline()
        self.write([settings('A', collaboration_mode={'mode': 'plan', 'settings': {
            'model': 'B', 'reasoning_effort': 'high', 'developer_instructions': '출력 금지'}})])
        self.w.poll()
        self.assertEqual([e['after'] for e in self.sent], [{'model': 'B', 'effort': 'high'}])
        self.assertNotIn('출력 금지', json.dumps(self.sent, ensure_ascii=False))

    def legacy_state(self, rows, *, pending=None):
        path = self.write(rows)
        stat = path.stat()
        seen = hashlib.sha256(json.dumps(['s1', '2026-10-25T00:00:00Z', None,
            {'model': 'A', 'effort': 'medium'}], sort_keys=True).encode('utf-8')).hexdigest()
        state = {'schema_version': 2, 'initialized': True,
                 'files': {str(path): {'offset': stat.st_size, 'baseline_end': 0,
                    'identity': [stat.st_dev, stat.st_ino], 'expected_sid': None,
                    'sid': 's1', 'owner_active': True, 'child': False, 'role': 'main', 'turns': []}},
                 'models': {'s1': {'model': 'A', 'effort': 'medium'}}, 'declarations': {},
                 'pending': pending or [], 'seen': [seen], 'reasons': {}}
        raw = json.dumps(state, ensure_ascii=False, indent=1).encode('utf-8')
        self.work.mkdir(exist_ok=True)
        (self.work / 'state.json').write_bytes(raw)
        self.w = Watcher(self.sessions, self.work, self.sent.append)
        return raw, seen

    def test_state2_replay_uses_consumed_selection_for_first_return_change_and_keeps_backup(self):
        raw, seen = self.legacy_state([meta(), context(timestamp='2026-10-25T00:00:00Z'), settings('B')])
        self.write([settings('A')])
        self.w.poll()
        self.assertEqual([(e['before']['model'], e['after']['model']) for e in self.sent], [('B', 'A')])
        self.assertIn(seen, self.w.state['seen'])
        backups = list(self.work.glob('state.before-settings-v3-*.json'))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_bytes(), raw)
        self.assertEqual(self.w.state['schema_version'], 3)

    def test_state2_baseline_replay_does_not_let_seen_skip_the_later_runtime(self):
        self.legacy_state([meta(), settings('B'), context(timestamp='2026-10-25T00:00:00Z')])
        self.w.poll()
        self.write([context()])
        self.w.poll()
        self.assertEqual(self.sent, [])
        self.assertEqual(self.w.state['models']['s1']['model'], 'A')
        self.assertEqual(self.w.state['settings']['s1']['model'], 'B')

    def test_state2_replay_restarts_in_chunks_without_baselining_the_new_append(self):
        self.legacy_state([meta(), *[context() for _ in range(5)], settings('B')])
        with patch.object(notifier, 'READ_BYTES', 100):
            self.w.poll()
            self.write([settings('A')])
            self.w = Watcher(self.sessions, self.work, self.sent.append)
            for _ in range(12):
                self.w.poll()
        self.assertEqual([(e['before']['model'], e['after']['model']) for e in self.sent], [('B', 'A')])
        self.assertEqual(len(list(self.work.glob('state.before-settings-v3-*.json'))), 1)

    def test_state2_replay_preserves_pending_and_history(self):
        old = {'id': 'old-pending', 'target': 'other', 'kind': 'declared', 'before': None,
               'after': {'model': 'old'}, 'reason': '기존 명시 이유', 'evidence': '기존 기록'}
        self.legacy_state([meta(), context(), settings('B')], pending=[old])
        history = b'{"id":"already-delivered"}\n'
        (self.work / 'history.jsonl').write_bytes(history)
        self.w.poll()
        self.assertEqual([e['id'] for e in self.sent], ['old-pending'])
        self.assertTrue((self.work / 'history.jsonl').read_bytes().startswith(history))

    def test_state2_truncated_source_is_not_replayed_on_every_poll(self):
        self.legacy_state([meta(), *[context() for _ in range(20)], settings('old')])
        self.write([meta(), settings('B'), settings('C')], mode='wb')
        self.w.poll()
        self.w.poll()
        self.assertEqual([e['after']['model'] for e in self.sent], ['B', 'C'])

    def test_multiple_days_and_projects_keep_exact_targets_and_source_order(self):
        self.w.poll()
        for index in (3, 2, 1):
            self.write([meta('s' + str(index)), settings('M' + str(index), sid='s' + str(index),
                        timestamp='2026-10-25T00:00:0' + str(index) + 'Z')],
                       name=f'2026/10/{index:02}/project-{index}.jsonl')
        self.w.poll()
        self.assertEqual([e['target'] for e in self.sent], ['s1', 's2', 's3'])


class SelectionPresentationTests(unittest.TestCase):
    def test_selection_and_runtime_have_distinct_user_visible_evidence(self):
        from app import event_kind, event_description
        event = {'kind': 'settings', 'target': 's', 'before': {'model': 'A'},
                 'after': {'model': 'B'}, 'configuration_evidence': '설정 기록; 실행 인증 아님'}
        self.assertIn('선택 설정', event_kind(event))
        self.assertIn('설정 기록; 실행 인증 아님', event_description(event))
        self.assertNotEqual(event_kind(event), event_kind({**event, 'kind': 'observed'}))

    def test_real_monitor_detects_appended_selection_without_two_second_wait(self):
        from qt_test_support import wait_qt
        from PySide6.QtWidgets import QApplication
        from app import Monitor
        qt = QApplication.instance() or QApplication([])
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            sessions = root / 'sessions'
            sessions.mkdir()
            path = sessions / 'one.jsonl'
            path.write_text(''.join(json.dumps(row) + '\n' for row in [meta(), settings(), context()]), encoding='utf-8')
            worker = Monitor(sessions, root / 'data')
            statuses, events = [], []
            worker.status.connect(statuses.append)
            worker.notification.connect(events.append)
            worker.start()
            try:
                deadline = time.monotonic() + 2
                while not statuses and time.monotonic() < deadline:
                    wait_qt(10)
                self.assertTrue(statuses)
                with path.open('a', encoding='utf-8') as handle:
                    handle.write(json.dumps(settings('B')) + '\n')
                deadline = time.monotonic() + 0.9
                while not events and time.monotonic() < deadline:
                    wait_qt(10)
                self.assertEqual([e['after']['model'] for e in events], ['B'])
            finally:
                worker.requestInterruption()
                self.assertTrue(worker.wait(2000))

    def test_partial_baseline_reports_preparation_instead_of_completed_monitoring(self):
        from qt_test_support import wait_qt
        from PySide6.QtWidgets import QApplication
        from app import Monitor
        qt = QApplication.instance() or QApplication([])
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            sessions = root / 'sessions'
            sessions.mkdir()
            (sessions / 'large.jsonl').write_text(''.join(json.dumps(row) + '\n'
                for row in [meta(), *[context() for _ in range(10)]]), encoding='utf-8')
            worker = Monitor(sessions, root / 'data')
            statuses = []
            worker.status.connect(statuses.append)
            with patch.object(notifier, 'READ_BYTES', 30):
                worker.start()
                try:
                    deadline = time.monotonic() + 2
                    while not statuses and time.monotonic() < deadline:
                        wait_qt(10)
                    self.assertTrue(statuses)
                    self.assertEqual(statuses[0]['state'], '기준선 준비 중')
                    self.assertGreater(statuses[0]['baseline_remaining_bytes'], 0)
                finally:
                    worker.requestInterruption()
                    self.assertTrue(worker.wait(2000))


if __name__ == '__main__':
    unittest.main()
