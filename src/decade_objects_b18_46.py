"""Individually modeled glass hot-shop tools; illustrative opened equipment, no operations guide."""
from types import MappingProxyType
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_objects_b02_46 import _Builder
from decade_objects_b08_46 import _linear,_pose
from decade_objects_b16_46 import pipe,rodpath

ROWS=r'''
glass_blowpipe|유리 불대|D87950|649EBC|끝이 열린 긴 중공 금속관과 불기 입구·유리 부착 링
glass_punty|유리 폰틸 봉|8D79BC|CCB265|속이 찬 지지 봉 끝의 작은 부착 유리와 손잡이 띠
glass_marver|유리 마버 작업대|528F9C|D3A36B|매끈한 넓은 강판과 아래 보강 프레임·네 다리
glass_wood_block|유리 성형 목제 블록|B68A55|87B29D|반구형으로 파인 두꺼운 나무 성형 컵과 긴 옆 손잡이
glass_jacks|유리 잭 집게|6D99C2|C8879C|넓게 휜 스프링 연결부에서 길게 뻗은 두 평행 성형 날
glass_diamond_shears|유리 다이아몬드 가위|C57187|85AE9D|중심축 앞 두 마름모 날과 뒤쪽 고리 손잡이
glass_soffietta|유리 소피에타|D3AD53|759AC5|길게 굽은 가는 관과 유리 입구에 닿는 원뿔 노즐
glass_optic_mold|유리 세로무늬 성형틀|7B8EC0|C5A867|열린 원통 내면의 세로 돌출 리브와 두꺼운 받침
glassblower_bench|유리 성형 작업 의자|A57C64|6BA7AD|앉는 판 양옆으로 길게 뻗은 불대 지지 암과 아래 도구 선반
glass_reheating_furnace|유리 재가열로|CB8158|758FB2|원형 재가열 입구와 단열 드럼·앞쪽 닫힘 덮개·높은 받침
glass_pipe_warmer|유리 불대 예열기|679E82|C5A16C|앞면에 여러 불대 끝을 거는 좁은 가열함과 지지 랙
glass_pipe_cooler|유리 불대 냉각기|789ABD|C77E70|물이 되돌아오는 통 위의 V형 관 받침과 물 분사관·발판
glass_pipe_yoke|유리 불대 회전 받침|A58CC2|75ACA0|높이 조절 기둥 위 두 작은 회전 롤러와 삼각 받침발
glass_blow_hose|유리 불대 송기 호스|70A6A0|D8A25F|큰 곡선 호스 끝의 회전 연결구와 별도 입마개
glass_lipper|유리 입구 성형 리퍼|C38A65|81A5C0|끝이 둥글어진 목제 원뿔과 뒤쪽 가는 긴 손잡이
glass_crimper|유리 물결무늬 집게|9A7DBA|D1AF63|물결 이가 맞물리는 넓은 두 성형 턱과 벌어진 손잡이
glass_prunt_stamp|유리 장식 압인 도구|62A09C|C77B91|동심원 무늬가 새겨진 작은 원판과 뒤쪽 수직 손잡이
glass_lampwork_torch|유리 램프워킹 버너|6D91BA|D18E61|다공 노즐 몸체와 두 유량 조절 밸브·기울기 지지대
glass_bead_mandrel|유리 구슬 성형 심봉|B19B5F|7BA6B6|이형제 피복 구간을 가진 심봉 주위를 감싼 구슬 성형부
glass_bead_roller|유리 구슬 홈 성형기|7D9E8D|CA8D9F|서로 다른 직경의 오목한 긴 홈이 있는 흑연 블록
glass_graphite_reamer|유리 입구 흑연 리머|A986B0|73A79F|길쭉한 검은 원뿔 끝과 금속 칼라·목제 손잡이
glass_murrine_cutter|무리네 유리봉 절단기|C3A365|778FC1|작은 받침 위 수직 절단날과 지렛대 손잡이·유리봉 정렬 홈
glass_cane_pickup_plate|유리 케인 배열판|6E9FAF|CE9A6E|낮은 가장자리 턱 안에 평행하게 배열한 여러 색 유리 막대
glass_carry_fork|완성 유리 운반 포크|AE7C87|82A89D|긴 자루 끝의 U형 받침과 내열 접촉부·뒤쪽 손잡이
glass_knockoff_station|유리 분리 작업 받침|758FB9|C1A361|폐유리 수거함 위의 좁은 충격 받침과 아래 열린 수거 공간
glass_foot_clapper|유리 잔 받침 성형 클래퍼|C18B60|779EAD|한쪽 경첩으로 연결된 두 목제 판과 잔 줄기가 지나는 구멍
glass_hand_press|유리 소형 압형 집게|8A7DB4|C79968|양쪽 음각 금형 턱과 회전축·교차하는 긴 압착 손잡이
glass_grabber|유리 다발 집게|65A5A1|C27F69|중앙 슬라이드 고리에서 벌어진 세 갈래 곡선 지지 팔
'''
DATA={}
for row in ROWS.strip().splitlines():
    k,n,a,s,f=row.split('|');assert k not in DATA;DATA[k]=(n,a,s,f)
SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b18_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
FEATURES=MappingProxyType({k:v[3] for k,v in DATA.items()})
SUBJECT_THEMES=MappingProxyType({k:'glass_hotshop' for k in DATA})
EVENT_KINDS={}
REFERENCES=['https://libanswers.cmog.org/faq/143658','https://info.cmog.org/frequently-asked-questions','https://www.carlodona.com/en/misc-tools/','https://toolsforglass.com/Crimps-And-Prunts.html','https://toyamaglass.ac.jp/uploads/fc/ea/%E5%AF%8C%E5%B1%B1%E3%82%AC%E3%83%A9%E3%82%B9%E5%B7%A5%E6%88%BF%E3%81%AE%E8%A8%AD%E5%82%99%E4%B8%80%E8%A6%A7_2023.pdf','https://www.hotglassalley.com/s/glassipedia-hot-glass-alley.pdf']
SOURCE_INFO={k:{'kind':'authored_glassworking_tools','topic_fit':v[3],'source':'47차 자체 제작 유리 공방 도구 메시','license':'프로젝트 라이선스','references':REFERENCES,'visual_convention':'형태 설명용 색과 개방·절개 모형입니다. 작업 온도·연료 연결·실제 사용 절차나 특정 제품을 재현하지 않습니다.'} for k,v in DATA.items()}

def rotated(b,fn,angles,offset=(0,0,0)):
    # Public local angles are X/Y/Z. Legacy _pose expects Z/X/Y.
    first=len(b.parts);fn();x,y,z=angles;_pose(b,first,z,x,y)
    for (v,ix),*rest in b.parts[first:]:v[:,:3]+=offset

def ringtool(b,p,r=8,c='a'):
    b.O(p,r,1.5,c,'xy')
def hollow_bowl(b,p,r,h,c='t'):
    b.L(p,[(0,-h),(r*.8,-h),(r,-h*.5),(r,0),(r*.85,0),(r*.7,-h*.6),(0,-h*.65)],c)
def feet(b,y=-25,w=40,d=28):
    for x in (-w/2,w/2):
        for z in (-d/2,d/2):b.B((x,y,z),(3,32,3),'m')
def arc_plate(b,z,c):
    # A split plate with a real stem aperture, rather than a painted circle.
    for x in (-13,13):b.B((x,0,z),(15,28,3),c)
    for y in (-10,10):b.B((0,y,z),(12,8,3),c)

def geometry(spec,color,base_parts=None):
    n,a,s,f=DATA[spec.key];b=_Builder(_linear(a));b.colors.update(a=_linear(a),s=_linear(s),m=_linear('BCC9CF'),d=_linear('28343E'),w=_linear('E4E3CE'),t=_linear('98704B'),g=_linear('D3AF62'),v=_linear('75BCCA'),r=_linear('D27955'),p=_linear('B184C3'))
    k=spec.key
    if k=='glass_blowpipe':
        rotated(b,lambda:pipe(b,(0,0,0),2,66,.65,'m'),(0,0,math.pi/2),(0,0,0));b.R((-30,0,0),(-18,0,0),2.2,'a');b.O((31,0,0),3.1,.7,'s','yz');b.O((-33,0,0),2.2,.5,'d','yz')
    elif k=='glass_punty':
        b.R((-34,-3,0),(24,3,0),1.7,'m');b.E((29,3,0),(8,5,5),'v');b.R((-33,-3,0),(-21,-2,0),2.2,'a');b.O((20,3,0),2.7,.8,'s','yz')
    elif k=='glass_marver':
        b.B((0,8,0),(57,4,40),'m');feet(b,-10,50,34);b.B((0,-20,-15),(50,3,3),'s');b.R((-23,-24,-15),(23,5,-15),1.4,'a');b.R((23,-24,15),(-23,5,15),1.4,'a')
    elif k=='glass_wood_block':
        hollow_bowl(b,(-9,4,0),17,19,'t');b.R((5,-5,0),(32,8,0),3,'a');b.O((31,8,0),3,.6,'s','yz');b.B((-10,-18,0),(25,3,20),'s')
    elif k=='glass_jacks':
        pts=[(12*math.cos(t),19+12*math.sin(t),0) for t in np.linspace(0,math.pi,24)];rodpath(b,pts,1.8,'a')
        for side in (-1,1):b.R((side*12,19,0),(side*6,-25,0),1.6,'m');b.B((side*5,-22,0),(2.6,14,4),'s')
    elif k=='glass_diamond_shears':
        for side in (-1,1):
            ringtool(b,(side*11,-21,0),8,'a');b.R((side*8,-14,0),(-side*2,0,0),1.5,'m');b.R((-side*2,0,0),(side*13,16,0),2,'m');b.R((side*13,16,0),(0,29,0),2,'s')
        b.E((0,0,1),(3,3,2),'d')
    elif k=='glass_soffietta':
        rodpath(b,[(-30,10,0),(-10,10,0),(4,5,0),(12,-8,0)],1.4,'m');rotated(b,lambda:b.L((0,0,0),[(0,0),(2,0),(12,-13),(10,-13),(1,-2),(0,-2)],'s'),(0,0,-.3),(13,-8,0));b.O((-30,10,0),2,.6,'a','yz')
    elif k=='glass_optic_mold':
        pipe(b,(0,0,0),20,29,3,'g');b.C((0,-17,0),23,5,'a')
        for t in np.linspace(0,math.tau,13)[:-1]:b.R((16*math.cos(t),-12,16*math.sin(t)),(16*math.cos(t),14,16*math.sin(t)),1.5,'s')
    elif k=='glassblower_bench':
        b.B((0,-4,0),(38,5,35),'t');feet(b,-21,33,29)
        for x in (-23,23):b.R((x,-16,-16),(x,13,-16),2,'a');b.R((x,13,-22),(x,13,31),2,'m')
        b.B((0,-25,-5),(36,2,29),'s');b.R((-15,-24,14),(15,-24,14),1.5,'a')
    elif k=='glass_reheating_furnace':
        rotated(b,lambda:pipe(b,(0,0,0),23,42,6,'a'),(math.pi/2,0,0),(0,8,0));b.O((0,8,22),18,2,'w','xy');b.O((0,8,17),13,2,'r','xy');b.B((0,8,-24),(38,36,4),'d');feet(b,-22,35,29)
        rotated(b,lambda:b.B((0,0,0),(19,31,3),'s'),(0,.8,0),(27,8,27));b.R((18,8,23),(33,8,24),1.7,'m')
    elif k=='glass_pipe_warmer':
        b.B((0,6,0),(48,24,21),'a');b.B((0,5,11),(43,13,1),'d');b.B((0,-16,10),(53,4,17),'s')
        for x in (-18,-9,0,9,18):b.R((x,-9,17),(x,8,3),1.3,'m');b.E((x,7,12),(2.2,2.2,1),'r')
        for x in (-20,20):b.R((x,-28,-7),(x,0,-7),2,'m');b.B((x,-29,0),(12,3,28),'s')
    elif k=='glass_pipe_cooler':
        b.L((0,-10,0),[(0,-16),(17,-16),(19,8),(16,8),(14,-13),(0,-13)],'a')
        for side in (-1,1):rotated(b,lambda:b.B((0,0,0),(42,2,12),'s'),(side*.6,0,0),(0,3,side*4))
        rodpath(b,[(-15,-7,-12),(-15,14,-12),(0,14,-12),(0,10,0)],1.4,'m');b.B((20,-24,22),(14,3,18),'d');rodpath(b,[(20,-23,20),(19,-24,-6),(-12,-20,-9)],1,'d')
    elif k=='glass_pipe_yoke':
        b.R((0,-25,0),(0,17,0),2,'a');b.C((0,-3,0),4,9,'s')
        for t in (0,2.094,4.189):b.R((0,-20,0),(23*math.cos(t),-30,23*math.sin(t)),1.7,'m')
        for side in (-1,1):b.R((0,15,0),(side*10,24,0),1.5,'m');rotated(b,lambda:b.C((0,0,0),4,9,'d'),(math.pi/2,0,0),(side*10,24,0))
    elif k=='glass_blow_hose':
        pts=[(22*math.cos(t),17*math.sin(t),3*math.sin(2*t)) for t in np.linspace(.25,5.55,60)];rodpath(b,pts,2,'a');b.C((19,2,0),4,11,'m');b.C((19,9,0),2,5,'s');b.R((16,-12,-2),(30,-18,-2),2,'s');b.O((30,-18,-2),2.5,.6,'w','yz')
    elif k=='glass_lipper':
        b.L((0,-7,0),[(0,-22),(2,-20),(12,5),(11,9),(0,9)],'t');b.R((0,2,0),(0,28,0),2.3,'a');b.O((0,5,0),4,.7,'s','xz')
    elif k=='glass_crimper':
        for side in (-1,1):
            b.R((side*10,-26,0),(side*3,1,0),1.8,'a');b.R((side*3,1,0),(side*7,14,0),2,'m');b.B((side*8,19,0),(5,12,18),'s')
            for z in np.linspace(-7,7,6):b.E((side*5,19,z),(2,5,1),'m')
        b.E((0,1,0),(3,3,3),'d')
    elif k=='glass_prunt_stamp':
        rotated(b,lambda:b.C((0,0,0),18,4,'g'),(math.pi/2,0,0),(0,-5,0))
        for r in (4,8,12,16):b.O((0,-5,3),r,.7,'s','xy')
        b.R((0,-5,-3),(0,-5,-27),3,'m');b.E((0,-5,-30),(6,5,7),'a')
    elif k=='glass_lampwork_torch':
        b.B((0,-22,0),(36,4,29),'a');b.R((0,-20,0),(0,0,0),4,'m');rotated(b,lambda:b.C((0,0,0),9,26,'s'),(.9,0,0),(0,8,0))
        for x in (-4,0,4):
            for y in (-3,2):b.E((x,17+y*.3,11+y*.5),(1,1,1),'d')
        for x in (-13,13):b.R((0,2,0),(x,2,0),2,'m');b.E((x,3,0),(4,2,4),'r' if x<0 else 'v');rodpath(b,[(x,0,0),(x,-7,-10),(x,-16,-14)],1.4,'d')
    elif k=='glass_bead_mandrel':
        b.R((-35,0,0),(35,0,0),1.1,'m');b.R((-12,0,0),(22,0,0),1.7,'w');b.E((6,0,0),(10,9,9),'v')
        for t in np.linspace(0,math.tau,9)[:-1]:b.E((6,9*math.cos(t),9*math.sin(t)),(2,1.5,1.5),'p')
        b.R((-34,0,0),(-23,0,0),1.9,'a')
    elif k=='glass_bead_roller':
        b.B((0,-9,0),(51,7,38),'d')
        for z,r in ((-12,2.5),(0,4),(13,6)):
            for t in np.linspace(math.pi,2*math.pi,17):b.R((-23,-2+r*math.sin(t),z+r*math.cos(t)),(23,-2+r*math.sin(t),z+r*math.cos(t)),.7,'a')
        b.B((-28,-5,0),(6,12,38),'s')
    elif k=='glass_graphite_reamer':
        b.L((0,8,0),[(0,30),(8,-1),(8,-8),(0,-8)],'d');b.C((0,-4,0),5,9,'m');b.L((0,-19,0),[(0,-15),(4,-14),(6,-8),(5,10),(0,11)],'t');b.O((0,-9,0),5,.8,'s','xz')
    elif k=='glass_murrine_cutter':
        b.B((0,-20,0),(49,5,34),'a');b.B((0,-15,0),(42,4,4),'s');b.R((-20,-12,-9),(-20,18,-9),2,'m');b.R((20,-12,-9),(20,18,-9),2,'m');b.B((0,16,-9),(45,3,4),'m');b.B((0,0,-2),(25,15,2),'d');b.R((0,5,-3),(0,24,-3),2,'m');b.R((0,24,-3),(27,31,-3),2,'s');b.R((-17,-12,0),(18,-12,0),2,'v')
    elif k=='glass_cane_pickup_plate':
        b.B((0,-5,0),(53,3,41),'m')
        for x in (-27,27):b.B((x,-2,0),(2,5,41),'a')
        for z in (-21,21):b.B((0,-2,z),(53,5,2),'s')
        for i,x in enumerate(range(-21,23,6)):b.R((x,-1,-16),(x,-1,16),2,['r','v','p','w'][i%4])
    elif k=='glass_carry_fork':
        b.R((-32,0,0),(12,0,0),2,'m');b.R((-32,0,0),(-22,0,0),3,'t')
        for side in (-1,1):rodpath(b,[(10,0,0),(17,0,side*9),(31,0,side*9)],1.6,'s');b.R((21,0,side*9),(32,0,side*9),2.5,'w')
    elif k=='glass_knockoff_station':
        b.B((0,-25,0),(41,3,32),'s')
        for x in (-21,21):b.B((x,-10,0),(2,30,32),'a')
        b.B((0,-10,-16),(41,30,2),'a');b.B((0,-18,16),(41,15,2),'d');b.R((-23,9,5),(23,9,5),3,'t')
        for x,z in ((-9,3),(5,-4),(11,7),(-8,-8)):b.P([(x-4,-22),(x+4,-21),(x,-15)],1,'v')
    elif k=='glass_foot_clapper':
        arc_plate(b,0,'t');rotated(b,lambda:arc_plate(b,0,'a'),(.7,0,0),(0,17,0));b.R((-20,15,0),(20,15,0),1.4,'s')
        for x in (-13,13):b.B((x,-20,0),(9,18,4),'t')
    elif k=='glass_hand_press':
        for side in (-1,1):
            b.R((side*14,-28,0),(-side*3,0,0),2,'a');b.R((-side*3,0,0),(side*10,15,0),2,'m');b.B((side*10,21,0),(6,16,19),'g');b.E((side*6,21,0),(1.4,5,6),'d');b.R((side*10,-26,0),(side*15,-27,0),2,'s')
        b.E((0,0,1),(4,4,2),'s')
    elif k=='glass_grabber':
        b.R((0,-30,0),(0,8,0),2,'m');b.C((0,5,0),5,6,'a')
        for t in (0,2.094,4.189):
            u=np.array((math.cos(t),0,math.sin(t)));pts=[tuple(u*4+np.array((0,5,0))),tuple(u*19+np.array((0,22,0))),tuple(u*13+np.array((0,31,0)))];rodpath(b,pts,1.7,'s');b.E(pts[-1],(2,3,2),'w')
        b.E((0,-32,0),(4,5,4),'a')
    else:raise KeyError(k)
    _pose(b,0,.08,.43,-.21)
    xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2;scale=69/max(xyz.max(0)-xyz.min(0));result=[]
    for (v,ix),co,m,r in b.parts:
        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),co,m,r))
    return result
