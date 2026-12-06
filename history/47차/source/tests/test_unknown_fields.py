"""개별 모델·추론 필드의 미확인을 화면에서 명시하는 검사."""
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from app import model_label,model_card_label
class UnknownFieldsTests(unittest.TestCase):
 def test_null_fields_are_not_rendered_as_python_none(self):
  for function in (model_label,model_card_label):
   value=function({'model':None,'effort':None})
   self.assertNotIn('None',value)
   self.assertEqual(value.count('확인 불가'),2)
 def test_exact_known_values_remain_visible(self):
  for function in (model_label,model_card_label):
   value=function({'model':'gpt-6.1-sol','effort':'high'})
   self.assertIn('gpt-6.1-sol',value)
   self.assertIn('high',value)
