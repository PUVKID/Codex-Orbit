"""조형 팩의 무결성·제한 캐시·재생 시간과 자원 종료를 확인합니다."""
import hashlib
import json
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from PySide6.QtCore import QBuffer, QIODevice
from PySide6.QtGui import QImage, QColor
import usage_frames as usage


class UsageFramesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory(); cls.root=Path(cls.temp.name)
        image=QImage(384,384,QImage.Format.Format_RGBA8888); image.fill(0)
        image.setPixelColor(192,192,QColor(180,210,230,128))
        buffer=QBuffer(); buffer.open(QIODevice.OpenModeFlag.WriteOnly); image.save(buffer,'PNG')
        cls.png=bytes(buffer.data()); buffer.close()
        cls.directory=cls.make_pack(cls.root/'valid')

    @classmethod
    def tearDownClass(cls):
        usage.close_usage_frames(); cls.temp.cleanup()

    @classmethod
    def make_pack(cls,path,transform=None,raw=None):
        path.mkdir()
        with zipfile.ZipFile(path/'frames.zip','w',compression=zipfile.ZIP_STORED) as archive:
            for index in range(360):
                name=f'frame_{index:04d}.png'
                if transform:name=transform(index,name)
                archive.writestr(name,cls.png if raw is None else raw)
        manifest={'schema_version':1,'width':384,'height':384,'fps':30,'period_seconds':12,'frame_count':360,
                  'frame_pattern':'frame_{:04d}.png','archive':'frames.zip','geometry':'검사 fixture',
                  'lighting':'검사 fixture','source':'검사 fixture',
                  'archive_sha256':hashlib.sha256((path/'frames.zip').read_bytes()).hexdigest()}
        (path/'manifest.json').write_text(json.dumps(manifest),encoding='utf-8')
        return path

    def tearDown(self):
        usage.close_usage_frames()

    def test_cache_loop_and_premultiplied(self):
        pack=usage.UsageFrames(self.directory)
        try:
            self.assertEqual(pack.frame(0),pack.frame(12))
            for index in range(40):pack.frame(index/30)
            self.assertEqual(len(pack.cache),16)
            self.assertLessEqual(pack.cache_bytes,16*384*384*4)
            image=pack.frame(0)
            self.assertEqual(image.format(),QImage.Format.Format_ARGB32_Premultiplied)
            color=image.pixelColor(192,192)
            self.assertEqual(color.alpha(),128)
            for actual,expected in zip((color.red(),color.green(),color.blue()),(180,210,230)):
                self.assertLessEqual(abs(actual-expected),1)
            self.assertEqual(image.pixelColor(0,0).alpha(),0)
        finally:pack.close()
        self.assertIsNone(pack.archive); self.assertIsNone(pack._stream); self.assertFalse(pack.cache)
        with self.assertRaises(usage.UsageAssetError):pack.frame(0)
        pack.close()

    def test_time_domain_and_exact_loop(self):
        for value in (True,None,'1',float('nan'),float('inf'),-float('inf'),10**400):
            with self.subTest(value=str(value)[:20]),self.assertRaises(usage.UsageAssetError):usage.UsageFrames.frame_index(value)
        for value in (0,.5,3,11.5,-.5):
            self.assertEqual(usage.UsageFrames.frame_index(value),usage.UsageFrames.frame_index(value+12))
        self.assertEqual(usage.UsageFrames.frame_index(-1/30),359)

    def test_single_shared_loader_and_reopen(self):
        with patch.object(usage,'asset_directory',return_value=self.directory):
            first=usage.preflight_usage_frames()
            self.assertIs(first,usage.preflight_usage_frames())
            self.assertEqual(usage.get_usage_frame(0),first.frame(0))
            usage.close_usage_frames(); self.assertIsNone(first.archive)
            second=usage.preflight_usage_frames(); self.assertIsNot(second,first)

    def test_missing_hash_and_duplicate_contract_rejected(self):
        with self.assertRaises(usage.UsageAssetError):usage.UsageFrames(self.root/'missing')
        path=self.make_pack(self.root/'hash')
        raw=(path/'manifest.json').read_text()
        manifest=json.loads(raw); manifest['archive_sha256']='0'*64
        (path/'manifest.json').write_text(json.dumps(manifest))
        with self.assertRaisesRegex(usage.UsageAssetError,'SHA256'):usage.UsageFrames(path)
        (path/'manifest.json').write_text(raw[:-1]+',"width":384}')
        with self.assertRaisesRegex(usage.UsageAssetError,'중복'):usage.UsageFrames(path)
        manifest=json.loads(raw); manifest['fps']=True
        (path/'manifest.json').write_text(json.dumps(manifest))
        with self.assertRaisesRegex(usage.UsageAssetError,'계약'):usage.UsageFrames(path)

    def test_path_members_and_wrong_png_rejected(self):
        path=self.make_pack(self.root/'traversal',lambda i,name:'../escape.png' if i==359 else name)
        with self.assertRaisesRegex(usage.UsageAssetError,'목록'):usage.UsageFrames(path)
        wrong=bytearray(self.png); wrong[16:20]=struct.pack('>I',192)
        path=self.make_pack(self.root/'wrong',raw=bytes(wrong))
        with self.assertRaisesRegex(usage.UsageAssetError,'RGBA'):usage.UsageFrames(path)

    def test_last_frame_crc_is_checked_during_preflight(self):
        path=self.make_pack(self.root/'crc')
        with zipfile.ZipFile(path/'frames.zip') as archive:offset=archive.getinfo('frame_0359.png').header_offset
        data=bytearray((path/'frames.zip').read_bytes()); name_len,extra_len=struct.unpack('<HH',data[offset+26:offset+30])
        data[offset+30+name_len+extra_len+50]^=1
        (path/'frames.zip').write_bytes(data)
        manifest=json.loads((path/'manifest.json').read_text()); manifest['archive_sha256']=hashlib.sha256(data).hexdigest()
        (path/'manifest.json').write_text(json.dumps(manifest))
        with self.assertRaisesRegex(usage.UsageAssetError,'CRC'):usage.UsageFrames(path)

    def test_asset_change_is_explicit(self):
        path=self.make_pack(self.root/'changed'); pack=usage.UsageFrames(path)
        try:
            with (path/'manifest.json').open('a') as stream:stream.write(' ')
            with self.assertRaisesRegex(usage.UsageAssetError,'변경'):pack.frame(0)
        finally:pack.close()


if __name__=='__main__':unittest.main()
