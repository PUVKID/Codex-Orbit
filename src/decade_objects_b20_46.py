"""Thirty distinct watch-service tools; not thirty watch variants."""
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_objects_b02_46 import _Builder
from decade_objects_b08_46 import _linear,_pose
from decade_objects_b16_46 import pipe,rodpath,rotated
from decade_objects_b19_46 import dial

ROWS='''
watch_mainspring_winder|시계 태엽 감기 도구|A68B5E|78A7A0|작은 태엽통을 잡는 원통과 손으로 돌리는 꺾인 크랭크
watch_balance_poiser|시계 밸런스 평형 검사대|7AA295|C5AB6A|수평을 맞추는 세 발과 서로 평행한 두 날 위에 걸친 밸런스 축
watch_staking_set|시계 부품 타격 조정대|8597B6|C49A76|구멍이 있는 회전 받침판·수직 펀치 안내통·옆 펀치 보관판
watch_jeweling_press|시계 보석 베어링 압입기|A782A4|7EA79E|미세 깊이 조절 나사와 짧은 압입축을 가진 레버형 프레스
watch_hairspring_vibrator|시계 헤어스프링 진동 조정대|7F9DAA|C5AC78|위 집게에 매단 가는 나선 스프링·밸런스와 아래 기준 판
watch_roller_remover|밸런스 롤러 분리 도구|B28B73|8199B1|얇은 롤러를 아래에서 받치는 갈라진 날과 위 인출 나사
watch_cannon_pinion_puller|시계 캐넌 피니언 인출기|79A8A2|CAA16D|좁은 두 갈래 잡는 턱과 중앙 나사축·가로 조절 손잡이
watch_wheel_truing_caliper|시계 바퀴 흔들림 검사기|9987AE|BCA773|양쪽 센터 사이의 바퀴와 가장자리 흔들림을 읽는 가동 지침
watch_jacot_tool|시계 축 끝 연마 받침대|8195AD|C3A166|긴 수평 축·여러 크기 받침을 가진 회전 원판·손 회전 풀리
watch_hand_setting_press|시곗바늘 압입대|70A19B|C69D72|평평한 무브먼트 받침 위로 곧게 내려오는 작은 압입 팁
watch_hand_remover|시곗바늘 인출 도구|B18A79|8D9EBD|두 얇은 갈래 날과 다이얼을 받치는 발·위 스프링 손잡이
watch_crystal_lift|시계 유리 집어 올리기 도구|899E73|C39B79|원형 몸체 둘레의 여러 가동 발톱과 위 조절 손잡이
watch_bezel_remover|시계 베젤 인출기|9D87AE|BDA66D|세 방향으로 조절되는 턱과 가운데 인출 받침·상부 잠금 손잡이
watch_caseback_wrench|시계 뒷면 개방 렌치|7F9FAF|C3A56D|돌려 여는 시계 뒷면 홈에 맞추는 세 이동 핀과 긴 손잡이
watch_case_press|시계 유리와 뒷면 압착대|AB8A69|7CA8A2|긴 지렛대 아래 마주 보는 두 넓은 교체형 받침과 강한 곡선 프레임
watch_movement_holder|시계 무브먼트 고정대|80A3A1|C4AA72|작은 무브먼트의 테두리를 잡는 두 턱과 옆 조절 나사
watch_demagnetizer|시계 탈자기|888DB5|BEA06F|상부 통과 창이 열린 코일 하우징·전원 버튼·옆 케이블
watch_timegrapher|기계식 시계 오차 검사기|739AA8|C3A372|기울어진 기록 화면과 별도 회전식 접촉 마이크 고정대
watch_water_resistance_tester|시계 기밀 검사기|A68A78|80A4B3|열린 단면의 검사 원통·상부 압력계·시계를 매다는 지지봉
watch_escapement_test_frame|시계 탈진기 조정 모형|B4965E|80A5A0|바탕판 위 탈진 바퀴·두 갈래 앵커·밸런스 사이의 연결
watch_pallet_warmer|시계 팔렛 스톤 가열 받침|A384A8|BBA96E|작은 가열 판과 두 팔렛 스톤을 잡는 집게·측면 온도 조절부
watch_balance_staff_straightener|시계 밸런스 축 교정기|769D9C|C8A371|원형 선택판의 지지 구멍과 위 미세 조절 나사·접촉 지침
watch_pivot_burnisher|시계 축 끝 다듬기 도구|B38C70|829EB6|두툼한 목제 손잡이 끝의 매끄럽고 좁은 평면 연마 날
watch_oil_cup_stand|시계 윤활유 컵 받침|85A694|C4A272|먼지를 막는 뚜껑 아래 서로 구분되는 작은 오목 컵과 오일러 거치부
watch_endshake_gauge|시계 축 유격 검사대|9985AA|80A9A5|축 방향 움직임을 비교하는 위아래 접촉 팁·조절 받침·다이얼
watch_dial_foot_welder|시계 다이얼 발 용접기|AA8D71|819FB7|다이얼을 잡는 원형 받침과 옆에서 닿는 가는 전극 팔·조절 상자
watch_gasket_fitting_cone|시계 실링 고리 장착 원뿔|759EA3|C7A671|좁은 끝에서 넓은 아래로 이어지는 매끄러운 원뿔과 별도 실링 고리
watch_spring_bar_tool|시계 스트랩 스프링바 도구|A684A5|81A69A|가운데 미끄럼 방지 손잡이와 양끝의 작은 갈래 팁·가는 핀
watch_bracelet_pin_press|시계 브레이슬릿 핀 압출대|839AB7|C29D74|금속 줄을 받치는 홈과 옆에서 핀을 밀어내는 수평 나사축
watch_screw_polishing_jig|시계 나사 머리 연마 지그|899F7A|C1A073|세 접촉 발 위의 나사 고정 척과 평면 연마 높이 조절 나사
'''
DATA={r.split('|')[0]:r.split('|')[1:] for r in ROWS.strip().splitlines()}
SUBJECTS={k:ObjectSpec(k,v[0],'특집','decade_objects_b20_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()}
COLORS={k:s.color for k,s in SUBJECTS.items()};FEATURES={k:v[3] for k,v in DATA.items()}
SUBJECT_THEMES={k:'watch_service_tools' for k in DATA};EVENT_KINDS={}
REFERENCES=['https://horotec.ch/en/','https://horotec.ch/en/article/detail/47201-Case-opener-with-2-jaws-for-watches-with-screw-on-case-backs','https://online.flippingbook.com/view/682558495/596/','https://online.flippingbook.com/view/682558495/97/','https://online.flippingbook.com/view/682558495/116/','https://online.flippingbook.com/view/682558495/177/']
SOURCE_INFO={k:{'kind':'authored_watch_service_tools','topic_fit':v[3],'source':'47차 자체 제작 시계 수리 도구 메시','license':'프로젝트 라이선스','references':REFERENCES,'visual_convention':'부품 구별용 색과 기능을 읽는 개방·분리 모형입니다. 특정 제품·상표·치수·조정값이나 실제 수리 절차를 재현하지 않습니다.'} for k,v in DATA.items()}

def base(b,w=35,d=27,y=-25):b.B((0,y,0),(w,4,d),'s')
def knurl(b,p,r,h,c='m'):
    b.C(p,r,h,c)
    for a in np.linspace(0,math.tau,13)[:-1]:b.R((p[0]+r*math.cos(a),p[1]-h*.4,p[2]+r*math.sin(a)),(p[0]+r*math.cos(a),p[1]+h*.4,p[2]+r*math.sin(a)),.3,'d')
def gear(b,p,r=12,n=16,c='g'):
    x,y,z=p;b.O(p,r*.78,1,c,'xz');b.C(p,2,2,c)
    for a in np.linspace(0,math.tau,n+1)[:-1]:
        b.R((x,y,z),(x+r*.8*math.cos(a),y,z+r*.8*math.sin(a)),.7,c)
        rotated(b,lambda:b.B((0,0,0),(2,2,4),c),(0,-a,0),(x+r*math.sin(a),y,z+r*math.cos(a)))
def spiral(b,p,r=14,turns=3):
    x,y,z=p;points=[(x+(1+(r-1)*t)*math.cos(t*math.tau*turns),y,z+(1+(r-1)*t)*math.sin(t*math.tau*turns)) for t in np.linspace(0,1,121)];rodpath(b,points,.32,'m')

def balance(b,p,r=14,c='g'):
    x,y,z=p;b.O(p,r,1.3,c,'xz');b.C(p,2,2,'m')
    for a in (0,math.tau/3,2*math.tau/3):b.R(p,(x+r*math.cos(a),y,z+r*math.sin(a)),.8,c)
    for a in np.linspace(0,math.tau,9)[:-1]:b.E((x+r*math.cos(a),y,z+r*math.sin(a)),(.9,.9,.9),c)

def geometry(spec,color,base_parts=None):
    name,a,s,f=DATA[spec.key];b=_Builder(_linear(a));b.colors.update(a=_linear(a),s=_linear(s),m=_linear('BBC7CB'),d=_linear('33444C'),w=_linear('DDD9C9'),t=_linear('B18A60'),g=_linear('CCAE67'),r=_linear('B76D77'),v=_linear('96C4CC'))
    k=spec.key
    if k=='watch_mainspring_winder':
        knurl(b,(0,-7,0),7,33,'a');pipe(b,(0,17,0),12,12,2,'g');b.R((0,11,0),(0,30,0),1,'m');rodpath(b,[(0,30,0),(17,30,0),(17,21,0)],1.4,'m');b.C((17,18,0),3,7,'s');spiral(b,(0,23.5,0),9,2)
    elif k=='watch_balance_poiser':
        base(b,44,31,-20)
        for x in (-16,16):
            for z in (-11,11):b.R((x,-18,z),(x,-2,z),1.3,'m')
            b.B((x,1,0),(2,5,30),'m')
        b.R((-20,5,0),(20,5,0),.7,'m');rotated(b,lambda:balance(b,(0,0,0),13),(0,0,math.pi/2),(0,5,0));b.E((0,-16,10),(4,2,4),'v')
    elif k=='watch_staking_set':
        base(b,48,38);b.C((0,-18,0),17,7,'a');b.R((-13,-18,-8),(-13,25,-8),3,'m');b.B((-3,25,-7),(25,7,13),'a');pipe(b,(6,17,0),4,14,1,'s');b.R((6,-12,0),(6,32,0),1,'m')
        for j in range(8):a=j*math.tau/8;b.C((11*math.cos(a),-13,11*math.sin(a)),1,1,'d')
        b.B((27,-17,0),(14,9,31),'s')
        for z in (-10,-3,4,11):b.R((27,-12,z),(27,1+z*.3,z),1,'m')
    elif k=='watch_jeweling_press':
        base(b,35,28);b.B((-11,-2,-8),(7,46,9),'a');b.B((-1,22,-7),(28,7,15),'a');b.C((9,7,0),4,23,'m');b.C((9,-20,0),5,6,'g');b.R((9,25,0),(9,34,0),1.5,'m');knurl(b,(9,34,0),6,6,'s');b.R((0,23,-4),(23,34,-4),1.8,'m');b.E((24,35,-4),(4,4,4),'t')
    elif k=='watch_hairspring_vibrator':
        base(b,46,39);b.B((-17,3,-12),(5,53,6),'a');b.R((-17,28,-12),(0,28,0),1.6,'m');b.B((0,24,0),(5,8,5),'s');b.R((0,20,0),(0,-5,0),.5,'m');spiral(b,(0,7,0),15,4);balance(b,(0,-5,0),17);b.C((0,-21,0),20,2,'w')
    elif k=='watch_roller_remover':
        base(b,34,26,-17);b.B((-12,0,0),(5,29,19),'a');b.B((12,0,0),(5,29,19),'a');b.B((0,15,0),(29,5,19),'s');b.R((0,4,0),(0,28,0),1.3,'m');knurl(b,(0,28,0),6,5,'s')
        for x in (-6,6):b.B((x,-8,0),(9,2,18),'m')
        b.C((0,-5,0),6,2,'g')
    elif k=='watch_cannon_pinion_puller':
        knurl(b,(0,17,0),6,9,'a');b.R((0,-10,0),(0,24,0),1,'m');b.R((-12,26,0),(12,26,0),1.6,'s')
        for sign in (-1,1):rodpath(b,[(sign*4,13,0),(sign*9,-7,0),(sign*3,-16,0)],1.7,'m')
        pipe(b,(0,-12,0),3,8,1,'g')
    elif k=='watch_wheel_truing_caliper':
        b.B((0,-19,0),(51,5,15),'s')
        for x in (-22,22):b.R((x,-17,0),(x,10,0),2,'a');b.R((x,10,0),(x*.5,10,0),1,'m')
        b.R((-14,10,0),(14,10,0),.6,'m');rotated(b,lambda:gear(b,(0,0,0),17,20),(0,0,math.pi/2),(0,10,0));rodpath(b,[(20,-16,8),(20,7,8),(3,7,8)],.6,'r')
    elif k=='watch_jacot_tool':
        b.B((0,-20,0),(63,6,13),'a')
        for x in (-25,22):b.B((x,-4,0),(7,29,10),'s')
        b.R((-33,10,0),(32,10,0),1.4,'m');rotated(b,lambda:b.C((0,0,0),11,5,'g'),(0,0,math.pi/2),(-15,10,0));rotated(b,lambda:gear(b,(0,0,0),12,8,'m'),(0,0,math.pi/2),(24,10,0));b.R((26,10,0),(34,10,0),.5,'m')
    elif k=='watch_hand_setting_press':
        base(b,39,33);b.B((-11,1,-10),(6,48,7),'a');b.B((0,23,-8),(27,6,13),'s');pipe(b,(8,10,0),4,20,1,'a');b.R((8,-2,0),(8,32,0),1.3,'m');b.E((8,34,0),(7,3,7),'s');b.C((8,-20,0),11,6,'d');b.C((8,-15,0),8,4,'g')
    elif k=='watch_hand_remover':
        for sign in (-1,1):
            rodpath(b,[(sign*3,-19,0),(sign*11,-8,0),(sign*11,18,0),(sign*3,26,0)],1.8,'a');b.B((sign*5,-20,0),(8,1.5,7),'m');b.B((sign*11,-16,7),(5,9,5),'w')
        b.R((-3,26,0),(3,26,0),1.6,'m')
    elif k=='watch_crystal_lift':
        pipe(b,(0,0,0),15,13,2,'a');knurl(b,(0,17,0),9,10,'s');b.R((0,7,0),(0,12,0),2,'m')
        for a in np.linspace(0,math.tau,13)[:-1]:rodpath(b,[(14*math.cos(a),3,14*math.sin(a)),(17*math.cos(a),-13,17*math.sin(a)),(13*math.cos(a),-17,13*math.sin(a))],.8,'m')
    elif k=='watch_bezel_remover':
        b.C((0,0,0),19,9,'a');knurl(b,(0,17,0),10,12,'s');b.R((0,4,0),(0,12,0),2,'m');b.C((0,-12,0),9,5,'w')
        for a in (0,math.tau/3,2*math.tau/3):rodpath(b,[(15*math.cos(a),0,15*math.sin(a)),(23*math.cos(a),-5,23*math.sin(a)),(18*math.cos(a),-16,18*math.sin(a))],2,'m');b.E((18*math.cos(a),-16,18*math.sin(a)),(3,1,3),'d')
    elif k=='watch_caseback_wrench':
        b.B((0,0,0),(36,8,27),'a');b.R((0,0,-13),(0,0,-43),3,'s')
        for x,z in [(-12,8),(12,8),(0,-8)]:b.C((x,6,z),3,5,'m');b.R((x,8,z),(x,16,z),1.2,'d')
        b.B((0,5,3),(25,1,3),'m');b.O((0,0,-33),4,.7,'d','xz')
    elif k=='watch_case_press':
        base(b,44,35);rodpath(b,[(-15,-23,-8),(-15,26,-8),(8,26,-8)],4,'a');b.C((7,-17,0),14,10,'d');b.C((7,7,0),12,7,'w');b.R((7,11,0),(7,26,0),2,'m');b.R((0,27,-7),(28,39,-7),2.3,'s');b.E((30,40,-7),(4,4,4),'t')
    elif k=='watch_movement_holder':
        for sign in (-1,1):
            b.B((sign*13,0,0),(10,18,30),'a')
            for z in (-12,12):b.B((sign*8,5,z),(4,5,4),'m')
        b.R((-23,-4,0),(25,-4,0),1.5,'m');rotated(b,lambda:knurl(b,(0,0,0),5,8,'s'),(0,0,math.pi/2),(26,-4,0));b.R((-13,-7,-9),(13,-7,-9),1,'m');b.R((-13,-7,9),(13,-7,9),1,'m')
    elif k=='watch_demagnetizer':
        for x in (-19,19):b.B((x,0,0),(10,25,34),'a')
        for y in (-13,13):b.B((0,y,0),(39,5,34),'a')
        rotated(b,lambda:pipe(b,(0,0,0),10,19,2,'m'),(math.pi/2,0,0));b.B((0,-19,0),(47,7,37),'s');b.C((15,-13,12),2,4,'r');rodpath(b,[(-23,-18,-8),(-32,-18,-8),(-35,-18,-20)],1,'d')
    elif k=='watch_timegrapher':
        base(b,46,30,-21);rotated(b,lambda:b.B((0,0,0),(42,27,8),'a'),(-.3,0,0),(0,1,-4));rotated(b,lambda:b.B((0,0,0),(34,18,1),'d'),(-.3,0,0),(0,1,1))
        for j in range(9):b.B((-14+j*3.5,2+math.sin(j*.3),3),(2,.7,.7),'g')
        b.C((30,-15,2),9,8,'s');b.R((30,-11,2),(30,0,2),2,'m');b.B((30,2,2),(16,5,13),'a');b.B((30,8,2),(13,3,7),'m');rodpath(b,[(21,-17,-2),(31,-24,-8),(39,-15,-7)],.7,'d')
    elif k=='watch_water_resistance_tester':
        base(b,42,32,-29);b.C((0,-24,0),16,6,'a');b.O((0,18,0),16,2,'m','xz');b.C((0,21,0),17,4,'s')
        for a in np.linspace(.1,math.pi*1.6,13):b.R((16*math.cos(a),-21,16*math.sin(a)),(16*math.cos(a),17,16*math.sin(a)),.6,'v')
        b.R((0,20,0),(0,-8,0),.8,'m');b.O((0,-9,0),5,.8,'g','xy');dial(b,(0,34,0),9);b.R((0,24,0),(0,25,0),1,'m');rodpath(b,[(15,20,0),(24,20,0),(24,-20,0)],1,'m')
    elif k=='watch_escapement_test_frame':
        b.B((0,-5,0),(59,5,39),'a');gear(b,(-14,0,0),15,15,'g');balance(b,(18,0,0),13,'m');b.R((-1,2,0),(8,2,7),1.2,'s');b.R((8,2,7),(8,2,-8),1.2,'s')
        for p in [(-3,2,3),(2,2,-8)]:b.B(p,(3,2,3),'r')
        spiral(b,(18,3,0),10,3);b.C((8,0,0),2,7,'m')
    elif k=='watch_pallet_warmer':
        base(b,35,29,-16);b.B((0,-4,0),(29,19,23),'a');b.B((0,7,0),(31,3,24),'m');b.C((10,0,13),3,3,'s');b.R((-8,9,-4),(11,9,6),.8,'m');b.R((-8,9,6),(11,9,-4),.8,'m')
        for x in (-7,6):b.B((x,10,0),(3,2,3),'r')
    elif k=='watch_balance_staff_straightener':
        b.C((0,-7,0),22,12,'a');b.O((0,0,0),17,1,'g','xz');b.C((0,1,0),5,4,'s')
        for j in range(12):a=j*math.tau/12;b.C((14*math.cos(a),0,14*math.sin(a)),.8,1,'d')
        b.R((-17,0,-6),(-17,19,-6),2,'m');b.R((-17,19,-6),(7,19,-6),2,'m');b.R((7,19,-6),(7,4,-6),.8,'m');knurl(b,(7,24,-6),5,6,'s');b.B((0,5,9),(23,2,2),'m')
    elif k=='watch_pivot_burnisher':
        rotated(b,lambda:b.L((0,0,0),[(0,-16),(4,-15),(5,5),(3,15),(0,16)],'t'),(0,0,math.pi/2),(-17,0,0));b.B((16,0,0),(35,2,4),'m');b.B((-1,0,0),(4,6,6),'s')
    elif k=='watch_oil_cup_stand':
        b.B((0,-6,0),(47,5,34),'a')
        for x in (-14,0,14):pipe(b,(x,-1,0),5,7,1,'w');b.C((x,-3,0),4,1,'g')
        rotated(b,lambda:b.B((0,0,0),(46,3,33),'s'),(.8,0,0),(0,10,-17));b.R((-23,-2,-17),(23,-2,-17),1,'m');b.R((-22,-1,13),(22,-1,13),.5,'m')
    elif k=='watch_endshake_gauge':
        base(b,39,29,-24);b.R((-13,-21,-8),(-13,28,-8),2,'m');b.R((-13,21,-8),(6,21,-8),2,'m');dial(b,(8,21,-5),11);b.R((8,10,-5),(8,-1,-5),.8,'m');b.C((8,-18,-5),7,8,'a');knurl(b,(8,-10,-5),5,6,'s');b.R((8,-7,-5),(8,-2,-5),.8,'m')
    elif k=='watch_dial_foot_welder':
        base(b,51,37);b.C((-7,-16,0),14,13,'a');b.C((-7,-8,0),15,2,'g');b.R((20,-22,-7),(20,12,-7),2,'m');rodpath(b,[(20,12,-7),(0,12,-7),(-7,-5,0)],1,'m');b.B((25,-12,14),(13,20,12),'s');b.B((25,-7,21),(8,5,1),'d');rodpath(b,[(20,-10,14),(31,-24,10),(20,8,-7)],.7,'d')
    elif k=='watch_gasket_fitting_cone':
        b.L((0,0,0),[(0,-27),(18,-27),(2,29),(0,31)],'a');b.C((0,-30,0),22,5,'s');b.O((0,-10,0),13,1,'d','xz');b.O((28,-28,0),10,1,'m','xz')
    elif k=='watch_spring_bar_tool':
        rotated(b,lambda:knurl(b,(0,0,0),3,35,'a'),(0,0,math.pi/2),(0,0,0));b.R((-17,0,0),(-31,0,0),.8,'m');b.R((17,0,0),(29,0,0),1,'m')
        for z in (-1.5,1.5):b.R((28,0,0),(33,0,z),.65,'s')
    elif k=='watch_bracelet_pin_press':
        b.B((0,-12,0),(53,5,27),'s');b.B((-20,1,0),(6,23,26),'a');b.B((19,1,0),(7,23,26),'a');b.R((-29,2,0),(-2,2,0),1,'m');rotated(b,lambda:knurl(b,(0,0,0),5,9,'s'),(0,0,math.pi/2),(-31,2,0))
        for z in (-6,6):b.B((6,-4,z),(22,11,4),'a')
        b.R((-2,2,0),(8,2,0),.4,'m')
    elif k=='watch_screw_polishing_jig':
        b.C((0,4,0),14,5,'a');pipe(b,(0,13,0),5,16,1,'s');knurl(b,(0,24,0),6,6,'g');b.R((0,4,0),(0,-11,0),1,'m')
        for j in range(3):a=j*math.tau/3;b.R((10*math.cos(a),4,10*math.sin(a)),(17*math.cos(a),-14,17*math.sin(a)),1.3,'m');b.E((17*math.cos(a),-14,17*math.sin(a)),(3,2,3),'d')
    else:raise KeyError(k)
    _pose(b,0,.06,.42,-.25);xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2;scale=69/max(xyz.max(0)-xyz.min(0));out=[]
    for (v,ix),c,m,r in b.parts:v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
    return out
