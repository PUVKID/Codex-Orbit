"""실제 Qt 위젯의 투명 배경과 시간에 따른 프레임 검사."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
import time
import subprocess
import threading
from concurrent.futures import ThreadPoolExecutor
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtCore import Qt, QPoint
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication
from app import Controller, OrbitWidget, Settings, event_description
from qt_test_support import FastMonitor, cleanup_qt_widgets, wait_qt
from renderer_test_support34 import motion_renderer_factory, LayoutRenderer


_SHUTDOWN_CODE = r'''
import json, sys, tempfile, time
from pathlib import Path
from PySide6.QtCore import QThread, QTimer
from PySide6.QtWidgets import QApplication
from app import Controller, Settings
app = QApplication([])
app.setQuitOnLastWindowClosed(False)
folder = tempfile.TemporaryDirectory()
# 이 회귀는 실제 감시 스레드 종료를 검사하며 3D 초기화는 별도 GPU 회귀에서 검사합니다.
import calendar_motion as motion
from PySide6.QtGui import QImage
static_frame = QImage(384, 384, QImage.Format.Format_ARGB32_Premultiplied)
static_frame.fill(0)
motion.set_calendar_motion_visible = lambda *args: None
motion.get_calendar_frame = lambda *args: QImage(static_frame)
c = Controller(Settings(folder.name), start_worker=False)
class SlowWorker(QThread):
    def run(self):
        self.msleep(550)
worker = SlowWorker()
c.monitor = worker
c.monitor_enabled = True
ticks = []
observations = []
pulse = QTimer()
pulse.timeout.connect(lambda: ticks.append(time.monotonic()))
pulse.start(10)
app.aboutToQuit.connect(lambda: observations.append({'running': worker.isRunning(), 'ticks': len(ticks), 'closing': c.closing}))
worker.start()
def quit_request():
    if sys.argv[1] == 'direct':
        app.quit()
    else:
        c.orbit.quit_app()
    # 종료 중 늦게 도착한 정상 신호나 재시도가 감시를 되살리면 안 됩니다.
    c.status({'state': '감시 중', 'time': 'late'})
    c.restart_dead_monitor()
QTimer.singleShot(50, quit_request)
QTimer.singleShot(2500, lambda: app.exit(3))
exit_code = app.exec()
running = worker.isRunning()
c.close()
folder.cleanup()
ok = exit_code == 0 and not running and observations and not observations[0]['running'] and observations[0]['ticks'] >= 25 and observations[0]['closing']
gpu_not_started = 'calendar_renderer' not in sys.modules and 'moderngl' not in sys.modules and not motion.calendar_motion_status().get('running', False)
assert gpu_not_started, '종료 회귀에서 GPU가 시작되면 안 됩니다.'
print(json.dumps({'ok': bool(ok), 'observations': observations, 'worker_running_after_exec': running, 'gpu_not_started': gpu_not_started}, ensure_ascii=False))
sys.exit(0 if ok else 1)
'''


class _ShutdownSubprocessBatch:
    """현재 검사 클래스의 두 독립 자식만 동시에 실행하고 각각 정리합니다."""
    def __init__(self, code):
        self.processes = {}
        self.closing = threading.Event()
        self.pool = ThreadPoolExecutor(max_workers=2)
        self.futures = {mode: self.pool.submit(self.run, code, mode) for mode in ('direct', 'ui')}

    @staticmethod
    def kill_tree(process):
        if process.poll() is not None:
            return
        try:
            killed = subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'],
                                    capture_output=True, timeout=2)
            if killed.returncode and process.poll() is None:
                raise RuntimeError('종료 검사 자식 트리 정리 실패: ' + repr(killed.stdout + killed.stderr))
        except Exception:
            if process.poll() is None:
                process.kill()
            raise

    def run(self, code, mode):
        started = time.monotonic()
        argv = [sys.executable, '-B', '-X', 'utf8', '-c', code, mode]
        process = subprocess.Popen(argv, cwd=Path(__file__).resolve().parents[1] / 'src',
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                   text=True, encoding='utf-8')
        self.processes[mode] = process
        try:
            if self.closing.is_set():
                self.kill_tree(process)
            stdout, stderr = process.communicate(timeout=max(0, started + 8 - time.monotonic()))
            return subprocess.CompletedProcess(argv, process.returncode, stdout, stderr)
        except subprocess.TimeoutExpired as error:
            try:
                self.kill_tree(process)
            finally:
                stdout, stderr = process.communicate(timeout=2)
                error.output, error.stderr = stdout, stderr
                error.timeout = 8
                error.add_note('종료 검사 모드: ' + mode + '\n표준출력 원문:\n' + stdout
                               + '\n표준오류 원문:\n' + stderr)
            raise
        except Exception:
            self.kill_tree(process)
            process.communicate(timeout=2)
            raise

    def close(self):
        # 단일 검사만 선택했거나 한쪽이 실패한 경우에도 미사용 자식을 남기지 않습니다.
        self.closing.set()
        errors = []
        for process in list(self.processes.values()):
            try:
                self.kill_tree(process)
            except Exception as error:
                errors.append(error)
        self.pool.shutdown(wait=True, cancel_futures=True)
        if errors:
            raise errors[0]


class AppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])
        cls.shutdown_batch = None
        cls.addClassCleanup(cls.close_shutdown_batch)
        cls.shutdown_batch = _ShutdownSubprocessBatch(_SHUTDOWN_CODE)

    @classmethod
    def close_shutdown_batch(cls):
        if cls.shutdown_batch is not None:
            cls.shutdown_batch.close()
            cls.shutdown_batch = None

    def setUp(self):
        # 첫 모션 회귀는 운영 프로세스 경로를 그대로 검사합니다. 나머지는 UI/알림 fixture입니다.
        if self._testMethodName!='test_transparent_topmost_animated_frames':
            self.enterContext(motion_renderer_factory(LayoutRenderer))
        # 개별 시험의 cleanup이 끝난 뒤 마지막으로 Qt 자원을 정리합니다.
        self.addCleanup(cleanup_qt_widgets, self)

    def test_transparent_topmost_animated_frames(self):
        with tempfile.TemporaryDirectory() as name:
            widget = OrbitWidget(Settings(Path(name)), lambda: None, lambda: None)
            self.addCleanup(widget.close)
            self.assertTrue(widget.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground))
            self.assertTrue(widget.windowFlags() & Qt.WindowType.WindowStaysOnTopHint)
            from calendar_motion import calendar_motion_status, get_calendar_error, prepare_calendar_motion
            # 실제 main과 같은 최대5초 준비 뒤 표시 이후의 새 프레임 두 개를 별도로 검사합니다.
            preparation_started=time.monotonic()
            preparation=prepare_calendar_motion(5.0)
            preparation_seconds=time.monotonic()-preparation_started
            self.assertTrue(preparation['ready'],preparation)
            print('실제 GPU 준비초',preparation_seconds,flush=True)
            baseline=calendar_motion_status().get('render_count',0)
            widget.show()
            deadline = time.monotonic() + 2
            while calendar_motion_status().get('render_count', 0) < baseline+2 and time.monotonic() < deadline:
                wait_qt(20)
            self.assertFalse(get_calendar_error())
            self.assertGreaterEqual(calendar_motion_status().get('render_count', 0), baseline+2)
            first = widget.grab().toImage()
            wait_qt(100)
            second = widget.grab().toImage()
            self.assertEqual(first.pixelColor(0, 0).alpha(), 0)
            self.assertNotEqual(hashlib.sha256(bytes(first.constBits())).digest(),
                                hashlib.sha256(bytes(second.constBits())).digest())

    def test_detail_preserves_reason_and_evidence(self):
        event = {'target': 'abc', 'before': None, 'after': {'model': 'm', 'effort': 'high'},
                 'reason': '공개 이유', 'evidence': '로컬 관측', 'role': 'build', 'parent': 'p', 'time': 'now'}
        text = event_description(event)
        for value in ('abc', '이전 기록 없음', 'm', 'high', '공개 이유', '로컬 관측', 'build', 'p'):
            self.assertIn(value, text)

    def test_short_reason_skips_delegation_preface_without_rewriting(self):
        from app import short_reason
        reason = '누락 검토를 별도 작업자에게 맡기겠습니다. 새 검증자는 승인된 25개 조작 표면과 기존 기능의 보존 기준을 대조합니다. 전체 원문은 보존합니다.'
        self.assertEqual(short_reason({'reason':reason}), '새 검증자는 승인된 25개 조작 표면과 기존 기능의 보존 기준을 대조합니다.')
        self.assertEqual(short_reason({'reason':reason,'short_reason':'승인된 명시 이유'}), '승인된 명시 이유')

    def test_short_reason_extracts_actual_assignment_purpose_after_build_report(self):
        from app import short_reason
        reason = ('새 3차 EXE를 실행했고, 단일 실행본과 설치본 모두 투명 배경·회전 동작 검사를 통과했습니다. '
                  '설치 후 제거해도 적용한 MD와 백업이 보존되는 것도 확인했습니다.\n\n'
                  '이제 별도 자식 작업 `/root/verify_orbit_v3`를 **미배정 → verifier · gpt-6.1-sol · high**로 배정합니다. '
                  'Astra가 수정한 제목 연결·공개 이유·알림 클릭 동작을 구현자와 독립적으로 검사하기 위한 배정입니다. '
                  '이 호출로 새 실제 알림을 발생시키며, main 자체의 모델 변경은 아닙니다. '
                  '검증자는 제품 파일을 수정하지 않고 실제 기록과 배포본을 검사합니다.')
        event = {'reason': reason}
        self.assertEqual(short_reason(event), 'Astra가 수정한 제목 연결·공개 이유·알림 클릭 동작을 구현자와 독립적으로 검사하기 위한 배정입니다.')
        self.assertEqual(event['reason'], reason)
        self.assertEqual(short_reason({**event, 'short_reason':'부모가 명시한 간결한 이유'}), '부모가 명시한 간결한 이유')

    def test_short_reason_extracts_actual_astra_selection_cause(self):
        from app import short_reason
        reason = ('별도 작업자를 **미배정 → escalate / `gpt-6-astra` / medium**으로 배정합니다. '
                  '대상은 「🔄 모델 변경 EXE Project」의 3차 제목·이유 연결 및 UI 개선입니다. '
                  '기존 구현에서 실제 제목 누락과 이유 연결 실패가 확인돼 Astra의 재검토를 선택했습니다. '
                  '실제 배정 모델은 이후 로컬 실행 기록으로 대조하겠습니다.')
        self.assertEqual(short_reason({'reason':reason}), '기존 구현에서 실제 제목 누락과 이유 연결 실패가 확인돼 Astra의 재검토를 선택했습니다.')

    def test_settings_roundtrip(self):
        with tempfile.TemporaryDirectory() as name:
            settings = Settings(Path(name))
            settings.values['position'] = [-800, 200]
            settings.save()
            self.assertEqual(Settings(Path(name)).values['position'], [-800, 200])

    def test_notice_burst_displays_three_immediately_and_completes_independently(self):
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                for identity in ('first', 'second', 'third'):
                    c.receive({'id': identity, 'target': identity, 'after': {'model': 'm'}, 'reason': identity})
                from app import Notice
                cards = {w.event_id: w for w in self.app.topLevelWidgets()
                         if isinstance(w, Notice) and w.isVisible()}
                self.assertEqual(set(cards), {'first', 'second', 'third'})
                cards['first'].dismiss()
                self.assertTrue(cards['second'].isVisible())
                self.assertTrue(cards['third'].isVisible())
                QTest.mouseClick(cards['second'], Qt.MouseButton.LeftButton, pos=QPoint(20, 20))
                self.assertEqual(c.window.history.currentItem().data(Qt.ItemDataRole.UserRole)['id'], 'second')
                self.assertTrue(cards['third'].isVisible())
                cards['third'].timer.timeout.emit()
                self.assertFalse(cards['third'].isVisible())
            finally:
                c.close()

    def test_notice_cap_shows_newest_immediately_and_preserves_history(self):
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                from PySide6.QtCore import QSignalBlocker
                # 이력 준비 중의 상세 투영만 묶고 실제 알림·삽입·삭제는 모두 수행합니다.
                signals_were_blocked = c.window.history.signalsBlocked()
                with QSignalBlocker(c.window.history):
                    for i in range(106):
                        c.receive({'id': str(i), 'target': str(i), 'after': {'model': 'm'}})
                self.assertEqual(c.window.history.signalsBlocked(), signals_were_blocked)
                c.window.select_event(c.window.history.currentItem(), None)
                self.assertEqual(len(c.notices), 8)
                self.assertEqual(list(c.notices), [str(i) for i in range(98, 106)])
                self.assertTrue(all(card.isVisible() for card in c.notices.values()))
                self.assertEqual(c.window.history.count(), 106)
                self.assertIn('98', c.notice.queue_hint.text())
                self.assertIn('이력', c.notice.queue_hint.text())
                self.assertIn('98', c.window.notice_summary.text())
                self.assertTrue(c.replay_event('0'))
                self.assertTrue(c.notices['0'].isVisible())
                self.assertEqual(len(c.notices), 8)
            finally:
                c.close()

    def test_replay_updates_same_card_and_manual_hold_keeps_other_cards(self):
        with tempfile.TemporaryDirectory() as name:
            settings = Settings(name)
            settings.values['notice_timeout_ms'] = 0
            c = Controller(settings, start_worker=False)
            try:
                for identity in ('first', 'second'):
                    c.receive({'id': identity, 'target': identity, 'after': {'model': 'm'}})
                self.assertTrue(c.replay_event('second'))
                self.assertEqual(set(c.notices), {'first', 'second'})
                self.assertTrue(all(not card.timer.isActive() for card in c.notices.values()))
                c.notices['first'].dismiss()
                self.assertTrue(c.notices['second'].isVisible())
                self.assertFalse(c.notices['second'].timer.isActive())
            finally:
                c.close()

    def test_notice_duplicate_enrichment_and_expiry_keep_other_card_deadline(self):
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                first = {'id': 'one', 'target': 'one', 'after': {'model': 'm'}}
                c.receive(first)
                one = c.notices['one']
                one.timer.start(12000)
                c.receive({**first, 'chat_name': '갱신된 제목'})
                c.receive({**first, 'id': 'two'})
                self.assertIs(c.notices['one'], one)
                self.assertEqual(one.title.text(), '갱신된 제목')
                remaining = one.timer.remainingTime()
                c.refresh_history([{**first, 'chat_name': '보강 제목', 'reason': '보강 이유'}])
                self.assertEqual(one.title.text(), '보강 제목')
                self.assertIn('보강 이유', one.text.text())
                self.assertLessEqual(one.timer.remainingTime(), remaining)
                c.notices['two'].timer.timeout.emit()
                self.assertEqual(set(c.notices), {'one'})
                self.assertTrue(one.isVisible())
                self.assertTrue(one.timer.isActive())
            finally:
                c.close()

    def test_notice_count_fits_once_per_card_with_latest_same_height_screen(self):
        from PySide6.QtCore import QRect
        from app import Notice
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                original_rect = QRect(0, 0, 1000, 1000)
                screen = SimpleNamespace(availableGeometry=lambda: original_rect)
                with patch('app.QApplication.screenAt', return_value=screen):
                    for identity in ('one', 'two'):
                        c.receive({'id': identity, 'target': identity, 'after': {'model': 'm'}})
                latest_rect = QRect(-500, 100, 1000, 1000)
                screen = SimpleNamespace(availableGeometry=lambda: latest_rect)
                calls = []
                original_fit = Notice.fit_content

                def record_fit(card, rect=None):
                    calls.append((card.event_id, QRect(rect) if rect is not None else None))
                    return original_fit(card, rect)

                with patch('app.QApplication.screenAt', return_value=screen), patch.object(Notice, 'fit_content', record_fit):
                    c.update_notice_count()
                self.assertEqual(calls, [(identity, latest_rect) for identity in ('one', 'two')])
                for card in c.notices.values():
                    self.assertEqual(card.available_rect, latest_rect)
                    self.assertTrue(latest_rect.contains(card.geometry()))
                    self.assertEqual(card.queue_hint.text(), c.window.notice_summary.text())
            finally:
                c.close()

    def test_notice_layout_stacks_and_overlaps_inside_available_screen(self):
        from PySide6.QtCore import QRect
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                c.orbit.move(9000, 9000)
                for identity in ('one', 'two', 'three'):
                    c.receive({'id': identity, 'target': identity, 'after': {'model': 'm'}})
                for rect in (QRect(-1600, -900, 1500, 1600), QRect(0, 0, 700, 320)):
                    with self.subTest(rect=rect):
                        screen = SimpleNamespace(availableGeometry=lambda: rect)
                        with patch('app.QApplication.screenAt', return_value=screen):
                            c.layout_notices()
                        cards = list(c.notices.values())
                        self.assertEqual(len({(card.x(), card.y()) for card in cards}), 3)
                        for card in cards:
                            self.assertTrue(rect.contains(card.geometry()))
                        if rect.height() == 1600:
                            self.assertLess(cards[0].geometry().bottom(), cards[1].y())
                            self.assertLess(cards[1].geometry().bottom(), cards[2].y())
                        else:
                            self.assertTrue(all(card.height() <= rect.height() for card in cards))
                            self.assertGreater(sum(card.height() for card in cards), rect.height())
                            self.assertTrue(cards[0].geometry().intersects(cards[1].geometry()))
            finally:
                c.close()

    def test_all_three_notice_clicks_select_their_exact_original_ids(self):
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                for identity in ('one', 'two', 'three'):
                    c.receive({'id': identity, 'target': identity, 'after': {'model': identity}})
                for identity in ('two', 'one', 'three'):
                    QTest.mouseClick(c.notices[identity], Qt.MouseButton.LeftButton, pos=QPoint(20, 20))
                    self.assertEqual(c.window.history.currentItem().data(Qt.ItemDataRole.UserRole)['id'], identity)
                    self.assertNotIn(identity, c.notices)
            finally:
                c.close()

    def test_notice_strength_labels_keep_every_raw_setting_and_unknown_value(self):
        from app import Notice
        for raw, label in [('none', '없음'), ('minimal', '최소'), ('low', '낮음'),
                           ('medium', '보통'), ('high', '높음'), ('xhigh', '매우 높음'), ('ultra', '최고')]:
            self.assertEqual(Notice.setting_label({'model': 'gpt-6.1-sol', 'effort': raw}),
                             'gpt-6.1-sol\n추론 ' + label + ' (' + raw + ')')
        self.assertEqual(Notice.setting_label({'model': 'unknown-model', 'effort': 'future'}),
                         'unknown-model\n추론 future')

    def test_notice_close_button_has_readable_content_and_closes_only_its_card(self):
        from PySide6.QtWidgets import QPushButton, QStyle, QStyleOptionButton
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                for identity in ('one', 'two'):
                    c.receive({'id': identity, 'target': identity, 'after': {'model': identity}})
                button = c.notices['one'].findChild(QPushButton)
                button.ensurePolished()
                c.notices['one'].layout().activate()
                self.assertGreaterEqual(button.height(), 30, '테마 적용 뒤에도 닫기 클릭 영역의 높이를 유지합니다.')
                option = QStyleOptionButton()
                button.initStyleOption(option)
                rect = button.style().subElementRect(QStyle.SubElement.SE_PushButtonContents, option, button)
                self.assertGreaterEqual(rect.width(), button.fontMetrics().horizontalAdvance(button.text()))
                self.assertGreaterEqual(rect.height(), button.fontMetrics().height())
                QTest.mouseClick(button, Qt.MouseButton.LeftButton)
                self.assertNotIn('one', c.notices)
                self.assertTrue(c.notices['two'].isVisible())
            finally:
                c.close()

    def test_closing_controller_stops_and_hides_every_notice(self):
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            for identity in ('one', 'two', 'three'):
                c.receive({'id': identity, 'target': identity, 'after': {'model': 'm'}})
            cards = list(c.notices.values())
            c.close()
            self.assertFalse(c.notices)
            self.assertTrue(all(not card.isVisible() and not card.timer.isActive() for card in cards))
            c.receive({'id': 'late'})
            self.assertFalse(c.notices)

    def test_notice_explains_change_category_strength_and_preserves_raw_values(self):
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                before = {'model': 'gpt-6.1-sol', 'effort': 'medium'}
                cases = [({'model': 'gpt-6-astra', 'effort': 'medium'}, '모델 변경', '보통 (medium)'),
                         ({'model': 'gpt-6.1-sol', 'effort': 'high'}, '추론 강도 변경', '높음 (high)'),
                         ({'model': 'gpt-6-astra', 'effort': 'xhigh'}, '모델·추론 변경', '매우 높음 (xhigh)')]
                for index, (after, category, strength) in enumerate(cases):
                    with self.subTest(after=after):
                        c.receive({'id': str(index), 'chat_name': '정확한 제목', 'target': str(index),
                                   'before': before, 'after': after})
                        card = c.notice
                        self.assertEqual(card.category.text(), '🔄 ' + category)
                        self.assertIn(after['model'], card.after_value.text())
                        self.assertIn(strength, card.after_value.text())
                        self.assertIn('보통 (medium)', card.effort_previous.text())
                        self.assertEqual(card.text.text(), '이유: 이유가 기록되지 않았습니다.')
                        self.assertEqual(card.title.text(), '정확한 제목')
                        self.assertTrue(card.testAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating))
            finally:
                c.close()

    def test_watchdog_marks_stalled_worker_without_wait_or_restart(self):
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                c.monitor_enabled = True
                c.last_monitor_progress = time.monotonic() - 21
                c.monitor = SimpleNamespace(isRunning=lambda: True)
                with patch.object(c, 'start_monitor', side_effect=AssertionError('실행 중인 작업자 재시작 금지')):
                    c.check_monitor_health()
                self.assertFalse(c.orbit.healthy)
                self.assertIn('지연', c.window.summary.text())
                c.status({'state': '감시 중', 'time': 'now'})
                self.assertTrue(c.orbit.healthy)
            finally:
                c.monitor = None
                c.close()

    def test_dead_worker_retries_are_bounded(self):
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                c.monitor_enabled = True
                c.monitor = SimpleNamespace(isRunning=lambda: False)
                with patch.object(c, 'start_monitor') as restart:
                    for _ in range(8):
                        c.check_monitor_health()
                        c.monitor_retry_timer.stop()
                        c.restart_dead_monitor()
                self.assertEqual(restart.call_count, 3)
                self.assertIn('중단', c.window.summary.text())
            finally:
                c.monitor = None
                c.close()

    def test_queued_notice_click_still_opens_its_exact_event_after_history_eviction(self):
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                c.receive({'id': 'first', 'target': 'first', 'after': {'model': 'original'}})
                from PySide6.QtCore import QSignalBlocker
                # 이력 준비 중의 상세 투영만 묶고 실제 알림·삽입·삭제는 모두 수행합니다.
                signals_were_blocked = c.window.history.signalsBlocked()
                with QSignalBlocker(c.window.history):
                    for i in range(501):
                        c.window.add_event({'id': str(i), 'target': str(i), 'after': {'model': 'later'}})
                self.assertEqual(c.window.history.signalsBlocked(), signals_were_blocked)
                c.window.select_event(c.window.history.currentItem(), None)
                QTest.mouseClick(c.notice, Qt.MouseButton.LeftButton, pos=QPoint(20, 20))
                self.assertEqual(c.window.history.currentItem().data(Qt.ItemDataRole.UserRole)['id'], 'first')
                self.assertIn('original', c.window.detail.toPlainText())
            finally:
                c.close()

    def test_real_finished_worker_signal_reports_failure_without_waiting_watchdog(self):
        from qt_test_support import wait_qt
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(name), start_worker=False)
            try:
                # 감시기 생성 실패를 주입해 실제 QThread.finished 연결을 검사합니다.
                with patch('app.Watcher', side_effect=RuntimeError('제어된 감시기 시작 실패')):
                    c.start_monitor()
                    for _ in range(50):
                        wait_qt(10)
                        if c.monitor_retry_timer.isActive():
                            break
                self.assertFalse(c.monitor.isRunning())
                self.assertTrue(c.monitor_retry_timer.isActive())
                self.assertIn('중단', c.window.summary.text())
            finally:
                c.close()

    def check_shutdown_subprocess(self, mode):
        self.assertTrue(hasattr(Controller, 'request_quit'), '작업자 종료 전에 앱을 종료하지 않는 비동기 종료 경로가 필요합니다.')
        completed = self.__class__.shutdown_batch.futures[mode].result()
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
        self.assertTrue(json.loads(completed.stdout)['ok'])

    def test_ui_quit_waits_asynchronously_for_actual_worker_finished(self):
        self.check_shutdown_subprocess('ui')

    def test_direct_qapp_quit_is_guarded_until_worker_finished(self):
        self.check_shutdown_subprocess('direct')

    def test_parent_title_cache_and_provenance(self):
        from core import title_catalog, resolve_title
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            (root / 'index.jsonl').write_text('{"id":"parent","thread_name":"오래된 제목"}\n', encoding='utf-8')
            (root / 'title-cache.json').write_text(json.dumps({'source':'Codex app list_threads','observed_at':'2026-10-24T08:03:54Z','titles':{'parent':'🔄 FlipRing Project'}}), encoding='utf-8')
            catalog = title_catalog(root / 'index.jsonl', root / 'title-cache.json')
            value = resolve_title({'target':'child','parent':'parent','agent_path':'/root/verify'}, catalog)
            self.assertEqual(value['chat_name'], '🔄 FlipRing Project')
            self.assertEqual(value['title_target'], 'parent')
            self.assertIn('list_threads', value['title_source'])
            self.assertEqual(value['task_name'], 'verify')

    def test_notice_click_opens_its_event_and_keeps_reason(self):
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(Path(name)), start_worker=False)
            try:
                old = {'id':'old','target':'one','chat_name':'정확한 채팅','before':None,'after':{'model':'gpt-6-astra','effort':'medium'},'reason':'누락된 제목 연결을 수정합니다.'}
                c.receive(old)
                c.window.add_event({**old,'id':'new','target':'two'})
                self.assertIn(old['reason'], c.notice.text.text())
                self.assertGreaterEqual(c.notice.timer.interval(), 30000)
                QTest.mouseClick(c.notice, Qt.MouseButton.LeftButton, pos=QPoint(20,20))
                self.assertEqual(c.window.history.currentItem().data(Qt.ItemDataRole.UserRole)['id'],'old')
                self.assertFalse(c.window.detail.isVisible())
            finally:
                c.close()

    def test_hold_notice_and_history_refresh_do_not_duplicate(self):
        with tempfile.TemporaryDirectory() as name:
            settings = Settings(Path(name))
            settings.values['notice_timeout_ms'] = 0
            c = Controller(settings, start_worker=False)
            try:
                event = {'id':'hold','target':'child','parent':'p','before':None,'after':{'model':'m','effort':'high'},'reason':'확인 불가'}
                c.receive(event)
                self.assertFalse(c.notice.timer.isActive())
                c.refresh_history([{**event,'chat_name':'늦게 확인한 제목','reason':'정확히 연결한 이유'}])
                self.assertEqual(c.window.history.count(), 1)
                self.assertIn('정확히 연결한 이유',c.window.detail.toPlainText())
                self.assertTrue(c.replay_event('hold'))
                # 재표시는 이유에 섞지 않고 작은 헤더에서 구분합니다.
                self.assertIn('기록 다시 보기', c.notice.category.text())
            finally:
                c.close()

    def test_notice_wrap_allocates_height_for_final_reason_line(self):
        from PySide6.QtGui import QFont, QFontDatabase
        from app import asset
        old_font = self.app.font()
        from typography import app_font
        self.app.setFont(app_font())
        with tempfile.TemporaryDirectory() as name:
            c = Controller(Settings(Path(name)), start_worker=False)
            try:
                event = {'id':'wrap','target':'child','parent':'parent','chat_name':'정확한 채팅 제목','before':None,
                         'after':{'model':'gpt-6.1-sol','effort':'high'},
                         'reason':'새 검증자는 미배정 → verifier · gpt-6.1-sol · high이며, 구현 중인 파일을 수정하지 않고 승인된 25개 조작 표면과 기존 기능의 보존 기준을 대조합니다.'}
                c.receive(event)
                QTest.qWait(20)
                self.assertGreaterEqual(c.notice.text.height(), c.notice.text.heightForWidth(c.notice.text.width()))
                c.refresh_history([{**event,'reason':event['reason'] + ' 독립 결과도 확인합니다.'}])
                QTest.qWait(20)
                self.assertGreaterEqual(c.notice.text.height(), c.notice.text.heightForWidth(c.notice.text.width()))
            finally:
                c.close()
                self.app.setFont(old_font)

    def test_history_receives_remaining_window_height(self):
        with tempfile.TemporaryDirectory() as name:
            controller = Controller(Settings(Path(name)), start_worker=False)
            try:
                controller.show()
                QTest.qWait(80)
                self.assertLess(controller.window.summary.height(), 100)
                if self.app.platformName() == 'windows':
                    self.assertGreater(controller.window.history.parentWidget().height(), 450)
                else:
                    # 플랫폼별 글꼴·여백 수치와 무관하게 이력이 남은 세로 영역을 모두 채워야 합니다.
                    split = controller.window.history.parentWidget()
                    page = split.parentWidget()
                    layout = page.layout()
                    margins = layout.contentsMargins()
                    available = (page.height() - margins.top() - margins.bottom()
                                 - controller.window.summary.height() - controller.window.notice_summary.height()
                                 - layout.spacing() * 2)
                    self.assertGreater(available, 0)
                    self.assertEqual(split.height(), available)
            finally:
                controller.close()

    def test_worker_to_gui_change_and_click_details(self):
        from qt_test_support import wait_qt
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            sessions = root / 'codex' / 'sessions'
            sessions.mkdir(parents=True)
            log = sessions / 'sample.jsonl'
            def append(record):
                with log.open('a', encoding='utf-8') as handle:
                    handle.write(json.dumps(record) + '\n')
            append({'type': 'session_meta', 'payload': {'id': 'sample'}})
            append({'type': 'turn_context', 'payload': {'model': 'before', 'effort': 'medium'}})
            (sessions.parent / 'session_index.jsonl').write_text('{"id":"sample","thread_name":"시험 채팅"}\n', encoding='utf-8')
            settings = Settings(root / 'data')
            settings.values['sessions'] = str(sessions)
            with patch('app.Monitor', FastMonitor):
                controller = Controller(settings, start_usage=False)
            try:
                for _ in range(100):
                    wait_qt(30)
                    if (controller.monitor.work / 'heartbeat.json').exists():
                        break
                self.assertTrue((controller.monitor.work / 'heartbeat.json').exists())
                self.assertEqual(controller.window.history.count(), 0)
                append({'type': 'turn_context', 'payload': {'model': 'after', 'effort': 'high'}})
                for _ in range(150):
                    wait_qt(30)
                    if controller.window.history.count():
                        break
                self.assertEqual(controller.window.history.count(), 1)
                self.assertTrue(controller.notice.isVisible())
                self.assertIn('시험 채팅', controller.window.detail.toPlainText())
                self.assertIn('after / high', controller.window.detail.toPlainText())
                QTest.mouseClick(controller.orbit, Qt.MouseButton.LeftButton, pos=QPoint(74, 74))
                self.assertTrue(controller.window.isVisible())
            finally:
                worker = controller.monitor
                controller.close()
                if worker is not None:
                    # 시험 임시 폴더를 없애기 전에 시험 실행기에서만 작업자 정리를 기다립니다.
                    self.assertTrue(worker.wait(2000))


def load_tests(loader, standard_tests, pattern):
    """검사 ID와 다른 메서드 순서를 유지하고 두 종료 결과만 마지막에 확인합니다."""
    groups = []
    shutdown_names = {'test_direct_qapp_quit_is_guarded_until_worker_finished',
                      'test_ui_quit_waits_asynchronously_for_actual_worker_finished'}
    for group in standard_tests:
        tests = list(group)
        if tests and all(isinstance(test, AppTests) for test in tests):
            tests = ([test for test in tests if test._testMethodName not in shutdown_names]
                     + [test for test in tests if test._testMethodName in shutdown_names])
        groups.append(loader.suiteClass(tests))
    return loader.suiteClass(groups)


if __name__ == '__main__':
    unittest.main()
