"""월별 단일 주제와 날짜별 소재 연결의 회귀 검사."""
from pathlib import Path
import copy,sys,unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'src'),str(ROOT/'tools')]
from month_topics46 import validate_topic_assignments
from daily_subjects import SubjectCatalogError
import produce_decade46 as producer

class MonthlyTopicsTests(unittest.TestCase):
    def setUp(self):
        self.groups={'flowers':{'title':'봄꽃','subjects':['rose','tulip']},
            'tools':{'title':'작업 도구','subjects':['hammer']}}
        self.plan={'months':{'2026-03':{'group_id':'flowers'}},
            'days':{'2026-03-01':{'render_key':'rose','event_kind':None}}}
        self.rows={'2026-03-01':{'status':'prepared','topic_id':'flowers',
            'subject':{'render_key':'rose'},'event_kind':None}}

    def test_mixed_material_and_wrong_date_are_rejected(self):
        validate_topic_assignments(self.groups,self.plan,self.rows)
        for wrong in ('hammer','tulip'):
            rows=copy.deepcopy(self.rows);rows['2026-03-01']['subject']['render_key']=wrong
            with self.assertRaises(SubjectCatalogError):validate_topic_assignments(self.groups,self.plan,rows)

    def test_same_theme_cannot_be_reused_in_another_month(self):
        self.plan['months']['2027-03']={'group_id':'flowers'}
        with self.assertRaises(SubjectCatalogError):validate_topic_assignments(self.groups,self.plan,self.rows)

    def test_unreviewed_festival_does_not_bypass_month_theme(self):
        self.plan['days']['2026-03-01']['event_kind']='christmas'
        self.rows['2026-03-01']['event_kind']='christmas'
        with self.assertRaises(SubjectCatalogError):validate_topic_assignments(self.groups,self.plan,self.rows)

    def test_remapping_invalidates_motion_for_previous_date(self):
        import tempfile
        original=producer.ASSETS
        with tempfile.TemporaryDirectory(prefix='topic-check-') as temp:
            producer.ASSETS=Path(temp);(Path(temp)/'motions').mkdir()
            (Path(temp)/'motions/rose.gif').write_bytes(b'fixture')
            try:
                row={'date':'2026-03-01','topic_id':'flowers','subject':{'render_key':'rose',
                    'geometry_sha256':'mesh','motion_geometry_sha256':'mesh',
                    'motion_date':'2026-01-02','motion_topic_id':'old'}}
                self.assertFalse(producer.current_motion(row))
                row['subject'].update(motion_date=row['date'],motion_topic_id='flowers')
                self.assertTrue(producer.current_motion(row))
            finally:producer.ASSETS=original

if __name__=='__main__':unittest.main(verbosity=2)
