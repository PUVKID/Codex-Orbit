"""제작 자산과 분리된 작은 fixture로 로더의 입력 경계를 검사합니다."""
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtCore import QBuffer, QIODevice
from PySide6.QtGui import QImage, QColor
from atom_frames import AtomFrames, AtomAssetError, CACHE_LIMIT, FRAME_COUNT


def png_bytes(size=296):
    image = QImage(size, size, QImage.Format.Format_RGBA8888)
    image.fill(QColor(0, 0, 0, 0))
    image.setPixelColor(size // 2, size // 2, QColor(150, 150, 150, 255))
    buffer = QBuffer()
    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
    image.save(buffer, 'PNG')
    return bytes(buffer.data())


class AtomFrameTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = tempfile.TemporaryDirectory()
        cls.base = Path(cls.fixture.name)
        cls.png = png_bytes()
        with zipfile.ZipFile(cls.base / 'frames.zip', 'w', zipfile.ZIP_STORED) as archive:
            for index in range(FRAME_COUNT):
                archive.writestr(f'frame_{index:04d}.png', cls.png)
        cls.metadata = {'schema_version': 1, 'width': 296, 'height': 296, 'fps': 30,
                        'period_seconds': 18, 'frame_count': 540, 'frame_pattern': 'frame_{:04d}.png',
                        'archive': 'frames.zip', 'archive_sha256': cls.digest(cls.base),
                        'geometry': {'fixture': True}, 'lighting': {'fixture': True}, 'source': '고립 fixture'}

    @classmethod
    def tearDownClass(cls):
        cls.fixture.cleanup()

    @staticmethod
    def digest(directory):
        return hashlib.sha256((directory / 'frames.zip').read_bytes()).hexdigest()

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.root = Path(self.folder.name)
        shutil.copyfile(self.base / 'frames.zip', self.root / 'frames.zip')
        self.manifest = dict(self.metadata)
        self.save_manifest()

    def save_manifest(self):
        (self.root / 'manifest.json').write_text(json.dumps(self.manifest), encoding='utf-8')

    def loader(self):
        value = AtomFrames(self.root)
        self.addCleanup(value.close)
        return value

    def test_frame_timing_loop_and_bounded_lru(self):
        value = self.loader()
        self.assertEqual(value.frame_index(0), 0)
        self.assertEqual(value.frame_index(17.999), 539)
        self.assertEqual(value.frame_index(18), 0)
        self.assertEqual(value.frame_index(-.01), 539)
        for index in range(80):
            self.assertFalse(value.frame((index + .5) / 30).isNull())
        self.assertEqual(len(value.cache), CACHE_LIMIT)
        self.assertLessEqual(value.cache_bytes, 24 * 296 * 296 * 4)
        self.assertNotIn(0, value.cache)
        self.assertEqual(value.frame(18), value.frame(0))
        for invalid in (True, float('inf'), float('nan'), '0'):
            with self.assertRaises(AtomAssetError):
                value.frame(invalid)

    def test_missing_archive_and_hash_mismatch_are_explicit(self):
        (self.root / 'frames.zip').unlink()
        with self.assertRaises(AtomAssetError):
            self.loader()
        shutil.copyfile(self.base / 'frames.zip', self.root / 'frames.zip')
        self.manifest['archive_sha256'] = '0' * 64
        self.save_manifest()
        with self.assertRaisesRegex(AtomAssetError, 'SHA256'):
            self.loader()

    def test_manifest_contract_and_path_cannot_change(self):
        for key, invalid in (('archive', '../frames.zip'), ('frame_pattern', '../{}.png'),
                             ('width', 100000), ('frame_count', True), ('fps', 60),
                             ('source', {})):
            with self.subTest(key=key):
                self.manifest = dict(self.metadata)
                self.manifest[key] = invalid
                self.save_manifest()
                with self.assertRaises(AtomAssetError):
                    self.loader()

    def test_extra_duplicate_and_traversal_members_are_rejected(self):
        for extra in ('../escape.png', 'frame_0000.png', 'unexpected.png'):
            with self.subTest(extra=extra):
                shutil.copyfile(self.base / 'frames.zip', self.root / 'frames.zip')
                import warnings
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore', UserWarning)
                    with zipfile.ZipFile(self.root / 'frames.zip', 'a') as archive:
                        archive.writestr(extra, self.png)
                self.manifest['archive_sha256'] = self.digest(self.root)
                self.save_manifest()
                with self.assertRaisesRegex(AtomAssetError, '목록'):
                    self.loader()
                self.assertFalse((self.root.parent / 'escape.png').exists())

    def test_wrong_png_dimensions_are_checked_before_display(self):
        with zipfile.ZipFile(self.root / 'frames.zip', 'w') as archive:
            for index in range(FRAME_COUNT):
                archive.writestr(f'frame_{index:04d}.png', png_bytes(32) if index == 539 else self.png)
        self.manifest['archive_sha256'] = self.digest(self.root)
        self.save_manifest()
        with self.assertRaisesRegex(AtomAssetError, '296x296'):
            self.loader()

    def test_crc_corruption_is_not_hidden_by_matching_archive_hash(self):
        data = bytearray((self.root / 'frames.zip').read_bytes())
        offset = 30 + len('frame_0000.png')
        data[offset + 40] ^= 1
        (self.root / 'frames.zip').write_bytes(data)
        self.manifest['archive_sha256'] = self.digest(self.root)
        self.save_manifest()
        with self.assertRaisesRegex(AtomAssetError, 'CRC'):
            self.loader()

    def test_runtime_validation_is_reused_and_change_is_rejected(self):
        import atom_frames
        value = self.loader()
        with patch.object(atom_frames, '_runtime_frames', value):
            with patch.object(atom_frames, 'AtomFrames', side_effect=AssertionError('재검증 금지')):
                self.assertIs(atom_frames.get_atom_frames(), value)
                self.assertIs(atom_frames.get_atom_frames(), value)
            self.manifest['source'] = '변경된 fixture'
            self.save_manifest()
            with self.assertRaisesRegex(AtomAssetError, '변경'):
                atom_frames.get_atom_frames()

    def test_runtime_has_no_rendering_dependency_imports(self):
        import ast
        tree = ast.parse((Path(__file__).resolve().parents[1] / 'src' / 'atom_frames.py').read_text(encoding='utf-8'))
        modules = [node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)]
        modules += [alias.name for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names]
        self.assertFalse(any((name or '').split('.')[0] in ('PIL', 'numpy', 'moderngl', 'glcontext') for name in modules))


if __name__ == '__main__':
    unittest.main()
