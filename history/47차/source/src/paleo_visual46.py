"""고생물의 식별 구조와 서로 다른 대표 구도. 색은 예술적 해석입니다."""
import math
import numpy as np
from types import MappingProxyType
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose

_ROWS='''
tyrannosaurus|A44838|E6AF56|jaw
allosaurus|388B82|E6B84F|stride
spinosaurus|DA7832|396FA2|sail
baryonyx|315E85|91BEA3|snout
carnotaurus|A82F55|E9A36D|bull
dilophosaurus|D2A936|7B3F88|doublecrest
ceratosaurus|6657AC|E4A73B|nosehorn
cryolophosaurus|268A9A|DB5969|comb
velociraptor|C47532|61A698|featherhead
deinonychus|72743A|D8A136|leap
microraptor|303D78|6EBECB|fourwings
archaeopteryx|B63E5F|E8B34E|wing
oviraptor|7B4E9B|E6B46F|beakcrest
gigantoraptor|3C8E82|EC9867|tallfeather
therizinosaurus|99612D|DDB452|claws
deinocheirus|427C9E|BFD57A|duckhump
gallimimus|DB8943|F1D190|ostrich
compsognathus|789C35|DDCF79|coil
triceratops|4B909B|E9BB76|threehorn
styracosaurus|B5446B|E5AF43|spikefrill
pachyrhinosaurus|618B4B|D6AD7F|boss
protoceratops|CF754B|EEE0A0|lowfrill
psittacosaurus|6471AC|E4AD6F|parrot
stegosaurus|398579|DA5C68|plates
kentrosaurus|946191|D9B349|spikes
ankylosaurus|9C7D38|7CB4AE|club
edmontonia|4E7993|D9AE72|armour
pachycephalosaurus|A15F6F|D5B9E9|dome
parasaurolophus|D2AB38|4D8F88|tubecrest
'''
DESIGNS={}
for line in _ROWS.strip().splitlines():
    k,c,a,kind=line.split('|');DESIGNS[k]=(c,a,kind)
COLORS=MappingProxyType({k:'#'+v[0] for k,v in DESIGNS.items()})

def rgb(value):return tuple((int(value[i:i+2],16)/255)**2.2 for i in (0,2,4))

def cone(b,start,tip,r,color):
    start=np.asarray(start,float);tip=np.asarray(tip,float);axis=tip-start;axis/=np.linalg.norm(axis)
    tangent=np.cross(axis,(0,0,1) if abs(axis[2])<.9 else (0,1,0));tangent/=np.linalg.norm(tangent)
    other=np.cross(axis,tangent)
    pts=[tuple(start+r*(math.cos(a)*tangent+math.sin(a)*other)) for a in np.linspace(0,math.tau,9)[:-1]]+[tuple(tip)]
    ix=[]
    for j in range(8):ix.extend((j,(j+1)%8,8))
    b.mesh(pts,ix,color)

def eye(b,pos,size=1.1):
    b.ball(pos,(size,size,size*.6),rgb('141D25'))
    b.ball((pos[0]-.2,pos[1]+.3,pos[2]+size*.55),(.28,.28,.18),rgb('FFF0CA'))

def head(b,pos,scale,c,belly,mouth=True):
    x,y,z=pos;sx,sy,sz=scale;b.ball(pos,scale,c)
    if mouth:b.tube([(x+sx*.18,y-sy*.42,z+sz*.83),(x+sx*.88,y-sy*.23,z+sz*.68)],.35,rgb('352B37'))
    eye(b,(x+sx*.15,y+sy*.37,z+sz*.88))

def feet(b,hip,ankle,width,c):
    b.tube([hip,((hip[0]+ankle[0])*.5,ankle[1]+7,hip[2]+2),ankle],width,c)
    b.ball((ankle[0]+3,ankle[1]-.5,ankle[2]+1),(6,width*1.1,width*1.2),c)

def runner(b,c,a,kind):
    # Explicit body proportions and gestures instead of the old identical fish body.
    sizes={'stride':(19,11,8),'sail':(23,10,9),'nosehorn':(17,12,9),
           'leap':(17,8,7),'tallfeather':(14,15,8),'duckhump':(22,15,11),
           'ostrich':(15,8,7),'coil':(12,7,6),'parrot':(13,12,8),'tubecrest':(20,13,9)}
    scale=sizes[kind];b.ball((-5,2,0),scale,c);b.ball((1,-2,5),(scale[0]*.65,scale[1]*.65,scale[2]*.7),a)
    if kind=='coil':tail=[(-15,2,0),(-29,10,0),(-33,24,1),(-24,30,2),(-14,28,2)]
    elif kind=='leap':tail=[(-17,4,0),(-30,16,-1),(-39,25,-2)]
    else:tail=[(-20,2,0),(-31,6,-2),(-42,13,-4)]
    b.tube(tail,2.3,c);cone(b,tail[-2],tail[-1],2.4,c)
    tall=kind in {'ostrich','tallfeather','duckhump','tubecrest'}
    neck=[(5,6,0),(12,17,0),(14,30 if tall else 21,0)]
    b.tube(neck,4.3 if tall else 5.5,c)
    hp=(20,neck[-1][1]+2,1);hs=(10 if kind in {'duckhump','sail'} else 7,4.2 if kind in {'ostrich','duckhump'} else 6,5)
    head(b,hp,hs,c,a)
    if kind=='leap':
        feet(b,(-12,-3,3),(-23,-17,9),3,c);feet(b,(2,-4,-3),(18,-12,-3),2.5,c)
        cone(b,(-19,-17,11),(-15,-8,12),1.8,rgb('EFE2BB'))
    elif kind=='ostrich':
        feet(b,(-9,-4,4),(-21,-27,5),1.8,c);feet(b,(3,-4,-3),(20,-16,-1),1.6,c)
    else:
        feet(b,(-10,-4,4),(-9,-25,7),3,c);feet(b,(2,-4,-4),(8,-22,-3),2.7,c)
    arms=13 if kind in {'duckhump','tallfeather'} else 10
    for z in (-4,6):b.tube([(8,8,z),(15,2,z+2),(arms+9,6,z+4)],1.6,c)
    if kind=='sail':
        for j in range(11):
            x=-23+j*4;height=13+17*math.sin((j+1)*math.pi/12)
            cone(b,(x,10,0),(x+2,height,0),3.2,a)
    if kind=='nosehorn':cone(b,(25,hp[1]+5,1),(29,hp[1]+15,1),3,a)
    if kind=='duckhump':b.ball((-10,13,-1),(15,13,7),a)
    if kind=='tallfeather':
        for j in range(8):b.blade((12,1,7),-.5+j*.11,1.5,17,a,3)
    if kind=='tubecrest':b.tube([(16,hp[1]+5,0),(9,hp[1]+16,0),(-4,hp[1]+23,0)],3,a)
    if kind=='parrot':
        b.ball((24,hp[1],3),(4,5,4),a)
        for j in range(12):cone(b,(-20-j,8+j*.4,0),(-23-j,19+j*.3,0),.55,a)

def geometry(spec,color,base_parts):
    _,accent,kind=DESIGNS[spec.key];c=color;a=rgb(accent);ivory=rgb('EDE0BE');dark=rgb('273C45');b=_Builder(c)
    if kind in {'stride','sail','nosehorn','leap','tallfeather','duckhump','ostrich','coil','parrot','tubecrest'}:
        runner(b,c,a,kind)
    elif kind in {'jaw','snout','bull','doublecrest','comb','featherhead','beakcrest','dome'}:
        # Different close portraits expose the relevant skull structure.
        if kind=='snout':
            head(b,(0,3,0),(28,9,9),c,a);b.ball((-17,-13,-3),(8,17,8),c)
            for j in range(9):cone(b,(-5+j*3,-3,7),(-4+j*3,-8,7),.7,ivory)
        elif kind=='jaw':
            head(b,(-1,12,0),(22,15,11),c,a);b.ball((1,-13,1),(23,5,10),a)
            for j in range(10):
                x=-17+j*4;cone(b,(x,3,9),(x,-3,9),1,ivory);cone(b,(x,-9,9),(x,-5,9),.8,ivory)
            b.ball((-18,-17,-5),(10,16,8),c)
        elif kind=='bull':
            b.ball((0,2,0),(18,20,11),c);b.ball((0,-10,8),(15,10,8),a)
            for s in (-1,1):cone(b,(s*13,16,1),(s*24,28,2),4,ivory);eye(b,(s*11,5,10),1.7)
        else:
            head(b,(3,0,0),(15,13,10),c,a);b.tube([(-7,-8,-4),(-13,-21,-3),(-10,-32,-3)],7,c)
            if kind=='doublecrest':
                for z in (-4,5):b.blade((-9,8,z),-.5,5,26,a,1)
            elif kind=='comb':
                for j in range(9):b.ball((-11+j*3,14+6*math.sin(j*math.pi/8),1),(2,5,2),a)
            elif kind=='featherhead':
                for j in range(14):b.blade((-12,-6,-2),1+j*.07,1.5,23-j*.5,a,4)
            elif kind=='beakcrest':
                b.blade((-6,10,1),-.25,7,22,a,2);b.ball((18,-3,3),(7,8,7),a)
            else:b.ball((0,14,0),(16,12,11),a)
    elif kind in {'fourwings','wing','claws'}:
        b.ball((0,0,0),(9,17,7),c);head(b,(2,23,0),(7,7,6),c,a)
        for s in (-1,1):
            if kind=='claws':
                b.tube([(s*6,10,2),(s*20,3,4),(s*26,-5,7)],3,c)
                for j in range(3):b.tube([(s*(22+j*3),-5,8),(s*(24+j*3),-15,10),(s*(20+j*3),-29,11)],.9,ivory)
            else:
                b.tube([(s*6,8,0),(s*20,17,0),(s*34,20,0)],2,c)
                for j in range(11):b.blade((s*(8+j*2.4),9+j*.8,0),s*(.8+j*.035),2,24-j*.7,a,4)
                if kind=='fourwings':
                    for j in range(8):b.blade((s*(4+j*1.5),-12,0),s*(1.8+j*.06),1.6,20,a,3)
            feet(b,(s*5,-10,0),(s*10,-26,0),1.8,c)
        b.tube([(0,-10,-2),(-4,-22,-2),(-10,-35,-2)],2,c)
    elif kind in {'threehorn','spikefrill','boss'}:
        b.ball((0,8,-3),(24,25,5),a);b.ball((0,-7,4),(15,20,11),c)
        b.ball((0,-24,12),(9,6,7),a)
        for s in (-1,1):eye(b,(s*10,-2,13),1.7)
        if kind=='threehorn':
            for s in (-1,1):cone(b,(s*11,5,9),(s*18,31,16),3.5,ivory)
            cone(b,(0,-10,14),(0,1,26),2.5,ivory)
        elif kind=='spikefrill':
            for j in range(9):
                t=j*math.pi/8;cone(b,(22*math.cos(t),8+22*math.sin(t),-3),(34*math.cos(t),8+35*math.sin(t),-2),2,ivory)
            cone(b,(0,-8,14),(0,10,29),4,ivory)
        else:
            b.ball((0,-4,14),(12,8,7),a)
            for j in range(10):t=j*math.tau/10;b.ball((21*math.cos(t),8+23*math.sin(t),1),(3,3,2),c)
    else:
        # Low quadrupeds, plated flanks and armoured top views are distinct from runners.
        body=(24,9,13) if kind in {'club','armour'} else (24,12,9)
        b.ball((-2,0,0),body,c)
        for x,z in ((-17,-6),(14,-6),(-15,7),(16,7)):feet(b,(x,-3,z),(x+2,-21,z),3,c)
        head(b,(28,-2,0),(9,6,6),c,a);b.tube([(-23,0,0),(-34,4,0),(-43,10,1)],2.5,c)
        if kind=='lowfrill':b.ball((20,5,0),(6,15,10),a);b.ball((36,-5,1),(5,5,5),a)
        elif kind in {'plates','spikes'}:
            for j in range(10):
                x=-23+j*5;h=12+10*math.sin(j*math.pi/10)
                if kind=='spikes' and j<5:cone(b,(x,7,2),(x-6,h+7,4),2.5,a)
                else:
                    b.mesh([(x-4,9,-2),(x+4,9,-2),(x+2,h,0),(x-4,9,2),(x+4,9,2)],(0,1,2,3,2,4,0,2,3,1,4,2),a)
            for z in (-3,3):cone(b,(-38,6,z),(-46,20,z*2),1.5,ivory)
        else:
            for row in range(4):
                for j in range(7):b.ball((-20+j*6,7+4*math.sin(j*.5),-9+row*6),(3,2.5,3),a)
            if kind=='club':b.ball((-42,10,1),(7,5,6),a)
            else:
                for s in (-1,1):
                    for j in range(4):cone(b,(12-j*7,4,s*11),(13-j*8,7,s*24),2.3,ivory)
    poses={'threehorn':(.08,-.10,-.15),'spikefrill':(.1,.35,.25),'boss':(.08,-.24,.22),
        'club':(.73,-.12,-.20),'armour':(.62,.28,.18),'jaw':(.1,-.18,-.15),'fourwings':(.1,.2,.4),
        'wing':(.1,-.25,-.45),'plates':(.1,-.16,-.06),'spikes':(.2,.4,.15),'claws':(.05,.18,.1)}
    return _copy_pose(b.finish(),poses.get(kind,(.10,-.20,.12)))
