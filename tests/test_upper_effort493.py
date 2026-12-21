"""The upper reasoning levels remain distinct from intake to display."""
import unittest

from test_selection_settings import SelectionTests
from i18n import set_language
from notice_format import friendly_effort


class EffortTransitionTests(SelectionTests):
    def test_upper_levels_emit_in_order_without_starting_a_turn(self):
        self.baseline()
        self.write([
            {'type': 'event_msg', 'payload': {'type': 'thread_settings_applied',
             'thread_id': 's1', 'thread_settings': {'model': 'A', 'reasoning_effort': 'Max'}}},
            {'type': 'event_msg', 'payload': {'type': 'thread_settings_applied',
             'thread_id': 's1', 'thread_settings': {'model': 'A', 'reasoning_effort': 'max',
                 'collaboration_mode': {'settings': {'reasoning_effort': 'Ultra'}}}}},
            {'type': 'event_msg', 'payload': {'type': 'thread_settings_applied',
             'thread_id': 's1', 'thread_settings': {'model': 'A', 'reasoning_effort': 'ultra'}}},
        ])
        self.w.poll()
        self.assertEqual([(e['before']['effort'], e['after']['effort']) for e in self.sent],
                         [('medium', 'max'), ('max', 'ultra')])


class EffortLabelTests(unittest.TestCase):
    def test_upper_levels_have_their_display_names_and_distinct_markers(self):
        old = set_language('ko')
        try:
            for language in ('ko', 'en'):
                set_language(language)
                self.assertEqual(friendly_effort('max', with_icon=False), '최대 (Max)' if language == 'ko' else 'Max')
                self.assertEqual(friendly_effort('ULTRA', with_icon=False), '울트라 (Ultra)' if language == 'ko' else 'Ultra')
                self.assertNotIn('❔', friendly_effort('max'))
                self.assertNotEqual(friendly_effort('max').split()[-1],
                                    friendly_effort('ultra').split()[-1])
        finally:
            set_language(old)


if __name__ == '__main__':
    unittest.main()
