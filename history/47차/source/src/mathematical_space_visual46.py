"""첫 실제 GPU 모음에서 납작하게 보인 수학 구조의 시점·선 굵기를 보완합니다."""
import math
import numpy as np
from types import MappingProxyType
import decade_objects_b04_46 as source
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
from paleo_visual46 import rgb
KEYS=('klein','cyclide','koch','dragon','voronoi','apollonian','lorenz','rossler','stereographic')
COLORS=MappingProxyType({k:source.COLORS[k] for k in KEYS})
FEATURES={'klein':'자가교차를 허용한 클라인 병의 3차원 곡면 몰입 표현'}

def geometry(spec,color,base_parts=None):
    k=spec.key
    if k=='cyclide':
        c,a=map(rgb,source.DATA[k][1:3]);b=_Builder(c)
        def fn(u,v):
            p=np.array(((2+.7*math.cos(v))*math.cos(u)-.55,.7*math.sin(v),(2+.7*math.cos(v))*math.sin(u)))
            return p/(p@p)
        source.grid(b,fn,(0,math.tau),(0,math.tau),c,a,80,36)
        parts=_copy_pose(b.finish(),(.6,.4,.2))
    else:
        parts=source.geometry(spec,color)
        poses={'koch':(1.1,0,.1),'dragon':(1.15,.15,-.2),'voronoi':(1.1,.1,.15),'apollonian':(1.,.2,0),'stereographic':(.4,.15,0),'lorenz':(1.25,.1,0)}
        if k in poses:parts=_copy_pose(parts,poses[k])
        if k in {'lorenz','rossler','stereographic'}:
            repaired=[]
            for (v,i),c,m,r in parts:
                v=v.copy();v[:,:3]+=v[:,3:]*(.28 if k!='stereographic' else .18)
                repaired.append(((v,i),c,m,r))
            parts=repaired
    xyz=np.concatenate([v[:,:3] for (v,i),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);mid=(lo+hi)/2;s=64/max(hi-lo)
    out=[]
    for (v,i),c,m,r in parts:
        v=v.copy();v[:,:3]=(v[:,:3]-mid)*s;out.append(((v,i),c,m,r))
    return out
