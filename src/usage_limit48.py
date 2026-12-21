"""Account limit controls with exact values and animated visual updates."""
import math

from PySide6.QtCore import QEasingCurve, QRectF, Qt, QVariantAnimation
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QFrame, QHBoxLayout, QVBoxLayout, QProgressBar, QSizePolicy, QApplication
from emoji_widgets47 import EmojiLabel as QLabel
from i18n import translate as t
from percentage_display import usage_percentage as percentage_text, percentage_tooltip
from theme import set_ui_style, colors


class UsageProgressBar(QProgressBar):
    def __init__(self, stale=False, parent=None):
        super().__init__(parent)
        self.stale=stale
        self.shown=0.
        self.animation=QVariantAnimation(self)
        self.animation.setDuration(440)
        self.animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.animation.valueChanged.connect(self._frame)

    def _frame(self, value):
        self.shown=float(value)
        self.update()

    def update_remaining(self, value, stale):
        state_changed=self.stale!=stale or self.isEnabled()!=(value is not None)
        self.stale=stale
        self.setEnabled(value is not None)
        goal=round(value*10000) if value is not None else 0
        if self.value()==goal and not state_changed:
            return
        self.setValue(goal)
        self.animation.stop()
        actual=goal/self.maximum()
        reduced=bool(QApplication.instance().property('orbit_motion_static491'))
        if self.isVisible() and value is not None and not stale and not reduced:
            self.animation.setStartValue(self.shown)
            self.animation.setEndValue(actual)
            self.animation.start()
        else:
            self._frame(actual)

    def paintEvent(self,event):
        from usage_meter48 import paint_usage_meter
        painter=QPainter(self)
        try:
            if (self.layoutDirection()==Qt.LayoutDirection.RightToLeft)^self.invertedAppearance():
                painter.translate(self.width(),0)
                painter.scale(-1,1)
            fraction=self.shown if self.isEnabled() else None
            if fraction is not None and QApplication.instance().property('orbit_motion_static491'):
                fraction=self.value()/self.maximum()
            paint_usage_meter(painter,QRectF(self.rect()),fraction,colors(),stale=self.stale,phase=0)
        finally:
            painter.end()


class UsageLimitRow(QFrame):
    def __init__(self,bucket,period,remaining,reset_text,stale=False,parent=None):
        super().__init__(parent)
        self.setObjectName('usageLimitRow48')
        self.setSizePolicy(QSizePolicy.Policy.Expanding,QSizePolicy.Policy.Minimum)
        layout=QVBoxLayout(self)
        layout.setContentsMargins(15,12,15,13)
        layout.setSpacing(9)
        heading=QHBoxLayout()
        heading.setSpacing(13)
        self.label=QLabel()
        self.label.setWordWrap(True)
        self.label.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
        set_ui_style(self.label,'color:#355c50;font-size:15px;')
        heading.addWidget(self.label,1)
        self.amount=QLabel()
        self.amount.setWordWrap(True)
        self.amount.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignVCenter)
        set_ui_style(self.amount,'color:#193c36;font-size:23px;font-weight:700;')
        heading.addWidget(self.amount)
        layout.addLayout(heading)
        self.bar=UsageProgressBar(stale=stale)
        self.bar.setRange(0,1000000)
        self.bar.setTextVisible(False)
        self.bar.setFixedHeight(18)
        layout.addWidget(self.bar)
        self.reset=QLabel()
        self.reset.setWordWrap(True)
        self.reset.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
        set_ui_style(self.reset,'color:#55736b;font-size:12px;')
        layout.addWidget(self.reset)
        for widget in (self.label,self.amount,self.reset):
            widget.setTextFormat(Qt.TextFormat.PlainText)
            widget.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.update_row(bucket,period,remaining,reset_text,stale)

    def update_row(self,bucket,period,remaining,reset_text,stale=False):
        known=type(remaining) in (int,float) and math.isfinite(remaining) and 0<=remaining<=100
        label=t('{percent} 남음',percent=percentage_text(remaining)) if known else t('잔량 미확인')
        detail=t(' · 이전 조회 값') if stale else ''
        title=str(bucket)+' · '+str(period)
        self.label.setText(title)
        self.amount.setText(label)
        self.reset.setText(t('초기화: ')+str(reset_text)+detail)
        self.bar.update_remaining(remaining if known else None,stale)
        self.bar.setAccessibleName(title+' · '+label)
        self.bar.setAccessibleDescription(label+detail)
        self.bar.setToolTip((percentage_tooltip(remaining) if known else t('잔량 미확인'))+detail)
        self.amount.setToolTip(self.bar.toolTip())
