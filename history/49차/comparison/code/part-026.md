# Full comparison

[Index](README.md) · [Previous](part-025.md) · [Next](part-027.md)

```diff
+SOURCES+=['https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2833','https://www.nparks.gov.sg/FloraFaunaWeb/Flora/2/8/2867','https://www.biovirtual.unal.edu.co/floradecolombia/es/description/235/index.html','https://www.worldfloraonline.org/taxon/wfo-0001228139','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:109255-1','https://www.mobot.org/mobot/research/ven-guayana/annonaceae/page6.shtml','https://worldfloraonline.org/taxon/wfo-0000657838','https://seasianfloweringplants.linnaeus.naturalis.nl/linnaeus_ng/app/views/highertaxa/taxon.php?cat=TAB_DESCRIPTION&epi=1&id=2778']
+
+def bark(b,pts,r,c,grain=None):
+ b.tube(pts,r,c)
+ if grain is not None:
+  for off in (-r*.5,0,r*.5):b.tube([(p[0]+off,p[1],p[2]+r*.8) for p in pts],.22,grain)
+def stamenbrush(b,p,r,n,c,tip):
+ for j in range(n):
+  t=j*2.399963;rr=r*math.sqrt((j+.5)/n);end=(p[0]+rr*math.cos(t),p[1]+rr*math.sin(t),p[2]+3+rr*.18);b.tube([p,end],.18,c);b.ball(end,(.45,.5,.35),tip)
+def pea(b,p,r,c,inside):
+ leaf(b,p,(p[0],p[1]+r,p[2]),r*.55,c,inside)
+ for side in (-1,1):leaf(b,p,(p[0]+side*r*.8,p[1]-r*.4,p[2]+1),r*.3,c,inside)
+ b.ball((p[0],p[1]-r*.3,p[2]+2),(r*.25,r*.3,1),inside)
+def _cauliflory(b,k,a,i,c):
+ if k=='couroupita_guianensis':
+  bark(b,[(-20,-24,-5),(-16,-3,-4),(-20,24,-4)],3.5,a,c)
+  b.tube([(-16,-1,-2),(5,-9,0),(17,-20,1)],.8,a);b.ball((16,-17,1),(10,10,9),a)
+  for j in range(6):t=j*math.tau/6;leaf(b,(-2,12,3),(-2+14*math.cos(t),12+14*math.sin(t),4),5,i,c)
+  stamenbrush(b,(-2,12,5),7,40,c,C('DEC88C'));b.tube([(-2,12,5),(6,10,7),(10,16,8),(6,21,8)],2,i);b.tube([(-16,7,-2),(-2,12,1)],.6,a)
+ elif k=='brownea_grandiceps':
+  bark(b,[(-23,12,-3),(-5,16,-3),(24,10,-3)],2.7,a,c)
+  b.tube([(-6,16,-2),(-3,2,0)],.8,a)
+  for j in range(28):
+   t=j*2.4;rr=13*math.sqrt((j+.5)/28);pea(b,(-3+rr*math.cos(t),-4+rr*math.sin(t),4),4.5,a,i)
+  for j in range(4):leaf(b,(17,12,-1),(11+j*5,-12-j%2*6,0),3.5,C('A57F75'),c)
+ elif k=='amherstia_nobilis':
+  bark(b,[(-23,21,-4),(-3,24,-4),(17,20,-3)],2.5,a,c);b.tube([(-4,23,0),(1,6,0),(-3,-23,1)],.6,a)
+  for j in range(5):
+   y=15-j*8;side=(-1)**j;b.tube([(0,y,0),(side*13,y-4,1)],.6,a);pea(b,(side*13,y-4,3),7,a,i)
+   b.tube([(side*13,y-4,4),(side*21,y-10,5)],.3,i)
+  for side in (-1,1):leaf(b,(-18,20,-3),(-18+side*6,5,-2),2.5,c,i)
+ elif k=='saraca_cauliflora':
+  bark(b,[(-20,-13,-3),(-3,-4,-3),(20,10,-3)],3,a,c)
+  for p,r in [((-11,0,3),9),((8,12,3),13)]:
+   for j in range(12):t=j*2.4;q=(p[0]+r*.65*math.cos(t),p[1]+r*.65*math.sin(t),4);star(b,q,4,3,a,i);stamenbrush(b,q,5,5,i,C('D9AD47'))
+  for j in range(4):leaf(b,(18,8,-2),(8+j*6,-12-j%2*6,-1),3,c,i)
+ elif k=='humboldtia_brunonis':
+  bark(b,[(-12,-24,0),(-5,-7,0),(-10,17,0)],2.5,a,c);b.ball((-6,-5,0),(4,6,3.5),a)
+  for x,y in [(-11,17),(4,23)]:
+   twig(b,(-10,15,0),(x,y,0),a,.6)
+   for side in (-1,1):leaf(b,(x,y,0),(x+side*10,y+9,0),3.3,c,a)
+  for j in range(3):
+   x=3+j*6;y=-8+j*6;leaf(b,(-6,-5,1),(x,y,3),4,i,c);star(b,(x,y+3,4),4,4,C('E8DFC6'),i)
+ elif k=='cercis_siliquastrum':
+  bark(b,[(-24,-8,-3),(-6,-3,-3),(10,8,-3),(24,13,-3)],2,a,c)
+  for j in range(10):x=-19+j*4.2;y=-6+j*2;b.tube([(x,y,-2),(x+2,y+4,2)],.4,a);pea(b,(x+2,y+4,3),4.5,i,c)
+  for x,y in [(-13,-8),(11,9)]:leaf(b,(x,y,0),(x+4,y-20,2),2.5,C('9B7C53'),c)
+  leaf(b,(22,12,-4),(21,29,-4),8,c,a,heart=True)
+ elif k=='crescentia_cujete':
+  bark(b,[(-20,-24,-4),(-21,0,-4),(-13,23,-3)],3.2,a,c)
+  b.tube([(-20,-3,-2),(-6,-5,0)],1,c);b.ball((7,-6,1),(15,15,13),a)
+  tube_flower(b,(-17,11,0),(-3,13,8),7,i,C('927044'))
+  for j in range(3):leaf(b,(-14,21,-3),(-24+j*8,34,-2),2.7,c,a)
+ elif k=='parmentiera_alata':
+  bark(b,[(-21,20,-4),(-5,18,-3),(22,23,-4)],2.5,a,c)
+  for j in range(3):
+   x=-14+j*14;y=17+j%2*3;b.tube([(x,y,0),(x+2,y-8,1)],.7,c);b.tube([(x+2,y-8,1),(x-1,-9,1),(x+4,-22+j%2*5,2)],2.3,a)
+  tube_flower(b,(-1,19,0),(4,7,8),7,i,c)
+ elif k=='kigelia_africana':
+  bark(b,[(-20,21,-5),(-3,23,-5),(23,18,-5)],3,a,c)
+  b.tube([(-10,22,-3),(-13,8,-2),(-10,-4,-1)],.7,a);b.ball((-10,-14,0),(7,16,6),a)
+  b.tube([(15,20,-3),(19,8,-1)],.6,a);tube_flower(b,(19,8,-1),(15,-5,9),8,i,C('C79383'))
+ elif k=='colea_floribunda':
+  bark(b,[(-7,-24,-3),(-5,0,-3),(-8,23,-3)],2.2,a,c)
+  for j in range(7):x=-5+j%2*6;y=-17+j*5;tube_flower(b,(x,y,0),(x+10,y+3,8),3.8,i,C('DFA353'))
+  for n in range(5):
+   y=15+n*3
+   for side in (-1,1):leaf(b,(-8,y,-3),(-8+side*(16-n*2),y+5,-2),2.5,c,a)
+  b.tube([(-5,-2,0),(16,-7,1),(19,-26,1)],1.4,a)
+ elif k=='amphitecna_kennedyae':
+  bark(b,[(-21,-19,-5),(-12,-3,-5),(-16,21,-4)],3,a,c)
+  veinleaf(b,(-15,18,-4),(5,31,-3),12,c,a,n=8)
+  tube_flower(b,(-12,-2,0),(13,4,10),12,i,C('9BA580'))
+  leaf(b,(-12,-2,0),(-5,-12,3),5,c,a)
+ elif k=='ficus_racemosa':
+  bark(b,[(-9,-25,-4),(-15,-2,-4),(2,24,-4)],3.5,a,c)
+  for p,rr,n in [((-5,9,0),10,12),((-13,-12,0),9,9)]:
+   for j in range(n):t=j*2.4;r=rr*math.sqrt((j+.5)/n);q=(p[0]+r*math.cos(t),p[1]+r*math.sin(t),3+j%2*3);b.tube([p,q],.4,a);b.ball(q,(3.5,3.7,3),i);b.ball((q[0],q[1],q[2]+3),(0.6,.6,.25),a)
+  leaf(b,(1,23,-3),(19,31,-2),6,c,a)
+ elif k=='dillenia_bolsteri':
+  bark(b,[(-22,-22,-5),(-20,0,-5),(-9,23,-4)],3,a,c)
+  for j in range(5):t=j*math.tau/5;leaf(b,(-1,2,3),(-1+20*math.cos(t),2+20*math.sin(t),3),8,i,c,lobes=2)
+  stamenbrush(b,(-1,2,5),10,70,c,C('D9B857'));b.tube([(-20,-3,-3),(-1,2,0)],.8,a)
+  veinleaf(b,(-9,23,-4),(13,31,-3),7,C('6F9A66'),a,n=9)
+ elif k=='baccaurea_ramiflora':
+  bark(b,[(-22,20,-4),(-3,24,-4),(23,18,-4)],2.5,a,c)
+  for j in range(3):
+   x=-15+j*15;b.tube([(x,21,-3),(x+3,4,0),(x-2,-21+j*3,1)],.65,a)
+   for n in range(6-j):y=13-n*6;side=(-1)**n;b.ball((x+side*3,y,3),(3.5,4,3),i)
+  leaf(b,(18,21,-4),(27,33,-3),4,c,a)
+ elif k=='gustavia_superba':
+  bark(b,[(-21,-23,-4),(-18,-2,-4),(-10,22,-3)],4,a,c)
+  b.tube([(-18,0,-2),(-4,5,0)],1,a)
+  for j in range(8):t=j*math.tau/8;leaf(b,(-1,7,3),(-1+18*math.cos(t),7+18*math.sin(t),3),6,i,c)
+  stamenbrush(b,(-1,7,5),12,95,C('ECD8C9'),c)
+  b.ball((12,-18,1),(8,7,7),C('AA985A'))
+ elif k=='grias_cauliflora':
+  bark(b,[(-20,-20,-4),(-5,-9,-4),(19,-3,-4)],3,a,c)
+  for j in range(4):t=j*math.pi/2;leaf(b,(-9,2,3),(-9+12*math.cos(t),2+12*math.sin(t),3),6,i,a)
+  stamenbrush(b,(-9,2,4),6,38,i,c);b.tube([(-8,-10,-1),(-9,2,1)],.6,a)
+  b.tube([(12,-4,-2),(15,-10,0)],.7,a);b.ball((15,-17,0),(6,11,5),a)
+  veinleaf(b,(15,-2,-4),(18,28,-3),7,c,a,n=9)
+ elif k=='barringtonia_racemosa':
+  bark(b,[(-21,25,-4),(-4,23,-4),(20,26,-3)],2.5,a,c);b.tube([(-4,23,-2),(3,4,0),(-2,-25,1)],.55,a)
+  for j in range(7):
+   y=17-j*6;side=(-1)**j;p=(side*7,y,3);b.tube([(0,y+2,0),p],.4,a);stamenbrush(b,p,8,26,i,c)
+  leaf(b,(19,25,-3),(28,11,-2),6,C('60926F'),a)
+ elif k=='napoleonaea_vogelii':
+  bark(b,[(-23,-19,-4),(-17,0,-4),(-24,23,-4)],3.5,a,c);b.tube([(-17,1,-2),(0,1,0)],.7,a)
+  for j in range(40):t=j*math.tau/40;leaf(b,(0,1,2),(20*math.cos(t),1+20*math.sin(t),3),1.4,i,c)
+  for rr,col in [(14,C('E5D6BA')),(9,i),(4,C('6C3F4B'))]:
+   for j in range(36):t=j*math.tau/36;b.tube([(rr*.75*math.cos(t),1+rr*.75*math.sin(t),5),(rr*math.cos(t),1+rr*math.sin(t),7)],.3,col)
+  b.ball((0,1,6),(3,3,1),c)
+ elif k=='diospyros_cauliflora':
+  bark(b,[(-12,-24,-3),(-5,-3,-3),(-11,23,-3)],3,a,c)
+  for j in range(6):
+   x=-6+(-1)**j*5;y=-16+j*7;star(b,(x,y,3),4,5,i,c);b.ball((x,y,4),(2,2,2),i)
+  for j in range(3):leaf(b,(-10,19,-3),(-22+j*17,32,-2),5,c,a)
+ elif k=='stelechocarpus_burahol':
+  bark(b,[(-14,-26,-5),(-11,-3,-5),(-19,25,-5)],5,a,C('A28254'))
+  for j,(x,y,r) in enumerate([(-4,-16,8),(11,-3,9),(-4,13,7)]):
+   b.tube([(-13,y,-3),(x,y,1)],.8,a);b.ball((x,y,2),(r,r*.95,r*.85),i)
+   for n in range(19):
+    t=n*2.399;rr=r*.75*math.sqrt((n+.5)/19);xx=x+rr*math.cos(t);yy=y+rr*math.sin(t)
+    b.ball((xx,yy,2+r*.78*math.sqrt(max(.05,1-(rr/r)**2))),(.45,.45,.25),C('917445'))
+  # A fruit opened while still attached: orange flesh and four large seeds.
+  b.ball((12,-18,5),(8,7.5,2.3),i);b.ball((12,-18,7.1),(6.8,6.2,.7),C('D59A44'))
+  for x,y in [(9,-20),(15,-19),(10,-15),(15,-15)]:b.ball((x,y,8),(1.6,2.1,.7),C('50372D'))
+  veinleaf(b,(-17,21,-5),(8,32,-1),9,c,a,n=7)
+  for x,y in [(-20,8),(-16,-2)]:
+   for n in range(5):t=n*math.tau/5;star(b,(x+3*math.cos(t),y+3*math.sin(t),2),5,1.8,C('D9D9AF'),a)
+ elif k=='cola_cauliflora':
+  bark(b,[(-21,-18,-4),(-10,-1,-4),(-17,21,-4)],3,a,c)
+  for j in range(6):
+   x=-9+(-1)**j*7;y=-15+j*7;b.tube([(-13,y,-2),(x,y,2)],.5,a);tube_flower(b,(x,y,1),(x+4,y+3,7),4.4,i,c)
+   for n in range(5):t=n*math.tau/5;leaf(b,(x+4,y+3,7),(x+4+6*math.cos(t),y+3+6*math.sin(t),7),1.6,i,c)
+ elif k=='firmiana_malayana':
+  bark(b,[(-22,16,-4),(-7,9,-4),(9,17,-3),(23,10,-3)],3.5,a,c)
+  for j in range(8):x=-17+j*5;y=12+j%2*5;b.tube([(x,y,-1),(x,-3-j%3*5,2)],.6,a);tube_flower(b,(x,2-j%3*5,2),(x+3,-7-j%3*5,8),4.5,i,c)
+  leaf(b,(21,10,-3),(26,27,-2),8,c,a,heart=True)
+ elif k=='chytranthus_macrocarpus':
+  bark(b,[(-21,-23,-4),(-17,-1,-4),(-21,22,-3)],3,a,c)
+  for j,(x,y,sc) in enumerate([(-3,-12,1),(11,8,.9),(-4,25,.65)]):
+   b.tube([(-18,y,-2),(x,y,1)],.7,a);b.ball((x,y,2),(7*sc,11*sc,6*sc),i)
+   for n in range(8):t=n*math.tau/8;b.tube([(x+5*sc*math.cos(t),y-8*sc,2+4*sc*math.sin(t)),(x+7*sc*math.cos(t),y,2+6*sc*math.sin(t)),(x+4*sc*math.cos(t),y+9*sc,2+3*sc*math.sin(t))],.35,a)
+ elif k=='epicharis_cuneata':
+  bark(b,[(-22,0,-4),(-5,-7,-4),(22,2,-3)],3,a,c)
+  for j in range(3):
+   x=-13+j*13;y=2+j%2*15;b.tube([(x,-3,-2),(x,y,0)],.6,a)
+   for n in range(4):t=n*math.pi/2;leaf(b,(x,y,2),(x+8*math.cos(t),y+8*math.sin(t),4),3.5,i,c)
+   for side in (-1,1):b.ball((x+side*2,y,4),(2.3,3,1.7),C('392D29'))
+ elif k=='lepisanthes_cauliflora':
+  bark(b,[(-20,-22,-4),(-8,-2,-4),(-14,22,-3)],2.8,a,c)
+  for j in range(5):
+   x=-7+(-1)**j*6;y=-15+j*8;b.tube([(-12,y,-2),(x,y,1)],.4,a)
+   for n in range(3):t=n*math.tau/3;b.ball((x+2*math.cos(t),y+2*math.sin(t),3),(3.4,4.2,2.5),i)
+   for n in range(8):t=n*2.4;b.tube([(x+3*math.cos(t),y+3*math.sin(t),5),(x+3*math.cos(t),y+3*math.sin(t),5.8)],.12,c)
+  for j in range(3):
+   for side in (-1,1):leaf(b,(-14,15+j*3,-3),(-14+side*(10+j*3),20+j*4,-2),2.7,c,a)
+ elif k=='duguetia_flagellaris':
+  bark(b,[(-20,-20,-4),(-18,1,-4),(-22,25,-3)],3,a,c)
+  for j in range(3):
+   pts=[(-19,-18+j*2,-2),(-6,-21+j*3,0),(10,-17+j*4,0),(24,-20+j*7,1)];b.tube(pts,.6,a);p=pts[-1]
+   for n in range(6):t=n*math.tau/6;leaf(b,(p[0],p[1],3),(p[0]+6*math.cos(t),p[1]+6*math.sin(t),3),2,i,c)
+  for side in (-1,1):veinleaf(b,(-19,9,-3),(-19+side*12,28,-2),4,c,a)
+ elif k=='cynometra_cauliflora':
+  bark(b,[(-21,-19,-4),(-17,2,-4),(-22,23,-3)],3,a,c)
+  for x,y in [(-4,-10),(8,9)]:
+   b.tube([(-18,y,-2),(x,y,1)],.8,a);b.ball((x-3,y,2),(6,8,4),i);b.ball((x+3,y-1,2),(6,7,4),i)
+   for j in range(11):t=j*2.4;b.tube([(x+5*math.cos(t),y+6*math.sin(t),5),(x+5*math.cos(t)+1,y+6*math.sin(t)+2,5)],.3,a)
+  for side in (-1,1):leaf(b,(-20,21,-3),(-20+side*9,35,-2),4,c,a)
+ elif k=='scaphocalyx_spathacea':
+  bark(b,[(-19,-23,-4),(-15,-3,-4),(-19,22,-3)],3.4,a,c)
+  for p,r in [((-2,-10,2),9),((11,9,1),7),((-7,24,2),5)]:
+   b.tube([(-16,p[1],-2),p],.8,a);b.ball(p,(r,r,r*.8),i);star(b,(p[0],p[1]-r*.8,p[2]+1),5,r*.5,c,a)
+  leaf(b,(-18,21,-3),(-3,34,-2),6,c,a)
+ elif k in ('goniothalamus_cauliflorus','desmopsis_cauliflora','uvariopsis_congolana'):
+  if k=='goniothalamus_cauliflorus':
+   bark(b,[(-22,15,-4),(-2,10,-4),(22,17,-3)],3,a,c);p=(0,4,3)
+   b.tube([(-2,10,-2),p],.7,a)
+   for j in range(3):t=j*math.tau/3-.4;leaf(b,p,(p[0]+19*math.cos(t),p[1]+19*math.sin(t),4),4,i,c)
+   b.ball((0,4,4),(3,4,3),c)
+  elif k=='desmopsis_cauliflora':
+   bark(b,[(-20,-19,-4),(-4,0,-4),(20,15,-3)],2.2,a,c)
+   for p in [(-8,-3,3),(10,14,3)]:
+    for j in range(6):t=j*math.tau/6;leaf(b,p,(p[0]+11*math.cos(t),p[1]+11*math.sin(t),3),1.8,i,c)
+   leaf(b,(-8,-3,-3),(-23,19,-2),5,c,a)
+  else:
+   bark(b,[(-20,-23,-4),(-15,-4,-4),(-19,24,-3)],3,a,c)
+   for j in range(5):
+    x=-7+(-1)**j*6;y=-14+j*8;b.tube([(-16,y,-2),(x,y,2)],.45,a)
+    for n in range(4):t=n*math.pi/2;leaf(b,(x,y,3),(x+7*math.cos(t),y+7*math.sin(t),4),3,i,c)
+
+_FERN_ROWS='''
+osmunda_regalis|오스문다 레갈리스|Osmunda regalis|tipspores|6B9E68|B89250|7D6041|큰 깃꼴 영양잎의 끝부분만 갈라져 드러난 갈색 포자낭
+osmundastrum_cinnamomeum|오스문다스트룸 킨나모메움|Osmundastrum cinnamomeum|fertilespike|73A26D|BB7C40|8D6744|초록 영양잎 사이 독립해 선 계피색 포자잎
+botrychium_lunaria|고사리삼속 루나리아|Botrychium lunaria|grape|90AD75|C3AD62|856E43|작은 반달형 영양 소엽과 포도송이처럼 갈라진 포자낭 가지
+ophioglossum_vulgatum|오피오글로숨 불가툼|Ophioglossum vulgatum|tongue|77A571|B6AB61|8F7B4E|한 장의 넓은 영양잎 옆 두 줄 포자낭이 달린 가는 이삭
+angiopteris_evecta|앙기옵테리스 에벡타|Angiopteris evecta|freeclusters|4D8C64|B89456|88664A|매우 큰 깃꼴 잎 뒷면 가장자리 근처에 나란한 개별 포자낭 무리
+ptisana_salicina|프티사나 살리키나|Ptisana salicina|synangia|679B76|A97544|766342|큰 두꺼운 소엽 뒷면의 배 모양으로 합쳐진 포자낭과 귓불형 기부
+sphaeropteris_medullaris|스파이로프테리스 메둘라리스|Sphaeropteris medullaris|blacktree|417C63|C1A06A|423B31|검은 긴 나무줄기의 큰 잎자국과 퍼지는 양치 수관, 둥근 포자낭군
+ dicksonia_antarctica|딕소니아 안타르크티카|Dicksonia antarctica|hairytree|74956B|B98B53|8F6442|수많은 뿌리와 적갈 털이 덮인 줄기, 아래로 젖힌 잎 가장자리 포자낭군
+leptopteris_hymenophylloides|렙토프테리스 히메노필로이데스|Leptopteris hymenophylloides|filmy|73AC8C|C4BC85|92785D|매우 얇게 갈라진 반투명 잎, 아래면에 드문드문 놓인 노출 포자낭
+ todea_barbara|토데아 바르바라|Todea barbara|woodycrown|748D54|9C6B3F|836849|굵은 낮은 목질 밑동 위 단단한 깃꼴 잎과 노출된 갈색 포자낭
+ dipteris_conjugata|딥테리스 콘주가타|Dipteris conjugata|twofan|71A37D|BC8C54|7D6A45|긴 자루 끝의 두 장 큰 부채꼴 반쪽과 그물맥 사이 작은 원형 포자낭군
+matonia_pectinata|마토니아 펙티나타|Matonia pectinata|umbrella|70A66B|D0B46D|957B47|부채처럼 방사하는 깃꼴 잎, 우산형 포막 아래 원형 포자낭 고리
+schizaea_dichotoma|스키자이아 디코토마|Schizaea dichotoma|comb|A5AA69|B58A4E|806D43|가느다란 잎이 두 갈래씩 갈라지고 끝에 붙은 빗살형 포자낭 가지
+actinostachys_pennula|악티노스타키스 페눌라|Actinostachys pennula|fingers|899F57|BB9A59|75663D|풀잎 같은 납작 잎 끝에서 손가락처럼 나뉜 포자낭 가지
+anemia_mexicana|아네미아 멕시카나|Anemia mexicana|pairedspikes|7DAB6A|B69251|8F7246|넓은 영양잎 기부에서 따로 위로 길게 뻗는 두 포자낭수
+onoclea_sensibilis|오노클레아 센시빌리스|Onoclea sensibilis|beads|8CAD74|9A714A|70563E|넓게 갈라진 초록 영양잎과 작고 둥근 갈색 포자잎 구슬
+matteuccia_struthiopteris|마테우키아 스트루티오프테리스|Matteuccia struthiopteris|vase|579260|A27F50|7D6041|깔때기처럼 펼친 큰 영양잎 가운데 짧고 단단한 포자잎
+ oceaniopteris_gibba|오케아니옵테리스 기바|Oceaniopteris gibba|smalltree|639C68|B28B52|805B3D|짧고 가는 비늘 줄기 위의 깃꼴 수관과 좁게 축소된 별도 포자잎
+ diplazium_esculentum|디플라지움 에스쿨렌툼|Diplazium esculentum|doublelines|63A27B|B5874F|7D6747|깃꼴 소엽 뒷면 잎맥 양쪽에 나란히 붙는 길쭉한 포자낭군
+athyrium_filix_femina|아티리움 필릭스페미나|Athyrium filix-femina|jshaped|88AC82|BD8C57|8B6C45|섬세한 깃꼴 소엽 아래 굽은 갈고리와 말발굽 모양 포막
+asplenium_scolopendrium|아스플레니움 스콜로펜드리움|Asplenium scolopendrium|stripes|4F946A|B58A4B|89754C|갈라지지 않은 긴 혀 모양 잎 뒷면의 비스듬하고 긴 짝 포자낭 줄
+polystichum_aculeatum|폴리스티쿰 아쿨레아툼|Polystichum aculeatum|shield|4B865D|D4BC82|8A6C49|끝이 뾰족한 단단한 소엽과 중앙에 붙은 둥근 방패형 포막
+ dryopteris_filix_mas|드리옵테리스 필릭스마스|Dryopteris filix-mas|kidney|72935F|B69862|8E6A44|여러 소엽 뒷면에 두 줄로 놓인 콩팥형 포막과 비늘 잎자루
+pteris_cretica|프테리스 크레티카|Pteris cretica|edge|8BB17A|A67D46|5E7045|긴 손가락처럼 갈라진 잎의 가장자리를 따라 연속된 포자낭 띠
+adiantopsis_radiata|아디안톱시스 라디아타|Adiantopsis radiata|radiate|6FA583|B5A775|4F4A38|검은 잎자루 끝에서 방사한 깃가지와 작은 소엽의 가장자리 포자낭군
+astrolepis_sinuata|아스트롤레피스 시누아타|Astrolepis sinuata|scales|97A084|B77E4C|8E7152|굵고 좁은 깃꼴 잎 뒷면을 덮은 별비늘과 가장자리 포자낭군
+parahemionitis_arifolia|파라헤미오니티스 아리폴리아|Parahemionitis arifolia|heartnet|5E9D78|A58258|3E5645|긴 자루 끝 심장형 잎의 아래면 그물맥을 따라 퍼진 포자낭군
+pellaea_rotundifolia|펠라이아 로툰디폴리아|Pellaea rotundifolia|buttons|598967|C3AA78|6A503B|검고 가는 축 양옆의 둥근 단단한 단추 소엽과 말린 가장자리
+cyrtomium_falcatum|키르토미움 팔카툼|Cyrtomium falcatum|holly|3F7E62|D4CBA9|927B55|두껍고 낫처럼 굽은 큰 소엽의 아래면에 흩어진 둥근 포막
+woodwardia_radicans|우드와르디아 라디칸스|Woodwardia radicans|chain|779D62|B2894F|8A6D46|길게 휘어 땅에 닿는 잎 끝의 새 포기와 사슬형 포자낭군
+cibotium_barometz|키보티움 바로메츠|Cibotium barometz|goldhair|839D68|CFAB5E|986F43|황금빛 긴 털의 굵은 땅속줄기, 새 고사리순과 소엽 가장자리 포자낭군
+'''
+for _v in ([p.strip() for p in ln.split('|')] for ln in _FERN_ROWS.strip().splitlines()):DATA[_v[0]]=_v[1:]
+GROUPS['botanical_b08_fern_sporophytes']=[ln.split('|')[0].strip() for ln in _FERN_ROWS.strip().splitlines()]
+SOURCES+=['https://www.nzflora.info/factsheet/Taxon/Ptisana-salicina.html','https://www.nzpcn.org.nz/flora/species/sphaeropteris-medullaris/','https://websites.rbge.org.uk/thaiferns/factsheets/index.php?q=Matonia_pectinata.xml','https://efloras.org/florataxon.aspx?flora_id=1&taxon_id=100468','https://www.nparks.gov.sg/florafaunaweb/flora/5/4/5465','https://repository.naturalis.nl/pub/532725/FM2S1998003001006.pdf','https://bsapubs.onlinelibrary.wiley.com/doi/10.3732/ajb.1700135']
+
+def fern(b,p,end,n,width,c,axis,leafwidth=2,lobes=0):
+ p=np.array(p,float);v=np.array(end,float)-p;twig(b,p,end,axis,.65)
+ for j in range(n):
+  u=(j+.5)/(n+1);q=p+v*u;length=width*math.sin(math.pi*u)**.65
+  for side in (-1,1):leaf(b,q,q+np.array((side*length,2+length*.22,0)),leafwidth,c,axis,lobes)
+def sori(b,p,n,c,kind='round',step=3):
+ x,y,z=p
+ for j in range(n):
+  xx=x+j*step
+  if kind=='line':b.tube([(xx,y,z),(xx+1.5,y+3,z)],.55,c)
+  elif kind=='paired':
+   for off in (-.6,.6):b.tube([(xx+off,y,z),(xx+1.5+off,y+3,z)],.35,c)
+  elif kind=='j':b.tube([(xx,y+3,z),(xx+1.5,y+1,z),(xx+1,y-.5,z),(xx-.5,y-.5,z)],.45,c)
+  elif kind=='kidney':b.tube([(xx-1,y+1,z),(xx-.7,y-1,z),(xx+1,y-1,z),(xx+1.2,y+1,z),(xx+.2,y+.7,z)],.6,c)
+  elif kind=='synangium':b.ball((xx,y,z),(1.2,2.3,.5),c);b.tube([(xx,y-1.8,z+.5),(xx,y+1.8,z+.5)],.2,C('604834'))
+  elif kind=='shield':b.ball((xx,y,z),(1.2,1.2,.4),c);b.ball((xx,y,z+.5),(.35,.35,.2),C('8F653F'))
+  else:b.ball((xx,y,z),(1,1,.45),c)
+def crozier(b,p,r,c,stem):
+ x,y,z=p;b.tube([(x,y-15,z),(x,y-4,z)],.8,stem);coil(b,(x,y,z),r,0,c,1.1,thick=.75)
+def fertile_panicle(b,p,end,c,n=9,width=5):
+ p=np.array(p,float);v=np.array(end)-p;twig(b,p,end,c,.6)
+ for j in range(n):
+  u=(j+.5)/n;q=p+v*u
+  for side in (-1,1):
+   ee=q+np.array((side*width*(1-u*.65),2,0));b.tube([q,ee],.35,c)
+   for nn in range(3):v0=q+(ee-q)*(nn+.5)/3;b.ball(v0,(.8,1,.7),c)
+def _fern(b,k,a,i,c):
+ if k=='osmunda_regalis':
+  fern(b,(-5,-23,0),(-1,7,0),6,17,a,c,2.4);fertile_panicle(b,(-1,7,0),(8,29,1),i,9,7)
+  fern(b,(-5,-23,-4),(-24,8,-4),5,10,a,c,2)
+ elif k=='osmundastrum_cinnamomeum':
+  for x,y in [(-20,8),(20,15)]:fern(b,(0,-22,0),(x,y,0),9,10,a,c,1.8)
+  fertile_panicle(b,(0,-19,4),(2,28,4),i,18,3.2);crozier(b,(-10,-2,2),3,c,i)
+ elif k=='botrychium_lunaria':
+  b.tube([(-8,-22,0),(-6,7,0),(3,23,1)],.8,c)
+  for j in range(5):
+   y=-14+j*5
+   for side in (-1,1):
+    leaf(b,(-7,y,0),(-7+side*9,y+3,0),4,a,c);b.tube([(-7+side*7,y,2),(-7+side*8,y+3,2)],.2,i)
+  fertile_panicle(b,(0,7,1),(8,28,1),i,9,7)
+ elif k=='ophioglossum_vulgatum':
+  b.tube([(-5,-23,0),(-2,0,0),(4,26,0)],.7,c);veinleaf(b,(-4,-13,0),(-13,10,0),12,a,c)
+  for j in range(13):
+   for side in (-1,1):b.ball((4+side*.8,10+j*1.3,1),(1,1.2,.8),i)
+ elif k=='angiopteris_evecta':
+  b.ball((-8,-21,-2),(8,6,6),c);fern(b,(-8,-20,0),(2,25,0),5,23,a,c,4)
+  for side in (-1,1):
+   p=(side*12,1,3);leaf(b,p,(side*28,8,3),5,a,c);sori(b,(side*14,3,5),5,i,'line',step=side*2.6)
+  crozier(b,(-19,-4,1),4,i,c)
+ elif k=='ptisana_salicina':
+  b.ball((0,-22,-2),(9,5,6),c)
+  for side in (-1,1):leaf(b,(0,-21,-1),(side*9,-11,0),4,c,i)
+  fern(b,(0,-19,0),(1,26,0),4,21,a,c,5)
+  for j in range(3):
+   y=-8+j*12
+   for side in (-1,1):sori(b,(side*5,y+4,3),5,i,'synangium',step=side*2.6)
+ elif k=='sphaeropteris_medullaris':
+  b.tube([(0,-27,0),(0,11,0)],3.3,c)
+  for j in range(14):y=-24+j*2.5;side=(-1)**j;leaf(b,(side*1.7,y,2.5),(side*3.5,y+3,3),1.5,i,c)
+  for j,(x,y) in enumerate([(-28,15),(-19,28),(0,32),(19,26),(29,12)]):fern(b,(0,11,0),(x,y,0),7,8,a,c,1.1)
+  crozier(b,(3,24,2),3,i,c)
+ elif k=='dicksonia_antarctica':
+  b.tube([(-9,-24,0),(-7,8,0)],5.5,c)
+  for j in range(65):t=j*2.4;y=-22+j%18*1.8;x=-8+5*math.cos(t);z=4*math.sin(t);b.tube([(x,y,z),(x+math.cos(t)*2,y-4,z+math.sin(t)*2)],.25,i)
+  fern(b,(-7,8,0),(-26,-1,0),7,8,a,c,1.3);fern(b,(-7,8,0),(23,19,0),9,11,a,c,1.4);crozier(b,(-5,25,0),5,i,c)
+ elif k=='leptopteris_hymenophylloides':
+  fern(b,(0,-23,0),(0,27,0),11,22,a,c,1,lobes=3)
+  for j in range(11):
+   y=-15+j*3.5;side=(-1)**j;sori(b,(side*4,y+1,3),3,i,step=side*3)
+ elif k=='todea_barbara':
+  b.ball((0,-21,-2),(12,7,8),c)
+  for j in range(7):t=j*2.4;leaf(b,(5*math.cos(t),-17,3*math.sin(t)),(10*math.cos(t),-10,7*math.sin(t)),3,i,c)
+  fern(b,(-3,-14,0),(-18,27,0),9,13,a,c,2.1);fern(b,(3,-14,-2),(24,8,-2),7,11,a,c,2)
+  for j in range(8):sori(b,(-13+j*.5,-3+j*3.4,3),3,i,step=2)
+ elif k=='dipteris_conjugata':
+  b.tube([(0,-24,0),(0,3,0)],1,c)
+  for side in (-1,1):
+   for j in range(4):
+    end=(side*(7+j*6),19-j*4,1);leaf(b,(0,3,0),end,5.8,a,c,lobes=1)
+    for n in range(3):u=.35+n*.18;b.ball((end[0]*u,3+(end[1]-3)*u,3),(1,1,.4),i)
+ elif k=='matonia_pectinata':
+  b.tube([(0,-24,0),(0,0,0)],.9,c)
+  for j in range(7):
+   t=-1.1+j*.36;end=(26*math.sin(t),24*math.cos(t),0);fern(b,(0,0,0),end,6,5,a,c,.9)
+   for n in range(2):u=.45+n*.2;p=(end[0]*u,end[1]*u,2);b.ball(p,(1.5,1.5,.6),i)
+ elif k=='schizaea_dichotoma':
+  def dich(p,ang,L,depth):
+   end=(p[0]+L*math.sin(ang),p[1]+L*math.cos(ang),0);b.tube([p,end],.5,a)
+   if depth:
+    for side in (-1,1):dich(end,ang+side*.38,L*.72,depth-1)
+   else:
+    for j in range(5):
+     yy=end[1]-3+j*1.2;b.tube([(end[0]-3,yy,1),(end[0]+3,yy,1)],.4,i)
+  dich((0,-23,0),0,22,3)
+ elif k=='actinostachys_pennula':
+  for j in range(4):
+   x=-10+j*6;leaf(b,(0,-24,0),(x,13+j%2*5,0),1.4,a,c)
+   for n in range(4):
+    end=(x+(n-1.5)*3,27-abs(n-1.5)*2,0);b.tube([(x,13+j%2*5,0),end],.6,i)
+    for u in (.3,.5,.7,.9):b.ball((x+(end[0]-x)*u,15+(end[1]-15)*u,1),(.8,1,.5),i)
+ elif k=='anemia_mexicana':
+  fern(b,(0,-22,0),(4,8,0),5,19,a,c,3,lobes=2)
+  for side in (-1,1):fertile_panicle(b,(0,-20,1),(side*12,28,1),i,14,4)
+ elif k=='onoclea_sensibilis':
+  fern(b,(-8,-23,-2),(-17,20,-2),5,13,a,c,4,lobes=1)
+  twig(b,(-3,-23,1),(14,25,1),c,.8)
+  for j in range(8):
+   y=-13+j*5;x=1+j*1.3
+   for side in (-1,1):
+    twig(b,(x,y,1),(x+side*6,y+4,1),c,.4)
+    for n in range(3):b.ball((x+side*(n+1)*2,y+1+n,2),(1.7,2.1,1.3),i)
+ elif k=='matteuccia_struthiopteris':
+  for end in [(-27,21,0),(-16,29,-3),(18,28,-3),(28,15,0)]:fern(b,(0,-23,0),end,9,9,a,c,1.7)
+  fertile_panicle(b,(0,-22,4),(1,12,4),i,14,3)
+ elif k=='oceaniopteris_gibba':
+  b.tube([(0,-23,0),(0,-8,0)],2.5,c)
+  for j in range(13):y=-23+j;side=(-1)**j;leaf(b,(side*1.5,y,1),(side*4,y+4,2),1.3,i,c)
+  for end in [(-25,8,0),(-12,24,0),(7,28,0),(26,12,0)]:fern(b,(0,-8,0),end,8,6,a,c,1.4)
+  fern(b,(0,-8,3),(18,-14,3),7,3,i,c,.6)
+ elif k in ('diplazium_esculentum','athyrium_filix_femina','polystichum_aculeatum','dryopteris_filix_mas'):
+  if k=='diplazium_esculentum':
+   fern(b,(-15,-21,-2),(-19,23,-2),7,10,a,c,1.5);veinleaf(b,(-3,-16,1),(24,15,1),9,a,c,n=7)
+   for j in range(5):sori(b,(3+j*4,-10+j*5,4),2,i,'paired',step=-3)
+  elif k=='athyrium_filix_femina':
+   fern(b,(-17,-22,-3),(-9,25,-3),9,11,a,c,1.1,lobes=3);leaf(b,(-2,-17,1),(26,14,1),7.5,a,c,lobes=3)
+   for j in range(6):sori(b,(1+j*4,-11+j*4.6,4),2,i,'j',step=-3)
+  elif k=='polystichum_aculeatum':
+   fern(b,(0,-23,-2),(-13,24,-2),7,13,a,c,2,lobes=2);leaf(b,(3,-18,1),(27,13,1),7,a,c,lobes=2)
+   for j in range(5):sori(b,(7+j*3,-11+j*5,4),2,i,'shield',step=-3)
+  else:
+   b.ball((-11,-22,-1),(6,4,5),c);fern(b,(-11,-19,-3),(-18,27,-3),9,10,a,c,1.6,lobes=2);leaf(b,(-3,-17,1),(26,13,1),8,a,c,lobes=2)
+   for j in range(5):sori(b,(3+j*4,-10+j*4.7,4),2,i,'kidney',step=-3)
+ elif k=='asplenium_scolopendrium':
+  for j,(p,end) in enumerate([((-6,-23,0),(-14,25,0)),((0,-23,-4),(10,26,-4)),((5,-23,-1),(27,3,0))]):
+   leaf(b,p,end,6,a,c)
+   if j==0:
+    for n in range(10):
+     y=-14+n*3.2;x=-7-n*.5
+     for side in (-1,1):b.tube([(x+side*.6,y,3),(x+side*5,y+3,3)],.45,i)
+ elif k=='pteris_cretica':
+  b.tube([(0,-24,0),(0,8,0)],.6,c)
+  for p,end in [((0,-10,0),(-25,15,0)),((0,-10,0),(25,15,0)),((0,1,0),(-14,29,0)),((0,1,0),(14,29,0)),((0,5,0),(0,34,0))]:
+   leaf(b,p,end,2.8,a,c);v=np.array(end,dtype=float)-p;s=np.cross(v,(0,0,1));s/=np.linalg.norm(s)
+   for sign in (-1,1):b.tube([np.array(p)+v*u+s*sign*2.5*math.sin(math.pi*u)+np.array((0,0,2.2)) for u in np.linspace(.1,.9,30)],.35,i)
+ elif k=='adiantopsis_radiata':
+  b.tube([(0,-24,0),(0,-3,0)],.7,c)
+  for j in range(6):
+   t=-1.25+j*.5;end=(28*math.sin(t),-3+28*math.cos(t),0);fern(b,(0,-3,0),end,6,4.5,a,c,1.3)
+   for n in range(3):u=.35+n*.2;sori(b,(end[0]*u,(-3+(end[1]+3)*u),2),1,i)
+ elif k=='astrolepis_sinuata':
+  for j,(p,end) in enumerate([((-4,-23,0),(-16,24,0)),((2,-23,-2),(6,27,-2)),((5,-23,1),(25,3,1))]):
+   fern(b,p,end,9,5,a,c,2,lobes=1)
+   for n in range(25):u=(n+.5)/25;q=np.array(p)*(1-u)+np.array(end)*u;sori(b,(q[0]+(-1)**n*2,q[1],q[2]+3),1,i)
+ elif k=='parahemionitis_arifolia':
+  for p,end,w in [((-9,-22,0),(-16,20,0),11),((0,-22,-4),(17,15,-4),10),((4,-22,2),(12,-4,2),7)]:
+   twig(b,p,(end[0],end[1]-12,end[2]),c,.5);veinleaf(b,(end[0],end[1]-12,end[2]),end,w,a,c,n=5,heart=True)
+   x=end[0];y=end[1]-6;z=end[2]+3
+   for side in (-1,1):
+    for j in range(3):b.tube([(x,y-4+j*3,z),(x+side*(7-j),y+j*2,z),(x+side*2,y+4+j,z)],.28,i)
+ elif k=='pellaea_rotundifolia':
+  for end in [(-23,22,0),(8,29,-2),(25,7,1)]:
+   p=(-2,-24,0);twig(b,p,end,c,.6)
+   for j in range(7):
+    u=(j+.5)/8;q=np.array(p)*(1-u)+np.array(end)*u
+    for side in (-1,1):
+     x=q[0]+side*4;y=q[1]+1;b.tube([q,(x,y,q[2])],.3,c);b.ball((x,y,q[2]),(3.2,3.6,.8),a)
+     if end[0]<0:b.tube([(x-2,y-1,q[2]+.8),(x,y-2.7,q[2]+.8),(x+2,y-1,q[2]+.8)],.35,i)
+ elif k=='cyrtomium_falcatum':
+  twig(b,(-2,-24,0),(1,28,0),c,.8)
+  for j in range(5):
+   y=-16+j*9
+   for side in (-1,1):
+    leaf(b,(0,y,0),(side*22,y+9,0),5,a,c,lobes=1)
+    for n in range(4):sori(b,(side*(7+n*3),y+4+n*.6,3),1,i)
+ elif k=='woodwardia_radicans':
+  pts=[(-19,-23,0),(-10,1,0),(6,18,0),(20,12,0),(26,-9,1)];b.tube(pts,.9,c)
+  for j in range(8):
+   x=-13+j*4;y=-8+22*math.sin(j*.26)
+   for side in (-1,1):leaf(b,(x,y,0),(x+side*9,y+6,0),2.5,a,c,lobes=2)
+   for side in (-1,1):b.tube([(x+side*3,y+2,3),(x+side*6,y+4,3)],.5,i)
+  for j in range(4):t=j*math.tau/4;leaf(b,(26,-9,1),(26+7*math.cos(t),-9+8*math.sin(t),1),1.8,a,c)
+  for j in range(3):b.tube([(26,-9,1),(22+j*3,-19,2)],.25,c)
+ elif k=='cibotium_barometz':
+  b.ball((-3,-18,0),(13,7,9),c)
+  for j in range(100):t=j*2.4;x=-3+11*math.cos(t);y=-17+j%5;z=7*math.sin(t);b.tube([(x,y,z),(x+2*math.cos(t),y+4,z+2*math.sin(t))],.23,i)
+  crozier(b,(-8,18,0),7,i,c);fern(b,(2,-14,-2),(22,18,-2),8,12,a,c,1.6,lobes=2)
+  for j in range(5):sori(b,(9+j*2,-3+j*4,2),2,i,step=-2)
+
+# Publish the complete inventory only after all four domains are authored.
+COLORS=MappingProxyType({k:'#'+v[3] for k,v in DATA.items()})
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_botanical_b08_'+k,'#'+v[3],1,1,10,30,v[6]) for k,v in DATA.items()})
+FEATURES=MappingProxyType({k:v[6] for k,v in DATA.items()})
+SUBJECT_THEMES={k:('덩굴식물의 부착 방식' if k in GROUPS['botanical_b08_climbers'] else '식충식물의 포획 구조' if k in GROUPS['botanical_b08_carnivores'] else '줄기에서 피는 노간생화' if k in GROUPS['botanical_b08_cauliflory'] else '육상 양치의 생식 구조') for k in DATA}
+SOURCE_INFO={k:{'scientific_name':v[1],'functional_structure':v[2],'identity':v[6],'theme':SUBJECT_THEMES[k]} for k,v in DATA.items()}
+SOURCES+=['https://www.nparks.gov.sg/florafaunaweb/flora/3/3/3344','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:822672-1/general-information','https://repository.naturalis.nl/pub/532605/FM1S1948004001032.pdf','https://powo.science.kew.org/taxon/16435-1','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:2006-1']
+TAXONOMIC_NORMALIZATIONS={'dillenia_bolsteri':['Dillenia cauliflora'],'cola_cauliflora':['Sterculia cauliflora','Edwardia cauliflora'],'scaphocalyx_spathacea':['Scaphocalyx spathaceus [incorrect spelling]'],'epicharis_cuneata':['Dysoxylum cauliflorum'],'colea_floribunda':['Ophiocolea floribunda','Colea cauliflora'],'ptisana_salicina':['Marattia salicina'],'sphaeropteris_medullaris':['Cyathea medullaris'],'oceaniopteris_gibba':['Blechnum gibbum'],'parahemionitis_arifolia':['Hemionitis arifolia','Mickelopteris cordata'],'schnella_guianensis':['Bauhinia guianensis']}
+SOURCE_INFO['roridula_gorgonias']['qualification']='Indirect carnivory through mutualist insects.'
+SOURCE_INFO['roridula_dentata']['qualification']='Indirect carnivory through mutualist insects.'
+SOURCE_INFO['cola_cauliflora']['qualification']='Distinct cauliflorous tree; not edible kola nuts Cola nitida or C. acuminata.'
+REVISION='botanical.b08.1'
+def geometry(spec,color,base_parts=None):
+ k=spec.key
+ if k not in DATA:return base_parts
+ v=DATA[k];a,i,c=map(C,v[3:6]);b=_Builder(color)
+ if k in GROUPS['botanical_b08_climbers']:_climber(b,k,a,i,c)
+ elif k in GROUPS['botanical_b08_carnivores']:_carnivore(b,k,a,i,c)
+ elif k in GROUPS['botanical_b08_cauliflory']:_cauliflory(b,k,a,i,c)
+ else:_fern(b,k,a,i,c)
+ if not b.parts:raise ValueError('Missing actual b08 geometry: '+k)
+ return finish(b,(.08,-.12,0))
--- before/src/decade_botanical_b09_46.py
+++ after/src/decade_botanical_b09_46.py
@@ -0,0 +1,238 @@
+"""Authored cutaway plant tissues and organelles, with illustrative stain colors."""
+from types import MappingProxyType
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_botanical_b02_46 import _Builder
+from decade_botanical_b06_46 import C,place
+
+ROWS=r'''
+plant_epidermal_pavement|표피 포장 세포|D977AC|718EB4|굽이치는 퍼즐 모양 세포벽의 두께와 안쪽의 납작한 세포핵
+plant_guard_cell_stoma|공변세포와 기공|58A787|D6B76C|서로 마주 휜 두 공변세포 사이 열린 틈과 주변의 엽록체
+plant_trichome|식물 표피 털|86B5C3|D9C4A2|표피 기부 세포 위로 가늘게 뻗어 여러 갈래로 나뉜 털
+plant_root_hair_cell|뿌리털 세포|C5A06D|86B9AF|표피 세포 한쪽에서 길게 뻗은 단세포 돌출부와 얇은 세포벽
+plant_palisade_mesophyll|책상 조직|6BA769|D1D08A|나란히 서 있는 긴 세포들과 가장자리에 모인 작은 엽록체
+plant_spongy_mesophyll|해면 조직|72ADAB|C4A8C8|불규칙한 세포들이 가지처럼 연결되고 그 사이에 남은 큰 공기 틈
+plant_collenchyma|후각 조직|B49BCA|D8B478|세포벽의 모서리가 두꺼워진 여러 각기둥 세포의 횡단면
+plant_sclerenchyma_fibers|후벽 섬유|CB9B72|85A2B6|가늘고 길며 끝이 뾰족한 두꺼운 벽과 좁은 내부 통로
+plant_sclereids|석세포|D5B577|AA809E|두꺼운 벽의 둥근 세포 안 작은 내강과 바깥으로 뻗는 벽공
+plant_xylem_vessel|물관 요소|B1819B|D8B66E|끝이 열린 굵은 관과 벽을 따라 감긴 나선형 이차벽
+plant_phloem_sieve_companion|체관과 동반 세포|7AA9C4|CFA385|구멍 난 체판으로 이어진 관 옆의 가늘고 핵이 있는 동반 세포
+plant_vascular_cambium|관다발 형성층|9E81B7|AFC47C|서로 좁고 납작한 분열 세포가 방사 방향으로 이어진 띠
+plant_cork_tissue|코르크 조직|C39668|D9C394|여러 층의 빈 다각형 세포가 어긋나 쌓인 두꺼운 보호 조직
+plant_aerenchyma|통기 조직|73B4B0|D6C082|얇은 세포벽 격벽이 넓은 공기 통로를 둘러싼 입체 격자
+plant_endodermis_casparian|내피와 카스파리선|BE8DAE|8CB39D|원형으로 모인 내피 세포의 방사벽을 가로지르는 연속된 띠
+plant_resin_duct|수지관|CDA75F|86A8BC|큰 중앙 분비 통로를 둘러싼 방사형 분비 세포와 내부 수지
+plant_laticifer|유관|7DA9A0|DBC9A4|우윳빛 내용물이 차 있는 길고 가늘게 분지한 분비 관
+plant_cystolith|낭상체|91B8C0|D2B880|표피의 큰 세포 안에서 짧은 자루에 매달린 울퉁불퉁한 무기질 덩어리
+plant_bulliform_cells|기동 세포|C49BC6|8BAAB9|작은 표피 세포 사이에 부채꼴로 모인 크고 얇은 벽의 세포
+plant_lenticel|피목|AB875E|D5B4A0|코르크 표면의 돌출된 타원 구멍과 성긴 충전 세포 사이 틈
+plant_chloroplast|엽록체|67A67F|DAC46F|잘라 연 막 안에 여러 층으로 쌓인 그라나와 연결 막
+plant_cell_wall|식물 세포벽|7BA6BA|D3B1C6|서로 다른 방향으로 놓인 미세 섬유층과 바깥쪽 중엽의 단면
+plant_plasmodesmata|원형질 연락사|C18FAF|84B7AC|이웃한 두 세포벽을 관통하는 가는 통로 안 중심 소관
+plant_central_vacuole|중앙 액포|9B82C1|D4B478|안쪽이 크게 빈 막 주머니와 가장자리의 얇은 세포질 층
+plant_nucleus|식물 세포핵|C47C9D|8CB3BA|핵공이 있는 이중 막의 절개면과 진한 인·안쪽 염색질
+plant_mitochondrion|미토콘드리아|C99168|98B7AC|길쭉한 외막 절개 안에서 여러 번 접혀 들어간 내막의 크리스타
+plant_golgi|골지체|7C9DBB|D0A58C|곡면 납작주머니가 쌓이고 양끝에서 작은 소낭이 떨어지는 구조
+plant_rough_er|거친면 소포체|A48CBD|D4BB7A|연결된 막 주머니 표면에 작은 리보솜이 붙은 입체 그물
+plant_cell_plate_phragmoplast|세포판과 격막형성체|80ABA8|D09BB3|두 세포 영역 사이 중앙에 모이는 소낭과 양쪽 미세소관 배열
+plant_shoot_apical_meristem|줄기 정단 분열 조직|85AD74|D4AA79|작은 세포가 층을 이룬 둥근 생장점과 양옆의 어린 잎 원기
+'''
+DATA={}
+for row in ROWS.strip().splitlines():
+    key,name,main,secondary,feature=row.split('|');assert key not in DATA
+    DATA[key]=(name,main,secondary,feature)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_botanical_b09_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
+COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
+FEATURES=MappingProxyType({k:v[3] for k,v in DATA.items()})
+SUBJECT_THEMES=MappingProxyType({k:'plant_microstructure' for k in DATA})
+EVENT_KINDS={}
+SOURCE_INFO={k:{'kind':'authored_anatomical_interpretation','topic_fit':v[3],
+    'source':'47차 자체 제작 식물 미세 구조 메시','license':'프로젝트 라이선스',
+    'references':['https://openstax.org/books/biology-2e/pages/30-1-the-plant-body','https://openstax.org/books/biology-2e/pages/30-2-stems','https://openstax.org/books/biology-2e/pages/4-3-eukaryotic-cells','https://mmegias.webs.uvigo.es/1-vegetal/guiada_v_secretor.php?tema=b'],
+    'visual_convention':'조직을 구별하기 위한 모형·염색 표현의 색입니다. 모든 식물의 실제 자연색·상대 크기나 전자현미경 사진을 그대로 재현한 것이 아닙니다.'} for k,v in DATA.items()}
+
+def shell(b,p,s,color):
+    pts=[];ix=[];nt=35;nf=19
+    for j in range(nf):
+        f=.025+(math.pi-.05)*j/(nf-1)
+        for i in range(nt):
+            t=.8*math.pi+1.4*math.pi*i/(nt-1)
+            pts.append((p[0]+s[0]*math.sin(f)*math.cos(t),p[1]+s[1]*math.cos(f),p[2]+s[2]*math.sin(f)*math.sin(t)))
+    for j in range(nf-1):
+        for i in range(nt-1):o=j*nt+i;ix.extend((o,o+1,o+nt,o+1,o+nt+1,o+nt))
+    b.mesh(pts,ix,color)
+
+def pipe(b,p,r,h,th,color,sides=32):
+    from calendar_renderer import lathe
+    b.add(lathe([(r,-h/2),(r,h/2),(r-th,h/2),(r-th,-h/2),(r,-h/2)],sides),p,color)
+
+def rim_box(b,p,s,color):
+    x,y,z=p;w,h,d=s;t=min(s)*.12
+    b.box((x,y-h/2,z),(w,t,d),color);b.box((x,y,z-d/2),(w,h,t),color)
+    b.box((x-w/2,y,z),(t,h,d),color);b.box((x+w/2,y,z),(t,h,d),color)
+
+def cell_outline(b,points,c,r=1.2):b.tube(points,r,c,True)
+
+def cisterna(b,y,width,depth,color):
+    xs=np.linspace(-width/2,width/2,25);pts=[];ix=[];n=len(xs)
+    for height in (-1.2,1.2):
+        for z in (-depth/2,depth/2):pts.extend((x,y+5*(1-(2*x/width)**2)+height,z) for x in xs)
+    for j in range(n-1):
+        for first,last in ((0,n),(2*n,3*n),(0,2*n),(n,3*n)):
+            a=first+j;c=last+j;ix.extend((a,a+1,c,a+1,c+1,c))
+    for j in (0,n-1):ix.extend((j,n+j,2*n+j,n+j,3*n+j,2*n+j))
+    b.mesh(pts,ix,color)
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key;name,aa,ss,feature=DATA[k];a=C(aa);s=C(ss);d=C('65546D');w=C('E2DDC4');g=C('548A69');b=_Builder(a)
+    if k=='plant_epidermal_pavement':
+        polygon=[(-27,-19),(-12,-25),(-12,-13),(-1,-11),(5,-22),(22,-20),(23,-8),(13,-7),(13,7),(29,9),(25,24),(10,25),(8,14),(-5,16),(-10,28),(-25,21),(-17,10),(-23,2),(-33,1),(-31,-9),(-20,-10),(-19,-18)]
+        for z,c in ((-3,s),(3,a)):cell_outline(b,[(x,y,z) for x,y in polygon],c,1.8)
+        for x,y in polygon[::3]:b.tube([(x,y,-3),(x,y,3)],.6,a)
+        b.ball((0,2,1),(7,9,2),d);b.ball((1,3,3),(2,2,1),s)
+    elif k=='plant_guard_cell_stoma':
+        for sign in (-1,1):
+            pts=[(sign*(8+9*math.sin(t)),24*math.cos(t),0) for t in np.linspace(0,math.pi,27)]
+            b.tube(pts,5,a);b.tube([(sign*(8+7*math.sin(t)),21*math.cos(t),4) for t in np.linspace(0,math.pi,25)],1.2,s)
+            for t in (.45,.9,1.4,1.9,2.5):b.ball((sign*(8+9*math.sin(t)),24*math.cos(t),5),(2,2,1.5),g)
+    elif k=='plant_trichome':
+        b.box((0,-29,0),(46,5,31),s);b.ball((0,-24,0),(9,6,9),a)
+        b.tube([(0,-23,0),(0,-7,0),(-3,14,0),(-1,36,0)],1.8,a)
+        for p,q in (((-2,3,0),(-23,24,2)),((-2,9,0),(22,29,0)),((0,-8,0),(18,4,-7))):b.tube([p,((p[0]+q[0])*.6,(p[1]+q[1])*.5,0),q],1.5,a)
+    elif k=='plant_root_hair_cell':
+        rim_box(b,(-17,-3,0),(23,38,23),a);b.ball((-18,-9,1),(4,5,3),d)
+        b.tube([(-4,4,1),(9,5,1),(22,14,1),(31,29,0),(36,36,-3)],3,s)
+        b.tube([(-4,4,3),(9,5,3),(22,14,3),(31,29,2),(36,36,-1)],.7,w)
+    elif k=='plant_palisade_mesophyll':
+        for j in range(7):
+            x=(j%4)*14-22;z=(j//4)*17-8;pipe(b,(x,0,z),5.5,48,1,a)
+            for y in (-16,-6,5,15):b.ball((x+3.6,y,z+2),(1.3,2.2,1.2),g)
+        b.box((0,27,0),(62,3,38),s)
+    elif k=='plant_spongy_mesophyll':
+        nodes=[(-26,-17,-2),(-4,-26,3),(23,-17,-5),(-19,9,1),(10,4,5),(25,24,-2),(-10,29,0)]
+        for x,y,z in nodes:b.ball((x,y,z),(8,7,6),a);b.ball((x+1,y+1,z+5),(2,2,1),s)
+        for first,last in ((0,1),(1,2),(0,3),(3,4),(4,2),(4,5),(5,6),(6,3)):b.tube([nodes[first],nodes[last]],2.8,a)
+    elif k=='plant_collenchyma':
+        for x,z in ((-15,-12),(10,-12),(-15,13),(10,13)):
+            rim_box(b,(x,0,z),(23,43,23),a)
+            for dx,dz in ((-10,-10),(-10,10),(10,-10),(10,10)):b.tube([(x+dx,-22,z+dz),(x+dx,22,z+dz)],2.5,s)
+    elif k=='plant_sclerenchyma_fibers':
+        for j,(x,z,h) in enumerate(((-16,0,58),(0,-7,72),(16,2,62))):
+            b.profile([(.4,-h/2),(4,-h*.27),(4,h*.25),(.4,h/2),(.7,h*.24),(1,h*.15),(1,-h*.15),(.4,-h/2)],(x,0,z),a)
+            b.tube([(x+2,-h*.28,z+2),(x+2,h*.27,z+2)],.6,s)
+    elif k=='plant_sclereids':
+        shell(b,(0,0,0),(28,25,23),a);shell(b,(0,0,0),(19,17,15),s);b.ball((0,0,-3),(8,7,6),d)
+        for t in np.linspace(0,math.tau,12,endpoint=False):b.tube([(8*math.cos(t),7*math.sin(t),2),(23*math.cos(t),21*math.sin(t),7)],.8,w)
+    elif k=='plant_xylem_vessel':
+        pipe(b,(0,0,0),17,66,2,a)
+        pts=[(18*math.cos(t),-30+60*t/(7*math.tau),18*math.sin(t)) for t in np.linspace(0,7*math.tau,220)]
+        b.tube(pts,1.5,s);b.ring((0,-22,0),16,1.2,s)
+    elif k=='plant_phloem_sieve_companion':
+        pipe(b,(-10,0,0),13,62,1.4,a);b.ring((-10,0,0),12,1.2,s)
+        for x in (-17,-10,-3):b.tube([(x,0,-10),(x,0,10)],.65,w)
+        for z in (-7,0,7):b.tube([(-20,0,z),(0,0,z)],.65,w)
+        shell(b,(15,0,0),(8,26,8),s);b.ball((15,2,2),(4,7,4),d)
+        for y in (-15,0,15):b.tube([(3,y,0),(8,y,0)],.8,s)
+    elif k=='plant_vascular_cambium':
+        for j in range(6):
+            for n in range(4):b.box((-24+j*9,-18+n*12,(j%2)*3),(7,10,17),a if n%2 else s)
+        for j in range(6):b.ball((-24+j*9,-1,10),(1.5,2,1),d)
+    elif k=='plant_cork_tissue':
+        for layer in range(3):
+            for j in range(7):
+                t=j*math.tau/6;rad=0 if j==6 else 19;x=rad*math.cos(t);z=rad*math.sin(t);r=9
+                from calendar_renderer import lathe
+                b.add(lathe([(r,-4),(r,4),(r-1.6,4),(r-1.6,-4),(r,-4)],6),(x,-10+layer*10,z),a if layer%2 else s)
+    elif k=='plant_aerenchyma':
+        nodes=[(x,y,z) for x in (-22,0,22) for y in (-20,2,24) for z in (-12,12)]
+        for p in nodes:b.ball(p,(2.2,2.2,2.2),s)
+        for p in nodes:
+            for q in nodes:
+                delta=np.abs(np.array(q)-p)
+                if sum(delta>0)==1 and 0<sum(delta)<=24 and p<q:
+                    mid=(np.array(p)+q)/2;mid[2]+=1.8*math.sin(sum(p)*.3);b.tube([p,tuple(mid),q],1.1,a)
+    elif k=='plant_endodermis_casparian':
+        for j in range(12):
+            t=j*math.tau/12;x=23*math.cos(t);z=23*math.sin(t);b.box((x,0,z),(10,24,10),a,angle=-t)
+            b.tube([(x,-11,z),(x,11,z)],1.5,s)
+        b.ring((0,0,0),23,1.2,C('B36667'));b.ring((0,0,0),12,1,w)
+    elif k=='plant_resin_duct':
+        for j in range(10):
+            t=j*math.tau/10;x=23*math.cos(t);z=23*math.sin(t);b.ball((x,0,z),(7,21,7),s);b.ball((x,5,z+3),(2,3,2),d)
+        pipe(b,(0,0,0),16,43,1.2,a);b.profile([(0,-19),(13,-19),(13,-5),(0,-5)],color=a)
+    elif k=='plant_laticifer':
+        paths=[[(0,-36,0),(0,-12,0),(-2,10,0),(0,37,0)],[(-1,-7,0),(-18,8,0),(-29,25,0)],[(-2,7,0),(18,15,0),(28,31,1)],[(0,-20,0),(19,-12,6),(30,-1,9)]]
+        for pts in paths:b.tube(pts,3.6,a);b.tube([(x,y,z+2.5) for x,y,z in pts],1.3,w)
+    elif k=='plant_cystolith':
+        rim_box(b,(0,0,0),(58,50,34),a);b.tube([(0,23,0),(0,9,0)],2,s)
+        for j in range(37):
+            t=j*2.399;u=(j%9)/8-.5;rr=10*math.sqrt(max(.1,1-4*u*u));b.ball((rr*math.cos(t),-4+24*u,rr*math.sin(t)),(4,4,4),w if j%3 else s)
+    elif k=='plant_bulliform_cells':
+        for j,h in enumerate((18,31,43,31,18)):
+            q=_Builder(a);q.profile([(1,-21),(4,-20),(8,-21+h),(6,-17+h),(3,-19),(1,-21)],color=a if j%2 else s)
+            place(b,q,(-24+j*12,0,0),(0,0,(2-j)*.16))
+        b.box((0,-25,0),(66,4,24),s)
+    elif k=='plant_lenticel':
+        for side in (-1,1):
+            b.box((side*21,-6,0),(19,11,50),a)
+            for j in range(4):b.box((side*(16+j*3),1+j*.7,0),(5,4,43-j*5),s)
+        for j in range(15):
+            t=j*2.4;rr=math.sqrt((j+.5)/15);b.ball((9*rr*math.cos(t),2+(j%3)*3,19*rr*math.sin(t)),(2.5,2,3.5),s)
+    elif k=='plant_chloroplast':
+        shell(b,(0,0,0),(34,18,24),a)
+        for x,z in ((-18,-5),(-3,8),(14,-5)):
+            for j in range(5):b.profile([(0,-1),(7,-1),(7,1),(0,1)],(x,-8+j*3,z),g)
+        for y in (-5,1,7):b.tube([(-18,y,-5),(-3,y,8),(14,y,-5)],.7,s)
+    elif k=='plant_cell_wall':
+        for layer in range(4):
+            y=-9+layer*6;b.box((0,y,-2),(57,2,37),a if layer%2 else s)
+            for j in range(7):
+                offset=-24+j*8
+                if layer%2:b.tube([(-26,y+2,offset*.55),(26,y+2,offset*.55)],.7,w)
+                else:b.tube([(offset,y+2,-18),(offset,y+2,18)],.7,w)
+    elif k=='plant_plasmodesmata':
+        for x,c in ((-10,a),(10,s)):
+            for lo,hi in ((-26,-18),(-10,-4),(4,11),(19,26)):b.box((x,(lo+hi)/2,0),(5,hi-lo,44),c)
+        for y,z in ((-14,-10),(0,8),(15,-8)):
+            q=_Builder(a);pipe(q,(0,0,0),4,28,1,w);place(b,q,(0,y,z),(0,0,math.pi/2));b.tube([(-24,y,z),(24,y,z)],1,d)
+    elif k=='plant_central_vacuole':
+        shell(b,(0,0,0),(27,34,20),a);shell(b,(0,0,0),(25,32,18),s)
+        b.tube([(-20,-16,8),(-23,0,9),(-16,23,8)],2.5,w);b.ball((-20,11,10),(4,6,3),d)
+    elif k=='plant_nucleus':
+        shell(b,(0,0,0),(27,27,25),a);shell(b,(0,0,0),(24,24,22),s);b.ball((-3,-1,-2),(9,10,9),d)
+        for j in range(6):
+            t=j*math.tau/6;b.ring((18*math.cos(t),18*math.sin(t),-19),2.8,.7,w,axis='z')
+        b.tube([(-16,-9,3),(-7,15,3),(9,10,2),(16,-13,2),(-8,-16,3)],1.3,a)
+    elif k=='plant_mitochondrion':
+        shell(b,(0,0,0),(35,16,18),a)
+        for j in range(7):
+            x=-25+j*8;b.tube([(x,-10,-5),(x,9,-5),(x+3,12,2),(x+5,4,8),(x+5,-9,5)],1.6,s)
+    elif k=='plant_golgi':
+        for j in range(6):cisterna(b,-17+j*7,54-abs(j-2)*2,24,a if j%2 else s)
+        for x,y,z in ((-31,24,0),(31,13,0),(-34,-19,4),(32,-29,0),(28,28,5)):b.ball((x,y,z),(4,4,4),s)
+    elif k=='plant_rough_er':
+        for j in range(4):
+            yy=-20+j*13;cisterna(b,yy,50,27,a)
+            for x in (-20,-8,5,19):
+                for z in (-8,7):b.ball((x,yy+5*(1-(x/25)**2)+2,z),(1.4,1.4,1.4),d)
+            if j<3:b.tube([(23,yy+3,7),(29,yy+9,4),(23,yy+16,7)],2.3,s)
+        b.tube([(-27,-20,0),(-31,-7,0),(-27,6,0),(-31,19,0)],2.5,s)
+    elif k=='plant_cell_plate_phragmoplast':
+        b.box((0,0,-3),(23,2,18),s)
+        for j in range(12):
+            t=j*math.tau/12;x=25*math.cos(t);z=19*math.sin(t);b.tube([(x,-27,z),(x*.78,-3,z*.78)],.8,a);b.tube([(x,27,z),(x*.78,3,z*.78)],.8,a)
+        for j in range(13):t=j*2.399;rr=math.sqrt((j+.5)/13);b.ball((19*rr*math.cos(t),j%2*3,14*rr*math.sin(t)),(2,2,2),s)
+    elif k=='plant_shoot_apical_meristem':
+        for layer in range(4):
+            radius=23-layer*5;n=max(4,12-layer*2)
+            for j in range(n):t=j*math.tau/n;b.ball((radius*math.cos(t),-12+layer*8,radius*math.sin(t)),(5,4,5),a if layer%2 else s)
+        b.ball((0,19,0),(5,4,5),a)
+        for side in (-1,1):
+            q=_Builder(g);q.blade((0,0,0),-side*.55,6,31,g,6);place(b,q,(side*22,-17,0),(0,0,-side*.35))
+    else:raise KeyError(k)
+    parts=b.finish(.16);xyz=np.concatenate([v[:,:3] for (v,_),*rest in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo)
+    result=[]
+    for (v,ix),co,m,r in parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),co,m,.58))
+    return result
--- before/src/decade_botanical_b10_46.py
+++ after/src/decade_botanical_b10_46.py
@@ -0,0 +1,260 @@
+"""Thirty-one separately composed storage-bodied plants, one species per genus."""
+from types import MappingProxyType
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_botanical_b02_46 import _Builder
+from decade_botanical_b06_46 import C as _hex_color,place
+def C(value):return _hex_color(value.lstrip('#'))
+
+ROWS=r'''
+dioscorea_elephantipes|디오스코레아 엘레판티페스|A58960|608864|거북 등처럼 갈라진 낮고 둥근 덩이줄기 위의 가는 덩굴과 작은 심장형 잎
+bowiea_volubilis|보위에아 볼루빌리스|9EBA6A|4E9467|매끈한 녹색 구근의 겹친 비늘과 위로 넓게 퍼지는 가는 녹색 가지
+cyphostemma_juttae|키포스테마 유타에|D2C4A3|78988F|짧고 굵은 밝은 줄기와 종잇장처럼 벗겨지는 껍질·푸른빛 세 갈래 잎
+pachypodium_lamerei|파키포디움 라메레이|9CABA4|4F8B65|긴 회색 기둥의 세 갈래 가시 마디와 꼭대기의 좁고 긴 잎 다발
+adenium_obesum|아데니움 오베숨|B8A68B|D7759A|뿌리 쪽이 넓어진 짧은 몸통과 끝에 잎·분홍 꽃이 모이는 가지
+fockea_edulis|포케아 에둘리스|C2B49C|7C9B60|두툼한 밝은 저장 뿌리에서 꼬여 오르는 줄기와 마주난 작은 타원 잎
+stephania_pierrei|스테파니아 피에레이|AA8D68|73A986|둥글고 거친 덩이뿌리 위 한 줄기에서 방패처럼 펼쳐진 둥근 잎
+tylecodon_paniculatus|틸레코돈 파니쿨라투스|C5AA71|8FB578|노란빛 껍질이 벗겨지는 굵은 갈래 줄기와 다육질 잎·붉은 꽃대
+brighamia_insignis|브리그하미아 인시그니스|8EA57B|5E925F|길고 매끈하게 부푼 줄기 꼭대기에 넓은 잎 로제트와 긴 연노랑 꽃
+dorstenia_gigas|도르스테니아 기가스|BEB09E|77946A|굵은 회색 병 모양 줄기가 여러 짧은 가지로 갈라지고 끝에 잎이 모인 형상
+adenia_globosa|아데니아 글로보사|9CA476|85996C|큰 구형 저장 몸체와 위쪽으로 뻗는 길고 뾰족한 녹색 가시 가지
+gerrardanthus_macrorhizus|게라르단투스 마크로리주스|A99D7C|63986E|넓고 납작한 저장 몸체와 여러 갈래로 뻗은 덩굴·갈라진 잎
+sinningia_leucotricha|시닝기아 레우코트리카|A48B73|CDD2C6|거친 덩이줄기 위 은빛 털에 덮인 네 잎과 가늘고 붉은 관상 꽃
+ibervillea_sonorae|이베르빌레아 소노라에|D0BE97|759D70|거의 구형인 밝은 저장 몸체와 뻗는 덩굴·깊게 갈라진 작은 잎
+pachycormus_discolor|파키코르무스 디스콜로르|BC9275|98B484|두꺼운 짧은 몸통에서 벌어지는 붉은 잔가지와 벗겨지는 담색 껍질
+raphionacme_flanaganii|라피오나크메 플라나가니|B8AA90|6D9879|매끈한 긴 저장 뿌리와 위의 가는 줄기·마주난 잎·작은 별형 꽃
+pseudobombax_ellipticum|프세우도봄박스 엘립티쿰|9DA27D|D995B5|굵게 부푼 녹색 줄기 위의 손바닥 잎과 긴 수술이 퍼지는 분홍 꽃
+jatropha_cathartica|자트로파 카타르티카|C8B49F|D37665|둥근 저장 뿌리 위 짧은 줄기와 깊게 갈라진 잎·작은 붉은 꽃송이
+brachychiton_rupestris|브라키키톤 루페스트리스|BFA78B|7C9F6F|크게 부푼 병 모양 주간과 위쪽에서 갈라지는 가는 가지·좁은 잎
+uncarina_grandidieri|운카리나 그란디디에리|C0AB8B|DFBF61|굵은 기부 위 넓고 얕게 갈라진 잎과 노란 깔때기 꽃
+bursera_fagaroides|부르세라 파가로이데스|C6B89D|82996B|짧고 굽은 두꺼운 몸통·얇게 벗겨지는 껍질과 작은 깃꼴 잎
+operculicarya_decaryi|오페르쿨리카리아 데카리|9F9987|699265|울퉁불퉁한 넓은 기부에서 뻗는 지그재그 가지와 아주 작은 겹잎
+sesamothamnus_lugardii|세사모탐누스 루가르디|C4B77D|E3D5B8|기부가 굵은 여러 줄기와 가시가 있는 잔가지·길게 굽은 연한 꽃
+moringa_ovalifolia|모링가 오발리폴리아|D0C9B3|7FA58A|은회색의 굵은 몸통과 아래로 늘어지는 두 번 갈라진 겹잎
+didierea_madagascariensis|디디에레아 마다가스카리엔시스|A5AA99|839E76|두꺼운 직립 줄기에 모인 긴 가시 묶음과 그 사이의 좁은 잎
+alluaudia_procera|알루아우디아 프로케라|B8BFA9|8AB07C|마디마다 둥근 잎 쌍과 짧은 가시가 교대로 달린 여러 곧은 줄기
+fouquieria_columnaris|푸키에리아 콜룸나리스|D0B994|7B9467|기부가 넓고 끝으로 가늘어지는 높은 원뿔 줄기와 짧은 수평 잔가지
+othonna_herrei|오톤나 헤레이|AD9D87|A0B7A0|잎자국이 혹처럼 솟은 짧고 굵은 가지 끝의 주걱형 잎과 노란 꽃
+mestoklema_tuberosum|메스토클레마 투베로숨|C8AC87|97A48C|여러 덩이뿌리와 그 위의 잘게 갈라진 목질 줄기·가는 다육질 잎
+pyrenacantha_malvifolia|피레나칸타 말비폴리아|B4A081|7EA178|크고 불규칙한 저장 몸체 위에서 꼬이는 덩굴과 넓게 갈라진 잎
+pterodiscus_speciosus|프테로디스쿠스 스페키오수스|B9A084|BB7FA5|배 모양 저장 뿌리와 짧은 줄기·홈이 있는 잎·붉은 보라색 나팔 꽃
+'''
+DATA={}
+for row in ROWS.strip().splitlines():
+    k,n,a,s,f=row.split('|');assert k not in DATA;DATA[k]=(n,a,s,f)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_botanical_b10_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
+COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
+FEATURES=MappingProxyType({k:v[3] for k,v in DATA.items()})
+SUBJECT_THEMES=MappingProxyType({k:'storage_bodied_plants' for k in DATA})
+EVENT_KINDS={}
+SOURCE_INFO={k:{'kind':'authored_botanical_storage_structure','topic_fit':v[3],'source':'47차 자체 제작 수분 저장 식물 메시','license':'프로젝트 라이선스','scientific_name':k.replace('_',' ').capitalize(),'references':['https://api.gbif.org/v1/species/match?name='+k.replace('_','%20')+'&strict=true','https://pza.sanbi.org/dioscorea-elephantipes','https://pza.sanbi.org/bowiea-volubilis','https://pza.sanbi.org/moringa-ovalifolia','https://biodiversityadvisor.sanbi.org/search/detail/f915f6af-21ed-487f-86a0-ff8b4f1f7f0a'],'visual_convention':'식별 구조를 강조한 픽셀 모형입니다. 땅속 저장기관은 비교를 위해 노출합니다. 서로 다른 생장 시기의 잎·꽃을 함께 설명할 수 있으며 실제 크기 비율이나 현지 3월의 개화 상태를 뜻하지 않습니다.'} for k,v in DATA.items()}
+
+GREEN=C('#6E976B');DARK=C('#456F55');WOOD=C('#877057');WHITE=C('#E1DCCF');PINK=C('#D57E9F');YELLOW=C('#D9BF65')
+def stem(b,points,r=1,c=GREEN):b.tube(points,r,c)
+def leaf(b,p,w=5,l=12,a=0,c=GREEN,curl=2):b.blade(p,a,w,l,c,curl)
+def roundleaf(b,p,r,c=GREEN):
+    b.ball(p,(r,r*.86,.8),c)
+    for t in np.linspace(0,math.tau,7)[:-1]:b.tube([p,(p[0]+r*.8*math.cos(t),p[1]+r*.72*math.sin(t),p[2]+1)],.15,DARK)
+def lobes(b,p,r=9,n=5,c=GREEN):
+    for j in range(n):leaf(b,p,r*.22,r,(j-(n-1)/2)*.5,c,1)
+def feather(b,p,l=20,c=GREEN):
+    x,y,z=p;stem(b,[(x,y,z),(x+l*.7,y+l*.4,z)],.4,WOOD)
+    for j in range(1,6):
+        q=(x+l*.12*j,y+l*.07*j,z)
+        leaf(b,q,l*.1,l*.26,-.8,c,1);leaf(b,q,l*.1,l*.26,-2,c,1)
+def blossom(b,p,c=PINK,r=6,n=5):b.flower(p,n,r*.35,r,c,1,eye=True)
+def fan(b,p,count=5,w=3,l=14,c=GREEN):
+    for j in range(count):leaf(b,p,w,l,(j-(count-1)/2)*.42,c,2)
+def bark(b,p,rx,ry,rz,n=20,c=WOOD):
+    for j in range(n):
+        t=j*2.4;v=(j+.5)/n;h=1-2*v;s=math.sqrt(max(0,1-h*h));b.ball((p[0]+rx*s*math.cos(t),p[1]+ry*h,p[2]+rz*s*math.sin(t)),(1.5,2,1.1),c)
+def vines(b,start,paths):
+    for points in paths:stem(b,[start,*points],.8,WOOD)
+
+def geometry(spec,color,base_parts=None):
+    n,a,s,f=DATA[spec.key];A=C('#'+a);S=C('#'+s);b=_Builder(A);k=spec.key
+    if k=='dioscorea_elephantipes':
+        b.ball((0,-14,0),(25,17,22),WOOD)
+        for row in range(5):
+            low=-1.35+row*.53;high=low+.49
+            for j in range(11):
+                start=j*math.tau/11+row*.22+.025;end=start+math.tau/11-.05
+                def pt(t,f,raised=1):return (25*raised*math.cos(f)*math.cos(t),-14+17*raised*math.sin(f),22*raised*math.cos(f)*math.sin(t))
+                center=pt((start+end)/2,(low+high)/2,1.025)
+                outline=[pt(start,low),pt(end,low),pt(end,high),pt(start,high)]
+                b.mesh([center,*outline],[0,1,2,0,2,3,0,3,4,0,4,1],A)
+        stem(b,[(0,2,0),(2,15,0),(-4,26,0),(7,34,0)],.8,WOOD)
+        for p,r in (((-5,18,1),5),((8,29,1),6)):
+            pts=[(p[0],p[1],p[2]+1)]
+            for t in np.linspace(0,math.tau,25)[:-1]:pts.append((p[0]+r*math.sin(t)**3,p[1]+r*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17,p[2]))
+            ix=[]
+            for j in range(24):ix.extend((0,j+1,(j+1)%24+1))
+            b.mesh(pts,ix,S)
+
+    elif k=='bowiea_volubilis':
+        b.ball((0,-18,0),(19,16,19),A)
+        for y in (-27,-22,-17,-12):b.ring((0,y,0),18*math.sqrt(max(.1,1-((y+18)/17)**2)),.5,WHITE)
+        for side in (-1,1):
+            points=[(0,-3,0),(side*4,9,0),(side*14,21,0),(side*22,30,0)];stem(b,points,.7,S)
+            for j,p in enumerate(points[1:]):stem(b,[p,(p[0]+side*13,p[1]+6,3),(p[0]+side*17,p[1]+13,1)],.45,S)
+        stem(b,[(0,-3,0),(2,16,-5),(-5,33,-3)],.7,S)
+    elif k=='cyphostemma_juttae':
+        b.profile([(0,-29),(13,-29),(15,-14),(9,9),(5,16),(0,16)],color=A)
+        for x,y in ((-16,17),(13,25),(3,35)):
+            stem(b,[(0,7,0),(x*.6,y-9,0),(x,y,0)],3,A)
+            for q in (-1,0,1):leaf(b,(x,y,0),5,14,q*.9,S,3)
+        for y in range(-21,10,7):b.box((10,y,5),(7,4,.7),WHITE,angle=.2)
+    elif k=='pachypodium_lamerei':
+        b.profile([(0,-34),(9,-34),(11,-24),(7,26),(0,29)],color=A)
+        for y in range(-26,25,6):
+            for j in range(6):
+                t=j*math.tau/6+y*.09;p=(8*math.cos(t),y,8*math.sin(t))
+                for delta,height in ((0,5),(-.14,1.5),(.14,1.5)):stem(b,[p,(13*math.cos(t+delta),y+height,13*math.sin(t+delta))],.55,WHITE)
+        for j in range(10):
+            q=_Builder(S);leaf(q,(0,0,0),2.8,28,0,S,5);place(b,q,(0,25,0),(1.12,j*math.tau/10,0))
+    elif k=='adenium_obesum':
+        b.ball((0,-18,0),(20,15,14),A)
+        for side in (-1,1):stem(b,[(side*10,-23,0),(side*17,-31,4)],4,A)
+        for x,y,z in ((-17,16,0),(15,22,1),(0,28,-3)):
+            stem(b,[(0,-9,0),(x*.5,3,z),(x,y,z)],4,A);fan(b,(x,y,z),3,3,10,GREEN);blossom(b,(x,y+6,z+4),S,8)
+    elif k=='fockea_edulis':
+        b.ball((-6,-19,0),(14,17,13),A);b.ball((9,-22,1),(10,13,11),A)
+        for j in (-1,1):
+            pts=[(0,-3,0),(j*9,9,1),(j*16,22,0),(j*9,34,-1)];stem(b,pts,1,WOOD)
+            for x,y,z in pts[1:]:leaf(b,(x,y,z),3,8,-.9,S);leaf(b,(x,y,z),3,8,.9,S)
+    elif k=='stephania_pierrei':
+        b.ball((0,-19,0),(25,17,22),A);bark(b,(0,-19,0),25,17,22,25,WOOD)
+        stem(b,[(0,-2,0),(1,12,0),(-2,28,0)],1.2,GREEN)
+        for x,y,z,r in ((-16,19,1,10),(14,26,3,12),(-3,39,0,10)):
+            stem(b,[(0,y-5,0),(x,y,z)],.7,GREEN);roundleaf(b,(x,y,z),r,S)
+    elif k=='tylecodon_paniculatus':
+        b.profile([(0,-30),(12,-30),(14,-15),(8,4),(0,8)],color=A)
+        for x,y,z in ((-18,18,0),(15,13,3),(2,27,-2)):
+            stem(b,[(0,-4,0),(x*.7,y-8,z),(x,y,z)],4,A);fan(b,(x,y,z),4,4,10,S)
+        stem(b,[(2,25,-2),(7,43,-2)],1,PINK)
+        for x in (3,9,14):b.ball((x,42,0),(1.6,4,1.6),PINK)
+        for y in (-23,-14,-5):b.box((10,y,4),(5,5,.5),WHITE,angle=.3)
+    elif k=='brighamia_insignis':
+        b.profile([(0,-32),(9,-32),(14,-20),(12,3),(8,23),(0,23)],color=A)
+        for j in range(9):
+            q=_Builder(S);leaf(q,(0,0,0),10,31,0,S,4);place(b,q,(0,21,0),(1.23,j*math.tau/9,0))
+        for x in (-9,7):stem(b,[(0,19,3),(x,27,12)],.7,GREEN);b.tube([(x,27,12),(x,34,19)],1.4,YELLOW);blossom(b,(x,35,20),YELLOW,4)
+    elif k=='dorstenia_gigas':
+        b.profile([(0,-31),(17,-31),(19,-16),(12,1),(8,15),(0,16)],color=A)
+        for x,y,z in ((-19,21,0),(17,27,-1),(3,37,1)):
+            stem(b,[(0,2,0),(x*.7,y-8,z),(x,y,z)],5,A);fan(b,(x,y,z),4,3.5,12,S)
+        for y in (-23,-14,-5,4):b.ring((0,y,0),15-(y+23)*.15,.3,WOOD)
+    elif k=='adenia_globosa':
+        b.ball((0,-17,0),(26,21,23),A)
+        for x,y,z in ((-25,18,0),(-13,35,-2),(11,39,1),(28,16,2)):
+            stem(b,[(0,1,0),(x*.55,y*.55,z),(x,y,z)],1.7,S)
+            for q in (.4,.7):stem(b,[(x*q,y*q,z),(x*q+5,y*q+5,z+2)],.7,S)
+    elif k=='gerrardanthus_macrorhizus':
+        b.ball((0,-20,0),(31,13,23),A);bark(b,(0,-20,0),30,13,22,25,WOOD)
+        for x,y,z in ((-25,15,0),(18,29,2),(4,40,-3)):
+            stem(b,[(0,-6,0),(x*.6,7,z),(x,y,z)],.9,WOOD);lobes(b,(x,y,z),10,5,S)
+    elif k=='sinningia_leucotricha':
+        b.ball((0,-23,0),(22,12,18),A);stem(b,[(0,-12,0),(0,7,0)],2.5,WOOD)
+        for ang in (-1.3,-.5,.5,1.3):leaf(b,(0,4,0),9,24,ang,S,4)
+        for x in (-6,0,7):stem(b,[(0,6,0),(x,29,2)],.9,GREEN);b.tube([(x,29,2),(x+2,36,9)],1.8,PINK)
+    elif k=='ibervillea_sonorae':
+        b.ball((0,-19,0),(24,22,22),A)
+        for y in (-29,-20,-11):b.ring((0,y,0),22*math.sqrt(max(.2,1-((y+19)/23)**2)),.4,WOOD)
+        stem(b,[(0,3,0),(-6,15,0),(7,24,0),(24,29,0)],.8,GREEN)
+        for x,y in ((-6,15),(7,24),(24,29)):lobes(b,(x,y,1),9,5,S)
+    elif k=='pachycormus_discolor':
+        b.profile([(0,-28),(19,-28),(21,-13),(10,3),(0,5)],color=A)
+        for x,y,z in ((-24,20,0),(18,28,-3),(3,32,2)):
+            stem(b,[(0,-3,0),(x*.5,10,z),(x,y,z)],3.5,A);stem(b,[(x,y,z),(x+7,y+7,z)],.9,PINK);feather(b,(x,y,z),13,S)
+        for j in range(7):b.box((9,-22+j*4,11),(5,3,.6),WHITE,angle=.3)
+    elif k=='raphionacme_flanaganii':
+        b.profile([(0,-39),(4,-37),(12,-19),(9,-1),(3,8),(0,8)],color=A)
+        stem(b,[(0,8,0),(-3,22,0),(0,35,0)],.9,GREEN)
+        for x,y in ((-3,16),(0,27)):
+            leaf(b,(x,y,0),3,12,-1,S);leaf(b,(x,y,0),3,12,1,S)
+        for x in (-6,2,8):blossom(b,(x,37,0),C('#B9A1CC'),4)
+    elif k=='pseudobombax_ellipticum':
+        b.profile([(0,-29),(17,-29),(19,-18),(10,2),(5,13),(0,13)],color=A)
+        for x,y in ((-21,25),(20,22),(0,36)):
+            stem(b,[(0,1,0),(x*.6,y-10,0),(x,y,0)],3.5,A);lobes(b,(x,y,0),13,5,GREEN)
+        for t in np.linspace(0,math.tau,32)[:-1]:stem(b,[(14,25,5),(14+12*math.cos(t),25+12*math.sin(t),8)],.3,S)
+    elif k=='jatropha_cathartica':
+        b.ball((0,-22,0),(21,17,20),A)
+        for side in (-1,1):stem(b,[(0,-5,0),(side*7,9,0),(side*18,18,0)],2,WOOD);lobes(b,(side*18,18,1),15,7,GREEN)
+        stem(b,[(0,-5,0),(0,30,-1)],1.4,GREEN)
+        for x,y in ((-6,32),(1,37),(7,31)):blossom(b,(x,y,1),S,5)
+    elif k=='brachychiton_rupestris':
+        b.profile([(0,-38),(10,-38),(15,-30),(17,-13),(13,10),(5,23),(0,23)],color=A)
+        for x,y,z in ((-17,32,0),(15,29,1),(1,41,-3)):
+            stem(b,[(0,18,0),(x,y,z)],2,WOOD);fan(b,(x,y,z),4,1.8,15,S)
+    elif k=='uncarina_grandidieri':
+        b.ball((0,-22,0),(17,16,14),A);stem(b,[(0,-16,0),(0,9,0)],6,A)
+        for x,y in ((-19,13),(17,21),(0,32)):
+            stem(b,[(0,4,0),(x,y,0)],2.6,A);lobes(b,(x,y,0),15,3,GREEN)
+        for x,y in ((-14,22),(13,31)):blossom(b,(x,y,5),S,8);b.ball((x,y,6),(2,2,1),C('#85623F'))
+    elif k=='bursera_fagaroides':
+        b.ball((-4,-19,0),(20,16,13),A);stem(b,[(-4,-12,0),(8,4,0),(-4,19,0),(-16,27,0)],5,A)
+        for x,y,z in ((-21,25,0),(7,30,1),(19,17,-1)):
+            stem(b,[(0,4,0),(x,y,z)],2,WOOD);feather(b,(x-5,y,z),15,S)
+        for j in range(8):b.box((8,-23+j*4,8),(5,3,.5),WHITE,angle=-.4)
+    elif k=='operculicarya_decaryi':
+        b.ball((0,-22,0),(24,14,18),A);bark(b,(0,-22,0),24,14,18,30,WOOD)
+        for side in (-1,1):
+            pts=[(0,-8,0),(side*8,6,0),(side*18,10,1),(side*13,25,0),(side*26,31,0)];stem(b,pts,2.4,A)
+            for p in pts[1:]:feather(b,p,10,S)
+    elif k=='sesamothamnus_lugardii':
+        for x,tilt in ((-10,-.18),(9,.15)):
+            q=_Builder(A);q.profile([(0,-25),(9,-25),(11,-9),(4,17),(0,17)],color=A);place(b,q,(x,0,0),(0,0,tilt))
+        for x,y in ((-24,29),(3,35),(25,24)):
+            stem(b,[(0,8,0),(x,y,0)],2,A);fan(b,(x,y,0),3,3,8,GREEN);stem(b,[(x,y,0),(x+7,y+2,5),(x+9,y+10,8)],1,S);blossom(b,(x+9,y+10,8),S,4)
+    elif k=='moringa_ovalifolia':
+        b.profile([(0,-34),(13,-34),(18,-19),(12,7),(5,22),(0,22)],color=A)
+        for x,y,z in ((-24,20,0),(23,25,1),(-3,38,-1)):
+            stem(b,[(0,12,0),(x,y,z)],3,A)
+            for j in range(3):feather(b,(x+j*3,y-j*5,z),12,S)
+    elif k=='didierea_madagascariensis':
+        b.profile([(0,-38),(9,-38),(10,-17),(7,15),(3,35),(0,35)],color=A)
+        for y in range(-30,30,7):
+            for j in range(6):
+                t=j*math.tau/6+y*.05;p=(8*math.cos(t),y,8*math.sin(t))
+                for delta,height in ((-.13,-1),(-.04,2),(.06,4),(.15,1)):stem(b,[p,(17*math.cos(t+delta),y+height,17*math.sin(t+delta))],.45,WHITE)
+                if j%2==0:leaf(b,p,1.5,12,-t,S,1)
+    elif k=='alluaudia_procera':
+        for x,z,h in ((-13,0,19),(3,-2,36),(16,1,28)):
+            stem(b,[(x,-33,z),(x-2,-6,z),(x,h,z)],3.8,A)
+            for y in range(-23,h,6):
+                for side in (-1,1):b.ball((x+side*5,y,z),(3,4.5,1.3),S);stem(b,[(x,y+3,z),(x+side*8,y+5,z)],.4,WHITE)
+    elif k=='fouquieria_columnaris':
+        b.profile([(0,-43),(12,-43),(13,-30),(8,0),(4,29),(1,44),(0,44)],color=A)
+        for y in range(-30,35,5):
+            r=12-(y+30)*.12
+            for j in range(5):
+                t=j*math.tau/5+y*.09;stem(b,[(r*math.cos(t),y,r*math.sin(t)),((r+7)*math.cos(t),y+1,(r+7)*math.sin(t))],.6,WOOD)
+                b.ball(((r+5)*math.cos(t),y+2,(r+5)*math.sin(t)),(1.5,2,1),S)
+    elif k=='othonna_herrei':
+        for x,y,z in ((-9,0,0),(12,7,1),(0,23,-1)):
+            stem(b,[(0,-29,0),(x,y,z)],5,A)
+            for j in range(8):t=j*2.4;b.ball((x+5*math.cos(t),y-j*3,z+5*math.sin(t)),(2.4,2,2),WOOD)
+            fan(b,(x,y,z),5,3,12,S)
+        stem(b,[(1,23,-1),(10,42,0)],.6,GREEN);blossom(b,(10,42,0),YELLOW,5,n=9)
+    elif k=='mestoklema_tuberosum':
+        for x,y,z in ((-14,-27,0),(0,-24,3),(13,-28,-2)):b.ball((x,y,z),(8,13,7),A)
+        for x,y,z in ((-24,19,0),(-8,30,-2),(11,33,2),(26,16,0)):
+            stem(b,[(0,-14,0),(x*.4,5,z),(x,y,z)],1.7,WOOD)
+            for j in (-1,0,1):leaf(b,(x,y,z),1.2,11,j*.8,S,1)
+    elif k=='pyrenacantha_malvifolia':
+        b.ball((-6,-21,0),(24,16,20),A);b.ball((16,-17,0),(15,15,17),A);bark(b,(0,-20,0),28,15,19,30,WOOD)
+        stem(b,[(0,-3,0),(-10,9,0),(-4,24,1),(15,36,0)],1,GREEN)
+        for x,y,z in ((-14,10,1),(-4,24,1),(15,36,0)):lobes(b,(x,y,z),13,5,S)
+    elif k=='pterodiscus_speciosus':
+        b.profile([(0,-34),(4,-32),(13,-20),(11,-6),(3,3),(0,3)],color=A);stem(b,[(0,3,0),(0,22,0)],2,GREEN)
+        for x,y in ((-2,6),(1,14)):
+            for side in (-1,1):q=_Builder(GREEN);q.blade((0,0,0),side*.9,3,17,GREEN,1,3);place(b,q,(x,y,0))
+        for x,y in ((-9,24),(9,31)):
+            stem(b,[(0,19,0),(x,y,7)],1,S);blossom(b,(x,y,9),S,9);b.ball((x,y,10),(2,2,1),C('#73384B'))
+    else:raise KeyError(k)
+    parts=b.finish(.16);xyz=np.concatenate([v[:,:3] for (v,_),*rest in parts]);center=(xyz.min(0)+xyz.max(0))/2;scale=69/max(xyz.max(0)-xyz.min(0));result=[]
+    for (v,ix),co,m,r in parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),co,m,r))
+    return result
--- before/src/decade_nature46.py
+++ after/src/decade_nature46.py
@@ -0,0 +1,902 @@
+"""Curated natural subjects: explicit proportions and diagnostic anatomical parts.
+
+Stylized sculptural studies, not zoological reference reconstructions.  No palette
+permutations, artificial numbered subjects, or taxonomic aliases are registered.
+"""
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from calendar_renderer import sphere_mesh, box, lathe, _transformed
+from fruit_surface import surface_tube
+
+# key, Korean name, length, leg length, neck length, ears, diagnostic structure
+MAMMALS = [
+('elephant','코끼리',23,12,3,8,'trunk'),('giraffe','기린',18,22,24,3,'ossicone'),
+('rhinoceros','코뿔소',27,9,2,3,'rhino'),('hippopotamus','하마',28,6,1,2,'hippo'),
+('camel','쌍봉낙타',23,18,13,3,'camel'),('dromedary','단봉낙타',25,20,13,3,'dromedary'),
+('llama','라마',18,16,15,6,'llama'),('alpaca','알파카',17,12,12,4,'fleece'),
+('horse','말',25,18,10,4,'mane'),('zebra','얼룩말',22,16,9,4,'zebra'),
+('donkey','당나귀',21,14,7,8,'donkey'),('tapir','맥',24,9,2,3,'tapir'),
+('bison','들소',27,12,2,3,'bison'),('muskox','사향소',24,8,2,2,'muskox'),
+('yak','야크',25,10,2,3,'yak'),('water_buffalo','물소',27,12,3,4,'buffalo'),
+('moose','말코손바닥사슴',23,19,8,5,'moose'),('reindeer','순록',22,15,7,4,'antler'),
+('gazelle','가젤',17,18,9,5,'gazelle'),('ibex','아이벡스',18,15,5,4,'ibex'),
+('bighorn','큰뿔양',20,12,4,3,'ram'),('warthog','혹멧돼지',21,9,2,4,'tusk'),
+('boar','멧돼지',23,9,2,3,'boar'),('anteater','큰개미핥기',26,8,1,2,'anteater'),
+('aardvark','땅돼지',22,8,3,8,'aardvark'),('armadillo','아르마딜로',21,4,1,2,'armor'),
+('pangolin','천산갑',21,5,1,1,'scales'),('porcupine','호저',18,5,1,2,'quills'),
+('hedgehog','고슴도치',15,3,1,2,'spines'),('beaver','비버',19,5,2,2,'paddle'),
+('platypus','오리너구리',20,3,1,1,'bill'),('otter','수달',25,4,3,2,'otter'),
+('kangaroo','캥거루',18,15,7,7,'kangaroo'),('wallaby','왈라비',14,11,5,6,'wallaby'),
+('koala','코알라',13,7,1,6,'koala'),('sloth','나무늘보',17,15,1,1,'sloth'),
+('gorilla','고릴라',18,13,1,2,'gorilla'),('orangutan','오랑우탄',17,22,1,2,'orangutan'),

```
