"""앱 소유 조작부의 폭 대응과 명확한 콤보 펼침 표시입니다."""
from PySide6.QtCore import QPointF,Qt,QTimer,QEvent
import time
from motion_timing48 import frame_interval
from PySide6.QtGui import QPainter,QPen,QPolygonF,QPixmap,QIcon
from PySide6.QtWidgets import QWidget,QComboBox,QGridLayout,QSizePolicy,QLayout,QStackedWidget,QListView,QPushButton,QSpinBox,QGraphicsOpacityEffect,QStyle,QStyleOptionComboBox


class OrbitSpinBox(QSpinBox):
    """Vector step marks over native Qt hit testing, keyboard and range handling."""
    def __init__(self,parent=None):
        super().__init__(parent)
        self.setObjectName('orbitSpinBox')

    def paintEvent(self,event):
        super().paintEvent(event)
        painter=QPainter(self)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            color=self.palette().buttonText().color()
            if not self.isEnabled():color.setAlpha(110)
            pen=QPen(color,1.8);pen.setCapStyle(Qt.PenCapStyle.RoundCap);painter.setPen(pen)
            x=self.width()-16;top=self.height()/4;bottom=3*self.height()/4
            painter.drawLine(QPointF(x-4,top),QPointF(x+4,top))
            painter.drawLine(QPointF(x,top-4),QPointF(x,top+4))
            painter.drawLine(QPointF(x-4,bottom),QPointF(x+4,bottom))
        finally:painter.end()


class EvidenceButton48(QPushButton):
    """Keep localized source text for retranslation; draw its disclosure marker as an icon."""
    def __init__(self, text, parent=None):
        self._source_text = str(text)
        super().__init__(parent)
        self.setText(text)
        self.toggled.connect(self._sync_disclosure_icon)

    def text(self):
        return self._source_text

    def setText(self, text):
        self._source_text = str(text)
        visible = self._source_text.lstrip('▸▾ ').strip()
        super().setText(visible)
        self.setAccessibleName(visible)
        self._sync_disclosure_icon()

    def _sync_disclosure_icon(self, checked=False):
        expanded = self._source_text.startswith('▾')
        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        color = self.palette().buttonText().color()
        ratio = self.devicePixelRatioF()
        key = (expanded, rtl, color.rgba(), ratio)
        if getattr(self, '_disclosure_icon_key', None) == key:
            return
        self._disclosure_icon_key = key
        pixmap = QPixmap(round(20 * ratio), round(20 * ratio))
        pixmap.setDevicePixelRatio(ratio)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            pen = QPen(color, 1.8)
            pen.setCapStyle(Qt.PenCapStyle.RoundCap)
            pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
            painter.setPen(pen)
            points = [(6, 8), (10, 12), (14, 8)] if expanded else (
                [(12, 6), (8, 10), (12, 14)] if rtl else [(8, 6), (12, 10), (8, 14)])
            painter.drawPolyline(QPolygonF([QPointF(x, y) for x, y in points]))
        finally:
            painter.end()
        self.setIcon(QIcon(pixmap))

    def paintEvent(self, event):
        # The glyph-free chevron follows the actual styled text color and screen density.
        self._sync_disclosure_icon()
        super().paintEvent(event)


class OrbitComboBox(QComboBox):
    def __init__(self,parent=None):
        super().__init__(parent)
        # 메뉴스타일의 위아래 스크롤 장식 대신 실제 항목 목록을 사용합니다.
        view=QListView(self);view.setUniformItemSizes(True)
        view.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        view.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.setView(view);self.setMaxVisibleItems(8)

    def paintEvent(self,event):
        super().paintEvent(event)
        option=QStyleOptionComboBox();self.initStyleOption(option)
        arrow=self.style().subControlRect(QStyle.ComplexControl.CC_ComboBox,option,QStyle.SubControl.SC_ComboBoxArrow,self)
        painter=QPainter(self)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            pen=QPen(self.palette().buttonText().color(),1.7);pen.setCapStyle(Qt.PenCapStyle.RoundCap);pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin);painter.setPen(pen)
            x=arrow.center().x();y=arrow.center().y()
            painter.drawPolyline(QPolygonF([QPointF(x-4,y-2),QPointF(x,y+2),QPointF(x+4,y-2)]))
        finally:painter.end()


class ResponsiveRow(QWidget):
    """사용 가능한 폭에 맞춰 조작 그룹을 여러 줄로 배치합니다."""
    def hasHeightForWidth(self):return False
    def heightForWidth(self,width):return -1
    def __init__(self,widgets,minimum_columns=1,maximum_columns=None):
        super().__init__();self.widgets=widgets;self.columns=0;self.minimum_columns=minimum_columns;self.maximum_columns=maximum_columns;self._reflow_pending=False
        self.grid=QGridLayout(self);self.grid.setSizeConstraint(QLayout.SizeConstraint.SetNoConstraint);self.grid.setContentsMargins(0,0,0,0);self.grid.setSpacing(8)
        self.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
        self.reflow()
    def resizeEvent(self,event):
        super().resizeEvent(event);self.reflow()
    def event(self,event):
        if getattr(self,'widgets',None) and event.type() in (QEvent.Type.LayoutRequest,QEvent.Type.FontChange,QEvent.Type.StyleChange):
            if not self._reflow_pending:
                self._reflow_pending=True;QTimer.singleShot(0,self,self.reflow)
        return super().event(event)
    def reflow(self):
        self._reflow_pending=False
        for widget in self.widgets:widget.ensurePolished()
        widths=[widget.minimumSizeHint().width() for widget in self.widgets]
        columns=min(len(self.widgets),self.maximum_columns or len(self.widgets))
        while columns>self.minimum_columns and sum(sorted(widths,reverse=True)[:columns])+8*(columns-1)>max(100,self.width()):columns-=1
        if columns!=self.columns:
            self.columns=columns
            while self.grid.count():self.grid.takeAt(0)
            for index,widget in enumerate(self.widgets):self.grid.addWidget(widget,index//columns,index%columns)
        required=max(self.grid.minimumSize().height(),self.grid.heightForWidth(max(1,self.width())))
        if self.minimumHeight()!=required:self.setMinimumHeight(required);self.updateGeometry()


class PageStack(QStackedWidget):
    """페이지 내부의 스크롤이 긴 내용의 높이를 담당하고 바깥 창은 작게 줄일 수 있습니다."""
    def __init__(self,parent=None):
        super().__init__(parent);self.reduced_motion=False;self.page_animation=None;self.quality='balanced'
        self.currentChanged.connect(self.reveal)
    def set_quality(self,quality):
        self.quality=quality
        if self.page_animation and self.page_animation.interval()!=frame_interval(quality):self.page_animation.setInterval(frame_interval(quality))
    def set_reduced_motion(self,value):
        self.reduced_motion=bool(value)
        if self.reduced_motion:self.stop_transition()
    def stop_transition(self):
        if self.page_animation:
            self.page_animation.stop();self.page_animation.deleteLater();self.page_animation=None
        self.setGraphicsEffect(None)
    def reveal(self,*_):
        self.stop_transition()
        if self.reduced_motion or not self.isVisible():return
        effect=QGraphicsOpacityEffect(self);effect.setOpacity(.35);self.setGraphicsEffect(effect)
        self.transition_started=time.monotonic()
        animation=QTimer(self);animation.setTimerType(Qt.TimerType.PreciseTimer)
        animation.setInterval(frame_interval(self.quality));animation.timeout.connect(self.advance_transition)
        self.page_animation=animation;animation.start()
    def advance_transition(self):
        progress=min(1.,max(0.,(time.monotonic()-self.transition_started)/.32))
        effect=self.graphicsEffect()
        if progress>=1 or effect is None:self.stop_transition();return
        effect.setOpacity(.35+.65*(1-(1-progress)**3))
    def hasHeightForWidth(self):return False
    def heightForWidth(self,width):return -1
