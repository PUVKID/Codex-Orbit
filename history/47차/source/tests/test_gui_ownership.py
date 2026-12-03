"""worker의 순환 수집과 GUI 소유 자원의 종료 경계를 검사합니다."""
import gc
from pathlib import Path
import sys
import tempfile
import threading
import unittest
import weakref
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import shiboken6
from PySide6.QtCore import QCoreApplication, QEvent, QThread, Qt
from PySide6.QtWidgets import QApplication
from app import Controller, Monitor, Notice, Settings
from qt_test_support import cleanup_qt_widgets
from renderer_test_support34 import motion_renderer_factory, LayoutRenderer


class CollectWorker(QThread):
    def run(self):
        gc.collect()


class CallbackOwner:
    def open(self, *_):
        pass


class GuiOwnershipTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.enterContext(motion_renderer_factory(LayoutRenderer))
        self.addCleanup(cleanup_qt_widgets, self)

    def test_notice_cycle_survives_worker_gc_and_is_destroyed_on_gui_thread(self):
        owner = CallbackOwner()
        notice = owner.notice = Notice(owner.open)
        reference = weakref.ref(notice)
        destroyed = []
        notice.destroyed.connect(lambda *_: destroyed.append(threading.get_ident()),
                                 Qt.ConnectionType.DirectConnection)
        enabled, threshold = gc.isenabled(), gc.get_threshold()
        try:
            self.assertFalse(shiboken6.ownedByPython(notice),
                             '순환 참조가 있는 알림의 C++ 수명은 GUI 부모가 소유해야 합니다.')
            self.assertIsNotNone(notice.parentWidget())
            self.assertTrue(notice.isWindow())
            self.assertTrue(notice.windowFlags() & Qt.WindowType.Tool)
            del notice, owner
            worker = CollectWorker()
            worker.start()
            self.assertTrue(worker.wait(1000))
            self.assertIsNotNone(reference())
            self.assertFalse(destroyed, 'worker 수집이 GUI 알림을 파괴하면 안 됩니다.')
        finally:
            remaining = reference()
            if remaining is not None and shiboken6.isValid(remaining):
                remaining.deleteLater()
            QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        self.assertEqual(destroyed, [threading.get_ident()])
        self.assertEqual((gc.isenabled(), gc.get_threshold()), (enabled, threshold))

    def test_controller_close_releases_windows_timers_and_replaced_usage(self):
        for _ in range(2):
            with tempfile.TemporaryDirectory() as folder:
                controller = Controller(Settings(folder), start_worker=False, start_usage=False)
                try:
                    controller.receive({'id': '소유권 검사', 'after': {'model': '검사'}})
                    owner = controller.window.parentWidget()
                    self.assertIsNotNone(owner)
                    resources = [controller.window, controller.orbit, controller.notice,
                                 controller.monitor_health_timer, controller.monitor_retry_timer,
                                 controller.usage]
                    for value in resources:
                        self.assertIs(value.parent(), owner)
                        self.assertFalse(shiboken6.ownedByPython(value))
                    prior_usage = controller.usage
                    with patch.object(type(prior_usage), 'start'):
                        controller.restart_usage()
                    self.assertIs(controller.usage.parent(), owner)
                    self.assertFalse(shiboken6.ownedByPython(controller.usage))
                    resources.extend((prior_usage, controller.usage, owner))
                    controller.close()
                    controller.close()
                    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
                    self.assertTrue(all(not shiboken6.isValid(value) for value in resources))
                finally:
                    controller.close()

    def test_close_keeps_gui_owner_until_running_worker_finishes(self):
        released = threading.Event()

        class WaitingWorker(QThread):
            def run(self):
                released.wait(1)

        with tempfile.TemporaryDirectory() as folder:
            controller = Controller(Settings(folder), start_worker=False, start_usage=False)
            worker = WaitingWorker()
            controller.monitor = worker
            owner = controller.window.parentWidget()
            try:
                self.assertIsNotNone(owner)
                worker.start()
                controller.close()
                QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
                self.assertTrue(shiboken6.isValid(owner))
                self.assertTrue(worker.isRunning())
                self.assertIsNone(worker.parent(), '실행 중인 QThread를 GUI 소유자로 강제 이동하지 않습니다.')
                released.set()
                self.assertTrue(worker.wait(1000))
                self.app.processEvents()
                QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
                self.assertFalse(shiboken6.isValid(owner))
                self.assertTrue(shiboken6.isValid(worker), '외부 참조가 남은 종료 작업자를 먼저 파괴하면 안 됩니다.')
                self.assertTrue(worker.wait(0))
                self.assertIsNone(controller.monitor)
            finally:
                released.set()
                if shiboken6.isValid(worker):
                    worker.wait(1000)
                controller.close()

    def test_pending_monitor_callbacks_are_removed_with_closed_receiver(self):
        calls = []

        class BurstMonitor(Monitor):
            def run(self):
                # sys.setprofile은 스레드별이므로 worker가 직접 UI를 호출하는 경우도 관측합니다.
                worker_profile = sys.getprofile()
                try:
                    sys.setprofile(observe)
                    self.enriched.emit([])
                    self.status.emit({'state': '검사 중'})
                    self.event.emit({'id': '종료 전 예약', 'after': {'model': '검사'}})
                finally:
                    sys.setprofile(worker_profile)

        # 메서드를 재정의하면 PySide 수신 경로가 달라지므로 실제 제품 함수를 그대로 관측합니다.
        watched = {getattr(Controller, name).__code__ for name in
                   ('refresh_history', 'status', 'receive', 'check_monitor_health')}
        previous_profile = sys.getprofile()

        def observe(frame, event, argument):
            if event == 'call' and frame.f_code in watched:
                calls.append((frame.f_code.co_name, threading.get_ident()))

        with tempfile.TemporaryDirectory() as folder:
            controller = None
            try:
                sys.setprofile(observe)
                with patch('app.Monitor', BurstMonitor):
                    controller = Controller(Settings(folder), start_usage=False)
                worker = controller.monitor
                self.assertTrue(worker.wait(1000))
                self.assertFalse(calls, 'GUI 이벤트를 처리하기 전 worker가 UI 콜백을 실행하면 안 됩니다.')
                controller.close()
                QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
                self.app.processEvents()
                self.assertFalse(calls, '파괴된 GUI 수신자에 예약된 Monitor 콜백은 전달되면 안 됩니다.')
            finally:
                sys.setprofile(previous_profile)
                if controller is not None:
                    controller.close()


if __name__ == '__main__':
    unittest.main()
