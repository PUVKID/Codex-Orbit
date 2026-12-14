"""나머지 기존 악기도 실제 연주부·공명통·지지 구조가 읽히는 입체 구도로 교체합니다."""
import math
import numpy as np
from types import MappingProxyType
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
from paleo_visual46 import rgb
_DATA='''
flute|85ACBF|DCE7DF
recorder|D3AF69|77543B
clarinet|233C42|B6C9C5
oboe|68432F|D1B078
bassoon|A0522E|D7B47B
saxophone|C59A37|E6CF79
trumpet|CDA83D|EBD997
trombone|B9874D|D5D6BD
horn|BFA045|E4CE85
tuba|AA713C|D9B36C
harp|C9A33E|3B827E
lyre|B5754E|D9B67A
piano|203044|EDE5D2
accordion|B13D64|D8AF6D
xylophone|3F99AE|CD7853
marimba|A65333|CF9B51
kalimba|4776A5|D0B47F
snare|277BA8|D8DCCF
bongo|BB773B|66A79D
timpani|A46E44|E5C996
tambourine|C54B6E|E0C88D
triangle|9AACD0|DCD9B6
handbell|CDAE4F|55556A
'''
PALETTES={k:(a,b) for k,a,b in (line.split('|') for line in _DATA.strip().splitlines())}
COLORS=MappingProxyType({k:'#'+p[0] for k,p in PALETTES.items()})

def _bell(b,pos,r,l,c,angle=0):
    q=_Builder(c);q.profile([(r*.23,0),(r*.29,l*.35),(r*.5,l*.72),(r,l),(r*.83,l),(r*.39,l*.71),(r*.16,0)],color=c)
    b.parts+=_copy_pose(q.finish(),(0,0,angle),pos=pos)

def _button(b,pos,r,c):
    b.ball(pos,(r,r,.6),c)

def _keys(b,x,y,length,n,c,wide=3):
    for j in range(n):
        yy=y+j*length/max(1,n-1);b.tube([(x-1,yy,2),(x+wide,yy,3)],.25,c);_button(b,(x+wide,yy,3.7),1.3,c)

def _woodwind(b,k,c,a,dark,silver):
    if k=='flute':
        b.tube([(-38,0,0),(37,0,0)],2.2,c)
        for j in range(15):
            x=-24+j*3.6;_button(b,(x,1,2.4),1.35,silver)
            if j%3==0:b.tube([(x,0,0),(x,5,2)],.3,silver)
        b.ball((-30,0,2),(3,1.6,.3),dark);b.tube([(29,0,0),(29,-7,0)],.5,silver)
        b.tube([(-27,-6,1),(13,-6,1)],.45,silver)
    elif k=='recorder':
        b.profile([(0,-34),(3,-34),(4,-30),(3,-23),(2.8,17),(4,23),(3,30),(1.8,37),(0,37)],color=c)
        for y in (-20,-13,-6,1,8,15):_button(b,(0,y,3),1.1,dark)
        b.box((0,25,3),(2,3,1),dark)
        for y in (-23,19):b.ring((0,y,0),3.1,.45,a)
    elif k in {'clarinet','oboe'}:
        b.tube([(0,-28,0),(0,28,0)],2.7,c)
        _bell(b,(0,-28,0),7 if k=='clarinet' else 4,12,c,math.pi)
        for y in (-18,1,21):b.ring((0,y,0),3,.5,silver if k=='clarinet' else a)
        _keys(b,0,-21,41,12,silver,3.8)
        if k=='clarinet':
            b.tube([(0,26,0),(-1,35,0)],2,dark);b.box((-1,33,1.5),(3,7,1),a)
        else:
            b.tube([(0,27,0),(0,37,0)],.8,a);b.blade((0,37,0),0,1,7,a,0)
    else:
        b.tube([(-8,-30,0),(-10,22,0)],3,c);b.tube([(5,-30,0),(5,31,0)],4,c)
        b.tube([(-8,-30,0),(-5,-35,0),(3,-35,0),(5,-30,0)],3.5,c)
        _bell(b,(5,23,0),5,10,c)
        b.tube([(-10,21,0),(-21,29,0),(-26,25,0)],.8,silver)
        _keys(b,5,-23,45,14,silver,4.5)
        for y in (-25,-3,19):b.tube([(-12,y,0),(9,y,0)],.45,silver)

def _brass(b,k,c,a,silver):
    if k=='trumpet':
        b.tube([(-29,-4,0),(15,-4,0),(20,0,0),(15,4,0),(-19,4,0)],2,c)
        _bell(b,(14,-4,0),10,18,c,-math.pi/2)
        b.tube([(-19,4,0),(-29,10,0),(-40,10,0)],1.3,c)
        for j in range(3):
            x=-7+j*7;b.tube([(x,-10,0),(x,12,0)],2.1,c);b.tube([(x,12,0),(x,17,0)],.7,silver);b.ball((x,17,0),(3,.65,2),a)
    elif k=='trombone':
        b.tube([(-12,30,0),(-13,-28,0),(-7,-35,0),(0,-28,0),(0,30,0)],1.7,c)
        b.tube([(0,24,0),(9,30,0),(18,24,0)],1.8,c)
        _bell(b,(18,21,0),10,18,c)
        for y in (-14,22):b.tube([(-14,y,0),(1,y,0)],.7,a)
        b.tube([(-12,32,0),(-20,37,0)],1.1,silver)
    elif k=='saxophone':
        b.tube([(-7,25,0),(-5,7,0),(0,-20,0),(9,-27,0),(20,-20,0),(21,-7,0)],3,c)
        _bell(b,(21,-12,0),11,19,c,-.15)
        b.tube([(-7,25,0),(-10,35,0),(-20,38,0),(-26,31,0)],1.7,c)
        b.tube([(-26,31,0),(-29,27,0)],1.4,rgb('333238'))
        _keys(b,-5,-18,43,13,silver,4.5)
        for j in range(4):b.tube([(5+j*3,-20+j*3,0),(11+j*2,-12+j*3,1)],.4,a)
    elif k=='horn':
        for rad in (15,20,25):b.tube([(rad*math.cos(t)-7,rad*math.sin(t)-2,0) for t in np.linspace(.2,math.tau+1.1,85)],1.5,c)
        b.tube([(5,21,0),(15,30,0),(24,28,0)],2,c);_bell(b,(20,28,0),12,17,c,-.9)
        for j in range(3):
            x=-14+j*7;b.tube([(x,-7,3),(x,12,3)],1.3,c);_button(b,(x,6,6),2,silver)
        b.tube([(-22,16,0),(-29,25,0),(-37,27,0)],1.1,c)
    else:
        b.tube([(-18,20,0),(-21,-18,0),(-11,-29,0),(8,-28,0),(19,-17,0),(19,22,0)],4,c)
        b.tube([(-8,20,3),(-11,-14,3),(0,-20,3),(8,-13,3),(8,16,3)],2.3,c)
        _bell(b,(19,18,0),14,18,c)
        for j in range(3):
            x=-10+j*8;b.tube([(x,-8,7),(x,15,7)],2,c);b.tube([(x,15,7),(x,20,7)],.6,silver);b.ball((x,20,7),(2.3,.6,2),a)
        b.tube([(-18,19,0),(-27,25,0),(-32,22,0)],1.2,c)

def _keyboard(b,k,c,a,dark,silver):
    if k=='piano':
        # Open curved body, separated keyboard, soundboard, strings, prop and three legs.
        b.ball((0,1,-2),(29,9,23),c);b.box((-6,-1,16),(47,12,16),c)
        b.box((-4,5,24),(49,2,15),a)
        for j in range(25):
            x=-27+j*1.9;b.box((x,6,27),(1.7,1.7,10),a)
            if j%7 not in (2,6):b.box((x+.8,7.2,23),(1,1.2,6),dark)
        for j in range(18):b.tube([(-20+j*2,10,-15),(-16+j*1.5,10,12)],.12,rgb('B59B63'))
        q=_Builder(c);q.ball((0,0,0),(29,1.4,24),c);b.parts+=_copy_pose(q.finish(),(.65,0,.06),pos=(0,24,-13))
        b.tube([(19,9,-4),(19,30,-17)],.75,a)
        for x,z in [(-22,18),(19,14),(8,-19)]:b.tube([(x,-4,z),(x,-30,z)],2.2,c);b.ball((x,-30,z),(3,1,2),silver)
        b.box((0,-24,17),(15,1,7),rgb('BDA255'))
    elif k=='accordion':
        b.box((-20,0,0),(15,43,18),c);b.box((20,0,0),(14,43,18),c)
        for j in range(15):
            x=-12+j*1.65;b.box((x,0,0),(1.2,39,19 if j%2 else 23),a if j%2 else dark)
        for j in range(16):
            y=-19+j*2.45;b.box((-22,y,10),(10,2.1,1.4),rgb('E7DCC5'))
            if j%7 not in (2,6):b.box((-20,y+.8,11),(5,1.1,1),dark)
        for j in range(8):
            for m in range(3):_button(b,(17+m*3,-16+j*4,10),.75,a)
        for s in (-1,1):b.tube([(s*25,13,-2),(s*35,8,-4),(s*35,-11,-4),(s*25,-15,-2)],1,c)
    elif k in {'xylophone','marimba'}:
        n=13 if k=='xylophone' else 17
        for j in range(n):
            x=-30+j*60/(n-1);length=20-j*.6 if k=='xylophone' else 31-j*.9
            tint=a if k=='marimba' else (c if j%3 else a)
            b.box((x,4,0),(3.1,2,length),tint)
            if k=='marimba':
                b.tube([(x,1,-length*.3),(x,-13-length*.3,-length*.3)],1.3,rgb('B68C41'))
        for z in (-6,6):b.tube([(-34,0,z),(34,0,z)],1.3,dark)
        if k=='marimba':
            for x in (-28,28):
                for z in (-9,9):b.tube([(x,0,z),(x,-29,z)],1.4,c)
        else:
            b.box((0,-3,0),(71,4,27),dark)
            b.tube([(-15,8,-14),(12,8,-14)],.8,a);b.ball((12,8,-14),(3,3,3),c)
    else:
        b.box((0,0,0),(40,49,9),c);b.ball((0,-5,5),(6,6,.4),dark)
        b.box((0,11,7),(35,3,4),a);b.box((0,4,8),(35,2,3),silver)
        for j in range(13):
            x=-15+j*2.5;length=19-abs(j-6)*1.4;b.box((x,10-length/2,9),(1.6,length,1.2),silver)
        b.ring((0,-5,5.6),6.8,.4,a,axis='z')

def _percussion(b,k,c,a,dark,silver):
    if k=='triangle':
        b.tube([(-27,-22,0),(0,28,0),(28,-22,0),(-17,-22,0)],1.2,c)
        b.tube([(-1,28,0),(-1,35,0),(3,38,0),(6,34,0),(1,28,0)],.4,rgb('D8CEB4'))
        b.tube([(-35,0,7),(24,-8,7)],.8,silver);b.box((-33,0,7),(6,3,3),a)
    elif k=='handbell':
        b.profile([(0,-23),(23,-23),(21,-21),(16,-14),(9,4),(6,10),(3,11),(0,11)],color=c)
        b.tube([(0,9,0),(0,33,0)],3,a);b.ball((0,34,0),(4,3,4),a)
        b.tube([(0,0,0),(0,-25,0)],.7,dark);b.ball((0,-25,0),(3,4,3),dark)
    elif k=='timpani':
        b.profile([(0,-26),(10,-24),(21,-15),(27,-1),(28,7),(0,7)],color=c)
        b.ball((0,8,0),(26,.8,26),a);b.ring((0,8,0),28,1,silver)
        for j in range(8):
            t=j*math.tau/8;b.tube([(28*math.cos(t),8,28*math.sin(t)),(25*math.cos(t),-5,25*math.sin(t))],.6,silver)
        for t in (0,2.1,4.2):b.tube([(14*math.cos(t),-19,14*math.sin(t)),(27*math.cos(t),-36,27*math.sin(t))],1.3,silver)
        b.box((0,-33,23),(9,3,14),dark)
    elif k=='bongo':
        for pos,r,h in [((-16,0,0),15,25),((17,4,3),12,20)]:
            q=_Builder(c);q.profile([(0,-h),(r*.75,-h),(r,0),(0,0)],color=c);q.ball((0,.8,0),(r,.7,r),a)
            for j in range(8):
                t=j*math.tau/8;q.tube([(r*math.cos(t),-2,r*math.sin(t)),(r*.8*math.cos(t),-h*.85,r*.8*math.sin(t))],.5,silver)
            b.parts+=_copy_pose(q.finish(),(.2,0,.1),pos=pos)
        b.box((0,-10,0),(10,4,6),dark)
    else:
        r,h=(26,14) if k=='snare' else (29,6)
        b.profile([(0,-h/2),(r,-h/2),(r,h/2),(0,h/2)],color=c);b.ball((0,h/2+.5,0),(r-1,.5,r-1),a)
        for y in (-h/2,h/2):b.ring((0,y,0),r,1,silver)
        for j in range(10):
            t=j*math.tau/10;x=r*math.cos(t);z=r*math.sin(t)
            if k=='snare':b.tube([(x,-h/2,z),(x,h/2,z)],.8,silver)
            else:
                for y in (-2,1):b.ball((x,y,z),(3,.5,3),silver)
        if k=='snare':
            for s in (-1,1):b.tube([(s*10,10,-16),(s*24,10,17)],.65,rgb('C4A172'))

def geometry(spec,color,base_parts=None):
    k=spec.key;c,a=map(rgb,PALETTES[k]);dark=rgb('28313A');silver=rgb('C1D2D3');b=_Builder(c)
    if k in {'flute','recorder','clarinet','oboe','bassoon'}:_woodwind(b,k,c,a,dark,silver)
    elif k in {'saxophone','trumpet','trombone','horn','tuba'}:_brass(b,k,c,a,silver)
    elif k in {'piano','accordion','xylophone','marimba','kalimba'}:_keyboard(b,k,c,a,dark,silver)
    elif k in {'harp','lyre'}:
        if k=='harp':
            b.tube([(-27,-28,0),(-29,-13,0),(-24,18,0),(-16,34,0)],2.6,c)
            b.tube([(-16,34,0),(0,30,0),(24,13,0)],2,c)
            b.tube([(-27,-28,0),(24,13,0)],4,a)
            for j in range(15):
                t=j/14;x=-23+t*43;y=-25+t*35;top=34-t*19;b.tube([(x,y,1),(x,top,1)],.18,silver)
            b.box((-25,-31,0),(18,4,15),c)
        else:
            b.ball((0,-21,0),(22,13,9),c)
            for s in (-1,1):b.tube([(s*18,-16,0),(s*25,8,0),(s*20,29,0),(s*11,35,0)],2.5,c)
            b.tube([(-23,23,0),(23,23,0)],2,a)
            for j in range(9):x=-15+j*3.75;b.tube([(x,-17,9),(x,22,1)],.23,silver)
            b.ball((0,-20,9),(6,5,.4),dark)
    else:_percussion(b,k,c,a,dark,silver)
    poses={'flute':(.2,-.1,-.25),'recorder':(.2,-.3,.3),'clarinet':(.1,-.2,-.1),'oboe':(.15,.3,.5),
           'bassoon':(.2,-.3,-.2),'saxophone':(.15,-.3,.12),'trumpet':(.2,-.2,.2),'trombone':(.15,.15,-.25),
           'horn':(.2,-.3,.15),'tuba':(.3,.2,-.1),'piano':(.7,-.35,0),'accordion':(.16,-.25,.12),
           'xylophone':(.7,.2,-.3),'marimba':(.65,-.3,.12),'kalimba':(.1,-.2,.2),'timpani':(.55,-.3,.12),
           'snare':(.65,-.2,-.2),'bongo':(.65,.1,.1),'tambourine':(.7,.2,.35),'handbell':(.25,-.25,.4),
           'harp':(.15,-.2,-.15),'lyre':(.15,.2,.1),'triangle':(.1,.1,.1)}
    parts=_copy_pose(b.finish(),poses[k]);pts=np.concatenate([v[:,:3] for (v,i),t,m,r in parts]);lo=pts.min(0);hi=pts.max(0);mid=(lo+hi)/2;s=66/max(hi-lo)
    out=[]
    for (v,i),t,m,r in parts:
        v=v.copy();v[:,:3]=(v[:,:3]-mid)*s;out.append(((v,i),t,.15 if k in {'handbell','horn','trumpet','trombone','tuba','saxophone'} else m,.42))
    return out
