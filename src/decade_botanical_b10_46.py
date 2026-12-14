"""Thirty-one separately composed storage-bodied plants, one species per genus."""
from types import MappingProxyType
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_botanical_b02_46 import _Builder
from decade_botanical_b06_46 import C as _hex_color,place
def C(value):return _hex_color(value.lstrip('#'))

ROWS=r'''
dioscorea_elephantipes|디오스코레아 엘레판티페스|A58960|608864|거북 등처럼 갈라진 낮고 둥근 덩이줄기 위의 가는 덩굴과 작은 심장형 잎
bowiea_volubilis|보위에아 볼루빌리스|9EBA6A|4E9467|매끈한 녹색 구근의 겹친 비늘과 위로 넓게 퍼지는 가는 녹색 가지
cyphostemma_juttae|키포스테마 유타에|D2C4A3|78988F|짧고 굵은 밝은 줄기와 종잇장처럼 벗겨지는 껍질·푸른빛 세 갈래 잎
pachypodium_lamerei|파키포디움 라메레이|9CABA4|4F8B65|긴 회색 기둥의 세 갈래 가시 마디와 꼭대기의 좁고 긴 잎 다발
adenium_obesum|아데니움 오베숨|B8A68B|D7759A|뿌리 쪽이 넓어진 짧은 몸통과 끝에 잎·분홍 꽃이 모이는 가지
fockea_edulis|포케아 에둘리스|C2B49C|7C9B60|두툼한 밝은 저장 뿌리에서 꼬여 오르는 줄기와 마주난 작은 타원 잎
stephania_pierrei|스테파니아 피에레이|AA8D68|73A986|둥글고 거친 덩이뿌리 위 한 줄기에서 방패처럼 펼쳐진 둥근 잎
tylecodon_paniculatus|틸레코돈 파니쿨라투스|C5AA71|8FB578|노란빛 껍질이 벗겨지는 굵은 갈래 줄기와 다육질 잎·붉은 꽃대
brighamia_insignis|브리그하미아 인시그니스|8EA57B|5E925F|길고 매끈하게 부푼 줄기 꼭대기에 넓은 잎 로제트와 긴 연노랑 꽃
dorstenia_gigas|도르스테니아 기가스|BEB09E|77946A|굵은 회색 병 모양 줄기가 여러 짧은 가지로 갈라지고 끝에 잎이 모인 형상
adenia_globosa|아데니아 글로보사|9CA476|85996C|큰 구형 저장 몸체와 위쪽으로 뻗는 길고 뾰족한 녹색 가시 가지
gerrardanthus_macrorhizus|게라르단투스 마크로리주스|A99D7C|63986E|넓고 납작한 저장 몸체와 여러 갈래로 뻗은 덩굴·갈라진 잎
sinningia_leucotricha|시닝기아 레우코트리카|A48B73|CDD2C6|거친 덩이줄기 위 은빛 털에 덮인 네 잎과 가늘고 붉은 관상 꽃
ibervillea_sonorae|이베르빌레아 소노라에|D0BE97|759D70|거의 구형인 밝은 저장 몸체와 뻗는 덩굴·깊게 갈라진 작은 잎
pachycormus_discolor|파키코르무스 디스콜로르|BC9275|98B484|두꺼운 짧은 몸통에서 벌어지는 붉은 잔가지와 벗겨지는 담색 껍질
raphionacme_flanaganii|라피오나크메 플라나가니|B8AA90|6D9879|매끈한 긴 저장 뿌리와 위의 가는 줄기·마주난 잎·작은 별형 꽃
pseudobombax_ellipticum|프세우도봄박스 엘립티쿰|9DA27D|D995B5|굵게 부푼 녹색 줄기 위의 손바닥 잎과 긴 수술이 퍼지는 분홍 꽃
jatropha_cathartica|자트로파 카타르티카|C8B49F|D37665|둥근 저장 뿌리 위 짧은 줄기와 깊게 갈라진 잎·작은 붉은 꽃송이
brachychiton_rupestris|브라키키톤 루페스트리스|BFA78B|7C9F6F|크게 부푼 병 모양 주간과 위쪽에서 갈라지는 가는 가지·좁은 잎
uncarina_grandidieri|운카리나 그란디디에리|C0AB8B|DFBF61|굵은 기부 위 넓고 얕게 갈라진 잎과 노란 깔때기 꽃
bursera_fagaroides|부르세라 파가로이데스|C6B89D|82996B|짧고 굽은 두꺼운 몸통·얇게 벗겨지는 껍질과 작은 깃꼴 잎
operculicarya_decaryi|오페르쿨리카리아 데카리|9F9987|699265|울퉁불퉁한 넓은 기부에서 뻗는 지그재그 가지와 아주 작은 겹잎
sesamothamnus_lugardii|세사모탐누스 루가르디|C4B77D|E3D5B8|기부가 굵은 여러 줄기와 가시가 있는 잔가지·길게 굽은 연한 꽃
moringa_ovalifolia|모링가 오발리폴리아|D0C9B3|7FA58A|은회색의 굵은 몸통과 아래로 늘어지는 두 번 갈라진 겹잎
didierea_madagascariensis|디디에레아 마다가스카리엔시스|A5AA99|839E76|두꺼운 직립 줄기에 모인 긴 가시 묶음과 그 사이의 좁은 잎
alluaudia_procera|알루아우디아 프로케라|B8BFA9|8AB07C|마디마다 둥근 잎 쌍과 짧은 가시가 교대로 달린 여러 곧은 줄기
fouquieria_columnaris|푸키에리아 콜룸나리스|D0B994|7B9467|기부가 넓고 끝으로 가늘어지는 높은 원뿔 줄기와 짧은 수평 잔가지
othonna_herrei|오톤나 헤레이|AD9D87|A0B7A0|잎자국이 혹처럼 솟은 짧고 굵은 가지 끝의 주걱형 잎과 노란 꽃
mestoklema_tuberosum|메스토클레마 투베로숨|C8AC87|97A48C|여러 덩이뿌리와 그 위의 잘게 갈라진 목질 줄기·가는 다육질 잎
pyrenacantha_malvifolia|피레나칸타 말비폴리아|B4A081|7EA178|크고 불규칙한 저장 몸체 위에서 꼬이는 덩굴과 넓게 갈라진 잎
pterodiscus_speciosus|프테로디스쿠스 스페키오수스|B9A084|BB7FA5|배 모양 저장 뿌리와 짧은 줄기·홈이 있는 잎·붉은 보라색 나팔 꽃
'''
DATA={}
for row in ROWS.strip().splitlines():
    k,n,a,s,f=row.split('|');assert k not in DATA;DATA[k]=(n,a,s,f)
SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_botanical_b10_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
FEATURES=MappingProxyType({k:v[3] for k,v in DATA.items()})
SUBJECT_THEMES=MappingProxyType({k:'storage_bodied_plants' for k in DATA})
EVENT_KINDS={}
SOURCE_INFO={k:{'kind':'authored_botanical_storage_structure','topic_fit':v[3],'source':'47차 자체 제작 수분 저장 식물 메시','license':'프로젝트 라이선스','scientific_name':k.replace('_',' ').capitalize(),'references':['https://api.gbif.org/v1/species/match?name='+k.replace('_','%20')+'&strict=true','https://pza.sanbi.org/dioscorea-elephantipes','https://pza.sanbi.org/bowiea-volubilis','https://pza.sanbi.org/moringa-ovalifolia','https://biodiversityadvisor.sanbi.org/search/detail/f915f6af-21ed-487f-86a0-ff8b4f1f7f0a'],'visual_convention':'식별 구조를 강조한 픽셀 모형입니다. 땅속 저장기관은 비교를 위해 노출합니다. 서로 다른 생장 시기의 잎·꽃을 함께 설명할 수 있으며 실제 크기 비율이나 현지 3월의 개화 상태를 뜻하지 않습니다.'} for k,v in DATA.items()}

GREEN=C('#6E976B');DARK=C('#456F55');WOOD=C('#877057');WHITE=C('#E1DCCF');PINK=C('#D57E9F');YELLOW=C('#D9BF65')
def stem(b,points,r=1,c=GREEN):b.tube(points,r,c)
def leaf(b,p,w=5,l=12,a=0,c=GREEN,curl=2):b.blade(p,a,w,l,c,curl)
def roundleaf(b,p,r,c=GREEN):
    b.ball(p,(r,r*.86,.8),c)
    for t in np.linspace(0,math.tau,7)[:-1]:b.tube([p,(p[0]+r*.8*math.cos(t),p[1]+r*.72*math.sin(t),p[2]+1)],.15,DARK)
def lobes(b,p,r=9,n=5,c=GREEN):
    for j in range(n):leaf(b,p,r*.22,r,(j-(n-1)/2)*.5,c,1)
def feather(b,p,l=20,c=GREEN):
    x,y,z=p;stem(b,[(x,y,z),(x+l*.7,y+l*.4,z)],.4,WOOD)
    for j in range(1,6):
        q=(x+l*.12*j,y+l*.07*j,z)
        leaf(b,q,l*.1,l*.26,-.8,c,1);leaf(b,q,l*.1,l*.26,-2,c,1)
def blossom(b,p,c=PINK,r=6,n=5):b.flower(p,n,r*.35,r,c,1,eye=True)
def fan(b,p,count=5,w=3,l=14,c=GREEN):
    for j in range(count):leaf(b,p,w,l,(j-(count-1)/2)*.42,c,2)
def bark(b,p,rx,ry,rz,n=20,c=WOOD):
    for j in range(n):
        t=j*2.4;v=(j+.5)/n;h=1-2*v;s=math.sqrt(max(0,1-h*h));b.ball((p[0]+rx*s*math.cos(t),p[1]+ry*h,p[2]+rz*s*math.sin(t)),(1.5,2,1.1),c)
def vines(b,start,paths):
    for points in paths:stem(b,[start,*points],.8,WOOD)

def geometry(spec,color,base_parts=None):
    n,a,s,f=DATA[spec.key];A=C('#'+a);S=C('#'+s);b=_Builder(A);k=spec.key
    if k=='dioscorea_elephantipes':
        b.ball((0,-14,0),(25,17,22),WOOD)
        for row in range(5):
            low=-1.35+row*.53;high=low+.49
            for j in range(11):
                start=j*math.tau/11+row*.22+.025;end=start+math.tau/11-.05
                def pt(t,f,raised=1):return (25*raised*math.cos(f)*math.cos(t),-14+17*raised*math.sin(f),22*raised*math.cos(f)*math.sin(t))
                center=pt((start+end)/2,(low+high)/2,1.025)
                outline=[pt(start,low),pt(end,low),pt(end,high),pt(start,high)]
                b.mesh([center,*outline],[0,1,2,0,2,3,0,3,4,0,4,1],A)
        stem(b,[(0,2,0),(2,15,0),(-4,26,0),(7,34,0)],.8,WOOD)
        for p,r in (((-5,18,1),5),((8,29,1),6)):
            pts=[(p[0],p[1],p[2]+1)]
            for t in np.linspace(0,math.tau,25)[:-1]:pts.append((p[0]+r*math.sin(t)**3,p[1]+r*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17,p[2]))
            ix=[]
            for j in range(24):ix.extend((0,j+1,(j+1)%24+1))
            b.mesh(pts,ix,S)

    elif k=='bowiea_volubilis':
        b.ball((0,-18,0),(19,16,19),A)
        for y in (-27,-22,-17,-12):b.ring((0,y,0),18*math.sqrt(max(.1,1-((y+18)/17)**2)),.5,WHITE)
        for side in (-1,1):
            points=[(0,-3,0),(side*4,9,0),(side*14,21,0),(side*22,30,0)];stem(b,points,.7,S)
            for j,p in enumerate(points[1:]):stem(b,[p,(p[0]+side*13,p[1]+6,3),(p[0]+side*17,p[1]+13,1)],.45,S)
        stem(b,[(0,-3,0),(2,16,-5),(-5,33,-3)],.7,S)
    elif k=='cyphostemma_juttae':
        b.profile([(0,-29),(13,-29),(15,-14),(9,9),(5,16),(0,16)],color=A)
        for x,y in ((-16,17),(13,25),(3,35)):
            stem(b,[(0,7,0),(x*.6,y-9,0),(x,y,0)],3,A)
            for q in (-1,0,1):leaf(b,(x,y,0),5,14,q*.9,S,3)
        for y in range(-21,10,7):b.box((10,y,5),(7,4,.7),WHITE,angle=.2)
    elif k=='pachypodium_lamerei':
        b.profile([(0,-34),(9,-34),(11,-24),(7,26),(0,29)],color=A)
        for y in range(-26,25,6):
            for j in range(6):
                t=j*math.tau/6+y*.09;p=(8*math.cos(t),y,8*math.sin(t))
                for delta,height in ((0,5),(-.14,1.5),(.14,1.5)):stem(b,[p,(13*math.cos(t+delta),y+height,13*math.sin(t+delta))],.55,WHITE)
        for j in range(10):
            q=_Builder(S);leaf(q,(0,0,0),2.8,28,0,S,5);place(b,q,(0,25,0),(1.12,j*math.tau/10,0))
    elif k=='adenium_obesum':
        b.ball((0,-18,0),(20,15,14),A)
        for side in (-1,1):stem(b,[(side*10,-23,0),(side*17,-31,4)],4,A)
        for x,y,z in ((-17,16,0),(15,22,1),(0,28,-3)):
            stem(b,[(0,-9,0),(x*.5,3,z),(x,y,z)],4,A);fan(b,(x,y,z),3,3,10,GREEN);blossom(b,(x,y+6,z+4),S,8)
    elif k=='fockea_edulis':
        b.ball((-6,-19,0),(14,17,13),A);b.ball((9,-22,1),(10,13,11),A)
        for j in (-1,1):
            pts=[(0,-3,0),(j*9,9,1),(j*16,22,0),(j*9,34,-1)];stem(b,pts,1,WOOD)
            for x,y,z in pts[1:]:leaf(b,(x,y,z),3,8,-.9,S);leaf(b,(x,y,z),3,8,.9,S)
    elif k=='stephania_pierrei':
        b.ball((0,-19,0),(25,17,22),A);bark(b,(0,-19,0),25,17,22,25,WOOD)
        stem(b,[(0,-2,0),(1,12,0),(-2,28,0)],1.2,GREEN)
        for x,y,z,r in ((-16,19,1,10),(14,26,3,12),(-3,39,0,10)):
            stem(b,[(0,y-5,0),(x,y,z)],.7,GREEN);roundleaf(b,(x,y,z),r,S)
    elif k=='tylecodon_paniculatus':
        b.profile([(0,-30),(12,-30),(14,-15),(8,4),(0,8)],color=A)
        for x,y,z in ((-18,18,0),(15,13,3),(2,27,-2)):
            stem(b,[(0,-4,0),(x*.7,y-8,z),(x,y,z)],4,A);fan(b,(x,y,z),4,4,10,S)
        stem(b,[(2,25,-2),(7,43,-2)],1,PINK)
        for x in (3,9,14):b.ball((x,42,0),(1.6,4,1.6),PINK)
        for y in (-23,-14,-5):b.box((10,y,4),(5,5,.5),WHITE,angle=.3)
    elif k=='brighamia_insignis':
        b.profile([(0,-32),(9,-32),(14,-20),(12,3),(8,23),(0,23)],color=A)
        for j in range(9):
            q=_Builder(S);leaf(q,(0,0,0),10,31,0,S,4);place(b,q,(0,21,0),(1.23,j*math.tau/9,0))
        for x in (-9,7):stem(b,[(0,19,3),(x,27,12)],.7,GREEN);b.tube([(x,27,12),(x,34,19)],1.4,YELLOW);blossom(b,(x,35,20),YELLOW,4)
    elif k=='dorstenia_gigas':
        b.profile([(0,-31),(17,-31),(19,-16),(12,1),(8,15),(0,16)],color=A)
        for x,y,z in ((-19,21,0),(17,27,-1),(3,37,1)):
            stem(b,[(0,2,0),(x*.7,y-8,z),(x,y,z)],5,A);fan(b,(x,y,z),4,3.5,12,S)
        for y in (-23,-14,-5,4):b.ring((0,y,0),15-(y+23)*.15,.3,WOOD)
    elif k=='adenia_globosa':
        b.ball((0,-17,0),(26,21,23),A)
        for x,y,z in ((-25,18,0),(-13,35,-2),(11,39,1),(28,16,2)):
            stem(b,[(0,1,0),(x*.55,y*.55,z),(x,y,z)],1.7,S)
            for q in (.4,.7):stem(b,[(x*q,y*q,z),(x*q+5,y*q+5,z+2)],.7,S)
    elif k=='gerrardanthus_macrorhizus':
        b.ball((0,-20,0),(31,13,23),A);bark(b,(0,-20,0),30,13,22,25,WOOD)
        for x,y,z in ((-25,15,0),(18,29,2),(4,40,-3)):
            stem(b,[(0,-6,0),(x*.6,7,z),(x,y,z)],.9,WOOD);lobes(b,(x,y,z),10,5,S)
    elif k=='sinningia_leucotricha':
        b.ball((0,-23,0),(22,12,18),A);stem(b,[(0,-12,0),(0,7,0)],2.5,WOOD)
        for ang in (-1.3,-.5,.5,1.3):leaf(b,(0,4,0),9,24,ang,S,4)
        for x in (-6,0,7):stem(b,[(0,6,0),(x,29,2)],.9,GREEN);b.tube([(x,29,2),(x+2,36,9)],1.8,PINK)
    elif k=='ibervillea_sonorae':
        b.ball((0,-19,0),(24,22,22),A)
        for y in (-29,-20,-11):b.ring((0,y,0),22*math.sqrt(max(.2,1-((y+19)/23)**2)),.4,WOOD)
        stem(b,[(0,3,0),(-6,15,0),(7,24,0),(24,29,0)],.8,GREEN)
        for x,y in ((-6,15),(7,24),(24,29)):lobes(b,(x,y,1),9,5,S)
    elif k=='pachycormus_discolor':
        b.profile([(0,-28),(19,-28),(21,-13),(10,3),(0,5)],color=A)
        for x,y,z in ((-24,20,0),(18,28,-3),(3,32,2)):
            stem(b,[(0,-3,0),(x*.5,10,z),(x,y,z)],3.5,A);stem(b,[(x,y,z),(x+7,y+7,z)],.9,PINK);feather(b,(x,y,z),13,S)
        for j in range(7):b.box((9,-22+j*4,11),(5,3,.6),WHITE,angle=.3)
    elif k=='raphionacme_flanaganii':
        b.profile([(0,-39),(4,-37),(12,-19),(9,-1),(3,8),(0,8)],color=A)
        stem(b,[(0,8,0),(-3,22,0),(0,35,0)],.9,GREEN)
        for x,y in ((-3,16),(0,27)):
            leaf(b,(x,y,0),3,12,-1,S);leaf(b,(x,y,0),3,12,1,S)
        for x in (-6,2,8):blossom(b,(x,37,0),C('#B9A1CC'),4)
    elif k=='pseudobombax_ellipticum':
        b.profile([(0,-29),(17,-29),(19,-18),(10,2),(5,13),(0,13)],color=A)
        for x,y in ((-21,25),(20,22),(0,36)):
            stem(b,[(0,1,0),(x*.6,y-10,0),(x,y,0)],3.5,A);lobes(b,(x,y,0),13,5,GREEN)
        for t in np.linspace(0,math.tau,32)[:-1]:stem(b,[(14,25,5),(14+12*math.cos(t),25+12*math.sin(t),8)],.3,S)
    elif k=='jatropha_cathartica':
        b.ball((0,-22,0),(21,17,20),A)
        for side in (-1,1):stem(b,[(0,-5,0),(side*7,9,0),(side*18,18,0)],2,WOOD);lobes(b,(side*18,18,1),15,7,GREEN)
        stem(b,[(0,-5,0),(0,30,-1)],1.4,GREEN)
        for x,y in ((-6,32),(1,37),(7,31)):blossom(b,(x,y,1),S,5)
    elif k=='brachychiton_rupestris':
        b.profile([(0,-38),(10,-38),(15,-30),(17,-13),(13,10),(5,23),(0,23)],color=A)
        for x,y,z in ((-17,32,0),(15,29,1),(1,41,-3)):
            stem(b,[(0,18,0),(x,y,z)],2,WOOD);fan(b,(x,y,z),4,1.8,15,S)
    elif k=='uncarina_grandidieri':
        b.ball((0,-22,0),(17,16,14),A);stem(b,[(0,-16,0),(0,9,0)],6,A)
        for x,y in ((-19,13),(17,21),(0,32)):
            stem(b,[(0,4,0),(x,y,0)],2.6,A);lobes(b,(x,y,0),15,3,GREEN)
        for x,y in ((-14,22),(13,31)):blossom(b,(x,y,5),S,8);b.ball((x,y,6),(2,2,1),C('#85623F'))
    elif k=='bursera_fagaroides':
        b.ball((-4,-19,0),(20,16,13),A);stem(b,[(-4,-12,0),(8,4,0),(-4,19,0),(-16,27,0)],5,A)
        for x,y,z in ((-21,25,0),(7,30,1),(19,17,-1)):
            stem(b,[(0,4,0),(x,y,z)],2,WOOD);feather(b,(x-5,y,z),15,S)
        for j in range(8):b.box((8,-23+j*4,8),(5,3,.5),WHITE,angle=-.4)
    elif k=='operculicarya_decaryi':
        b.ball((0,-22,0),(24,14,18),A);bark(b,(0,-22,0),24,14,18,30,WOOD)
        for side in (-1,1):
            pts=[(0,-8,0),(side*8,6,0),(side*18,10,1),(side*13,25,0),(side*26,31,0)];stem(b,pts,2.4,A)
            for p in pts[1:]:feather(b,p,10,S)
    elif k=='sesamothamnus_lugardii':
        for x,tilt in ((-10,-.18),(9,.15)):
            q=_Builder(A);q.profile([(0,-25),(9,-25),(11,-9),(4,17),(0,17)],color=A);place(b,q,(x,0,0),(0,0,tilt))
        for x,y in ((-24,29),(3,35),(25,24)):
            stem(b,[(0,8,0),(x,y,0)],2,A);fan(b,(x,y,0),3,3,8,GREEN);stem(b,[(x,y,0),(x+7,y+2,5),(x+9,y+10,8)],1,S);blossom(b,(x+9,y+10,8),S,4)
    elif k=='moringa_ovalifolia':
        b.profile([(0,-34),(13,-34),(18,-19),(12,7),(5,22),(0,22)],color=A)
        for x,y,z in ((-24,20,0),(23,25,1),(-3,38,-1)):
            stem(b,[(0,12,0),(x,y,z)],3,A)
            for j in range(3):feather(b,(x+j*3,y-j*5,z),12,S)
    elif k=='didierea_madagascariensis':
        b.profile([(0,-38),(9,-38),(10,-17),(7,15),(3,35),(0,35)],color=A)
        for y in range(-30,30,7):
            for j in range(6):
                t=j*math.tau/6+y*.05;p=(8*math.cos(t),y,8*math.sin(t))
                for delta,height in ((-.13,-1),(-.04,2),(.06,4),(.15,1)):stem(b,[p,(17*math.cos(t+delta),y+height,17*math.sin(t+delta))],.45,WHITE)
                if j%2==0:leaf(b,p,1.5,12,-t,S,1)
    elif k=='alluaudia_procera':
        for x,z,h in ((-13,0,19),(3,-2,36),(16,1,28)):
            stem(b,[(x,-33,z),(x-2,-6,z),(x,h,z)],3.8,A)
            for y in range(-23,h,6):
                for side in (-1,1):b.ball((x+side*5,y,z),(3,4.5,1.3),S);stem(b,[(x,y+3,z),(x+side*8,y+5,z)],.4,WHITE)
    elif k=='fouquieria_columnaris':
        b.profile([(0,-43),(12,-43),(13,-30),(8,0),(4,29),(1,44),(0,44)],color=A)
        for y in range(-30,35,5):
            r=12-(y+30)*.12
            for j in range(5):
                t=j*math.tau/5+y*.09;stem(b,[(r*math.cos(t),y,r*math.sin(t)),((r+7)*math.cos(t),y+1,(r+7)*math.sin(t))],.6,WOOD)
                b.ball(((r+5)*math.cos(t),y+2,(r+5)*math.sin(t)),(1.5,2,1),S)
    elif k=='othonna_herrei':
        for x,y,z in ((-9,0,0),(12,7,1),(0,23,-1)):
            stem(b,[(0,-29,0),(x,y,z)],5,A)
            for j in range(8):t=j*2.4;b.ball((x+5*math.cos(t),y-j*3,z+5*math.sin(t)),(2.4,2,2),WOOD)
            fan(b,(x,y,z),5,3,12,S)
        stem(b,[(1,23,-1),(10,42,0)],.6,GREEN);blossom(b,(10,42,0),YELLOW,5,n=9)
    elif k=='mestoklema_tuberosum':
        for x,y,z in ((-14,-27,0),(0,-24,3),(13,-28,-2)):b.ball((x,y,z),(8,13,7),A)
        for x,y,z in ((-24,19,0),(-8,30,-2),(11,33,2),(26,16,0)):
            stem(b,[(0,-14,0),(x*.4,5,z),(x,y,z)],1.7,WOOD)
            for j in (-1,0,1):leaf(b,(x,y,z),1.2,11,j*.8,S,1)
    elif k=='pyrenacantha_malvifolia':
        b.ball((-6,-21,0),(24,16,20),A);b.ball((16,-17,0),(15,15,17),A);bark(b,(0,-20,0),28,15,19,30,WOOD)
        stem(b,[(0,-3,0),(-10,9,0),(-4,24,1),(15,36,0)],1,GREEN)
        for x,y,z in ((-14,10,1),(-4,24,1),(15,36,0)):lobes(b,(x,y,z),13,5,S)
    elif k=='pterodiscus_speciosus':
        b.profile([(0,-34),(4,-32),(13,-20),(11,-6),(3,3),(0,3)],color=A);stem(b,[(0,3,0),(0,22,0)],2,GREEN)
        for x,y in ((-2,6),(1,14)):
            for side in (-1,1):q=_Builder(GREEN);q.blade((0,0,0),side*.9,3,17,GREEN,1,3);place(b,q,(x,y,0))
        for x,y in ((-9,24),(9,31)):
            stem(b,[(0,19,0),(x,y,7)],1,S);blossom(b,(x,y,9),S,9);b.ball((x,y,10),(2,2,1),C('#73384B'))
    else:raise KeyError(k)
    parts=b.finish(.16);xyz=np.concatenate([v[:,:3] for (v,_),*rest in parts]);center=(xyz.min(0)+xyz.max(0))/2;scale=69/max(xyz.max(0)-xyz.min(0));result=[]
    for (v,ix),co,m,r in parts:
        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),co,m,r))
    return result
