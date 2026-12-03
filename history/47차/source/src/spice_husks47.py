"""Split Sichuan pepper pericarps with visible shells and dark seeds."""
import math
import numpy as np
from decade_botanical_b02_46 import _Builder
from decade_botanical_b06_46 import C,place

COLORS={'sichuan_pepper':'#9E5237'}
FEATURES={'sichuan_pepper':'붉은 갈색의 두 갈래 과피가 벌어져 안쪽 면과 검은 씨가 보이는 화자오'}

def half_husk(b):
    profile=[(.4,-5),(4,-4),(7,0),(7,4),(5.6,3),(3.5,-1),(.4,-3),(.4,-5)]
    angles=np.linspace(0,math.pi,22)
    for j,(p,q) in enumerate(zip(profile[:-1],profile[1:])):
        pts=[];indices=[]
        for radius,y in (p,q):pts.extend((radius*math.cos(t),y,radius*math.sin(t)) for t in angles)
        n=len(angles)
        for k in range(n-1):indices.extend((k,k+1,n+k,k+1,n+k+1,n+k))
        b.mesh(pts,indices,C('A25B3B') if j<3 else C('C19463'))

def geometry(spec,color,base_parts=None):
    if spec.key!='sichuan_pepper':return base_parts
    b=_Builder(C('9E5237'))
    for j,(x,y,z) in enumerate(((-14,14,0),(14,-5,3),(-12,-19,-2))):
        cluster=_Builder(C('9E5237'))
        for side in (-1,1):
            valve=_Builder(C('9E5237'));half_husk(valve)
            place(cluster,valve,(0,0,side*1.6),(side*.38,0 if side==1 else math.pi,0))
        cluster.ball((1,4,0),(3.4,3.8,3.5),C('28292A'))
        cluster.ball((-.4,6,2.5),(.6,.5,.3),C('B6A893'))
        cluster.tube([(0,-4,0),(-2,-8,0)],.7,C('7A5B40'))
        place(b,cluster,(x,y,z),(.82,.13,j*.5-.3))
    b.ball((9,19,3),(3,3.3,3),C('2A2A29'))
    parts=b.finish(.12);xyz=np.concatenate([v[:,:3] for (v,_),*rest in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo)
    result=[]
    for (v,ix),c,m,r in parts:
        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),c,m,.36))
    return result
