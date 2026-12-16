"""Three saved colors shared by the HUD, meters and startup indicator."""
from PySide6.QtGui import QColor,QLinearGradient
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt,QRectF

class GradientPreview(QWidget):
    def __init__(self,parent=None):
        super().__init__(parent);self.palette_value=None;self.setFixedHeight(18)
    def set_colors(self,palette):
        self.palette_value=dict(palette);self.update()
    def paintEvent(self,event):
        if self.palette_value is None:return
        from PySide6.QtGui import QPainter
        painter=QPainter(self)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing);painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(make_gradient(QRectF(self.rect()),self.palette_value))
            painter.drawRoundedRect(QRectF(self.rect()),9,9)
        finally:painter.end()

def make_gradient(rect,palette,phase=0.,muted=False):
    gradient=QLinearGradient(rect.topLeft(),rect.topRight())
    if muted:
        color=QColor(palette['muted']);gradient.setColorAt(0,color.darker(120));gradient.setColorAt(1,color)
        return gradient
    stops=[QColor(palette.get('accent_raw',palette['accent'])),
           QColor(palette.get('gradient_mid','#9380FF')),QColor(palette.get('gradient_end','#FF7EBD'))]
    # The cyclic color field moves without moving the measured fill endpoint.
    position=(float(phase)%1)*3
    def sample(x):
        value=(x*2+position)%3;index=int(value);mix=value-index
        a,b=stops[index],stops[(index+1)%3]
        return QColor(*(round(a.getRgb()[j]*(1-mix)+b.getRgb()[j]*mix) for j in range(3)))
    for n in range(13):gradient.setColorAt(n/12,sample(n/12))
    return gradient
