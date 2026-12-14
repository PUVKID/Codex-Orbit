"""Authored cutaway plant tissues and organelles, with illustrative stain colors."""
from types import MappingProxyType
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_botanical_b02_46 import _Builder
from decade_botanical_b06_46 import C,place

ROWS=r'''
plant_epidermal_pavement|표피 포장 세포|D977AC|718EB4|굽이치는 퍼즐 모양 세포벽의 두께와 안쪽의 납작한 세포핵
plant_guard_cell_stoma|공변세포와 기공|58A787|D6B76C|서로 마주 휜 두 공변세포 사이 열린 틈과 주변의 엽록체
plant_trichome|식물 표피 털|86B5C3|D9C4A2|표피 기부 세포 위로 가늘게 뻗어 여러 갈래로 나뉜 털
plant_root_hair_cell|뿌리털 세포|C5A06D|86B9AF|표피 세포 한쪽에서 길게 뻗은 단세포 돌출부와 얇은 세포벽
plant_palisade_mesophyll|책상 조직|6BA769|D1D08A|나란히 서 있는 긴 세포들과 가장자리에 모인 작은 엽록체
plant_spongy_mesophyll|해면 조직|72ADAB|C4A8C8|불규칙한 세포들이 가지처럼 연결되고 그 사이에 남은 큰 공기 틈
plant_collenchyma|후각 조직|B49BCA|D8B478|세포벽의 모서리가 두꺼워진 여러 각기둥 세포의 횡단면
plant_sclerenchyma_fibers|후벽 섬유|CB9B72|85A2B6|가늘고 길며 끝이 뾰족한 두꺼운 벽과 좁은 내부 통로
plant_sclereids|석세포|D5B577|AA809E|두꺼운 벽의 둥근 세포 안 작은 내강과 바깥으로 뻗는 벽공
plant_xylem_vessel|물관 요소|B1819B|D8B66E|끝이 열린 굵은 관과 벽을 따라 감긴 나선형 이차벽
plant_phloem_sieve_companion|체관과 동반 세포|7AA9C4|CFA385|구멍 난 체판으로 이어진 관 옆의 가늘고 핵이 있는 동반 세포
plant_vascular_cambium|관다발 형성층|9E81B7|AFC47C|서로 좁고 납작한 분열 세포가 방사 방향으로 이어진 띠
plant_cork_tissue|코르크 조직|C39668|D9C394|여러 층의 빈 다각형 세포가 어긋나 쌓인 두꺼운 보호 조직
plant_aerenchyma|통기 조직|73B4B0|D6C082|얇은 세포벽 격벽이 넓은 공기 통로를 둘러싼 입체 격자
plant_endodermis_casparian|내피와 카스파리선|BE8DAE|8CB39D|원형으로 모인 내피 세포의 방사벽을 가로지르는 연속된 띠
plant_resin_duct|수지관|CDA75F|86A8BC|큰 중앙 분비 통로를 둘러싼 방사형 분비 세포와 내부 수지
plant_laticifer|유관|7DA9A0|DBC9A4|우윳빛 내용물이 차 있는 길고 가늘게 분지한 분비 관
plant_cystolith|낭상체|91B8C0|D2B880|표피의 큰 세포 안에서 짧은 자루에 매달린 울퉁불퉁한 무기질 덩어리
plant_bulliform_cells|기동 세포|C49BC6|8BAAB9|작은 표피 세포 사이에 부채꼴로 모인 크고 얇은 벽의 세포
plant_lenticel|피목|AB875E|D5B4A0|코르크 표면의 돌출된 타원 구멍과 성긴 충전 세포 사이 틈
plant_chloroplast|엽록체|67A67F|DAC46F|잘라 연 막 안에 여러 층으로 쌓인 그라나와 연결 막
plant_cell_wall|식물 세포벽|7BA6BA|D3B1C6|서로 다른 방향으로 놓인 미세 섬유층과 바깥쪽 중엽의 단면
plant_plasmodesmata|원형질 연락사|C18FAF|84B7AC|이웃한 두 세포벽을 관통하는 가는 통로 안 중심 소관
plant_central_vacuole|중앙 액포|9B82C1|D4B478|안쪽이 크게 빈 막 주머니와 가장자리의 얇은 세포질 층
plant_nucleus|식물 세포핵|C47C9D|8CB3BA|핵공이 있는 이중 막의 절개면과 진한 인·안쪽 염색질
plant_mitochondrion|미토콘드리아|C99168|98B7AC|길쭉한 외막 절개 안에서 여러 번 접혀 들어간 내막의 크리스타
plant_golgi|골지체|7C9DBB|D0A58C|곡면 납작주머니가 쌓이고 양끝에서 작은 소낭이 떨어지는 구조
plant_rough_er|거친면 소포체|A48CBD|D4BB7A|연결된 막 주머니 표면에 작은 리보솜이 붙은 입체 그물
plant_cell_plate_phragmoplast|세포판과 격막형성체|80ABA8|D09BB3|두 세포 영역 사이 중앙에 모이는 소낭과 양쪽 미세소관 배열
plant_shoot_apical_meristem|줄기 정단 분열 조직|85AD74|D4AA79|작은 세포가 층을 이룬 둥근 생장점과 양옆의 어린 잎 원기
'''
DATA={}
for row in ROWS.strip().splitlines():
    key,name,main,secondary,feature=row.split('|');assert key not in DATA
    DATA[key]=(name,main,secondary,feature)
SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_botanical_b09_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
FEATURES=MappingProxyType({k:v[3] for k,v in DATA.items()})
SUBJECT_THEMES=MappingProxyType({k:'plant_microstructure' for k in DATA})
EVENT_KINDS={}
SOURCE_INFO={k:{'kind':'authored_anatomical_interpretation','topic_fit':v[3],
    'source':'47차 자체 제작 식물 미세 구조 메시','license':'프로젝트 라이선스',
    'references':['https://openstax.org/books/biology-2e/pages/30-1-the-plant-body','https://openstax.org/books/biology-2e/pages/30-2-stems','https://openstax.org/books/biology-2e/pages/4-3-eukaryotic-cells','https://mmegias.webs.uvigo.es/1-vegetal/guiada_v_secretor.php?tema=b'],
    'visual_convention':'조직을 구별하기 위한 모형·염색 표현의 색입니다. 모든 식물의 실제 자연색·상대 크기나 전자현미경 사진을 그대로 재현한 것이 아닙니다.'} for k,v in DATA.items()}

def shell(b,p,s,color):
    pts=[];ix=[];nt=35;nf=19
    for j in range(nf):
        f=.025+(math.pi-.05)*j/(nf-1)
        for i in range(nt):
            t=.8*math.pi+1.4*math.pi*i/(nt-1)
            pts.append((p[0]+s[0]*math.sin(f)*math.cos(t),p[1]+s[1]*math.cos(f),p[2]+s[2]*math.sin(f)*math.sin(t)))
    for j in range(nf-1):
        for i in range(nt-1):o=j*nt+i;ix.extend((o,o+1,o+nt,o+1,o+nt+1,o+nt))
    b.mesh(pts,ix,color)

def pipe(b,p,r,h,th,color,sides=32):
    from calendar_renderer import lathe
    b.add(lathe([(r,-h/2),(r,h/2),(r-th,h/2),(r-th,-h/2),(r,-h/2)],sides),p,color)

def rim_box(b,p,s,color):
    x,y,z=p;w,h,d=s;t=min(s)*.12
    b.box((x,y-h/2,z),(w,t,d),color);b.box((x,y,z-d/2),(w,h,t),color)
    b.box((x-w/2,y,z),(t,h,d),color);b.box((x+w/2,y,z),(t,h,d),color)

def cell_outline(b,points,c,r=1.2):b.tube(points,r,c,True)

def cisterna(b,y,width,depth,color):
    xs=np.linspace(-width/2,width/2,25);pts=[];ix=[];n=len(xs)
    for height in (-1.2,1.2):
        for z in (-depth/2,depth/2):pts.extend((x,y+5*(1-(2*x/width)**2)+height,z) for x in xs)
    for j in range(n-1):
        for first,last in ((0,n),(2*n,3*n),(0,2*n),(n,3*n)):
            a=first+j;c=last+j;ix.extend((a,a+1,c,a+1,c+1,c))
    for j in (0,n-1):ix.extend((j,n+j,2*n+j,n+j,3*n+j,2*n+j))
    b.mesh(pts,ix,color)

def geometry(spec,color,base_parts=None):
    k=spec.key;name,aa,ss,feature=DATA[k];a=C(aa);s=C(ss);d=C('65546D');w=C('E2DDC4');g=C('548A69');b=_Builder(a)
    if k=='plant_epidermal_pavement':
        polygon=[(-27,-19),(-12,-25),(-12,-13),(-1,-11),(5,-22),(22,-20),(23,-8),(13,-7),(13,7),(29,9),(25,24),(10,25),(8,14),(-5,16),(-10,28),(-25,21),(-17,10),(-23,2),(-33,1),(-31,-9),(-20,-10),(-19,-18)]
        for z,c in ((-3,s),(3,a)):cell_outline(b,[(x,y,z) for x,y in polygon],c,1.8)
        for x,y in polygon[::3]:b.tube([(x,y,-3),(x,y,3)],.6,a)
        b.ball((0,2,1),(7,9,2),d);b.ball((1,3,3),(2,2,1),s)
    elif k=='plant_guard_cell_stoma':
        for sign in (-1,1):
            pts=[(sign*(8+9*math.sin(t)),24*math.cos(t),0) for t in np.linspace(0,math.pi,27)]
            b.tube(pts,5,a);b.tube([(sign*(8+7*math.sin(t)),21*math.cos(t),4) for t in np.linspace(0,math.pi,25)],1.2,s)
            for t in (.45,.9,1.4,1.9,2.5):b.ball((sign*(8+9*math.sin(t)),24*math.cos(t),5),(2,2,1.5),g)
    elif k=='plant_trichome':
        b.box((0,-29,0),(46,5,31),s);b.ball((0,-24,0),(9,6,9),a)
        b.tube([(0,-23,0),(0,-7,0),(-3,14,0),(-1,36,0)],1.8,a)
        for p,q in (((-2,3,0),(-23,24,2)),((-2,9,0),(22,29,0)),((0,-8,0),(18,4,-7))):b.tube([p,((p[0]+q[0])*.6,(p[1]+q[1])*.5,0),q],1.5,a)
    elif k=='plant_root_hair_cell':
        rim_box(b,(-17,-3,0),(23,38,23),a);b.ball((-18,-9,1),(4,5,3),d)
        b.tube([(-4,4,1),(9,5,1),(22,14,1),(31,29,0),(36,36,-3)],3,s)
        b.tube([(-4,4,3),(9,5,3),(22,14,3),(31,29,2),(36,36,-1)],.7,w)
    elif k=='plant_palisade_mesophyll':
        for j in range(7):
            x=(j%4)*14-22;z=(j//4)*17-8;pipe(b,(x,0,z),5.5,48,1,a)
            for y in (-16,-6,5,15):b.ball((x+3.6,y,z+2),(1.3,2.2,1.2),g)
        b.box((0,27,0),(62,3,38),s)
    elif k=='plant_spongy_mesophyll':
        nodes=[(-26,-17,-2),(-4,-26,3),(23,-17,-5),(-19,9,1),(10,4,5),(25,24,-2),(-10,29,0)]
        for x,y,z in nodes:b.ball((x,y,z),(8,7,6),a);b.ball((x+1,y+1,z+5),(2,2,1),s)
        for first,last in ((0,1),(1,2),(0,3),(3,4),(4,2),(4,5),(5,6),(6,3)):b.tube([nodes[first],nodes[last]],2.8,a)
    elif k=='plant_collenchyma':
        for x,z in ((-15,-12),(10,-12),(-15,13),(10,13)):
            rim_box(b,(x,0,z),(23,43,23),a)
            for dx,dz in ((-10,-10),(-10,10),(10,-10),(10,10)):b.tube([(x+dx,-22,z+dz),(x+dx,22,z+dz)],2.5,s)
    elif k=='plant_sclerenchyma_fibers':
        for j,(x,z,h) in enumerate(((-16,0,58),(0,-7,72),(16,2,62))):
            b.profile([(.4,-h/2),(4,-h*.27),(4,h*.25),(.4,h/2),(.7,h*.24),(1,h*.15),(1,-h*.15),(.4,-h/2)],(x,0,z),a)
            b.tube([(x+2,-h*.28,z+2),(x+2,h*.27,z+2)],.6,s)
    elif k=='plant_sclereids':
        shell(b,(0,0,0),(28,25,23),a);shell(b,(0,0,0),(19,17,15),s);b.ball((0,0,-3),(8,7,6),d)
        for t in np.linspace(0,math.tau,12,endpoint=False):b.tube([(8*math.cos(t),7*math.sin(t),2),(23*math.cos(t),21*math.sin(t),7)],.8,w)
    elif k=='plant_xylem_vessel':
        pipe(b,(0,0,0),17,66,2,a)
        pts=[(18*math.cos(t),-30+60*t/(7*math.tau),18*math.sin(t)) for t in np.linspace(0,7*math.tau,220)]
        b.tube(pts,1.5,s);b.ring((0,-22,0),16,1.2,s)
    elif k=='plant_phloem_sieve_companion':
        pipe(b,(-10,0,0),13,62,1.4,a);b.ring((-10,0,0),12,1.2,s)
        for x in (-17,-10,-3):b.tube([(x,0,-10),(x,0,10)],.65,w)
        for z in (-7,0,7):b.tube([(-20,0,z),(0,0,z)],.65,w)
        shell(b,(15,0,0),(8,26,8),s);b.ball((15,2,2),(4,7,4),d)
        for y in (-15,0,15):b.tube([(3,y,0),(8,y,0)],.8,s)
    elif k=='plant_vascular_cambium':
        for j in range(6):
            for n in range(4):b.box((-24+j*9,-18+n*12,(j%2)*3),(7,10,17),a if n%2 else s)
        for j in range(6):b.ball((-24+j*9,-1,10),(1.5,2,1),d)
    elif k=='plant_cork_tissue':
        for layer in range(3):
            for j in range(7):
                t=j*math.tau/6;rad=0 if j==6 else 19;x=rad*math.cos(t);z=rad*math.sin(t);r=9
                from calendar_renderer import lathe
                b.add(lathe([(r,-4),(r,4),(r-1.6,4),(r-1.6,-4),(r,-4)],6),(x,-10+layer*10,z),a if layer%2 else s)
    elif k=='plant_aerenchyma':
        nodes=[(x,y,z) for x in (-22,0,22) for y in (-20,2,24) for z in (-12,12)]
        for p in nodes:b.ball(p,(2.2,2.2,2.2),s)
        for p in nodes:
            for q in nodes:
                delta=np.abs(np.array(q)-p)
                if sum(delta>0)==1 and 0<sum(delta)<=24 and p<q:
                    mid=(np.array(p)+q)/2;mid[2]+=1.8*math.sin(sum(p)*.3);b.tube([p,tuple(mid),q],1.1,a)
    elif k=='plant_endodermis_casparian':
        for j in range(12):
            t=j*math.tau/12;x=23*math.cos(t);z=23*math.sin(t);b.box((x,0,z),(10,24,10),a,angle=-t)
            b.tube([(x,-11,z),(x,11,z)],1.5,s)
        b.ring((0,0,0),23,1.2,C('B36667'));b.ring((0,0,0),12,1,w)
    elif k=='plant_resin_duct':
        for j in range(10):
            t=j*math.tau/10;x=23*math.cos(t);z=23*math.sin(t);b.ball((x,0,z),(7,21,7),s);b.ball((x,5,z+3),(2,3,2),d)
        pipe(b,(0,0,0),16,43,1.2,a);b.profile([(0,-19),(13,-19),(13,-5),(0,-5)],color=a)
    elif k=='plant_laticifer':
        paths=[[(0,-36,0),(0,-12,0),(-2,10,0),(0,37,0)],[(-1,-7,0),(-18,8,0),(-29,25,0)],[(-2,7,0),(18,15,0),(28,31,1)],[(0,-20,0),(19,-12,6),(30,-1,9)]]
        for pts in paths:b.tube(pts,3.6,a);b.tube([(x,y,z+2.5) for x,y,z in pts],1.3,w)
    elif k=='plant_cystolith':
        rim_box(b,(0,0,0),(58,50,34),a);b.tube([(0,23,0),(0,9,0)],2,s)
        for j in range(37):
            t=j*2.399;u=(j%9)/8-.5;rr=10*math.sqrt(max(.1,1-4*u*u));b.ball((rr*math.cos(t),-4+24*u,rr*math.sin(t)),(4,4,4),w if j%3 else s)
    elif k=='plant_bulliform_cells':
        for j,h in enumerate((18,31,43,31,18)):
            q=_Builder(a);q.profile([(1,-21),(4,-20),(8,-21+h),(6,-17+h),(3,-19),(1,-21)],color=a if j%2 else s)
            place(b,q,(-24+j*12,0,0),(0,0,(2-j)*.16))
        b.box((0,-25,0),(66,4,24),s)
    elif k=='plant_lenticel':
        for side in (-1,1):
            b.box((side*21,-6,0),(19,11,50),a)
            for j in range(4):b.box((side*(16+j*3),1+j*.7,0),(5,4,43-j*5),s)
        for j in range(15):
            t=j*2.4;rr=math.sqrt((j+.5)/15);b.ball((9*rr*math.cos(t),2+(j%3)*3,19*rr*math.sin(t)),(2.5,2,3.5),s)
    elif k=='plant_chloroplast':
        shell(b,(0,0,0),(34,18,24),a)
        for x,z in ((-18,-5),(-3,8),(14,-5)):
            for j in range(5):b.profile([(0,-1),(7,-1),(7,1),(0,1)],(x,-8+j*3,z),g)
        for y in (-5,1,7):b.tube([(-18,y,-5),(-3,y,8),(14,y,-5)],.7,s)
    elif k=='plant_cell_wall':
        for layer in range(4):
            y=-9+layer*6;b.box((0,y,-2),(57,2,37),a if layer%2 else s)
            for j in range(7):
                offset=-24+j*8
                if layer%2:b.tube([(-26,y+2,offset*.55),(26,y+2,offset*.55)],.7,w)
                else:b.tube([(offset,y+2,-18),(offset,y+2,18)],.7,w)
    elif k=='plant_plasmodesmata':
        for x,c in ((-10,a),(10,s)):
            for lo,hi in ((-26,-18),(-10,-4),(4,11),(19,26)):b.box((x,(lo+hi)/2,0),(5,hi-lo,44),c)
        for y,z in ((-14,-10),(0,8),(15,-8)):
            q=_Builder(a);pipe(q,(0,0,0),4,28,1,w);place(b,q,(0,y,z),(0,0,math.pi/2));b.tube([(-24,y,z),(24,y,z)],1,d)
    elif k=='plant_central_vacuole':
        shell(b,(0,0,0),(27,34,20),a);shell(b,(0,0,0),(25,32,18),s)
        b.tube([(-20,-16,8),(-23,0,9),(-16,23,8)],2.5,w);b.ball((-20,11,10),(4,6,3),d)
    elif k=='plant_nucleus':
        shell(b,(0,0,0),(27,27,25),a);shell(b,(0,0,0),(24,24,22),s);b.ball((-3,-1,-2),(9,10,9),d)
        for j in range(6):
            t=j*math.tau/6;b.ring((18*math.cos(t),18*math.sin(t),-19),2.8,.7,w,axis='z')
        b.tube([(-16,-9,3),(-7,15,3),(9,10,2),(16,-13,2),(-8,-16,3)],1.3,a)
    elif k=='plant_mitochondrion':
        shell(b,(0,0,0),(35,16,18),a)
        for j in range(7):
            x=-25+j*8;b.tube([(x,-10,-5),(x,9,-5),(x+3,12,2),(x+5,4,8),(x+5,-9,5)],1.6,s)
    elif k=='plant_golgi':
        for j in range(6):cisterna(b,-17+j*7,54-abs(j-2)*2,24,a if j%2 else s)
        for x,y,z in ((-31,24,0),(31,13,0),(-34,-19,4),(32,-29,0),(28,28,5)):b.ball((x,y,z),(4,4,4),s)
    elif k=='plant_rough_er':
        for j in range(4):
            yy=-20+j*13;cisterna(b,yy,50,27,a)
            for x in (-20,-8,5,19):
                for z in (-8,7):b.ball((x,yy+5*(1-(x/25)**2)+2,z),(1.4,1.4,1.4),d)
            if j<3:b.tube([(23,yy+3,7),(29,yy+9,4),(23,yy+16,7)],2.3,s)
        b.tube([(-27,-20,0),(-31,-7,0),(-27,6,0),(-31,19,0)],2.5,s)
    elif k=='plant_cell_plate_phragmoplast':
        b.box((0,0,-3),(23,2,18),s)
        for j in range(12):
            t=j*math.tau/12;x=25*math.cos(t);z=19*math.sin(t);b.tube([(x,-27,z),(x*.78,-3,z*.78)],.8,a);b.tube([(x,27,z),(x*.78,3,z*.78)],.8,a)
        for j in range(13):t=j*2.399;rr=math.sqrt((j+.5)/13);b.ball((19*rr*math.cos(t),j%2*3,14*rr*math.sin(t)),(2,2,2),s)
    elif k=='plant_shoot_apical_meristem':
        for layer in range(4):
            radius=23-layer*5;n=max(4,12-layer*2)
            for j in range(n):t=j*math.tau/n;b.ball((radius*math.cos(t),-12+layer*8,radius*math.sin(t)),(5,4,5),a if layer%2 else s)
        b.ball((0,19,0),(5,4,5),a)
        for side in (-1,1):
            q=_Builder(g);q.blade((0,0,0),-side*.55,6,31,g,6);place(b,q,(side*22,-17,0),(0,0,-side*.35))
    else:raise KeyError(k)
    parts=b.finish(.16);xyz=np.concatenate([v[:,:3] for (v,_),*rest in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo)
    result=[]
    for (v,ix),co,m,r in parts:
        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),co,m,.58))
    return result
