"""App-owned startup indicator, animated independently of GUI construction."""
import json,os,sys,tempfile,time,subprocess,math
from pathlib import Path
from PySide6.QtCore import Qt,QTimer,QRectF,QPropertyAnimation,QEasingCurve,Signal
from PySide6.QtGui import QPainter,QColor,QLinearGradient,QFont
from PySide6.QtWidgets import QApplication,QWidget,QVBoxLayout,QHBoxLayout,QLabel
from typography import app_font
from motion_widgets48 import MotionLogo
from theme import colors,apply_theme,set_ui_style,configure_appearance
from appearance35 import normalize_config
from motion_timing48 import frame_interval

class LoadingBar(QWidget):
    def __init__(self,parent=None):
        super().__init__(parent);self.setFixedHeight(12);self.started=time.monotonic()
        self.complete=False;self.reduced=False;self.paint_count=0
    def paintEvent(self,event):
        self.paint_count+=1
        p=QPainter(self)
        try:
            p.setRenderHint(QPainter.RenderHint.Antialiasing);p.setPen(Qt.PenStyle.NoPen)
            rect=QRectF(self.rect());p.setBrush(QColor(colors()['track']));p.drawRoundedRect(rect,6,6)
            if self.complete:segment=rect
            elif self.reduced:return
            else:
                phase=(time.monotonic()-self.started)%2.4/2.4
                eased=.5-.5*math.cos(phase*2*math.pi)
                segment=QRectF(eased*self.width()*.65,0,self.width()*.35,self.height())
            from gradient491 import make_gradient
            gradient=make_gradient(rect,colors(),0 if self.reduced else (time.monotonic()-self.started)/8)
            p.setBrush(gradient);p.drawRoundedRect(segment,6,6)
        finally:p.end()

class StartupOverlay(QWidget):
    finished=Signal()
    def __init__(self,state_path=None,parent=None):
        super().__init__(parent,Qt.WindowType.Tool|Qt.WindowType.FramelessWindowHint|Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setFixedWidth(320);self.path=Path(state_path) if state_path else None
        self.last_poll=0.;self.finishing=False
        box=QVBoxLayout(self);box.setContentsMargins(18,16,18,16);box.setSpacing(10)
        heading=QHBoxLayout();heading.setSpacing(10);self.logo=MotionLogo(40);heading.addWidget(self.logo)
        text=QVBoxLayout();brand=QLabel('Codex Orbit');brand.setFont(app_font(21,QFont.Weight.Bold));text.addWidget(brand)
        self.status=QLabel();self.status.setWordWrap(True);self.status.setFont(app_font(15,QFont.Weight.Bold));text.addWidget(self.status)
        set_ui_style(brand,'font-size:17px;font-weight:700;background:transparent;')
        set_ui_style(self.status,'font-size:12px;font-weight:700;background:transparent;')
        heading.addLayout(text,1);box.addLayout(heading);self.bar=LoadingBar();box.addWidget(self.bar)
        self.timer=QTimer(self);self.timer.setTimerType(Qt.TimerType.PreciseTimer);self.timer.setInterval(frame_interval('balanced'));self.timer.timeout.connect(self.tick)
        self.fade=QPropertyAnimation(self,b'windowOpacity',self);self.fade.setDuration(420)
        self.fade.setEasingCurve(QEasingCurve.Type.InOutCubic);self.fade.finished.connect(self.close)
    def paintEvent(self,event):
        p=QPainter(self)
        try:
            p.setRenderHint(QPainter.RenderHint.Antialiasing)
            gradient=QLinearGradient(0,0,self.width(),self.height())
            gradient.setColorAt(0,QColor(colors()['raised']));gradient.setColorAt(1,QColor(colors()['bg']))
            p.setBrush(gradient);p.setPen(QColor(colors()['border']))
            p.drawRoundedRect(QRectF(self.rect()).adjusted(1,1,-1,-1),18,18)
        finally:p.end()
    def place(self,available):
        self.adjustSize();self.move(available.right()-self.width()-18,available.bottom()-self.height()-18)
    def apply_state(self,value):
        if not isinstance(value,dict):return
        self.status.setText(str(value.get('label',''))[:200])
        reduced=bool(value.get('reduced_motion'));self.logo.set_reduced_motion(reduced);self.bar.reduced=reduced
        quality=value.get('quality','balanced');self.logo.set_quality(quality)
        interval=150 if reduced else frame_interval(quality)
        if self.timer.interval()!=interval:self.timer.setInterval(interval)
        if value.get('done') and not self.finishing:
            self.finishing=True;self.bar.complete=True
            if reduced:self.close()
            else:self.fade.setStartValue(1.);self.fade.setEndValue(0.);self.fade.start()
    def tick(self):
        self.bar.update()
        if self.path and time.monotonic()-self.last_poll>.15:
            self.last_poll=time.monotonic()
            try:self.apply_state(json.loads(self.path.read_bytes()))
            except (OSError,ValueError):pass
    def showEvent(self,event):super().showEvent(event);self.timer.start()
    def closeEvent(self,event):
        self.timer.stop();self.logo.timer.stop();super().closeEvent(event);self.finished.emit()

class StartupSession:
    def __init__(self,directory,label,theme='system',reduced=False,probe_output=None,quality='balanced',appearance=None):
        from windows_job import WindowsJob
        self.temp=tempfile.TemporaryDirectory(prefix='startup-',dir=directory)
        self.path=Path(self.temp.name)/'state.json';self.reduced=reduced;self.quality=quality;self.job=None;self.process=None
        self.appearance=normalize_config(appearance)
        self.stage(label)
        command=([sys.executable] if getattr(sys,'frozen',False) else
            [sys.executable,'-B','-X','utf8',str(Path(__file__).resolve())])
        command+=['--startup-overlay48',str(self.path),'--theme',theme]
        if probe_output:command+=['--probe-output',str(probe_output)]
        try:
            self.job=WindowsJob(tracking_seconds=600)
            self.process=self.job.start(command,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,
                creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        except Exception:self.close();raise
    def stage(self,label,done=False):
        candidate=self.path.with_suffix('.tmp')
        candidate.write_text(json.dumps({'label':label,'done':done,'reduced_motion':self.reduced,'quality':self.quality,'appearance35':self.appearance},ensure_ascii=False),encoding='utf8')
        for attempt in range(4):
            try:candidate.replace(self.path);break
            except PermissionError:
                if attempt==3:raise
                time.sleep(.01*(attempt+1))
    def finish(self):
        self.stage('',True)
        if self.process:
            try:self.process.wait(timeout=3.)
            except subprocess.TimeoutExpired:pass
        self.close()
    def close(self):
        try:
            if self.job:self.job.close();self.job=None
        finally:self.temp.cleanup()

def run_overlay(argv=None):
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--startup-overlay48',type=Path,required=True)
    parser.add_argument('--theme',default='system');parser.add_argument('--probe-output',type=Path);args=parser.parse_args(argv)
    try:
        state=json.loads(args.startup_overlay48.read_bytes())
        if state.get('done'):return 0
    except (OSError,ValueError):state={}
    app=QApplication.instance() or QApplication([]);app.setQuitOnLastWindowClosed(True)
    configure_appearance(state.get('appearance35'),refresh=False)
    apply_theme(args.theme);app.setFont(app_font())
    overlay=StartupOverlay(args.startup_overlay48);overlay.tick()
    overlay.finished.connect(app.quit)
    overlay.place(app.primaryScreen().availableGeometry());overlay.show()
    if args.probe_output:
        probe_timer=QTimer(overlay);probe_timer.setInterval(100)
        def report():
            candidate=args.probe_output.with_suffix('.tmp')
            candidate.write_text(json.dumps({'pid':os.getpid(),'paint_count':overlay.bar.paint_count,
                'finishing':overlay.finishing,'monotonic':time.monotonic(),
                'accent':colors()['accent_raw'],'gradient_mid':colors()['gradient_mid'],
                'gradient_end':colors()['gradient_end']}),encoding='utf8')
            try:candidate.replace(args.probe_output)
            except PermissionError:pass
        probe_timer.timeout.connect(report);probe_timer.start()
    return app.exec()

if __name__=='__main__':sys.exit(run_overlay())
