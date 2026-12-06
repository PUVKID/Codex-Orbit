"""무채색 입체 궤도와 실제 잔량·앱 대화상자의 회귀 기준입니다."""
import importlib
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from PySide6.QtWidgets import QApplication, QFileDialog
from app import Controller, Settings
from qt_test_support import cleanup_qt_widgets


class VisualTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qt = QApplication.instance() or QApplication([])

    def setUp(self):
        self.addCleanup(cleanup_qt_widgets, self)
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.controller = Controller(Settings(self.folder.name), start_worker=False)
        self.addCleanup(self.controller.close)

    def test_three_dimensional_depth_and_perspective_change_over_time(self):
        visuals = importlib.import_module('visuals')
        first, second = visuals.orbit_segments(0), visuals.orbit_segments(1.2)
        self.assertEqual(len(first), len(second))
        self.assertGreater(len(first), 100)
        self.assertLess(min(segment[0] for segment in first), -20)
        self.assertGreater(max(segment[0] for segment in first), 20)
        self.assertEqual(first, sorted(first, key=lambda segment: segment[0]))
        self.assertNotEqual([round(s[0], 2) for s in first], [round(s[0], 2) for s in second])
        # 원근 투영은 깊이에 따라 같은 길이의 축척도 달라야 합니다.
        self.assertGreater(visuals.project_point((10, 0, 30))[0], visuals.project_point((10, 0, -30))[0])

    def test_tube_extents_stay_inside_circular_envelope_across_rotation(self):
        import math
        from visuals import orbit_segments
        for frame in range(32):
            for _, start, end, *_ in orbit_segments(frame / 2):
                self.assertLess(max(math.hypot(*start), math.hypot(*end)) + 4.2, 67)

    def test_orbit_text_disables_subpixel_color_fringes(self):
        from PySide6.QtGui import QFont, QImage, QPainter
        from visuals import draw_orbit
        image = QImage(148, 148, QImage.Format.Format_ARGB32)
        painter = QPainter(image)
        painter.translate(74, 74)
        draw_orbit(painter, 0, '40%', .4, 'fresh', True)
        strategy = painter.font().styleStrategy()
        painter.end()
        self.assertTrue(strategy & QFont.StyleStrategy.NoSubpixelAntialias)

    def test_daily_color_preserves_square_envelope_and_transparent_margin(self):
        from PySide6.QtCore import QRectF
        from calendar_art import current_date, design_for_date
        from visuals import desktop_widget_layout
        widget = self.controller.orbit
        layout = desktop_widget_layout(widget.width(), widget.height(), design_for_date(current_date()).title, show_weather=True)
        # 위젯은 독립 크기의 사각형이고 내부 조형만 정사각형을 유지합니다.
        self.assertEqual(layout['art'].width(), layout['art'].height())
        self.assertGreater(layout['art'].width(), 0)
        self.assertTrue(QRectF(widget.rect()).contains(layout['art']))
        for moment in (0, 0.7, 2.1):
            widget.render_time = moment
            image = widget.grab().toImage()
            points = []
            chromatic = 0
            for y in range(image.height()):
                for x in range(image.width()):
                    color = image.pixelColor(x, y)
                    if color.alpha() > 5:
                        chromatic += color.red() != color.green() or color.green() != color.blue()
                        points.append((x, y))
            self.assertGreater(chromatic, 100)
            self.assertEqual(image.width(), round(widget.width() * image.devicePixelRatio()))
            self.assertEqual(image.height(), round(widget.height() * image.devicePixelRatio()))
            self.assertGreater(len(points), 2000)
            self.assertTrue(all(0 < x < image.width()-1 and 0 < y < image.height()-1 for x, y in points))
            self.assertEqual(image.pixelColor(0, 0).alpha(), 0)

    def test_fractional_verified_number_is_immediate_and_stale_is_distinct(self):
        value = {'rows': [{'remaining': 81.25, 'bucket': 'codex', 'period': '주간', 'resets_at': None}],
                 'stale': False, 'checked_at': 1, 'status': '조회 완료'}
        self.controller.update_usage(value)
        self.assertEqual(self.controller.orbit.usage_badge, '81.3%')
        self.assertIn('81.25%',self.controller.orbit.usage_tooltip)
        self.assertEqual(self.controller.orbit.usage_fraction, .8125)
        self.controller.update_usage({**value, 'stale': True})
        self.assertEqual(self.controller.orbit.usage_badge, '?')
        self.assertEqual(self.controller.orbit.usage_state, 'stale')
        self.controller.update_usage({'rows': [], 'stale': True})
        self.assertEqual(self.controller.orbit.usage_state, 'unknown')


    def test_soft_theme_palette_and_body_contrast_follow_new_color_contract(self):
        from PySide6.QtGui import QColor,QFontInfo,QPalette
        from theme import apply_theme,colors
        def luminance(code):
            color=QColor(code)
            channels=[color.redF(),color.greenF(),color.blueF()]
            linear=[value/12.92 if value<=.04045 else ((value+.055)/1.055)**2.4 for value in channels]
            return sum(a*b for a,b in zip(linear,(.2126,.7152,.0722)))
        for mode in ('light','dark'):
            with self.subTest(mode=mode):
                apply_theme(mode)
                style=self.qt.styleSheet()
                self.assertIn(colors()['bg'],style)
                self.assertIn(colors()['focus'],style)
                self.assertIn('font-weight:700',style)
                window=self.controller.window
                self.assertEqual(QFontInfo(window.font()).weight(),700)
                self.assertIn('NanumGothic',QFontInfo(window.font()).family())
                foreground=window.palette().color(QPalette.ColorRole.WindowText)
                background=window.palette().color(QPalette.ColorRole.Window)
                high,low=sorted((luminance(foreground),luminance(background)),reverse=True)
                self.assertGreater((high+.05)/(low+.05),10)

    def test_actual_three_public_reasons_select_task_sentence(self):
        from app import short_reason
        # 5차 final-live-demo.json의 실제 공개 이유에서 배정·목적 두 문장을 그대로 보존합니다.
        examples = [
            ('**1/3 — `final_luna_v5`: 미배정 → quick / `gpt-6-luna` / `medium`**으로 배정합니다. ',
             '최종 EXE의 해시를 읽기 전용으로 대조하면서 첫 알림을 확인합니다.'),
            ('**2/3 — `final_astra_v5`: 미배정 → escalate / `gpt-6-astra` / `medium`**으로 배정합니다. ',
             '최종 검토문에 최초 중단 원인의 미확정 범위가 정확히 남아 있는지 읽기 전용으로 대조하면서 두 번째 알림을 확인합니다.'),
            ('**3/3 — `final_sol_v5`: 미배정 → verifier / `gpt-6.1-sol` / `high`**로 배정합니다. ',
             '이미 발급된 독립 영수증의 통과·소스 불변 값을 읽기 전용으로 확인하면서 세 번째 알림을 검증합니다.')]
        for assignment, task in examples:
            event = {'reason': assignment + task}
            self.assertEqual(short_reason(event), task)
            self.assertEqual(event['reason'], assignment + task)



    def test_dialog_translation_preserves_unknown_label_and_accelerators(self):
        from theme import KoreanDialogs
        translator = KoreanDialogs()
        self.assertEqual(translator.translate('QFileDialog', 'File &name:'), '파일 이름:')
        self.assertEqual(translator.translate('QFileDialog', '새로운 미등록 문구'), '새로운 미등록 문구')

    def test_file_dialog_name_column_and_korean_controls_remain_readable(self):
        from PySide6.QtWidgets import QTreeView
        dialog = QFileDialog(self.controller.window)
        dialog.setOption(QFileDialog.Option.DontUseNativeDialog)
        dialog.setDirectory(self.folder.name)
        dialog.show()
        self.qt.processEvents()
        self.qt.processEvents()
        self.assertEqual(dialog.labelText(QFileDialog.DialogLabel.FileName), '파일 이름:')
        trees = [tree for tree in dialog.findChildren(QTreeView) if tree.model() and tree.model().columnCount() >= 4]
        self.assertTrue(trees)
        self.assertGreaterEqual(trees[0].header().sectionSize(0), 250)
        self.assertEqual(trees[0].horizontalScrollBar().maximum(), 0)
        dialog.reject()
