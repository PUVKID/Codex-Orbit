# Full comparison

[Index](README.md) · [Previous](part-013.md) · [Next](part-015.md)

```diff
+_original_epiphyte=_epiphyte
+_original_parasite=_parasite
+_original_halophyte=_halophyte
+_ORIGINAL_NOTES={k:v[4] for k,v in DATA.items()}
+NATIVE_BODY={
+'pistia_stratiotes':'67AD64','pontederia_crassipes':'369E65','pontederia_cordata':'418D65','hydrocharis_dubia':'579F55','limnobium_laevigatum':'389F74','stratiotes_aloides':'438E6B','lemna_minor':'88B84F','spirodela_polyrhiza':'5F9D55','wolffia_arrhiza':'9AB846','azolla_filiculoides':'B74F60','salvinia_natans':'80B34F','marsilea_quadrifolia':'399C70','nymphaea_alba':'408B66','victoria_amazonica':'509548','nuphar_lutea':'4F945D','nymphoides_peltata':'7FA544','aponogeton_madagascariensis':'459876','vallisneria_spiralis':'3E985B','elodea_canadensis':'4C9E50','ceratophyllum_demersum':'3B9066','myriophyllum_spicatum':'62954B','cabomba_caroliniana':'4A9D6E','ludwigia_sedoides':'91A347','ludwigia_repens':'B45162','rotala_rotundifolia':'B96172','hygrophila_difformis':'419A65','ottelia_alismoides':'5D9E58','sagittaria_sagittifolia':'3E9365','alisma_plantago_aquatica':'5A9857','hydrocleys_nymphoides':'449A6B',
+'asplenium_nidus':'3F985C','davallia_fejeensis':'7CA343','phlebodium_aureum':'4F99A4','microsorum_diversifolium':'58954D','lecanopteris_carnosa':'658E6D','aglaomorpha_coronans':'368F72','drynaria_quercifolia':'AA7849','pyrrosia_lingua':'679C69','vittaria_lineata':'39886E','pleopeltis_polypodioides':'839449','elaphoglossum_crinitum':'8F9D50','ophioderma_pendulum':'3E966B','psilotum_nudum':'8AAE43','phlegmariurus_phlegmaria':'4B9862','dischidia_major':'93B55E','marcgravia_umbellata':'358D60','rhaphidophora_cryptantha':'2F9066','scindapsus_pictus':'6B9E86','aechmea_fasciata':'7CA598','neoregelia_ampullacea':'779B4F','billbergia_nutans':'3F9673','catopsis_berteroniana':'BCCB87','brocchinia_reducta':'9AB75F','hymenophyllum_tunbrigense':'3E9473','lepismium_cruciforme':'6A956A','hatiora_salicornioides':'74A34C','schlumbergera_truncata':'3F976A','peperomia_prostrata':'5B9C68','clusia_rosea':'418C57',
+'salicornia_europaea':'B85C68','suaeda_maritima':'5D9356','soda_inermis':'70A145','batis_maritima':'4D9C6D','sesuvium_portulacastrum':'75A45A','halimione_portulacoides':'A9B7A0','atriplex_halimus':'90AEA3','limonium_vulgare':'548E61','armeria_maritima':'58945C','plantago_maritima':'65914D','triglochin_maritima':'45966D','sporobolus_alterniflorus':'8EA453','distichlis_spicata':'6F994E','juncus_gerardii':'4E9284','bolboschoenus_maritimus':'659755','schoenoplectus_americanus':'3B9278','phragmites_australis':'C2A15B','tamarix_gallica':'659B7E','nitraria_retusa':'69975E','frankenia_laevis':'59976A','crithmum_maritimum':'88AB52','cakile_maritima':'5F9D69','crambe_maritima':'6CA59C','euphorbia_paralias':'87A94B','spergularia_marina':'7CA354','lepidium_latifolium':'6B9C60','cochlearia_danica':'459A69','lysimachia_maritima':'5C985D','honckenya_peploides':'7FA94F','rhizophora_mangle':'3E8C5B','avicennia_marina':'79A79A'}
+for _key,_hx in NATIVE_BODY.items():
+ _n,_a,_i,_c,_note=DATA[_key];DATA[_key]=(_n,_hx,_i,_c,_note)
+COLORS=MappingProxyType({k:'#'+v[1] for k,v in DATA.items()})
+
+def blade(b,p,end,w,c,vein=None,lobes=0,curl=2):
+ # Width is in the projected leaf plane, not hidden along camera depth.
+ p=np.array(p,float);v=np.array(end,float)-p;s=np.cross(v,(0,0,1))
+ if np.linalg.norm(s)<.001:s=np.array((1.,0,0))
+ s/=np.linalg.norm(s);n=np.cross(s,v);n/=max(np.linalg.norm(n),1e-8)
+ if n[2]<0:n=-n
+ vs=[];mids=[];nt=35
+ for back in (False,True):
+  for j,t in enumerate(np.linspace(0,1,nt)):
+   mid=p+v*t+n*(curl*.65*math.sin(t*math.pi));ww=w*math.sin(math.pi*t)**.65*(1 if not lobes else .45+.55*(.5+.5*math.cos(t*math.tau*lobes)))
+   thickness=(.22 if back else -.22)*math.sin(t*math.pi)
+   for u in (-1,0,1):vs.append(tuple(mid+s*ww*u+n*(.45*(1-u*u)*math.sin(t*math.pi)+thickness)))
+   if not back:mids.append(tuple(mid+n*.8))
+ ix=[];off=nt*3
+ for j in range(nt-1):
+  q=j*3
+  for cell in (0,1):
+   u=q+cell;ix += [u,u+1,u+3,u+1,u+4,u+3,u+off,u+3+off,u+1+off,u+1+off,u+3+off,u+4+off]
+  for e in (0,2):u=q+e;ix += [u,u+3,u+off,u+3,u+3+off,u+off]
+ b.mesh(vs,ix,c)
+ if vein is not None:b.tube(mids,.20,vein)
+def roots(b,p,c,n=8,length=17,spread=8):
+ n=min(n,6);length*=.52;spread*=.65
+ for j in range(n):
+  t=j*2.4;r=spread*(.5+.5*(j+.5)/n);b.tube([p,(p[0]+r*.5*math.cos(t),p[1]-length*.45,p[2]+r*.5*math.sin(t)),(p[0]+r*math.cos(t),p[1]-length,p[2]+r*math.sin(t))],.28,c)
+def bloom(b,p,n,r,c,center=W):
+ # A representative oblique face makes the real lobes visible in the widget view.
+ for j in range(n):
+  t=j*math.tau/n;blade(b,p,(p[0]+r*math.cos(t),p[1]+r*math.sin(t),p[2]+.5*math.sin(t)),r*.33,c,curl=.7)
+ b.ball((p[0],p[1],p[2]+.7),(r*.19,r*.19,.6),center)
+def hostroot(b,c,p=(-23,-18,-5),end=(23,-15,5),n=4):
+ # Only the actual short organic junction is shown. No common parallel support bar.
+ x=(p[0]+end[0])*.5;y=(p[1]+end[1])*.5;z=(p[2]+end[2])*.5
+ b.tube([(x-5,y-2,z-2),(x-2,y,z),(x+1,y-1,z+3),(x+5,y+1,z+4)],1.6,c)
+ b.tube([(x,y-1,z),(x+2,y-4,z+4),(x+1,y-5,z+7)],.65,c)
+def _aquatic(b,k,a,i,c):
+ if k=='riccia_fluitans':
+  # Three broad bifurcating thalli, a representative enlarged living fragment.
+  def fork(p,ang,L,depth):
+   end=(p[0]+L*math.cos(ang),p[1]+L*math.sin(ang),p[2]+.5);blade(b,p,end,2.3,a,i,curl=.8)
+   if depth:
+    for off in (-.6,.6):fork(end,ang+off,L*.73,depth-1)
+  for ang in (-.25,1.8,3.6):fork((0,0,0),ang,11,2)
+ elif k=='wolffia_arrhiza':
+  # Budding daughters are attached to mother fronds: not loose anonymous grains.
+  for j,(x,y,sc) in enumerate([(-14,0,1),(8,8,.85),(10,-10,.8)]):
+   b.ball((x,y,0),(7*sc,4*sc,5*sc),a);b.ball((x+6*sc,y+1,1),(4*sc,2.7*sc,3.5*sc),i);b.tube([(x+3*sc,y+1,3.5*sc),(x+4.5*sc,y+2,3*sc)],.3,C('6D9745'))
+ elif k=='azolla_filiculoides':
+  def sprig(p,ang,L):
+   end=(p[0]+L*math.cos(ang),p[1]+L*math.sin(ang),p[2]);stalk(b,p,end,c,.4)
+   for j in range(6):
+    u=(j+.5)/6;q=np.array(p)*(1-u)+np.array(end)*u
+    for side in (-1,1):blade(b,q,(q[0]+side*3,q[1]+2,q[2]+.4),1.8,a if j%3 else C('57955B'),i,curl=.3)
+  for j in range(5):sprig((0,-12,0),.3+j*.6,18+j%2*5)
+  roots(b,(0,-12,0),c,3,8,7)
+ elif k=='salvinia_natans':
+  stalk(b,[(0,-12,0),(0,15,0)][0],(0,15,0),c,.4)
+  for j in range(3):
+   yy=-10+j*11
+   for side in (-1,1):
+    blade(b,(0,yy,0),(side*15,yy+4,0),5,a,i,curl=3)
+    for n in range(8):x=side*(4+n*.9);b.tube([(x,yy+2,2),(x,yy+2.8,3)],.12,W)
+   for n in range(3):b.tube([(0,yy,-1),(-4+n*4,yy-6,-3)],.3,c)
+ elif k=='aponogeton_madagascariensis':
+  for j,(x,y,ang) in enumerate([(-8,-16,-.4),(8,-15,.3)]):
+   q=_Builder(a)
+   for off in np.linspace(-1,1,7):q.tube([(off*8*math.sin(t*math.pi),t*35,2*math.sin(t*math.pi)) for t in np.linspace(0,1,60)],.3,a)
+   for t in np.linspace(.06,.94,12):q.tube([(-8*math.sin(t*math.pi),t*35,2*math.sin(t*math.pi)),(8*math.sin(t*math.pi),t*35,2*math.sin(t*math.pi))],.28,i)
+   place(b,q,(x,y,0),(0,0,ang))
+  roots(b,(0,-17,0),c,4,10,10)
+ elif k=='vallisneria_spiralis':
+  for j in range(5):
+   x=-8+j*4;pts=[]
+   for t in np.linspace(0,1,70):
+    xx=x+6*math.sin(t*4+j*.5);yy=-18+40*t;zz=3*math.cos(t*5+j);pts.extend([(xx-1.4,yy,zz),(xx+1.4,yy,zz+.5)])
+   b.mesh(pts,[v for n in range(69) for v in (n*2,n*2+1,n*2+2,n*2+1,n*2+3,n*2+2)],a)
+  b.tube([(13+3*math.cos(t),-10+t*2.1,3*math.sin(t)) for t in np.linspace(0,math.pi*5,100)],.35,i);roots(b,(0,-19,0),c,5,10,10)
+ elif k=='elodea_canadensis':
+  stalk(b,(-17,-20,0),(15,23,1),c,.7)
+  for j in range(6):
+   p=(-13+j*5.1,-15+j*6.8,j*.1)
+   for n in range(3):t=n*math.tau/3+j*.15;blade(b,p,(p[0]+10*math.cos(t),p[1]+4*math.sin(t),p[2]+3*math.sin(t)),2,a,i,curl=1.4)
+  roots(b,(-17,-20,0),c,3,8,8)
+ elif k=='ceratophyllum_demersum':
+  stalk(b,(-23,-8,0),(22,9,1),c,.55)
+  for j in range(5):
+   x=-17+j*9;y=-6+j*3.5
+   for n in range(6):
+    t=n*math.tau/6;mid=(x+6*math.cos(t),y+6*math.sin(t),1);b.tube([(x,y,0),mid],.35,a)
+    for off in (-.3,.3):b.tube([mid,(x+13*math.cos(t+off),y+13*math.sin(t+off),1.5)],.3,i if n%3==0 else a)
+ elif k=='myriophyllum_spicatum':
+  stalk(b,(-9,-19,0),(8,19,0),i,.55)
+  for j,(p,end,ang) in enumerate([((-5,-8,0),(-22,12,0),0),((0,0,0),(19,20,0),0),((4,9,0),(-9,28,0),0)]):frond(b,p,end,10,a,c,9)
+  roots(b,(-9,-19,0),c,3,8,8)
+ elif k=='cabomba_caroliniana':
+  stalk(b,(-2,-19,0),(1,20,0),c,.55)
+  for y,side in [(-8,-1),(8,1)]:
+   for n in range(17):
+    t=-1.35+n*.168;end=(side*(5+13*math.cos(t)),y+13*math.sin(t),1);mid=(side*(3+7*math.cos(t)),y+7*math.sin(t),.5);b.tube([(0,y,0),mid,end],.28,a)
+    b.tube([mid,(end[0]+side*2,end[1]+1,1.3)],.25,i)
+  roots(b,(-2,-19,0),c,3,8,7)
+ elif k=='rotala_rotundifolia':
+  for j,(x,y,tilt) in enumerate([(-8,23,.4),(9,15,-.3)]):
+   q=_Builder(a);stalk(q,(0,-19,0),(0,y,0),a,.5)
+   for n in range(10):
+    yy=-15+n*(y+12)/10
+    for side in (-1,1):blade(q,(0,yy,0),(side*7,yy+3,side*1.5),1.8,C('A8596E') if n>5 else C('6F9D53'),i,curl=.7)
+   place(b,q,(x,0,0),(0,0,tilt))
+  roots(b,(0,-20,0),c,4,8,12)
+ else:_original_aquatic(b,k,a,i,c)
+
+def _epiphyte(b,k,a,i,c):
+ if k=='vittaria_lineata':
+  # Fewer representative strap leaves, broad enough to expose their real curved face.
+  for j in range(7):
+   x=-10+j*3.3;blade(b,(x*.4,20,0),(x,-24-j%2*4,4),1.05,a,i,curl=4)
+  b.tube([(-6,20,0),(0,22,0),(6,20,0)],1.3,c);roots(b,(0,20,0),c,4,9,10)
+ elif k=='ophioderma_pendulum':
+  for j in range(3):
+   x=-9+j*9;blade(b,(0,21,0),(x,-5,1),4.5,a,i,curl=2)
+   for side in (-1,1):blade(b,(x,-1,1),(x+side*7,-27-j%2*3,4),2.8,a,i,curl=2)
+  roots(b,(0,21,0),c,4,8,10)
+ elif k=='schlumbergera_truncata':
+  for j in range(3):
+   x=-11+j*11;yy=19
+   for n in range(3):
+    end=(x+(-1)**j*5,yy-13,2);blade(b,(x,yy,0),end,4.5,a,i,lobes=3,curl=1);x=end[0];yy=end[1]
+  roots(b,(0,21,0),c,4,8,10)
+ elif k=='peperomia_prostrata':
+  for j in range(3):
+   x=-13+j*13;stalk(b,(x,20,0),(x+3,-24,2),c,.3)
+   for n in range(6):
+    yy=16-n*7;xx=x+(-1)**n*4;b.ball((xx,yy,2),(4.5,3.5,.9),a)
+    for off in (-1.5,1.5):b.tube([(xx-3,yy+off,3),(xx,yy+off+.4,3),(xx+3,yy+off,3)],.2,i)
+    b.tube([(xx,yy-3,3),(xx,yy+3,3)],.2,i)
+ else:_original_epiphyte(b,k,a,i,c)
+
+# Large diagnostic flowers replace the repeated host rail / upright skewer scene.
+def _parasite(b,k,a,i,c):
+ if k=='hydnora_africana':
+  b.ball((0,-13,-2),(8,8,7),a);b.ball((0,-7,3),(5,7,3),C('351D21'))
+  for j,t in enumerate((.3,2.4,4.5)):
+   p=(4*math.cos(t),-6+4*math.sin(t),4);end=(22*math.cos(t),-3+22*math.sin(t),5)
+   blade(b,p,end,6,a,i,curl=5)
+   for u in np.linspace(.25,.85,8):
+    q=np.array(p)*(1-u)+np.array(end)*u;b.tube([q,(q[0]*.82,q[1]*.82,8)],.36,i)
+  b.tube([(-10,-19,-3),(-4,-17,-2),(7,-20,-3)],2,c)
+ elif k=='prosopanche_americana':
+  b.profile([(0,-18),(5,-18),(7,-5),(5,8),(3,8),(3,-8),(0,-8)],color=a)
+  for t in (0,2.1,4.2):blade(b,(3*math.cos(t),4,3*math.sin(t)),(23*math.cos(t),17+6*math.sin(t),8*math.sin(t)),5,i,a,curl=7)
+  b.tube([(-9,-20,0),(-3,-17,0),(5,-19,2),(10,-16,4)],1.8,c)
+ elif k=='cynomorium_coccineum':
+  q=_Builder(a);q.profile([(0,-21),(3,-21),(4,-10),(8,7),(7,20),(3,25),(0,26)],color=a)
+  for j in range(180):
+   t=j*2.4;y=-7+j%29;rr=7*math.sqrt(max(.1,1-((y-7)/24)**2));q.ball((rr*math.cos(t),y,rr*math.sin(t)),(.75,.7,.75),i)
+  place(b,q,rot=(.15,0,-.32));roots(b,(6,-21,-1),c,3,6,7)
+ elif k=='balanophora_fungosa':
+  for p,sc in [((-11,-1,0),.82),((8,7,-2),1),((15,-10,5),.58)]:
+   x,y,z=p;b.tube([(x*.6,-18,z),(x,y-6,z)],1.3,a);b.ball(p,(6*sc,8*sc,5*sc),a);hair(b,p,(6*sc,8*sc,5*sc),i,60)
+  for p in [(-8,-18,0),(1,-17,2),(8,-20,-1)]:b.ball(p,(6,4,5),c)
+ elif k=='thonningia_sanguinea':
+  b.ball((0,-12,0),(8,5,6),c)
+  for j in range(24):
+   t=j*2.4;rr=3+j%4*2;p=(rr*.4*math.cos(t),-13+j%3,rr*.4*math.sin(t));end=(rr*math.cos(t),5+j%6*2,rr*math.sin(t));blade(b,p,end,3.7,a,i,curl=3)
+  bloom(b,(0,13,4),7,5,i,a)
+ elif k=='lophophytum_mirabile':
+  for j in range(9):b.ball((-14+j%3*9,-12+j//3*3,j%2*3),(7,6,6),c)
+  b.ball((4,5,0),(11,16,9),a)
+  for j in range(65):
+   t=j*2.4;y=-5+j%15*1.7;rr=10*math.sqrt(max(.1,1-((y-5)/17)**2));b.ball((4+rr*math.cos(t),y,rr*.8*math.sin(t)),(2,1.3,1.5),i)
+ elif k=='helosis_cayennensis':
+  for p,rot in [((-10,5,0),-.4),((11,-4,4),.55)]:
+   q=_Builder(a);q.tube([(0,-19,0),(2,-9,0),(0,-3,0)],1.2,a);q.ball((0,7,0),(6,12,5),a);hair(q,(0,7,0),(6,12,5),i,100);place(b,q,p,(.1,0,rot))
+  b.ball((0,-18,-2),(9,4,6),c)
+ elif k=='scybalium_fungiforme':
+  b.tube([(-12,-16,-2),(-3,-10,0),(0,1,0)],3,c);b.ball((0,6,0),(22,6,13),a)
+  for j in range(90):
+   t=j*2.4;rr=20*math.sqrt((j+.5)/90);b.ball((rr*math.cos(t),8+3*(1-rr/20),rr*.6*math.sin(t)),(1.2,1,1),i)
+  for j in range(13):t=j*math.tau/13;blade(b,(0,2,0),(22*math.cos(t),2,13*math.sin(t)),2.7,a,curl=1)
+ elif k=='langsdorffia_hypogaea':
+  b.profile([(0,-21),(5,-21),(8,-12),(6,4),(0,5)],color=a)
+  for j in range(26):
+   t=j*2.4;y=-18+j%8*2.5;blade(b,(0,y,0),(8*math.cos(t),y+6,7*math.sin(t)),2.4,a,c,curl=1)
+  b.ball((0,10,0),(14,7,10),i)
+  for j in range(70):t=j*2.4;rr=13*math.sqrt((j+.5)/70);b.tube([(rr*math.cos(t),10,rr*.7*math.sin(t)),(rr*math.cos(t),15+2*math.sin(t),rr*.7*math.sin(t))],.45,W)
+ elif k=='mitrastemon_yamamotoi':
+  b.profile([(0,-18),(7,-18),(10,-7),(8,1),(5,3),(5,-7),(0,-7)],color=a)
+  b.ring((0,1,0),7,1.5,i);b.profile([(0,-2),(4,-2),(4,10),(2,15),(0,15)],color=i)
+  for x,y,z,sc in [(-16,-12,1,.55),(15,-16,-3,.4)]:
+   b.ball((x,y,z),(7*sc,10*sc,6*sc),a);b.ball((x,y+8*sc,z),(3*sc,3*sc,3*sc),i)
+  roots(b,(0,-20,0),c,3,7,9)
+ elif k in ('pilostyles_thurberi','apodanthes_caseariae'):
+  b.tube([(-19,-14,-5),(-8,-4,-2),(1,5,-3),(14,14,-4)],3.5,c)
+  for j in range(5):b.tube([(-17+j*6,-13+j*6,-.5),(-11+j*6,-10+j*6,0)],.4,i)
+  if k=='pilostyles_thurberi':
+   for p,r in [((-10,-7,4),8),((7,7,3),11),((16,-7,2),6)]:bloom(b,p,5,r,a,i)
+  else:
+   for p,r in [((-8,-8,4),7),((8,8,4),10),((17,-6,2),5)]:
+    x,y,z=p;b.ball(p,(r*.6,r*.7,2),i);bloom(b,(x,y,z+3),4,r,a,C('8D733A'))
+ elif k in ('sapria_himalayana','rhizanthes_lowii'):
+  n=10 if k=='sapria_himalayana' else 16;r=24 if n==10 else 29;w=5 if n==10 else 1.7
+  for j in range(n):
+   t=j*math.tau/n;blade(b,(5*math.cos(t),5*math.sin(t),0),(r*math.cos(t),r*math.sin(t),1),w,a,i,curl=3)
+   if n==10:
+    for u in (.4,.6,.8):b.ball((r*u*math.cos(t),r*u*math.sin(t),3),(1,.8,.4),i)
+  b.ball((0,0,1),(8,8,4),a);b.ring((0,0,5),6,1.8,i,axis='z');b.ball((0,0,5),(3.8,3.8,.7),C('362326'));roots(b,(0,-10,-4),c,3,6,8)
+ elif k=='cytinus_hypocistis':
+  for x,y,z,r in [(-12,-4,0,8),(5,8,1,10),(13,-10,3,6)]:
+   b.ball((x,y-6,z),(r*.65,r*.55,r*.5),a)
+   for t in np.arange(4)*math.pi/2:blade(b,(x,y-6,z),(x+r*math.cos(t),y+3+r*.7*math.sin(t),z+1),3,a,curl=1)
+   bloom(b,(x,y,z+4),4,r,i,W)
+  roots(b,(0,-17,-3),c,3,6,8)
+ elif k=='bdallophytum_americanum':
+  b.tube([(-12,-22,0),(-4,-8,0),(-7,7,1),(5,22,0)],1.5,a)
+  for j in range(8):
+   t=j*2.4;x=-5+8*math.cos(t);y=-9+j*4;b.tube([(-6,y,0),(x,y+2,3)],.7,a);bloom(b,(x,y+3,4),5,5.8,a,i)
+  b.ball((-12,-23,0),(5,3,4),c)
+ elif k=='lennoa_madreporoides':
+  for p,r in [((-13,-4,0),7),((0,5,1),9),((13,-5,1),7),((-5,-14,3),6),((13,11,-2),5)]:
+   x,y,z=p;b.tube([(x*.5,-17,-2),(x,y-3,z)],2,a);b.ball(p,(r,r*.8,r*.7),a);bloom(b,(x,y+2,z+5),5,r*.85,i,W)
+ elif k=='pholisma_sonorae':
+  b.ball((-6,-15,-4),(8,7,5),c);b.tube([(-6,-13,-4),(0,-5,0)],3,a);b.ball((0,3,0),(23,10,12),a)
+  for j in range(40):
+   t=j*2.4;r=21*math.sqrt((j+.5)/40);x=r*math.cos(t);y=3+r*.42*math.sin(t);bloom(b,(x,y,7+4*(1-r/21)),5,3.3,i,W)
+ elif k in ('orobanche_rapum_genistae','cistanche_tubulosa','lathraea_squamaria'):
+  if k=='lathraea_squamaria':
+   pts=[(-16,-15,0),(-10,3,0),(0,13,0),(18,12,0)]
+   for j in range(7):b.ball((-16+j*3,-17+j%2,0),(3,4,3),W)
+   flowers=[(-9+j*5,7+3*math.sin(j*.4),2) for j in range(5)]
+  elif k=='cistanche_tubulosa':
+   pts=[(10,-23,0),(3,-8,0),(-4,10,0),(-5,25,0)];flowers=[(-8+(-1)**j*7,-4+j*5,3) for j in range(6)]
+   for j in range(13):y=-19+j*3;blade(b,(6-y*.2,y,0),(12-y*.2,y+7,2),3,a,i,curl=1)
+  else:pts=[(-8,-23,0),(-4,-8,0),(3,7,0),(-1,24,0)];flowers=[(5+(-1)**j*8,-7+j*6,3) for j in range(5)]
+  b.tube(pts,1.6 if k!='cistanche_tubulosa' else 3,a)
+  for x,y,z in flowers:
+   side=-1 if x<0 else 1;b.tube([(x-side*5,y+3,z-2),(x,y+3,z),(x+side*3,y-2,z+1)],2,i);bloom(b,(x+side*3,y-3,z+3),5,4.5,i,W)
+  roots(b,pts[0],c,3,6,8)
+ elif k in ('boschniakia_rossica','conopholis_americana'):
+  for p,angle,sc in [((-7,-10,0),-.5,1),((13,-16,-3),.5,.62)]:
+   q=_Builder(a);q.profile([(0,-10),(5,-10),(8,1),(5,15),(0,19)],color=a)
+   for j in range(28):t=j*2.4;y=-8+j%9*2.6;blade(q,(0,y,0),(8*math.cos(t),y+7,7*math.sin(t)),2.7,i,a,curl=.8)
+   place(b,q,p,(.15,0,angle),sc)
+  roots(b,(0,-20,-3),c,3,6,9)
+ elif k=='epifagus_virginiana':
+  b.tube([(-13,-23,0),(-8,-8,0),(0,4,0),(8,24,0)],.95,a);b.tube([(0,4,0),(-13,14,0),(-18,24,1)],.75,a)
+  for x,y in [(-12,-7),(-1,1),(8,10),(9,20),(-13,14),(-18,22)]:
+   b.ball((x,y,2),(2.8,4,2.5),i);b.tube([(x-2,y+2,4),(x,y+3,4),(x+2,y+2,4)],.4,a)
+  roots(b,(-13,-23,0),c,3,5,6)
+ elif k=='viscum_album':
+  b.tube([(-9,-20,-3),(-2,-15,-1),(7,-19,0)],2.4,c)
+  for x,y in [(-12,9),(12,17)]:
+   stalk(b,(0,-15,0),(x,y,0),a,1.1)
+   for side in (-1,1):blade(b,(x,y-3,0),(x+side*10,y+10,1),3.5,a,i,curl=2)
+   for dx,dy in [(-3,0),(3,1),(0,5)]:b.ball((x+dx,y+dy,4),(3.5,3.5,3),W)
+ elif k=='arceuthobium_pusillum':
+  b.tube([(-15,-18,-3),(-4,-12,0),(9,-15,-2)],2.6,c)
+  for j in range(3):
+   x=-8+j*8;end=(x+(-1)**j*6,12+j%2*8,0);b.tube([(x,-13,0),(x,0,0),end],1.4,a)
+   for n in range(3):y=-3+n*7;b.ring((x,y,0),1.7,.5,i);b.ball((x+3,y+2,2),(2,3,1.8),i)
+  for j in range(4):t=j*.7;blade(b,(7,-15,-2),(17+j*2,-3+j*4,0),.5,C('3A7059'),curl=1)
+ elif k=='nuytsia_floribunda':
+  b.tube([(-15,-22,-2),(-6,-6,-1),(5,7,0),(15,18,0)],1.4,c)
+  for j in range(5):
+   x=-10+j*6;y=-15+j*7;blade(b,(x,y,0),(x+(-1)**j*14,y+10,0),2,a,C('B7BC61'),curl=1)
+  for x,y in [(-8,5),(7,19),(17,4)]:
+   b.tube([(0,0,0),(x,y,0)],.8,c)
+   for j in range(7):t=j*2.4;bloom(b,(x+5*math.cos(t),y+5*math.sin(t),3),6,4,i,YELLOW)
+ elif k=='santalum_album':
+  b.tube([(-12,-21,-1),(-3,-7,0),(3,12,0),(17,21,1)],1.4,c)
+  for j in range(6):
+   x=-6+j*4;y=-12+j*6;blade(b,(x,y,0),(x+(-1)**j*15,y+8,1),4,a,i,curl=2)
+  for p in [(3,12,3),(12,20,3),(-9,2,3)]:bloom(b,p,4,4,C('984A50'),YELLOW)
+  b.ball((-12,-22,0),(5,3,4),i);roots(b,(-12,-23,0),c,3,5,8)
+ else:_original_parasite(b,k,a,i,c)
+
+# Salt-marsh grass examples are close representative shoots, not thin whole clumps.
+def _halophyte(b,k,a,i,c):
+ if k=='armeria_maritima':
+  for j in range(8):
+   t=j*2.4;blade(b,(0,-20,0),(17*math.cos(t),-8+8*math.sin(t),3*math.sin(t)),1.2,a,i,curl=1)
+  stalk(b,(0,-20,0),(-5,10,0),a,1);b.ball((-5,13,0),(12,10,8),i)
+  for j in range(45):
+   t=j*2.4;rr=11*math.sqrt((j+.5)/45);bloom(b,(-5+rr*math.cos(t),13+rr*.7*math.sin(t),5+3*(1-rr/11)),5,2.8,C('D86E9F'),W)
+  stalk(b,(0,-20,0),(17,-1,-1),a,.7);b.ball((17,-1,-1),(4,5,4),i);roots(b,(0,-21,0),c,3,6,9)
+ elif k=='limonium_vulgare':
+  for x,y in [(-14,-7),(13,-11),(-2,-3)]:blade(b,(0,-20,-1),(x,y,0),5,a,i,curl=2)
+  b.tube([(0,-19,0),(-5,-2,0),(3,12,0),(0,23,0)],1,a)
+  for x,y in [(-18,7),(14,13),(-10,23),(8,28)]:
+   b.tube([(-3,1,0),(x,y,0)],.7,a)
+   for j in range(7):t=j*2.4;bloom(b,(x+3.2*math.cos(t),y+3.2*math.sin(t),2),5,2.6,C('9C6EC0'),W)
+  roots(b,(0,-20,0),c,3,5,7)
+ elif k=='plantago_maritima':
+  for j in range(6):
+   t=-1.2+j*.48;blade(b,(0,-21,0),(22*math.sin(t),-1+15*math.cos(t),3*math.sin(t)),1.5,a,i,curl=3)
+  for p,end,r in [((-5,-20,-1),(-12,20,0),3.2),((5,-20,-2),(14,12,2),2.6)]:
+   stalk(b,p,end,a,.65);b.tube([(end[0],end[1]-14,end[2]),end],r,c)
+   for j in range(35):t=j*2.4;y=end[1]-13+j%12;b.ball((end[0]+r*math.cos(t),y,end[2]+r*math.sin(t)),(.75,.7,.65),i)
+  roots(b,(0,-22,0),c,3,5,6)
+ elif k=='triglochin_maritima':
+  b.tube([(-4,-22,0),(-1,-4,0),(3,24,0)],.9,a)
+  for j in range(9):
+   y=-7+j*3.7;x=-1+j*.45
+   for n in range(6):t=n*math.tau/6;b.ball((x+2.8*math.cos(t),y,2.8*math.sin(t)),(1.3,2.1,1.2),i if n%2 else a)
+  for side in (-1,1):blade(b,(-4,-22,0),(side*18,8,1),1.1,a,i,curl=4)
+  roots(b,(-4,-23,0),c,3,6,7)
+ elif k=='sporobolus_alterniflorus':
+  b.tube([(-17,-24,0),(-8,-7,0),(3,9,0),(13,27,0)],1,a)
+  for x,y,side in [(-9,-9,-1),(0,4,1),(8,17,-1)]:
+   blade(b,(x,y,0),(x+side*20,y+8,1),1.8,a,i,curl=4)
+  for j in range(4):
+   x=4+j*2.6;y=11+j*4;end=(x-13,y+5,0);b.tube([(x,y,0),end],.6,c)
+   for n in range(7):u=(n+.5)/7;xx=x+(end[0]-x)*u;yy=y+5*u;b.ball((xx,yy+1,1),(1,2.5,.7),i)
+  roots(b,(-17,-24,0),c,3,5,7)
+ elif k=='distichlis_spicata':
+  b.tube([(-17,-20,0),(-10,-16,0),(-3,-18,1),(6,-15,2)],1.4,c);b.tube([(-7,-17,0),(-6,0,0),(2,23,0)],.9,a)
+  for j in range(9):
+   y=-13+j*4;side=(-1)**j;blade(b,(-6+j*.75,y,0),(-6+j*.75+side*(14-j*.6),y+8,1),1.5,a,i,curl=1)
+  for j in range(9):t=j*2.4;b.ball((3+2*math.cos(t),22+j%3*2,2*math.sin(t)),(1.6,2.5,1),c)
+  roots(b,(-10,-18,0),c,3,6,7)
+ elif k=='juncus_gerardii':
+  for p,end in [((-4,-22,0),(-10,23,0)),((0,-22,1),(9,16,1)),((3,-22,-1),(18,9,2))]:b.tube([p,((p[0]+end[0])*.3,0,0),end],.85,a)
+  blade(b,(0,-22,0),(-21,4,2),1.1,a,i,curl=4)
+  for x,y in [(-10,12),(-2,18),(7,8)]:
+   b.tube([(-9,9,0),(x,y,1)],.55,a)
+   for j in range(7):t=j*2.4;b.ball((x+2.2*math.cos(t),y+2.2*math.sin(t),2),(1.2,1.7,1.2),C('78543E'));b.tube([(x,y,2),(x+3*math.cos(t),y+4,2)],.25,i)
+  roots(b,(0,-23,0),c,4,6,8)
+ elif k=='bolboschoenus_maritimus':
+  b.ball((-7,-21,0),(5,4,3),c);b.tube([(-7,-20,0),(-2,-2,0),(3,18,0)],1.3,a)
+  for j in range(3):blade(b,(-5,-14+j*10,0),((-1)**j*23,4+j*9,1),1.7,a,i,curl=3)
+  for x,y,z,sc in [(-7,14,0,1),(5,22,0,1.1),(13,11,2,.85),(-1,10,5,.8)]:
+   b.tube([(3,14,0),(x,y,z)],.7,a);b.ball((x,y,z),(3*sc,6*sc,2.7*sc),c)
+   for j in range(16):t=j*2.4;b.ball((x+2.7*sc*math.cos(t),y-4*sc+j%6*1.5,z+2.2*sc*math.sin(t)),(.8,1,.7),i)
+  roots(b,(-7,-22,0),c,3,5,7)
+ elif k=='schoenoplectus_americanus':
+  # Triangular culm is the actual stem anatomy, not an auxiliary display pedestal.
+  vs=[(-2,-23,-1),(2,-23,-1),(0,-23,2),(-1,26,0),(1,26,0),(0,26,1)]
+  b.mesh(vs,[0,1,2,0,3,1,1,3,4,1,4,2,2,4,5,2,5,0,0,5,3,3,5,4],a)
+  for j in range(5):
+   t=j*2.4;x=2+4*math.cos(t);y=12+3*math.sin(t);b.tube([(0,10,0),(x,y,0)],.5,a);b.ball((x,y,1),(2.2,4,2),c)
+   for n in range(5):b.ring((x,y-3+n*1.3,1),1.8,.25,i)
+  blade(b,(0,-22,0),(-18,2,1),1.6,a,i,curl=2);roots(b,(0,-24,0),c,3,6,7)
+ elif k=='phragmites_australis':
+  b.tube([(-10,-23,0),(-3,-5,0),(4,14,0),(6,27,0)],1.2,C('B09155'))
+  for j in range(4):
+   x=-8+j*3.3;y=-17+j*10;b.ring((x,y,0),1.5,.4,i);blade(b,(x,y,0),(x+(-1)**j*24,y+6,1),2.1,a,i,curl=5)
+  for j in range(19):
+   y=9+j*.9;spread=12*(1-(y-9)/22);side=(-1)**j;x=5+side*spread
+   b.tube([(5,y-3,0),(x,y+4,0)],.55,c)
+   for n in range(5):u=(n+.5)/5;b.ball((5+(x-5)*u,y-3+7*u,1),(.9,2,.7),C('D4B987'))
+  roots(b,(-10,-24,0),c,3,5,7)
+ elif k=='lepidium_latifolium':
+  blade(b,(-4,-21,0),(-24,2,0),5,a,i,curl=2);blade(b,(-4,-18,0),(18,-5,1),4,a,i,curl=2)
+  b.tube([(-4,-21,0),(0,0,0),(-7,16,0)],1,a);b.tube([(0,0,0),(15,11,0)],.8,a)
+  for x,y,rr in [(-7,18,12),(15,12,8)]:
+   for j in range(22):t=j*2.4;r=rr*math.sqrt((j+.5)/22);b.tube([(x,y-9,0),(x+r*math.cos(t),y+r*.3*math.sin(t),1)],.24,a);bloom(b,(x+r*math.cos(t),y+r*.3*math.sin(t),2),4,2.1,W,YELLOW)
+  roots(b,(-4,-22,0),c,3,5,8)
+ elif k in ('lysimachia_maritima','honckenya_peploides'):
+  b.tube([(-22,-12,0),(-9,-9,0),(1,-3,1),(15,3,0),(22,12,0)],.85,c)
+  for j in range(6):
+   x=-18+j*7;y=-10+j*4
+   for side in (-1,1):blade(b,(x,y,0),(x+side*7,y+6,1),3.2 if k=='honckenya_peploides' else 2.7,a,i,curl=1.3)
+   if k=='lysimachia_maritima':bloom(b,(x+2,y-1,4),5,3.5,C('C8789F'),W)
+  if k=='honckenya_peploides':
+   for p in [(-17,-4,4),(3,7,4),(22,16,3)]:bloom(b,p,5,4,W,YELLOW)
+  roots(b,(-16,-11,0),c,2,5,5)
+ elif k=='avicennia_marina':
+  b.tube([(-4,-17,0),(0,-3,0),(-7,12,0),(5,22,0)],1.7,c)
+  for j in range(7):
+   x=-5+j%3*5;y=-3+j*3.5;blade(b,(x,y,0),(x+(-1)**j*15,y+8,1),4.3,a,i,curl=2)
+  for p,end in [((-4,-17,0),(-19,-22,0)),((-4,-17,0),(16,-21,6)),((-4,-17,0),(5,-24,-6))]:b.tube([p,end],1.3,c)
+  for x,y,z in [(-18,-22,0),(-10,-21,5),(2,-24,-6),(13,-21,6),(5,-22,2)]:b.tube([(x,y,z),(x+1,y+7,z)],.7,c)
+ else:_original_halophyte(b,k,a,i,c)
+
+_readable_parasite=_parasite
+def _parasite(b,k,a,i,c):
+ if k!='conopholis_americana':return _readable_parasite(b,k,a,i,c)
+ # Squawroot's pale crowded flower spike is one short oblique mass, not the
+ # paired red scaly cones used for Boschniakia.
+ q=_Builder(a);q.profile([(0,-18),(6,-18),(10,-7),(10,6),(7,17),(0,23)],color=C('B69C5B'))
+ for j in range(32):
+  t=j*2.4;y=-15+j%12*2.6;rr=9*math.sqrt(max(.15,1-((y-1)/24)**2));p=(rr*math.cos(t),y,rr*.8*math.sin(t))
+  blade(q,p,(p[0]*1.15,y+7,p[2]*1.15),2.8,C('C9AA68'),C('927545'),curl=1)
+ for j in range(11):
+  t=j*2.4;y=-6+j%7*3.5;xx=8*math.cos(t);zz=7*math.sin(t)
+  q.tube([(xx,y,zz),(xx*1.4,y+3,zz+2)],1.6,C('E2D79C'));bloom(q,(xx*1.4,y+3,zz+4),4,3.2,C('EEE4B5'),C('A78346'))
+ place(b,q,rot=(.1,0,-.52));roots(b,(8,-20,-3),c,3,6,8)
--- before/src/botanical_color46.py
+++ after/src/botanical_color46.py
@@ -0,0 +1,284 @@
+"""v3 candidate only: intentional colored anatomical zones and distinct compositions.
+
+Do not replace the live module during GPU production. Parent may integrate this
+candidate after reviewing it. No date/catalog/new-material identities are changed.
+Colors are a deliberate illustrative treatment (warm material, cool reflected
+surface, contrasting cut faces), not a claim of literal botanical pigmentation.
+"""
+import math
+from types import MappingProxyType
+import botanical_visual46 as _v2
+from decade_botanical_b02_46 import _Builder
+
+# Hand selected: body | cool reflected plane | inner/cut face | seam | highlight.
+# An anatomical principal axis and the cool-plane share are authored per subject.
+_SEED_ROWS='''
+chestnut|B96B36|358D99|F0D7A4|753A61|F2B6C4|x|.34|적동빛껍질과청록측면,넓은밑면의로즈크림
+walnut|B38D57|657AB5|E3C1CF|503C72|A9D9D0|y|.42|황동껍질·인디고주름·라벤더속면
+peanut|D08C4E|9A7DB5|E4B8AF|536D9C|F4E3AF|x|.35|구운껍질·라일락그물홈·살구속알맹이
+pistachio|B8C65A|7977B7|F0DDB0|386D79|E6B8CE|y|.32|피스타치오중심과보라껍질음영·페트롤봉합
+cashew|E8CFA0|71B5B5|F6E9BA|8D648B|C4D9ED|x|.40|크림의연속C곡면에넓은터키색·로즈반사
+almond|C48A72|547AB4|EFDFC1|855278|F0C5C3|y|.38|로즈껍질과울트라마린측면·상아속살
+hazelnut|B77B43|3E9B94|E8D1A7|7E4D6D|B4D0A0|x|.37|청록총포·적갈껍질·로즈절단면
+pecan|C18A4C|8264A9|E5C3AF|4C507B|C6D7A1|y|.38|호박색긴능선·깊은자주홈·레몬반사
+macadamia|D7CEB4|5E83C0|EEE8D5|3F8088|E4B2C7|x|.44|코발트3분할껍질과크림원구·로즈림
+brazil_nut|AF754E|4E9EA8|EEE1BC|795590|F1BDAD|x|.34|청록측면의삼각껍질과크림쐐기
+acorn|C3A04B|537FA3|DBD7A4|437B76|E8A6A2|y|.40|머스터드열매·블루깍정이·코랄광택
+pine_nut|E6D5AE|B482B1|F3E9C8|667DAF|B7DBDA|x|.36|가느다란크림씨의로즈측면·푸른봉합선
+candlenut|B7C6D5|8179AF|E4DDB8|506C8D|F1D66C|x|.46|펄블루껍질·보라점홈·레몬빛단면
+pili_nut|B38A55|4C91BD|DEC8B0|996B87|E6CE7D|x|.54|삼각능선의아주르·로즈면과금빛모서리
+kola_nut|BB7488|4E9B9E|E9C3AD|5F548F|F1DA7A|y|.42|로즈갈라진방·페트롤씨껍질·보라음영
+areca_nut|C9A361|B978A1|E9D1AD|566FA7|B9DAD7|x|.37|황금섬유껍질·로즈대리석결·푸른속면
+nutmeg|C98E48|A75D92|EDD19C|527E83|A6C8BE|y|.36|앰버몸체·마젠타가종피·민트반사
+ tonka_bean|665370|8B82B7|A9B8C3|324D69|D1A56D|x|.48|검보라편평씨·라일락구김·청록골·골드능선
+coco_de_mer|93684C|6572AC|C5B9B0|3C7E83|D7A6BE|x|.40|쌍둔덕의초콜릿·페트롤·보라반사
+lotus_seed|E5D8BC|83B6CB|F1E5BF|AA7A9F|DAD273|x|.43|상아씨의스카이블루측면과연한로즈눈
+ ginkgo_seed|E8D378|5F9BA4|EEE4B7|9585BA|F0CAB1|y|.38|레몬능선·청록옆면·라일락봉합
+water_caltrop|405D7A|3D9A9A|B49B74|574A83|AFCAD2|x|.44|먹색뿔을네이비·청록·옅은황동능선으로분리
+foxnut|D9E7DF|9B9DCA|F0D6CF|6C8EA5|F2E2AE|x|.42|아이스민트흰씨·라벤더터진면·로즈속면
+sunflower_seed|586C8B|527F9B|F0DFC0|925C79|E4BDA3|x|.45|네이비로벌린두껍질과밝은속알맹이·크림줄
+pumpkin_seed|8DA86D|637DAA|E2D783|A77F9D|D5DEC2|y|.38|제이드평면·인디고측면·레몬테두리
+sesame_capsule|ADB96E|3D9797|E9D7A2|876A9F|E7B5B1|y|.40|올리브껍질·청록속벽·플럼갈라진모서리
+flax_capsule|D4C179|577DB6|ECCCB7|7B8C91|BC9CC0|x|.43|버터빛다섯방·코발트깊은홈·로즈가장자리
+castor_capsule|A8BF7D|568CA3|D5A5A6|855F98|E7CB6D|x|.40|민트세방·블루그늘·플럼가시·레몬끝
+coffee_bean|9B5967|397E88|D2A08A|4C4F87|D6B286|x|.45|버건디곡면·페트롤옆면·코발트S봉합
+cacao_bean|9D657D|6E88B1|DBAEA5|514363|CBBF90|y|.43|플럼콩팥몸체·블루파쇄모서리·로즈단면
+ guarana_seed|D97A4D|5882B7|EEE1B8|3F5379|C994AF|x|.36|주홍껍질·코발트그늘·크림과육·블루검정씨
+'''
+_SEED_ROWS=[[x.strip() for x in row.split('|')] for row in _SEED_ROWS.strip().splitlines()]
+PALETTES={k:{'body':a,'cool':c,'inner':i,'seam':s,'highlight':h,'axis':axis,'cool_share':float(share),'basis':basis} for k,a,c,i,s,h,axis,share,basis in _SEED_ROWS}
+# Bread colors describe the same material under graphic reflected light. No
+# unrelated fruit/icing/garnish is introduced to manufacture color diversity.
+_BREAD_ROWS='''
+baguette|CB944E|447F8C|F0D7A1|805D8E|D9B0AD|y|.30|긴칼집의크림면·청록구운껍질측면
+croissant|D4A054|8D77AA|F0D39A|577F8A|E5B2AA|x|.35|적층능선의앰버·라일락·민트반사
+pretzel|B8783C|4E8598|E6C6A3|826081|E8D787|y|.38|세매듭의적갈등면과넓은블루측면
+bagel|C49E59|8B82B5|EAD9B5|496F83|DBADBB|x|.36|두꺼운고리의라벤더측면·크림안쪽
+brioche|CE9F55|5B9291|E4CE8F|956B8D|E4B9C4|y|.32|머리와아랫주름의웜골드·청록면분리
+focaccia|CAA764|A27B9F|E8D7AC|557D9C|BBCDAE|x|.38|납작한기공판의로즈·블루꺼진면
+sourdough|B9915E|617EA9|E9D5AE|A3768D|B8D1C8|y|.39|십자갈림의크림속살·인디고껍질측면
+naan|D8BE84|6B9DA4|EBDCB9|997B9A|E2C69E|x|.34|얇은기포지붕의청록그늘·로즈구움면
+pita|D6BC83|9284BA|EEE0B4|547D8E|D9ADA9|y|.38|열린주머니속라일락·크림립
+cinnamon_roll|C59559|658F9F|EFD7B0|996787|E7BAA9|x|.37|나선의플럼안쪽과터키색겹면
+scone|C8AE80|7B9B9C|EBDDBD|A87D9A|DCD094|x|.40|삼각층단면의쿨민트와로즈틈
+muffin|B28D5D|7A79AC|DFC89D|4F8185|E4B4AF|y|.37|돔·종이주름의보라그늘·청록절곡
+ciabatta|C6AD82|5D90AA|E8D9B9|9C7C9D|D9C18F|x|.39|큰불규칙기공의블루속벽·로즈껍질
+pumpernickel|7F6854|496C8B|BDA889|8C638E|D4C285|y|.45|짙은사각곡물층의네이비·플럼결
+injera|B7A98C|589193|DCD2B1|9F7593|DCC48A|x|.38|얇은기공막의터키그늘·연한로즈능선
+lavash|D8C08A|7A8BAF|EBDCB5|A27791|BDD3BD|y|.36|겹친얇은종이빵의블루측면과핑크접힘
+ grissini|C7A56B|618F9C|E8D6A7|91729B|E0B8B4|x|.35|가는막대의청록옆면·로즈반사
+knackebrod|AD925C|657FA6|D7CA9F|93708E|BCD4C5|y|.40|호밀바퀴의넓은인디고구움면
+simit|C18B42|7A6C9D|E4CC96|447D8C|DFB2B2|x|.37|두줄꼬임의앰버·퍼플홈·민트깨빛
+pide|CCA65E|5A919B|E9D5A7|A17497|E9C3B1|y|.34|배모양빵의청록속벽과로즈접힘
+english_muffin|D2C39A|8A86B8|EEE1BD|4F8793|D6ACA9|x|.39|갈라진단면의라일락기공과청록측면
+crumpet|D0BE8F|5A8FA5|EBDDB6|97749C|DFB6A6|y|.38|세로구멍의블루속벽·로즈윗면
+arepa|DCC37A|7A93A9|EFE0AC|A27A9B|C3D7BE|x|.36|두꺼운옥수수원반의쿨측면·레몬립
+cornbread|D8B958|547E9A|EDD993|9A6C87|D6B4AD|y|.38|쐐기단면의골드·블루·로즈곡물층
+mantou|E8DEC6|85B5C5|F4E9D0|A48DBD|E9C5C5|x|.41|흰찐빵의스카이블루측면·연보라접힘
+fa_gao|DFD3B8|A48BBB|F2E3BC|638FA3|E9B4B4|y|.38|터진네갈래의라일락속벽·민트주름
+appam|E2D7B6|6FADA9|F0E6C7|A991B6|E7B6BF|x|.37|얇은레이스그릇의민트·로즈광택
+idli|E7E0C9|8BA9CE|F3EAD4|A789AE|E6CBB5|y|.42|흰쌀원반의펄블루측면·로즈기공
+parotta|CFB374|9A83B3|EAD8AB|4F8C93|E8B5AF|x|.38|여러얇은나선층의보라홈과청록립
+michetta|D0AF73|5A8D9B|E8D5AD|A97899|DEC295|y|.35|다섯구획빵의청록홈·로즈깃
+bread_bowl|BC9254|687DAA|E5CBA0|A07791|BAD5C9|x|.40|빈속사발의인디고내벽·크림테두리
+'''
+_BREAD_ROWS=[[x.strip() for x in row.split('|')] for row in _BREAD_ROWS.strip().splitlines()]
+PALETTES.update({k:{'body':a,'cool':c,'inner':i,'seam':s,'highlight':h,'axis':axis,'cool_share':float(share),'basis':basis} for k,a,c,i,s,h,axis,share,basis in _BREAD_ROWS})
+COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
+
+def _rgb(v):return tuple((int(v[i:i+2],16)/255.)**2.2 for i in (0,2,4))
+
+def _composition(spec,color):
+    """Five silhouette/composition replacements requested from the March sheet."""
+    import numpy as np
+    from calendar_renderer import rotation
+    k=spec.key
+    if k not in {'hazelnut','macadamia','sunflower_seed','cacao_bean','tonka_bean'}:return None
+    b=_Builder(color);p=PALETTES[k];inside=_rgb(p['inner']);seam=_rgb(p['seam']);cream=_rgb(p['highlight'])
+    if k=='hazelnut':
+        # One whole pointed nut in a genuinely ragged surrounding involucre.
+        b.profile([(0,-26),(12,-23),(18,-9),(17,7),(10,21),(0,25)],color=color)
+        for q in range(7):
+            a=q*math.tau/7
+            b.blade((10*math.cos(a),-23,8*math.sin(a)),a*.28,7,29,_rgb(p['cool']),8,notches=2)
+            for j in range(4):
+                rr=12+j*3;xx=-rr*math.sin(a*.28)+10*math.cos(a);yy=-23+rr*math.cos(a*.28)
+                b.tube([(xx,yy,5),(xx+(-1)**j*4,yy+5,6)],.7,_rgb(p['cool']))
+        # A triangular opening in the shell reveals a small faceted kernel face.
+        b.wedge([(-8,-8),(10,-7),(0,15)],1,inside,y=0)
+        mesh,c,m,r=b.parts[-1];v,ix=mesh;mat=rotation((1,0,0),math.pi/2);v[:,:3]=v[:,:3]@mat.T+(0,3,16);v[:,3:]=v[:,3:]@mat.T
+        b.tube([(-8,-5,17),(0,17,17),(10,-4,17)],.6,seam)
+    elif k=='macadamia':
+        # The white round kernel and three thick cracked shell segments form a triangle,
+        # not the hazelnut's previous two-part hemisphere+ball composition.
+        b.ball((0,-5,7),(13,13,13),inside)
+        for q in range(3):
+            a=q*math.tau/3+math.pi/2;cx=19*math.cos(a);cy=19*math.sin(a);pts=[];ix=[]
+            for row in range(14):
+                phi=.15+row/13*math.pi*.72
+                for j in range(17):
+                    th=-.65+j/16*1.3;rr=17
+                    x=rr*math.sin(phi)*math.cos(th);y=rr*math.cos(phi);z=-rr*math.sin(phi)*math.sin(th)
+                    pts.append((cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a),z-6))
+            for row in range(13):
+                for j in range(16):o=row*17+j;n=o+17;ix.extend((o,n,o+1,o+1,n,n+1))
+            b.mesh(pts,ix,_rgb(p['cool']))
+            b.tube([(cx+15*math.cos(a+th),cy+15*math.sin(a+th),4) for th in np.linspace(-.6,.6,25)],.85,cream)
+    elif k=='sunflower_seed':
+        # Two long dark boat shells open apart around a single narrow ivory kernel.
+        for side in (-1,1):
+            pts=[];ix=[]
+            for row in range(25):
+                u=row/24;yy=-30+60*u;ww=6*math.sin(math.pi*u)**.8
+                for j in range(13):
+                    a=j/12*math.pi;pts.append((side*11+ww*math.cos(a)+side*2*u,yy,-5+4*math.sin(a)))
+            for row in range(24):
+                for j in range(12):o=row*13+j;n=o+13;ix.extend((o,n,o+1,o+1,n,n+1))
+            b.mesh(pts,ix,_rgb(p['body']))
+            for j in range(4):
+                off=(j-1.5)*1.8;b.tube([(side*11+off*math.sin(u*math.pi)+side*2*u,-29+58*u,.2) for u in np.linspace(0,1,65)],.25,cream)
+        b.profile([(0,-28),(2,-25),(5,-11),(5,12),(2,25),(0,29)],color=inside,scale=(1,1,.7))
+        b.tube([(0,y,3.7) for y in np.linspace(-23,23,50)],.22,seam)
+    elif k=='tonka_bean':
+        # One narrow, flattened asymmetrical seed with nonuniform ends and relief
+        # wrinkles; deliberately no open shell or duplicate kernels around it.
+        pts=[];ix=[]
+        for row in range(41):
+            u=row/40;yy=-31+62*u;ww=9*math.sin(math.pi*u)**.6*(1+.15*math.sin(u*11))
+            for j in range(25):
+                a=j*math.tau/24;xx=ww*math.cos(a)+2.5*math.sin(u*4);zz=2.7*math.sin(a)*(1+.2*math.sin(yy*.63+j*.7));pts.append((xx,yy,zz))
+        for row in range(40):
+            for j in range(24):o=row*25+j;n=o+25;ix.extend((o,n,o+1,o+1,n,n+1))
+        b.mesh(pts,ix,color)
+        for j in range(9):
+            xx=(j-4)*1.6;b.tube([(xx*math.sin(u*math.pi)+2.5*math.sin(u*4)+.6*math.sin(u*27+j),-29+58*u,2.8+.15*math.cos(u*20+j)) for u in np.linspace(0,1,90)],.28,seam if j%2 else cream)
+    else:
+        # Broad reniform bean half, with an exposed broken end and two nib fragments.
+        pts=[];ix=[]
+        for row in range(33):
+            phi=row/32*math.pi;yy=23*math.cos(phi)
+            for j in range(33):
+                a=j*math.tau/32;r=math.sin(phi);xx=16*r*math.cos(a)+3*math.cos(phi)**2;zz=9*r*math.sin(a)*(1-.23*math.cos(a));pts.append((xx-5,yy+8,zz))
+        for row in range(32):
+            for j in range(32):o=row*33+j;n=o+33;ix.extend((o,n,o+1,o+1,n,n+1))
+        b.mesh(pts,ix,color)
+        b.tube([(-5+2*math.sin(y*.14),y+8,9) for y in np.linspace(-17,17,70)],.75,seam)
+        b.ball((-4,-10,6),(11,5,3),inside)
+        for polygon,pos in [([(-6,-4),(5,-6),(8,4),(-3,7)],(16,-23,3)),([(-4,-5),(6,-2),(1,7)],(2,-32,3))]:
+            b.wedge(polygon,5,inside);mesh,c,m,r=b.parts[-1];v,ii=mesh;mat=rotation((1,0,0),.6);v[:,:3]=v[:,:3]@mat.T+pos;v[:,3:]=v[:,3:]@mat.T
+            b.tube([(pos[0]-4,pos[1]+2,pos[2]+3),(pos[0]+5,pos[1],pos[2]+3)],.5,seam)
+    return b.finish()
+
+
+def _zone_parts(spec,parts):
+    """Split existing surface triangles along real faces/rims/concavities.
+
+    The wide cool plane is an authored reflected-light surface, not a background
+    sticker. Cut faces and dark creases retain their anatomical material role.
+    Surface triangles are reused without fake geometry or separate decor objects.
+    """
+    import numpy as np
+    p=PALETTES[spec.key];axis={'x':0,'y':1,'z':2}[p['axis']];allpos=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=allpos.min(0);hi=allpos.max(0);extent=np.maximum(hi-lo,1e-6);center=(lo+hi)/2
+    palette={role:_rgb(p[role]) for role in ('body','cool','inner','seam','highlight')}
+    source_primary=_rgb(p['body']);out=[]
+    for (v,ix),source_c,m,r in parts:
+        tri=ix.reshape(-1,3)
+        if len(tri)<80:
+            # Subdivide coarse planar facets in-place so a real cut face can hold
+            # distinct rim/light/inside zones without changing its silhouette.
+            vv=[];ii=[]
+            for face in tri:
+                a,b,c=v[face];ab=(a+b)/2;bc=(b+c)/2;ca=(c+a)/2
+                for trip in ((a,ab,ca),(ab,b,bc),(ca,bc,c),(ab,bc,ca)):
+                    start=len(vv);vv.extend(trip);ii.extend((start,start+1,start+2))
+            v=np.asarray(vv,dtype='f4');nn=v[:,3:];nn/=np.maximum(np.linalg.norm(nn,axis=1)[:,None],1e-8);tri=np.asarray(ii,dtype='u4').reshape(-1,3)
+        cent=v[tri,:3].mean(1);normal=v[tri,3:].mean(1);normal/=np.maximum(np.linalg.norm(normal,axis=1)[:,None],1e-8)
+        cc=np.asarray(source_c);is_primary=np.linalg.norm(cc-np.asarray(source_primary))<.03
+        # Actual cut flesh is light; deep grooves are dark. This preserves their
+        # role while reflecting a different hand-selected palette on each object.
+        is_inner=not is_primary and cc.mean()>.43
+        is_seam=not is_primary and cc.max()<.14
+        u=(cent[:,axis]-lo[axis])/extent[axis]
+        side=(cent[:,0]-center[0])/extent[0]
+        cool=(u<p['cool_share']) | ((normal[:,0]<-.30)&(cent[:,2]>center[2]-extent[2]*.2))
+        light=(normal[:,2]>.32)&(normal[:,1]>.08)&(u>.70)
+        rim=(abs(side)>.37)&(normal[:,2]>.1)
+        roles=np.full(len(tri),'inner' if is_inner else 'seam' if is_seam else 'body',dtype=object)
+        roles[cool]='cool'
+        # Avoid washing all large frontal cut faces back into ivory.
+        roles[light]='highlight'
+        roles[rim & ~cool]='inner'
+        roles[(normal[:,1]>.18)&(u>.45)&(u<.64)&~cool]='body'
+        roles[(normal[:,1]<-.12)&(u>.40)&(u<.75)&~cool]='seam'
+        if is_seam:roles[~light & ~cool]='seam'
+        for role in ('body','cool','inner','seam','highlight'):
+            use=tri[roles==role]
+            if not len(use):continue
+            used,inv=np.unique(use.reshape(-1),return_inverse=True);vv=v[used].copy();ii=inv.astype('u4')
+            # Smooth normals are preserved across palette borders; this is a
+            # physical surface zone, not a faceted deformation of the identity.
+            tint=palette[role];metal=.08 if role in ('cool','highlight') else 0.;rough=.60 if role in ('cool','highlight') else .80
+            out.append(((vv,ii),tint,metal,rough))
+    return out
+
+
+def geometry(spec,color,base_parts):
+    if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
+    parts=_composition(spec,color)
+    if parts is None:parts=_v2.geometry(spec,color,base_parts)
+    return _zone_parts(spec,parts)
+
+INTEGRATION={
+ 'candidate_only':True,
+ 'dispatch':'For key in this COLORS use this geometry directly with raw base_parts. It calls visual v2 internally for all non-rebuilt keys; do not run v2 twice.',
+ 'illustrative_palette':'Cool reflected surfaces and contrasting anatomical faces are deliberately stylized, not literal natural pigment claims.',
+ 'march_keys': [row[0] for row in _SEED_ROWS],
+ 'bread_keys':[row[0] for row in _BREAD_ROWS],
+ 'silhouette_replacements':['hazelnut','macadamia','sunflower_seed','cacao_bean','tonka_bean'],
+ 'live_modules_changed':False,
+}
+
+_DESSERT_ROWS='''
+pancake|D5B56F|6E9FAB|EAD8AE|9B729A|EAB4B2|x|.34|겹친원반의민트측면과로즈버터반사
+crepe|D9C08C|9387BB|F0DFB9|597F98|E2ABA9|y|.38|얇은접힘의라일락·청록면분리
+mille_feuille|D0AB6F|6E8EB3|EDDBC0|A66B8E|D6C78A|x|.37|파삭한층의코발트그늘·로즈크림립
+opera_cake|947158|5C7F9B|DAB9B4|715183|DEBA7B|y|.42|커피층의초콜릿·페트롤·로즈단면
+swiss_roll|D5B678|A180AA|EDDDBD|577F9C|B6D8D0|x|.35|나선크림의퍼플안벽·터키색겉면
+baumkuchen|C7A164|718AAE|E7D2AB|A16F8D|C6D7B6|y|.39|동심나이테의블루층·로즈반사
+cheesecake|E4CF8D|75A8B7|F3E3B5|AC87B0|E8B8B7|x|.40|레몬쐐기의블루측면·라일락크러스트립
+pavlova|EADFCC|9AADD2|F2E8D6|AD7D9D|B8D8CD|y|.36|머랭둥지의펄블루·로즈안쪽·민트그늘
+panna_cotta|E8DDC5|7DAFC4|F0D5D4|A784B6|DDD08B|x|.42|흰푸딩곡면의넓은스카이블루·로즈윗면
+creme_brulee|CEAA60|8A83B4|E7CE9F|547F96|E6B3B6|y|.35|탄설탕판의골드·보라반사·청록라메킨측면
+flan|D9B568|639A9E|E9D6AC|A57298|D9ACAE|x|.38|캐러멜원뿔대의터키측면·로즈광택
+lokum|D8A1B1|6F9AB9|E8CBD6|8F669F|EDD990|y|.40|로즈분가루사각면의블루와레몬광택
+halva|CDBB8A|8F85B2|E5D8B4|5E8C92|E0B7B8|x|.39|참깨결쐐기의라일락·민트반사
+marzipan|D9C48E|80AABD|ECD7AB|AD83AF|E3B6A4|y|.36|아몬드반죽의스카이블루절단면·로즈능선
+nougat|E0D3AC|91A8C6|EDD5BF|9D739C|BCD49E|x|.40|밝은사각과자의블루속벽·로즈견과자리
+mochi|D7ACBF|7CA7B5|ECD5D2|906FAD|E7D591|y|.41|로즈찹쌀껍질의민트곡면·보라팥자리
+ dorayaki|C29A56|817CB0|E4CBA6|547E8F|E5B4AE|x|.37|두원반사이의퍼플팥층·청록빵측면
+ tanghulu|C96963|638EB8|EAC7BE|81578B|BDD9D4|y|.34|설탕막의로즈·블루반사와크림광택
+sachertorte|805B4B|527F9D|C997A4|77598D|D9B978|x|.50|초콜릿쐐기의페트롤코팅·로즈잼층
+ dobos_torte|BC9758|8B7AAF|E3CCAB|4C8591|DFADA8|y|.38|캐러멜부채의보라그늘·민트크림층
+black_forest|74534E|668FAD|DDB7C4|805E9E|B6D8CF|x|.42|짙은시트의블루·로즈크림·보라체리반사
+ tiramisu|B69B7A|6D94AA|E1C9B8|946E9D|D8C98C|y|.41|코코아층의쿨블루·로즈마스카르포네
+charlotte_cake|D1B77D|818DBB|E8D4B5|A675A0|BDD9CE|x|.38|비스킷울타리의라일락측면·민트크림원통
+fraiser|D8AAB0|689DAC|EBD1CC|925E8C|D5D587|y|.36|딸기단면의로즈·페트롤반사·레몬립
+saint_honore|C99F5C|8392BD|E9D7B8|AA719C|B4D1BF|x|.37|슈고리의블루측면·로즈크림능선
+paris_brest|C2A16A|5C929B|E5CFB0|9673A7|E4B4B1|y|.40|고리슈의터키그늘·라일락크림층
+mont_blanc|B69A7B|8C7AAD|DFC4B4|4D8194|D9BF88|x|.43|밤크림실의퍼플골·청록반사·로즈절단면
+baked_alaska|E4D9C5|82ADC5|EFDECF|AA84B4|D2D591|y|.41|머랭봉우리의스카이블루그늘·로즈끝
+trifle|CEA7B8|5999A4|E4CBD3|8B6CAE|E3D18D|x|.40|유리속수평층의로즈·청록·라일락대비
+clafoutis|D1BD83|8B86B2|E5D4B1|647E98|DFA7B5|y|.37|커스터드평면의라일락음영·블루과일자리
+far_breton|C8B17B|69959F|E2CBAF|9673A3|DCADA8|x|.39|두꺼운절단면의터키그늘·자두플럼층
+rice_pudding|E3D8BA|91AEC9|EEDCC6|AC86B2|E5CD91|y|.41|쌀크림낟알의펄블루·로즈·레몬
+semolina_halva|C7AA6A|8B7FB1|E2CEA6|4F8799|DFB0AD|x|.40|주름진곡물원뿔대의퍼플홈·청록측면
+kulfi|D5C386|68A1AE|E9D9AE|9A7AAD|E3B6B5|y|.39|긴냉과원뿔의민트벽·로즈견과면
+ granita|B7D3D4|898DC4|E3CCD8|5A90A9|DDD68E|x|.43|얼음파편의아이스블루·라벤더·로즈반사
+cassata|B9CE9A|668EB8|E3D8B9|A679A3|E4B9AE|y|.36|밝은피스타치오코팅의블루측면·로즈과일층
+malabi|E2CBD0|74A8B5|EEDBDD|9A7EAF|DED48F|x|.40|우유푸딩의로즈윗면·민트곡면·라일락시럽면
+'''
+_DESSERT_ROWS=[[x.strip() for x in row.split('|')] for row in _DESSERT_ROWS.strip().splitlines()]
+PALETTES.update({k:{'body':a,'cool':c,'inner':i,'seam':s,'highlight':h,'axis':axis,'cool_share':float(share),'basis':basis} for k,a,c,i,s,h,axis,share,basis in _DESSERT_ROWS})
+COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
+INTEGRATION['dessert_keys']=[row[0] for row in _DESSERT_ROWS]
+
--- before/src/botanical_drink_scenes46.py
+++ after/src/botanical_drink_scenes46.py
@@ -0,0 +1,240 @@
+"""Drink production compositions requested from the actual 2029-12 GPU sheet.
+All 32 identities stay unchanged. Ingredient/process geometry is part of the drink
+composition, never registered as new materials or extra date assignments.
+"""
+import math
+from types import MappingProxyType
+import decade_botanical_b04_46 as _src
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+_KEYS=tuple(_src._GROUPS['botanical_b04_drinks'])
+COLORS=MappingProxyType({k:_src.COLORS[k] for k in _KEYS})
+PALETTES={k:_src._PALETTES[k] for k in _KEYS}
+def _rgb(h):return _src._rgb(h)
+def _place(b,parts,pos,scale=1,angles=(0,0,0)):b.parts+=_copy_pose(parts,angles,(scale,scale,scale),pos)
+def _cup(b,s,pos=(-13,-19,-2),scale=.5,angle=0):_place(b,_src.geometry(s,(1,1,1)),pos,scale,(0,0,angle))
+def _pot(b,pos,r,h,body,liquid,angle=0):
+ q=_Builder(body);q.profile([(0,-h/2),(r*.55,-h/2),(r,h*.15),(r*.92,h/2),(r*.8,h/2),(r*.7,0),(0,-h*.33)],color=body);q.ball((0,h*.35,0),(r*.81,.7,r*.81),liquid)
+ q.ring((0,h/2,0),r*.90,.7,body);_place(b,q.finish(.65),pos,1,(0,0,angle))
+def _leaf(b,pos,angle,w,l,c):b.blade(pos,angle,w,l,c,2)
+def _whisk(b,pos,angle,length,wood):
+ q=_Builder(wood);q.tube([(0,0,0),(0,length,0)],.8,wood)
+ for j in range(14):t=j*math.tau/14;q.tube([(0,0,0),(3.5*math.cos(t),-6,3.5*math.sin(t)),(4*math.cos(t),-13,4*math.sin(t)),(1.6*math.cos(t),-16,1.6*math.sin(t))],.2,wood)
+ _place(b,q.finish(),pos,1,(0,0,angle))
+def _stream(b,start,end,r,c,bend=0):
+ np=b.np;b.tube([(start[0]*(1-u)+end[0]*u+bend*math.sin(u*math.pi),start[1]*(1-u)+end[1]*u,start[2]*(1-u)+end[2]*u) for u in np.linspace(0,1,70)],r,c)
+def _mound(b,pos,rx,ry,rz,c,count=50,grain=(1,.6,1)):
+ for j in range(count):
+  t=j*2.4;rr=math.sqrt(j/count);b.ball((pos[0]+rx*rr*math.cos(t),pos[1]+ry*(1-rr*rr),pos[2]+rz*rr*math.sin(t)),grain,c)
+def _carafe(b,pos,body,inside,angle):
+ q=_Builder(body);q.profile([(0,-14),(9,-14),(13,0),(7,11),(5,18),(0,18)],color=body);q.ball((0,18,0),(4,.4,4),inside);q.tube([(9,10,0),(19,9,0),(20,-4,0),(12,-10,0)],1,inside);_place(b,q.finish(.25),pos,1,(0,0,angle))
+
+def geometry(spec,color,base_parts=None):
+ k=spec.key
+ if k not in COLORS:raise KeyError(k)
+ a,inside,accent=tuple(_rgb(c) for c in PALETTES[k]);b=_Builder(a);np=b.np;wood=_rgb('B18B58');green=_rgb('477B56');white=_rgb('EDE3C9');dark=_rgb('403541')
+ if k=='matcha_drink':
+  _cup(b,spec,(-3,-17,0),.73);_whisk(b,(6,0,8),-.45,33,wood)
+  _mound(b,(-25,-17,8),7,3,6,a,35,(.5,.3,.5))
+ elif k=='mate_drink':
+  _cup(b,spec,(-13,-11,0),.76)
+  # Fresh yerba leaves branch from the opposite side of the characteristic gourd.
+  b.tube([(12,-29,-2),(16,4,-2),(23,26,-2)],.65,wood)
+  for j in range(6):
+   y=-19+j*7
+   for ss in (-1,1):_leaf(b,(14+j,y,-2),ss*.8,3,12,green if j%2 else inside)
+ elif k=='rooibos_drink':
+  _cup(b,spec,(-13,-18,0),.58)
+  for j in range(3):
+   x=10+j*5;b.tube([(x,-20,-3),(x-5,30-j*4,-3)],.4,wood)
+   for q in range(15):
+    y=-15+q*2.7
+    for ss in (-1,1):b.tube([(x-q*.25,y,-2),(x-q*.25+ss*4,y+2,-2)],.22,accent if q%4 else a)
+ elif k=='hibiscus_infusion':
+  _cup(b,spec,(-14,-17,0),.57)
+  # Large fleshy roselle calyx, the actual infusion ingredient, cut open.
+  for j in range(5):t=j*math.tau/5;_leaf(b,(15,5,0),t,5,23,a)
+  b.ball((15,5,2),(7,10,5),accent);b.ball((15,5,6),(5,8,1),inside)
+  b.tube([(15,-8,0),(20,-18,0)],.8,green)
+ elif k=='horchata_drink':
+  _pot(b,(-13,-20,0),15,12,accent,inside)
+  # A straining cloth bag visibly releases the white nut suspension.
+  q=_Builder(white);q.profile([(0,-11),(8,-10),(10,1),(4,12),(0,14)],color=white)
+  for j in range(9):t=j*math.tau/9;q.tube([(3*math.cos(t),12,3*math.sin(t)),(9*math.cos(t),-2,9*math.sin(t)),(1*math.cos(t),-11,1*math.sin(t))],.2,accent)
+  _place(b,q.finish(),(13,16,2),1,(0,0,-.35));_stream(b,(15,5,3),(-10,-12,3),1.1,inside,3)
+  for x,y in [(20,-15),(28,-19),(24,-27)]:b.ball((x,y,5),(3,4,2.5),wood);b.tube([(x,y-3,7),(x,y+3,7)],.25,accent)
+ elif k=='boza_drink':
+  _cup(b,spec,(-16,-22,0),.46);_carafe(b,(12,10,0),accent,a,.78);_stream(b,(2,17,5),(-14,-12,4),1.5,a,3)
+  for j in range(5):b.ball((-23+j*4,-26,8),(1.5,1.5,1.4),inside)
+ elif k=='kvass_drink':
+  _cup(b,spec,(-18,-16,0),.51)
+  # Fermentation vessel with actual dark rye bread chunks at the open top.
+  _pot(b,(13,4,-4),16,37,accent,a)
+  for x,y,z in [(7,17,4),(19,15,3),(11,20,-4)]:
+   b.box((x,y,z),(9,6,8),dark,angle=.24);b.box((x,y+3.3,z),(7,.3,6),wood,angle=.24)
+  for j in range(6):t=j*2.4;b.ball((13+8*math.cos(t),19,8*math.sin(t)),(.7,.4,.7),inside)
+ elif k=='salep_drink':
+  _cup(b,spec,(-15,-20,0),.52)
+  # A spoon lifts the thick hot starch drink into a continuous hanging ribbon.
+  b.ball((13,20,3),(8,1,5),accent);b.tube([(18,20,3),(32,31,3)],.7,wood);b.ball((12,21,3),(6,.8,4),inside)
+  _stream(b,(10,20,3),(-14,-10,5),1.35,inside,-2)
+  for j,(x,y) in enumerate([(20,-18),(29,-22)]):b.ball((x,y,3),(3.5,6,2.8),white);b.tube([(x,y+5,3),(x+2,y+9,3)],.3,accent)
+ elif k=='sikhye_drink':
+  _cup(b,spec,(-8,-15,0),.76)
+  # Malt mesh pouch pulled from sweet rice liquid; rice grains remain visible.
+  q=_Builder(wood);q.ball((0,0,0),(11,13,7),inside)
+  for j in range(9):x=(j-4)*2;q.tube([(x,-10,6),(x,10,6)],.18,wood)
+  for y in range(-10,11,3):q.tube([(-8,y,6),(8,y,6)],.18,wood)
+  q.tube([(0,11,0),(3,25,0)],.4,accent);_place(b,q.finish(),(20,16,-1),.8)
+  _stream(b,(17,5,0),(3,-5,4),.3,a,1)
+ elif k=='sujeonggwa_drink':
+  _pot(b,(0,-13,0),26,21,accent,a)
+  # Large flattened dried persimmon and cinnamon bark visibly infuse together.
+  b.ball((-8,-2,10),(10,3,9),_rgb('B56934'));b.ring((-8,1,10),6,.4,inside)
+  for j in range(2):
+   q=_Builder(wood);q.tube([(0,-18,0),(0,18,0)],2.4,wood);q.tube([(1,-18,1),(1,18,1)],.4,a);_place(b,q.finish(),(12+j*6,10,0),1,(0,0,.6+j*.3))
+ elif k=='cendol_drink':
+  _cup(b,spec,(-9,-22,0),.48)
+  # Slotted pressing tray produces the green rice-starch jelly over the drink.
+  b.box((8,22,0),(35,3,24),accent)
+  for j in range(18):
+   x=-5+j%6*5;z=-8+j//6*6;b.ring((x,20,z),1,.25,inside)
+   if j%2==0:_stream(b,(x,20,z),(-8+(j%5-2)*2,-10,z*.4+4),.65,a,(-1)**j*2)
+  b.box((8,28,0),(26,3,18),inside);b.tube([(8,30,0),(8,40,0)],1.3,wood)
+ elif k=='falooda_drink':
+  _cup(b,spec,(-10,-10,0),.68)
+  b.ball((17,28,3),(6,.8,4),accent);b.tube([(21,28,3),(30,39,3)],.6,accent)
+  for j in range(13):_stream(b,(13+(j-6)*.5,28,4),(-7+(j-6)*.7,8,6),.24,a,1.5*math.sin(j))
+ elif k=='bubble_tea_drink':
+  _cup(b,spec,(-16,-20,0),.55)
+  # A metal shaker pours the pearl milk tea; dark pearls follow the stream.
+  q=_Builder(accent);q.profile([(0,-16),(9,-16),(10,12),(6,17),(0,17)],color=accent);q.ring((0,13,0),9,.5,inside);_place(b,q.finish(),(15,17,0),1,(0,0,.9))
+  _stream(b,(3,24,4),(-15,-5,4),1.2,a,4)
+  for j in range(8):u=j/7;b.ball((3*(1-u)-15*u+4*math.sin(u*math.pi),24*(1-u)-5*u,5),(1.7,1.7,1.7),dark)
+ elif k=='lassi_drink':
+  # Churning scene, rather than a fourth beige serving tumbler.
+  _pot(b,(0,-12,0),23,34,_rgb('9C7657'),inside)
+  b.tube([(0,-12,0),(0,36,0)],1.1,wood)
+  for j in range(5):t=j*math.tau/5;b.box((4*math.cos(t),-6,4*math.sin(t)),(2,9,2),wood,angle=t)
+  for j in range(55):t=j*2.4;r=17*math.sqrt(j/55);b.ball((r*math.cos(t),1.5,r*math.sin(t)),(.8,.3,.8),white)
+  b.tube([(-13,27,0),(13,27,0)],.5,accent);_cup(b,spec,(27,-24,8),.25)
+ elif k=='airag_drink':
+  # UNESCO khokhuur leather fermentation bag with churning paddle and milk.
+  b.profile([(0,-29),(16,-28),(21,-9),(17,12),(8,22),(8,28),(0,28)],color=_rgb('956845'),scale=(1,1,.43))
+  b.ball((0,27,0),(7,.6,3),inside);b.tube([(0,7,0),(0,42,0)],.7,wood)
+  for ss in (-1,1):b.tube([(ss*8,21,0),(ss*25,12,0),(ss*23,-11,0)],.7,accent)
+  for j in range(10):b.tube([(-14,-23+j*4,7),(14,-23+j*4,7)],.2,wood)
+  _cup(b,spec,(26,-24,8),.33)
+ elif k=='amazake_drink':
+  _cup(b,spec,(-17,-19,0),.46)
+  # Koji rice clumps on a shallow wooden tray visibly identify the grain mash.
+  b.box((14,10,0),(32,3,29),wood)
+  for ss in (-1,1):b.box((14+ss*16,13,0),(1.5,6,30),accent);b.box((14,13,ss*14),(32,6,1.5),accent)
+  _mound(b,(14,13,0),13,3,11,inside,110,(.6,.45,1.1))
+  _stream(b,(0,11,7),(-14,-8,5),.7,a,-2)
+ elif k=='makgeolli_drink':
+  _cup(b,spec,(-13,-20,0),.65)
+  # Broad kettle with arched handle pours cloudy rice wine into a low metal bowl.
+  q=_Builder(accent);q.profile([(0,-12),(14,-12),(17,1),(10,12),(0,12)],color=accent)
+  q.tube([(-14,0,0),(-23,5,0),(-27,14,0)],2.2,accent);q.tube([(-12,9,0),(-9,25,0),(9,25,0),(12,9,0)],.8,wood)
+  _place(b,q.finish(),(15,15,0),.9,(0,0,.37));_stream(b,(-10,24,2),(-15,-8,4),1.0,inside,3)
+ elif k=='jaljeera_drink':
+  _cup(b,spec,(-21,-22,0),.40)
+  # Mint/cumin grinding in a squat mortar is the principal action.
+  _pot(b,(11,-4,0),18,19,accent,a)
+  b.tube([(9,-2,4),(25,28,4)],3,wood);b.ball((9,-2,4),(4,5,4),wood)
+  for j in range(8):t=j*2.4;_leaf(b,(10+7*math.cos(t),1,7*math.sin(t)),t,2.7,10,green)
+  for j in range(10):b.ball((9+(j%5-2)*3,3,(j//5-1)*6),(.3,.2,.9),wood)
+ elif k=='aam_panna_drink':
+  _cup(b,spec,(-17,-20,0),.46)
+  # Roasted unripe mango splits open above the glass; pale pulp is visible.
+  b.ball((13,13,0),(14,21,10),green);b.ball((13,13,8),(11,17,1.5),inside)
+  for j in range(14):t=j*2.4;r=math.sqrt(j/14);b.ball((13+12*r*math.cos(t),13+18*r*math.sin(t),9),(.8,1.4,.25),dark)
+  _stream(b,(8,-2,9),(-15,-9,5),1.5,a,2)
+ elif k=='atole_drink':
+  _pot(b,(-3,-17,0),24,24,accent,inside)
+  # A large ladle demonstrates the cooked masa drink's thick, continuous flow.
+  b.ball((15,20,3),(10,2,8),accent);b.ball((15,22,3),(8,.8,6),a);b.tube([(22,20,3),(35,38,3)],.9,wood)
+  _stream(b,(9,20,5),(-7,-4,5),2,a,1)
+  for j in range(6):b.ball((-25+j*3,-27,12),(1.2,.8,1.8),inside)
+ elif k=='tejuino_drink':
+  _cup(b,spec,(0,-16,0),.76)
+  # A high mound of shaved ice and a lime wheel dominate the squat serving.
+  for j in range(90):t=j*2.4;u=j/89;r=16*(1-u);b.box((r*math.cos(t),-1+24*u,r*math.sin(t)+6),(2,1.5,2),inside,angle=t)
+  q=_Builder(green);q.profile([(0,-1),(9,-1),(9,1),(0,1)],color=green);q.profile([(0,1.2),(7.5,1.2),(7.5,1.6),(0,1.6)],color=white);_place(b,q.finish(math.pi/2),(17,13,9),1,(0,0,.3))
+ elif k=='pulque_drink':
+  # A wide, vigorously foaming fermentation tub, behind cut agave source leaves.
+  _pot(b,(-4,-4,-4),25,36,_rgb('AA8262'),inside)
+  for j in range(80):t=j*2.4;r=21*math.sqrt(j/80);b.ball((-4+r*math.cos(t),10+j%2,r*math.sin(t)),(1.3,.7,1.3),white)
+  for j in range(5):_leaf(b,(10,-31,8),(j-2)*.45,3,26,green)
+  _cup(b,spec,(29,-20,12),.26)
+ elif k=='tej_drink':
+  _cup(b,spec,(-10,-11,0),.74)
+  # Honeycomb ingredient and an unbroken amber honey thread identify the mead.
+  for row in range(4):
+   for j in range(4):
+    x=10+j*4+(row%2)*2;y=14+row*3.5;points=[(x+2.2*math.cos(t),y+2.2*math.sin(t),1) for t in np.linspace(0,math.tau,7)];b.tube(points,.4,accent)
+  _stream(b,(10,13,1),(-6,11,3),.65,a,1)
+ elif k=='kombucha_drink':
+  _cup(b,spec,(-10,-18,-2),.62)
+  # Lifted, folded cellulose SCOBY is much larger than a decorative tea topping.
+  pts=[(15+12*math.sin(u*math.pi),7+28*u,4*math.cos(u*5)) for u in np.linspace(0,1,60)];_src._ribbon(b,pts,11,inside,3)
+  for j in range(3):_stream(b,(16+j*4,7,4),(-4+j*3,-4,5),.25,a,1)
+  b.tube([(21,33,2),(34,40,2)],.7,wood)
+ elif k=='switchel_drink':
+  _cup(b,spec,(-17,-18,0),.49)
+  # Vinegar crock and molasses ribbon contrast with the pale ginger rhizome.
+  _carafe(b,(14,15,0),accent,a,.6);_stream(b,(5,25,4),(-16,-5,4),.65,dark,4)
+  for x,y in [(14,-17),(22,-22),(28,-16)]:b.ball((x,y,5),(6,4,3),wood)
+  for x,y in [(14,-17),(28,-16)]:b.ring((x,y,7),2,.3,inside,axis='z')
+ elif k=='eggnog_drink':
+  _pot(b,(0,-15,0),26,23,accent,inside);_whisk(b,(4,0,8),-.65,27,wood)
+  # Cracked shell, exposed yolk, and the punch bowl are one preparation scene.
+  q=_Builder(white);q.profile([(0,-7),(7,-7),(9,-1),(7,3),(0,3)],color=white);q.ball((0,2.5,0),(6,.4,6),a);_place(b,q.finish(.6),(-25,-11,10),1)
+  for j in range(55):t=j*2.4;r=21*math.sqrt(j/55);b.ball((r*math.cos(t),-4,r*math.sin(t)),(.9,.4,.9),inside)
+ elif k=='chicha_morada_drink':
+  _cup(b,spec,(-18,-21,0),.46)
+  # Purple maize cob has rows of large purple kernels, not a generic glass garnish.
+  for row in range(13):
+   y=-11+row*3.3;r=6*math.sin((row+1)/14*math.pi)**.4
+   for j in range(9):t=j*math.tau/9;b.ball((14+r*math.cos(t),y,r*math.sin(t)),(1.6,2,1.4),a if j%3 else accent)
+  for ss in (-1,1):_leaf(b,(14,-18,-2),ss*.35,4,26,wood)
+ elif k=='palm_toddy_drink':
+  _pot(b,(-13,-19,0),18,16,accent,inside)
+  # A cut palm inflorescence drains into a suspended collection pot.
+  b.tube([(14,-22,-3),(17,0,-3),(13,23,-3),(25,34,-3)],2.5,wood)
+  for j in range(8):b.tube([(14,17+j*1.5,-3),(25+j%3*2,13+j*1.4,-2)],.5,green)
+  _stream(b,(13,24,-1),(-11,-9,4),.35,white,-5)
+  b.tube([(-28,-12,0),(-18,12,0),(-2,-12,0)],.4,wood)
+ elif k=='sugarcane_juice_drink':
+  _cup(b,spec,(-17,-23,0),.38)
+  # Two counter-rotating press rollers physically squeeze a cane stalk.
+  for yy in (8,21):
+   q=_Builder(accent);q.profile([(0,-14),(6,-14),(6,14),(0,14)],color=accent);_place(b,q.finish(),(9,yy,0),1,(0,0,math.pi/2))
+  b.tube([(-22,16,0),(33,16,0)],1.8,green)
+  for x in range(-20,34,8):b.ring((x,16,0),1.8,.3,wood,axis='z')
+  _stream(b,(9,6,0),(-16,-12,4),.75,a,1)
+  for ss in (-1,1):b.box((9+ss*17,14,-3),(2,29,3),accent)
+ elif k=='lemonade_drink':
+  _cup(b,spec,(13,0,-1),.80,-.5)
+  q=_Builder(inside);q.profile([(0,-15),(8,-15),(9,8),(0,8)],color=inside);q.ball((0,8,0),(8,.4,8),a);_place(b,q.finish(.5),(-23,-23,5),.7)
+  _stream(b,(-8,19,4),(-23,-17,6),.7,a,-4)
+  for x,y in [(-18,25),(-8,31)]:b.ball((x,y,2),(6,4,3),a);b.tube([(x-5,y,5),(x+5,y,5)],.3,inside)
+ elif k=='sattu_drink':
+  _cup(b,spec,(-17,-22,0),.42)
+  # Roasted chickpea flour mound and a loaded spoon contrast with a small cup.
+  _mound(b,(16,-15,3),17,12,13,a,150,(.65,.45,.6))
+  b.ball((14,19,3),(9,1,6),accent);b.tube([(20,19,3),(33,30,3)],.7,wood);b.ball((14,20,3),(7,.7,4),a)
+  for j in range(25):u=j/24;b.ball((13*(1-u)-17*u+math.sin(u*8),18*(1-u)-11*u,4),(.35,.45,.35),inside)
+ elif k=='kanji_drink':
+  _cup(b,spec,(-6,-8,-2),.76)
+  # Visible long fermented carrot batons and a peeled cloth cover at the mouth.
+  for j in range(5):b.box((-14+j*5,5+j%2*4,9),(2,34,2),inside,angle=(j-2)*.08)
+  _src._ribbon(b,[(8+u*24,13+12*math.sin(u*2),3) for u in np.linspace(0,1,35)],6,white,2)
+  for j in range(30):t=j*2.4;r=10*math.sqrt(j/30);b.ball((-5+r*math.cos(t),12,r*math.sin(t)+8),(.4,.3,.4),dark)
+ else:raise KeyError(k)
+ parts=b.finish();xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
+ for (v,ix),c,m,r in parts:
+  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
+ return out
+INTEGRATION={'candidate_only':True,'source_modules_modified':False,'new_material_count':0,'replacement_keys':list(_KEYS),'gpu_review_status':'pending_parent','scene_scope':'Ingredients and process tools belong to existing drink compositions; no extra dates or identities.'}
--- before/src/botanical_durian_material46.py
+++ after/src/botanical_durian_material46.py
@@ -0,0 +1,29 @@
+"""Durian-only follow-up after actual GPU review: husk and flesh separation."""
+import math
+from types import MappingProxyType
+from decade_botanical_b02_46 import _Builder
+import botanical_inventory_shape46 as _shape
+from botanical_visual46 import _copy_pose,_linear
+COLORS=MappingProxyType({'durian':'#53682D'})
+def geometry(spec,color,base_parts=None):
+ if spec.key!='durian':raise KeyError(spec.key)
+ shell=_linear('#53682D');spine=_linear('#6F5735');inner_husk=_linear('#C7BC8D');flesh=_linear('#F0DCA7');b=_Builder(shell);np=b.np
+ for cx,cy,angle,scale in [(-16,3,-.40,.83),(15,1,.45,.86),(0,-11,0,.78)]:
+  q=_Builder(shell);_shape._boat(q,(0,0,0),14,28,8,shell,inner_husk)
+  # A substantial dark outer cut edge, anatomically separate from pale pith.
+  for ss in (-1,1):
+   pts=[(ss*13.8*math.cos(t),27.8*math.sin(t),1.2) for t in np.linspace(-math.pi/2,math.pi/2,70)]
+   q.tube(pts,1.35,shell)
+   for j in range(15):
+    t=-1.35+j*.19;x=ss*14*math.cos(t);y=27*math.sin(t)
+    q.tube([(x,y,.7),(x+ss*3.2,y+1.5,.5)],.75,spine)
+  for j in range(4):
+   y=-16+j*10;q.ball(((-1)**j*1.7,y,2),(6.0,8,3.7),flesh)
+   q.tube([(-2,y-5,5.6),(-.5,y,6),(0,y+5,5.6)],.19,inner_husk)
+  b.parts+=_copy_pose(q.finish(),(0,0,angle),(scale,scale,scale),(cx,cy,0))
+ b.tube([(0,19,-4),(0,34,-4)],1.9,spine)
+ parts=b.finish();xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
+ for (v,ix),c,m,r in parts:
+  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
+ return out
+INTEGRATION={'candidate_only':True,'source_modules_modified':False,'new_material_count':0,'gpu_review_status':'pending_parent','reason':'Actual GPU: three yellow valves resembled a banana cluster. Dark olive husk, brown thorns, beige pith and cream arils now occupy separate physical parts.'}
--- before/src/botanical_festive46.py
+++ after/src/botanical_festive46.py
@@ -0,0 +1,193 @@
+"""V4 ritual objects candidate: hand authored named material palettes.
+Actual paper, cloth, wood, metal, pastry and food components remain separate.
+No event dates, keys, source geometry or registry entries are changed.
+"""
+from types import MappingProxyType
+import botanical_visual46 as _v2
+_MARKER=(.12345,.54321,.23456)
+def _rgb(h):return _v2._linear('#'+h)
+def _same(a,b):return max(abs(float(x)-float(y)) for x,y in zip(a,b))<2e-5
+_ROWS='''
+aarti_thali|C6A12B|E8D27D|B53838
+advent_calendar|386A83|E9CF96|C84B46
+advent_wreath|28654F|E3C67B|A83B65
+akabeko|C93037|E7CDA1|293D5C
+babka|965237|D9AE64|563146
+barmbrack|7B623E|D1B37E|633448
+barong_mask|BE5238|EBC84F|367D78
+bauta_mask|DFDED6|B4C7D2|A46A3C
+besamim_tower|6F9CA9|D6E1D7|B49145
+buso_mask|924F35|D6A66C|3E5B62
+catrina_figure|425A95|E3D8C5|D34886
+cay_neu|4C9A6D|D0C483|C53B5F
+challah|D49F32|F0D179|86502A
+cheoyong_mask|BD3A37|E2C260|3C6D7E
+chimaki|397E68|D5D4A3|A58749
+chinese_endless_knot|B92145|E4BA48|743B64
+chinese_lion_head|E0A72A|D4E0BE|C32D57
+christingle|E9891E|E8DCA3|B92C42
+christmas_bauble|285A9A|C4D8E5|D5AC3F
+christmas_cracker|9050AE|E3C86A|C74377
+christmas_pudding|523631|DCC7A0|A92E41
+christmas_stocking|B9334A|E9DDC2|337769
+colomba_pasquale|B9843C|E4C38C|817646
+dano_fan|D5BE70|E9DFC3|477E9A
+daruma|C92C39|E6D7B8|293B54
+deepalakshmi|B98C28|E5C16B|8B334A
+dhunuchi|A05938|D7AD71|E1C35F
+dreidel|3F789E|D1DCCE|B99B42
+ema_plaque|C28D54|E8CAA0|924B60
+etrog_box|90A8B4|D1DDD7|D2AE31
+faworki|D3B061|F0DEAD|AA7E45
+firecracker_chain|C72A34|E3B52F|4D4B75
+garba_pot|BA6737|EDC962|3D7C83
+gegant|437C6C|E3B88B|A74062
+ghanta|C59E3A|EDD486|4B6A83
+ghevar|D3A529|F1D484|9D6A2F
+gohei|DDE7E5|AAC8CF|775F8B
+gujiya|C2994C|E8CB8C|876239
+hagoita|C36F8C|EDD5C0|3D6588
+hahoetal|AC6E35|DFB77E|613B2F
+hamantaschen|BB7D40|DCC18C|7C344B
+hamaya|D8BD83|A7CBD2|B13E5F
+hanukkiah|538AA6|C6DCE2|D9B64B
+havdalah_candle|CA8D46|EBD7A7|5A4B94
+himmeli|CFAC3C|EAD683|536C86
+hina_dolls|5A4B9E|E9D2B0|C33764
+hongbao|C82641|E4BB32|7C355E
+hot_cross_bun|AA783C|ECD6A1|785035
+imarti|D85F1B|F0AD45|A43B22
+inu_hariko|E5D8C9|B8CBD5|C84755
+jalebi|EA9516|F3C24A|AA621F
+jangseung|8E5136|CA9460|3E626B
+jegi|DFB84F|E8D6B3|C74480
+julbock|C9A954|E4CE86|A7413A
+jultomte|A83B61|E2DACA|446A86
+kabuto_display|3F526D|D8BC54|A93748
+kadomatsu|418252|CFBC73|A74857
+kagami_mochi|DEDCC8|E8B84B|3F7C6A
+kalash|BD7B2C|E0B864|2F7B71
+kapala|D8CABB|EDDCC3|98536E
+kashiwamochi|4D8754|E6DEC0|A58052
+khakkhara|B6A06E|DAD8C7|4D6985
+king_cake|8F4A99|E6C443|4B9365
+kleicha|A87837|DEC187|75472F
+koinobori|317DA5|CEDDD5|C1465E
+kourabiedes|E2D5BB|B69D7B|9F6C4E
+kransekake|AF8E58|E4D5B1|916642
+krapfen|B9893E|E5CB8A|B3395D
+krathong|509B80|D4C260|C4488A
+kukeri_mask|7F5442|CDB592|BD3F57
+kulich|BF8849|E9D3AF|A95677
+kumade|AD864D|E3C776|B33549
+laddoo|E0AE21|F3D577|B07826
+lakshmi_paduka|D0A237|E9CD7A|9B3D57
+latke|A08A43|D3C17B|715C32
+lebkuchen|885037|CAA36D|C58252
+lotus_lantern|CE338A|EAC571|3A8D76
+lulav_bundle|4D865C|C3C46A|896748
+maamoul|D2BA81|EFE0B2|9B794F
+mabkhara|BE923C|E2C475|426C81
+mandala_offering|BEA031|E7D17E|53847A
+maneki_neko|E0D9C2|B5CDBB|C23A51
+mari_lwyd|D9DDE1|A8BFD0|BD478A
+matzah|C3B083|E3D5AD|8C744E
+megillah_case|3D7A87|CCB451|B8546E
+melomakarono|A96930|D9A95A|6D4D32
+menorah|C1A23D|E4CF86|546D8D
+mince_pie|B98549|E2C696|73423B
+misbaha|5D3D86|C29BA6|D1AE4C
+mizuhiki|B72B50|E2C175|456D89
+modak|DAD3AD|F2E6BD|9A7B51
+moravian_star|E1C438|F4E29A|967943
+nativity_manger|947746|D1BA85|657F71
+nilavilakku|C7A431|EAD280|9C663B
+ofrenda_sugar_skull|DFD5C9|C53D83|488CA0
+omamori|6852A1|DBC78B|BB4E7D
+omikuji|DDE4DE|B9CED3|C25070
+paczki|B7753D|E1BF85|8C2E51
+palace_lantern|C93243|DDB439|3B7288
+pan_de_muerto|C68C41|E6C483|8D5A32
+pandoro|D7B238|F0D780|AD7933
+panettone|A66E36|DCC08A|8A3C4A
+papel_picado|AC3B9F|E7B557|3A9B9B
+paper_chain|D65668|E5BA42|3C91A0
+parade_dragon|3B9561|E4B93B|B82D4B
+parkin|72503B|BDA073|8C5C42
+parol|D8B823|C5D9D8|4B769A
+phurba|4B606D|B8B39C|A84054
+pichkari|3C82B1|D9B844|CA4783
+pizzelle|BEA55F|E1CD94|89743E
+plague_doctor_mask|8F7562|D3C5A9|5A485C
+prayer_wheel|AA7B36|DDC46F|337A83
+qatayef|C3A15B|E4CD9B|8E6A3C
+rabbit_lantern|E7D2DF|B4CCD8|C44A8C
+raeuchermann|3B7785|C4AE83|BD5848
+rakhri|C4386B|D7BA47|456E9D
+rangda_mask|BA3D46|D9C799|3C7284
+rangoli|DC9332|B14AA3|3A9A9A
+ravana_effigy|7450A7|D5B33F|B83456
+rosca_de_reyes|C79842|DFCA87|B4365C
+rugelach|A56839|D6B881|6F4131
+sakuramochi|D985AF|4B805C|E3C7AE
+schwibbogen|B79A56|DFCD93|487A8A
+seder_plate|7EACB5|D8E2CB|B38C46
+seven_point_pinata|9A3AAF|E2B83D|2B969D
+shimenawa|B7A273|DACB9C|BB4D63
+shishimai_head|B72F3D|D6C65D|327A67
+shofar|AD8A50|DAC398|745C49
+simnel_cake|B8994B|E4D29C|925234
+sky_lantern|D97835|ECD29A|A0476D
+sotdae|9A7450|D0B58A|5F7D88
+speculaas|A96D35|D1AA6C|714C32
+stollen|B9A27B|E9DDC4|8F7159
+straw_star|CFB14A|EAD685|9A7D40
+sufganiyah|C48C3D|E9CD8B|B22F5D
+tanabata_kazari|5D70B6|D9BF4D|C64C93
+teru_teru_bozu|D6E0E1|A2C4D0|896BA6
+toran|3C936C|DBA434|BC3B64
+torma|C33352|E3BE45|467F8E
+tsurushi_kazari|BD4E84|DEBD58|438B8D
+vajra|BFA442|E3D185|5F7D94
+vassilopita|CBA34B|EAD49A|9B703F
+weihnachtspyramide|B48A43|E0C780|397C84
+yuanbao|E1BB27|F4DC7B|A77B24
+yule_log_cake|643F32|A37255|D9BE8E
+zoumadeng|C1833D|E8CD7D|3F778A
+'''
+PALETTES={}
+for line in _ROWS.strip().splitlines():
+ k,body,inner,accent=line.split('|');PALETTES[k]={'body':body,'inner':inner,'accent':accent,'shell':accent,'seam':'443B43','basis':'명시한실제주재료색과종이·천·금속·속살부품의대비'}
+COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
+def geometry(spec,color,base_parts):
+ if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
+ p=PALETTES[spec.key];mod=_v2._b03 if spec.key in _v2._b03.SUBJECTS else _v2._old
+ raw=_v2.geometry(spec,_MARKER,mod.geometry(spec,_MARKER));out=[]
+ for mesh,c,m,r in raw:
+  rr,g,b=map(float,c)
+  if _same(c,_MARKER):role='body'
+  elif g>rr*1.16 and g>b*1.12:
+   # Actual evergreen branches and edible leaves keep their identifying green.
+   out.append((mesh,_rgb('387B5C'),m,r));continue
+  elif min(c)>.48:role='inner'
+  elif max(c)<.13:role='seam'
+  else:role='accent'
+  out.append((mesh,_rgb(p[role]),m,r))
+ return out

```
