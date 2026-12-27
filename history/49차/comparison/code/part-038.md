# Full comparison

[Index](README.md) · [Previous](part-037.md) · [Next](part-039.md)

```diff
+wheel_impact_detector|차륜 충격 하중 검지 구간|7398AF|D4B36A|두 주행 레일 아래 늘어선 계측 지지대와 작은 스트레인 센서|RAIL -17,3,0 82 m;RAIL 17,3,0 82 m;B -17,-11,-27 17,8,12 a;B 17,-11,-27 17,8,12 a;B -17,-11,0 17,8,12 a;B 17,-11,0 17,8,12 a;B -17,-11,27 17,8,12 a;B 17,-11,27 17,8,12 a;B 0,-19,-27 65,5,15 s;B 0,-19,0 65,5,15 s;B 0,-19,27 65,5,15 s;B -27,-8,-27 5,5,6 b;B 27,-8,0 5,5,6 b;B -27,-8,27 5,5,6 b;B 38,-15,28 12,15,19 d
+mechanical_interlocking_frame|철도 기계식 연동 레버대|9B7654|72999D|색이 다른 긴 레버와 아래 서로 물리는 잠금 봉·톱니 판|B 0,-29,0 74,7,45 s;LEVERBANK;R -31,-22,-12 31,-22,-12 2 m;R -31,-17,0 31,-17,0 2 m;B 0,-12,-16 63,4,9 m;B -31,-39,0 5,13,37 a;B 31,-39,0 5,13,37 a
+platform_screen_door|승강장 안전문|69A3AE|C8B781|중앙에서 양옆으로 열리는 두 문·큰 창과 위쪽 구동 레일|B -34,0,0 5,71,8 m;B 34,0,0 5,71,8 m;B 0,37,0 73,8,11 a;B 0,-36,0 73,5,11 s;B -16,-15,0 29,31,5 a;B 16,-15,0 29,31,5 a;WINDOWFRAME -16 16 28 30 b;WINDOWFRAME 16 16 28 30 b;R -2,-29,4 -2,31,4 .8 s;R 2,-29,4 2,31,4 .8 s;B -16,2,4 26,3,1 s;B 16,2,4 26,3,1 s;E -24,38,8 2,2,1 r;E 24,38,8 2,2,1 v
+rail_trip_stop|열차 자동 정지 트립 암|BC9A48|6D98A6|레일 옆 구동함 위로 솟은 짧은 접촉 암과 회전축|RAIL 19,-5,0 76 m;B -8,-8,0 33,14,39 a;B -8,0,0 35,4,41 s;R -23,3,0 -4,3,0 4 m;R -17,3,0 -17,26,0 3 a;B -17,29,0 21,8,7 s;B -8,-18,0 43,5,47 m;T -21,-8,-17/-35,-14,-23/-35,-14,-37 1 d
+railway_turntable|철도 회전대|9D7A6A|6B9EA5|원형 피트 가장자리 안에서 회전하는 선로 다리와 양끝 난간|O 0,-8,0 38 3 a xz;C 0,-12,0 37 4 d;B 0,-3,0 24,6,79 s;RAIL -8,5,0 78 m;RAIL 8,5,0 78 m;R -17,0,-35 -17,14,-35 1 m;R -17,14,-35 -17,14,35 1 m;R -17,14,35 -17,0,35 1 m;R 17,0,-35 17,14,-35 1 m;R 17,14,-35 17,14,35 1 m;R 17,14,35 17,0,35 1 m;C 0,-4,0 8 8 m
+rail_transfer_table|철도 횡이동대|6CA193|D2B37A|평행한 횡단 레일 위를 가로로 옮기는 긴 차량 탑재 플랫폼|B 0,-14,0 74,4,71 d;RAILPATH -34,-5,-26/34,-5,-26 m;RAILPATH -34,-5,26/34,-5,26 m;B 9,0,0 29,5,73 a;RAIL 0,8,0 72 m;RAIL 18,8,0 72 m;B 26,8,24 10,19,17 s;R -7,4,-31 -7,18,-31 1 m;R -7,18,-31 -7,18,31 1 m;R -7,18,31 -7,4,31 1 m;O 0,-1,-26 4 1 d yz;O 18,-1,26 4 1 d yz
+steam_rail_water_crane|증기 기관차 급수주|769894|D1B483|높은 회전 급수 관·가로 스파우트와 매달린 유연 급수 호스|R -18,-37,0 -18,25,0 6 a;R -18,25,0 21,25,0 5 a;R 21,25,0 28,18,0 4 a;T 28,18,0/31,7,0/28,-12,0 4 d;O -18,-16,0 10 1.5 s yz;R -18,-16,-10 -18,-16,10 1 m;R -18,-26,0 -18,-26,17 2 m;B -18,-42,0 35,5,31 s;T -18,33,0/0,36,0/19,29,0 1 m
+'''
+DATA={}
+for row in ROWS.strip().splitlines():
+    k,n,a,s,feature,recipe=row.split('|');assert k not in DATA
+    DATA[k]=(n,a,s,feature,recipe)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b15_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
+COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
+SUBJECT_THEMES=MappingProxyType({k:'railway_infrastructure' for k in DATA})
+EVENT_KINDS={}
+SOURCE_INFO={k:{'kind':'authored_structural_interpretation','topic_fit':v[3],
+    'source':'47차 자체 제작 철도 선로·운행 설비 메시','license':'프로젝트 라이선스',
+    'references':['https://www.networkrail.co.uk/our-work/looking-after-the-railway/track/','https://www.voestalpine.com/railway-systems/en/products/turnout-systems/turnouts/','https://www.mobility.siemens.com/global/en/portfolio/rail-infrastructure/components/wayside-components/axle-counting-systems.html','https://www.macton.com/transfer-tables/'],
+    'note':'식별 구조를 표현한 창작 픽셀 모형입니다. 실제 시공 도면·신호 현시표·운영 지침이 아니며 모든 국가의 설비가 같은 외형이라고 주장하지 않습니다.'} for k,v in DATA.items()}
+
+def rail(b,p,length,c):
+    x,y,z=p;b.B((x,y+5,z),(10,4,length),c);b.B((x,y-1,z),(3,9,length),c);b.B((x,y-7,z),(14,3,length),c)
+
+def railpath(b,points,c):
+    for p,q in zip(points[:-1],points[1:]):
+        dx=q[0]-p[0];dz=q[2]-p[2];length=math.hypot(dx,dz);start=len(b.parts)
+        rail(b,(0,0,0),length,c);_pose(b,start,0,0,math.atan2(dx,dz))
+        for mesh,*_ in b.parts[start:]:mesh[0][:,:3]+=(np.array(p)+q)/2
+
+def special(b,command):
+    a=command.split();op=a[0];vec=lambda s:tuple(map(float,s.split(',')))
+    if op=='FROGNOSE':
+        start=len(b.parts);b.P([(-3,-13),(3,-13),(9,31),(-9,31)],11,'a');_pose(b,start,0,math.pi/2,0)
+    elif op=='DIAMOND':
+        for x in (-13,13):
+            centers=sorted(.55*x+offset for offset in (-12,12));cuts=[(-42,centers[0]-3.5),(centers[0]+3.5,centers[1]-3.5),(centers[1]+3.5,42)]
+            for first,last in cuts:railpath(b,[(x,0,first),(x,0,last)],'m')
+        for offset in (-12,12):
+            for first,last in ((-42,-16.5),(-9.5,9.5),(16.5,42)):
+                railpath(b,[(first,0,.55*first+offset),(last,0,.55*last+offset)],'m')
+        for x in (-13,13):
+            for offset in (-12,12):b.B((x,-6,.55*x+offset),(15,4,14),'a')
+    elif op=='RAIL':rail(b,vec(a[1]),float(a[2]),a[3])
+    elif op=='RAILPATH':railpath(b,[vec(x) for x in a[1].split('/')],a[2])
+    elif op=='TIES':
+        x,z,n,width,length=map(float,a[1:])
+        for zz in np.linspace(-length/2,length/2,int(n)):b.B((x,-12,z+zz),(width,5,7),'t')
+    elif op=='BOLTSX':
+        x,y=map(float,a[1:3])
+        for z in map(float,a[3].split('/')):b.E((x,y,z),(2,2.8,2.8),'m')
+    elif op=='INSULATOR':
+        p=vec(a[1]);axis=a[2];length,r=map(float,a[3:5]);c=a[5];start=len(b.parts)
+        b.C((0,0,0),r*.45,length,'m')
+        for yy in np.linspace(-length/2+2,length/2-2,max(3,int(length/5))):b.C((0,yy,0),r,1.6,c)
+        _pose(b,start,math.pi/2 if axis=='x' else 0,math.pi/2 if axis=='z' else 0,0)
+        for mesh,*_ in b.parts[start:]:mesh[0][:,:3]+=p
+    elif op=='WEIGHTS':
+        x,y,z,r,n,step=map(float,a[1:7]);c=a[7]
+        for j in range(int(n)):b.C((x,y+j*step,z),r,step*.7,c)
+    elif op=='LEVERBANK':
+        colors=('r','b','w','d','b','r')
+        for j,x in enumerate(np.linspace(-26,26,6)):
+            zz=-8 if j%2 else 8;b.R((x,-23,0),(x,20,zz),1.6,colors[j]);b.R((x,20,zz),(x,30,zz),2,'d');b.O((x,-21,0),5,1,'m','yz');b.B((x,-10,-15),(5,4,25),'m')
+    elif op=='WINDOWFRAME':
+        x,y,w,h=map(float,a[1:5]);c=a[5];b.B((x,y,0),(w-3,h-3,1.8),c)
+        b.B((x-w/2,y,0),(2,h,5),'m');b.B((x+w/2,y,0),(2,h,5),'m');b.B((x,y-h/2,0),(w,2,5),'m');b.B((x,y+h/2,0),(w,2,5),'m')
+    else:_command(b,command)
+
+POSES={'railway_crossing_frog':(.0,.71,-.3),'insulated_rail_joint':(.07,.40,-.58),
+       'elastic_rail_fastener':(.0,.43,.32),'ribbed_rail_baseplate':(.03,.65,-.27),
+       'track_circuit_bond':(.02,.60,-.5),'catenary_section_insulator':(.12,.39,.35)}
+
+def geometry(spec,color,base_parts=None):
+    n,a,s,feature,recipe=DATA[spec.key];b=_Builder(_linear(a))
+    b.colors.update(a=_linear(a),s=_linear(s),m=_linear('B9C8CB'),d=_linear('29353B'),w=_linear('E5DFCE'),t=_linear('A17D57'),r=_linear('C86C55'),b=_linear('709EB4'),v=_linear('8DB793'),g=_linear('D4B45F'))
+    for command in recipe.split(';'):special(b,command.strip())
+    _pose(b,0,*POSES.get(spec.key,(.04,.43,-.28)))
+    return [(mesh,c,.72 if tuple(c)==b.colors['m'] else .02,.28 if tuple(c)==b.colors['m'] else .65) for mesh,c,_,__ in b.parts]
--- before/src/decade_objects_b16_46.py
+++ after/src/decade_objects_b16_46.py
@@ -0,0 +1,230 @@
+"""Individually authored instruments for weather and atmospheric observations."""
+from types import MappingProxyType
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_objects_b02_46 import _Builder
+from decade_objects_b08_46 import _linear,_pose
+
+ROWS=r'''
+weather_wind_vane|풍향계|C67545|68A3AD|수직 회전축 위 화살촉·넓은 꼬리 날개와 아래 방향 지시 십자
+weather_stevenson_screen|백엽상|93B8B0|D1AB60|네 다리 위 겹지붕·통풍 루버와 안쪽 관측 공간
+weather_radiosonde|라디오존데|D5AC53|538CAB|단열 센서 상자의 가는 안테나·돌출 센서 암과 매다는 고리
+weather_sounding_balloon|기상 관측 기구|CDA0BA|6CA8A0|부풀어 오른 고무 기구 아래 목·현수선과 접힌 낙하산
+weather_ceilometer|레이저 운고계|589B93|CDBF7F|비스듬히 열린 큰 광학 창 두 개와 햇빛 가림 덮개가 있는 하우징
+weather_laser_disdrometer|레이저 강수 입자계|AF7555|72A4B1|마주 보는 송광·수광 헤드 사이 열린 낙하 입자 측정 틈
+weather_visibility_transmissometer|시정 투과계|717FAC|CEAB67|멀리 떨어져 마주 선 두 광학 탑과 긴 광학 기준 거리
+weather_freezing_rain_sensor|착빙 감지기|B1A574|6A8EA3|가느다란 진동 감지봉과 아래 전자부·원뿔형 빗물 흘림부
+weather_electric_field_mill|대기 전기장계|7BA7A5|C99A67|방사형 회전 차폐판 아래 교대로 드러나는 고정 감지 전극
+weather_lightning_direction_finder|낙뢰 방향 탐지기|AB83AC|719E7D|서로 직교한 두 루프 안테나와 수직 전기장 안테나
+weather_sunshine_recorder|캠벨 스토크스 일조계|BD985D|6E9EA8|유리 구체를 둘러싼 곡선 기록지 받침과 기울기 조절 발
+weather_pyranometer|전천 일사계|BD7B68|7196B7|수평 원판의 이중 유리 돔·검은 감지면과 수평 조절 나사
+weather_pyrheliometer|직달 일사계|6F9BA8|C4A969|태양을 향하는 긴 시준관과 작은 조준핀·회전 지지대
+weather_net_radiometer|순복사계|9E83AB|71A994|수평 팔의 위·아래를 보는 장파·단파 감지면 네 개
+weather_all_sky_camera|전천 카메라|629C9C|D0AA6A|위로 열린 어안 렌즈·두꺼운 방수 돔과 둥근 카메라 받침
+weather_sun_photometer|태양 광도계|C09862|718DB3|여러 시준관이 모인 광학 헤드와 두 축 추적 받침
+weather_brewer_spectrophotometer|브루어 분광 광도계|8DA77E|B686AA|길쭉한 광학함의 접힌 광로·회절격자와 회전 입사 프리즘
+weather_aerosol_nephelometer|에어로졸 산란계|B8775D|7B9EAA|긴 시료 통로 옆 직각 수광부와 양끝 공기 유입·배출관
+weather_aethalometer|검댕 흡광계|777FB1|C0A35D|두 필터 릴 사이 측정점·광원 헤드와 전면의 기록 화면
+weather_high_volume_sampler|고용량 대기 시료 채취기|83A39B|C78F68|높이 뜬 우산형 덮개 아래 넓은 필터 면·흡인 팬과 받침함
+weather_cascade_impactor|다단 관성 충돌 채취기|C19867|7895AE|서로 분리되는 다단 원판과 노즐·입자 포집판의 단면
+weather_deposition_collector|습식 건식 침적 채취기|A881A1|71A598|나란한 두 수집 통 중 하나를 덮는 이동 뚜껑과 강수 감지판
+weather_evaporation_pan|증발 접시|B18E68|6FA3B2|얕고 넓은 물통 안 고요한 우물·수위 훅과 아래 통풍 받침
+weather_dew_collector|이슬 포집기|729CAA|C6A66B|밤하늘을 향한 경사 복사 냉각판과 아래 물받이 홈·수집병
+weather_snow_pillow|스노 필로|A7A77B|8099BA|얇고 넓은 밀폐 압력 패드·연결관과 수직 압력 기록함
+weather_snow_stake|적설 표척|C08762|739CA2|눈 위에 세운 넓은 세로 눈금판과 높이별 교대 표식
+weather_snow_core_sampler|적설 코어 채취기|6C8DAE|C5AA73|분리형 긴 중공 채취관·톱니 절단 끝과 옆의 매다는 저울
+weather_assmann_psychrometer|아스만 통풍 건습계|A59D70|8094AF|평행한 두 온도관의 반사 보호관과 위쪽 흡인 팬
+weather_hair_hygrograph|모발 자기 습도계|9F789D|B3A16D|모발 다발의 지렛대가 펜으로 회전 원통에 기록하는 열린 함
+weather_wind_profiler_radar|상층 바람 프로파일러|709C87|BD8E68|낮은 격자 반사면 위 다수의 교차 다이폴 소자 배열
+weather_sodar_array|소다 음향 탐측기|9A83AC|6CA4A0|방음 벽 안 서로 다른 방향을 향한 세 음향 혼과 중앙 전자부
+'''
+DATA={}
+for row in ROWS.strip().splitlines():
+    k,n,a,s,f=row.split('|');assert k not in DATA;DATA[k]=(n,a,s,f)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b16_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
+COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
+FEATURES=MappingProxyType({k:v[3] for k,v in DATA.items()})
+SUBJECT_THEMES=MappingProxyType({k:'atmospheric_instruments' for k in DATA})
+EVENT_KINDS={}
+REFERENCES=['https://www.weather.gov/asos/TechnicalOverview.html','https://gml.noaa.gov/grad/instruments.html','https://gmd-int.cmdl.noaa.gov/aero/instrumentation/inst_desc.html','https://weather.metoffice.gov.uk/guides/observations/how-we-measure-sunshine','https://www.nrcs.usda.gov/resources/education-and-teaching-materials/water-and-climate-data-collection-and-stewardship']
+SOURCE_INFO={k:{'kind':'authored_instrument_interpretation','topic_fit':v[3],'source':'47차 자체 제작 기상·대기 관측 장비 메시','license':'프로젝트 라이선스','references':REFERENCES,'visual_convention':'주요 구조를 설명하는 단순화 모형입니다. 색은 부품 구별용이며 특정 제조사의 제품·정확한 설치 간격·측정 결과를 재현하지 않습니다.'} for k,v in DATA.items()}
+
+def base(b,width=36,depth=30,y=-29):b.B((0,y,0),(width,4,depth),'s')
+def pipe(b,p,r,h,wall=1.5,c='m'):
+    b.L(p,[(r,-h/2),(r,h/2),(r-wall,h/2),(r-wall,-h/2),(r,-h/2)],c)
+def rodpath(b,points,r=1,c='m'):
+    for p,q in zip(points,points[1:]):b.R(p,q,r,c)
+def tripod(b,y=-26,top=-3,spread=18):
+    for t in (0,math.tau/3,math.tau*2/3):b.R((0,top,0),(spread*math.cos(t),y,spread*math.sin(t)),1.7,'m')
+def rotated(b,fn,angles,offset=(0,0,0)):
+    first=len(b.parts);fn();x,y,z=angles;_pose(b,first,z,x,y)
+    for (v,ix),*rest in b.parts[first:]:v[:,:3]+=offset
+def panel(b,y=-3):
+    b.B((0,y,0),(36,3,27),'a')
+    for x in (-15,15):b.B((x,y+8,0),(3,17,27),'a')
+    b.B((0,y+8,-12),(29,17,3),'a')
+
+def geometry(spec,color,base_parts=None):
+    name,main,secondary,feature=DATA[spec.key];b=_Builder(_linear(main))
+    b.colors.update(a=_linear(main),s=_linear(secondary),m=_linear('B5C4CB'),w=_linear('E4E1D3'),d=_linear('233540'),v=_linear('91C5CD'),r=_linear('C46D58'),g=_linear('D3B86F'))
+    k=spec.key
+    if k=='weather_wind_vane':
+        base(b,28,25);b.R((0,-27,0),(0,27,0),1.7);b.C((0,25,0),3,5,'s');b.R((-29,27,0),(23,27,0),1.3,'m')
+        rotated(b,lambda:b.P([(-30,-4),(-30,4),(-41,0)],2,'a'),(0,0,0),(0,27,0))
+        b.B((22,27,0),(18,16,2),'s');b.R((-18,5,0),(18,5,0),.8);b.R((0,5,-18),(0,5,18),.8)
+        b.E((0,5,20),(2,3,1),'r')
+    elif k=='weather_stevenson_screen':
+        for x in (-19,19):
+            for z in (-14,14):b.B((x,-21,z),(3,31,3),'s')
+        b.B((0,-5,0),(44,4,34),'w');b.B((0,29,0),(51,3,41),'w');b.B((0,34,0),(55,3,45),'a')
+        for y in range(1,27,5):
+            b.B((0,y,-16),(43,2,3),'w');b.B((0,y,16),(43,2,3),'w');b.B((-21,y,0),(3,2,30),'w');b.B((21,y,0),(3,2,30),'w')
+        b.B((0,12,17),(2,29,2),'s');b.E((4,12,19),(1.5,1.5,1),'m')
+    elif k=='weather_radiosonde':
+        b.B((0,-7,0),(28,35,21),'w');b.B((0,-10,12),(19,17,2),'a');b.O((0,14,0),5,1,'m','xy')
+        rodpath(b,[(8,10,0),(24,21,0),(29,33,0)],1,'s');b.E((29,34,0),(2,3,1),'v');b.R((-7,-25,0),(-11,-44,0),.55,'m')
+        b.B((0,-4,-12),(25,5,3),'s')
+    elif k=='weather_sounding_balloon':
+        b.E((0,18,0),(24,28,24),'a');b.L((0,-12,0),[(8,0),(5,-7),(2,-13),(0,-13)],'a')
+        b.R((0,-25,0),(0,-34,0),.5,'w')
+        rotated(b,lambda:b.P([(-10,0),(0,-14),(10,0)],1.5,'s'),(0,0,0),(0,-36,0))
+        b.R((0,-49,0),(0,-58,0),.5,'m')
+    elif k=='weather_ceilometer':
+        base(b,41,31);b.B((0,-5,0),(30,43,23),'a')
+        rotated(b,lambda:b.B((0,0,0),(34,3,29),'s'),(.3,0,0),(0,19,0))
+        for x in (-8,8):b.E((x,18,3),(6,2,6),'d');b.O((x,19,3),6,.6,'m','xz')
+        b.B((0,24,-12),(38,3,9),'w');b.B((0,-13,13),(16,6,1),'w')
+    elif k=='weather_laser_disdrometer':
+        base(b,66,22);b.B((0,-13,0),(62,10,18),'a')
+        for side in (-1,1):
+            b.B((side*24,2,0),(14,29,18),'s');b.E((side*16,4,0),(1,6,6),'d');b.B((side*25,18,0),(19,3,23),'a')
+        b.R((28,-18,0),(28,-27,0),2);b.E((0,8,0),(1,2,1),'v');b.E((4,-1,-2),(1,1.5,1),'v')
+    elif k=='weather_visibility_transmissometer':
+        b.B((0,-26,0),(88,3,27),'s')
+        for side in (-1,1):
+            x=side*35;b.B((x,-24,0),(15,3,23),'w');b.R((x,-23,0),(x,8,0),2.3)
+            b.R((x-side*9,11,0),(x+side*6,11,0),6,'a');b.E((x-side*10,11,0),(1,4,4),'d');b.B((x,18,0),(18,2,17),'w')
+    elif k=='weather_freezing_rain_sensor':
+        base(b,26,24);b.C((0,-15,0),10,21,'a');b.L((0,0,0),[(13,-4),(7,8),(0,8)],'s');b.R((0,8,0),(0,32,0),1.5)
+        b.C((0,-28,0),4,7,'m');b.B((0,-12,11),(9,6,2),'w')
+    elif k=='weather_electric_field_mill':
+        tripod(b);b.C((0,1,0),18,9,'a');b.C((0,8,0),6,4,'s')
+        for j in range(8):
+            t=math.tau*j/8;p=[(5*math.cos(t-.16),5*math.sin(t-.16)),(18*math.cos(t-.16),18*math.sin(t-.16)),(18*math.cos(t+.16),18*math.sin(t+.16)),(5*math.cos(t+.16),5*math.sin(t+.16))]
+            first=len(b.parts);b.P(p,1.5,'m' if j%2 else 'd');_pose(b,first,0,math.pi/2,0)
+            for (v,ix),*rest in b.parts[first:]:v[:,1]+=11 if j%2 else 6
+        b.R((0,1,0),(0,16,0),1.3,'m')
+    elif k=='weather_lightning_direction_finder':
+        base(b,29,27);b.C((0,-16,0),8,18,'a');b.R((0,-7,0),(0,32,0),1,'m')
+        for plane in ('xy','yz'):b.O((0,8,0),18,1.5,'s',plane)
+        b.R((0,26,0),(0,40,0),.7,'m')
+    elif k=='weather_sunshine_recorder':
+        base(b,42,30);b.C((0,-21,0),13,10,'s');b.E((0,5,0),(16,16,16),'v')
+        for y in (-5,5):
+            points=[(23*math.cos(t),y,23*math.sin(t)) for t in np.linspace(.12,math.pi-.12,30)];rodpath(b,points,1.5,'g')
+        for t in np.linspace(.12,math.pi-.12,14):b.R((23*math.cos(t),-5,23*math.sin(t)),(23*math.cos(t),5,23*math.sin(t)),1,'w')
+        b.R((-20,-20,0),(-20,4,0),2);b.R((20,-20,0),(20,4,0),2)
+    elif k=='weather_pyranometer':
+        b.C((0,-6,0),24,5,'w');b.C((0,-1,0),13,5,'a');b.E((0,5,0),(11,8,11),'v');b.C((0,0,0),7,1.2,'d')
+        for j in range(3):t=j*math.tau/3;x=19*math.cos(t);z=19*math.sin(t);b.R((x,-16,z),(x,-6,z),1.4,'m');b.E((x,-17,z),(3,1,3),'s')
+        b.R((21,-6,0),(32,-6,0),2,'s')
+    elif k=='weather_pyrheliometer':
+        base(b);b.C((0,-18,0),9,16,'a');b.R((-9,-6,0),(9,-6,0),3,'s')
+        rotated(b,lambda:(pipe(b,(0,0,0),7,56,2,'m'),b.C((0,-29,0),8,3,'a'),b.R((8,-21,0),(8,22,0),.6,'s')),(.6,0,-.65),(0,9,0))
+    elif k=='weather_net_radiometer':
+        base(b,26,24);b.R((0,-27,0),(0,7,0),2,'s');b.B((0,9,0),(65,4,11),'a')
+        for x in (-24,24):
+            b.C((x,13,0),9,3,'m');b.E((x,17,0),(7,5,7),'v');b.C((x,4,0),9,3,'w');b.E((x,1,0),(7,4,7),'d')
+        b.R((0,-18,0),(15,-21,6),1,'m')
+    elif k=='weather_all_sky_camera':
+        b.C((0,-12,0),20,22,'a');b.C((0,0,0),25,4,'s');b.E((0,9,0),(20,16,20),'v');b.E((0,15,0),(8,5,8),'d');b.E((0,17,0),(4,2,4),'m')
+        for x in (-15,15):b.B((x,-27,0),(5,9,28),'s')
+    elif k=='weather_sun_photometer':
+        tripod(b);b.C((0,-3,0),11,12,'a');b.B((0,8,0),(31,10,20),'s')
+        rotated(b,lambda:(b.C((0,0,0),14,15,'a'),*[pipe(b,(x,13,z),3,14,1,'m') for x,z in ((-7,0),(7,0),(0,-7),(0,7))]),(.5,0,-.3),(0,15,0))
+    elif k=='weather_brewer_spectrophotometer':
+        base(b,62,35);b.B((0,-9,0),(56,24,31),'a');b.B((0,6,-13),(56,3,6),'s');b.B((0,6,13),(56,3,6),'s')
+        for x in (-15,3,20):b.B((x,5,0),(3,14,18),'m')
+        b.E((3,12,0),(7,2,6),'v');b.R((-26,10,0),(-37,27,0),6,'w');b.R((-37,27,0),(-30,32,0),4,'s')
+        for x in range(-21,24,5):b.R((x,-4,16),(x,0,16),.6,'s')
+    elif k=='weather_aerosol_nephelometer':
+        b.R((-31,0,0),(31,0,0),9,'a');b.R((0,0,0),(0,0,24),6,'s');b.E((0,0,25),(4,4,1),'d')
+        rodpath(b,[(-32,0,0),(-40,0,0),(-40,18,0)],2,'m');rodpath(b,[(32,0,0),(40,0,0),(40,-15,0)],2,'m')
+        for x in (-20,20):b.B((x,-13,0),(7,11,25),'m')
+        b.B((0,12,0),(19,6,13),'w')
+    elif k=='weather_aethalometer':
+        panel(b,-17);b.B((0,-3,13),(35,24,3),'a');b.B((-8,2,16),(14,8,1),'d');b.B((9,-5,16),(8,5,1),'s')
+        for x in (-10,10):b.O((x,0,0),7,2,'w','xz');b.C((x,0,0),2,5,'m')
+        b.B((0,2,0),(13,1,4),'w');b.B((0,7,0),(6,8,7),'s');b.E((0,2,4),(2,1,1),'d')
+        rodpath(b,[(-15,3,-9),(-23,16,-9),(-23,22,0)],1.1,'m')
+    elif k=='weather_high_volume_sampler':
+        base(b,40,34);b.B((0,-12,0),(30,25,24),'a');b.B((0,3,0),(35,4,28),'m');b.B((0,7,0),(27,1,20),'w')
+        for x in (-17,17):b.R((x,5,-10),(x,24,-10),1.1,'m')
+        rotated(b,lambda:b.P([(-26,0),(0,11),(26,0)],36,'s'),(0,0,0),(0,24,0))
+        for x in range(-9,12,5):b.B((x,-12,13),(2,13,1),'d')
+    elif k=='weather_cascade_impactor':
+        base(b,36,31)
+        for j in range(6):
+            y=-20+j*9;b.C((0,y,0),15,5,'a' if j%2 else 'm');b.C((0,y+3,0),10,1,'w')
+            for t in np.linspace(0,math.tau,7)[:-1]:b.C((7*math.cos(t),y+4,7*math.sin(t)),.9,1,'d')
+        b.L((0,35,0),[(0,0),(5,0),(16,-9),(15,-12),(3,-2),(0,-2)],'s');b.R((0,-23,0),(24,-23,0),2,'m')
+    elif k=='weather_deposition_collector':
+        base(b,61,34);b.B((0,-17,0),(55,8,26),'a')
+        for x in (-16,16):pipe(b,(x,0,0),12,27,1.5,'w')
+        b.B((-16,16,0),(27,3,27),'s');b.R((-16,20,-17),(16,20,-17),1.5,'m');b.R((-16,20,-17),(-16,16,0),1.1,'m')
+        b.R((29,-17,0),(29,25,0),1.3,'m');b.B((29,26,0),(10,2,9),'s')
+    elif k=='weather_evaporation_pan':
+        b.L((0,-3,0),[(0,-7),(31,-7),(31,7),(29,7),(29,-4),(0,-4)],'m');b.C((0,0,0),28,1,'v')
+        pipe(b,(14,6,0),5,15,1,'s');b.R((14,7,0),(14,19,0),.65,'m');b.R((14,19,0),(6,19,0),.65,'m');b.R((6,19,0),(6,10,0),.65,'m')
+        for z in (-17,17):b.B((0,-14,z),(60,5,7),'a')
+    elif k=='weather_dew_collector':
+        base(b,49,38);rotated(b,lambda:b.B((0,0,0),(49,2,38),'w'),(.6,0,0),(0,9,0))
+        for x in (-21,21):b.R((x,-26,-15),(x,18,-15),1.4,'a');b.R((x,-26,15),(x,-2,15),1.4,'a')
+        b.R((-25,-2,17),(25,-2,17),2,'s');rodpath(b,[(24,-2,17),(29,-7,17),(29,-19,17)],.9,'m');b.C((29,-23,17),5,10,'v')
+    elif k=='weather_snow_pillow':
+        b.B((-4,-8,0),(56,5,47),'s');b.B((-4,-5,0),(51,2,42),'a')
+        for z in (-24,24):b.R((-30,-7,z),(22,-7,z),.7,'m')
+        rodpath(b,[(24,-7,0),(35,-7,0),(35,11,0)],1,'m');b.B((35,17,0),(14,27,13),'w');b.B((35,19,7),(8,9,1),'d')
+    elif k=='weather_snow_stake':
+        b.B((0,0,0),(12,85,3),'w');b.B((0,-39,0),(25,5,21),'a')
+        for j in range(9):
+            y=-34+j*8;b.B((-3,y,2),(6,3,1),'a' if j%2 else 's');b.R((1,y+2,2),(5,y+2,2),.4,'d')
+        b.P([(-6,42),(0,49),(6,42)],3,'s')
+    elif k=='weather_snow_core_sampler':
+        pipe(b,(-10,0,0),5,65,1,'m');b.O((-10,33,0),5,1,'s','xz')
+        for t in np.linspace(0,math.tau,9)[:-1]:
+            x=-10+4.5*math.cos(t);z=4.5*math.sin(t);b.R((x,-32,z),(x,-36,z),.6,'m')
+        b.B((-10,13,0),(13,3,12),'a');b.R((10,29,0),(10,-25,0),1.2,'s');b.C((10,13,0),5,25,'a')
+        rodpath(b,[(10,-25,0),(7,-29,0),(10,-33,0),(14,-29,0)],.8,'m');b.O((10,35,0),4,1,'m','xy')
+    elif k=='weather_assmann_psychrometer':
+        for x in (-8,8):
+            pipe(b,(x,-8,0),4,42,1,'m');b.R((x,-21,0),(x,13,0),.7,'v');b.E((x,-26,0),(1.6,2,1.6),'v')
+        b.B((0,13,0),(25,5,13),'s');b.C((0,23,0),14,15,'a');b.C((0,32,0),9,3,'m')
+        b.B((8,-25,0),(9,7,9),'w');b.O((0,39,0),5,1,'m','xy')
+    elif k=='weather_hair_hygrograph':
+        panel(b,-20);b.C((9,-3,0),9,26,'w');b.C((9,11,0),10,2,'s');b.C((9,-17,0),10,2,'m')
+        for yy in (-12,-5,2,8):b.O((9,yy,0),9.2,.3,'d','xz')
+        for x in (-13,-11,-9,-7):b.R((x,-15,-4),(x,12,-4),.3,'g')
+        b.R((-10,8,-4),(-3,0,4),.8,'m');b.R((-3,0,4),(8,0,10),.6,'s');b.B((0,16,-13),(35,22,3),'a')
+    elif k=='weather_wind_profiler_radar':
+        b.B((0,-10,0),(66,4,58),'s')
+        for x in range(-28,29,7):b.R((x,-7,-26),(x,-7,26),.35,'m')
+        for z in range(-25,26,7):b.R((-30,-7,z),(30,-7,z),.35,'m')
+        for x in (-21,-7,7,21):
+            for z in (-18,0,18):
+                b.R((x,-7,z),(x,1,z),.65,'m');b.R((x-5,3,z-5),(x+5,3,z+5),.7,'a');b.R((x-5,3,z+5),(x+5,3,z-5),.7,'a')
+        for x in (-26,26):b.B((x,-17,0),(4,11,49),'m')
+    elif k=='weather_sodar_array':
+        base(b,62,55)
+        for angle,offset in ((0,(-17,-14,-9)),(.32,(16,-14,-7)),(-.35,(0,-14,19))):
+            rotated(b,lambda:b.L((0,0,0),[(0,0),(5,0),(12,20),(10,20),(3,3),(0,3)],'s'),(angle,0,-angle),offset)
+        for x in (-30,30):b.B((x,-9,0),(3,35,55),'a')
+        b.B((0,-9,-26),(60,35,3),'a');b.B((0,-24,0),(12,7,10),'d')
+    else:raise KeyError(k)
+    _pose(b,0,.06,.42,-.22)
+    xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2;scale=69/max(xyz.max(0)-xyz.min(0))
+    result=[]
+    for (v,ix),co,m,r in b.parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),co,m,r))
+    return result
--- before/src/decade_objects_b17_46.py
+++ after/src/decade_objects_b17_46.py
@@ -0,0 +1,211 @@
+"""Individually authored photographic darkroom tools, excluding prior film tanks."""
+from types import MappingProxyType
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_objects_b02_46 import _Builder
+from decade_objects_b08_46 import _linear,_pose
+from decade_objects_b16_46 import pipe,rodpath,rotated
+
+ROWS=r'''
+darkroom_enlarger|사진 인화 확대기|759D91|CA9F68|수직 기둥을 따라 움직이는 광원함·주름통·아래 렌즈와 인화 받침대
+darkroom_negative_carrier|확대기 네거티브 캐리어|A286AC|B9A96B|중앙 영상 구멍이 있는 두 금속판과 한쪽 경첩·손잡이
+darkroom_enlarging_lens|인화용 확대 렌즈|638CA3|C09A63|넓은 장착 나사링 아래 조리개 눈금 띠와 작게 들어간 렌즈 면
+darkroom_grain_focuser|인화 초점 확인기|BF8A63|71A5AE|바닥 반사 거울 위 비스듬한 광학 통과 위쪽 접안 렌즈
+darkroom_masking_easel|인화용 마스킹 이젤|769B87|C49D64|흰 인화지 위로 겹치는 네 개의 가동 차광 날과 조절 손잡이
+darkroom_contact_frame|사진 밀착 인화틀|B08A61|758FA9|목제 받침틀 위 들어 올린 유리 압착판과 네거티브 접촉면
+darkroom_safelight|암실 안전등|A76553|819F9D|짙은 적색 필터 덮개와 빛을 아래로 보내는 갓·벽 고정 암
+darkroom_exposure_timer|암실 노광 타이머|777EA7|C1A264|큰 원형 시간 눈금과 두 조절 손잡이·전원 연결선
+darkroom_developing_tray|인화지 현상 트레이|5C9C9C|D0AE73|얕은 직사각형 용기의 바닥 리브와 한 모서리의 배출 홈
+darkroom_print_tongs|인화지 집게|B98B67|739DAC|긴 탄성 손잡이의 굽은 두 턱과 인화지를 잡는 넓은 끝
+darkroom_spiral_reel|필름 현상 릴|C7B76E|7892B1|중심축 양편의 나선형 필름 홈과 바깥 고정 테두리
+darkroom_changing_bag|필름 암백|9477A4|70A192|빛을 막는 부푼 작업 주머니와 두 소매·겹친 입구 잠금선
+darkroom_weighted_film_clip|추 달린 필름 클립|759A9E|BE9F6D|금속 스프링 턱 아래 매달린 무게추와 위쪽 걸이 고리
+darkroom_film_drying_cabinet|필름 건조장|78A090|BD8B69|통풍 팬이 있는 좁고 긴 함 안 매달린 필름과 아래 공기 통로
+darkroom_negative_sleeve|네거티브 보관 슬리브|8E86AC|BCA765|여러 줄의 얇은 투명 포켓 안 프레임이 이어진 필름 띠
+darkroom_paper_safe|인화지 차광 보관함|A77A86|719AA7|깊이 들어간 차광 턱·들어 올린 뚜껑과 안쪽 종이 묶음
+darkroom_test_strip_printer|인화 시험 노광틀|7895AF|C7A668|길쭉한 시험지를 덮는 여러 개의 개별 차광 덮개와 한쪽 고정축
+darkroom_dodging_wand|닷징 막대|C4A269|819AB0|가느다란 철사 끝의 작은 타원 차광판과 손잡이
+darkroom_burning_card|버닝 차광 카드|9078A1|76A69B|가운데 원형 구멍이 뚫린 넓은 차광 카드와 구멍 가장자리
+darkroom_contrast_filters|인화 콘트라스트 필터 세트|C18763|6E99AA|계단식으로 펼친 노랑·자홍 필터판과 서로 다른 손잡이 탭
+darkroom_archival_print_washer|인화지 보존 수세기|6E9FA7|C2A269|세워진 인화지 사이의 격벽·물 유입관과 위쪽 넘침 홈
+darkroom_print_drying_rack|인화지 건조대|A58A6B|789E9D|서로 떨어진 평행 망 선반 위 인화지와 네 모서리의 지지대
+darkroom_glazing_dryer|인화지 광택 건조기|AB7D69|7D9CB1|반짝이는 가열판 위로 들린 천 압착 덮개와 앞쪽 잠금 손잡이
+darkroom_rotary_print_processor|회전식 인화지 처리기|739E86|B7A16E|수평 처리 드럼을 돌리는 두 롤러와 한쪽 모터·받침 욕조
+darkroom_tempering_bath|현상액 항온 수조|8A81A9|72A59C|열린 물통의 가열 코일·순환부와 옆쪽 온도 제어함
+darkroom_densitometer|사진 농도계|799BAB|C4A167|시료 구멍 위로 내려오는 측정 암과 아래 광원·전면 표시창
+darkroom_sensitometer|사진 감광도 노광기|AB9167|7998AC|길쭉한 필름 삽입 홈·빛을 가리는 경첩 덮개와 계단형 노광 창
+darkroom_retouching_desk|사진 수정용 투광대|9A7F99|B9A26A|기울어진 반투명 판 아래 조명함과 위쪽 깊은 차광 후드
+darkroom_emulsion_coating_rod|사진 유제 도포봉|769D98|C1A475|가는 철사가 촘촘히 감긴 긴 도포봉과 양끝 손잡이·받침
+darkroom_film_leader_retriever|필름 리더 인출기|B27A69|739BAA|둥근 손잡이 몸체에서 나란히 휘어 나오는 두 얇은 인출 띠
+darkroom_revolving_light_trap|회전식 암실 차광문|8E82AE|73A291|서로 어긋난 원통형 차광벽과 위아래 회전 지지부·안쪽 손잡이
+'''
+DATA={}
+for row in ROWS.strip().splitlines():
+    k,n,a,s,f=row.split('|');assert k not in DATA;DATA[k]=(n,a,s,f)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b17_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
+COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
+FEATURES=MappingProxyType({k:v[3] for k,v in DATA.items()})
+SUBJECT_THEMES=MappingProxyType({k:'photographic_darkroom' for k in DATA})
+EVENT_KINDS={}
+REFERENCES=['https://www.ilfordphoto.com/beginners-guide-darkrooms/','https://www.ilfordphoto.com/preparing-to-print/','https://patersonphotographic.com/darkroom-shop/','https://patersonphotographic.com/product/auto-print-washers/','https://rhdesigns.co.uk/analyser-faq/','https://www.kodak.com/content/products-brochures/Film/Processing-KODAK-Motion-Picture-Films-Module-1.pdf','https://collections.museumsvictoria.com.au/items/1146571']
+SOURCE_INFO={k:{'kind':'authored_darkroom_equipment','topic_fit':v[3],'source':'47차 자체 제작 사진 암실 도구 메시','license':'프로젝트 라이선스','references':REFERENCES,'visual_convention':'도구의 주요 구조를 읽기 위한 색과 절개·개방 표현입니다. 특정 제조사의 제품이나 실제 약품 사용·노광 설정을 재현하지 않습니다.'} for k,v in DATA.items()}
+
+def frame(b,p,w,h,bar=2,c='m'):
+    x,y,z=p;b.B((x-w/2,y,z),(bar,h,bar),c);b.B((x+w/2,y,z),(bar,h,bar),c);b.B((x,y-h/2,z),(w,bar,bar),c);b.B((x,y+h/2,z),(w,bar,bar),c)
+def sheet(b,p,w,h,hole,c='a'):
+    vertices=[];indices=[];count=48
+    for i in range(count):
+        t=math.tau*i/count;co=math.cos(t);si=math.sin(t);outer=min(w/2/max(abs(co),1e-8),h/2/max(abs(si),1e-8))
+        for r in (hole,outer):vertices.append((p[0]+r*co,p[1]+r*si,p[2],0,0,1))
+    for i in range(count):a=i*2;n=((i+1)%count)*2;indices.extend((a,a+1,n,n,a+1,n+1))
+    b.add((np.array(vertices,dtype='f4'),np.array(indices,dtype='u4')),c=c)
+def filmstrip(b,p,w=28,h=8,vertical=False):
+    start=len(b.parts);b.B((0,0,0),(w,h,1),'t')
+    for x in np.linspace(-w*.38,w*.38,4):
+        b.B((x,0,.7),(w*.17,h*.64,.4),'d')
+        for y in (-h*.43,h*.43):b.B((x,y,.7),(1.1,.7,.4),'w')
+    _pose(b,start,math.pi/2 if vertical else 0,0,0)
+    for (v,ix),*rest in b.parts[start:]:v[:,:3]+=p
+def boxtray(b,w=46,d=34,y=-9,c='a'):
+    b.B((0,y,0),(w,3,d),c)
+    for x in (-w/2,w/2):b.B((x,y+5,0),(2,10,d),c)
+    for z in (-d/2,d/2):b.B((0,y+5,z),(w,10,2),c)
+def arcwall(b,r,y0,y1,start,end,c):
+    for t in np.linspace(start,end,27):
+        rotated(b,lambda:b.B((0,0,0),((end-start)*r/26*1.05, y1-y0,1.4),c),(0,-t,0),(r*math.sin(t),(y0+y1)/2,r*math.cos(t)))
+
+def geometry(spec,color,base_parts=None):
+    n,a,s,f=DATA[spec.key];b=_Builder(_linear(a));b.colors.update(a=_linear(a),s=_linear(s),m=_linear('B8C6CA'),d=_linear('27373B'),w=_linear('E5DECE'),v=_linear('93BDCC'),r=_linear('B54D49'),t=_linear('926E47'),g=_linear('D0B16C'),p=_linear('B579A5'))
+    k=spec.key
+    if k=='darkroom_enlarger':
+        b.B((0,-30,5),(57,4,48),'s');b.B((-15,4,-15),(6,66,7),'m');b.B((-15,34,-15),(11,7,11),'a');b.B((0,25,0),(33,20,28),'a');b.B((-7,11,0),(25,7,23),'d')
+        for y in (5,9,13):b.B((-7,y,0),(29,2,26),'s')
+        b.C((-7,-1,0),8,11,'m');b.C((-7,-7,0),6,2,'d');b.E((18,21,0),(3,4,3),'d');b.B((-7,-27,5),(26,1,30),'w')
+    elif k=='darkroom_negative_carrier':
+        frame(b,(0,0,0),45,31,5,'a');b.B((28,0,0),(12,10,3),'s');b.R((-23,17,0),(23,17,0),1.5,'m')
+        rotated(b,lambda:frame(b,(0,-15,0),45,30,4,'s'),(.67,0,0),(0,17,0))
+    elif k=='darkroom_enlarging_lens':
+        b.C((0,8,0),19,9,'a');b.C((0,-6,0),14,21,'d');b.C((0,-17,0),12,3,'m');b.E((0,-20,0),(9,2,9),'v')
+        for y in (5,8,11):b.O((0,y,0),19.3,.65,'m','xz')
+        for t in np.linspace(0,math.tau,21)[:-1]:b.R((14.2*math.cos(t),-12,14.2*math.sin(t)),(14.2*math.cos(t),0,14.2*math.sin(t)),.6,'s')
+    elif k=='darkroom_grain_focuser':
+        b.B((0,-21,0),(35,3,29),'s');rotated(b,lambda:b.B((0,0,0),(23,2,16),'m'),(.6,0,0),(0,-13,0))
+        b.R((-12,-20,-6),(-12,14,-6),1.8,'m');rotated(b,lambda:pipe(b,(0,0,0),6,21,1.2,'a'),(.3,0,-.2),(-5,13,-3));b.E((-3,25,-1),(5,1.5,5),'v')
+    elif k=='darkroom_masking_easel':
+        b.B((0,-8,0),(56,4,48),'a');b.B((0,-5,0),(45,1,37),'w');b.B((-16,-3,0),(5,2,45),'d');b.B((17,-2,0),(6,2,45),'d');b.B((0,-1,-13),(52,2,5),'s');b.B((0,0,14),(52,2,5),'s')
+        for x,z in ((-16,24),(17,24),(-27,-13),(-27,14)):b.C((x,2,z),2,4,'m')
+    elif k=='darkroom_contact_frame':
+        b.B((0,-12,0),(49,4,41),'t');b.B((0,-9,0),(42,1,34),'w')
+        for z in (-8,4):rotated(b,lambda:filmstrip(b,(0,0,0),36,8),(-math.pi/2,0,0),(0,-8,z))
+        rotated(b,lambda:(frame(b,(0,-19,0),49,38,3,'a'),b.B((0,-19,0),(43,31,1),'v')),(.88,0,0),(0,-8,-20))
+        b.R((-21,-7,-21),(21,-7,-21),1.2,'m')
+    elif k=='darkroom_safelight':
+        b.B((-20,-6,-10),(8,33,6),'s');b.R((-20,4,-7),(0,4,0),2,'m');b.C((0,1,0),20,10,'a');b.L((0,-5,0),[(21,0),(17,-12),(0,-12)],'r');b.C((0,-17,0),16,2,'r');b.B((-20,-24,-10),(23,4,20),'s')
+    elif k=='darkroom_exposure_timer':
+        b.B((0,0,0),(43,43,14),'a');b.E((-3,4,8),(15,15,1),'d');b.O((-3,4,9),14,.8,'w','xy')
+        for t in np.linspace(0,math.tau,13)[:-1]:b.R((-3+11*math.cos(t),4+11*math.sin(t),10),(-3+13*math.cos(t),4+13*math.sin(t),10),.45,'s')
+        b.R((-3,4,11),(5,12,11),.6,'r');b.E((11,-13,9),(4,4,2),'s');b.E((-12,-14,9),(3,3,2),'w');rodpath(b,[(22,-12,0),(31,-15,0),(35,-26,0)],.9,'d')
+    elif k=='darkroom_developing_tray':
+        boxtray(b,52,39,-10,'a')
+        for x in range(-18,21,6):b.B((x,-7,0),(1.4,1.5,31),'s')
+        b.B((-17,-6,-10),(13,1,11),'w');b.R((25,-1,13),(30,0,18),2,'a')
+    elif k=='darkroom_print_tongs':
+        rodpath(b,[(-2,-29,0),(-4,-8,0),(-8,23,0),(-5,29,0)],1.7,'a');rodpath(b,[(2,-29,0),(4,-8,0),(8,23,0),(5,29,0)],1.7,'s');b.R((-2,-29,0),(2,-29,0),1.8,'m')
+        for side in (-1,1):b.B((side*5,28,0),(5,8,6),'m')
+    elif k=='darkroom_spiral_reel':
+        b.R((0,0,-11),(0,0,11),4,'s')
+        for z in (-10,10):
+            pts=[((3+17*j/240)*math.cos(j/240*math.tau*4),(3+17*j/240)*math.sin(j/240*math.tau*4),z) for j in range(241)]
+            rodpath(b,pts,.85,'w');b.O((0,0,z),22,1.6,'a','xy')
+        for t in (0,math.pi/2,math.pi,math.pi*1.5):x=22*math.cos(t);y=22*math.sin(t);b.R((x,y,-10),(x,y,10),1,'m')
+    elif k=='darkroom_changing_bag':
+        b.E((0,-6,0),(28,13,20),'a');b.B((0,-15,0),(44,2,32),'d')
+        for side in (-1,1):
+            b.R((side*17,0,10),(side*30,18,18),7,'a');b.O((side*30,18,18),7,2,'s','xz');b.E((side*30,19,18),(4,1,4),'d')
+        b.R((-23,-4,-16),(23,-4,-16),.8,'s');b.R((-21,-1,-17),(21,-1,-17),.8,'m')
+    elif k=='darkroom_weighted_film_clip':
+        b.B((0,5,0),(17,18,4),'m');b.B((0,4,5),(17,17,3),'a');b.R((-9,15,2),(9,15,2),2,'s');b.O((0,24,0),5,1.2,'m','xy');b.B((0,-20,2),(22,22,10),'s')
+        for x in (-5,0,5):b.R((x,-3,4),(x,-7,4),.6,'d')
+        b.R((0,-5,2),(0,-11,2),1,'m')
+    elif k=='darkroom_film_drying_cabinet':
+        b.B((0,-34,0),(32,4,23),'s');b.B((0,32,0),(32,8,23),'a');b.B((0,0,-11),(31,61,2),'a')
+        for x in (-15,15):b.B((x,0,0),(2,63,23),'s')
+        for x in (-8,3):filmstrip(b,(x,-2,0),49,6,True)
+        for y in (-26,-22,-18):b.B((0,y,12),(23,1.5,1),'d')
+        b.O((0,33,13),8,1,'m','xy');b.R((-6,33,13),(6,33,13),1,'m')
+    elif k=='darkroom_negative_sleeve':
+        b.B((0,0,-2),(52,51,1),'v')
+        for y in (-18,-6,6,18):
+            filmstrip(b,(2,y,0),41,8);b.B((2,y-5,1),(45,.7,1),'w')
+        for y in (-17,0,17):b.O((-23,y,0),2,.5,'m','xy')
+    elif k=='darkroom_paper_safe':
+        boxtray(b,45,37,-14,'a')
+        for y in (-11,-9,-7):b.B((0,y,0),(37,1.2,29),'w')
+        rotated(b,lambda:b.B((0,-18,0),(47,36,4),'s'),(.66,0,0),(0,-3,-18));b.R((-21,-3,-20),(21,-3,-20),1.2,'m');b.B((0,-3,19),(10,4,3),'d')
+    elif k=='darkroom_test_strip_printer':
+        b.B((0,-7,0),(58,4,24),'a');b.B((0,-4,0),(51,1,17),'w');b.R((-29,0,-12),(29,0,-12),1.3,'m')
+        for j in range(6):
+            x=-24+j*9;rotated(b,lambda:b.B((0,-9,0),(8,19,1.6),'d' if j%2 else 's'),(.22+j*.13,0,0),(x,0,-10))
+    elif k=='darkroom_dodging_wand':
+        b.R((0,-37,0),(0,-17,0),2,'s');rodpath(b,[(0,-17,0),(0,13,0),(5,19,0)],.65,'m');b.E((5,24,0),(12,8,1),'a')
+    elif k=='darkroom_burning_card':
+        sheet(b,(0,0,0),54,47,9,'a');sheet(b,(0,0,-1),54,47,9,'s');b.O((0,0,.3),9,.8,'m','xy');b.B((0,-32,0),(11,15,3),'s')
+    elif k=='darkroom_contrast_filters':
+        for j,c in enumerate(('g','p','r','s','a')):
+            start=len(b.parts);b.B((0,0,0),(27,31,1),'d');b.B((0,0,1),(22,25,.5),c);b.B((0,-22,0),(8,14,1.5),'m');_pose(b,start,0,0,(j-2)*.23)
+            for (v,ix),*rest in b.parts[start:]:v[:,2]+=j*2
+        b.R((-7,-30,-1),(7,-30,-1),1,'m')
+    elif k=='darkroom_archival_print_washer':
+        boxtray(b,46,34,-24,'a');b.B((0,-4,-17),(46,38,2),'v')
+        for x in (-22,22):b.B((x,-4,0),(2,38,34),'s')
+        for z in (-10,-3,4,11):b.B((0,-4,z),(39,32,1),'w')
+        rodpath(b,[(-25,-20,0),(-31,-20,0),(-31,17,0),(-16,17,0)],1.4,'m');b.B((0,14,-17),(31,3,7),'s')
+    elif k=='darkroom_print_drying_rack':
+        for x in (-24,24):
+            for z in (-18,18):b.R((x,-26,z),(x,25,z),1.3,'m')
+        for j in range(4):
+            y=-22+j*14;b.B((0,y,-18),(48,2,2),'a');b.B((0,y,18),(48,2,2),'a')
+            for x in range(-21,24,7):b.R((x,y,-18),(x,y,18),.45,'s')
+            b.B((j%2*5-3,y+1,0),(30,1,24),'w')
+    elif k=='darkroom_glazing_dryer':
+        b.B((0,-15,0),(48,10,36),'a');b.B((0,-9,0),(43,2,31),'m');b.B((15,-8,0),(4,2,28),'s')
+        rotated(b,lambda:(b.B((0,-16,0),(46,32,2),'w'),frame(b,(0,-16,0),46,32,2,'s')),(.9,0,0),(0,-6,-19));b.R((-12,-8,21),(12,-8,21),1.5,'m');b.E((17,-16,19),(3,3,2),'d')
+    elif k=='darkroom_rotary_print_processor':
+        boxtray(b,62,37,-24,'a');b.R((-23,-2,0),(23,-2,0),14,'d')
+        for x in (-25,25):rotated(b,lambda:b.C((0,0,0),15,3,'s'),(0,0,math.pi/2),(x,-2,0))
+        for z in (-11,11):b.R((-23,-17,z),(23,-17,z),4,'m')
+        b.B((-30,-9,0),(13,23,25),'s');b.B((-30,5,0),(9,4,14),'w');b.E((-30,8,0),(2,2,2),'r')
+    elif k=='darkroom_tempering_bath':
+        boxtray(b,52,37,-16,'a');b.B((0,-10,0),(47,1,32),'v')
+        b.B((22,1,0),(16,30,20),'s');b.B((24,9,11),(10,8,1),'d');b.E((22,-4,12),(3,3,2),'a')
+        pts=[(-8+9*math.cos(t),-10+4*t/math.tau,9*math.sin(t)) for t in np.linspace(0,math.tau*3,101)];rodpath(b,pts,1.1,'m');b.R((1,2,0),(16,7,0),1.1,'m')
+    elif k=='darkroom_densitometer':
+        b.B((0,-17,0),(38,10,29),'a');b.B((0,-11,3),(27,1,21),'w');b.C((0,-10,3),3,2,'d');b.R((-15,-12,-8),(-15,13,-8),2,'m')
+        b.B((-3,13,-8),(27,6,11),'s');b.B((0,8,2),(8,9,8),'d');b.B((0,-18,16),(17,5,1),'v');b.R((-16,-17,0),(-26,-17,0),1,'d')
+    elif k=='darkroom_sensitometer':
+        b.B((0,-9,0),(55,17,28),'a');b.B((0,0,0),(43,1,15),'d');b.B((0,1,0),(39,.7,8),'t')
+        for j in range(12):b.B((-18+j*3.2,2,0),(2.7,1,7),'s' if j%2 else 'w')
+        rotated(b,lambda:b.B((0,-10,0),(53,21,3),'s'),(.8,0,0),(0,0,-13));b.E((20,-8,16),(3,3,2),'d')
+    elif k=='darkroom_retouching_desk':
+        b.B((0,-25,0),(49,4,36),'s');b.B((0,-14,-3),(44,19,28),'a');rotated(b,lambda:b.B((0,0,0),(43,2,35),'v'),(.6,0,0),(0,0,0))
+        b.B((0,21,-17),(49,4,32),'a');b.B((-23,9,-12),(3,25,23),'s');b.B((23,9,-12),(3,25,23),'s');b.B((0,9,-23),(45,25,3),'a');b.R((-18,-27,18),(-18,-38,18),2,'m');b.R((18,-27,18),(18,-38,18),2,'m')
+    elif k=='darkroom_emulsion_coating_rod':
+        b.R((-28,0,0),(28,0,0),2.5,'m');b.R((-41,0,0),(-28,0,0),4,'a');b.R((28,0,0),(41,0,0),4,'s')
+        for x in np.linspace(-26,26,40):b.O((x,0,0),2.6,.3,'g','yz')
+        for x in (-23,23):b.B((x,-7,0),(7,6,17),'s')
+        b.B((0,-12,0),(64,3,24),'a')
+    elif k=='darkroom_film_leader_retriever':
+        b.C((-13,-3,0),15,9,'a');b.B((-14,3,0),(21,3,14),'s');b.E((-18,6,0),(3,2,3),'m')
+        for side in (-1,1):
+            pts=[(0,0,side*3),(12,0,side*3),(24,6,side*3),(29,20,side*3)];rodpath(b,pts,.7,'m');b.R((28,16,side*3),(29,25,side*3),1.3,'s')
+        b.R((-25,-5,0),(-34,-5,0),1.2,'m');b.E((-34,-5,0),(2,3,2),'s')
+    elif k=='darkroom_revolving_light_trap':
+        b.C((0,-34,0),27,3,'s');b.O((0,33,0),26,2,'m','xz');arcwall(b,26,-32,31,.5,4.5,'a');arcwall(b,20,-31,30,-1.3,2.1,'s');b.C((0,33,0),7,3,'m')
+        rodpath(b,[(-14,-2,13),(-14,9,13),(-9,9,13)],1.2,'m');b.R((0,-32,0),(0,33,0),1.5,'d')
+    else:raise KeyError(k)
+    _pose(b,0,.06,.42,-.25)
+    xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2;scale=69/max(xyz.max(0)-xyz.min(0));result=[]
+    for (v,ix),co,m,r in b.parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),co,m,r))
+    return result
--- before/src/decade_objects_b18_46.py
+++ after/src/decade_objects_b18_46.py
@@ -0,0 +1,171 @@
+"""Individually modeled glass hot-shop tools; illustrative opened equipment, no operations guide."""
+from types import MappingProxyType
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_objects_b02_46 import _Builder
+from decade_objects_b08_46 import _linear,_pose
+from decade_objects_b16_46 import pipe,rodpath
+
+ROWS=r'''
+glass_blowpipe|유리 불대|D87950|649EBC|끝이 열린 긴 중공 금속관과 불기 입구·유리 부착 링
+glass_punty|유리 폰틸 봉|8D79BC|CCB265|속이 찬 지지 봉 끝의 작은 부착 유리와 손잡이 띠
+glass_marver|유리 마버 작업대|528F9C|D3A36B|매끈한 넓은 강판과 아래 보강 프레임·네 다리
+glass_wood_block|유리 성형 목제 블록|B68A55|87B29D|반구형으로 파인 두꺼운 나무 성형 컵과 긴 옆 손잡이
+glass_jacks|유리 잭 집게|6D99C2|C8879C|넓게 휜 스프링 연결부에서 길게 뻗은 두 평행 성형 날
+glass_diamond_shears|유리 다이아몬드 가위|C57187|85AE9D|중심축 앞 두 마름모 날과 뒤쪽 고리 손잡이
+glass_soffietta|유리 소피에타|D3AD53|759AC5|길게 굽은 가는 관과 유리 입구에 닿는 원뿔 노즐
+glass_optic_mold|유리 세로무늬 성형틀|7B8EC0|C5A867|열린 원통 내면의 세로 돌출 리브와 두꺼운 받침
+glassblower_bench|유리 성형 작업 의자|A57C64|6BA7AD|앉는 판 양옆으로 길게 뻗은 불대 지지 암과 아래 도구 선반
+glass_reheating_furnace|유리 재가열로|CB8158|758FB2|원형 재가열 입구와 단열 드럼·앞쪽 닫힘 덮개·높은 받침
+glass_pipe_warmer|유리 불대 예열기|679E82|C5A16C|앞면에 여러 불대 끝을 거는 좁은 가열함과 지지 랙
+glass_pipe_cooler|유리 불대 냉각기|789ABD|C77E70|물이 되돌아오는 통 위의 V형 관 받침과 물 분사관·발판
+glass_pipe_yoke|유리 불대 회전 받침|A58CC2|75ACA0|높이 조절 기둥 위 두 작은 회전 롤러와 삼각 받침발
+glass_blow_hose|유리 불대 송기 호스|70A6A0|D8A25F|큰 곡선 호스 끝의 회전 연결구와 별도 입마개
+glass_lipper|유리 입구 성형 리퍼|C38A65|81A5C0|끝이 둥글어진 목제 원뿔과 뒤쪽 가는 긴 손잡이
+glass_crimper|유리 물결무늬 집게|9A7DBA|D1AF63|물결 이가 맞물리는 넓은 두 성형 턱과 벌어진 손잡이
+glass_prunt_stamp|유리 장식 압인 도구|62A09C|C77B91|동심원 무늬가 새겨진 작은 원판과 뒤쪽 수직 손잡이
+glass_lampwork_torch|유리 램프워킹 버너|6D91BA|D18E61|다공 노즐 몸체와 두 유량 조절 밸브·기울기 지지대
+glass_bead_mandrel|유리 구슬 성형 심봉|B19B5F|7BA6B6|이형제 피복 구간을 가진 심봉 주위를 감싼 구슬 성형부
+glass_bead_roller|유리 구슬 홈 성형기|7D9E8D|CA8D9F|서로 다른 직경의 오목한 긴 홈이 있는 흑연 블록
+glass_graphite_reamer|유리 입구 흑연 리머|A986B0|73A79F|길쭉한 검은 원뿔 끝과 금속 칼라·목제 손잡이
+glass_murrine_cutter|무리네 유리봉 절단기|C3A365|778FC1|작은 받침 위 수직 절단날과 지렛대 손잡이·유리봉 정렬 홈
+glass_cane_pickup_plate|유리 케인 배열판|6E9FAF|CE9A6E|낮은 가장자리 턱 안에 평행하게 배열한 여러 색 유리 막대
+glass_carry_fork|완성 유리 운반 포크|AE7C87|82A89D|긴 자루 끝의 U형 받침과 내열 접촉부·뒤쪽 손잡이
+glass_knockoff_station|유리 분리 작업 받침|758FB9|C1A361|폐유리 수거함 위의 좁은 충격 받침과 아래 열린 수거 공간
+glass_foot_clapper|유리 잔 받침 성형 클래퍼|C18B60|779EAD|한쪽 경첩으로 연결된 두 목제 판과 잔 줄기가 지나는 구멍
+glass_hand_press|유리 소형 압형 집게|8A7DB4|C79968|양쪽 음각 금형 턱과 회전축·교차하는 긴 압착 손잡이
+glass_grabber|유리 다발 집게|65A5A1|C27F69|중앙 슬라이드 고리에서 벌어진 세 갈래 곡선 지지 팔
+'''
+DATA={}
+for row in ROWS.strip().splitlines():
+    k,n,a,s,f=row.split('|');assert k not in DATA;DATA[k]=(n,a,s,f)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b18_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
+COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
+FEATURES=MappingProxyType({k:v[3] for k,v in DATA.items()})
+SUBJECT_THEMES=MappingProxyType({k:'glass_hotshop' for k in DATA})
+EVENT_KINDS={}
+REFERENCES=['https://libanswers.cmog.org/faq/143658','https://info.cmog.org/frequently-asked-questions','https://www.carlodona.com/en/misc-tools/','https://toolsforglass.com/Crimps-And-Prunts.html','https://toyamaglass.ac.jp/uploads/fc/ea/%E5%AF%8C%E5%B1%B1%E3%82%AC%E3%83%A9%E3%82%B9%E5%B7%A5%E6%88%BF%E3%81%AE%E8%A8%AD%E5%82%99%E4%B8%80%E8%A6%A7_2023.pdf','https://www.hotglassalley.com/s/glassipedia-hot-glass-alley.pdf']
+SOURCE_INFO={k:{'kind':'authored_glassworking_tools','topic_fit':v[3],'source':'47차 자체 제작 유리 공방 도구 메시','license':'프로젝트 라이선스','references':REFERENCES,'visual_convention':'형태 설명용 색과 개방·절개 모형입니다. 작업 온도·연료 연결·실제 사용 절차나 특정 제품을 재현하지 않습니다.'} for k,v in DATA.items()}
+
+def rotated(b,fn,angles,offset=(0,0,0)):
+    # Public local angles are X/Y/Z. Legacy _pose expects Z/X/Y.
+    first=len(b.parts);fn();x,y,z=angles;_pose(b,first,z,x,y)
+    for (v,ix),*rest in b.parts[first:]:v[:,:3]+=offset
+
+def ringtool(b,p,r=8,c='a'):
+    b.O(p,r,1.5,c,'xy')
+def hollow_bowl(b,p,r,h,c='t'):
+    b.L(p,[(0,-h),(r*.8,-h),(r,-h*.5),(r,0),(r*.85,0),(r*.7,-h*.6),(0,-h*.65)],c)
+def feet(b,y=-25,w=40,d=28):
+    for x in (-w/2,w/2):
+        for z in (-d/2,d/2):b.B((x,y,z),(3,32,3),'m')
+def arc_plate(b,z,c):
+    # A split plate with a real stem aperture, rather than a painted circle.
+    for x in (-13,13):b.B((x,0,z),(15,28,3),c)
+    for y in (-10,10):b.B((0,y,z),(12,8,3),c)
+
+def geometry(spec,color,base_parts=None):
+    n,a,s,f=DATA[spec.key];b=_Builder(_linear(a));b.colors.update(a=_linear(a),s=_linear(s),m=_linear('BCC9CF'),d=_linear('28343E'),w=_linear('E4E3CE'),t=_linear('98704B'),g=_linear('D3AF62'),v=_linear('75BCCA'),r=_linear('D27955'),p=_linear('B184C3'))
+    k=spec.key
+    if k=='glass_blowpipe':
+        rotated(b,lambda:pipe(b,(0,0,0),2,66,.65,'m'),(0,0,math.pi/2),(0,0,0));b.R((-30,0,0),(-18,0,0),2.2,'a');b.O((31,0,0),3.1,.7,'s','yz');b.O((-33,0,0),2.2,.5,'d','yz')
+    elif k=='glass_punty':
+        b.R((-34,-3,0),(24,3,0),1.7,'m');b.E((29,3,0),(8,5,5),'v');b.R((-33,-3,0),(-21,-2,0),2.2,'a');b.O((20,3,0),2.7,.8,'s','yz')
+    elif k=='glass_marver':
+        b.B((0,8,0),(57,4,40),'m');feet(b,-10,50,34);b.B((0,-20,-15),(50,3,3),'s');b.R((-23,-24,-15),(23,5,-15),1.4,'a');b.R((23,-24,15),(-23,5,15),1.4,'a')
+    elif k=='glass_wood_block':
+        hollow_bowl(b,(-9,4,0),17,19,'t');b.R((5,-5,0),(32,8,0),3,'a');b.O((31,8,0),3,.6,'s','yz');b.B((-10,-18,0),(25,3,20),'s')
+    elif k=='glass_jacks':
+        pts=[(12*math.cos(t),19+12*math.sin(t),0) for t in np.linspace(0,math.pi,24)];rodpath(b,pts,1.8,'a')
+        for side in (-1,1):b.R((side*12,19,0),(side*6,-25,0),1.6,'m');b.B((side*5,-22,0),(2.6,14,4),'s')
+    elif k=='glass_diamond_shears':
+        for side in (-1,1):
+            ringtool(b,(side*11,-21,0),8,'a');b.R((side*8,-14,0),(-side*2,0,0),1.5,'m');b.R((-side*2,0,0),(side*13,16,0),2,'m');b.R((side*13,16,0),(0,29,0),2,'s')
+        b.E((0,0,1),(3,3,2),'d')
+    elif k=='glass_soffietta':
+        rodpath(b,[(-30,10,0),(-10,10,0),(4,5,0),(12,-8,0)],1.4,'m');rotated(b,lambda:b.L((0,0,0),[(0,0),(2,0),(12,-13),(10,-13),(1,-2),(0,-2)],'s'),(0,0,-.3),(13,-8,0));b.O((-30,10,0),2,.6,'a','yz')
+    elif k=='glass_optic_mold':
+        pipe(b,(0,0,0),20,29,3,'g');b.C((0,-17,0),23,5,'a')
+        for t in np.linspace(0,math.tau,13)[:-1]:b.R((16*math.cos(t),-12,16*math.sin(t)),(16*math.cos(t),14,16*math.sin(t)),1.5,'s')
+    elif k=='glassblower_bench':
+        b.B((0,-4,0),(38,5,35),'t');feet(b,-21,33,29)
+        for x in (-23,23):b.R((x,-16,-16),(x,13,-16),2,'a');b.R((x,13,-22),(x,13,31),2,'m')
+        b.B((0,-25,-5),(36,2,29),'s');b.R((-15,-24,14),(15,-24,14),1.5,'a')
+    elif k=='glass_reheating_furnace':
+        rotated(b,lambda:pipe(b,(0,0,0),23,42,6,'a'),(math.pi/2,0,0),(0,8,0));b.O((0,8,22),18,2,'w','xy');b.O((0,8,17),13,2,'r','xy');b.B((0,8,-24),(38,36,4),'d');feet(b,-22,35,29)
+        rotated(b,lambda:b.B((0,0,0),(19,31,3),'s'),(0,.8,0),(27,8,27));b.R((18,8,23),(33,8,24),1.7,'m')
+    elif k=='glass_pipe_warmer':
+        b.B((0,6,0),(48,24,21),'a');b.B((0,5,11),(43,13,1),'d');b.B((0,-16,10),(53,4,17),'s')
+        for x in (-18,-9,0,9,18):b.R((x,-9,17),(x,8,3),1.3,'m');b.E((x,7,12),(2.2,2.2,1),'r')
+        for x in (-20,20):b.R((x,-28,-7),(x,0,-7),2,'m');b.B((x,-29,0),(12,3,28),'s')
+    elif k=='glass_pipe_cooler':
+        b.L((0,-10,0),[(0,-16),(17,-16),(19,8),(16,8),(14,-13),(0,-13)],'a')
+        for side in (-1,1):rotated(b,lambda:b.B((0,0,0),(42,2,12),'s'),(side*.6,0,0),(0,3,side*4))
+        rodpath(b,[(-15,-7,-12),(-15,14,-12),(0,14,-12),(0,10,0)],1.4,'m');b.B((20,-24,22),(14,3,18),'d');rodpath(b,[(20,-23,20),(19,-24,-6),(-12,-20,-9)],1,'d')
+    elif k=='glass_pipe_yoke':
+        b.R((0,-25,0),(0,17,0),2,'a');b.C((0,-3,0),4,9,'s')
+        for t in (0,2.094,4.189):b.R((0,-20,0),(23*math.cos(t),-30,23*math.sin(t)),1.7,'m')
+        for side in (-1,1):b.R((0,15,0),(side*10,24,0),1.5,'m');rotated(b,lambda:b.C((0,0,0),4,9,'d'),(math.pi/2,0,0),(side*10,24,0))
+    elif k=='glass_blow_hose':
+        pts=[(22*math.cos(t),17*math.sin(t),3*math.sin(2*t)) for t in np.linspace(.25,5.55,60)];rodpath(b,pts,2,'a');b.C((19,2,0),4,11,'m');b.C((19,9,0),2,5,'s');b.R((16,-12,-2),(30,-18,-2),2,'s');b.O((30,-18,-2),2.5,.6,'w','yz')
+    elif k=='glass_lipper':
+        b.L((0,-7,0),[(0,-22),(2,-20),(12,5),(11,9),(0,9)],'t');b.R((0,2,0),(0,28,0),2.3,'a');b.O((0,5,0),4,.7,'s','xz')
+    elif k=='glass_crimper':
+        for side in (-1,1):
+            b.R((side*10,-26,0),(side*3,1,0),1.8,'a');b.R((side*3,1,0),(side*7,14,0),2,'m');b.B((side*8,19,0),(5,12,18),'s')
+            for z in np.linspace(-7,7,6):b.E((side*5,19,z),(2,5,1),'m')
+        b.E((0,1,0),(3,3,3),'d')
+    elif k=='glass_prunt_stamp':
+        rotated(b,lambda:b.C((0,0,0),18,4,'g'),(math.pi/2,0,0),(0,-5,0))
+        for r in (4,8,12,16):b.O((0,-5,3),r,.7,'s','xy')
+        b.R((0,-5,-3),(0,-5,-27),3,'m');b.E((0,-5,-30),(6,5,7),'a')
+    elif k=='glass_lampwork_torch':
+        b.B((0,-22,0),(36,4,29),'a');b.R((0,-20,0),(0,0,0),4,'m');rotated(b,lambda:b.C((0,0,0),9,26,'s'),(.9,0,0),(0,8,0))
+        for x in (-4,0,4):
+            for y in (-3,2):b.E((x,17+y*.3,11+y*.5),(1,1,1),'d')
+        for x in (-13,13):b.R((0,2,0),(x,2,0),2,'m');b.E((x,3,0),(4,2,4),'r' if x<0 else 'v');rodpath(b,[(x,0,0),(x,-7,-10),(x,-16,-14)],1.4,'d')
+    elif k=='glass_bead_mandrel':
+        b.R((-35,0,0),(35,0,0),1.1,'m');b.R((-12,0,0),(22,0,0),1.7,'w');b.E((6,0,0),(10,9,9),'v')
+        for t in np.linspace(0,math.tau,9)[:-1]:b.E((6,9*math.cos(t),9*math.sin(t)),(2,1.5,1.5),'p')
+        b.R((-34,0,0),(-23,0,0),1.9,'a')
+    elif k=='glass_bead_roller':
+        b.B((0,-9,0),(51,7,38),'d')
+        for z,r in ((-12,2.5),(0,4),(13,6)):
+            for t in np.linspace(math.pi,2*math.pi,17):b.R((-23,-2+r*math.sin(t),z+r*math.cos(t)),(23,-2+r*math.sin(t),z+r*math.cos(t)),.7,'a')
+        b.B((-28,-5,0),(6,12,38),'s')
+    elif k=='glass_graphite_reamer':
+        b.L((0,8,0),[(0,30),(8,-1),(8,-8),(0,-8)],'d');b.C((0,-4,0),5,9,'m');b.L((0,-19,0),[(0,-15),(4,-14),(6,-8),(5,10),(0,11)],'t');b.O((0,-9,0),5,.8,'s','xz')
+    elif k=='glass_murrine_cutter':
+        b.B((0,-20,0),(49,5,34),'a');b.B((0,-15,0),(42,4,4),'s');b.R((-20,-12,-9),(-20,18,-9),2,'m');b.R((20,-12,-9),(20,18,-9),2,'m');b.B((0,16,-9),(45,3,4),'m');b.B((0,0,-2),(25,15,2),'d');b.R((0,5,-3),(0,24,-3),2,'m');b.R((0,24,-3),(27,31,-3),2,'s');b.R((-17,-12,0),(18,-12,0),2,'v')
+    elif k=='glass_cane_pickup_plate':
+        b.B((0,-5,0),(53,3,41),'m')
+        for x in (-27,27):b.B((x,-2,0),(2,5,41),'a')
+        for z in (-21,21):b.B((0,-2,z),(53,5,2),'s')
+        for i,x in enumerate(range(-21,23,6)):b.R((x,-1,-16),(x,-1,16),2,['r','v','p','w'][i%4])
+    elif k=='glass_carry_fork':
+        b.R((-32,0,0),(12,0,0),2,'m');b.R((-32,0,0),(-22,0,0),3,'t')
+        for side in (-1,1):rodpath(b,[(10,0,0),(17,0,side*9),(31,0,side*9)],1.6,'s');b.R((21,0,side*9),(32,0,side*9),2.5,'w')
+    elif k=='glass_knockoff_station':
+        b.B((0,-25,0),(41,3,32),'s')
+        for x in (-21,21):b.B((x,-10,0),(2,30,32),'a')
+        b.B((0,-10,-16),(41,30,2),'a');b.B((0,-18,16),(41,15,2),'d');b.R((-23,9,5),(23,9,5),3,'t')
+        for x,z in ((-9,3),(5,-4),(11,7),(-8,-8)):b.P([(x-4,-22),(x+4,-21),(x,-15)],1,'v')
+    elif k=='glass_foot_clapper':
+        arc_plate(b,0,'t');rotated(b,lambda:arc_plate(b,0,'a'),(.7,0,0),(0,17,0));b.R((-20,15,0),(20,15,0),1.4,'s')
+        for x in (-13,13):b.B((x,-20,0),(9,18,4),'t')
+    elif k=='glass_hand_press':
+        for side in (-1,1):
+            b.R((side*14,-28,0),(-side*3,0,0),2,'a');b.R((-side*3,0,0),(side*10,15,0),2,'m');b.B((side*10,21,0),(6,16,19),'g');b.E((side*6,21,0),(1.4,5,6),'d');b.R((side*10,-26,0),(side*15,-27,0),2,'s')
+        b.E((0,0,1),(4,4,2),'s')
+    elif k=='glass_grabber':
+        b.R((0,-30,0),(0,8,0),2,'m');b.C((0,5,0),5,6,'a')
+        for t in (0,2.094,4.189):
+            u=np.array((math.cos(t),0,math.sin(t)));pts=[tuple(u*4+np.array((0,5,0))),tuple(u*19+np.array((0,22,0))),tuple(u*13+np.array((0,31,0)))];rodpath(b,pts,1.7,'s');b.E(pts[-1],(2,3,2),'w')
+        b.E((0,-32,0),(4,5,4),'a')
+    else:raise KeyError(k)
+    _pose(b,0,.08,.43,-.21)
+    xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2;scale=69/max(xyz.max(0)-xyz.min(0));result=[]
+    for (v,ix),co,m,r in b.parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),co,m,r))
+    return result
--- before/src/decade_objects_b19_46.py
+++ after/src/decade_objects_b19_46.py
@@ -0,0 +1,187 @@
+"""Explicit sand-foundry tooling and preparation equipment; no prior furnaces."""
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_objects_b02_46 import _Builder
+from decade_objects_b08_46 import _linear,_pose
+from decade_objects_b16_46 import pipe,rodpath,rotated
+
+ROWS='''
+foundry_flask|모래 주형틀|548F91|CD9F63|위아래로 분리된 빈 사각 틀·위치 맞춤 핀·옆 손잡이
+foundry_matchplate|주조용 매치플레이트 모형|A77C65|78A6A2|양면 모형을 받치는 판·부품 윤곽·금속이 흐를 길의 돌출 모형
+foundry_core_box|중자 제작 상자|7E8EBD|C49A65|내부 성형 공간이 열린 두 조각 상자와 맞춤 핀
+foundry_sand_core|주조용 모래 중자|C4AE7D|8B735D|주물 안의 빈 공간을 만드는 굽은 모래 몸체와 양끝 지지부
+foundry_gating_tree|주형 속 금속 유로|BC865B|DFB77E|위의 주입 컵·수직 탕구·수평 러너·옆의 얇은 입구
+foundry_feeder_sleeve|주조용 압탕 슬리브|C6BC9A|8DAB9E|주물이 굳을 때 금속을 보충하는 두꺼운 내화 원통의 열린 속
+foundry_foam_filter|주조용 다공질 필터|7E8B98|C3B9A1|주입 금속을 거르는 세라믹 블록의 열린 그물 같은 구멍
+foundry_sprue_pin|탕구 구멍 성형봉|AC7D67|799BAE|아래로 가늘어지는 긴 원뿔 봉과 위의 손잡이
+foundry_chaplet|주조용 중자 받침쇠|729C9A|CFA85D|두 지지 판 사이를 연결하는 짧은 금속 기둥
+foundry_chill|주조용 냉금|778BA8|B4C2C8|금속이 국부적으로 빨리 굳게 하는 굽은 금속 삽입물과 뒤쪽 냉각 리브
+foundry_strickle|주형 모양 긁개|B59361|83A89C|기둥을 중심으로 모래 표면을 깎는 회전 자루와 곡선 단면 판
+foundry_draw_spike|주조 모형 인출봉|A17C9F|B9AC74|목제 모형에 박아 당기는 뾰족한 나사 끝과 가로 손잡이
+foundry_vent_wire|주형 가스 구멍 바늘|70A6A5|C5A56D|가늘고 긴 관통 바늘과 위쪽 고리 손잡이
+foundry_slick|주형 표면 다듬개|B58B74|829AB6|좁은 목의 양끝에 달린 평평한 잎날과 둥근 숟가락 날
+foundry_pneumatic_rammer|모래 다짐 공기 해머|789CB9|D2A359|공기 밸브·원통 해머·아래 넓은 다짐 발과 옆 호스
+foundry_sand_slinger|모래 투사 충전기|BF9455|729CA7|높은 회전 지지대의 꺾인 투사 암·원심 헤드·위쪽 모래 투입부
+foundry_sand_muller|주형 모래 혼련기|789D89|C2A16E|열린 원형 통 안의 두 무거운 바퀴와 모래를 긁는 날
+foundry_core_shooter|중자 모래 사출기|8C82B5|C9A66A|위 압력 저장통·모래 주입 헤드·아래 분리되는 중자 상자
+foundry_jolt_squeeze|주형 모래 압축 성형기|658FA7|C39676|수직 가이드 안의 압축판·아래 진동 테이블·옆 공기 실린더
+foundry_flask_turnover|주형틀 반전 장치|9A7C9F|BFA76D|양쪽 받침 기둥 사이에서 사각 주형틀을 돌리는 수평 축
+foundry_mold_closer|모래 주형 맞춤 장치|6D9C99|C3A26B|위 주형을 내리는 네 안내 기둥과 위아래 틀의 정렬 공간
+foundry_bottom_pour_ladle|바닥 주입식 주물 래들|B47B68|839EAC|내화재를 댄 큰 열린 용기·바닥 출구·위아래로 움직이는 마개 봉
+foundry_shakeout_grid|주형 모래 털기 격자|8399B7|C8A16B|스프링으로 받친 두꺼운 격자 테이블과 아래 모래 수거 깔때기
+foundry_sand_lump_breaker|주형 모래 덩어리 분쇄기|A78D69|75A2A4|위 투입함 아래 서로 마주 도는 이 달린 두 회전체와 배출구
+foundry_fluidized_cooler|주형 모래 유동층 냉각기|6998AD|CDA263|긴 냉각 통 아래 공기 분배층과 위 배기 후드·옆 송풍관
+foundry_sand_transporter|주형 모래 공기 이송통|8E9E70|C69775|압력 용기의 아래 원뿔 출구·상부 밸브·옆 공기 배관
+foundry_permeability_tester|주형 모래 통기도 검사기|7E99BA|CCAE71|공기 저장 종·시편 원통·압력 눈금 관을 연결한 검사대
+foundry_compression_tester|주형 모래 압축강도 검사기|A88B9F|7DAAA2|수평 압축 축 사이의 모래 시편과 옆 힘 표시부
+foundry_hardness_gauge|주형 표면 경도계|7FA79F|C99F70|둥근 눈금 몸체 아래 모래 표면을 누르는 세 접촉 발과 가운데 탐침
+foundry_wet_tensile_tester|주형 모래 습윤 인장 검사기|AA876C|7F9CAE|수직 시편 관 위 가열판과 아래 분리되는 인장 고리·힘 표시부
+foundry_compactability_tester|주형 모래 다짐도 검사기|8D88B2|B7AE77|시편 원통을 누르는 추·안내 축·높이 변화를 읽는 긴 눈금 자
+'''
+DATA={r.split('|')[0]:r.split('|')[1:] for r in ROWS.strip().splitlines()}
+SUBJECTS={k:ObjectSpec(k,v[0],'특집','decade_objects_b19_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()}
+COLORS={k:s.color for k,s in SUBJECTS.items()};FEATURES={k:v[3] for k,v in DATA.items()}
+SUBJECT_THEMES={k:'sand_foundry_process' for k in DATA};EVENT_KINDS={}
+REFERENCES=['https://www.afsinc.org/metalcasting-terms','https://www.simpsongroup.com/laboratory-testing/','https://www.simpsongroup.com/sand-solutions/','https://www.kuenkel-wagner.com/products_en/sand-preparation_en/finished-sand-preparation_en/?lang=en','https://www.foseco.com/en/products/feeding-systems','https://www.foseco.com/en/products/filters-and-gating-systems/filters-for-non-ferrous-castings']
+SOURCE_INFO={k:{'kind':'authored_sand_foundry_equipment','topic_fit':v[3],'source':'47차 자체 제작 모래 주조 공정 모형','license':'프로젝트 라이선스','references':REFERENCES,'visual_convention':'기능을 읽기 위한 개방·분리·절개 모형과 부품 구분용 색입니다. 실제 제품의 치수, 작업 순서, 온도나 안전 설정을 재현하지 않습니다.'} for k,v in DATA.items()}
+
+def frame(b,p,w,d,h=5,c='a'):
+    x,y,z=p
+    for side in (-1,1):b.B((x+side*w/2,y,z),(3,h,d+3),c);b.B((x,y,z+side*d/2),(w,h,3),c)
+
+def feet(b,width=36,depth=28,y=-28,top=-10):
+    for x in (-width/2,width/2):
+        for z in (-depth/2,depth/2):b.R((x,y,z),(x,top,z),1.7,'m')
+
+def hopper(b,p,w=30,d=25,h=15,c='a'):
+    x,y,z=p
+    for t in np.linspace(0,1,7):frame(b,(x,y-t*h,z),w*(1-t*.75),d*(1-t*.75),h/6+1,c)
+
+def dial(b,p,r=9):
+    x,y,z=p;b.E(p,(r,r,1.5),'w');b.O((x,y,z+1.5),r,.7,'d','xy');b.R((x,y,z+2),(x+r*.5,y+r*.55,z+2),.5,'d')
+    for t in np.linspace(-.7,math.pi+1,10):b.R((x+r*.75*math.cos(t),y+r*.75*math.sin(t),z+2),(x+r*.9*math.cos(t),y+r*.9*math.sin(t),z+2),.25,'d')
+
+def moldbox(b,p=(0,0,0),w=40,d=30,h=14):
+    frame(b,p,w,d,h);x,y,z=p;b.B((x,y-h/2,z),(w-3,2,d-3),'t')
+    for sign in (-1,1):b.R((x+sign*(w/2+2),y,z-5),(x+sign*(w/2+7),y,z-5),1,'m');b.R((x+sign*(w/2+7),y,z-5),(x+sign*(w/2+7),y,z+5),1,'m');b.R((x+sign*(w/2+7),y,z+5),(x+sign*(w/2+2),y,z+5),1,'m')
+
+def geometry(spec,color,base_parts=None):
+    name,a,s,feature=DATA[spec.key];b=_Builder(_linear(a));b.colors.update(a=_linear(a),s=_linear(s),m=_linear('B5C3C9'),d=_linear('34434B'),w=_linear('E0D8C2'),t=_linear('BAA77F'),r=_linear('AA5F51'),g=_linear('C6AA65'))
+    k=spec.key
+    if k=='foundry_flask':
+        moldbox(b,(0,-12,0),42,31,11);rotated(b,lambda:moldbox(b,(0,0,0),42,31,11),(.25,0,0),(0,13,-5))
+        for x in (-19,19):b.R((x,-6,13),(x,5,13),1,'m')
+    elif k=='foundry_matchplate':
+        b.B((0,-4,0),(57,4,43),'m');b.C((-8,2,0),12,9,'a');b.B((10,1,0),(22,8,10),'a');b.C((20,1,0),7,8,'a')
+        rodpath(b,[(-23,0,-14),(-23,0,13),(10,0,13),(10,0,4)],1.5,'s')
+        for x in (-25,25):b.C((x,0,16),2,7,'d')
+    elif k=='foundry_core_box':
+        for sign in (-1,1):
+            x=sign*17;b.B((x,-5,0),(24,7,46),'a')
+            for z in (-24,24):b.B((x,3,z),(25,12,4),'s')
+            b.B((x+sign*12,3,0),(3,12,45),'s');b.B((x+sign*5,3,0),(7,12,17),'a')
+        b.R((-28,10,-15),(-28,17,-15),1.2,'m');b.R((28,10,15),(28,17,15),1.2,'m')
+    elif k=='foundry_sand_core':
+        rodpath(b,[(-27,-10,0),(-15,-10,0),(-12,10,0),(6,19,0),(22,10,0),(26,-5,0)],5,'t')
+        b.B((-28,-10,0),(10,15,14),'s');b.B((27,-7,0),(12,17,14),'s')
+        for x,y in [(-15,-7),(-10,10),(8,18),(22,8)]:b.E((x,y,4),(2,1,1),'w')
+    elif k=='foundry_gating_tree':
+        b.L((-19,21,0),[(3,-9),(3,0),(11,8),(10,10),(2,1),(2,-9)],'a');b.R((-19,12,0),(-19,-18,0),2.6,'s');b.R((-19,-18,0),(25,-18,0),3,'a')
+        for x in (-10,5,20):b.B((x,-13,0),(5,11,3),'s');b.B((x,0,0),(10,16,8),'a');b.C((x,13,0),4,10,'g')
+    elif k=='foundry_feeder_sleeve':
+        pipe(b,(0,0,0),18,43,5,'t');b.O((0,-22,0),18,2,'w','xz');b.O((0,22,0),18,2,'s','xz')
+        for j in range(12):a=j*math.tau/12;b.R((18.2*math.cos(a),-17,18.2*math.sin(a)),(18.2*math.cos(a),17,18.2*math.sin(a)),.45,'w')
+    elif k=='foundry_foam_filter':
+        for layer in range(4):
+            for row in range(8):
+                points=[(-26+j*6.5,-10+layer*6+math.sin(j+row)*1.5,-24+row*6.5) for j in range(9)];rodpath(b,points,.85,'t')
+            for col in range(9):rodpath(b,[(-26+col*6.5,-10+layer*6+math.sin(col+j)*1.5,-24+j*6.5) for j in range(8)],.85,'s' if layer==3 else 't')
+    elif k=='foundry_sprue_pin':
+        b.L((0,-2,0),[(0,-31),(2,-31),(5,27),(0,27)],'a');b.R((-14,27,0),(14,27,0),2,'s');b.C((0,24,0),7,3,'m')
+    elif k=='foundry_chaplet':
+        for y in (-11,11):b.B((0,y,0),(29,2,25),'a')
+        b.R((0,-10,0),(0,10,0),3,'m')
+        for x in (-11,11):b.B((x,12,0),(1,1,23),'s')
+    elif k=='foundry_chill':
+        for j in range(11):
+            a=-.8+j*.16;rotated(b,lambda:b.B((0,0,0),(5,24,9),'a'),(0,a,0),(22*math.sin(a),0,22*math.cos(a)))
+        for j in range(6):b.B((-15+j*6,0,29),(2,27,11),'m')
+    elif k=='foundry_strickle':
+        b.C((-19,-29,0),8,4,'s');b.R((-19,-27,0),(-19,31,0),1.8,'m');b.R((-19,24,0),(25,24,0),1.7,'m')
+        for j in range(10):x=-12+j*4;b.B((x,7+6*math.sin(j*.3),0),(4.2,25-12*math.sin(j*.3),3),'a')
+    elif k=='foundry_draw_spike':
+        b.R((0,-30,0),(0,23,0),1.5,'m');b.R((-16,23,0),(16,23,0),2.3,'a')
+        for j in range(14):b.O((0,-29+j*.8,0),1.9,.3,'s','xz')
+    elif k=='foundry_vent_wire':
+        b.R((0,-34,0),(0,19,0),.7,'m');b.O((0,26,0),7,1.5,'a','xy');b.R((0,18,0),(0,20,0),1,'m')
+    elif k=='foundry_slick':
+        b.R((-29,0,0),(25,0,0),1.3,'m');b.E((-31,0,0),(9,1.5,5),'a');b.B((29,0,0),(12,1.6,5),'s');b.R((-10,0,0),(10,0,0),2.5,'t')
+    elif k=='foundry_pneumatic_rammer':
+        b.C((0,8,0),7,29,'a');b.C((0,-16,0),2.8,20,'m');b.C((0,-29,0),10,5,'s');b.R((-12,23,0),(12,23,0),1.7,'m');b.C((0,24,0),4,4,'s')
+        rodpath(b,[(6,18,0),(20,18,0),(24,5,0),(20,-8,0)],1,'d')
+    elif k=='foundry_sand_slinger':
+        b.B((-17,-29,0),(26,5,27),'s');b.C((-17,-11,0),5,32,'a');b.R((-17,6,0),(4,22,0),3,'m');b.R((4,22,0),(28,10,0),3,'a');b.E((28,6,0),(9,8,7),'s');b.B((31,-2,0),(7,9,8),'m');hopper(b,(-16,24,-4),16,18,13,'a')
+    elif k=='foundry_sand_muller':
+        pipe(b,(0,-8,0),28,23,2,'a');b.C((0,-21,0),28,3,'s');b.R((0,-18,0),(0,20,0),2,'m');b.R((-17,4,0),(17,4,0),1.7,'m')
+        for x in (-15,15):rotated(b,lambda:b.C((0,0,0),10,7,'d'),(0,0,math.pi/2),(x,-7,0))
+        b.R((0,1,0),(20,-14,12),1.2,'m');b.B((21,-14,12),(5,4,10),'m');feet(b,34,28,-35,-22)
+    elif k=='foundry_core_shooter':
+        b.B((0,-30,0),(47,4,35),'s')
+        for x in (-18,18):b.R((x,-28,-10),(x,26,-10),2,'m')
+        b.C((0,28,0),13,21,'a');b.B((0,11,0),(28,8,25),'s');b.C((0,4,0),3,8,'m');b.B((-9,-8,0),(17,17,25),'a');b.B((12,-8,0),(17,17,25),'a');b.B((0,-20,0),(37,5,31),'m')
+    elif k=='foundry_jolt_squeeze':
+        b.B((0,-29,0),(46,7,35),'a');b.C((0,-18,0),8,15,'m');b.B((0,-8,0),(40,5,32),'s');moldbox(b,(0,0,0),28,24,10)
+        for x in (-19,19):b.R((x,-26,-10),(x,31,-10),2,'m')
+        b.B((0,31,-8),(45,7,25),'a');b.C((0,21,0),7,15,'s');b.B((0,11,0),(32,4,27),'m')
+    elif k=='foundry_flask_turnover':
+        b.B((0,-28,0),(63,4,31),'s')
+        for x in (-28,28):b.B((x,-6,0),(5,43,18),'a');b.R((x,13,0),(x*.65,13,0),2.3,'m')
+        rotated(b,lambda:moldbox(b,(0,0,0),35,28,13),(.65,0,0),(0,13,0));rotated(b,lambda:b.C((0,0,0),8,8,'s'),(0,0,math.pi/2),(31,13,0))
+    elif k=='foundry_mold_closer':
+        b.B((0,-26,0),(48,5,39),'s');moldbox(b,(0,-16,0),32,26,10);moldbox(b,(0,9,0),32,26,10)
+        for x in (-20,20):
+            for z in (-16,16):b.R((x,-24,z),(x,29,z),1.6,'m')
+        b.B((0,29,0),(47,4,38),'a');b.C((0,21,0),5,12,'m')
+    elif k=='foundry_bottom_pour_ladle':
+        b.L((0,0,0),[(4,-21),(15,-20),(21,23),(17,23),(11,-16),(4,-16),(4,-21)],'a');b.L((0,0,0),[(11,-15),(17,23),(15,23),(9,-13),(4,-13)],'t');b.R((0,-22,0),(0,36,0),1.5,'m');b.C((0,-23,0),3,6,'s')

```
