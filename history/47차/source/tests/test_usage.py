"""계정 한도 정규화와 읽기 전용 비동기 연결의 경계 검사."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtCore import QProcess
from PySide6.QtWidgets import QApplication
from qt_test_support import cleanup_qt_widgets

AVAILABLE = importlib.util.find_spec('usage') is not None
if AVAILABLE:
    from usage import UsageClient, normalize_limits, reset_label, discover_codex


def window(used=19, minutes=10080, reset=1793431262):
    return {'usedPercent': used, 'windowDurationMins': minutes, 'resetsAt': reset}


def result(used=19):
    return {'rateLimits': {'limitId': 'codex', 'primary': window(used), 'secondary': None}}


class FeaturePresence(unittest.TestCase):
    def test_readonly_usage_feature_exists(self):
        self.assertTrue(AVAILABLE, '계정 한도 조회 모듈이 아직 없습니다.')


@unittest.skipUnless(AVAILABLE, '최초 RED 이후 구현할 기능')
class UsageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.addCleanup(cleanup_qt_widgets, self)

    def test_weekly_only_does_not_invent_five_hour_window(self):
        rows = normalize_limits(result())
        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0]['period'], rows[0]['remaining']), ('주간', 81))
        self.assertIn('2026.10.31 16:21:02 KST', reset_label(rows[0]['resets_at']))

    def test_multibucket_preferred_to_legacy(self):
        value = result(99)
        value['rateLimitsByLimitId'] = {
            'codex': {'primary': window(20, 300), 'secondary': window(40)},
            'other': {'primary': window(10, 60), 'secondary': None}}
        rows = normalize_limits(value)
        self.assertEqual([(r['bucket'], r['period'], r['remaining']) for r in rows],
                         [('codex', '5시간', 80), ('codex', '주간', 60), ('other', '60분', 90)])

    def test_empty_multibucket_does_not_restore_old_legacy(self):
        self.assertEqual(normalize_limits({**result(), 'rateLimitsByLimitId': {}}), [])

    def test_missing_and_invalid_values_stay_unknown(self):
        for bad in (None, True, False, float('nan'), float('inf'), '20'):
            with self.subTest(bad=bad):
                rows = normalize_limits(result(bad))
                self.assertIsNone(rows[0]['remaining'])
        self.assertEqual(normalize_limits({}), [])
        self.assertEqual(normalize_limits({'rateLimits': None}), [])

    def test_clamp_and_unknown_duration_and_reset(self):
        self.assertEqual(normalize_limits(result(-5))[0]['remaining'], 100)
        self.assertEqual(normalize_limits(result(101))[0]['remaining'], 0)
        row = normalize_limits({'rateLimits': {'primary': window(0, None, True)}})[0]
        self.assertEqual(row['period'], '기간 미확인')
        self.assertEqual(reset_label(row['resets_at']), '초기화 미확인')

    def test_oversized_json_integer_is_unknown_in_all_numeric_fields_and_ui(self):
        from app import Controller, Settings
        enormous = 10 ** 400
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                value = result()
                value['rateLimits']['primary']['usedPercent'] = enormous
                value['rateLimits']['primary']['windowDurationMins'] = enormous
                value['rateLimits']['primary']['resetsAt'] = enormous
                decoded = json.loads(json.dumps(value))
                row = normalize_limits(decoded)[0]
                self.assertIsNone(row['remaining'])
                self.assertEqual(row['period'], '기간 미확인')
                self.assertIsNone(row['resets_at'])
                self.assertEqual(reset_label(enormous), '초기화 미확인')
                c.update_usage({'rows': [row], 'busy': False, 'stale': False, 'checked_at': 1792830645, 'status': '조회 완료'})
                self.assertEqual(c.orbit.usage_badge, '—')
                self.assertIn('미확인', c.window.usage_values.text())
            finally:
                c.close()

    def make_client(self):
        client = UsageClient()
        self.addCleanup(client.close)
        client.ready = True
        # 외부 인증/네트워크 프로세스만 대체하고 실제 인코딩/상태/파서를 검사합니다.
        captured = []
        self.patch = patch.object(client.process, 'write', side_effect=lambda data: captured.append(bytes(data)) or len(data))
        self.patch.start()
        self.addCleanup(self.patch.stop)
        self.addCleanup(client.close)
        return client, captured

    def reply(self, client, value):
        client.feed_bytes((json.dumps(value, ensure_ascii=False) + '\n').encode('utf-8'))

    def test_initialize_handshake_then_only_read_and_duplicate_suppression(self):
        c, sent = self.make_client()
        c.ready = False
        c._started()
        initial = json.loads(sent[0])
        self.assertEqual(initial['method'], 'initialize')
        self.reply(c, {'id': initial['id'], 'result': {'userAgent': 'test'}})
        self.assertEqual([json.loads(v)['method'] for v in sent],
                         ['initialize', 'initialized', 'account/rateLimits/read'])
        self.assertFalse(c.refresh())
        self.assertEqual(len(sent), 3)
        self.reply(c, {'id': json.loads(sent[-1])['id'], 'result': result()})
        self.assertEqual(c.snapshot['rows'][0]['remaining'], 81)
        self.assertFalse(c.snapshot['stale'])

    def test_partial_physical_lf_and_unicode_separator(self):
        c, sent = self.make_client()
        c.refresh()
        value = result()
        value['rateLimits']['limitName'] = '버킷\u0085이름'
        data = (json.dumps({'id': json.loads(sent[-1])['id'], 'result': value}, ensure_ascii=False) + '\n').encode()
        for part in (data[:20], data[20:-1]):
            c.feed_bytes(part)
            self.assertTrue(c.snapshot['busy'])
        c.feed_bytes(data[-1:])
        self.assertEqual(c.snapshot['rows'][0]['remaining'], 81)

    def test_auth_error_is_sanitized_and_prior_values_marked_stale(self):
        c, sent = self.make_client()
        c.refresh()
        self.reply(c, {'id': json.loads(sent[-1])['id'], 'result': result()})
        c.refresh()
        self.reply(c, {'id': json.loads(sent[-1])['id'], 'error': {'code': -32001, 'message': 'Unauthorized secret@example.com'}})
        self.assertTrue(c.snapshot['stale'])
        self.assertIn('로그인', c.snapshot['status'])
        self.assertNotIn('secret@', json.dumps(c.snapshot))
        self.assertEqual(c.snapshot['rows'][0]['remaining'], 81)

    def test_timeout_preserves_old_value_as_delayed(self):
        c, sent = self.make_client()
        c.refresh()
        self.reply(c, {'id': json.loads(sent[-1])['id'], 'result': result()})
        c.refresh()
        c._timeout()
        self.assertTrue(c.snapshot['stale'])
        self.assertFalse(c.snapshot['busy'])
        self.assertIn('시간', c.snapshot['status'])

    def test_unknown_ids_and_unrelated_notifications_do_not_complete_read(self):
        c, sent = self.make_client()
        c.refresh()
        self.reply(c, {'id': 500, 'result': result(90)})
        self.reply(c, {'method': 'thread/started', 'params': result(90)})
        self.assertTrue(c.snapshot['busy'])
        self.assertEqual(c.snapshot['rows'], [])

    def test_updated_merges_single_bucket_without_losing_other_windows(self):
        c, sent = self.make_client()
        c.refresh()
        value = {'rateLimitsByLimitId': {'codex': {'primary': window()}, 'other': {'primary': window(10, 60)}}}
        self.reply(c, {'id': json.loads(sent[-1])['id'], 'result': value})
        self.reply(c, {'method': 'account/rateLimits/updated', 'params': result(30)})
        self.assertEqual([(r['bucket'], r['remaining']) for r in c.snapshot['rows']], [('codex', 70), ('other', 90)])

    def test_account_change_removes_previous_account_values(self):
        c, sent = self.make_client()
        c.refresh()
        self.reply(c, {'id': json.loads(sent[-1])['id'], 'result': result()})
        self.reply(c, {'method': 'account/updated', 'params': {'authMode': None}})
        self.assertEqual(c.snapshot['rows'], [])
        self.assertTrue(c.snapshot['stale'])

    def test_startup_account_notification_does_not_disconnect_and_discards_old_read(self):
        c, sent = self.make_client()
        c.refresh()
        old_id = json.loads(sent[-1])['id']
        self.reply(c, {'method': 'account/updated', 'params': {'authMode': 'chatgpt'}})
        self.assertFalse(c.failed_connection, '초기 계정 통지로 정상 연결을 끊으면 안 됩니다.')
        self.reply(c, {'id': old_id, 'result': result(10)})
        self.assertEqual(c.snapshot['rows'], [])
        self.assertEqual(json.loads(sent[-1])['method'], 'account/rateLimits/read')
        self.assertNotEqual(json.loads(sent[-1])['id'], old_id)
        self.reply(c, {'id': json.loads(sent[-1])['id'], 'result': result(30)})
        self.assertEqual(c.snapshot['rows'][0]['remaining'], 70)

    def test_previous_account_error_is_discarded_before_error_handler(self):
        c, sent = self.make_client()
        c.refresh()
        previous = json.loads(sent[-1])['id']
        self.reply(c, {'method': 'account/updated', 'params': {'authMode': 'chatgpt'}})
        self.reply(c, {'id': previous, 'error': {'code': -32001, 'message': 'Unauthorized'}})
        self.assertFalse(c.failed_connection, '구계정 오류는 현재 연결의 오류가 아닙니다.')
        self.assertEqual(c.snapshot['rows'], [])
        self.assertTrue(c.snapshot['busy'])
        current = json.loads(sent[-1])['id']
        self.assertNotEqual(current, previous)
        self.reply(c, {'id': current, 'result': result(40)})
        self.assertEqual(c.snapshot['rows'][0]['remaining'], 60)

    def test_account_notice_during_initialize_still_completes_handshake(self):
        c, sent = self.make_client()
        c.ready = False
        c._started()
        initial = json.loads(sent[-1])['id']
        self.reply(c, {'method': 'account/updated', 'params': {'authMode': 'chatgpt'}})
        self.reply(c, {'id': initial, 'result': {'userAgent': 'fixture'}})
        self.assertTrue(c.ready)
        self.assertEqual([json.loads(v)['method'] for v in sent],
                         ['initialize', 'initialized', 'account/rateLimits/read'])

    def test_kill_error_does_not_overwrite_first_failure(self):
        c, _ = self.make_client()
        c._timeout()
        original = c.snapshot['status']
        c._process_error(QProcess.ProcessError.Crashed)
        self.assertEqual(c.snapshot['status'], original)

    def test_partial_update_never_publishes_other_stale_bucket_as_current(self):
        c, sent = self.make_client()
        c.refresh()
        self.reply(c, {'id': json.loads(sent[-1])['id'], 'result': {
            'rateLimitsByLimitId': {'codex': {'primary': window()}, 'other': {'primary': window(60, 300)}}}})
        c._publish(stale=True, status='조회 지연')
        events = []
        c.changed.connect(lambda value: events.append(value))
        self.reply(c, {'method': 'account/rateLimits/updated', 'params': result(30)})
        self.assertTrue(events)
        self.assertTrue(all(value['stale'] for value in events), '다른 버킷의 낡은 수치가 순간적으로 현재값으로 발행됐습니다.')
        self.assertEqual(c.snapshot['rows'][0]['remaining'], 70)

    def test_oversized_and_invalid_utf8_fail_closed(self):
        for payload in (b'x' * (1024 * 1024 + 1), b'\xff\n', b'{bad}\n'):
            with self.subTest(length=len(payload)):
                c, sent = self.make_client()
                c.refresh()
                c.feed_bytes(payload)
                self.assertTrue(c.snapshot['stale'])
                self.assertFalse(c.snapshot['busy'])
                self.assertEqual(c.snapshot['rows'], [])

    def test_connection_end_and_close_block_more_requests(self):
        c, sent = self.make_client()
        c.refresh()
        c._finished(1, QProcess.ExitStatus.NormalExit)
        self.assertTrue(c.snapshot['stale'])
        c.close()
        before = len(sent)
        self.assertFalse(c.refresh())
        self.assertEqual(len(sent), before)
        self.assertFalse(c.poll_timer.isActive())

    def test_retry_is_bounded_after_repeated_failures(self):
        c, _ = self.make_client()
        c.enabled = True
        starts = []
        with patch.object(c, '_launch', side_effect=lambda: starts.append(True)):
            for _ in range(8):
                c._failed('조회 실패')
                c.retry_timer.stop()
                c._retry()
        self.assertLessEqual(len(starts), 3)
        self.assertTrue(c.snapshot['stale'])

    def test_discovery_override_is_explicit_and_invalid_override_not_silently_ignored(self):
        with tempfile.TemporaryDirectory() as name:
            file = Path(name) / 'codex.exe'
            file.write_bytes(b'fixture')
            self.assertEqual(discover_codex(str(file)), str(file))
            self.assertIsNone(discover_codex(str(file.with_name('absent.exe'))))

    def test_usage_panel_stale_badge_refresh_and_no_background_for_smoke(self):
        from app import Controller, Settings
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                self.assertEqual(c.usage.process.state(), QProcess.ProcessState.NotRunning)
                value = {'rows': normalize_limits(result()), 'checked_at': 1792830645,
                         'status': '조회 완료', 'busy': False, 'stale': False}
                c.update_usage(value)
                self.assertEqual(c.orbit.usage_badge, '81.0%')
                self.assertIn('주간', c.window.usage_values.text())
                self.assertNotIn('5시간', c.window.usage_values.text())
                self.assertTrue(c.window.usage_refresh.isEnabled())
                c.update_usage({**value, 'stale': True, 'status': '조회 시간 초과'})
                self.assertEqual(c.orbit.usage_badge, '?')
                self.assertIn('이전 조회', c.window.usage_values.text())
                self.assertIn('지연', c.window.usage_status.text())
                c.update_usage({**value, 'busy': True})
                self.assertFalse(c.window.usage_refresh.isEnabled())
            finally:
                c.close()


if __name__ == '__main__':
    unittest.main()
