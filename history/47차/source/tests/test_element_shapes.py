"""31종 자산 계약과 하루 한 원소의 제한 재생기를 검사합니다."""
from pathlib import Path
import hashlib
import io
import json
import math
import sys
import tempfile
import unittest
import zipfile
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from PySide6.QtCore import QBuffer,QIODevice,Qt
from PySide6.QtGui import QImage,QColor
from elements import ELEMENTS
import element_frames as frames


class ElementShapesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name)
        image=QImage(192,192,QImage.Format.Format_RGBA8888);image.fill(Qt.GlobalColor.transparent)
        image.setPixelColor(90,90,QColor(90,150,230,255))
        buffer=QBuffer();buffer.open(QIODevice.OpenModeFlag.WriteOnly);image.save(buffer,'PNG');raw=bytes(buffer.data())
        for number in (1,2):
            folder=cls.root/f'{number:02d}_{ELEMENTS[number-1].symbol}';folder.mkdir()
            with zipfile.ZipFile(folder/'frames.zip','w') as archive:
                for index in range(540):archive.writestr(f'frame_{index:04d}.png',raw)
            manifest={'schema_version':1,'number':number,'symbol':ELEMENTS[number-1].symbol,'width':192,'height':192,'fps':30,'period_seconds':18,'frame_count':540,'frame_pattern':'frame_{:04d}.png','archive':'frames.zip','archive_sha256':hashlib.sha256((folder/'frames.zip').read_bytes()).hexdigest()}
            (folder/'manifest.json').write_text(json.dumps(manifest),encoding='utf-8')

    @classmethod
    def tearDownClass(cls):frames.close_element_frames();cls.temp.cleanup()

    def tearDown(self):frames.close_element_frames()

    def test_exact_frame_format_and_period(self):
        reader=frames.ElementFrames(1,self.root)
        try:
            image=reader.frame(0)
            self.assertEqual((image.width(),image.height()),(192,192));self.assertEqual(image.pixelColor(0,0).alpha(),0)
            self.assertEqual(image,reader.frame(18));self.assertEqual(image,reader.frame(-18))
        finally:reader.close()

    def test_cache_never_exceeds_24_frames(self):
        reader=frames.ElementFrames(1,self.root)
        try:
            for index in range(100):reader.frame(index/30)
            self.assertEqual(len(reader.cache),24);self.assertLessEqual(reader.cache_bytes,24*192*192*4)
        finally:reader.close()

    def test_day_switch_closes_previous_archive_and_cache(self):
        with patch('element_frames.asset_directory',return_value=self.root):
            first=frames.preflight_element_frames(ELEMENTS[0]);first.frame(1)
            second=frames.preflight_element_frames(ELEMENTS[1])
            self.assertIsNone(first.archive);self.assertFalse(first.cache);self.assertEqual(second.number,2)
            restored=frames.preflight_element_frames(ELEMENTS[0]);self.assertIsNone(second.archive);self.assertEqual(restored.number,1)

    def test_missing_element_does_not_fallback_to_previous(self):
        with patch('element_frames.asset_directory',return_value=self.root):
            old=frames.preflight_element_frames(1)
            with self.assertRaises(frames.ElementAssetError):frames.get_element_frame(3,0)
            self.assertIsNone(old.archive);self.assertIsNone(frames._active)

    def test_invalid_number_and_nonfinite_elapsed_rejected(self):
        for number in (True,0,32,1.0,'1'):
            with self.assertRaises(frames.ElementAssetError):frames.ElementFrames(number,self.root)
        reader=frames.ElementFrames(1,self.root)
        try:
            for elapsed in (True,float('nan'),float('inf'),'0'):
                with self.assertRaises(frames.ElementAssetError):reader.frame(elapsed)
        finally:reader.close()

    def test_tampered_archive_rejected(self):
        import shutil
        with tempfile.TemporaryDirectory() as temporary:
            target=Path(temporary);shutil.copytree(self.root/'01_H',target/'01_H')
            with (target/'01_H/frames.zip').open('ab') as stream:stream.write(b'changed')
            with self.assertRaisesRegex(frames.ElementAssetError,'해시'):frames.ElementFrames(1,target)

    def test_exact_manifest_types_and_duplicate_fields(self):
        import shutil
        with tempfile.TemporaryDirectory() as temporary:
            target=Path(temporary);shutil.copytree(self.root/'01_H',target/'01_H');path=target/'01_H/manifest.json'
            manifest=json.loads(path.read_text());manifest['fps']=30.0;path.write_text(json.dumps(manifest))
            with self.assertRaisesRegex(frames.ElementAssetError,'계약'):frames.ElementFrames(1,target)
            path.write_text('{"number":1,"number":1}')
            with self.assertRaisesRegex(frames.ElementAssetError,'중복'):frames.ElementFrames(1,target)

    def test_production_31_unique_geometry_colors_and_complete_manifests(self):
        root=frames.asset_directory();geometry=set();colors=set();archives=set()
        for element in ELEMENTS:
            folder=root/f'{element.number:02d}_{element.symbol}';manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'))
            self.assertEqual(manifest['number'],element.number);self.assertEqual(manifest['frame_count'],540)
            self.assertTrue(manifest['loop_pixels_equal']);self.assertTrue(manifest['shape']);self.assertTrue(manifest['normal_mesh']);self.assertTrue(manifest['depth_buffer'])
            geometry.add(manifest['geometry_sha256']);colors.add(manifest['color']);archives.add(manifest['archive_sha256'])
            self.assertEqual(manifest['color'],element.color)
        self.assertEqual(len(geometry),31);self.assertEqual(len(colors),31);self.assertEqual(len(archives),31)


if __name__=='__main__':unittest.main()
