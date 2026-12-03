import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from workspace37 import record_display,export_rows

class RecordDisplayTests(unittest.TestCase):
    def event(self):return {'chat_name':'검사용 채팅','time':'2026-12-03T01:02:03+09:00',
        'before':{'model':'gpt-6-astra','effort':'medium'},'after':{'model':'gpt-6.1-sol','effort':'high'}}
    def test_display_is_formatted_without_changing_export(self):
        event=self.event();text=record_display(event)
        self.assertIn('2026/12/03',text);self.assertIn('GPT-6-Astra',text)
        self.assertIn('보통 (Medium)',text);self.assertIn('높음 (High)',text)
        self.assertNotIn('gpt-',text);self.assertNotIn('T01:',text)
        self.assertEqual(export_rows([event])[0]['previous_model'],'gpt-6-astra')
    def test_privacy_remains_masked(self):
        self.assertNotIn('검사용 채팅',record_display(self.event(),True))

if __name__=='__main__':unittest.main()
