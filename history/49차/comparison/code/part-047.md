# Full comparison

[Index](README.md) · [Previous](part-046.md) · [Next](part-048.md)

```diff
+    elif k=='alligator':
+        s.ell((0,4,-2),(21,24,11),body);s.ell((0,-13,8),(21,13,10),body)
+        s.ell((0,-20,13),(17,5,5),light);s.ell((0,-15,16),(16,4,1.5),ink)
+        for sign in (-1,1):
+            s.ell((sign*12,19,4),(6,8,6),body);s.eye_front(sign*12,21,9,1.8)
+            s.ell((sign*8,-23,17),(2,1,1),ink)
+            for j in range(7):s.cone((sign*(2+j*2.2),-13,17),.65,3,iv,6,angle=math.pi)
+        for j in range(10):s.ell((math.sin(j*2.4)*14,4+j%4*4,9),(2,2,1),dark)
+    elif k=='chameleon':
+        s.rod([(-31,-20,-1),(31,-15,-1)],2.5,_hex_rgb('#675533'))
+        s.ell((-5,0,0),(18,14,7),body);s.ell((15,8,0),(11,10,7),body)
+        s.fin([(8,15,0),(12,29,0),(20,14,0)],2.5,dark)
+        s.ell((20,12,5),(5,5,4),light);s.eye_front(21,12,8.3,1.3)
+        s.rod([(19,2,7),(30,4,8)],.6,dark)
+        pts=[(-19,-4,0),(-29,-12,0)]
+        pts += [(-23+9*math.cos(a),-4+9*math.sin(a),0) for a in np.linspace(math.pi,math.pi*3,40)]
+        s.rod(pts,2.1,body)
+        for x in (-13,10):
+            s.rod([(x,-4,3),(x+4,-12,5),(x,-19,5)],1.6,body)
+            s.ell((x,-19,5),(3,2,2),light)
+        for j in range(10):s.cone((-19+j*3,10,0),.6,3,light,5)
+    elif k in ('iguana','bearded_dragon'):
+        s.ell((-8,-10,-2),(15,22,12),body);s.ell((1,10,0),(20,14,13),body)
+        s.ell((17,8,5),(13,7,8),light);s.eye_side(9,18,11,2)
+        if k=='iguana':
+            s.ell((-3,-2,11),(7,7,2),light)
+            s.fin([(-3,0,3),(17,-4,4),(0,-29,4),(-9,-11,3)],1.5,light)
+            for j in range(11):s.cone((-19, -20+j*4,0),1,5+j%3,body,5,angle=-.45)
+            s.ell((8,0,12),(5,5,1.3),dark)
+        else:
+            s.fin([(-20,11,9),(1,-17,13),(22,9,9)],2,dark)
+            for j in range(21):
+                x=-18+j*1.8;y=-10+abs(j-10)*1.5;s.cone((x,y,13),.8,4,body,5,angle=math.pi)
+        s.rod([(9,5,13),(27,6,11)],.6,dark)
+    elif k=='komodo':
+        s.ell((-3,2,0),(23,11,10),body,angle=.18);s.rod([(15,5,0),(26,9,0)],7,body)
+        s.ell((32,11,1),(13,6,6),body,angle=.1);s.eye_side(36,15,5,1.4)
+        s.rod([(39,9,6),(50,5,8)],.6,_hex_rgb('#C35A71'))
+        for d in (-1,1):s.rod([(50,5,8),(54,5+d*2,8)],.45,_hex_rgb('#C35A71'))
+        _variable_rod(s,[(-24,-1,0),(-35,-10,0),(-41,-23,0),(-29,-30,0)],[7,4.5,2,.2],body)
+        for x,y,ex,ey in ((-15,-5,-25,-21),(10,0,12,-20),(-15,6,-32,11),(10,8,19,22)):_reptile_toes(s,(x,y,1),(ex,ey,5),light)
+        for j in range(20):s.ell((-18+j%10*4,0+j//10*6,8),(.7,.7,.5),dark)
+    elif k=='gecko':
+        s.ell((0,0,0),(8,18,5),body,angle=.30);s.ell((-7,19,0),(12,10,6),body,angle=.3)
+        for sign in (-1,1):s.eye_front(-7+sign*7,23,5,2)
+        _variable_rod(s,[(5,-14,0),(18,-24,0),(28,-15,0),(24,1,0)],[4,5,3,.2],body)
+        for p,q in [((-5,9,1),(-24,13,3)),((5,6,1),(24,15,3)),((-1,-9,1),(-17,-19,3)),((8,-5,1),(26,-8,3))]:_reptile_toes(s,p,q,light,True)
+        for j in range(20):s.ell((math.sin(j)*5,-10+j*1.4,5),(.9,1,.3),dark)
+    elif k=='frilled_lizard':
+        s.ell((0,-17,0),(7,14,5),body);s.ell((0,12,4),(9,9,7),body)
+        for j in range(32):
+            a=j*math.tau/32;b=a+math.tau/32
+            p=(math.cos(a)*28,9+math.sin(a)*26,-3+math.cos(a)*5);q=(math.cos(b)*28,9+math.sin(b)*26,-3+math.cos(b)*5)
+            s.fin([(0,10,-4),p,q],.75,light if j%4 else body);s.rod([(0,10,-2),p],.5,dark)
+        for sign in (-1,1):
+            s.eye_front(sign*5,16,10,1.5);s.rod([(sign*5,-10,1),(sign*14,-18,4),(sign*9,-24,5)],1.3,body)
+        s.rod([(0,-28,0),(-10,-36,0)],2,body)
+    elif k in ('horned_lizard','gila_monster'):
+        w=19 if k=='horned_lizard' else 15;s.ell((0,0,0),(w,22,7),body);s.ell((0,23,0),(10,9,6),body)
+        for sign in (-1,1):
+            s.eye_front(sign*6,27,5,1.4)
+            for y in (-12,11):_reptile_toes(s,(sign*w*.7,y,1),(sign*(w+9),y-7,3),light)
+        _variable_rod(s,[(0,-18,0),(0,-32,0),(8,-39,0)],[6 if k=='gila_monster' else 4,4,.2],body)
+        if k=='horned_lizard':
+            for sign in (-1,1):
+                for j in range(8):s.cone((sign*(w-1),-17+j*5,1),1.4,5,light,5,angle=-sign*1.1)
+                for j in range(3):s.cone((sign*(3+j*3),29,0),1,5+j,light,5,angle=-sign*.3)
+        else:
+            for j in range(130):
+                a=j*2.399;rr=math.sqrt((j+.5)/130);x=rr*13*math.cos(a);y=rr*20*math.sin(a)
+                s.ell((x,y,6),(1.1,1.1,.8),dark if int((y+24)/6)%2 else light)
+    elif k in ('basilisk','sailfin_lizard','thorny_devil','skink','salamander','newt'):
+        # These share no pose: profile swimmer, runner, low crawler or arched thorny body.
+        if k=='basilisk':
+            s.ell((0,0,0),(7,17,6),body,angle=-.4);s.rod([(3,11,0),(12,22,0)],4,body);s.ell((17,26,0),(10,5,5),body)
+            s.fin([(8,27,0),(10,40,0),(21,29,0)],1.3,dark);s.eye_side(20,29,4,1.3)
+            for p,q in [((-3,-8,0),(-20,-25,3)),((4,-9,0),(22,-17,3)),((1,11,0),(-11,8,3)),((6,12,0),(18,9,3))]:_reptile_toes(s,p,q,light)
+            s.rod([(-5,-11,0),(-24,-12,0),(-40,-3,0)],2.3,body)
+        else:
+            thick=8 if k=='thorny_devil' else 5;s.ell((-4,0,0),(23,thick,6),body)
+            s.ell((24,3,0),(10,6,5),body);s.eye_side(29,7,4,1.2)
+            tail=[(-25,-1,0),(-38,4,0),(-44,16,0)] if k=='salamander' else [(-25,0,0),(-40,-6,0),(-53,-2,0)]
+            _variable_rod(s,tail,[5,3,.2],body)
+            for x in (-15,12):
+                for sign in (-1,1):_reptile_toes(s,(x,sign*3,0),(x-6,sign*(14 if k!='skink' else 8),4),light)
+            if k in ('sailfin_lizard','newt'):
+                height=19 if k=='sailfin_lizard' else 10
+                for j in range(16):s.fin([(-24+j*3,4,0),(-24+j*3,height+math.sin(j*.25)*3,0),(-21+j*3,4,0)],.8,dark if j%3 else light)
+                s.ell((2,-3,5),(18,2,1),light)
+            elif k=='thorny_devil':
+                s.ell((-5,9,0),(7,7,5),body)
+                for j in range(25):s.cone((-23+j%9*6,4+j//9*3,math.sin(j)*4),1.7,6+j%3,light,5,angle=(j%3-1)*.35)
+            elif k=='salamander':
+                for j in range(25):s.ell((-23+j%12*4,math.sin(j*2.4)*4,5),(2,1.4,.6),light)
+            else:
+                for yy in (-2,2):s.rod([(-23,yy,5),(0,yy,6),(27,yy+2,4)],.7,light)
+    elif k in ('tortoise','sea_turtle','softshell'):
+        if k=='tortoise':
+            s.ell((0,4,0),(25,22,15),body);s.ell((0,-8,2),(25,3,14),light)
+            for x in (-15,14):
+                for z in (-8,8):s.ell((x,-18,z),(5,10,5),dark)
+            s.rod([(19,-6,0),(31,-5,0)],5,body);s.ell((34,-3,0),(7,5,5),light);s.eye_side(37,0,4,1.2)
+            for j in range(4):s.rod([(-20+j*13,-5,12),(-19+j*13,12,11),(-13+j*10,23,1)],.7,dark)
+        elif k=='sea_turtle':
+            s.ell((0,0,0),(15,22,8),body);s.rod([(0,17,0),(0,29,0)],4,body);s.ell((0,31,0),(6,7,5),light)
+            for sign in (-1,1):
+                s.eye_front(sign*3,33,4,1.1);s.fin([(sign*11,10,0),(sign*34,25,0),(sign*29,8,1),(sign*13,-2,0)],1.6,body)
+                s.fin([(sign*9,-15,0),(sign*22,-28,0),(sign*12,-30,0)],1.2,light)
+            for j in range(4):
+                y=-15+j*10;pts=[(6*math.cos(a),y+5*math.sin(a),7.4) for a in np.linspace(0,math.tau,7)];s.rod(pts,.75,light)
+            s.parts=_transform(s.parts,angle=.50)
+        else:
+            s.ell((0,-3,0),(25,22,3.2),body);_growth_ring(s,(0,-3,3),24,21,light,1.2)
+            s.rod([(0,15,0),(8,29,0),(18,35,0)],2.8,body);s.ell((19,36,0),(4,4,3),light);s.eye_front(20,38,2,1)
+            s.rod([(21,36,0),(27,38,0)],1,light)
+            for sign in (-1,1):
+                for y in (-15,11):_reptile_toes(s,(sign*19,y,0),(sign*31,y-2,1),light)
+    elif k=='snapping_turtle':
+        s.ell((0,-9,-4),(17,24,13),body)
+        s.fin([(-23,15,3),(0,31,2),(23,15,3),(12,-6,4),(-12,-6,4)],6,body)
+        s.ell((0,0,12),(16,6,4),ink);s.ell((0,-7,12),(13,4,5),light);s.cone((0,3,15),3,8,body,7,angle=math.pi)
+        for sign in (-1,1):s.eye_front(sign*14,19,8,1.8)
+        for j in range(25):s.cone((math.sin(j*2.4)*14,-23+j%8*4,8),1.5,4,light,5)
+    elif k in ('python','rattlesnake','sea_snake'):
+        if k=='python':
+            s.rod([(-32,2,-5),(32,2,-5)],3,_hex_rgb('#5D4E31'))
+            pts=[(-24,-23,0),(-16,-6,0),(-16,14,0),(-5,23,0),(5,12,0),(4,-9,0),(15,-22,0),(24,-10,0),(22,13,0),(13,25,0)]
+        elif k=='rattlesnake':
+            pts=[((24-i*.5)*math.cos(i*.34),-12+(24-i*.5)*math.sin(i*.34)*.5,0) for i in range(32)];pts.extend(((3,8,0),(2,22,0)))
+        else:pts=[(math.sin(j*.23)*17,j*2.3-34,0) for j in range(29)]
+        radius=4 if k=='python' else 3 if k=='rattlesnake' else 2.3
+        s.rod(pts,radius,body);head=np.array(pts[-1]);s.ell(head,(6 if k!='sea_snake' else 4,4,4),body)
+        for sign in (-1,1):s.eye_front(head[0]+sign*3,head[1]+1,3,1.1)
+        for j,q in enumerate(pts[1:-1]):
+            if j%2==0:s.ell((q[0],q[1],radius*.8),(radius*.95,1.1,.6),dark if k!='sea_snake' else light)
+        if k=='rattlesnake':
+            p=pts[0]
+            for j in range(7):s.ell((p[0]+3,p[1]+j*2.2,0),(2.3,1.5,2),light)
+        if k=='sea_snake':s.ell(pts[0],(7,10,1.2),dark)
+    elif k in ('frog','toad','tree_frog'):
+        if k=='frog':
+            s.ell((0,0,0),(12,19,8),body,angle=-.5);s.ell((9,18,0),(15,9,8),body,angle=-.3)
+            for p,q in [((-5,-12,0),(-25,-26,2)),((7,-11,0),(31,-19,2)),((1,11,0),(-18,17,3)),((13,11,0),(29,22,3))]:_reptile_toes(s,p,q,light)
+            for sign in (-1,1):s.eye_front(9+sign*9,23,6,1.8)
+        elif k=='toad':
+            s.ell((0,-5,0),(23,18,9),body);s.ell((0,12,0),(20,10,10),body)
+            for sign in (-1,1):
+                s.ell((sign*15,10,6),(5,8,3),light);s.eye_front(sign*11,20,7,1.8)
+                s.ell((sign*22,-11,0),(9,8,5),body);_reptile_toes(s,(sign*12,1,3),(sign*13,-21,6),light)
+            for j in range(70):
+                a=j*2.4;rr=math.sqrt((j+.5)/70);s.ell((math.cos(a)*20*rr,-7+math.sin(a)*14*rr,8),(1.1,1.1,.6),dark)
+        else:
+            s.rod([(-32,-23,-4),(32,26,-4)],2.3,_hex_rgb('#68562F'))
+            s.ell((0,0,0),(10,16,6),body,angle=-.5);s.ell((8,15,0),(12,8,7),body)
+            for sign in (-1,1):s.eye_front(8+sign*8,21,5,2.3)
+            for p,q in [((-4,-10,1),(-23,-7,3)),((6,-5,1),(20,-20,3)),((0,10,1),(-15,23,3)),((13,10,1),(31,20,3))]:_reptile_toes(s,p,q,light,True)
+    return s
+
+
+MINERAL_V4={
+ 'quartz':'large clear smoky hexagonal termination with small satellites and iron-rich root',
+ 'pyrite':'three sharp interpenetrating striated brass cubes, not rounded nodules',
+ 'fluorite':'purple cubic cluster with green internal cleavage cubes and dark matrix',
+ 'calcite':'two sheared honey rhombohedra with parallel cleavage edges',
+ 'gypsum':'broad translucent swallowtail twin with divergent flat blades',
+ 'aragonite':'six-armed pseudohexagonal radiating tawny crystal star',
+ 'halite':'pink cubic stepped hopper with square recessed growth terraces',
+ 'bismuth':'single large nested stepped angular hopper with iridescent oxide bands',
+ 'stibnite':'fan of long metallic grey sharply terminated prismatic needles',
+ 'magnetite':'black octahedral crystals on contrasting rusty rock matrix',
+ 'kyanite':'deep blue flat bladed crystal fan with longitudinal cleavage grooves',
+ 'malachite':'cut botryoidal mass showing multiple concentric green growth bands',
+ 'tourmaline':'large dark green trigonal fluted column with pink termination and basal striae',
+ 'beryl':'single aquamarine flat-terminated hexagonal column with smaller root crystals',
+ 'garnet':'wine-red rhombic dodecahedral crystal in pale host rock',
+ 'hematite':'dark red-black iron rose of overlapping angular tabular petals',
+ 'sulfur':'bright yellow orthorhombic bipyramid group with low sulphurous matrix',
+ 'copper':'branching twisted native copper dendrite with flat angular leaves',
+ 'azurite':'deep blue blocky rosette and sparse malachite overgrowth on earthy root',
+ 'cuprite':'ruby red octahedral crystal group growing from dark copper-bearing matrix',
+ 'chrysocolla':'rough turquoise broad crust with blue-green rounded islands and copper vein',
+ 'goethite':'brown-black stalactitic radiating fingers with ochre fracture interior',
+ 'lepidocrocite':'rust-red mica-like thin radial tabular sprays with sharp rectangular edges',
+ 'rutile':'red-brown slender knee-twinned tetragonal prisms with intersecting needle sprays',
+ 'anatase':'deep blue sharply elongated tetragonal bipyramid pair with white substrate',
+ 'brookite':'single broad reddish tabular orthorhombic crystal with dark axial growth bands',
+ 'cassiterite':'brown-black elbow twin with short tetragonal prism terminations',
+ 'sphalerite':'amber tetrahedral crystal aggregate with deep triangular cleavage and dark roots',
+ 'galena':'large sharp lead-grey cubic cleavage steps with crisp square faces',
+ 'chalcopyrite':'brass disphenoid wedge crystals with deep green oxidized crevices',
+ 'bornite':'copper red massive nugget with broad blue-purple tarnish crusts and golden fracture',
+ 'molybdenite':'stacked dark steel hexagonal flakes with layered bent edges',
+ 'wulfenite':'thin orange square tabular crystals perched on contrasting dark matrix',
+ 'vanadinite':'red flat-topped hexagonal barrels across a tan desert matrix',
+ 'celestine':'long pale-blue pointed tabular prismatic geode interior',
+ 'barite':'large honey tabular rosette with staggered broad square blades',
+ 'strontianite':'cream acicular arborescent sheaf, fine needles with red mineral root',
+ 'smithsonite':'blue-green botryoidal cluster on dark fractured substrate',
+ 'rhodochrosite':'pink rhombohedral stair cluster with white growth bands',
+ 'dioptase':'short deep emerald six-sided prisms on chalky fractured white host',
+ 'apatite':'two blue-green hexagonal barrels with pale calcite root',
+ 'scheelite':'orange tetragonal bipyramid growing from dark chlorite matrix',
+}
+_MINERAL_ART={
+ 'quartz':('6B9EAA','B4D0CA','8F653C'),'pyrite':('B79329','D8B947','4E492C'),
+ 'fluorite':('7550B1','3E987A','3F445D'),'calcite':('C3963F','E1BC62','7F6540'),
+ 'gypsum':('9AAFA5','D7CE9F','786849'),'aragonite':('B38142','D0AA65','66513C'),
+ 'halite':('C97891','E3B6AD','965469'),'bismuth':('38958B','A9519D','CBA13E'),
+ 'stibnite':('52646F','809498','2F414C'),'magnetite':('253F47','55747A','A56535'),
+ 'kyanite':('245C9B','4E9BBD','233F60'),'malachite':('13875A','53B75D','153F3F'),
+ 'tourmaline':('226B53','C15D8F','142E38'),'beryl':('2D9CA5','8AC7B8','4A7070'),
+ 'garnet':('9F2D4E','C35B5C','AC9C73'),'hematite':('3F3944','9E4A43','262D39'),
+ 'sulfur':('DDBB24','EFCE47','A58B32'),'copper':('B76A37','4F8B72','D9A35A'),
+ 'azurite':('2054A5','1C916E','8C6946'),'cuprite':('AE2445','D36552','344D46'),
+ 'chrysocolla':('15989D','247BB0','A07843'),'goethite':('61493A','AE7E36','2D3940'),
+ 'lepidocrocite':('AF4F37','D08745','5C3E3C'),'rutile':('9B4332','CF7D3B','654130'),
+ 'anatase':('24558B','5A9CA9','B9BA98'),'brookite':('97572E','CB8D40','493D3E'),
+ 'cassiterite':('65503B','A57B42','292E39'),'sphalerite':('BB852D','E2AC3D','60442A'),
+ 'galena':('425C70','839AA3','2B3C4D'),'chalcopyrite':('B89C2B','D9B54F','266D62'),
+ 'bornite':('AC5F3C','3559AA','9D4FA4'),'molybdenite':('385A72','638898','283C51'),
+ 'wulfenite':('DB8130','E9AF4C','665744'),'vanadinite':('BA4730','D77E39','AD9559'),
+ 'celestine':('468DA9','98C6C2','756751'),'barite':('BA9148','D5B568','80653F'),
+ 'strontianite':('C6B574','DCCB8E','A15940'),'smithsonite':('279F91','70BAA1','3B625B'),
+ 'rhodochrosite':('C45285','E0A2AA','8F4762'),'dioptase':('168B66','49B176','B6B795'),
+ 'apatite':('2B8B8F','63B8A4','BCA66B'),'scheelite':('CE8D2D','E3B548','365D50')}
+for _k,_p in _MINERAL_ART.items():COLORS[_k]='#'+_p[0]
+
+def _mineral_hull(points):
+    # Flat face normals preserve actual polyhedral habits and sharp cleavage.
+    p=np.asarray(points,float);facets={};n=len(p)
+    for a in range(n):
+        for b in range(a+1,n):
+            for c in range(b+1,n):
+                norm=np.cross(p[b]-p[a],p[c]-p[a]);ll=np.linalg.norm(norm)
+                if ll<1e-7:continue
+                norm/=ll;dist=(p-p[a])@norm
+                if not (max(dist)<1e-6 or min(dist)>-1e-6):continue
+                if np.dot(norm,p[a]-p.mean(0))<0:norm=-norm
+                ids=tuple(np.where(abs((p-p[a])@norm)<1e-6)[0]);facets[ids]=norm
+    vv=[];ix=[]
+    for ids,norm in facets.items():
+        pts=p[list(ids)];center=pts.mean(0);u=pts[0]-center;u/=np.linalg.norm(u);v=np.cross(norm,u)
+        order=np.argsort(np.arctan2((pts-center)@v,(pts-center)@u));pts=pts[order];base=len(vv)
+        vv.extend([(*q,*norm) for q in pts])
+        for j in range(1,len(pts)-1):ix.extend((base,base+j,base+j+1))
+    return np.asarray(vv,dtype='f4'),np.asarray(ix,dtype='u4')
+
+def _crystal(s,pos,w,h,sides,tint,habit='prism',angle=0):
+    if habit=='rhombo':
+        pts=[(x+w*.5*y/h,y,z) for x in (-w,w) for y in (0,h) for z in (-w,w)];mesh=_mineral_hull(pts)
+    elif habit=='tetra':mesh=_mineral_hull([(w,h,w),(-w,h,-w),(-w,0,w),(w,0,-w)])
+    elif habit=='garnet':mesh=_mineral_hull([(x*w,y*w,z*w) for x in (-1,1) for y in (-1,1) for z in (-1,1)]+[(2*w,0,0),(-2*w,0,0),(0,2*w,0),(0,-2*w,0),(0,0,2*w),(0,0,-2*w)])
+    elif habit=='bipyramid':mesh=lathe([(0,0),(w,h*.48),(0,h)],sides,smooth=False)
+    else:mesh=lathe([(0,0),(w,0),(w,h*.78),(0,h)] if habit=='point' else [(0,0),(w,0),(w,h),(0,h)],sides,smooth=False)
+    s.add(_transformed(mesh,pos,angle=angle),tint,metal=.12,rough=.46)
+
+def mineral_composition_v4(spec,color):
+    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _MINERAL_ART[k]))
+    # Exposed matrix is deliberately subordinate and dark, not a white plinth.
+    matrix=k in ('magnetite','garnet','cuprite','azurite','chrysocolla','anatase','wulfenite','vanadinite','dioptase','scheelite','smithsonite')
+    if matrix:
+        for j,(x,z) in enumerate(((-12,-4),(8,-5),(-5,10),(14,9))):s.add(_transformed(box((19,7+j%2*2,15),1.2,3),(x,-16+j%2,z),angle=j*.5),dark,rough=.85)
+    if k in ('quartz','beryl','tourmaline','apatite','dioptase','vanadinite','celestine','scheelite','anatase','cuprite','magnetite'):
+        if k=='quartz':
+            _crystal(s,(0,-23,0),10,47,6,body,'point',.13)
+            for x,z,h in ((-15,0,27),(13,6,22),(-4,-10,19)):_crystal(s,(x,-22,z),5,h,6,light,'point',x*.01)
+        elif k=='beryl':
+            _crystal(s,(-3,-25,0),12,49,6,body);_crystal(s,(13,-24,8),5,20,6,light)
+            for j in range(8):s.rod([(-12+j*3,-23,10),(-12+j*3,20,10)],.3,light)
+        elif k=='tourmaline':
+            _crystal(s,(0,-27,0),11,49,3,body);_crystal(s,(0,17,0),11,7,3,light)
+            for j in range(12):
+                a=j*math.tau/12;s.rod([(10*math.cos(a),-25,10*math.sin(a)),(10*math.cos(a),16,10*math.sin(a))],.4,dark)
+        elif k in ('apatite','dioptase','vanadinite'):
+            configs={'apatite':[(-10,-20,0,10,35),(11,-19,3,8,27)],'dioptase':[(-15,-13,0,6,17),(0,-12,4,8,23),(14,-12,0,5,15)],'vanadinite':[(-15,-11,0,7,17),(0,-10,0,8,21),(14,-10,1,7,15),(-2,-11,13,5,14)]}[k]
+            for x,y,z,w,h in configs:_crystal(s,(x,y,z),w,h,6,body)
+        elif k=='celestine':
+            for j in range(9):_crystal(s,((j-4)*5,-22,math.sin(j)*6),3,27+14*math.cos(j*.7),4,body,'point',(j-4)*.12)
+        elif k in ('anatase','scheelite'):
+            _crystal(s,(-5,-14,0),11,38,4,body,'bipyramid',-.16)
+            if k=='anatase':_crystal(s,(14,-12,5),6,23,4,light,'bipyramid',.35)
+        else:
+            for j,(x,z,w) in enumerate(((-13,0,9),(6,0,12),(15,12,6))):_crystal(s,(x,-13,z),w,w*1.8,4,body,'bipyramid',j*.3)
+    elif k in ('pyrite','fluorite','galena','halite','bismuth'):
+        if k in ('halite','bismuth'):
+            for j in range(8):
+                size=39-j*4;yy=-20+j*4
+                tint=(body,light,dark,light)[j%4] if k=='bismuth' else body if j%2 else light
+                for dx,dz,ww,dd in ((0,-size/2,size,2.3),(0,size/2,size,2.3),(-size/2,0,2.3,size),(size/2,0,2.3,size)):
+                    s.add(_transformed(box((ww,3,dd),.05,1),(dx,yy,dz)),tint,metal=.2,rough=.43)
+        else:
+            cfg={'pyrite':[(-12,-15,0,23,.15),(10,-7,1,21,-.3),(1,10,-1,16,.3)],'fluorite':[(-12,-13,0,26,.1),(12,-1,-3,22,.15),(5,-14,13,14,-.15)],'galena':[(0,-12,0,34,0),(-14,9,0,16,0),(15,-4,12,15,0)]}[k]
+            for j,(x,y,z,w,a) in enumerate(cfg):
+                s.add(_transformed(box((w,w,w),.08,1),(x,y,z),angle=a),body if j!=2 else light,metal=.2,rough=.48)
+                if k in ('pyrite','galena'):
+                    for q in range(7):s.rod([(x-w*.4+q*w*.13,y-w*.4,z+w*.51),(x-w*.4+q*w*.13,y+w*.4,z+w*.51)],.18,dark)
+    elif k in ('calcite','rhodochrosite'):
+        for j,(x,y,z) in enumerate(((-10,-22,0),(12,-12,2),(4,7,-1))):
+            _crystal(s,(x,y,z),10 if j<2 else 7,22,4,body,'rhombo',j*.17)
+            if k=='rhodochrosite':
+                for t in (.3,.6):s.rod([(x-9+5*t,y+22*t,z+10),(x+9+5*t,y+22*t,z+10)],.8,light)
+    elif k=='garnet':_crystal(s,(0,0,0),13,25,12,body,'garnet')
+    elif k in ('gypsum','kyanite','stibnite','aragonite','rutile','strontianite'):
+        n={'gypsum':2,'kyanite':5,'stibnite':11,'aragonite':6,'rutile':5,'strontianite':24}[k]
+        for j in range(n):
+            a=(j-(n-1)/2)*(.38 if n<12 else .065);h=40+(j%3-1)*5
+            width=9 if k=='gypsum' else 5 if k=='kyanite' else 1.3 if k=='strontianite' else 2.4
+            mesh=lathe([(0,0),(width,0),(width,h*.85),(0,h)],4 if k!='aragonite' else 6,smooth=False)
+            mesh=_transformed(mesh,((j-(n-1)/2)*1.6,-22,0),(.22 if k in ('gypsum','kyanite') else 1,1,1),a)
+            s.add(mesh,body if j%3 else light,metal=.10,rough=.48)
+            if k=='kyanite':s.rod([((j-2)*3,-20,3),((j-2)*7,15,3)],.3,dark)
+        if k=='rutile':
+            _crystal(s,(10,-8,1),3,32,4,light,'point',-.9)
+    elif k in ('malachite','smithsonite','chrysocolla','goethite','bornite'):
+        for j in range(14 if k!='bornite' else 7):
+            a=j*2.399;rr=17*math.sqrt((j+.5)/14);x=math.cos(a)*rr;y=math.sin(a)*rr*.7;z=math.sin(j)*3
+            if k=='goethite':
+                _variable_rod(s,[(x,-22,z),(x,-4,z),(x,y+17,z)],[3.5,4,2],body);s.ell((x,y+17,z),(2.5,3,2.5),dark)
+            else:
+                rad=8 if k!='bornite' else 13;s.ell((x,y,z),(rad,rad*.8,rad*.65),body if j%3 else light)
+                if k=='malachite':
+                    for rr2 in (rad*.4,rad*.7):_growth_ring(s,(x,y,z+rad*.62),rr2,rr2*.8,light if rr2>rad*.5 else dark,.75)
+                elif k=='bornite':s.ell((x+2,y+3,z+rad*.5),(rad*.65,rad*.4,1.5),light if j%2 else dark)
+                elif k=='chrysocolla':s.rod([(x-4,y,z+5),(x,y+4,z+6),(x+4,y+2,z+5)],.65,dark)
+    elif k in ('hematite','azurite','lepidocrocite','molybdenite','barite','wulfenite'):
+        n=13 if k!='wulfenite' else 6
+        for j in range(n):
+            a=j*2.399;rr=5+math.sqrt(j)*3;x=math.cos(a)*rr;y=math.sin(a)*rr;z=-j*.5
+            if k=='molybdenite':
+                s.add(_transformed(lathe([(0,0),(17-j*.4,0),(17-j*.4,1.5),(0,1.5)],6,False),(j*.5-3,-18+j*3,0),angle=j*.13),body if j%3 else light,metal=.2,rough=.45)
+            else:
+                w=14 if k in ('hematite','barite') else 10;h=17 if k!='wulfenite' else 19
+                s.add(_transformed(box((w,h,1.5 if k!='azurite' else 5),.08,1),(x,y,z),angle=a),body if j%4 else light,metal=.1,rough=.5)
+                if k=='wulfenite':s.rod([(x,y-h*.45,z+1),(x+w*.4,y-h*.45,z+1),(x+w*.4,y+h*.4,z+1)],.35,light)
+    elif k in ('sulfur','sphalerite','chalcopyrite'):
+        for j in range(7):
+            a=j*2.399;rr=math.sqrt(j)*6;_crystal(s,(math.cos(a)*rr,-18+j%3*5,math.sin(a)*rr),8+j%3,20+j%2*8,4,body if j%3 else light,'bipyramid' if k=='sulfur' else 'tetra',j*.3)
+    elif k=='copper':
+        for j in range(8):
+            a=j*2.399;end=(math.cos(a)*23,-10+j*5,math.sin(a)*10)
+            s.rod([(0,-23,0),(math.cos(a)*10,-8+j*2,0),end],1.6,body)
+            for sign in (-1,1):s.fin([end,(end[0]+sign*8,end[1]+8,end[2]),(end[0]+sign*5,end[1]-1,end[2])],1,light if j%3==0 else body)
+    elif k=='brookite':
+        points=[(-14,-25,-4),(14,-25,-4),(18,13,-3),(9,26,0),(-9,26,0),(-18,13,-3),(-14,-25,4),(14,-25,4),(18,13,3),(9,26,3),(-9,26,3),(-18,13,3)]
+        s.add(_mineral_hull(points),body)
+        for x in (-9,-5,0,5,9):s.rod([(x,-23,4.2),(x,19,4.2)],.55,dark)
+    elif k=='cassiterite':
+        _crystal(s,(-10,-23,0),11,36,4,body,'point',.52);_crystal(s,(12,-10,0),11,36,4,light,'point',-.52)
+    return s
+
+FISH_V4={
+ 'basking_shark':'head-on conical open feeding mouth with gill rakers and tapered dark body',
+ 'thresher_shark':'curved whole body with upper caudal lobe as long as torso',
+ 'goblin_shark':'side head study with long flattened rostrum and protrusible toothed jaw',
+ 'frilled_shark':'long folded eel-like body with six red frilled gill slits and terminal fins',
+ 'chimaera':'front-heavy high head and large pectoral wings, single tall dorsal spine and whip tail',
+ 'bichir':'long armoured body, independent dorsal finlets and paired lobed pectorals',
+ 'lungfish':'coiled thick trunk, thin filamentous paired fins and continuous dorsal tail',
+ 'mudskipper':'front perched stance on weight-bearing pectoral fins and protruding paired turret eyes',
+ 'hatchetfish':'deep silver abdominal keel, tiny back and upward eye, long delicate trailing fins',
+ 'elephantnose_fish':'vertical-turn profile with downturned electric trunk, high back and caudal peduncle',
+ 'knifefish':'arched knife-shaped trunk with one continuous long ventral fin and narrow tail',
+ 'stonefish':'front rocky warty head and upward mouth, tall venomous dorsal spines',
+ 'batfish':'broad flattened disc with distinct walking limb fins and protruding red lips',
+ 'trumpetfish':'upright compressed stalk body with long tubular snout and tiny caudal fins',
+ 'cornetfish':'long diagonal filament body with huge thin snout and forked whip caudal extension',
+ 'gurnard':'spread bright blue-rimmed wing fins and six separate walking pectoral rays',
+ 'ribbon_eel':'tall flowing S ribbon with yellow dorsal edging and flared nasal leaflets',
+ 'paddlefish':'front-oblique long flattened paddle rostrum, wide mouth, barbels and deeply forked tail',
+}
+_FISH_V4_COLOR={'basking_shark':'42676A','thresher_shark':'315579','goblin_shark':'B66A89','frilled_shark':'5C6563','chimaera':'6F8E91','bichir':'858C36','lungfish':'7E6C46','mudskipper':'8D7540','hatchetfish':'78ADC5','elephantnose_fish':'4D5464','knifefish':'334369','stonefish':'A47455','batfish':'BA744F','trumpetfish':'D7AC3D','cornetfish':'44978B','gurnard':'B85C3A','ribbon_eel':'1E76AA','paddlefish':'477A91'}
+for _k,_v in _FISH_V4_COLOR.items():COLORS[_k]='#'+_v
+
+def fish_composition_v4(spec,color):
+    k=spec.key;s=Sculpture(color);pale=_hex_rgb('#D1D6AD');ink=_hex_rgb('#192C38');red=_hex_rgb('#B75053');gold=_hex_rgb('#E6BD39')
+    if k=='basking_shark':
+        s.ell((0,-4,-4),(17,27,12),color)
+        # The conical mouth is an annular open funnel, clearly readable head-on.
+        s.add(_transformed(lathe([(13,0),(17,6),(15,15),(12,14),(11,5),(4,0)],36),(0,12,7),angle=math.pi/2),pale)
+        s.ell((0,16,19),(11,12,1),ink)
+        for j in range(15):
+            a=j*2*math.pi/15;s.rod([(math.cos(a)*11,16+math.sin(a)*12,20),(math.cos(a)*7,16+math.sin(a)*8,21)],.35,pale)
+        for sign in (-1,1):
+            s.eye_front(sign*14,25,11,1.3);s.fin([(sign*13,0,0),(sign*29,-13,1),(sign*9,-8,0)],1.2,color)
+            for j in range(5):s.rod([(sign*(13+j*.4),3-j*2,8),(sign*17,-3-j*2,5)],.7,ink)
+        s.fin([(-3,-26,0),(-16,-35,0),(0,-31,0),(12,-33,0),(5,-25,0)],1.3,color)
+    elif k=='thresher_shark':
+        _side_fish(s,34,7,5,color,pale,color,tail=2)
+        _variable_rod(s,[(-30,0,0),(-36,12,0),(-28,28,0),(-10,38,0)],[4,3,1.7,.1],color)
+        s.fin([(-28,-1,0),(-38,-10,0),(-30,-7,0)],1.1,color)
+        s.fin([(-4,4,0),(0,17,0),(5,6,0)],1.1,color)
+    elif k=='goblin_shark':
+        s.ell((-7,5,0),(21,13,10),color)
+        s.fin([(0,13,5),(37,15,1),(28,10,0),(-1,7,5)],2.4,color)
+        s.ell((16,-5,8),(18,4,5),_hex_rgb('#CF9296'),angle=-.20)
+        s.rod([(2,0,13),(17,-5,14),(32,-3,9)],1.8,pale)
+        for j in range(11):s.cone((6+j*2.2,-5+j*.17,14),.5,3.5,pale,6)
+        s.eye_side(-1,13,9,1.6)
+        for j in range(5):s.rod([(-21+j*2,5,8),(-24+j*2,-3,7)],.55,red)
+    elif k in ('frilled_shark','lungfish','ribbon_eel'):
+        pts=[(-13,-29,0),(-22,-16,0),(-7,-3,0),(12,5,0),(20,18,0),(13,29,0)]
+        radii=[.6,3,5,6,6.5,7] if k!='ribbon_eel' else [.3,1.7,2.2,2.7,3,3.8]
+        _variable_rod(s,pts,radii,color);s.ell((11,30,0),(8,5,5),color);s.eye_side(14,32,4,1.1)
+        if k=='ribbon_eel':
+            s.rod([(x,y+4,z) for x,y,z in pts],.9,gold)
+            for sign in (-1,1):s.fin([(13,31,sign*2),(23,38,sign*3),(17,29,sign*3)],.65,gold)
+            s.ell((18,29,3),(5,1,2),ink)
+        elif k=='frilled_shark':
+            for j in range(6):s.rod([(14+j*.8,17+j*1.6,4),(20+j*.5,16+j*1.6,3)],.75,red)
+            for j in range(7):s.cone((7+j*1.3,27,4.6),.35,2,pale,5)
+            s.fin([(-13,-28,0),(-26,-31,1),(-22,-17,0)],1.1,color)
+        else:
+            for x,y in ((10,16),(-4,-3)):
+                for sign in (-1,1):s.rod([(x,y,sign*2),(x+sign*17,y-7,sign*5),(x+sign*20,y-19,sign*3)],.7,pale)
+            for j in range(24):s.ell((math.sin(j)*4+2,6+j*.7,5),(.6,.4,.3),ink)
+    elif k=='chimaera':
+        s.ell((7,9,0),(13,18,10),color);s.ell((11,22,2),(10,9,8),pale)
+        for sign in (-1,1):
+            s.eye_front(sign*7,24,8,2);s.fin([(sign*10,13,0),(sign*31,-1,0),(sign*22,-12,1),(sign*5,0,0)],1.4,color)
+        _variable_rod(s,[(0,0,0),(-7,-18,0),(-16,-33,0),(-27,-38,0)],[8,4,1.6,.1],color)
+        s.fin([(-1,12,-1),(-10,35,-1),(-12,18,0)],1.1,ink)
+        s.rod([(-6,20,0),(-9,38,0)],.7,pale)
+    elif k=='bichir':
+        _variable_rod(s,[(-33,-4,0),(-18,-1,0),(0,1,0),(21,2,0)],[1.7,5,6,6],color)
+        s.ell((24,3,0),(10,5,5),color);s.eye_side(29,5,4,1.1)
+        for j in range(10):s.fin([(-25+j*4,3,0),(-23+j*4,12,0),(-20+j*4,3,0)],.7,gold)
+        for sign in (-1,1):s.ell((12,-4,sign*5),(6,3,5),pale,angle=sign*.4)
+        s.fin([(-31,-3,0),(-40,3,0),(-40,-8,0),(-31,-7,0)],1.2,color)
+        for j in range(45):s.ell((-24+j%15*3,-2+j//15*2,4),(.7,.5,.3),ink)
+    elif k=='mudskipper':
+        s.ell((0,-7,0),(17,13,10),color);s.ell((0,8,3),(15,10,10),color)
+        for sign in (-1,1):
+            s.ell((sign*8,19,3),(4,6,5),gold);s.eye_front(sign*8,20,7,2.5)
+            s.rod([(sign*13,-2,3),(sign*22,-13,6),(sign*28,-15,9)],2.6,color)
+            s.fin([(sign*21,-12,5),(sign*32,-14,11),(sign*29,-19,9),(sign*19,-16,5)],1.2,gold)
+        s.rod([(-8,5,12),(0,3,14),(8,5,12)],.7,ink)
+        s.rod([(-4,-16,-3),(-20,-23,-4),(-31,-19,-4)],4,color)
+        s.fin([(-15,-20,-3),(-23,-31,-4),(-32,-25,-4)],1,color)
+    elif k=='hatchetfish':
+        s.fin([(-18,12,0),(12,14,0),(23,6,0),(7,-22,0),(-14,-16,0)],4,color)
+        s.eye_side(13,13,4,3);s.ell((21,12,2),(4,1.5,2),ink)
+        s.fin([(-15,8,0),(-28,16,0),(-27,5,0)],.7,pale)
+        for j in range(4):s.rod([(-3+j*4,-15,1),(-9+j*3,-34,1)],.4,pale)
+        for j in range(7):s.ell((-12+j*4,-13+abs(3-j),4.1),(.8,.8,.4),gold)
+    elif k=='elephantnose_fish':
+        s.ell((-3,2,0),(14,24,7),color,angle=-.24);s.ell((7,20,0),(9,9,7),color)
+        _variable_rod(s,[(13,18,3),(21,9,4),(21,-4,4),(13,-12,4)],[3,2,1.3,.6],pale)
+        s.eye_side(10,25,6,1.4);s.rod([(-10,-16,0),(-21,-29,0)],3,color)
+        s.fin([(-21,-27,0),(-31,-26,0),(-28,-36,0),(-19,-31,0)],1,pale)
+        s.fin([(-12,3,0),(-22,-5,0),(-17,-16,0)],.9,color)
+    elif k=='knifefish':
+        s.fin([(-34,2,0),(-19,10,0),(7,13,0),(27,8,0),(30,1,0),(10,-5,0),(-22,-8,0)],4,color)
+        s.eye_side(24,9,4,1.4)
+        for j in range(24):
+            x=-29+j*2.25;y=-7+math.sin(j*.25)*2
+            s.fin([(x,y,0),(x+1,y-8-math.sin(j*.2)*3,0),(x+3,y-7,0),(x+2,y,0)],.6,_hex_rgb('#657BA6'))
+        s.rod([(-34,2,0),(-44,-5,0)],1.4,pale)
+    elif k=='stonefish':
+        s.ell((0,-5,0),(26,17,15),color);s.ell((0,0,10),(21,11,8),_hex_rgb('#80594C'))
+        for sign in (-1,1):s.ell((sign*13,11,8),(5,6,4),color);s.eye_front(sign*13,13,11,1.8)
+        s.rod([(-12,2,17),(0,6,19),(12,2,17)],1.9,ink)
+        for j in range(11):s.cone((-22+j*4.4,10,0),1.7,8+j%3*3,color,7)
+        for j in range(45):
+            a=j*2.399;s.ell((math.cos(a)*22,math.sin(a*1.3)*12,10+math.sin(a)*5),(2.3,2,2),pale if j%5==0 else color)
+        for sign in (-1,1):s.fin([(sign*15,-8,0),(sign*34,-15,3),(sign*25,-20,4)],1.5,color)
+    elif k=='batfish':
+        s.fin([(-24,-1,0),(-16,21,0),(0,29,0),(16,21,0),(24,-1,0),(9,-19,0),(-9,-19,0)],4,color)
+        for sign in (-1,1):
+            s.eye_front(sign*8,17,5,1.8);s.rod([(sign*17,-6,0),(sign*27,-16,3),(sign*31,-23,4)],2.3,pale)
+            s.fin([(sign*26,-18,2),(sign*35,-22,5),(sign*27,-26,4)],1.2,color)
+        s.ell((0,8,5),(7,2.4,2.2),red);s.rod([(0,-16,0),(0,-32,0)],3,color)
+    elif k in ('trumpetfish','cornetfish'):
+        pts=[(-7,-33,0),(-2,-15,0),(3,4,0),(7,25,0)] if k=='trumpetfish' else [(-37,-17,0),(-18,-7,0),(4,4,0),(29,18,0)]
+        _variable_rod(s,pts,[2,3.2,2.2,1.5],color)
+        s.ell(pts[-1],(3,3,2.5),pale);s.eye_side(pts[2][0]+1,pts[2][1]+1,2,1.0)
+        x,y,z=pts[0];s.fin([(x,y,0),(x-9,y-9,0),(x+2,y-6,0),(x+6,y-12,0),(x+2,y+2,0)],1,color)
+        if k=='cornetfish':s.rod([(x-5,y-5,0),(x-18,y-7,0)],.45,gold)
+        for sign in (-1,1):s.fin([(pts[1][0],pts[1][1],0),(pts[1][0]+sign*8,pts[1][1]+2,1),(pts[1][0]+sign*4,pts[1][1]-4,0)],.6,pale)
+    elif k=='gurnard':
+        s.ell((0,2,0),(8,22,6),color);s.ell((0,20,2),(10,9,7),color)
+        for sign in (-1,1):
+            s.eye_front(sign*6,25,6,1.6)
+            s.fin([(sign*6,9,0),(sign*33,11,0),(sign*31,-11,0),(sign*17,-19,0),(sign*5,-7,0)],1.2,_hex_rgb('#255D85'))
+            s.rod([(sign*33,11,1),(sign*31,-11,1),(sign*17,-19,1)],1.1,_hex_rgb('#29A6BA'))
+            for j in range(5):s.rod([(sign*7,7,1),(sign*(15+j*4),-15+j*4,1)],.5,gold)
+            for j in range(3):s.rod([(sign*8,12-j*3,2),(sign*(17+j*3),-1-j*6,5)],.8,color)
+        s.fin([(-2,-19,0),(-10,-31,0),(10,-31,0),(2,-19,0)],1,color)
+    elif k=='paddlefish':
+        s.ell((0,-5,0),(12,22,8),color);s.ell((0,12,1),(13,10,8),color)
+        s.fin([(-7,15,5),(-9,40,4),(0,46,4),(9,40,4),(7,15,5)],2.6,pale)
+        s.ell((0,12,9),(9,3,1),ink)
+        for sign in (-1,1):
+            s.eye_front(sign*11,17,5,1.2);s.fin([(sign*9,2,0),(sign*26,-11,0),(sign*9,-7,0)],1.2,color)
+            s.rod([(sign*5,21,7),(sign*6,16,10)],.5,pale)
+        s.fin([(-3,-25,0),(-18,-38,0),(0,-31,0),(13,-35,0),(3,-25,0)],1.3,color)
+    return s
+
+
+MARINE_V4={
+ 'sea_anemone':'broad oral disc with three concentric ranks of individually tapered waving tentacles and folded muscular column',
+ 'brain_coral':'hemispherical hard coral skeleton with continuous convoluted valley and ridge maze',
+ 'staghorn_coral':'three-dimensional dichotomous antler branches, blunt white growing tips and side corallites',
+ 'sea_fan':'wide upright red reticulate fan with connected crossing branches and a short basal holdfast',
+ 'tube_sponge':'three unequal open hollow purple tubes with gold pore walls and visible recessed central cavities',
+ 'nudibranch':'low blue gastropod with orange-edged undulating mantle, front rhinophores and rear branching gill crown',
+ 'basket_star':'central disc and five repeatedly bifurcating curled branched arms, open basket-like silhouette',
+ 'feather_star':'raised central cup with ten curved pinnate arms and grasping basal cirri',
+ 'sea_pen':'upright pink axial stalk with ranked feather-like polyp-bearing pinnae and buried peduncle',
+ 'sea_pansy':'flat kidney-shaped purple colonial disc with central stalk and distinct tiny raised polyps',
+ 'sea_pork':'orange lobed encrusting ascidian colony with repeated stellate siphon apertures',
+ 'sea_squirt':'single asymmetrical leathery tunic with a tall oral siphon and shorter lateral atrial siphon',
+ 'salp':'curved chain of transparent barrel zooids with separate transverse muscle bands and orange gut nuclei',
+ 'pyrosome':'large open tubular colony with visible central lumen and dense separate zooid apertures',
+ 'venus_girdle':'long undulating flattened ribbon comb jelly with continuous twin comb-row margins',
+ 'spanish_dancer':'broad red swimming nudibranch with strongly folded skirt margin and central feather gill crown',
+ 'sea_hare':'crouched purple sea slug with folded parapodia, long rabbit-ear rhinophores and broad head tentacles',
+ 'chiton':'elongate oval mollusc with eight overlapping transverse shell plates and granular girdle',
+ 'shipworm':'long vermiform bivalve within opened wood tunnel, reduced boring valves at head and paired posterior siphons',
+ 'goose_barnacle':'three flexible orange stalks with five distinct pale shell plates and visible feeding cirri',
+ 'acorn_barnacle':'cluster of six ridged conical shells with dark opercular apertures and hinged central plates',
+ 'mantis_shrimp':'curved segmented body with stalked compound eyes, massive folded striking clubs and broad uropod fan',
+ 'isopod':'flattened giant isopod with seven overlapping broad tergites, fourteen walking legs and pleotelson',
+}
+_MARINE_V4_ART={
+ 'sea_anemone':('A54195','E38246','2C8B87'),'brain_coral':('3A9978','B5B848','255B65'),
+ 'staghorn_coral':('C46B39','E5B86B','8F4B38'),'sea_fan':('BE3D50','E17A5B','71364E'),
+ 'tube_sponge':('7A45A5','C79640','372A62'),'nudibranch':('256EB4','E6A535','173C70'),
+ 'basket_star':('874DA8','D6A75C','4A3982'),'feather_star':('9F3F72','D67A43','523E76'),
+ 'sea_pen':('BD5B87','E3A074','6F3D74'),'sea_pansy':('6D4DA1','AD72B1','D6AF57'),
+ 'sea_pork':('C87B32','E7AA49','8B4B30'),'sea_squirt':('B17C3D','D5AC57','5F5C3A'),
+ 'salp':('2B91A5','8BC7B8','D68B3D'),'pyrosome':('B65B9C','DF9BB8','714F9F'),
+ 'venus_girdle':('1F93B3','795EB7','E1B95B'),'spanish_dancer':('C9324D','EE8B65','6A3873'),
+ 'sea_hare':('855297','BE7D97','563D73'),'chiton':('5B6E5A','B88746','324C55'),
+ 'shipworm':('C9B477','886137','E2D0A0'),'goose_barnacle':('C67B3F','D7C390','506D79'),
+ 'acorn_barnacle':('A69765','D6C58E','42605C'),'mantis_shrimp':('269B86','D87336','4E58A4'),
+ 'isopod':('596F82','9AA48C','35435D')}
+for _k,_p in _MARINE_V4_ART.items():COLORS[_k]='#'+_p[0]
+
+def marine_composition_v4(spec,color):
+    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _MARINE_V4_ART[k]));ink=_hex_rgb('#1B3240')
+    if k=='sea_anemone':
+        s.add(lathe([(0,-20),(11,-20),(13,-8),(17,0),(18,4),(0,4)],32),dark)
+        s.ell((0,4,0),(19,2,19),body);s.ell((0,6,0),(5,.7,4),ink)
+        for j in range(48):
+            a=j*2.399;rr=7+j%3*5;h=11+j%7*2
+            pts=[(math.cos(a)*rr,5,math.sin(a)*rr),(math.cos(a)*(rr+4),5+h*.6,math.sin(a)*(rr+4)),(math.cos(a+.15)*(rr+2),5+h,math.sin(a+.15)*(rr+2))]
+            _variable_rod(s,pts,[1.4,1,.15],body if j%3 else light)
+    elif k=='brain_coral':
+        s.ell((0,-4,0),(25,19,21),dark)
+        for j in range(10):
+            z=(j-4.5)*4.0;limit=24*math.sqrt(max(.05,1-(z/22)**2));pts=[]
+            for x in np.linspace(-limit,limit,55):
+                zz=z+math.sin(x*.65+j)*1.4;yy=-4+19*math.sqrt(max(.02,1-(x/26)**2-(zz/23)**2))
+                pts.append((x,yy,zz))
+            s.rod(pts,1.2,body);s.rod([(x,y+.4,z+.65) for x,y,z in pts],.35,light)
+        s.parts=_b03_tilt(s.parts,.60)
+    elif k=='staghorn_coral':
+        def br(p,vec,rr,depth):
+            q=np.array(p)+np.array(vec);s.rod([p,q],rr,body)
+            if depth:
+                for sign in (-1,1):br(q,(vec[0]*.3+sign*7,vec[1]*.7,vec[2]*.4+sign*4),rr*.63,depth-1)
+            else:s.ell(q,(rr,rr*1.2,rr),light)
+        for x,z in ((-9,-3),(7,0),(0,9)):br((x,-25,z),(x*.3,22,z*.4),2.8,3)
+    elif k=='sea_fan':
+        s.rod([(0,-30,0),(0,-14,0)],2.5,dark)
+        for j in range(11):
+            x=(j-5)*4.6;y=-14;endY=25-abs(j-5)*2
+            pts=[(0,-14,0),(x*.6,0,math.sin(j)*2),(x,endY,math.sin(j)*3)];s.rod(pts,1.0,body)
+        for row in range(8):
+            yy=-8+row*4.5;span=17+5*math.sin(row*.4)
+            s.rod([(x,yy+2*math.sin(x*.3+row),math.sin(x*.2)*2) for x in np.linspace(-span,span,35)],.65,body if row%3 else light)
+    elif k=='tube_sponge':
+        for x,y,z,rr,hh in ((-15,-22,-1,8,34),(4,-23,0,10,49),(18,-21,9,7,27)):
+            s.add(_transformed(lathe([(rr*.6,0),(rr,0),(rr*1.15,hh),(rr*.75,hh),(rr*.62,5)],28),(x,y,z)),body)
+            C.ring(s,(x,y+hh,z),rr*.94,rr*.94,1.0,'xz',light)
+            s.ell((x,y+5,z),(rr*.58,.5,rr*.58),ink)
+            for j in range(12):
+                a=j*2.4;s.ell((x+math.cos(a)*rr,y+8+j%6*4,z+math.sin(a)*rr),(.5,.7,.5),light)
+    elif k in ('nudibranch','spanish_dancer','sea_hare'):
+        if k=='sea_hare':
+            s.ell((-4,-4,0),(22,14,13),body);s.ell((18,4,1),(12,9,8),body)
+            for sign in (-1,1):
+                s.fin([(-19,1,sign*9),(-12,19,sign*8),(4,15,sign*9),(15,1,sign*8)],1.8,light)
+                _variable_rod(s,[(20,8,sign*4),(22,22,sign*5),(16,28,sign*6)],[2.4,1.7,.3],body)
+                s.rod([(25,3,sign*5),(35,9,sign*8)],1.7,light)
+            s.eye_side(25,10,6,1)
+        else:
+            s.ell((0,0,0),(24,5,10),body)
+            for sign in (-1,1):
+                pts=[]
+                for x in np.linspace(-26,26,60):
+                    w=math.sqrt(max(.05,1-(x/27)**2))* (20 if k=='spanish_dancer' else 12)
+                    pts.append((x,2+math.sin(x*.55)* (5 if k=='spanish_dancer' else 2),sign*w))
+                for j in range(len(pts)-1):s.fin([(pts[j][0],0,0),pts[j],pts[j+1],(pts[j+1][0],0,0)],.8,body)
+                s.rod(pts,.8,light)
+            for sign in (-1,1):s.rod([(18,4,sign*4),(20,14,sign*4)],1.3,light)
+            for j in range(8):
+                a=j*math.tau/8;tip=(-12+math.cos(a)*7,14,math.sin(a)*7)
+                s.rod([(-12,4,0),tip],.8,light)
+                for q in range(4):s.rod([(-12+math.cos(a)*q*1.4,6+q*1.5,math.sin(a)*q*1.4),(tip[0]+math.cos(a+.7)*3,8+q*2,tip[2]+math.sin(a+.7)*3)],.4,light)
+        s.parts=_b03_tilt(s.parts,.65)
+    elif k=='basket_star':
+        s.ell((0,0,0),(7,7,3),body)
+        def arm(p,ang,length,depth):
+            q=np.array(p)+np.array([math.cos(ang)*length,math.sin(ang)*length,math.sin(ang*2)])
+            s.rod([p,q],.35+depth*.32,body if depth else light)
+            if depth:
+                for sign in (-1,1):arm(q,ang+sign*.55,length*.57,depth-1)
+            else:s.rod([q,q+np.array([math.cos(ang+.8)*2,math.sin(ang+.8)*2,0])],.3,light)
+        for j in range(5):arm((0,0,0),j*math.tau/5,12,4)
+    elif k=='feather_star':
+        s.ell((0,0,0),(4,5,4),dark)
+        for j in range(10):
+            a=j*math.tau/10;pts=[]
+            for t in np.linspace(0,1,23):pts.append((math.cos(a+t*.4)*t*29,math.sin(a+t*.4)*t*29,math.sin(t*math.pi)*3))
+            s.rod(pts,.7,body)
+            for q in range(2,22):
+                x,y,z=pts[q];a2=a+q*.018
+                for sign in (-1,1):s.rod([(x,y,z),(x+math.cos(a2+sign*1.1)*4,y+math.sin(a2+sign*1.1)*4,z+.5)],.25,light)
+        for j in range(10):a=j*2.4;s.rod([(0,0,-2),(math.cos(a)*8,math.sin(a)*8,-7)],.5,dark)
+    elif k=='sea_pen':
+        s.rod([(0,-31,0),(0,30,0)],2,body)
+        for j in range(14):
+            y=-18+j*3.1;w=15*math.sin((j+2)/18*math.pi)
+            for sign in (-1,1):
+                s.fin([(0,y,0),(sign*w,y+7,0),(sign*(w+2),y+3,1),(0,y-2,0)],1,body)
+                for q in range(5):s.ell((sign*w*q/5,y+q*.8,1.4),(.7,.9,.5),light)
+    elif k=='sea_pansy':
+        s.ell((0,0,0),(25,19,3.5),body);s.ell((0,-17,0),(7,6,4),dark)
+        for j in range(60):
+            a=j*2.399;rr=math.sqrt((j+.5)/60);x=math.cos(a)*23*rr;y=math.sin(a)*16*rr
+            s.rod([(x,y,3),(x,y,5)],.4,light)
+            for q in range(5):aa=q*math.tau/5;s.rod([(x,y,5),(x+math.cos(aa)*1,y+math.sin(aa),5.5)],.18,light)
+    elif k=='sea_pork':
+        for j in range(14):
+            a=j*2.399;rr=18*math.sqrt((j+.5)/14);x=math.cos(a)*rr;y=math.sin(a)*rr*.7
+            s.ell((x,y,0),(8,7,5),body)
+            for q in range(6):
+                aa=q*math.tau/6;s.ell((x+math.cos(aa)*3,y+math.sin(aa)*3,4.5),(.6,.9,.4),dark)
+            s.ell((x,y,5),(.9,.9,.4),ink)
+    elif k=='sea_squirt':
+        s.ell((0,-6,0),(17,23,13),body)
+        for pos,rr,hh in (((-5,12,0),8,17),((13,4,0),6,14)):
+            s.add(_transformed(lathe([(rr,0),(rr,hh),(rr*.65,hh),(rr*.60,2)],24),pos),body)
+            C.ring(s,(pos[0],pos[1]+hh,pos[2]),rr*.8,rr*.8,.7,'xz',light)
+            s.ell((pos[0],pos[1]+2,pos[2]),(rr*.5,.5,rr*.5),ink)
+        for j in range(12):s.rod([(-14+j*2,-23,7),(-17+j*2,6,8)],.35,dark)
+    elif k=='salp':
+        for j in range(6):
+            x=math.sin(j*.8)*12;y=-29+j*11
+            s.add(_transformed(lathe([(5,-5),(7,-3),(7,4),(5,6),(4,6),(5,3),(5,-3),(4,-5)],20),(x,y,0)),body)
+            for q in range(3):C.ring(s,(x,y-3+q*3,0),7,7,.55,'xz',light)
+            s.ell((x+3,y,4),(2,2,1.5),dark)
+    elif k=='pyrosome':
+        s.add(lathe([(12,-28),(15,-25),(15,25),(12,29),(10,29),(11,-22)],32),body)
+        for j in range(90):
+            a=j*2.399;y=-24+(j%15)*3.5;x=math.cos(a)*15;z=math.sin(a)*15
+            s.ell((x,y,z),(1.1,1.6,1.1),light)
+        C.ring(s,(0,29,0),11,11,1,'xz',dark)
+    elif k=='venus_girdle':
+        pts=[(math.sin(t*.12)*18,t,math.cos(t*.1)*4) for t in np.linspace(-35,35,90)]
+        for j in range(len(pts)-1):
+            x,y,z=pts[j];xx,yy,zz=pts[j+1];w=4.5+math.sin(y*.2)*1
+            s.fin([(x-w,y,z),(x+w,y,z),(xx+w,yy,zz),(xx-w,yy,zz)],.4,body)
+        for sign in (-1,1):s.rod([(x+sign*5,y,z+.5) for x,y,z in pts],.6,light if sign<0 else dark)
+    elif k=='chiton':
+        s.ell((0,0,0),(17,29,5),light)
+        for j in range(8):
+            y=-23+j*6.5;w=12*math.sqrt(max(.12,1-(y/31)**2));s.ell((0,y,4),(w,4.6,5),body)
+            s.rod([(-w,y,6),(0,y+2,9),(w,y,6)],.65,dark)
+        for j in range(80):
+            a=j*math.tau/80;s.ell((math.cos(a)*16,math.sin(a)*28,3),(.7,.7,.6),dark)
+    elif k=='shipworm':
+        # Two wood halves expose the burrow, not a generic white worm on a stand.
+        for sign in (-1,1):s.add(_transformed(box((9,62,10),1.4,3),(sign*12,0,-5)),light)
+        pts=[(math.sin(j*.22)*5,j*1.4-28,0) for j in range(41)];s.rod(pts,2.1,body)
+        for sign in (-1,1):s.ell((sign*3,-29,1),(4,5,3),dark);s.rod([(0,28,0),(sign*4,38,0)],.7,body)
+        for j in range(7):s.rod([(-15,-27+j*9,1),(-9,-23+j*9,1)],.5,dark)
+    elif k=='goose_barnacle':
+        for x,y,ang in ((-16,-4,-.2),(0,8,.1),(18,-9,.25)):
+            s.rod([(x*.4,-29,0),(x-3,-12,0),(x,y,0)],2.7,body)
+            s.fin([(x-7,y+2,2),(x-8,y+16,2),(x,y+25,2),(x+8,y+16,2),(x+7,y+2,2)],3,light)
+            s.rod([(x,y+3,5),(x,y+24,5)],.6,dark)
+            s.rod([(x-7,y+10,5),(x,y+15,5),(x+7,y+10,5)],.5,dark)
+            for j in range(7):s.rod([(x+3,y+16,4),(x+13,y+17+j,5),(x+18,y+11+j,4)],.3,dark)
+    elif k=='acorn_barnacle':
+        for j,(x,y,z,rr) in enumerate(((-16,-14,0,10),(3,-12,0,12),(17,-7,-4,8),(-7,8,-3,9),(11,15,-5,9),(-21,14,-6,7))):
+            s.add(_transformed(lathe([(rr,0),(rr*.5,rr*1.5),(rr*.34,rr*1.5),(rr*.5,3)],6,False),(x,y,z),angle=0),body)
+            s.ell((x,y+rr*1.4,z),(rr*.4,.6,rr*.4),ink)
+            for q in range(6):a=q*math.tau/6;s.rod([(x+rr*math.cos(a),y,z+rr*math.sin(a)),(x+rr*.5*math.cos(a),y+rr*1.5,z+rr*.5*math.sin(a))],.45,light)
+        s.parts=_b03_tilt(s.parts,.9)
+    elif k=='mantis_shrimp':
+        for j in range(9):
+            x=math.sin(j*.23)*7;y=15-j*5;s.ell((x,y,0),(8-j*.3,3.8,5),body)
+            s.rod([(x-6,y+2,4),(x,y+3,5),(x+6,y+2,4)],.55,dark)
+        s.ell((0,20,1),(9,8,6),body)
+        for sign in (-1,1):
+            s.rod([(sign*4,24,1),(sign*9,32,3)],1.1,light);s.ell((sign*10,33,3),(4,2.5,3),dark);s.ell((sign*11,33,5),(1.6,1.4,.8),ink)
+            s.rod([(sign*7,14,2),(sign*18,23,4),(sign*21,10,5)],2.4,body);s.ell((sign*21,10,5),(4,7,4),light)
+            for j in range(6):s.rod([(sign*7,5-j*4,0),(sign*16,3-j*4,3),(sign*17,-2-j*4,4)],.85,light)
+            s.fin([(6,-22,0),(sign*20,-30,1),(6,-33,1),(3,-24,0)],1,dark)
+        s.rod([(-3,26,1),(-18,37,1)],.5,light);s.rod([(3,26,1),(22,39,1)],.5,light)
+    elif k=='isopod':
+        s.ell((0,23,0),(11,7,5),body)
+        for j in range(7):
+            y=15-j*5.8;w=15+3*math.sin(j*.4);s.ell((0,y,0),(w,4.5,7),body)
+            s.rod([(-w,y,4),(0,y+2,7),(w,y,4)],.6,light)
+            for sign in (-1,1):s.rod([(sign*w*.8,y,0),(sign*(w+7),y-3,2),(sign*(w+10),y-9,3)],1,dark)
+        s.ell((0,-27,0),(16,7,4),body)
+        for sign in (-1,1):s.eye_front(sign*7,26,4,1.7);s.rod([(sign*7,27,1),(sign*15,37,1),(sign*25,37,2)],.65,light)
+    return s
+
+
+BIRD_V4={
+ 'eagle':'front three-quarter soaring eagle with broad fingered wings, hooked beak and tucked yellow talons',
+ 'falcon':'perched compact falcon with long folded pointed wings, dark moustachial stripe and barred breast',
+ 'vulture':'spread-wing soaring vulture with small bare head, long neck ruff and contrasting flight feathers',
+ 'albatross':'gliding whole body with extremely long narrow tapered wings and long hooked yellow bill',
+ 'pelican':'large head and long bill with expanded orange gular pouch over short neck and shoulder',
+ 'flamingo':'full side flamingo with pink wing panel, S-shaped neck, black hooked bill and one bent leg',
+ 'heron':'stalking body with folded angular S neck, long spear bill, raised crest and long planted legs',
+ 'crane':'courtship full body with lifted wings, red crown, elongated tertial feathers and spread long legs',
+ 'stork':'upright nest stance with long straight red bill, black folded primaries and red legs',
+ 'ibis':'bent feeding stance, white wing, bare red face and long strongly curved dark bill',
+ 'spoonbill':'head-on white wader with flat long black spatulate bill and nape crest',
+ 'swan':'floating side body with high arched S neck, folded raised wings and orange bill',
+ 'goose':'diagonal flying goose with extended neck, broad swept wings and patterned grey back',
+ 'duck':'low swimming mallard with glossy green head, narrow white collar, chestnut breast and blue speculum',
+ 'mandarin_duck':'floating mandarin with raised orange sail feathers, white brow and green-red crested head',
+ 'ostrich':'complete running whole body with huge feathered torso, long bare neck and powerful two-toed legs',
+ 'emu':'upright shaggy narrow-backed whole body with drooping brown feather mantle, turquoise head and long legs',
+ 'kiwi_bird':'low walking pear-shaped feathered body, tiny wings, stout feet and long slender probing bill',
+ 'peacock':'frontal displaying peacock with radiating blue-green eyespotted train and cobalt narrow neck',
+ 'turkey':'frontal strutting turkey with broad banded tail fan, drooped side wings, blue face and red snood',
+ 'pheasant':'long-tailed side pheasant perched with green head, white neck ring and patterned copper wing',
+ 'quail':'round low ground quail with short pointed tail, small head and alternating cream chest chevrons',
+ 'secretary_bird':'tall ground-striking raptor with raised long leg, black feather quills behind head and long tail streamers',
+}
+_BIRD_V4_ART={
+ 'eagle':('754D32','B28D43','263B49'),'falcon':('36576F','C6AB70','253543'),
+ 'vulture':('4C4439','AE9F6C','984D3B'),'albatross':('AEBDB7','355265','D4AC44'),
+ 'pelican':('B8C0A7','CF8A31','3B7786'),'flamingo':('D36B8B','EC9A87','3E3746'),
+ 'heron':('547C91','BECAAD','334A5E'),'crane':('B9C4B4','263C4B','BA383A'),
+ 'stork':('B6C4B6','293C4C','CB5937'),'ibis':('C1C6AC','B94B43','314656'),
+ 'spoonbill':('C4CBB6','D2BA61','334958'),'swan':('CBD0B9','E1C98B','D48635'),
+ 'goose':('71816D','B8BC91','334A4C'),'duck':('237F67','9E5437','355FA2'),
+ 'mandarin_duck':('CF8132','2B847B','9A3A50'),'ostrich':('37464A','BFA989','D1A372'),
+ 'emu':('6A5542','287E8D','B0925E'),'kiwi_bird':('8B633A','BB9B58','574632'),
+ 'peacock':('1B719C','2E996D','C6AC3F'),'turkey':('745035','BE8F49','A83246'),
+ 'pheasant':('B17432','2D7D6F','934247'),'quail':('A67C42','D8BA77','4B4F42'),
+ 'secretary_bird':('8B9A92','293E4A','D39A43'),'owl':('9F743B','CFB775','3F4C53'),
+ 'puffin':('263E4D','C2C7AD','D78635'),'penguin':('283F4B','D1CEAC','C69A36'),
+ 'cassowary':('2A4448','2C8AA1','C6573E'),'rooster':('AC6531','B73E43','2A7975')}
+for _k,_p in _BIRD_V4_ART.items():COLORS[_k]='#'+_p[0]
+
+def _feather_wing(s,anchor,elbow,tip,width,tint,feathers=9,edge=None):
+    a=np.array(anchor,float);e=np.array(elbow,float);t=np.array(tip,float)
+    s.fin([a,e,t,t+np.array([0,-width,0]),a+np.array([0,-width*.7,0])],1.3,tint)
+    for j in range(feathers):
+        q=e+(t-e)*(j+.3)/feathers;end=q+np.array([0,-width*(.5+.5*j/feathers),1])
+        s.fin([q+np.array([-1,0,0]),q+np.array([1.5,0,0]),end+np.array([1,-1,0]),end+np.array([-1,-1,0])],.65,tint if edge is None or j<feathers//2 else edge)
+
+def _bird_bill(s,start,end,width,tint):
+    x,y,z=start;xx,yy,zz=end
+    s.fin([(x,y+width,z),(xx,yy,zz),(x,y-width,z)],width*.6,tint)
+
+def _bird_foot(s,hip,knee,ankle,tint):
+    s.rod([hip,knee,ankle],.9,tint)
+    for j in range(3):s.rod([ankle,(ankle[0]+(j-1)*4,ankle[1]-2,ankle[2]+5)],.5,tint)
+
+def bird_composition_v4(spec,color):
+    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _BIRD_V4_ART[k]));ink=_hex_rgb('#1C303D');cream=_hex_rgb('#DCCB91');red=_hex_rgb('#B84236');gold=_hex_rgb('#C89A35')
+    if k in ('eagle','vulture','albatross','goose'):
+        if k=='goose':
+            s.ell((0,0,0),(9,17,6),body,angle=-.4);s.rod([(4,9,0),(17,24,0),(26,29,0)],3.5,body);s.ell((29,30,0),(6,5,4),dark)
+            _bird_bill(s,(31,29,2),(40,29,2),2,gold)
+            for sign in (-1,1):_feather_wing(s,(sign*5,6,0),(sign*25,19,0),(sign*38,9,0),15,body,10,dark)
+        else:
+            s.ell((0,-3,0),(7,17,6),body)
+            span=51 if k=='albatross' else 36
+            for sign in (-1,1):
+                _feather_wing(s,(sign*5,4,0),(sign*25,11,0),(sign*span,4 if k=='albatross' else 14,0),6 if k=='albatross' else 17,light if k=='vulture' else body,12,dark)
+            if k=='vulture':
+                s.rod([(0,10,0),(0,24,0)],2.4,dark);s.ell((0,27,0),(5,6,4),dark);_growth_ring(s,(0,15,1),6,4,light,1.4)
+            else:s.ell((0,17,1),(6,7,5),light if k=='albatross' else body)
+            _bird_bill(s,(0,18,5),(0,15,16 if k=='albatross' else 11),2.2,gold)
+            s.rod([(0,15,15 if k=='albatross' else 10),(0,12,15 if k=='albatross' else 10)],.8,gold)
+            for sign in (-1,1):s.eye_front(sign*3.5,21,5,1.2)
+        s.fin([(-5,-15,0),(-11,-28,0),(11,-28,0),(5,-15,0)],1.1,dark)
+        if k=='eagle':
+            for sign in (-1,1):_bird_foot(s,(sign*4,-10,1),(sign*8,-13,3),(sign*6,-18,7),gold)
+    elif k=='falcon':
+        s.rod([(-22,-24,-2),(24,-24,-2)],2.3,_hex_rgb('#655237'))
+        s.ell((0,-4,0),(12,20,8),body);s.ell((4,19,0),(10,9,7),body);s.ell((4,-1,6),(8,16,3),light)
+        for sign in (-1,1):
+            s.fin([(sign*8,11,2),(sign*15,0,2),(sign*9,-27,1),(sign*2,-8,3)],1.2,dark)
+            s.eye_front(4+sign*5,22,6,1.4);s.rod([(4+sign*5,18,7),(4+sign*6,9,7)],1.5,dark)
+            _bird_foot(s,(sign*5,-15,0),(sign*7,-21,1),(sign*7,-25,2),gold)
+        for j in range(7):s.rod([(-3,-12+j*4,9),(9,-11+j*4,9)],.45,dark)
+        _bird_bill(s,(9,18,4),(17,16,4),2.2,gold)
+    elif k=='pelican':
+        s.ell((-12,-11,0),(16,19,11),body);s.rod([(-11,-3,0),(-9,15,0),(0,26,0)],7,body);s.ell((3,27,0),(10,9,8),body)
+        _bird_bill(s,(7,28,4),(42,20,3),2.7,light)
+        s.fin([(8,24,5),(42,20,4),(20,-4,6),(5,8,5)],3,light)
+        s.rod([(7,24,8),(42,20,6)],.7,dark);s.eye_side(7,31,7,1.8)
+    elif k in ('flamingo','heron','crane','stork','ibis','spoonbill','secretary_bird'):
+        if k=='flamingo':
+            s.ell((-9,0,0),(15,10,8),body);s.ell((-13,2,5),(10,6,2),red)
+            s.rod([(1,1,0),(9,7,0),(4,19,0),(9,30,0),(20,31,0)],3,body);s.ell((21,31,0),(5,5,4),body)
+            _bird_bill(s,(24,31,2),(28,21,2),2.6,dark)
+            _bird_foot(s,(-11,-7,0),(-14,-20,0),(-10,-39,0),light)
+            s.rod([(-2,-7,0),(8,-24,0),(-5,-30,0)],.9,light)
+        elif k=='heron':
+            s.ell((-10,0,0),(17,12,8),body,angle=-.18);s.rod([(1,1,0),(12,9,0),(5,18,0),(15,28,0)],3.3,light);s.ell((18,28,0),(7,5,4),body)
+            _bird_bill(s,(22,29,2),(43,25,2),2.1,gold);s.eye_side(19,30,3.5,1.2)
+            s.rod([(12,31,0),(0,33,0),(-8,27,0)],1,ink)
+            for x in (-16,-4):_bird_foot(s,(x,-7,0),(x+4,-20,0),(x-3,-34,1),gold)
+            _feather_wing(s,(-2,4,5),(-16,-4,6),(-31,-9,4),7,dark,6)
+        elif k=='crane':
+            s.ell((0,-1,0),(10,17,7),body);s.rod([(0,9,0),(4,29,0)],3,body);s.ell((5,31,0),(6,5,4),body);s.ell((5,35,0),(4,1.5,3),dark)
+            _bird_bill(s,(9,31,2),(21,29,2),1.9,ink)
+            for sign in (-1,1):_feather_wing(s,(sign*6,3,0),(sign*24,21,0),(sign*30,36,0),13,body,9,light)
+            _bird_foot(s,(-4,-13,0),(-13,-25,0),(-18,-38,0),ink);_bird_foot(s,(4,-13,0),(14,-19,0),(23,-27,0),ink)
+        elif k=='stork':
+            s.ell((-5,-2,0),(13,18,8),body);s.rod([(1,11,0),(6,31,0)],3,body);s.ell((7,34,0),(6,5,4),body)
+            _bird_bill(s,(11,34,1),(31,29,1),2.1,dark)
+            s.fin([(-14,9,5),(-17,-13,5),(0,-22,3),(4,-7,6)],1.5,light)
+            for x in (-9,0):_bird_foot(s,(x,-14,0),(x,-26,0),(x+4,-40,0),dark)
+            for j in range(8):s.rod([(-27+j*7,-42,0),(-20+j*5,-39,6),(20-j*3,-43,9)],.7,_hex_rgb('#856A37'))
+        elif k=='ibis':
+            s.ell((-11,-3,0),(16,12,8),body);s.rod([(1,3,0),(11,16,0)],3,body);s.ell((14,17,0),(6,5,4),light)
+            s.rod([(19,18,2),(29,13,3),(32,3,3),(30,-4,3)],1.3,dark);s.eye_side(15,20,3.5,1.2)
+            for x in (-17,-6):_bird_foot(s,(x,-11,0),(x+4,-22,0),(x+8,-31,0),light)
+            s.ell((-15,0,6),(10,7,2),cream)
+        elif k=='spoonbill':
+            s.ell((0,-7,0),(11,17,7),body);s.rod([(0,7,0),(0,28,0)],3,body);s.ell((0,30,0),(6,5,4),body)
+            s.rod([(0,30,5),(0,18,16),(0,6,21)],1.5,dark);s.ell((0,4,21),(5,2.5,1),dark)
+            for sign in (-1,1):s.eye_front(sign*3.5,32,3.5,1.1);_bird_foot(s,(sign*5,-18,0),(sign*7,-30,0),(sign*8,-42,0),dark)
+            for j in range(7):s.rod([(0,31,-2),((j-3)*2,38+j%3*2,-2)],.65,light)
+        else:
+            s.ell((0,0,0),(11,17,7),body);s.rod([(0,11,0),(5,29,0)],3.5,body);s.ell((7,32,0),(7,6,4),body);_bird_bill(s,(11,31,2),(19,27,2),2,gold)
+            for j in range(8):s.rod([(2,32,-1),(-14+j*2,42+j%3*3,-2)],.8,light)
+            s.fin([(-7,9,5),(-13,-16,4),(-5,-24,3),(0,-5,5)],1.3,light)
+            _bird_foot(s,(-5,-14,0),(-7,-31,0),(-7,-47,0),gold);_bird_foot(s,(5,-14,0),(21,-24,0),(23,-37,0),gold)
+            s.rod([(-4,-16,0),(-14,-41,0)],2,light);s.rod([(4,-16,0),(-4,-40,0)],1.7,light)
+    elif k in ('swan','duck','mandarin_duck'):
+        s.ell((-5,-5,0),(25,11,11),body);s.fin([(-26,-2,0),(-36,8,0),(-31,-6,0)],1.3,light)
+        if k=='swan':
+            s.rod([(13,-2,0),(22,9,0),(16,25,0),(25,33,0)],3.8,body);s.ell((27,33,0),(7,5,4),body);_bird_bill(s,(31,33,2),(41,30,2),2.3,dark)
+            for sign in (-1,1):s.fin([(-21,-1,sign*7),(-14,18,sign*8),(5,10,sign*8),(11,-2,sign*7)],2,light)
+            s.eye_side(30,35,3.4,1.2)
+        else:
+            s.ell((17,7,0),(10,10,7),light if k=='mandarin_duck' else body);s.ell((11,-2,2),(8,9,6),_hex_rgb('#925039'))
+            _bird_bill(s,(23,8,2),(36,8,2),2.6,gold if k=='duck' else dark);s.eye_side(21,11,6,1.4)
+            if k=='duck':
+                _growth_ring(s,(15,0,5),6,2,cream,.7);s.ell((-9,-2,9),(10,5,1.5),dark)
+            else:
+                for x in (-13,-3):s.fin([(x,-2,6),(x-2,22,5),(x+11,14,5),(x+9,-1,6)],1.3,body)
+                s.rod([(12,12,6),(18,16,5),(26,14,3)],1.2,cream);s.fin([(12,15,0),(0,20,0),(7,4,-1)],1.5,dark)
+    elif k in ('ostrich','emu'):
+        s.ell((-1,0,0),(20,19,13),body);s.rod([(6,13,0),(8,34,0),(15,43,0)],2.9,light if k=='emu' else dark)
+        s.ell((17,45,0),(6,5,4),light);_bird_bill(s,(21,45,2),(29,44,2),1.7,gold);s.eye_side(19,47,3.5,1.2)
+        for sign in (-1,1):
+            _bird_foot(s,(sign*8,-12,0),(sign*12,-29,0),(sign*20,-44,2),dark)
+        if k=='ostrich':
+            s.ell((-18,0,6),(12,8,4),cream);s.fin([(-16,5,0),(-33,12,0),(-28,-4,0)],2,cream)
+        else:
+            for j in range(50):
+                a=j*2.4;x=math.cos(a)*16;y=math.sin(a)*14;s.rod([(x,y,8),(x+2,y-8,10)],.65,light if j%4==0 else body)
+    elif k=='kiwi_bird':
+        s.ell((-6,-3,0),(22,20,14),body);s.ell((15,7,0),(8,8,7),body);_bird_bill(s,(21,7,4),(43,-5,4),1.1,light);s.eye_side(18,11,6,1.1)
+        for x in (-14,3):_bird_foot(s,(x,-17,0),(x,-26,0),(x+5,-29,2),dark)
+        for j in range(40):
+            a=j*2.399;s.rod([(-7+math.cos(a)*18,math.sin(a)*16,8),(-3+math.cos(a)*19,-4+math.sin(a)*16,10)],.45,light if j%4==0 else body)
+    elif k in ('peacock','turkey'):
+        # Two real display fans: eyespotted train versus barred rectrices.
+        n=23 if k=='peacock' else 15
+        for j in range(n):
+            a=.12+j*(math.pi-.24)/(n-1);rr=38 if k=='peacock' else 31;x=math.cos(a)*rr;y=-5+math.sin(a)*rr
+            s.fin([(0,-14,-4),(x-2,y,-4),(x,y+3,-4),(x+2,y,-4)],1,light if k=='peacock' else body)
+            s.rod([(0,-14,-2),(x,y+2,-2)],.5,dark)
+            if k=='peacock':
+                s.ell((x*.84,-4+(y+4)*.84,-1),(3.2,4,1),gold);s.ell((x*.84,-4+(y+4)*.84,.2),(1.8,2.4,.6),body);s.ell((x*.84,-4+(y+4)*.84,1),(1,1.4,.5),ink)
+            else:s.rod([(x*.75,-8+(y+8)*.75,-1),(x*.87,-7+(y+7)*.87,-1)],2.0,light)
+        s.ell((0,-13,3),(11,17,8),body);s.rod([(0,-1,3),(0,17,3)],3.5,body);s.ell((0,20,3),(6,6,5),body if k=='peacock' else _hex_rgb('#337A9A'))
+        for sign in (-1,1):s.eye_front(sign*3,22,7,1.1);_bird_foot(s,(sign*5,-25,1),(sign*7,-33,1),(sign*9,-36,2),gold)
+        _bird_bill(s,(0,20,8),(0,17,14),1.8,gold)
+        if k=='turkey':s.rod([(1,24,8),(3,15,10),(0,9,9)],2.0,dark)
+        else:
+            for j in range(5):s.rod([(0,24,3),((j-2)*3,32+j%2,3)],.5,body);s.ell(((j-2)*3,32+j%2,3),(1.2,1.6,.8),body)
+    elif k=='pheasant':
+        s.ell((-2,0,0),(21,12,9),body);s.rod([(13,3,0),(20,17,0)],4,light);s.ell((23,21,0),(7,6,5),light)
+        _growth_ring(s,(19,13,5),5,2,cream,.8);s.ell((26,22,4),(3,3,1),dark);s.eye_side(26,23,5,1.2);_bird_bill(s,(28,22,2),(36,22,2),1.5,gold)
+        for j in range(6):s.fin([(-15+j,0,0),(-55+j*4,-20+j,0),(-44+j*4,-4+j,0)],.9,body if j%2 else dark)
+        for x in (-8,8):_bird_foot(s,(x,-9,0),(x+1,-20,0),(x+7,-24,1),gold)
+        for j in range(25):s.ell((-17+j%8*4,-5+j//8*4,8),(.7,1.1,.4),light)
+    elif k=='quail':
+        s.ell((0,-3,0),(20,21,13),body);s.ell((9,18,0),(9,8,7),body);s.eye_side(12,21,6,1.5);_bird_bill(s,(15,18,3),(24,17,3),1.5,dark)
+        for j in range(20):
+            y=-15+j//5*7;x=(j%5-2)*6;s.rod([(x-2,y+2,11),(x,y-2,12),(x+2,y+2,11)],.65,light)
+        for x in (-7,7):_bird_foot(s,(x,-18,0),(x,-26,0),(x+3,-29,1),dark)
+        s.fin([(-15,0,1),(-27,8,0),(-24,-4,0)],1,body)
+    return s
+
+
+MAMMAL_V4={
+ 'beaver':'upright gnawing pose holding a bitten log, broad paddle tail exposed sideways and orange incisors',
+ 'otter':'supine floating body with long tail, raised forepaws holding a shell over pale belly and webbed hindfeet',
+ 'kangaroo':'mid-leap whole body with long bracing tail, powerful extended hindlegs and small folded forearms',
+ 'wallaby':'compact crouched mother with joey head visible in pouch, large hindfeet and short forest tail',
+ 'lemur':'sitting grasping primate with black-white face mask and long raised ringed tail',
+ 'squirrel':'branch-clinging side rodent, nut held in hands and enormous curled bushy tail',
+ 'wolf':'howling side silhouette with elevated long muzzle, pointed ears, deep chest and planted long legs',
+ 'snow_leopard':'reclining rock-top cat with large paws, very long curling tail and black rosette coat pattern',
+ 'polar_bear':'three-quarter swimming bear with long neck, small ears, large reaching paws and cool shaded belly',
+ 'skunk':'arched warning posture, enormous overhead plume and two continuous cream back-to-tail stripes',
+ 'hyena':'side standing sloping back, massive neck and jaws, long front legs and shorter hindquarters with spots',
+ 'red_panda':'draped over a branch with chestnut face, pale cheek mask and long banded dangling tail',
+ 'numbat':'low striped marsupial with long pointed face, short legs, white transverse rump bands and tufted tail',
+ 'echidna':'rounded spiny back with dozens of long pale quills, tiny feet and long thin probing snout',
+ 'jerboa':'airborne tiny round body on extremely long hindlegs, broad hindfeet, oversized ears and brush-tipped tail',
+ 'springhare':'upright large-rumped rodent with long rabbit ears, huge flat hindfeet and dark-tipped tail',
+ 'desman':'low aquatic shrew with long flexible proboscis, broad webbed hindfeet and narrow scaly tail',
+ 'microbat':'inverted roosting bat with folded pointed wing membranes, hooked feet and horseshoe nose leaf',
+ 'flying_fox':'full spread membranous bat wings with visible finger bones, copper neck ruff and foxlike muzzle',
+ 'colugo':'gliding kite-shaped patagium joining fingers, toes and tail, broad flat head and large eyes',
+ 'flying_squirrel':'outstretched glide with square patagium, large nocturnal eyes and wide flattened bushy tail',
+ 'agouti':'long-legged running rodent with arched copper rump, small ears and tiny tail',
+ 'paca':'heavy crouching tropical rodent with five longitudinal rows of white flank spots and a broad blunt muzzle',
+ 'mountain_beaver':'root-holding compact burrowing rodent with nearly hidden rounded ears, short limbs and stub tail',
+ 'gerbil':'alert sitting desert rodent with large hindfeet, short forearms and long curved tufted tail',
+ 'muskrat':'waterside rounded rodent with dark wet coat, long vertically flattened tail and grass held at mouth',
+}
+_MAMMAL_V4_ART={
+ 'beaver':('87522F','C09248','43362D'),'otter':('6F4C34','C8AF72','314C52'),
+ 'kangaroo':('B0783F','D7B073','68513A'),'wallaby':('776250','B39C6A','384B4B'),
+ 'lemur':('697E80','D4C997','263C45'),'squirrel':('A95C2E','D09A4C','543928'),
+ 'wolf':('657F84','B7BEA4','354B59'),'snow_leopard':('B3B9A4','D2C58B','35424F'),
+ 'polar_bear':('D3D0AC','A6BDBC','527E92'),'skunk':('293A49','D5CE9E','506776'),
+ 'hyena':('A68B44','CFB573','5A5140'),'red_panda':('B85830','D4C293','3E3838'),
+ 'numbat':('9B6334','D1BE7B','4C4436'),'echidna':('76513A','C5AA68','3D4039'),
+ 'jerboa':('BA8E46','E0C477','6F5735'),'springhare':('A27238','D4B16A','403B38'),
+ 'desman':('665648','B39C65','37545B'),'microbat':('4C4058','A6765C','322F47'),
+ 'flying_fox':('683D36','BA7436','2A3545'),'colugo':('8B7F59','B8A776','4E645D'),
+ 'flying_squirrel':('796B4E','C6AD73','40535E'),'agouti':('AB7039','D3A653','5B4834'),
+ 'paca':('805033','D5BA7B','4D3D31'),'mountain_beaver':('705741','A88E58','3D4949'),
+ 'gerbil':('B99049','DEBE79','6B5638'),'muskrat':('634A35','AC8D50','304C50')}
+for _k,_p in _MAMMAL_V4_ART.items():COLORS[_k]='#'+_p[0]
+
+def _mammal_profile_face(s,pos,size,body,light,ear=3,muzzle=5):
+    x,y,z=pos;rx,ry,rz=size;s.ell(pos,size,body);s.ell((x+rx*.7,y-ry*.25,z+rz*.35),(muzzle,ry*.45,rz*.65),light)
+    s.ell((x+rx*.7+muzzle*.8,y-ry*.16,z+rz*.7),(1.5,1.1,1.2),_hex_rgb('#24323A'))
+    s.eye_side(x+rx*.4,y+ry*.4,z+rz*.8,1.25);s.ell((x-rx*.25,y+ry*.9,z),(ear,ear*1.2,ear*.8),body)
+
+def mammal_composition_v4(spec,color):
+    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _MAMMAL_V4_ART[k]));ink=_hex_rgb('#1F303B');cream=_hex_rgb('#DCC998');wood=_hex_rgb('#74532C')
+    if k=='beaver':
+        s.ell((0,-5,0),(17,23,11),body);s.face((13,10,8),(0,19,1),(8,4,4),light)
+        s.ell((-23,-20,0),(18,10,3),dark,angle=-.3)
+        for j in range(6):s.rod([(-34+j*4,-26,2),(-29+j*4,-14,2)],.3,light)
+        s.rod([(-13,-3,9),(14,-5,10)],4,wood)
+        for sign in (-1,1):s.rod([(sign*11,3,4),(sign*10,-5,12)],2,body);s.ell((sign*8,-24,4),(6,3,5),dark)
+        for sign in (-1,1):s.ell((sign*2,12,11),(1.8,3,1),_hex_rgb('#CE8C31'))
+    elif k=='otter':
+        s.ell((0,-4,0),(12,24,7),body);s.ell((0,-2,6),(9,18,2),light);s.face((10,8,7),(0,23,0),(6,3,3),light)
+        s.rod([(0,-24,0),(-8,-35,0),(-20,-39,0)],3,body)
+        for sign in (-1,1):
+            s.rod([(sign*9,7,3),(sign*15,1,6),(sign*6,5,10)],1.8,body)

```
