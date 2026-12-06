"""Bread scene revision from the actual 2026-08 sheet; no date/identity changes.
Independent 3-argument visual overlay. Original recipe modules remain frozen.
"""
import math
import numpy as np
from types import MappingProxyType
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose

# Explicit crust / exposed crumb / baked seam / actual ingredient material.
_ROWS='''
baguette|D5A245|F3DFB1|805126|E2BD72|비스듬한 긴 바게트, 크게 벌어진 귀 칼집과 찢긴 끝 기공
croissant|B96A2F|F2C890|74401F|DEA153|굽은 두 뿔과 두꺼운 적층, 한쪽 끊어진 끝의 벌집 단면
pretzel|8A421E|DCA760|472820|FAF1D3|둥근 연속 매듭 세 구멍, 굵은 배와 가는 팔, 큰 소금 결정
bagel|A37639|F0DEC0|44342A|25262B|한쪽 세운 통고리와 앞으로 떨어진 절반, 실제 단면과 검은 양귀비씨
brioche|D4A42D|F8DE8A|875A21|EFBD4C|세로 주름진 아랫몸과 작은 꼭지, 찢어져 늘어진 노란 섬유결
focaccia|C4953C|E9D59D|654C28|496C35|불규칙한 찢긴 두꺼운 판, 올리브와 토마토, 큰 웅덩이 기공
sourdough|77412B|E4C98B|3D2922|F1DFC2|큰 비대칭 둥근 통빵, 넓게 들린 한 귀와 세운 큰 기공 절편
naan|D1B97E|EFE0AF|65402A|62913F|물방울 긴 탄두리 빵, 부푼 큰 물집과 찢긴 얇은 끝
pita|BE913E|F0D7A3|81592A|D9AC54|주머니 입이 크게 열린 반원 한 장, 얇은 위아래 벽과 빈 내부
cinnamon_roll|A65E37|E8C394|583124|F3E6CB|옆으로 누인 큰 나선 절개면, 위로 풀린 끝 띠와 흰 아이싱
scone|9D6540|E6CFA6|5B3828|A14C59|불규칙한 두 덩이로 갈라진 삼각 빵, 거친 속과 붉은 잼 한 면
muffin|674235|C6A071|352923|442638|종이 밖으로 터져 흐른 큰 초콜릿 돔, 한 조각 빠져 드러난 기공
ciabatta|BDA16E|ECDDAD|705736|EAE0C8|낮고 납작한 길쭉 베개와 큰 불규칙 공기방 단면
pumpernickel|302A27|6E5940|1D1D20|C2A15E|짙은 호밀 좁고 높은 덩이와 얇게 펼친 두 촘촘한 단면
injera|96867B|C6B8A5|544940|D9CCB6|얇은 테프빵의 말린 통과 펼쳐진 물결, 깊이 팬 미세 기공
lavash|C4874F|E6C795|84532E|DCA96A|세로로 선 파삭한 비정형 시트와 부러진 얇은 삼각 겹
 grissini|B6924C|D5BD7E|80643B|D9C794|서로 교차하는 길고 굽은 막대 여섯, 깨와 단면
knackebrod|8C7853|BEAE7D|504633|D6C79C|금 간 반바퀴 호밀 크리스프와 따로 놓인 쐐기, 규칙 압흔
simit|BB7024|EAC584|73421D|F3D99A|굵은 두 가닥의 틀어진 비대칭 참깨 고리, 뜯긴 두 끝
pide|C78230|EACB8C|77451E|72904B|양끝 뾰족하게 접힌 배 모양, 높이 선 립과 실제 채움
english_muffin|B69560|EEE0BB|725C3E|DDCBA5|포크로 찢어 세운 거친 두 반쪽, 노출된 불규칙 기공
crumpet|D4AC54|F2DBA7|7E542D|EDBE3E|두꺼운 단일 해면판의 큰 수직 관공, 녹은 버터가 흐르는 가장자리
arepa|DEB52D|F5D98A|866323|B79436|가장자리 찢어 열린 옥수수 두꺼운 반달, 노란 촘촘 속살
cornbread|DA922D|F2C565|8E5B28|F5D67B|거칠게 부서진 큰 옥수수 사각 조각, 대각선 빠진 모서리와 부스러기
mantou|ECE1CC|FFF0D7|C3AF92|E8CBB1|비스듬한 흰 찜빵 원통, 찢어 당긴 긴 가닥과 말린 속
fa_gao|C76B86|F0C5CB|8E445D|F5DDE1|윗면 네 갈래가 폭발하듯 갈라진 분홍 쌀빵, 깊은 틈과 부풀음
appam|E9DFBF|FFF1D2|B88D4C|D3AE6A|얇고 넓은 레이스 잔 가장자리, 두툼하고 작은 가운데 흰 바닥
idli|ECE9D9|FFF7DE|B9B7A8|DAD8C6|한 개 반으로 찢긴 찐 원반과 겹친 작은 두 개, 해면질 속살
parotta|B58A40|EAD5A1|705327|D3AF6B|들어 올려 찢은 여러 얇은 주름막과 낮게 구겨진 나선 빵
michetta|B35B2D|E5BC80|713E25|D98742|다섯 꽃잎 모양 껍질 한 조각이 들려 보이는 넓은 빈 공기방
bread_bowl|8E6737|EAD7AD|513B26|BC9964|낮은 배불뚝 통빵의 크게 찢은 입, 뚜껑은 옆으로 기대고 두꺼운 속벽
'''
DATA={p[0]:p[1:] for p in ([v.strip() for v in line.split('|')] for line in _ROWS.strip().splitlines())}
COLORS=MappingProxyType({k:'#'+v[0] for k,v in DATA.items()})
FEATURES=MappingProxyType({k:v[4] for k,v in DATA.items()})
REVISION='bread.month.scenes.1'
def C(s):return tuple((int(s[j:j+2],16)/255.)**2.2 for j in (0,2,4))
def pose(b,q,pos=(0,0,0),rot=(0,0,0),sc=(1,1,1)):
 b.parts+=_copy_pose(q.finish(),rot,sc,pos)
def loop(b,pts,r,c):b.tube(pts,r,c,True)
def seed(b,p,c,sc=(.55,.8,.35)):b.ball(p,sc,c)
def pathbody(b,pts,radii,c,sections=14):
 pts=np.array(pts,float);vs=[]
 for j,p in enumerate(pts):
  v=pts[min(j+1,len(pts)-1)]-pts[max(0,j-1)];v/=max(np.linalg.norm(v),1e-8);u=np.cross(v,(0,0,1))
  if np.linalg.norm(u)<.01:u=np.cross(v,(0,1,0))
  u/=np.linalg.norm(u);w=np.cross(v,u)
  for t in np.linspace(0,math.tau,sections+1):vs.append(p+radii[j]*(u*math.cos(t)+w*math.sin(t)))
 ix=[]
 for j in range(len(pts)-1):
  for n in range(sections):o=j*(sections+1)+n;ix += [o,o+1,o+sections+1,o+1,o+sections+2,o+sections+1]
 b.mesh(vs,ix,c)
def crumb(b,center,rx,ry,c,d,n=23,seednum=0,rect=False):
 # A real perforated cut face: polygon cells containing pores are absent;
 # dark recessed floors and connecting walls expose cavity depth.
 x,y,z=center;N=38;vs=[]
 for row in range(N+1):
  for col in range(N+1):vs.append((x-rx+2*rx*col/N,y-ry+2*ry*row/N,z))
 holes=[]
 for j in range(n):
  t=j*2.399963+seednum;r=math.sqrt((j+.5)/n)*.83;xx=rx*r*math.cos(t);yy=ry*r*math.sin(t);rr=(.6+(j%5)*.32)*min(rx,ry)/11;holes.append((xx,yy,rr*(1+j%3*.3),rr))
 ix=[]
 for row in range(N):
  for col in range(N):
   xx=-rx+2*rx*(col+.5)/N;yy=-ry+2*ry*(row+.5)/N
   if not rect and (xx/rx)**2+(yy/ry)**2>.98:continue
   if any(((xx-hx)/hrx)**2+((yy-hy)/hry)**2<1 for hx,hy,hrx,hry in holes):continue
   o=row*(N+1)+col;ix += [o,o+1,o+N+1,o+1,o+N+2,o+N+1]
 b.mesh(vs,ix,c)
 for xx,yy,hrx,hry in holes:
  b.ball((x+xx,y+yy,z-.2),(hrx,hry,.12),d)
  ring=[(x+xx+hrx*math.cos(t),y+yy+hry*math.sin(t),z-.25) for t in np.linspace(0,math.tau,19)]
  loop(b,ring,.18,c)
def flake(b,pts,c):
 # Thin edible sheet, closed thickness, with an individually specified edge.
 n=len(pts);vs=[(x,y,z+dz) for dz in (-.28,.28) for x,y,z in pts];ix=[]
 for j in range(1,n-1):ix += [0,j,j+1,n,n+j+1,n+j]
 for j in range(n):o=(j+1)%n;ix += [j,o,j+n,o,o+n,j+n]
 b.mesh(vs,ix,c)
def holes_top(b,rx,rz,y,c,n=35):
 for j in range(n):t=j*2.4;r=math.sqrt((j+.5)/n)*.88;b.ball((rx*r*math.cos(t),y,rz*r*math.sin(t)),(.6+j%3*.25,.25,.8+j%2*.4),c)
def finish(b,rot=(0,0,0)):
 parts=_copy_pose(b.finish(),rot);xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);mid=(lo+hi)/2;sc=66/max(hi-lo)
 return [((np.column_stack(((v[:,:3]-mid)*sc,v[:,3:])).astype('f4'),ix),c,m,r) for (v,ix),c,m,r in parts]

def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in DATA:return base_parts
 a,i,d,t=map(C,DATA[k][:4]);b=_Builder(a);rot=(0,0,0)
 if k=='baguette':
  pts=[(-28+56*u,-19+38*u,0) for u in np.linspace(0,1,100)];pathbody(b,pts,[1+5*math.sin(math.pi*u)**.6 for u in np.linspace(0,1,100)],a)
  for j in range(5):
   x=-19+j*9;y=-13+j*6.1;b.tube([(x-3,y-1,5),(x+3,y+5,5.6)],1.6,i);b.tube([(x-3,y-1,6),(x+1,y+5,6.7)],.5,d)
  q=_Builder(a);q.ball((0,0,-1),(5,5,2),a);crumb(q,(0,0,1.1),4.4,4.3,i,d,15);pose(b,q,(-28,-19,2),(0,-.3,-.1))
 elif k=='croissant':
  ts=np.linspace(-1.1,1.1,110);pts=[(22*math.sin(t),7-16*math.cos(t),0) for t in ts];rs=[1+6.5*math.cos(t*1.25)**2 for t in ts];pathbody(b,pts,rs,a)
  for j in range(22):
   u=(j+.5)/22;idx=int(u*109);p=np.array(pts[idx]);v=np.array(pts[min(idx+1,109)])-np.array(pts[max(idx-1,0)]);v/=np.linalg.norm(v);up=np.array([-v[1],v[0],0]);r=rs[idx];loop(b,[p+up*r*math.cos(t0)+np.array([0,0,r*.95*math.sin(t0)]) for t0 in np.linspace(0,math.tau,33)],.23,d if j%4==0 else t)
  q=_Builder(i);crumb(q,(0,0,0),5.4,4.6,i,d,15);pose(b,q,(17,-1,5),(.2,.25,-.3));rot=(.1,0,-.12)
 elif k=='pretzel':
  # Smooth continuous three-opening knot; belly thick, crossing arms thin.
  control=[(-9,0),(-20,12),(-18,24),(-6,27),(0,18),(13,-9),(20,-3),(23,9),(18,21),(9,23),(-13,-9),(-22,-8),(-24,-1),(-9,0)]
  pts=[]
  control=control[:-1]
  for j in range(len(control)):
   p0,p1,p2,p3=[np.array(control[v%len(control)]) for v in (j-1,j,j+1,j+2)]
   for u in np.linspace(0,1,16,endpoint=False):p=.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3);pts.append((p[0],p[1]-8,2*math.sin(j)))
  pts.append(pts[0]);pathbody(b,pts,[2.6+1.3*(p[1]<-6) for p in pts],a)
  for j in range(35):p=pts[(j*11)%len(pts)];b.box((p[0]+math.sin(j),p[1]+math.cos(j),p[2]+3),(1.1,.8,.7),t,j*.8)
  b.tube([(-21,-14,3),(-17,-16,3),(-12,-14,3)],.7,i)
 elif k=='bagel':
  q=_Builder(a);q.ring((0,0,0),12,4.7,a,axis='z')
  for j in range(65):t0=j*2.4;rr=12+3*math.sin(j*.9);seed(q,(rr*math.cos(t0),rr*math.sin(t0),4.1),t,(.45,.65,.3))
  pose(b,q,(-7,8,-3),(0,.42,-.15));q=_Builder(i);q.ball((0,0,-2),(13,7,3.3),a);crumb(q,(0,0,2),11,5.2,i,d,22);pose(b,q,(9,-15,4),(.25,0,-.2))
 elif k=='brioche':
  b.profile([(0,-23),(8,-23),(13,-16),(14,-5),(9,4),(0,7)],color=a)
  for j in range(10):t0=j*math.tau/10;b.tube([(7*math.cos(t0),-22,7*math.sin(t0)),(13*math.cos(t0),-9,13*math.sin(t0)),(8*math.cos(t0),3,8*math.sin(t0))],.35,d)
  b.ball((0,10,0),(7,7,6),a);b.ball((11,-8,8),(7,9,4),i)
  for j in range(11):b.tube([(8+j*.5,-3,10),(13+j*.35,-12,11),(20+j*.25,-20,7)],.45,i)
  rot=(.18,-.2,.12)
 elif k=='focaccia':
  b.wedge([(-25,-11),(-16,-16),(22,-12),(26,8),(15,14),(-23,12)],9,a)
  b.wedge([(-23,-10),(-14,-14),(21,-10),(24,8),(14,12),(-22,10)],6,i,y=.5)
  for j in range(24):t0=j*2.4;rr=math.sqrt((j+.5)/24);x=21*rr*math.cos(t0);z=10*rr*math.sin(t0);b.ball((x,4,z),(1.5,.5,1.7),d)
  for x,z in [(-17,0),(-5,7),(9,-4),(18,5)]:b.ball((x,5,z),(2.3,1.2,2.1),C('323D25'));b.ball((x+4,5,z+2),(2.5,1,1.8),C('A84931'));b.tube([(x-3,5,z),(x-4,6,z+4)],.4,t)
  rot=(.78,0,.1)
 elif k=='sourdough':
  b.ball((-7,0,-3),(20,17,14),a)
  b.tube([(-22,1,9),(-12,10,11),(0,12,9),(10,7,6)],3,i);b.tube([(-21,4,11),(-10,14,12),(2,14,9)],1.6,a)
  q=_Builder(a);q.ball((0,0,-1.5),(13,17,3),a);crumb(q,(0,0,2),11.5,15.2,i,d,34);pose(b,q,(17,-6,9),(0,.2,-.18))
 elif k=='naan':
  b.wedge([(-11,-24),(-20,-11),(-15,12),(-3,26),(9,23),(18,8),(17,-10),(6,-22)],1.2,i)
  for j,(x,z,rx,rz) in enumerate([(-7,-6,7,6),(6,4,5,8),(-5,15,5,5),(9,-12,4,5)]):b.ball((x,1.5,z),(rx,2,rz),i);b.ball((x+1,2.9,z),(rx*.55,.35,rz*.6),d)
  for j in range(14):x=-11+j%5*5;z=-17+j//5*13;b.tube([(x,2,z),(x+2,2,z+1)],.45,t)
  rot=(1.1,0,-.22)
 elif k=='pita':
  # A single half pocket. The split is open geometry, never two solid disks.
  for side in (-1,1):
   pts=[]
   for y in np.linspace(-14,14,32):
    width=math.sqrt(max(0,1-(y/15)**2))*22
    for u in np.linspace(-1,1,31):pts.append((width*u,y,side*(1+4*max(0,(y+14)/28))+.7*math.cos(u*math.pi/2)))
   ix=[]
   for row in range(31):
    for col in range(30):o=row*31+col;ix += [o,o+1,o+31,o+1,o+32,o+31]
   b.mesh(pts,ix,a if side==-1 else i)
  b.tube([(-18,-9,0),(-10,-14,0),(0,-15,0),(10,-14,0),(18,-9,0)],1.2,a)
  b.tube([(-21,7,5),(0,15,5),(21,7,5)],.7,t);rot=(.3,.15,.16)
 elif k=='cinnamon_roll':
  b.profile([(0,-8),(13,-8),(17,-4),(17,5),(14,8),(0,8)],color=a)
  pts=[]
  for u in np.linspace(0,math.pi*6,220):rr=1+u*.75;pts.append((rr*math.cos(u),9,rr*math.sin(u)))
  b.tube(pts,1.2,i);b.tube([(x,y+.7,z) for x,y,z in pts],.4,d)
  b.tube([(16,5,0),(22,10,1),(25,17,0)],2.3,i)
  b.tube([(-9,10,-5),(-4,11,4),(4,11,7),(10,10,0)],1.2,t);rot=(.94,0,.35)
 elif k=='scone':
  q=_Builder(a);q.wedge([(-19,-13),(18,-10),(-2,19)],10,a);q.wedge([(-17,-11),(16,-9),(-2,17)],5,i,y=1)
  pose(b,q,(-5,-6,0),(.75,0,-.2));q=_Builder(i);q.wedge([(-12,-9),(10,-7),(0,12)],6,i);q.wedge([(-11,-8),(9,-6),(0,10)],.7,t,y=3.3);pose(b,q,(14,13,6),(.85,0,.5))
  for j in range(18):t0=j*2.4;seed(b,(-4+12*math.cos(t0),-4+9*math.sin(t0),6),i,(1.2,1.5,.7))
 elif k=='muffin':
  b.profile([(0,-22),(9,-22),(12,-3),(0,-2)],color=t)
  for j in range(17):t0=j*math.tau/17;b.tube([(9*math.cos(t0),-21,9*math.sin(t0)),(12*math.cos(t0),-3,12*math.sin(t0))],.35,d)
  b.ball((-2,4,0),(17,12,13),a);b.ball((10,0,9.3),(7,10,3),i);crumb(b,(10,0,13),5.5,8,i,d,14)
  for j in range(13):t0=j*2.4;seed(b,(-2+13*math.cos(t0),9+3*math.sin(t0),8*math.sin(t0)),d,(1.8,1.2,1.4))
  rot=(.18,-.12,-.1)
 elif k=='ciabatta':
  b.box((-6,0,-3),(45,13,19),a,.08);b.box((-6,1,6),(43,10,2),i,.08);crumb(b,(-6,1,7.5),20,4.1,i,d,18,rect=True)
  q=_Builder(a);q.box((0,0,-1),(15,12,3),a);crumb(q,(0,0,1),6.7,5,i,d,8,rect=True);pose(b,q,(20,-9,8),(0,.25,-.32));rot=(.15,0,.05)
 elif k=='pumpernickel':
  b.box((-10,1,-6),(20,35,17),a,.08)
  for x,y,z,ang in [(8,-3,6,-.2),(19,-5,13,-.42)]:
   q=_Builder(a);q.box((0,0,0),(19,31,3),a);crumb(q,(0,0,1.8),8.3,14,i,d,70,rect=True)
   for j in range(14):seed(q,(-7+j%4*4,-11+j//4*7,2),t,(.5,.8,.25))
   pose(b,q,(x,y,z),(0,.15,ang))
 elif k=='injera':
  # One paper-thin rolled edge and draped sheet; pores are recessed cavities.
  pts=[]
  for row in range(35):
   y=-19+38*row/34
   for col in range(41):x=-22+44*col/40;pts.append((x,y,1.8*math.sin(x*.19)+1.3*math.cos(y*.22)))
  ix=[]
  for row in range(34):
   for col in range(40):o=row*41+col;ix += [o,o+1,o+41,o+1,o+42,o+41]
  b.mesh(pts,ix,a)
  for j in range(90):t0=j*2.4;rr=math.sqrt((j+.5)/90);x=20*rr*math.cos(t0);y=17*rr*math.sin(t0);seed(b,(x,y,1.8*math.sin(x*.19)+1.3*math.cos(y*.22)+.15),d,(.55,.65,.2))
  q=_Builder(a);q.profile([(3,-20),(4.5,-20),(4.5,20),(3,20),(3,-20)],color=i);pose(b,q,(-20,0,5),(0,0,.1));rot=(.12,.25,-.15)
 elif k=='lavash':
  flake(b,[(-22,-22,0),(-17,14,1),(-4,26,2),(11,19,0),(21,-17,-2),(5,-24,0)],a)
  flake(b,[(-14,-21,4),(15,-19,6),(2,10,2)],i)
  for j in range(23):x=-16+j%6*6;y=-17+j//6*10;seed(b,(x,y,1.6),d,(1.6,1,.28))
  b.tube([(-17,-18,1),(-8,-4,3),(-3,18,3)],.35,t);rot=(0,-.25,.12)
 elif k=='grissini':
  for j in range(6):
   x=-14+j*5;pts=[(x-7,-25+j%2*6,0),(x,0,j%2*4),(x+8,24-j%3*3,2)];b.tube(pts,1.35+j%2*.2,a if j%2 else i)
   for n in range(7):u=(n+.5)/7;seed(b,(x-6+14*u,-22+43*u,2.2+j%2*2),t,(.4,.7,.25))
  rot=(.1,0,-.3)
 elif k=='knackebrod':
  # A broken ring segment cannot read as a crumpet disk.
  pts=[(23*math.cos(t0),22*math.sin(t0),0) for t0 in np.linspace(.1,math.pi*1.43,45)]+[(5*math.cos(t0),5*math.sin(t0),0) for t0 in np.linspace(math.pi*1.43,.1,30)]
  flake(b,pts,a);flake(b,[(4,-14,5),(19,-21,5),(17,-3,5)],i)
  for j in range(60):
   t0=j*2.4;rr=7+14*((j+.5)/60);x=rr*math.cos(t0);y=rr*math.sin(t0)
   if math.atan2(y,x)%(math.tau)<math.pi*1.43:seed(b,(x,y,1),d,(.5,.8,.25))
  rot=(.1,.15,-.15)
 elif k=='simit':
  # Two actual helical dough ropes; lower opening torn apart, sesame on crust.
  for strand in (0,math.pi):
   pts=[]
   for u in np.linspace(.2,math.tau-.35,180):rr=16+1.8*math.sin(u*10+strand);pts.append((rr*math.cos(u),rr*.8*math.sin(u),1.8*math.cos(u*10+strand)))
   b.tube(pts,2.2,a)
  for j in range(100):u=.2+(math.tau-.55)*(j+.5)/100;rr=16+1.8*math.sin(u*10);seed(b,(rr*math.cos(u),rr*.8*math.sin(u),3.1),t,(.5,.8,.35))
  for p in [(17,3,1),(14,-6,1)]:b.ball(p,(2,2,1.2),i)
  rot=(.1,-.25,.25)
 elif k=='pide':
  b.wedge([(-28,0),(-19,-10),(17,-10),(29,0),(17,10),(-19,10)],2,i)
  loop(b,[(-28,1,0),(-19,2,-10),(17,2,-10),(29,1,0),(17,2,10),(-19,2,10)],2,a)
  for j in range(28):t0=j*2.4;rr=math.sqrt((j+.5)/28);x=21*rr*math.cos(t0);z=7*rr*math.sin(t0);seed(b,(x,2,z),C('8D4C2D') if j%3 else t,(1.5,1,1.4))
  for x in (-23,24):b.tube([(x,1,-3),(x,6,0),(x,1,3)],1.5,a)
  rot=(.95,0,-.3)
 elif k=='english_muffin':
  for p,ang,sc in [((-11,3,-1),-.23,1),((13,-8,7),.3,.9)]:
   q=_Builder(a);q.ball((0,0,-2),(13,13,3),a);crumb(q,(0,0,1.5),11.5,11.5,i,d,35)
   for j in range(17):t0=j*2.4;r=10*math.sqrt((j+.5)/17);q.tube([(r*math.cos(t0),r*math.sin(t0),1),(r*math.cos(t0)+1,r*math.sin(t0)+1.5,3)],.45,i)
   pose(b,q,p,(.1,.1,ang),(sc,sc,sc))
 elif k=='crumpet':
  b.profile([(0,-6),(18,-6),(18,4),(0,4)],color=a)
  # Perforated top is built in XY then lies on the actual horizontal face.
  q=_Builder(i);crumb(q,(0,0,0),16.5,16.5,i,d,42);pose(b,q,(0,4.2,0),(-math.pi/2,0,0))
  b.box((3,6,-2),(10,2,8),t,.2);b.tube([(7,5,0),(13,5,1),(18,3,2),(18,-2,2)],1.2,t);rot=(1.05,0,-.12)
 elif k=='arepa':
  b.ball((-4,0,-3),(21,17,4),a);b.ball((-3,0,2),(20,16,2),i)
  for j in range(17):t0=j*2.4;rr=math.sqrt((j+.5)/17);seed(b,(-4+17*rr*math.cos(t0),13*rr*math.sin(t0),4),d,(1.1,.8,.3))
  q=_Builder(a);q.ball((0,0,0),(13,7,3),a);crumb(q,(0,0,3.1),11,5.7,i,d,24);pose(b,q,(8,-16,8),(0,.15,-.2));rot=(.12,-.15,.12)
 elif k=='cornbread':
  b.wedge([(-23,-13),(17,-13),(23,4),(3,13),(-23,11)],19,a)
  b.wedge([(-21,-12),(15,-12),(20,4),(2,11),(-21,10)],15,i)
  for j in range(40):t0=j*2.4;r=math.sqrt((j+.5)/40);seed(b,(17*r*math.cos(t0),10,9*r*math.sin(t0)),i if j%3 else t,(1.3,.7,1.2))
  for j in range(7):seed(b,(19+j%3*3,-5-j//3*3,10+j%2*3),i,(1.5,1.2,1.4))
  rot=(.65,0,.25)
 elif k=='mantou':
  q=_Builder(a);q.profile([(0,-14),(12,-14),(15,-8),(15,9),(10,14),(0,14)],color=a);pose(b,q,(-6,3,-1),(.15,.1,-.35))
  b.ball((10,-6,9),(9,10,3),i)
  for j in range(14):
   x=6+j*.6;b.tube([(x,3,10),(x+3,-8,12),(x+10,-18,8)],.5,i)
  b.tube([(9,2,12),(12,7,12),(17,4,12),(16,-1,12)],.65,t);rot=(.05,0,.05)
 elif k=='fa_gao':
  b.profile([(0,-22),(10,-22),(15,-3),(10,3),(0,3)],color=a)
  for j in range(4):
   t0=j*math.pi/2+.3;x=8*math.cos(t0);z=8*math.sin(t0);q=_Builder(a);q.ball((0,4,0),(8,10,7),a);q.ball((-2,7,4),(5,7,1.7),i);pose(b,q,(x,-1,z),(0,t0,(-1)**j*.23))
  b.tube([(-9,7,6),(0,-1,9),(10,8,6)],1,d);b.tube([(0,1,10),(0,13,0)],.7,i);rot=(.38,.2,-.1)
 elif k=='appam':
  # Thin lace bowl; broad flaring rim and a small thick central pancake.
  b.profile([(0,-10),(6,-10),(8,-9),(15,-6),(23,2),(28,10),(27.5,10),(22,2),(14,-5),(7,-7),(0,-7)],color=a)
  b.ball((0,-7,0),(8,1.5,8),i)
  for j in range(120):t0=j*2.4;rr=15+12*(j%9)/9;y=-6+(rr-15)*1.25;seed(b,(rr*math.cos(t0),y,rr*math.sin(t0)),d,(.35,.3,.5))
  rot=(.72,0,.05)
 elif k=='idli':
  for p,sc in [((-12,7,-2),.9),((13,1,-3),.85),((0,-12,5),1)]:
   q=_Builder(a);q.ball((0,0,0),(12,5,11),a);pose(b,q,p,(.7,0,.1),(sc,sc,sc))
  q=_Builder(i);q.ball((0,0,-1),(9,6,2),a);crumb(q,(0,0,1.2),7.8,4.9,i,d,28);pose(b,q,(11,-16,12),(.1,.1,-.5))
 elif k=='parotta':
  # Torn, pulled lamination, not another intact concentric disk.
  for j in range(8):
   pts=[]
   for n in range(32):u=n/31;x=-20+40*u;y=-13+j*.9+3*math.sin(u*math.tau+j*.6);z=4*math.sin(u*math.pi)+j*.2;pts.append((x,y,z))
   for n in range(31):p=pts[n];q=pts[n+1];flake(b,[p,q,(q[0],q[1]+4+j*.2,q[2]+.5),(p[0],p[1]+4+j*.2,p[2]+.5)],i if j%3 else a)
  for j in range(4):
   pts=[(-8+j*5,-9,3),(-12+j*5,6,3),(3+j*4,20-j*2,2),(8+j*3,11,2)]
   flake(b,pts,i if j%2 else t);b.tube([pts[0],pts[1],pts[2]],.35,d)
  rot=(.15,.15,-.1)
 elif k=='michetta':
  # Five hollow petals, one raised empty shell exposes the central air chamber.
  for j in range(5):
   tt=j*math.tau/5;x=10*math.cos(tt);y=10*math.sin(tt);b.ball((x,y,-2),(9,9,6),a)
  b.ball((0,0,1),(7,7,3),d);b.ring((0,0,3),7,.7,i,axis='z')
  q=_Builder(a);q.profile([(0,-1),(8,-1),(10,3),(7,7),(0,8)],color=a);pose(b,q,(14,15,7),(1.1,.2,.3))
  for j in range(5):tt=j*math.tau/5;b.tube([(6*math.cos(tt),6*math.sin(tt),3),(18*math.cos(tt),18*math.sin(tt),1)],.7,d)
 elif k=='bread_bowl':
  b.profile([(0,-17),(10,-17),(19,-10),(22,0),(20,10),(16,15),(13,14),(17,8),(18,0),(14,-8),(7,-12),(0,-12)],color=a)
  b.profile([(0,-12),(7,-12),(14,-8),(18,0),(17,8),(13,14),(12,14),(16,7),(16,0),(12,-6),(0,-8)],color=i)
  q=_Builder(a);q.ball((0,0,-1),(15,12,2.5),a);crumb(q,(0,0,1.6),12.5,10,i,d,25);pose(b,q,(24,-7,2),(.1,.35,-.35));rot=(.62,0,-.1)
 return finish(b,rot)
