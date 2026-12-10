"""App-owned startup dashboard, animated independently of GUI construction."""
import argparse
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

from PySide6.QtCore import QEasingCurve, QPointF, QPropertyAnimation, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QApplication, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from appearance35 import normalize_config
from gradient491 import make_gradient
from i18n import set_language
from motion_timing48 import frame_interval
from orbit_logo50 import draw_orbit_logo
from theme import apply_theme, colors, configure_appearance, set_ui_style
from typography import app_font


class LoadingBar(QWidget):
    """Completed stages are filled. A dot marks work in progress."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(12)
        self.started = time.monotonic()
        self.complete = False
        self.reduced = False
        self.step = 0
        self.stage_count = 0
        self.paint_count = 0

    def paintEvent(self, event):
        self.paint_count += 1
        palette = colors()
        count = self.stage_count or 1
        gap = 4
        width = (self.width() - (count - 1) * gap) / count
        if width <= 0:
            return
        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        ramp = QRectF(self.rect())
        if rtl:
            ramp.setLeft(self.width())
            ramp.setRight(0)
        painter = QPainter(self)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setPen(Qt.PenStyle.NoPen)
            gradient = make_gradient(ramp, palette)
            for index in range(count):
                slot = count - index - 1 if rtl else index
                rect = QRectF(slot * (width + gap), 2, width, 8)
                if self.complete or index < self.step:
                    painter.setBrush(gradient)
                    painter.drawRoundedRect(rect, 4, 4)
                    continue
                painter.setBrush(QColor(palette['track']))
                painter.drawRoundedRect(rect, 4, 4)
                if index != self.step:
                    continue
                painter.setBrush(Qt.BrushStyle.NoBrush)
                painter.setPen(QPen(QColor(palette['accent']), 1))
                painter.drawRoundedRect(rect.adjusted(.5, .5, -.5, -.5), 3.5, 3.5)
                phase = (time.monotonic() - self.started) / 2.1
                fraction = .5 if self.reduced else .5 - .5 * math.cos(phase * math.tau)
                fraction = 1 - fraction if rtl else fraction
                center = QPointF(rect.left() + 4 + fraction * max(0, width - 8), rect.center().y())
                painter.setPen(Qt.PenStyle.NoPen)
                painter.setBrush(QColor(palette['accent']))
                painter.drawEllipse(center, 2.3, 2.3)
        finally:
            painter.end()


class StartupMark(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(48, 48)

    def paintEvent(self, event):
        palette = colors()
        painter = QPainter(self)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(palette['selected']))
            painter.drawRoundedRect(QRectF(self.rect()), 15, 15)
            draw_orbit_logo(painter, QRectF(self.rect()).adjusted(5, 5, -5, -5), palette)
        finally:
            painter.end()


class StageMarker(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(22, 26)
        self.state = 'pending'

    def paintEvent(self, event):
        palette = colors()
        painter = QPainter(self)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            center = QPointF(11, 13)
            if self.state == 'pending':
                painter.setPen(Qt.PenStyle.NoPen)
                painter.setBrush(QColor(palette['muted']))
                painter.drawEllipse(center, 2, 2)
                return
            painter.setPen(QPen(QColor(palette['accent']), 1.55,
                                Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap,
                                Qt.PenJoinStyle.RoundJoin))
            if self.state == 'complete':
                painter.setBrush(QColor(palette['selected']))
                painter.drawEllipse(center, 7, 7)
                check = QPainterPath(QPointF(7.7, 13))
                check.lineTo(10.2, 15.6)
                check.lineTo(14.3, 10.7)
                painter.drawPath(check)
            else:
                painter.setBrush(Qt.BrushStyle.NoBrush)
                painter.drawEllipse(center, 7, 7)
                painter.setPen(Qt.PenStyle.NoPen)
                painter.setBrush(QColor(palette['accent']))
                painter.drawEllipse(center, 2.4, 2.4)
        finally:
            painter.end()


class StartupOverlay(QWidget):
    finished = Signal()

    def __init__(self, state_path=None, parent=None):
        super().__init__(parent, Qt.WindowType.Tool | Qt.WindowType.FramelessWindowHint |
                         Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setFixedWidth(420)
        self.setWindowTitle('Codex Orbit')
        self.setAccessibleName('Codex Orbit')
        self.path = Path(state_path) if state_path else None
        self.finishing = False
        self.available = None
        self.last_state_bytes = None
        self.stages = ()
        self.stage_rows = []

        box = QVBoxLayout(self)
        box.setContentsMargins(24, 22, 24, 20)
        box.setSpacing(14)

        heading = QHBoxLayout()
        heading.setSpacing(13)
        self.logo = StartupMark()
        heading.addWidget(self.logo)
        brand = QLabel('Codex Orbit')
        leading = (Qt.AlignmentFlag.AlignRight if self.layoutDirection() == Qt.LayoutDirection.RightToLeft
                   else Qt.AlignmentFlag.AlignLeft)
        brand.setAlignment(leading | Qt.AlignmentFlag.AlignAbsolute | Qt.AlignmentFlag.AlignVCenter)
        brand.setFont(app_font(24, QFont.Weight.Bold))
        set_ui_style(brand, 'font-size:24px;font-weight:700;background:transparent;')
        heading.addWidget(brand, 1)
        box.addLayout(heading)

        self.status = QLabel()
        self.status.setTextFormat(Qt.TextFormat.PlainText)
        self.status.setWordWrap(True)
        set_ui_style(self.status, 'font-size:15px;font-weight:700;background:transparent;')
        box.addWidget(self.status)

        self.stage_list = QWidget()
        self.stage_list.setStyleSheet('background:transparent;')
        self.stage_layout = QVBoxLayout(self.stage_list)
        self.stage_layout.setContentsMargins(0, 0, 0, 0)
        self.stage_layout.setSpacing(2)
        self.stage_list.hide()
        box.addWidget(self.stage_list)

        self.bar = LoadingBar()
        box.addWidget(self.bar)

        self.poll_timer = QTimer(self)
        self.poll_timer.setInterval(150)
        self.poll_timer.timeout.connect(self.poll)
        self.timer = QTimer(self)
        self.timer.setTimerType(Qt.TimerType.PreciseTimer)
        self.timer.setInterval(frame_interval('balanced'))
        self.timer.timeout.connect(self.bar.update)
        self.fade = QPropertyAnimation(self, b'windowOpacity', self)
        self.fade.setDuration(360)
        self.fade.setEasingCurve(QEasingCurve.Type.InOutCubic)
        self.fade.finished.connect(self.close)

    def paintEvent(self, event):
        palette = colors()
        painter = QPainter(self)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            rect = QRectF(self.rect()).adjusted(3, 1, -3, -5)
            outline = QColor(palette['border'])
            shadow = QColor('#000000')
            painter.setPen(Qt.PenStyle.NoPen)
            for offset, alpha in ((3, 20), (1.5, 23)):
                shadow.setAlpha(alpha)
                painter.setBrush(shadow)
                painter.drawRoundedRect(rect.translated(0, offset), 21, 21)
            painter.setPen(QPen(outline, 1))
            painter.setBrush(QColor(palette['surface']))
            painter.drawRoundedRect(rect, 20, 20)
            rail = QRectF(24, 7, 58, 3)
            if self.layoutDirection() == Qt.LayoutDirection.RightToLeft:
                rail.moveRight(self.width() - 24)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(make_gradient(rail, palette))
            painter.drawRoundedRect(rail, 1.5, 1.5)
        finally:
            painter.end()

    def place(self, available):
        self.available = available
        margin = 18
        self.setFixedWidth(max(1, min(420, available.width() - 2 * margin)))
        self.adjustSize()
        self.move(max(available.left(), available.right() - self.width() - margin + 1),
                  max(available.top(), available.bottom() - self.height() - margin + 1))

    def set_stages(self, stages):
        if stages == self.stages:
            return
        self.stages = stages
        for row, _, _ in self.stage_rows:
            self.stage_layout.removeWidget(row)
            row.hide()
            row.deleteLater()
        self.stage_rows.clear()
        for title in stages:
            row = QWidget(self.stage_list)
            line = QHBoxLayout(row)
            line.setContentsMargins(0, 0, 0, 0)
            line.setSpacing(8)
            marker = StageMarker(row)
            line.addWidget(marker, 0, Qt.AlignmentFlag.AlignVCenter)
            label = QLabel(title, row)
            label.setTextFormat(Qt.TextFormat.PlainText)
            label.setWordWrap(True)
            line.addWidget(label, 1)
            self.stage_layout.addWidget(row)
            self.stage_rows.append((row, marker, label))

    def apply_state(self, value):
        if not isinstance(value, dict) or self.finishing:
            return
        label = str(value.get('label', ''))[:200]
        if label:
            self.status.setText(label)
            self.setAccessibleDescription(label)
            self.bar.setAccessibleName(label)
        stages = value.get('stages')
        stages = tuple(str(item)[:200] for item in stages[:8]) if isinstance(stages, (list, tuple)) else ()
        step = value.get('step')
        step = step if type(step) is int and 0 <= step < len(stages) else None
        done = bool(value.get('done'))
        has_steps = bool(stages) and (step is not None or done)
        next_stages = stages if has_steps else ()
        rebuild = self.stages != next_stages
        self.set_stages(next_stages)
        self.status.setVisible(not has_steps)
        self.stage_list.setVisible(has_steps)
        for index, (_, marker, stage_label) in enumerate(self.stage_rows):
            state = 'complete' if done or index < step else 'active' if index == step else 'pending'
            if index == step and label:
                stage_label.setText(label)
            else:
                stage_label.setText(stages[index])
            if marker.state != state or not stage_label.styleSheet():
                emphasis = '700' if state == 'active' else '400'
                set_ui_style(stage_label, f'font-size:14px;font-weight:{emphasis};background:transparent;')
                marker.state = state
                marker.update()
        if rebuild and self.available is not None:
            self.place(self.available)
        self.bar.reduced = bool(value.get('reduced_motion'))
        self.bar.stage_count = len(self.stages)
        self.bar.step = step if step is not None else 0
        self.bar.complete = done
        self.bar.update()
        interval = frame_interval(value.get('quality', 'balanced'))
        if self.timer.interval() != interval:
            self.timer.setInterval(interval)
        if self.bar.reduced or done:
            self.timer.stop()
        elif self.isVisible() and not self.timer.isActive():
            self.timer.start()

        if done:
            self.finishing = True
            self.poll_timer.stop()
            if self.bar.reduced:
                self.close()
            else:
                self.fade.setStartValue(self.windowOpacity())
                self.fade.setEndValue(0.)
                self.fade.start()

    def poll(self):
        if self.path:
            try:
                payload = self.path.read_bytes()
                if payload != self.last_state_bytes:
                    self.apply_state(json.loads(payload))
                    self.last_state_bytes = payload
            except (OSError, ValueError):
                pass

    def showEvent(self, event):
        super().showEvent(event)
        if self.path is not None:
            self.poll_timer.start()
        if not self.bar.reduced and not self.finishing:
            self.timer.start()

    def hideEvent(self, event):
        self.poll_timer.stop()
        self.timer.stop()
        super().hideEvent(event)

    def closeEvent(self, event):
        self.poll_timer.stop()
        self.timer.stop()
        super().closeEvent(event)
        self.finished.emit()


class StartupSession:
    def __init__(self, directory, label, theme='system', reduced=False, probe_output=None,
                 quality='balanced', appearance=None, *, language='ko', stages=()):
        from windows_job import WindowsJob

        self.temp = tempfile.TemporaryDirectory(prefix='startup-', dir=directory)
        self.path = Path(self.temp.name) / 'state.json'
        self.reduced = reduced
        self.quality = quality
        self.appearance = normalize_config(appearance)
        self.language = language
        self.stages = tuple(stages)
        self.job = None
        self.process = None
        command = [sys.executable] if getattr(sys, 'frozen', False) else [
            sys.executable, '-B', '-X', 'utf8', str(Path(__file__).resolve())]
        command += ['--startup-overlay48', str(self.path), '--theme', theme]
        if probe_output:
            command += ['--probe-output', str(probe_output)]
        try:
            self.stage(label, step=0 if self.stages else None)
            self.job = WindowsJob(tracking_seconds=600)
            self.process = self.job.start(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                          creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        except Exception:
            self.close()
            raise

    def stage(self, label, done=False, *, step=None):
        candidate = self.path.with_suffix('.tmp')
        state = dict(label=label, done=done, reduced_motion=self.reduced, quality=self.quality,
                     appearance35=self.appearance, language=self.language, stages=self.stages, step=step)
        candidate.write_text(json.dumps(state, ensure_ascii=False), encoding='utf8')
        for attempt in range(4):
            try:
                candidate.replace(self.path)
                break
            except PermissionError:
                if attempt == 3:
                    raise
                time.sleep(.01 * (attempt + 1))

    def finish(self):
        self.stage('', True)
        if self.process:
            try:
                self.process.wait(timeout=3.)
            except subprocess.TimeoutExpired:
                pass
        self.close()

    def close(self):
        try:
            if self.job:
                self.job.close()
                self.job = None
        finally:
            self.temp.cleanup()


def run_overlay(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--startup-overlay48', type=Path, required=True)
    parser.add_argument('--theme', default='system')
    parser.add_argument('--probe-output', type=Path)
    args = parser.parse_args(argv)
    payload = None
    try:
        payload = args.startup_overlay48.read_bytes()
        state = json.loads(payload)
    except (OSError, ValueError):
        state = {}
    if not isinstance(state, dict):
        state = {}
    if state.get('done'):
        return 0

    app = QApplication.instance() or QApplication([])
    app.setQuitOnLastWindowClosed(True)
    language = set_language(state.get('language', 'ko'))
    app.setLayoutDirection(Qt.LayoutDirection.RightToLeft if language == 'ar' else Qt.LayoutDirection.LeftToRight)
    configure_appearance(state.get('appearance35'), refresh=False)
    apply_theme(args.theme)
    app.setFont(app_font())
    overlay = StartupOverlay(args.startup_overlay48)
    overlay.apply_state(state)
    overlay.last_state_bytes = payload
    overlay.finished.connect(app.quit)
    overlay.place(app.primaryScreen().availableGeometry())
    overlay.show()

    if args.probe_output:
        probe_timer = QTimer(overlay)
        probe_timer.setInterval(100)

        def report():
            palette = colors()
            candidate = args.probe_output.with_suffix('.tmp')
            candidate.write_text(json.dumps(dict(
                pid=os.getpid(), paint_count=overlay.bar.paint_count, finishing=overlay.finishing,
                monotonic=time.monotonic(), accent=palette['accent_raw'],
                gradient_mid=palette['gradient_mid'], gradient_end=palette['gradient_end'],
                stage=overlay.bar.step, stage_count=overlay.bar.stage_count, language=language,
                rtl=overlay.layoutDirection() == Qt.LayoutDirection.RightToLeft,
                reduced_motion=overlay.bar.reduced)), encoding='utf8')
            try:
                candidate.replace(args.probe_output)
            except PermissionError:
                pass

        probe_timer.timeout.connect(report)
        probe_timer.start()
    return app.exec()


if __name__ == '__main__':
    sys.exit(run_overlay())
