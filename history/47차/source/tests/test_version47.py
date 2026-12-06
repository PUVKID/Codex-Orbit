"""차수 버전과 설치·업데이트 비교를 함께 확인합니다."""
import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
from app_version import VERSION,REVISION
from update_widgets import VERSION as DISPLAY_VERSION
from safe_update import _newer

class RevisionVersionTests(unittest.TestCase):
    def test_revision_display_and_installer_use_same_version(self):
        self.assertEqual(VERSION,f'{REVISION // 10}.{REVISION % 10}.0')
        if ROOT.name.endswith('차') and ROOT.name[:-1].isdigit():
            self.assertEqual(ROOT.name,f'{REVISION}차')
        self.assertEqual(DISPLAY_VERSION,VERSION)
        self.assertIn('AppVersion='+VERSION,(ROOT/'tools/installer47.iss').read_text(encoding='utf-8'))
    def test_update_comparison_accepts_revision_versions(self):
        self.assertTrue(_newer('4.7.0','3.13.0'))
        self.assertTrue(_newer('4.8.0','4.7.0'))
        self.assertFalse(_newer('3.15.0','4.7.0'))

if __name__=='__main__':unittest.main()
