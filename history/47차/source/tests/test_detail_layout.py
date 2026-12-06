"""작은 상세 창에서도 카드와 원문 전체에 접근할 수 있는지 검사합니다."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtGui import QFont, QFontDatabase, QTextCursor
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QScrollArea
from app import Controller, Settings, asset
from qt_test_support import cleanup_qt_widgets
from renderer_test_support34 import motion_renderer_factory, LayoutRenderer


def scroll_parent(widget):
    parent = widget.parentWidget()
    while parent is not None and not isinstance(parent, QScrollArea):
        parent = parent.parentWidget()
    return parent


class DetailLayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qt = QApplication.instance() or QApplication([])
        cls.original_font = cls.qt.font()
        from typography import app_font
        cls.qt.setFont(app_font())

    @classmethod
    def tearDownClass(cls):
        cls.qt.setFont(cls.original_font)

    def setUp(self):
        self.enterContext(motion_renderer_factory(LayoutRenderer))
        self.addCleanup(cleanup_qt_widgets, self)
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.controller = Controller(Settings(self.folder.name), start_worker=False)
        self.addCleanup(self.controller.close)
        self.event = {'id': 'readable', 'target': 'readable-child', 'parent': 'parent',
                      'chat_name': '모델 변경 EXE Project', 'role': 'verifier',
                      'before': None, 'after': {'model': 'gpt-6.1-sol', 'effort': 'high'},
                      'reason': '배정 이유: 실제 중단 복구와 알림 순서의 최종 결과를 검사합니다.\n'
                                + '모델과 강도 및 원문 근거를 끝까지 읽고 확인합니다. ' * 18
                                + '\n마지막 이유 문장도 생략하지 않습니다.',
                      'time': '2026-10-24T11:44:43Z', 'evidence': '실제 로컬 기록 대조'}
        self.controller.window.add_event(self.event)
        self.controller.show()
        self.controller.window.evidence_toggle.setChecked(True)

    def test_expanded_evidence_does_not_compress_card_text_at_default_and_small_sizes(self):
        window = self.controller.window
        for width, height in ((950, 700), (740, 540)):
            with self.subTest(width=width, height=height):
                window.resize(width, height)
                QTest.qWait(30)
                for label in (window.chat_title, window.model_previous, window.model_current, window.effort_previous, window.effort_current, window.reason_value):
                    self.assertGreaterEqual(label.height(), label.heightForWidth(label.width()), label.text())
                self.assertEqual(window.reason_value.text(), '마지막 이유 문장도 생략하지 않습니다. 실제 중단 복구와 알림 순서의 최종 결과를 검사합니다.')
                scroll = scroll_parent(window.after_value)
                self.assertIsNotNone(scroll, '카드 전체를 작은 창에서 스크롤할 수 있어야 합니다.')
                self.assertGreater(scroll.verticalScrollBar().maximum(), 0)

    def test_full_original_remains_scrollable_to_final_line_in_small_window(self):
        window = self.controller.window
        window.resize(740, 540)
        QTest.qWait(30)
        scroll = scroll_parent(window.detail)
        self.assertIsNotNone(scroll, '펼친 원문과 카드가 같은 스크롤 흐름에 있어야 합니다.')
        self.assertIs(scroll, scroll_parent(window.reason_value))
        scroll.verticalScrollBar().setValue(scroll.verticalScrollBar().maximum())
        cursor = window.detail.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        window.detail.setTextCursor(cursor)
        window.detail.ensureCursorVisible()
        QTest.qWait(10)
        self.assertIn(self.event['reason'], window.detail.toPlainText())
        self.assertTrue(window.detail.viewport().rect().intersects(window.detail.cursorRect()))
        self.assertGreater(window.detail.verticalScrollBar().maximum(), 0)


if __name__ == '__main__':
    unittest.main()
