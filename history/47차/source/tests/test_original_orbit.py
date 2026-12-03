"""실제 금속 메시 제작 메타의 세 닫힌 궤도와 프레임 합성을 검증합니다."""
import math
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtCore import Qt
from PySide6.QtGui import QImage, QPainter
from PySide6.QtWidgets import QApplication
from visuals import draw_orbit, orbit_segments

class OriginalOrbitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qt = QApplication.instance() or QApplication([])

    def test_three_ellipses_stay_closed_and_open_in_depth_throughout_loop(self):
        for moment in (0, 1.5, 3, 6, 9, 11.9):
            parts = orbit_segments(moment)
            for index in range(3):
                ring = [part for part in parts if part[3] == index]
                self.assertEqual(len(ring), 96)
                points = lambda offset: sorted((round(p[offset][0], 6), round(p[offset][1], 6)) for p in ring)
                self.assertEqual(points(1), points(2), '세 타원은 각각 닫혀 있어야 합니다.')
                width=max(p[1][0] for p in ring)-min(p[1][0] for p in ring)
                height=max(p[1][1] for p in ring)-min(p[1][1] for p in ring)
                diameter=max(math.hypot(a[1][0]-b[1][0],a[1][1]-b[1][1]) for a in ring for b in ring)
                from visuals import RING_RADII
                # 제작 카메라의 화면 반폭77을 논리74px로 옮긴 원근 장축입니다.
                expected_diameter = 2 * RING_RADII[index] * 74 / 77
                self.assertGreaterEqual(diameter, expected_diameter * .99)
                self.assertLess(diameter, expected_diameter * 1.02)
                self.assertGreater(min(width,height),0)
                self.assertGreater(max(p[0] for p in ring)-min(p[0] for p in ring),0)

    def test_runtime_uses_baked_physical_frames_without_flat_paths(self):
        class CountPainter(QPainter):
            paths = 0
            polygons = 0
            def drawPath(self, *args):
                self.paths += 1
                return super().drawPath(*args)
            def drawPolygon(self, *args):
                self.polygons += 1
                return super().drawPolygon(*args)
        image = QImage(148,148,QImage.Format.Format_ARGB32_Premultiplied)
        image.fill(Qt.GlobalColor.transparent)
        painter = CountPainter(image)
        painter.translate(74,74)
        draw_orbit(painter, .7, '81%', .81, 'fresh', True)
        painter.end()
        self.assertEqual(painter.paths, 0)
        self.assertEqual(painter.polygons, 0)
