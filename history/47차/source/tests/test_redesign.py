"""11차 전면 재디자인의 구조와 주기 모션을 검증합니다."""
import sys
from pathlib import Path
import tempfile
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtWidgets import QApplication
from app import Controller, Settings
from visuals import orbit_segments, MOTION_PERIOD
from qt_test_support import cleanup_qt_widgets

class RedesignTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qt = QApplication.instance() or QApplication([])

    def setUp(self):
        self.addCleanup(cleanup_qt_widgets, self)
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.c = Controller(Settings(self.folder.name), start_worker=False, start_usage=False)
        self.addCleanup(self.c.close)

    def test_separate_usage_page_and_large_change_heading(self):
        window = self.c.window
        self.assertIn('사용 한도', [window.tabs.tabText(i) for i in range(window.tabs.count())])
        event = {'id': 'design', 'target': 't', 'chat_name': '정확한 채팅',
                 'before': {'model': 'gpt-6.1-sol', 'effort': 'medium'},
                 'after': {'model': 'gpt-6-astra', 'effort': 'high'}}
        window.add_event(event)
        self.assertEqual(window.change_heading.text(), '모델·추론 강도가 바뀌었습니다')
        self.assertIn('gpt-6-astra', window.after_value.text())
        self.assertFalse(window.evidence_toggle.isChecked())
        self.assertEqual(window.model_transition.text(), '☀️ gpt-6.1-sol')
        self.assertIn('medium', window.effort_transition.text())

    def test_independent_motion_has_common_eighteen_second_period(self):
        first, final = orbit_segments(0), orbit_segments(MOTION_PERIOD)
        for left, right in zip(first, final):
            for a, b in zip(left[1], right[1]):
                self.assertAlmostEqual(a, b, places=6)
        self.assertNotEqual(first, orbit_segments(.1))


    def test_notice_is_visible_before_short_appearance_animation_completes(self):
        self.c.receive({'id': 'motion-notice', 'target': 'motion-notice',
                        'before': {'model': 'gpt-6.1-sol', 'effort': 'medium'},
                        'after': {'model': 'gpt-6-astra', 'effort': 'high'}})
        card = self.c.notice
        self.assertTrue(card.isVisible())
        self.assertGreaterEqual(card.windowOpacity(), .9)
        self.assertEqual(card.appearance.duration(), 180)
        self.assertIs(card.transition, card.before_value)
        self.assertTrue(card.transition.isVisible())
        self.assertIn('gpt-6.1-sol', card.transition.text())

    def test_new_value_hierarchy_in_detail_and_notice_preserves_exact_values(self):
        event = {'id': 'hierarchy', 'target': 'hierarchy', 'chat_name': '위계 검증',
                 'before': {'model': 'gpt-6.1-sol', 'effort': 'medium'},
                 'after': {'model': 'gpt-6-astra', 'effort': 'high'}}
        self.c.receive(event)
        self.c.show()
        self.qt.processEvents()
        for surface in (self.c.window, self.c.notice):
            with self.subTest(surface=type(surface).__name__):
                self.assertEqual(surface.model_current.font().pixelSize(), surface.model_previous.font().pixelSize())
                self.assertEqual(surface.effort_current.font().pixelSize(), surface.effort_previous.font().pixelSize())
                self.assertGreaterEqual(surface.model_previous.font().pixelSize(), 16 if surface is self.c.notice else 18)
                self.assertGreaterEqual(surface.effort_previous.font().pixelSize(), 16 if surface is self.c.notice else 18)
                self.assertIn('astra', surface.model_current.text().lower())
                self.assertIn('high', surface.effort_current.text())
                self.assertIn('medium', surface.effort_previous.text())
                self.assertIn('gpt-6-astra', surface.after_value.text())
                self.assertTrue(surface.model_previous.isVisible())
                self.assertTrue(surface.effort_previous.isVisible())
                self.assertEqual(surface.before_value.isVisible(), surface is self.c.notice)
                # 31차는 상세창도 동일한 대형 이전/현재 표 아래의 중복 요약만 숨깁니다.
                self.assertFalse(surface.after_value.isVisible())
                self.assertTrue(surface.model_current.isVisible())
                self.assertTrue(surface.effort_current.isVisible())
