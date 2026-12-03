"""Four focal bread corrections from the actual eight-view GPU sheet.
Only these four COLORS keys are owned; unrelated base_parts pass through unchanged.
"""
import math
import numpy as np
from types import MappingProxyType
from decade_botanical_b02_46 import _Builder
from bread_month_scene46 import C,pose,pathbody,flake,finish
REVISION='bread.focal.followup.1'
COLORS=MappingProxyType({'brioche':'#B98028','fa_gao':'#CE8C9E','pita':'#C3944C','croissant':'#BE7839'})
FEATURES=MappingProxyType({'brioche':'넓고 낮은 주름진 빵 몸체 위 작은 꼭지와 황금빛 갈라진 속','fa_gao':'연속된 낮은 찐빵 몸체 위 깊게 갈라진 네 개의 거친 크럼','pita':'뒷벽과 앞으로 젖힌 앞벽 사이 크게 열린 반원형 빵 주머니','croissant':'양끝이 안으로 굽은 초승달과 촘촘한 실제 겹층'})

def fluted_loaf(b,ys,rs,c):
 vs=[];N=100
 for j,(y,r) in enumerate(zip(ys,rs)):
  for n in range(N+1):
   t=n*math.tau/N;rr=r*(1+.075*math.cos(t*10));vs.append((rr*math.cos(t),y,rr*math.sin(t)))
 ix=[]
 for j in range(len(ys)-1):
  for n in range(N):o=j*(N+1)+n;ix += [o,o+1,o+N+1,o+1,o+N+2,o+N+1]
 b.mesh(vs,ix,c)

def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in COLORS:return base_parts
 b=_Builder(color)
 if k=='brioche':
  crust=C('B98028');crease=C('78501F');inner=C('F2CE75')
  ys=[-15,-14,-10,-5,0,5,9,11,12];rs=[0,9,12.5,15,15.5,14,11,6,0]
  fluted_loaf(b,ys,rs,crust)
  # Ten flutes physically change the complete edge; no paper cup or detached arm.
  for j in range(10):
   t=j*math.tau/10+.15;pts=[]
   for y,r in zip(ys[1:-2],rs[1:-2]):pts.append((r*.95*math.cos(t),y,r*.95*math.sin(t)))
   b.tube(pts,.25,crease)
  b.ball((.8,12.1,0),(3.6,3.1,3.5),crust)
  # Small connected split below the knob, not a separate anthropomorphic head.
  b.tube([(-5,9.5,7),(-2,11,7.5),(2,10.5,7.7),(5,9,7)],.65,inner)
  return finish(b,(.23,-.15,.05))
 if k=='fa_gao':
  outer=C('CE8C9E');inside=C('F2D6D0');seam=C('A6677F')
  b.profile([(0,-14),(9,-14),(13,-9),(14,-1),(0,-1)],color=outer)
  # Four irregular sector solids meet the base. The cross is an actual deep gap,
  # with exposed crumb walls; there are no four attached ellipsoidal petals.
  N=28;R=20
  for j in range(4):
   start=j*math.pi/2+.045;stop=(j+1)*math.pi/2-.045;vs=[]
   def top(rad,u):return .5+9*math.sin(math.pi*u)**.65*(.7+.3*math.sin(math.pi*rad)) +1.3*math.sin(rad*17+j)*rad
   for rad in np.linspace(0,1,R+1):
    for u in np.linspace(0,1,N+1):
     t=start+(stop-start)*u;rr=(14+.8*math.sin(t*7+j))*rad;vs.append((rr*math.cos(t),top(rad,u),rr*math.sin(t)))
   ix=[]
   for row in range(R):
    for n in range(N):o=row*(N+1)+n;ix += [o,o+1,o+N+1,o+1,o+N+2,o+N+1]
   b.mesh(vs,ix,inside)
   # Outside pink skin from the same rim to the continuous lower loaf.
   rim=vs[R*(N+1):(R+1)*(N+1)];wall=[]
   for x,y,z in rim:wall.extend([(x,-2,z),(x,y,z)])
   b.mesh(wall,[v for n in range(N) for v in (2*n,2*n+1,2*n+2,2*n+1,2*n+3,2*n+2)],outer)
   for u in (0,1):
    pts=[]
    for rad in np.linspace(.08,1,R+1):t=start+(stop-start)*u;rr=14*rad;pts.extend([(rr*math.cos(t),-2,rr*math.sin(t)),(rr*math.cos(t),top(rad,u)+.7,rr*math.sin(t))])
    b.mesh(pts,[v for n in range(R) for v in (2*n,2*n+1,2*n+2,2*n+1,2*n+3,2*n+2)],inside)
   for n in range(15):
    t=start+.15+(stop-start-.3)*(n+.5)/15;rr=5+n%4*2;u=(t-start)/(stop-start);b.ball((rr*math.cos(t),top(rr/14,u)+.15,rr*math.sin(t)),(.45,.18,.65),seam)
  return finish(b,(.7,.13,-.1))
 if k=='pita':
  a=C('C3944C');i=C('F1D9A8');d=C('8A5A2C')
  # Back half has a tall lip. Front half folds down, revealing a deep cavity.
  back=[(-23*math.cos(t),8-23*math.sin(t),-5) for t in np.linspace(0,math.pi,65)]+[(0,10,-5)]
  flake(b,back,i)
  # Front wall ends well below the back lip; its edge is not a closed second disk.
  front=[(-23*math.cos(t),8-23*math.sin(t),8) for t in np.linspace(.43,math.pi-.43,55)]+[(12,-3,8),(0,-5,9),(-12,-3,8)]
  flake(b,front,a)
  # Connect only the curved lower seam, leaving the broad upper mouth open.
  vs=[]
  for t in np.linspace(.43,math.pi-.43,65):
   x=-23*math.cos(t);y=8-23*math.sin(t);vs.extend([(x,y,-5),(x,y,8)])
  b.mesh(vs,[v for n in range(64) for v in (2*n,2*n+1,2*n+2,2*n+1,2*n+3,2*n+2)],d)
  b.tube([(-21,-1,8),(-12,-3,8),(0,-5,9),(12,-3,8),(21,-1,8)],.9,i)
  b.tube([(-23,8,-4),(-12,9,-4),(0,10,-4),(12,9,-4),(23,8,-4)],.65,a)
  for x,y in [(-14,-7),(-5,-10),(9,-8),(16,-4)]:b.ball((x,y,8.45),(1.5,1,.22),d)
  return finish(b,(.15,-.2,.05))
 if k=='croissant':
  a=C('BE7839');i=C('EAC58D');d=C('8B5128');ts=np.linspace(-.15,math.pi+.15,150)
  pts=[(-21*math.cos(t),5-17*math.sin(t),0) for t in ts]
  # Deep crescent center, inward facing pointed horns. Thick rolled center.
  rs=[.55+6.3*max(0,math.sin(math.pi*n/149))**.8 for n in range(150)]
  pathbody(b,pts,rs,a,20)
  for j in range(29):
   idx=3+int(j*143/28);p=np.array(pts[idx]);v=np.array(pts[idx+1])-np.array(pts[idx-1]);v/=np.linalg.norm(v);up=np.array([-v[1],v[0],0]);rr=rs[idx]
   ring=[p+up*rr*math.cos(u)+np.array([0,0,rr*math.sin(u)]) for u in np.linspace(0,math.tau,41)]
   b.tube(ring,.17,d if j%3==0 else i,True)
  # Compact layered pointed tips turn into the central opening, not long spears.
  b.tube([pts[0],(-18,10,0),(-14,10,0)],.65,a);b.tube([pts[-1],(18,10,0),(14,10,0)],.65,a)
  return finish(b,(.18,-.08,-.08))
