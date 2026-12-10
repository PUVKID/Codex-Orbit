"""기존 현악기의 같은 두 원 몸통을 굴곡진 공명통·현·활·옆면으로 교체합니다."""
import math
import numpy as np
from types import MappingProxyType
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
from paleo_visual46 import rgb
from leaf_scenes46 import _outline
PALETTES={
 'violin':('A14B28','E7AD58'),'viola':('87526A','D49A7F'),
 'cello':('BA7833','E6BF79'),'bass':('745943','C5A573'),
 'guitar':('D7AF63','805031'),'ukulele':('32948F','C3C99A'),
 'mandolin':('A95436','E3AC6C'),'lute':('CC9C53','805A37')}
COLORS=MappingProxyType({k:'#'+v[0] for k,v in PALETTES.items()})

def _body(b,c,a,w,h,depth,kind):
    if kind=='bowed':points=[(-.2,-1),(-.65,-.96),(-.98,-.72),(-1,-.43),(-.83,-.24),(-.48,-.12),(-.5,.15),(-.84,.34),(-.83,.65),(-.55,.91),(0,1),(.55,.91),(.83,.65),(.84,.34),(.5,.15),(.48,-.12),(.83,-.24),(1,-.43),(.98,-.72),(.65,-.96),(.2,-1)]
    elif kind=='guitar':points=[(0,-1),(-.68,-.96),(-1,-.7),(-.98,-.4),(-.56,-.1),(-.68,.23),(-.77,.51),(-.55,.83),(-.18,1),(.2,.98),(.42,.47),(.70,.55),(.77,.19),(.53,-.1),(.99,-.47),(.93,-.74),(.63,-.96)]
    else:points=[(math.sin(t)*(1-.3*max(0,math.cos(t))),math.cos(t)) for t in np.linspace(0,math.tau,65)[:-1]]
    contour=[(x*w,y*h) for x,y in points];_outline(b,contour,(0,0,0),c,a,depth*.45,depth)
    b.tube([(x*w,y*h,depth*.12) for x,y in points]+[(points[0][0]*w,points[0][1]*h,depth*.12)],.45,a)
    for offset in (-.52,-.25,.24,.52):
        b.tube([(offset*w+math.sin(y*.2)*.35,y,depth*(1-(y/h)**2)*.7+.2) for y in np.linspace(-h*.78,h*.78,35)],.10,a)

def _neck(b,c,a,start,length,width,pegs=4,back=False):
    y,z=start;b.box((0,y+length/2,z),(width,length,2),c)
    if back:return
    b.box((0,y+length/2,z+1.25),(width*.8,length,1.2),rgb('2B282C'))
    b.ball((0,y+length+4,z),(width*.8,5,3),c)
    for j in range(pegs):
        s=(-1)**j;yy=y+length-3+j*2.4
        b.tube([(0,yy,z),(s*(width+3),yy,z)],.5,rgb('B9B29D'))
        b.ball((s*(width+3),yy,z),(1.4,.8,1.2),a)

def _strings(b,y0,y1,z,n=4,width=3):
    for j in range(n):
        x=(j-(n-1)/2)*width/max(1,n-1)
        b.tube([(x,y0,z),(x,0,z+1.2),(x,y1,z)],.14 if n>4 else .21,rgb('D9D4BD'))

def _fholes(b,x,y,z,c):
    for s in (-1,1):
        pts=[(s*(x+1),y+6,z),(s*(x-1),y+4,z),(s*(x+1),y-2,z),(s*(x-1),y-6,z)]
        b.tube(pts,.55,c)
        b.ball(pts[0],(1,.8,.35),c);b.ball(pts[-1],(1,.8,.35),c)

def geometry(spec,color,base_parts=None):
    k=spec.key;c,a=map(rgb,PALETTES[k]);dark=rgb('27272B');b=_Builder(c)
    if k in {'violin','viola','cello','bass'}:
        w,h,depth,neck={'violin':(13,20,3.2,26),'viola':(16,23,4.8,20),'cello':(17,28,5,32),'bass':(19,27,7,43)}[k]
        _body(b,c,a,w,h,depth,'bowed');_neck(b,c,a,(h-2,depth*.25),neck,3.5,4)
        b.box((0,-h*.63,depth+1),(4,h*.5,1),dark)
        b.box((0,-1,depth+2),(w*.58,1.4,1.3),a)
        _fholes(b,w*.47,1,depth*.8+.7,dark)
        _strings(b,-h*.82,h+neck-2,depth+2.7,4,3.4)
        if k in {'cello','bass'}:b.tube([(0,-h,0),(0,-h-17,0)],.55,rgb('B6C0C4'))
        else:b.ball((-7,-h*.78,depth*.9),(7,3,2),dark)
        # Each instrument is presented through a different scale and bow relation.
        if k=='violin':
            b.tube([(-25,-26,7),(24,37,7)],.6,rgb('805A36'));b.tube([(-23,-24,6),(25,36,6)],.24,rgb('E4D8B6'))
        elif k=='viola':
            b.tube([(-29,0,10),(27,0,10)],.8,rgb('916A47'));b.tube([(-27,-1.4,9),(26,-1.4,9)],.3,rgb('E4D8B6'))
        elif k=='cello':
            b.tube([(-28,-28,8),(-22,42,8)],.65,rgb('835734'))
            b.tube([(-26.5,-26,7),(-20.5,41,7)],.28,rgb('E4D8B6'))
        else:
            for j in range(8):
                t=j*math.tau/8;b.tube([(4*math.cos(t),h+neck+2+4*math.sin(t),2),(2*math.cos(t),h+neck+2+2*math.sin(t),3)],.5,a)
    elif k in {'guitar','ukulele'}:
        w,h,depth,neck=(18,26,4.5,35) if k=='guitar' else (16,19,5,22)
        _body(b,c,a,w,h,depth,'guitar' if k=='guitar' else 'pear')
        _neck(b,c,a,(h-3,1),neck,4.2,6 if k=='guitar' else 4)
        b.ball((0,h*.15,depth+.3),(6,6,.5),dark)
        b.ring((0,h*.15,depth+.8),6.8,.45,a,axis='z')
        b.box((0,-h*.53,depth+1),(12,3,2),rgb('644434'))
        _strings(b,-h*.56,h+neck-4,depth+2,6 if k=='guitar' else 4,5)
        for j in range(10):b.tube([(-1.7,h+j*neck/12,3),(1.7,h+j*neck/12,3)],.16,rgb('C9C2AB'))
        if k=='guitar':
            b.mesh([(6,4,5),(13,4,4),(9,-10,5),(5,-8,5)],(0,1,2,0,2,3),rgb('71412F'))
        else:
            b.tube([(-14,-8,0),(-25,-1,-3),(-18,22,-3),(2,37,-3)],1.2,a)
    elif k=='mandolin':
        _body(b,c,a,17,23,6,'pear');_neck(b,c,a,(20,1),30,3.5,8)
        _fholes(b,8,0,5.8,dark);b.box((0,-4,7),(12,1.5,1.5),a)
        _strings(b,-18,46,8,8,4.4)
        b.box((0,-20,7),(7,4,1.2),rgb('B7B9A6'))
        b.tube([(-16,-10,-2),(-22,11,-1),(-13,25,0)],.8,a)
    else:
        # Deep, ribbed pear-shaped bowl is shown from its back instead of another front guitar.
        b.ball((0,0,0),(20,28,15),c);b.box((0,34,0),(5,32,3),a)
        b.box((0,53,-5),(5,16,3),c,angle=.35)
        for j in range(11):
            t=-1.35+j*.27
            b.tube([(20*math.sin(t)*math.sin(u),28*math.cos(u),15*math.cos(t)*math.sin(u)) for u in np.linspace(.12,math.pi-.12,55)],.45,a)
        for j in range(6):b.ball(((-1)**j*4,49+j*2,-5),(1.7,.8,1.2),dark)
    poses={'violin':(.18,-.2,-.48),'viola':(.3,.6,.25),'cello':(.13,-.4,.05),'bass':(.35,-.1,-.4),
           'guitar':(.3,-.25,-.25),'ukulele':(.2,.15,.65),'mandolin':(.1,-.4,.3),'lute':(.15,.45,-.3)}
    parts=_copy_pose(b.finish(),poses[k]);pts=np.concatenate([v[:,:3] for (v,i),t,m,r in parts]);lo=pts.min(0);hi=pts.max(0);mid=(lo+hi)/2;s=66/max(hi-lo)
    out=[]
    for (v,i),t,m,r in parts:
        v=v.copy();v[:,:3]=(v[:,:3]-mid)*s;out.append(((v,i),t,m,.5))
    return out
