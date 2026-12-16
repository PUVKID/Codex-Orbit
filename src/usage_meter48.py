"""Shared capacity meter for the desktop HUD and the account usage screen."""
import math,time
from PySide6.QtCore import Qt,QRectF,QPointF
from PySide6.QtGui import QColor,QLinearGradient,QPen

def paint_usage_meter(painter,track,fraction,palette,stale=False,stroke_scale=1.,phase=None):
    known=type(fraction) in (int,float) and math.isfinite(fraction) and 0<=fraction<=1
    painter.save()
    try:
        painter.setRenderHint(painter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen);painter.setBrush(QColor(palette['track']))
        radius=track.height()/2;painter.drawRoundedRect(track,radius,radius)
        fill=QRectF(track.left(),track.top(),track.width()*(fraction if known else 0),track.height())
        from gradient491 import make_gradient
        gradient=make_gradient(track,palette,(time.monotonic()/8 if phase is None else phase),muted=stale)
        painter.setBrush(gradient)
        if fill.width()>0:painter.drawRoundedRect(fill,min(radius,fill.width()/2),radius)
        if known and not stale and fill.width()>3:
            painter.save()
            from PySide6.QtGui import QPainterPath
            clip=QPainterPath();clip.addRoundedRect(fill,min(radius,fill.width()/2),radius)
            painter.setClipPath(clip)
            shine=QLinearGradient(track.topLeft(),track.bottomLeft())
            shine.setColorAt(0,QColor(255,255,255,90));shine.setColorAt(.5,QColor(255,255,255,0));shine.setColorAt(1,QColor(0,0,0,24))
            painter.setBrush(shine);painter.drawRect(fill);painter.restore()
        tick=QColor(palette['bg']);tick.setAlpha(145)
        painter.setPen(QPen(tick,max(1,stroke_scale)))
        for part in (1,2,3):
            x=track.left()+track.width()*part/4
            painter.drawLine(QPointF(x,track.top()+3),QPointF(x,track.bottom()-3))
        return fill
    finally:painter.restore()
