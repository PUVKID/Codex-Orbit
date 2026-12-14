"""미배정 고생물 재고도 각기 다른 전신·초상·행동 장면으로 교체합니다.
체색은 픽셀 장식용 예술적 표현입니다. 새 소재나 날짜는 추가하지 않습니다.
"""
import math
import numpy as np
from types import MappingProxyType
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
from paleo_visual46 import rgb,cone,eye,head,feet

_ROWS='''
corythosaurus|C47D36|5B9098
lambeosaurus|427F79|DAA849
tsintaosaurus|9466A3|E1AE78
edmontosaurus|6D8940|E3C582
iguanodon|3D7397|D5A453
diplodocus|467B85|E8BA74
brachiosaurus|AA6B48|E9D09E
apatosaurus|816587|BDCF8D
mamenchisaurus|B69B39|4E8379
argentinosaurus|566B9E|C0A07C
plesiosaurus|358C9B|CCE2C7
elasmosaurus|6F5BB0|E0B47E
mosasaurus|2D605B|C6D394
ichthyosaurus|426EAD|E1DCAD
dunkleosteus|B46A37|829B9E
lystrosaurus|7E8D42|E4C388
smilodon|D0A142|77513F
mammoth|865037|D8A26B
woolly_rhino|807265|C7B696
megatherium|9B703E|E2CA91
glyptodon|5E7C78|D3AC70
megaceros|A76C4B|E1C193
dodo|75829A|E1BD87
moa|897748|D5BC88
'''
PALETTES={k:(a,b) for k,a,b in (line.split('|') for line in _ROWS.strip().splitlines())}
COLORS=MappingProxyType({k:'#'+p[0] for k,p in PALETTES.items()})

def _leg(b,top,bottom,c,r=3):
    b.tube([top,((top[0]+bottom[0])*.5,(top[1]+bottom[1])*.5,top[2]+1),bottom],r,c)
    b.ball((bottom[0]+1,bottom[1]-1,bottom[2]),(r*1.5,r*.7,r*1.3),c)

def _spots(b,c,base=(-15,0,7),rows=2,count=8):
    for i in range(count):
        for j in range(rows):b.ball((base[0]+i*4,base[1]+j*4,base[2]),(1.5,1.2,.45),c)

def _tail(b,points,c,r=2):
    b.tube(points,r,c);cone(b,points[-2],points[-1],r,c)

def _hadrosaur(b,k,c,a,ivory):
    if k in {'corythosaurus','lambeosaurus','tsintaosaurus'}:
        head(b,(5,-3,0),(19,13,10),c,a);b.ball((22,-10,4),(10,4.5,7),a)
        b.tube([(-8,-9,-2),(-20,-23,-4),(-14,-35,-5)],8,c)
        if k=='corythosaurus':
            b.ball((-5,21,-1),(13,20,5),a)
            for j in range(5):b.tube([(-11+j*3,13,9),(-8+j*2,23,7)],.35,c)
        elif k=='lambeosaurus':
            b.mesh([(-14,10,-3),(4,12,-3),(10,30,-3),(-2,29,-3),(-10,20,-3),(-14,10,4),(4,12,4),(10,30,4),(-2,29,4),(-10,20,4)],
                   (0,1,2,0,2,3,0,3,4,5,7,6,5,8,7,5,9,8,0,5,6,0,6,1,1,6,7,1,7,2,2,7,8,2,8,3,3,8,9,3,9,4,4,9,5,4,5,0),a)
            b.tube([(-8,17,-1),(-23,25,-1)],2.8,a)
        else:
            b.ball((-6,16,0),(9,16,4),a);b.ball((-2,28,0),(12,7,4),a)
            b.tube([(0,9,5),(3,22,5)],.7,c)
    else:
        b.ball((-6,0,0),(23,14,10),c);_tail(b,[(-26,2,0),(-39,9,-3),(-49,18,-4)],c,3)
        if k=='edmontosaurus':
            b.tube([(12,3,0),(23,-4,0),(30,-14,1)],5,c);head(b,(33,-14,1),(10,5,6),c,a)
            b.ball((41,-15,3),(7,2.3,6),a)
            for z in (-7,7):
                _leg(b,(-15,-7,z),(-19,-28,z),c,3.5);_leg(b,(10,-7,z),(17,-24,z),c,2.7)
            _spots(b,a,(-20,3,9),2,7)
        else:
            b.tube([(7,7,0),(13,22,0)],5,c);head(b,(19,24,1),(10,6,6),c,a)
            for z in (-5,6):_leg(b,(-10,-6,z),(-3,-29,z+2),c,4)
            for z in (-3,8):
                b.tube([(8,11,z),(19,2,z),(28,8,z)],2,c);cone(b,(25,7,z),(25,17,z+2),2.2,ivory)

def _sauropod(b,k,c,a):
    if k=='brachiosaurus':
        b.ball((-9,-11,0),(24,14,11),c)
        b.tube([(7,-4,0),(12,12,0),(15,32,0),(21,49,0)],6,c);head(b,(25,49,0),(6,5,4),c,a)
        for z in (-7,7):_leg(b,(-22,-17,z),(-23,-37,z),c,4);_leg(b,(8,-11,z),(10,-37,z),c,4.5)
        _tail(b,[(-29,-10,-2),(-44,-8,-3),(-52,0,-3)],c,2)
    elif k=='mamenchisaurus':
        b.ball((-23,-10,0),(19,12,10),c)
        b.tube([(-9,-6,0),(5,6,0),(23,19,0),(44,24,0),(57,19,0)],4,c);head(b,(60,19,0),(6,4,4),c,a)
        for z in (-6,6):_leg(b,(-33,-17,z),(-35,-34,z),c,3);_leg(b,(-12,-16,z),(-5,-32,z),c,3)
        _tail(b,[(-39,-7,0),(-55,1,-2),(-65,15,-3)],c,2)
    elif k=='argentinosaurus':
        # Low viewpoint and broad foreground limbs emphasize mass rather than another side outline.
        b.ball((0,2,-2),(24,22,18),c);b.tube([(12,16,-6),(16,35,-9),(10,47,-12)],6,c);head(b,(9,48,-11),(6,5,5),c,a)
        for x,z in [(-15,12),(15,12),(-15,-10),(15,-10)]:_leg(b,(x,-10,z),(x,-38,z+3),c,5)
        _tail(b,[(-14,10,-12),(-31,20,-18),(-40,29,-20)],c,3)
        for x in (-15,15):b.ball((x,-37,17),(6,2,3),a)
    elif k=='diplodocus':
        b.ball((-12,-5,0),(23,12,10),c)
        b.tube([(6,-3,0),(20,2,0),(33,9,0),(42,7,0)],3.6,c);head(b,(47,7,0),(6,3.5,4),c,a)
        _tail(b,[(-31,-3,0),(-49,4,0),(-59,20,0),(-48,35,1),(-31,39,1)],c,2)
        for z in (-6,6):_leg(b,(-23,-12,z),(-29,-31,z),c,3);_leg(b,(2,-12,z),(11,-28,z),c,3)
    else:
        b.ball((-9,-8,0),(27,15,12),c);b.tube([(12,0,0),(21,15,0),(15,33,0),(3,40,0)],6,c)
        head(b,(-2,40,0),(7,4,4),c,a);_tail(b,[(-33,-7,0),(-50,-2,-3),(-60,10,-5)],c,2.8)
        for z in (-7,7):_leg(b,(-23,-17,z),(-19,-37,z),c,4);_leg(b,(9,-16,z),(16,-31,z),c,4)
    _spots(b,a,(-22,3,10),1,6)

def _marine(b,k,c,a,ivory):
    if k in {'plesiosaurus','elasmosaurus'}:
        b.ball((-5,-8,0),(18,10,10),c)
        if k=='elasmosaurus':neck=[(8,-3,0),(21,11,0),(18,32,0),(2,43,0),(-10,35,1)]
        else:neck=[(9,-3,0),(21,6,0),(25,19,0)]
        b.tube(neck,3.1,c);head(b,neck[-1],(6,3.5,4),c,a)
        for x in (-17,7):
            for z in (-1,1):b.blade((x,-8,z*6),z*(.9 if k=='plesiosaurus' else 1.8),5,25,a,6)
        _tail(b,[(-20,-8,0),(-31,-3,-2),(-38,7,-3)],c,2)
    elif k=='mosasaurus':
        b.tube([(-34,-15,-2),(-20,-8,0),(-2,1,0),(20,13,0)],8,c)
        head(b,(26,15,1),(17,7,7),c,a);b.ball((28,4,3),(17,3,6),a)
        for j in range(9):cone(b,(17+j*2,10,7),(17+j*2,5,7),.7,ivory)
        for x in (-17,6):b.blade((x,-4,6),1.4,5,22,c,3)
        _tail(b,[(-31,-14,-2),(-47,-9,-3),(-54,6,-3)],c,4)
        b.blade((-51,1,-3),-.3,7,21,a,3)
    elif k=='ichthyosaurus':
        b.ball((-4,0,0),(24,10,9),c);head(b,(26,2,0),(17,3.3,4),c,a)
        b.blade((-7,6,0),.1,7,20,c,2)
        for z in (-1,1):b.blade((-2,-3,z*5),z*1.5,4,22,a,5)
        _tail(b,[(-26,0,0),(-40,4,0)],c,3)
        for s in (-1,1):cone(b,(-39,4,0),(-45,s*19,0),4,a)
    else:
        # Armoured fish jaw portrait with actual open cutting plates.
        b.ball((-7,5,-3),(22,23,13),c);b.ball((8,14,2),(19,12,12),a)
        b.ball((11,-18,3),(20,5,11),c)
        for x in (-1,17):cone(b,(x,4,12),(x,-7,11),3,ivory);cone(b,(x,-13,12),(x,-6,12),2.6,ivory)
        for j in range(4):b.tube([(-24+j*5,-2,8),(-14+j*5,25,8)],.7,c)
        eye(b,(9,18,12),2)

def _mammal(b,k,c,a,ivory):
    if k=='mammoth':
        b.ball((-8,0,0),(26,24,16),c);b.ball((18,14,2),(15,20,14),c)
        b.tube([(27,4,8),(33,-11,12),(27,-27,14),(12,-32,15)],4,c)
        for z in (-4,13):b.tube([(23,2,z),(40,-5,z),(49,5,z),(48,20,z)],1.7,ivory)
        for x in (-23,4):
            for z in (-10,10):_leg(b,(x,-12,z),(x+3,-36,z),c,4.5)
        for j in range(12):b.tube([(-29+j*4,9,11),(-30+j*4,-5,13)],.6,a)
    elif k=='woolly_rhino':
        b.ball((-10,0,0),(25,17,13),c);head(b,(24,-3,2),(15,12,10),c,a)
        cone(b,(34,4,3),(39,34,4),4,ivory);cone(b,(24,9,2),(25,23,2),3,a)
        for x in (-24,5):
            for z in (-8,8):_leg(b,(x,-11,z),(x-3,-30,z),c,3.5)
        for j in range(9):b.tube([(-26+j*5,8,11),(-28+j*5,-1,13)],.6,a)
    elif k=='smilodon':
        head(b,(0,5,0),(18,20,12),c,a);b.ball((0,-10,8),(13,9,8),a)
        for s in (-1,1):
            b.ball((s*13,20,-2),(5,6,4),c);eye(b,(s*8,9,11),1.4)
            cone(b,(s*9,-4,15),(s*10,-28,16),2.6,ivory)
        b.ball((0,-27,-7),(23,15,13),c);_spots(b,rgb('664D3B'),(-14,3,12),2,8)
    elif k=='megatherium':
        b.ball((-2,1,0),(17,28,15),c);head(b,(3,32,0),(11,10,9),c,a)
        for s in (-1,1):
            b.tube([(s*13,15,0),(s*26,30,3),(s*23,43,5)],4,c)
            for j in range(3):cone(b,(s*(20+j*3),43,6),(s*(18+j*3),51,8),.9,ivory)
            _leg(b,(s*10,-14,0),(s*17,-36,5),c,5)
        _tail(b,[(-7,-21,-8),(-21,-34,-7),(-36,-34,-3)],c,4)
    elif k=='glyptodon':
        b.ball((0,2,0),(30,22,22),c)
        for j in range(9):
            t=-1.2+j*.3
            for m in range(7):
                q=-1.15+m*.38;b.ball((29*math.sin(t)*math.cos(q),2+22*math.cos(t)*math.cos(q),22*math.sin(q)),(3,2,3),a)
        head(b,(32,-11,0),(8,6,6),c,a)
        for x in (-18,18):
            for z in (-12,12):_leg(b,(x,-10,z),(x,-22,z),c,3)
        _tail(b,[(-28,-9,0),(-40,-7,0),(-49,1,0)],c,3)
    elif k=='megaceros':
        head(b,(0,0,0),(9,16,9),c,a);b.tube([(0,-10,0),(0,-33,0)],8,c)
        for s in (-1,1):
            b.tube([(s*6,12,0),(s*16,24,0),(s*31,30,0),(s*44,28,0)],1.7,a)
            b.blade((s*14,22,0),s*.8,10,25,a,2)
            for j in range(7):cone(b,(s*(17+j*4),27,0),(s*(18+j*5),37+5*math.sin(j),0),1.3,ivory)
    else:
        b.ball((-7,-6,0),(22,14,12),c);head(b,(18,-5,0),(12,10,10),c,a)
        for s in (-1,1):cone(b,(24,-11,s*7),(29,-21,s*7),2,ivory)
        for x in (-18,5):
            for z in (-7,7):_leg(b,(x,-13,z),(x+3,-27,z),c,3)
        b.ball((27,0,2),(5,5,5),a)

def _bird(b,k,c,a,ivory):
    if k=='dodo':
        b.ball((-8,-6,0),(21,23,16),c);b.tube([(5,4,0),(12,19,0)],5,c)
        head(b,(16,22,0),(10,9,8),c,a);b.ball((29,19,1),(11,5,5),a)
        cone(b,(36,20,1),(36,12,1),3,rgb('414650'))
        b.ball((-16,-4,13),(11,10,3),a)
        for j in range(6):b.blade((-23,3,0),1.7+j*.1,2,12,ivory,3)
        for z in (-6,6):_leg(b,(-6,-21,z),(-3,-36,z+2),a,2)
    else:
        b.ball((-10,-3,0),(17,22,13),c);b.tube([(0,7,0),(6,24,0),(3,41,0)],4,c)
        head(b,(8,43,0),(7,6,5),c,a);cone(b,(13,42,2),(22,40,2),3,a)
        _leg(b,(-16,-18,5),(-25,-44,9),a,2.5);_leg(b,(-3,-18,-5),(13,-35,-4),a,2.5)
        for j in range(11):b.tube([(-24+j*2.7,3,10),(-23+j*2.6,-15,12)],.5,a)

def geometry(spec,color,base_parts=None):
    k=spec.key;c=rgb(PALETTES[k][0]);a=rgb(PALETTES[k][1]);ivory=rgb('EEE0B9');b=_Builder(c)
    if k in {'corythosaurus','lambeosaurus','tsintaosaurus','edmontosaurus','iguanodon'}:_hadrosaur(b,k,c,a,ivory)
    elif k in {'diplodocus','brachiosaurus','apatosaurus','mamenchisaurus','argentinosaurus'}:_sauropod(b,k,c,a)
    elif k in {'plesiosaurus','elasmosaurus','mosasaurus','ichthyosaurus','dunkleosteus'}:_marine(b,k,c,a,ivory)
    elif k in {'dodo','moa'}:_bird(b,k,c,a,ivory)
    else:_mammal(b,k,c,a,ivory)
    poses={'corythosaurus':(.08,-.25,.08),'lambeosaurus':(.1,.18,-.1),'tsintaosaurus':(.15,-.3,.1),
           'argentinosaurus':(-.15,.5,.05),'glyptodon':(.65,-.3,-.1),'megaceros':(.1,0,0),
           'plesiosaurus':(.65,-.25,.3),'elasmosaurus':(.4,.2,-.25),'ichthyosaurus':(.3,-.1,.3),
           'smilodon':(.12,.05,0),'mammoth':(.15,-.45,.1),'woolly_rhino':(.1,.25,-.15)}
    parts=_copy_pose(b.finish(),poses.get(k,(.15,-.2,.05)))
    points=np.concatenate([v[:,:3] for (v,ix),t,m,r in parts]);lo=points.min(0);hi=points.max(0);mid=(lo+hi)/2;scale=66/max(hi-lo)
    out=[]
    for (v,ix),t,m,r in parts:
        v=v.copy();v[:,:3]=(v[:,:3]-mid)*scale;out.append(((v,ix),t,m,r))
    return out
