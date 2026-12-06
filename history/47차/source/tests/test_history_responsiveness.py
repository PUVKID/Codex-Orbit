"""누적 이력의 무변경 주기가 GUI를 독점하지 않는지 검사합니다."""
import cProfile
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtCore import Qt
from PySide6.QtGui import QImage
from PySide6.QtWidgets import QApplication, QListWidgetItem
import calendar_motion
from app import Controller, Monitor, Notice, Settings
from qt_test_support import cleanup_qt_widgets
from theme import apply_theme
from typography import app_font


def event(identity, **changes):
    return {'id': identity, 'target': identity, 'chat_name': '검사 채팅 ' + identity,
            'kind': 'observed', 'before': None, 'after': {'model': 'm', 'effort': 'high'},
            'reason': '확인된 공개 이유', **changes}


class HistoryResponsivenessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])
        cls.original_font = cls.app.font()
        apply_theme()
        cls.app.setFont(app_font())

    @classmethod
    def tearDownClass(cls):
        cls.app.setFont(cls.original_font)

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.addCleanup(cleanup_qt_widgets, self)
        frame = QImage(384, 384, QImage.Format.Format_ARGB32_Premultiplied)
        frame.fill(0)
        self.enterContext(patch.object(calendar_motion, 'set_calendar_motion_visible', lambda *args: None))
        self.enterContext(patch.object(calendar_motion, 'get_calendar_frame', lambda *args: QImage(frame)))
        self.c = Controller(Settings(self.folder.name), start_worker=False, start_usage=False)
        self.addCleanup(self.c.close)

    def seed(self, events):
        for value in events:
            item = QListWidgetItem(value['id'])
            item.setData(Qt.ItemDataRole.UserRole, value)
            self.c.window.history.addItem(item)

    def test_unchanged_row_does_not_rebuild_label_icon_or_selected_details(self):
        value = event('same')
        self.c.window.add_event(value)
        with patch('app.history_label', side_effect=AssertionError('같은 값의 라벨을 다시 계산했습니다.')):
            self.assertTrue(self.c.window.update_event(dict(value)))

    def test_500_row_refresh_has_linear_native_reads_inside_gui_budget(self):
        values = [event(str(index)) for index in range(500)]
        self.seed(values)
        profile = cProfile.Profile()
        started = time.perf_counter()
        profile.enable()
        self.c.refresh_history(values)
        profile.disable()
        elapsed = time.perf_counter() - started
        reads = sum(entry.callcount for entry in profile.getstats()
                    if isinstance(entry.code, str) and "method 'data' of 'PySide6.QtWidgets.QListWidgetItem'" in entry.code)
        self.assertGreaterEqual(reads, len(values))
        self.assertLessEqual(reads, 4 * len(values), '이력 ID 검색이 행마다 전체 자료를 다시 변환합니다.')
        self.assertLess(elapsed, .250, '한 이력 갱신이 GUI250ms 예산을 넘었습니다.')
        self.assertEqual(self.c.window.history.count(), 500)

    def test_clear_remove_and_same_id_replacement_do_not_keep_stale_items(self):
        self.seed([event('one'), event('two')])
        self.c.refresh_history([event('one'), event('two')])
        removed = self.c.window.history.takeItem(0)
        self.assertFalse(self.c.window.update_event(event('one')))
        self.c.window.history.clear()
        self.c.window.add_event(event('one', reason='새 행'))
        self.assertTrue(self.c.window.update_event(event('one', reason='보강한 새 행')))
        self.assertEqual(self.c.window.history.count(), 1)
        self.assertEqual(self.c.window.history.item(0).data(Qt.ItemDataRole.UserRole)['reason'], '보강한 새 행')
        self.assertEqual(removed.data(Qt.ItemDataRole.UserRole)['reason'], '확인된 공개 이유')

    def test_external_id_change_and_duplicate_id_keep_first_visual_match(self):
        self.seed([event('one'), event('two')])
        self.c.refresh_history([event('one'), event('two')])
        first = self.c.window.history.item(0)
        first.setData(Qt.ItemDataRole.UserRole, event('changed'))
        self.assertFalse(self.c.window.update_event(event('one')))
        self.assertTrue(self.c.window.update_event(event('changed', reason='첫 행 보강')))
        self.seed([event('changed', reason='중복 뒤 행')])
        self.assertTrue(self.c.window.update_event(event('changed', reason='선두만 보강')))
        self.assertEqual(first.data(Qt.ItemDataRole.UserRole)['reason'], '선두만 보강')
        self.assertEqual(self.c.window.history.item(2).data(Qt.ItemDataRole.UserRole)['reason'], '중복 뒤 행')

    def test_promotion_selection_and_500_cap_keep_exact_identity(self):
        prior = event('prior', target='target')
        self.seed([prior, *[event(str(index)) for index in range(499)]])
        self.c.refresh_history([prior])
        promoted = event('activity', target='target', kind='activity', first_observation_id='prior')
        self.assertTrue(self.c.window.promote_first_observation(promoted))
        self.assertFalse(self.c.window.update_event(prior))
        item = self.c.window.history.item(0)
        self.c.window.history.setCurrentItem(item)
        self.c.refresh_history([{**promoted, 'chat_name': '늦게 보강한 제목', 'reason': '늦게 보강한 이유'}])
        self.assertIs(self.c.window.history.currentItem(), item)
        self.assertEqual(self.c.window.chat_title.text(), '늦게 보강한 제목')
        self.c.window.add_event(event('newest'))
        self.assertEqual(self.c.window.history.count(), 500)
        self.assertFalse(self.c.window.update_event(event('498')))
        self.assertTrue(self.c.window.update_event(event('newest')))

    def test_unchanged_notice_refresh_preserves_timer_and_skips_fit(self):
        value = event('notice')
        self.c.receive(value)
        card = self.c.notices['notice']
        card.timer.start(12000)
        remaining = card.timer.remainingTime()
        calls = []
        original = Notice.update_event

        def observe(instance, changed, replay=None):
            if instance is card:
                calls.append(changed)
            return original(instance, changed, replay)

        with patch.object(Notice, 'update_event', observe):
            self.c.refresh_history([dict(value)])
        self.assertEqual(calls, [], '같은 알림을 다시 배치했습니다.')
        self.assertTrue(card.timer.isActive())
        self.assertLessEqual(card.timer.remainingTime(), remaining)
        self.assertEqual(card.notice_event, value)


class MonitorEnrichmentTests(unittest.TestCase):
    def test_unchanged_history_does_not_reemit_but_real_nested_enrichment_does(self):
        with tempfile.TemporaryDirectory() as folder:
            sessions = Path(folder) / 'sessions'
            sessions.mkdir()

            class FiniteMonitor(Monitor):
                calls = 0

                def isInterruptionRequested(self):
                    return self.calls >= 3

                @staticmethod
                def msleep(milliseconds):
                    pass

            monitor = FiniteMonitor(sessions, Path(folder) / 'data')

            class LocalWatcher:
                def __init__(self, sessions, work, sender):
                    self.work = work
                    self.work.mkdir(parents=True)
                    self.state_path = self.work / 'state.json'
                    self.state = {'files': {}, 'pending': []}
                    self.diagnostic_failures = []

                def poll(self):
                    monitor.calls += 1

                def drain_lifecycle(self):
                    return []

                def enrich_event(self, value):
                    return dict(value)

            def tail(path, **options):
                if Path(path).name == 'history.jsonl':
                    return [event('one', after={'model': 'm', 'effort': 'high' if monitor.calls < 3 else 'xhigh'})], []
                return [], []

            enriched, statuses = [], []
            monitor.enriched.connect(enriched.append)
            monitor.status.connect(statuses.append)
            with patch('app.Watcher', LocalWatcher), patch('app.title_catalog', return_value={}), patch('app.read_jsonl_tail', side_effect=tail):
                monitor.run()
            self.assertEqual(monitor.calls, 3)
            self.assertEqual(len(statuses), 3)
            self.assertEqual(len(enriched), 2)
            self.assertEqual(enriched[0][0]['after']['effort'], 'high')
            self.assertEqual(enriched[1][0]['after']['effort'], 'xhigh')


if __name__ == '__main__':
    unittest.main(verbosity=2)
