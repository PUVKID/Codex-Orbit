"""병렬 복사가 필요한 파일을 보존하고 제외한 과거 영상은 다시 넣지 않습니다."""
import tempfile,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from build_common47 import copy_runtime_assets

class RuntimeCopyTests(unittest.TestCase):
    def test_nested_assets_and_exclusions(self):
        with tempfile.TemporaryDirectory(prefix='copy-check47-') as directory:
            base=Path(directory);source=base/'source';target=base/'runtime';source.mkdir();target.mkdir()
            files={'font.ttf':b'font','emoji17/test.png':b'emoji','atom3d/LICENSE.txt':b'license',
                   'atom3d/creation_report.json':b'private report','elements3d/old.gif':b'old'}
            for name,data in files.items():
                p=source/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
            copy_runtime_assets(source,target)
            for name in ('font.ttf','emoji17/test.png','atom3d/LICENSE.txt'):
                self.assertEqual((target/name).read_bytes(),files[name])
            self.assertFalse((target/'atom3d/creation_report.json').exists())
            self.assertFalse((target/'elements3d').exists())

if __name__=='__main__':unittest.main()
