"""Account labels are whole percentages; the actual fill remains unrounded."""
import os,sys,unittest
from pathlib import Path
os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from PySide6.QtWidgets import QApplication
from percentage_display import usage_percentage
from usage_limit48 import UsageLimitRow
APP=QApplication.instance() or QApplication([])

class UsageIntegerTests(unittest.TestCase):
    def test_integer_labels_and_real_bar_agree_without_losing_precision(self):
        for value,expected in ((9.,'9%'),(9.49,'9%'),(9.5,'10%'),(0.,'0%'),(100.,'100%')):
            self.assertEqual(usage_percentage(value),expected)
            row=UsageLimitRow('codex','주간',value,'—')
            self.assertIn(expected,row.amount.text())
            self.assertEqual(row.bar.value(),round(value*10000))
            self.assertNotIn('.0%',row.amount.text())
            row.close();row.deleteLater()

if __name__=='__main__':unittest.main()
