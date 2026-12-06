"""실제 파일을 통한 감시 동작 검사."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from notifier import Watcher


def meta(sid='s1', **extra):
    return {'type': 'session_meta', 'payload': {'id': sid, **extra}}


def context(model='gpt-6.1-sol', effort='medium', **extra):
    return {'type': 'turn_context', 'payload': {'model': model, 'effort': effort, **extra}}


class WatchTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.sessions = self.root / 'sessions'
        self.sessions.mkdir()
        self.work = self.root / 'work'
        self.sent = []
        self.w = Watcher(self.sessions, self.work, self.sent.append)

    def write(self, records, name='one.jsonl', mode='ab'):
        with (self.sessions / name).open(mode) as handle:
            for record in records:
                handle.write((json.dumps(record, ensure_ascii=False) + '\n').encode('utf-8'))

    def baseline(self):
        self.write([meta(), context()])
        self.assertEqual(self.w.poll(), [])

    def test_model_change(self):
        self.baseline()
        self.write([context('gpt-6-astra')])
        self.w.poll()
        self.assertEqual(len(self.sent), 1)
        self.assertEqual(self.sent[0]['before']['model'], 'gpt-6.1-sol')
        self.assertEqual(self.sent[0]['after']['model'], 'gpt-6-astra')

    def test_effort_change_and_no_duplicate(self):
        self.baseline()
        self.write([context(effort='high'), context(effort='high')])
        self.w.poll()
        self.assertEqual(len(self.sent), 1)
        self.assertEqual(self.sent[0]['after']['effort'], 'high')

    def test_new_session_first_assignment(self):
        self.w.poll()
        self.write([meta(), context()])
        self.w.poll()
        self.assertIsNone(self.sent[0]['before'])

    def test_restart_no_duplicate(self):
        self.baseline()
        self.write([context(effort='high')])
        self.w.poll()
        Watcher(self.sessions, self.work, self.sent.append).poll()
        self.assertEqual(len(self.sent), 1)

    def test_partial_utf8_and_lf(self):
        self.baseline()
        raw = (json.dumps(context('모델\u0085이름'), ensure_ascii=False) + '\n').encode('utf-8')
        with (self.sessions / 'one.jsonl').open('ab') as handle:
            handle.write(raw[:-3])
        self.w.poll()
        self.assertEqual(self.sent, [])
        with (self.sessions / 'one.jsonl').open('ab') as handle:
            handle.write(raw[-3:])
        self.w.poll()
        self.assertEqual(self.sent[0]['after']['model'], '모델\u0085이름')

    def test_bad_middle_record_is_logged(self):
        self.baseline()
        with (self.sessions / 'one.jsonl').open('ab') as handle:
            handle.write(b'{bad}\n\xff\n')
        self.write([context(effort='high')])
        self.w.poll()
        self.assertEqual(len(self.sent), 1)
        self.assertIn('레코드', (self.work / 'diagnostics.jsonl').read_text(encoding='utf-8'))

    def test_inherited_turn_context_excluded(self):
        self.w.poll()
        self.write([meta('child', source={'subagent': {'thread_spawn': {'parent_thread_id': 'parent', 'agent_path': '/root/build'}}}),
                    context('old', turn_id='oldturn', root_turn_id='oldturn'),
                    {'type': 'event_msg', 'payload': {'type': 'task_started', 'turn_id': 'newturn'}},
                    context('new', turn_id='newturn', root_turn_id='newturn')])
        self.w.poll()
        self.assertEqual([e['after']['model'] for e in self.sent], ['new'])

    def test_failed_sender_retries_without_losing_change(self):
        self.baseline()
        self.write([context(effort='high')])
        def fail(event):
            raise RuntimeError('전송 실패')
        self.w.sender = fail
        self.w.poll()
        self.w.sender = self.sent.append
        self.w.poll()
        self.assertEqual(len(self.sent), 1)

    def test_truncation_replay_does_not_duplicate(self):
        self.baseline()
        self.write([meta(), context()], mode='wb')
        self.w.poll()
        self.assertEqual(self.sent, [])

    def test_private_reasoning_never_used(self):
        self.baseline()
        self.write([{'type': 'response_item', 'payload': {'type': 'reasoning', 'summary': [{'text': '비밀'}]}}, context(effort='high')])
        self.w.poll()
        self.assertEqual(self.sent[0]['reason'], '확인 불가')

    def test_baseline_end_is_fixed_before_later_append(self):
        import notifier
        self.write([meta(), *[context() for _ in range(10)]])
        original = notifier.READ_BYTES
        notifier.READ_BYTES = 90
        try:
            self.w.poll()
            self.write([context(effort='high')])
            for _ in range(10):
                self.w.poll()
        finally:
            notifier.READ_BYTES = original
        self.assertEqual(len(self.sent), 1)
        self.assertEqual(self.sent[0]['after']['effort'], 'high')

    def test_first_child_meta_is_not_overwritten_by_parent(self):
        self.w.poll()
        self.write([meta('child', parent_thread_id='parent'), meta('parent'),
                    {'type': 'event_msg', 'payload': {'type': 'task_started', 'turn_id': 'oldturn'}},
                    context('old', turn_id='oldturn'),
                    {'type': 'event_msg', 'payload': {'type': 'thread_settings_applied', 'thread_id': 'child'}},
                    {'type': 'event_msg', 'payload': {'type': 'task_started', 'turn_id': 'newturn'}},
                    context('new', turn_id='newturn')])
        self.w.poll()
        self.assertEqual([(e['target'], e['after']['model']) for e in self.sent], [('child', 'new')])

    def test_explicit_announce_preserves_declared_previous_value(self):
        self.w.poll()
        queue = self.work / 'announce'
        queue.mkdir()
        (queue / 'test.json').write_text(json.dumps({'target': 's1', 'before': {'model': 'old', 'effort': 'low'},
            'after': {'model': 'new', 'effort': 'high'}, 'reason': '명시 이유'}), encoding='utf-8')
        self.w.poll()
        self.assertEqual(self.sent[0]['before'], {'model': 'old', 'effort': 'low'})
        self.assertEqual(self.sent[0]['reason'], '명시 이유')

    def test_exact_parent_call_result_links_public_commentary(self):
        self.w.poll()
        self.write([meta('child', source={'subagent': {'thread_spawn': {'parent_thread_id': 'parent', 'agent_path': '/root/build'}}}),
                    {'type': 'event_msg', 'payload': {'type': 'task_started', 'turn_id': 'childturn'}},
                    context(turn_id='childturn')], name='aaa-child.jsonl')
        self.write([meta('parent'), context(),
                    {'type': 'response_item', 'payload': {'type': 'message', 'role': 'assistant', 'phase': 'commentary', 'content': [{'type': 'output_text', 'text': '확인된 상태 경계 오류를 수정하도록 배정합니다.'}]}},
                    {'type': 'response_item', 'payload': {'type': 'function_call', 'name': 'spawn_agent', 'namespace': 'collaboration', 'call_id': 'call1', 'arguments': '{"task_name":"build"}'}},
                    {'type': 'response_item', 'payload': {'type': 'function_call_output', 'call_id': 'call1', 'output': '{"task_name":"/root/build"}'}}], name='zzz-parent.jsonl')
        self.w.poll()
        event = next(e for e in self.sent if e['target'] == 'child')
        self.assertEqual(event['reason'], '확인된 상태 경계 오류를 수정하도록 배정합니다.')
        self.assertIn('공개 설명', event['evidence'])

    def test_wrong_call_id_never_claims_reason(self):
        self.w.poll()
        self.write([meta('parent'), context(),
                    {'type': 'response_item', 'payload': {'type': 'message', 'role': 'assistant', 'phase': 'commentary', 'content': [{'type': 'output_text', 'text': '연결되면 안 되는 문장'}]}},
                    {'type': 'response_item', 'payload': {'type': 'function_call', 'name': 'spawn_agent', 'call_id': 'call1', 'arguments': '{"task_name":"build"}'}},
                    {'type': 'response_item', 'payload': {'type': 'function_call_output', 'call_id': 'other', 'output': '{"task_name":"/root/build"}'}}], name='parent.jsonl')
        self.write([meta('child', source={'subagent': {'thread_spawn': {'parent_thread_id': 'parent', 'agent_path': '/root/build'}}}),
                    {'type': 'event_msg', 'payload': {'type': 'task_started', 'turn_id': 'turn'}}, context(turn_id='turn')], name='child.jsonl')
        self.w.poll()
        self.assertEqual(next(e for e in self.sent if e['target'] == 'child')['reason'], '확인 불가')

    def test_late_parent_enriches_history_without_new_notice(self):
        self.w.poll()
        self.write([meta('child', parent_thread_id='parent', agent_path='/root/build'),
                    {'type': 'event_msg', 'payload': {'type': 'task_started', 'turn_id': 't'}}, context(turn_id='t')])
        self.w.poll()
        original = dict(self.sent[0])
        self.write([meta('parent'),
                    {'type': 'response_item', 'payload': {'type': 'message', 'role': 'assistant', 'phase': 'commentary', 'content': [{'type': 'output_text', 'text': '경계 오류를 고치는 build 배정입니다.'}]}},
                    {'type': 'response_item', 'payload': {'type': 'function_call', 'name': 'spawn_agent', 'call_id': 'late', 'arguments': json.dumps({'task_name':'build','model':'gpt-6.1-sol','reasoning_effort':'medium'})}},
                    {'type': 'response_item', 'payload': {'type': 'function_call_output', 'call_id': 'late', 'output': '{"task_name":"/root/build"}'}}], name='parent.jsonl')
        self.w.poll()
        enriched = self.w.enrich_event(original)
        self.assertEqual(enriched['reason_call_id'], 'late')
        self.assertIn('경계 오류', enriched['reason'])
        self.assertEqual(original['reason'], '확인 불가')
        self.assertEqual(len(self.sent), 1)
        wrong = {**original, 'after': {'model':'gpt-6-astra','effort':'medium'}}
        self.assertEqual(self.w.enrich_event(wrong)['reason'], '확인 불가')

    def test_large_parent_tail_finds_call_before_sequential_reader(self):
        self.w.poll()
        parent = '11111111-2222-3333-4444-555555555555'
        self.write([meta(parent), {'type':'padding','payload':{'text':'x' * 600000}},
                    {'type': 'response_item', 'payload': {'type': 'message', 'role': 'assistant', 'phase': 'commentary', 'content': [{'type': 'output_text', 'text': '대용량 기록의 정확한 호출 설명'}]}},
                    {'type': 'response_item', 'payload': {'type': 'function_call', 'name': 'spawn_agent', 'call_id': 'exact', 'arguments': '{"task_name":"build"}'}},
                    {'type': 'response_item', 'payload': {'type': 'function_call_output', 'call_id': 'exact', 'output': '{"task_name":"/root/build"}'}}], name=parent+'.jsonl')
        self.write([meta('child', parent_thread_id=parent, agent_path='/root/build'),
                    {'type': 'event_msg', 'payload': {'type': 'task_started', 'turn_id': 't'}}, context(turn_id='t')], name='child.jsonl')
        self.w.poll()
        event = next(e for e in self.sent if e['target']=='child')
        self.assertEqual(event['reason'], '대용량 기록의 정확한 호출 설명')
        self.assertEqual(event['reason_call_id'], 'exact')
        call_start = 0
        with (self.sessions / (parent+'.jsonl')).open('rb') as handle:
            for raw in handle:
                if json.loads(raw).get('payload', {}).get('type') == 'function_call':
                    break
                call_start += len(raw)
        self.assertLessEqual(self.w.state['files'][str(self.sessions / (parent+'.jsonl'))]['offset'], call_start)

    def test_log_rotation_copy_does_not_repeat_old_transitions(self):
        self.w.poll()
        records = [meta(), {**context(), 'timestamp': '2026-10-21T00:00:00Z'},
                   {**context(effort='high'), 'timestamp': '2026-10-21T00:00:01Z'}]
        self.write(records)
        self.w.poll()
        self.assertEqual(len(self.sent), 2)
        self.write(records, name='rotated.jsonl')
        self.w.poll()
        self.assertEqual(len(self.sent), 2)

    def test_same_model_can_be_reselected_at_a_new_timestamp(self):
        self.w.poll()
        self.write([meta(), {**context(), 'timestamp': 'a'}, {**context(effort='high'), 'timestamp': 'b'},
                    {**context(), 'timestamp': 'c'}])
        self.w.poll()
        self.assertEqual([e['after']['effort'] for e in self.sent], ['medium', 'high', 'medium'])

    def test_windows_single_instance_lock_releases(self):
        from notifier import InstanceLock
        with InstanceLock(self.work):
            with self.assertRaisesRegex(RuntimeError, '이미'):
                with InstanceLock(self.work):
                    pass
        with InstanceLock(self.work):
            pass

    def test_toast_xml_escapes_user_text_without_shell_interpolation(self):
        import xml.etree.ElementTree as ET
        from unittest.mock import patch
        from notifier import NativeToast
        event = {'id': 'a' * 32, 'target': '<대상>', 'before': None,
                 'after': {'model': 'a&b', 'effort': 'high'}, 'reason': '"문장" & <이유> $(cmd)', 'evidence': '검사'}
        with patch('notifier.powershell', return_value='API 성공'):
            NativeToast(self.work)(event)
        text = ''.join(ET.parse(self.work / 'toast.xml').getroot().itertext())
        self.assertIn('"문장" & <이유> $(cmd)', text)

    def test_runtime_pending_merges_simultaneous_declared_reason(self):
        self.baseline()
        self.write([context('new', 'high')])
        queue = self.work / 'announce'
        queue.mkdir()
        (queue / 'test.json').write_text(json.dumps({'target': 's1', 'before': {'model': 'gpt-6.1-sol', 'effort': 'medium'},
            'after': {'model': 'new', 'effort': 'high'}, 'reason': '독립 검증을 위해 변경했습니다.'}), encoding='utf-8')
        self.w.poll()
        self.assertEqual(len(self.sent), 1)
        self.assertEqual(self.sent[0]['reason'], '독립 검증을 위해 변경했습니다.')
        self.assertEqual(self.sent[0]['before'], {'model': 'gpt-6.1-sol', 'effort': 'medium'})
        self.assertEqual(self.sent[0]['declared_before'], {'model': 'gpt-6.1-sol', 'effort': 'medium'})
        self.assertEqual(self.sent[0]['runtime_evidence'], '로컬 turn_context 관측')

    def announce(self, after, before=None):
        queue = self.work / 'announce'
        queue.mkdir(exist_ok=True)
        (queue / 'test.json').write_text(json.dumps({'target': 's1',
            'before': before or {'model': 'gpt-6.1-sol', 'effort': 'medium'},
            'after': after, 'reason': '명시 요청 이유'}), encoding='utf-8')

    def test_request_does_not_replace_observed_before(self):
        self.baseline()
        self.announce({'model': 'requested-B', 'effort': 'high'})
        self.w.poll()
        self.write([context('observed-C')])
        self.w.poll()
        self.assertEqual(len(self.sent), 2)
        self.assertEqual(self.sent[-1]['before'], {'model': 'gpt-6.1-sol', 'effort': 'medium'})
        self.assertEqual(self.sent[-1]['reason'], '확인 불가')

    def test_matching_observation_updates_state_without_duplicate_after_restart(self):
        self.baseline()
        target = {'model': 'requested-B', 'effort': 'high'}
        self.announce(target)
        self.w.poll()
        self.w = Watcher(self.sessions, self.work, self.sent.append)
        self.write([context('requested-B', 'high')])
        self.w.poll()
        self.assertEqual(len(self.sent), 1)
        self.assertEqual(self.w.state['models']['s1'], target)
        observed = json.loads((self.work / 'observations.jsonl').read_text(encoding='utf-8'))
        self.assertEqual(observed['evidence'], '로컬 turn_context 관측')
        self.assertEqual(observed['after'], target)
        self.assertEqual(self.sent[0]['evidence'], '사용자/부모의 명시적 배정 기록')
        self.write([context('observed-C')])
        self.w.poll()
        self.assertEqual(self.sent[-1]['before'], target)

    def test_repeated_request_and_unchanged_observation(self):
        self.baseline()
        target = {'model': 'requested-B', 'effort': 'high'}
        self.announce(target)
        self.w.poll()
        self.announce(target)
        self.write([context()])
        self.w.poll()
        self.assertEqual(len(self.sent), 1)
        self.assertEqual(self.w.state['models']['s1']['model'], 'gpt-6.1-sol')

    def test_legacy_state_requires_explicit_rebaseline(self):
        self.baseline()
        state = json.loads(self.w.state_path.read_text(encoding='utf-8'))
        state.pop('schema_version', None)
        self.w.state_path.write_text(json.dumps(state), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, '재기준선'):
            Watcher(self.sessions, self.work, self.sent.append)


if __name__ == '__main__':
    unittest.main()
