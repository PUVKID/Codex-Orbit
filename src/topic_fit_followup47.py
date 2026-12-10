"""Readable renderings for the two evidence-backed topic replacements."""
import numpy as np
from decade_botanical_b02_46 import _Builder
from decade_botanical_b06_46 import C,place
import botanical_b07_readable46 as epiphytes

COLORS={'braised_sea_cucumber':'#745037','clusia_rosea':'#418C57'}
FEATURES={
    'braised_sea_cucumber':'광택 있는 길쭉한 해삼과 작은 돌기·갈색 소스·대파가 낮은 흰 접시에 담긴 해삼 조림',
    'clusia_rosea':'굵은 잎이 마주 달린 클루시아가 나무 가지에 붙어 자라며 아래로 굵은 기근을 내리는 반착생 단계'}

def normalize(parts):
    xyz=np.concatenate([v[:,:3] for (v,_),*rest in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo)
    result=[]
    for (v,ix),color,metal,rough in parts:
        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),color,metal,rough))
    return result

def geometry(spec,color,base_parts=None):
    if spec.key=='clusia_rosea':
        parts=epiphytes.geometry(spec,C('418C57'),base_parts)
        support=_Builder(C('80634A'))
        support.tube([(-9,-32,-9),(-6,-10,-9),(-3,8,-8)],3.8,C('80634A'))
        support.tube([(-28,-10,-8),(-6,-3,-8),(24,7,-8)],3,C('997453'))
        support.tube([(-6,-4,-5),(1,-2,-4),(11,1,-5)],.55,C('B18B61'))
        return normalize(parts+support.finish(.45))
    if spec.key!='braised_sea_cucumber':return base_parts
    b=_Builder(C('745037'))
    b.profile([(0,-15),(27,-15),(34,-11),(36,-8),(36,-6),(33,-6),(28,-10),(0,-10)],color=C('D6D8C8'))
    b.ball((0,-8.9,0),(28,.7,23),C('533B27'))
    for j in range(2):
        q=_Builder(C('745037'));body=C('795035') if j==0 else C('68432F')
        q.ball((0,0,0),(23,4.6,6),body)
        for x in (-17,-12,-7,-2,3,8,13,18):
            for side in (-1,1):q.profile([(0,0),(1.2,0),(.65,1.6),(0,2.6)],(x,3.8,side*2.5),body)
        q.tube([(-17,3.9,-1),(-8,4.5,-1),(1,4.6,-1),(11,4.2,-1)],.55,C('B18A56'))
        place(b,q,(-2,-3.5,-10 if j==0 else 9),(0,.18 if j==0 else -.15,0))
    for x,z in ((-21,-15),(-13,18),(17,14)):
        b.tube([(x,-7,z),(x+3,-5,z+7)],1.9,C('D5D8B4'))
        b.tube([(x+3,-5,z+7),(x+6,-3,z+16)],2.1,C('608543'))
    return normalize(b.finish(.25))
