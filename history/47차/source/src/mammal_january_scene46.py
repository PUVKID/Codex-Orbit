"""January mammals: authored whole-body anatomy, not a shared portrait template."""
import math
import numpy as np
from dataclasses import replace
from types import MappingProxyType
import nature_visual46 as base
from decade_objects_b02_46 import _Builder
VERSION='46.visual.2'
# key|hide|underside/horn|marking|pose|torso x,y,vertical radius,lateral radius|neck sweep x,y,z,r|head loft|four individually articulated limbs (shoulder/knee/ankle)
ROWS=r"""
elephant|85878A|DFD3AE|4D5356|.02,.12,.29|-39,18,7,8/-29,21,22,17/-7,23,26,20/15,24,25,20/31,23,16,15|25,24,0,13/34,29,0,15|25,31,10,12/35,32,17,15/46,26,15,13/52,22,7,9|20,15,-12/23,-10,-12/25,-32,-12;21,15,12/17,-10,14/13,-30,15;-25,14,-12/-28,-9,-12/-32,-31,-12;-25,14,12/-24,-8,13/-19,-27,14
 giraffe|D9AD57|F0DEB8|855031|.01,.06,-.31|-27,26,5,6/-19,29,13,10/0,31,15,12/19,34,15,12/26,35,8,8|18,35,0,8/22,50,0,7/27,67,0,5/33,81,0,4|29,83,4,4/36,84,6,5/47,80,4,4/51,79,2,3|18,26,-7/23,-5,-8/24,-36,-8;18,26,7/15,-5,9/10,-32,9;-18,24,-7/-20,-7,-8/-20,-35,-8;-18,24,7/-23,-5,8/-31,-33,8
rhinoceros|8C9084|C3B28E|454C44|-.01,.10,.35|-38,12,7,8/-26,16,20,15/-5,20,24,18/15,20,25,18/28,13,17,14|23,11,0,12/31,9,0,13|27,14,12,11/38,10,12,11/49,4,7,8/55,2,4,6|18,10,-11/22,-11,-12/24,-28,-12;19,10,11/17,-10,13/12,-27,14;-25,9,-10/-28,-10,-11/-27,-27,-12;-25,9,10/-28,-9,11/-35,-25,11
hippopotamus|9E7E84|D6AC9D|544A50|.01,.09,-.49|-35,7,7,9/-26,10,20,19/-5,12,23,22/18,12,22,21/30,11,15,16|24,13,0,15/32,15,0,15|27,19,8,14/39,22,9,17/52,19,6,16/57,16,3,12|19,2,-13/22,-12,-15/25,-25,-15;19,2,13/16,-13,16/12,-24,16;-24,2,-13/-26,-12,-15/-27,-24,-15;-24,2,13/-24,-12,16/-18,-23,17
dromedary|C89B60|E7C89A|71543B|.01,.08,.23|-33,14,5,6/-25,16,12,10/-7,18,15,12/14,18,14,11/25,16,8,7|18,19,0,7/23,30,0,6/26,45,0,4/38,52,0,4|35,53,3,4/42,53,5,5/52,49,4,4/57,49,2,3|19,11,-7/24,-8,-8/21,-36,-8;19,11,7/15,-8,9/9,-33,10;-22,10,-7/-29,-8,-8/-24,-35,-8;-22,10,7/-21,-9,8/-29,-34,9
llama|BA774E|E6D6AF|4D3D32|-.02,.10,-.29|-28,12,5,6/-20,14,14,10/0,15,15,11/18,16,13,10/25,18,6,6|17,20,0,6/20,34,0,5/21,48,0,4|18,49,3,3/25,50,6,5/35,47,4,4/39,47,2,3|17,8,-7/20,-10,-7/19,-32,-8;17,8,7/14,-10,8/9,-29,8;-19,6,-7/-22,-11,-7/-18,-31,-8;-19,6,7/-22,-10,8/-29,-29,9
alpaca|E1D6BF|B99B75|695847|.02,.12,.44|-26,7,5,6/-18,10,16,13/0,10,17,14/17,12,15,12/23,15,7,7|17,16,0,8/19,28,0,7/23,38,0,6|20,39,4,4/28,41,7,6/36,39,4,4/39,38,2,3|15,3,-8/17,-10,-8/18,-25,-8;16,3,8/14,-10,9/10,-23,10;-18,2,-8/-20,-10,-8/-16,-24,-8;-18,2,8/-21,-10,9/-27,-23,9
horse|A34D2E|D8B18A|382922|-.01,.08,.20|-37,12,4,5/-29,15,14,10/-12,17,17,13/9,19,18,13/25,20,12,10|19,23,0,10/26,35,0,8/34,45,0,5|29,46,4,4/36,46,8,6/44,37,6,5/54,29,4,4/57,28,2,3|20,12,-8/26,-7,-8/28,-34,-8;20,12,8/14,-4,9/5,-22,10;-25,9,-8/-30,-8,-8/-23,-34,-8;-25,9,8/-20,-7,9/-29,-32,9
zebra|E4DECA|F1E9D5|292D2D|.01,.09,-.18|-33,12,4,5/-25,14,14,11/-5,16,16,13/13,18,17,12/24,19,10,8|18,22,0,9/24,33,0,7/30,39,0,5|26,41,4,4/33,41,7,5/42,34,5,4/50,27,3,4|18,10,-8/20,-9,-8/20,-30,-8;18,10,8/14,-8,9/10,-28,10;-22,8,-8/-28,-8,-8/-23,-30,-8;-22,8,8/-20,-8,9/-28,-28,10
donkey|92918A|DCD4BA|4E4B43|.02,.11,.38|-31,10,4,5/-23,13,13,10/-3,14,14,11/15,15,15,10/23,17,8,7|17,18,0,8/24,31,0,7/29,37,0,5|25,39,4,4/32,39,8,6/42,32,5,5/50,28,4,4|17,8,-7/21,-9,-8/19,-28,-8;17,8,7/12,-8,8/7,-26,8;-22,7,-7/-26,-10,-8/-21,-28,-8;-22,7,7/-20,-9,8/-26,-26,8
tapir|333F43|D8D6C7|171F25|.01,.12,-.28|-34,6,4,6/-25,10,17,13/-7,12,20,16/15,13,20,15/26,11,11,9|23,13,0,9/31,14,0,8|27,17,5,6/35,17,9,7/44,12,6,5/48,8,3,3|19,4,-9/22,-11,-10/22,-25,-10;19,4,9/16,-9,10/11,-22,11;-24,2,-9/-26,-11,-10/-22,-25,-10;-24,2,9/-23,-10,10/-28,-23,11
camel|AA7948|D2B482|60452F|-.02,.08,-.29|-33,5,4,5/-24,8,13,10/-4,10,15,12/17,11,14,11/26,13,7,7|20,15,0,8/21,29,0,7/29,42,0,5/39,45,0,4|36,47,3,4/43,47,5,5/54,43,4,4/59,42,2,3|18,4,-8/25,-17,-8/11,-28,-9;18,4,8/27,-15,9/14,-25,10;-24,1,-8/-35,-17,-8/-16,-28,-9;-24,1,8/-33,-15,9/-14,-25,10
bison|65432D|B38C5E|342A24|.01,.10,.26|-38,10,4,6/-29,12,13,11/-11,17,18,15/10,24,27,18/24,18,21,15|20,13,0,14/28,9,0,13|23,13,10,10/32,12,14,13/40,3,10,11/46,0,5,8|18,8,-11/24,-11,-12/22,-29,-12;18,8,11/14,-9,13/8,-26,13;-27,4,-9/-32,-12,-10/-25,-29,-11;-27,4,9/-25,-11,10/-32,-27,11
muskox|6E5740|C2AF87|302F2A|-.01,.11,-.37|-32,7,4,5/-24,10,17,14/-3,12,20,17/17,13,19,15/27,10,11,10|21,9,0,10/29,7,0,10|25,9,8,8/34,9,10,10/43,4,6,7/47,2,3,5|19,2,-9/21,-10,-10/20,-26,-10;19,2,9/15,-11,11/11,-24,11;-24,1,-9/-28,-12,-10/-23,-26,-10;-24,1,9/-22,-10,11/-28,-24,11
yak|746A59|B5A789|3F4038|.02,.08,.25|-36,11,4,5/-27,14,15,12/-6,16,20,15/14,19,23,16/25,15,14,11|21,16,0,10/30,15,0,9|26,19,6,7/34,18,10,8/44,10,6,6/49,7,3,4|20,7,-9/22,-11,-10/23,-29,-10;20,7,9/16,-10,11/12,-27,12;-26,5,-9/-29,-11,-10/-24,-29,-10;-26,5,9/-24,-10,11/-31,-27,11
water_buffalo|626F71|C1C0A6|303F42|.01,.07,-.43|-37,9,4,6/-28,12,16,13/-7,14,19,16/14,16,20,16/27,13,13,11|22,13,0,10/31,10,0,10|27,14,7,8/35,13,11,10/47,4,7,8/52,0,4,6|20,5,-10/23,-12,-11/23,-31,-11;20,5,10/15,-9,12/10,-28,12;-27,4,-10/-31,-12,-11/-25,-31,-11;-27,4,10/-25,-10,12/-33,-28,12
moose|91613B|C4AC81|45382B|-.01,.08,.29|-34,17,4,5/-25,20,14,10/-7,23,17,12/14,27,20,13/25,27,11,9|19,30,0,9/24,41,0,8/31,47,0,6|28,49,5,5/37,48,9,7/46,40,8,7/54,35,5,6/57,34,3,5|18,18,-8/23,-5,-8/23,-37,-8;18,18,8/14,-3,9/8,-34,10;-24,14,-8/-29,-8,-8/-24,-37,-8;-24,14,8/-22,-7,9/-31,-35,10
reindeer|AE8C62|E4D8BA|554A3C|.01,.10,-.22|-30,13,4,5/-22,16,13,10/-4,18,15,12/15,20,16,11/24,22,8,7|17,25,0,8/25,35,0,6/30,38,0,4|27,40,3,4/34,39,6,5/43,33,5,4/48,31,3,3|18,11,-7/21,-9,-8/22,-31,-8;18,11,7/13,-7,8/8,-27,9;-22,9,-7/-27,-9,-8/-21,-31,-8;-22,9,7/-20,-8,8/-28,-28,9
gazelle|CE9451|E8D8B5|3B3329|-.03,.05,.31|-28,20,3,4/-20,22,9,7/0,23,11,8/18,25,10,7/24,26,6,5|18,27,0,6/23,37,0,4/29,44,0,3|26,46,2,3/33,46,5,4/41,41,3,3/45,40,1.5,2|17,20,-5/34,12,-6/44,7,-7;17,20,5/27,2,7/31,-12,8;-20,18,-5/-37,7,-6/-48,1,-7;-20,18,5/-30,-2,7/-39,-17,8
ibex|A18C66|DBC8A3|51483C|.02,.05,-.32|-29,13,4,5/-21,15,12,9/-3,17,14,11/15,20,15,11/23,23,8,7|18,24,0,7/25,33,0,6/30,36,0,4|27,37,3,4/34,37,7,5/42,32,4,4/46,29,2,3|18,14,-7/29,5,-8/35,-8,-8;18,14,7/28,8,8/37,-6,9;-21,8,-7/-25,-10,-8/-20,-30,-8;-21,8,7/-18,-10,8/-28,-27,9
bighorn|A58B69|E0CEAC|4F4437|.01,.07,.40|-30,10,4,5/-22,13,14,11/-3,16,17,13/15,20,19,13/25,23,11,9|20,25,0,9/28,33,0,7|24,35,5,5/32,35,9,7/43,28,5,5/48,24,3,4|18,11,-8/24,-9,-9/24,-28,-9;18,11,8/15,-8,9/10,-26,10;-22,8,-8/-29,-10,-9/-23,-28,-9;-22,8,8/-20,-9,9/-28,-26,10
warthog|A4866D|D3C1A3|514337|-.01,.09,-.25|-31,5,3,4/-23,8,12,9/-3,11,15,11/16,10,13,10/25,8,8,7|21,8,0,8/28,6,0,8|24,9,5,6/34,8,8,9/46,2,7,8/54,0,4,6|18,3,-7/29,-12,-8/20,-25,-8;18,3,7/28,-11,9/18,-23,10;-23,2,-7/-26,-10,-8/-21,-25,-8;-23,2,7/-20,-10,9/-28,-23,10
boar|72523C|B79A70|352E28|.02,.11,.35|-32,4,3,4/-24,8,14,10/-3,15,19,13/16,17,19,13/27,13,11,9|22,12,0,9/31,8,0,8|27,12,6,7/35,10,10,8/47,0,6,6/54,-5,3,5|19,5,-8/23,-11,-9/23,-27,-9;19,5,8/15,-10,9/10,-25,10;-24,3,-8/-28,-11,-9/-23,-27,-9;-24,3,8/-22,-10,9/-28,-25,10
anteater|9B9C89|DBD8B9|313C3E|.02,.12,-.26|-34,8,3,4/-25,12,12,10/-8,15,14,11/12,16,15,11/23,17,9,7|20,16,0,7/30,14,0,5|26,15,3,4/34,12,5,4/47,4,2.5,2/61,-1,.9,1|17,7,-7/27,-7,-8/24,-25,-8;17,7,7/22,-9,8/17,-23,9;-25,5,-7/-31,-9,-8/-25,-25,-8;-25,5,7/-22,-9,8/-31,-23,9
aardvark|C59983|E3C3A3|795A48|.01,.12,.32|-30,5,3,4/-22,10,14,11/-4,14,17,13/15,15,17,12/25,14,9,7|20,15,0,7/28,17,0,6|25,20,4,5/33,20,8,6/45,10,4,4/52,5,2,3|18,5,-8/24,-9,-9/22,-26,-9;18,5,8/15,-9,9/10,-23,10;-23,3,-8/-28,-9,-9/-22,-26,-9;-23,3,8/-19,-10,9/-27,-24,10
armadillo|A09984|D1C2A1|5A584E|-.01,.16,-.27|-28,3,2,3/-20,6,10,9/-3,8,13,12/15,8,12,10/23,6,6,6|19,6,0,5/26,4,0,4|23,7,3,4/30,4,5,4/39,-3,2,2/43,-5,1,1.5|15,1,-7/21,-7,-8/20,-15,-8;15,1,7/17,-7,8/12,-14,8;-21,0,-7/-25,-8,-8/-22,-16,-8;-21,0,7/-19,-8,8/-26,-14,8
pangolin|A27C43|CDB27D|5D4D34|.02,.12,.34|-28,5,2,3/-21,9,10,9/-4,13,13,11/14,14,12,9/23,12,6,5|20,11,0,4/26,8,0,3|23,10,2,3/31,7,4,3/40,1,1.5,1.5/44,-1,.7,1|15,6,-6/20,-4,-7/17,-14,-8;15,6,6/23,-3,7/20,-12,8;-20,3,-6/-25,-5,-7/-22,-15,-8;-20,3,6/-18,-5,7/-26,-13,8
porcupine|584C3F|E2D3A6|2D302B|.01,.13,-.31|-26,2,2,3/-18,6,12,11/-2,9,16,14/14,9,13,10/23,7,6,5|18,7,0,5/25,5,0,4|22,7,2,3/29,4,5,4/38,-1,2,2/42,-2,1,1.5|14,0,-7/19,-8,-8/18,-16,-8;14,0,7/16,-8,8/11,-15,8;-19,-1,-7/-23,-8,-8/-20,-17,-8;-19,-1,7/-17,-8,8/-25,-15,8
cheetah|D1A24D|E6D5AA|30302A|-.02,.08,.23|-35,13,3,4/-27,15,9,7/-12,16,11,8/5,19,14,10/22,20,13,9/29,20,6,5|24,23,0,6/30,30,0,5|28,32,3,4/34,33,7,6/42,29,5,5/47,26,2,3|23,13,-6/33,-3,-7/38,-27,-8;23,13,6/21,-2,8/16,-24,9;-26,10,-6/-37,-5,-7/-28,-27,-8;-26,10,6/-22,-7,8/-35,-24,9
hedgehog|937651|D5BA8A|453E32|.02,.15,.41|-23,0,2,3/-16,4,10,9/-1,7,12,11/13,7,10,9/20,5,5,5|17,4,0,4/23,2,0,3|20,4,2,3/26,2,4,4/34,-3,1.5,2/38,-4,.7,1|12,-1,-6/16,-7,-7/15,-13,-7;12,-1,6/14,-7,7/10,-12,7;-16,-2,-6/-20,-8,-7/-18,-14,-7;-16,-2,6/-14,-8,7/-21,-12,7
"""
DATA={}
for row in ROWS.strip().splitlines():
    k,a,w,d,pose,body,neck,head,legs=row.strip().split('|');parse=lambda s:[tuple(map(float,p.split(','))) for p in s.split('/')];DATA[k]=(a,w,d,tuple(map(float,pose.split(','))),parse(body),parse(neck),parse(head),[parse(l) for l in legs.split(';')])
assert len(DATA)==30
# Per-animal representative directions, avoiding a repeated side-on herd.
POSE_OVERRIDES={'rhinoceros':(.01,.10,.84),'hippopotamus':(.01,.08,-.78),'bison':(.01,.09,.72),'water_buffalo':(.01,.06,.92),'muskox':(-.01,.10,-.87),'boar':(.02,.10,-.72),'llama':(-.02,.09,.86),'alpaca':(.02,.10,-.69),'donkey':(.01,.09,1.04),'camel':(-.02,.07,-.68),'dromedary':(.01,.08,.46),'moose':(-.01,.06,.55),'reindeer':(.01,.07,-.48),'bighorn':(.01,.06,.77),'cheetah':(-.02,.04,-.23)}
for k,pose in POSE_OVERRIDES.items():v=list(DATA[k]);v[3]=pose;DATA[k]=tuple(v)
v=list(DATA['cheetah']);v[4]=[(-35,8,3,4),(-27,10,8,6),(-12,10,9,7),(7,12,11,8),(24,14,11,8),(29,15,5,5)];v[5]=[(24,16,0,6),(32,20,0,5),(38,21,0,4)];v[6]=[(34,23,3,4),(43,23,6,5),(51,18,3,4),(55,16,1.5,2.5)];v[7]=[[(24,8,-5),(40,-1,-6),(54,-15,-7)],[(24,8,5),(32,-6,7),(36,-25,8)],[(-26,4,-5),(-43,-6,-6),(-56,-11,-7)],[(-26,4,5),(-35,-10,7),(-46,-28,8)]];DATA['cheetah']=tuple(v)

COLORS=MappingProxyType({k:'#'+v[0] for k,v in DATA.items()})
SUBJECTS=MappingProxyType({k:replace(base.ALL[k],color=COLORS[k]) for k in DATA})

def _face(b,pts,c):
    v=np.array(pts,float);normal=np.cross(v[1]-v[0],v[2]-v[0]);normal/=np.linalg.norm(normal);vv=np.hstack((v,np.tile(normal,(len(v),1)))).astype('f4');ix=np.array([x for i in range(1,len(v)-1) for x in (0,i,i+1)],'u4');b.add((vv,ix),c=c)

def _loft(b,sections,c):
    # Each species supplies its own torso/face sections; flat ring normals are
    # computed from the actual taper, not copied from a sphere portrait.
    s=np.array(sections,float);rings=[]
    for i in range(len(s)-1):
        for t in np.linspace(0,1,5,endpoint=False):rings.append(s[i]*(1-t)+s[i+1]*t)
    rings.append(s[-1]);vs=[];ix=[];n=32
    for j in range(len(rings)-1):
        for i in range(n):
            pts=[]
            for jj,ii in ((j,i),(j,i+1),(j+1,i+1),(j+1,i)):
                x,y,ry,rz=rings[jj];t=ii/n*math.tau;pts.append((x,y+ry*math.cos(t),rz*math.sin(t)))
            v=np.array(pts);normal=np.cross(v[1]-v[0],v[2]-v[0]);normal/=np.linalg.norm(normal);start=len(vs);vs.extend([(*p,*normal) for p in v]);ix.extend((start,start+1,start+2,start,start+2,start+3))
    b.add((np.array(vs,'f4'),np.array(ix,'u4')),c=c)

def _sweep(b,points,c):
    # Tapered anatomical sweep, with radii authored at every joint/curve point.
    data=np.array(points,float);samples=[]
    for i in range(len(data)-1):
        for t in np.linspace(0,1,5,endpoint=False):samples.append(data[i]*(1-t)+data[i+1]*t)
    samples.append(data[-1]);samples=np.array(samples);frames=[]
    for i,p in enumerate(samples):
        tangent=samples[min(i+1,len(samples)-1),:3]-samples[max(0,i-1),:3];tangent/=np.linalg.norm(tangent);ref=np.array((0.,0.,1.)) if abs(tangent[2])<.85 else np.array((0.,1.,0.));u=np.cross(tangent,ref);u/=np.linalg.norm(u);v=np.cross(tangent,u);frames.append((u,v))
    vs=[];ix=[];n=16
    for j in range(len(samples)-1):
        for i in range(n):
            pts=[]
            for jj,ii in ((j,i),(j,i+1),(j+1,i+1),(j+1,i)):
                t=ii/n*math.tau;u,v=frames[jj];pts.append(samples[jj,:3]+samples[jj,3]*(u*math.cos(t)+v*math.sin(t)))
            q=np.array(pts);normal=np.cross(q[1]-q[0],q[2]-q[0]);length=np.linalg.norm(normal)
            if length<1e-8:continue
            normal/=length;start=len(vs);vs.extend([(*p,*normal) for p in q]);ix.extend((start,start+1,start+2,start,start+2,start+3))
    b.add((np.array(vs,'f4'),np.array(ix,'u4')),c=c)

def _eye(b,x,y,z,r=.65):
    # Small lateral aperture with a hide-coloured brow; no shared two-corner face.
    sign=1 if z>0 else -1;b.E((x,y,z),(r,r*.65,r*.3),'d');b.R((x-r,y+r*.45,z),(x+r,y+r*.55,z),r*.22,'a');b.E((x+r*.2,y+r*.15,z+sign*.18),(r*.15,r*.15,r*.12),'w')

def _ear(b,points,c='a'):
    center=np.mean(np.array(points),axis=0);center[2]+=.4;_face(b,[points[0],points[1],center],c);_face(b,[points[1],points[2],center],c);_face(b,[points[2],points[0],center],c)
    inner=[tuple(np.array(p)*.7+center*.3) for p in points];_face(b,inner,'p')

def _foot(b,p,size,kind):
    x,y,z=p
    if kind=='hoof':
        for zz in (-size*.35,size*.35):b.B((x+size*.2,y-1,z+zz),(size*1.7,2.5,size*.55),'d')
    elif kind=='horse':b.B((x+.5,y-1,z),(size*1.7,3,size*1.4),'d');b.R((x-size*.5,y+.3,z-size*.6),(x+size*.5,y+.3,z-size*.6),.25,'w')
    elif kind in ('elephant','rhino','hippo'):b.E((x,y,z),(size*1.2,2.5,size),'a');[b.B((x+size*.75,y-.4,z+zz),(size*.5,1,size*.3),'w') for zz in (-size*.6,0,size*.6)]
    else:
        b.E((x+.5,y-.5,z),(size*1.3,1.8,size),'a')
        for zz in (-size*.6,0,size*.6):_sweep(b,[(x+size*.7,y,z+zz,.5),(x+size*1.6,y-1,z+zz,.12)],'w')

def _horn(b,pts,c='w'):_sweep(b,pts,c)

def _details(b,k):
    if k=='elephant':
        _sweep(b,[(51,23,0,7),(56,10,0,6),(59,-8,0,4.8),(67,-23,0,3),(76,-22,0,2),(80,-13,0,.8)],'a')
        for z in (-14,14):
            sign=1 if z>0 else -1
            for pts in [[(27,43,z),(14,34,z+sign*7),(17,16,z+sign*10)],[(27,43,z),(17,16,z+sign*10),(29,7,z+sign*5)],[(27,43,z),(29,7,z+sign*5),(36,23,z)]]:_face(b,pts,'a')
            _eye(b,44,32,z*.9,.75);_horn(b,[(48,17,z*.62,2.8),(59,11,z*.72,1.7),(68,13,z*.85,.15)],'w')
        _sweep(b,[(-36,22,0,1.7),(-45,7,0,1),(-44,-10,1,.5)],'a');b.E((-44,-11,1),(1.5,4,1.7),'d')
        for y,x in ((12,56),(3,58),(-7,59)):b.R((x,y,-4),(x,y,4),.45,'d')
    elif k=='giraffe':
        for z in (-4,4):_eye(b,39,86,z,.5);_ear(b,[(32,86,z),(28,94,z*2),(37,91,z*1.7)]);_horn(b,[(32,89,z*.7,1.1),(31,98,z,1),(31,99,z,.1)],'d')
        for x,y,z in ((-17,36,8),(-6,39,10),(9,40,9),(20,42,7),(23,53,4),(27,65,4),(30,76,3)):
            for sign in (-1,1):_face(b,[(x-3,y-4,z*sign),(x+3,y-3,z*sign),(x+4,y+2,z*sign),(x-2,y+4,z*sign)],'d')
        _sweep(b,[(-26,29,0,1),(-34,13,0,.8),(-33,1,0,.3)],'a');b.E((-33,0,0),(1.7,4,2),'d');b.R((43,80,-3),(49,78,-3),.35,'d')
    elif k=='rhinoceros':
        _horn(b,[(46,9,0,4.2),(49,20,0,2.8),(52,28,0,.2)],'w');_horn(b,[(36,19,0,2.7),(37,26,0,1.7),(38,31,0,.1)],'w')
        for z in (-9,9):_eye(b,38,18,z,.6);_ear(b,[(28,23,z),(25,35,z*1.4),(33,30,z*1.3)]);b.R((48,4,z*.7),(53,3,z*.65),.5,'d');b.R((33,1,z),(46,-2,z*.8),.4,'d')
        for x in (-19,12):b.add(b.tube([(x,31,-12),(x,40,0),(x,31,12)],.7,False,10),c='d')
        _sweep(b,[(-35,15,0,1.5),(-44,5,0,.8),(-44,-8,0,.3)],'a')
    elif k=='hippopotamus':
        _loft(b,[(29,0,6,11),(40,-2,7,16),(53,0,5,14),(57,2,1,10)],'a');_face(b,[(55,4,-12),(55,4,12),(55,15,12),(55,15,-12)],'p')
        for z in (-13,13):_eye(b,37,28,z,.7);b.E((29,28,z),(3,3,2),'a');_horn(b,[(47,4,z*.65,1.5),(49,13,z*.65,.8),(49,17,z*.65,.1)],'w');b.R((49,21,z*.6),(54,21,z*.55),.6,'d')
        _sweep(b,[(-34,12,0,1.3),(-40,1,0,.8),(-43,-2,0,.2)],'a')
    elif k in ('dromedary','camel'):
        humps=[(-5,29,0,14,22,11)] if k=='dromedary' else [(-18,21,0,11,18,10),(7,23,0,11,20,10)]
        for x,y,z,rx,ry,rz in humps:b.E((x,y,z),(rx,ry,rz),'a')
        eyex,eyey,earx,eary=(45,55,38,59) if k=='dromedary' else (46,49,38,52)
        for z in (-4,4):_eye(b,eyex,eyey,z,.55);_ear(b,[(earx,eary,z),(earx-3,eary+7,z*1.7),(earx+4,eary+5,z*1.5)]);b.R((53,eyey-5,z*.7),(56,eyey-6,z*.7),.45,'d');b.R((49,eyey-9,z*.8),(57,eyey-8,z*.8),.3,'d')
        if k=='camel':_fur(b,-29,22,10,14,9,9,'a');_fur(b,20,34,28,9,5,6,'d')
        _sweep(b,[(-31,17 if k=='dromedary' else 10,0,1.5),(-39,2,0,.9),(-40,-12,0,.3)],'a');b.E((-40,-13,0),(1.8,4,2),'d')
    elif k in ('llama','alpaca'):
        y=50 if k=='llama' else 41;x=29 if k=='llama' else 31
        for z in (-5,5):
            _eye(b,x,y+2,z,.55);sign=1 if z>0 else -1
            if k=='llama':_ear(b,[(23,y+5,z),(20,y+18,z+sign*2),(27,y+14,z+sign*3)])
            else:_ear(b,[(23,y+6,z),(24,y+13,z+sign*1.4),(29,y+9,z+sign*2)]);b.E((25,y+6,z*.6),(6,4,5),'a')
            b.R((34,y-2,z*.65),(38,y-3,z*.6),.3,'d')
        _fur(b,-24,20,10 if k=='alpaca' else 14,15,11,13 if k=='alpaca' else 8,'a');_sweep(b,[(-24,14,0,2),(-29,21,0,2),(-33,19,0,.3)],'a')
    elif k in ('horse','zebra','donkey'):
        h={'horse':(39,46,34,53,6),'zebra':(35,42,29,48,5),'donkey':(35,41,28,48,6)}[k];ex,ey,earx,eary,ez=h
        for z in (-ez,ez):
            _eye(b,ex,ey,z,.6);height=17 if k=='donkey' else 8;_ear(b,[(earx,eary,z*.6),(earx-1,eary+height,z),(earx+5,eary+height*.7,z*1.2)])
        muzzle={'horse':(53,29,3.5),'zebra':(48,28,3.5),'donkey':(48,29,3.5)}[k];x,y,z=muzzle
        for sign in (-1,1):b.R((x-2,y+2,z*sign),(x+1,y+1,z*sign),.5,'d');b.R((x-5,y-2,z*sign),(x+2,y-3,z*sign),.3,'d')
        if k=='donkey':b.E((47,29,0),(5,4,4),'w')
        mane=[(18,23,0),(23,34,0),(29,42,0),(33,49,0)] if k=='horse' else [(18,23,0),(22,33,0),(28,43,0)]
        for x,y,z in mane:b.add(b.tube([(x,y,0),(x-5,y-3,0),(x-7,y-8,0)],1.8 if k=='horse' else 1.1,False,10),c='d')
        _sweep(b,[(-33,18,0,2),(-43,13,0,3 if k=='horse' else 1),(-47,-4,1,2 if k=='horse' else .8),(-45,-21,2,.2)],'d' if k=='horse' else 'a')
        if k!='horse':b.E((-45,-21,2),(2,4,2),'d')
        if k=='zebra':_zebra(b)
    elif k=='tapir':
        _loft(b,[(-13,12,19.7,15.8),(-4,12.5,20,16),(12,13,20,15.5),(16,13,19.5,14.8)],'w')
        for z in (-7,7):_eye(b,36,20,z,.5);b.E((29,25,z),(3,5,2),'a');b.add(b.tube([(27,27,z),(28,30,z),(31,28,z)],.9,False,10),c='w')
        _sweep(b,[(46,11,0,4),(52,5,0,3),(54,-2,0,1.8),(52,-5,0,.6)],'a');_sweep(b,[(-32,9,0,1),(-38,3,0,.5)],'a')
    elif k in ('bison','muskox','yak','water_buffalo'):
        hx,hy={'bison':(35,15),'muskox':(36,12),'yak':(36,21),'water_buffalo':(38,17)}[k]
        for z in (-8,8):_eye(b,hx,hy,z,.55);_ear(b,[(hx-7,hy+4,z),(hx-12,hy+7,z*1.9),(hx-5,hy+8,z*1.6)])
        if k=='bison':
            _fur(b,-4,28,18,21,14,15,'d');b.E((28,20,0),(13,13,11),'d');_sweep(b,[(38,0,0,5),(37,-10,0,3),(35,-16,0,.1)],'d')
            for sign in (-1,1):_horn(b,[(29,23,sign*9,3),(30,27,sign*15,2),(33,35,sign*17,.1)])
        elif k=='muskox':
            _fur(b,-28,24,10,20,14,26,'a')
            for sign in (-1,1):_horn(b,[(30,18,sign*4,4),(31,17,sign*11,3.5),(34,7,sign*18,2.7),(41,10,sign*22,1.7),(43,20,sign*22,.1)])
        elif k=='yak':
            _fur(b,-31,24,14,21,13,24,'a')
            for sign in (-1,1):_horn(b,[(30,28,sign*6,3),(27,32,sign*16,2.3),(29,45,sign*22,1.4),(34,51,sign*22,.1)])
        else:
            for sign in (-1,1):_horn(b,[(31,24,sign*7,3.5),(25,25,sign*19,3),(20,30,sign*32,1.8),(27,36,sign*38,.1)])
        tailx=-36 if k in ('yak','water_buffalo') else -33;_sweep(b,[(tailx,15,0,1.4),(tailx-10,2,0,1),(tailx-9,-14,0,.3)],'a');b.E((tailx-9,-15,0),(3 if k=='yak' else 1.8,6,2),'d')
        for z in (-5,5):b.R((42,4,z),(46,2,z),.4,'d')
    elif k in ('moose','reindeer','gazelle','ibex','bighorn'):
        ey={'moose':(39,49,6),'reindeer':(35,41,5),'gazelle':(34,48,4),'ibex':(35,39,5),'bighorn':(34,38,6)}[k];ex,eyy,ez=ey
        for z in (-ez,ez):_eye(b,ex,eyy,z,.55);_ear(b,[(ex-7,eyy+1,z),(ex-15,eyy+7,z*2),(ex-5,eyy+8,z*1.8)])
        for sign in (-1,1):
            if k=='moose':_moose_antler(b,sign);_sweep(b,[(35,25,0,3),(33,16,0,2),(32,12,0,.1)],'d')
            elif k=='reindeer':
                _horn(b,[(28,44,sign*4,2),(24,56,sign*9,1.6),(15,66,sign*13,1),(10,70,sign*12,.1)])
                for x,y,z in ((25,50,8),(21,59,11),(16,65,13)):_horn(b,[(x,y,sign*z,1.1),(x+10,y+4,sign*(z+3),.7),(x+14,y+9,sign*(z+3),.1)])
                _horn(b,[(28,45,sign*4,1.3),(35,50,sign*6,1),(40,57,sign*7,.1)]);_fur(b,18,28,27,8,6,8,'w')
            elif k=='gazelle':
                _horn(b,[(29,51,sign*3,1.7),(24,61,sign*4,1.4),(25,70,sign*5,1),(31,75,sign*5,.1)],'d');_rings_horn(b,[(29,51,sign*3),(24,61,sign*4),(25,70,sign*5)],1.8)
                _face(b,[(-22,24,sign*7.5),(14,26,sign*7.5),(13,21,sign*8),(-23,20,sign*7)],'d');_face(b,[(-22,20,sign*7.2),(13,21,sign*7.8),(10,15,sign*6),(-20,14,sign*6)],'w')
            elif k=='ibex':
                _horn(b,[(28,43,sign*4,3),(22,57,sign*8,2.7),(8,61,sign*11,2),(0,54,sign*12,1.1),(-2,47,sign*12,.1)]);_rings_horn(b,[(28,43,sign*4),(22,57,sign*8),(8,61,sign*11),(0,54,sign*12)],3)
                _sweep(b,[(39,25,0,2),(38,18,0,1.5),(36,15,0,.1)],'d')
            else:_horn(b,[(29,41,sign*7,4.5),(42,42,sign*10,4),(50,31,sign*12,3.3),(45,19,sign*13,2.5),(32,19,sign*13,1.6),(28,29,sign*13,.15)],'w')
        if k=='ibex':_rock(b)
        _sweep(b,[(-29,18,0,1.4),(-36,13,0,1),(-37,8,0,.1)],'a')
    elif k in ('warthog','boar'):
        y=10 if k=='warthog' else 13
        for z in (-8,8):_eye(b,36,y+2,z,.5);_ear(b,[(29,y+5,z),(26,y+17,z*1.3),(35,y+12,z*1.5)])
        for z in (-4,4):b.R((50,-1 if k=='warthog' else -5,z),(53,-2 if k=='warthog' else -6,z),.4,'d')
        for sign in (-1,1):
            _horn(b,[(45,0,sign*6,2),(53,5,sign*9,1.5),(55,14,sign*10,.1)] if k=='warthog' else [(46,-4,sign*5,1.2),(52,1,sign*7,.8),(52,7,sign*8,.1)])
            if k=='warthog':b.E((35,9,sign*9),(3.5,2.5,2.5),'a')
        _bristles(b,-24,25,23 if k=='boar' else 20,5 if k=='boar' else 8,'d')
        _sweep(b,[(-30,12,0,1.2),(-38,25,0,.8),(-40,36,1,.3)],'a') if k=='warthog' else _sweep(b,[(-31,10,0,1),(-39,11,0,.7),(-40,4,0,.3)],'a')
    elif k=='anteater':
        for sign in (-1,1):
            _eye(b,33,16,sign*4,.4);_ear(b,[(22,22,sign*5),(20,28,sign*8),(27,25,sign*7)])
            _face(b,[(18,24,sign*8),(8,26,sign*11),(-15,1,sign*9),(-10,-1,sign*8)],'d');b.R((15,25,sign*8),(6,26,sign*11),1,'w')
        _plume_tail(b);b.R((51,1,1.6),(61,-1,1),.18,'d')
    elif k=='aardvark':
        for z in (-5,5):_eye(b,35,23,z,.45);_ear(b,[(28,27,z),(22,47,z*1.3),(32,45,z*1.7)]);b.R((47,9,z*.5),(51,6,z*.5),.3,'d')
        _sweep(b,[(-28,11,0,5),(-42,3,0,3.5),(-55,-9,1,1.7),(-61,-13,3,.1)],'a')
    elif k=='armadillo':
        _armor(b)
        for z in (-4,4):_eye(b,31,8,z,.35);_ear(b,[(25,10,z),(25,21,z*1.3),(30,18,z*1.5)])
        _sweep(b,[(-27,7,0,3),(-41,0,0,2),(-52,-6,0,.6),(-58,-4,0,.1)],'a')
        for x,y in ((-34,4),(-42,0),(-49,-4)):b.O((x,y,0),2,.45,'d','yz')
    elif k=='pangolin':
        _scales(b);_sweep(b,[(-27,10,0,5),(-40,6,0,4.5),(-51,-2,4,3),(-60,-6,14,2),(-61,1,23,1),(-55,6,26,.1)],'a')
        for z in (-2.5,2.5):_eye(b,31,10,z,.3)
        for i,(x,y,z) in enumerate(((-32,9,0),(-39,7,0),(-46,3,2),(-53,-1,6),(-58,-2,12))):_scale(b,(x,y+3,z),6,4,'w' if i%3==0 else 'a')
    elif k in ('porcupine','hedgehog'):
        _quills(b,k)
        for z in (-3,3):_eye(b,30 if k=='porcupine' else 27,5 if k=='porcupine' else 3,z,.35);b.E((24 if k=='porcupine' else 22,8 if k=='porcupine' else 7,z*1.5),(1.7,2.7,1),'a')
        b.E((41,-2,0) if k=='porcupine' else (37,-4,0),(1.1,.8,1),'d')
        if k=='porcupine':_sweep(b,[(-24,5,0,2),(-34,-1,0,1),(-39,-7,0,.1)],'a')
    elif k=='cheetah':
        _spots(b)
        for z in (-5,5):_eye(b,44,26,z,.5);_ear(b,[(37,28,z),(37,35,z*1.2),(43,32,z*1.3)]);b.R((45,24,z),(50,18,z*.75),.6,'d');b.R((50,17,z*.5),(54,16,z*.3),.3,'d')
        _sweep(b,[(-34,10,0,2.2),(-48,23,0,2),(-62,20,3,1.7),(-68,8,9,1.1),(-65,1,13,.2)],'a')
        for x,y,z in ((-53,22,1),(-58,21,2),(-63,18,4),(-66,14,7)):b.O((x,y,z),1.8,.7,'d','yz')
    else:raise ValueError('Missing authored mammal details '+k)

# Surface markings and hair are placed on the anatomical envelope, not floating
# around a shared ball. The fixed rows are authored by organism, never key hashes.
def _fur(b,x0,x1,y,ry,rz,n,c):
    for i,x in enumerate(np.linspace(x0,x1,n)):
        for sign in (-1,1):
            yy=y-ry*.25;z=sign*rz;tipy=y-ry-4-(i%3)*1.3;_face(b,[(x-2,yy,z*.92),(x+3,yy,z*.92),(x+1,tipy,z*.72)],c)

def _zebra(b):
    for i,x in enumerate(np.linspace(-28,21,14)):
        ry=14+3*math.sin((x+28)/49*math.pi);cy=15+(x+28)/49*3;rz=11.5
        for sign in (-1,1):_face(b,[(x-1,cy+ry*.7,sign*rz*.72),(x+1,cy+ry*.7,sign*rz*.72),(x+3,cy-ry*.5,sign*rz*.91),(x,cy-ry*.6,sign*rz*.86)],'d')
    for x,y in ((22,27),(25,32),(28,37)):b.add(b.tube([(x-4,y+2,-4),(x+1,y+1,-7),(x+4,y-2,0),(x+1,y+1,7),(x-4,y+2,4)],.85,False,10),c='d')

def _moose_antler(b,sign):
    _horn(b,[(27,52,sign*4,2),(22,57,sign*13,1.8),(15,58,sign*23,1)],'w')
    pts=[(22,56,sign*13),(7,57,sign*25),(5,63,sign*26),(18,65,sign*24),(29,61,sign*18)];_face(b,pts[:3],'w');_face(b,[pts[0],pts[2],pts[3],pts[4]],'w')
    for x,y,z,h in ((7,61,25,9),(13,64,25,10),(20,64,23,9),(27,61,19,8)):_horn(b,[(x,y,sign*z,1.2),(x+2,y+h,sign*(z+1),.1)],'w')

def _rings_horn(b,pts,r):
    for p,q in zip(pts,pts[1:]):
        p,q=np.array(p),np.array(q)
        for t in (.2,.5,.8):v=p*(1-t)+q*t;b.E(v,(r*.6,.5,r*.6),'d')

def _rock(b):
    vertices=[(22,-20,-17),(47,-20,-16),(51,-19,14),(24,-21,17),(26,-10,-12),(42,-8,-8),(44,-7,10),(27,-12,12)]
    for face in ((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)):_face(b,[vertices[i] for i in face],'s')

def _bristles(b,x0,x1,y,h,c):
    for i,x in enumerate(np.linspace(x0,x1,17)):_sweep(b,[(x,y,0,.5),(x-3,y+h+(i%3),0,.1)],c)

def _plume_tail(b):
    for sign in (-1,1):_face(b,[(-30,18,sign*3),(-49,20,sign*9),(-70,-12,sign*6),(-55,-22,sign*10),(-34,-3,sign*6)],'d')
    for x in np.linspace(-65,-34,13):b.R((x,7,5),(x-7,-17,7),.8,'a')

def _armor(b):
    for j,x in enumerate(np.linspace(-22,18,9)):
        ry=12*math.sqrt(max(.15,1-(x/29)**2));rz=11*math.sqrt(max(.15,1-(x/29)**2))
        for t in np.linspace(-math.pi*.48,math.pi*.48,14)[:-1]:u=t+math.pi*.96/13;_face(b,[(x-2,8+ry*math.cos(t),rz*math.sin(t)),(x+2,8+ry*math.cos(t),rz*math.sin(t)),(x+2,8+ry*math.cos(u),rz*math.sin(u)),(x-2,8+ry*math.cos(u),rz*math.sin(u))],'w' if j%3==0 else 'a')
        b.add(b.tube([(x+2,8+ry*math.cos(t),rz*math.sin(t)) for t in np.linspace(-math.pi*.48,math.pi*.48,20)],.55,False,8),c='d')

def _scale(b,p,w,h,c):
    x,y,z=p;_face(b,[(x+w*.5,y,z-h*.5),(x-w*.4,y+.8,z-h*.5),(x-w*.7,y+1.4,z),(x-w*.4,y+.8,z+h*.5),(x+w*.5,y,z+h*.5)],c)

def _scales(b):
    for i,x in enumerate(np.linspace(-24,20,11)):
        for t in np.linspace(-1.3,1.3,9):y=12+13*math.cos(t)*math.sqrt(max(.2,1-(x/30)**2));z=11*math.sin(t);_scale(b,(x+(2 if int(t*10)%2 else 0),y,z),5,4,'w' if i%4==0 else 'a')

def _quills(b,k):
    por=k=='porcupine';x0,x1=(-23,13) if por else (-20,12);n=13 if por else 17
    for i,x in enumerate(np.linspace(x0,x1,n)):
        for j,t in enumerate(np.linspace(-1.45,1.45,13 if por else 17)):
            rr=math.sqrt(max(.15,1-(x/(29 if por else 25))**2));y=(9 if por else 7)+(15 if por else 12)*math.cos(t)*rr;z=(14 if por else 11)*math.sin(t)*rr;length=(13+(i%3)*2) if por else (4.5+(i%3)*.7);v=np.array((-length*.6,length*.8*math.cos(t),length*.65*math.sin(t)));p=np.array((x,y,z));mid=p+v*.65;end=p+v
            _sweep(b,[(*p,.7 if por else .38),(*mid,.35 if por else .22),(*end,.04)],'w' if (i+j)%3 else 'd')

def _spots(b):
    for i,x in enumerate(np.linspace(-29,24,15)):
        ry=10+3*math.sin((x+29)/53*math.pi);rz=8.4;cy=16+(x+29)/53*3
        for t in np.linspace(-1.25,1.25,8):b.E((x+(1.7 if i%2 else 0),cy+ry*math.cos(t),rz*math.sin(t)),(.8,.5,.7),'d')
    for z in (-5,5):b.E((34,37,z),(.7,.5,.3),'d');b.E((41,32,z*.9),(.6,.4,.3),'d')

def _section_at(sections,x):
    a=np.array(sections,float);return np.array([x,*[np.interp(x,a[:,0],a[:,i]) for i in (1,2,3)]])

def _surface_polygon(b,sections,x,theta,outline,c,offset=.55):
    pts=[]
    for dx,dt in outline:
        xx,cy,ry,rz=_section_at(sections,x+dx);th=theta+dt;pts.append((xx,cy+(ry+offset)*math.cos(th),(rz+offset)*math.sin(th)))
    # Curved small markings are triangulated from their actual attachment points.
    for i in range(1,len(pts)-1):_face(b,[pts[0],pts[i],pts[i+1]],c)

def _zebra(b):
    body=DATA['zebra'][4]
    for x in np.linspace(-28,22,15):
        left=_section_at(body,x-.8);right=_section_at(body,x+.8);left[2:]+= .28;right[2:]+=.28;_loft(b,[left,right],'d')
    neck=np.array(DATA['zebra'][5],float)
    for a,q in zip(neck,neck[1:]):
        for t in (.2,.55,.85):u=a*(1-t)+q*t;v=a*(1-(t+.08))+q*(t+.08);u[3]+=.2;v[3]+=.2;_sweep(b,[u,v],'d')
    for x in (30,34,38,42,46):
        left=_section_at(DATA['zebra'][6],x-.5);right=_section_at(DATA['zebra'][6],x+.5);left[2:]+=.18;right[2:]+=.18;_loft(b,[left,right],'d')

def _spots(b):
    body=DATA['cheetah'][4]
    for i,x in enumerate(np.linspace(-30,25,18)):
        for theta in np.linspace(-2.1,2.1,12):_surface_polygon(b,body,x+(1.4 if i%2 else 0),theta,[(-.8,-.06),(.7,-.07),(1,.02),(.3,.09),(-.8,.06)],'d',.22)
    for sign in (-1,1):b.E((43,28,sign*4.5),(.6,.5,.2),'d')

def _armor(b):
    body=DATA['armadillo'][4]
    for j,x in enumerate(np.linspace(-23,19,9)):
        xx,cy,ry,rz=_section_at(body,x);ry+=1.1;rz+=1.1
        for t in np.linspace(-1.65,1.65,15)[:-1]:u=t+3.3/14;_face(b,[(x-2,cy+ry*math.cos(t),rz*math.sin(t)),(x+2,cy+ry*math.cos(t),rz*math.sin(t)),(x+2,cy+ry*math.cos(u),rz*math.sin(u)),(x-2,cy+ry*math.cos(u),rz*math.sin(u))],'w' if j%3==0 else 'a')
        b.add(b.tube([(x+2,cy+(ry+.2)*math.cos(t),(rz+.2)*math.sin(t)) for t in np.linspace(-1.65,1.65,24)],.8,False,10),c='d')

def _scales(b):
    body=DATA['pangolin'][4]
    for i,x in enumerate(np.linspace(-24,20,12)):
        for theta in np.linspace(-1.7,1.7,9):_surface_polygon(b,body,x+(1.5 if i%2 else 0),theta,[(3,-.18),(-1.5,-.20),(-3.8,0),(-1.5,.20),(3,.18)],'w' if i%4==0 else 'a',.85)

def _plume_tail(b):
    _loft(b,[(-73,-10,1,1),(-63,-6,11,7),(-48,4,19,10),(-35,13,11,7),(-29,17,3,3)],'t')
    for x in np.linspace(-65,-36,12):b.R((x,0,8),(x-5,-16,7),.6,'a')

def _giraffe_pattern(b):
    body=DATA['giraffe'][4]
    for i,x in enumerate(np.linspace(-22,22,8)):
        for theta in (-1.7,-1.05,-.4,.4,1.05,1.7):_surface_polygon(b,body,x+(2 if i%2 else 0),theta,[(-2.7,-.18),(1.9,-.22),(3.1,0),(1.5,.21),(-2.5,.16)],'d',.35)
    for x,y,r in ((21,43,7),(23,52,6),(26,61,5.5),(29,70,5),(32,78,4)):
        for sign in (-1,1):b.E((x,y,sign*(r+.15)),(2,3,.3),'d')

def geometry(spec,color,base_parts=None):
    if spec.key not in DATA:return base.geometry(spec,color,base_parts)
    # Call the current source for interface compatibility, then replace only the
    # thirty named January mammals. Other workers' species are never registered.
    base.geometry(spec,color,base_parts)
    k=spec.key;a,w,d,pose,body,neck,head,legs=DATA[k];b=_Builder(base._hex_rgb('#'+a));b.colors.update(a=base._hex_rgb('#'+a),w=base._hex_rgb('#'+w),d=base._hex_rgb('#'+d),p=base._hex_rgb('#B68B7B'),s=base._hex_rgb('#88857A'),t=base._hex_rgb('#6D6856'),water=base._hex_rgb('#496F7A'))
    _loft(b,body,'a');_sweep(b,neck,'a');_loft(b,head,'a')
    massive={'elephant':(7,5,4.5),'rhinoceros':(7,4.2,3.4),'hippopotamus':(7,4.4,3.5),'bison':(6,3.2,2.5),'water_buffalo':(5,3,2.5)}
    slim=k in ('giraffe','horse','zebra','donkey','llama','reindeer','gazelle','ibex','moose','cheetah')
    radii=massive.get(k,(3.4,1.8,1.1) if slim else (4,2.1,1.6));foot='elephant' if k=='elephant' else 'rhino' if k=='rhinoceros' else 'hippo' if k=='hippopotamus' else 'horse' if k in ('horse','zebra','donkey') else 'paw' if k in ('anteater','aardvark','armadillo','pangolin','porcupine','cheetah','hedgehog') else 'hoof'
    for i,points in enumerate(legs):
        _sweep(b,[(*p,r) for p,r in zip(points,radii)],'a');b.E(points[1],(radii[1]*1.05,radii[1]*1.2,radii[1]),'a');_foot(b,points[-1],radii[-1]*1.3,foot)
    _details(b,k)
    if k=='giraffe':_giraffe_pattern(b)
    if k=='water_buffalo':
        b.add(b.lathe([(0,-.6),(1,-.6),(1,.6),(0,.6)],64),(0,-13,0),(53,1,30),'water')
        for z in (-18,18):b.add(b.tube([(-31,-12,z),(-15,-12,z*1.2),(10,-12,z*1.2),(31,-12,z)],.45,False,10),c='w')
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);m=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (v,i),t,me,ro in b.parts:v=v.copy();v[:,:3]=v[:,:3]@m.T;v[:,3:]=v[:,3:]@m.T;out.append(((v,i),t,.01,.78))
    return out
