"""실제 파일을 사용하는 중복·누락 방지 계약 검사. 새 그림 제작 검사는 아닙니다."""
import copy,json,sys,unittest
from datetime import date
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from daily_subjects import SubjectCatalog,DailyAssignments,SubjectCatalogError,SubjectNotPrepared,DAY_COUNT

class DailySubjectTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder=ROOT/'assets/daily-subjects'
        cls.rows=json.loads((cls.folder/'subjects.json').read_bytes())['subjects']
        cls.catalog=SubjectCatalog.load(cls.folder)

    def test_same_material_on_second_date_rejected(self):
        key=self.rows[0]['key']
        with self.assertRaisesRegex(SubjectCatalogError,'소재 재사용'):
            DailyAssignments(self.catalog,[{'date':d,'subject':key} for d in ['2026-12-01','2099-12-31']])

    def test_renaming_model_does_not_create_new_material(self):
        row=copy.deepcopy(self.rows[0]);row['key']='new-subject';row['name']='새 이름'
        with self.assertRaisesRegex(SubjectCatalogError,'동일 모형'):SubjectCatalog(self.folder,[row])

    def test_alias_collision_rejected(self):
        rows=copy.deepcopy(self.rows[:2]);rows[1]['aliases'].append(rows[0]['name'])
        with self.assertRaisesRegex(SubjectCatalogError,'동의어 중복'):SubjectCatalog(self.folder,rows)

    def test_identical_picture_rejected(self):
        rows=copy.deepcopy(self.rows[:2])
        for field in ['preview','preview_sha256']:rows[1][field]=rows[0][field]
        with self.assertRaisesRegex(SubjectCatalogError,'같은 그림'):SubjectCatalog(self.folder,rows)

    def test_missing_picture_and_invalid_hash_rejected(self):
        for field,value in [('preview','previews/does-not-exist.png'),('preview_sha256','0'*64)]:
            with self.subTest(field=field):
                row=copy.deepcopy(self.rows[0]);row[field]=value
                with self.assertRaises(SubjectCatalogError):SubjectCatalog(self.folder,[row])

    def test_event_requires_matching_subject(self):
        with self.assertRaisesRegex(SubjectCatalogError,'해당 행사'):
            DailyAssignments(self.catalog,[{'date':'2026-12-25','subject':self.rows[0]['key'],'event_kind':'christmas'}])

    def test_unprepared_date_does_not_fall_back(self):
        assignments=DailyAssignments(self.catalog,[])
        with self.assertRaises(SubjectNotPrepared):assignments.for_date(date(2099,12,31))
        self.assertEqual(assignments.readiness()['unprepared_days'],26694)
        with self.assertRaises(SubjectNotPrepared):assignments.require_release_ready()

    def test_endpoints_and_leap_date(self):
        days=['2026-12-01','2028-02-29','2099-12-31']
        assignments=DailyAssignments(self.catalog,[{'date':day,'subject':row['key']} for day,row in zip(days,self.rows)])
        for day in days:self.assertIsNotNone(assignments.for_date(date.fromisoformat(day)))
        self.assertEqual(DAY_COUNT,26694)
        with self.assertRaises(SubjectCatalogError):assignments.for_date(date(2100,1,1))

    def test_disk_manifest_is_incomplete(self):
        assignments=DailyAssignments.load(self.folder)
        self.assertFalse(assignments.readiness()['complete'])
        self.assertLess(len(assignments.dates),26694)

if __name__=='__main__':unittest.main(verbosity=2)
