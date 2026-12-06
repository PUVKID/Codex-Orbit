"""이전 모델·추론의 별도 표시와 첫 관측의 비추정 계약을 검사합니다."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtWidgets import QApplication
from app import Controller, Settings
from theme import apply_theme, colors
from qt_test_support import cleanup_qt_widgets


class PreviousValueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qt = QApplication.instance() or QApplication([])

    def setUp(self):
        self.addCleanup(cleanup_qt_widgets, self)
        work = Path(__file__).resolve().parents[1] / 'work'
        work.mkdir(exist_ok=True)
        self.folder = tempfile.TemporaryDirectory(dir=work)
        self.addCleanup(self.folder.cleanup)
        self.c = Controller(Settings(self.folder.name), start_worker=False, start_usage=False)
        self.addCleanup(self.c.close)

    def event(self, identity='values', **extra):
        return {'id': identity, 'target': identity, 'chat_name': '전후 값 검증',
                'before': {'model': 'gpt-6.1-sol', 'effort': 'medium'},
                'after': {'model': 'gpt-6-astra', 'effort': 'high'}, **extra}

    def test_notice_keeps_previous_model_and_effort_in_distinct_named_rows(self):
        self.c.receive(self.event())
        card = self.c.notice
        self.assertEqual(card.model_previous.accessibleName(), '이전 모델')
        self.assertIn('gpt-6.1-sol', card.model_previous.text())
        self.assertNotIn('추론', card.model_previous.text())
        self.assertEqual(card.effort_previous.accessibleName(), '이전 추론 강도')
        self.assertIn('보통 (medium)', card.effort_previous.text())
        self.assertEqual(card.model_current.accessibleName(), '현재 모델')
        self.assertEqual(card.effort_current.accessibleName(), '현재 추론 강도')
        self.assertEqual(card.model_current.text(), '✨ gpt-6-astra')
        self.assertTrue(card.model_previous.isVisible())
        self.assertTrue(card.effort_previous.isVisible())

    def test_detail_distinguishes_model_effort_and_simultaneous_change(self):
        cases = [({'model': 'gpt-6-astra', 'effort': 'medium'}, '모델이 바뀌었습니다'),
                 ({'model': 'gpt-6.1-sol', 'effort': 'high'}, '추론 강도가 바뀌었습니다'),
                 ({'model': 'gpt-6-astra', 'effort': 'high'}, '모델·추론 강도가 바뀌었습니다')]
        for index, (after, heading) in enumerate(cases):
            with self.subTest(after=after):
                self.c.window.add_event(self.event(str(index), after=after))
                self.assertEqual(self.c.window.change_heading.text(), heading)
                self.assertIn('gpt-6.1-sol', self.c.window.model_previous.text())
                self.assertIn('medium', self.c.window.effort_previous.text())

    def test_missing_before_is_first_observation_without_invented_assignment(self):
        for parent in (None, 'parent'):
            with self.subTest(parent=parent):
                event = self.event(str(parent), before=None, parent=parent)
                self.c.receive(event)
                self.assertIn('첫 관측', self.c.window.change_heading.text())
                self.assertNotIn('바뀌', self.c.window.change_heading.text())
                self.assertNotIn('첫 배정', self.c.window.change_heading.text())
                for surface in (self.c.window, self.c.notice):
                    self.assertIn('이전 기록 없음', surface.model_previous.text())
                    self.assertIn('이전 기록 없음', surface.effort_previous.text())
                    self.assertNotIn('미배정', surface.before_value.text())
                self.assertIn('이전 기록 없음', self.c.window.detail.toPlainText())
                self.assertEqual(self.c.window.before_value.text(), '이전 기록 없음')
                self.assertIsNone(event['before'])

    def test_partial_before_keeps_known_model_and_marks_only_effort_unknown(self):
        self.c.receive(self.event(before={'model': 'gpt-6.1-sol'}))
        for surface in (self.c.window, self.c.notice):
            self.assertIn('gpt-6.1-sol', surface.model_previous.text())
            self.assertIn('확인 불가', surface.effort_previous.text())
            self.assertNotIn('medium', surface.effort_previous.text())

    def test_comparison_emphasizes_only_changed_row_and_keeps_both_values(self):
        self.c.receive(self.event(after={'model': 'gpt-6.1-sol', 'effort': 'high'}))
        for mode in ('light','dark'):
            apply_theme(mode)
            for surface in (self.c.window, self.c.notice):
                self.assertIn('gpt-6.1-sol', surface.model_previous.text())
                self.assertIn('gpt-6.1-sol', surface.model_current.text())
                self.assertIn('medium', surface.effort_previous.text())
                self.assertIn('high', surface.effort_current.text())
                self.assertNotIn('background:'+colors()['selected'], surface.model_current.styleSheet())
                self.assertIn('background:'+colors()['selected'], surface.effort_current.styleSheet())
                self.assertEqual(surface.model_previous.font().pointSize(), surface.model_current.font().pointSize())
    def test_activity_labels_current_without_change_highlight(self):
        self.c.receive(self.event(kind='activity'))
        self.assertEqual(self.c.notice.notice_after_heading.text(), '➡️ 현재')
        self.assertTrue(all(label.text().startswith('현재 ') for label, _ in self.c.window.after_headings))
        self.assertNotIn('background:'+colors()['selected'], self.c.notice.model_current.styleSheet())

    def test_history_enrichment_preserves_both_previous_values(self):
        event = self.event()
        self.c.receive(event)
        self.c.refresh_history([{**event, 'reason': '정확하게 연결된 공개 이유', 'chat_name': '보강한 제목'}])
        self.assertEqual(self.c.notice.model_previous.accessibleName(), '이전 모델')
        for surface in (self.c.window, self.c.notice):
            self.assertIn('gpt-6.1-sol', surface.model_previous.text())
            self.assertIn('medium', surface.effort_previous.text())


if __name__ == '__main__':
    unittest.main()
