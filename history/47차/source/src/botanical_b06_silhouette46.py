"""Eight b06 silhouette rebuilds after actual 2030 Oct/Nov GPU sheets. Existing keys only."""
import math
import numpy as np
import decade_botanical_b06_46 as s
from decade_botanical_b02_46 import _Builder
KEYS=['roast_chicken','chicken_tandoori','lechon','meatloaf','pate_en_croute','meat_terrine','beef_wellington','turducken']
COLORS={k:s.COLORS[k] for k in KEYS}
REVISION='b06.silhouette.1'
C=s.C;W=s.W;D=s.D;G=s.G;Y=s.Y
NOTES={
'roast_chicken':'Pear-shaped upright breast, folded triangular wings, two tied drumsticks and projecting white bone ends; no shared bird helper.',
'chicken_tandoori':'One opened half chicken as a broad thin red irregular plane with exposed ivory backbone, curved ribs, one splayed leg and charred cuts.',
'lechon':'Long horizontal pig with separate broad head, projecting two-nostril snout, pointed ears, four long legs with split hooves, curled tail and lifted crackling.',
'meatloaf':'Long irregular loaf broken obliquely at one end, contiguous coarse mince fragments and crimson glaze flowing over the tear; no separate intact slice.',
'pate_en_croute':'Tall flat-bottom pastry arch with a single exposed vertical minced-pate cross-section and crimped edges; no detached rectangular slice.',
'meat_terrine':'Uncovered open metal mold, high folded bacon lining and three broad stepped meat layers with gelatin edge; no loaf-plus-slice composition.',
'beef_wellington':'Low long flat-bottom arched pastry log with crossing lattice, pink oval beef and dark mushroom ring at one carved end; no round detached slice.',
 'turducken':'Rear turkey half-body and two projecting turkey legs, front nested irregular turkey/duck/chicken breast cross-sections; no cylindrical roll or detached disc.'}
def cross_arch(b,cx,y0,z,rx,height,c):
 pts=[(cx-rx,y0,z),(cx+rx,y0,z)]+[(cx+rx*math.cos(t),y0+height*math.sin(t),z) for t in np.linspace(0,math.pi,36)]
 b.mesh(pts,[v for j in range(1,len(pts)-1) for v in (0,j,j+1)],c)
def loaf_arch(b,rx,height,length,c,y0=-17):
 # Long arched shell with truly flat bottom and explicit end faces.
 verts=[]
 for z in (-length/2,length/2):
  verts.extend([(rx*math.cos(t),y0+height*math.sin(t),z) for t in np.linspace(0,math.pi,40)])
 n=40;ix=[]
 for j in range(n-1):ix += [j,j+1,n+j,j+1,n+j+1,n+j]
 verts += [(-rx,y0,-length/2),(rx,y0,-length/2),(-rx,y0,length/2),(rx,y0,length/2)]
 ix += [80,81,82,81,83,82];b.mesh(verts,ix,c)
 cross_arch(b,0,y0,length/2,rx,height,c);cross_arch(b,0,y0,-length/2,rx,height,c)
def back_half(b,pos,sc,c):
 vs=[];ix=[]
 for j,theta in enumerate(np.linspace(.015,math.pi-.015,30)):
  for phi in np.linspace(-math.pi,0,40):vs.append((pos[0]+sc[0]*math.sin(theta)*math.cos(phi),pos[1]+sc[1]*math.cos(theta),pos[2]+sc[2]*math.sin(theta)*math.sin(phi)))
 for j in range(29):
  for n in range(39):q=j*40+n;ix += [q,q+1,q+40,q+1,q+41,q+40]
 b.mesh(vs,ix,c)
def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in COLORS:return base_parts
 b=_Builder(color);_,aa,ii,cc,_=s.DATA[k];a,i,c=C(aa),C(ii),C(cc)
 if k=='roast_chicken':
  # Characteristic high breast and very compact tucked wings.
  b.ball((0,-2,-3),(13,14,19),a);b.ball((0,5,-6),(10,10,14),a)
  for side in (-1,1):
   b.ball((side*11,-10,12),(7,5,10),a);b.tube([(side*12,-8,17),(side*6,-7,26)],2.6,i);b.ball((side*5,-6,27),(2.6,2,2.8),W)
   b.wedge([(side*11,-15),(side*17,-5),(side*10,5)],4,a,-3)
  b.tube([(-7,-5,24),(0,-2,23),(7,-5,24)],.65,W);b.tube([(0,10,-15),(0,12,5)],.4,i)
 elif k=='chicken_tandoori':
  # Flat half bird: actual rib cut plane, one leg, one wing, broad charred red skin.
  red=C('C94B33');ivory=C('E5C792');char=C('54363A')
  b.mesh([(-22,-12,-20),(-6,-10,-24),(10,-11,-13),(13,-10,7),(3,-12,20),(-16,-11,14),(-23,-11,-3)],[0,1,6,1,2,6,2,3,6,3,4,5,3,5,6],red)
  b.tube([(-18,-9,-21),(-14,-7,-6),(-9,-8,12)],1.1,ivory)
  for j in range(5):
   z=-16+j*6;b.tube([(-16+j,-7,z),(-7,-6,z-1),(4,-8,z+3)],.65,ivory)
  b.ball((13,-10,16),(7,3.5,11),red);b.tube([(15,-9,22),(26,-10,29)],2.5,red);b.tube([(25,-10,28),(30,-10,31)],1.3,ivory)
  b.wedge([(3,-18),(19,-26),(17,-11)],3,red,-11)
  for j in range(6):b.tube([(-5+j*2,-8,-18+j*6),(7+j,-8,-15+j*6)],.75,char)
  for j in range(8):b.ball((-17+j*4,-8,6*math.sin(j)),(.9,.3,1.4),char)
 elif k=='lechon':
  copper=C('AE6736');skin=C('C88842');snout=C('D5A16C')
  b.ball((-3,-1,0),(27,10,12),copper);b.ball((27,-3,0),(11,8,9),skin);b.ball((37,-4,0),(6,4,6),snout)
  for z in (-2.5,2.5):b.ball((42,-3,z),(.8,1.2,1),D)
  for z in (-7,7):
   b.wedge([(25,z-3),(32,z),(23,z+3)],10,skin,3);b.ball((31,1,z),(.7,.7,.7),D)
   for x in (-20,15):
    b.tube([(x,-4,z),(x+3,-18,z*1.6)],2.7,copper);b.box((x+3,-19,z*1.6),(5,3,4),D);b.tube([(x+3,-21,z*1.6-2),(x+3,-18,z*1.6+2)],.3,snout)
  b.tube([(-29,0,0),(-35,3,0),(-37,7,1),(-34,9,2),(-31,6,2)],.9,skin)
  for j in range(7):x=-24+j*7;b.tube([(x,6,-8),(x+3,9,0),(x,6,8)],.35,D)
  # A small lifted crackling flap remains attached along the side of the pig.
  b.mesh([(-16,5,9),(-4,8,10),(5,5,10),(-16,11,16),(-4,13,15),(5,8,13)],[0,1,3,1,4,3,1,2,4,2,5,4],skin)
 elif k=='meatloaf':
  # Soft irregular loaf whose ripped end exposes mince instead of a detached slice.
  verts=[(-15,-17,-25),(13,-17,-23),(15,-15,17),(-11,-16,25),(-13,0,-22),(10,3,-20),(13,-2,15),(-9,1,20)]
  b.mesh(verts,[0,1,4,1,5,4,1,2,5,2,6,5,2,3,6,3,7,6,3,0,7,0,4,7,4,5,6,4,6,7,0,3,2,0,2,1],a)
  b.mesh([(-12,1,-21),(9,4,-19),(12,-1,15),(-8,2,19)],[0,1,2,0,2,3],C('A4324D'))
  for j in range(35):
   t=j*2.4;r=9*math.sqrt((j+.5)/35);b.ball((r*math.cos(t),-10+r*.4*math.sin(t),21+j%4*.8),(2,1.2,1.8),i if j%3 else D)
  b.tube([(-7,0,17),(-6,-5,23),(-2,-9,25)],1.2,C('A4324D'));b.ball((9,-14,24),(5,2.5,4),i)
 elif k=='pate_en_croute':
  # Tall upright pie arch, much higher than the low Wellington log.
  loaf_arch(b,15,33,23,a,-17);cross_arch(b,0,-14,12.2,12,27,i)
  for j in range(25):
   x=-10+j%5*5;y=-11+j//5*4.5
   if x*x/144+(y+14)**2/729<1:b.box((x,y,12.6),(2,2,1),W if j%3 else c)
  for j in range(11):t=j*math.pi/10;b.ball((15*math.cos(t),-17+33*math.sin(t),12),(1.5,1.2,1.7),W)
  for j in range(3):b.profile([(0,0),(2,0),(2,3),(0,3)],(0,15,-8+j*8),D)
 elif k=='meat_terrine':
  # Real open metal mold has three narrow walls; it is not an unrelated platform.
  steel=C('7B9BA4');b.box((0,-18,0),(38,2,33),steel);b.box((-19,-7,0),(1,23,33),steel);b.box((0,-7,-17),(38,23,1),steel)
  for j,(col,y) in enumerate([(C('996173'),-14),(W,-7),(C('B8896D'),0)]):
   b.box((-1+j*1.5,y,1),(33-j*3,5,28-j*2),col)
   for n in range(5):b.tube([(-14+n*6,y+3,-11),(-12+n*5,y+4,0),(-14+n*6,y+3,13)],.45,c if j==1 else i)
  # Bacon lining peels up from the high side rather than a rectangular detached slice.
  for j in range(3):b.tube([(-16,-12,-10+j*10),(-17,9,-10+j*10),(-10,13,-10+j*10),(-6,8,-10+j*10)],1.2,a)
  b.box((24,-14,0),(1,18,32),steel)
 elif k=='beef_wellington':
  loaf_arch(b,13,21,48,a,-17);cross_arch(b,0,-14,24.3,10,15,D);b.ball((0,-6,25),(7,6,.5),C('D78486'))
  # Lattice belongs to the pastry surface. It follows the arch, not a round tube.
  for j in range(9):
   z=-21+j*5;b.tube([(-11,-7,z-3),(0,4,z+2),(11,-7,z+7)],.65,W);b.tube([(-11,-7,z+7),(0,4,z+2),(11,-7,z-3)],.65,i)
  b.tube([(-8,-13,25),(-7,-8,25),(0,0,25),(7,-8,25),(8,-13,25)],.4,C('E6B3A0'))
 elif k=='turducken':
  turkey=C('D1A263');turkeymeat=C('E4C9A6');duck=C('A76775');chicken=C('EFE0BC')
  back_half(b,(0,-1,-2),(22,17,23),turkey)
  # The opened face is irregular and nested, with flat but unequal breast contours.
  b.ball((0,-1,0),(20,15,.8),turkeymeat);b.ball((-2,-1,1),(14,12,.7),C('657A52'));b.ball((-2,0,2),(12,10,.6),duck);b.ball((-3,0,3),(7,7,.5),C('9A784D'));b.ball((-3,1,4),(5,5,.5),chicken)
  for side in (-1,1):
   b.ball((side*19,-10,-9),(7,5,11),turkey);b.tube([(side*20,-9,-2),(side*27,-8,11)],2.6,turkeymeat);b.ball((side*28,-8,13),(3,2,3),W)
  for j in range(5):b.tube([(-16+j*8,-10,-17),(-13+j*6,12,-15)],.5,W)
 parts=b.finish(.52);xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;sc=66/max(hi-lo);out=[]
 for (v,ix),co,m,r in parts:
  v=v.copy();v[:,:3]=(v[:,:3]-center)*sc;out.append(((v,ix),co,m,r))
 return out
