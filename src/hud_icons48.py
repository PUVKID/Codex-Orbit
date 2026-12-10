"""Small vector weather symbols with no dependency on installed emoji fonts."""
from PySide6.QtCore import Qt,QRectF,QPointF
from PySide6.QtGui import QColor,QPen,QPainterPath

def draw_hud_icon(painter,rect,kind,color):
    painter.save()
    try:
        painter.translate(rect.left(),rect.top());painter.scale(rect.width()/24,rect.height()/24)
        painter.setPen(QPen(QColor(color),2.1,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap,Qt.PenJoinStyle.RoundJoin))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        if kind=='humidity':
            path=QPainterPath();path.moveTo(12,2);path.cubicTo(9,7,5,11,5,15)
            path.cubicTo(5,24,19,24,19,15);path.cubicTo(19,11,15,7,12,2)
            painter.drawPath(path);painter.drawArc(QRectF(8,12,8,8),190*16,80*16)
        elif kind=='precipitation':
            path=QPainterPath();path.moveTo(5,14);path.cubicTo(-1,13,1,5,7,7)
            path.cubicTo(8,0,18,2,18,8);path.cubicTo(24,7,25,14,19,14)
            painter.drawPath(path)
            for x in (7,12,17):painter.drawLine(QPointF(x,17),QPointF(x-2,21))
        else:
            painter.drawLine(2,16,22,16);painter.drawArc(QRectF(6,9,12,12),0,180*16)
            painter.drawLine(12,1,12,6)
            if kind=='sunrise':
                painter.drawLine(9,4,12,1);painter.drawLine(12,1,15,4)
            else:
                painter.drawLine(9,3,12,6);painter.drawLine(12,6,15,3)
            painter.drawLine(3,10,5,12);painter.drawLine(19,12,21,10)
    finally:painter.restore()
