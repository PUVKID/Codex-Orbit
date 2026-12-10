"""월 단위로 추가하는 자체 제작 입체 소재. 색 변형을 새 소재로 세지 않습니다."""
import math
from types import MappingProxyType
from calendar_catalog import ObjectSpec

FEBRUARY = (
 ('orchid','난초','#BC83CE','넓은 양쪽 꽃잎과 중앙 입술꽃잎'),
 ('iris','아이리스','#7567C8','위로 선 꽃잎과 아래로 처진 세 꽃잎'),
 ('snowdrop','스노드롭','#E5EFE4','굽은 줄기 끝에 아래를 향한 흰 꽃'),
 ('crocus','크로커스','#AD82CE','낮은 컵 모양 꽃과 주황색 암술'),
 ('cyclamen','시클라멘','#DA709F','뒤로 젖혀 올라간 다섯 꽃잎'),
 ('hellebore','헬레보루스','#C3CDA1','넓은 다섯 꽃받침과 촘촘한 수술'),
 ('freesia','프리지어','#E8C948','옆으로 굽은 줄기의 노란 나팔꽃'),
 ('gladiolus','글라디올러스','#E88E9D','긴 꽃대 한쪽에 층층이 핀 꽃'),
 ('delphinium','델피니움','#7795E4','푸른 꽃들이 달린 곧은 꽃대'),
 ('lupine','루피너스','#A886CF','촘촘한 층으로 뾰족해지는 꽃 이삭'),
 ('protea','프로테아','#D48C9D','큰 꽃머리를 감싸는 뾰족한 포엽'),
 ('celosia','맨드라미','#CF4B65','물결처럼 주름진 붉은 볏'),
 ('anthurium','안스리움','#CE5263','심장 모양의 붉은 불염포와 긴 노란 꽃대'),
 ('bokjumeoni','복주머니','#D36787','둥근 비단 주머니와 조임끈'),
 ('yut_sticks','윷','#C9A474','네 개의 반원 나무 막대와 표식'),
 ('bokjori','복조리','#C9AC72','대나무로 엮은 오목한 조리와 손잡이'),
 ('calla','칼라','#E6E4CE','하나로 말린 흰 불염포와 노란 중심'),
 ('passionflower','시계꽃','#AEA4DE','방사형 실 모양 부화관과 십자 중심'),
 ('cornflower','수레국화','#6F9BDE','가장자리가 갈라진 푸른 꽃잎'),
 ('pansy','팬지','#9B77BD','큰 다섯 꽃잎과 짙은 얼굴 무늬'),
 ('snapdragon','금어초','#E2A1BA','벌어진 입 모양 꽃이 달린 꽃대'),
 ('hollyhock','접시꽃','#D480A1','긴 줄기의 크고 납작한 둥근 꽃'),
 ('evening_primrose','달맞이꽃','#E9D05A','둥근 네 꽃잎과 십자 암술'),
 ('crocosmia','크로코스미아','#E78A4F','한쪽으로 휘어진 꽃대의 가는 주황 꽃'),
 ('allium','알리움','#B492CD','긴 줄기 끝의 둥근 작은 별꽃 무리'),
 ('forget_me_not','물망초','#91BEE3','노란 눈이 있는 작은 하늘색 꽃 무리'),
 ('edelweiss','에델바이스','#DFE2D2','솜털처럼 흰 별 모양 포엽과 작은 중심'),
)
MONTH_SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','month46_'+k,c,1,1,24,30,f) for k,n,c,f in FEBRUARY})

def geometry(spec,color):
    import numpy as np
    from calendar_renderer import sphere_mesh,box,lathe,_transformed,rotation
    from fruit_surface import surface_tube
    parts=[];green=(.045,.19,.07);gold=(.68,.43,.04);white=(.83,.85,.76);dark=(.045,.014,.06)
    def add(mesh,pos=(0,0,0),tint=color,rough=.65):
        parts.append((_transformed(mesh,pos),tint,0.,rough))
    def ball(pos,scale,tint=color):add(_transformed(sphere_mesh(1,20,12),scale=scale),pos,tint)
    def line(points,r=.65,tint=green):add(surface_tube(points,r,False,8),tint=tint)
    def petal(center,theta,width,length,tint=color,curl=2.,lean=0.):
        # 닫힌 꽃잎 표면: 앞뒤 두께와 끝의 굽음을 함께 모델링합니다.
        v=[];idx=[];cx,cy,cz=center
        for side in (-1,1):
            for j in range(13):
                t=j/12;spread=math.sin(math.pi*t)**.72
                for i in range(9):
                    u=i/4-1;a=width*spread*u;b=length*t
                    depth=curl*t*t+lean*b+side*.45*spread+.8*u*u*spread
                    x=cx+a*math.cos(theta)-b*math.sin(theta)
                    y=cy+a*math.sin(theta)+b*math.cos(theta)
                    v.append((x,y,cz+depth,0,0,side))
        for s in range(2):
            off=s*117
            for j in range(12):
                for i in range(8):
                    a=off+j*9+i;b=a+9
                    idx.extend((a,b,a+1,a+1,b,b+1) if s else (a+1,b,a,b+1,b,a+1))
        for j in range(12):
            for edge in (0,8):
                a=j*9+edge;b=a+9;idx.extend((a,a+117,b,b,a+117,b+117))
        verts=np.array(v,dtype='f4');indices=np.array(idx,dtype='u4')
        # 실제 표면에서 부드러운 법선을 계산합니다.
        normals=np.zeros((len(v),3),dtype='f4');tri=indices.reshape(-1,3)
        face=np.cross(verts[tri[:,1],:3]-verts[tri[:,0],:3],verts[tri[:,2],:3]-verts[tri[:,0],:3])
        for corner in range(3):np.add.at(normals,tri[:,corner],face)
        lengths=np.linalg.norm(normals,axis=1,keepdims=True)
        zero=lengths[:,0]<1e-8
        normals/=np.maximum(lengths,1e-8)
        normals[zero]=np.array([(0,0,-1) if i<117 else (0,0,1) for i in np.flatnonzero(zero)],dtype='f4').reshape(-1,3)
        verts[:,3:]=normals
        add((verts,indices),tint=tint)
    def bloom(center,n,w,l,tint=color,curl=2.,offset=0,eye=2.):
        for i in range(n):petal(center,offset+i*math.tau/n,w,l,tint,curl)
        if eye:ball((center[0],center[1],center[2]+2),(eye,eye,1.8),gold)
    def stem(top=(0,5,0)):
        line([(0,-35,0),(-2,-15,0),top],1.1)
        petal((-1,-23,0),-.8,3,18,green,2)
        petal((-1,-14,-1),.9,3.2,16,green,1)
    k=spec.key
    if k=='bokjumeoni':
        ball((0,-7,0),(24,24,13));add(lathe([(0,9),(12,9),(16,21),(10,24),(0,23)],24),tint=(.20,.045,.10))
        line([(-13,13,11),(0,10,14),(14,13,11)],1.5,gold)
        for s in (-1,1):
            line([(0,12,14),(s*9,18,14),(s*16,15,14),(s*8,9,15),(0,12,14)],1.,gold)
            line([(0,11,14),(s*5,-10,16),(s*9,-23,16)],1.,gold)
        ball((0,-5,13),(5,6,.7),gold)
    elif k=='yut_sticks':
        for j in range(4):
            x=(j-1.5)*12
            add(_transformed(lathe([(0,-29),(4,-29),(5,-26),(5,26),(4,29),(0,29)],16),scale=(1,1,.55)),(x,0,0),(.47,.27,.11))
            for y in (-14,0,14):ball((x,y,3),(1.7,1.7,.45),(.08,.035,.015))
    elif k=='bokjori':
        for j in range(-7,8):
            z=j*2.7;extent=math.sqrt(max(0,22*22-z*z))
            line([(x,-15+.025*(x*x+z*z),z) for x in np.linspace(-extent,extent,24)],.65,(.52,.36,.14))
            x=j*2.7;line([(x,-15+.025*(x*x+z*z),z) for z in np.linspace(-extent,extent,24)],.65,(.66,.48,.22))
        line([(22*math.cos(t),-2.9,22*math.sin(t)) for t in np.linspace(0,math.tau,65)],1.5,(.38,.23,.08))
        for x in (-3,3):line([(x,-1,-19),(x,20,-27),(x,36,-28)],1.3,(.5,.32,.11))
        matrix=rotation((1,0,0),.85)
        parts=[((np.concatenate((v[:,:3]@matrix.T,v[:,3:]@matrix.T),axis=1).astype('f4'),i),c,m,r) for (v,i),c,m,r in parts]
    elif k in ('gladiolus','delphinium','lupine','snapdragon','hollyhock'):
        stem((0,36,0))
        count={'gladiolus':5,'delphinium':9,'lupine':12,'snapdragon':7,'hollyhock':4}[k]
        for j in range(count):
            y=-17+j*49/max(count-1,1);size=1-.45*j/count
            if k=='lupine':
                for n in range(6):
                    t=n*math.tau/6;ball((6*size*math.cos(t),y,6*size*math.sin(t)),(4*size,3.5*size,3*size))
            elif k=='snapdragon':
                s=(-1)**j;ball((s*6,y,5),(6*size,3*size,4*size));ball((s*6,y-4,6),(4*size,2*size,4*size))
            else:
                n=5 if k!='gladiolus' else 6;rad=12*size if k in ('hollyhock','gladiolus') else 7*size
                bloom(((-1)**j*6,y,5),n,rad*.48,rad,curl=4,eye=1.5)
    elif k in ('freesia','crocosmia'):
        stem((18,25,0));line([(0,5,0),(4,23,0),(15,32,0),(29,29,0)],1.)
        for j in range(5):
            cx=1+j*6;cy=21+7*math.sin(j*.55)
            bloom((cx,cy,2),6 if k=='freesia' else 5,2.8,7-j*.6,curl=5,offset=.5,eye=1.)
    elif k in ('allium','forget_me_not'):
        stem((0,10,0))
        if k=='allium':
            for i in range(48):
                y=1-2*(i+.5)/48;t=i*2.39996323;r=math.sqrt(1-y*y)
                pos=(18*r*math.cos(t),10+18*y,18*r*math.sin(t))
                line([(0,10,0),pos],.3);bloom(pos,5,1.3,3,curl=0,eye=.65)
        else:
            for x,y,z in [(-14,10,3),(-5,22,1),(9,17,4),(15,4,0),(0,2,6),(-12,-3,1),(7,31,0)]:
                line([(0,-4,0),(x,y,z)],.6);bloom((x,y,z),5,2.6,6,curl=.6,eye=1.5)
    else:
        stem()
        c=(0,7,2)
        if k=='orchid':
            for t,w,l in [(-1.05,11,23),(1.05,11,23),(0,6,21),(2.4,5,19),(-2.4,5,19)]:petal(c,t,w,l,curl=4)
            petal((0,4,7),math.pi,7,14,(.47,.08,.31),-3);ball((0,8,7),(2,3,2),gold)
        elif k=='iris':
            for j in range(3):
                t=j*math.tau/3;petal(c,t,6,23,curl=14);petal(c,t+math.pi/3,8,24,curl=-9)
                petal((0,7,4),t+math.pi/3,1.3,15,gold,-6)
        elif k=='snowdrop':
            line([(0,0,0),(2,27,0),(13,31,0),(19,24,0)],1.)
            ball((19,22,0),(4,4,4),green)
            for j in range(3):petal((19,22,0),math.pi+(j-1)*.45,4,22,white,5)
            for j in (-1,1):petal((19,21,2),math.pi+j*.2,2.5,12,(.46,.66,.39),2)
        elif k=='crocus':
            for j in range(6):petal((0,-9,0),(j-2.5)*.22,6,35,curl=9)
            for x in (-3,0,3):line([(0,-2,5),(x,19,7)],.9,(.84,.23,.015))
        elif k=='cyclamen':
            ball((0,3,2),(4,5,3),(.45,.035,.17))
            for j in range(5):petal((0,4,1),(j-2)*.45,4.5,30,curl=-12)
        elif k=='hellebore':
            bloom(c,5,10,23,curl=3,eye=4)
            for j in range(18):
                t=j*math.tau/18;line([(0,7,3),(7*math.cos(t),7+7*math.sin(t),8)],.3,white);ball((7*math.cos(t),7+7*math.sin(t),8),(.8,.8,.8),gold)
        elif k=='protea':
            ball((0,6,0),(15,17,12),(.60,.40,.33))
            for j in range(15):
                t=j*math.tau/15;petal((12*math.sin(t),-8,10*math.cos(t)),t*.18,3,29,curl=3)
            for j in range(30):
                t=j*2.39996;r=10*math.sqrt(j/30);ball((r*math.cos(t),12+r*math.sin(t),10),(1,3,1),white)
        elif k=='celosia':
            for j in range(17):
                x=(j-8)*2.8;y=15+9*math.sin(j*.83);z=4*math.sin(j*1.7)
                line([(x*.35,-1,0),(x*.7,10,z),(x,y,z)],2.6,color)
                ball((x,y,z),(2.8,5,2.8))
        elif k=='anthurium':
            for side in (-1,1):petal((0,-10,0),side*.48,10,35,curl=5)
            line([(0,4,8),(7,29,11)],2.3,gold)
        elif k=='calla':
            # 열린 나선 불염포. 위쪽 한 장의 끝이 길게 솟습니다.
            for j in range(9):
                t=-1.5+j*.38;petal((7*math.sin(t),-8,7*math.cos(t)),t*.18,4,29+8*math.cos(t),white,7)
            line([(0,-3,8),(0,24,8)],2.1,gold)
        elif k=='passionflower':
            bloom(c,10,4,25,white,1,eye=0)
            for j in range(60):
                t=j*math.tau/60;line([(5*math.cos(t),7+5*math.sin(t),6),(19*math.cos(t),7+19*math.sin(t),6)],.42,color if j%2 else dark)
            for j in range(5):
                t=j*math.tau/5;line([(0,7,9),(8*math.cos(t),7+8*math.sin(t),13)],.65,green);ball((8*math.cos(t),7+8*math.sin(t),13),(2,1,1),gold)
        elif k=='cornflower':
            bloom(c,12,2.7,20,curl=3,eye=4)
            for j in range(12):
                t=j*math.tau/12
                for dt in (-.11,.11):petal((-15*math.sin(t),7+15*math.cos(t),4),t+dt,1.3,8,curl=1)
        elif k=='pansy':
            for j in range(5):
                t=(j+.5)*math.tau/5;petal(c,t,11,24,curl=2)
                petal((0,7,4),t,5,13,dark,.8)
            ball((0,7,7),(2,2,1),gold)
        elif k=='evening_primrose':
            bloom(c,4,12,25,curl=2,offset=math.pi/4,eye=3)
            for t in (0,math.pi/2):line([(-4*math.cos(t),7-4*math.sin(t),8),(4*math.cos(t),7+4*math.sin(t),8)],.55,white)
        elif k=='edelweiss':
            bloom(c,8,3.8,25,white,1,eye=0)
            for j in range(6):
                t=j*math.tau/6;ball((5*math.cos(t),7+5*math.sin(t),4),(3,3,2),(.57,.57,.22))
        else:raise ValueError('월별 새 소재 형상 없음: '+k)
    return parts
