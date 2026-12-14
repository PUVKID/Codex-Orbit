"""Original gimbap geometry: dark laver, individual rice grains and six fillings."""
import math
from collections import defaultdict
import numpy as np
COLORS={'kimbap':'#1B281B'}
FEATURES={'kimbap':'검은 김을 두른 긴 김밥과 두 조각의 단면, 흰 쌀알과 달걀·단무지·당근·시금치·오이·우엉'}
REFERENCES=(
    'https://www.mcst.go.kr/english/policy/kocis/newsView.jsp?pSeq=114',
    'https://world.kbs.co.kr/service/contents_view.htm?board_code=&board_seq=337409&id=&lang=e&menu_cate=lifestyle&page=1',
)

def geometry(spec,color,parts):
    if spec.key!='kimbap':return parts
    from calendar_renderer import sphere_mesh,lathe,box,_transformed,rotation
    groups=defaultdict(list);grain=sphere_mesh(1,8,5)
    def add(mesh,tint,position=(0,0,0),scale=(1,1,1),rough=.62):
        groups[(tint,rough)].append(_transformed(mesh,position,scale))
    # Each cut is tilted separately; the back piece has the longer, continuous wrap.
    pieces=[((-1,10,-12),14.8,15.5,.98,-.14),((-18,-16,6),16.5,5.2,1.12,-.20),((18,-17,8),16.5,5.2,1.20,.18)]
    for number,(position,radius,half,tilt,turn) in enumerate(pieces):
        begin={key:len(value) for key,value in groups.items()}
        nori=(.018,.029,.015);rice=(.91,.88,.76)
        add(lathe([(0,-half),(radius,-half),(radius+.25,half),(0,half)],56),nori,rough=.56)
        add(lathe([(0,-half-.18),(radius-1.0,-half-.18),(radius-1.0,half+.18),(0,half+.18)],56),rice,rough=.66)
        for face in (-1,1):
            surface=face*(half+.38)
            for j in range(108):
                angle=j*2.39996323+.17*number;r=math.sqrt((j+.4)/108)*(radius-1.45)
                x,z=r*math.cos(angle),r*math.sin(angle)
                if abs(x)<8.1 and abs(z)<7.8:continue
                add(grain,((.96,.94,.85),(.88,.86,.76),(.93,.91,.81))[j%3],(x,surface,z),(.94,.52,.64),.61)
            # Wide, distinct ingredient sections rather than colored dots.
            for dimensions,tint,offset in [((6.5,1.2,4.4),(.96,.73,.12),(-4.1,-3.6)),
                    ((4.8,1.3,4.6),(.97,.86,.08),(3.3,-4.1)),
                    ((5.0,1.3,4.1),(.18,.36,.055),(4.5,2.1)),
                    ((4.3,1.2,3.5),(.42,.61,.18),(4.4,2.3)),
                    ((5.5,1.1,4.5),(.36,.13,.045),(-3.6,3.7))]:
                add(box(dimensions,.45,3),tint,(offset[0],surface+.30*face,offset[1]),rough=.58)
            for j in range(7):
                add(grain,(.91,.28,.025),(-6.1+j*.95,surface+.52*face,.2+.9*math.sin(j*2)),(.49,.62,2.1),.57)
            for j in range(5):
                add(grain,(.045,.15,.025),(1+j*.68,surface+.58*face,5.8-.55*j),(.64,.72,1.55),.70)
        # Closed, gently irregular outer sheet with a visible overlapping seam.
        vertices=[];indices=[];rings=9;sides=56
        for j in range(rings+1):
            y=-half+j*2*half/rings
            for q in range(sides+1):
                a=math.tau*q/sides;r=radius+.30+.15*math.sin(q*2.3+j*1.7)
                vertices.append((r*math.cos(a),y,r*math.sin(a),math.cos(a),.01,math.sin(a)))
        for j in range(rings):
            for q in range(sides):
                n=j*(sides+1)+q;indices.extend((n,n+sides+1,n+1,n+1,n+sides+1,n+sides+2))
        add((np.array(vertices,dtype='f4'),np.array(indices,dtype='u4')),nori,rough=.71)
        add(box((.7,half*1.95,1),.15,2),(.027,.043,.02),(0,0,-radius-.45),rough=.68)
        for j in range(13 if number==0 else 5):
            a=1.2+j*.57;y=-half+1.2+(j*.73%(max(1,2*half-2.4)))
            add(grain,(.80,.72,.49),((radius+.55)*math.cos(a),y,(radius+.55)*math.sin(a)),(.52,.22,.27),.65)
        matrix=rotation((0,0,1),turn)@rotation((1,0,0),tilt)
        for key,meshes in groups.items():
            for vertices,indices in meshes[begin.get(key,0):]:
                vertices[:,:3]=vertices[:,:3]@matrix.T+position
                vertices[:,3:]=vertices[:,3:]@matrix.T
    result=[]
    for (tint,rough),meshes in groups.items():
        vertices=[];indices=[];offset=0
        for v,ix in meshes:vertices.append(v);indices.append(ix+offset);offset+=len(v)
        result.append(((np.concatenate(vertices),np.concatenate(indices).astype('u4')),tint,.015,rough))
    return result
