"""App-owned window controls; no fonts or emoji are needed for the control glyphs."""
from PySide6.QtCore import Qt,QEvent,QObject,QPointF
from PySide6.QtGui import QPainter,QPen,QColor
from PySide6.QtWidgets import QFrame,QHBoxLayout,QPushButton,QSizeGrip,QApplication,QLabel,QSizePolicy
from i18n import translate_pair as tr
from shiboken6 import isValid


class WindowButton(QPushButton):
    def __init__(self,kind,parent):
        super().__init__(parent);self.kind=kind;self.setObjectName('windowClose' if kind=='close' else 'windowControl')
        self.setFixedSize(38,36);self.setCursor(Qt.CursorShape.ArrowCursor)
    def paintEvent(self,event):
        super().paintEvent(event)
        painter=QPainter(self)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            from theme import colors
            pen=QPen(QColor(colors()['text']),1.5);pen.setCapStyle(Qt.PenCapStyle.RoundCap);painter.setPen(pen)
            x=self.width()/2;y=self.height()/2
            if self.kind=='minimize':painter.drawLine(QPointF(x-5,y+3),QPointF(x+5,y+3))
            elif self.kind=='close':
                painter.drawLine(QPointF(x-4,y-4),QPointF(x+4,y+4));painter.drawLine(QPointF(x+4,y-4),QPointF(x-4,y+4))
            elif self.kind=='restore':
                painter.drawLine(QPointF(x-2,y-5),QPointF(x+5,y-5));painter.drawLine(QPointF(x+5,y-5),QPointF(x+5,y+2))
                painter.drawRect(round(x-5),round(y-2),8,8)
            else:painter.drawRect(round(x-5),round(y-5),10,10)
        finally:painter.end()


class WindowHeader(QFrame):
    def __init__(self,window):
        super().__init__(window);self.owner=window;self.setObjectName('windowHeader')
        row=QHBoxLayout(self);row.setContentsMargins(16,10,10,10);row.setSpacing(12)
        self.content_layout=QHBoxLayout();self.content_layout.setSpacing(12);row.addLayout(self.content_layout,1)
        controls=QHBoxLayout();controls.setSpacing(3);row.addLayout(controls)
        self.minimize=WindowButton('minimize',self);self.maximize=WindowButton('maximize',self);self.close_button=WindowButton('close',self)
        for button in (self.minimize,self.maximize,self.close_button):controls.addWidget(button)
        self.minimize.clicked.connect(window.showMinimized);self.maximize.clicked.connect(self.toggle_maximized);self.close_button.clicked.connect(window.close)
        window.installEventFilter(self);self.retranslate()
    def retranslate(self):
        for button,label in ((self.minimize,tr('최소화','Minimize')),(self.maximize,tr('이전 크기로 복원','Restore window') if self.owner.isMaximized() else tr('최대화','Maximize')),(self.close_button,tr('닫기','Close'))):
            button.setToolTip(label);button.setAccessibleName(label)
        self.maximize.kind='restore' if self.owner.isMaximized() else 'maximize';self.maximize.update()
    def toggle_maximized(self):
        self.owner.showNormal() if self.owner.isMaximized() else self.owner.showMaximized()
        self.retranslate()
    def eventFilter(self,obj,event):
        owner=getattr(self,'owner',None)
        if owner is None or not isValid(owner):return False
        if obj is self.owner and event.type()==QEvent.Type.WindowStateChange:self.retranslate()
        return super().eventFilter(obj,event)
    def mousePressEvent(self,event):
        if event.button()==Qt.MouseButton.LeftButton:
            handle=self.owner.windowHandle()
            if handle is not None and handle.startSystemMove():event.accept();return
        super().mousePressEvent(event)
    def mouseDoubleClickEvent(self,event):
        if event.button()==Qt.MouseButton.LeftButton:self.toggle_maximized();event.accept();return
        super().mouseDoubleClickEvent(event)


class ResizeBoundary(QObject):
    """Keep native edge resizing and a visible size grip on the custom frame."""
    def __init__(self,window):
        super().__init__(window);self.window=window;self.grip=QSizeGrip(window);self.grip.setFixedSize(16,16)
        self.grip.setObjectName('windowSizeGrip');self.grip.setAccessibleName(tr('창 크기 조절','Resize window'))
        QApplication.instance().installEventFilter(self)
    def eventFilter(self,obj,event):
        window=getattr(self,'window',None);grip=getattr(self,'grip',None)
        if window is None or grip is None or not isValid(window) or not isValid(grip):return False
        if obj is self.window and event.type() in (QEvent.Type.Resize,QEvent.Type.WindowStateChange,QEvent.Type.Show):
            self.grip.move(self.window.width()-20,self.window.height()-20);self.grip.setVisible(not self.window.isMaximized());self.grip.raise_()
        if event.type()==QEvent.Type.MouseButtonPress and event.button()==Qt.MouseButton.LeftButton and hasattr(obj,'window') and obj.window() is self.window and not self.window.isMaximized():
            point=self.window.mapFromGlobal(event.globalPosition().toPoint());edges=Qt.Edge(0);margin=6
            if point.x()<margin:edges|=Qt.Edge.LeftEdge
            elif point.x()>=self.window.width()-margin:edges|=Qt.Edge.RightEdge
            if point.y()<margin:edges|=Qt.Edge.TopEdge
            elif point.y()>=self.window.height()-margin:edges|=Qt.Edge.BottomEdge
            handle=self.window.windowHandle()
            if edges and handle is not None and handle.startSystemResize(edges):return True
        return super().eventFilter(obj,event)


class DialogHeader(WindowHeader):
    """Shared modal title and close control; closing uses the dialog's own guards."""
    def __init__(self,window):
        window.setWindowFlag(Qt.WindowType.FramelessWindowHint,True)
        super().__init__(window)
        self.minimize.hide();self.maximize.hide()
        self.title=QLabel(window.windowTitle(),self)
        self.title.setTextFormat(Qt.TextFormat.PlainText);self.title.setWordWrap(True)
        self.title.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
        self.content_layout.addWidget(self.title,1)
        window.windowTitleChanged.connect(self.title.setText)

    def mouseDoubleClickEvent(self,event):
        QFrame.mouseDoubleClickEvent(self,event)


def install_dialog_chrome(window,layout):
    window.chrome=DialogHeader(window)
    layout.insertWidget(0,window.chrome)
    window.resize_boundary=ResizeBoundary(window)
    return window.chrome
