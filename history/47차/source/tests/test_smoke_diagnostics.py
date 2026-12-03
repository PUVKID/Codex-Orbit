"""진단이 오래된 잔량이나 GPU 준비 표식을 성공으로 처리하지 않는지 검사합니다."""
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QProgressBar
from PySide6.QtCore import QCoreApplication, QEvent
from app import usage_smoke_state, motion_smoke_stage


class SmokeDiagnosticsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.widget = QWidget()
        self.layout = QVBoxLayout(self.widget)
        self.layout.addWidget(QLabel('계정 한도'))
        self.bar = QProgressBar()
        self.bar.setRange(0, 1000000)
        self.bar.setValue(570000)
        self.layout.addWidget(self.bar)
        self.layout.addWidget(QLabel('57.0% 남음'))
        self.widget.show()
        self.app.processEvents()
        self.controller = SimpleNamespace(
            usage=SimpleNamespace(snapshot={'stale': False, 'checked_at': 1,
                                            'rows': [{'remaining': 57}]}),
            orbit=SimpleNamespace(usage_badge='57.0%', usage_fraction=.57, usage_state='fresh'),
            window=SimpleNamespace(usage_rows_layout=self.layout))

    def tearDown(self):
        self.widget.close()
        self.widget.deleteLater()
        QCoreApplication.sendPostedEvents(self.widget, QEvent.Type.DeferredDelete)
        self.app.processEvents()

    def test_in_progress_values_are_not_a_completed_query(self):
        self.controller.usage.snapshot['busy'] = True
        self.assertFalse(usage_smoke_state(self.controller)[2])

    def test_latest_snapshot_and_current_display_must_match(self):
        self.assertTrue(usage_smoke_state(self.controller)[2])
        old = self.controller.usage.snapshot
        self.controller.usage.snapshot = {'stale': True, 'checked_at': None, 'rows': []}
        self.assertFalse(usage_smoke_state(self.controller)[2])
        self.assertFalse(old['stale'])

    def test_fresh_snapshot_cannot_hide_unknown_badge_or_wrong_bar(self):
        self.controller.orbit.usage_badge = '—'
        self.assertFalse(usage_smoke_state(self.controller)[2])
        self.controller.orbit.usage_badge = '57.0%'
        self.bar.setValue(0)
        self.assertFalse(usage_smoke_state(self.controller)[2])

    def test_detached_old_bars_are_not_current_layout(self):
        old = QProgressBar(self.widget)
        old.setValue(0)
        self.assertTrue(usage_smoke_state(self.controller)[2])

    def test_gpu_requires_two_frames_before_baseline_and_two_after(self):
        state = {'running': True, 'renderer': '실제 렌더러', 'error': '', 'render_count': 1}
        self.assertEqual(motion_smoke_stage(state, None, False), 'wait')
        state['render_count'] = 2
        self.assertEqual(motion_smoke_stage(state, None, False), 'baseline')
        state['render_count'] = 3
        self.assertEqual(motion_smoke_stage(state, 2, False), 'wait')
        state['render_count'] = 4
        self.assertEqual(motion_smoke_stage(state, 2, False), 'compare')

    def test_gpu_error_and_deadline_never_pass(self):
        state = {'running': True, 'renderer': '실제 렌더러', 'error': '실패', 'render_count': 5}
        self.assertEqual(motion_smoke_stage(state, 2, False), 'error')
        state['error'] = ''
        self.assertEqual(motion_smoke_stage(state, 2, True), 'timeout')
        state['renderer'] = ''
        self.assertEqual(motion_smoke_stage(state, 2, False), 'wait')


if __name__ == '__main__':
    unittest.main()
