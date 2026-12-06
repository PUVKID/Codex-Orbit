"""공개 호출과 정확한 native 완료 활동을 연결하는 격리 감지 검사."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from notifier import Watcher


PARENT = '00000000-0000-4000-8000-000000000001'
CHILD = '00000000-0000-4000-8000-000000000002'
AGENT_PATH = '/root/independent_verify'
SAME = {'model': 'gpt-6.1-sol', 'effort': 'high'}
PUBLIC = '예제 설정과 검사 결과를 비교하도록 검증 작업을 다시 맡깁니다.'


def meta(sid, **extra):
    return {'type': 'session_meta', 'payload': {'id': sid, **extra}}


def context(sid=CHILD, model='gpt-6.1-sol', effort='high', when='2026-10-26T01:52:48Z'):
    return [
        {'type': 'event_msg', 'payload': {'type': 'task_started', 'turn_id': sid + '-turn'}},
        {'type': 'turn_context', 'timestamp': when,
         'payload': {'turn_id': sid + '-turn', 'model': model, 'effort': effort}},
    ]


def activity(call='call-control', operation='followup_task', target=CHILD,
             path=AGENT_PATH, parent=PARENT, namespace='collaboration',
             commentary=PUBLIC, when='2026-10-26T01:52:47.840Z', **item_extra):
    arguments = ({'task_name': path.rsplit('/', 1)[-1], 'agent_type': 'verifier',
                  'message': '기존 검사 결과를 독립적으로 확인해 주세요.'}
                 if operation == 'spawn_agent' else
                 {'target': path, 'message': 'gAAAA' + 'A' * 180})
    return [
        {'type': 'response_item', 'payload': {'type': 'message', 'role': 'assistant',
         'phase': 'commentary', 'content': [{'type': 'output_text', 'text': commentary}]}},
        {'type': 'response_item', 'timestamp': '2026-10-26T01:52:47.835Z',
         'payload': {'type': 'function_call', 'name': operation, 'namespace': namespace,
                     'call_id': call, 'arguments': json.dumps(arguments)}},
        {'type': 'event_msg', 'timestamp': when, 'payload': {'type': 'item_completed',
         'thread_id': parent, 'turn_id': 'parent-turn', 'item': {
             'type': 'SubAgentActivity', 'id': call,
             'kind': 'started' if operation == 'spawn_agent' else 'interacted',
             'agent_thread_id': target, 'agent_path': path,
             'model': None, 'reasoning_effort': None, **item_extra}}},
    ]


class ActivityTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.sessions = self.root / 'sessions'
        self.sessions.mkdir()
        self.work = self.root / 'work'
        self.sent = []
        self.w = Watcher(self.sessions, self.work, self.sent.append)

    def write(self, rows, name='z-parent.jsonl', mode='ab'):
        path = self.sessions / name
        with path.open(mode) as handle:
            for row in rows:
                handle.write((json.dumps(row, ensure_ascii=False) + '\n').encode('utf-8'))
        return path

    def baseline(self, child=True):
        self.write([meta(PARENT)])
        if child:
            self.write([meta(CHILD, parent_thread_id=PARENT, agent_path=AGENT_PATH,
                             agent_role='verifier'), *context(when='2026-10-26T01:00:00Z')],
                       'a-child.jsonl')
        self.assertEqual(self.w.poll(), [])

    def activities(self):
        return [value for value in self.sent if value.get('kind') == 'activity']

    def test_same_model_followup_emits_separate_activity_with_exact_public_evidence(self):
        self.baseline()
        self.write(activity(call='call-example-resume-001'))
        self.w.poll()
        self.assertEqual(len(self.activities()), 1)
        event = self.activities()[0]
        self.assertEqual((event['activity_type'], event['target'], event['parent']),
                         ('resumed', CHILD, PARENT))
        self.assertEqual((event['before'], event['after']), (SAME, SAME))
        self.assertEqual(event['reason'], PUBLIC)
        self.assertEqual(event['task_summary'], PUBLIC)
        self.assertEqual(event['reason_call_id'], 'call-example-resume-001')
        self.assertEqual(event['source_time'], '2026-10-26T01:52:47.840Z')
        self.assertNotIn('gAAAA', json.dumps(event))

    def test_distinct_followups_notify_once_each_across_restart_and_rotation(self):
        self.baseline()
        rows = activity(call='call-one')
        self.write(rows)
        self.w.poll()
        self.w = Watcher(self.sessions, self.work, self.sent.append)
        self.write(rows)
        self.write([meta(PARENT), *rows], 'rotation.jsonl')
        self.write(activity(call='call-two'))
        self.w.poll()
        self.assertEqual(len(self.activities()), 2)
        self.assertEqual(len({value['id'] for value in self.activities()}), 2)

    def test_first_install_baselines_old_activities_without_history_flood(self):
        self.write([meta(PARENT), *activity()])
        self.assertEqual(self.w.poll(), [])
        self.write(activity(call='call-new'))
        self.w.poll()
        self.assertEqual([value['call_id'] for value in self.activities()], ['call-new'])

    def test_parent_owner_call_target_namespace_and_errors_must_all_match(self):
        self.baseline()
        invalid = [activity(call='wrong-owner', parent='other'),
                   activity(call='wrong-target', path='/root/someone_else'),
                   activity(call='collision', namespace='unrelated'),
                   activity(call='not-a-resume', operation='send_message'),
                   activity(call='failed', status='failed')]
        invalid[1][1]['payload']['arguments'] = json.dumps({'target': AGENT_PATH})
        for rows in invalid:
            self.write(rows)
        self.write([meta('other'), *activity(call='inherited')])
        self.w.poll()
        self.assertEqual(self.sent, [])

    def test_incomplete_or_completed_activity_is_not_an_assignment(self):
        self.baseline()
        rows = activity()
        rows[-1]['payload']['item']['kind'] = 'completed'
        self.write(rows)
        rows = activity(call='incomplete')
        del rows[-1]['payload']['item']['agent_thread_id']
        self.write(rows)
        self.w.poll()
        self.assertEqual(self.sent, [])

    def test_spawn_and_late_first_child_observation_share_one_notice(self):
        self.baseline(child=False)
        self.write(activity(operation='spawn_agent'))
        self.w.poll()
        self.assertEqual(len(self.activities()), 1)
        original = dict(self.activities()[0])
        self.assertIsNone(original['after'])
        self.write([meta(CHILD, parent_thread_id=PARENT, agent_path=AGENT_PATH,
                         agent_role='verifier'), *context()], 'a-child.jsonl')
        self.w.poll()
        self.assertEqual(len(self.sent), 1)
        enriched = self.w.enrich_event(original)
        self.assertEqual(enriched['after'], SAME)
        self.assertEqual(enriched['id'], original['id'])
        self.write(context(model='gpt-6-astra', when='2026-10-26T01:53:00Z'), 'a-child.jsonl')
        self.w.poll()
        self.assertEqual(self.sent[-1]['kind'], 'observed')
        self.assertEqual(self.w.enrich_event(original)['after'], SAME)

    def test_same_poll_child_before_parent_does_not_duplicate_spawn_first_observation(self):
        self.baseline(child=False)
        self.write(activity(operation='spawn_agent'), 'a-parent-activity.jsonl')
        self.write([meta(CHILD, parent_thread_id=PARENT, agent_path=AGENT_PATH,
                         agent_role='verifier'), *context()], 'z-child.jsonl')
        self.write([meta(PARENT)], 'a-parent-activity.jsonl', mode='wb')
        self.write(activity(operation='spawn_agent'), 'a-parent-activity.jsonl')
        self.w.poll()
        self.assertEqual(len(self.sent), 1)
        self.assertEqual(self.sent[0]['kind'], 'activity')
        self.assertEqual(self.sent[0]['after'], SAME)

    def test_protected_commentary_is_not_persisted_or_exposed(self):
        self.baseline()
        self.write(activity(commentary='gAAAA' + 'B' * 180))
        self.w.poll()
        self.assertEqual(len(self.activities()), 1)
        event = self.activities()[0]
        self.assertEqual(event['reason'], '확인 불가')
        self.assertEqual(event['task_summary'], '확인 불가')
        state = self.w.state_path.read_text(encoding='utf-8')
        history = (self.work / 'history.jsonl').read_text(encoding='utf-8')
        self.assertNotIn('gAAAA', state + history)

    def test_read_only_reason_lookup_cannot_emit_activity(self):
        self.baseline()
        self.write(activity())
        event = {'target': CHILD, 'parent': PARENT, 'agent_path': AGENT_PATH,
                 'before': None, 'after': SAME, 'reason': '확인 불가'}
        self.w.lookup_parent_reason(event)
        self.assertEqual(self.w.state['pending'], [])
        self.assertEqual(self.sent, [])

    def test_schema3_migration_replays_consumed_activity_only_and_keeps_new_append(self):
        self.write([meta(PARENT), *activity(call='old')])
        self.w.poll()
        legacy = json.loads(self.w.state_path.read_text(encoding='utf-8'))
        legacy.pop('activity', None)
        legacy['models'][CHILD] = SAME
        legacy['settings'][CHILD] = {'model': 'selected-only', 'effort': 'medium'}
        self.w.state_path.write_text(json.dumps(legacy), encoding='utf-8')
        original = self.w.state_path.read_bytes()
        self.w = Watcher(self.sessions, self.work, self.sent.append)
        self.write(activity(call='new'))
        with patch('notifier.READ_BYTES', 160):
            for _ in range(40):
                self.w.poll()
                if self.activities() and self.w.state.get('activity_replay_remaining_bytes', 0) == 0:
                    break
        self.assertEqual([value['call_id'] for value in self.activities()], ['new'])
        self.assertEqual(self.w.state['models'][CHILD], SAME)
        self.assertEqual(self.w.state['settings'][CHILD], {'model': 'selected-only', 'effort': 'medium'})
        backups = list(self.work.glob('state.before-activity-v1-*.json'))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_bytes(), original)
        self.assertEqual(self.w.state.get('activity_replay_remaining_bytes', 0), 0)
        self.w = Watcher(self.sessions, self.work, self.sent.append)
        self.w.poll()
        self.assertEqual(len(self.activities()), 1)

    def test_migration_recovers_call_consumed_before_new_completion(self):
        self.baseline()
        rows = activity(call='across-upgrade')
        self.write(rows[:-1])
        self.w.poll()
        legacy = json.loads(self.w.state_path.read_text(encoding='utf-8'))
        legacy.pop('activity', None)
        for info in legacy['files'].values():
            info.pop('activity_calls', None)
            info.pop('activity_commentary', None)
        self.w.state_path.write_text(json.dumps(legacy), encoding='utf-8')
        self.w = Watcher(self.sessions, self.work, self.sent.append)
        self.write(rows[-1:])
        self.w.poll()
        self.assertEqual([value['call_id'] for value in self.activities()], ['across-upgrade'])

    def test_late_spawn_links_exact_delivered_first_observation_without_absorbing_later_change(self):
        self.baseline(child=False)
        self.write([meta(CHILD, parent_thread_id=PARENT, agent_path=AGENT_PATH,
                         agent_role='verifier'), *context()], 'a-child.jsonl')
        self.w.poll()
        first = dict(self.sent[0])
        self.write(context(model='gpt-6-astra', when='2026-10-26T01:53:00Z'), 'a-child.jsonl')
        self.w.poll()
        self.write(activity(operation='spawn_agent'))
        self.w.poll()
        event = self.activities()[0]
        self.assertEqual(event['first_observation_id'], first['id'])
        self.assertIs(event['first_observation_already_delivered'], True)
        self.assertEqual(event['after'], SAME)
        self.assertEqual([value['after']['model'] for value in self.sent if value['kind'] == 'observed'],
                         ['gpt-6.1-sol', 'gpt-6-astra'])

    def test_resume_episode_after_is_frozen_at_first_observation(self):
        self.baseline()
        self.write(activity())
        self.w.poll()
        original = dict(self.activities()[0])
        self.write(context(), 'a-child.jsonl')
        self.w.poll()
        self.write(context(effort='xhigh', when='2026-10-26T01:54:00Z'), 'a-child.jsonl')
        self.w.poll()
        self.assertEqual(self.w.enrich_event(original)['after'], SAME)
        self.assertEqual(self.sent[-1]['kind'], 'observed')
        self.assertEqual(self.sent[-1]['before'], SAME)
        self.assertEqual(self.sent[-1]['after']['effort'], 'xhigh')

    def test_native_request_does_not_become_an_observed_model(self):
        self.baseline()
        self.write(activity(model='gpt-6-astra', reasoning_effort='xhigh'))
        self.w.poll()
        event = self.activities()[0]
        self.assertEqual(event['native_request'], {'model': 'gpt-6-astra', 'effort': 'xhigh'})
        self.assertEqual((event['before'], event['after']), (SAME, SAME))
        self.assertEqual(self.w.state['models'][CHILD], SAME)

    def test_untrusted_requested_field_cannot_expose_protected_text(self):
        self.baseline()
        rows = activity()
        request = json.loads(rows[1]['payload']['arguments'])
        request['model'] = 'gAAAA' + 'C' * 180
        rows[1]['payload']['arguments'] = json.dumps(request)
        self.write(rows)
        self.w.poll()
        self.assertEqual(len(self.activities()), 1)
        self.assertIsNone(self.activities()[0]['requested']['model'])
        self.assertNotIn('gAAAA', self.w.state_path.read_text(encoding='utf-8'))

    def test_native_target_must_be_a_real_thread_id_shape(self):
        self.baseline()
        self.write(activity(target='not-a-thread-id'))
        self.w.poll()
        self.assertEqual(self.sent, [])

    def test_activity_baseline_replay_does_not_pause_existing_selection_monitoring(self):
        self.write([meta(PARENT), {'type': 'padding', 'payload': {'text': 'x' * 20000}}])
        self.w.poll()
        legacy = json.loads(self.w.state_path.read_text(encoding='utf-8'))
        legacy.pop('activity', None)
        legacy['models'][PARENT] = SAME
        legacy['settings'][PARENT] = SAME
        self.w.state_path.write_text(json.dumps(legacy), encoding='utf-8')
        self.w = Watcher(self.sessions, self.work, self.sent.append)
        self.write([{'type': 'event_msg', 'timestamp': '2026-10-26T02:00:00Z', 'payload': {
            'type': 'thread_settings_applied', 'thread_id': PARENT,
            'thread_settings': {'model': 'gpt-6-astra', 'reasoning_effort': 'medium'}}}])
        with patch('notifier.READ_BYTES', 300):
            self.w.poll()
        self.assertEqual([(event['kind'], event['after']['model']) for event in self.sent],
                         [('settings', 'gpt-6-astra')])
        self.assertGreater(self.w.state['activity_replay_remaining_bytes'], 0)

    def test_many_parent_files_cannot_accumulate_unbounded_public_call_text(self):
        public = '공개 검증 작업을 다시 맡깁니다. ' * 600
        for index in range(200):
            self.write([meta(PARENT), *activity(call='pending-' + str(index), commentary=public)[:-1]],
                       'parent-' + str(index) + '.jsonl')
        self.w.poll()
        self.assertLess(self.w.state_path.stat().st_size, 4 * 1024 * 1024)

    def test_late_resume_never_uses_a_future_child_observation_as_its_previous_value(self):
        self.baseline()
        self.write(context(model='gpt-6-astra', effort='medium',
                           when='2026-10-26T01:52:48Z'), 'a-child.jsonl')
        self.w.poll()
        self.write(activity(when='2026-10-26T01:52:47.840Z'))
        self.w.poll()
        event = self.activities()[0]
        self.assertTrue(event['before'] is None or event['before'] == SAME,
                        '활동 원본시각보다 미래인 관측을 이전값으로 쓰면 안 됩니다.')
        self.assertEqual(event['after'], {'model': 'gpt-6-astra', 'effort': 'medium'})
        changes = [value for value in self.sent if value['kind'] == 'observed']
        self.assertEqual([(value['before'], value['after']) for value in changes],
                         [(SAME, {'model': 'gpt-6-astra', 'effort': 'medium'})])

    def test_untimed_legacy_model_cannot_fill_an_activity_previous_value(self):
        self.baseline()
        self.w.activity.data.get('configurations', []).clear()
        self.write(activity(model='gpt-6-astra', reasoning_effort='xhigh'))
        self.w.poll()
        self.assertEqual(self.activities()[0]['before'], {'model': None, 'effort': None})
        self.assertEqual(self.w.state['models'][CHILD], SAME)

    def test_equal_or_naive_source_time_is_never_previous_evidence(self):
        for when in ('2026-10-26T01:52:47.840Z', '2026-10-26T01:52:46'):
            with self.subTest(when=when):
                self.baseline()
                self.w.activity.data.get('configurations', []).clear()
                self.write(context(model='gpt-6-astra', when=when), 'a-child.jsonl')
                self.w.poll()
                self.write(activity(call='time-' + when))
                self.w.poll()
                self.assertEqual(self.activities()[-1]['before'], {'model': None, 'effort': None})


if __name__ == '__main__':
    unittest.main()
