"""기능 배포가 미완성 그림을 완성으로 속이거나 깨진 모션을 통과시키지 않습니다."""
import json,sys,tempfile,unittest
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from calendar_release46 import verify_motions
from daily_subjects import DailyAssignments,SubjectCatalogError,SubjectNotPrepared
from types import SimpleNamespace

class AppReleaseTests(unittest.TestCase):
    def assignments(self,rows):
        return DailyAssignments(SimpleNamespace(subjects={'one':object()}),rows)
    def test_unprepared_or_unvalidated_app_assets_are_rejected(self):
        with self.assertRaises(SubjectNotPrepared):self.assignments([]).require_app_release_ready()
        value=self.assignments([{'date':'2026-12-01','subject':'one'}])
        with self.assertRaises(SubjectCatalogError):value.require_app_release_ready()
    def test_functional_release_does_not_claim_complete_artwork_or_gif_delivery(self):
        value=self.assignments([{'date':'2026-12-01','subject':'one'}]);value.monthly_topics_required=True
        result=value.require_app_release_ready()
        self.assertTrue(result['app_assets_ready']);self.assertFalse(result['all_artwork_complete'])
        self.assertFalse(result['gif_distribution_verified'])

class PreparedMotionTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);(self.root/'motions').mkdir()
        images=[Image.new('RGB',(32,32),(i*10,10,20)) for i in range(24)]
        images[0].save(self.root/'motions/test.gif',save_all=True,append_images=images[1:],duration=100)
        self.row={'status':'prepared','topic_id':'tools','subject':{'render_key':'test','visual_revision':'new',
             'motion_date':'2026-12-01','motion_topic_id':'tools','geometry_sha256':'a','motion_geometry_sha256':'a'}}
    def write(self):
        (self.root/'runtime-index.json').write_text(json.dumps({'visual_redesign_target':'new','dates':{
             '2026-12-01':self.row,'2099-12-31':{'status':'pending'}}}),encoding='utf-8')
    def test_partial_motion_verification_accepts_only_prepared_subset(self):
        self.write();self.assertEqual(verify_motions(self.root,require_complete=False)['verified_motion_days'],1)
        with self.assertRaises(SubjectNotPrepared):verify_motions(self.root)
    def test_broken_prepared_motion_is_rejected_by_motion_verification(self):
        self.write();(self.root/'motions/test.gif').unlink()
        with self.assertRaises(SubjectNotPrepared):verify_motions(self.root,require_complete=False)
    def test_wrong_geometry_and_escaped_path_are_rejected(self):
        for field,value in [('motion_geometry_sha256','different'),('render_key','../outside')]:
            with self.subTest(field=field):
                before=self.row['subject'][field];self.row['subject'][field]=value;self.write()
                with self.assertRaises(SubjectNotPrepared):verify_motions(self.root,require_complete=False)
                self.row['subject'][field]=before
    def test_no_prepared_artwork_is_rejected(self):
        self.row['status']='pending';self.write()
        with self.assertRaises(SubjectNotPrepared):verify_motions(self.root,require_complete=False)

if __name__=='__main__':unittest.main()
