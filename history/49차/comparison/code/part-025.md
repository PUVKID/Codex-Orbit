# Full comparison

[Index](README.md) · [Previous](part-024.md) · [Next](part-026.md)

```diff
+   x=-14+j*9;y=14-j*11;b.ball((x,y,0),(6,8,4),a);b.ball((x,y+5,3),(2,.6,1.5),D)
+   roots(b,(x,y+5,3),i,3,6,2);blade(b,(x,y,0),(x+7,y+2,3),2,i,c,curl=1)
+ elif k=='marcgravia_umbellata':
+  branch(b,c,scale=.8)
+  for j in range(7):
+   x=-10+j*4;y=-14+j*4;b.ball((x,y,2),(4,.5,4),a)
+  for j in range(8):
+   t=j*math.tau/8;stalk(b,(9,13,0),(9+12*math.cos(t),14,12*math.sin(t)),c,.2);b.profile([(0,-3),(2,-3),(2.7,2),(2,3),(1.3,2),(1.5,-1),(0,-1)],(9+12*math.cos(t),11,12*math.sin(t)),i)
+ elif k=='rhaphidophora_cryptantha':
+  # A partial real trunk supports two shingled leaf columns.
+  b.tube([(0,-25,0),(0,25,0)],3,c)
+  for j in range(8):
+   y=-20+j*6;side=(-1)**j;blade(b,(0,y,3),(side*10,y+8,3.2),5,a,i,curl=.7);b.tube([(0,y,3),(side*6,y+4,4)],.25,i)
+ elif k=='scindapsus_pictus':
+  b.tube([(-20,20,0),(-8,11,0),(2,-2,2),(18,-21,2)],.65,c)
+  for j in range(5):
+   x=-15+j*8;y=16-j*9;blade(b,(x,y,1),(x+(-1)**j*11,y-8,4),6,a,i,curl=2)
+   for n in range(3):b.ball((x+(-1)**j*(4+n),y-4,4),(1,.3,1.5),i)
+   roots(b,(x,y,0),c,2,5,3)
+ elif k=='aechmea_fasciata':
+  for j in range(9):
+   t=j*2.4;end=(20*math.cos(t),10+j%3*3,20*math.sin(t));blade(b,(0,-12,0),end,4,a,i,curl=10)
+   for n in range(3):u=.3+n*.18;x=end[0]*u;y=-12*(1-u)+end[1]*u+10*math.sin(u*math.pi);z=end[2]*u;b.tube([(x-2,y+.5,z),(x+2,y+.5,z)],.3,W)
+  for j in range(11):t=j*2.4;blade(b,(0,2,0),(6*math.cos(t),22-j%3*3,6*math.sin(t)),2.5,i,curl=2)
+  roots(b,(0,-13,0),c,7,8,10)
+ elif k=='neoregelia_ampullacea':
+  b.tube([(-19,-13,0),(0,-10,2),(20,-13,0)],1,c)
+  for j in range(3):
+   x=-16+j*16
+   for n in range(6):t=n*math.tau/6;blade(b,(x,-10,0),(x+8*math.cos(t),7,8*math.sin(t)),2.7,a,i,curl=4)
+   b.ring((x,2,0),3.2,.5,i);roots(b,(x,-12,0),c,3,7,4)
+ elif k=='billbergia_nutans':
+  for j in range(7):
+   t=j*2.4;blade(b,(0,-12,0),(12*math.cos(t),24-j%3*6,10*math.sin(t)),1.7,a,W,curl=3)
+  b.tube([(0,-10,0),(0,20,0),(12,28,0),(23,15,0)],.5,c)
+  for j in range(4):
+   x=12+j*3;y=25-j*3;blade(b,(x,y,0),(x+4,y-13,1),2,i,YELLOW,curl=1)
+  roots(b,(0,-13,0),c,7,8,9)
+ elif k=='catopsis_berteroniana':
+  for j in range(10):
+   t=j*2.4;blade(b,(0,-13,0),(18*math.cos(t),10+j%4*4,18*math.sin(t)),4,a,i,curl=5)
+  b.ring((0,-3,0),5,.6,i);roots(b,(0,-14,0),c,7,9,12)
+ elif k=='brocchinia_reducta':
+  for j in range(3):
+   t=j*math.tau/3;blade(b,(0,-18,0),(7*math.cos(t),30,7*math.sin(t)),4,a,i,curl=1)
+  b.ring((0,-12,0),4,.6,i);roots(b,(0,-19,0),c,6,10,10)
+ elif k=='hymenophyllum_tunbrigense':
+  b.tube([(-22,-13,0),(0,-11,2),(22,-13,0)],.65,c)
+  for j in range(9):
+   x=-19+j*5;q=_Builder(a);frond(q,(0,0,0),(0,14,0),6,a,i,4);place(b,q,(x,-11,j%2*5),(0,0,(j-4)*.09))
+   for n in range(5):b.ball((x-2+n,-1+j%2,2),(1,.35,.8),i)
+ elif k=='lepismium_cruciforme':
+  def segment(p,end,depth):
+   b.tube([p,end],1.5,a)
+   for off in (-1.1,1.1):b.tube([(p[0]+off,p[1],p[2]+.8),(end[0]+off,end[1],end[2]+.8)],.35,i)
+   if depth:
+    for side in (-1,1):segment(end,(end[0]+side*9,end[1]-13,end[2]+2),depth-1)
+  segment((0,23,0),(0,9,0),2);roots(b,(0,22,0),c,5,8,9)
+ elif k=='hatiora_salicornioides':
+  def bottle(p,ang,length,depth):
+   q=_Builder(a);q.profile([(0,0),(.8,0),(1,1),(1.8,length*.65),(1.3,length),(0,length)],color=a);place(b,q,p,(0,0,ang));end=(p[0]-length*math.sin(ang),p[1]+length*math.cos(ang),p[2])
+   if depth:
+    for off in (-.65,.65):bottle(end,ang+off,length*.7,depth-1)
+  for ang in (-.3,.3):bottle((0,-19,0),ang,13,3)
+  roots(b,(0,-20,0),c,7,8,8)
+ elif k=='schlumbergera_truncata':
+  for side in (-1,1):
+   for j in range(5):
+    x=side*j*6;y=16-j*8;blade(b,(x,y,0),(x+side*6,y-10,0),3.5,a,i,lobes=3,curl=.6)
+  for j in range(3):
+   x=-10+j*10;blade(b,(0,16,0),(x,4,9),3,a,i,lobes=3)
+  roots(b,(0,17,0),c,6,8,10)
+ elif k=='peperomia_prostrata':
+  for j in range(4):
+   x=-12+j*8;b.tube([(x,20,0),(x+3,0,2),(x-3,-24,4)],.2,c)
+   for n in range(9):
+    yy=17-n*5;xx=x+(-1)**n*3;b.ball((xx,yy,3),(3,.6,3),a);b.tube([(xx-2,yy+.7,3),(xx+2,yy+.7,3)],.13,i);b.tube([(xx,yy+.7,1),(xx,yy+.7,5)],.13,i)
+ elif k=='clusia_rosea':
+  b.tube([(0,-15,0),(0,0,0),(7,19,0)],1.8,c)
+  for side in (-1,1):leaves_on_stem(b,(0,0,0),(side*17,21,side*3),3,a,i,8,4)
+  for j in range(7):
+   x=-15+j*5;b.tube([(x*.3,6,0),(x,-9,2),(x+(-1)**j*4,-24,6)],.7,c)
+def _parasite(b,k,a,i,c):
+ if k=='hydnora_africana':
+  # Three thick jaws around a chamber, and a knobbly underground rhizome.
+  b.tube([(-21,-18,-3),(-4,-15,0),(21,-17,6)],2,c)
+  for j in range(7):b.ball((-17+j*6,-14,j%2*4),(3,2,3),a)
+  b.profile([(0,-15),(6,-15),(7,0),(5,8),(3,8),(4,-7),(0,-7)],color=a)
+  for j in range(3):
+   t=j*math.tau/3;blade(b,(3*math.cos(t),2,3*math.sin(t)),(12*math.cos(t),20,12*math.sin(t)),4.5,a,i,curl=2)
+   for n in range(8):u=n/9;x=(3+7*u)*math.cos(t);z=(3+7*u)*math.sin(t);b.tube([(x,4+14*u,z),(x-2*math.cos(t),5+14*u,z-2*math.sin(t))],.18,i)
+ elif k=='prosopanche_americana':
+  b.tube([(-24,-19,0),(-7,-15,0),(7,-16,4),(24,-20,7)],2.4,c)
+  for j in range(4):b.tube([(-16+j*10,-17,2),(-14+j*9,-22,10)],1.3,a)
+  b.profile([(0,-16),(4,-16),(5,2),(7,8),(5,10),(3,6),(3,-5),(0,-5)],color=a)
+  for j in range(3):t=j*math.tau/3;blade(b,(4*math.cos(t),8,4*math.sin(t)),(16*math.cos(t),14,16*math.sin(t)),4,i,a,curl=3)
+ elif k=='cynomorium_coccineum':
+  hostroot(b,c,(-23,-22,-3),(19,-18,6),3);b.profile([(0,-18),(3,-18),(4,-7),(6,9),(4,23),(0,25)],color=a)
+  for j in range(160):
+   t=j*2.4;y=-3+j%25;x=(4.5+math.sin(y*.1)) *math.cos(t);z=(4.5+math.sin(y*.1))*math.sin(t);b.ball((x,y,z),(.45,.35,.45),i)
+ elif k=='balanophora_fungosa':
+  b.ball((0,-13,0),(14,5,9),c)
+  for j in range(7):
+   t=j*2.4;x=13*math.cos(t);z=9*math.sin(t);stalk(b,(x*.5,-11,z*.5),(x,4+j%3*7,z),a,.7);b.ball((x,7+j%3*7,z),(4,5,4),a);hair(b,(x,7+j%3*7,z),(4,5,4),i,30)
+  hostroot(b,c,(-24,-17,0),(22,-19,0),3)
+ elif k=='thonningia_sanguinea':
+  hostroot(b,c,(-21,-19,-4),(24,-17,5),5)
+  for j in range(5):
+   x=-17+j*8;z=(-1)**j*5;b.ball((x,-12,z),(4,3,4),c)
+   for n in range(13):t=n*2.4;blade(b,(x,-12,z),(x+5*math.cos(t),5+n%4*3,z+5*math.sin(t)),1.8,a,i,curl=1)
+ elif k=='lophophytum_mirabile':
+  b.ball((-3,-12,0),(20,7,13),c)
+  for j in range(18):b.ball((15*math.cos(j),-11,9*math.sin(j)),(3,2,4),a)
+  b.profile([(0,-11),(6,-11),(9,2),(7,16),(0,23)],(0,0,0),a)
+  for j in range(55):t=j*2.4;y=-3+j%18;b.ball((7*math.cos(t),y,7*math.sin(t)),(1,1.2,1),i)
+  b.tube([(-22,-17,-4),(21,-18,7)],1.8,c)
+ elif k=='helosis_cayennensis':
+  b.tube([(-22,-18,0),(23,-18,2)],1.4,c)
+  for j in range(4):
+   x=-16+j*11;stalk(b,(x,-18,0),(x+2,12+j%2*7,0),a,.5);b.ball((x+2,16+j%2*7,0),(4,6,4),a)
+   for n in range(35):t=n*2.4;b.tube([(x+2+3*math.cos(t),12+j%2*7+n%9,3*math.sin(t)),(x+2+4*math.cos(t),13+j%2*7+n%9,4*math.sin(t))],.13,i)
+ elif k=='scybalium_fungiforme':
+  b.ball((0,-16,0),(21,4,13),c)
+  for j in range(3):
+   x=(j-1)*15;b.profile([(0,-13),(2,-13),(3,-4),(8,-3),(9,0),(6,3),(0,3)],(x,0,j%2*8),a)
+   for n in range(16):t=n*2.4;b.ball((x+6*math.cos(t),3,j%2*8+5*math.sin(t)),(.6,.4,.6),i)
+  roots(b,(0,-17,0),c,7,7,17)
+ elif k=='langsdorffia_hypogaea':
+  b.tube([(-24,-19,1),(0,-16,0),(23,-21,-1)],2,c)
+  for j in range(3):
+   x=(j-1)*16;b.profile([(0,-16),(3,-16),(4,6+j%2*5),(6,7+j%2*5),(0,10+j%2*5)],(x,0,0),a)
+   for n in range(18):t=n*2.4;blade(b,(x,-10+n%6*2,0),(x+4*math.cos(t),-8+n%6*2,4*math.sin(t)),1,a,i,curl=.5)
+   b.ball((x,10+j%2*5,0),(6,2,5),i)
+ elif k=='dactylanthus_taylorii':
+  # Woodrose is deformation of the real host-root connection, not a display base.
+  for j in range(21):
+   t=j*math.tau/21;b.tube([(0,-12,0),(11*math.cos(t),-17,9*math.sin(t)),(24*math.cos(t),-19,18*math.sin(t))],1.1,c)
+  for j in range(4):
+   x=-12+j*8;b.ball((x,-7,0),(4,3,4),a)
+   for n in range(12):t=n*2.4;b.tube([(x+2*math.cos(t),-5,2*math.sin(t)),(x+4*math.cos(t),-2,4*math.sin(t))],.17,i)
+ elif k=='mitrastemon_yamamotoi':
+  hostroot(b,c,(-23,-15,-2),(24,-18,3),3)
+  for j in range(4):
+   x=-15+j*10;b.profile([(0,-12),(3,-12),(5,-5),(4,3),(3,4),(0,4)],(x,0,j%2*7),a);b.profile([(0,1),(1.8,1),(1.8,9),(0,10)],(x,0,j%2*7),i)
+   for n in range(4):t=n*math.pi/2;blade(b,(x,-8,j%2*7),(x+4*math.cos(t),-3,j%2*7+4*math.sin(t)),1.5,i,c,curl=1)
+ elif k=='pilostyles_thurberi':
+  branch(b,c,angle=-.3,scale=1.1)
+  for j in range(22):
+   x=-15+j*1.6;y=-15+j*1.7;bloom(b,(x,y,2.8),5,1.7,a,i)
+ elif k=='apodanthes_caseariae':
+  b.tube([(0,-27,0),(-3,0,0),(1,27,0)],3,c);b.tube([(-3,-1,0),(15,15,0)],1.5,c)
+  for j in range(12):
+   x=(-1)**j*2;y=-21+j*4;b.profile([(0,0),(.8,0),(1.2,3),(1.8,4),(1.1,5),(.6,3),(0,3)],(x,y,2),a);b.ball((x,y+4,3),(.5,.3,.5),i)
+ elif k=='sapria_himalayana':
+  hostroot(b,c,(-23,-16,0),(23,-18,0),3)
+  for j in range(10):
+   t=j*math.tau/10;end=(23*math.cos(t),-6,21*math.sin(t));blade(b,(6*math.cos(t),-9,6*math.sin(t)),end,5,a,i,curl=3)
+   for n in range(7):u=.4+n*.07;b.ball((end[0]*u,-4.8,end[2]*u),(.6,.4,.6),i)
+  b.profile([(0,-13),(7,-13),(8,-4),(6,1),(4,-1),(4,-8),(0,-8)],color=a)
+ elif k=='rhizanthes_lowii':
+  b.profile([(0,-14),(5,-14),(7,-8),(6,-3),(0,-3)],color=i)
+  for j in range(16):
+   t=j*math.tau/16;blade(b,(4*math.cos(t),-6,4*math.sin(t)),(27*math.cos(t),-9,24*math.sin(t)),1.5,a,i,curl=2)
+  hostroot(b,c,(-24,-18,-4),(23,-18,4),3)
+ elif k=='cytinus_hypocistis':
+  hostroot(b,c,(-21,-18,-3),(24,-17,7),4)
+  for j in range(5):
+   x=-16+j*8;z=j%2*6
+   for n in range(4):t=n*math.pi/2;blade(b,(x,-13,z),(x+5*math.cos(t),-4,z+5*math.sin(t)),2,a,c,curl=2)
+   bloom(b,(x,-2,z),4,4,i,W);b.profile([(0,-10),(2,-10),(3,-3),(0,-3)],(x,0,z),i)
+ elif k=='bdallophytum_americanum':
+  hostroot(b,c,(-22,-21,0),(23,-19,2),3)
+  for j in range(3):
+   x=(j-1)*14;stalk(b,(x,-19,0),(x+2,26-j%2*8,0),a,.5)
+   for n in range(12):t=n*2.4;bloom(b,(x+2+3*math.cos(t),-1+n*2,3*math.sin(t)),5,2.5,a,i)
+ elif k=='lennoa_madreporoides':
+  b.tube([(-20,-16,0),(0,-14,0),(20,-16,0)],1.7,c)
+  for j in range(6):
+   x=-18+j*7;stalk(b,(x,-15,0),(x+(-1)**j*3,-3,2),a,1)
+   for n in range(7):t=n*2.4;b.profile([(0,0),(.8,0),(1.2,3),(0,3)],(x+3*math.cos(t),-2,2+3*math.sin(t)),a);bloom(b,(x+3*math.cos(t),1,2+3*math.sin(t)),5,1.5,i,a)
+ elif k=='pholisma_sonorae':
+  b.ball((0,-13,0),(12,11,10),c);b.profile([(0,-10),(5,-10),(4,5),(10,7),(0,7)],color=a)
+  for j in range(38):t=j*2.4;r=11*math.sqrt((j+.5)/38);bloom(b,(r*math.cos(t),8,r*.8*math.sin(t)),5,1.6,i,W)
+  b.tube([(-24,-19,-3),(0,-16,0),(23,-21,7)],1.3,c)
+ elif k=='orobanche_rapum_genistae':
+  hostroot(b,c,(-19,-23,0),(23,-21,4),4);stalk(b,(0,-20,0),(2,29,0),a,.9)
+  for j in range(11):
+   y=-10+j*3.3;side=(-1)**j;blade(b,(0,y,0),(side*3,y+4,0),1.1,a,c,curl=.4);b.tube([(1,y,0),(side*6,y+4,0),(side*8,y+2,0)],1.1,i);bloom(b,(side*9,y+2,0),4,1.7,i,a)
+ elif k=='cistanche_tubulosa':
+  b.profile([(0,-20),(4,-20),(5,8),(3,25),(0,28)],color=a)
+  for j in range(45):
+   t=j*2.4;y=-17+j%17*2;blade(b,(0,y,0),(5*math.cos(t),y+4,5*math.sin(t)),1.7,a,W,curl=.5)
+  for j in range(27):t=j*2.4;y=-2+j%10*2.7;b.tube([(3*math.cos(t),y,3*math.sin(t)),(7*math.cos(t),y+2,7*math.sin(t))],.8,i);bloom(b,(8*math.cos(t),y+2,8*math.sin(t)),5,1.7,i,W)
+  hostroot(b,c,(-20,-22,-2),(20,-21,2),3)
+ elif k=='boschniakia_rossica':
+  hostroot(b,c,(-21,-20,0),(22,-18,0),4)
+  for j in range(3):
+   x=(j-1)*12;b.profile([(0,-16),(4,-16),(5,-1),(3,14),(0,18)],(x,0,j%2*5),a)
+   for n in range(20):t=n*2.4;y=-10+n%8*3;blade(b,(x,y,j%2*5),(x+5*math.cos(t),y+4,j%2*5+5*math.sin(t)),2,a,i,curl=.5);b.ball((x+5*math.cos(t),y+3,j%2*5+5*math.sin(t)),(1,.5,1),i)
+ elif k=='conopholis_americana':
+  hostroot(b,c,(-23,-21,-2),(24,-19,4),4)
+  for j in range(5):
+   x=-18+j*9;h=20-j%2*7;b.profile([(0,-17),(3,-17),(4,0),(2,h-4),(0,h)],(x,0,0),a)
+   for n in range(20):t=n*2.4;y=-12+n%9*3;blade(b,(x,y,0),(x+4*math.cos(t),y+4,4*math.sin(t)),1.6,i,a,curl=.3)
+ elif k=='epifagus_virginiana':
+  hostroot(b,c,(-20,-22,0),(22,-22,3),3)
+  for j in range(3):
+   x=(j-1)*13;stalk(b,(0,-20,0),(x,26-j%2*7,0),a,.4)
+   for n in range(5):
+    y=-7+n*6;end=(x+(-1)**n*6,y+6,2);stalk(b,(x,y,0),end,a,.25);b.profile([(0,0),(1,0),(1.5,2),(1,3),(0,3)],end,i)
+ elif k=='lathraea_squamaria':
+  hostroot(b,c,(-23,-21,0),(23,-19,0),4)
+  for j in range(10):b.ball((-15+j*3,-16,j%2*3),(2,3,3),W)
+  b.tube([(0,-14,0),(2,4,0),(11,15,0),(22,13,0)],.8,a)
+  for j in range(9):x=3+j*2;y=2+10*math.sin(j*.2);b.tube([(x,y,0),(x,y-7,0),(x+2,y-9,1)],1.3,a);bloom(b,(x+2,y-9,1),4,2,i,a)
+ elif k=='striga_hermonthica':
+  hostroot(b,c,(-24,-22,-6),(22,-21,3),4);b.ball((0,-19,0),(3,2,3),i)
+  leaves_on_stem(b,(0,-18,0),(0,27,0),7,a,c,7,1.2)
+  for j in range(4):
+   x=(-1)**j*4;y=8+j*5;b.tube([(0,y-3,0),(x,y,0)],.5,c);bloom(b,(x,y,0),5,4,i,W)
+ elif k=='cuscuta_campestris':
+  # Host stalk only; the parasite is the rootless yellow network wound around it.
+  leaves_on_stem(b,(0,-24,0),(0,28,0),4,c,G,10,3)
+  for j in range(4):
+   pts=[]
+   for t in np.linspace(0,math.pi*7,150):pts.append((5*math.cos(t+j)+j, -22+t*2.1,5*math.sin(t+j)))
+   b.tube(pts,.35,a)
+  for j in range(9):bloom(b,(6*math.cos(j),-10+j*3,6*math.sin(j)),5,1.5,i,W)
+ elif k=='viscum_album':
+  b.tube([(-23,-17,0),(19,-12,2)],2,c)
+  def fork(p,ang,length,depth):
+   end=(p[0]+length*math.sin(ang),p[1]+length*math.cos(ang),p[2]+1);stalk(b,p,end,a,.6)
+   if depth:
+    for off in (-.6,.6):fork(end,ang+off,length*.65,depth-1)
+   else:
+    for side in (-1,1):blade(b,end,(end[0]+side*6,end[1]+5,end[2]),2.5,a,c,curl=1)
+    b.ball((end[0],end[1],end[2]+2),(1.3,1.3,1.3),i)
+  fork((0,-14,0),0,17,2)
+ elif k=='nuytsia_floribunda':
+  b.tube([(0,-21,0),(0,-3,0),(0,17,0)],1.3,c)
+  for j in range(5):
+   t=j*2.4;end=(16*math.cos(t),15+j%2*9,12*math.sin(t));stalk(b,(0,-3,0),end,c,.65)
+   for n in range(4):u=(n+1)/5;mid=(end[0]*u,-3*(1-u)+end[1]*u,end[2]*u);blade(b,mid,(mid[0]+5,mid[1]+4,mid[2]),1,a,c,curl=.4)
+   for n in range(13):b.ball((end[0]+3*math.cos(n),end[1]+n%4,end[2]+3*math.sin(n)),(.7,1,.7),i)
+  hostroot(b,c,(-24,-23,-3),(22,-21,4),5);roots(b,(0,-21,0),c,5,8,14)
+ elif k=='arceuthobium_pusillum':
+  b.tube([(-26,-12,0),(-6,-8,0),(23,-5,0)],2,c)
+  for j in range(10):
+   x=-18+j*4;stalk(b,(x,-8,0),(x+(-1)**j*3,5+j%3*4,0),a,.6)
+   for side in (-1,1):stalk(b,(x,0,0),(x+side*4,4,0),a,.3);b.ball((x+side*4,4,0),(.7,1,.7),i)
+  for j in range(5):blade(b,(-23+j*10,-8,0),(-26+j*10,-3,5),.3,c,G,curl=.2)
+ elif k=='santalum_album':
+  leaves_on_stem(b,(0,-15,0),(0,26,0),5,a,c,9,3.3)
+  for side in (-1,1):leaves_on_stem(b,(0,-1,0),(side*16,19,1),3,a,c,6,2.3)
+  roots(b,(0,-15,0),c,7,10,17);b.tube([(-24,-24,6),(21,-23,2)],1.7,c)
+  for j in range(4):b.ball((-12+j*8,-22,4),(1.8,1,1.5),i)
+def _halophyte(b,k,a,i,c):
+ if k=='salicornia_europaea':
+  def joint(p,ang,length,depth):
+   end=(p[0]+length*math.sin(ang),p[1]+length*math.cos(ang),p[2]);b.tube([p,end],1.6,a);b.ball(end,(1.7,1,1.7),i)
+   if depth:
+    for off in (-.55,.55):joint(end,ang+off,length*.72,depth-1)
+  joint((0,-16,0),0,14,3);roots(b,(0,-17,0),c,7,9,12)
+ elif k=='suaeda_maritima':
+  for j in range(5):
+   t=j*2.4;end=(20*math.cos(t),8+j%3*6,14*math.sin(t));stalk(b,(0,-12,0),end,c,.7)
+   for n in range(7):u=(n+1)/8;p=(end[0]*u,-12*(1-u)+end[1]*u,end[2]*u);b.ball((p[0]+(-1)**n*2,p[1]+2,p[2]),(1.1,3,1.3),a)
+  roots(b,(0,-13,0),c,9,10,13)
+ elif k=='soda_inermis':
+  b.ball((0,-14,0),(4,3,4),C('B16D6D'))
+  for j in range(21):
+   t=j*2.4;r=7+j%4*3;b.tube([(0,-13,0),(r*.6*math.cos(t),5,r*.6*math.sin(t)),(r*math.cos(t),17+j%4*3,r*math.sin(t))],.45,a)
+  roots(b,(0,-16,0),c,8,10,10)
+ elif k=='batis_maritima':
+  for j in range(3):
+   x=(j-1)*13;stalk(b,(0,-14,0),(x,23-j%2*5,0),c,.5)
+   for n in range(8):
+    y=-10+n*4
+    for side in (-1,1):b.ball((x*(y+14)/37+side*3,y,(-1)**n*2),(1.6,2.3,1.6),a)
+  roots(b,(0,-15,0),c,7,10,12)
+ elif k=='sesuvium_portulacastrum':
+  b.tube([(-28,-8,0),(-9,-10,2),(8,-9,-2),(28,-8,0)],.8,C('AC6874'))
+  for j in range(7):
+   x=-24+j*8
+   for side in (-1,1):blade(b,(x,-9,0),(x+side*5,-4,side*7),2.5,a,c,curl=1)
+   roots(b,(x,-10,0),c,2,7,3)
+   if j%3==0:bloom(b,(x,-2,1),5,3.3,i,YELLOW)
+ elif k=='halimione_portulacoides':
+  b.tube([(-23,-12,0),(0,-7,0),(23,-12,0)],1,c)
+  for j in range(5):leaves_on_stem(b,(-18+j*9,-10,0),(-22+j*11,8+j%2*6,4),4,a,c,5,2.4)
+  roots(b,(0,-11,0),c,8,11,16)
+ elif k=='atriplex_halimus':
+  b.tube([(0,-18,0),(0,0,0),(2,25,0)],1.3,c)
+  for j in range(5):
+   t=j*2.4;end=(18*math.cos(t),14+j%2*8,11*math.sin(t));stalk(b,(0,-2,0),end,c,.55)
+   for n in range(4):
+    u=(n+1)/5;p=np.array((0,-2,0))*(1-u)+np.array(end)*u;blade(b,p,(p[0]+(-1)**n*7,p[1]+6,p[2]),3,a,i,curl=1)
+  roots(b,(0,-19,0),c,9,10,13)
+ elif k=='limonium_vulgare':
+  for j in range(7):t=j*2.4;blade(b,(0,-16,0),(18*math.cos(t),-10,16*math.sin(t)),3,a,c,curl=2)
+  stalk(b,(0,-16,0),(0,18,0),c,.6)
+  for j in range(7):
+   t=j*2.4;end=(18*math.cos(t),21+j%3*2,12*math.sin(t));stalk(b,(0,9,0),end,c,.28)
+   for n in range(5):bloom(b,(end[0]+2*math.cos(n),end[1]+n%2,end[2]+2*math.sin(n)),5,1.6,i,W)
+  roots(b,(0,-17,0),c,8,9,9)
+ elif k=='armeria_maritima':
+  for j in range(27):t=j*2.4;blade(b,(0,-15,0),(13*math.cos(t),-5+j%3*2,10*math.sin(t)),.4,a,i,curl=2)
+  for j in range(5):
+   x=-15+j*7.5;y=15+j%2*8;stalk(b,(x*.3,-13,0),(x,y,j%2*6),a,.25)
+   for n in range(18):t=n*2.4;b.ball((x+3*math.cos(t),y+3*math.sin(t),j%2*6+2*math.sin(n*1.7)),(.8,.6,.8),i)
+  roots(b,(0,-16,0),c,9,9,12)
+ elif k=='plantago_maritima':
+  for j in range(11):t=j*2.4;blade(b,(0,-15,0),(17*math.cos(t),4+j%3*4,13*math.sin(t)),1,a,i,curl=4)
+  for x,y in [(-7,18),(4,27),(12,11)]:
+   stalk(b,(0,-15,0),(x,y,0),a,.35)
+   for n in range(24):t=n*2.4;b.ball((x+1.3*math.cos(t),y-11+n%12,1.3*math.sin(t)),(.6,.5,.6),i)
+  roots(b,(0,-16,0),c,7,10,8)
+ elif k=='triglochin_maritima':
+  for j in range(7):t=j*2.4;blade(b,(0,-18,0),(9*math.cos(t),10+j%2*9,9*math.sin(t)),.6,a,c,curl=2)
+  for x,y in [(-9,23),(7,28)]:
+   stalk(b,(0,-18,0),(x,y,0),a,.4)
+   for n in range(12):
+    yy=-4+n*2.5
+    for z in range(6):t=z*math.tau/6;b.ball((x+1.4*math.cos(t),yy,1.4*math.sin(t)),(.5,1.2,.5),i)
+  roots(b,(0,-19,0),c,8,9,10)
+ elif k=='sporobolus_alterniflorus':
+  b.tube([(-28,-19,0),(0,-20,0),(28,-19,0)],1.3,c)
+  for j in range(3):
+   x=(j-1)*20;stalk(b,(x,-19,0),(x+5,23,0),a,.7);roots(b,(x,-20,0),c,3,8,5)
+   for n in range(4):blade(b,(x+2,-9+n*7,0),(x+(-1)**n*13,-4+n*7,3),1.2,a,i,curl=1)
+   for n in range(6):b.tube([(x+5,12+n*2,0),(x+11,14+n*2,1)],.3,i)
+ elif k=='distichlis_spicata':
+  b.tube([(-29,-14,0),(-9,-14,0),(12,-13,0),(29,-14,0)],1,c)
+  for j in range(6):
+   x=-25+j*10;stalk(b,(x,-14,0),(x,10+j%2*5,0),a,.35)
+   for n in range(7):blade(b,(x,-12+n*3,0),(x+(-1)**n*7,-8+n*3,0),.6,a,i,curl=.3)
+   roots(b,(x,-15,0),c,2,8,3)
+ elif k=='juncus_gerardii':
+  for j in range(12):
+   x=-10+j*1.8;b.tube([(0,-17,0),(x,5,j%3*2),(x+2,17+j%3*4,j%3*2)],.22,a)
+   for n in range(3):b.tube([(x,13,j%3*2),(x+(-1)**n*(2+n),18+n*2,j%3*2)],.12,c);b.ball((x+(-1)**n*(2+n),18+n*2,j%3*2),(.7,.8,.6),i)
+  roots(b,(0,-18,0),c,13,10,11)
+ elif k=='bolboschoenus_maritimus':
+  for j in range(3):
+   x=(j-1)*15;b.ball((x,-17,0),(3.5,2.5,4),c);stalk(b,(x,-15,0),(x,20,0),a,.7)
+   for n in range(3):t=n*math.tau/3;blade(b,(x,15,0),(x+12*math.cos(t),20,12*math.sin(t)),.8,a,i,curl=1);b.ball((x+4*math.cos(t),22,4*math.sin(t)),(1.7,4,1.7),i)
+   roots(b,(x,-18,0),c,3,7,5)
+  b.tube([(-17,-17,0),(17,-17,0)],.7,c)
+ elif k=='schoenoplectus_americanus':
+  for j in range(4):
+   x=-10+j*7;end=(x+3,28-j%2*7,0);b.mesh([(x-1,-19,-.6),(x+1,-19,-.6),(x,-19,1),(end[0]-1,end[1],-.6),(end[0]+1,end[1],-.6),(end[0],end[1],1)],[0,1,3,1,4,3,1,2,4,2,5,4,2,0,5,0,3,5],a)
+   for n in range(3):b.ball((end[0]+2+n*1.7,end[1]-9+n,1),(1,1.8,1),i)
+  b.tube([(-18,-19,0),(19,-19,0)],1.2,c);roots(b,(0,-20,0),c,8,8,14)
+ elif k=='phragmites_australis':
+  for j in range(2):
+   x=(-1)**j*9;stalk(b,(x,-23,0),(x,20+j*5,0),c,.7)
+   for n in range(5):b.ring((x,-17+n*7,0),.85,.18,i);blade(b,(x,-15+n*7,0),(x+(-1)**n*16,-9+n*7,1),1.5,a,i,curl=2)
+   for n in range(27):
+    yy=11+n%10*1.6;r=5*math.sin((yy-9)/20*math.pi);b.tube([(x,yy,0),(x+r*math.cos(n*2.4),yy+5,r*math.sin(n*2.4))],.2,i)
+  b.tube([(-20,-24,0),(19,-24,0)],1.3,c);roots(b,(0,-24,0),c,8,7,13)
+ elif k=='tamarix_gallica':
+  for j in range(7):
+   t=j*2.4;end=(20*math.cos(t),15+j%3*4,12*math.sin(t));stalk(b,(0,-17,0),end,c,.45)
+   for n in range(15):u=(n+1)/16;p=np.array((0,-17,0))*(1-u)+np.array(end)*u;b.ball(tuple(p),(1.2,.5,.7),a)
+   for n in range(8):b.ball((end[0]+math.sin(n)*1.1,end[1]+n*.8,end[2]),(.8,.6,.8),i)
+  roots(b,(0,-18,0),c,8,10,13)
+ elif k=='nitraria_retusa':
+  for j in range(4):
+   end=(-20+j*13,17-j%2*8,(-1)**j*6);stalk(b,(0,-14,0),end,c,.8)
+   for n in range(5):
+    u=(n+1)/6;p=np.array((0,-14,0))*(1-u)+np.array(end)*u
+    for side in (-1,1):blade(b,p,(p[0]+side*4,p[1]+3,p[2]+2),1.8,a,i,curl=.8)
+    b.tube([tuple(p),(p[0]+(-1)**n*4,p[1]+3,p[2])],.22,c)
+  roots(b,(0,-15,0),c,10,11,15)
+ elif k=='frankenia_laevis':
+  for j in range(4):
+   t=j*math.pi/2;end=(25*math.cos(t),-7,18*math.sin(t));stalk(b,(0,-10,0),end,c,.35)
+   for n in range(7):u=(n+1)/8;p=np.array((0,-10,0))*(1-u)+np.array(end)*u;b.ball((p[0],p[1]+1,p[2]),(1.5,.6,2),a)
+   bloom(b,end,5,3,i,W)
+  roots(b,(0,-11,0),c,9,8,14)
+ elif k=='crithmum_maritimum':
+  for j in range(5):
+   t=j*2.4;end=(15*math.cos(t),10+j%2*7,12*math.sin(t));stalk(b,(0,-15,0),end,c,.7)
+   for n in range(3):blade(b,(end[0]*.5,-1,end[2]*.5),(end[0]+(-1)**n*6,7,end[2]+3*n),1.2,a,i,lobes=3,curl=2)
+   for n in range(6):
+    u=n*math.tau/6;p=(end[0]+5*math.cos(u),end[1]+3,end[2]+5*math.sin(u));stalk(b,end,p,a,.17);b.ball(p,(1.6,.8,1.6),i)
+  roots(b,(0,-16,0),c,7,13,12)
+ elif k=='cakile_maritima':
+  leaves_on_stem(b,(0,-16,0),(-8,17,0),5,a,c,10,3)
+  for j in range(5):
+   p=(0,-7+j*6,0);end=(14+j%2*4,-3+j*6,2);stalk(b,p,end,c,.3);b.ball(end,(1.2,3.5,1.2),a);b.ball((end[0],end[1]+4.5,end[2]),(.8,2,.8),i)
+  for j in range(3):bloom(b,(-10+j*5,20,0),4,2.5,i,W)
+  roots(b,(0,-17,0),c,8,10,12)
+ elif k=='crambe_maritima':
+  for j in range(8):
+   t=j*2.4;blade(b,(0,-11,0),(23*math.cos(t),2+j%3*5,21*math.sin(t)),9,a,i,lobes=7,curl=5)
+  b.tube([(0,-12,0),(0,-24,0),(5,-29,3)],2.2,c);roots(b,(0,-18,0),c,7,10,10)
+ elif k=='euphorbia_paralias':
+  for j in range(3):
+   x=(j-1)*13;stalk(b,(0,-18,0),(x,24-j%2*5,0),c,.6)
+   for n in range(14):t=n*2.4;y=-14+n*2.6;blade(b,(x*(y+18)/42,y,0),(x*(y+18)/42+4*math.cos(t),y+5,4*math.sin(t)),1.6,a,i,curl=.7)
+   for n in range(4):t=n*math.pi/2;bloom(b,(x+4*math.cos(t),23-j%2*5,4*math.sin(t)),3,2.3,i,W)
+  roots(b,(0,-19,0),c,7,10,10)
+ elif k=='spergularia_marina':
+  for j in range(5):
+   t=j*2.4;end=(22*math.cos(t),-4,17*math.sin(t));stalk(b,(0,-12,0),end,c,.25)
+   for n in range(5):
+    u=(n+1)/6;p=np.array((0,-12,0))*(1-u)+np.array(end)*u
+    for side in (-1,1):blade(b,p,(p[0]+side*5,p[1]+1,p[2]),.3,a,i,curl=.5)
+   bloom(b,(end[0],end[1]+1,end[2]),5,2.5,i,W)
+  roots(b,(0,-13,0),c,7,9,12)
+ elif k=='lepidium_latifolium':
+  for j in range(5):t=j*2.4;blade(b,(0,-16,0),(18*math.cos(t),-5,15*math.sin(t)),4,a,c,curl=3)
+  stalk(b,(0,-16,0),(0,26,0),c,.6)
+  for j in range(7):
+   t=j*2.4;end=(14*math.cos(t),16+j%3*5,10*math.sin(t));stalk(b,(0,4,0),end,c,.25)
+   for n in range(7):bloom(b,(end[0]+2*math.cos(n),end[1]+n%3,end[2]+2*math.sin(n)),4,1.3,i,W)
+  roots(b,(0,-17,0),c,8,11,13)
+ elif k=='cochlearia_danica':
+  for j in range(9):
+   t=j*2.4;blade(b,(0,-12,0),(15*math.cos(t),-7,13*math.sin(t)),5,a,c,curl=3)
+  for j in range(3):
+   x=(j-1)*10;stalk(b,(0,-10,0),(x,15-j%2*4,0),a,.3)
+   for n in range(6):bloom(b,(x+3*math.cos(n),10+n%3*2-j%2*3,3*math.sin(n)),4,2.1,i,YELLOW)
+  roots(b,(0,-13,0),c,7,10,12)
+ elif k=='lysimachia_maritima':
+  for j in range(4):
+   x=-15+j*10;leaves_on_stem(b,(x,-16,0),(x+2,17-j%2*5,0),6,a,c,4,1.5)
+   for n in range(3):bloom(b,(x+2,0+n*6,2),5,1.8,i,W)
+  b.tube([(-18,-17,0),(20,-17,0)],.7,c);roots(b,(0,-18,0),c,8,8,15)
+ elif k=='honckenya_peploides':
+  for j in range(3):
+   x=-16+j*16;stalk(b,(x,-16,0),(x+2,9+j%2*6,0),c,.6)
+   for n in range(6):
+    yy=-13+n*4
+    for side in (-1,1):blade(b,(x,yy,0),(x+side*5,yy+3,(-1)**n*3),2,a,i,curl=.5)
+   bloom(b,(x+2,12+j%2*6,0),5,3.5,W,YELLOW)
+  b.tube([(-24,-17,0),(24,-17,0)],1,c);roots(b,(0,-17,0),c,10,9,16)
+ elif k=='rhizophora_mangle':
+  b.tube([(0,-8,0),(0,10,0),(3,27,0)],1.5,c)
+  for j in range(7):
+   t=j*math.tau/7;b.tube([(0,2+j%2*4,0),(13*math.cos(t),-11,10*math.sin(t)),(23*math.cos(t),-23,18*math.sin(t))],.9,c)
+  for side in (-1,1):leaves_on_stem(b,(0,12,0),(side*16,27,2),3,a,i,7,3)
+  for x in (-12,12):b.tube([(x,23,2),(x+1,8,2),(x,1,2)],.7,a)
+ elif k=='avicennia_marina':
+  b.tube([(0,-16,0),(0,0,0),(0,23,0)],1.7,c)
+  for j in range(4):leaves_on_stem(b,(0,0,0),(-20+j*13,18+j%2*6,(-1)**j*5),3,a,i,5,2.5)
+  # Pencil pneumatophores are anatomical organs of this tree, not a fence/platform.
+  for j in range(24):
+   t=j*2.4;r=24*math.sqrt((j+.5)/24);x=r*math.cos(t);z=r*.7*math.sin(t);b.tube([(x,-23,z),(x,-17+j%4,z)],.3,c)
+  b.tube([(-24,-24,0),(24,-24,0)],1,c)
+
+def geometry(spec,color,base_parts=None):
+ k=spec.key
+ if k not in DATA:return base_parts
+ b=_Builder(color);n,aa,ii,cc,note=DATA[k];a,i,c=C(aa),C(ii),C(cc)
+ if k in GROUPS['botanical_b07_freshwater']:_aquatic(b,k,a,i,c)
+ elif k in GROUPS['botanical_b07_epiphytes']:_epiphyte(b,k,a,i,c)
+ elif k in GROUPS['botanical_b07_parasites']:_parasite(b,k,a,i,c)
+ else:_halophyte(b,k,a,i,c)
+ if not b.parts:raise ValueError('Missing authored ecology geometry: '+k)
+ parts=b.finish(.20);xyz=np.concatenate([v[:,:3] for (v,ix),co,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
+ for (v,ix),co,m,r in parts:
+  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),co,m,r))
+ return out
--- before/src/decade_botanical_b08_46.py
+++ after/src/decade_botanical_b08_46.py
@@ -0,0 +1,995 @@
+"""b08 work candidate. New identities only; dates/registry are parent-owned.
+First completed geometry domain: 31 genuinely different climbing plants.
+This draft is not a ready declaration or actual GPU completion count.
+"""
+import math
+import numpy as np
+from types import MappingProxyType
+from calendar_catalog import ObjectSpec
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+_ROWS='''
+ancistrocladus_heyneanus|안키스트로클라두스 헤이네아누스|Ancistrocladus heyneanus|hook|47764C|D99B65|62533A|굵어진 갈고리 가지와 한쪽에 모인 길고 광택 나는 잎
+artabotrys_hexapetalus|아르타보트리스 헥사페탈루스|Artabotrys hexapetalus|hook|5A8B47|D7C353|77653D|낚싯바늘 같은 꽃자루와 비틀린 여섯 노랑녹색 화피
+uncaria_guianensis|운카리아 귀아넨시스|Uncaria guianensis|hook|45845F|E0DDB2|82563C|마주난 잎 아래 한 쌍의 굽은 발톱과 둥근 꽃차례
+hugonia_mystax|후고니아 미스탁스|Hugonia mystax|hook|75954C|E1B337|986643|스프링처럼 둥글게 말린 한 쌍의 가지와 노란 오판화
+ gnetum_ula|그네툼 울라|Gnetum ula|twine|3C7758|C45B46|68513C|굵은 목질 덩굴의 마디와 넓은 마주난 잎, 마디진 생식 이삭
+entada_rheedii|엔타다 레에디|Entada rheedii|tendril|5B8C56|945C3D|D9BF87|이회깃꼴 잎과 끝의 갈라진 덩굴손, 매우 큰 마디 꼬투리
+schnella_guianensis|슈넬라 귀아넨시스|Schnella guianensis|tendril|65915E|BF9071|6B503A|납작하게 물결치는 원숭이사다리 줄기와 두 갈래 잎
+ desmoncus_polyacanthos|데스몬쿠스 폴리아칸토스|Desmoncus polyacanthos|cirrus|378B64|BFB77C|6E613D|긴 깃꼴 잎 끝에서 뒤로 굽은 낚싯갈고리형 잎가시
+calamus_rotang|칼라무스 로탕|Calamus rotang|cirrus|7B9A43|D5AA50|89714B|마디와 가시 잎집이 있는 등나무야자 덩굴, 가는 채찍 부속지
+lygodium_japonicum|실고사리|Lygodium japonicum|rachis|4E9B71|B69454|53723F|잎축 자체가 길게 감기며 옆으로 달리는 삼각형 갈라진 소엽
+ gloriosa_superba|글로리오사 수페르바|Gloriosa superba|leaftip|559559|D64735|ECD05A|잎 끝이 덩굴손으로 말리고 뒤로 젖힌 붉고 노란 여섯 화피
+cobaea_scandens|코바이아 스칸덴스|Cobaea scandens|leaflet|618D59|8D6DAD|B4A670|끝 소엽이 갈라진 덩굴손이 되고 녹색 받침 위 큰 보라 종꽃
+bignonia_capreolata|비그노니아 카프레올라타|Bignonia capreolata|adhesive|3F7E54|CC6B31|E1AB50|세 갈래 덩굴손 끝의 흡착판과 한 쌍의 길쭉한 잎, 주황 통꽃
+amphilophium_crucigerum|암필로피움 크루키게룸|Amphilophium crucigerum|adhesive|668C49|D4B571|776344|잎끝 갈라진 흡착 덩굴손과 둥근 잎, 부푼 나무질 삭과
+ dolichandra_unguis_cati|돌리칸드라 운귀스카티|Dolichandra unguis-cati|claw|69A34F|E9CB35|A68E55|세 갈래 고양이발톱 덩굴손과 두 잎, 큰 노란 나팔꽃
+mutisia_spinosa|무티시아 스피노사|Mutisia spinosa|leaftip|829C6E|D47B9B|E8BD6A|갈라진 잎 끝 갈고리와 긴 분홍 방사꽃잎, 원통형 총포
+smilax_aspera|스밀락스 아스페라|Smilax aspera|stipule|548E5B|AC4545|77683F|가시 줄기와 잎자루 양쪽 덩굴손, 심장형 가죽 잎과 붉은 열매
+cissus_sulcicaulis|키수스 술키카울리스|Cissus sulcicaulis|adhesive|418C68|B9686B|61513D|세로 골진 굵은 덩굴과 잎 반대편에 갈라지는 흡착 덩굴손
+serjania_caracasana|세르야니아 카라카사나|Serjania caracasana|tendril|779746|B88F54|D5C193|세 장씩 갈라진 잎, 쌍 덩굴손과 세 날개 시과
+thinouia_scandens|티누이아 스칸덴스|Thinouia scandens|tendril|498661|D2B98D|806C4D|삼출 잎 아래 쌍 덩굴손과 프로펠러 같은 세 날개 열매
+hippocratea_volubilis|히포크라테아 볼루빌리스|Hippocratea volubilis|branch|6B946A|B87160|7B5C41|가지를 감아 잡는 목질 줄기와 넓은 세 날개 삭과
+perianthomega_vellozoi|페리안토메가 벨로조이|Perianthomega vellozoi|petiole|577C69|B48EBC|D4A96B|잎자루 자체가 말려 붙잡는 큰 두 잎과 연보라 통꽃
+omphalea_diandra|옴팔레아 디안드라|Omphalea diandra|twine|558C48|D6C269|BA8F4F|가늘어지는 줄기 끝 감김, 큰 심장형 잎과 목질화된 큰 구형 열매
+mendoncia_coccinea|멘돈키아 코키네아|Mendoncia coccinea|twine|53865D|C9443E|A46B69|털 난 마주난 잎 사이 한 쌍의 붉은 긴 통꽃과 큰 포엽
+congea_tomentosa|콘게아 토멘토사|Congea tomentosa|twine|6F957E|C99AC4|90755B|잔털 잎과 세 장씩 모인 큰 분홍 포엽의 느슨한 꽃차례
+petrea_volubilis|페트레아 볼루빌리스|Petrea volubilis|twine|3C7D67|9274B7|C2A0D0|거친 큰 잎과 길게 늘어진 오각 별꽃받침 사슬
+bomarea_edulis|보마레아 에둘리스|Bomarea edulis|twine|659B56|C76C69|D9BD61|뒤집힌 좁은 잎의 감는 줄기와 옆으로 늘어진 다발 종꽃
+anredera_cordifolia|안레데라 코르디폴리아|Anredera cordifolia|twine|73A356|ECE4BF|B5A172|육질 심장잎 사이 공중 주아와 긴 흰 꽃차례
+pereskia_aculeata|페레스키아 아쿨레아타|Pereskia aculeata|spine|528D60|F0D98E|945E3F|목질 줄기의 굽은 가시, 실제 넓은 잎이 있는 덩굴 선인장
+celastrus_scandens|켈라스트루스 스칸덴스|Celastrus scandens|twine|9DAB50|D3953F|B54539|비틀린 목질 줄기, 노란 껍질 세 갈래가 벌어진 붉은 씨
+manettia_cordifolia|마네티아 코르디폴리아|Manettia cordifolia|twine|467B56|D95741|ECCF6B|길게 감는 가는 줄기와 심장형 잎, 크게 늘어진 붉은 관꽃
+'''
+DATA={v[0]:v[1:] for v in ([p.strip() for p in line.split('|')] for line in _ROWS.strip().splitlines())}
+COLORS=MappingProxyType({k:'#'+v[3] for k,v in DATA.items()})
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_botanical_b08_'+k,'#'+v[3],1,1,10,30,v[6]) for k,v in DATA.items()})
+SOURCE_INFO={k:{'scientific_name':v[1],'theme':'덩굴식물의 부착 방식','climbing_mechanism':v[2]} for k,v in DATA.items()}
+SOURCES=['https://naturalhistory.si.edu/research/botany/research/lianas-and-climbing-plants-neotropics/climbing-mechanisms','https://www.mobot.org/MOBOT/Research/APweb/top/characters.htm','https://www.ipni.org/n/77111925-1','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:71944-1/general-information','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:190299-2/general-information','https://powo.science.kew.org/taxon/63283-1','https://www.rhs.org.uk/plants/2345/bomarea-edulis/details','https://cotram.org/taxa/index.php?clid=0&taxauthid=1&tid=147634']
+GROUPS={'botanical_b08_climbers':list(DATA)}
+def C(s):return tuple((int(s[n:n+2],16)/255.)**2.2 for n in (0,2,4))
+def pose(b,q,pos=(0,0,0),rot=(0,0,0),scale=(1,1,1)):b.parts+=_copy_pose(q.finish(),rot,scale,pos)
+def leaf(b,p,end,w,c,vein,lobes=0,heart=False):
+ p=np.array(p,float);v=np.array(end,float)-p;side=np.cross(v,(0,0,1))
+ if np.linalg.norm(side)<.01:side=np.array((1.,0,0))
+ side/=np.linalg.norm(side);vs=[];mid=[];N=33
+ for back in (False,True):
+  for j,u in enumerate(np.linspace(0,1,N)):
+   r=math.sin(math.pi*u)**.65
+   if heart:r=max(r,.35*(1-u))
+   if lobes:r*=.65+.35*math.cos(u*math.tau*lobes)
+   q=p+v*u+np.array((0,0,2*math.sin(math.pi*u)))
+   if not back:mid.append(q+np.array((0,0,.8)))
+   for t in (-1,0,1):vs.append(q+side*w*r*t+np.array((0,0,(.22 if back else -.22)*r+.6*(1-t*t))))
+ ix=[];off=N*3
+ for j in range(N-1):
+  for n in (0,1):
+   o=j*3+n;ix += [o,o+1,o+3,o+1,o+4,o+3,o+off,o+3+off,o+1+off,o+1+off,o+3+off,o+4+off]
+  for n in (0,2):o=j*3+n;ix += [o,o+3,o+off,o+3,o+3+off,o+off]
+ b.mesh(vs,ix,c);b.tube(mid,.22,vein)
+def veinleaf(b,p,end,w,c,v,n=5,heart=False):
+ leaf(b,p,end,w,c,v,heart=heart);p=np.array(p,float);d=np.array(end)-p;s=np.cross(d,(0,0,1));s/=max(np.linalg.norm(s),.01)
+ for j in range(1,n):
+  u=j/n;q=p+d*u+np.array((0,0,2.8*math.sin(math.pi*u)))
+  for sign in (-1,1):b.tube([q,q+d*.1+sign*s*w*math.sin(math.pi*u)*.85],.13,v)
+def coil(b,p,r,L,c,turns=2,axis='y',thick=.45):
+ x,y,z=p;pts=[]
+ for u in np.linspace(0,turns*math.tau,100):
+  if axis=='y':pts.append((x+r*math.cos(u),y+L*u/(turns*math.tau),z+r*math.sin(u)))
+  else:pts.append((x+L*u/(turns*math.tau),y+r*math.sin(u),z+r*math.cos(u)))
+ b.tube(pts,thick,c)
+def star(b,p,n,r,c,eye):
+ for j in range(n):t=j*math.tau/n;leaf(b,p,(p[0]+r*math.cos(t),p[1]+r*math.sin(t),p[2]),r*.3,c,c)
+ b.ball((p[0],p[1],p[2]+1),(r*.17,r*.17,.5),eye)
+def tube_flower(b,p,end,r,c,lip,petals=5):
+ p=np.array(p,float);v=np.array(end)-p;up=v/np.linalg.norm(v);s=np.cross(up,(0,0,1))
+ if np.linalg.norm(s)<.01:s=np.array((1.,0,0))
+ s/=np.linalg.norm(s);n=np.cross(up,s);vs=[]
+ for u in np.linspace(0,1,35):
+  rr=r*(.18+.82*u*u)
+  for t in np.linspace(0,math.tau,49):vs.append(p+v*u+s*rr*math.cos(t)+n*rr*math.sin(t))
+ ix=[]
+ for j in range(34):
+  for q in range(48):o=j*49+q;ix += [o,o+1,o+49,o+1,o+50,o+49]
+ b.mesh(vs,ix,c)
+ b.tube([np.array(end)+s*r*math.cos(t)+n*r*math.sin(t) for t in np.linspace(0,math.tau,80)],.35,lip,True)
+ b.ball(tuple(np.array(end)-up*2),(r*.6,r*.6,.7),C('674239'))
+def twig(b,p,end,c,r=1):b.tube([p,((p[0]+end[0])*.5+2,(p[1]+end[1])*.5,(p[2]+end[2])*.5),end],r,c)
+def finish(b,rot=(0,0,0)):
+ parts=_copy_pose(b.finish(),rot);xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);sc=66/max(hi-lo);mid=(lo+hi)/2
+ return [((np.column_stack(((v[:,:3]-mid)*sc,v[:,3:])).astype('f4'),ix),c,m,r) for (v,ix),c,m,r in parts]
+
+def _climber(b,k,a,i,c):
+ if k=='ancistrocladus_heyneanus':
+  twig(b,(-18,-22,0),(7,7,0),c,2)
+  for j in range(3):
+   p=(-6+j*6,-7+j*9,0);b.tube([p,(p[0]+9,p[1]+5,0),(p[0]+11,p[1]+11,0),(p[0]+6,p[1]+13,0),(p[0]+3,p[1]+10,0)],1.4,i)
+  for j in range(4):veinleaf(b,(0,0+j*3,0),(-22+j*8,25+j%2*5,1),4,a,i)
+ elif k=='artabotrys_hexapetalus':
+  twig(b,(-18,-20,0),(13,15,0),c,1.5)
+  for p,end in [((-10,-10,0),(-26,2,0)),((1,1,0),(24,5,0)),((10,12,0),(6,30,0))]:veinleaf(b,p,end,5,a,c)
+  b.tube([(0,0,0),(-5,9,1),(-12,9,2),(-15,3,2),(-11,0,2)],1.1,c)
+  for j in range(6):t=j*math.tau/6;leaf(b,(-14,3,4),(-14+15*math.cos(t),3+15*math.sin(t),4),2.1,i,c)
+ elif k=='uncaria_guianensis':
+  twig(b,(0,-23,0),(0,23,0),c,1.3)
+  for y in (-12,5):
+   for side in (-1,1):
+    veinleaf(b,(0,y,0),(side*23,y+11,0),6,a,C('A2B875'));b.tube([(side*2,y-2,0),(side*7,y-7,1),(side*10,y-5,2)],.9,c)
+  b.ball((5,24,0),(5,5,4),i)
+  for j in range(35):t=j*2.4;r=4*math.sqrt((j+.5)/35);b.tube([(5,24,0),(5+r*math.cos(t),24+r*math.sin(t),4)],.3,i)
+ elif k=='hugonia_mystax':
+  twig(b,(-12,-20,0),(6,20,0),c,1.8)
+  for side in (-1,1):
+   b.tube([(0,-4,0),(side*9,0,0)],1.2,c);coil(b,(side*13,2,0),4,0,i,1.4,'y',.85)
+   veinleaf(b,(0,9,0),(side*21,22,0),5,a,c)
+  star(b,(0,26,4),5,8,i,C('A36A2E'))
+ elif k=='gnetum_ula':
+  coil(b,(0,-22,0),7,42,c,1.2,thick=2.5)
+  for j in range(3):
+   y=-14+j*13
+   for side in (-1,1):veinleaf(b,(0,y,3),(side*20,y+10,3),6.5,a,C('A6B46C'))
+  for y in (-8,10):
+   b.tube([(9,y,5),(18,y+3,5)],1,i)
+   for j in range(5):b.ring((11+j*1.6,y+1+j*.35,5),1,.5,i)
+ elif k=='entada_rheedii':
+  # Huge articulated pod, a complete living climber's attached fruit, not a second raw crop.
+  twig(b,(-15,-2,-1),(16,20,0),c,1.1)
+  for y in (3,14):
+   b.tube([(-5,y,0),(-24,y+9,0)],.55,a)
+   for j in range(5):
+    p=(-8-j*3,y+2+j,0)
+    for side in (-1,1):leaf(b,p,(p[0]+side*4,p[1]+4,0),1.4,a,c)
+  b.tube([(10,15,0),(18,25,0)],.6,a);coil(b,(20,27,0),3,0,a,1.5)
+  for j in range(5):b.ball((-13+j*8,-12+j*.8,2),(4.5,7,2),i);b.tube([(-17+j*8,-6+j*.8,3),(-9+j*8,-6+j*.8,3)],.5,c)
+ elif k=='schnella_guianensis':
+  for j in range(35):u=j/34;x=-22+44*u;y=5*math.sin(u*math.pi*5);b.box((x,y,0),(2,6,2),c,-.4*math.cos(u*math.pi*5))
+  twig(b,(14,0,0),(9,19,0),c,.8)
+  for side in (-1,1):leaf(b,(9,18,0),(9+side*9,31,1),5,a,i,heart=True)
+  coil(b,(-15,10,0),4,4,i,1.5,thick=.55)
+ elif k=='desmoncus_polyacanthos':
+  b.tube([(-19,-22,0),(-5,-7,0),(10,8,0),(22,23,0)],.9,c)
+  for j in range(6):
+   x=-15+j*4;y=-17+j*4
+   for side in (-1,1):leaf(b,(x,y,0),(x+side*15,y+12,0),1.5,a,i)
+  for j in range(4):
+   x=9+j*4;y=8+j*4
+   for side in (-1,1):b.tube([(x,y,0),(x+side*5,y+6,0),(x+side*8,y+3,1),(x+side*6,y,1)],.55,i)
+ elif k=='calamus_rotang':
+  b.tube([(-12,-25,0),(-7,-8,0),(-10,8,0),(-5,24,0)],2.2,c)
+  for j in range(4):
+   x=-10+j%2*3;y=-20+j*13;b.ring((x,y,0),2.7,.6,i)
+   for side in (-1,1):b.tube([(x,y,0),(x+side*6,y-4,2)],.55,i)
+  for j in range(6):leaf(b,(-7,9+j*2,0),(10+j*3,11+j*4,0),1.8,a,i)
+  b.tube([(-6,-3,0),(11,1,0),(22,-5,0),(27,2,0)],.6,c)
+  for x,y in [(12,0),(18,-2),(23,-3)]:b.tube([(x,y,0),(x-2,y-4,1)],.4,i)
+ elif k=='lygodium_japonicum':
+  coil(b,(0,-22,0),6,46,c,1.5,thick=.75)
+  for j in range(5):
+   y=-16+j*9;side=(-1)**j;twig(b,(0,y,3),(side*21,y+7,3),a,.45)
+   for n in range(4):
+    x=side*(4+n*4);yy=y+1+n
+    for s in (-1,1):leaf(b,(x,yy,3),(x+side*4,yy+s*6,3),2.1,a,i,lobes=2)
+ elif k=='gloriosa_superba':
+  b.tube([(-4,-22,0),(1,-2,0),(-5,18,0)],.8,c)
+  for j in range(4):
+   y=-17+j*10;side=(-1)**j;leaf(b,(0,y,0),(side*19,y+9,0),3.5,a,C('B3C778'));coil(b,(side*20,y+11,0),2.5,1,a,1.25,thick=.35)
+  for j in range(6):
+   t=j*math.tau/6;p=(-5,19,2);end=(-5+13*math.cos(t),19+13*math.sin(t),3);leaf(b,p,end,2.3,i,c,lobes=4);leaf(b,p,(-5+8*math.cos(t),19+8*math.sin(t),4),1.2,c,c)
+  for j in range(6):t=j*math.tau/6;b.tube([(-5,19,3),(-5+9*math.cos(t),19+5*math.sin(t),8)],.3,c)
+ elif k=='cobaea_scandens':
+  b.tube([(-11,-24,0),(-3,-4,0),(-8,17,0)],.9,c)
+  for y in (-15,-2):
+   for side in (-1,1):leaf(b,(-5,y,0),(-5+side*17,y+8,0),4.8,a,c)
+  for side in (-1,1):coil(b,(-6+side*8,21,0),3,2,c,1.3,thick=.5)
+  tube_flower(b,(6,9,0),(15,-6,9),9,i,c)
+  for j in range(5):t=j*math.tau/5;leaf(b,(6,9,0),(6+9*math.cos(t),9+9*math.sin(t),2),2.5,a,c)
+ elif k in ('bignonia_capreolata','amphilophium_crucigerum','dolichandra_unguis_cati'):
+  if k=='bignonia_capreolata':
+   b.tube([(-18,-22,0),(-1,-4,0),(13,18,0)],1,c)
+   for x,y,side in [(-10,-14,-1),(-10,-14,1),(6,8,-1),(6,8,1)]:veinleaf(b,(x,y,0),(x+side*13,y+10,0),4.5,a,c)
+   for p,end in [((0,4,2),(-7,16,9)),((10,10,2),(22,14,10))]:tube_flower(b,p,end,5,i,c)
+   origin=(-8,-4,1)
+  elif k=='amphilophium_crucigerum':
+   b.tube([(-13,-20,0),(-6,0,0),(4,23,0)],1.5,c)
+   for side in (-1,1):leaf(b,(-5,1,0),(side*24,16,0),8,a,i,heart=True)
+   b.ball((11,-13,1),(7,10,5),i)
+   for j in range(6):t=j*math.tau/6;b.tube([(11+5*math.cos(t),-21,1+4*math.sin(t)),(11+7*math.cos(t),-13,1+5*math.sin(t)),(11+5*math.cos(t),-5,1+4*math.sin(t))],.4,c)
+   origin=(2,22,0)
+  else:
+   b.tube([(-16,-23,0),(-8,-3,0),(2,23,0)],1,a)
+   for side in (-1,1):leaf(b,(-9,-5,0),(-9+side*15,3,0),3.5,a,c)
+   tube_flower(b,(0,8,0),(16,15,10),10,i,c);origin=(-8,-3,1)
+  b.tube([origin,(origin[0]+9,origin[1]+4,0)],.5,c)
+  for j in range(3):
+   x=origin[0]+10+j*4;y=origin[1]+5+j*3
+   if k=='dolichandra_unguis_cati':b.tube([(origin[0]+9,origin[1]+4,0),(x+3,y+4,1),(x+5,y,1)],.55,c)
+   else:b.tube([(origin[0]+9,origin[1]+4,0),(x,y,0),(x+2,y+4,0)],.45,c);b.ball((x+2,y+4,.5),(1.4,1.4,.45),i)
+ elif k=='mutisia_spinosa':
+  b.tube([(-10,-22,0),(-2,-5,0),(5,20,0)],1,c)
+  for j in range(4):
+   y=-15+j*9;side=(-1)**j;leaf(b,(-5,y,0),(side*19,y+7,0),2.2,a,c,lobes=3);coil(b,(side*21,y+9,0),2,0,c,1,thick=.35)
+  b.profile([(0,0),(3,0),(4,8),(0,8)],(5,15,0),a)
+  for j in range(12):t=j*math.tau/12;leaf(b,(5,23,3),(5+14*math.cos(t),23+14*math.sin(t),3),1.2,i,c)
+ elif k=='smilax_aspera':
+  b.tube([(-16,-22,0),(-6,-3,0),(13,22,0)],1,c)
+  for j in range(5):
+   y=-17+j*9;x=-12+j*5;side=(-1)**j;veinleaf(b,(x,y,0),(x+side*13,y+13,1),6,a,C('B4BE75'),heart=True);b.tube([(x,y,0),(x-3,y-1,3)],.55,c)
+  for side in (-1,1):coil(b,(6+side*7,14,0),3,2,c,1.5,thick=.35)
+  for j in range(8):t=j*2.4;b.ball((18+5*math.cos(t),-9+5*math.sin(t),3),(2.5,2.5,2.2),i)
+ elif k=='cissus_sulcicaulis':
+  b.tube([(-17,-20,0),(-9,0,0),(8,23,0)],2,c)
+  for off in (-1.2,1.2):b.tube([(-17+off,-20,1.4),(-9+off,0,1.4),(8+off,23,1.4)],.3,i)
+  for side in (-1,1):veinleaf(b,(-8,-1,0),(-8+side*20,14,0),6.5,a,c)
+  for j in range(3):
+   x=5+j*5;y=-4+j*4;b.tube([(-8,-4,0),(x,y,0),(x+4,y+7,0)],.5,i);b.ball((x+4,y+7,1),(1.6,1.6,.5),i)
+ elif k in ('serjania_caracasana','thinouia_scandens'):
+  diagonal=k=='thinouia_scandens';twig(b,(-17,-23,0),(10,21,0),c,1)
+  for j in range(2):
+   x=-8+j*8;y=-11+j*17
+   for n in range(3):t=(n-1)*.8;leaf(b,(x,y,0),(x+13*math.sin(t),y+14*math.cos(t),0),3.5,a,c,lobes=2 if not diagonal else 0)
+   for side in (-1,1):coil(b,(x+side*8,y-4,0),2.5,0,i,1.2,thick=.35)
+  p=(18,-12,4) if diagonal else (-19,18,4)
+  for j in range(3):t=j*math.tau/3+(.3 if diagonal else 0);leaf(b,p,(p[0]+12*math.cos(t),p[1]+12*math.sin(t),p[2]),4,i,c)
+ elif k=='hippocratea_volubilis':
+  b.tube([(-24,-16,0),(-13,-7,0),(-2,0,1),(11,4,2),(18,14,2),(10,22,2)],1.4,c)
+  for p,end in [((-12,-6,0),(-22,10,1)),((0,0,1),(6,19,2)),((16,9,2),(28,23,2))]:leaf(b,p,end,4.8,a,c)
+  for j in range(3):t=j*math.tau/3;leaf(b,(12,-12,2),(12+12*math.cos(t),-12+12*math.sin(t),2),6,i,c)
+ elif k=='perianthomega_vellozoi':
+  b.tube([(-14,-23,0),(-3,-7,0),(7,18,0)],1,c)
+  for side in (-1,1):
+   coil(b,(side*7,0,0),3,4,c,1,thick=.7);veinleaf(b,(side*9,3,0),(side*25,19,1),7,a,c)
+  tube_flower(b,(3,13,0),(2,30,8),6,i,C('D9BBDF'));tube_flower(b,(10,14,0),(21,27,9),5,i,C('D9BBDF'))
+ elif k=='omphalea_diandra':
+  coil(b,(-3,-20,0),7,40,c,1,thick=1.7)
+  for p,end in [((-4,-10,0),(-25,7,0)),((0,4,1),(23,18,1))]:veinleaf(b,p,end,10,a,i,heart=True)
+  b.ball((13,-13,2),(8,8,7),i);b.ring((13,-13,2),7,.35,c,axis='z')
+ elif k=='mendoncia_coccinea':
+  b.tube([(-7,-23,0),(-10,-5,0),(0,10,0),(11,26,0)],1,c)
+  for y in (-12,9):
+   for side in (-1,1):veinleaf(b,(-4,y,0),(-4+side*17,y+9,0),6,a,c)
+  for x,y in [(1,0),(12,16)]:
+   for side in (-1,1):leaf(b,(x,y,2),(x+side*4,y+8,3),2,c,i)
+   tube_flower(b,(x,y+5,3),(x+10,y-8,7),3.3,i,c)
+ elif k=='congea_tomentosa':
+  b.tube([(-17,-23,0),(-7,-7,0),(1,11,0),(12,22,0)],1.3,c)
+  veinleaf(b,(-9,-9,0),(-26,5,0),7,a,c);veinleaf(b,(-4,0,0),(15,4,0),6,a,c)
+  for j in range(9):
+   t=j*2.4;r=10*math.sqrt((j+.5)/9);p=(5+r*math.cos(t),19+r*math.sin(t),3)
+   for n in range(3):tt=n*math.tau/3;leaf(b,p,(p[0]+6*math.cos(tt),p[1]+6*math.sin(tt),3),2.1,i,c)
+ elif k=='petrea_volubilis':
+  twig(b,(-17,16,0),(20,12,0),c,1.5)
+  for x,side in [(-13,-1),(15,1)]:veinleaf(b,(x,15,0),(x+side*10,31,0),7,a,c)
+  b.tube([(-1,16,0),(1,-3,0),(-4,-23,0)],.7,c)
+  for j in range(7):
+   y=10-j*5;side=(-1)**j;p=(side*6,y,3);b.tube([(0,y+1,0),p],.45,c);star(b,p,5,7,i,C('52457C'))
+ elif k=='bomarea_edulis':
+  b.tube([(-19,-22,0),(-9,-3,0),(-14,18,0),(1,26,0)],1,c)
+  for j in range(5):
+   x=-15+j%2*7;y=-15+j*8;leaf(b,(x,y,0),(x+(-1)**j*14,y+7,0),2.8,a,c)
+  for j in range(6):
+   x=2+j*4;y=9-j%2*5;b.tube([(0,25,0),(x,16,0),(x,y+8,0)],.5,c);tube_flower(b,(x,y+8,0),(x,y,7),3.7,i,c)
+ elif k=='anredera_cordifolia':
+  coil(b,(-5,-22,0),5,43,c,1.15,thick=.8)
+  for j in range(4):
+   y=-16+j*11;side=(-1)**j;leaf(b,(-5,y,0),(-5+side*18,y+10,0),6,a,c,heart=True);b.ball((-3,y,3),(2.7,3.5,2.5),c)
+  b.tube([(0,15,0),(13,8,0),(23,-11,0)],.7,c)
+  for j in range(32):t=j*2.4;x=13+j*.3;y=7-j*.55;star(b,(x+2*math.cos(t),y,2+2*math.sin(t)),5,1.6,i,c)
+ elif k=='pereskia_aculeata':
+  b.tube([(-15,-22,0),(-9,-4,0),(1,8,0),(15,20,0)],2,c)
+  for j in range(5):
+   x=-13+j*6;y=-16+j*8;side=(-1)**j;leaf(b,(x,y,0),(x+side*14,y+8,0),4.5,a,C('A6B970'));b.tube([(x,y,0),(x+3,y-2,4),(x+1,y-5,4)],.7,c)
+  for j in range(8):t=j*math.tau/8;leaf(b,(15,20,3),(15+9*math.cos(t),20+9*math.sin(t),3),2.4,i,c)
+ elif k=='celastrus_scandens':
+  coil(b,(0,-22,0),7,42,c,1,thick=1.8)
+  for j in range(3):
+   y=-13+j*14;leaf(b,(0,y,2),((-1)**j*20,y+9,2),5,a,i)
+  for j in range(6):
+   x=-15+j*6;y=18+j%2*7;b.tube([(0,12,0),(x,y,2)],.4,c);b.ball((x,y,3),(2.8,2.8,2.8),c)
+   for n in range(3):t=n*math.tau/3;leaf(b,(x,y,3),(x+5*math.cos(t),y+5*math.sin(t),4),2,i,c)
+ elif k=='manettia_cordifolia':
+  coil(b,(-8,-22,0),5,44,c,1.3,thick=.7)
+  for j in range(4):
+   y=-15+j*11;side=(-1)**j;leaf(b,(-7,y,0),(-7+side*14,y+8,0),4,a,c,heart=True)
+  for x,y in [(2,17),(10,3),(0,-10)]:
+   b.tube([(-5,y+4,0),(x,y+6,2)],.4,c);tube_flower(b,(x,y+6,2),(x+9,y-7,7),3.3,i,C('F1CA64'))
+
+def geometry(spec,color,base_parts=None):
+ k=spec.key
+ if k not in DATA:return base_parts
+ v=DATA[k];a,i,c=map(C,v[3:6]);b=_Builder(color);_climber(b,k,a,i,c)
+ if not b.parts:raise ValueError('Missing actual b08 geometry: '+k)
+ return finish(b,(.08,-.12,0))
+
+# The same accepted species never becomes a second subject through a different organ.
+_CARNIVORE_ROWS='''
+sarracenia_purpurea|사라세니아 푸르푸레아|Sarracenia purpurea|pitfall|914A65|76A861|D5AD83|낮고 짧은 배불뚝 항아리 잎과 펼쳐진 세로 후드
+sarracenia_psittacina|사라세니아 프시타키나|Sarracenia psittacina|pitfall|A64D4E|DBBA83|6F9A52|땅을 따라 누운 관 끝의 앵무새 머리형 돔과 작은 옆 입구
+sarracenia_flava|사라세니아 플라바|Sarracenia flava|pitfall|B9C24C|B27848|608D4A|매우 넓게 벌어진 긴 깔때기와 위로 열린 큰 후드
+sarracenia_leucophylla|사라세니아 레우코필라|Sarracenia leucophylla|pitfall|ECDFC9|9A4567|6A9755|깔때기 윗부분의 큰 흰 창과 붉은 그물 능선, 물결치는 후드
+ darlingtonia_californica|달링토니아 캘리포니카|Darlingtonia californica|cobra|709F50|D1C474|9A5F49|굽어 부푼 코브라 머리 아래 작은 입과 두 갈래 물고기꼬리
+heliamphora_nutans|헬리암포라 누탄스|Heliamphora nutans|spoon|A56B72|B6AD61|668D55|위가 열려 비스듬히 잘린 원뿔 관과 작은 꿀숟가락
+cephalotus_follicularis|세팔로투스 폴리쿨라리스|Cephalotus follicularis|ribpitcher|8E536A|B8AA70|6F975A|굵은 세 능선의 짧은 항아리, 톱니 입술과 덮개 및 보통 잎
+ drosophyllum_lusitanicum|드로소필룸 루시타니쿰|Drosophyllum lusitanicum|adhesive|9DAF54|D5C267|8C7347|한쪽으로 말리는 가늘고 긴 잎의 붉은 끝 점액샘
+byblis_gigantea|비블리스 기간테아|Byblis gigantea|adhesive|83AB6C|B98ACA|D0C9B3|분지하는 직립 줄기와 사방으로 뻗은 둥근 끈끈이 잎
+roridula_gorgonias|로리둘라 고르고니아스|Roridula gorgonias|resin|6F9455|D5A1AD|B49169|목질 가지 끝의 긴 좁은 수지샘 잎과 분홍 오판화
+roridula_dentata|로리둘라 덴타타|Roridula dentata|resin|A4AA70|D9B2A9|956E50|크게 갈라진 톱니 잎의 수지샘과 낮게 퍼지는 목질 분지
+triphyophyllum_peltatum|트리피오필룸 펠타툼|Triphyophyllum peltatum|adhesive|7D9B50|B5765F|D1B07B|생활사 중 생기는 매우 긴 끈끈이 포획잎과 평범한 넓은 잎
+philcoxia_minensis|필코시아 미넨시스|Philcoxia minensis|subterranean|83A858|A895CB|D2BB8A|모래 아래의 작고 둥근 끈끈이 잎과 지상으로 나온 작은 꽃
+pinguicula_vallisneriifolia|핑귀큘라 발리스네리이폴리아|Pinguicula vallisneriifolia|ribbon|7EAD62|C5BAD8|B3BC8C|바위 벽에서 아래로 늘어지는 아주 긴 리본형 끈끈이 잎
+pinguicula_gypsicola|핑귀큘라 깁시콜라|Pinguicula gypsicola|linear|95AC76|AA81C2|DBCFB5|중앙에서 사방으로 뻗는 가늘고 긴 손가락형 포획잎
+pinguicula_grandiflora|핑귀큘라 그란디플로라|Pinguicula grandiflora|rolledleaf|92AC59|876AB8|E8DCBC|넓고 낮은 잎의 안으로 말린 가장자리와 큰 입술형 꽃
+pinguicula_laxifolia|핑귀큘라 락시폴리아|Pinguicula laxifolia|hanging|79A57C|B2A0C9|D3C8AD|가느다란 잎자루 끝에 달린 넓은 아래처진 잎과 섬세한 꽃대
+pinguicula_moctezumae|핑귀큘라 목테수마이|Pinguicula moctezumae|strap|8EAE6C|CB82A5|E7C9C5|홈을 따라 접힌 매우 긴 선형 잎과 옆으로 뻗은 분홍 꽃
+utricularia_vulgaris|통발|Utricularia vulgaris|bladder|71974A|D4BB42|9B7A4B|빗살 수중 잎 사이 작은 입문이 달린 타원 포획낭
+utricularia_sandersonii|우트리쿨라리아 산데르소니|Utricularia sandersonii|bladder|8CB474|DDE0E2|ABBCBA|작은 지상 잎과 두 토끼귀가 선 꽃, 땅속 가는 포획낭
+utricularia_quelchii|우트리쿨라리아 퀠키이|Utricularia quelchii|bladder|4E9679|CF615A|DFC0AE|길쭉한 타원 잎과 붉은 큰 입술꽃, 아래로 처진 포획낭줄기
+utricularia_nelumbifolia|우트리쿨라리아 넬룸비폴리아|Utricularia nelumbifolia|bladder|3F9F7D|A692D1|BFB4DA|줄기가 중앙에 붙은 큰 방패잎과 물속의 포획낭
+utricularia_reniformis|우트리쿨라리아 레니포르미스|Utricularia reniformis|bladder|78A873|AD87C6|D8C2D9|중앙이 패인 큰 콩팥잎과 짧은 뿌리줄기 포획낭, 보라꽃
+utricularia_multifida|우트리쿨라리아 물티피다|Utricularia multifida|bladder|799966|D69EBA|C6BB9D|갈라진 가는 지상 잎과 넓은 치마형 꽃, 작고 단단한 포획낭
+utricularia_humboldtii|우트리쿨라리아 훔볼티이|Utricularia humboldtii|bladder|568C7F|B598CC|AD9B72|위로 선 넓은 긴 잎과 굵은 주행줄기, 대표적으로 큰 포획낭
+utricularia_alpina|우트리쿨라리아 알피나|Utricularia alpina|bladder|719F56|EEE9D7|DABF64|두꺼운 타원 잎과 저장 덩이줄기, 큰 흰 입술꽃과 작은 포획낭
+ genlisea_aurea|겐리세아 아우레아|Genlisea aurea|corkscrew|8CA960|D3B83F|C2BA8A|지상 작은 로제트 아래 갈라져 나선으로 이어지는 포획잎
+ genlisea_violacea|겐리세아 비올라케아|Genlisea violacea|corkscrew|6FA374|A484C4|B8B698|마디진 주행줄기에 달린 가는 이중 나선 포획관과 보라 입술꽃
+aldrovanda_vesiculosa|알드로반다 베시쿨로사|Aldrovanda vesiculosa|snap|A6A64F|815845|D4C896|떠 있는 줄기의 돌려난 작은 조개형 덫과 긴 감각털
+triantha_occidentalis|트리안타 옥키덴탈리스|Triantha occidentalis|scape|72996A|EEE8D4|D1B56F|검 모양 바닥 잎과 꽃대에만 빽빽하게 붙은 끈끈한 샘털
+saxifraga_candelabrum|삭시프라가 칸델라브룸|Saxifraga candelabrum|glandbranch|72946F|EEE2C6|B39266|작게 갈라진 바닥 잎과 촛대처럼 분지한 끈끈한 꽃차례
+'''
+for _v in ([p.strip() for p in ln.split('|')] for ln in _CARNIVORE_ROWS.strip().splitlines()):DATA[_v[0]]=_v[1:]
+GROUPS['botanical_b08_carnivores']=[ln.split('|')[0].strip() for ln in _CARNIVORE_ROWS.strip().splitlines()]
+SOURCES+=['https://www.kew.org/kew-gardens/whats-in-the-gardens/carnivorous-plants','https://conservatory.ucdavis.edu/collections/carnivorous','https://academic.oup.com/plphys/article/190/1/44/6590657','https://pmc.ncbi.nlm.nih.gov/articles/PMC3268334/','https://pmc.ncbi.nlm.nih.gov/articles/PMC8379919/','https://www.nature.com/articles/s41467-026-75288-y']
+
+def pitcher(b,pos,h,rb,rt,c,inside,hood=0,rim=.6,tilt=0,teeth=False):
+ q=_Builder(c);q.profile([(0,0),(rb,0),(rb*1.2,h*.35),(rt,h),(rt-rim,h),(max(.5,rb-rim),h*.2),(0,h*.13)],color=c)
+ q.profile([(0,h*.14),(max(.5,rb-rim),h*.2),(rt-rim,h-.3),(rt-rim-.3,h-.3),(max(.3,rb-rim-.3),h*.23),(0,h*.18)],color=inside)
+ q.ring((0,h,0),rt,.45,inside)
+ if hood>0:leaf(q,(0,h,-rt),(0,h+hood,rt*.3),rt*.9,c,inside)
+ if hood<0:
+  q.tube([(0,h,-rt),(0,h+5,-rt)],.6,c);q.ball((0,h+6,-rt+1),(2.6,1.4,2),inside)
+ if teeth:
+  for j in range(15):t=j*math.tau/15;q.tube([(rt*math.cos(t),h,rt*math.sin(t)),((rt-.9)*math.cos(t),h-1.7,(rt-.9)*math.sin(t))],.25,inside)
+ pose(b,q,pos,(.35,0,tilt))
+def bladder(b,p,r,c,detail,door=True):
+ b.ball(p,(r,r*.85,r*.65),c)
+ x,y,z=p;b.ring((x+r*.4,y,z+r*.55),r*.38,.2,detail,axis='z')
+ if door:
+  for sign in (-1,1):b.tube([(x+r*.4,y,z+r*.8),(x+r*.6,y+sign*r*.7,z+r*.9),(x+r*1.2,y+sign*r,z+r*.8)],.15,detail)
+def gland(b,p,c,r=.32):
+ b.tube([p,(p[0],p[1],p[2]+1)],.12,c);b.ball((p[0],p[1],p[2]+1.2),(r,r,r),C('DBC699'))
+def sticky_leaf(b,p,end,w,c,vein,**kw):
+ leaf(b,p,end,w,c,vein,**kw);p=np.array(p,float);v=np.array(end)-p
+ for u in np.linspace(.15,.9,9):
+  q=p+v*u+np.array((0,0,2*math.sin(math.pi*u)+.8));gland(b,tuple(q),vein,.22)
+def _carnivore(b,k,a,i,c):
+ if k=='sarracenia_purpurea':
+  for pos,h,r0,rt,tilt in [((-12,-18,0),19,4,7,.7),((5,-19,-3),24,4,7,-.2),((17,-13,3),17,3,5,-.6)]:pitcher(b,pos,h,r0,rt,a,i,9,tilt=tilt)
+  for j in range(9):t=j*2.4;leaf(b,(0,-20,-4),(12*math.cos(t),-12+7*math.sin(t),-4),2.7,c,i)
+ elif k=='sarracenia_psittacina':
+  for j in range(4):
+   q=_Builder(a);q.tube([(0,0,0),(10,0,0),(20,1,0)],2.8,a);q.ball((22,2,0),(5.5,5,4.5),a);q.ball((20,-.5,4),(2.2,1.8,.5),C('4A3D2D'));q.ring((20,-.5,4.4),2.1,.4,i,axis='z');pose(b,q,(-11,-7+j*3,0),(0,0,-.7+j*.5))
+ elif k=='sarracenia_flava':
+  pitcher(b,(-7,-24,0),43,2,9,a,i,12,tilt=.17)
+  leaf(b,(8,-24,-3),(18,17,-3),3.7,c,i)
+  b.tube([(-6,-21,5),(-4,1,6),(-7,18,8)],.6,i)
+ elif k=='sarracenia_leucophylla':
+  pitcher(b,(-4,-24,0),39,2.6,8,a,i,10,tilt=-.15)
+  for j in range(12):
+   t=j*math.tau/12;pts=[]
+   for u in np.linspace(0,1,30):r=3+5*u;pts.append((-4+r*math.cos(t),-1+16*u,r*math.sin(t)))
+   b.tube(pts,.28,i)
+  for y in (2,7,12):b.ring((-4,y,0),4+y*.25,.23,i)
+  leaf(b,(7,-23,-4),(20,2,-4),4,c,i)
+ elif k=='darlingtonia_californica':
+  b.tube([(-4,-23,0),(-6,0,0),(-1,16,0),(9,20,1),(16,15,2)],4,a);b.ball((11,17,1),(10,8,8),a)
+  b.ball((14,12,7),(4,2.8,.8),C('526342'));b.ring((14,12,8),3.4,.5,i,axis='z')
+  for side in (-1,1):leaf(b,(14,12,7),(14+side*7,-2,9),2.3,c,i)
+  for j in range(14):t=j*2.4;b.ball((10+7*math.cos(t),18+4*math.sin(t),7),(1.2,.8,.3),i)
+ elif k=='heliamphora_nutans':
+  for p,h,tilt in [((-9,-22,0),35,.25),((10,-20,-4),26,-.4)]:
+   pitcher(b,p,h,2.8,7,a,c,-1,tilt=tilt)
+ elif k=='cephalotus_follicularis':
+  for j,(x,y,h) in enumerate([(-14,-19,17),(4,-20,23),(17,-17,13)]):
+   pitcher(b,(x,y,0),h,4,5,a,i,7,teeth=True,tilt=(j-1)*-.3)
+   for t in (0,2.1,4.2):b.tube([(x+4*math.cos(t),y,4*math.sin(t)),(x+5*math.cos(t),y+h*.6,5*math.sin(t)),(x+5*math.cos(t),y+h,5*math.sin(t))],.7,c)
+  leaf(b,(0,-21,-5),(-18,-3,-5),6,c,i)
+ elif k in ('drosophyllum_lusitanicum','byblis_gigantea','roridula_gorgonias','roridula_dentata','triphyophyllum_peltatum'):
+  if k=='drosophyllum_lusitanicum':
+   for j in range(7):
+    t=-1.2+j*.4;end=(25*math.sin(t),-18+40*math.cos(t),0);leaf(b,(0,-20,0),end,.9,a,c)
+    for n in range(12):u=(n+.5)/12;gland(b,(end[0]*u,-20+(end[1]+20)*u,2),i,.35)
+   coil(b,(3,24,0),2.5,0,a,1.1,thick=.3)
+  elif k=='byblis_gigantea':
+   for p,end in [((0,-23,0),(-5,24,0)),((0,-10,0),(-18,11,0)),((-2,0,0),(17,21,0))]:
+    twig(b,p,end,c,.75)
+    for j in range(5):
+     u=(j+.5)/5;q=np.array(p)*(1-u)+np.array(end)*u
+     for side in (-1,1):
+      leaf(b,q,q+np.array((side*10,4,0)),.55,a,c)
+      for v in (.3,.6,.9):gland(b,(q[0]+side*10*v,q[1]+4*v,1.2),i,.25)
+   star(b,(12,26,4),5,5,i,c)
+  elif k.startswith('roridula'):
+   dent=k=='roridula_dentata';twig(b,(-12,-22,0),(7,18,0),c,1.8);twig(b,(-4,-7,0),(-17,11,0),c,1.2)
+   for j in range(9):
+    x=-5+j%3*5;y=-6+j//3*11;side=(-1)**j;end=(x+side*(14 if dent else 10),y+8,0);leaf(b,(x,y,0),end,2.4 if dent else .8,a,c,lobes=3 if dent else 0)
+    for n in range(6):u=(n+.5)/6;gland(b,(x+(end[0]-x)*u,y+8*u,2),i,.3)
+   star(b,(7,23,3),5,5,i,c)
+  else:
+   leaf(b,(-13,-20,0),(-23,9,0),7,a,c);leaf(b,(-7,-20,0),(3,10,0),5,a,c)
+   pts=[(-4,-20,0),(8,-5,0),(18,15,0),(20,28,0)];b.tube(pts,.6,a)
+   for j in range(25):u=(j+.5)/25;gland(b,(-4+24*u,-20+48*u,1),i,.4)
+   b.tube([(20,28,0),(23,30,0),(26,25,0)],.5,a)
+ elif k=='philcoxia_minensis':
+  # Open sand profile is the real habitat cross-section, no decorative stand.
+  b.wedge([(-22,-9),(21,-7),(19,9),(-21,8)],5,c,y=-13)
+  for j in range(7):
+   t=j*2.4;x=14*math.cos(t);y=-12+j%3*4;b.tube([(0,-9,0),(x,y,5)],.35,a);b.ball((x,y,6),(3.5,3.5,.6),a)
+   for n in range(5):gland(b,(x+math.cos(n)*2,y+math.sin(n)*2,7),i,.2)
+  twig(b,(0,-8,0),(3,24,0),a,.55);star(b,(3,25,3),5,6,i,C('E0D7B7'))
+ elif k.startswith('pinguicula'):
+  if k.endswith('vallisneriifolia'):
+   for j in range(6):sticky_leaf(b,(0,20,0),(-16+j*6,-22-j%2*4,3),2.3,a,c)
+   p=(0,20,0);end=(16,26,2)
+  elif k.endswith('gypsicola'):
+   for j in range(17):t=j*2.4;sticky_leaf(b,(0,-7,0),(23*math.cos(t),-7+23*math.sin(t),2*math.cos(t)),.8,a,c)
+   p=(0,-7,0);end=(-11,28,2)
+  elif k.endswith('grandiflora'):
+   for j in range(7):t=j*math.tau/7;sticky_leaf(b,(0,-15,0),(22*math.cos(t),-15+15*math.sin(t),0),6,a,c)
+   b.tube([(-19,-13,3),(-11,-12,4),(-1,-12,5),(8,-11,4)],.7,a);p=(0,-15,0);end=(6,22,3)
+  elif k.endswith('laxifolia'):
+   for j in range(4):
+    x=-10+j*7;twig(b,(0,15,0),(x,-4,0),a,.5);sticky_leaf(b,(x,-3,0),(x-4,-23,2),5.5,a,c)
+   p=(0,14,0);end=(18,26,2)
+  else:
+   for j in range(8):
+    t=j*2.4;sticky_leaf(b,(0,-16,0),(26*math.cos(t),-16+24*math.sin(t),1),1.2,a,c)
+   p=(0,-16,0);end=(18,25,2)
+  b.tube([p,((p[0]+end[0])*.3,end[1]-7,0),end],.55,a);star(b,(end[0],end[1],end[2]+2),5,6,i,c)
+ elif k.startswith('utricularia'):
+  if k.endswith('vulgaris'):
+   twig(b,(-24,-9,0),(22,7,0),a,.65)
+   for j in range(5):
+    x=-18+j*9;y=-7+j*3
+    for n in range(5):tt=n*math.tau/5;b.tube([(x,y,0),(x+9*math.cos(tt),y+9*math.sin(tt),0)],.3,a)
+    bladder(b,(x+4,y+4,3),2.4,a,c)
+   twig(b,(0,0,0),(1,24,0),a,.4);star(b,(1,24,3),5,4,i,c)
+  elif k.endswith('sandersonii'):
+   for j in range(5):x=-13+j*6;b.ball((x,-13,0),(3,2,.6),a);bladder(b,(x,-20,3),1.6,c,a)
+   for x,y in [(-9,18),(9,25)]:
+    twig(b,(x,-13,0),(x,y,0),a,.4);b.ball((x,y,2),(3,2,.6),i)
+    for side in (-1,1):leaf(b,(x,y,3),(x+side*3,y+8,3),1.4,i,c)
+  elif k.endswith('quelchii'):
+   for j in range(3):leaf(b,(-10+j*9,-5,0),(-16+j*10,14+j%2*7,0),4.5,a,c)
+   b.tube([(0,-4,0),(10,-14,1),(20,-22,2)],.55,c)
+   for j in range(4):bladder(b,(5+j*5,-10-j*4,3),2.4,a,c)
+   twig(b,(0,0,0),(-3,28,0),a,.6);tube_flower(b,(-3,28,0),(12,23,7),6,i,c)
+  elif k.endswith('nelumbifolia'):
+   for p,r in [((-10,3,0),13),((14,-5,3),10)]:
+    b.tube([(0,-18,-2),p],.7,a);b.ball(p,(r,r,.8),a)
+    for j in range(10):t=j*math.tau/10;b.tube([(p[0],p[1],p[2]+1),(p[0]+r*.9*math.cos(t),p[1]+r*.9*math.sin(t),p[2]+1)],.18,c)
+   for j in range(4):bladder(b,(-12+j*8,-21,2),2.5,c,a)
+   star(b,(0,26,3),5,7,i,c);twig(b,(0,-18,0),(0,25,0),a,.5)
+  elif k.endswith('reniformis'):
+   for x,y in [(-11,5),(13,-5)]:
+    leaf(b,(0,-20,0),(x,y,0),2,a,c)
+    for side in (-1,1):leaf(b,(x,y,1),(x+side*10,y+8,1),8,a,c,heart=True)
+   for j in range(5):bladder(b,(-12+j*6,-21,3),1.8,c,a)
+   twig(b,(0,-12,0),(12,26,1),a,.5);star(b,(12,26,3),5,6,i,c)
+  elif k.endswith('multifida'):
+   for j in range(7):
+    x=-13+j*4;leaf(b,(0,-18,0),(x,0,0),.7,a,c)
+    for side in (-1,1):b.tube([(x,-3,0),(x+side*4,3,0)],.3,a)
+    bladder(b,(x,-22,3),1.5,c,a,False)
+   twig(b,(0,-18,0),(-4,23,1),a,.5);leaf(b,(-4,23,3),(-4,11,4),8,i,c);leaf(b,(-4,23,3),(-9,28,3),2,i,c)
+  elif k.endswith('humboldtii'):
+   for j in range(3):leaf(b,(-8+j*8,-11,0),(-14+j*12,24-j%2*5,0),4.3,a,c)
+   b.tube([(-17,-18,2),(-3,-12,2),(13,-18,2)],1,c)
+   bladder(b,(-11,-20,4),5,a,c);bladder(b,(11,-20,4),4,c,a);star(b,(17,27,3),5,6,i,c)
+  else:
+   for j in range(3):leaf(b,(0,-12,0),(-18+j*17,9+j%2*12,0),5.3,a,c)
+   for p in [(-9,-18,2),(6,-18,1)]:b.ball(p,(4,3,3),c)
+   for j in range(5):bladder(b,(-14+j*7,-22,4),1.8,c,a)
+   twig(b,(0,-13,0),(4,25,0),a,.5);leaf(b,(4,25,3),(4,13,3),9,i,c);leaf(b,(4,25,3),(4,32,3),3,i,c)
+ elif k.startswith('genlisea'):
+  violet=k.endswith('violacea');x0=-12 if violet else 0
+  for j in range(6):t=j*2.4;leaf(b,(x0,2,0),(x0+12*math.cos(t),2+8*math.sin(t),0),2.8,a,c)
+  for j in range(3):
+   x=x0-7+j*7;b.tube([(x0,1,0),(x,-7,0),(x,-13,0)],.6,c)
+   for side in (-1,1):coil(b,(x+side*2,-25,0),1.8,12,c,1.6,thick=.3)
+  if violet:
+   b.tube([(-12,2,0),(6,1,0),(17,3,0)],.5,a);leaf(b,(17,3,0),(25,11,0),4,a,c);twig(b,(17,3,0),(20,28,0),a,.4);star(b,(20,28,3),5,5,i,c)
+  else:twig(b,(0,2,0),(3,28,0),a,.5);star(b,(3,28,3),5,6,i,c)
+ elif k=='aldrovanda_vesiculosa':
+  twig(b,(-23,-12,0),(20,11,0),a,.7)
+  for j in range(5):
+   x=-17+j*8;y=-9+j*4
+   for n in range(5):
+    t=n*math.tau/5;px=x+7*math.cos(t);py=y+7*math.sin(t);b.tube([(x,y,0),(px,py,1)],.4,c)
+    for side in (-1,1):leaf(b,(px,py,1),(px+side*3,py+4,1),2.5,a,c)
+    for side in (-1,1):b.tube([(px,py,1),(px+side*5,py+5,2)],.2,i)
+ elif k=='triantha_occidentalis':
+  for j in range(5):leaf(b,(0,-23,0),(-15+j*7,2+j%2*8,0),1.4,a,c)
+  b.tube([(0,-22,0),(1,10,0),(3,27,0)],.8,a)
+  for j in range(65):t=j*2.4;y=2+j%25;gland(b,(2+1.1*math.cos(t),y,1.1*math.sin(t)),c,.35)
+  for j in range(6):t=j*2.4;star(b,(3+4*math.cos(t),24+4*math.sin(t),3),6,3.5,i,c)
+ elif k=='saxifraga_candelabrum':
+  for j in range(6):t=j*math.tau/6;leaf(b,(0,-20,0),(16*math.cos(t),-20+10*math.sin(t),0),4,a,c,lobes=2)
+  b.tube([(0,-20,0),(0,18,0)],1,a)
+  for j in range(5):
+   y=-4+j*6;side=(-1)**j;end=(side*14,y+12,0);twig(b,(0,y,0),end,a,.55)
+   for n in range(6):u=(n+.5)/6;gland(b,(side*14*u,y+12*u,1),c,.3)
+   star(b,end,5,3.5,i,c)
+
+_CAULIFLORY_ROWS='''
+couroupita_guianensis|쿠루피타 귀아넨시스|Couroupita guianensis|cannonball|9E6C49|CF6E76|D7B467|낡은 줄기에서 솟은 꽃자루의 비대칭 수술 후드와 큰 둥근 열매
+brownea_grandiceps|브로우네아 그란디켑스|Brownea grandiceps|redhead|A64B43|DCC17A|67865E|오래된 가지에 바로 매달린 큰 붉은 꽃머리와 아래로 처진 새잎
+amherstia_nobilis|암허스티아 노빌리스|Amherstia nobilis|raceme|C54C42|D7B65B|6D8B5C|굵은 가지에서 늘어지는 긴 붉은 꽃자루와 크기가 다른 꽃잎
+saraca_cauliflora|사라카 카울리플로라|Saraca cauliflora|stamenhead|DB9737|C8543B|5E8D5C|줄기에 붙은 주황 꽃 무리 밖으로 길게 뻗는 가는 수술
+humboldtia_brunonis|훔볼티아 브루노니스|Humboldtia brunonis|bract|886448|CF8584|5E8558|부푼 줄기 마디 옆 분홍 포엽과 작은 흰 꽃, 두 쌍의 잎
+cercis_siliquastrum|켈키스 실리쿠아스트룸|Cercis siliquastrum|pea|9A7458|BD739D|9AAA63|묵은 가지에 바짝 붙어 핀 분홍 나비꽃과 얇고 긴 꼬투리
+crescentia_cujete|크레센티아 쿠헤테|Crescentia cujete|gourd|668C4B|D5BD87|8B6948|줄기 옆에 달린 매끈한 큰 녹색 박 열매와 넓은 갈색빛 통꽃
+parmentiera_alata|파르멘티에라 알라타|Parmentiera alata|longfruit|92AB5F|E9D9AC|786448|큰 가지에 붙은 길고 가늘게 굽은 열매와 녹백색 깔때기 꽃
+kigelia_africana|키겔리아 아프리카나|Kigelia africana|sausage|91764D|873E45|B6A483|아래로 매우 길게 처진 두꺼운 소시지형 열매와 어두운 붉은 꽃
+colea_floribunda|콜레아 플로리분다|Colea floribunda|yellowtubes|89714D|E5CF85|5F8E58|묵은 줄기에 모인 크림색 통꽃, 매우 긴 가는 열매와 깃꼴 잎
+amphitecna_kennedyae|암피테크나 케네디아이|Amphitecna kennedyae|greenbell|71694B|DCE0BA|5A906B|큰 잎 아래 굵은 목질 줄기에 달린 녹백색 두꺼운 종꽃
+ficus_racemosa|피쿠스 라케모사|Ficus racemosa|figcluster|9A6849|D58543|698D59|굵은 줄기에 덩어리로 달린 작은 무화과와 끝의 작은 배꼽
+ dillenia_bolsteri|딜레니아 볼스테리|Dillenia bolsteri|whitestamen|8B7757|E8E2C2|C9AB43|줄기에 짧게 붙은 넓은 흰 오판화와 빽빽한 노란 수술
+baccaurea_ramiflora|바카우레아 라미플로라|Baccaurea ramiflora|yellowchain|A38B64|D8B95E|6B8C5B|묵은 줄기에서 곧장 아래로 처진 긴 황금빛 열매 사슬
+ gustavia_superba|구스타비아 수페르바|Gustavia superba|pinkbrush|956448|D7A1B4|E9CD8B|굵은 줄기 옆 크고 넓은 분홍 꽃잎과 수많은 긴 수술의 왕관
+ grias_cauliflora|그리아스 카울리플로라|Grias cauliflora|pearflower|8B6C49|E3CF91|92A65C|줄기에 바짝 붙은 네 두꺼운 꽃잎과 길쭉한 갈색 올리브형 열매
+barringtonia_racemosa|바링토니아 라케모사|Barringtonia racemosa|powderchain|8B7050|E0B7BC|B55E80|큰 줄기에서 늘어진 긴 꽃차례를 채우는 흰색 분홍 수술 솔
+napoleonaea_vogelii|나폴레오나이아 보겔리이|Napoleonaea vogelii|fringecup|8C674E|B9A2CF|DBBE7D|줄기 옆 납작한 꽃의 방사상 주름과 촘촘한 동심 수술관
+ diospyros_cauliflora|디오스피로스 카울리플로라|Diospyros cauliflora|waxy|756544|D7C68E|6C9257|짧은 줄기 돌기에서 모여 피는 작고 두꺼운 크림색 꽃
+stelechocarpus_burahol|스텔레코카르푸스 부라홀|Stelechocarpus burahol|trunkfruit|6B513C|B18A50|D87786|굵은 줄기 아래에 직접 붙는 갈색 둥근 열매, 주황 속살과 붉은 어린잎
+cola_cauliflora|콜라 카울리플로라|Cola cauliflora|redbell|806043|DE8395|EDA16C|오래된 줄기에 밀생하는 분홍과 주황빛 별모양 종꽃
+firmiana_malayana|피르미아나 말라야나|Firmiana malayana|orangebell|9C8567|D88C44|6F925E|잎이 드문 굵은 가지에 달린 주황색 관꽃과 벌어진 다섯 끝
+chytranthus_macrocarpus|키트란투스 마크로카르푸스|Chytranthus macrocarpus|ribfruit|8B704E|C9A351|E5D4AC|줄기에서 모여 달린 큰 세로 골진 열매와 작은 흰 꽃
+ epicharis_cuneata|에피카리스 쿠네아타|Epicharis cuneata|redcapsule|8B6D51|B54B42|D4C0A1|줄기 바로 옆에 달린 붉은 삭과가 갈라져 드러난 검은 씨
+lepisanthes_cauliflora|레피산테스 카울리플로라|Lepisanthes cauliflora|threefruit|8B7655|B3AC74|DAD3B3|줄기에 짧게 붙은 회황색 잔털의 세 모서리 열매와 작은 꽃
+ duguetia_flagellaris|두구에티아 플라겔라리스|Duguetia flagellaris|flagella|8B6C53|AE605C|D4BA7A|줄기 밑동에서 땅을 따라 길게 뻗은 꽃 채찍 끝의 삼수성 꽃
+cynometra_cauliflora|키노메트라 카울리플로라|Cynometra cauliflora|kidneypod|93724E|B7A361|D2B4AF|줄기 마디에 붙은 주름진 콩팥형 꼬투리와 한 쌍의 긴 소엽
+scaphocalyx_spathacea|스카포칼릭스 스파타케우스|Scaphocalyx spathacea|whitefruit|8C7258|E6DFCA|76A06A|굵은 줄기에서 붙어 자라는 희고 단단한 열매와 큰 꽃받침
+ goniothalamus_cauliflorus|고니오탈라무스 카울리플로루스|Goniothalamus cauliflorus|greenpetals|8B6F51|B7BC76|6B9458|줄기에 바로 붙은 길게 뾰족한 세 녹색 겉꽃잎과 안쪽 꽃방
+ desmopsis_cauliflora|데스몹시스 카울리플로라|Desmopsis cauliflora|sixpetals|97795A|E0D5A5|8FA56B|굵은 가지에서 곧장 달린 길쭉한 여섯 크림색 꽃잎
+uvariopsis_congolana|우바리옵시스 콩골라나|Uvariopsis congolana|fourpetals|916A51|B3584C|D7B982|묵은 줄기에 모여 열린 네 장의 두꺼운 붉은 꽃잎
+'''
+for _v in ([p.strip() for p in ln.split('|')] for ln in _CAULIFLORY_ROWS.strip().splitlines()):DATA[_v[0]]=_v[1:]
+GROUPS['botanical_b08_cauliflory']=[ln.split('|')[0].strip() for ln in _CAULIFLORY_ROWS.strip().splitlines()]

```
