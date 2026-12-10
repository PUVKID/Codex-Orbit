import os,sys,unittest
from pathlib import Path
os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from PySide6.QtWidgets import QApplication,QFrame,QGridLayout
from app import NoticeValue,display_notice_comparison,event_kind

class SpeedUITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.app=QApplication.instance() or QApplication([])
    def test_shared_comparison_shows_previous_and_current_speed(self):
        owner=QFrame();owner.values_layout=QGridLayout(owner)
        for field in ('model_previous','model_current','effort_previous','effort_current'):
            setattr(owner,field,NoticeValue(owner))
        event={'kind':'speed','before':{'model':'gpt-6.1-sol','effort':'medium'},
               'after':{'model':'gpt-6.1-sol','effort':'medium'},'speed_before':'default','speed_after':'fast'}
        display_notice_comparison(owner,event)
        self.assertIn('꺼짐',owner.speed_previous.text())
        self.assertIn('켜짐',owner.speed_current.text())
        self.assertEqual(owner.speed_previous.symbol_kind,'fast_off')
        self.assertEqual(owner.speed_current.symbol_kind,'fast_on')
        self.assertIn('패스트',event_kind(event))
        owner.close();owner.deleteLater()
    def test_first_observed_speed_is_not_labelled_as_a_change(self):
        text=event_kind({'kind':'speed','speed_before':None,'speed_after':'default'})
        self.assertIn('확인',text)
        self.assertNotIn('변경',text)

    def test_existing_fast_caption_updates_when_switching_language(self):
        from i18n import set_language
        owner=QFrame();owner.values_layout=QGridLayout(owner)
        for field in ('model_previous','model_current','effort_previous','effort_current'):
            setattr(owner,field,NoticeValue(owner))
        event={'kind':'speed','before':{'model':'gpt-6.1-sol','effort':'medium'},
            'after':{'model':'gpt-6.1-sol','effort':'medium'},'speed_before':'default','speed_after':'priority'}
        try:
            set_language('ko');display_notice_comparison(owner,event)
            set_language('en');display_notice_comparison(owner,event)
            self.assertEqual(owner.speed_caption.text(),'Fast mode')
        finally:set_language('ko');owner.close();owner.deleteLater()

    def test_english_speed_explanation_does_not_keep_korean_field_name(self):
        from i18n import set_language
        from notice_format import observed_action
        set_language('en')
        try:
            text=observed_action({'kind':'speed','speed_before':'default','speed_after':'fast'})
            self.assertIn('Fast mode',text)
            self.assertIn('Off (Standard)',text)
            self.assertIn('On (Fast)',text)
            self.assertNotIn('패스트',text)
        finally:set_language('ko')

if __name__=='__main__':unittest.main(verbosity=2)
