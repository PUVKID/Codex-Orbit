"""저장 경합·감시 회복·시작 실패·알림 순서의 실제 경계 회귀 검사."""
import ctypes
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import app as app_module
import notifier
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication
from qt_test_support import FastMonitor, cleanup_qt_widgets


def open_reader(path, share_write=True):
    """Windows의 삭제 공유 없는 실제 읽기 핸들을 만듭니다."""
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel.CreateFileW.argtypes = [ctypes.c_wchar_p, ctypes.c_uint32, ctypes.c_uint32,
                                  ctypes.c_void_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p]
    kernel.CreateFileW.restype = ctypes.c_void_p
    kernel.CloseHandle.argtypes = [ctypes.c_void_p]
    kernel.CloseHandle.restype = ctypes.c_int
    handle = kernel.CreateFileW(str(path), 0x80000000, 1 | (2 if share_write else 0), None, 3, 0x80, None)
    if handle == ctypes.c_void_p(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    return lambda: kernel.CloseHandle(handle)


class AtomicWriteTests(unittest.TestCase):
    @unittest.skipUnless(os.name == 'nt', 'Windows 파일 공유 경계입니다.')
    def test_reader_release_during_bounded_retry_preserves_requested_value(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / 'state.json'
            notifier.atomic_json(target, {'sequence': 0})
            release = open_reader(target)
            timer = threading.Timer(0.06, release)
            timer.start()
            try:
                try:
                    notifier.atomic_json(target, {'sequence': 1})
                except OSError as error:
                    self.fail('짧은 읽기 공유 경합 뒤 저장이 회복되지 않았습니다: ' + str(error))
                self.assertEqual(json.loads(target.read_text(encoding='utf-8')), {'sequence': 1})
            finally:
                timer.join()

    @unittest.skipUnless(os.name == 'nt', 'Windows 파일 공유 경계입니다.')
    def test_persistent_reader_failure_keeps_original_and_removes_temp(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / 'state.json'
            notifier.atomic_json(target, {'sequence': 0})
            release = open_reader(target)
            started = time.monotonic()
            try:
                with self.assertRaises(PermissionError):
                    notifier.atomic_json(target, {'sequence': 1})
                self.assertLess(time.monotonic() - started, 1.0)
                self.assertEqual(json.loads(target.read_text(encoding='utf-8')), {'sequence': 0})
                self.assertEqual(sorted(path.name for path in Path(folder).iterdir()), ['state.json'])
            finally:
                release()

    def test_two_writers_do_not_replace_each_others_temporary_content(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / 'state.json'
            first_ready, second_ready, first_done = (threading.Event() for _ in range(3))
            original_replace = notifier.os.replace
            results = []

            def controlled_replace(before, after):
                if threading.current_thread().name == 'first':
                    first_ready.set()
                    if not second_ready.wait(2):
                        raise TimeoutError('두 번째 작성자 대기 시간 초과')
                    try:
                        result = original_replace(before, after)
                        results.append(('first_saved', json.loads(target.read_text(encoding='utf-8'))))
                        return result
                    finally:
                        first_done.set()
                second_ready.set()
                if not first_done.wait(2):
                    raise TimeoutError('첫 번째 작성자 대기 시간 초과')
                return original_replace(before, after)

            def write(sequence):
                try:
                    notifier.atomic_json(target, {'sequence': sequence})
                    results.append((sequence, 'success'))
                except Exception as error:
                    results.append((sequence, type(error).__name__))

            with patch.object(notifier.os, 'replace', controlled_replace):
                first = threading.Thread(target=write, args=(1,), name='first')
                second = threading.Thread(target=write, args=(2,), name='second')
                first.start()
                self.assertTrue(first_ready.wait(2))
                second.start()
                first.join(3)
                second.join(3)
            self.assertFalse(first.is_alive() or second.is_alive())
            self.assertIn(('first_saved', {'sequence': 1}), results)
            self.assertIn((1, 'success'), results)
            self.assertIn((2, 'success'), results)
            self.assertEqual(json.loads(target.read_text(encoding='utf-8')), {'sequence': 2})
            self.assertEqual(sorted(path.name for path in Path(folder).iterdir()), ['state.json'])


class OrderTests(unittest.TestCase):
    def test_same_poll_uses_source_time_without_replacing_detection_time(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            sessions = root / 'sessions'
            sessions.mkdir()
            sent = []
            watcher = notifier.Watcher(sessions, root / 'work', sent.append)
            watcher.poll()
            for index in (1, 2, 3):
                rows = [{'type': 'session_meta', 'payload': {'id': 'child' + str(index)}},
                        {'type': 'turn_context', 'timestamp': '2020-01-01T00:00:0' + str(index) + 'Z',
                         'payload': {'model': 'model' + str(index), 'effort': 'medium'}}]
                (sessions / (str(index) + '.jsonl')).write_text(''.join(json.dumps(row) + '\n' for row in rows), encoding='utf-8')
            watcher.poll()
            self.assertEqual([row['target'] for row in sent], ['child1', 'child2', 'child3'])
            self.assertEqual([row['source_time'] for row in sent], ['2020-01-01T00:00:01Z', '2020-01-01T00:00:02Z', '2020-01-01T00:00:03Z'])
            self.assertTrue(all(row['time'] != row['source_time'] for row in sent))

    def test_invalid_and_missing_source_time_keep_their_detection_positions(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            sessions = root / 'sessions'
            sessions.mkdir()
            sent = []
            watcher = notifier.Watcher(sessions, root / 'work', sent.append)
            for sid, timestamp in [('late', '2020-01-01T00:00:02Z'), ('unknown', None),
                                   ('early', '2020-01-01T00:00:01Z'), ('invalid', '잘못된 시각'),
                                   ('equal', '2020-01-01T00:00:02Z')]:
                watcher.event(sid, {'model': sid}, source_time=timestamp)
            watcher.poll()
            self.assertEqual([row['target'] for row in sent], ['early', 'unknown', 'late', 'invalid', 'equal'])
            self.assertIsNone(sent[1]['source_time'])
            self.assertEqual(sent[3]['source_time'], '잘못된 시각')


class ReliabilityAppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qt = QApplication.instance() or QApplication([])

    def setUp(self):
        self.addCleanup(cleanup_qt_widgets, self)

    @unittest.skipUnless(os.name == 'nt', 'Windows 파일 공유 경계입니다.')
    def test_actual_monitor_survives_state_and_diagnostic_write_failures_then_recovers(self):
        from qt_test_support import wait_qt
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            sessions = root / 'sessions'
            sessions.mkdir()
            monitor = FastMonitor(sessions, root / 'data')
            notifier.Watcher(sessions, monitor.work, lambda _: None).poll()
            diagnostic = monitor.work / 'diagnostics.jsonl'
            diagnostic.touch()
            release_state = open_reader(monitor.work / 'state.json')
            release_diagnostic = open_reader(diagnostic, share_write=False)
            statuses, events = [], []
            monitor.status.connect(statuses.append)
            monitor.event.connect(events.append)
            monitor.start()
            released = False
            try:
                for _ in range(150):
                    wait_qt(10)
                    if statuses:
                        break
                self.assertTrue(monitor.isRunning(), str(statuses))
                failure = next(row for row in statuses if row.get('error'))
                self.assertIn('state.json', failure['error'])
                self.assertIn('diagnostics.jsonl', failure['diagnostic_error'])
                release_state()
                release_diagnostic()
                released = True
                rows = [{'type': 'session_meta', 'payload': {'id': 'recovered'}},
                        {'type': 'turn_context', 'payload': {'model': 'gpt-6.1-sol', 'effort': 'medium'}}]
                (sessions / 'recovered.jsonl').write_text(''.join(json.dumps(row) + '\n' for row in rows), encoding='utf-8')
                for _ in range(350):
                    wait_qt(10)
                    if events and (monitor.work / 'heartbeat.json').exists():
                        break
                self.assertEqual([event['target'] for event in events], ['recovered'])
                self.assertTrue(any(row.get('state') == '감시 중' for row in statuses))
                self.assertTrue((monitor.work / 'heartbeat.json').exists())
            finally:
                if not released:
                    release_state()
                    release_diagnostic()
                monitor.requestInterruption()
                self.assertTrue(monitor.wait(2000))

    def test_failed_controller_preparation_leaves_no_visible_orbit(self):
        with tempfile.TemporaryDirectory() as folder:
            settings = app_module.Settings(folder)
            (Path(folder) / 'title-cache.json').write_text('{', encoding='utf-8')
            created = []
            original = app_module.Controller.start_monitor

            def track(controller):
                created.append(controller)
                return original(controller)

            try:
                with patch.object(app_module.Controller, 'start_monitor', track):
                    with self.assertRaises(json.JSONDecodeError):
                        app_module.Controller(settings, start_usage=False)
                self.assertFalse(any(widget.isVisible() for widget in self.qt.topLevelWidgets()
                                     if isinstance(widget, app_module.OrbitWidget)))
                self.assertFalse(created[0].orbit.healthy)
            finally:
                for controller in created:
                    controller.close()

    @unittest.skipUnless(os.name == 'nt', 'Windows 파일 공유 경계입니다.')
    def test_record_error_survives_failed_diagnostic_write_inside_watcher_poll(self):
        from qt_test_support import wait_qt
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            sessions = root / 'sessions'
            sessions.mkdir()
            monitor = FastMonitor(sessions, root / 'data')
            notifier.Watcher(sessions, monitor.work, lambda _: None).poll()
            diagnostic = monitor.work / 'diagnostics.jsonl'
            diagnostic.touch()
            release = open_reader(diagnostic, share_write=False)
            (sessions / 'broken.jsonl').write_text('{bad}\n', encoding='utf-8')
            statuses = []
            monitor.status.connect(statuses.append)
            monitor.start()
            try:
                for _ in range(150):
                    wait_qt(10)
                    if statuses:
                        break
                failures = next((row.get('diagnostic_write_failures') for row in statuses
                                 if row.get('diagnostic_write_failures')), None)
                self.assertTrue(failures, str(statuses))
                self.assertIn('레코드 오류', failures[0]['error'])
                self.assertIn('diagnostics.jsonl', failures[0]['diagnostic_error'])
                QTest.qWait(40)
                self.assertTrue(monitor.isRunning())
            finally:
                release()
                monitor.requestInterruption()
                self.assertTrue(monitor.wait(2000))

    def test_failed_main_records_actual_pid_paths_stage_and_original_error(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            data = root / 'data'
            data.mkdir()
            sessions = root / 'sessions'
            sessions.mkdir()
            (data / 'title-cache.json').write_text('{', encoding='utf-8')
            source = Path(__file__).resolve().parents[1] / 'src' / 'app.py'
            completed = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(source),
                                        '--data-dir', str(data), '--sessions', str(sessions),
                                        '--smoke-report', str(root / 'failure.json')],
                                       cwd=source.parent, capture_output=True, text=True, encoding='utf-8', timeout=5)
            self.assertEqual(completed.returncode, 1, completed.stdout + completed.stderr)
            log = data / 'startup.jsonl'
            self.assertTrue(log.exists(), '시작 실패의 단계·경로 기록이 없습니다.')
            records = [json.loads(piece) for piece in log.read_text(encoding='utf-8').split('\n') if piece]
            failure = next(row for row in reversed(records) if row.get('error'))
            self.assertEqual(failure['data_dir'], str(data.resolve()))
            self.assertEqual(failure['sessions'], str(sessions.resolve()))
            self.assertGreater(failure['pid'], 0)
            self.assertIn('stage', failure)
            self.assertEqual(failure['stage'], 'monitor-preflight-failed')
            self.assertIn('Expecting property name', failure['error'])
            self.assertEqual((data / 'title-cache.json').read_text(encoding='utf-8'), '{')
            self.assertNotIn('reason', failure)

    def test_presentations_record_immediate_requests_without_private_text(self):
        with tempfile.TemporaryDirectory() as folder:
            controller = app_module.Controller(app_module.Settings(folder), start_worker=False)
            try:
                for identity in ('one', 'two', 'three'):
                    controller.receive({'id': identity, 'target': 'target-' + identity, 'time': 'detection-time',
                                        'source_time': '2020-01-01T00:00:01Z', 'after': {'model': identity, 'effort': 'medium'},
                                        'reason': '민감 본문 포함 금지', 'chat_name': '제목 기록 금지'})
                path = Path(folder) / 'notice-presentations.jsonl'
                self.assertTrue(path.exists(), '실제 표시 요청 기록이 없습니다.')
                raw = path.read_text(encoding='utf-8')
                rows = [json.loads(piece) for piece in raw.split('\n') if piece]
                self.assertEqual([row['target'] for row in rows], ['target-one', 'target-two', 'target-three'])
                self.assertEqual([row['id'] for row in rows], ['one', 'two', 'three'])
                self.assertEqual([row['model'] for row in rows], ['one', 'two', 'three'])
                self.assertEqual([row['queue_depth'] for row in rows], [0, 0, 0])
                self.assertEqual([row['visible_count'] for row in rows], [1, 2, 3])
                self.assertTrue(all(card.isVisible() for card in controller.notices.values()))
                self.assertTrue(all(row['event'] == 'display_requested' and row['user_confirmed'] is False
                                    and row['effort'] == 'medium' and row['event_time'] == 'detection-time'
                                    and row['source_time'] == '2020-01-01T00:00:01Z' and row['time'] for row in rows))
                self.assertNotIn('민감 본문', raw)
                self.assertNotIn('제목 기록 금지', raw)
            finally:
                controller.close()

    def test_failed_presentation_log_does_not_stop_independent_notices_or_hide_error(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / 'notice-presentations.jsonl').mkdir()
            controller = app_module.Controller(app_module.Settings(folder), start_worker=False)
            try:
                for identity in ('one', 'two'):
                    controller.receive({'id': identity, 'target': identity, 'after': {'model': identity}})
                controller.notices['one'].dismiss()
                QTest.qWait(5)
                self.assertEqual(controller.notice.event_id, 'two')
                self.assertTrue(controller.notice.isVisible())
                self.assertIn('표시 기록', controller.window.diagnostics.toPlainText())
            finally:
                controller.close()


if __name__ == '__main__':
    unittest.main()
