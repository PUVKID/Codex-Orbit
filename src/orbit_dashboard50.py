"""Live launch dashboard and language-aware activity rows for Codex Orbit."""
from datetime import datetime
from PySide6.QtCore import QEasingCurve, QRectF, QSize, Qt, QVariantAnimation
from PySide6.QtGui import QColor, QLinearGradient, QPainter, QPen, QTextDocument
from PySide6.QtWidgets import (
    QFrame, QGridLayout, QHBoxLayout, QLabel, QPushButton, QSizePolicy,
    QStyle, QStyleOptionButton, QStyledItemDelegate, QVBoxLayout, QWidget,
)

from emoji_widgets47 import emoji_html
from i18n import translate as t
from theme import colors, set_ui_style


class OrbitMark(QWidget):
    def __init__(self, size=38, parent=None):
        super().__init__(parent)
        self.setFixedSize(size, size)
        self.setAccessibleName('Codex Orbit')
        self.angle=-36.
        self.reduced_motion=False
        self.quality='balanced'
        self.arrival=QVariantAnimation(self)
        self.arrival.setStartValue(-23.)
        self.arrival.setEndValue(-36.)
        self.arrival.setDuration(310)
        self.arrival.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.arrival.valueChanged.connect(self._set_angle)

    def set_reduced_motion(self, reduced):
        self.reduced_motion=bool(reduced)
        if self.reduced_motion:
            self.arrival.stop()
            self._set_angle(-36.)

    def set_quality(self, quality):
        self.quality=quality

    def showEvent(self,event):
        super().showEvent(event)
        if not self.reduced_motion and self.quality!='economy':
            self.arrival.start()

    def _set_angle(self,value):
        self.angle=float(value)
        self.update()

    def paintEvent(self, _event):
        from orbit_logo50 import draw_orbit_logo
        p=QPainter(self)
        draw_orbit_logo(p,QRectF(self.rect()),colors(),self.angle)


class AllowanceTrack(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.fraction = 0.
        self.target = 0.
        self.known = False
        self.setMinimumHeight(16)
        self.setMaximumHeight(16)
        self.animation = QVariantAnimation(self)
        self.animation.setDuration(460)
        self.animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.animation.valueChanged.connect(self._frame)

    def _frame(self, value):
        self.fraction = float(value)
        self.update()

    def set_value(self, fraction, reduced):
        known = fraction is not None
        target = max(0., min(float(fraction), 1.)) if known else 0.
        if target == self.target and known == self.known:
            if reduced and self.fraction != target:
                self.animation.stop()
                self._frame(target)
            return
        self.animation.stop()
        self.known = known
        self.target = target
        if reduced or not self.isVisible() or not known:
            self._frame(target)
        else:
            self.animation.setStartValue(self.fraction)
            self.animation.setEndValue(target)
            self.animation.start()

    def paintEvent(self, _event):
        c = colors()
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        bounds = QRectF(0, 3, self.width(), self.height()-6)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor(c['track']))
        p.drawRoundedRect(bounds, 5, 5)
        if not self.known or self.fraction <= 0:
            return
        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        length = bounds.width()*self.fraction
        width = min(bounds.width(), max(2.0, length))
        fill = QRectF(bounds.right()-width if rtl else 0, bounds.y(), width, bounds.height())
        gradient = QLinearGradient(fill.topRight() if rtl else fill.topLeft(),
                                   fill.topLeft() if rtl else fill.topRight())
        for stop, color in ((0,c['accent_raw']),(.55,c['gradient_mid']),(1,c['gradient_end'])):
            gradient.setColorAt(stop,QColor(color))
        p.setBrush(gradient)
        p.drawRoundedRect(fill,5,5)


def _label(name, text='', style=''):
    label = QLabel(text)
    label.setObjectName(name)
    label.setTextFormat(Qt.TextFormat.PlainText)
    label.setWordWrap(True)
    label.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
    if style:
        set_ui_style(label,style)
    return label


class DashboardRecordButton(QPushButton):
    def paintEvent(self, _event):
        p=QPainter(self)
        try:
            option=QStyleOptionButton()
            self.initStyleOption(option)
            option.text=''
            self.style().drawControl(QStyle.ControlElement.CE_PushButton,option,p,self)
            c=colors()
            bounds=QRectF(self.rect()).adjusted(10,6,-26,-6)
            rtl=self.layoutDirection()==Qt.LayoutDirection.RightToLeft
            if rtl:
                bounds.translate(16,0)
            half=bounds.height()/2
            title=QRectF(bounds.left(),bounds.top(),bounds.width(),half)
            status=QRectF(bounds.left(),bounds.top()+half,bounds.width(),half)
            lines=self.text().splitlines()
            font=self.font()
            font.setKerning(True)
            ActivityDelegate._line(p,lines[0] if lines else '',font,c['text'],title,rtl)
            ActivityDelegate._line(p,lines[1] if len(lines)>1 else '',font,c['muted'],status,rtl)
            p.setRenderHint(QPainter.RenderHint.Antialiasing)
            p.setPen(QPen(QColor(c['accent']),1.4,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap))
            x=13 if rtl else self.width()-13
            middle=self.height()/2
            sign=-1 if rtl else 1
            from PySide6.QtCore import QPointF
            p.drawLine(QPointF(x-2*sign,middle-3),QPointF(x+sign,middle))
            p.drawLine(QPointF(x+sign,middle),QPointF(x-2*sign,middle+3))
        finally:
            p.end()


class Dashboard(QWidget):
    def __init__(self, window):
        super().__init__(window)
        self.window = window
        self.usage_value = {}
        self.monitor_value = {}
        self.setObjectName('dashboard50')
        self._flow_vertical = None
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20,12,22,18)
        layout.setSpacing(13)

        identity = QHBoxLayout()
        identity.setSpacing(12)
        self.mark=OrbitMark(44,self)
        self.mark.set_reduced_motion(bool(window.controller.settings.values.get('reduced_motion')))
        identity.addWidget(self.mark,0,Qt.AlignmentFlag.AlignVCenter)
        self.heading = _label('dashboardTitle50',style='font-size:25px;font-weight:700;')
        self.heading.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        identity.addWidget(self.heading,1)
        layout.addLayout(identity)
        self.metrics = QGridLayout()
        self.metrics.setHorizontalSpacing(12)
        self.metrics.setVerticalSpacing(9)
        self.well = []
        for kind in ('quota','monitor'):
            surface = QFrame(self)
            surface.setObjectName('dashboardMetric50')
            surface.setProperty('kind',kind)
            column = QVBoxLayout(surface)
            column.setContentsMargins(15,13,15,13)
            column.setSpacing(7)
            caption = _label('dashboardCaption50',style='font-size:12px;')
            value = _label('dashboardValue50',style='font-size:21px;font-weight:700;')
            column.addWidget(caption)
            column.addWidget(value)
            self.well.append((surface,caption,value))
        self.track = AllowanceTrack(self)
        self.well[0][0].layout().addWidget(self.track)
        self.well[0][0].setProperty('primaryMetric50',True)
        self.monitor_detail = _label('dashboardCaption50',style='font-size:12px;')
        self.well[1][0].layout().addWidget(self.monitor_detail)
        layout.addLayout(self.metrics)

        self.recent_layout=QGridLayout()
        self.recent_layout.setHorizontalSpacing(10)
        self.recent_layout.setVerticalSpacing(5)
        self.recent = _label('dashboardSection50',style='font-size:17px;font-weight:700;')
        self.recent_layout.addWidget(self.recent,0,0)
        self.recent_layout.setColumnStretch(0,1)
        self.open_history = QPushButton()
        self.open_history.setObjectName('dashboardHistoryLink50')
        self.open_history.setMinimumHeight(40)
        self.open_history.clicked.connect(self._show_history)
        self.recent_layout.addWidget(self.open_history,0,1)
        layout.addLayout(self.recent_layout)
        self.rows = QVBoxLayout()
        self.rows.setSpacing(4)
        layout.addLayout(self.rows)
        self.empty = _label('dashboardCaption50',style='font-size:13px;')
        self.rows.addWidget(self.empty)
        self.recent_buttons = []
        for _ in range(3):
            button = DashboardRecordButton(self)
            button.setObjectName('dashboardActivity50')
            button.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Fixed)
            button.setMinimumWidth(0)
            button.setMinimumHeight(42)
            button.clicked.connect(lambda _checked=False, item=button: self._activate(item))
            button.hide()
            self.rows.addWidget(button)
            self.recent_buttons.append(button)
        layout.addStretch()
        self.retranslate()

    def _show_history(self):
        self.window.controller.orbit29.open_page(0)

    def _activate(self, button):
        event_id = button.property('historyEvent50')
        if event_id:
            self.window.controller.show(event_id)

    def resizeEvent(self,event):
        super().resizeEvent(event)
        self.refresh_recent()
        # At larger text settings, each localized caption has space of its own.
        size=self.window.controller.settings.values.get('text_scale',100)
        narrow = self.width() < round(530*min(1.25,size/100))
        if narrow == self._flow_vertical:
            return
        self._flow_vertical = narrow
        for index,(surface,_,_) in enumerate(self.well):
            self.metrics.removeWidget(surface)
            self.metrics.addWidget(surface,index if narrow else 0,0 if narrow else index)
        self.metrics.setColumnStretch(0,1)
        self.metrics.setColumnStretch(1,0 if narrow else 1)
        self.recent_layout.removeWidget(self.open_history)
        if narrow:
            self.recent_layout.addWidget(self.open_history,1,0,Qt.AlignmentFlag.AlignTrailing)
        else:
            self.recent_layout.addWidget(self.open_history,0,1)

    def retranslate(self):
        self.heading.setText(t('대시보드'))
        self.well[0][1].setText(t('계정 사용 한도'))
        self.well[1][1].setText(t('Codex 감시 상태'))
        self.open_history.setText(t('변경 기록'))
        self.recent.setText(t('최근 활동'))
        self.empty.setText(t('변경을 기다리고 있습니다'))
        self.update_usage(self.usage_value)
        self.update_monitor(self.monitor_value)
        self.refresh_recent()

    def update_usage(self, snapshot):
        from percentage_display import usage_percentage
        self.usage_value = snapshot
        data = snapshot.get('rows') or ()
        row = data[0] if data else {}
        fraction = row.get('remaining')
        label=t('{percent} 남음',percent=usage_percentage(fraction)) if fraction is not None else t('잔량 미확인')
        if fraction is not None and snapshot.get('stale'):
            label += t(' · 이전 조회 값')
        self.well[0][2].setText(label)
        self.track.setAccessibleName(label)
        self.track.set_value(fraction/100 if fraction is not None else None, bool(self.window.controller.settings.values.get('reduced_motion')))

    def update_monitor(self, snapshot):
        self.monitor_value = snapshot
        self.well[1][2].setText(t(snapshot.get('state') or '감시 준비 중'))
        value=snapshot.get('time')
        try:
            observed=datetime.fromisoformat(str(value)) if value else None
        except ValueError:
            observed=None
        rendered=observed.strftime('%Y/%m/%d  %H:%M') if observed else ''
        self.monitor_detail.setText(rendered)
        self.monitor_detail.setVisible(bool(rendered))

    def refresh_recent(self):
        from observatory_panel import present_event
        panel = self.window.history
        private = bool(self.window.controller.settings.values.get('broadcast_mode',False))
        previous = [present_event(panel.item(i).data(Qt.ItemDataRole.UserRole),private)
                    for i in range(min(panel.count(),len(self.recent_buttons)))]
        self.empty.setVisible(not previous)
        for i,button in enumerate(self.recent_buttons):
            if i>=len(previous):
                button.hide()
                continue
            event = previous[i]
            title = str(event.get('chat_name') or t('채팅 제목 확인 불가'))
            button.setProperty('historyEvent50',event.get('id'))
            # Measure the label anew for each language/scale; raw titles remain available by tooltip.
            host=getattr(self.window,'home_scroll50',None)
            width=max(30,(host.viewport().width() if host else self.width())-72)
            fact=self.window.activity_summary50(event)
            metrics=button.fontMetrics()
            head=metrics.elidedText(title,Qt.TextElideMode.ElideRight,width)
            label=metrics.elidedText(fact,Qt.TextElideMode.ElideRight,width)
            button.setText(head+'\n'+label)
            button.setMinimumHeight(max(54,metrics.lineSpacing()*2+20))
            button.setToolTip(title+'\n'+fact)
            button.setVisible(True)


class ActivityDelegate(QStyledItemDelegate):
    """Paint each event with logical insets and a stable keyboard focus target."""
    def sizeHint(self, option, index):
        item = super().sizeHint(option,index)
        metrics = option.fontMetrics
        return QSize(0,max(61,metrics.lineSpacing()*2+23))

    @staticmethod
    def _line(painter,text,font,ink,rect,rtl):
        if rect.width()<12 or not text:
            return
        from PySide6.QtGui import QFontMetricsF
        font_metrics=QFontMetricsF(font)
        # Emojis are drawn using the app's image catalog, including ZWJ sequences.
        visible=font_metrics.elidedText(text,Qt.TextElideMode.ElideRight,int(rect.width()-3))
        html, _ = emoji_html(visible,max(13,round(font_metrics.height())-2))
        doc=QTextDocument()
        doc.setDocumentMargin(0)
        doc.setDefaultFont(font)
        doc.setHtml(f'<div dir="{"rtl" if rtl else "ltr"}" style="color:{ink}">{html}</div>')
        doc.setTextWidth(rect.width())
        painter.save()
        painter.setClipRect(rect)
        painter.translate(rect.left(),rect.top()+max(0,(rect.height()-doc.size().height())/2))
        doc.drawContents(painter)
        painter.restore()

    def paint(self,painter,option,index):
        item = QStyle.StateFlag
        c=colors()
        rect=QRectF(option.rect).adjusted(4,2,-4,-2)
        if rect.isEmpty():
            return
        selected=bool(option.state & item.State_Selected)
        hovered=bool(option.state & item.State_MouseOver)
        rtl=option.direction==Qt.LayoutDirection.RightToLeft
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        if selected or hovered:
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(c['selected'] if selected else c['raised']))
            painter.drawRoundedRect(rect,9,9)
        if selected:
            painter.setBrush(QColor(c['accent']))
            edge=rect.right()-5 if rtl else rect.left()+2
            painter.drawRoundedRect(QRectF(edge,rect.top()+9,3,rect.height()-18),1.5,1.5)
        if option.state & item.State_HasFocus:
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(QColor(c['focus']),1))
            painter.drawRoundedRect(rect.adjusted(1,1,-1,-1),8,8)
        text=str(index.data(Qt.ItemDataRole.DisplayRole) or '')
        lines=text.replace('\u2028','\n').splitlines()
        bounds=rect.adjusted(13,8,-13,-8)
        font=option.font
        font.setKerning(True)
        heading=QRectF(bounds.left(),bounds.top(),bounds.width(),bounds.height()*.55)
        secondary=QRectF(bounds.left(),heading.bottom()+1,bounds.width(),bounds.height()*.45)
        self._line(painter,lines[0] if lines else '',font,c['text'],heading,rtl)
        self._line(painter,lines[1] if len(lines)>1 else '',font,c['muted'],secondary,rtl)
        painter.restore()
