"""12차 원래 크기 브랜드와 실제 상태 문구의 회귀 검사입니다."""
import sys
from pathlib import Path
import tempfile
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtWidgets import QApplication
from app import Controller, Settings
from qt_test_support import cleanup_qt_widgets

class BrandTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qt = QApplication.instance() or QApplication([])

    def setUp(self):
        self.addCleanup(cleanup_qt_widgets, self)
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.c = Controller(Settings(self.folder.name), start_worker=False, start_usage=False)
        self.addCleanup(self.c.close)

    def test_static_mark_derives_from_metal_asset_and_preserves_tonal_structure(self):
        from brand import brand_image
        for size in (16, 24, 32, 48, 64, 128, 256):
            image = brand_image(size)
            self.assertEqual((image.width(), image.height()), (size, size))
            self.assertEqual(image.pixelColor(0, 0).alpha(), 0)
            from atom_frames import get_atom_frames
            from PySide6.QtCore import Qt, QRect
            source = get_atom_frames().frame(0)
            if size <= 32:
                source = source.copy(QRect(16, 16, 264, 264))
            expected = source.scaled(size, size, Qt.AspectRatioMode.KeepAspectRatio,
                                     Qt.TransformationMode.SmoothTransformation)
            self.assertEqual(image, expected, '정적 브랜드는 실제 금속 원자 프레임에서만 파생됩니다.')
            levels = []
            for y in range(size):
                for x in range(size):
                    color = image.pixelColor(x, y)
                    self.assertEqual(color.red(), color.green())
                    self.assertEqual(color.green(), color.blue())
                    if color.alpha() > 220:
                        levels.append(color.red())
            self.assertTrue(levels, '금속의 불투명 핵심 픽셀이 남아 있어야 합니다.')
            self.assertGreater(max(levels) - min(levels), 60)
            points = [(x, y) for y in range(size) for x in range(size)
                      if image.pixelColor(x, y).alpha() > 0]
            self.assertGreater(min(x for x, _ in points), 0)
            self.assertLess(max(x for x, _ in points), size-1)
            self.assertGreater(min(y for _, y in points), 0)
            self.assertLess(max(y for _, y in points), size-1)
            for x, y in ((0, 0), (size-1, 0), (0, size-1), (size-1, size-1)):
                self.assertEqual(image.pixelColor(x, y).alpha(), 0)

    def test_status_words_follow_actual_health_and_unread_state(self):
        from visuals import status_label
        self.assertEqual(status_label(True, False), '감시 중')
        self.assertEqual(status_label(False, False), '확인 필요')
        self.assertEqual(status_label(True, True), '새 변경')
        self.assertEqual(status_label(False, True), '새 변경')

    def test_header_and_notice_use_visible_consistent_brand(self):
        self.c.receive({'id': 'brand', 'target': 'brand', 'after': {'model': 'm'}})
        self.c.show()
        self.qt.processEvents()
        for surface, size in ((self.c.window, 40), (self.c.notice, 32)):
            self.assertEqual(surface.brand_mark.isVisible(), surface is self.c.window)
            self.assertEqual(surface.brand_mark.width(), size)
            self.assertFalse(surface.brand_mark.pixmap().isNull())
            self.assertEqual(surface.brand_mark.accessibleName(), 'Codex Orbit 로고')
