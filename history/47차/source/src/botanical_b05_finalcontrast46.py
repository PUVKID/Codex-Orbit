"""Five contrasting scenes after actual eight-view b05 review; existing materials only."""
import math
import numpy as np
import decade_botanical_b05_46 as s
import botanical_b05_scenes46 as previous
from decade_botanical_b02_46 import _Builder
KEYS=['teriyaki_sauce','caramel_sauce','minestrone','harira','chocolate_sauce']
COLORS={k:s.COLORS[k] for k in KEYS}
REVISION='b05.finalcontrast.1'
C=s._rgb
W=C('EBDAB3');D=C('422D33');G=C('498153');Y=C('DCAC44');R=C('D94B35')
NOTES={
 'teriyaki_sauce':'Tilted narrow-spout bottle pours a single dark glossy arc onto a fanned grilled fillet; no brush, no multiple hanging drips.',
 'caramel_sauce':'Wide amber continuous ribbon curls into a spiral beside large jagged sugar-glass shards; no brush or straight finger-like streams.',
 'minestrone':'Open rectangular terracotta casserole with hinged upright lid; large red tomato halves, green zucchini wheels, beans, and orange carrots dominate.',
 'harira':'Low hand-painted earthenware bowl without handles with chickpeas, green herbs, and lentils, paired with a tall chebakia lattice and split lemon.',
 'chocolate_sauce':'Slanted white marble slab carries a wide dark chocolate pool pushed by a broad scraper; large scored melting chocolate bar and ivory jug at one side.'}
def _finish(b):
 parts=b.finish(.48);xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;sc=66/max(hi-lo);out=[]
 for (v,ix),c,m,r in parts:
  v=v.copy();v[:,:3]=(v[:,:3]-center)*sc;out.append(((v,ix),c,m,r))
 return out
def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in COLORS:return previous.geometry(spec,color,base_parts)
 b=_Builder(color);a,i,c=s._p(k)
 if k=='teriyaki_sauce':
  # One broad tapered fillet; its lacquer is a continuous material surface.
  b.box((0,-20,5),(52,2,33),C('557E8A'))
  for j in range(5):
   q=_Builder(C('CA835A'));q.wedge([(-5,-13),(5,-13),(4,12),(-3,16)],5,C('CA835A'),-15);q.wedge([(-5,-13),(5,-13),(4,12),(-3,16)],.8,C('6B3028'),-9.5)
   for z in (-7,0,7):q.tube([(-4,-8.4,z),(4,-8.4,z+1)],.45,D)
   s._place(b,q.finish(),(-17+j*8,0,2+j*.5),1,(0,(j-2)*.13,0))
  q=_Builder(C('446969'));q.profile([(0,-12),(6,-12),(7,3),(3,10),(2,19),(0,19)],color=C('446969'));q.profile([(0,17),(2.5,17),(2.5,21),(0,21)],color=D)
  s._place(b,q.finish(),(-15,22,-8),1,(0,0,-.9));s._stream(b,(1,33,-8),(14,-7,5),1.25,C('672C25'),7)
  for j in range(14):b.ball((-15+j*2.3,-7,3+math.sin(j)*5),(.6,.25,.8),W)
 elif k=='caramel_sauce':
  b.box((0,-21,0),(52,2,36),C('566C8E'))
  # Large recognizable brittle triangular planes contrast with fluid folded ribbons.
  for j,(x,z,h) in enumerate([(-21,-8,26),(-11,-6,20),(0,-9,15)]):
   pts=[(x-4,-19,z),(x+7,-19,z+2),(x+1,h-19,z-1)]
   b.mesh(pts+[ (px,py,pz+.9) for px,py,pz in pts ],[0,1,2,5,4,3,0,3,4,0,4,1,1,4,5,1,5,2,2,5,3,2,3,0],C('C58124') if j%2 else C('E2AC35'))
  # Swept flat band; its width reads as flowing caramel rather than thin strings.
  pts=[]
  for j,t in enumerate(np.linspace(0,1,60)):
   x=17-13*t+7*math.sin(t*math.tau);y=29-45*t;z=6+7*math.sin(t*math.pi)
   pts.extend([(x-2.6,y,z),(x+2.6,y,z)])
  ix=[]
  for j in range(59):q=j*2;ix += [q,q+1,q+2,q+1,q+3,q+2]
  b.mesh(pts,ix,C('DA972A'))
  b.tube([(10+8*t*math.cos(t*math.pi*4),-17,7+6*t*math.sin(t*math.pi*4)) for t in np.linspace(0,1,100)],1.3,C('C58124'))
  b.ball((17,30,6),(8,1,7),C('A87846'));b.tube([(21,30,5),(31,33,1)],1.2,C('A87846'))
 elif k=='minestrone':
  terracotta=C('AD593D');y=s._vessel(b,23,12,-16,terracotta,a,square=True)
  # Rectangular upright lid becomes the dominant silhouette, without pot handles.
  q=_Builder(terracotta);q.box((0,0,0),(45,3,37),terracotta);q.box((0,3,0),(11,3,5),C('6D3B40'));s._place(b,q.finish(),(0,6,-18),1,(1.1,0,0))
  for j in range(5):
   x=-17+j*8;z=(-1)**j*8;s._disc(b,(x,-8,z),5,G,2);s._disc(b,(x,-6.7,z),3.8,C('C9D17B'),.5)
  for j in range(3):s._disc(b,(-14+j*14,-7,5),5,R,2)
  for j in range(14):b.box((-19+j%5*9,-7,j//5*8-9),(3.5,4,4),C('E99A39'),angle=j*.4)
  s._beans(b,(0,-4,0),20,W,18,11,1.7)
 elif k=='harira':
  terracotta=C('B36B42');y=s._vessel(b,21,9,-19,terracotta,a)
  for j in range(18):
   t=j*math.tau/18;b.ball((20*math.cos(t),-16,20*math.sin(t)),(.8,1.6,.8),C('3E8B8D'))
  s._beans(b,(0,y+1,0),28,C('E2C27C'),16,15,2)
  for j in range(13):s._leaf(b,(12*math.cos(j),y+3,10*math.sin(j)),j,1.8,7,G,3)
  # Chebakia has interwoven fried dough loops, an independent tall side silhouette.
  for j in range(4):
   b.tube([(22+5*math.cos(t),-12+5*j+4*math.sin(t),-5+3*math.sin(t*2)) for t in np.linspace(0,math.tau,60)],1.1,C('B47832'),closed=True)
  q=_Builder(Y);s._disc(q,(0,0,0),8,Y,3);s._disc(q,(0,2,0),6.8,W,.7)
  for j in range(7):t=j*math.tau/7;q.tube([(0,2.5,0),(6*math.cos(t),2.5,6*math.sin(t))],.35,Y)
  s._place(b,q.finish(),(-24,-11,7),1,(.85,0,0))
 elif k=='chocolate_sauce':
  # Wide rectangular marble slab and scraper: no round handled cooking silhouette.
  b.box((0,-18,0),(55,4,37),C('CAD1CF'));b.ball((-3,-14,1),(22,.9,13),D)
  for j in range(4):
   x=-20+j*8;b.box((x,-10,-7),(7,5,10),C('583238'))
   b.tube([(x-3,-7,-7),(x+3,-7,-7)],.3,C('9A6250'))
  q=_Builder(C('9EAAA9'));q.box((0,0,0),(25,1,12),C('9EAAA9'));q.tube([(-10,1,-4),(10,1,-4)],1.5,C('8D5B41'));s._place(b,q.finish(),(5,4,2),1,(.8,0,.3))
  # Small cream jug tips diagonally, producing a single contrasting cream swirl.
  q=_Builder(W);q.profile([(0,-7),(6,-7),(7,5),(5,7),(4,5),(4,-4),(0,-4)],color=W);s._place(b,q.finish(),(22,15,-9),1,(0,0,-.65));s._stream(b,(27,21,-9),(7,-12,2),.6,W,-4)
  b.tube([(4+5*t*math.cos(t*math.tau*2),-12,3+4*t*math.sin(t*math.tau*2)) for t in np.linspace(0,1,70)],.55,W)
 return _finish(b)
