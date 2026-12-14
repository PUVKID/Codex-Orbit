"""숲의 잎: 단일 타원 반복 대신 잎차례·잎맥·갈라짐·군집을 개별 조형합니다."""
import math
import numpy as np
from types import MappingProxyType
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
from paleo_visual46 import rgb

_DATA='''
maple|E75A29|FFD05A
ginkgo|EAC125|F8E99B
oak|B56B2C|E4AB51
birch|ADC12D|EEE296
beech|A34742|E5AA6F
elm|6E9E3D|C6D57A
willow|3E9D85|96D6A5
olive|78968B|D1D7B6
eucalyptus|428F9F|97C7CF
poplar|D6A72B|E7D16E
linden|799F31|D1D875
ivy|216F60|7AB79B
grape_leaf|B24C62|E8AA6B
fig_leaf|4B8239|A8BC69
monstera|15785A|64BE79
philodendron|466E87|A1B4C0
lotus_leaf|438D83|9DCCB9
nasturtium|A5B92F|DAE68B
clover|368F4F|95CB79
oxalis|8B356F|DF8CB9
horse_chestnut|C88C38|F0C56D
ash|B5A63D|E3D583
rowan|CF4B30|F3AE59
fern|287A5B|86C194
palm|438B45|C4C952
bamboo|77972E|C7C980
pine|1C6B62|8BB19C
fir|2B696D|85B4B6
rosemary|6F8D9C|BBC5CC
mint|3DAD73|AFE0B3
sage|8A9A8C|CDD1B8
'''
PALETTES={k:(a,b) for k,a,b in (line.split('|') for line in _DATA.strip().splitlines())}
COLORS=MappingProxyType({k:'#'+v[0] for k,v in PALETTES.items()})

def _blade(b,pos,angle,w,l,c,a,teeth=0,curl=3):
    b.blade(pos,angle,w,l,c,curl,teeth)
    x,y,z=pos
    def pt(t,s=0):return (x+s*math.cos(angle)-l*t*math.sin(angle),y+s*math.sin(angle)+l*t*math.cos(angle),z+curl*t*t+.7)
    b.tube([pt(t) for t in np.linspace(.03,.96,24)],.25,a)
    for t in (.24,.40,.56,.72):
        for ss in (-1,1):b.tube([pt(t),pt(t+.12,ss*w*.72*math.sin(math.pi*t))],.13,a)

def _outline(b,points,pos,c,a,thick=1.5,relief=3):
    # Two domed surfaces close around the contour; veins sit above the front.
    n=len(points);verts=[];ix=[]
    center=np.asarray(points).mean(0)
    for side in (1,-1):
        verts.append((center[0],center[1],side*relief))
        for j in range(n):verts.append((points[j][0],points[j][1],side*thick*.2))
    off=n+1
    for j in range(n):
        q=(j+1)%n;ix.extend((0,j+1,q+1,off,off+q+1,off+j+1,j+1,off+j+1,q+1,q+1,off+j+1,off+q+1))
    q=_Builder(c);q.mesh(verts,ix,c);parts=_copy_pose(q.finish(),(0,0,0),pos=pos);b.parts+=parts
    return center

def _palmate(b,pos,count,r,c,a,deep=.6,rotation=0):
    pts=[]
    for j in range(count*2):
        t=rotation-.38*math.pi+j*(1.76*math.pi)/(count*2-1);rr=r if j%2==0 else r*deep
        pts.append((rr*math.sin(t),rr*math.cos(t)+r*.30))
    _outline(b,pts,pos,c,a,1,3)
    x,y,z=pos
    for j in range(0,len(pts),2):b.tube([(x,y-r*.45,z+1),(x+pts[j][0]*.85,y+pts[j][1]*.85,z+2)],.28,a)

def _round(b,pos,r,c,a,notch=False,curl=3):
    pts=[]
    for j in range(72):
        t=j*math.tau/72;rr=r*(1+.035*math.sin(t*12));rr*=.3 if notch and abs(t-math.pi)<.18 else 1
        pts.append((rr*math.cos(t),rr*math.sin(t)))
    _outline(b,pts,pos,c,a,1,curl)
    x,y,z=pos
    for t in np.linspace(0,math.tau,13)[:-1]:b.tube([(x,y,z+curl+.3),(x+r*.86*math.cos(t),y+r*.86*math.sin(t),z+.8)],.20,a)

def _heart(b,pos,w,l,c,a,tilt=0):
    pts=[]
    for t in np.linspace(0,math.tau,97)[:-1]:
        x=16*math.sin(t)**3;y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
        pts.append((x*w/16,-y*l/30))
    q=_Builder(c);_outline(q,pts,(0,0,0),c,a,1,3)
    for yy in np.linspace(-l*.2,l*.45,7):
        for s in (-1,1):q.tube([(0,yy,3.5),(s*w*.68,yy-l*.2,1)],.2,a)
    q.tube([(0,-l*.35,3),(0,l*.55,1)],.3,a)
    b.parts+=_copy_pose(q.finish(),(0,0,tilt),pos=pos)

def geometry(spec,color,base_parts=None):
    k=spec.key;c,a=map(rgb,PALETTES[k]);wood=rgb('775A36');b=_Builder(c)
    if k=='maple':
        _palmate(b,(0,7,0),7,29,c,a,.44);b.tube([(0,-36,0),(0,-8,0)],1,wood)
    elif k=='ginkgo':
        b.tube([(-4,-35,0),(0,-7,0),(10,8,0)],.8,wood)
        for pos,rot,scale in [((-13,4,0),.5,.8),((13,17,-2),-.4,.7),((9,-15,5),-.7,.55)]:
            q=_Builder(c);pts=[(0,0)]+[(24*math.sin(t),28*math.cos(t)) for t in np.linspace(-1.2,1.2,37)]
            _outline(q,pts,(0,0,0),c,a,1,2)
            for t in np.linspace(-1.1,1.1,13):q.tube([(0,0,2),(22*math.sin(t),26*math.cos(t),.6)],.17,a)
            b.parts+=_copy_pose(q.finish(),(0,0,rot),(scale,scale,scale),pos)
    elif k=='oak':
        b.tube([(-23,-26,0),(18,24,0)],.9,wood)
        for pos,rot,l in [((-17,-18,3),.7,37),((3,2,-1),-.65,44),((14,17,4),.3,32)]:_blade(b,pos,rot,10,l,c,a,3,6)
    elif k in {'birch','beech','elm','poplar','mint','sage'}:
        arrangements={
            'birch':[((-12,-23,0),.4,13,41),((9,-5,-3),-.45,10,33)],
            'beech':[((-17,-24,0),.4,12,35),((2,-5,-2),-.7,11,32),((11,16,3),.2,8,23)],
            'elm':[((-10,-30,0),-.3,16,56),((15,-25,5),-.8,7,25)],
            'poplar':[((-6,-25,0),.6,20,40),((18,-2,-5),-.3,11,25)],
            'mint':[((-4,-27,0),.85,13,31),((0,-2,0),-.9,15,33),((0,16,0),.2,9,23)],
            'sage':[((-14,-28,0),.35,10,52),((11,-22,-7),-.7,9,43)]}
        b.tube([(-5,-37,0),(0,-7,0),(7,28,0)],.7,wood)
        for pos,rot,w,l in arrangements[k]:_blade(b,pos,rot,w,l,c,a,2 if k!='sage' else 0,7 if k in {'beech','sage'} else 3)
        if k=='sage':
            for j in range(55):
                t=j/54;b.ball((-14+math.sin(j*2.4)*5,-25+t*46,4+8*t*t),(.27,.27,.24),a)
    elif k in {'willow','olive','bamboo'}:
        if k=='willow':
            b.tube([(-27,29,0),(-8,29,0),(12,21,0),(24,9,0)],1,wood)
            for j in range(9):
                x=-24+j*5.8;y=28-max(0,j-3)**1.45;_blade(b,(x,y,0),math.pi+.15*(j-4),2.4,28+(j%3)*8,c,a,0,8)
        elif k=='olive':
            b.tube([(-30,-16,0),(0,0,0),(30,16,0)],.8,wood)
            for j in range(5):
                x=-23+j*11;y=x*.5
                for s in (-1,1):_blade(b,(x,y,0),s*.95,4,22,c,a,0,2)
        else:
            b.tube([(-24,-31,0),(-10,0,0),(4,31,0)],1.5,c)
            for j in range(4):b.ring((-22+j*8,-26+j*18,0),1.8,.4,a,axis='z')
            for x,y,ang in [(-14,-12,-1.3),(-10,1,.7),(-2,19,-1.1)]:
                b.tube([(x,y,0),(x+20*math.cos(ang),y+14,0)],.45,c)
                for j in range(4):_blade(b,(x+j*5,y+j*4,0),ang+(-.6 if j%2 else .2),2.5,24-j*2,c,a,0,4)
    elif k=='eucalyptus':
        b.tube([(-10,-33,0),(0,-3,0),(10,30,0)],.8,wood)
        for j in range(6):
            x=-8+j*3;y=-25+j*10;_round(b,(x+(-1)**j*10,y,(-1)**j*2),13-j*.9,c,a,curl=2)
    elif k in {'linden','philodendron'}:
        _heart(b,(-5,4,0),27 if k=='linden' else 25,58,c,a,-.18)
        b.tube([(-7,-36,0),(-4,-10,0)],.8,wood)
        if k=='linden':_blade(b,(17,-26,-4),-.3,4,54,a,c,0,4)
        else:_blade(b,(19,-30,3),-.2,5,43,a,c,0,14)
    elif k in {'ivy','grape_leaf','fig_leaf'}:
        if k=='ivy':
            b.tube([(-19,-30,0),(-11,-7,0),(12,11,0),(22,32,0)],.9,wood)
            for pos,r in [((-14,-17,0),17),((3,3,3),20),((19,24,-3),14)]:_palmate(b,pos,5,r,c,a,.66)
        else:
            if k=='fig_leaf':
                contour=[(0,-22),(-10,-13),(-23,-15),(-31,-5),(-32,8),(-23,15),(-10,9),(-15,24),(-9,35),(0,40),(9,35),(15,24),(10,9),(23,15),(32,8),(31,-5),(23,-15),(10,-13)]
                _outline(b,contour,(0,-5,0),c,a,1.8,4)
                for end in [(-25,2),(-7,25),(0,32),(7,25),(25,2)]:b.tube([(0,-25,1),(end[0],end[1],3)],.45,a)
            else:_palmate(b,(0,5,0),5,31,c,a,.57)
            b.tube([(0,-37,0),(0,-9,0)],1,wood)
            if k=='grape_leaf':b.tube([(19+8*math.cos(t),-21+t*2,3+8*math.sin(t)) for t in np.linspace(0,math.pi*3,90)],.45,a)
    elif k=='monstera':
        b.tube([(0,-37,0),(0,-5,0),(0,30,0)],1.2,a)
        for s in (-1,1):
            for j in range(5):
                y=-15+j*8;_blade(b,(0,y,0),s*(1.1-j*.09),8-j*.6,30-j*2,c,a,0,5)
                if j<3:_blade(b,(s*12,y+7,1),s*.3,3.2,12,c,a,0,4)
    elif k in {'lotus_leaf','nasturtium'}:
        if k=='lotus_leaf':
            _round(b,(0,6,0),30,c,a,True,6);b.tube([(0,-35,-5),(0,-10,-5),(0,6,-1)],1,a)
            b.tube([(20,-8,5),(29,-7,10),(24,3,16)],2,c)
        else:
            for pos,r in [((-13,-5,2),21),((16,16,-4),17),((14,-20,6),12)]:
                _round(b,pos,r,c,a,curl=3);b.tube([(-12,-34,-8),(pos[0],pos[1],pos[2]-2)],.65,rgb('B96951'))
    elif k in {'clover','oxalis'}:
        b.tube([(0,-36,0),(0,-7,0)],.8,a)
        for j in range(3):
            angle=j*math.tau/3;pos=(13*math.sin(angle),8+13*math.cos(angle),0)
            if k=='clover':_heart(b,pos,13,27,c,a,-angle)
            else:
                pts=[(0,0),(-16,22),(16,22)];q=_Builder(c);_outline(q,pts,(0,0,0),c,a,1,3);b.parts+=_copy_pose(q.finish(),(0,0,-angle),pos=(0,2,0))
    elif k in {'horse_chestnut','palm'}:
        b.tube([(0,-37,0),(0,-7,0)],1,wood)
        for j in range(7 if k=='horse_chestnut' else 17):
            n=7 if k=='horse_chestnut' else 17;angle=-1.25+j*2.5/(n-1)
            _blade(b,(0,-7,0),angle,5.4 if n==7 else 2.1,44-10*abs(angle),c,a,2 if n==7 else 0,4)
    elif k in {'ash','rowan','fern'}:
        b.tube([(-15,-35,0),(0,0,0),(15,35,0)],.9,wood)
        n=5 if k=='ash' else 8 if k=='rowan' else 10
        for j in range(n):
            t=j/(n-1);x=-13+t*25;y=-29+t*57;l=(23 if k=='ash' else 17)*(1-.55*t)
            for s in (-1,1):
                if k=='fern':
                    b.tube([(x,y,0),(x+s*l,y+10,0)],.3,a)
                    for m in range(7):_blade(b,(x+s*m*l/7,y+m*10/7,0),s*(.8 if m%2 else 1.8),1.2,8-m*.5,c,a,1,1)
                else:_blade(b,(x,y,0),s*.95,4 if k=='ash' else 3.3,l,c,a,2,3)
    elif k in {'pine','fir','rosemary'}:
        if k=='pine':
            b.tube([(-22,-30,0),(0,0,0),(19,30,0)],1.4,wood)
            for j in range(9):
                x=-18+j*4.2;y=-23+j*5.5
                for m in range(5):b.tube([(x,y,0),(x+(-1)**j*(7+m*2),y+20+m,(-2+m)*2)],.35,c if m%2 else a)
        elif k=='fir':
            b.tube([(0,-34,0),(0,34,0)],1,wood)
            for j in range(20):
                y=-29+j*3.1;w=18-j*.5
                for s in (-1,1):_blade(b,(0,y,0),s*1.4,1.1,w,c,a,0,1)
        else:
            for s in (-1,0,1):
                b.tube([(0,-32,0),(s*14,2,s*3),(s*19,30,s*4)],.7,wood)
                for j in range(10):
                    x=s*j*1.8;y=-22+j*5
                    for side in (-1,1):_blade(b,(x,y,s*3),side*1.1,.8,11,c,a,0,2)
    else:raise KeyError(k)
    poses={'oak':(.15,.18,.18),'lotus_leaf':(.5,-.1,-.12),'nasturtium':(.3,.2,.12),'monstera':(.1,-.28,.15),
           'clover':(.12,.3,-.1),'oxalis':(.15,-.2,.2),'ginkgo':(.08,-.25,-.1),'fern':(.1,.1,-.2)}
    parts=_copy_pose(b.finish(),poses.get(k,(.16,-.2,.08)))
    pts=np.concatenate([v[:,:3] for (v,i),t,m,r in parts]);lo=pts.min(0);hi=pts.max(0);mid=(lo+hi)/2;s=66/max(hi-lo)
    result=[]
    for (v,i),t,m,r in parts:
        v=v.copy();v[:,:3]=(v[:,:3]-mid)*s;result.append(((v,i),t,m,.76))
    return result
