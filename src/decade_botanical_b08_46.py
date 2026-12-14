"""b08 work candidate. New identities only; dates/registry are parent-owned.
First completed geometry domain: 31 genuinely different climbing plants.
This draft is not a ready declaration or actual GPU completion count.
"""
import math
import numpy as np
from types import MappingProxyType
from calendar_catalog import ObjectSpec
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
_ROWS='''
ancistrocladus_heyneanus|안키스트로클라두스 헤이네아누스|Ancistrocladus heyneanus|hook|47764C|D99B65|62533A|굵어진 갈고리 가지와 한쪽에 모인 길고 광택 나는 잎
artabotrys_hexapetalus|아르타보트리스 헥사페탈루스|Artabotrys hexapetalus|hook|5A8B47|D7C353|77653D|낚싯바늘 같은 꽃자루와 비틀린 여섯 노랑녹색 화피
uncaria_guianensis|운카리아 귀아넨시스|Uncaria guianensis|hook|45845F|E0DDB2|82563C|마주난 잎 아래 한 쌍의 굽은 발톱과 둥근 꽃차례
hugonia_mystax|후고니아 미스탁스|Hugonia mystax|hook|75954C|E1B337|986643|스프링처럼 둥글게 말린 한 쌍의 가지와 노란 오판화
 gnetum_ula|그네툼 울라|Gnetum ula|twine|3C7758|C45B46|68513C|굵은 목질 덩굴의 마디와 넓은 마주난 잎, 마디진 생식 이삭
entada_rheedii|엔타다 레에디|Entada rheedii|tendril|5B8C56|945C3D|D9BF87|이회깃꼴 잎과 끝의 갈라진 덩굴손, 매우 큰 마디 꼬투리
schnella_guianensis|슈넬라 귀아넨시스|Schnella guianensis|tendril|65915E|BF9071|6B503A|납작하게 물결치는 원숭이사다리 줄기와 두 갈래 잎
 desmoncus_polyacanthos|데스몬쿠스 폴리아칸토스|Desmoncus polyacanthos|cirrus|378B64|BFB77C|6E613D|긴 깃꼴 잎 끝에서 뒤로 굽은 낚싯갈고리형 잎가시
calamus_rotang|칼라무스 로탕|Calamus rotang|cirrus|7B9A43|D5AA50|89714B|마디와 가시 잎집이 있는 등나무야자 덩굴, 가는 채찍 부속지
lygodium_japonicum|실고사리|Lygodium japonicum|rachis|4E9B71|B69454|53723F|잎축 자체가 길게 감기며 옆으로 달리는 삼각형 갈라진 소엽
 gloriosa_superba|글로리오사 수페르바|Gloriosa superba|leaftip|559559|D64735|ECD05A|잎 끝이 덩굴손으로 말리고 뒤로 젖힌 붉고 노란 여섯 화피
cobaea_scandens|코바이아 스칸덴스|Cobaea scandens|leaflet|618D59|8D6DAD|B4A670|끝 소엽이 갈라진 덩굴손이 되고 녹색 받침 위 큰 보라 종꽃
bignonia_capreolata|비그노니아 카프레올라타|Bignonia capreolata|adhesive|3F7E54|CC6B31|E1AB50|세 갈래 덩굴손 끝의 흡착판과 한 쌍의 길쭉한 잎, 주황 통꽃
amphilophium_crucigerum|암필로피움 크루키게룸|Amphilophium crucigerum|adhesive|668C49|D4B571|776344|잎끝 갈라진 흡착 덩굴손과 둥근 잎, 부푼 나무질 삭과
 dolichandra_unguis_cati|돌리칸드라 운귀스카티|Dolichandra unguis-cati|claw|69A34F|E9CB35|A68E55|세 갈래 고양이발톱 덩굴손과 두 잎, 큰 노란 나팔꽃
mutisia_spinosa|무티시아 스피노사|Mutisia spinosa|leaftip|829C6E|D47B9B|E8BD6A|갈라진 잎 끝 갈고리와 긴 분홍 방사꽃잎, 원통형 총포
smilax_aspera|스밀락스 아스페라|Smilax aspera|stipule|548E5B|AC4545|77683F|가시 줄기와 잎자루 양쪽 덩굴손, 심장형 가죽 잎과 붉은 열매
cissus_sulcicaulis|키수스 술키카울리스|Cissus sulcicaulis|adhesive|418C68|B9686B|61513D|세로 골진 굵은 덩굴과 잎 반대편에 갈라지는 흡착 덩굴손
serjania_caracasana|세르야니아 카라카사나|Serjania caracasana|tendril|779746|B88F54|D5C193|세 장씩 갈라진 잎, 쌍 덩굴손과 세 날개 시과
thinouia_scandens|티누이아 스칸덴스|Thinouia scandens|tendril|498661|D2B98D|806C4D|삼출 잎 아래 쌍 덩굴손과 프로펠러 같은 세 날개 열매
hippocratea_volubilis|히포크라테아 볼루빌리스|Hippocratea volubilis|branch|6B946A|B87160|7B5C41|가지를 감아 잡는 목질 줄기와 넓은 세 날개 삭과
perianthomega_vellozoi|페리안토메가 벨로조이|Perianthomega vellozoi|petiole|577C69|B48EBC|D4A96B|잎자루 자체가 말려 붙잡는 큰 두 잎과 연보라 통꽃
omphalea_diandra|옴팔레아 디안드라|Omphalea diandra|twine|558C48|D6C269|BA8F4F|가늘어지는 줄기 끝 감김, 큰 심장형 잎과 목질화된 큰 구형 열매
mendoncia_coccinea|멘돈키아 코키네아|Mendoncia coccinea|twine|53865D|C9443E|A46B69|털 난 마주난 잎 사이 한 쌍의 붉은 긴 통꽃과 큰 포엽
congea_tomentosa|콘게아 토멘토사|Congea tomentosa|twine|6F957E|C99AC4|90755B|잔털 잎과 세 장씩 모인 큰 분홍 포엽의 느슨한 꽃차례
petrea_volubilis|페트레아 볼루빌리스|Petrea volubilis|twine|3C7D67|9274B7|C2A0D0|거친 큰 잎과 길게 늘어진 오각 별꽃받침 사슬
bomarea_edulis|보마레아 에둘리스|Bomarea edulis|twine|659B56|C76C69|D9BD61|뒤집힌 좁은 잎의 감는 줄기와 옆으로 늘어진 다발 종꽃
anredera_cordifolia|안레데라 코르디폴리아|Anredera cordifolia|twine|73A356|ECE4BF|B5A172|육질 심장잎 사이 공중 주아와 긴 흰 꽃차례
pereskia_aculeata|페레스키아 아쿨레아타|Pereskia aculeata|spine|528D60|F0D98E|945E3F|목질 줄기의 굽은 가시, 실제 넓은 잎이 있는 덩굴 선인장
celastrus_scandens|켈라스트루스 스칸덴스|Celastrus scandens|twine|9DAB50|D3953F|B54539|비틀린 목질 줄기, 노란 껍질 세 갈래가 벌어진 붉은 씨
manettia_cordifolia|마네티아 코르디폴리아|Manettia cordifolia|twine|467B56|D95741|ECCF6B|길게 감는 가는 줄기와 심장형 잎, 크게 늘어진 붉은 관꽃
'''
DATA={v[0]:v[1:] for v in ([p.strip() for p in line.split('|')] for line in _ROWS.strip().splitlines())}
COLORS=MappingProxyType({k:'#'+v[3] for k,v in DATA.items()})
SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_botanical_b08_'+k,'#'+v[3],1,1,10,30,v[6]) for k,v in DATA.items()})
SOURCE_INFO={k:{'scientific_name':v[1],'theme':'덩굴식물의 부착 방식','climbing_mechanism':v[2]} for k,v in DATA.items()}
SOURCES=['https://naturalhistory.si.edu/research/botany/research/lianas-and-climbing-plants-neotropics/climbing-mechanisms','https://www.mobot.org/MOBOT/Research/APweb/top/characters.htm','https://www.ipni.org/n/77111925-1','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:71944-1/general-information','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:190299-2/general-information','https://powo.science.kew.org/taxon/63283-1','https://www.rhs.org.uk/plants/2345/bomarea-edulis/details','https://cotram.org/taxa/index.php?clid=0&taxauthid=1&tid=147634']
GROUPS={'botanical_b08_climbers':list(DATA)}
def C(s):return tuple((int(s[n:n+2],16)/255.)**2.2 for n in (0,2,4))
def pose(b,q,pos=(0,0,0),rot=(0,0,0),scale=(1,1,1)):b.parts+=_copy_pose(q.finish(),rot,scale,pos)
def leaf(b,p,end,w,c,vein,lobes=0,heart=False):
 p=np.array(p,float);v=np.array(end,float)-p;side=np.cross(v,(0,0,1))
 if np.linalg.norm(side)<.01:side=np.array((1.,0,0))
 side/=np.linalg.norm(side);vs=[];mid=[];N=33
 for back in (False,True):
  for j,u in enumerate(np.linspace(0,1,N)):
   r=math.sin(math.pi*u)**.65
   if heart:r=max(r,.35*(1-u))
   if lobes:r*=.65+.35*math.cos(u*math.tau*lobes)
   q=p+v*u+np.array((0,0,2*math.sin(math.pi*u)))
   if not back:mid.append(q+np.array((0,0,.8)))
   for t in (-1,0,1):vs.append(q+side*w*r*t+np.array((0,0,(.22 if back else -.22)*r+.6*(1-t*t))))
 ix=[];off=N*3
 for j in range(N-1):
  for n in (0,1):
   o=j*3+n;ix += [o,o+1,o+3,o+1,o+4,o+3,o+off,o+3+off,o+1+off,o+1+off,o+3+off,o+4+off]
  for n in (0,2):o=j*3+n;ix += [o,o+3,o+off,o+3,o+3+off,o+off]
 b.mesh(vs,ix,c);b.tube(mid,.22,vein)
def veinleaf(b,p,end,w,c,v,n=5,heart=False):
 leaf(b,p,end,w,c,v,heart=heart);p=np.array(p,float);d=np.array(end)-p;s=np.cross(d,(0,0,1));s/=max(np.linalg.norm(s),.01)
 for j in range(1,n):
  u=j/n;q=p+d*u+np.array((0,0,2.8*math.sin(math.pi*u)))
  for sign in (-1,1):b.tube([q,q+d*.1+sign*s*w*math.sin(math.pi*u)*.85],.13,v)
def coil(b,p,r,L,c,turns=2,axis='y',thick=.45):
 x,y,z=p;pts=[]
 for u in np.linspace(0,turns*math.tau,100):
  if axis=='y':pts.append((x+r*math.cos(u),y+L*u/(turns*math.tau),z+r*math.sin(u)))
  else:pts.append((x+L*u/(turns*math.tau),y+r*math.sin(u),z+r*math.cos(u)))
 b.tube(pts,thick,c)
def star(b,p,n,r,c,eye):
 for j in range(n):t=j*math.tau/n;leaf(b,p,(p[0]+r*math.cos(t),p[1]+r*math.sin(t),p[2]),r*.3,c,c)
 b.ball((p[0],p[1],p[2]+1),(r*.17,r*.17,.5),eye)
def tube_flower(b,p,end,r,c,lip,petals=5):
 p=np.array(p,float);v=np.array(end)-p;up=v/np.linalg.norm(v);s=np.cross(up,(0,0,1))
 if np.linalg.norm(s)<.01:s=np.array((1.,0,0))
 s/=np.linalg.norm(s);n=np.cross(up,s);vs=[]
 for u in np.linspace(0,1,35):
  rr=r*(.18+.82*u*u)
  for t in np.linspace(0,math.tau,49):vs.append(p+v*u+s*rr*math.cos(t)+n*rr*math.sin(t))
 ix=[]
 for j in range(34):
  for q in range(48):o=j*49+q;ix += [o,o+1,o+49,o+1,o+50,o+49]
 b.mesh(vs,ix,c)
 b.tube([np.array(end)+s*r*math.cos(t)+n*r*math.sin(t) for t in np.linspace(0,math.tau,80)],.35,lip,True)
 b.ball(tuple(np.array(end)-up*2),(r*.6,r*.6,.7),C('674239'))
def twig(b,p,end,c,r=1):b.tube([p,((p[0]+end[0])*.5+2,(p[1]+end[1])*.5,(p[2]+end[2])*.5),end],r,c)
def finish(b,rot=(0,0,0)):
 parts=_copy_pose(b.finish(),rot);xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);sc=66/max(hi-lo);mid=(lo+hi)/2
 return [((np.column_stack(((v[:,:3]-mid)*sc,v[:,3:])).astype('f4'),ix),c,m,r) for (v,ix),c,m,r in parts]

def _climber(b,k,a,i,c):
 if k=='ancistrocladus_heyneanus':
  twig(b,(-18,-22,0),(7,7,0),c,2)
  for j in range(3):
   p=(-6+j*6,-7+j*9,0);b.tube([p,(p[0]+9,p[1]+5,0),(p[0]+11,p[1]+11,0),(p[0]+6,p[1]+13,0),(p[0]+3,p[1]+10,0)],1.4,i)
  for j in range(4):veinleaf(b,(0,0+j*3,0),(-22+j*8,25+j%2*5,1),4,a,i)
 elif k=='artabotrys_hexapetalus':
  twig(b,(-18,-20,0),(13,15,0),c,1.5)
  for p,end in [((-10,-10,0),(-26,2,0)),((1,1,0),(24,5,0)),((10,12,0),(6,30,0))]:veinleaf(b,p,end,5,a,c)
  b.tube([(0,0,0),(-5,9,1),(-12,9,2),(-15,3,2),(-11,0,2)],1.1,c)
  for j in range(6):t=j*math.tau/6;leaf(b,(-14,3,4),(-14+15*math.cos(t),3+15*math.sin(t),4),2.1,i,c)
 elif k=='uncaria_guianensis':
  twig(b,(0,-23,0),(0,23,0),c,1.3)
  for y in (-12,5):
   for side in (-1,1):
    veinleaf(b,(0,y,0),(side*23,y+11,0),6,a,C('A2B875'));b.tube([(side*2,y-2,0),(side*7,y-7,1),(side*10,y-5,2)],.9,c)
  b.ball((5,24,0),(5,5,4),i)
  for j in range(35):t=j*2.4;r=4*math.sqrt((j+.5)/35);b.tube([(5,24,0),(5+r*math.cos(t),24+r*math.sin(t),4)],.3,i)
 elif k=='hugonia_mystax':
  twig(b,(-12,-20,0),(6,20,0),c,1.8)
  for side in (-1,1):
   b.tube([(0,-4,0),(side*9,0,0)],1.2,c);coil(b,(side*13,2,0),4,0,i,1.4,'y',.85)
   veinleaf(b,(0,9,0),(side*21,22,0),5,a,c)
  star(b,(0,26,4),5,8,i,C('A36A2E'))
 elif k=='gnetum_ula':
  coil(b,(0,-22,0),7,42,c,1.2,thick=2.5)
  for j in range(3):
   y=-14+j*13
   for side in (-1,1):veinleaf(b,(0,y,3),(side*20,y+10,3),6.5,a,C('A6B46C'))
  for y in (-8,10):
   b.tube([(9,y,5),(18,y+3,5)],1,i)
   for j in range(5):b.ring((11+j*1.6,y+1+j*.35,5),1,.5,i)
 elif k=='entada_rheedii':
  # Huge articulated pod, a complete living climber's attached fruit, not a second raw crop.
  twig(b,(-15,-2,-1),(16,20,0),c,1.1)
  for y in (3,14):
   b.tube([(-5,y,0),(-24,y+9,0)],.55,a)
   for j in range(5):
    p=(-8-j*3,y+2+j,0)
    for side in (-1,1):leaf(b,p,(p[0]+side*4,p[1]+4,0),1.4,a,c)
  b.tube([(10,15,0),(18,25,0)],.6,a);coil(b,(20,27,0),3,0,a,1.5)
  for j in range(5):b.ball((-13+j*8,-12+j*.8,2),(4.5,7,2),i);b.tube([(-17+j*8,-6+j*.8,3),(-9+j*8,-6+j*.8,3)],.5,c)
 elif k=='schnella_guianensis':
  for j in range(35):u=j/34;x=-22+44*u;y=5*math.sin(u*math.pi*5);b.box((x,y,0),(2,6,2),c,-.4*math.cos(u*math.pi*5))
  twig(b,(14,0,0),(9,19,0),c,.8)
  for side in (-1,1):leaf(b,(9,18,0),(9+side*9,31,1),5,a,i,heart=True)
  coil(b,(-15,10,0),4,4,i,1.5,thick=.55)
 elif k=='desmoncus_polyacanthos':
  b.tube([(-19,-22,0),(-5,-7,0),(10,8,0),(22,23,0)],.9,c)
  for j in range(6):
   x=-15+j*4;y=-17+j*4
   for side in (-1,1):leaf(b,(x,y,0),(x+side*15,y+12,0),1.5,a,i)
  for j in range(4):
   x=9+j*4;y=8+j*4
   for side in (-1,1):b.tube([(x,y,0),(x+side*5,y+6,0),(x+side*8,y+3,1),(x+side*6,y,1)],.55,i)
 elif k=='calamus_rotang':
  b.tube([(-12,-25,0),(-7,-8,0),(-10,8,0),(-5,24,0)],2.2,c)
  for j in range(4):
   x=-10+j%2*3;y=-20+j*13;b.ring((x,y,0),2.7,.6,i)
   for side in (-1,1):b.tube([(x,y,0),(x+side*6,y-4,2)],.55,i)
  for j in range(6):leaf(b,(-7,9+j*2,0),(10+j*3,11+j*4,0),1.8,a,i)
  b.tube([(-6,-3,0),(11,1,0),(22,-5,0),(27,2,0)],.6,c)
  for x,y in [(12,0),(18,-2),(23,-3)]:b.tube([(x,y,0),(x-2,y-4,1)],.4,i)
 elif k=='lygodium_japonicum':
  coil(b,(0,-22,0),6,46,c,1.5,thick=.75)
  for j in range(5):
   y=-16+j*9;side=(-1)**j;twig(b,(0,y,3),(side*21,y+7,3),a,.45)
   for n in range(4):
    x=side*(4+n*4);yy=y+1+n
    for s in (-1,1):leaf(b,(x,yy,3),(x+side*4,yy+s*6,3),2.1,a,i,lobes=2)
 elif k=='gloriosa_superba':
  b.tube([(-4,-22,0),(1,-2,0),(-5,18,0)],.8,c)
  for j in range(4):
   y=-17+j*10;side=(-1)**j;leaf(b,(0,y,0),(side*19,y+9,0),3.5,a,C('B3C778'));coil(b,(side*20,y+11,0),2.5,1,a,1.25,thick=.35)
  for j in range(6):
   t=j*math.tau/6;p=(-5,19,2);end=(-5+13*math.cos(t),19+13*math.sin(t),3);leaf(b,p,end,2.3,i,c,lobes=4);leaf(b,p,(-5+8*math.cos(t),19+8*math.sin(t),4),1.2,c,c)
  for j in range(6):t=j*math.tau/6;b.tube([(-5,19,3),(-5+9*math.cos(t),19+5*math.sin(t),8)],.3,c)
 elif k=='cobaea_scandens':
  b.tube([(-11,-24,0),(-3,-4,0),(-8,17,0)],.9,c)
  for y in (-15,-2):
   for side in (-1,1):leaf(b,(-5,y,0),(-5+side*17,y+8,0),4.8,a,c)
  for side in (-1,1):coil(b,(-6+side*8,21,0),3,2,c,1.3,thick=.5)
  tube_flower(b,(6,9,0),(15,-6,9),9,i,c)
  for j in range(5):t=j*math.tau/5;leaf(b,(6,9,0),(6+9*math.cos(t),9+9*math.sin(t),2),2.5,a,c)
 elif k in ('bignonia_capreolata','amphilophium_crucigerum','dolichandra_unguis_cati'):
  if k=='bignonia_capreolata':
   b.tube([(-18,-22,0),(-1,-4,0),(13,18,0)],1,c)
   for x,y,side in [(-10,-14,-1),(-10,-14,1),(6,8,-1),(6,8,1)]:veinleaf(b,(x,y,0),(x+side*13,y+10,0),4.5,a,c)
   for p,end in [((0,4,2),(-7,16,9)),((10,10,2),(22,14,10))]:tube_flower(b,p,end,5,i,c)
   origin=(-8,-4,1)
  elif k=='amphilophium_crucigerum':
   b.tube([(-13,-20,0),(-6,0,0),(4,23,0)],1.5,c)
   for side in (-1,1):leaf(b,(-5,1,0),(side*24,16,0),8,a,i,heart=True)
   b.ball((11,-13,1),(7,10,5),i)
   for j in range(6):t=j*math.tau/6;b.tube([(11+5*math.cos(t),-21,1+4*math.sin(t)),(11+7*math.cos(t),-13,1+5*math.sin(t)),(11+5*math.cos(t),-5,1+4*math.sin(t))],.4,c)
   origin=(2,22,0)
  else:
   b.tube([(-16,-23,0),(-8,-3,0),(2,23,0)],1,a)
   for side in (-1,1):leaf(b,(-9,-5,0),(-9+side*15,3,0),3.5,a,c)
   tube_flower(b,(0,8,0),(16,15,10),10,i,c);origin=(-8,-3,1)
  b.tube([origin,(origin[0]+9,origin[1]+4,0)],.5,c)
  for j in range(3):
   x=origin[0]+10+j*4;y=origin[1]+5+j*3
   if k=='dolichandra_unguis_cati':b.tube([(origin[0]+9,origin[1]+4,0),(x+3,y+4,1),(x+5,y,1)],.55,c)
   else:b.tube([(origin[0]+9,origin[1]+4,0),(x,y,0),(x+2,y+4,0)],.45,c);b.ball((x+2,y+4,.5),(1.4,1.4,.45),i)
 elif k=='mutisia_spinosa':
  b.tube([(-10,-22,0),(-2,-5,0),(5,20,0)],1,c)
  for j in range(4):
   y=-15+j*9;side=(-1)**j;leaf(b,(-5,y,0),(side*19,y+7,0),2.2,a,c,lobes=3);coil(b,(side*21,y+9,0),2,0,c,1,thick=.35)
  b.profile([(0,0),(3,0),(4,8),(0,8)],(5,15,0),a)
  for j in range(12):t=j*math.tau/12;leaf(b,(5,23,3),(5+14*math.cos(t),23+14*math.sin(t),3),1.2,i,c)
 elif k=='smilax_aspera':
  b.tube([(-16,-22,0),(-6,-3,0),(13,22,0)],1,c)
  for j in range(5):
   y=-17+j*9;x=-12+j*5;side=(-1)**j;veinleaf(b,(x,y,0),(x+side*13,y+13,1),6,a,C('B4BE75'),heart=True);b.tube([(x,y,0),(x-3,y-1,3)],.55,c)
  for side in (-1,1):coil(b,(6+side*7,14,0),3,2,c,1.5,thick=.35)
  for j in range(8):t=j*2.4;b.ball((18+5*math.cos(t),-9+5*math.sin(t),3),(2.5,2.5,2.2),i)
 elif k=='cissus_sulcicaulis':
  b.tube([(-17,-20,0),(-9,0,0),(8,23,0)],2,c)
  for off in (-1.2,1.2):b.tube([(-17+off,-20,1.4),(-9+off,0,1.4),(8+off,23,1.4)],.3,i)
  for side in (-1,1):veinleaf(b,(-8,-1,0),(-8+side*20,14,0),6.5,a,c)
  for j in range(3):
   x=5+j*5;y=-4+j*4;b.tube([(-8,-4,0),(x,y,0),(x+4,y+7,0)],.5,i);b.ball((x+4,y+7,1),(1.6,1.6,.5),i)
 elif k in ('serjania_caracasana','thinouia_scandens'):
  diagonal=k=='thinouia_scandens';twig(b,(-17,-23,0),(10,21,0),c,1)
  for j in range(2):
   x=-8+j*8;y=-11+j*17
   for n in range(3):t=(n-1)*.8;leaf(b,(x,y,0),(x+13*math.sin(t),y+14*math.cos(t),0),3.5,a,c,lobes=2 if not diagonal else 0)
   for side in (-1,1):coil(b,(x+side*8,y-4,0),2.5,0,i,1.2,thick=.35)
  p=(18,-12,4) if diagonal else (-19,18,4)
  for j in range(3):t=j*math.tau/3+(.3 if diagonal else 0);leaf(b,p,(p[0]+12*math.cos(t),p[1]+12*math.sin(t),p[2]),4,i,c)
 elif k=='hippocratea_volubilis':
  b.tube([(-24,-16,0),(-13,-7,0),(-2,0,1),(11,4,2),(18,14,2),(10,22,2)],1.4,c)
  for p,end in [((-12,-6,0),(-22,10,1)),((0,0,1),(6,19,2)),((16,9,2),(28,23,2))]:leaf(b,p,end,4.8,a,c)
  for j in range(3):t=j*math.tau/3;leaf(b,(12,-12,2),(12+12*math.cos(t),-12+12*math.sin(t),2),6,i,c)
 elif k=='perianthomega_vellozoi':
  b.tube([(-14,-23,0),(-3,-7,0),(7,18,0)],1,c)
  for side in (-1,1):
   coil(b,(side*7,0,0),3,4,c,1,thick=.7);veinleaf(b,(side*9,3,0),(side*25,19,1),7,a,c)
  tube_flower(b,(3,13,0),(2,30,8),6,i,C('D9BBDF'));tube_flower(b,(10,14,0),(21,27,9),5,i,C('D9BBDF'))
 elif k=='omphalea_diandra':
  coil(b,(-3,-20,0),7,40,c,1,thick=1.7)
  for p,end in [((-4,-10,0),(-25,7,0)),((0,4,1),(23,18,1))]:veinleaf(b,p,end,10,a,i,heart=True)
  b.ball((13,-13,2),(8,8,7),i);b.ring((13,-13,2),7,.35,c,axis='z')
 elif k=='mendoncia_coccinea':
  b.tube([(-7,-23,0),(-10,-5,0),(0,10,0),(11,26,0)],1,c)
  for y in (-12,9):
   for side in (-1,1):veinleaf(b,(-4,y,0),(-4+side*17,y+9,0),6,a,c)
  for x,y in [(1,0),(12,16)]:
   for side in (-1,1):leaf(b,(x,y,2),(x+side*4,y+8,3),2,c,i)
   tube_flower(b,(x,y+5,3),(x+10,y-8,7),3.3,i,c)
 elif k=='congea_tomentosa':
  b.tube([(-17,-23,0),(-7,-7,0),(1,11,0),(12,22,0)],1.3,c)
  veinleaf(b,(-9,-9,0),(-26,5,0),7,a,c);veinleaf(b,(-4,0,0),(15,4,0),6,a,c)
  for j in range(9):
   t=j*2.4;r=10*math.sqrt((j+.5)/9);p=(5+r*math.cos(t),19+r*math.sin(t),3)
   for n in range(3):tt=n*math.tau/3;leaf(b,p,(p[0]+6*math.cos(tt),p[1]+6*math.sin(tt),3),2.1,i,c)
 elif k=='petrea_volubilis':
  twig(b,(-17,16,0),(20,12,0),c,1.5)
  for x,side in [(-13,-1),(15,1)]:veinleaf(b,(x,15,0),(x+side*10,31,0),7,a,c)
  b.tube([(-1,16,0),(1,-3,0),(-4,-23,0)],.7,c)
  for j in range(7):
   y=10-j*5;side=(-1)**j;p=(side*6,y,3);b.tube([(0,y+1,0),p],.45,c);star(b,p,5,7,i,C('52457C'))
 elif k=='bomarea_edulis':
  b.tube([(-19,-22,0),(-9,-3,0),(-14,18,0),(1,26,0)],1,c)
  for j in range(5):
   x=-15+j%2*7;y=-15+j*8;leaf(b,(x,y,0),(x+(-1)**j*14,y+7,0),2.8,a,c)
  for j in range(6):
   x=2+j*4;y=9-j%2*5;b.tube([(0,25,0),(x,16,0),(x,y+8,0)],.5,c);tube_flower(b,(x,y+8,0),(x,y,7),3.7,i,c)
 elif k=='anredera_cordifolia':
  coil(b,(-5,-22,0),5,43,c,1.15,thick=.8)
  for j in range(4):
   y=-16+j*11;side=(-1)**j;leaf(b,(-5,y,0),(-5+side*18,y+10,0),6,a,c,heart=True);b.ball((-3,y,3),(2.7,3.5,2.5),c)
  b.tube([(0,15,0),(13,8,0),(23,-11,0)],.7,c)
  for j in range(32):t=j*2.4;x=13+j*.3;y=7-j*.55;star(b,(x+2*math.cos(t),y,2+2*math.sin(t)),5,1.6,i,c)
 elif k=='pereskia_aculeata':
  b.tube([(-15,-22,0),(-9,-4,0),(1,8,0),(15,20,0)],2,c)
  for j in range(5):
   x=-13+j*6;y=-16+j*8;side=(-1)**j;leaf(b,(x,y,0),(x+side*14,y+8,0),4.5,a,C('A6B970'));b.tube([(x,y,0),(x+3,y-2,4),(x+1,y-5,4)],.7,c)
  for j in range(8):t=j*math.tau/8;leaf(b,(15,20,3),(15+9*math.cos(t),20+9*math.sin(t),3),2.4,i,c)
 elif k=='celastrus_scandens':
  coil(b,(0,-22,0),7,42,c,1,thick=1.8)
  for j in range(3):
   y=-13+j*14;leaf(b,(0,y,2),((-1)**j*20,y+9,2),5,a,i)
  for j in range(6):
   x=-15+j*6;y=18+j%2*7;b.tube([(0,12,0),(x,y,2)],.4,c);b.ball((x,y,3),(2.8,2.8,2.8),c)
   for n in range(3):t=n*math.tau/3;leaf(b,(x,y,3),(x+5*math.cos(t),y+5*math.sin(t),4),2,i,c)
 elif k=='manettia_cordifolia':
  coil(b,(-8,-22,0),5,44,c,1.3,thick=.7)
  for j in range(4):
   y=-15+j*11;side=(-1)**j;leaf(b,(-7,y,0),(-7+side*14,y+8,0),4,a,c,heart=True)
  for x,y in [(2,17),(10,3),(0,-10)]:
   b.tube([(-5,y+4,0),(x,y+6,2)],.4,c);tube_flower(b,(x,y+6,2),(x+9,y-7,7),3.3,i,C('F1CA64'))

def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in DATA:return base_parts
 v=DATA[k];a,i,c=map(C,v[3:6]);b=_Builder(color);_climber(b,k,a,i,c)
 if not b.parts:raise ValueError('Missing actual b08 geometry: '+k)
 return finish(b,(.08,-.12,0))

# The same accepted species never becomes a second subject through a different organ.
_CARNIVORE_ROWS='''
sarracenia_purpurea|사라세니아 푸르푸레아|Sarracenia purpurea|pitfall|914A65|76A861|D5AD83|낮고 짧은 배불뚝 항아리 잎과 펼쳐진 세로 후드
sarracenia_psittacina|사라세니아 프시타키나|Sarracenia psittacina|pitfall|A64D4E|DBBA83|6F9A52|땅을 따라 누운 관 끝의 앵무새 머리형 돔과 작은 옆 입구
sarracenia_flava|사라세니아 플라바|Sarracenia flava|pitfall|B9C24C|B27848|608D4A|매우 넓게 벌어진 긴 깔때기와 위로 열린 큰 후드
sarracenia_leucophylla|사라세니아 레우코필라|Sarracenia leucophylla|pitfall|ECDFC9|9A4567|6A9755|깔때기 윗부분의 큰 흰 창과 붉은 그물 능선, 물결치는 후드
 darlingtonia_californica|달링토니아 캘리포니카|Darlingtonia californica|cobra|709F50|D1C474|9A5F49|굽어 부푼 코브라 머리 아래 작은 입과 두 갈래 물고기꼬리
heliamphora_nutans|헬리암포라 누탄스|Heliamphora nutans|spoon|A56B72|B6AD61|668D55|위가 열려 비스듬히 잘린 원뿔 관과 작은 꿀숟가락
cephalotus_follicularis|세팔로투스 폴리쿨라리스|Cephalotus follicularis|ribpitcher|8E536A|B8AA70|6F975A|굵은 세 능선의 짧은 항아리, 톱니 입술과 덮개 및 보통 잎
 drosophyllum_lusitanicum|드로소필룸 루시타니쿰|Drosophyllum lusitanicum|adhesive|9DAF54|D5C267|8C7347|한쪽으로 말리는 가늘고 긴 잎의 붉은 끝 점액샘
byblis_gigantea|비블리스 기간테아|Byblis gigantea|adhesive|83AB6C|B98ACA|D0C9B3|분지하는 직립 줄기와 사방으로 뻗은 둥근 끈끈이 잎
roridula_gorgonias|로리둘라 고르고니아스|Roridula gorgonias|resin|6F9455|D5A1AD|B49169|목질 가지 끝의 긴 좁은 수지샘 잎과 분홍 오판화
roridula_dentata|로리둘라 덴타타|Roridula dentata|resin|A4AA70|D9B2A9|956E50|크게 갈라진 톱니 잎의 수지샘과 낮게 퍼지는 목질 분지
triphyophyllum_peltatum|트리피오필룸 펠타툼|Triphyophyllum peltatum|adhesive|7D9B50|B5765F|D1B07B|생활사 중 생기는 매우 긴 끈끈이 포획잎과 평범한 넓은 잎
philcoxia_minensis|필코시아 미넨시스|Philcoxia minensis|subterranean|83A858|A895CB|D2BB8A|모래 아래의 작고 둥근 끈끈이 잎과 지상으로 나온 작은 꽃
pinguicula_vallisneriifolia|핑귀큘라 발리스네리이폴리아|Pinguicula vallisneriifolia|ribbon|7EAD62|C5BAD8|B3BC8C|바위 벽에서 아래로 늘어지는 아주 긴 리본형 끈끈이 잎
pinguicula_gypsicola|핑귀큘라 깁시콜라|Pinguicula gypsicola|linear|95AC76|AA81C2|DBCFB5|중앙에서 사방으로 뻗는 가늘고 긴 손가락형 포획잎
pinguicula_grandiflora|핑귀큘라 그란디플로라|Pinguicula grandiflora|rolledleaf|92AC59|876AB8|E8DCBC|넓고 낮은 잎의 안으로 말린 가장자리와 큰 입술형 꽃
pinguicula_laxifolia|핑귀큘라 락시폴리아|Pinguicula laxifolia|hanging|79A57C|B2A0C9|D3C8AD|가느다란 잎자루 끝에 달린 넓은 아래처진 잎과 섬세한 꽃대
pinguicula_moctezumae|핑귀큘라 목테수마이|Pinguicula moctezumae|strap|8EAE6C|CB82A5|E7C9C5|홈을 따라 접힌 매우 긴 선형 잎과 옆으로 뻗은 분홍 꽃
utricularia_vulgaris|통발|Utricularia vulgaris|bladder|71974A|D4BB42|9B7A4B|빗살 수중 잎 사이 작은 입문이 달린 타원 포획낭
utricularia_sandersonii|우트리쿨라리아 산데르소니|Utricularia sandersonii|bladder|8CB474|DDE0E2|ABBCBA|작은 지상 잎과 두 토끼귀가 선 꽃, 땅속 가는 포획낭
utricularia_quelchii|우트리쿨라리아 퀠키이|Utricularia quelchii|bladder|4E9679|CF615A|DFC0AE|길쭉한 타원 잎과 붉은 큰 입술꽃, 아래로 처진 포획낭줄기
utricularia_nelumbifolia|우트리쿨라리아 넬룸비폴리아|Utricularia nelumbifolia|bladder|3F9F7D|A692D1|BFB4DA|줄기가 중앙에 붙은 큰 방패잎과 물속의 포획낭
utricularia_reniformis|우트리쿨라리아 레니포르미스|Utricularia reniformis|bladder|78A873|AD87C6|D8C2D9|중앙이 패인 큰 콩팥잎과 짧은 뿌리줄기 포획낭, 보라꽃
utricularia_multifida|우트리쿨라리아 물티피다|Utricularia multifida|bladder|799966|D69EBA|C6BB9D|갈라진 가는 지상 잎과 넓은 치마형 꽃, 작고 단단한 포획낭
utricularia_humboldtii|우트리쿨라리아 훔볼티이|Utricularia humboldtii|bladder|568C7F|B598CC|AD9B72|위로 선 넓은 긴 잎과 굵은 주행줄기, 대표적으로 큰 포획낭
utricularia_alpina|우트리쿨라리아 알피나|Utricularia alpina|bladder|719F56|EEE9D7|DABF64|두꺼운 타원 잎과 저장 덩이줄기, 큰 흰 입술꽃과 작은 포획낭
 genlisea_aurea|겐리세아 아우레아|Genlisea aurea|corkscrew|8CA960|D3B83F|C2BA8A|지상 작은 로제트 아래 갈라져 나선으로 이어지는 포획잎
 genlisea_violacea|겐리세아 비올라케아|Genlisea violacea|corkscrew|6FA374|A484C4|B8B698|마디진 주행줄기에 달린 가는 이중 나선 포획관과 보라 입술꽃
aldrovanda_vesiculosa|알드로반다 베시쿨로사|Aldrovanda vesiculosa|snap|A6A64F|815845|D4C896|떠 있는 줄기의 돌려난 작은 조개형 덫과 긴 감각털
triantha_occidentalis|트리안타 옥키덴탈리스|Triantha occidentalis|scape|72996A|EEE8D4|D1B56F|검 모양 바닥 잎과 꽃대에만 빽빽하게 붙은 끈끈한 샘털
saxifraga_candelabrum|삭시프라가 칸델라브룸|Saxifraga candelabrum|glandbranch|72946F|EEE2C6|B39266|작게 갈라진 바닥 잎과 촛대처럼 분지한 끈끈한 꽃차례
'''
for _v in ([p.strip() for p in ln.split('|')] for ln in _CARNIVORE_ROWS.strip().splitlines()):DATA[_v[0]]=_v[1:]
GROUPS['botanical_b08_carnivores']=[ln.split('|')[0].strip() for ln in _CARNIVORE_ROWS.strip().splitlines()]
SOURCES+=['https://www.kew.org/kew-gardens/whats-in-the-gardens/carnivorous-plants','https://conservatory.ucdavis.edu/collections/carnivorous','https://academic.oup.com/plphys/article/190/1/44/6590657','https://pmc.ncbi.nlm.nih.gov/articles/PMC3268334/','https://pmc.ncbi.nlm.nih.gov/articles/PMC8379919/','https://www.nature.com/articles/s41467-026-75288-y']

def pitcher(b,pos,h,rb,rt,c,inside,hood=0,rim=.6,tilt=0,teeth=False):
 q=_Builder(c);q.profile([(0,0),(rb,0),(rb*1.2,h*.35),(rt,h),(rt-rim,h),(max(.5,rb-rim),h*.2),(0,h*.13)],color=c)
 q.profile([(0,h*.14),(max(.5,rb-rim),h*.2),(rt-rim,h-.3),(rt-rim-.3,h-.3),(max(.3,rb-rim-.3),h*.23),(0,h*.18)],color=inside)
 q.ring((0,h,0),rt,.45,inside)
 if hood>0:leaf(q,(0,h,-rt),(0,h+hood,rt*.3),rt*.9,c,inside)
 if hood<0:
  q.tube([(0,h,-rt),(0,h+5,-rt)],.6,c);q.ball((0,h+6,-rt+1),(2.6,1.4,2),inside)
 if teeth:
  for j in range(15):t=j*math.tau/15;q.tube([(rt*math.cos(t),h,rt*math.sin(t)),((rt-.9)*math.cos(t),h-1.7,(rt-.9)*math.sin(t))],.25,inside)
 pose(b,q,pos,(.35,0,tilt))
def bladder(b,p,r,c,detail,door=True):
 b.ball(p,(r,r*.85,r*.65),c)
 x,y,z=p;b.ring((x+r*.4,y,z+r*.55),r*.38,.2,detail,axis='z')
 if door:
  for sign in (-1,1):b.tube([(x+r*.4,y,z+r*.8),(x+r*.6,y+sign*r*.7,z+r*.9),(x+r*1.2,y+sign*r,z+r*.8)],.15,detail)
def gland(b,p,c,r=.32):
 b.tube([p,(p[0],p[1],p[2]+1)],.12,c);b.ball((p[0],p[1],p[2]+1.2),(r,r,r),C('DBC699'))
def sticky_leaf(b,p,end,w,c,vein,**kw):
 leaf(b,p,end,w,c,vein,**kw);p=np.array(p,float);v=np.array(end)-p
 for u in np.linspace(.15,.9,9):
  q=p+v*u+np.array((0,0,2*math.sin(math.pi*u)+.8));gland(b,tuple(q),vein,.22)
def _carnivore(b,k,a,i,c):
 if k=='sarracenia_purpurea':
  for pos,h,r0,rt,tilt in [((-12,-18,0),19,4,7,.7),((5,-19,-3),24,4,7,-.2),((17,-13,3),17,3,5,-.6)]:pitcher(b,pos,h,r0,rt,a,i,9,tilt=tilt)
  for j in range(9):t=j*2.4;leaf(b,(0,-20,-4),(12*math.cos(t),-12+7*math.sin(t),-4),2.7,c,i)
 elif k=='sarracenia_psittacina':
  for j in range(4):
   q=_Builder(a);q.tube([(0,0,0),(10,0,0),(20,1,0)],2.8,a);q.ball((22,2,0),(5.5,5,4.5),a);q.ball((20,-.5,4),(2.2,1.8,.5),C('4A3D2D'));q.ring((20,-.5,4.4),2.1,.4,i,axis='z');pose(b,q,(-11,-7+j*3,0),(0,0,-.7+j*.5))
 elif k=='sarracenia_flava':
  pitcher(b,(-7,-24,0),43,2,9,a,i,12,tilt=.17)
  leaf(b,(8,-24,-3),(18,17,-3),3.7,c,i)
  b.tube([(-6,-21,5),(-4,1,6),(-7,18,8)],.6,i)
 elif k=='sarracenia_leucophylla':
  pitcher(b,(-4,-24,0),39,2.6,8,a,i,10,tilt=-.15)
  for j in range(12):
   t=j*math.tau/12;pts=[]
   for u in np.linspace(0,1,30):r=3+5*u;pts.append((-4+r*math.cos(t),-1+16*u,r*math.sin(t)))
   b.tube(pts,.28,i)
  for y in (2,7,12):b.ring((-4,y,0),4+y*.25,.23,i)
  leaf(b,(7,-23,-4),(20,2,-4),4,c,i)
 elif k=='darlingtonia_californica':
  b.tube([(-4,-23,0),(-6,0,0),(-1,16,0),(9,20,1),(16,15,2)],4,a);b.ball((11,17,1),(10,8,8),a)
  b.ball((14,12,7),(4,2.8,.8),C('526342'));b.ring((14,12,8),3.4,.5,i,axis='z')
  for side in (-1,1):leaf(b,(14,12,7),(14+side*7,-2,9),2.3,c,i)
  for j in range(14):t=j*2.4;b.ball((10+7*math.cos(t),18+4*math.sin(t),7),(1.2,.8,.3),i)
 elif k=='heliamphora_nutans':
  for p,h,tilt in [((-9,-22,0),35,.25),((10,-20,-4),26,-.4)]:
   pitcher(b,p,h,2.8,7,a,c,-1,tilt=tilt)
 elif k=='cephalotus_follicularis':
  for j,(x,y,h) in enumerate([(-14,-19,17),(4,-20,23),(17,-17,13)]):
   pitcher(b,(x,y,0),h,4,5,a,i,7,teeth=True,tilt=(j-1)*-.3)
   for t in (0,2.1,4.2):b.tube([(x+4*math.cos(t),y,4*math.sin(t)),(x+5*math.cos(t),y+h*.6,5*math.sin(t)),(x+5*math.cos(t),y+h,5*math.sin(t))],.7,c)
  leaf(b,(0,-21,-5),(-18,-3,-5),6,c,i)
 elif k in ('drosophyllum_lusitanicum','byblis_gigantea','roridula_gorgonias','roridula_dentata','triphyophyllum_peltatum'):
  if k=='drosophyllum_lusitanicum':
   for j in range(7):
    t=-1.2+j*.4;end=(25*math.sin(t),-18+40*math.cos(t),0);leaf(b,(0,-20,0),end,.9,a,c)
    for n in range(12):u=(n+.5)/12;gland(b,(end[0]*u,-20+(end[1]+20)*u,2),i,.35)
   coil(b,(3,24,0),2.5,0,a,1.1,thick=.3)
  elif k=='byblis_gigantea':
   for p,end in [((0,-23,0),(-5,24,0)),((0,-10,0),(-18,11,0)),((-2,0,0),(17,21,0))]:
    twig(b,p,end,c,.75)
    for j in range(5):
     u=(j+.5)/5;q=np.array(p)*(1-u)+np.array(end)*u
     for side in (-1,1):
      leaf(b,q,q+np.array((side*10,4,0)),.55,a,c)
      for v in (.3,.6,.9):gland(b,(q[0]+side*10*v,q[1]+4*v,1.2),i,.25)
   star(b,(12,26,4),5,5,i,c)
  elif k.startswith('roridula'):
   dent=k=='roridula_dentata';twig(b,(-12,-22,0),(7,18,0),c,1.8);twig(b,(-4,-7,0),(-17,11,0),c,1.2)
   for j in range(9):
    x=-5+j%3*5;y=-6+j//3*11;side=(-1)**j;end=(x+side*(14 if dent else 10),y+8,0);leaf(b,(x,y,0),end,2.4 if dent else .8,a,c,lobes=3 if dent else 0)
    for n in range(6):u=(n+.5)/6;gland(b,(x+(end[0]-x)*u,y+8*u,2),i,.3)
   star(b,(7,23,3),5,5,i,c)
  else:
   leaf(b,(-13,-20,0),(-23,9,0),7,a,c);leaf(b,(-7,-20,0),(3,10,0),5,a,c)
   pts=[(-4,-20,0),(8,-5,0),(18,15,0),(20,28,0)];b.tube(pts,.6,a)
   for j in range(25):u=(j+.5)/25;gland(b,(-4+24*u,-20+48*u,1),i,.4)
   b.tube([(20,28,0),(23,30,0),(26,25,0)],.5,a)
 elif k=='philcoxia_minensis':
  # Open sand profile is the real habitat cross-section, no decorative stand.
  b.wedge([(-22,-9),(21,-7),(19,9),(-21,8)],5,c,y=-13)
  for j in range(7):
   t=j*2.4;x=14*math.cos(t);y=-12+j%3*4;b.tube([(0,-9,0),(x,y,5)],.35,a);b.ball((x,y,6),(3.5,3.5,.6),a)
   for n in range(5):gland(b,(x+math.cos(n)*2,y+math.sin(n)*2,7),i,.2)
  twig(b,(0,-8,0),(3,24,0),a,.55);star(b,(3,25,3),5,6,i,C('E0D7B7'))
 elif k.startswith('pinguicula'):
  if k.endswith('vallisneriifolia'):
   for j in range(6):sticky_leaf(b,(0,20,0),(-16+j*6,-22-j%2*4,3),2.3,a,c)
   p=(0,20,0);end=(16,26,2)
  elif k.endswith('gypsicola'):
   for j in range(17):t=j*2.4;sticky_leaf(b,(0,-7,0),(23*math.cos(t),-7+23*math.sin(t),2*math.cos(t)),.8,a,c)
   p=(0,-7,0);end=(-11,28,2)
  elif k.endswith('grandiflora'):
   for j in range(7):t=j*math.tau/7;sticky_leaf(b,(0,-15,0),(22*math.cos(t),-15+15*math.sin(t),0),6,a,c)
   b.tube([(-19,-13,3),(-11,-12,4),(-1,-12,5),(8,-11,4)],.7,a);p=(0,-15,0);end=(6,22,3)
  elif k.endswith('laxifolia'):
   for j in range(4):
    x=-10+j*7;twig(b,(0,15,0),(x,-4,0),a,.5);sticky_leaf(b,(x,-3,0),(x-4,-23,2),5.5,a,c)
   p=(0,14,0);end=(18,26,2)
  else:
   for j in range(8):
    t=j*2.4;sticky_leaf(b,(0,-16,0),(26*math.cos(t),-16+24*math.sin(t),1),1.2,a,c)
   p=(0,-16,0);end=(18,25,2)
  b.tube([p,((p[0]+end[0])*.3,end[1]-7,0),end],.55,a);star(b,(end[0],end[1],end[2]+2),5,6,i,c)
 elif k.startswith('utricularia'):
  if k.endswith('vulgaris'):
   twig(b,(-24,-9,0),(22,7,0),a,.65)
   for j in range(5):
    x=-18+j*9;y=-7+j*3
    for n in range(5):tt=n*math.tau/5;b.tube([(x,y,0),(x+9*math.cos(tt),y+9*math.sin(tt),0)],.3,a)
    bladder(b,(x+4,y+4,3),2.4,a,c)
   twig(b,(0,0,0),(1,24,0),a,.4);star(b,(1,24,3),5,4,i,c)
  elif k.endswith('sandersonii'):
   for j in range(5):x=-13+j*6;b.ball((x,-13,0),(3,2,.6),a);bladder(b,(x,-20,3),1.6,c,a)
   for x,y in [(-9,18),(9,25)]:
    twig(b,(x,-13,0),(x,y,0),a,.4);b.ball((x,y,2),(3,2,.6),i)
    for side in (-1,1):leaf(b,(x,y,3),(x+side*3,y+8,3),1.4,i,c)
  elif k.endswith('quelchii'):
   for j in range(3):leaf(b,(-10+j*9,-5,0),(-16+j*10,14+j%2*7,0),4.5,a,c)
   b.tube([(0,-4,0),(10,-14,1),(20,-22,2)],.55,c)
   for j in range(4):bladder(b,(5+j*5,-10-j*4,3),2.4,a,c)
   twig(b,(0,0,0),(-3,28,0),a,.6);tube_flower(b,(-3,28,0),(12,23,7),6,i,c)
  elif k.endswith('nelumbifolia'):
   for p,r in [((-10,3,0),13),((14,-5,3),10)]:
    b.tube([(0,-18,-2),p],.7,a);b.ball(p,(r,r,.8),a)
    for j in range(10):t=j*math.tau/10;b.tube([(p[0],p[1],p[2]+1),(p[0]+r*.9*math.cos(t),p[1]+r*.9*math.sin(t),p[2]+1)],.18,c)
   for j in range(4):bladder(b,(-12+j*8,-21,2),2.5,c,a)
   star(b,(0,26,3),5,7,i,c);twig(b,(0,-18,0),(0,25,0),a,.5)
  elif k.endswith('reniformis'):
   for x,y in [(-11,5),(13,-5)]:
    leaf(b,(0,-20,0),(x,y,0),2,a,c)
    for side in (-1,1):leaf(b,(x,y,1),(x+side*10,y+8,1),8,a,c,heart=True)
   for j in range(5):bladder(b,(-12+j*6,-21,3),1.8,c,a)
   twig(b,(0,-12,0),(12,26,1),a,.5);star(b,(12,26,3),5,6,i,c)
  elif k.endswith('multifida'):
   for j in range(7):
    x=-13+j*4;leaf(b,(0,-18,0),(x,0,0),.7,a,c)
    for side in (-1,1):b.tube([(x,-3,0),(x+side*4,3,0)],.3,a)
    bladder(b,(x,-22,3),1.5,c,a,False)
   twig(b,(0,-18,0),(-4,23,1),a,.5);leaf(b,(-4,23,3),(-4,11,4),8,i,c);leaf(b,(-4,23,3),(-9,28,3),2,i,c)
  elif k.endswith('humboldtii'):
   for j in range(3):leaf(b,(-8+j*8,-11,0),(-14+j*12,24-j%2*5,0),4.3,a,c)
   b.tube([(-17,-18,2),(-3,-12,2),(13,-18,2)],1,c)
   bladder(b,(-11,-20,4),5,a,c);bladder(b,(11,-20,4),4,c,a);star(b,(17,27,3),5,6,i,c)
  else:
   for j in range(3):leaf(b,(0,-12,0),(-18+j*17,9+j%2*12,0),5.3,a,c)
   for p in [(-9,-18,2),(6,-18,1)]:b.ball(p,(4,3,3),c)
   for j in range(5):bladder(b,(-14+j*7,-22,4),1.8,c,a)
   twig(b,(0,-13,0),(4,25,0),a,.5);leaf(b,(4,25,3),(4,13,3),9,i,c);leaf(b,(4,25,3),(4,32,3),3,i,c)
 elif k.startswith('genlisea'):
  violet=k.endswith('violacea');x0=-12 if violet else 0
  for j in range(6):t=j*2.4;leaf(b,(x0,2,0),(x0+12*math.cos(t),2+8*math.sin(t),0),2.8,a,c)
  for j in range(3):
   x=x0-7+j*7;b.tube([(x0,1,0),(x,-7,0),(x,-13,0)],.6,c)
   for side in (-1,1):coil(b,(x+side*2,-25,0),1.8,12,c,1.6,thick=.3)
  if violet:
   b.tube([(-12,2,0),(6,1,0),(17,3,0)],.5,a);leaf(b,(17,3,0),(25,11,0),4,a,c);twig(b,(17,3,0),(20,28,0),a,.4);star(b,(20,28,3),5,5,i,c)
  else:twig(b,(0,2,0),(3,28,0),a,.5);star(b,(3,28,3),5,6,i,c)
 elif k=='aldrovanda_vesiculosa':
  twig(b,(-23,-12,0),(20,11,0),a,.7)
  for j in range(5):
   x=-17+j*8;y=-9+j*4
   for n in range(5):
    t=n*math.tau/5;px=x+7*math.cos(t);py=y+7*math.sin(t);b.tube([(x,y,0),(px,py,1)],.4,c)
    for side in (-1,1):leaf(b,(px,py,1),(px+side*3,py+4,1),2.5,a,c)
    for side in (-1,1):b.tube([(px,py,1),(px+side*5,py+5,2)],.2,i)
 elif k=='triantha_occidentalis':
  for j in range(5):leaf(b,(0,-23,0),(-15+j*7,2+j%2*8,0),1.4,a,c)
  b.tube([(0,-22,0),(1,10,0),(3,27,0)],.8,a)
  for j in range(65):t=j*2.4;y=2+j%25;gland(b,(2+1.1*math.cos(t),y,1.1*math.sin(t)),c,.35)
  for j in range(6):t=j*2.4;star(b,(3+4*math.cos(t),24+4*math.sin(t),3),6,3.5,i,c)
 elif k=='saxifraga_candelabrum':
  for j in range(6):t=j*math.tau/6;leaf(b,(0,-20,0),(16*math.cos(t),-20+10*math.sin(t),0),4,a,c,lobes=2)
  b.tube([(0,-20,0),(0,18,0)],1,a)
  for j in range(5):
   y=-4+j*6;side=(-1)**j;end=(side*14,y+12,0);twig(b,(0,y,0),end,a,.55)
   for n in range(6):u=(n+.5)/6;gland(b,(side*14*u,y+12*u,1),c,.3)
   star(b,end,5,3.5,i,c)

_CAULIFLORY_ROWS='''
couroupita_guianensis|쿠루피타 귀아넨시스|Couroupita guianensis|cannonball|9E6C49|CF6E76|D7B467|낡은 줄기에서 솟은 꽃자루의 비대칭 수술 후드와 큰 둥근 열매
brownea_grandiceps|브로우네아 그란디켑스|Brownea grandiceps|redhead|A64B43|DCC17A|67865E|오래된 가지에 바로 매달린 큰 붉은 꽃머리와 아래로 처진 새잎
amherstia_nobilis|암허스티아 노빌리스|Amherstia nobilis|raceme|C54C42|D7B65B|6D8B5C|굵은 가지에서 늘어지는 긴 붉은 꽃자루와 크기가 다른 꽃잎
saraca_cauliflora|사라카 카울리플로라|Saraca cauliflora|stamenhead|DB9737|C8543B|5E8D5C|줄기에 붙은 주황 꽃 무리 밖으로 길게 뻗는 가는 수술
humboldtia_brunonis|훔볼티아 브루노니스|Humboldtia brunonis|bract|886448|CF8584|5E8558|부푼 줄기 마디 옆 분홍 포엽과 작은 흰 꽃, 두 쌍의 잎
cercis_siliquastrum|켈키스 실리쿠아스트룸|Cercis siliquastrum|pea|9A7458|BD739D|9AAA63|묵은 가지에 바짝 붙어 핀 분홍 나비꽃과 얇고 긴 꼬투리
crescentia_cujete|크레센티아 쿠헤테|Crescentia cujete|gourd|668C4B|D5BD87|8B6948|줄기 옆에 달린 매끈한 큰 녹색 박 열매와 넓은 갈색빛 통꽃
parmentiera_alata|파르멘티에라 알라타|Parmentiera alata|longfruit|92AB5F|E9D9AC|786448|큰 가지에 붙은 길고 가늘게 굽은 열매와 녹백색 깔때기 꽃
kigelia_africana|키겔리아 아프리카나|Kigelia africana|sausage|91764D|873E45|B6A483|아래로 매우 길게 처진 두꺼운 소시지형 열매와 어두운 붉은 꽃
colea_floribunda|콜레아 플로리분다|Colea floribunda|yellowtubes|89714D|E5CF85|5F8E58|묵은 줄기에 모인 크림색 통꽃, 매우 긴 가는 열매와 깃꼴 잎
amphitecna_kennedyae|암피테크나 케네디아이|Amphitecna kennedyae|greenbell|71694B|DCE0BA|5A906B|큰 잎 아래 굵은 목질 줄기에 달린 녹백색 두꺼운 종꽃
ficus_racemosa|피쿠스 라케모사|Ficus racemosa|figcluster|9A6849|D58543|698D59|굵은 줄기에 덩어리로 달린 작은 무화과와 끝의 작은 배꼽
 dillenia_bolsteri|딜레니아 볼스테리|Dillenia bolsteri|whitestamen|8B7757|E8E2C2|C9AB43|줄기에 짧게 붙은 넓은 흰 오판화와 빽빽한 노란 수술
baccaurea_ramiflora|바카우레아 라미플로라|Baccaurea ramiflora|yellowchain|A38B64|D8B95E|6B8C5B|묵은 줄기에서 곧장 아래로 처진 긴 황금빛 열매 사슬
 gustavia_superba|구스타비아 수페르바|Gustavia superba|pinkbrush|956448|D7A1B4|E9CD8B|굵은 줄기 옆 크고 넓은 분홍 꽃잎과 수많은 긴 수술의 왕관
 grias_cauliflora|그리아스 카울리플로라|Grias cauliflora|pearflower|8B6C49|E3CF91|92A65C|줄기에 바짝 붙은 네 두꺼운 꽃잎과 길쭉한 갈색 올리브형 열매
barringtonia_racemosa|바링토니아 라케모사|Barringtonia racemosa|powderchain|8B7050|E0B7BC|B55E80|큰 줄기에서 늘어진 긴 꽃차례를 채우는 흰색 분홍 수술 솔
napoleonaea_vogelii|나폴레오나이아 보겔리이|Napoleonaea vogelii|fringecup|8C674E|B9A2CF|DBBE7D|줄기 옆 납작한 꽃의 방사상 주름과 촘촘한 동심 수술관
 diospyros_cauliflora|디오스피로스 카울리플로라|Diospyros cauliflora|waxy|756544|D7C68E|6C9257|짧은 줄기 돌기에서 모여 피는 작고 두꺼운 크림색 꽃
stelechocarpus_burahol|스텔레코카르푸스 부라홀|Stelechocarpus burahol|trunkfruit|6B513C|B18A50|D87786|굵은 줄기 아래에 직접 붙는 갈색 둥근 열매, 주황 속살과 붉은 어린잎
cola_cauliflora|콜라 카울리플로라|Cola cauliflora|redbell|806043|DE8395|EDA16C|오래된 줄기에 밀생하는 분홍과 주황빛 별모양 종꽃
firmiana_malayana|피르미아나 말라야나|Firmiana malayana|orangebell|9C8567|D88C44|6F925E|잎이 드문 굵은 가지에 달린 주황색 관꽃과 벌어진 다섯 끝
chytranthus_macrocarpus|키트란투스 마크로카르푸스|Chytranthus macrocarpus|ribfruit|8B704E|C9A351|E5D4AC|줄기에서 모여 달린 큰 세로 골진 열매와 작은 흰 꽃
 epicharis_cuneata|에피카리스 쿠네아타|Epicharis cuneata|redcapsule|8B6D51|B54B42|D4C0A1|줄기 바로 옆에 달린 붉은 삭과가 갈라져 드러난 검은 씨
lepisanthes_cauliflora|레피산테스 카울리플로라|Lepisanthes cauliflora|threefruit|8B7655|B3AC74|DAD3B3|줄기에 짧게 붙은 회황색 잔털의 세 모서리 열매와 작은 꽃
 duguetia_flagellaris|두구에티아 플라겔라리스|Duguetia flagellaris|flagella|8B6C53|AE605C|D4BA7A|줄기 밑동에서 땅을 따라 길게 뻗은 꽃 채찍 끝의 삼수성 꽃
cynometra_cauliflora|키노메트라 카울리플로라|Cynometra cauliflora|kidneypod|93724E|B7A361|D2B4AF|줄기 마디에 붙은 주름진 콩팥형 꼬투리와 한 쌍의 긴 소엽
scaphocalyx_spathacea|스카포칼릭스 스파타케우스|Scaphocalyx spathacea|whitefruit|8C7258|E6DFCA|76A06A|굵은 줄기에서 붙어 자라는 희고 단단한 열매와 큰 꽃받침
 goniothalamus_cauliflorus|고니오탈라무스 카울리플로루스|Goniothalamus cauliflorus|greenpetals|8B6F51|B7BC76|6B9458|줄기에 바로 붙은 길게 뾰족한 세 녹색 겉꽃잎과 안쪽 꽃방
 desmopsis_cauliflora|데스몹시스 카울리플로라|Desmopsis cauliflora|sixpetals|97795A|E0D5A5|8FA56B|굵은 가지에서 곧장 달린 길쭉한 여섯 크림색 꽃잎
uvariopsis_congolana|우바리옵시스 콩골라나|Uvariopsis congolana|fourpetals|916A51|B3584C|D7B982|묵은 줄기에 모여 열린 네 장의 두꺼운 붉은 꽃잎
'''
for _v in ([p.strip() for p in ln.split('|')] for ln in _CAULIFLORY_ROWS.strip().splitlines()):DATA[_v[0]]=_v[1:]
GROUPS['botanical_b08_cauliflory']=[ln.split('|')[0].strip() for ln in _CAULIFLORY_ROWS.strip().splitlines()]
SOURCES+=['https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2833','https://www.nparks.gov.sg/FloraFaunaWeb/Flora/2/8/2867','https://www.biovirtual.unal.edu.co/floradecolombia/es/description/235/index.html','https://www.worldfloraonline.org/taxon/wfo-0001228139','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:109255-1','https://www.mobot.org/mobot/research/ven-guayana/annonaceae/page6.shtml','https://worldfloraonline.org/taxon/wfo-0000657838','https://seasianfloweringplants.linnaeus.naturalis.nl/linnaeus_ng/app/views/highertaxa/taxon.php?cat=TAB_DESCRIPTION&epi=1&id=2778']

def bark(b,pts,r,c,grain=None):
 b.tube(pts,r,c)
 if grain is not None:
  for off in (-r*.5,0,r*.5):b.tube([(p[0]+off,p[1],p[2]+r*.8) for p in pts],.22,grain)
def stamenbrush(b,p,r,n,c,tip):
 for j in range(n):
  t=j*2.399963;rr=r*math.sqrt((j+.5)/n);end=(p[0]+rr*math.cos(t),p[1]+rr*math.sin(t),p[2]+3+rr*.18);b.tube([p,end],.18,c);b.ball(end,(.45,.5,.35),tip)
def pea(b,p,r,c,inside):
 leaf(b,p,(p[0],p[1]+r,p[2]),r*.55,c,inside)
 for side in (-1,1):leaf(b,p,(p[0]+side*r*.8,p[1]-r*.4,p[2]+1),r*.3,c,inside)
 b.ball((p[0],p[1]-r*.3,p[2]+2),(r*.25,r*.3,1),inside)
def _cauliflory(b,k,a,i,c):
 if k=='couroupita_guianensis':
  bark(b,[(-20,-24,-5),(-16,-3,-4),(-20,24,-4)],3.5,a,c)
  b.tube([(-16,-1,-2),(5,-9,0),(17,-20,1)],.8,a);b.ball((16,-17,1),(10,10,9),a)
  for j in range(6):t=j*math.tau/6;leaf(b,(-2,12,3),(-2+14*math.cos(t),12+14*math.sin(t),4),5,i,c)
  stamenbrush(b,(-2,12,5),7,40,c,C('DEC88C'));b.tube([(-2,12,5),(6,10,7),(10,16,8),(6,21,8)],2,i);b.tube([(-16,7,-2),(-2,12,1)],.6,a)
 elif k=='brownea_grandiceps':
  bark(b,[(-23,12,-3),(-5,16,-3),(24,10,-3)],2.7,a,c)
  b.tube([(-6,16,-2),(-3,2,0)],.8,a)
  for j in range(28):
   t=j*2.4;rr=13*math.sqrt((j+.5)/28);pea(b,(-3+rr*math.cos(t),-4+rr*math.sin(t),4),4.5,a,i)
  for j in range(4):leaf(b,(17,12,-1),(11+j*5,-12-j%2*6,0),3.5,C('A57F75'),c)
 elif k=='amherstia_nobilis':
  bark(b,[(-23,21,-4),(-3,24,-4),(17,20,-3)],2.5,a,c);b.tube([(-4,23,0),(1,6,0),(-3,-23,1)],.6,a)
  for j in range(5):
   y=15-j*8;side=(-1)**j;b.tube([(0,y,0),(side*13,y-4,1)],.6,a);pea(b,(side*13,y-4,3),7,a,i)
   b.tube([(side*13,y-4,4),(side*21,y-10,5)],.3,i)
  for side in (-1,1):leaf(b,(-18,20,-3),(-18+side*6,5,-2),2.5,c,i)
 elif k=='saraca_cauliflora':
  bark(b,[(-20,-13,-3),(-3,-4,-3),(20,10,-3)],3,a,c)
  for p,r in [((-11,0,3),9),((8,12,3),13)]:
   for j in range(12):t=j*2.4;q=(p[0]+r*.65*math.cos(t),p[1]+r*.65*math.sin(t),4);star(b,q,4,3,a,i);stamenbrush(b,q,5,5,i,C('D9AD47'))
  for j in range(4):leaf(b,(18,8,-2),(8+j*6,-12-j%2*6,-1),3,c,i)
 elif k=='humboldtia_brunonis':
  bark(b,[(-12,-24,0),(-5,-7,0),(-10,17,0)],2.5,a,c);b.ball((-6,-5,0),(4,6,3.5),a)
  for x,y in [(-11,17),(4,23)]:
   twig(b,(-10,15,0),(x,y,0),a,.6)
   for side in (-1,1):leaf(b,(x,y,0),(x+side*10,y+9,0),3.3,c,a)
  for j in range(3):
   x=3+j*6;y=-8+j*6;leaf(b,(-6,-5,1),(x,y,3),4,i,c);star(b,(x,y+3,4),4,4,C('E8DFC6'),i)
 elif k=='cercis_siliquastrum':
  bark(b,[(-24,-8,-3),(-6,-3,-3),(10,8,-3),(24,13,-3)],2,a,c)
  for j in range(10):x=-19+j*4.2;y=-6+j*2;b.tube([(x,y,-2),(x+2,y+4,2)],.4,a);pea(b,(x+2,y+4,3),4.5,i,c)
  for x,y in [(-13,-8),(11,9)]:leaf(b,(x,y,0),(x+4,y-20,2),2.5,C('9B7C53'),c)
  leaf(b,(22,12,-4),(21,29,-4),8,c,a,heart=True)
 elif k=='crescentia_cujete':
  bark(b,[(-20,-24,-4),(-21,0,-4),(-13,23,-3)],3.2,a,c)
  b.tube([(-20,-3,-2),(-6,-5,0)],1,c);b.ball((7,-6,1),(15,15,13),a)
  tube_flower(b,(-17,11,0),(-3,13,8),7,i,C('927044'))
  for j in range(3):leaf(b,(-14,21,-3),(-24+j*8,34,-2),2.7,c,a)
 elif k=='parmentiera_alata':
  bark(b,[(-21,20,-4),(-5,18,-3),(22,23,-4)],2.5,a,c)
  for j in range(3):
   x=-14+j*14;y=17+j%2*3;b.tube([(x,y,0),(x+2,y-8,1)],.7,c);b.tube([(x+2,y-8,1),(x-1,-9,1),(x+4,-22+j%2*5,2)],2.3,a)
  tube_flower(b,(-1,19,0),(4,7,8),7,i,c)
 elif k=='kigelia_africana':
  bark(b,[(-20,21,-5),(-3,23,-5),(23,18,-5)],3,a,c)
  b.tube([(-10,22,-3),(-13,8,-2),(-10,-4,-1)],.7,a);b.ball((-10,-14,0),(7,16,6),a)
  b.tube([(15,20,-3),(19,8,-1)],.6,a);tube_flower(b,(19,8,-1),(15,-5,9),8,i,C('C79383'))
 elif k=='colea_floribunda':
  bark(b,[(-7,-24,-3),(-5,0,-3),(-8,23,-3)],2.2,a,c)
  for j in range(7):x=-5+j%2*6;y=-17+j*5;tube_flower(b,(x,y,0),(x+10,y+3,8),3.8,i,C('DFA353'))
  for n in range(5):
   y=15+n*3
   for side in (-1,1):leaf(b,(-8,y,-3),(-8+side*(16-n*2),y+5,-2),2.5,c,a)
  b.tube([(-5,-2,0),(16,-7,1),(19,-26,1)],1.4,a)
 elif k=='amphitecna_kennedyae':
  bark(b,[(-21,-19,-5),(-12,-3,-5),(-16,21,-4)],3,a,c)
  veinleaf(b,(-15,18,-4),(5,31,-3),12,c,a,n=8)
  tube_flower(b,(-12,-2,0),(13,4,10),12,i,C('9BA580'))
  leaf(b,(-12,-2,0),(-5,-12,3),5,c,a)
 elif k=='ficus_racemosa':
  bark(b,[(-9,-25,-4),(-15,-2,-4),(2,24,-4)],3.5,a,c)
  for p,rr,n in [((-5,9,0),10,12),((-13,-12,0),9,9)]:
   for j in range(n):t=j*2.4;r=rr*math.sqrt((j+.5)/n);q=(p[0]+r*math.cos(t),p[1]+r*math.sin(t),3+j%2*3);b.tube([p,q],.4,a);b.ball(q,(3.5,3.7,3),i);b.ball((q[0],q[1],q[2]+3),(0.6,.6,.25),a)
  leaf(b,(1,23,-3),(19,31,-2),6,c,a)
 elif k=='dillenia_bolsteri':
  bark(b,[(-22,-22,-5),(-20,0,-5),(-9,23,-4)],3,a,c)
  for j in range(5):t=j*math.tau/5;leaf(b,(-1,2,3),(-1+20*math.cos(t),2+20*math.sin(t),3),8,i,c,lobes=2)
  stamenbrush(b,(-1,2,5),10,70,c,C('D9B857'));b.tube([(-20,-3,-3),(-1,2,0)],.8,a)
  veinleaf(b,(-9,23,-4),(13,31,-3),7,C('6F9A66'),a,n=9)
 elif k=='baccaurea_ramiflora':
  bark(b,[(-22,20,-4),(-3,24,-4),(23,18,-4)],2.5,a,c)
  for j in range(3):
   x=-15+j*15;b.tube([(x,21,-3),(x+3,4,0),(x-2,-21+j*3,1)],.65,a)
   for n in range(6-j):y=13-n*6;side=(-1)**n;b.ball((x+side*3,y,3),(3.5,4,3),i)
  leaf(b,(18,21,-4),(27,33,-3),4,c,a)
 elif k=='gustavia_superba':
  bark(b,[(-21,-23,-4),(-18,-2,-4),(-10,22,-3)],4,a,c)
  b.tube([(-18,0,-2),(-4,5,0)],1,a)
  for j in range(8):t=j*math.tau/8;leaf(b,(-1,7,3),(-1+18*math.cos(t),7+18*math.sin(t),3),6,i,c)
  stamenbrush(b,(-1,7,5),12,95,C('ECD8C9'),c)
  b.ball((12,-18,1),(8,7,7),C('AA985A'))
 elif k=='grias_cauliflora':
  bark(b,[(-20,-20,-4),(-5,-9,-4),(19,-3,-4)],3,a,c)
  for j in range(4):t=j*math.pi/2;leaf(b,(-9,2,3),(-9+12*math.cos(t),2+12*math.sin(t),3),6,i,a)
  stamenbrush(b,(-9,2,4),6,38,i,c);b.tube([(-8,-10,-1),(-9,2,1)],.6,a)
  b.tube([(12,-4,-2),(15,-10,0)],.7,a);b.ball((15,-17,0),(6,11,5),a)
  veinleaf(b,(15,-2,-4),(18,28,-3),7,c,a,n=9)
 elif k=='barringtonia_racemosa':
  bark(b,[(-21,25,-4),(-4,23,-4),(20,26,-3)],2.5,a,c);b.tube([(-4,23,-2),(3,4,0),(-2,-25,1)],.55,a)
  for j in range(7):
   y=17-j*6;side=(-1)**j;p=(side*7,y,3);b.tube([(0,y+2,0),p],.4,a);stamenbrush(b,p,8,26,i,c)
  leaf(b,(19,25,-3),(28,11,-2),6,C('60926F'),a)
 elif k=='napoleonaea_vogelii':
  bark(b,[(-23,-19,-4),(-17,0,-4),(-24,23,-4)],3.5,a,c);b.tube([(-17,1,-2),(0,1,0)],.7,a)
  for j in range(40):t=j*math.tau/40;leaf(b,(0,1,2),(20*math.cos(t),1+20*math.sin(t),3),1.4,i,c)
  for rr,col in [(14,C('E5D6BA')),(9,i),(4,C('6C3F4B'))]:
   for j in range(36):t=j*math.tau/36;b.tube([(rr*.75*math.cos(t),1+rr*.75*math.sin(t),5),(rr*math.cos(t),1+rr*math.sin(t),7)],.3,col)
  b.ball((0,1,6),(3,3,1),c)
 elif k=='diospyros_cauliflora':
  bark(b,[(-12,-24,-3),(-5,-3,-3),(-11,23,-3)],3,a,c)
  for j in range(6):
   x=-6+(-1)**j*5;y=-16+j*7;star(b,(x,y,3),4,5,i,c);b.ball((x,y,4),(2,2,2),i)
  for j in range(3):leaf(b,(-10,19,-3),(-22+j*17,32,-2),5,c,a)
 elif k=='stelechocarpus_burahol':
  bark(b,[(-14,-26,-5),(-11,-3,-5),(-19,25,-5)],5,a,C('A28254'))
  for j,(x,y,r) in enumerate([(-4,-16,8),(11,-3,9),(-4,13,7)]):
   b.tube([(-13,y,-3),(x,y,1)],.8,a);b.ball((x,y,2),(r,r*.95,r*.85),i)
   for n in range(19):
    t=n*2.399;rr=r*.75*math.sqrt((n+.5)/19);xx=x+rr*math.cos(t);yy=y+rr*math.sin(t)
    b.ball((xx,yy,2+r*.78*math.sqrt(max(.05,1-(rr/r)**2))),(.45,.45,.25),C('917445'))
  # A fruit opened while still attached: orange flesh and four large seeds.
  b.ball((12,-18,5),(8,7.5,2.3),i);b.ball((12,-18,7.1),(6.8,6.2,.7),C('D59A44'))
  for x,y in [(9,-20),(15,-19),(10,-15),(15,-15)]:b.ball((x,y,8),(1.6,2.1,.7),C('50372D'))
  veinleaf(b,(-17,21,-5),(8,32,-1),9,c,a,n=7)
  for x,y in [(-20,8),(-16,-2)]:
   for n in range(5):t=n*math.tau/5;star(b,(x+3*math.cos(t),y+3*math.sin(t),2),5,1.8,C('D9D9AF'),a)
 elif k=='cola_cauliflora':
  bark(b,[(-21,-18,-4),(-10,-1,-4),(-17,21,-4)],3,a,c)
  for j in range(6):
   x=-9+(-1)**j*7;y=-15+j*7;b.tube([(-13,y,-2),(x,y,2)],.5,a);tube_flower(b,(x,y,1),(x+4,y+3,7),4.4,i,c)
   for n in range(5):t=n*math.tau/5;leaf(b,(x+4,y+3,7),(x+4+6*math.cos(t),y+3+6*math.sin(t),7),1.6,i,c)
 elif k=='firmiana_malayana':
  bark(b,[(-22,16,-4),(-7,9,-4),(9,17,-3),(23,10,-3)],3.5,a,c)
  for j in range(8):x=-17+j*5;y=12+j%2*5;b.tube([(x,y,-1),(x,-3-j%3*5,2)],.6,a);tube_flower(b,(x,2-j%3*5,2),(x+3,-7-j%3*5,8),4.5,i,c)
  leaf(b,(21,10,-3),(26,27,-2),8,c,a,heart=True)
 elif k=='chytranthus_macrocarpus':
  bark(b,[(-21,-23,-4),(-17,-1,-4),(-21,22,-3)],3,a,c)
  for j,(x,y,sc) in enumerate([(-3,-12,1),(11,8,.9),(-4,25,.65)]):
   b.tube([(-18,y,-2),(x,y,1)],.7,a);b.ball((x,y,2),(7*sc,11*sc,6*sc),i)
   for n in range(8):t=n*math.tau/8;b.tube([(x+5*sc*math.cos(t),y-8*sc,2+4*sc*math.sin(t)),(x+7*sc*math.cos(t),y,2+6*sc*math.sin(t)),(x+4*sc*math.cos(t),y+9*sc,2+3*sc*math.sin(t))],.35,a)
 elif k=='epicharis_cuneata':
  bark(b,[(-22,0,-4),(-5,-7,-4),(22,2,-3)],3,a,c)
  for j in range(3):
   x=-13+j*13;y=2+j%2*15;b.tube([(x,-3,-2),(x,y,0)],.6,a)
   for n in range(4):t=n*math.pi/2;leaf(b,(x,y,2),(x+8*math.cos(t),y+8*math.sin(t),4),3.5,i,c)
   for side in (-1,1):b.ball((x+side*2,y,4),(2.3,3,1.7),C('392D29'))
 elif k=='lepisanthes_cauliflora':
  bark(b,[(-20,-22,-4),(-8,-2,-4),(-14,22,-3)],2.8,a,c)
  for j in range(5):
   x=-7+(-1)**j*6;y=-15+j*8;b.tube([(-12,y,-2),(x,y,1)],.4,a)
   for n in range(3):t=n*math.tau/3;b.ball((x+2*math.cos(t),y+2*math.sin(t),3),(3.4,4.2,2.5),i)
   for n in range(8):t=n*2.4;b.tube([(x+3*math.cos(t),y+3*math.sin(t),5),(x+3*math.cos(t),y+3*math.sin(t),5.8)],.12,c)
  for j in range(3):
   for side in (-1,1):leaf(b,(-14,15+j*3,-3),(-14+side*(10+j*3),20+j*4,-2),2.7,c,a)
 elif k=='duguetia_flagellaris':
  bark(b,[(-20,-20,-4),(-18,1,-4),(-22,25,-3)],3,a,c)
  for j in range(3):
   pts=[(-19,-18+j*2,-2),(-6,-21+j*3,0),(10,-17+j*4,0),(24,-20+j*7,1)];b.tube(pts,.6,a);p=pts[-1]
   for n in range(6):t=n*math.tau/6;leaf(b,(p[0],p[1],3),(p[0]+6*math.cos(t),p[1]+6*math.sin(t),3),2,i,c)
  for side in (-1,1):veinleaf(b,(-19,9,-3),(-19+side*12,28,-2),4,c,a)
 elif k=='cynometra_cauliflora':
  bark(b,[(-21,-19,-4),(-17,2,-4),(-22,23,-3)],3,a,c)
  for x,y in [(-4,-10),(8,9)]:
   b.tube([(-18,y,-2),(x,y,1)],.8,a);b.ball((x-3,y,2),(6,8,4),i);b.ball((x+3,y-1,2),(6,7,4),i)
   for j in range(11):t=j*2.4;b.tube([(x+5*math.cos(t),y+6*math.sin(t),5),(x+5*math.cos(t)+1,y+6*math.sin(t)+2,5)],.3,a)
  for side in (-1,1):leaf(b,(-20,21,-3),(-20+side*9,35,-2),4,c,a)
 elif k=='scaphocalyx_spathacea':
  bark(b,[(-19,-23,-4),(-15,-3,-4),(-19,22,-3)],3.4,a,c)
  for p,r in [((-2,-10,2),9),((11,9,1),7),((-7,24,2),5)]:
   b.tube([(-16,p[1],-2),p],.8,a);b.ball(p,(r,r,r*.8),i);star(b,(p[0],p[1]-r*.8,p[2]+1),5,r*.5,c,a)
  leaf(b,(-18,21,-3),(-3,34,-2),6,c,a)
 elif k in ('goniothalamus_cauliflorus','desmopsis_cauliflora','uvariopsis_congolana'):
  if k=='goniothalamus_cauliflorus':
   bark(b,[(-22,15,-4),(-2,10,-4),(22,17,-3)],3,a,c);p=(0,4,3)
   b.tube([(-2,10,-2),p],.7,a)
   for j in range(3):t=j*math.tau/3-.4;leaf(b,p,(p[0]+19*math.cos(t),p[1]+19*math.sin(t),4),4,i,c)
   b.ball((0,4,4),(3,4,3),c)
  elif k=='desmopsis_cauliflora':
   bark(b,[(-20,-19,-4),(-4,0,-4),(20,15,-3)],2.2,a,c)
   for p in [(-8,-3,3),(10,14,3)]:
    for j in range(6):t=j*math.tau/6;leaf(b,p,(p[0]+11*math.cos(t),p[1]+11*math.sin(t),3),1.8,i,c)
   leaf(b,(-8,-3,-3),(-23,19,-2),5,c,a)
  else:
   bark(b,[(-20,-23,-4),(-15,-4,-4),(-19,24,-3)],3,a,c)
   for j in range(5):
    x=-7+(-1)**j*6;y=-14+j*8;b.tube([(-16,y,-2),(x,y,2)],.45,a)
    for n in range(4):t=n*math.pi/2;leaf(b,(x,y,3),(x+7*math.cos(t),y+7*math.sin(t),4),3,i,c)

_FERN_ROWS='''
osmunda_regalis|오스문다 레갈리스|Osmunda regalis|tipspores|6B9E68|B89250|7D6041|큰 깃꼴 영양잎의 끝부분만 갈라져 드러난 갈색 포자낭
osmundastrum_cinnamomeum|오스문다스트룸 킨나모메움|Osmundastrum cinnamomeum|fertilespike|73A26D|BB7C40|8D6744|초록 영양잎 사이 독립해 선 계피색 포자잎
botrychium_lunaria|고사리삼속 루나리아|Botrychium lunaria|grape|90AD75|C3AD62|856E43|작은 반달형 영양 소엽과 포도송이처럼 갈라진 포자낭 가지
ophioglossum_vulgatum|오피오글로숨 불가툼|Ophioglossum vulgatum|tongue|77A571|B6AB61|8F7B4E|한 장의 넓은 영양잎 옆 두 줄 포자낭이 달린 가는 이삭
angiopteris_evecta|앙기옵테리스 에벡타|Angiopteris evecta|freeclusters|4D8C64|B89456|88664A|매우 큰 깃꼴 잎 뒷면 가장자리 근처에 나란한 개별 포자낭 무리
ptisana_salicina|프티사나 살리키나|Ptisana salicina|synangia|679B76|A97544|766342|큰 두꺼운 소엽 뒷면의 배 모양으로 합쳐진 포자낭과 귓불형 기부
sphaeropteris_medullaris|스파이로프테리스 메둘라리스|Sphaeropteris medullaris|blacktree|417C63|C1A06A|423B31|검은 긴 나무줄기의 큰 잎자국과 퍼지는 양치 수관, 둥근 포자낭군
 dicksonia_antarctica|딕소니아 안타르크티카|Dicksonia antarctica|hairytree|74956B|B98B53|8F6442|수많은 뿌리와 적갈 털이 덮인 줄기, 아래로 젖힌 잎 가장자리 포자낭군
leptopteris_hymenophylloides|렙토프테리스 히메노필로이데스|Leptopteris hymenophylloides|filmy|73AC8C|C4BC85|92785D|매우 얇게 갈라진 반투명 잎, 아래면에 드문드문 놓인 노출 포자낭
 todea_barbara|토데아 바르바라|Todea barbara|woodycrown|748D54|9C6B3F|836849|굵은 낮은 목질 밑동 위 단단한 깃꼴 잎과 노출된 갈색 포자낭
 dipteris_conjugata|딥테리스 콘주가타|Dipteris conjugata|twofan|71A37D|BC8C54|7D6A45|긴 자루 끝의 두 장 큰 부채꼴 반쪽과 그물맥 사이 작은 원형 포자낭군
matonia_pectinata|마토니아 펙티나타|Matonia pectinata|umbrella|70A66B|D0B46D|957B47|부채처럼 방사하는 깃꼴 잎, 우산형 포막 아래 원형 포자낭 고리
schizaea_dichotoma|스키자이아 디코토마|Schizaea dichotoma|comb|A5AA69|B58A4E|806D43|가느다란 잎이 두 갈래씩 갈라지고 끝에 붙은 빗살형 포자낭 가지
actinostachys_pennula|악티노스타키스 페눌라|Actinostachys pennula|fingers|899F57|BB9A59|75663D|풀잎 같은 납작 잎 끝에서 손가락처럼 나뉜 포자낭 가지
anemia_mexicana|아네미아 멕시카나|Anemia mexicana|pairedspikes|7DAB6A|B69251|8F7246|넓은 영양잎 기부에서 따로 위로 길게 뻗는 두 포자낭수
onoclea_sensibilis|오노클레아 센시빌리스|Onoclea sensibilis|beads|8CAD74|9A714A|70563E|넓게 갈라진 초록 영양잎과 작고 둥근 갈색 포자잎 구슬
matteuccia_struthiopteris|마테우키아 스트루티오프테리스|Matteuccia struthiopteris|vase|579260|A27F50|7D6041|깔때기처럼 펼친 큰 영양잎 가운데 짧고 단단한 포자잎
 oceaniopteris_gibba|오케아니옵테리스 기바|Oceaniopteris gibba|smalltree|639C68|B28B52|805B3D|짧고 가는 비늘 줄기 위의 깃꼴 수관과 좁게 축소된 별도 포자잎
 diplazium_esculentum|디플라지움 에스쿨렌툼|Diplazium esculentum|doublelines|63A27B|B5874F|7D6747|깃꼴 소엽 뒷면 잎맥 양쪽에 나란히 붙는 길쭉한 포자낭군
athyrium_filix_femina|아티리움 필릭스페미나|Athyrium filix-femina|jshaped|88AC82|BD8C57|8B6C45|섬세한 깃꼴 소엽 아래 굽은 갈고리와 말발굽 모양 포막
asplenium_scolopendrium|아스플레니움 스콜로펜드리움|Asplenium scolopendrium|stripes|4F946A|B58A4B|89754C|갈라지지 않은 긴 혀 모양 잎 뒷면의 비스듬하고 긴 짝 포자낭 줄
polystichum_aculeatum|폴리스티쿰 아쿨레아툼|Polystichum aculeatum|shield|4B865D|D4BC82|8A6C49|끝이 뾰족한 단단한 소엽과 중앙에 붙은 둥근 방패형 포막
 dryopteris_filix_mas|드리옵테리스 필릭스마스|Dryopteris filix-mas|kidney|72935F|B69862|8E6A44|여러 소엽 뒷면에 두 줄로 놓인 콩팥형 포막과 비늘 잎자루
pteris_cretica|프테리스 크레티카|Pteris cretica|edge|8BB17A|A67D46|5E7045|긴 손가락처럼 갈라진 잎의 가장자리를 따라 연속된 포자낭 띠
adiantopsis_radiata|아디안톱시스 라디아타|Adiantopsis radiata|radiate|6FA583|B5A775|4F4A38|검은 잎자루 끝에서 방사한 깃가지와 작은 소엽의 가장자리 포자낭군
astrolepis_sinuata|아스트롤레피스 시누아타|Astrolepis sinuata|scales|97A084|B77E4C|8E7152|굵고 좁은 깃꼴 잎 뒷면을 덮은 별비늘과 가장자리 포자낭군
parahemionitis_arifolia|파라헤미오니티스 아리폴리아|Parahemionitis arifolia|heartnet|5E9D78|A58258|3E5645|긴 자루 끝 심장형 잎의 아래면 그물맥을 따라 퍼진 포자낭군
pellaea_rotundifolia|펠라이아 로툰디폴리아|Pellaea rotundifolia|buttons|598967|C3AA78|6A503B|검고 가는 축 양옆의 둥근 단단한 단추 소엽과 말린 가장자리
cyrtomium_falcatum|키르토미움 팔카툼|Cyrtomium falcatum|holly|3F7E62|D4CBA9|927B55|두껍고 낫처럼 굽은 큰 소엽의 아래면에 흩어진 둥근 포막
woodwardia_radicans|우드와르디아 라디칸스|Woodwardia radicans|chain|779D62|B2894F|8A6D46|길게 휘어 땅에 닿는 잎 끝의 새 포기와 사슬형 포자낭군
cibotium_barometz|키보티움 바로메츠|Cibotium barometz|goldhair|839D68|CFAB5E|986F43|황금빛 긴 털의 굵은 땅속줄기, 새 고사리순과 소엽 가장자리 포자낭군
'''
for _v in ([p.strip() for p in ln.split('|')] for ln in _FERN_ROWS.strip().splitlines()):DATA[_v[0]]=_v[1:]
GROUPS['botanical_b08_fern_sporophytes']=[ln.split('|')[0].strip() for ln in _FERN_ROWS.strip().splitlines()]
SOURCES+=['https://www.nzflora.info/factsheet/Taxon/Ptisana-salicina.html','https://www.nzpcn.org.nz/flora/species/sphaeropteris-medullaris/','https://websites.rbge.org.uk/thaiferns/factsheets/index.php?q=Matonia_pectinata.xml','https://efloras.org/florataxon.aspx?flora_id=1&taxon_id=100468','https://www.nparks.gov.sg/florafaunaweb/flora/5/4/5465','https://repository.naturalis.nl/pub/532725/FM2S1998003001006.pdf','https://bsapubs.onlinelibrary.wiley.com/doi/10.3732/ajb.1700135']

def fern(b,p,end,n,width,c,axis,leafwidth=2,lobes=0):
 p=np.array(p,float);v=np.array(end,float)-p;twig(b,p,end,axis,.65)
 for j in range(n):
  u=(j+.5)/(n+1);q=p+v*u;length=width*math.sin(math.pi*u)**.65
  for side in (-1,1):leaf(b,q,q+np.array((side*length,2+length*.22,0)),leafwidth,c,axis,lobes)
def sori(b,p,n,c,kind='round',step=3):
 x,y,z=p
 for j in range(n):
  xx=x+j*step
  if kind=='line':b.tube([(xx,y,z),(xx+1.5,y+3,z)],.55,c)
  elif kind=='paired':
   for off in (-.6,.6):b.tube([(xx+off,y,z),(xx+1.5+off,y+3,z)],.35,c)
  elif kind=='j':b.tube([(xx,y+3,z),(xx+1.5,y+1,z),(xx+1,y-.5,z),(xx-.5,y-.5,z)],.45,c)
  elif kind=='kidney':b.tube([(xx-1,y+1,z),(xx-.7,y-1,z),(xx+1,y-1,z),(xx+1.2,y+1,z),(xx+.2,y+.7,z)],.6,c)
  elif kind=='synangium':b.ball((xx,y,z),(1.2,2.3,.5),c);b.tube([(xx,y-1.8,z+.5),(xx,y+1.8,z+.5)],.2,C('604834'))
  elif kind=='shield':b.ball((xx,y,z),(1.2,1.2,.4),c);b.ball((xx,y,z+.5),(.35,.35,.2),C('8F653F'))
  else:b.ball((xx,y,z),(1,1,.45),c)
def crozier(b,p,r,c,stem):
 x,y,z=p;b.tube([(x,y-15,z),(x,y-4,z)],.8,stem);coil(b,(x,y,z),r,0,c,1.1,thick=.75)
def fertile_panicle(b,p,end,c,n=9,width=5):
 p=np.array(p,float);v=np.array(end)-p;twig(b,p,end,c,.6)
 for j in range(n):
  u=(j+.5)/n;q=p+v*u
  for side in (-1,1):
   ee=q+np.array((side*width*(1-u*.65),2,0));b.tube([q,ee],.35,c)
   for nn in range(3):v0=q+(ee-q)*(nn+.5)/3;b.ball(v0,(.8,1,.7),c)
def _fern(b,k,a,i,c):
 if k=='osmunda_regalis':
  fern(b,(-5,-23,0),(-1,7,0),6,17,a,c,2.4);fertile_panicle(b,(-1,7,0),(8,29,1),i,9,7)
  fern(b,(-5,-23,-4),(-24,8,-4),5,10,a,c,2)
 elif k=='osmundastrum_cinnamomeum':
  for x,y in [(-20,8),(20,15)]:fern(b,(0,-22,0),(x,y,0),9,10,a,c,1.8)
  fertile_panicle(b,(0,-19,4),(2,28,4),i,18,3.2);crozier(b,(-10,-2,2),3,c,i)
 elif k=='botrychium_lunaria':
  b.tube([(-8,-22,0),(-6,7,0),(3,23,1)],.8,c)
  for j in range(5):
   y=-14+j*5
   for side in (-1,1):
    leaf(b,(-7,y,0),(-7+side*9,y+3,0),4,a,c);b.tube([(-7+side*7,y,2),(-7+side*8,y+3,2)],.2,i)
  fertile_panicle(b,(0,7,1),(8,28,1),i,9,7)
 elif k=='ophioglossum_vulgatum':
  b.tube([(-5,-23,0),(-2,0,0),(4,26,0)],.7,c);veinleaf(b,(-4,-13,0),(-13,10,0),12,a,c)
  for j in range(13):
   for side in (-1,1):b.ball((4+side*.8,10+j*1.3,1),(1,1.2,.8),i)
 elif k=='angiopteris_evecta':
  b.ball((-8,-21,-2),(8,6,6),c);fern(b,(-8,-20,0),(2,25,0),5,23,a,c,4)
  for side in (-1,1):
   p=(side*12,1,3);leaf(b,p,(side*28,8,3),5,a,c);sori(b,(side*14,3,5),5,i,'line',step=side*2.6)
  crozier(b,(-19,-4,1),4,i,c)
 elif k=='ptisana_salicina':
  b.ball((0,-22,-2),(9,5,6),c)
  for side in (-1,1):leaf(b,(0,-21,-1),(side*9,-11,0),4,c,i)
  fern(b,(0,-19,0),(1,26,0),4,21,a,c,5)
  for j in range(3):
   y=-8+j*12
   for side in (-1,1):sori(b,(side*5,y+4,3),5,i,'synangium',step=side*2.6)
 elif k=='sphaeropteris_medullaris':
  b.tube([(0,-27,0),(0,11,0)],3.3,c)
  for j in range(14):y=-24+j*2.5;side=(-1)**j;leaf(b,(side*1.7,y,2.5),(side*3.5,y+3,3),1.5,i,c)
  for j,(x,y) in enumerate([(-28,15),(-19,28),(0,32),(19,26),(29,12)]):fern(b,(0,11,0),(x,y,0),7,8,a,c,1.1)
  crozier(b,(3,24,2),3,i,c)
 elif k=='dicksonia_antarctica':
  b.tube([(-9,-24,0),(-7,8,0)],5.5,c)
  for j in range(65):t=j*2.4;y=-22+j%18*1.8;x=-8+5*math.cos(t);z=4*math.sin(t);b.tube([(x,y,z),(x+math.cos(t)*2,y-4,z+math.sin(t)*2)],.25,i)
  fern(b,(-7,8,0),(-26,-1,0),7,8,a,c,1.3);fern(b,(-7,8,0),(23,19,0),9,11,a,c,1.4);crozier(b,(-5,25,0),5,i,c)
 elif k=='leptopteris_hymenophylloides':
  fern(b,(0,-23,0),(0,27,0),11,22,a,c,1,lobes=3)
  for j in range(11):
   y=-15+j*3.5;side=(-1)**j;sori(b,(side*4,y+1,3),3,i,step=side*3)
 elif k=='todea_barbara':
  b.ball((0,-21,-2),(12,7,8),c)
  for j in range(7):t=j*2.4;leaf(b,(5*math.cos(t),-17,3*math.sin(t)),(10*math.cos(t),-10,7*math.sin(t)),3,i,c)
  fern(b,(-3,-14,0),(-18,27,0),9,13,a,c,2.1);fern(b,(3,-14,-2),(24,8,-2),7,11,a,c,2)
  for j in range(8):sori(b,(-13+j*.5,-3+j*3.4,3),3,i,step=2)
 elif k=='dipteris_conjugata':
  b.tube([(0,-24,0),(0,3,0)],1,c)
  for side in (-1,1):
   for j in range(4):
    end=(side*(7+j*6),19-j*4,1);leaf(b,(0,3,0),end,5.8,a,c,lobes=1)
    for n in range(3):u=.35+n*.18;b.ball((end[0]*u,3+(end[1]-3)*u,3),(1,1,.4),i)
 elif k=='matonia_pectinata':
  b.tube([(0,-24,0),(0,0,0)],.9,c)
  for j in range(7):
   t=-1.1+j*.36;end=(26*math.sin(t),24*math.cos(t),0);fern(b,(0,0,0),end,6,5,a,c,.9)
   for n in range(2):u=.45+n*.2;p=(end[0]*u,end[1]*u,2);b.ball(p,(1.5,1.5,.6),i)
 elif k=='schizaea_dichotoma':
  def dich(p,ang,L,depth):
   end=(p[0]+L*math.sin(ang),p[1]+L*math.cos(ang),0);b.tube([p,end],.5,a)
   if depth:
    for side in (-1,1):dich(end,ang+side*.38,L*.72,depth-1)
   else:
    for j in range(5):
     yy=end[1]-3+j*1.2;b.tube([(end[0]-3,yy,1),(end[0]+3,yy,1)],.4,i)
  dich((0,-23,0),0,22,3)
 elif k=='actinostachys_pennula':
  for j in range(4):
   x=-10+j*6;leaf(b,(0,-24,0),(x,13+j%2*5,0),1.4,a,c)
   for n in range(4):
    end=(x+(n-1.5)*3,27-abs(n-1.5)*2,0);b.tube([(x,13+j%2*5,0),end],.6,i)
    for u in (.3,.5,.7,.9):b.ball((x+(end[0]-x)*u,15+(end[1]-15)*u,1),(.8,1,.5),i)
 elif k=='anemia_mexicana':
  fern(b,(0,-22,0),(4,8,0),5,19,a,c,3,lobes=2)
  for side in (-1,1):fertile_panicle(b,(0,-20,1),(side*12,28,1),i,14,4)
 elif k=='onoclea_sensibilis':
  fern(b,(-8,-23,-2),(-17,20,-2),5,13,a,c,4,lobes=1)
  twig(b,(-3,-23,1),(14,25,1),c,.8)
  for j in range(8):
   y=-13+j*5;x=1+j*1.3
   for side in (-1,1):
    twig(b,(x,y,1),(x+side*6,y+4,1),c,.4)
    for n in range(3):b.ball((x+side*(n+1)*2,y+1+n,2),(1.7,2.1,1.3),i)
 elif k=='matteuccia_struthiopteris':
  for end in [(-27,21,0),(-16,29,-3),(18,28,-3),(28,15,0)]:fern(b,(0,-23,0),end,9,9,a,c,1.7)
  fertile_panicle(b,(0,-22,4),(1,12,4),i,14,3)
 elif k=='oceaniopteris_gibba':
  b.tube([(0,-23,0),(0,-8,0)],2.5,c)
  for j in range(13):y=-23+j;side=(-1)**j;leaf(b,(side*1.5,y,1),(side*4,y+4,2),1.3,i,c)
  for end in [(-25,8,0),(-12,24,0),(7,28,0),(26,12,0)]:fern(b,(0,-8,0),end,8,6,a,c,1.4)
  fern(b,(0,-8,3),(18,-14,3),7,3,i,c,.6)
 elif k in ('diplazium_esculentum','athyrium_filix_femina','polystichum_aculeatum','dryopteris_filix_mas'):
  if k=='diplazium_esculentum':
   fern(b,(-15,-21,-2),(-19,23,-2),7,10,a,c,1.5);veinleaf(b,(-3,-16,1),(24,15,1),9,a,c,n=7)
   for j in range(5):sori(b,(3+j*4,-10+j*5,4),2,i,'paired',step=-3)
  elif k=='athyrium_filix_femina':
   fern(b,(-17,-22,-3),(-9,25,-3),9,11,a,c,1.1,lobes=3);leaf(b,(-2,-17,1),(26,14,1),7.5,a,c,lobes=3)
   for j in range(6):sori(b,(1+j*4,-11+j*4.6,4),2,i,'j',step=-3)
  elif k=='polystichum_aculeatum':
   fern(b,(0,-23,-2),(-13,24,-2),7,13,a,c,2,lobes=2);leaf(b,(3,-18,1),(27,13,1),7,a,c,lobes=2)
   for j in range(5):sori(b,(7+j*3,-11+j*5,4),2,i,'shield',step=-3)
  else:
   b.ball((-11,-22,-1),(6,4,5),c);fern(b,(-11,-19,-3),(-18,27,-3),9,10,a,c,1.6,lobes=2);leaf(b,(-3,-17,1),(26,13,1),8,a,c,lobes=2)
   for j in range(5):sori(b,(3+j*4,-10+j*4.7,4),2,i,'kidney',step=-3)
 elif k=='asplenium_scolopendrium':
  for j,(p,end) in enumerate([((-6,-23,0),(-14,25,0)),((0,-23,-4),(10,26,-4)),((5,-23,-1),(27,3,0))]):
   leaf(b,p,end,6,a,c)
   if j==0:
    for n in range(10):
     y=-14+n*3.2;x=-7-n*.5
     for side in (-1,1):b.tube([(x+side*.6,y,3),(x+side*5,y+3,3)],.45,i)
 elif k=='pteris_cretica':
  b.tube([(0,-24,0),(0,8,0)],.6,c)
  for p,end in [((0,-10,0),(-25,15,0)),((0,-10,0),(25,15,0)),((0,1,0),(-14,29,0)),((0,1,0),(14,29,0)),((0,5,0),(0,34,0))]:
   leaf(b,p,end,2.8,a,c);v=np.array(end,dtype=float)-p;s=np.cross(v,(0,0,1));s/=np.linalg.norm(s)
   for sign in (-1,1):b.tube([np.array(p)+v*u+s*sign*2.5*math.sin(math.pi*u)+np.array((0,0,2.2)) for u in np.linspace(.1,.9,30)],.35,i)
 elif k=='adiantopsis_radiata':
  b.tube([(0,-24,0),(0,-3,0)],.7,c)
  for j in range(6):
   t=-1.25+j*.5;end=(28*math.sin(t),-3+28*math.cos(t),0);fern(b,(0,-3,0),end,6,4.5,a,c,1.3)
   for n in range(3):u=.35+n*.2;sori(b,(end[0]*u,(-3+(end[1]+3)*u),2),1,i)
 elif k=='astrolepis_sinuata':
  for j,(p,end) in enumerate([((-4,-23,0),(-16,24,0)),((2,-23,-2),(6,27,-2)),((5,-23,1),(25,3,1))]):
   fern(b,p,end,9,5,a,c,2,lobes=1)
   for n in range(25):u=(n+.5)/25;q=np.array(p)*(1-u)+np.array(end)*u;sori(b,(q[0]+(-1)**n*2,q[1],q[2]+3),1,i)
 elif k=='parahemionitis_arifolia':
  for p,end,w in [((-9,-22,0),(-16,20,0),11),((0,-22,-4),(17,15,-4),10),((4,-22,2),(12,-4,2),7)]:
   twig(b,p,(end[0],end[1]-12,end[2]),c,.5);veinleaf(b,(end[0],end[1]-12,end[2]),end,w,a,c,n=5,heart=True)
   x=end[0];y=end[1]-6;z=end[2]+3
   for side in (-1,1):
    for j in range(3):b.tube([(x,y-4+j*3,z),(x+side*(7-j),y+j*2,z),(x+side*2,y+4+j,z)],.28,i)
 elif k=='pellaea_rotundifolia':
  for end in [(-23,22,0),(8,29,-2),(25,7,1)]:
   p=(-2,-24,0);twig(b,p,end,c,.6)
   for j in range(7):
    u=(j+.5)/8;q=np.array(p)*(1-u)+np.array(end)*u
    for side in (-1,1):
     x=q[0]+side*4;y=q[1]+1;b.tube([q,(x,y,q[2])],.3,c);b.ball((x,y,q[2]),(3.2,3.6,.8),a)
     if end[0]<0:b.tube([(x-2,y-1,q[2]+.8),(x,y-2.7,q[2]+.8),(x+2,y-1,q[2]+.8)],.35,i)
 elif k=='cyrtomium_falcatum':
  twig(b,(-2,-24,0),(1,28,0),c,.8)
  for j in range(5):
   y=-16+j*9
   for side in (-1,1):
    leaf(b,(0,y,0),(side*22,y+9,0),5,a,c,lobes=1)
    for n in range(4):sori(b,(side*(7+n*3),y+4+n*.6,3),1,i)
 elif k=='woodwardia_radicans':
  pts=[(-19,-23,0),(-10,1,0),(6,18,0),(20,12,0),(26,-9,1)];b.tube(pts,.9,c)
  for j in range(8):
   x=-13+j*4;y=-8+22*math.sin(j*.26)
   for side in (-1,1):leaf(b,(x,y,0),(x+side*9,y+6,0),2.5,a,c,lobes=2)
   for side in (-1,1):b.tube([(x+side*3,y+2,3),(x+side*6,y+4,3)],.5,i)
  for j in range(4):t=j*math.tau/4;leaf(b,(26,-9,1),(26+7*math.cos(t),-9+8*math.sin(t),1),1.8,a,c)
  for j in range(3):b.tube([(26,-9,1),(22+j*3,-19,2)],.25,c)
 elif k=='cibotium_barometz':
  b.ball((-3,-18,0),(13,7,9),c)
  for j in range(100):t=j*2.4;x=-3+11*math.cos(t);y=-17+j%5;z=7*math.sin(t);b.tube([(x,y,z),(x+2*math.cos(t),y+4,z+2*math.sin(t))],.23,i)
  crozier(b,(-8,18,0),7,i,c);fern(b,(2,-14,-2),(22,18,-2),8,12,a,c,1.6,lobes=2)
  for j in range(5):sori(b,(9+j*2,-3+j*4,2),2,i,step=-2)

# Publish the complete inventory only after all four domains are authored.
COLORS=MappingProxyType({k:'#'+v[3] for k,v in DATA.items()})
SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_botanical_b08_'+k,'#'+v[3],1,1,10,30,v[6]) for k,v in DATA.items()})
FEATURES=MappingProxyType({k:v[6] for k,v in DATA.items()})
SUBJECT_THEMES={k:('덩굴식물의 부착 방식' if k in GROUPS['botanical_b08_climbers'] else '식충식물의 포획 구조' if k in GROUPS['botanical_b08_carnivores'] else '줄기에서 피는 노간생화' if k in GROUPS['botanical_b08_cauliflory'] else '육상 양치의 생식 구조') for k in DATA}
SOURCE_INFO={k:{'scientific_name':v[1],'functional_structure':v[2],'identity':v[6],'theme':SUBJECT_THEMES[k]} for k,v in DATA.items()}
SOURCES+=['https://www.nparks.gov.sg/florafaunaweb/flora/3/3/3344','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:822672-1/general-information','https://repository.naturalis.nl/pub/532605/FM1S1948004001032.pdf','https://powo.science.kew.org/taxon/16435-1','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:2006-1']
TAXONOMIC_NORMALIZATIONS={'dillenia_bolsteri':['Dillenia cauliflora'],'cola_cauliflora':['Sterculia cauliflora','Edwardia cauliflora'],'scaphocalyx_spathacea':['Scaphocalyx spathaceus [incorrect spelling]'],'epicharis_cuneata':['Dysoxylum cauliflorum'],'colea_floribunda':['Ophiocolea floribunda','Colea cauliflora'],'ptisana_salicina':['Marattia salicina'],'sphaeropteris_medullaris':['Cyathea medullaris'],'oceaniopteris_gibba':['Blechnum gibbum'],'parahemionitis_arifolia':['Hemionitis arifolia','Mickelopteris cordata'],'schnella_guianensis':['Bauhinia guianensis']}
SOURCE_INFO['roridula_gorgonias']['qualification']='Indirect carnivory through mutualist insects.'
SOURCE_INFO['roridula_dentata']['qualification']='Indirect carnivory through mutualist insects.'
SOURCE_INFO['cola_cauliflora']['qualification']='Distinct cauliflorous tree; not edible kola nuts Cola nitida or C. acuminata.'
REVISION='botanical.b08.1'
def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in DATA:return base_parts
 v=DATA[k];a,i,c=map(C,v[3:6]);b=_Builder(color)
 if k in GROUPS['botanical_b08_climbers']:_climber(b,k,a,i,c)
 elif k in GROUPS['botanical_b08_carnivores']:_carnivore(b,k,a,i,c)
 elif k in GROUPS['botanical_b08_cauliflory']:_cauliflory(b,k,a,i,c)
 else:_fern(b,k,a,i,c)
 if not b.parts:raise ValueError('Missing actual b08 geometry: '+k)
 return finish(b,(.08,-.12,0))
