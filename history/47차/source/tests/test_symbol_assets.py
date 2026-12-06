"""기능 표식의 실제 제작 파일·해시·고정 경로 경계를 검사합니다."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from PySide6.QtGui import QImage, QColor
from PySide6.QtCore import QBuffer, QIODevice
from brand import SYMBOL_NAMES, validate_symbols, symbol_image
from atom_frames import AtomAssetError


class SymbolAssetTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.icons = self.root / 'icons3d'
        self.icons.mkdir()
        image = QImage(96,96,QImage.Format.Format_RGBA8888)
        image.fill(QColor(0,0,0,0))
        image.setPixelColor(48,48,QColor(200,200,200,255))
        buffer = QBuffer()
        buffer.open(QIODevice.OpenModeFlag.WriteOnly)
        image.save(buffer,'PNG')
        self.data = bytes(buffer.data())
        files = {}
        for name in SYMBOL_NAMES:
            (self.icons/(name+'.png')).write_bytes(self.data)
            files[name] = {'filename':name+'.png','sha256':hashlib.sha256(self.data).hexdigest()}
        self.metadata = {'schema_version':1,'files':files}
        self.write_manifest()
        validate_symbols.cache_clear()
        symbol_image.cache_clear()
        self.addCleanup(validate_symbols.cache_clear)
        self.addCleanup(symbol_image.cache_clear)
        replacement = patch('brand.asset_directory',return_value=self.root/'atom3d')
        replacement.start()
        self.addCleanup(replacement.stop)

    def write_manifest(self):
        (self.icons/'manifest.json').write_text(json.dumps(self.metadata),encoding='utf-8')

    def test_exact_seven_real_sources_are_read_and_scaled_without_redrawing(self):
        sources = validate_symbols()
        self.assertEqual(set(sources),set(SYMBOL_NAMES))
        for name in SYMBOL_NAMES:
            self.assertEqual(sources[name].pixelColor(48,48),QColor(200,200,200,255))
            self.assertEqual(symbol_image(name).width(),20)
        self.assertIs(sources,validate_symbols())

    def test_missing_or_corrupt_required_symbol_is_explicit_failure(self):
        path = self.icons/'model.png'
        path.unlink()
        with self.assertRaises(AtomAssetError):
            validate_symbols()
        path.write_bytes(self.data+'손상'.encode('utf-8'))
        with self.assertRaisesRegex(AtomAssetError,'SHA256'):
            validate_symbols()

    def test_manifest_cannot_redirect_symbol_paths_or_add_unknown_members(self):
        self.metadata['files']['model']['filename'] = '../model.png'
        self.write_manifest()
        with self.assertRaisesRegex(AtomAssetError,'고정 파일'):
            validate_symbols()
        self.metadata['files']['model']['filename'] = 'model.png'
        self.metadata['files']['unknown'] = dict(self.metadata['files']['model'])
        self.write_manifest()
        with self.assertRaisesRegex(AtomAssetError,'일곱 개 목록'):
            validate_symbols()

    def test_small_source_shape_is_enlarged_without_changing_its_aspect(self):
        image = QImage(96,96,QImage.Format.Format_RGBA8888)
        image.fill(QColor(0,0,0,0))
        for y in range(40,52):
            for x in range(44,50):
                image.setPixelColor(x,y,QColor(180,180,180,255))
        buffer = QBuffer()
        buffer.open(QIODevice.OpenModeFlag.WriteOnly)
        image.save(buffer,'PNG')
        data = bytes(buffer.data())
        (self.icons/'model.png').write_bytes(data)
        self.metadata['files']['model']['sha256'] = hashlib.sha256(data).hexdigest()
        self.write_manifest()
        result = symbol_image('model',20)
        points = [(x,y) for y in range(20) for x in range(20) if result.pixelColor(x,y).alpha()>128]
        width = max(x for x,_ in points)-min(x for x,_ in points)+1
        height = max(y for _,y in points)-min(y for _,y in points)+1
        self.assertGreaterEqual(height,14)
        self.assertGreater(width/height,.4)
        self.assertLess(width/height,.6)
