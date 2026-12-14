"""Explicit sand-foundry tooling and preparation equipment; no prior furnaces."""
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_objects_b02_46 import _Builder
from decade_objects_b08_46 import _linear,_pose
from decade_objects_b16_46 import pipe,rodpath,rotated

ROWS='''
foundry_flask|모래 주형틀|548F91|CD9F63|위아래로 분리된 빈 사각 틀·위치 맞춤 핀·옆 손잡이
foundry_matchplate|주조용 매치플레이트 모형|A77C65|78A6A2|양면 모형을 받치는 판·부품 윤곽·금속이 흐를 길의 돌출 모형
foundry_core_box|중자 제작 상자|7E8EBD|C49A65|내부 성형 공간이 열린 두 조각 상자와 맞춤 핀
foundry_sand_core|주조용 모래 중자|C4AE7D|8B735D|주물 안의 빈 공간을 만드는 굽은 모래 몸체와 양끝 지지부
foundry_gating_tree|주형 속 금속 유로|BC865B|DFB77E|위의 주입 컵·수직 탕구·수평 러너·옆의 얇은 입구
foundry_feeder_sleeve|주조용 압탕 슬리브|C6BC9A|8DAB9E|주물이 굳을 때 금속을 보충하는 두꺼운 내화 원통의 열린 속
foundry_foam_filter|주조용 다공질 필터|7E8B98|C3B9A1|주입 금속을 거르는 세라믹 블록의 열린 그물 같은 구멍
foundry_sprue_pin|탕구 구멍 성형봉|AC7D67|799BAE|아래로 가늘어지는 긴 원뿔 봉과 위의 손잡이
foundry_chaplet|주조용 중자 받침쇠|729C9A|CFA85D|두 지지 판 사이를 연결하는 짧은 금속 기둥
foundry_chill|주조용 냉금|778BA8|B4C2C8|금속이 국부적으로 빨리 굳게 하는 굽은 금속 삽입물과 뒤쪽 냉각 리브
foundry_strickle|주형 모양 긁개|B59361|83A89C|기둥을 중심으로 모래 표면을 깎는 회전 자루와 곡선 단면 판
foundry_draw_spike|주조 모형 인출봉|A17C9F|B9AC74|목제 모형에 박아 당기는 뾰족한 나사 끝과 가로 손잡이
foundry_vent_wire|주형 가스 구멍 바늘|70A6A5|C5A56D|가늘고 긴 관통 바늘과 위쪽 고리 손잡이
foundry_slick|주형 표면 다듬개|B58B74|829AB6|좁은 목의 양끝에 달린 평평한 잎날과 둥근 숟가락 날
foundry_pneumatic_rammer|모래 다짐 공기 해머|789CB9|D2A359|공기 밸브·원통 해머·아래 넓은 다짐 발과 옆 호스
foundry_sand_slinger|모래 투사 충전기|BF9455|729CA7|높은 회전 지지대의 꺾인 투사 암·원심 헤드·위쪽 모래 투입부
foundry_sand_muller|주형 모래 혼련기|789D89|C2A16E|열린 원형 통 안의 두 무거운 바퀴와 모래를 긁는 날
foundry_core_shooter|중자 모래 사출기|8C82B5|C9A66A|위 압력 저장통·모래 주입 헤드·아래 분리되는 중자 상자
foundry_jolt_squeeze|주형 모래 압축 성형기|658FA7|C39676|수직 가이드 안의 압축판·아래 진동 테이블·옆 공기 실린더
foundry_flask_turnover|주형틀 반전 장치|9A7C9F|BFA76D|양쪽 받침 기둥 사이에서 사각 주형틀을 돌리는 수평 축
foundry_mold_closer|모래 주형 맞춤 장치|6D9C99|C3A26B|위 주형을 내리는 네 안내 기둥과 위아래 틀의 정렬 공간
foundry_bottom_pour_ladle|바닥 주입식 주물 래들|B47B68|839EAC|내화재를 댄 큰 열린 용기·바닥 출구·위아래로 움직이는 마개 봉
foundry_shakeout_grid|주형 모래 털기 격자|8399B7|C8A16B|스프링으로 받친 두꺼운 격자 테이블과 아래 모래 수거 깔때기
foundry_sand_lump_breaker|주형 모래 덩어리 분쇄기|A78D69|75A2A4|위 투입함 아래 서로 마주 도는 이 달린 두 회전체와 배출구
foundry_fluidized_cooler|주형 모래 유동층 냉각기|6998AD|CDA263|긴 냉각 통 아래 공기 분배층과 위 배기 후드·옆 송풍관
foundry_sand_transporter|주형 모래 공기 이송통|8E9E70|C69775|압력 용기의 아래 원뿔 출구·상부 밸브·옆 공기 배관
foundry_permeability_tester|주형 모래 통기도 검사기|7E99BA|CCAE71|공기 저장 종·시편 원통·압력 눈금 관을 연결한 검사대
foundry_compression_tester|주형 모래 압축강도 검사기|A88B9F|7DAAA2|수평 압축 축 사이의 모래 시편과 옆 힘 표시부
foundry_hardness_gauge|주형 표면 경도계|7FA79F|C99F70|둥근 눈금 몸체 아래 모래 표면을 누르는 세 접촉 발과 가운데 탐침
foundry_wet_tensile_tester|주형 모래 습윤 인장 검사기|AA876C|7F9CAE|수직 시편 관 위 가열판과 아래 분리되는 인장 고리·힘 표시부
foundry_compactability_tester|주형 모래 다짐도 검사기|8D88B2|B7AE77|시편 원통을 누르는 추·안내 축·높이 변화를 읽는 긴 눈금 자
'''
DATA={r.split('|')[0]:r.split('|')[1:] for r in ROWS.strip().splitlines()}
SUBJECTS={k:ObjectSpec(k,v[0],'특집','decade_objects_b19_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()}
COLORS={k:s.color for k,s in SUBJECTS.items()};FEATURES={k:v[3] for k,v in DATA.items()}
SUBJECT_THEMES={k:'sand_foundry_process' for k in DATA};EVENT_KINDS={}
REFERENCES=['https://www.afsinc.org/metalcasting-terms','https://www.simpsongroup.com/laboratory-testing/','https://www.simpsongroup.com/sand-solutions/','https://www.kuenkel-wagner.com/products_en/sand-preparation_en/finished-sand-preparation_en/?lang=en','https://www.foseco.com/en/products/feeding-systems','https://www.foseco.com/en/products/filters-and-gating-systems/filters-for-non-ferrous-castings']
SOURCE_INFO={k:{'kind':'authored_sand_foundry_equipment','topic_fit':v[3],'source':'47차 자체 제작 모래 주조 공정 모형','license':'프로젝트 라이선스','references':REFERENCES,'visual_convention':'기능을 읽기 위한 개방·분리·절개 모형과 부품 구분용 색입니다. 실제 제품의 치수, 작업 순서, 온도나 안전 설정을 재현하지 않습니다.'} for k,v in DATA.items()}

def frame(b,p,w,d,h=5,c='a'):
    x,y,z=p
    for side in (-1,1):b.B((x+side*w/2,y,z),(3,h,d+3),c);b.B((x,y,z+side*d/2),(w,h,3),c)

def feet(b,width=36,depth=28,y=-28,top=-10):
    for x in (-width/2,width/2):
        for z in (-depth/2,depth/2):b.R((x,y,z),(x,top,z),1.7,'m')

def hopper(b,p,w=30,d=25,h=15,c='a'):
    x,y,z=p
    for t in np.linspace(0,1,7):frame(b,(x,y-t*h,z),w*(1-t*.75),d*(1-t*.75),h/6+1,c)

def dial(b,p,r=9):
    x,y,z=p;b.E(p,(r,r,1.5),'w');b.O((x,y,z+1.5),r,.7,'d','xy');b.R((x,y,z+2),(x+r*.5,y+r*.55,z+2),.5,'d')
    for t in np.linspace(-.7,math.pi+1,10):b.R((x+r*.75*math.cos(t),y+r*.75*math.sin(t),z+2),(x+r*.9*math.cos(t),y+r*.9*math.sin(t),z+2),.25,'d')

def moldbox(b,p=(0,0,0),w=40,d=30,h=14):
    frame(b,p,w,d,h);x,y,z=p;b.B((x,y-h/2,z),(w-3,2,d-3),'t')
    for sign in (-1,1):b.R((x+sign*(w/2+2),y,z-5),(x+sign*(w/2+7),y,z-5),1,'m');b.R((x+sign*(w/2+7),y,z-5),(x+sign*(w/2+7),y,z+5),1,'m');b.R((x+sign*(w/2+7),y,z+5),(x+sign*(w/2+2),y,z+5),1,'m')

def geometry(spec,color,base_parts=None):
    name,a,s,feature=DATA[spec.key];b=_Builder(_linear(a));b.colors.update(a=_linear(a),s=_linear(s),m=_linear('B5C3C9'),d=_linear('34434B'),w=_linear('E0D8C2'),t=_linear('BAA77F'),r=_linear('AA5F51'),g=_linear('C6AA65'))
    k=spec.key
    if k=='foundry_flask':
        moldbox(b,(0,-12,0),42,31,11);rotated(b,lambda:moldbox(b,(0,0,0),42,31,11),(.25,0,0),(0,13,-5))
        for x in (-19,19):b.R((x,-6,13),(x,5,13),1,'m')
    elif k=='foundry_matchplate':
        b.B((0,-4,0),(57,4,43),'m');b.C((-8,2,0),12,9,'a');b.B((10,1,0),(22,8,10),'a');b.C((20,1,0),7,8,'a')
        rodpath(b,[(-23,0,-14),(-23,0,13),(10,0,13),(10,0,4)],1.5,'s')
        for x in (-25,25):b.C((x,0,16),2,7,'d')
    elif k=='foundry_core_box':
        for sign in (-1,1):
            x=sign*17;b.B((x,-5,0),(24,7,46),'a')
            for z in (-24,24):b.B((x,3,z),(25,12,4),'s')
            b.B((x+sign*12,3,0),(3,12,45),'s');b.B((x+sign*5,3,0),(7,12,17),'a')
        b.R((-28,10,-15),(-28,17,-15),1.2,'m');b.R((28,10,15),(28,17,15),1.2,'m')
    elif k=='foundry_sand_core':
        rodpath(b,[(-27,-10,0),(-15,-10,0),(-12,10,0),(6,19,0),(22,10,0),(26,-5,0)],5,'t')
        b.B((-28,-10,0),(10,15,14),'s');b.B((27,-7,0),(12,17,14),'s')
        for x,y in [(-15,-7),(-10,10),(8,18),(22,8)]:b.E((x,y,4),(2,1,1),'w')
    elif k=='foundry_gating_tree':
        b.L((-19,21,0),[(3,-9),(3,0),(11,8),(10,10),(2,1),(2,-9)],'a');b.R((-19,12,0),(-19,-18,0),2.6,'s');b.R((-19,-18,0),(25,-18,0),3,'a')
        for x in (-10,5,20):b.B((x,-13,0),(5,11,3),'s');b.B((x,0,0),(10,16,8),'a');b.C((x,13,0),4,10,'g')
    elif k=='foundry_feeder_sleeve':
        pipe(b,(0,0,0),18,43,5,'t');b.O((0,-22,0),18,2,'w','xz');b.O((0,22,0),18,2,'s','xz')
        for j in range(12):a=j*math.tau/12;b.R((18.2*math.cos(a),-17,18.2*math.sin(a)),(18.2*math.cos(a),17,18.2*math.sin(a)),.45,'w')
    elif k=='foundry_foam_filter':
        for layer in range(4):
            for row in range(8):
                points=[(-26+j*6.5,-10+layer*6+math.sin(j+row)*1.5,-24+row*6.5) for j in range(9)];rodpath(b,points,.85,'t')
            for col in range(9):rodpath(b,[(-26+col*6.5,-10+layer*6+math.sin(col+j)*1.5,-24+j*6.5) for j in range(8)],.85,'s' if layer==3 else 't')
    elif k=='foundry_sprue_pin':
        b.L((0,-2,0),[(0,-31),(2,-31),(5,27),(0,27)],'a');b.R((-14,27,0),(14,27,0),2,'s');b.C((0,24,0),7,3,'m')
    elif k=='foundry_chaplet':
        for y in (-11,11):b.B((0,y,0),(29,2,25),'a')
        b.R((0,-10,0),(0,10,0),3,'m')
        for x in (-11,11):b.B((x,12,0),(1,1,23),'s')
    elif k=='foundry_chill':
        for j in range(11):
            a=-.8+j*.16;rotated(b,lambda:b.B((0,0,0),(5,24,9),'a'),(0,a,0),(22*math.sin(a),0,22*math.cos(a)))
        for j in range(6):b.B((-15+j*6,0,29),(2,27,11),'m')
    elif k=='foundry_strickle':
        b.C((-19,-29,0),8,4,'s');b.R((-19,-27,0),(-19,31,0),1.8,'m');b.R((-19,24,0),(25,24,0),1.7,'m')
        for j in range(10):x=-12+j*4;b.B((x,7+6*math.sin(j*.3),0),(4.2,25-12*math.sin(j*.3),3),'a')
    elif k=='foundry_draw_spike':
        b.R((0,-30,0),(0,23,0),1.5,'m');b.R((-16,23,0),(16,23,0),2.3,'a')
        for j in range(14):b.O((0,-29+j*.8,0),1.9,.3,'s','xz')
    elif k=='foundry_vent_wire':
        b.R((0,-34,0),(0,19,0),.7,'m');b.O((0,26,0),7,1.5,'a','xy');b.R((0,18,0),(0,20,0),1,'m')
    elif k=='foundry_slick':
        b.R((-29,0,0),(25,0,0),1.3,'m');b.E((-31,0,0),(9,1.5,5),'a');b.B((29,0,0),(12,1.6,5),'s');b.R((-10,0,0),(10,0,0),2.5,'t')
    elif k=='foundry_pneumatic_rammer':
        b.C((0,8,0),7,29,'a');b.C((0,-16,0),2.8,20,'m');b.C((0,-29,0),10,5,'s');b.R((-12,23,0),(12,23,0),1.7,'m');b.C((0,24,0),4,4,'s')
        rodpath(b,[(6,18,0),(20,18,0),(24,5,0),(20,-8,0)],1,'d')
    elif k=='foundry_sand_slinger':
        b.B((-17,-29,0),(26,5,27),'s');b.C((-17,-11,0),5,32,'a');b.R((-17,6,0),(4,22,0),3,'m');b.R((4,22,0),(28,10,0),3,'a');b.E((28,6,0),(9,8,7),'s');b.B((31,-2,0),(7,9,8),'m');hopper(b,(-16,24,-4),16,18,13,'a')
    elif k=='foundry_sand_muller':
        pipe(b,(0,-8,0),28,23,2,'a');b.C((0,-21,0),28,3,'s');b.R((0,-18,0),(0,20,0),2,'m');b.R((-17,4,0),(17,4,0),1.7,'m')
        for x in (-15,15):rotated(b,lambda:b.C((0,0,0),10,7,'d'),(0,0,math.pi/2),(x,-7,0))
        b.R((0,1,0),(20,-14,12),1.2,'m');b.B((21,-14,12),(5,4,10),'m');feet(b,34,28,-35,-22)
    elif k=='foundry_core_shooter':
        b.B((0,-30,0),(47,4,35),'s')
        for x in (-18,18):b.R((x,-28,-10),(x,26,-10),2,'m')
        b.C((0,28,0),13,21,'a');b.B((0,11,0),(28,8,25),'s');b.C((0,4,0),3,8,'m');b.B((-9,-8,0),(17,17,25),'a');b.B((12,-8,0),(17,17,25),'a');b.B((0,-20,0),(37,5,31),'m')
    elif k=='foundry_jolt_squeeze':
        b.B((0,-29,0),(46,7,35),'a');b.C((0,-18,0),8,15,'m');b.B((0,-8,0),(40,5,32),'s');moldbox(b,(0,0,0),28,24,10)
        for x in (-19,19):b.R((x,-26,-10),(x,31,-10),2,'m')
        b.B((0,31,-8),(45,7,25),'a');b.C((0,21,0),7,15,'s');b.B((0,11,0),(32,4,27),'m')
    elif k=='foundry_flask_turnover':
        b.B((0,-28,0),(63,4,31),'s')
        for x in (-28,28):b.B((x,-6,0),(5,43,18),'a');b.R((x,13,0),(x*.65,13,0),2.3,'m')
        rotated(b,lambda:moldbox(b,(0,0,0),35,28,13),(.65,0,0),(0,13,0));rotated(b,lambda:b.C((0,0,0),8,8,'s'),(0,0,math.pi/2),(31,13,0))
    elif k=='foundry_mold_closer':
        b.B((0,-26,0),(48,5,39),'s');moldbox(b,(0,-16,0),32,26,10);moldbox(b,(0,9,0),32,26,10)
        for x in (-20,20):
            for z in (-16,16):b.R((x,-24,z),(x,29,z),1.6,'m')
        b.B((0,29,0),(47,4,38),'a');b.C((0,21,0),5,12,'m')
    elif k=='foundry_bottom_pour_ladle':
        b.L((0,0,0),[(4,-21),(15,-20),(21,23),(17,23),(11,-16),(4,-16),(4,-21)],'a');b.L((0,0,0),[(11,-15),(17,23),(15,23),(9,-13),(4,-13)],'t');b.R((0,-22,0),(0,36,0),1.5,'m');b.C((0,-23,0),3,6,'s')
        rodpath(b,[(-20,14,0),(-25,14,0),(-25,31,0),(25,31,0),(25,14,0),(20,14,0)],2,'m');b.R((0,36,0),(18,36,0),1,'s')
    elif k=='foundry_shakeout_grid':
        for x in (-22,22):
            for z in (-15,15):b.R((x,-28,z),(x,-12,z),2,'m');b.C((x,-13,z),3,6,'d')
        frame(b,(0,-7,0),52,36,6,'a')
        for x in np.linspace(-22,22,10):b.B((x,-5,0),(2,5,33),'m')
        hopper(b,(0,-12,0),43,29,16,'s')
    elif k=='foundry_sand_lump_breaker':
        hopper(b,(0,26,0),48,33,18,'a');b.B((0,-3,-13),(42,23,3),'s');b.B((0,-3,13),(42,23,3),'s');feet(b,36,23,-31,-13)
        for x in (-10,10):
            rotated(b,lambda:b.C((0,0,0),8,29,'m'),(math.pi/2,0,0),(x,-1,0))
            for z in (-9,0,9):
                for a in np.linspace(0,math.tau,7)[:-1]:b.B((x+8*math.cos(a),-1+8*math.sin(a),z),(3,3,4),'d')
        hopper(b,(0,-15,0),36,23,13,'s')
    elif k=='foundry_fluidized_cooler':
        b.B((0,-7,0),(63,19,27),'a');b.B((0,4,0),(62,3,26),'m');b.B((0,18,0),(65,12,31),'s');b.R((0,24,0),(0,35,0),4,'m');feet(b,48,21,-30,-17)
        for x in (-22,-10,2,14,26):rodpath(b,[(x,-17,0),(x,-23,0),(x,-23,19)],1.3,'m')
    elif k=='foundry_sand_transporter':
        b.C((0,3,0),17,35,'a');b.E((0,21,0),(17,8,17),'s');b.L((0,-15,0),[(17,0),(5,-17),(3,-17),(15,0)],'a');b.R((0,-31,0),(0,-37,0),3,'m');b.C((0,33,0),5,10,'m');b.O((0,39,0),8,.8,'s','xz')
        rodpath(b,[(16,10,0),(24,10,0),(24,-24,0),(6,-24,0)],1.5,'m');feet(b,28,23,-37,-13)
    elif k=='foundry_permeability_tester':
        b.B((0,-25,0),(55,5,32),'s');pipe(b,(-13,-5,-3),11,30,1.5,'a');b.C((-13,13,-3),11,3,'m');pipe(b,(15,-10,5),6,23,1,'t');rodpath(b,[(-13,-19,7),(-13,-21,15),(15,-21,15),(15,-18,5)],.8,'m')
        rodpath(b,[(27,-20,-3),(27,23,-3),(21,23,-3),(21,-12,-3)],.8,'m');dial(b,(-13,1,9),7)
    elif k=='foundry_compression_tester':
        b.B((0,-18,0),(59,5,28),'a');b.B((-24,-2,0),(7,29,24),'s');b.B((23,-2,0),(7,29,24),'s');b.R((-20,-2,0),(-8,-2,0),2,'m');b.R((8,-2,0),(18,-2,0),2,'m');rotated(b,lambda:b.C((0,0,0),6,11,'t'),(0,0,math.pi/2),(0,-2,0))
        for x in (-8,8):b.B((x,-2,0),(3,16,18),'m')
        b.O((29,-2,0),11,1.5,'d','yz');dial(b,(-23,21,5),10);b.R((-23,12,3),(-23,5,3),1,'m')
    elif k=='foundry_hardness_gauge':
        b.C((0,-2,0),10,10,'a');rotated(b,lambda:b.C((0,0,0),16,7,'s'),(math.pi/2,0,0),(0,18,0));dial(b,(0,18,5),14);b.R((0,-7,0),(0,-24,0),1.2,'m')
        for j in range(3):a=j*math.tau/3;b.R((7*math.cos(a),-6,7*math.sin(a)),(7*math.cos(a),-19,7*math.sin(a)),1,'s')
    elif k=='foundry_wet_tensile_tester':
        b.B((0,-27,0),(48,6,33),'a');b.B((-17,0,-9),(6,53,8),'s');pipe(b,(0,-1,0),8,23,1,'t');b.C((0,17,0),13,5,'m');b.R((-17,23,-9),(0,23,0),2,'m');b.C((0,22,0),10,5,'s');b.O((0,-14,0),8,1,'m','xz');b.R((0,-15,0),(0,-24,0),1.4,'m');b.B((19,-12,0),(12,18,14),'s');b.B((19,-8,8),(8,5,1),'d')
    elif k=='foundry_compactability_tester':
        b.B((0,-30,0),(37,5,29),'s');pipe(b,(0,-15,0),7,22,1,'t');b.R((0,-4,0),(0,37,0),1.6,'m');b.C((0,18,0),9,13,'a');b.B((-13,2,-7),(4,66,3),'a');b.B((-12,36,-5),(26,3,7),'s')
        for y in range(-23,33,4):b.B((-10,y,-4),(4 if y%8 else 6,.5,1),'w')
    else:raise KeyError(k)
    _pose(b,0,.06,.42,-.25)
    xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2;scale=69/max(xyz.max(0)-xyz.min(0));out=[]
    for (v,ix),c,m,r in b.parts:v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
    return out
