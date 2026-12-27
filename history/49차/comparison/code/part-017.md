# Full comparison

[Index](README.md) · [Previous](part-016.md) · [Next](part-018.md)

```diff
-        raise TypeError('조형 날짜는 datetime.date여야 합니다.')
-    if not FIRST_DATE <= value <= LAST_DATE:
-        raise ValueError('날짜별 조형 지원 범위는 2026-01-01부터 2099-12-31까지입니다.')
-    country=normalize_country(country)
-    key=value.isoformat()
-    seed=_seed_for_date(value)
-    collection=collection_for_month(value.year,value.month)
-    subject=OBJECTS[collection.subjects[value.day-1]]
-    # 기본색에 가까운 범위에서 날짜별 색을 정하며 형상 차이의 대용으로 쓰지 않습니다.
-    accent=_month_palette(value.year,value.month)[value.day-1]
-    import json
-    city_ref=json.loads(city_identity) if city_identity else None
-    special=special_for_date(value,country,city_ref)
-    if special is not None:
-        return Design(value,special.name,special.name if '특집' in special.name else special.name+' 특집',key,special.color,seed,
-                      value.day-1,((value.year-2026)+(seed%1000003)/1000003)/74,
-                      special.key,special.recipe,'','','특집 대상 하나')
-    return Design(value,subject.name,collection.title,key,accent,seed,
-                  value.day-1,((value.year-2026)+(seed%1000003)/1000003)/74,
-                  subject.key,subject.recipe,collection.anchor_id,collection.companion_id,collection.composition)
-
-
-def design_for_date(value, country='KR', city_ref=None):
-    """도시 문맥이 없는 기존 호출은 그대로 유지합니다."""
-    from calendar_city import city_key
-    if city_ref is not None:
-        from city_festivals import get_city_catalog_revision
-        revision=get_city_catalog_revision()
-    else:revision=''
-    return _design_for_date(value,country,city_key(city_ref),revision)
-
-
-design_for_date.cache_clear=_design_for_date.cache_clear
-design_for_date.cache_info=_design_for_date.cache_info
-
-
-def all_designs():
-    """현재 모델만 렌더하며 이 반복자는 작은 카탈로그를 작성할 때만 사용합니다."""
-    value=FIRST_DATE
-    while value<=LAST_DATE:
-        yield design_for_date(value)
-        value+=timedelta(days=1)
+"""2026~2099년의 날짜별 조형 규칙입니다. 외부 데이터와 계정 정보를 사용하지 않습니다."""
+from dataclasses import dataclass
+from datetime import date, datetime, timedelta, timezone
+import hashlib
+import colorsys
+import calendar
+from functools import lru_cache
+from calendar_catalog import OBJECTS, collection_for_month, all_collections
+from calendar_specials import special_for_date, normalize_country
+
+FIRST_DATE = date(2026,12,1)
+LAST_DATE = date(2099,12,31)
+KST = timezone(timedelta(hours=9))
+THEMES = tuple(row.title for row in all_collections())
+
+
+@dataclass(frozen=True)
+class Design:
+    date: date
+    title: str
+    theme: str
+    key: str
+    accent: str
+    seed: int
+    variant: int
+    year_variant: float
+    object_id: str
+    shape_recipe: str
+    anchor_id: str
+    companion_id: str
+    composition: str
+    artwork_state: str = 'prepared'
+
+
+def current_date(utc_offset=None):
+    """기본은 한국 날짜이며 검증된 도시 시차가 있으면 그 도시 날짜를 사용합니다."""
+    if utc_offset is not None and (type(utc_offset) is not int or not -43200<=utc_offset<=50400):
+        raise ValueError('도시 시차는 UTC-12시간부터 UTC+14시간 사이의 정수 초여야 합니다.')
+    zone=KST if utc_offset is None else timezone(timedelta(seconds=utc_offset))
+    return datetime.now(zone).date()
+
+
+def _seed_for_date(value):
+    return int.from_bytes(hashlib.sha256(('calendar-art-v1:'+value.isoformat()).encode('ascii')).digest()[:8],'big')
+
+
+def _raw_accent(value, subject, seed):
+    rgb=tuple(int(subject.color[i:i+2],16)/255 for i in (1,3,5))
+    h,s,v=colorsys.rgb_to_hsv(*rgb)
+    color=colorsys.hsv_to_rgb((h+(seed%29-14)/1000)%1,min(.72,s+.025*(value.day%3)),min(.96,v+.004*(value.day%7)))
+    return tuple(round(channel*255) for channel in color)
+
+
+@lru_cache(maxsize=888)
+def _month_palette(year, month):
+    """반올림 충돌만 가장 가까운 미사용 RGB로 옮기고 월별 결과를 불변 보관합니다."""
+    collection=collection_for_month(year,month)
+    used=set();colors=[]
+    for day in range(1,calendar.monthrange(year,month)[1]+1):
+        value=date(year,month,day)
+        rgb=_raw_accent(value,OBJECTS[collection.subjects[day-1]],_seed_for_date(value))
+        if rgb in used:
+            # 월 최대31색보다 후보가 많으며 8비트 경계의 모서리에서도 64개가 남습니다.
+            offsets=sorted(((r,g,b) for r in range(-3,4) for g in range(-3,4) for b in range(-3,4)),
+                           key=lambda x:(sum(v*v for v in x),abs(x[0])+abs(x[1]),x))
+            for delta in offsets:
+                candidate=tuple(a+b for a,b in zip(rgb,delta))
+                if all(0<=channel<=255 for channel in candidate) and candidate not in used:
+                    rgb=candidate
+                    break
+            else:raise RuntimeError('날짜별 미사용 색 후보를 찾지 못했습니다.')
+        used.add(rgb);colors.append('#'+''.join(f'{channel:02X}' for channel in rgb))
+    return tuple(colors)
+
+
+# 46차 실행 경로는 반복 소재용 월 색상 888개를 시작할 때 미리 계산하지 않습니다.
+# 보존한 이전 달력 비교 도구가 필요할 때만 캐시를 지연 생성합니다.
+
+
+@lru_cache(maxsize=4)
+def _design_for_date(value, country, city_identity, catalog_revision):
+    """유효한 날짜만 허용하며 지원 범위 밖을 다른 날짜로 몰래 대체하지 않습니다."""
+    if type(value) is not date:
+        raise TypeError('조형 날짜는 datetime.date여야 합니다.')
+    if not FIRST_DATE <= value <= LAST_DATE:
+        raise ValueError('날짜별 조형 지원 범위는 2026-12-01부터 2099-12-31까지입니다.')
+    country=normalize_country(country)
+    key=value.isoformat()
+    seed=_seed_for_date(value)
+    collection=collection_for_month(value.year,value.month)
+    subject=OBJECTS[collection.subjects[value.day-1]]
+    # 기본색에 가까운 범위에서 날짜별 색을 정하며 형상 차이의 대용으로 쓰지 않습니다.
+    accent=_month_palette(value.year,value.month)[value.day-1]
+    import json
+    city_ref=json.loads(city_identity) if city_identity else None
+    special=special_for_date(value,country,city_ref)
+    if special is not None:
+        return Design(value,special.name,special.name if '특집' in special.name else special.name+' 특집',key,special.color,seed,
+                      value.day-1,((value.year-2026)+(seed%1000003)/1000003)/74,
+                      special.key,special.recipe,'','','특집 대상 하나')
+    return Design(value,subject.name,collection.title,key,accent,seed,
+                  value.day-1,((value.year-2026)+(seed%1000003)/1000003)/74,
+                  subject.key,subject.recipe,collection.anchor_id,collection.companion_id,collection.composition)
+
+
+def design_for_date(value, country='KR', city_ref=None):
+    """46차는 미준비 날짜를 이전 반복 모형으로 대체하지 않습니다."""
+    from daily_runtime46 import subject_for_date
+    from calendar_specials import subject_for_id
+    from regional_calendar46 import selection
+    if type(value) is not date or not FIRST_DATE<=value<=LAST_DATE:raise ValueError('지원 날짜 범위 오류')
+    from design_sync47 import remote_design
+    remote=remote_design(value,normalize_country(country),city_ref)
+    if remote is not None:return remote
+    regional=selection(value,country,city_ref)
+    if regional['status']=='pending':
+        return Design(value,regional['title']+' · 특집 제작 중','특집 · '+regional['title'],value.isoformat(),
+                      '#91d8b4',_seed_for_date(value),value.day-1,0.,'','', '', '', '기념일 그림 미준비','pending')
+    if regional['status']=='prepared':subject=regional['subject'];theme='특집 · '+regional['title']
+    else:subject,theme=subject_for_date(value,normalize_country(country))
+    spec=subject_for_id(subject.render_key)
+    return Design(value,subject.name,theme,value.isoformat(),spec.color,_seed_for_date(value),
+                  value.day-1,0.,spec.key,spec.recipe,'','','날짜별 새 소재 하나')
+
+
+from daily_runtime46 import clear as _clear_unique_calendar,subject_for_date as _unique_subject
+design_for_date.cache_clear=_clear_unique_calendar
+design_for_date.cache_info=_unique_subject.cache_info
+
+
+def all_designs():
+    """현재 모델만 렌더하며 이 반복자는 작은 카탈로그를 작성할 때만 사용합니다."""
+    value=FIRST_DATE
+    while value<=LAST_DATE:
+        yield design_for_date(value)
+        value+=timedelta(days=1)
--- before/src/calendar_gpu_child.py
+++ after/src/calendar_gpu_child.py
@@ -14,9 +14,9 @@
 
 def _renderer_factory(size, check_cancelled=None):
     # 무거운 native import는 이 전용 프로세스의 렌더 실행 스레드 한 곳에서만 수행합니다.
-    from calendar_renderer import CalendarRenderer
+    from remote_renderer48 import RemoteRenderer
     if check_cancelled: check_cancelled()
-    return CalendarRenderer(size, check_cancelled=check_cancelled)
+    return RemoteRenderer(size, check_cancelled=check_cancelled)
 
 
 def _catalog(payload, previous):
@@ -81,8 +81,9 @@
             if preparing:
                 kind = kind.removeprefix('prepare_')
             if kind not in ('calendar', 'observatory'): raise GpuProtocolError('GPU 요청 종류 오류')
-            expected = ({'kind', 'date', 'elapsed', 'country', 'city_ref', 'identity', 'output_size', 'catalog'}
+            expected = ({'kind', 'date', 'elapsed', 'country', 'city_ref', 'special_mode', 'identity', 'output_size', 'catalog'}
                         if kind == 'calendar' else {'kind', 'scene', 'elapsed', 'identity', 'output_size', 'catalog'})
+            if kind=='calendar' and 'model' in payload:expected.add('model')
             if set(payload) != expected: raise GpuProtocolError('GPU 요청 필드 오류')
             elapsed = payload['elapsed']
             if type(elapsed) not in (int, float): raise GpuProtocolError('GPU 모션 시각 형식 오류')
@@ -98,8 +99,19 @@
                 from calendar_specials import normalize_country
                 value = date.fromisoformat(payload['date']); country = normalize_country(payload['country'])
                 city = normalize_calendar_city(payload['city_ref'])
-                identity = {'date': value.isoformat(), 'country': country, 'city': city}
+                from regional_calendar46 import set_mode,normalize_mode
+                special_mode=normalize_mode(payload['special_mode']);set_mode(special_mode)
+                identity = {'date': value.isoformat(), 'country': country, 'city': city,'special_mode':special_mode}
+                descriptor=payload.get('model')
+                if descriptor is not None:
+                    from remote_assets48 import validate_model_descriptor,load_gpu_model
+                    if not isinstance(descriptor,dict) or set(descriptor)!={'path','identity','model'}:raise GpuProtocolError('GPU 원격 모형 문맥 오류')
+                    model=validate_model_descriptor(descriptor['model'])
+                    identity['model']={'sha256':model['sha256'],'identity':descriptor['identity'],'category':model['category']}
                 if payload['identity'] != identity: raise GpuProtocolError('GPU 요청 날짜·지역 문맥 오류')
+                if descriptor is not None and preparing:
+                    check();renderer.set_model(*load_gpu_model(descriptor));check()
+                elif descriptor is None and hasattr(renderer,'clear_model'):renderer.clear_model()
                 image = renderer.render(value, elapsed, country=country, city_ref=city)
             else:
                 from observatory_scene import normalize_scene
--- before/src/calendar_gpu_process.py
+++ after/src/calendar_gpu_process.py
@@ -157,7 +157,11 @@
     def respond(self, request_id, meta, pixels=b'', width=0, height=0, deadline=None):
         raw = encode_control(meta, RESPONSE_LIMIT)
         if len(pixels) > PIXEL_LIMIT: raise GpuProtocolError('GPU 응답 픽셀 상한 초과')
-        with self.locked(deadline if deadline is not None else time.monotonic() + .25):
+        # The parent already enforces an absolute five-second frame deadline.
+        # A UI/GIL scheduling pause can hold its short copy section beyond 250 ms.
+        # Do not turn that recoverable backpressure into a terminal GPU error.
+        cancel=(lambda:self.event('stop')) if meta.get('status')=='frame' else None
+        with self.locked(deadline if deadline is not None else time.monotonic() + FRAME_TIMEOUT_SECONDS,cancel):
             req, _, qlen, *_ = self._header()
             if req != request_id: raise GpuProtocolError('GPU 응답 요청 ID 불일치')
             self._write(RESPONSE_OFFSET, raw)
@@ -355,9 +359,18 @@
         from calendar_specials import normalize_country
         if type(value) is not date: raise ValueError('GPU 날짜 형식 오류')
         city = normalize_calendar_city(city_ref); country = normalize_country(country)
-        identity = {'date': value.isoformat(), 'country': country, 'city': city}
-        return self._render({'kind': 'calendar', 'date': value.isoformat(), 'elapsed': elapsed,
-                             'country': country, 'city_ref': city, 'identity': identity})
+        from regional_calendar46 import get_mode
+        special_mode=get_mode()
+        identity = {'date': value.isoformat(), 'country': country, 'city': city,'special_mode':special_mode}
+        payload={'kind': 'calendar', 'date': value.isoformat(), 'elapsed': elapsed,
+                 'country': country, 'city_ref': city,'special_mode':special_mode, 'identity': identity}
+        from design_sync47 import remote_design,remote_model_descriptor
+        design=remote_design(value,country,city)
+        descriptor=remote_model_descriptor(design) if design is not None else None
+        if descriptor is not None:
+            payload['model']=descriptor
+            identity['model']={'sha256':descriptor['model']['sha256'],'identity':descriptor['identity'],'category':descriptor['model']['category']}
+        return self._render(payload)
 
     def render_observatory(self, scene, elapsed=0):
         from observatory_scene import normalize_scene
--- before/src/calendar_month46.py
+++ after/src/calendar_month46.py
@@ -0,0 +1,203 @@
+"""월 단위로 추가하는 자체 제작 입체 소재. 색 변형을 새 소재로 세지 않습니다."""
+import math
+from types import MappingProxyType
+from calendar_catalog import ObjectSpec
+
+FEBRUARY = (
+ ('orchid','난초','#BC83CE','넓은 양쪽 꽃잎과 중앙 입술꽃잎'),
+ ('iris','아이리스','#7567C8','위로 선 꽃잎과 아래로 처진 세 꽃잎'),
+ ('snowdrop','스노드롭','#E5EFE4','굽은 줄기 끝에 아래를 향한 흰 꽃'),
+ ('crocus','크로커스','#AD82CE','낮은 컵 모양 꽃과 주황색 암술'),
+ ('cyclamen','시클라멘','#DA709F','뒤로 젖혀 올라간 다섯 꽃잎'),
+ ('hellebore','헬레보루스','#C3CDA1','넓은 다섯 꽃받침과 촘촘한 수술'),
+ ('freesia','프리지어','#E8C948','옆으로 굽은 줄기의 노란 나팔꽃'),
+ ('gladiolus','글라디올러스','#E88E9D','긴 꽃대 한쪽에 층층이 핀 꽃'),
+ ('delphinium','델피니움','#7795E4','푸른 꽃들이 달린 곧은 꽃대'),
+ ('lupine','루피너스','#A886CF','촘촘한 층으로 뾰족해지는 꽃 이삭'),
+ ('protea','프로테아','#D48C9D','큰 꽃머리를 감싸는 뾰족한 포엽'),
+ ('celosia','맨드라미','#CF4B65','물결처럼 주름진 붉은 볏'),
+ ('anthurium','안스리움','#CE5263','심장 모양의 붉은 불염포와 긴 노란 꽃대'),
+ ('bokjumeoni','복주머니','#D36787','둥근 비단 주머니와 조임끈'),
+ ('yut_sticks','윷','#C9A474','네 개의 반원 나무 막대와 표식'),
+ ('bokjori','복조리','#C9AC72','대나무로 엮은 오목한 조리와 손잡이'),
+ ('calla','칼라','#E6E4CE','하나로 말린 흰 불염포와 노란 중심'),
+ ('passionflower','시계꽃','#AEA4DE','방사형 실 모양 부화관과 십자 중심'),
+ ('cornflower','수레국화','#6F9BDE','가장자리가 갈라진 푸른 꽃잎'),
+ ('pansy','팬지','#9B77BD','큰 다섯 꽃잎과 짙은 얼굴 무늬'),
+ ('snapdragon','금어초','#E2A1BA','벌어진 입 모양 꽃이 달린 꽃대'),
+ ('hollyhock','접시꽃','#D480A1','긴 줄기의 크고 납작한 둥근 꽃'),
+ ('evening_primrose','달맞이꽃','#E9D05A','둥근 네 꽃잎과 십자 암술'),
+ ('crocosmia','크로코스미아','#E78A4F','한쪽으로 휘어진 꽃대의 가는 주황 꽃'),
+ ('allium','알리움','#B492CD','긴 줄기 끝의 둥근 작은 별꽃 무리'),
+ ('forget_me_not','물망초','#91BEE3','노란 눈이 있는 작은 하늘색 꽃 무리'),
+ ('edelweiss','에델바이스','#DFE2D2','솜털처럼 흰 별 모양 포엽과 작은 중심'),
+)
+MONTH_SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','month46_'+k,c,1,1,24,30,f) for k,n,c,f in FEBRUARY})
+
+def geometry(spec,color):
+    import numpy as np
+    from calendar_renderer import sphere_mesh,box,lathe,_transformed,rotation
+    from fruit_surface import surface_tube
+    parts=[];green=(.045,.19,.07);gold=(.68,.43,.04);white=(.83,.85,.76);dark=(.045,.014,.06)
+    def add(mesh,pos=(0,0,0),tint=color,rough=.65):
+        parts.append((_transformed(mesh,pos),tint,0.,rough))
+    def ball(pos,scale,tint=color):add(_transformed(sphere_mesh(1,20,12),scale=scale),pos,tint)
+    def line(points,r=.65,tint=green):add(surface_tube(points,r,False,8),tint=tint)
+    def petal(center,theta,width,length,tint=color,curl=2.,lean=0.):
+        # 닫힌 꽃잎 표면: 앞뒤 두께와 끝의 굽음을 함께 모델링합니다.
+        v=[];idx=[];cx,cy,cz=center
+        for side in (-1,1):
+            for j in range(13):
+                t=j/12;spread=math.sin(math.pi*t)**.72
+                for i in range(9):
+                    u=i/4-1;a=width*spread*u;b=length*t
+                    depth=curl*t*t+lean*b+side*.45*spread+.8*u*u*spread
+                    x=cx+a*math.cos(theta)-b*math.sin(theta)
+                    y=cy+a*math.sin(theta)+b*math.cos(theta)
+                    v.append((x,y,cz+depth,0,0,side))
+        for s in range(2):
+            off=s*117
+            for j in range(12):
+                for i in range(8):
+                    a=off+j*9+i;b=a+9
+                    idx.extend((a,b,a+1,a+1,b,b+1) if s else (a+1,b,a,b+1,b,a+1))
+        for j in range(12):
+            for edge in (0,8):
+                a=j*9+edge;b=a+9;idx.extend((a,a+117,b,b,a+117,b+117))
+        verts=np.array(v,dtype='f4');indices=np.array(idx,dtype='u4')
+        # 실제 표면에서 부드러운 법선을 계산합니다.
+        normals=np.zeros((len(v),3),dtype='f4');tri=indices.reshape(-1,3)
+        face=np.cross(verts[tri[:,1],:3]-verts[tri[:,0],:3],verts[tri[:,2],:3]-verts[tri[:,0],:3])
+        for corner in range(3):np.add.at(normals,tri[:,corner],face)
+        lengths=np.linalg.norm(normals,axis=1,keepdims=True)
+        zero=lengths[:,0]<1e-8
+        normals/=np.maximum(lengths,1e-8)
+        normals[zero]=np.array([(0,0,-1) if i<117 else (0,0,1) for i in np.flatnonzero(zero)],dtype='f4').reshape(-1,3)
+        verts[:,3:]=normals
+        add((verts,indices),tint=tint)
+    def bloom(center,n,w,l,tint=color,curl=2.,offset=0,eye=2.):
+        for i in range(n):petal(center,offset+i*math.tau/n,w,l,tint,curl)
+        if eye:ball((center[0],center[1],center[2]+2),(eye,eye,1.8),gold)
+    def stem(top=(0,5,0)):
+        line([(0,-35,0),(-2,-15,0),top],1.1)
+        petal((-1,-23,0),-.8,3,18,green,2)
+        petal((-1,-14,-1),.9,3.2,16,green,1)
+    k=spec.key
+    if k=='bokjumeoni':
+        ball((0,-7,0),(24,24,13));add(lathe([(0,9),(12,9),(16,21),(10,24),(0,23)],24),tint=(.20,.045,.10))
+        line([(-13,13,11),(0,10,14),(14,13,11)],1.5,gold)
+        for s in (-1,1):
+            line([(0,12,14),(s*9,18,14),(s*16,15,14),(s*8,9,15),(0,12,14)],1.,gold)
+            line([(0,11,14),(s*5,-10,16),(s*9,-23,16)],1.,gold)
+        ball((0,-5,13),(5,6,.7),gold)
+    elif k=='yut_sticks':
+        for j in range(4):
+            x=(j-1.5)*12
+            add(_transformed(lathe([(0,-29),(4,-29),(5,-26),(5,26),(4,29),(0,29)],16),scale=(1,1,.55)),(x,0,0),(.47,.27,.11))
+            for y in (-14,0,14):ball((x,y,3),(1.7,1.7,.45),(.08,.035,.015))
+    elif k=='bokjori':
+        for j in range(-7,8):
+            z=j*2.7;extent=math.sqrt(max(0,22*22-z*z))
+            line([(x,-15+.025*(x*x+z*z),z) for x in np.linspace(-extent,extent,24)],.65,(.52,.36,.14))
+            x=j*2.7;line([(x,-15+.025*(x*x+z*z),z) for z in np.linspace(-extent,extent,24)],.65,(.66,.48,.22))
+        line([(22*math.cos(t),-2.9,22*math.sin(t)) for t in np.linspace(0,math.tau,65)],1.5,(.38,.23,.08))
+        for x in (-3,3):line([(x,-1,-19),(x,20,-27),(x,36,-28)],1.3,(.5,.32,.11))
+        matrix=rotation((1,0,0),.85)
+        parts=[((np.concatenate((v[:,:3]@matrix.T,v[:,3:]@matrix.T),axis=1).astype('f4'),i),c,m,r) for (v,i),c,m,r in parts]
+    elif k in ('gladiolus','delphinium','lupine','snapdragon','hollyhock'):
+        stem((0,36,0))
+        count={'gladiolus':5,'delphinium':9,'lupine':12,'snapdragon':7,'hollyhock':4}[k]
+        for j in range(count):
+            y=-17+j*49/max(count-1,1);size=1-.45*j/count
+            if k=='lupine':
+                for n in range(6):
+                    t=n*math.tau/6;ball((6*size*math.cos(t),y,6*size*math.sin(t)),(4*size,3.5*size,3*size))
+            elif k=='snapdragon':
+                s=(-1)**j;ball((s*6,y,5),(6*size,3*size,4*size));ball((s*6,y-4,6),(4*size,2*size,4*size))
+            else:
+                n=5 if k!='gladiolus' else 6;rad=12*size if k in ('hollyhock','gladiolus') else 7*size
+                bloom(((-1)**j*6,y,5),n,rad*.48,rad,curl=4,eye=1.5)
+    elif k in ('freesia','crocosmia'):
+        stem((18,25,0));line([(0,5,0),(4,23,0),(15,32,0),(29,29,0)],1.)
+        for j in range(5):
+            cx=1+j*6;cy=21+7*math.sin(j*.55)
+            bloom((cx,cy,2),6 if k=='freesia' else 5,2.8,7-j*.6,curl=5,offset=.5,eye=1.)
+    elif k in ('allium','forget_me_not'):
+        stem((0,10,0))
+        if k=='allium':
+            for i in range(48):
+                y=1-2*(i+.5)/48;t=i*2.39996323;r=math.sqrt(1-y*y)
+                pos=(18*r*math.cos(t),10+18*y,18*r*math.sin(t))
+                line([(0,10,0),pos],.3);bloom(pos,5,1.3,3,curl=0,eye=.65)
+        else:
+            for x,y,z in [(-14,10,3),(-5,22,1),(9,17,4),(15,4,0),(0,2,6),(-12,-3,1),(7,31,0)]:
+                line([(0,-4,0),(x,y,z)],.6);bloom((x,y,z),5,2.6,6,curl=.6,eye=1.5)
+    else:
+        stem()
+        c=(0,7,2)
+        if k=='orchid':
+            for t,w,l in [(-1.05,11,23),(1.05,11,23),(0,6,21),(2.4,5,19),(-2.4,5,19)]:petal(c,t,w,l,curl=4)
+            petal((0,4,7),math.pi,7,14,(.47,.08,.31),-3);ball((0,8,7),(2,3,2),gold)
+        elif k=='iris':
+            for j in range(3):
+                t=j*math.tau/3;petal(c,t,6,23,curl=14);petal(c,t+math.pi/3,8,24,curl=-9)
+                petal((0,7,4),t+math.pi/3,1.3,15,gold,-6)
+        elif k=='snowdrop':
+            line([(0,0,0),(2,27,0),(13,31,0),(19,24,0)],1.)
+            ball((19,22,0),(4,4,4),green)
+            for j in range(3):petal((19,22,0),math.pi+(j-1)*.45,4,22,white,5)
+            for j in (-1,1):petal((19,21,2),math.pi+j*.2,2.5,12,(.46,.66,.39),2)
+        elif k=='crocus':
+            for j in range(6):petal((0,-9,0),(j-2.5)*.22,6,35,curl=9)
+            for x in (-3,0,3):line([(0,-2,5),(x,19,7)],.9,(.84,.23,.015))
+        elif k=='cyclamen':
+            ball((0,3,2),(4,5,3),(.45,.035,.17))
+            for j in range(5):petal((0,4,1),(j-2)*.45,4.5,30,curl=-12)
+        elif k=='hellebore':
+            bloom(c,5,10,23,curl=3,eye=4)
+            for j in range(18):
+                t=j*math.tau/18;line([(0,7,3),(7*math.cos(t),7+7*math.sin(t),8)],.3,white);ball((7*math.cos(t),7+7*math.sin(t),8),(.8,.8,.8),gold)
+        elif k=='protea':
+            ball((0,6,0),(15,17,12),(.60,.40,.33))
+            for j in range(15):
+                t=j*math.tau/15;petal((12*math.sin(t),-8,10*math.cos(t)),t*.18,3,29,curl=3)
+            for j in range(30):
+                t=j*2.39996;r=10*math.sqrt(j/30);ball((r*math.cos(t),12+r*math.sin(t),10),(1,3,1),white)
+        elif k=='celosia':
+            for j in range(17):
+                x=(j-8)*2.8;y=15+9*math.sin(j*.83);z=4*math.sin(j*1.7)
+                line([(x*.35,-1,0),(x*.7,10,z),(x,y,z)],2.6,color)
+                ball((x,y,z),(2.8,5,2.8))
+        elif k=='anthurium':
+            for side in (-1,1):petal((0,-10,0),side*.48,10,35,curl=5)
+            line([(0,4,8),(7,29,11)],2.3,gold)
+        elif k=='calla':
+            # 열린 나선 불염포. 위쪽 한 장의 끝이 길게 솟습니다.
+            for j in range(9):
+                t=-1.5+j*.38;petal((7*math.sin(t),-8,7*math.cos(t)),t*.18,4,29+8*math.cos(t),white,7)
+            line([(0,-3,8),(0,24,8)],2.1,gold)
+        elif k=='passionflower':
+            bloom(c,10,4,25,white,1,eye=0)
+            for j in range(60):
+                t=j*math.tau/60;line([(5*math.cos(t),7+5*math.sin(t),6),(19*math.cos(t),7+19*math.sin(t),6)],.42,color if j%2 else dark)
+            for j in range(5):
+                t=j*math.tau/5;line([(0,7,9),(8*math.cos(t),7+8*math.sin(t),13)],.65,green);ball((8*math.cos(t),7+8*math.sin(t),13),(2,1,1),gold)
+        elif k=='cornflower':
+            bloom(c,12,2.7,20,curl=3,eye=4)
+            for j in range(12):
+                t=j*math.tau/12
+                for dt in (-.11,.11):petal((-15*math.sin(t),7+15*math.cos(t),4),t+dt,1.3,8,curl=1)
+        elif k=='pansy':
+            for j in range(5):
+                t=(j+.5)*math.tau/5;petal(c,t,11,24,curl=2)
+                petal((0,7,4),t,5,13,dark,.8)
+            ball((0,7,7),(2,2,1),gold)
+        elif k=='evening_primrose':
+            bloom(c,4,12,25,curl=2,offset=math.pi/4,eye=3)
+            for t in (0,math.pi/2):line([(-4*math.cos(t),7-4*math.sin(t),8),(4*math.cos(t),7+4*math.sin(t),8)],.55,white)
+        elif k=='edelweiss':
+            bloom(c,8,3.8,25,white,1,eye=0)
+            for j in range(6):
+                t=j*math.tau/6;ball((5*math.cos(t),7+5*math.sin(t),4),(3,3,2),(.57,.57,.22))
+        else:raise ValueError('월별 새 소재 형상 없음: '+k)
+    return parts
--- before/src/calendar_motion.py
+++ after/src/calendar_motion.py
@@ -13,7 +13,7 @@
 from frame_pacing import FrameWaiter, MotionClock, validate_motion_speed
 from calendar_gpu_process import ProcessCalendarRenderer, GpuCancelled
 
-FPS = 240
+FPS = 120
 SIZE = 384
 RENDER_SIZE = (3840, 2160)
 _logger = logging.getLogger(__name__)
@@ -22,6 +22,24 @@
 
 class _RenderInitializationCancelled(Exception):
     """실제 작업자 종료 요청이 생성 경계에서 확인됐음을 구분합니다."""
+
+
+def pending_special_image(design,size=SIZE):
+    """Show the actual holiday state, without borrowing another day's artwork."""
+    from typography import app_font
+    from i18n import get_language
+    image=QImage(size,size,QImage.Format.Format_ARGB32_Premultiplied)
+    image.fill(Qt.GlobalColor.transparent)
+    painter=QPainter(image);painter.setRenderHint(QPainter.RenderHint.Antialiasing)
+    painter.setPen(QColor('#91d8b4'));painter.setFont(app_font(max(12,round(size/24))))
+    title=design.theme.removeprefix('특집 · ')
+    rect=QRectF(size*.08,size*.28,size*.84,size*.3)
+    painter.drawText(rect,Qt.AlignmentFlag.AlignCenter|Qt.TextFlag.TextWordWrap,title)
+    painter.setPen(QColor('#b4c9bf'));painter.setFont(app_font(max(10,round(size/30))))
+    label='Holiday artwork in preparation' if get_language()=='en' else '이 기념일의 새 그림을 제작 중입니다'
+    painter.drawText(QRectF(size*.08,size*.60,size*.84,size*.2),Qt.AlignmentFlag.AlignCenter|Qt.TextFlag.TextWordWrap,label)
+    painter.end();image.setText('calendar_fallback_state','special_pending')
+    return image
 
 
 def next_frame_deadline(previous, now):
@@ -77,6 +95,7 @@
         self.started_at=time.perf_counter()
         self.motion_clock=MotionClock(self.started_at)
         self.latest=None; self.latest_date=None; self.error=''; self.render_count=0; self.renderer_name=''
+        self.latest_design_key=None
         self.output_size=SIZE; self.notification_pending=False; self.notification_count=0
         self.first_render_at=None; self.last_render_at=None; self.render_seconds=0.
         self.pacing_backend='준비 중'; self.pacing_warning=''
@@ -194,6 +213,27 @@
                         elif paused:elapsed=self.scene_elapsed
                         else:elapsed=self.scene_elapsed+(sample_at-self.scene_sample_at)*self.motion_clock.speed
                 start=time.perf_counter()
+                from regional_calendar46 import get_mode
+                from design_sync47 import enabled as external_designs_enabled
+                design=design_for_date(value,country,city_ref) if scene is None and (get_mode()!='monthly' or external_designs_enabled()) else None
+                if design is not None and design.artwork_state=='pending':
+                    # Keep the supervisor alive so a date/region change recovers.
+                    with self.condition:
+                        self.latest=None;self.latest_date=None
+                        self.condition.wait(1.0)
+                    continue
+                if design is not None and design.artwork_state=='cloud':
+                    from design_sync47 import remote_frame
+                    image=remote_frame(design,elapsed,country)
+                    with self.condition:
+                        self.render_count+=1;image.setText('calendar_frame_id',str(self.render_count))
+                        self.latest=image;self.latest_date=value;self.latest_country=country;self.latest_utc_offset=utc_offset;self.latest_city_ref=city_ref
+                        self.latest_design_key=design.key;self.rendered_scene_version=scene_version;self.scene_elapsed=elapsed;self.scene_sample_at=sample_at
+                        notify=not self.notification_pending and self.visible
+                        if notify:self.notification_pending=True
+                        next_frame_at=time.perf_counter()+1/min(fps,24)
+                    if notify:self.frame_ready.emit()
+                    continue
                 if renderer is None:
                     with self.condition:
                         if self.stopping:break
@@ -218,6 +258,7 @@
                 with self.condition:
                     self.render_count+=1; image.setText('calendar_frame_id',str(self.render_count))
                     self.latest=image; self.latest_date=value; self.latest_country=country;self.latest_utc_offset=utc_offset;self.latest_city_ref=city_ref
+                    self.latest_design_key=design.key if design is not None else None
                     self.rendered_scene_version=scene_version; self.scene_elapsed=elapsed; self.scene_sample_at=sample_at
                     if self.first_render_at is None:self.first_render_at=finished
                     self.last_render_at=finished; self.render_seconds+=finished-start
@@ -300,8 +341,16 @@
             city_ref=dict(self.worker.city_ref) if self.worker.city_ref else None
             catalog_revision=self.worker.catalog_revision
         actual=(current_date() if utc_offset is None else current_date(utc_offset)) if value is None else value
-        design_for_date(actual,country,city_ref)
+        design=design_for_date(actual,country,city_ref)
         self.worker.configure(value=value,elapsed=elapsed)
+        if design.artwork_state=='pending':return pending_special_image(design)
+        if design.artwork_state in ('cloud','cloud3d'):
+            from design_sync47 import remote_frame
+            with self.worker.condition:
+                if self.worker.latest is not None and self.worker.latest_design_key==design.key:return QImage(self.worker.latest)
+                paused,reduced,_=self.worker._render_options()
+                cloud_elapsed=0. if reduced else self.worker.scene_elapsed if paused else self.worker.motion_clock.sample(time.perf_counter())
+            return remote_frame(design,cloud_elapsed,country)
         with self.worker.condition:
             image=self.worker.latest if self.worker.latest_date==actual and self.worker.latest_country==country and self.worker.latest_utc_offset==utc_offset and self.worker.latest_city_ref==city_ref else None
             failed=bool(self.worker.error)
@@ -421,7 +470,9 @@
 
 def refresh_calendar_city_catalog(revision):
     """검증된 새 자료가 적용되면 같은 도시·날짜도 한 번 다시 렌더합니다."""
-    _get_service().worker.configure(catalog_revision=revision)
+    worker=_get_service().worker
+    with worker.condition:worker.latest=None
+    worker.configure(catalog_revision=revision)
 
 
 def get_calendar_city_ref():
--- before/src/calendar_release46.py
+++ after/src/calendar_release46.py
@@ -0,0 +1,29 @@
+"""전체 그림이 준비된 뒤에도 이전 디자인·날짜의 모션을 배포하지 않습니다."""
+from pathlib import Path
+import json
+from daily_subjects import SubjectNotPrepared,DAY_COUNT
+
+def verify_motions(folder, *, require_complete=True):
+    from PIL import Image
+    folder=Path(folder);data=json.loads((folder/'runtime-index.json').read_bytes())
+    rows=data['dates'];target=data.get('visual_redesign_target')
+    if not target or (require_complete and len(rows)!=DAY_COUNT):raise SubjectNotPrepared('배포 보류: 전체 날짜의 새 디자인 기준이 없습니다.')
+    if not require_complete:
+        rows={day:row for day,row in rows.items() if row.get('status')=='prepared'}
+        if not rows:raise SubjectNotPrepared('배포 보류: 사용할 수 있는 날짜 모션이 없습니다.')
+    failures=[]
+    for day,row in rows.items():
+        s=row.get('subject',{});path=folder/'motions'/(s.get('render_key','')+'.gif')
+        if not path.resolve().is_relative_to((folder/'motions').resolve()):
+            raise SubjectNotPrepared('배포 보류: 모션 파일 경로 범위 오류')
+        if (row.get('status')!='prepared' or s.get('visual_revision')!=target
+            or s.get('motion_date')!=day or s.get('motion_topic_id')!=row.get('topic_id')
+            or not s.get('geometry_sha256') or s.get('motion_geometry_sha256')!=s['geometry_sha256']
+            or not path.is_file()):
+            failures.append(day);continue
+        try:
+            with Image.open(path) as motion:
+                if motion.n_frames<24:failures.append(day)
+        except (OSError,ValueError):failures.append(day)
+    if failures:raise SubjectNotPrepared(f'배포 보류: 새 디자인과 날짜가 일치하는 24프레임 모션 {len(failures):,}일 미완료. 첫 날짜: {failures[0]}')
+    return {'verified_motion_days':len(rows),'visual_revision':target,'minimum_frames':24}
--- before/src/calendar_renderer.py
+++ after/src/calendar_renderer.py
@@ -138,14 +138,23 @@
 def _transformed(mesh, pos=(0,0,0), scale=(1,1,1), angle=0):
     vertices,indices=mesh; vertices=vertices.copy()
     matrix=rotation((0,0,1),angle)
-    vertices[:,:3]=(vertices[:,:3]*np.asarray(scale,dtype=float))@matrix.T+np.asarray(pos,dtype=float)
-    normals=(vertices[:,3:]/np.asarray(scale,dtype=float))@matrix.T
-    normals/=np.linalg.norm(normals,axis=1)[:,None]; vertices[:,3:]=normals
+    scale=np.asarray(scale,dtype=float)
+    if not np.isfinite(scale).all() or np.any(scale==0):raise ValueError('모형 크기 비율은 유한한 0 아닌 값이어야 합니다.')
+    vertices[:,:3]=(vertices[:,:3]*scale)@matrix.T+np.asarray(pos,dtype=float)
+    normals=(vertices[:,3:]/scale)@matrix.T
+    lengths=np.linalg.norm(normals,axis=1)
+    # 닫힌 곡면의 극점처럼 방향이 퇴화하는 곳에서 0으로 나누지 않습니다.
+    zero=lengths<1e-12
+    normals[zero]=(0,1,0);lengths[zero]=1
+    normals/=lengths[:,None]; vertices[:,3:]=normals
     return vertices,indices
 
 
 def _object_geometry(spec, color, material_specs=None):
     """대상 이름에 연결된 주요 구조를 실제 삼각형 부품으로 구성합니다."""
+    if spec.recipe.startswith('asset46_'):
+        from external_subjects46 import load_geometry
+        return load_geometry(spec.key)
     if spec.recipe.startswith('city_'):
         from city_festival_geometry import city_festival_geometry
         return city_festival_geometry(spec,color)
@@ -478,6 +487,11 @@
     local_materials=[] if material_specs is not None else None
     parts=(_object_geometry(subject,accent,local_materials) if local_materials is not None and subject.category in ('꽃','잎','열매')
            else _object_geometry(subject,accent))
+    from art_direction46 import geometry as directed_geometry
+    parts=directed_geometry(subject,accent,parts)
+    # 새 조형 부품에는 기존 과일/잎의 전역 텍스처 매핑을 억지로 재사용하지 않습니다.
+    from art_direction46 import owner as visual_owner
+    if local_materials is not None and (visual_owner(subject.key) is not None or len(parts)!=len(local_materials)):local_materials=None
     points=np.concatenate([mesh[0][:,:3] for mesh,*_ in parts])
     low,high=points.min(axis=0),points.max(axis=0)
     center=(low+high)/2
@@ -805,11 +819,16 @@
 
     def _draw(self,value,elapsed,country='KR',city_ref=None):
         self._assert_thread(); transforms=matrices(elapsed); self.set_date(value,country,city_ref)
-        self.program['view_projection'].write(self.pixel_projection)
         from calendar_specials import subject_for_id
         subject=subject_for_id(self.design.object_id)
+        self._draw_prepared(transforms,subject)
+
+    def _draw_prepared(self,transforms,subject):
+        """Draw already validated geometry; remote data can reuse the same shader path."""
+        self.program['view_projection'].write(self.pixel_projection)
         self.program['organic_kind'].value=2 if subject.key=='coconut' else (1 if subject.category in ('꽃','열매','잎','특집') else 3)
-        self.program['skin_kind'].value={'watermelon':1,'melon':2,'kiwi':3,'pineapple':4}.get(subject.key,0)
+        from art_direction46 import owner as visual_owner
+        self.program['skin_kind'].value=0 if visual_owner(subject.key) is not None else {'watermelon':1,'melon':2,'kiwi':3,'pineapple':4}.get(subject.key,0)
         plant=subject.category in ('꽃','잎')
         self.detail_textures[1 if plant else 0].use(location=2)
         self.program['detail_texture'].value=2
--- before/src/calendar_special_geometry.py
+++ after/src/calendar_special_geometry.py
@@ -4,6 +4,15 @@
 
 
 def special_geometry(spec, color):
+    if spec.recipe.startswith(('decade_objects_','decade_nature_','decade_botanical_')):
+        from decade_registry46 import geometry
+        return geometry(spec,color)
+    if spec.recipe.startswith('month46_'):
+        from calendar_month46 import geometry
+        return geometry(spec,color)
+    if spec.recipe.startswith('daily45_'):
+        from calendar_subjects45 import new_geometry
+        return new_geometry(spec,color)
     from calendar_renderer import sphere_mesh, box, lathe, tube, _transformed, rotation
     from fruit_surface import surface_tube
     parts = []
--- before/src/calendar_specials.py
+++ after/src/calendar_specials.py
@@ -1,71 +1,87 @@
-"""양력 날짜가 명확한 특집만 별도로 정의합니다. 음력 날짜를 추정하지 않습니다."""
-from types import MappingProxyType
-from dataclasses import replace
-from calendar_catalog import ObjectSpec, OBJECTS
-from holiday_calendar import event_for_date, normalize_country
-
-
-SPECIAL_DATES = MappingProxyType({
-    (1, 1): ('special_new_year', '새해 특집 · 새로운 시작', 'new_year', '#E6BB63'),
-    (2, 14): ('special_valentine', '밸런타인데이 특집 · 마음을 담은 선물', 'heart', '#D66483'),
-    (5, 5): ('special_children', '어린이날 특집 · 바람개비', 'pinwheel', '#72B5DA'),
-    (10, 9): ('special_hangul', '한글날 특집 · 한글', 'hangul', '#DFD4B3'),
-    (10, 31): ('special_halloween', '할로윈 특집 · 호박 등', 'pumpkin', '#EBA04B'),
-    (12, 24): ('special_christmas_eve', '크리스마스이브 특집 · 선물', 'gift', '#CA5261'),
-    (12, 25): ('special_christmas', '크리스마스 특집 · 크리스마스트리', 'tree', '#468366'),
-    (12, 31): ('special_year_end', '연말 특집 · 자정을 기다리는 시계', 'clock', '#D8B65B'),
-})
-SPECIAL_OBJECTS = MappingProxyType({
-    key: ObjectSpec(key, title, '특집', recipe, color, 1, 1, 24, 30, title)
-    for key, title, recipe, color in SPECIAL_DATES.values()
-})
-
-PUBLIC_HOLIDAY = ObjectSpec('special_public_holiday', '공휴일 특집', '특집', 'celebration', '#CFA95B', 1, 1, 24, 30, '입체 축하 장식')
-KIND_KEYS = MappingProxyType({
-    'new_year': 'special_new_year', 'valentine': 'special_valentine',
-    'children': 'special_children', 'hangul': 'special_hangul',
-    'halloween': 'special_halloween', 'christmas_eve': 'special_christmas_eve',
-    'christmas': 'special_christmas', 'year_end': 'special_year_end',
-    'public_holiday': PUBLIC_HOLIDAY.key,
-})
-
-
-CITY_FESTIVAL_OBJECTS = MappingProxyType({
-    'city_festival_'+kind: ObjectSpec('city_festival_'+kind,title,'특집','city_'+kind,color,1,1,24,30,title)
-    for kind,title,color in (
-        ('music','도시 음악 행사','#718FC5'),('film','도시 영화 행사','#B9AB88'),
-        ('snow','도시 눈 행사','#A4C9DD'),('lights','도시 빛 행사','#E1A64E'),
-        ('carnival','도시 카니발','#B57A9C'),('flowers','도시 꽃 행사','#D795A6'),
-        ('culture','도시 문화 행사','#B79265'),('balloon','도시 열기구 행사','#CF8D62'))
-})
-
-
-def special_for_date(value, country='KR', city_ref=None):
-    """고정 특집·발표 도시 일정·국가 공휴일 순서로만 특집을 고릅니다."""
-    country=normalize_country(country)
-    event=event_for_date(value,country)
-    if event is not None and event['kind'] != 'public_holiday':
-        key=KIND_KEYS.get(event['kind'],PUBLIC_HOLIDAY.key)
-        return replace(subject_for_id(key),name=event['title'],feature=event['kind'])
-    row=SPECIAL_DATES.get((value.month,value.day))
-    if country!='KR' and (value.month,value.day) in ((5,5),(10,9)):row=None
-    if row:return SPECIAL_OBJECTS[row[0]]
-    if city_ref is not None:
-        from city_festivals import city_events_for_date
-        rows=city_events_for_date(value,city_ref,country)
-        rows=[row for row in rows if row.get('status')=='announced' and row.get('date_precision')=='day'
-              and row.get('date_evidence') in ('official_api_consistent','official_page_crosschecked')
-              and (not row.get('time_conflict') or row.get('date_evidence')=='official_page_crosschecked')]
-        if rows:
-            selected=sorted(rows,key=lambda row:row['id'])[0]
-            key='city_festival_'+selected.get('kind','culture')
-            template=CITY_FESTIVAL_OBJECTS.get(key,CITY_FESTIVAL_OBJECTS['city_festival_culture'])
-            return replace(template,name=selected['title'],feature=selected.get('kind','culture'))
-    if event is not None:return replace(PUBLIC_HOLIDAY,name=event['title'],feature=event['kind'])
-    return None
-
-
-def subject_for_id(key):
-    if key==PUBLIC_HOLIDAY.key:return PUBLIC_HOLIDAY
-    if key in CITY_FESTIVAL_OBJECTS:return CITY_FESTIVAL_OBJECTS[key]
-    return SPECIAL_OBJECTS[key] if key in SPECIAL_OBJECTS else OBJECTS[key]
+"""양력 날짜가 명확한 특집만 별도로 정의합니다. 음력 날짜를 추정하지 않습니다."""
+from types import MappingProxyType
+from dataclasses import replace
+from calendar_catalog import ObjectSpec, OBJECTS
+from holiday_calendar import event_for_date, normalize_country
+from calendar_subjects45 import NEW_SUBJECTS
+from calendar_month46 import MONTH_SUBJECTS
+
+
+SPECIAL_DATES = MappingProxyType({
+    (1, 1): ('special_new_year', '새해 특집 · 새로운 시작', 'new_year', '#E6BB63'),
+    (2, 14): ('special_valentine', '밸런타인데이 특집 · 마음을 담은 선물', 'heart', '#D66483'),
+    (5, 5): ('special_children', '어린이날 특집 · 바람개비', 'pinwheel', '#72B5DA'),
+    (10, 9): ('special_hangul', '한글날 특집 · 한글', 'hangul', '#DFD4B3'),
+    (10, 31): ('special_halloween', '할로윈 특집 · 호박 등', 'pumpkin', '#EBA04B'),
+    (12, 24): ('special_christmas_eve', '크리스마스이브 특집 · 선물', 'gift', '#CA5261'),
+    (12, 25): ('special_christmas', '크리스마스 특집 · 크리스마스트리', 'tree', '#468366'),
+    (12, 31): ('special_year_end', '연말 특집 · 자정을 기다리는 시계', 'clock', '#D8B65B'),
+})
+SPECIAL_OBJECTS = MappingProxyType({
+    key: ObjectSpec(key, title, '특집', recipe, color, 1, 1, 24, 30, title)
+    for key, title, recipe, color in SPECIAL_DATES.values()
+})
+
+PUBLIC_HOLIDAY = ObjectSpec('special_public_holiday', '공휴일 특집', '특집', 'celebration', '#CFA95B', 1, 1, 24, 30, '입체 축하 장식')
+KIND_KEYS = MappingProxyType({
+    'new_year': 'special_new_year', 'valentine': 'special_valentine',
+    'children': 'special_children', 'hangul': 'special_hangul',
+    'halloween': 'special_halloween', 'christmas_eve': 'special_christmas_eve',
+    'christmas': 'special_christmas', 'year_end': 'special_year_end',
+    'public_holiday': PUBLIC_HOLIDAY.key,
+})
+
+
+CITY_FESTIVAL_OBJECTS = MappingProxyType({
+    'city_festival_'+kind: ObjectSpec('city_festival_'+kind,title,'특집','city_'+kind,color,1,1,24,30,title)
+    for kind,title,color in (
+        ('music','도시 음악 행사','#718FC5'),('film','도시 영화 행사','#B9AB88'),
+        ('snow','도시 눈 행사','#A4C9DD'),('lights','도시 빛 행사','#E1A64E'),
+        ('carnival','도시 카니발','#B57A9C'),('flowers','도시 꽃 행사','#D795A6'),
+        ('culture','도시 문화 행사','#B79265'),('balloon','도시 열기구 행사','#CF8D62'))
+})
+
+
+def special_for_date(value, country='KR', city_ref=None):
+    """고정 특집·발표 도시 일정·국가 공휴일 순서로만 특집을 고릅니다."""
+    country=normalize_country(country)
+    event=event_for_date(value,country)
+    if event is not None and event['kind'] != 'public_holiday':
+        key=KIND_KEYS.get(event['kind'],PUBLIC_HOLIDAY.key)
+        return replace(subject_for_id(key),name=event['title'],feature=event['kind'])
+    row=SPECIAL_DATES.get((value.month,value.day))
+    if country!='KR' and (value.month,value.day) in ((5,5),(10,9)):row=None
+    if row:return SPECIAL_OBJECTS[row[0]]
+    if city_ref is not None:
+        from city_festivals import city_events_for_date
+        rows=city_events_for_date(value,city_ref,country)
+        rows=[row for row in rows if row.get('status')=='announced' and row.get('date_precision')=='day'
+              and row.get('date_evidence') in ('official_api_consistent','official_page_crosschecked')
+              and (not row.get('time_conflict') or row.get('date_evidence')=='official_page_crosschecked')]
+        if rows:
+            selected=sorted(rows,key=lambda row:row['id'])[0]
+            key='city_festival_'+selected.get('kind','culture')
+            template=CITY_FESTIVAL_OBJECTS.get(key,CITY_FESTIVAL_OBJECTS['city_festival_culture'])
+            return replace(template,name=selected['title'],feature=selected.get('kind','culture'))
+    if event is not None:return replace(PUBLIC_HOLIDAY,name=event['title'],feature=event['kind'])
+    return None
+
+
+def _source_subject_for_id(key):
+    if key in MONTH_SUBJECTS:return MONTH_SUBJECTS[key]
+    from decade_registry46 import subject_for_id as decade_subject
+    try:return decade_subject(key)
+    except KeyError:pass
+    if isinstance(key,str) and key.startswith('external46_'):
+        from external_subjects46 import subject_for_id as external_subject
+        return external_subject(key)
+    if key in NEW_SUBJECTS:return NEW_SUBJECTS[key]
+    if key==PUBLIC_HOLIDAY.key:return PUBLIC_HOLIDAY
+    if key in CITY_FESTIVAL_OBJECTS:return CITY_FESTIVAL_OBJECTS[key]
+    return SPECIAL_OBJECTS[key] if key in SPECIAL_OBJECTS else OBJECTS[key]
+
+def subject_for_id(key):
+    from art_direction46 import apply_spec
+    from subject_names46 import display_name
+    spec=apply_spec(_source_subject_for_id(key))
+    return replace(spec,name=display_name(key,spec.name))
--- before/src/calendar_subjects45.py
+++ after/src/calendar_subjects45.py
@@ -0,0 +1,140 @@
+"""45차 신규 소재. 이름만 바꾼 변형을 별도 소재로 등록하지 않습니다."""
+from types import MappingProxyType
+from calendar_catalog import ObjectSpec
+
+NEW_SUBJECTS=MappingProxyType({
+    key:ObjectSpec(key,name,'특집','daily45_'+recipe,color,1,1,24,30,feature)
+    for key,name,recipe,color,feature in (
+        ('rice_cake_soup','떡국','soup','#F1DFC0','국그릇 속 납작한 떡과 고명'),
+        ('songpyeon','송편','songpyeon','#D5D9AC','반달 모양의 쌀떡'),
+        ('diya','디야 등잔','diya','#EAAF52','흙으로 빚은 기름 등잔과 불꽃'),
+        ('fanoos','파누스 등','fanoos','#6AC4C0','금속 틀과 색유리로 만든 등'),
+        ('mooncake','월병','mooncake','#D3A264','꽃 테두리와 음각 무늬의 구운 과자'),
+        ('gingerbread_house','진저브레드 하우스','gingerbread','#CA9669','설탕 지붕과 과자 벽의 집'),
+        ('snow_globe','스노 글로브','snowglobe','#B5DCE6','눈사람을 담은 유리 구와 받침'),
+        ('nutcracker','호두까기 인형','nutcracker','#BA4649','군모와 수염이 있는 나무 인형'),
+    )
+})
+
+def new_geometry(spec,color):
+    import math
+    import numpy as np
+    from calendar_renderer import sphere_mesh,box,lathe,_transformed,rotation
+    from fruit_surface import surface_tube
+    parts=[]
+    cream=(.83,.77,.62);gold=(.63,.36,.08);dark=(.025,.027,.023)
+    brown=(.25,.105,.038);red=(.50,.035,.035);green=(.055,.19,.06)
+    def add(mesh,pos=(0,0,0),tint=color,metal=0.,rough=.55):
+        parts.append((_transformed(mesh,pos),tint,metal,rough))
+    def ball(pos,scale,tint=color,metal=0.,rough=.55):
+        add(_transformed(sphere_mesh(1,32,20),scale=scale),pos,tint,metal,rough)
+    def block(size,pos,tint=color,angle=0.):
+        add(_transformed(box(size,min(size)/8,4),angle=angle),pos,tint)
+    def stroke(points,radius,tint=color,metal=0.):
+        add(surface_tube(points,radius,False,10),tint=tint,metal=metal)
+    def ring(radius,y,tint,r=1.,z=0):
+        stroke([(radius*math.cos(t),y,radius*math.sin(t)+z) for t in np.linspace(0,math.tau,65)],r,tint)
+    recipe=spec.recipe.removeprefix('daily45_')
+    if recipe=='soup':
+        add(lathe([(0,-18),(12,-18),(22,-8),(29,7),(28,10),(26,10),(24,5),(0,5)],64),tint=(.13,.25,.24),rough=.28)
+        add(lathe([(0,5),(25,5),(25,5.6),(0,5.6)],64),tint=(.67,.56,.33))
+        ring(28,9,(.64,.72,.67),.8)
+        for x,z,angle in [(-12,-8,.2),(4,-11,-.5),(14,2,.8),(-9,8,-.3),(3,7,.4)]:
+            mesh=_transformed(sphere_mesh(1,28,16),scale=(7,1.6,4),angle=angle)
+            add(mesh,(x,6.5,z),cream)
+        for x,z in [(-5,-1),(6,-2),(0,12)]:
+            block((7,1,2),(x,8,z),(.75,.56,.07),.4)
+        for x,z in [(7,6),(-13,1),(2,-8)]:block((4,1,1),(x,8,z),green,.6)
+    elif recipe=='songpyeon':
+        # 반달 평면을 두께가 있는 닫힌 표면으로 구성합니다.
+        vertices=[];indices=[];steps=48
+        for i in range(steps+1):
+            t=math.pi*i/steps
+            for j in range(25):
+                p=math.tau*j/24
+                vertices.append((25*math.cos(t),8*math.sin(p)*math.sin(t),16*math.sin(t)+6*math.cos(p)*math.sin(t),0,math.sin(p),math.cos(p)))
+        for i in range(steps):
+            for j in range(24):
+                a=i*25+j;b=a+25;indices.extend((a,b,a+1,a+1,b,b+1))
+        add((np.asarray(vertices,dtype='f4'),np.asarray(indices,dtype='u4')),tint=(.62,.71,.43),rough=.7)
+        stroke([(24*math.cos(t),.5,1) for t in np.linspace(0,math.pi,40)],.65,(.73,.79,.55))
+    elif recipe=='diya':
+        add(_transformed(lathe([(0,-9),(10,-9),(22,0),(24,5),(22,7),(19,3),(0,1)],64),scale=(1,1,.72)),tint=(.34,.10,.035),rough=.82)
+        add(_transformed(lathe([(0,2),(19,2),(0,2.3)],48),scale=(1,1,.72)),tint=(.45,.22,.015),rough=.22)
+        stroke([(12,3,7),(19,6,10),(22,9,11)],1.4,cream)
+        ball((22,16,11),(3.5,9,3.5),(.95,.34,.015))
+        ball((22,14,12),(1.7,5,1.7),(1.,.77,.18))
+    elif recipe=='fanoos':
+        add(lathe([(0,-30),(18,-30),(18,-26),(12,-23),(12,13),(20,17),(13,24),(6,28),(0,32)],6),tint=(.055,.25,.24),metal=.35,rough=.25)
+        for j in range(6):
+            t=math.tau*j/6
+            x,z=13*math.cos(t),13*math.sin(t)
+            stroke([(x,-24,z),(x,15,z)],1.15,gold,.7)
+        for y,radius in [(-27,18),(-23,13),(16,20),(24,13)]:
+            points=[(radius*math.cos(t),y,radius*math.sin(t)) for t in np.linspace(0,math.tau,7)]
+            stroke(points,1.5,gold,.7)
+        stroke([(4*math.cos(t),34+4*math.sin(t),0) for t in np.linspace(0,math.tau,33)],.8,gold,.7)
+    elif recipe=='mooncake':
+        add(lathe([(0,-8),(22,-8),(25,-5),(25,4),(23,8),(0,8)],12),tint=(.47,.23,.065),rough=.8)
+        ring(20,8.5,(.67,.37,.12),1.3)
+        for j in range(12):
+            t=math.tau*j/12
+            ball((24*math.cos(t),0,24*math.sin(t)),(3,6,3),(.56,.27,.07))
+        for j in range(8):
+            t=math.tau*j/8
+            stroke([(5*math.cos(t),9,5*math.sin(t)),(15*math.cos(t+.25),9,15*math.sin(t+.25))],1.,(.72,.44,.18))
+        ring(5,9,(.72,.44,.18),1.)
+    elif recipe=='gingerbread':
+        block((40,29,32),(0,-10,0),brown)
+        for z,normal in [(16.,1.),(-16.,-1.)]:
+            verts=np.asarray([(-20,4,z,0,0,normal),(20,4,z,0,0,normal),(0,22,z,0,0,normal)],dtype='f4')
+            add((verts,np.asarray([0,1,2] if normal>0 else [2,1,0],dtype='u4')),tint=brown)
+        block((29,4,39),(-10,12,0),(.43,.20,.07),.62)
+        block((29,4,39),(10,12,0),(.43,.20,.07),-.62)
+        stroke([(-24,4,21),(0,23,21),(24,4,21)],2.3,cream)
+        stroke([(-24,4,-21),(0,23,-21),(24,4,-21)],2.3,cream)
+        for side in [-1,1]:
+            block((8,9,1),(side*12,-8,16.5),(.71,.49,.10))
+            stroke([(side*12,-13,18),(side*12,-3,18)],.6,cream)
+        block((9,17,2),(0,-16,17),(.25,.07,.028))
+        for y in [-22,-16,-10]:ball((3,y,18.5),(1.3,1.3,.6),red)
+        block((7,14,7),(10,22,-7),brown)
+    elif recipe=='snowglobe':
+        add(lathe([(0,-27),(23,-27),(25,-22),(24,-17),(20,-14),(0,-14)],48),tint=(.24,.095,.025),rough=.4)
+        ball((0,-9,0),(14,11,14),cream)
+        ball((0,7,0),(9,9,9),cream)
+        block((16,3,15),(0,14,0),dark);block((11,10,10),(0,20,0),dark)
+        for x in [-3,3]:ball((x,9,8),(1,1,.7),dark)
+        ball((0,5,9),(1.5,1.5,4),(.8,.3,.025))
+        # 유리 구를 불투명 덩어리로 채우지 않고 윤곽과 반사선으로 표현합니다.
+        for angle in [-.85,.65]:
+            points=[(25*math.sin(t)*math.cos(angle),6+27*math.cos(t),25*math.sin(t)*math.sin(angle)) for t in np.linspace(.15,2.25,60)]
+            stroke(points,.65,(.55,.77,.82))
+        for x,y,z in [(-16,8,4),(13,16,5),(-10,25,-4),(16,-4,4)]:ball((x,y,z),(1,1,1),cream)
+    elif recipe=='nutcracker':
+        for side in [-1,1]:
+            block((8,24,8),(side*6,-22,0),dark)
+            block((10,6,15),(side*6,-35,3),dark)
+            block((6,25,7),(side*17,-2,0),red)
+            ball((side*17,-15,0),(3,4,3),cream)
+        block((25,28,13),(0,-1,0),red)
+        block((26,4,14),(0,-11,0),dark)
+        ball((0,23,0),(11,12,9),(.71,.46,.27))
+        block((24,19,19),(0,41,0),dark)
+        block((27,3,20),(0,32,0),gold)
+        for x in [-4,4]:ball((x,25,8),(1,1.5,.7),dark)
+        for side in [-1,1]:block((9,3,2),(side*5,18,9),cream,side*.2)
+        block((8,8,3),(0,12,8),cream)
+        for y in [-4,3,10]:ball((0,y,7.5),(1.4,1.4,.8),gold,.5)
+    else:raise ValueError('45차 소재 미지원: '+recipe)
+    if recipe in ('soup','songpyeon','diya','mooncake'):
+        # 위에서 보여야 알아볼 수 있는 음식의 윗면을 회전 중에도 읽기 쉽게 기울입니다.
+        matrix=rotation((1,0,0),.65)
+        tilted=[]
+        for (vertices,indices),tint,metal,rough in parts:
+            vertices=vertices.copy()
+            vertices[:,:3]=vertices[:,:3]@matrix.T
+            vertices[:,3:]=vertices[:,3:]@matrix.T
+            tilted.append(((vertices,indices),tint,metal,rough))
+        parts=tilted
+    return parts
--- before/src/cereal_meals_followup46.py
+++ after/src/cereal_meals_followup46.py
@@ -0,0 +1,58 @@
+"""Three distinct cereal dishes used to replace off-topic December assignments."""
+import math,random
+from decade_objects_b02_46 import _Builder
+from decade_objects_b08_46 import _pose,_linear,_face
+COLORS={'congee':'#DFDBC8','polenta':'#D5AD43','biryani':'#CD9A48','udon':'#4D798D','jumeok_bap_cylinder':'#4A5E43'}
+FEATURES={'congee':'얕은 도자기 그릇의 부드럽게 풀어진 쌀죽과 남은 짧은 쌀알','polenta':'옥수수 알갱이 결이 보이는 두꺼운 폴렌타 조각의 절단면','biryani':'양손 냄비 안에 봉긋하게 쌓인 길쭉한 향신료 쌀알','udon':'깊은 그릇의 국물 안에 부드럽게 휜 굵고 둥근 밀가루 면과 파 고명','jumeok_bap_cylinder':'김으로 감싼 작고 가는 흰밥 말이와 매운 무·오징어 곁들임을 담은 충무김밥'}
+SOURCE_INFO={k:{'kind':'authored_food_interpretation','topic_fit':'쌀 또는 옥수수가 주재료인 곡물 식사. 콩 퓌레·콩 완자는 포함하지 않음.'} for k in COLORS}
+def geometry(spec,color,base_parts=None):
+    b=_Builder(_linear(COLORS[spec.key]));b.colors.update(a=_linear(COLORS[spec.key]),w=_linear('EFE9D5'),s=_linear('ADAFA0'),d=_linear('8A6B43'),g=_linear('608358'),r=_linear('C98238'),m=_linear('A87951'),t=_linear('E1C881'))
+    rng=random.Random({'congee':31,'polenta':47,'biryani':83,'udon':91,'jumeok_bap_cylinder':109}[spec.key])
+    if spec.key=='congee':
+        b.L((0,0,0),[(0,-19),(19,-19),(33,-8),(37,5),(35,7),(32,0),(26,-9),(0,-12)],'s')
+        b.E((0,-1,0),(32,4,32),'w');b.O((0,6,0),35,1,'s','xz')
+        for _ in range(65):
+            theta=rng.random()*math.tau;r=math.sqrt(rng.random())*29;start=len(b.parts)
+            b.E((r*math.cos(theta),2+rng.random(),r*math.sin(theta)),(1.9,.45,.6),'a');_pose(b,start,0,0,rng.uniform(-.5,.5))
+        for x,z in [(-9,3),(1,-7),(12,5),(0,11)]:b.O((x,4,z),1.8,.55,'g','xz')
+    elif spec.key=='polenta':
+        outline=[(-32,-19),(24,-23),(34,17),(-19,28)]
+        _face(b,[(x,8,z) for x,z in outline],'a');_face(b,[(x,-10,z) for x,z in reversed(outline)],'d')
+        for j,(x,z) in enumerate(outline):
+            u,v=outline[(j+1)%len(outline)];_face(b,[(x,-10,z),(x,8,z),(u,8,v),(u,-10,v)],'t')
+        for _ in range(85):
+            x=rng.uniform(-24,24);z=rng.uniform(-17,17);b.E((x,8.4,z),(.65,.38,.65),'t' if rng.random()<.7 else 'w')
+        for _ in range(26):b.E((rng.uniform(-29,21),rng.uniform(-7,5),-21.4),(.5,.5,.3),'a')
+    elif spec.key=='biryani':
+        b.L((0,0,0),[(0,-19),(23,-19),(36,-9),(38,0),(36,2),(33,-5),(0,-11)],'m')
+        b.O((0,1,0),36,1.1,'m','xz');b.E((0,1,0),(32,14,29),'t')
+        for side in (-1,1):b.add(b.tube([(side*34,-3,-9),(side*44,0,-8),(side*45,1,8),(side*34,-3,9)],1.5,False,10),c='m')
+        for _ in range(230):
+            theta=rng.random()*math.tau;rho=math.sqrt(rng.random())*.96;x=31*rho*math.cos(theta);z=28*rho*math.sin(theta);y=1+14*math.sqrt(1-rho*rho)
+            start=len(b.parts);b.E((0,0,0),(2.6,.6,.65),rng.choice(['w','a','t','r']));_pose(b,start,0,rng.uniform(-.18,.18),theta+rng.uniform(-.8,.8))
+            for mesh,*_ in b.parts[start:]:mesh[0][:,:3]+=(x,y,z)
+        for x,z in [(-8,-7),(10,2),(0,13)]:b.add(b.tube([(x,15,z),(x+4,16,z+1),(x+7,15,z+3)],.35,False,6),c='r')
+    elif spec.key=='udon':
+        b.L((0,0,0),[(0,-22),(18,-22),(32,-11),(38,9),(36,11),(32,1),(26,-10),(0,-15)],'a')
+        b.E((0,1,0),(33,1.5,31),'d');b.O((0,10,0),36,1,'s','xz')
+        for j in range(10):
+            angle=j*.68;radius=8+j*1.7;points=[]
+            for i in range(39):
+                u=-2.2+i*4.8/38;x=radius*math.cos(u);z=(6+j*1.4)*math.sin(u)
+                points.append((x*math.cos(angle)-z*math.sin(angle),4+1.1*math.sin(u*2+j),x*math.sin(angle)+z*math.cos(angle)))
+            b.add(b.tube(points,1.45,False,9),c='w')
+        for x,z in [(-9,12),(-1,16),(8,14),(14,8)]:b.O((x,7,z),2.1,.7,'g','xz')
+    else:
+        b.E((0,-13,0),(43,2,32),'s')
+        for x,z in [(-22,-12),(-6,-12),(-22,12),(-6,12)]:
+            start=len(b.parts);b.C((0,0,0),6.7,20,'a');_pose(b,start,0,math.pi/2,0)
+            for mesh,*_ in b.parts[start:]:mesh[0][:,:3]+=(x,-4,z)
+            for end in (-1,1):
+                b.E((x,-4,z+end*10.2),(5.8,5.8,.6),'w')
+                for j in range(7):
+                    u=j*math.tau/7;b.E((x+3.8*math.cos(u),-4+3.8*math.sin(u),z+end*10.8),(.5,.8,.25),'t')
+        for x,z in [(18,-15),(29,-10),(20,-4),(27,14)]:b.E((x,-7,z),(5,3,4),'r')
+        for j in range(4):
+            x=15+j*3;b.add(b.tube([(x,-7,6),(x+2,-5,13),(x-1,-6,20)],1.5,False,8),c='r')
+    _pose(b,0,.03,.43,-.23 if spec.key!='polenta' else .28)
+    return [(mesh,c,.32 if tuple(c)==b.colors['m'] else .02,.46 if tuple(c)==b.colors['m'] else .73) for mesh,c,_,__ in b.parts]
--- before/src/city_ui33.py
+++ after/src/city_ui33.py
@@ -4,8 +4,10 @@
 from datetime import date
 from urllib.parse import urlsplit
 from PySide6.QtWidgets import QDialog,QVBoxLayout,QHBoxLayout,QLabel,QComboBox,QListWidget,QListWidgetItem,QTextBrowser,QPushButton
+from emoji_widgets47 import EmojiLabel as QLabel
+from ui_layout import OrbitComboBox as QComboBox
 from PySide6.QtCore import Qt,Slot
-from i18n import translate as t,get_language,remember_translations,retranslate_widgets
+from i18n import translate as t,get_language,remember_translations,retranslate_widgets,provider_language
 
 
 def city_summary(city_ref,country,year):
@@ -25,6 +27,8 @@
         self.city_ref=dict(city_ref) if city_ref else None
         self.country=country;self.local_date=local_date;self.updater=updater
         layout=QVBoxLayout(self)
+        from window_chrome48 import install_dialog_chrome
+        install_dialog_chrome(self,layout)
         top=QHBoxLayout();top.addWidget(QLabel(t('일정 기준 연도')))
         self.year=QComboBox()
         for year in range(2026,2100):self.year.addItem(str(year),year)
@@ -47,6 +51,7 @@
 
     def retranslate(self):
         retranslate_widgets(self)
+        self.chrome.retranslate()
         self.setWindowTitle(t('도시 축제·행사'))
         self.refresh()
 
@@ -73,14 +78,14 @@
         from city_festivals import city_coverage,series_for_city,announced_events_for_year
         try:
             coverage=city_coverage(self.city_ref,self.country,year)
-            series=series_for_city(self.city_ref,self.country,get_language())
+            series=series_for_city(self.city_ref,self.country,provider_language())
             announced=announced_events_for_year(self.city_ref,self.country,year)
         except (ValueError,OSError) as error:
             self.summary.setText(t('도시 행사: 자료 미확인'));self.summary.setToolTip(str(error));return
         self.summary.setText(city_summary(self.city_ref,self.country,year)+' · '+t('발표된 날짜 {days}일').format(days=coverage['announced_dates_count']))
         self.summary.setToolTip(t('원본 수록 범위: ')+json.dumps(coverage,ensure_ascii=False,sort_keys=True))
         for row in announced:
-            title=row.get('title_en') if get_language()=='en' else row['title']
+            title=row.get('title_en') if provider_language()=='en' else row['title']
             item=QListWidgetItem(t('발표된 일정: ')+str(title or row['title']))
             item.setData(Qt.ItemDataRole.UserRole,row);self.rows.addItem(item)
         for row in series:
--- before/src/climber_attachment_scene46.py
+++ after/src/climber_attachment_scene46.py
@@ -0,0 +1,141 @@
+"""Individual climbing mechanisms in spatially curved plants. Existing 31 taxa only."""
+import math
+import numpy as np
+import decade_botanical_b08_46 as B
+from botanical_visual46 import _copy_pose
+from fern_reproductive_scene46 import organic_depth
+
+KEYS=tuple(B.GROUPS['botanical_b08_climbers'])
+COLORS={k:B.COLORS[k] for k in KEYS}
+FEATURES={k:B.FEATURES[k]+' · 감김·갈고리·부착 기관 중심 입체 구성' for k in KEYS}
+SOURCE_INFO={k:dict(B.SOURCE_INFO[k],display_scope='Authored pixel interpretation of attached climbing structures; not an engineering or botanical measurement') for k in KEYS}
+VIEWS={
+ 'ancistrocladus_heyneanus':((.28,.36,-.62),(.6,-.2,.35)),
+ 'artabotrys_hexapetalus':((.24,-.3,.60),(-.4,.25,.4)),
+ 'uncaria_guianensis':((.35,.3,-.14),(.55,.2,-.4)),
+ 'hugonia_mystax':((.30,-.35,.26),(-.6,.3,.35)),
+ 'gnetum_ula':((.35,.32,-.55),(.5,-.15,.4)),
+ 'entada_rheedii':((.28,-.35,.36),(-.45,.3,-.3)),
+ 'schnella_guianensis':((.42,.35,-.3),(.65,.15,.3)),
+ 'desmoncus_polyacanthos':((.35,-.3,.66),(-.5,.3,.35)),
+ 'calamus_rotang':((.25,.42,-.58),(.6,-.2,-.35)),
+ 'lygodium_japonicum':((.38,-.35,.21),(-.55,.3,.4)),
+ 'gloriosa_superba':((.30,.28,-.4),(.4,.2,-.35)),
+ 'cobaea_scandens':((.32,-.34,.56),(-.5,.2,.4)),
+ 'bignonia_capreolata':((.35,.3,-.6),(.6,-.15,.4)),
+ 'amphilophium_crucigerum':((.30,-.38,.47),(-.45,.2,-.3)),
+ 'dolichandra_unguis_cati':((.35,.32,-.45),(.5,.2,.45)),
+ 'mutisia_spinosa':((.30,-.3,.35),(-.5,.2,.4)),
+ 'smilax_aspera':((.40,.28,-.58),(.6,-.25,.35)),
+ 'cissus_sulcicaulis':((.32,-.4,.62),(-.6,.25,.4)),
+ 'serjania_caracasana':((.36,.35,-.48),(.5,.2,-.4)),
+ 'thinouia_scandens':((.28,-.32,.56),(-.45,.2,.35)),
+ 'hippocratea_volubilis':((.32,.40,-.35),(.6,-.2,.4)),
+ 'perianthomega_vellozoi':((.40,-.3,.44),(-.5,.2,-.4)),
+ 'omphalea_diandra':((.28,.35,-.6),(.6,.15,.4)),
+ 'mendoncia_coccinea':((.36,-.32,.55),(-.4,.2,.35)),
+ 'congea_tomentosa':((.32,.35,-.26),(.55,-.2,-.35)),
+ 'petrea_volubilis':((.38,-.4,.28),(-.55,.15,.4)),
+ 'bomarea_edulis':((.32,.38,-.54),(.5,.2,-.4)),
+ 'anredera_cordifolia':((.38,-.3,.57),(-.45,.3,.35)),
+ 'pereskia_aculeata':((.26,.40,-.48),(.6,-.15,.4)),
+ 'celastrus_scandens':((.32,-.35,.38),(-.5,.2,-.4)),
+ 'manettia_cordifolia':((.40,.35,-.57),(.55,.15,.4)),
+}
+
+def hook(b,points,color,radius=1):
+    p=np.asarray(points,dtype=float);smooth=[]
+    for j in range(len(p)-1):
+        p0,p1,p2,p3=p[max(0,j-1)],p[j],p[j+1],p[min(len(p)-1,j+2)]
+        for t in np.linspace(0,1,9,endpoint=False):
+            smooth.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t*t*t))
+    smooth.append(p[-1]);b.tube(smooth,radius,color)
+
+def tendril(b,anchor,radius,color,turns=1.3,hand=1,thickness=.7):
+    x,y,z=anchor;points=[]
+    for u in np.linspace(0,1,90):
+        r=radius*(1-.76*u);angle=math.pi+hand*math.tau*turns*u
+        points.append((x+hand*radius+hand*r*math.cos(angle),y+r*math.sin(angle),z+3*u))
+    b.tube(points,thickness,color)
+
+def pads(b,origin,stem,disc,spread=15):
+    x,y,z=origin;joint=(x+8,y+4,z+2)
+    b.tube([origin,joint],.8,stem)
+    for offset in (-1,0,1):
+        tip=(x+spread,y+12+offset*7,z+4+abs(offset)*2)
+        b.tube([joint,((joint[0]+tip[0])*.5,tip[1]-5,tip[2]),tip],.50,stem)
+        b.ball(tip,(2.1,2.4,.7),disc)
+
+def details(b,k,a,organ,stem):
+    if k=='ancistrocladus_heyneanus':
+        hook(b,[(5,5,0),(15,10,2),(23,18,5),(22,28,6),(14,31,6),(9,26,6),(13,22,6)],organ,1.45)
+    elif k=='artabotrys_hexapetalus':
+        hook(b,[(2,2,0),(-3,10,1),(-12,14,3),(-22,12,4),(-23,4,5),(-18,0,5)],stem,1.7)
+    elif k=='uncaria_guianensis':
+        for side in (-1,1):hook(b,[(0,-10,0),(side*10,-15,3),(side*17,-12,5),(side*17,-4,6),(side*11,0,6),(side*8,-3,6)],stem,1.2)
+    elif k=='hugonia_mystax':
+        for side in (-1,1):
+            b.tube([(0,-4,0),(side*9,0,2),(side*12,3,4)],1.3,stem)
+            tendril(b,(side*12,3,4),6.2,organ,1.35,side,.95)
+    elif k=='desmoncus_polyacanthos':
+        hook(b,[(9,8,0),(20,15,3),(30,22,6),(34,30,8)],stem,.8)
+        for x,y,z in [(18,14,3),(24,19,5),(29,24,7)]:
+            for side in (-1,1):hook(b,[(x,y,z),(x+side*7,y-1,z+1),(x+side*8,y-6,z+2),(x+side*4,y-8,z+2)],organ,.75)
+    elif k=='calamus_rotang':
+        for y in (-20,-7,6,19):
+            x=-10 if y<0 else -8
+            for t in np.linspace(0,math.tau,7,endpoint=False):
+                p=(x+2*math.cos(t),y,2*math.sin(t))
+                hook(b,[p,(p[0]+5*math.cos(t),y-6,p[2]+5*math.sin(t))],organ,.45)

```
