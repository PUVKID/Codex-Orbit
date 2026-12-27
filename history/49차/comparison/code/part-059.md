# Full comparison

[Index](README.md) · [Previous](part-058.md) · [Next](part-060.md)

```diff
             layout = desktop_widget_layout(width, height, title,
-                                           weather_text is not None, location_text is not None,text_scale=text_scale,weather_extras=weather_extras,clock_text=clock_text,weather_text=weather_text,fraction=fraction,state=state,calendar_date=design.date.strftime('%Y/%m/%d'))
+                                           weather_text is not None, location_text is not None,text_scale=text_scale,weather_extras=weather_extras,clock_text=clock_text,weather_text=weather_text,fraction=fraction,state=state,calendar_date=design.date.strftime('%Y/%m/%d'),weather_metrics=weather_metrics,location_text=location_text)
             image = QImage(math.ceil(width*dpr), math.ceil(height*dpr),
                            QImage.Format.Format_ARGB32_Premultiplied)
             image.setDevicePixelRatio(dpr)
--- before/src/waterworks_cutaways46.py
+++ after/src/waterworks_cutaways46.py
@@ -0,0 +1,46 @@
+"""Open actual vessel walls; do not cover the interior with a black solid box."""
+import math
+import numpy as np
+import decade_objects_b09_46 as B
+from decade_objects_b08_46 import _command,_pose,_linear,_face
+from decade_objects_b02_46 import _Builder
+KEYS={'stilling_well_gauge','packed_tower_aerator','pressure_sand_filter','activated_carbon_adsorber','rotating_biological_contactor','reverse_osmosis_spiral_element','cup_current_meter'}
+COLORS={k:B.COLORS[k] for k in KEYS}
+def sector(b,profile,c):
+    # A genuine missing 120-degree sector, including exposed wall thickness.
+    angles=np.linspace(math.pi*.84,math.pi*2.16,41)
+    for lo,hi in zip(profile,profile[1:]):
+        for u,v in zip(angles,angles[1:]):
+            points=[(lo[0]*math.cos(u),lo[1],lo[0]*math.sin(u)),(lo[0]*math.cos(v),lo[1],lo[0]*math.sin(v)),(hi[0]*math.cos(v),hi[1],hi[0]*math.sin(v)),(hi[0]*math.cos(u),hi[1],hi[0]*math.sin(u))]
+            points=list(dict.fromkeys(points))
+            if len(points)>=3:_face(b,points,c)
+    for t in (angles[0],angles[-1]):
+        _face(b,[(r*math.cos(t),y,r*math.sin(t)) for r,y in profile[:-1]],c)
+def geometry(spec,color,base_parts=None):
+    n,t,a,s,m,pose,feature,recipe=B.DATA[spec.key];b=_Builder(_linear(a))
+    b.colors.update(a=_linear(a),s=_linear(s),m=_linear(m),d=_linear('263239'),w=_linear('E7DFC9'),r=_linear('C95F41'),g=_linear('D5AD50'),b=_linear('4AA6B9'),v=_linear('7CA28C'),t=_linear('80634F'))
+    commands=recipe.split(';');key=spec.key
+    profiles={'stilling_well_gauge':[(20,-39),(23,-39),(23,27),(20,27),(20,-39)],'packed_tower_aerator':[(21,-35.5),(24,-35.5),(24,39.5),(21,39.5),(21,-35.5)],'activated_carbon_adsorber':[(18,-35),(21,-35),(21,35),(18,35),(18,-35)],'pressure_sand_filter':[(0,-36),(15,-33),(23,-23),(23,23),(15,34),(0,37),(0,34),(13,31),(20,21),(20,-21),(13,-30),(0,-33),(0,-36)]}
+    for idx,cmd in enumerate(commands):
+        if key in profiles and idx==0:
+            sector(b,profiles[key],'a');continue
+        if key in profiles and idx==1 and cmd.startswith('B '):continue
+        if key=='rotating_biological_contactor' and cmd.startswith('O '):
+            p=tuple(map(float,cmd.split()[1].split(',')));start=len(b.parts);b.C((0,0,0),23,2.2,'a');_pose(b,start,0,0,math.pi/2)
+            for mesh,*_ in b.parts[start:]:mesh[0][:,:3]+=p
+            continue
+        if key=='reverse_osmosis_spiral_element' and idx in (1,2,3):
+            if idx==1:
+                angles=np.linspace(0,math.tau*3.4,160)
+                for j,(u,v) in enumerate(zip(angles,angles[1:])):
+                    ru=6+u*.86;rv=6+v*.86
+                    _face(b,[(ru*math.cos(u),-25,ru*math.sin(u)),(rv*math.cos(v),-25,rv*math.sin(v)),(rv*math.cos(v),25,rv*math.sin(v)),(ru*math.cos(u),25,ru*math.sin(u))],'a' if j//46%2==0 else 's')
+            continue
+        if key=='cup_current_meter' and cmd.startswith('E '):continue
+        _command(b,cmd)
+    if key=='cup_current_meter':
+        profile=[(8*math.sin(t),-5*math.cos(t)) for t in np.linspace(0,math.pi/2,12)]
+        profile += [(7*math.sin(t),-4*math.cos(t)+.3) for t in np.linspace(math.pi/2,0,12)]
+        for p in [(-24,-6,0),(12,-6,21),(12,-6,-21)]:b.L(p,profile,'a')
+    _pose(b,0,*pose)
+    return [(mesh,c,.72 if tuple(c)==b.colors['m'] else .02,.26 if tuple(c)==b.colors['m'] else .66) for mesh,c,_,__ in b.parts]
--- before/src/weather.py
+++ after/src/weather.py
@@ -5,6 +5,7 @@
 import ipaddress
 import re
 import time
+import unicodedata
 from datetime import datetime, timedelta, timezone
 from collections import OrderedDict
 from urllib.parse import urlencode
@@ -81,6 +82,12 @@
                        ' metropolitan city', ' province', ' special city', '-do', '-si'):
             key = key.removesuffix(suffix)
         return _KOREAN_REGIONS.get(key, key)
+    if code == 'FR':
+        # GeoNames' English admin1 adds "Region" (e.g. Île-de-France Region),
+        # while location providers can omit that type word and Latin accents.
+        # Keep this country-scoped; never merge arbitrary nearby regions.
+        key = ''.join(character for character in unicodedata.normalize('NFD',key)
+                      if not unicodedata.combining(character)).removesuffix(' region')
     return key
 
 
@@ -464,8 +471,9 @@
     changed = Signal(dict)
     LIMIT = 65536
     TIMEOUT_MS = 8000
-    INTERVAL_MS = 60000
-    LOCATION_INTERVAL_SECONDS = 300
+    INTERVAL_MS = 1000
+    WEATHER_REQUEST_SECONDS = 15
+    LOCATION_INTERVAL_SECONDS = 120
 
     def __init__(self, parent=None, language='ko', location_override=None, auto_correction=None):
         super().__init__(parent)
@@ -478,9 +486,9 @@
         self.manager = QNetworkAccessManager(self)
         self.poll_timer = QTimer(self)
         self.poll_timer.setInterval(self.INTERVAL_MS)
-        self.poll_timer.timeout.connect(self.refresh)
+        self.poll_timer.timeout.connect(self._tick)
         self.age_timer = QTimer(self)
-        self.age_timer.setInterval(10000)
+        self.age_timer.setInterval(1000)
         self.age_timer.timeout.connect(self._check_age)
         self.deadline = QTimer(self)
         self.deadline.setSingleShot(True)
@@ -492,6 +500,8 @@
         self.closed = False
         self.last_success = None
         self.source_age_at_success = None
+        self._next_refresh_at = 0.0
+        self._retry_until = 0.0
         self._region = ''
         self._region_original = ''
         self._region_source = 'ipwho.is · 원문'
@@ -603,8 +613,9 @@
         self.refresh()
 
     def refresh(self):
-        if self.closed or self.reply is not None:
+        if self.closed or self.reply is not None or time.monotonic()<self._retry_until:
             return False
+        self._next_refresh_at=time.monotonic()+self.WEATHER_REQUEST_SECONDS
         self._publish(busy=True, status='기온 조회 중')
         self._generation += 1
         if self.location_override is not None:
@@ -619,7 +630,15 @@
         self._get('https://ipwho.is/', self._guard(self._location_done))
         return True
 
+    def _tick(self):
+        """Check once per second without exceeding the public provider budgets."""
+        if not self.closed and time.monotonic()>=self._next_refresh_at:
+            self.refresh()
+
     def _get(self, url, callback):
+        if self.closed or time.monotonic()<self._retry_until:
+            self._request_failed('요청 한도로 대기 중 · 잠시 후 자동 재시도')
+            return False
         request = QNetworkRequest(QUrl(url))
         request.setAttribute(QNetworkRequest.Attribute.RedirectPolicyAttribute,
                              QNetworkRequest.RedirectPolicy.ManualRedirectPolicy)
@@ -641,6 +660,14 @@
             return
         self.deadline.stop()
         self.reply = None
+        if reply.attribute(QNetworkRequest.Attribute.HttpStatusCodeAttribute)==429:
+            try:delay=max(15,min(86400,int(bytes(reply.rawHeader(b'Retry-After')).decode('ascii'))))
+            except (ValueError,UnicodeError):delay=300
+            self._retry_until=max(self._retry_until,time.monotonic()+delay)
+            self._next_refresh_at=max(self._next_refresh_at,self._retry_until)
+            reply.deleteLater()
+            self._request_failed('요청 한도로 대기 중 · 잠시 후 자동 재시도')
+            return
         if reply.error() != QNetworkReply.NetworkError.NoError:
             reply.deleteLater()
             self._request_failed('위치 또는 기온 네트워크 조회 실패')
@@ -666,7 +693,7 @@
         if self.closed:
             return
         if data.get('success') is not True:
-            self._publish(busy=False, stale=True, status='네트워크 위치를 확인할 수 없습니다')
+            self._request_failed('네트워크 위치를 확인할 수 없습니다')
             return
         latitude, longitude = data.get('latitude'), data.get('longitude')
         if not self._valid_number(latitude, -90, 90) or not self._valid_number(longitude, -180, 180):
@@ -746,6 +773,17 @@
         if self.closed or self._location is None:
             return
         selected = _selected_geocoded_region(self._location, data)
+        if (selected is None and self.language != 'en' and self._location.get('city', '').isascii()
+                and isinstance(data, dict) and isinstance(data.get('results'), list)
+                and len(data['results']) <= 10):
+            # A translated administration name cannot equal the English IP label.
+            # This is only a private candidate: _identity_done must corroborate
+            # its city AND administration IDs against the original English region.
+            candidates = [row for row in data['results'] if isinstance(row, dict)
+                          and type(row.get('id')) is int and row['id'] > 0
+                          and type(row.get('admin1_id')) is int and row['admin1_id'] > 0
+                          and isinstance(row.get('admin1'), str) and not row['admin1'].isascii()]
+            selected = _selected_geocoded_region(dict(self._location, region=''),dict(results=candidates))
         self._stage = ''
         if selected:
             ref = select_geocoded_city_ref(self._location, data)
@@ -795,7 +833,11 @@
             self._publish(busy=False, region_source='ipwho.is · 지역 번역 실패 · 원문 보존')
         else:
             self._stage = ''
-            self._publish(busy=False, stale=True, status=message)
+            # One failed refresh does not invalidate a recent valid observation.
+            # Its original receipt/source clocks still expire in _check_age.
+            self._check_age()
+            recent=(self.last_success is not None and self.snapshot.get('stale') is False)
+            self._publish(busy=False, stale=not recent, status=message)
 
     def _weather_done(self, data):
         if self.closed:
--- before/src/window_chrome48.py
+++ after/src/window_chrome48.py
@@ -0,0 +1,104 @@
+"""App-owned window controls; no fonts or emoji are needed for the control glyphs."""
+from PySide6.QtCore import Qt,QEvent,QObject,QPointF
+from PySide6.QtGui import QPainter,QPen,QColor
+from PySide6.QtWidgets import QFrame,QHBoxLayout,QPushButton,QSizeGrip,QApplication,QLabel,QSizePolicy
+from i18n import translate_pair as tr
+from shiboken6 import isValid
+
+
+class WindowButton(QPushButton):
+    def __init__(self,kind,parent):
+        super().__init__(parent);self.kind=kind;self.setObjectName('windowClose' if kind=='close' else 'windowControl')
+        self.setFixedSize(38,36);self.setCursor(Qt.CursorShape.ArrowCursor)
+    def paintEvent(self,event):
+        super().paintEvent(event)
+        painter=QPainter(self)
+        try:
+            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
+            pen=QPen(QColor('#E5EDF6'),1.5);pen.setCapStyle(Qt.PenCapStyle.RoundCap);painter.setPen(pen)
+            x=self.width()/2;y=self.height()/2
+            if self.kind=='minimize':painter.drawLine(QPointF(x-5,y+3),QPointF(x+5,y+3))
+            elif self.kind=='close':
+                painter.drawLine(QPointF(x-4,y-4),QPointF(x+4,y+4));painter.drawLine(QPointF(x+4,y-4),QPointF(x-4,y+4))
+            elif self.kind=='restore':
+                painter.drawLine(QPointF(x-2,y-5),QPointF(x+5,y-5));painter.drawLine(QPointF(x+5,y-5),QPointF(x+5,y+2))
+                painter.drawRect(round(x-5),round(y-2),8,8)
+            else:painter.drawRect(round(x-5),round(y-5),10,10)
+        finally:painter.end()
+
+
+class WindowHeader(QFrame):
+    def __init__(self,window):
+        super().__init__(window);self.owner=window;self.setObjectName('windowHeader')
+        row=QHBoxLayout(self);row.setContentsMargins(16,10,10,10);row.setSpacing(12)
+        self.content_layout=QHBoxLayout();self.content_layout.setSpacing(12);row.addLayout(self.content_layout,1)
+        controls=QHBoxLayout();controls.setSpacing(3);row.addLayout(controls)
+        self.minimize=WindowButton('minimize',self);self.maximize=WindowButton('maximize',self);self.close_button=WindowButton('close',self)
+        for button in (self.minimize,self.maximize,self.close_button):controls.addWidget(button)
+        self.minimize.clicked.connect(window.showMinimized);self.maximize.clicked.connect(self.toggle_maximized);self.close_button.clicked.connect(window.close)
+        window.installEventFilter(self);self.retranslate()
+    def retranslate(self):
+        for button,label in ((self.minimize,tr('최소화','Minimize')),(self.maximize,tr('이전 크기로 복원','Restore window') if self.owner.isMaximized() else tr('최대화','Maximize')),(self.close_button,tr('닫기','Close'))):
+            button.setToolTip(label);button.setAccessibleName(label)
+        self.maximize.kind='restore' if self.owner.isMaximized() else 'maximize';self.maximize.update()
+    def toggle_maximized(self):
+        self.owner.showNormal() if self.owner.isMaximized() else self.owner.showMaximized()
+        self.retranslate()
+    def eventFilter(self,obj,event):
+        owner=getattr(self,'owner',None)
+        if owner is None or not isValid(owner):return False
+        if obj is self.owner and event.type()==QEvent.Type.WindowStateChange:self.retranslate()
+        return super().eventFilter(obj,event)
+    def mousePressEvent(self,event):
+        if event.button()==Qt.MouseButton.LeftButton:
+            handle=self.owner.windowHandle()
+            if handle is not None and handle.startSystemMove():event.accept();return
+        super().mousePressEvent(event)
+    def mouseDoubleClickEvent(self,event):
+        if event.button()==Qt.MouseButton.LeftButton:self.toggle_maximized();event.accept();return
+        super().mouseDoubleClickEvent(event)
+
+
+class ResizeBoundary(QObject):
+    """Keep native edge resizing and a visible size grip on the custom frame."""
+    def __init__(self,window):
+        super().__init__(window);self.window=window;self.grip=QSizeGrip(window);self.grip.setFixedSize(16,16)
+        self.grip.setObjectName('windowSizeGrip');self.grip.setAccessibleName(tr('창 크기 조절','Resize window'))
+        QApplication.instance().installEventFilter(self)
+    def eventFilter(self,obj,event):
+        window=getattr(self,'window',None);grip=getattr(self,'grip',None)
+        if window is None or grip is None or not isValid(window) or not isValid(grip):return False
+        if obj is self.window and event.type() in (QEvent.Type.Resize,QEvent.Type.WindowStateChange,QEvent.Type.Show):
+            self.grip.move(self.window.width()-20,self.window.height()-20);self.grip.setVisible(not self.window.isMaximized());self.grip.raise_()
+        if event.type()==QEvent.Type.MouseButtonPress and event.button()==Qt.MouseButton.LeftButton and hasattr(obj,'window') and obj.window() is self.window and not self.window.isMaximized():
+            point=self.window.mapFromGlobal(event.globalPosition().toPoint());edges=Qt.Edge(0);margin=6
+            if point.x()<margin:edges|=Qt.Edge.LeftEdge
+            elif point.x()>=self.window.width()-margin:edges|=Qt.Edge.RightEdge
+            if point.y()<margin:edges|=Qt.Edge.TopEdge
+            elif point.y()>=self.window.height()-margin:edges|=Qt.Edge.BottomEdge
+            handle=self.window.windowHandle()
+            if edges and handle is not None and handle.startSystemResize(edges):return True
+        return super().eventFilter(obj,event)
+
+
+class DialogHeader(WindowHeader):
+    """Shared modal title and close control; closing uses the dialog's own guards."""
+    def __init__(self,window):
+        window.setWindowFlag(Qt.WindowType.FramelessWindowHint,True)
+        super().__init__(window)
+        self.minimize.hide();self.maximize.hide()
+        self.title=QLabel(window.windowTitle(),self)
+        self.title.setTextFormat(Qt.TextFormat.PlainText);self.title.setWordWrap(True)
+        self.title.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
+        self.content_layout.addWidget(self.title,1)
+        window.windowTitleChanged.connect(self.title.setText)
+
+    def mouseDoubleClickEvent(self,event):
+        QFrame.mouseDoubleClickEvent(self,event)
+
+
+def install_dialog_chrome(window,layout):
+    window.chrome=DialogHeader(window)
+    layout.insertWidget(0,window.chrome)
+    window.resize_boundary=ResizeBoundary(window)
+    return window.chrome
--- before/src/windows_job.py
+++ after/src/windows_job.py
@@ -1,323 +1,326 @@
-"""스모크에서 직접 만든 프로세스를 실행 전부터 전용 Windows Job에 묶습니다.
-
-공식 근거:
-https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects
-https://learn.microsoft.com/en-us/windows/win32/toolhelp/traversing-the-thread-list
-https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-resumethread
-https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_accounting_information
-https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess
-https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_process_id_list
-https://learn.microsoft.com/en-us/windows/win32/api/jobapi/nf-jobapi-isprocessinjob
-"""
-import ctypes
-from ctypes import wintypes
-import math
-import os
-import subprocess
-import time
-import threading
-
-
-class _BasicLimit(ctypes.Structure):
-    _fields_ = [('PerProcessUserTimeLimit', ctypes.c_longlong), ('PerJobUserTimeLimit', ctypes.c_longlong),
-                ('LimitFlags', wintypes.DWORD), ('MinimumWorkingSetSize', ctypes.c_size_t),
-                ('MaximumWorkingSetSize', ctypes.c_size_t), ('ActiveProcessLimit', wintypes.DWORD),
-                ('Affinity', ctypes.c_size_t), ('PriorityClass', wintypes.DWORD), ('SchedulingClass', wintypes.DWORD)]
-
-
-class _IoCounters(ctypes.Structure):
-    _fields_ = [(name, ctypes.c_ulonglong) for name in ('ReadOperationCount', 'WriteOperationCount',
-                'OtherOperationCount', 'ReadTransferCount', 'WriteTransferCount', 'OtherTransferCount')]
-
-
-class _ExtendedLimit(ctypes.Structure):
-    _fields_ = [('BasicLimitInformation', _BasicLimit), ('IoInfo', _IoCounters),
-                ('ProcessMemoryLimit', ctypes.c_size_t), ('JobMemoryLimit', ctypes.c_size_t),
-                ('PeakProcessMemoryUsed', ctypes.c_size_t), ('PeakJobMemoryUsed', ctypes.c_size_t)]
-
-
-class _Accounting(ctypes.Structure):
-    _fields_ = [(name, ctypes.c_longlong) for name in ('TotalUserTime', 'TotalKernelTime',
-                'ThisPeriodTotalUserTime', 'ThisPeriodTotalKernelTime')] + [
-                (name, wintypes.DWORD) for name in ('TotalPageFaultCount', 'TotalProcesses',
-                                                   'ActiveProcesses', 'TotalTerminatedProcesses')]
-
-
-class _ThreadEntry(ctypes.Structure):
-    _fields_ = [('dwSize', wintypes.DWORD), ('cntUsage', wintypes.DWORD), ('th32ThreadID', wintypes.DWORD),
-                ('th32OwnerProcessID', wintypes.DWORD), ('tpBasePri', wintypes.LONG),
-                ('tpDeltaPri', wintypes.LONG), ('dwFlags', wintypes.DWORD)]
-
-
-def _require(result, description):
-    if not result:
-        error = ctypes.WinError(ctypes.get_last_error())
-        error.add_note(description)
-        raise error
-    return result
-
-
-class WindowsJob:
-    """이 객체가 만든 root와 자동 상속된 후손만 관리하며 재사용하지 않습니다."""
-    def __init__(self):
-        if os.name != 'nt':
-            raise OSError('소유 프로세스 Job 검사는 Windows에서만 지원합니다.')
-        self.kernel = ctypes.WinDLL('kernel32', use_last_error=True)
-        signatures = {
-            'CreateJobObjectW': ((ctypes.c_void_p, wintypes.LPCWSTR), ctypes.c_void_p),
-            'SetInformationJobObject': ((ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD), wintypes.BOOL),
-            'AssignProcessToJobObject': ((ctypes.c_void_p, ctypes.c_void_p), wintypes.BOOL),
-            'TerminateJobObject': ((ctypes.c_void_p, wintypes.UINT), wintypes.BOOL),
-            'QueryInformationJobObject': ((ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p,
-                                           wintypes.DWORD, ctypes.c_void_p), wintypes.BOOL),
-            'OpenProcess': ((wintypes.DWORD, wintypes.BOOL, wintypes.DWORD), ctypes.c_void_p),
-            'CreateToolhelp32Snapshot': ((wintypes.DWORD, wintypes.DWORD), ctypes.c_void_p),
-            'Thread32First': ((ctypes.c_void_p, ctypes.POINTER(_ThreadEntry)), wintypes.BOOL),
-            'Thread32Next': ((ctypes.c_void_p, ctypes.POINTER(_ThreadEntry)), wintypes.BOOL),
-            'OpenThread': ((wintypes.DWORD, wintypes.BOOL, wintypes.DWORD), ctypes.c_void_p),
-            'GetProcessIdOfThread': ((ctypes.c_void_p,), wintypes.DWORD),
-            'ResumeThread': ((ctypes.c_void_p,), wintypes.DWORD),
-            'CloseHandle': ((ctypes.c_void_p,), wintypes.BOOL),
-            'IsProcessInJob': ((ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(wintypes.BOOL)), wintypes.BOOL),
-            'GetProcessTimes': ((ctypes.c_void_p,) + (ctypes.POINTER(wintypes.FILETIME),) * 4, wintypes.BOOL),
-            'WaitForSingleObject': ((ctypes.c_void_p, wintypes.DWORD), wintypes.DWORD),
-        }
-        for name, (arguments, result) in signatures.items():
-            function = getattr(self.kernel, name)
-            function.argtypes, function.restype = arguments, result
-        self.process = None
-        self._assigned = False
-        self._cleanup_started = False
-        self._finished = False
-        self._members = {}
-        self._tracking_stop = threading.Event()
-        self._tracker = None
-        self._tracking_error = None
-        self._resource_lock = threading.Lock()
-        self._tracker_done = False
-        self._deferred_close = False
-        self.handle = _require(self.kernel.CreateJobObjectW(None, None), '스모크 전용 Job 생성 실패')
-        try:
-            limits = _ExtendedLimit()
-            # breakaway를 허용하지 않고 마지막 Job 핸들이 닫혀도 정확한 소유 후손을 정리합니다.
-            limits.BasicLimitInformation.LimitFlags = 0x00002000
-            _require(self.kernel.SetInformationJobObject(self.handle, 9, ctypes.byref(limits), ctypes.sizeof(limits)),
-                     '스모크 Job 종료 경계 설정 실패')
-        except BaseException:
-            self.kernel.CloseHandle(self.handle)
-            self.handle = None
-            raise
-
-    def __enter__(self):
-        return self
-
-    def __exit__(self, *_):
-        self.close()
-
-    def _assign_process(self, process):
-        # Popen이 생성해 보유 중인 정확한 PID만 엽니다. 다른 앱을 검색하거나 연결하지 않습니다.
-        handle = _require(self.kernel.OpenProcess(0x00100101, False, process.pid), '생성 root 핸들 확인 실패')
-        try:
-            _require(self.kernel.AssignProcessToJobObject(self.handle, handle), '스모크 root의 Job 연결 실패')
-        finally:
-            _require(self.kernel.CloseHandle(handle), '생성 root 핸들 회수 실패')
-
-    def _resume_process(self, process):
-        snapshot = self.kernel.CreateToolhelp32Snapshot(0x00000004, 0)
-        if snapshot == ctypes.c_void_p(-1).value:
-            _require(False, '초기 스레드 목록 확인 실패')
-        threads = []
-        try:
-            entry = _ThreadEntry()
-            entry.dwSize = ctypes.sizeof(entry)
-            _require(self.kernel.Thread32First(snapshot, ctypes.byref(entry)), '초기 스레드 목록이 없습니다.')
-            while True:
-                if entry.th32OwnerProcessID == process.pid:
-                    threads.append(entry.th32ThreadID)
-                if not self.kernel.Thread32Next(snapshot, ctypes.byref(entry)):
-                    if ctypes.get_last_error() != 18:
-                        _require(False, '초기 스레드 목록 순회 실패')
-                    break
-        finally:
-            _require(self.kernel.CloseHandle(snapshot), '스레드 목록 핸들 회수 실패')
-        if len(threads) != 1:
-            raise OSError('일시 정지한 root의 초기 스레드를 하나로 확인하지 못해 실행하지 않았습니다.')
-        thread = _require(self.kernel.OpenThread(0x00000802, False, threads[0]), '생성 초기 스레드 핸들 확인 실패')
-        try:
-            if self.kernel.GetProcessIdOfThread(thread) != process.pid:
-                raise OSError('초기 스레드 소유 PID가 달라 재개하지 않았습니다.')
-            previous = self.kernel.ResumeThread(thread)
-            if previous == 0xFFFFFFFF:
-                _require(False, '생성 초기 스레드 재개 실패')
-            if previous != 1:
-                raise OSError('생성 초기 스레드의 정지 횟수가 예상과 달라 종료합니다.')
-        finally:
-            _require(self.kernel.CloseHandle(thread), '생성 초기 스레드 핸들 회수 실패')
-
-    def start(self, argv, **kwargs):
-        if self.process is not None or not self.handle or self._cleanup_started:
-            raise OSError('소유 Job은 한 번만 실행할 수 있습니다.')
-        flags = kwargs.pop('creationflags', 0)
-        if flags & 0x01000000:
-            raise OSError('상위 Job의 보안 경계를 우회하는 실행은 허용하지 않습니다.')
-        # 사용자 코드가 후손을 만들기 전에 반드시 Job 연결을 마칩니다.
-        self.process = subprocess.Popen(argv, creationflags=flags | 0x00000004, **kwargs)
-        self._assign_process(self.process)
-        self._assigned = True
-        # root를 실행하기 전에 정확한 핸들을 확보하고 이 Job에만 속한 추적을 시작합니다.
-        self._capture_members()
-        self._tracker = threading.Thread(target=self._track_members, name='OrbitSmokeJob', daemon=False)
-        self._tracker.start()
-        self._resume_process(self.process)
-        return self.process
-
-    def _accounting(self):
-        value = _Accounting()
-        _require(self.kernel.QueryInformationJobObject(self.handle, 1, ctypes.byref(value),
-                                                      ctypes.sizeof(value), None), '소유 후손 종료 확인 실패')
-        return value
-
-    def _active_processes(self):
-        return self._accounting().ActiveProcesses
-
-    def _member_pids(self):
-        capacity = 16
-        while capacity <= 4096:
-            # DWORD 두 개 뒤 ULONG_PTR 배열이며 x64에서도 첫 PID 오프셋은 8입니다.
-            buffer = ctypes.create_string_buffer(8 + ctypes.sizeof(ctypes.c_size_t) * capacity)
-            result = self.kernel.QueryInformationJobObject(self.handle, 3, buffer, len(buffer), None)
-            assigned, count = (wintypes.DWORD * 2).from_buffer(buffer)
-            if result and assigned == count and count <= capacity:
-                return list((ctypes.c_size_t * count).from_buffer(buffer, 8))
-            if not result and ctypes.get_last_error() != 234:
-                _require(False, '전용 Job 구성원 목록 확인 실패')
-            capacity = max(capacity * 2, assigned)
-        raise OSError('전용 Job 구성원 추적 상한을 넘어 종료 성공으로 처리하지 않습니다.')
-
-    def _capture_members(self):
-        for pid in self._member_pids():
-            # 이미 보유한 프로세스 객체의 핸들이 살아 있어 같은 PID의 재사용도 막습니다.
-            if any(key[0] == pid for key in self._members):
-                continue
-            handle = _require(self.kernel.OpenProcess(0x00101000, False, pid),
-                              '전용 Job 구성원 핸들을 확보하지 못했습니다.')
-            try:
-                member = wintypes.BOOL()
-                _require(self.kernel.IsProcessInJob(handle, self.handle, ctypes.byref(member)),
-                         '전용 Job 구성원 소유 확인 실패')
-                if not member.value:
-                    raise OSError('구성원 PID의 소유 Job이 달라 변경하지 않고 종료 확인을 중단합니다.')
-                created, exited, kernel, user = (wintypes.FILETIME() for _ in range(4))
-                _require(self.kernel.GetProcessTimes(handle, ctypes.byref(created), ctypes.byref(exited),
-                                                     ctypes.byref(kernel), ctypes.byref(user)),
-                         '소유 구성원 생성 시각 확인 실패')
-                identity = (pid, (created.dwHighDateTime << 32) | created.dwLowDateTime)
-                self._members[identity] = handle
-                handle = None
-            finally:
-                if handle:
-                    _require(self.kernel.CloseHandle(handle), '미확정 구성원 핸들 회수 실패')
-
-    def _track_members(self):
-        # 전역 daemon이 아니라 단일 스모크 수명 안에서만 동작하는 유한 추적입니다.
-        deadline = time.monotonic() + 45
-        try:
-            while not self._tracking_stop.is_set() and time.monotonic() < deadline:
-                self._capture_members()
-                self._tracking_stop.wait(.01)
-        except BaseException as error:
-            self._tracking_error = error
-        finally:
-            with self._resource_lock:
-                self._tracker_done = True
-                if self._deferred_close:
-                    try:
-                        self._release_resources()
-                    except BaseException as error:
-                        self._tracking_error = error
-
-    @staticmethod
-    def _remaining(deadline):
-        remaining = deadline - time.monotonic()
-        if remaining <= 0:
-            raise OSError('소유 프로세스의 실제 종료 확인이 정리 시간 상한을 넘었습니다.')
-        return remaining
-
-    def finish(self, timeout=5):
-        if type(timeout) not in (int, float) or not math.isfinite(timeout) or not 0 < timeout <= 5:
-            raise ValueError('소유 프로세스 정리 상한은 0초 초과 5초 이하이어야 합니다.')
-        if self._finished:
-            return
-        if self._cleanup_started:
-            raise OSError('소유 프로세스 정리가 이미 실패하여 성공으로 처리하지 않습니다.')
-        self._cleanup_started = True
-        if self.process is None:
-            self._finished = True
-            return
-        deadline = time.monotonic() + timeout
-        if self._assigned:
-            self._tracking_stop.set()
-            if self._tracker is not None:
-                self._tracker.join(self._remaining(deadline))
-            alive = self._tracker is not None and self._tracker.is_alive()
-            if not alive:
-                try:
-                    self._capture_members()
-                except BaseException as error:
-                    self._tracking_error = error
-            # 수집 실패여도 이 Job에 대해서만 종료를 요청하며 성공을 보고하지 않습니다.
-            _require(self.kernel.TerminateJobObject(self.handle, 1), '소유 Job 종료 요청 실패')
-            if alive:
-                raise OSError('구성원 추적 스레드가 정리 시간 안에 종료되지 않았습니다.')
-            for handle in self._members.values():
-                while True:
-                    milliseconds = max(1, math.floor(self._remaining(deadline) * 1000))
-                    result = self.kernel.WaitForSingleObject(handle, milliseconds)
-                    if result == 0:
-                        break
-                    if result == 0xFFFFFFFF:
-                        _require(False, '소유 구성원의 실제 종료 대기 실패')
-                    if result != 258:
-                        raise OSError('소유 구성원 종료 대기 결과를 확인할 수 없습니다.')
-        elif self.process.poll() is None:
-            # Job 할당에 실패한 root는 아직 정지 상태이므로 이 생성 PID만 종료합니다.
-            self.process.kill()
-        self.process.communicate(timeout=self._remaining(deadline))
-        if self._assigned:
-            accounting = self._accounting()
-            if self._tracking_error is not None:
-                raise OSError('구성원 추적 실패로 전체 종료를 확인할 수 없습니다.') from self._tracking_error
-            # 수집 사이 생성·종료나 종료 직전 생성 경쟁도 누적 수가 다르면 성공 금지입니다.
-            if accounting.TotalProcesses != len(self._members) or accounting.ActiveProcesses != 0:
-                raise OSError('추적한 고유 구성원과 Job 누적 수가 달라 전체 종료를 확인할 수 없습니다.')
-        self._remaining(deadline)
-        self._finished = True
-
-    def _release_resources(self):
-        try:
-            for identity, handle in list(self._members.items()):
-                _require(self.kernel.CloseHandle(handle), '소유 구성원 핸들 회수 실패')
-                del self._members[identity]
-        finally:
-            try:
-                if self.handle:
-                    handle, self.handle = self.handle, None
-                    _require(self.kernel.CloseHandle(handle), '스모크 Job 핸들 회수 실패')
-            finally:
-                if self.process is not None:
-                    for stream in (self.process.stdin, self.process.stdout, self.process.stderr):
-                        if stream is not None and not stream.closed:
-                            stream.close()
-
-    def close(self):
-        try:
-            if not self._cleanup_started:
-                self.finish(timeout=5)
-        finally:
-            self._tracking_stop.set()
-            with self._resource_lock:
-                if self._tracker is not None and self._tracker.is_alive() and not self._tracker_done:
-                    # 기한을 넘긴 시스템 호출과 핸들 닫기의 경쟁을 피하고 추적자가 회수합니다.
-                    self._deferred_close = True
-                else:
-                    self._release_resources()
+"""스모크에서 직접 만든 프로세스를 실행 전부터 전용 Windows Job에 묶습니다.
+
+공식 근거:
+https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects
+https://learn.microsoft.com/en-us/windows/win32/toolhelp/traversing-the-thread-list
+https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-resumethread
+https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_accounting_information
+https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess
+https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_process_id_list
+https://learn.microsoft.com/en-us/windows/win32/api/jobapi/nf-jobapi-isprocessinjob
+"""
+import ctypes
+from ctypes import wintypes
+import math
+import os
+import subprocess
+import time
+import threading
+
+
+class _BasicLimit(ctypes.Structure):
+    _fields_ = [('PerProcessUserTimeLimit', ctypes.c_longlong), ('PerJobUserTimeLimit', ctypes.c_longlong),
+                ('LimitFlags', wintypes.DWORD), ('MinimumWorkingSetSize', ctypes.c_size_t),
+                ('MaximumWorkingSetSize', ctypes.c_size_t), ('ActiveProcessLimit', wintypes.DWORD),
+                ('Affinity', ctypes.c_size_t), ('PriorityClass', wintypes.DWORD), ('SchedulingClass', wintypes.DWORD)]
+
+
+class _IoCounters(ctypes.Structure):
+    _fields_ = [(name, ctypes.c_ulonglong) for name in ('ReadOperationCount', 'WriteOperationCount',
+                'OtherOperationCount', 'ReadTransferCount', 'WriteTransferCount', 'OtherTransferCount')]
+
+
+class _ExtendedLimit(ctypes.Structure):
+    _fields_ = [('BasicLimitInformation', _BasicLimit), ('IoInfo', _IoCounters),
+                ('ProcessMemoryLimit', ctypes.c_size_t), ('JobMemoryLimit', ctypes.c_size_t),
+                ('PeakProcessMemoryUsed', ctypes.c_size_t), ('PeakJobMemoryUsed', ctypes.c_size_t)]
+
+
+class _Accounting(ctypes.Structure):
+    _fields_ = [(name, ctypes.c_longlong) for name in ('TotalUserTime', 'TotalKernelTime',
+                'ThisPeriodTotalUserTime', 'ThisPeriodTotalKernelTime')] + [
+                (name, wintypes.DWORD) for name in ('TotalPageFaultCount', 'TotalProcesses',
+                                                   'ActiveProcesses', 'TotalTerminatedProcesses')]
+
+
+class _ThreadEntry(ctypes.Structure):
+    _fields_ = [('dwSize', wintypes.DWORD), ('cntUsage', wintypes.DWORD), ('th32ThreadID', wintypes.DWORD),
+                ('th32OwnerProcessID', wintypes.DWORD), ('tpBasePri', wintypes.LONG),
+                ('tpDeltaPri', wintypes.LONG), ('dwFlags', wintypes.DWORD)]
+
+
+def _require(result, description):
+    if not result:
+        error = ctypes.WinError(ctypes.get_last_error())
+        error.add_note(description)
+        raise error
+    return result
+
+
+class WindowsJob:
+    """이 객체가 만든 root와 자동 상속된 후손만 관리하며 재사용하지 않습니다."""
+    def __init__(self, tracking_seconds=45):
+        if type(tracking_seconds) not in (int,float) or not math.isfinite(tracking_seconds) or not 0 < tracking_seconds <= 600:
+            raise ValueError('Process tracking must be bounded to 600 seconds or less')
+        self.tracking_seconds=tracking_seconds
+        if os.name != 'nt':
+            raise OSError('소유 프로세스 Job 검사는 Windows에서만 지원합니다.')
+        self.kernel = ctypes.WinDLL('kernel32', use_last_error=True)
+        signatures = {
+            'CreateJobObjectW': ((ctypes.c_void_p, wintypes.LPCWSTR), ctypes.c_void_p),
+            'SetInformationJobObject': ((ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD), wintypes.BOOL),
+            'AssignProcessToJobObject': ((ctypes.c_void_p, ctypes.c_void_p), wintypes.BOOL),
+            'TerminateJobObject': ((ctypes.c_void_p, wintypes.UINT), wintypes.BOOL),
+            'QueryInformationJobObject': ((ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p,
+                                           wintypes.DWORD, ctypes.c_void_p), wintypes.BOOL),
+            'OpenProcess': ((wintypes.DWORD, wintypes.BOOL, wintypes.DWORD), ctypes.c_void_p),
+            'CreateToolhelp32Snapshot': ((wintypes.DWORD, wintypes.DWORD), ctypes.c_void_p),
+            'Thread32First': ((ctypes.c_void_p, ctypes.POINTER(_ThreadEntry)), wintypes.BOOL),
+            'Thread32Next': ((ctypes.c_void_p, ctypes.POINTER(_ThreadEntry)), wintypes.BOOL),
+            'OpenThread': ((wintypes.DWORD, wintypes.BOOL, wintypes.DWORD), ctypes.c_void_p),
+            'GetProcessIdOfThread': ((ctypes.c_void_p,), wintypes.DWORD),
+            'ResumeThread': ((ctypes.c_void_p,), wintypes.DWORD),
+            'CloseHandle': ((ctypes.c_void_p,), wintypes.BOOL),
+            'IsProcessInJob': ((ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(wintypes.BOOL)), wintypes.BOOL),
+            'GetProcessTimes': ((ctypes.c_void_p,) + (ctypes.POINTER(wintypes.FILETIME),) * 4, wintypes.BOOL),
+            'WaitForSingleObject': ((ctypes.c_void_p, wintypes.DWORD), wintypes.DWORD),
+        }
+        for name, (arguments, result) in signatures.items():
+            function = getattr(self.kernel, name)
+            function.argtypes, function.restype = arguments, result
+        self.process = None
+        self._assigned = False
+        self._cleanup_started = False
+        self._finished = False
+        self._members = {}
+        self._tracking_stop = threading.Event()
+        self._tracker = None
+        self._tracking_error = None
+        self._resource_lock = threading.Lock()
+        self._tracker_done = False
+        self._deferred_close = False
+        self.handle = _require(self.kernel.CreateJobObjectW(None, None), '스모크 전용 Job 생성 실패')
+        try:
+            limits = _ExtendedLimit()
+            # breakaway를 허용하지 않고 마지막 Job 핸들이 닫혀도 정확한 소유 후손을 정리합니다.
+            limits.BasicLimitInformation.LimitFlags = 0x00002000
+            _require(self.kernel.SetInformationJobObject(self.handle, 9, ctypes.byref(limits), ctypes.sizeof(limits)),
+                     '스모크 Job 종료 경계 설정 실패')
+        except BaseException:
+            self.kernel.CloseHandle(self.handle)
+            self.handle = None
+            raise
+
+    def __enter__(self):
+        return self
+
+    def __exit__(self, *_):
+        self.close()
+
+    def _assign_process(self, process):
+        # Popen이 생성해 보유 중인 정확한 PID만 엽니다. 다른 앱을 검색하거나 연결하지 않습니다.
+        handle = _require(self.kernel.OpenProcess(0x00100101, False, process.pid), '생성 root 핸들 확인 실패')
+        try:
+            _require(self.kernel.AssignProcessToJobObject(self.handle, handle), '스모크 root의 Job 연결 실패')
+        finally:
+            _require(self.kernel.CloseHandle(handle), '생성 root 핸들 회수 실패')
+
+    def _resume_process(self, process):
+        snapshot = self.kernel.CreateToolhelp32Snapshot(0x00000004, 0)
+        if snapshot == ctypes.c_void_p(-1).value:
+            _require(False, '초기 스레드 목록 확인 실패')
+        threads = []
+        try:
+            entry = _ThreadEntry()
+            entry.dwSize = ctypes.sizeof(entry)
+            _require(self.kernel.Thread32First(snapshot, ctypes.byref(entry)), '초기 스레드 목록이 없습니다.')
+            while True:
+                if entry.th32OwnerProcessID == process.pid:
+                    threads.append(entry.th32ThreadID)
+                if not self.kernel.Thread32Next(snapshot, ctypes.byref(entry)):
+                    if ctypes.get_last_error() != 18:
+                        _require(False, '초기 스레드 목록 순회 실패')
+                    break
+        finally:
+            _require(self.kernel.CloseHandle(snapshot), '스레드 목록 핸들 회수 실패')
+        if len(threads) != 1:
+            raise OSError('일시 정지한 root의 초기 스레드를 하나로 확인하지 못해 실행하지 않았습니다.')
+        thread = _require(self.kernel.OpenThread(0x00000802, False, threads[0]), '생성 초기 스레드 핸들 확인 실패')
+        try:
+            if self.kernel.GetProcessIdOfThread(thread) != process.pid:
+                raise OSError('초기 스레드 소유 PID가 달라 재개하지 않았습니다.')
+            previous = self.kernel.ResumeThread(thread)
+            if previous == 0xFFFFFFFF:
+                _require(False, '생성 초기 스레드 재개 실패')
+            if previous != 1:
+                raise OSError('생성 초기 스레드의 정지 횟수가 예상과 달라 종료합니다.')
+        finally:
+            _require(self.kernel.CloseHandle(thread), '생성 초기 스레드 핸들 회수 실패')
+
+    def start(self, argv, **kwargs):
+        if self.process is not None or not self.handle or self._cleanup_started:
+            raise OSError('소유 Job은 한 번만 실행할 수 있습니다.')
+        flags = kwargs.pop('creationflags', 0)
+        if flags & 0x01000000:
+            raise OSError('상위 Job의 보안 경계를 우회하는 실행은 허용하지 않습니다.')
+        # 사용자 코드가 후손을 만들기 전에 반드시 Job 연결을 마칩니다.
+        self.process = subprocess.Popen(argv, creationflags=flags | 0x00000004, **kwargs)
+        self._assign_process(self.process)
+        self._assigned = True
+        # root를 실행하기 전에 정확한 핸들을 확보하고 이 Job에만 속한 추적을 시작합니다.
+        self._capture_members()
+        self._tracker = threading.Thread(target=self._track_members, name='OrbitSmokeJob', daemon=False)
+        self._tracker.start()
+        self._resume_process(self.process)
+        return self.process
+
+    def _accounting(self):
+        value = _Accounting()
+        _require(self.kernel.QueryInformationJobObject(self.handle, 1, ctypes.byref(value),
+                                                      ctypes.sizeof(value), None), '소유 후손 종료 확인 실패')
+        return value
+
+    def _active_processes(self):
+        return self._accounting().ActiveProcesses
+
+    def _member_pids(self):
+        capacity = 16
+        while capacity <= 4096:
+            # DWORD 두 개 뒤 ULONG_PTR 배열이며 x64에서도 첫 PID 오프셋은 8입니다.
+            buffer = ctypes.create_string_buffer(8 + ctypes.sizeof(ctypes.c_size_t) * capacity)
+            result = self.kernel.QueryInformationJobObject(self.handle, 3, buffer, len(buffer), None)
+            assigned, count = (wintypes.DWORD * 2).from_buffer(buffer)
+            if result and assigned == count and count <= capacity:
+                return list((ctypes.c_size_t * count).from_buffer(buffer, 8))
+            if not result and ctypes.get_last_error() != 234:
+                _require(False, '전용 Job 구성원 목록 확인 실패')
+            capacity = max(capacity * 2, assigned)
+        raise OSError('전용 Job 구성원 추적 상한을 넘어 종료 성공으로 처리하지 않습니다.')
+
+    def _capture_members(self):
+        for pid in self._member_pids():
+            # 이미 보유한 프로세스 객체의 핸들이 살아 있어 같은 PID의 재사용도 막습니다.
+            if any(key[0] == pid for key in self._members):
+                continue
+            handle = _require(self.kernel.OpenProcess(0x00101000, False, pid),
+                              '전용 Job 구성원 핸들을 확보하지 못했습니다.')
+            try:
+                member = wintypes.BOOL()
+                _require(self.kernel.IsProcessInJob(handle, self.handle, ctypes.byref(member)),
+                         '전용 Job 구성원 소유 확인 실패')
+                if not member.value:
+                    raise OSError('구성원 PID의 소유 Job이 달라 변경하지 않고 종료 확인을 중단합니다.')
+                created, exited, kernel, user = (wintypes.FILETIME() for _ in range(4))
+                _require(self.kernel.GetProcessTimes(handle, ctypes.byref(created), ctypes.byref(exited),
+                                                     ctypes.byref(kernel), ctypes.byref(user)),
+                         '소유 구성원 생성 시각 확인 실패')
+                identity = (pid, (created.dwHighDateTime << 32) | created.dwLowDateTime)
+                self._members[identity] = handle
+                handle = None
+            finally:
+                if handle:
+                    _require(self.kernel.CloseHandle(handle), '미확정 구성원 핸들 회수 실패')
+
+    def _track_members(self):
+        # 전역 daemon이 아니라 단일 스모크 수명 안에서만 동작하는 유한 추적입니다.
+        deadline = time.monotonic() + self.tracking_seconds
+        try:
+            while not self._tracking_stop.is_set() and time.monotonic() < deadline:
+                self._capture_members()
+                self._tracking_stop.wait(.01)
+        except BaseException as error:
+            self._tracking_error = error
+        finally:
+            with self._resource_lock:
+                self._tracker_done = True
+                if self._deferred_close:
+                    try:
+                        self._release_resources()
+                    except BaseException as error:
+                        self._tracking_error = error
+
+    @staticmethod
+    def _remaining(deadline):
+        remaining = deadline - time.monotonic()
+        if remaining <= 0:
+            raise OSError('소유 프로세스의 실제 종료 확인이 정리 시간 상한을 넘었습니다.')
+        return remaining
+
+    def finish(self, timeout=5):
+        if type(timeout) not in (int, float) or not math.isfinite(timeout) or not 0 < timeout <= 5:
+            raise ValueError('소유 프로세스 정리 상한은 0초 초과 5초 이하이어야 합니다.')
+        if self._finished:
+            return
+        if self._cleanup_started:
+            raise OSError('소유 프로세스 정리가 이미 실패하여 성공으로 처리하지 않습니다.')
+        self._cleanup_started = True
+        if self.process is None:
+            self._finished = True
+            return
+        deadline = time.monotonic() + timeout
+        if self._assigned:
+            self._tracking_stop.set()
+            if self._tracker is not None:
+                self._tracker.join(self._remaining(deadline))
+            alive = self._tracker is not None and self._tracker.is_alive()
+            if not alive:
+                try:
+                    self._capture_members()
+                except BaseException as error:
+                    self._tracking_error = error
+            # 수집 실패여도 이 Job에 대해서만 종료를 요청하며 성공을 보고하지 않습니다.
+            _require(self.kernel.TerminateJobObject(self.handle, 1), '소유 Job 종료 요청 실패')
+            if alive:
+                raise OSError('구성원 추적 스레드가 정리 시간 안에 종료되지 않았습니다.')
+            for handle in self._members.values():
+                while True:
+                    milliseconds = max(1, math.floor(self._remaining(deadline) * 1000))
+                    result = self.kernel.WaitForSingleObject(handle, milliseconds)
+                    if result == 0:
+                        break
+                    if result == 0xFFFFFFFF:
+                        _require(False, '소유 구성원의 실제 종료 대기 실패')
+                    if result != 258:
+                        raise OSError('소유 구성원 종료 대기 결과를 확인할 수 없습니다.')
+        elif self.process.poll() is None:
+            # Job 할당에 실패한 root는 아직 정지 상태이므로 이 생성 PID만 종료합니다.
+            self.process.kill()
+        self.process.communicate(timeout=self._remaining(deadline))
+        if self._assigned:
+            accounting = self._accounting()
+            if self._tracking_error is not None:
+                raise OSError('구성원 추적 실패로 전체 종료를 확인할 수 없습니다.') from self._tracking_error
+            # 수집 사이 생성·종료나 종료 직전 생성 경쟁도 누적 수가 다르면 성공 금지입니다.
+            if accounting.TotalProcesses != len(self._members) or accounting.ActiveProcesses != 0:
+                raise OSError('추적한 고유 구성원과 Job 누적 수가 달라 전체 종료를 확인할 수 없습니다.')
+        self._remaining(deadline)
+        self._finished = True
+
+    def _release_resources(self):
+        try:
+            for identity, handle in list(self._members.items()):
+                _require(self.kernel.CloseHandle(handle), '소유 구성원 핸들 회수 실패')
+                del self._members[identity]
+        finally:
+            try:
+                if self.handle:
+                    handle, self.handle = self.handle, None
+                    _require(self.kernel.CloseHandle(handle), '스모크 Job 핸들 회수 실패')
+            finally:
+                if self.process is not None:
+                    for stream in (self.process.stdin, self.process.stdout, self.process.stderr):
+                        if stream is not None and not stream.closed:
+                            stream.close()
+
+    def close(self):
+        try:
+            if not self._cleanup_started:
+                self.finish(timeout=5)
+        finally:
+            self._tracking_stop.set()
+            with self._resource_lock:
+                if self._tracker is not None and self._tracker.is_alive() and not self._tracker_done:
+                    # 기한을 넘긴 시스템 호출과 핸들 닫기의 경쟁을 피하고 추적자가 회수합니다.
+                    self._deferred_close = True
+                else:
+                    self._release_resources()
--- before/src/workspace37.py
+++ after/src/workspace37.py
@@ -6,17 +6,18 @@
 import io
 import json
 
-from PySide6.QtCore import Qt
+from PySide6.QtCore import Qt,QEvent,QTimer
 from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFileDialog,
     QFormLayout, QHBoxLayout, QLabel, QLineEdit, QListWidget, QListWidgetItem,
     QMessageBox, QPushButton, QScrollArea, QSpinBox, QTabWidget, QVBoxLayout, QWidget, QFrame, QGridLayout, QSizePolicy, QLayout)
-from i18n import get_language
+from emoji_widgets47 import EmojiLabel as QLabel
+from i18n import get_language,translate_pair
 from orbit_features import changed_fields
-from ui_layout import OrbitComboBox as QComboBox, ResponsiveRow
+from ui_layout import OrbitComboBox as QComboBox, OrbitSpinBox as QSpinBox, ResponsiveRow
 
 
 def tr(ko, en):
-    return en if get_language() == 'en' else ko
+    return translate_pair(ko,en)
 
 
 def event_time(event):
@@ -46,6 +47,8 @@
             continue
         if kind == 'resumed' and event.get('activity_type') != 'resumed':
             continue
+        if kind == 'speed' and event.get('kind') != 'speed' and 'speed_after' not in event:
+            continue
         if bookmarked and event.get('id') not in bookmarks:
             continue
         if pinned and event.get('target') not in pins:
@@ -56,6 +59,7 @@
         if period == 'week' and (stamp is None or not now - timedelta(days=7) <= stamp <= now):
             continue
         searchable = [title(event), event.get('reason', ''), event.get('task_summary', ''), event.get('task_name', '')]
+        searchable.extend((event.get('speed_before',''),event.get('speed_after','')))
         for state in ('before', 'after'):
             value = event.get(state)
             if isinstance(value, dict):
@@ -75,7 +79,23 @@
     return groups
 
 
-EXPORT_FIELDS = ('time', 'kind', 'title', 'previous_model', 'model', 'previous_effort', 'effort', 'reason', 'task')
+EXPORT_FIELDS = ('time', 'kind', 'title', 'previous_model', 'model', 'previous_effort', 'effort', 'reason', 'task', 'previous_speed', 'speed')
+
+
+def record_display(event, private=False):
+    """목록에는 읽기 쉬운 현지 날짜와 이름을 쓰고 내보내기 원문은 보존합니다."""
+    from notice_format import display_model, friendly_effort, friendly_speed
+    row=export_rows([event],private)[0]
+    observed=event_time(event)
+    when=observed.strftime('%Y/%m/%d %H:%M:%S') if observed else tr('시각 미확인','Time unavailable')
+    def effort(value):
+        return friendly_effort(value).rsplit(' ',1)[0] if value else tr('미확인','Unknown')
+    if event.get('kind')=='speed' or 'speed_after' in event:
+        return (f'{when} · {row["title"]}\n'+tr('패스트 모드','Fast mode')+': '+
+            friendly_speed(event.get('speed_before'))+' → '+friendly_speed(event.get('speed_after')))
+    return (f'{when} · {row["title"]}\n'
+            f'{display_model(row["previous_model"])} → {display_model(row["model"])} · '
+            f'{effort(row["previous_effort"])} → {effort(row["effort"])}')
 
 
 def export_rows(events, private=False):
@@ -87,7 +107,7 @@
         row = dict(zip(EXPORT_FIELDS, (event.get('source_time') or event.get('time', ''),
             event.get('kind', ''), title(event), before.get('model', ''), after.get('model', ''),
             before.get('effort', ''), after.get('effort', ''), event.get('reason', ''),
-            event.get('task_summary') or event.get('task_name', ''))))
+            event.get('task_summary') or event.get('task_name', ''),event.get('speed_before',''),event.get('speed_after',''))))
         if private:
             for key in ('title', 'reason', 'task'):
                 row[key] = tr('비공개', 'Private')
@@ -111,7 +131,8 @@
     labels = (('시각', 'Time'), ('종류', 'Kind'), ('채팅 제목', 'Chat title'),
               ('이전 모델', 'Previous model'), ('현재 모델', 'Current model'),
               ('이전 추론 강도', 'Previous effort'), ('현재 추론 강도', 'Current effort'),
-              ('이유 원문', 'Original reason'), ('작업', 'Task'))
+              ('이유 원문', 'Original reason'), ('작업', 'Task'),
+              ('이전 패스트 모드','Previous fast mode'),('현재 패스트 모드','Current fast mode'))
     missing = tr('확인 불가', 'Unavailable')
     return '\n'.join(f'{tr(*label)}: {row[key] or missing}' for key, label in zip(EXPORT_FIELDS, labels))
 
@@ -127,6 +148,7 @@
 class WorkspacePanel(QWidget):
     def __init__(self, controller, parent=None):
         super().__init__(parent)
+        self.setObjectName('workspacePanel')
         self.controller = controller
         self._rows = []
         self._texts = []
@@ -147,11 +169,15 @@
         settings = QWidget()
         self.tabs.addTab(history, '')
         self.tabs.addTab(settings, '')
-        history_layout = QVBoxLayout(history)
+        history_layout = QVBoxLayout(history);self.history_layout=history_layout
+        history_layout.setSpacing(12)
         self.search = QLineEdit()
-        history_layout.addWidget(self.search)
+        self.search.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
+        search_row=QHBoxLayout();history_layout.addLayout(search_row)
+        search_row.addWidget(self.search,1)
         self.search.textChanged.connect(self.refresh)
-        self._button(history_layout, '검색 초기화', 'Reset search', self._reset)
+        reset=self._button(history_layout, '검색 초기화', 'Reset search', self._reset)
+        history_layout.removeWidget(reset);search_row.addWidget(reset)
         self.kind = QComboBox()
         self.period = QComboBox()
         self.order = QComboBox()
@@ -166,16 +192,19 @@
         history_layout.addWidget(self.count)
         from observatory_panel import WrappedAgents
         self.records = WrappedAgents()
+        self._records_reflow_pending=False
+        self.records.installEventFilter(self)
+        self.records.setObjectName('workspaceRecords')
         self.records.setWordWrap(True)
         self.records.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
-        self.records.setMinimumHeight(160)
+        self.records.setMinimumHeight(72)
         history_layout.addWidget(self.records)
         self.records.currentItemChanged.connect(self._select)
         from app import NoticeValue, notice_symbol
         from theme import set_ui_style
         self.comparison=WorkspaceComparison(self._fit_comparison);self.comparison.setObjectName('noticeComparison')
         set_ui_style(self.comparison,'QFrame#noticeComparison {background:#edf8f2;border:1px solid #c4dfd0;border-radius:10px;}')
-        grid=QGridLayout(self.comparison);self.comparison_grid=grid;grid.setContentsMargins(10,10,10,10);grid.setSpacing(8)
+        grid=QGridLayout(self.comparison);self.comparison_grid=grid;self.values_layout=grid;grid.setContentsMargins(14,14,14,14);grid.setSpacing(10)
         self.comparison_previous=QLabel();self.comparison_current=QLabel()
         self.comparison_model=QLabel();self.comparison_effort=QLabel()
         arrow=QLabel();self.comparison_arrow=arrow;arrow.setPixmap(notice_symbol('arrow',16))
@@ -191,6 +220,11 @@
         self.comparison_model_current=QLabel();self.comparison_effort_current=QLabel()
         for label in (self.comparison_model_current,self.comparison_effort_current):label.setWordWrap(True);label.setMaximumWidth(68)
         self.comparison_columns=None
+        self.record_title=QLabel();self.record_title.setWordWrap(True)
+        self.record_title.setTextFormat(Qt.TextFormat.PlainText)
+        self.record_title.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
+        set_ui_style(self.record_title,'font-size:18px;font-weight:700;padding:4px 0;')
+        history_layout.addWidget(self.record_title)
         history_layout.addWidget(self.comparison)
         self.detail = QLabel()
         self.detail.setTextFormat(Qt.TextFormat.PlainText)
@@ -205,17 +239,22 @@
             ('선택 채팅 30분 무음', 'Mute chat: 30 min', self._mute)):
             self.selection_buttons.append(self._button(history_layout, ko, en, call))
         history_layout.addWidget(ResponsiveRow(self.selection_buttons))
-        self._button(history_layout, '현재 결과 CSV 저장', 'Save filtered CSV', lambda: self._export('csv'))
-        self._button(history_layout, '현재 결과 JSON 저장', 'Save filtered JSON', lambda: self._export('json'))
+        exports=[self._button(history_layout, '현재 결과 CSV 저장', 'Save filtered CSV', lambda: self._export('csv')),
+                 self._button(history_layout, '현재 결과 JSON 저장', 'Save filtered JSON', lambda: self._export('json'))]
+        history_layout.addWidget(ResponsiveRow(exports))
         policy_layout = QVBoxLayout(settings)
         form = QFormLayout()
         form.setRowWrapPolicy(QFormLayout.RowWrapPolicy.WrapLongRows)
+        form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.FieldsStayAtSizeHint)
+        form.setLabelAlignment(Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
+        form.setHorizontalSpacing(18);form.setVerticalSpacing(12)
         policy_layout.addLayout(form)
         self.option_controls = {}
         for key, low, high, ko, en in (
             ('notice_duration_seconds', 5, 120, '알림 표시 시간(초)', 'Notification duration (seconds)'),
             ('visible_limit', 1, 8, '동시 표시 개수', 'Visible notification limit')):
             spin = QSpinBox()
+            spin.setMinimumWidth(120);spin.setMaximumWidth(180)
             spin.setRange(low, high)
             label = QLabel()
             label.setWordWrap(True)
@@ -227,14 +266,18 @@
                             ('compact_activity', '작업 알림 간결하게', 'Compact activity alerts'),
                             ('sound', '알림음', 'Notification sound')):
             self.option_controls[key] = self._check(policy_layout, ko, en, lambda value, name=key: self._set_option(name, value))
-        for minutes in (15, 30, 60):
-            self._button(policy_layout, f'{minutes}분 집중', f'Focus for {minutes} minutes', lambda checked=False, value=minutes: self._policy('focus', value))
-        self._button(policy_layout, '알림 다시 받기', 'Resume notifications', lambda: self._policy('resume'))
-        self._button(policy_layout, '모든 무음 해제', 'Clear all chat mutes', lambda: self._policy('clear_mutes'))
+        focus_buttons=[self._button(policy_layout, f'{minutes}분 집중', f'Focus for {minutes} minutes',
+            lambda checked=False, value=minutes: self._policy('focus', value)) for minutes in (15,30,60)]
+        policy_layout.addWidget(ResponsiveRow(focus_buttons))
+        resume_buttons=[self._button(policy_layout, '알림 다시 받기', 'Resume notifications', lambda: self._policy('resume')),
+                        self._button(policy_layout, '모든 무음 해제', 'Clear all chat mutes', lambda: self._policy('clear_mutes'))]
+        policy_layout.addWidget(ResponsiveRow(resume_buttons))
+        previews=[]
         for kind, ko, en in (('model', '모델 알림 미리보기', 'Preview model notification'),
                              ('effort', '추론 알림 미리보기', 'Preview effort notification'),
                              ('activity', '작업 알림 미리보기', 'Preview activity notification')):
-            self._button(policy_layout, ko, en, lambda checked=False, value=kind: controller.preview_notice37(value))
+            previews.append(self._button(policy_layout, ko, en, lambda checked=False, value=kind: controller.preview_notice37(value)))
+        policy_layout.addWidget(ResponsiveRow(previews))
         self._button(policy_layout, '고정하지 않은 알림 모두 닫기', 'Close unpinned alerts', controller.dismiss_unpinned37)
         self.policy_summary = QLabel()
         self.policy_summary.setTextFormat(Qt.TextFormat.PlainText)
@@ -297,18 +340,31 @@
             else:
                 prefix = ''
             for index, event in enumerate(rows):
-                row = export_rows([event], self._private())[0]
-                item = QListWidgetItem((prefix if index == 0 else '') + f'{row["time"]} · {row["title"]}\n{row["previous_model"] or "?"} → {row["model"] or "?"} · {row["previous_effort"] or "?"} → {row["effort"] or "?"}')
+                item = QListWidgetItem((prefix if index == 0 else '') + record_display(event,self._private()))
                 item.setData(Qt.ItemDataRole.UserRole, event.get('id'))
                 self.records.addItem(item)
                 if event.get('id') == identity:
                     chosen = item
         self.records.setCurrentItem(chosen or self.records.item(0))
         self.records.blockSignals(False)
-        self.records.fit_rows()
+        self._fit_records()
         self.count.setText(f'{len(self._rows)} {tr("건", "records")}' + ('' if self._rows else ' · ' + tr('검색 결과가 없습니다. 필터를 바꿔 주세요.', 'No results. Change the filters.')))
         self._select()
         self._sync_policy()
+
+    def eventFilter(self,watched,event):
+        if watched is getattr(self,'records',None) and event.type() in (QEvent.Type.Resize,QEvent.Type.FontChange,QEvent.Type.StyleChange):
+            if not self._records_reflow_pending:
+                self._records_reflow_pending=True
+                QTimer.singleShot(0,self,self._fit_records)
+        return super().eventFilter(watched,event)
+
+    def _fit_records(self):
+        self._records_reflow_pending=False
+        self.records.fit_rows()
+        overhead=max(16,self.records.height()-self.records.viewport().height())
+        height=max(72,min(220,sum(self.records.sizeHintForRow(i) for i in range(min(3,self.records.count())))+overhead))
+        if self.records.height()!=height or self.records.minimumHeight()!=height:self.records.setFixedHeight(height)
 
     def _selected(self):
         item = self.records.currentItem()
@@ -319,7 +375,7 @@
         event = self._selected()
         from observatory_panel import present_event
         from app import display_notice_comparison
-        from notice_format import notice_reason
+        from notice_format import notice_reason,notice_reason_caption
         shown=present_event(event,self._private()) if event else None
         self.comparison_previous.setText(tr('이전','Previous'));self.comparison_current.setText(tr('현재','Current'))
         for label in (self.comparison_model,self.comparison_model_current):label.setText(tr('모델','Model'))
@@ -328,31 +384,48 @@
         self.comparison.setVisible(shown is not None)
         if shown:display_notice_comparison(self,shown)
         self._fit_comparison()
-        self.detail.setText(title(shown)+'\n'+tr('이유: ','Reason: ')+notice_reason(shown,140,max_sentences=1) if shown else tr('기록을 선택하면 이전·현재 값과 이유가 표시됩니다.','Select a record to compare values and read its reason.'))
+        self.record_title.setText(title(shown) if shown else '')
+        self.record_title.setVisible(shown is not None)
+        self.detail.setText(notice_reason_caption(shown)+notice_reason(shown,140,max_sentences=1) if shown else tr('기록을 선택하면 이전·현재 값과 이유가 표시됩니다.','Select a record to compare values and read its reason.'))
         for button in self.selection_buttons:
             button.setEnabled(event is not None)
 
     def _fit_comparison(self):
         if not hasattr(self,'comparison_columns'):return

```
