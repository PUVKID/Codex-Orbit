"""범위 누락·중복 및 미완성 묶음의 잘못된 완료 판정을 방지합니다."""
from pathlib import Path
import importlib.util,sys,unittest,tempfile
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'src'),str(ROOT/'tools')]
spec=importlib.util.spec_from_file_location('producer',ROOT/'tools/produce_decade46.py')
producer=importlib.util.module_from_spec(spec);spec.loader.exec_module(producer)

class DecadeBatchesTests(unittest.TestCase):
    def test_degenerate_pole_normal_stays_finite(self):
        import numpy as np
        from calendar_renderer import _transformed
        vertices=np.array([[0,0,0,0,0,0],[1,0,0,0,1,0],[0,1,0,0,1,0]],dtype='f4')
        mesh=_transformed((vertices,np.array([0,1,2],dtype='u4')))
        self.assertTrue(np.isfinite(mesh[0]).all())
        self.assertTrue((np.linalg.norm(mesh[0][:,3:],axis=1)>.5).all())
        with self.assertRaises(ValueError):_transformed((vertices,np.array([0,1,2],dtype='u4')),scale=(0,1,1))
    def test_all_dates_covered_once_and_leap_days_preserved(self):
        chunks=producer.year_chunks();days=[]
        for first,last in chunks:days.extend(producer.all_days(first,last))
        self.assertEqual(len(days),27028);self.assertEqual(len(days),len(set(days)))
        self.assertEqual(len(list(producer.all_days(2026,2035))),3652)
        self.assertEqual(chunks[-1],(2096,2099))
        self.assertEqual(days[0].isoformat(),'2026-01-01');self.assertEqual(days[-1].isoformat(),'2099-12-31')

    def test_model_change_cannot_reuse_stale_motion_as_current(self):
        original=producer.ASSETS
        with tempfile.TemporaryDirectory(prefix='batch-check-') as temp:
            producer.ASSETS=Path(temp);(Path(temp)/'motions').mkdir();(Path(temp)/'motions/test.gif').write_bytes(b'stale')
            try:
                row={'subject':{'render_key':'test','geometry_sha256':'new','motion_geometry_sha256':'old'}}
                self.assertFalse(producer.current_motion(row))
                row['subject']['motion_geometry_sha256']='new';self.assertTrue(producer.current_motion(row))
            finally:producer.ASSETS=original

if __name__=='__main__':unittest.main(verbosity=2)
