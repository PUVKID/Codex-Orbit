import unittest,tempfile,sys,hashlib,base64
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import queued_publication as q
class Schema2Tests(unittest.TestCase):
 def row(self,name,b):return {'path':name,'before_sha256':None,'sha256':hashlib.sha256(b).hexdigest(),'content_base64':base64.b64encode(b).decode()}
 def test_old_count_limit_preserved(self):
  with tempfile.TemporaryDirectory()as d,self.assertRaises(ValueError):q.plan_files(Path(d),{'schema_version':1,'files':[self.row('f'+str(i),b'x')for i in range(1001)]})
 def test_schema2_accepts_real_asset_set(self):
  with tempfile.TemporaryDirectory()as d:self.assertEqual(len(q.plan_files(Path(d),{'schema_version':2,'files':[self.row('f'+str(i),b'x')for i in range(1001)]})),1001)
 def test_old_file_limit_preserved(self):
  with tempfile.TemporaryDirectory()as d,self.assertRaises(ValueError):q.plan_files(Path(d),{'schema_version':1,'files':[self.row('font',b'x'*(5*1024**2+1))]})
 def test_schema2_large_font(self):
  with tempfile.TemporaryDirectory()as d:self.assertEqual(len(q.plan_files(Path(d),{'schema_version':2,'files':[self.row('font',b'x'*(6*1024**2))]})),1)
 def test_new_file_limit(self):
  with tempfile.TemporaryDirectory()as d,self.assertRaises(ValueError):q.plan_files(Path(d),{'schema_version':2,'files':[self.row('font',b'x'*(32*1024**2+1))]})
 def test_unknown_schema(self):
  with tempfile.TemporaryDirectory()as d,self.assertRaises(ValueError):q.plan_files(Path(d),{'schema_version':3,'files':[self.row('f',b'x')]})
