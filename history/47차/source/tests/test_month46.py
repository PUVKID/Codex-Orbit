from pathlib import Path
from datetime import date
import sys,json,unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from daily_subjects import DailyAssignments
from calendar_art import design_for_date
from calendar_renderer import build_geometry
from calendar_month46 import MONTH_SUBJECTS
import numpy as np

class MonthlyProductionTests(unittest.TestCase):
    def test_complete_february_has_distinct_materials_and_real_motion(self):
        assignments=DailyAssignments.load(ROOT/'assets/daily-subjects')
        subjects=[]
        for d in range(1,29):
            subject=assignments.for_date(date(2026,2,d));subjects.append(subject.material_key)
            with self.subTest(day=d):
                design=design_for_date(date(2026,2,d),'US')
                for (vertices,indices),color,metal,rough in build_geometry(design):
                    self.assertTrue(np.isfinite(vertices).all())
                    self.assertTrue((np.linalg.norm(vertices[:,3:],axis=1)>.5).all())
                motion=ROOT/'assets/daily-subjects/motions'/(subject.render_key+'.gif')
                from PIL import Image
                with Image.open(motion) as image:self.assertEqual(image.n_frames,24)
        self.assertEqual(len(set(subjects)),28)

    def test_holiday_art_and_no_existing_material_reuse(self):
        self.assertEqual(len(MONTH_SUBJECTS),27)
        self.assertEqual([design_for_date(date(2026,2,d)).object_id for d in (16,17,18)],['bokjumeoni','yut_sticks','bokjori'])
        catalog=DailyAssignments.load(ROOT/'assets/daily-subjects')
        self.assertEqual(len(catalog.used),len(catalog.dates))

if __name__=='__main__':unittest.main(verbosity=2)
