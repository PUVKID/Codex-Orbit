"""Canonical Orbit mark shared by the workspace, startup screen and app icon."""
from functools import lru_cache

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QImage, QLinearGradient, QPainter, QPen

REFERENCE_PALETTE={
    'accent_raw':'#4BD9ED', 'gradient_mid':'#977AFF', 'gradient_end':'#FF91BD',
    'accent':'#69E0F1',
}


def draw_orbit_logo(painter, bounds, palette, angle=-36.0):
    side=min(bounds.width(),bounds.height())
    if side<=0:
        return
    painter.save()
    try:
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.translate(bounds.center())
        painter.rotate(angle)
        edge=QLinearGradient(-side/3,0,side/3,0)
        for stop,key in ((0,'accent_raw'),(.5,'gradient_mid'),(1,'gradient_end')):
            edge.setColorAt(stop,QColor(palette[key]))
        pen=QPen(edge,max(1.55,side*.061),Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap)
        painter.setPen(pen)
        ring=QRectF(-side*.40,-side*.26,side*.80,side*.52)
        painter.drawArc(ring,18*16,150*16)
        painter.drawArc(ring,201*16,149*16)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(palette['accent']))
        painter.drawEllipse(QRectF(-side*.10,-side*.10,side*.20,side*.20))
    finally:
        painter.restore()


@lru_cache(maxsize=10)
def orbit_icon(size,background=False):
    size=int(size)
    if not 1<=size<=1024:
        raise ValueError('Invalid orbit icon size')
    im=QImage(size,size,QImage.Format.Format_ARGB32_Premultiplied)
    im.fill(Qt.GlobalColor.transparent)
    painter=QPainter(im)
    try:
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        bounds=QRectF(im.rect())
        if background:
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor('#161D2A'))
            tile=bounds.adjusted(size*.048,size*.048,-size*.048,-size*.048)
            painter.drawRoundedRect(tile,size*.22,size*.22)
            bounds=bounds.adjusted(size*.09,size*.09,-size*.09,-size*.09)
        draw_orbit_logo(painter,bounds,REFERENCE_PALETTE)
    finally:
        painter.end()
    return im
