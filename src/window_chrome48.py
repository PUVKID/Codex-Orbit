"""App-owned window controls, with vector glyphs and native window actions."""
from PySide6.QtCore import QEvent, QObject, QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import (
    QApplication, QFrame, QHBoxLayout, QLabel, QPushButton, QSizeGrip, QSizePolicy,
)
from shiboken6 import isValid

from appearance35 import contrast_ratio
from gradient491 import make_gradient
from i18n import translate_pair as tr
from theme import colors, set_ui_style


class WindowButton(QPushButton):
    def __init__(self, kind, parent):
        super().__init__(parent)
        self.kind = kind
        self.setObjectName('windowClose' if kind == 'close' else 'windowControl')
        self.setFixedSize(44, 44)
        self.setStyleSheet('min-width:44px;max-width:44px;min-height:44px;max-height:44px;padding:0;border:0;')
        self.setCursor(Qt.CursorShape.ArrowCursor)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover)
        self.setAutoDefault(False)

    def enterEvent(self, event):
        super().enterEvent(event)
        self.update()

    def leaveEvent(self, event):
        super().leaveEvent(event)
        self.update()

    def paintEvent(self, event):
        palette = colors()
        painter = QPainter(self)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            rect = QRectF(self.rect()).adjusted(3, 3, -3, -3)
            ink = palette['text'] if self.isEnabled() else palette['disabled']
            background = palette['surface']
            outline = palette['border']
            if self.isEnabled() and (self.underMouse() or self.isDown()):
                if self.kind == 'close':
                    background = palette['error']
                    ink = max(('#000000', '#FFFFFF'), key=lambda color: contrast_ratio(color, background))
                else:
                    background = palette['selected']
                outline = palette['focus']
            painter.setPen(QPen(QColor(outline), 1))
            painter.setBrush(QColor(background))
            painter.drawRoundedRect(rect, 10, 10)

            if self.hasFocus():
                painter.setBrush(Qt.BrushStyle.NoBrush)
                painter.setPen(QPen(QColor(palette['focus']), 2))
                painter.drawRoundedRect(rect.adjusted(-1.5, -1.5, 1.5, 1.5), 11.5, 11.5)

            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(QColor(ink), 1.65, Qt.PenStyle.SolidLine,
                                Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            painter.translate(round(rect.center().x()), round(rect.center().y()))
            if self.kind == 'minimize':
                painter.drawLine(QPointF(-5.5, 3), QPointF(5.5, 3))
            elif self.kind == 'close':
                painter.drawLine(QPointF(-4.5, -4.5), QPointF(4.5, 4.5))
                painter.drawLine(QPointF(4.5, -4.5), QPointF(-4.5, 4.5))
            elif self.kind == 'restore':
                painter.drawLine(QPointF(-2, -5.5), QPointF(5.5, -5.5))
                painter.drawLine(QPointF(5.5, -5.5), QPointF(5.5, 2))
                painter.drawRoundedRect(QRectF(-5.5, -2, 8, 8), 1.2, 1.2)
            else:
                painter.drawRoundedRect(QRectF(-5.5, -5.5, 11, 11), 1.8, 1.8)
        finally:
            painter.end()


class WindowHeader(QFrame):
    def __init__(self, window):
        super().__init__(window)
        self.owner = window
        self.setObjectName('windowHeader')
        row = QHBoxLayout(self)
        row.setContentsMargins(16, 10, 10, 10)
        row.setSpacing(16)
        self.content_layout = QHBoxLayout()
        self.content_layout.setSpacing(12)
        row.addLayout(self.content_layout, 1)
        controls = QHBoxLayout()
        controls.setSpacing(2)
        row.addLayout(controls)

        self.minimize = WindowButton('minimize', self)
        self.maximize = WindowButton('maximize', self)
        self.close_button = WindowButton('close', self)
        for button in (self.minimize, self.maximize, self.close_button):
            controls.addWidget(button)
        self.minimize.clicked.connect(window.showMinimized)
        self.maximize.clicked.connect(self.toggle_maximized)
        self.close_button.clicked.connect(window.close)
        window.installEventFilter(self)
        self.retranslate()

    def paintEvent(self, event):
        palette = colors()
        painter = QPainter(self)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setPen(QPen(QColor(palette['border']), 1))
            painter.setBrush(QColor(palette['surface']))
            painter.drawRoundedRect(QRectF(self.rect()).adjusted(.5, .5, -.5, -.5), 13, 13)
            rail = QRectF(16, 1, 48, 2.5)
            if self.layoutDirection() == Qt.LayoutDirection.RightToLeft:
                rail.moveRight(self.width() - 16)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(make_gradient(rail, palette))
            painter.drawRoundedRect(rail, 1.25, 1.25)
        finally:
            painter.end()

    def retranslate(self):
        restore = self.owner.isMaximized()
        labels = (
            (self.minimize, tr('최소화', 'Minimize')),
            (self.maximize, tr('이전 크기로 복원', 'Restore window') if restore else tr('최대화', 'Maximize')),
            (self.close_button, tr('닫기', 'Close')),
        )
        for button, label in labels:
            button.setToolTip(label)
            button.setAccessibleName(label)
        self.maximize.kind = 'restore' if restore else 'maximize'
        self.maximize.update()

    def toggle_maximized(self):
        if self.owner.isMaximized():
            self.owner.showNormal()
        else:
            self.owner.showMaximized()
        self.retranslate()

    def eventFilter(self, obj, event):
        owner = getattr(self, 'owner', None)
        if owner is None or not isValid(owner):
            return False
        if obj is owner and event.type() == QEvent.Type.WindowStateChange:
            self.retranslate()
        return super().eventFilter(obj, event)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            handle = self.owner.windowHandle()
            if handle is not None and handle.startSystemMove():
                event.accept()
                return
        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.toggle_maximized()
            event.accept()
            return
        super().mouseDoubleClickEvent(event)


class ResizeBoundary(QObject):
    """Keep native edge resizing and a visible size grip on the custom frame."""
    def __init__(self, window):
        super().__init__(window)
        self.window = window
        self.grip = QSizeGrip(window)
        self.grip.setFixedSize(16, 16)
        self.grip.setObjectName('windowSizeGrip')
        self.grip.setAccessibleName(tr('창 크기 조절', 'Resize window'))
        QApplication.instance().installEventFilter(self)

    def eventFilter(self, obj, event):
        window = getattr(self, 'window', None)
        grip = getattr(self, 'grip', None)
        if window is None or grip is None or not isValid(window) or not isValid(grip):
            return False
        if obj is window and event.type() in (
                QEvent.Type.Resize, QEvent.Type.WindowStateChange, QEvent.Type.Show, QEvent.Type.LayoutDirectionChange):
            left = 4 if window.layoutDirection() == Qt.LayoutDirection.RightToLeft else window.width() - 20
            grip.move(left, window.height() - 20)
            grip.setVisible(not window.isMaximized())
            grip.raise_()
        if (event.type() == QEvent.Type.MouseButtonPress and event.button() == Qt.MouseButton.LeftButton
                and hasattr(obj, 'window') and obj.window() is window and not window.isMaximized()):
            point = window.mapFromGlobal(event.globalPosition().toPoint())
            edges = Qt.Edge(0)
            margin = 6
            if point.x() < margin:
                edges |= Qt.Edge.LeftEdge
            elif point.x() >= window.width() - margin:
                edges |= Qt.Edge.RightEdge
            if point.y() < margin:
                edges |= Qt.Edge.TopEdge
            elif point.y() >= window.height() - margin:
                edges |= Qt.Edge.BottomEdge
            handle = window.windowHandle()
            if edges and handle is not None and handle.startSystemResize(edges):
                return True
        return super().eventFilter(obj, event)


class DialogHeader(WindowHeader):
    """Closing retains the dialog's own guards."""
    def __init__(self, window):
        window.setWindowFlag(Qt.WindowType.FramelessWindowHint, True)
        super().__init__(window)
        self.minimize.hide()
        self.maximize.hide()
        self.title = QLabel(window.windowTitle(), self)
        self.title.setTextFormat(Qt.TextFormat.PlainText)
        self.title.setWordWrap(True)
        self.title.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        set_ui_style(self.title, 'font-size:17px;font-weight:700;background:transparent;')
        self.content_layout.addWidget(self.title, 1)
        window.windowTitleChanged.connect(self.title.setText)

    def mouseDoubleClickEvent(self, event):
        QFrame.mouseDoubleClickEvent(self, event)


def install_dialog_chrome(window, layout):
    window.chrome = DialogHeader(window)
    layout.insertWidget(0, window.chrome)
    window.resize_boundary = ResizeBoundary(window)
    return window.chrome
