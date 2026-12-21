"""사용자 색상 원값과 읽기용 의미색, 저장과 분리한 미리보기를 제공합니다.

색상 설정 내부의 알 수 없는 키는 거절합니다. 전체 앱 설정의 다른 키와
원자 저장·실제 화면 복원은 적용 콜백을 제공하는 호출자가 책임집니다.
"""
import re
from i18n import normalize_language,translate_for_language

from PySide6.QtCore import QPointF, QRect, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QFont, QFontInfo, QIcon, QPainter, QPainterPath, QPen, QPixmap, QPolygonF
from PySide6.QtWidgets import (
    QBoxLayout, QDialog, QFrame,
    QHBoxLayout, QLabel, QLineEdit, QPushButton, QScrollArea, QSlider,
    QVBoxLayout, QWidget, QColorDialog, QApplication, QStyle, QStyleOptionComboBox,
)
from emoji_widgets47 import EmojiLabel as QLabel
from ui_layout import OrbitComboBox as QComboBox


_DEFAULT_VALUES = (
    ('accent', '#53D7FF'), ('dark_bg', '#0C111D'),
    ('light_bg', '#F4F7FD'), ('glow', 25),
    ('gradient_mid', '#9380FF'), ('gradient_end', '#FF7EBD'),
)
DEFAULTS = dict(_DEFAULT_VALUES)


def _preset(ko, en, accent, middle, end, dark, light):
    return dict(name_ko=ko, name_en=en,
                values=dict(accent=accent, gradient_mid=middle, gradient_end=end,
                            dark_bg=dark, light_bg=light, glow=25))


PRESETS = (
    _preset('레이저 그린', 'Laser green', '#73F936', '#11D7A0', '#72D8FF', '#0B0D0C', '#F7F8F7'),
    _preset('에메랄드', 'Emerald', '#19E68C', '#1CA999', '#C6DD75', '#0C1010', '#F5F9F7'),
    _preset('시안', 'Cyan', '#38D9FF', '#5695F4', '#A2E5F0', '#0B1014', '#F5F9FC'),
    _preset('바이올렛', 'Violet', '#BA8AFF', '#7971F4', '#ED99DA', '#100D16', '#F9F6FC'),
    _preset('앰버', 'Amber', '#FFBF47', '#E9874D', '#FBE1A1', '#141008', '#FCF9F3'),
    _preset('무채색', 'Monochrome', '#A9B5BE', '#6D8090', '#E2E8EC', '#0D1012', '#F7F8FA'),
    _preset('석양', 'Sunset', '#FF7E73', '#DD619A', '#FFC879', '#1D111A', '#FFF6F2'),
    _preset('심해', 'Deep sea', '#27C5BC', '#368BCB', '#8584FF', '#0B1424', '#F3F8FC'),
    _preset('살구', 'Apricot', '#FDA988', '#D38AC1', '#FFD2A1', '#241921', '#FFF7F0'),
    _preset('오로라', 'Aurora', '#72E6BE', '#83A6FF', '#E38BF1', '#111329', '#F7F5FE'),
)


PALETTE_KEYS = ('석양', '심해', '살구', '오로라', '색 조합 이름', '색 조합 저장')
PALETTE_LABELS = {
    'en': ('Sunset', 'Deep sea', 'Apricot', 'Aurora', 'Palette name', 'Save palette'),
    'ja': ('夕焼け', '深海', 'アプリコット', 'オーロラ', '配色名', '配色を保存'),
    'zh-Hans': ('晚霞', '深海', '杏色', '极光', '配色名称', '保存配色'),
    'zh-Hant': ('晚霞', '深海', '杏色', '極光', '配色名稱', '儲存配色'),
    'es': ('Atardecer', 'Mar profundo', 'Albaricoque', 'Aurora', 'Nombre de la paleta', 'Guardar paleta'),
    'fr': ('Crépuscule', 'Grands fonds', 'Abricot', 'Aurore', 'Nom de la palette', 'Enregistrer la palette'),
    'de': ('Abendrot', 'Tiefsee', 'Aprikose', 'Polarlicht', 'Palettenname', 'Palette speichern'),
    'pt-BR': ('Pôr do sol', 'Mar profundo', 'Damasco', 'Aurora', 'Nome da paleta', 'Salvar paleta'),
    'it': ('Tramonto', 'Mare profondo', 'Albicocca', 'Aurora', 'Nome della palette', 'Salva palette'),
    'ru': ('Закат', 'Морская глубина', 'Абрикос', 'Сияние', 'Название палитры', 'Сохранить палитру'),
    'uk': ('Захід сонця', 'Морська глибина', 'Абрикос', 'Сяйво', 'Назва палітри', 'Зберегти палітру'),
    'tr': ('Gün batımı', 'Derin deniz', 'Kayısı', 'Kutup ışıkları', 'Palet adı', 'Paleti kaydet'),
    'pl': ('Zachód słońca', 'Głębia morska', 'Morela', 'Zorza', 'Nazwa palety', 'Zapisz paletę'),
    'nl': ('Zonsondergang', 'Diepzee', 'Abrikoos', 'Poollicht', 'Paletnaam', 'Palet opslaan'),
    'id': ('Senja', 'Laut dalam', 'Aprikot', 'Aurora', 'Nama palet', 'Simpan palet'),
    'vi': ('Hoàng hôn', 'Biển sâu', 'Quả mơ', 'Cực quang', 'Tên bảng màu', 'Lưu bảng màu'),
    'th': ('ตะวันลับฟ้า', 'ทะเลลึก', 'แอปริคอต', 'แสงเหนือ', 'ชื่อชุดสี', 'บันทึกชุดสี'),
    'ar': ('الغروب', 'أعماق البحر', 'المشمش', 'الشفق القطبي', 'اسم لوحة الألوان', 'حفظ لوحة الألوان'),
    'hi': ('सूर्यास्त', 'गहरा समुद्र', 'खुबानी', 'ध्रुवीय ज्योति', 'रंग संयोजन का नाम', 'रंग संयोजन सहेजें'),
}



def _hex(value):
    if not isinstance(value, str):
        raise ValueError('색상은 6자리 HEX 문자열이어야 합니다.')
    value = value.strip()
    if not re.fullmatch(r'#?[0-9a-fA-F]{6}', value):
        raise ValueError('색상은 #RRGGBB 형식의 6자리 HEX여야 합니다.')
    result = '#' + value.lstrip('#').upper()
    if not QColor(result).isValid():
        raise ValueError('사용할 수 없는 색상입니다.')
    return result


def normalize_config(value):
    """부분 설정을 기본값과 합치며 항상 독립된 정규화 사본을 반환합니다."""
    if value is None:
        value = {}
    if not isinstance(value, dict):
        raise ValueError('색상 설정은 객체여야 합니다.')
    if set(value).difference(dict(_DEFAULT_VALUES)):
        raise ValueError('지원하지 않는 색상 설정 키가 있습니다.')
    result = dict(_DEFAULT_VALUES)
    result.update(value)
    for key in ('accent', 'dark_bg', 'light_bg', 'gradient_mid', 'gradient_end'):
        result[key] = _hex(result[key])
    if type(result['glow']) is not int or not 0 <= result['glow'] <= 100:
        raise ValueError('조명 강도는 0부터 100까지의 정수여야 합니다.')
    return result


def normalize_palette_library(value):
    if not isinstance(value, (list, tuple)):
        return []
    normalized = {}
    for item in value:
        if not isinstance(item, dict) or not isinstance(item.get('name'), str) or not isinstance(item.get('values'), dict):
            continue
        name = ' '.join(item['name'].split())
        if name:
            try:
                normalized[name.casefold()] = dict(name=name, values=normalize_config(item['values']))
            except ValueError:
                continue
    return list(normalized.values())



def _rgb(color):
    value = _hex(color)
    return tuple(int(value[index:index + 2], 16) for index in (1, 3, 5))


def _luminance(color):
    values = []
    for component in _rgb(color):
        value = component / 255
        values.append(value / 12.92 if value <= .04045 else ((value + .055) / 1.055) ** 2.4)
    return sum(a * b for a, b in zip(values, (.2126, .7152, .0722)))


def contrast_ratio(foreground, background):
    """sRGB 상대 휘도로 WCAG 명암비를 계산합니다."""
    light, dark = sorted((_luminance(foreground), _luminance(background)), reverse=True)
    return (light + .05) / (dark + .05)


def _mix(first, second, amount):
    channels = [round(a * (1 - amount) + b * amount) for a, b in zip(_rgb(first), _rgb(second))]
    return '#' + ''.join(f'{value:02X}' for value in channels)


def _best_text(background):
    return max(('#000000', '#FFFFFF'), key=lambda value: contrast_ratio(value, background))


def _safe_surface(background, proposed, text):
    # 배경 계층을 만들되 본문 대비를 잃으면 변화량을 줄입니다.
    for step in range(11):
        candidate = _mix(background, proposed, .5 ** step)
        if contrast_ratio(text, candidate) >= 4.5:
            return candidate
    return background


def _readable(seed, backgrounds, fallback):
    # 저장 원색은 건드리지 않고 읽기용 색만 공통 본문 방향으로 보정합니다.
    for step in range(256):
        candidate = _mix(seed, fallback, step / 255)
        if all(contrast_ratio(candidate, background) >= 4.5 for background in backgrounds):
            return candidate
    return fallback


def palette_for(mode, config):
    """해석된 라이트·다크 모드의 의미색을 반환하며 입력 원값은 유지합니다."""
    if mode not in ('light', 'dark'):
        raise ValueError('팔레트 모드는 light 또는 dark여야 합니다.')
    value = normalize_config(config)
    background = value['dark_bg' if mode == 'dark' else 'light_bg']
    text = _best_text(background)
    surface = _safe_surface(background, _mix(background, text, .045), text)
    raised = _safe_surface(background, _mix(background, text, .085), text)
    selected = _safe_surface(background, _mix(background, value['accent'], .18), text)
    surfaces = (background, surface, raised, selected)
    accent = _readable(value['accent'], surfaces, text)
    return dict(
        bg=background, surface=surface, raised=raised, text=text,
        muted=_readable(_mix(background, text, .70), surfaces, text),
        disabled=_readable(_mix(background, text, .58), surfaces, text),
        border=_mix(background, text, .32), accent=accent,
        selected=selected, focus=accent, track=raised,
        accent_raw=value['accent'], accent_text=_best_text(accent),
        gradient_mid=value['gradient_mid'], gradient_end=value['gradient_end'],
        glow=value['glow'],
        error=_readable('#D93C4B', surfaces, text),
        warning=_readable('#B66A00', surfaces, text),
    )


class AmbientPreviewCard(QFrame):
    """자식 위젯 전체를 오프스크린 합성하지 않고 카드 안쪽에 조명을 그립니다."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._ambient_color = QColor('#000000')
        self._ambient_strength = 0

    def set_ambient(self, color, strength):
        self._ambient_color = QColor(color)
        self._ambient_strength = strength
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        if not self._ambient_strength:
            return
        painter = QPainter(self)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            boundary = QRectF(self.rect()).adjusted(1, 1, -1, -1)
            clip = QPainterPath()
            clip.addRoundedRect(boundary, 8, 8)
            painter.setClipPath(clip)
            # 레이아웃 여백 안의 7개 선만 그려 글자·본문 배경은 유지합니다.
            for step in range(7):
                color = QColor(self._ambient_color)
                color.setAlpha(round(42 * self._ambient_strength / 100 * (1 - step / 7) ** 2))
                painter.setPen(QPen(color, 1.6))
                inset = 1.5 + step
                area = QRectF(self.rect()).adjusted(inset, inset, -inset, -inset)
                radius = max(1, 9 - inset)
                painter.drawRoundedRect(area, radius, radius)
        finally:
            painter.end()



class AppearanceComboBox(QComboBox):
    def paintEvent(self, event):
        # Render the icon and name in the same visual rectangle. Qt's default
        # combo label clips the beginning of icon-bearing names in RTL layouts.
        option = QStyleOptionComboBox()
        self.initStyleOption(option)
        style = self.style()
        control = QStyle.ComplexControl.CC_ComboBox
        field = style.subControlRect(control, option, QStyle.SubControl.SC_ComboBoxEditField, self)
        arrow = style.subControlRect(control, option, QStyle.SubControl.SC_ComboBoxArrow, self)
        rtl = option.direction == Qt.LayoutDirection.RightToLeft
        painter = QPainter(self)
        try:
            style.drawComplexControl(control, option, painter, self)
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            if not option.currentIcon.isNull():
                size = self.iconSize()
                icon = QRect(field.x(), field.center().y() - size.height() // 2, size.width(), size.height())
                if rtl:
                    icon.moveRight(field.right())
                    field.adjust(0, 0, -size.width() - 7, 0)
                else:
                    field.adjust(size.width() + 7, 0, 0, 0)
                mode = QIcon.Mode.Normal if self.isEnabled() else QIcon.Mode.Disabled
                option.currentIcon.paint(painter, icon, Qt.AlignmentFlag.AlignCenter, mode)
            label = option.currentText or self.placeholderText()
            if field.width() > 0:
                text = option.fontMetrics.elidedText(label, Qt.TextElideMode.ElideLeft if rtl else Qt.TextElideMode.ElideRight,
                                                     field.width())
                alignment = Qt.AlignmentFlag.AlignRight if rtl else Qt.AlignmentFlag.AlignLeft
                painter.setPen(option.palette.buttonText().color())
                painter.drawText(field, alignment | Qt.AlignmentFlag.AlignAbsolute | Qt.AlignmentFlag.AlignVCenter, text)
            if QApplication.instance().property('orbit_monochrome'):
                painter.setPen(QPen(option.palette.buttonText().color(), 1.7,
                                    Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
                x, y = arrow.center().x(), arrow.center().y()
                painter.drawPolyline(QPolygonF([QPointF(x - 4, y - 2), QPointF(x, y + 2), QPointF(x + 4, y - 2)]))
        finally:
            painter.end()


class AppearanceDialog(QDialog):
    """전역 테마를 변경하지 않고 독립 미리보기와 적용 콜백을 제공합니다."""

    def __init__(self, config, on_apply, parent=None, language='ko', *, palette_library=None, on_save_palettes=None):
        super().__init__(parent)
        if not callable(on_apply):
            raise ValueError('적용 콜백이 필요합니다.')
        self.language = normalize_language(language)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft if self.language == 'ar' else Qt.LayoutDirection.LeftToRight)
        self.original_config = normalize_config(config)
        self.applied_config = None
        self.on_apply = on_apply
        self.on_save_palettes = on_save_palettes
        self.palette_library = normalize_palette_library(palette_library)
        self._swatch_values = {}
        self._loading = False
        font = QFont(parent.font() if parent is not None else QApplication.font())
        font.setWeight(QFont.Weight.Bold)
        self.setFont(font)
        self.setObjectName('appearanceDialog48')
        parent_scale = parent.property('orbit_text_scale31') if parent is not None else None
        pixels = round(13 * parent_scale) if parent_scale else max(13, QFontInfo(font).pixelSize())
        base_pixels = 13 if parent_scale else pixels
        style = f'''
            QDialog#appearanceDialog48, QDialog#appearanceDialog48 QWidget {{
                font-size:{pixels}px; font-weight:700;
            }}
            QFrame#appearanceEdit50, QFrame#appearanceSample50 {{
                background:palette(base);border:1px solid palette(mid);border-radius:14px;
            }}
            QLineEdit[appearanceInvalid="true"] {{border:2px solid #A62F49;}}
            QLineEdit, QComboBox {{min-height:28px;padding:7px 10px;}}
            QPushButton#appearanceSwatch50 {{min-width:42px;max-width:42px;min-height:42px;max-height:42px;padding:0;}}
            QPushButton#appearanceApply50:enabled {{background:palette(highlight);color:palette(highlighted-text);}}
        '''
        self.setProperty('baseFont31', base_pixels)
        self.setProperty('orbit_style_source', style.replace(f'font-size:{pixels}px', f'font-size:{base_pixels}px'))
        self.setStyleSheet(style)
        self.setWindowTitle(self.tr_text('색상 꾸미기', 'Customize colors'))
        self.resize(840, 690)
        self.setMinimumSize(380, 360)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(16, 16, 16, 16)
        outer.setSpacing(12)
        from window_chrome48 import install_dialog_chrome
        install_dialog_chrome(self, outer)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        outer.addWidget(self.scroll, 1)
        page = QWidget()
        self.scroll.setWidget(page)
        self.columns = QBoxLayout(QBoxLayout.Direction.LeftToRight, page)
        self.columns.setContentsMargins(0, 0, 3, 3)
        self.columns.setSpacing(12)

        preview_panel = QFrame()
        preview_panel.setObjectName('appearanceSample50')
        sample = QVBoxLayout(preview_panel)
        sample.setContentsMargins(16, 16, 16, 16)
        sample.setSpacing(12)
        self.preview_mode = AppearanceComboBox()
        self.preview_mode.addItem(self.tr_text('다크', 'Dark'), 'dark')
        self.preview_mode.addItem(self.tr_text('라이트', 'Light'), 'light')
        from theme import colors, effective_theme
        error_style = 'color:' + colors()['error'] + ';'
        self.preview_mode.setCurrentIndex(max(0, self.preview_mode.findData(effective_theme())))
        preview_label = QLabel(self.tr_text('미리보기 모드', 'Preview mode'))
        preview_label.setWordWrap(True)
        preview_label.setBuddy(self.preview_mode)
        self.preview_mode.setAccessibleName(preview_label.text())
        sample.addWidget(preview_label)
        sample.addWidget(self.preview_mode)

        self.preview = QFrame()
        self.preview.setObjectName('appearancePreview')
        preview_layout = QVBoxLayout(self.preview)
        preview_layout.setContentsMargins(13, 13, 13, 13)
        preview_layout.setSpacing(9)
        self.preview_card = AmbientPreviewCard()
        self.preview_card.setObjectName('appearanceCard')
        card = QVBoxLayout(self.preview_card)
        card.setContentsMargins(14, 14, 14, 14)
        card.setSpacing(9)
        self.preview_title = QLabel(self.tr_text('오늘의 작업', 'Today’s work'))
        self.preview_title.setObjectName('previewTitle')
        self.preview_title.setWordWrap(True)
        card.addWidget(self.preview_title)
        self.preview_description = QLabel(self.tr_text('선택한 색상으로 읽기 편한 화면을 만듭니다.',
                                                       'Reading colors adapt while the original accent is kept.'))
        self.preview_description.setObjectName('previewMuted')
        self.preview_description.setWordWrap(True)
        card.addWidget(self.preview_description)
        for name, ko, en in (
            ('previewSelected', '선택됨', 'Selected'),
            ('previewDisabled', '사용할 수 없음', 'Unavailable'),
        ):
            state = QLabel(self.tr_text(ko, en))
            state.setWordWrap(True)
            state.setObjectName(name)
            card.addWidget(state)
        self.preview_error = QLabel(self.tr_text('오류 예시 · 다시 확인해 주세요.',
                                                'Error example · Please check again.'))
        self.preview_error.setObjectName('previewError')
        self.preview_error.setWordWrap(True)
        card.addWidget(self.preview_error)
        from gradient491 import GradientPreview
        self.gradient_preview = GradientPreview()
        preview_layout.addWidget(self.gradient_preview)
        preview_layout.addWidget(self.preview_card)
        sample.addWidget(self.preview)
        note = QLabel(self.tr_text(
            '입력한 원색은 그대로 저장합니다. 읽기용 색은 대비에 맞춰 보정합니다. 날짜 조형의 색은 바꾸지 않습니다.',
            'Your original colors are saved. Reading colors are adjusted for contrast. Daily sculpture colors stay unchanged.'))
        note.setWordWrap(True)
        sample.addWidget(note)
        self.columns.addWidget(preview_panel, 1, Qt.AlignmentFlag.AlignTop)

        editor = QFrame()
        editor.setObjectName('appearanceEdit50')
        entries = QVBoxLayout(editor)
        entries.setContentsMargins(16, 16, 16, 16)
        entries.setSpacing(12)
        palette = self.tr_text('색 조합', 'Color palette')
        self.preset_combo = AppearanceComboBox()
        self.preset_combo.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        self.preset_combo.setMinimumContentsLength(5)
        self.preset_combo.setIconSize(QSize(36, 16))
        self.update_palette_options()
        palette_label = QLabel(palette)
        palette_label.setBuddy(self.preset_combo)
        palette_label.setWordWrap(True)
        self.preset_combo.setAccessibleName(palette)
        entries.addWidget(palette_label)
        entries.addWidget(self.preset_combo)
        self.palette_name = QLineEdit()
        name_caption = self.tr_text('색 조합 이름', 'Palette name')
        self.palette_name.setPlaceholderText(name_caption)
        self.palette_name.setAccessibleName(name_caption)
        self.save_palette_button = QPushButton(self.tr_text('색 조합 저장', 'Save palette'))
        self.save_palette_button.setMinimumHeight(44)
        self.save_palette_button.setAutoDefault(False)
        self.palette_name.textChanged.connect(self.update_save_enabled)
        self.save_palette_button.clicked.connect(self.save_palette)
        if callable(self.on_save_palettes):
            entries.addWidget(self.palette_name)
            entries.addWidget(self.save_palette_button)
        else:
            self.palette_name.hide()
            self.save_palette_button.hide()

        self.fields = {}
        self.field_errors = {}
        self.color_buttons = {}
        self._labels = dict(accent=self.tr_text('그라데이션 시작', 'Gradient start'),
                            gradient_mid=self.tr_text('그라데이션 중간', 'Gradient middle'),
                            gradient_end=self.tr_text('그라데이션 끝', 'Gradient end'),
                            dark_bg=self.tr_text('다크 배경', 'Dark background'),
                            light_bg=self.tr_text('라이트 배경', 'Light background'))
        for key, title in self._labels.items():
            line = QVBoxLayout()
            line.setSpacing(4)
            label = QLabel(title)
            label.setWordWrap(True)
            line.addWidget(label)
            row = QHBoxLayout()
            row.setSpacing(8)
            field = QLineEdit()
            field.setMaxLength(32)
            field.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
            field.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignAbsolute)
            field.setAccessibleName(title + ' HEX')
            field.setPlaceholderText('#RRGGBB')
            field.setMinimumWidth(90)
            row.addWidget(field, 1)
            button = QPushButton()
            button.setObjectName('appearanceSwatch50')
            button.setFixedSize(44, 44)
            button.setIconSize(QSize(24, 24))
            name = title + ' · ' + self.tr_text('색 선택', 'Choose')
            button.setAccessibleName(name)
            button.setToolTip(name)
            button.clicked.connect(lambda checked=False, name=key: self.choose_color(name))
            row.addWidget(button)
            line.addLayout(row)
            error = QLabel()
            error.setStyleSheet(error_style)
            error.setWordWrap(True)
            error.hide()
            line.addWidget(error)
            self.fields[key], self.field_errors[key], self.color_buttons[key] = field, error, button
            field.textChanged.connect(self.update_preview)
            label.setBuddy(field)
            entries.addLayout(line)

        self.glow_slider = QSlider(Qt.Orientation.Horizontal)
        self.glow_slider.setMinimumHeight(44)
        self.glow_slider.setRange(0, 100)
        self.glow_slider.setAccessibleName(self.tr_text('조명 강도', 'Ambient light strength'))
        self.glow_value = QLabel()
        self.glow_value.setWordWrap(True)
        self.glow_value.setBuddy(self.glow_slider)
        entries.addWidget(self.glow_value)
        entries.addWidget(self.glow_slider)
        self.columns.addWidget(editor, 1, Qt.AlignmentFlag.AlignTop)

        self.error_label = QLabel()
        self.error_label.setWordWrap(True)
        self.error_label.setStyleSheet(error_style)
        self.error_label.hide()
        outer.addWidget(self.error_label)
        self.footer = QWidget()
        self.footer_layout = QBoxLayout(QBoxLayout.Direction.LeftToRight, self.footer)
        self.footer_layout.setContentsMargins(0, 0, 0, 0)
        self.footer_layout.setSpacing(8)
        self.reset_button = QPushButton(self.tr_text('기본값 복원', 'Restore defaults'))
        self.cancel_button = QPushButton(self.tr_text('취소', 'Cancel'))
        self.apply_button = QPushButton(self.tr_text('적용', 'Apply'))
        self.apply_button.setObjectName('appearanceApply50')
        for button in (self.reset_button, self.cancel_button, self.apply_button):
            button.setMinimumHeight(44)
            button.setAutoDefault(False)
            button.setDefault(False)
        self.footer_layout.addWidget(self.reset_button)
        self.footer_layout.addStretch(1)
        self.footer_layout.addWidget(self.cancel_button)
        self.footer_layout.addWidget(self.apply_button)
        outer.addWidget(self.footer)
        self.reset_button.clicked.connect(lambda: self.load_values(normalize_config(None)))
        self.cancel_button.clicked.connect(self.reject)
        self.apply_button.clicked.connect(self.apply_candidate)
        self.preset_combo.currentIndexChanged.connect(self.select_preset)
        self.glow_slider.valueChanged.connect(self.update_preview)
        self.preview_mode.currentIndexChanged.connect(self.update_preview)
        self.load_values(self.original_config)
        self.fit_columns()

    def update_palette_options(self):
        old_block = self.preset_combo.blockSignals(True)
        self.preset_combo.clear()
        self.preset_combo.setPlaceholderText(self.tr_text('색 조합', 'Color palette'))
        for row in PRESETS:
            self.add_palette_option(self.tr_text(row['name_ko'], row['name_en']), normalize_config(row['values']))
        if self.palette_library:
            self.preset_combo.insertSeparator(self.preset_combo.count())
        for row in self.palette_library:
            self.add_palette_option(row['name'], row['values'], row['name'])
        self.preset_combo.setCurrentIndex(-1)
        self.preset_combo.blockSignals(old_block)

    def add_palette_option(self, name, values, saved_name=None):
        icon = self.swatch_icon((values['accent'], values['gradient_mid'], values['gradient_end']))
        self.preset_combo.addItem(icon, name, (values, saved_name))

    def update_save_enabled(self):
        name = ' '.join(self.palette_name.text().split())
        enabled = self.apply_button.isEnabled() and bool(name)
        if enabled:
            existing = next((row for row in self.palette_library if row['name'].casefold() == name.casefold()), None)
            enabled = existing is None or existing != dict(name=name, values=self.candidate())
        self.save_palette_button.setEnabled(enabled)

    def save_palette(self):
        name = ' '.join(self.palette_name.text().split())
        if not name or not callable(self.on_save_palettes):
            return
        try:
            values = self.candidate()
            library = normalize_palette_library([*self.palette_library, dict(name=name, values=values)])
            if self.on_save_palettes(normalize_palette_library(library)) is False:
                raise ValueError(self.tr_text('설정을 적용하지 못했습니다.', 'Could not apply these settings.'))
        except Exception as error:
            self.show_error(error)
            return
        self.palette_library = library
        self.update_palette_options()
        index = next(i for i in range(self.preset_combo.count())
                     if self.preset_combo.itemData(i) and self.preset_combo.itemData(i)[1] == name)
        self.preset_combo.setCurrentIndex(index)


    def swatch_icon(self, colors, size=QSize(36, 16)):
        ratio = self.devicePixelRatioF()
        pixmap = QPixmap(round(size.width() * ratio), round(size.height() * ratio))
        pixmap.setDevicePixelRatio(ratio)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            bounds = QRectF(0, 0, size.width(), size.height()).adjusted(.5, .5, -.5, -.5)
            path = QPainterPath()
            path.addRoundedRect(bounds, 4, 4)
            painter.setClipPath(path)
            width = bounds.width() / len(colors)
            for index, color in enumerate(colors):
                painter.fillRect(QRectF(bounds.x() + index * width, bounds.y(), width + .5, bounds.height()),
                                 QColor(color))
            painter.setClipping(False)
            painter.setPen(QPen(QColor('#7D8490'), 1))
            painter.drawPath(path)
        finally:
            painter.end()
        return QIcon(pixmap)

    def fit_columns(self):
        if not hasattr(self, 'footer_layout'):
            return
        width = self.width() - self.layout().contentsMargins().left() - self.layout().contentsMargins().right()
        self.columns.setDirection(QBoxLayout.Direction.LeftToRight if width >= 690 else QBoxLayout.Direction.TopToBottom)
        required = sum(button.sizeHint().width() for button in
                       (self.reset_button, self.cancel_button, self.apply_button)) + 24
        self.footer_layout.setDirection(QBoxLayout.Direction.LeftToRight if width >= required else QBoxLayout.Direction.TopToBottom)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.fit_columns()


    def tr_text(self, ko, en):
        if ko in PALETTE_KEYS:
            return PALETTE_LABELS.get(self.language, PALETTE_KEYS)[PALETTE_KEYS.index(ko)]
        if self.language == 'th':
            if ko == '선택한 색상으로 읽기 편한 화면을 만듭니다.':
                return 'ปรับสีให้อ่านง่าย โดยยังคงสีเน้นเดิม'
            if ko == '입력한 원색은 그대로 저장합니다. 읽기용 색은 대비에 맞춰 보정합니다. 날짜 조형의 색은 바꾸지 않습니다.':
                return 'เก็บสีต้นฉบับไว้ ปรับสีข้อความให้อ่านง่าย และไม่เปลี่ยนสี​ประติมากรรมประจำวัน'
        from gradient_labels491 import translated_label
        label=translated_label(self.language,ko)
        if label is not None:return label
        if self.language=='ko':return ko
        if self.language=='en':return en
        translated=translate_for_language(self.language,ko)
        return en if translated==ko else translated

    def load_values(self, value, index=None):
        value = normalize_config(value)
        self._loading = True
        try:
            for key, field in self.fields.items():
                field.setText(value[key])
            self.glow_slider.setValue(value['glow'])
            if index is None:
                index = next((i for i in range(self.preset_combo.count())
                              if self.preset_combo.itemData(i) and self.preset_combo.itemData(i)[0] == value), -1)
            old_block = self.preset_combo.blockSignals(True)
            self.preset_combo.setCurrentIndex(index)
            self.preset_combo.blockSignals(old_block)
            option = self.preset_combo.currentData()
            self.palette_name.setText(option[1] if option and option[1] else '')
        finally:
            self._loading = False
        self.error_label.hide()
        self.error_label.clear()
        self.update_preview()
        self.update_save_enabled()

    def select_preset(self, index):
        option = self.preset_combo.itemData(index)
        if option:
            self.load_values(option[0], index=index)

    def candidate(self):
        return normalize_config(dict({key: field.text() for key, field in self.fields.items()},
                                     glow=self.glow_slider.value()))

    def choose_color(self, key):
        if key not in self.fields:
            raise ValueError('지원하지 않는 색상 필드입니다.')
        try:
            initial = _hex(self.fields[key].text())
        except ValueError:
            initial = dict(_DEFAULT_VALUES)[key]
        chosen = QColorDialog.getColor(QColor(initial), self, self._labels[key],
                                       QColorDialog.ColorDialogOption.DontUseNativeDialog)
        if chosen.isValid():
            self.fields[key].setText(chosen.name().upper())

    def update_preview(self, *_):
        if self._loading:
            return
        valid = True
        for key, field in self.fields.items():
            try:
                swatch = _hex(field.text())
            except ValueError:
                swatch = None
            error = self.field_errors[key]
            invalid = swatch is None
            valid = valid and not invalid
            error.setText(self.tr_text('6자리 HEX를 입력해 주세요.', 'Enter a six-digit HEX color.') if invalid else '')
            error.setVisible(invalid)
            if field.property('appearanceInvalid') != invalid:
                field.setProperty('appearanceInvalid', invalid)
                field.style().unpolish(field)
                field.style().polish(field)
            if key not in self._swatch_values or self._swatch_values[key] != swatch:
                button = self.color_buttons[key]
                button.setIcon(self.swatch_icon((swatch,), QSize(24, 24)) if swatch else QIcon())
                if not swatch:
                    button.setText('…')
                else:
                    button.setText('')
                self._swatch_values[key] = swatch
        self.apply_button.setEnabled(valid)
        self.update_save_enabled()
        # Keep the entire current/maximum expression in one LTR run inside RTL labels.
        ratio = f'\u2066{self.glow_slider.value()} / 100\u2069'
        self.glow_value.setText(self.tr_text('조명 강도', 'Ambient light strength') + ' · ' + ratio)
        if not valid:
            return
        candidate = self.candidate()
        option = self.preset_combo.currentData()
        if option and option[0] != candidate:
            old_block = self.preset_combo.blockSignals(True)
            self.preset_combo.setCurrentIndex(-1)
            self.preset_combo.blockSignals(old_block)
        colors = palette_for(self.preview_mode.currentData(), candidate)
        self.gradient_preview.set_colors(colors)
        self.preview.setStyleSheet(
            '#appearancePreview {background:' + colors['bg'] + ';border:1px solid ' + colors['border'] + ';border-radius:12px;}'
            '#appearanceCard {background:' + colors['surface'] + ';border:1px solid ' + colors['focus'] + ';border-radius:9px;}'
            '#appearancePreview QLabel {background:transparent;color:' + colors['text'] + ';}'
            '#appearancePreview #previewMuted {color:' + colors['muted'] + ';}'
            '#appearancePreview #previewError {color:' + colors['error'] + ';}'
            '#appearancePreview #previewSelected,#appearancePreview #previewDisabled {padding:6px 8px;'
            'border:1px solid ' + colors['border'] + ';border-radius:6px;}'
            '#appearancePreview #previewSelected {background:' + colors['selected'] + ';color:' + colors['text'] + ';}'
            '#appearancePreview #previewDisabled {background:' + colors['raised'] + ';color:' + colors['disabled'] + ';}'
        )
        self.preview_card.set_ambient(colors['accent_raw'], colors['glow'])

    def apply_candidate(self):
        try:
            candidate = self.candidate()
            result = self.on_apply(dict(candidate))
            if result is False:
                raise ValueError(self.tr_text('설정을 적용하지 못했습니다.', 'Could not apply these settings.'))
        except Exception as error:
            self.show_error(error)
            return
        self.applied_config = dict(candidate)
        self.accept()

    def show_error(self, error):
        self.error_label.setText(self.tr_text('적용 실패: ', 'Apply failed: ') + str(error))
        self.error_label.show()
