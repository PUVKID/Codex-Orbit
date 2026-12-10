import unittest,sys,datetime as dt
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import queued_release as r
class ReleaseTests(unittest.TestCase):
 def setUp(self):
  self.ids=['orbit49-fonts','orbit49-themes','orbit49-application','orbit49-data-comparison','orbit491-finish'];self.c={'repository':'PUVKID/Codex-Orbit','tag_name':'v4.9.1','not_before':'2026-12-16T09:00:00+09:00','required_ids':self.ids,'assets':[{'name':n,'bytes':123,'sha256':'a'*64}for n in ['CodexOrbit.exe','CodexOrbit-Setup.exe']]};self.q={'entries':[{'id':n,'payload_commit':str(i)*40}for i,n in enumerate(self.ids)]};self.s={'published':{x['id']:{'payload_commit':x['payload_commit']}for x in self.q['entries']}};self.now=dt.datetime.fromisoformat('2026-12-16T09:00:00+09:00')
 def test_before_date(self):self.assertFalse(r.ready(self.c,self.q,self.s,self.now-dt.timedelta(seconds=1)))
 def test_missing_package(self):self.s['published'].pop(self.ids[0]);self.assertFalse(r.ready(self.c,self.q,self.s,self.now))
 def test_all_packages(self):self.assertTrue(r.ready(self.c,self.q,self.s,self.now))
 def test_wrong_commit(self):
  self.s['published'][self.ids[0]]['payload_commit']='f'*40
  with self.assertRaises(ValueError):r.ready(self.c,self.q,self.s,self.now)
 def test_duplicate_requirements(self):
  self.c['required_ids']=[self.ids[0]]*5
  with self.assertRaises(ValueError):r.ready(self.c,self.q,self.s,self.now)
 def test_assets(self):r.check_assets(self.c,[{'name':a['name'],'size':a['bytes'],'digest':'sha256:'+a['sha256'],'state':'uploaded'}for a in self.c['assets']])
 def test_bad_asset_digest(self):
  with self.assertRaises(ValueError):r.check_assets(self.c,[{'name':a['name'],'size':a['bytes'],'digest':'sha256:'+'b'*64,'state':'uploaded'}for a in self.c['assets']])
 def test_duplicate_actual_asset_is_not_a_complete_pair(self):
  a=self.c['assets'][0];item={'name':a['name'],'size':a['bytes'],'digest':'sha256:'+a['sha256'],'state':'uploaded'}
  with self.assertRaises(ValueError):r.check_assets(self.c,[item,item.copy()])
 def test_duplicate_expected_asset_configuration(self):
  assets=[{'name':a['name'],'size':a['bytes'],'digest':'sha256:'+a['sha256'],'state':'uploaded'}for a in self.c['assets']];self.c['assets'].append(self.c['assets'][0].copy())
  with self.assertRaises(ValueError):r.check_assets(self.c,assets)
