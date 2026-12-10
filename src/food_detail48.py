"""Original ingredient meshes; references inform structure, photographs are not copied."""
import math
from collections import defaultdict
import numpy as np
COLORS={'maki_roll':'#242D20'}
FEATURES={'maki_roll':'얇은 검정 김, 낟알 밥, 달걀·오이·조린 속재료가 보이는 짧은 초밥 단면'}
REFERENCE='https://www.maff.go.jp/e/policies/market/k_ryouri/search_menu/3655/index.html'

def geometry(spec,color,parts):
    if spec.key!='maki_roll':return parts
    from calendar_renderer import sphere_mesh,lathe,box,_transformed,rotation
    groups=defaultdict(list)
    def add(mesh,tint,p=(0,0,0),scale=(1,1,1),rough=.64):
        groups[(tint,rough)].append(_transformed(mesh,p,scale))
    nori=(.022,.031,.016);rice=(.93,.90,.79)
    add(lathe([(0,-10),(21.6,-10),(22,-9.6),(22.3,8.9),(21.8,10),(0,10)],64),nori)
    add(lathe([(0,-10.2),(20.65,-10.2),(20.65,10.3),(0,10.3)],64),rice)
    grain=sphere_mesh(1,8,5)
    for face in (-1,1):
        for j in range(142):
            a=j*2.399963229728653;r=math.sqrt((j+.6)/142)*20.05
            x,z=r*math.cos(a),r*math.sin(a)
            if abs(x)<9 and abs(z)<7.5:continue
            tint=((.97,.94,.85),(.87,.85,.74),(.94,.92,.83))[j%3]
            add(grain,tint,(x,face*(10.5+.15*math.sin(j*7)),z),(1.25+.2*math.sin(j),.6,.75+.15*math.cos(j)),.48)
        y=face*10.9
        add(box((8,1.6,5),.5,3),(.86,.61,.12),(-3.6,y,-1),rough=.58)
        add(box((5.5,1.5,6),.5,3),(.055,.19,.025),(4,y,-1.8),rough=.65)
        add(box((3.3,1.7,4),.4,3),(.43,.63,.17),(4,y+.12*face,-1.6),rough=.52)
        add(grain,(.28,.095,.025),(0,y,5.2),(5.2,.9,1.7),.67)
        add(grain,(.44,.23,.07),(-6.4,y,4),(2.4,.9,2),.63)
        for j in range(4):add(grain,(.91,.76,.31),(-6.4+j*1.7,y+.7*face,-1),(.32,.25,1.8),.65)
    v=[];ix=[];rings=12;sides=72
    for j in range(rings+1):
        y=-9.9+j*19.8/rings
        for q in range(sides+1):
            a=math.tau*q/sides;r=22.25+.13*math.sin(q*5.3+j*4.1)+.09*math.sin(q*1.1-j*2)
            v.append((r*math.cos(a),y,r*math.sin(a),math.cos(a),.015*math.sin(q+j),math.sin(a)))
    for j in range(rings):
        for q in range(sides):
            n=j*(sides+1)+q;ix.extend((n,n+sides+1,n+1,n+1,n+sides+1,n+sides+2))
    add((np.array(v,dtype='f4'),np.array(ix,dtype='u4')),nori,rough=.77)
    for j in range(17):
        a=j*math.tau/17;r=22.25
        add(grain,(.032,.045,.02),(r*math.cos(a),9.6+.25*math.sin(j),r*math.sin(a)),(.6,.65,.6),.8)
    add(box((.7,19.6,1),.1,2),(.016,.023,.012),(0,0,-22.35),rough=.8)
    result=[]
    # Merge all grains per material to bound GPU draw calls.
    for (tint,rough),meshes in groups.items():
        vs=[];indices=[];offset=0
        for v,ix in meshes:vs.append(v);indices.append(ix+offset);offset+=len(v)
        result.append(((np.concatenate(vs),np.concatenate(indices).astype('u4')),tint,.01,rough))
    tilt=rotation((1,0,0),.95)
    for (vertices,indices),tint,metal,rough in result:
        vertices[:,:3]=vertices[:,:3]@tilt.T
        vertices[:,3:]=vertices[:,3:]@tilt.T
    return result
