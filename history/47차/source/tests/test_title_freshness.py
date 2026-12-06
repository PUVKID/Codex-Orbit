"""제목 확인 시각에 따라 최신 로컬 제목을 선택하는 회귀 검사."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from core import title_catalog

class TitleFreshnessTests(unittest.TestCase):
    def read(self,index_time,cache_time):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            (root/'index.jsonl').write_text(json.dumps({'id':'chat','thread_name':'새 제목','updated_at':index_time})+'\n',encoding='utf-8')
            (root/'cache.json').write_text(json.dumps({'source':'Codex app list_threads','observed_at':cache_time,'titles':{'chat':'확인 캐시 제목'}}),encoding='utf-8')
            return title_catalog(root/'index.jsonl',root/'cache.json')['chat']
    def test_newer_index_wins_over_stale_cache(self):
        result=self.read('2026-10-25T22:27:12.2351011Z','2026-10-25T08:56:24+00:00')
        self.assertEqual(result['title'],'새 제목')
        self.assertEqual(result['source'],'로컬 session_index.jsonl')
    def test_newer_verified_cache_still_wins(self):
        self.assertEqual(self.read('2026-10-24T08:00:00Z','2026-10-25T08:00:00Z')['title'],'확인 캐시 제목')
    def test_offsets_are_compared_as_instants(self):
        self.assertEqual(self.read('2026-10-26T07:00:00+09:00','2026-10-25T21:59:59Z')['title'],'새 제목')
    def test_unknown_times_preserve_verified_cache_preference(self):
        for index_time,cache_time in [('미기록',None),(None,'오류'),('2026-10-26T07:00:00','2026-10-25T08:00:00Z')]:
            self.assertEqual(self.read(index_time,cache_time)['title'],'확인 캐시 제목')
