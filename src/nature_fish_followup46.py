"""Seven existing fishes: individually posed anatomical sculptures, work only.

The four parent-owned ray/shark silhouettes are intentionally excluded.
No species identities, dates, source definitions or registry entries change.
"""
import math
from types import MappingProxyType
import numpy as np
from decade_nature46 import _Sculpt
from fruit_surface import surface_tube

REVISION='46.fish.followup.1'
COLORS=MappingProxyType({'salmon':'#6D8950','trout':'#4B9E96','tuna':'#18538D','swordfish':'#276B80','marlin':'#274F9E','pufferfish':'#B6A43F','porcupinefish':'#A77B4B'})
NOT_OWNED=frozenset({'hammerhead','sawfish','manta','stingray'})

def rgb(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in (1,3,5))
INK=rgb('#172C3A');CREAM=rgb('#DFDBB6');SILVER=rgb('#ABCAC7');WHITE=rgb('#E9E8D5')

def eye(s,p,r=1.4,iris='#D4BE71'):
    x,y,z=p;s.ell((x,y,z),(r*1.32,r*1.32,r*.65),rgb(iris));s.ell((x+.15,y,z+r*.5),(r*.78,r*.88,r*.42),INK)
    s.ell((x-r*.20,y+r*.35,z+r*.81),(r*.22,r*.22,r*.12),WHITE)

def tapered(s,pts,rs,c):
    pp=np.array(pts,float);v,ix=surface_tube(pp,1,sides=12)
    for i,p in enumerate(pp):v[i*12:(i+1)*12,:3]=p+(v[i*12:(i+1)*12,:3]-p)*rs[i]
    s.add((v,ix),c)

def loft(s,controls,back,side,belly):
    """Continuous curved fish trunk with authored anatomical cross sections.

    Controls are x,y,z,height,depth. Separate longitudinal material sectors
    retain a real dark dorsal surface, coloured flanks and pale ventrum.
    """
    cc=np.array(controls,float);rows=[]
    for i in range(len(cc)-1):
        p0=cc[max(0,i-1)];p1=cc[i];p2=cc[i+1];p3=cc[min(len(cc)-1,i+2)]
        for t in np.linspace(0,1,10,endpoint=False):
            v=.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t*t*t)
            v[3:]=np.maximum(v[3:],.35);rows.append(v)
    rows.append(cc[-1]);rows=np.array(rows);rings=[];norms=[]
    for i,p in enumerate(rows):
        tangent=rows[min(i+1,len(rows)-1),:3]-rows[max(i-1,0),:3];tangent/=np.linalg.norm(tangent)
        u=np.cross((0,0,1),tangent);u/=np.linalg.norm(u);v=np.cross(tangent,u)
        rr=[];nn=[]
        for a in np.linspace(0,math.tau,33):
            off=u*math.cos(a)*p[3]+v*math.sin(a)*p[4];n=u*math.cos(a)/p[3]+v*math.sin(a)/p[4];n/=np.linalg.norm(n)
            rr.append(p[:3]+off);nn.append(n)
        rings.append(rr);norms.append(nn)
    rings=np.array(rings);norms=np.array(norms)
    for sector in range(8):
        start=sector*4;pos=rings[:,start:start+5,:].reshape(-1,3);nor=norms[:,start:start+5,:].reshape(-1,3);ix=[]
        for i in range(len(rows)-1):
            for j in range(4):
                a=i*5+j;ix.extend((a,a+1,a+5,a+1,a+6,a+5))
        a=(sector+.5)*math.tau/8;c=back if math.cos(a)>.45 else belly if math.cos(a)<-.4 else side
        s.add((np.column_stack((pos,nor)).astype('f4'),np.array(ix,'u4')),c)
    # Small end caps prevent an open tail/pout from becoming a dark tunnel.
    for p in (rows[0],rows[-1]):s.ell(tuple(p[:3]),(max(.5,p[3]*.6),p[3],p[4]),side)

def fin(s,outline,c,rays=None,root=None):
    s.fin(outline,.7,c)
    if rays and root:
        for tip in rays:s.rod([root,tip],.28,tuple(min(1,x*1.28+.015) for x in c))

def salmon(s):
    olive=rgb('#657E42');red=rgb('#C45555');light=rgb('#D5D2A4');dark=rgb('#344C43')
    # Upstream leap: a deep C-curve, adipose fin and the breeding jaw hook.
    loft(s,[(-23,-24,0,2,2),(-27,-10,0,4,3),(-19,8,0,6.5,4.5),(-3,19,0,7.5,5.5),(13,18,0,6,5),(25,9,0,3,3)],olive,red,light)
    fin(s,[(-24,-23,0),(-38,-31,0),(-25,-32,0),(-11,-39,0),(-20,-24,0)],dark)
    fin(s,[(-19,14,0),(-15,31,0),(-4,30,0),(1,23,0)],olive,rays=[(-15,29,0),(-9,29,0),(-4,28,0)],root=(-15,16,0))
    fin(s,[(-29,-7,0),(-34,-1,0),(-26,1,0)],red)
    fin(s,[(9,14,4),(1,2,9),(15,8,4)],red)
    tapered(s,[(19,7,1),(28,4,1),(30,7,1),(27,9,1)],[2.5,2,1.1,.4],olive)
    s.rod([(19,9,3),(25,7,3),(29,7,2)],.55,INK);eye(s,(22,14,3),1.35)
    s.rod([(10,22,4),(12,17,5),(14,11,4)],.65,dark)
    for x,y,z in [(-20,6,4),(-15,14,4),(-10,20,3),(-3,24,3),(5,24,3),(12,21,4),(16,18,4)]:s.ell((x,y,z),(1,.7,.45),dark)

def trout(s):
    back=rgb('#34776F');silver=rgb('#A3C5B7');rose=rgb('#D34E82');dark=rgb('#28453C')
    # Slanting S turn with a continuous rose flank and spotted caudal fan.
    loft(s,[(-27,19,0,2,2),(-16,12,0,4,3),(-4,2,0,7.5,5),(9,-6,0,7,5),(24,-8,0,4,3)],back,silver,rgb('#D8D9B4'))
    s.rod([(-22,16,2.5),(-14,11,3.5),(-4,2,5.2),(9,-6,5.2),(20,-8,3.5)],1.15,rose)
    fin(s,[(-26,19,0),(-39,26,0),(-32,17,0),(-37,6,0),(-24,16,0)],rose)
    fin(s,[(-7,10,0),(-9,23,0),(5,16,0),(7,3,0)],back)
    fin(s,[(-22,20,0),(-24,26,0),(-17,24,0)],rose)
    fin(s,[(9,-6,4),(-1,-20,11),(13,-12,3)],rose)
    fin(s,[(-4,-5,0),(-15,-14,0),(-1,-12,0)],back)
    for j in range(37):
        x=-22+(j*7)%41;y=3-((x+3)*.46)+math.sin(j*2.4)*4;z=3+2*math.sin((x+22)*math.pi/41)
        s.ell((x,y,z),(.55,.65,.35),dark)
    for x,y in [(-34,23),(-35,20),(-33,14),(-34,11),(-30,20),(-29,15)]:s.ell((x,y,.9),(.6,.7,.35),dark)
    eye(s,(22,-5,3),1.2);s.rod([(18,-3,3),(17,-8,4),(20,-12,3)],.55,dark);s.rod([(25,-8,2),(28,-9,2)],.4,INK)

def tuna(s):
    blue=rgb('#184F8C');back=rgb('#142F5B');silver=rgb('#AAC7CE');yellow=rgb('#D8B140')
    # Foreshortened banking sprint: deep barrel, narrow peduncle, crescent tail.
    loft(s,[(-31,25,-8,1.7,1.8),(-21,20,-6,4.8,4),(-8,10,-2,10,8),(9,-4,5,12,10),(23,-12,7,5,6),(27,-12,7,1.8,2)],back,blue,silver)
    fin(s,[(-31,25,-8),(-32,42,-8),(-39,31,-8),(-49,18,-8),(-33,21,-8)],back)
    fin(s,[(-11,19,-2),(-14,34,-2),(-3,27,0),(6,9,2)],back)
    fin(s,[(8,0,14),(-10,-12,26),(0,4,13)],blue)
    fin(s,[(13,-8,-3),(6,-19,-13),(18,-12,0)],blue)
    for j in range(7):
        x=-27+j*2.6;y=23-j*1.5
        fin(s,[(x,y+3,-4),(x-2,y+7,-4),(x+3,y+3,-4)],yellow)
        fin(s,[(x,y-3,-4),(x-4,y-7,-4),(x+2,y-4,-4)],yellow)
    eye(s,(22,-7,12),1.3,iris='#D2BE85');s.rod([(21,-14,12),(27,-13,10)],.6,INK)
    s.rod([(12,4,13),(15,-6,15),(13,-15,13)],.7,rgb('#526F8C'))
    for j in range(6):s.rod([(-9+j*4,5-j*2,8),(-5+j*4,1-j*2,10)],.35,silver)

def swordfish(s):
    back=rgb('#244E64');flank=rgb('#468DA4');belly=rgb('#B8C9B7')
    # Head-and-rostrum portrait: flat wide sword, large eye, short rigid dorsal.
    loft(s,[(-30,-14,-3,14,9),(-18,-2,-1,13,9),(-2,6,0,9,7),(14,6,0,5,4),(20,5,0,1.5,2)],back,flank,belly)
    fin(s,[(15,7,0),(57,18,0),(20,3,0)],rgb('#8EBAB8'))
    s.rod([(19,5,1.2),(48,14,1.2)],.35,back)
    fin(s,[(-23,10,-2),(-24,34,-2),(-13,25,-2),(-3,15,-1)],back)
    fin(s,[(-9,-5,6),(-26,-26,10),(-3,-11,4)],back)
    eye(s,(8,10,6),2.2,iris='#B7D0C3')
    s.rod([(12,4,5),(19,1,3),(29,7,1)],.65,INK)
    s.rod([(-1,12,7),(-7,5,9),(-6,-7,8)],.7,rgb('#2C677D'))
    # Adult swordfish have no pelvic fins; no marlin-style ventral pair added.

def marlin(s):
    back=rgb('#173469');blue=rgb('#2865A9');silver=rgb('#93BBC6');stripe=rgb('#57B3D0')
    # A steep downward attack: curved trunk, circular bill, striped flank.
    loft(s,[(-24,29,-2,1.4,1.6),(-17,22,-1,3.7,3),(-7,14,0,5.3,4),(5,4,0,6.3,5),(13,-8,0,5,4),(15,-17,0,1.5,2)],back,blue,silver)
    tapered(s,[(15,-16,0),(21,-31,0),(24,-45,0)],[1.4,.85,.22],back)
    fin(s,[(-24,29,-2),(-40,31,-2),(-30,25,-2),(-30,16,-2),(-22,26,-2)],back)
    fin(s,[(-14,24,-1),(-29,31,-1),(-24,12,-1),(-3,9,-1),(8,-1,-1)],blue)
    fin(s,[(7,-1,4),(27,5,10),(14,-8,4)],back)
    s.rod([(10,-9,0),(23,-5,-3)],.65,back)
    for x,y,z in [(-15,23,3),(-10,18,4),(-5,14,4),(0,9,5),(5,4,5),(9,-1,4.5)]:s.rod([(x-2,y+3,z),(x+3,y-3,z+.4)],.7,stripe)
    eye(s,(15,-10,3),1.2);s.rod([(11,-9,4),(11,-14,4),(15,-16,2)],.55,INK)

def puffer(s):
    back=rgb('#737C26');gold=rgb('#C3AD3C');belly=rgb('#E1D694');dark=rgb('#465528')
    # Uninflated cruising pear profile, compact beak and little fluttering fins.
    loft(s,[(-28,-5,0,1.3,1.4),(-18,0,0,4,3),(-6,3,0,11,8),(8,0,0,13,10),(20,-5,0,7,6),(26,-7,0,2,2)],back,gold,belly)
    fin(s,[(-27,-5,0),(-39,0,0),(-41,-12,0),(-29,-10,0)],dark)
    fin(s,[(-15,6,0),(-21,14,0),(-11,13,0),(-6,9,0)],dark)
    fin(s,[(-15,-6,0),(-22,-15,0),(-9,-12,0)],dark)
    fin(s,[(10,-1,9),(0,-12,16),(6,-17,15),(15,-5,9)],rgb('#AB9655'),rays=[(1,-11,16),(5,-15,16),(9,-12,13)],root=(11,-3,10))
    for x,y in [(-12,7),(-6,10),(1,11),(8,10),(13,7),(-13,0),(-7,4),(0,5),(6,4),(11,1),(-4,-3),(2,-4),(8,-5)]:
        z=6 if x<0 else 9;s.ell((x,y,z),(1.2,1.1,.45),dark)
    eye(s,(20,0,6),1.7);s.ell((27,-7,1),(2.3,2.8,2),CREAM)
    s.rod([(26,-8,3),(29,-8,2)],.45,INK);s.rod([(17,-5,7),(16,-9,7)],.6,dark)

def porcupine(s):
    ochre=rgb('#A97943');spine=rgb('#DBC695');shade=rgb('#704B31');belly=rgb('#D6C78E')
    # A balloon inflated on a diagonal, with a distinct beak and 3D long spines.
    s.ell((-3,2,0),(19,22,17),ochre);s.ell((1,-9,10),(15,12,7),belly)
    tapered(s,[(-18,7,-9),(-27,17,-9),(-31,23,-8)],[3.5,2.2,1.2],ochre)
    fin(s,[(-30,23,-8),(-37,34,-8),(-42,26,-8),(-34,17,-8)],shade)
    for j in range(62):
        y=1-2*(j+.5)/62;a=j*2.399963;r=math.sqrt(max(0,1-y*y));n=np.array([r*math.cos(a),y,r*math.sin(a)])
        # Keep long spines out of the actual beak/eye field.
        if n[2]>.48 and n[0]>.12 and -.75<n[1]<.55:continue
        p=np.array([-3,2,0])+n*np.array([18,21,16]);tip=p+n*(5+j%3*1.5)
        tapered(s,[tuple(p),tuple(p+(tip-p)*.72),tuple(tip)],[.65,.33,.10],spine if j%3 else shade)
    fin(s,[(-4,-6,16),(-16,-15,24),(-7,-20,20),(1,-10,16)],shade)
    eye(s,(13,5,13),2.3,iris='#C9AD70');eye(s,(1,8,17),1.7,iris='#C9AD70')
    s.ell((14,-7,15),(5,4,3),CREAM);s.rod([(10,-7,18),(18,-7,17)],.65,INK)
    s.rod([(14,-4,18),(14,-10,18)],.35,shade)
    for x,y,z in [(-13,12,12),(-10,4,16),(-16,-4,12),(-2,17,12),(7,16,11)]:s.ell((x,y,z),(1.5,1.3,.5),shade)

BUILDERS={'salmon':salmon,'trout':trout,'tuna':tuna,'swordfish':swordfish,'marlin':marlin,'pufferfish':puffer,'porcupinefish':porcupine}
DESIGN_NOTES={
 'salmon':'Upstream C-curve leap; hooked breeding jaw, adipose fin, olive dorsal surface and red flank.',
 'trout':'Oblique S-turn; rose lateral stripe and spotted body/caudal fin, slender tapering trunk.',
 'tuna':'Banking foreshortened barrel; crescent caudal fin, narrow peduncle, small yellow finlets and foil pectoral fins.',
 'swordfish':'Head/flat-rostrum portrait with large eye and short rigid dorsal; no pelvic fins.',
 'marlin':'Steep downward strike with curved trunk, round bill, tall anterior dorsal and illuminated blue vertical flank bars.',
 'pufferfish':'Uninflated cruising pear profile, small fluttering pectorals, beak and short mottled skin.',
 'porcupinefish':'Diagonal inflated balloon; long radial three-dimensional spines, beak and curled tail.'}

def geometry(spec,color,base_parts=None):
    if spec.key not in BUILDERS:return base_parts
    s=_Sculpt(color);BUILDERS[spec.key](s)
    xyz=np.concatenate([p[0][0][:,:3] for p in s.parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)*.5;scale=62/max(hi-lo)
    for (v,ix),c,m,r in s.parts:v[:,:3]=(v[:,:3]-center)*scale
    return s.parts
