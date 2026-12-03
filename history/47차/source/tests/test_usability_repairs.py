"""새 캡처에서 확인한 제목·MD 공간과 의도한 감시 재시작의 회귀 검사입니다."""
from pathlib import Path
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtCore import QRect, QThread
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QMessageBox, QScrollArea
from app import Controller, Monitor, Settings
from qt_test_support import cleanup_qt_widgets
from theme import apply_theme
from typography import app_font


class SlowStoppingMonitor(Monitor):
    paths = []

    def __init__(self, sessions, directory):
        super().__init__(sessions, directory)
        self.paths.append(str(sessions))

    def run(self):
        while not self.isInterruptionRequested():
            QThread.msleep(2)
        QThread.msleep(40)


class UsabilityRepairTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qt = QApplication.instance() or QApplication([])
        cls.original_font = cls.qt.font()
        # 실제 앱의 font-load 단계처럼 창의 첫 글자 치수 계산 전에 번들 글꼴을 준비합니다.
        apply_theme()
        cls.qt.setFont(app_font())

    @classmethod
    def tearDownClass(cls):
        cls.qt.setFont(cls.original_font)

    def setUp(self):
        self.addCleanup(cleanup_qt_widgets, self)
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.controller = Controller(Settings(self.folder.name), start_worker=False, start_usage=False)
        self.addCleanup(self.close_controller)

    def close_controller(self):
        worker = self.controller.monitor
        self.controller.close()
        if worker is not None:
            self.assertTrue(worker.wait(2000))

    def test_long_notice_title_uses_real_width_and_preserves_full_event(self):
        title = '긴 채팅 제목의 줄바꿈과 가독성을 확인하는 프로젝트 · ' * 6
        rect = QRect(0, 0, 1000, 1000)
        with patch('app.QApplication.screenAt', return_value=SimpleNamespace(availableGeometry=lambda: rect)):
            self.controller.receive({'id': 'long', 'target': 'target', 'chat_name': title,
                                     'before': {'model': 'a', 'effort': 'medium'},
                                     'after': {'model': 'b', 'effort': 'high'}})
        card = self.controller.notice
        self.assertEqual(card.title.text(), title)
        self.assertGreaterEqual(card.title.height(), card.title.heightForWidth(card.title.width()))
        self.assertEqual(card.notice_event['chat_name'], title)
        self.assertTrue(rect.contains(card.geometry()))

    def test_extreme_title_is_explicitly_shortened_inside_small_screen_and_refreshes(self):
        rect = QRect(0, 0, 700, 400)
        title = '화면을 넘는 긴 제목과 원문 보존 · ' * 60
        with patch('app.QApplication.screenAt', return_value=SimpleNamespace(availableGeometry=lambda: rect)):
            self.controller.receive({'id': 'huge', 'target': 'target', 'chat_name': title,
                                     'after': {'model': 'm', 'effort': 'medium'}})
            card = self.controller.notice
            self.assertTrue(card.title.text().endswith('…'))
            self.assertEqual(card.title.toolTip(), title)
            self.assertEqual(card.notice_event['chat_name'], title)
            self.assertGreaterEqual(card.title.height(), card.title.heightForWidth(card.title.width()))
            self.assertTrue(rect.contains(card.geometry()))
            self.controller.refresh_history([{**card.notice_event, 'chat_name': '짧아진 제목'}])
            self.assertEqual(card.title.text(), '짧아진 제목')
            self.assertTrue(rect.contains(card.geometry()))


    def start_slow_monitor(self):
        root = Path(self.folder.name)
        for name in ('first', 'second', 'final'):
            (root / name).mkdir(exist_ok=True)
        self.controller.settings.values['sessions'] = str(root / 'first')
        SlowStoppingMonitor.paths = []
        self.controller.start_monitor()
        return self.controller.monitor

    def test_settings_restart_waits_for_finished_once_uses_latest_path_and_no_retry_budget(self):
        c = self.controller
        with patch('app.Monitor', SlowStoppingMonitor):
            old = self.start_slow_monitor()
            c.monitor_retries = 3
            for name in ('second', 'final'):
                c.settings.values['sessions'] = str(Path(self.folder.name) / name)
                self.assertFalse(c.start_monitor())
            self.assertIs(c.monitor, old)
            self.assertTrue(old.isInterruptionRequested())
            for _ in range(100):
                QTest.qWait(5)
                if c.monitor is not old:
                    break
            self.assertIsNot(c.monitor, old)
            self.assertEqual(SlowStoppingMonitor.paths, [str(Path(self.folder.name) / 'first'),
                                                       str(Path(self.folder.name) / 'final')])
            self.assertEqual(c.monitor_retries, 3)
            self.assertFalse(c.monitor_retry_timer.isActive())
            self.assertIn('준비', c.window.summary.text())

    def test_closing_cancels_pending_settings_restart(self):
        c = self.controller
        with patch('app.Monitor', SlowStoppingMonitor):
            old = self.start_slow_monitor()
            self.assertFalse(c.start_monitor())
            c.close()
            self.assertTrue(old.wait(2000))
            QTest.qWait(10)
            self.assertEqual(len(SlowStoppingMonitor.paths), 1)
            self.assertFalse(getattr(c, 'monitor_restart_pending', False))
