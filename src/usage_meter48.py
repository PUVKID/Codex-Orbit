"""Shared proportional capacity meter for account usage and the desktop HUD."""
import math
import time

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QPainterPath

from gradient491 import make_gradient


def paint_usage_meter(painter, track, fraction, palette, stale=False, stroke_scale=1., phase=None):
    known = type(fraction) in (int, float) and math.isfinite(fraction) and 0 <= fraction <= 1
    # A slim rail gives the number room to lead while keeping the same length scale.
    height = min(track.height(), max(4., round(9 * stroke_scale)))
    rail = QRectF(track.left(), track.center().y() - height / 2, track.width(), height)
    fill = QRectF(rail.left(), rail.top(), rail.width() * (fraction if known else 0), height)
    if rail.isEmpty():
        return fill
    painter.save()
    try:
        painter.setRenderHint(painter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        radius = min(rail.height(), rail.width()) / 2
        outline = QPainterPath()
        outline.addRoundedRect(rail, radius, radius)
        painter.fillPath(outline, QColor(palette['track']))
        if not fill.isEmpty():
            # Clip only to the rail's shape so the reading has a precise endpoint.
            painter.setClipPath(outline, Qt.ClipOperation.IntersectClip)
            motion_phase = time.monotonic() / 8 if phase is None else phase
            painter.setBrush(make_gradient(rail, palette, motion_phase, muted=stale))
            painter.drawRect(fill)
        return fill
    finally:
        painter.restore()
