# Full comparison

[Index](README.md) · [Previous](part-023.md) · [Next](part-025.md)

```diff
+   t=j*math.tau/8;q=_Builder(a);q.ball((0,0,0),(10,.45,15),a);q.tube([(-6,.6,-11),(-1,.8,-3),(3,.6,7)],.5,i);place(b,q,(14*math.cos(t),-12+j*.12,11*math.sin(t)),(0,t,0))
+  for j in range(4):leaf(b,(0,-9,0),2,15,j*1.7,G)
+ elif k=='bulgogi':
+  # Actual open wire grill under folded slices, no opaque platform.
+  for j in range(9):b.tube([(-23+j*5,-16,-16),(-23+j*5,-16,16)],.4,c)
+  for j in range(3):b.tube([(-23,-16,-15+j*15),(23,-16,-15+j*15)],.4,c)
+  for j in range(11):
+   t=j*2.4;x=14*math.cos(t);z=10*math.sin(t);b.tube([(x-5,-12,z-5),(x,-7,z),(x+5,-11,z+7)],2.3,a)
+  for j in range(4):b.tube([(-17+j*10,-6,-12),(-11+j*10,-4,12)],.7,G)
+ elif k=='galbi':
+  b.box((0,-9,0),(38,9,29),a)
+  for x in (-13,0,13):b.tube([(x,-9,-19),(x,-9,19)],1.6,W)
+  for j in range(7):b.tube([(-19+j*6,-3,-14),(-9+j*5,-3,14)],.6,D);b.tube([(-19+j*6,-3,14),(-9+j*5,-3,-14)],.55,D)
+ elif k=='bossam':
+  leaf(b,(-5,-15,-12),18,42,.2,G)
+  for j in range(6):
+   x=-18+j*7;b.box((x,-7,3),(5,10,21),a);b.box((x,-2,3),(5,2,21),W);b.box((x,-6,3),(5,2,21),W)
+  b.tube([(-24,-8,-12),(-8,-2,-8),(4,-4,-12)],1.1,R)
+ elif k=='jokbal':
+  b.ball((-9,-4,-4),(14,11,19),a);b.ball((-7,-9,17),(10,6,9),a)
+  for j in range(4):
+   q=_Builder(a);q.ball((0,0,0),(9,2,12),a);q.ball((0,1,1),(6,.7,9),i);q.ball((0,2,1),(2,.5,5),W);place(b,q,(15+j*2,-12+j*2,-9+j*8),(0,j*.25,0))
+ elif k=='lechon':
+  b.ball((0,-3,0),(11,9,25),a);b.ball((0,-4,27),(7,6,8),a);b.ball((0,-3,34),(5,3,2),i)
+  for x in (-7,7):
+   for z in (-15,15):b.tube([(x,-5,z),(x*1.6,-11,z+5)],2.6,a)
+  for x in (-5,5):b.wedge([(x-3,23),(x+3,23),(x,31)],6,a,-1)
+  b.tube([(0,0,-23),(1,3,-29),(-2,4,-31),(0,4,-29)],.8,a)
+ elif k=='smoked_brisket':
+  b.box((-8,-6,-3),(29,19,31),a);b.box((-8,-3,13),(26,13,1),i);b.box((-8,4,13),(27,1.5,1),R)
+  for j in range(4):b.box((13+j*3,-11+j*.5,4),(2.2,14,27),i);b.box((13+j*3,-4+j*.5,4),(2.2,1,27),R)
+  texture(b,(-8,-6,-3),(15,10,16),D,70)
+ elif k=='kofta':
+  for j in range(3):
+   q=_Builder(a);q.box((0,0,0),(2,2,53),c);scored(q,(0,1,0),(5,4,17),a,i,5);place(b,q,((j-1)*16,-10,j%2*4),(0,(j-1)*.12,0))
+ elif k=='steak_frites':
+  scored(b,(-10,-9,0),(16,6,20),a,D,6)
+  for j in range(14):
+   q=_Builder(Y);q.box((0,0,0),(2.4,3,24),Y);place(b,q,(17+(j%4)*2,-12+j//4*2,(-1)**j*4),(0,(j-7)*.12,.03*j))
+ elif k=='pate_en_croute':
+  b.box((-7,-6,-3),(29,22,30),a);b.box((-7,-4,13),(23,17,1),i)
+  for j in range(12):b.box((-16+j%4*6,-9+j//4*5,14),(2,2,1),W)
+  b.box((18,-9,6),(9,17,24),a);b.box((18,-8,18),(6,12,1),i)
+  for j in range(3):b.profile([(0,0),(2,0),(2,3),(0,3)],(-15+j*9,6,-3),D)
+ elif k=='meat_terrine':
+  b.box((-8,-6,0),(25,22,29),i)
+  for j in range(22):b.box((-19+j%5*5,-13+j//5*4,15),(3,2,1),a if j%2 else W,angle=j*.3)
+  b.box((17,-10,5),(12,15,27),i);dice(b,(17,-1,5),12,a,4,10,(3,.8,3));b.box((-8,6,0),(25,1,29),c)
+ elif k=='khorkhog':
+  b.profile([(0,-23),(18,-23),(20,5),(17,8),(16,5),(16,-18),(0,-18)],color=c)
+  for j in range(10):b.ball((13*math.cos(j),3+j%2*4,12*math.sin(j)),(5,3,5),D if j%2 else a)
+  for j in range(3):b.ball((-12+j*12,8,0),(3,4,4),i)
+  b.ring((0,11,0),22,.8,c)
+ elif k=='pachamanca':
+  for j in range(12):b.ball((22*math.cos(j),-15,18*math.sin(j)),(5,3,5),D)
+  for j in range(4):leaf(b,(0,-14,0),10,31,j*math.tau/4,G)
+  for j in range(6):scored(b,(13*math.cos(j),-7,10*math.sin(j)),(7,4,6),a,i,3)
+  leaf(b,(-17,1,-15),13,35,-.5,c)
+ elif k=='bobotie':
+  b.box((-5,-10,0),(38,14,29),D);b.box((-5,-1,0),(38,3,29),a)
+  for j in range(3):leaf(b,(-14+j*10,2,0),2,10,.3,G)
+  b.box((20,-12,16),(11,13,17),D);b.box((20,-4,16),(11,2,17),a);dice(b,(-5,-3,0),30,i,16,12,(2,.7,2))
+ elif k=='moussaka':
+  for y,col,ht in [(-16,a,5),(-11,D,2),(-8,i,5),(-3,a,4),(2,W,7)]:b.box((0,y,0),(34,ht,25),col)
+  for j in range(4):b.tube([(-17,-10,-9+j*6),(17,-10,-9+j*6)],.8,c)
+  dice(b,(0,6,0),22,a,14,10,(1,.4,1))
+ elif k=='shepherds_pie':
+  b.box((-6,-12,-3),(35,12,28),a);dice(b,(-6,-4,-3),25,G,14,10,(2,1,2))
+  for j in range(10):b.tube([(-21+j*3.5,0,-17),(-19+j*3.5,2,0),(-21+j*3.5,0,11)],1.6,i)
+  b.box((20,-12,13),(12,11,17),a)
+  for j in range(4):b.tube([(15+j*3,-4,5),(16+j*3,-2,20)],1.4,i)
+ elif k=='pigs_in_blankets':
+  for j in range(6):
+   q=_Builder(a);q.ball((0,0,0),(4,3,10),a)
+   for yy,col in [(0,i),(.6,a)]:q.tube([(4.1*math.cos(v),3.1*math.sin(v),-8+16*n/79) for n,v in enumerate(np.linspace(0,math.tau*2.2,80))],.9,col)
+   place(b,q,(-15+j%3*15,-10+j//3*3,-9+j//3*18),(0,(j-2)*.08,0))
+ elif k=='kokorec':
+  b.tube([(-29,-4,0),(29,-4,0)],1.3,c)
+  for j in range(26):b.tube([(-22+j*1.7,-4+8*math.cos(t),8*math.sin(t)) for t in np.linspace(0,math.tau,60)],.8,a,True)
+  q=_Builder(i);disc(q,(0,0,0),9,i,2);spiral(q,(0,1.5,0),8,a,.8,3);place(b,q,(18,-12,15),(.3,0,0))
+ elif k=='liver_onions':
+  b.ball((-7,-10,-3),(18,4,14),a);b.ball((14,-11,9),(10,3,11),a)
+  for j in range(5):b.ring((-18+j*8,-3,(-1)**j*5),5+j%2,.7,i)
+ elif k=='sweetbreads':
+  for j in range(7):
+   t=j*2.4;b.ball((13*math.cos(t),-8+j%2*3,10*math.sin(t)),(6,4,7),a);texture(b,(13*math.cos(t),-8+j%2*3,10*math.sin(t)),(6,4,7),i,12)
+  for j in range(3):leaf(b,(-10+j*10,-1,0),2,10,j,G)
+ elif k=='beef_tongue':
+  b.ball((-7,-8,-4),(10,6,21),a);b.ball((-7,-10,17),(7,4,10),a);b.tube([(-7,-2,-20),(-7,-1,9),(-7,-5,23)],.5,i)
+  for j in range(5):b.ball((9+j*3,-12+j*.7,-5+j*5),(5,.8,12),i)
+def _poultry(b,k,a,i,c):
+ if k=='roast_chicken':
+  bird(b,(0,-6,0),a,i);b.tube([(-7,-4,21),(0,0,20),(7,-4,21)],.7,W)
+  for j in range(4):b.ball((16*math.cos(j),-14,17*math.sin(j)),(4,3,5),Y)
+ elif k=='peking_duck':
+  q=_Builder(a);q.ball((0,0,0),(10,8,20),a);q.tube([(0,0,18),(0,7,24),(0,19,25)],3,a);q.ball((0,21,25),(4,3,5),a);q.ball((0,20,31),(3,1,4),i)
+  for x in (-7,7):q.tube([(x,-2,-15),(x*1.4,-3,-25)],2,a)
+  place(b,q,(-8,2,0),(0,0,.5));b.tube([(-14,21,20),(-14,29,20),(-6,29,20)],.5,c)
+  for j in range(5):b.ball((17+j,-15,-5+j*6),(6,.6,8),i);b.ball((17+j,-14.2,-5+j*6),(5,.3,7),a)
+ elif k=='confit_duck':
+  scored(b,(-5,-8,0),(14,5,17),a,D,6);b.ball((9,-6,10),(7,4,9),a);b.tube([(12,-5,14),(21,0,24)],2.3,W);b.ball((22,1,25),(3,2,2),W)
+  for j in range(3):b.ball((-17+j*8,-13,-18),(4,3,5),Y)
+ elif k=='chicken_tandoori':
+  bird(b,(0,-9,0),a,i,1.1,True)
+  for j in range(13):b.ball((14*math.cos(j),-1,17*math.sin(j)),(2,.5,3),D)
+  for j in range(2):disc(b,((-1)**j*22,-8,-4),6,Y,2)
+ elif k=='fried_chicken':
+  for x,y,z,sc in [(-14,-9,-4,(9,6,14)),(10,-10,10,(11,5,11)),(9,-2,-13,(7,9,9))]:
+   b.ball((x,y,z),sc,a);texture(b,(x,y,z),sc,i,75)
+  b.tube([(-16,-8,6),(-22,-6,16)],1.8,W)
+ elif k=='chicken_lollipop':
+  for j in range(3):
+   x=(j-1)*17;b.tube([(x,-12,0),(x+2,14,3)],1.5,W);b.ball((x,-8,0),(7,7,8),a);texture(b,(x,-8,0),(7,7,8),i,35);b.ball((x+2,15,3),(2,2,2),W)
+ elif k=='beggars_chicken':
+  for j in range(5):
+   t=j*math.tau/5;b.wedge([(17*math.cos(t),17*math.sin(t)),(29*math.cos(t-.25),23*math.sin(t-.25)),(30*math.cos(t+.25),23*math.sin(t+.25))],3,a,-15)
+  for j in range(3):leaf(b,(0,-14,-5),14,39,j*2.1,G)
+  bird(b,(0,-7,0),i,W,.8)
+ elif k=='turducken':
+  cutroll(b,(-6,-3,-2),18,28,a,i)
+  q=_Builder(i);disc(q,(0,0,0),16,i,1)
+  for rr,col in [(12,c),(9,W),(6,a),(3,c)]:disc(q,(0,1+(16-rr)*.1,0),rr,col,.7)
+  place(b,q,(-6,-3,13),(math.pi/2,0,0));cutroll(b,(19,-12,13),14,5,a,c)
+ elif k=='yakitori':
+  for j in range(3):
+   q=_Builder(a);q.tube([(0,0,-26),(0,0,27)],.5,WOOD)
+   for n in range(6):q.box((0,0,-17+n*7),(6,5,5),a if n%2==0 else G,angle=n*.3)
+   place(b,q,((j-1)*15,-10,j%2*6),(0,(j-1)*.15,0))
+ elif k=='chicken_feet':
+  for j in range(3):
+   q=_Builder(a);q.tube([(0,0,-13),(0,2,0)],2.4,a)
+   for n in range(3):q.tube([(0,2,0),((n-1)*5,0,8),((n-1)*6,2,13)],1.25,a)
+   q.tube([(0,1,-1),(-5,-1,-5)],.9,a)
+   for n in range(3):q.tube([((n-1)*5-1,1,7),((n-1)*5,1.8,8),((n-1)*5+1,1,8)],.25,i)
+   place(b,q,((j-1)*17,-10,j%2*10),(0,(j-1)*.25,0))
+ elif k=='poularde_en_vessie':
+  # Open cutaway opaque wall lets the actual bird remain visible.
+  for j in range(11):
+   t=j*math.pi/10;b.tube([(23*math.cos(t),-15,16*math.sin(t)),(20*math.cos(t),9,15*math.sin(t)),(8*math.cos(t),24,5*math.sin(t))],1.6,a)
+  bird(b,(0,-7,0),i,W,.78);b.tube([(-8,24,0),(0,28,0),(8,24,0)],2,a);b.tube([(-10,25,0),(10,25,0)],.6,c)
+ elif k=='shakshuka':
+  y=bowl(b,C('644B55'),a,24,8,-15)
+  for j in range(3):eggs(b,(13*math.cos(j*2.1),y+1,11*math.sin(j*2.1)),1)
+  for j in range(12):b.box((18*math.cos(j),y+1,16*math.sin(j)),(3,2,4),G,angle=j)
+  b.tube([(22,-12,0),(32,-12,0),(34,-10,0)],1,C('644B55'))
+ elif k=='eggs_benedict':
+  for x,z in [(-13,-2),(13,5)]:
+   disc(b,(x,-14,z),10,a,5);disc(b,(x,-10,z),9,c,1);b.ball((x,-5,z),(8,4,8),W);b.ball((x,-1,z),(7,.6,7),i);b.tube([(x+5,-1,z),(x+8,-5,z+2),(x+9,-8,z+3)],1.2,i)
+ elif k=='scotch_egg':
+  b.ball((-12,-4,-3),(12,14,12),a);texture(b,(-12,-4,-3),(12,14,12),i,80)
+  q=_Builder(a);disc(q,(0,0,0),13,a,5);disc(q,(0,3,0),10,D,.7);disc(q,(0,3.8,0),7,W,.8);disc(q,(0,4.7,0),4,Y,.6);place(b,q,(14,-7,10),(.8,0,0))
+ elif k=='deviled_egg':
+  for j in range(4):
+   x=-20+j*13;z=(-1)**j*6;b.ball((x,-11,z),(6,2,9),W)
+   b.tube([(x+3*(1-t)*math.cos(t*math.pi*6),-8+5*t,z+4*(1-t)*math.sin(t*math.pi*6)) for t in np.linspace(0,1,65)],1.2,i)
+   b.ball((x,-2,z),(.7,.4,.7),R)
+ elif k=='tamagoyaki':
+  b.box((-8,-5,0),(25,16,28),a)
+  for j in range(5):b.tube([(-19,-10+j*3,15),(-14,-12+j*3,15),(3,-11+j*3,15),(5,-8+j*3,15)],.5,i)
+  for j in range(3):b.box((12+j*5,-10+j,6),(4,14,24),a);b.tube([(10+j*5,-5+j,18),(14+j*5,-5+j,18)],.4,i)
+ elif k=='chawanmushi':
+  y=bowl(b,c,a,15,27,-5);b.profile([(0,0),(15,0),(16,2),(12,4),(0,4)],(-16,16,-9),c);b.ball((-16,22,-9),(3,2,3),c)
+  b.ball((-4,y+1,0),(5,1,4),D);prawn(b,(5,y+2,2),R,.65);leaf(b,(-5,y+1,-6),2,8,.3,G)
+ elif k=='frittata':
+  from decade_botanical_b04_46 import _sector
+  _sector(b,23,9,.45,math.tau-.45,a)
+  for j in range(14):b.box((16*math.cos(j),10,15*math.sin(j)),(3,1.4,4),G if j%2 else R,angle=j)
+  q=_Builder(a);_sector(q,23,9,-.4,.4,a);place(b,q,(15,-7,16),(0,.25,0),.8)
+ elif k=='savory_souffle':
+  b.profile([(0,-20),(14,-20),(16,0),(0,0)],color=c)
+  for j in range(18):t=j*math.tau/18;b.tube([(13*math.cos(t),-19,13*math.sin(t)),(15*math.cos(t),-1,15*math.sin(t))],.5,W)
+  b.ball((0,1,0),(16,12,16),a)
+  for j in range(7):t=j*2.4;b.ball((10*math.cos(t),8,10*math.sin(t)),(5,5,5),i)
+  b.tube([(-12,7,0),(-4,11,3),(3,9,1),(11,8,5)],.65,D)
+ elif k=='huevos_rancheros':
+  disc(b,(0,-16,0),25,i,1.5);b.ball((0,-14,0),(21,.9,20),a);eggs(b,(-6,-12,0),1.6);beans(b,(15,-11,5),22,D,6,12,1.7);leaf(b,(-17,-11,-12),3,12,.2,G)
+ elif k=='cilbir':
+  # Broad uneven yogurt bed, no plate silhouette.
+  for j in range(6):b.ball((12*math.cos(j),-14,10*math.sin(j)),(11,1.5,11),W)
+  for x in (-10,10):b.ball((x,-10,0),(9,4,10),W);b.ball((x+2,-7,3),(3.5,.8,3.5),Y)
+  b.tube([(-20,-10,-7),(-5,-9,-5),(4,-11,9),(21,-10,13)],1.4,i)
+ elif k=='egg_foo_young':
+  for j in range(3):
+   x=(j-1)*15;z=j%2*10;b.ball((x,-12+j*2,z),(11,3.5,12),a);b.ball((x,-8+j*2,z),(8,.5,8),D)
+   for n in range(6):b.tube([(x-10+n*4,-9+j*2,z-12),(x-5+n*3,-6+j*2,z+12)],.4,W)
+ elif k=='egg_curry':
+  b.ball((0,-17,0),(24,1.6,21),a)
+  for j in range(4):eggs(b,(-16+j*10,-12,(-1)**j*7),1.2)
+  for j in range(6):leaf(b,(16*math.cos(j),-10,14*math.sin(j)),2,8,j,G)
+ elif k=='century_egg':
+  b.ball((-13,-7,-5),(9,12,9),a)
+  for j in range(3):
+   q=_Builder(a);q.wedge([(-6,-8),(6,-8),(0,11)],5,a);q.ball((0,5,1),(4,.5,5),C('79816A'));place(b,q,(8+j*8,-10,j*6),(0,.25*j,0))
+  for j in range(4):b.tube([(-20+j*3,-5,-7),(-17+j*3,2,-3)],.35,C('B9A66B'))
+ elif k=='salted_duck_egg':
+  for j in range(2):
+   x=(-1)**j*12;b.ball((x,-10,0),(11,4,13),W);b.ball((x,-5,0),(6,2.5,7),i)
+  q=_Builder(W);q.ball((0,0,0),(8,11,8),W);place(b,q,(0,3,-14),scale=.8)
+  grains(b,(1,-12,18),26,W,7,4)
+ elif k=='cloud_egg':
+  for j in range(14):
+   t=j*2.4;r=15*math.sqrt((j+.5)/14);b.ball((r*math.cos(t),-10+j%2*2,r*math.sin(t)),(6,4,6),W)
+  b.ball((0,-4,0),(7,3.6,7),i)
+ elif k=='egg_in_a_hole':
+  b.box((0,-13,0),(42,4,34),a)
+  # Rectangular frame made from four strips gives a real open hole, not a painted circle.
+  b.box((0,-10,-12),(37,1,7),W);b.box((0,-10,12),(37,1,7),W)
+  for x in (-15,15):b.box((x,-10,0),(7,1,17),W)
+  b.ball((0,-10,0),(12,.8,11),W);b.ball((1,-8,0),(5,2,5),Y);disc(b,(25,-13,14),8,a,3)
+ elif k=='egg_bhurji':
+  for j in range(38):
+   t=j*2.4;r=19*math.sqrt((j+.5)/38);b.ball((r*math.cos(t),-10+j%4,r*.7*math.sin(t)),(3.5,2,3),a)
+  dice(b,(0,-5,0),18,R,17,11,(2,1.5,2))
+  for j in range(6):b.ring((-14+j*6,-4,(-1)**j*7),1.4,.4,G)
+ elif k=='tortang_talong':
+  b.mesh([(-7,-12,-20),(6,-12,-20),(22,-11,5),(19,-11,19),(-18,-11,20),(-24,-11,4)],[0,1,2,0,2,3,0,3,4,0,4,5],a)
+  b.tube([(0,-10,-28),(0,-8,-18)],2,G)
+  for j in range(10):b.tube([(-3+j*.7,-10,-18),(-20+j*4,-8,13)],.6,c)
+  texture(b,(0,-12,2),(19,2,16),i,50)
+ elif k=='khai_yat_sai':
+  b.box((0,-11,0),(29,7,25),a)
+  for x,z in [(-14,0),(14,0),(0,-12),(0,12)]:b.wedge([(x-8,z-8),(x+8,z-8),(0,0)],3,i,-5)
+  dice(b,(0,-2,0),28,R,6,6,(2,1.6,2));beans(b,(0,-1,0),15,G,6,6,1)
+ elif k=='cha_trung_hap':
+  b.box((-6,-6,0),(32,20,27),i);b.box((-6,5,0),(32,2,27),a)
+  for j in range(14):b.tube([(-20+j%5*6,-12+j//5*5,14),(-17+j%5*6,-10+j//5*5,14)],.7,D)
+  b.box((20,-11,11),(10,14,24),i);b.box((20,-3,11),(10,2,24),a)
+ elif k=='jellied_egg':
+  # Cutaway aspic wall, front left open to make the egg and suspended herbs visible.
+  b.profile([(0,-18),(17,-18),(17,-16),(0,-16)],color=a)
+  for j in range(10):t=j*math.pi/9;b.tube([(16*math.cos(t),-16,16*math.sin(t)),(16*math.cos(t),12,16*math.sin(t))],1.1,a)
+  b.ball((0,-4,0),(9,12,9),W);disc(b,(0,8,0),15,a,1)
+  for j in range(5):leaf(b,(12*math.cos(j),-8,12*math.sin(j)),2,8,j,G)
+def _seafood(b,k,a,i,c):
+ if k=='fish_and_chips':
+  b.ball((-8,-8,0),(12,5,25),a);texture(b,(-8,-8,0),(12,5,25),i,90);b.ball((-5,-5,17),(7,2,9),W)
+  for j in range(12):
+   q=_Builder(Y);q.box((0,0,0),(3,3,22),Y);place(b,q,(15+j%3*4,-13+j//3*2,-5+j%2*8),(0,.15*(j-5),0))
+ elif k=='fish_en_papillote':
+  # Open crumpled baking paper is part of this cooking method.
+  b.mesh([(-24,-15,-19),(24,-15,-19),(24,-15,19),(-24,-15,19),(-31,-1,0),(31,-1,0)],[0,1,2,0,2,3,0,3,4,1,5,2],a)
+  b.ball((0,-11,0),(10,3,20),C('D78C7B'))
+  for j in range(4):disc(b,(-4+j*3,-6,-10+j*7),5,Y,1);leaf(b,(5,-5,-10+j*6),1.6,9,.3,G)
+  for x in (-30,30):b.tube([(x-2,-2,-4),(x+2,3,1),(x-1,0,5)],1,W)
+ elif k=='stuffed_squid':
+  b.ball((-8,-6,-5),(9,5,21),a);b.wedge([(-17,-18),(1,-18),(-8,-29)],1.5,a,-8)
+  for j in range(5):b.tube([(-8,-6,15),(-17+j*4,-8,24),(-19+j*5,-6,30)],.8,a)
+  for j in range(3):
+   q=_Builder(a);disc(q,(0,0,0),8,a,3);disc(q,(0,2,0),6.4,i,1);grains(q,(0,2.8,0),14,W,5,5);place(b,q,(13+j*5,-11,1+j*8),(.2,0,0))
+ elif k=='calamari':
+  for j in range(9):
+   q=_Builder(a);q.ring((0,0,0),5+j%3,1.8,a);texture(q,(0,0,0),(6,1.5,6),i,20);place(b,q,(16*math.cos(j*2.4),-12+j%3*3,12*math.sin(j*2.4)),(.3*(j%3),.2*j,.1*j))
+ elif k=='lobster_thermidor':
+  for x in (-10,10):
+   shell(b,(x,-10,0),a,i,1.5,.05);b.ball((x,-7,0),(6,.6,15),Y)
+   for j in range(7):b.tube([(x-5,-5,-12+j*4),(x+5,-5,-11+j*4)],.4,WOOD)
+   for j in range(4):b.box((x,-9,-18-j*2),(12-j*2,2,2),a)
+  b.ball((-20,-12,20),(5,2,8),a);b.ball((20,-12,20),(5,2,8),a)
+ elif k=='oysters_rockefeller':
+  for j in range(3):
+   x=(j-1)*19;z=j%2*9;shell(b,(x,-13,z),a,W,1,.2);b.ball((x,-10,z),(6,1.8,9),c);grains(b,(x,-7,z),20,i,5,7)
+ elif k=='escargot':
+  for j in range(3):
+   q=_Builder(a);q.ball((0,0,0),(8,7,9),a)
+   for rr in (2.5,4.5,6.5):q.ring((0,0,7),rr,.8,i,axis='z')
+   q.ball((0,-3,8),(4,2,3),G);place(b,q,((j-1)*18,-8,(-1)**j*7),(0,j*.4,0))
+ elif k=='fish_pie':
+  b.box((-5,-12,0),(38,12,28),i);dice(b,(-5,-4,0),28,W,16,11,(3,2,5));beans(b,(-5,-2,0),18,G,16,11,1)
+  for j in range(9):b.tube([(-21+j*4,1,-14),(-19+j*4,3,0),(-21+j*4,1,14)],1.4,a)
+  b.box((21,-12,14),(11,10,15),i);dice(b,(21,-5,14),8,W,4,5,(2,1,3))
+ elif k=='brandade':
+  q=_Builder(c);q.box((0,0,0),(20,1.5,24),c);q.tube([(0,0,-11),(0,0,-32)],1.6,WOOD);q.ball((0,4,1),(10,4,12),W)
+  for j in range(16):q.tube([(-8+j,7,-6),(-6+j,8,8)],.45,i)
+  place(b,q,(0,6,0),(.6,0,.15));b.ball((-12,-14,13),(15,2.5,10),W)
+ elif k=='gravlax':
+  b.wedge([(-23,-16),(15,-12),(23,14),(-17,17)],8,a,-14)
+  for j in range(10):b.tube([(-19+j*4,-4,-13),(-12+j*3,-4,15)],.55,W)
+  for j in range(5):b.ball((-16+j*8,-4,-15),(2,.5,2),G)
+  for j in range(4):b.ball((10+j*5,-14,13+j*3),(9,.5,12),a)
+ elif k=='rollmops':
+  for j in range(3):
+   x=(j-1)*17;cutroll(b,(x,-10,0),7,18,a,W)
+   q=_Builder(W);spiral(q,(0,1,0),6,a,.5,2);q.ball((0,2,0),(2,.4,3),G);place(b,q,(x,-10,10),(math.pi/2,0,0));b.tube([(x,-17,0),(x,6,0)],.4,WOOD)
+ elif k=='kippers':
+  fish(b,(-7,-10,0),a,i,1.1,True)
+  for j in range(3):b.ball((17+j*3,-13,-5+j*6),(4,.8,14),i)
+ elif k=='bottarga':
+  for x in (-7,7):b.ball((x,-6,-3),(7,3.5,24),a);b.tube([(x-1,-2,-21),(x,-1,10)],.35,i)
+  for j in range(5):disc(b,(18+j*.8,-13+j*.8,-6+j*6),6,i,.7)
+ elif k=='kamaboko':
+  # Semicircular arch: physical cross-section rather than a tinted rectangular cake.
+  q=_Builder(a);pts=[(-12,-16),(12,-16)]+[(12*math.cos(t),-16+12*math.sin(t)) for t in np.linspace(0,math.pi,25)]
+  verts=[(x,y,z) for z in (-16,16) for x,y in pts];n=len(pts);ix=[]
+  for j in range(1,n-1):ix += [0,j,j+1,n,n+j+1,n+j]
+  for j in range(n):t=(j+1)%n;ix += [j,t,n+j,t,n+t,n+j]
+  q.mesh(verts,ix,a);place(b,q,(-6,0,0));b.box((-6,-17,0),(29,2,35),WOOD)
+  for j in range(3):b.ball((15+j*3,-12,7+j*6),(5,1,10),W)
+ elif k=='gefilte_fish':
+  for j in range(3):
+   x=(j-1)*17;b.ball((x,-9,(-1)**j*5),(8,5,12),a);texture(b,(x,-9,(-1)**j*5),(8,5,12),W,28);disc(b,(x,-3,(-1)**j*5),4,Y,1)
+ elif k=='fish_amok':
+  b.box((0,-12,0),(29,5,27),G)
+  for x in (-15,15):b.box((x,-5,0),(1,17,29),G)
+  for z in (-14,14):b.box((0,-5,z),(29,17,1),G)
+  b.ball((0,-4,0),(14,3,13),a);b.tube([(-10,1,-2),(0,1,3),(10,1,-1)],.8,W);leaf(b,(0,1,-6),2,10,.5,G)
+ elif k=='otak_otak':
+  for j in range(2):
+   x=(-1)**j*12;b.box((x,-14,0),(17,1,43),G);b.box((x,-12,0),(12,3,32),a)
+   for n in range(6):b.tube([(x-6,-10,-13+n*5),(x+6,-10,-12+n*5)],.55,D)
+   leaf(b,(x,-10,-20),8,29,.35 if j else -.5,c)
+ elif k=='pulpo_gallega':
+  for j in range(8):
+   t=j*2.4;x=18*math.cos(t);z=12*math.sin(t);disc(b,(x,-13+j%2*3,z),6,a,3);disc(b,(x,-10+j%2*3,z),4,W,.5)
+   for n in range(4):b.ball((x+4*math.cos(n*1.6),-9+j%2*3,z+4*math.sin(n*1.6)),(.9,.5,.9),i)
+  grains(b,(0,-6,0),30,R,19,12)
+ elif k=='bacalhau_bras':
+  for j in range(60):
+   t=j*2.4;r=19*math.sqrt((j+.5)/60);b.tube([(r*math.cos(t),-11+j%4,r*.7*math.sin(t)),(r*math.cos(t)+7,-8+j%4,r*.7*math.sin(t)+5)],.65,Y if j%3 else W)
+  for j in range(7):b.ball((15*math.cos(j),-4,10*math.sin(j)),(2,1.3,2),D)
+ elif k=='sashimi':
+  for j in range(7):
+   q=_Builder(a);q.box((0,0,0),(10,4,20),a if j<4 else W)
+   for n in range(4):q.tube([(-5+n*3,2.2,-9),(-2+n*2,2.2,9)],.4,i)
+   place(b,q,(-20+j*6,-13+j*1.5,0),(0,-.1*j,0))
+  for j in range(16):b.tube([(-22+j,-15,-12),(-17+j,-10,-20)],.3,W)
+ elif k=='tempura':
+  for j in range(3):
+   q=_Builder(a);q.tube([(0,0,-17),(3,2,-3),(1,0,13)],3,a);q.wedge([(-3,14),(3,14),(0,21)],1,R);texture(q,(1,1,0),(3,2,14),W,40);place(b,q,((j-1)*13,-10,j%2*6),(0,(j-1)*.3,0))
+  for j in range(2):b.tube([(-21+j*39,-13,-15),(-14+j*29,-7,13)],2.2,G)
+ elif k=='takoyaki':
+  for j in range(6):
+   x=-14+j%3*14;z=-8+j//3*16;b.ball((x,-10,z),(6,6,6),a);b.ball((x,-5,z),(5,.6,5),D)
+   b.tube([(x-4,-4,z-3),(x+4,-4,z-1),(x-3,-4,z+2),(x+4,-4,z+3)],.4,W)
+   b.box((x,-3,z),(1,.3,5),i,angle=j*.6)
+ elif k=='ankimo':
+  cutroll(b,(-10,-6,-2),11,27,a,i)
+  for j in range(4):
+   q=_Builder(a);disc(q,(0,0,0),10,a,3);disc(q,(0,2,0),8,i,.5);place(b,q,(10+j*4,-12,2+j*6),(.2+j*.1,0,0))
+  b.ball((18,-7,17),(2,1,2),R)
+ elif k=='shirako':
+  for j in range(8):
+   x=(j%4-1.5)*10;z=(j//4-.5)*17;b.tube([(x-4,-13,z-5),(x-1,-6,z-7),(x+4,-9,z),(x+1,-3,z+6),(x-4,-7,z+8)],2.5,W)
+  for j in range(6):b.tube([(-17+j*7,-12,-10),(-12+j*5,-5,8)],.35,i)
+ elif k=='crab_cake':
+  for x,z in [(-11,-2),(13,9)]:
+   b.ball((x,-11,z),(12,4,13),a);texture(b,(x,-11,z),(12,4,13),i,65)
+  for j in range(12):b.tube([(8+j*.6,-6,15),(11+j*.5,-8,22)],.7,W)
+ elif k=='lowcountry_boil':
+  # Ingredients themselves, no unrelated decorative platform.
+  for j in range(3):prawn(b,(-19+j*17,-9,-4+j%2*15),a,1.1)
+  for x,z in [(-12,-14),(16,12)]:
+   b.profile([(0,-8),(5,-8),(5,8),(0,8)],(x,-3,z),Y)
+   for n in range(6):t=n*math.tau/6;b.tube([(x+5*math.cos(t),-10,z+5*math.sin(t)),(x+5*math.cos(t),5,z+5*math.sin(t))],.6,i)
+  for j in range(4):b.ball((-22+j*14,-12,(-1)**j*13),(4,3,5),WOOD)
+ elif k=='clambake':
+  for j in range(10):b.ball((22*math.cos(j),-15,17*math.sin(j)),(5,3,5),D)
+  for j in range(5):leaf(b,(0,-13,0),3,28,j*1.4,G)
+  for j in range(4):
+   x=-19+j*13;z=j%2*10;shell(b,(x,-7,z),a,W,.8,.1);shell(b,(x,-5,z-7),a,W,.8,1.1)
+  b.box((0,-14,-19),(42,1,9),W)
+ elif k=='fish_escabeche':
+  scored(b,(0,-10,0),(12,3,23),a,D,5)
+  for j in range(5):b.ring((-11+j*6,-5,(-1)**j*7),5,.7,i)
+  for j in range(5):b.tube([(-16+j*7,-4,-13),(-12+j*7,-2,13)],1.1,Y)
+ elif k=='chikuwa':
+  for j in range(3):
+   q=_Builder(a);q.profile([(3,-23),(5,-23),(5,23),(3,23),(3,-23)],color=i)
+   for yy in (-12,-5,2,9):q.profile([(4.8,yy),(5.2,yy),(5.2,yy+2),(4.8,yy+2)],color=a)
+   place(b,q,((j-1)*15,-10,j%2*6),(math.pi/2,0,(j-1)*.1))
+ elif k=='hanpen':
+  b.box((-8,-7,-2),(31,12,29),W);b.box((15,-11,12),(12,8,17),W,angle=.3)
+  for j in range(30):
+   x=-22+j%7*4;y=-11+j//7*2.3;b.ball((x,y,13),(.6,.5,.3),i)
+  for j in range(8):b.ball((5+j*.6,-2,10+math.sin(j)*3),(2,1,2),W)
+ elif k=='fish_coulibiac':
+  cutroll(b,(-5,-3,0),17,31,a,i);q=_Builder(i);disc(q,(0,0,0),15,i,1);q.box((0,1,0),(23,1,8),a);q.box((0,2,0),(20,1,5),c)
+  for xx in (-7,7):q.ball((xx,2,5),(4,.5,4),W);q.ball((xx,2.6,5),(2,.4,2),Y)
+  place(b,q,(-5,-3,16),(math.pi/2,0,0));b.tube([(-18,7,-12),(0,13,0),(8,8,12)],.8,W)
+ elif k=='braised_sea_cucumber':
+  for j in range(2):
+   x=(-1)**j*12;b.ball((x,-9,0),(7,4,24),a)
+   for n in range(20):t=n*2.4;b.profile([(0,0),(1.4,0),(0,4)],(x+5*math.cos(t),-6,-19+n*2),a)
+  for x in (-23,0,23):b.tube([(x,-14,-20),(x+3,-7,18)],1.7,G)
+def _preserved(b,k,a,i,c):
+ if k=='kimchi':
+  b.profile([(0,-25),(14,-25),(20,-16),(19,0),(15,7),(14,7),(17,-15),(12,-21),(0,-21)],color=C('71503D'))
+  for j in range(7):
+   q=_Builder(a);leaf(q,(0,0,0),6,32,j*.12,a);q.tube([(0,1,1),(0,3,27)],.7,i);place(b,q,(-9+j*3,1,-2),(0,0,(j-3)*.11))
+  for j in range(4):leaf(b,(16,-7,8),5,24,.4+j*.15,a)
+ elif k=='sauerkraut':
+  b.profile([(0,-23),(19,-23),(19,4),(17,4),(17,-19),(0,-19)],color=WOOD)
+  for j in range(12):t=j*math.tau/12;b.tube([(19*math.cos(t),-21,19*math.sin(t)),(19*math.cos(t),3,19*math.sin(t))],.4,D)
+  for yy in (-17,-1):b.ring((0,yy,0),19.5,.7,c)
+  for j in range(65):t=j*2.4;r=16*math.sqrt((j+.5)/65);b.tube([(r*math.cos(t),1,r*math.sin(t)),(r*math.cos(t)+4,4,r*math.sin(t)+7)],.5,i)
+  b.ball((0,7,0),(8,3,8),C('8D9693'))
+ elif k=='umeboshi':
+  # A real open bamboo drying sieve, not a filled colored platform.
+  for j in range(11):b.tube([(-25+j*5,-17,-19),(-25+j*5,-17,19)],.35,WOOD)
+  for j in range(9):b.tube([(-25,-17,-20+j*5),(25,-17,-20+j*5)],.35,WOOD)
+  for j in range(9):
+   x=-17+j%3*17;z=-11+j//3*11;b.ball((x,-12,z),(4.5,4,5),a)
+   for n in range(4):t=n*1.6;b.tube([(x+3*math.cos(t),-10,z+3*math.sin(t)),(x+2*math.cos(t),-8,z+2*math.sin(t))],.25,D)
+ elif k=='takuan':
+  b.ball((-6,-8,-2),(7,5,26),a)
+  for j in range(5):b.tube([(-11,-6,-20+j*9),(-1,-6,-19+j*9)],.3,i)
+  for j in range(5):disc(b,(13+j*2,-13+j,1+j*5),6,a,1.3)
+  grains(b,(-12,-13,-17),90,WOOD,11,7)
+ elif k=='torshi':
+  # Cutaway jar rails reveal ingredients rather than opaque colored glass.
+  b.profile([(0,-22),(15,-22),(16,-19),(15,-18),(0,-18)],color=c)
+  for j in range(7):t=j*math.pi/6;b.tube([(15*math.cos(t),-20,15*math.sin(t)),(16*math.cos(t),13,16*math.sin(t))],.6,c)
+  b.ring((0,14,0),16,1,c)
+  for j in range(8):
+   x=10*math.cos(j);z=10*math.sin(j);b.ball((x,-12+j*3,z),(4,3,4),W if j%3==0 else Y if j%3==1 else G)
+  b.box((20,-15,15),(8,2,13),a)
+ elif k=='preserved_lemon':
+  b.profile([(0,-24),(14,-24),(18,-13),(17,2),(13,7),(11,7),(14,-14),(11,-20),(0,-20)],color=c)
+  for x,z,y in [(-7,0,3),(7,3,5),(0,-5,14)]:
+   b.ball((x,y,z),(7,8,7),a);b.tube([(x-5,y+5,z),(x,y+1,z),(x+5,y+5,z)],.8,W);b.tube([(x,y+5,z-5),(x,y+1,z),(x,y+5,z+5)],.8,W)
+  grains(b,(0,18,-5),35,W,5,4)
+ elif k=='pickled_walnut':
+  b.profile([(0,-22),(10,-22),(10,17),(8,19),(7,17),(8,-19),(0,-19)],(-8,0,0),c)
+  for j in range(4):b.ball((-8,-14+j*8,0),(7,5,7),a)
+  for j in range(3):
+   q=_Builder(a);disc(q,(0,0,0),7,a,2);spiral(q,(0,1.5,0),5,i,.5,1.5);place(b,q,(15,-12+j*3,j*7),(.2,0,0))
+ elif k=='natto':
+  # Straw packet is specific packaging, open and trailing behind the sticky beans.
+  for j in range(15):b.tube([(-20+j*2.8,-18,-28),(-22+j*3,-14,14),(-15+j*2,-9,22)],.45,WOOD)
+  beans(b,(0,-10,0),65,a,17,11,1.8)
+  for j in range(10):b.tube([(-5+j,-7,0),(-1+j,15,-2)],.18,W)
+  b.tube([(-4,17,-7),(20,28,-15)],.5,WOOD);b.tube([(-3,18,-3),(21,29,-11)],.5,WOOD);beans(b,(4,17,-3),8,a,4,3,1.5)
+ elif k=='tempeh':
+  b.box((-6,-6,-2),(34,19,27),W)
+  for j in range(42):b.ball((-21+j%7*5,-13+j//7*3,12),(1.8,1.1,.6),i)
+  for j in range(3):b.box((15+j*4,-11+j,5),(3,13,24),W);beans(b,(15+j*4,-3+j,5),12,i,1,10,1.1)
+ elif k=='fermented_tofu':
+  y=bowl(b,c,a,17,20,-14)
+  for j in range(4):
+   x=-8+j%2*15;z=-7+j//2*14;b.box((x,y+2,z),(10,8,10),a);b.box((x,y+6.2,z),(8,1,8),i)
+  q=_Builder(a);q.box((0,0,0),(10,9,10),a);q.box((0,0,5),(7,6,1),i);place(b,q,(20,10,0),(0,0,.2))
+ elif k=='tapai':
+  leaf(b,(0,-17,-18),20,43,.1,G)
+  for j in range(4):
+   x=-18+j*12;b.ball((x,-9,0),(5,3,18),W);b.tube([(x,-5,-15),(x+1,-3,1),(x,-5,15)],.6,i)
+  b.ball((16,-6,18),(6,3,8),W)
+ elif k=='kenkey':
+  b.profile([(0,-18),(15,-18),(17,-12),(12,9),(0,22)],color=i)
+  for j in range(6):leaf(b,(0,-17,-1),8,42,j*math.tau/6,a)
+  # Exposed dough face stands proud of the parted corn husk.
+  b.wedge([(-7,8),(7,8),(0,-8)],4,i,-5)
+ elif k=='gari':
+  for j in range(9):b.tube([(-24+j*6,-17,-18),(-24+j*6,-17,18)],.4,WOOD)
+  for j in range(7):b.tube([(-24,-17,-18+j*6),(24,-17,-18+j*6)],.4,WOOD)
+  grains(b,(0,-14,0),220,i,21,16);b.box((22,-10,4),(4,8,15),c)
+ elif k=='chikwangue':
+  b.profile([(0,-26),(8,-26),(9,25),(0,25)],color=a)
+  for yy in (-18,-5,8,20):b.ring((0,yy,0),9,.6,WOOD)
+  leaf(b,(-7,9,-1),9,35,-1.1,G);b.profile([(0,24),(7,24),(7,27),(0,27)],color=i);b.tube([(0,28,0),(0,33,0)],.5,WOOD)
+ elif k=='poi':
+  y=bowl(b,c,a,22,12,-16);b.ball((0,y+2,0),(19,2,18),a)
+  for j in range(4):b.tube([(-15+j*8,y+3,-12),(-10+j*6,y+4,0),(-15+j*8,y+3,12)],.9,i)
+  q=_Builder(WOOD);q.box((0,0,0),(11,1,19),WOOD);q.tube([(0,0,-8),(0,0,-27)],1,WOOD);q.ball((0,2,0),(5,2,8),a);place(b,q,(19,6,-2),(.8,0,.4))
+ elif k=='surstromming':
+  b.profile([(0,-19),(24,-19),(24,-9),(22,-9),(22,-16),(0,-16)],color=c)
+  for j in range(4):fish(b,(-16+j*10,-13,0),a,i,.55)
+  q=_Builder(c);disc(q,(0,0,0),23,c,1);q.ring((0,1,0),21,.5,W);place(b,q,(0,8,-22),(.95,0,0))
+ elif k=='hakarl':
+  b.box((-12,-7,-4),(17,18,29),i);b.box((-12,3,-4),(17,2,29),a)
+  for j in range(9):b.box((4+j%3*9,-13+j//3*4,4+j//3*8),(6,5,7),i,angle=j*.2)
+  for j in range(4):b.tube([(-19+j*4,4,-15),(-18+j*4,4,10)],.4,D)
+ elif k=='shiokara':
+  y=bowl(b,c,a,12,18,-15)
+  for j in range(12):b.tube([(-7+j*1.3,y,-6),(-4+j,y+3,2),(-7+j*1.2,y,8)],.8,i)
+  for j in range(4):b.tube([(-2+j,y,0),(4+j,14,1),(9+j,20,2)],.75,a)
+  b.tube([(2,20,-2),(24,29,-5)],.4,WOOD);b.tube([(3,21,4),(25,30,1)],.4,WOOD)
+ elif k=='pemmican':
+  b.box((-7,-6,0),(31,17,28),a)
+  for j in range(30):b.box((-21+j%6*5,-12+j//6*3,14),(2,1.5,1),R if j%3==0 else i,angle=j*.2)
+  for j in range(5):b.wedge([(10+j*3,4),(15+j*3,9),(13+j*3,18)],4,a,-13+j)
+ elif k=='meat_jerky':
+  for x in (-25,25):b.tube([(x,-21,-3),(x,23,-3)],1,WOOD)
+  b.tube([(-25,22,-3),(25,22,-3)],1,WOOD)
+  for j in range(5):
+   x=-20+j*10;pts=[]
+   for n in range(10):pts.extend([(x-3,19-n*4,-3+math.sin(n)*2),(x+3,19-n*4,-3+math.sin(n)*2)])
+   ix=[]
+   for n in range(9):q=n*2;ix += [q,q+1,q+2,q+1,q+3,q+2]
+   b.mesh(pts,ix,a)
+   for off in (-1,1):b.tube([(x+off,18,-2),(x+off,-15,-1)],.2,i)
+ elif k=='salami':
+  cutroll(b,(-8,-4,0),11,37,W,a)
+  for j in range(22):b.box((-16+j%5*4,-11+j//5*3,19),(1.6,1.2,1),i,angle=j*.4)
+  for j in range(4):disc(b,(12+j*4,-14+j*.5,5+j*4),9,a,1);beans(b,(12+j*4,-13+j*.5,5+j*4),10,W,6,6,.7)
+ elif k=='prosciutto':
+  b.ball((-5,1,-3),(15,18,19),a);b.tube([(-5,7,-17),(-5,20,-26)],3.5,i);b.ball((-5,23,-27),(4,4,5),D)
+  b.ball((-5,0,15),(12,13,3),i)
+  for j in range(4):b.tube([(-18+j*9,-15,12),(-11+j*8,-10,18),(-15+j*9,-14,25)],2.5,a)
+ elif k=='bacon':
+  for j in range(4):
+   x=(j-1.5)*13;verts=[]
+   for n,z in enumerate(np.linspace(-24,24,40)):
+    y=-10+3*math.sin(z*.23+j);verts.extend([(x-5,y,z),(x-1,y,z),(x+2,y,z),(x+5,y,z)])
+   for strip in range(3):
+    ix=[]
+    for n in range(39):q=n*4+strip;ix += [q,q+1,q+4,q+1,q+5,q+4]
+    b.mesh(verts,ix,a if strip%2==0 else i)
+ elif k=='canned_meat':
+  b.box((-10,-10,-4),(25,18,28),c);b.box((-10,0,-4),(21,1,24),D);b.box((10,-4,10),(26,21,25),a)
+  texture(b,(10,-4,10),(13,10,12),i,70);b.box((-13,-10,17),(21,1,24),c,angle=.2)
+ elif k=='corned_beef':
+  b.box((-7,-5,-3),(29,20,30),a)
+  for j in range(8):b.tube([(-19+j*3,-13,13),(-16+j*3,4,13)],.4,i)
+  for j in range(4):b.box((13+j*4,-12+j*.5,6),(3,14,26),a);b.tube([(12+j*4,-4+j*.5,-6),(13+j*4,-4+j*.5,18)],.4,i)
+ elif k=='blood_sausage':
+  pts=[(19*math.cos(t),-9,14*math.sin(t)) for t in np.linspace(.1,math.pi*1.75,70)];b.tube(pts,4,a)
+  for j in range(3):disc(b,(-12+j*10,-13,18),5,a,3);grains(b,(-12+j*10,-11,18),12,i,3,3)
+ elif k=='mortadella':
+  cutroll(b,(-8,-2,-4),17,30,a,a)
+  for j in range(17):
+   t=j*2.4;r=14*math.sqrt((j+.5)/17);b.ball((-8+r*math.cos(t),-2+r*math.sin(t),12),(2,2,.6),W if j%3 else G)
+  for j in range(3):disc(b,(16+j*4,-13+j*.7,12+j*3),12,a,1)
+ elif k=='rillettes':
+  y=bowl(b,c,a,18,15,-15)
+  for j in range(37):
+   t=j*2.4;r=15*math.sqrt((j+.5)/37);b.tube([(r*math.cos(t),y+1,r*.8*math.sin(t)),(r*math.cos(t)+3,y+3,r*.8*math.sin(t)+6)],.7,i)
+  q=_Builder(W);q.wedge([(-16,-12),(15,-12),(10,12),(-16,8)],1,W);place(b,q,(0,y+5,-6),(.35,0,0));b.box((22,y+10,3),(2,15,7),c)
+ elif k=='potted_shrimps':
+  b.profile([(0,-21),(15,-21),(15,-17),(13,-17),(0,-17)],color=c)
+  for j in range(7):t=j*math.pi/6;b.tube([(15*math.cos(t),-19,15*math.sin(t)),(15*math.cos(t),8,15*math.sin(t))],.6,c)
+  for j in range(7):prawn(b,(8*math.cos(j),-13+j*2,8*math.sin(j)),a,.55)
+  disc(b,(0,5,0),14,i,2);b.wedge([(-3,-3),(12,-3),(10,9)],3,i,8)
+ elif k=='katsuobushi':
+  b.wedge([(-20,-21),(-8,-25),(5,18),(-11,23)],6,a,-12)
+  b.box((12,-8,0),(15,7,31),WOOD);b.box((12,-3,0),(12,1,3),c)
+  for j in range(25):
+   x=-5+j%7*4;z=6+j//7*4;b.tube([(x,-14,z),(x+2,-10,z+3),(x+5,-13,z+5)],.3,i)
+ elif k=='stockfish':
+  for x in (-25,25):b.tube([(x,-24,0),(x,24,0)],1,WOOD)
+  b.tube([(-25,22,0),(25,22,0)],1,WOOD)
+  for j in range(3):
+   q=_Builder(a);fish(q,(0,0,0),a,i,.65,True);place(b,q,((j-1)*16,0,0),(math.pi/2,0,0));b.tube([((j-1)*16,17,0),((j-1)*16,22,0)],.4,W)
+ elif k=='fruit_leather':
+  # Flexible continuous dried puree sheet, lifted from a real drying screen.
+  for j in range(8):b.tube([(-24+j*7,-18,-19),(-24+j*7,-18,19)],.35,c)
+  for j in range(7):b.tube([(-24,-18,-18+j*6),(24,-18,-18+j*6)],.35,c)
+  b.box((-8,-16,0),(30,.8,32),a)
+  b.tube([(10+5*math.cos(t),-10+5*math.sin(t),z) for z in (-15,-5,5,15) for t in np.linspace(0,math.tau,70)],.7,a)
+  q=_Builder(a);q.mesh([(6,-14,-16),(6,-14,16),(18,12,-16),(18,12,16),(24,16,-16),(24,16,16)],[0,1,2,1,3,2,2,3,4,3,5,4],a);place(b,q)
+
+def geometry(spec,color,base_parts=None):
+ k=spec.key
+ if k not in DATA:return base_parts
+ b=_Builder(color);n,aa,ii,cc,note=DATA[k];a,i,c=C(aa),C(ii),C(cc)
+ if k in GROUPS['botanical_b06_meat']:_meat(b,k,a,i,c)
+ elif k in GROUPS['botanical_b06_poultry_eggs']:_poultry(b,k,a,i,c)
+ elif k in GROUPS['botanical_b06_seafood']:_seafood(b,k,a,i,c)
+ else:_preserved(b,k,a,i,c)
+ if not b.parts:raise ValueError('Missing authored geometry: '+k)
+ parts=b.finish(.53);xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
+ for (v,ix),c,m,r in parts:
+  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
+ return out
--- before/src/decade_botanical_b07_46.py
+++ after/src/decade_botanical_b07_46.py
@@ -0,0 +1,922 @@
+"""b07 ecology plants: whole organisms, distinct taxa, no cultivar/color variants.
+Work candidate only. Actual capture and visual approval are not CPU completion.
+"""
+import math
+from types import MappingProxyType
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+_AQUATIC='''
+riccia_fluitans|리치아 플루이탄스|72A98C|C8D1A3|9A806A|뿌리 없이 두 갈래씩 갈라지는 납작한 리본 몸체가 수면에 뜬 간이끼
+pistia_stratiotes|물상추|79AF6B|B5D293|8D7763|두꺼운 주름진 부채 잎의 떠 있는 로제트와 긴 깃털 뿌리
+pontederia_crassipes|부레옥잠|4B9B7A|A67DB2|B9976C|부푼 공기주머니 잎자루와 둥근 잎 및 늘어진 검은 뿌리
+pontederia_cordata|폰테데리아 코르다타|547F86|B47FB8|C2AA73|크게 솟은 심장형 잎과 곧은 보라 꽃이삭을 단 한 포기
+hydrocharis_dubia|자라풀|6C9D60|E2DDB6|9C7A62|물 위에 낮게 뜬 둥근 하트 잎과 잎 아랫면의 두꺼운 통기조직
+limnobium_laevigatum|아마존 프로그비트|4D9D8E|C4D787|AE8C69|부드러운 타원 부엽과 두툼한 흰 아랫면 및 매우 긴 단일 뿌리 다발
+stratiotes_aloides|물알로에|729C81|D0DDB1|A47F67|날카로운 톱니를 가진 긴 칼잎이 별처럼 퍼진 수중 로제트
+lemna_minor|좀개구리밥|A6BE51|DADE90|9B896B|작은 타원 잎마다 한 가닥 뿌리가 매달린 세대 연결 군집
+spirodela_polyrhiza|개구리밥|70965F|A55C7D|D3BC87|납작한 넓은 원반의 붉은 아랫면과 한 잎에서 나오는 여러 뿌리
+wolffia_arrhiza|분개구리밥|B4BC43|E6D77C|789C8C|뿌리 없이 떠 있는 작은 볼록한 낱알 몸체가 느슨하게 모인 군락
+azolla_filiculoides|붉은물개구리밥|AA5266|72985C|D2B48C|작은 겹비늘 잎이 양쪽으로 나뉜 붉은 삼각 고사리 군락
+salvinia_natans|생이가래|8CAD57|D0D98E|A77C63|두 장씩 짝지은 털 난 타원 잎과 아래로 갈라진 뿌리 모양의 잠긴 잎
+marsilea_quadrifolia|네가래|4D9C82|A8C87B|B28D71|가는 긴 잎자루 끝 네 장의 부채 잎과 옆으로 뻗는 포복줄기
+nymphaea_alba|흰수련|548A79|F0DEBF|B57888|깊은 갈라짐이 있는 넓은 부엽과 물 위의 흰 꽃 및 굵은 근경
+victoria_amazonica|아마존빅토리아수련|6A9C5E|B35469|DBC597|높은 테두리가 선 거대한 둥근 잎과 붉은 아랫면 격자 맥
+nuphar_lutea|노랑개연|568F6A|E4BF44|A98B64|큰 타원 부엽 사이 둥근 잔 모양 노란 꽃과 굵은 가지근경
+nymphoides_peltata|노랑어리연꽃|779F55|E6C84C|B59670|작고 갈라진 부엽을 잇는 가는 포복줄기와 가장자리가 술진 노란 별꽃
+aponogeton_madagascariensis|마다가스카르 레이스플랜트|5D9B8D|B8C7A1|9D7569|잎몸 대신 촘촘한 사각 맥 격자로 이루어진 길고 넓은 레이스 잎
+vallisneria_spiralis|나사말|519471|ABC47A|C49C7C|뿌리에서 길게 뻗은 물결 리본 잎과 나선형 꽃자루
+elodea_canadensis|엘로데아 카나덴시스|5D9C65|B9D590|C3A58B|가는 줄기의 각 마디에 세 장씩 붙는 작은 잎과 꺾인 수중 가지
+ceratophyllum_demersum|붕어마름|50877D|99B892|BC9C74|뿌리 없이 떠 있고 마디마다 두 번 갈라진 바늘 잎이 빽빽한 줄기
+myriophyllum_spicatum|이삭물수세미|7B8F58|B7677F|CFB68C|길고 가는 줄기의 네 방향에 정교한 깃털 잎이 돌아나는 형태
+cabomba_caroliniana|카봄바|64987B|B0C891|B58273|가느다란 줄기 양쪽에 대칭으로 펼쳐진 반원 부채 맥 잎
+ludwigia_sedoides|모자이크플랜트|8E9E4A|C56360|DEC792|길쭉한 줄기 끝 마름모 잎들이 방사형 모자이크를 이루는 부엽
+ludwigia_repens|루드위지아 레펜스|A35E72|CF9D88|779B82|붉은 수중 줄기와 마디마다 마주난 타원 잎 및 짧은 뿌리
+rotala_rotundifolia|로탈라 로툰디폴리아|BD7E84|D8B295|689D8B|긴 분홍 줄기에 작은 가는 잎들이 여러 층으로 촘촘히 붙는 군락
+hygrophila_difformis|워터위스테리아|5C9D77|BDD39B|9E836D|큰 잎의 양쪽 가장자리가 깊게 깃털처럼 갈라진 수중 포기
+ottelia_alismoides|물질경이|7A9E61|E4DAB6|B59A70|넓게 주름진 타원 잎과 뿌리에서 홀로 솟은 세 장 흰 꽃
+sagittaria_sagittifolia|벗풀|548B80|E7D9B5|C79C76|끝과 양쪽 밑부분이 날카로운 화살촉 잎 및 층층이 달린 작은 꽃
+alisma_plantago_aquatica|큰택사|709262|D5B6D0|BEA07C|뿌리 로제트의 긴 타원 잎 위 매우 성긴 세 갈래 꽃차례
+hydrocleys_nymphoides|워터포피|5E9B85|E8C75C|C5A081|긴 잎자루와 두꺼운 둥근 잎 및 세 장의 큰 노란 꽃잎
+'''
+_EPIPHYTES='''
+asplenium_nidus|새둥지고사리|3E9875|ABC582|977861|긴 통잎이 중앙 깔때기를 둘러선 큰 둥지와 갈색 중앙 뿌리
+davallia_fejeensis|토끼발고사리|9AAB52|C6D2A0|AE8C70|털로 덮인 굵은 기는 근경 위 잘게 갈라진 삼각 잎
+phlebodium_aureum|블루스타고사리|538BAF|B5CEC0|B89066|푸른빛 납작한 손가락 갈래 잎과 황금빛 비늘 근경
+microsorum_diversifolium|캥거루고사리|7D9A61|BDCB89|A47967|가는 근경에서 솟은 비대칭 세 갈래부터 다섯 갈래의 잎
+lecanopteris_carnosa|개미고사리|8F8C9B|C3C89D|9C8269|개미가 사는 부푼 속 빈 근경과 구멍 및 긴 갈래 잎
+aglaomorpha_coronans|아글라오모르파 코로난스|438F90|C6CF92|9E715C|높게 선 긴 깃꼴 포자엽과 밑부분을 감싼 갈색 받침잎
+drynaria_quercifolia|참나무잎고사리|B37D4D|64976F|D2C092|참나무 모양 갈색 둥지잎과 길게 뻗는 녹색 갈래잎의 대비
+pyrrosia_lingua|석위|8CA889|D1B783|A47663|가는 기는 근경 위 두꺼운 타원 잎과 갈색 포자낭이 깔린 뒷면
+vittaria_lineata|슈스트링고사리|3A7D8B|B3C6A0|A48B72|가늘고 긴 녹색 끈 잎들이 나무껍질에서 폭포처럼 늘어짐
+pleopeltis_polypodioides|부활고사리|A09A50|C2BA89|8E6C5C|짧은 둥근 잎조각이 붙은 마른 말림 잎과 펼친 잎의 한 포기
+elaphoglossum_crinitum|털혀고사리|B49C64|D3CBA1|A77E68|긴 단순한 타원 잎의 가장자리와 잎자루를 덮는 긴 갈색 털
+ophioderma_pendulum|리본고사리|78A99C|BBD095|B18D70|크게 늘어진 굵은 리본 잎이 끝에서 둘로 갈라지는 착생 포기
+psilotum_nudum|솔잎란|A7B653|D8B75B|A78266|잎 없이 두 갈래로 거듭 갈라진 녹색 가지와 작은 노란 세 갈래 포자낭
+phlegmariurus_phlegmaria|플레그마리우루스 플레그마리아|609380|C9C894|B18C73|매달린 긴 줄기에 작은 좁은 잎들이 촘촘히 돌려붙는 가지
+myrmecodia_tuberosa|미르메코디아 투베로사|AD7862|698E79|C7B18A|가시와 입구 구멍이 있는 큰 부푼 개미집 줄기 및 짧은 잎 가지
+hydnophytum_formicarum|히드노피툼 포르미카룸|C19A70|5F9C7B|DAC39B|매끈한 둥근 개미집 줄기의 열린 내부 방과 여러 굵은 가지
+dischidia_major|디스키디아 마요르|B0B95E|D7C894|709C8C|작은 잎이 달린 덩굴과 부푼 주머니잎 안쪽으로 뻗는 뿌리
+marcgravia_umbellata|마르크그라비아 움벨라타|36856F|B56973|C7A67D|나무를 타고 붙는 둥근 어린 잎과 방사형으로 달린 주머니 모양 꿀샘
+rhaphidophora_cryptantha|라피도포라 크립탄타|388D87|BCC9A0|A48267|목질 지지면에 바짝 겹쳐 붙는 타원 잎 두 줄과 흰 잎맥
+scindapsus_pictus|스킨답서스 픽투스|8BACB4|CCD4BD|9E806A|굽은 덩굴의 두꺼운 은빛 심장 잎과 짧은 기근 마디
+aechmea_fasciata|에크메아 파시아타|A1A5BB|C986A4|B4A66D|회청색 띠무늬 넓은 잎이 만든 물저장 탱크와 분홍 가시 포엽
+neoregelia_ampullacea|네오레겔리아 암풀라케아|A78C56|BC5269|DAC991|작은 병 모양 탱크들이 짧은 기는 줄기로 연결된 군락
+billbergia_nutans|빌베르기아 누탄스|438C91|D16F91|DBBF6D|매우 가는 길쭉한 잎통과 옆으로 늘어진 분홍 포엽 꽃대
+ catopsis_berteroniana|카톱시스 베르테로니아나|CBD198|E9D9AD|799D8F|왁스 가루가 덮인 창백한 잎과 넓고 얕은 물저장 깔때기
+ brocchinia_reducta|브로키니아 레둑타|A8B66A|DCD5A1|8C9B7D|거의 평행하게 선 세 장의 긴 잎이 만든 높은 관 모양 탱크
+ hymenophyllum_tunbrigense|필미고사리|5C968B|BDD0BB|9D7A68|매우 얇고 반투명한 작은 갈래 잎들이 모인 이끼 같은 착생 군락
+ lepismium_cruciforme|레피스미움 크루키포르메|A66C85|6C9F83|C8A47A|모서리가 굵고 삼각 단면인 긴 분절 줄기가 십자 모양으로 뻗음
+ hatiora_salicornioides|하티오라 살리코르니오이데스|7DA05A|CFBC77|9E7C65|작은 병 모양 마디들이 가지 끝마다 연속으로 갈라진 선인장
+ schlumbergera_truncata|게발선인장|589880|C5678D|D6BA8C|납작하고 끝이 톱니진 마디들이 연속으로 이어진 늘어진 줄기
+ peperomia_prostrata|페페로미아 프로스트라타|7DA57D|C9CE96|A08069|아주 가는 포복줄기의 둥근 작은 잎과 거북등처럼 갈라진 맥
+ clusia_rosea|클루시아 로세아|598E6B|D7BB94|AB8070|굵은 가죽질 잎과 나무를 감싸며 아래로 내리는 굵은 기근
+'''
+_PARASITES='''
+hydnora_africana|히드노라 아프리카나|A65B51|D7A982|8D7760|땅속 혹진 줄기와 세 갈래 두꺼운 턱 및 입 안쪽의 강한 털
+prosopanche_americana|프로소판케 아메리카나|BC9A73|E2D0A1|8D725F|땅속 갈라진 줄기 위 세 장의 긴 살색 꽃덮이와 깊은 꽃통
+cynomorium_coccineum|시노모리움 코키네움|9D3D59|C98B82|8F785D|뿌리에서 솟은 짙은 적갈색 곤봉과 조밀한 미세 꽃 표면
+balanophora_fungosa|발라노포라 풍고사|B7854D|DDC48C|A35D70|혹진 덩이 위 여러 가는 줄기 끝 둥근 황갈색 꽃머리
+thonningia_sanguinea|토닝기아 상귀네아|B73F59|E28A87|8F725D|나무뿌리의 덩이에서 밀려 나온 진홍색 비늘 포엽 머리 군집
+lophophytum_mirabile|로포피툼 미라빌레|9D704A|C6A16B|8B6574|큰 혹진 지하 덩이 위 파인애플처럼 조밀한 길쭉한 꽃이삭
+helosis_cayennensis|헬로시스 카예넨시스|B5A078|E1D4B2|92745C|가는 무엽 줄기 끝 타원 머리와 촘촘한 연한 꽃 실
+scybalium_fungiforme|스키발리움 풍기포르메|AD5E76|DAADB4|8C735F|낮게 퍼진 기생 덩이 위 넓고 납작한 버섯 모양 꽃머리
+langsdorffia_hypogaea|랑스도르피아 히포가이아|BD4C51|DEAA60|92765E|지하 갈래 줄기에서 솟은 붉은 비늘 줄기와 노란 꽃 표면
+ dactylanthus_taylorii|닥틸란투스 타일로리|9E8063|D0B792|8B6C58|나무장미처럼 방사상 골이 생긴 숙주뿌리 위 낮은 둥근 꽃머리
+ mitrastemon_yamamotoi|미트라스테몬 야마모토이|B4A45E|E6D293|8A735A|나무뿌리에서 바로 솟은 짧은 잔 모양 몸체와 중앙 기둥
+ pilostyles_thurberi|필로스틸레스 투르베리|B3516C|E1B6BB|93745B|목질 숙주 줄기 껍질에 직접 점점이 붙은 작은 붉은 별꽃
+ apodanthes_caseariae|아포단테스 카세아리아이|D9C79F|EFE2BF|886D5D|숙주 가지 껍질의 틈을 뚫고 나온 작은 창백한 통꽃
+ sapria_himalayana|사프리아 히말라야나|BB4258|E4B65B|8B705B|숙주덩굴 뿌리 위 열 장의 두꺼운 붉은 꽃덮이와 노란 점
+ rhizanthes_lowii|리잔테스 로위이|D3B99F|9B5F57|88725F|중앙 꽃통에서 매우 길고 가는 열여섯 갈래 꽃덮이가 퍼지는 형태
+ cytinus_hypocistis|시티누스 히포키스티스|C76A4A|E7CC62|8D765E|숙주뿌리 위 붉은 포엽 안에 모인 낮고 살진 노란 꽃
+ bdallophytum_americanum|브달로피툼 아메리카눔|C38A9E|E6C2C8|8D755E|잎 없이 선 긴 창백한 꽃대에 붙은 작은 분홍 꽃 다발
+ lennoa_madreporoides|렌노아 마드레포로이데스|A77A9E|D3ADC8|937660|짧게 갈라진 살진 줄기와 빽빽한 보라색 작은 관꽃 머리
+ pholisma_sonorae|폴리스마 소노라이|B69B73|B59ABB|92765F|모래 속 큰 지하 덩이와 납작한 우산 모양의 작은 연보라 꽃머리
+ orobanche_rapum_genistae|오로반케 라품 게니스테|A27961|D8BD9A|947C6A|갈색 무엽 줄기의 비늘과 한쪽으로 굽은 여러 통꽃
+ cistanche_tubulosa|시스탄케 투불로사|C5A35B|A2749A|92765B|두꺼운 노란 비늘 줄기 위 빽빽한 연보라 관꽃 기둥
+ boschniakia_rossica|곱새더부살이|9B605C|CB9E8D|8E765F|짧고 굵은 적갈색 이삭과 겹치는 넓은 비늘 및 작은 꽃입
+ conopholis_americana|코노폴리스 아메리카나|AE8752|DBBC8A|89745F|여러 곧은 황갈색 솔방울형 무엽 이삭과 촘촘한 삼각 비늘
+ epifagus_virginiana|에피파구스 비르기니아나|9D7B67|D0AE9B|86705C|가늘고 거듭 갈라진 갈색 가지의 마디마다 작은 잔과 통꽃
+ lathraea_squamaria|라트라이아 스콰마리아|C78EAB|E8C9D6|957861|땅속 흰 비늘덩이에서 나와 한쪽으로 휘어 늘어진 분홍 관꽃
+ striga_hermonthica|스트리가 헤르몬티카|6E9675|BD7FA6|B19571|가는 녹색 줄기와 좁은 마주난 잎 및 큰 분홍 다섯 갈래 꽃
+ cuscuta_campestris|미국실새삼|D4A14D|E7C88E|6E9777|숙주 줄기를 빽빽하게 감아 오르는 노란 실 같은 무엽 덩굴
+ viscum_album|겨우살이|759A63|E7DFC1|A18467|두 갈래씩 갈라지는 초록 가지의 두꺼운 마주난 잎과 흰 열매
+ nuytsia_floribunda|누이치아 플로리분다|71955E|E09735|A58163|굵게 갈라진 작은 나무의 긴 잎과 끝마다 핀 주황 꽃 다발 및 흡기뿌리
+ arceuthobium_pusillum|아르케우토비움 푸실룸|B89B60|D5BD88|6D917C|숙주 가지 한쪽에서 무더기로 돋은 매우 짧은 마디형 무엽 가지
+ santalum_album|백단향나무|5D946F|D3C18E|A48365|마주난 둥근 잎의 작은 나무와 다른 뿌리에 접속한 지하 흡기
+'''
+_HALOPHYTES='''
+salicornia_europaea|퉁퉁마디|B35F72|CEAA88|7D9C82|잎 없이 통통한 마디가 Y자로 갈라진 붉은 줄기와 얕은 뿌리
+suaeda_maritima|갯나문재|73956D|C69D84|A58269|살진 좁은 잎들이 번갈아 달린 퍼지는 염생 관목
+soda_inermis|아그레티|7C9C58|C7C57D|9E7E65|밑동에서 다발로 뻗는 살진 가는 바늘 잎과 굵은 붉은 기부
+batis_maritima|바티스 마리티마|75A382|C8D69A|A58268|마주난 짧고 굵은 원통 잎들이 교차하는 낮은 가지
+sesuvium_portulacastrum|해안쇠비름|84A668|D27E96|B59975|붉은 포복줄기의 마디마다 붙은 두꺼운 주걱 잎과 작은 분홍 꽃
+halimione_portulacoides|할리미오네 포르툴라코이데스|B2BDB0|DDD8B4|9C7D66|은빛 비늘을 덮은 작은 타원 잎과 낮게 뻗는 목질 가지
+atriplex_halimus|아트리플렉스 할리무스|92ADB7|D0D3B9|9C7D66|넓은 은회색 마름모 잎과 위쪽으로 갈라지는 큰 관목
+limonium_vulgare|리모니움 불가레|6C9278|B888B2|AF8C6D|바닥의 가죽질 로제트 위 성긴 보라 꽃구름 가지
+armeria_maritima|아르메리아 마리티마|709C7D|CA8DAA|B09376|작은 바늘 잎 쿠션에서 가는 꽃대 끝 둥근 분홍 머리가 솟음
+plantago_maritima|갯질경이|7A9A6B|D0B57C|A38469|뿌리의 가는 살진 잎 다발과 길고 조밀한 원통 꽃이삭
+triglochin_maritima|갯지채|68998A|B9BF75|B09673|좁은 칼잎 사이 긴 꽃대에 여섯 갈래 열매가 성기게 붙음
+sporobolus_alterniflorus|갯줄풀|93A76E|D4BB8A|A88268|긴 포복뿌리와 굵은 곧은 줄기 옆으로 붙은 한쪽 방향 꽃이삭
+ distichlis_spicata|디스티클리스 스피카타|879F65|C9BE8D|A78068|길게 가는 땅속줄기와 두 줄로 촘촘히 교대한 뻣뻣한 잎
+juncus_gerardii|염습지골풀|718F9B|AA7E69|B49C77|가늘고 둥근 줄기가 모인 포기와 끝에서 갈라진 작은 갈색 꽃차례
+ bolboschoenus_maritimus|매자기|7E9E72|B38B61|C2A27E|땅속 덩이줄기와 세모진 줄기 끝 큰 갈색 이삭 뭉치
+schoenoplectus_americanus|스코이노플렉투스 아메리카누스|3F8C85|C1B087|A17F65|굵고 삼각형인 긴 무엽 줄기 한쪽에서 붙는 작은 이삭 다발
+phragmites_australis|갈대|C5A65E|C9A78C|A48165|마디가 있는 긴 줄기와 넓게 펼친 잎 및 큰 깃털 이삭
+ tamarix_gallica|타마릭스 갈리카|7A9B86|C88EAA|A17E68|미세한 비늘 잎을 가진 성긴 목질 가지 끝의 분홍 꽃 꼬리
+ nitraria_retusa|니트라리아 레투사|7E9B7D|D5BC8E|A58265|가시 달린 가지에 모인 작은 살진 주걱 잎과 얕게 퍼진 뿌리
+ frankenia_laevis|프랑케니아 라이비스|729A80|D19AAA|AE9272|바닥을 기는 작은 가지 위 뒤로 말린 잎과 작은 분홍 별꽃
+ crithmum_maritimum|록샘파이어|93AA6A|D8CE92|A38469|굵고 살진 갈래 잎과 낮고 넓은 연두색 겹산형 꽃차례
+ cakile_maritima|갯무아재비|759C7D|D1A5BD|B59876|두껍게 갈라진 잎과 두 부분으로 부푼 긴 뿔 모양 열매
+ crambe_maritima|씨케일|7D9E9C|D9D8BD|A4886F|두껍고 청회색인 큰 물결 잎과 땅속 굵은 뿌리
+ euphorbia_paralias|해안대극|8BA65E|CFD187|AC8269|곧은 줄기를 촘촘히 감싼 잎과 꼭대기의 노란 잔 모양 가지
+ spergularia_marina|갯개미자리|92A475|D4A0B3|B79976|낮게 퍼진 가는 마디줄기와 바늘 잎 및 작은 다섯 갈래 꽃
+ lepidium_latifolium|큰다닥냉이|809E74|D6DCC2|AF9071|넓은 밑잎과 높이 갈라지는 잔가지 끝 흰 꽃 무리
+ cochlearia_danica|코클레아리아 다니카|679C83|E4DCC6|B28F72|두꺼운 하트 잎의 낮은 로제트와 짧은 흰 꽃대
+ lysimachia_maritima|갯봄맞이|779C76|D1A6B6|B39472|작은 줄기에 마주난 살진 잎과 잎겨드랑이에 직접 붙은 분홍 꽃
+ honckenya_peploides|갯별꽃|8EAA6A|E1D7B7|AC8B6E|모래 위를 기는 굵은 줄기의 네 방향 살진 잎과 끝의 흰 꽃
+ rhizophora_mangle|붉은맹그로브|588E74|C9A173|A17961|몸통을 받치는 여러 큰 지주뿌리와 긴 매달린 태생 종자
+ avicennia_marina|회색맹그로브|82A59D|D0CBB2|9A7B67|은회색 작은 나무 주위로 수많은 짧은 호흡뿌리가 솟은 구조
+'''
+TABLES=[('botanical_b07_freshwater','담수 수생식물의 생활형',_AQUATIC),('botanical_b07_epiphytes','나무 위 착생식물',_EPIPHYTES),('botanical_b07_parasites','숙주와 이어진 기생식물',_PARASITES),('botanical_b07_halophytes','해안의 염생 관속식물',_HALOPHYTES)]
+DATA={};GROUPS={};THEMES={}
+for gid,title,table in TABLES:
+ rows=[r.strip().split('|') for r in table.strip().splitlines()];GROUPS[gid]=[r[0] for r in rows]
+ for k,n,a,i,c,note in rows:DATA[k]=(n,a,i,c,note);THEMES[k]=title
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_b07_'+k,'#'+a,1,1,30,30,note) for k,(n,a,i,c,note) in DATA.items()})
+COLORS=MappingProxyType({k:'#'+v[1] for k,v in DATA.items()});SUBJECT_THEMES=MappingProxyType(THEMES);EVENT_KINDS=MappingProxyType({})
+def C(h):return tuple((int(h[j:j+2],16)/255)**2.2 for j in (0,2,4))
+W=C('E4D3AC');D=C('594B45');G=C('658E74')
+def place(b,q,pos=(0,0,0),rot=(0,0,0),sc=1):b.parts+=_copy_pose(q.finish(),rot,(sc,sc,sc),pos)
+def blade(b,p,end,w,c,vein=None,lobes=0,curl=2):
+ p=np.array(p,float);v=np.array(end,float)-p;side=np.cross(v,(0,1,0))
+ if np.linalg.norm(side)<.001:side=np.array((1.,0,0))
+ side/=np.linalg.norm(side);vs=[];cent=[]
+ for j,t in enumerate(np.linspace(0,1,35)):
+  mid=p+v*t+np.array((0,curl*math.sin(t*math.pi),0));ww=w*math.sin(math.pi*t)**.65*(1 if not lobes else .45+.55*(.5+.5*math.cos(t*math.tau*lobes)))
+  vs.extend([tuple(mid-side*ww),tuple(mid+np.array((0,.4,0))),tuple(mid+side*ww)]);cent.append(tuple(mid+np.array((0,.5,0))))
+ ix=[]
+ for j in range(34):q=j*3;ix += [q,q+1,q+3,q+1,q+4,q+3,q+1,q+2,q+4,q+2,q+5,q+4]
+ b.mesh(vs,ix,c)
+ if vein is not None:b.tube(cent,.16,vein)
+def roots(b,p,c,n=8,length=17,spread=8):
+ for j in range(n):
+  t=j*2.4;r=spread*(.4+.6*(j+.5)/n);b.tube([p,(p[0]+r*.3*math.cos(t),p[1]-length*.4,p[2]+r*.3*math.sin(t)),(p[0]+r*math.cos(t),p[1]-length,p[2]+r*math.sin(t))],.2,c)
+def pad(b,p,r,c,notch=.22,thick=.3):
+ pts=[p]+[(p[0]+r*math.cos(t),p[1]+thick*math.sin(t*2),p[2]+r*.85*math.sin(t)) for t in np.linspace(notch,math.tau-notch,60)]
+ b.mesh(pts,[v for j in range(1,60) for v in (0,j,j+1)],c)
+def bloom(b,p,n,r,c,center=W):
+ for j in range(n):
+  t=j*math.tau/n;blade(b,p,(p[0]+r*math.cos(t),p[1]+r*.15,p[2]+r*math.sin(t)),r*.33,c,curl=r*.1)
+ b.ball((p[0],p[1]+.4,p[2]),(r*.18,.5,r*.18),center)
+def stalk(b,p,end,c,r=.5):b.tube([p,((p[0]+end[0])*.5,(p[1]+end[1])*.5+1,(p[2]+end[2])*.5),end],r,c)
+def hostroot(b,c,p=(-23,-18,-5),end=(23,-15,5),n=4):
+ b.tube([p,(-10,-18,-1),(5,-16,3),end],2.1,c)
+ for j in range(n):b.tube([(-16+j*10,-17,j-2),(-14+j*9,-20,8),(-19+j*10,-22,16)],.6,c)
+def branch(b,c,pos=(0,0,0),angle=0,scale=1):
+ q=_Builder(c);q.tube([(-21,-17,0),(-7,-4,0),(11,10,0),(23,19,0)],2.3,c);q.tube([(-6,-3,0),(-7,8,1),(-14,17,1)],1,c);place(b,q,pos,(0,0,angle),scale)
+def leaves_on_stem(b,p,end,n,c,stem,leaflen=10,width=3,opposite=True):
+ stalk(b,p,end,stem,.5)
+ for j in range(n):
+  t=(j+1)/(n+1);q=np.array(p)*(1-t)+np.array(end)*t
+  for side in (-1,1) if opposite else [(-1)**j]:blade(b,q,(q[0]+side*leaflen,q[1]+leaflen*.35,q[2]+(-1)**j*3),width,c,stem,curl=2)
+def frond(b,p,end,n,c,vein,width=6):
+ stalk(b,p,end,vein,.35)
+ p=np.array(p,float);v=np.array(end)-p
+ for j in range(n):
+  t=(j+1)/(n+1);q=p+v*t;rr=width*math.sin(t*math.pi)**.6
+  for side in (-1,1):blade(b,q,(q[0]+side*rr,q[1]+2,q[2]+4),rr*.32,c,vein,curl=1)
+def root_crown(b,c,n=8):roots(b,(0,-9,0),c,n,15,11)
+def hair(b,p,sc,c,n=40):
+ for j in range(n):
+  t=j*2.4;u=(j+.5)/n;v=1-2*u;r=math.sqrt(1-v*v);x=p[0]+sc[0]*r*math.cos(t);y=p[1]+sc[1]*v;z=p[2]+sc[2]*r*math.sin(t);b.tube([(x,y,z),(x+1.3*r*math.cos(t),y+1.5*v,z+1.3*r*math.sin(t))],.12,c)
+def _aquatic(b,k,a,i,c):
+ if k=='riccia_fluitans':
+  def fork(p,t,length,depth):
+   end=(p[0]+length*math.cos(t),p[1]+.5,p[2]+length*math.sin(t));blade(b,p,end,1.1,a,i,curl=.3)
+   if depth:
+    for off in (-.5,.5):fork(end,t+off,length*.72,depth-1)
+  for j in range(5):fork((-10+j*5,-2,(-1)**j*8),j*1.3,9,3)
+ elif k=='pistia_stratiotes':
+  for j in range(11):
+   t=j*2.4;r=15+j%3*3;end=(r*math.cos(t),6+j%3*2,r*math.sin(t));blade(b,(0,0,0),end,6,a,i,curl=7)
+   for off in (-2,2):b.tube([(off*.3,1,0),(end[0]*.6+off,8,end[2]*.6),(end[0],end[1],end[2])],.18,i)
+  roots(b,(0,-1,0),c,18,26,10)
+ elif k=='pontederia_crassipes':
+  for j in range(6):
+   t=j*math.tau/6;x=12*math.cos(t);z=12*math.sin(t);b.ball((x*.6,1,z*.6),(3.5,6,3.5),a);stalk(b,(x*.6,5,z*.6),(x,12,z),i,.5);blade(b,(x,10,z),(x*1.5,14,z*1.5),6,a,i,curl=3)
+  stalk(b,(0,0,0),(0,28,-3),a,.5)
+  for j in range(8):bloom(b,(3*math.cos(j),15+j*1.5,-3+3*math.sin(j)),6,3.6,i,YELLOW)
+  roots(b,(0,-4,0),c,15,24,10)
+ elif k=='pontederia_cordata':
+  root_crown(b,c,9)
+  for j,(x,z,y) in enumerate([(-19,0,8),(16,7,13),(-6,-12,20)]):
+   stalk(b,(0,-8,0),(x,y,z),a,.6);blade(b,(x*.65,y-4,z*.65),(x*1.25,y+9,z*1.25),8,a,i,curl=4)
+  stalk(b,(0,-8,0),(4,29,-3),a,.7)
+  for j in range(24):t=j*2.4;b.ball((4+2*math.cos(t),13+j*.65,-3+2*math.sin(t)),(1.3,.8,1.5),i)
+ elif k=='hydrocharis_dubia':
+  for j in range(5):
+   x=16*math.cos(j*2.4);z=12*math.sin(j*2.4);stalk(b,(0,-3,0),(x,1,z),c,.3);b.ball((x,-.5,z),(7,1.5,6),i);pad(b,(x,1,z),8,a,.35)
+  roots(b,(0,-3,0),c,9,18,8);bloom(b,(4,4,6),3,5,W,YELLOW)
+ elif k=='limnobium_laevigatum':
+  for j in range(4):
+   x=(-1)**j*(7+j*2);z=-10+j*7;b.ball((x,0,z),(8,2,7),i);pad(b,(x,2,z),8,a,.05)
+   b.tube([(x,-1,z),(x-2,-15,z+2),(x+2,-32,z+4)],.3,c)
+   for n in range(4):b.tube([(x,-9-n*4,z+2),(x+(-1)**n*5,-12-n*4,z+4)],.12,c)
+  b.tube([(-12,0,-9),(10,0,11)],.4,c)
+ elif k=='stratiotes_aloides':
+  for j in range(15):
+   t=j*2.4;end=(22*math.cos(t),3+j%4*5,22*math.sin(t));blade(b,(0,-4,0),end,2,a,i,curl=4)
+   for n in range(1,7):
+    u=n/8;x=end[0]*u;y=-4*(1-u)+end[1]*u+4*math.sin(math.pi*u);z=end[2]*u;b.tube([(x,y,z),(x+(-1)**n*1.2,y+1,z)],.12,W)
+  roots(b,(0,-5,0),c,9,19,9)
+ elif k=='lemna_minor':
+  for j in range(9):
+   x=-16+j%3*15;z=-12+j//3*12;b.ball((x,0,z),(4,.7,5),a);b.ball((x+4,.4,z+3),(2.6,.5,3),i);b.tube([(x,-1,z),(x+1,-14-j%3*2,z+2)],.16,c)
+ elif k=='spirodela_polyrhiza':
+  for j in range(5):
+   t=j*2.4;x=15*math.cos(t);z=10*math.sin(t);b.ball((x,-.8,z),(7,.7,6),i);pad(b,(x,.2,z),7,a,.04);roots(b,(x,-1,z),c,7,13+j%2*5,4)
+ elif k=='wolffia_arrhiza':
+  for j in range(45):
+   t=j*2.4;r=22*math.sqrt((j+.5)/45);b.ball((r*math.cos(t),j%3*.2,r*.7*math.sin(t)),(1.7,1.2,2.3),a if j%4 else i)
+ elif k=='azolla_filiculoides':
+  for j in range(7):
+   x=-18+j*6;stalk(b,(x,0,-16),(x,0,17-abs(j-3)*4),c,.25)
+   for n in range(8-abs(j-3)):
+    for side in (-1,1):b.ball((x+side*2,1,-12+n*4),(2,1,3),a if n%3 else i)
+   roots(b,(x,-1,-5),c,2,8,2)
+ elif k=='salvinia_natans':
+  for j in range(6):
+   z=-20+j*8;stalk(b,(0,0,z),(0,0,z+8),c,.25)
+   for side in (-1,1):b.ball((side*5,.2,z),(4,1,5),a);hair(b,(side*5,.2,z),(4,1,5),i,17)
+   for n in range(5):b.tube([(0,-1,z),((-2+n),-8,z+3),((-4+n*2),-15,z+4)],.15,c)
+ elif k=='marsilea_quadrifolia':
+  b.tube([(-21,-14,0),(22,-14,0)],.6,c)
+  for j in range(4):
+   x=-18+j*12;stalk(b,(x,-14,0),(x,7+j%2*6,0),a,.3);roots(b,(x,-14,0),c,3,8,4)
+   for n in range(4):t=n*math.pi/2+math.pi/4;blade(b,(x,7+j%2*6,0),(x+8*math.cos(t),8+j%2*6,8*math.sin(t)),3.5,a,i,curl=.3)
+ elif k=='nymphaea_alba':
+  b.tube([(-17,-19,0),(15,-18,0)],2.5,c);roots(b,(0,-19,0),c,6,7,10)
+  for x,z in [(-17,-4),(14,-8),(6,13)]:stalk(b,(0,-18,0),(x,2,z),c,.35);pad(b,(x,2,z),11,a,.35)
+  stalk(b,(0,-18,0),(0,7,0),a,.45)
+  for r,n in [(10,10),(7,8),(4.5,6)]:
+   for j in range(n):t=j*math.tau/n;blade(b,(0,7,0),(r*math.cos(t),9+(10-r)*.4,r*math.sin(t)),r*.24,i,curl=3)
+  b.ball((0,11,0),(2,1.5,2),YELLOW)
+ elif k=='victoria_amazonica':
+  pad(b,(0,2,0),25,a,.025)
+  b.tube([(25*math.cos(t),5,21.25*math.sin(t)) for t in np.linspace(0,math.tau,100)],.8,i,True)
+  for j in range(16):
+   t=j*math.tau/16;b.tube([(0,1,0),(24*math.cos(t),1,20*math.sin(t))],.3,i)
+  for rr in (9,16,22):b.tube([(rr*math.cos(t),1,rr*.85*math.sin(t)) for t in np.linspace(0,math.tau,70)],.18,i,True)
+  stalk(b,(0,0,0),(10,-26,2),c,.65);roots(b,(10,-26,2),c,4,6,6)
+ elif k=='nuphar_lutea':
+  b.tube([(-20,-20,0),(-7,-19,2),(15,-17,0)],2.3,c)
+  for j in range(3):
+   x=-17+j*17;stalk(b,(0,-18,0),(x,1,(-1)**j*9),a,.4);pad(b,(x,1,(-1)**j*9),11,a,.15)
+  stalk(b,(0,-18,0),(3,12,0),a,.5);b.profile([(0,0),(3,0),(6,3),(6,7),(4,7),(4,3),(0,3)],(3,10,0),i);roots(b,(0,-19,0),c,8,8,9)
+ elif k=='nymphoides_peltata':
+  for j in range(7):
+   t=j*2.4;x=19*math.cos(t);z=13*math.sin(t);stalk(b,(0,-7,0),(x,1,z),c,.2);pad(b,(x,1,z),6,a,.4)
+  for x,z in [(-8,5),(10,-3)]:
+   stalk(b,(0,-7,0),(x,6,z),a,.25);bloom(b,(x,6,z),5,5.5,i,W)
+   for n in range(30):t=n*math.tau/30;b.tube([(x+4.7*math.cos(t),6.5,z+4.7*math.sin(t)),(x+5.5*math.cos(t),6.9,z+5.5*math.sin(t))],.1,W)
+  roots(b,(0,-7,0),c,7,12,9)
+ elif k=='aponogeton_madagascariensis':
+  root_crown(b,c,7)
+  for j,(x,y,z) in enumerate([(-23,9,0),(0,26,-3),(22,15,8),(-8,11,23)]):
+   # Real leaf holes: only a lattice of longitudinal and transverse veins.
+   q=_Builder(a)
+   for off in np.linspace(-1,1,7):q.tube([(off*5*math.sin(t*math.pi),t*31,2*math.sin(t*math.pi)) for t in np.linspace(0,1,45)],.19,a)
+   for t in np.linspace(.08,.94,15):q.tube([(-5*math.sin(t*math.pi),t*31,2*math.sin(t*math.pi)),(5*math.sin(t*math.pi),t*31,2*math.sin(t*math.pi))],.17,i)
+   place(b,q,(0,-8,0),(0,math.atan2(z,x),-.7 if x<0 else .7 if x>5 else 0),.9)
+ elif k=='vallisneria_spiralis':
+  for j in range(9):
+   q=_Builder(a);pts=[]
+   for t in np.linspace(0,1,50):mid=(2*math.sin(t*6+j),-8+t*42,2*math.cos(t*5+j));pts.extend([(mid[0]-1,mid[1],mid[2]),(mid[0]+1,mid[1],mid[2])])
+   ix=[v for n in range(49) for v in (n*2,n*2+1,n*2+2,n*2+1,n*2+3,n*2+2)];q.mesh(pts,ix,a);place(b,q,((j-4)*2,-5,0),(0,j*.7,(j-4)*.07))
+  b.tube([(6+4*math.cos(t),-10+t*2.5,4*math.sin(t)) for t in np.linspace(0,math.pi*5,100)],.22,i);roots(b,(0,-14,0),c,9,12,7)
+ elif k=='elodea_canadensis':
+  for side in (-1,1):
+   p=(side*5,-19,0);end=(side*13,24,side*4);stalk(b,p,end,c,.45)
+   for j in range(10):
+    y=-15+j*4;x=side*(5+j*.8)
+    for n in range(3):t=n*math.tau/3+j*.15;blade(b,(x,y,side*2),(x+6*math.cos(t),y+2,side*2+6*math.sin(t)),1.3,a,i,curl=.5)
+  roots(b,(0,-20,0),c,5,8,8)
+ elif k=='ceratophyllum_demersum':
+  stalk(b,(-15,-24,0),(12,25,0),c,.45)
+  for j in range(11):
+   y=-20+j*4;x=-13+j*2.4
+   for n in range(6):
+    t=n*math.tau/6;ex=x+8*math.cos(t);ez=8*math.sin(t);b.tube([(x,y,0),(ex,y+3,ez)],.18,a)
+    for off in (-.4,.4):b.tube([(x+4*math.cos(t),y+1.5,4*math.sin(t)),(x+10*math.cos(t+off),y+4,10*math.sin(t+off))],.15,i)
+ elif k=='myriophyllum_spicatum':
+  stalk(b,(0,-24,0),(2,25,0),i,.4)
+  for j in range(7):
+   for n in range(4):
+    q=_Builder(a);frond(q,(0,0,0),(0,0,12),8,a,c,4);place(b,q,(j*.3,-19+j*6,0),(0,n*math.pi/2,.1))
+  roots(b,(0,-24,0),c,4,6,6)
+ elif k=='cabomba_caroliniana':
+  stalk(b,(0,-24,0),(0,25,0),c,.35)
+  for j in range(6):
+   y=-20+j*8
+   for side in (-1,1):
+    for n in range(13):t=-1.2+n*.2;b.tube([(0,y,0),(side*(4+5*math.cos(t)),y+5*math.sin(t),6*math.sin(t))],.16,a)
+  roots(b,(0,-24,0),c,5,6,7)
+ elif k=='ludwigia_sedoides':
+  for j in range(16):
+   t=j*math.tau/16;r=15+(j%2)*4;pts=[(r*.4*math.cos(t),1,r*.4*math.sin(t)),(r*math.cos(t-.14),1,r*math.sin(t-.14)),((r+5)*math.cos(t),1,(r+5)*math.sin(t)),(r*math.cos(t+.14),1,r*math.sin(t+.14))];b.mesh(pts,[0,1,2,0,2,3],a if j%3 else i)
+  stalk(b,(0,0,0),(7,-23,0),c,.5);roots(b,(7,-23,0),c,6,8,7)
+ elif k=='ludwigia_repens':
+  for j in range(3):leaves_on_stem(b,(-12+j*12,-19,0),(-15+j*15,23-j*3,(-1)**j*5),7,a,i,7,2.7);roots(b,(-12+j*12,-19,0),c,3,9,5)
+ elif k=='rotala_rotundifolia':
+  for j in range(5):
+   x=-12+j*6;stalk(b,(x,-21,0),(x+3,25-abs(j-2)*3,3),a,.3)
+   for n in range(13):
+    y=-17+n*3
+    for side in (-1,1):blade(b,(x,y,0),(x+side*4,y+2,side*2),.8,i,a,curl=.5)
+  roots(b,(0,-21,0),c,7,8,8)
+ elif k=='hygrophila_difformis':
+  root_crown(b,c,10)
+  for j in range(7):
+   t=j*2.4;blade(b,(0,-7,0),(21*math.cos(t),7+j%3*7,19*math.sin(t)),6,a,i,lobes=8,curl=3)
+  stalk(b,(0,-8,0),(1,25,0),a,.6);blade(b,(1,13,0),(-13,27,3),5,a,i,lobes=7)
+ elif k=='ottelia_alismoides':
+  root_crown(b,c,11)
+  for j in range(7):
+   t=j*2.4;blade(b,(0,-9,0),(18*math.cos(t),9+j%3*4,18*math.sin(t)),7,a,i,lobes=3,curl=4)
+  stalk(b,(0,-8,0),(3,25,0),a,.5);bloom(b,(3,25,0),3,7,i,YELLOW)
+ elif k=='sagittaria_sagittifolia':
+  root_crown(b,c,8)
+  for j,(x,y,z) in enumerate([(-17,14,0),(18,20,5),(-5,25,-11)]):
+   stalk(b,(0,-8,0),(x*.7,y-9,z),a,.5);b.mesh([(x,y,z),(x-8,y-15,z),(x,y-10,z+.5),(x+8,y-15,z)],[0,1,2,0,2,3],a);b.tube([(x,y-10,z+.6),(x,y,z)],.25,i)
+  stalk(b,(0,-9,0),(0,27,10),a,.45)
+  for y in (9,17,25):
+   for n in range(3):t=n*math.tau/3;bloom(b,(5*math.cos(t),y,10+5*math.sin(t)),3,2.3,W,YELLOW)
+ elif k=='alisma_plantago_aquatica':
+  root_crown(b,c,7)
+  for j in range(6):t=j*2.4;blade(b,(0,-9,0),(17*math.cos(t),4+j%2*4,17*math.sin(t)),4.5,a,c,curl=4)
+  stalk(b,(0,-9,0),(0,27,0),a,.4)
+  for y,r in [(6,17),(15,12),(23,7)]:
+   for n in range(3):
+    t=n*math.tau/3;end=(r*math.cos(t),y+4,r*math.sin(t));stalk(b,(0,y,0),end,a,.22)
+    for off in (-3,3):stalk(b,end,(end[0]+off,end[1]+4,end[2]),a,.15);bloom(b,(end[0]+off,end[1]+4,end[2]),3,1.5,i)
+ elif k=='hydrocleys_nymphoides':
+  for j in range(4):
+   t=j*2.4;x=17*math.cos(t);z=13*math.sin(t);stalk(b,(0,-16,0),(x,1,z),c,.4);pad(b,(x,1,z),8,a,.05)
+  stalk(b,(0,-16,0),(1,12,0),a,.45);bloom(b,(1,12,0),3,11,i,D);roots(b,(0,-16,0),c,7,11,9)
+YELLOW=C('DFC14F')
+def _epiphyte(b,k,a,i,c):
+ if k=='asplenium_nidus':
+  b.ball((0,-9,0),(7,5,7),c)
+  for j in range(13):
+   t=j*2.4;blade(b,(0,-6,0),(21*math.cos(t),5+j%4*5,21*math.sin(t)),4,a,i,curl=10)
+  roots(b,(0,-10,0),c,10,10,14)
+ elif k=='davallia_fejeensis':
+  for j in range(4):
+   p=(-17+j*11,-10,(-1)**j*4);b.tube([p,(p[0]+5,-8,p[2]+9),(p[0]+9,-11,p[2]+16)],1.6,c);hair(b,p,(4,2,5),i,28)
+   for n in range(2):frond(b,p,(p[0]+(-1)**n*8,20-n*5,p[2]-3),10,a,c,8)
+ elif k=='phlebodium_aureum':
+  b.tube([(-19,-14,0),(0,-11,0),(20,-14,0)],1.8,c);hair(b,(0,-12,0),(17,2,2),i,50)
+  for j in range(5):
+   t=j*2.4;blade(b,(0,-10,0),(24*math.cos(t),15+j%2*7,18*math.sin(t)),7,a,i,lobes=6,curl=3)
+ elif k=='microsorum_diversifolium':
+  b.tube([(-21,-13,0),(0,-10,2),(20,-12,0)],.9,c)
+  for j in range(5):
+   x=-17+j*8;end=(x+(-1)**j*7,16+j%2*9,(-1)**j*8);stalk(b,(x,-11,0),(x,3,0),c,.35)
+   for n in range(3 if j%2 else 5):blade(b,(x,3,0),(end[0]+(n-2)*4,end[1]-abs(n-2)*3,end[2]),2,a,i,curl=2)
+ elif k=='lecanopteris_carnosa':
+  # Ant rhizome is a thick hollow branching organ, not a host-tree trunk.
+  for j in range(4):
+   x=-17+j*11;b.ball((x,-10,j%2*4),(7,4,6),c);b.ball((x,-8,5+j%2*4),(1.5,1,1),D);frond(b,(x,-6,j%2*4),(x+(-1)**j*8,22,j%2*7),7,a,i,5)
+ elif k=='aglaomorpha_coronans':
+  for j in range(4):
+   t=j*math.pi/2;blade(b,(0,-12,0),(12*math.cos(t),-3,12*math.sin(t)),7,c,W,lobes=3,curl=5)
+  for j in range(5):frond(b,(0,-8,0),(-20+j*10,29-abs(j-2)*4,(-1)**j*5),13,a,i,8)
+  roots(b,(0,-14,0),c,6,10,9)
+ elif k=='drynaria_quercifolia':
+  for j in range(5):
+   t=j*2.4;blade(b,(0,-8,0),(17*math.cos(t),5,17*math.sin(t)),10,a,W,lobes=4,curl=4)
+  for j in range(3):frond(b,(0,-6,0),(-15+j*15,29,j*3-3),11,i,c,8)
+  b.tube([(-15,-13,0),(15,-13,2)],1.4,c)
+ elif k=='pyrrosia_lingua':
+  b.tube([(-23,-11,0),(0,-8,2),(23,-11,0)],.7,c)
+  for j in range(7):
+   x=-20+j*7;blade(b,(x,-9,0),(x+(-1)**j*6,15+j%2*5,(-1)**j*4),4,a,i,curl=3)
+   if j%2==0:
+    for n in range(8):b.ball((x+(-1)**j*4,-1+n*1.7,3),(.55,.55,.25),i)
+ elif k=='vittaria_lineata':
+  b.ball((0,18,0),(8,3,6),c)
+  for j in range(16):
+   q=_Builder(a);blade(q,(0,0,0),(3*math.sin(j),-43-j%3*3,3*math.cos(j)),.55,a,i,curl=2);place(b,q,(-9+j*1.2,18,j%3*2),(0,0,(j-7)*.015))
+  roots(b,(0,17,0),c,7,10,13)
+ elif k=='pleopeltis_polypodioides':
+  b.tube([(-22,-13,0),(0,-11,0),(22,-13,0)],1,c)
+  for j in range(3):frond(b,(-13+j*13,-10,0),(-18+j*17,13,0),9,a,i,5)
+  for j in range(3):
+   x=-10+j*10;b.tube([(x,-9,5),(x+6,0,5),(x+4,6,5),(x,7,5),(x-1,3,5)],1.2,i)
+ elif k=='elaphoglossum_crinitum':
+  for j in range(5):
+   t=j*2.4;end=(19*math.cos(t),12+j%3*5,12*math.sin(t));blade(b,(0,-10,0),end,5,a,i,curl=3)
+   for n in range(10):u=.15+n*.075;x=end[0]*u;y=-10*(1-u)+end[1]*u;z=end[2]*u;b.tube([(x-3*u,y,z),(x-4*u,y+1,z+1)],.1,c);b.tube([(x+3*u,y,z),(x+4*u,y+1,z+1)],.1,c)
+  roots(b,(0,-11,0),c,7,10,12)
+ elif k=='ophioderma_pendulum':
+  b.ball((0,20,0),(6,3,5),c)
+  for j in range(4):
+   x=-9+j*6;blade(b,(0,19,0),(x,-12,4),3,a,i,curl=2)
+   for side in (-1,1):blade(b,(x,-8,4),(x+side*5,-30-j%2*3,5),1.5,a,i,curl=1)
+  roots(b,(0,18,0),c,6,8,10)
+ elif k=='psilotum_nudum':
+  def fork(p,ang,length,depth):
+   end=(p[0]+length*math.sin(ang),p[1]+length*math.cos(ang),p[2]+depth*.25);stalk(b,p,end,a,.35)
+   if depth:
+    for off in (-.45,.45):fork(end,ang+off,length*.7,depth-1)
+   else:
+    for j in range(3):b.ball((end[0]+1.2*math.cos(j*2.1),end[1],end[2]+1.2*math.sin(j*2.1)),(.7,.8,.7),i)
+  for ang in (-.35,.2):fork((0,-17,0),ang,17,3)
+  roots(b,(0,-17,0),c,8,8,10)
+ elif k=='phlegmariurus_phlegmaria':
+  for j in range(5):
+   x=-12+j*6;stalk(b,(0,21,0),(x,-25,5),c,.45)
+   for n in range(17):
+    y=18-n*2.5
+    for side in (-1,1):blade(b,(x*(21-y)/46,y,3),(x*(21-y)/46+side*3,y-2,side*2+3),.6,a,i,curl=.2)
+  roots(b,(0,22,0),c,5,9,9)
+ elif k=='myrmecodia_tuberosa':
+  b.ball((0,-7,0),(16,12,12),a)
+  for j in range(65):
+   t=j*2.4;y=-16+j%9*2;x=13*math.cos(t);z=10*math.sin(t);b.tube([(x,y,z),(x*1.17,y+2,z*1.17)],.28,c)
+  for x,z in [(-8,10),(7,9),(0,-11)]:b.ball((x,-5,z),(1.7,1.1,.5),D)
+  for j in range(3):leaves_on_stem(b,(0,0,0),(-13+j*13,25-j%2*5,0),3,i,c,8,3.6)
+ elif k=='hydnophytum_formicarum':
+  back=_Builder(a);back.ball((0,-4,0),(17,13,13),a);place(b,back,rot=(0,0,-.15));b.ball((0,-3,11),(12,8,.6),D)
+  for j in range(5):b.tube([(-10+j*5,-8,12),(-9+j*4,1,12),(0,3,12)],.9,i)
+  for j in range(3):leaves_on_stem(b,(-7+j*7,5,-3),(-17+j*17,26,0),2,i,c,7,3)
+ elif k=='dischidia_major':
+  b.tube([(-19,19,0),(-6,5,0),(4,-7,0),(20,-23,0)],.45,c)
+  for j in range(4):

```
