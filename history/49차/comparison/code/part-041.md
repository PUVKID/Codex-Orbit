# Full comparison

[Index](README.md) · [Previous](part-040.md) · [Next](part-042.md)

```diff
-    result = _EN.get(text, text) if _language == 'en' else text
-    if _language == 'en' and result == text and isinstance(text, str):
+    return _translate(_language,text,values)
+
+
+def translate_for_language(language,text,**values):
+    return _translate(normalize_language(language),text,values)
+
+
+def _translate(language,text,values):
+    result = _EN.get(text, text) if language == 'en' else text
+    if language not in ('ko','en'):
+        from locale_catalog48 import read_catalog
+        result = read_catalog(language)['strings'].get(text,text)
+    if language == 'en' and result == text and isinstance(text, str):
         minutes = re.fullmatch(r'([0-9]+(?:\.[0-9]+)?)분', text)
         if minutes:
             result = minutes.group(1) + ' minutes'
@@ -127,10 +175,19 @@
     return result
 
 
+def translate_pair(ko,en):
+    if _language=='ko':return ko
+    if _language=='en':return en
+    return translate(ko)
+
+
 def remember_translations(root):
     """생성 당시 정적인 앱 문구만 기록하여 사용자 원문과 구분합니다."""
     from PySide6.QtWidgets import QWidget
     reverse = {value: key for key, value in _EN.items()}
+    if _language not in ('ko','en'):
+        from locale_catalog48 import read_catalog
+        reverse.update({value:key for key,value in read_catalog(_language)['strings'].items()})
     for widget in [root, *root.findChildren(QWidget)]:
         for getter in ('text', 'toolTip', 'accessibleName', 'windowTitle'):
             method = getattr(widget, getter, None)
@@ -179,3 +236,12 @@
 
 _EN.update({'시간 정보 충돌 · 날짜 조형 적용 제외':'Conflicting time information · excluded from the daily sculpture',
             '공식 페이지에서 날짜 확인 · 시간은 미확인':'Date checked on the official page · time remains unconfirmed'})
+
+# The same release catalog also covers explicit bilingual settings/update UI.
+from ui_catalog_sources48 import PAIRS as _UI_PAIRS
+for _source, _english in _UI_PAIRS.items():
+    _EN.setdefault(_source, _english)
+_EN.update({'감시 시작 실패':'Monitor startup failed',
+            '새 프로그램 버전이 있습니다.':'A new version of the program is available.',
+            '이전 패스트 모드':'Previous fast mode','현재 패스트 모드':'Current fast mode',
+            '켜짐 (빠른 응답)':'On (Fast)','꺼짐 (기본)':'Off (Standard)','확인된 값: ':'Observed value: '})
--- before/src/instrument_scenes46.py
+++ after/src/instrument_scenes46.py
@@ -0,0 +1,221 @@
+"""나머지 기존 악기도 실제 연주부·공명통·지지 구조가 읽히는 입체 구도로 교체합니다."""
+import math
+import numpy as np
+from types import MappingProxyType
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+from paleo_visual46 import rgb
+_DATA='''
+flute|85ACBF|DCE7DF
+recorder|D3AF69|77543B
+clarinet|233C42|B6C9C5
+oboe|68432F|D1B078
+bassoon|A0522E|D7B47B
+saxophone|C59A37|E6CF79
+trumpet|CDA83D|EBD997
+trombone|B9874D|D5D6BD
+horn|BFA045|E4CE85
+tuba|AA713C|D9B36C
+harp|C9A33E|3B827E
+lyre|B5754E|D9B67A
+piano|203044|EDE5D2
+accordion|B13D64|D8AF6D
+xylophone|3F99AE|CD7853
+marimba|A65333|CF9B51
+kalimba|4776A5|D0B47F
+snare|277BA8|D8DCCF
+bongo|BB773B|66A79D
+timpani|A46E44|E5C996
+tambourine|C54B6E|E0C88D
+triangle|9AACD0|DCD9B6
+handbell|CDAE4F|55556A
+'''
+PALETTES={k:(a,b) for k,a,b in (line.split('|') for line in _DATA.strip().splitlines())}
+COLORS=MappingProxyType({k:'#'+p[0] for k,p in PALETTES.items()})
+
+def _bell(b,pos,r,l,c,angle=0):
+    q=_Builder(c);q.profile([(r*.23,0),(r*.29,l*.35),(r*.5,l*.72),(r,l),(r*.83,l),(r*.39,l*.71),(r*.16,0)],color=c)
+    b.parts+=_copy_pose(q.finish(),(0,0,angle),pos=pos)
+
+def _button(b,pos,r,c):
+    b.ball(pos,(r,r,.6),c)
+
+def _keys(b,x,y,length,n,c,wide=3):
+    for j in range(n):
+        yy=y+j*length/max(1,n-1);b.tube([(x-1,yy,2),(x+wide,yy,3)],.25,c);_button(b,(x+wide,yy,3.7),1.3,c)
+
+def _woodwind(b,k,c,a,dark,silver):
+    if k=='flute':
+        b.tube([(-38,0,0),(37,0,0)],2.2,c)
+        for j in range(15):
+            x=-24+j*3.6;_button(b,(x,1,2.4),1.35,silver)
+            if j%3==0:b.tube([(x,0,0),(x,5,2)],.3,silver)
+        b.ball((-30,0,2),(3,1.6,.3),dark);b.tube([(29,0,0),(29,-7,0)],.5,silver)
+        b.tube([(-27,-6,1),(13,-6,1)],.45,silver)
+    elif k=='recorder':
+        b.profile([(0,-34),(3,-34),(4,-30),(3,-23),(2.8,17),(4,23),(3,30),(1.8,37),(0,37)],color=c)
+        for y in (-20,-13,-6,1,8,15):_button(b,(0,y,3),1.1,dark)
+        b.box((0,25,3),(2,3,1),dark)
+        for y in (-23,19):b.ring((0,y,0),3.1,.45,a)
+    elif k in {'clarinet','oboe'}:
+        b.tube([(0,-28,0),(0,28,0)],2.7,c)
+        _bell(b,(0,-28,0),7 if k=='clarinet' else 4,12,c,math.pi)
+        for y in (-18,1,21):b.ring((0,y,0),3,.5,silver if k=='clarinet' else a)
+        _keys(b,0,-21,41,12,silver,3.8)
+        if k=='clarinet':
+            b.tube([(0,26,0),(-1,35,0)],2,dark);b.box((-1,33,1.5),(3,7,1),a)
+        else:
+            b.tube([(0,27,0),(0,37,0)],.8,a);b.blade((0,37,0),0,1,7,a,0)
+    else:
+        b.tube([(-8,-30,0),(-10,22,0)],3,c);b.tube([(5,-30,0),(5,31,0)],4,c)
+        b.tube([(-8,-30,0),(-5,-35,0),(3,-35,0),(5,-30,0)],3.5,c)
+        _bell(b,(5,23,0),5,10,c)
+        b.tube([(-10,21,0),(-21,29,0),(-26,25,0)],.8,silver)
+        _keys(b,5,-23,45,14,silver,4.5)
+        for y in (-25,-3,19):b.tube([(-12,y,0),(9,y,0)],.45,silver)
+
+def _brass(b,k,c,a,silver):
+    if k=='trumpet':
+        b.tube([(-29,-4,0),(15,-4,0),(20,0,0),(15,4,0),(-19,4,0)],2,c)
+        _bell(b,(14,-4,0),10,18,c,-math.pi/2)
+        b.tube([(-19,4,0),(-29,10,0),(-40,10,0)],1.3,c)
+        for j in range(3):
+            x=-7+j*7;b.tube([(x,-10,0),(x,12,0)],2.1,c);b.tube([(x,12,0),(x,17,0)],.7,silver);b.ball((x,17,0),(3,.65,2),a)
+    elif k=='trombone':
+        b.tube([(-12,30,0),(-13,-28,0),(-7,-35,0),(0,-28,0),(0,30,0)],1.7,c)
+        b.tube([(0,24,0),(9,30,0),(18,24,0)],1.8,c)
+        _bell(b,(18,21,0),10,18,c)
+        for y in (-14,22):b.tube([(-14,y,0),(1,y,0)],.7,a)
+        b.tube([(-12,32,0),(-20,37,0)],1.1,silver)
+    elif k=='saxophone':
+        b.tube([(-7,25,0),(-5,7,0),(0,-20,0),(9,-27,0),(20,-20,0),(21,-7,0)],3,c)
+        _bell(b,(21,-12,0),11,19,c,-.15)
+        b.tube([(-7,25,0),(-10,35,0),(-20,38,0),(-26,31,0)],1.7,c)
+        b.tube([(-26,31,0),(-29,27,0)],1.4,rgb('333238'))
+        _keys(b,-5,-18,43,13,silver,4.5)
+        for j in range(4):b.tube([(5+j*3,-20+j*3,0),(11+j*2,-12+j*3,1)],.4,a)
+    elif k=='horn':
+        for rad in (15,20,25):b.tube([(rad*math.cos(t)-7,rad*math.sin(t)-2,0) for t in np.linspace(.2,math.tau+1.1,85)],1.5,c)
+        b.tube([(5,21,0),(15,30,0),(24,28,0)],2,c);_bell(b,(20,28,0),12,17,c,-.9)
+        for j in range(3):
+            x=-14+j*7;b.tube([(x,-7,3),(x,12,3)],1.3,c);_button(b,(x,6,6),2,silver)
+        b.tube([(-22,16,0),(-29,25,0),(-37,27,0)],1.1,c)
+    else:
+        b.tube([(-18,20,0),(-21,-18,0),(-11,-29,0),(8,-28,0),(19,-17,0),(19,22,0)],4,c)
+        b.tube([(-8,20,3),(-11,-14,3),(0,-20,3),(8,-13,3),(8,16,3)],2.3,c)
+        _bell(b,(19,18,0),14,18,c)
+        for j in range(3):
+            x=-10+j*8;b.tube([(x,-8,7),(x,15,7)],2,c);b.tube([(x,15,7),(x,20,7)],.6,silver);b.ball((x,20,7),(2.3,.6,2),a)
+        b.tube([(-18,19,0),(-27,25,0),(-32,22,0)],1.2,c)
+
+def _keyboard(b,k,c,a,dark,silver):
+    if k=='piano':
+        # Open curved body, separated keyboard, soundboard, strings, prop and three legs.
+        b.ball((0,1,-2),(29,9,23),c);b.box((-6,-1,16),(47,12,16),c)
+        b.box((-4,5,24),(49,2,15),a)
+        for j in range(25):
+            x=-27+j*1.9;b.box((x,6,27),(1.7,1.7,10),a)
+            if j%7 not in (2,6):b.box((x+.8,7.2,23),(1,1.2,6),dark)
+        for j in range(18):b.tube([(-20+j*2,10,-15),(-16+j*1.5,10,12)],.12,rgb('B59B63'))
+        q=_Builder(c);q.ball((0,0,0),(29,1.4,24),c);b.parts+=_copy_pose(q.finish(),(.65,0,.06),pos=(0,24,-13))
+        b.tube([(19,9,-4),(19,30,-17)],.75,a)
+        for x,z in [(-22,18),(19,14),(8,-19)]:b.tube([(x,-4,z),(x,-30,z)],2.2,c);b.ball((x,-30,z),(3,1,2),silver)
+        b.box((0,-24,17),(15,1,7),rgb('BDA255'))
+    elif k=='accordion':
+        b.box((-20,0,0),(15,43,18),c);b.box((20,0,0),(14,43,18),c)
+        for j in range(15):
+            x=-12+j*1.65;b.box((x,0,0),(1.2,39,19 if j%2 else 23),a if j%2 else dark)
+        for j in range(16):
+            y=-19+j*2.45;b.box((-22,y,10),(10,2.1,1.4),rgb('E7DCC5'))
+            if j%7 not in (2,6):b.box((-20,y+.8,11),(5,1.1,1),dark)
+        for j in range(8):
+            for m in range(3):_button(b,(17+m*3,-16+j*4,10),.75,a)
+        for s in (-1,1):b.tube([(s*25,13,-2),(s*35,8,-4),(s*35,-11,-4),(s*25,-15,-2)],1,c)
+    elif k in {'xylophone','marimba'}:
+        n=13 if k=='xylophone' else 17
+        for j in range(n):
+            x=-30+j*60/(n-1);length=20-j*.6 if k=='xylophone' else 31-j*.9
+            tint=a if k=='marimba' else (c if j%3 else a)
+            b.box((x,4,0),(3.1,2,length),tint)
+            if k=='marimba':
+                b.tube([(x,1,-length*.3),(x,-13-length*.3,-length*.3)],1.3,rgb('B68C41'))
+        for z in (-6,6):b.tube([(-34,0,z),(34,0,z)],1.3,dark)
+        if k=='marimba':
+            for x in (-28,28):
+                for z in (-9,9):b.tube([(x,0,z),(x,-29,z)],1.4,c)
+        else:
+            b.box((0,-3,0),(71,4,27),dark)
+            b.tube([(-15,8,-14),(12,8,-14)],.8,a);b.ball((12,8,-14),(3,3,3),c)
+    else:
+        b.box((0,0,0),(40,49,9),c);b.ball((0,-5,5),(6,6,.4),dark)
+        b.box((0,11,7),(35,3,4),a);b.box((0,4,8),(35,2,3),silver)
+        for j in range(13):
+            x=-15+j*2.5;length=19-abs(j-6)*1.4;b.box((x,10-length/2,9),(1.6,length,1.2),silver)
+        b.ring((0,-5,5.6),6.8,.4,a,axis='z')
+
+def _percussion(b,k,c,a,dark,silver):
+    if k=='triangle':
+        b.tube([(-27,-22,0),(0,28,0),(28,-22,0),(-17,-22,0)],1.2,c)
+        b.tube([(-1,28,0),(-1,35,0),(3,38,0),(6,34,0),(1,28,0)],.4,rgb('D8CEB4'))
+        b.tube([(-35,0,7),(24,-8,7)],.8,silver);b.box((-33,0,7),(6,3,3),a)
+    elif k=='handbell':
+        b.profile([(0,-23),(23,-23),(21,-21),(16,-14),(9,4),(6,10),(3,11),(0,11)],color=c)
+        b.tube([(0,9,0),(0,33,0)],3,a);b.ball((0,34,0),(4,3,4),a)
+        b.tube([(0,0,0),(0,-25,0)],.7,dark);b.ball((0,-25,0),(3,4,3),dark)
+    elif k=='timpani':
+        b.profile([(0,-26),(10,-24),(21,-15),(27,-1),(28,7),(0,7)],color=c)
+        b.ball((0,8,0),(26,.8,26),a);b.ring((0,8,0),28,1,silver)
+        for j in range(8):
+            t=j*math.tau/8;b.tube([(28*math.cos(t),8,28*math.sin(t)),(25*math.cos(t),-5,25*math.sin(t))],.6,silver)
+        for t in (0,2.1,4.2):b.tube([(14*math.cos(t),-19,14*math.sin(t)),(27*math.cos(t),-36,27*math.sin(t))],1.3,silver)
+        b.box((0,-33,23),(9,3,14),dark)
+    elif k=='bongo':
+        for pos,r,h in [((-16,0,0),15,25),((17,4,3),12,20)]:
+            q=_Builder(c);q.profile([(0,-h),(r*.75,-h),(r,0),(0,0)],color=c);q.ball((0,.8,0),(r,.7,r),a)
+            for j in range(8):
+                t=j*math.tau/8;q.tube([(r*math.cos(t),-2,r*math.sin(t)),(r*.8*math.cos(t),-h*.85,r*.8*math.sin(t))],.5,silver)
+            b.parts+=_copy_pose(q.finish(),(.2,0,.1),pos=pos)
+        b.box((0,-10,0),(10,4,6),dark)
+    else:
+        r,h=(26,14) if k=='snare' else (29,6)
+        b.profile([(0,-h/2),(r,-h/2),(r,h/2),(0,h/2)],color=c);b.ball((0,h/2+.5,0),(r-1,.5,r-1),a)
+        for y in (-h/2,h/2):b.ring((0,y,0),r,1,silver)
+        for j in range(10):
+            t=j*math.tau/10;x=r*math.cos(t);z=r*math.sin(t)
+            if k=='snare':b.tube([(x,-h/2,z),(x,h/2,z)],.8,silver)
+            else:
+                for y in (-2,1):b.ball((x,y,z),(3,.5,3),silver)
+        if k=='snare':
+            for s in (-1,1):b.tube([(s*10,10,-16),(s*24,10,17)],.65,rgb('C4A172'))
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key;c,a=map(rgb,PALETTES[k]);dark=rgb('28313A');silver=rgb('C1D2D3');b=_Builder(c)
+    if k in {'flute','recorder','clarinet','oboe','bassoon'}:_woodwind(b,k,c,a,dark,silver)
+    elif k in {'saxophone','trumpet','trombone','horn','tuba'}:_brass(b,k,c,a,silver)
+    elif k in {'piano','accordion','xylophone','marimba','kalimba'}:_keyboard(b,k,c,a,dark,silver)
+    elif k in {'harp','lyre'}:
+        if k=='harp':
+            b.tube([(-27,-28,0),(-29,-13,0),(-24,18,0),(-16,34,0)],2.6,c)
+            b.tube([(-16,34,0),(0,30,0),(24,13,0)],2,c)
+            b.tube([(-27,-28,0),(24,13,0)],4,a)
+            for j in range(15):
+                t=j/14;x=-23+t*43;y=-25+t*35;top=34-t*19;b.tube([(x,y,1),(x,top,1)],.18,silver)
+            b.box((-25,-31,0),(18,4,15),c)
+        else:
+            b.ball((0,-21,0),(22,13,9),c)
+            for s in (-1,1):b.tube([(s*18,-16,0),(s*25,8,0),(s*20,29,0),(s*11,35,0)],2.5,c)
+            b.tube([(-23,23,0),(23,23,0)],2,a)
+            for j in range(9):x=-15+j*3.75;b.tube([(x,-17,9),(x,22,1)],.23,silver)
+            b.ball((0,-20,9),(6,5,.4),dark)
+    else:_percussion(b,k,c,a,dark,silver)
+    poses={'flute':(.2,-.1,-.25),'recorder':(.2,-.3,.3),'clarinet':(.1,-.2,-.1),'oboe':(.15,.3,.5),
+           'bassoon':(.2,-.3,-.2),'saxophone':(.15,-.3,.12),'trumpet':(.2,-.2,.2),'trombone':(.15,.15,-.25),
+           'horn':(.2,-.3,.15),'tuba':(.3,.2,-.1),'piano':(.7,-.35,0),'accordion':(.16,-.25,.12),
+           'xylophone':(.7,.2,-.3),'marimba':(.65,-.3,.12),'kalimba':(.1,-.2,.2),'timpani':(.55,-.3,.12),
+           'snare':(.65,-.2,-.2),'bongo':(.65,.1,.1),'tambourine':(.7,.2,.35),'handbell':(.25,-.25,.4),
+           'harp':(.15,-.2,-.15),'lyre':(.15,.2,.1),'triangle':(.1,.1,.1)}
+    parts=_copy_pose(b.finish(),poses[k]);pts=np.concatenate([v[:,:3] for (v,i),t,m,r in parts]);lo=pts.min(0);hi=pts.max(0);mid=(lo+hi)/2;s=66/max(hi-lo)
+    out=[]
+    for (v,i),t,m,r in parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-mid)*s;out.append(((v,i),t,.15 if k in {'handbell','horn','trumpet','trombone','tuba','saxophone'} else m,.42))
+    return out
--- before/src/internal_finish48.py
+++ after/src/internal_finish48.py
@@ -0,0 +1,33 @@
+"""Main-app surface hierarchy, scoped away from desktop notifications and artwork."""
+def main_window_style(palette):
+    c=palette
+    return '''
+    QDialog#orbitMainWindow {background:BG;}
+    QDialog#orbitPreferences {background:BG;}
+    QDialog#orbitMainWindow QPushButton {background:RAISED;border:1px solid transparent;border-radius:10px;padding:8px 12px;}
+    QDialog#orbitMainWindow QPushButton:hover {background:SELECTED;}
+    QDialog#orbitMainWindow QPushButton:focus {border:1px solid FOCUS;}
+    QDialog#orbitMainWindow QFrame#windowHeader QPushButton {background:transparent;border:1px solid transparent;padding:0;}
+    QDialog#orbitMainWindow QFrame#windowHeader QPushButton:hover {background:RAISED;}
+    QDialog#orbitMainWindow QFrame#windowHeader QPushButton:focus {border:1px solid FOCUS;}
+    QDialog#orbitPreferences QPushButton {border-radius:10px;}
+    QDialog#orbitMainWindow QFrame#navigationSurface {background:SURFACE;border:1px solid BORDER;border-radius:14px;}
+    QDialog#orbitMainWindow QFrame#navigationSurface QPushButton {background:transparent;border:0;border-left:3px solid transparent;border-radius:8px;min-height:44px;text-align:left;padding:0 12px;}
+    QDialog#orbitMainWindow QFrame#navigationSurface QPushButton:hover {background:RAISED;}
+    QDialog#orbitMainWindow QFrame#navigationSurface QPushButton:checked {background:SELECTED;color:TEXT;border-left:3px solid FOCUS;}
+    QDialog#orbitMainWindow QFrame#navigationSurface QPushButton:focus {border:1px solid FOCUS;}
+    QDialog#orbitMainWindow QFrame#controlsBar {background:transparent;border:0;border-bottom:1px solid BORDER;border-radius:0;}
+    QDialog#orbitMainWindow QTabWidget::pane {border:0;}
+    QDialog#orbitMainWindow QListWidget#historyList {background:SURFACE;border:1px solid BORDER;border-radius:14px;padding:8px;}
+    QDialog#orbitMainWindow QListWidget#historyList::item {padding:16px 12px;margin:3px 0;border:0;border-radius:8px;}
+    QDialog#orbitMainWindow QListWidget#historyList::item:selected {background:SELECTED;border-left:3px solid FOCUS;border-radius:8px;}
+    QDialog#orbitMainWindow QFrame#eventCard {background:SURFACE;border:1px solid BORDER;border-radius:14px;}
+    QDialog#orbitMainWindow QFrame#usagePanel {background:SURFACE;border:0;border-radius:12px;}
+    QDialog#orbitMainWindow QPushButton#disclosure {background:transparent;border:1px solid transparent;border-radius:6px;text-align:left;padding:10px 6px;}
+    QDialog#orbitMainWindow QPushButton#disclosure:hover {background:RAISED;}
+    QDialog#orbitMainWindow QPushButton#disclosure:focus {border:1px solid FOCUS;}
+    QDialog#orbitMainWindow QWidget#workspacePanel QTabWidget::pane {border:0;}
+    QDialog#orbitMainWindow QWidget#workspacePanel QPushButton {border-radius:8px;}
+    QDialog#orbitMainWindow QListWidget#workspaceRecords {background:transparent;border:0;padding:4px 0;}
+    QDialog#orbitMainWindow QListWidget#workspaceRecords::item {border:0;border-radius:8px;padding:10px;}
+    '''.replace('SELECTED',c['selected']).replace('SURFACE',c['surface']).replace('BORDER',c['border']).replace('FOCUS',c['focus']).replace('RAISED',c['raised']).replace('TEXT',c['text']).replace('BG',c['bg'])
--- before/src/leaf_scenes46.py
+++ after/src/leaf_scenes46.py
@@ -0,0 +1,219 @@
+"""숲의 잎: 단일 타원 반복 대신 잎차례·잎맥·갈라짐·군집을 개별 조형합니다."""
+import math
+import numpy as np
+from types import MappingProxyType
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+from paleo_visual46 import rgb
+
+_DATA='''
+maple|E75A29|FFD05A
+ginkgo|EAC125|F8E99B
+oak|B56B2C|E4AB51
+birch|ADC12D|EEE296
+beech|A34742|E5AA6F
+elm|6E9E3D|C6D57A
+willow|3E9D85|96D6A5
+olive|78968B|D1D7B6
+eucalyptus|428F9F|97C7CF
+poplar|D6A72B|E7D16E
+linden|799F31|D1D875
+ivy|216F60|7AB79B
+grape_leaf|B24C62|E8AA6B
+fig_leaf|4B8239|A8BC69
+monstera|15785A|64BE79
+philodendron|466E87|A1B4C0
+lotus_leaf|438D83|9DCCB9
+nasturtium|A5B92F|DAE68B
+clover|368F4F|95CB79
+oxalis|8B356F|DF8CB9
+horse_chestnut|C88C38|F0C56D
+ash|B5A63D|E3D583
+rowan|CF4B30|F3AE59
+fern|287A5B|86C194
+palm|438B45|C4C952
+bamboo|77972E|C7C980
+pine|1C6B62|8BB19C
+fir|2B696D|85B4B6
+rosemary|6F8D9C|BBC5CC
+mint|3DAD73|AFE0B3
+sage|8A9A8C|CDD1B8
+'''
+PALETTES={k:(a,b) for k,a,b in (line.split('|') for line in _DATA.strip().splitlines())}
+COLORS=MappingProxyType({k:'#'+v[0] for k,v in PALETTES.items()})
+
+def _blade(b,pos,angle,w,l,c,a,teeth=0,curl=3):
+    b.blade(pos,angle,w,l,c,curl,teeth)
+    x,y,z=pos
+    def pt(t,s=0):return (x+s*math.cos(angle)-l*t*math.sin(angle),y+s*math.sin(angle)+l*t*math.cos(angle),z+curl*t*t+.7)
+    b.tube([pt(t) for t in np.linspace(.03,.96,24)],.25,a)
+    for t in (.24,.40,.56,.72):
+        for ss in (-1,1):b.tube([pt(t),pt(t+.12,ss*w*.72*math.sin(math.pi*t))],.13,a)
+
+def _outline(b,points,pos,c,a,thick=1.5,relief=3):
+    # Two domed surfaces close around the contour; veins sit above the front.
+    n=len(points);verts=[];ix=[]
+    center=np.asarray(points).mean(0)
+    for side in (1,-1):
+        verts.append((center[0],center[1],side*relief))
+        for j in range(n):verts.append((points[j][0],points[j][1],side*thick*.2))
+    off=n+1
+    for j in range(n):
+        q=(j+1)%n;ix.extend((0,j+1,q+1,off,off+q+1,off+j+1,j+1,off+j+1,q+1,q+1,off+j+1,off+q+1))
+    q=_Builder(c);q.mesh(verts,ix,c);parts=_copy_pose(q.finish(),(0,0,0),pos=pos);b.parts+=parts
+    return center
+
+def _palmate(b,pos,count,r,c,a,deep=.6,rotation=0):
+    pts=[]
+    for j in range(count*2):
+        t=rotation-.38*math.pi+j*(1.76*math.pi)/(count*2-1);rr=r if j%2==0 else r*deep
+        pts.append((rr*math.sin(t),rr*math.cos(t)+r*.30))
+    _outline(b,pts,pos,c,a,1,3)
+    x,y,z=pos
+    for j in range(0,len(pts),2):b.tube([(x,y-r*.45,z+1),(x+pts[j][0]*.85,y+pts[j][1]*.85,z+2)],.28,a)
+
+def _round(b,pos,r,c,a,notch=False,curl=3):
+    pts=[]
+    for j in range(72):
+        t=j*math.tau/72;rr=r*(1+.035*math.sin(t*12));rr*=.3 if notch and abs(t-math.pi)<.18 else 1
+        pts.append((rr*math.cos(t),rr*math.sin(t)))
+    _outline(b,pts,pos,c,a,1,curl)
+    x,y,z=pos
+    for t in np.linspace(0,math.tau,13)[:-1]:b.tube([(x,y,z+curl+.3),(x+r*.86*math.cos(t),y+r*.86*math.sin(t),z+.8)],.20,a)
+
+def _heart(b,pos,w,l,c,a,tilt=0):
+    pts=[]
+    for t in np.linspace(0,math.tau,97)[:-1]:
+        x=16*math.sin(t)**3;y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
+        pts.append((x*w/16,-y*l/30))
+    q=_Builder(c);_outline(q,pts,(0,0,0),c,a,1,3)
+    for yy in np.linspace(-l*.2,l*.45,7):
+        for s in (-1,1):q.tube([(0,yy,3.5),(s*w*.68,yy-l*.2,1)],.2,a)
+    q.tube([(0,-l*.35,3),(0,l*.55,1)],.3,a)
+    b.parts+=_copy_pose(q.finish(),(0,0,tilt),pos=pos)
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key;c,a=map(rgb,PALETTES[k]);wood=rgb('775A36');b=_Builder(c)
+    if k=='maple':
+        _palmate(b,(0,7,0),7,29,c,a,.44);b.tube([(0,-36,0),(0,-8,0)],1,wood)
+    elif k=='ginkgo':
+        b.tube([(-4,-35,0),(0,-7,0),(10,8,0)],.8,wood)
+        for pos,rot,scale in [((-13,4,0),.5,.8),((13,17,-2),-.4,.7),((9,-15,5),-.7,.55)]:
+            q=_Builder(c);pts=[(0,0)]+[(24*math.sin(t),28*math.cos(t)) for t in np.linspace(-1.2,1.2,37)]
+            _outline(q,pts,(0,0,0),c,a,1,2)
+            for t in np.linspace(-1.1,1.1,13):q.tube([(0,0,2),(22*math.sin(t),26*math.cos(t),.6)],.17,a)
+            b.parts+=_copy_pose(q.finish(),(0,0,rot),(scale,scale,scale),pos)
+    elif k=='oak':
+        b.tube([(-23,-26,0),(18,24,0)],.9,wood)
+        for pos,rot,l in [((-17,-18,3),.7,37),((3,2,-1),-.65,44),((14,17,4),.3,32)]:_blade(b,pos,rot,10,l,c,a,3,6)
+    elif k in {'birch','beech','elm','poplar','mint','sage'}:
+        arrangements={
+            'birch':[((-12,-23,0),.4,13,41),((9,-5,-3),-.45,10,33)],
+            'beech':[((-17,-24,0),.4,12,35),((2,-5,-2),-.7,11,32),((11,16,3),.2,8,23)],
+            'elm':[((-10,-30,0),-.3,16,56),((15,-25,5),-.8,7,25)],
+            'poplar':[((-6,-25,0),.6,20,40),((18,-2,-5),-.3,11,25)],
+            'mint':[((-4,-27,0),.85,13,31),((0,-2,0),-.9,15,33),((0,16,0),.2,9,23)],
+            'sage':[((-14,-28,0),.35,10,52),((11,-22,-7),-.7,9,43)]}
+        b.tube([(-5,-37,0),(0,-7,0),(7,28,0)],.7,wood)
+        for pos,rot,w,l in arrangements[k]:_blade(b,pos,rot,w,l,c,a,2 if k!='sage' else 0,7 if k in {'beech','sage'} else 3)
+        if k=='sage':
+            for j in range(55):
+                t=j/54;b.ball((-14+math.sin(j*2.4)*5,-25+t*46,4+8*t*t),(.27,.27,.24),a)
+    elif k in {'willow','olive','bamboo'}:
+        if k=='willow':
+            b.tube([(-27,29,0),(-8,29,0),(12,21,0),(24,9,0)],1,wood)
+            for j in range(9):
+                x=-24+j*5.8;y=28-max(0,j-3)**1.45;_blade(b,(x,y,0),math.pi+.15*(j-4),2.4,28+(j%3)*8,c,a,0,8)
+        elif k=='olive':
+            b.tube([(-30,-16,0),(0,0,0),(30,16,0)],.8,wood)
+            for j in range(5):
+                x=-23+j*11;y=x*.5
+                for s in (-1,1):_blade(b,(x,y,0),s*.95,4,22,c,a,0,2)
+        else:
+            b.tube([(-24,-31,0),(-10,0,0),(4,31,0)],1.5,c)
+            for j in range(4):b.ring((-22+j*8,-26+j*18,0),1.8,.4,a,axis='z')
+            for x,y,ang in [(-14,-12,-1.3),(-10,1,.7),(-2,19,-1.1)]:
+                b.tube([(x,y,0),(x+20*math.cos(ang),y+14,0)],.45,c)
+                for j in range(4):_blade(b,(x+j*5,y+j*4,0),ang+(-.6 if j%2 else .2),2.5,24-j*2,c,a,0,4)
+    elif k=='eucalyptus':
+        b.tube([(-10,-33,0),(0,-3,0),(10,30,0)],.8,wood)
+        for j in range(6):
+            x=-8+j*3;y=-25+j*10;_round(b,(x+(-1)**j*10,y,(-1)**j*2),13-j*.9,c,a,curl=2)
+    elif k in {'linden','philodendron'}:
+        _heart(b,(-5,4,0),27 if k=='linden' else 25,58,c,a,-.18)
+        b.tube([(-7,-36,0),(-4,-10,0)],.8,wood)
+        if k=='linden':_blade(b,(17,-26,-4),-.3,4,54,a,c,0,4)
+        else:_blade(b,(19,-30,3),-.2,5,43,a,c,0,14)
+    elif k in {'ivy','grape_leaf','fig_leaf'}:
+        if k=='ivy':
+            b.tube([(-19,-30,0),(-11,-7,0),(12,11,0),(22,32,0)],.9,wood)
+            for pos,r in [((-14,-17,0),17),((3,3,3),20),((19,24,-3),14)]:_palmate(b,pos,5,r,c,a,.66)
+        else:
+            if k=='fig_leaf':
+                contour=[(0,-22),(-10,-13),(-23,-15),(-31,-5),(-32,8),(-23,15),(-10,9),(-15,24),(-9,35),(0,40),(9,35),(15,24),(10,9),(23,15),(32,8),(31,-5),(23,-15),(10,-13)]
+                _outline(b,contour,(0,-5,0),c,a,1.8,4)
+                for end in [(-25,2),(-7,25),(0,32),(7,25),(25,2)]:b.tube([(0,-25,1),(end[0],end[1],3)],.45,a)
+            else:_palmate(b,(0,5,0),5,31,c,a,.57)
+            b.tube([(0,-37,0),(0,-9,0)],1,wood)
+            if k=='grape_leaf':b.tube([(19+8*math.cos(t),-21+t*2,3+8*math.sin(t)) for t in np.linspace(0,math.pi*3,90)],.45,a)
+    elif k=='monstera':
+        b.tube([(0,-37,0),(0,-5,0),(0,30,0)],1.2,a)
+        for s in (-1,1):
+            for j in range(5):
+                y=-15+j*8;_blade(b,(0,y,0),s*(1.1-j*.09),8-j*.6,30-j*2,c,a,0,5)
+                if j<3:_blade(b,(s*12,y+7,1),s*.3,3.2,12,c,a,0,4)
+    elif k in {'lotus_leaf','nasturtium'}:
+        if k=='lotus_leaf':
+            _round(b,(0,6,0),30,c,a,True,6);b.tube([(0,-35,-5),(0,-10,-5),(0,6,-1)],1,a)
+            b.tube([(20,-8,5),(29,-7,10),(24,3,16)],2,c)
+        else:
+            for pos,r in [((-13,-5,2),21),((16,16,-4),17),((14,-20,6),12)]:
+                _round(b,pos,r,c,a,curl=3);b.tube([(-12,-34,-8),(pos[0],pos[1],pos[2]-2)],.65,rgb('B96951'))
+    elif k in {'clover','oxalis'}:
+        b.tube([(0,-36,0),(0,-7,0)],.8,a)
+        for j in range(3):
+            angle=j*math.tau/3;pos=(13*math.sin(angle),8+13*math.cos(angle),0)
+            if k=='clover':_heart(b,pos,13,27,c,a,-angle)
+            else:
+                pts=[(0,0),(-16,22),(16,22)];q=_Builder(c);_outline(q,pts,(0,0,0),c,a,1,3);b.parts+=_copy_pose(q.finish(),(0,0,-angle),pos=(0,2,0))
+    elif k in {'horse_chestnut','palm'}:
+        b.tube([(0,-37,0),(0,-7,0)],1,wood)
+        for j in range(7 if k=='horse_chestnut' else 17):
+            n=7 if k=='horse_chestnut' else 17;angle=-1.25+j*2.5/(n-1)
+            _blade(b,(0,-7,0),angle,5.4 if n==7 else 2.1,44-10*abs(angle),c,a,2 if n==7 else 0,4)
+    elif k in {'ash','rowan','fern'}:
+        b.tube([(-15,-35,0),(0,0,0),(15,35,0)],.9,wood)
+        n=5 if k=='ash' else 8 if k=='rowan' else 10
+        for j in range(n):
+            t=j/(n-1);x=-13+t*25;y=-29+t*57;l=(23 if k=='ash' else 17)*(1-.55*t)
+            for s in (-1,1):
+                if k=='fern':
+                    b.tube([(x,y,0),(x+s*l,y+10,0)],.3,a)
+                    for m in range(7):_blade(b,(x+s*m*l/7,y+m*10/7,0),s*(.8 if m%2 else 1.8),1.2,8-m*.5,c,a,1,1)
+                else:_blade(b,(x,y,0),s*.95,4 if k=='ash' else 3.3,l,c,a,2,3)
+    elif k in {'pine','fir','rosemary'}:
+        if k=='pine':
+            b.tube([(-22,-30,0),(0,0,0),(19,30,0)],1.4,wood)
+            for j in range(9):
+                x=-18+j*4.2;y=-23+j*5.5
+                for m in range(5):b.tube([(x,y,0),(x+(-1)**j*(7+m*2),y+20+m,(-2+m)*2)],.35,c if m%2 else a)
+        elif k=='fir':
+            b.tube([(0,-34,0),(0,34,0)],1,wood)
+            for j in range(20):
+                y=-29+j*3.1;w=18-j*.5
+                for s in (-1,1):_blade(b,(0,y,0),s*1.4,1.1,w,c,a,0,1)
+        else:
+            for s in (-1,0,1):
+                b.tube([(0,-32,0),(s*14,2,s*3),(s*19,30,s*4)],.7,wood)
+                for j in range(10):
+                    x=s*j*1.8;y=-22+j*5
+                    for side in (-1,1):_blade(b,(x,y,s*3),side*1.1,.8,11,c,a,0,2)
+    else:raise KeyError(k)
+    poses={'oak':(.15,.18,.18),'lotus_leaf':(.5,-.1,-.12),'nasturtium':(.3,.2,.12),'monstera':(.1,-.28,.15),
+           'clover':(.12,.3,-.1),'oxalis':(.15,-.2,.2),'ginkgo':(.08,-.25,-.1),'fern':(.1,.1,-.2)}
+    parts=_copy_pose(b.finish(),poses.get(k,(.16,-.2,.08)))
+    pts=np.concatenate([v[:,:3] for (v,i),t,m,r in parts]);lo=pts.min(0);hi=pts.max(0);mid=(lo+hi)/2;s=66/max(hi-lo)
+    result=[]
+    for (v,i),t,m,r in parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-mid)*s;result.append(((v,i),t,m,.76))
+    return result
--- before/src/legacy_visual46.py
+++ after/src/legacy_visual46.py
@@ -0,0 +1,318 @@
+"""기존 꽃·열매·잎·악기의 개별 아트 디렉션. 색 변형을 새 소재로 세지 않습니다."""
+import math
+import numpy as np
+from calendar_catalog import POOLS
+from calendar_month46 import FEBRUARY
+
+def rgb(value):return tuple((int(value[i:i+2],16)/255)**2.2 for i in (1,3,5))
+
+_PALETTES={
+ 'rose':('#B91855','#FF9C58'),'tulip':('#F52C46','#FFF4AA'),'daffodil':('#FFF266','#FF831E'),
+ 'lily':('#FFF8EF','#DF7495'),'lotus':('#FF77BB','#FFF0AD'),'cherry':('#FFD5E6','#E84889'),
+ 'plum':('#DA2056','#FFE097'),'camellia':('#E21E34','#F9CF43'),'magnolia':('#FFF5D8','#C77BBA'),
+ 'hibiscus':('#D665E2','#FFD5F4'),'sunflower':('#FFD324','#D96B12'),'daisy':('#FFFDF1','#FFC02A'),
+ 'cosmos':('#ED378C','#FFCEEA'),'chrysanthemum':('#F6AB18','#FFF183'),'gerbera':('#FF6C48','#FFF0B5'),
+ 'dahlia':('#8F42DB','#FBA7F1'),'zinnia':('#FF5367','#FFF9BD'),'marigold':('#FF9A1E','#FFE848'),
+ 'carnation':('#FF8F9E','#FFF5DC'),'peony':('#E846A7','#FFCFEC'),'poppy':('#FF473B','#761B40'),
+ 'anemone':('#7167F2','#C7D3FF'),'ranunculus':('#FFD77C','#FFF8D9'),'bellflower':('#6051E5','#E9DFFF'),
+ 'morning_glory':('#247EEA','#DAF7FF'),'petunia':('#C322AF','#F6AAEC'),'foxglove':('#C651B8','#FFF0D2'),
+ 'lavender':('#A16BF2','#E1CCFF'),'hydrangea':('#52BFD9','#C1F5C7'),'lilac':('#C28AE4','#F5D2FF'),
+ 'gujeolcho':('#F9EEE2','#FFCE51'),
+ 'apple':('#F43648','#FFD99A'),'pear':('#D4B94C','#FFF1A9'),'quince':('#E8CB25','#8BC047'),
+ 'peach':('#FFB1A1','#F75C85'),'apricot':('#FFB12E','#FFE9AC'),'plum_fruit':('#623297','#D472BA'),
+ 'cherry_fruit':('#BF1448','#FF7C8D'),'grape':('#7D48D2','#D28FF6'),'orange':('#FF9417','#FFE097'),
+ 'mandarin':('#FFB31D','#FFF0B2'),'lemon':('#F0E52C','#FAFFD4'),'lime':('#74C938','#DAFF98'),
+ 'grapefruit':('#FF8159','#FFD695'),'strawberry':('#F22562','#FFE9A3'),'raspberry':('#D9397F','#FFA4C8'),
+ 'blackberry':('#302D71','#9A7FCC'),'blueberry':('#477AD4','#B5DEFF'),'banana':('#FFE039','#FFF5B0'),
+ 'pineapple':('#E3A43B','#FDE17D'),'mango':('#FFAB21','#F64E64'),'papaya':('#FFA23A','#FFDC79'),
+ 'kiwi':('#8FB940','#E8FFAF'),'watermelon':('#368856','#FF6877'),'melon':('#A8C77B','#FFF0A1'),
+ 'persimmon':('#F88F20','#FFC86B'),'pomegranate':('#C52D4D','#FF8EA7'),'fig':('#8B458E','#FFABB8'),
+ 'starfruit':('#E2E632','#FFFFB0'),'dragonfruit':('#EB367F','#FBEDEB'),'coconut':('#93603F','#FFF8E9'),
+ 'maple':('#F05932','#FFC746'),'ginkgo':('#FFD42E','#FFF4AB'),'oak':('#BA702E','#EDBB58'),
+ 'birch':('#BCD82E','#FFEF8A'),'beech':('#BB4C45','#FAB085'),'elm':('#91B843','#D9EC7B'),
+ 'willow':('#68BA9F','#DAF5B6'),'olive':('#92A89E','#E4E9D8'),'eucalyptus':('#64BDBB','#B4E4E2'),
+ 'poplar':('#D9BF42','#EAF68C'),'linden':('#A8CC4D','#F0E77A'),'ivy':('#387A73','#A4D8B4'),
+ 'grape_leaf':('#BD6C75','#F1BA7F'),'fig_leaf':('#658B44','#C5DF80'),'monstera':('#247F67','#6DCEB7'),
+ 'philodendron':('#617D90','#C6C9E4'),'lotus_leaf':('#5B9D8F','#ABE8CA'),'nasturtium':('#ABC651','#E5F18E'),
+ 'clover':('#50AB65','#AAE28A'),'oxalis':('#8F3F86','#F0A3D7'),'horse_chestnut':('#C78B47','#FFCC71'),
+ 'ash':('#D2B74C','#F4DF89'),'rowan':('#DB5843','#FFB47B'),'fern':('#4C997A','#AAE2AF'),
+ 'palm':('#559F69','#D6DB67'),'bamboo':('#8AB34D','#E6E58D'),'pine':('#368585','#9CC4B7'),
+ 'fir':('#437C7A','#B0CED2'),'rosemary':('#7FA4B0','#D9DDE6'),'mint':('#6CC69A','#C9F7CF'),
+ 'sage':('#B0BBB3','#E6E4DC'),
+ 'violin':('#A94727','#EBA44B'),'viola':('#51264E','#D9869E'),'cello':('#DF9442','#6C3527'),
+ 'bass':('#413834','#B87B4D'),'guitar':('#F2CA7D','#71382F'),'ukulele':('#43A9A1','#F6DDA7'),
+ 'mandolin':('#CD563A','#F7D590'),'lute':('#D9AB59','#66523F'),'harp':('#EBC448','#1E7774'),
+ 'lyre':('#CB8160','#BFDCD0'),'piano':('#202E47','#F2E7D7'),'accordion':('#BB3159','#EBC66A'),
+ 'xylophone':('#38B5CC','#EB5E82'),'marimba':('#C45F39','#D9A94B'),'kalimba':('#537CBA','#EBC47A'),
+ 'flute':('#B9D7E5','#F5FAE6'),'recorder':('#F0D07A','#81412C'),'clarinet':('#273B45','#B7CADD'),
+ 'oboe':('#503531','#E1A75B'),'bassoon':('#A94E29','#EDD4A7'),'saxophone':('#E4AB2E','#FFF1A9'),
+ 'trumpet':('#F0CC46','#E47934'),'trombone':('#CCA278','#EAF3F5'),'horn':('#D4A849','#878997'),
+ 'tuba':('#C68239','#F7D98B'),'snare':('#287FBE','#E7F1EA'),'bongo':('#D98542','#71BAA4'),
+ 'timpani':('#B37349','#E9C9A4'),'tambourine':('#D74962','#F8D76B'),'triangle':('#B7C8ED','#F4DFAD'),
+ 'handbell':('#EED06A','#525173')}
+_MONTH_COLORS={
+ 'orchid':('#C95BDD','#FFE6B5'),'iris':('#5B63ED','#F0C248'),'snowdrop':('#F4FFF5','#84DAA1'),
+ 'crocus':('#B17EF1','#FFAB28'),'cyclamen':('#EF3D90','#FFE0E6'),'hellebore':('#A7C969','#DE8FBD'),
+ 'freesia':('#FFE52F','#ED891F'),'gladiolus':('#F07982','#FFF8AE'),'delphinium':('#3488F5','#D0ECFF'),
+ 'lupine':('#8E49D0','#FFBDEB'),'protea':('#E15D8A','#F8EAC0'),'celosia':('#EA274A','#FF9E36'),
+ 'anthurium':('#D6204B','#FFDA42'),'calla':('#FFF4CD','#DAAD31'),'passionflower':('#9162DD','#F8FAF0'),
+ 'cornflower':('#267BD8','#A7DFF5'),'pansy':('#5933A4','#FFD347'),'snapdragon':('#FFAE63','#EB568E'),
+ 'hollyhock':('#F45491','#FFEDC8'),'evening_primrose':('#FFE245','#EF9945'),'crocosmia':('#FF5C20','#FFC43D'),
+ 'allium':('#B76EE7','#E9D3FE'),'forget_me_not':('#58B6EA','#FFE970'),'edelweiss':('#FFF9DE','#B7C6A8'),
+ 'bokjumeoni':('#E83572','#EAC94E'),'yut_sticks':('#C48A45','#A22F32'),'bokjori':('#D9AE57','#6C9B57')}
+_PALETTES.update(_MONTH_COLORS)
+_PALETTES.update({
+ 'diya':('#F58B2E','#FFDF76'),'fanoos':('#28C6BE','#F4BD43'),
+ 'gingerbread_house':('#C57635','#F7F0D9'),'mooncake':('#DB9D3B','#8B472B'),
+ 'nutcracker':('#E63B54','#2B5C92'),'rice_cake_soup':('#D8EFF5','#F4C859'),
+ 'snow_globe':('#68CBE5','#EAD9FF'),'songpyeon':('#98D487','#F3D5A9'),
+ 'special_children':('#2FBECF','#ED4886'),'special_christmas':('#199779','#FFD065'),
+ 'special_christmas_eve':('#D6446E','#78D4CB'),'special_halloween':('#FA9135','#925AC0'),
+ 'special_hangul':('#E6DABD','#E04B54'),'special_new_year':('#FFCA3A','#3DAFD2'),
+ 'special_valentine':('#EE4888','#F7CB85'),'special_year_end':('#8CAFE5','#E6C04C'),
+ 'city_festival_balloon':('#EB7344','#F5C744'),'city_festival_carnival':('#AF49C6','#40CBB9'),
+ 'city_festival_culture':('#EC994C','#586CC9'),'city_festival_film':('#4F7099','#E8CD89'),
+ 'city_festival_flowers':('#E5619C','#A3D487'),'city_festival_lights':('#FAC853','#F8778A'),
+ 'city_festival_music':('#408DCA','#ED6F9C'),'city_festival_snow':('#A1DCF0','#E8D6F9')})
+COLORS={k:colors[0] for k,colors in _PALETTES.items()}
+
+# 1차 꽃: 실제 꽃의 구조를 따라 서로 다른 꽃머리·배치·곡면을 명시합니다.
+# n, layers, petal width/length, cup curvature, head radius, head tilt, presentation
+_FLOWERS={
+ 'rose':(7,6,8,13,13,0,.12,'close'),'tulip':(6,1,10,22,20,0,-.3,'stem'),
+ 'daffodil':(6,1,7,18,3,0,.24,'trumpet'),'lily':(6,1,5,26,-8,0,-.24,'lily'),
+ 'lotus':(8,4,10,20,7,0,.12,'lotus'),'cherry':(5,1,8,13,3,0,-.4,'branch'),
+ 'plum':(5,1,7,10,5,0,.3,'branch'),'camellia':(7,3,11,15,5,3,-.15,'close'),
+ 'magnolia':(9,1,8,25,17,0,.5,'stem'),'hibiscus':(5,1,15,21,4,4,.05,'column'),
+ 'sunflower':(22,2,4,18,1,12,-.2,'sun'),'daisy':(15,1,3.4,16,2,5,.55,'stem'),
+ 'cosmos':(8,1,10,20,-2,3,-.4,'stem'),'chrysanthemum':(24,5,2,19,9,2,.04,'close'),
+ 'gerbera':(24,3,3.2,22,2,5,-.12,'close'),'dahlia':(12,6,4.5,19,9,1,.4,'close'),
+ 'zinnia':(12,4,6,15,4,5,-.4,'stem'),'marigold':(16,4,4,17,8,2,.32,'close'),
+ 'carnation':(11,5,9,13,10,2,-.24,'ruffle'),'peony':(9,4,14,20,12,3,.15,'close'),
+ 'poppy':(4,1,18,23,5,5,-.35,'poppy'),'anemone':(7,1,12,21,4,7,.15,'anemone'),
+ 'ranunculus':(15,7,6,13,11,1,.4,'close'),'bellflower':(5,1,7,25,9,2,-.45,'star'),
+ 'morning_glory':(5,1,18,24,14,2,-.3,'funnel'),'petunia':(5,1,22,19,9,4,.4,'funnel'),
+ 'foxglove':(5,1,5,9,11,1,.15,'bells'),'lavender':(4,1,2.6,4.5,3,1,-.3,'spires'),
+ 'hydrangea':(4,1,4.5,6,1,1,.15,'sphere'),'lilac':(4,1,3,5,2,1,.35,'cone'),
+ 'gujeolcho':(13,1,2.4,22,-2,4,-.2,'wild')}
+
+def _normal_mesh(vertices,triangles):
+    vertices=np.asarray(vertices,dtype='f4');indices=np.asarray(triangles,dtype='u4')
+    normals=np.zeros_like(vertices);tri=indices.reshape(-1,3)
+    face=np.cross(vertices[tri[:,1]]-vertices[tri[:,0]],vertices[tri[:,2]]-vertices[tri[:,0]])
+    for corner in range(3):np.add.at(normals,tri[:,corner],face)
+    lengths=np.linalg.norm(normals,axis=1);normals[lengths<1e-8]=(0,0,1);lengths=np.maximum(lengths,1e-8)
+    normals/=np.maximum(np.linalg.norm(normals,axis=1,keepdims=True),1e-8)
+    return np.concatenate((vertices,normals),axis=1).astype('f4'),indices
+
+def _flower(spec):
+    from calendar_renderer import sphere_mesh,_transformed,rotation
+    from fruit_surface import surface_tube
+    n,layers,w,length,cup,eye,tilt,presentation=_FLOWERS[spec.key]
+    palette=_PALETTES[spec.key];a,b=map(rgb,palette);green=rgb('#358C69');deep=rgb('#193E53');gold=rgb('#FFD348')
+    parts=[]
+    def orb(pos,scale,tint):parts.append((_transformed(sphere_mesh(1,18,12),pos,scale),tint,0.,.63))
+    def rod(points,r=.8,tint=green):parts.append((surface_tube(points,r,False,10),tint,0.,.7))
+    def petal(center,theta,width,long,bend,tint,ruffle=0):
+        vertices=[];tri=[]
+        for side in (-1,1):
+            for j in range(15):
+                t=j/14;shape=math.sin(math.pi*t)**(.52 if presentation=='poppy' else .78)
+                for i in range(9):
+                    u=i/4-1;x=width*shape*u;y=long*t
+                    z=bend*t*t+ruffle*math.sin(u*9+t*12)*shape+.6*u*u+side*.35*shape
+                    vertices.append((center[0]+x*math.cos(theta)-y*math.sin(theta),center[1]+x*math.sin(theta)+y*math.cos(theta),center[2]+z))
+        side_count=135
+        for side in range(2):
+            for j in range(14):
+                for i in range(8):
+                    p=side*side_count+j*9+i;q=p+9
+                    tri.extend((p,q,p+1,p+1,q,q+1) if side else (p+1,q,p,q+1,q,p+1))
+        parts.append((_normal_mesh(vertices,tri),tint,0.,.58))
+    def bloom(center,scale=1,phase=0):
+        for layer in range(layers):
+            shrink=1-layer/(layers+1)*.67
+            for j in range(n):
+                theta=math.tau*j/n+phase+layer*.27
+                blend=(layer/max(1,layers-1))*.62+(j%3)*.055
+                tint=tuple(a[q]*(1-blend)+b[q]*blend for q in range(3))
+                petal((center[0],center[1],center[2]+layer*1.5*scale),theta,w*shrink*scale,length*shrink*scale,cup*shrink*scale,tint,
+                    2.2*scale if presentation in ('ruffle','poppy') else .35*scale)
+        if eye:
+            orb((center[0],center[1],center[2]+layers*1.5+1),(eye*scale,eye*scale,2.5*scale),deep if presentation in ('poppy','anemone','sun') else gold)
+        if presentation in ('lily','column','anemone','poppy','sun'):
+            count=37 if presentation=='sun' else 12 if presentation in ('anemone','poppy') else 6
+            for j in range(count):
+                t=j*2.4;r=math.sqrt(j/count)*eye*.9 if presentation=='sun' else (eye+3)*scale
+                x=center[0]+r*math.cos(t);y=center[1]+r*math.sin(t)
+                if presentation=='sun':orb((x,y,center[2]+6),(1.0,1.,.8),rgb('#8B531E'))
+                else:rod([(center[0],center[1],center[2]+3),(x,y,center[2]+10*scale)],.35*scale,gold);orb((x,y,center[2]+10*scale),(1.,1.6,1.),gold)
+        if presentation=='column':rod([(center[0],center[1],6),(center[0]+4,center[1]+5,26)],1.2,gold)
+        if presentation=='trumpet':
+            # Central fluted trumpet, viewed obliquely rather than a flat disc.
+            for j in range(12):
+                t=math.tau*j/12
+                rod([(math.cos(t)*3,math.sin(t)*3,1),(math.cos(t)*5,math.sin(t)*5,13),(math.cos(t)*8,math.sin(t)*8,17)],1.3,b)
+    if presentation=='branch':
+        rod([(-28,-23,-4),(-8,-7,-1),(15,8,1),(27,25,2)],1.8,rgb('#804C3C'))
+        centers=((-14,-12,0), (8,6,2),(22,21,1)) if spec.key=='cherry' else ((-21,-16,0),(3,3,2))
+        for i,c in enumerate(centers):bloom(c,.55 if spec.key=='cherry' else .8,i*.4)
+    elif presentation in ('bells','spires','cone','sphere'):
+        rod([(-7,-34,-5),(-3,-10,-2),(0,21,0)],1.1)
+        if presentation=='sphere':
+            for j in range(43):
+                t=j*2.4;z=1-2*(j+.5)/43;r=math.sqrt(1-z*z)
+                # Multiple small four-petal flowers form one hydrangea head.
+                center=(17*r*math.cos(t),10+17*z,8*r*math.sin(t));bloom(center,.65,j*.4)
+        elif presentation=='spires':
+            for stalk,height in ((-9,21),(0,30),(9,17)):
+                rod([(stalk*.4,-33,-4),(stalk,-4,0),(stalk,height,0)],.65)
+                for j in range(13):
+                    t=j*2.4;y=height-23+j*1.8;r=2.6*(1-j/22)
+                    bloom((stalk+r*math.cos(t),y,r*math.sin(t)),.65,t)
+        elif presentation=='cone':
+            for j in range(57):
+                t=j*2.4;y=-8+j*.58;r=(26-y)*.36+1
+                bloom((r*math.cos(t),y,r*math.sin(t)),.65,t)
+        else:
+            for j in range(11 if presentation!='spires' else 19):
+                y=-15+j*(3 if presentation=='spires' else 4);r=(18-y)*.24+2
+                if presentation=='bells':
+                    center=(r*(-1 if j%2 else 1),y,2);bloom(center,.48,.7*j)
+                else:
+                    t=j*2.4;bloom((r*math.cos(t),y,r*math.sin(t)),.43 if presentation=='spires' else .48,t)
+    else:
+        if presentation not in ('close','lotus','ruffle'):
+            rod([(-9,-42,-7),(-4,-24,-3),(0,0,0)],1.15)
+            petal((-5,-25,-3),-1.1,5,17,2,green)
+            if presentation in ('stem','wild','sun'):petal((-7,-31,-5),1.2,4,13,-2,rgb('#7EBF55'))
+        bloom((0,0,0))
+        if presentation=='lotus':
+            for j in range(8):
+                t=j*math.tau/8;petal((0,-3,-5),t,10,27,-1,rgb('#65BA8B'))
+    # Each flower has its own photographed posture, while the runtime still rotates continuously.
+    matrix=rotation((1,0,0),tilt)@rotation((0,0,1),-.12 if presentation=='stem' else .08)
+    result=[]
+    for (v,i),t,m,r in parts:
+        v=v.copy();v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T
+        result.append(((v,i),t,m,r))
+    return result
+
+_PRESENTATIONS={
+ 'violin':(.15,0,-.5),'viola':(-.22,.5,.24),'cello':(.1,-.2,0),'bass':(.3,.4,-.2),
+ 'guitar':(.1,.2,.5),'ukulele':(-.1,-.35,-.6),'mandolin':(.3,.5,.35),'lute':(-.4,-.35,-.35),
+ 'flute':(.45,0,.4),'recorder':(-.1,.2,-.5),'clarinet':(.4,-.3,.17),'oboe':(-.3,.35,-.25),
+ 'bassoon':(.5,.2,.3),'piano':(.25,-.25,0),'accordion':(-.1,.4,-.2),'xylophone':(.6,0,-.2),
+ 'marimba':(.25,.2,.1),'kalimba':(.6,-.15,.3),'snare':(.55,.1,0),'bongo':(.35,-.25,.1),
+ 'apple':(.1,.2,-.13),'pear':(-.2,.3,.35),'mango':(.25,.4,-.5),'papaya':(.5,-.3,.2),
+ 'coconut':(.3,.1,-.35),'watermelon':(.2,-.4,.1),'pineapple':(-.2,.3,.15),'banana':(.5,.2,-.3)}
+
+def _fruit_section(spec):
+    """단면은 각 과일의 실제 씨·과육·껍질 구조로 구분합니다."""
+    from calendar_renderer import sphere_mesh,_transformed,lathe,rotation
+    from fruit_surface import surface_tube
+    parts=[];key=spec.key
+    def ball(pos,scale,tint,rough=.6):parts.append((_transformed(sphere_mesh(1,20,12),pos,scale),rgb(tint),0.,rough))
+    def line(points,r,tint):parts.append((surface_tube(points,r,False,10),rgb(tint),0.,.65))
+    if key=='coconut':
+        outer=lathe([(0,-25),(12,-22),(23,-10),(25,1),(23.5,1),(20,-10),(10,-21),(0,-23)],56)
+        inner=lathe([(0,-21),(10,-19),(20,-8),(23,1),(20.5,1),(18,-7),(9,-17),(0,-19)],56)
+        parts.extend(((outer,rgb('#8F4B2D'),0.,.9),(inner,rgb('#FFF6DE'),0.,.62)))
+        for j in range(34):
+            t=j*2.4;line([(24*math.cos(t),-1,24*math.sin(t)),(21*math.cos(t),-10,21*math.sin(t)),(12*math.cos(t),-21,12*math.sin(t))],.26,'#5B3527')
+        mat=rotation((1,0,0),.65)
+        return [((np.concatenate((v[:,:3]@mat.T,v[:,3:]@mat.T),axis=1).astype('f4'),i),c,m,r) for (v,i),c,m,r in parts]
+    settings={
+        'kiwi':(20,27,12,'#855934','#82D33B'),
+        'papaya':(20,34,13,'#D49725','#FF8F35'),
+        'mango':(24,30,13,'#EE7C26','#FFC632'),
+        'grapefruit':(29,26,15,'#F9C451','#F56D8A'),
+        'fig':(22,28,13,'#713569','#F58D9B'),
+        'pomegranate':(25,26,14,'#BC2854','#FFE1B2'),
+        'lime':(18,20,13,'#4C962D','#BAEB65'),
+        'lemon':(18,30,12,'#F2D42E','#FFF3A1')}
+    if key=='watermelon':
+        vertices=[(-28,-19,0),(28,-19,0),(0,25,0),(-28,-19,-15),(28,-19,-15),(0,25,-15)]
+        triangles=[0,1,2,5,4,3,0,3,1,1,3,4,1,4,2,2,4,5,2,5,0,0,5,3]
+        parts.append((_normal_mesh(vertices,triangles),rgb('#FA526F'),0.,.6))
+        line([(-28,-19,1),(-15,-23,1),(0,-25,1),(15,-23,1),(28,-19,1)],3.3,'#247E52')
+        line([(-27,-17,2),(-14,-20,2),(0,-22,2),(14,-20,2),(27,-17,2)],1.2,'#D9F3A2')
+        for x,y in ((-12,-7),(10,-6),(0,8),(-5,-15),(16,-14)):
+            ball((x,y,1.8),(1.2,2.3,.65),'#402739')
+        return parts
+    if key not in settings:return None
+    w,h,depth,skin,flesh=settings[key]
+    vertices=[];triangles=[]
+    for j in range(25):
+        phi=math.pi*j/24
+        for i in range(41):
+            theta=math.pi*i/40
+            vertices.append((w*math.sin(phi)*math.cos(theta),h*math.cos(phi),-depth*math.sin(phi)*math.sin(theta)))
+    for j in range(24):
+        for i in range(40):
+            p=j*41+i;q=p+41;triangles.extend((p,q,p+1,p+1,q,q+1))
+    parts.append((_normal_mesh(vertices,triangles),rgb(skin),0.,.7))
+    cap=[(0,0,.1)]+[(w*.94*math.cos(t),h*.94*math.sin(t),.1) for t in np.linspace(0,math.tau,81)]
+    fan=[]
+    for i in range(1,81):fan.extend((0,i,i+1))
+    parts.append((_normal_mesh(cap,fan),rgb(flesh),0.,.58))
+    if key=='kiwi':
+        ball((0,0,.6),(5,17,.6),'#FFF5C5')
+        for j in range(31):
+            t=j*math.tau/31;ball((10*math.cos(t),19*math.sin(t),.9),(.8,1.5,.55),'#2E2B34')
+    elif key=='papaya':
+        ball((0,0,.6),(9,24,.8),'#6B3025')
+        for j in range(47):
+            t=j*2.4;radius=math.sqrt((j+.5)/47)
+            ball((7.5*radius*math.cos(t),22*radius*math.sin(t),2),(1.7,1.9,1.4),'#30293D',.3)
+    elif key=='mango':
+        for x in (-12,-4,4,12):line([(x,-21,.7),(x,-5,1.1),(x,13,.7)],.42,'#E59015')
+        for y in (-14,-4,6,16):line([(-15,y,.7),(0,y,1.1),(15,y,.7)],.4,'#E59015')
+    elif key in ('grapefruit','lime','lemon'):
+        for j in range(11 if key=='grapefruit' else 8):
+            t=j*math.tau/(11 if key=='grapefruit' else 8)
+            line([(0,0,.5),(w*.89*math.cos(t),h*.89*math.sin(t),.5)],.52,'#FFF2CD')
+        ball((0,0,.8),(2.5,3,.7),'#FFF6E0')
+    elif key=='fig':
+        for j in range(90):
+            t=j*2.4;rr=math.sqrt((j+.5)/90)
+            ball((w*.72*rr*math.cos(t),h*.82*rr*math.sin(t),.7),(.45,.9,.35),'#FDE1AC')
+    elif key=='pomegranate':
+        for j in range(63):
+            t=j*2.4;rr=math.sqrt((j+.5)/63)
+            ball((w*.8*rr*math.cos(t),h*.83*rr*math.sin(t),1),(1.7,2.0,1.3),'#D5225B',.24)
+        for j in range(6):
+            t=j*math.tau/6;line([(0,0,2),(w*.87*math.cos(t),h*.88*math.sin(t),1)],.8,'#FFE5BB')
+    return parts
+
+def geometry(spec,color,base_parts):
+    if spec.key in _FLOWERS:return _flower(spec)
+    if spec.category=='열매':
+        section=_fruit_section(spec)
+        if section is not None:return section
+    from calendar_renderer import rotation
+    key=spec.key;a,b=map(rgb,_PALETTES[key]);result=[]
+    # Existing individually modeled anatomy is preserved; material zones are enhanced locally.
+    all_points=np.concatenate([part[0][0][:,:3] for part in base_parts]);low=all_points.min(0);high=all_points.max(0)
+    span=np.maximum(high-low,1e-3)
+    pose=_PRESENTATIONS.get(key,(0,0,0));matrix=rotation((1,0,0),pose[0])@rotation((0,1,0),pose[1])@rotation((0,0,1),pose[2])
+    for (v,i),t,metal,rough in base_parts:
+        v=v.copy();centroid=v[:,:3].mean(0);height=(centroid[1]-low[1])/span[1]
+        tint=np.asarray(t,dtype=float)
+        if spec.category=='잎':
+            blend=max(0,min(1,height))*.72
+            tint=np.array(a)*(1-blend)+np.array(b)*blend
+            # Curl and relief follow long-axis proportion; veins remain separate raised parts.
+            v[:,2]+=np.sin((v[:,1]-low[1])/span[1]*math.pi)*(1.6+spec.width*.055)
+        elif spec.category=='악기':
+            if metal<.3 and np.max(tint)-np.min(tint)<.28:tint=np.array(a)*.75+np.array(b)*.25*height
+            rough=min(rough,.42 if spec.recipe in ('bowed','guitar','lute','piano') else .6)
+        else:
+            # Stronger petal faces or ripe surfaces keep their authored secondary materials.
+            saturation=float(np.max(tint)-np.min(tint))
+            if saturation>.06 and np.linalg.norm(tint-np.array(color))<.6:
+                tint=np.array(a)*(.82+.18*height)+np.array(b)*.13*height
+        v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T
+        lengths=np.linalg.norm(v[:,3:],axis=1,keepdims=True);v[:,3:]/=np.maximum(lengths,1e-8)
+        result.append(((v,i),tuple(np.clip(tint,0,1)),metal,rough))
+    return result
--- before/src/locale_catalog48.py
+++ after/src/locale_catalog48.py
@@ -0,0 +1,82 @@
+"""Bundled UI translation catalogs; user conversation data never enters a catalog."""
+from pathlib import Path
+from functools import lru_cache
+from string import Formatter
+import json,sys,hashlib
+
+LANGUAGES=(('ko','한국어'),('en','English'),('ja','日本語'),('zh-Hans','简体中文'),
+    ('zh-Hant','繁體中文'),('es','Español'),('fr','Français'),('de','Deutsch'),
+    ('pt-BR','Português (Brasil)'),('it','Italiano'),('ru','Русский'),('uk','Українська'),
+    ('tr','Türkçe'),('pl','Polski'),('nl','Nederlands'),('id','Bahasa Indonesia'),
+    ('vi','Tiếng Việt'),('th','ไทย'),('ar','العربية'),('hi','हिन्दी'))
+RTL_LANGUAGES=frozenset(('ar',))
+
+def root():return Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/locales'
+
+def fields(text):
+    return sorted((name,spec,conversion) for _,name,spec,conversion in Formatter().parse(text) if name is not None)
+
+def unique_object(pairs):
+    result={}
+    for key,value in pairs:
+        if key in result:raise ValueError('Duplicate translation key')
+        result[key]=value
+    return result
+
+
+def review_fingerprints(source, strings):
+    """Bind a review receipt to both source meanings and translated text."""
+    def digest(value):
+        body=json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
+        return hashlib.sha256(body).hexdigest()
+    return {'source_sha256':digest(source),'strings_sha256':digest(strings)}
+
+
+def catalog_ready(catalog, source):
+    strings=catalog.get('strings',{})
+    review=catalog.get('review')
+    if (catalog.get('review_state')!='ready' or set(strings)!=set(source)
+            or not isinstance(review,dict) or type(review.get('reviewed_entries')) is not int
+            or review['reviewed_entries']!=len(source)):
+        return False
+    return all(review.get(key)==value for key,value in review_fingerprints(source,strings).items())
+
+@lru_cache(maxsize=20)
+def read_catalog(language,directory=None):
+    if language not in dict(LANGUAGES) or language in ('ko','en'):raise ValueError('Invalid translation language')
+    path=(Path(directory) if directory is not None else root())/(language+'.json')
+    if path.stat().st_size>512*1024:raise ValueError('Translation catalog too large')
+    value=json.loads(path.read_bytes(),object_pairs_hook=unique_object)
+    if (not isinstance(value,dict) or type(value.get('schema_version')) is not int
+            or value.get('schema_version')!=1 or value.get('language')!=language
+            or value.get('review_state') not in ('draft','ready')):
+        raise ValueError('Translation catalog identity or review state mismatch')
+    entries=value.get('strings')
+    if not isinstance(entries,dict) or len(entries)>2000:raise ValueError('Translation entries invalid')
+    for key,text in entries.items():
+        if not isinstance(key,str) or not isinstance(text,str) or not key or not text or len(text)>8000:
+            raise ValueError('Translation text invalid')
+        if fields(key)!=fields(text):raise ValueError('Translation format fields mismatch')
+    return value
+
+def statuses(source,directory=None):
+    result=[]
+    for code,name in LANGUAGES:
+        if code in ('ko','en'):
+            result.append({'code':code,'name':name,'translated':len(source),'required':len(source),'available':True,'state':'built_in'})
+            continue
+        try:
+            catalog=read_catalog(code,str(directory) if directory is not None else None)
+            keys=set(catalog['strings']);matched=len(keys&set(source))
+            available=catalog_ready(catalog,source)
+            result.append({'code':code,'name':name,'translated':matched,'required':len(source),
+                'available':available,'state':('review_stale' if catalog['review_state']=='ready' and not available else catalog['review_state']),'unknown_keys':len(keys-set(source))})
+        except (OSError,ValueError,TypeError):
+            result.append({'code':code,'name':name,'translated':0,'required':len(source),'available':False,'state':'missing_or_invalid'})
+    return result
+
+def require_release_catalogs(source,directory=None):
+    report=statuses(source,directory)
+    missing=[row['code'] for row in report if not row['available']]
+    if missing:raise ValueError('20개 언어의 번역·검토가 필요합니다: '+', '.join(missing))
+    return report
--- before/src/mammal_january_actions46.py
+++ after/src/mammal_january_actions46.py
@@ -0,0 +1,107 @@
+"""January mammals composed as individual actions, with small supporting terrain."""
+import math
+import numpy as np
+import mammal_january_scene46 as B
+
+# Action, camera (roll/pitch/yaw), terrain, four knee/foot offsets.
+SCENES = {
+ 'elephant':('천천히 걷는 코끼리',(.02,.27,-.68),'ochre',[(5,2,9,0),(-7,9,-13,13),(-4,1,-8,0),(6,5,12,6)]),
+ 'giraffe':('긴 보폭의 기린',(-.04,.18,.78),'savanna',[(7,2,13,1),(-8,10,-17,14),(-6,1,-12,0),(8,6,16,8)]),
+ 'rhinoceros':('흙턱을 넘는 코뿔소',(.12,.22,-.92),'clay',[(5,5,10,12),(-4,2,-8,3),(-3,0,-5,0),(2,4,7,7)]),
+ 'hippopotamus':('물가에서 쉬는 하마',(.02,.35,.98),'water',[(0,4,-3,8),(-4,7,-9,11),(3,4,5,9),(-3,8,-7,12)]),
+ 'dromedary':('모래 언덕을 걷는 단봉낙타',(.09,.16,-.55),'dune',[(9,0,16,-1),(-8,9,-13,13),(-8,2,-14,0),(9,7,15,10)]),
+ 'llama':('돌길을 오르는 라마',(.15,.24,1.03),'slate',[(6,6,13,14),(-5,2,-9,5),(-4,0,-7,0),(4,6,8,9)]),
+ 'alpaca':('발을 모으고 쉬는 알파카',(-.04,.31,-.96),'meadow',[(1,6,-5,10),(-3,8,-10,14),(2,7,7,12),(0,9,6,15)]),
+ 'horse':('앞발을 드는 말',(.08,.21,.59),'earth',[(6,12,3,24),(-4,2,-7,1),(-2,0,-3,0),(3,3,6,2)]),
+ 'zebra':('방향을 바꾸는 얼룩말',(-.08,.30,-1.03),'drygrass',[(8,5,14,7),(-6,11,-10,15),(-4,1,-7,0),(7,4,11,5)]),
+ 'donkey':('좁은 길을 디디는 당나귀',(.10,.17,.86),'stonepath',[(3,4,7,8),(-3,1,-5,0),(-3,1,-6,0),(4,6,8,10)]),
+ 'tapir':('숲 가장자리의 맥',(-.03,.30,-.64),'forest',[(4,2,8,1),(-5,6,-9,8),(-2,1,-5,0),(5,4,8,5)]),
+ 'camel':('낮은 자세로 쉬는 쌍봉낙타',(-.04,.24,1.12),'gravel',[(0,8,-8,17),(-2,8,-10,18),(2,7,10,16),(0,7,8,16)]),
+ 'bison':('힘 있게 디디는 들소',(.06,.22,-1.14),'prairie',[(7,1,12,0),(-5,7,-10,10),(-4,0,-7,0),(6,5,10,6)]),
+ 'muskox':('눈밭에 선 사향소',(-.03,.20,.90),'snow',[(1,1,2,0),(-1,2,-3,2),(-1,0,-2,0),(2,2,3,1)]),
+ 'yak':('비탈길을 오르는 야크',(.15,.26,-.73),'ice_slate',[(4,6,8,13),(-3,2,-5,3),(-2,0,-3,0),(3,5,6,8)]),
+ 'water_buffalo':('진흙 둑의 물소',(.01,.30,1.02),'mud',[(3,2,7,1),(-4,5,-7,7),(-3,0,-4,0),(4,2,6,4)]),
+ 'moose':('습지를 건너는 말코손바닥사슴',(.04,.25,-.94),'wetland',[(6,10,11,19),(-4,1,-8,1),(-5,1,-9,0),(5,7,9,12)]),
+ 'reindeer':('눈길을 걷는 순록',(-.06,.21,.64),'snow_track',[(8,2,14,1),(-7,10,-13,14),(-5,0,-9,0),(7,5,12,7)]),
+ 'gazelle':('땅을 박차는 가젤',(.12,.15,-.45),'sandstone',[(3,9,-4,17),(-5,6,-10,11),(4,0,10,-1),(1,3,9,4)]),
+ 'ibex':('바위턱을 딛는 아이벡스',(.18,.27,.82),'crag',[(1,8,4,15),(-3,4,-5,8),(-1,0,-3,0),(4,4,7,6)]),
+ 'bighorn':('몸을 돌리는 큰뿔양',(-.07,.32,-1.06),'redrock',[(4,3,9,4),(-4,8,-9,12),(-2,0,-5,0),(6,3,11,4)]),
+ 'warthog':('빠른 걸음의 혹멧돼지',(.06,.20,.72),'dust',[(5,4,11,5),(-6,7,-12,11),(-3,1,-7,0),(6,4,12,5)]),
+ 'boar':('숲 바닥을 걷는 멧돼지',(-.04,.29,-.85),'leafsoil',[(4,2,8,1),(-4,8,-9,12),(-3,0,-6,0),(5,3,9,5)]),
+ 'anteater':('앞발을 들어 탐색하는 큰개미핥기',(.07,.22,.56),'loam',[(4,10,2,18),(-3,1,-5,0),(-3,0,-5,0),(3,4,6,6)]),
+ 'aardvark':('땅을 파는 땅돼지',(-.11,.26,-1.02),'burrow',[(6,-2,12,-1),(-4,7,2,12),(-3,1,-6,0),(4,2,7,2)]),
+ 'armadillo':('낮은 돌을 넘는 아르마딜로',(.11,.25,.96),'pebble',[(2,4,6,7),(-3,1,-5,1),(-2,0,-4,0),(4,3,7,5)]),
+ 'pangolin':('꼬리로 균형 잡는 천산갑',(.15,.24,-.62),'mossstone',[(1,8,-2,13),(-2,6,-5,10),(-2,0,-4,0),(3,2,6,3)]),
+ 'porcupine':('몸을 돌리는 호저',(-.05,.34,.79),'shale',[(2,3,5,4),(-3,6,-6,9),(-2,0,-4,0),(4,2,7,3)]),
+ 'cheetah':('전력으로 달리는 치타',(.03,.17,-.52),'sprint',[(6,-1,12,1),(-7,9,-16,17),(-8,-1,-14,0),(9,8,17,13)]),
+ 'hedgehog':('작은 발로 걷는 고슴도치',(-.06,.32,1.13),'humus',[(2,2,5,3),(-3,4,-5,6),(-1,0,-3,0),(3,2,5,3)]),
+}
+COLORS=dict(B.COLORS)
+FEATURES={k:v[0] for k,v in SCENES.items()}
+COLORS['beaver']='#865737'
+FEATURES['beaver']='물가에서 네 발로 이동하는 비버 · 납작한 비늘 꼬리'
+PALETTE={'snow':'B9D9E0','snow_track':'92BDCF','ice_slate':'667F99','water':'316E7E','wetland':'487C75','mud':'746150','meadow':'659565','savanna':'B19A55','drygrass':'8F9857','forest':'48775C','mossstone':'5C8776','leafsoil':'785B4E','humus':'66536B','clay':'B57050','redrock':'A45C49','sandstone':'C9A274','dune':'C7A065','ochre':'AA8851','earth':'92734F','slate':'667D8B','stonepath':'8D9292','gravel':'A39480','prairie':'8B8862','crag':'7A848A','dust':'B39473','loam':'816947','burrow':'9E744C','pebble':'9B917C','shale':'79878A','sprint':'B1A16E'}
+
+def beaver_scene():
+    b=B._Builder(B.base._hex_rgb('#865737'))
+    b.colors.update(a=B.base._hex_rgb('#865737'),w=B.base._hex_rgb('#BC9562'),d=B.base._hex_rgb('#302D25'),ear=B.base._hex_rgb('#644737'),land=B.base._hex_rgb('#467D7C'),shadow=B.base._hex_rgb('#305D61'))
+    B._loft(b,[(-33,10,3,4),(-24,12,13,12),(-8,14,17,14),(12,15,15,12),(24,15,9,8)],'a')
+    B._sweep(b,[(20,16,0,8),(28,18,0,7)],'a')
+    B._loft(b,[(23,20,5,6),(31,20,8,7),(41,15,5,6),(47,13,2,4)],'a')
+    # A broad horizontal paddle, not an upright person-like silhouette.
+    tail=[(-68,1,1,3),(-61,2,1.7,11),(-47,3,2,13),(-35,5,2,8),(-29,7,2,3)]
+    B._loft(b,tail,'d')
+    for x,z in [(-60,6),(-54,10),(-47,11),(-40,8)]:
+        b.R((x-2,5,-z),(x+2,5,z),.35,'ear')
+    for shoulder,knee,foot in [((15,8,-8),(22,0,-10),(27,-5,-11)),((16,8,8),(17,0,11),(19,-5,12)),((-21,7,-9),(-27,-1,-11),(-23,-7,-13)),((-20,7,9),(-25,-1,12),(-31,-7,14))]:
+        B._sweep(b,[(*shoulder,3),(*knee,2),(*foot,1.4)],'a');B._foot(b,foot,1.8,'paw')
+    for sign in (-1,1):
+        B._eye(b,34,23,sign*6.8,.45)
+        b.E((25,26,sign*6),(2.4,2.7,1.3),'a');b.E((25.4,26.4,sign*7),(1.4,1.6,.4),'ear')
+        for y in (12,14,16):b.R((43,y,sign*4),(50,y+1,sign*10),.12,'w')
+    b.E((46,15,0),(1.5,1.5,3.4),'d')
+    for z in (-.9,.9):b.B((47,10,z),(1.2,2,1.5),'w')
+    B._face(b,[(-28,-10,20),(25,-10,17),(34,-10,-8),(-17,-10,-14),(-39,-10,5)],'land')
+    out=[];angle=-.67;c,s=math.cos(angle),math.sin(angle);matrix=np.array(((c,0,s),(0,1,0),(-s,0,c)))
+    for (v,ix),t,m,r in b.parts:
+        v=v.copy();v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T;out.append(((v,ix),t,.01,.8))
+    return out
+
+def geometry(spec,color,base_parts=None):
+    if spec.key=='beaver':return beaver_scene()
+    if spec.key not in SCENES:return base_parts
+    k=spec.key;action,pose,terrain,deltas=SCENES[k]
+    a,w,d,oldpose,body,neck,head,original=B.DATA[k]
+    legs=[]
+    for limb,(kx,ky,fx,fy) in zip(original,deltas):
+        shoulder,knee,foot=limb
+        legs.append([shoulder,(knee[0]+kx,knee[1]+ky,knee[2]),(foot[0]+fx,foot[1]+fy,foot[2])])
+    b=B._Builder(B.base._hex_rgb('#'+a))
+    b.colors.update(a=B.base._hex_rgb('#'+a),w=B.base._hex_rgb('#'+w),d=B.base._hex_rgb('#'+d),p=B.base._hex_rgb('#B68B7B'),s=B.base._hex_rgb('#88857A'),t=B.base._hex_rgb('#6D6856'),water=B.base._hex_rgb('#496F7A'))
+    B._loft(b,body,'a');B._sweep(b,neck,'a');B._loft(b,head,'a')
+    radii={'elephant':(7,5,4.5),'rhinoceros':(7,4.2,3.4),'hippopotamus':(7,4.4,3.5),'bison':(6,3.2,2.5),'water_buffalo':(5,3,2.5)}.get(k,(3.4,1.8,1.1) if k in ('giraffe','horse','zebra','donkey','llama','reindeer','gazelle','ibex','moose','cheetah') else (4,2.1,1.6))
+    kind='elephant' if k=='elephant' else 'rhino' if k=='rhinoceros' else 'hippo' if k=='hippopotamus' else 'horse' if k in ('horse','zebra','donkey') else 'paw' if k in ('anteater','aardvark','armadillo','pangolin','porcupine','cheetah','hedgehog') else 'hoof'
+    for points in legs:
+        B._sweep(b,[(*p,r) for p,r in zip(points,radii)],'a');b.E(points[1],(radii[1]*1.05,radii[1]*1.2,radii[1]),'a');B._foot(b,points[-1],radii[-1]*1.3,kind)
+    B._details(b,k)
+    if k=='giraffe':B._giraffe_pattern(b)
+    # A low irregular terrain patch occupies only the area underneath the animal.
+    floor=min(p[-1][1] for p in legs)-3
+    land=B.base._hex_rgb('#'+PALETTE[terrain]);shadow=tuple(x*.62 for x in land);b.colors.update(land=land,land_shadow=shadow)
+    x0=min(p[-1][0] for p in legs)-6;x1=max(p[-1][0] for p in legs)+6
+    edge=[(x0,floor,-10),(x0+7,floor,-19),(x1-5,floor,-17),(x1,floor,-5),(x1-4,floor,14),(x0+9,floor,18),(x0-2,floor,6)]
+    B._face(b,list(reversed(edge)),'land')
+    for p,q in zip(edge,edge[1:]+edge[:1]):B._face(b,[p,q,(q[0],floor-2,q[2]),(p[0],floor-2,p[2])],'land_shadow')
+    # Distinct supporting ledges follow the authored steps, without extra decorative objects.
+    if terrain in ('slate','crag','redrock','pebble','ice_slate','stonepath'):
+        for j,limb in enumerate(legs):
+            x,y,z=limb[-1]
+            if y>floor+7:
+                B._face(b,[(x-6,floor,z-5),(x+6,floor,z-5),(x+5,y-2,z-4),(x-4,y-2,z-4)],'land_shadow')
+                B._face(b,[(x-4,y-2,z-4),(x+5,y-2,z-4),(x+6,y-2,z+4),(x-5,y-2,z+5)],'land')
+    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw)
+    matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
+    out=[]
+    for (v,ix),t,metal,rough in b.parts:
+        v=v.copy();v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T;out.append(((v,ix),t,.01,.78))
+    return out
--- before/src/mammal_january_scene46.py
+++ after/src/mammal_january_scene46.py
@@ -0,0 +1,366 @@
+"""January mammals: authored whole-body anatomy, not a shared portrait template."""
+import math
+import numpy as np
+from dataclasses import replace
+from types import MappingProxyType
+import nature_visual46 as base
+from decade_objects_b02_46 import _Builder
+VERSION='46.visual.2'
+# key|hide|underside/horn|marking|pose|torso x,y,vertical radius,lateral radius|neck sweep x,y,z,r|head loft|four individually articulated limbs (shoulder/knee/ankle)
+ROWS=r"""
+elephant|85878A|DFD3AE|4D5356|.02,.12,.29|-39,18,7,8/-29,21,22,17/-7,23,26,20/15,24,25,20/31,23,16,15|25,24,0,13/34,29,0,15|25,31,10,12/35,32,17,15/46,26,15,13/52,22,7,9|20,15,-12/23,-10,-12/25,-32,-12;21,15,12/17,-10,14/13,-30,15;-25,14,-12/-28,-9,-12/-32,-31,-12;-25,14,12/-24,-8,13/-19,-27,14
+ giraffe|D9AD57|F0DEB8|855031|.01,.06,-.31|-27,26,5,6/-19,29,13,10/0,31,15,12/19,34,15,12/26,35,8,8|18,35,0,8/22,50,0,7/27,67,0,5/33,81,0,4|29,83,4,4/36,84,6,5/47,80,4,4/51,79,2,3|18,26,-7/23,-5,-8/24,-36,-8;18,26,7/15,-5,9/10,-32,9;-18,24,-7/-20,-7,-8/-20,-35,-8;-18,24,7/-23,-5,8/-31,-33,8
+rhinoceros|8C9084|C3B28E|454C44|-.01,.10,.35|-38,12,7,8/-26,16,20,15/-5,20,24,18/15,20,25,18/28,13,17,14|23,11,0,12/31,9,0,13|27,14,12,11/38,10,12,11/49,4,7,8/55,2,4,6|18,10,-11/22,-11,-12/24,-28,-12;19,10,11/17,-10,13/12,-27,14;-25,9,-10/-28,-10,-11/-27,-27,-12;-25,9,10/-28,-9,11/-35,-25,11
+hippopotamus|9E7E84|D6AC9D|544A50|.01,.09,-.49|-35,7,7,9/-26,10,20,19/-5,12,23,22/18,12,22,21/30,11,15,16|24,13,0,15/32,15,0,15|27,19,8,14/39,22,9,17/52,19,6,16/57,16,3,12|19,2,-13/22,-12,-15/25,-25,-15;19,2,13/16,-13,16/12,-24,16;-24,2,-13/-26,-12,-15/-27,-24,-15;-24,2,13/-24,-12,16/-18,-23,17
+dromedary|C89B60|E7C89A|71543B|.01,.08,.23|-33,14,5,6/-25,16,12,10/-7,18,15,12/14,18,14,11/25,16,8,7|18,19,0,7/23,30,0,6/26,45,0,4/38,52,0,4|35,53,3,4/42,53,5,5/52,49,4,4/57,49,2,3|19,11,-7/24,-8,-8/21,-36,-8;19,11,7/15,-8,9/9,-33,10;-22,10,-7/-29,-8,-8/-24,-35,-8;-22,10,7/-21,-9,8/-29,-34,9
+llama|BA774E|E6D6AF|4D3D32|-.02,.10,-.29|-28,12,5,6/-20,14,14,10/0,15,15,11/18,16,13,10/25,18,6,6|17,20,0,6/20,34,0,5/21,48,0,4|18,49,3,3/25,50,6,5/35,47,4,4/39,47,2,3|17,8,-7/20,-10,-7/19,-32,-8;17,8,7/14,-10,8/9,-29,8;-19,6,-7/-22,-11,-7/-18,-31,-8;-19,6,7/-22,-10,8/-29,-29,9
+alpaca|E1D6BF|B99B75|695847|.02,.12,.44|-26,7,5,6/-18,10,16,13/0,10,17,14/17,12,15,12/23,15,7,7|17,16,0,8/19,28,0,7/23,38,0,6|20,39,4,4/28,41,7,6/36,39,4,4/39,38,2,3|15,3,-8/17,-10,-8/18,-25,-8;16,3,8/14,-10,9/10,-23,10;-18,2,-8/-20,-10,-8/-16,-24,-8;-18,2,8/-21,-10,9/-27,-23,9
+horse|A34D2E|D8B18A|382922|-.01,.08,.20|-37,12,4,5/-29,15,14,10/-12,17,17,13/9,19,18,13/25,20,12,10|19,23,0,10/26,35,0,8/34,45,0,5|29,46,4,4/36,46,8,6/44,37,6,5/54,29,4,4/57,28,2,3|20,12,-8/26,-7,-8/28,-34,-8;20,12,8/14,-4,9/5,-22,10;-25,9,-8/-30,-8,-8/-23,-34,-8;-25,9,8/-20,-7,9/-29,-32,9
+zebra|E4DECA|F1E9D5|292D2D|.01,.09,-.18|-33,12,4,5/-25,14,14,11/-5,16,16,13/13,18,17,12/24,19,10,8|18,22,0,9/24,33,0,7/30,39,0,5|26,41,4,4/33,41,7,5/42,34,5,4/50,27,3,4|18,10,-8/20,-9,-8/20,-30,-8;18,10,8/14,-8,9/10,-28,10;-22,8,-8/-28,-8,-8/-23,-30,-8;-22,8,8/-20,-8,9/-28,-28,10
+donkey|92918A|DCD4BA|4E4B43|.02,.11,.38|-31,10,4,5/-23,13,13,10/-3,14,14,11/15,15,15,10/23,17,8,7|17,18,0,8/24,31,0,7/29,37,0,5|25,39,4,4/32,39,8,6/42,32,5,5/50,28,4,4|17,8,-7/21,-9,-8/19,-28,-8;17,8,7/12,-8,8/7,-26,8;-22,7,-7/-26,-10,-8/-21,-28,-8;-22,7,7/-20,-9,8/-26,-26,8
+tapir|333F43|D8D6C7|171F25|.01,.12,-.28|-34,6,4,6/-25,10,17,13/-7,12,20,16/15,13,20,15/26,11,11,9|23,13,0,9/31,14,0,8|27,17,5,6/35,17,9,7/44,12,6,5/48,8,3,3|19,4,-9/22,-11,-10/22,-25,-10;19,4,9/16,-9,10/11,-22,11;-24,2,-9/-26,-11,-10/-22,-25,-10;-24,2,9/-23,-10,10/-28,-23,11
+camel|AA7948|D2B482|60452F|-.02,.08,-.29|-33,5,4,5/-24,8,13,10/-4,10,15,12/17,11,14,11/26,13,7,7|20,15,0,8/21,29,0,7/29,42,0,5/39,45,0,4|36,47,3,4/43,47,5,5/54,43,4,4/59,42,2,3|18,4,-8/25,-17,-8/11,-28,-9;18,4,8/27,-15,9/14,-25,10;-24,1,-8/-35,-17,-8/-16,-28,-9;-24,1,8/-33,-15,9/-14,-25,10
+bison|65432D|B38C5E|342A24|.01,.10,.26|-38,10,4,6/-29,12,13,11/-11,17,18,15/10,24,27,18/24,18,21,15|20,13,0,14/28,9,0,13|23,13,10,10/32,12,14,13/40,3,10,11/46,0,5,8|18,8,-11/24,-11,-12/22,-29,-12;18,8,11/14,-9,13/8,-26,13;-27,4,-9/-32,-12,-10/-25,-29,-11;-27,4,9/-25,-11,10/-32,-27,11
+muskox|6E5740|C2AF87|302F2A|-.01,.11,-.37|-32,7,4,5/-24,10,17,14/-3,12,20,17/17,13,19,15/27,10,11,10|21,9,0,10/29,7,0,10|25,9,8,8/34,9,10,10/43,4,6,7/47,2,3,5|19,2,-9/21,-10,-10/20,-26,-10;19,2,9/15,-11,11/11,-24,11;-24,1,-9/-28,-12,-10/-23,-26,-10;-24,1,9/-22,-10,11/-28,-24,11
+yak|746A59|B5A789|3F4038|.02,.08,.25|-36,11,4,5/-27,14,15,12/-6,16,20,15/14,19,23,16/25,15,14,11|21,16,0,10/30,15,0,9|26,19,6,7/34,18,10,8/44,10,6,6/49,7,3,4|20,7,-9/22,-11,-10/23,-29,-10;20,7,9/16,-10,11/12,-27,12;-26,5,-9/-29,-11,-10/-24,-29,-10;-26,5,9/-24,-10,11/-31,-27,11
+water_buffalo|626F71|C1C0A6|303F42|.01,.07,-.43|-37,9,4,6/-28,12,16,13/-7,14,19,16/14,16,20,16/27,13,13,11|22,13,0,10/31,10,0,10|27,14,7,8/35,13,11,10/47,4,7,8/52,0,4,6|20,5,-10/23,-12,-11/23,-31,-11;20,5,10/15,-9,12/10,-28,12;-27,4,-10/-31,-12,-11/-25,-31,-11;-27,4,10/-25,-10,12/-33,-28,12
+moose|91613B|C4AC81|45382B|-.01,.08,.29|-34,17,4,5/-25,20,14,10/-7,23,17,12/14,27,20,13/25,27,11,9|19,30,0,9/24,41,0,8/31,47,0,6|28,49,5,5/37,48,9,7/46,40,8,7/54,35,5,6/57,34,3,5|18,18,-8/23,-5,-8/23,-37,-8;18,18,8/14,-3,9/8,-34,10;-24,14,-8/-29,-8,-8/-24,-37,-8;-24,14,8/-22,-7,9/-31,-35,10
+reindeer|AE8C62|E4D8BA|554A3C|.01,.10,-.22|-30,13,4,5/-22,16,13,10/-4,18,15,12/15,20,16,11/24,22,8,7|17,25,0,8/25,35,0,6/30,38,0,4|27,40,3,4/34,39,6,5/43,33,5,4/48,31,3,3|18,11,-7/21,-9,-8/22,-31,-8;18,11,7/13,-7,8/8,-27,9;-22,9,-7/-27,-9,-8/-21,-31,-8;-22,9,7/-20,-8,8/-28,-28,9
+gazelle|CE9451|E8D8B5|3B3329|-.03,.05,.31|-28,20,3,4/-20,22,9,7/0,23,11,8/18,25,10,7/24,26,6,5|18,27,0,6/23,37,0,4/29,44,0,3|26,46,2,3/33,46,5,4/41,41,3,3/45,40,1.5,2|17,20,-5/34,12,-6/44,7,-7;17,20,5/27,2,7/31,-12,8;-20,18,-5/-37,7,-6/-48,1,-7;-20,18,5/-30,-2,7/-39,-17,8
+ibex|A18C66|DBC8A3|51483C|.02,.05,-.32|-29,13,4,5/-21,15,12,9/-3,17,14,11/15,20,15,11/23,23,8,7|18,24,0,7/25,33,0,6/30,36,0,4|27,37,3,4/34,37,7,5/42,32,4,4/46,29,2,3|18,14,-7/29,5,-8/35,-8,-8;18,14,7/28,8,8/37,-6,9;-21,8,-7/-25,-10,-8/-20,-30,-8;-21,8,7/-18,-10,8/-28,-27,9

```
