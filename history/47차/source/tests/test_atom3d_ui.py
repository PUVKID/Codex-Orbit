"""실제 제작 프레임·기하 메타·고정 문자와 시작 오류 경계를 검사합니다."""
import json
from pathlib import Path
import sys
import subprocess
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QImage, QPainter
from PySide6.QtWidgets import QApplication
from atom_frames import AtomAssetError, get_atom_frames
from app import Controller, Settings
import visuals


class Atom3DUITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qt = QApplication.instance() or QApplication([])

    def test_metadata_normals_match_actual_renderer_motion(self):
        frames = get_atom_frames()
        geometry = frames.manifest['geometry']
        self.assertEqual(tuple(geometry['ring_radii']), visuals.RING_RADII)
        self.assertEqual(tuple(map(tuple, geometry['axes'])), visuals.RING_AXES)
        self.assertEqual(tuple(geometry['ring_turns_per_period']), visuals.RING_TURNS)
        motion = json.loads((frames.directory / 'motion.json').read_text(encoding='utf-8'))
        for sample in motion['samples'][::60]:
            for index, expected in enumerate(sample['normals']):
                actual = visuals.ring_normal(index, sample['seconds'])
                for a, b in zip(actual, expected):
                    self.assertAlmostEqual(a, b, places=7)

    def test_draws_asset_without_flat_core_or_line_geometry(self):
        class SpyPainter(QPainter):
            def __init__(self, image):
                super().__init__(image)
                self.images = []
                self.ellipses = self.paths = 0
            def drawImage(self, rect, image, *args):
                self.images.append((QRectF(rect), image))
                return super().drawImage(rect, image, *args)
            def drawEllipse(self, *args):
                self.ellipses += 1
                return super().drawEllipse(*args)
            def drawPath(self, *args):
                self.paths += 1
                return super().drawPath(*args)
        image = QImage(148, 148, QImage.Format.Format_ARGB32_Premultiplied)
        image.fill(Qt.GlobalColor.transparent)
        painter = SpyPainter(image)
        painter.translate(74, 74)
        from elements import daily_element
        visuals.draw_orbit(painter, .7, '81.25%', .8125, 'fresh', True, element=daily_element())
        painter.end()
        self.assertEqual(painter.images[0][0], QRectF(-48, -74, 96, 96))
        from elements import daily_element
        from element_frames import get_element_frame
        original = get_element_frame(daily_element(),.7)
        colored = original
        self.assertEqual(painter.images[0][1], original)
        self.assertEqual(len(painter.images), 2)
        self.assertEqual(colored.width(),original.width())
        self.assertEqual(colored.height(),original.height())
        for y in range(original.height()):
            for x in range(original.width()):
                self.assertEqual(colored.pixelColor(x,y).alpha(),original.pixelColor(x,y).alpha())
        self.assertEqual((painter.ellipses, painter.paths), (0, 0))

    def test_text_layers_are_fixed_while_physical_frames_change(self):
        class LayerPainter(QPainter):
            def __init__(self, image):
                super().__init__(image)
                self.layers = []
            def drawImage(self, rect, image, *args):
                self.layers.append(image.copy())
                return super().drawImage(rect, image, *args)
        results = []
        for moment in (0, 2):
            image = QImage(148, 148, QImage.Format.Format_ARGB32_Premultiplied)
            image.fill(Qt.GlobalColor.transparent)
            painter = LayerPainter(image)
            painter.translate(74, 74)
            from elements import daily_element
            visuals.draw_orbit(painter, moment, '81.25%', .8125, 'fresh', True, element=daily_element())
            painter.end()
            results.append(painter.layers)
        self.assertNotEqual(results[0][0], results[1][0])
        self.assertEqual(results[0][1:], results[1][1:])

    def test_required_asset_failure_precedes_any_window_creation(self):
        before = set(self.qt.topLevelWidgets())
        with tempfile.TemporaryDirectory() as folder:
            with patch('app.get_atom_frames', side_effect=AtomAssetError('고립 손상 자산')):
                with self.assertRaisesRegex(AtomAssetError, '고립 손상 자산'):
                    Controller(Settings(folder), start_worker=False, start_usage=False)
        self.assertEqual(set(self.qt.topLevelWidgets()), before)

    def test_process_shared_zip_closes_without_resource_warning(self):
        root = Path(__file__).resolve().parents[1]
        code = ("import sys;sys.path.insert(0,'src');"
                "from atom_frames import get_atom_frames;"
                "a=get_atom_frames();a.frame(1);print('프레임 읽기 완료')")
        result = subprocess.run([sys.executable, '-B', '-X', 'utf8', '-W', 'always::ResourceWarning',
                                 '-c', code], cwd=root, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, timeout=8)
        self.assertEqual(result.returncode, 0, result.stderr.decode('utf-8'))
        self.assertIn('프레임 읽기 완료', result.stdout.decode('utf-8'))
        self.assertNotIn('ResourceWarning', result.stderr.decode('utf-8'))
