from pathlib import Path
from datetime import date,timedelta
import unittest,json,copy,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from daily_subjects import SubjectCatalog,DailyAssignments,SubjectCatalogError,SubjectNotPrepared,FIRST,LAST
from daily_runtime46 import index,subject_for_date
from calendar_art import design_for_date
from calendar_renderer import build_geometry
import numpy as np

class Calendar46Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder=ROOT/'assets/daily-subjects'
        cls.catalog=SubjectCatalog.load(cls.folder)
        cls.assignments=DailyAssignments.load(cls.folder)
        cls.rows=json.loads((cls.folder/'assignments.json').read_bytes())['assignments']

    def test_entire_period_has_one_status_and_no_hidden_fallback(self):
        expected=set();day=FIRST
        while day<=LAST:expected.add(day.isoformat());day+=timedelta(days=1)
        self.assertEqual(set(index()),expected)
        self.assertEqual(len(expected),27028)
        ready={key for key,row in index().items() if row['status']=='prepared'}
        self.assertEqual(ready,{x.isoformat() for x in self.assignments.dates})
        self.assertEqual(len(ready),len({row['subject']['key'] for row in index().values() if row['status']=='prepared'}))
        for key,row in index().items():
            if row['status']=='unprepared':self.assertNotIn('subject',row)

    def test_every_ready_date_matches_catalog_and_actual_geometry(self):
        # 147종 전체 GPU 재촬영 대신 배정과 실제 메시 생성 경로를 확인합니다.
        for row in self.rows:
            with self.subTest(day=row['date']):
                day=date.fromisoformat(row['date']);country=(row.get('countries') or ['KR'])[0]
                design=design_for_date(day,country)
                self.assertEqual(design.object_id,self.catalog.subjects[row['subject']].render_key)
                self.assertEqual(index()[row['date']]['subject']['key'],row['subject'])
                geometry=build_geometry(design)
                self.assertTrue(geometry)
                self.assertTrue(all(np.isfinite(part[0][0]).all() for part in geometry))

    def test_unprepared_date_raises_without_legacy_art(self):
        key=next(key for key,row in index().items() if row['status']=='unprepared')
        with self.assertRaises(SubjectNotPrepared):design_for_date(date.fromisoformat(key))

    def test_region_specific_festival_is_not_reused_in_another_region(self):
        row=next(x for x in self.rows if x.get('countries'))
        day=date.fromisoformat(row['date']);allowed=row['countries'][0]
        self.assertIsNotNone(subject_for_date(day,allowed))
        other='US' if allowed!='US' else 'KR'
        with self.assertRaises(SubjectNotPrepared):subject_for_date(day,other)

    def test_green_grapes_are_not_a_second_material(self):
        source=json.loads((self.folder/'inherited-subjects45.json').read_bytes())['subjects']
        rows=[row for row in source if row['render_key'] in ('grape','muscat')]
        with self.assertRaises(SubjectCatalogError):SubjectCatalog(self.folder,rows)

    def test_gift_event_label_does_not_create_second_material(self):
        source=json.loads((self.folder/'inherited-subjects45.json').read_bytes())['subjects']
        rows=[row for row in source if row['render_key'] in ('special_christmas_eve','special_public_holiday')]
        with self.assertRaises(SubjectCatalogError):SubjectCatalog(self.folder,rows)

    def test_external_unreviewed_candidate_cannot_be_prepared(self):
        from external_subjects46 import record
        with self.assertRaisesRegex(ValueError,'검토 미완료'):record('external46_fox',require_reviewed=True)

    def test_incomplete_revision_cannot_be_released(self):
        self.assertFalse(self.assignments.readiness()['complete'])
        with self.assertRaises(SubjectNotPrepared):self.assignments.require_release_ready()

if __name__=='__main__':unittest.main(verbosity=2)
