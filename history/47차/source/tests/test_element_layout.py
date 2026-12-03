"""19차 원소 우선 배치와 실제 SUIT 등록을 검사합니다."""
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QFontInfo
import visuals
class ElementLayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.qt=QApplication.instance() or QApplication([])
    def test_atom_and_footer_are_separate(self):
        self.assertTrue(hasattr(visuals,'ATOM_RECT'),'원소와 잔량 영역을 명시하여 겹침을 검사합니다')
        self.assertLess(visuals.ATOM_RECT.bottom(),visuals.USAGE_RECT.top())
        self.assertGreaterEqual(visuals.SYMBOL_PIXELS,24)
    def test_nanum_bold_is_registered_and_distinct_element_palette_is_used(self):
        from typography import app_font
        from elements import ELEMENTS
        self.assertEqual(QFontInfo(app_font()).family(),'NanumGothic')
        self.assertEqual(app_font().weight(),700)
        self.assertEqual(len({element.color for element in ELEMENTS}),31)
        self.assertEqual(len(ELEMENTS),31)

    def test_badge_changes_only_footer_pixels(self):
        from PySide6.QtGui import QImage,QPainter
        from PySide6.QtCore import Qt
        from elements import ELEMENTS
        def render(badge,state):
            image=QImage(148,148,QImage.Format.Format_ARGB32_Premultiplied);image.fill(Qt.GlobalColor.transparent)
            painter=QPainter(image);painter.translate(74,74)
            try:visuals.draw_orbit(painter,4.5,badge,float(badge[:-1])/100 if state=='fresh' else None,state,True,element=ELEMENTS[25])
            finally:painter.end()
            return image
        base=render('100%','fresh')
        for badge,state in [('0.125%','fresh'),('81.25%','fresh'),('?','stale'),('—','unknown')]:
            image=render(badge,state);changes=0
            for y in range(148):
                for x in range(148):
                    if image.pixel(x,y)!=base.pixel(x,y):
                        changes+=1
                        self.assertTrue(visuals.USAGE_RECT.translated(74,74).adjusted(-1,-1,1,1).contains(x,y))
            self.assertGreater(changes,0)
    def test_long_element_names_fit_and_every_state_stays_inside_square(self):
        from PySide6.QtGui import QFontMetricsF,QImage,QPainter
        from PySide6.QtCore import Qt
        from typography import app_font
        from elements import ELEMENTS
        font=app_font(12,600)
        for n in (21,26,31):
            self.assertLess(QFontMetricsF(font).horizontalAdvance(ELEMENTS[n-1].name),60)
            for moment in (0,4.5,9,13.5):
                image=QImage(148,148,QImage.Format.Format_ARGB32_Premultiplied);image.fill(Qt.GlobalColor.transparent)
                painter=QPainter(image);painter.translate(74,74)
                try:visuals.draw_orbit(painter,moment,'100%',1.,'fresh',True,element=ELEMENTS[n-1])
                finally:painter.end()
                for i in range(148):
                    for x,y in ((i,0),(i,147),(0,i),(147,i)):self.assertEqual(image.pixelColor(x,y).alpha(),0)
    def test_font_registration_failure_is_explicit(self):
        from unittest.mock import patch
        import typography
        with patch.object(typography,'_family',None),patch.object(typography.QFontDatabase,'addApplicationFont',return_value=-1):
            with self.assertRaisesRegex(RuntimeError,'등록 실패'):typography.register_fonts()

    def test_dock_glyph_has_light_face_on_dark_surface_at_148(self):
        from PySide6.QtGui import QImage,QPainter
        from PySide6.QtCore import Qt,QRectF
        from elements import ELEMENTS
        class Layers(QPainter):
            def drawImage(self,rect,image,*args):
                self.last=image.copy()
                return super().drawImage(rect,image,*args)
        image=QImage(148,148,QImage.Format.Format_ARGB32_Premultiplied);image.fill(Qt.GlobalColor.transparent)
        painter=Layers(image);painter.translate(74,74)
        try:visuals.draw_orbit(painter,0,'81.25%',.8125,'fresh',True,element=ELEMENTS[25]);layer=painter.last
        finally:painter.end()
        for rect in (QRectF(-64,28,22,20),QRectF(-39,25,50,27),QRectF(17,28,46,20)):
            bright=dark=0
            box=rect.translated(74,74).toRect()
            for y in range(box.top(),box.bottom()+1):
                for x in range(box.left(),box.right()+1):
                    c=layer.pixelColor(x,y)
                    if c.alpha()>220:
                        bright+=min(c.red(),c.green(),c.blue())>180
                        dark+=max(c.red(),c.green(),c.blue())<65
            self.assertGreater(bright,5,'어두운 배경에서 실제 글자 면이 읽혀야 합니다')
            self.assertGreater(dark,5,'밝은 배경에서 어두운 도크면 대비가 있어야 합니다')
