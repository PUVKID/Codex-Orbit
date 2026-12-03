"""같은 설정의 실제 배정·재개를 구분하고 공개 설명을 앞에 표시합니다."""
from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from PySide6.QtWidgets import QApplication
from app import Controller,Settings,event_kind,event_description
from qt_test_support import cleanup_qt_widgets


class ActivityUITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.qt=QApplication.instance() or QApplication([])
    def setUp(self):
        self.addCleanup(cleanup_qt_widgets,self)
        folder=tempfile.TemporaryDirectory();self.addCleanup(folder.cleanup)
        self.c=Controller(Settings(folder.name),start_worker=False,start_usage=False)
        self.addCleanup(self.c.close)
    def event(self,kind):
        return {'id':kind,'kind':'activity','activity_type':kind,'parent':'parent','target':kind,
                'chat_name':'정확한 부모 채팅','role':'build','call_id':'call-'+kind,
                'task_summary':'알림의 전후 모델과 공개 이유를 읽기 쉽게 정리합니다.',
                'task_source':'공개 설명','reason':'화면에서 이전 강도가 잘리는 문제를 확인하여 구현을 맡깁니다.',
                'before':{'model':'gpt-6.1-sol','effort':'medium'},
                'after':{'model':'gpt-6.1-sol','effort':'medium'}}
    def test_same_settings_activity_is_named_as_assignment_or_resume(self):
        for kind,expected in [('assigned','새 작업 배정'),('resumed','작업 재개')]:
            event=self.event(kind)
            self.assertEqual(event_kind(event),expected)
            self.c.receive(event)
            for surface in (self.c.window,self.c.notice):
                text=surface.change_heading.text() if surface is self.c.window else surface.category.text()
                self.assertIn(expected,text)
                self.assertNotIn('변경',text)
                self.assertIn('gpt-6.1-sol',surface.model_previous.text())
                self.assertIn('medium',surface.effort_previous.text())
    def test_task_and_missing_selection_reason_are_visible_without_invention(self):
        event=self.event('assigned');event['reason']=''
        self.c.receive(event);self.c.show();self.qt.processEvents()
        for surface in (self.c.window,self.c.notice):
            self.assertTrue(hasattr(surface,'task_value'),'공개된 맡긴 일을 별도 표시해야 합니다.')
            # 28차 알림은 맡긴 일을 이유 한 곳에 연결하고 별도 중복 행을 숨깁니다.
            self.assertEqual(surface.task_value.isVisible(), surface is self.c.window)
            self.assertIn('전후 모델',surface.task_value.text() if surface is self.c.window else surface.text.text())
            self.assertIn('공개',surface.selection_reason.text())
        self.assertEqual(event['before'],event['after'])
    def test_protected_payload_is_not_shown_as_public_explanation(self):
        event=self.event('resumed');event['task_summary']='gAAAAA'+'A'*500
        event['reason']='gAAAAA'+'B'*500
        self.c.receive(event)
        self.assertTrue(hasattr(self.c.window,'task_value'))
        for surface in (self.c.window,self.c.notice):
            visible=surface.task_value.text()+surface.selection_reason.text()
            self.assertNotIn('gAAAAA',visible)
            self.assertIn('공개',visible)
        self.assertNotIn('gAAAAA',self.c.window.detail.toPlainText())

    def test_late_assignment_reuses_first_observation_notice_and_exact_click_id(self):
        first=self.event('assigned')
        first.update(id='first-id',kind='observed',before=None)
        self.c.receive(first)
        notice=self.c.notice
        deadline=notice.timer.remainingTime()
        activity=self.event('assigned')
        activity.update(id='activity-id',first_observation_id='first-id',first_observation_already_delivered=True)
        self.c.receive(activity)
        self.assertEqual(self.c.window.history.count(),1)
        self.assertEqual(set(self.c.notices),{'activity-id'})
        self.assertIs(self.c.notices['activity-id'],notice)
        self.assertEqual(notice.event_id,'activity-id')
        self.assertLessEqual(notice.timer.remainingTime(),deadline)
        self.c.show(notice.event_id)
        self.assertEqual(self.c.window.history.currentItem().data(256)['id'],'activity-id')

    def test_late_activity_does_not_merge_a_real_model_change(self):
        change=self.event('resumed')
        change.update(id='real-change',kind='settings',after={'model':'gpt-6-astra','effort':'high'})
        self.c.receive(change)
        activity=self.event('assigned')
        activity.update(id='new-activity',first_observation_id='real-change',first_observation_already_delivered=True)
        self.c.receive(activity)
        self.assertEqual(self.c.window.history.count(),2)
        self.assertIn('real-change',self.c.notices)
        self.assertEqual(self.c.notices['real-change'].notice_event['after']['model'],'gpt-6-astra')

    def test_change_kinds_and_chat_worker_identity_are_explicit(self):
        base=self.event('assigned');base['kind']='settings'
        for after,expected in [({'model':'gpt-6-astra','effort':'medium'},'모델 변경'),({'model':'gpt-6.1-sol','effort':'high'},'추론 강도 변경'),({'model':'gpt-6-astra','effort':'high'},'모델 · 추론 강도 변경')]:
            event={**base,'after':after}
            self.assertEqual(event_kind(event),expected+' · 선택 설정')
            self.assertEqual(event_kind({**event,'kind':'observed'}),expected)
        description=event_description(base)
        self.assertIn('채팅 ID: parent\n',description)
        self.assertIn('작업자 ID: assigned\n',description)
        unknown=event_description({**base,'after':None})
        self.assertIn('변경 후: 모델·추론 확인 불가',unknown)
        self.assertNotIn('변경 후: 이전 기록 없음',unknown)
