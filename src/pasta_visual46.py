"""파스타마다 다른 반죽 색과 형태를 읽을 수 있는 대표 구도.

색은 채소 반죽에서 착안한 표현이며 실제 음식의 정해진 색을 주장하지 않는다.
같은 소재의 여러 조각은 한 소재로 유지하며 새 소재 수에 포함하지 않는다.
"""
import numpy as np
from types import MappingProxyType
from botanical_visual46 import _copy_pose, geometry as _base_geometry

# key | dough pigment | x/y/z pose | layout
# Individually composed, no shared rainbow patches or hash-derived appearance.
_ROWS='''
ravioli|DC642F|-.18,.25,-.30|single
farfalle|66AB44|.35,-.20,.50|single
fusilli|B94565|.10,.42,-.60|single
penne|DAB146|.22,.55,.40|pair
lasagna|CF3B35|-.22,.12,-.22|single
conchiglie|F09639|.40,-.25,.26|single
orecchiette|819735|.38,.25,-.40|fan
rigatoni|714C78|.48,.30,-.40|single
spaghetti|E76E36|.26,-.15,.16|single
tortellini|52A18A|.46,.18,.36|single
tagliatelle|D49E29|.30,.35,-.27|single
pappardelle|B83B55|-.26,.42,.48|single
cannelloni|CE7539|.42,-.30,.34|single
rotelle|5F963B|.42,.26,-.30|single
radiatori|EEC255|.26,.38,.25|single
cavatappi|437F80|.18,.45,-.55|single
gemelli|A86796|.32,.15,.30|single
strozzapreti|DA6A31|.15,.30,-.32|single
garganelli|AC444D|.42,.55,.50|single
campanelle|81A644|.48,-.26,-.42|single
mafaldine|A76C36|.36,.18,.60|single
stelline|E9B329|.52,.15,-.20|single
anellini|457D91|.35,.40,.40|single
risoni|BD7250|.16,.20,-.55|grains
fregola|B67F28|.28,-.35,.18|single
gnocchi|8A568C|.35,.20,.40|trio
cavatelli|5F9D73|.36,-.30,-.50|single
trofie|B95537|.24,.45,.36|pair
busiate|A0AA43|.32,-.15,-.40|single
casarecce|4D7683|.42,.30,.25|pair
'''
DESIGNS={}
for line in _ROWS.strip().splitlines():
    key,pigment,pose,layout=line.split('|')
    DESIGNS[key]={'color':'#'+pigment,'pose':tuple(map(float,pose.split(','))),'layout':layout}
COLORS=MappingProxyType({k:d['color'] for k,d in DESIGNS.items()})

def _pigment(value):
    return tuple((int(value[i:i+2],16)/255)**2.2 for i in (1,3,5))

def geometry(spec,color,base_parts):
    design=DESIGNS[spec.key]
    parts=_base_geometry(spec,color,base_parts)
    # Tint only the dough, retaining filling, tomato, herb and toasted detail.
    tinted=[]
    for mesh,old,metal,rough in parts:
        c=np.asarray(old)
        cream=(min(c)>.50 and max(c)-min(c)<.30)
        dough=(not cream and c[0]>.34 and c[1]>.23 and c[2]<c[1]*.85 and c[0]<c[1]*2.6)
        tinted.append((mesh,color if dough else old,metal,max(.54,rough)))
    layout=design['layout']
    if layout=='pair':
        parts=_copy_pose(tinted,design['pose'],(.67,)*3,(-12,5,0))
        parts+=_copy_pose(tinted,(-.15,-.35,-.40),(.48,)*3,(15,-15,4))
    elif layout=='fan':
        parts=[]
        for pose,position in [((.5,.15,-.5),(-16,-9,0)),((.3,-.3,.4),(15,-5,1)),((.7,.1,0),(0,17,-2))]:
            parts+=_copy_pose(tinted,pose,(.52,)*3,position)
    elif layout=='grains':
        parts=[]
        for pose,scale,position in [((.1,.1,-.65),.65,(-13,4,0)),((.2,.3,.30),.50,(12,16,1)),((.1,-.4,-.50),.40,(12,-17,2))]:
            parts+=_copy_pose(tinted,pose,(scale,)*3,position)
    elif layout=='trio':
        parts=[]
        for angle,position in [(-.5,(-16,-11,0)),(.4,(13,-7,3)),(.1,(-1,17,-1))]:
            parts+=_copy_pose(tinted,(.4,.25,angle),(.53,)*3,position)
    else:
        parts=_copy_pose(tinted,design['pose'])
    return parts
