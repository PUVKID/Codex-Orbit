"""실제 잔량 비율과 하단 도크의 분리를 검증합니다."""
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
import visuals
class DockBarTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from PySide6.QtWidgets import QApplication
        cls.qt=QApplication.instance() or QApplication([])
    def test_real_fraction_sets_exact_bar_width_and_text(self):
        self.assertTrue(hasattr(visuals,'usage_bar'),'실제fraction을반영하는bar계약이필요합니다')
        for value,expected in ((0,'잔량 0.0%'),(.03,'잔량 3.0%'),(.25,'잔량 25.0%'),(.5,'잔량 50.0%'),(1,'잔량 100.0%')):
            rect,label=visuals.usage_bar('999%',value,'fresh')
            self.assertAlmostEqual(rect.width(),visuals.USAGE_TRACK_RECT.width()*value)
            self.assertEqual(label,expected)
    def test_missing_or_stale_fraction_has_no_fresh_fill(self):
        self.assertTrue(hasattr(visuals,'usage_bar'))
        for value,state in [(None,'fresh'),(.5,'stale'),(.5,'unknown'),(float('nan'),'fresh'),(True,'fresh')]:
            rect,label=visuals.usage_bar('50%',value,state)
            self.assertEqual(rect.width(),0)
            self.assertIn('지연' if state=='stale' else '미확인',label)
    def test_motion_dock_and_bar_do_not_overlap(self):
        self.assertTrue(hasattr(visuals,'DOCK_RECT'))
        self.assertLess(visuals.ATOM_RECT.bottom(),visuals.DOCK_RECT.top())
        self.assertLess(visuals.DOCK_RECT.bottom(),visuals.USAGE_RECT.top())

    def test_detail_bar_retains_fractional_precision_and_stale_semantics(self):
        from PySide6.QtWidgets import QApplication,QProgressBar
        from app import Details
        from unittest.mock import patch
        from PySide6.QtGui import QImage
        from PySide6.QtCore import Qt
        qt=QApplication.instance() or QApplication([])
        image=QImage(192,192,QImage.Format.Format_ARGB32_Premultiplied);image.fill(Qt.GlobalColor.transparent)
        with patch('visuals._frame_for_element',return_value=image):
            window=Details(None)
            try:
                for remaining in (0,3.2,25,50,97,100,None):
                    window.display_usage({'rows':[{'remaining':remaining,'bucket':'test','period':'제어표본','resets_at':None}],'stale':False})
                    bar=window.usage_rows_layout.itemAt(1).widget()
                    self.assertEqual(bar.maximum(),1000000)
                    self.assertEqual(bar.value(),round(remaining*10000) if remaining is not None else 0)
                    self.assertNotIn('#555555',bar.styleSheet())
                    if remaining is not None:self.assertIn(format(remaining,'.1f')+'%',bar.format())
                window.display_usage({'rows':[{'remaining':97,'bucket':'test','period':'제어표본','resets_at':None}],'stale':True})
                bar=window.usage_rows_layout.itemAt(1).widget()
                self.assertEqual(bar.value(),0);self.assertIn('이전 조회',bar.format())
            finally:
                from PySide6.QtCore import QCoreApplication,QEvent
                window.close();window.deleteLater()
                QCoreApplication.sendPostedEvents(window,QEvent.Type.DeferredDelete)
                qt.processEvents()

    def test_raster_fill_matches_ratio_and_text_never_covers_motion(self):
        from PySide6.QtGui import QImage,QPainter,QColor
        from PySide6.QtCore import Qt
        from unittest.mock import patch
        from elements import ELEMENTS
        source=QImage(192,192,QImage.Format.Format_ARGB32_Premultiplied);source.fill(Qt.GlobalColor.transparent)
        for value,expected in ((0,'잔량 0.0%'),(.03,'잔량 3.0%'),(.25,'잔량 25.0%'),(.5,'잔량 50.0%'),(1,'잔량 100.0%')):
            image=QImage(148,148,QImage.Format.Format_ARGB32_Premultiplied);image.fill(Qt.GlobalColor.transparent)
            painter=QPainter(image);painter.translate(74,74)
            try:
                with patch('visuals._frame_for_element',return_value=source):visuals.draw_orbit(painter,0,'999%',value,'fresh',True,element=ELEMENTS[25])
            finally:painter.end()
            colored=sum(image.pixelColor(x,138).lightness()>QColor('#445364').lightness()+10 for x in range(13,75))
            self.assertLessEqual(abs(colored-62*value),1)
            self.assertTrue(all(image.pixelColor(x,y).alpha()==0 for x in range(148) for y in range(96)), '원소/잔량글자가모션영역에있으면안됩니다')

    def test_small_motion_brand_crops_within_actual_192_frame(self):
        from brand import motion_brand_source
        from PySide6.QtGui import QImage,QColor
        source=QImage(192,192,QImage.Format.Format_ARGB32_Premultiplied);source.fill(QColor('#abcdef'))
        result=motion_brand_source(source,32)
        self.assertEqual((result.width(),result.height()),(172,172))
        self.assertEqual(result.pixelColor(171,171).alpha(),255)
        self.assertEqual(motion_brand_source(source,40),source)
