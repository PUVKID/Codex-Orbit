"""Compact account-limit presentation; stale readings never become false zeroes."""
import math
from PySide6.QtCore import Qt,QRectF,QTimer
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QFrame,QHBoxLayout,QVBoxLayout,QProgressBar,QSizePolicy,QApplication
from emoji_widgets47 import EmojiLabel as QLabel
from i18n import translate as t
from percentage_display import usage_percentage as percentage_text,percentage_tooltip
from theme import set_ui_style,colors

class UsageProgressBar(QProgressBar):
    def __init__(self,stale=False,parent=None):
        super().__init__(parent);self.stale=stale
        self.motion=QTimer(self);self.motion.setInterval(33);self.motion.timeout.connect(self.motion_tick)
    def motion_tick(self):
        if not QApplication.instance().property('orbit_motion_static491'):self.update()
    def showEvent(self,event):
        super().showEvent(event)
        if not self.stale:self.motion.start()
    def hideEvent(self,event):
        self.motion.stop();super().hideEvent(event)
    def paintEvent(self,event):
        from usage_meter48 import paint_usage_meter
        painter=QPainter(self)
        try:
            if (self.layoutDirection()==Qt.LayoutDirection.RightToLeft)^self.invertedAppearance():
                painter.translate(self.width(),0);painter.scale(-1,1)
            span=self.maximum()-self.minimum()
            fraction=(self.value()-self.minimum())/span if self.isEnabled() and span>0 else None
            paint_usage_meter(painter,QRectF(self.rect()),fraction,colors(),stale=self.stale,
                              phase=0 if QApplication.instance().property('orbit_motion_static491') else None)
        finally:painter.end()

class UsageLimitRow(QFrame):
    def __init__(self,bucket,period,remaining,reset_text,stale=False,parent=None):
        super().__init__(parent)
        known=type(remaining) in (int,float) and math.isfinite(remaining) and 0<=remaining<=100
        self.setObjectName('usageLimitRow48')
        self.setSizePolicy(QSizePolicy.Policy.Expanding,QSizePolicy.Policy.Minimum)
        set_ui_style(self,'QFrame#usageLimitRow48 {background:transparent;border:0;}')
        layout=QVBoxLayout(self);layout.setContentsMargins(0,8,0,12);layout.setSpacing(8)
        heading=QHBoxLayout();heading.setSpacing(12)
        self.label=QLabel(str(bucket)+' · '+str(period));self.label.setWordWrap(True)
        self.label.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
        set_ui_style(self.label,'color:#355c50;font-size:16px;')
        heading.addWidget(self.label,1)
        label=t('{percent} 남음',percent=percentage_text(remaining)) if known else t('잔량 미확인')
        self.amount=QLabel(label);self.amount.setTextFormat(Qt.TextFormat.PlainText)
        self.amount.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)
        set_ui_style(self.amount,'color:#193c36;font-size:28px;font-weight:700;')
        heading.addWidget(self.amount)
        layout.addLayout(heading)
        self.bar=UsageProgressBar(stale=stale);self.bar.setRange(0,1000000)
        self.bar.setValue(round(remaining*10000) if known else 0)
        self.bar.setTextVisible(False);self.bar.setFixedHeight(16);self.bar.setEnabled(known)
        self.bar.setAccessibleName(str(bucket)+' · '+str(period)+' · '+label)
        detail=t(' · 이전 조회 값') if stale else ''
        self.bar.setAccessibleDescription(label+detail)
        self.bar.setToolTip((percentage_tooltip(remaining) if known else t('잔량 미확인'))+detail)
        layout.addWidget(self.bar)
        self.reset=QLabel(t('초기화: ')+str(reset_text)+detail)
        self.reset.setTextFormat(Qt.TextFormat.PlainText);self.reset.setWordWrap(True)
        self.reset.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
        set_ui_style(self.reset,'color:#55736b;font-size:13px;')
        layout.addWidget(self.reset)
        for widget in (self.label,self.amount):
            widget.setTextFormat(Qt.TextFormat.PlainText)
            widget.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.amount.setToolTip(self.bar.toolTip())
