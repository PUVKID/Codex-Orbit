"""한국 날짜와 원소·기존 프레임 보존의 새 요구를 검사합니다."""
from datetime import datetime, timedelta, timezone
import importlib
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from PySide6.QtCore import Qt
from PySide6.QtGui import QImage,QPainter
from PySide6.QtWidgets import QApplication


class ElementTests(unittest.TestCase):
    def test_complete_number_symbol_name_table(self):
        from elements import ELEMENTS,daily_element,KST
        symbols='H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga'.split()
        self.assertEqual(len(ELEMENTS),31)
        for day,symbol in enumerate(symbols,1):
            item=daily_element(datetime(2026,10,day,tzinfo=KST))
            self.assertEqual((item.number,item.symbol),(day,symbol));self.assertTrue(item.name)
            self.assertRegex(item.color,r'^#[0-9a-fA-F]{6}$');self.assertRegex(item.accent,r'^#[0-9a-fA-F]{6}$')
        self.assertEqual(ELEMENTS[25].name,'철');self.assertEqual(ELEMENTS[26].name,'코발트')

    def test_utc_boundary_is_korean_midnight(self):
        from elements import daily_element
        self.assertEqual(daily_element(datetime(2026,10,26,14,59,59,tzinfo=timezone.utc)).symbol,'Fe')
        self.assertEqual(daily_element(datetime(2026,10,26,15,tzinfo=timezone.utc)).symbol,'Co')

    def test_month_ends_and_leap_year(self):
        from elements import daily_element,KST
        for year,month,day in ((2026,1,31),(2026,4,30),(2026,2,28),(2028,2,29),(2026,12,31)):
            before=datetime(year,month,day,23,59,59,tzinfo=KST)
            self.assertEqual(daily_element(before).number,day)
            self.assertEqual(daily_element(before+timedelta(seconds=1)).number,1)

    def test_default_clock_resume_and_backwards_recomputed(self):
        from elements import daily_element,KST
        moments=[datetime(2026,10,d,tzinfo=KST) for d in (26,27,31,1,26)]
        with patch('elements.datetime') as clock:
            clock.now.side_effect=moments
            self.assertEqual([daily_element().number for _ in moments],[26,27,31,1,26])
            self.assertEqual(clock.now.call_count,5)

    def test_naive_time_rejected(self):
        from elements import daily_element
        with self.assertRaises(ValueError):daily_element(datetime(2026,10,26))


class ElementImageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.qt=QApplication.instance() or QApplication([])

    def test_existing_widget_now_renders_element_color(self):
        from visuals import draw_orbit
        image=QImage(148,148,QImage.Format.Format_ARGB32_Premultiplied);image.fill(Qt.GlobalColor.transparent)
        painter=QPainter(image);painter.translate(74,74)
        try:draw_orbit(painter,0,'81.25%',.8125,'fresh',True)
        finally:painter.end()
        self.assertFalse(image.allGray(),'새 요구: 날짜 원소의 색을 실제 위젯에 표시해야 합니다')
        self.assertEqual(image.pixelColor(0,0).alpha(),0)

    def test_color_preserves_each_alpha_source_and_luminance_order(self):
        from elements import ELEMENTS
        from element_visuals import colorize_atom
        from PySide6.QtGui import QColor
        source=QImage(256,1,QImage.Format.Format_ARGB32)
        for x in range(256):source.setPixelColor(x,0,QColor(x,x,x,x))
        original=source.copy()
        for element in ELEMENTS:
            colored=colorize_atom(source,element)
            self.assertEqual(colored.size(),source.size());self.assertEqual(source,original)
            self.assertEqual([colored.pixelColor(x,0).alpha() for x in range(256)],list(range(256)))
        opaque=QImage(3,1,QImage.Format.Format_ARGB32)
        for x,value in enumerate((20,120,230)):opaque.setPixelColor(x,0,QColor(value,value,value))
        result=colorize_atom(opaque,ELEMENTS[25])
        sums=[sum(result.pixelColor(x,0).getRgb()[:3]) for x in range(3)]
        self.assertLess(sums[0],sums[1]);self.assertLess(sums[1],sums[2]);self.assertFalse(result.allGray())

    def test_labels_separate_atomic_number_from_usage(self):
        from visuals import element_labels
        from elements import ELEMENTS
        labels=element_labels(ELEMENTS[25],'26%','fresh',True,False)
        self.assertEqual(labels,('26','Fe','철','잔량 26%','감시 중'))
        self.assertIn('지연',element_labels(ELEMENTS[26],'?','stale',False,False)[3])

    def test_actual_frame_alpha_is_unchanged_and_cache_stays_bounded(self):
        from atom_frames import get_atom_frames,CACHE_LIMIT
        from elements import ELEMENTS
        from element_visuals import colorize_atom
        frames=get_atom_frames()
        for elapsed in (0,3.7,11.9):
            source=frames.frame(elapsed)
            before=source.convertToFormat(QImage.Format.Format_RGBA8888)
            result=colorize_atom(source,ELEMENTS[25]).convertToFormat(QImage.Format.Format_RGBA8888)
            self.assertEqual(bytes(before.constBits())[3::4],bytes(result.constBits())[3::4])
            self.assertEqual(source,frames.frame(elapsed))
        self.assertLessEqual(len(frames.cache),CACHE_LIMIT)

    def test_draw_rechecks_day_after_sleep_and_backwards_clock(self):
        from datetime import date
        from visuals import draw_orbit
        from calendar_motion import fallback_image
        results=[]
        days=[date(2026,10,31),date(2026,11,1),date(2026,10,31)]
        # 날짜 재조회와 도크 전환을 검사하며 비동기 GPU 모션 자체는 별도 검사합니다.
        with patch('calendar_art.current_date',side_effect=days) as clock, patch(
                'calendar_motion.get_calendar_frame',side_effect=[fallback_image(day) for day in days]):
            for _ in range(3):
                image=QImage(148,148,QImage.Format.Format_ARGB32_Premultiplied)
                image.fill(Qt.GlobalColor.transparent)
                painter=QPainter(image);painter.translate(74,74)
                try:draw_orbit(painter,0,'26%',.26,'fresh',True)
                finally:painter.end()
                results.append(image)
            self.assertEqual(clock.call_count,3)
        self.assertNotEqual(results[0],results[1]);self.assertEqual(results[0],results[2])


if __name__=='__main__':unittest.main()
