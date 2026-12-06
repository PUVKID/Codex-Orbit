"""사용 한도 표시의 수치와 상태를 검증합니다."""
import os
import sys
import unittest
from pathlib import Path

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtCore import QCoreApplication, QEvent
from PySide6.QtWidgets import QApplication, QProgressBar
from app import Details


class UsagePresentationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_values_status_and_refresh(self):
        window = Details(None)
        try:
            row = {'bucket': 'codex', 'period': '주간', 'remaining': 43.25, 'resets_at': None}
            window.display_usage({'rows': [row], 'stale': False, 'busy': True, 'status': '조회 완료'})
            bar = window.usage_rows_layout.itemAt(1).widget()
            self.assertIsInstance(bar, QProgressBar)
            self.assertEqual(bar.value(), 432500)
            self.assertFalse(window.usage_refresh.isEnabled())
            self.assertIn('43.3%', window.usage_values.text())
            self.assertIn('43.25%', bar.toolTip())
            self.assertIn('0.4325', bar.toolTip())
            self.assertEqual(row, {'bucket': 'codex', 'period': '주간', 'remaining': 43.25, 'resets_at': None})
            self.assertEqual(window.usage_panel.maximumHeight(), 430)
            window.display_usage({'rows': [row, row], 'stale': False})
            self.assertGreater(window.usage_panel.maximumHeight(), 430)
            window.display_usage({'rows': [row], 'stale': True, 'checked_at': 1})
            self.assertEqual(window.usage_rows_layout.itemAt(1).widget().value(), 0)
            self.assertIn('이전 조회', window.usage_status.text())
            row['remaining'] = None
            window.display_usage({'rows': [row], 'stale': False})
            self.assertIn('잔량 미확인', window.usage_values.text())
            self.assertFalse(window.usage_rows_layout.itemAt(1).widget().isEnabled())
            window.display_usage({'rows': [], 'stale': False})
            self.assertIn('토큰 개수가 아닌', window.usage_values.text())
        finally:
            window.close()
            window.deleteLater()
            QCoreApplication.sendPostedEvents(window, QEvent.Type.DeferredDelete)
            self.app.processEvents()

if __name__ == '__main__':
    unittest.main()
