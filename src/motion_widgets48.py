"""Small event-driven brand animation; no artwork or background GPU work."""
import math,time
from PySide6.QtCore import Qt,QTimer,QPointF,QRectF
from PySide6.QtGui import QPainter,QColor,QPolygonF,QLinearGradient,QPixmap,QIcon,QPen,QPainterPath
from PySide6.QtWidgets import QWidget
from theme import colors
from motion_timing48 import frame_interval

class MotionLogo(QWidget):
    def __init__(self,size=44,parent=None):
        super().__init__(parent);self.setFixedSize(size,size);self.reduced=False
        self.started=time.monotonic();self.timer=QTimer(self);self.timer.setTimerType(Qt.TimerType.PreciseTimer);self.timer.setInterval(frame_interval('balanced'))
        self.timer.timeout.connect(self.update);self.setAccessibleName('Codex Orbit')
    def set_quality(self,quality):
        interval=frame_interval(quality)
        if self.timer.interval()!=interval:self.timer.setInterval(interval)
    def set_reduced_motion(self,value):
        if self.reduced==bool(value):return
        self.reduced=bool(value)
        if self.isVisible() and not self.reduced:self.timer.start()
        else:self.timer.stop()
        self.update()
    def showEvent(self,event):
        super().showEvent(event)
        if not self.reduced:self.timer.start()
    def hideEvent(self,event):self.timer.stop();super().hideEvent(event)
    def paintEvent(self,event):
        p=QPainter(self)
        try:
            p.setRenderHint(QPainter.RenderHint.Antialiasing)
            p.scale(self.width()/48,self.height()/48)
            phase=0 if self.reduced else time.monotonic()-self.started
            p.translate(0,math.sin(phase*1.5)*1.4)
            accent=QColor(colors()['accent']);p.setPen(Qt.PenStyle.NoPen)
            facets=[([(24,7),(40,16),(24,25),(8,16)],1.25),
                    ([(8,19),(22,27),(22,42),(8,34)],.65),
                    ([(26,27),(40,19),(40,34),(26,42)],1.0)]
            for points,strength in facets:
                from gradient491 import make_gradient
                gradient=make_gradient(QRectF(0,7,40,35),colors(),phase/12)
                p.setOpacity(.6+.3*strength);p.setBrush(gradient);p.drawPolygon(QPolygonF([QPointF(*v) for v in points]))
        finally:p.end()

def navigation_icon(kind,color):
    pixmap=QPixmap(48,48);pixmap.fill(Qt.GlobalColor.transparent);p=QPainter(pixmap)
    try:
        p.setRenderHint(QPainter.RenderHint.Antialiasing);p.scale(2,2)
        p.setPen(QPen(QColor(color),1.7,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap,Qt.PenJoinStyle.RoundJoin))
        p.setBrush(Qt.BrushStyle.NoBrush)
        if kind=='home':
            p.drawRoundedRect(QRectF(3,4,18,16),2.3,2.3)
            p.drawLine(QPointF(3,10),QPointF(21,10))
            p.drawLine(QPointF(10,10),QPointF(10,20))
        elif kind=='usage':
            p.drawArc(QRectF(3,3,18,18),0,180*16);p.drawLine(QPointF(12,12),QPointF(17,6))
            p.drawLine(QPointF(4,18),QPointF(20,18))
        elif kind=='bookmark':
            path=QPainterPath();path.moveTo(6,3);path.lineTo(18,3);path.lineTo(18,21);path.lineTo(12,16);path.lineTo(6,21);path.closeSubpath();p.drawPath(path)
        elif kind=='center':
            path=QPainterPath();path.moveTo(4,17);path.cubicTo(9,12,4,5,12,4);path.cubicTo(20,5,15,12,20,17);path.closeSubpath();p.drawPath(path);p.drawArc(QRectF(9,18,6,4),180*16,180*16)
        elif kind=='all':
            for x,y in ((4,4),(14,4),(4,14),(14,14)):p.drawRoundedRect(QRectF(x,y,6,6),1.5,1.5)
        else:
            for y in (5,12,19):p.drawLine(QPointF(8,y),QPointF(21,y));p.drawEllipse(QPointF(3,y),.8,.8)
    finally:p.end()
    return QIcon(pixmap)
