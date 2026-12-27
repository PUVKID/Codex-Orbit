# Full comparison

[Index](README.md) · [Previous](part-022.md) · [Next](part-024.md)

```diff
+satay_peanut_sauce|사테 땅콩 소스|B77F38|DEB778|9B674B|볶은 땅콩과 코코넛을 끓인 황토색 거친 소스
+bagna_cauda|바냐 카우다|A28A55|D2BF85|7D6C8A|촛불 화로 위 따뜻하게 데우는 마늘 멸치 오일 소스
+beurre_blanc_sauce|뵈르 블랑|D7D2AF|EEE4C5|9BAC9C|와인 환원액에 작은 차가운 버터 입방을 넣으며 유화하는 장면
+caramel_sauce|캐러멜 소스|BD7925|E2AD56|8D6041|설탕을 녹인 구리 팬에서 흘러내리는 투명한 호박색 끈
+chocolate_sauce|초콜릿 소스|543630|9E6D53|C19C7D|녹인 초콜릿이 주걱에서 넓은 리본으로 떨어지는 장면
+creme_anglaise_sauce|크렘 앙글레즈|DDC885|F1E0AC|A98A61|우유 달걀 커스터드가 나무 숟가락 뒷면을 얇게 덮는 장면
+rouille_sauce|루이유|D49036|E9BA6A|A3614B|빵과 마늘 및 사프란을 으깨 만든 황금색 유화 소스
+skordalia|스코르달리아|D4D1B7|ECE2C2|849D81|으깬 감자와 마늘 및 기름이 만든 흰 부채 홈의 퓌레
+maple_syrup|메이플 시럽|B67828|E6BB6A|886341|얕은 증발 팬에서 졸인 황금 단풍 수액과 굵은 한 방울
+balsamic_reduction|발사믹 리덕션|4D2B42|A36D78|B89565|작은 팬에서 농축한 어두운 자주 시럽의 윤기 나는 가는 선
+'''
+_GROUP_TABLES=[('botanical_b05_soups','세계의 수프와 스튜',_SOUPS),('botanical_b05_salads','세계의 샐러드',_SALADS),('botanical_b05_sandwiches','세계의 샌드위치',_SANDWICHES),('botanical_b05_sauces','식탁의 소스와 양념',_SAUCES)]
+_GROUPS={};_DATA=[]
+for gid,title,table in _GROUP_TABLES:
+ rows=[[v.strip() for v in line.split('|')] for line in table.strip().splitlines()];_GROUPS[gid]=[r[0] for r in rows];_DATA.extend((gid,title,*r) for r in rows)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_b05_'+k,'#'+a,1,1,28,32,f) for gid,title,k,n,a,b,c,f in _DATA})
+COLORS=MappingProxyType({k:'#'+a for gid,title,k,n,a,b,c,f in _DATA})
+SUBJECT_THEMES=MappingProxyType({k:title for gid,title,k,n,a,b,c,f in _DATA})
+PALETTES={k:(a,b,c) for gid,title,k,n,a,b,c,f in _DATA};EVENT_KINDS=MappingProxyType({})
+def _rgb(h):return tuple((int(h[j:j+2],16)/255.)**2.2 for j in (0,2,4))
+def _p(k):return tuple(_rgb(h) for h in PALETTES[k])
+_WHITE=_rgb('EEE2BF');_GREEN=_rgb('4B956C');_DARK=_rgb('463641');_BROWN=_rgb('8D5E3C');_RED=_rgb('C84D49');_GOLD=_rgb('DDBE48')
+def _place(b,parts,pos=(0,0,0),scale=1,angles=(0,0,0)):b.parts+=_copy_pose(parts,angles,(scale,scale,scale),pos)
+def _stream(b,start,end,r,c,bend=0):
+ b.tube([(start[0]*(1-u)+end[0]*u+bend*math.sin(u*math.pi),start[1]*(1-u)+end[1]*u,start[2]*(1-u)+end[2]*u) for u in b.np.linspace(0,1,65)],r,c)
+def _vessel(b,r=24,depth=18,y=-15,c=None,liquid=None,handles=False,square=False):
+ if c is None:c=_rgb('577F88')
+ if square:
+  b.box((0,y-depth/2,0),(r*2,3,r*1.7),c)
+  for ss in (-1,1):b.box((ss*r,y,0),(2.5,depth,r*1.7),c);b.box((0,y,ss*r*.85),(r*2,depth,2.5),c)
+ else:b.profile([(0,y-depth*.5),(r*.55,y-depth*.5),(r,y+depth*.5),(r-1.5,y+depth*.5),(r*.5,y-depth*.34),(0,y-depth*.34)],color=c)
+ top=y+depth*.30
+ if liquid is not None:b.ball((0,top,0),(r-2,.7,r-2),liquid)
+ if handles:
+  for ss in (-1,1):b.tube([(ss*(r-1),y+depth*.3,0),(ss*(r+8),y+depth*.35,0),(ss*(r+9),y-depth*.05,0),(ss*(r-1),y-depth*.10,0)],.8,c)
+ return top
+
+def _plate(b,r=28,c=None):
+ if c is None:c=_rgb('91ADB1')
+ b.profile([(0,-15),(r*.8,-15),(r,-10),(r,-8.5),(r*.8,-12),(0,-12)],color=c)
+ return -10
+
+def _dice(b,pos,n,c,rx=18,rz=18,size=(3,3,3)):
+ for j in range(n):
+  t=j*2.4;r=math.sqrt((j+.5)/n);b.box((pos[0]+rx*r*math.cos(t),pos[1]+j%3*.7,pos[2]+rz*r*math.sin(t)),size,c,angle=t)
+def _beans(b,pos,n,c,rx=18,rz=18,s=1.5):
+ for j in range(n):
+  t=j*2.4;r=math.sqrt((j+.5)/n);b.ball((pos[0]+rx*r*math.cos(t),pos[1]+j%3*.4,pos[2]+rz*r*math.sin(t)),(s,s*.65,s*1.5),c)
+def _leaf(b,pos,ang,w,l,c,curl=3):b.blade(pos,ang,w,l,c,curl)
+def _disc(b,pos,r,c,h=.8):b.profile([(0,-h/2),(r,-h/2),(r,h/2),(0,h/2)],pos,c)
+def _egg(b,pos,s=1):
+ b.ball(pos,(5*s,1.1*s,7*s),_WHITE);b.ball((pos[0],pos[1]+1.1*s,pos[2]),(2.8*s,.6*s,3.4*s),_GOLD)
+def _bread(b,pos,size,c,crust=None):
+ b.box(pos,size,_BROWN if crust is None else crust);b.box((pos[0],pos[1]+.2,pos[2]+.2),(size[0]*.93,size[1]*.88,size[2]*.96),c)
+def _meat(b,pos,size,c):
+ b.ball(pos,size,c)
+ for j in range(4):x=pos[0]+(j-1.5)*size[0]*.4;b.tube([(x,pos[1]+size[1]*.9,pos[2]-size[2]*.8),(x+1,pos[1]+size[1],pos[2]+size[2]*.8)],.22,_BROWN)
+def _spoon(b,pos,c,liquid,angle=-.5):
+ q=_Builder(c);q.ball((0,0,0),(6,.6,9),c);q.ball((0,.6,0),(4,.3,6),liquid);q.tube([(0,0,-7),(0,0,-30)],.7,c);_place(b,q.finish(),pos,1,(.4,0,angle))
+
+def _soup(b,k,p):
+ a,inside,accent=p;np=b.np
+ if k=='gazpacho':
+  y=_vessel(b,21,10,-21,accent,a)
+  q=_Builder(accent);q.profile([(0,-13),(10,-13),(11,4),(5,12),(4,22),(0,22)],color=accent);q.tube([(9,4,0),(18,4,0),(18,-8,0),(10,-10,0)],.8,inside);_place(b,q.finish(),(17,15,0),1,(0,0,.55))
+  _stream(b,(7,29,2),(-7,y+1,3),1.1,a,3);_dice(b,(0,y+1,0),12,inside,16,15,(2,1,2))
+ elif k=='borscht':
+  y=_vessel(b,25,18,-14,accent,a,True)
+  for j in range(24):z=-18+j*1.5;b.tube([(x,y+1,z+2*math.sin(x*.2+j)) for x in np.linspace(-16,16,30)],.36,_RED)
+  b.tube([(u*11*math.cos(u*math.tau*2),y+2,u*11*math.sin(u*math.tau*2)) for u in np.linspace(0,1,80)],.8,_WHITE)
+  _leaf(b,(13,y+1,5),-.4,4,14,_GREEN)
+ elif k=='french_onion_soup':
+  y=_vessel(b,23,18,-13,accent,a,True)
+  b.ball((0,y+1,0),(21,3,20),_BROWN);b.ball((0,y+3,0),(20,1.3,19),inside)
+  for j in range(30):t=j*2.4;r=18*math.sqrt(j/30);b.ball((r*math.cos(t),y+4,r*math.sin(t)),(.7,.15,1.3),a)
+  _spoon(b,(26,8,6),accent,inside,-.3)
+ elif k=='bouillabaisse':
+  y=_vessel(b,28,12,-17,accent,a,True)
+  for x,z,ang in [(-12,0,.2),(8,-9,-.7),(10,12,.5)]:
+   q=_Builder(inside);_meat(q,(0,0,0),(8,2,4),inside);q.tube([(-6,2.2,-3),(0,2.4,-2),(6,2.2,-3)],.4,accent);_place(b,q.finish(),(x,y+1,z),1,(0,ang,0))
+  for x,z in [(-18,12),(18,-3),(0,16)]:
+   for ss in (-1,1):b.ball((x+ss*2,y+3,z),(2,4,6),_DARK)
+   b.ball((x,y+4,z),(1.7,1,3),inside)
+ elif k=='tom_yum':
+  y=_vessel(b,26,17,-15,accent,a,True)
+  b.profile([(4,y-4),(6,y-4),(5,20),(3,23),(3,y-4)],color=accent)
+  for j in range(4):
+   x=(-1)**j*(11+j%2*7);z=(-1)**(j//2)*10
+   b.tube([(x+5*math.cos(t),y+1,z+5*math.sin(t)) for t in np.linspace(-.4,math.pi*1.3,40)],1.8,inside)
+   b.ball((x-4,y+1,z-3),(2,1,3),_RED)
+  for j in range(3):b.tube([(-18+j*7,y+1,-10),(-14+j*7,y+2,12)],.7,_GREEN)
+ elif k=='minestrone':
+  y=_vessel(b,25,17,-14,accent,a,True,True)
+  for color,n in [(_GOLD,14),(_GREEN,16),(_RED,12)]:_dice(b,(0,y+1,0),n,color,20,19,(3.5,2,3))
+  _beans(b,(0,y+2,0),15,inside,19,17,1.6)
+ elif k=='clam_chowder':
+  # The bread bowl is cut open, with a detached cap showing the real crumb.
+  b.profile([(0,-27),(15,-27),(25,-10),(23,4),(19,4),(17,-13),(0,-18)],color=_BROWN)
+  y=-1;b.ball((0,y,0),(20,1,20),a)
+  _dice(b,(0,y+1,0),15,inside,16,16,(3.5,2,3.5))
+  for x,z in [(-8,-10),(11,7),(1,13)]:b.ball((x,y+2,z),(3,1,2),accent)
+  _spoon(b,(25,17,4),accent,a,-.4)
+  b.ball((-21,-15,16),(8,2,10),_BROWN);b.ball((-21,-12.8,16),(7,.4,8),inside)
+ elif k=='goulash_stew':
+  y=_vessel(b,25,22,-11,accent,a)
+  for ss in (-1,1):b.tube([(ss*24,-3,0),(ss*18,22,0),(0,29,0)],.8,accent)
+  for j in range(11):t=j*2.4;r=18*math.sqrt(j/11);_meat(b,(r*math.cos(t),y+2,r*math.sin(t)),(4,2.6,3),inside)
+  _dice(b,(0,y+1,0),10,_GOLD,18,17,(3,2.3,3))
+ elif k=='ratatouille':
+  y=_vessel(b,30,8,-16,accent,None,True)
+  for j in range(22):t=j*2.4;r=24*math.sqrt(j/22);x=r*math.cos(t);z=r*math.sin(t)
+  for j,c in enumerate((a,_GREEN,_RED)):
+   for q in range(10):t=q*2.4+j;r=23*math.sqrt(q/10);b.ball((r*math.cos(t),y+2+j*.2,r*math.sin(t)),(4.6,1.5,3),c)
+  for j in range(8):x=-18+j*5;b.box((x,y+1,-12+j%3*9),(4,3,4),inside,angle=j*.4)
+ elif k=='tagine_stew':
+  y=_vessel(b,25,9,-22,accent,a)
+  _dice(b,(0,y+1,0),12,inside,19,18,(5,3,4));_beans(b,(0,y+3,0),13,_GOLD,18,17,1.8)
+  q=_Builder(accent);q.profile([(0,-12),(23,-12),(4,25),(3,28),(0,28)],color=accent);q.ring((0,-9,0),21,.7,inside);_place(b,q.finish(),(20,18,-8),.9,(0,0,-.5))
+ elif k=='cassoulet':
+  y=_vessel(b,27,13,-18,accent,a)
+  _beans(b,(0,y+1,0),95,inside,23,20,1.5)
+  for x,z,t in [(-12,0,-.3),(5,8,.2),(14,-10,.9)]:b.tube([(x-6*math.cos(t),y+3,z-6*math.sin(t)),(x+6*math.cos(t),y+3,z+6*math.sin(t))],2.3,_BROWN)
+  for j in range(30):t=j*2.4;r=21*math.sqrt(j/30);b.ball((r*math.cos(t),y+3,r*math.sin(t)),(.5,.2,.6),_BROWN)
+ elif k=='feijoada':
+  y=_vessel(b,24,23,-10,_DARK,a,True);_beans(b,(0,y+1,0),95,_DARK,19,18,1.3)
+  for j in range(8):t=j*2.4;r=15*math.sqrt(j/8);_meat(b,(r*math.cos(t),y+3,r*math.sin(t)),(4,2,3),inside)
+  for x,z in [(-10,-7),(12,9)]:_disc(b,(x,y+4,z),4,accent,2)
+ elif k=='gumbo':
+  y=_vessel(b,27,14,-17,accent,a)
+  b.ball((11,y+3,5),(10,5,10),_WHITE)
+  for j in range(25):t=j*2.4;r=8*math.sqrt(j/25);b.ball((11+r*math.cos(t),y+5,5+r*math.sin(t)),(.4,.2,.8),inside)
+  for x,z in [(-12,-4),(-3,12),(-6,-14)]:
+   _disc(b,(x,y+1,z),3,_GREEN,1);b.flower((x,y+2,z),5,1,2,inside,0,eye=False)
+  b.tube([(-19+5*math.cos(t),y+2,9+5*math.sin(t)) for t in np.linspace(-.4,4,40)],1.5,inside)
+ elif k=='mulligatawny':
+  y=_vessel(b,23,13,-21,accent,a);_dice(b,(0,y+1,0),12,inside,18,16,(2.3,1.5,2.3))
+  _spoon(b,(16,23,2),accent,a,-.5);_stream(b,(12,20,3),(-3,y+1,4),1.2,a,2)
+  for j in range(8):t=j*2.4;b.ball((12*math.cos(t),y+1,12*math.sin(t)),(.5,.3,1.3),_WHITE)
+ elif k=='harira':
+  y=_vessel(b,26,15,-14,accent,a)
+  _beans(b,(0,y+1,0),32,inside,21,20,1.6);_beans(b,(0,y+1,0),70,_BROWN,22,20,.65)
+  for j in range(14):t=j*2.4;r=18*math.sqrt(j/14);_leaf(b,(r*math.cos(t),y+2,r*math.sin(t)),t,1,4,_GREEN,0)
+  b.tube([(-23,y+4,-4),(-32,y+6,0),(-33,y+2,7)],1.1,accent)
+ elif k=='avgolemono':
+  y=_vessel(b,25,14,-17,accent,a)
+  for j in range(18):t=j*2.4;r=20*math.sqrt(j/18);x=r*math.cos(t);z=r*math.sin(t);b.tube([(x-3,y+1,z),(x,y+1.5,z+2),(x+4,y+1,z+1)],.5,inside)
+  # Lemon and whisk represent tempering eggs into broth, not noodle garnish.
+  b.profile([(0,0),(7,0),(7,1),(0,1)],(20,11,-7),_GOLD)
+  for j in range(9):t=j*math.tau/9;b.tube([(10,8,0),(10+4*math.cos(t),16,4*math.sin(t)),(10,24,0)],.18,accent)
+  b.tube([(10,23,0),(17,37,0)],.8,_BROWN)
+ elif k=='pozole':
+  y=_vessel(b,25,17,-14,accent,a)
+  for j in range(40):t=j*2.4;r=20*math.sqrt(j/40);x=r*math.cos(t);z=r*math.sin(t);b.ball((x,y+1,z),(1.8,1,2),inside);b.ball((x+.6,y+1.8,z),(.5,.3,.7),accent)
+  for j in range(5):t=j*.9;_disc(b,(14*math.cos(t),y+3,14*math.sin(t)),4,_WHITE,.5);b.ring((14*math.cos(t),y+3.3,14*math.sin(t)),4,.25,_RED)
+ elif k=='menudo_soup':
+  y=_vessel(b,24,17,-19,accent,a)
+  # A large lifted honeycomb tripe piece gives the recipe its identity.
+  q=_Builder(inside);q.wedge([(-10,-10),(9,-8),(11,12),(-8,15)],1,inside)
+  for row in range(5):
+   for j in range(4):x=-7+j*4+(row%2)*2;z=-6+row*4;q.tube([(x+1.9*math.cos(t),1,z+1.9*math.sin(t)) for t in np.linspace(0,math.tau,7)],.25,_BROWN)
+  _place(b,q.finish(.8),(12,17,4),1,(0,0,-.2));b.tube([(10,22,7),(27,36,6)],.65,_BROWN)
+  _dice(b,(0,y+1,0),14,inside,17,16,(3,1,3))
+ elif k=='miso_soup':
+  y=_vessel(b,25,17,-15,_DARK,a)
+  for x,z in [(-10,-5),(11,6),(5,-13),(-2,12)]:b.box((x,y+2,z),(6,3.5,5),inside,angle=x*.05)
+  for j in range(7):t=j*2.4;_leaf(b,(13*math.cos(t),y+1,13*math.sin(t)),t,3,7,_GREEN,1)
+ elif k=='sundubu_jjigae':
+  y=_vessel(b,22,22,-12,_DARK,a,True)
+  for j in range(7):t=j*2.4;r=15*math.sqrt(j/7);b.ball((r*math.cos(t),y+2,r*math.sin(t)),(5,2.7,4),inside)
+  _egg(b,(5,y+4,0),.65)
+  for j in range(5):b.ring((-12+j*5,y+3,9),1,.3,_GREEN)
+ elif k=='kimchi_jjigae':
+  y=_vessel(b,25,18,-18,accent,a)
+  for j in range(4):_leaf(b,(-15+j*9,y+2,-12),(-1)**j*.5,5,19,inside,3)
+  q=_Builder(inside);q.blade((0,-13,0),.1,7,32,inside,7)
+  for j in range(5):q.tube([(-4,-7+j*4,2),(4,-4+j*4,3)],.4,_WHITE)
+  _place(b,q.finish(),(11,10,8),1,(0,0,-.2))
+  for x in (12,15):b.tube([(x,21,8),(x+13,37,8)],.45,_BROWN)
+ elif k=='samgyetang':
+  y=_vessel(b,29,17,-18,accent,a)
+  b.ball((0,y+5,0),(13,7,18),inside)
+  for ss in (-1,1):
+   b.ball((ss*12,y+7,11),(6,4,8),inside);b.tube([(ss*15,y+6,13),(ss*19,y+8,23)],2.2,inside)
+   b.ball((ss*12,y+3,-9),(5,3,9),a)
+  b.ball((0,y+9,0),(7,1,11),a);_beans(b,(0,y+10,0),25,_WHITE,5,9,.6)
+  b.tube([(-15,y+4,-18),(-10,y+4,-10),(-15,y+4,-6)],1,_GOLD)
+ elif k=='matzo_ball_soup':
+  y=_vessel(b,27,14,-16,accent,a)
+  for x,z,r in [(-10,-5,8),(10,-6,7),(0,12,6)]:
+   b.ball((x,y+r*.4,z),(r,r*.7,r),inside)
+   for j in range(12):t=j*2.4;rr=r*.7*math.sqrt(j/12);b.ball((x+rr*math.cos(t),y+r*.95,z+rr*math.sin(t)),(.2,.13,.2),_BROWN)
+  for j in range(5):_disc(b,(-17+j*8,y+1,15),2,_GOLD,.6)
+ elif k=='egusi_soup':
+  y=_vessel(b,26,17,-15,accent,a)
+  for j in range(55):t=j*2.4;r=21*math.sqrt(j/55);b.ball((r*math.cos(t),y+1,r*math.sin(t)),(1.7,1,1.3),inside)
+  for j in range(8):t=j*2.4;_leaf(b,(17*math.cos(t),y+2,17*math.sin(t)),t,2.7,10,_GREEN,1)
+  for x,z in [(-8,4),(8,-9),(12,11)]:_meat(b,(x,y+2,z),(4,2.5,3),_BROWN)
+ elif k=='okro_soup':
+  y=_vessel(b,25,15,-20,accent,a)
+  for j in range(12):t=j*2.4;r=18*math.sqrt(j/12);x=r*math.cos(t);z=r*math.sin(t);_disc(b,(x,y+1,z),3,_GREEN,1.2);b.flower((x,y+2,z),5,.7,1.8,inside,0,eye=False)
+  _spoon(b,(13,25,3),accent,a,-.4)
+  for j in range(7):_stream(b,(9+j*.9,23,4),(-5+j*2,y+1,5),.18,inside,2)
+ elif k=='caldo_verde':
+  y=_vessel(b,27,13,-16,accent,a)
+  for j in range(40):z=-20+j;b.tube([(x,y+1,z+1.3*math.sin(x*.5+j)) for x in np.linspace(-19,19,30)],.20,_GREEN)
+  for x,z in [(-12,-9),(11,8),(3,-14)]:_disc(b,(x,y+2,z),4,accent,1);b.ring((x,y+2.6,z),3,.3,inside)
+ elif k=='pea_soup':
+  y=_vessel(b,24,13,-20,accent,a)
+  b.tube([(u*15*math.cos(u*math.pi*3),y+1,u*15*math.sin(u*math.pi*3)) for u in np.linspace(0,1,90)],.5,inside)
+  for j in range(8):t=j*.8;b.ball((16*math.cos(t),y+1.3,16*math.sin(t)),(1.1,.7,1.1),a)
+  _spoon(b,(18,18,4),accent,a,-.7)
+ elif k=='vichyssoise':
+  y=_vessel(b,21,10,-24,accent,a)
+  q=_Builder(accent);q.profile([(0,-10),(10,-10),(12,4),(8,14),(0,14)],color=accent);q.tube([(-8,10,0),(-17,16,0),(-19,18,0)],1.2,accent);_place(b,q.finish(),(17,15,-2),1,(0,0,.4))
+  _stream(b,(-1,28,1),(-6,y+1,3),1.2,inside,-2)
+  for j in range(8):b.tube([(-10+j*3,y+1,-3),(-8+j*3,y+1,3)],.15,_GREEN)
+ elif k=='hot_sour_soup':
+  y=_vessel(b,25,17,-15,accent,a)
+  for j in range(24):t=j*2.4;r=20*math.sqrt(j/24);x=r*math.cos(t);z=r*math.sin(t);b.tube([(x-4,y+1,z),(x,y+1.5,z+2),(x+5,y+1,z)],.21,inside)
+  for j in range(7):b.box((-17+j*5,y+2,(-1)**j*8),(1.7,1.4,9),_WHITE,angle=j*.2)
+  for x,z in [(-12,3),(7,-10),(14,9)]:b.blade((x,y+1,z),.3,3,8,_DARK,4)
+ elif k=='chanko_nabe':
+  y=_vessel(b,28,24,-18,accent,a,True)
+  for j in range(6):_leaf(b,(-21+j*8,y+1,-11),(-1)**j*.25,5,34-abs(j-2)*3,inside if j%2 else _GREEN,6)
+  for x,z in [(-13,9),(1,10),(14,8)]:b.ball((x,y+4,z),(4.2,3,4),_BROWN)
+  for j in range(4):b.box((-8+j*5,y+8,0),(3.6,4,17),_WHITE,angle=.15)
+ elif k=='chili_con_carne':
+  y=_vessel(b,25,19,-14,accent,a,True,True)
+  _beans(b,(0,y+1,0),65,_RED,21,19,1.7);_dice(b,(0,y+1,0),60,_BROWN,22,20,(1.4,1,1.3));_beans(b,(0,y+2,0),18,inside,17,17,.6)
+ else:
+  y=_vessel(b,25,16,-15,accent,a,True);_beans(b,(0,y+1,0),130,_DARK,21,20,.7)
+  b.tube([(u*17*math.cos(u*math.pi*3),y+2,u*17*math.sin(u*math.pi*3)) for u in np.linspace(0,1,100)],.65,inside)
+
+def _salad(b,k,p):
+ a,inside,accent=p;np=b.np
+ if k=='som_tam':
+  y=_vessel(b,23,28,-14,_BROWN,None)
+  for j in range(55):t=j*2.4;r=18*math.sqrt(j/55);x=r*math.cos(t);z=r*math.sin(t);b.tube([(x-5,y+1,z),(x,y+2,z+2),(x+7,y+1,z+1)],.25,a)
+  b.tube([(7,y+3,0),(22,34,0)],3,accent)
+  for j in range(5):b.tube([(-15+j*6,y+3,-12),(-11+j*6,y+3,14)],.7,_GREEN)
+  _dice(b,(0,y+2,0),8,_RED,16,16,(3,2,3));return
+ if k=='esquites':
+  y=_vessel(b,16,38,-3,accent,a)
+  _beans(b,(0,y+1,0),70,a,13,13,1.3)
+  b.tube([(u*10*math.cos(u*math.pi*4),y+3,u*10*math.sin(u*math.pi*4)) for u in np.linspace(0,1,90)],.55,_WHITE)
+  for j in range(40):t=j*2.4;r=11*math.sqrt(j/40);b.ball((r*math.cos(t),y+3,r*math.sin(t)),(.2,.15,.2),_RED)
+  _spoon(b,(22,26,4),accent,a,.1);return
+ y=_plate(b,29,accent)
+ if k=='caesar_salad':
+  for j in range(5):_leaf(b,(-12+j*6,y,12),(j-2)*.3,5,33,a,5)
+  _dice(b,(0,y+6,0),12,inside,20,17,(4,3,4))
+  for j in range(9):t=j*2.4;r=19*math.sqrt(j/9);b.box((r*math.cos(t),y+8,r*math.sin(t)),(5,.3,2),_WHITE,angle=t)
+ elif k=='caprese_salad':
+  for j in range(10):
+   t=j*math.tau/10;x=19*math.cos(t);z=19*math.sin(t);_disc(b,(x,y+1,z),6.5,a if j%2==0 else inside,1.3)
+   if j%2==0:_leaf(b,(x,y+2,z),t,2.3,8,_GREEN,1)
+ elif k=='greek_salad':
+  _dice(b,(0,y+1,0),18,_RED,23,21,(5,3,4));_dice(b,(0,y+2,0),16,a,23,20,(4,2,5))
+  b.box((0,y+7,0),(20,5,17),inside,angle=.15)
+  for j in range(7):t=j*math.tau/7;b.ball((18*math.cos(t),y+5,18*math.sin(t)),(2,1.3,2.5),_DARK)
+  b.tube([(-8,y+10,-5),(6,y+10,5)],.25,_GREEN)
+ elif k=='cobb_salad':
+  for row,c in enumerate((a,_WHITE,_RED,_GOLD,accent,_GREEN)):
+   for j in range(9):b.box((-21+row*8,y+2+j%2,(-4+j)*5),(5,2,3),c,angle=(j%2-.5)*.2)
+  for x in (-12,12):_egg(b,(x,y+5,11),.7)
+ elif k=='nicoise_salad':
+  for j in range(6):t=j*math.tau/6;_leaf(b,(10*math.cos(t),y,10*math.sin(t)),t,4,18,a,3)
+  _meat(b,(0,y+4,0),(11,2,9),inside)
+  for x,z in [(-17,9),(17,-7)]:_egg(b,(x,y+3,z),.8)
+  for j in range(7):b.tube([(-17+j*2,y+2,-14),(-14+j*2,y+3,2)],.55,_GREEN)
+  _beans(b,(0,y+3,0),8,_DARK,23,20,1.4)
+ elif k=='waldorf_salad':
+  _dice(b,(0,y+2,0),24,inside,23,20,(4,3,4))
+  for j in range(14):t=j*2.4;r=20*math.sqrt(j/14);x=r*math.cos(t);z=r*math.sin(t);b.box((x,y+4,z),(4,1,1),a,angle=t)
+  for x,z in [(-12,-8),(12,10),(-3,16)]:
+   for ss in (-1,1):b.ball((x+ss*1.5,y+4,z),(2.2,1,4),accent)
+   b.tube([(x,y+5,z-3),(x,y+5,z+3)],.25,_BROWN)
+ elif k=='panzanella':
+  _dice(b,(0,y+3,0),12,a,22,20,(7,4,6));_dice(b,(0,y+3,0),10,_RED,20,19,(5,3,5))
+  for j in range(4):b.ring((-12+j*8,y+7,-6+j%2*14),4,.35,inside)
+  for j in range(5):t=j*2.4;_leaf(b,(12*math.cos(t),y+5,12*math.sin(t)),t,2,7,_GREEN,1)
+ elif k=='fattoush':
+  for j in range(7):t=j*2.4;_leaf(b,(12*math.cos(t),y+1,12*math.sin(t)),t,4,18,a,3)
+  for pos,ang in [((-14,y+8,0),.5),((11,y+6,12),-.3),((2,y+8,-13),.2)]:
+   q=_Builder(inside);q.wedge([(-8,-6),(8,-6),(0,11)],.8,inside);_place(b,q.finish(),pos,1,(.5,0,ang))
+  for x,z in [(-19,10),(14,-8)]:_disc(b,(x,y+5,z),4,_WHITE,.6);b.ring((x,y+5.5,z),4,.3,_RED)
+ elif k=='coleslaw':
+  for j in range(80):t=j*2.4;r=21*math.sqrt(j/80);x=r*math.cos(t);z=r*math.sin(t);yy=y+2+14*(1-r/22);c=a if j%4 else accent if j%3 else _GOLD;b.tube([(x-5,yy,z-2),(x,yy+1,z),(x+6,yy,z+3)],.28,c)
+ elif k=='olivier_salad':
+  b.profile([(0,y),(18,y),(18,y+12),(0,y+13)],color=inside)
+  _dice(b,(0,y+13,0),70,a,17,17,(1.6,1.2,1.6));_dice(b,(0,y+13,0),24,_GOLD,16,16,(1.5,1,1.5));_beans(b,(0,y+14,0),25,accent,16,16,.7)
+  # Exposed molded side is dotted with the same actual diced ingredients.
+  for j in range(35):t=j*2.4;yy=y+2+j%5*2;b.box((18*math.cos(t),yy,18*math.sin(t)),(1.2,1.3,1),a)
+ elif k=='gado_gado':
+  for j in range(6):b.tube([(-21+j*3,y+2,-16),(-19+j*3,y+2,12)],.7,a)
+  for j in range(8):b.box((5+j%3*7,y+3,-13+j//3*10),(5,3,6),inside,angle=j*.3)
+  for x,z in [(-7,12),(14,13)]:_egg(b,(x,y+6,z),.8)
+  b.ball((0,y+6,-2),(16,1.1,13),accent)
+ elif k=='larb_salad':
+  _dice(b,(0,y+2,0),140,a,23,21,(1.4,1.0,1.2))
+  for j in range(9):t=j*2.4;r=20*math.sqrt(j/9);_leaf(b,(r*math.cos(t),y+4,r*math.sin(t)),t,1.8,7,accent,1)
+  for x,z in [(-13,4),(8,13),(10,-11)]:b.ring((x,y+5,z),4,.3,_rgb('B57B9A'))
+ elif k=='shuba_salad':
+  poly=[(-21,-19),(21,-19),(22,13),(0,22),(-21,13)]
+  for j,c in enumerate((_DARK,_WHITE,_GOLD,a)):b.wedge(poly,4,c,y=y+2+j*4)
+  b.wedge([(x*.95,z*.95) for x,z in poly],2,a,y=y+17)
+  b.tube([(u*12*math.cos(u*math.tau*2),y+18.3,u*12*math.sin(u*math.tau*2)) for u in np.linspace(0,1,90)],.45,inside)
+ elif k=='ceviche':
+  b.ball((0,y,0),(25,.6,23),inside)
+  for j in range(20):t=j*2.4;r=21*math.sqrt(j/20);b.ball((r*math.cos(t),y+2,r*math.sin(t)),(3.5,1.5,2.5),a)
+  for j in range(7):b.ring((-16+j*5,y+5,(-1)**j*9),3.8,.25,accent)
+  _beans(b,(18,y+3,-2),7,_GOLD,5,8,1.1)
+ elif k=='sunomono':
+  for j in range(26):t=j*.45;r=3+j*.7;x=r*math.cos(t);z=r*math.sin(t);_disc(b,(x,y+1+j*.08,z),4.5,inside,.35);b.ring((x,y+1.3+j*.08,z),4.5,.25,a)
+  for j in range(24):t=j*2.4;r=17*math.sqrt(j/24);b.ball((r*math.cos(t),y+4,r*math.sin(t)),(.25,.1,.5),accent)
+ elif k=='geotjeori':
+  for j in range(5):
+   q=_Builder(a);q.blade((0,-20,0),(j-2)*.12,7,35,a,7);q.tube([(0,-18,1),(1,10,6)],.9,inside)
+   for z in range(5):q.tube([(0,-12+z*5,4),(-4, -9+z*5,4)],.3,inside)
+   _place(b,q.finish(.5),(-12+j*6,y+8+j%2*2,0),1,(0,j*.3,.12*j))
+ elif k=='palmito_salad':
+  for x,z,r in [(-11,-9,5),(10,7,6),(9,-10,4),(-12,12,4.5)]:
+   b.profile([(0,0),(r,0),(r,8),(0,8)],(x,y,z),a)
+   for rr in (r*.4,r*.7):b.ring((x,y+8.3,z),rr,.22,inside)
+  for j in range(4):b.ball((-4+j*3,y+4,15),(2,1,7),accent)
+ elif k=='salpicon_salad':
+  for j in range(70):t=j*2.4;r=22*math.sqrt(j/70);x=r*math.cos(t);z=r*math.sin(t);yy=y+2+10*(1-r/22);b.tube([(x-4,yy,z),(x,yy+2,z+2),(x+5,yy,z+1)],.38,a if j%4 else inside)
+  for j in range(8):t=j*.8;_leaf(b,(18*math.cos(t),y+4,18*math.sin(t)),t,2,9,accent,1)
+ elif k=='lyonnaise_salad':
+  for j in range(22):t=j*2.4;r=20*math.sqrt(j/22);x=r*math.cos(t);z=r*math.sin(t);b.tube([(x+2*math.sin(u*13),y+u*10,z+u*5) for u in np.linspace(0,1,25)],.35,a)
+  _dice(b,(0,y+4,0),15,accent,20,18,(2,1.5,5));b.ball((0,y+10,0),(9,3,9),_WHITE);b.ball((2,y+12,0),(4,1,4),inside);_stream(b,(3,y+12,1),(11,y+2,8),.85,inside,1)
+ elif k=='wurstsalat':
+  for j in range(45):t=j*2.4;r=22*math.sqrt(j/45);b.box((r*math.cos(t),y+2+j%4,r*math.sin(t)),(2.5,1.5,12-j%4),a,angle=t)
+  for j in range(7):b.ring((-15+j*5,y+7,(-1)**j*9),4,.28,accent)
+ elif k=='lentil_salad':
+  _beans(b,(0,y+1,0),180,a,25,23,.75);_dice(b,(0,y+2,0),22,accent,23,20,(1.3,.8,1.3));_spoon(b,(21,19,5),accent,inside,-.6);_stream(b,(19,17,5),(2,y+3,5),.3,inside,2)
+ elif k=='bhel_puri':
+  for j in range(120):t=j*2.4;r=23*math.sqrt(j/120);b.ball((r*math.cos(t),y+3+8*(1-r/24),r*math.sin(t)),(.7,.4,2),inside)
+  for j in range(35):t=j*2.4;r=19*math.sqrt(j/35);b.tube([(r*math.cos(t),y+8,r*math.sin(t)),(r*math.cos(t)+3,y+8,r*math.sin(t)+2)],.2,a)
+  _dice(b,(0,y+7,0),18,accent,21,19,(1.7,1,1.5))
+ elif k=='laphet_thoke':
+  b.ball((0,y+3,0),(10,3,10),a)
+  for j,c in enumerate((inside,accent,_WHITE,_GREEN,_GOLD)):
+   ang=j*math.tau/5;_beans(b,(18*math.cos(ang),y+2,18*math.sin(ang)),18,c,6,6,.9)
+  for j in range(10):t=j*2.4;b.blade((5*math.cos(t),y+5,5*math.sin(t)),t,1,5,_DARK,1)
+ elif k=='miang_kham':
+  for j in range(5):
+   t=j*math.tau/5;x=17*math.cos(t);z=17*math.sin(t);q=_Builder(a);q.blade((0,-9,0),0,7,19,a,5)
+   for zz in range(5):q.ball(((-1)**zz*2,zz*2-2,4),(1.5,.8,1.3),inside if zz%2 else accent)
+   _place(b,q.finish(.65),(x,y+4,z),1,(0,t,0))
+ elif k=='rujak_salad':
+  for j,c in enumerate((a,_GREEN,inside)):
+   for q in range(7):t=q*2.4+j;r=21*math.sqrt(q/7);b.box((r*math.cos(t),y+3+j*.5,r*math.sin(t)),(3.5,2,12),c,angle=t)
+  for j in range(5):_stream(b,(-16+j*8,y+6,-12),(-13+j*8,y+6,14),.6,accent,2)
+ elif k=='fennel_orange_salad':
+  for j in range(5):x=-19+j*9;z=(-1)**j*10;_disc(b,(x,y+1,z),7,a,.7)
+  for j in range(12):t=j*2.4;r=18*math.sqrt(j/12);b.tube([(r*math.cos(t)+5*math.cos(u),y+4,r*math.sin(t)+7*math.sin(u)) for u in np.linspace(-1.2,1.2,25)],.35,inside)
+  for j in range(5):b.tube([(-10+j*5,y+5,-6),(-8+j*5,y+5,6)],.15,accent)
+ elif k=='zaalouk':
+  _dice(b,(0,y+2,0),100,a,23,20,(1.6,1,1.4));_dice(b,(0,y+3,0),25,accent,20,19,(2,1,2))
+  b.ball((20,y+4,0),(7,2,17),_DARK);b.ball((20,y+6,0),(5.5,.8,14),inside);b.tube([(20,y+5,-16),(22,y+5,-24)],.8,_GREEN)
+ elif k=='yusheng_salad':
+  for j in range(7):
+   ang=j*math.tau/7;c=(a,inside,accent,_WHITE,_GREEN,_RED,_GOLD)[j]
+   for q in range(14):
+    r=7+q*.9;x=r*math.cos(ang);z=r*math.sin(ang);b.tube([(x-2,y+3,z-2),(x,y+4+q*.15,z),(x+2,y+3,z+3)],.20,c)
+  for j in range(5):b.ball((-10+j*5,y+8,0),(4,.5,7),_rgb('D693A0'))
+ elif k=='polvo_salad':
+  for j in range(5):
+   t=j*math.tau/5;x=12*math.cos(t);z=12*math.sin(t);pts=[(x+6*math.cos(u+t),y+3,z+6*math.sin(u+t)) for u in np.linspace(0,4,40)];b.tube(pts,1.8,a)
+   for q in range(8):u=q*.5;b.ring((x+6*math.cos(u+t),y+4.5,z+6*math.sin(u+t)),.65,.18,inside)
+  _dice(b,(0,y+4,0),18,accent,21,20,(1,.7,1))
+ else:
+  _beans(b,(0,y+2,0),70,a,23,21,1.7)
+  for j in range(7):b.ring((-17+j*5,y+5,(-1)**j*10),4,.3,accent)
+  _egg(b,(0,y+7,0),1.15);_stream(b,(-20,y+6,-5),(18,y+6,6),.8,inside,1)
+
+def _sandwich(b,k,p):
+ a,inside,accent=p;np=b.np
+ def bun(pos,rx,ry,rz,c,flat=False):
+  b.ball(pos,(rx,ry,rz),c)
+  if not flat:
+   for j in range(20):t=j*2.4;r=math.sqrt(j/20);b.ball((pos[0]+rx*.8*r*math.cos(t),pos[1]+ry*.87,pos[2]+rz*.8*r*math.sin(t)),(.25,.12,.6),inside)
+ def loaf(pos,rx,l,c):
+  b.ball(pos,(rx,6,l),c)
+  for j in range(5):z=pos[2]-l*.7+j*l*.35;b.tube([(pos[0]-rx*.6,pos[1]+5,z-2),(pos[0]+rx*.6,pos[1]+5,z+2)],.35,inside)
+ if k=='hamburger':
+  bun((0,-14,0),23,5,21,a,True);_meat(b,(0,-7,0),(22,4.5,20),_BROWN)
+  for j in range(5):t=j*math.tau/5;_leaf(b,(9*math.cos(t),-3,9*math.sin(t)),t,4,16,accent,1)
+  _disc(b,(0,0,0),18,_RED,1.5);bun((5,14,-5),23,8,21,a)
+ elif k=='hot_dog':
+  for ss in (-1,1):b.ball((ss*7,-4,0),(7,8,29),a)
+  b.tube([(0,0,-26),(0,3,0),(0,0,26)],4.4,inside)
+  b.tube([((-1)**j*3,7,-23+j*4) for j in range(13)],.48,accent)
+ elif k=='banh_mi':
+  loaf((-3,-8,0),13,32,a);loaf((7,8,-5),10,31,a)
+  for j in range(13):z=-25+j*4;b.tube([(-6,-1,z),(-1,3,z+3),(6,1,z+2)],1.6,_BROWN)
+  for j in range(21):z=-25+j*2.5;b.tube([(-7,3,z),(2,7,z+3),(9,4,z+1)],.35,inside if j%2 else _GOLD)
+  for j in range(7):z=-22+j*7;_leaf(b,(-6,5,z),(-1)**j*.5,2,8,accent,2)
+ elif k=='reuben_sandwich':
+  _bread(b,(0,-14,0),(36,5,31),inside,a)
+  for j in range(7):
+   z=-13+j*4.3;b.tube([(-14,-5,z),(-4,1,z+2),(4,-4,z),(15,0,z)],1.8,accent)
+  for j in range(20):x=-13+j*1.4;b.tube([(x,1,-9),(x+1,5,0),(x-1,2,10)],.22,_WHITE)
+  _bread(b,(3,10,-1),(36,5,31),inside,a)
+ elif k=='club_sandwich':
+  poly=[(-23,-21),(23,-21),(-23,22)]
+  for y,c in [(-15,inside),(-10,_GREEN),(-6,_WHITE),(-2,inside),(3,_RED),(7,accent),(11,inside)]:b.wedge(poly,2.5,c,y=y)
+  b.tube([(-8,11,-5),(-8,31,-5)],.45,_BROWN);b.ball((-8,31,-5),(1,1,1),_RED)
+ elif k=='muffuletta':
+  from decade_botanical_b04_46 import _sector
+  for y,c in [(-14,a),(-10,inside),(-6,accent),(-3,_WHITE),(0,_RED),(3,_GREEN),(7,inside),(12,a)]:_sector(b,25,3,.1,math.pi*1.75,c,(0,y,0))
+  for j in range(18):t=j*2.4;r=20*math.sqrt(j/18);b.ball((r*math.cos(t),14,r*math.sin(t)),(.25,.1,.55),inside)
+ elif k=='monte_cristo':
+  for x,z,ang in [(-9,0,-.15),(17,13,.25)]:
+   q=_Builder(a);poly=[(-15,-17),(15,-17),(-15,17)];q.wedge(poly,11,a);q.wedge([(xx*.96,zz*.96) for xx,zz in poly],3,accent,y=1)
+   for j in range(25):t=j*2.4;r=11*math.sqrt(j/25);q.ball((-3+r*math.cos(t),5.8,-3+r*math.sin(t)),(.18,.1,.18),inside)
+   _place(b,q.finish(),(x,-2,z),1,(0,0,ang))
+ elif k=='katsu_sando':
+  for yy in (-12,10):_bread(b,(0,yy,0),(39,6,31),a,a)
+  b.box((0,-1,0),(37,13,29),inside)
+  for j in range(85):t=j*2.4;z=-13+j%10*2.8;x=(j//10-4)*4;b.ball((x,5.7,z),(.5,.3,.5),_BROWN)
+  for j in range(12):b.tube([(-17+j*3,6.3,-11),(-16+j*3,7.2,12)],.18,accent)
+ elif k=='po_boy':
+  for ss in (-1,1):b.ball((ss*8,-7,0),(8,7,32),a)
+  for j in range(8):z=-25+j*7;b.tube([(5*math.cos(t),0,z+5*math.sin(t)) for t in np.linspace(-.6,4.3,35)],1.8,inside)
+  for j in range(6):_leaf(b,(-7,0,-23+j*9),-.3,2.5,10,accent,1)
+ elif k=='lobster_roll':
+  for ss in (-1,1):b.box((ss*10,-5,0),(6,14,48),a)
+  b.box((0,-11,0),(20,3,47),a)
+  for j in range(9):z=-20+j*5;b.ball(((-1)**j*3,3,z),(5,3.5,4),inside);b.ball(((-1)**j*3+1,5,z),(3,.7,2),_WHITE)
+  for j in range(8):b.tube([(-6+j*1.8,6,-14),(-5+j*1.8,6,-9)],.15,accent)
+ elif k=='doner_kebab':
+  b.wedge([(-26,-22),(26,-22),(0,26)],6,a,y=-7)
+  for j in range(18):x=-17+j%6*6;z=-15+j//6*9;b.tube([(x,-1,z),(x+2,5,z+3),(x+6,2,z+6)],1,inside)
+  for j in range(9):_leaf(b,(-18+j*4,3,-17),(-1)**j*.4,2.7,11,accent,1)
+  q=_Builder(a);q.wedge([(-26,-22),(26,-22),(0,26)],3,a);_place(b,q.finish(),(0,9,-5),1,(.23,0,0))
+ elif k=='roujiamo':
+  bun((0,-8,0),25,4,24,a,True);_dice(b,(0,-1,0),100,inside,22,19,(1.7,1.2,1.5));_dice(b,(0,2,0),20,accent,20,18,(.8,.6,.8));bun((8,10,-6),24,3.5,23,a,True)
+ elif k=='vada_pav':
+  bun((0,-15,0),21,5,20,a,True);b.ball((0,-3,0),(17,13,17),inside)
+  b.ball((0,8,0),(14,1,13),accent);bun((6,18,-4),21,6,20,a)
+  b.tube([(-18,-5,13),(-24,4,12),(-21,13,11)],.75,_GREEN)
+ elif k=='bunny_chow':
+  b.box((0,-15,0),(42,6,38),a)
+  for ss in (-1,1):b.box((ss*18,-2,0),(6,23,38),a);b.box((0,-2,ss*16),(31,23,6),a)
+  _dice(b,(0,4,0),20,inside,14,12,(5,4,4));_dice(b,(0,7,0),10,accent,14,12,(3,2,3))
+  b.box((25,-19,8),(9,7,10),inside,angle=.3)
+ elif k=='francesinha':
+  _plate(b,29,accent);b.ball((0,-10,0),(26,.6,25),accent)
+  for yy,c in [(-6,a),(-1,_BROWN),(3,_RED),(7,a),(11,_GOLD)]:b.box((0,yy,0),(31,4,28),c)
+  for ss in (-1,1):b.box((ss*15,6,0),(1,13,27),inside)
+  b.box((0,14,0),(33,1.5,30),inside);_stream(b,(-15,13,3),(-19,-8,7),1,inside,1)
+ elif k=='pambazo':
+  bun((0,-10,0),25,6,21,a,True);_dice(b,(0,-1,0),23,inside,21,18,(4,3,4));_dice(b,(0,1,0),25,_BROWN,21,17,(2,1.5,2))
+  for j in range(6):_leaf(b,(-17+j*6,3,-8),(-1)**j*.4,3,16,accent,1)
+  bun((6,15,-5),24,7,21,a)
+ elif k=='mollete':
+  loaf((0,-10,0),17,31,a);b.ball((0,-3,0),(14,1,28),_BROWN)
+  for j in range(10):z=-25+j*5;b.tube([(-11,0,z),(0,2,z+1),(12,0,z)],.75,inside)
+  _dice(b,(0,1,0),16,accent,11,25,(2,1,2))
+ elif k=='sabich':
+  b.ball((0,-9,-2),(24,5,25),a)
+  b.wedge([(-24,-24),(24,-24),(0,25)],2,a,y=10)
+  for j in range(4):b.ball((-10+j*7,0,-5),(4,2,15),accent)
+  _egg(b,(-11,5,12),1.0);_egg(b,(9,6,8),.9)
+  for j in range(6):_leaf(b,(-17+j*6,3,-12),(j-3)*.2,2.5,12,_GREEN,2)
+ elif k=='arayes':
+  for j,(x,z,ang) in enumerate([(-15,-10,-.2),(14,-8,.4),(0,16,.1)]):
+   q=_Builder(a);poly=[(-13,-12),(13,-12),(0,15)];q.wedge(poly,5,a);q.wedge([(-12,-11),(12,-11),(0,14)],2,accent,y=.5)
+   q.mesh([(-12,-1,-12.1),(12,-1,-12.1),(12,1.5,-12.1),(-12,1.5,-12.1)],[0,1,2,0,2,3],accent)
+   for xx in range(-8,10,4):q.tube([(xx,2.7,-8),(xx+3,2.7,7)],.45,_BROWN)
+   _place(b,q.finish(),(x,-5,z),1,(0,0,ang))
+ elif k=='french_dip':
+  q=_Builder(a);q.ball((0,-6,0),(10,5,30),a);q.ball((5,6,0),(8,4,29),a)
+  for j in range(10):z=-23+j*5;q.tube([(-7,0,z),(0,4,z+1),(7,1,z+3)],1.5,inside)
+  _place(b,q.finish(),(6,13,0),.85,(.5,0,-.25))
+  q=_Builder(accent);_vessel(q,15,13,-16,accent,_BROWN);_place(b,q.finish(),(-12,-13,3),1)
+ elif k=='sloppy_joe':
+  bun((0,-16,0),23,5,21,a,True);_dice(b,(0,-6,0),100,inside,21,20,(2.5,2,2))
+  for j in range(9):t=j*.7;b.ball((23*math.cos(t),-11,22*math.sin(t)),(2,3,2),inside)
+  bun((8,16,-6),23,7,21,a)
+ elif k=='fluffernutter':
+  q=_Builder(a);_bread(q,(0,0,0),(31,5,29),inside,a);q.box((0,3,0),(29,.8,27),accent);_place(b,q.finish(),(-15,-12,0),1,(0,0,-.3))
+  q=_Builder(a);_bread(q,(0,0,0),(31,5,29),inside,a);q.box((0,-3,0),(29,.8,27),_WHITE);_place(b,q.finish(),(15,17,0),1,(0,0,-.4))
+  for j in range(11):z=-12+j*2.4;_stream(b,(-5,-8,z),(5,12,z),.5,_WHITE,2*math.sin(j))
+ elif k=='ice_cream_sandwich':
+  for yy in (-9,9):
+   b.box((0,yy,0),(48,4,28),a)
+   for j in range(45):b.ball((-21+j%9*5.3,yy+2.1,-11+j//9*5.5),(.55,.2,.55),accent)
+  b.box((0,0,0),(45,14,26),inside)
+ elif k=='mitraillette':
+  loaf((0,-13,0),16,32,a)
+  for j in range(9):z=-25+j*6;_meat(b,(0,-5,z),(11,1.4,3),accent)
+  for j in range(30):x=(j%6-2.5)*4;z=(j//6-2)*7;b.box((x,1+j%3*2,z),(2,2,17-j%4),inside,angle=j*.33)
+  b.tube([((-1)**j*9,7,-24+j*4) for j in range(13)],.5,_WHITE)
+ elif k=='smorrebrod':
+  _bread(b,(0,-11,0),(44,5,31),a,_DARK)
+  for j in range(4):x=-14+j*9;b.tube([(x,-4,-10),(x+3,3,-1),(x,-2,10)],2.7,accent)
+  _egg(b,(9,5,5),.9)
+  for j in range(4):_leaf(b,(-17+j*7,3,-9),(-1)**j*.4,2,8,_GREEN,1)
+ elif k=='croque_monsieur':
+  for yy,c in [(-10,a),(-5,accent),(0,inside),(4,a)]:b.box((0,yy,0),(40,4,33),c)
+  b.box((0,7,0),(41,2,34),inside)
+  for j in range(35):t=j*2.4;r=16*math.sqrt(j/35);b.ball((r*math.cos(t),8.2,r*math.sin(t)),(.8,.15,1.3),_BROWN)
+ elif k=='welsh_rarebit':
+  _bread(b,(0,-9,0),(47,6,32),inside,_BROWN);b.ball((0,-4,0),(24,1.5,17),a)
+  for j in range(5):x=-17+j*8;_stream(b,(x,-4,14),(x+1,-14,19),.7,a,1)
+  for j in range(20):t=j*2.4;r=20*math.sqrt(j/20);b.ball((r*math.cos(t),-2.4,r*.7*math.sin(t)),(.3,.13,.5),accent)
+ elif k=='pan_bagnat':
+  bun((0,-14,0),25,5,24,a,True);b.ball((0,-7,0),(22,1,20),inside)
+  for j in range(15):t=j*2.4;r=18*math.sqrt(j/15);b.ball((r*math.cos(t),-3,r*math.sin(t)),(3,1.3,2),_BROWN)
+  for j in range(7):t=j*math.tau/7;_leaf(b,(10*math.cos(t),1,10*math.sin(t)),t,2.5,12,accent,1)
+  bun((14,16,-9),22,6,22,a)
+ elif k=='torta_de_tamal':
+  for ss in (-1,1):b.ball((ss*8,-5,0),(7,6,30),a)
+  b.box((0,2,0),(17,12,45),inside)
+  for j in range(15):z=-21+j*3;b.tube([(-8,8,z),(8,8,z)],.22,accent)
+  _stream(b,(-5,9,-18),(5,9,19),.8,_RED,1)
+ elif k=='cubano_sandwich':
+  for yy,c in [(-8,a),(-4,_BROWN),(-1,accent),(2,_WHITE),(5,a)]:b.box((0,yy,0),(21,3,61),c)
+  for j in range(8):z=-26+j*7;b.tube([(-9,6.8,z-2),(9,6.8,z+2)],.45,_BROWN)
+  for z in (-15,3,17):b.box((0,0,z),(17,.7,5),_GREEN,angle=.1)
+ else:
+  for ss in (-1,1):b.ball((ss*9,-5,0),(8,6,31),a)
+  b.wedge([(-11,-26),(11,-26),(12,23),(-10,23)],13,inside,y=1)
+  for j in range(16):t=j*2.4;r=math.sqrt(j/16);b.ball((7*r*math.cos(t),7.7,22*r*math.sin(t)),(2,.3,2),accent)
+
+def _sauce(b,k,p):
+ a,inside,accent=p;np=b.np
+ if k=='pesto_sauce':
+  y=_vessel(b,22,22,-17,accent,a)
+  for j in range(16):t=j*2.4;r=16*math.sqrt(j/16);_leaf(b,(r*math.cos(t),y+1,r*math.sin(t)),t,1.6,6,inside,1)
+  _beans(b,(0,y+2,0),15,_WHITE,17,16,.65);b.tube([(5,y+2,3),(22,31,3)],3.2,_BROWN)
+  for pos,t in [((-23,-16,7),-.7),((-17,-10,11),.3)]:_leaf(b,pos,t,4,14,_GREEN,2)
+ elif k=='hollandaise_sauce':
+  _vessel(b,23,22,-20,accent,None,True);y=_vessel(b,20,13,-4,inside,a)
+  for j in range(10):t=j*math.tau/10;b.tube([(8,y+1,2),(8+4*math.cos(t),y+10,2+4*math.sin(t)),(8,y+18,2)],.18,accent)
+  b.tube([(8,y+18,2),(19,36,2)],.8,_BROWN)
+  for j in range(4):b.box((-24+j*4,-22,12),(3,2,3),_GOLD)
+ elif k=='bechamel_sauce':
+  y=_vessel(b,23,18,-18,accent,a)
+  b.tube([(22,-13,0),(39,-5,0)],1.3,accent)
+  q=_Builder(inside);q.profile([(0,-10),(9,-10),(10,4),(6,12),(0,12)],color=inside);q.tube([(-8,7,0),(-14,12,0)],1.1,inside);_place(b,q.finish(),(19,23,0),1,(0,0,.55))
+  _stream(b,(4,32,2),(-2,y+1,3),.8,_WHITE,2)
+ elif k=='espagnole_sauce':
+  y=_vessel(b,29,9,-19,accent,a)
+  b.tube([(28,-14,0),(42,-2,0)],1,accent)
+  _dice(b,(0,y+1,0),16,inside,22,20,(4,2,4));_dice(b,(0,y+1,0),10,_GOLD,19,19,(3,1.5,3))
+  _spoon(b,(7,22,5),_BROWN,a,-.45);_stream(b,(3,19,5),(-5,y+1,4),.6,a,-2)
+ elif k=='marinara_sauce':
+  y=_vessel(b,27,12,-16,accent,a,True)
+  for j in range(22):t=j*2.4;r=21*math.sqrt(j/22);b.ball((r*math.cos(t),y+1,r*math.sin(t)),(2.5,1.3,2.4),inside)
+  for j in range(5):t=j*1.2;_leaf(b,(12*math.cos(t),y+2,12*math.sin(t)),t,2.5,9,_GREEN,1)
+  b.tube([(-9,y+1,0),(19,27,5)],1.1,_BROWN)
+  b.ball((-25,-18,18),(5,4,5),a)
+ elif k=='romesco_sauce':
+  y=_vessel(b,19,15,-19,accent,a)
+  for j in range(35):t=j*2.4;r=14*math.sqrt(j/35);b.ball((r*math.cos(t),y+1,r*math.sin(t)),(.45,.2,.5),inside)
+  # Split roasted pepper is larger than the dipping bowl.
+  b.ball((18,14,0),(9,23,5),_RED);b.ball((18,14,4),(6.5,19,1),a)
+  for j in range(12):t=j*2.4;r=math.sqrt(j/12);b.ball((18+7*r*math.cos(t),14+18*r*math.sin(t),5),(.4,.2,1),_DARK)
+  b.tube([(18,35,0),(23,40,0)],.9,_GREEN);_beans(b,(-22,-21,8),6,inside,6,8,1.3)
+ elif k=='harissa_paste':
+  y=_vessel(b,20,20,-19,_BROWN,a)
+  b.tube([(0,y+1,0),(23,30,4)],3,accent)
+  for j in range(4):
+   x=-26+j*6;pts=[(x+5*math.sin(u*3),5+26*u,3) for u in np.linspace(0,1,45)];b.tube(pts,1.2,inside if j%2 else a);b.tube([(pts[-1][0],31,3),(pts[-1][0]+2,36,3)],.5,_GREEN)
+  for j in range(15):t=j*2.4;r=14*math.sqrt(j/15);b.box((r*math.cos(t),y+1,r*math.sin(t)),(.8,.3,.9),_RED,angle=t)
+ elif k=='gochujang_paste':
+  b.profile([(0,-29),(17,-29),(23,-8),(22,14),(17,24),(17,27),(15,27),(16,20),(0,20)],color=accent)
+  b.ball((0,24,0),(15,1.5,15),a);b.tube([(u*11*math.cos(u*math.pi*3),25.7,u*11*math.sin(u*math.pi*3)) for u in np.linspace(0,1,100)],.45,inside)
+  q=_Builder(accent);q.profile([(0,-1),(23,-1),(23,2),(0,5)],color=accent);_place(b,q.finish(.7),(25,-19,12),.7,(0,0,.4))
+  for yy in (-19,-8,3):b.ring((0,yy,0),21,.3,_BROWN)
+ elif k=='salsa_verde':
+  y=_vessel(b,22,16,-8,_DARK,a)
+  for j in range(3):t=j*math.tau/3;b.tube([(15*math.cos(t),-15,15*math.sin(t)),(18*math.cos(t),-32,18*math.sin(t))],2.2,_DARK)
+  b.tube([(8,y+1,0),(25,29,0)],2.7,accent)
+  for x,z in [(-23,12),(21,15)]:
+   b.ball((x,-18,z),(5,5,5),inside)
+   for j in range(4):b.blade((x,-20,z-3),j*math.tau/4,2.6,10,accent,2)
+  _dice(b,(0,y+1,0),25,inside,16,15,(1,.5,1))
+ elif k=='chimichurri_sauce':
+  y=_vessel(b,28,8,-22,accent,inside)
+  _dice(b,(0,y+1,0),130,a,24,22,(1.5,.5,1));_dice(b,(0,y+1,0),25,_WHITE,22,20,(.8,.3,.8));_dice(b,(0,y+1,0),16,_RED,21,19,(.6,.3,.8))
+  _spoon(b,(13,22,4),accent,a,-.3);_stream(b,(11,21,4),(-2,y+1,5),.4,a,1)
+ elif k=='sauce_gribiche':
+  y=_vessel(b,21,12,-20,accent,a);_dice(b,(0,y+1,0),40,_WHITE,17,17,(1.5,.8,1.5));_dice(b,(0,y+1,0),22,_GOLD,17,16,(1,.6,1));_beans(b,(0,y+2,0),15,accent,16,16,.8)
+  q=_Builder(_WHITE);q.ball((0,0,0),(8,12,6),_WHITE);q.ball((0,0,5),(4,5,.8),_GOLD);_place(b,q.finish(),(23,13,5),1,(0,0,-.3))
+ elif k=='mayonnaise_sauce':
+  b.profile([(0,-27),(15,-27),(17,18),(15,23),(0,23)],color=a)
+  for j in range(11):t=j*math.tau/11;b.tube([(0,8,0),(5*math.cos(t),22,5*math.sin(t)),(0,33,0)],.2,accent)
+  b.tube([(0,32,0),(11,44,0)],.9,_BROWN)
+  q=_Builder(accent);q.profile([(0,-10),(7,-10),(6,9),(3,15),(0,15)],color=accent);_place(b,q.finish(),(27,25,0),.8,(0,0,.8));_stream(b,(17,30,3),(2,20,4),.28,inside,2)
+ elif k=='tahini_paste':
+  # Two grinding millstones and an emerging ribbon of sesame paste.
+  b.profile([(0,-21),(25,-21),(25,-12),(0,-12)],color=accent)
+  q=_Builder(inside);q.profile([(4,-5),(22,-5),(22,5),(4,5),(4,-5)],color=inside);q.tube([(16,5,0),(16,20,0)],1,_BROWN);_place(b,q.finish(),(0,1,0),1,(0,0,.1))
+  b.profile([(0,-12),(23,-12),(23,-9),(0,-9)],color=a)
+  _stream(b,(20,-9,3),(30,-27,10),1.5,a,1);_beans(b,(0,7,0),50,_WHITE,14,13,.35)
+ elif k=='tzatziki_sauce':
+  y=_vessel(b,25,12,-20,accent,_WHITE)
+  for j in range(30):t=j*2.4;r=20*math.sqrt(j/30);x=r*math.cos(t);z=r*math.sin(t);b.tube([(x-3,y+1,z),(x,y+2,z+2),(x+4,y+1,z+1)],.25,a)
+  # Grated cucumber curls are lifted by a fork.
+  for j in range(8):_stream(b,(14+j*.5,28,3),(1+j,y+2,4),.20,a,2*math.sin(j))
+  b.tube([(16,23,2),(30,39,2)],.65,accent)
+  for j in range(4):b.tube([(14+j*1.2,23,2),(12+j*1.2,28,2)],.2,accent)
+ elif k=='nuoc_cham':
+  y=_vessel(b,24,9,-21,accent,a)
+  _dice(b,(0,y+1,0),35,_WHITE,20,19,(.8,.3,1));_dice(b,(0,y+1,0),16,_RED,20,18,(1,.4,1))
+  _spoon(b,(17,20,3),accent,a,-.65)
+  b.profile([(0,-.5),(9,-.5),(9,.5),(0,.5)],(-22,13,4),_GREEN)
+  b.profile([(0,.7),(7.5,.7),(7.5,1),(0,1)],(-22,13,4),inside)
+ elif k=='soy_sauce':
+  b.profile([(0,-29),(22,-29),(25,-5),(23,21),(21,22),(21,17),(0,17)],color=accent)
+  b.ball((0,18,0),(21,.6,21),a)
+  for yy in (-23,-9,5,18):b.ring((0,yy,0),24,.7,_BROWN)
+  for j in range(12):t=j*math.tau/12;b.tube([(23*math.cos(t),-26,23*math.sin(t)),(25*math.cos(t),-5,25*math.sin(t)),(23*math.cos(t),19,23*math.sin(t))],.2,inside)
+  b.ball((11,32,3),(6,.8,5),_BROWN);b.ball((11,33,3),(4.5,.3,3.8),a);b.tube([(15,32,3),(32,42,3)],.8,_BROWN);_stream(b,(7,32,4),(-1,19,4),.6,a,1)
+ elif k=='teriyaki_sauce':
+  y=_vessel(b,25,8,-23,accent,a);b.tube([(24,-17,0),(40,-6,0)],1.1,accent)
+  b.box((8,27,3),(11,2,8),_BROWN);b.tube([(8,28,3),(16,42,3)],1,_BROWN);b.box((8,25.8,3),(10,.5,7),a)
+  _stream(b,(3,25,4),(-5,y+1,5),1.0,a,2)
+ elif k=='oyster_sauce':
+  y=_vessel(b,19,12,-24,accent,a)
+  for x,y0,z,ang in [(-20,8,0,-.5),(9,17,-3,.4),(25,3,4,.7)]:
+   q=_Builder(accent);q.ball((0,0,0),(8,1,13),accent);q.ball((0,1,0),(6,.5,10),_WHITE);q.ball((0,1.6,0),(3,.5,5),inside)
+   for j in range(4):q.ring((0,1.8,0),3+j*2,.18,accent)
+   _place(b,q.finish(.5),(x,y0,z),1,(0,0,ang))
+  _stream(b,(10,20,2),(0,y+1,4),.7,a,1)
+ elif k=='worcestershire_sauce':
+  b.profile([(0,-30),(11,-30),(12,5),(6,14),(4,17),(4,34),(0,34)],color=a)
+  b.profile([(0,31),(5,31),(5,36),(0,36)],color=accent)
+  b.box((0,-1,11),(18,20,.5),inside)
+  for j in range(3):b.tube([(19+j*3,-26,3),(26+j*2,-16,3),(21+j*3,-5,3)],1.1,_BROWN)
+  for j in range(3):b.ball((-23+j*6,-20,6),(2,.6,7),accent)
+ elif k=='prepared_mustard':
+  _plate(b,27,accent);b.ball((0,-4,0),(20,8,18),a)
+  for j in range(7):b.tube([(-17+j*5,3,-11),(-14+j*5,3.7,12)],.35,inside)
+  _spoon(b,(17,23,4),accent,a,-.4);_stream(b,(14,22,4),(5,3,5),1.1,a,1)
+  _beans(b,(-22,-9,13),40,_BROWN,6,6,.35)
+ elif k=='horseradish_sauce':
+  y=_vessel(b,19,11,-24,accent,a)
+  # Functional grater, a root and actual falling shreds distinguish the sauce.
+  q=_Builder(accent);q.box((0,0,0),(23,38,1.2),accent)
+  for j in range(48):q.ring(((j%6-2.5)*3.4,(j//6-3.5)*4,1),.65,.18,_WHITE,axis='z')
+  _place(b,q.finish(),(10,19,0),1,(0,0,-.4))
+  b.tube([(20,20,4),(27,35,4)],3.8,inside)
+  for j in range(18):_stream(b,(4+j%4,6,4),(-6+j%7,y+2,4),.13,inside,math.sin(j))
+ elif k=='cranberry_sauce':
+  _plate(b,28,accent)
+  # Ring-ridged set cranberry gel and a broken scooped end are intrinsic forms.
+  b.profile([(0,-8),(19,-8),(19,14),(0,14)],color=a)
+  for yy in range(-6,15,3):b.ring((0,yy,0),19.2,.35,inside)
+  for j in range(20):t=j*2.4;r=16*math.sqrt(j/20);b.ball((r*math.cos(t),14.2,r*math.sin(t)),(1.8,.6,1.5),a)
+  _spoon(b,(25,16,3),accent,a,-.3)
+ elif k=='satay_peanut_sauce':
+  y=_vessel(b,24,13,-22,accent,a)
+  _beans(b,(0,y+1,0),65,inside,19,18,.7)
+  _spoon(b,(11,24,4),_BROWN,a,-.5);_stream(b,(7,22,4),(-6,y+1,4),1.1,a,1)
+  for x,y0 in [(23,10),(28,19),(-24,7)]:
+   for ss in (-1,1):b.ball((x+ss*1.1,y0,4),(1.7,4,1.7),inside)
+   b.tube([(x,y0-3,6),(x,y0+3,6)],.25,accent)
+ elif k=='bagna_cauda':
+  y=_vessel(b,22,12,0,accent,a)
+  # A candle burner below the warm anchovy-garlic dip is the serving structure.
+  for j in range(3):t=j*math.tau/3;b.tube([(15*math.cos(t),-6,15*math.sin(t)),(18*math.cos(t),-27,18*math.sin(t))],1.1,accent)
+  b.profile([(0,-29),(5,-29),(5,-23),(0,-23)],color=inside);b.blade((0,-23,0),0,2,8,_GOLD,1)
+  _dice(b,(0,y+1,0),25,inside,17,16,(1.1,.6,1.8));b.tube([(-15,y+2,0),(-9,y+3,4),(-2,y+2,2)],.6,_BROWN)
+ elif k=='beurre_blanc_sauce':
+  y=_vessel(b,24,10,-22,accent,a)
+  b.tube([(23,-17,0),(40,-7,0)],1,accent)
+  for pos in [(-9,y+2,1),(3,y+2,-8),(12,y+2,7)]:b.box(pos,(5,3,5),inside)
+  b.box((14,28,3),(12,2,9),accent);b.tube([(14,29,3),(28,43,3)],.8,_BROWN)
+  b.box((13,25,3),(5,5,5),inside);b.box((8,12,3),(4,4,4),inside)
+ elif k=='caramel_sauce':
+  y=_vessel(b,25,9,-23,accent,a)
+  b.tube([(24,-18,0),(39,-9,0)],1.2,accent)
+  _spoon(b,(12,28,3),_BROWN,a,-.4);_stream(b,(7,25,4),(-5,y+1,4),.7,a,2)
+  for j in range(6):b.box((-25+j*3,-24,17),(2.6,2.6,2.6),_WHITE,angle=j*.1)
+  for j in range(5):_stream(b,(4+j*1.2,24,4),(2+j*2,y+1,4),.10,inside,2)
+ elif k=='chocolate_sauce':
+  y=_vessel(b,23,11,-22,accent,a)
+  b.box((11,26,3),(12,2,10),_BROWN);b.box((11,24.9,3),(11,.8,9),a);b.tube([(11,27,3),(22,43,3)],.9,_BROWN)
+  for j in range(4):_stream(b,(7+j*2,24,5),(-6+j*3,y+1,5),.7,a,1)
+  for j in range(6):b.box((-25+j%2*7,2+j//2*7,3),(6,6,3),a);b.box((-25+j%2*7,2+j//2*7,5),(4,4,.2),inside)
+ elif k=='creme_anglaise_sauce':
+  y=_vessel(b,20,10,-24,accent,a)
+  # Oversized wooden tasting spoon visibly carries a thin custard coating.
+  q=_Builder(_BROWN);q.ball((0,0,0),(8,1,13),_BROWN);q.ball((0,1,0),(7,.35,11),inside)
+  q.tube([(-5,1.5,-7),(0,1.5,0),(5,1.5,7)],.45,_BROWN);q.tube([(0,0,-11),(0,0,-34)],.9,_BROWN)
+  _place(b,q.finish(.8),(8,22,4),1,(0,0,-.35));_stream(b,(9,13,7),(1,y+1,4),.35,a,1)
+ elif k=='rouille_sauce':
+  y=_vessel(b,21,15,-20,accent,a)
+  b.tube([(3,y+1,2),(22,31,4)],2.8,_BROWN)
+  for j in range(6):t=j*2.4;r=13*math.sqrt(j/6);b.ball((r*math.cos(t),y+1,r*math.sin(t)),(1,.5,1),inside)
+  b.box((-25,12,2),(11,17,7),_BROWN,angle=-.3);b.box((-25,12,6),(9,15,.5),inside,angle=-.3)
+  for j in range(3):b.ball((21+j*3,-20,12),(1.5,2.8,1.5),_WHITE)
+ elif k=='skordalia':
+  _plate(b,29,accent);b.ball((0,-5,0),(24,6,21),a)
+  for j in range(9):t=-1.2+j*.3;b.tube([(u*21*math.sin(t),.8,u*19*math.cos(t)-9) for u in np.linspace(0,1,30)],.32,inside)
+  b.ball((23,10,1),(7,9,5),_BROWN);b.ball((23,10,5),(5.5,7,.7),inside)
+  b.tube([(-15,2,0),(20,28,4)],1,_BROWN)
+ elif k=='maple_syrup':
+  y=_vessel(b,29,8,-21,accent,a,True,True)
+  for j in range(4):b.tube([(-25,y+1,-13+j*8),(25,y+1,-13+j*8)],.18,inside)
+  q=_Builder(accent);q.profile([(0,-10),(10,-10),(14,11),(12,14),(0,14)],color=accent);q.tube([(-12,9,0),(-7,25,0),(8,25,0),(12,9,0)],.6,_BROWN);_place(b,q.finish(),(14,22,0),1,(0,0,.5))
+  _stream(b,(2,29,3),(-8,y+1,4),.85,a,2)
+ else:
+  y=_vessel(b,21,8,-23,accent,a)
+  _spoon(b,(13,25,3),_BROWN,a,-.3);_stream(b,(9,23,4),(-3,y+1,5),.38,a,1)
+  q=_Builder(inside);q.profile([(0,-16),(7,-16),(7,3),(3,10),(2.5,23),(0,23)],color=inside);q.profile([(0,21),(3,21),(3,25),(0,25)],color=a);_place(b,q.finish(),(-23,11,-3),.9,(0,0,-.2))
+
+
+def geometry(spec,color,base_parts=None):
+ """Raw registry API and visual-owner API both return the complete authored scene."""
+ k=spec.key
+ if k not in SUBJECTS:raise KeyError(k)
+ b=_Builder(_p(k)[0]);p=_p(k)
+ if k in _GROUPS['botanical_b05_soups']:_soup(b,k,p)
+ elif k in _GROUPS['botanical_b05_salads']:_salad(b,k,p)
+ elif k in _GROUPS['botanical_b05_sandwiches']:_sandwich(b,k,p)
+ else:_sauce(b,k,p)
+ # All flat finished foods deliberately face the common orbit camera.
+ tilt=.63 if k in _GROUPS['botanical_b05_salads'] else .50 if k in _GROUPS['botanical_b05_soups'] else .48 if k in _GROUPS['botanical_b05_sandwiches'] else .43
+ parts=b.finish(tilt);np=b.np;xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
+ for (v,ix),c,m,r in parts:
+  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
+ return out
--- before/src/decade_botanical_b06_46.py
+++ after/src/decade_botanical_b06_46.py
@@ -0,0 +1,801 @@
+"""b06: distinct finished preparations. CPU-authored; actual GPU review belongs to producer.
+No dates, registry writes, or live group publication. Each row is one canonical food.
+"""
+import math
+from types import MappingProxyType
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+import decade_botanical_b05_46 as h
+_MEAT='''
+beef_wellington|비프 웰링턴|B78338|D57B75|4D7E88|금빛 격자 페이스트리를 자른 단면의 붉은 쇠고기와 짙은 버섯층
+crown_roast|크라운 로스트|91505F|E2CFAB|687C94|원형으로 세운 갈비뼈 왕관과 중앙의 빈 공간
+porchetta|포르케타|C68A45|DFBF88|5D8C6A|둥근 바삭한 껍질과 허브가 말린 돼지고기 나선 단면
+meatloaf|미트로프|A83C59|C99B6F|527A8B|붉은 글레이즈의 큰 직육면체 다진 고기와 떨어진 한 조각
+rouladen|룰라덴|89503E|C6A07A|738E52|얇은 고기에 피클과 베이컨이 말린 세 개의 작은 롤 단면
+schnitzel|슈니첼|D2A24B|E8C983|698991|가장자리가 물결치는 넓고 얇은 튀김 커틀릿
+cordon_bleu|코르동 블뢰|B78338|E6C451|A95F75|절개된 두꺼운 커틀릿에서 햄과 치즈가 겹쳐 흘러나오는 단면
+osso_buco|오소부코|956071|D8B67F|548E6D|가운데 커다란 골수 원형이 드러난 정강이 고기 두 덩어리
+haggis|해기스|576153|B6A06B|5D8C86|부풀어 오른 주머니의 열린 부분에서 거친 곡물 내장 소가 쏟아지는 모양
+steak_tartare|스테이크 타르타르|BC4B59|E7B742|60967B|거칠게 다진 붉은 고기 원통 위 움푹한 홈과 큰 노른자
+carpaccio|카르파초|C75D72|E0B5A0|44876C|겹친 얇고 넓은 붉은 쇠고기 편과 흰 지방 줄무늬
+bulgogi|불고기|A76A43|CBA367|589774|얇은 고기 편이 불룩하게 접혀 석쇠 위에 쌓인 구도
+galbi|갈비구이|80394E|D3B58C|779956|뼈 두 줄 사이 펼쳐진 갈비살의 깊은 사선 칼집
+bossam|보쌈|D1AC8A|EEE0BD|478A5C|층이 선명한 삶은 삼겹살 편과 한 장 크게 펼친 쌈 잎
+jokbal|족발|92513A|CEAA7C|4C8493|윤기 있는 통족과 잘린 편의 껍질 및 힘줄 단면
+lechon|레촌|B5773D|E4C287|588B82|네 다리와 코가 드러난 통구이 돼지의 긴 실루엣
+smoked_brisket|훈연 브리스킷|353E53|A97460|818F62|검고 두꺼운 바크와 붉은 훈연 띠가 있는 긴 고기 슬래브
+kofta|코프타|A18A45|C9AC76|559474|길쭉한 다진 고기를 평평한 금속 꼬치에 눌러 감싼 구조
+steak_frites|스테이크 프리트|A65F47|E4BD55|5C879A|격자 구이 자국이 있는 두꺼운 스테이크와 키 큰 감자튀김 다발
+pate_en_croute|파테 앙 크루트|B69051|D3AE95|8F5674|단단한 파이 외벽 안 다진 고기와 지방 덩어리가 박힌 네모 단면
+meat_terrine|미트 테린|9E6578|DDBFA0|5C9A88|다양한 고기 입방이 반투명 젤 안에 눌린 직사각 층 단면
+khorkhog|허르헉|9C7556|C5AD7C|677F85|검은 뜨거운 돌 사이 양고기와 뿌리채소를 함께 익힌 금속 통
+pachamanca|파차만카|AD7352|DBC08A|688C5F|흙가마의 검은 돌과 넓게 들린 잎 아래 구운 고기 덩어리
+bobotie|보보티|CBAC59|EAD59D|9B6652|노란 달걀 커스터드 막 아래 다진 고기 층이 드러난 구운 캐서롤
+moussaka|무사카|9D7453|E9D7B3|795778|가지 껍질과 고기층 위 두꺼운 흰 베샤멜의 높은 사각 조각
+shepherds_pie|셰퍼드 파이|A67B51|E5CA85|649274|물결무늬 감자 매시 지붕을 잘라 고기와 채소를 드러낸 파이
+pigs_in_blankets|베이컨 소시지 말이|B46757|DAB38D|678D71|작은 구운 소시지를 베이컨 지방 띠가 비스듬히 감싸는 여섯 개의 말이
+kokorec|코코레치|B57848|D7B58D|598487|긴 꼬챙이에 장이 촘촘히 감긴 원통과 잘린 동심원 단면
+liver_onions|간과 양파 볶음|654964|C89C79|678D93|큰 두 갈래 간 조각 위 두꺼운 반투명 양파 고리
+sweetbreads|스위트브레드 구이|BA9672|E1C5A1|7C935D|여러 엽으로 갈라진 둥근 흉선 조각과 구운 표면
+beef_tongue|삶은 우설|C28B90|E1BBB2|568C82|뒤쪽이 두껍고 앞이 가늘어진 혀와 길이 방향의 얇은 편
+'''
+_POULTRY='''
+roast_chicken|로스트 치킨|C68B3D|E6C68B|72955A|둥근 가슴과 묶은 두 다리 및 접힌 날개가 있는 통닭
+peking_duck|베이징덕|A34F32|E3B67A|588C8E|목과 부리가 긴 매달린 구운 오리와 얇게 썬 껍질 편
+confit_duck|오리 콩피|AA713C|DABD85|739356|한 개의 큰 오리 다리와 바삭한 갈색 껍질 및 밝은 뼈 끝
+chicken_tandoori|탄두리 치킨|D85B36|E1A469|698C94|크게 펼친 반 마리 닭의 붉은 양념 표면과 검은 숯 자국
+fried_chicken|프라이드 치킨|D1A349|E9C879|7D658D|모양이 다른 세 조각 닭튀김의 굵고 불규칙한 튀김옷
+chicken_lollipop|치킨 롤리팝|BF653B|E5B47B|66958B|긴 노출 뼈 끝에 고기가 한쪽으로 모인 세 닭봉
+beggars_chicken|거지닭|9D6A4C|D7BA83|598462|깨진 흙 껍질과 크게 벗긴 연잎 안에 들어 있는 통닭
+ turducken|터더킨|AA794B|E3C69A|A16378|여러 겹 새 고기가 동심원으로 겹친 큰 구이 단면
+ yakitori|야키토리|A47242|DDBD7B|5D966B|고기와 대파가 번갈아 꿰어진 세 개의 나무 꼬치
+ chicken_feet|닭발 요리|B34645|D7A46F|5C8B8C|구부러진 세 발가락이 읽히는 양념 닭발 세 개
+ poularde_en_vessie|폴라르드 앙 베시|D1B79B|F0E1BE|79769A|커다란 팽팽한 반투명 주머니 속 통닭과 묶인 윗부분
+ shakshuka|샥슈카|C74437|F0DDBA|4D9568|걸쭉한 토마토와 피망 소스의 홈에 박힌 세 달걀
+ eggs_benedict|에그 베네딕트|D1AC62|E5C966|8F5969|작은 빵과 햄 위 높이 쌓인 수란에 흐르는 홀랜다이즈
+ scotch_egg|스카치 에그|B88B49|E7CFA0|718D6A|튀긴 고기 껍질을 자른 구형 단면 안 온전한 흰자와 노른자
+ deviled_egg|데빌드 에그|E8DCC3|DEB744|9A5D79|반으로 자른 흰자배 안에 크게 짠 노란 소용돌이
+ tamagoyaki|다마고야키|D8B64C|EBD88F|698E91|여러 겹 달걀 시트가 말린 긴 사각 막대와 나선 단면
+ chawanmushi|차완무시|E1C991|F0E2BF|6A8E71|작은 뚜껑 잔 속 매끈한 달걀찜과 버섯 및 새우
+ frittata|프리타타|CFAB49|E3CF8D|55956A|두꺼운 원반 달걀구이에서 잘려 나온 삼각 조각과 채소 단면
+ savory_souffle|세이보리 수플레|C8A265|E8D2A1|81749A|골이 있는 작은 라메킨 위 높이 부푼 갈라진 달걀 반죽
+ huevos_rancheros|우에보스 란체로스|C24E3D|E5C47A|4A966A|큰 토르티야 위 붉은 소스와 달걀 및 검은 콩 구역
+ cilbir|츨브르|EEE1C5|D56F37|609889|흰 요구르트 골짜기에 수란 두 개와 붉은 버터의 넓은 띠
+ egg_foo_young|에그 푸영|B89046|E1C67D|649671|콩나물이 뻗은 두꺼운 달걀 패티 세 개와 갈색 그레이비
+ egg_curry|달걀 커리|C17936|EADAB4|4E9673|큰 삶은 달걀의 흰 반쪽을 감싼 되직한 향신료 소스
+ century_egg|피단|594638|B49152|4F8A88|반투명 짙은 갈색 흰자와 회녹색 노른자의 쐐기 단면
+ salted_duck_egg|소금절임 오리알|E3DFCB|D77932|738E8A|둥근 흰자 반구와 기름기 있는 선명한 주황 노른자
+ cloud_egg|클라우드 에그|EAE3CF|E7BA3D|8C708E|부풀고 구불구불한 흰자 둥지 중앙의 둥근 노른자
+ egg_in_a_hole|에그 인 어 홀|BC985D|ECE0BA|D9B348|사각 빵에 뚫린 큰 둥근 구멍 안 달걀과 떨어진 빵 원반
+ egg_bhurji|에그 부르지|D1AE42|E5CA80|4D9874|큼직한 노란 스크램블 덩어리와 붉은 토마토 및 초록 고추
+ tortang_talong|토르탕 탈롱|B88E43|DDC77E|785783|긴 가지 꼭지에서 펼쳐진 부채 모양의 달걀옷
+ khai_yat_sai|카이 얏 사이|D4B451|E7D39B|5A9A76|네 모서리를 접은 달걀 꾸러미 중앙에서 보이는 고기 채소 소
+ cha_trung_hap|짜 쯩 합|D0AD5D|E2C99B|788D67|노란 표면 아래 고기와 검은 목이버섯이 보이는 찐 달걀 로프
+ jellied_egg|달걀 아스픽|91AAA0|EEE1BE|6D9994|투명한 원통 젤 안 온전한 삶은 달걀과 허브가 보이는 단면
+'''
+_SEAFOOD='''
+fish_and_chips|피시 앤 칩스|CCA04B|E6CC8E|648F9B|큰 타원 생선 튀김의 벌어진 흰 살과 굵은 감자튀김
+fish_en_papillote|피시 앙 파피요트|D4BE98|F0E1BA|758E69|양끝을 꼬아 열린 종이 안 분홍 생선 필레와 감귤 원반
+stuffed_squid|속을 채운 오징어|D9B4A0|C99476|8C6894|속이 꽉 찬 길쭉한 오징어 몸체와 잘라낸 원형 단면
+calamari|칼라마리|CAA35D|E8D3A4|6D8E8B|모양과 기울기가 다른 굵은 오징어 튀김 고리 더미
+lobster_thermidor|로브스터 테르미도르|B94E44|E8CA86|59967D|길게 갈라진 붉은 랍스터 껍질 두 판 안의 구운 크림 살
+ oysters_rockefeller|오이스터 록펠러|829278|D9CB9C|4F8961|길쭉한 굴 껍질 세 개 안 초록 시금치와 구운 빵가루
+ escargot|에스카르고|8C755B|E1C775|4E956E|큰 나선 달팽이 껍질 안 녹색 허브 버터가 드러난 모습
+ fish_pie|피시 파이|D0AD6F|E4D2AB|8B6E91|흰 생선 살과 완두콩 위 물결 감자 매시를 덮은 오븐 접시
+ brandade|브랑다드|D5CEAC|EEE2C0|61958D|섬유질 생선 살이 섞인 흰 퓌레를 높게 떠낸 넓은 주걱
+ gravlax|그라브락스|D98770|EBC2A0|4A8E68|초록 딜 껍질을 가진 큰 연어 필레와 얇게 펼친 주황 살 편
+ rollmops|롤몹스|809DAB|D9CDB8|629780|피클 심을 감싼 은빛 청어 세 롤을 꼬치가 고정한 모양
+ kippers|키퍼|AA7E49|D8BB86|638C97|나비처럼 활짝 펴진 훈제 청어와 가운데 척추 골
+ bottarga|보타르가|CF8C3E|E9BE73|738D83|두 개가 붙은 납작한 어란 주머니와 얇은 주황 슬라이스
+ kamaboko|가마보코|E5D8C4|E9B5B4|72988B|작은 나무판 위 반원 기둥의 매끈한 흰 생선묵과 잘린 편
+ gefilte_fish|게필테 피시|C8B699|E8D9B9|729366|매끈하지 않은 큰 타원 생선 완자와 주황 당근 원반
+ fish_amok|피시 아목|D5B45B|E8D394|57966D|네 모서리를 세운 바나나잎 잔 속의 노란 생선 커스터드
+ otak_otak|오탁오탁|B17950|DAB77A|4D8464|길쭉하게 접은 그을린 잎을 열어 보인 얇은 생선 페이스트
+ pulpo_gallega|풀포 아 가예가|B7728F|E3BBC3|AD623B|도톰한 문어 팔 단면들의 흡반과 붉은 파프리카 가루
+ bacalhau_bras|바칼라우 아 브라스|D4B458|E8D290|6C926F|가느다란 감자와 흰 대구 섬유가 달걀에 엉긴 더미
+ sashimi|사시미|D57781|EDC4B4|4A8D78|결과 두께가 읽히는 넓은 날생선 편이 계단처럼 선 배열
+ tempura|덴푸라|D6BB76|EEE0AC|849B73|굽은 새우와 긴 채소가 바삭한 노란 튀김옷 속에 큰 부채로 펼침
+ takoyaki|다코야키|B98445|DBB67A|648E83|둥근 구이 여섯 알 위 소스와 마요네즈 및 얇은 가쓰오 조각
+ ankimo|안키모|D6A38C|E8CAB0|7C6D9A|둥근 아귀 간 롤의 잘린 두꺼운 편과 매끈한 주황 단면
+ shirako|시라코|E6D3D4|F0E8D7|7E9A8C|가늘게 굽고 접힌 흰 이리의 복잡한 주름 덩어리
+ crab_cake|크랩 케이크|B79859|E3CF9D|679983|넓고 납작한 구운 게살 패티가 갈라져 흰 섬유가 드러남
+ lowcountry_boil|로컨트리 보일|B44F3E|E3B447|6B8F78|신문 위 커다란 새우와 옥수수 및 감자와 소시지를 쏟은 식사
+ clambake|클램베이크|9E8B6A|E5D3A4|507F6F|검은 돌과 해초 위 조개와 옥수수를 덮었다 벗긴 천
+ fish_escabeche|피시 에스카베체|A38655|DFBD83|728F98|튀긴 생선 필레와 식초에 절인 큰 양파 및 당근의 굵은 띠
+ chikuwa|지쿠와|B79057|E6DCC3|658E88|속이 뚫린 긴 구운 생선묵 원통과 갈색 띠
+ hanpen|한펜|EEE5D2|DCDAC8|7A9FA3|기포가 있는 부드러운 흰 사각 생선묵을 찢은 폭신한 단면
+ fish_coulibiac|쿨리비아크|B98842|E8C795|C67C83|긴 구운 파이 단면 안 생선과 달걀 및 곡물이 여러 층으로 쌓임
+ braised_sea_cucumber|해삼 조림|5D443B|BD8D5B|58966A|굵은 돌기가 있는 윤기 나는 해삼 두 개와 길고 큰 대파
+'''
+_PRESERVED='''
+kimchi|배추김치|C84A34|E6B976|538C64|길게 펼친 붉은 배춧잎과 반 포기가 발효 옹기 가장자리에 걸친 모양
+sauerkraut|사우어크라우트|C8C48F|EBDFB5|7B99A0|긴 연노랑 양배추 실이 눌린 발효 통과 누름돌
+umeboshi|우메보시|B84857|E19188|6F8E7B|주름진 붉은 매실이 대나무 채반에서 마르는 장면
+ takuan|다쿠안|DFBF45|EBD57E|678F9A|겨에 묻힌 긴 노란 무와 두꺼운 반달 단면
+ torshi|토르시|B89B66|DCCB9B|5D8D84|유리병 안 큰 콜리플라워와 당근 및 오이가 층을 이룬 절임
+ preserved_lemon|소금절임 레몬|D4B137|E8D58C|668E99|깊게 네 갈래 칼집 난 레몬에 흰 소금이 박힌 항아리
+ pickled_walnut|호두 피클|50423B|A19A72|648E83|잘린 검은 연호두의 부드러운 속과 긴 절임 병
+ natto|낫토|B79451|DFC38B|729C75|큰 콩을 들어 올릴 때 가느다란 흰 실이 이어지는 발효 콩
+ tempeh|템페|DCD4AE|B69E69|68998E|흰 균사체 안 온전한 콩 알이 붙어 있는 큰 납작한 벽돌
+ fermented_tofu|발효 두부|B9604C|E1C8A2|7C7397|붉은 발효액에서 건진 작은 두부 입방의 크림 단면
+ tapai|타파이|DFD3B3|EFE5CC|6E9C7E|발효한 카사바 긴 토막이 잎 위에 부드럽게 갈라진 장면
+ kenkey|켄키|C3B388|E5D5B1|7A9170|옥수수 껍질을 벗긴 원뿔 발효 반죽의 큰 단면
+ gari|가리|D2C48E|EEE2BA|858C9C|납작한 채와 볶은 카사바의 굵은 건조 알갱이 더미
+ chikwangue|치콴게|B5BE95|DBDDC0|4F8C6A|긴 잎에 단단히 묶은 발효 카사바 원통의 풀린 한쪽
+ poi|포이|A27B9A|CFB5C8|6C969A|보라빛 타로 발효 퓌레의 넓고 두꺼운 주걱 자국
+ surstromming|수르스트뢰밍|A29B88|D8C6A4|738E96|열린 낮은 원형 깡통 안 발효한 은빛 생선이 층을 이룸
+ hakarl|하우카르틀|C6B596|E8DBBE|728E91|작은 흰 발효 상어육 입방과 거칠고 짙은 껍질이 달린 긴 원육
+ shiokara|시오카라|A66F68|D9AAA1|698F91|작은 열린 병에서 들어 올린 발효 오징어의 짙은 분홍 띠
+ pemmican|페미컨|745245|BC8A6C|6E8F84|마른 고기와 붉은 열매 조각이 지방에 굳은 벽돌과 부순 단면
+ meat_jerky|육포|854C37|C1895C|6B8997|섬유가 길게 찢어진 얇은 마른 고기 띠가 건조대에 걸림
+ salami|살라미|A65763|E7CAB2|648D82|흰 곰팡이 껍질 안 선명한 지방 입방이 박힌 긴 발효 소시지
+ prosciutto|프로슈토|BD7680|E8C6AC|668F86|굽은 발굽이 달린 커다란 건조 햄과 투명하게 얇은 살 편
+ bacon|베이컨|BA6B64|E7C4A6|749097|넓고 구불구불한 훈연 삼겹살 띠의 붉고 흰 지방층
+ canned_meat|통조림 햄|BB8794|E2B5BE|638A91|열린 사각 깡통에서 빠져나온 모서리 둥근 분홍 고기 블록
+ corned_beef|콘비프|AD737C|DBB1AC|7A936E|굵은 결의 소금절임 삶은 쇠고기와 잘린 붉은 고기 편
+ blood_sausage|블러드 소시지|49333E|A37A65|729788|거의 검은 피 소시지 곡선과 곡물이 박힌 원형 단면
+ mortadella|모르타델라|D4909B|EBCDB7|6C956D|매우 굵은 분홍 익힌 소시지에 커다란 흰 지방과 초록 피스타치오
+ rillettes|리예트|AD8C78|E0C5A5|7A6C94|작은 도기 안 굵게 찢긴 보존 고기와 두꺼운 흰 지방 봉인막
+ potted_shrimps|버터 보존 새우|D39A7F|E9CD82|6D9298|작은 투명 잔 안 분홍 새우가 노란 버터 층에 잠겨 있는 모양
+ katsuobushi|가쓰오부시|704C3E|C29972|6F9590|딱딱한 검은 생선 덩어리를 대패로 밀어 얇은 부스러기가 나옴
+ stockfish|스톡피시|B9AF8D|DED4B4|79979B|나무 건조대에 매단 길고 딱딱한 말린 생선의 벌어진 몸체
+ fruit_leather|과일 가죽|B65764|D48E72|6A9182|얇게 말린 과일 퓌레 시트를 벗겨 길게 말아 올린 모양
+'''
+TABLES=[('botanical_b06_meat','육류와 내장의 완성요리',_MEAT),('botanical_b06_poultry_eggs','가금류와 알의 요리',_POULTRY),('botanical_b06_seafood','해산물의 조리 구조',_SEAFOOD),('botanical_b06_preserved','발효와 저장의 식탁',_PRESERVED)]
+GROUPS={};DATA={};THEMES={}
+for gid,title,table in TABLES:
+ rows=[line.strip().split('|') for line in table.strip().splitlines()];GROUPS[gid]=[r[0] for r in rows]
+ for k,n,a,i,c,note in rows:DATA[k]=(n,a,i,c,note);THEMES[k]=title
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_b06_'+k,'#'+a,1,1,30,30,note) for k,(n,a,i,c,note) in DATA.items()})
+COLORS=MappingProxyType({k:'#'+v[1] for k,v in DATA.items()});SUBJECT_THEMES=MappingProxyType(THEMES);EVENT_KINDS=MappingProxyType({})
+def C(hx):return h._rgb(hx)
+W=C('F0DDB5');D=C('49313C');G=C('4F945E');R=C('C64F42');Y=C('E5B945');WOOD=C('A67E53')
+def place(b,q,pos=(0,0,0),rot=(0,0,0),scale=1):b.parts+=_copy_pose(q.finish(),rot,(scale,scale,scale),pos)
+def board(b,c=WOOD,size=(54,2,36)):b.box((0,-19,0),size,c)
+def disc(b,p,r,c,thick=1):h._disc(b,p,r,c,thick)
+def leaf(b,p,w=7,l=25,ang=0,c=G):h._leaf(b,p,ang,w,l,c,5)
+def plate(b,c,r=25):return h._plate(b,r,c)
+def bowl(b,c,fill,r=21,d=13,y=-14):return h._vessel(b,r,d,y,c,fill)
+def eggs(b,p,scale=1):h._egg(b,p,scale)
+def beans(b,p,n,c=W,rx=16,rz=10,size=1.5):h._beans(b,p,n,c,rx,rz,size)
+def dice(b,p,n,c,rx=15,rz=10,size=(3,3,3)):h._dice(b,p,n,c,rx,rz,size)
+def texture(b,p,sc,c,n=45):
+ for j in range(n):
+  t=j*2.4;u=(j+.5)/n;y=1-2*u;r=math.sqrt(max(0,1-y*y));b.ball((p[0]+sc[0]*r*math.cos(t),p[1]+sc[1]*y,p[2]+sc[2]*r*math.sin(t)),(.7,.7,.7),c)
+def scored(b,p,size,c,stroke=D,n=5):
+ b.ball(p,size,c)
+ for j in range(n):
+  x=p[0]+(j-(n-1)/2)*size[0]*1.3/n;b.tube([(x-size[0]*.18,p[1]+size[1]*.85,p[2]-size[2]*.65),(x+size[0]*.18,p[1]+size[1],p[2]+size[2]*.65)],.45,stroke)
+def cutroll(b,p,rad,length,outer,inner,axis='z'):
+ q=_Builder(outer);q.profile([(0,-length/2),(rad,-length/2),(rad,length/2),(0,length/2)],color=outer);disc(q,(0,length/2+.1,0),rad*.82,inner,.5);place(b,q,p,(math.pi/2,0,0) if axis=='z' else (0,0,0))
+def spiral(b,p,r,c,thick=.6,turns=2):
+ b.tube([(p[0]+r*t*math.cos(t*math.tau*turns),p[1],p[2]+r*t*math.sin(t*math.tau*turns)) for t in np.linspace(.05,1,100)],thick,c)
+def skin(b,p,size,a,i):
+ b.ball(p,size,a);b.ball((p[0],p[1]+size[1]*.35,p[2]+size[2]*.75),(size[0]*.8,size[1]*.8,size[2]*.3),i)
+def bird(b,p,a,i,scale=1,flat=False):
+ q=_Builder(a);q.ball((0,0,0),(12,7 if flat else 10,17),a)
+ for side in (-1,1):
+  q.ball((side*11,-2,10),(6,4,9),a);q.tube([(side*13,-2,13),(side*8,-1,23)],2.4,i);q.ball((side*12,0,-4),(4,3,9),a)
+ q.tube([(-8,0,22),(8,0,22)],.7,W);place(b,q,p,scale=scale)
+def grains(b,p,n,c,rx=16,rz=10):
+ for j in range(n):
+  t=j*2.4;f=math.sqrt((j+.5)/n);b.ball((p[0]+rx*f*math.cos(t),p[1]+(j%3)*.4,p[2]+rz*f*math.sin(t)),(.6,.45,1.4),c)
+def fish(b,p,a,i,sc=1,open=False):
+ q=_Builder(a);q.ball((0,0,0),(6 if not open else 11,2,22),a);q.wedge([(-7,-22),(7,-22),(0,-13)],1.4,a)
+ if open:
+  for side in (-1,1):q.ball((side*5,1,0),(4.5,1.3,18),i)
+ else:q.ball((0,1.5,16),(4,2,6),a);q.ball((2.5,2.5,18),(1,.4,1),D)
+ q.tube([(0,2,-17),(0,2,16)],.6,W)
+ for j in range(8):q.tube([(-4,2,-13+j*4),(4,2,-11+j*4)],.35,W)
+ place(b,q,p,scale=sc)
+def prawn(b,p,c,sc=1):
+ q=_Builder(c);pts=[(8*math.cos(t),0,8*math.sin(t)) for t in np.linspace(.1,4.8,45)];q.tube(pts,2.3,c)
+ for j in range(7):t=.3+j*.6;q.tube([(7*math.cos(t),2,7*math.sin(t)),(9*math.cos(t),2,9*math.sin(t))],.3,W)
+ q.wedge([(-5,-8),(-1,-8),(-7,-12)],1,c);place(b,q,p,scale=sc)
+def shell(b,p,outer,inside,scale=1,tilt=.2):
+ q=_Builder(outer);q.ball((0,0,0),(8,1.5,13),outer);q.ball((0,1.5,0),(6.5,.6,11),inside)
+ for j in range(5):q.tube([(-5+j*2.5,1,-10),(-7+j*3.5,1,9)],.25,W)
+ place(b,q,p,(tilt,0,0),scale)
+def _meat(b,k,a,i,c):
+ if k=='beef_wellington':
+  cutroll(b,(0,-4,0),15,32,a,D);q=_Builder(a);disc(q,(0,0,0),12,D,1);disc(q,(0,1,0),10,i,1);place(b,q,(0,-4,17),(math.pi/2,0,0))
+  for j in range(7):b.tube([(-11,7,-13+j*4),(0,12,-9+j*4),(11,7,-5+j*4)],.7,W)
+  cutroll(b,(19,-9,16),13,5,a,i)
+ elif k=='crown_roast':
+  for j in range(11):
+   t=j*math.tau/11;x=17*math.cos(t);z=17*math.sin(t);b.ball((x,-9,z),(5,7,5),a);b.tube([(x,-4,z),(x*1.2,15,z*1.2)],1.4,W);b.ball((x*1.2,15,z*1.2),(2,1.8,2),W)
+  b.ring((0,-8,0),17,.7,D)
+ elif k=='porchetta':
+  cutroll(b,(-3,-4,-1),16,29,a,i);q=_Builder(i);disc(q,(0,0,0),14,i,.8);spiral(q,(0,1,0),13,G,1.3,2.4);place(b,q,(-3,-4,14),(math.pi/2,0,0))
+  for z in (-10,0,9):b.ring((-3,-4,z),16,.5,W,axis='z')
+ elif k=='meatloaf':
+  b.box((-5,-7,-3),(30,20,28),a);b.box((-5,4,-3),(31,1,29),R);b.box((20,-11,5),(8,14,25),i)
+  dice(b,(-5,4.8,-3),22,c,13,11,(1,.4,1));dice(b,(20,-3,5),10,D,2,10,(1,.7,1))
+ elif k=='rouladen':
+  for j in range(3):
+   x=(j-1)*17;cutroll(b,(x,-8,j%2*5),7,23,a,i);q=_Builder(i);spiral(q,(0,1,0),5,R,.7);q.ball((0,2,0),(2,.8,3),G);place(b,q,(x,-8,12+j%2*5),(math.pi/2,0,0))
+ elif k=='schnitzel':
+  b.mesh([(-24,-11,-10),(-12,-8,-18),(6,-10,-16),(24,-9,-4),(17,-11,12),(0,-9,17),(-20,-10,9)],[0,1,6,1,2,6,2,3,4,2,4,5,2,5,6],a)
+  for j in range(95):t=j*2.4;r=math.sqrt((j+.5)/95);b.ball((22*r*math.cos(t),-8,15*r*math.sin(t)),(.9,.7,.8),i)
+  disc(b,(20,-7,-10),7,Y,2);b.tube([(16,-5,-14),(24,-5,-6)],.6,W)
+ elif k=='cordon_bleu':
+  for x,z,rot in [(-11,-3,-.2),(12,8,.4)]:
+   q=_Builder(a);q.ball((0,0,0),(12,6,16),a);q.box((0,0,14),(17,6,3),i);q.box((0,0,16),(15,2,1.5),c);texture(q,(0,0,0),(12,6,16),W,30);place(b,q,(x,-7,z),(0,rot,0))
+  b.tube([(8,-5,22),(12,-10,24),(19,-14,24)],1.7,i)
+ elif k=='osso_buco':
+  for x,z in [(-12,-5),(12,7)]:
+   b.ball((x,-10,z),(12,5,13),a);disc(b,(x,-4,z),6,W,2);disc(b,(x,-2.7,z),3.7,Y,.7)
+   for j in range(5):b.ball((x+8*math.cos(j),-4,z+8*math.sin(j)),(2,1.4,2),c)
+ elif k=='haggis':
+  b.ball((-4,-6,0),(18,11,14),a);b.tube([(-22,-6,0),(-27,-4,0)],2,W)
+  for j in range(5):b.tube([(-17+j*6,1,-7),(-15+j*6,4,8)],.5,W)
+  disc(b,(11,-2,6),8,D,1);grains(b,(17,-1,9),95,i,11,8);beans(b,(15,0,11),15,c,9,6,1)
+ elif k=='steak_tartare':
+  b.profile([(0,-17),(18,-17),(18,-3),(0,-3)],color=a);dice(b,(0,-2,0),85,i,17,16,(2.5,1.2,2));b.ring((0,0,0),7,2,a);b.ball((0,2,0),(5,3.5,5),Y)
+  for j in range(10):b.ball((14*math.cos(j),0,13*math.sin(j)),(.7,.5,.7),G)
+ elif k=='carpaccio':
+  for j in range(8):

```
