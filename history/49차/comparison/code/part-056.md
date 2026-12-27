# Full comparison

[Index](README.md) · [Previous](part-055.md) · [Next](part-057.md)

```diff
         pairs=[('작업 현황','Overview'),('변경 기록','Activity'),('사용 한도','Usage'),('★ 보관한 기록','★ Bookmarks'),('전체 기록','All activity'),('입체 관측소','3D observatory'),('날짜별 조형','Daily sculpture'),('화면 설정','Display settings'),('화면 설정','Display settings'),('모션 축소','Reduce motion'),('가장자리 도킹','Edge docking'),('알림음','Notification sound'),('자원 사용','Resource use'),('절전','Eco'),('균형','Balanced'),('고화질','High quality'),('진단 ZIP 저장','Save diagnostics ZIP'),('업데이트 확인','Check for updates')]
         translations={text:tr(ko,en) for ko,en in pairs for text in (ko,en)}
-        for button in self.nav_buttons+[self.bookmarks,self.all_records,self.more,self.observatory_button]:button.setText(translations.get(button.text(),button.text()))
+        for button,ko,en in [(self.nav_buttons[0],'변경 기록','Activity'),(self.nav_buttons[1],'사용 한도','Usage'),
+            (self.bookmarks,'★ 보관한 기록','★ Bookmarks'),(self.all_records,'전체 기록','All activity'),
+            (self.more,'화면 설정','Display settings'),(self.observatory_button,'작업 현황','Overview')]:
+            button.setText(tr(ko,en).lstrip('★ ') if button is self.bookmarks else tr(ko,en))
         self.view.blockSignals(True)
-        self.view.setItemText(0,tr('입체 관측소','3D observatory'));self.view.setItemText(1,tr('날짜별 조형','Daily sculpture'));self.view.blockSignals(False)
+        self.view.setItemText(0,tr('날짜별 조형','Daily sculpture'));self.view.blockSignals(False)
         def menu_labels(menu):
             menu.setTitle(translations.get(menu.title(),menu.title()))
             for action in menu.actions():
@@ -383,10 +414,10 @@
         for button,label,ko,en,dk,de in self.menu_rows:button.setText(tr(ko,en));label.setText(tr(dk,de))
         for action,ko,en in self.menu_sections:action.setText(tr(ko,en))
         self.refresh_notice_position_menu()
-        self.quality_menu.setTitle(tr('성능·화질','Performance and quality'))
-        for action,(ko,en) in zip(self.quality_group.actions(),[('절전','Eco'),('균형','Balanced'),('고화질','High quality')]):action.setText(tr(ko,en))
+        self.quality_menu.setTitle(tr('그래픽 옵션','Graphics options'))
+        for action,(ko,en) in zip(self.quality_group.actions(),[('낮음 · 30 FPS','Low · 30 FPS'),('기본 · 60 FPS','Default · 60 FPS'),('고성능 · 120 FPS','High performance · 120 FPS')]):action.setText(tr(ko,en))
         self.theme_combo.blockSignals(True)
-        for i,(ko,en) in enumerate([('시스템','System'),('라이트','Light'),('다크','Dark')]):self.theme_combo.setItemText(i,tr(ko,en))
+        for i,(ko,en) in enumerate([('자동','Automatic'),('라이트','Light'),('다크','Dark')]):self.theme_combo.setItemText(i,tr(ko,en))
         self.theme_combo.blockSignals(False)
         self.appearance_button.setText(tr('색상 꾸미기','Customize colors'))
         self.appearance_button.setAccessibleName(tr('색상과 조명 설정','Colors and ambient light'))
@@ -425,6 +456,7 @@
         for notice in c.notices.values():notice.update()
 
     def option(self,key,value):
+        if key=='scene_mode' and value!='calendar':raise ValueError('날짜별 그림만 지원합니다.')
         if key=='ui_theme':
             from theme import normalize_theme_mode
             value=normalize_theme_mode(value)
@@ -474,12 +506,34 @@
         for notice in c.notices.values():notice.apply_text_scale(scale)
         if c.notices:c.layout_notices()
         self.panel.agents.fit_rows();c.window.history_layout_timer.start(0)
+        self.fit_navigation()
         QTimer.singleShot(0,self.fit_navigation)
 
     def fit_navigation(self):
         """현재 언어와 글꼴의 실제 항목 폭을 확보해 숨은 가로 이동을 없앱니다."""
-        if not hasattr(self,'navigation_scroll'):return
+        if not hasattr(self,'navigation_scroll') or not isValid(self.navigation_scroll):return
         navigation=self.navigation_scroll.widget()
+        if navigation is None or not isValid(navigation) or navigation.layout() is None:return
+        # A layout hint can retain its old, shorter language width after a style
+        # or font change. Measure the actual styled text contents before layout.
+        for button in navigation.findChildren(QPushButton):
+            from motion_widgets48 import navigation_icon
+            from theme import colors
+            scale=self.controller.settings.values.get('text_scale',100)/100
+            kind=('bookmark' if button is self.bookmarks else 'all' if button is self.all_records
+                else 'usage' if button is self.nav_buttons[1] else 'center' if button is getattr(self.controller,'workspace_button37',None) else 'activity')
+            button.setText(button.text().lstrip('★ '))
+            set_ui_style(button,'font-size:18px;padding:12px 16px;min-height:30px;text-align:'+('right' if get_language()=='ar' else 'left')+';')
+            button.setProperty('orbit_navigation_kind48',kind)
+            button.setIcon(navigation_icon(kind,colors()['accent']));button.setIconSize(QSize(round(22*scale),round(22*scale)))
+            button.ensurePolished()
+            option=QStyleOptionButton();button.initStyleOption(option)
+            option.rect=QRect(0,0,1000,max(44,button.sizeHint().height()))
+            contents=button.style().subElementRect(QStyle.SubElement.SE_PushButtonContents,option,button)
+            insets=max(0,option.rect.width()-contents.width())
+            icon_width=button.iconSize().width()+8 if not button.icon().isNull() else 0
+            button.setMinimumWidth(max(130,button.fontMetrics().horizontalAdvance(button.text())+insets+icon_width+8))
+        navigation.layout().invalidate()
         navigation.layout().activate()
         needed=(navigation.minimumSizeHint().width()
                 +self.navigation_scroll.verticalScrollBar().sizeHint().width()
--- before/src/observatory_scene.py
+++ after/src/observatory_scene.py
@@ -77,7 +77,7 @@
 
 
 def scene_fps(scene):
-    return {'eco': 20, 'balanced': 30, 'high': 60}[scene.get('quality', 'balanced')]
+    return {'eco': 30, 'balanced': 60, 'high': 120}[scene.get('quality', 'balanced')]
 
 
 def scene_time(scene, elapsed):
--- before/src/operations37.py
+++ after/src/operations37.py
@@ -3,11 +3,11 @@
 import math
 import time
 
-from i18n import get_language
+from i18n import get_language,translate_pair
 
 
 def tr(ko, en):
-    return en if get_language() == 'en' else ko
+    return translate_pair(ko,en)
 
 
 class NotificationPolicy:
@@ -88,10 +88,10 @@
         now = self.clock()
         minutes = max(0, math.ceil((self.focus_until - now) / 60))
         muted = sum(value > now for value in self.mutes.values())
-        return (tr(f'집중 모드 {minutes}분 남음', f'Focus: {minutes} min left') if minutes else
+        return (tr('집중 모드 {minutes}분 남음', 'Focus: {minutes} min left').format(minutes=minutes) if minutes else
                 tr('알림 받는 중', 'Notifications on')) + tr(
-                    f' · 음소거 {muted}개 · 조용히 기록 {self.suppressed}건',
-                    f' · {muted} muted · {self.suppressed} recorded quietly')
+                    ' · 음소거 {muted}개 · 조용히 기록 {suppressed}건',
+                    ' · {muted} muted · {suppressed} recorded quietly').format(muted=muted,suppressed=self.suppressed)
 
 
 def health_snapshot(controller, now=None):
@@ -148,7 +148,7 @@
     c.workspace_page37 = c.orbit29.stack.addWidget(c.workspace_panel)
     c.workspace_button37 = QPushButton(); c.workspace_button37.setCheckable(True)
     nav = c.orbit29.observatory_button.parentWidget().layout()
-    nav.insertWidget(3, c.workspace_button37)
+    nav.insertWidget(2, c.workspace_button37)
     def open_workspace():
         c.orbit29.stack.setCurrentIndex(c.workspace_page37)
         c.workspace_panel.refresh()
@@ -176,10 +176,11 @@
     c.retry_button37.setEnabled(not c.monitor_restart_pending)
     privacy = c.settings.values.get('broadcast_mode', False)
     source = tr('프라이버시 모드에서 경로 숨김', 'Path hidden in privacy mode') if privacy else c.settings.values['sessions']
-    info = health['label'] + tr(f" · 최근 진행 {health['age']}초 전 · 복구 {health['retries']}회 · 관측 파일 {health['files']}개",
-                              f" · Last progress {health['age']}s ago · {health['retries']} retries · {health['files']} observed files")
-    c.health_label37.setText(info)
-    c.health_label37.setToolTip(str(source) + '\n' + c.workspace_policy.summary() + '\n' +
+    info = health['label'] + tr(' · 최근 진행 {age}초 전 · 복구 {retries}회 · 관측 파일 {files}개',
+                              ' · Last progress {age}s ago · {retries} retries · {files} observed files').format(
+                                  age=health['age'],retries=health['retries'],files=health['files'])
+    c.health_label37.setText(health['label'])
+    c.health_label37.setToolTip(info+'\n'+str(source) + '\n' + c.workspace_policy.summary() + '\n' +
         tr('관측된 채팅 ', 'Observed chats ') + health['chats'] + '\n' +
         tr('잔량 조회 ', 'Usage checked ') + freshness(c.usage.snapshot) + '\n' +
         tr('날씨 조회 ', 'Weather checked ') + freshness(c.weather.snapshot))
--- before/src/orbit_entry.py
+++ after/src/orbit_entry.py
@@ -4,6 +4,10 @@
 
 def main(arguments=None):
     arguments = sys.argv[1:] if arguments is None else arguments
+    if any(str(value).startswith('--startup-overlay48') for value in arguments):
+        if not arguments or arguments[0]!='--startup-overlay48':return 64
+        from startup_overlay48 import run_overlay
+        return run_overlay(arguments)
     # 손상된 내부 요청도 일반 앱으로 떨어져 두 번째 GUI를 만들지 않습니다.
     if any(str(value).startswith('--orbit-gpu-child') for value in arguments):
         if not arguments or arguments[0] != '--orbit-gpu-child': return 64
--- before/src/orbit_features.py
+++ after/src/orbit_features.py
@@ -23,7 +23,8 @@
 _EVENT_FIELDS = {'id', 'target', 'title', 'chat_title', 'chat_name', 'before', 'after', 'time',
                  'source_time', 'reason', 'kind', 'role', 'parent', 'parent_id', 'agent_path',
                  'task_summary', 'task_name', 'activity_action', 'activity_type', 'status',
-                 'turn_id', 'evidence', 'requested', 'source', 'short_reason', 'task_source'}
+                 'turn_id', 'evidence', 'requested', 'source', 'short_reason', 'task_source',
+                 'speed_before','speed_after'}
 
 
 def clean_chat_title(text):
--- before/src/paleo_inventory46.py
+++ after/src/paleo_inventory46.py
@@ -0,0 +1,217 @@
+"""미배정 고생물 재고도 각기 다른 전신·초상·행동 장면으로 교체합니다.
+체색은 픽셀 장식용 예술적 표현입니다. 새 소재나 날짜는 추가하지 않습니다.
+"""
+import math
+import numpy as np
+from types import MappingProxyType
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+from paleo_visual46 import rgb,cone,eye,head,feet
+
+_ROWS='''
+corythosaurus|C47D36|5B9098
+lambeosaurus|427F79|DAA849
+tsintaosaurus|9466A3|E1AE78
+edmontosaurus|6D8940|E3C582
+iguanodon|3D7397|D5A453
+diplodocus|467B85|E8BA74
+brachiosaurus|AA6B48|E9D09E
+apatosaurus|816587|BDCF8D
+mamenchisaurus|B69B39|4E8379
+argentinosaurus|566B9E|C0A07C
+plesiosaurus|358C9B|CCE2C7
+elasmosaurus|6F5BB0|E0B47E
+mosasaurus|2D605B|C6D394
+ichthyosaurus|426EAD|E1DCAD
+dunkleosteus|B46A37|829B9E
+lystrosaurus|7E8D42|E4C388
+smilodon|D0A142|77513F
+mammoth|865037|D8A26B
+woolly_rhino|807265|C7B696
+megatherium|9B703E|E2CA91
+glyptodon|5E7C78|D3AC70
+megaceros|A76C4B|E1C193
+dodo|75829A|E1BD87
+moa|897748|D5BC88
+'''
+PALETTES={k:(a,b) for k,a,b in (line.split('|') for line in _ROWS.strip().splitlines())}
+COLORS=MappingProxyType({k:'#'+p[0] for k,p in PALETTES.items()})
+
+def _leg(b,top,bottom,c,r=3):
+    b.tube([top,((top[0]+bottom[0])*.5,(top[1]+bottom[1])*.5,top[2]+1),bottom],r,c)
+    b.ball((bottom[0]+1,bottom[1]-1,bottom[2]),(r*1.5,r*.7,r*1.3),c)
+
+def _spots(b,c,base=(-15,0,7),rows=2,count=8):
+    for i in range(count):
+        for j in range(rows):b.ball((base[0]+i*4,base[1]+j*4,base[2]),(1.5,1.2,.45),c)
+
+def _tail(b,points,c,r=2):
+    b.tube(points,r,c);cone(b,points[-2],points[-1],r,c)
+
+def _hadrosaur(b,k,c,a,ivory):
+    if k in {'corythosaurus','lambeosaurus','tsintaosaurus'}:
+        head(b,(5,-3,0),(19,13,10),c,a);b.ball((22,-10,4),(10,4.5,7),a)
+        b.tube([(-8,-9,-2),(-20,-23,-4),(-14,-35,-5)],8,c)
+        if k=='corythosaurus':
+            b.ball((-5,21,-1),(13,20,5),a)
+            for j in range(5):b.tube([(-11+j*3,13,9),(-8+j*2,23,7)],.35,c)
+        elif k=='lambeosaurus':
+            b.mesh([(-14,10,-3),(4,12,-3),(10,30,-3),(-2,29,-3),(-10,20,-3),(-14,10,4),(4,12,4),(10,30,4),(-2,29,4),(-10,20,4)],
+                   (0,1,2,0,2,3,0,3,4,5,7,6,5,8,7,5,9,8,0,5,6,0,6,1,1,6,7,1,7,2,2,7,8,2,8,3,3,8,9,3,9,4,4,9,5,4,5,0),a)
+            b.tube([(-8,17,-1),(-23,25,-1)],2.8,a)
+        else:
+            b.ball((-6,16,0),(9,16,4),a);b.ball((-2,28,0),(12,7,4),a)
+            b.tube([(0,9,5),(3,22,5)],.7,c)
+    else:
+        b.ball((-6,0,0),(23,14,10),c);_tail(b,[(-26,2,0),(-39,9,-3),(-49,18,-4)],c,3)
+        if k=='edmontosaurus':
+            b.tube([(12,3,0),(23,-4,0),(30,-14,1)],5,c);head(b,(33,-14,1),(10,5,6),c,a)
+            b.ball((41,-15,3),(7,2.3,6),a)
+            for z in (-7,7):
+                _leg(b,(-15,-7,z),(-19,-28,z),c,3.5);_leg(b,(10,-7,z),(17,-24,z),c,2.7)
+            _spots(b,a,(-20,3,9),2,7)
+        else:
+            b.tube([(7,7,0),(13,22,0)],5,c);head(b,(19,24,1),(10,6,6),c,a)
+            for z in (-5,6):_leg(b,(-10,-6,z),(-3,-29,z+2),c,4)
+            for z in (-3,8):
+                b.tube([(8,11,z),(19,2,z),(28,8,z)],2,c);cone(b,(25,7,z),(25,17,z+2),2.2,ivory)
+
+def _sauropod(b,k,c,a):
+    if k=='brachiosaurus':
+        b.ball((-9,-11,0),(24,14,11),c)
+        b.tube([(7,-4,0),(12,12,0),(15,32,0),(21,49,0)],6,c);head(b,(25,49,0),(6,5,4),c,a)
+        for z in (-7,7):_leg(b,(-22,-17,z),(-23,-37,z),c,4);_leg(b,(8,-11,z),(10,-37,z),c,4.5)
+        _tail(b,[(-29,-10,-2),(-44,-8,-3),(-52,0,-3)],c,2)
+    elif k=='mamenchisaurus':
+        b.ball((-23,-10,0),(19,12,10),c)
+        b.tube([(-9,-6,0),(5,6,0),(23,19,0),(44,24,0),(57,19,0)],4,c);head(b,(60,19,0),(6,4,4),c,a)
+        for z in (-6,6):_leg(b,(-33,-17,z),(-35,-34,z),c,3);_leg(b,(-12,-16,z),(-5,-32,z),c,3)
+        _tail(b,[(-39,-7,0),(-55,1,-2),(-65,15,-3)],c,2)
+    elif k=='argentinosaurus':
+        # Low viewpoint and broad foreground limbs emphasize mass rather than another side outline.
+        b.ball((0,2,-2),(24,22,18),c);b.tube([(12,16,-6),(16,35,-9),(10,47,-12)],6,c);head(b,(9,48,-11),(6,5,5),c,a)
+        for x,z in [(-15,12),(15,12),(-15,-10),(15,-10)]:_leg(b,(x,-10,z),(x,-38,z+3),c,5)
+        _tail(b,[(-14,10,-12),(-31,20,-18),(-40,29,-20)],c,3)
+        for x in (-15,15):b.ball((x,-37,17),(6,2,3),a)
+    elif k=='diplodocus':
+        b.ball((-12,-5,0),(23,12,10),c)
+        b.tube([(6,-3,0),(20,2,0),(33,9,0),(42,7,0)],3.6,c);head(b,(47,7,0),(6,3.5,4),c,a)
+        _tail(b,[(-31,-3,0),(-49,4,0),(-59,20,0),(-48,35,1),(-31,39,1)],c,2)
+        for z in (-6,6):_leg(b,(-23,-12,z),(-29,-31,z),c,3);_leg(b,(2,-12,z),(11,-28,z),c,3)
+    else:
+        b.ball((-9,-8,0),(27,15,12),c);b.tube([(12,0,0),(21,15,0),(15,33,0),(3,40,0)],6,c)
+        head(b,(-2,40,0),(7,4,4),c,a);_tail(b,[(-33,-7,0),(-50,-2,-3),(-60,10,-5)],c,2.8)
+        for z in (-7,7):_leg(b,(-23,-17,z),(-19,-37,z),c,4);_leg(b,(9,-16,z),(16,-31,z),c,4)
+    _spots(b,a,(-22,3,10),1,6)
+
+def _marine(b,k,c,a,ivory):
+    if k in {'plesiosaurus','elasmosaurus'}:
+        b.ball((-5,-8,0),(18,10,10),c)
+        if k=='elasmosaurus':neck=[(8,-3,0),(21,11,0),(18,32,0),(2,43,0),(-10,35,1)]
+        else:neck=[(9,-3,0),(21,6,0),(25,19,0)]
+        b.tube(neck,3.1,c);head(b,neck[-1],(6,3.5,4),c,a)
+        for x in (-17,7):
+            for z in (-1,1):b.blade((x,-8,z*6),z*(.9 if k=='plesiosaurus' else 1.8),5,25,a,6)
+        _tail(b,[(-20,-8,0),(-31,-3,-2),(-38,7,-3)],c,2)
+    elif k=='mosasaurus':
+        b.tube([(-34,-15,-2),(-20,-8,0),(-2,1,0),(20,13,0)],8,c)
+        head(b,(26,15,1),(17,7,7),c,a);b.ball((28,4,3),(17,3,6),a)
+        for j in range(9):cone(b,(17+j*2,10,7),(17+j*2,5,7),.7,ivory)
+        for x in (-17,6):b.blade((x,-4,6),1.4,5,22,c,3)
+        _tail(b,[(-31,-14,-2),(-47,-9,-3),(-54,6,-3)],c,4)
+        b.blade((-51,1,-3),-.3,7,21,a,3)
+    elif k=='ichthyosaurus':
+        b.ball((-4,0,0),(24,10,9),c);head(b,(26,2,0),(17,3.3,4),c,a)
+        b.blade((-7,6,0),.1,7,20,c,2)
+        for z in (-1,1):b.blade((-2,-3,z*5),z*1.5,4,22,a,5)
+        _tail(b,[(-26,0,0),(-40,4,0)],c,3)
+        for s in (-1,1):cone(b,(-39,4,0),(-45,s*19,0),4,a)
+    else:
+        # Armoured fish jaw portrait with actual open cutting plates.
+        b.ball((-7,5,-3),(22,23,13),c);b.ball((8,14,2),(19,12,12),a)
+        b.ball((11,-18,3),(20,5,11),c)
+        for x in (-1,17):cone(b,(x,4,12),(x,-7,11),3,ivory);cone(b,(x,-13,12),(x,-6,12),2.6,ivory)
+        for j in range(4):b.tube([(-24+j*5,-2,8),(-14+j*5,25,8)],.7,c)
+        eye(b,(9,18,12),2)
+
+def _mammal(b,k,c,a,ivory):
+    if k=='mammoth':
+        b.ball((-8,0,0),(26,24,16),c);b.ball((18,14,2),(15,20,14),c)
+        b.tube([(27,4,8),(33,-11,12),(27,-27,14),(12,-32,15)],4,c)
+        for z in (-4,13):b.tube([(23,2,z),(40,-5,z),(49,5,z),(48,20,z)],1.7,ivory)
+        for x in (-23,4):
+            for z in (-10,10):_leg(b,(x,-12,z),(x+3,-36,z),c,4.5)
+        for j in range(12):b.tube([(-29+j*4,9,11),(-30+j*4,-5,13)],.6,a)
+    elif k=='woolly_rhino':
+        b.ball((-10,0,0),(25,17,13),c);head(b,(24,-3,2),(15,12,10),c,a)
+        cone(b,(34,4,3),(39,34,4),4,ivory);cone(b,(24,9,2),(25,23,2),3,a)
+        for x in (-24,5):
+            for z in (-8,8):_leg(b,(x,-11,z),(x-3,-30,z),c,3.5)
+        for j in range(9):b.tube([(-26+j*5,8,11),(-28+j*5,-1,13)],.6,a)
+    elif k=='smilodon':
+        head(b,(0,5,0),(18,20,12),c,a);b.ball((0,-10,8),(13,9,8),a)
+        for s in (-1,1):
+            b.ball((s*13,20,-2),(5,6,4),c);eye(b,(s*8,9,11),1.4)
+            cone(b,(s*9,-4,15),(s*10,-28,16),2.6,ivory)
+        b.ball((0,-27,-7),(23,15,13),c);_spots(b,rgb('664D3B'),(-14,3,12),2,8)
+    elif k=='megatherium':
+        b.ball((-2,1,0),(17,28,15),c);head(b,(3,32,0),(11,10,9),c,a)
+        for s in (-1,1):
+            b.tube([(s*13,15,0),(s*26,30,3),(s*23,43,5)],4,c)
+            for j in range(3):cone(b,(s*(20+j*3),43,6),(s*(18+j*3),51,8),.9,ivory)
+            _leg(b,(s*10,-14,0),(s*17,-36,5),c,5)
+        _tail(b,[(-7,-21,-8),(-21,-34,-7),(-36,-34,-3)],c,4)
+    elif k=='glyptodon':
+        b.ball((0,2,0),(30,22,22),c)
+        for j in range(9):
+            t=-1.2+j*.3
+            for m in range(7):
+                q=-1.15+m*.38;b.ball((29*math.sin(t)*math.cos(q),2+22*math.cos(t)*math.cos(q),22*math.sin(q)),(3,2,3),a)
+        head(b,(32,-11,0),(8,6,6),c,a)
+        for x in (-18,18):
+            for z in (-12,12):_leg(b,(x,-10,z),(x,-22,z),c,3)
+        _tail(b,[(-28,-9,0),(-40,-7,0),(-49,1,0)],c,3)
+    elif k=='megaceros':
+        head(b,(0,0,0),(9,16,9),c,a);b.tube([(0,-10,0),(0,-33,0)],8,c)
+        for s in (-1,1):
+            b.tube([(s*6,12,0),(s*16,24,0),(s*31,30,0),(s*44,28,0)],1.7,a)
+            b.blade((s*14,22,0),s*.8,10,25,a,2)
+            for j in range(7):cone(b,(s*(17+j*4),27,0),(s*(18+j*5),37+5*math.sin(j),0),1.3,ivory)
+    else:
+        b.ball((-7,-6,0),(22,14,12),c);head(b,(18,-5,0),(12,10,10),c,a)
+        for s in (-1,1):cone(b,(24,-11,s*7),(29,-21,s*7),2,ivory)
+        for x in (-18,5):
+            for z in (-7,7):_leg(b,(x,-13,z),(x+3,-27,z),c,3)
+        b.ball((27,0,2),(5,5,5),a)
+
+def _bird(b,k,c,a,ivory):
+    if k=='dodo':
+        b.ball((-8,-6,0),(21,23,16),c);b.tube([(5,4,0),(12,19,0)],5,c)
+        head(b,(16,22,0),(10,9,8),c,a);b.ball((29,19,1),(11,5,5),a)
+        cone(b,(36,20,1),(36,12,1),3,rgb('414650'))
+        b.ball((-16,-4,13),(11,10,3),a)
+        for j in range(6):b.blade((-23,3,0),1.7+j*.1,2,12,ivory,3)
+        for z in (-6,6):_leg(b,(-6,-21,z),(-3,-36,z+2),a,2)
+    else:
+        b.ball((-10,-3,0),(17,22,13),c);b.tube([(0,7,0),(6,24,0),(3,41,0)],4,c)
+        head(b,(8,43,0),(7,6,5),c,a);cone(b,(13,42,2),(22,40,2),3,a)
+        _leg(b,(-16,-18,5),(-25,-44,9),a,2.5);_leg(b,(-3,-18,-5),(13,-35,-4),a,2.5)
+        for j in range(11):b.tube([(-24+j*2.7,3,10),(-23+j*2.6,-15,12)],.5,a)
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key;c=rgb(PALETTES[k][0]);a=rgb(PALETTES[k][1]);ivory=rgb('EEE0B9');b=_Builder(c)
+    if k in {'corythosaurus','lambeosaurus','tsintaosaurus','edmontosaurus','iguanodon'}:_hadrosaur(b,k,c,a,ivory)
+    elif k in {'diplodocus','brachiosaurus','apatosaurus','mamenchisaurus','argentinosaurus'}:_sauropod(b,k,c,a)
+    elif k in {'plesiosaurus','elasmosaurus','mosasaurus','ichthyosaurus','dunkleosteus'}:_marine(b,k,c,a,ivory)
+    elif k in {'dodo','moa'}:_bird(b,k,c,a,ivory)
+    else:_mammal(b,k,c,a,ivory)
+    poses={'corythosaurus':(.08,-.25,.08),'lambeosaurus':(.1,.18,-.1),'tsintaosaurus':(.15,-.3,.1),
+           'argentinosaurus':(-.15,.5,.05),'glyptodon':(.65,-.3,-.1),'megaceros':(.1,0,0),
+           'plesiosaurus':(.65,-.25,.3),'elasmosaurus':(.4,.2,-.25),'ichthyosaurus':(.3,-.1,.3),
+           'smilodon':(.12,.05,0),'mammoth':(.15,-.45,.1),'woolly_rhino':(.1,.25,-.15)}
+    parts=_copy_pose(b.finish(),poses.get(k,(.15,-.2,.05)))
+    points=np.concatenate([v[:,:3] for (v,ix),t,m,r in parts]);lo=points.min(0);hi=points.max(0);mid=(lo+hi)/2;scale=66/max(hi-lo)
+    out=[]
+    for (v,ix),t,m,r in parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-mid)*scale;out.append(((v,ix),t,m,r))
+    return out
--- before/src/paleo_visual46.py
+++ after/src/paleo_visual46.py
@@ -0,0 +1,184 @@
+"""고생물의 식별 구조와 서로 다른 대표 구도. 색은 예술적 해석입니다."""
+import math
+import numpy as np
+from types import MappingProxyType
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+
+_ROWS='''
+tyrannosaurus|A44838|E6AF56|jaw
+allosaurus|388B82|E6B84F|stride
+spinosaurus|DA7832|396FA2|sail
+baryonyx|315E85|91BEA3|snout
+carnotaurus|A82F55|E9A36D|bull
+dilophosaurus|D2A936|7B3F88|doublecrest
+ceratosaurus|6657AC|E4A73B|nosehorn
+cryolophosaurus|268A9A|DB5969|comb
+velociraptor|C47532|61A698|featherhead
+deinonychus|72743A|D8A136|leap
+microraptor|303D78|6EBECB|fourwings
+archaeopteryx|B63E5F|E8B34E|wing
+oviraptor|7B4E9B|E6B46F|beakcrest
+gigantoraptor|3C8E82|EC9867|tallfeather
+therizinosaurus|99612D|DDB452|claws
+deinocheirus|427C9E|BFD57A|duckhump
+gallimimus|DB8943|F1D190|ostrich
+compsognathus|789C35|DDCF79|coil
+triceratops|4B909B|E9BB76|threehorn
+styracosaurus|B5446B|E5AF43|spikefrill
+pachyrhinosaurus|618B4B|D6AD7F|boss
+protoceratops|CF754B|EEE0A0|lowfrill
+psittacosaurus|6471AC|E4AD6F|parrot
+stegosaurus|398579|DA5C68|plates
+kentrosaurus|946191|D9B349|spikes
+ankylosaurus|9C7D38|7CB4AE|club
+edmontonia|4E7993|D9AE72|armour
+pachycephalosaurus|A15F6F|D5B9E9|dome
+parasaurolophus|D2AB38|4D8F88|tubecrest
+'''
+DESIGNS={}
+for line in _ROWS.strip().splitlines():
+    k,c,a,kind=line.split('|');DESIGNS[k]=(c,a,kind)
+COLORS=MappingProxyType({k:'#'+v[0] for k,v in DESIGNS.items()})
+
+def rgb(value):return tuple((int(value[i:i+2],16)/255)**2.2 for i in (0,2,4))
+
+def cone(b,start,tip,r,color):
+    start=np.asarray(start,float);tip=np.asarray(tip,float);axis=tip-start;axis/=np.linalg.norm(axis)
+    tangent=np.cross(axis,(0,0,1) if abs(axis[2])<.9 else (0,1,0));tangent/=np.linalg.norm(tangent)
+    other=np.cross(axis,tangent)
+    pts=[tuple(start+r*(math.cos(a)*tangent+math.sin(a)*other)) for a in np.linspace(0,math.tau,9)[:-1]]+[tuple(tip)]
+    ix=[]
+    for j in range(8):ix.extend((j,(j+1)%8,8))
+    b.mesh(pts,ix,color)
+
+def eye(b,pos,size=1.1):
+    b.ball(pos,(size,size,size*.6),rgb('141D25'))
+    b.ball((pos[0]-.2,pos[1]+.3,pos[2]+size*.55),(.28,.28,.18),rgb('FFF0CA'))
+
+def head(b,pos,scale,c,belly,mouth=True):
+    x,y,z=pos;sx,sy,sz=scale;b.ball(pos,scale,c)
+    if mouth:b.tube([(x+sx*.18,y-sy*.42,z+sz*.83),(x+sx*.88,y-sy*.23,z+sz*.68)],.35,rgb('352B37'))
+    eye(b,(x+sx*.15,y+sy*.37,z+sz*.88))
+
+def feet(b,hip,ankle,width,c):
+    b.tube([hip,((hip[0]+ankle[0])*.5,ankle[1]+7,hip[2]+2),ankle],width,c)
+    b.ball((ankle[0]+3,ankle[1]-.5,ankle[2]+1),(6,width*1.1,width*1.2),c)
+
+def runner(b,c,a,kind):
+    # Explicit body proportions and gestures instead of the old identical fish body.
+    sizes={'stride':(19,11,8),'sail':(23,10,9),'nosehorn':(17,12,9),
+           'leap':(17,8,7),'tallfeather':(14,15,8),'duckhump':(22,15,11),
+           'ostrich':(15,8,7),'coil':(12,7,6),'parrot':(13,12,8),'tubecrest':(20,13,9)}
+    scale=sizes[kind];b.ball((-5,2,0),scale,c);b.ball((1,-2,5),(scale[0]*.65,scale[1]*.65,scale[2]*.7),a)
+    if kind=='coil':tail=[(-15,2,0),(-29,10,0),(-33,24,1),(-24,30,2),(-14,28,2)]
+    elif kind=='leap':tail=[(-17,4,0),(-30,16,-1),(-39,25,-2)]
+    else:tail=[(-20,2,0),(-31,6,-2),(-42,13,-4)]
+    b.tube(tail,2.3,c);cone(b,tail[-2],tail[-1],2.4,c)
+    tall=kind in {'ostrich','tallfeather','duckhump','tubecrest'}
+    neck=[(5,6,0),(12,17,0),(14,30 if tall else 21,0)]
+    b.tube(neck,4.3 if tall else 5.5,c)
+    hp=(20,neck[-1][1]+2,1);hs=(10 if kind in {'duckhump','sail'} else 7,4.2 if kind in {'ostrich','duckhump'} else 6,5)
+    head(b,hp,hs,c,a)
+    if kind=='leap':
+        feet(b,(-12,-3,3),(-23,-17,9),3,c);feet(b,(2,-4,-3),(18,-12,-3),2.5,c)
+        cone(b,(-19,-17,11),(-15,-8,12),1.8,rgb('EFE2BB'))
+    elif kind=='ostrich':
+        feet(b,(-9,-4,4),(-21,-27,5),1.8,c);feet(b,(3,-4,-3),(20,-16,-1),1.6,c)
+    else:
+        feet(b,(-10,-4,4),(-9,-25,7),3,c);feet(b,(2,-4,-4),(8,-22,-3),2.7,c)
+    arms=13 if kind in {'duckhump','tallfeather'} else 10
+    for z in (-4,6):b.tube([(8,8,z),(15,2,z+2),(arms+9,6,z+4)],1.6,c)
+    if kind=='sail':
+        for j in range(11):
+            x=-23+j*4;height=13+17*math.sin((j+1)*math.pi/12)
+            cone(b,(x,10,0),(x+2,height,0),3.2,a)
+    if kind=='nosehorn':cone(b,(25,hp[1]+5,1),(29,hp[1]+15,1),3,a)
+    if kind=='duckhump':b.ball((-10,13,-1),(15,13,7),a)
+    if kind=='tallfeather':
+        for j in range(8):b.blade((12,1,7),-.5+j*.11,1.5,17,a,3)
+    if kind=='tubecrest':b.tube([(16,hp[1]+5,0),(9,hp[1]+16,0),(-4,hp[1]+23,0)],3,a)
+    if kind=='parrot':
+        b.ball((24,hp[1],3),(4,5,4),a)
+        for j in range(12):cone(b,(-20-j,8+j*.4,0),(-23-j,19+j*.3,0),.55,a)
+
+def geometry(spec,color,base_parts):
+    _,accent,kind=DESIGNS[spec.key];c=color;a=rgb(accent);ivory=rgb('EDE0BE');dark=rgb('273C45');b=_Builder(c)
+    if kind in {'stride','sail','nosehorn','leap','tallfeather','duckhump','ostrich','coil','parrot','tubecrest'}:
+        runner(b,c,a,kind)
+    elif kind in {'jaw','snout','bull','doublecrest','comb','featherhead','beakcrest','dome'}:
+        # Different close portraits expose the relevant skull structure.
+        if kind=='snout':
+            head(b,(0,3,0),(28,9,9),c,a);b.ball((-17,-13,-3),(8,17,8),c)
+            for j in range(9):cone(b,(-5+j*3,-3,7),(-4+j*3,-8,7),.7,ivory)
+        elif kind=='jaw':
+            head(b,(-1,12,0),(22,15,11),c,a);b.ball((1,-13,1),(23,5,10),a)
+            for j in range(10):
+                x=-17+j*4;cone(b,(x,3,9),(x,-3,9),1,ivory);cone(b,(x,-9,9),(x,-5,9),.8,ivory)
+            b.ball((-18,-17,-5),(10,16,8),c)
+        elif kind=='bull':
+            b.ball((0,2,0),(18,20,11),c);b.ball((0,-10,8),(15,10,8),a)
+            for s in (-1,1):cone(b,(s*13,16,1),(s*24,28,2),4,ivory);eye(b,(s*11,5,10),1.7)
+        else:
+            head(b,(3,0,0),(15,13,10),c,a);b.tube([(-7,-8,-4),(-13,-21,-3),(-10,-32,-3)],7,c)
+            if kind=='doublecrest':
+                for z in (-4,5):b.blade((-9,8,z),-.5,5,26,a,1)
+            elif kind=='comb':
+                for j in range(9):b.ball((-11+j*3,14+6*math.sin(j*math.pi/8),1),(2,5,2),a)
+            elif kind=='featherhead':
+                for j in range(14):b.blade((-12,-6,-2),1+j*.07,1.5,23-j*.5,a,4)
+            elif kind=='beakcrest':
+                b.blade((-6,10,1),-.25,7,22,a,2);b.ball((18,-3,3),(7,8,7),a)
+            else:b.ball((0,14,0),(16,12,11),a)
+    elif kind in {'fourwings','wing','claws'}:
+        b.ball((0,0,0),(9,17,7),c);head(b,(2,23,0),(7,7,6),c,a)
+        for s in (-1,1):
+            if kind=='claws':
+                b.tube([(s*6,10,2),(s*20,3,4),(s*26,-5,7)],3,c)
+                for j in range(3):b.tube([(s*(22+j*3),-5,8),(s*(24+j*3),-15,10),(s*(20+j*3),-29,11)],.9,ivory)
+            else:
+                b.tube([(s*6,8,0),(s*20,17,0),(s*34,20,0)],2,c)
+                for j in range(11):b.blade((s*(8+j*2.4),9+j*.8,0),s*(.8+j*.035),2,24-j*.7,a,4)
+                if kind=='fourwings':
+                    for j in range(8):b.blade((s*(4+j*1.5),-12,0),s*(1.8+j*.06),1.6,20,a,3)
+            feet(b,(s*5,-10,0),(s*10,-26,0),1.8,c)
+        b.tube([(0,-10,-2),(-4,-22,-2),(-10,-35,-2)],2,c)
+    elif kind in {'threehorn','spikefrill','boss'}:
+        b.ball((0,8,-3),(24,25,5),a);b.ball((0,-7,4),(15,20,11),c)
+        b.ball((0,-24,12),(9,6,7),a)
+        for s in (-1,1):eye(b,(s*10,-2,13),1.7)
+        if kind=='threehorn':
+            for s in (-1,1):cone(b,(s*11,5,9),(s*18,31,16),3.5,ivory)
+            cone(b,(0,-10,14),(0,1,26),2.5,ivory)
+        elif kind=='spikefrill':
+            for j in range(9):
+                t=j*math.pi/8;cone(b,(22*math.cos(t),8+22*math.sin(t),-3),(34*math.cos(t),8+35*math.sin(t),-2),2,ivory)
+            cone(b,(0,-8,14),(0,10,29),4,ivory)
+        else:
+            b.ball((0,-4,14),(12,8,7),a)
+            for j in range(10):t=j*math.tau/10;b.ball((21*math.cos(t),8+23*math.sin(t),1),(3,3,2),c)
+    else:
+        # Low quadrupeds, plated flanks and armoured top views are distinct from runners.
+        body=(24,9,13) if kind in {'club','armour'} else (24,12,9)
+        b.ball((-2,0,0),body,c)
+        for x,z in ((-17,-6),(14,-6),(-15,7),(16,7)):feet(b,(x,-3,z),(x+2,-21,z),3,c)
+        head(b,(28,-2,0),(9,6,6),c,a);b.tube([(-23,0,0),(-34,4,0),(-43,10,1)],2.5,c)
+        if kind=='lowfrill':b.ball((20,5,0),(6,15,10),a);b.ball((36,-5,1),(5,5,5),a)
+        elif kind in {'plates','spikes'}:
+            for j in range(10):
+                x=-23+j*5;h=12+10*math.sin(j*math.pi/10)
+                if kind=='spikes' and j<5:cone(b,(x,7,2),(x-6,h+7,4),2.5,a)
+                else:
+                    b.mesh([(x-4,9,-2),(x+4,9,-2),(x+2,h,0),(x-4,9,2),(x+4,9,2)],(0,1,2,3,2,4,0,2,3,1,4,2),a)
+            for z in (-3,3):cone(b,(-38,6,z),(-46,20,z*2),1.5,ivory)
+        else:
+            for row in range(4):
+                for j in range(7):b.ball((-20+j*6,7+4*math.sin(j*.5),-9+row*6),(3,2.5,3),a)
+            if kind=='club':b.ball((-42,10,1),(7,5,6),a)
+            else:
+                for s in (-1,1):
+                    for j in range(4):cone(b,(12-j*7,4,s*11),(13-j*8,7,s*24),2.3,ivory)
+    poses={'threehorn':(.08,-.10,-.15),'spikefrill':(.1,.35,.25),'boss':(.08,-.24,.22),
+        'club':(.73,-.12,-.20),'armour':(.62,.28,.18),'jaw':(.1,-.18,-.15),'fourwings':(.1,.2,.4),
+        'wing':(.1,-.25,-.45),'plates':(.1,-.16,-.06),'spikes':(.2,.4,.15),'claws':(.05,.18,.1)}
+    return _copy_pose(b.finish(),poses.get(kind,(.10,-.20,.12)))
--- before/src/pasta_visual46.py
+++ after/src/pasta_visual46.py
@@ -0,0 +1,81 @@
+"""파스타마다 다른 반죽 색과 형태를 읽을 수 있는 대표 구도.
+
+색은 채소 반죽에서 착안한 표현이며 실제 음식의 정해진 색을 주장하지 않는다.
+같은 소재의 여러 조각은 한 소재로 유지하며 새 소재 수에 포함하지 않는다.
+"""
+import numpy as np
+from types import MappingProxyType
+from botanical_visual46 import _copy_pose, geometry as _base_geometry
+
+# key | dough pigment | x/y/z pose | layout
+# Individually composed, no shared rainbow patches or hash-derived appearance.
+_ROWS='''
+ravioli|DC642F|-.18,.25,-.30|single
+farfalle|66AB44|.35,-.20,.50|single
+fusilli|B94565|.10,.42,-.60|single
+penne|DAB146|.22,.55,.40|pair
+lasagna|CF3B35|-.22,.12,-.22|single
+conchiglie|F09639|.40,-.25,.26|single
+orecchiette|819735|.38,.25,-.40|fan
+rigatoni|714C78|.48,.30,-.40|single
+spaghetti|E76E36|.26,-.15,.16|single
+tortellini|52A18A|.46,.18,.36|single
+tagliatelle|D49E29|.30,.35,-.27|single
+pappardelle|B83B55|-.26,.42,.48|single
+cannelloni|CE7539|.42,-.30,.34|single
+rotelle|5F963B|.42,.26,-.30|single
+radiatori|EEC255|.26,.38,.25|single
+cavatappi|437F80|.18,.45,-.55|single
+gemelli|A86796|.32,.15,.30|single
+strozzapreti|DA6A31|.15,.30,-.32|single
+garganelli|AC444D|.42,.55,.50|single
+campanelle|81A644|.48,-.26,-.42|single
+mafaldine|A76C36|.36,.18,.60|single
+stelline|E9B329|.52,.15,-.20|single
+anellini|457D91|.35,.40,.40|single
+risoni|BD7250|.16,.20,-.55|grains
+fregola|B67F28|.28,-.35,.18|single
+gnocchi|8A568C|.35,.20,.40|trio
+cavatelli|5F9D73|.36,-.30,-.50|single
+trofie|B95537|.24,.45,.36|pair
+busiate|A0AA43|.32,-.15,-.40|single
+casarecce|4D7683|.42,.30,.25|pair
+'''
+DESIGNS={}
+for line in _ROWS.strip().splitlines():
+    key,pigment,pose,layout=line.split('|')
+    DESIGNS[key]={'color':'#'+pigment,'pose':tuple(map(float,pose.split(','))),'layout':layout}
+COLORS=MappingProxyType({k:d['color'] for k,d in DESIGNS.items()})
+
+def _pigment(value):
+    return tuple((int(value[i:i+2],16)/255)**2.2 for i in (1,3,5))
+
+def geometry(spec,color,base_parts):
+    design=DESIGNS[spec.key]
+    parts=_base_geometry(spec,color,base_parts)
+    # Tint only the dough, retaining filling, tomato, herb and toasted detail.
+    tinted=[]
+    for mesh,old,metal,rough in parts:
+        c=np.asarray(old)
+        cream=(min(c)>.50 and max(c)-min(c)<.30)
+        dough=(not cream and c[0]>.34 and c[1]>.23 and c[2]<c[1]*.85 and c[0]<c[1]*2.6)
+        tinted.append((mesh,color if dough else old,metal,max(.54,rough)))
+    layout=design['layout']
+    if layout=='pair':
+        parts=_copy_pose(tinted,design['pose'],(.67,)*3,(-12,5,0))
+        parts+=_copy_pose(tinted,(-.15,-.35,-.40),(.48,)*3,(15,-15,4))
+    elif layout=='fan':
+        parts=[]
+        for pose,position in [((.5,.15,-.5),(-16,-9,0)),((.3,-.3,.4),(15,-5,1)),((.7,.1,0),(0,17,-2))]:
+            parts+=_copy_pose(tinted,pose,(.52,)*3,position)
+    elif layout=='grains':
+        parts=[]
+        for pose,scale,position in [((.1,.1,-.65),.65,(-13,4,0)),((.2,.3,.30),.50,(12,16,1)),((.1,-.4,-.50),.40,(12,-17,2))]:
+            parts+=_copy_pose(tinted,pose,(scale,)*3,position)
+    elif layout=='trio':
+        parts=[]
+        for angle,position in [(-.5,(-16,-11,0)),(.4,(13,-7,3)),(.1,(-1,17,-1))]:
+            parts+=_copy_pose(tinted,(.4,.25,angle),(.53,)*3,position)
+    else:
+        parts=_copy_pose(tinted,design['pose'])
+    return parts
--- before/src/pastry_scenes46.py
+++ after/src/pastry_scenes46.py
@@ -0,0 +1,305 @@
+"""납작한 과자를 단면·깨진 가장자리·성형 결·실제 속재료로 다시 조형합니다."""
+import math
+import numpy as np
+from types import MappingProxyType
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+from paleo_visual46 import rgb
+
+PALETTES={
+ 'cannoli':('BB682D','79973F'),'churro':('DC9533','60332D'),
+ 'hotteok':('B35B27','DABA68'),'financier':('D69C3A','617F40'),
+ 'bungeoppang':('E9A044','AE354C'),'palmiers':('C97336','E9C28A'),
+ 'kouign_amann':('BE5428','E3B13D'),'stroopwafel':('B97634','D9B47A'),
+ 'biscotti':('D6BC82','6C9856'),'madeleine':('E8B840','DFBBDD'),
+ 'tuille':('E4C58B','503139'),'ladyfinger':('E6C274','9C5940'),
+ 'polvoron':('D3E0A0','A44C69'),'shortbread':('E4BC40','4D7F89'),
+ 'galette_bretonne':('BA7B24','E8CB77'),'cigarette_cookie':('E2B56F','5C3234'),
+ 'waffle':('CE8B35','5D648C'),'cupcake':('5279AE','C487CD'),
+ 'cream_puff':('C58A48','F2D796'),'eclair':('66372B','D35972'),
+ 'baklava':('D8B44A','719344'),'sfogliatella':('D99037','EED4AB'),
+ 'canele':('853B2B','D2A35B'),'pastel_de_nata':('D79B37','F2D071'),
+ 'linzer_cookie':('DCA66B','B92C62'),'florentine':('A65E39','E3A048'),
+ 'macaron':('D44186','83BC9D'),'amaretti':('AF773E','EEE0B7'),
+ 'meringue':('F2EADB','D55E94'),'fortune_cookie':('DCAD61','F1E0B2')}
+COLORS=MappingProxyType({k:'#'+v[0] for k,v in PALETTES.items()})
+
+def _disc(b,pos,r,h,c):
+    b.ball(pos,(r,r,h),c)
+
+def _crumbs(b,pos,extent,n,c):
+    for j in range(n):
+        t=j*2.39996323;r=math.sqrt((j+.5)/n)
+        b.ball((pos[0]+extent[0]*r*math.cos(t),pos[1]+extent[1]*r*math.sin(t),pos[2]+j%3*.4),(.6+j%3*.25,.7,.6),c)
+
+def _wafer(b,w,h,z,c,a):
+    b.box((0,0,z),(w,h,2.8),c)
+    for x in np.arange(-w/2+2,w/2,4):b.tube([(x,-h/2,z+1.6),(x,h/2,z+1.6)],.45,a)
+    for y in np.arange(-h/2+2,h/2,4):b.tube([(-w/2,y,z+1.6),(w/2,y,z+1.6)],.45,a)
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key;c,a=map(rgb,PALETTES[k]);cream=rgb('EFE1BA');dark=rgb('53312C');b=_Builder(c)
+    if k=='waffle':
+        _wafer(b,42,42,0,c,rgb('A8602E'))
+        for j in range(8):
+            x=-15+j%4*10;y=-15+j//4*10
+            b.ball((x,y,3),(3,3,.8),rgb('CC9E3E'))
+        # A lifted broken triangular corner shows airy batter and a berry glaze.
+        b.wedge([(0,0),(19,0),(0,19)],5,c)
+        for j in range(6):b.ball((10+j%3*3,17+j//3*3,5),(2,2,1),a)
+        b.tube([(-17,12,3),(-5,17,4),(12,12,4),(19,2,4)],1.4,cream)
+    elif k=='cupcake':
+        # A deep pleated wrapper, visible domed cake and piped colored cream.
+        b.profile([(0,-20),(12,-20),(18,6),(0,6)],color=c)
+        for j in range(20):
+            t=j*math.tau/20;b.tube([(12*math.cos(t),-20,12*math.sin(t)),(18*math.cos(t),6,18*math.sin(t))],.45,cream)
+        b.ball((0,6,0),(17,6,17),rgb('C59658'))
+        pts=[]
+        for t in np.linspace(0,math.tau*3.5,130):
+            r=15*(1-t/(math.tau*3.8));pts.append((r*math.cos(t),10+t*.85,r*math.sin(t)))
+        b.tube(pts,3.1,a)
+        for j in range(12):
+            t=j*2.4;b.ball((10*math.cos(t),13+j%5*3,10*math.sin(t)),(.7,.9,.7),rgb('F0CE72'))
+    elif k=='cream_puff':
+        # Open lid and piped cream expose an irregular choux cavity.
+        b.ball((0,0,0),(21,19,8),c);b.ball((0,0,6),(17,15,2),rgb('75512E'))
+        for j in range(13):
+            t=j*math.tau/13;b.ball((12*math.cos(t),11*math.sin(t),9),(5,5,4),cream)
+        q=_Builder(c);q.ball((0,0,0),(21,19,7),c)
+        for j in range(15):
+            t=j*2.4;q.ball((15*math.cos(t),13*math.sin(t),4),(4,4,3),a)
+        b.parts+=_copy_pose(q.finish(),(.7,.2,-.2),pos=(0,17,14))
+    elif k=='eclair':
+        b.ball((0,0,0),(10,32,6),rgb('CE9A57'))
+        b.ball((0,0,5),(9,31,2),c)
+        for j in range(9):b.ball((0,-24+j*6,7),(3,3,2),a)
+        for x in (-8,8):b.tube([(x,-23,1),(x,23,1)],1.5,cream)
+        b.ball((0,-28,0),(7,3,4),cream)
+        b.ball((0,-30,0),(3,1,2),rgb('C68B39'))
+    elif k=='baklava':
+        triangle=[(-22,-17),(22,-17),(0,23)]
+        for j in range(9):b.wedge(triangle,1.2,c if j%2 else cream,y=j*1.5)
+        for j in range(38):
+            y=j//7*5-14;x=(j%7-3)*(1-(y+14)/42)*5
+            b.ball((x,14,y),(1.3,.8,1.7),a if j%3 else rgb('966734'))
+        b.tube([(-19,13,-14),(0,13,19),(19,13,-14),(-19,13,-14)],.8,rgb('E3B24B'))
+    elif k=='sfogliatella':
+        # Many open thin, fan-shaped laminated shells around a cream opening.
+        for j in range(22):
+            r=5+j*.8;yy=-19+j*1.4
+            pts=[(r*math.cos(t),yy,r*.62*math.sin(t)) for t in np.linspace(0,math.pi,45)]
+            b.tube(pts,.6,c if j%3 else a)
+        b.ball((0,10,1),(15,3,6),cream)
+        for j in range(8):b.ball((-10+j*3,11,3),(.7,.7,.6),rgb('D59A42'))
+    elif k=='canele':
+        points=[];ix=[];n=48
+        for y,r in ((-19,18),(14,14),(20,11)):
+            for j in range(n):
+                t=j*math.tau/n;rr=r*(1+.10*math.cos(12*t));points.append((rr*math.cos(t),y,rr*math.sin(t)))
+        for q in range(2):
+            for j in range(n):o=q*n+j;p=q*n+(j+1)%n;ix.extend((o,p,o+n,p,p+n,o+n))
+        b.mesh(points,ix,c);b.ball((0,20,0),(11,1.5,11),a)
+        b.ball((0,21,0),(5,.7,5),rgb('5E2F28'))
+        # A cut wedge alongside exposes egg-yellow custard rather than another cylinder.
+        b.wedge([(19,-7),(31,-12),(35,10),(22,8)],18,a,y=-10)
+        _crumbs(b,(26,0,0),(4,8),10,cream)
+    elif k=='pastel_de_nata':
+        b.profile([(0,-8),(15,-8),(23,0),(25,8),(21,8),(17,-3),(0,-3)],color=c)
+        b.ball((0,5,0),(21,2.5,21),a)
+        for j in range(19):
+            t=j*2.4;r=3+j%5*3.3;b.ball((r*math.cos(t),7,r*math.sin(t)),(1+j%3,.5,1.5+j%2),rgb('83442B'))
+        for j in range(9):b.ring((0,-5+j*1.4,0),17+j*.75,.4,cream)
+    elif k=='linzer_cookie':
+        _disc(b,(0,0,-3),22,3,c);_disc(b,(0,0,0),21,1,a)
+        # A scalloped ring built around a true star-shaped open jam window.
+        for j in range(24):
+            t=j*math.tau/24;b.ball((17*math.cos(t),17*math.sin(t),3),(6,6,2.5),cream)
+        for j in range(5):
+            t=j*math.tau/5;b.box((6*math.cos(t),6*math.sin(t),3),(10,5,2),c,angle=t)
+        _crumbs(b,(0,0,6),(20,20),50,cream)
+    elif k=='florentine':
+        # Thin irregular nut lace with a visibly lifted chocolate-coated back.
+        _disc(b,(0,0,0),24,.9,c)
+        for j in range(65):
+            t=j*2.4;r=22*math.sqrt((j+.5)/65)
+            b.ball((r*math.cos(t),r*math.sin(t),1),(1.5,3,.6),a if j%4 else cream)
+        q=_Builder(dark);q.ball((0,0,0),(20,22,.8),dark)
+        for j in range(8):q.tube([(-16+j*4,-15,1),(-16+j*4,15,1)],.4,c)
+        b.parts+=_copy_pose(q.finish(),(.9,0,.45),pos=(17,16,9))
+    elif k=='macaron':
+        # Three disassembled layers reveal frilly feet and a thick green filling.
+        for z,cc in ((-9,c),(0,a),(12,c)):
+            b.ball((0,0,z),(21,21,4 if z else 2),cc)
+            if z:
+                for j in range(32):
+                    t=j*math.tau/32;b.ball((20*math.cos(t),20*math.sin(t),z-2),(1.6,1.6,1),rgb('ED83B1'))
+        b.tube([(-18,0,0),(-11,-12,0),(0,-17,0),(14,-8,0),(17,6,0)],1.7,cream)
+    elif k=='amaretti':
+        b.ball((0,0,0),(22,21,10),c)
+        # Deep branching fissures show a coarse, pale almond interior.
+        for j in range(7):
+            t=j*math.tau/7
+            pts=[(math.cos(t+math.sin(u*7)*.12)*u,math.sin(t+math.sin(u*7)*.12)*u,10*math.sqrt(max(0,1-(u/23)**2))+.3) for u in np.linspace(1,21,22)]
+            b.tube(pts,.9,a)
+        _crumbs(b,(0,0,10),(13,12),31,cream)
+    elif k=='meringue':
+        # A low eight-lobed piped nest distinguishes it from cupcake frosting.
+        for rad,y in ((20,-3),(14,0),(8,3)):
+            pts=[]
+            for t in np.linspace(0,math.tau,100):
+                r=rad+2*math.cos(t*8);pts.append((r*math.cos(t),y,r*math.sin(t)))
+            b.tube(pts,3,c)
+            b.tube([(x,y+2,z) for x,y,z in pts],.55,a)
+        b.ball((0,2,0),(5,1.3,5),a)
+    elif k=='fortune_cookie':
+        # A curved hollow folded disk, pinched centrally with a visible paper fortune.
+        pts=[];ix=[]
+        for j in range(17):
+            t=math.pi*j/16
+            for q in range(13):
+                u=-1+q/6;rr=23*math.sin(t)
+                pts.append((rr*u,22*math.cos(t),8*(1-u*u)+12*abs(math.cos(t))-.8*rr))
+        for j in range(16):
+            for q in range(12):o=j*13+q;ix.extend((o,o+1,o+13,o+1,o+14,o+13))
+        b.mesh(pts,ix,c)
+        b.tube([(-22*math.sin(t),22*math.cos(t),12*abs(math.cos(t))-.8*23*math.sin(t)) for t in np.linspace(0,math.pi,45)],1,a)
+        b.box((18,-3,-8),(26,7,.6),cream,angle=.25)
+        for j in range(5):b.box((13+j*3,-3,-7.5),(1,3,.2),dark)
+    elif k=='cannoli':
+        # A hollow irregular fried shell along x, not a filled orange cylinder.
+        points=[];ix=[];n=48
+        for x,r in ((-27,8),(-24,7.5),(22,7.5),(27,9)):
+            for j in range(n):
+                t=math.tau*j/n;points.append((x,r*math.cos(t),r*math.sin(t)))
+        for q in range(3):
+            for j in range(n):o=q*n+j;p=q*n+(j+1)%n;ix.extend((o,p,o+n,p,p+n,o+n))
+        b.mesh(points,ix,c)
+        for x in (-26,26):
+            b.ball((x,0,0),(5,7.2,7.2),cream)
+            for j in range(11):
+                t=j*2.4;b.ball((x+(-1 if x<0 else 1)*4,5*math.cos(t),5*math.sin(t)),(1.2,1.3,1.2),a if j%3 else dark)
+        for j in range(10):b.ball((-19+j*4,1,7.7),(.6,1,.3),cream)
+    elif k=='churro':
+        for q in range(3):
+            x=(q-1)*10;yy=(q%2)*10
+            for j in range(9):
+                t=j*math.tau/9;b.tube([(x+2.2*math.cos(t),-24+yy,2.2*math.sin(t)),(x+2.2*math.cos(t),27+yy,2.2*math.sin(t))],1.05,c)
+            _crumbs(b,(x,yy,3),(2,23),28,cream)
+        b.profile([(0,-4),(6,-4),(8,3),(7,4),(6,0),(0,0)],(24,-16,0),a)
+        b.ball((24,0,-16),(6,.7,6),dark)
+    elif k=='hotteok':
+        # One folded-open bread reveals a dark syrup pool and walnut pieces.
+        _disc(b,(-12,0,0),20,4,c)
+        b.ball((-12,0,4),(16,16,.7),a)
+        for j in range(14):
+            t=j*2.4;b.ball((-12+11*math.cos(t),11*math.sin(t),5),(1.7,2.1,.6),dark)
+        q=_Builder(c);_disc(q,(0,0,0),20,3,c);b.parts+=_copy_pose(q.finish(),(.75,.2,-.2),pos=(10,10,9))
+        b.tube([(13,-3,4),(22,-13,1),(26,-17,0)],1.1,a)
+    elif k=='financier':
+        for z,c0 in ((0,c),(3,cream)):
+            b.box((0,0,z),(24,44,5 if z==0 else .6),c0)
+        b.box((-10,0,3),(3,44,2),c);b.box((10,0,3),(3,44,2),c)
+        for y in (-12,0,12):b.ball((0,y,4),(4,6,.8),a)
+        # A cut, raised end exposes a porous cross section.
+        b.box((18,-22,8),(23,12,9),c,angle=.4)
+        b.box((18,-27,9),(20,.7,7),cream,angle=.4)
+        for j in range(10):b.ball((11+j%5*3,-27,7+j//5*3),(.5,.3,.7),dark)
+    elif k=='bungeoppang':
+        b.ball((0,0,0),(13,25,5),c)
+        b.wedge([(-3,-23),(-14,-37),(0,-32),(14,-37),(3,-23)],4,c)
+        b.ball((0,20,4),(6,8,2),c);b.ball((-6,18,5),(1,1,1),dark)
+        for y in range(-15,15,5):
+            for x in (-7,0,7):b.tube([(x-3,y,5),(x,y+2,6),(x+3,y,5)],.35,a)
+        b.tube([(-12,-5,0),(-21,-2,0),(-10,7,0)],1.2,c)
+        b.ball((11,-13,5),(7,9,3),cream);b.ball((13,-14,8),(5,6,1),a)
+    elif k=='palmiers':
+        for ss in (-1,1):
+            for z in (-2,0,2):
+                pts=[]
+                for t in np.linspace(0,math.tau*2.4,110):
+                    r=1+t*.9;pts.append((ss*(r*math.cos(t)+11),r*math.sin(t),z))
+                b.tube(pts,1.3,c if z else a)
+        _crumbs(b,(0,0,4),(23,12),42,cream)
+    elif k=='kouign_amann':
+        b.box((0,0,0),(34,34,9),c,angle=.15)
+        for j in range(4):
+            t=j*math.pi/2;pts=[(0,0,14),(21*math.cos(t-.6),21*math.sin(t-.6),2),(21*math.cos(t+.6),21*math.sin(t+.6),2)]
+            b.mesh(pts,(0,1,2),a)
+            for s in (0,.7,1.4):b.tube([(x,y,z+s) for x,y,z in pts]+[(0,0,14+s)],.5,c)
+        b.ball((0,0,15),(4,4,1),rgb('82402A'))
+    elif k=='stroopwafel':
+        for z,cc in ((-2,c),(0,dark),(2,a)):_disc(b,(0,0,z),23,1.5,cc)
+        for d in range(-18,19,5):
+            h=math.sqrt(23**2-d*d);b.tube([(d,-h,3),(d,h,3)],.5,c);b.tube([(-h,d,3),(h,d,3)],.5,c)
+        # Caramel ribbon pulled from the broken side, no second plain disk.
+        b.tube([(19,2,1),(28,4,4),(33,12,10)],1.4,rgb('A55C2C'))
+        b.box((29,17,11),(10,13,3),a,angle=.45)
+    elif k=='biscotti':
+        for n in range(3):
+            q=_Builder(c);q.ball((0,0,0),(8,28,5),c);q.box((0,0,4),(12,48,1.8),cream)
+            for j in range(17):
+                x=(j%3-1)*3;y=-21+j//3*8;q.ball((x,y,5.2),(1.4,2,.8),a if j%3 else dark)
+            b.parts+=_copy_pose(q.finish(),(.2*n,.25*n,-.6+n*.6),pos=(-14+n*15,n*3,n*6))
+    elif k=='madeleine':
+        b.ball((0,0,0),(15,25,5),c)
+        for j in range(9):
+            t=-1.3+j*.325
+            # The shell grooves terminate on the cake rim, not beyond it.
+            pts=[]
+            for u in np.linspace(.02,.98,40):
+                y=-24+48*u;x=math.sin(t)*15*math.sin(math.pi*u)**.55
+                z=5*math.sqrt(max(0,1-(y/25)**2-(x/15)**2))+.35
+                pts.append((x,y,z))
+            b.tube(pts,.4,a)
+        # Distinct dipped scallop tip, actual coating follows the shell outline.
+        b.ball((0,-17,2),(11,9,4),a);_crumbs(b,(0,-17,6),(9,6),17,cream)
+    elif k=='tuille':
+        pts=[];ix=[]
+        for j in range(21):
+            y=-24+j*2.4
+            for q in range(17):
+                t=-1.3+q*2.6/16;pts.append((16*math.sin(t),y,16*(1-math.cos(t))+2*math.sin(y*.07)))
+        for j in range(20):
+            for q in range(16):o=j*17+q;ix.extend((o,o+1,o+17,o+1,o+18,o+17))
+        b.mesh(pts,ix,c)
+        for j in range(19):b.ball(((j%4-1.5)*6,-20+j//4*9,3),(2,3,.5),cream)
+        b.tube([(-13,-23,9),(0,-25,0),(13,-23,9)],1.7,a)
+    elif k=='ladyfinger':
+        for n in range(3):
+            q=_Builder(c);q.ball((0,0,0),(5,28,4),c);q.box((0,0,3),(7,43,1),cream)
+            for j in range(28):q.ball(((j%3-1)*2,-23+j//3*5,4.1),(.3,.4,.3),cream)
+            b.parts+=_copy_pose(q.finish(),(.15*n,0,-.5+n*.6),pos=(-12+n*12,n*5,n*3))
+    elif k=='polvoron':
+        # A compressed oval cake with a partially peeled bright paper wrapper.
+        b.profile([(0,-5),(14,-5),(15,-3),(15,3),(13,5),(0,5)],color=c,scale=(1,1,.7))
+        for ss in (-1,1):
+            b.mesh([(ss*12,-6,-13),(ss*25,-4,-17),(ss*32,0,-9),(ss*20,3,6),(ss*11,2,8)],(0,1,2,0,2,3,0,3,4),a)
+        _crumbs(b,(0,6,0),(12,8),32,cream)
+    elif k=='shortbread':
+        # A thick broken wedge with a scalloped rim and separate crumb edge.
+        poly=[(0,0)]+[(26*math.cos(t),26*math.sin(t)) for t in np.linspace(-.8,.8,25)]
+        b.wedge(poly,8,c)
+        for j in range(11):
+            t=-.8+j*.16;b.ball((26*math.cos(t),4,26*math.sin(t)),(1.3,.9,1.3),cream)
+        for x,z in ((8,-2),(15,-7),(16,0),(15,7)):b.ball((x,4.5,z),(.6,.4,.6),dark)
+        b.box((-9,-2,11),(13,8,15),c,angle=.5);_crumbs(b,(-3,4,0),(6,10),14,cream)
+    elif k=='galette_bretonne':
+        b.profile([(0,-5),(21,-5),(23,-3),(23,3),(21,5),(0,5)],color=c)
+        for d in range(-17,18,6):
+            h=math.sqrt(21**2-d*d);b.tube([(d,5,-h),(d,5,h)],.6,a);b.tube([(-h,5,d),(h,5,d)],.6,a)
+        for j in range(26):
+            t=j*math.tau/26;b.ball((22*math.cos(t),0,22*math.sin(t)),(1.2,4,1.2),a)
+    elif k=='cigarette_cookie':
+        for q in range(3):
+            p=_Builder(c);p.profile([(4,-25),(5,-25),(5,25),(4,25),(4,-25)],color=c)
+            for j in range(2):
+                p.tube([(5.15*math.cos(t),t*5-20,5.15*math.sin(t)) for t in np.linspace(j*math.pi,j*math.pi+7,60)],.5,a)
+            p.profile([(4,-25),(5.4,-25),(5.4,-13),(4,-13)],color=a)
+            b.parts+=_copy_pose(p.finish(),(.35*q,0,-.3+q*.3),pos=(-12+q*12,0,q*4))
+    poses={k:(.3,-.2,-.2) for k in PALETTES}
+    poses.update(cannoli=(.2,.4,-.3),polvoron=(.4,.15,.15),shortbread=(.5,.1,-.6),galette_bretonne=(.6,.2,.3),bungeoppang=(.3,-.3,.3))
+    parts=_copy_pose(b.finish(),poses[k]);xyz=np.concatenate([v[:,:3] for (v,i),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);mid=(lo+hi)/2;s=66/max(hi-lo)
+    out=[]
+    for (v,i),cc,m,r in parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-mid)*s;out.append(((v,i),cc,m,.8))
+    return out
--- before/src/percentage_display.py
+++ after/src/percentage_display.py
@@ -4,13 +4,18 @@
 from i18n import translate as t
 
 
-def percentage_text(value):
+def percentage_text(value, *, whole=False):
     """저장값은 바꾸지 않고 백분율 요약만 소수 첫째 자리로 반올림합니다."""
     if type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value <= 100:
         return '—'
-    rounded = Decimal(str(value)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
-    text = format(rounded, '.1f') + '%'
+    rounded = Decimal(str(value)).quantize(Decimal('1' if whole else '0.1'), rounding=ROUND_HALF_UP)
+    text = format(rounded, '.0f' if whole else '.1f').removesuffix('.0') + '%'
     return t('약 {value}', value=text) if (rounded == 100 and value < 100) or (rounded == 0 and value > 0) else text
+
+
+def usage_percentage(value):
+    """The account allowance is presented as an integer; the bar keeps raw data."""
+    return percentage_text(value,whole=True)
 
 
 def percentage_tooltip(value):
--- before/src/ray_silhouette46.py
+++ after/src/ray_silhouette46.py
@@ -0,0 +1,55 @@
+"""Authored dorsal anatomy and distinct swimming attitudes for four fish."""
+import math
+from nature_visual46 import Sculpture, _hex_rgb, _transform, _normalized
+
+COLORS={'hammerhead':'#718C96','sawfish':'#B59A62','manta':'#184C56','stingray':'#95704B'}
+FEATURES={'hammerhead':'넓은 망치 머리와 높은 등지느러미를 가진 귀상어',
+ 'sawfish':'납작한 주둥이의 양쪽 톱니와 넓은 가슴지느러미를 가진 톱가오리',
+ 'manta':'접힌 삼각형 날개와 두 머리지느러미를 가진 만타가오리',
+ 'stingray':'황갈색 반점 원반과 가느다란 채찍 꼬리를 가진 노랑가오리'}
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key;s=Sculpture(color);body=_hex_rgb(COLORS[k])
+    pale=_hex_rgb('#E6DFCB');edge=_hex_rgb('#344956')
+    if k=='hammerhead':
+        s.ell((0,-2,0),(5.8,23,4.2),body);s.ell((0,20,0),(18,4,3.7),body)
+        s.ell((0,-2,-2.8),(4,19,1.5),pale)
+        for sign in (-1,1):
+            s.eye_front(sign*17,21,2,1.2)
+            s.fin([(sign*4,8,0),(sign*20,-4,-2),(sign*5,-7,0)],1.2,body)
+            for j in range(5):s.rod([(sign*5,9-j*2,1),(sign*5.4,8-j*2,2)],.35,edge)
+        s.fin([(0,7,3),(0,-7,3),(0,-1,17)],1.3,body)
+        s.fin([(0,-22,0),(-5,-38,1),(0,-32,2),(9,-42,3),(3,-20,0)],1,edge)
+        return _normalized(_transform(_transform(s.parts,angle=-.52),angle=.38,axis='y'))
+    if k=='sawfish':
+        s.ell((0,-8,0),(9,19,3.2),body)
+        s.fin([(-2,4,0),(-1,37,0),(1,37,0),(2,4,0)],1,body)
+        for sign in (-1,1):
+            s.fin([(sign*5,0,0),(sign*23,-16,-1),(sign*6,-22,0)],1.2,body)
+            s.eye_front(sign*4,1,3,1)
+            for j in range(13):
+                y=8+j*2.1;s.fin([(sign*1.6,y,0),(sign*5,y+.8,0),(sign*1.6,y+1.2,0)],.55,pale)
+        s.fin([(0,-25,0),(-7,-39,0),(0,-33,0),(6,-39,0),(3,-24,0)],1,edge)
+        s.fin([(0,-12,2),(0,-22,2),(0,-18,9)],1,body)
+        return _normalized(_transform(s.parts,angle=.53))
+    if k=='manta':
+        s.ell((0,0,0),(8,18,3),body)
+        for sign in (-1,1):
+            s.fin([(sign*5,12,0),(sign*19,10,2),(sign*35,19,10),
+                   (sign*26,-6,3),(sign*10,-19,-1),(0,-16,0)],2,body)
+            s.rod([(sign*4,12,2),(sign*7,22,3),(sign*12,25,2),(sign*11,19,1)],1.8,body)
+            s.eye_front(sign*8,13,3,1.1)
+            s.fin([(sign*8,9,-2),(sign*26,11,0),(sign*20,-6,-2),(sign*7,-12,-3)],.7,pale)
+        # Pale ventral tissue remains below the animal, never a ring on its back.
+        s.ell((0,-2,-2.8),(7,13,.8),pale)
+        s.rod([(0,-16,0),(2,-29,-2),(13,-39,-1),(20,-37,0)],.7,edge)
+        return _normalized(_transform(s.parts,angle=-.27))
+    s.ell((0,4,0),(22,23,3.7),body)
+    for sign in (-1,1):
+        s.fin([(sign*15,18,0),(sign*27,4,0),(sign*14,-17,-1)],1.5,body)
+        s.eye_front(sign*5,15,3.4,1.2);s.ell((sign*8,11,3),(2.5,2,1),edge)
+    for j in range(37):
+        a=j*2.399963;rr=19*math.sqrt((j+.5)/37)
+        s.ell((rr*math.cos(a),4+rr*math.sin(a),3.5),(.9,.9,.3),pale)
+    s.rod([(0,-16,0),(-8,-27,0),(-3,-38,0),(17,-39,1),(27,-29,0)],.65,edge)
+    return _normalized(_transform(s.parts,angle=.35))
--- before/src/regional_calendar46.py
+++ after/src/regional_calendar46.py
@@ -0,0 +1,94 @@
+"""Prepared, date-specific regional artwork; unsupported events never reuse a generic picture."""
+from functools import lru_cache
+from pathlib import Path
+from datetime import date
+import json,sys
+
+MODES=('monthly','country','city','auto')
+_mode='monthly'
+
+def normalize_mode(value):
+    if value not in MODES:raise ValueError('특집 표시 방식이 올바르지 않습니다.')
+    return value
+
+def set_mode(value):
+    global _mode
+    _mode=normalize_mode(value)
+
+def get_mode():return _mode
+
+def same_city(left,right):
+    """Match a city by stable identity, independently of how it was selected."""
+    if not left or not right:return False
+    from calendar_city import normalize_calendar_city
+    left=normalize_calendar_city(left);right=normalize_calendar_city(right)
+    if left['country_code']!=right['country_code']:return False
+    # Conflicting known identifiers must not be rescued by another match.
+    shared=[key for key in ('geonames_id','wikidata_qid') if key in left and key in right]
+    return bool(shared) and all(left[key]==right[key] for key in shared)
+
+def city_event(day,country,city_ref):
+    if city_ref is None:return None
+    from city_festivals import city_events_for_date
+    rows=[r for r in city_events_for_date(day,city_ref,country)
+          if r.get('date_evidence') in ('official_api_consistent','official_page_crosschecked')
+          and (not r.get('time_conflict') or r.get('date_evidence')=='official_page_crosschecked')]
+    if not rows:return None
+    row=rows[0]
+    return {'kind':row['kind'],'title':row['title'],'event_id':row['id']}
+
+@lru_cache(maxsize=1)
+def records():
+    folder=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/daily-subjects'
+    path=folder/'regional-specials.json'
+    if not path.exists():return folder,{}
+    if path.stat().st_size>8*1024*1024:raise ValueError('지역 특집 자료 크기 초과')
+    value=json.loads(path.read_bytes())
+    if value.get('schema_version')!=1 or value.get('policy')!='separate_from_monthly_theme':raise ValueError('지역 특집 형식 오류')
+    return folder,value['dates']
+
+def resolve(day,country='KR',city_ref=None,mode=None):
+    from daily_subjects import FIRST,LAST,SubjectCatalog
+    from holiday_calendar import normalize_country,event_for_date
+    mode=normalize_mode(get_mode() if mode is None else mode)
+    if type(day) is not date or not FIRST<=day<=LAST:raise ValueError('지원 날짜 범위 오류')
+    cc=normalize_country(country)
+    if mode=='monthly':return None
+    folder,rows=records();row=rows.get(day.isoformat())
+    if not row or cc not in row.get('eligible_countries',[]):return None
+    if row.get('city_ref') and (mode=='country' or not same_city(row['city_ref'],city_ref)):return None
+    if mode=='city':
+        # Only an exact, explicitly authored city match qualifies as a city event.
+        if not same_city(row.get('city_ref'),city_ref):return None
+    event=event_for_date(day,cc)
+    if mode in ('city','auto') and city_ref and event is None:event=city_event(day,cc,city_ref)
+    if row.get('calendar_date_rule')==day.strftime('%m-%d'):event={'kind':row['event_kind'],'title':'연말'}
+    if not event or event['kind']!=row['event_kind']:return None
+    catalog=SubjectCatalog(folder,[row['subject']])
+    return catalog.subjects[row['subject']['key']],event['title'],row
+
+
+def selection(day,country='KR',city_ref=None,mode=None):
+    """Known holidays never silently fall through to an unrelated monthly picture.
+
+    Storage of the ordinary calendar stays separate. A missing dated holiday
+    illustration is an explicit preparation state, not a recycled holiday mesh.
+    """
+    from daily_subjects import FIRST,LAST
+    from holiday_calendar import normalize_country,event_for_date
+    mode=normalize_mode(get_mode() if mode is None else mode)
+    if type(day) is not date or not FIRST<=day<=LAST:raise ValueError('지원 날짜 범위 오류')
+    cc=normalize_country(country)
+    if mode=='monthly':return {'status':'monthly'}
+    prepared=resolve(day,cc,city_ref,mode)
+    if prepared is not None:
+        subject,title,row=prepared
+        return {'status':'prepared','title':title,'kind':row['event_kind'],'subject':subject,'record':row}
+    event=event_for_date(day,cc)
+    # National holidays remain first even in city mode. A missing city drawing
+    # does not make the national holiday disappear.
+    if event is not None:return {'status':'pending','title':event['title'],'kind':event['kind']}
+    if mode in ('city','auto'):
+        event=city_event(day,cc,city_ref)
+        if event:return {'status':'pending',**event}
+    return {'status':'monthly'}
--- before/src/remote_assets48.py
+++ after/src/remote_assets48.py
@@ -0,0 +1,38 @@
+"""Validation shared by monthly artwork packages and the GPU data boundary."""
+import hashlib,re
+from pathlib import Path
+from remote_model48 import decode,MAX_BYTES
+
+CATEGORIES=('모형','음식','꽃','잎','열매','특집')
+
+def rendering_category(native_category):
+    """Map the catalog's instrument taxonomy to its unchanged opaque shader path."""
+    if native_category=='악기':return '모형'
+    if native_category in CATEGORIES:return native_category
+    raise ValueError('Unsupported native artwork rendering category')
+
+def validate_model_descriptor(value):
+    if (not isinstance(value,dict) or set(value)!={'file','sha256','bytes','category'}
+            or not isinstance(value['file'],str) or not re.fullmatch(r'[A-Za-z0-9_-]+\.npz',value['file'])
+            or not isinstance(value['sha256'],str) or not re.fullmatch(r'[a-f0-9]{64}',value['sha256'])
+            or type(value['bytes']) is not int or not 1<=value['bytes']<=MAX_BYTES
+            or value['category'] not in CATEGORIES):
+        raise ValueError('원격 모형 배포 항목 오류')
+    return value
+
+def validate_model_bytes(raw,descriptor,identity):
+    validate_model_descriptor(descriptor)
+    if len(raw)!=descriptor['bytes'] or hashlib.sha256(raw).hexdigest()!=descriptor['sha256']:
+        raise ValueError('원격 모형 크기·해시 불일치')
+    return decode(raw,identity)
+
+def load_gpu_model(descriptor):
+    if not isinstance(descriptor,dict) or set(descriptor)!={'path','identity','model'}:
+        raise ValueError('GPU 원격 모형 문맥 오류')
+    path=descriptor['path'];identity=descriptor['identity'];model=validate_model_descriptor(descriptor['model'])
+    if (not isinstance(path,str) or len(path)>4096 or not Path(path).is_absolute()
+            or Path(path).name!=model['sha256']+'.npz'):
+        raise ValueError('GPU 원격 모형 캐시 경로 오류')
+    with Path(path).open('rb') as source:raw=source.read(MAX_BYTES+1)
+    validate_model_bytes(raw,model,identity)
+    return raw,identity,model['category']
--- before/src/remote_model48.py
+++ after/src/remote_model48.py
@@ -0,0 +1,91 @@
+"""Bounded, data-only GPU meshes. No pickle, executable code or filesystem extraction."""
+import io,re,zipfile,math
+import numpy as np
+
+MAX_BYTES=32*1024*1024
+MAX_RAW=128*1024*1024
+MAX_PARTS=4096
+MAX_VERTICES=4_000_000
+MAX_INDICES=12_000_000
+FIELDS={'version','identity','vertices','indices','ranges','materials'}
+
+def _identity(value):
+    if not isinstance(value,str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,200}',value):
+        raise ValueError('원격 모형 식별자 오류')
+    return value
+
+def encode(identity,parts):
+    _identity(identity)
+    if not 1<=len(parts)<=MAX_PARTS:raise ValueError('원격 모형 부품 수 오류')
+    vertices=[];indices=[];ranges=[];materials=[];vstart=istart=0
+    for (v,ix),tint,metal,rough in parts:
+        v=np.asarray(v,dtype='f4');ix=np.asarray(ix)
+        if ix.dtype.kind not in 'ui' or np.any(ix<0):raise ValueError('원격 모형 인덱스 형식 오류')
+        if ix.size and int(ix.max())>0xffffffff:raise ValueError('원격 모형 인덱스 초과')
+        vertices.append(v);indices.append(ix.astype('u4'))
+        ranges.append((vstart,len(v),istart,len(ix)));materials.append((*tint,metal,rough))
+        vstart+=len(v);istart+=len(ix)
+    out=io.BytesIO()
+    np.savez_compressed(out,version=np.array([1],dtype='u4'),
+        identity=np.frombuffer(identity.encode('ascii'),dtype='u1'),
+        vertices=np.concatenate(vertices),indices=np.concatenate(indices),
+        ranges=np.array(ranges,dtype='u4'),materials=np.array(materials,dtype='f4'))
+    raw=out.getvalue();decode(raw,identity)
+    return raw
+
+def decode(raw,expected_identity):
+    _identity(expected_identity)
+    if not isinstance(raw,bytes) or not 1<=len(raw)<=MAX_BYTES:raise ValueError('원격 모형 크기 오류')
+    try:
+        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
+            info=archive.infolist()
+            if (len(info)!=len(FIELDS) or {r.filename for r in info}!={f+'.npy' for f in FIELDS}
+                    or sum(r.file_size for r in info)>MAX_RAW or any(r.flag_bits&1 for r in info)
+                    or any(r.compress_type not in (zipfile.ZIP_STORED,zipfile.ZIP_DEFLATED) for r in info)):
+                raise ValueError('원격 모형 압축 구조 오류')
+            limits={'version':1,'identity':200,'vertices':MAX_VERTICES*6,'indices':MAX_INDICES,
+                    'ranges':MAX_PARTS*4,'materials':MAX_PARTS*5}
+            for entry in info:
+                key=entry.filename[:-4]
+                with archive.open(entry) as member:
+                    version=np.lib.format.read_magic(member)
+                    reader={(1,0):np.lib.format.read_array_header_1_0,(2,0):np.lib.format.read_array_header_2_0}.get(version)
+                    if reader is None:raise ValueError('지원하지 않는 모형 배열 버전')
+                    shape,fortran,dtype=reader(member,max_header_size=10000)
+                    expected='float32' if key in ('vertices','materials') else 'uint8' if key=='identity' else 'uint32'
+                    if (dtype!=np.dtype(expected) or fortran or not 1<=len(shape)<=2
+                            or any(type(n) is not int or n<1 for n in shape)
+                            or math.prod(shape)>limits[key]
+                            or member.tell()+math.prod(shape)*dtype.itemsize!=entry.file_size):
+                        raise ValueError('원격 모형 배열 헤더·크기 오류')
+        with np.load(io.BytesIO(raw),allow_pickle=False) as data:
+            arrays={k:data[k] for k in FIELDS}
+    except (OSError,zipfile.BadZipFile,KeyError,EOFError) as error:
+        raise ValueError('원격 모형 자료를 읽을 수 없습니다.') from error
+    version=arrays['version'];identity=arrays['identity']
+    if version.dtype!=np.dtype('uint32') or version.shape!=(1,) or version[0]!=1:raise ValueError('원격 모형 버전 오류')
+    if identity.dtype!=np.dtype('uint8') or identity.ndim!=1 or not 1<=len(identity)<=200:raise ValueError('원격 모형 이름 오류')
+    if identity.tobytes()!=expected_identity.encode('ascii'):raise ValueError('다른 소재의 원격 모형')
+    v=arrays['vertices'];ix=arrays['indices'];ranges=arrays['ranges'];materials=arrays['materials']
+    if v.dtype!=np.dtype('float32') or v.ndim!=2 or v.shape[1]!=6 or not 3<=len(v)<=MAX_VERTICES:
+        raise ValueError('원격 모형 정점 오류')
+    if ix.dtype!=np.dtype('uint32') or ix.ndim!=1 or not 3<=len(ix)<=MAX_INDICES:raise ValueError('원격 모형 인덱스 오류')
+    if ranges.dtype!=np.dtype('uint32') or ranges.ndim!=2 or ranges.shape[1]!=4 or not 1<=len(ranges)<=MAX_PARTS:
+        raise ValueError('원격 모형 부품 범위 오류')
+    if materials.dtype!=np.dtype('float32') or materials.shape!=(len(ranges),5):raise ValueError('원격 모형 재질 오류')
+    if (not np.isfinite(v).all() or not np.isfinite(materials).all() or np.abs(v[:,:3]).max()>512
+            or np.abs(v[:,3:]).max()>2 or np.any(np.sum(v[:,3:]*v[:,3:],axis=1)<1e-12)
+            or np.any(materials<0) or np.any(materials>1)):
+        raise ValueError('원격 모형의 유한한 좌표·재질 범위 오류')
+    result=[];vend=iend=0
+    for row,material in zip(ranges,materials):
+        vs,vc,is_,ic=map(int,row)
+        if vs!=vend or is_!=iend or vc<3 or ic<3 or ic%3 or vs+vc>len(v) or is_+ic>len(ix):
+            raise ValueError('원격 모형의 연속 부품 범위 오류')
+        local=ix[is_:is_+ic]
+        if int(local.max())>=vc:raise ValueError('원격 모형 삼각형 범위 오류')
+        vertices=v[vs:vs+vc];vertices.flags.writeable=False;local.flags.writeable=False
+        result.append(((vertices,local),tuple(float(x) for x in material[:3]),float(material[3]),float(material[4])))
+        vend=vs+vc;iend=is_+ic
+    if vend!=len(v) or iend!=len(ix):raise ValueError('사용하지 않는 원격 모형 자료')
+    return result
--- before/src/remote_renderer48.py
+++ after/src/remote_renderer48.py
@@ -0,0 +1,37 @@
+"""GPU renderer for native artwork and validated, downloaded data meshes."""
+from types import SimpleNamespace
+import hashlib
+import numpy as np
+from calendar_renderer import CalendarRenderer,matrices
+from remote_model48 import decode
+
+class RemoteRenderer(CalendarRenderer):
+    def set_model(self,raw,identity,category='모형'):
+        self._assert_thread()
+        if category not in ('모형','음식','꽃','잎','열매','특집'):raise ValueError('원격 모형 분류 오류')

```
