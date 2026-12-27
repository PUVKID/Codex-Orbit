# Full comparison

[Index](README.md) · [Previous](part-038.md) · [Next](part-040.md)

```diff
+        rodpath(b,[(-20,14,0),(-25,14,0),(-25,31,0),(25,31,0),(25,14,0),(20,14,0)],2,'m');b.R((0,36,0),(18,36,0),1,'s')
+    elif k=='foundry_shakeout_grid':
+        for x in (-22,22):
+            for z in (-15,15):b.R((x,-28,z),(x,-12,z),2,'m');b.C((x,-13,z),3,6,'d')
+        frame(b,(0,-7,0),52,36,6,'a')
+        for x in np.linspace(-22,22,10):b.B((x,-5,0),(2,5,33),'m')
+        hopper(b,(0,-12,0),43,29,16,'s')
+    elif k=='foundry_sand_lump_breaker':
+        hopper(b,(0,26,0),48,33,18,'a');b.B((0,-3,-13),(42,23,3),'s');b.B((0,-3,13),(42,23,3),'s');feet(b,36,23,-31,-13)
+        for x in (-10,10):
+            rotated(b,lambda:b.C((0,0,0),8,29,'m'),(math.pi/2,0,0),(x,-1,0))
+            for z in (-9,0,9):
+                for a in np.linspace(0,math.tau,7)[:-1]:b.B((x+8*math.cos(a),-1+8*math.sin(a),z),(3,3,4),'d')
+        hopper(b,(0,-15,0),36,23,13,'s')
+    elif k=='foundry_fluidized_cooler':
+        b.B((0,-7,0),(63,19,27),'a');b.B((0,4,0),(62,3,26),'m');b.B((0,18,0),(65,12,31),'s');b.R((0,24,0),(0,35,0),4,'m');feet(b,48,21,-30,-17)
+        for x in (-22,-10,2,14,26):rodpath(b,[(x,-17,0),(x,-23,0),(x,-23,19)],1.3,'m')
+    elif k=='foundry_sand_transporter':
+        b.C((0,3,0),17,35,'a');b.E((0,21,0),(17,8,17),'s');b.L((0,-15,0),[(17,0),(5,-17),(3,-17),(15,0)],'a');b.R((0,-31,0),(0,-37,0),3,'m');b.C((0,33,0),5,10,'m');b.O((0,39,0),8,.8,'s','xz')
+        rodpath(b,[(16,10,0),(24,10,0),(24,-24,0),(6,-24,0)],1.5,'m');feet(b,28,23,-37,-13)
+    elif k=='foundry_permeability_tester':
+        b.B((0,-25,0),(55,5,32),'s');pipe(b,(-13,-5,-3),11,30,1.5,'a');b.C((-13,13,-3),11,3,'m');pipe(b,(15,-10,5),6,23,1,'t');rodpath(b,[(-13,-19,7),(-13,-21,15),(15,-21,15),(15,-18,5)],.8,'m')
+        rodpath(b,[(27,-20,-3),(27,23,-3),(21,23,-3),(21,-12,-3)],.8,'m');dial(b,(-13,1,9),7)
+    elif k=='foundry_compression_tester':
+        b.B((0,-18,0),(59,5,28),'a');b.B((-24,-2,0),(7,29,24),'s');b.B((23,-2,0),(7,29,24),'s');b.R((-20,-2,0),(-8,-2,0),2,'m');b.R((8,-2,0),(18,-2,0),2,'m');rotated(b,lambda:b.C((0,0,0),6,11,'t'),(0,0,math.pi/2),(0,-2,0))
+        for x in (-8,8):b.B((x,-2,0),(3,16,18),'m')
+        b.O((29,-2,0),11,1.5,'d','yz');dial(b,(-23,21,5),10);b.R((-23,12,3),(-23,5,3),1,'m')
+    elif k=='foundry_hardness_gauge':
+        b.C((0,-2,0),10,10,'a');rotated(b,lambda:b.C((0,0,0),16,7,'s'),(math.pi/2,0,0),(0,18,0));dial(b,(0,18,5),14);b.R((0,-7,0),(0,-24,0),1.2,'m')
+        for j in range(3):a=j*math.tau/3;b.R((7*math.cos(a),-6,7*math.sin(a)),(7*math.cos(a),-19,7*math.sin(a)),1,'s')
+    elif k=='foundry_wet_tensile_tester':
+        b.B((0,-27,0),(48,6,33),'a');b.B((-17,0,-9),(6,53,8),'s');pipe(b,(0,-1,0),8,23,1,'t');b.C((0,17,0),13,5,'m');b.R((-17,23,-9),(0,23,0),2,'m');b.C((0,22,0),10,5,'s');b.O((0,-14,0),8,1,'m','xz');b.R((0,-15,0),(0,-24,0),1.4,'m');b.B((19,-12,0),(12,18,14),'s');b.B((19,-8,8),(8,5,1),'d')
+    elif k=='foundry_compactability_tester':
+        b.B((0,-30,0),(37,5,29),'s');pipe(b,(0,-15,0),7,22,1,'t');b.R((0,-4,0),(0,37,0),1.6,'m');b.C((0,18,0),9,13,'a');b.B((-13,2,-7),(4,66,3),'a');b.B((-12,36,-5),(26,3,7),'s')
+        for y in range(-23,33,4):b.B((-10,y,-4),(4 if y%8 else 6,.5,1),'w')
+    else:raise KeyError(k)
+    _pose(b,0,.06,.42,-.25)
+    xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2;scale=69/max(xyz.max(0)-xyz.min(0));out=[]
+    for (v,ix),c,m,r in b.parts:v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
+    return out
--- before/src/decade_objects_b20_46.py
+++ after/src/decade_objects_b20_46.py
@@ -0,0 +1,173 @@
+"""Thirty distinct watch-service tools; not thirty watch variants."""
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_objects_b02_46 import _Builder
+from decade_objects_b08_46 import _linear,_pose
+from decade_objects_b16_46 import pipe,rodpath,rotated
+from decade_objects_b19_46 import dial
+
+ROWS='''
+watch_mainspring_winder|시계 태엽 감기 도구|A68B5E|78A7A0|작은 태엽통을 잡는 원통과 손으로 돌리는 꺾인 크랭크
+watch_balance_poiser|시계 밸런스 평형 검사대|7AA295|C5AB6A|수평을 맞추는 세 발과 서로 평행한 두 날 위에 걸친 밸런스 축
+watch_staking_set|시계 부품 타격 조정대|8597B6|C49A76|구멍이 있는 회전 받침판·수직 펀치 안내통·옆 펀치 보관판
+watch_jeweling_press|시계 보석 베어링 압입기|A782A4|7EA79E|미세 깊이 조절 나사와 짧은 압입축을 가진 레버형 프레스
+watch_hairspring_vibrator|시계 헤어스프링 진동 조정대|7F9DAA|C5AC78|위 집게에 매단 가는 나선 스프링·밸런스와 아래 기준 판
+watch_roller_remover|밸런스 롤러 분리 도구|B28B73|8199B1|얇은 롤러를 아래에서 받치는 갈라진 날과 위 인출 나사
+watch_cannon_pinion_puller|시계 캐넌 피니언 인출기|79A8A2|CAA16D|좁은 두 갈래 잡는 턱과 중앙 나사축·가로 조절 손잡이
+watch_wheel_truing_caliper|시계 바퀴 흔들림 검사기|9987AE|BCA773|양쪽 센터 사이의 바퀴와 가장자리 흔들림을 읽는 가동 지침
+watch_jacot_tool|시계 축 끝 연마 받침대|8195AD|C3A166|긴 수평 축·여러 크기 받침을 가진 회전 원판·손 회전 풀리
+watch_hand_setting_press|시곗바늘 압입대|70A19B|C69D72|평평한 무브먼트 받침 위로 곧게 내려오는 작은 압입 팁
+watch_hand_remover|시곗바늘 인출 도구|B18A79|8D9EBD|두 얇은 갈래 날과 다이얼을 받치는 발·위 스프링 손잡이
+watch_crystal_lift|시계 유리 집어 올리기 도구|899E73|C39B79|원형 몸체 둘레의 여러 가동 발톱과 위 조절 손잡이
+watch_bezel_remover|시계 베젤 인출기|9D87AE|BDA66D|세 방향으로 조절되는 턱과 가운데 인출 받침·상부 잠금 손잡이
+watch_caseback_wrench|시계 뒷면 개방 렌치|7F9FAF|C3A56D|돌려 여는 시계 뒷면 홈에 맞추는 세 이동 핀과 긴 손잡이
+watch_case_press|시계 유리와 뒷면 압착대|AB8A69|7CA8A2|긴 지렛대 아래 마주 보는 두 넓은 교체형 받침과 강한 곡선 프레임
+watch_movement_holder|시계 무브먼트 고정대|80A3A1|C4AA72|작은 무브먼트의 테두리를 잡는 두 턱과 옆 조절 나사
+watch_demagnetizer|시계 탈자기|888DB5|BEA06F|상부 통과 창이 열린 코일 하우징·전원 버튼·옆 케이블
+watch_timegrapher|기계식 시계 오차 검사기|739AA8|C3A372|기울어진 기록 화면과 별도 회전식 접촉 마이크 고정대
+watch_water_resistance_tester|시계 기밀 검사기|A68A78|80A4B3|열린 단면의 검사 원통·상부 압력계·시계를 매다는 지지봉
+watch_escapement_test_frame|시계 탈진기 조정 모형|B4965E|80A5A0|바탕판 위 탈진 바퀴·두 갈래 앵커·밸런스 사이의 연결
+watch_pallet_warmer|시계 팔렛 스톤 가열 받침|A384A8|BBA96E|작은 가열 판과 두 팔렛 스톤을 잡는 집게·측면 온도 조절부
+watch_balance_staff_straightener|시계 밸런스 축 교정기|769D9C|C8A371|원형 선택판의 지지 구멍과 위 미세 조절 나사·접촉 지침
+watch_pivot_burnisher|시계 축 끝 다듬기 도구|B38C70|829EB6|두툼한 목제 손잡이 끝의 매끄럽고 좁은 평면 연마 날
+watch_oil_cup_stand|시계 윤활유 컵 받침|85A694|C4A272|먼지를 막는 뚜껑 아래 서로 구분되는 작은 오목 컵과 오일러 거치부
+watch_endshake_gauge|시계 축 유격 검사대|9985AA|80A9A5|축 방향 움직임을 비교하는 위아래 접촉 팁·조절 받침·다이얼
+watch_dial_foot_welder|시계 다이얼 발 용접기|AA8D71|819FB7|다이얼을 잡는 원형 받침과 옆에서 닿는 가는 전극 팔·조절 상자
+watch_gasket_fitting_cone|시계 실링 고리 장착 원뿔|759EA3|C7A671|좁은 끝에서 넓은 아래로 이어지는 매끄러운 원뿔과 별도 실링 고리
+watch_spring_bar_tool|시계 스트랩 스프링바 도구|A684A5|81A69A|가운데 미끄럼 방지 손잡이와 양끝의 작은 갈래 팁·가는 핀
+watch_bracelet_pin_press|시계 브레이슬릿 핀 압출대|839AB7|C29D74|금속 줄을 받치는 홈과 옆에서 핀을 밀어내는 수평 나사축
+watch_screw_polishing_jig|시계 나사 머리 연마 지그|899F7A|C1A073|세 접촉 발 위의 나사 고정 척과 평면 연마 높이 조절 나사
+'''
+DATA={r.split('|')[0]:r.split('|')[1:] for r in ROWS.strip().splitlines()}
+SUBJECTS={k:ObjectSpec(k,v[0],'특집','decade_objects_b20_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()}
+COLORS={k:s.color for k,s in SUBJECTS.items()};FEATURES={k:v[3] for k,v in DATA.items()}
+SUBJECT_THEMES={k:'watch_service_tools' for k in DATA};EVENT_KINDS={}
+REFERENCES=['https://horotec.ch/en/','https://horotec.ch/en/article/detail/47201-Case-opener-with-2-jaws-for-watches-with-screw-on-case-backs','https://online.flippingbook.com/view/682558495/596/','https://online.flippingbook.com/view/682558495/97/','https://online.flippingbook.com/view/682558495/116/','https://online.flippingbook.com/view/682558495/177/']
+SOURCE_INFO={k:{'kind':'authored_watch_service_tools','topic_fit':v[3],'source':'47차 자체 제작 시계 수리 도구 메시','license':'프로젝트 라이선스','references':REFERENCES,'visual_convention':'부품 구별용 색과 기능을 읽는 개방·분리 모형입니다. 특정 제품·상표·치수·조정값이나 실제 수리 절차를 재현하지 않습니다.'} for k,v in DATA.items()}
+
+def base(b,w=35,d=27,y=-25):b.B((0,y,0),(w,4,d),'s')
+def knurl(b,p,r,h,c='m'):
+    b.C(p,r,h,c)
+    for a in np.linspace(0,math.tau,13)[:-1]:b.R((p[0]+r*math.cos(a),p[1]-h*.4,p[2]+r*math.sin(a)),(p[0]+r*math.cos(a),p[1]+h*.4,p[2]+r*math.sin(a)),.3,'d')
+def gear(b,p,r=12,n=16,c='g'):
+    x,y,z=p;b.O(p,r*.78,1,c,'xz');b.C(p,2,2,c)
+    for a in np.linspace(0,math.tau,n+1)[:-1]:
+        b.R((x,y,z),(x+r*.8*math.cos(a),y,z+r*.8*math.sin(a)),.7,c)
+        rotated(b,lambda:b.B((0,0,0),(2,2,4),c),(0,-a,0),(x+r*math.sin(a),y,z+r*math.cos(a)))
+def spiral(b,p,r=14,turns=3):
+    x,y,z=p;points=[(x+(1+(r-1)*t)*math.cos(t*math.tau*turns),y,z+(1+(r-1)*t)*math.sin(t*math.tau*turns)) for t in np.linspace(0,1,121)];rodpath(b,points,.32,'m')
+
+def balance(b,p,r=14,c='g'):
+    x,y,z=p;b.O(p,r,1.3,c,'xz');b.C(p,2,2,'m')
+    for a in (0,math.tau/3,2*math.tau/3):b.R(p,(x+r*math.cos(a),y,z+r*math.sin(a)),.8,c)
+    for a in np.linspace(0,math.tau,9)[:-1]:b.E((x+r*math.cos(a),y,z+r*math.sin(a)),(.9,.9,.9),c)
+
+def geometry(spec,color,base_parts=None):
+    name,a,s,f=DATA[spec.key];b=_Builder(_linear(a));b.colors.update(a=_linear(a),s=_linear(s),m=_linear('BBC7CB'),d=_linear('33444C'),w=_linear('DDD9C9'),t=_linear('B18A60'),g=_linear('CCAE67'),r=_linear('B76D77'),v=_linear('96C4CC'))
+    k=spec.key
+    if k=='watch_mainspring_winder':
+        knurl(b,(0,-7,0),7,33,'a');pipe(b,(0,17,0),12,12,2,'g');b.R((0,11,0),(0,30,0),1,'m');rodpath(b,[(0,30,0),(17,30,0),(17,21,0)],1.4,'m');b.C((17,18,0),3,7,'s');spiral(b,(0,23.5,0),9,2)
+    elif k=='watch_balance_poiser':
+        base(b,44,31,-20)
+        for x in (-16,16):
+            for z in (-11,11):b.R((x,-18,z),(x,-2,z),1.3,'m')
+            b.B((x,1,0),(2,5,30),'m')
+        b.R((-20,5,0),(20,5,0),.7,'m');rotated(b,lambda:balance(b,(0,0,0),13),(0,0,math.pi/2),(0,5,0));b.E((0,-16,10),(4,2,4),'v')
+    elif k=='watch_staking_set':
+        base(b,48,38);b.C((0,-18,0),17,7,'a');b.R((-13,-18,-8),(-13,25,-8),3,'m');b.B((-3,25,-7),(25,7,13),'a');pipe(b,(6,17,0),4,14,1,'s');b.R((6,-12,0),(6,32,0),1,'m')
+        for j in range(8):a=j*math.tau/8;b.C((11*math.cos(a),-13,11*math.sin(a)),1,1,'d')
+        b.B((27,-17,0),(14,9,31),'s')
+        for z in (-10,-3,4,11):b.R((27,-12,z),(27,1+z*.3,z),1,'m')
+    elif k=='watch_jeweling_press':
+        base(b,35,28);b.B((-11,-2,-8),(7,46,9),'a');b.B((-1,22,-7),(28,7,15),'a');b.C((9,7,0),4,23,'m');b.C((9,-20,0),5,6,'g');b.R((9,25,0),(9,34,0),1.5,'m');knurl(b,(9,34,0),6,6,'s');b.R((0,23,-4),(23,34,-4),1.8,'m');b.E((24,35,-4),(4,4,4),'t')
+    elif k=='watch_hairspring_vibrator':
+        base(b,46,39);b.B((-17,3,-12),(5,53,6),'a');b.R((-17,28,-12),(0,28,0),1.6,'m');b.B((0,24,0),(5,8,5),'s');b.R((0,20,0),(0,-5,0),.5,'m');spiral(b,(0,7,0),15,4);balance(b,(0,-5,0),17);b.C((0,-21,0),20,2,'w')
+    elif k=='watch_roller_remover':
+        base(b,34,26,-17);b.B((-12,0,0),(5,29,19),'a');b.B((12,0,0),(5,29,19),'a');b.B((0,15,0),(29,5,19),'s');b.R((0,4,0),(0,28,0),1.3,'m');knurl(b,(0,28,0),6,5,'s')
+        for x in (-6,6):b.B((x,-8,0),(9,2,18),'m')
+        b.C((0,-5,0),6,2,'g')
+    elif k=='watch_cannon_pinion_puller':
+        knurl(b,(0,17,0),6,9,'a');b.R((0,-10,0),(0,24,0),1,'m');b.R((-12,26,0),(12,26,0),1.6,'s')
+        for sign in (-1,1):rodpath(b,[(sign*4,13,0),(sign*9,-7,0),(sign*3,-16,0)],1.7,'m')
+        pipe(b,(0,-12,0),3,8,1,'g')
+    elif k=='watch_wheel_truing_caliper':
+        b.B((0,-19,0),(51,5,15),'s')
+        for x in (-22,22):b.R((x,-17,0),(x,10,0),2,'a');b.R((x,10,0),(x*.5,10,0),1,'m')
+        b.R((-14,10,0),(14,10,0),.6,'m');rotated(b,lambda:gear(b,(0,0,0),17,20),(0,0,math.pi/2),(0,10,0));rodpath(b,[(20,-16,8),(20,7,8),(3,7,8)],.6,'r')
+    elif k=='watch_jacot_tool':
+        b.B((0,-20,0),(63,6,13),'a')
+        for x in (-25,22):b.B((x,-4,0),(7,29,10),'s')
+        b.R((-33,10,0),(32,10,0),1.4,'m');rotated(b,lambda:b.C((0,0,0),11,5,'g'),(0,0,math.pi/2),(-15,10,0));rotated(b,lambda:gear(b,(0,0,0),12,8,'m'),(0,0,math.pi/2),(24,10,0));b.R((26,10,0),(34,10,0),.5,'m')
+    elif k=='watch_hand_setting_press':
+        base(b,39,33);b.B((-11,1,-10),(6,48,7),'a');b.B((0,23,-8),(27,6,13),'s');pipe(b,(8,10,0),4,20,1,'a');b.R((8,-2,0),(8,32,0),1.3,'m');b.E((8,34,0),(7,3,7),'s');b.C((8,-20,0),11,6,'d');b.C((8,-15,0),8,4,'g')
+    elif k=='watch_hand_remover':
+        for sign in (-1,1):
+            rodpath(b,[(sign*3,-19,0),(sign*11,-8,0),(sign*11,18,0),(sign*3,26,0)],1.8,'a');b.B((sign*5,-20,0),(8,1.5,7),'m');b.B((sign*11,-16,7),(5,9,5),'w')
+        b.R((-3,26,0),(3,26,0),1.6,'m')
+    elif k=='watch_crystal_lift':
+        pipe(b,(0,0,0),15,13,2,'a');knurl(b,(0,17,0),9,10,'s');b.R((0,7,0),(0,12,0),2,'m')
+        for a in np.linspace(0,math.tau,13)[:-1]:rodpath(b,[(14*math.cos(a),3,14*math.sin(a)),(17*math.cos(a),-13,17*math.sin(a)),(13*math.cos(a),-17,13*math.sin(a))],.8,'m')
+    elif k=='watch_bezel_remover':
+        b.C((0,0,0),19,9,'a');knurl(b,(0,17,0),10,12,'s');b.R((0,4,0),(0,12,0),2,'m');b.C((0,-12,0),9,5,'w')
+        for a in (0,math.tau/3,2*math.tau/3):rodpath(b,[(15*math.cos(a),0,15*math.sin(a)),(23*math.cos(a),-5,23*math.sin(a)),(18*math.cos(a),-16,18*math.sin(a))],2,'m');b.E((18*math.cos(a),-16,18*math.sin(a)),(3,1,3),'d')
+    elif k=='watch_caseback_wrench':
+        b.B((0,0,0),(36,8,27),'a');b.R((0,0,-13),(0,0,-43),3,'s')
+        for x,z in [(-12,8),(12,8),(0,-8)]:b.C((x,6,z),3,5,'m');b.R((x,8,z),(x,16,z),1.2,'d')
+        b.B((0,5,3),(25,1,3),'m');b.O((0,0,-33),4,.7,'d','xz')
+    elif k=='watch_case_press':
+        base(b,44,35);rodpath(b,[(-15,-23,-8),(-15,26,-8),(8,26,-8)],4,'a');b.C((7,-17,0),14,10,'d');b.C((7,7,0),12,7,'w');b.R((7,11,0),(7,26,0),2,'m');b.R((0,27,-7),(28,39,-7),2.3,'s');b.E((30,40,-7),(4,4,4),'t')
+    elif k=='watch_movement_holder':
+        for sign in (-1,1):
+            b.B((sign*13,0,0),(10,18,30),'a')
+            for z in (-12,12):b.B((sign*8,5,z),(4,5,4),'m')
+        b.R((-23,-4,0),(25,-4,0),1.5,'m');rotated(b,lambda:knurl(b,(0,0,0),5,8,'s'),(0,0,math.pi/2),(26,-4,0));b.R((-13,-7,-9),(13,-7,-9),1,'m');b.R((-13,-7,9),(13,-7,9),1,'m')
+    elif k=='watch_demagnetizer':
+        for x in (-19,19):b.B((x,0,0),(10,25,34),'a')
+        for y in (-13,13):b.B((0,y,0),(39,5,34),'a')
+        rotated(b,lambda:pipe(b,(0,0,0),10,19,2,'m'),(math.pi/2,0,0));b.B((0,-19,0),(47,7,37),'s');b.C((15,-13,12),2,4,'r');rodpath(b,[(-23,-18,-8),(-32,-18,-8),(-35,-18,-20)],1,'d')
+    elif k=='watch_timegrapher':
+        base(b,46,30,-21);rotated(b,lambda:b.B((0,0,0),(42,27,8),'a'),(-.3,0,0),(0,1,-4));rotated(b,lambda:b.B((0,0,0),(34,18,1),'d'),(-.3,0,0),(0,1,1))
+        for j in range(9):b.B((-14+j*3.5,2+math.sin(j*.3),3),(2,.7,.7),'g')
+        b.C((30,-15,2),9,8,'s');b.R((30,-11,2),(30,0,2),2,'m');b.B((30,2,2),(16,5,13),'a');b.B((30,8,2),(13,3,7),'m');rodpath(b,[(21,-17,-2),(31,-24,-8),(39,-15,-7)],.7,'d')
+    elif k=='watch_water_resistance_tester':
+        base(b,42,32,-29);b.C((0,-24,0),16,6,'a');b.O((0,18,0),16,2,'m','xz');b.C((0,21,0),17,4,'s')
+        for a in np.linspace(.1,math.pi*1.6,13):b.R((16*math.cos(a),-21,16*math.sin(a)),(16*math.cos(a),17,16*math.sin(a)),.6,'v')
+        b.R((0,20,0),(0,-8,0),.8,'m');b.O((0,-9,0),5,.8,'g','xy');dial(b,(0,34,0),9);b.R((0,24,0),(0,25,0),1,'m');rodpath(b,[(15,20,0),(24,20,0),(24,-20,0)],1,'m')
+    elif k=='watch_escapement_test_frame':
+        b.B((0,-5,0),(59,5,39),'a');gear(b,(-14,0,0),15,15,'g');balance(b,(18,0,0),13,'m');b.R((-1,2,0),(8,2,7),1.2,'s');b.R((8,2,7),(8,2,-8),1.2,'s')
+        for p in [(-3,2,3),(2,2,-8)]:b.B(p,(3,2,3),'r')
+        spiral(b,(18,3,0),10,3);b.C((8,0,0),2,7,'m')
+    elif k=='watch_pallet_warmer':
+        base(b,35,29,-16);b.B((0,-4,0),(29,19,23),'a');b.B((0,7,0),(31,3,24),'m');b.C((10,0,13),3,3,'s');b.R((-8,9,-4),(11,9,6),.8,'m');b.R((-8,9,6),(11,9,-4),.8,'m')
+        for x in (-7,6):b.B((x,10,0),(3,2,3),'r')
+    elif k=='watch_balance_staff_straightener':
+        b.C((0,-7,0),22,12,'a');b.O((0,0,0),17,1,'g','xz');b.C((0,1,0),5,4,'s')
+        for j in range(12):a=j*math.tau/12;b.C((14*math.cos(a),0,14*math.sin(a)),.8,1,'d')
+        b.R((-17,0,-6),(-17,19,-6),2,'m');b.R((-17,19,-6),(7,19,-6),2,'m');b.R((7,19,-6),(7,4,-6),.8,'m');knurl(b,(7,24,-6),5,6,'s');b.B((0,5,9),(23,2,2),'m')
+    elif k=='watch_pivot_burnisher':
+        rotated(b,lambda:b.L((0,0,0),[(0,-16),(4,-15),(5,5),(3,15),(0,16)],'t'),(0,0,math.pi/2),(-17,0,0));b.B((16,0,0),(35,2,4),'m');b.B((-1,0,0),(4,6,6),'s')
+    elif k=='watch_oil_cup_stand':
+        b.B((0,-6,0),(47,5,34),'a')
+        for x in (-14,0,14):pipe(b,(x,-1,0),5,7,1,'w');b.C((x,-3,0),4,1,'g')
+        rotated(b,lambda:b.B((0,0,0),(46,3,33),'s'),(.8,0,0),(0,10,-17));b.R((-23,-2,-17),(23,-2,-17),1,'m');b.R((-22,-1,13),(22,-1,13),.5,'m')
+    elif k=='watch_endshake_gauge':
+        base(b,39,29,-24);b.R((-13,-21,-8),(-13,28,-8),2,'m');b.R((-13,21,-8),(6,21,-8),2,'m');dial(b,(8,21,-5),11);b.R((8,10,-5),(8,-1,-5),.8,'m');b.C((8,-18,-5),7,8,'a');knurl(b,(8,-10,-5),5,6,'s');b.R((8,-7,-5),(8,-2,-5),.8,'m')
+    elif k=='watch_dial_foot_welder':
+        base(b,51,37);b.C((-7,-16,0),14,13,'a');b.C((-7,-8,0),15,2,'g');b.R((20,-22,-7),(20,12,-7),2,'m');rodpath(b,[(20,12,-7),(0,12,-7),(-7,-5,0)],1,'m');b.B((25,-12,14),(13,20,12),'s');b.B((25,-7,21),(8,5,1),'d');rodpath(b,[(20,-10,14),(31,-24,10),(20,8,-7)],.7,'d')
+    elif k=='watch_gasket_fitting_cone':
+        b.L((0,0,0),[(0,-27),(18,-27),(2,29),(0,31)],'a');b.C((0,-30,0),22,5,'s');b.O((0,-10,0),13,1,'d','xz');b.O((28,-28,0),10,1,'m','xz')
+    elif k=='watch_spring_bar_tool':
+        rotated(b,lambda:knurl(b,(0,0,0),3,35,'a'),(0,0,math.pi/2),(0,0,0));b.R((-17,0,0),(-31,0,0),.8,'m');b.R((17,0,0),(29,0,0),1,'m')
+        for z in (-1.5,1.5):b.R((28,0,0),(33,0,z),.65,'s')
+    elif k=='watch_bracelet_pin_press':
+        b.B((0,-12,0),(53,5,27),'s');b.B((-20,1,0),(6,23,26),'a');b.B((19,1,0),(7,23,26),'a');b.R((-29,2,0),(-2,2,0),1,'m');rotated(b,lambda:knurl(b,(0,0,0),5,9,'s'),(0,0,math.pi/2),(-31,2,0))
+        for z in (-6,6):b.B((6,-4,z),(22,11,4),'a')
+        b.R((-2,2,0),(8,2,0),.4,'m')
+    elif k=='watch_screw_polishing_jig':
+        b.C((0,4,0),14,5,'a');pipe(b,(0,13,0),5,16,1,'s');knurl(b,(0,24,0),6,6,'g');b.R((0,4,0),(0,-11,0),1,'m')
+        for j in range(3):a=j*math.tau/3;b.R((10*math.cos(a),4,10*math.sin(a)),(17*math.cos(a),-14,17*math.sin(a)),1.3,'m');b.E((17*math.cos(a),-14,17*math.sin(a)),(3,2,3),'d')
+    else:raise KeyError(k)
+    _pose(b,0,.06,.42,-.25);xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2;scale=69/max(xyz.max(0)-xyz.min(0));out=[]
+    for (v,ix),c,m,r in b.parts:v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
+    return out
--- before/src/decade_objects_b21_46.py
+++ after/src/decade_objects_b21_46.py
@@ -0,0 +1,85 @@
+"""31 independently composed original sculptures; no existing artwork is copied.
+
+Each recipe specifies a separate composition, not a recolored stock mesh.
+The titles identify these newly authored works, not historical objects.
+"""
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_objects_b02_46 import _Builder
+from decade_objects_b07_46 import _command,_linear,_pose
+
+def plate(b,command):
+    """Give authored panels two visible faces and closed, shallow edges."""
+    _command(b,command)
+    (v,ix),tint,metal,rough=b.parts.pop()
+    front=v.copy();front[:,:3]+=front[:,3:6]*.45
+    back=v.copy();back[:,:3]-=back[:,3:6]*.45;back[:,3:6]*=-1
+    b.parts.append(((front,ix),tint,metal,rough))
+    b.parts.append(((back,ix.reshape(-1,3)[:,::-1].copy().reshape(-1)),tint,metal,rough))
+    fields=command.split();points=np.array([tuple(map(float,p.split(','))) for p in fields[1].split('/')])
+    normal=v[0,3:6]
+    for j,a in enumerate(points):
+        d=points[(j+1)%len(points)];side=np.cross(d-a,normal)
+        if np.linalg.norm(side)<1e-8:continue
+        side/=np.linalg.norm(side)
+        corners=[a+normal*.45,d+normal*.45,d-normal*.45,a-normal*.45]
+        mesh=np.array([(*p,*side) for p in corners],dtype='f4')
+        b.parts.append(((mesh,np.array([0,1,2,0,2,3],dtype='u4')),tint,metal,rough))
+
+# key|title|body|accent|identifying composition|explicit parts
+ROWS='''
+orbit_folded_horizon|접힌 지평선|EB6947|62CFC5|지그재그로 접힌 넓은 주홍 판과 끝에서 떨어지는 청록 방울|F -30,-17,-13/-8,-17,-13/-8,5,10/-30,5,10 a;F -8,5,10/13,5,10/13,24,-9/-8,24,-9 a;F 13,24,-9/32,24,-9/32,10,10/13,10,10 s;E 28,0,10 5,9,5 s
+orbit_suspended_cove|매달린 만|4D93DA|F6CB59|반원형 파란 아치 안으로 두 높이의 금빛 추를 매단 열린 공간|ARC 0 -4 0 28 0 3.14159 4 a;B -23,-24,0 10,6,17 a;B 23,-24,0 10,6,17 a;R -12,21,0 -12,-5,0 .7 m;E -12,-10,0 7,7,7 s;R 11,22,0 11,7,0 .7 m;P 0 5 4,7/18,7/11,-5 s
+orbit_coral_ladder|산호 계단|E382A8|80B79B|가로로 벌어지며 올라가는 다섯 단과 꼭대기 비대칭 잎|B -22,-23,0 16,7,17 a;B -12,-16,0 16,7,17 a;B -2,-9,0 16,7,17 a;B 8,-2,0 16,7,17 a;B 18,5,0 16,7,17 a;R 18,8,0 18,26,0 1.5 s;F 18,24,0/3,29,5/8,15,8 s
+orbit_cobalt_sail|코발트 돛|316AC5|F5D9AC|세 꼭짓점을 휘어진 지지대에 걸친 큰 삼각 막과 낮은 주춧돌|B 0,-25,0 41,5,22 s;T -21,-22,0/-24,0,0/-10,29,0 2 m;F -10,29,0/28,-17,9/-22,-17,-6 a;R 28,-17,9 13,-23,0 1 m
+orbit_twin_comets|엇갈린 혜성|E5B640|8E72D3|서로 비껴가는 길고 짧은 두 꼬리와 크기가 다른 두 타원|S -27,-22,0,1/-6,-8,0,3/20,21,0,5 a;E 20,21,0 9,6,6 a;S 26,-22,10,1/13,-7,10,2/-15,16,10,3 s;E -15,16,10 6,9,5 s
+orbit_green_courtyard|초록 중정|62AD79|F1C18A|네모 벽을 벌려 만든 빈 마당과 중앙의 낮은 붉은 씨앗|B -23,0,0 5,45,33 a;B 0,-21,0 42,5,33 a;B 23,8,-10 5,29,13 a;B 0,21,-12 42,5,9 a;E 6,-13,6 7,5,7 s
+orbit_amber_balance|호박빛 균형|D99035|4F91A2|작은 받침 위로 기울어진 긴 막대와 양끝의 판·구체|B 0,-24,0 23,5,19 s;P 0 12 -10,-21/10,-21/0,0 s;R -30,4,0 29,14,0 2.5 a;C -27,7,0 9 4 a;E 25,18,0 8,8,8 s
+orbit_violet_rain|보랏빛 비|9974C6|64CFC9|옆으로 긴 지붕 아래 길이가 서로 다른 네 줄기와 물방울|F -30,24,-9/25,24,-9/31,17,9/-24,17,9 a;R -22,18,0 -22,-8,0 1 s;E -22,-12,0 3,5,3 s;R -7,18,0 -7,-19,0 1 a;E -7,-23,0 4,6,4 a;R 8,18,0 8,0,0 1 s;E 8,-5,0 3,5,3 s;R 23,18,0 23,-12,0 1 a;E 23,-18,0 4,6,4 a
+orbit_split_sun|갈라진 해|EF824A|5277A5|한쪽은 반원 부채이고 다른 쪽은 사선 막대로 열린 해 모양|P 0 8 0,-23/0,24/-18,18/-27,0/-18,-18 a;R 4,0,0 29,18,0 2 s;R 4,-2,0 33,-1,0 2 s;R 4,-5,0 26,-23,0 2 s;C 0,-29,0 12 4 m
+orbit_teal_fountain|청록 분수|3FAFAE|E5A5B6|가운데서 바깥으로 펼쳐지는 세 굵은 곡선과 서로 다른 종점|T 0,-25,0/0,0,0/-22,13,0/-30,4,0 3 a;T 0,-25,0/3,3,0/9,28,0/21,29,0 3 a;T 0,-25,0/9,-6,12/28,4,15/32,-8,15 3 s;E -30,3,0 4,4,4 s;E 21,29,0 5,5,5 s;C 0,-28,0 14 5 m
+orbit_paper_thunder|종이 번개|E5D4B0|EDB83F|수직으로 꺾인 두꺼운 번개 판과 뒤의 작은 받침 쐐기|P 0 12 -9,32/16,32/0,8/19,8/-16,-32/-6,-5/-23,-5 a;P -12 8 1,-29/24,-29/18,-14 s
+orbit_red_canopy|붉은 차양|CA594F|E1B96B|세 다리 위에 높이가 어긋나는 세 개의 넓은 곡면 돔|R -21,-26,-8 -21,8,-8 2 m;R 18,-26,-8 18,8,-8 2 m;R 0,-26,17 0,14,17 2 m;E -15,11,-6 18,5,16 a;E 15,16,-6 17,5,16 a;E 0,24,10 18,5,15 s
+orbit_blue_echo|파란 메아리|477FB4|D0C77C|점점 작아지는 반원 세 개가 서로 다른 깊이로 벌어지는 구조|ARC 0 -4 -10 29 0 3.14159 3 a;ARC 0 -4 0 21 0 3.14159 3 s;ARC 0 -4 10 12 0 3.14159 3 a;R -29,-4,-10 -12,-4,10 2 m;R 29,-4,-10 12,-4,10 2 m;B 0,-14,0 59,5,26 a
+orbit_apricot_bridge|살구빛 다리|EEA477|9D89BD|두 개의 비스듬한 다리 위를 가로지르는 접힌 얇은 상판|P -8 13 -28,-25/-20,-25/-5,12/-13,12 a;P -8 13 17,-25/25,-25/14,12/6,12 s;F -31,12,-16/0,22,-16/31,12,-16/31,12,16/0,22,16/-31,12,16 a
+orbit_silver_nest|은빛 둥지|BBCAD0|D98568|세 방향으로 걸친 막대 바구니와 안에 떠 있는 구리 타원|T -27,-18,-12/0,10,-12/27,-18,-12 2 a;T -27,-18,12/0,10,12/27,-18,12 2 a;R -27,-18,-12 27,-18,12 2 a;R -27,-18,12 27,-18,-12 2 a;R 0,10,-12 0,10,12 2 a;E 0,-3,0 11,8,9 s
+orbit_lemon_turn|레몬빛 전환|E5CC47|6B8BBC|위에서 아래로 방향이 바뀌는 두 판과 그 틈의 작은 구체|B -15,13,0 10,32,22 a;B 10,-16,0 38,9,22 s;E 10,12,4 8,8,8 s;R -15,-3,-8 -15,-16,-8 2 m
+orbit_rose_pendulum|장밋빛 진자|D47A9D|6AB8A0|두 비대칭 기둥 사이 대각선 와이어에 달린 납작한 추|B -26,-5,0 5,51,12 a;B 25,-13,0 5,35,12 a;R -26,21,0 25,5,0 .7 m;R -5,14,0 0,-9,0 .8 m;E 0,-17,0 11,9,4 s;B 0,-30,0 57,4,20 s
+orbit_indigo_fan|남빛 부채벽|5558A3|E2AC6C|중앙 바닥에서 세 각도로 펼친 높이가 다른 세 평면|F 0,-27,0/-31,8,-11/-22,20,-15 a;F 0,-27,0/-5,33,0/9,31,0 s;F 0,-27,0/22,23,13/33,6,9 a;C 0,-29,0 15 4 m
+orbit_mint_cantilever|민트빛 외팔보|75BFA6|E8C197|왼쪽 무거운 블록에서 오른쪽으로 길게 뻗은 얇은 판|B -21,-15,0 17,23,25 a;B -21,8,0 17,23,15 a;B 5,22,0 66,5,16 s;E 29,29,0 5,5,5 a
+orbit_copper_orbit|구리빛 궤적|C38558|72A6C2|수직 구리 나선이 위로 갈수록 열리고 끝에 파란 쐐기가 놓임|T -22,-25,0/3,-25,14/23,-12,2/11,4,-17/-13,10,-14/-22,18,4/-9,30,13 3 a;P 13 7 -17,25/2,23/-5,38 s;B 0,-29,0 39,4,24 m
+orbit_saffron_gate|샛노란 문턱|E6B93D|BA667A|앞은 삼각 문이고 뒤는 작은 사각 문인 깊이 있는 통로|T -29,-25,10/0,30,10/29,-25,10 3.5 a;T -14,-23,-15/-14,11,-15/14,11,-15/14,-23,-15 3 s;R -29,-25,10 -14,-23,-15 2 m;R 29,-25,10 14,-23,-15 2 m
+orbit_white_wake|흰 물결 자국|E4E5D8|5EACBE|갈라지는 흰 물결 두 줄과 그 사이 솟은 청록 날개|S -32,-15,0,3/-13,-6,0,6/7,-13,0,4/31,0,0,1 a;S -29,-21,12,2/-5,-17,12,4/18,-23,12,2/32,-15,12,1 a;F -3,-10,1/2,30,-7/15,5,7 s
+orbit_plum_cradle|자두빛 요람|97557D|DAB46A|평행한 두 곡선 받침 위에서 기울어진 황금 접시|ARC 0 0 -12 25 3.14159 6.28318 3 a;ARC 0 0 12 25 3.14159 6.28318 3 a;R -25,0,-12 -25,0,12 2 a;R 25,0,-12 25,0,12 2 a;L 0,6,0 0,-4/18,-4/22,1/18,4/0,4 s
+orbit_aqua_trellis|물빛 격자|62B8CF|E58E67|서로 다른 크기의 직사각 틀 세 개가 비스듬히 겹친 열린 탑|T -24,-27,0/-24,18,0/5,18,0/5,-27,0/-24,-27,0 2.5 a;T -7,-17,10/-7,30,10/20,30,10/20,-17,10/-7,-17,10 2.5 s;R -24,-27,0 20,-17,10 2 m;R -24,18,0 20,30,10 2 m
+orbit_burnt_orange_beacon|주황 봉화|D8793E|7BA9AE|네 갈래 낮은 발에서 올라온 가는 축과 위의 네모 불꽃|R -23,-26,-13 0,-13,0 3 a;R 23,-26,-13 0,-13,0 3 a;R -23,-26,13 0,-13,0 3 a;R 23,-26,13 0,-13,0 3 a;R 0,-13,0 0,13,0 2 m;P 0 10 0,10/14,23/0,37/-10,23 s
+orbit_periwinkle_cloud|연보라 구름칸|9899D0|D7C17B|높고 낮은 세 둥근 덩어리가 가는 다리 위로 퍼진 구름|E -18,12,0 15,11,12 a;E 2,23,-3 19,12,13 a;E 23,12,3 12,10,13 s;R -18,-24,0 -18,5,0 1.2 m;R 3,-24,-3 3,15,-3 1.2 m;R 23,-24,3 23,6,3 1.2 m
+orbit_carmine_crosswind|진홍 횡풍|BD4D69|79C2B6|세로 날개 두 장을 가로 바람 판이 비켜 가며 통과하는 조형|F -20,-27,-5/-20,29,-5/-8,13,7/-8,-20,7 a;F 13,-23,8/13,20,8/26,30,-5/26,-27,-5 a;F -31,-1,-12/32,9,-12/32,14,8/-31,4,8 s
+orbit_olive_spiral_steps|올리브 나선 단|9CAC62|E6A377|기둥 둘레로 방향을 바꾸며 올라가는 다섯 개의 직육면체 단|R 0,-29,0 0,29,0 2 m;B -13,-21,0 29,5,12 a;B 0,-10,-12 12,5,29 s;B 13,1,0 29,5,12 a;B 0,12,12 12,5,29 s;B -13,23,0 29,5,12 a
+orbit_peach_seesaw|복숭아빛 시소|DFA18D|728FBD|긴 얇은 렌즈 위에서 비켜 놓인 작은 원판과 큰 타원이 균형|P 0 14 -10,-25/10,-25/0,-6 s;S -34,0,0,1/0,1,0,4/34,7,0,1 a;C -25,8,0 8 4 s;E 22,16,0 11,8,6 a
+orbit_turquoise_drift|터키석 표류|3AA8A6|D69BC4|공중에 벌어진 다섯 마름모 판이 짧은 선으로 이어진 흐름|P -5 4 -33,-11/-22,0/-11,-11/-22,-22 a;P 0 4 -12,6/0,19/12,6/0,-7 s;P 8 4 12,19/23,31/34,19/23,7 a;R -11,-11,-5 -12,6,0 1 m;R 12,6,0 12,19,8 1 m;R 0,-7,0 10,-26,0 1 m;E 10,-26,0 4,4,4 s
+orbit_gold_afterimage|금빛 잔상|D6B260|8DB9CD|멀어지며 낮아지는 네 수직판과 맨 앞 작은 파란 구슬|B -23,3,-12 5,53,20 a;B -8,-3,-4 5,41,20 s;B 7,-10,4 5,27,20 a;B 22,-16,12 5,15,20 s;E 30,-21,22 5,5,5 s
+'''
+DATA={r.split('|')[0]:r.split('|')[1:] for r in ROWS.strip().splitlines()}
+SUBJECTS={k:ObjectSpec(k,v[0],'특집','decade_objects_b21_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()}
+COLORS={k:s.color for k,s in SUBJECTS.items()}
+FEATURES={k:v[3] for k,v in DATA.items()}
+SUBJECT_THEMES={k:'original_balance_sculptures' for k in DATA}
+EVENT_KINDS={}
+SOURCE_INFO={k:{'kind':'authored_original_sculpture','source':'48차 독립 창작 조각',
+    'license':'프로젝트 라이선스','topic_fit':v[3],
+    'original_composition':True,'existing_artwork_depiction':False,
+    'visual_convention':'실존 조각 작품의 재현이 아닌 자체 창작물입니다. 얇은 판과 지지대의 연결을 구별하는 배색입니다.'} for k,v in DATA.items()}
+
+def geometry(spec,color,base_parts=None):
+    name,main,accent,feature,recipe=DATA[spec.key]
+    b=_Builder(_linear(main));b.colors.update(a=_linear(main),s=_linear(accent),m=_linear('AFC2CA'))
+    for command in recipe.split(';'):
+        if command.startswith('F '):plate(b,command)
+        else:_command(b,command)
+    _pose(b,0,.05,.27,-.12)
+    xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2
+    scale=68/max(xyz.max(0)-xyz.min(0));out=[]
+    for (v,ix),c,m,r in b.parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
+    return out
--- before/src/decade_objects_b22_46.py
+++ after/src/decade_objects_b22_46.py
@@ -0,0 +1,116 @@
+"""Original apiary equipment studies, kept outside the published registry until review.
+
+Source photographs are not redistributed. Geometry is authored from functional
+descriptions, and simplified parts are not claimed as exact product replicas.
+"""
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_objects_b02_46 import _Builder
+from decade_objects_b07_46 import _command, _linear, _pose
+
+# key|Korean name|main|accent|identifying structure|explicit construction
+ROWS='''
+apiary_queen_excluder|여왕벌 격리판|B6C6D2|D3A261|넓은 나무 틀 안에 촘촘히 평행한 금속 막대를 건 격리판|B -29,0,0 4,49,4 s;B 29,0,0 4,49,4 s;B 0,24,0 62,4,4 s;B 0,-24,0 62,4,4 s
+apiary_empty_frame|벌집 지지 틀|CB9557|704B32|윗막대 양끝이 돌출된 빈 직사각 소초 지지 틀|B 0,24,0 70,5,5 a;B -27,0,0 5,48,4 a;B 27,0,0 5,48,4 a;B 0,-24,0 56,4,4 s;R -24,-14,0 24,-14,0 .45 m;R -24,0,0 24,0,0 .45 m;R -24,14,0 24,14,0 .45 m
+apiary_entrance_reducer|벌통 출입구 조절대|E3B87F|568B9A|길쭉한 목재 바에 서로 폭이 다른 두 출입 홈|B -25,0,0 15,12,10 a;B 0,3,0 36,6,10 a;B 27,0,0 10,12,10 a;B -8,-3,0 20,6,10 s
+apiary_entrance_feeder|벌통 입구 급이기|82BCC8|F0CB73|납작한 입구 받침과 뒤집힌 투명 용기·꿀색 내용물|B 0,-24,0 47,6,29 s;B -23,-21,0 18,5,18 a;L 8,0,0 0,-20/13,-20/14,-15/14,19/10,24/0,24 a;C 8,-17,0 14 4 m;L 8,-3,0 0,-12/11,-12/11,13/0,13 s
+apiary_pollen_trap|화분 채집기|609E73|E4BB61|벌이 통과하는 구멍판과 아래로 빠지는 서랍|B -26,2,0 4,36,30 a;B 26,2,0 4,36,30 a;B 0,20,0 56,4,30 a;B 0,-12,0 48,5,27 s;B 0,-24,4 54,14,36 s;B 0,-24,24 13,4,4 m
+apiary_propolis_mat|프로폴리스 채취 매트|9C6951|D6B68A|탄성 직사각 매트의 서로 직교하는 가는 틈|B -30,0,0 3,48,2 a;B 30,0,0 3,48,2 a;B 0,-24,0 62,3,2 a;B 0,24,0 62,3,2 a
+apiary_porter_escape|포터식 탈봉기|E4D8A6|768A9F|타원 덮개 안에 한쪽으로 모이는 두 금속 스프링 문|E 0,0,0 30,18,3 a;B 0,0,4 43,15,2 s;R -19,7,6 0,1,6 .8 m;R -19,-7,6 0,-1,6 .8 m;R 19,7,6 2,1,6 .8 m;R 19,-7,6 2,-1,6 .8 m;B 0,0,7 4,4,2 d
+apiary_queen_shipping_cage|여왕벌 운송 상자|D2AA72|759CB0|한쪽 먹이마개와 세 개의 둥근 방을 가진 망 덮개 상자|B 0,0,-3 66,24,10 a;B 26,0,3 11,21,9 w;O -19,0,5 8 1 m xy;O 0,0,5 8 1 m xy;O 17,0,5 6 1 m xy
+apiary_queen_marking_tube|여왕벌 표시용 관|77B8C4|F1D7A1|열린 투명 원통과 위쪽 격자·아래쪽 밀어 올리는 피스톤|L 0,0,0 12,-25/14,-25/14,24/12,24/12,-25 a;C 0,-19,0 11 6 w;R 0,-43,0 0,-19,0 2 s;C 0,-43,0 10 3 s;O 0,25,0 14 1.5 m xz
+apiary_larva_grafting_tool|유충 이충침|C45243|F0C77A|붉은 손잡이 끝에 휘어진 가는 유충 받침 촉|L 0,-7,0 0,-28/4,-27/5,-20/4,12/2,18/0,18 a;R 0,11,0 0,29,0 .9 m;T 0,29,0/2,34,0/7,35,0 .7 s;E 8,35,0 3,.7,1 s;O 0,-12,0 5 .5 s xz
+apiary_queen_cell_bar|왕대 육성 막대|D8AC68|B86842|나무 막대 아래 일렬로 매단 다섯 작은 왕완|B 0,17,0 70,6,9 a;B -32,24,0 5,12,9 s;B 32,24,0 5,12,9 s
+apiary_comb_spacing_comb|벌집 간격 맞춤 빗|598DB1|D6B477|손잡이 아래로 아홉 굵은 이가 내려오는 간격 빗|B 0,7,0 68,8,5 a;B 0,24,0 22,8,8 s;R -8,20,0 -8,11,0 2 m;R 8,20,0 8,11,0 2 m
+apiary_frame_lifting_grip|벌집 틀 집게|B58C62|97AEB9|두 손잡이가 관절을 사이에 두고 아래의 넓은 턱을 오므리는 집게|R -18,30,0 -7,5,0 3 a;R 18,30,0 7,5,0 3 a;R -7,5,0 19,-17,0 2.5 m;R 7,5,0 -19,-17,0 2.5 m;C 0,0,0 5 7 m;B -19,-20,0 10,7,11 s;B 19,-20,0 10,7,11 s
+apiary_frame_rest|벌집 틀 임시 걸이|ABBDC8|CFA26E|벌통 벽에 걸치는 두 갈고리와 밖으로 뻗는 평행 지지 팔|T -22,24,-8/-22,31,-8/-22,31,4/-22,-20,4/-22,-20,29 2 a;T 22,24,-8/22,31,-8/22,31,4/22,-20,4/22,-20,29 2 a;R -22,-20,29 22,-20,29 2 m;R -22,-1,4 22,-1,4 1.3 s
+apiary_uncapping_knife|밀개 제거 칼|915D3F|D5DDE0|긴 목재 손잡이와 넓고 얇으며 끝이 둥근 가열 칼날|B -22,0,0 27,9,8 a;R -8,0,0 1,0,0 2 m;P 0 2 0,-8/32,-8/40,-4/40,4/32,8/0,8 s;T -35,0,0/-42,-8,0/-40,-18,0 1 d
+apiary_uncapping_fork|밀개 제거 포크|C86F43|B9C8D1|주황 손잡이 끝에서 넓게 펼쳐지는 열두 가는 바늘|L 0,-13,0 0,-25/5,-23/6,-8/4,10/0,12 a;P 0 3 -13,-1/13,-1/17,11/-17,11 s
+apiary_uncapping_tray|밀개 받침 통|76A8B9|E7D5A3|높은 직사각 받침 통과 가로로 얹힌 벌집 지지 가로대|B 0,-24,0 60,4,35 a;B -29,-5,0 3,38,35 a;B 29,-5,0 3,38,35 a;B 0,-5,-17 60,38,3 a;B 0,-5,17 60,38,3 a;B 0,17,0 66,5,6 s;R 20,-22,18 20,-22,26 2 m
+apiary_solar_wax_melter|태양열 밀랍 용해기|6B837B|E9BE62|경사진 유리 뚜껑 아래 검은 흡열판과 낮은 밀랍 수집 홈|B 0,-22,0 62,5,42 a;P 0 42 -30,-20/30,-20/30,17/-30,-4 a;F -28,-3,-20/28,17,-20/28,17,20/-28,-3,20 s;B 14,-17,0 21,5,30 d;R -30,-23,-15 -30,-31,-15 2 m;R 30,-23,15 30,-31,15 2 m
+apiary_spur_wire_embedder|소초 철선 매입 바퀴|D2A36D|D5B16B|목제 손잡이 끝의 작은 톱니 금속 원판|L 0,-12,0 0,-24/4,-23/5,-10/3,12/0,14 a;R 0,3,0 0,21,0 1.5 m;C 0,24,0 7 3 s
+apiary_wax_tube_fastener|소초 밀랍 접착관|BC8155|AABEC9|액체 밀랍을 담는 긴 원통 관과 뾰족한 출구·측면 손잡이|L 0,0,0 0,-28/2,-26/8,-17/8,21/10,24/0,24 s;T 8,11,0/19,11,0/19,-8,0/8,-8,0 2 a;R 0,-26,0 0,-37,0 1.2 m;O 0,25,0 10 1 m xz
+apiary_frame_wiring_jig|벌집 틀 철선 작업대|548A99|DEB67B|넓은 평판의 고정 핀과 한쪽 릴·조임 손잡이|B 0,-13,0 66,5,46 a;B -28,-5,-15 5,12,7 s;B 28,-5,-15 5,12,7 s;B -28,-5,15 5,12,7 s;B 28,-5,15 5,12,7 s;C -22,5,0 9 10 m;R -22,-2,0 -22,16,0 1.5 m;R 18,-7,0 18,8,0 2 m;R 18,8,0 28,8,0 2 s
+apiary_comb_section_cutter|벌집꿀 절단 틀|B9CED0|BA794F|손잡이가 달린 속 빈 사각 금속 절단 프레임|B -23,0,0 2,39,18 a;B 23,0,0 2,39,18 a;B 0,-19,0 46,2,18 a;B 0,19,0 46,2,18 a;T -13,20,0/-13,32,0/13,32,0/13,20,0 2 s
+apiary_honey_gate|채밀 통 꿀 배출 밸브|E7B75A|8EACB4|넓은 원형 배출구와 회전하는 문·나비나사|C 0,0,0 16 8 a;O 0,0,6 15 3 s xy;E 8,10,11 15,15,2 a;R 17,18,4 17,18,17 2 m;B 17,18,18 13,3,4 s;C -17,0,0 5 12 m
+apiary_queen_cup_mould|왕완 성형봉|A47B53|EAD2A3|굵은 손잡이 아래의 매끈한 둥근 밀랍 성형 촉|L 0,0,0 0,-34/3,-33/4,-29/4,-8/8,-4/9,9/7,25/0,29 a;O 0,-6,0 7 1 s xz;O 0,13,0 8 1 s xz
+apiary_langstroth_hive|가동식 벌통|6DABB7|E6C776|층층이 쌓은 벌통 상자와 금속 덮개·넓은 출입 발판|B 0,-21,0 48,20,35 a;B 0,0,0 48,19,35 w;B 0,19,0 48,17,35 s;B 0,30,0 55,5,42 m;B 0,-34,5 57,5,51 s;B 0,-29,18 25,3,3 d;B 0,-19,19 17,3,3 s;B 0,1,19 17,3,3 a;B 0,20,19 17,3,3 w;B -19,-39,-11 6,8,7 a;B 19,-39,18 6,8,7 a
+apiary_bee_veil|양봉 방충 모자|DFD6B4|63829C|넓은 챙 아래 얼굴 둘레를 감싸는 검은 망과 어깨 깃|E 0,23,0 17,9,16 a;L 0,18,0 0,0/28,0/28,2/0,2 s;O 0,-20,0 23 1 a xz;L 0,-23,0 0,-2/29,-2/23,3/0,3 a
+apiary_queen_clip_catcher|여왕벌 포획 클립|8DBD99|D9D5A0|통풍 틈이 있는 두 곡면 턱과 위로 벌어진 누름 손잡이|E -8,-5,0 11,20,12 a;E 8,-5,0 11,20,12 a;B -10,23,0 8,22,5 s;B 10,23,0 8,22,5 s;C 0,12,0 5 16 m
+apiary_wire_crimper|벌집 철선 장력기|D45E53|B9C8C4|납작한 붉은 손잡이 앞에 나란히 물리는 두 홈 바퀴|B 0,-16,0 19,34,7 a;B -8,6,0 6,16,5 a;B 8,6,0 6,16,5 a;C -6,15,0 6 5 s;C 6,15,0 6 5 s;R -6,15,-5 -6,15,5 1 m;R 6,15,-5 6,15,5 1 m
+apiary_uncapping_roller|밀개 제거 롤러|EEE0B5|C18458|가시가 촘촘한 넓은 흰 롤러와 ㄱ자로 꺾인 손잡이|C 0,15,0 8 40 w;T 0,15,-23/17,15,-23/17,-13,-23 1.7 m;L 17,-20,-23 0,-14/4,-13/5,-6/4,10/0,12 s
+apiary_queen_cell_protector|왕대 보호 덮개|BD854A|D9BA82|왕대 주위를 감싸는 세로 틈의 길쭉한 개방 보호관|O 0,24,0 12 1.5 s xz;O 0,-24,0 8 1.5 s xz;C 0,28,0 14 4 a
+apiary_honey_bottle_filler|꿀 정량 충전기|7BA6A0|C3CDD4|받침 위의 펌프 본체와 위로 휘어진 충전 노즐·발 스위치|B 0,-26,0 61,5,43 s;B -13,-8,-6 28,32,25 a;C -13,11,-6 11 6 m;B -13,-3,8 19,12,2 d;T -4,11,-6/15,24,-6/26,24,-6/26,1,-6 2 s;B 22,-20,-5 21,4,19 a;B -25,-29,30 15,4,9 d;T -25,-29,30/-35,-28,22/-33,-16,-10/-24,-14,-10 .7 d
+'''
+DATA={r.split('|')[0]:r.split('|')[1:] for r in ROWS.strip().splitlines()}
+SUBJECTS={k:ObjectSpec(k,v[0],'특집','decade_objects_b22_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()}
+COLORS={k:s.color for k,s in SUBJECTS.items()}
+FEATURES={k:v[3] for k,v in DATA.items()}
+SUBJECT_THEMES={k:'apiary_equipment' for k in DATA}
+EVENT_KINDS={}
+SOURCE_INFO={k:{'kind':'authored_equipment_interpretation','source':'Texas Master Beekeeper Program: Beekeeping Equipment',
+ 'url':'https://extensionentomology.tamu.edu/wp-content/uploads/sites/5/2016/10/Beekeeping-Equipment_Texas.pdf',
+ 'license':'자체 제작 기하 · 출처 사진 미포함','topic_fit':v[3],
+ 'visual_convention':'교육용 구조 단순화와 구별용 배색입니다. 제품 치수 재현이 아닙니다.',
+ 'photographic_review_complete':False} for k,v in DATA.items()}
+
+def geometry(spec,color,base_parts=None):
+    name,main,accent,feature,recipe=DATA[spec.key]
+    b=_Builder(_linear(main));b.colors.update(a=_linear(main),s=_linear(accent),m=_linear('B8C8D2'),d=_linear('293239'),w=_linear('EEE1C7'))
+    for command in recipe.split(';'):_command(b,command)
+    key=spec.key
+    if key=='apiary_queen_excluder':
+        for x in range(-24,25,4):b.R((x,-21,0),(x,21,0),.7,'m')
+    elif key=='apiary_entrance_feeder':
+        # Open the front of the jar to expose the liquid and feed outlet.
+        (v,ix),tint,metal,rough=b.parts[2]
+        triangles=ix.reshape(-1,3);keep=v[triangles,2].mean(axis=1)<0
+        b.parts[2]=((v,triangles[keep].reshape(-1)),tint,metal,rough)
+        b.O((8,24,0),10,.65,'m','xz');b.O((8,-15,0),14,.65,'m','xz')
+    elif key=='apiary_propolis_mat':
+        for x in range(-26,27,4):b.R((x,-22,0),(x,22,0),.65,'a')
+        for y in range(-20,21,4):b.R((-28,y,0),(28,y,0),.65,'s')
+    elif key=='apiary_pollen_trap':
+        for x in range(-21,22,7):
+            for y in (-4,4,12):b.O((x,y,16),2.5,.7,'m','xy')
+    elif key=='apiary_queen_shipping_cage':
+        for x in range(-29,24,4):b.R((x,-10,7),(x,10,7),.35,'m')
+    elif key=='apiary_queen_marking_tube':
+        for x in range(-10,11,5):b.R((x,25,-9),(x,25,9),.45,'m')
+        for z in range(-10,11,5):b.R((-9,25,z),(9,25,z),.45,'m')
+    elif key=='apiary_queen_cell_bar':
+        for x in (-26,-13,0,13,26):b.L((x,0,0),[(0,-12),(3,-11),(5,2),(6,9),(4.5,9),(3.5,2),(1,-9),(0,-9)],'s')
+        b.B((-35,-1,0),(4,40,9),'a');b.B((35,-1,0),(4,40,9),'a')
+    elif key=='apiary_comb_spacing_comb':
+        for x in range(-28,29,7):b.B((x,-8,0),(4,23,4),'a')
+    elif key=='apiary_uncapping_fork':
+        for x in np.linspace(-16,16,12):b.R((float(x),10,0),(float(x),31,3),.48,'m')
+    elif key=='apiary_spur_wire_embedder':
+        for a in np.linspace(0,np.pi*2,15,endpoint=False):b.E((8*np.cos(a),24,8*np.sin(a)),(1.2,1.8,1.2),'s')
+    elif key=='apiary_bee_veil':
+        for angle in np.linspace(0,np.pi*2,28,endpoint=False):
+            x=23*np.cos(angle);z=23*np.sin(angle);b.R((x,-20,z),(x,17,z),.4,'d')
+        for y in range(-18,18,5):b.O((0,y,0),23,.4,'d','xz')
+    elif key=='apiary_queen_clip_catcher':
+        for y in range(-20,10,5):
+            b.R((-18,y,10),(-2,y,10),.8,'d');b.R((2,y,10),(18,y,10),.8,'d')
+    elif key=='apiary_uncapping_roller':
+        for y in range(-3,34,5):
+            for angle in np.linspace(0,np.pi*2,12,endpoint=False):
+                x=8*np.cos(angle);z=8*np.sin(angle)
+                b.R((x,y,z),(x*1.27,y,z*1.27),.7,'w')
+    elif key=='apiary_queen_cell_protector':
+        for angle in np.linspace(0,np.pi*2,14,endpoint=False):
+            x=np.cos(angle);z=np.sin(angle);b.R((8*x,-24,8*z),(12*x,24,12*z),.8,'a')
+    _pose(b,0,.08,.31,-.13)
+    xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2
+    scale=68/max(xyz.max(0)-xyz.min(0));out=[]
+    for (v,ix),c,m,r in b.parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
+    return out
+
+# Additional primary catalog references for equipment absent from the course slides.
+for _key in ('apiary_uncapping_roller','apiary_honey_bottle_filler','apiary_wire_crimper','apiary_queen_clip_catcher'):
+    SOURCE_INFO[_key]['source']='Dadant & Sons, beekeeping equipment catalog'
+    SOURCE_INFO[_key]['url']='https://www.dadant.com/wp-content/uploads/2026/03/2026_DADANT_CATALOG_Complete_Links.pdf'
+SOURCE_INFO['apiary_entrance_feeder']['visual_convention']='앞쪽 용기 벽을 연 단면 표현입니다. 내부 급이액과 입구 받침을 보여 주며 투명 재질을 완전히 재현하지 않습니다.'
--- before/src/decade_registry46.py
+++ after/src/decade_registry46.py
@@ -0,0 +1,75 @@
+"""독립 제작 묶음의 연결. 실제 모형이 없는 날짜를 만들어내지 않습니다."""
+from dataclasses import replace
+from subject_names46 import display_name
+import importlib
+import hashlib,json,re,sys
+from pathlib import Path
+from functools import lru_cache
+
+MODULES=('decade_botanical46','decade_nature46','decade_objects46')
+
+def batch_manifest():
+    root=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))
+    path=root/'assets/daily-subjects/production-batches.json'
+    if not path.exists():return []
+    data=json.loads(path.read_bytes())
+    if data.get('schema_version')!=1:raise ValueError('제작 묶음 버전 오류')
+    seen=set();result=[]
+    for row in data.get('modules',[]):
+        name=row['module']
+        if not re.fullmatch(r'decade_(botanical|nature|objects)_b[0-9]{2,4}_46',name) or name in seen:raise ValueError('제작 묶음 이름 오류: '+name)
+        if not row.get('ready_keys') or len(row['ready_keys'])!=len(set(row['ready_keys'])):raise ValueError('제작 준비 목록 오류: '+name)
+        seen.add(name);result.append(row)
+    return result
+
+@lru_cache(maxsize=1)
+def modules():
+    result=[]
+    additional=batch_manifest()
+    for name in (*MODULES,*(row['module'] for row in additional)):
+        try:module=importlib.import_module(name)
+        except ModuleNotFoundError as error:
+            if error.name==name:continue
+            raise
+        result.append(module)
+        if name not in MODULES:
+            row=next(row for row in additional if row['module']==name)
+            if set(module.SUBJECTS)!=set(row['ready_keys']):raise ValueError('공개한 모형과 준비 목록 불일치: '+name)
+            # 배포본은 소스 대신 번들 모듈을 사용하며 빌드 때 같은 목록을 수집합니다.
+            if not getattr(sys,'frozen',False) and hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()!=row['source_sha256']:
+                raise ValueError('준비 확인 뒤 제작 묶음이 변경됨: '+name)
+    return tuple(result)
+
+def subjects():
+    result={}
+    for module in modules():
+        for key,spec in module.SUBJECTS.items():
+            if key in result:raise ValueError('제작 묶음 사이의 소재 ID 중복: '+key)
+            if key!=spec.key or not spec.recipe.startswith(module.__name__.removesuffix('46').rstrip('_')+'_'):
+                raise ValueError('제작 묶음의 모형 식별 불일치: '+key)
+            result[key]=replace(spec,name=display_name(key,spec.name))
+    return result
+
+def subject_for_id(key):
+    for module in modules():
+        if key in module.SUBJECTS:
+            spec=module.SUBJECTS[key];return replace(spec,name=display_name(key,spec.name))
+    raise KeyError(key)
+
+def geometry(spec,color):
+    for module in modules():
+        if spec.key in module.SUBJECTS:return module.geometry(spec,color)
+    raise KeyError(spec.key)
+
+def metadata(key):
+    for module in modules():
+        if key in module.SUBJECTS:
+            source_info=getattr(module,'SOURCE_INFO',{}).get(key,{})
+            # Keep source attribution and declared display adaptations together.
+            from art_direction46 import owner
+            visual=owner(key)
+            source_info=getattr(visual,'SOURCE_INFO',{}).get(key,source_info)
+            return {'module':module.__name__,'event_kinds':getattr(module,'EVENT_KINDS',{}).get(key,[]),
+                    'theme':getattr(module,'SUBJECT_THEMES',{}).get(key,''),
+                    'source_info':source_info}
+    raise KeyError(key)
--- before/src/design_names48.py
+++ after/src/design_names48.py
@@ -0,0 +1,94 @@
+"""Reviewed artwork names, independent of UI labels and stable material IDs."""
+from pathlib import Path
+from functools import lru_cache
+import json,re,sys
+from locale_catalog48 import LANGUAGES,unique_object
+from i18n import get_language,translate as t
+
+LANGUAGE_CODES=frozenset(code for code,_ in LANGUAGES)
+MAX_BYTES=16*1024*1024
+
+def root():
+    return Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/design-names'
+
+def _text(value):
+    return isinstance(value,str) and 1<=len(value)<=200 and bool(value.strip()) and not any(ord(c)<32 for c in value)
+
+def validate_localizations(value):
+    if (not isinstance(value,dict) or len(value)>len(LANGUAGE_CODES)
+            or any(code not in LANGUAGE_CODES or not _text(text) for code,text in value.items())):
+        raise ValueError('Invalid artwork name localizations')
+    return dict(value)
+
+@lru_cache(maxsize=20)
+def load_names(language,directory=None):
+    if language not in LANGUAGE_CODES:raise ValueError('Invalid artwork name language')
+    path=(Path(directory) if directory is not None else root())/(language+'.json')
+    try:
+        with path.open('rb') as source:raw=source.read(MAX_BYTES+1)
+        if len(raw)>MAX_BYTES:raise ValueError('Artwork name catalog too large')
+        value=json.loads(raw,object_pairs_hook=unique_object)
+        if (not isinstance(value,dict) or type(value.get('schema_version')) is not int
+                or value['schema_version']!=1 or value.get('language')!=language
+                or not isinstance(value.get('names'),dict) or len(value['names'])>60000):
+            raise ValueError('Artwork name catalog identity or structure mismatch')
+        for key,row in value['names'].items():
+            if (not re.fullmatch(r'[A-Za-z0-9_-]{1,200}',key) or not isinstance(row,dict)
+                    or not _text(row.get('source_name')) or not _text(row.get('text'))
+                    or row.get('review_state') not in ('draft','ready')):
+                raise ValueError('Artwork name entry invalid')
+        return value
+    except (OSError,ValueError,TypeError) as error:
+        # A missing/bad optional name never removes an otherwise valid drawing.
+        # Cache the failure too, rather than rereading a broken file every frame.
+        return {'names':{},'error':str(error)}
+
+def _reviewed_name(language,key,source_name,directory=None):
+    catalog=load_names(language,str(directory) if directory is not None else None)
+    row=catalog['names'].get(key)
+    if row and row['review_state']=='ready' and row['source_name']==source_name:return row['text']
+    return None
+
+def localizations_for(key,source_name,directory=None):
+    result={}
+    for language,_ in LANGUAGES:
+        if language=='ko':continue
+        translated=_reviewed_name(language,key,source_name,directory)
+        if translated:result[language]=translated
+    corrected=_reviewed_name('ko',key,source_name,directory)
+    if result or corrected:result['ko']=corrected or source_name
+    return result
+
+def display_subject_name(key,source_name,localizations=None):
+    language=get_language()
+    if localizations is not None:
+        provided=validate_localizations(localizations)
+        if language in provided:
+            # Only repair the exact archived source form. An independently
+            # supplied public title remains authoritative for that package.
+            if language!='ko' or provided[language]!=source_name:return provided[language]
+    if language=='ko':return _reviewed_name('ko',key,source_name) or source_name
+    translated=_reviewed_name(language,key,source_name)
+    return translated if translated is not None else t(source_name)
+
+def display_design_name(design):
+    return display_subject_name(getattr(design,'object_id',''),design.title)
+
+def name_coverage(subjects,languages=None,directory=None):
+    languages=tuple(languages) if languages is not None else tuple(code for code,_ in LANGUAGES)
+    if len(set(languages))!=len(languages) or any(code not in LANGUAGE_CODES for code in languages):
+        raise ValueError('Artwork name coverage languages invalid')
+    rows=list(subjects);keys=[row['render_key'] for row in rows]
+    if len(keys)!=len(set(keys)):raise ValueError('Duplicate artwork identity in name coverage')
+    result={'required_subjects':len(rows),'by_language':{},'complete':True}
+    for language in languages:
+        missing=[] if language=='ko' else [row['render_key'] for row in rows
+            if _reviewed_name(language,row['render_key'],row['name'],directory) is None]
+        result['by_language'][language]={'ready':len(rows)-len(missing),'required':len(rows),'missing':missing}
+        if missing:result['complete']=False
+    return result
+
+def require_name_coverage(subjects,languages=None,directory=None):
+    report=name_coverage(subjects,languages,directory)
+    if not report['complete']:raise ValueError('Artwork name translations are incomplete')
+    return report
--- before/src/design_probe49.py
+++ after/src/design_probe49.py
@@ -0,0 +1,32 @@
+"""Finite anonymous-download check in a new, explicit diagnostic directory."""
+import argparse,json,sys,time
+from pathlib import Path
+from datetime import date
+
+def run(argv):
+    parser=argparse.ArgumentParser()
+    parser.add_argument('--design-sync-probe',action='store_true')
+    parser.add_argument('--data-dir',type=Path,required=True)
+    args=parser.parse_args(argv)
+    directory=args.data_dir.absolute()
+    if directory.exists() or any(p.is_symlink() or (hasattr(p,'is_junction') and p.is_junction()) for p in directory.parents):
+        raise ValueError('A new diagnostic directory is required')
+    directory.mkdir(parents=False)
+    from PySide6.QtCore import QCoreApplication
+    from design_sync47 import DesignSync
+    application=QCoreApplication.instance() or QCoreApplication([])
+    root=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))
+    service=DesignSync(directory,json.loads((root/'assets/design-channel47.json').read_bytes()))
+    started=time.monotonic()
+    try:
+        result=service.refresh(date.today().isoformat()[:7])
+        result.update(ok=result.get('state') in ('current','updated'),
+            markers=len(list(service.root.glob('*.active.json'))))
+    except Exception as error:
+        import traceback
+        result={'ok':False,'error':type(error).__name__,'http_status':getattr(error,'code',None),
+                'message':str(error)[:600],'traceback':traceback.format_exc()}
+    result.update(frozen=bool(getattr(sys,'frozen',False)),actual_anonymous_network=True,
+        elapsed_seconds=round(time.monotonic()-started,3),installed_user_cache_modified=False)
+    (directory/'design-result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
+    return 0 if result['ok'] else 1
--- before/src/design_publish48.py
+++ after/src/design_publish48.py
@@ -0,0 +1,125 @@
+"""Plan immutable artwork uploads, then switch the manifest after verified downloads.
+
+This module never acquires credentials or marks a planned upload as completed.
+The caller supplies actual Drive upload and anonymous-download receipts.
+"""
+from pathlib import Path
+from copy import deepcopy
+import hashlib,json,re
+
+from design_sync47 import valid_month,validate_manifest,verify_package,drive_url,fetch,MAX_PACK
+
+def sha(raw):return hashlib.sha256(raw).hexdigest()
+def encoded(value):return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
+
+def _protected_ids(manifest):
+    return {row['file_id'] for row in manifest['months'].values()}.union(
+        manifest.get('countries',{}).values(),manifest.get('cities',{}).values())
+
+def _package_path(root,relative):
+    root=Path(root).resolve()
+    path=(root/relative).resolve()
+    if not path.is_relative_to(root) or path.suffix.lower()!='.zip' or not path.is_file():
+        raise ValueError('월별 그림 묶음 경로를 확인해 주세요.')
+    return path
+
+def prepare(root,catalog,previous,inventory,hold_dates=()):
+    """Produce private upload instructions; existing country/city channels survive."""
+    if not isinstance(catalog.get('monthly_packages'),dict) or not catalog['monthly_packages']:
+        raise ValueError('배포할 월별 그림 묶음이 아직 없습니다.')
+    if previous is not None:validate_manifest(previous)
+    base=deepcopy(previous) if previous is not None else {'schema_version':1,'revision':1,'months':{},'countries':{},'cities':{}}
+    protected=sorted(_protected_ids(base))
+    by_name={}
+    for row in inventory:
+        name=row.get('name')
+        if not name or row.get('trashed'):continue
+        by_name.setdefault(name,[]).append(row)
+    actions=[]
+    for month,entry in sorted(catalog['monthly_packages'].items()):
+        if not valid_month(month):raise ValueError('지원 범위 밖의 연월입니다.')
+        path=_package_path(root,entry['path']);raw=path.read_bytes()
+        if sha(raw)!=entry['sha256'] or len(raw)!=entry['bytes']:
+            raise ValueError('그림 묶음과 제작 기록이 다릅니다: '+month)
+        metadata=verify_package(raw,month)
+        held=set(metadata['dates']).union(metadata.get('specials',{})).intersection(hold_dates)
+        if held:raise ValueError('공개 검토가 남은 날짜가 있습니다: '+', '.join(sorted(held)))
+        if len(metadata['dates'])!=entry['ordinary_dates'] or len(metadata.get('specials',{}))!=entry['special_dates']:
+            raise ValueError('그림 날짜 수량과 제작 기록이 다릅니다: '+month)
+        # Every content change gets a distinct file; the known-good previous file remains.
+        name=month+'.'+entry['sha256']+'.zip'
+        old=base['months'].get(month)
+        if old and old['sha256']==entry['sha256'] and old['bytes']==entry['bytes']:
+            action='retain';identity=old['file_id']
+        elif name in by_name:
+            matches={row['id']:row for row in by_name[name]}
+            if len(matches)!=1:raise ValueError('같은 그림 묶음 이름의 Drive 파일이 여러 개입니다: '+name)
+            identity=next(iter(matches));drive_url(identity);action='verify_existing'
+            if identity in protected:raise ValueError('기존 배포 파일을 덮어쓸 수 없습니다. 새 파일로 올려 주세요.')
+        else:identity=None;action='upload'
+        actions.append({'month':month,'action':action,'file_name':name,'file_id':identity,
+                        'local_path':str(path),'sha256':entry['sha256'],'bytes':entry['bytes'],
+                        'protected_file_ids':protected})
+    plan={'schema_version':1,'base':base,'base_sha256':sha(encoded(base)),
+          'actions':actions,'new_remote_manifest_written':False}
+    plan['plan_sha256']=sha(encoded(plan))
+    return plan
+
+def finalize(plan,receipts,current_manifest):
+    """Keep the old public manifest unless every changed pack is publicly readable."""
+    unsealed={k:v for k,v in plan.items() if k!='plan_sha256'}
+    if sha(encoded(unsealed))!=plan['plan_sha256']:raise ValueError('게시 계획이 바뀌었습니다. 다시 준비해 주세요.')
+    if sha(encoded(plan['base']))!=plan['base_sha256']:raise ValueError('게시 기준 기록이 바뀌었습니다.')
+    current=current_manifest if current_manifest is not None else {'schema_version':1,'revision':1,'months':{},'countries':{},'cities':{}}
+    if sha(encoded(current))!=plan['base_sha256']:
+        raise ValueError('다른 게시자가 배포 목록을 갱신했습니다. 새 목록으로 다시 준비해 주세요.')
+    verified={}
+    for row in receipts:
+        if row['month'] in verified:raise ValueError('다운로드 확인 기록이 중복됐습니다.')
+        verified[row['month']]=row
+    expected={row['month'] for row in plan['actions'] if row['action']!='retain'}
+    if set(verified)!=expected:raise ValueError('아직 다운로드 확인이 끝나지 않은 묶음이 있습니다.')
+    result=deepcopy(plan['base'])
+    for action in plan['actions']:
+        path=Path(action['local_path'])
+        if not path.is_file() or path.stat().st_size!=action['bytes'] or sha(path.read_bytes())!=action['sha256']:
+            raise ValueError('준비 이후 원본 그림 묶음이 바뀌었습니다: '+action['month'])
+        if action['action']=='retain':continue
+        row=verified[action['month']];drive_url(row['file_id'])
+        if row['file_id'] in _protected_ids(plan['base']):
+            raise ValueError('기존 배포 파일을 덮어쓸 수 없습니다. 새 파일로 올려 주세요.')
+        if (row.get('public_download_verified') is not True or row['sha256']!=action['sha256']
+                or row['bytes']!=action['bytes'] or row.get('file_name')!=action['file_name']
+                or action['file_id'] is not None and action['file_id']!=row['file_id']):
+            raise ValueError('실제 공개 다운로드 결과가 그림 묶음과 다릅니다: '+action['month'])
+        result['months'][action['month']]={k:row[k] for k in ('file_id','sha256','bytes')}
+    if result['months']!=plan['base']['months']:result['revision']+=1
+    return validate_manifest(result)
+
+def verify_uploaded(action,remote,download=fetch):
+    """Issue a receipt only after a real anonymous download matches the local pack."""
+    identity=remote['id'];drive_url(identity)
+    if action['action']!='retain' and identity in action.get('protected_file_ids',[]):
+        raise ValueError('기존 배포 파일을 덮어쓸 수 없습니다. 새 파일로 올려 주세요.')
+    if remote.get('name')!=action['file_name']:raise ValueError('업로드한 파일 이름이 계획과 다릅니다.')
+    if action['file_id'] is not None and identity!=action['file_id']:
+        raise ValueError('기존 파일 ID가 달라졌습니다.')
+    raw=download(identity,MAX_PACK)
+    if len(raw)!=action['bytes'] or sha(raw)!=action['sha256']:
+        raise ValueError('로그인 없는 다운로드 결과가 원본과 다릅니다.')
+    verify_package(raw,action['month'])
+    return {'month':action['month'],'file_id':identity,'file_name':remote['name'],
+            'bytes':len(raw),'sha256':sha(raw),'public_download_verified':True}
+
+def verify_manifest(identity,expected,download=fetch):
+    drive_url(identity)
+    raw=download(identity,1024*1024);observed=validate_manifest(json.loads(raw))
+    if encoded(observed)!=encoded(expected):raise ValueError('공개 배포 목록이 게시 결과와 다릅니다.')
+    return {'manifest_file_id':identity,'public_download_verified':True,
+            'revision':observed['revision'],'downloaded_sha256':sha(raw)}
+
+def write_atomic(path,manifest):
+    validate_manifest(manifest)
+    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
+    temporary=path.with_suffix(path.suffix+'.tmp')
+    temporary.write_bytes(encoded(manifest));temporary.replace(path)
--- before/src/design_sync47.py
+++ after/src/design_sync47.py
@@ -0,0 +1,278 @@
+"""Public Drive artwork packages. Network failures retain the last verified pack."""
+from pathlib import Path,PurePosixPath
+from datetime import date
+from functools import lru_cache
+from bisect import bisect_right
+import hashlib,io,json,re,sys,threading,time,urllib.request,urllib.parse,zipfile,os
+from PySide6.QtCore import QObject,Signal
+from PySide6.QtGui import QImage
+
+MAX_PACK=64*1024*1024
+_active=None
+
+def valid_month(month):
+    return isinstance(month,str) and bool(re.fullmatch(r'20[2-9][0-9]-(0[1-9]|1[0-2])',month)) and '2026-12'<=month<='2099-12'
+
+def drive_url(identity):
+    if not isinstance(identity,str) or not re.fullmatch(r'[A-Za-z0-9_-]{10,140}',identity):raise ValueError('배포 파일 ID 오류')
+    return 'https://drive.google.com/uc?export=download&id='+identity
+
+class _GoogleRedirect(urllib.request.HTTPRedirectHandler):
+    def redirect_request(self,req,fp,code,msg,headers,newurl):
+        p=urllib.parse.urlsplit(newurl)
+        if p.scheme!='https' or p.hostname not in ('drive.google.com','drive.usercontent.google.com','usercontent.google.com') or p.username or p.password:raise ValueError('허용되지 않은 디자인 다운로드 이동')
+        return super().redirect_request(req,fp,code,msg,headers,newurl)
+
+def fetch(identity,limit):
+    from app_version import VERSION
+    request=urllib.request.Request(drive_url(identity),headers={
+        'User-Agent':'CodexOrbit-DesignSync/'+VERSION,
+        'Cache-Control':'no-cache, no-store','Pragma':'no-cache'})
+    with urllib.request.build_opener(_GoogleRedirect()).open(request,timeout=15) as response:
+        chunks=[];size=0
+        while True:
+            block=response.read(min(65536,limit-size+1))
+            if not block:break
+            size+=len(block)
+            if size>limit:raise ValueError('디자인 다운로드 크기 초과')
+            chunks.append(block)
+    return b''.join(chunks)
+
+def verify_package(raw,month):
+    from PIL import Image
+    if not valid_month(month):raise ValueError('디자인 연월 오류')
+    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
+        names=archive.namelist()
+        if (len(names)>200 or len(set(names))!=len(names) or sum(x.file_size for x in archive.infolist())>128*1024*1024
+                or any(x.compress_type not in (zipfile.ZIP_STORED,zipfile.ZIP_DEFLATED) or x.flag_bits&1 for x in archive.infolist())):
+            raise ValueError('디자인 압축 크기·항목 오류')
+        for name in names:
+            p=PurePosixPath(name)
+            if p.is_absolute() or len(p.parts)!=1 or '\\' in name or '..' in p.parts or not (name=='calendar.json' or re.fullmatch(r'[A-Za-z0-9_-]+\.(gif|npz)',name)):raise ValueError('디자인 파일 경로 오류')
+        metadata=json.loads(archive.read('calendar.json'))
+        if metadata.get('schema_version')!=1 or metadata.get('month')!=month:raise ValueError('디자인 달력 형식 오류')
+        rows=list(metadata['dates'].values())+list(metadata.get('specials',{}).values())
+        files=set()
+        for key,row in [*metadata['dates'].items(),*metadata.get('specials',{}).items()]:
+            day=date.fromisoformat(key)
+            if day.isoformat()[:7]!=month:raise ValueError('다른 달의 디자인 포함')
+            for field in ('name','theme','render_key'):
+                value=row.get(field)
+                if not isinstance(value,str) or not 1<=len(value)<=200 or any(ord(c)<32 for c in value):raise ValueError('디자인 이름 형식 오류')
+            if 'name_localizations' in row:
+                from design_names48 import validate_localizations
+                validate_localizations(row['name_localizations'])
+            gif=row['gif']
+            if gif not in names or not gif.endswith('.gif'):raise ValueError('디자인 모션 누락')
+            files.add(gif)
+            if 'model' in row:
+                from remote_assets48 import validate_model_descriptor,validate_model_bytes
+                model=validate_model_descriptor(row['model'])
+                if model['file'] not in names:raise ValueError('디자인 원격 모형 누락')
+                entry=archive.getinfo(model['file'])
+                if entry.file_size!=model['bytes']:raise ValueError('디자인 원격 모형 크기 오류')
+                validate_model_bytes(archive.read(model['file']),model,row['render_key'])
+                files.add(model['file'])
+            with Image.open(io.BytesIO(archive.read(gif))) as image:
+                if image.n_frames!=24 or not 32<=image.width<=1024 or not 32<=image.height<=1024:raise ValueError('디자인 회전 프레임 오류')
+                for n in range(24):image.seek(n);image.load()
+        if set(names)!={'calendar.json',*files}:raise ValueError('사용하지 않는 배포 파일 포함')
+        return metadata
+
+def validate_manifest(value):
+    if value.get('schema_version')!=1 or type(value.get('revision')) is not int or value['revision']<1:raise ValueError('디자인 배포 목록 형식 오류')
+    packs=value.get('months')
+    if not isinstance(packs,dict) or len(packs)>877:raise ValueError('디자인 배포 월 수 오류')
+    for month,row in packs.items():
+        drive_url(row['file_id'])
+        if not valid_month(month) or not re.fullmatch('[a-f0-9]{64}',row['sha256']) or type(row['bytes']) is not int or not 1<=row['bytes']<=MAX_PACK:raise ValueError('디자인 배포 항목 오류')
+    for country,identity in value.get('countries',{}).items():
+        if not re.fullmatch('[A-Z]{2}',country):raise ValueError('국가별 배포 목록 오류')
+        drive_url(identity)
+    for city,identity in value.get('cities',{}).items():
+        if not re.fullmatch(r'(?:g[1-9][0-9]*|Q[1-9][0-9]*)',city):raise ValueError('도시별 배포 목록 오류')
+        drive_url(identity)
+    return value
+
+def region_city(city):
+    if not city:return None
+    from calendar_city import normalize_calendar_city
+    city=normalize_calendar_city(city)
+    return 'g'+str(city['geonames_id']) if city.get('geonames_id') else city.get('wikidata_qid')
+
+class DesignSync(QObject):
+    changed=Signal()
+    status=Signal(dict)
+    def __init__(self,directory,config,download=fetch,parent=None):
+        super().__init__(parent)
+        self.root=Path(directory)/'design-sync47';self.root.mkdir(parents=True,exist_ok=True)
+        self.config=config;self.download=download;self.stop_event=threading.Event();self.wake_event=threading.Event();self.lock=threading.RLock();self.packages={};self.thread=None
+        self.wanted_month=None;self.wanted_country='KR';self.wanted_city=None;self.last_app_check=0
+        for marker in self.root.glob('*.active.json'):
+            try:
+                record=json.loads(marker.read_bytes());self._load(record)

```
