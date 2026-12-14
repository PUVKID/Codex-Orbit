"""Rebuild all 31 original garden flower subjects from actual January GPU review.
No new subjects, dates, or formal sources. Individual plant silhouettes and petal anatomy.
"""
import math
import numpy as np
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
PALETTES={
'rose':('B82957','F07858','477C72'),'tulip':('ED403C','FFE7A4','4E9684'),'daffodil':('FFF0BF','EA8B23','5A9971'),
'lily':('FFF1DB','E778A6','4E9789'),'lotus':('E66B9E','F1C6D5','77A58A'),'cherry':('F2D4E1','C96392','75987A'),
'plum':('C94E75','F3B7BD','76564C'),'camellia':('DB3D45','F3BE48','387F70'),'magnolia':('F0E2CC','B67A9E','896F56'),
'hibiscus':('C45CC2','F1B8D7','549B72'),'sunflower':('EBC337','B8792D','527A6D'),'daisy':('F2E5CE','D7B648','70A583'),
'cosmos':('DF5792','F3AEBF','549C8B'),'chrysanthemum':('DDAF3D','F3D991','7F9A69'),'gerbera':('ED7852','FFBA82','4A8B83'),
'dahlia':('8A5BC5','CE96D1','5A997A'),'zinnia':('D15D6C','F0C583','639276'),'marigold':('E79530','F4C64F','4D956A'),
'carnation':('EC969E','FFF0DB','729C98'),'peony':('D856A1','F3C6DB','648F78'),'poppy':('E85143','9E3F5D','789C75'),
'anemone':('7675CA','B3B7E4','5B8F80'),'ranunculus':('E4BC5C','F6E0A7','538B7E'),'bellflower':('7166CA','B4A6E4','679C84'),
'morning_glory':('438BCB','D7E7E9','5E9B76'),'petunia':('B34EA5','E7A3D3','7B9B65'),'foxglove':('C76B9D','F3D6CD','6C9A79'),
'lavender':('9271BF','CCB5DB','8FA9A3'),'hydrangea':('6CB5CC','B6D6DA','548F78'),'lilac':('B285BB','E8C4D9','62997E'),
'gujeolcho':('E9DFD1','D9B54A','5F9D84')}
COLORS={k:'#'+p[0] for k,p in PALETTES.items()}
REVISION='flowers.month_scene.1'
def C(h):return tuple((int(h[j:j+2],16)/255)**2.2 for j in (0,2,4))
W=C('F0DDB5');D=C('593745');POLLEN=C('DDB04E');BARK=C('856450')
def place(b,q,p=(0,0,0),rot=(0,0,0),sc=1):b.parts+=_copy_pose(q.finish(),rot,(sc,sc,sc),p)
def petal(b,ang,L,w,col,r0=1,cup=2,curl=1,ruffle=0,notch=0,point=False,rim=None):
 # Longitudinal rows and real undulating/serrated margins; no triangle-wise color noise.
 vs=[];ix=[];nu=13;nt=27
 for j,t in enumerate(np.linspace(0,1,nt)):
  ww=w*(math.sin(math.pi*t)**.6 if point else math.sin(math.pi*.86*t)**.7)
  for u in np.linspace(-1,1,nu):
   edge=abs(u)**4;rr=r0+L*t-notch*math.exp(-u*u*20)*t**8
   x=ww*u;y=cup*t*t+curl*math.sin(math.pi*t)+edge*ruffle*(.5+.5*math.sin(u*math.pi*8+t*11))*t*t
   rr+=ruffle*.3*math.cos(u*math.pi*10)*t**10
   vs.append((x*math.cos(ang)+rr*math.sin(ang),y,-x*math.sin(ang)+rr*math.cos(ang)))
 for j in range(nt-1):
  for n in range(nu-1):q=j*nu+n;ix += [q,q+1,q+nu,q+1,q+nu+1,q+nu]
 b.mesh(vs,ix,col)
 if rim is not None:
  pts=[]
  for u in np.linspace(-1,1,45):
   t=1;ww=w*(0 if point else math.sin(math.pi*.86)**.7);rr=r0+L-notch*math.exp(-u*u*20)+ruffle*.3*math.cos(u*math.pi*10);x=ww*u;y=cup+abs(u)**4*ruffle*(.5+.5*math.sin(u*math.pi*8+11));pts.append((x*math.cos(ang)+rr*math.sin(ang),y,-x*math.sin(ang)+rr*math.cos(ang)))
  b.tube(pts,.13,rim)
def stalk(b,points,c,r=.65):b.tube(points,r,c)
def leaf(b,p,end,w,c,vein=W,lobes=0):
 p=np.array(p,float);v=np.array(end)-p;s=np.cross(v,(0,1,0));s=s/np.linalg.norm(s) if np.linalg.norm(s)>.001 else np.array((1.,0,0));vs=[];mid=[]
 for j,t in enumerate(np.linspace(0,1,35)):
  m=p+v*t+np.array((0,2*math.sin(t*math.pi),0));ww=w*math.sin(t*math.pi)**.7*(1 if not lobes else .5+.5*(.5+.5*math.cos(t*math.tau*lobes)));vs += [tuple(m-s*ww),tuple(m+np.array((0,.4,0))),tuple(m+s*ww)];mid.append(tuple(m+np.array((0,.5,0))))
 ix=[v for j in range(34) for v in (j*3,j*3+1,j*3+3,j*3+1,j*3+4,j*3+3,j*3+1,j*3+2,j*3+4,j*3+2,j*3+5,j*3+4)];b.mesh(vs,ix,c);b.tube(mid,.18,vein)
def sepals(b,n,r,c):
 for j in range(n):petal(b,j*math.tau/n,r,r*.18,c,r0=0,cup=-r*.3,curl=0,point=True)
def seeddisc(b,r,c,florets=POLLEN,n=70,y=0):
 b.ball((0,y,0),(r,.8,r),c)
 for j in range(n):t=j*2.39996;rr=r*math.sqrt((j+.5)/n);b.ball((rr*math.cos(t),y+.9,rr*math.sin(t)),(.32,.35,.32),florets)
def stamen(b,n,r,height,c=POLLEN,anther=D):
 for j in range(n):t=j*math.tau/n;x=r*math.cos(t);z=r*math.sin(t);b.tube([(x*.4,.5,z*.4),(x,height,z)],.16,c);b.ball((x,height,z),(.45,.35,.7),anther)
def rayhead(b,n,L,w,a,i,center=D,r=3,cup=0,ruffle=0,notch=0):
 for j in range(n):petal(b,j*math.tau/n,L,w,a,r0=r,cup=cup,curl=.7,ruffle=ruffle,notch=notch,rim=i)
 seeddisc(b,r,center,i,45)
def bud(b,p,size,c,petalcolor):
 b.ball(p,size,petalcolor)
 for j in range(5):
  t=j*math.tau/5;b.tube([(p[0]+size[0]*math.cos(t),p[1]-size[1]*.6,p[2]+size[2]*math.sin(t)),(p[0]+size[0]*.4*math.cos(t),p[1]+size[1]*.7,p[2]+size[2]*.4*math.sin(t))],.45,c)
def stemleaves(b,c,style='oval',p=(0,-15,0)):
 if style=='needle':
  for j in range(7):leaf(b,(0,-22+j*3,0),((-1)**j*8,-16+j*3,1),.6,c,c)
 elif style=='pinnate':
  for side in (-1,1):
   stalk(b,[(0,-15,0),(side*15,-12,0)],c,.3)
   for j in range(5):leaf(b,(side*j*3,-15+j*.6,0),(side*(j*3+4),-10+j*.6,(-1)**j*3),1.3,c,c)
 else:
  leaf(b,(0,-19,0),(-15,-9,2),4,c,c,lobes=3 if style=='lobed' else 0);leaf(b,(0,-11,0),(12,-4,-1),3,c,c,lobes=3 if style=='lobed' else 0)
NOTES={}
def funnel(b,r,h,a,i,n=5,flare=1):
 vs=[];nu=65;ny=24
 for j,t in enumerate(np.linspace(0,1,ny)):
  rr=1+(r-1)*t**1.5
  for ang in np.linspace(0,math.tau,nu):
   rim=1+.08*t**5*math.cos(n*ang);y=h*t+flare*math.cos(n*ang)*t**8;vs.append((rr*rim*math.cos(ang),y,rr*rim*math.sin(ang)))
 ix=[v for j in range(ny-1) for u in range(nu-1) for v in (j*nu+u,j*nu+u+1,(j+1)*nu+u,j*nu+u+1,(j+1)*nu+u+1,(j+1)*nu+u)];b.mesh(vs,ix,a)
 for j in range(n):
  ang=j*math.tau/n;b.tube([(0,0,0),((r*.35)*math.cos(ang),h*.6,(r*.35)*math.sin(ang)),(r*math.cos(ang),h+flare,r*math.sin(ang))],.22,i)
 b.ball((0,1,0),(1.4,.6,1.4),i)
def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in COLORS:return base_parts
 b=_Builder(color);a,i,g=[C(q) for q in PALETTES[k]]
 if k=='rose':
  stalk(b,[(0,-25,0),(-2,-10,0),(0,3,0)],g,.8)
  for y,side in [(-18,-1),(-8,1)]:
   stalk(b,[(0,y,0),(side*7,y+2,0)],g,.35)
   for j in range(3):leaf(b,(side*(2+j*2),y+j,0),(side*(7+j*3),y+5+j,(-1)**j*3),2,g,g,lobes=5)
   b.mesh([(0,y,0),(4*side,y+1,0),(0,y+2,0)],[0,1,2],BARK)
  q=_Builder(a);sepals(q,5,7,g)
  for n,L,w,cup,r0,off in [(7,12,5,3,1,0),(9,8,4,7,1,.5),(7,5,2.6,9,1,1.1),(4,3,1.5,11,.3,1.8)]:
   for j in range(n):petal(q,j*math.tau/n+off,L,w,a if L>5 else i,r0,cup,1.5,.3,0,False,rim=i if L>8 else None)
  place(b,q,(0,4,0),(.65,0,.2))
 elif k=='tulip':
  stalk(b,[(0,-25,0),(3,-11,0),(0,2,0)],g,.85);leaf(b,(0,-24,0),(-17,6,2),5,g,W);leaf(b,(1,-17,0),(17,13,-5),4,g,W)
  q=_Builder(a)
  for j in range(3):petal(q,j*math.tau/3,14,5,a,.5,18,.5,0,0,False,rim=i)
  for j in range(3):petal(q,j*math.tau/3+.8,12,4,i,.7,16,.7)
  place(b,q,(0,1,0),(.2,0,-.2))
 elif k=='daffodil':
  stalk(b,[(-2,-25,0),(0,-5,0),(9,7,0)],g,.6)
  for x in (-8,5):leaf(b,(0,-24,0),(x,10,-4),1,g,W)
  q=_Builder(a)
  for j in range(6):petal(q,j*math.tau/6,12,3.2,a,2,0,1,.3,0,True,rim=W)
  q.profile([(0,0),(2,0),(3,3),(4,8),(6,10),(5,11),(3,7),(2,2),(0,2)],color=i)
  q.tube([(6*math.cos(t),10.5+.5*math.cos(10*t),6*math.sin(t)) for t in np.linspace(0,math.tau,100)],.35,i,True);stamen(q,6,1.8,8,POLLEN,D)
  place(b,q,(8,7,0),(1.05,0,-.25))
 elif k=='lily':
  stalk(b,[(0,-25,0),(0,-2,0),(-8,12,0)],g,.7)
  for j in range(6):leaf(b,(0,-22+j*4,0),((-1)**j*11,-15+j*4,3),1.5,g,g)
  q=_Builder(a)
  for j in range(6):
   petal(q,j*math.tau/6,18,4.2,a,1,-5,7,.3,0,True,rim=i)
   for n in range(4):t=j*math.tau/6;x=(5+n*1.4)*math.sin(t);z=(5+n*1.4)*math.cos(t);q.ball((x,3,z),(.3,.15,.3),i)
  for j in range(6):t=j*math.tau/6;q.tube([(0,1,0),(4*math.cos(t),7,4*math.sin(t)),(7*math.cos(t),12,7*math.sin(t))],.18,g);q.ball((7*math.cos(t),12,7*math.sin(t)),(.7,.4,1.6),C('A46B38'))
  place(b,q,(-8,12,0),(.9,0,-.35));bud(b,(12,3,-3),(3,6,3),g,i)
 elif k=='lotus':
  stalk(b,[(0,-24,0),(0,-6,0),(0,7,0)],g,.8)
  # Side view shows a broad tiered bowl and a flat perforated seed receptacle.
  q=_Builder(a)
  for n,L,w,cup,r0,off in [(10,17,5,-1,2,0),(9,13,4.5,3,2,.4),(7,8,3,7,2,.8)]:
   for j in range(n):petal(q,j*math.tau/n+off,L,w,a if L>10 else i,r0,cup,3,.2,0,True,rim=i)
  q.profile([(0,2),(3,2),(4,6),(4,7),(0,7)],color=POLLEN)
  for j in range(7):t=j*2.4;q.ball((2.5*math.cos(t),7.2,2.5*math.sin(t)),(.45,.15,.45),D)
  stamen(q,22,5,6,POLLEN,POLLEN);place(b,q,(0,7,0),(.3,0,.15))
  stalk(b,[(0,-24,0),(-17,-5,-4)],g,.7);q=_Builder(g)
  for j in range(9):petal(q,j*math.tau/9,12,4.8,g,0,-1,.2,0,0,True,rim=None)
  place(b,q,(-17,-5,-4),(.8,0,-.2))
 elif k=='cherry':
  stalk(b,[(-28,-12,0),(-9,-2,0),(12,5,1),(27,9,0)],BARK,1)
  for j in range(3):
   x=-16+j*16
   for n in range(2):
    p=(x+n*6,4+j*3,5+n*5);stalk(b,[(x,-5+j*4,0),p],BARK,.3);q=_Builder(a)
    for z in range(5):petal(q,z*math.tau/5,5.6,2.7,a,.5,.3,.5,.1,1.4,False,rim=i)
    stamen(q,12,1.3,2,POLLEN,i);place(b,q,p,(.8,0,.2*n))
  leaf(b,(19,6,0),(28,12,-2),2.7,C('AA826C'),g)
 elif k=='plum':
  stalk(b,[(-13,-27,0),(-7,-7,0),(2,10,0),(9,27,0)],BARK,1.1);stalk(b,[(-6,-7,0),(17,6,0),(25,15,0)],BARK,.65)
  for p,sc in [((-9,-11,2),1.2),((1,8,2),1),((11,23,2),.7),((21,12,3),.8)]:
   q=_Builder(a)
   for j in range(5):petal(q,j*math.tau/5,6.5,3.4,a,.3,1.5,.5,.2,0,False,rim=i)
   stamen(q,18,1.5,4,POLLEN,POLLEN);place(b,q,p,(.9,0,.25),sc)
  bud(b,(-1,-1,2),(2,2,2),g,a);bud(b,(5,17,-1),(1.5,2,1.5),g,a)
 elif k=='camellia':
  stalk(b,[(-22,-22,0),(-3,-8,0),(12,13,0)],BARK,1.1)
  for p,end,w in [((-8,-11,0),(-25,-4,3),5),((-4,-6,0),(16,-6,-4),5),((7,6,0),(23,18,-1),4)]:leaf(b,p,end,w,g,W,lobes=8)
  q=_Builder(a)
  for n,L,w,off,cup in [(8,13,5,0,1),(6,8,4,.5,3)]:
   for j in range(n):petal(q,j*math.tau/n+off,L,w,a,1,cup,1.2,.3,0,False,rim=i if L<10 else None)
  stamen(q,35,3.8,5.5,POLLEN,POLLEN);place(b,q,(-4,2,5),(.9,0,-.2));bud(b,(15,16,0),(4,4,4),g,a)
 elif k=='magnolia':
  stalk(b,[(-14,-25,0),(-2,-10,0),(3,2,0)],BARK,1.4);stalk(b,[(-6,-15,0),(15,-6,0),(21,2,0)],BARK,.7)
  q=_Builder(a)
  for j in range(9):petal(q,j*math.tau/9,18,5,a,.7,14-j%3*3,2,.2,0,False,rim=i)
  q.profile([(0,0),(1.5,0),(2,6),(0,9)],color=C('B19A65'));place(b,q,(3,2,0),(.25,0,-.25))
  bud(b,(21,3,0),(3,6,3),C('A29474'),a)
 elif k=='hibiscus':
  stalk(b,[(0,-24,0),(-2,-8,0),(0,4,0)],g,.7);stemleaves(b,g,'lobed')
  q=_Builder(a)
  for j in range(5):petal(q,j*math.tau/5,16,7,a,1,1.2,2.3,1.2,0,False,rim=i)
  q.ball((0,1,0),(3,.6,3),C('8F3B74'));q.tube([(0,0,0),(2,9,1),(4,17,1)],.6,i)
  for j in range(16):t=j*2.4;q.ball((3+1.8*math.cos(t),10+j%6,1+1.8*math.sin(t)),(.45,.35,.45),POLLEN)
  for j in range(5):t=j*math.tau/5;q.ball((4+1.6*math.cos(t),18,1+1.6*math.sin(t)),(.65,.45,.65),C('C14E6B'))
  place(b,q,(0,5,0),(.85,0,.25))
 elif k=='sunflower':
  stalk(b,[(0,-25,0),(1,-8,0),(0,6,0)],g,1.1);leaf(b,(0,-19,0),(-20,-8,0),6,g,W,lobes=6);leaf(b,(0,-11,0),(18,0,-3),5,g,W,lobes=6)
  q=_Builder(a)
  for j in range(26):petal(q,j*math.tau/26,10,2,a,8.5,-.8,1,.25,0,True,rim=i)
  seeddisc(q,9.5,C('543B39'),C('A57440'),210);q.ring((0,1,0),8.5,.3,i);place(b,q,(0,7,0),(1.0,0,-.25))
 elif k=='daisy':
  stalk(b,[(0,-22,0),(0,-4,0),(0,7,0)],g,.6)
  for j in range(6):t=j*2.4;leaf(b,(0,-22,0),(13*math.cos(t),-16,10*math.sin(t)),3.2,g,W,lobes=3)
  q=_Builder(a);rayhead(q,18,12,1.8,a,a,POLLEN,3.4,0,.1,.2);q.ball((0,1,0),(3.2,1.6,3.2),i);place(b,q,(0,7,0),(.85,0,.25))
  stalk(b,[(0,-20,0),(14,-10,0),(17,-3,0)],g,.4);bud(b,(17,-2,0),(2.3,3,2.3),g,a)
 elif k=='cosmos':
  stalk(b,[(-3,-25,0),(0,-7,0),(-6,9,0)],g,.45);stalk(b,[(0,-8,0),(19,8,0)],g,.4)
  for j in range(5):
   y=-22+j*4
   for side in (-1,1):
    stalk(b,[(0,y,0),(side*11,y+5,0)],g,.2)
    for n in range(4):leaf(b,(side*n*2.5,y+n,0),(side*(n*2.5+5),y+n+4,(-1)**n*3),.25,g,g)
  for p,sc,rot in [((-6,10,0),1,(.9,0,-.15)),((19,8,0),.55,(1.5,0,.3))]:
   q=_Builder(a)
   for j in range(8):petal(q,j*math.tau/8,12,4,a,1,0,1,.2,1.4,False,rim=i)
   seeddisc(q,2,POLLEN,POLLEN,25);place(b,q,p,rot,sc)
 elif k=='chrysanthemum':
  stalk(b,[(0,-24,0),(0,-7,0),(1,7,0)],g,.7);stemleaves(b,g,'lobed')
  q=_Builder(a)
  # Long curling tubular florets give a spider-like chrysanthemum profile.
  for j in range(95):
   t=j*2.4;r=6+(j%5)*2.2;end=(r*math.cos(t),j%3*1.5,r*math.sin(t));q.tube([(0,2,0),(end[0]*.65,7,end[2]*.65),(end[0],2,end[2]),(end[0]*1.12,4,end[2]*1.12)],.38,a if j%3 else i)
  place(b,q,(0,7,0),(.8,0,.3));bud(b,(15,-4,0),(3,3,3),g,a)
 elif k=='gerbera':
  stalk(b,[(0,-26,0),(1,-9,0),(2,8,0)],g,.75)
  for j in range(4):t=j*2.4;leaf(b,(0,-25,0),(18*math.cos(t),-12,14*math.sin(t)),4,g,W,lobes=5)
  q=_Builder(a)
  for n,L,r,off in [(36,15,5.5,0),(30,9,5,.08)]:
   for j in range(n):petal(q,j*math.tau/n+off,L,.85,a,r,-.2,1,.1,.3,False,rim=i)
  seeddisc(q,5.8,C('59313F'),C('A96D4D'),95);q.ring((0,1,0),4.5,.3,POLLEN);place(b,q,(2,8,0),(.65,0,-.35))
 elif k=='dahlia':
  stalk(b,[(0,-25,0),(0,-7,0),(0,7,0)],g,.8);stemleaves(b,g,'pinnate')
  q=_Builder(a)
  for row,(n,L,r,cup) in enumerate([(24,14,3,-1),(22,11,2,2),(18,8,1.5,4),(14,5,1,6)]):
   for j in range(n):petal(q,j*math.tau/n+row*.15,L,1.6,a if row%2==0 else i,r,cup,2,.15,0,True,rim=None)
  place(b,q,(0,7,0),(.9,0,-.2))
 elif k=='zinnia':
  stalk(b,[(0,-24,0),(0,-8,0),(0,5,0)],g,.8);leaf(b,(0,-20,0),(-15,-8,0),5,g,W);leaf(b,(0,-12,0),(15,-1,0),4,g,W)
  q=_Builder(a)
  for row,(n,L,r,cup) in enumerate([(18,12,3,0),(16,9,2.5,3),(12,6,2,6)]):
   for j in range(n):petal(q,j*math.tau/n+row*.2,L,2.3,a if row<2 else i,r,cup,.5,.1,.6,False,rim=i)
  for j in range(9):t=j*math.tau/9;f=_Builder(i);rayhead(f,5,1.2,.3,i,i,POLLEN,.3);place(q,f,(2*math.cos(t),7,2*math.sin(t)),sc=.9)
  place(b,q,(0,5,0),(.7,0,.25))
 elif k=='marigold':
  stalk(b,[(0,-23,0),(0,-7,0),(0,6,0)],g,.8);stemleaves(b,g,'pinnate')
  for p,sc,rot in [((0,7,0),1,(.65,0,0)),((-16,-1,1),.55,(1.1,0,-.4)),((17,-1,0),.5,(.9,0,.4))]:
   stalk(b,[(0,-10,0),p],g,.5);q=_Builder(a);sepals(q,7,6,g)
   for row in range(5):
    n=15-row*2;L=11-row*1.8
    for j in range(n):petal(q,j*math.tau/n+row*.3,L,2.6,a if row%2==0 else i,1,row*1.4,2,1.6,.2,False,rim=i)
   place(b,q,p,rot,sc)
 elif k=='carnation':
  # Thin branching stems and long cylindrical calyces, rather than a giant peony cup.
  stalk(b,[(0,-27,0),(0,-7,0),(-11,12,0)],g,.55);stalk(b,[(0,-9,0),(16,8,0)],g,.45)
  for j in range(4):leaf(b,(0,-24+j*5,0),((-1)**j*11,-18+j*5,0),.7,g,W)
  for p,sc,rot in [((-11,12,0),1,(1.15,0,-.35)),((16,8,0),.65,(.85,0,.3))]:
   q=_Builder(a);q.profile([(0,-9),(2,-9),(3,0),(0,0)],color=g)
   for row in range(4):
    n=9-row;L=12-row*2
    for j in range(n):petal(q,j*math.tau/n+row*.35,L,4,a,1,1+row*1.8,2,3.5,.5,False,rim=i)
   place(b,q,p,rot,sc)
  bud(b,(12,-8,-4),(2,4,2),g,a)
 elif k=='peony':
  # A side-open main bloom hangs from an oblique leafy branch; no central dot.
  stalk(b,[(-12,-24,0),(-6,-10,0),(2,4,0),(13,14,0)],g,.85)
  for side in (-1,1):
   stalk(b,[(-5,-12,0),(side*16,-6,0)],g,.4)
   for j in range(3):leaf(b,(side*11,-8,0),(side*(17+j*3),-1+j*2,(-1)**j*6),2.6,g,W,lobes=3)
  q=_Builder(a);sepals(q,5,9,g)
  for row,(n,L,w,cup) in enumerate([(9,19,7,0),(11,14,5,3),(10,9,4,7),(8,5,2.8,10)]):
   for j in range(n):petal(q,j*math.tau/n+row*.4,L,w,a if row<2 else i,.6,cup,3,1.4,.1,False,rim=i)
  place(b,q,(7,8,0),(.45,0,-.55));bud(b,(-16,5,-2),(5,6,5),g,a)
 elif k=='poppy':
  stalk(b,[(0,-25,0),(-2,-6,0),(0,7,0)],g,.55);stemleaves(b,g,'lobed')
  q=_Builder(a)
  for j in range(4):petal(q,j*math.pi/2,17,9,a,.5,0,3,2,.3,False,rim=i)
  for j in range(4):t=j*math.pi/2;q.ball((4*math.sin(t),1,4*math.cos(t)),(3,.4,3),C('6C374C'))
  stamen(q,28,4,4,C('49374D'),C('49374D'));q.profile([(0,0),(2,0),(2.4,3),(0,3)],color=C('89996C'))
  for j in range(9):t=j*math.tau/9;q.tube([(0,3.5,0),(2.5*math.cos(t),3.5,2.5*math.sin(t))],.18,C('C6BA8B'))
  place(b,q,(0,7,0),(.9,0,-.35));stalk(b,[(0,-15,0),(14,-2,0),(17,5,0),(21,3,0)],g,.4);bud(b,(21,0,0),(3,4,3),g,g)
  for j in range(6):b.tube([(20+math.cos(j)*2,1,math.sin(j)*2),(20+math.cos(j)*3,2,math.sin(j)*3)],.12,W)
 elif k=='anemone':
  stalk(b,[(0,-25,0),(0,-7,0),(0,7,0)],g,.55)
  for side in (-1,1):
   for j in range(3):leaf(b,(0,-14,0),(side*(10+j*3),-8+j*3,(-1)**j*4),2.3,g,W,lobes=5)
  q=_Builder(a)
  for j in range(7):petal(q,j*math.tau/7,14,5,a,1,3,1,.3,0,False,rim=i)
  seeddisc(q,3.5,C('343650'),C('5E5376'),55);stamen(q,25,4.2,3.3,C('7771A8'),C('343650'));place(b,q,(0,8,0),(1,0,.25))
 elif k=='ranunculus':
  # Three different opening stages and axes; each head is many thin, soft petals.
  stalk(b,[(0,-25,0),(-4,-7,0),(-12,10,0)],g,.6);stalk(b,[(-3,-9,0),(16,9,0)],g,.5);stemleaves(b,g,'lobed')
  for p,sc,rot,rows in [((-12,10,0),1,(.85,0,-.35),6),((16,9,0),.55,(.2,0,.3),4)]:
   q=_Builder(a)
   for row in range(rows):
    n=17-row;L=13-row*1.65
    for j in range(n):petal(q,j*math.tau/n+row*.22,L,2.7,a if row%2==0 else i,.5,row*1.5,1,.35,0,False,rim=i)
   place(b,q,p,rot,sc)
  stalk(b,[(0,-15,0),(17,-9,0)],g,.35);bud(b,(18,-7,0),(3.5,5,3.5),g,a)
 elif k=='bellflower':
  stalk(b,[(0,-25,0),(0,-8,0),(-6,8,0)],g,.6);stemleaves(b,g,'oval')
  q=_Builder(a);funnel(q,11,6,a,i,5,2.6)
  for j in range(5):petal(q,j*math.tau/5,7,2.8,a,7,-1,1,.2,0,True,rim=i)
  stamen(q,5,1.3,7,POLLEN,POLLEN);place(b,q,(-6,8,0),(1.1,0,-.2))
  stalk(b,[(0,-9,0),(16,8,0)],g,.4);b.ball((17,12,0),(5,6,5),i)
  for j in range(5):t=j*math.tau/5;b.tube([(17+5*math.cos(t),10,5*math.sin(t)),(17+2*math.cos(t),18,2*math.sin(t))],.25,a)
 elif k=='morning_glory':
  # Twining vine and two trumpets seen along very different axes.
  b.tube([(5*math.cos(t),-28+t*2.4,5*math.sin(t)) for t in np.linspace(0,math.pi*6,150)],.45,g)
  for p,end in [((0,-17,1),(-18,-10,3)),((1,-3,0),(17,5,-4))]:leaf(b,p,end,6,g,W)
  q=_Builder(a);funnel(q,13,13,a,i,5,1);place(b,q,(-8,5,3),(1.1,0,-.35));q=_Builder(a);funnel(q,9,12,a,i,5,.5);place(b,q,(13,15,-3),(.25,0,.8))
 elif k=='petunia':
  # Low spreading sticky-stem habit, not a twining morning-glory stalk.
  for p,end in [((-20,-16,0),(-7,1,0)),((0,-17,0),(10,7,0)),((14,-15,-3),(23,-2,-1))]:
   stalk(b,[p,(p[0]+4,-8,0),end],g,.65)
   for j in range(3):leaf(b,(p[0]+j*3,-15+j*4,0),(p[0]+(-1)**j*8,-10+j*4,3),2.7,g,W)
   q=_Builder(a);funnel(q,10,7,a,i,5,1.5);place(b,q,end,(1.0,0,(p[0]/30)*.4))
  for j in range(9):b.tube([(-14+j*4,-11+j%3,1),(-14+j*4,-10+j%3,2)],.12,W)
 elif k=='foxglove':
  stalk(b,[(0,-28,0),(0,-6,0),(0,30,0)],g,.7)
  for j in range(5):t=j*2.4;leaf(b,(0,-25,0),(15*math.cos(t),-12,9*math.sin(t)),4,g,W,lobes=8)
  for j in range(12):
   y=-6+j*2.8;sc=1-j*.035;side=-1 if j%3==0 else 1;stalk(b,[(0,y,0),(side*4,y+1,0)],g,.3);q=_Builder(a)
   q.profile([(0,-5),(1.3,-5),(2,-1),(3.5,3),(3,4),(2.2,2),(1,-2),(0,-2)],color=a)
   for n in range(7):q.ball((1.7*math.cos(n*2.4),1+n%3*.6,2.3),(.3,.25,.15),C('824A73'))
   q.ring((0,3.5,0),3,.2,i);place(b,q,(side*5,y+1,0),(2.15,0,side*.45),sc)
 elif k=='lavender':
  for j in range(5):
   x=(j-2)*6;end=(x,15+j%2*7,0);stalk(b,[(0,-27,0),(x*.6,-8,0),end],g,.35)
   for n in range(6):leaf(b,(x*.5,-25+n*3,0),(x*.5+(-1)**n*5,-22+n*3,1),.45,g,W)
   for n in range(7):
    y=end[1]-14+n*2
    for z in range(3):t=z*math.tau/3+n*.3;b.ball((x+1.4*math.cos(t),y,1.4*math.sin(t)),(1.1,.75,1.1),a if n%2 else i)
 elif k=='hydrangea':
  stalk(b,[(-4,-25,0),(-1,-5,0),(0,5,0)],g,.85);leaf(b,(-2,-19,0),(-23,-6,2),7,g,W,lobes=12);leaf(b,(-1,-11,0),(22,0,-2),6,g,W,lobes=12)
  q=_Builder(a)
  # Flat lacecap center: tiny fertile florets, surrounded by a few large sterile flowers.
  for j in range(42):
   t=j*2.4;r=11*math.sqrt((j+.5)/42);x=r*math.cos(t);z=r*.7*math.sin(t);q.tube([(0,-2,0),(x,0,z)],.16,g);q.ball((x,1,z),(.8,.6,.8),a)
  for j in range(8):
   t=j*math.tau/8;x=16*math.cos(t);z=11*math.sin(t);f=_Builder(a)
   for n in range(4):petal(f,n*math.pi/2,5,2.3,a if j%2 else i,.3,0,.4,0,0,False)
   q.tube([(0,-2,0),(x,0,z)],.2,g);place(q,f,(x,1,z),(0,0,.1*j))
  place(b,q,(0,5,0),(.55,0,.2))
 elif k=='lilac':
  stalk(b,[(-15,-26,0),(-2,-9,0),(3,11,0)],BARK,.9);stalk(b,[(-1,-7,0),(20,7,0)],BARK,.55)
  leaf(b,(-9,-19,0),(-24,-7,0),6,g,W);leaf(b,(-3,-11,0),(15,-10,-3),5,g,W)
  for p,sc,rot in [((1,4,0),1,(.25,0,-.15)),((18,2,-1),.65,(.2,0,-.8))]:
   q=_Builder(a)
   for j in range(65):
    y=j%16*1.4;r=8*(1-y/25);t=j*2.4;x=r*math.cos(t);z=r*math.sin(t);q.tube([(0,0,0),(x,y,z)],.12,g);f=_Builder(a)
    for n in range(4):petal(f,n*math.pi/2,1.7,.65,a if j%3 else i,.1,0,.2,0,0,False)
    place(q,f,(x,y,z),(0,t,0))
   place(b,q,p,rot,sc)
 elif k=='gujeolcho':
  stalk(b,[(-8,-26,0),(-4,-11,0),(0,8,0)],g,.5)
  for j in range(5):
   x=-23+j*11;y=6+8*math.sin(j*.8);stalk(b,[(-4,-11+j*2,0),(x,y,0)],g,.35);q=_Builder(a);rayhead(q,13,5.8,1,a,a,POLLEN,1.6,0,.1,.2);place(b,q,(x,y,0),(.9,0,(j-2)*.2))
   leaf(b,(-4,-20+j*4,0),((-1)**j*14,-16+j*4,2),2,g,W,lobes=4)
 parts=b.finish(.1);xyz=np.concatenate([v[:,:3] for (v,ix),co,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
 for (v,ix),co,m,r in parts:
  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),co,m,r))
 return out
NOTES={
'rose':'Thorned branching stem and serrated leaflets; one tight spiraling flower with upright inner petals, no yellow central ball.',
'tulip':'Tall closed six-tepal cup and two long broad leaves; seen from side and above.',
'daffodil':'Side-facing projecting frilled trumpet surrounded by six pale tepals and strap leaves.',
'lily':'Six recurved speckled tepals and long separate brown anthers, a side bud and lance leaves.',
'lotus':'Low side-view tiered open bowl; flat perforated seed receptacle and broad foliar outline.',
'cherry':'Horizontal woody spray with hanging flower pairs, five notched pale petals and fine filaments.',
'plum':'Upright bare woody fork; directly attached red five-rounded-petal flowers and winter buds.',
'camellia':'Leathery toothed leaves, woody branch, broad flat red petals and many prominent gold stamens.',
'magnolia':'Large upright thick nine-tepal cup on a bare woody branch, with a separate furry bud.',
'hibiscus':'Five broad rippled petals and a long projecting staminal column with five stigmas; lobed leaves.',
'sunflower':'Broad dark flattened seed disc with dense seed spiral and narrow golden rays; large toothed leaves.',
'daisy':'Single large flat white ray head above a basal leaf cushion; one low unopened bud.',
'cosmos':'Airy forked stems, divided thread leaves and eight broad notched rays in two views.',
'chrysanthemum':'Long individually curling tubular ray florets form a spider-like head rather than a cup.',
'gerbera':'Two narrow long-ray rows around a dark compound center, oblique head and basal lobed foliage.',
'dahlia':'Four sharply structured layers of pointed recurved purple petals without a common yellow dot.',
'zinnia':'Three stepped layers of blunt notched petals and small five-rayed central florets.',
'marigold':'Low multi-head bush, fine pinnate leaves and dense rounded frilled orange pompoms.',
'carnation':'Long cylindrical calyces, narrow opposite leaves and two fan-like blooms with deeply serrated ruffled margins.',
'peony':'Large side-open irregular pink bloom, spreading lobed foliage, oblique branch and large opening bud.',
'poppy':'Four thin crinkled red petals, dark basal blotches, radiating stigma disc and drooping hairy bud.',
'anemone':'Seven broad violet tepals, dark domed receptacle and separate blackish stamens over divided leaves.',
'ranunculus':'Two concentric thin-petal heads at different opening stages and axes, plus a closed bud.',
'bellflower':'Five-point balloon-flower funnel and a conspicuous inflated unopened bud with seam lines.',
'morning_glory':'Twining vine, heart leaves and two deep trumpets seen frontally and in profile.',
'petunia':'Low prostrate branched habit, oval sticky leaves and three broad rippled shallow trumpets.',
'foxglove':'One-sided tier of hollow spotted hanging tubes above a basal wrinkled leaf rosette.',
'lavender':'Five narrow gray-green stems and separated whorls of purple florets, with needle leaves.',
'hydrangea':'Flat asymmetric lacecap with small fertile florets and eight large four-bract sterile flowers.',
'lilac':'Two differently angled conical compound panicles of four-lobed florets on a woody fork with heart leaves.',
'gujeolcho':'Wide wildflower spray with five small white ray heads on irregular branches and divided leaves.'}
