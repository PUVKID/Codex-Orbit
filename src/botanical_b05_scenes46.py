"""Scene replacements from the four actual 2030 Jan-Apr sheets. Existing keys only."""
import math
import numpy as np
import decade_botanical_b05_46 as s
from decade_botanical_b02_46 import _Builder
KEYS='caesar_salad caprese_salad greek_salad nicoise_salad waldorf_salad panzanella fattoush coleslaw gado_gado larb_salad ceviche sunomono palmito_salad salpicon_salad lyonnaise_salad wurstsalat lentil_salad bhel_puri laphet_thoke rujak_salad tom_yum minestrone clam_chowder harira espagnole_sauce marinara_sauce teriyaki_sauce satay_peanut_sauce caramel_sauce chocolate_sauce creme_anglaise_sauce'.split()
COLORS={k:s.COLORS[k] for k in KEYS}
REVISION='b05.scene.1'
NOTES={}
def C(h):return s._rgb(h)
W=C('F0DFBC');G=C('438B57');R=C('D74538');D=C('453339');Y=C('E8B841');B=C('A56A3D')
def leaf(b,p,w,l,ang=0,c=G):s._leaf(b,p,ang,w,l,c,5)
def disk(b,p,r,c,h=1):s._disc(b,p,r,c,h)
def board(b,c=B):b.box((0,-18,0),(55,2,37),c)
def ring(b,p,r,c):b.ring(p,r,.65,c)
def strands(b,p,count,c,length=20,spread=15):
 for j in range(count):
  x=p[0]+spread*math.cos(j*2.4)*math.sqrt((j+.5)/count);z=p[2]+spread*.6*math.sin(j*2.4)
  b.tube([(x,p[1],z),(x+2,p[1]+3,z+length*.4),(x-2,p[1]+1,z+length)],.45,c)
def tomato(b,p,r=7):
 disk(b,p,r,R,1.4)
 for j in range(5):
  a=j*math.tau/5;b.ball((p[0]+r*.6*math.cos(a),p[1]+1,p[2]+r*.6*math.sin(a)),(1.2,.25,1.7),Y)
def beans(b,p,n=24,c=W,rx=16,rz=10,size=2):s._beans(b,p,n,c,rx,rz,size)
def pot(b,liquid,r=23,y=-15):return s._vessel(b,r,20,y,C('416473'),liquid,True)
def salad(b,k,a,i,c):
 if k=='caesar_salad':
  board(b,C('594C70'))
  for j in range(3):
   x=(j-1)*15;leaf(b,(x,-13,-12),8,36,.12*(j-1));b.tube([(x,-12,-10),(x,-8,18)],.8,W)
   for q in range(3):b.box((x+(-1)**q*3,-7, q*9-6),(5,4,5),B,angle=q*.6)
   b.box((x,-4,7),(3,.5,19),W,angle=.3)
 elif k=='caprese_salad':
  board(b,C('3A6F79'))
  for j in range(5):
   p=(-20+j*10,-13,(-1)**j*6);tomato(b,p,7);disk(b,(p[0]+3,-10,p[2]+2),5.5,W,2);leaf(b,(p[0],-8,p[2]),3,10,j*.8)
 elif k=='greek_salad':
  board(b,C('73476A'));b.box((2,-5,0),(24,15,21),W,angle=.15)
  for j in range(15):b.ball((j%5*10-22,-10,j//5*12-11),(4,3,4),R if j%2 else G)
  for j in range(7):b.ball((12*math.cos(j),5,8*math.sin(j)),(1,.4,1),G)
  for j in range(5):b.ball((-16+j*8,-5,15),(2,2,3),D)
 elif k=='nicoise_salad':
  board(b,C('637F93'));b.ball((-9,-6,0),(13,7,10),C('BB8A77'))
  for j in range(5):b.tube([(-19+j*4,0,-7),(-14+j*4,2,6)],.5,W)
  for j in range(2):s._egg(b,(15,-8,j*15-7),1.3)
  for j in range(6):b.tube([(-20+j*3,-13,-16),(-12+j*3,-8,15)],.9,G)
 elif k=='waldorf_salad':
  board(b,C('7E5274'))
  for x,z in [(-15,0),(0,9),(14,-6)]:
   b.wedge([(x-6,z-9),(x+7,z-4),(x+4,z+9)],7,R,-12);b.wedge([(x-4,z-7),(x+5,z-3),(x+3,z+7)],6,W,-10)
  for j in range(5):b.box((-18+j*8,-2,-11),(3,4,20),C('87AB64'),angle=.2)
  for j in range(4):b.ball((-14+j*9,2,10),(3,2,4),B);b.tube([(-15+j*9,4,8),(-13+j*9,4,12)],.4,D)
 elif k=='panzanella':
  board(b,C('5C8797'))
  for j in range(5):
   x=-18+j*9;z=(-1)**j*7;b.box((x,-8,z),(10,12,11),B,angle=j*.6);b.box((x,-1,z),(8,1,9),W,angle=j*.6)
   for q in range(3):b.ball((x+q-2,0,z+q),(1,.6,1),D)
  for x,z in [(-19,-9),(0,14),(20,-10)]:tomato(b,(x,-10,z),6)
  ring(b,(2,6,0),8,C('C57D9D'))
 elif k=='fattoush':
  for j in range(6):leaf(b,(0,-15,0),7,25,j*math.tau/6)
  for j in range(3):
   x=(j-1)*15;q=_Builder(B);q.wedge([(-8,-8),(8,-8),(0,12)],1.3,B);s._place(b,q.finish(),(x,0,0),1,(.4+j*.3,0,.2*(j-1)))
  for j in range(4):tomato(b,(-15+j*10,-7,12),4)
 elif k=='coleslaw':
  board(b,C('644B7D'));strands(b,(0,-9,-14),65,W,25,20);strands(b,(0,-5,-10),22,C('DC7E39'),25,17);strands(b,(0,-3,-10),18,C('9A4D85'),24,16)
  # Serving tongs lift a distinct tall bundle of cabbage ribbons.
  for x in (-6,6):b.tube([(x,27,-3),(x,5,3),(x,-1,8)],.9,C('7D9DA5'))
  for j in range(9):b.tube([(-4+j,24,-3),(-5+j,10,3),(-8+j,-1,9)],.5,W)
 elif k=='gado_gado':
  board(b,C('895A4B'))
  for j in range(3):b.box((-16+j*15,-9,0),(11,13,12),W,angle=.1);b.ball((-16+j*15,-1,0),(7,1,8),B)
  for j in range(4):leaf(b,(-21+j*14,-13,-13),5,17,.2)
  s._egg(b,(0,-9,17),1.5);b.tube([(-21,9,0),(-10,5,2),(0,0,3),(20,0,1)],1.5,B)
 elif k=='larb_salad':
  for j in range(3):
   x=(j-1)*19;leaf(b,(x,-13,-10),10,28,0,C('65A85E'));s._dice(b,(x,-5,3),17,a,6,8,(2.7,2,2.7));leaf(b,(x,-1,6),2.5,8,.4)
  for j in range(3):ring(b,((j-1)*18,1,2),4,C('C97AA8'))
 elif k=='ceviche':
  # Broad scallop serving shell rather than another round plate.
  for j in range(9):
   ang=(j-4)*.21;b.tube([(0,-16,-15),(20*math.sin(ang),-11,7),(28*math.sin(ang),-6,20)],2,W)
  for j in range(7):b.box((-15+(j%4)*10,-4,-3+j//4*12),(8,5,7),C('EFE1D4'),angle=j*.45)
  for j in range(3):ring(b,(-10+j*11,2,3),6,C('B75691'))
  disk(b,(20,-6,-9),6,G,2);disk(b,(20,-4,-9),5,Y)
 elif k=='sunomono':
  board(b,C('4A7891'))
  for j in range(14):
   x=-23+j*3.4;z=8*math.sin(j*.4);disk(b,(x,-10+j*.35,z),7,G,1);disk(b,(x,-9.3+j*.35,z),5.7,C('C8DE8A'),.4)
  for j in range(18):b.ball((-20+j*2.2,-4,7*math.sin(j*.4)),(.5,.3,.7),W)
 elif k=='palmito_salad':
  board(b,C('3D7E75'))
  for j in range(3):
   x=-16+j*16;b.profile([(0,0),(6,0),(6,14-j*3),(0,14-j*3)],(x,-13,0),W)
   for rr in (2,4):ring(b,(x,1-j*3,0),rr,C('BEBD83'))
  for j in range(3):leaf(b,(-17+j*17,-12,12),5,16,.7,C('98AD50'))
 elif k=='salpicon_salad':
  board(b,C('3A7985'));strands(b,(0,-12,-10),48,a,25,20)
  for j in range(8):b.tube([(-22+j*6,-3,0),(-19+j*6,1,10),(-21+j*6,3,17)],.8,R if j%2 else G)
  b.tube([(-3,26,3),(-2,5,4)],.8,C('B5C3BC'))
  for j in range(7):b.tube([(-4+j,22,3),(-6+j,10,5),(-13+j,2,10)],.55,a)
 elif k=='lyonnaise_salad':
  for j in range(18):leaf(b,(0,-12,0),2,26,j*2.4,C('739745'))
  b.ball((0,0,1),(12,4,12),W);b.ball((5,2,4),(6,1,6),Y);b.tube([(5,2,4),(10,1,6),(13,-4,9)],1.3,Y)
  for j in range(7):b.box((19*math.cos(j),-4,16*math.sin(j)),(6,4,4),C('B65D49'),angle=j)
 elif k=='wurstsalat':
  board(b,C('496C83'))
  for j in range(18):b.tube([(-20+j*2.4,-11,-10),(-15+j*2.3,-6,9),(-18+j*2.2,-4,14)],1.25,C('C57685'))
  for j in range(4):ring(b,(-15+j*10,1,0),7,C('C77EAE'))
  for j in range(3):b.box((-16+j*16,3,10),(4,3,17),G,angle=.4)
 elif k=='lentil_salad':
  # Lentils cascade out of a broad serving scoop, exposing individual flattened seeds.
  board(b,C('714F72'));beans(b,(0,-12,3),95,a,22,13,1.35)
  q=_Builder(C('749FA2'));q.ball((0,0,0),(10,1,13),C('749FA2'));q.tube([(0,0,-9),(0,0,-28)],1,C('749FA2'));beans(q,(0,2,0),25,a,7,10,1.5);s._place(b,q.finish(),(0,14,-6),1,(.9,0,.3))
  for j in range(12):b.ball((5*math.cos(j),10-j*1.5,4+4*math.sin(j)),(1.5,.7,2),a)
 elif k=='bhel_puri':
  # Open folded paper cone filled with puffed rice and sev, not a shallow dish.
  b.profile([(0,-22),(3,-19),(17,8),(16,9),(2,-18),(0,-22)],color=C('BA9470'))
  for j in range(65):
   t=j*2.4;r=14*math.sqrt((j+.5)/65);b.ball((r*math.cos(t),9+(1-r/15)*7,r*math.sin(t)),(1,.7,2.8),W)
  strands(b,(0,15,-4),15,Y,8,9)
  for j in range(7):b.box((9*math.cos(j),15,8*math.sin(j)),(2.5,2,2.5),R)
 elif k=='laphet_thoke':
  board(b,C('9A6845'))
  # Clearly separated ingredient heaps flank the large folded fermented tea leaves.
  for j in range(9):leaf(b,(-4,-6,-4),4,16,j*2.4,C('344F39'))
  beans(b,(-19,-12,8),17,W,5,8,1.6);beans(b,(18,-12,8),17,B,5,8,2);strands(b,(0,-12,-15),16,Y,6,9)
 elif k=='rujak_salad':
  board(b,C('6E5175'))
  for j in range(5):
   x=(j-2)*10;b.wedge([(x-4,-13),(x+4,-13),(x+3,16)],8,[Y,W,C('ED9B57'),G,C('DBB6A7')][j],-13)
   b.tube([(x,-3,-6),(x+2,-2,4),(x,-2,11)],1.1,B)
  b.tube([(-20,22,-4),(15,22,-4)],.5,B)
  for x in (-20,15):b.wedge([(x-3,-3),(x+3,-3),(x+2,8)],8,Y,15)

def soups(b,k,a,i,c):
 if k=='tom_yum':
  y=pot(b,a,21,-19)
  # One large curled prawn rises out of the broth on a ladle.
  pts=[(7+12*math.cos(t),10,7+12*math.sin(t)) for t in np.linspace(.1,5.1,32)];b.tube(pts,3.4,C('E47A47'))
  for j in range(9):
   t=.3+j*.5;x=7+12*math.cos(t);z=7+12*math.sin(t);b.tube([(x,13,z-2),(x,14,z+2)],.4,W)
  b.ball((-12,y+3,0),(7,2,6),W);b.tube([(-17,y,-12),(-5,y+12,-4)],1.3,G)
 elif k=='minestrone':
  y=pot(b,a,23,-18)
  # Raised perforated skimmer displays big cut vegetables above a deep pot.
  b.ball((5,16,0),(14,1,11),C('839B99'));b.tube([(16,16,0),(30,31,0)],1,C('839B99'))
  for j in range(12):b.box((-5+j%4*6,18,j//4*6-6),(4,5,4),[G,R,Y][j%3],angle=j*.2)
  beans(b,(2,20,0),8,W,10,7,1.8);beans(b,(0,y+2,0),22,W)
 elif k=='clam_chowder':
  # Hollowed crusty bread bowl with torn lid and conspicuous open clams.
  b.profile([(0,-22),(13,-22),(23,-10),(24,3),(20,7),(18,4),(17,-6),(0,-7)],color=B);disk(b,(0,-4,0),17,i,1)
  for j in range(3):
   x=-13+j*13;q=_Builder(C('A4A3AB'));q.ball((0,0,0),(6,1,9),C('A4A3AB'));q.tube([(0,1,-7),(0,1,8)],.3,D);s._place(b,q.finish(),(x,9,0),1,(.85,0,0));b.ball((x,1,4),(3,2,4),W)
  b.ball((-22,-15,12),(10,3,11),B)
 elif k=='harira':
  y=pot(b,a,19,-20);beans(b,(0,y+2,0),24,W,15,14,2)
  b.ball((0,19,0),(11,1,10),C('96804E'));b.tube([(8,19,0),(24,30,-4)],1,B)
  for j in range(12):b.ball((7*math.cos(j),20,6*math.sin(j)),(2,1.5,2.4),W)
  for j in range(15):b.ball((5*math.cos(j),16-j*1.8,4*math.sin(j)),(1.4,1,1.8),W if j%2 else a)

def sauces(b,k,a,i,c):
 if k=='espagnole_sauce':
  # Roasted bones and mirepoix in a rectangular reduction pan, straining into jug.
  b.box((-9,-13,-3),(35,8,26),C('667A87'));b.box((-9,-8,-3),(31,1,23),a)
  for j in range(3):
   x=-20+j*11;b.tube([(x,-5,-10),(x+3,2,7)],1.7,W)
   for z in (-10,7):b.ball((x+(3 if z==7 else 0),-5 if z==-10 else 2,z),(3,2,2.7),W)
  s._dice(b,(-9,-3,-2),14,R,12,9,(3,3,3));b.profile([(0,-18),(7,-18),(8,-1),(0,-1)],(22,0,8),c);s._stream(b,(5,0,5),(22,-2,8),1,a,2)
 elif k=='marinara_sauce':
  # Tilted sauce-filled pan pours a wide ribbon, with large crushed tomatoes.
  q=_Builder(c);y=s._vessel(q,18,8,-3,c,a,True)
  for j in range(3):tomato(q,(-10+j*10,y+1,0),6)
  s._place(b,q.finish(),(-9,13,0),1,(0,0,-.6));b.profile([(0,-22),(12,-22),(16,-8),(0,-8)],(16,0,4),W);s._stream(b,(7,7,4),(16,-8,4),2,a,2);leaf(b,(-15,24,0),5,15,.5)
 elif k=='teriyaki_sauce':
  # Brush and glossy lacquer test on three large grilled strips beside reduction tray.
  board(b,C('4E7781'))
  for j in range(3):
   x=-15+j*14;b.box((x,-10,4),(10,8,23),B);b.box((x,-5,4),(10,1,23),a)
   for z in (-3,4,11):b.tube([(x-5,-3,z),(x+5,-3,z)],.55,D)
  b.box((0,14,3),(13,5,5),B)
  for j in range(9):b.tube([(-5+j*1.3,12,3),(-5+j*1.3,2,5)],.45,a)
  b.tube([(0,16,3),(0,32,3)],1.7,B)
 elif k=='satay_peanut_sauce':
  # Thick sauce coating a raised skewered morsel, with broken peanuts large enough to read.
  y=s._vessel(b,17,12,-17,c,a);b.tube([(-10,0,0),(17,29,0)],.5,B)
  for j in range(3):
   x=-3+j*6;b.box((x,7+j*7,0),(9,8,8),B,angle=.1);b.ball((x,12+j*7,0),(5,1,5),a)
  s._stream(b,(7,13,0),(0,y+1,0),1.2,a,2)
  for j in range(7):b.ball((-21+j*2,-14,14),(2.5,1.5,4),W);b.tube([(-22+j*2,-12,12),(-20+j*2,-12,16)],.3,B)
 elif k=='caramel_sauce':
  # Amber ribbons stretch between elevated spatula and irregular sugar shard.
  b.box((0,-18,0),(48,2,33),C('507583'))
  for j in range(5):b.wedge([(-22+j*8,-9),(-12+j*7,-6),(-18+j*8,12)],2,a,-15+j*.8)
  b.box((0,23,0),(19,3,8),B);b.tube([(0,24,-3),(0,36,-9)],1,B)
  for j in range(5):s._stream(b,(-7+j*3.5,21,1),(-15+j*7,-10,6),.7,a,3)
 elif k=='chocolate_sauce':
  # Melting chopped chocolate over a water bath, a coated spatula raised sideways.
  y=pot(b,C('668894'),20,-21);b.profile([(0,-8),(16,-8),(20,6),(18,7),(15,-4),(0,-4)],color=C('AB9E94'));disk(b,(0,-2,0),15,a)
  for j in range(4):b.box((-8+j*5,1,-3),(5,4,7),D,angle=.2*j)
  b.box((15,19,0),(10,16,4),a);b.tube([(15,26,0),(15,39,0)],1.1,B);s._stream(b,(14,11,2),(4,-1,2),1,a,2)
 elif k=='creme_anglaise_sauce':
  # Custard coats the back of a large upright spoon with finger-drawn clearance line.
  y=s._vessel(b,18,11,-19,c,a);q=_Builder(C('81969C'));q.ball((0,0,0),(8,1.4,12),C('81969C'));q.ball((0,1.4,0),(7,.5,11),a);q.tube([(-5,2,0),(5,2,0)],.9,C('81969C'));q.tube([(0,0,-10),(0,0,-30)],1,C('81969C'));s._place(b,q.finish(),(0,17,0),1,(1.1,0,.3))
  b.tube([(-23,-15,8),(-20,-2,1),(-16,7,-6)],.8,D);b.tube([(-20,-15,8),(-17,-2,1),(-13,7,-6)],.5,D)

def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in COLORS:return base_parts
 b=_Builder(color);a,i,c=s._p(k)
 if k in s._GROUPS['botanical_b05_salads']:salad(b,k,a,i,c)
 elif k in s._GROUPS['botanical_b05_soups']:soups(b,k,a,i,c)
 else:sauces(b,k,a,i,c)
 parts=b.finish(.60 if k in s._GROUPS['botanical_b05_salads'] else .4)
 xyz=np.concatenate([v[:,:3] for (v,ix),co,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo)
 out=[]
 for (v,ix),co,m,r in parts:
  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),co,m,r))
 return out
