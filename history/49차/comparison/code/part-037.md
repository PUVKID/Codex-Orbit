# Full comparison

[Index](README.md) · [Previous](part-036.md) · [Next](part-038.md)

```diff
+    if k in DATA:raise ValueError(k)
+    DATA[k]=(n,t,a,s,m,tuple(map(float,p.split(','))),feature,recipe)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b10_'+k,'#'+v[2],1,1,32,40,v[6]) for k,v in DATA.items()})
+COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
+SUBJECT_THEMES=MappingProxyType({k:'envelope' for k in DATA})
+EVENT_KINDS={}
+SOURCE_INFO={k:{'kind':'authored_structural_interpretation','note':'단면과 조립을 알아보기 위한 창작 픽셀 모형입니다. 치수·성능을 보증하는 설계 도면이 아닙니다.'} for k in DATA}
+SOURCE_INFO['hollow_clay_block']['references']=['https://www.gobrick.com/media/file/41-hollow-brick-masonry.pdf']
+SOURCE_INFO['channel_glass_profile']['references']=['https://www.pilkington.com/en/gbl/architectural-and-technical-glass/product-categories/glass-systems/pilkington-profilit']
+SOURCE_INFO['cross_laminated_timber_panel']['references']=['https://research.fs.usda.gov/fpl/wood-handbook']
+def geometry(spec,color,base_parts=None):
+    n,t,a,s,m,pose,feature,recipe=DATA[spec.key];b=_Builder(_linear(a))
+    b.colors.update(a=_linear(a),s=_linear(s),m=_linear(m),d=_linear('293138'),w=_linear('E7E2CB'),r=_linear('BD624C'),g=_linear('D3AF67'),b=_linear('7FB5BD'),v=_linear('779F8A'),t=_linear('795744'))
+    for command in recipe.split(';'):
+        command=command.strip()
+        if command.startswith('HONEYCOMB '):
+            args=command.split();args.pop(4);command=' '.join(args)
+        if spec.key=='tensile_membrane_canopy' and command.startswith('F '):continue
+        if spec.key=='clay_pantile' and command.startswith(('F ','T ')):continue
+        if spec.key=='terrazzo_floor_tile' and command.startswith('P '):
+            args=command.split();points=[tuple(map(float,p.split(','))) for p in args[3].split('/')]
+            _face(b,[(x,2.1,z) for x,z in points],args[4]);continue
+        _command(b,command)
+    if spec.key=='tensile_membrane_canopy':
+        xs=np.linspace(-34,34,13);zs=np.linspace(-26,26,13)
+        point=lambda x,z:(x,17+12*x*z/(34*26),z)
+        for x,u in zip(xs,xs[1:]):
+            for z,v in zip(zs,zs[1:]):_face(b,[point(x,z),point(u,z),point(u,v),point(x,v)],'w')
+        for edge in [[point(x,-26) for x in xs],[point(x,26) for x in xs],[point(-34,z) for z in zs],[point(34,z) for z in zs]]:b.add(b.tube(edge,.6,False,8),c='s')
+    if spec.key=='clay_pantile':
+        xs=np.linspace(-32,32,33);ys=lambda x:9*math.sin((x+24)*math.tau/64)
+        for x,u in zip(xs,xs[1:]):
+            _face(b,[(x,ys(x),-28),(u,ys(u),-28),(u,ys(u),28),(x,ys(x),28)],'a')
+            _face(b,[(x,ys(x)-3,-28),(x,ys(x)-3,28),(u,ys(u)-3,28),(u,ys(u)-3,-28)],'s')
+            for z in (-28,28):_face(b,[(x,ys(x),z),(x,ys(x)-3,z),(u,ys(u)-3,z),(u,ys(u),z)],'s')
+    _pose(b,0,*pose)
+    return [(mesh,c,.74 if tuple(c)==b.colors['m'] else .02,.26 if tuple(c)==b.colors['m'] else .67) for mesh,c,_,__ in b.parts]
--- before/src/decade_objects_b11_46.py
+++ after/src/decade_objects_b11_46.py
@@ -0,0 +1,63 @@
+"""Thirty authored surveying and ground-measurement apparatus illustrations."""
+from types import MappingProxyType
+from calendar_catalog import ObjectSpec
+from decade_objects_b02_46 import _Builder
+from decade_objects_b08_46 import _command,_pose,_linear
+VERSION='46.visual.2'
+ROWS=r'''
+automatic_optical_level|자동 광학 레벨|survey|B39B50|416D79|BFCACD|-.10,.37,-.24|받침 위 짧은 수평 망원경·초점 손잡이와 보정기 하우징|C 0,-26,0 25 6 s;C 0,-17,0 15 12 a;B 0,-1,0 32,22,28 a;PIPE 0,7,0 z 55 11 8 a;O 0,7,30 12 2 m xy;C 0,-32,0 12 7 m;E 20,1,0 5,5,5 d;B 0,-37,0 48,4,36 s;E -17,-29,12 4,4,4 m;E 17,-29,12 4,4,4 m
+rotary_laser_level|회전 레이저 레벨|survey|B14C3D|364E63|BFCACD|.03,.41,.27|보호 기둥 안 회전 헤드와 사각 전자 본체·높이 조절 받침|B 0,-12,0 39,32,35 a;B 0,7,0 43,6,39 s;B 0,31,0 43,6,39 s;R -17,9,-15 -17,29,-15 2 m;R 17,9,-15 17,29,-15 2 m;R -17,9,15 -17,29,15 2 m;R 17,9,15 17,29,15 2 m;C 0,16,0 12 11 s;B 0,20,0 21,5,15 a;E 0,20,9 4,3,1 w;B 0,-9,19 18,10,2 d;C 0,-32,0 20 6 m
+survey_plane_table|평판 측량대|survey|D0A46C|5B8190|BDC9CD|.03,.46,-.24|회전 가능한 넓은 도판과 중앙 삼각 지지·접은 지형 도면|B 0,13,0 79,5,59 a;B 0,17,0 61,1,43 w;R -24,18,-12 9,18,9 .6 s;R 9,18,9 25,18,1 .6 s;R -15,18,16 22,18,-15 .6 s;C 0,7,0 14 8 m;R 0,3,0 -27,-40,-23 2 s;R 0,3,0 28,-40,-22 2 s;R 0,3,0 0,-40,29 2 s;B 24,19,0 6,3,39 s
+sighting_alidade|시준 앨리데이드|survey|C7A357|647F8D|BFCACD|.03,.48,.28|길쭉한 눈금자 양끝의 시준판과 접힌 가늠 구멍|B 0,-10,0 80,4,14 a;B -34,7,0 4,34,14 a;B 34,7,0 4,34,14 a;B -37,13,0 2,11,5 d;B 37,13,0 2,11,5 d;R -28,-7,-5 -28,-7,5 .5 s;R -18,-7,-5 -18,-7,1 .5 s;R -8,-7,-5 -8,-7,5 .5 s;R 2,-7,-5 2,-7,1 .5 s;R 12,-7,-5 12,-7,5 .5 s;R 22,-7,-5 22,-7,1 .5 s
+groma_survey_cross|그로마 측량 십자대|survey|9D7B52|476D7B|BBC8CA|-.02,.40,-.27|기둥에서 비껴난 십자 팔과 네 끝의 수직 추|R -9,-40,0 -9,24,0 3 t;R -9,22,0 8,28,0 2.5 a;R -25,28,0 39,28,0 1.7 a;R 7,28,-29 7,28,29 1.7 a;R -25,28,0 -25,-2,0 .6 s;R 39,28,0 39,-2,0 .6 s;R 7,28,-29 7,-2,-29 .6 s;R 7,28,29 7,-2,29 .6 s;S -25,-2,0,3/-25,-10,0,.2 m;S 39,-2,0,3/39,-10,0,.2 m;S 7,-2,-29,3/7,-10,-29,.2 m;S 7,-2,29,3/7,-10,29,.2 m
+chorobates_level|코로바테스 수평 측정대|survey|B99864|527B84|BAC8CB|.03,.45,.25|긴 수평 받침과 양쪽 다리·대각 버팀 및 수직추|B 0,16,0 88,7,25 a;B -35,-5,0 7,40,22 t;B 35,-5,0 7,40,22 t;R -34,-21,-10 28,11,-10 1.5 s;R 34,-21,-10 -28,11,-10 1.5 s;B 0,21,0 76,2,9 s;B 0,23,0 70,1,4 b;R -35,17,13 -35,-12,13 .5 m;R 35,17,13 35,-12,13 .5 m;S -35,-12,13,3/-35,-20,13,.2 m;S 35,-12,13,3/35,-20,13,.2 m
+gunters_survey_chain|건터 측량 쇠사슬|survey|A98657|456E7C|B5C4C9|.03,.56,-.25|여러 짧은 철선 링크와 양끝 손잡이·거리 표식|O -36,0,0 8 1.5 a xz;O 36,0,0 8 1.5 a xz;T -28,0,0/-22,0,-4/-16,0,0/-22,0,4/-28,0,0 1 m;T -16,0,0/-10,0,-4/-4,0,0/-10,0,4/-16,0,0 1 m;T -4,0,0/2,0,-4/8,0,0/2,0,4/-4,0,0 1 m;T 8,0,0/14,0,-4/20,0,0/14,0,4/8,0,0 1 m;T 20,0,0/26,0,-4/32,0,0/26,0,4/20,0,0 1 m;B -9,0,9 7,2,10 a;B 15,0,9 7,2,10 a
+survey_ranging_rod|측량 표척 폴|survey|C85643|DAD8BE|B6C8CD|-.12,.30,.25|멀리 보이는 교대 색 막대와 뾰족한 지면 고정 끝|R 0,-37,0 0,-19,0 3.3 a;R 0,-19,0 0,-1,0 3.3 w;R 0,-1,0 0,17,0 3.3 a;R 0,17,0 0,35,0 3.3 w;S 0,-36,0,3/0,-47,0,.1 m;E 0,37,0 3,3,3 a;R 0,-10,0 -19,-38,-10 1.2 s;R 0,-10,0 19,-38,-10 1.2 s;R 0,-10,0 0,-38,18 1.2 s
+surveyor_plumb_bob|측량용 다림추|survey|BE9B54|587A87|B8C7CB|-.17,.36,-.23|끈이 연결된 회전체 몸통·분리된 캡과 날카로운 끝|L 0,-5,0 0,-28/12,-9/12,15/8,23/0,23 a;C 0,22,0 6 6 m;R 0,25,0 0,43,0 .6 s;O 0,45,0 5 .8 s xy;O 0,14,0 12 1 s xz;O 0,9,0 12 1 s xz
+survey_tribrach|측량기 정준대|survey|4C8C87|D2AE65|BAC9CD|.03,.47,.27|삼각 바닥·세 정준 나사와 중앙 잠금 소켓|P 0 7 -31,-18/31,-18/0,34 a;O 0,0,5 13 2 m xy;PIPE 0,0,0 z 16 11 7 m;C -23,-20,0 7 9 s;C 23,-20,0 7 9 s;C 0,24,0 7 9 s;R -23,-29,0 -23,-18,0 2 m;R 23,-29,0 23,-18,0 2 m;R 0,16,0 0,31,0 2 m;B 20,10,10 12,6,5 s
+gnss_survey_receiver|측량용 GNSS 수신기|survey|D7DCC7|427C89|C2CED0|-.09,.38,-.25|원반 안테나·방수 하우징과 폴에 붙인 데이터 수집기|E 0,25,0 25,9,25 w;C 0,21,0 24 7 a;C 0,14,0 13 9 s;R 0,-39,0 0,12,0 2.2 m;B 17,-9,4 16,26,6 s;B 17,-5,8 11,13,1 d;B 17,-17,8 10,4,1 a;R 0,-4,0 13,-4,2 1.5 m;E 0,27,24 2,1,1 b
+terrestrial_laser_scanner|지상 레이저 스캐너|survey|7BA560|3B5668|C0CDD0|.03,.40,.27|양쪽 손잡이 사이 회전 스캔 헤드·대물창과 소형 받침|B -18,8,0 10,48,28 a;B 18,8,0 10,48,28 a;B 0,-13,0 39,10,31 s;E 0,9,0 12,19,12 s;E 0,12,13 7,11,2 d;O 0,12,15 6 1 m xy;T -21,31,0/-21,41,0/21,41,0/21,31,0 2.5 a;C 0,-23,0 20 8 m;B 0,-30,0 44,5,36 s;R -15,-32,-10 -20,-42,-15 1.5 m;R 15,-32,-10 20,-42,-15 1.5 m;R 0,-32,12 0,-42,20 1.5 m
+abney_level|애브니 경사 측정기|survey|B99756|5B7D88|BBC9CC|.03,.42,-.26|짧은 시준 관 옆 반원 각도판·움직이는 수준기|B 0,-2,0 75,10,11 a;ARC 0,0,-8 25 3.14159 6.28318 2 s;R 0,0,-8 -17,-18,-8 1.6 m;B -14,-13,-8 17,4,5 b;O 0,0,-8 4 1 m xy;B -39,-2,0 5,15,15 s;B 39,-2,0 5,15,15 s;R -21,-10,-8 -17,-8,-8 .6 d;R 21,-10,-8 17,-8,-8 .6 d
+pendulum_clinometer|진자형 경사계|survey|B96649|D4B971|BBC8CC|.03,.39,.25|부채꼴 눈금판 안 자유롭게 늘어지는 추와 위쪽 기준면|P 0 7 -31,19/31,19/28,0/18,-22/0,-32/-18,-22/-28,0 a;ARC 0,8,5 26 3.5 5.9 1 s;R 0,13,7 0,-20,7 1.2 m;S 0,-18,7,4/0,-27,7,.2 m;B 0,23,0 70,5,15 s;R -18,-9,6 -15,-6,6 .7 w;R 18,-9,6 15,-6,6 .7 w;E 0,13,8 3,3,1 s
+polar_planimeter|극좌표 면적계|survey|B7974F|5C8791|BBC9CE|.03,.57,-.25|무거운 극점에서 꺾여 나가는 두 팔과 적분 바퀴·추적점|C -32,0,-12 10 6 a;R -32,4,-12 0,4,13 1.6 s;R 0,4,13 34,4,-13 1.6 a;E 0,4,13 4,3,4 m;B 18,4,0 15,9,10 s;O 19,4,7 5 1.2 m xy;B 18,10,0 12,2,7 w;R 34,5,-13 34,-4,-13 .8 m;E 34,-4,-13 2,1,2 s
+drafting_pantograph|지도 축척 팬터그래프|survey|C2A064|507E8C|B8C7CD|.03,.55,.26|평행사변형으로 연결된 네 긴 링크와 고정점·두 추적침|R -35,0,0 0,0,25 2 a;R 0,0,25 35,0,0 2 s;R 35,0,0 0,0,-25 2 a;R 0,0,-25 -35,0,0 2 s;R -35,0,0 -43,0,-7 2 a;C -35,0,0 6 5 m;E 0,0,25 4,2,4 m;E 35,0,0 4,2,4 m;E 0,0,-25 4,2,4 m;R 35,0,0 35,-13,0 1.1 m;R 0,0,25 0,-13,25 1.1 m;B -35,-6,0 15,6,15 s
+map_curvimeter|지도 곡선 거리계|survey|467C8B|D1B367|BAC8CE|-.12,.35,-.25|작은 추적 바퀴와 길게 이어진 손잡이·원형 누적 눈금|E 0,5,0 23,23,7 a;E 0,5,8 19,19,1 w;R 0,5,10 11,14,10 .8 d;O 0,-27,0 7 1.5 m xy;R 0,-16,0 0,-23,0 2 m;B 0,35,0 12,24,10 s;E 0,47,0 6,5,5 s;R -13,5,10 -9,5,10 .7 d;R 13,5,10 9,5,10 .7 d
+mirror_stereoscope|반사식 입체경|survey|8B6F98|C6B685|BCC9CE|.03,.47,.25|긴 접이식 지지대 위 두 접안부와 바깥쪽 반사 거울|B 0,9,0 70,5,11 a;B -12,18,0 13,13,13 s;B 12,18,0 13,13,13 s;O -12,25,0 6 1 m xz;O 12,25,0 6 1 m xz;P -27 2 -12,7/-6,18/6,7 s;P 27 2 -12,7/-6,18/6,7 s;B -35,4,0 9,18,25 m;B 35,4,0 9,18,25 m;R -30,8,-7 -37,-27,-15 1.8 m;R 30,8,-7 37,-27,-15 1.8 m;R -30,8,7 -37,-27,15 1.8 m;R 30,8,7 37,-27,15 1.8 m
+analogue_stereoplotter|아날로그 입체 도화기|survey|79918A|C7AF77|BAC8CE|.03,.43,-.26|쌍사진 투영 헤드·공간 링크와 아래 좌표 도화 테이블|B 0,-27,0 72,5,49 s;R -29,-24,-16 -29,26,-16 2 m;R 29,-24,-16 29,26,-16 2 m;B 0,27,-16 65,5,12 a;B -18,16,-8 17,15,19 a;B 18,16,-8 17,15,19 a;R -18,8,-8 -8,-17,10 1.2 m;R 18,8,-8 8,-17,10 1.2 m;B 0,-21,5 51,2,32 w;T -9,20,2/-9,10,13/0,10,18/9,10,13/9,20,2 1.5 m;O -31,-18,0 7 1.5 a yz;O 31,-18,0 7 1.5 a yz
+side_scan_sonar_towfish|측면 주사 소나 예인체|survey|C8AA42|3E6C83|BAC8CD|-.12,.39,.26|유선형 예인체의 양옆 긴 음향창과 뒤쪽 네 안정 날개|E 0,0,0 12,12,44 a;B -11,0,0 2,7,49 d;B 11,0,0 2,7,49 d;F 0,2,-21/0,29,-37/0,0,-39 s;F -2,0,-21/-29,0,-37/0,0,-39 s;F 2,0,-21/29,0,-37/0,0,-39 s;F 0,-2,-21/0,-23,-37/0,0,-39 s;T 0,10,8/0,24,5/0,24,-9/0,11,-9 1.5 m;R 0,24,0 0,39,8 1 m
+echo_sounder_transducer|측심기 음향 변환기|survey|9E614B|4D8F98|B8C7CD|-.14,.40,-.25|유선형 하우징 아래 넓은 음향면과 관통 장착축·케이블|E 0,0,0 20,12,35 a;E 0,-10,7 15,2,23 d;PIPE 0,22,-8 y 32 6 3 m;POLYTUBE 0,27,-8 6 6 12 6 s;T 0,39,-8/13,43,-8/24,36,-8/24,20,-8 1.4 b;B 0,12,-8 24,5,20 m
+ground_penetrating_radar_cart|지표 투과 레이더 카트|survey|C78D3B|3B6F85|BAC8CE|.03,.43,.27|네 바퀴 아래 안테나 상자와 비스듬한 손잡이·표시기|B 0,-17,0 49,12,57 a;R -30,-18,-19 30,-18,-19 2 m;R -30,-18,19 30,-18,19 2 m;O -29,-18,-19 9 3 d yz;O 29,-18,-19 9 3 d yz;O -29,-18,19 9 3 d yz;O 29,-18,19 9 3 d yz;T -19,-10,-18/-19,25,-28/-19,35,-15/19,35,-15/19,25,-28/19,-10,-18 2.2 m;B 0,29,-26 27,17,4 s;B 0,30,-23 21,11,1 d;B 0,-9,5 35,8,33 s
+geophone_sensor|지오폰 진동 센서|survey|B6744B|4A8B83|BBC9CD|-.12,.36,-.25|원통 케이스 안 코일·매달린 질량과 지면에 박는 스파이크|PIPE 0,7,0 y 42 19 16 a;B 0,29,0 40,5,40 s;C 0,3,0 10 17 m;HELIX 0,-10,0 12 4 7 1.2 s;R 0,-17,0 0,-31,0 3 m;S 0,-30,0,4/0,-46,0,.1 m;T 19,16,0/32,18,0/37,7,0/34,-4,0 1.5 b
+field_gravimeter|현장 중력계|survey|739D93|C8B075|BCCAD0|.03,.39,.27|단열 본체와 상부 현미경 접안·세 개의 정준 받침|B 0,-3,0 39,43,37 a;B 0,21,0 35,8,32 s;PIPE -9,32,0 y 17 6 4 m;E 12,27,0 5,5,5 d;B 0,0,20 24,12,2 d;B 0,-29,0 47,5,43 s;R -18,-31,-15 -18,-41,-15 2 m;R 18,-31,-15 18,-41,-15 2 m;R 0,-31,17 0,-41,17 2 m;O 11,23,10 4 1 m xz;T -20,17,-7/-28,17,-7/-28,-3,-7/-20,-3,-7 2 m
+borehole_inclinometer_probe|시추공 경사계 프로브|survey|D4B660|508091|BAC8CF|-.15,.33,-.27|길고 좁은 방수 탐침과 양끝의 서로 직각인 안내 바퀴|C 0,0,0 6 72 m;C 0,0,0 7 31 a;R -13,-27,0 13,-27,0 1.5 s;R 0,27,-13 0,27,13 1.5 s;O -13,-27,0 4 1.2 d xy;O 13,-27,0 4 1.2 d xy;O 0,27,-13 4 1.2 d yz;O 0,27,13 4 1.2 d yz;T 0,39,0/0,46,0/16,46,0 1.2 b
+wire_extensometer|와이어 변위계|survey|927AA5|D2B96D|BBC8CE|.03,.42,.26|드럼 본체에서 길게 나온 인장 와이어와 먼 쪽 기준 앵커|B -22,-5,0 29,27,25 a;O -22,-3,15 10 2 m xy;E -22,-3,16 6,6,1 s;R -6,-4,0 40,-4,0 .5 m;B 38,-13,0 16,5,20 s;R 38,-11,0 38,-1,0 2 m;B -22,12,0 32,5,28 s;B -22,17,0 16,5,12 d;R -32,-21,0 -32,-37,0 2 m;R -12,-21,0 -12,-37,0 2 m
+settlement_monitoring_plate|지반 침하 측정판|survey|C08444|578F97|B9C8CD|-.12,.36,-.24|넓은 지중 기준판과 수직 연장봉·외부 보호관 단면|B 0,-30,0 65,5,57 a;R 0,-27,0 0,41,0 3 m;PIPE 0,-5,0 y 50 10 7 s;O 0,22,0 11 2 a xz;B 0,43,0 16,4,16 a;B -24,-30,0 6,6,12 m;B 24,-30,0 6,6,12 m;R -8,-26,0 -8,19,0 .5 w
+survey_benchmark_disk|측량 기준점 표지|survey|BA9954|79948F|B7C8CB|.03,.52,.26|중앙 십자점과 기준 눈금이 새겨진 원반·땅속 고정 줄기|C 0,11,0 28 6 a;R 0,-32,0 0,8,0 4 m;O 0,15,0 23 1 s xz;R -8,15,0 8,15,0 .7 d;R 0,15,-8 0,15,8 .7 d;R -18,15,-10 -14,15,-8 .6 s;R 18,15,10 14,15,8 .6 s;R -10,15,18 -8,15,14 .6 s;R 10,15,-18 8,15,-14 .6 s;B 0,-25,0 23,5,8 s
+optical_square|광학 직각기|survey|B49A5A|4D8190|BAC8CE|-.10,.38,-.25|서로 직각을 보는 두 시창과 손잡이·접힌 경통|B 0,12,0 29,31,26 a;B 0,13,15 20,11,3 d;B 16,13,0 3,11,17 d;B 0,30,0 33,4,30 s;R 0,-32,0 0,-4,0 4 m;B 0,-36,0 13,7,13 s;R -10,27,-9 10,27,9 .7 w;B -16,12,0 3,12,7 s
+crack_displacement_gauge|균열 변위 표지계|survey|BD7869|7EADA9|BBC9CE|.03,.43,.26|양쪽 고정판이 겹치는 투명 눈금 영역과 서로 어긋난 십자선|B -22,-1,0 38,4,29 a;B 22,3,0 38,3,29 s;B 0,6,0 22,1,23 w;R -9,7,0 9,7,0 .5 d;R 0,7,-9 0,7,9 .5 d;R 2,8,-10 2,8,10 .6 r;R -10,8,3 10,8,3 .6 r;E -34,2,-8 2,1,2 m;E -34,2,8 2,1,2 m;E 34,6,-8 2,1,2 m;E 34,6,8 2,1,2 m
+'''
+DATA={}
+for row in ROWS.strip().splitlines():
+    k,n,t,a,s,m,p,feature,recipe=row.split('|')
+    if k in DATA:raise ValueError(k)
+    DATA[k]=(n,t,a,s,m,tuple(map(float,p.split(','))),feature,recipe)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b11_'+k,'#'+v[2],1,1,32,40,v[6]) for k,v in DATA.items()})
+COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
+SUBJECT_THEMES=MappingProxyType({k:'survey' for k in DATA})
+EVENT_KINDS={}
+SOURCE_INFO={k:{'kind':'authored_structural_interpretation','note':'장비의 특징을 알아보기 위한 단순화·절개가 포함된 픽셀 모형입니다. 측정 정확도나 역사적 복원 치수를 보증하지 않습니다.'} for k in DATA}
+SOURCE_INFO['groma_survey_cross']['references']=['https://collection.sciencemuseumgroup.org.uk/objects/co53187/groma-roughly-made']
+SOURCE_INFO['sighting_alidade']['references']=['https://collection.sciencemuseumgroup.org.uk/objects/co52740/alidade-surveying-instrument-european-1790-1810']
+SOURCE_INFO['terrestrial_laser_scanner']['references']=['https://www.swisstopo.admin.ch/en/laser-scanning']
+SOURCE_INFO['polar_planimeter']['references']=['https://pubs.usgs.gov/of/1963/0064/report.pdf']
+SOURCE_INFO['drafting_pantograph']['references']=['https://pubs.usgs.gov/of/1963/0064/report.pdf']
+def geometry(spec,color,base_parts=None):
+    n,t,a,s,m,pose,feature,recipe=DATA[spec.key];b=_Builder(_linear(a))
+    b.colors.update(a=_linear(a),s=_linear(s),m=_linear(m),d=_linear('25343B'),w=_linear('E5E1C9'),r=_linear('C05C43'),g=_linear('D3B164'),b=_linear('70A7B4'),v=_linear('6D9D84'),t=_linear('78563F'))
+    for command in recipe.split(';'):
+        command=command.strip()
+        if command.startswith('ARC '):
+            args=command.split();command=' '.join([args[0],*args[1].split(','),*args[2:]])
+        _command(b,command)
+    _pose(b,0,*pose)
+    return [(mesh,c,.72 if tuple(c)==b.colors['m'] else .02,.26 if tuple(c)==b.colors['m'] else .65) for mesh,c,_,__ in b.parts]
--- before/src/decade_objects_b12_46.py
+++ after/src/decade_objects_b12_46.py
@@ -0,0 +1,66 @@
+"""Individually assembled airport ground-support equipment and visual aids."""
+from types import MappingProxyType
+import math
+from calendar_catalog import ObjectSpec
+from decade_objects_b02_46 import _Builder
+from decade_objects_b08_46 import _command as primitive,_pose,_linear
+VERSION='46.visual.2'
+ROWS=r'''
+aircraft_towbar|항공기 견인봉|apron|D3AE43|4E7D8C|B9C8CD|.03,.49,-.26|양쪽 연결 헤드를 잇는 긴 봉·운반 바퀴와 전단 핀|R -42,0,0 35,0,0 3 a;T -42,0,-8/-34,0,-8/-34,0,8/-42,0,8 2 m;O 39,0,0 6 2 m xz;R -2,-6,-12 -2,-6,12 2 m;O -2,-6,-13 7 2 d xy;O -2,-6,13 7 2 d xy;B -20,4,0 10,5,7 s;R -20,3,0 -20,13,0 1 m
+towbarless_aircraft_tug|토우바리스 항공기 견인차|apron|D8DDCA|4C8C8B|BDC9CC|.03,.42,.27|낮은 차체 중앙에 앞바퀴를 받는 열린 포획 크래들과 운전석|B 0,-15,0 57,10,71 a;B -23,-2,11 11,20,43 s;B 23,-2,11 11,20,43 s;B 0,5,-22 51,24,27 a;B 0,19,-22 46,3,28 s;B 0,8,-6 35,13,2 b;B 0,-5,19 32,4,25 m;R -16,-2,30 -16,11,30 2 m;R 16,-2,30 16,11,30 2 m;WHEELS 29 -18 24 8;B -15,20,-20 6,2,6 r
+passenger_boarding_stairs|이동식 항공기 탑승 계단|apron|E4DDC8|548597|BFCBCE|.02,.44,-.25|높아지는 실제 계단과 양쪽 난간·상단 승강장|B 0,-27,0 46,5,76 s;B 0,-20,28 35,5,12 a;B 0,-12,17 35,5,12 a;B 0,-4,6 35,5,12 a;B 0,4,-5 35,5,12 a;B 0,12,-16 35,5,12 a;B 0,20,-28 42,5,22 a;R -20,-10,34 -20,39,-27 1.2 m;R 20,-10,34 20,39,-27 1.2 m;R -20,39,-27 -20,39,-39 1.2 m;R 20,39,-27 20,39,-39 1.2 m;R -19,-25,-30 -19,20,-30 1.5 m;R 19,-25,-30 19,20,-30 1.5 m;WHEELS 24 -28 24 6
+passenger_jet_bridge|여객 탑승교|apron|8EADB3|D5C69A|B9C8CD|.03,.43,.25|지지 기둥 위 길게 늘어난 연결 통로와 회전 접현 헤드|B -4,19,0 68,26,25 a;B -24,19,0 22,29,29 s;B 35,17,0 19,32,34 s;B 36,18,18 22,24,3 d;R -15,-29,0 -15,4,0 4 m;B -15,-31,0 25,5,31 m;R 22,-27,0 22,2,0 3 m;B 22,-28,0 16,6,35 a;O 22,-30,-20 6 2 d xy;O 22,-30,20 6 2 d xy;B -4,22,14 47,11,1 b
+airport_belt_loader|공항 벨트 로더|apron|C9A545|4D7F8D|BAC8CD|.03,.44,-.27|차대에서 비스듬히 올라가는 긴 수하물 벨트와 난간|B 0,-25,0 40,7,64 a;T -14,-17,32/-14,24,-35/14,24,-35/14,-17,32 2 s;F -12,-15,32/12,-15,32/12,25,-35/-12,25,-35 d;R -16,-5,30 -16,37,-35 1 m;R 16,-5,30 16,37,-35 1 m;R -12,-21,-19 -12,13,-19 2 m;R 12,-21,-19 12,13,-19 2 m;WHEELS 22 -25 22 7;B 24,-10,19 12,18,18 s
+uld_container_dolly|항공 화물 컨테이너 돌리|apron|819D69|D1B776|BAC8CD|.02,.48,.25|낮은 바퀴 프레임 위 회전 테이블·여러 롤러와 견인 혀|B 0,-12,0 66,5,55 a;O 0,-6,0 23 2 m xz;B 0,-1,0 60,4,49 s;R -25,3,-20 25,3,-20 1.5 m;R -25,3,-10 25,3,-10 1.5 m;R -25,3,0 25,3,0 1.5 m;R -25,3,10 25,3,10 1.5 m;R -25,3,20 25,3,20 1.5 m;R 0,-12,28 0,-12,46 2 a;O 0,-12,48 4 1.2 m xz;WHEELS 33 -17 18 6
+aircraft_uld_container|항공기 ULD 화물 컨테이너|apron|BECBC8|617E8C|C6D1D0|.02,.40,-.26|항공기 단면에 맞춘 비대칭 하단과 금속 리브·롤업 덮개|P 0 43 -32,-24/31,-24/31,29/-12,29/-32,8 a;B 0,-27,0 68,5,48 m;B 7,4,24 40,43,2 s;R -12,29,24 -12,-19,24 1 m;R 29,29,24 29,-19,24 1 m;R -10,-8,26 27,-8,26 .8 a;R -10,4,26 27,4,26 .8 a;R -10,16,26 27,16,26 .8 a;B 8,-15,27 11,4,2 d
+airport_high_loader|항공 화물 하이 로더|apron|BCA14B|4B8A87|BAC9CD|.02,.43,.27|넓은 상부 롤러 데크와 가위식 승강 링크·작은 운전석|B 0,-28,0 57,6,65 a;B 0,20,0 65,5,67 s;R -24,-24,-23 -24,17,23 2 m;R -24,-24,23 -24,17,-23 2 m;R 24,-24,-23 24,17,23 2 m;R 24,-24,23 24,17,-23 2 m;R -27,24,-24 27,24,-24 1.6 m;R -27,24,-12 27,24,-12 1.6 m;R -27,24,0 27,24,0 1.6 m;R -27,24,12 27,24,12 1.6 m;R -27,24,24 27,24,24 1.6 m;B 35,-10,15 13,27,25 a;B 35,5,15 15,3,26 s;WHEELS 30 -29 23 7
+aircraft_refuelling_vehicle|항공기 급유 차량|apron|D9DCCA|4D858A|BDCBCD|.02,.42,-.25|차대의 긴 탱크·급유 호스 릴과 별도 전면 운전실|B 0,-20,0 44,7,79 s;B 0,-3,27 41,30,26 a;B 0,13,27 43,4,27 a;B 0,2,42 29,13,1 b;E 0,-1,-14 23,20,28 a;O 25,-5,-12 12 2 m yz;HELIX 25,-11,-12 8 3 4 1.1 d;B 0,20,-14 28,4,16 m;WHEELS 25 -23 27 8;R -21,18,-29 21,18,-29 1 m
+airport_hydrant_pit|공항 급유 하이드런트 피트|apron|869A92|C7AF72|BDC9CD|.03,.48,.25|지하 상자 안 급유 밸브 커플러와 열린 경첩 뚜껑|B 0,-21,0 58,5,51 a;B -27,-5,0 4,31,51 a;B 27,-5,0 4,31,51 a;B 0,-5,-23 50,31,4 a;C 0,-7,0 12 18 m;C 0,5,0 16 7 s;R -15,10,0 15,10,0 2 m;B 0,24,-26 56,32,4 s;B 0,24,-23 40,3,2 a;R -20,-9,0 0,-9,0 5 m
+airport_ground_power_unit|항공기 지상 전원 장치|apron|4A8D86|D8BE74|BAC9CD|.02,.43,-.26|통풍 본체와 전력 케이블 릴·항공기용 커넥터를 단 견인차|B 0,-4,0 48,35,57 a;B 0,16,0 50,5,60 s;B 25,-1,0 2,17,36 d;R 27,-7,-14 27,-7,14 .6 m;R 27,-1,-14 27,-1,14 .6 m;R 27,5,-14 27,5,14 .6 m;O -27,-4,0 15 2 m yz;T -27,-5,12/-36,-18,21/-24,-26,32/0,-26,35 2.2 d;B 6,-26,35 16,7,8 s;R 0,-22,30 0,-22,44 2 m;WHEELS 25 -22 18 7
+aircraft_air_start_cart|항공기 공기 시동 장치|apron|B9914E|496B85|BAC8CD|.03,.41,.26|압축 공기 발생 본체와 큰 지름의 유연한 시동 호스|B 0,-6,0 48,29,57 a;B 0,11,0 47,6,57 s;C 0,22,-13 7 16 m;O 25,-4,4 12 2 s yz;T 20,-9,22/36,-14,28/31,-25,42/8,-27,44/-1,-18,35 5 d;PIPE -1,-17,35 y 8 7 5 m;B -25,-5,-10 2,18,25 d;WHEELS 25 -24 19 7;R 0,-22,-30 0,-22,-45 2 m
+airport_preconditioned_air|항공기 냉난방 공기 공급기|apron|8FA2B4|D5BD7D|BCCACD|.03,.43,-.26|열교환 본체의 큰 원형 송풍구와 굵게 접은 공조 덕트|B 0,-4,-5 51,37,47 a;B 0,17,-5 55,5,51 s;O 0,-3,21 15 2 m xy;E 0,-3,22 12,12,1 d;BLADES 0 -3 23 11 3 1.8 6 s;T 0,-3,27/0,-4,37/20,-13,42/31,-22,30/25,-24,13 7 b;B -27,0,-7 2,20,29 d;WHEELS 28 -24 16 7
+aircraft_lavatory_service_cart|항공기 화장실 정비 카트|apron|7F9D74|D2B67B|B8C8CC|.03,.42,.25|밀폐 수거 탱크와 별도 세척수 구획·굵은 배출 호스|B 0,-19,0 45,5,63 s;B 0,-1,-10 41,30,39 a;B 0,18,-10 38,5,37 a;B 0,-4,22 34,24,18 s;T 21,2,-18/34,-1,-11/35,-18,10/20,-20,31 3.5 d;PIPE 20,-18,31 y 8 5 3 m;E 0,20,-10 8,2,8 m;WHEELS 25 -23 21 6;R 0,-19,-33 0,-19,-46 2 m
+aircraft_potable_water_cart|항공기 음용수 보급 카트|apron|63A0B1|DFD6B3|BAC8CE|.03,.44,-.25|원통형 위생 탱크·밝은 보급 호스 릴과 보호 프레임|B 0,-22,0 46,5,62 s;E 0,-2,0 20,22,28 a;O 25,0,9 12 2 m yz;T 25,0,20/35,-9,30/26,-20,40/9,-21,36 2 b;R 0,22,-8 0,30,-8 4 m;C 0,31,-8 8 3 s;T -22,-17,-25/-22,29,-25/22,29,-25/22,-17,-25 1.5 m;WHEELS 25 -25 20 6;R 0,-22,33 0,-22,45 2 m
+aircraft_wheel_chocks|항공기 바퀴 고임목|apron|D6B642|534B40|BAC8CD|.02,.48,.24|두 삼각 쐐기를 잇는 잡아당기는 로프와 고무 미끄럼 홈|P -19 20 -22,-10/22,-10/11,10/-11,10 a;P 19 20 -22,-10/22,-10/11,10/-11,10 a;T -18,-1,-30/-31,3,-43/3,3,-46/22,-1,-30 1.4 s;R -12,10,-25 12,10,-25 .6 d;R -12,10,13 12,10,13 .6 d
+jet_engine_inlet_cover|제트 엔진 흡입구 덮개|apron|BC5B4A|D5BD83|BAC8CC|-.16,.37,-.24|원형 방수 덮개의 두꺼운 테두리·손잡이와 긴 경고 띠|C 0,0,0 30 5 a;O 0,3,0 29 2 s xz;T -11,5,0/-11,13,0/11,13,0/11,5,0 1.8 d;B 0,-23,0 7,43,1 r;R -20,4,-14 20,4,14 .7 s;R -20,4,14 20,4,-14 .7 s
+pitot_probe_cover|피토관 보호 덮개|apron|C74F43|D7BD7D|B6C6CB|-.15,.37,.25|가늘고 긴 보호 슬리브와 아래로 늘어지는 제거 경고 띠|PIPE 0,15,0 y 44 6 4 a;E 0,37,0 6,3,6 a;T 5,15,0/16,13,0/17,4,0 1.2 s;B 17,-18,0 9,45,1 r;B 17,-20,1 5,24,.5 w
+aircraft_grounding_reel|항공기 접지 케이블 릴|apron|D1AE51|4E7D87|B9C8CC|.03,.43,-.26|지지 프레임 안 케이블 드럼과 길게 뽑은 접지 집게|B 0,-22,0 42,5,34 s;R -16,-20,0 -16,9,0 2 m;R 16,-20,0 16,9,0 2 m;O -17,4,0 17 2 a yz;O 17,4,0 17 2 a yz;R -15,4,0 15,4,0 11 d;T 13,4,11/28,-10,17/39,-19,10/40,-19,-4 1.1 m;T 40,-19,-4/34,-15,-13/39,-22,-20 1.4 s;T 40,-19,-4/44,-15,-13/39,-22,-20 1.4 s;R -18,4,0 -29,4,0 2 m;R -29,4,0 -29,13,0 2 m
+airport_blast_deflector|항공기 제트 분사 방호벽|apron|889E96|D1BB81|BCC9CD|.03,.45,.25|기울어진 여러 방호 패널과 뒤쪽 삼각 버팀·앵커 발|F -39,-20,-5/39,-20,-5/39,27,-20/-39,27,-20 a;R -26,-21,-4 -26,27,-20 1.5 m;R 0,-21,-4 0,27,-20 1.5 m;R 26,-21,-4 26,27,-20 1.5 m;R -26,22,-18 -26,-23,24 2 s;R 26,22,-18 26,-23,24 2 s;B -26,-25,10 17,4,44 s;B 26,-25,10 17,4,44 s;R -38,0,-12 38,0,-12 1 m;R -38,14,-16 38,14,-16 1 m
+aircraft_docking_guidance|항공기 주기 유도 표시기|apron|D1BB63|466D80|B8C8CD|-.10,.36,-.24|높은 기둥 위 검은 정지 안내판·거리 센서와 중심 정렬 표시|R 0,-38,0 0,23,0 3 m;B 0,28,0 48,28,13 a;B 0,29,8 40,21,2 d;B 0,30,10 3,15,1 v;B -12,30,10 6,3,1 r;B 12,30,10 6,3,1 r;E 0,13,8 5,3,2 b;B 0,-42,0 31,5,27 s
+airport_papi_lights|정밀 진입각 지시등|apron|D5DBCE|648593|BAC8CE|.02,.48,.26|한 줄의 네 광학 상자와 빨강·흰색 진입각 표시|B -30,1,0 15,12,19 a;B -10,1,0 15,12,19 a;B 10,1,0 15,12,19 a;B 30,1,0 15,12,19 a;E -30,2,11 5,4,1 r;E -10,2,11 5,4,1 r;E 10,2,11 5,4,1 w;E 30,2,11 5,4,1 w;R -30,-6,0 -30,-18,0 1.6 m;R -10,-6,0 -10,-18,0 1.6 m;R 10,-6,0 10,-18,0 1.6 m;R 30,-6,0 30,-18,0 1.6 m;B 0,-21,0 86,3,27 s
+airport_windsock|공항 바람자루|apron|CB7547|E1D5B5|B6C7CB|-.04,.39,-.25|높은 회전 고리에서 옆으로 뻗는 점점 좁아지는 줄무늬 자루|R -20,-40,0 -20,29,0 2 m;O -20,27,0 12 1.1 m yz;S -20,27,0,12/-7,24,0,10 a;S -7,24,0,10/6,21,0,8 w;S 6,21,0,8/19,19,0,6 a;S 19,19,0,6/31,18,0,4 w;S 31,18,0,4/40,17,0,2 a;B -20,-42,0 25,4,25 s
+aircraft_deicing_truck|항공기 제빙 차량|apron|96A26D|D3B16D|BAC8CD|.02,.42,.26|전용 탱크 차대 위 접힌 붐·작업 바스켓과 분사 노즐|B 0,-24,0 44,6,72 s;B 0,-8,25 39,25,25 a;B 0,7,25 41,3,27 a;B 0,-3,39 29,12,1 b;B 0,-6,-15 40,27,39 a;R -10,9,-12 -10,34,-1 4 s;R -10,34,-1 17,44,11 3.2 m;B 22,37,16 18,5,20 s;T 14,40,7/14,50,7/31,50,7/31,40,7 1 m;R 28,47,14 40,52,24 1.2 m;WHEELS 25 -27 24 8
+aircraft_maintenance_dock|항공기 정비 도크|apron|8C9BA8|C9B580|BAC9CE|.03,.43,-.25|기체 측면을 따라 열린 U형 발판과 난간·넓은 지지 다리|B -27,13,0 19,5,65 a;B 27,13,0 19,5,65 a;B 0,13,-28 40,5,13 a;R -34,-30,-22 -34,11,-22 2 m;R 34,-30,-22 34,11,-22 2 m;R -34,-30,22 -34,11,22 2 m;R 34,-30,22 34,11,22 2 m;T -36,16,30/-36,32,30/-36,32,-33/36,32,-33/36,32,30/36,16,30 1.2 s;R -18,15,-32 -18,32,-32 1 m;R 18,15,-32 18,32,-32 1 m;B -34,-32,0 16,4,62 s;B 34,-32,0 16,4,62 s
+engine_service_platform|항공기 엔진 작업 발판|apron|B69452|538994|BAC8CE|.02,.42,.26|곡선 엔진을 감싸는 오목한 작업면과 가위식 높이 조절부|B 0,-28,0 58,5,50 s;B -22,19,0 16,4,52 a;B 22,19,0 16,4,52 a;B 0,19,-22 33,4,9 a;R -22,-24,-18 -22,16,18 2 m;R -22,-24,18 -22,16,-18 2 m;R 22,-24,-18 22,16,18 2 m;R 22,-24,18 22,16,-18 2 m;T -29,22,23/-29,35,23/-29,35,-26/29,35,-26/29,35,23/29,22,23 1.1 m;WHEELS 30 -30 18 5
+aircraft_nitrogen_service|항공기 질소 보급 카트|apron|527B8D|D4B67E|BCC9CE|.03,.42,-.25|긴 고압 용기 두 개·보호 랙과 압력 조정 패널 및 호스|B 0,-28,0 48,5,60 s;C -12,-3,0 8 46 a;C 12,-3,0 8 46 a;E -12,21,0 8,5,8 a;E 12,21,0 8,5,8 a;R -12,25,0 -12,32,0 2 m;R 12,25,0 12,32,0 2 m;B 0,34,0 35,5,18 s;E -8,37,6 5,5,1 w;E 8,37,6 5,5,1 w;T 18,32,0/32,25,0/32,-8,12/18,-14,21 1.4 d;WHEELS 25 -30 19 6
+aircraft_engine_wash_cart|항공기 엔진 세척 카트|apron|9A789E|D2B47D|BAC8CE|.03,.44,.26|세척액 탱크·펌프와 멀리 뻗는 분사 랜스 고정대|B 0,-24,0 48,5,60 s;C -10,-1,-9 13 40 a;B 15,-10,12 20,17,27 s;O 26,-6,12 7 1 m yz;T 19,2,12/35,12,22/35,32,3 1.7 b;R 35,32,3 35,39,-15 1.1 m;E -10,21,-9 7,2,7 m;T -22,-20,-24/-22,29,-24/22,29,-24/22,-20,-24 1.5 m;WHEELS 25 -27 20 6
+aircraft_tripod_jack|항공기 삼각 지지 잭|apron|BAA053|4D8791|B8C8CD|-.05,.38,-.25|높은 유압 실린더와 넓게 벌린 세 다리·상부 받침점|PIPE 0,0,0 y 49 9 6 a;R 0,3,0 0,38,0 4 m;E 0,40,0 6,3,6 s;R 0,13,0 -29,-30,-19 3 s;R 0,13,0 29,-30,-19 3 s;R 0,13,0 0,-30,32 3 s;B -29,-33,-19 16,5,15 m;B 29,-33,-19 16,5,15 m;B 0,-33,32 16,5,15 m;R -28,-22,-18 28,-22,-18 1 m;R 28,-22,-18 0,-22,31 1 m;R 0,-22,31 -28,-22,-18 1 m;R 8,-4,0 21,-4,0 1.7 m
+airport_inset_runway_light|활주로 매립형 등화|apron|ACB7B2|5D8791|BFCBCD|.03,.49,.26|낮은 원형 하우징과 서로 마주 보는 광학 창·체결 볼트|C 0,-3,0 30 10 m;C 0,3,0 26 4 a;B 0,7,-15 18,6,7 s;B 0,7,15 18,6,7 s;B 0,8,-19 12,3,1 w;B 0,8,19 12,3,1 r;E -21,7,0 3,1,3 d;E 21,7,0 3,1,3 d;E -15,7,-16 2,1,2 d;E 15,7,16 2,1,2 d;O 0,-9,0 20 1.2 s xz
+aircraft_wheel_change_trolley|항공기 바퀴 교환 돌리|apron|6F997E|D3B778|BAC8CE|.03,.43,-.26|바퀴를 아래에서 받치는 평행 롤러와 열린 포크·인양 손잡이|B -22,-20,0 10,6,56 a;B 22,-20,0 10,6,56 a;B 0,-20,-24 36,6,9 a;R -20,-12,-16 20,-12,-16 4 m;R -20,-12,16 20,-12,16 4 m;R -23,-17,-25 -23,24,-30 2 m;R 23,-17,-25 23,24,-30 2 m;R -23,24,-30 23,24,-30 2 m;WHEELS 26 -25 20 5;PIPE 0,-10,-24 y 20 5 3 s;R 0,0,-24 0,14,-24 2 m
+'''
+DATA={}
+for row in ROWS.strip().splitlines():
+    k,n,t,a,s,m,p,feature,recipe=row.split('|')
+    if k in DATA:raise ValueError(k)
+    DATA[k]=(n,t,a,s,m,tuple(map(float,p.split(','))),feature,recipe)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b12_'+k,'#'+v[2],1,1,32,40,v[6]) for k,v in DATA.items()})
+COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
+SUBJECT_THEMES=MappingProxyType({k:'apron' for k in DATA})
+EVENT_KINDS={}
+SOURCE_INFO={k:{'kind':'authored_structural_interpretation','topic_fit':v[6],'note':'공항 지상지원 장비의 식별 구조를 표현한 창작 픽셀 모형. 시공·정비용 치수 도면이 아닙니다.','references':['https://media.corporate-ir.net/media_files/irol/22/222529/JBT_Product_overview.pdf']} for k,v in DATA.items()}
+for k in ('airport_papi_lights','airport_windsock','airport_inset_runway_light'):
+    SOURCE_INFO[k]['references']=['https://www.faa.gov/air_traffic/publications/atpubs/AIM/aim0201.html']
+def geometry(spec,color,base_parts=None):
+    n,t,a,s,m,pose,feature,recipe=DATA[spec.key];b=_Builder(_linear(a))
+    b.colors.update(a=_linear(a),s=_linear(s),m=_linear(m),d=_linear('263239'),w=_linear('E7E4D3'),r=_linear('BC5143'),g=_linear('D6AF58'),b=_linear('719DAA'),v=_linear('74AD83'),t=_linear('795B45'))
+    for command in recipe.split(';'):
+        args=command.strip().split()
+        if args[0]=='WHEELS':
+            x,y,z,r=map(float,args[1:])
+            for side in (-1,1):
+                for end in (-1,1):
+                    p=(side*x,y,end*z);b.O(p,r*.72,r*.28,'d','yz');start=len(b.parts);b.C((0,0,0),r*.43,2,'m');_pose(b,start,0,0,math.pi/2)
+                    for mesh,*_ in b.parts[start:]:mesh[0][:,:3]+=(p[0]+side*r*.2,p[1],p[2])
+        else:primitive(b,command.strip())
+    _pose(b,0,*pose)
+    return [(mesh,c,.72 if tuple(c)==b.colors['m'] else .02,.26 if tuple(c)==b.colors['m'] else .65) for mesh,c,_,__ in b.parts]
--- before/src/decade_objects_b13_46.py
+++ after/src/decade_objects_b13_46.py
@@ -0,0 +1,63 @@
+"""Individually authored ceramic-studio equipment; no recolored variants."""
+from types import MappingProxyType
+from calendar_catalog import ObjectSpec
+from decade_objects_b02_46 import _Builder
+from decade_objects_b08_46 import _command, _pose, _linear
+
+ROWS=r'''
+pottery_wheel|도예 물레|36AFA1|F1D796|수평 회전판·흙받이·페달이 있는 성형 장치|C 0,8,0 32 5 m;O 0,6,0 38 3 a xz;C 0,-8,0 15 26 a;B 0,-24,0 55,5,45 s;R -22,-25,-17 -26,-39,-22 3 d;R 22,-25,-17 26,-39,-22 3 d;R 0,-25,18 0,-39,25 3 d;B 38,-34,22 17,5,25 d;T 12,-20,0/31,-25,8/38,-33,12 1 d;O 0,12,0 21 .6 s xz
+ceramic_slab_roller|점토 판 성형 롤러|D36F47|F0D8AB|평평한 긴 작업대 위 가로 롤러와 큰 수동 바퀴|B 0,-4,0 57,5,76 s;R -27,-6,-30 -27,-37,-30 2 a;R 27,-6,-30 27,-37,-30 2 a;R -27,-6,30 -27,-37,30 2 a;R 27,-6,30 27,-37,30 2 a;R -27,6,0 27,6,0 9 m;B -31,5,0 7,24,14 a;B 31,5,0 7,24,14 a;O 39,6,0 16 2 a yz;R 39,-10,0 39,22,0 1 m;R 39,6,-16 39,6,16 1 m;B 0,0,17 39,3,24 t
+clay_pug_mill|점토 토련기|6488C3|E2C06D|혼합 호퍼·수평 나사실과 원통 점토 배출구|B 0,-18,0 62,7,41 s;R -25,-21,-13 -25,-37,-13 2 m;R 25,-21,13 25,-37,13 2 m;R -26,0,0 27,0,0 12 a;B -12,16,0 27,17,24 a;F -27,25,-17/3,25,-17/-2,13,-9/-22,13,-9 s;F -27,25,17/3,25,17/-2,13,9/-22,13,9 s;PIPE 36,0,0 x 20 10 7 m;R 40,0,0 50,0,0 6 t;B -30,-1,0 18,22,29 d
+wall_clay_extruder|벽걸이 점토 압출기|C95B91|E6D3A2|수직 점토 통·누름 피스톤과 긴 지렛대|B 0,0,-12 21,73,5 s;PIPE 0,1,0 y 45 12 9 a;C 0,27,0 13 4 m;R 0,29,0 0,44,0 3 m;R 0,42,0 38,24,0 3 s;E 40,23,0 7,4,4 d;B 0,-24,0 27,5,24 m;S 0,-27,0,5/0,-37,0,5/6,-45,0,5 t;B 0,-40,-12 29,5,19 a
+clay_cutoff_wire|점토 절단 와이어|E3AC4F|647D93|양 끝의 나무 손잡이를 잇는 얇고 휜 절단 줄|C -32,0,0 5 34 t;C 32,0,0 5 34 t;T -32,0,4/-21,-5,8/0,-10,10/21,-5,8/32,0,4 .65 m;O -32,1,0 5 .7 a xz;O 32,1,0 5 .7 a xz
+pottery_loop_tool|도예 굽 깎기 도구|67AA67|CF9B56|손잡이 끝에 빈 타원 금속 루프가 달린 절삭 도구|R 0,-38,0 0,8,0 4 t;R 0,8,0 0,17,0 2 m;T 0,17,0/-12,23,0/-15,36,0/0,43,0/15,36,0/12,23,0/0,17,0 1.5 m;O 0,-31,0 4 .8 a xz
+pottery_rib|도예 성형 리브|49B7C0|E8CC8E|곡선 가장자리와 표면 홈이 있는 얇은 성형판|P 0 3 -27,-12/-14,-25/10,-22/29,-5/23,18/0,27/-26,18 a;O -5,1,0 5 2 s xz;R -21,19,2 17,15,2 .8 s
+throwing_stick|도예 목 긴 성형 막대|A276C4|DFB776|좁은 목 안으로 들어가는 굽은 막대와 둥근 끝|T -10,-42,0/-10,-12,0/-8,15,0/1,33,0/17,38,0 3.2 t;E 18,38,0 7,5,7 a;O -10,-31,0 3.5 .8 s xz
+pottery_paddle|도예 두드림 패들|C88746|547F93|손잡이와 넓고 납작한 타격면·격자 자국|P 0 7 -15,1/-18,31/-9,42/10,42/18,31/14,1/4,-6/4,-38/-4,-38/-4,-6 t;R -12,18,5 12,18,5 .7 s;R -12,26,5 12,26,5 .7 s;R -10,34,5 10,34,5 .7 s;R -7,10,5 -7,37,5 .7 s;R 2,10,5 2,38,5 .7 s;R 10,12,5 10,35,5 .7 s
+potters_anvil|도예 안받침|5078AD|E0C49C|그릇 안을 받치는 둥근 버섯 머리와 짧은 손잡이|E 0,13,0 29,13,27 t;C 0,-10,0 7 30 a;E 0,-28,0 11,7,11 t;O 0,-4,0 8 1 s xz
+pottery_wheel_bat|물레 성형 받침판|D4BC61|77513F|물레 핀에 고정하는 원판과 두 결합 구멍|C 0,0,0 38 5 t;O -20,3,0 2 1 d xz;O 20,3,0 2 1 d xz;O 0,3,0 30 .5 s xz;B 0,-5,0 10,3,42 a
+pottery_trimming_chuck|도예 굽 깎기 척|B17891|D6C29A|목이 좁은 그릇을 뒤집어 받치는 속 빈 원추 받침|L 0,0,0 29,-28/29,-22/17,-16/12,22/12,28/8,28/8,18/12,-18/24,-24/24,-28/29,-28 a;O 0,28,0 10 2 s xz
+plaster_slip_cast_mold|이장 주입용 석고 주형|E6DFCF|64A79B|두 조각으로 분리된 석고 덩어리와 안쪽 용기 음각|P 0 37 -42,-32/-7,-32/-7,-27/-20,-23/-24,-12/-24,7/-13,17/-13,32/-42,32 w;P 0 37 42,-32/7,-32/7,-27/20,-23/24,-12/24,7/13,17/13,32/42,32 w;E -29,-17,20 3,3,2 a;E 29,18,20 3,3,2 a;B -35,0,-22 15,60,5 s;B 35,0,-22 15,60,5 s
+ceramic_jigger_machine|도자기 지거 성형기|CF554C|77B5AD|회전 석고판 위로 내리는 형판 팔과 수직 기둥|B 0,-31,0 62,7,48 a;R -23,-28,-12 -23,35,-12 5 m;R -23,33,-12 16,33,-12 3 m;R 16,33,-12 16,13,0 2 m;P 5 4 -4,12/4,12/12,3/24,1/24,-3/9,-1 a;C 10,-4,0 25 7 w;C 10,-18,0 12 21 s;R -23,35,-12 -36,22,9 2 s;E -37,21,10 4,4,4 d
+ceramic_electric_kiln|도예 전기 가마|4D9D91|DACBA9|열린 내화 벽체 안 발열선과 위로 젖힌 뚜껑|B 0,-29,0 64,5,57 s;B -28,0,0 8,53,55 a;B 28,0,0 8,53,55 a;B 0,0,-24 49,53,8 w;B 0,-24,0 50,5,45 w;R -20,-12,-18 20,-12,-18 1 r;R -20,0,-18 20,0,-18 1 r;R -20,12,-18 20,12,-18 1 r;B 0,37,-24 62,18,7 a;B 0,37,-19 46,11,4 w;B 36,9,0 10,25,20 s;B 42,14,2 1,7,10 d;R -22,-31,0 -22,-39,0 3 d;R 22,-31,0 22,-39,0 3 d
+kiln_tripod_stilt|가마용 삼발 받침|DD8459|9DBAAA|세 방향 내화 지지대 끝에 솟은 작은 금속 침|R 0,-3,0 -29,-3,18 4 w;R 0,-3,0 29,-3,18 4 w;R 0,-3,0 0,-3,-33 4 w;R -29,-2,18 -29,11,18 1 m;R 29,-2,18 29,11,18 1 m;R 0,-2,-33 0,11,-33 1 m;E 0,-3,0 9,5,9 a
+kiln_shelf|가마 선반판|7B9AC1|E4D4B8|열을 견디는 반원형 평판의 매끈한 위와 두꺼운 단면|P 0 6 -34,-20/34,-20/34,0/29,18/16,30/0,34/-16,30/-29,18/-34,0 w;R -25,-17,4 25,-17,4 1 a;R -24,-10,4 24,-10,4 .7 s
+kiln_post|가마 선반 지주|CFB58D|699A8E|선반을 층층이 받치는 속 빈 육각 내화 기둥|POLYTUBE 0,0,0 6 65 15 10 w;O 0,-29,0 14 1 a xz;O 0,29,0 14 1 a xz
+pyrometric_cone_pack|소성 온도 확인 콘 팩|C779A8|B2CDA9|내화 점토 받침 위 서로 다르게 휜 세 개의 열량 확인 콘|B 0,-22,0 59,7,25 t;S -20,-18,0,6/-20,-2,0,4/-20,20,0,.5 w;S 0,-18,0,6/0,0,0,4/8,14,0,.5 s;S 20,-18,0,6/20,-1,0,4/29,-7,0,.5 a
+kiln_sitter|가마 자동 차단 레버|597BA3|DAAD62|작은 열량봉 받침과 무게추 연결 차단 레버|B 0,0,-7 40,55,10 a;B 0,10,0 25,22,8 s;R -10,17,0 -10,17,24 2 m;R 10,17,0 10,17,24 2 m;R -10,17,22 10,17,22 1.6 w;R 0,0,0 0,-20,18 1.8 m;B 0,-20,19 22,13,7 d;B 0,25,-1 12,5,5 r
+glaze_spray_booth|유약 분사 부스|52A9BD|D8DECF|흡입 격자 벽과 양옆 방풍판·작업 바닥이 있는 개방 부스|B 0,-25,0 70,5,49 a;B -33,4,0 4,55,49 a;B 33,4,0 4,55,49 a;B 0,4,-23 62,55,5 s;B 0,30,-1 70,4,49 a;GRID 0,7,-19 6 5 6 1 m;R -23,-27,-16 -23,-42,-16 2 m;R 23,-27,16 23,-42,16 2 m;C 0,-19,2 16 4 d;B 0,37,-16 23,10,22 s
+ceramic_slip_mixer|도예 이장 교반기|AF76AF|D8CB99|뚜껑 열린 이장 탱크 속 수직 교반축과 날개|L 0,-4,0 24,-26/27,-22/27,25/24,25/24,-21/0,-21 a;B 0,27,0 63,6,13 s;B 0,38,0 17,17,17 d;R 0,27,0 0,-18,0 2 m;BLADES 0 -16 0 19 3 2 4 m;R -20,-30,0 -25,-40,0 2 m;R 20,-30,0 25,-40,0 2 m;R 26,-18,0 40,-18,0 3 m;R 40,-18,0 40,-27,0 3 m
+slip_trailing_bulb|이장 장식 고무 주머니|E1A54F|A45D74|부드러운 둥근 저장 주머니와 가느다란 장식 노즐|E 0,-9,0 19,25,18 a;C 0,15,0 11 8 s;S 0,20,0,8/0,37,0,2/0,48,0,.8 m;O 0,-8,0 19 .7 s xz
+clay_scoring_tool|점토 접합 긁기 도구|5BAA8A|B67D4A|흙 접합면에 자국을 내는 넓은 톱니판과 손잡이|B 0,-20,0 8,35,7 t;B 0,3,0 30,11,3 m;R -12,7,0 -12,20,0 1 m;R -6,7,0 -6,20,0 1 m;R 0,7,0 0,20,0 1 m;R 6,7,0 6,20,0 1 m;R 12,7,0 12,20,0 1 m;O 0,-31,0 3 .7 a xy
+pottery_wedging_table|점토 반죽 작업대|9875B5|D9B889|흡수성 석고 상판과 튼튼한 다리·앞쪽 점토 절단 프레임|B 0,5,0 71,9,49 w;R -29,0,-18 -29,-40,-18 3 t;R 29,0,-18 29,-40,-18 3 t;R -29,0,18 -29,-40,18 3 t;R 29,0,18 29,-40,18 3 t;R -29,-27,18 29,-27,18 2 t;R -32,10,-19 -32,39,-19 2 a;R -32,39,-19 32,39,-19 2 a;R 32,39,-19 32,10,-19 2 a;R 0,10,-19 0,39,-19 .55 m
+pottery_damp_cabinet|도예 습도 보관함|688FAD|E6D6A9|젖은 작품의 건조를 늦추는 밀폐함·물받이와 내부 선반|B 0,-31,0 64,5,46 s;B 0,31,0 64,5,46 a;B -30,0,0 5,58,46 a;B 30,0,0 5,58,46 a;B 0,0,-21 56,58,4 a;B 0,0,0 53,3,39 w;B 0,17,0 53,3,39 w;B 0,-23,0 47,4,34 b;B 45,0,23 26,57,4 s;R 34,-28,23 34,28,23 1.5 m;R 50,-6,26 50,6,26 1.2 d
+glaze_test_tile|유약 시험편|5CAAB3|EAC95B|한 면의 유약이 흐르는 세로 시험판과 작은 발|B 0,0,0 39,60,6 w;B 0,10,4 34,35,2 a;T -10,13,6/-10,-12,6/-6,-21,6 2.3 a;T 6,18,6/6,-2,6/11,-16,6 3 a;B 0,-31,7 40,6,24 s;O 0,24,5 3 1 d xy;R -13,-14,4 13,-14,4 .8 t
+glaze_test_tile_rack|유약 시험편 진열대|B18056|779CA5|위아래 경사진 슬롯에 시험편을 끼워 비교하는 계단형 틀|B 0,-26,0 68,5,49 t;B 0,-5,-17 65,5,15 t;B 0,18,-31 65,5,15 t;R -30,-26,-20 -30,18,-31 2 a;R 30,-26,-20 30,18,-31 2 a;B -21,-14,8 16,19,3 a;B 0,-14,8 16,19,3 s;B 21,-14,8 16,19,3 b;B -21,8,-17 16,19,3 w;B 0,8,-17 16,19,3 a;B 21,8,-17 16,19,3 s
+kiln_spyhole_plug|가마 관찰 구멍 마개|DE9C73|ACBDB2|원추형 내화 마개와 열 차단 손잡이|L 0,0,0 0,-31/5,-29/12,14/18,17/18,24/5,24/5,35/0,35 a;O 0,20,0 17 1.5 w xz;R -9,26,0 9,26,0 1 s
+ceramic_bead_firing_rack|도자 구슬 소성 걸이|6D8FB6|D3BD97|내화 받침 두 개 사이에 걸친 여러 고온 금속 봉|B -27,-17,0 12,8,41 w;B 27,-17,0 12,8,41 w;B -27,1,0 7,36,28 a;B 27,1,0 7,36,28 a;R -26,14,-9 26,14,-9 1 m;R -26,14,9 26,14,9 1 m;R -26,-1,0 26,-1,0 1 m;E -13,14,9 5,5,5 b;E 0,14,9 6,5,6 s;E 14,14,9 4,5,4 r
+pottery_drying_rack|도예 건조 선반차|7AAB71|E2C8A3|통풍되는 여러 평판과 네 바퀴를 가진 이동식 건조 틀|R -27,-35,-19 -27,36,-19 2 a;R 27,-35,-19 27,36,-19 2 a;R -27,-35,19 -27,36,19 2 a;R 27,-35,19 27,36,19 2 a;B 0,-26,0 58,3,43 s;B 0,-7,0 58,3,43 s;B 0,12,0 58,3,43 s;B 0,31,0 58,3,43 s;O -27,-37,-19 5 2 d yz;O 27,-37,-19 5 2 d yz;O -27,-37,19 5 2 d yz;O 27,-37,19 5 2 d yz;R -27,36,-19 27,36,-19 2 a
+'''
+DATA={}
+for row in ROWS.strip().splitlines():
+    key,name,main,secondary,feature,recipe=row.split('|')
+    assert key not in DATA
+    DATA[key]=(name,main,secondary,feature,recipe)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b13_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
+COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
+SUBJECT_THEMES=MappingProxyType({k:'ceramic_studio' for k in DATA})
+EVENT_KINDS={}
+SOURCE_INFO={k:{'kind':'authored_structural_interpretation','topic_fit':v[3],
+    'source':'47차 자체 제작 도예 공방 도구 메시', 'license':'프로젝트 라이선스',
+    'references':['https://openlearning.aalto.fi/course/view.php?id=110&section=15','https://ceramicartsnetwork.org/daily/making-clay-tools'],
+    'note':'역할과 식별 구조를 표현한 창작 픽셀 모형이며 제품 설계도나 작동 시뮬레이션이 아닙니다.'} for k,v in DATA.items()}
+
+def geometry(spec,color,base_parts=None):
+    name,main,secondary,feature,recipe=DATA[spec.key]
+    b=_Builder(_linear(main))
+    b.colors.update(a=_linear(main),s=_linear(secondary),m=_linear('BACBD0'),
+        d=_linear('273039'),w=_linear('EEE2C9'),t=_linear('A3774D'),
+        r=_linear('DB6652'),b=_linear('4B8EBD'),g=_linear('E2B452'),v=_linear('80B99B'))
+    for command in recipe.split(';'):
+        _command(b,command.strip())
+    _pose(b,0,.08,.43,-.28)
+    return [(mesh,c,.65 if tuple(c)==b.colors['m'] else .02,.3 if tuple(c)==b.colors['m'] else .7) for mesh,c,_,__ in b.parts]
--- before/src/decade_objects_b14_46.py
+++ after/src/decade_objects_b14_46.py
@@ -0,0 +1,123 @@
+"""Authored mining and ore-beneficiation structures with visible working parts."""
+from types import MappingProxyType
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_objects_b02_46 import _Builder
+from decade_objects_b08_46 import _command, _pose, _linear
+
+ROWS=r'''
+mining_drill_jumbo|갱도 천공 점보|D7AD48|557985|낮은 차대에서 서로 다른 방향으로 뻗는 두 천공 붐과 긴 가이드|B 0,-20,0 40,10,58 a;B 0,-5,19 28,22,22 s;B 0,8,19 31,4,24 a;R -14,-8,-20 -22,13,-30 4 m;R 14,-8,-20 22,23,-27 4 m;R -22,13,-30 -22,13,-51 2.4 s;R 22,23,-27 22,23,-48 2.4 s;R -22,13,-48 -22,13,-65 1 m;R 22,23,-45 22,23,-60 1 m;WHEELS 23 -25 19 7;B 0,-6,-13 17,14,21 d
+mining_roadheader|갱도 굴진 로드헤더|B85743|D6BC81|무한궤도·전면 집광 삽과 붐 끝의 가로 절삭 드럼|B 0,-18,0 37,16,58 a;TRACKS 24 -28 23;B 0,-6,18 31,18,22 s;R 0,-4,-13 0,19,-37 6 m;R -17,20,-42 17,20,-42 9 a;TEETH -17,20,-42/17,20,-42 10 12 s;F -29,-23,-38/29,-23,-38/17,-17,-18/-17,-17,-18 m;R -15,-22,-30 -6,-21,-24 2 s;R 15,-22,-30 6,-21,-24 2 s
+longwall_shearer|장벽식 채탄 전단기|D1C653|5B799B|길고 낮은 본체의 양끝에 높이가 다른 절삭 드럼|B 0,-6,0 71,15,23 a;R -24,-2,0 -40,12,0 5 s;R 25,-2,0 40,-15,0 5 s;R -40,12,-11 -40,12,11 14 m;R 40,-15,-11 40,-15,11 14 m;TEETH -40,12,-11/-40,12,11 15 14 s;TEETH 40,-15,-11/40,-15,11 15 14 s;B 0,-20,0 58,7,31 s;R -23,-23,0 23,-23,0 2 m;B -12,4,0 13,6,19 d;B 12,4,0 13,6,19 d
+powered_roof_support|채탄 막장 유압 지보|709C8A|D4B672|넓은 지붕 받침판과 비스듬한 후방 방패·두 유압 지주|B 0,-32,0 57,7,62 s;B 0,28,-3 65,6,69 a;R -18,-28,8 -18,23,2 5 m;R 18,-28,8 18,23,2 5 m;F -27,-26,-28/27,-26,-28/27,24,-14/-27,24,-14 a;R -24,-25,-20 -24,22,-8 2 s;R 24,-25,-20 24,22,-8 2 s;B 0,-20,30 32,6,25 a;R 0,-23,19 0,-23,40 3 m
+armoured_face_conveyor|막장 체인 컨베이어|6589A7|DAB25D|양옆 강판 사이 두 체인과 가로 스크레이퍼가 이어진 운반 수로|B 0,-8,0 37,5,85 a;B -19,-1,0 4,15,87 s;B 19,-1,0 4,15,87 s;R -10,-3,-39 -10,-3,39 1.5 m;R 10,-3,-39 10,-3,39 1.5 m;R -16,0,-30 16,0,-30 1.7 m;R -16,0,-15 16,0,-15 1.7 m;R -16,0,0 16,0,0 1.7 m;R -16,0,15 16,0,15 1.7 m;R -16,0,30 16,0,30 1.7 m;B 0,-5,46 43,20,16 a;R -25,-5,47 -37,-5,47 6 d
+mine_headframe|수직 갱도 권양탑|9B6C9B|D4BC89|높은 격자 탑 꼭대기 권양 도르래와 뒤쪽 버팀 다리|R -20,-40,-16 -14,32,-12 2 a;R 20,-40,-16 14,32,-12 2 a;R -20,-40,16 -14,32,12 2 a;R 20,-40,16 14,32,12 2 a;B 0,30,0 35,4,33 s;O -7,39,0 11 2 m yz;O 7,39,0 11 2 m yz;R -20,-29,-16 20,-5,-16 1 s;R 20,-29,-16 -20,-5,-16 1 s;R -18,-5,-15 16,24,-12 1 s;R 18,-5,-15 -16,24,-12 1 s;R -13,29,-12 -28,-40,-40 2 m;R 13,29,-12 28,-40,-40 2 m;R -7,46,0 -7,-38,0 .7 d;R 7,46,0 7,-38,0 .7 d
+mine_personnel_cage|광산 승강 케이지|4D9DA4|DBC58B|매달림 고리·두 층 바닥과 수직 안전 격자가 있는 승강실|B 0,-30,0 41,4,35 a;B 0,0,0 41,4,35 s;B 0,30,0 41,4,35 a;R -19,-28,-15 -19,28,-15 2 m;R 19,-28,-15 19,28,-15 2 m;R -19,-28,15 -19,28,15 2 m;R 19,-28,15 19,28,15 2 m;R -11,-27,17 -11,27,17 1 s;R 0,-27,17 0,27,17 1 s;R 11,-27,17 11,27,17 1 s;R -17,-17,-16 17,-17,-16 1 s;R -17,16,-16 17,16,-16 1 s;T -14,32,0/0,43,0/14,32,0 2 m;O 0,45,0 5 1 m xy
+mine_skip_bucket|광석 권양 스킵|BB734A|6A8A9D|상부가 열린 깊은 광석 용기와 아래쪽 경사 배출 바닥|B -23,0,0 5,65,36 a;B 23,0,0 5,65,36 a;B 0,0,-16 42,65,5 s;B 0,3,16 42,58,5 a;F -21,-31,-15/21,-31,-15/21,-17,15/-21,-17,15 m;T -21,34,0/0,47,0/21,34,0 2 m;O 0,49,0 5 1 m xy;B 0,-34,-10 46,6,17 s;R -24,-21,0 24,-21,0 2 m
+ore_transfer_chute|광석 이송 슈트|79A775|C99B5D|높은 유입 상자에서 비스듬히 꺾인 열린 낙하 통로|B -21,15,-14 5,39,29 a;B 21,15,-14 5,39,29 a;B 0,15,-27 38,39,4 a;F -19,-3,-27/19,-3,-27/19,-23,26/-19,-23,26 m;F -21,-3,-27/-21,17,-27/-21,-3,26/-21,-23,26 s;F 21,-3,-27/21,17,-27/21,-3,26/21,-23,26 s;R -28,-34,-16 -28,32,-16 2 m;R 28,-34,-16 28,32,-16 2 m;R -28,-34,20 -28,-17,20 2 m;R 28,-34,20 28,-17,20 2 m
+grizzly_bar_screen|광석 격자 그리즐리|C5A652|608C9D|비스듬한 굵은 평행 봉 사이로 작은 광석이 빠지는 고정 격자|R -29,-5,33 -29,21,-32 3 a;R 29,-5,33 29,21,-32 3 a;R -29,-5,33 29,-5,33 2 m;R -29,21,-32 29,21,-32 2 m;R -20,-5,32 -20,21,-31 2 s;R -10,-5,32 -10,21,-31 2 s;R 0,-5,32 0,21,-31 2 s;R 10,-5,32 10,21,-31 2 s;R 20,-5,32 20,21,-31 2 s;R -29,-6,30 -29,-29,30 2 a;R 29,-6,30 29,-29,30 2 a;R -29,21,-30 -29,-29,-30 2 a;R 29,21,-30 29,-29,-30 2 a
+jaw_rock_crusher|광석 조 크러셔|6579A6|D3AB58|위가 넓고 아래가 좁아지는 고정 턱·가동 턱과 큰 편심 바퀴|B 0,-25,0 61,7,43 s;B -27,0,0 7,46,39 a;B 27,0,0 7,46,39 a;F -22,-19,-5/22,-19,-5/22,23,-20/-22,23,-20 m;F -22,-19,4/22,-19,4/22,23,20/-22,23,20 s;R -30,8,0 -40,8,0 3 m;O -41,8,0 21 3 a yz;R -41,-12,0 -41,28,0 1 m;R -41,8,-20 -41,8,20 1 m;B 15,-12,-30 23,13,18 d
+ore_trommel_screen|광석 회전 원통 체|A477A6|C7B46B|기울어진 원통 격자·두 원주 타이어와 하부 배출 깔때기|DRUMGRID 0,2,0 23 68 a m;B 0,-31,0 57,5,76 s;R -24,-28,-24 -24,-7,-24 3 m;R 24,-28,24 24,-7,24 3 m;F -21,-20,-28/21,-20,-28/10,-30,28/-10,-30,28 a;R 24,0,-29 35,0,-29 4 d;O 0,2,-32 23 2 s xy;O 0,2,32 23 2 s xy
+spiral_ore_classifier|나선 광석 분급기|4E9C9D|DAB977|긴 침전조 안 한쪽으로 올라가는 나사 날과 상부 구동기|B 0,-20,0 48,5,81 a;B -22,-6,0 5,26,81 s;B 22,-6,0 5,26,81 s;B 0,-6,-39 40,26,4 a;SCREWCHANNEL 0,-3,0 16 70 5 m;B 0,6,-42 27,17,18 d;B 0,-19,44 35,5,18 s;R -20,-23,-26 -20,-34,-26 3 m;R 20,-23,26 20,-34,26 3 m
+spiral_gravity_concentrator|나선 중력 선광기|C2814D|71A7A7|중심 기둥 주위를 내려가는 넓고 얕은 나선 수로와 분배구|SPIRALTROUGH 21 18 3.3 a s;R 0,-38,0 0,36,0 3 m;B 0,-42,0 54,5,48 s;C 0,39,0 12 8 s;R 0,35,0 20,29,0 2 m;R 22,-27,1 35,-32,9 2 a;R 22,-27,1 29,-37,-9 2 s
+mineral_shaking_table|광물 진동 선광 테이블|B25559|D5B878|한쪽이 넓은 경사 데크·촘촘한 리플과 옆쪽 편심 구동부|P 0 4 -38,-24/38,-24/28,29/-30,29 a;R -32,-19,3 32,-19,3 .7 s;R -31,-12,3 31,-12,3 .7 s;R -31,-5,3 31,-5,3 .7 s;R -30,2,3 30,2,3 .7 s;R -30,9,3 30,9,3 .7 s;R -29,16,3 29,16,3 .7 s;R -28,23,3 28,23,3 .7 s;B 0,-23,-2 57,5,42 m;R -24,-19,-15 -24,-5,-15 2 m;R 24,-19,15 24,-5,15 2 m;B -43,-6,0 16,17,21 d;O -45,4,0 8 2 m xy
+mineral_jig_separator|맥동식 광물 지그|6E9B78|D8BC7E|두 구획의 체 바닥과 옆 맥동실·아래 원추 배출구|B 0,10,-18 62,30,4 a;B -29,10,0 4,30,34 a;B 29,10,0 4,30,34 a;B 0,10,18 62,30,4 a;B 0,10,0 3,30,34 s;GRID 0,0,0 7 4 7 1 m;F -27,-4,-16/27,-4,-16/6,-31,0/-6,-31,0 s;F -27,-4,16/27,-4,16/6,-31,0/-6,-31,0 s;C 39,6,0 12 29 s;R 28,-5,0 39,-5,0 3 m;R 39,23,0 39,38,0 2 m;B 39,39,0 17,7,17 d
+ore_flotation_cell|광물 부유 선광조|538AA7|D5C78C|열린 원형 탱크·중앙 회전 교반축과 가장자리 거품 넘침 홈|L 0,-4,0 27,-27/30,-22/30,23/26,23/26,-22/0,-22 a;R 0,-20,0 0,39,0 2 m;BLADES 0 -13 0 19 3 2 6 s;B 0,26,0 68,5,13 s;B 0,39,0 19,19,18 d;O 0,22,0 34 2 s xz;R 32,20,0 46,20,0 3 m;E -18,19,7 4,3,4 w;E -12,19,16 4,3,4 w;E 15,19,13 4,3,4 w;E 20,19,-4 4,3,4 w
+magnetic_drum_separator|자력 드럼 선별기|8C70AF|D8B46C|원통 자석 드럼 위 투입부와 서로 갈라지는 두 배출 경사판|R -23,4,0 23,4,0 21 m;O -24,4,0 21 2 a yz;O 24,4,0 21 2 a yz;B 0,31,-5 43,8,28 s;F -21,-8,0/21,-8,0/21,-29,23/-21,-29,23 a;F -21,-8,-6/21,-8,-6/21,-26,-27/-21,-26,-27 s;R -26,-28,-18 -26,4,0 2 m;R 26,-28,-18 26,4,0 2 m;B 0,-31,0 62,5,58 a;R -24,4,0 -38,4,0 4 d
+ore_riffle_splitter|광석 리플 시료 분할기|C5A86F|6C9AA0|연속된 좁은 홈이 좌우로 번갈아 갈라지는 시료 분할 수로|B -29,11,0 4,23,39 a;B 29,11,0 4,23,39 a;RIFFLES;B -18,-24,0 25,14,39 s;B 18,-24,0 25,14,39 s;B 0,-34,0 70,5,47 m;R -31,-31,-18 -31,2,-18 2 m;R 31,-31,-18 31,2,-18 2 m
+rotary_sample_divider|회전식 광석 시료 분할기|679DA2|CABB8E|중앙 깔때기 아래 회전하는 원형 시료 컵 배열|C 0,-20,0 28 6 a;R 0,-18,0 0,27,0 3 m;CUPS 23 -8 8 8 s;L 0,27,0 4,-7/17,8/18,12/15,12/3,-7/4,-7 a;B -31,-30,0 10,44,31 s;B 0,-34,0 72,6,58 m;R -31,-7,0 0,-7,0 2 m;B 0,-27,0 18,11,18 d
+xray_ore_sorter|엑스선 광석 선별기|7BA8B5|C9AD63|검사 터널을 지나는 짧은 벨트와 끝에서 갈라지는 배출판|B 0,-14,0 45,5,78 s;B 0,-10,0 37,3,77 d;B -25,6,0 8,36,30 a;B 25,6,0 8,36,30 a;B 0,25,0 57,6,30 a;B 0,15,-7 25,7,9 s;B 0,1,7 27,6,10 m;F -19,-12,40/19,-12,40/19,-30,57/-19,-30,57 a;F -19,-14,41/19,-14,41/19,-30,34/-19,-30,34 s;R -19,-18,-29 -19,-36,-29 3 m;R 19,-18,29 19,-36,29 3 m;B 33,9,0 12,21,23 d
+ore_disc_pelletizer|원판형 광석 펠릿 성형기|C17A4F|5E9093|기울어진 넓은 접시·낮은 테두리와 한쪽 스크레이퍼 암|TILTEDPAN 34 8 a s;B 0,-32,0 58,6,48 s;R -22,-29,-15 -22,-4,-15 3 m;R 22,-29,-15 22,-4,-15 3 m;R 25,23,-14 1,12,4 2 m;B 25,22,-14 13,16,15 d;R 1,12,4 -19,11,11 1.5 s;E -8,1,6 3,3,3 t;E 11,4,-3 3,3,3 t;E 1,1,16 3,3,3 t
+vacuum_drum_filter|광석 진공 드럼 여과기|6F97AB|D3BD85|일부 여과포를 열어 내부를 보인 드럼·아래 슬러리 받이와 측면 박리 칼|DRUMGRID 0,7,0 25 54 a s;B 0,-20,0 61,6,65 a;B -29,-10,0 4,21,63 s;B 29,-10,0 4,21,63 s;B 0,-10,-30 55,21,4 s;B 0,-10,30 55,21,4 s;R -25,8,24 25,8,24 1.4 m;F -25,5,25/25,5,25/25,-9,40/-25,-9,40 m;B 0,-31,0 63,5,68 m;R 29,7,0 43,7,0 4 m;B 46,7,0 14,19,17 d
+ore_apron_feeder|광석 에이프런 피더|B6A34C|608990|겹치는 두꺼운 강판 팬·양옆 체인과 낮은 호퍼 입구|B 0,-18,0 43,5,83 s;APRONPANS;B -25,-3,-25 5,25,31 a;B 25,-3,-25 5,25,31 a;B 0,9,-38 45,4,5 a;O 0,-11,-37 12 2 d xy;O 0,-11,37 12 2 d xy;R -24,-20,-26 -24,-35,-26 3 m;R 24,-20,26 24,-35,26 3 m
+cone_rock_crusher|광석 콘 크러셔|709B87|CCB57B|넓은 외부 원뿔과 안쪽 맨틀 사이의 환형 파쇄 틈|L 0,0,0 19,-24/30,-8/31,17/28,25/24,25/26,13/24,-6/15,-20/19,-24 a;L 0,0,0 0,-19/11,-19/19,4/8,24/0,29/0,-19 s;B 0,-30,0 66,7,55 m;R -23,-28,-18 -23,-37,-18 3 d;R 23,-28,18 23,-37,18 3 d;B 35,-14,0 18,20,23 d;R 26,-15,0 35,-15,0 3 m
+mineral_sluice_box|광물 세척 선광 수로|A5784C|6F9FA3|긴 열린 수로 바닥의 가로 리플·입구 확폭판과 분리 격자|B 0,-6,0 33,4,85 a;B -17,0,0 3,12,85 s;B 17,0,0 3,12,85 s;R -14,-2,-27 14,-2,-27 1.5 m;R -14,-2,-14 14,-2,-14 1.5 m;R -14,-2,-1 14,-2,-1 1.5 m;R -14,-2,12 14,-2,12 1.5 m;R -14,-2,25 14,-2,25 1.5 m;F -29,-2,-49/29,-2,-49/15,-2,-34/-15,-2,-34 s;GRID 0,1,-31 4 3 7 .6 d;R -16,-9,21 -16,-25,21 2 m;R 16,-9,-21 16,-25,-21 2 m
+gold_prospecting_pan|사금 선광 접시|4E87AA|D8B95E|넓고 얕은 접시 안으로 내려가는 경사면과 부분 리플|L 0,0,0 0,-12/20,-12/38,8/38,12/35,12/17,-8/0,-8 a;R -22,0,-13 22,0,-13 .9 s;R -27,5,-19 27,5,-19 .9 s;R -30,9,-25 30,9,-25 .9 s;E -4,-6,2 2,1,2 g;E 3,-6,-1 1.8,1,1.8 g;E 7,-6,5 1,1,1 g
+mine_ventilation_fan|광산 주 환기 팬|BB6C72|749996|큰 원형 케이싱 안 방사형 날개·모터와 벌어진 배출 통로|PIPE 0,5,0 z 25 30 25 a;F -22,24,-12/22,24,-12/34,41,-12/-34,41,-12 s;F -22,24,12/22,24,12/34,41,12/-34,41,12 s;C 0,-31,0 13 5 d;B 0,-31,0 62,5,44 s;R -24,-28,0 -24,-10,0 3 m;R 24,-28,0 24,-10,0 3 m;FANFRONT 0 5 0 23 8 m;R 0,5,-12 0,5,-31 4 m;B 0,5,-37 22,22,17 d
+mine_refuge_chamber|광산 비상 대피실|7E9F63|D6BD86|측면이 열린 밀폐실 단면의 벤치·생명 유지 장치와 둥근 출입문|B 0,-24,0 69,5,40 a;B 0,24,0 69,5,40 a;B -32,0,0 5,44,40 s;B 0,0,-18 61,43,4 a;B 0,-14,-10 47,6,13 s;B 13,-3,-12 20,19,8 d;B 13,7,-10 14,7,2 b;C -20,-5,-8 5 25 m;C -8,-5,-8 5 25 m;B 37,0,0 5,44,40 a;O 41,0,0 16 2 m yz;R 42,-12,-9 42,12,-9 1.2 m;R 42,12,-9 42,12,9 1.2 m;R 42,12,9 42,-12,9 1.2 m;B 44,0,0 2,15,13 s
+cross_stream_sampler|광석 흐름 횡단 채취기|6D89AC|D7A85F|흐름을 가로지르는 좁은 채취 상자와 수평 왕복 레일|B 0,-27,0 74,6,47 s;R -32,-24,-16 -32,25,-16 3 a;R 32,-24,-16 32,25,-16 3 a;R -32,25,-16 32,25,-16 2 m;R -32,17,-16 32,17,-16 2 m;B 8,21,-16 14,14,12 a;B 8,4,0 13,24,25 s;B 1,4,0 2,24,25 a;B 15,4,0 2,24,25 a;B 8,4,-12 11,24,2 a;B 8,-10,0 9,5,23 m;R 8,-11,0 8,-27,0 3 m;B -36,21,-16 14,19,18 d
+'''
+DATA={}
+for row in ROWS.strip().splitlines():
+    k,n,a,s,feature,recipe=row.split('|');assert k not in DATA
+    DATA[k]=(n,a,s,feature,recipe)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b14_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
+COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
+SUBJECT_THEMES=MappingProxyType({k:'ore_extraction_beneficiation' for k in DATA})
+EVENT_KINDS={}
+SOURCE_INFO={k:{'kind':'authored_structural_interpretation','topic_fit':v[3],
+    'source':'47차 자체 제작 채굴·선광 장치 메시','license':'프로젝트 라이선스',
+    'references':['https://www.mining.sandvik/en/products/equipment/','https://www.metso.com/portfolio/spiral-concentrator/','https://www.multotec.com/en/mineral-processing'],
+    'note':'핵심 구조를 드러낸 창작 픽셀 조형입니다. 실물 제품 복제나 작업·시공 지침이 아닙니다.'} for k,v in DATA.items()}
+
+def face(b,pts,c):
+    # Closed thin polygon with depth for both viewpoints.
+    from decade_objects_b08_46 import _face
+    _face(b,pts,c)
+
+def _special(b,command):
+    a=command.split();op=a[0];vec=lambda v:tuple(map(float,v.split(',')))
+    if op=='WHEELS':
+        x,y,z,r=map(float,a[1:])
+        for side in (-1,1):
+            for end in (-1,1):
+                b.O((side*x,y,end*z),r*.73,r*.27,'d','yz');b.E((side*(x+1),y,end*z),(2,r*.42,r*.42),'m')
+    elif op=='TRACKS':
+        x,y,z=map(float,a[1:])
+        for side in (-1,1):
+            b.B((side*x,y,0),(9,10,z*2+12),'d')
+            for p in np.linspace(-z,z,8):b.B((side*x,y-5,p),(10,2,3),'m')
+            b.O((side*(x+5),y,z),5,1.3,'s','yz');b.O((side*(x+5),y,-z),5,1.3,'s','yz')
+    elif op=='TEETH':
+        p,q=map(vec,a[1].split('/'));r=float(a[2]);n=int(a[3]);axis=np.array(q)-p;u=axis/np.linalg.norm(axis)
+        ref=np.array((0.,1.,0.)) if abs(u[1])<.9 else np.array((1.,0.,0.));v=np.cross(u,ref);v/=np.linalg.norm(v);w=np.cross(u,v)
+        for j in range(n):
+            t=j*math.tau/n;center=np.array(p)+axis*(.15+.7*(j%3)/2);d=v*math.cos(t)+w*math.sin(t)
+            b.R(tuple(center+d*r),tuple(center+d*(r+3)),1.2,a[4])
+    elif op=='DRUMGRID':
+        x,y,z=vec(a[1]);radius,length=map(float,a[2:4]);c=a[4];metal=a[5]
+        for zz in np.linspace(-length/2,length/2,6):b.O((x,y,z+zz),radius,1.2,c,'xy')
+        for t in np.linspace(0,math.tau,18,endpoint=False):b.R((x+radius*math.cos(t),y+radius*math.sin(t),z-length/2),(x+radius*math.cos(t),y+radius*math.sin(t),z+length/2),.8,metal)
+    elif op=='SCREWCHANNEL':
+        x,y,z=vec(a[1]);r,length,turns=map(float,a[2:5]);c=a[5]
+        b.R((x,y,z-length/2),(x,y,z+length/2),2,c)
+        for t,u in zip(np.linspace(0,turns*math.tau,180)[:-1],np.linspace(0,turns*math.tau,180)[1:]):
+            zz=lambda v:z-length/2+length*v/(turns*math.tau)
+            face(b,[(x,y,zz(t)),(x+r*math.cos(t),y+r*math.sin(t),zz(t)),(x+r*math.cos(u),y+r*math.sin(u),zz(u)),(x,y,zz(u))],c)
+    elif op=='SPIRALTROUGH':
+        r,pitch,turns=map(float,a[1:4]);c=a[4];edge=a[5];ts=np.linspace(0,turns*math.tau,200)
+        for t,u in zip(ts[:-1],ts[1:]):
+            yy=lambda v:30-pitch*v/math.tau
+            face(b,[((r-7)*math.cos(t),yy(t),(r-7)*math.sin(t)),((r+7)*math.cos(t),yy(t),(r+7)*math.sin(t)),((r+7)*math.cos(u),yy(u),(r+7)*math.sin(u)),((r-7)*math.cos(u),yy(u),(r-7)*math.sin(u))],c)
+        for rad in (r-7,r+7):b.add(b.tube([(rad*math.cos(t),32-pitch*t/math.tau,rad*math.sin(t)) for t in ts],1,False,8),c=edge)
+    elif op=='RIFFLES':
+        for j,x in enumerate(np.linspace(-24,24,8)):
+            z=16 if j%2 else -16
+            face(b,[(x-2,19,-15),(x+2,19,-15),(x+2,-10,z),(x-2,-10,z)],'m')
+            b.R((x-2,19,15),(x-2,-10,z),.6,'s')
+    elif op=='CUPS':
+        r,y,n,sz=map(float,a[1:5]);c=a[5]
+        for t in np.linspace(0,math.tau,int(n),endpoint=False):b.L((r*math.cos(t),y,r*math.sin(t)),[(sz*.6,-9),(sz*.6,7),(sz*.4,7),(sz*.4,-7),(0,-7)],c)
+    elif op=='TILTEDPAN':
+        r,h=map(float,a[1:3]);start=len(b.parts);b.L((0,0,0),[(0,-3),(r,-3),(r,h),(r-3,h),(r-3,1),(0,1)],a[3]);_pose(b,start,.68,0,0)
+    elif op=='APRONPANS':
+        for z in np.linspace(-35,35,9):b.B((0,-7,z),(43,5,10),'m');b.B((-19,-3,z),(3,7,10),'a');b.B((19,-3,z),(3,7,10),'a')
+    elif op=='FANFRONT':
+        x,y,z,r,n=map(float,a[1:6]);c=a[6];b.E((x,y,z),(6,6,4),'s')
+        for t in np.linspace(0,math.tau,int(n),endpoint=False):
+            u=t+.6;face(b,[(x+5*math.cos(t),y+5*math.sin(t),z),(x+r*math.cos(u),y+r*math.sin(u),z-4),(x+r*math.cos(u+.3),y+r*math.sin(u+.3),z+2),(x+5*math.cos(t+.5),y+5*math.sin(t+.5),z+2)],c)
+    else:_command(b,command)
+
+def geometry(spec,color,base_parts=None):
+    n,a,s,feature,recipe=DATA[spec.key];b=_Builder(_linear(a))
+    b.colors.update(a=_linear(a),s=_linear(s),m=_linear('B6C7CE'),d=_linear('29343A'),w=_linear('DADAC8'),t=_linear('9A7451'),r=_linear('C77959'),b=_linear('6EA8BF'),g=_linear('D5B95F'),v=_linear('86B09A'))
+    for index,command in enumerate(recipe.split(';')):
+        _special(b,command.strip())
+        if spec.key=='mineral_shaking_table' and index==7:_pose(b,0,0,math.pi/2-.13,0)
+        if spec.key=='vacuum_drum_filter' and index==0:
+            _pose(b,0,0,0,math.pi/2)
+            for t,u in zip(np.linspace(.2,1.4,18)[:-1],np.linspace(.2,1.4,18)[1:]):
+                face(b,[(-27,7+25*math.sin(t),25*math.cos(t)),(27,7+25*math.sin(t),25*math.cos(t)),(27,7+25*math.sin(u),25*math.cos(u)),(-27,7+25*math.sin(u),25*math.cos(u))],'w')
+    _pose(b,0,.05,.44,-.28)
+    return [(mesh,c,.68 if tuple(c)==b.colors['m'] else .02,.29 if tuple(c)==b.colors['m'] else .65) for mesh,c,_,__ in b.parts]
--- before/src/decade_objects_b15_46.py
+++ after/src/decade_objects_b15_46.py
@@ -0,0 +1,112 @@
+"""Individually authored railway infrastructure and working components."""
+from types import MappingProxyType
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_objects_b02_46 import _Builder
+from decade_objects_b08_46 import _command,_pose,_linear
+
+ROWS=r'''
+railway_turnout|철도 분기기|A27E54|689B9F|한 직선 선로에서 옆 선로로 갈라지는 두 텅 레일과 연결봉|TIES 0 0 8 54 77;RAILPATH -11,0,-43/-11,0,43 m;RAILPATH 11,0,-43/11,0,43 m;RAILPATH -11,0,-40/-10,0,-10/0,0,17/21,0,43 m;RAILPATH 11,0,-40/13,0,-10/22,0,17/43,0,43 m;R -12,-1,-19 14,-1,-19 1.2 a;B -28,-1,-19 13,10,17 s
+railway_crossing_frog|철도 크로싱 노즈|7E9E92|C4AB69|두 주행 가장자리가 만나는 V자 노즈와 바퀴 플랜지 통로|TIES 0 0 5 62 58;RAILPATH -27,0,-34/2,0,11/17,0,34 m;RAILPATH 27,0,-34/-2,0,11/-17,0,34 m;FROGNOSE;B -26,-2,1 9,3,23 s;B 26,-2,1 9,3,23 s
+railway_diamond_crossing|철도 평면 교차|A17D9B|BCA871|서로 비스듬히 가로지르는 두 선로의 네 교차부와 가이드 간격|TIES 0 0 7 70 70;DIAMOND;R -31,-5,-31 31,-5,31 1 s
+railway_point_machine|철도 전철기 구동 장치|5B99A3|D4B97A|뚜껑을 열어 모터·기어·왕복 구동봉을 보인 전철기|B 0,-14,0 68,5,41 a;B -32,-2,0 4,20,41 a;B 32,-2,0 4,20,41 a;B 0,-2,-18 60,20,4 a;R -19,-2,-7 -19,-2,9 8 d;O 2,-1,0 12 2 m xz;C 2,-2,0 9 4 s;R 2,2,0 20,2,5 2 m;R 19,2,5 45,2,5 2 m;B 0,14,-21 65,25,4 s;B 18,-5,-6 16,5,11 d
+rail_expansion_joint|레일 신축 이음|BD8557|63939C|길게 뾰족해진 레일 끝이 옆 레일과 어긋나 미끄러지는 이음|TIES 0 0 6 47 76;RAILPATH -8,0,-43/-8,0,-5/-5,0,24 m;RAILPATH 8,0,43/8,0,6/5,0,-24 m;P -3 4 -7,-24/-2,-24/6,24/1,24 a;B -13,-2,-6 5,8,25 s;B 13,-2,6 5,8,25 s;B 0,-10,0 40,4,24 d
+insulated_rail_joint|레일 절연 이음|719CA9|D4B87C|두 레일 사이 얇은 절연 간격·절연 이음판과 여섯 볼트|RAIL 0,0,-24 46 m;RAIL 0,0,24 46 m;B 0,0,0 12,17,1 w;B -5,-1,0 3,9,43 a;B 5,-1,0 3,9,43 a;BOLTSX -7 -1 -15/-5/5/15;BOLTSX 7 -1 -15/-5/5/15;B 0,-12,0 34,5,51 s
+elastic_rail_fastener|탄성 레일 체결 클립|BC7752|668F94|둥글게 두 번 휜 강철 클립과 레일 발을 누르는 두 접점|B 0,-14,0 51,5,42 s;B -10,-8,0 15,7,21 d;T -22,-7,-11/-22,7,-11/-12,14,-11/0,8,-11/0,0,-11/11,-1,-11/19,7,-11/19,10,5/9,13,11/-3,6,11/-3,-4,11 3 a;B 4,-10,0 33,3,37 m;O -15,-4,0 3 1 m xz
+ribbed_rail_baseplate|리브형 레일 받침판|8C7FA4|D2AD65|경사진 레일 좌면·양옆 리브와 네 고정 볼트 자리|B 0,-4,0 61,7,43 a;B -18,3,0 7,10,39 m;B 18,3,0 7,10,39 m;B 0,1,0 27,4,39 s;O -26,0,-14 3 1 d xz;O 26,0,-14 3 1 d xz;O -26,0,14 3 1 d xz;O 26,0,14 3 1 d xz;B 0,-9,0 49,3,31 d
+railway_buffer_stop|철도 차막이|B96951|71969C|레일 끝의 굵은 가로 완충대와 뒤쪽 삼각 버팀 구조|TIES 0 0 4 56 57;RAIL -15,0,0 66 m;RAIL 15,0,0 66 m;R -22,-2,-20 -22,25,13 4 a;R 22,-2,-20 22,25,13 4 a;R -22,0,29 -22,25,13 3 m;R 22,0,29 22,25,13 3 m;B 0,25,15 65,14,11 s;E -20,25,23 8,7,3 d;E 20,25,23 8,7,3 d;B 0,28,22 14,9,2 r
+rail_derail_device|철도 탈선기|C7A74B|65869B|굴러가는 차량이 보호 구간에 진입하지 않도록 이탈시키는 레일 위 쐐기와 회전 잠금 암|RAIL 0,-4,0 73 m;B 0,6,8 25,9,27 a;P 0 17 -11,3/11,3/11,18/-11,8 s;R -13,3,0 -26,3,0 2 m;O -28,3,0 5 1 m yz;R -27,3,0 -27,23,0 1.5 m;E -27,25,0 4,3,4 a;B 0,-17,0 44,5,48 d
+track_circuit_bond|궤도 회로 본드선|4D9F9C|C8A86A|레일 접속부 양끝에 붙은 두 단자와 유연하게 휘어진 전기 연결선|RAIL 0,0,0 76 m;B -7,-2,-25 5,7,10 a;B -7,-2,25 5,7,10 a;T -9,-1,-25/-20,-1,-16/-23,-1,0/-20,-1,16/-9,-1,25 1.7 t;T -9,1,-25/-25,1,-12/-27,1,9/-9,1,25 1.3 m;B 0,-13,-24 35,4,12 s;B 0,-13,24 35,4,12 s
+rail_axle_counter|철도 차축 계수 센서|6C83AE|D2B064|레일 양쪽에 고정된 두 센서 헤드와 아래로 빠지는 케이블|RAIL 0,0,0 64 m;B -12,1,4 13,12,21 a;B 12,1,4 13,12,21 a;R -18,-1,-4 18,-1,-4 2 m;R -18,-1,12 18,-1,12 2 m;B -19,3,4 2,5,12 d;B 19,3,4 2,5,12 d;T -14,-4,14/-26,-12,20/-30,-13,34 1.2 s;B -30,-13,35 10,7,11 s
+rail_balise|열차 위치 발리스|D4B148|6A9BA0|침목 사이의 낮고 넓은 유도 송수신판과 네 모서리 고정쇠|B 0,0,0 53,9,34 a;B 0,5,0 42,2,25 s;R -18,7,-8 18,7,-8 .7 a;R -18,7,0 18,7,0 .7 a;R -18,7,8 18,7,8 .7 a;B -31,-5,0 12,4,28 m;B 31,-5,0 12,4,28 m;O -33,-2,0 3 1 d xz;O 33,-2,0 3 1 d xz;B 0,-9,0 76,4,16 t
+rail_semaphore_signal|철도 완목 신호기|C46C57|D5C79F|긴 기둥 위 회전 신호 날개·색유리 원판과 아래 조작 연결봉|R -13,-43,0 -13,37,0 3 m;B -13,37,0 12,8,11 d;B 9,37,0 39,7,3 a;B 17,37,2 6,7,1 w;O -12,29,0 10 2 d xy;E -17,29,2 4,4,1 r;E -8,25,2 4,4,1 v;R -18,-33,-3 -18,29,-3 1 s;R -4,-42,-5 -4,29,-5 1 m;R -4,-30,-5 -13,-30,-5 .8 m;R -4,-15,-5 -13,-15,-5 .8 m;R -4,0,-5 -13,0,-5 .8 m;R -4,15,-5 -13,15,-5 .8 m;B -13,-45,0 31,4,25 s
+rail_signal_gantry|철도 신호 가대|819E9A|D0AD65|두 기둥 사이 격자 가로보와 매달린 서로 다른 신호 헤드|R -35,-32,0 -35,24,0 3 a;R 35,-32,0 35,24,0 3 a;R -38,26,-5 38,26,-5 2 m;R -38,36,-5 38,36,-5 2 m;R -35,26,-5 -20,36,-5 1 s;R -20,36,-5 -5,26,-5 1 s;R -5,26,-5 10,36,-5 1 s;R 10,36,-5 25,26,-5 1 s;R 25,26,-5 37,36,-5 1 s;B -18,11,2 12,24,9 d;B 18,14,2 17,19,9 d;E -18,16,8 3,3,1 v;E -18,6,8 3,3,1 r;E 13,14,8 3,3,1 r;E 23,14,8 3,3,1 w;B -35,-35,0 21,4,25 s;B 35,-35,0 21,4,25 s
+rail_check_rail|철도 가드 레일|A07C52|6F99A6|주행 레일 안쪽의 짧은 보조 레일과 양끝의 벌어진 유도부|TIES 0 0 5 48 71;RAIL 0,0,0 82 m;RAILPATH -18,0,-38/-12,0,-26/-12,0,26/-18,0,38 a;R -14,-3,-20 3,-3,-20 1.2 s;R -14,-3,20 3,-3,20 1.2 s;B -9,-10,0 26,4,31 d
+catenary_cantilever_mast|전차선 가동 브래킷 지지주|6C93A8|C6AA78|긴 지지주에서 사선으로 뻗는 지지 팔·애자와 조가선|R -27,-42,0 -27,41,0 3 m;R -25,27,0 32,27,0 2 a;R -25,42,0 25,27,0 1.3 m;INSULATOR -17,27,0 x 13 5 s;R 25,27,0 25,12,0 1 s;R 25,12,0 35,9,0 1.2 a;T 35,9,-28/35,9,28 1 t;B -27,-45,0 27,5,27 s;B -27,-11,0 8,5,7 a
+catenary_section_insulator|전차선 구분 애자|A47C98|C5B78B|두 접촉선 사이 절연 막대·아래로 이어지는 평행 주행 금속띠|INSULATOR 0,7,0 z 55 6 a;R -11,-4,-34 -11,-4,34 1.2 m;R 11,-4,-34 11,-4,34 1.2 m;R -11,-4,-34 0,7,-27 1.2 s;R 11,-4,-34 0,7,-27 1.2 s;R -11,-4,34 0,7,27 1.2 s;R 11,-4,34 0,7,27 1.2 s;R 0,7,-27 0,7,-44 1.5 t;R 0,7,27 0,7,44 1.5 t
+catenary_tension_weights|전차선 장력 조정 추|9DAB78|D4BB81|도르래를 거친 강선 끝의 여러 원판 추와 수직 안내 봉|R -15,-40,0 -15,37,0 3 m;O -5,32,0 11 1.5 a xy;R -15,30,0 -5,32,0 2 m;T 7,44,0/7,33,0/6,21,0/0,12,0 1 t;R 0,13,0 0,-35,0 1.6 m;WEIGHTS 0 -27 0 13 7 5 s;R -17,-37,0 17,-37,0 2 m;R 17,-37,0 17,18,0 1.5 a;B -15,-43,0 27,5,25 s
+third_rail_assembly|전력 공급 제3궤조|69A9A3|D7BC7E|작은 지지 애자 위 옆으로 놓인 전력 레일과 덮개 단면|RAIL 0,0,0 79 m;B 0,13,0 23,3,82 a;B -11,9,0 3,9,82 a;INSULATOR 0,-19,-25 y 16 6 s;INSULATOR 0,-19,25 y 16 6 s;B 0,-30,-25 29,4,17 m;B 0,-30,25 29,4,17 m
+rail_impedance_bond|철도 임피던스 본드|8B789F|CBB373|뚜껑을 연 철심 코일 상자·굵은 양측 단자와 중앙 귀선 연결|B 0,-14,0 60,5,41 a;B -28,-2,0 4,21,41 a;B 28,-2,0 4,21,41 a;B 0,-2,-18 54,21,4 a;B -11,-4,0 15,14,28 m;B 11,-4,0 15,14,28 m;O -11,0,0 8 2 t yz;O 11,0,0 8 2 t yz;R -31,0,0 -43,0,0 3 s;R 31,0,0 43,0,0 3 s;R 0,-4,18 0,-4,33 3 m;B 0,17,-21 58,24,4 s
+rail_switch_heater|분기기 융설 히터|C09555|6B999B|레일 발 안쪽의 긴 발열 막대·고정 클립과 방수 전원 연결함|RAIL 0,0,0 85 m;R -8,-4,-34 -8,-4,34 1.6 a;B -9,-2,-22 5,4,5 m;B -9,-2,0 5,4,5 m;B -9,-2,22 5,4,5 m;B -26,-6,-31 21,14,19 s;T -8,-4,-34/-15,-4,-43/-26,-7,-40 1 d;B 0,-12,0 29,3,18 t
+rail_lubricator|레일 도유 장치|6D9E78|D2B977|윤활 저장함에서 레일 옆 도포 바까지 이어지는 펌프와 호스|B -21,-3,0 29,31,33 a;B -21,15,0 31,4,35 s;E -21,18,0 6,3,6 d;RAIL 22,0,0 73 m;B 15,-1,0 6,8,31 s;R 13,3,-12 20,3,-12 1 t;R 13,3,0 20,3,0 1 t;R 13,3,12 20,3,12 1 t;T -5,-9,6/1,-14,17/12,-9,18/15,-3,10 1.3 d;B -21,-22,0 41,5,41 m
+hot_axlebox_detector|차축 베어링 과열 검지기|B47783|74A5A8|레일 옆에서 차축 하부를 향하는 두 광학 검지 창과 배선함|RAIL -19,0,0 76 m;RAIL 19,0,0 76 m;B -32,-7,0 15,16,29 a;B 32,-7,0 15,16,29 a;F -39,2,-11/-25,8,-11/-25,8,11/-39,2,11 s;F 39,2,-11/25,8,-11/25,8,11/39,2,11 s;E -29,7,0 4,1,6 d;E 29,7,0 4,1,6 d;B 0,-15,0 57,4,17 m;T -32,-10,14/0,-17,22/32,-10,14 1 d

```
