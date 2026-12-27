# Full comparison

[Index](README.md) · [Previous](part-045.md) · [Next](part-047.md)

```diff
+            for j in range(11):
+                a=j*2.4;x=sign*(8+3*math.cos(a));y=-5+6*math.sin(a)
+                s.ell((x,y,19),(.38,.4,.25),fold)
+                if j%2==0:s.rod([(x,y,19),(x+sign*4,y-1,22)],.18,ivory)
+        s.rod([(0,-13,20),(0,-5,21),(0,1,20)],.55,fold)
+        for j in range(4):
+            y=-20-j*2.8;s.rod([(-17+j,y,0),(0,y-2,8),(17-j,y,0)],.7,fold)
+    elif k=='dugong':
+        # Clear horizontal sirenian, with a downturned muzzle and crescent flukes.
+        back=_hex_rgb('#368D88');belly=_hex_rgb('#AAC49A')
+        _variable_rod(s,[(-29,-2,0),(-17,0,0),(0,3,0),(16,5,0)],[2.5,6.2,11,8.5],back)
+        s.ell((19,5,0),(11,8,7),back);s.ell((26,0,3),(7,7,5),belly,angle=.40)
+        s.ell((29,-5,5),(5,3,3),_hex_rgb('#7B9C73'));s.eye_side(24,9,5.5,1.15)
+        s.ell((31,-4,7),(1.7,1.0,1),ink)
+        s.ell((4,-2,7),(14,4,2),belly,angle=.12)
+        s.fin([(-29,-1,0),(-43,11,0),(-41,0,1),(-34,-5,0),(-43,-12,0),(-28,-6,0)],1.7,_hex_rgb('#236862'))
+        s.fin([(13,1,5),(3,-13,10),(14,-8,8),(18,1,4)],1.7,_hex_rgb('#235F60'))
+        s.fin([(11,0,-5),(17,-8,-8),(21,-4,-6)],1.4,_hex_rgb('#235F60'))
+        for j in range(4):s.rod([(25,-4-j*.6,7),(34,-7-j,8)],.18,ivory)
+    return s
+
+
+def _variable_rod(s,points,radii,tint=None):
+    # Closed tapered ring loft with interpolated cross sections and finite normals.
+    p=np.asarray(points,float);samples=[];rr=[]
+    for j in range(len(p)-1):
+        for t in np.linspace(0,1,7,endpoint=False):
+            samples.append(p[j]*(1-t)+p[j+1]*t);rr.append(radii[j]*(1-t)+radii[j+1]*t)
+    samples.append(p[-1]);rr.append(radii[-1]);p=np.asarray(samples);verts=[];ix=[];sides=16
+    for j,pt in enumerate(p):
+        tangent=p[min(j+1,len(p)-1)]-p[max(j-1,0)];tangent/=np.linalg.norm(tangent)
+        ref=np.array([0.,0.,1.]) if abs(tangent[2])<.9 else np.array([0.,1.,0.])
+        u=np.cross(tangent,ref);u/=np.linalg.norm(u);v=np.cross(tangent,u)
+        for q in range(sides):
+            aa=2*math.pi*q/sides;n=u*math.cos(aa)+v*math.sin(aa);verts.append((*list(pt+n*rr[j]),*list(n)))
+    for j in range(len(p)-1):
+        for q in range(sides):
+            x=j*sides+q;y=j*sides+(q+1)%sides;ix.extend((x,y,y+sides,x,y+sides,x+sides))
+    for endpoint,normal in ((0,(p[0]-p[1])),(len(p)-1,(p[-1]-p[-2]))):
+        normal=normal/np.linalg.norm(normal);center=len(verts);verts.append((*list(p[endpoint]),*list(normal)))
+        for q in range(sides):ix.extend((center,endpoint*sides+q,endpoint*sides+(q+1)%sides))
+    s.add((np.asarray(verts,dtype='f4'),np.asarray(ix,dtype='u4')),tint)
+
+
+FUNGI_REBUILT_V3={
+ 'chanterelle':'trumpet cap with wavy rim, decurrent blunt ridges and forked stipe',
+ 'puffball':'single pear-shaped warty puffball, torn apical pore and short sterile base',
+ 'earthstar':'thick split star rays around raised spore sac and central pore',
+ 'lions_mane':'pendulous ivory toothed cascade attached to an offset tree stub',
+ 'coral_fungus':'dichotomous many-forked upright coral fruiting body',
+ 'turkey_tail':'overlapping semicircular shelves with concentric fertile bands',
+ 'wood_ear':'folded translucent ear lobes with raised rolled margins',
+ 'reishi':'single kidney-shaped lacquered bracket on lateral stipe, concentric growth zones',
+ 'bird_nest_fungus':'three open splash cups containing individual lentil peridioles',
+ 'cup_fungus':'wide asymmetrical open cup with contrasting inner hymenium',
+ 'cauliflower_fungus':'ribbon-like folded fronds forming a dense cauliflower crown',
+ 'beefsteak_fungus':'tongue-shaped red fleshy bracket with white granular pores below',
+ 'dryads_saddle':'wide scaly saddle cap on dark lateral stalk, ochre mosaic scales',
+ 'chicken_of_woods':'tiered undulating orange shelves with sulphur yellow margins',
+ 'artist_conk':'thick woody hoof bracket with broad white undersurface and brown crust',
+ 'birch_polypore':'smooth pale kidney bracket attached directly to birch stub',
+ 'jelly_tooth':'gelatinous tongue cap with distinct hanging underside teeth',
+ 'hedgehog_mushroom':'irregular cream cap over a stout off-centre stipe with dense teeth',
+ 'split_gill':'small hairy fan cluster with radially split gill blades',
+ 'cordyceps':'orange club stalks emerging from a recognisable segmented insect host',
+ 'slippery_jack':'glossy convex brown cap, yellow pore layer and conspicuous stalk ring',
+ 'porcini':'bulbous reticulated stem beneath a broad chestnut cushion cap',
+ 'birch_bolete':'slender scabrous stem beneath a compact brown dome cap',
+ 'lattice_stinkhorn':'hollow red cage formed by joined polygonal ribs emerging from an egg',
+ 'octopus_stinkhorn':'spread red split arms with dark fertile strips and pale ruptured egg',
+ 'candlesnuff':'forked flattened black stalks tipped with white powder',
+ 'dead_mans_fingers':'thick irregular black club group with pale rounded growing tips',
+}
+_FUNGAL_STRONG={'chanterelle':'D79725','puffball':'D8BF85','earthstar':'9C7649','lions_mane':'E0CA8E','coral_fungus':'D79B43','turkey_tail':'6E453B','wood_ear':'8D493C','reishi':'A03824','bird_nest_fungus':'9D7B42','cup_fungus':'BD5B37','cauliflower_fungus':'D9B966','beefsteak_fungus':'AF293D','dryads_saddle':'AA752D','chicken_of_woods':'E58524','artist_conk':'6C4930','birch_polypore':'C1AC84','jelly_tooth':'AE9C75','hedgehog_mushroom':'DBB967','split_gill':'B99572','cordyceps':'DB7323','slippery_jack':'975422','porcini':'875033','birch_bolete':'906036','lattice_stinkhorn':'CE3545','octopus_stinkhorn':'CE4142','candlesnuff':'303C45','dead_mans_fingers':'344552'}
+for _k,_v in _FUNGAL_STRONG.items():COLORS[_k]='#'+_v
+
+def _cup(s,center,r,h,tint,inside):
+    profile=[(.1,0),(r*.55,h*.04),(r*.9,h*.45),(r,h),(r*.86,h*.96),(r*.73,h*.46),(r*.34,h*.25),(.1,h*.24)]
+    s.add(_transformed(lathe(profile,36),center),tint)
+    # Inner fertile disk is recessed far below the open rim.
+    s.ell((center[0],center[1]+h*.25,center[2]),(r*.60,.7,r*.60),inside)
+
+def _growth_ring(s,center,r,yr,tint,width=.65,arc=2*math.pi):
+    pts=[(center[0]+math.cos(a)*r,center[1]+math.sin(a)*yr,center[2]) for a in np.linspace(0,arc,50)]
+    s.rod(pts,width,tint)
+
+def fungal_composition(spec,color):
+    k=spec.key;s=Sculpture(color);iv=_hex_rgb('#E8D4A0');deep=_hex_rgb('#493B2A');gold=_hex_rgb('#EAB936')
+    if k=='chanterelle':
+        s.rod([(-3,-27,0),(-2,-12,0),(2,0,0)],4.3,gold)
+        # A rippled, trumpet-shaped annulus; continuous angular sectors.
+        n=36
+        for j in range(n):
+            a=2*math.pi*j/n;b=2*math.pi*(j+1)/n
+            r1=22+2*math.sin(a*7);r2=22+2*math.sin(b*7)
+            s.fin([(math.cos(a)*5,0,math.sin(a)*5),(math.cos(a)*r1,13+math.sin(a*7)*2,math.sin(a)*r1),(math.cos(b)*r2,13+math.sin(b*7)*2,math.sin(b)*r2),(math.cos(b)*5,0,math.sin(b)*5)],.9,color)
+            if j%2==0:s.rod([(-2,-14,0),(math.cos(a)*7,-1,math.sin(a)*7),(math.cos(a)*r1,11,math.sin(a)*r1)],.6,gold)
+    elif k=='puffball':
+        s.ell((0,-15,0),(11,13,10),_hex_rgb('#A89265'));s.ell((0,5,0),(22,23,19),color)
+        for j in range(100):
+            z=1-2*(j+.5)/100;a=j*2.399;r=math.sqrt(1-z*z);x=r*math.cos(a);y=z;zz=r*math.sin(a)
+            s.cone((x*21,5+y*22,zz*18),.8,1.8,iv,sides=5)
+        s.ell((0,27,1),(5.5,1.3,5.5),deep);s.ell((0,27.7,1),(3.2,.6,3.2),_hex_rgb('#272D25'))
+    elif k=='earthstar':
+        for j in range(7):
+            a=j*2*math.pi/7;rad=np.array([math.cos(a),0,math.sin(a)]);side=np.array([-math.sin(a),0,math.cos(a)])
+            p0=rad*8;p1=rad*19+side*7;p1[1]=-3;p2=rad*31;p2[1]=-13;p3=rad*19-side*7;p3[1]=-3
+            s.fin([p0,p1,p2,p3],1.9,color)
+        s.ell((0,4,0),(15,15,15),iv);s.cone((0,16,0),4,5,deep);s.ell((0,21,0),(2,.8,2),deep)
+    elif k=='lions_mane':
+        s.ell((-11,4,-7),(9,23,7),deep)
+        for row in range(5):
+            for j in range(9-row//2):
+                x=-15+j*4+row;y=18-row*7;z=7+math.sin(j*1.3)*5
+                s.ell((x,y,z),(5,5,5),iv)
+                _variable_rod(s,[(x,y,z),(x+1,y-7,z+2),(x+.5,y-15-row,z+1)],[2.4,1.9,.2],iv)
+    elif k=='coral_fungus':
+        def branch(x,y,z,dx,dy,dz,r,depth):
+            end=(x+dx,y+dy,z+dz);s.rod([(x,y,z),end],r,color)
+            if depth:
+                for sign in (-1,1):branch(*end,dx*.35+sign*4,dy*.67,dz*.5+sign*2,r*.65,depth-1)
+            else:s.ell(end,(r*1.3,2.5,r*1.3),gold)
+        for j in range(4):branch(-8+j*5,-24,0,(j-1.5)*3,19,j%2*4-2,2.8,3)
+    elif k in ('turkey_tail','chicken_of_woods','split_gill'):
+        s.rod([(-12,-24,-6),(-9,22,-6)],5,deep)
+        for row in range(5 if k!='split_gill' else 7):
+            x=(-1 if row%2 else 1)*(5+row*1.7);y=-17+row*8;radius=17-row*.7
+            tip=color if k!='chicken_of_woods' else gold
+            for j in range(16):
+                a=-.9+j*1.8/15;b=a+1.8/15
+                p=(x,y,-3);q=(x+math.cos(a)*radius,y+math.sin(a)*radius*.4,8+math.sin(a)*3);t=(x+math.cos(b)*radius,y+math.sin(b)*radius*.4,8+math.sin(b)*3)
+                s.fin([p,q,t],1.5,color)
+                if k=='split_gill':s.rod([p,q],.45,iv)
+            for rr in (radius*.5,radius*.72,radius*.93):
+                pts=[(x+math.cos(a)*rr,y+math.sin(a)*rr*.4,8+math.sin(a)*3) for a in np.linspace(-.9,.9,25)]
+                s.rod(pts,.8,tip if rr>radius*.8 else (iv if k=='turkey_tail' else _hex_rgb('#B45C25')))
+    elif k=='wood_ear':
+        for j,(x,y,z,ang) in enumerate([(-12,0,0,-.3),(9,6,-3,.4),(1,-14,5,.1)]):
+            s.ell((x,y,z),(13,18,3.4),color,angle=ang)
+            s.ell((x+2,y+2,z+3),(8,12,1),_hex_rgb('#5C2B2C'),angle=ang)
+            pts=[(x+math.cos(a)*12,y+math.sin(a)*17,z+3.5) for a in np.linspace(-1.2,4.6,36)]
+            s.rod(pts,1.8,_hex_rgb('#B87556'));s.rod([(x,y-12,z),(x+3,y,z+4),(x+7,y+10,z+3)],1.4,color)
+    elif k in ('reishi','dryads_saddle','artist_conk','birch_polypore','beefsteak_fungus'):
+        if k=='reishi':
+            s.rod([(-16,-29,0),(-13,-12,0),(-9,1,0)],3.5,_hex_rgb('#6E2F21'))
+            s.ell((3,10,0),(26,8,17),color,angle=.08)
+            for rr in (10,16,22):_growth_ring(s,(3,10,15),rr,rr*.25,gold if rr==22 else _hex_rgb('#CC7230'),.85)
+        elif k=='dryads_saddle':
+            s.rod([(-13,-25,-2),(-10,0,0)],5,deep);s.ell((4,8,0),(28,7,21),gold)
+            for j in range(50):
+                a=j*2.399;rr=4+20*math.sqrt((j+.5)/50);x=4+math.cos(a)*rr;z=math.sin(a)*rr*.7
+                s.ell((x,13,z),(2.3,.7,1.6),color,angle=a)
+        else:
+            s.rod([(-22,-25,-7),(-22,24,-7)],6,deep)
+            size=(27,8,18) if k=='beefsteak_fungus' else (24,13,19)
+            s.ell((1,3,0),size,color)
+            s.ell((3,-3,3),(size[0]*.86,3,size[2]*.86),iv)
+            if k=='beefsteak_fungus':
+                for j in range(65):
+                    a=j*2.399;rr=math.sqrt((j+.5)/65);s.ell((3+math.cos(a)*22*rr,-5,3+math.sin(a)*14*rr),(.4,.6,.4),_hex_rgb('#F0C5A4'))
+            if k=='artist_conk':
+                for j in range(5):s.rod([(-18+j*2,8+j*.7,10),(0,13+j*.8,16),(20-j,8+j*.7,10)],.8,_hex_rgb('#8D683C'))
+    elif k=='bird_nest_fungus':
+        for x,y,z,r in [(-15,-15,0,12),(13,-10,-5,14),(1,5,-7,11)]:
+            _cup(s,(x,y,z),r,17,color,deep)
+            for j in range(5):
+                a=j*2.4;s.ell((x+math.cos(a)*r*.35,y+7,z+math.sin(a)*r*.35),(3.2,1.3,2.7),iv)
+    elif k=='cup_fungus':
+        _cup(s,(0,-18,0),27,31,color,_hex_rgb('#723D28'))
+        pts=[(math.cos(a)*(27+2*math.sin(a*5)),13+2*math.sin(a*3),math.sin(a)*27) for a in np.linspace(0,2*math.pi,55)]
+        s.rod(pts,1.2,_hex_rgb('#D78850'))
+    elif k=='cauliflower_fungus':
+        s.ell((0,-20,0),(9,8,8),deep)
+        for j in range(32):
+            a=j*2.399;rr=5+18*math.sqrt((j+.5)/32);x=math.cos(a)*rr;z=math.sin(a)*rr;y=-7+(1-rr/26)*20
+            pts=[]
+            for t in np.linspace(0,1,10):pts.append((x+math.sin(t*9+j)*3,y+t*10,z+math.cos(t*7+j)*2))
+            s.rod(pts,2.3,iv if j%3 else color)
+    elif k in ('jelly_tooth','hedgehog_mushroom','slippery_jack','porcini','birch_bolete'):
+        size={'jelly_tooth':(19,5,13),'hedgehog_mushroom':(25,6,20),'slippery_jack':(25,9,21),'porcini':(28,11,24),'birch_bolete':(21,10,19)}[k]
+        stalk=9 if k=='porcini' else 4 if k=='birch_bolete' else 5
+        s.ell((-3,-10,0),(stalk,20,stalk),iv);s.ell((0,12,0),size,color)
+        if k in ('jelly_tooth','hedgehog_mushroom'):
+            for j in range(90):
+                a=j*2.399;rr=math.sqrt((j+.5)/90);x=math.cos(a)*size[0]*rr*.9;z=math.sin(a)*size[2]*rr*.9
+                _variable_rod(s,[(x,8,z),(x,4,z),(x,0-j%3,z)],[.7,.6,.05],iv)
+        elif k=='slippery_jack':
+            s.ell((0,7,0),(22,1.8,18),gold);s.ell((-3,-4,0),(9,1.5,9),iv)
+            s.ell((-7,18,8),(7,1.2,3.5),_hex_rgb('#C1873A'))
+        elif k=='porcini':
+            for j in range(7):
+                y=-25+j*4
+                for sign in (-1,1):s.rod([(-3+sign*7,y,3),(-3,y+3,8),(-3-sign*7,y+6,3)],.35,_hex_rgb('#A58C58'))
+        else:
+            for j in range(40):
+                a=j*2.399;s.ell((-3+math.cos(a)*4,-26+j*.8,math.sin(a)*4),(.5,.8,.5),deep)
+    elif k=='cordyceps':
+        for j in range(8):s.ell((-18+j*5,-18,0),(3.2,4,4),_hex_rgb('#765038'))
+        for j in range(6):
+            x=-13+j*5;y=12+j%3*7;s.rod([(x,-16,0),(x-2,-1,0),(x+1,y,0)],1.5,color);s.ell((x+1,y,0),(2.8,8,2.5),gold)
+        for sign in (-1,1):
+            for j in range(5):s.rod([(-10+j*5,-19,sign*3),(-13+j*5,-25,sign*7)],.6,deep)
+    elif k=='lattice_stinkhorn':
+        s.ell((0,-24,0),(13,7,12),iv)
+        # Latitude rings with interleaved diagonal meridians leave genuine open holes.
+        for y,rr in [(-16,16),(0,23),(16,17)]:
+            pts=[(math.cos(a)*rr,y,math.sin(a)*rr) for a in np.linspace(0,2*math.pi,49)];s.rod(pts,2.8,color)
+        for j in range(8):
+            a=j*math.pi/4;pts=[]
+            for t in np.linspace(0,1,20):
+                rr=24*math.sin(math.pi*t)*.9;aa=a+math.sin(t*math.pi*2)*.17;pts.append((math.cos(aa)*rr,-24+t*49,math.sin(aa)*rr))
+            s.rod(pts,2.6,color)
+    elif k=='octopus_stinkhorn':
+        s.ell((0,-20,0),(12,10,11),iv)
+        for j in range(6):
+            a=j*math.pi/3;pts=[(0,-15,0),(math.cos(a)*8,0,math.sin(a)*8),(math.cos(a)*25,12,math.sin(a)*25),(math.cos(a)*31,5,math.sin(a)*31)]
+            _variable_rod(s,pts,[4,3.8,2.5,.3],color)
+            s.rod([(p[0],p[1]+1,p[2]+2) for p in pts[1:]],1.1,_hex_rgb('#413F2B'))
+    elif k in ('candlesnuff','dead_mans_fingers'):
+        for j,(x,y,z) in enumerate([(-17,1,0),(-8,13,-3),(3,19,0),(15,8,-4),(5,-1,7)]):
+            r=2.3 if k=='candlesnuff' else 5
+            pts=[(x*.4,-26,z),(x,-9,z),(x,y,z)];_variable_rod(s,pts,[r*1.1,r,r*.8],color)
+            if k=='candlesnuff':
+                for sign in (-1,1):s.rod([(x,y-7,z),(x+sign*5,y+1,z),(x+sign*6,y+8,z)],1.5,iv)
+            else:s.ell((x,y,z),(r*.85,5,r*.85),_hex_rgb('#9DADA5'))
+    return s
+
+
+# Explicit per-object scientific illustration palettes. Channels are real material
+# roles at construction time, never arbitrary spatial patches on a common mesh.
+B03_ART={}
+_B03_LAND=[
+ ('B76C35','E2AF58','176CA3'),('9E4B38','C58B45','196E91'),('815B54','A3AD52','308A8D'),
+ ('666D79','A6AD65','367C9F'),('C06437','784B39','157789'),('B66C39','E3A658','3B8D85'),
+ ('8B5742','C49B60','468A77'),('AD4E32','DD9847','187AAB'),('A66B52','DBC065','477D79'),
+ ('708D4E','AFB16F','236C89'),('6F9149','AB7B45','1C82A5'),('AA8A42','687D49','3E7EA4'),
+ ('C68B45','E9BC6C','287E9A'),('6A9C45','B8A14F','187DB0'),('698747','C8A45D','157CA8'),
+ ('6B9C55','D6B766','206CA4'),('AA9B61','E1C88B','167DAA'),('5E7752','B2AB70','238FB9'),
+ ('7F8F52','B0A276','25799F'),('729844','DCBA6C','1575A4'),('8B9753','C2AF78','3F8D9B'),
+ ('AD975A','81834A','31768E'),('7B7666','A69D80','2F86A0'),('627B6F','ACC5B4','3184A0'),
+ ('667C8F','B8C8BE','397B9C'),('728679','CAD2BF','287FAD'),('497668','9BBAA4','146193'),
+ ('C8AA61','758D46','187EB0'),('DBBA69','A8924A','237F9E'),('8AAB53','D2BA71','167F99'),
+ ('C2A967','688A48','226DA5')]
+_B03_GEO=[
+ ('323F49','BE4A21','F29426'),('4B4652','C74D26','F6B83B'),('5D3735','B44729','E88825'),
+ ('596954','A18A51','238CAC'),('90764D','BFA95C','376CA6'),('57524D','8C7544','228D99'),
+ ('494257','87584B','D26537'),('6D3632','BD4C24','ED8C24'),('393A44','C33D22','F49B25'),
+ ('3F3E48','DD4921','F6B32B'),('393A45','CD341E','F49A21'),('344A4B','1E8D9F','BD6E34'),
+ ('41484D','248E9A','E78225'),('4A4142','965431','DF6B2C'),('484249','86604A','BA6035'),
+ ('275A63','4D8590','A59155'),('3C5863','718D86','C7AD61'),('574D67','8C6F6D','B59B58'),
+ ('8B6843','4D5263','C7A962'),('A2784E','384E64','D9B269'),('9B7651','5A566E','CC995A'),
+ ('806C5D','5B4A62','B68A63'),('6D4139','A26037','E59642'),('635047','A38761','C2A96F'),
+ ('9D7051','C29866','603D43'),('6E5448','AD8555','383D49'),('4D5F57','93B49D','D5BD72'),
+ ('547464','2795B8','BBD9CC'),('A07D43','1A9DA7','D3AF4F'),('7F6753','AC9572','D6B985'),
+ ('B8914B','2B9E9E','E7C171')]
+_B03_ASTRO=[
+ ('316CB8','BD53AE','F4BD5B'),('9257B5','3C98C0','F2B249'),('BD773E','DBAD63','F4CE84'),
+ ('4D79AC','BE8A49','F0C66A'),('248FA8','C2468E','F4BF58'),('2D91AE','BB4B87','EDC569'),
+ ('8D56B1','297DB3','F1B56B'),('4375B4','BE7C42','EDC984'),('286DB1','C25943','B7D7E2'),
+ ('277BB5','D95B35','F4CA6A'),('CE643D','2C87B7','F3BC59'),('87532F','C6853C','F0C15A'),
+ ('192631','CC4D25','F1A92C'),('2789B2','C34458','E7A33F'),('3474B6','B84488','E6B34D'),
+ ('2996B2','AF4DA4','E7B94F'),('612D46','AF3E67','E78553'),('576C35','2B8D9F','DBAC45'),
+ ('B84585','2868AB','E9B95D'),('2392B2','9D7446','C7E2D7'),('7C6554','A18763','C7AD7B'),
+ ('C69B4D','886540','E0BA74'),('6E7C88','A7AD91','324C62'),('BD3D1E','E97221','F4BA35'),
+ ('D99527','5C362C','ECBA46'),('D57B24','E4A836','F2D476'),('4051A4','934CA1','D3A05B'),
+ ('2D77B5','AF7450','E4BE72'),('7350AE','286CA7','D8BB72'),('277AA1','B85A49','E8BA61'),
+ ('BC5088','5578C3','F0C278')]
+_B03_MICRO=[
+ ('29A29A','AD3D75','EBC25A'),('249AB6','C75A8D','D8B54B'),('3384BB','D36B44','E4BE54'),
+ ('9755B3','2DA7B1','F0BC5D'),('A5A13E','B84E62','3A92B0'),('2B9B8D','A24AA2','E7B14C'),
+ ('B45A7F','337EB5','E8BB64'),('5851B1','31A6B3','E6A64B'),('C6962D','9255AD','45A7AD'),
+ ('2695AE','C9A44D','6249A0'),('C6A354','407B9C','D47753'),('40A377','C4683F','8A53B4'),
+ ('3197A2','B3447F','E0BE43'),('9D56B5','35A29C','DEAE3A'),('C66B3B','5350A3','DBC44D'),
+ ('A59D35','B44672','309AA6'),('327EBB','D48A38','9656AC'),('A99F35','405AA9','C45B50'),
+ ('8754B5','DB9F3A','2C919E'),('AA4F91','D8A43B','3C9DA9'),('BD6544','4F65B5','D6B64A'),
+ ('367BA9','D29D3D','AD4669'),('AC6540','3A91A0','C493B5'),('2BA193','CB7B3D','7154AB'),
+ ('D2A139','9063B5','418CB0'),('8755B5','C79B3D','2B8C9E'),('D37A38','AE4484','41949A'),
+ ('2E91AD','CAAA42','9F4B8A'),('43A783','AC4E9E','D0A540'),('8F55AF','D1A344','3A9C9F'),
+ ('B43E59','E0A43D','469598')]
+for _table,_pal in ((C.LANDFORMS,_B03_LAND),(C.VOLCANIC,_B03_GEO),(C.ASTRONOMY,_B03_ASTRO),(C.MICROSCOPY,_B03_MICRO)):
+    assert len(_table)==len(_pal)==31
+    for _row,_colors in zip(_table,_pal):B03_ART[_row[0]]=tuple('#'+v for v in _colors);COLORS[_row[0]]=B03_ART[_row[0]][0]
+B03_FORM={k:('authored '+C.RECIPES[k][1][2]+' structure; '+('oblique raised terrain view with water, soil and exposed rock materials' if k.startswith('land_') else 'dark igneous substrate, actual lava/water/intrusion/steam materials and oblique surface view' if k.startswith('geo_') else 'separate nebular gas, dust and stellar populations with object-specific colours and structure' if k.startswith('astro_') else 'separate cytoplasm/capsid, nucleus/genome and cilia/spikes/appendages with explanatory contrasting colours')) for k in B03_ART}
+
+def _b03_tilt(parts,angle):
+    c=math.cos(angle);ss=math.sin(angle);mat=np.array([[1,0,0],[0,c,-ss],[0,ss,c]])
+    out=[]
+    for (v,ix),t,m,rr in parts:
+        v=v.copy();v[:,:3]=v[:,:3]@mat.T;v[:,3:]=v[:,3:]@mat.T;out.append(((v,ix.copy()),t,m,rr))
+    return out
+
+class _B03Sculpt(Sculpture):
+    def __init__(self,color,key):
+        super().__init__(color);self.key=key
+        self.body,self.secondary,self.accent=tuple(_hex_rgb(x) for x in B03_ART[key])
+    def add(self,mesh,tint=None,metal=0.,rough=.70):
+        super().add(mesh,self.body if tint is None else tint,metal,rough)
+
+def b03_direction(spec,color):
+    family,row=C.RECIPES[spec.key];s=_B03Sculpt(color,spec.key)
+    {'landforms':_b03_landform,'volcanic':_b03_volcanic,'astronomy':_b03_astronomy,'microscopy':_b03_microbe}[family](s,row)
+    b03_anatomical_details(s,family,row)
+    parts=s.parts
+    if family=='landforms':parts=_b03_tilt(parts,1.02 if row[2] in ('fan','delta','meander','oxbow','braid','rapids','pointbar','esker','moraine','tombolo','spit','lagoon','barrier','sinkhole') else .58)
+    elif family=='volcanic':parts=_b03_tilt(parts,.83 if row[2] in ('shield','maar','tuff','caldera','spatter','lake','fissure','rope','aa','pillow','lapilli','spring','mud','terrace','skylight') else .35)
+    elif row[2] in ('impact','sunspot'):parts=_b03_tilt(parts,.90)
+    return parts
+
+def _b03_ring(s,center,rx,ry,r=.7,plane='xy',tint=None):
+    tint=s.accent if tint is None else tint
+    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
+    pts=[]
+    for a in np.linspace(0,math.tau,49):
+        p=(rx*math.cos(a),ry*math.sin(a),0) if plane=='xy' else (rx*math.cos(a),0,ry*math.sin(a))
+        pts.append(tuple(np.asarray(center)+p))
+    s.rod(pts,r,tint)
+
+def _b03_terrain(s,fn,extent=28,depth=4,tint=None):
+    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
+    """Closed height field with area-weighted nonzero vertex normals."""
+    n=32;vs=[];ix=[]
+    for j in range(n+1):
+        z=(j/n*2-1)*extent
+        for i in range(n+1):
+            x=(i/n*2-1)*extent;vs.append((x,float(fn(x,z)),z))
+    for j in range(n):
+        for i in range(n):
+            a=j*(n+1)+i;ix.extend((a,a+n+1,a+1,a+1,a+n+1,a+n+2))
+    boundary=list(range(n+1))+[j*(n+1)+n for j in range(1,n+1)]+[n*(n+1)+i for i in range(n-1,-1,-1)]+[j*(n+1) for j in range(n-1,0,-1)]
+    bottom=min(p[1] for p in vs)-depth;center=len(vs);vs.append((0,bottom,0))
+    for b in range(len(boundary)):
+        a=boundary[b];c=boundary[(b+1)%len(boundary)];ia=len(vs);vs.extend(((vs[a][0],bottom,vs[a][2]),(vs[c][0],bottom,vs[c][2])))
+        ix.extend((a,c,ia,ia,c,ia+1,center,ia+1,ia))
+    p=np.asarray(vs,float);idx=np.asarray(ix,'u4').reshape(-1,3)
+    normals=np.zeros_like(p);face=np.cross(p[idx[:,1]]-p[idx[:,0]],p[idx[:,2]]-p[idx[:,0]])
+    for j in range(3):np.add.at(normals,idx[:,j],face)
+    lengths=np.linalg.norm(normals,axis=1);normals[lengths<1e-8]=(0,-1,0)
+    normals/=np.linalg.norm(normals,axis=1)[:,None]
+    s.add((np.concatenate((p,normals),axis=1).astype('f4'),idx.reshape(-1)),tint)
+
+def _b03_channel(s,pts,width=2,tint=None):
+    tint=s.accent if tint is None else tint
+    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
+    s.rod(pts,width,tint)
+
+def _b03_landform(s,r):
+    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
+    f=r[2]
+    if f in ('mesa','butte','inselberg','badlands','karst','sinkhole','cuesta','canyon','cirque','arete','hanging','fjord'):
+        def height(x,z):
+            q=math.hypot(x,z)
+            if f=='mesa':return 2+20/(1+math.exp(min(50,(max(abs(x)*.8,abs(z))-16)*1.3)))
+            if f=='butte':return 2+28/(1+math.exp(min(50,(q-9)*1.5)))
+            if f=='inselberg':return 3+25*math.exp(-((x/11)**2+(z/15)**2))
+            if f=='badlands':return 4+16*(abs(math.sin(x*.19)*math.cos(z*.17))**.7)*(1-.35*abs(z)/28)
+            if f=='karst':return 2+sum(27*math.exp(-(((x-a)/4)**6+((z-b)/5)**6)) for a,b in ((-15,-8),(0,7),(14,-3),(-8,17)))
+            if f=='sinkhole':return 19-17*math.exp(-(q/12)**6)
+            if f=='cuesta':return 3+max(0,22*(1-(x+25)/48))*(1/(1+math.exp(min(50,-(x+17)*2))))
+            if f=='canyon':return 23-21*math.exp(-((x-5*math.sin(z*.1))/5)**6)
+            if f=='cirque':return 3+24*math.exp(-((q-16)/5)**2)*(1/(1+math.exp(-z*.4)))
+            if f=='arete':return 3+26*math.exp(-(x/3.5)**2)*(1-.3*(abs(z)/28))
+            if f=='hanging':return 4+20/(1+math.exp(min(50,-x))) - 9*math.exp(-((z-4)/5)**2)*(1/(1+math.exp(min(50,-x))))
+            return 3+25*(1-math.exp(-(x/8)**4))*(1-.2*abs(z)/28)
+        _b03_terrain(s,height)
+        if f in ('canyon','fjord'):_b03_channel(s,[(5*math.sin(z*.1) if f=='canyon' else 0,3,z) for z in range(-27,28)],2.3 if f=='canyon' else 5)
+        if f=='hanging':_b03_channel(s,[(24,15,4),(6,15,4),(0,15,4),(-1,4,4),(-15,4,4)],1.1)
+        return
+    if f in ('tor','hoodoo','balanced','arch'):
+        _b03_terrain(s,lambda x,z:1+.5*math.sin(x*.2)*math.cos(z*.2))
+        if f=='tor':
+            for j in range(5):
+                for i in range(2 if j<3 else 1):s.add(_transformed(box((14-j,5,10),1.3,4),((i-.5)*11,5+j*5,0),angle=j*.15))
+        if f=='hoodoo':
+            for x,h in ((-14,20),(0,30),(14,24)):
+                s.cone((x,2,0),5,h);s.ell((x,h+2,0),(8,2.5,5),rock)
+        if f=='balanced':s.rod([(0,2,0),(0,20,0)],3);s.ell((2,25,0),(15,8,8),rock)
+        if f=='arch':
+            pts=[(20*math.cos(t),3+27*math.sin(t),0) for t in np.linspace(0,math.pi,30)]
+            s.rod(pts,5,rock)
+        return
+    _b03_terrain(s,lambda x,z:1+(.1*z if f in ('fan','delta') else 0))
+    if f in ('fan','delta'):
+        if f=='fan':
+            for i in range(17):
+                a=-1+i/8;pts=[(math.sin(a)*j,4-j*.06,20-j*math.cos(a)) for j in range(1,40)]
+                s.rod(pts,1.2,s.secondary)
+        else:
+            _b03_channel(s,[(0,3,28),(0,3,8)],2)
+            for i in range(7):_b03_channel(s,[(0,3,8),((i-3)*3,3,-4),((i-3)*8,3,-26)],1.2)
+        return
+    if f in ('meander','pointbar','oxbow','braid','rapids','waterfall'):
+        if f=='braid':
+            for j in range(4):_b03_channel(s,[(math.sin(z*.15+j)*8+(j-1.5)*6,3,z) for z in range(-27,28)],1.2)
+        elif f=='waterfall':
+            s.add(_transformed(box((38,20,18),1,3),(0,11,12)),rock)
+            for x in range(-12,13,3):_b03_channel(s,[(x,22,20),(x,22,3),(x,4,0),(x,3,-12)],1.4)
+        elif f=='oxbow':
+            pts=[(17*math.cos(a),3,14*math.sin(a)) for a in np.linspace(-.8,4.0,45)];_b03_channel(s,pts,2)
+            _b03_channel(s,[(-24,3,-22),(0,3,-23),(24,3,-22)],1.5)
+        else:
+            pts=[(math.sin(z*.14)*12,3,z) for z in range(-27,28)];_b03_channel(s,pts,2.3)
+            if f=='pointbar':s.ell((8,3.2,9),(8,.7,9),s.secondary)
+            if f=='rapids':
+                for i in range(13):s.ell((math.sin(i)*9,5,(i-6)*4),(2,2,2),rock)
+        return
+    if f in ('drumlin','esker','moraine'):
+        if f=='drumlin':
+            for z in (-12,0,12):s.ell((0,4,z),(23,7,4),angle=.15)
+        elif f=='esker':s.rod([(math.sin(z*.14)*10,4,z) for z in range(-27,28)],3.2)
+        else:
+            for i in range(30):
+                a=-1.4+i*2.8/29;s.ell((22*math.sin(a),4,22*math.cos(a)-7),(2+i%3,2+i%4,3),rock)
+        return
+    if f in ('tombolo','spit','lagoon','barrier'):
+        s.ell((0,1,0),(30,1,30),water)
+        if f=='tombolo':
+            s.ell((-20,5,0),(10,7,12));s.ell((22,5,0),(7,8,9));s.rod([(-17,3,0),(0,3,0),(21,3,0)],2.2)
+        elif f=='spit':s.rod([(-25,4,-17),(-9,4,-12),(12,4,-10),(21,4,-4),(18,4,4)],2.2)
+        elif f=='lagoon':
+            _b03_ring(s,(0,3,0),22,18,2.4,'xz');s.ell((0,3,0),(16,.6,12),water)
+        else:
+            s.ell((-24,4,0),(5,4,28));s.rod([(8,3,-24),(12,4,-10),(10,4,8),(7,3,24)],2.2)
+
+def _b03_volcanic(s,r):
+    water=_hex_rgb(B03_WATER.get(s.key,B03_ART[s.key][2]));rock=s.body;lava=s.accent;light=s.accent
+    f=r[2]
+    if f in ('shield','strato','cinder','maar','tuff','caldera','dome','spatter','lake'):
+        heights={'shield':10,'strato':30,'cinder':19,'maar':4,'tuff':7,'caldera':16,'dome':22,'spatter':15,'lake':10}
+        h=heights[f]
+        def height(x,z):
+            q=math.hypot(x,z)
+            if f=='dome':return 2+math.sqrt(max(0,1-(q/16)**2))*h
+            radius=23 if f in ('maar','caldera','lake') else (17 if f=='tuff' else 25)
+            profile=h*max(0,1-q/radius)**(.65 if f=='shield' else 1.1)
+            hole=17*math.exp(-(q/13)**6) if f=='caldera' else h*.7*math.exp(-(q/(12 if f in ('maar','lake','tuff') else 4))**4)
+            return 3+profile-hole
+        _b03_terrain(s,height)
+        if f in ('maar','lake'):s.ell((0,0,0),(12,.7,12),water if f=='maar' else lava)
+        if f=='strato':
+            for j in range(4):_b03_ring(s,(0,5+j*4,0),21-j*4,21-j*4,.6,'xz',rock)
+        if f=='spatter':
+            for i in range(18):s.ell((math.cos(i*2.4)*6,7+i%6,math.sin(i*2.4)*6),(3,2,3))
+        return
+    if f in ('fissure','fountain','fumarole','geyser','spring','mud','terrace'):
+        _b03_terrain(s,lambda x,z:2+.7*math.sin(x*.15)*math.cos(z*.2))
+        if f=='fissure':
+            s.rod([(-24,4,-14),(-9,4,-6),(3,4,1),(24,4,14)],1.8,lava)
+            for x in range(-20,21,8):s.rod([(x,4,x*.6),(x,16+(x%7),x*.6)],1,lava)
+        elif f in ('fountain','geyser','fumarole'):
+            tint=lava if f=='fountain' else s.accent
+            _b03_ring(s,(0,3,0),5,5,1,'xz',rock)
+            for i in range(11):
+                a=i*2.4;h=22+i%4*3
+                pts=[(0,4,0),(math.cos(a)*3,h,math.sin(a)*3),(math.cos(a)*12,8,math.sin(a)*12)] if f!='fumarole' else [(0,4,0),(math.sin(i)*3,14,0),(math.sin(i+1)*6,25,i%3)]
+                s.rod(pts,.9 if f=='fumarole' else .65,tint)
+        elif f in ('spring','mud'):
+            _b03_ring(s,(0,3,0),20,15,2,'xz');s.ell((0,3,0),(18,.7,13),water if f=='spring' else s.secondary)
+            if f=='mud':
+                for x,z in ((-8,-3),(4,5),(9,-6)):s.ell((x,5,z),(3,3,3));_b03_ring(s,(x,4,z),5,5,.4,'xz')
+        else:
+            for j in range(7):
+                s.ell((j*3-8,3+j*3,0),(24-j*2,2,18-j*1.3));s.ell((j*3-8,5+j*3,0),(22-j*2,.5,16-j*1.3),water)
+        return
+    if f in ('tube','skylight'):
+        for j in range(10):
+            y=0 if f=='tube' else -6
+            pts=[(14*math.cos(a),y+14*math.sin(a),j*4-18) for a in np.linspace(0,math.pi,25)]
+            if f=='skylight' and 3<=j<=5:continue
+            s.rod(pts,2.5)
+        s.add(_transformed(box((30,3,42),1,3),(0,-2 if f=='tube' else -8,0)))
+        return
+    if f in ('rope','aa','pillow','columns','neck','bomb','lapilli','ignimbrite','breccia'):
+        if f=='bomb':
+            s.ell((0,0,0),(22,9,12),angle=.4)
+            for i in range(9):s.rod([(-18+i*4,5,-7),(-15+i*4,8,0),(-18+i*4,5,7)],.5,rock)
+            return
+        _b03_terrain(s,lambda x,z:1)
+        if f=='rope':
+            for j in range(12):s.rod([(x,4+math.sin(x*.13+j)*.7,j*4-22+math.sin(x*.1)*3) for x in range(-25,26,2)],1.4)
+        elif f in ('aa','breccia','lapilli'):
+            for i in range(65):
+                a=i*2.399;rr=25*math.sqrt((i+.5)/65);q=1.5 if f=='lapilli' else 2+i%4
+                s.cone((rr*math.cos(a),2,rr*math.sin(a)),q,q*2,rock,sides=5,angle=i*.5)
+        elif f=='pillow':
+            for j in range(4):
+                for i in range(5):s.ell(((i-2)*10+(j%2)*4,4+j*3,(j-1.5)*10),(7,4,5))
+        elif f in ('columns','neck'):
+            for i in range(19):
+                a=i*2.4;rr=4*math.sqrt(i);h=(23+i%6) if f=='columns' else (34-rr)
+                s.add(_transformed(lathe([(0,0),(3,0),(3,h),(0,h)],6,False),(rr*math.cos(a),2,rr*math.sin(a))))
+        else:
+            for j in range(5):
+                s.add(_transformed(box((48,3,30),.4,2),(0,4+j*3,0)))
+                for i in range(12):s.ell(((i%6-2.5)*7,5+j*3,(i//6-.5)*12),(3,.7,1),rock)
+        return
+    if f in ('dike','sill','laccolith','batholith'):
+        # Geological cutaways show the intrusive body and surrounding beds.
+        for j in range(5):s.add(_transformed(box((48,2,25),.3,2),(0,j*5,0)),s.secondary if j%2 else s.accent)
+        if f=='dike':s.add(_transformed(box((5,36,30),.5,2),(0,14,0),angle=-.3),rock)
+        elif f=='sill':s.add(_transformed(box((52,4,30),.5,2),(0,12,0)),rock)
+        elif f=='laccolith':s.ell((0,13,0),(20,8,16),rock);s.rod([(0,-6,0),(0,12,0)],2.5,rock)
+        else:
+            for x,y,z,rx,ry,rz in ((-9,7,0,17,17,15),(10,9,0,15,20,13),(2,-7,0,20,13,16)):s.ell((x,y,z),(rx,ry,rz),rock)
+
+def _b03_star(s,p,r=1,tint=None):s.ell(p,(r,r,r),s.accent if tint is None else tint)
+
+def _b03_spiral(s,center=(0,0,0),arms=2,size=24,bar=False):
+    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
+    c=np.asarray(center);s.ell(center,(5,4,4),light)
+    if bar:s.ell(center,(12,2,2),light)
+    for j in range(arms):
+        pts=[]
+        for i in range(55):
+            a=i*.075+j*math.tau/arms;rr=4+i/54*size
+            pts.append(tuple(c+np.array([rr*math.cos(a),rr*.58*math.sin(a),math.sin(i*.4)*.6])))
+        s.rod(pts,1.3)
+        for i in range(0,55,5):_b03_star(s,pts[i],.7)
+
+def _b03_astronomy(s,r):
+    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
+    f=r[2];gas=s.body;dust=s.secondary
+    if f in ('spiral','barred','interacting'):
+        if f=='interacting':
+            _b03_spiral(s,(-13,5,0),2,14);_b03_spiral(s,(17,-5,0),2,11)
+            s.rod([(-22,8,0),(-30,20,0),(-19,32,0)],1.2)
+        else:_b03_spiral(s,arms=2 if f=='barred' else 3,bar=f=='barred')
+        return
+    if f in ('elliptical','lenticular','irregular','ringgalaxy','globular','open','web'):
+        if f in ('elliptical','lenticular'):s.ell((0,0,0),(21,12 if f=='elliptical' else 3,9),gas)
+        if f=='lenticular':s.ell((0,0,0),(7,8,7),light);_b03_ring(s,(0,0,0),25,6,1)
+        if f=='ringgalaxy':
+            _b03_ring(s,(0,0,0),24,17,2);_b03_star(s,(7,1,0),3)
+            for j in range(12):
+                a=j*math.tau/12;s.rod([(7,1,0),(24*math.cos(a),17*math.sin(a),0)],.45,gas)
+                _b03_star(s,(24*math.cos(a),17*math.sin(a),0),1.5)
+        if f=='web':
+            nodes=[(-25,-15,0),(-8,8,2),(13,-11,-3),(27,19,0),(-19,25,3),(0,-26,4)]
+            for a,b in ((0,1),(1,2),(2,3),(1,4),(2,5),(0,5),(4,3)):
+                s.rod([nodes[a],nodes[b]],.7,gas)
+            for p in nodes:
+                for i in range(8):_b03_star(s,tuple(np.array(p)+np.array([math.sin(i)*2,math.cos(i)*2,math.sin(i*2)])),.7)
+            return
+        count=125 if f=='globular' else (45 if f in ('open','irregular') else 65)
+        for i in range(count):
+            a=i*2.399;rr=23*((i+.5)/count)**(.9 if f=='globular' else .5)
+            p=(rr*math.cos(a),rr*math.sin(a)*(1 if f in ('globular','open') else .55),math.sin(i*.7)*rr*.25)
+            if f=='irregular':p=(p[0]+math.sin(i*.31)*8,p[1]+math.cos(i*.17)*7,p[2]);s.ell(p,(3,2,2),gas)
+            else:_b03_star(s,p,.6)
+        return
+    if f in ('binary','contact','protoplanetary','blackhole','saturn'):
+        if f in ('binary','contact'):
+            _b03_star(s,(-12 if f=='binary' else -7,0,0),9)
+            _b03_star(s,(14 if f=='binary' else 7,0,0),8)
+            if f=='binary':_b03_ring(s,(0,0,0),27,13,.45,tint=dust)
+            else:s.ell((0,0,0),(8,4,4),light)
+        elif f=='saturn':
+            _b03_star(s,(0,0,0),12,gas)
+            for j in range(7):_b03_ring(s,(0,0,0),17+j*1.6,6+j*.6,.7,tint=s.secondary)
+        else:
+            if f=='blackhole':
+                _b03_star(s,(0,0,0),7,_hex_rgb('#0B1521'))
+                _b03_ring(s,(0,0,0),10,10,1.8,tint=None)
+            else:_b03_star(s,(0,0,0),4,light)
+            for j in range(8):
+                if f=='protoplanetary' and j in (2,5):continue
+                _b03_ring(s,(0,0,0),12+j*2,4+j*.8,.9,tint=gas)
+        return
+    if f in ('crab','butterfly','ringnebula','horsehead','pillars','orion','bowshock','sn1987a'):
+        if f=='crab':
+            for j in range(16):
+                a=j*math.tau/16;s.rod([(0,0,0),(15*math.cos(a),12*math.sin(a),math.sin(j)*5),(26*math.cos(a+.14),21*math.sin(a+.14),0)],.9,gas)
+                s.rod([(15*math.cos(a),12*math.sin(a),0),(23*math.cos(a-.2),22*math.sin(a-.2),3)],.5,light)
+            _b03_star(s,(0,0,0),2)
+        elif f=='butterfly':
+            for sign in (-1,1):
+                for j in range(7):s.ell((sign*(9+j*2),j%3-1,0),(8,4+j,3+j*.5),gas,angle=sign*.4)
+            s.ell((0,0,0),(2,7,3),dust)
+        elif f=='ringnebula':
+            for z in (-3,0,3):_b03_ring(s,(0,0,z),22,16,2.2,tint=gas)
+            _b03_star(s,(0,0,0),.8)
+        elif f=='horsehead':
+            s.rod([(-5,-25,0),(-3,-5,0),(-8,9,0),(-1,19,0),(12,17,0),(15,10,0),(5,8,0)],5,dust)
+            s.cone((-2,18,0),2,8,dust,angle=.2)
+        elif f=='pillars':
+            for x,h,w in ((-17,27,5),(0,37,6),(17,20,4)):
+                s.rod([(x,-22,0),(x-3,h-23,0),(x+2,h-16,0)],w,dust);s.ell((x+2,h-16,0),(w+3,5,4),gas)
+        elif f=='orion':
+            for i in range(20):
+                a=i*2.399;rr=22*math.sqrt((i+.5)/20);s.ell((rr*math.cos(a),rr*.6*math.sin(a),math.sin(i)*3),(7,4,3),gas)
+            for x,y in ((-3,-1),(2,0),(0,4),(5,5)):_b03_star(s,(x,y,5),1.2)
+        elif f=='bowshock':
+            _b03_star(s,(0,0,0),3)
+            for j in range(4):
+                pts=[(18*math.cos(a)+j*2,24*math.sin(a),0) for a in np.linspace(-1.2,1.2,40)];s.rod(pts,.8,gas)
+        else:
+            _b03_ring(s,(0,0,0),18,9,1,tint=None)
+            for sign in (-1,1):_b03_ring(s,(0,sign*15,0),25,8,.8,tint=gas)
+            _b03_star(s,(0,0,0),1.5)
+        return
+    if f in ('comet','asteroid','impact'):
+        if f=='comet':
+            _b03_star(s,(15,2,0),5,dust);s.ell((15,2,0),(7,6,5),gas)
+            for j in range(9):s.rod([(12,2,0),(-8,j-4,0),(-32,8+j*.6,j*.5)],.7,gas)
+            s.rod([(15,2,0),(-34,1,0)],1.1,light)
+        elif f=='asteroid':
+            for p,size in (((-10,0,0),(12,9,8)),((6,2,0),(10,13,9)),((14,-3,0),(7,7,6))):s.ell(p,size,dust)
+            for j in range(8):_b03_ring(s,(j*4-14,3+math.sin(j)*3,7),2+j%2,2,.6,tint=gas)
+        else:
+            _b03_terrain(s,lambda x,z:2+8*math.exp(-((math.hypot(x,z)-16)/3)**2)-5*math.exp(-(math.hypot(x,z)/12)**6),tint=dust)
+            s.cone((0,-2,0),3,7,gas)
+        return
+    if f in ('prominence','sunspot','corona'):
+        if f=='sunspot':
+            s.ell((0,0,0),(26,7,23),light);s.ell((0,7,0),(12,1.5,9),dust);s.ell((0,8,0),(6,1,5),_hex_rgb('#25151A'))
+            for i in range(30):
+                a=i*math.tau/30;s.rod([(8*math.cos(a),8,6*math.sin(a)),(15*math.cos(a),7,12*math.sin(a))],.5,gas)
+        else:
+            _b03_star(s,(0,-9,0),17,light)
+            if f=='prominence':
+                for j in range(7):s.rod([(-13+j*.8,2,0),(-19+j,17,0),(-7+j,27,0),(8+j*.5,19,0),(12+j*.3,3,0)],.75,s.body)
+            else:
+                for i in range(32):
+                    a=i*math.tau/32;r=27+5*math.cos(a*2);s.rod([(17*math.cos(a),-9+17*math.sin(a),0),(r*math.cos(a),-9+r*math.sin(a),0)],.7,gas)
+        return
+    if f in ('einstein_ring','einstein_cross'):
+        s.ell((0,0,0),(5,7,4),gas)
+        if f=='einstein_ring':_b03_ring(s,(0,0,0),21,21,1.1,tint=None)
+        else:
+            for a in (0,math.pi/2,math.pi,math.pi*1.5):_b03_star(s,(18*math.cos(a),18*math.sin(a),0),2.3)
+
+def _b03_cilia(s,pos,size,n=35):
+    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
+    x,y,z=pos;rx,ry,rz=size
+    for i in range(n):
+        a=i*2.399;p=(x+rx*math.cos(a),y+ry*math.sin(a),z+rz*.7)
+        s.rod([p,(p[0]+math.cos(a)*2.7,p[1]+math.sin(a)*2.7,p[2]+1)],.3,s.accent)
+
+def _b03_microbe(s,r):
+    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
+    f=r[2];dark=s.secondary;pale=s.accent
+    if f in ('amoeba','actinophrys','radiolarian','foraminifer'):
+        if f=='amoeba':
+            s.ell((0,0,0),(12,10,7))
+            for i in range(7):
+                a=i*math.tau/7;h=15+i%3*3;s.rod([(4*math.cos(a),4*math.sin(a),0),(h*math.cos(a),h*math.sin(a),math.sin(i)*3)],3)
+            s.ell((1,1,5),(4,4,2),dark)
+        elif f=='foraminifer':
+            for i in range(13):
+                a=i*.68;rr=2+i*1.25;q=2+i*.32;s.ell((rr*math.cos(a),rr*math.sin(a),0),(q,q,q*.7));_b03_ring(s,(rr*math.cos(a),rr*math.sin(a),q*.65),q*.5,q*.5,.35,tint=dark)
+        elif f=='radiolarian':
+            for i in range(9):
+                a=i*math.pi/9;pts=[(15*math.sin(t)*math.cos(a),15*math.cos(t),15*math.sin(t)*math.sin(a)) for t in np.linspace(0,math.tau,48)];s.rod(pts,.55)
+            for y in (-10,-5,0,5,10):_b03_ring(s,(0,y,0),math.sqrt(225-y*y),math.sqrt(225-y*y),.5,'xz')
+            for i in range(12):
+                a=i*2.399;s.rod([(12*math.cos(a),12*math.sin(a),0),(26*math.cos(a),26*math.sin(a),0)],.65)
+        else:
+            s.ell((0,0,0),(9,9,9))
+            for i in range(38):
+                a=i*2.399;phi=math.acos(1-2*(i+.5)/38);p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
+                s.rod([p*8,p*24],.4,s.accent)
+        return
+    if f in ('paramecium','didinium','euplotes','lacrymaria','stentor','vorticella','suctorian','choano'):
+        if f in ('stentor','vorticella','choano'):
+            if f=='stentor':s.add(lathe([(0,-25),(2,-22),(3,-10),(9,12),(13,19),(11,20),(8,11),(0,-19)],28))
+            elif f=='vorticella':
+                pts=[(math.cos(i*.5)*3,i*.7-26,math.sin(i*.5)*3) for i in range(32)];s.rod(pts,.7)
+                s.add(_transformed(lathe([(0,0),(3,1),(8,10),(10,14),(8,15),(4,4),(0,2)],28),(0,-4,0)))
+            else:
+                s.ell((0,-4,0),(6,8,5))
+                for i in range(17):
+                    a=i*math.tau/17;s.rod([(5*math.cos(a),1,5*math.sin(a)),(10*math.cos(a),14,10*math.sin(a))],.4)
+                s.rod([(0,3,0),(1,18,0),(-3,29,0)],.5)
+            if f!='choano':
+                for i in range(30):
+                    a=i*math.tau/30;y=20 if f=='stentor' else 11;s.rod([(10*math.cos(a),y,10*math.sin(a)),(13*math.cos(a),y+3,13*math.sin(a))],.35,s.accent)
+        elif f=='suctorian':
+            s.rod([(0,-23,0),(0,-4,0)],1.3);s.ell((0,3,0),(9,10,7))
+            for i in range(18):
+                a=i*2.399;p=(22*math.cos(a),3+22*math.sin(a),math.sin(i)*5);s.rod([(0,3,0),p],.65,s.secondary);s.ell(p,(1.4,1.4,1.4),pale)
+        elif f=='lacrymaria':
+            s.ell((0,-13,0),(9,12,6));s.rod([(0,-6,0),(2,8,0),(-4,22,0),(1,32,0)],1.5);s.ell((1,32,0),(3,4,3));_b03_cilia(s,(0,-13,0),(9,12,6),20)
+        else:
+            size=(11,23,6) if f=='paramecium' else ((12,12,9) if f=='didinium' else (17,11,5))
+            s.ell((0,0,0),size);s.ell((2,3,size[2]*.8),(4,7,1.5),dark)
+            if f=='didinium':
+                for y in (-6,6):
+                    for i in range(24):
+                        a=i*math.tau/24;s.rod([(10*math.cos(a),y,8*math.sin(a)),(15*math.cos(a),y+1,12*math.sin(a))],.4,s.accent)
+                s.cone((0,10,0),4,9)
+            elif f=='euplotes':
+                for i in range(10):s.rod([(-13+i*3,-5,3),(-15+i*3,-14,4)],.7,s.accent)
+            else:_b03_cilia(s,(0,0,0),size,60);s.rod([(6,-10,5),(4,0,6),(7,8,5)],1,dark)
+        return
+    if f in ('giardia','trichomonas','trypanosoma','leishmania'):
+        if f=='trypanosoma':
+            pts=[(math.sin(i*.35)*5,i*3-24,0) for i in range(17)];s.rod(pts,3);s.rod([(p[0]+3,p[1],2+math.sin(i)*2) for i,p in enumerate(pts)],.65,dark)
+        else:
+            s.ell((0,0,0),(11 if f=='giardia' else 7,18 if f=='giardia' else 12,5))
+            if f=='giardia':
+                for x in (-4,4):s.ell((x,4,4),(2.5,3,1),dark)
+                _b03_ring(s,(0,-4,4),7,8,.55,tint=dark)
+        n=8 if f=='giardia' else (4 if f=='trichomonas' else 1)
+        for i in range(n):
+            x=(i-(n-1)*.5)*2;s.rod([(x,-8,0),(x+math.sin(i)*5,-21,0),(x-4,-31,2)],.45)
+        if f=='trichomonas':s.rod([(5,9,0),(10,0,2),(5,-13,0)],1)
+        return
+    if f in ('phage','tmv','adeno','corona','ebola','rabies','pox'):
+        if f=='phage':
+            s.add(_transformed(lathe([(0,0),(9,4),(9,13),(0,18)],5,False),(0,5,0)))
+            s.rod([(0,5,0),(0,-15,0)],2,s.secondary)
+            for i in range(6):
+                a=i*math.tau/6;s.rod([(0,-12,0),(12*math.cos(a),-18,12*math.sin(a)),(18*math.cos(a),-28,18*math.sin(a))],.65,s.accent)
+        elif f in ('tmv','ebola'):
+            pts=[(0,i*2-28,0) for i in range(29)] if f=='tmv' else [(math.sin(i*.18)*10,i*1.5-30,math.cos(i*.18)*3) for i in range(42)]
+            if f=='tmv':s.add(lathe([(4,-28),(4,28),(1.5,28),(1.5,-28),(4,-28)],28))
+            else:s.rod(pts,2)
+            if f=='tmv':
+                helix=[(4.5*math.cos(i*.35),i*.2-28,4.5*math.sin(i*.35)) for i in range(280)];s.rod(helix,.45,dark)
+            else:s.rod([(10,25,0),(7,32,0),(-1,32,0),(-4,25,0),(2,21,0)],2)
+        elif f=='rabies':
+            s.add(lathe([(0,-25),(9,-25),(9,8),(7,16),(3,20),(0,21)],24))
+            for j in range(7):_b03_ring(s,(0,j*5-21,0),9.3,9.3,.45,'xz',dark)
+        elif f=='pox':
+            s.add(box((25,36,18),5,5))
+            for i in range(30):s.ell(((i%6-2.5)*4,(i//6-2)*6,9),(1.4,2,.8),dark)
+        else:
+            if f=='adeno':
+                phi=(1+math.sqrt(5))/2;points=[]
+                for a in (-1,1):
+                    for b in (-phi,phi):points.extend(((0,a,b),(a,b,0),(b,0,a)))
+                p=np.array(points,float);vertices=[];indices=[]
+                for a in range(12):
+                    for b in range(a+1,12):
+                        for c in range(b+1,12):
+                            q=p[[a,b,c]]
+                            if not all(abs(np.linalg.norm(q[j]-q[(j+1)%3])-2)<1e-7 for j in range(3)):continue
+                            normal=np.cross(q[1]-q[0],q[2]-q[0]);normal/=np.linalg.norm(normal)
+                            if np.dot(normal,q.mean(0))<0:q=q[[0,2,1]];normal=-normal
+                            start=len(vertices);vertices.extend([(*list(t*7),*list(normal)) for t in q]);indices.extend((start,start+1,start+2))
+                s.add((np.asarray(vertices,'f4'),np.asarray(indices,'u4')))
+            else:s.ell((0,0,0),(13,13,13))
+            for i in range(30 if f=='corona' else 12):
+                a=i*2.399;phi=math.acos(1-2*(i+.5)/(30 if f=='corona' else 12));p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
+                s.rod([p*12,p*(18 if f=='corona' else 23)],.6,s.accent)
+                if f=='corona':s.ell(p*19,(2,2,2),dark)
+        return
+    if f in ('spirillum','tetrad','strepto','staph','bacillus','vibrio','caulo','myxo'):
+        if f=='spirillum':s.rod([(math.cos(i*.2)*6,i*.7-28,math.sin(i*.2)*6) for i in range(80)],2)
+        elif f=='tetrad':
+            for x in (-6,6):
+                for y in (-6,6):s.ell((x,y,0),(6,6,6))
+        elif f=='strepto':
+            for i in range(11):s.ell((math.sin(i*.45)*7,i*5-25,0),(3.5,3.5,3.5))
+        elif f=='staph':
+            for i in range(25):
+                a=i*2.399;rr=14*math.sqrt((i+.5)/25);s.ell((rr*math.cos(a),rr*math.sin(a),math.sin(i*1.6)*6),(4,4,4))
+        elif f=='bacillus':
+            for i in range(4):s.ell((math.sin(i)*3,i*13-20,0),(5,7,5));s.ell((math.sin(i)*3,i*13-20,4),(2,3,1),dark)
+        elif f=='vibrio':
+            s.rod([(7*math.cos(a),12*math.sin(a),0) for a in np.linspace(-1.1,1.1,25)],3)
+            s.rod([(3,-11,0),(-5,-23,0),(2,-32,0),(-2,-39,0)],.5)
+        elif f=='caulo':
+            s.ell((0,8,0),(6,12,5));s.rod([(0,-3,0),(1,-24,0)],.8);s.ell((1,-25,0),(5,1.5,3),dark)
+            s.rod([(0,19,0),(5,28,0),(0,35,0)],.4)
+        else:
+            for x,h in ((-15,16),(0,28),(15,20)):
+                s.rod([(x,-12,0),(x,-12+h,0)],2);s.ell((x,-12+h,0),(7,6,6))
+
+
+B03_WATER={'geo_maar':'#238CAC','geo_caldera':'#228D99','geo_hot_spring':'#1A9DA7','geo_hydrothermal_terrace':'#2B9E9E','geo_geyser':'#2795B8'}
+def b03_anatomical_details(s,family,row):
+    f=row[2]
+    if family=='volcanic':
+        if f in ('shield','strato','cinder','dome','spatter'):
+            h={'shield':10,'strato':30,'cinder':19,'dome':22,'spatter':15}[f]
+            # Surface-following lava lobes belong to each actual volcanic edifice.
+            for j,(az,extent) in enumerate(((.4,19),(2.6,14),(4.6,22))):
+                pts=[]
+                for rr in np.linspace(3,extent,26):
+                    a=az+.10*math.sin(rr*.6+j)
+                    y=3+h*max(0,1-rr/25)**(.65 if f=='shield' else 1.1)
+                    if f=='dome':y=2+math.sqrt(max(0,1-(rr/16)**2))*h
+                    pts.append((math.cos(a)*rr,y+1.0,math.sin(a)*rr))
+                s.rod(pts,1.1,_hex_rgb('#D64B1E'));s.rod(pts,.43,_hex_rgb('#F7B329'))
+            s.ell((0,3+h*.3,0),(3,.8,3),_hex_rgb('#EF8322'))
+        elif f=='caldera':s.ell((0,-1,0),(11,.8,11),_hex_rgb('#1C8D97'))
+        elif f in ('tube','skylight'):
+            s.rod([(-5,-.5,z) for z in range(-19,20)],1.3,_hex_rgb('#D16927'))
+            s.rod([(6,-.5,z) for z in range(-18,19)],.6,_hex_rgb('#238FA1'))
+        elif f=='fountain':
+            for j in range(24):
+                a=j*2.399;y=8+j%7*3;s.ell((math.cos(a)*8,y,math.sin(a)*8),(.6,.9,.6),s.accent)
+    elif family=='landforms':
+        if f in ('mesa','butte','canyon','cuesta'):
+            # Visible sedimentary beds wrap the eroded cliffs, not random patches.
+            if f=='canyon':
+                for y in (7,13,19):
+                    for sign in (-1,1):s.rod([(sign*7+5*math.sin(z*.1),y,z) for z in range(-27,28)],.45,s.secondary)
+            elif f in ('mesa','butte'):
+                rr=16 if f=='mesa' else 9
+                for y in (7,13,19):_b03_ring(s,(0,y,0),rr,rr,.55,'xz',s.secondary)
+        elif f=='waterfall':
+            s.ell((0,3,-13),(15,.8,9),s.accent)
+            for j in range(12):s.ell((math.sin(j)*11,4,-10+math.cos(j*2)*4),(1,.5,1),_hex_rgb('#C7E2D3'))
+    elif family=='astronomy':
+        if f=='horsehead':
+            # Emission curtain behind the dark dust silhouette.
+            for j in range(12):s.rod([(-29+j*5,-27,-8),(-28+j*5,0,-9),(-27+j*5,27,-8)],2.1,_hex_rgb('#A03960'))
+        elif f=='pillars':
+            for x,h in ((-17,27),(0,37),(17,20)):
+                for j in range(4):s.rod([(x-4,-20+j*5,3),(x+3,-18+j*5,5)],.6,s.accent)
+        elif f=='butterfly':
+            for sign in (-1,1):
+                for j in range(6):s.rod([(sign*3,0,4),(sign*(15+j),-9+j*3,5),(sign*28,-14+j*5,4)],.65,s.secondary)
+        elif f=='crab':
+            for j in range(22):
+                a=j*2.399;rr=10+j%4*4;s.ell((math.cos(a)*rr,math.sin(a)*rr*.8,2),(1.3,.8,.8),s.secondary)
+        elif f=='saturn':
+            for y in (-7,-3,1,5):
+                rr=math.sqrt(12**2-y*y);_b03_ring(s,(0,y,0),rr,rr,.65,'xz',s.secondary)
+        elif f=='contact':
+            s.ell((-7,0,7),(7,7,2),_hex_rgb('#CF5B32'));s.ell((7,0,6),(6,6,2),_hex_rgb('#2E83BD'))
+        elif f=='binary':
+            s.ell((-12,0,7),(7,7,2),_hex_rgb('#D15E32'));s.ell((14,0,6),(6,6,2),_hex_rgb('#2B8CBD'))
+    elif family=='microscopy':
+        if f in ('stentor','vorticella'):
+            y=17 if f=='stentor' else 9;rr=8 if f=='stentor' else 6
+            s.ell((0,y,0),(rr,.6,rr),s.secondary)
+        elif f in ('amoeba','paramecium','euplotes','giardia','trichomonas','leishmania'):
+            for j in range(6):
+                a=j*2.399;s.ell((math.cos(a)*5,-3+math.sin(a)*9,5.8),(1.2,1.2,.5),s.accent)
+        elif f=='phage':
+            # Genomic core visible as an inset contrasting helix on the capsid.
+            s.rod([(math.sin(j*.5)*3,10+j*.35,7.5) for j in range(24)],.5,s.secondary)
+
+
+ARTHROPOD_V4={
+ 'stag_beetle':'close head and antler mandibles portrait with toothed curved jaws, frontal shield and short forelegs',
+ 'rhinoceros_beetle':'side profile heavy convex elytra, rising curved horn, opposing thoracic horn and digging forelegs',
+ 'ladybird':'round upright ladybird with open spotted red elytra and unfolded veined hindwings',
+ 'weevil':'side head study dominated by long curved snout and elbowed antennae',
+ 'longhorn_beetle':'vertical elongated striped body with enormous outward looping antennae and articulated legs',
+ 'scarab':'dung-rolling stance, blue-green beetle behind a large sculpted dung ball with digging tibiae',
+ 'jewel_beetle':'tapered emerald elytral shields with copper pronotum and longitudinal metallic ribs',
+ 'firefly':'upright airborne beetle with separated elytra, dark head and large yellow abdominal light organ',
+ 'dragonfly':'diagonal hovering body and four broad independent tapered amber-veined wing membranes',
+ 'damselfly':'slender curved blue abdomen and four narrow raised folded wings with teal veins',
+ 'bee':'side flying honeybee, orange striped tapering abdomen, broad veined wings and visible pollen baskets',
+ 'bumblebee':'compact hairy side crouch, broad black-yellow bands, short folded amber wings and bent foraging legs',
+ 'wasp':'upright hunting pose with narrow petiole, curved pointed striped abdomen and long angular legs',
+ 'hoverfly':'front hovering fly with oversized red compound eyes, short antennae and one broad wing pair',
+ 'butterfly':'high-contrast black and golden swallowtail forewing-hindwing display with actual tails and blue marginal spots',
+ 'moth':'broad roofed cream silkmoth with thick hairy thorax, comb antennae and distinct discal markings',
+}
+_ARTHROPOD_STRONG={
+ 'stag_beetle':('694027','C69842','252C35'),'rhinoceros_beetle':('7B4027','BD8038','282A32'),
+ 'ladybird':('D53332','E5B54E','172737'),'weevil':('357B79','B09243','173F4D'),
+ 'longhorn_beetle':('A6762E','DDC76B','273A45'),'firefly':('2B5A56','E2C43C','1D2C36'),
+ 'scarab':('236F79','AC8731','143E53'),'jewel_beetle':('168C75','C07832','244D8C'),
+ 'butterfly':('D9B53A','263649','2A83B5'),'moth':('C8B685','8B6B47','3F4A54'),
+ 'dragonfly':('247F9C','5BA89F','A67836'),'damselfly':('279EBA','385B83','73B38A'),
+ 'bee':('CD9230','503B27','6B9E9F'),'bumblebee':('D8A832','27323B','A58B4D'),
+ 'wasp':('DDA72D','293642','6598A6'),'ant':('A44A32','D28B44','432B28'),
+ 'mantis':('639A3D','B5B64C','2F6658'),'grasshopper':('83A83F','D4AF3D','355A3F'),
+ 'cricket':('71513A','BB8A45','303A3C'),'cicada':('498B60','BFA344','2E646E'),
+ 'stick_insect':('92703D','C39C50','4D6742'),'leaf_insect':('4D9F43','A6B643','2F7263'),
+ 'earwig':('8D4A32','C29147','303844'),'silverfish':('4B8D9B','A4B9AE','315978'),
+ 'water_strider':('344A5F','A98742','427E8B'),'flea':('9D5B32','D09B48','4D3434'),
+ 'centipede':('AC6B31','D3AE4A','3D645D'),'millipede':('3D5F55','A98B3E','293A43'),
+ 'scorpion':('AB7F36','D1AD5A','3D535D'),'spider':('535B3B','BD9C4C','304856'),
+ 'tarantula':('8A4B34','D09243','3D3545'),'tick':('8E4047','BF7652','394D51'),
+ 'hoverfly':('CBA33E','35404B','A54735')}
+for _k,_p in _ARTHROPOD_STRONG.items():BUG_PALETTES[_k]=tuple('#'+c for c in _p);COLORS[_k]=BUG_PALETTES[_k][0]
+
+def _insect_wing(s,anchor,tip,width,tint,vein):
+    a=np.array(anchor,float);t=np.array(tip,float);d=t-a;side=np.array([-d[1],d[0],0]);side=side/np.linalg.norm(side)*width
+    pts=[a,a+d*.45+side,a+d*.88+side*.5,t,a+d*.75-side*.55,a+d*.2-side*.38]
+    s.fin(pts,.5,tint)
+    for j in range(1,5):s.rod([a,a+d*(j/5)+side*(math.sin(j/5*math.pi)*.8),t],.22,vein)
+
+def arthropod_composition_v4(spec,color):
+    k=spec.key;s=Sculpture(color);primary,secondary,accent=map(_hex_rgb,BUG_PALETTES[k]);ink=_hex_rgb('#14242C');iv=_hex_rgb('#DDC884')
+    if k=='stag_beetle':
+        s.ell((0,-10,0),(19,16,9),primary);s.ell((0,0,5),(16,13,8),primary)
+        for sign in (-1,1):
+            _variable_rod(s,[(sign*10,8,6),(sign*20,23,7),(sign*16,36,7),(sign*8,39,7)],[4,3.3,2,.6],primary)
+            for j in range(4):s.cone((sign*(15-j*.5),15+j*5,8),1.2,3.5,secondary,6,angle=-sign*1.2)
+            s.eye_front(sign*13,2,11,1.8)
+            s.rod([(sign*15,-10,0),(sign*26,-17,3),(sign*28,-29,4)],1.5,accent)
+            s.rod([(sign*16,3,0),(sign*26,12,1),(sign*32,10,2)],.9,accent)
+        s.rod([(-8,-8,13),(0,-6,14),(8,-8,13)],.5,secondary)
+    elif k=='rhinoceros_beetle':
+        s.ell((-9,-5,0),(23,17,13),primary);s.ell((13,-5,0),(11,10,9),accent)
+        _variable_rod(s,[(20,0,3),(28,8,4),(30,23,4),(21,32,4)],[4,3.2,2,.2],primary)
+        _variable_rod(s,[(6,8,1),(9,21,2),(19,24,2)],[4,2,.2],primary)
+        s.eye_side(18,-1,8,1.3)
+        for j in range(3):
+            x=-21+j*16;s.rod([(x,-13,3),(x-6,-25,8),(x+2,-31,9)],1.7,accent)
+            for q in range(3):s.fin([(x-5,-24+q*2,8),(x-11,-25+q*2,9),(x-5,-28+q*2,8)],.65,secondary)
+        s.rod([(-25,6,9),(-8,12,11),(3,7,10)],.45,secondary)
+    elif k=='weevil':
+        s.ell((-11,1,0),(16,18,11),primary);s.ell((4,9,3),(11,10,8),primary)
+        _variable_rod(s,[(12,10,5),(25,3,6),(30,-12,6),(24,-23,6)],[3.7,3,2.3,1.5],primary)
+        s.ell((24,-23,6),(2.5,2,2),accent);s.eye_side(7,14,9,2)
+        for sign in (-1,1):s.rod([(23,1,6),(32,8,sign*6),(35,19,sign*8)],.8,secondary);s.ell((35,19,sign*8),(2,3,2),accent)
+        for j in range(5):s.rod([(-20+j*4,-11,8),(-21+j*4,9,10)],.45,secondary)
+        for j in range(3):s.rod([(-15+j*7,-10,3),(-23+j*8,-25,7)],1.1,accent)
+    elif k=='longhorn_beetle':
+        s.ell((0,-7,0),(8,22,6),primary);s.ell((0,17,0),(7,8,6),accent);s.ell((0,26,0),(6,5,5),primary)
+        for sign in (-1,1):
+            s.eye_front(sign*4,27,4,1.3)
+            s.rod([(sign*4,29,0),(sign*18,39,0),(sign*34,32,1),(sign*39,11,2)],.9,accent)
+            for j in range(3):s.rod([(sign*6,10-j*11,0),(sign*(18+j*3),9-j*13,3),(sign*(25+j*2),-4-j*11,5)],1,accent)
+            s.rod([(sign*3,-27,5),(sign*4,-7,6),(sign*3,13,5)],.6,secondary)
+    elif k=='scarab':
+        # Ball and inverted pushing legs create a silhouette unique to this beetle.
+        s.ell((-14,8,0),(19,20,18),_hex_rgb('#70582E'))
+        for j in range(20):
+            a=j*2.4;s.ell((-14+math.cos(a)*15,8+math.sin(a)*16,12),(2,2,1.5),_hex_rgb('#95753A'))
+        s.ell((19,-12,0),(11,14,8),primary,angle=-.4);s.ell((12,0,1),(7,8,6),primary)
+        for sign in (-1,1):
+            s.rod([(14,-1,sign*4),(4,8,sign*8),(-1,16,sign*6)],1.5,accent)
+            s.rod([(23,-10,sign*5),(32,-14,sign*10),(32,-28,sign*11)],1.3,accent)
+            s.fin([(6,7,sign*7),(-1,15,sign*8),(6,16,sign*7)],.9,secondary)
+        s.eye_front(14,3,6,1.2)
+    elif k=='jewel_beetle':
+        s.ell((0,20,0),(11,8,5),secondary);s.ell((0,27,0),(7,5,4),primary)
+        for sign in (-1,1):
+            s.fin([(sign*.5,17,1),(sign*12,12,1),(sign*11,-11,1),(0,-31,1)],4.2,primary)
+            for j in range(4):s.rod([(sign*(2+j*2),14,5),(sign*(3+j*2),-5,5),(sign*1,-27,4)],.45,accent)
+            s.eye_front(sign*5,28,4,1.2)
+            for j in range(3):s.rod([(sign*8,13-j*10,0),(sign*18,7-j*12,2),(sign*20,-3-j*12,3)],.9,accent)
+    elif k in ('ladybird','firefly'):
+        if k=='ladybird':
+            s.ell((0,-1,0),(12,18,7),accent);s.ell((0,17,1),(11,8,6),accent);s.ell((0,24,2),(7,5,4),ink)
+            for sign in (-1,1):
+                s.ell((sign*15,4,5),(11,18,3),primary,angle=-sign*.45)
+                for x,y in ((11,15),(18,5),(20,-5)):s.ell((sign*x,y,8),(2.7,3.2,.7),ink)
+                _insect_wing(s,(sign*5,9,0),(sign*29,-20,1),7,secondary,accent)
+        else:
+            s.ell((0,-9,0),(8,19,6),accent);s.ell((0,-22,5),(7,8,2.5),secondary)
+            s.ell((0,12,0),(8,8,6),_hex_rgb('#9A4D30'));s.ell((0,22,0),(6,5,4),ink)
+            for sign in (-1,1):
+                s.ell((sign*11,4,1),(5,17,3),primary,angle=-sign*.48)
+                _insect_wing(s,(sign*5,11,-1),(sign*26,-11,0),5,_hex_rgb('#5B8C91'),accent)
+        for sign in (-1,1):
+            s.eye_front(sign*4,24,5,1.1)
+            for j in range(3):s.rod([(sign*7,10-j*7,2),(sign*18,9-j*9,3),(sign*21,1-j*9,4)],.8,accent)
+    elif k in ('dragonfly','damselfly'):
+        thin=k=='damselfly';s.ell((0,19,0),(5,8,4),primary);s.ell((0,28,0),(6,4,4),accent)
+        _variable_rod(s,[(0,12,0),(0,-4,0),(4,-22,0),(11,-34,0)],[2.8,2.2,1.3,.6],primary)
+        for sign in (-1,1):
+            s.eye_front(sign*4,29,3,2.1)
+            if thin:
+                _insect_wing(s,(sign*3,18,-1),(sign*12,48,0),3,secondary,primary)
+                _insect_wing(s,(sign*3,13,1),(sign*19,43,2),3.2,secondary,accent)
+            else:
+                _insect_wing(s,(sign*3,20,0),(sign*38,29,1),7,secondary,accent)
+                _insect_wing(s,(sign*3,11,1),(sign*34,-6,2),8,secondary,accent)
+            for j in range(3):s.rod([(sign*3,16-j*3,3),(sign*11,9-j*4,6)],.7,accent)
+        for j in range(10):s.ell((max(0,j-4)*.7,7-j*3.7,2),(2,.55,.5),accent)
+    elif k in ('bee','bumblebee','wasp','hoverfly'):
+        if k=='hoverfly':
+            s.ell((0,-8,0),(8,17,6),primary);s.ell((0,13,0),(10,10,7),accent)
+            for sign in (-1,1):
+                s.ell((sign*7,21,4),(5,8,4),_hex_rgb('#AC4334'))
+                _insect_wing(s,(sign*7,9,0),(sign*35,-4,1),9,_hex_rgb('#6EADA5'),accent)
+            for j in range(4):s.ell((0,-18+j*6,5),(7,1.3,1),secondary)
+        elif k=='wasp':
+            s.ell((0,19,0),(7,9,6),secondary);s.ell((0,30,0),(6,5,5),primary)
+            s.rod([(0,12,0),(2,0,0)],1.4,accent)
+            _variable_rod(s,[(2,0,0),(11,-10,0),(17,-23,0),(11,-32,0)],[3,6,4,.2],primary)
+            for j in range(4):s.ell((5+j*2.5,-5-j*5,4),(4,.9,1),secondary)
+            for sign in (-1,1):_insect_wing(s,(sign*4,19,-1),(sign*27,-6,0),5,accent,secondary)
+        else:
+            furry=k=='bumblebee';s.ell((-7,-2,0),(18 if furry else 17,12 if furry else 9,9),primary)
+            s.ell((12,3,0),(11 if furry else 8,11 if furry else 8,8),secondary);s.ell((23,5,0),(7,7,6),secondary)
+            s.eye_side(26,8,5,2)
+            for x in (-17,-6,4):s.ell((x,-1,7),(2,9,2),secondary)
+            _insect_wing(s,(9,9,-1),(-8,36,0),8,accent,secondary)
+            if not furry:_insect_wing(s,(5,8,1),(-24,24,2),6,accent,secondary)
+            if furry:
+                for j in range(55):
+                    a=j*2.4;x=-20+j%10*4;y=math.sin(a)*9;s.rod([(x,y,5),(x+math.cos(a)*2,y+2,8)],.35,primary if j%3 else iv)
+            s.rod([(27,1,0),(35,-5,0)],.8,secondary)
+        for sign in (-1,1):
+            for j in range(3):
+                x=9-j*9 if k in ('bee','bumblebee') else sign*5;y=-5-j*3
+                s.rod([(x,y,sign*4),(x+sign*10,y-10,sign*7),(x+sign*15,y-18,sign*6)],.9,secondary)
+                if k=='bee' and j==2:s.ell((x+sign*11,y-12,sign*7),(3.2,4,2.5),_hex_rgb('#D9AC35'))
+        if k not in ('bee','bumblebee'):
+            for sign in (-1,1):s.rod([(sign*3,29,1),(sign*7,37,2)],.65,secondary)
+    elif k=='moth':
+        s.ell((0,0,3),(6,17,5),primary);s.ell((0,14,4),(7,7,5),primary)
+        for sign in (-1,1):
+            s.fin([(sign*3,11,2),(sign*28,17,-3),(sign*29,-10,-5),(sign*10,-21,-1),(sign*2,-12,2)],1.6,primary)
+            s.rod([(sign*5,5,5),(sign*22,-3,0),(sign*27,-11,-2)],1.2,secondary)
+            s.ell((sign*16,7,1),(3.5,4,.8),secondary);s.ell((sign*16,7,2),(1.3,2,.5),accent)
+            s.rod([(sign*3,18,3),(sign*10,30,3)],.7,accent)
+            for j in range(8):s.rod([(sign*(3+j*.8),19+j*1.3,3),(sign*(7+j*1.2),19+j*1.3,3)],.45,accent)
+            s.eye_front(sign*4,18,7,1.1)
+        for j in range(35):
+            a=j*2.4;s.rod([(math.cos(a)*5,-10+j%8*3,6),(math.cos(a)*7,-10+j%8*3,8)],.3,iv)
+    elif k=='butterfly':
+        return butterfly_geometry(spec,color)
+    return s
+
+
+REPTILE_V4={
+ 'crocodile':'long horizontal whole body, narrow V rostrum, raised back scutes and strongly sweeping tail',
+ 'alligator':'large three-quarter U-shaped head with broad snout, raised eyes, nostrils and open jaw teeth',
+ 'chameleon':'side profile perched on branch with curled spiral tail, turret eye, casque and grasping mitten feet',
+ 'iguana':'head and neck portrait with large dewlap, jowl scale, high dorsal spines and long cheek',
+ 'komodo':'low heavy diagonal walking whole body with muscular limbs, long tail and forked tongue',
+ 'gecko':'sprawled climbing whole body with wide round toe pads, broad flattened head and curved thick tail',
+ 'frilled_lizard':'three-quarter open frill and high head with radial membrane ribs, small chest and folded arms',
+ 'horned_lizard':'wide flattened dorsal disc body, short pointed tail, crown horns and lateral spiny fringe',
+ 'bearded_dragon':'triangular face close-up with expanding dark pointed throat beard and spiny cheek scales',
+ 'basilisk':'running biped pose with huge hindfeet, raised crested head, held-up forelimbs and long counterbalancing tail',
+ 'sailfin_lizard':'side whole body with broad dorsal membrane, long muscular tail and swimming toes',
+ 'thorny_devil':'arched side body with real large conical spikes, false head hump and short angular legs',
+ 'gila_monster':'wide short-limbed dorsal body, beaded orange black skin bands and blunt fat tail',
+ 'skink':'side low smooth streamlined body, very short legs, longitudinal stripes and disproportionately long tail',
+ 'salamander':'curved crawling black whole body with irregular yellow skin patches and blunt tail',
+ 'newt':'lateral swimming profile with orange belly, tall continuous tail crest and webbed paddles',
+ 'tortoise':'side standing high-domed shell on four elephantine feet, neck and visible marginal scutes',
+ 'sea_turtle':'diagonal swimming body with swept large foreflippers and contrasting polygonal shell scutes',
+ 'snapping_turtle':'large triangular hooked-beak head portrait, open mouth and tuberculate neck',
+ 'softshell':'flat circular leathery shell, elongated snorkel neck, small webbed feet and pale rim',
+ 'python':'hanging heavy double coils wrapped around branch with broad head and tan saddle markings',
+ 'rattlesnake':'low compact coiled spiral with raised triangular head and separate upright segmented warning rattle',
+ 'sea_snake':'flowing vertical sea-swimming S with contrasting encircling bands and broad compressed paddle tail',
+ 'frog':'leaping diagonal body with very long outstretched hindlegs, webbed toes and lateral dorsolateral folds',
+ 'toad':'low broad squat body with wide parotoid glands, pebbled skin and short planted forearms',
+ 'tree_frog':'diagonal branch-climbing pose with long spread limbs and enlarged bright adhesive toe disks',
+}
+_REPTILE_ART={
+ 'crocodile':('527C3F','B3AD5D','243E34'),'alligator':('2F5B50','99AA70','152F31'),
+ 'chameleon':('3C9D58','C7B448','2D697E'),'iguana':('2D8A71','BE983F','31525E'),
+ 'komodo':('746451','B39865','3B4144'),'gecko':('C29440','7B4F37','E0BD64'),
+ 'frilled_lizard':('9C633A','D9943F','673744'),'horned_lizard':('B38B46','DEBF73','6B573D'),
+ 'bearded_dragon':('B27A38','DAB25C','4A4444'),'basilisk':('359158','C3AF43','285C57'),
+ 'sailfin_lizard':('347B78','B48A3E','314C8A'),'thorny_devil':('B45F35','DDA652','784335'),
+ 'gila_monster':('B96A3B','E3AC5C','252D38'),'skink':('A17943','D9B45B','3B575A'),
+ 'salamander':('243C3E','DDBA35','416D5D'),'newt':('326C69','DE8A35','336789'),
+ 'tortoise':('7E6838','C6A45A','423D31'),'sea_turtle':('307E80','BEA54C','244B59'),
+ 'snapping_turtle':('6B7350','B8A56C','394B43'),'softshell':('8A954E','D4C77C','506A4D'),
+ 'cobra':('B58E36','DAC366','3B4145'),'python':('91682F','D3B45C','3B4938'),
+ 'rattlesnake':('A08040','D9BD70','574A32'),'sea_snake':('287C9C','D2BA56','203C55'),
+ 'frog':('668D3C','D1BA5B','2D5E44'),'toad':('8B754A','BEA970','4D5C3D'),
+ 'tree_frog':('2B9E58','E0AA42','286F76'),'axolotl':('C66A8D','E7A188','8A3F72'),
+ 'glass_lizard':('7C6F3F','D0B069','405D58'),'slowworm':('9E7743','C9A971','554437')}
+for _k,_p in _REPTILE_ART.items():REPTILE_PALETTES[_k]=tuple('#'+c for c in _p);COLORS[_k]=REPTILE_PALETTES[_k][0]
+
+def _reptile_toes(s,root,end,tint,pad=False):
+    s.rod([root,end],1.2,tint)
+    for j in range(4):
+        p=(end[0]+(j-1.5)*2.3,end[1]-4-j%2*2,end[2]+1)
+        s.rod([end,p],.5,tint)
+        if pad:s.ell(p,(1.5,1.5,.7),tint)
+
+def reptile_composition_v4(spec,color):
+    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,REPTILE_PALETTES[k]);ink=_hex_rgb('#1B3035');iv=_hex_rgb('#DDCC94')
+    if k=='crocodile':
+        s.ell((-2,-2,0),(24,8,8),body);s.ell((24,1,0),(13,6,6),body)
+        s.fin([(22,6,3),(49,1,2),(46,-3,2),(21,-3,3)],3,body)
+        s.rod([(21,-4,5),(45,-2,5)],.7,iv);s.eye_side(27,5,5,1.5)
+        _variable_rod(s,[(-23,-2,0),(-36,0,0),(-46,12,0),(-42,24,0)],[6,4,2,.2],body)
+        for j in range(20):s.cone((-31+j*3.2,5,0),1.4,3.3,dark,5)
+        for x in (-13,14):
+            for sign in (-1,1):_reptile_toes(s,(x,-5,sign*4),(x-6,-17,sign*9),light)

```
