# Full comparison

[Index](README.md) · [Previous](part-043.md) · [Next](part-045.md)

```diff
+'amber_disc':(.95,-.35,.2),'hairy_disc':(.8,.4,-.15),'painted_globe':(.25,-.3,.15),'pinklip_oval':(.1,-.15,-.28),'giant_egg':(.3,.2,.3),'left_spire':(.0,2.8,.3),'decollate':(.15,-.3,.2),'trumpet_shell':(.3,-.6,-.2),'uncoiled_shell':(.6,.25,.15),'detached_tube':(.4,-.4,-.2)}
+
+def geometry(spec,color,base_parts=None):
+    if spec.key not in KEYS:return base_parts if base_parts is not None else B.geometry(spec,color)
+    row=B.RECORDS[spec.key];f=row['form'];a,b,c=map(B.rgb,row['palette']);s=_Sculpt(a)
+    if row['family']=='land_molluscs':land(s,f,a,b,c)
+    elif row['family']=='bryophytes':bryo(s,f,a,b,c)
+    else:
+        if f=='blue_blades':a,b,c=map(B.rgb,['8E815B','4185B4','C1B78D'])
+        coral(s,f,a,b,c)
+    return finish(s.parts,POSES.get(f,(.15,-.25,0)))
--- before/src/nature_fish_followup46.py
+++ after/src/nature_fish_followup46.py
@@ -0,0 +1,181 @@
+"""Seven existing fishes: individually posed anatomical sculptures, work only.
+
+The four parent-owned ray/shark silhouettes are intentionally excluded.
+No species identities, dates, source definitions or registry entries change.
+"""
+import math
+from types import MappingProxyType
+import numpy as np
+from decade_nature46 import _Sculpt
+from fruit_surface import surface_tube
+
+REVISION='46.fish.followup.1'
+COLORS=MappingProxyType({'salmon':'#6D8950','trout':'#4B9E96','tuna':'#18538D','swordfish':'#276B80','marlin':'#274F9E','pufferfish':'#B6A43F','porcupinefish':'#A77B4B'})
+NOT_OWNED=frozenset({'hammerhead','sawfish','manta','stingray'})
+
+def rgb(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in (1,3,5))
+INK=rgb('#172C3A');CREAM=rgb('#DFDBB6');SILVER=rgb('#ABCAC7');WHITE=rgb('#E9E8D5')
+
+def eye(s,p,r=1.4,iris='#D4BE71'):
+    x,y,z=p;s.ell((x,y,z),(r*1.32,r*1.32,r*.65),rgb(iris));s.ell((x+.15,y,z+r*.5),(r*.78,r*.88,r*.42),INK)
+    s.ell((x-r*.20,y+r*.35,z+r*.81),(r*.22,r*.22,r*.12),WHITE)
+
+def tapered(s,pts,rs,c):
+    pp=np.array(pts,float);v,ix=surface_tube(pp,1,sides=12)
+    for i,p in enumerate(pp):v[i*12:(i+1)*12,:3]=p+(v[i*12:(i+1)*12,:3]-p)*rs[i]
+    s.add((v,ix),c)
+
+def loft(s,controls,back,side,belly):
+    """Continuous curved fish trunk with authored anatomical cross sections.
+
+    Controls are x,y,z,height,depth. Separate longitudinal material sectors
+    retain a real dark dorsal surface, coloured flanks and pale ventrum.
+    """
+    cc=np.array(controls,float);rows=[]
+    for i in range(len(cc)-1):
+        p0=cc[max(0,i-1)];p1=cc[i];p2=cc[i+1];p3=cc[min(len(cc)-1,i+2)]
+        for t in np.linspace(0,1,10,endpoint=False):
+            v=.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t*t*t)
+            v[3:]=np.maximum(v[3:],.35);rows.append(v)
+    rows.append(cc[-1]);rows=np.array(rows);rings=[];norms=[]
+    for i,p in enumerate(rows):
+        tangent=rows[min(i+1,len(rows)-1),:3]-rows[max(i-1,0),:3];tangent/=np.linalg.norm(tangent)
+        u=np.cross((0,0,1),tangent);u/=np.linalg.norm(u);v=np.cross(tangent,u)
+        rr=[];nn=[]
+        for a in np.linspace(0,math.tau,33):
+            off=u*math.cos(a)*p[3]+v*math.sin(a)*p[4];n=u*math.cos(a)/p[3]+v*math.sin(a)/p[4];n/=np.linalg.norm(n)
+            rr.append(p[:3]+off);nn.append(n)
+        rings.append(rr);norms.append(nn)
+    rings=np.array(rings);norms=np.array(norms)
+    for sector in range(8):
+        start=sector*4;pos=rings[:,start:start+5,:].reshape(-1,3);nor=norms[:,start:start+5,:].reshape(-1,3);ix=[]
+        for i in range(len(rows)-1):
+            for j in range(4):
+                a=i*5+j;ix.extend((a,a+1,a+5,a+1,a+6,a+5))
+        a=(sector+.5)*math.tau/8;c=back if math.cos(a)>.45 else belly if math.cos(a)<-.4 else side
+        s.add((np.column_stack((pos,nor)).astype('f4'),np.array(ix,'u4')),c)
+    # Small end caps prevent an open tail/pout from becoming a dark tunnel.
+    for p in (rows[0],rows[-1]):s.ell(tuple(p[:3]),(max(.5,p[3]*.6),p[3],p[4]),side)
+
+def fin(s,outline,c,rays=None,root=None):
+    s.fin(outline,.7,c)
+    if rays and root:
+        for tip in rays:s.rod([root,tip],.28,tuple(min(1,x*1.28+.015) for x in c))
+
+def salmon(s):
+    olive=rgb('#657E42');red=rgb('#C45555');light=rgb('#D5D2A4');dark=rgb('#344C43')
+    # Upstream leap: a deep C-curve, adipose fin and the breeding jaw hook.
+    loft(s,[(-23,-24,0,2,2),(-27,-10,0,4,3),(-19,8,0,6.5,4.5),(-3,19,0,7.5,5.5),(13,18,0,6,5),(25,9,0,3,3)],olive,red,light)
+    fin(s,[(-24,-23,0),(-38,-31,0),(-25,-32,0),(-11,-39,0),(-20,-24,0)],dark)
+    fin(s,[(-19,14,0),(-15,31,0),(-4,30,0),(1,23,0)],olive,rays=[(-15,29,0),(-9,29,0),(-4,28,0)],root=(-15,16,0))
+    fin(s,[(-29,-7,0),(-34,-1,0),(-26,1,0)],red)
+    fin(s,[(9,14,4),(1,2,9),(15,8,4)],red)
+    tapered(s,[(19,7,1),(28,4,1),(30,7,1),(27,9,1)],[2.5,2,1.1,.4],olive)
+    s.rod([(19,9,3),(25,7,3),(29,7,2)],.55,INK);eye(s,(22,14,3),1.35)
+    s.rod([(10,22,4),(12,17,5),(14,11,4)],.65,dark)
+    for x,y,z in [(-20,6,4),(-15,14,4),(-10,20,3),(-3,24,3),(5,24,3),(12,21,4),(16,18,4)]:s.ell((x,y,z),(1,.7,.45),dark)
+
+def trout(s):
+    back=rgb('#34776F');silver=rgb('#A3C5B7');rose=rgb('#D34E82');dark=rgb('#28453C')
+    # Slanting S turn with a continuous rose flank and spotted caudal fan.
+    loft(s,[(-27,19,0,2,2),(-16,12,0,4,3),(-4,2,0,7.5,5),(9,-6,0,7,5),(24,-8,0,4,3)],back,silver,rgb('#D8D9B4'))
+    s.rod([(-22,16,2.5),(-14,11,3.5),(-4,2,5.2),(9,-6,5.2),(20,-8,3.5)],1.15,rose)
+    fin(s,[(-26,19,0),(-39,26,0),(-32,17,0),(-37,6,0),(-24,16,0)],rose)
+    fin(s,[(-7,10,0),(-9,23,0),(5,16,0),(7,3,0)],back)
+    fin(s,[(-22,20,0),(-24,26,0),(-17,24,0)],rose)
+    fin(s,[(9,-6,4),(-1,-20,11),(13,-12,3)],rose)
+    fin(s,[(-4,-5,0),(-15,-14,0),(-1,-12,0)],back)
+    for j in range(37):
+        x=-22+(j*7)%41;y=3-((x+3)*.46)+math.sin(j*2.4)*4;z=3+2*math.sin((x+22)*math.pi/41)
+        s.ell((x,y,z),(.55,.65,.35),dark)
+    for x,y in [(-34,23),(-35,20),(-33,14),(-34,11),(-30,20),(-29,15)]:s.ell((x,y,.9),(.6,.7,.35),dark)
+    eye(s,(22,-5,3),1.2);s.rod([(18,-3,3),(17,-8,4),(20,-12,3)],.55,dark);s.rod([(25,-8,2),(28,-9,2)],.4,INK)
+
+def tuna(s):
+    blue=rgb('#184F8C');back=rgb('#142F5B');silver=rgb('#AAC7CE');yellow=rgb('#D8B140')
+    # Foreshortened banking sprint: deep barrel, narrow peduncle, crescent tail.
+    loft(s,[(-31,25,-8,1.7,1.8),(-21,20,-6,4.8,4),(-8,10,-2,10,8),(9,-4,5,12,10),(23,-12,7,5,6),(27,-12,7,1.8,2)],back,blue,silver)
+    fin(s,[(-31,25,-8),(-32,42,-8),(-39,31,-8),(-49,18,-8),(-33,21,-8)],back)
+    fin(s,[(-11,19,-2),(-14,34,-2),(-3,27,0),(6,9,2)],back)
+    fin(s,[(8,0,14),(-10,-12,26),(0,4,13)],blue)
+    fin(s,[(13,-8,-3),(6,-19,-13),(18,-12,0)],blue)
+    for j in range(7):
+        x=-27+j*2.6;y=23-j*1.5
+        fin(s,[(x,y+3,-4),(x-2,y+7,-4),(x+3,y+3,-4)],yellow)
+        fin(s,[(x,y-3,-4),(x-4,y-7,-4),(x+2,y-4,-4)],yellow)
+    eye(s,(22,-7,12),1.3,iris='#D2BE85');s.rod([(21,-14,12),(27,-13,10)],.6,INK)
+    s.rod([(12,4,13),(15,-6,15),(13,-15,13)],.7,rgb('#526F8C'))
+    for j in range(6):s.rod([(-9+j*4,5-j*2,8),(-5+j*4,1-j*2,10)],.35,silver)
+
+def swordfish(s):
+    back=rgb('#244E64');flank=rgb('#468DA4');belly=rgb('#B8C9B7')
+    # Head-and-rostrum portrait: flat wide sword, large eye, short rigid dorsal.
+    loft(s,[(-30,-14,-3,14,9),(-18,-2,-1,13,9),(-2,6,0,9,7),(14,6,0,5,4),(20,5,0,1.5,2)],back,flank,belly)
+    fin(s,[(15,7,0),(57,18,0),(20,3,0)],rgb('#8EBAB8'))
+    s.rod([(19,5,1.2),(48,14,1.2)],.35,back)
+    fin(s,[(-23,10,-2),(-24,34,-2),(-13,25,-2),(-3,15,-1)],back)
+    fin(s,[(-9,-5,6),(-26,-26,10),(-3,-11,4)],back)
+    eye(s,(8,10,6),2.2,iris='#B7D0C3')
+    s.rod([(12,4,5),(19,1,3),(29,7,1)],.65,INK)
+    s.rod([(-1,12,7),(-7,5,9),(-6,-7,8)],.7,rgb('#2C677D'))
+    # Adult swordfish have no pelvic fins; no marlin-style ventral pair added.
+
+def marlin(s):
+    back=rgb('#173469');blue=rgb('#2865A9');silver=rgb('#93BBC6');stripe=rgb('#57B3D0')
+    # A steep downward attack: curved trunk, circular bill, striped flank.
+    loft(s,[(-24,29,-2,1.4,1.6),(-17,22,-1,3.7,3),(-7,14,0,5.3,4),(5,4,0,6.3,5),(13,-8,0,5,4),(15,-17,0,1.5,2)],back,blue,silver)
+    tapered(s,[(15,-16,0),(21,-31,0),(24,-45,0)],[1.4,.85,.22],back)
+    fin(s,[(-24,29,-2),(-40,31,-2),(-30,25,-2),(-30,16,-2),(-22,26,-2)],back)
+    fin(s,[(-14,24,-1),(-29,31,-1),(-24,12,-1),(-3,9,-1),(8,-1,-1)],blue)
+    fin(s,[(7,-1,4),(27,5,10),(14,-8,4)],back)
+    s.rod([(10,-9,0),(23,-5,-3)],.65,back)
+    for x,y,z in [(-15,23,3),(-10,18,4),(-5,14,4),(0,9,5),(5,4,5),(9,-1,4.5)]:s.rod([(x-2,y+3,z),(x+3,y-3,z+.4)],.7,stripe)
+    eye(s,(15,-10,3),1.2);s.rod([(11,-9,4),(11,-14,4),(15,-16,2)],.55,INK)
+
+def puffer(s):
+    back=rgb('#737C26');gold=rgb('#C3AD3C');belly=rgb('#E1D694');dark=rgb('#465528')
+    # Uninflated cruising pear profile, compact beak and little fluttering fins.
+    loft(s,[(-28,-5,0,1.3,1.4),(-18,0,0,4,3),(-6,3,0,11,8),(8,0,0,13,10),(20,-5,0,7,6),(26,-7,0,2,2)],back,gold,belly)
+    fin(s,[(-27,-5,0),(-39,0,0),(-41,-12,0),(-29,-10,0)],dark)
+    fin(s,[(-15,6,0),(-21,14,0),(-11,13,0),(-6,9,0)],dark)
+    fin(s,[(-15,-6,0),(-22,-15,0),(-9,-12,0)],dark)
+    fin(s,[(10,-1,9),(0,-12,16),(6,-17,15),(15,-5,9)],rgb('#AB9655'),rays=[(1,-11,16),(5,-15,16),(9,-12,13)],root=(11,-3,10))
+    for x,y in [(-12,7),(-6,10),(1,11),(8,10),(13,7),(-13,0),(-7,4),(0,5),(6,4),(11,1),(-4,-3),(2,-4),(8,-5)]:
+        z=6 if x<0 else 9;s.ell((x,y,z),(1.2,1.1,.45),dark)
+    eye(s,(20,0,6),1.7);s.ell((27,-7,1),(2.3,2.8,2),CREAM)
+    s.rod([(26,-8,3),(29,-8,2)],.45,INK);s.rod([(17,-5,7),(16,-9,7)],.6,dark)
+
+def porcupine(s):
+    ochre=rgb('#A97943');spine=rgb('#DBC695');shade=rgb('#704B31');belly=rgb('#D6C78E')
+    # A balloon inflated on a diagonal, with a distinct beak and 3D long spines.
+    s.ell((-3,2,0),(19,22,17),ochre);s.ell((1,-9,10),(15,12,7),belly)
+    tapered(s,[(-18,7,-9),(-27,17,-9),(-31,23,-8)],[3.5,2.2,1.2],ochre)
+    fin(s,[(-30,23,-8),(-37,34,-8),(-42,26,-8),(-34,17,-8)],shade)
+    for j in range(62):
+        y=1-2*(j+.5)/62;a=j*2.399963;r=math.sqrt(max(0,1-y*y));n=np.array([r*math.cos(a),y,r*math.sin(a)])
+        # Keep long spines out of the actual beak/eye field.
+        if n[2]>.48 and n[0]>.12 and -.75<n[1]<.55:continue
+        p=np.array([-3,2,0])+n*np.array([18,21,16]);tip=p+n*(5+j%3*1.5)
+        tapered(s,[tuple(p),tuple(p+(tip-p)*.72),tuple(tip)],[.65,.33,.10],spine if j%3 else shade)
+    fin(s,[(-4,-6,16),(-16,-15,24),(-7,-20,20),(1,-10,16)],shade)
+    eye(s,(13,5,13),2.3,iris='#C9AD70');eye(s,(1,8,17),1.7,iris='#C9AD70')
+    s.ell((14,-7,15),(5,4,3),CREAM);s.rod([(10,-7,18),(18,-7,17)],.65,INK)
+    s.rod([(14,-4,18),(14,-10,18)],.35,shade)
+    for x,y,z in [(-13,12,12),(-10,4,16),(-16,-4,12),(-2,17,12),(7,16,11)]:s.ell((x,y,z),(1.5,1.3,.5),shade)
+
+BUILDERS={'salmon':salmon,'trout':trout,'tuna':tuna,'swordfish':swordfish,'marlin':marlin,'pufferfish':puffer,'porcupinefish':porcupine}
+DESIGN_NOTES={
+ 'salmon':'Upstream C-curve leap; hooked breeding jaw, adipose fin, olive dorsal surface and red flank.',
+ 'trout':'Oblique S-turn; rose lateral stripe and spotted body/caudal fin, slender tapering trunk.',
+ 'tuna':'Banking foreshortened barrel; crescent caudal fin, narrow peduncle, small yellow finlets and foil pectoral fins.',
+ 'swordfish':'Head/flat-rostrum portrait with large eye and short rigid dorsal; no pelvic fins.',
+ 'marlin':'Steep downward strike with curved trunk, round bill, tall anterior dorsal and illuminated blue vertical flank bars.',
+ 'pufferfish':'Uninflated cruising pear profile, small fluttering pectorals, beak and short mottled skin.',
+ 'porcupinefish':'Diagonal inflated balloon; long radial three-dimensional spines, beak and curled tail.'}
+
+def geometry(spec,color,base_parts=None):
+    if spec.key not in BUILDERS:return base_parts
+    s=_Sculpt(color);BUILDERS[spec.key](s)
+    xyz=np.concatenate([p[0][0][:,:3] for p in s.parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)*.5;scale=62/max(hi-lo)
+    for (v,ix),c,m,r in s.parts:v[:,:3]=(v[:,:3]-center)*scale
+    return s.parts
--- before/src/nature_visual46.py
+++ after/src/nature_visual46.py
@@ -0,0 +1,5378 @@
+"""Semantic visual direction for all natural-history subjects.
+
+No keys, identities or source recipes are changed. Colour choices are authored
+by named organism/material; forms add diagnostic anatomy and distinct poses.
+"""
+import math
+import numpy as np
+import decade_nature46 as A
+import decade_nature_b02_46 as B
+import decade_nature_b03_46 as C
+from calendar_renderer import box,lathe,_transformed
+from decade_nature46 import _Sculpt
+
+REVISION='46.nature.visual.3'
+ALL={**A.SUBJECTS,**B.SUBJECTS,**C.SUBJECTS}
+RECIPES={**A.RECIPES,**B.RECIPES,**C.RECIPES}
+# Explicit semantic families provide a finite material palette, never key hashes.
+_COLORS={
+ 'elephant':'#82A5AB','giraffe':'#E4BC65','rhinoceros':'#9AA1B8','hippopotamus':'#BE91AA',
+ 'camel':'#BB8A54','dromedary':'#DAAE6D','llama':'#D8C6A3','alpaca':'#E9D5B7',
+ 'horse':'#BA7651','zebra':'#ECE9D8','donkey':'#9DA4A7','tapir':'#576474',
+ 'bison':'#7D5645','muskox':'#9F8062','yak':'#5A5F66','water_buffalo':'#778E98',
+ 'moose':'#A5784F','reindeer':'#BA9979','gazelle':'#DFBA73','ibex':'#AB9B86',
+ 'bighorn':'#C6AE8A','warthog':'#AA8C87','boar':'#8F7463','anteater':'#A6A498',
+ 'aardvark':'#DBAE9E','armadillo':'#ADA6AA','pangolin':'#C4A56D','porcupine':'#B8A394',
+ 'hedgehog':'#D6B88D','cheetah':'#E4BE66','polar_bear':'#E8E7D6','panda':'#EFE6D4',
+ 'bear':'#94735A','lion':'#D4A464','tiger':'#E0A059','snow_leopard':'#CDD1C4',
+ 'wolf':'#A6B1B5','fox':'#D28B58','fennec':'#E3C79E','raccoon':'#9BA9A9',
+ 'badger':'#B3B8AF','skunk':'#586173','meerkat':'#CCAE7D','hyena':'#AC9C7A',
+ 'gorilla':'#6C8185','orangutan':'#C68B5C','gibbon':'#D7BE91','baboon':'#A98D78',
+ 'lemur':'#B2BCC3','squirrel':'#C48D62','rabbit':'#DBCABB','kangaroo':'#CC9D79',
+ 'wallaby':'#B9A38C','koala':'#A3BEC2','sloth':'#B2A491','beaver':'#AD8057',
+ 'platypus':'#B99A75','otter':'#A28972','red_panda':'#D39061','capybara':'#BC9B79',
+ 'wombat':'#A7958C','tasmanian_devil':'#64717A','numbat':'#CD9D69','echidna':'#B39C88',
+ 'quokka':'#C4A582','jerboa':'#E0C39A','springhare':'#C99464','mole':'#8B99A3',
+ 'star_nosed_mole':'#B798A5','shrew':'#B6ADA4','desman':'#A3ABAA',
+ 'microbat':'#A28DAD','flying_fox':'#BE966E','colugo':'#B6B59D','flying_squirrel':'#C8B3A6',
+ 'dormouse':'#C9B6A4','chinchilla':'#B5C4C7','guinea_pig':'#D6B393','agouti':'#BFA16B',
+ 'paca':'#B79A7F','marmot':'#B09B7C','prairie_dog':'#D1B68D','mountain_beaver':'#AD9682',
+ 'hamster':'#DFBD87','gerbil':'#D1B293','muskrat':'#A78F7A','nutria':'#BA9271',
+ 'coati':'#C59873','caracal':'#D6A77D','saiga':'#D6BC97',
+ 'eagle':'#9A8C72','owl':'#BBA889','falcon':'#82979E','vulture':'#A9A091',
+ 'albatross':'#E2E6D9','pelican':'#DDE0C7','flamingo':'#E6A5B2','heron':'#A5BDCB',
+ 'crane':'#E1E3D4','stork':'#D9DCC8','ibis':'#C6A8A3','spoonbill':'#DDD2BF',
+ 'swan':'#EBE6D4','goose':'#B6B8A5','duck':'#80A38A','mandarin_duck':'#CC9D68',
+ 'puffin':'#8295A0','penguin':'#586F7C','ostrich':'#9F9D9A','emu':'#A89D84',
+ 'cassowary':'#739FB4','kiwi_bird':'#A49077','peacock':'#57A7B0','turkey':'#A78173',
+ 'pheasant':'#C2A06D','rooster':'#CD946D','quail':'#C3AD85','woodpecker':'#90A6A2',
+ 'toucan':'#71949B','hornbill':'#A9B89F','parrot':'#D5907C','cockatoo':'#E1D99F',
+ 'hummingbird':'#66B1A0','kingfisher':'#62ADC4','hoopoe':'#D9AF7C','swallow':'#739CB6',
+ 'magpie':'#7CA7B1','raven':'#6D7E9B','pigeon':'#A1B4C3','robin':'#DAA071',
+ 'golden_pheasant':'#D5B66B','secretary_bird':'#AFBBC0',
+ 'shoebill':'#A1B4BC','marabou':'#A2A6A3','frigatebird':'#7B91A3','blue_footed_booby':'#ACBCC0',
+ 'gannet':'#D9D7B6','cormorant':'#728E91','anhinga':'#9C9A83','great_crested_grebe':'#B89F86',
+ 'loon':'#8EA3AC','avocet':'#D0D6CC','curlew':'#B8A989','oystercatcher':'#92A6A7',
+ 'jacana':'#BC9B83','lapwing':'#8FAEAB','ringed_plover':'#D3C3A0','sandpiper':'#B9B9A7',
+ 'snipe':'#B1A186','rail_bird':'#B5A88F','coot':'#8198A0','moorhen':'#8AA89B',
+ 'bustard':'#C3B28F','kori_bustard':'#B5A485','lyrebird':'#C1A28D','paradise_bird':'#D2AA73',
+ 'quetzal':'#63B19C','trogon':'#88B898','bee_eater':'#91C2B2','roller_bird':'#74B5CA',
+ 'nightjar':'#BBAE95','swift':'#9CA9A8','barn_owl':'#D9C5A7','snowy_owl':'#E6E6D7',
+ 'shark':'#8CACB6','hammerhead':'#A1B5BE','sawfish':'#BEBD97','manta':'#688899',
+ 'stingray':'#B8B3A1','swordfish':'#87ABC1','marlin':'#6296B5','tuna':'#87A4B8',
+ 'salmon':'#B6C2B2','trout':'#B0C4B8','pike':'#95B7A0','catfish':'#B0ADBC',
+ 'carp':'#C6AB7A','goldfish':'#E7AC6F','angelfish':'#C7D5C8','discus':'#ACBDCA',
+ 'betta':'#BF90C4','seahorse':'#E2C585','pipefish':'#B2C092','eel':'#A1B3A5',
+ 'moray':'#A5AB78','pufferfish':'#D8CEA0','porcupinefish':'#C6B397','sunfish':'#A9BFBE',
+ 'lionfish':'#D7A38F','anglerfish':'#A3AAA0','flyingfish':'#99C6CF','flatfish':'#B9AD8B',
+ 'triggerfish':'#D5BCA0','parrotfish':'#79B9B0','clownfish':'#E8AB7B',
+ 'sturgeon':'#9EAFAC','oarfish':'#D2D5C9','coelacanth':'#8FAABD',
+ 'whale_shark':'#819FAF','basking_shark':'#A6B1A6','thresher_shark':'#98ABB8',
+ 'goblin_shark':'#D5ADA8','frilled_shark':'#A4A2A8','zebra_shark':'#C9BC8E',
+ 'guitar_fish':'#BCB69C','electric_ray':'#BEB29E','skate':'#B4A694','chimaera':'#C3C6BD',
+ 'gar':'#A8BB94','arapaima':'#A9B39D','arowana':'#D2C6A5','bichir':'#A6AC83',
+ 'lungfish':'#B8B39B','mudskipper':'#BAC1AD','archerfish':'#C3CAB4','hatchetfish':'#C1D5D0',
+ 'elephantnose_fish':'#A8A6B6','knifefish':'#8EA5AD','stonefish':'#C0AE98',
+ 'frogfish':'#DEBD90','batfish':'#C5AA97','boxfish':'#D9CA8A','trumpetfish':'#CBBA86',
+ 'cornetfish':'#A2C1BE','razorfish':'#B9CFCA','snipefish':'#D7B5A3','gurnard':'#D59F88',
+ 'ribbon_eel':'#86B7CC','garden_eel':'#D5D4B8','paddlefish':'#ABB6B7',
+}
+# Organism-bound palettes: the names describe anatomy, not arbitrary colour codes.
+BUG_PALETTES={
+ 'stag_beetle':('#8C6D55','#D8B68C','#4C5158'),'rhinoceros_beetle':('#A27E60','#D2A978','#5E5C65'),
+ 'ladybird':('#DE967F','#F0D5AC','#555A69'),'weevil':('#A6B29A','#D2C7A0','#6A827F'),
+ 'longhorn_beetle':('#A79C88','#E3C49B','#64777C'),'firefly':('#9DBF9C','#E5DC91','#6B8692'),
+ 'scarab':('#8EB5A1','#C8D2A2','#698D99'),'jewel_beetle':('#84B9AF','#B9D4AA','#788DAD'),
+ 'butterfly':('#E4C78B','#E6AF8D','#6D7991'),'moth':('#D7CFB2','#ECE1C4','#AAA98F'),
+ 'dragonfly':('#7DB4BE','#C0E0D8','#8E9AB5'),'damselfly':('#8AC5C1','#D0DFCA','#6A98AD'),
+ 'bee':('#D8BC7D','#EEE0B1','#788795'),'bumblebee':('#D7B677','#EDDCA7','#747A89'),
+ 'wasp':('#DBBE87','#EFE0B0','#7D8192'),'ant':('#B98C7D','#D5B293','#7E8E91'),
+ 'mantis':('#B0C7A0','#D7D7AF','#8AA9A5'),'grasshopper':('#B4C18E','#DED1A3','#8EA990'),
+ 'cricket':('#B6A187','#DCC4A1','#899697'),'cicada':('#A7BCA0','#D3DCC8','#8AA2A7'),
+ 'stick_insect':('#BDAE86','#D6CBA6','#8FA69B'),'leaf_insect':('#A9C69A','#D1D8A9','#83A89C'),
+ 'earwig':('#B99986','#DBC0A0','#8F969B'),'silverfish':('#B8C8CB','#E1E3D3','#8AABAF'),
+ 'water_strider':('#A6B7B7','#D5D6BD','#8798AE'),'flea':('#C7A58F','#E2C6A7','#9AA6A6'),
+ 'centipede':('#CDAC8E','#E4CBA4','#91A4A3'),'millipede':('#A7B3A0','#CCD1AE','#899CA2'),
+ 'scorpion':('#CBB28E','#E7D1A8','#99A5A4'),'spider':('#B5B19E','#DDD5B4','#8EA2AA'),
+ 'tarantula':('#BE9D8B','#DFC0A8','#9DA9B0'),'tick':('#C6ABA5','#E0C4B4','#99A6AA'),
+ 'orchid_mantis':('#E7C8D4','#EFE0C4','#B9C6B2'),'devils_flower_mantis':('#BCD2AE','#E4D4AB','#9BAA9D'),
+ 'mole_cricket':('#C4A286','#E0BE9C','#9FA69B'),'katydid':('#AACB9C','#D2DCAF','#8BAAA0'),
+ 'lubber_grasshopper':('#C6BE89','#E6D5A4','#A1A895'),'velvet_ant':('#D7A18B','#E8C4AA','#8E9DA6'),
+ 'praying_leafhopper':('#A7BD9A','#D6D7AB','#91A5A1'),'lanternfly':('#D5B3A6','#E5D6BF','#9AB0AC'),
+ 'peanut_bug':('#B7B794','#DFD1AF','#9BAA9B'),'lacewing':('#B1D0AD','#D9E3C3','#9CBAB5'),
+ 'antlion':('#BCAE91','#DAC8AA','#9AA8A4'),'dobsonfly':('#A4B9B2','#CDD9C6','#8EA8B0'),
+ 'mayfly':('#BDC9AA','#DFE5CA','#A1B9B1'),'stonefly':('#ACB9A8','#D3DAC2','#92ABA8'),
+ 'caddisfly':('#C5B7A0','#E1D4B7','#A6B6A5'),'mosquito':('#B8B9AB','#D8DCC5','#98B4B7'),
+ 'horsefly':('#AABCA7','#D3DCC2','#9AB0B0'),'hoverfly':('#D0C089','#E7DCA9','#9EB5AD'),
+ 'robber_fly':('#B6AD9A','#DAD0B2','#92AAA9'),'earless_moth':('#C4B4A1','#E1D1B6','#AAB5AB'),
+ 'atlas_moth':('#D5AE92','#E7C8A7','#A5B4B4'),'luna_moth':('#B9D5AA','#E3E2BC','#9DBDB2'),
+ 'glasswing':('#BECFD1','#E2DCCA','#B6B5CC'),'morpho':('#83B7D0','#C3D8E2','#A4AEC9'),
+}
+FUNGUS_PALETTES={
+ 'fly_agaric':('#DE958C','#F0DFBD','#9DB9A4'),'morel':('#C6AB7A','#E7D5B1','#8F9C8A'),
+ 'chanterelle':('#E0BC72','#EDD9A1','#AFBC96'),'oyster_mushroom':('#B3C8CF','#E1E0CB','#A6B8AF'),
+ 'enoki':('#E5D6AC','#F2E8C9','#B4C5AD'),'shiitake':('#BA9479','#E8D3AF','#A6B49C'),
+ 'king_oyster':('#CCA984','#EAE0BD','#A6B9A2'),'shaggy_inkcap':('#DBDAC5','#EFE4C7','#8FA6AB'),
+ 'puffball':('#DDDAC2','#EEE7CB','#B2C3AD'),'earthstar':('#C4B58F','#E2D7B7','#A6BCAA'),
+ 'stinkhorn':('#BCC1A0','#E8DCC0','#9DAF9D'),'lions_mane':('#E8DDBB','#F1E8CA','#BBC9B4'),
+ 'coral_fungus':('#D7C29C','#EEE0BF','#ACC4B1'),'turkey_tail':('#BDB1AA','#E0CCA9','#99B7AE'),
+ 'wood_ear':('#B18E87','#D5B79F','#92ABA7'),'reishi':('#C29B79','#E4C9A0','#9EB7AA'),
+ 'bird_nest_fungus':('#C7B498','#E6D8BD','#A6BBAE'),'cup_fungus':('#D3A798','#E9C7B0','#9DB8AD'),
+ 'cauliflower_fungus':('#DEDAB5','#EFE8C8','#AFC5B2'),'beefsteak_fungus':('#D49D93','#EAC7AB','#A2B5A5'),
+ 'dryads_saddle':('#C9B48A','#E7D7B6','#ACBAA5'),'chicken_of_woods':('#E2BD7F','#F0D6A4','#AFC1A7'),
+ 'artist_conk':('#B8B3A7','#E0D5B9','#A7BEAC'),'birch_polypore':('#D2C5A4','#E9E0C4','#B6C6B0'),
+ 'jelly_tooth':('#C8DDD7','#E8E4CB','#ABC3BB'),'hedgehog_mushroom':('#D9C19B','#EDE0BE','#B4C9AF'),
+ 'black_trumpet':('#8F9FAA','#BBC7C5','#9FB3AC'),'split_gill':('#D1C9C2','#E7E0C9','#B4C3AF'),
+ 'saffron_milkcap':('#DFB28A','#EED0A8','#ACC5AC'),'shaggy_parasol':('#C7AF96','#E9DDC0','#ABC1AF'),
+ 'amanita_caesarea':('#E0B17D','#F1DDB0','#ADC5AF'),'destroying_angel':('#DCE4DC','#F1E9D0','#BACABC'),
+ 'inkcap':('#B2BAC0','#E2DECE','#9CB4B4'),'blewit':('#BCA8CC','#E1CFDA','#AABDB6'),
+ 'cordyceps':('#D4B16F','#EACF9C','#A6BEAD'),'slippery_jack':('#C5AA80','#E9D5AA','#AABDA7'),
+ 'porcini':('#B89D83','#E3D3AF','#ACBDAA'),'birch_bolete':('#C7B398','#E8DCC1','#AEC3AF'),
+ 'lattice_stinkhorn':('#DCAD9E','#EACFBC','#A5C0AF'),'octopus_stinkhorn':('#D89D9B','#E6C2BB','#A2BBB2'),
+ 'candlesnuff':('#AAB9B8','#E2DCC6','#A2BDB0'),'dead_mans_fingers':('#9DABAF','#CAD3C9','#9CB7AE'),
+}
+REPTILE_PALETTES={
+ 'crocodile':('#91A98C','#D6C99E','#6D8D80'),'alligator':('#819F9D','#D2CCA7','#688692'),
+ 'chameleon':('#A8CEA2','#DFCE9B','#77AAA0'),'iguana':('#A7BA88','#DCD0A1','#7DA18D'),
+ 'gecko':('#D2BD98','#EEE0BD','#A0B3A2'),'komodo':('#A3AC9B','#D8CDAA','#839997'),
+ 'frilled_lizard':('#CBA58D','#E6C7A0','#9DB19B'),'horned_lizard':('#C4B08E','#DFCCAA','#91AA96'),
+ 'tortoise':('#A9AE8C','#DCCD9E','#829F8A'),'sea_turtle':('#91B9B4','#DAD9AF','#719FA5'),
+ 'snapping_turtle':('#A0A694','#D2C8A7','#7F9C92'),'softshell':('#BDCAA6','#E3DDB6','#A0B8A2'),
+ 'cobra':('#C6B792','#E3D4A9','#A6BAA3'),'python':('#C7B293','#DFD0AA','#8FA68F'),
+ 'rattlesnake':('#CCB69E','#E5D3B7','#A5B6A6'),'sea_snake':('#A6C3C0','#E2DCBB','#8EABB5'),
+ 'frog':('#B2CC96','#DFDCA8','#91B29B'),'toad':('#BDB59B','#DED1B2','#A3B59D'),
+ 'tree_frog':('#B6D5AC','#E6DDB2','#94BCAD'),'axolotl':('#E4BFCC','#EFDCE0','#B3C9C3'),
+ 'salamander':('#A9BAC0','#E3D49D','#8EA9AA'),'newt':('#B7BA9B','#E1C9A2','#93B0A1'),
+}
+MARINE_PALETTES={
+ 'blue_whale':('#8EAAB9','#D1D8CF','#7195A7'),'humpback':('#8699AC','#DCE0D4','#879FB6'),
+ 'sperm_whale':('#99A8AB','#D4D2C0','#819FA4'),'orca':('#5E7B8E','#E5E4D2','#86AEB5'),
+ 'dolphin':('#9CBAC9','#E0E2D4','#86B4C0'),'narwhal':('#B4BDC1','#E6DDC6','#9EB3BA'),
+ 'beluga':('#DAE1D5','#EEE4C9','#B3CCD0'),'walrus':('#BDA393','#E4CFAC','#A5BAB2'),
+ 'seal':('#ACBFC0','#E0DEBF','#91B6BA'),'sea_lion':('#B99D84','#E4CEAB','#A8BEB1'),
+ 'manatee':('#A7BBB1','#DDDBC1','#95B5AC'),'dugong':('#B7C9C2','#E5DDC1','#AAC3B7'),
+ 'octopus':('#D4A6B9','#E8CFBD','#A3C8C0'),'squid':('#D0B2A5','#EEE0C6','#A5C6BE'),
+ 'cuttlefish':('#D0C3A4','#E8DFC0','#A5C4AE'),'nautilus':('#D7B68C','#F0E0BA','#9EBDB1'),
+ 'jellyfish':('#C5C5DE','#EEE0DF','#A3D3D0'),'starfish':('#DFAE9A','#EACBB2','#A1C7B6'),
+ 'brittle_star':('#CBB8B1','#E5D2BB','#A5C8B8'),'sea_urchin':('#B4A8C9','#E3D4DC','#99C2C1'),
+ 'sand_dollar':('#D1D4B5','#ECE3C2','#AFCCB8'),'sea_cucumber':('#ACBCA1','#D6D4B0','#99B9A7'),
+ 'crab':('#DEAC98','#EFD6B9','#9CC5BA'),'lobster':('#C99EA6','#E9CEB6','#98BAC1'),
+ 'shrimp':('#E1BDA9','#F0DDC3','#A8CBBF'),'hermit_crab':('#CDAA91','#E8D0AD','#ABC2AD'),
+ 'horseshoe_crab':('#B6B39A','#DDD3B0','#9BBDB0'),'scallop':('#DABCC0','#EFDDD3','#A8C8BF'),
+ 'clam':('#C1C9C4','#E8DFC9','#A8C4BB'),'mussel':('#92ACBE','#D7D8D7','#9BC2BC'),
+ 'oyster':('#C3C6B1','#E7E0C6','#A6C4B0'),'conch':('#E1C3AB','#F0DFC7','#AEC7B4'),
+ 'whelk':('#CBB495','#E9D8B8','#9DBCAE'),'abalone':('#9CC5C7','#E1E2CF','#A3B1D0'),
+ 'sea_anemone':('#D9B6CA','#EDDBD9','#A9CBB8'),'brain_coral':('#C5C498','#E7DAB5','#A3BCAA'),
+ 'staghorn_coral':('#DFBDA3','#EDE0C4','#AFCCB9'),'sea_fan':('#C8ABC7','#E7D3DB','#A9CABC'),
+ 'tube_sponge':('#D4C39A','#EDDEB6','#A7C5B5'),'nudibranch':('#B4C4D9','#ECDBCB','#A6CAB9'),
+}
+
+def _hex_rgb(value):return tuple((int(value[i:i+2],16)/255)**2.2 for i in (1,3,5))
+
+# Further species inherit deliberately chosen related tissue materials; the full
+# colour table is nevertheless explicit by key at publication time.
+COLORS={k:_COLORS.get(k,s.color) for k,s in ALL.items()}
+for table in (BUG_PALETTES,FUNGUS_PALETTES,REPTILE_PALETTES,MARINE_PALETTES):
+    for k,p in table.items():COLORS[k]=p[0]
+
+class Sculpture(_Sculpt):
+    def __init__(self,color):super().__init__(color)
+    def eye_front(self,x,y,z,r=1.25):
+        self.ell((x,y,z),(r,r*1.1,r*.65),(.20,.27,.32));self.ell((x-r*.25,y+r*.35,z+r*.55),(r*.28,r*.28,r*.15),(.98,.95,.83))
+    def eye_side(self,x,y,z,r=1.1):
+        self.ell((x,y,z),(r,r,r*.6),(.20,.27,.32));self.ell((x+.2,y+.35,z+.6),(r*.3,r*.3,r*.2),(.98,.95,.85))
+    def face(self,size=(10,12,8),pos=(0,17,0),muzzle=(6,4,4),tint=None):
+        self.ell(pos,size);x,y,z=pos
+        self.ell((x,y-5,z+size[2]*.8),muzzle,tint or (.84,.76,.63))
+        for sign in (-1,1):self.eye_front(x+sign*size[0]*.43,y+2,z+size[2]*.9,1.3)
+        self.ell((x,y-4,z+size[2]+muzzle[2]),(2,1.4,1),(.31,.34,.35))
+    def arc(self,points,r=1,tint=None):self.rod(points,r,tint)
+
+CREAM=(.93,.86,.69);DARK=(.27,.31,.35);BROWN=(.45,.33,.27);PINK=(.80,.57,.57)
+def _hooves(s,feet,tint=DARK):
+    for x,y,z in feet:s.ell((x,y,z),(2.7,1.5,2),tint)
+
+PRIORITY={
+ 'elephant':'대각선으로 걷는 전신, 큰 귀·말린 코·상아',
+ 'giraffe':'길게 솟은 목과 얼굴, 기하학적인 갈색 반점',
+ 'rhinoceros':'정면 얼굴과 앞으로 솟는 두 뿔',
+ 'hippopotamus':'입을 벌린 정면 얼굴, 분리된 위턱·아래턱과 이',
+ 'dromedary':'앞발을 뻗어 걷는 단봉 몸통과 긴 다리·넓은 굽발·굽은 목',
+ 'llama':'목과 긴 귀를 강조한 상반신 초상',
+ 'alpaca':'둥글게 앉은 몸과 풍성한 머리털',
+ 'horse':'앞다리를 든 전신과 흐르는 갈기',
+ 'zebra':'긴 얼굴 정면 초상과 명확한 흑백 줄무늬',
+ 'donkey':'큰 두 귀와 밝은 주둥이의 삼사분 초상',
+ 'tapir':'낮은 전신과 흰 허리띠, 짧은 코',
+ 'camel':'두 봉우리와 굽은 긴 목의 옆모습',
+ 'bison':'거대한 이마와 턱수염을 강조한 정면 초상',
+ 'muskox':'둥근 털망토 전신과 맞닿은 뿔 이마',
+ 'yak':'옆으로 늘어진 긴 털, 흰 이마와 긴 뿔',
+ 'water_buffalo':'양옆으로 넓게 벌어진 뿔의 정면 초상',
+ 'moose':'손바닥형 뿔과 늘어진 주둥이의 상반신',
+ 'reindeer':'높게 가지친 뿔과 흰 목털의 걷는 전신',
+ 'gazelle':'앞뒤로 뻗은 다리의 도약 자세',
+ 'ibex':'높은 바위 위 앞발과 뒤로 휜 능선 뿔',
+ 'bighorn':'동그랗게 말린 두 뿔을 강조한 얼굴',
+ 'warthog':'벌어진 엄니·볼 사마귀·넓은 주둥이',
+ 'boar':'땅을 향한 머리와 등 갈기를 보이는 전신',
+ 'anteater':'긴 관형 주둥이와 커다란 꼬리 부채',
+ 'aardvark':'웅크린 몸과 긴 귀·가느다란 꼬리',
+ 'armadillo':'구른 갑옷 몸과 삐져나온 작은 얼굴',
+ 'pangolin':'굽은 등과 꼬리를 덮는 겹비늘',
+ 'porcupine':'얼굴 둘레로 길게 퍼지는 가시',
+ 'hedgehog':'작은 얼굴과 짧은 가시의 낮은 전신',
+ 'cheetah':'달리는 날씬한 전신과 반점·눈물무늬',
+}
+
+def priority_mammal(spec,color):
+    k=spec.key;s=Sculpture(color)
+    if k in ('rhinoceros','zebra','donkey','bison','water_buffalo','moose','bighorn','warthog','llama'):
+        if k=='llama':
+            s.ell((0,-3,0),(9,18,6));s.face((7,11,6),(0,19,0),(5,4,4),(.78,.63,.46))
+            for sign in (-1,1):s.ell((sign*4,34,0),(2.4,9,2));s.ell((sign*4,34,1.5),(1,6,1),PINK)
+            for i in range(6):s.ell((i*2-5,28,1),(2,3,2),CREAM)
+            return s
+        if k=='bison':
+            s.face((15,15,9),(0,16,0),(8,5,5),(.66,.51,.38))
+            for i in range(9):s.ell((i*3-12,28+math.sin(i)*2,0),(4,5,4),BROWN)
+            s.ell((0,-1,4),(6,10,5),BROWN)
+        elif k=='moose':
+            s.ell((0,-3,0),(10,16,7));s.face((9,12,8),(0,17,0),(8,7,5),(.64,.48,.34));s.ell((0,-4,6),(3,7,2))
+        else:
+            size=(13,13,9) if k=='rhinoceros' else ((8,16,7) if k in ('zebra','donkey') else (11,12,8))
+            s.face(size,(0,15,0),(8 if k=='warthog' else 6,4,5),CREAM if k in ('donkey','bighorn') else None)
+        for sign in (-1,1):
+            if k not in ('moose','bighorn'):s.ell((sign*10,27,-1),(4,6 if k!='donkey' else 12,2))
+        if k=='rhinoceros':
+            s.rod([(0,12,11),(0,22,19),(0,30,20)],3,CREAM);s.rod([(0,23,6),(0,30,10)],2,CREAM)
+            s.ell((0,0,0),(17,6,9))
+        if k=='zebra':
+            for j in range(7):
+                y=2+j*4
+                for sign in (-1,1):s.rod([(sign*7,y,6),(sign*3,y+2,7.6),(0,y+2,8)],.9,DARK)
+            s.ell((0,0,6),(6,4,4),DARK)
+        if k=='donkey':
+            for i in range(6):s.rod([(i-3,28,0),(i-3,34,1)],.8,DARK)
+            s.ell((0,3,7),(6,4,4),CREAM)
+        if k in ('bison','water_buffalo'):
+            for sign in (-1,1):
+                pts=[(sign*9,23,0),(sign*21,20,1),(sign*29,25,3),(sign*30,31,4)] if k=='water_buffalo' else [(sign*11,26,0),(sign*18,28,0),(sign*17,35,1)]
+                s.rod(pts,1.8,CREAM)
+        if k=='moose':
+            for sign in (-1,1):
+                s.rod([(sign*5,26,0),(sign*15,35,0),(sign*28,37,0)],1.4,CREAM)
+                s.fin([(sign*13,31,0),(sign*32,34,0),(sign*26,47,0),(sign*15,43,0)],1.4,CREAM)
+                for j in range(5):s.rod([(sign*(16+j*3),40,0),(sign*(14+j*4),49-j*.6,0)],1,CREAM)
+        if k=='bighorn':
+            for sign in (-1,1):
+                pts=[(sign*(12+8*math.cos(a)),20+10*math.sin(a),-1+math.sin(a)*2) for a in np.linspace(.1,math.tau*.9,38)]
+                s.rod(pts,3.4,(.75,.65,.49))
+                for j in range(10):s.ell(pts[j*3],(3.6,1,3.3),(.64,.55,.44))
+        if k=='warthog':
+            for sign in (-1,1):
+                s.ell((sign*10,12,6),(3,3,3));s.rod([(sign*6,7,11),(sign*13,10,13),(sign*16,18,12)],1.8,CREAM)
+                s.ell((sign*3,9,13),(1.5,1,1),DARK)
+            for j in range(6):s.rod([(j-2.5,26,0),(j-2.5,35,-1)],.7,DARK)
+        return s
+    if k=='hippopotamus':
+        s.ell((0,14,0),(18,11,10));s.ell((0,-1,4),(15,5,11));s.ell((0,8,10),(13,10,2),(.45,.29,.38))
+        s.ell((0,-1,9),(10,2.5,5),PINK);s.ell((0,18,8),(15,5,7))
+        for sign in (-1,1):
+            s.eye_front(sign*9,23,7,1.4);s.ell((sign*13,27,-1),(3,3,2))
+            s.ell((sign*7,20,14),(2,1.3,1),DARK);s.rod([(sign*9,0,10),(sign*8,9,12)],2,CREAM)
+            s.ell((sign*18,-7,0),(8,1,11),(.55,.74,.73))
+        return s
+    if k=='giraffe':
+        s.ell((0,-10,0),(13,7,8));s.rod([(0,-8,0),(0,11,0),(3,31,0)],5)
+        s.ell((7,34,0),(10,5,5));s.eye_side(11,36,4.6,1.4)
+        for sign in (-1,1):s.ell((2,39,sign*5),(5,2,2));s.rod([(1,38,sign*3),(1,45,sign*3)],1.2,BROWN);s.ell((1,46,sign*3),(2,2,2),BROWN)
+        for i in range(19):
+            y=-10+i*2.3;x=(-2.5 if i%2 else 2.5);s.add(_transformed(box((3,3.5,1),.6,2),(x,y,4.4)),(.57,.39,.27))
+        s.rod([(-4,-8,-2),(-4,27,-2)],.9,BROWN)
+        return s
+    if k=='alpaca':
+        s.ell((0,2,0),(13,14,9));s.ell((0,24,0),(9,10,7))
+        for j in range(26):
+            a=j*2.399;y=5+(j%4)*6;s.ell((math.cos(a)*(10 if y<15 else 7),y,math.sin(a)*6),(4,4,4),CREAM)
+        s.ell((0,21,7),(5,4,3),(.72,.57,.45))
+        for sign in (-1,1):s.ell((sign*5,35,0),(2.5,5,2));s.eye_front(sign*4,27,7,1.3);s.ell((sign*7,-9,3),(4,2,4),BROWN)
+        return s
+    if k in ('armadillo','pangolin','porcupine','hedgehog'):
+        if k=='pangolin':
+            pts=[(-22,0,0),(-16,13,0),(-4,21,0),(9,17,0),(16,8,0),(18,1,0)]
+            s.rod(pts,6);s.ell((19,1,0),(7,4,4));s.eye_side(22,3,3.4,1)
+            for j,p in enumerate(pts[:-1]):
+                for i in range(7):
+                    a=i*math.pi/6;s.fin([(p[0]-3,p[1]+math.sin(a)*5,math.cos(a)*5),(p[0]+3,p[1]+math.sin(a)*7,math.cos(a)*7),(p[0]+7,p[1]+math.sin(a)*5,math.cos(a)*5)],.7,(.66+j*.015,.52+j*.02,.32+j*.02))
+        else:
+            size=(19,18,11) if k=='armadillo' else ((17,15,11) if k=='porcupine' else (19,10,11))
+            s.ell((0,8,0),size);s.ell((8,-1,9),(7,5,5),CREAM);s.eye_front(7,1,13,1.1);s.eye_front(13,0,11,1.1);s.ell((13,-2,14),(2,1.6,1.5),DARK)
+            if k=='armadillo':
+                for j in range(9):
+                    x=-15+j*3.5;rad=math.sqrt(max(0,1-(x/20)**2))
+                    s.rod([(x,8+17*rad*math.sin(a),11*rad*math.cos(a)) for a in np.linspace(0,math.pi,28)],1.2,(.58,.60,.64))
+            else:
+                for i in range(75):
+                    a=i*2.399;u=(i+.5)/75;y=math.sqrt(max(0,1-u*u));p=np.array([size[0]*u*math.cos(a),8+size[1]*y,size[2]*u*math.sin(a)])
+                    d=np.array([math.cos(a)*u,y,math.sin(a)*u]);length=12 if k=='porcupine' else 3.7
+                    s.rod([p,p+d*length],.7 if k=='porcupine' else .5,CREAM if i%3 else BROWN)
+            for x in (-7,8):s.ell((x,-6,5),(3,1.5,3),PINK)
+        return s
+    # Species-specific quadruped constructions below use different poses rather
+    # than one shared body decorated with an ear or horn.
+    if k=='dromedary':
+        s.ell((-5,22,0),(17,8,8));s.ell((-8,31,0),(8,11,6))
+        s.rod([(8,24,0),(15,32,0),(15,41,0),(24,47,1)],3.2)
+        s.ell((28,46,1),(6,3.8,3.6));s.eye_side(30,48,4.1,1.15)
+        s.ell((32,44,1),(4,2,3),(.82,.66,.43))
+        for sign in (-1,1):
+            z=sign*5
+            fore=[(9,18,z),(14,10,z),(22,7,z)] if sign==1 else [(9,18,z),(11,7,z),(14,0,z)]
+            hind=[(-16,18,z),(-20,8,z),(-13,1,z)] if sign==1 else [(-16,18,z),(-21,8,z),(-26,0,z)]
+            s.rod(fore,1.7);s.rod(hind,1.7)
+            for p in (fore[-1],hind[-1]):s.ell((p[0]+1,p[1],p[2]),(4,1.3,3),(.72,.58,.38))
+            s.ell((24,50,sign*3),(2.5,2,1.4))
+        s.rod([(-21,24,0),(-28,20,0),(-30,14,0)],.8,BROWN)
+        s.ell((-30,14,0),(1.8,2.2,1.5),BROWN)
+        s.ell((3,20,6),(6,3,2),(.86,.73,.51))
+        return s
+    if k=='camel':
+        sitting=k=='dromedary';y=7 if sitting else 17
+        s.ell((-4,y,0),(18,8,8))
+        for x in ((-11,3) if k=='camel' else (-3,)):s.ell((x,y+8,0),(7,9,6))
+        s.rod([(11,y+2,0),(16,y+15,0),(24,y+21,0)],3.5);s.ell((27,y+20,0),(7,4,4));s.eye_side(29,y+22,3.5)
+        for z in (-5,5):
+            if sitting:
+                s.rod([(-12,y,z),(-19,2,z),(-8,1,z)],2.2);s.rod([(10,y,z),(15,2,z),(22,1,z)],2.2)
+            else:
+                s.rod([(-13,y,z),(-14,7,z),(-11,0,z)],1.8);s.rod([(10,y,z),(13,7,z),(11,0,z)],1.8)
+        s.rod([(-20,y+2,0),(-28,y-3,0)],.9,BROWN);return s
+    if k in ('elephant','horse','tapir','reindeer','gazelle','ibex','muskox','yak','boar','anteater','aardvark','cheetah'):
+        y=16;body=(17,9,8);head=(22,22,0);legs=[]
+        if k=='elephant':body=(18,12,11);head=(16,23,0)
+        if k=='horse':body=(12,17,8);head=(15,38,0);y=20
+        if k=='gazelle':body=(19,6,5);head=(25,25,0);y=22
+        if k=='cheetah':body=(22,6,5);head=(27,19,0);y=19
+        if k=='muskox':body=(19,15,11);head=(20,16,0);y=13
+        if k in ('anteater','aardvark'):body=(16,7,7);head=(21,11,0);y=12
+        if k=='boar':body=(18,11,8);head=(20,9,0);y=14
+        s.ell((0,y,0),body,angle=-.35 if k=='horse' else (.12 if k=='boar' else 0))
+        neck=[(10,y+2,0),(head[0]-4,head[1]-2,0),head]
+        s.rod(neck,4 if k not in ('gazelle','cheetah') else 2.7)
+        hsize=(8,7,7) if k=='elephant' else (6,4.5,4)
+        s.ell(head,hsize);s.eye_side(head[0]+2,head[1]+1.5,hsize[2]*.93,1.25)
+        s.ell((head[0]+5,head[1]-2,0),(5,2.7,3),CREAM if k in ('reindeer','ibex','yak') else None)
+        for z in (-1,1):
+            if k=='horse':
+                pts=[(6,27,z*5),(13,24,z*7),(18,31,z*7)];back=[(-7,13,z*5),(-11,5,z*6),(-7,0,z*6)]
+            elif k in ('gazelle','cheetah'):
+                pts=[(11,y-2,z*4),(20,10,z*5),(32,9,z*5)];back=[(-12,y-2,z*4),(-24,13,z*5),(-34,4,z*5)]
+            else:
+                fore_y=8 if k=='ibex' else 0;pts=[(11,y-4,z*6),(12,7+fore_y,z*6),(17,fore_y,z*6)];back=[(-11,y-4,z*6),(-14,5,z*6),(-11,0,z*6)]
+            s.rod(pts,2.8 if k=='elephant' else 1.8);s.rod(back,2.8 if k=='elephant' else 1.8);legs.extend((pts[-1],back[-1]))
+        _hooves(s,legs)
+        if k=='elephant':
+            for z in (-7,7):s.ell((10,24,z),(6,10,4))
+            s.rod([(22,23,0),(27,15,0),(28,4,0),(35,4,0),(38,11,0)],2.8)
+            for z in (-4,4):s.rod([(20,19,z),(27,17,z),(32,20,z)],1.2,CREAM)
+        if k=='horse':
+            s.rod([(0,28,-2),(6,35,-2),(12,42,-2)],2.7,BROWN);s.rod([(-9,18,0),(-23,19,0),(-26,10,0)],3.5,BROWN)
+            s.rod([(head[0]+4,head[1]+2,3),(head[0]+6,head[1]-2,3)],1.4,CREAM)
+        if k=='tapir':
+            s.ell((-1,y,0),(9,9.3,8.2),CREAM);s.rod([(27,21,0),(32,16,0),(32,12,0)],2.3)
+        if k in ('reindeer','ibex','gazelle','yak','muskox'):
+            for sign in (-1,1):
+                p=(head[0]-2,head[1]+3,sign*3)
+                if k=='ibex':
+                    pts=[(p[0]-10*math.sin(a),p[1]+17*math.cos(a),p[2]) for a in np.linspace(0,2.2,28)];s.rod([p,*pts],1.7,CREAM)
+                    for i in range(0,28,3):s.ell(pts[i],(2,.65,2),(.62,.56,.45))
+                    s.add(_transformed(box((15,8,16),1,3),(17,3,0)),(.63,.71,.69))
+                elif k=='reindeer':
+                    s.rod([p,(p[0]-3,p[1]+13,p[2]*1.7),(p[0]-11,p[1]+24,p[2]*2)],1.1,CREAM)
+                    for j in range(4):s.rod([(p[0]-j*2,p[1]+7+j*3,p[2]*1.6),(p[0]+7-j,p[1]+13+j*3,p[2]*2.4)],.7,CREAM)
+                elif k=='gazelle':s.rod([p,(p[0]-2,p[1]+9,p[2]),(p[0]-7,p[1]+16,p[2])],1,DARK)
+                else:s.rod([p,(p[0]+2,p[1]+7,sign*10),(p[0]-4,p[1]+13,sign*13)],1.5,CREAM)
+            if k=='reindeer':s.ell((14,y+4,0),(4,10,6),CREAM)
+        if k in ('muskox','yak'):
+            for x in range(-16,15,3):
+                for z in (-7,7):s.rod([(x,y+3,z),(x-2,1,z*1.25)],1.8,BROWN if k=='muskox' else None)
+            if k=='yak':s.ell((head[0],head[1]+2,3),(3,4,2),CREAM)
+        if k=='boar':
+            s.ell((26,5,0),(7,3,4))
+            for i in range(12):s.rod([(-12+i*2.5,y+8,0),(-14+i*2.5,y+14,0)],.7,BROWN)
+        if k=='anteater':
+            s.ell((29,9,0),(15,1.8,2));s.rod([(-13,14,0),(-25,20,0),(-32,30,0)],5,BROWN)
+            for i in range(12):s.rod([(-18,16,0),(-28-i*.7,17+i,(-1 if i%2 else 1)*3)],1.4,BROWN)
+            s.rod([(9,18,-5),(3,13,6),(-4,8,6)],2.3,DARK)
+        if k=='aardvark':
+            for z in (-3,3):s.ell((head[0]-1,head[1]+10,z),(2.3,9,1.8))
+            s.ell((30,10,0),(10,2.5,2));s.rod([(-13,14,0),(-29,6,0),(-35,8,0)],1.4,PINK)
+        if k=='cheetah':
+            for i in range(48):
+                x=-17+(i%12)*3;yspot=y+(i//12-1.5)*2.6
+                s.ell((x,yspot,4.7),(1,.8,.5),BROWN)
+            s.rod([(-18,20,0),(-32,24,0),(-42,19,0)],2)
+            for x in (-37,-41):s.ell((x,21,0),(1,2,2),DARK)
+            s.rod([(28,21,3.6),(30,17,3)],.6,DARK)
+        return s
+    raise KeyError(k)
+
+MAMMAL_LAYOUTS={
+ 'lion':'mane portrait','tiger':'seated striped body','snow_leopard':'perched long tail',
+ 'wolf':'howling profile','fox':'sleeping curl','fennec':'large ear portrait',
+ 'bear':'standing heavy body','polar_bear':'long neck walking','panda':'seated black white body',
+ 'raccoon':'masked face','badger':'striped face','skunk':'arched plume tail','meerkat':'alert upright',
+ 'hyena':'sloping spotted body','gorilla':'knuckle stance','orangutan':'long arm hanging',
+ 'gibbon':'overhead swinging','baboon':'muzzle portrait','lemur':'ring tail display',
+ 'squirrel':'raised bush tail','rabbit':'ear portrait','kangaroo':'bounding body',
+ 'wallaby':'seated body','koala':'clinging body','sloth':'hanging body',
+ 'beaver':'flat paddle tail','platypus':'bill portrait','otter':'floating supine',
+ 'red_panda':'perched striped tail','capybara':'broad muzzle portrait','wombat':'square cheek portrait',
+ 'tasmanian_devil':'open cheek portrait','numbat':'striped low body','echidna':'radiating spines',
+ 'quokka':'smiling portrait','jerboa':'springing long feet','springhare':'long ear running',
+ 'mole':'spread digging hands','star_nosed_mole':'star snout portrait','shrew':'long snout portrait',
+ 'desman':'narrow swimming body','microbat':'open scalloped wings','flying_fox':'folded hanging wings',
+ 'colugo':'broad gliding membrane','flying_squirrel':'long tail glide','dormouse':'curled sleeping body',
+ 'chinchilla':'round ear portrait','guinea_pig':'plump cheek portrait','agouti':'high rump crouch',
+ 'paca':'spotted flank body','marmot':'heavy standing body','prairie_dog':'sentinel upright',
+ 'mountain_beaver':'low round body','hamster':'full cheek portrait','gerbil':'long tail leap',
+ 'muskrat':'lateral swimming tail','nutria':'incisor portrait','coati':'extended snout portrait',
+ 'caracal':'ear tuft portrait','saiga':'inflated nose portrait',
+}
+PORTRAITS={
+ 'lion':(11,11,7,3,3),'fennec':(8,9,5,6,13),'raccoon':(10,10,6,4,4),
+ 'badger':(10,8,7,3,3),'baboon':(9,12,5,3,3),'rabbit':(8,10,5,3,16),
+ 'platypus':(10,8,10,2,2),'capybara':(14,10,10,2,3),'wombat':(13,11,9,3,3),
+ 'tasmanian_devil':(11,10,7,4,5),'quokka':(10,10,6,4,6),
+ 'mole':(10,8,5,1,1),'star_nosed_mole':(9,8,5,1,1),'shrew':(8,7,4,2,3),
+ 'chinchilla':(12,11,7,6,8),'guinea_pig':(13,10,9,3,3),'hamster':(13,11,10,3,4),
+ 'nutria':(12,10,8,3,3),'coati':(9,10,5,3,4),'caracal':(9,10,5,4,8),
+ 'saiga':(10,13,9,3,4),
+}
+
+def portrait_mammal(spec,color):
+    k=spec.key;w,h,m,ew,eh=PORTRAITS[k];s=Sculpture(color)
+    s.face((w,h,8),(0,14,0),(m,4,4),CREAM)
+    for sign in (-1,1):
+        s.ell((sign*w*.78,14+h,0),(ew,eh,2.5))
+        if ew>2:s.ell((sign*w*.78,14+h,2),(ew*.52,eh*.7,.8),PINK)
+    s.ell((0,-1,0),(w*.9,7,6))
+    if k=='lion':
+        for i in range(26):
+            a=i*math.tau/26;s.ell((16*math.cos(a),14+16*math.sin(a),-1),(5,5,4),(.68,.47,.30))
+        s.ell((0,9,10),(5,3,4),CREAM)
+    if k in ('raccoon','badger'):
+        for sign in (-1,1):
+            if k=='raccoon':s.ell((sign*4.8,16,7.7),(4.5,3.5,1),DARK)
+            else:s.rod([(sign*4,23,7),(sign*5,16,8),(sign*4,8,9)],2,DARK)
+            s.eye_front(sign*4.8,16,9,1.4)
+    if k in ('capybara','wombat','guinea_pig','hamster','nutria'):
+        for sign in (-1,1):s.ell((sign*m*.55,8,9),(m*.65,5,4),CREAM)
+        s.ell((0,11,12),(2.5,1.4,1),DARK)
+        if k in ('hamster','nutria'):
+            for sign in (-1,1):s.ell((sign*1.3,5,12),(1,2,1),(.85,.65,.38) if k=='nutria' else CREAM)
+        if k=='wombat':s.add(_transformed(box((14,8,8),2,4),(0,8,10)),CREAM)
+    if k=='platypus':
+        s.ell((0,7,12),(13,2.5,10),(.62,.55,.41));s.ell((-4,9,18),(1,.6,1),DARK);s.ell((4,9,18),(1,.6,1),DARK)
+    if k in ('star_nosed_mole','coati','shrew','saiga'):
+        if k=='star_nosed_mole':
+            for i in range(22):
+                a=i*math.tau/22;s.rod([(0,8,13),(5*math.cos(a),8+4*math.sin(a),15)],.55,PINK)
+        elif k=='saiga':s.ell((0,7,12),(7,6,7));s.ell((0,3,15),(5,3,3))
+        else:s.ell((0,7,13),(3,3,10));s.ell((0,7,22),(1.6,1.3,1),DARK)
+    if k=='caracal':
+        for sign in (-1,1):s.rod([(sign*7,30,0),(sign*9,39,0)],.8,DARK)
+    if k=='mole':
+        for sign in (-1,1):
+            s.ell((sign*15,3,8),(6,3,5),PINK)
+            for j in range(5):s.rod([(sign*(11+j*2),3,11),(sign*(12+j*2),0,16)],.65,CREAM)
+    if k in ('fennec','rabbit','chinchilla'):
+        for sign in (-1,1):s.rod([(sign*5,10,12),(sign*14,10,15)],.25,CREAM)
+    if k=='quokka':s.rod([(-4,7,12),(0,5,13),(4,7,12)],.45,BROWN)
+    return s
+
+def arboreal_mammal(spec,color):
+    k=spec.key;s=Sculpture(color)
+    if k in ('gorilla','bear','panda','meerkat','prairie_dog','marmot','tiger'):
+        heavy=k in ('gorilla','bear','panda','marmot','tiger');w=11 if heavy else 6
+        s.ell((0,8,0),(w,16,8 if heavy else 5));s.face((8 if heavy else 5,8,6),(0,28,0),(5,3,4),CREAM)
+        for sign in (-1,1):
+            s.ell((sign*7,-5,4),(5,3,6),DARK)
+            s.rod([(sign*w,17,0),(sign*(w+7),5,1),(sign*(w+7),-6,5)],3 if heavy else 1.3)
+            s.ell((sign*6,35,0),(3,3,2))
+        if k=='gorilla':s.ell((0,15,7),(9,9,2),(.55,.61,.61))
+        if k=='panda':
+            for sign in (-1,1):
+                s.ell((sign*5,29,5),(3.5,3,1),DARK);s.eye_front(sign*5,29,7,1.2);s.ell((sign*6,35,0),(3,3,2),DARK)
+                s.rod([(sign*10,17,0),(sign*15,5,3)],3,DARK)
+        if k=='tiger':
+            for sign in (-1,1):
+                for j in range(6):s.rod([(sign*10,-1+j*4,6),(sign*4,1+j*4,8)],.9,BROWN)
+                for j in range(3):s.rod([(sign*7,25+j*3,5),(sign*3,26+j*3,7)],.6,BROWN)
+        if k in ('meerkat','prairie_dog'):s.rod([(-3,-3,0),(-13,-8,0),(-21,-6,0)],1.3)
+        return s
+    if k in ('orangutan','gibbon','sloth','koala'):
+        s.ell((0,2,0),(8,12,6));s.face((7,8,6),(0,18,0),(4,3,3),(.72,.58,.44))
+        if k=='koala':
+            s.rod([(-11,-22,-2),(-11,30,-2)],3,(.57,.48,.36))
+            for sign in (-1,1):s.ell((sign*8,23,0),(6,5,3));s.rod([(sign*7,8,0),(-12,4+sign*6,3)],2.5)
+            s.ell((0,16,7),(2.5,4,2),DARK)
+        else:
+            s.rod([(-25,29,-2),(0,32,-2),(25,29,-2)],1.7,(.62,.52,.37))
+            for sign in (-1,1):
+                s.rod([(sign*7,10,0),(sign*18,19,0),(sign*21,30,0)],2.5 if k=='orangutan' else 1.8)
+                s.rod([(sign*5,-7,0),(sign*11,-16,4),(sign*5,-20,6)],2)
+                if k=='sloth':
+                    for j in range(3):s.rod([(sign*21,30,0),(sign*(21+j),33,2)],.5,CREAM)
+            if k=='orangutan':
+                for j in range(15):s.rod([((j%5-2)*3,8+j//5*4,5),((j%5-2)*3,2+j//5*4,5)],.65,(.77,.51,.32))
+        return s
+    if k in ('fox','dormouse'):
+        s.ell((0,0,0),(20,10,13));s.rod([(-12,4,0),(-20,9,0),(-8,12,11),(10,6,13)],4 if k=='fox' else 2.5)
+        s.ell((9,3,10),(8,5,5),CREAM);s.ell((15,3,12),(3,2,3));s.ell((19,3,13),(1.3,1,1),DARK)
+        for sign in (-1,1):s.ell((6+sign*4,10,9),(2,5,2));s.rod([(6+sign*3,5,14),(9+sign*3,4,14)],.35,DARK)
+        if k=='fox':s.ell((10,6,13),(5,3,3),CREAM)
+        return s
+    return None
+
+def _copy(parts):return [((v.copy(),ix.copy()),tuple(t),m,r) for (v,ix),t,m,r in parts]
+def _transform(parts,angle=0,scale=(1,1,1),offset=(0,0,0),axis='z'):
+    c=math.cos(angle);s=math.sin(angle)
+    mat=np.array([[c,-s,0],[s,c,0],[0,0,1]]) if axis=='z' else np.array([[c,0,s],[0,1,0],[-s,0,c]])
+    scale=np.asarray(scale,float);offset=np.asarray(offset,float)
+    result=[]
+    for (v,ix),t,m,r in parts:
+        v=v.copy();v[:,:3]=(v[:,:3]*scale)@mat.T+offset
+        normals=(v[:,3:]/scale)@mat.T;normals/=np.linalg.norm(normals,axis=1)[:,None];v[:,3:]=normals
+        result.append(((v,ix.copy()),t,m,r))
+    return result
+
+def _bounds(parts):
+    xyz=np.concatenate([p[0][0][:,:3] for p in parts]);return xyz.min(0),xyz.max(0)
+def _normalized(parts):
+    lo,hi=_bounds(parts);center=(lo+hi)*.5;factor=62/max(hi-lo)
+    return _transform(parts,scale=(factor,)*3,offset=-center*factor)
+
+def _eyes_with_glints(parts):
+    result=[];extra=Sculpture((.8,.8,.7))
+    for (v,ix),t,m,r in parts:
+        result.append(((v,ix),t,m,r))
+        if max(t)<.30:
+            lo=v[:,:3].min(0);hi=v[:,:3].max(0);size=hi-lo
+            if .25<max(size)<4 and min(size)>.15:
+                p=(lo+hi)*.5;extra.ell(p+np.array([.15,size[1]*.18,size[2]*.42]),(.27,.27,.2),(.97,.94,.84))
+    return result+extra.parts
+
+def _anatomical_recolour(parts,color,palette,mode):
+    primary,light,accent=map(_hex_rgb,palette);lo,hi=_bounds(parts);mid=(lo+hi)*.5
+    result=[]
+    for (v,ix),t,m,r in parts:
+        pmin=v[:,:3].min(0);pmax=v[:,:3].max(0);span=pmax-pmin;p=(pmin+pmax)*.5
+        # Keep authored eyes, ivory, gill patterns and species markings intact.
+        if np.allclose(t,color,atol=.015):
+            if mode=='bird':
+                tint=light if abs(p[2])>(hi[2]-lo[2])*.18 else (accent if p[1]>mid[1]+(hi[1]-lo[1])*.2 else primary)
+            elif mode=='bug':
+                tint=light if span[1]>span[2]*1.4 and abs(p[2])>(hi[2]-lo[2])*.15 else (accent if max(span)<8 else primary)
+            elif mode=='fungus':
+                tint=primary if span[0]>span[1]*1.7 else (light if p[1]<mid[1] else accent)
+            elif mode=='mineral':
+                tint=light if p[1]>mid[1]+(hi[1]-lo[1])*.12 else (accent if span[1]<span[0]*.45 else primary)
+            elif mode=='marine':
+                tint=light if p[1]<mid[1] or max(span)<5 else (accent if abs(p[2])>(hi[2]-lo[2])*.22 else primary)
+            else:tint=light if p[1]<mid[1]-(hi[1]-lo[1])*.18 else (accent if max(span)<6 else primary)
+            result.append(((v.copy(),ix.copy()),tint,m,r))
+        else:result.append(((v.copy(),ix.copy()),tuple(t),m,r))
+    return result
+
+_MORE_PRIMARY='''
+bearded_dragon D8B58D
+basilisk A8C99C
+sailfin_lizard 8ABBB0
+thorny_devil D9B097
+gila_monster C89F9A
+skink B9C3A2
+glass_lizard C4CDB7
+slowworm BCB2A1
+tuatara A0B7A7
+draco B8C7A0
+matamata B1AB92
+leatherback 8DAAB8
+mata_river_terrapin B9D0BA
+spiny_softshell C6CBA7
+gaboon_viper CBAE9E
+horned_viper D7BF9D
+vine_snake B4D2AB
+hognose CDB6A3
+caecilian B1ABC0
+surinam_toad C3B29D
+basket_star BFA2BE
+feather_star D5AF97
+sea_pen DCB8BB
+sea_pansy B7C3D9
+sea_pork DCC7A6
+sea_squirt D2A693
+salp B7D5CF
+pyrosome BDCCE0
+comb_jelly C9C0E1
+venus_girdle E3C6CF
+portuguese_manowar B6BBE0
+sea_angel CEDDD5
+sea_butterfly D7C7DF
+blue_dragon 92BFD7
+spanish_dancer DFA6A4
+sea_hare B0C6A3
+chiton 9FB9AF
+limpet D1BAA4
+razor_clam CDBD9D
+shipworm D2C3B8
+goose_barnacle C3CBBF
+acorn_barnacle BBC8C0
+mantis_shrimp B6C7A0
+isopod AABCCA
+quartz C6DDE0
+pyrite D9C47D
+fluorite BCB1D7
+calcite E0D2AF
+gypsum D8DFDC
+aragonite D7C7AB
+halite E0BDB8
+bismuth AEC6CF
+stibnite A1B6CA
+kyanite 96BBD2
+tourmaline A6C1B2
+beryl B1D5C6
+garnet CE9A9D
+magnetite 93A4AB
+malachite 91BCA3
+hematite ACB5BF
+sulfur E5D18D
+copper C99E82
+azurite 8DAED2
+cuprite CB9B93
+chrysocolla 8FC7BF
+goethite B8A179
+lepidocrocite C4A88E
+rutile CB9E85
+anatase ADBBCF
+brookite BFA992
+cassiterite C4AE8D
+sphalerite CBB480
+galena A8BCC6
+chalcopyrite D6C197
+bornite BBA7BE
+molybdenite AABBC5
+wulfenite E3BE8C
+vanadinite D9A793
+apatite B2CABB
+scheelite DDC49C
+celestine B7D4DE
+barite C7C9DD
+strontianite C9D9B5
+smithsonite B1D0C1
+rhodochrosite DBB4C2
+dioptase 98C3AC
+tyrannosaurus A8BC97
+allosaurus 9FB8C9
+spinosaurus B4B4CC
+baryonyx A1C1B7
+carnotaurus CEAD9D
+dilophosaurus B9C895
+ceratosaurus C0AE9E
+cryolophosaurus ACBECB
+velociraptor C8B78E
+deinonychus B6AB99
+microraptor 94ADC2
+archaeopteryx C8BA9F
+oviraptor A9C2BD
+gigantoraptor C9B8CD
+therizinosaurus A8C5AB
+deinocheirus B8BCA5
+gallimimus D5BD94
+compsognathus B8CEB0
+triceratops B4BEA0
+styracosaurus C8A9A7
+pachyrhinosaurus B6B8CD
+protoceratops D2BA98
+psittacosaurus BEC99E
+stegosaurus A1BBB3
+kentrosaurus B8B6CC
+ankylosaurus B4BDA6
+edmontonia C3B79B
+pachycephalosaurus B3CAD0
+parasaurolophus D2B797
+corythosaurus B3C9B1
+lambeosaurus C8B2BD
+tsintaosaurus B4C7B9
+edmontosaurus B6B6A6
+iguanodon A9C6A2
+ouranosaurus C8B791
+diplodocus 9FBEC6
+brachiosaurus B4C4AD
+apatosaurus B1B1C9
+amargasaurus C2B49A
+mamenchisaurus A8C4BB
+argentinosaurus BCC6C2
+pteranodon C7B8A9
+quetzalcoatlus B2C8C5
+rhamphorhynchus C1B1C8
+dimorphodon CCB49B
+plesiosaurus A4BBCD
+elasmosaurus B2C9C2
+mosasaurus 9AAFB8
+ichthyosaurus B4C7D1
+dunkleosteus B8B4AC
+dimetrodon B9BB9B
+lystrosaurus CCBBA5
+smilodon D3B689
+mammoth BDA28E
+woolly_rhino B1ACA4
+megatherium C4B59A
+glyptodon B6B6AA
+megaceros CDB28C
+dodo BDC5C2
+moa BFB399
+'''
+for row in _MORE_PRIMARY.strip().splitlines():
+    key,h=row.split();COLORS[key]='#'+h
+
+NATURE_STRUCTURE_PALETTES={
+ 'landforms':('#D2B894','#E7D7B0','#A5C7BD'),
+ 'volcanic':('#A9B6BF','#D8C6B1','#D8A394'),
+ 'astronomy':('#A4C9D4','#ECD8AB','#C7ACD4'),
+ 'microscopy':('#BCD6B6','#EAD8BF','#C4B5D8'),
+}
+_NEW_STRUCTURE_COLORS='''
+land_mesa D6AF94
+land_butte CBB79B
+land_inselberg B6C5BD
+land_tor C6BBB0
+land_hoodoo D1ACA0
+land_natural_arch DBC099
+land_balanced_rock B7B5BC
+land_canyon D3AA8C
+land_badlands C6AE9A
+land_karst_tower B3C4B5
+land_sinkhole B9CDBD
+land_cuesta D3BCA0
+land_alluvial_fan D9C29C
+land_river_delta B6C7A5
+land_meander B8D1B9
+land_oxbow B4C9C0
+land_braided_river C5D0B4
+land_waterfall B1C5C7
+land_rapids B9CCC5
+land_point_bar D2C7A6
+land_drumlin C1C9AD
+land_esker CDBDAA
+land_moraine B4C1C7
+land_cirque AEBFCC
+land_arete BBC8D4
+land_hanging_valley B1C6C3
+land_fjord A8C4CF
+land_tombolo D8CAA9
+land_spit D5BEA2
+land_lagoon B8D1BD
+land_barrier_island C8D0AD
+geo_shield_volcano A7B5B8
+geo_stratovolcano B8ADB8
+geo_cinder_cone C7A69B
+geo_maar B4C8B9
+geo_tuff_ring CCBEA7
+geo_caldera ADBAB7
+geo_lava_dome B6B0B8
+geo_spatter_cone C5A398
+geo_fissure_eruption BAA6A3
+geo_lava_fountain CBA89C
+geo_lava_lake B9A8AF
+geo_lava_tube A3B5BD
+geo_lava_skylight B7B7B0
+geo_pahoehoe ACB8B2
+geo_aa_lava B8ADAA
+geo_pillow_lava A5BFBC
+geo_columnar_joint AABAC6
+geo_volcanic_neck B6ACC1
+geo_dike ACB8BD
+geo_sill BDB8AF
+geo_laccolith C0B2BF
+geo_batholith B5B8AE
+geo_volcanic_bomb C3B0A1
+geo_lapilli_bed D1B99E
+geo_ignimbrite D1AFA6
+geo_volcanic_breccia C0B6A5
+geo_fumarole B6C5C0
+geo_geyser B1CCD0
+geo_hot_spring C3D1B7
+geo_mud_pot CABAA5
+geo_hydrothermal_terrace DED0AB
+astro_spiral_galaxy A3C4DB
+astro_barred_galaxy B8B6D7
+astro_elliptical_galaxy E1CCA5
+astro_lenticular_galaxy C0C9D5
+astro_irregular_galaxy C9B4D2
+astro_ring_galaxy A9CDD0
+astro_interacting_galaxies C5B8D9
+astro_globular_cluster E4D3AB
+astro_open_cluster B6D0DE
+astro_binary_star D8C6AD
+astro_contact_binary E2B9A2
+astro_protoplanetary_disk CDBAA8
+astro_black_hole_disk CBB3C3
+astro_crab_nebula CAA8BA
+astro_butterfly_nebula B4CDD0
+astro_ring_nebula B8C7DA
+astro_horsehead_nebula A5B1BB
+astro_creation_pillars B8BA9D
+astro_orion_nebula C7B8D7
+astro_comet B1D2D3
+astro_asteroid BEB7AA
+astro_saturn DCCAA5
+astro_lunar_crater BDC8D0
+astro_solar_prominence E4BEA0
+astro_sunspot DFCCA8
+astro_solar_corona EADBB7
+astro_cosmic_web B5C1DB
+astro_einstein_ring B5D4D4
+astro_einstein_cross DCC4D6
+astro_stellar_bow_shock BFD3B7
+astro_supernova_1987a D8BBC4
+micro_amoeba BED7B4
+micro_paramecium B5D1CD
+micro_stentor B7CADD
+micro_vorticella D2C0DC
+micro_didinium D3D7AD
+micro_euplotes C7D6C0
+micro_lacrymaria E1C9B3
+micro_suctorian BCC9DB
+micro_actinophrys DBD2AE
+micro_radiolarian B1CEDA
+micro_foraminifer DDCFB6
+micro_choanoflagellate C3D4B7
+micro_giardia BBD3C9
+micro_trichomonas D8C3D1
+micro_trypanosoma CCBAD6
+micro_leishmania D8CAA9
+micro_bacteriophage A9C6D6
+micro_tobacco_mosaic C7D2A3
+micro_adenovirus C8B1D5
+micro_coronavirus D8B6C8
+micro_ebola CCB6A6
+micro_rabies B9C5D8
+micro_poxvirus D4C4B6
+micro_spirillum B9D2BC
+micro_micrococcus DED2AD
+micro_streptococcus C6BDDB
+micro_staphylococcus DCC4B2
+micro_bacillus B4D0D0
+micro_vibrio C1D4B4
+micro_caulobacter D3C3DA
+micro_myxococcus DCC7A9
+'''
+for row in _NEW_STRUCTURE_COLORS.strip().splitlines():
+    key,h=row.split();COLORS[key]='#'+h
+
+BIRD_PORTRAITS={'owl','barn_owl','snowy_owl','toucan','hornbill','rooster','cockatoo','puffin','penguin','kiwi_bird','shoebill','ostrich','cassowary'}
+def bird_portrait(spec,color):
+    k=spec.key;s=Sculpture(color);pale=(.94,.89,.72)
+    head_y=19;headsize=(10,11,8)
+    if k=='ostrich':
+        s.rod([(0,-25,0),(0,3,0),(1,23,0)],3);headsize=(6,6,5);head_y=28
+    else:s.ell((0,-2,0),(12,15,8))
+    if k=='kiwi_bird':headsize=(6,6,5);head_y=6;s.ell((-4,-4,0),(18,15,12))
+    if k=='penguin':headsize=(8,9,7);s.ell((0,0,6),(8,13,3),pale)
+    s.ell((0,head_y,0),headsize)
+    for sign in (-1,1):
+        if k not in ('kiwi_bird','ostrich'):s.ell((sign*12,-1,-1),(4,11,3),pale if k=='cockatoo' else (.54,.64,.66),angle=sign*.25)
+        s.eye_front(sign*headsize[0]*.43,head_y+1,headsize[2]*.9,1.6 if k in ('owl','barn_owl','snowy_owl') else 1.3)
+    if k in ('owl','barn_owl','snowy_owl'):
+        for sign in (-1,1):
+            s.ell((sign*4.8,head_y,7),(5,6,2),pale);s.eye_front(sign*4.8,head_y+1,9,1.8)
+            if k=='owl':s.cone((sign*7,head_y+7,0),2,8)
+        s.cone((0,head_y-2,10),1.6,4,(.65,.52,.34),angle=math.pi)
+        if k=='barn_owl':s.fin([(-9,head_y+3,7),(0,head_y-10,8),(9,head_y+3,7)],.6,pale)
+    elif k in ('toucan','hornbill','shoebill'):
+        length=23 if k=='toucan' else (18 if k=='hornbill' else 14)
+        s.ell((length*.45,head_y-2,5),(length*.7,5 if k!='shoebill' else 7,4),(.86,.72,.42))
+        s.ell((length,head_y-3,5),(2.5,3.5,4),(.46,.50,.49))
+        if k=='hornbill':s.ell((7,head_y+6,2),(9,5,3),(.77,.63,.40))
+    elif k in ('rooster','cockatoo','cassowary'):
+        s.ell((0,head_y-4,10),(3,2,4),(.81,.67,.40))
+        for i in range(6):
+            if k=='rooster':s.ell((i*2-5,head_y+11,0),(2,4+i%2,2),(.83,.48,.45))
+            elif k=='cockatoo':s.rod([(i-3,head_y+6,0),(i*2-7,head_y+19-i*.5,0)],1.4,(.88,.77,.44))
+        if k=='cassowary':s.cone((0,head_y+8,-1),4,12,(.63,.63,.48))
+    elif k=='kiwi_bird':s.rod([(5,head_y,5),(16,head_y-2,8),(30,head_y-5,7)],.8,(.77,.66,.48))
+    else:s.ell((0,head_y-4,9),(3,2.4,4),(.86,.65,.41))
+    if k=='puffin':
+        for sign in (-1,1):s.ell((sign*5,head_y,6),(4,6,2),pale);s.eye_front(sign*5,head_y+1,8,1.3)
+        s.ell((0,head_y-2,10),(5,4,2),(.84,.59,.43))
+    return s
+
+def _bird_marks(spec,color,parts):
+    k=spec.key;s=Sculpture(color);lo,hi=_bounds(parts)
+    # Painted feather tracts are shallow physical overlays, never backdrop tiles.
+    if k in ('duck','mandarin_duck','peacock','parrot','kingfisher','robin','quetzal','bee_eater','roller_bird','golden_pheasant'):
+        head_candidates=[((v[:,:3].max(0)+v[:,:3].min(0))*.5,v[:,:3].max(0)-v[:,:3].min(0)) for (v,ix),t,m,r in parts if max(v[:,:3].max(0)-v[:,:3].min(0))<13 and min(t)>.25]
+        if head_candidates:
+            p,sz=max(head_candidates,key=lambda q:q[0][1]);s.ell(p,(max(2,sz[0]*.45),max(2,sz[1]*.45),max(1.4,sz[2]*.48)),(.39,.64,.61) if k in ('duck','peacock','quetzal') else (.83,.62,.43))
+    if k in ('eagle','falcon','vulture','albatross','crane','stork','swan','goose','woodpecker','magpie','gannet','cormorant','anhinga'):
+        for (v,ix),t,m,r in parts:
+            p=(v[:,:3].max(0)+v[:,:3].min(0))*.5;span=v[:,:3].max(0)-v[:,:3].min(0)
+            if abs(p[2])>(hi[2]-lo[2])*.22 and span[0]>4:
+                s.rod([(p[0]-span[0]*.25,p[1],p[2]),(p[0]+span[0]*.25,p[1]+1,p[2])],.6,(.42,.52,.58))
+    if k in ('flamingo','heron','crane','stork','ibis','spoonbill','secretary_bird','avocet','curlew','jacana'):
+        return _transform(parts+s.parts,angle=.10 if k in ('flamingo','avocet') else -.08)
+    if k in ('hummingbird','swallow','swift','frigatebird','bee_eater'):
+        return _transform(parts+s.parts,angle=.22,scale=(1.08,.87,1.07))
+    return parts+s.parts
+
+def _fish_marks(spec,color,parts):
+    k=spec.key;s=Sculpture(color);lo,hi=_bounds(parts);size=hi-lo
+    # The first body mesh establishes genuine anatomical placement of markings.
+    v=parts[0][0][0];a=v[:,:3].min(0);b=v[:,:3].max(0);c=(a+b)*.5;rad=(b-a)*.5
+    spot_species={'trout','pufferfish','porcupinefish','whale_shark','zebra_shark','grouper','garden_eel','moray'}
+    stripe_species={'angelfish','discus','clownfish','triggerfish','archerfish','boxfish','lionfish'}
+    if k in spot_species and rad[0]>4:
+        for i in range(28):
+            x=c[0]+rad[0]*(-.7+(i%7)*.23);y=c[1]+rad[1]*(i//7-1.5)*.35
+            z=c[2]+rad[2]*math.sqrt(max(.05,1-((x-c[0])/rad[0])**2-((y-c[1])/rad[1])**2))
+            s.ell((x,y,z),(.6,.6,.4),CREAM if k in ('whale_shark','moray') else (.45,.55,.51))
+    if k in stripe_species and rad[0]>4:
+        n=3 if k=='clownfish' else 6
+        for i in range(n):
+            x=c[0]+rad[0]*(-.65+i*1.3/max(n-1,1));z=c[2]+rad[2]*math.sqrt(max(.05,1-((x-c[0])/rad[0])**2))
+            s.rod([(x,c[1]-rad[1]*.6,z*.8),(x,c[1]+rad[1]*.7,z*.8)],.9,CREAM if k=='clownfish' else (.48,.58,.59))
+    if k in ('tuna','salmon','swordfish','marlin','flyingfish','sailfish','arowana','arapaima','gar','pike'):
+        s.rod([(c[0]-rad[0]*.65,c[1],c[2]+rad[2]*.85),(c[0]+rad[0]*.7,c[1],c[2]+rad[2]*.85)],.65,(.87,.88,.72))
+    if k in ('anglerfish','frogfish','catfish','pufferfish','sunfish'):
+        x=c[0]+rad[0]*.73;s.ell((x,c[1]-rad[1]*.1,c[2]+rad[2]*.8),(rad[0]*.15,rad[1]*.35,1),(.35,.43,.46))
+        s.ell((x,c[1]-rad[1]*.18,c[2]+rad[2]*.8+.7),(rad[0]*.1,rad[1]*.1,.6),(.85,.65,.60))
+    if k in ('seahorse','razorfish','snipefish'):return _transform(parts+s.parts,angle=-.12)
+    if k in ('manta','stingray','guitar_fish','electric_ray','skate'):return _transform(parts+s.parts,angle=.18,scale=(.9,1.1,1.04))
+    if k in ('betta','goldfish','discus'):return _transform(parts+s.parts,angle=.13)
+    return parts+s.parts
+
+BUTTERFLIES={'butterfly','moth','earless_moth','atlas_moth','luna_moth','glasswing','morpho'}
+def butterfly_geometry(spec,color):
+    k=spec.key;s=Sculpture(color);p=BUG_PALETTES[k];primary,light,accent=map(_hex_rgb,p)
+    width={'butterfly':25,'moth':21,'earless_moth':23,'atlas_moth':31,'luna_moth':24,'glasswing':23,'morpho':29}[k]
+    s.ell((0,0,0),(2.4,14,2.4),accent);s.ell((0,12,0),(3.2,3,2.8),primary)
+    for sign in (-1,1):
+        s.eye_front(sign*1.7,13,2.2,.8);s.rod([(sign*1.5,14,0),(sign*5,21,0),(sign*9,22,0)],.4,accent)
+        wing=[(sign*2,7,0),(sign*(width*.5),24,0),(sign*width,25 if k!='earless_moth' else 14,0),(sign*(width*.85),3,0),(sign*5,-4,0)]
+        s.fin(wing,1.2,primary)
+        hind=[(sign*2,-3,0),(sign*(width*.75),5,0),(sign*(width*.87),-14,0),(sign*(width*.45),-21,0),(sign*2,-10,0)]
+        s.fin(hind,1,light)
+        for outer in wing[1:4]:s.rod([(sign*2,6,1.4),(outer[0]*.95,outer[1]*.95,1.4)],.45,accent)
+        for outer in hind[1:4]:s.rod([(sign*2,-4,1.2),(outer[0]*.95,outer[1]*.95,1.2)],.4,accent)
+        if k in ('atlas_moth','moth','luna_moth'):
+            s.ell((sign*width*.54,10,1.7),(4,5,.8),accent);s.ell((sign*width*.54,10,2.4),(2.2,3,.5),light)
+        if k in ('butterfly','morpho'):
+            for j in range(6):s.ell((sign*(width*.72+j%2*2),18-j*4,1.8),(1.2,1.6,.6),light if k=='butterfly' else accent)
+        if k in ('luna_moth','butterfly'):
+            s.rod([(sign*width*.55,-15,0),(sign*width*.47,-27,0),(sign*width*.3,-35,0)],1.5 if k=='luna_moth' else .9,primary)
+        if k=='glasswing':
+            # Translucent areas are pale physical membranes bordered by veins.
+            s.fin([(sign*4,8,1.3),(sign*19,20,1.3),(sign*18,6,1.3)],.3,(.81,.89,.85))
+        if k=='earless_moth':s.ell((0,0,0),(4.5,13,3),primary)
+    return s
+
+def bug_details(spec,color,parts):
+    k=spec.key;s=Sculpture(color)
+    if k in ('dragonfly','damselfly'):
+        parts=_transform(parts,angle=math.pi/2,scale=(1,.9,1))
+    if k in ('bee','bumblebee','wasp','hoverfly'):
+        lo,hi=_bounds(parts);body=parts[0][0][0];a=body[:,:3].min(0);b=body[:,:3].max(0);p=(a+b)*.5;rad=(b-a)*.5
+        s.ell((p[0],p[1],p[2]+1),(rad[0]*1.05,rad[1]*1.3,rad[2]*1.05),_hex_rgb(BUG_PALETTES[k][0]))
+        if k in ('bee','bumblebee'):
+            for z in (-1,1):s.ell((0,-8,z*7),(2.3,2.5,2),(.88,.72,.39))
+            for j in range(22):
+                a=j*2.399;s.rod([(p[0]+rad[0]*math.cos(a),p[1]+rad[1]*math.sin(a),rad[2]*.6),(p[0]+rad[0]*math.cos(a)*1.13,p[1]+rad[1]*math.sin(a)*1.2,rad[2]*.75)],.3,CREAM)
+    if k in ('ladybird','scarab','jewel_beetle','weevil','longhorn_beetle','stag_beetle','rhinoceros_beetle'):
+        # Elytra highlights follow their actual two-shell longitudinal division.
+        body_parts=[p for p in parts if np.ptp(p[0][0][:,0])>8 and np.ptp(p[0][0][:,1])>5]
+        if body_parts:
+            v=max(body_parts,key=lambda p:len(p[0][0]))[0][0];lo=v[:,:3].min(0);hi=v[:,:3].max(0);center=(lo+hi)*.5
+            s.rod([(center[0]-(hi[0]-lo[0])*.3,hi[1],center[2]),(center[0]+(hi[0]-lo[0])*.3,hi[1],center[2])],.45,CREAM)
+    return parts+s.parts
+
+BUG_REBUILD={'ant','mantis','grasshopper','cricket','cicada','stick_insect','leaf_insect','earwig','silverfish','water_strider','flea','centipede','millipede','scorpion','spider','tarantula','tick','firefly','orchid_mantis','devils_flower_mantis','mole_cricket','katydid','lubber_grasshopper','velvet_ant','praying_leafhopper','lanternfly','peanut_bug','lacewing','antlion','dobsonfly','mayfly','stonefly','caddisfly','mosquito','horsefly','robber_fly'}
+def arthropod_geometry(spec,color):
+    k=spec.key;s=Sculpture(color);p=BUG_PALETTES[k];primary,light,accent=map(_hex_rgb,p)
+    if k in ('centipede','millipede'):
+        n=24 if k=='millipede' else 16
+        for j in range(n):
+            if k=='millipede':
+                a=j*.25;rr=9+j*.6;x=rr*math.cos(a);y=rr*math.sin(a)*.8
+            else:x=math.sin(j*.25)*9;y=j*3-24
+            s.ell((x,y,0),(3.5,3,3),primary if k=='centipede' else accent)
+            for sign in (-1,1):
+                s.rod([(x+sign*2,y,0),(x+sign*(6 if k=='centipede' else 4),y-2,2),(x+sign*(9 if k=='centipede' else 5),y-4,1)],.55,light)
+        for sign in (-1,1):s.rod([(x+sign*2,y+2,0),(x+sign*7,y+10,0)],.5,accent)
+        s.eye_front(x-1.5,y+2,2.5,.7);s.eye_front(x+1.5,y+2,2.5,.7);return s
+    if k in ('spider','tarantula','tick','scorpion'):
+        s.ell((0,-6,0),(9 if k!='tick' else 13,12 if k!='tick' else 14,7),primary)
+        s.ell((0,10,0),(6,7,5),accent)
+        for sign in (-1,1):
+            for j in range(4):
+                extent=23 if k in ('spider','tarantula') else (15 if k=='scorpion' else 13)
+                pts=[(sign*5,8-j*4,0),(sign*extent,16-j*10,1),(sign*(extent+4),6-j*11,3)]
+                s.rod(pts,1.7 if k=='tarantula' else .9,accent)
+                if k=='tarantula':
+                    for t in range(4):s.rod([(sign*(10+t*3),13-j*8,2),(sign*(11+t*3),16-j*8,3)],.3,light)
+            s.eye_front(sign*2,13,4.7,.9)
+        if k=='spider':
+            for j in range(4):s.ell((0,-10+j*4,6.6),(3-j*.4,1,.5),light)
+        if k=='scorpion':
+            tail=[(0,-14,0),(-10,-19,1),(-19,-8,3),(-18,10,3),(-12,21,2),(-4,23,2),(0,17,3)]
+            for j in range(len(tail)-1):s.rod([tail[j],tail[j+1]],1.9);s.ell(tail[j],(2.5,2.5,2.5),accent)
+            for sign in (-1,1):
+                s.rod([(sign*5,11,0),(sign*14,24,1)],1.7);s.ell((sign*17,27,1),(5,7,2),primary)
+                s.rod([(sign*17,27,1),(sign*21,36,1)],1.2);s.rod([(sign*17,27,1),(sign*12,34,1)],1.1)
+        return s
+    if k in ('mantis','orchid_mantis','devils_flower_mantis'):
+        s.ell((0,-10,0),(5,13,4));s.rod([(0,-5,0),(0,19,0)],2)
+        s.fin([(-7,24,0),(7,24,0),(0,16,0)],2,primary)
+        for sign in (-1,1):
+            s.eye_front(sign*5,23,2,1.2)
+            s.rod([(sign*2,12,0),(sign*13,20,0),(sign*15,8,2),(sign*8,12,3)],1.1,accent)
+            for y in (-14,-4):s.rod([(sign*3,y,0),(sign*17,y-4,0),(sign*20,y+4,2)],.7)
+            s.rod([(sign*3,24,0),(sign*7,35,0)],.35,accent)
+            if k!='mantis':
+                for y in (-12,0,12):s.ell((sign*(7 if y==12 else 12),y,1),(4,6,1),light)
+        if k=='devils_flower_mantis':s.cone((0,24,0),2,8,accent)
+        return s
+    if k in ('grasshopper','cricket','mole_cricket','katydid','lubber_grasshopper','flea'):

```
