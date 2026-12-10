"""Thirty marine annelids: individually composed bodies, crowns and tubes."""
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_botanical_b02_46 import _Builder
from decade_botanical_b06_46 import C,place

ROWS='''
eunice_aphroditois|유니케 아프로디토이스|633951|C4A96C|다섯 머리 더듬이와 턱·길고 굽은 몸
aphrodita_aculeata|아프로디타 아쿨레아타|A07C48|79A6C0|납작한 타원 몸과 황금빛 털·무지갯빛 강모
alitta_virens|알리타 비렌스|438B82|91BAC6|청록색 긴 마디 몸·양옆의 다리 같은 돌기
poeobius_meseres|포에오비우스 메세레스|BAD2CE|CE8E59|마디가 두드러지지 않는 젤라틴 몸과 내부 소화관
swima_bombiviridis|스위마 봄비비리디스|AABED0|7CC775|머리 뒤 여덟 녹색 주머니와 긴 측면 강모
tomopteris_helgolandica|토몹테리스 헬골란디카|79B6D3|CAE0E5|투명한 긴 몸·넓은 헤엄 돌기·가늘어진 꼬리
chaetopterus_pugaporcinus|카이토프테루스 푸가포르키누스|D9A0B0|A675B3|둥근 두 덩이처럼 부푼 분홍색 부유 몸
lagis_koreni|라기스 코레니|C5AC7F|C78B66|모래 알갱이의 굽은 원뿔 관·황금빛 머리 빗
lanice_conchilega|라니케 콘킬레가|A89776|D8C7A4|모래 관 입구의 불규칙한 술과 긴 먹이 촉수
sabellaria_alveolata|사벨라리아 알베올라타|AB855E|D6B475|벌집처럼 밀집한 모래 관과 작은 머리 뚜껑
owenia_fusiformis|오웨니아 푸시포르미스|B8B0A0|A36F7A|모래 관 위의 짧고 갈라진 엽상 촉수
arenicola_marina|아레니콜라 마리나|A96E63|B83E49|굵은 앞몸·중간의 가지 아가미·매끈한 꼬리
alvinella_pompejana|알비넬라 폼페야나|9C9B97|B75D47|종이 같은 관·등의 가는 털·붉은 머리 아가미
glycera_dibranchiata|글리케라 디브랑키아타|BD676D|553D47|붉고 길쭉한 몸·돌출한 주둥이와 네 턱
nephtys_hombergii|네프티스 홈베르기|D5BA9E|C88A7B|두툼한 사각 마디와 양옆의 노 모양 돌기
harmothoe_imbricata|하르모토에 임브리카타|8C799D|CEC4D1|열다섯 쌍의 겹친 등 비늘과 흰 강모
lepidonotus_squamatus|레피도노투스 스콰마투스|B17F55|DBBF87|열두 쌍의 거친 등 비늘과 짧고 넓은 몸
euphrosine_foliosa|유프로시네 폴리오사|C85A52|E4DFCC|짧은 붉은 몸 전체에 달린 빽빽한 흰 털 다발
amphinome_rostrata|암피노메 로스트라타|547B9E|DEE4DC|긴 청색 몸과 양옆의 밝은 강모 띠
hermodice_carunculata|헤르모디케 카룬쿨라타|BE655B|ECE0D4|붉은 마디·흰 강모·붉게 갈라진 등 아가미
sabella_spallanzanii|사벨라 스팔란차니|C5A475|A47168|가느다란 관 위 나선으로 펼쳐진 깃털 관
bispira_brunnea|비스피라 브룬네아|8D665A|C9B595|두 갈래로 나뉜 갈색 깃털 관과 띠무늬
branchiomma_bombyx|브란키옴마 봄빅스|9C7D62|D5BD86|띠 있는 깃털 관과 촉수 가장자리의 눈점
spirobranchus_giganteus|스피로브란쿠스 기간테우스|688ABD|C4D0E5|같은 색 두 원뿔 나선형 깃털 관
serpula_vermicularis|세르풀라 베르미쿨라리스|DBCBB9|C75A64|굽은 석회관·붉은 말굽 모양 관·깔때기 뚜껑
hydroides_elegans|히드로이데스 엘레간스|DBD5BC|9F8CA5|가느다란 흰 관·작은 관·가시 고리 뚜껑
spirorbis_spirorbis|스피로르비스 스피로르비스|E3D9C7|C46658|납작하게 감긴 흰 석회관과 작은 붉은 관
ditrupa_arietina|디트루파 아리에티나|E4D4AD|C98782|자유로운 상아 송곳니 모양 관·작은 깃털 관
phragmatopoma_californica|프라그마토포마 칼리포르니카|A08E72|96749D|거친 모래 관 군락과 보라색 머리 관
riftia_pachyptila|리프티아 파키프틸라|E2D4C3|BF4D59|키 큰 흰 관 끝의 붉은 아가미 깃
'''
DATA={r.split('|')[0]:r.split('|')[1:] for r in ROWS.strip().splitlines()}
SUBJECTS={k:ObjectSpec(k,v[0],'특집','decade_nature_b07_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()}
COLORS={k:s.color for k,s in SUBJECTS.items()}
FEATURES={k:v[3] for k,v in DATA.items()}
SUBJECT_THEMES={k:'marine_annelids' for k in DATA}
EVENT_KINDS={}
SOURCE_INFO={k:{'kind':'authored_marine_annelid','scientific_name':k.replace('_',' ').capitalize(),'topic_fit':v[3],
 'source':'47차 자체 제작 바다 환형동물 메시','license':'프로젝트 라이선스',
 'references':['https://australian.museum/learn/animals/worms/polychaetes/','https://seanet.stanford.edu/Polychaeta','https://www.mbari.org/animal/balloon-worm/','https://www.mbari.org/animal/bomber-worm/','https://www.mbari.org/animal/pompeii-worm/'],
 'visual_convention':'구조를 강조한 픽셀 모형이며 실제 크기 비교가 아닙니다. 반투명 종은 내부 관을 보이는 설명용 열린 윤곽으로 표현합니다. 한국어 이름은 학명 음역입니다.'} for k,v in DATA.items()}
IVORY=C('E9DFCC');DARK=C('463D4D');GOLD=C('C8AA58');RED=C('C25859')

def vec(p):return np.array(p,dtype=float)

def aligned(b,p,d,length,width,color,depth=None):
    """Orient a long-Y ellipsoid along a true three-dimensional tangent."""
    from calendar_renderer import rotation
    d=vec(d);d/=max(1e-9,np.linalg.norm(d));axis=np.cross((0,1,0),d)
    dot=float(np.clip(d[1],-1,1));mat=rotation(axis/np.linalg.norm(axis),math.acos(dot)) if np.linalg.norm(axis)>1e-8 else (rotation((1,0,0),math.pi) if dot<0 else np.eye(3))
    q=_Builder(color);q.ball((0,0,0),(width,length,width if depth is None else depth),color)
    for (v,ix),c,m,r in q.parts:
        v=v.copy();v[:,:3]=v[:,:3]@mat.T+vec(p);v[:,3:]=v[:,3:]@mat.T;b.parts.append(((v,ix),c,m,r))

def curve(n=28,length=64,bend=11,z=5):
    return [vec((bend*math.sin(t*math.tau*.8),length*(t-.5),z*math.sin(t*math.pi*1.5))) for t in np.linspace(0,1,n)]

def worm(b,points,r,color,side,bristles=0,paddles=0,scales=0):
    for j,p in enumerate(points):
        t=j/(len(points)-1);w=r*(.45+.55*math.sin(math.pi*(.12+.8*t)))
        direction=points[min(j+1,len(points)-1)]-points[max(0,j-1)]
        aligned(b,p,direction,np.linalg.norm(direction)*.33,w,color,w*.7)
        for sign in (-1,1):
            q=p+vec((sign*w,0,0))
            if paddles:aligned(b,q+vec((sign*paddles*.5,0,0)),(sign,0,.3),paddles,w*.5,side,w*.28)
            for a in range(bristles):
                b.tube([q,q+vec((sign*(5+a*.7),a-1,1+a*.3))],.28,side)
        if scales:
            for sign in (-1,1):b.ball(p+vec((sign*w*.48,0,w*.65)),(w*.9,w*.95,.9),side)
    return points[-1]

def shell(b,points,radii,color):
    """Open-ended shell, with separate inside walls and annular lips."""
    rings=[]
    for j,p in enumerate(points):
        tangent=vec(points[min(j+1,len(points)-1)])-vec(points[max(0,j-1)]);tangent/=np.linalg.norm(tangent)
        u=np.cross(tangent,(0,0,1))
        if np.linalg.norm(u)<1e-6:u=np.cross(tangent,(1,0,0))
        u/=np.linalg.norm(u);v=np.cross(tangent,u)
        rings.append([(vec(p)+radius*(math.cos(a)*u+math.sin(a)*v)).tolist() for radius in (radii[j],radii[j]*.76) for a in np.linspace(0,math.tau,13)[:-1]])
    verts=sum(rings,[]);ix=[]
    for j in range(len(points)-1):
        for inner in (0,12):
            for a in range(12):
                x=j*24+inner+a;y=j*24+inner+(a+1)%12
                ix.extend((x,y,x+24,y,y+24,x+24) if inner==0 else (x,x+24,y,y,x+24,y+24))
    for j in (0,len(points)-1):
        for a in range(12):
            x=j*24+a;y=j*24+(a+1)%12;ix.extend((x,x+12,y,y,x+12,y+12))
    b.mesh(verts,ix,color)

def grit(b,points,radii,color,count=100):
    for j in range(count):
        f=(j*.61803398875)%1;u=f*(len(points)-1);i=min(int(u),len(points)-2);p=vec(points[i])*(1-u+i)+vec(points[i+1])*(u-i)
        radius=radii[i];a=j*2.39996
        b.ball(p+vec((radius*math.cos(a),0,radius*math.sin(a))),(1.1,.8,.9),tuple(min(1,x*(.7+.3*(j%4))) for x in color))

def fan(b,p,n,r,height,color,band=False,eyes=False,split=0):
    p=vec(p)
    for j in range(n):
        a=math.tau*j/n;end=p+vec((r*math.cos(a),height+split*math.sin(a),r*math.sin(a)))
        b.tube([p,(p+end)/2+vec((0,3,0)),end],.4,color)
        for k in (2,4,6,8):
            t=k/10;q=p*(1-t)+end*t;w=(1-t)*3+.5;perp=vec((-math.sin(a),0,math.cos(a)))
            b.tube([q-perp*w,q,q+perp*w],.24,IVORY if band and k==4 else color)
        if eyes:b.ball(end*.94+p*.06,(.7,.7,.7),DARK)

def normalize(b):
    parts=b.finish(.12);xyz=np.concatenate([v[:,:3] for (v,_),*rest in parts]);low=xyz.min(0);high=xyz.max(0);center=(low+high)/2;scale=69/max(high-low)
    return [(((np.column_stack(((v[:,:3]-center)*scale,v[:,3:]))).astype('f4'),ix),c,m,r) for (v,ix),c,m,r in parts]

def geometry(spec,color,base_parts=None):
    k=spec.key;n,a,s,feature=DATA[k];A=C(a);S=C(s);b=_Builder(A)
    if k=='eunice_aphroditois':
        head=worm(b,curve(36,78,13,6),2.9,A,S,2,1.3)
        for j in range(5):b.tube([head,head+vec(((j-2)*2,4,2)),head+vec(((j-2)*3,10,3))],.45,S)
        for sign in (-1,1):b.tube([head,head+vec((sign*3,5,2)),head+vec((sign,7,4))],.8,DARK)
    elif k=='aphrodita_aculeata':
        b.ball((0,0,0),(16,28,10),A)
        for j in range(95):
            t=j*2.39996;y=(j/94-.5)*53;width=15*math.sqrt(max(.05,1-(y/29)**2));p=vec((width*math.cos(t),y,8*math.sin(t)))
            b.tube([p,p+vec((math.cos(t)*7,2,math.sin(t)*5))],.35,GOLD if j%3 else S)
    elif k=='alitta_virens':worm(b,curve(32,76,17,8),3.5,A,S,1,3.4)
    elif k=='poeobius_meseres':
        for a in np.linspace(0,math.tau,9)[:-1]:b.tube([(13*math.cos(a)*math.sin(t),20*math.cos(t),10*math.sin(a)*math.sin(t)) for t in np.linspace(.12,math.pi-.12,17)],.5,A)
        b.tube([(-3,13,0),(-7,5,2),(4,-3,0),(1,-14,0)],2.5,S)
        for sign in (-1,1):b.tube([(sign*3,18,0),(sign*10,25,0),(sign*14,19,1)],.65,A)
    elif k=='swima_bombiviridis':
        head=worm(b,curve(19,48,5,3),2.5,A,IVORY,3,1.4)
        b.tube([(0,-20,3),(1,5,2),(0,20,3)],1.1,C('BA905C'))
        for j in range(4):
            for sign in (-1,1):b.ball(head+vec((sign*(3+j*.5),-j*2.4,3)),(1.8,2.4,1.8),S)
    elif k=='tomopteris_helgolandica':
        pts=curve(20,67,9,6);worm(b,pts,1.8,A,S,0,5)
        b.tube([pts[0],pts[0]+vec((5,-16,2))],.6,A)
        for sign in (-1,1):b.tube([pts[-1],pts[-1]+vec((sign*14,8,1))],.7,S)
    elif k=='chaetopterus_pugaporcinus':
        b.ball((0,-6,0),(20,23,16),A);b.ball((0,15,0),(15,14,13),S)
        for sign in (-1,1):
            b.ball((sign*15,5,5),(7,5,5),A);b.tube([(sign*11,18,3),(sign*20,26,2)],1.5,A)
        for j in range(5):b.tube([(-8+j*4,-23,9),(-8+j*4,-27,8)],.4,S)
    elif k=='lagis_koreni':
        pts=[(0,-30,0),(-3,-12,0),(0,8,1),(7,24,2)];shell(b,pts,[2,5,8,10],A);grit(b,pts,[2,5,8,10],S,130)
        for sign in (-1,1):
            for j in range(7):b.tube([(7+sign*2,25,3),(7+sign*(4+j),31+j*.5,5)],.65,GOLD)
        b.ball((7,25,1),(5,3,5),RED)
    elif k=='lanice_conchilega':
        pts=[(-4,-30,0),(0,-5,0),(1,17,0)];shell(b,pts,[6,6,6],A);grit(b,pts,[6]*3,S,100)
        for j in range(13):
            a=j*math.tau/13;p=vec((1+6*math.cos(a),17,6*math.sin(a)));b.tube([p,p+vec((4*math.cos(a),7+j%3,4*math.sin(a)))],.7,S)
        for j in range(7):b.tube([(1,17,0),(-15+j*5,30+j%3,3),(-22+j*7,25,7)],.35,S)
    elif k=='sabellaria_alveolata':
        for j,(x,z,h) in enumerate([(-12,-6,15),(0,-7,21),(12,-5,18),(-7,6,27),(7,7,24),(0,17,13)]):
            pts=[(x,-24,z),(x,h,z)];shell(b,pts,[5.7,5.7],A);grit(b,pts,[5.7]*2,S,27);b.ball((x,h-1,z),(3,1,3),DARK)
            for a in np.linspace(0,math.tau,9)[:-1]:b.tube([(x,h,z),(x+4*math.cos(a),h+2,z+4*math.sin(a))],.5,GOLD)
    elif k=='owenia_fusiformis':
        pts=[(-6,-30,0),(0,0,0),(4,17,1)];shell(b,pts,[4,4,4],A);grit(b,pts,[4]*3,IVORY,65)
        for j in range(6):
            a=j*math.tau/6;aligned(b,(4+5*math.cos(a),23,5*math.sin(a)),(math.cos(a),1,math.sin(a)),8,2,S,1)
    elif k=='arenicola_marina':
        pts=curve(29,76,12,3);worm(b,pts,4,A,S)
        for j in range(10,21):
            for sign in (-1,1):
                p=pts[j]+vec((sign*3,0,2));b.tube([p,p+vec((sign*5,2,1))],.6,S)
                for t in (2,4):b.tube([p+vec((sign*t,t*.4,0)),p+vec((sign*(t+1),t*.4+3,2))],.35,S)
        b.tube([pts[0],pts[0]+vec((-8,-13,0)),pts[0]+vec((-2,-20,0))],1.5,A)
    elif k=='alvinella_pompejana':
        shell(b,[(0,-29,0),(2,-8,1)], [8,8],C('AF9E8A'));pts=curve(16,44,5,0);head=worm(b,pts,4,A,IVORY,2,1)
        for j in range(14):p=pts[j];b.tube([p+vec((0,0,3)),p+vec((4*math.sin(j),-3,11))],.3,IVORY)
        for j in range(5):b.tube([head,head+vec(((j-2)*2,9+j%2,1)),head+vec(((j-2)*3,13,2))],1,S)
    elif k=='glycera_dibranchiata':
        pts=curve(32,72,18,3);head=worm(b,pts,3.2,A,S,1);b.tube([head,head+vec((0,10,1))],2.7,S)
        for j in range(4):
            a=j*math.tau/4;p=head+vec((2*math.cos(a),10,2*math.sin(a)));b.tube([p,p+vec((math.cos(a)*2,3,math.sin(a)*2)),p+vec((0,5,0))],.7,DARK)
    elif k=='nephtys_hombergii':
        pts=curve(24,67,7,2)
        for j,p in enumerate(pts):b.box(p,(8*(.5+.5*math.sin((j+2)/27*math.pi)),2.7,4.8),A)
        for p in pts[1:-1]:
            for sign in (-1,1):aligned(b,p+vec((sign*6,0,0)),(sign,.2,0),4,1.8,S,.7)
        for sign in (-1,1):b.tube([pts[-1],pts[-1]+vec((sign*4,5,0))],.4,S)
    elif k in ('harmothoe_imbricata','lepidonotus_squamatus'):
        count=15 if k.startswith('harmothoe') else 12;pts=curve(count,57 if count==15 else 45,4,1);worm(b,pts,5 if count==15 else 7,A,IVORY,2)
        for j,p in enumerate(pts):
            for sign in (-1,1):
                q=p+vec((sign*3,1,3));b.ball(q,(4.4,3.5,1.7),S)
                if count==12:
                    for a in range(3):b.ball(q+vec(((a-1)*1.7,0,1.6)),(.5,.7,.4),A)
    elif k in ('euphrosine_foliosa','amphinome_rostrata','hermodice_carunculata'):
        short=k.startswith('euphrosine');pts=curve(16 if short else 27,40 if short else 70,7 if short else 14,3)
        worm(b,pts,6 if short else 4,A,S,4 if short else 3,1.1)
        if k.startswith('hermodice'):
            for p in pts[2:-2]:
                for sign in (-1,1):b.tube([p+vec((sign*2,0,3)),p+vec((sign*3,2,7)),p+vec((sign*5,4,8))],.6,RED)
    elif k=='sabella_spallanzanii':
        shell(b,[(-3,-32,0),(0,-5,0)],[3,4],A)
        b.tube([(0,-6,0),(0,12,0)],1.3,S)
        for j in range(25):
            a=j*math.tau/12;r=8+j*.5;p=(r*math.cos(a),1+j*.85,r*math.sin(a))
            b.tube([(0,-5,0),(r*.5*math.cos(a),j*.6,r*.5*math.sin(a)),p],.5,S)
            fan(b,p,3,3,10,S,True)
    elif k=='bispira_brunnea':
        shell(b,[(0,-32,0),(0,-3,0)],[4,4],A)
        for sign in (-1,1):fan(b,(sign*5,0,0),14,15,24,S,True,split=7*sign)
    elif k=='branchiomma_bombyx':
        shell(b,[(-3,-27,0),(0,-1,0)],[5,5],A);fan(b,(0,0,0),22,24,23,S,True,True)
    elif k=='spirobranchus_giganteus':
        shell(b,[(-12,-20,0),(0,-10,0),(9,-15,0)],[3,4,3],IVORY)
        for sign in (-1,1):
            b.tube([(0,-12,0),(sign*10,-10,0),(sign*14,22,0)],.8,A)
            for j in range(8):
                y=-7+j*4;r=14-j*1.5
                pts=[(sign*14+r*math.cos(t),y+t/math.tau*3,r*math.sin(t)) for t in np.linspace(0,math.tau,19)]
                b.tube(pts,.65,A)
                for index,p in enumerate(pts[:-1]):
                    a=index*math.tau/18;tip=vec(p)+vec((2*math.cos(a),2.8,2*math.sin(a)))
                    b.tube([(sign*14,y,0),p,tip],.35,S)
    elif k=='serpula_vermicularis':
        shell(b,[(-19,-23,0),(-11,-29,2),(0,-15,0),(3,0,0)],[4,5,5,5],A);fan(b,(3,0,0),20,22,24,S,True,split=5)
        b.tube([(3,0,0),(14,24,2)],.8,S);b.profile([(0,0),(1,0),(5,4),(0,3)],pos=(14,24,2),color=S)
    elif k=='hydroides_elegans':
        shell(b,[(-14,-25,0),(-4,-16,0),(-9,-4,0),(0,4,0)],[2.5]*4,A);fan(b,(0,4,0),12,12,15,S)
        b.tube([(0,4,0),(15,22,0)],.6,S)
        for j in range(8):
            a=j*math.tau/8;p=vec((15+4*math.cos(a),22,4*math.sin(a)));b.tube([(15,22,0),p,p+vec((0,5,0))],.5,S)
    elif k=='spirorbis_spirorbis':
        pts=[(r*math.cos(t),r*math.sin(t),0) for t in np.linspace(0,math.tau*2.1,60) for r in [3+1.2*t]];shell(b,pts,[2.3]*len(pts),A)
        p=pts[-1];fan(b,p,11,9,14,S)
    elif k=='ditrupa_arietina':
        pts=[(-13,-30,0),(-5,-16,0),(2,4,0),(15,22,0)];shell(b,pts,[.8,2.3,4,5],A);fan(b,pts[-1],12,8,10,S,True)
    elif k=='phragmatopoma_californica':
        for x,z,h in [(-12,-3,4),(0,-5,17),(12,0,10),(-4,8,0)]:
            pts=[(x,-25,z),(x,h,z)];shell(b,pts,[5,5],A);grit(b,pts,[5,5],IVORY,32);fan(b,(x,h,z),9,7,10,S);b.ball((x,h+2,z),(3,1,3),DARK)
    elif k=='riftia_pachyptila':
        for x,z,h,lean in [(-13,-1,14,-3),(0,3,32,2),(13,0,23,5)]:
            shell(b,[(x,-30,z),(x+lean*.4,0,z),(x+lean,h,z)],[3,3.2,3.5],A)
            for j in range(7):aligned(b,(x+lean+(j-3)*.75,h+7+(3-abs(j-3)),z),(0,1,.13*(j-3)),8,1.1,S,.8)
    else:raise KeyError(k)
    return normalize(b)
