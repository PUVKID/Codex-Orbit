# Full comparison

[Index](README.md) · [Previous](part-011.md) · [Next](part-013.md)

```diff
+        controller.usage.start()
+    if args.show_event and not controller.replay_event(args.show_event):
+        controller.window.summary.setText('지정한 이력을 찾지 못했습니다. 감시가 기록을 읽은 뒤 이력에서 확인하세요.')
+    if args.smoke_test:
+        from calendar_motion import calendar_motion_status
+        first = None
+        baseline_count = None
+        # 실제 첫 프레임과 프레임 변화를 요구하되 초기화와 프레임 교환의 서로 다른 총기한을 따릅니다.
+        from calendar_gpu_process import INITIALIZE_TIMEOUT_SECONDS, FRAME_TIMEOUT_SECONDS
+        deadline = time.monotonic() + 2 * INITIALIZE_TIMEOUT_SECONDS + 2 * FRAME_TIMEOUT_SECONDS
+        smoke_timer = QTimer()
+        smoke_timer.setInterval(33)
+        def finish():
+            nonlocal first, baseline_count
+            status = calendar_motion_status()
+            stage = motion_smoke_stage(status, baseline_count, time.monotonic() >= deadline)
+            if stage == 'wait':
+                return
+            if stage == 'baseline':
+                first = controller.orbit.grab().toImage()
+                baseline_count = status['render_count']
+                if args.smoke_report:
+                    first.save(str(args.smoke_report.with_suffix('.frame1.png')))
+                return
+            smoke_timer.stop()
+            second = controller.orbit.grab().toImage()
+            changed = first is not None and hashlib.sha256(bytes(first.constBits())).digest() != hashlib.sha256(bytes(second.constBits())).digest()
+            alpha = first.pixelColor(0, 0).alpha() if first is not None else None
+            error = status.get('error') or ('GPU 프레임 준비가 5초 제한을 넘었습니다.' if stage == 'timeout' else '')
+            if args.smoke_report:
+                second.save(str(args.smoke_report.with_suffix('.frame2.png')))
+            report = {'ok': bool(stage == 'compare' and changed and alpha == 0 and second.pixelColor(0, 0).alpha() == 0 and families),
+                      'version': VERSION,
+                      'frame_changed': changed, 'corner_alpha': alpha,
+                      'gpu': status, 'baseline_render_count': baseline_count, 'error': error,
+                      'translucent': controller.orbit.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground),
+                      'always_on_top': bool(controller.orbit.windowFlags() & Qt.WindowType.WindowStaysOnTopHint),
+                      'font_families': families, 'time': stamp(), 'frozen': bool(getattr(sys, 'frozen', False)),
+                      'language': get_language(),
+                      'detail_tabs': [controller.window.tabs.tabText(index) for index in range(controller.window.tabs.count())]}
+            if args.workspace_smoke_test:
+                try:
+                    from ui_workspace_smoke37 import check_workspace
+                    report['workspace37'] = check_workspace(controller, args.smoke_report.parent)
+                except Exception as error:
+                    report['ok'] = False
+                    report['workspace_error'] = str(error)
+            if args.smoke_report:
+                args.smoke_report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
+            if sys.stdout:
+                print(json.dumps(report, ensure_ascii=False))
+            app.exit(0 if report['ok'] else 1)
+        smoke_timer.timeout.connect(finish)
+        smoke_timer.start()
+    return app.exec()
+
+
+if __name__ == '__main__':
+    sys.exit(main())
--- before/src/app_version.py
+++ after/src/app_version.py
@@ -0,0 +1,3 @@
+"""Revision and application version."""
+REVISION = 49
+VERSION = '4.9.0'
--- before/src/appearance35.py
+++ after/src/appearance35.py
@@ -1,400 +1,412 @@
-"""사용자 색상 원값과 읽기용 의미색, 저장과 분리한 미리보기를 제공합니다.
-
-색상 설정 내부의 알 수 없는 키는 거절합니다. 전체 앱 설정의 다른 키와
-원자 저장·실제 화면 복원은 적용 콜백을 제공하는 호출자가 책임집니다.
-"""
-import re
-
-from PySide6.QtCore import Qt, QRectF
-from PySide6.QtGui import QColor, QFont, QPainter, QPainterPath, QPen
-from PySide6.QtWidgets import (
-    QDialog, QFormLayout, QFrame,
-    QHBoxLayout, QLabel, QLineEdit, QPushButton, QScrollArea, QSlider,
-    QVBoxLayout, QWidget, QColorDialog,
-)
-from ui_layout import OrbitComboBox as QComboBox
-
-
-_DEFAULT_VALUES = (
-    ('accent', '#73F936'), ('dark_bg', '#0B0D0C'),
-    ('light_bg', '#F7F8F7'), ('glow', 25),
-)
-DEFAULTS = dict(_DEFAULT_VALUES)
-
-
-def _preset(ko, en, accent, dark, light):
-    return dict(name_ko=ko, name_en=en,
-                values=dict(accent=accent, dark_bg=dark, light_bg=light, glow=25))
-
-
-PRESETS = (
-    _preset('레이저 그린', 'Laser green', '#73F936', '#0B0D0C', '#F7F8F7'),
-    _preset('에메랄드', 'Emerald', '#19E68C', '#0C1010', '#F5F9F7'),
-    _preset('시안', 'Cyan', '#38D9FF', '#0B1014', '#F5F9FC'),
-    _preset('바이올렛', 'Violet', '#BA8AFF', '#100D16', '#F9F6FC'),
-    _preset('앰버', 'Amber', '#FFBF47', '#141008', '#FCF9F3'),
-    _preset('무채색', 'Monochrome', '#A9B5BE', '#0D1012', '#F7F8FA'),
-)
-
-
-def _hex(value):
-    if not isinstance(value, str):
-        raise ValueError('색상은 6자리 HEX 문자열이어야 합니다.')
-    value = value.strip()
-    if not re.fullmatch(r'#?[0-9a-fA-F]{6}', value):
-        raise ValueError('색상은 #RRGGBB 형식의 6자리 HEX여야 합니다.')
-    result = '#' + value.lstrip('#').upper()
-    if not QColor(result).isValid():
-        raise ValueError('사용할 수 없는 색상입니다.')
-    return result
-
-
-def normalize_config(value):
-    """부분 설정을 기본값과 합치며 항상 독립된 정규화 사본을 반환합니다."""
-    if value is None:
-        value = {}
-    if not isinstance(value, dict):
-        raise ValueError('색상 설정은 객체여야 합니다.')
-    if set(value).difference(dict(_DEFAULT_VALUES)):
-        raise ValueError('지원하지 않는 색상 설정 키가 있습니다.')
-    result = dict(_DEFAULT_VALUES)
-    result.update(value)
-    for key in ('accent', 'dark_bg', 'light_bg'):
-        result[key] = _hex(result[key])
-    if type(result['glow']) is not int or not 0 <= result['glow'] <= 100:
-        raise ValueError('조명 강도는 0부터 100까지의 정수여야 합니다.')
-    return result
-
-
-def _rgb(color):
-    value = _hex(color)
-    return tuple(int(value[index:index + 2], 16) for index in (1, 3, 5))
-
-
-def _luminance(color):
-    values = []
-    for component in _rgb(color):
-        value = component / 255
-        values.append(value / 12.92 if value <= .04045 else ((value + .055) / 1.055) ** 2.4)
-    return sum(a * b for a, b in zip(values, (.2126, .7152, .0722)))
-
-
-def contrast_ratio(foreground, background):
-    """sRGB 상대 휘도로 WCAG 명암비를 계산합니다."""
-    light, dark = sorted((_luminance(foreground), _luminance(background)), reverse=True)
-    return (light + .05) / (dark + .05)
-
-
-def _mix(first, second, amount):
-    channels = [round(a * (1 - amount) + b * amount) for a, b in zip(_rgb(first), _rgb(second))]
-    return '#' + ''.join(f'{value:02X}' for value in channels)
-
-
-def _best_text(background):
-    return max(('#000000', '#FFFFFF'), key=lambda value: contrast_ratio(value, background))
-
-
-def _safe_surface(background, proposed, text):
-    # 배경 계층을 만들되 본문 대비를 잃으면 변화량을 줄입니다.
-    for step in range(11):
-        candidate = _mix(background, proposed, .5 ** step)
-        if contrast_ratio(text, candidate) >= 4.5:
-            return candidate
-    return background
-
-
-def _readable(seed, backgrounds, fallback):
-    # 저장 원색은 건드리지 않고 읽기용 색만 공통 본문 방향으로 보정합니다.
-    for step in range(256):
-        candidate = _mix(seed, fallback, step / 255)
-        if all(contrast_ratio(candidate, background) >= 4.5 for background in backgrounds):
-            return candidate
-    return fallback
-
-
-def palette_for(mode, config):
-    """해석된 라이트·다크 모드의 의미색을 반환하며 입력 원값은 유지합니다."""
-    if mode not in ('light', 'dark'):
-        raise ValueError('팔레트 모드는 light 또는 dark여야 합니다.')
-    value = normalize_config(config)
-    background = value['dark_bg' if mode == 'dark' else 'light_bg']
-    text = _best_text(background)
-    surface = _safe_surface(background, _mix(background, text, .045), text)
-    raised = _safe_surface(background, _mix(background, text, .085), text)
-    selected = _safe_surface(background, _mix(background, value['accent'], .18), text)
-    surfaces = (background, surface, raised, selected)
-    accent = _readable(value['accent'], surfaces, text)
-    return dict(
-        bg=background, surface=surface, raised=raised, text=text,
-        muted=_readable(_mix(background, text, .70), surfaces, text),
-        disabled=_readable(_mix(background, text, .58), surfaces, text),
-        border=_mix(background, text, .32), accent=accent,
-        selected=selected, focus=accent, track=raised,
-        accent_raw=value['accent'], accent_text=_best_text(accent),
-        glow=value['glow'],
-        error=_readable('#D93C4B', surfaces, text),
-        warning=_readable('#B66A00', surfaces, text),
-    )
-
-
-class AmbientPreviewCard(QFrame):
-    """자식 위젯 전체를 오프스크린 합성하지 않고 카드 안쪽에 조명을 그립니다."""
-
-    def __init__(self, parent=None):
-        super().__init__(parent)
-        self._ambient_color = QColor('#000000')
-        self._ambient_strength = 0
-
-    def set_ambient(self, color, strength):
-        self._ambient_color = QColor(color)
-        self._ambient_strength = strength
-        self.update()
-
-    def paintEvent(self, event):
-        super().paintEvent(event)
-        if not self._ambient_strength:
-            return
-        painter = QPainter(self)
-        try:
-            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
-            boundary = QRectF(self.rect()).adjusted(1, 1, -1, -1)
-            clip = QPainterPath()
-            clip.addRoundedRect(boundary, 8, 8)
-            painter.setClipPath(clip)
-            # 레이아웃 여백 안의 7개 선만 그려 글자·본문 배경은 유지합니다.
-            for step in range(7):
-                color = QColor(self._ambient_color)
-                color.setAlpha(round(42 * self._ambient_strength / 100 * (1 - step / 7) ** 2))
-                painter.setPen(QPen(color, 1.6))
-                inset = 1.5 + step
-                area = QRectF(self.rect()).adjusted(inset, inset, -inset, -inset)
-                radius = max(1, 9 - inset)
-                painter.drawRoundedRect(area, radius, radius)
-        finally:
-            painter.end()
-
-
-class AppearanceDialog(QDialog):
-    """전역 테마를 변경하지 않고 독립 미리보기와 적용 콜백을 제공합니다."""
-
-    def __init__(self, config, on_apply, parent=None, language='ko'):
-        super().__init__(parent)
-        if not callable(on_apply):
-            raise ValueError('적용 콜백이 필요합니다.')
-        self.language = 'en' if language == 'en' else 'ko'
-        self.original_config = normalize_config(config)
-        self.applied_config = None
-        self.on_apply = on_apply
-        self._loading = False
-        font = self.font()
-        font.setWeight(QFont.Weight.Bold)
-        self.setFont(font)
-        self.setWindowTitle(self.tr_text('색상 꾸미기', 'Customize colors'))
-        self.resize(680, 580)
-        self.setMinimumSize(380, 360)
-        outer = QVBoxLayout(self)
-        outer.setContentsMargins(16, 16, 16, 16)
-        self.scroll = QScrollArea()
-        self.scroll.setWidgetResizable(True)
-        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
-        outer.addWidget(self.scroll, 1)
-        page = QWidget()
-        page.setMinimumWidth(0)
-        self.scroll.setWidget(page)
-        body = QVBoxLayout(page)
-        body.setSpacing(12)
-        description = QLabel(self.tr_text(
-            '원하는 색을 입력하거나 색 조합을 고르세요. 미리보기는 이 창에만 적용됩니다.',
-            'Enter colors or choose a palette. The preview changes only this dialog.'))
-        description.setWordWrap(True)
-        body.addWidget(description)
-        self.preset_combo = QComboBox()
-        for row in PRESETS:
-            self.preset_combo.addItem(row['name_en' if self.language == 'en' else 'name_ko'])
-        self.preset_combo.setAccessibleName(self.tr_text('색 조합', 'Color palette'))
-        body.addWidget(QLabel(self.tr_text('색 조합', 'Color palette')))
-        body.addWidget(self.preset_combo)
-        form = QFormLayout()
-        form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
-        form.setRowWrapPolicy(QFormLayout.RowWrapPolicy.WrapLongRows)
-        self.fields = {}
-        self.field_errors = {}
-        self.color_buttons = {}
-        self._labels = dict(accent=self.tr_text('포인트색', 'Accent'),
-                            dark_bg=self.tr_text('다크 배경', 'Dark background'),
-                            light_bg=self.tr_text('라이트 배경', 'Light background'))
-        for key, title in self._labels.items():
-            field_group = QWidget()
-            column = QVBoxLayout(field_group)
-            column.setContentsMargins(0, 0, 0, 0)
-            row = QHBoxLayout()
-            field = QLineEdit()
-            field.setMaxLength(32)
-            field.setAccessibleName(title + ' HEX')
-            field.setPlaceholderText('#RRGGBB')
-            field.setMinimumWidth(100)
-            row.addWidget(field, 1)
-            button = QPushButton(self.tr_text('색 선택', 'Choose'))
-            button.setAccessibleName(title + ' ' + self.tr_text('선택', 'picker'))
-            button.clicked.connect(lambda checked=False, name=key: self.choose_color(name))
-            row.addWidget(button)
-            column.addLayout(row)
-            error = QLabel()
-            error.setWordWrap(True)
-            column.addWidget(error)
-            self.fields[key], self.field_errors[key], self.color_buttons[key] = field, error, button
-            field.textChanged.connect(self.update_preview)
-            label = QLabel(title)
-            label.setWordWrap(True)
-            label.setBuddy(field)
-            form.addRow(label, field_group)
-        body.addLayout(form)
-        self.glow_slider = QSlider(Qt.Orientation.Horizontal)
-        self.glow_slider.setRange(0, 100)
-        self.glow_slider.setAccessibleName(self.tr_text('조명 강도', 'Ambient light strength'))
-        self.glow_value = QLabel()
-        body.addWidget(self.glow_value)
-        body.addWidget(self.glow_slider)
-        self.glow_slider.valueChanged.connect(self.update_preview)
-        self.preview_mode = QComboBox()
-        self.preview_mode.addItem(self.tr_text('다크 미리보기', 'Dark preview'), 'dark')
-        self.preview_mode.addItem(self.tr_text('라이트 미리보기', 'Light preview'), 'light')
-        self.preview_mode.setAccessibleName(self.tr_text('미리보기 모드', 'Preview mode'))
-        body.addWidget(self.preview_mode)
-        self.preview_mode.currentIndexChanged.connect(self.update_preview)
-        self.preview = QFrame()
-        self.preview.setObjectName('appearancePreview')
-        preview_layout = QVBoxLayout(self.preview)
-        preview_layout.setContentsMargins(18, 18, 18, 18)
-        self.preview_card = AmbientPreviewCard()
-        self.preview_card.setObjectName('appearanceCard')
-        card = QVBoxLayout(self.preview_card)
-        self.preview_title = QLabel(self.tr_text('오늘의 작업', 'Today’s work'))
-        self.preview_title.setObjectName('previewTitle')
-        self.preview_description = QLabel(self.tr_text('선택한 색상으로 읽기 편한 화면을 만듭니다.',
-                                                       'Reading colors adapt while the original accent is kept.'))
-        self.preview_description.setObjectName('previewMuted')
-        self.preview_description.setWordWrap(True)
-        card.addWidget(self.preview_title)
-        card.addWidget(self.preview_description)
-        selected = QPushButton(self.tr_text('선택됨', 'Selected'))
-        selected.setObjectName('previewSelected')
-        selected.setCheckable(True)
-        selected.setChecked(True)
-        card.addWidget(selected)
-        disabled = QPushButton(self.tr_text('사용할 수 없음', 'Unavailable'))
-        disabled.setObjectName('previewDisabled')
-        disabled.setEnabled(False)
-        card.addWidget(disabled)
-        self.preview_error = QLabel(self.tr_text('오류 예시 · 다시 확인해 주세요.',
-                                                'Error example · Please check again.'))
-        self.preview_error.setObjectName('previewError')
-        self.preview_error.setWordWrap(True)
-        card.addWidget(self.preview_error)
-        preview_layout.addWidget(self.preview_card)
-        body.addWidget(self.preview)
-        note = QLabel(self.tr_text(
-            '입력한 원색은 그대로 저장합니다. 읽기용 색은 대비에 맞춰 보정합니다. 날짜 조형의 색은 바꾸지 않습니다.',
-            'Your original colors are saved. Reading colors are adjusted for contrast. Daily sculpture colors stay unchanged.'))
-        note.setWordWrap(True)
-        body.addWidget(note)
-        self.error_label = QLabel()
-        self.error_label.setWordWrap(True)
-        outer.addWidget(self.error_label)
-        self.footer = QWidget()
-        footer = QHBoxLayout(self.footer)
-        footer.setContentsMargins(0, 0, 0, 0)
-        self.reset_button = QPushButton(self.tr_text('기본값 복원', 'Restore defaults'))
-        self.cancel_button = QPushButton(self.tr_text('취소', 'Cancel'))
-        self.apply_button = QPushButton(self.tr_text('적용', 'Apply'))
-        footer.addWidget(self.reset_button)
-        footer.addStretch(1)
-        footer.addWidget(self.cancel_button)
-        footer.addWidget(self.apply_button)
-        outer.addWidget(self.footer)
-        self.reset_button.clicked.connect(lambda: self.load_values(normalize_config(None)))
-        self.cancel_button.clicked.connect(self.reject)
-        self.apply_button.clicked.connect(self.apply_candidate)
-        self.preset_combo.currentIndexChanged.connect(self.select_preset)
-        self.load_values(self.original_config)
-
-    def tr_text(self, ko, en):
-        return en if self.language == 'en' else ko
-
-    def load_values(self, value):
-        value = normalize_config(value)
-        self._loading = True
-        try:
-            for key, field in self.fields.items():
-                field.setText(value[key])
-            self.glow_slider.setValue(value['glow'])
-            matching = next((i for i, row in enumerate(PRESETS) if normalize_config(row['values']) == value), -1)
-            self.preset_combo.blockSignals(True)
-            self.preset_combo.setCurrentIndex(matching)
-            self.preset_combo.blockSignals(False)
-        finally:
-            self._loading = False
-        self.error_label.clear()
-        self.update_preview()
-
-    def select_preset(self, index):
-        if 0 <= index < len(PRESETS):
-            self.load_values(PRESETS[index]['values'])
-
-    def candidate(self):
-        return normalize_config(dict({key: field.text() for key, field in self.fields.items()},
-                                     glow=self.glow_slider.value()))
-
-    def choose_color(self, key):
-        if key not in self.fields:
-            raise ValueError('지원하지 않는 색상 필드입니다.')
-        try:
-            initial = _hex(self.fields[key].text())
-        except ValueError:
-            initial = dict(_DEFAULT_VALUES)[key]
-        chosen = QColorDialog.getColor(QColor(initial), self, self._labels[key],
-                                       QColorDialog.ColorDialogOption.DontUseNativeDialog)
-        if chosen.isValid():
-            self.fields[key].setText(chosen.name().upper())
-
-    def update_preview(self, *_):
-        if self._loading:
-            return
-        valid = True
-        for key, field in self.fields.items():
-            try:
-                _hex(field.text())
-                self.field_errors[key].clear()
-                field.setProperty('appearanceInvalid', False)
-            except ValueError:
-                valid = False
-                self.field_errors[key].setText(self.tr_text('6자리 HEX를 입력해 주세요.', 'Enter a six-digit HEX color.'))
-                field.setProperty('appearanceInvalid', True)
-        self.apply_button.setEnabled(valid)
-        self.glow_value.setText(self.tr_text('조명 강도', 'Ambient light strength') + f' · {self.glow_slider.value()} / 100')
-        if not valid:
-            return
-        colors = palette_for(self.preview_mode.currentData(), self.candidate())
-        self.preview.setStyleSheet(
-            '#appearancePreview {background:' + colors['bg'] + ';border:1px solid ' + colors['border'] + ';border-radius:12px;}'
-            '#appearanceCard {background:' + colors['surface'] + ';border:1px solid ' + colors['focus'] + ';border-radius:9px;}'
-            '#appearancePreview QLabel {background:transparent;color:' + colors['text'] + ';}'
-            '#appearancePreview #previewMuted {color:' + colors['muted'] + ';}'
-            '#appearancePreview #previewError {color:' + colors['error'] + ';}'
-            '#appearancePreview QPushButton {padding:7px;border:1px solid ' + colors['border'] + ';border-radius:6px;}'
-            '#appearancePreview #previewSelected {background:' + colors['selected'] + ';color:' + colors['text'] + ';}'
-            '#appearancePreview #previewDisabled {background:' + colors['raised'] + ';color:' + colors['disabled'] + ';}'
-        )
-        self.preview_card.set_ambient(colors['accent_raw'], colors['glow'])
-
-    def apply_candidate(self):
-        try:
-            candidate = self.candidate()
-            result = self.on_apply(dict(candidate))
-            if result is False:
-                raise ValueError(self.tr_text('설정을 적용하지 못했습니다.', 'Could not apply these settings.'))
-        except Exception as error:
-            self.error_label.setText(self.tr_text('적용 실패: ', 'Apply failed: ') + str(error))
-            return
-        self.applied_config = dict(candidate)
-        self.accept()
+"""사용자 색상 원값과 읽기용 의미색, 저장과 분리한 미리보기를 제공합니다.
+
+색상 설정 내부의 알 수 없는 키는 거절합니다. 전체 앱 설정의 다른 키와
+원자 저장·실제 화면 복원은 적용 콜백을 제공하는 호출자가 책임집니다.
+"""
+import re
+from i18n import normalize_language,translate_for_language
+
+from PySide6.QtCore import Qt, QRectF
+from PySide6.QtGui import QColor, QFont, QFontInfo, QPainter, QPainterPath, QPen
+from PySide6.QtWidgets import (
+    QDialog, QFormLayout, QFrame,
+    QHBoxLayout, QLabel, QLineEdit, QPushButton, QScrollArea, QSlider,
+    QVBoxLayout, QWidget, QColorDialog, QApplication,
+)
+from emoji_widgets47 import EmojiLabel as QLabel
+from ui_layout import OrbitComboBox as QComboBox
+
+
+_DEFAULT_VALUES = (
+    ('accent', '#73F936'), ('dark_bg', '#0B0D0C'),
+    ('light_bg', '#F7F8F7'), ('glow', 25),
+)
+DEFAULTS = dict(_DEFAULT_VALUES)
+
+
+def _preset(ko, en, accent, dark, light):
+    return dict(name_ko=ko, name_en=en,
+                values=dict(accent=accent, dark_bg=dark, light_bg=light, glow=25))
+
+
+PRESETS = (
+    _preset('레이저 그린', 'Laser green', '#73F936', '#0B0D0C', '#F7F8F7'),
+    _preset('에메랄드', 'Emerald', '#19E68C', '#0C1010', '#F5F9F7'),
+    _preset('시안', 'Cyan', '#38D9FF', '#0B1014', '#F5F9FC'),
+    _preset('바이올렛', 'Violet', '#BA8AFF', '#100D16', '#F9F6FC'),
+    _preset('앰버', 'Amber', '#FFBF47', '#141008', '#FCF9F3'),
+    _preset('무채색', 'Monochrome', '#A9B5BE', '#0D1012', '#F7F8FA'),
+)
+
+
+def _hex(value):
+    if not isinstance(value, str):
+        raise ValueError('색상은 6자리 HEX 문자열이어야 합니다.')
+    value = value.strip()
+    if not re.fullmatch(r'#?[0-9a-fA-F]{6}', value):
+        raise ValueError('색상은 #RRGGBB 형식의 6자리 HEX여야 합니다.')
+    result = '#' + value.lstrip('#').upper()
+    if not QColor(result).isValid():
+        raise ValueError('사용할 수 없는 색상입니다.')
+    return result
+
+
+def normalize_config(value):
+    """부분 설정을 기본값과 합치며 항상 독립된 정규화 사본을 반환합니다."""
+    if value is None:
+        value = {}
+    if not isinstance(value, dict):
+        raise ValueError('색상 설정은 객체여야 합니다.')
+    if set(value).difference(dict(_DEFAULT_VALUES)):
+        raise ValueError('지원하지 않는 색상 설정 키가 있습니다.')
+    result = dict(_DEFAULT_VALUES)
+    result.update(value)
+    for key in ('accent', 'dark_bg', 'light_bg'):
+        result[key] = _hex(result[key])
+    if type(result['glow']) is not int or not 0 <= result['glow'] <= 100:
+        raise ValueError('조명 강도는 0부터 100까지의 정수여야 합니다.')
+    return result
+
+
+def _rgb(color):
+    value = _hex(color)
+    return tuple(int(value[index:index + 2], 16) for index in (1, 3, 5))
+
+
+def _luminance(color):
+    values = []
+    for component in _rgb(color):
+        value = component / 255
+        values.append(value / 12.92 if value <= .04045 else ((value + .055) / 1.055) ** 2.4)
+    return sum(a * b for a, b in zip(values, (.2126, .7152, .0722)))
+
+
+def contrast_ratio(foreground, background):
+    """sRGB 상대 휘도로 WCAG 명암비를 계산합니다."""
+    light, dark = sorted((_luminance(foreground), _luminance(background)), reverse=True)
+    return (light + .05) / (dark + .05)
+
+
+def _mix(first, second, amount):
+    channels = [round(a * (1 - amount) + b * amount) for a, b in zip(_rgb(first), _rgb(second))]
+    return '#' + ''.join(f'{value:02X}' for value in channels)
+
+
+def _best_text(background):
+    return max(('#000000', '#FFFFFF'), key=lambda value: contrast_ratio(value, background))
+
+
+def _safe_surface(background, proposed, text):
+    # 배경 계층을 만들되 본문 대비를 잃으면 변화량을 줄입니다.
+    for step in range(11):
+        candidate = _mix(background, proposed, .5 ** step)
+        if contrast_ratio(text, candidate) >= 4.5:
+            return candidate
+    return background
+
+
+def _readable(seed, backgrounds, fallback):
+    # 저장 원색은 건드리지 않고 읽기용 색만 공통 본문 방향으로 보정합니다.
+    for step in range(256):
+        candidate = _mix(seed, fallback, step / 255)
+        if all(contrast_ratio(candidate, background) >= 4.5 for background in backgrounds):
+            return candidate
+    return fallback
+
+
+def palette_for(mode, config):
+    """해석된 라이트·다크 모드의 의미색을 반환하며 입력 원값은 유지합니다."""
+    if mode not in ('light', 'dark'):
+        raise ValueError('팔레트 모드는 light 또는 dark여야 합니다.')
+    value = normalize_config(config)
+    background = value['dark_bg' if mode == 'dark' else 'light_bg']
+    text = _best_text(background)
+    surface = _safe_surface(background, _mix(background, text, .045), text)
+    raised = _safe_surface(background, _mix(background, text, .085), text)
+    selected = _safe_surface(background, _mix(background, value['accent'], .18), text)
+    surfaces = (background, surface, raised, selected)
+    accent = _readable(value['accent'], surfaces, text)
+    return dict(
+        bg=background, surface=surface, raised=raised, text=text,
+        muted=_readable(_mix(background, text, .70), surfaces, text),
+        disabled=_readable(_mix(background, text, .58), surfaces, text),
+        border=_mix(background, text, .32), accent=accent,
+        selected=selected, focus=accent, track=raised,
+        accent_raw=value['accent'], accent_text=_best_text(accent),
+        glow=value['glow'],
+        error=_readable('#D93C4B', surfaces, text),
+        warning=_readable('#B66A00', surfaces, text),
+    )
+
+
+class AmbientPreviewCard(QFrame):
+    """자식 위젯 전체를 오프스크린 합성하지 않고 카드 안쪽에 조명을 그립니다."""
+
+    def __init__(self, parent=None):
+        super().__init__(parent)
+        self._ambient_color = QColor('#000000')
+        self._ambient_strength = 0
+
+    def set_ambient(self, color, strength):
+        self._ambient_color = QColor(color)
+        self._ambient_strength = strength
+        self.update()
+
+    def paintEvent(self, event):
+        super().paintEvent(event)
+        if not self._ambient_strength:
+            return
+        painter = QPainter(self)
+        try:
+            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
+            boundary = QRectF(self.rect()).adjusted(1, 1, -1, -1)
+            clip = QPainterPath()
+            clip.addRoundedRect(boundary, 8, 8)
+            painter.setClipPath(clip)
+            # 레이아웃 여백 안의 7개 선만 그려 글자·본문 배경은 유지합니다.
+            for step in range(7):
+                color = QColor(self._ambient_color)
+                color.setAlpha(round(42 * self._ambient_strength / 100 * (1 - step / 7) ** 2))
+                painter.setPen(QPen(color, 1.6))
+                inset = 1.5 + step
+                area = QRectF(self.rect()).adjusted(inset, inset, -inset, -inset)
+                radius = max(1, 9 - inset)
+                painter.drawRoundedRect(area, radius, radius)
+        finally:
+            painter.end()
+
+
+class AppearanceDialog(QDialog):
+    """전역 테마를 변경하지 않고 독립 미리보기와 적용 콜백을 제공합니다."""
+
+    def __init__(self, config, on_apply, parent=None, language='ko'):
+        super().__init__(parent)
+        if not callable(on_apply):
+            raise ValueError('적용 콜백이 필요합니다.')
+        self.language = normalize_language(language)
+        self.original_config = normalize_config(config)
+        self.applied_config = None
+        self.on_apply = on_apply
+        self._loading = False
+        font = QFont(parent.font() if parent is not None else QApplication.font())
+        font.setWeight(QFont.Weight.Bold)
+        self.setFont(font)
+        self.setObjectName('appearanceDialog48')
+        pixels = QFontInfo(font).pixelSize()
+        self.setStyleSheet('QDialog#appearanceDialog48, QDialog#appearanceDialog48 QWidget {'
+                          + f'font-size:{pixels}px;font-weight:700;' + '}')
+        self.setWindowTitle(self.tr_text('색상 꾸미기', 'Customize colors'))
+        self.resize(680, 580)
+        self.setMinimumSize(380, 360)
+        outer = QVBoxLayout(self)
+        outer.setContentsMargins(16, 16, 16, 16)
+        from window_chrome48 import install_dialog_chrome
+        install_dialog_chrome(self,outer)
+        self.scroll = QScrollArea()
+        self.scroll.setWidgetResizable(True)
+        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
+        outer.addWidget(self.scroll, 1)
+        page = QWidget()
+        page.setMinimumWidth(0)
+        self.scroll.setWidget(page)
+        body = QVBoxLayout(page)
+        body.setSpacing(12)
+        description = QLabel(self.tr_text(
+            '원하는 색을 입력하거나 색 조합을 고르세요. 미리보기는 이 창에만 적용됩니다.',
+            'Enter colors or choose a palette. The preview changes only this dialog.'))
+        description.setWordWrap(True)
+        body.addWidget(description)
+        self.preset_combo = QComboBox()
+        for row in PRESETS:
+            self.preset_combo.addItem(self.tr_text(row['name_ko'],row['name_en']))
+        self.preset_combo.setAccessibleName(self.tr_text('색 조합', 'Color palette'))
+        body.addWidget(QLabel(self.tr_text('색 조합', 'Color palette')))
+        body.addWidget(self.preset_combo)
+        form = QFormLayout()
+        form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
+        form.setRowWrapPolicy(QFormLayout.RowWrapPolicy.WrapLongRows)
+        self.fields = {}
+        self.field_errors = {}
+        self.color_buttons = {}
+        self._labels = dict(accent=self.tr_text('포인트색', 'Accent'),
+                            dark_bg=self.tr_text('다크 배경', 'Dark background'),
+                            light_bg=self.tr_text('라이트 배경', 'Light background'))
+        for key, title in self._labels.items():
+            field_group = QWidget()
+            column = QVBoxLayout(field_group)
+            column.setContentsMargins(0, 0, 0, 0)
+            row = QHBoxLayout()
+            field = QLineEdit()
+            field.setMaxLength(32)
+            field.setAccessibleName(title + ' HEX')
+            field.setPlaceholderText('#RRGGBB')
+            field.setMinimumWidth(100)
+            row.addWidget(field, 1)
+            button = QPushButton(self.tr_text('색 선택', 'Choose'))
+            button.setAccessibleName(title + ' ' + self.tr_text('선택', 'picker'))
+            button.clicked.connect(lambda checked=False, name=key: self.choose_color(name))
+            row.addWidget(button)
+            column.addLayout(row)
+            error = QLabel()
+            error.setWordWrap(True)
+            column.addWidget(error)
+            self.fields[key], self.field_errors[key], self.color_buttons[key] = field, error, button
+            field.textChanged.connect(self.update_preview)
+            label = QLabel(title)
+            label.setWordWrap(True)
+            label.setBuddy(field)
+            form.addRow(label, field_group)
+        body.addLayout(form)
+        self.glow_slider = QSlider(Qt.Orientation.Horizontal)
+        self.glow_slider.setRange(0, 100)
+        self.glow_slider.setAccessibleName(self.tr_text('조명 강도', 'Ambient light strength'))
+        self.glow_value = QLabel()
+        body.addWidget(self.glow_value)
+        body.addWidget(self.glow_slider)
+        self.glow_slider.valueChanged.connect(self.update_preview)
+        self.preview_mode = QComboBox()
+        self.preview_mode.addItem(self.tr_text('다크 미리보기', 'Dark preview'), 'dark')
+        self.preview_mode.addItem(self.tr_text('라이트 미리보기', 'Light preview'), 'light')
+        self.preview_mode.setAccessibleName(self.tr_text('미리보기 모드', 'Preview mode'))
+        body.addWidget(self.preview_mode)
+        self.preview_mode.currentIndexChanged.connect(self.update_preview)
+        self.preview = QFrame()
+        self.preview.setObjectName('appearancePreview')
+        preview_layout = QVBoxLayout(self.preview)
+        preview_layout.setContentsMargins(18, 18, 18, 18)
+        self.preview_card = AmbientPreviewCard()
+        self.preview_card.setObjectName('appearanceCard')
+        card = QVBoxLayout(self.preview_card)
+        self.preview_title = QLabel(self.tr_text('오늘의 작업', 'Today’s work'))
+        self.preview_title.setObjectName('previewTitle')
+        self.preview_description = QLabel(self.tr_text('선택한 색상으로 읽기 편한 화면을 만듭니다.',
+                                                       'Reading colors adapt while the original accent is kept.'))
+        self.preview_description.setObjectName('previewMuted')
+        self.preview_description.setWordWrap(True)
+        card.addWidget(self.preview_title)
+        card.addWidget(self.preview_description)
+        selected = QPushButton(self.tr_text('선택됨', 'Selected'))
+        selected.setObjectName('previewSelected')
+        selected.setCheckable(True)
+        selected.setChecked(True)
+        card.addWidget(selected)
+        disabled = QPushButton(self.tr_text('사용할 수 없음', 'Unavailable'))
+        disabled.setObjectName('previewDisabled')
+        disabled.setEnabled(False)
+        card.addWidget(disabled)
+        self.preview_error = QLabel(self.tr_text('오류 예시 · 다시 확인해 주세요.',
+                                                'Error example · Please check again.'))
+        self.preview_error.setObjectName('previewError')
+        self.preview_error.setWordWrap(True)
+        card.addWidget(self.preview_error)
+        preview_layout.addWidget(self.preview_card)
+        body.addWidget(self.preview)
+        note = QLabel(self.tr_text(
+            '입력한 원색은 그대로 저장합니다. 읽기용 색은 대비에 맞춰 보정합니다. 날짜 조형의 색은 바꾸지 않습니다.',
+            'Your original colors are saved. Reading colors are adjusted for contrast. Daily sculpture colors stay unchanged.'))
+        note.setWordWrap(True)
+        body.addWidget(note)
+        self.error_label = QLabel()
+        self.error_label.setWordWrap(True)
+        outer.addWidget(self.error_label)
+        self.footer = QWidget()
+        footer = QHBoxLayout(self.footer)
+        footer.setContentsMargins(0, 0, 0, 0)
+        self.reset_button = QPushButton(self.tr_text('기본값 복원', 'Restore defaults'))
+        self.cancel_button = QPushButton(self.tr_text('취소', 'Cancel'))
+        self.apply_button = QPushButton(self.tr_text('적용', 'Apply'))
+        footer.addWidget(self.reset_button)
+        footer.addStretch(1)
+        footer.addWidget(self.cancel_button)
+        footer.addWidget(self.apply_button)
+        outer.addWidget(self.footer)
+        self.reset_button.clicked.connect(lambda: self.load_values(normalize_config(None)))
+        self.cancel_button.clicked.connect(self.reject)
+        self.apply_button.clicked.connect(self.apply_candidate)
+        self.preset_combo.currentIndexChanged.connect(self.select_preset)
+        self.load_values(self.original_config)
+
+    def tr_text(self, ko, en):
+        if self.language=='ko':return ko
+        if self.language=='en':return en
+        return translate_for_language(self.language,ko)
+
+    def load_values(self, value):
+        value = normalize_config(value)
+        self._loading = True
+        try:
+            for key, field in self.fields.items():
+                field.setText(value[key])
+            self.glow_slider.setValue(value['glow'])
+            matching = next((i for i, row in enumerate(PRESETS) if normalize_config(row['values']) == value), -1)
+            self.preset_combo.blockSignals(True)
+            self.preset_combo.setCurrentIndex(matching)
+            self.preset_combo.blockSignals(False)
+        finally:
+            self._loading = False
+        self.error_label.clear()
+        self.update_preview()
+
+    def select_preset(self, index):
+        if 0 <= index < len(PRESETS):
+            self.load_values(PRESETS[index]['values'])
+
+    def candidate(self):
+        return normalize_config(dict({key: field.text() for key, field in self.fields.items()},
+                                     glow=self.glow_slider.value()))
+
+    def choose_color(self, key):
+        if key not in self.fields:
+            raise ValueError('지원하지 않는 색상 필드입니다.')
+        try:
+            initial = _hex(self.fields[key].text())
+        except ValueError:
+            initial = dict(_DEFAULT_VALUES)[key]
+        chosen = QColorDialog.getColor(QColor(initial), self, self._labels[key],
+                                       QColorDialog.ColorDialogOption.DontUseNativeDialog)
+        if chosen.isValid():
+            self.fields[key].setText(chosen.name().upper())
+
+    def update_preview(self, *_):
+        if self._loading:
+            return
+        valid = True
+        for key, field in self.fields.items():
+            try:
+                _hex(field.text())
+                self.field_errors[key].clear()
+                field.setProperty('appearanceInvalid', False)
+            except ValueError:
+                valid = False
+                self.field_errors[key].setText(self.tr_text('6자리 HEX를 입력해 주세요.', 'Enter a six-digit HEX color.'))
+                field.setProperty('appearanceInvalid', True)
+        self.apply_button.setEnabled(valid)
+        # Keep the entire current/maximum expression in one LTR run inside RTL labels.
+        ratio = f'\u2066{self.glow_slider.value()} / 100\u2069'
+        self.glow_value.setText(self.tr_text('조명 강도', 'Ambient light strength') + ' · ' + ratio)
+        if not valid:
+            return
+        colors = palette_for(self.preview_mode.currentData(), self.candidate())
+        self.preview.setStyleSheet(
+            '#appearancePreview {background:' + colors['bg'] + ';border:1px solid ' + colors['border'] + ';border-radius:12px;}'
+            '#appearanceCard {background:' + colors['surface'] + ';border:1px solid ' + colors['focus'] + ';border-radius:9px;}'
+            '#appearancePreview QLabel {background:transparent;color:' + colors['text'] + ';}'
+            '#appearancePreview #previewMuted {color:' + colors['muted'] + ';}'
+            '#appearancePreview #previewError {color:' + colors['error'] + ';}'
+            '#appearancePreview QPushButton {padding:7px;border:1px solid ' + colors['border'] + ';border-radius:6px;}'
+            '#appearancePreview #previewSelected {background:' + colors['selected'] + ';color:' + colors['text'] + ';}'
+            '#appearancePreview #previewDisabled {background:' + colors['raised'] + ';color:' + colors['disabled'] + ';}'
+        )
+        self.preview_card.set_ambient(colors['accent_raw'], colors['glow'])
+
+    def apply_candidate(self):
+        try:
+            candidate = self.candidate()
+            result = self.on_apply(dict(candidate))
+            if result is False:
+                raise ValueError(self.tr_text('설정을 적용하지 못했습니다.', 'Could not apply these settings.'))
+        except Exception as error:
+            self.error_label.setText(self.tr_text('적용 실패: ', 'Apply failed: ') + str(error))
+            return
+        self.applied_config = dict(candidate)
+        self.accept()
--- before/src/art_direction46.py
+++ after/src/art_direction46.py
@@ -0,0 +1,37 @@
+"""소재 정체성은 유지하고 개별 시각 설계를 적용합니다."""
+from dataclasses import replace
+from functools import lru_cache
+import importlib
+
+REVISION='46.visual.2'
+MODULES=('spice_husks47','topic_fit_followup47','cereal_meals_followup46','survey_functional_sections46','waterworks_cutaways46','climber_attachment_scene46','fern_reproductive_scene46','mammal_january_actions46','nature_b06_readability46','culture_source46','vegetable_root_readability46','spacecraft_focal_followup46','bread_focal_followup46','seed_readability46','spacecraft_readability46','bread_month_scene46','botanical_b07_readable46','mammal_january_scene46','objects_furniture_scene46','flowers_month_scene46','nature_b05_visual46','objects_b05_visual46','nature_fish_followup46','dessert_structure46','ray_silhouette46','botanical_b06_silhouette46','botanical_b05_ingredient_silhouette46','mathematical_space_visual46','nature_b04_visual46','pastry_scenes46','botanical_b05_finalcontrast46','botanical_b05_scenes46','instrument_scenes46','string_instruments46','leaf_scenes46','paleo_inventory46','botanical_durian_material46','botanical_drink_scenes46','botanical_inventory_shape46','decade_botanical_b04_46','paleo_visual46','pasta_visual46','legacy_visual46','botanical_festive46','botanical_food_identity46','botanical_fruits46','botanical_flowers46','botanical_organs_meals46','botanical_remaining46','botanical_parts46','botanical_color46','botanical_visual46','nature_visual46','objects_visual46')
+
+MODULES=('food_kimbap48','food_detail48')+MODULES
+
+@lru_cache(maxsize=1)
+def modules():
+    result=[]
+    # A reviewed new production batch can own its authored appearance without
+    # editing this dispatcher for every future month. Existing overrides win.
+    from decade_registry46 import batch_manifest
+    names=dict.fromkeys((*MODULES,*(row['module'] for row in batch_manifest())))
+    for name in names:
+        try:result.append(importlib.import_module(name))
+        except ModuleNotFoundError as error:
+            if error.name!=name:raise
+    return tuple(result)
+
+def owner(key):
+    for module in modules():
+        if key in getattr(module,'COLORS',{}):return module
+    return None
+
+def apply_spec(spec):
+    module=owner(spec.key)
+    if module is None:return spec
+    return replace(spec,color=module.COLORS[spec.key],
+        feature=getattr(module,'FEATURES',{}).get(spec.key,spec.feature))
+
+def geometry(spec,color,parts):
+    module=owner(spec.key)
+    return module.geometry(spec,color,parts) if module is not None else parts
--- before/src/botanical_b05_finalcontrast46.py
+++ after/src/botanical_b05_finalcontrast46.py
@@ -0,0 +1,84 @@
+"""Five contrasting scenes after actual eight-view b05 review; existing materials only."""
+import math
+import numpy as np
+import decade_botanical_b05_46 as s
+import botanical_b05_scenes46 as previous
+from decade_botanical_b02_46 import _Builder
+KEYS=['teriyaki_sauce','caramel_sauce','minestrone','harira','chocolate_sauce']
+COLORS={k:s.COLORS[k] for k in KEYS}
+REVISION='b05.finalcontrast.1'
+C=s._rgb
+W=C('EBDAB3');D=C('422D33');G=C('498153');Y=C('DCAC44');R=C('D94B35')
+NOTES={
+ 'teriyaki_sauce':'Tilted narrow-spout bottle pours a single dark glossy arc onto a fanned grilled fillet; no brush, no multiple hanging drips.',
+ 'caramel_sauce':'Wide amber continuous ribbon curls into a spiral beside large jagged sugar-glass shards; no brush or straight finger-like streams.',
+ 'minestrone':'Open rectangular terracotta casserole with hinged upright lid; large red tomato halves, green zucchini wheels, beans, and orange carrots dominate.',
+ 'harira':'Low hand-painted earthenware bowl without handles with chickpeas, green herbs, and lentils, paired with a tall chebakia lattice and split lemon.',
+ 'chocolate_sauce':'Slanted white marble slab carries a wide dark chocolate pool pushed by a broad scraper; large scored melting chocolate bar and ivory jug at one side.'}
+def _finish(b):
+ parts=b.finish(.48);xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;sc=66/max(hi-lo);out=[]
+ for (v,ix),c,m,r in parts:
+  v=v.copy();v[:,:3]=(v[:,:3]-center)*sc;out.append(((v,ix),c,m,r))
+ return out
+def geometry(spec,color,base_parts=None):
+ k=spec.key
+ if k not in COLORS:return previous.geometry(spec,color,base_parts)
+ b=_Builder(color);a,i,c=s._p(k)
+ if k=='teriyaki_sauce':
+  # One broad tapered fillet; its lacquer is a continuous material surface.
+  b.box((0,-20,5),(52,2,33),C('557E8A'))
+  for j in range(5):
+   q=_Builder(C('CA835A'));q.wedge([(-5,-13),(5,-13),(4,12),(-3,16)],5,C('CA835A'),-15);q.wedge([(-5,-13),(5,-13),(4,12),(-3,16)],.8,C('6B3028'),-9.5)
+   for z in (-7,0,7):q.tube([(-4,-8.4,z),(4,-8.4,z+1)],.45,D)
+   s._place(b,q.finish(),(-17+j*8,0,2+j*.5),1,(0,(j-2)*.13,0))
+  q=_Builder(C('446969'));q.profile([(0,-12),(6,-12),(7,3),(3,10),(2,19),(0,19)],color=C('446969'));q.profile([(0,17),(2.5,17),(2.5,21),(0,21)],color=D)
+  s._place(b,q.finish(),(-15,22,-8),1,(0,0,-.9));s._stream(b,(1,33,-8),(14,-7,5),1.25,C('672C25'),7)
+  for j in range(14):b.ball((-15+j*2.3,-7,3+math.sin(j)*5),(.6,.25,.8),W)
+ elif k=='caramel_sauce':
+  b.box((0,-21,0),(52,2,36),C('566C8E'))
+  # Large recognizable brittle triangular planes contrast with fluid folded ribbons.
+  for j,(x,z,h) in enumerate([(-21,-8,26),(-11,-6,20),(0,-9,15)]):
+   pts=[(x-4,-19,z),(x+7,-19,z+2),(x+1,h-19,z-1)]
+   b.mesh(pts+[ (px,py,pz+.9) for px,py,pz in pts ],[0,1,2,5,4,3,0,3,4,0,4,1,1,4,5,1,5,2,2,5,3,2,3,0],C('C58124') if j%2 else C('E2AC35'))
+  # Swept flat band; its width reads as flowing caramel rather than thin strings.
+  pts=[]
+  for j,t in enumerate(np.linspace(0,1,60)):
+   x=17-13*t+7*math.sin(t*math.tau);y=29-45*t;z=6+7*math.sin(t*math.pi)
+   pts.extend([(x-2.6,y,z),(x+2.6,y,z)])
+  ix=[]
+  for j in range(59):q=j*2;ix += [q,q+1,q+2,q+1,q+3,q+2]
+  b.mesh(pts,ix,C('DA972A'))
+  b.tube([(10+8*t*math.cos(t*math.pi*4),-17,7+6*t*math.sin(t*math.pi*4)) for t in np.linspace(0,1,100)],1.3,C('C58124'))
+  b.ball((17,30,6),(8,1,7),C('A87846'));b.tube([(21,30,5),(31,33,1)],1.2,C('A87846'))
+ elif k=='minestrone':
+  terracotta=C('AD593D');y=s._vessel(b,23,12,-16,terracotta,a,square=True)
+  # Rectangular upright lid becomes the dominant silhouette, without pot handles.
+  q=_Builder(terracotta);q.box((0,0,0),(45,3,37),terracotta);q.box((0,3,0),(11,3,5),C('6D3B40'));s._place(b,q.finish(),(0,6,-18),1,(1.1,0,0))
+  for j in range(5):
+   x=-17+j*8;z=(-1)**j*8;s._disc(b,(x,-8,z),5,G,2);s._disc(b,(x,-6.7,z),3.8,C('C9D17B'),.5)
+  for j in range(3):s._disc(b,(-14+j*14,-7,5),5,R,2)
+  for j in range(14):b.box((-19+j%5*9,-7,j//5*8-9),(3.5,4,4),C('E99A39'),angle=j*.4)
+  s._beans(b,(0,-4,0),20,W,18,11,1.7)
+ elif k=='harira':
+  terracotta=C('B36B42');y=s._vessel(b,21,9,-19,terracotta,a)
+  for j in range(18):
+   t=j*math.tau/18;b.ball((20*math.cos(t),-16,20*math.sin(t)),(.8,1.6,.8),C('3E8B8D'))
+  s._beans(b,(0,y+1,0),28,C('E2C27C'),16,15,2)
+  for j in range(13):s._leaf(b,(12*math.cos(j),y+3,10*math.sin(j)),j,1.8,7,G,3)
+  # Chebakia has interwoven fried dough loops, an independent tall side silhouette.
+  for j in range(4):
+   b.tube([(22+5*math.cos(t),-12+5*j+4*math.sin(t),-5+3*math.sin(t*2)) for t in np.linspace(0,math.tau,60)],1.1,C('B47832'),closed=True)
+  q=_Builder(Y);s._disc(q,(0,0,0),8,Y,3);s._disc(q,(0,2,0),6.8,W,.7)
+  for j in range(7):t=j*math.tau/7;q.tube([(0,2.5,0),(6*math.cos(t),2.5,6*math.sin(t))],.35,Y)
+  s._place(b,q.finish(),(-24,-11,7),1,(.85,0,0))
+ elif k=='chocolate_sauce':
+  # Wide rectangular marble slab and scraper: no round handled cooking silhouette.
+  b.box((0,-18,0),(55,4,37),C('CAD1CF'));b.ball((-3,-14,1),(22,.9,13),D)
+  for j in range(4):
+   x=-20+j*8;b.box((x,-10,-7),(7,5,10),C('583238'))
+   b.tube([(x-3,-7,-7),(x+3,-7,-7)],.3,C('9A6250'))
+  q=_Builder(C('9EAAA9'));q.box((0,0,0),(25,1,12),C('9EAAA9'));q.tube([(-10,1,-4),(10,1,-4)],1.5,C('8D5B41'));s._place(b,q.finish(),(5,4,2),1,(.8,0,.3))
+  # Small cream jug tips diagonally, producing a single contrasting cream swirl.
+  q=_Builder(W);q.profile([(0,-7),(6,-7),(7,5),(5,7),(4,5),(4,-4),(0,-4)],color=W);s._place(b,q.finish(),(22,15,-9),1,(0,0,-.65));s._stream(b,(27,21,-9),(7,-12,2),.6,W,-4)
+  b.tube([(4+5*t*math.cos(t*math.tau*2),-12,3+4*t*math.sin(t*math.tau*2)) for t in np.linspace(0,1,70)],.55,W)
+ return _finish(b)
--- before/src/botanical_b05_ingredient_silhouette46.py
+++ after/src/botanical_b05_ingredient_silhouette46.py
@@ -0,0 +1,65 @@
+"""Remove only explicitly authored board parts; rebuild the two leaf-cluster lookalikes.
+No broad flat-mesh heuristic: board provenance is captured at the actual board() call.
+"""
+import math
+import types
+import numpy as np
+import botanical_b05_scenes46 as old
+import decade_botanical_b05_46 as food
+from decade_botanical_b02_46 import _Builder
+BOARD_KEYS='caesar_salad caprese_salad greek_salad nicoise_salad waldorf_salad panzanella coleslaw gado_gado sunomono palmito_salad salpicon_salad wurstsalat lentil_salad laphet_thoke rujak_salad'.split()
+KEYS=BOARD_KEYS+['larb_salad']
+COLORS={k:old.COLORS[k] for k in KEYS}
+REVISION='b05.ingredient_silhouette.1'
+W=food._rgb('EEE1BC');G=food._rgb('4E9559');D=food._rgb('725043');Y=food._rgb('DDBE5C')
+def _parts(spec,color):
+ b=_Builder(color);k=spec.key;palette=food._p(k)
+ removed=[]
+ if k=='caesar_salad':
+  # One long horizontal split romaine heart, open as a boat. No vertical triplet.
+  for side in (-1,1):
+   positions=[]
+   for j,z in enumerate(np.linspace(-26,26,40)):
+    width=11*math.sin((j+.5)/40*math.pi)**.6
+    positions += [(0,-13,z),(side*width,-10+5*abs(z/26),z)]
+   ix=[]
+   for j in range(39):q=j*2;ix += [q,q+1,q+2,q+1,q+3,q+2]
+   b.mesh(positions,ix,G if side<0 else food._rgb('7CA64F'))
+  b.tube([(0,-11,z) for z in np.linspace(-25,25,60)],1.1,W)
+  for j in range(8):
+   z=-21+j*6;b.tube([(0,-10,z),((-1)**j*8,-7,z+4)],.45,W)
+  for j in range(6):
+   x=(-1)**j*3;z=-17+j*7;b.box((x,-7,z),(5,4,5),food._rgb('AF743C'),angle=j*.45)
+   b.box((-x,-3,z+2),(3,.4,8),W,angle=j*.3)
+  b.tube([(-4,-6,-18),(3,-5,-8),(-3,-5,4),(4,-5,18)],.55,Y)
+ elif k=='larb_salad':
+  # Low loose mince and herb mound, no repeated large lettuce leaf silhouettes.
+  a,i,c=palette
+  for j in range(95):
+   t=j*2.4;r=20*math.sqrt((j+.5)/95);x=r*math.cos(t);z=r*.7*math.sin(t);y=-12+(1-r/21)*6
+   b.ball((x,y,z),(1.8,1,2.4),a if j%3 else i)
+  for j in range(5):
+   x=-17+j*8;z=(-1)**j*7;b.ring((x,-4,z),3.8,.45,food._rgb('B96C9D'))
+  for j in range(9):
+   t=j*2.4;x=15*math.cos(t);z=10*math.sin(t)
+   # Small flattened mint leaves are a real ingredient, not a structural background.
+   b.ball((x,-3,z),(3.5,.4,1.7),G);b.tube([(x-3,-2.4,z),(x+3,-2.4,z)],.16,W)
+  b.wedge([(17,-17),(25,-13),(18,-7)],3,food._rgb('9EB951'),-12)
+ else:
+  def tracked_board(builder,*args,**kwargs):
+   start=len(builder.parts);old.board(builder,*args,**kwargs);removed.extend(range(start,len(builder.parts)))
+  namespace=dict(old.salad.__globals__);namespace['board']=tracked_board
+  authored=types.FunctionType(old.salad.__code__,namespace,old.salad.__name__,old.salad.__defaults__,old.salad.__closure__)
+  authored(b,k,*palette)
+  # These indices come only from board(), never from geometric flatness or color.
+  assert len(removed)==1,(k,removed)
+  b.parts=[part for index,part in enumerate(b.parts) if index not in set(removed)]
+ return b,removed
+
+def geometry(spec,color,base_parts=None):
+ if spec.key not in COLORS:return base_parts
+ b,removed=_parts(spec,color);parts=b.finish(.60)
+ xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
+ for (v,ix),c,m,r in parts:
+  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
+ return out
--- before/src/botanical_b05_scenes46.py
+++ after/src/botanical_b05_scenes46.py
@@ -0,0 +1,219 @@
+"""Scene replacements from the four actual 2030 Jan-Apr sheets. Existing keys only."""
+import math
+import numpy as np
+import decade_botanical_b05_46 as s
+from decade_botanical_b02_46 import _Builder
+KEYS='caesar_salad caprese_salad greek_salad nicoise_salad waldorf_salad panzanella fattoush coleslaw gado_gado larb_salad ceviche sunomono palmito_salad salpicon_salad lyonnaise_salad wurstsalat lentil_salad bhel_puri laphet_thoke rujak_salad tom_yum minestrone clam_chowder harira espagnole_sauce marinara_sauce teriyaki_sauce satay_peanut_sauce caramel_sauce chocolate_sauce creme_anglaise_sauce'.split()
+COLORS={k:s.COLORS[k] for k in KEYS}
+REVISION='b05.scene.1'
+NOTES={}
+def C(h):return s._rgb(h)
+W=C('F0DFBC');G=C('438B57');R=C('D74538');D=C('453339');Y=C('E8B841');B=C('A56A3D')
+def leaf(b,p,w,l,ang=0,c=G):s._leaf(b,p,ang,w,l,c,5)
+def disk(b,p,r,c,h=1):s._disc(b,p,r,c,h)
+def board(b,c=B):b.box((0,-18,0),(55,2,37),c)
+def ring(b,p,r,c):b.ring(p,r,.65,c)
+def strands(b,p,count,c,length=20,spread=15):
+ for j in range(count):
+  x=p[0]+spread*math.cos(j*2.4)*math.sqrt((j+.5)/count);z=p[2]+spread*.6*math.sin(j*2.4)
+  b.tube([(x,p[1],z),(x+2,p[1]+3,z+length*.4),(x-2,p[1]+1,z+length)],.45,c)
+def tomato(b,p,r=7):
+ disk(b,p,r,R,1.4)
+ for j in range(5):
+  a=j*math.tau/5;b.ball((p[0]+r*.6*math.cos(a),p[1]+1,p[2]+r*.6*math.sin(a)),(1.2,.25,1.7),Y)
+def beans(b,p,n=24,c=W,rx=16,rz=10,size=2):s._beans(b,p,n,c,rx,rz,size)
+def pot(b,liquid,r=23,y=-15):return s._vessel(b,r,20,y,C('416473'),liquid,True)
+def salad(b,k,a,i,c):
+ if k=='caesar_salad':
+  board(b,C('594C70'))
+  for j in range(3):
+   x=(j-1)*15;leaf(b,(x,-13,-12),8,36,.12*(j-1));b.tube([(x,-12,-10),(x,-8,18)],.8,W)
+   for q in range(3):b.box((x+(-1)**q*3,-7, q*9-6),(5,4,5),B,angle=q*.6)
+   b.box((x,-4,7),(3,.5,19),W,angle=.3)
+ elif k=='caprese_salad':
+  board(b,C('3A6F79'))
+  for j in range(5):
+   p=(-20+j*10,-13,(-1)**j*6);tomato(b,p,7);disk(b,(p[0]+3,-10,p[2]+2),5.5,W,2);leaf(b,(p[0],-8,p[2]),3,10,j*.8)
+ elif k=='greek_salad':
+  board(b,C('73476A'));b.box((2,-5,0),(24,15,21),W,angle=.15)
+  for j in range(15):b.ball((j%5*10-22,-10,j//5*12-11),(4,3,4),R if j%2 else G)
+  for j in range(7):b.ball((12*math.cos(j),5,8*math.sin(j)),(1,.4,1),G)
+  for j in range(5):b.ball((-16+j*8,-5,15),(2,2,3),D)
+ elif k=='nicoise_salad':
+  board(b,C('637F93'));b.ball((-9,-6,0),(13,7,10),C('BB8A77'))
+  for j in range(5):b.tube([(-19+j*4,0,-7),(-14+j*4,2,6)],.5,W)
+  for j in range(2):s._egg(b,(15,-8,j*15-7),1.3)
+  for j in range(6):b.tube([(-20+j*3,-13,-16),(-12+j*3,-8,15)],.9,G)
+ elif k=='waldorf_salad':
+  board(b,C('7E5274'))
+  for x,z in [(-15,0),(0,9),(14,-6)]:
+   b.wedge([(x-6,z-9),(x+7,z-4),(x+4,z+9)],7,R,-12);b.wedge([(x-4,z-7),(x+5,z-3),(x+3,z+7)],6,W,-10)
+  for j in range(5):b.box((-18+j*8,-2,-11),(3,4,20),C('87AB64'),angle=.2)
+  for j in range(4):b.ball((-14+j*9,2,10),(3,2,4),B);b.tube([(-15+j*9,4,8),(-13+j*9,4,12)],.4,D)
+ elif k=='panzanella':
+  board(b,C('5C8797'))
+  for j in range(5):
+   x=-18+j*9;z=(-1)**j*7;b.box((x,-8,z),(10,12,11),B,angle=j*.6);b.box((x,-1,z),(8,1,9),W,angle=j*.6)
+   for q in range(3):b.ball((x+q-2,0,z+q),(1,.6,1),D)
+  for x,z in [(-19,-9),(0,14),(20,-10)]:tomato(b,(x,-10,z),6)
+  ring(b,(2,6,0),8,C('C57D9D'))
+ elif k=='fattoush':
+  for j in range(6):leaf(b,(0,-15,0),7,25,j*math.tau/6)
+  for j in range(3):
+   x=(j-1)*15;q=_Builder(B);q.wedge([(-8,-8),(8,-8),(0,12)],1.3,B);s._place(b,q.finish(),(x,0,0),1,(.4+j*.3,0,.2*(j-1)))
+  for j in range(4):tomato(b,(-15+j*10,-7,12),4)
+ elif k=='coleslaw':
+  board(b,C('644B7D'));strands(b,(0,-9,-14),65,W,25,20);strands(b,(0,-5,-10),22,C('DC7E39'),25,17);strands(b,(0,-3,-10),18,C('9A4D85'),24,16)
+  # Serving tongs lift a distinct tall bundle of cabbage ribbons.
+  for x in (-6,6):b.tube([(x,27,-3),(x,5,3),(x,-1,8)],.9,C('7D9DA5'))
+  for j in range(9):b.tube([(-4+j,24,-3),(-5+j,10,3),(-8+j,-1,9)],.5,W)
+ elif k=='gado_gado':
+  board(b,C('895A4B'))
+  for j in range(3):b.box((-16+j*15,-9,0),(11,13,12),W,angle=.1);b.ball((-16+j*15,-1,0),(7,1,8),B)
+  for j in range(4):leaf(b,(-21+j*14,-13,-13),5,17,.2)
+  s._egg(b,(0,-9,17),1.5);b.tube([(-21,9,0),(-10,5,2),(0,0,3),(20,0,1)],1.5,B)
+ elif k=='larb_salad':
+  for j in range(3):
+   x=(j-1)*19;leaf(b,(x,-13,-10),10,28,0,C('65A85E'));s._dice(b,(x,-5,3),17,a,6,8,(2.7,2,2.7));leaf(b,(x,-1,6),2.5,8,.4)
+  for j in range(3):ring(b,((j-1)*18,1,2),4,C('C97AA8'))
+ elif k=='ceviche':
+  # Broad scallop serving shell rather than another round plate.
+  for j in range(9):
+   ang=(j-4)*.21;b.tube([(0,-16,-15),(20*math.sin(ang),-11,7),(28*math.sin(ang),-6,20)],2,W)
+  for j in range(7):b.box((-15+(j%4)*10,-4,-3+j//4*12),(8,5,7),C('EFE1D4'),angle=j*.45)
+  for j in range(3):ring(b,(-10+j*11,2,3),6,C('B75691'))
+  disk(b,(20,-6,-9),6,G,2);disk(b,(20,-4,-9),5,Y)
+ elif k=='sunomono':
+  board(b,C('4A7891'))
+  for j in range(14):
+   x=-23+j*3.4;z=8*math.sin(j*.4);disk(b,(x,-10+j*.35,z),7,G,1);disk(b,(x,-9.3+j*.35,z),5.7,C('C8DE8A'),.4)
+  for j in range(18):b.ball((-20+j*2.2,-4,7*math.sin(j*.4)),(.5,.3,.7),W)
+ elif k=='palmito_salad':
+  board(b,C('3D7E75'))
+  for j in range(3):
+   x=-16+j*16;b.profile([(0,0),(6,0),(6,14-j*3),(0,14-j*3)],(x,-13,0),W)
+   for rr in (2,4):ring(b,(x,1-j*3,0),rr,C('BEBD83'))
+  for j in range(3):leaf(b,(-17+j*17,-12,12),5,16,.7,C('98AD50'))
+ elif k=='salpicon_salad':
+  board(b,C('3A7985'));strands(b,(0,-12,-10),48,a,25,20)
+  for j in range(8):b.tube([(-22+j*6,-3,0),(-19+j*6,1,10),(-21+j*6,3,17)],.8,R if j%2 else G)
+  b.tube([(-3,26,3),(-2,5,4)],.8,C('B5C3BC'))
+  for j in range(7):b.tube([(-4+j,22,3),(-6+j,10,5),(-13+j,2,10)],.55,a)
+ elif k=='lyonnaise_salad':
+  for j in range(18):leaf(b,(0,-12,0),2,26,j*2.4,C('739745'))
+  b.ball((0,0,1),(12,4,12),W);b.ball((5,2,4),(6,1,6),Y);b.tube([(5,2,4),(10,1,6),(13,-4,9)],1.3,Y)
+  for j in range(7):b.box((19*math.cos(j),-4,16*math.sin(j)),(6,4,4),C('B65D49'),angle=j)
+ elif k=='wurstsalat':
+  board(b,C('496C83'))
+  for j in range(18):b.tube([(-20+j*2.4,-11,-10),(-15+j*2.3,-6,9),(-18+j*2.2,-4,14)],1.25,C('C57685'))
+  for j in range(4):ring(b,(-15+j*10,1,0),7,C('C77EAE'))
+  for j in range(3):b.box((-16+j*16,3,10),(4,3,17),G,angle=.4)
+ elif k=='lentil_salad':
+  # Lentils cascade out of a broad serving scoop, exposing individual flattened seeds.
+  board(b,C('714F72'));beans(b,(0,-12,3),95,a,22,13,1.35)
+  q=_Builder(C('749FA2'));q.ball((0,0,0),(10,1,13),C('749FA2'));q.tube([(0,0,-9),(0,0,-28)],1,C('749FA2'));beans(q,(0,2,0),25,a,7,10,1.5);s._place(b,q.finish(),(0,14,-6),1,(.9,0,.3))
+  for j in range(12):b.ball((5*math.cos(j),10-j*1.5,4+4*math.sin(j)),(1.5,.7,2),a)
+ elif k=='bhel_puri':
+  # Open folded paper cone filled with puffed rice and sev, not a shallow dish.
+  b.profile([(0,-22),(3,-19),(17,8),(16,9),(2,-18),(0,-22)],color=C('BA9470'))
+  for j in range(65):
+   t=j*2.4;r=14*math.sqrt((j+.5)/65);b.ball((r*math.cos(t),9+(1-r/15)*7,r*math.sin(t)),(1,.7,2.8),W)
+  strands(b,(0,15,-4),15,Y,8,9)
+  for j in range(7):b.box((9*math.cos(j),15,8*math.sin(j)),(2.5,2,2.5),R)
+ elif k=='laphet_thoke':
+  board(b,C('9A6845'))
+  # Clearly separated ingredient heaps flank the large folded fermented tea leaves.
+  for j in range(9):leaf(b,(-4,-6,-4),4,16,j*2.4,C('344F39'))
+  beans(b,(-19,-12,8),17,W,5,8,1.6);beans(b,(18,-12,8),17,B,5,8,2);strands(b,(0,-12,-15),16,Y,6,9)
+ elif k=='rujak_salad':
+  board(b,C('6E5175'))
+  for j in range(5):
+   x=(j-2)*10;b.wedge([(x-4,-13),(x+4,-13),(x+3,16)],8,[Y,W,C('ED9B57'),G,C('DBB6A7')][j],-13)
+   b.tube([(x,-3,-6),(x+2,-2,4),(x,-2,11)],1.1,B)
+  b.tube([(-20,22,-4),(15,22,-4)],.5,B)
+  for x in (-20,15):b.wedge([(x-3,-3),(x+3,-3),(x+2,8)],8,Y,15)
+
+def soups(b,k,a,i,c):
+ if k=='tom_yum':
+  y=pot(b,a,21,-19)
+  # One large curled prawn rises out of the broth on a ladle.
+  pts=[(7+12*math.cos(t),10,7+12*math.sin(t)) for t in np.linspace(.1,5.1,32)];b.tube(pts,3.4,C('E47A47'))
+  for j in range(9):
+   t=.3+j*.5;x=7+12*math.cos(t);z=7+12*math.sin(t);b.tube([(x,13,z-2),(x,14,z+2)],.4,W)
+  b.ball((-12,y+3,0),(7,2,6),W);b.tube([(-17,y,-12),(-5,y+12,-4)],1.3,G)
+ elif k=='minestrone':
+  y=pot(b,a,23,-18)
+  # Raised perforated skimmer displays big cut vegetables above a deep pot.
+  b.ball((5,16,0),(14,1,11),C('839B99'));b.tube([(16,16,0),(30,31,0)],1,C('839B99'))
+  for j in range(12):b.box((-5+j%4*6,18,j//4*6-6),(4,5,4),[G,R,Y][j%3],angle=j*.2)
+  beans(b,(2,20,0),8,W,10,7,1.8);beans(b,(0,y+2,0),22,W)
+ elif k=='clam_chowder':
+  # Hollowed crusty bread bowl with torn lid and conspicuous open clams.
+  b.profile([(0,-22),(13,-22),(23,-10),(24,3),(20,7),(18,4),(17,-6),(0,-7)],color=B);disk(b,(0,-4,0),17,i,1)
+  for j in range(3):
+   x=-13+j*13;q=_Builder(C('A4A3AB'));q.ball((0,0,0),(6,1,9),C('A4A3AB'));q.tube([(0,1,-7),(0,1,8)],.3,D);s._place(b,q.finish(),(x,9,0),1,(.85,0,0));b.ball((x,1,4),(3,2,4),W)
+  b.ball((-22,-15,12),(10,3,11),B)
+ elif k=='harira':
+  y=pot(b,a,19,-20);beans(b,(0,y+2,0),24,W,15,14,2)
+  b.ball((0,19,0),(11,1,10),C('96804E'));b.tube([(8,19,0),(24,30,-4)],1,B)
+  for j in range(12):b.ball((7*math.cos(j),20,6*math.sin(j)),(2,1.5,2.4),W)
+  for j in range(15):b.ball((5*math.cos(j),16-j*1.8,4*math.sin(j)),(1.4,1,1.8),W if j%2 else a)
+
+def sauces(b,k,a,i,c):
+ if k=='espagnole_sauce':
+  # Roasted bones and mirepoix in a rectangular reduction pan, straining into jug.
+  b.box((-9,-13,-3),(35,8,26),C('667A87'));b.box((-9,-8,-3),(31,1,23),a)
+  for j in range(3):
+   x=-20+j*11;b.tube([(x,-5,-10),(x+3,2,7)],1.7,W)
+   for z in (-10,7):b.ball((x+(3 if z==7 else 0),-5 if z==-10 else 2,z),(3,2,2.7),W)
+  s._dice(b,(-9,-3,-2),14,R,12,9,(3,3,3));b.profile([(0,-18),(7,-18),(8,-1),(0,-1)],(22,0,8),c);s._stream(b,(5,0,5),(22,-2,8),1,a,2)
+ elif k=='marinara_sauce':
+  # Tilted sauce-filled pan pours a wide ribbon, with large crushed tomatoes.
+  q=_Builder(c);y=s._vessel(q,18,8,-3,c,a,True)
+  for j in range(3):tomato(q,(-10+j*10,y+1,0),6)
+  s._place(b,q.finish(),(-9,13,0),1,(0,0,-.6));b.profile([(0,-22),(12,-22),(16,-8),(0,-8)],(16,0,4),W);s._stream(b,(7,7,4),(16,-8,4),2,a,2);leaf(b,(-15,24,0),5,15,.5)
+ elif k=='teriyaki_sauce':
+  # Brush and glossy lacquer test on three large grilled strips beside reduction tray.
+  board(b,C('4E7781'))
+  for j in range(3):
+   x=-15+j*14;b.box((x,-10,4),(10,8,23),B);b.box((x,-5,4),(10,1,23),a)
+   for z in (-3,4,11):b.tube([(x-5,-3,z),(x+5,-3,z)],.55,D)
+  b.box((0,14,3),(13,5,5),B)
+  for j in range(9):b.tube([(-5+j*1.3,12,3),(-5+j*1.3,2,5)],.45,a)
+  b.tube([(0,16,3),(0,32,3)],1.7,B)
+ elif k=='satay_peanut_sauce':
+  # Thick sauce coating a raised skewered morsel, with broken peanuts large enough to read.
+  y=s._vessel(b,17,12,-17,c,a);b.tube([(-10,0,0),(17,29,0)],.5,B)
+  for j in range(3):
+   x=-3+j*6;b.box((x,7+j*7,0),(9,8,8),B,angle=.1);b.ball((x,12+j*7,0),(5,1,5),a)
+  s._stream(b,(7,13,0),(0,y+1,0),1.2,a,2)
+  for j in range(7):b.ball((-21+j*2,-14,14),(2.5,1.5,4),W);b.tube([(-22+j*2,-12,12),(-20+j*2,-12,16)],.3,B)
+ elif k=='caramel_sauce':
+  # Amber ribbons stretch between elevated spatula and irregular sugar shard.
+  b.box((0,-18,0),(48,2,33),C('507583'))
+  for j in range(5):b.wedge([(-22+j*8,-9),(-12+j*7,-6),(-18+j*8,12)],2,a,-15+j*.8)
+  b.box((0,23,0),(19,3,8),B);b.tube([(0,24,-3),(0,36,-9)],1,B)
+  for j in range(5):s._stream(b,(-7+j*3.5,21,1),(-15+j*7,-10,6),.7,a,3)
+ elif k=='chocolate_sauce':
+  # Melting chopped chocolate over a water bath, a coated spatula raised sideways.
+  y=pot(b,C('668894'),20,-21);b.profile([(0,-8),(16,-8),(20,6),(18,7),(15,-4),(0,-4)],color=C('AB9E94'));disk(b,(0,-2,0),15,a)
+  for j in range(4):b.box((-8+j*5,1,-3),(5,4,7),D,angle=.2*j)
+  b.box((15,19,0),(10,16,4),a);b.tube([(15,26,0),(15,39,0)],1.1,B);s._stream(b,(14,11,2),(4,-1,2),1,a,2)
+ elif k=='creme_anglaise_sauce':
+  # Custard coats the back of a large upright spoon with finger-drawn clearance line.
+  y=s._vessel(b,18,11,-19,c,a);q=_Builder(C('81969C'));q.ball((0,0,0),(8,1.4,12),C('81969C'));q.ball((0,1.4,0),(7,.5,11),a);q.tube([(-5,2,0),(5,2,0)],.9,C('81969C'));q.tube([(0,0,-10),(0,0,-30)],1,C('81969C'));s._place(b,q.finish(),(0,17,0),1,(1.1,0,.3))
+  b.tube([(-23,-15,8),(-20,-2,1),(-16,7,-6)],.8,D);b.tube([(-20,-15,8),(-17,-2,1),(-13,7,-6)],.5,D)
+
+def geometry(spec,color,base_parts=None):
+ k=spec.key
+ if k not in COLORS:return base_parts
+ b=_Builder(color);a,i,c=s._p(k)
+ if k in s._GROUPS['botanical_b05_salads']:salad(b,k,a,i,c)
+ elif k in s._GROUPS['botanical_b05_soups']:soups(b,k,a,i,c)
+ else:sauces(b,k,a,i,c)
+ parts=b.finish(.60 if k in s._GROUPS['botanical_b05_salads'] else .4)
+ xyz=np.concatenate([v[:,:3] for (v,ix),co,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo)
+ out=[]
+ for (v,ix),co,m,r in parts:
+  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),co,m,r))
+ return out
--- before/src/botanical_b06_silhouette46.py
+++ after/src/botanical_b06_silhouette46.py
@@ -0,0 +1,115 @@
+"""Eight b06 silhouette rebuilds after actual 2030 Oct/Nov GPU sheets. Existing keys only."""
+import math
+import numpy as np
+import decade_botanical_b06_46 as s
+from decade_botanical_b02_46 import _Builder
+KEYS=['roast_chicken','chicken_tandoori','lechon','meatloaf','pate_en_croute','meat_terrine','beef_wellington','turducken']
+COLORS={k:s.COLORS[k] for k in KEYS}
+REVISION='b06.silhouette.1'
+C=s.C;W=s.W;D=s.D;G=s.G;Y=s.Y
+NOTES={
+'roast_chicken':'Pear-shaped upright breast, folded triangular wings, two tied drumsticks and projecting white bone ends; no shared bird helper.',
+'chicken_tandoori':'One opened half chicken as a broad thin red irregular plane with exposed ivory backbone, curved ribs, one splayed leg and charred cuts.',
+'lechon':'Long horizontal pig with separate broad head, projecting two-nostril snout, pointed ears, four long legs with split hooves, curled tail and lifted crackling.',
+'meatloaf':'Long irregular loaf broken obliquely at one end, contiguous coarse mince fragments and crimson glaze flowing over the tear; no separate intact slice.',
+'pate_en_croute':'Tall flat-bottom pastry arch with a single exposed vertical minced-pate cross-section and crimped edges; no detached rectangular slice.',
+'meat_terrine':'Uncovered open metal mold, high folded bacon lining and three broad stepped meat layers with gelatin edge; no loaf-plus-slice composition.',
+'beef_wellington':'Low long flat-bottom arched pastry log with crossing lattice, pink oval beef and dark mushroom ring at one carved end; no round detached slice.',

```
