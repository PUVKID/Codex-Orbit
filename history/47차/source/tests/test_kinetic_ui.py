"""14차 두 화면과 실제 독립 3차원 회전의 수락 조건입니다."""
from pathlib import Path
import sys, tempfile, unittest, math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from PySide6.QtWidgets import QApplication, QPushButton, QLineEdit
from app import Controller, Settings
from qt_test_support import cleanup_qt_widgets

class KineticUITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.qt=QApplication.instance() or QApplication([])
    def setUp(self):
        self.addCleanup(cleanup_qt_widgets,self)
        self.folder=tempfile.TemporaryDirectory();self.addCleanup(self.folder.cleanup)
        self.c=Controller(Settings(self.folder.name),start_worker=False,start_usage=False);self.addCleanup(self.c.close)
    def test_only_two_pages_and_no_removed_entrypoints_or_editors(self):
        w=self.c.window
        self.assertEqual([w.tabs.tabText(i) for i in range(w.tabs.count())],['변경 기록','사용 한도'])
        self.assertFalse(w.findChildren(QLineEdit))
        self.assertFalse(hasattr(w,'editor'))
        self.assertFalse(hasattr(w,'build_settings'))
        actions=[a.text() for a in self.c.orbit.create_menu().actions()]
        for text in actions+[b.text() for b in w.findChildren(QPushButton)]:
            # 31차 사용자 요청인 표시 전용 화면 설정만 명시적으로 허용합니다.
            if text == '화면 설정':
                continue
            self.assertFalse(any(word in text for word in ('설정','지침','도움말')),text)
    def test_normals_cannot_be_explained_by_one_common_rotation(self):
        from visuals import ring_normal, MOTION_PERIOD, RING_TURNS, RING_AXES
        self.assertEqual(len(set(RING_TURNS)),3)
        self.assertLess(min(RING_TURNS),0)
        self.assertEqual(len(set(RING_AXES)),3)
        dots=[]
        for t in (0,2,4,6,8):
            normals=[ring_normal(i,t) for i in range(3)]
            dots.append(sum(a*b for a,b in zip(normals[0],normals[1])))
        self.assertGreater(max(dots)-min(dots),.15)
        for i in range(3):
            for a,b in zip(ring_normal(i,0),ring_normal(i,MOTION_PERIOD)):self.assertAlmostEqual(a,b,places=8)
    def test_diagnostics_are_visible_readonly_when_error_occurs(self):
        self.c.show()
        self.c.status({'state':'오류 · 재시도','error':'검사 원문 오류','time':'now'})
        self.qt.processEvents()
        self.assertTrue(self.c.window.diagnostics.isVisible())
        self.assertIn('검사 원문 오류',self.c.window.diagnostics.text())
        self.assertFalse(hasattr(self.c.window.diagnostics,'setReadOnly'))

    def test_each_normal_and_projected_relative_angle_change(self):
        from visuals import ring_normal, ring_points, project_point, MOTION_PERIOD, RING_TURNS
        def angle(index,t):
            pts=[project_point(p) for p in ring_points(index,t)]
            mx=sum(p[0] for p in pts)/len(pts);my=sum(p[1] for p in pts)/len(pts)
            xx=sum((p[0]-mx)**2 for p in pts);yy=sum((p[1]-my)**2 for p in pts)
            xy=sum((p[0]-mx)*(p[1]-my) for p in pts)
            return math.degrees(.5*math.atan2(2*xy,xx-yy))
        for index in range(3):
            # 서로 다른 실제 주기의 반주기에서 같은 변화량 하한을 검사합니다.
            first=ring_normal(index,0)
            later=ring_normal(index,MOTION_PERIOD/(2*abs(RING_TURNS[index])))
            self.assertGreater(sum((a-b)**2 for a,b in zip(first,later)),.05)
            self.assertAlmostEqual(sum(v*v for v in later),1,places=8)
        import json
        from atom_frames import get_atom_frames
        frames=get_atom_frames()
        samples=json.loads((frames.directory/'motion.json').read_text(encoding='utf-8'))['samples'][:540]
        self.assertEqual(len(samples),540)
        self.assertTrue(any(sample['seconds']==2 for sample in samples))
        for sample in samples:
            for index,expected in enumerate(sample['normals']):
                actual=ring_normal(index,sample['seconds'])
                self.assertAlmostEqual(sum(v*v for v in actual),1,places=8)
                for left,right in zip(actual,expected):
                    self.assertAlmostEqual(left,right,places=7)
        differences=[(angle(0,t)-angle(1,t))%180 for t in (0,2,4)]
        self.assertGreater(max(differences)-min(differences),20)
