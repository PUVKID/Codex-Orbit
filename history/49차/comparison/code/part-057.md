# Full comparison

[Index](README.md) · [Previous](part-056.md) · [Next](part-058.md)

```diff
+        key=(hashlib.sha256(raw).hexdigest(),identity,category)
+        if getattr(self,'remote_key',None)==key:return
+        parts=decode(raw,identity)
+        self.remote_key=None
+        self._clear_meshes();self._set_species_texture('__remote_no_atlas__');self.parts=parts
+        self.material_specs=[{'enabled':False,'mapping':np.eye(4)} for _ in parts]
+        self.remote_subject=SimpleNamespace(key=identity,category=category)
+        for (vertices,indices),_,_,_ in self.parts:
+            vertex=self.ctx.buffer(vertices.tobytes());self.buffers.append(vertex)
+            index=self.ctx.buffer(indices.tobytes());self.buffers.append(index)
+            self.vaos.append(self.ctx.vertex_array(self.program,[(vertex,'3f 3f','in_position','in_normal')],index))
+        self.remote_key=key
+
+    def _draw(self,value,elapsed,country='KR',city_ref=None):
+        self._assert_thread()
+        if not getattr(self,'remote_key',None):return super()._draw(value,elapsed,country,city_ref)
+        self._draw_prepared(matrices(elapsed),self.remote_subject)
+
+    def clear_model(self):
+        self._assert_thread()
+        if getattr(self,'remote_key',None):
+            self.remote_key=None;self._clear_meshes()
+
+    def render_observatory(self,scene,elapsed=0):
+        self.clear_model()
+        return super().render_observatory(scene,elapsed)
--- before/src/safe_update.py
+++ after/src/safe_update.py
@@ -95,6 +95,7 @@
         if parts.hostname != 'github.com' or not parts.path.startswith(prefix) or parts.query:
             raise UpdateError('공식 릴리스 요청만 허용합니다.')
     request = urllib.request.Request(url, headers={'User-Agent': 'CodexOrbit-Updater',
+             'Cache-Control': 'no-cache',
              'Accept': 'application/vnd.github+json' if url == API else 'application/octet-stream',
              'X-GitHub-Api-Version': '2026-03-10'})
     opener = urllib.request.build_opener(_OfficialRedirect())
@@ -364,11 +365,13 @@
         kernel.CloseHandle(handle)
 
 
-def _smoke(executable, folder):
+def _smoke(executable, folder, expected_version=None):
     data = folder / 'smoke-data'
     sessions = data / 'sessions'
     sessions.mkdir(parents=True, exist_ok=True)
     report = folder / 'smoke-result.json'
+    # A prior attempt must never count as evidence that this executable started.
+    report.unlink(missing_ok=True)
     with WindowsJob() as job:
         process = job.start([str(executable), '--smoke-test', '--data-dir', str(data),
                   '--sessions', str(sessions), '--smoke-report', str(report)], cwd=executable.parent,
@@ -381,8 +384,11 @@
         finally:
             # 부모 선종료·상속 pipe도 Job의 후손 전체가 종료된 뒤 기존 5초 안에 회수합니다.
             job.finish(timeout=5)
-        return (not timed_out and process.returncode == 0 and report.is_file() and report.stat().st_size <= 65536
-                and json.loads(report.read_text(encoding='utf-8')).get('ok') is True)
+        if timed_out or process.returncode != 0 or not report.is_file() or report.stat().st_size > 65536:
+            return False
+        value = json.loads(report.read_text(encoding='utf-8'))
+        return (isinstance(value, dict) and value.get('ok') is True
+                and (expected_version is None or value.get('version') == expected_version))
 
 
 def _restart(executable, data_directory):
@@ -396,6 +402,27 @@
 
 
 def apply_update_plan(plan_path, *, wait_for_parent=None, smoke=None, restart=None):
+    """검증 실패로 끝난 시도도 자신이 소유한 잠금만 해제합니다."""
+    try:
+        return _apply_update_plan(plan_path, wait_for_parent=wait_for_parent,
+                                  smoke=smoke, restart=restart)
+    finally:
+        # Early validation used to bypass transaction cleanup, blocking every
+        # later retry. Never delete a lock belonging to another update plan.
+        try:
+            plan = Path(plan_path).resolve()
+            root = _stage_root()
+            lock = root / 'apply.lock'
+            if plan.is_relative_to(root) and plan.name == 'plan.json':
+                with lock.open('r', encoding='utf-8') as stream:
+                    owner = stream.read(65537)
+                if owner == str(plan):
+                    lock.unlink(missing_ok=True)
+        except (OSError, ValueError, TypeError):
+            pass
+
+
+def _apply_update_plan(plan_path, *, wait_for_parent=None, smoke=None, restart=None):
     """앱 종료 후에만 EXE를 바꾸며 새 검사·시작이 실패하면 이전 EXE를 복원합니다."""
     plan = Path(plan_path).resolve()
     if not plan.is_relative_to(_stage_root()) or plan.name != 'plan.json' or not plan.is_file() or plan.stat().st_size > 65536:
@@ -414,7 +441,9 @@
     backup, candidate = staged.parent / 'previous.exe', executable.with_name('CodexOrbit.pending.exe')
     if backup.exists() or candidate.exists():
         raise UpdateError('이전 교체 자료가 남아 있어 자동으로 덮어쓰지 않습니다.')
-    wait_for_parent, smoke, restart = wait_for_parent or _wait_for_parent, smoke or _smoke, restart or _restart
+    wait_for_parent = wait_for_parent or _wait_for_parent
+    smoke = smoke or (lambda exe, folder: _smoke(exe, folder, value['staged']['version']))
+    restart = restart or _restart
     moved = False
     error_code = 'apply_failed'
     try:
@@ -453,7 +482,6 @@
                               error_code if recovered else 'rollback_restart_failed')
     finally:
         candidate.unlink(missing_ok=True)
-        (_stage_root() / 'apply.lock').unlink(missing_ok=True)
     return result
 
 
--- before/src/seed_geometry46.py
+++ after/src/seed_geometry46.py
@@ -0,0 +1,40 @@
+"""실제 시트 검토에 근거한 피칸 주름과 캐슈 곡면 보완."""
+import math
+
+def visual_override_geometry(spec,color):
+    import numpy as np
+    from calendar_renderer import sphere_mesh,_transformed
+    from fruit_surface import surface_tube
+    parts=[]
+    def add(mesh,tint=color):parts.append((mesh,tint,0.,.78))
+    def ball(p,s,tint=color):add(_transformed(sphere_mesh(1,24,16),p,s),tint)
+    def tube(points,r,tint=color):add(surface_tube(points,r,False,20),tint)
+    if spec.key=='cashew':
+        # Analytic kidney curve, continuously rounded from the upper to lower tip.
+        theta=np.linspace(-.62,3.82,121)
+        pts=[(13*math.cos(t)+3*math.sin(t)*math.sin(t),16*math.sin(t)+2*math.cos(t),0) for t in theta]
+        tube(pts,5.9)
+        ball(pts[0],(5.9,5.9,5.9));ball(pts[-1],(5.9,5.9,5.9))
+        for t in np.linspace(.4,2.8,5):
+            tube([(13*math.cos(t)+3*math.sin(t)**2,16*math.sin(t)+2*math.cos(t),5.8),(13*math.cos(t+.12)+3*math.sin(t+.12)**2,16*math.sin(t+.12)+2*math.cos(t+.12),5.8)],.25,tuple(c*.7 for c in color))
+    elif spec.key=='pecan':
+        dark=tuple(c*.48 for c in color);light=tuple(min(1,c*1.12) for c in color)
+        # Exposed kernel half: two major lobes, each with two long convoluted folds.
+        for side in (-1,1):
+            ball((side*6,0,-2),(7.3,27,4.7))
+            for rib in range(2):
+                pts=[]
+                for y in np.linspace(-24,24,100):
+                    taper=math.sqrt(max(.04,1-(y/27)**2))
+                    x=side*(3.5+rib*5.1+1.5*math.sin(y*.57+rib))*taper
+                    pts.append((x,y,3+1.3*math.cos(y*.57+rib)))
+                tube(pts,2.15,light)
+            # Branching transverse fissures break up the long folds into brain-like cells.
+            for j in range(11):
+                y=-22+j*4.4;taper=math.sqrt(max(.04,1-(y/27)**2))
+                pts=[(side*(2+q*1.6)*taper,y+1.3*math.sin(q*.8+j),5.1+.3*math.cos(q)) for q in range(7)]
+                tube(pts,.55,dark)
+        tube([(0,y,3.8+.4*math.sin(y*.4)) for y in np.linspace(-25,25,90)],.8,dark)
+    else:return None
+    return parts
+
--- before/src/seed_readability46.py
+++ after/src/seed_readability46.py
@@ -0,0 +1,87 @@
+"""Existing seed scenes: repair non-anatomical colours and repeated placeholders.
+No new materials or date assignments are introduced.
+"""
+import math
+import numpy as np
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+COLORS={'walnut':'#976540','cashew':'#D4B98B','macadamia':'#886043','acorn':'#9A6D39','pili_nut':'#704D31','nutmeg':'#9A6946','coco_de_mer':'#6D4933','water_caltrop':'#4A3027','foxnut':'#E7DDC8','flax_capsule':'#B29A6B','castor_capsule':'#90704F','candlenut':'#BAA382'}
+def rgb(x):return tuple((int(x[j:j+2],16)/255)**2.2 for j in (1,3,5))
+
+def ridges(b,pos,radii,n,c):
+ x,y,z=pos;rx,ry,rz=radii
+ for j in range(n):
+  a=j*math.tau/n
+  b.tube([(x+rx*math.sin(t)*math.cos(a),y+ry*math.cos(t),z+rz*math.sin(t)*math.sin(a)) for t in np.linspace(.13,math.pi-.13,22)],.45,c)
+
+def taper(b,points,radii,c):
+ pts=[];ix=[]
+ for (x,y,z),r in zip(points,radii):
+  for a in np.linspace(0,math.tau,13):pts.append((x,y+r*math.cos(a),z+r*math.sin(a)))
+ for j in range(len(points)-1):
+  for q in range(12):o=j*13+q;n=o+13;ix.extend((o,n,o+1,o+1,n,n+1))
+ b.mesh(pts,ix,c)
+
+def geometry(spec,color,base_parts=None):
+ k=spec.key
+ if k not in COLORS:return base_parts
+ skin=rgb(COLORS[k]);cream=rgb('#E4D1A9');dark=rgb('#503827');b=_Builder(skin)
+ if k=='walnut':
+  b.ball((-12,3,-2),(17,23,14));ridges(b,(-12,3,-2),(17.3,23.3,14.3),11,dark)
+  b.tube([(-12+2*math.sin(t*5),3+23*math.cos(t),12*math.sin(t)) for t in np.linspace(0,math.pi,35)],.9,cream)
+  b.ball((18,-8,6),(12,16,4),dark)
+  for s in (-1,1):
+   for j in range(4):b.ball((18+s*(4+j%2),-18+j*7,10),(4.1,5,2.6),cream)
+  b.tube([(18,-22,10),(18,7,10)],.7,skin)
+ elif k=='cashew':
+  ts=np.linspace(-2.05,2.05,45);taper(b,[(17*math.cos(t),21*math.sin(t),1.5*math.sin(t)) for t in ts],[3+4.6*math.sin(math.pi*j/(len(ts)-1))**.6 for j in range(len(ts))],skin)
+  b.tube([(17*math.cos(t),21*math.sin(t),5.8) for t in ts[4:-4]],.55,cream)
+ elif k=='macadamia':
+  b.ball((-12,5,-3),(18,18,18));b.tube([(-12+18*math.sin(t),5+18*math.cos(t),-2) for t in np.linspace(0,math.pi,27)],.6,dark)
+  b.ball((18,-12,3),(14,14,6),dark);b.ball((18,-12,8),(11.5,11.5,3),cream)
+  b.ball((17,-10,11),(6,8,1.5),rgb('#F1E6C7'))
+ elif k=='acorn':
+  b.profile([(0,-28),(7,-25),(12,-17),(13,5),(10,14),(0,16)])
+  b.profile([(0,8),(13,8),(15,13),(13,19),(5,22),(0,22)],color=dark)
+  for row in range(4):
+   for j in range(13):a=(j+row*.5)*math.tau/13;r=14-row*1.8;b.ball((r*math.cos(a),12+row*2.4,r*math.sin(a)),(1.7,1.5,1.5),rgb('#A58B61'))
+  b.tube([(0,21,0),(2,29,-1),(-1,32,0)],1.4,dark)
+ elif k=='pili_nut':
+  b.wedge([(-15,-8),(12,-7),(5,12)],38,skin)
+  for j in range(3):b.tube([(-10+j*8,-18,-7),(-12+j*8,2,-8),(-8+j*7,18,-5)],.5,dark)
+  b.ball((18,-16,4),(6,15,5),cream)
+ elif k=='nutmeg':
+  b.ball((-8,2,0),(18,24,16));ridges(b,(-8,2,0),(18.3,24.1,16.2),17,rgb('#6F4934'))
+  for j in range(6):
+   a=j*math.tau/6;pts=[(-8+21*math.sin(t)*math.cos(a+t*.3),2+26*math.cos(t),19*math.sin(t)*math.sin(a+t*.3)) for t in np.linspace(.2,2.8,24)];b.tube(pts,1.25,rgb('#BD623E'))
+  b.ball((20,-15,5),(10,12,2.5),cream)
+  for j in range(7):b.tube([(20+7*math.sin(t+j),-15+9*math.cos(t),8) for t in np.linspace(j*.4,j*.4+3,12)],.55,dark)
+ elif k=='coco_de_mer':
+  for s in (-1,1):b.ball((s*12,-5,-2),(15,25,15));ridges(b,(s*12,-5,-2),(15.2,25.2,15.2),9,dark)
+  b.tube([(0,-27,10),(-1,-12,12),(0,2,12),(0,17,8)],1,cream)
+  b.ball((0,19,-1),(12,9,10),skin)
+ elif k=='water_caltrop':
+  b.ball((0,-5,0),(16,11,11))
+  for s in (-1,1):taper(b,[(s*x,y,0) for x,y in [(9,-4),(18,-1),(25,7),(28,16),(27,24)]],[7,6,4,2,.15],skin)
+  b.ball((0,2,8),(7,5,4),dark)
+ elif k=='foxnut':
+  for j,(x,y,z,r) in enumerate([(-14,10,0,10),(11,13,-3,12),(-4,-12,5,13),(21,-14,0,8)]):
+   b.ball((x,y,z),(r,r*.9,r*.8))
+   for q in range(9):a=q*2.399;b.ball((x+r*.66*math.cos(a),y+r*.61*math.sin(a),z+r*.68),(.8,1.2,.6),dark)
+ elif k=='flax_capsule':
+  b.tube([(-5,-32,0),(-3,-12,0),(0,5,0)],1.1,rgb('#727A4D'))
+  b.ball((0,8,0),(15,18,14));ridges(b,(0,8,0),(15.3,18.2,14.2),10,dark)
+  b.profile([(0,24),(5,24),(0,31)],color=skin)
+  for x,y in ((20,-18),(25,-7),(13,-24)):b.ball((x,y,7),(3.5,6,1.6),rgb('#8A4E2E'))
+ elif k=='castor_capsule':
+  for j in range(3):
+   a=j*math.tau/3;x=9*math.cos(a);y=9*math.sin(a);b.ball((x,y,0),(13,16,12))
+   for q in range(21):
+    t=q*2.399;r=math.sqrt((q+.5)/21);xx=x+11*r*math.cos(t);yy=y+14*r*math.sin(t);zz=10*math.sqrt(max(0,1-r*r));b.tube([(xx,yy,zz),(xx*1.10,yy*1.08,zz+3)],.55,dark)
+  b.ball((22,-23,8),(6.5,10,4),rgb('#9E6F4B'));b.ball((22,-13,8),(3,2,3),cream)
+ elif k=='candlenut':
+  b.ball((-13,5,0),(18,21,16));ridges(b,(-13,5,0),(18,21,16),8,rgb('#8B7459'))
+  b.ball((17,-11,5),(11,15,5),cream)
+  for j in range(14):a=j*2.399;r=math.sqrt((j+.5)/14);b.ball((17+8*r*math.cos(a),-11+12*r*math.sin(a),9),(1.3,1,1),rgb('#B9AA8B'))
+ poses={'walnut':(.15,.23,-.12),'cashew':(.13,-.2,.32),'macadamia':(.12,-.2,-.14),'acorn':(.12,.24,-.29),'pili_nut':(.5,-.3,.32),'nutmeg':(.1,-.22,-.2),'coco_de_mer':(.12,.23,.14),'water_caltrop':(.18,-.18,-.1),'foxnut':(.1,.15,.31),'flax_capsule':(.12,.12,-.32),'castor_capsule':(.18,-.23,.24),'candlenut':(.08,.22,.23)}
+ return _copy_pose(b.finish(),poses[k])
--- before/src/spacecraft_focal_followup46.py
+++ after/src/spacecraft_focal_followup46.py
@@ -0,0 +1,183 @@
+"""Work-only NASA mesh view/readability overlay. No mission is a new subject.
+
+All triangles come from the frozen NASA-derived NPZ arrays. Only the explicitly
+listed thin instrument booms use a diagrammatic length adaptation. Solar wings,
+reflectors, bodies, landing gear and mission-specific equipment are retained.
+"""
+from functools import lru_cache
+import copy,math
+import numpy as np
+import decade_objects_b06_46 as B
+
+REVISION='46.spacecraft.readability.1'
+COLORS=dict(B.COLORS)
+SUBJECTS=B.SUBJECTS
+
+def matrix(pose):
+    rx,ry,rz=pose;cx,sx=math.cos(rx),math.sin(rx);cy,sy=math.cos(ry),math.sin(ry);cz,sz=math.cos(rz),math.sin(rz)
+    return np.array(((cz,-sz,0),(sz,cz,0),(0,0,1)))@np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cx,-sx),(0,sx,cx)))
+
+# Absolute NASA-array Euler poses, in radians; chosen from the actual eight-view
+# source review and the principal faces of the native antenna / optical meshes.
+POSES={
+ 'apollo_lunar_module':(.55,.2,.12),
+ 'cassini_orbiter':(1.12,-.34,-.23),
+ 'chandra_observatory':(.95,.40,-.3),
+ 'dawn_probe':(2.93,.22,.12),
+ 'deep_impact_probe':(.48,2.55,-.15),
+ 'deep_space_one':(.7,-.1,.3),
+ 'galileo_probe':(.95,-.15,-.3),
+ 'hubble_telescope':(.2,.3,-.35),
+ 'insight_lander':(1.12,.18,-.12),
+ 'webb_telescope':(.24,-1.26,-.2),
+ 'juno_probe':(1.22,.18,.28),
+ 'kepler_telescope':tuple(B.DATA['kepler_telescope']['pose']),
+ 'ladee_probe':tuple(B.DATA['ladee_probe']['pose']),
+ 'lro_probe':tuple(B.DATA['lro_probe']['pose']),
+ 'messenger_probe':(.15,1.12,-.22),
+ 'magellan_probe':tuple(B.DATA['magellan_probe']['pose']),
+ 'perseverance_rover':tuple(B.DATA['perseverance_rover']['pose']),
+ 'near_shoemaker':tuple(B.DATA['near_shoemaker']['pose']),
+ 'osiris_rex_probe':(.4,.85,.18),
+ 'parker_solar_probe':(.3,2.8,.15),
+ 'pioneer_ten':tuple(B.DATA['pioneer_ten']['pose']),
+ 'spitzer_telescope':tuple(B.DATA['spitzer_telescope']['pose']),
+ 'stardust_probe':(.4,.75,.2),
+ 'ulysses_probe':(1.15,.25,-.28),
+ 'viking_lander':tuple(B.DATA['viking_lander']['pose']),
+ 'voyager_probe':(1.15,-.25,.3),
+ 'ingenuity_helicopter':tuple(B.DATA['ingenuity_helicopter']['pose']),
+ 'fermi_telescope':(1.3,.2,1.3),
+ 'wmap_probe':tuple(B.DATA['wmap_probe']['pose']),
+ 'swift_observatory':tuple(B.DATA['swift_observatory']['pose']),
+ 'tess_telescope':tuple(B.DATA['tess_telescope']['pose']),
+}
+VIEW_NOTES={
+ 'cassini_orbiter':'Large high-gain dish with visible gold bus; side magnetometer boom shortened.',
+ 'chandra_observatory':'Optical tube shown obliquely with solar wings separated in projection.',
+ 'dawn_probe':'Solar-cell face rather than silver panel backs; bus and ion-engine end remain visible.',
+ 'deep_impact_probe':'Three-quarter instrument/bus view instead of dark circular end-on silhouette.',
+ 'webb_telescope':'Gold segmented primary faces the viewer while five-layer shield remains oblique.',
+ 'juno_probe':'Three solar wings open toward the viewer; no solar-panel scaling.',
+ 'messenger_probe':'Panel faces and gold/thermal-shield bus shown together.',
+ 'parker_solar_probe':'Heat-shield face and offset bus separate in a three-quarter view.',
+ 'ulysses_probe':'Dish and box bus enlarged by shortening only the exceptionally long transverse antenna.',
+ 'voyager_probe':'High-gain dish and asymmetric bus/RTG assembly; outer magnetometer boom shortened.',
+ 'fermi_telescope':'Detector box and broad solar-cell faces instead of edge-on wing silhouette.',
+ 'insight_lander':'Higher view opens two circular solar arrays and lander deck.',
+ 'galileo_probe':'Umbrella antenna and main bus shown separately from observation boom.',
+ 'stardust_probe':'Collector/bus and solar faces shown together.',
+ 'osiris_rex_probe':'Sampling spacecraft bus and solar wings retain a three-quarter view.',
+}
+# Native-coordinate hinge, outer-length multiplier. Central vertices do not move.
+# Units refer to the frozen NPZ normalization, not metres.
+BOOM_ADAPTATIONS={
+ 'ulysses_probe':dict(axes=[(0,0.,1.35,.065),(1,3.6,2.5,.15)],reason='Long transverse wire antenna and thin axial antenna; central dish/bus unchanged'),
+ 'cassini_orbiter':dict(axes=[(0,0.,12.,.20),(1,9.,12.,.20),(2,16.,12.,.20)],reason='Thin instrument appendages outside central dish/bus protected native box; retained 20% of outer length'),
+ 'voyager_probe':dict(axes=[(2,-4.,16.,.36)],reason='Outer magnetometer boom, beyond main dish/bus extent'),
+}
+# Only dark source materials on these spacecraft receive an exposure floor.
+# Colour ratios survive; gold, white blankets, solar blue and copper stay local.
+DARK_LIFT={
+ 'cassini_orbiter':.075,'chandra_observatory':.075,'dawn_probe':.085,
+ 'deep_impact_probe':.065,'webb_telescope':.085,'juno_probe':.075,
+ 'messenger_probe':.07,'parker_solar_probe':.085,'ulysses_probe':.095,
+ 'voyager_probe':.07,'fermi_telescope':.085,'insight_lander':.065,
+ 'stardust_probe':.07,'osiris_rex_probe':.065,
+}
+
+SOURCE_INFO=copy.deepcopy(B.SOURCE_INFO)
+for key,row in SOURCE_INFO.items():
+    row['attribution']=B.SOURCE_INFO[key]['attribution']+' Readability view/material adaptation: Codex Orbit.'
+    row['readability_pose_radians']=POSES[key]
+    row['readability_note']=VIEW_NOTES.get(key,'Preserve the already readable source-review pose and material relationships.')
+    row['readability_boom_adaptation']=BOOM_ADAPTATIONS.get(key)
+    row['readability_framing']='Uniform 96-unit bounding-sphere diameter' if key in DARK_LIFT else 'Preserve original framing' if key not in VIEW_NOTES else 'Uniform 76-unit bounding-sphere diameter'
+    row['geometry_origin']='All source triangles remain NASA-derived; this overlay does not substitute authored spacecraft geometry.'
+
+@lru_cache(maxsize=31)
+def _parts(key):
+    # The base owns integrity checking and its immutable source-pose cache.
+    original=B._parts(key);undo=matrix(B.DATA[key]['pose']);rot=matrix(POSES[key]);parts=[]
+    if key not in VIEW_NOTES:
+        return [((v.copy(),idx.copy()),c,m,r) for (v,idx),c,m,r in original]
+    adaptation=BOOM_ADAPTATIONS.get(key)
+    for (old,idx),tint,metal,rough in original:
+        v=old.copy();v[:,:3]=v[:,:3]@undo;v[:,3:]=v[:,3:]@undo
+        if adaptation:
+            for axis,origin,hinge,ratio in adaptation['axes']:
+                d=v[:,axis]-origin;outer=np.abs(d)>hinge;derivative=np.where(outer,ratio,1.)
+                v[:,axis]=origin+np.sign(d)*(np.minimum(np.abs(d),hinge)+np.maximum(np.abs(d)-hinge,0)*ratio)
+                v[:,3+axis]/=derivative
+            v[:,3:]/=np.linalg.norm(v[:,3:],axis=1)[:,None]
+        v[:,:3]=v[:,:3]@rot.T;v[:,3:]=v[:,3:]@rot.T
+        c=np.array(tint,float);floor=DARK_LIFT.get(key,0);lum=float(c@[.2126,.7152,.0722])
+        if floor and lum<.085:
+            c=np.clip(c+(floor-lum)*np.array([.94,.99,1.04]),0,1)
+            # Dark foils stay satin charcoal and cannot disappear into backdrop.
+            rough=max(rough,.43);metal=min(metal,.55)
+        parts.append(((v,idx.copy()),tuple(c),metal,rough))
+    a=np.concatenate([p[0][0][:,:3] for p in parts]);lo=a.min(0);hi=a.max(0);center=(lo+hi)*.5
+    # A uniform camera-framing enlargement preserves physical panel/body ratios.
+    # Bounding sphere, rather than frontal extent, guarantees every yaw fits.
+    target=96. if key in DARK_LIFT else 76.
+    scale=target/(2*np.linalg.norm(a-center,axis=1).max())
+    for (v,idx),c,m,r in parts:v[:,:3]=(v[:,:3]-center)*scale
+    return parts
+
+def geometry(spec,color,base_parts=None):
+    if spec.key not in COLORS:return base_parts
+    return _parts(spec.key)
+
+# Four-key focal follow-up. The 27 previously reviewed spacecraft remain exact.
+REVISION='46.spacecraft.focal.2'
+FOCAL_POSES={
+ 'webb_telescope':(.08,-math.pi/2,0.),
+ 'dawn_probe':(math.pi,.16,.10),
+ 'chandra_observatory':(1.18,.12,-.22),
+ 'ulysses_probe':(math.pi/2,.12,-.15),
+}
+FOCAL_BOOMS={
+ 'ulysses_probe':[(0,0.,1.35,.025),(1,3.8,1.25,.08),(2,2.,1.5,.10)],
+}
+FOCAL_NOTES={
+ 'webb_telescope':'Native gold part7 lies in YZ with ±X normals. Rotate +X exactly onto camera +Z, showing the segmented primary face rather than an oblique rim. Uniform 128-unit bounding sphere preserves shield-to-mirror ratio.',
+ 'dawn_probe':'Native photovoltaic part41 front has -Z normal; rotate X by pi so cell side faces the camera. Local indigo photovoltaic interpretation replaces only the near-black cell material; silver rear part50 is untouched. Full original wing/body ratio retained.',
+ 'chandra_observatory':'Native optical tube runs along X. Keep X nearly transverse to view; pitch the solar wings into view and lift only dark thermal-cover material into satin graphite. Uniform framing increases the whole spacecraft without scaling wings separately.',
+ 'ulysses_probe':'Native dish part0 axis is +Y; rotate it toward +Z. Only vertices outside the central protected bus/dish box undergo explicit wire/axial/radial boom compression. Metallic dish and gold body stay separate local materials.',
+}
+for key,note in FOCAL_NOTES.items():
+    SOURCE_INFO[key]['readability_pose_radians']=FOCAL_POSES[key]
+    SOURCE_INFO[key]['readability_note']=note
+    SOURCE_INFO[key]['readability_framing']='Uniform 128-unit bounding-sphere diameter; camera-facing principal surface'
+    SOURCE_INFO[key]['readability_boom_adaptation']=FOCAL_BOOMS.get(key)
+    SOURCE_INFO[key]['readability_material_note']='Local contrast interpretation; original NASA geometry, texture-group boundaries and unchanged light materials are retained.'
+
+@lru_cache(maxsize=4)
+def _focal_parts(key):
+    original=B._parts(key);undo=matrix(B.DATA[key]['pose']);rot=matrix(FOCAL_POSES[key]);result=[]
+    for part_index,((old,idx),tint,metal,rough) in enumerate(original):
+        v=old.copy();v[:,:3]=v[:,:3]@undo;v[:,3:]=v[:,3:]@undo
+        for axis,origin,hinge,ratio in FOCAL_BOOMS.get(key,[]):
+            d=v[:,axis]-origin;outside=np.abs(d)>hinge
+            v[:,axis]=origin+np.sign(d)*(np.minimum(np.abs(d),hinge)+np.maximum(np.abs(d)-hinge,0)*ratio)
+            v[:,3+axis]/=np.where(outside,ratio,1.)
+        v[:,3:]/=np.linalg.norm(v[:,3:],axis=1)[:,None]
+        v[:,:3]=v[:,:3]@rot.T;v[:,3:]=v[:,3:]@rot.T
+        c=np.array(tint,float);lum=float(c@[.2126,.7152,.0722])
+        floor=.18 if key=='chandra_observatory' else .13
+        if lum<.085:
+            c=np.clip(c+(floor-lum)*np.array([.94,.99,1.04]),0,1);metal=min(metal,.45);rough=max(rough,.48)
+        if key=='dawn_probe' and part_index==41:
+            c=np.array([.055,.14,.30]);metal=.22;rough=.39
+        elif key=='ulysses_probe' and part_index==0:
+            c=np.array([.32,.35,.39]);metal=.46;rough=.38
+        result.append(((v,idx.copy()),tuple(c),metal,rough))
+    a=np.concatenate([x[0][0][:,:3] for x in result]);center=(a.min(0)+a.max(0))*.5;scale=128/(2*np.linalg.norm(a-center,axis=1).max())
+    for (v,idx),c,m,r in result:v[:,:3]=(v[:,:3]-center)*scale
+    return result
+
+def geometry(spec,color,base_parts=None):
+    if spec.key in FOCAL_POSES:return _focal_parts(spec.key)
+    if spec.key not in COLORS:return base_parts
+    return _parts(spec.key)
--- before/src/spacecraft_readability46.py
+++ after/src/spacecraft_readability46.py
@@ -0,0 +1,130 @@
+"""Work-only NASA mesh view/readability overlay. No mission is a new subject.
+
+All triangles come from the frozen NASA-derived NPZ arrays. Only the explicitly
+listed thin instrument booms use a diagrammatic length adaptation. Solar wings,
+reflectors, bodies, landing gear and mission-specific equipment are retained.
+"""
+from functools import lru_cache
+import copy,math
+import numpy as np
+import decade_objects_b06_46 as B
+
+REVISION='46.spacecraft.readability.1'
+COLORS=dict(B.COLORS)
+SUBJECTS=B.SUBJECTS
+
+def matrix(pose):
+    rx,ry,rz=pose;cx,sx=math.cos(rx),math.sin(rx);cy,sy=math.cos(ry),math.sin(ry);cz,sz=math.cos(rz),math.sin(rz)
+    return np.array(((cz,-sz,0),(sz,cz,0),(0,0,1)))@np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cx,-sx),(0,sx,cx)))
+
+# Absolute NASA-array Euler poses, in radians; chosen from the actual eight-view
+# source review and the principal faces of the native antenna / optical meshes.
+POSES={
+ 'apollo_lunar_module':(.55,.2,.12),
+ 'cassini_orbiter':(1.12,-.34,-.23),
+ 'chandra_observatory':(.95,.40,-.3),
+ 'dawn_probe':(2.93,.22,.12),
+ 'deep_impact_probe':(.48,2.55,-.15),
+ 'deep_space_one':(.7,-.1,.3),
+ 'galileo_probe':(.95,-.15,-.3),
+ 'hubble_telescope':(.2,.3,-.35),
+ 'insight_lander':(1.12,.18,-.12),
+ 'webb_telescope':(.24,-1.26,-.2),
+ 'juno_probe':(1.22,.18,.28),
+ 'kepler_telescope':tuple(B.DATA['kepler_telescope']['pose']),
+ 'ladee_probe':tuple(B.DATA['ladee_probe']['pose']),
+ 'lro_probe':tuple(B.DATA['lro_probe']['pose']),
+ 'messenger_probe':(.15,1.12,-.22),
+ 'magellan_probe':tuple(B.DATA['magellan_probe']['pose']),
+ 'perseverance_rover':tuple(B.DATA['perseverance_rover']['pose']),
+ 'near_shoemaker':tuple(B.DATA['near_shoemaker']['pose']),
+ 'osiris_rex_probe':(.4,.85,.18),
+ 'parker_solar_probe':(.3,2.8,.15),
+ 'pioneer_ten':tuple(B.DATA['pioneer_ten']['pose']),
+ 'spitzer_telescope':tuple(B.DATA['spitzer_telescope']['pose']),
+ 'stardust_probe':(.4,.75,.2),
+ 'ulysses_probe':(1.15,.25,-.28),
+ 'viking_lander':tuple(B.DATA['viking_lander']['pose']),
+ 'voyager_probe':(1.15,-.25,.3),
+ 'ingenuity_helicopter':tuple(B.DATA['ingenuity_helicopter']['pose']),
+ 'fermi_telescope':(1.3,.2,1.3),
+ 'wmap_probe':tuple(B.DATA['wmap_probe']['pose']),
+ 'swift_observatory':tuple(B.DATA['swift_observatory']['pose']),
+ 'tess_telescope':tuple(B.DATA['tess_telescope']['pose']),
+}
+VIEW_NOTES={
+ 'cassini_orbiter':'Large high-gain dish with visible gold bus; side magnetometer boom shortened.',
+ 'chandra_observatory':'Optical tube shown obliquely with solar wings separated in projection.',
+ 'dawn_probe':'Solar-cell face rather than silver panel backs; bus and ion-engine end remain visible.',
+ 'deep_impact_probe':'Three-quarter instrument/bus view instead of dark circular end-on silhouette.',
+ 'webb_telescope':'Gold segmented primary faces the viewer while five-layer shield remains oblique.',
+ 'juno_probe':'Three solar wings open toward the viewer; no solar-panel scaling.',
+ 'messenger_probe':'Panel faces and gold/thermal-shield bus shown together.',
+ 'parker_solar_probe':'Heat-shield face and offset bus separate in a three-quarter view.',
+ 'ulysses_probe':'Dish and box bus enlarged by shortening only the exceptionally long transverse antenna.',
+ 'voyager_probe':'High-gain dish and asymmetric bus/RTG assembly; outer magnetometer boom shortened.',
+ 'fermi_telescope':'Detector box and broad solar-cell faces instead of edge-on wing silhouette.',
+ 'insight_lander':'Higher view opens two circular solar arrays and lander deck.',
+ 'galileo_probe':'Umbrella antenna and main bus shown separately from observation boom.',
+ 'stardust_probe':'Collector/bus and solar faces shown together.',
+ 'osiris_rex_probe':'Sampling spacecraft bus and solar wings retain a three-quarter view.',
+}
+# Native-coordinate hinge, outer-length multiplier. Central vertices do not move.
+# Units refer to the frozen NPZ normalization, not metres.
+BOOM_ADAPTATIONS={
+ 'ulysses_probe':dict(axes=[(0,0.,1.35,.065),(1,3.6,2.5,.15)],reason='Long transverse wire antenna and thin axial antenna; central dish/bus unchanged'),
+ 'cassini_orbiter':dict(axes=[(0,0.,12.,.20),(1,9.,12.,.20),(2,16.,12.,.20)],reason='Thin instrument appendages outside central dish/bus protected native box; retained 20% of outer length'),
+ 'voyager_probe':dict(axes=[(2,-4.,16.,.36)],reason='Outer magnetometer boom, beyond main dish/bus extent'),
+}
+# Only dark source materials on these spacecraft receive an exposure floor.
+# Colour ratios survive; gold, white blankets, solar blue and copper stay local.
+DARK_LIFT={
+ 'cassini_orbiter':.075,'chandra_observatory':.075,'dawn_probe':.085,
+ 'deep_impact_probe':.065,'webb_telescope':.085,'juno_probe':.075,
+ 'messenger_probe':.07,'parker_solar_probe':.085,'ulysses_probe':.095,
+ 'voyager_probe':.07,'fermi_telescope':.085,'insight_lander':.065,
+ 'stardust_probe':.07,'osiris_rex_probe':.065,
+}
+
+SOURCE_INFO=copy.deepcopy(B.SOURCE_INFO)
+for key,row in SOURCE_INFO.items():
+    row['attribution']=B.SOURCE_INFO[key]['attribution']+' Readability view/material adaptation: Codex Orbit.'
+    row['readability_pose_radians']=POSES[key]
+    row['readability_note']=VIEW_NOTES.get(key,'Preserve the already readable source-review pose and material relationships.')
+    row['readability_boom_adaptation']=BOOM_ADAPTATIONS.get(key)
+    row['readability_framing']='Uniform 96-unit bounding-sphere diameter' if key in DARK_LIFT else 'Preserve original framing' if key not in VIEW_NOTES else 'Uniform 76-unit bounding-sphere diameter'
+    row['geometry_origin']='All source triangles remain NASA-derived; this overlay does not substitute authored spacecraft geometry.'
+
+@lru_cache(maxsize=31)
+def _parts(key):
+    # The base owns integrity checking and its immutable source-pose cache.
+    original=B._parts(key);undo=matrix(B.DATA[key]['pose']);rot=matrix(POSES[key]);parts=[]
+    if key not in VIEW_NOTES:
+        return [((v.copy(),idx.copy()),c,m,r) for (v,idx),c,m,r in original]
+    adaptation=BOOM_ADAPTATIONS.get(key)
+    for (old,idx),tint,metal,rough in original:
+        v=old.copy();v[:,:3]=v[:,:3]@undo;v[:,3:]=v[:,3:]@undo
+        if adaptation:
+            for axis,origin,hinge,ratio in adaptation['axes']:
+                d=v[:,axis]-origin;outer=np.abs(d)>hinge;derivative=np.where(outer,ratio,1.)
+                v[:,axis]=origin+np.sign(d)*(np.minimum(np.abs(d),hinge)+np.maximum(np.abs(d)-hinge,0)*ratio)
+                v[:,3+axis]/=derivative
+            v[:,3:]/=np.linalg.norm(v[:,3:],axis=1)[:,None]
+        v[:,:3]=v[:,:3]@rot.T;v[:,3:]=v[:,3:]@rot.T
+        c=np.array(tint,float);floor=DARK_LIFT.get(key,0);lum=float(c@[.2126,.7152,.0722])
+        if floor and lum<.085:
+            c=np.clip(c+(floor-lum)*np.array([.94,.99,1.04]),0,1)
+            # Dark foils stay satin charcoal and cannot disappear into backdrop.
+            rough=max(rough,.43);metal=min(metal,.55)
+        parts.append(((v,idx.copy()),tuple(c),metal,rough))
+    a=np.concatenate([p[0][0][:,:3] for p in parts]);lo=a.min(0);hi=a.max(0);center=(lo+hi)*.5
+    # A uniform camera-framing enlargement preserves physical panel/body ratios.
+    # Bounding sphere, rather than frontal extent, guarantees every yaw fits.
+    target=96. if key in DARK_LIFT else 76.
+    scale=target/(2*np.linalg.norm(a-center,axis=1).max())
+    for (v,idx),c,m,r in parts:v[:,:3]=(v[:,:3]-center)*scale
+    return parts
+
+def geometry(spec,color,base_parts=None):
+    if spec.key not in COLORS:return base_parts
+    return _parts(spec.key)
--- before/src/spice_husks47.py
+++ after/src/spice_husks47.py
@@ -0,0 +1,37 @@
+"""Split Sichuan pepper pericarps with visible shells and dark seeds."""
+import math
+import numpy as np
+from decade_botanical_b02_46 import _Builder
+from decade_botanical_b06_46 import C,place
+
+COLORS={'sichuan_pepper':'#9E5237'}
+FEATURES={'sichuan_pepper':'붉은 갈색의 두 갈래 과피가 벌어져 안쪽 면과 검은 씨가 보이는 화자오'}
+
+def half_husk(b):
+    profile=[(.4,-5),(4,-4),(7,0),(7,4),(5.6,3),(3.5,-1),(.4,-3),(.4,-5)]
+    angles=np.linspace(0,math.pi,22)
+    for j,(p,q) in enumerate(zip(profile[:-1],profile[1:])):
+        pts=[];indices=[]
+        for radius,y in (p,q):pts.extend((radius*math.cos(t),y,radius*math.sin(t)) for t in angles)
+        n=len(angles)
+        for k in range(n-1):indices.extend((k,k+1,n+k,k+1,n+k+1,n+k))
+        b.mesh(pts,indices,C('A25B3B') if j<3 else C('C19463'))
+
+def geometry(spec,color,base_parts=None):
+    if spec.key!='sichuan_pepper':return base_parts
+    b=_Builder(C('9E5237'))
+    for j,(x,y,z) in enumerate(((-14,14,0),(14,-5,3),(-12,-19,-2))):
+        cluster=_Builder(C('9E5237'))
+        for side in (-1,1):
+            valve=_Builder(C('9E5237'));half_husk(valve)
+            place(cluster,valve,(0,0,side*1.6),(side*.38,0 if side==1 else math.pi,0))
+        cluster.ball((1,4,0),(3.4,3.8,3.5),C('28292A'))
+        cluster.ball((-.4,6,2.5),(.6,.5,.3),C('B6A893'))
+        cluster.tube([(0,-4,0),(-2,-8,0)],.7,C('7A5B40'))
+        place(b,cluster,(x,y,z),(.82,.13,j*.5-.3))
+    b.ball((9,19,3),(3,3.3,3),C('2A2A29'))
+    parts=b.finish(.12);xyz=np.concatenate([v[:,:3] for (v,_),*rest in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo)
+    result=[]
+    for (v,ix),c,m,r in parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),c,m,.36))
+    return result
--- before/src/startup_overlay48.py
+++ after/src/startup_overlay48.py
@@ -0,0 +1,140 @@
+"""App-owned startup indicator, animated independently of GUI construction."""
+import json,os,sys,tempfile,time,subprocess,math
+from pathlib import Path
+from PySide6.QtCore import Qt,QTimer,QRectF,QPropertyAnimation,QEasingCurve,Signal
+from PySide6.QtGui import QPainter,QColor,QLinearGradient,QFont
+from PySide6.QtWidgets import QApplication,QWidget,QVBoxLayout,QHBoxLayout,QLabel
+from typography import app_font
+from motion_widgets48 import MotionLogo
+from theme import colors,apply_theme,set_ui_style
+from motion_timing48 import frame_interval
+
+class LoadingBar(QWidget):
+    def __init__(self,parent=None):
+        super().__init__(parent);self.setFixedHeight(12);self.started=time.monotonic()
+        self.complete=False;self.reduced=False;self.paint_count=0
+    def paintEvent(self,event):
+        self.paint_count+=1
+        p=QPainter(self)
+        try:
+            p.setRenderHint(QPainter.RenderHint.Antialiasing);p.setPen(Qt.PenStyle.NoPen)
+            rect=QRectF(self.rect());p.setBrush(QColor(colors()['track']));p.drawRoundedRect(rect,6,6)
+            if self.complete:segment=rect
+            elif self.reduced:return
+            else:
+                phase=(time.monotonic()-self.started)%2.4/2.4
+                eased=.5-.5*math.cos(phase*2*math.pi)
+                segment=QRectF(eased*self.width()*.65,0,self.width()*.35,self.height())
+            gradient=QLinearGradient(segment.topLeft(),segment.topRight())
+            gradient.setColorAt(0,QColor(colors()['accent']).darker(130));gradient.setColorAt(1,QColor(colors()['accent']).lighter(135))
+            p.setBrush(gradient);p.drawRoundedRect(segment,6,6)
+        finally:p.end()
+
+class StartupOverlay(QWidget):
+    finished=Signal()
+    def __init__(self,state_path=None,parent=None):
+        super().__init__(parent,Qt.WindowType.Tool|Qt.WindowType.FramelessWindowHint|Qt.WindowType.WindowStaysOnTopHint)
+        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
+        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
+        self.setFixedWidth(380);self.path=Path(state_path) if state_path else None
+        self.last_poll=0.;self.finishing=False
+        box=QVBoxLayout(self);box.setContentsMargins(24,20,24,22);box.setSpacing(12)
+        heading=QHBoxLayout();heading.setSpacing(14);self.logo=MotionLogo(56);heading.addWidget(self.logo)
+        text=QVBoxLayout();brand=QLabel('Codex Orbit');brand.setFont(app_font(21,QFont.Weight.Bold));text.addWidget(brand)
+        self.status=QLabel();self.status.setWordWrap(True);self.status.setFont(app_font(15,QFont.Weight.Bold));text.addWidget(self.status)
+        set_ui_style(brand,'font-size:22px;font-weight:700;background:transparent;')
+        set_ui_style(self.status,'font-size:17px;font-weight:700;background:transparent;')
+        heading.addLayout(text,1);box.addLayout(heading);self.bar=LoadingBar();box.addWidget(self.bar)
+        self.timer=QTimer(self);self.timer.setTimerType(Qt.TimerType.PreciseTimer);self.timer.setInterval(frame_interval('balanced'));self.timer.timeout.connect(self.tick)
+        self.fade=QPropertyAnimation(self,b'windowOpacity',self);self.fade.setDuration(420)
+        self.fade.setEasingCurve(QEasingCurve.Type.InOutCubic);self.fade.finished.connect(self.close)
+    def paintEvent(self,event):
+        p=QPainter(self)
+        try:
+            p.setRenderHint(QPainter.RenderHint.Antialiasing)
+            gradient=QLinearGradient(0,0,self.width(),self.height())
+            gradient.setColorAt(0,QColor(colors()['raised']));gradient.setColorAt(1,QColor(colors()['bg']))
+            p.setBrush(gradient);p.setPen(QColor(colors()['border']))
+            p.drawRoundedRect(QRectF(self.rect()).adjusted(1,1,-1,-1),18,18)
+        finally:p.end()
+    def place(self,available):
+        self.adjustSize();self.move(available.right()-self.width()-18,available.bottom()-self.height()-18)
+    def apply_state(self,value):
+        if not isinstance(value,dict):return
+        self.status.setText(str(value.get('label',''))[:200])
+        reduced=bool(value.get('reduced_motion'));self.logo.set_reduced_motion(reduced);self.bar.reduced=reduced
+        quality=value.get('quality','balanced');self.logo.set_quality(quality)
+        interval=150 if reduced else frame_interval(quality)
+        if self.timer.interval()!=interval:self.timer.setInterval(interval)
+        if value.get('done') and not self.finishing:
+            self.finishing=True;self.bar.complete=True
+            if reduced:self.close()
+            else:self.fade.setStartValue(1.);self.fade.setEndValue(0.);self.fade.start()
+    def tick(self):
+        self.bar.update()
+        if self.path and time.monotonic()-self.last_poll>.15:
+            self.last_poll=time.monotonic()
+            try:self.apply_state(json.loads(self.path.read_bytes()))
+            except (OSError,ValueError):pass
+    def showEvent(self,event):super().showEvent(event);self.timer.start()
+    def closeEvent(self,event):
+        self.timer.stop();self.logo.timer.stop();super().closeEvent(event);self.finished.emit()
+
+class StartupSession:
+    def __init__(self,directory,label,theme='system',reduced=False,probe_output=None,quality='balanced'):
+        from windows_job import WindowsJob
+        self.temp=tempfile.TemporaryDirectory(prefix='startup-',dir=directory)
+        self.path=Path(self.temp.name)/'state.json';self.reduced=reduced;self.quality=quality;self.job=None;self.process=None
+        self.stage(label)
+        command=([sys.executable] if getattr(sys,'frozen',False) else
+            [sys.executable,'-B','-X','utf8',str(Path(__file__).resolve())])
+        command+=['--startup-overlay48',str(self.path),'--theme',theme]
+        if probe_output:command+=['--probe-output',str(probe_output)]
+        try:
+            self.job=WindowsJob(tracking_seconds=600)
+            self.process=self.job.start(command,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,
+                creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
+        except Exception:self.close();raise
+    def stage(self,label,done=False):
+        candidate=self.path.with_suffix('.tmp')
+        candidate.write_text(json.dumps({'label':label,'done':done,'reduced_motion':self.reduced,'quality':self.quality},ensure_ascii=False),encoding='utf8')
+        for attempt in range(4):
+            try:candidate.replace(self.path);break
+            except PermissionError:
+                if attempt==3:raise
+                time.sleep(.01*(attempt+1))
+    def finish(self):
+        self.stage('',True)
+        if self.process:
+            try:self.process.wait(timeout=3.)
+            except subprocess.TimeoutExpired:pass
+        self.close()
+    def close(self):
+        try:
+            if self.job:self.job.close();self.job=None
+        finally:self.temp.cleanup()
+
+def run_overlay(argv=None):
+    import argparse
+    parser=argparse.ArgumentParser();parser.add_argument('--startup-overlay48',type=Path,required=True)
+    parser.add_argument('--theme',default='system');parser.add_argument('--probe-output',type=Path);args=parser.parse_args(argv)
+    try:
+        if json.loads(args.startup_overlay48.read_bytes()).get('done'):return 0
+    except (OSError,ValueError):pass
+    app=QApplication.instance() or QApplication([]);app.setQuitOnLastWindowClosed(True)
+    apply_theme(args.theme);app.setFont(app_font())
+    overlay=StartupOverlay(args.startup_overlay48);overlay.tick()
+    overlay.finished.connect(app.quit)
+    overlay.place(app.primaryScreen().availableGeometry());overlay.show()
+    if args.probe_output:
+        probe_timer=QTimer(overlay);probe_timer.setInterval(100)
+        def report():
+            candidate=args.probe_output.with_suffix('.tmp')
+            candidate.write_text(json.dumps({'pid':os.getpid(),'paint_count':overlay.bar.paint_count,
+                'finishing':overlay.finishing,'monotonic':time.monotonic()}),encoding='utf8')
+            try:candidate.replace(args.probe_output)
+            except PermissionError:pass
+        probe_timer.timeout.connect(report);probe_timer.start()
+    return app.exec()
+
+if __name__=='__main__':sys.exit(run_overlay())
--- before/src/string_instruments46.py
+++ after/src/string_instruments46.py
@@ -0,0 +1,101 @@
+"""기존 현악기의 같은 두 원 몸통을 굴곡진 공명통·현·활·옆면으로 교체합니다."""
+import math
+import numpy as np
+from types import MappingProxyType
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+from paleo_visual46 import rgb
+from leaf_scenes46 import _outline
+PALETTES={
+ 'violin':('A14B28','E7AD58'),'viola':('87526A','D49A7F'),
+ 'cello':('BA7833','E6BF79'),'bass':('745943','C5A573'),
+ 'guitar':('D7AF63','805031'),'ukulele':('32948F','C3C99A'),
+ 'mandolin':('A95436','E3AC6C'),'lute':('CC9C53','805A37')}
+COLORS=MappingProxyType({k:'#'+v[0] for k,v in PALETTES.items()})
+
+def _body(b,c,a,w,h,depth,kind):
+    if kind=='bowed':points=[(-.2,-1),(-.65,-.96),(-.98,-.72),(-1,-.43),(-.83,-.24),(-.48,-.12),(-.5,.15),(-.84,.34),(-.83,.65),(-.55,.91),(0,1),(.55,.91),(.83,.65),(.84,.34),(.5,.15),(.48,-.12),(.83,-.24),(1,-.43),(.98,-.72),(.65,-.96),(.2,-1)]
+    elif kind=='guitar':points=[(0,-1),(-.68,-.96),(-1,-.7),(-.98,-.4),(-.56,-.1),(-.68,.23),(-.77,.51),(-.55,.83),(-.18,1),(.2,.98),(.42,.47),(.70,.55),(.77,.19),(.53,-.1),(.99,-.47),(.93,-.74),(.63,-.96)]
+    else:points=[(math.sin(t)*(1-.3*max(0,math.cos(t))),math.cos(t)) for t in np.linspace(0,math.tau,65)[:-1]]
+    contour=[(x*w,y*h) for x,y in points];_outline(b,contour,(0,0,0),c,a,depth*.45,depth)
+    b.tube([(x*w,y*h,depth*.12) for x,y in points]+[(points[0][0]*w,points[0][1]*h,depth*.12)],.45,a)
+    for offset in (-.52,-.25,.24,.52):
+        b.tube([(offset*w+math.sin(y*.2)*.35,y,depth*(1-(y/h)**2)*.7+.2) for y in np.linspace(-h*.78,h*.78,35)],.10,a)
+
+def _neck(b,c,a,start,length,width,pegs=4,back=False):
+    y,z=start;b.box((0,y+length/2,z),(width,length,2),c)
+    if back:return
+    b.box((0,y+length/2,z+1.25),(width*.8,length,1.2),rgb('2B282C'))
+    b.ball((0,y+length+4,z),(width*.8,5,3),c)
+    for j in range(pegs):
+        s=(-1)**j;yy=y+length-3+j*2.4
+        b.tube([(0,yy,z),(s*(width+3),yy,z)],.5,rgb('B9B29D'))
+        b.ball((s*(width+3),yy,z),(1.4,.8,1.2),a)
+
+def _strings(b,y0,y1,z,n=4,width=3):
+    for j in range(n):
+        x=(j-(n-1)/2)*width/max(1,n-1)
+        b.tube([(x,y0,z),(x,0,z+1.2),(x,y1,z)],.14 if n>4 else .21,rgb('D9D4BD'))
+
+def _fholes(b,x,y,z,c):
+    for s in (-1,1):
+        pts=[(s*(x+1),y+6,z),(s*(x-1),y+4,z),(s*(x+1),y-2,z),(s*(x-1),y-6,z)]
+        b.tube(pts,.55,c)
+        b.ball(pts[0],(1,.8,.35),c);b.ball(pts[-1],(1,.8,.35),c)
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key;c,a=map(rgb,PALETTES[k]);dark=rgb('27272B');b=_Builder(c)
+    if k in {'violin','viola','cello','bass'}:
+        w,h,depth,neck={'violin':(13,20,3.2,26),'viola':(16,23,4.8,20),'cello':(17,28,5,32),'bass':(19,27,7,43)}[k]
+        _body(b,c,a,w,h,depth,'bowed');_neck(b,c,a,(h-2,depth*.25),neck,3.5,4)
+        b.box((0,-h*.63,depth+1),(4,h*.5,1),dark)
+        b.box((0,-1,depth+2),(w*.58,1.4,1.3),a)
+        _fholes(b,w*.47,1,depth*.8+.7,dark)
+        _strings(b,-h*.82,h+neck-2,depth+2.7,4,3.4)
+        if k in {'cello','bass'}:b.tube([(0,-h,0),(0,-h-17,0)],.55,rgb('B6C0C4'))
+        else:b.ball((-7,-h*.78,depth*.9),(7,3,2),dark)
+        # Each instrument is presented through a different scale and bow relation.
+        if k=='violin':
+            b.tube([(-25,-26,7),(24,37,7)],.6,rgb('805A36'));b.tube([(-23,-24,6),(25,36,6)],.24,rgb('E4D8B6'))
+        elif k=='viola':
+            b.tube([(-29,0,10),(27,0,10)],.8,rgb('916A47'));b.tube([(-27,-1.4,9),(26,-1.4,9)],.3,rgb('E4D8B6'))
+        elif k=='cello':
+            b.tube([(-28,-28,8),(-22,42,8)],.65,rgb('835734'))
+            b.tube([(-26.5,-26,7),(-20.5,41,7)],.28,rgb('E4D8B6'))
+        else:
+            for j in range(8):
+                t=j*math.tau/8;b.tube([(4*math.cos(t),h+neck+2+4*math.sin(t),2),(2*math.cos(t),h+neck+2+2*math.sin(t),3)],.5,a)
+    elif k in {'guitar','ukulele'}:
+        w,h,depth,neck=(18,26,4.5,35) if k=='guitar' else (16,19,5,22)
+        _body(b,c,a,w,h,depth,'guitar' if k=='guitar' else 'pear')
+        _neck(b,c,a,(h-3,1),neck,4.2,6 if k=='guitar' else 4)
+        b.ball((0,h*.15,depth+.3),(6,6,.5),dark)
+        b.ring((0,h*.15,depth+.8),6.8,.45,a,axis='z')
+        b.box((0,-h*.53,depth+1),(12,3,2),rgb('644434'))
+        _strings(b,-h*.56,h+neck-4,depth+2,6 if k=='guitar' else 4,5)
+        for j in range(10):b.tube([(-1.7,h+j*neck/12,3),(1.7,h+j*neck/12,3)],.16,rgb('C9C2AB'))
+        if k=='guitar':
+            b.mesh([(6,4,5),(13,4,4),(9,-10,5),(5,-8,5)],(0,1,2,0,2,3),rgb('71412F'))
+        else:
+            b.tube([(-14,-8,0),(-25,-1,-3),(-18,22,-3),(2,37,-3)],1.2,a)
+    elif k=='mandolin':
+        _body(b,c,a,17,23,6,'pear');_neck(b,c,a,(20,1),30,3.5,8)
+        _fholes(b,8,0,5.8,dark);b.box((0,-4,7),(12,1.5,1.5),a)
+        _strings(b,-18,46,8,8,4.4)
+        b.box((0,-20,7),(7,4,1.2),rgb('B7B9A6'))
+        b.tube([(-16,-10,-2),(-22,11,-1),(-13,25,0)],.8,a)
+    else:
+        # Deep, ribbed pear-shaped bowl is shown from its back instead of another front guitar.
+        b.ball((0,0,0),(20,28,15),c);b.box((0,34,0),(5,32,3),a)
+        b.box((0,53,-5),(5,16,3),c,angle=.35)
+        for j in range(11):
+            t=-1.35+j*.27
+            b.tube([(20*math.sin(t)*math.sin(u),28*math.cos(u),15*math.cos(t)*math.sin(u)) for u in np.linspace(.12,math.pi-.12,55)],.45,a)
+        for j in range(6):b.ball(((-1)**j*4,49+j*2,-5),(1.7,.8,1.2),dark)
+    poses={'violin':(.18,-.2,-.48),'viola':(.3,.6,.25),'cello':(.13,-.4,.05),'bass':(.35,-.1,-.4),
+           'guitar':(.3,-.25,-.25),'ukulele':(.2,.15,.65),'mandolin':(.1,-.4,.3),'lute':(.15,.45,-.3)}
+    parts=_copy_pose(b.finish(),poses[k]);pts=np.concatenate([v[:,:3] for (v,i),t,m,r in parts]);lo=pts.min(0);hi=pts.max(0);mid=(lo+hi)/2;s=66/max(hi-lo)
+    out=[]
+    for (v,i),t,m,r in parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-mid)*s;out.append(((v,i),t,m,.5))
+    return out
--- before/src/subject_names46.py
+++ after/src/subject_names46.py
@@ -0,0 +1,28 @@
+"""Reviewed Korean display names; source identifiers and material identities stay stable."""
+NAMES = {
+ 'chess_knight':'체스 나이트','chess_rook':'체스 룩','chess_bishop':'체스 비숍',
+ 'chess_queen':'체스 퀸','chess_king':'체스 킹','chess_pawn':'체스 폰',
+ 'domino':'도미노 패','rubiks_cube':'루빅스 큐브','backgammon_board':'백개먼 판',
+ 'mancala_board':'만칼라 판','mahjong_tile':'마작 패','playing_card':'트럼프 카드',
+ 'dice_cup':'주사위 컵','dice_tower':'다이스 타워','jigsaw_piece':'직소 퍼즐 조각',
+ 'soma_cube':'소마 큐브','pentomino':'펜토미노 퍼즐','chinese_checkers_board':'차이니스 체커 판',
+ 'connect_four':'사목 게임판','tower_blocks':'젠가 블록 탑','jacobs_ladder':'매직 블록 사다리',
+ 'marble_run':'구슬 미로','pinball_machine':'핀볼 머신','foosball_table':'푸스볼 테이블',
+ 'air_hockey_table':'에어 하키 테이블','billiard_table':'당구대',
+ 'telescope':'천체 망원경','balance_scale':'양팔 저울','erlenmeyer_flask':'삼각 플라스크',
+ 'round_bottom_flask':'둥근바닥 플라스크','graduated_cylinder':'메스 실린더',
+ 'test_tube_rack':'시험관대','retort_stand':'실험용 스탠드','bunsen_burner':'분젠 버너',
+ 'petri_dish':'페트리 접시','distillation_apparatus':'증류 장치','volumetric_flask':'메스 플라스크',
+ 'separatory_funnel':'분별 깔때기','wash_bottle':'실험용 세척병','buchner_funnel':'부흐너 깔때기',
+ 'kipp_apparatus':'키프 장치','reagent_bottle':'시약병','laboratory_spatula':'실험용 스패출러',
+ 'crucible_tongs':'도가니 집게','muffle_furnace':'머플 가열로',
+ 'compass_drawing':'제도용 컴퍼스','rubber_stamp':'고무 도장','ink_bottle':'잉크병',
+ 'door_knob':'문손잡이','door_hinge':'문 경첩','safety_pin':'옷핀',
+ 'hole_punch':'종이 펀치','adhesive_tape_dispenser':'테이프 커터',
+ 'tennis_racket':'테니스 라켓','badminton_racket':'배드민턴 라켓',
+ 'baseball_glove':'야구 글러브','baseball_bat':'야구 배트','bowling_pin':'볼링 핀',
+ 'dromedary':'단봉낙타','camel':'쌍봉낙타',
+}
+
+def display_name(key, fallback):
+    return NAMES.get(key, ' '.join(fallback.split()))
--- before/src/survey_functional_sections46.py
+++ after/src/survey_functional_sections46.py
@@ -0,0 +1,31 @@
+"""Expose a geophone section and align the tribrach's actual supporting feet."""
+import math
+import numpy as np
+import decade_objects_b11_46 as B
+from decade_objects_b08_46 import _command,_pose,_linear,_face
+from decade_objects_b02_46 import _Builder
+from waterworks_cutaways46 import sector
+KEYS={'survey_tribrach','geophone_sensor','automatic_optical_level'}
+COLORS={k:B.COLORS[k] for k in KEYS}
+def geometry(spec,color,base_parts=None):
+    n,t,a,s,m,pose,feature,recipe=B.DATA[spec.key];b=_Builder(_linear(a))
+    b.colors.update(a=_linear(a),s=_linear(s),m=_linear(m),d=_linear('25343B'),w=_linear('E5E1C9'),r=_linear('C05C43'),g=_linear('D3B164'),b=_linear('70A7B4'),v=_linear('6D9D84'),t=_linear('78563F'))
+    if spec.key=='survey_tribrach':
+        outline=[(-31,-18),(31,-18),(0,34)]
+        _face(b,[(x,4,z) for x,z in outline],'a')
+        _face(b,[(x,-3,z) for x,z in reversed(outline)],'a')
+        for j in range(3):
+            x,z=outline[j];u,v=outline[(j+1)%3]
+            _face(b,[(x,-3,z),(x,4,z),(u,4,v),(u,-3,v)],'s')
+        _command(b,'PIPE 0,8,0 y 9 13 8 m')
+        for x,z in [(-23,-12),(23,-12),(0,24)]:
+            b.C((x,-9,z),7,7,'s');b.R((x,-18,z),(x,-7,z),2,'m');b.C((x,-20,z),6,3,'m')
+        b.B((21,5,0),(12,6,6),'s');b.E((-9,6,9),(4,1.4,4),'b')
+    else:
+        for index,command in enumerate(recipe.split(';')):
+            if spec.key=='geophone_sensor' and index==0:
+                sector(b,[(16,-14),(19,-14),(19,28),(16,28),(16,-14)],'a');continue
+            _command(b,command.strip())
+        if spec.key=='automatic_optical_level':b.E((0,7,30.5),(8.8,8.8,.7),'b')
+    _pose(b,0,*pose)
+    return [(mesh,c,.72 if tuple(c)==b.colors['m'] else .02,.26 if tuple(c)==b.colors['m'] else .65) for mesh,c,_,__ in b.parts]
--- before/src/theme.py
+++ after/src/theme.py
@@ -7,7 +7,7 @@
 
 
 STYLE = '''
-QWidget {background:#f3faf7;color:#193c36;font-family:"NanumGothic";font-weight:700;font-size:13px;}
+QWidget {background:#f3faf7;color:#193c36;font-family:"NanumGothic";font-weight:400;font-size:13px;}
 QDialog {background:#f3faf7;}
 QFrame#usagePanel {background:qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 #e4f5ed,stop:0.55 #f6fffb,stop:1 #ffffff);border:1px solid #c2dbd0;border-radius:8px;}
 QLabel {background:transparent;border:none;}
@@ -15,9 +15,9 @@
 QLabel#currentTask {font-size:23px;color:#143e30;}
 QPushButton:checked {background:#cbf0dd;border-color:#269b6c;color:#114a32;}
 QFrame#eventCard {background:#ffffff;border:1px solid #d0e5db;border-radius:8px;}
-QLineEdit,QPlainTextEdit,QTreeView,QComboBox {background:#ffffff;border:1px solid #c1d9cf;border-radius:8px;padding:10px;selection-background-color:#caeddc;selection-color:#ffffff;}
+QLineEdit,QPlainTextEdit,QTextEdit,QTreeView,QComboBox {background:#ffffff;border:1px solid #c1d9cf;border-radius:8px;padding:10px;selection-background-color:#caeddc;selection-color:#ffffff;}
 QLineEdit,QComboBox {min-height:22px;}
-QLineEdit:focus,QPlainTextEdit:focus,QComboBox:focus {border:1px solid #9bdbc9;}
+QLineEdit:focus,QPlainTextEdit:focus,QTextEdit:focus,QComboBox:focus {border:1px solid #9bdbc9;}
 QTreeView::item {min-height:24px;padding:3px;}
 QListWidget {background:#ffffff;border:1px solid #d0e5db;border-radius:14px;padding:10px;outline:0;}
 QListWidget::item {padding:17px 12px;border-bottom:1px solid #e3eee9;border-radius:10px;color:#45675b;}
@@ -240,6 +240,12 @@
     QComboBox:focus {border:1px solid FOCUS;}
     QComboBox::drop-down {subcontrol-origin:padding;subcontrol-position:top right;width:28px;border:0;background:transparent;}
     QComboBox::down-arrow {image:none;width:0;height:0;}
+    QSpinBox#orbitSpinBox {background:SURFACE;color:TEXT;border:1px solid BORDER;border-radius:8px;padding:8px 36px 8px 12px;min-height:24px;}
+    QSpinBox#orbitSpinBox:focus {border:1px solid FOCUS;}
+    QSpinBox#orbitSpinBox QLineEdit {background:transparent;border:0;border-radius:0;padding:0;min-height:0;}
+    QSpinBox#orbitSpinBox::up-button {subcontrol-origin:border;subcontrol-position:top right;width:32px;border:0;background:transparent;}
+    QSpinBox#orbitSpinBox::down-button {subcontrol-origin:border;subcontrol-position:bottom right;width:32px;border:0;background:transparent;}
+    QSpinBox#orbitSpinBox::up-arrow,QSpinBox#orbitSpinBox::down-arrow {image:none;width:0;height:0;}
     QComboBox QAbstractItemView {background:SURFACE;color:TEXT;border:1px solid BORDER;outline:0;selection-background-color:SELECTED;selection-color:TEXT;padding:4px;}
     QComboBox QAbstractItemView::item {min-height:28px;padding:5px 10px;}
     QFrame#controlsBar,QFrame#observationCard,QFrame#replayBar {background:SURFACE;border:1px solid BORDER;border-radius:8px;}
@@ -272,7 +278,7 @@
     QWidget:disabled {color:MUTED;}
     QPushButton:disabled,QToolButton:disabled {background:RAISED;color:MUTED;border:1px solid BORDER;}
     QMenu::item:disabled {color:MUTED;}
-    QLineEdit:disabled,QPlainTextEdit:disabled,QComboBox:disabled {background:RAISED;color:MUTED;}
+    QLineEdit:disabled,QPlainTextEdit:disabled,QTextEdit:disabled,QComboBox:disabled {background:RAISED;color:MUTED;}
     QPushButton:pressed,QToolButton:pressed {background:SELECTED;color:TEXT;}
     QPushButton:checked,QToolButton:checked {background:SELECTED;color:TEXT;border:1px solid FOCUS;}
     QToolTip {background:SURFACE;color:TEXT;border:1px solid BORDER;}
@@ -293,7 +299,20 @@
               'QFrame#navigationSurface QPushButton {padding:0 12px;min-height:44px;border-radius:10px;}'
               'QTabBar::tab {padding:12px 16px;}'
               'QListWidget::item {padding:12px;border-radius:10px;}')
-    return style
+    style += '''
+    QFrame#windowHeader {background:qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 #192D42,stop:1 #242D4C);border:1px solid #405064;border-radius:14px;}
+    QFrame#windowHeader QWidget {background:transparent;color:#E5EDF6;}
+    QFrame#windowHeader QPushButton#windowControl,QFrame#windowHeader QPushButton#windowClose {min-width:38px;max-width:38px;min-height:36px;max-height:36px;padding:0;border:1px solid transparent;background:transparent;border-radius:8px;}
+    QFrame#windowHeader QPushButton#windowControl:hover {background:rgba(255,255,255,24);border-color:#7993B1;}
+    QFrame#windowHeader QPushButton#windowClose:hover {background:#A52E42;border-color:#D56C7B;}
+    QFrame#windowHeader QPushButton#windowControl:focus,QFrame#windowHeader QPushButton#windowClose:focus {border:2px solid #8AD1E2;}
+    QSizeGrip#windowSizeGrip {background:transparent;}
+    '''
+    style += ('QDialog QListWidget#historyList {border:0;background:'+c['surface']+';padding:6px;}'
+              'QDialog QFrame#eventCard {border:0;background:'+c['surface']+';}'
+              'QDialog QFrame#usagePanel {border:1px solid '+c['border']+';}')
+    from internal_finish48 import main_window_style
+    return style + main_window_style(c)
 
 
 def _apply_colors(scheme=None):
@@ -312,6 +331,10 @@
     for widget in app.allWidgets():
         original=widget.property('orbit_style_source')
         if original is not None:set_ui_style(widget,original)
+        navigation_kind=widget.property('orbit_navigation_kind48')
+        if navigation_kind:
+            from motion_widgets48 import navigation_icon
+            widget.setIcon(navigation_icon(navigation_kind,c['accent']))
         widget.update()
 
 
--- before/src/topic_fit_followup47.py
+++ after/src/topic_fit_followup47.py
@@ -0,0 +1,41 @@
+"""Readable renderings for the two evidence-backed topic replacements."""
+import numpy as np
+from decade_botanical_b02_46 import _Builder
+from decade_botanical_b06_46 import C,place
+import botanical_b07_readable46 as epiphytes
+
+COLORS={'braised_sea_cucumber':'#745037','clusia_rosea':'#418C57'}
+FEATURES={
+    'braised_sea_cucumber':'광택 있는 길쭉한 해삼과 작은 돌기·갈색 소스·대파가 낮은 흰 접시에 담긴 해삼 조림',
+    'clusia_rosea':'굵은 잎이 마주 달린 클루시아가 나무 가지에 붙어 자라며 아래로 굵은 기근을 내리는 반착생 단계'}
+
+def normalize(parts):
+    xyz=np.concatenate([v[:,:3] for (v,_),*rest in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo)
+    result=[]
+    for (v,ix),color,metal,rough in parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),color,metal,rough))
+    return result
+
+def geometry(spec,color,base_parts=None):
+    if spec.key=='clusia_rosea':
+        parts=epiphytes.geometry(spec,C('418C57'),base_parts)
+        support=_Builder(C('80634A'))
+        support.tube([(-9,-32,-9),(-6,-10,-9),(-3,8,-8)],3.8,C('80634A'))
+        support.tube([(-28,-10,-8),(-6,-3,-8),(24,7,-8)],3,C('997453'))
+        support.tube([(-6,-4,-5),(1,-2,-4),(11,1,-5)],.55,C('B18B61'))
+        return normalize(parts+support.finish(.45))
+    if spec.key!='braised_sea_cucumber':return base_parts
+    b=_Builder(C('745037'))
+    b.profile([(0,-15),(27,-15),(34,-11),(36,-8),(36,-6),(33,-6),(28,-10),(0,-10)],color=C('D6D8C8'))
+    b.ball((0,-8.9,0),(28,.7,23),C('533B27'))
+    for j in range(2):
+        q=_Builder(C('745037'));body=C('795035') if j==0 else C('68432F')
+        q.ball((0,0,0),(23,4.6,6),body)
+        for x in (-17,-12,-7,-2,3,8,13,18):
+            for side in (-1,1):q.profile([(0,0),(1.2,0),(.65,1.6),(0,2.6)],(x,3.8,side*2.5),body)
+        q.tube([(-17,3.9,-1),(-8,4.5,-1),(1,4.6,-1),(11,4.2,-1)],.55,C('B18A56'))
+        place(b,q,(-2,-3.5,-10 if j==0 else 9),(0,.18 if j==0 else -.15,0))
+    for x,z in ((-21,-15),(-13,18),(17,14)):
+        b.tube([(x,-7,z),(x+3,-5,z+7)],1.9,C('D5D8B4'))
+        b.tube([(x+3,-5,z+7),(x+6,-3,z+16)],2.1,C('608543'))
+    return normalize(b.finish(.25))
--- before/src/typography.py
+++ after/src/typography.py
@@ -4,10 +4,13 @@
 from PySide6.QtGui import QFont,QFontDatabase
 
 _family = None
+_fallbacks = []
+FONT_FILES=('NotoSans.ttf','NotoSansArabic.ttf','NotoSansDevanagari.ttf','NotoSansThai.ttf',
+            'NotoSansJP.ttf','NotoSansSC.ttf','NotoSansTC.ttf')
 
 def register_fonts():
     """필수 파일이나 Qt 등록 실패를 숨기지 않고 시작 오류로 전달합니다."""
-    global _family
+    global _family,_fallbacks
     if _family is None:
         root=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets'
         for style in ('Regular','Medium','SemiBold'):
@@ -16,21 +19,37 @@
             identity=QFontDatabase.addApplicationFont(str(path))
             if identity<0 or 'SUIT' not in QFontDatabase.applicationFontFamilies(identity):
                 raise RuntimeError('필수 SUIT 글꼴 등록 실패: '+str(path))
-        path=root/'NanumGothic-Bold.ttf'
-        identity=QFontDatabase.addApplicationFont(str(path))
-        families=QFontDatabase.applicationFontFamilies(identity) if identity>=0 else []
-        if not families:raise RuntimeError('필수 나눔고딕 글꼴 등록 실패: '+str(path))
-        # 일반 한글은 나눔고딕을 유지하고 컬러 기호는 Windows 이모지 글꼴로 분리합니다.
+        families=[]
+        for filename in ('NanumGothic-Regular.ttf','NanumGothic-Bold.ttf'):
+            path=root/filename
+            identity=QFontDatabase.addApplicationFont(str(path))
+            found=QFontDatabase.applicationFontFamilies(identity) if identity>=0 else []
+            if not found:raise RuntimeError('필수 나눔고딕 글꼴 등록 실패: '+str(path))
+            families=found
+        fallbacks=[]
+        for filename in FONT_FILES:
+            path=root/'fonts'/filename
+            identity=QFontDatabase.addApplicationFont(str(path))
+            found=QFontDatabase.applicationFontFamilies(identity) if identity>=0 else []
+            if not found:raise RuntimeError('Required bundled font could not be loaded: '+str(path))
+            fallbacks.append(found[0])
+        _fallbacks=fallbacks
+        # General text has bundled fallback fonts; emoji stays on its own path.
         available=set(QFontDatabase.families())
         emoji=[name for name in ('Segoe UI Emoji','Noto Color Emoji','Apple Color Emoji') if name in available]
         if emoji:QFontDatabase.setApplicationEmojiFontFamilies(emoji)
         _family=families[0]
     return _family
 
-def app_font(pixels=None,weight=QFont.Weight.Bold):
+def app_font(pixels=None,weight=QFont.Weight.Normal):
     family=register_fonts()
     font=QFont(family,10,weight)
-    font.setFamilies([family,'Segoe UI Emoji','Segoe UI Symbol'])
+    from i18n import get_language
+    language=get_language()
+    preferred={'ja':'Noto Sans JP','zh-Hans':'Noto Sans SC','zh-Hant':'Noto Sans TC',
+        'ar':'Noto Sans Arabic','hi':'Noto Sans Devanagari','th':'Noto Sans Thai'}.get(language,'Noto Sans')
+    names=([family] if language=='ko' else [preferred,family])+_fallbacks+['Segoe UI Emoji','Segoe UI Symbol']
+    font.setFamilies(list(dict.fromkeys(names)))
     if pixels is not None:font.setPixelSize(pixels)
     font.setStyleStrategy(font.styleStrategy() | QFont.StyleStrategy.NoSubpixelAntialias)
     return font
--- before/src/ui_appearance_smoke35.py
+++ after/src/ui_appearance_smoke35.py
@@ -17,9 +17,15 @@
     original_config = normalize_config(original_values.get('appearance35'))
     saved = c.settings.path.read_bytes()
     button = c.orbit29.appearance_button
+    if not c.orbit29.controls_dialog.isVisible():
+        QTest.mouseClick(c.orbit29.controls_toggle,Qt.MouseButton.LeftButton)
+    assert c.orbit29.controls_dialog.isVisible(), '화면·위젯 설정창이 열리지 않았습니다.'
+    c.orbit29.controls_scroll.ensureWidgetVisible(button)
+    QTest.qWait(30)
     assert button.isVisible() and button.isEnabled()
-    center = c.window.mapFromGlobal(button.mapToGlobal(button.rect().center()))
-    assert c.window.rect().contains(center), '색상 조절 버튼이 창 밖에 있습니다.'
+    owner=button.window()
+    center = owner.mapFromGlobal(button.mapToGlobal(button.rect().center()))
+    assert owner.rect().contains(center), '색상 조절 버튼이 설정창 밖에 있습니다.'
     scale = c.settings.values.get('text_scale', 100)
     opened = []
     failures = []
--- before/src/ui_catalog_sources48.py
+++ after/src/ui_catalog_sources48.py
@@ -0,0 +1,2 @@
+"""Explicit UI source pairs, generated by tools/collect_ui_catalog48.py."""

```
