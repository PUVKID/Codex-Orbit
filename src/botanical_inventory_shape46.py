"""Inventory GPU follow-up: seven complete structural replacements.
Preserves identities, source modules and palettes. No date/catalog mutations.
"""
import math
from types import MappingProxyType
import botanical_visual46 as _base
import botanical_flowers46 as _flowers
import botanical_fruits46 as _fruits
from decade_botanical_b02_46 import _Builder
_KEYS=('comfrey','solomons_seal','lily_of_valley','durian','jackfruit','soursop','breadfruit')
PALETTES={k:(_flowers.PALETTES[k] if k in _flowers.PALETTES else _fruits.PALETTES[k]) for k in _KEYS}
COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
def _rgb(h):return _base._linear('#'+h)
def _bell(b,pos,r,l,body,lip,angle=0,frill=5):
 q=_Builder(body)
 q.profile([(0,0),(r*.25,-.5),(r*.7,-l*.3),(r,-l*.78),(r*.94,-l),(r*.70,-l),(r*.58,-l*.3),(0,-.4)],color=body)
 for j in range(frill):
  t=j*math.tau/frill;q.ball((r*.85*math.cos(t),-l,r*.85*math.sin(t)),(r*.30,.45,r*.30),lip)
 b.parts+=_base._copy_pose(q.finish(),(.32,0,angle),pos=pos)
def _blade_vein(b,pos,ang,w,l,body,vein,curl=2):
 b.blade(pos,ang,w,l,body,curl)
 b.tube([(pos[0]-r*math.sin(ang),pos[1]+r*math.cos(ang),pos[2]+curl*(r/l)**2+.8) for r in b.np.linspace(1,l*.94,25)],.20,vein)
def _flower(b,k,p):
 body=_rgb(p['body']);inside=_rgb(p['inner']);green=_rgb(p['shell']);dark=_rgb(p['accent']);np=b.np
 if k=='comfrey':
  # Symphytum has broad rough basal leaves and a coiled scorpioid cyme,
  # rather than a straight string of bells suspended from a semicircle.
  b.tube([(-7,-31,0),(-5,-8,0),(1,9,0),(11,18,0),(23,14,0),(26,6,0)],1.0,green)
  for pos,ang,w,l in [((-7,-30,-5),-.72,8,39),((-7,-29,-7),.58,7,33),((-5,-16,-6),-.95,6,27)]:
   _blade_vein(b,pos,ang,w,l,green,inside,3)
   for j in range(7):
    r=5+j*3;x=pos[0]-r*math.sin(ang);y=pos[1]+r*math.cos(ang)
    for ss in (-1,1):b.tube([(x+ss*w*.55,y,0),(x+ss*(w*.55+.6),y+.5,1)],.10,inside)
  for pos,r,l,angle in [((4,11,1),3.4,9,-.20),((12,16,2),3.9,10,.12),((20,13,3),3.5,9,.38),((24,6,3),2.8,8,.55)]:
   b.tube([(pos[0]-2,pos[1]+3,0),pos],.35,green);_bell(b,pos,r,l,body,inside,angle,5)
  for x,y,s in [(22,4,2.1),(20,1,1.7),(17,1,1.3)]:b.ball((x,y,3),(s,s*1.3,s),body)
 elif k=='solomons_seal':
  # Polygonatum's leafy arch is built from alternating leaves at each node;
  # flowers occur in separated pairs beneath those actual nodes.
  pts=[(-28+56*u,-22+47*math.sin(u*math.pi*.7),0) for u in np.linspace(0,1,80)];b.tube(pts,1,green)
  for j,u in enumerate((.13,.29,.46,.63,.80,.95)):
   x=-28+56*u;y=-22+47*math.sin(u*math.pi*.7)
   _blade_vein(b,(x,y,-3),-.9 if j%2 else .7,5,20-j*.6,green,inside,2)
   if j in (1,2,3,4):
    for ss in (-1,1):
     px=x+ss*2.5;b.tube([(x,y,1),(px,y-5,2)],.3,green);_bell(b,(px,y-5,2),1.8,8,body,_rgb('79A45A'),ss*.07,6)
  b.tube([(-28,-22,0),(-31,-33,0)],1.1,green)
 else:
  # Convallaria: two large sheathing basal leaves, a narrow raceme carrying
  # six rounded bells down one side, with no shared umbrella-like arch.
  _blade_vein(b,(-5,-33,-5),-.29,10,61,green,inside,5)
  _blade_vein(b,(-5,-33,-7),.43,10,53,green,inside,4)
  b.tube([(-3,-31,0),(-1,-4,0),(0,20,0),(7,31,0)],.65,green)
  for j,(x,y,r) in enumerate([(6,27,2.3),(5,19,3),(5,10,3.7),(4,0,4.2),(3,-10,4.6),(2,-19,4.4)]):
   b.tube([(0,y+4,1),(x,y+2,3),(x+2,y,4)],.25,green)
   # Short near-spherical bells with rolled white teeth distinguish this
   # species from comfrey's much longer straight purple tubes.
   _bell(b,(x+2,y,4),r,r*1.1,body,inside,-.12,6)

def _boat(b,pos,rx,ry,rz,outer,inner):
 # An open fruit husk with a thick cut rim and a real concave inside.
 np=b.np;pts=[];ix=[]
 for j in range(29):
  t=-math.pi/2+j/28*math.pi
  for q in range(17):
   u=q/16*math.pi;pts.append((pos[0]+rx*math.cos(t)*math.cos(u),pos[1]+ry*math.sin(t),pos[2]-rz*math.cos(t)*math.sin(u)))
 for j in range(28):
  for q in range(16):o=j*17+q;n=o+17;ix.extend((o,n,o+1,o+1,n,n+1))
 b.mesh(pts,ix,outer)
 # The inner skin follows the outer hull, remaining visible through the opening.
 v=[(pos[0]+(x-pos[0])*.91,pos[1]+(y-pos[1])*.94,z+.7) for x,y,z in pts];b.mesh(v,ix,inner)
 for ss in (-1,1):b.tube([(pos[0]+ss*rx*math.cos(t),pos[1]+ry*math.sin(t),pos[2]+.5) for t in np.linspace(-math.pi/2,math.pi/2,60)],.65,inner)

def _fruit(b,k,p):
 a=_rgb(p['body']);flesh=_rgb(p['inner']);detail=_rgb(p['accent']);np=b.np
 if k=='durian':
  # Three thick opened husk valves, each containing a few large cream arils.
  for cx,cy,angle,scale in [(-15,2,-.38,.83),(14,0,.42,.86),(0,-9,0,.78)]:
   q=_Builder(a);_boat(q,(0,0,0),11,28,7,a,flesh)
   for j in range(5):q.ball(((-1)**j*2,-17+j*8,1),(6.5,7.5,3.4),flesh)
   for side in (-1,1):
    for j in range(12):
     t=-1.35+j*.24;x=side*10*math.cos(t);y=27*math.sin(t)
     q.tube([(x,y,-1),(x+side*3.5,y+1,-1.8)],.7,detail)
   b.parts+=_base._copy_pose(q.finish(),(0,0,angle),(scale,scale,scale),(cx,cy,0))
  b.tube([(0,18,-4),(0,33,-4)],1.8,detail)
 elif k=='jackfruit':
  # Huge elongated lengthwise section: dense tiny pebbled skin surrounds
  # a white fibrous axis and many separate golden bulbs, not durian's few pods.
  _boat(b,(0,0,0),31,16,9,a,_rgb('D6CF9B'))
  b.ball((0,0,2),(25,3,1.5),_rgb('E4DCAE'))
  for row in (-1,1):
   for j in range(10):
    x=-25+j*5.5;y=row*(7+2*math.sin(j*.3));b.ball((x,y,3),(3.2,5.3,2),flesh)
    b.tube([(x,y-2,5),(x+.2,y+2,5)],.22,detail)
  for j in range(120):
   t=j*2.4;x=31*math.cos(t);y=16*math.sin(t);b.ball((x,y,-1),(1.0,1.0,.7),detail if j%5 else a)
  b.tube([(-31,0,0),(-39,1,0)],2,detail)
 elif k=='soursop':
  # Asymmetric curved heart tapering to one side, sparse soft hooked spines.
  pts=[];ix=[]
  for row in range(33):
   ph=row/32*math.pi;y=28*math.cos(ph);r=math.sin(ph)**.8;cx=6*(1-row/32)**2
   for j in range(41):t=j*math.tau/40;pts.append((-9+cx+16*r*math.cos(t),y,13*r*math.sin(t)))
  for row in range(32):
   for j in range(40):o=row*41+j;n=o+41;ix.extend((o,n,o+1,o+1,n,n+1))
  b.mesh(pts,ix,a)
  for j in range(65):
   ph=.25+(j+.5)/65*(math.pi-.5);t=j*2.4;y=28*math.cos(ph);r=math.sin(ph)**.8;cx=-9+6*(1-ph/math.pi)**2;x=cx+16*r*math.cos(t);z=13*r*math.sin(t)
   b.tube([(x,y,z),(x+2*math.cos(t),y+2,z+2*math.sin(t)),(x+2.7*math.cos(t),y+2.6,z+1.6*math.sin(t))],.27,detail)
  # A detached long triangular slice displays white flesh and flat black seeds.
  q=_Builder(flesh);q.wedge([(-6,-21),(8,-18),(3,23)],5,flesh)
  for j in range(9):z=-16+j*4.2;q.ball(((-1)**j*2,3,z),(1,.25,2),_rgb('343743'))
  b.parts+=_base._copy_pose(q.finish(math.pi/2),(0,0,-.15),pos=(23,-3,3))
  b.tube([(-8,27,0),(-11,35,0)],1.2,detail)
 else:
  # Breadfruit's skin has shallow polygonal areoles, never thorn cones.
  b.ball((-9,5,-2),(22,22,21),a)
  for row in range(7):
   y=-12+row*5
   for j in range(7):
    x=-24+j*5+(row%2)*2.5;d=(x+9)**2+(y-5)**2
    if d>19**2:continue
    z=-2+21*math.sqrt(max(0,1-d/22**2));verts=[]
    for q in range(7):t=q*math.tau/6;xx=x+2.5*math.cos(t);yy=y+2.5*math.sin(t);dd=(xx+9)**2+(yy-5)**2;zz=-2+21*math.sqrt(max(0,1-dd/22**2))+.25;verts.append((xx,yy,zz))
    b.tube(verts,.17,detail)
  q=_Builder(flesh);polygon=[(0,0)]+[(23*math.cos(t),23*math.sin(t)) for t in np.linspace(-.8,.85,30)];q.wedge(polygon,7,flesh)
  for j in range(12):t=-.8+j*1.65/11;q.tube([(21*math.cos(t),4,21*math.sin(t)),(23*math.cos(t),4,23*math.sin(t))],.5,a)
  b.parts+=_base._copy_pose(q.finish(math.pi/2),(0,0,-.25),pos=(15,-15,8))
  b.tube([(-9,27,-2),(-11,35,-2)],1.4,detail)

def geometry(spec,color,base_parts=None):
 if spec.key not in COLORS:raise KeyError(spec.key)
 p=PALETTES[spec.key];b=_Builder(_rgb(p['body']))
 if spec.key in {'comfrey','solomons_seal','lily_of_valley'}:_flower(b,spec.key,p)
 else:_fruit(b,spec.key,p)
 parts=b.finish();np=b.np;xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
 for (v,ix),c,m,r in parts:
  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
 return out
REASONS={
 'comfrey':'큰 거친 뿌리잎+말린 전갈형 꽃차례+긴 보라 통꽃',
 'solomons_seal':'실제 줄기 각 마디의 어긋난 잎과 분리된 쌍꽃',
 'lily_of_valley':'두 큰 잎집과 한쪽 수직 총상꽃차례, 짧고 둥근 6갈래 종',
 'durian':'크고 적은 크림 과육을 담은 가시 껍질 3판 전개',
 'jackfruit':'넓고 긴 가로 절단면, 흰 섬유 축과 많은 독립 황금 과육',
 'soursop':'굽은 비대칭 심장형 몸과 성긴 연한 갈고리, 검은 씨의 긴 흰 절편',
 'breadfruit':'가시 없는 얕은 다각형 표피와 단단한 크림 부채꼴 절편',
}
INTEGRATION={'candidate_only':True,'source_modules_modified':False,'new_material_count':0,'replacement_keys':list(_KEYS),'gpu_review_status':'pending_parent'}
