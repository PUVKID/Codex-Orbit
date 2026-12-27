# Full comparison

[Index](README.md) · [Previous](part-044.md) · [Next](part-046.md)

```diff
+        # Lateral view exposes the true enlarged jumping or digging hind legs.
+        s.ell((0,0,0),(14 if k!='flea' else 8,5 if k!='flea' else 12,4));s.ell((13,4,0),(5,5,4))
+        s.eye_side(15,6,3.7,1.2)
+        for sign in (-1,1):
+            if k=='mole_cricket':
+                s.ell((17,-2,sign*7),(5,2,5),accent)
+                for j in range(4):s.rod([(17+j,-2,sign*8),(19+j,-4,sign*12)],.7,light)
+            else:
+                s.rod([(-7,0,sign*3),(-12,13,sign*7),(-25,-5,sign*8)],1.8,accent)
+                s.rod([(-12,13,sign*7),(-4,8,sign*5)],1.1,light)
+            for x in (0,8):s.rod([(x,-2,sign*3),(x+4,-10,sign*7)],.65)
+            s.rod([(15,8,sign*2),(23,19,sign*5),(19,27,sign*6)],.35,accent)
+        if k in ('katydid','grasshopper'):
+            s.fin([(-12,2,3),(1,10,3),(12,3,3)],1,light)
+            for j in range(6):s.rod([(-10+j*3,3,4),(-4+j*2,8,4)],.3,accent)
+        if k=='flea':
+            for j in range(6):s.rod([(-7+j*2,-7,3),(-6+j*2,10,3)],.5,accent)
+        return s
+    if k in ('stick_insect','leaf_insect'):
+        s.ell((0,0,0),(2 if k=='stick_insect' else 13,23,2.5),primary)
+        if k=='leaf_insect':
+            for sign in (-1,1):
+                for j in range(6):s.fin([(0,-15+j*6,3),(sign*16,-13+j*6,2),(sign*10,-7+j*6,2)],.5,light)
+            s.rod([(0,-22,3),(0,21,3)],.55,accent)
+        for sign in (-1,1):
+            for y in (-13,0,13):s.rod([(0,y,0),(sign*18,y+6,0),(sign*23,y-3,2)],.65,accent)
+            s.rod([(sign,23,0),(sign*6,35,0)],.3,accent)
+        s.ell((0,24,0),(3,4,2));return s
+    # Remaining true insects have separately scaled head, thorax, abdomen,
+    # appendages, wing plans and species-specific terminal structures.
+    elongated=k in ('silverfish','earwig','mosquito','robber_fly','mayfly','stonefly','dobsonfly')
+    s.ell((0,-10,0),(4 if elongated else 8,13 if elongated else 11,4),primary)
+    s.ell((0,7,0),(5,6,4),accent);s.ell((0,17,0),(4,4,3),primary)
+    for sign in (-1,1):
+        s.eye_front(sign*2.2,18,2.6,1);s.rod([(sign*2,20,0),(sign*7,31,0)],.35,accent)
+        reach=29 if k=='water_strider' else 13
+        for j in range(3):s.rod([(sign*3,6-j*5,0),(sign*reach,13-j*11,0),(sign*(reach+3),7-j*11,1)],.5 if k in ('water_strider','mosquito') else .8,accent)
+    winged=k in ('cicada','firefly','praying_leafhopper','lanternfly','peanut_bug','lacewing','dobsonfly','mayfly','stonefly','caddisfly','mosquito','horsefly','robber_fly')
+    if winged:
+        width=24 if k in ('lacewing','mayfly','dobsonfly') else (15 if k in ('firefly','mosquito') else 20)
+        for sign in (-1,1):
+            s.fin([(sign*3,11,0),(sign*width,20,0),(sign*(width+3),-2,0),(sign*7,-19,0)],.7,light)
+            for j in range(5):s.rod([(sign*3,8,1),(sign*(width-j),15-j*6,1)],.3,accent)
+    if k=='firefly':s.ell((0,-16,3),(6,6,3),(.83,.86,.44))
+    if k=='praying_leafhopper':s.fin([(-6,11,0),(0,31,-1),(10,11,0)],2,primary)
+    if k=='peanut_bug':s.ell((0,28,0),(5,11,4))
+    if k=='lanternfly':
+        for sign in (-1,1):
+            for j in range(7):s.ell((sign*(9+j%2*3),13-j*3,1.4),(1,1,.4),accent)
+    if k in ('silverfish','mayfly','stonefly'):
+        for sign in (-1,0,1):s.rod([(0,-22,0),(sign*10,-37,0)],.35,accent)
+    if k in ('earwig','antlion','dobsonfly'):
+        for sign in (-1,1):
+            y=-22 if k=='earwig' else 20;end=-34 if k=='earwig' else 32
+            s.rod([(sign*2,y,0),(sign*9,(y+end)*.5,0),(sign*4,end,0)],1.2,accent)
+    if k=='mosquito':s.rod([(0,20,1),(0,35,3)],.3,accent)
+    if k=='ant':
+        s.ell((0,-10,0),(8,9,6));s.ell((0,0,0),(2.5,3,3));s.ell((0,17,0),(6,6,4))
+    if k=='velvet_ant':
+        for i in range(24):
+            a=i*2.399;s.rod([(7*math.cos(a),-10+8*math.sin(a),4),(9*math.cos(a),-10+10*math.sin(a),5)],.3,light)
+    return s
+
+SNAKES={'cobra','python','rattlesnake','sea_snake','gaboon_viper','horned_viper','vine_snake','hognose','glass_lizard','slowworm','caecilian'}
+def snake_geometry(spec,color):
+    k=spec.key;s=Sculpture(color)
+    if k=='cobra':
+        pts=[(-26,-17,0),(-20,-7,0),(-6,-8,0),(2,-18,0),(16,-17,0),(19,-7,0),(9,2,0),(7,18,0),(11,29,0)]
+    elif k in ('python','rattlesnake'):
+        pts=[((8+i*.6)*math.cos(i*.28),(8+i*.6)*math.sin(i*.28)*.55-5,math.sin(i*.2)*2) for i in range(35)]
+        pts.extend(((15,13,0),(10,24,0)))
+    elif k in ('gaboon_viper','horned_viper'):
+        pts=[(-25,-7,0),(-18,3,0),(-7,2,0),(-8,-9,0),(7,-11,0),(17,-4,0),(11,10,0),(0,15,3)]
+    elif k=='hognose':pts=[(-23,-14,0),(-16,-6,0),(-4,-12,0),(9,-9,0),(13,3,0),(4,14,0),(6,24,1)]
+    else:pts=[(math.sin(i*.32)*12,i*2.1-30,math.sin(i*.16)*3) for i in range(30)]
+    thick=4.5 if k=='gaboon_viper' else (3 if k in ('python','horned_viper') else (1.5 if k in ('vine_snake','caecilian') else 2.2))
+    for j in range(len(pts)-1):s.rod([pts[j],pts[j+1]],thick*(.4+.6*min(1,(j+2)/6)))
+    p=np.asarray(pts[-1]);s.ell(p,(5 if k=='gaboon_viper' else 4,3.5,3.5))
+    for sign in (-1,1):s.eye_front(p[0]+sign*1.8,p[1]+1,p[2]+3,1)
+    if k=='cobra':s.ell((p[0]-3,p[1]-10,p[2]-1),(8,11,1.5));s.ell((p[0]-3,p[1]-10,p[2]+.5),(4,8,.6),CREAM)
+    if k=='gaboon_viper':s.fin([(p[0],p[1]+5,p[2]),(p[0]-9,p[1]-2,p[2]),(p[0]+9,p[1]-2,p[2])],2)
+    if k=='horned_viper':
+        for sign in (-1,1):s.cone((p[0]+sign*2,p[1]+3,p[2]),.7,5)
+    if k=='rattlesnake':
+        for j in range(6):s.ell((pts[0][0]-j*1.7,pts[0][1],0),(1.4,1.5,1.3),CREAM)
+    if k=='sea_snake':s.ell(pts[0],(4,6,1),(.65,.74,.69))
+    if k=='hognose':s.ell(p+np.array([0,3,3]),(2,3,2),CREAM)
+    if k in ('python','gaboon_viper','rattlesnake','sea_snake','caecilian'):
+        for j in range(2,len(pts)-2,2):
+            q=np.array(pts[j]);s.ell(q+np.array([0,0,thick*.85]),(thick,thick*.6,.5),(.55,.61,.48) if k!='sea_snake' else (.85,.85,.67))
+    s.rod([p+np.array([0,-1,3]),p+np.array([0,-5,8])],.3,PINK)
+    return s
+
+def amphibian_geometry(spec,color):
+    k=spec.key;s=Sculpture(color)
+    if k=='axolotl':
+        s.ell((0,0,0),(11,17,7));s.face((13,8,8),(0,20,0),(7,2,2),(.91,.77,.76))
+        for sign in (-1,1):
+            for j in range(3):
+                a=(sign*(15+j*3),20+j*5,0);s.rod([(sign*10,20,0),a],1.2,(.78,.49,.61))
+                for t in range(4):s.rod([(a[0]-sign*t,a[1]-t*2,0),(a[0]+sign*4,a[1]-t*2+2,0)],.45,(.87,.61,.70))
+            s.rod([(sign*7,-5,0),(sign*16,-12,2)],1.6)
+        s.rod([(0,-12,0),(5,-27,0),(16,-33,0)],3);return s
+    s.ell((0,2,0),(13,13,8));s.ell((0,16,0),(16,8,9));s.ell((0,0,6),(10,10,3),CREAM)
+    for sign in (-1,1):
+        s.ell((sign*9,23,1),(5,5,4));s.eye_front(sign*9,23,4,1.8)
+        s.ell((sign*15,-7,0),(9,6,5));s.rod([(sign*10,7,2),(sign*11,-8,6)],1.7)
+        for j in range(4):
+            p=(sign*(9+j*2),-11,8+j*.8);s.rod([(sign*11,-7,6),p],.55)
+            if k=='tree_frog':s.ell(p,(1.5,1.2,.8),(.81,.71,.42))
+    s.rod([(-8,13,8),(0,11,10),(8,13,8)],.45,(.51,.59,.43))
+    if k in ('toad','surinam_toad'):
+        for i in range(30):
+            a=i*2.399;rr=10*math.sqrt((i+.5)/30);s.ell((rr*math.cos(a),rr*math.sin(a),8),(.8,.8,.6),(.62,.63,.45))
+    return s
+
+TURTLES={'tortoise','sea_turtle','snapping_turtle','softshell','matamata','leatherback','mata_river_terrapin','spiny_softshell'}
+REPTILE_NEW={'crocodile','alligator','chameleon','iguana','gecko','komodo','frilled_lizard','horned_lizard','salamander','newt','bearded_dragon','basilisk','sailfin_lizard','thorny_devil','gila_monster','skink','tuatara','draco'}|TURTLES
+def reptile_geometry(spec,color):
+    k=spec.key;s=Sculpture(color);scute=(.49,.61,.49);warm=(.88,.77,.54)
+    if k in TURTLES:
+        sea=k in ('sea_turtle','leatherback','mata_river_terrapin');flat=k in ('softshell','spiny_softshell','matamata')
+        w=17 if k!='leatherback' else 13;h=19 if k!='leatherback' else 24
+        s.ell((0,2,0),(w,h,4 if flat else 9));s.ell((0,-h-2,1),(7 if k=='snapping_turtle' else 5,7,4))
+        for sign in (-1,1):
+            s.eye_front(sign*3,-h-2,4,1.1)
+            if sea:
+                s.ell((sign*(w+5),12,0),(12,4,2),angle=sign*.6)
+                s.ell((sign*(w*.8),-13,0),(6,3,2),angle=-sign*.4)
+            else:
+                for y in (-11,12):
+                    s.rod([(sign*w*.7,y,0),(sign*(w+6),y-4,2)],2)
+                    for j in range(3):s.rod([(sign*(w+5),y-4+j,2),(sign*(w+9),y-5+j,2)],.5,warm)
+        if k=='leatherback':
+            for j in range(7):
+                x=(j-3)*3;s.rod([(x,-17,5),(x,3,9),(x,21,5)],.7,warm)
+        elif not flat:
+            for j in range(3):
+                y=-11+j*11
+                for x in (-7,7):
+                    pts=[(x+6*math.cos(a),y+6*math.sin(a),7.5) for a in np.linspace(0,math.tau,7)];s.rod(pts,.6,warm)
+        if flat:
+            s.rod([(0,-h,0),(0,-h-13,3)],2 if k!='matamata' else 3)
+            s.ell((0,-h-15,3),(3,2,2),warm)
+            if k=='matamata':
+                s.fin([(-11,-h+1,1),(0,-h-12,2),(11,-h+1,1)],1.7)
+                for j in range(10):s.cone((-16+j*3.5,0,4),1.5,6,angle=(j-5)*.12)
+        if k=='mata_river_terrapin':s.ell((0,-h-7,4),(4,3,3),warm)
+        if k=='snapping_turtle':
+            s.ell((0,-h-4,5),(5,4,1),DARK)
+            for sign in (-1,1):s.cone((sign*3,-h-2,6),1,4,warm,angle=math.pi)
+        return s
+    if k in ('alligator','frilled_lizard','bearded_dragon','horned_lizard','thorny_devil'):
+        s.ell((0,-7,0),(10,13,7));s.face((13 if k=='alligator' else 11,9,8),(0,17,0),(9 if k=='alligator' else 6,4,4),warm)
+        if k=='alligator':
+            s.ell((0,5,10),(11,5,8));s.ell((0,11,11),(10,4,1.4),DARK)
+            for sign in (-1,1):
+                for j in range(5):s.cone((sign*(2+j*1.8),13,12),.6,3,CREAM,angle=math.pi)
+        if k=='frilled_lizard':
+            for j in range(26):
+                a=j*math.tau/26;p=(24*math.cos(a),15+24*math.sin(a),-2)
+                s.fin([(0,15,-3),p,(24*math.cos(a+.24),15+24*math.sin(a+.24),-2)],.7,(.79,.61,.43))
+                s.rod([(0,15,-1),p],.5,warm)
+        if k=='bearded_dragon':
+            s.fin([(-10,13,6),(0,0,8),(10,13,6)],1.5)
+            for j in range(15):s.cone((-10+j*1.4,11-abs(j-7)*.7,8),.6,4,warm,angle=math.pi)
+        if k in ('horned_lizard','thorny_devil'):
+            for j in range(30):
+                a=j*2.399;s.rod([(math.cos(a)*9,14+math.sin(a)*7,5),(math.cos(a)*15,14+math.sin(a)*13,7)],.9,warm)
+        for sign in (-1,1):s.rod([(sign*7,-9,0),(sign*16,-20,3)],2)
+        return s
+    # Full bodies have an upright or diagonal anatomical display with complete
+    # toes, varied tail gestures and genuine crest/membrane/skin landmarks.
+    width={'gecko':7,'komodo':12,'gila_monster':11,'skink':6,'salamander':7,'newt':6,'draco':6}.get(k,8)
+    height=22 if k in ('komodo','sailfin_lizard','skink') else 17
+    s.ell((0,0,0),(width,height,5));s.face((7 if k!='komodo' else 10,7,5),(0,height+3,0),(4,2.5,3),warm)
+    tail=[(0,-height+3,0),(-6,-height-13,0),(5,-height-23,0),(17,-height-20,0)]
+    if k=='chameleon':tail=[(0,-14,0),(-16,-21,0),(-24,-12,0),(-19,-3,0),(-11,-6,0),(-13,-13,0)]
+    if k=='skink':tail=[(0,-height+3,0),(7,-height-15,0),(0,-height-30,0)]
+    s.rod(tail,2.5)
+    for sign in (-1,1):
+        for y in (-8,9):
+            length=17 if k in ('gecko','draco','basilisk') else (10 if k=='skink' else 13)
+            s.rod([(sign*width*.7,y,0),(sign*length,y-3,2),(sign*(length+3),y+3,3)],1.3 if k!='komodo' else 2)
+            for j in range(4):
+                p=(sign*(length+3+j*.7),y+5+j,3);s.rod([(sign*(length+3),y+3,3),p],.4)
+                if k=='gecko':s.ell(p,(1.2,1.2,.6),(.78,.67,.43))
+    if k in ('iguana','basilisk','sailfin_lizard','tuatara','newt'):
+        for j in range(15):
+            y=-height+j*(height*2/14);h=8 if k in ('basilisk','sailfin_lizard') else 4
+            s.fin([(-width*.3,y,-3),(-width-h,y+2,-3),(-width*.3,y+4,-3)],.7,(.62,.75,.55))
+        if k=='iguana':s.ell((0,height-5,5),(5,7,1.5),(.76,.67,.45))
+    if k=='chameleon':
+        for sign in (-1,1):s.ell((sign*5,height+3,3),(3,3,3));s.eye_front(sign*5,height+3,5.7,1.1)
+        s.rod([(0,height,7),(5,height+2,16),(1,height+5,23)],.55,PINK)
+    if k=='draco':
+        for sign in (-1,1):
+            s.fin([(sign*4,10,-1),(sign*25,14,-2),(sign*29,-7,-1),(sign*5,-12,-1)],.7,(.83,.66,.43))
+            for j in range(5):s.rod([(sign*4,4,-.2),(sign*(24+j),12-j*5,-.2)],.4,warm)
+    if k in ('gila_monster','salamander'):
+        for j in range(40):
+            a=j*2.399;rr=math.sqrt((j+.5)/40);s.ell((rr*width*math.cos(a),rr*height*math.sin(a),4.6),(1.5 if k=='gila_monster' else 2,1.4,.7),(.82,.63,.45) if k=='gila_monster' else (.87,.74,.42))
+    if k=='newt':s.ell((0,0,4.7),(4,height*.8,1),(.82,.63,.45))
+    if k in ('skink','komodo'):s.rod([(0,height,7),(0,height-3,15),(-3,height-7,18)],.65,(.47,.61,.75) if k=='skink' else PINK)
+    return s
+
+MARINE_REBUILT={'beluga','walrus','seal','sea_lion','manatee','orca','dolphin'}
+def marine_portrait(spec,color):
+    k=spec.key;s=Sculpture(color)
+    if k=='dolphin':
+        s.rod([(-20,-16,0),(-17,0,0),(-5,15,0),(12,18,0)],6)
+        s.ell((14,17,0),(9,6,5));s.ell((25,14,0),(10,2.5,3));s.eye_side(18,19,4.6,1.3)
+        for sign in (-1,1):s.fin([(-8,9,sign*4),(-15,0,sign*19),(1,5,sign*5)],1.1,(.62,.77,.80))
+        s.fin([(-19,-12,0),(-31,-20,0),(-21,-23,0),(-9,-19,0)],1.5)
+        s.fin([(-13,10,0),(-21,20,0),(-1,16,0)],1)
+        return s
+    if k=='orca':
+        s.ell((0,-3,0),(17,24,10));s.ell((0,12,0),(15,13,11));s.ell((0,4,9),(10,15,3),CREAM)
+        for sign in (-1,1):
+            s.ell((sign*11,17,7),(5,3,2),CREAM);s.eye_front(sign*9,16,9,1.2)
+            s.ell((sign*20,-3,0),(12,4,2),angle=sign*.4)
+        s.cone((0,18,-6),4,22)
+        return s
+    if k=='sea_lion':
+        s.ell((0,-10,0),(16,11,9));s.rod([(0,-2,0),(0,14,0),(3,29,0)],5);s.face((7,7,6),(3,31,0),(5,3,4),CREAM)
+        for sign in (-1,1):s.ell((sign*15,-11,0),(12,3,4));s.ell((sign*7,32,0),(1.5,2.4,1))
+    elif k=='walrus':
+        s.ell((0,0,0),(20,18,12));s.face((17,12,10),(0,19,0),(11,5,5),(.83,.72,.57))
+        for sign in (-1,1):
+            s.rod([(sign*8,14,13),(sign*9,2,17),(sign*7,-6,17)],2.2,CREAM)
+            for j in range(8):s.rod([(sign*4,14+j*.5,13),(sign*(13+j*.7),13+j*.6,16)],.3,CREAM)
+            s.ell((sign*20,-12,0),(10,3,5))
+    else:
+        s.ell((0,-6,0),(16 if k!='manatee' else 20,20,10));s.face((13,11,9),(0,20,0),(9 if k=='manatee' else 7,4,5),(.83,.85,.73))
+        if k=='beluga':s.ell((0,29,1),(12,9,9));s.ell((0,16,11),(8,3,5))
+        for sign in (-1,1):s.ell((sign*17,-2,0),(9,4,3),angle=sign*.5)
+        if k=='seal':
+            for j in range(25):
+                a=j*2.399;s.ell((math.cos(a)*12,math.sin(a)*14-5,8),(.9,.7,.4),(.52,.64,.65))
+        if k=='manatee':
+            for sign in (-1,1):
+                for j in range(7):s.rod([(sign*6,15+j*.5,13),(sign*(14+j*.4),15+j,15)],.3,CREAM)
+    return s
+
+MINERAL_LAYOUTS={
+ 'quartz':'cluster','pyrite':'three cubes','fluorite':'single octahedron','calcite':'rhombo twins',
+ 'gypsum':'fan blades','aragonite':'radial needles','halite':'stepped pair','bismuth':'hopper monument',
+ 'stibnite':'needle fountain','kyanite':'blade spread','tourmaline':'single fluted column','beryl':'single flat column',
+ 'garnet':'faceted pair','magnetite':'stacked octahedra','malachite':'rounded crust','hematite':'iron rose',
+ 'sulfur':'three crystals','copper':'branch specimen','azurite':'blue rosette','cuprite':'single ruby octahedron',
+ 'chrysocolla':'broad crust','goethite':'stalactite group','lepidocrocite':'plate spray','rutile':'twinned needles',
+ 'anatase':'single bipyramid','brookite':'tabular pair','cassiterite':'knee twins','sphalerite':'tetrahedron group',
+ 'galena':'cleavage block pair','chalcopyrite':'wedge trio','bornite':'massive nugget','molybdenite':'hexagonal flakes',
+ 'wulfenite':'thin square stack','vanadinite':'hexagonal barrels','apatite':'two hexagonal columns',
+ 'scheelite':'single bipyramid','celestine':'long prism group','barite':'tabular fan',
+ 'strontianite':'branching needles','smithsonite':'botryoidal dome','rhodochrosite':'pink rhombo pair','dioptase':'short emerald prisms',
+}
+def mineral_composition(spec,color,parts):
+    k=spec.key;layout=MINERAL_LAYOUTS[k];s=Sculpture(color)
+    # Single crystals, twins and groups are materially different viewing choices.
+    if layout.startswith('single'):
+        ranked=sorted(parts,key=lambda p:np.prod(np.maximum(np.ptp(p[0][0][:,:3],axis=0),.1)),reverse=True)
+        parts=ranked[:1]
+    elif any(word in layout for word in ('pair','twins','trio','three','two')):
+        count=3 if 'three' in layout or 'trio' in layout else 2
+        ranked=sorted(parts,key=lambda p:np.ptp(p[0][0][:,1]),reverse=True)[:count]
+        arranged=[]
+        for j,p in enumerate(ranked):
+            lo,hi=_bounds([p]);center=(lo+hi)*.5
+            arranged+=_transform([p],angle=(j-(count-1)*.5)*.23,offset=np.array([(j-(count-1)*.5)*13,0,0])-center)
+        parts=arranged
+    if k=='tourmaline':
+        lo,hi=_bounds(parts);x=(lo[0]+hi[0])*.5
+        for j in range(7):s.rod([(x-2+j*.65,lo[1]+2,hi[2]),(x-2+j*.65,hi[1]-2,hi[2])],.25,(.71,.83,.73))
+    if k in ('malachite','smithsonite','chrysocolla'):
+        for j,p in enumerate(parts):
+            v=p[0][0];lo=v[:,:3].min(0);hi=v[:,:3].max(0);c=(lo+hi)*.5
+            if hi[0]-lo[0]>5:
+                for a in np.linspace(0,math.pi,3):s.ell((c[0]+math.cos(a)*2,c[1]+math.sin(a)*2,hi[2]),(.6,.6,.3),(.77,.84,.67))
+    return parts+s.parts
+
+_GILLED={'fly_agaric','shiitake','oyster_mushroom','enoki','king_oyster','shaggy_inkcap','saffron_milkcap','shaggy_parasol','amanita_caesarea','destroying_angel','inkcap','blewit'}
+def fungus_details(spec,color,parts):
+    k=spec.key;s=Sculpture(color)
+    if k in _GILLED:
+        caps=[]
+        for p in parts:
+            v=p[0][0];lo=v[:,:3].min(0);hi=v[:,:3].max(0);span=hi-lo
+            if span[0]>span[1]*1.6 and span[0]>6:caps.append((lo,hi))
+        for lo,hi in caps[:5]:
+            c=(lo+hi)*.5;rx=(hi[0]-lo[0])*.43;rz=(hi[2]-lo[2])*.43;y=lo[1]+.2
+            for j in range(18):
+                a=j*math.tau/18;s.rod([(c[0]+rx*.22*math.cos(a),y,c[2]+rz*.22*math.sin(a)),(c[0]+rx*math.cos(a),y,c[2]+rz*math.sin(a))],.23,(.73,.68,.53))
+    if k in ('fly_agaric','shaggy_parasol','amanita_caesarea'):parts=_transform(parts,angle=.13)
+    if k in ('morel','black_trumpet','stinkhorn'):parts=_transform(parts,angle=-.10,scale=(.91,1.08,.95))
+    return parts+s.parts
+
+def marine_details(spec,color,parts):
+    k=spec.key;s=Sculpture(color)
+    if k in ('orca','dolphin','blue_whale','humpback','sperm_whale','beluga','narwhal','seal','sea_lion','manatee','dugong','walrus'):
+        v=parts[0][0][0];lo=v[:,:3].min(0);hi=v[:,:3].max(0);c=(lo+hi)*.5;rad=(hi-lo)*.5
+        s.ell((c[0]+rad[0]*.15,c[1]-rad[1]*.38,c[2]+rad[2]*.5),(rad[0]*.65,rad[1]*.5,rad[2]*.43),(.87,.89,.77))
+        if k=='orca':s.ell((c[0]+rad[0]*.62,c[1]+rad[1]*.32,c[2]+rad[2]*.69),(rad[0]*.1,rad[1]*.24,.7),CREAM)
+        if k=='humpback':
+            for j in range(14):s.ell((c[0]+rad[0]*(.32+(j%7)*.08),c[1]+(j//7)*2,hi[2]*.85),(.6,.6,.5),CREAM)
+        if k in ('dolphin','beluga'):parts=_transform(parts,angle=.17)
+        elif k in ('blue_whale','sperm_whale'):parts=_transform(parts,angle=-.08,scale=(1.06,.93,1))
+    if k in ('octopus','squid','cuttlefish'):
+        for p in parts[1:11]:
+            v=p[0][0];lo=v[:,:3].min(0);hi=v[:,:3].max(0)
+            if max(hi-lo)>10 and min(hi-lo)>1:
+                c=(lo+hi)*.5
+                for j in range(3):s.ell((c[0],c[1]-j*2,c[2]+2),(1,.7,.5),CREAM)
+    if k in ('jellyfish','comb_jelly','portuguese_manowar','sea_angel','sea_butterfly','blue_dragon'):parts=_transform(parts,angle=-.12)
+    if k in ('conch','whelk','nautilus','scallop','oyster','clam','mussel','abalone','limpet','razor_clam'):parts=_transform(parts,angle=.16)
+    return parts+s.parts
+
+def mammal_details(spec,color,parts):
+    k=spec.key;s=Sculpture(color)
+    body=parts[0][0][0];lo=body[:,:3].min(0);hi=body[:,:3].max(0);c=(lo+hi)*.5;rad=(hi-lo)*.5
+    if k in ('red_panda','raccoon','lemur','skunk','snow_leopard','numbat','paca','squirrel','hyena'):
+        if k in ('paca','snow_leopard','hyena'):
+            for j in range(32):
+                x=c[0]+rad[0]*(-.75+(j%8)*.21);y=c[1]+rad[1]*(j//8-1.5)*.34
+                z=c[2]+rad[2]*math.sqrt(max(.1,1-((x-c[0])/max(rad[0],.1))**2-((y-c[1])/max(rad[1],.1))**2))
+                if k=='snow_leopard':
+                    for a in (0,math.pi*.5,math.pi,math.pi*1.5):s.ell((x+math.cos(a)*.6,y+math.sin(a)*.6,z),(.4,.4,.3),(.50,.54,.52))
+                else:s.ell((x,y,z),(.7,.6,.4),CREAM if k=='paca' else BROWN)
+        elif k in ('squirrel','numbat'):
+            for j in range(5):
+                if k=='numbat':s.rod([(c[0]-rad[0]*.7+j*rad[0]*.3,c[1]-rad[1]*.4,hi[2]*.8),(c[0]-rad[0]*.7+j*rad[0]*.3,hi[1],c[2])],.7,CREAM)
+                else:s.rod([(lo[0]*.75,c[1]+(j-2)*1.2,hi[2]*.7),(hi[0]*.75,c[1]+(j-2)*1.2,hi[2]*.7)],.55,CREAM if j%2 else BROWN)
+        elif k=='skunk':
+            for z in (-2,2):s.rod([(lo[0]*.7,hi[1]-.5,z),(c[0],hi[1]+.5,z),(hi[0]*.7,hi[1]-.5,z)],1,CREAM)
+        elif k in ('red_panda','lemur'):
+            gl,gh=_bounds(parts)
+            for j in range(7):s.ell((gl[0]+3+j*2,gl[1]+7+j*.4,0),(1,2,2),CREAM if j%2 else BROWN)
+    if k=='wolf':
+        hinge=np.array([hi[0]*.75,c[1]+rad[1]*.4,0]);result=[]
+        for p in parts:
+            v=p[0][0];center=(v[:,:3].min(0)+v[:,:3].max(0))*.5
+            if center[0]>hinge[0]:
+                shifted=_transform([p],offset=-hinge);shifted=_transform(shifted,angle=.63,offset=hinge);result+=shifted
+            else:result.append(p)
+        parts=result
+    if k in ('kangaroo','jerboa','springhare','gerbil'):parts=_transform(parts,angle=.13,scale=(1.08,.95,1))
+    if k in ('microbat','colugo','flying_squirrel'):parts=_transform(parts,angle=.10,scale=(1.08,.94,1.06))
+    if k=='otter':parts=_transform(parts,angle=.12,scale=(1,.9,1.1),axis='y')
+    if k=='red_panda':
+        gl,gh=_bounds(parts);s.rod([(gl[0],gl[1]+2,-2),(gh[0]*.65,gl[1]+2,-2)],1.5,(.64,.52,.37))
+    return parts+s.parts
+
+def _paleo_details(spec,color,parts):
+    k=spec.key;s=Sculpture(color);lo,hi=_bounds(parts)
+    # Bony crests, dorsal plates and flight membranes receive a distinct tissue.
+    if k in ('spinosaurus','ouranosaurus','dimetrodon','amargasaurus','stegosaurus','kentrosaurus'):
+        transformed=[]
+        for (v,ix),t,m,r in parts:
+            center=(v[:,:3].min(0)+v[:,:3].max(0))*.5;extent=np.ptp(v[:,:3],axis=0)
+            if extent[2]<3 and center[1]>(lo[1]+hi[1])*.5:t=(.77,.54,.52)
+            transformed.append(((v,ix),t,m,r))
+        parts=transformed
+    if k in ('velociraptor','deinonychus','microraptor','archaeopteryx','pteranodon','quetzalcoatlus','rhamphorhynchus','dimorphodon'):
+        parts=_transform(parts,angle=.12)
+    if k in ('triceratops','styracosaurus','pachyrhinosaurus','protoceratops'):
+        # Existing complete frill anatomy is viewed from the front quarter.
+        parts=_transform(parts,angle=-.47,axis='y')
+    if k in ('tyrannosaurus','allosaurus','carnotaurus','baryonyx'):
+        body=parts[0][0][0];bl=body[:,:3].min(0);bh=body[:,:3].max(0);c=(bl+bh)*.5
+        for j in range(7):s.rod([(bl[0]*.6+j*(bh[0]-bl[0])*.1,bh[1]*.9,1),(bl[0]*.6+j*(bh[0]-bl[0])*.1,c[1],bh[2]*.9)],.6,(.52,.61,.51))
+    return parts+s.parts
+
+def _structural_materials(spec,color,parts,family):
+    palette=NATURE_STRUCTURE_PALETTES[family]
+    primary=_hex_rgb(COLORS[spec.key]);light=_hex_rgb(palette[1]);accent=_hex_rgb(palette[2])
+    result=[]
+    for (v,ix),t,m,r in parts:
+        if not np.allclose(t,color,atol=.015):
+            # Existing lava, liquid, nuclei, dust and starlight remain separate.
+            result.append(((v.copy(),ix.copy()),tuple(t),m,r));continue
+        if family in ('landforms','volcanic') and len(v)>700:
+            # Exposed faces and upper relief become separate geological surfaces.
+            tri=ix.reshape(-1,3);cent=v[tri,:3].mean(1);lo=v[:,1].min();hi=v[:,1].max()
+            normal=v[tri,3:].mean(1);classes=np.where(normal[:,1]<.1,0,np.where(cent[:,1]>(lo+hi)*.55,2,1))
+            for code,tint in ((0,accent),(1,primary),(2,light)):
+                chosen=tri[classes==code]
+                if len(chosen):result.append(((v.copy(),chosen.reshape(-1).copy()),tint,m,r))
+        else:
+            span=np.ptp(v[:,:3],axis=0)
+            tint=accent if max(span)<6 else (light if min(span)<max(span)*.12 else primary)
+            result.append(((v.copy(),ix.copy()),tint,m,r))
+    return result
+
+# Saturated pigments are used where the named species supplies them. Other
+# subjects retain naturally quiet skin, fur, shell and stone materials.
+COLORS.update({'peacock':'#459EAB','parrot':'#CF7D69','flamingo':'#DE8EA9','hummingbird':'#59AA94',
+ 'kingfisher':'#569FC4','quetzal':'#53A68F','roller_bird':'#67AACA','ladybird':'#D77F70',
+ 'morpho':'#629FC9','bee':'#D2AE65','bumblebee':'#CEAC68','fly_agaric':'#D88781',
+ 'chanterelle':'#DCB267','saffron_milkcap':'#D8A373'})
+for k,p in list(BUG_PALETTES.items()):BUG_PALETTES[k]=(COLORS[k],p[1],p[2])
+for k,p in list(FUNGUS_PALETTES.items()):FUNGUS_PALETTES[k]=(COLORS[k],p[1],p[2])
+
+def geometry(spec,color,base_parts):
+    """Core hook: return actual parts for every registered natural-history key."""
+    k=spec.key
+    if k not in ALL:return base_parts
+    family,row=RECIPES[k]
+    if k in INVENTORY_REVIEW24:return _normalized(inventory_review24(spec,color).parts)
+    if k in MARINE_LAST11:return _normalized(marine_last11(spec,color,base_parts))
+    if k in FUNGUS_REVIEW2:return _normalized(fungus_review2(spec,color).parts)
+    if k in BIRD_LAST29:return _normalized(bird_last29(spec,color).parts)
+    if k in BIRD_FOREST11:return _normalized(bird_forest11(spec,color).parts)
+    if k in FUNGUS_LAST15:return _normalized(fungus_last15(spec,color).parts)
+    if k in MAMMAL_REVIEW5:return _normalized(mammal_review5(spec,color).parts)
+    if k in FISH_LAST14:return _normalized(fish_last14(spec,color).parts)
+    if k in BIRD_REVIEW6:return _normalized(bird_review6(spec,color).parts)
+    if k in MAMMAL_V4:return _normalized(mammal_composition_v4(spec,color).parts)
+    if k in BIRD_V4:return _normalized(bird_composition_v4(spec,color).parts)
+    if k in MARINE_V4:return _normalized(marine_composition_v4(spec,color).parts)
+    if k in FISH_V4:return _normalized(fish_composition_v4(spec,color).parts)
+    if k in MINERAL_V4:return _normalized(mineral_composition_v4(spec,color).parts)
+    if k in REPTILE_V4:return _normalized(reptile_composition_v4(spec,color).parts)
+    if k in ARTHROPOD_V4:return _normalized(arthropod_composition_v4(spec,color).parts)
+    if k in PRIORITY:return _normalized(priority_mammal(spec,color).parts)
+    if family=='mammal':
+        if k in PORTRAITS:return _normalized(portrait_mammal(spec,color).parts)
+        rebuilt=arboreal_mammal(spec,color)
+        if rebuilt is not None:return _normalized(rebuilt.parts)
+    if family=='bird' and k in BIRD_PORTRAITS:return _normalized(bird_portrait(spec,color).parts)
+    if k in BUTTERFLIES:return _normalized(butterfly_geometry(spec,color).parts)
+    if k in BUG_REBUILD:return _normalized(arthropod_geometry(spec,color).parts)
+    if k in SNAKES:return _normalized(snake_geometry(spec,color).parts)
+    if k in ('frog','toad','tree_frog','axolotl','surinam_toad'):return _normalized(amphibian_geometry(spec,color).parts)
+    if k in REPTILE_NEW:return _normalized(reptile_geometry(spec,color).parts)
+    if k in B03_ART:return _normalized(b03_direction(spec,color))
+    if k in FUNGI_REBUILT_V3:return _normalized(fungal_composition(spec,color).parts)
+    if k in MARINE_MAMMAL_COMPOSITIONS:return _normalized(marine_mammal_composition(spec,color).parts)
+    if k in FISH_REBUILT:return _normalized(fish_redesign(spec,color).parts)
+    if k in MARINE_REDESIGNED:return _normalized(marine_redesign(spec,color,base_parts).parts)
+    if k in MARINE_REBUILT:return _normalized(marine_portrait(spec,color).parts)
+    if family in NATURE_STRUCTURE_PALETTES:return _normalized(_structural_materials(spec,color,base_parts,family))
+    if family=='bug':palette=BUG_PALETTES[k]
+    elif family=='fungus':palette=FUNGUS_PALETTES[k]
+    elif family=='reptile':palette=REPTILE_PALETTES.get(k,(COLORS[k],'E6D4AF','95B3A2'))
+    elif family=='marine':palette=MARINE_PALETTES.get(k,(COLORS[k],'E8DDC0','A6C8BD'))
+    elif family=='mineral':palette=(COLORS[k],'E1DCC4','99B9C1')
+    elif family=='bird':palette=(COLORS[k],'E7DFC5','7EACB4')
+    elif family=='fish':palette=(COLORS[k],'E1DCC0','87ADBF')
+    elif family=='paleo':palette=(COLORS[k],'E5D3AE','ACB9C8')
+    else:palette=(COLORS[k],'E6D5B8','9FAEA8')
+    palette=tuple(p if p.startswith('#') else '#'+p for p in palette)
+    parts=_anatomical_recolour(base_parts,color,palette,family)
+    if family=='mammal':parts=mammal_details(spec,color,parts)
+    elif family=='bird':parts=_bird_marks(spec,color,parts)
+    elif family=='fish':parts=_fish_marks(spec,color,parts)
+    elif family=='bug':parts=bug_details(spec,color,parts)
+    elif family=='fungus':parts=fungus_details(spec,color,parts)
+    elif family=='marine':parts=marine_details(spec,color,parts)
+    elif family=='mineral':parts=mineral_composition(spec,color,parts)
+    elif family=='paleo':parts=_paleo_details(spec,color,parts)
+    return _normalized(_eyes_with_glints(parts))
+
+def treatment(key):
+    """Honest key-level provenance for the parent visual inspection record."""
+    family,row=RECIPES[key]
+    if key in INVENTORY_REVIEW24:return {'level':'reconstructed','form':INVENTORY_REVIEW24[key]}
+    if key in MARINE_LAST11:return {'level':'recomposed' if key in ('conch','whelk') else 'reconstructed','form':MARINE_LAST11[key]}
+    if key in FUNGUS_REVIEW2:return {'level':'reconstructed','form':FUNGUS_REVIEW2[key]}
+    if key in BIRD_LAST29:return {'level':'reconstructed','form':BIRD_LAST29[key]}
+    if key in BIRD_FOREST11:return {'level':'reconstructed','form':BIRD_FOREST11[key]}
+    if key in FUNGUS_LAST15:return {'level':'reconstructed','form':FUNGUS_LAST15[key]}
+    if key in MAMMAL_REVIEW5:return {'level':'reconstructed','form':MAMMAL_REVIEW5[key]}
+    if key in FISH_LAST14:return {'level':'reconstructed','form':FISH_LAST14[key]}
+    if key in BIRD_REVIEW6:return {'level':'reconstructed','form':BIRD_REVIEW6[key]}
+    if key in MAMMAL_V4:return {'level':'reconstructed','form':MAMMAL_V4[key]}
+    if key in BIRD_V4:return {'level':'reconstructed','form':BIRD_V4[key]}
+    if key in MARINE_V4:return {'level':'reconstructed','form':MARINE_V4[key]}
+    if key in FISH_V4:return {'level':'reconstructed','form':FISH_V4[key]}
+    if key in MINERAL_V4:return {'level':'reconstructed','form':MINERAL_V4[key]}
+    if key in REPTILE_V4:return {'level':'reconstructed','form':REPTILE_V4[key]}
+    if key in ARTHROPOD_V4:return {'level':'reconstructed','form':ARTHROPOD_V4[key]}
+    if key in PRIORITY:return {'level':'reconstructed','form':PRIORITY[key]}
+    if key in PORTRAITS:return {'level':'reconstructed','form':MAMMAL_LAYOUTS[key]+'; new head/ears/muzzle/cheeks anatomy'}
+    if key in ('gorilla','bear','panda','meerkat','prairie_dog','marmot','tiger','orangutan','gibbon','sloth','koala','fox','dormouse'):
+        return {'level':'reconstructed','form':MAMMAL_LAYOUTS[key]+'; new torso, grasping limbs and facial layout'}
+    if key in BIRD_PORTRAITS:return {'level':'reconstructed','form':'folded-wing upper-body portrait with species-specific beak, face disc, crest or casque'}
+    if key in BUTTERFLIES:return {'level':'reconstructed','form':'raised bilateral forewings/hindwings, veins, antennae and real diagnostic tails/eyespots'}
+    if key in BUG_REBUILD:return {'level':'reconstructed','form':'new '+key+' anatomy: explicit body segmentation, wing plan, mouthparts, true limb arrangement and terminal structures'}
+    if key in SNAKES:return {'level':'reconstructed','form':'species-specific tapering coil/raised neck, head, hood/rattle/horns/paddle'}
+    if key in ('frog','toad','tree_frog','axolotl','surinam_toad'):return {'level':'reconstructed','form':'front-facing crouch or external gill display, separate belly, toes and prominent eyes'}
+    if key in REPTILE_NEW:return {'level':'reconstructed','form':'new full reptile anatomy: shell/scutes/flippers or frill/crest/dewlap/toes, articulated tail and face; no source body mesh reused'}
+    if key in B03_ART:return {'level':'recomposed','form':B03_FORM[key]}
+    if key in FUNGI_REBUILT_V3:return {'level':'reconstructed','form':FUNGI_REBUILT_V3[key]+'; separately authored fruiting body and diagnostic fertile surfaces'}
+    if key in MARINE_MAMMAL_COMPOSITIONS:return {'level':'reconstructed','form':MARINE_MAMMAL_COMPOSITIONS[key]}
+    if key in FISH_REBUILT:return {'level':'reconstructed','form':'GPU-review redesign: species-specific front/vertical/profile composition, diagnostic fins, mouth and true anatomical markings; deep pigment and contrasting tissues'}
+    if key in MARINE_REDESIGNED:return {'level':'recomposed' if key=='nautilus' else 'reconstructed','form':'GPU-review redesign: diagnostic '+key+' body plan, limbs, shell or mouth; deep pigment and contrasting tissues; parent nautilus shell geometry preserved' if key=='nautilus' else 'GPU-review redesign: new '+key+' body, articulated appendages and representative display pose with deep pigment and contrasting tissues'}
+    if key in MARINE_REBUILT:return {'level':'reconstructed','form':'new '+key+' composition: head portrait, upright pinniped or leaping body with muzzle, flippers and diagnostic skin/teeth'}
+    if family=='mammal':return {'level':'augmented','form':MAMMAL_LAYOUTS[key]+'; existing anatomy retained, anatomical markings/pose and tissue materials amended'}
+    if family=='bird':return {'level':'augmented','form':'existing species anatomy retained; separate head/wing/primary feather materials and feather tracts, flight/wading presentation'}
+    if family=='fish':return {'level':'augmented' if key in ('trout','pufferfish','porcupinefish','whale_shark','zebra_shark','garden_eel','moray','angelfish','discus','clownfish','triggerfish','archerfish','boxfish','lionfish','tuna','salmon','swordfish','marlin','flyingfish','arowana','arapaima','gar','pike','anglerfish','frogfish','catfish','sunfish','seahorse','razorfish','snipefish','manta','stingray','guitar_fish','electric_ray','skate','betta','goldfish') else 'materials_only','form':'existing '+row[-1]+' anatomy; fin/body materials, true flank markings and mouth details where applicable'}
+    if family=='bug':return {'level':'augmented' if key in ('dragonfly','damselfly','bee','bumblebee','wasp','hoverfly','ladybird','scarab','jewel_beetle','weevil','longhorn_beetle','stag_beetle','rhinoceros_beetle') else 'materials_only','form':'existing '+row[-1]+' anatomy; wing membranes/veins, elytra, legs and body tissues separated'}
+    if family=='fungus':return {'level':'augmented' if key in _GILLED or key in ('morel','black_trumpet','stinkhorn') else 'materials_only','form':'existing '+row[-1]+' fruiting body; cap/stipe material separation and actual gills when present'}
+    if family=='mineral':return {'level':'recomposed' if any(w in MINERAL_LAYOUTS[key] for w in ('single','pair','twins','three','trio','two')) or key in ('tourmaline','malachite','smithsonite','chrysocolla') else 'materials_only','form':MINERAL_LAYOUTS[key]+'; original crystal habit retained'}
+    if family=='marine':return {'level':'augmented' if key in ('orca','dolphin','blue_whale','humpback','sperm_whale','beluga','narwhal','seal','sea_lion','manatee','dugong','walrus','octopus','squid','cuttlefish','jellyfish','comb_jelly','portuguese_manowar','sea_angel','sea_butterfly','blue_dragon','conch','whelk','nautilus','scallop','oyster','clam','mussel','abalone','limpet','razor_clam') else 'materials_only','form':'existing '+row[-1]+' body plan; belly, tentacles/suckers, shell and soft tissues separated'}
+    if family=='paleo':return {'level':'augmented' if key in ('spinosaurus','ouranosaurus','dimetrodon','amargasaurus','stegosaurus','kentrosaurus','velociraptor','deinonychus','microraptor','archaeopteryx','pteranodon','quetzalcoatlus','rhamphorhynchus','dimorphodon','triceratops','styracosaurus','pachyrhinosaurus','protoceratops','tyrannosaurus','allosaurus','carnotaurus','baryonyx') else 'materials_only','form':'existing '+row[-1]+' silhouette; interpretive skin, membrane, plate and horn materials'}
+    return {'level':'materials_only','form':'existing '+row[-1]+' structure; substrate/relief or cytoplasm/capsid/appendage materials separated'}
+
+# GPU review refinement: deliberately deep base pigments and clear secondary
+# tissue colours. RGB hex values are decoded to linear light by _hex_rgb.
+_FISH_ART={
+ 'shark':('#386886','#DCE9DE','#183F5C'),'hammerhead':('#2A8F9A','#CBE4C8','#1B526E'),
+ 'sawfish':('#B9A04E','#E9DB9D','#387A75'),'manta':('#233D72','#D7DDD2','#356DA9'),
+ 'stingray':('#9B7348','#D9BC87','#4C6357'),'swordfish':('#296AA1','#DAE4D5','#14456B'),
+ 'marlin':('#2057A8','#D2DDD2','#6C4EA7'),'tuna':('#245B9E','#CBDDD9','#E0B447'),
+ 'salmon':('#658C5C','#D9CBA0','#D77765'),'trout':('#4D9B8A','#DBCE95','#C95772'),
+ 'pike':('#658841','#DDCE81','#BB923A'),'catfish':('#52658F','#C9CCA4','#9C8AB3'),
+ 'carp':('#C28D32','#E5C66A','#7C5C28'),'goldfish':('#ED8825','#F3CA69','#C95323'),
+ 'angelfish':('#D1D4AF','#F0E5BC','#263E4D'),'discus':('#22A9B0','#DBB75C','#E27634'),
+ 'betta':('#278A9F','#DC5C66','#2F4F92'),'seahorse':('#DBAD36','#F2D073','#8B7132'),
+ 'pipefish':('#5FAD80','#D7D884','#42775C'),'eel':('#566E4E','#C2C284','#303F38'),
+ 'moray':('#8C9F29','#D7CA75','#3B6046'),'pufferfish':('#D8BE39','#EEE0A0','#2B8791'),
+ 'porcupinefish':('#A67B43','#E7CF91','#6E512F'),'sunfish':('#5A8F9C','#C9D9C4','#2D6478'),
+ 'lionfish':('#A54B3D','#EAD5AA','#634B68'),'anglerfish':('#4B6075','#B7BA84','#E6C548'),
+ 'flyingfish':('#369DB6','#D2E5CC','#2D608E'),'flatfish':('#94844F','#D6C28A','#5E663E'),
+ 'triggerfish':('#7DB9A0','#E4BE5E','#2D6684'),'parrotfish':('#249F8D','#D3768D','#315CA4'),
+ 'clownfish':('#E77D28','#F1DFC0','#263D4B'),'sturgeon':('#4D7D8A','#CED0AE','#8A9E87'),
+ 'oarfish':('#A8B8B7','#E5D9AF','#C95E55'),'coelacanth':('#426CA5','#A8C6BB','#233F75'),
+}
+for _k,_p in _FISH_ART.items():COLORS[_k]=_p[0]
+
+def _fan_fin(s,anchor,radius,start,end,tint,stretch=1.,ribs=10):
+    a=np.asarray(anchor,float);outline=[]
+    for t in np.linspace(start,end,28):outline.append(tuple(a+np.array([math.cos(t)*radius,math.sin(t)*radius*stretch,0])))
+    s.fin([anchor,*outline],.75,tint)
+    for i in range(0,len(outline),max(1,len(outline)//ribs)):
+        p=outline[i];s.rod([tuple(a+np.array([0,0,.8])),(p[0],p[1],p[2]+.8)],.28,tuple(min(1,c*1.35+.015) for c in tint))
+
+def _side_fish(s,L,H,depth,body,belly,fin,eye=1.15,tail=12):
+    s.ell((0,0,0),(L,H,depth),body)
+    s.ell((L*.1,-H*.3,depth*.55),(L*.68,H*.47,depth*.48),belly)
+    s.eye_side(L*.67,H*.25,depth*.81,eye)
+    s.fin([(-L*.75,0,0),(-L-tail,H*.8,0),(-L-tail*.72,0,0),(-L-tail,-H*.8,0)],1,fin)
+    s.fin([(-L*.2,H*.7,0),(L*.05,H*1.8,0),(L*.35,H*.6,0)],.7,fin)
+    s.fin([(-L*.15,-H*.7,0),(-L*.4,-H*1.45,0),(L*.3,-H*.6,0)],.7,fin)
+    s.fin([(L*.4,0,depth*.5),(0,-H*.7,depth+5),(-L*.2,0,depth*.5)],.7,fin)
+    s.rod([(L*.5,H*.45,depth*.78),(L*.45,-H*.5,depth*.8)],.45,tuple(c*.65 for c in fin))
+
+FISH_REBUILT=set(_FISH_ART)
+def fish_redesign(spec,color):
+    k=spec.key;s=Sculpture(color);body,belly,fin=map(_hex_rgb,_FISH_ART[k]);ink=_hex_rgb('#263D4B')
+    if k in ('hammerhead','sawfish','manta','stingray'):
+        if k=='hammerhead':
+            s.ell((0,-2,0),(6,21,5),body);s.ell((0,20,1),(20,4,4),body)
+            for sign in (-1,1):s.eye_front(sign*18,21,4,1.4)
+            s.fin([(-4,8,0),(-20,-3,0),(-5,-4,0)],1,fin);s.fin([(4,8,0),(20,-3,0),(5,-4,0)],1,fin)
+            s.fin([(-2,-18,0),(-10,-36,0),(0,-29,0),(6,-37,0),(3,-18,0)],1,fin)
+            s.ell((0,14,4),(5,6,1.5),belly)
+        elif k=='sawfish':
+            s.ell((0,-9,0),(10,17,4),body);s.rod([(0,3,0),(0,35,0)],2,body)
+            for sign in (-1,1):
+                s.fin([(sign*3,-4,0),(sign*22,-14,0),(sign*6,-18,0)],1,fin)
+                for j in range(11):s.rod([(sign*1.8,6+j*2.5,0),(sign*5,6+j*2.5+.5,0)],.6,belly)
+                s.eye_front(sign*4,1,3.4,1)
+            s.fin([(-2,-23,0),(-9,-38,0),(0,-31,0),(5,-38,0),(3,-23,0)],.8,fin)
+        else:
+            if k=='manta':
+                s.fin([(0,14,0),(-31,8,0),(-17,-10,0),(0,-18,0),(17,-10,0),(31,8,0)],2.7,body)
+                s.ell((0,-1,1),(9,17,3),body)
+                for sign in (-1,1):s.rod([(sign*5,12,1),(sign*7,20,0),(sign*12,21,0)],1.5,body);s.eye_front(sign*8,12,2.5,1.1)
+                s.ell((0,-1,3.2),(7,11,.6),belly)
+                s.rod([(0,-16,0),(0,-30,0),(6,-39,0)],.65,fin)
+            else:
+                s.ell((0,3,0),(21,22,3.5),body)
+                s.fin([(-16,17,0),(-27,2,0),(-7,-18,0)],1.3,fin);s.fin([(16,17,0),(27,2,0),(7,-18,0)],1.3,fin)
+                s.rod([(0,-16,0),(-5,-30,0),(6,-38,0),(18,-30,0)],.65,fin)
+                for sign in (-1,1):s.eye_front(sign*5,13,3.5,1.2)
+                for j in range(32):
+                    a=j*2.399;rr=17*math.sqrt((j+.5)/32);s.ell((rr*math.cos(a),3+rr*math.sin(a),3.4),(.65,.65,.35),belly)
+        return s
+    if k in ('goldfish','betta'):
+        if k=='goldfish':
+            _side_fish(s,12,10,6,body,belly,fin,1.3,tail=3)
+            for z in (-2,2):
+                _fan_fin(s,(-10,0,z),24,math.pi*.55,math.pi*1.45,body,stretch=.85)
+                _fan_fin(s,(-9,-2,z),18,math.pi*.9,math.pi*1.7,belly,stretch=.8)
+            _fan_fin(s,(0,5,0),14,.6,2.5,fin,.7)
+        else:
+            _side_fish(s,12,5,4,body,_hex_rgb('#76C7B2'),fin,1.2,tail=2)
+            _fan_fin(s,(-8,0,0),27,math.pi*.45,math.pi*1.55,belly,.92,14)
+            _fan_fin(s,(0,2,0),18,.2,2.7,_hex_rgb('#2F8FAF'),.85)
+            _fan_fin(s,(0,-2,0),18,3.4,6.1,_hex_rgb('#A73F61'),.85)
+        return s
+    if k in ('angelfish','discus','sunfish','flatfish','triggerfish'):
+        if k=='angelfish':
+            s.ell((0,0,0),(12,17,3.3),body)
+            s.fin([(-5,-10,0),(-9,-32,0),(10,-7,0)],.7,body);s.fin([(-6,9,0),(-7,32,0),(10,8,0)],.7,body)
+            s.fin([(-10,0,0),(-25,10,0),(-25,-10,0)],1,fin)
+            for x in (-8,0,8):s.rod([(x,-13,2.9),(x,13,2.9)],1.3,fin)
+            for x in (5,9):s.rod([(x,-11,0),(x+3,-34,0)],.4,fin)
+            s.eye_side(8,4,3,1.35)
+        elif k=='discus':
+            s.ell((0,0,0),(23,24,4),body);s.fin([(-20,0,0),(-32,9,0),(-32,-9,0)],.8,fin)
+            for j in range(9):
+                x=-18+j*4.2;limit=21*math.sqrt(max(.03,1-(x/23)**2))
+                s.rod([(x+math.sin(y*.3)*1.2,y,3.6) for y in np.linspace(-limit,limit,23)],.65,fin)
+            s.eye_side(15,4,3.8,1.5);s.ell((22,0,0),(3,2,2),belly)
+        elif k=='sunfish':
+            s.ell((0,0,0),(16,24,7),body);s.ell((1,-2,5),(12,18,3),belly)
+            s.fin([(-5,17,0),(-13,41,0),(5,20,0)],1.6,fin);s.fin([(-5,-17,0),(-13,-38,0),(5,-20,0)],1.6,fin)
+            s.ell((-16,-1,0),(3,17,4),fin);s.eye_side(10,7,6.4,1.7);s.ell((16,1,0),(2.5,2.5,3),belly)
+        elif k=='flatfish':
+            s.ell((0,0,0),(28,15,2.8),body)
+            for j in range(42):
+                a=j*math.tau/42;s.rod([(26*math.cos(a),14*math.sin(a),0),(30*math.cos(a),18*math.sin(a),0)],.6,fin)
+            for p in ((16,5,2.8),(19,-1,2.8)):s.eye_front(*p,1.3)
+            for j in range(40):
+                a=j*2.399;rr=math.sqrt((j+.5)/40);s.ell((rr*24*math.cos(a),rr*11*math.sin(a),2.8),(1.3,.7,.4),belly if j%2 else fin)
+        else:
+            s.fin([(-16,0,0),(0,24,0),(20,4,0),(12,-15,0),(-6,-19,0)],3.5,body)
+            s.fin([(-14,0,0),(-31,11,0),(-29,-10,0)],1,fin)
+            s.rod([(3,18,0),(3,33,0)],1,fin);s.ell((21,4,0),(4,2,2),belly);s.eye_side(12,9,3.2,1.3)
+            s.rod([(-9,-8,3.7),(7,4,3.7),(12,12,3.7)],2,fin)
+            s.rod([(-4,-15,3.7),(11,-1,3.7)],1.2,belly)
+        return s
+    if k in ('catfish','moray','pufferfish','porcupinefish','anglerfish','trout'):
+        if k=='moray':
+            s.rod([(-12,-27,0),(-13,-7,0),(-3,12,0),(7,23,0)],7,body)
+            s.ell((9,24,0),(12,10,8),body);s.ell((10,17,7),(9,7,1.5),ink)
+            for j in range(7):s.cone((4+j*2,23,8),.7,4,belly,angle=math.pi)
+            s.eye_front(5,28,7,1.3);s.eye_front(15,28,6,1.3)
+            for j in range(24):
+                a=j*2.4;s.ell((math.cos(a)*9,math.sin(a)*19+2,6),(.9,.9,.5),fin)
+        elif k=='catfish':
+            s.ell((0,-14,0),(9,17,6),body);s.ell((0,13,0),(20,12,8),body);s.ell((0,6,7),(13,4,3),belly)
+            for sign in (-1,1):
+                s.eye_front(sign*11,19,6,1.5)
+                for j in range(3):s.rod([(sign*8,8+j,8),(sign*(20+j*3),8-j*5,7),(sign*(28+j*2),-2-j*6,6)],.45,belly)
+            s.fin([(-6,-24,0),(-12,-39,0),(0,-34,0),(12,-39,0),(6,-24,0)],1,fin)
+        elif k in ('pufferfish','porcupinefish'):
+            s.ell((0,0,0),(21,21,16),body);s.ell((0,-7,11),(15,12,7),belly)
+            for sign in (-1,1):s.eye_front(sign*9,8,13,2);s.ell((sign*23,-1,0),(7,3,2),fin,angle=sign*.3)
+            s.ell((0,0,17),(3.5,2,1),fin)
+            if k=='porcupinefish':
+                for j in range(62):
+                    a=j*2.399;phi=math.acos(1-2*(j+.5)/62);p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
+                    s.rod([p*np.array([20,20,15]),p*np.array([28,28,23])],.65,fin)
+            else:
+                for j in range(25):
+                    a=j*2.399;rr=17*math.sqrt((j+.5)/25);s.ell((rr*math.cos(a),rr*math.sin(a),14),(.9,.9,.6),fin)
+        elif k=='anglerfish':
+            s.ell((0,0,0),(24,22,15),body);s.ell((0,-3,13),(18,16,3),ink);s.ell((0,-9,16),(12,5,1),_hex_rgb('#A96B71'))
+            for j in range(18):
+                a=j*math.tau/18;p=(17*math.cos(a),-3+15*math.sin(a),16)
+                s.rod([p,(p[0]*.65,-3+(p[1]+3)*.65,18)],.7,belly)
+            for sign in (-1,1):s.eye_front(sign*15,15,11,1.6)
+            s.rod([(0,19,0),(-3,35,0),(12,40,0),(19,31,2)],.7,fin);s.ell((19,30,2),(3,4,3),_hex_rgb('#E7CF47'))
+        else:
+            s.ell((0,1,0),(19,22,12),body);s.ell((0,-8,9),(16,9,5),belly)
+            for sign in (-1,1):s.eye_front(sign*9,11,10,1.6);s.rod([(sign*17,0,0),(sign*28,-9,0)],1.3,fin)
+            for j in range(24):
+                a=j*2.399;rr=15*math.sqrt((j+.5)/24);s.ell((rr*math.cos(a),3+rr*math.sin(a),11),(.65,.65,.4),ink)
+            s.rod([(-16,-1,7),(0,-4,13),(16,-1,7)],1.5,fin)
+        return s
+    if k in ('seahorse','pipefish','eel','oarfish'):
+        if k=='seahorse':
+            pts=[(-10,-18,0),(-17,-20,0),(-20,-14,0),(-14,-9,0),(-4,-13,0),(1,-5,0),(-2,9,0),(5,23,0)]
+            for j in range(len(pts)-1):s.rod([pts[j],pts[j+1]],1+j*.45,body)
+            s.ell((8,24,0),(7,5,4),body);s.ell((17,21,0),(9,2,2),belly);s.eye_side(10,26,3.6,1.4)
+            for j in range(13):s.rod([(-3+math.sin(j*.5)*2,-9+j*2.5,3),(3+math.sin(j*.5)*2,-9+j*2.5,3)],.45,fin)
+            s.fin([(-3,4,0),(-14,13,0),(-8,-4,0)],.8,fin)
+            for j in range(4):s.cone((4+j*2,27,0),.8,4,fin)
+        elif k=='pipefish':
+            s.rod([(-7,-34,0),(-2,-4,0),(0,24,0)],1.8,body);s.ell((1,25,0),(4,3,3));s.rod([(3,25,0),(19,25,0)],1,belly);s.eye_side(1,26,2.7,1)
+            s.fin([(-1,4,0),(-8,8,0),(-6,-3,0)],.4,fin)
+        else:
+            pts=[(math.sin(j*.25)*17,j*1.6-32,math.sin(j*.13)*2) for j in range(41)]
+            for j in range(40):s.rod([pts[j],pts[j+1]],(2.5 if k=='eel' else 1.7)*(.35+.65*min(1,j/8)),body)
+            s.ell(pts[-1],(4,3,3),body);s.eye_front(pts[-1][0]+1,pts[-1][1]+1,3,1)
+            for j in range(0,40,2):
+                p=pts[j];s.fin([p,pts[min(j+2,40)],(p[0]-5,p[1]+2,p[2])],.5,fin)
+        return s
+    if k in ('lionfish','flyingfish'):
+        if k=='lionfish':
+            _side_fish(s,15,9,5,body,belly,fin,1.3,8)
+            for j in range(13):
+                a=.2+j*math.pi*.85/12;p=(-5+math.cos(a)*30,math.sin(a)*30,0)
+                s.rod([(-2,0,0),p],.8,body);s.rod([(-2,0,1),(p[0]*.7,p[1]*.7,1)],.3,belly)
+            _fan_fin(s,(3,-2,5),23,3.5,6.4,fin,.65)
+            for x in (-9,-3,3,9):s.rod([(x,-6,4),(x,7,4)],1,belly)
+        else:
+            s.ell((0,0,0),(5,25,4),body);s.eye_front(-2,18,3.3,1.1);s.eye_front(2,18,3.3,1.1)
+            for sign in (-1,1):
+                s.fin([(sign*3,12,0),(sign*32,8,0),(sign*29,-10,0),(sign*3,-5,0)],1,fin)
+                for j in range(7):s.rod([(sign*3,10-j*2,1),(sign*30,7-j*2.5,1)],.3,belly)
+            s.fin([(-3,-21,0),(-10,-39,0),(0,-29,0),(6,-36,0),(3,-21,0)],.8,fin)
+        return s
+    # The remaining named fish retain side profiles, but each has a different
+    # body proportion, anatomical fin plan and strongly separated tissue colours.
+    shapes={'shark':(28,9,6),'swordfish':(24,7,5),'marlin':(22,8,5),'tuna':(27,11,7),
+      'salmon':(24,9,6),'pike':(32,5,4),'carp':(19,14,7),'parrotfish':(22,13,7),
+      'clownfish':(19,11,6),'sturgeon':(30,6,5),'coelacanth':(23,13,8)}
+    L,H,D=shapes[k];_side_fish(s,L,H,D,body,belly,fin,1.3,12 if k not in ('carp','clownfish') else 7)
+    if k=='shark':
+        s.ell((L*.8,-H*.23,D*.55),(7,2,1),ink)
+        for j in range(7):s.cone((L*.55+j*1.2,-1,D*.8),.5,2.4,belly,angle=math.pi)
+        s.parts=_transform(s.parts,angle=.26)
+    if k in ('swordfish','marlin'):
+        s.rod([(L*.8,1,0),(L+25,4,0)],1 if k=='swordfish' else 1.5,body)
+        if k=='marlin':
+            s.fin([(-L*.5,H*.7,0),(-L*.3,26,0),(8,28,0),(L*.6,H*.4,0)],1,fin)
+            s.parts=_transform(s.parts,angle=.57)
+        else:s.parts=_transform(s.parts,angle=-.18)
+    if k=='tuna':
+        for j in range(6):
+            x=-L*.7+j*3
+            for sign in (-1,1):s.fin([(x,sign*H*.45,0),(x-2,sign*(H*.45+3),0),(x+2,sign*H*.45,0)],.5,fin)
+    if k in ('carp','parrotfish','coelacanth'):
+        for j in range(42):
+            x=-L*.65+(j%7)*L*.2;y=(j//7-2.5)*H*.25;z=D*math.sqrt(max(.1,1-(x/L)**2-(y/H)**2))
+            s.ell((x,y,z),(1.7,1.3,.35),belly if k=='carp' else fin)
+        if k=='parrotfish':s.ell((L,0,0),(4,4,4),_hex_rgb('#D0D3AF'))
+        if k=='carp':s.parts=_transform(s.parts,angle=.32)
+    if k=='salmon':s.rod([(-L*.6,0,D*.85),(L*.7,0,D*.85)],1.2,fin);s.ell((L*.95,-H*.2,0),(6,1.5,2),body)
+    if k=='pike':
+        s.ell((L*.9,0,0),(12,2,3),body)
+        for j in range(18):s.ell((-22+(j%9)*5,(j//9-.5)*3,3.7),(.7,1.4,.4),belly)
+    if k=='clownfish':
+        for x in (-12,0,12):
+            z=D*math.sqrt(max(.1,1-(x/L)**2));pts=[(x,-H*.76,z*.7),(x,0,z),(x,H*.77,z*.7)]
+            s.rod(pts,2.1,fin);s.rod([(a,b,c+.5) for a,b,c in pts],1.4,belly)
+    if k=='sturgeon':
+        for j in range(13):s.cone((-L*.7+j*3,H*.8,0),1,3,belly)
+    return s
+
+_MARINE_ART={
+ 'blue_whale':('#285E97','#9EC9CD','#173A68'),'humpback':('#354D68','#D3DED3','#6A9BA6'),
+ 'sperm_whale':('#586074','#B5C5B6','#334251'),'orca':('#172B3A','#EEE5CE','#214E72'),
+ 'dolphin':('#25949B','#B4D9C5','#1D5A7D'),'narwhal':('#718BA0','#CCD8C5','#3D566D'),
+ 'beluga':('#B7DCD6','#E4E7CE','#729FA8'),'walrus':('#986547','#E2C893','#604435'),
+ 'seal':('#638794','#C0D1B7','#385D70'),'sea_lion':('#956839','#D1AE75','#58482E'),
+ 'manatee':('#6C947E','#C8D2AA','#417064'),'dugong':('#589C8B','#B8D4AF','#366F6C'),
+ 'octopus':('#93529D','#DC8F95','#5D3B87'),'squid':('#CC674A','#E7BC86','#833A48'),
+ 'cuttlefish':('#408F84','#DDCD91','#254F66'),'nautilus':('#C68E49','#E8D3A1','#85543B'),
+ 'jellyfish':('#627CC1','#B7CADD','#9D71BB'),'starfish':('#D66E53','#E7AB77','#99484E'),
+ 'brittle_star':('#755796','#BB96B6','#433A6F'),'sea_urchin':('#485D9C','#78ABB4','#292F65'),
+ 'sand_dollar':('#C7B67A','#E2D5A3','#8F8151'),'sea_cucumber':('#648A4C','#BFC486','#3D633E'),
+ 'crab':('#D2633F','#EBC28A','#9F3E34'),'lobster':('#346F98','#C7B783','#183F69'),
+ 'shrimp':('#D48A7D','#E8CBA9','#8F5C69'),'hermit_crab':('#C16A42','#DCB578','#445F91'),
+ 'horseshoe_crab':('#80714B','#B7B383','#4A5E59'),'scallop':('#CB7B8C','#E4B39E','#934E72'),
+ 'clam':('#AFAE8B','#DDCCA7','#6E8178'),'mussel':('#2E5088','#92B9BA','#503D75'),
+}
+for _k,_p in _MARINE_ART.items():COLORS[_k]=_p[0];MARINE_PALETTES[_k]=_p
+MARINE_REDESIGNED=set(_MARINE_ART)
+
+def marine_redesign(spec,color,base_parts):
+    k=spec.key;s=Sculpture(color);body,light,accent=map(_hex_rgb,_MARINE_ART[k])
+    if k in ('orca','dolphin','beluga','walrus','seal','sea_lion','manatee'):
+        s=marine_portrait(spec,color)
+        # Source reconstruction already has a unique composition; strengthen its
+        # small secondary tissues without flooding the entire animal in white.
+        converted=[]
+        for (v,ix),t,m,r in s.parts:
+            t=np.array(t,float)
+            if np.allclose(t,color,atol=.01):t=body
+            elif t.mean()>.55 and not(k in ('orca','beluga') and t.min()>.65):t=light
+            converted.append(((v,ix),tuple(t),m,.40))
+        s.parts=converted;return s
+    if k=='blue_whale':
+        s.rod([(-26,-3,0),(-11,7,0),(9,9,0),(26,3,0)],8,body)
+        s.ell((26,2,0),(12,9,8),body);s.eye_side(29,5,7.3,1.3)
+        s.ell((17,-2,5),(18,4,4),light)
+        for j in range(7):s.rod([(7+j*3,-3,7),(8+j*3,2,7.4)],.45,accent)
+        for sign in (-1,1):s.fin([(-2,2,sign*4),(7,-12,sign*12),(10,0,sign*4)],1,accent)
+        s.fin([(-24,-2,0),(-38,9,0),(-31,-3,0),(-38,-12,0)],1.6,body)
+        return s
+    if k=='humpback':
+        s.ell((0,0,0),(11,27,9),body);s.ell((0,5,7),(8,23,3),light);s.ell((0,24,0),(10,9,9),body)
+        for sign in (-1,1):
+            s.rod([(sign*7,8,0),(sign*19,2,0),(sign*32,-13,0)],3,light)
+            s.eye_front(sign*6,26,7.4,1.3)
+            for j in range(7):s.ell((sign*(j%3*2+2),21+j*1.5,8),(.7,.7,.5),accent)
+        s.fin([(-2,-22,0),(-17,-34,0),(0,-29,0),(17,-34,0),(2,-22,0)],1.4,body)
+        return s
+    if k=='sperm_whale':
+        s.add(_transformed(box((29,23,20),5,5),(12,4,0)),body)
+        s.rod([(5,1,0),(-15,-3,0),(-27,-15,0)],7,body)
+        s.rod([(25,-7,7),(1,-8,7),(-7,-6,6)],1,light);s.eye_side(4,3,9,1.2)
+        s.fin([(-24,-12,0),(-39,-10,0),(-29,-20,0),(-20,-29,0)],1.5,accent)
+        s.fin([(-2,-2,6),(-8,-14,15),(3,-7,7)],1.2,light)
+        return s
+    if k in ('narwhal','dugong'):
+        s.ell((0,-6,0),(12,24,9),body);s.ell((0,15,0),(11,10,9),body)
+        for sign in (-1,1):
+            s.eye_front(sign*5,17,7.7,1.3);s.ell((sign*17,0,0),(10,3,2),accent,angle=sign*.5)
+        s.ell((0,4,7),(8,16,2),light)
+        s.fin([(-2,-25,0),(-17,-35,0),(0,-30,0),(17,-35,0),(2,-25,0)],1.7,accent)
+        if k=='narwhal':
+            s.rod([(1,18,8),(23,42,8)],1.3,light)
+            for j in range(12):s.ell((2+j*1.7,19+j*1.8,8),(1.3,.5,1.3),accent)
+            for j in range(30):
+                a=j*2.399;s.ell((math.cos(a)*9,math.sin(a)*20,7),(.7,.7,.4),accent)
+        else:
+            s.ell((0,10,8),(9,5,5),light)
+            for sign in (-1,1):s.rod([(sign*5,10,12),(sign*10,8,15)],.3,accent)
+        return s
+    if k in ('octopus','squid','cuttlefish'):
+        if k=='octopus':
+            s.ell((0,14,0),(15,18,12),body)
+            for sign in (-1,1):s.eye_front(sign*8,13,10,1.8)
+            for j in range(8):
+                a=j*math.tau/8
+                pts=[(math.cos(a)*7,-1,math.sin(a)*4),(math.cos(a)*23,-16,math.sin(a)*10),(math.cos(a+.35)*31,-21,math.sin(a+.35)*11),(math.cos(a+.6)*30,-10,math.sin(a+.6)*10)]
+                for t in range(3):s.rod([pts[t],pts[t+1]],3-t*.7,body if j%2 else accent)
+                for t in range(4):
+                    p=np.array(pts[1])*(1-t/4)+np.array(pts[2])*(t/4);s.ell(p+np.array([0,1.5,2]),(1.5,.8,1),light)
+        elif k=='squid':
+            s.add(lathe([(0,40),(5,31),(10,12),(7,0),(0,-3)],32),body)
+            for sign in (-1,1):
+                s.fin([(sign*4,32,0),(sign*20,17,0),(sign*8,6,0)],1,accent)
+                s.eye_front(sign*5,-1,5,1.4)
+            for j in range(8):
+                x=(j-3.5)*1.7;s.rod([(x,-4,0),(x*2,-19,0),(x*1.7+math.sin(j)*5,-27,2)],1.1,light)
+            for sign in (-1,1):
+                s.rod([(sign*3,-4,0),(sign*14,-26,0),(sign*25,-39,0)],.8,accent);s.ell((sign*25,-39,0),(3,5,2),body)
+        else:
+            s.ell((0,8,0),(17,26,6),body);s.ell((0,-13,0),(13,7,6),light)
+            for sign in (-1,1):
+                s.eye_front(sign*9,-12,5,1.6)
+                for j in range(25):
+                    y=-13+j*1.8;x=sign*(17+math.sin(j*.8)*2);s.ell((x,y,0),(3.2,2,1.3),accent)
+            for j in range(14):s.rod([(-12,-10+j*3.1,5.3),(0,-8+j*3.1,6),(12,-10+j*3.1,5.3)],.55,light)
+            for j in range(8):s.rod([((j-3.5)*2,-15,0),((j-3.5)*3,-27,0),((j-3.5)*2,-30,1)],1.1,body)
+        return s
+    if k=='nautilus':
+        for (v,ix),t,m,r in base_parts:
+            span=np.ptp(v[:,:3],axis=0);p=(v[:,:3].min(0)+v[:,:3].max(0))*.5
+            tint=body if max(span)>12 else (light if p[1]>0 else accent)
+            if max(t)<.3:tint=_hex_rgb('#253A42')
+            s.parts.append(((v.copy(),ix.copy()),tint,m,.38))
+        return s
+    if k=='jellyfish':
+        s.add(lathe([(0,12),(9,11),(17,6),(22,-3),(20,-6),(10,-1),(0,0)],40),body)
+        for j in range(22):
+            a=j*math.tau/22;x=19*math.cos(a);z=19*math.sin(a)
+            s.rod([(x,-5,z),(x+math.sin(j)*3,-22,z),(x+math.cos(j)*5,-40-j%4,z)],.45,accent)
+        for j in range(4):s.rod([((j-1.5)*5,-2,0),((j-1.5)*8,-18,0),((j-1.5)*5,-34,2)],2,light)
+        return s
+    if k in ('starfish','brittle_star','sea_urchin','sand_dollar','sea_cucumber'):
+        if k in ('starfish','brittle_star'):
+            s.ell((0,0,0),(8 if k=='starfish' else 5,8 if k=='starfish' else 5,3),body)
+            for j in range(5):
+                a=j*math.tau/5+math.pi/2
+                if k=='starfish':
+                    p=(27*math.cos(a),27*math.sin(a),0)
+                    s.fin([(-5*math.sin(a),5*math.cos(a),0),p,(5*math.sin(a),-5*math.cos(a),0)],3,body)
+                    s.rod([(0,0,2),(p[0]*.65,p[1]*.65,2)],2,body)
+                    for t in range(6):s.ell(((t+1)*3.7*math.cos(a),(t+1)*3.7*math.sin(a),3),(.7,.7,.4),light)
+                else:
+                    pts=[((4+i*1.1)*math.cos(a+math.sin(i*.25)*.12),(4+i*1.1)*math.sin(a+math.sin(i*.25)*.12),0) for i in range(24)]
+                    s.rod(pts,.9,body)
+                    for i in range(1,24,2):s.ell(pts[i],(1.3,1.3,.7),light)
+        elif k=='sea_urchin':
+            s.ell((0,0,0),(14,14,13),body)
+            for j in range(110):
+                a=j*2.399;phi=math.acos(1-2*(j+.5)/110);p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
+                s.rod([p*13,p*(25+(j%3)*2)],.6,accent if j%3 else light)
+        elif k=='sand_dollar':
+            s.ell((0,0,0),(24,25,2.4),body)
+            for j in range(5):
+                a=j*math.tau/5
+                for sign in (-1,1):
+                    pts=[]
+                    for t in np.linspace(0,math.pi,22):
+                        rr=11*(1-math.cos(t));side=sign*math.sin(t)*3
+                        pts.append((rr*math.cos(a)-side*math.sin(a),rr*math.sin(a)+side*math.cos(a),2.4))
+                    s.rod(pts,.45,accent)
+            ring=C.ring;ring(s,(0,0,0),23,24,.6,tint=light)
+        else:
+            pts=[(-24,-4,0),(-12,5,0),(0,7,0),(13,1,0),(23,-8,0)]
+            s.rod(pts,7,body)
+            for j in range(44):
+                x=-23+(j%11)*4.2;y=math.sin((x+23)/46*math.pi)*8+(j//11-1.5)*2
+                s.ell((x,y,6),(1,1,.8),accent)
+            for j in range(12):
+                a=j*math.tau/12;s.rod([(23,-7,0),(28,-5+math.cos(a)*5,math.sin(a)*5)],.7,light)
+        return s
+    if k in ('crab','lobster','shrimp','hermit_crab','horseshoe_crab'):
+        if k=='horseshoe_crab':
+            s.ell((0,8,0),(22,20,7),body);s.ell((0,-12,0),(13,11,5),body);s.rod([(0,-20,0),(0,-45,0)],1.3,accent)
+            for sign in (-1,1):
+                for j in range(5):s.rod([(sign*8,-8+j*4,0),(sign*20,-15+j*4,1)],1,accent)
+                s.eye_front(sign*10,13,6,1)
+            C.ring(s,(0,8,0),21,19,.9,tint=light)
+            return s
+        if k=='crab':
+            s.ell((0,0,0),(18,11,7),body)
+            for sign in (-1,1):
+                for j in range(4):s.rod([(sign*13,3-j*4,0),(sign*25,6-j*7,0),(sign*29,-1-j*7,1)],1.1,accent)
+                s.rod([(sign*12,7,0),(sign*25,17,0)],1.7,body);s.ell((sign*27,22,0),(6,8,3),body)
+                s.rod([(sign*27,22,0),(sign*34,30,0)],1.5,body);s.rod([(sign*27,22,0),(sign*23,32,0)],1.5,light)
+                s.rod([(sign*7,8,0),(sign*8,16,0)],1,accent);s.eye_front(sign*8,17,1.5,1.2)
+        elif k=='lobster':
+            s.ell((0,5,0),(9,15,6),body)
+            for j in range(8):s.ell((0,-10-j*3.6,0),(8-j*.55,2.6,5-j*.3),body);s.rod([(-6+j*.4,-10-j*3.6,3),(6-j*.4,-10-j*3.6,3)],.4,light)
+            for sign in (-1,1):
+                for j in range(5):s.rod([(sign*7,10-j*4,0),(sign*18,10-j*6,1)],.8,accent)
+                s.rod([(sign*7,13,0),(sign*18,24,0)],2,body);s.ell((sign*21,31,0),(7,10,3),body)
+                s.rod([(sign*21,31,0),(sign*28,41,0)],1.8,body);s.rod([(sign*21,31,0),(sign*18,42,0)],1.6,light)
+                s.rod([(sign*3,18,0),(sign*10,41,0),(sign*18,48,0)],.4,light)
+            s.fin([(-3,-33,0),(-15,-42,0),(0,-39,0),(15,-42,0),(3,-33,0)],1.1,accent)
+        elif k=='shrimp':
+            pts=[(-19,-12,0),(-20,1,0),(-9,13,0),(5,17,0),(20,12,0)]
+            for j in range(4):s.rod([pts[j],pts[j+1]],4+j*.5,body)
+            for j in range(10):s.ell((-18+j*3,7+math.sin(j*.3)*8,4),(1,3,.6),light)
+            s.eye_side(20,15,4.5,1.3)
+            for j in range(7):s.rod([(j*4-7,8,0),(j*4-14,-8,0),(j*4-11,-12,0)],.7,accent)
+            for sign in (-1,1):s.rod([(23,12,0),(32,24,sign*4),(22,34,sign*7)],.35,light)
+            s.fin([(-19,-9,0),(-33,-17,0),(-20,-19,0),(-9,-22,0)],1,accent)
+        else:
+            s.ell((-3,5,0),(17,18,10),accent)
+            pts=[((2+j*.28)*math.cos(j*.22)-3,5+(2+j*.28)*math.sin(j*.22),8) for j in range(55)]
+            s.rod(pts,1.4,light);s.ell((13,-9,4),(9,6,6),body)
+            for sign in (-1,1):
+                s.rod([(13,-8,sign*3),(sign*17,-17,sign*6)],1.2,body);s.ell((sign*19,-17,sign*6),(4,3,2),body)
+            s.eye_front(12,-3,9,1.1);s.eye_front(18,-3,8,1.1)
+        return s
+    if k in ('scallop','clam','mussel'):
+        if k=='scallop':
+            edge=[(25*math.cos(a),-12+29*math.sin(a),0) for a in np.linspace(0,math.pi,42)]
+            s.fin([(0,-24,0),*edge],3,body)
+            for j in range(19):
+                a=j*math.pi/18;s.rod([(0,-23,3),(24*math.cos(a),-12+28*math.sin(a),3)],.8,light if j%2 else accent)
+            s.fin([(-8,-19,0),(-15,-26,0),(15,-26,0),(8,-19,0)],2,body)
+        elif k=='clam':
+            s.ell((0,4,-3),(24,19,5),body);s.ell((0,-8,1),(23,14,4),body)
+            s.ell((0,-2,4),(18,6,2),accent);s.ell((0,-5,6),(14,3,2),light)
+            for j in range(14):
+                a=j*math.pi/13;s.rod([(0,-12,1),(21*math.cos(a),4+16*math.sin(a),1)],.5,light)
+        else:
+            s.ell((0,0,0),(13,29,7),body,angle=-.23);s.ell((1,-4,4),(10,22,3),accent,angle=-.23)
+            s.rod([(-2,-25,6),(7,-5,7),(5,17,5)],1.2,light)
+            for j in range(9):s.rod([(-8+j*.8,-21+j*2,5),(6,15+j*.4,5)],.35,light)
+        return s
+    return s
+
+
+# Second actual-GPU review: separate composition and anatomy, not six round torsos.
+MARINE_MAMMAL_COMPOSITIONS={
+ 'beluga':'curving three-quarter swimming whole body, high melon forehead, small beak, no dorsal fin, broad flukes',
+ 'walrus':'large side cheek and broad whisker pad portrait, two long ivory tusks with uneven viewing depth; no round torso',
+ 'seal':'long reclining body, tucked foreflipper, rear flippers, long lateral whiskers and spotted skin',
+ 'sea_lion':'alert seated S-neck and deep chest, weight-bearing long foreflippers, visible ear flaps and raised muzzle',
+ 'manatee':'large bifid muzzle and lip portrait, nostrils, bristle pads, eye folds and layered neck wrinkles',
+ 'dugong':'horizontal swimming body, downturned muscular muzzle, small pectoral flippers and wide crescent flukes',
+}
+def marine_mammal_composition(spec,color):
+    k=spec.key;s=Sculpture(color)
+    pale=_hex_rgb('#D9E1D3');ink=_hex_rgb('#263F46');ivory=_hex_rgb('#F0DBAA')
+    if k=='beluga':
+        # Back arches diagonally into a slim caudal peduncle: an entire swimming whale.
+        _variable_rod(s,[(-30,-18,-1),(-20,-17,0),(-8,-9,1),(1,6,0),(8,17,0)],[2.0,4.0,8.0,10.0,8.0])
+        s.ell((9,19,0),(10,11,8),pale);s.ell((15,15,5),(9,4,5),_hex_rgb('#A9C4C2'))
+        s.ell((18,12,6),(6,2.3,3),pale);s.eye_side(15,20,7.3,1.0)
+        s.rod([(15,11,9),(20,10.5,9),(24,11.5,8)],.35,ink)
+        s.fin([(-29,-17,0),(-41,-9,1),(-37,-20,1),(-29,-23,0),(-22,-27,0),(-20,-20,1)],1.6,color)
+        s.fin([(-1,3,5),(-14,-7,9),(-9,4,7),(1,9,5)],1.5,_hex_rgb('#91B9BD'))
+        s.fin([(6,4,-5),(15,-3,-9),(11,9,-6)],1.2,_hex_rgb('#91B9BD'))
+        s.ell((6,27,2),(2.2,.6,1.1),ink)
+    elif k=='walrus':
+        # Enlarged side face, cheek and jowl rather than a front-facing toy body.
+        s.ell((-5,6,-2),(22,25,15),_hex_rgb('#9B592F'),angle=.18)
+        s.ell((7,-2,9),(17,15,10),_hex_rgb('#B57C42'),angle=-.23)
+        s.ell((16,-4,14),(13,7,7),_hex_rgb('#D2A868'))
+        s.ell((21,0,16),(4,2.7,2),ink);s.eye_side(5,17,12.8,1.7)
+        _variable_rod(s,[(12,-8,18),(12,-20,20),(9,-34,19)],[2.8,2.1,.5],ivory)
+        _variable_rod(s,[(22,-8,10),(23,-18,13),(22,-30,13)],[2.4,1.8,.4],_hex_rgb('#CABB91'))
+        for j in range(11):
+            y=-1-j*.8;s.rod([(15,y,20),(29+j*.7,y-3,22),(35+j*.45,y-8,20)],.24,ivory)
+        for j in range(5):s.rod([(-20,5+j*3,8),(-15,4+j*3,12),(-9,4+j*3,13)],.3,_hex_rgb('#724429'))
+        s.ell((-21,11,0),(2,3,2),_hex_rgb('#724429'))
+    elif k=='seal':
+        # Relaxed long body resting sideways. Short front flipper lies over the belly.
+        s.ell((-5,-8,0),(29,12,10),_hex_rgb('#497B8A'),angle=.08)
+        s.ell((20,0,0),(11,10,8),_hex_rgb('#6C9B9C'),angle=.26)
+        s.ell((25,-3,6),(7,4,4),pale);s.ell((28,-1,9),(2,1.5,1.4),ink)
+        s.eye_side(24,5,6.7,1.45)
+        s.fin([(-31,-8,0),(-43,-4,0),(-40,-13,0),(-32,-14,0)],1.6,_hex_rgb('#375566'))
+        s.fin([(-31,-10,0),(-42,-18,2),(-30,-17,3)],1.3,_hex_rgb('#456E7A'))
+        s.fin([(11,-6,8),(-2,-14,13),(11,-14,10),(17,-8,6)],1.9,_hex_rgb('#345D70'))
+        for sign in (-1,1):
+            for j in range(7):s.rod([(25,-4+j*.5,9),(34+j*.7,-7+j*.85,sign*2+11)],.20,ivory)
+        for j in range(30):
+            a=j*2.399;x=-23+(j%10)*4.2;y=-8+math.sin(a)*6
+            s.ell((x,y,8.5),(.8+j%3*.3,.65,.25),_hex_rgb('#284C60'))
+    elif k=='sea_lion':
+        # A deep tapering chest and arched neck carry the raised head.
+        _variable_rod(s,[(-9,-19,0),(-4,-10,0),(0,3,0),(3,15,0),(11,24,0)],[13,14,9,5.5,5])
+        s.ell((14,26,0),(7,6,5),_hex_rgb('#795124'),angle=.18)
+        s.ell((21,27,3),(8,3.2,3.5),_hex_rgb('#B68542'),angle=.15)
+        s.ell((26,29,5),(2,1.3,1.2),ink);s.eye_side(16,29,4.3,1.15)
+        s.ell((8,28,-1),(1.4,2.7,1.4),_hex_rgb('#523D22'),angle=-.3)
+        for sign in (-1,1):
+            s.fin([(sign*4,-2,sign*4),(sign*23,-23,sign*5),(sign*26,-25,sign*3),(sign*11,-20,sign*2)],2.1,_hex_rgb('#5E4429'))
+        s.fin([(-17,-22,-2),(-29,-25,-2),(-23,-30,-1),(-7,-26,0)],1.5,_hex_rgb('#62492C'))
+        s.fin([(-8,-24,0),(4,-30,0),(11,-26,1),(0,-22,2)],1.5,_hex_rgb('#62492C'))
+        for j in range(4):s.rod([(17,24+j*.5,6),(28,22+j*.9,8)],.18,ivory)
+    elif k=='manatee':
+        # Head study: independently lobed prehensile lips dominate, with no torso stamp.
+        base=_hex_rgb('#427A68');lip=_hex_rgb('#9AAA76');fold=_hex_rgb('#254D48')
+        s.ell((0,8,-4),(23,23,15),base)
+        s.ell((-11,-4,10),(14,12,10),lip,angle=-.18);s.ell((11,-4,10),(14,12,10),lip,angle=.18)
+        s.ell((0,-15,6),(18,7,8),_hex_rgb('#6E9268'))
+        for sign in (-1,1):
+            s.eye_front(sign*19,13,6,1.6)
+            s.ell((sign*6,6,18),(2.8,1.3,1),fold,angle=sign*.2)
+            s.rod([(sign*19,18,3),(sign*22,15,5),(sign*22,10,5)],.55,fold)

```
