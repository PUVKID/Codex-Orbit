"""Individually authored photographic darkroom tools, excluding prior film tanks."""
from types import MappingProxyType
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_objects_b02_46 import _Builder
from decade_objects_b08_46 import _linear,_pose
from decade_objects_b16_46 import pipe,rodpath,rotated

ROWS=r'''
darkroom_enlarger|사진 인화 확대기|759D91|CA9F68|수직 기둥을 따라 움직이는 광원함·주름통·아래 렌즈와 인화 받침대
darkroom_negative_carrier|확대기 네거티브 캐리어|A286AC|B9A96B|중앙 영상 구멍이 있는 두 금속판과 한쪽 경첩·손잡이
darkroom_enlarging_lens|인화용 확대 렌즈|638CA3|C09A63|넓은 장착 나사링 아래 조리개 눈금 띠와 작게 들어간 렌즈 면
darkroom_grain_focuser|인화 초점 확인기|BF8A63|71A5AE|바닥 반사 거울 위 비스듬한 광학 통과 위쪽 접안 렌즈
darkroom_masking_easel|인화용 마스킹 이젤|769B87|C49D64|흰 인화지 위로 겹치는 네 개의 가동 차광 날과 조절 손잡이
darkroom_contact_frame|사진 밀착 인화틀|B08A61|758FA9|목제 받침틀 위 들어 올린 유리 압착판과 네거티브 접촉면
darkroom_safelight|암실 안전등|A76553|819F9D|짙은 적색 필터 덮개와 빛을 아래로 보내는 갓·벽 고정 암
darkroom_exposure_timer|암실 노광 타이머|777EA7|C1A264|큰 원형 시간 눈금과 두 조절 손잡이·전원 연결선
darkroom_developing_tray|인화지 현상 트레이|5C9C9C|D0AE73|얕은 직사각형 용기의 바닥 리브와 한 모서리의 배출 홈
darkroom_print_tongs|인화지 집게|B98B67|739DAC|긴 탄성 손잡이의 굽은 두 턱과 인화지를 잡는 넓은 끝
darkroom_spiral_reel|필름 현상 릴|C7B76E|7892B1|중심축 양편의 나선형 필름 홈과 바깥 고정 테두리
darkroom_changing_bag|필름 암백|9477A4|70A192|빛을 막는 부푼 작업 주머니와 두 소매·겹친 입구 잠금선
darkroom_weighted_film_clip|추 달린 필름 클립|759A9E|BE9F6D|금속 스프링 턱 아래 매달린 무게추와 위쪽 걸이 고리
darkroom_film_drying_cabinet|필름 건조장|78A090|BD8B69|통풍 팬이 있는 좁고 긴 함 안 매달린 필름과 아래 공기 통로
darkroom_negative_sleeve|네거티브 보관 슬리브|8E86AC|BCA765|여러 줄의 얇은 투명 포켓 안 프레임이 이어진 필름 띠
darkroom_paper_safe|인화지 차광 보관함|A77A86|719AA7|깊이 들어간 차광 턱·들어 올린 뚜껑과 안쪽 종이 묶음
darkroom_test_strip_printer|인화 시험 노광틀|7895AF|C7A668|길쭉한 시험지를 덮는 여러 개의 개별 차광 덮개와 한쪽 고정축
darkroom_dodging_wand|닷징 막대|C4A269|819AB0|가느다란 철사 끝의 작은 타원 차광판과 손잡이
darkroom_burning_card|버닝 차광 카드|9078A1|76A69B|가운데 원형 구멍이 뚫린 넓은 차광 카드와 구멍 가장자리
darkroom_contrast_filters|인화 콘트라스트 필터 세트|C18763|6E99AA|계단식으로 펼친 노랑·자홍 필터판과 서로 다른 손잡이 탭
darkroom_archival_print_washer|인화지 보존 수세기|6E9FA7|C2A269|세워진 인화지 사이의 격벽·물 유입관과 위쪽 넘침 홈
darkroom_print_drying_rack|인화지 건조대|A58A6B|789E9D|서로 떨어진 평행 망 선반 위 인화지와 네 모서리의 지지대
darkroom_glazing_dryer|인화지 광택 건조기|AB7D69|7D9CB1|반짝이는 가열판 위로 들린 천 압착 덮개와 앞쪽 잠금 손잡이
darkroom_rotary_print_processor|회전식 인화지 처리기|739E86|B7A16E|수평 처리 드럼을 돌리는 두 롤러와 한쪽 모터·받침 욕조
darkroom_tempering_bath|현상액 항온 수조|8A81A9|72A59C|열린 물통의 가열 코일·순환부와 옆쪽 온도 제어함
darkroom_densitometer|사진 농도계|799BAB|C4A167|시료 구멍 위로 내려오는 측정 암과 아래 광원·전면 표시창
darkroom_sensitometer|사진 감광도 노광기|AB9167|7998AC|길쭉한 필름 삽입 홈·빛을 가리는 경첩 덮개와 계단형 노광 창
darkroom_retouching_desk|사진 수정용 투광대|9A7F99|B9A26A|기울어진 반투명 판 아래 조명함과 위쪽 깊은 차광 후드
darkroom_emulsion_coating_rod|사진 유제 도포봉|769D98|C1A475|가는 철사가 촘촘히 감긴 긴 도포봉과 양끝 손잡이·받침
darkroom_film_leader_retriever|필름 리더 인출기|B27A69|739BAA|둥근 손잡이 몸체에서 나란히 휘어 나오는 두 얇은 인출 띠
darkroom_revolving_light_trap|회전식 암실 차광문|8E82AE|73A291|서로 어긋난 원통형 차광벽과 위아래 회전 지지부·안쪽 손잡이
'''
DATA={}
for row in ROWS.strip().splitlines():
    k,n,a,s,f=row.split('|');assert k not in DATA;DATA[k]=(n,a,s,f)
SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b17_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
FEATURES=MappingProxyType({k:v[3] for k,v in DATA.items()})
SUBJECT_THEMES=MappingProxyType({k:'photographic_darkroom' for k in DATA})
EVENT_KINDS={}
REFERENCES=['https://www.ilfordphoto.com/beginners-guide-darkrooms/','https://www.ilfordphoto.com/preparing-to-print/','https://patersonphotographic.com/darkroom-shop/','https://patersonphotographic.com/product/auto-print-washers/','https://rhdesigns.co.uk/analyser-faq/','https://www.kodak.com/content/products-brochures/Film/Processing-KODAK-Motion-Picture-Films-Module-1.pdf','https://collections.museumsvictoria.com.au/items/1146571']
SOURCE_INFO={k:{'kind':'authored_darkroom_equipment','topic_fit':v[3],'source':'47차 자체 제작 사진 암실 도구 메시','license':'프로젝트 라이선스','references':REFERENCES,'visual_convention':'도구의 주요 구조를 읽기 위한 색과 절개·개방 표현입니다. 특정 제조사의 제품이나 실제 약품 사용·노광 설정을 재현하지 않습니다.'} for k,v in DATA.items()}

def frame(b,p,w,h,bar=2,c='m'):
    x,y,z=p;b.B((x-w/2,y,z),(bar,h,bar),c);b.B((x+w/2,y,z),(bar,h,bar),c);b.B((x,y-h/2,z),(w,bar,bar),c);b.B((x,y+h/2,z),(w,bar,bar),c)
def sheet(b,p,w,h,hole,c='a'):
    vertices=[];indices=[];count=48
    for i in range(count):
        t=math.tau*i/count;co=math.cos(t);si=math.sin(t);outer=min(w/2/max(abs(co),1e-8),h/2/max(abs(si),1e-8))
        for r in (hole,outer):vertices.append((p[0]+r*co,p[1]+r*si,p[2],0,0,1))
    for i in range(count):a=i*2;n=((i+1)%count)*2;indices.extend((a,a+1,n,n,a+1,n+1))
    b.add((np.array(vertices,dtype='f4'),np.array(indices,dtype='u4')),c=c)
def filmstrip(b,p,w=28,h=8,vertical=False):
    start=len(b.parts);b.B((0,0,0),(w,h,1),'t')
    for x in np.linspace(-w*.38,w*.38,4):
        b.B((x,0,.7),(w*.17,h*.64,.4),'d')
        for y in (-h*.43,h*.43):b.B((x,y,.7),(1.1,.7,.4),'w')
    _pose(b,start,math.pi/2 if vertical else 0,0,0)
    for (v,ix),*rest in b.parts[start:]:v[:,:3]+=p
def boxtray(b,w=46,d=34,y=-9,c='a'):
    b.B((0,y,0),(w,3,d),c)
    for x in (-w/2,w/2):b.B((x,y+5,0),(2,10,d),c)
    for z in (-d/2,d/2):b.B((0,y+5,z),(w,10,2),c)
def arcwall(b,r,y0,y1,start,end,c):
    for t in np.linspace(start,end,27):
        rotated(b,lambda:b.B((0,0,0),((end-start)*r/26*1.05, y1-y0,1.4),c),(0,-t,0),(r*math.sin(t),(y0+y1)/2,r*math.cos(t)))

def geometry(spec,color,base_parts=None):
    n,a,s,f=DATA[spec.key];b=_Builder(_linear(a));b.colors.update(a=_linear(a),s=_linear(s),m=_linear('B8C6CA'),d=_linear('27373B'),w=_linear('E5DECE'),v=_linear('93BDCC'),r=_linear('B54D49'),t=_linear('926E47'),g=_linear('D0B16C'),p=_linear('B579A5'))
    k=spec.key
    if k=='darkroom_enlarger':
        b.B((0,-30,5),(57,4,48),'s');b.B((-15,4,-15),(6,66,7),'m');b.B((-15,34,-15),(11,7,11),'a');b.B((0,25,0),(33,20,28),'a');b.B((-7,11,0),(25,7,23),'d')
        for y in (5,9,13):b.B((-7,y,0),(29,2,26),'s')
        b.C((-7,-1,0),8,11,'m');b.C((-7,-7,0),6,2,'d');b.E((18,21,0),(3,4,3),'d');b.B((-7,-27,5),(26,1,30),'w')
    elif k=='darkroom_negative_carrier':
        frame(b,(0,0,0),45,31,5,'a');b.B((28,0,0),(12,10,3),'s');b.R((-23,17,0),(23,17,0),1.5,'m')
        rotated(b,lambda:frame(b,(0,-15,0),45,30,4,'s'),(.67,0,0),(0,17,0))
    elif k=='darkroom_enlarging_lens':
        b.C((0,8,0),19,9,'a');b.C((0,-6,0),14,21,'d');b.C((0,-17,0),12,3,'m');b.E((0,-20,0),(9,2,9),'v')
        for y in (5,8,11):b.O((0,y,0),19.3,.65,'m','xz')
        for t in np.linspace(0,math.tau,21)[:-1]:b.R((14.2*math.cos(t),-12,14.2*math.sin(t)),(14.2*math.cos(t),0,14.2*math.sin(t)),.6,'s')
    elif k=='darkroom_grain_focuser':
        b.B((0,-21,0),(35,3,29),'s');rotated(b,lambda:b.B((0,0,0),(23,2,16),'m'),(.6,0,0),(0,-13,0))
        b.R((-12,-20,-6),(-12,14,-6),1.8,'m');rotated(b,lambda:pipe(b,(0,0,0),6,21,1.2,'a'),(.3,0,-.2),(-5,13,-3));b.E((-3,25,-1),(5,1.5,5),'v')
    elif k=='darkroom_masking_easel':
        b.B((0,-8,0),(56,4,48),'a');b.B((0,-5,0),(45,1,37),'w');b.B((-16,-3,0),(5,2,45),'d');b.B((17,-2,0),(6,2,45),'d');b.B((0,-1,-13),(52,2,5),'s');b.B((0,0,14),(52,2,5),'s')
        for x,z in ((-16,24),(17,24),(-27,-13),(-27,14)):b.C((x,2,z),2,4,'m')
    elif k=='darkroom_contact_frame':
        b.B((0,-12,0),(49,4,41),'t');b.B((0,-9,0),(42,1,34),'w')
        for z in (-8,4):rotated(b,lambda:filmstrip(b,(0,0,0),36,8),(-math.pi/2,0,0),(0,-8,z))
        rotated(b,lambda:(frame(b,(0,-19,0),49,38,3,'a'),b.B((0,-19,0),(43,31,1),'v')),(.88,0,0),(0,-8,-20))
        b.R((-21,-7,-21),(21,-7,-21),1.2,'m')
    elif k=='darkroom_safelight':
        b.B((-20,-6,-10),(8,33,6),'s');b.R((-20,4,-7),(0,4,0),2,'m');b.C((0,1,0),20,10,'a');b.L((0,-5,0),[(21,0),(17,-12),(0,-12)],'r');b.C((0,-17,0),16,2,'r');b.B((-20,-24,-10),(23,4,20),'s')
    elif k=='darkroom_exposure_timer':
        b.B((0,0,0),(43,43,14),'a');b.E((-3,4,8),(15,15,1),'d');b.O((-3,4,9),14,.8,'w','xy')
        for t in np.linspace(0,math.tau,13)[:-1]:b.R((-3+11*math.cos(t),4+11*math.sin(t),10),(-3+13*math.cos(t),4+13*math.sin(t),10),.45,'s')
        b.R((-3,4,11),(5,12,11),.6,'r');b.E((11,-13,9),(4,4,2),'s');b.E((-12,-14,9),(3,3,2),'w');rodpath(b,[(22,-12,0),(31,-15,0),(35,-26,0)],.9,'d')
    elif k=='darkroom_developing_tray':
        boxtray(b,52,39,-10,'a')
        for x in range(-18,21,6):b.B((x,-7,0),(1.4,1.5,31),'s')
        b.B((-17,-6,-10),(13,1,11),'w');b.R((25,-1,13),(30,0,18),2,'a')
    elif k=='darkroom_print_tongs':
        rodpath(b,[(-2,-29,0),(-4,-8,0),(-8,23,0),(-5,29,0)],1.7,'a');rodpath(b,[(2,-29,0),(4,-8,0),(8,23,0),(5,29,0)],1.7,'s');b.R((-2,-29,0),(2,-29,0),1.8,'m')
        for side in (-1,1):b.B((side*5,28,0),(5,8,6),'m')
    elif k=='darkroom_spiral_reel':
        b.R((0,0,-11),(0,0,11),4,'s')
        for z in (-10,10):
            pts=[((3+17*j/240)*math.cos(j/240*math.tau*4),(3+17*j/240)*math.sin(j/240*math.tau*4),z) for j in range(241)]
            rodpath(b,pts,.85,'w');b.O((0,0,z),22,1.6,'a','xy')
        for t in (0,math.pi/2,math.pi,math.pi*1.5):x=22*math.cos(t);y=22*math.sin(t);b.R((x,y,-10),(x,y,10),1,'m')
    elif k=='darkroom_changing_bag':
        b.E((0,-6,0),(28,13,20),'a');b.B((0,-15,0),(44,2,32),'d')
        for side in (-1,1):
            b.R((side*17,0,10),(side*30,18,18),7,'a');b.O((side*30,18,18),7,2,'s','xz');b.E((side*30,19,18),(4,1,4),'d')
        b.R((-23,-4,-16),(23,-4,-16),.8,'s');b.R((-21,-1,-17),(21,-1,-17),.8,'m')
    elif k=='darkroom_weighted_film_clip':
        b.B((0,5,0),(17,18,4),'m');b.B((0,4,5),(17,17,3),'a');b.R((-9,15,2),(9,15,2),2,'s');b.O((0,24,0),5,1.2,'m','xy');b.B((0,-20,2),(22,22,10),'s')
        for x in (-5,0,5):b.R((x,-3,4),(x,-7,4),.6,'d')
        b.R((0,-5,2),(0,-11,2),1,'m')
    elif k=='darkroom_film_drying_cabinet':
        b.B((0,-34,0),(32,4,23),'s');b.B((0,32,0),(32,8,23),'a');b.B((0,0,-11),(31,61,2),'a')
        for x in (-15,15):b.B((x,0,0),(2,63,23),'s')
        for x in (-8,3):filmstrip(b,(x,-2,0),49,6,True)
        for y in (-26,-22,-18):b.B((0,y,12),(23,1.5,1),'d')
        b.O((0,33,13),8,1,'m','xy');b.R((-6,33,13),(6,33,13),1,'m')
    elif k=='darkroom_negative_sleeve':
        b.B((0,0,-2),(52,51,1),'v')
        for y in (-18,-6,6,18):
            filmstrip(b,(2,y,0),41,8);b.B((2,y-5,1),(45,.7,1),'w')
        for y in (-17,0,17):b.O((-23,y,0),2,.5,'m','xy')
    elif k=='darkroom_paper_safe':
        boxtray(b,45,37,-14,'a')
        for y in (-11,-9,-7):b.B((0,y,0),(37,1.2,29),'w')
        rotated(b,lambda:b.B((0,-18,0),(47,36,4),'s'),(.66,0,0),(0,-3,-18));b.R((-21,-3,-20),(21,-3,-20),1.2,'m');b.B((0,-3,19),(10,4,3),'d')
    elif k=='darkroom_test_strip_printer':
        b.B((0,-7,0),(58,4,24),'a');b.B((0,-4,0),(51,1,17),'w');b.R((-29,0,-12),(29,0,-12),1.3,'m')
        for j in range(6):
            x=-24+j*9;rotated(b,lambda:b.B((0,-9,0),(8,19,1.6),'d' if j%2 else 's'),(.22+j*.13,0,0),(x,0,-10))
    elif k=='darkroom_dodging_wand':
        b.R((0,-37,0),(0,-17,0),2,'s');rodpath(b,[(0,-17,0),(0,13,0),(5,19,0)],.65,'m');b.E((5,24,0),(12,8,1),'a')
    elif k=='darkroom_burning_card':
        sheet(b,(0,0,0),54,47,9,'a');sheet(b,(0,0,-1),54,47,9,'s');b.O((0,0,.3),9,.8,'m','xy');b.B((0,-32,0),(11,15,3),'s')
    elif k=='darkroom_contrast_filters':
        for j,c in enumerate(('g','p','r','s','a')):
            start=len(b.parts);b.B((0,0,0),(27,31,1),'d');b.B((0,0,1),(22,25,.5),c);b.B((0,-22,0),(8,14,1.5),'m');_pose(b,start,0,0,(j-2)*.23)
            for (v,ix),*rest in b.parts[start:]:v[:,2]+=j*2
        b.R((-7,-30,-1),(7,-30,-1),1,'m')
    elif k=='darkroom_archival_print_washer':
        boxtray(b,46,34,-24,'a');b.B((0,-4,-17),(46,38,2),'v')
        for x in (-22,22):b.B((x,-4,0),(2,38,34),'s')
        for z in (-10,-3,4,11):b.B((0,-4,z),(39,32,1),'w')
        rodpath(b,[(-25,-20,0),(-31,-20,0),(-31,17,0),(-16,17,0)],1.4,'m');b.B((0,14,-17),(31,3,7),'s')
    elif k=='darkroom_print_drying_rack':
        for x in (-24,24):
            for z in (-18,18):b.R((x,-26,z),(x,25,z),1.3,'m')
        for j in range(4):
            y=-22+j*14;b.B((0,y,-18),(48,2,2),'a');b.B((0,y,18),(48,2,2),'a')
            for x in range(-21,24,7):b.R((x,y,-18),(x,y,18),.45,'s')
            b.B((j%2*5-3,y+1,0),(30,1,24),'w')
    elif k=='darkroom_glazing_dryer':
        b.B((0,-15,0),(48,10,36),'a');b.B((0,-9,0),(43,2,31),'m');b.B((15,-8,0),(4,2,28),'s')
        rotated(b,lambda:(b.B((0,-16,0),(46,32,2),'w'),frame(b,(0,-16,0),46,32,2,'s')),(.9,0,0),(0,-6,-19));b.R((-12,-8,21),(12,-8,21),1.5,'m');b.E((17,-16,19),(3,3,2),'d')
    elif k=='darkroom_rotary_print_processor':
        boxtray(b,62,37,-24,'a');b.R((-23,-2,0),(23,-2,0),14,'d')
        for x in (-25,25):rotated(b,lambda:b.C((0,0,0),15,3,'s'),(0,0,math.pi/2),(x,-2,0))
        for z in (-11,11):b.R((-23,-17,z),(23,-17,z),4,'m')
        b.B((-30,-9,0),(13,23,25),'s');b.B((-30,5,0),(9,4,14),'w');b.E((-30,8,0),(2,2,2),'r')
    elif k=='darkroom_tempering_bath':
        boxtray(b,52,37,-16,'a');b.B((0,-10,0),(47,1,32),'v')
        b.B((22,1,0),(16,30,20),'s');b.B((24,9,11),(10,8,1),'d');b.E((22,-4,12),(3,3,2),'a')
        pts=[(-8+9*math.cos(t),-10+4*t/math.tau,9*math.sin(t)) for t in np.linspace(0,math.tau*3,101)];rodpath(b,pts,1.1,'m');b.R((1,2,0),(16,7,0),1.1,'m')
    elif k=='darkroom_densitometer':
        b.B((0,-17,0),(38,10,29),'a');b.B((0,-11,3),(27,1,21),'w');b.C((0,-10,3),3,2,'d');b.R((-15,-12,-8),(-15,13,-8),2,'m')
        b.B((-3,13,-8),(27,6,11),'s');b.B((0,8,2),(8,9,8),'d');b.B((0,-18,16),(17,5,1),'v');b.R((-16,-17,0),(-26,-17,0),1,'d')
    elif k=='darkroom_sensitometer':
        b.B((0,-9,0),(55,17,28),'a');b.B((0,0,0),(43,1,15),'d');b.B((0,1,0),(39,.7,8),'t')
        for j in range(12):b.B((-18+j*3.2,2,0),(2.7,1,7),'s' if j%2 else 'w')
        rotated(b,lambda:b.B((0,-10,0),(53,21,3),'s'),(.8,0,0),(0,0,-13));b.E((20,-8,16),(3,3,2),'d')
    elif k=='darkroom_retouching_desk':
        b.B((0,-25,0),(49,4,36),'s');b.B((0,-14,-3),(44,19,28),'a');rotated(b,lambda:b.B((0,0,0),(43,2,35),'v'),(.6,0,0),(0,0,0))
        b.B((0,21,-17),(49,4,32),'a');b.B((-23,9,-12),(3,25,23),'s');b.B((23,9,-12),(3,25,23),'s');b.B((0,9,-23),(45,25,3),'a');b.R((-18,-27,18),(-18,-38,18),2,'m');b.R((18,-27,18),(18,-38,18),2,'m')
    elif k=='darkroom_emulsion_coating_rod':
        b.R((-28,0,0),(28,0,0),2.5,'m');b.R((-41,0,0),(-28,0,0),4,'a');b.R((28,0,0),(41,0,0),4,'s')
        for x in np.linspace(-26,26,40):b.O((x,0,0),2.6,.3,'g','yz')
        for x in (-23,23):b.B((x,-7,0),(7,6,17),'s')
        b.B((0,-12,0),(64,3,24),'a')
    elif k=='darkroom_film_leader_retriever':
        b.C((-13,-3,0),15,9,'a');b.B((-14,3,0),(21,3,14),'s');b.E((-18,6,0),(3,2,3),'m')
        for side in (-1,1):
            pts=[(0,0,side*3),(12,0,side*3),(24,6,side*3),(29,20,side*3)];rodpath(b,pts,.7,'m');b.R((28,16,side*3),(29,25,side*3),1.3,'s')
        b.R((-25,-5,0),(-34,-5,0),1.2,'m');b.E((-34,-5,0),(2,3,2),'s')
    elif k=='darkroom_revolving_light_trap':
        b.C((0,-34,0),27,3,'s');b.O((0,33,0),26,2,'m','xz');arcwall(b,26,-32,31,.5,4.5,'a');arcwall(b,20,-31,30,-1.3,2.1,'s');b.C((0,33,0),7,3,'m')
        rodpath(b,[(-14,-2,13),(-14,9,13),(-9,9,13)],1.2,'m');b.R((0,-32,0),(0,33,0),1.5,'d')
    else:raise KeyError(k)
    _pose(b,0,.06,.42,-.25)
    xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2;scale=69/max(xyz.max(0)-xyz.min(0));result=[]
    for (v,ix),co,m,r in b.parts:
        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),co,m,r))
    return result
