# Full comparison

[Index](README.md) · [Previous](part-029.md) · [Next](part-031.md)

```diff
+        for q in (-1,1):s.cone((q*10,-3,7),1.7,8,CORTEX,7,angle=q*.55)
+    elif f=='clavicle':
+        pts=[(-29,-6,-2),(-22,0,0),(-12,6,2),(0,5,2),(12,-4,0),(23,-6,-2),(29,-3,-2)]
+        s.tube(pts,[3.6,3,2.2,2.1,2.4,3,4.5],IVORY);cap(s,(-29,-6,-2),(2,4.4,4),CART);cap(s,(29,-3,-2),(4,2,4),CART)
+        ridge(s,[(-8,5,4),(10,-4,3),(20,-6,1)],CORTEX)
+    elif f=='scapula':
+        plate(s,[(-27,20,0),(17,18,0),(24,4,0),(-4,-29,0),(-25,-3,0)],IVORY,2)
+        s.tube([(-25,8,3),(-8,10,5),(11,10,7),(24,16,5)],[1.7,2,3,4],CORTEX)
+        cap(s,(23,7,0),(4,7,4),CART);s.tube([(17,15,5),(16,23,8),(8,24,9)],[2.7,2,1.3],IVORY)
+        ridge(s,[(-24,16,3),(-9,17,3),(8,16,3)],CORTEX,.5)
+    elif f=='sternum':
+        plate(s,[(-12,27,0),(12,27,0),(15,16,0),(9,8,0),(7,-20,0),(0,-31,0),(-3,-19,0),(-8,8,0),(-14,16,0)],IVORY,3)
+        for y in [-13,-4,5,15]:ridge(s,[(-8,y,4),(0,y-1,4),(8,y,4)],CORTEX,.5)
+        for q in (-1,1):
+            for y in [-14,-5,4,14]:cap(s,(q*9,y,0),(2.3,2,3),CART)
+    elif f=='rib':
+        pts=[(26,13,-1),(20,23,-2),(4,27,0),(-15,19,3),(-24,4,5),(-22,-12,7),(-11,-23,9),(5,-26,9)]
+        s.tube(pts,[2,2,2,2.6,3,3,2.5,2],IVORY);cap(s,(27,13,-1),(4,3,3),CART)
+        ridge(s,[(-23,2,7),(-20,-13,9),(-10,-23,11)],CORTEX,.6)
+    elif f in ('humerus','radius','ulna','femur','tibia','fibula'):
+        if f=='humerus':
+            s.tube([(0,-22,0),(-2,-9,0),(0,5,0),(1,20,0)],[4,3,3.3,5],IVORY)
+            cap(s,(-5,24,0),(8,7,7),CART);s.ell((6,22,1),(4,4,4),IVORY)
+            for x,r in [(-5,4),(4,6)]:cap(s,(x,-25,0),(r,4,5),CART)
+            s.ell((0,-17,3),(2,3,1),VOID);ridge(s,[(4,11,3),(5,1,3),(2,-6,3)])
+        elif f=='radius':
+            s.tube([(-4,-25,0),(-1,-12,0),(3,3,0),(0,20,0)],[6,3.7,2.6,2.5],IVORY)
+            loop(s,(0,24,0),5,4,1.7,CART,plane='xz');s.ell((0,23,0),(3.5,.7,3),VOID)
+            s.cone((-8,-27,0),2,8,IVORY,8,angle=-.4);cap(s,(1,-26,0),(5,2,4),CART)
+        elif f=='ulna':
+            s.tube([(0,-28,0),(-2,-11,0),(-3,9,0),(0,20,0)],[1.7,2.6,3.8,5],IVORY)
+            s.tube([(0,17,0),(-7,22,0),(-7,30,0),(2,31,0)],[3,3.5,4,3],IVORY)
+            s.ell((1,25,2),(4.8,5,1),CART);s.cone((3,-29,0),1.5,6,IVORY,7)
+        elif f=='femur':
+            s.tube([(2,-24,0),(3,-8,0),(0,10,0),(-2,20,0)],[5,3.5,3.8,5],IVORY)
+            s.rod([(-2,20,0),(-11,25,0)],3.5,IVORY);cap(s,(-14,27,0),(7,7,7),CART)
+            s.ell((6,22,-1),(4,6,4),IVORY)
+            for x in [-4,7]:cap(s,(x,-27,1),(5,5,6),CART)
+            ridge(s,[(2,14,-4),(5,-2,-4),(4,-18,-4)],CORTEX,1)
+        elif f=='tibia':
+            plate(s,[(-10,27,0),(11,27,0),(7,16,0),(3,2,2),(7,-25,0),(-3,-27,0),(-5,-11,0),(-3,6,0),(-8,17,0)],IVORY,4)
+            for x in [-6,6]:cap(s,(x,28,0),(6,2,6),CART)
+            ridge(s,[(0,18,6),(0,-19,5)],CORTEX,1);s.ell((1,16,6),(4,4,2),IVORY)
+            s.rod([(-3,-23,0),(-6,-31,0)],2.4,IVORY)
+        else:
+            s.tube([(-3,-29,0),(-2,-13,0),(0,7,0),(-1,24,0)],[2.3,1.3,1.5,2.7],IVORY)
+            cap(s,(-1,26,0),(3.6,4.5,3),CART);plate(s,[(-5,-24,1),(1,-24,1),(-1,-32,1),(-5,-34,1)],IVORY,2)
+            ridge(s,[(0,19,2),(1,-20,2)],CORTEX,.55)
+    elif f=='sacrum':
+        plate(s,[(-25,24,0),(-12,29,0),(12,29,0),(25,24,0),(17,6,4),(6,-24,8),(0,-30,8),(-7,-22,8),(-18,6,4)],IVORY,5)
+        for j in range(4):
+            y=16-j*10;w=13-j*2
+            for q in (-1,1):s.ell((q*w,y,7),(2.7,3.7,1.5),VOID)
+            ridge(s,[(-w+4,y-4,7),(0,y-5,9),(w-4,y-4,7)],CORTEX,.55)
+        cap(s,(0,27,0),(11,3,9),CART)
+    elif f=='coccyx':
+        for y,w,z in [(19,11,0),(4,8,2),(-8,5,5),(-18,3,7)]:s.ell((0,y,z),(w,7,w*.6),IVORY)
+        for x in [-8,8]:s.rod([(x,21,0),(x,31,0)],2,IVORY)
+        ridge(s,[(0,17,7),(0,3,8),(0,-16,10)],CORTEX,.7)
+    elif f=='patella':
+        plate(s,[(-17,12,0),(-11,24,0),(11,24,0),(19,11,0),(7,-19,0),(0,-28,0),(-9,-14,0)],IVORY,6)
+        ridge(s,[(0,21,-7),(1,0,-8),(0,-23,-7)],CORTEX,1)
+        for x,r in [(-8,7),(8,9)]:s.ell((x,5,-7),(r,16,1),CART)
+        for j in range(7):ridge(s,[(-12+j*4,15,7),(-5+j*1.7,-14,7)],CORTEX,.3)
+    elif f=='talus':
+        s.ell((0,4,0),(16,10,12),IVORY);cap(s,(0,12,0),(14,3,12),CART)
+        s.rod([(8,3,0),(21,-7,4)],6,IVORY);cap(s,(24,-9,5),(8,7,8),CART)
+        s.ell((-15,0,0),(5,8,8),IVORY);ridge(s,[(-10,9,12),(0,11,14),(10,8,12)],CORTEX,.6)
+    elif f=='calcaneus':
+        plate(s,[(-28,-14,0),(-27,7,0),(-14,17,0),(0,11,0),(12,20,0),(25,9,0),(22,-8,0),(9,-12,0),(-9,-22,0)],IVORY,9)
+        cap(s,(3,13,0),(13,4,10),CART);s.ell((-21,-8,10),(9,10,3),IVORY)
+        s.rod([(0,2,10),(15,2,13),(19,9,12)],3,IVORY);ridge(s,[(-15,13,10),(-3,2,11),(7,-3,11)],CORTEX,1)
+    elif f=='navicular':
+        s.tube([(-24,0,0),(-14,-7,3),(0,-9,5),(14,-5,3),(23,3,0)],[4,6,7,6,4],IVORY)
+        cap(s,(0,1,3),(15,4,6),CART);s.ell((-23,-1,2),(5,6,5),IVORY)
+        for x in [-9,2,11]:ridge(s,[(x,-12,10),(x+1,-4,10)],CORTEX,.7)
+    elif f=='cuboid':
+        plate(s,[(-19,-16,0),(-21,11,0),(-8,20,0),(19,13,0),(23,-13,0),(8,-21,0)],IVORY,10)
+        s.rod([(-18,-4,11),(-4,-10,12),(19,-6,11)],2.3,VOID)
+        for p,sz in [((0,15,0),(12,2,8)),((-18,0,0),(2,12,8))]:cap(s,p,sz,CART)
+    elif f=='scaphoid':
+        s.tube([(-22,-9,0),(-14,-1,2),(-7,8,3),(5,13,3),(19,8,1)],[7,5,4.3,6,7.5],IVORY)
+        cap(s,(18,10,5),(7,4,3),CART);s.ell((-18,-8,5),(6,5,3),CART);s.ell((-12,-11,7),(3,4,3),IVORY)
+    elif f=='lunate':
+        # Open curved body retains its concavity from every rotation angle.
+        pts=[(17*math.cos(a),19*math.sin(a),0) for a in np.linspace(.36,math.pi*1.87,70)]
+        s.tube(pts,[4.1+1.6*math.sin(j*math.pi/69)**2 for j in range(70)],IVORY)
+        inner=[(12*math.cos(a)+1,14*math.sin(a),3) for a in np.linspace(.48,math.pi*1.8,65)]
+        ridge(s,inner,CART,1.5)
+    elif f=='triquetrum':
+        plate(s,[(-23,-14,0),(0,24,0),(23,-12,0)],IVORY,9)
+        cap(s,(-8,-4,10),(7,8,1.5),CART);ridge(s,[(-20,-12,10),(0,19,10),(20,-10,10)],CORTEX,.8)
+    elif f=='pisiform':
+        s.ell((0,1,0),(11,15,10),IVORY);cap(s,(0,2,-9),(7,11,1),CART)
+        for x in [-9,9]:s.rod([(x,-26,-2),(x*.65,-12,-4),(x*.5,16,-4),(x,27,-4)],.8,PURPLE)
+        ridge(s,[(-7,9,8),(-8,0,9),(-4,-10,8)],CORTEX,.6)
+    elif f=='trapezium':
+        plate(s,[(-17,-14,0),(-18,14,0),(-5,22,0),(16,14,0),(20,-7,0),(8,-21,0)],IVORY,8)
+        H.surface(s,lambda u,v:(-17+34*u,13+5*(2*u-1)**2-5*(2*v-1)**2,-10+20*v),25,21,CART)
+        s.rod([(-16,-4,9),(-7,-11,11),(9,-10,11)],1,VOID)
+    elif f=='trapezoid':
+        plate(s,[(-20,-12,0),(-11,15,0),(10,21,0),(23,-10,0)],IVORY,8)
+        plate(s,[(-11,15,9),(10,21,9),(17,7,9),(-7,4,9)],CART,1)
+        ridge(s,[(-18,-10,9),(0,-13,11),(21,-9,9)],CORTEX,.8)
+    elif f=='capitate':
+        s.ell((0,16,0),(12,13,11),CART);s.rod([(0,8,0),(0,-12,0)],6,IVORY)
+        plate(s,[(-12,-8,0),(10,-7,0),(16,-24,0),(-14,-26,0)],IVORY,9)
+        ridge(s,[(-8,-12,10),(2,-15,11),(12,-19,10)],CORTEX,.8)
+    elif f=='hamate':
+        plate(s,[(-21,-14,0),(-14,17,0),(8,19,0),(23,-14,0),(0,-23,0)],IVORY,8)
+        s.tube([(3,-3,9),(6,9,15),(13,14,18),(15,6,19)],[3.7,3.2,2.7,1.5],IVORY)
+        cap(s,(-13,6,0),(3,9,9),CART)
+    elif f=='atlas':
+        loop(s,(0,0,0),24,17,3.5,IVORY,plane='xz')
+        for q in (-1,1):cap(s,(q*18,3,0),(7,4,9),CART);s.rod([(q*23,0,0),(q*31,0,0)],2,IVORY)
+        s.ell((0,1,-17),(5,4,3),IVORY);H.tilt(s,.65)
+    elif f=='axis':
+        loop(s,(0,-11,0),19,14,3,IVORY,plane='xz');s.ell((0,-9,9),(11,7,8),IVORY)
+        s.cone((0,-1,7),5,25,IVORY,9);cap(s,(0,22,7),(3.4,3,3.4),CART)
+        for q in (-1,1):cap(s,(q*13,-4,3),(6,2,7),CART)
+        s.rod([(0,-12,-14),(0,-11,-27)],2.5,IVORY);H.tilt(s,.25)
+    elif f=='sphenoid':
+        s.block((0,2,0),(16,17,12),IVORY)
+        for q in (-1,1):
+            plate(s,[(q*5,9,0),(q*17,26,0),(q*31,21,0),(q*25,-4,0),(q*9,-10,0)],IVORY,2)
+            plate(s,[(q*4,-2,1),(q*13,-6,1),(q*13,-28,1),(q*8,-22,1)],IVORY,2)
+            s.ell((q*14,2,3),(2,3,1),VOID);ridge(s,[(q*10,12,3),(q*23,13,3)],CORTEX,.8)
+    elif f=='ethmoid':
+        plate(s,[(-3,-23,0),(-3,28,0),(0,34,0),(4,25,0),(4,-23,0)],IVORY,1.5)
+        for q in (-1,1):
+            for j in range(3):loop(s,(q*12,-8+j*10,0),7,5,1.1,IVORY,plane='xz',start=0,end=math.pi*1.65)
+            for x in [q*7,q*13,q*19]:
+                for z in [-6,0,6]:loop(s,(x,10,z),2,2,.6,CORTEX,plane='xz')
+        H.tilt(s,.23)
+    else:raise KeyError(f)
+
+def vessels(s,branches,color=BLUE,r=1):
+    for pts in branches:s.rod(pts,r,color)
+
+def organ(s,f):
+    if f=='brain':
+        for q in (-1,1):
+            s.ell((q*11,3,0),(14,22,14),PINK)
+            for j in range(11):
+                y=-15+j*3.7;x=q*(9+3*math.sin(j))
+                s.rod([(q*2,y,12),(x,y+3,14),(q*20,y+1,10),(q*21,y-3,6)],1.15,CREAM)
+        s.rod([(0,-17,-5),(0,-30,-6)],3,PURPLE)
+        for x in [-8,8]:s.ell((x,-20,-7),(8,6,6),PURPLE)
+    elif f=='heart':
+        s.ell((-7,3,0),(13,18,10),RED,angle=-.25);s.ell((8,0,0),(13,20,10),RED,angle=.25)
+        s.cone((2,-14,0),10,15,RED,12,angle=math.pi)
+        s.tube([(-5,12,0),(-8,25,0),(-1,31,0),(10,25,0),(12,16,0)],[4,4,4,3.6,3],RED)
+        s.rod([(-15,7,-2),(-20,25,-2)],3.5,BLUE);s.rod([(6,11,5),(16,22,5),(25,20,5)],3,BLUE)
+        vessels(s,[[(-3,12,11),(-1,3,12),(4,-15,10)],[(0,1,12),(-11,-7,10)],[(2,-7,11),(14,-11,10)]],GOLD,.75)
+    elif f=='lung':
+        for q in (-1,1):
+            plate(s,[(q*4,-23,0),(q*25,-19,0),(q*23,8,0),(q*13,29,0),(q*7,18,0)],PINK,7)
+            ridge(s,[(q*7,9,8),(q*13,-2,8),(q*22,-7,8)],PURPLE,1)
+        s.rod([(0,31,0),(0,10,0)],3,CREAM)
+        vessels(s,[[(0,10,2),(-12,2,7),(-18,-13,8)],[(0,10,2),(12,2,7),(18,-13,8)],[(12,2,7),(20,8,8)],[(-12,2,7),(-20,8,8)]],BLUE,1.2)
+        for j in range(7):loop(s,(0,15+j*2,0),3.1,3.1,.5,CART,plane='xz')
+    elif f=='liver':
+        plate(s,[(-29,10,0),(-19,22,0),(11,20,0),(29,8,0),(12,-8,3),(5,-19,3),(-19,-18,3),(-28,-7,0)],RED,9)
+        s.rod([(3,19,10),(-1,1,12),(5,-16,11)],.8,PURPLE)
+        vessels(s,[[(-9,-2,11),(1,2,12),(15,4,10)],[(1,2,12),(5,13,11)]],BLUE,1.4)
+    elif f=='kidney':
+        s.tube([(9,22,0),(-4,27,0),(-19,15,0),(-22,-6,0),(-11,-23,0),(8,-22,0),(14,-12,0)],[5,9,10,10,9,7,4],RED)
+        for j in range(6):
+            a=-1.5+j*.6;x=-6+13*math.cos(a);y=14*math.sin(a);plate(s,[(0,0,11),(x-3,y-3,11),(x+3,y+3,11)],GOLD,1)
+        vessels(s,[[(9,0,7),(23,6,7)],[(9,-3,7),(23,-3,7)]],BLUE,1.8);s.rod([(7,-7,5),(13,-19,5),(14,-31,4)],1.5,CREAM)
+    elif f=='stomach':
+        s.tube([(-9,29,0),(-8,15,0),(-15,3,0),(-14,-13,0),(-1,-22,0),(15,-17,0),(22,-5,0),(27,-4,0)],[3,4,11,13,12,8,4,2.8],PINK)
+        for j in range(7):s.rod([(-20,5-j*4,10),(-11,3-j*4,12),(0,3-j*3,11),(11,0-j*2,8)],.7,RED)
+    elif f=='pancreas':
+        for j in range(19):
+            x=-25+j*2.8;y=2+4*math.sin(j*.2);r=7-j*.2;s.ell((x,y,math.sin(j)*2),(r,6-j*.15,5),GOLD)
+        s.rod([(-26,0,6),(-9,5,7),(9,5,6),(27,-1,3)],.9,CREAM)
+        s.rod([(-26,0,6),(-28,-13,5)],1.1,TEAL)
+    elif f=='spleen':
+        s.ell((0,2,0),(16,27,10),PURPLE,angle=-.3)
+        s.rod([(-7,19,9),(-9,7,11),(-6,-9,11),(0,-19,9)],1.1,CREAM)
+        vessels(s,[[(-8,3,11),(-22,1,11)],[(-8,3,11),(-4,17,11)],[(-8,3,11),(1,-12,11)]],RED,1.3)
+    elif f=='gallbladder':
+        s.ell((0,-7,0),(11,19,9),TEAL);s.tube([(0,8,0),(2,17,0),(10,22,0),(5,29,0)],[4,3,2,1.5],TEAL)
+        vessels(s,[[(-8,-13,8),(-5,0,9),(1,9,7)],[(1,9,7),(8,-4,8)]],GOLD,.55)
+    elif f=='smallintestine':
+        pts=[]
+        for j in range(7):
+            yy=22-j*7
+            pts.extend([(x,yy,math.sin(x*.15+j)*2) for x in np.linspace(-21 if j%2==0 else 21,21 if j%2==0 else -21,22)])
+        s.rod(pts,2.5,PINK)
+        for j in range(7):s.rod([(-22,22-j*7,0),(-3,-26,-4),(22,22-j*7,0)],.45,GOLD)
+    elif f=='colon':
+        pts=[(-22,-24,0),(-24,0,0),(-22,23,0),(-9,27,0),(11,22,0),(24,25,0),(24,-7,0),(13,-19,0),(5,-17,0),(1,-28,0)]
+        s.rod(pts,4.5,PINK)
+        for j,p in enumerate(pts[:-1]):s.ell(p,(5.3,5.3,5.3),CREAM if j%3==0 else PINK)
+        for x,y in [(-24,-10),(-24,11),(-8,25),(10,23),(24,13),(23,-1)]:loop(s,(x,y,0),4.8,4.8,.55,RED,plane='xz' if abs(x)>20 else 'xy')
+    elif f=='appendix':
+        s.ell((-10,11,0),(13,18,10),PINK);s.tube([(-10,-2,0),(-3,-13,0),(7,-23,0),(19,-20,0),(23,-10,0)],[3,3,2.5,2,1.3],PINK)
+        plate(s,[(-6,-4,-1),(15,-14,-1),(4,-25,-1)],CREAM,1)
+        vessels(s,[[(-6,-3,6),(3,-15,5),(16,-19,2)]],RED,.7)
+    elif f=='esophagus':
+        s.tube([(0,-28,0),(-2,-4,0),(2,28,0)],[6,5,6],PINK)
+        # Longitudinal window of muscle exposes a folded mucosal lumen.
+        for j in range(7):s.rod([(-3+j,-25,5),(-3+j+math.sin(j),0,6),(-3+j,26,5)],.6,CREAM)
+        for y in [-20,-10,0,10,20]:loop(s,(0,y,0),6,6,.55,RED,plane='xz',start=.2,end=math.pi*1.6)
+    elif f=='trachea':
+        s.rod([(0,29,0),(0,-5,0),(-19,-25,0)],4,CREAM);s.rod([(0,-5,0),(20,-23,0)],3.5,CREAM)
+        for j in range(12):loop(s,(0,-3+j*2.8,0),4.7,4.7,.8,CART,plane='xz',start=.2,end=math.tau-.2)
+        for q in [-1,1]:
+            for j in range(6):loop(s,(q*(4+j*2.8),-9-j*2.5,0),3.8,3.8,.65,CART,plane='xz')
+    elif f=='diaphragm':
+        H.surface(s,lambda u,v:(-29+58*u,13*math.sin(math.pi*u)*math.sin(math.pi*v),-21+42*v),41,31,RED)
+        for j in range(13):
+            a=j*math.tau/13;s.rod([(9*math.cos(a),10,7*math.sin(a)),(27*math.cos(a),0,20*math.sin(a))],.75,PINK)
+        s.ell((0,10,0),(10,1.6,7),CREAM);H.tilt(s,.65)
+    elif f=='bladder':
+        s.ell((0,3,0),(21,24,15),PINK)
+        for q in [-1,1]:s.rod([(q*9,17,-4),(q*18,29,-4)],1.3,CREAM)
+        s.rod([(0,-17,0),(0,-30,0)],3,RED)
+        plate(s,[(-8,-7,15),(8,-7,15),(0,-17,15)],GOLD,1)
+        for j in range(5):s.rod([(-13+j*6,16,13),(-15+j*6,2,16),(-8+j*3,-13,13)],.55,RED)
+    elif f=='thyroid':
+        for q in [-1,1]:s.ell((q*12,0,0),(9,23,8),RED,angle=q*.18)
+        s.rod([(-8,-5,0),(8,-5,0)],3.4,PINK)
+        for q in [-1,1]:
+            for j in range(8):s.ell((q*(10+3*math.sin(j)),19-j*5,7),(2,2.2,1),GOLD)
+    elif f=='thymus':
+        for q in [-1,1]:
+            for j in range(9):
+                y=24-j*5;w=3+j*.35;s.ell((q*(5+w*.4),y,math.sin(j)*2),(w,4,4),PINK if j%2 else GOLD)
+        s.rod([(0,28,0),(0,-21,0)],.7,CREAM)
+    elif f=='adrenal':
+        plate(s,[(-26,-16,0),(-6,25,0),(4,30,0),(27,-14,0),(10,-20,0),(-13,-20,0)],GOLD,6)
+        plate(s,[(-17,-10,7),(-3,15,7),(16,-10,7),(1,-17,7)],RED,1)
+        vessels(s,[[(-2,0,9),(3,-14,9),(9,-27,8)]],BLUE,1)
+    elif f=='pituitary':
+        s.ell((-7,-9,0),(12,14,10),RED);s.ell((9,-8,0),(9,12,9),GOLD)
+        s.rod([(3,2,-2),(1,29,-3)],3,CREAM);s.ell((0,27,-3),(8,3,6),PINK)
+        ridge(s,[(2,0,9),(0,-17,9)],PURPLE,.7)
+    elif f=='salivary':
+        for j in range(22):
+            a=j*2.4;r=5+(j%5)*3;s.ell((-8+r*math.cos(a),2+r*math.sin(a),math.sin(j)*4),(4,4.5,4),GOLD)
+        s.rod([(-5,3,10),(5,4,10),(12,8,9),(28,9,8)],1.3,CREAM)
+        for j in range(7):s.rod([(-4,3,9),(-16+3*j,-12+4*j,9)],.5,PINK)
+    elif f=='tonsil':
+        s.ell((0,0,0),(16,25,11),RED)
+        for x,y in [(-4,16),(6,11),(-7,4),(4,-4),(-5,-13),(3,-20)]:s.ell((x,y,10),(2,3,1.5),DARK);loop(s,(x,y,11),2.6,3.5,.5,PINK)
+    elif f=='lymphnode':
+        s.ell((0,0,0),(23,15,10),TEAL)
+        for j in range(11):
+            a=.15+j*math.pi*1.6/10;s.ell((17*math.cos(a),11*math.sin(a),7),(3,3,2),CREAM)
+        vessels(s,[[(5,-3,10),(18,-9,10),(28,-14,8)],[(-22,4,0),(-30,13,0)],[(-15,12,0),(-18,24,0)]],BLUE,1.2)
+        s.rod([(-10,0,10),(0,2,10),(13,-4,10)],1,GOLD)
+    elif f=='eye':
+        s.ell((0,0,0),(23,23,21),WHITE);s.ell((0,0,20),(12,12,3),TEAL);s.ell((0,0,23),(5,5,1.4),DARK)
+        for a in np.linspace(0,math.tau,29):s.rod([(6*math.cos(a),6*math.sin(a),23),(11*math.cos(a),11*math.sin(a),22)],.35,GOLD)
+        s.rod([(0,0,-18),(8,-5,-32)],4,PINK);cap(s,(-4,6,24),(2,2,1),WHITE)
+    elif f=='cochlea':
+        pts=[]
+        for a in np.linspace(0,math.pi*5.2,170):
+            r=24-a*1.1;pts.append((r*math.cos(a),r*math.sin(a),a*.3))
+        s.rod(pts,3,GOLD);s.rod([(23,0,0),(29,11,0),(24,22,0)],3,PINK)
+        for j in range(7):s.rod([(-4+j*4,-20,-2),(12,5,-10),(22,16,-14)],.5,BLUE)
+    elif f=='tongue':
+        s.ell((0,-2,0),(17,28,7),PINK);ridge(s,[(0,23,7),(0,7,8),(0,-19,7)],RED,.8)
+        for j in range(43):
+            x=math.sin(j*2.4)*14;y=-21+(j*7)%43;s.ell((x,y,7),(1,1.1,.7),GOLD if j%6==0 else RED)
+        for x in [-9,-4,4,9]:s.ell((x,13,7),(1.8,1.8,.8),CREAM)
+    elif f=='tooth':
+        s.ell((0,13,0),(18,16,13),WHITE)
+        for x,z in [(-9,-6),(9,-6),(-8,7),(8,7)]:s.ell((x,23,z),(8,7,7),CREAM)
+        for q in [-1,1]:s.tube([(q*9,3,0),(q*8,-13,0),(q*13,-29,0)],[7,4,1.2],IVORY)
+        plate(s,[(-2,21,14),(-6,8,14),(-3,-12,8),(0,-21,5),(3,-12,8),(6,8,14),(2,21,14)],GOLD,1)
+        s.rod([(0,14,16),(0,0,16),(-5,-17,10)],.8,RED)
+    elif f=='skin':
+        s.block((0,-17,0),(52,11,22),GOLD);s.block((0,-5,0),(52,12,22),RED);s.block((0,4,0),(52,5,22),PINK)
+        for j in range(22):s.ell((-24+(j*7)%49,-21+(j%3)*3,12),(2,2.4,1.2),CREAM)
+        s.rod([(-13,-14,12),(-17,-9,12),(-11,-3,12),(-15,4,12),(-14,18,9)],1,DARK)
+        vessels(s,[[(-26,-8,13),(-3,-11,13),(18,-9,13),(26,-3,13)]],BLUE,1)
+        for j in range(5):loop(s,(15,-7+j*.3,13),3,2,.5,CREAM)
+    elif f=='hairfollicle':
+        s.tube([(0,-27,0),(-7,-14,0),(-10,3,0),(-7,22,0),(1,33,0)],[6,5,3,2,1.3],DARK)
+        s.ell((0,-26,0),(8,9,7),PINK);s.tube([(-4,-18,3),(-11,1,3),(-10,16,3)],[7,5,3],CREAM)
+        for j in range(7):s.ell((2+j%3*3,4+j//3*4,0),(3,3,3),GOLD)
+        s.rod([(14,14,0),(-7,-4,4)],2,RED);vessels(s,[[(-6,-31,7),(0,-25,7),(4,-29,7)]],BLUE,.8)
+    elif f=='uterus':
+        s.tube([(-19,18,0),(-12,23,0),(0,20,0),(12,23,0),(19,18,0)],[2.5,4,12,4,2.5],PINK)
+        s.ell((0,3,0),(16,21,9),PINK);s.rod([(0,-13,0),(0,-29,0)],5,CREAM)
+        plate(s,[(-10,15,10),(10,15,10),(3,-12,10),(0,-21,10),(-3,-12,10)],RED,1)
+        for q in [-1,1]:s.rod([(q*16,20,0),(q*25,22,0),(q*29,16,0),(q*27,10,0)],1.4,RED)
+    elif f=='placenta':
+        s.ell((0,-3,0),(27,24,5),RED)
+        for j in range(16):
+            a=j*2.4;r=9+j%4*4;s.ell((r*math.cos(a),-3+r*.8*math.sin(a),5),(5,4,1.5),PINK)
+        s.rod([(0,-3,7),(6,6,8),(3,19,9),(9,29,10)],3,CREAM)
+        for j in range(13):
+            a=j*math.tau/13;s.rod([(0,-3,8),(12*math.cos(a),-3+9*math.sin(a),8),(24*math.cos(a),-3+19*math.sin(a),6)],.65,BLUE if j%2 else RED)
+    else:raise KeyError(f)
+
+ROCK_COLORS=[('#B8A19B','#6B7580','#D7CEC4'),('#687C7A','#283E40','#C4CEB9'),('#3F5550','#192B2E','#8A9A87'),('#6C8443','#314C36','#B0B374'),('#BE8B70','#675E69','#DDD0B0'),('#8D9CA2','#435F73','#D2D9C7'),('#C39F92','#645F82','#DED2A9'),('#C8B5A7','#786D78','#E9DFC5'),('#293C4E','#5C728B','#A8C3C2'),('#C5B6A3','#938C85','#E9E1C9'),('#8C8C9A','#3E455A','#D3CAC1'),('#8D8465','#494D55','#C3B694'),('#869C91','#4D6C66','#C5CCB5'),('#5F6878','#303F55','#A4B0B7'),('#CDB4AD','#936C72','#ECE1CF'),('#D9CFC5','#8D8C9E','#F0E7CE'),('#58746E','#273F40','#9DB0A2'),('#5A855C','#A2494F','#AEC49B'),('#537B59','#243D3A','#B2BF86'),('#666D82','#343644','#9C9AB1'),('#C7ACA2','#44445A','#EEE0CB'),('#A5A0A0','#475B63','#DBCFBD'),('#8A8175','#414D54','#CBB99A'),('#C99171','#85544F','#DFC9A5'),('#78837D','#3C4F53','#BAC0AD'),('#6F788D','#343E5B','#BBC0CF'),('#68777D','#394553','#C1B9A3'),('#313F49','#58616C','#9AA6AA'),('#C6B78B','#8D8D6A','#ECE0B5'),('#C1CEBF','#7D9C95','#E2E8D0'),('#AF5A37','#763A31','#D89F65')]
+
+def rock(s,f):
+    idx=[r[2] for r in ROCKS].index(f);base,shade,light=map(rgb,ROCK_COLORS[idx])
+    if f=='granite':
+        # Interlocking coarse feldspar/quartz, each grain has real spatial bulk.
+        for j in range(25):
+            x=-22+(j*13)%45;y=-20+(j*7)%39;z=math.sin(j)*6
+            s.block((x,y,z),(8+j%3,6+j%4,9),light if j%4==0 else base if j%3 else shade)
+        for j in range(10):s.ell((-20+(j*11)%42,-17+(j*17)%35,8),(2,1.5,1),shade)
+    elif f=='diorite':
+        plate(s,[(-28,-14,0),(-19,24,0),(14,26,0),(29,3,0),(14,-26,0),(-10,-24,0)],shade,8)
+        for j in range(49):
+            x=-22+(j*11)%45;y=-19+(j*17)%39;s.block((x,y,9),(2.2+j%3,4.5,2),light if j%3 else base)
+    elif f=='gabbro':
+        for j in range(16):
+            a=j*2.4;r=8+j%3*7;x=r*math.cos(a);y=r*math.sin(a)
+            plate(s,[(x-5,y-2,0),(x-1,y+9,0),(x+6,y+4,0),(x+3,y-7,0)],base if j%2 else shade,7)
+            ridge(s,[(x-2,y+6,8),(x+1,y-4,8)],light,.5)
+    elif f=='peridotite':
+        for j in range(36):
+            a=j*2.4;r=4+j%6*4;s.ell((r*math.cos(a),r*math.sin(a),math.sin(j)*5),(4+j%2,3+j%3,4),base if j%4 else light)
+        for j in range(9):s.rod([(-20+j*5,-20,4),(-16+j*5,-12,6)],1.1,shade)
+    elif f=='syenite':
+        for j in range(19):
+            x=-22+(j*13)%45;y=-22+(j*7)%45;plate(s,[(x-5,y-5,0),(x-7,y+3,0),(x+4,y+7,0),(x+7,y-2,0)],base if j%3 else light,5)
+            ridge(s,[(x-4,y-2,6),(x+3,y+3,6)],shade,.55)
+    elif f=='anorthosite':
+        for j in range(12):
+            x=-20+(j%4)*13;y=-18+j//4*16;plate(s,[(x-7,y-5,0),(x-5,y+7,0),(x+7,y+5,0),(x+5,y-8,0)],base if j%2 else light,6)
+            for k in range(3):ridge(s,[(x-5+k*2,y-4,7),(x-3+k*2,y+5,7)],shade,.35)
+    elif f=='pegmatite':
+        # Giant coarse mutually interlocking blocks and a protruding dark prism.
+        for x,y,w,h,c in [(-13,6,25,32,base),(12,17,23,19,light),(12,-10,27,29,base),(-14,-20,20,17,light)]:s.block((x,y,0),(w,h,14),c)
+        plate(s,[(-5,-24,10),(-1,24,10),(5,26,10),(8,-19,10)],shade,3)
+        for y in [-12,-4,4,12]:ridge(s,[(-22,y,8),(-4,y+4,8)],light,.6)
+    elif f=='aplite':
+        plate(s,[(-29,-8,0),(-19,17,0),(2,26,0),(28,14,0),(19,-16,0),(-8,-28,0)],base,8)
+        for j in range(90):s.ell((-24+(j*7)%49,-20+(j*13)%41,9),(.5+j%2*.2,.5, .45),light if j%3 else shade)
+        ridge(s,[(-25,-12,9),(-5,-5,9),(23,12,9)],shade,.6)
+    elif f=='obsidian':
+        # Sharp conchoidal glass chip and concentric curved fracture scar.
+        plate(s,[(-27,-21,0),(-24,16,0),(-2,30,0),(27,11,0),(18,-12,0),(2,-27,0)],base,5)
+        for j in range(9):loop(s,(-10,-8,7),6+j*2.2,7+j*2.2,.55,shade if j%2 else light,start=-.5,end=1.9)
+        plate(s,[(-24,16,6),(-2,30,6),(7,16,6)],shade,1)
+    elif f=='pumice':
+        plate(s,[(-25,-19,0),(-28,10,0),(-10,27,0),(23,18,0),(28,-11,0),(6,-27,0)],base,9)
+        for j in range(45):
+            x=-22+(j*11)%45;y=-20+(j*7)%41;r=1+j%3*.5;s.ell((x,y,10),(r,r*1.7,.7),shade);loop(s,(x,y,11),r,r*1.7,.32,light)
+    elif f=='gneiss':
+        for j in range(12):
+            y=-25+j*4.7;plate(s,[(-26,y,0),(-5,y+4,0),(23,y+1,0),(25,y+4,0),(-4,y+7,0),(-27,y+3,0)],light if j%3 else shade,8)
+        for x,y in [(-12,7),(10,-9)]:s.ell((x,y,10),(8,3,1),base)
+    elif f=='schist':
+        for j in range(30):
+            x=-24+(j*13)%49;y=-23+(j*7)%47
+            plate(s,[(x-6,y-4,0),(x-3,y+5,0),(x+6,y+3,0),(x+3,y-6,0)],light if j%3 else base,1.4)
+        for j in range(6):ridge(s,[(-27,-24+j*9,3),(26,-18+j*9,3)],shade,.5)
+    elif f=='phyllite':
+        # Silky foliated sheets separate into a curved fan at one broken edge.
+        for j in range(5):
+            H.surface(s,lambda u,v,j=j:(-25+50*u,-22+44*v+3*math.sin(u*math.pi*3),j*2.3+u*u*(j+1)*2),35,27,base if j%2 else light)
+            for k in range(7):
+                y=-20+k*6;s.rod([(x,y+2*math.sin(x*.15),j*2.3+((x+25)/50)**2*(j+1)*2+.4) for x in np.linspace(-25,25,45)],.35,shade)
+        H.tilt(s,-.2)
+    elif f=='slate':
+        for j,w in enumerate([28,25,19,13]):
+            plate(s,[(-w,-24+j*5,j*4),(w,-21+j*5,j*4),(w-3,23+j*2,j*4),(-w+4,27,j*4)],base if j%2 else shade,1)
+            ridge(s,[(-w+4,27,j*4+1),(w-3,23+j*2,j*4+1)],light,.45)
+    elif f=='quartzite':
+        plate(s,[(-27,-15,0),(-18,25,0),(9,27,0),(29,6,0),(16,-27,0),(-10,-25,0)],base,8)
+        for j in range(34):
+            x=-23+(j*11)%47;y=-22+(j*17)%45;s.ell((x,y,9),(2.6,2.2,1),light if j%3 else shade)
+        ridge(s,[(-22,17,10),(-7,2,11),(10,-8,10),(18,-23,10)],light,1.5)
+    elif f=='marble':
+        s.ell((0,0,0),(25,27,12),light)
+        for j in range(5):s.rod([(-20,-17+j*9,8),(-8,-13+j*7,12),(0,-4+j*5,13),(16,-9+j*8,10)],.7,shade)
+        for j in range(35):s.ell((-20+(j*7)%41,-21+(j*13)%43,11),(.6,.6,.4),base)
+    elif f=='amphibolite':
+        for j in range(28):
+            x=-24+(j*11)%49;y=-21+(j*7)%43;plate(s,[(x-2,y-7,0),(x-1,y+7,0),(x+3,y+5,0),(x+2,y-6,0)],base if j%4 else light,4)
+        for j in range(7):ridge(s,[(-26,-20+j*7,5),(25,-16+j*7,5)],shade,.6)
+    elif f=='eclogite':
+        for j in range(45):
+            x=-23+(j*11)%47;y=-23+(j*7)%47;s.ell((x,y,math.sin(j)*3),(4,4,4),base)
+        for x,y,r in [(-14,12,5),(9,19,4),(-1,-3,6),(19,-12,4),(-15,-18,3)]:
+            s.cone((x,y-3,6),r,r*1.4,shade,7);ridge(s,[(x-r*.4,y,10),(x+r*.4,y+2,10)],light,.4)
+    elif f=='serpentinite':
+        plate(s,[(-26,-18,0),(-24,18,0),(-3,28,0),(28,13,0),(20,-25,0)],base,10)
+        vessels(s,[[(-25,-10,11),(-8,-2,12),(3,-10,12),(23,4,11)],[(-7,-2,12),(-13,16,11),(1,27,10)],[(3,-10,12),(10,-23,11)]],light,1)
+        for j in range(13):s.ell((-20+(j*13)%41,-19+(j*17)%39,11),(3,2,.6),shade)
+    elif f=='hornfels':
+        plate(s,[(-27,-17,0),(-18,22,0),(12,27,0),(28,10,0),(17,-26,0),(-11,-25,0)],shade,8)
+        for j in range(59):s.ell((-23+(j*11)%47,-21+(j*17)%43,9),(1.1,1.6,.6),base if j%3 else light)
+        plate(s,[(-19,22,9),(-5,12,10),(1,26,9)],base,1)
+    elif f=='migmatite':
+        # Folded pale melt veins invade a continuous dark refractory matrix.
+        plate(s,[(-28,-18,0),(-24,17,0),(-4,28,0),(26,15,0),(25,-21,0),(3,-27,0)],shade,9)
+        for j in range(4):
+            y=-19+j*12
+            pts=[(x,y+6*math.sin(x*.17+j*.5),10) for x in np.linspace(-24,24,80)]
+            s.rod(pts,1.6,light)
+        s.rod([(-14,14,11),(-12,3,11),(-2,-3,11),(8,-2,11),(14,-14,11)],1.7,base)
+        for x,y in [(-14,3),(14,12),(4,-16)]:s.ell((x,y,11),(4,2,.7),base)
+    elif f=='mylonite':
+        for j in range(14):ridge(s,[(-28,-24+j*3.6,0),(-10,-22+j*3.6,0),(11,-16+j*3.6,0),(28,-14+j*3.6,0)],shade if j%3 else light,1)
+        for x,y in [(-13,1),(11,8),(1,-15)]:
+            s.ell((x,y,3),(7,3,2),base);ridge(s,[(x-17,y-3,3),(x-7,y-4,3),(x,y-4,3),(x+14,y+1,3)],light,.65)
+    elif f=='conglomerate':
+        for j in range(19):
+            a=j*2.4;r=5+j%4*6;x=r*math.cos(a);y=r*math.sin(a);s.ell((x,y,math.sin(j)*4),(4+j%3,5+j%4,4),[base,shade,light][j%3],angle=j*.7)
+        for j in range(12):s.ell((-23+(j*13)%47,-21+(j*7)%43,8),(1.5,1.2,1),base)
+    elif f=='arkose':
+        plate(s,[(-28,-15,0),(-20,24,0),(14,25,0),(28,8,0),(18,-26,0)],base,7)
+        for j in range(45):
+            x=-23+(j*11)%47;y=-21+(j*17)%43;plate(s,[(x-1,y-2,9),(x-2,y+1,9),(x+1,y+2,9),(x+2,y-1,9)],light if j%2 else shade,.5)
+    elif f=='greywacke':
+        plate(s,[(-27,-20,0),(-25,11,0),(-7,27,0),(25,19,0),(28,-16,0),(0,-27,0)],shade,8)
+        for j in range(38):
+            x=-23+(j*7)%47;y=-22+(j*13)%45;s.ell((x,y,9),(1.1+j%3*.6,1.4+j%2,.8),base if j%3 else light)
+        for x,y in [(-17,10),(8,-10),(13,17)]:plate(s,[(x-4,y-3,10),(x-2,y+5,10),(x+4,y,10)],base,1)
+    elif f=='chert':
+        plate(s,[(-28,-18,0),(-27,10,0),(-7,29,0),(24,16,0),(27,-4,0),(13,-25,0)],base,7)
+        for j in range(7):loop(s,(-17,-13,8),6+j*3,7+j*2.6,.7,shade if j%2 else light,start=-.3,end=1.5)
+        s.rod([(-25,9,8),(-8,28,8),(7,22,8)],1.2,light)
+    elif f=='tillite':
+        plate(s,[(-28,-19,0),(-26,15,0),(-5,27,0),(27,13,0),(25,-23,0)],shade,9)
+        # Poorly sorted lithified glacial debris: one large striated angular
+        # clast is supported in fine matrix, with much smaller fragments.
+        plate(s,[(-19,7,10),(-13,20,10),(4,21,10),(13,5,10),(-1,-6,10)],light,3)
+        for j in range(4):ridge(s,[(-14+j*4,17,14),(-4+j*4,1,14)],base,.65)
+        for j in range(28):
+            x=-22+(j*11)%45;y=-21+(j*7)%27
+            if x*x+(y+2)**2>60:s.ell((x,y,10),(1+j%3*.4,1.4,.7),base if j%2 else light)
+    elif f=='coal':
+        for x,y,w,h in [(-13,4,21,39),(10,14,19,29),(13,-17,25,17),(-16,-22,16,12)]:
+            s.block((x,y,0),(w,h,14),base)
+            for j in range(3):ridge(s,[(x-w*.4,y-h*.35+j*h*.3,8),(x+w*.4,y-h*.3+j*h*.3,8)],shade,.65)
+        ridge(s,[(-24,-18,9),(-7,-9,9),(1,1,9),(23,15,9)],light,.65)
+    elif f=='coquina':
+        for j in range(22):
+            x=-22+(j*11)%45;y=-22+(j*7)%45;r=3+j%4
+            for k in range(4):loop(s,(x,y,math.sin(j)*2),r-k*.65,r*.8-k*.45,.55,light if j%2 else base,start=.05,end=math.pi*1.7)
+    elif f=='diatomite':
+        # Porous siliceous skeleton aggregate, not a recoloured rock block.
+        for j in range(17):
+            x=-21+(j*13)%43;y=-20+(j*7)%41
+            loop(s,(x,y,0),4+j%2,5+j%3,.7,light)
+            for k in range(4):ridge(s,[(x-3,y-3+k*2,1),(x+3,y-3+k*2,1)],base,.35)
+        for x,y in [(-22,-12),(19,15),(2,-24)]:s.rod([(x-3,y,0),(x+3,y+4,0)],1.3,shade)
+    elif f=='bauxite':
+        for j in range(31):
+            a=j*2.4;r=5+j%6*4;x=r*math.cos(a);y=r*math.sin(a);rr=2.5+j%3
+            s.ell((x,y,math.sin(j)*3),(rr,rr,rr),base if j%4 else shade)
+            if j%5==0:
+                for k,c in enumerate([light,shade,base]):s.ell((x,y,rr+1+k*.2),(rr-.5-k*.7,rr-.5-k*.7,.4),c)
+    else:raise KeyError(f)
+
+ATOM_COLORS={1:'#E4E6D5',6:'#40515D',7:'#386AB2',8:'#D54B4E',9:'#79B86B',15:'#D6983B',16:'#D5BE4E',17:'#62AD75'}
+ATOM_RADII={1:.23,6:.48,7:.46,8:.43,9:.42,15:.55,16:.55,17:.53}
+
+def molecule(s,cid):
+    d=MOLECULE_DATA[str(cid)];xyz=np.array(d['xyz'],float);xyz-=xyz.mean(0)
+    # PCA gives the actual conformer a useful broad viewing direction, preserving
+    # 3D handedness with a proper rotation (never a flattened invented layout).
+    _,_,vt=np.linalg.svd(xyz,full_matrices=True)
+    if np.linalg.det(vt)<0:vt[-1]*=-1
+    xyz=xyz@vt.T
+    for i,(p,e) in enumerate(zip(xyz,d['elements'])):
+        r=ATOM_RADII.get(e,.50);s.ell(tuple(p*5),(r*5,r*5,r*5),rgb(ATOM_COLORS.get(e,'#A276A8')))
+    for a,b,order in d['bonds']:
+        aa=xyz[a]*5;bb=xyz[b]*5;mid=(aa+bb)*.5;axis=bb-aa
+        basis=np.eye(3)[np.argmin(np.abs(axis))];side=np.cross(axis,basis);side/=np.linalg.norm(side)
+        shifts=[0] if order==1 else [-.48,.48] if order==2 else [-.72,0,.72]
+        for off in shifts:
+            delta=side*off;s.rod([tuple(aa+delta),tuple(mid+delta)],.30,rgb(ATOM_COLORS.get(d['elements'][a],'#A276A8')))
+            s.rod([tuple(mid+delta),tuple(bb+delta)],.30,rgb(ATOM_COLORS.get(d['elements'][b],'#A276A8')))
+
+def finish(parts):
+    xyz=np.concatenate([m[0][:,:3] for m,*_ in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)*.5;scale=62/max(hi-lo)
+    for (v,ix),c,m,r in parts:v[:,:3]=(v[:,:3]-center)*scale
+    return parts
+
+# TABLES/SUBJECTS/COLORS are assembled after the static molecule data is added.
+
+def geometry(spec,color,base_parts=None):
+    family,f=RECIPES[spec.key];s=S(color)
+    if family=='bones':bone(s,f)
+    elif family=='organs':organ(s,f)
+    elif family=='rocks':rock(s,f)
+    elif family=='molecules':molecule(s,f)
+    else:raise KeyError(family)
+    if not s.parts:raise ValueError('No authored structure: '+spec.key)
+    return finish(s.parts)
+
+BONE_PALETTES=[
+('#D9CBA3','#927653','#6B9DA7'),('#D4D5B5','#7E8C70','#A784A0'),('#E1CAAB','#9B6E5C','#729CA0'),
+('#C9D1B9','#7B8E81','#597DAD'),('#DFC3AA','#A27360','#A57A94'),('#D7D4BB','#8A9589','#6D9C94'),
+('#D8C7B1','#997B6A','#6D8CB0'),('#D2D1B8','#858F75','#A18BBA'),('#D6C5B6','#967F7C','#609B9D'),
+('#D2CCAA','#89855E','#7799A7'),('#D0CAB5','#8D8072','#AB8D70'),('#E0CCAD','#9C805C','#68959B'),
+('#D5D0C5','#868D9A','#7F96B8'),('#D1D5BC','#819474','#789FA5'),('#DBC6B3','#9F7C69','#927FAA'),
+('#CACDC2','#738A89','#579BA8'),('#DBC6A9','#9A7D5F','#7A96AD'),('#D3C9BC','#8C7C8F','#7CA395'),
+('#D3D5B5','#889267','#6C95B1'),('#D7C8B7','#957D79','#699FA6'),('#CBC8D2','#817C9E','#7DA6A1'),
+('#D5CEB4','#8F8767','#8A9DB5'),('#DCCBB9','#9D8276','#87A2A0'),('#CDD2BF','#7C907C','#9B88AC'),
+('#D9C1B1','#9B796C','#638EA6'),('#D0CCBA','#858675','#799BB5'),('#D0C7CE','#8D7592','#74A6A1'),
+('#D1D2BB','#82907D','#7097AF'),('#DAC8AF','#9E826A','#819CB4'),('#D1C8B9','#907D79','#729D95'),
+('#D1D0C1','#8B8D88','#7B99B0')]
+ORGAN_BASE=['#CD7894','#BA3D51','#A96996','#8D3E4B','#AE4D63','#D87885','#C9A24F','#725188','#50917D','#CA7A8B','#B97B9D','#D58D7E','#B98C84','#94B6AE','#9D4B58','#CC8A91','#AC536D','#C29370','#D3AC59','#A55779','#C2AD6B','#A05672','#70958B','#A3C8BC','#C5A469','#D47B84','#DED3B2','#CF9B83','#C09E7C','#CB7188','#B26479']
+TABLES=[('bones',BONES,'몸을 지탱하는 뼈의 구조'),('organs',ORGANS,'생명을 움직이는 장기와 감각기관'),('molecules',MOLECULES,'자연 분자의 입체 결합'),('rocks',ROCKS,'암석의 조직과 깨진 표면')]
+RECIPES={r[0]:(fam,r[2]) for fam,rows,title in TABLES for r in rows}
+SUBJECTS={}
+for fam,rows,title in TABLES:
+ for j,(k,n,feature) in enumerate(rows):
+  col=BONE_PALETTES[j][0] if fam=='bones' else ORGAN_BASE[j] if fam=='organs' else ROCK_COLORS[j][0] if fam=='rocks' else '#58789A'
+  SUBJECTS[k]=ObjectSpec(k,n,'특집','decade_nature_b05_'+k,col,1,1,28,35,'실제 '+n+'의 구조를 축약한 교육용 입체 조형')
+COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
+_geometry=geometry
+
+def geometry(spec,color,base_parts=None):
+ parts=_geometry(spec,color,base_parts)
+ family,f=RECIPES[spec.key]
+ if family=='bones':
+  i=[r[0] for r in BONES].index(spec.key);a,b,c=map(rgb,BONE_PALETTES[i]);roles={IVORY:a,CORTEX:b,CART:c}
+  return [(mesh,roles.get(tuple(t),t),m,r) for mesh,t,m,r in parts]
+ if family=='organs':
+  i=[r[0] for r in ORGANS].index(spec.key);main=rgb(ORGAN_BASE[i])
+  # Original tissue-specific accent colours remain for vessels, nerves, bile,
+  # mineralised enamel, cartilage, mucosa and adipose tissue.
+  primary={'brain':PINK,'heart':RED,'lung':PINK,'liver':RED,'kidney':RED,'stomach':PINK,'pancreas':GOLD,'spleen':PURPLE,'gallbladder':TEAL,'smallintestine':PINK,'colon':PINK,'appendix':PINK,'esophagus':PINK,'trachea':CREAM,'diaphragm':RED,'bladder':PINK,'thyroid':RED,'thymus':PINK,'adrenal':GOLD,'pituitary':RED,'salivary':GOLD,'tonsil':RED,'lymphnode':TEAL,'eye':TEAL,'cochlea':GOLD,'tongue':PINK,'tooth':WHITE,'skin':PINK,'hairfollicle':CREAM,'uterus':PINK,'placenta':RED}[f]
+  return [(mesh,main if tuple(t)==primary else t,m,r) for mesh,t,m,r in parts]
+ return parts
--- before/src/decade_nature_b06_46.py
+++ after/src/decade_nature_b06_46.py
@@ -0,0 +1,729 @@
+"""Work-only 124 biological subjects; definitions are not completed images.
+Scientific identities, aliases and diagnostic morphology are retained per row.
+"""
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_nature46 import _Sculpt
+from calendar_renderer import sphere_mesh,_transformed,lathe
+from fruit_surface import surface_tube
+
+REVISION='46.nature.b06.1'
+def rgb(h):return tuple((int(h.lstrip('#')[i:i+2],16)/255)**2.2 for i in (0,2,4))
+def rows(text):return [x.split('|') for x in text.strip().splitlines()]
+
+# scientific name | Korean display name | morphology/geometry branch | palette
+BRYOPHYTES=rows('''
+Marchantia polymorpha|우산이끼|umbrella|388954|B5C962|7B4A55
+Lunularia cruciata|초승달우산이끼|crescent|478F53|D4D17E|553C65
+Riccardia multifida|깃리카르디아|antler_thallus|84B747|D0DF8B|326F57
+Ricciocarpos natans|부유리치오카르포스|floating_heart|729F3E|CECF80|754877
+Conocephalum conicum|뱀가죽태|snakeskin|337B46|92BD65|764D38
+Pellia epiphylla|펠리아 에피필라|fan_thallus|638F54|B4BF78|784654
+Sphaerocarpos donnellii|스파이로카르포스 도넬리|balloon|95B95D|D9D6A0|526E48
+Riella helicophylla|나선리엘라|spiral_wing|79983E|C5C86D|A87158
+Blasia pusilla|블라시아 푸실라|flask|73A267|CED6A0|456C63
+Fossombronia wondraczekii|포솜브로니아 본드라체키|ruffle_purple|77964A|BD657F|4F3D59
+Monoclea forsteri|모노클레아 포르스테리|broad_tongue|367955|8CA46B|554966
+Haplomitrium hookeri|하플로미트리움 후케리|three_rank|A5B35D|D3D19C|854C47
+Treubia lacunosa|트레우비아 라쿠노사|shingles|4C784B|A6AC66|9A6C52
+Calypogeia muelleriana|칼리포게아 뮐레리아나|rounded_leaf|74A67E|BDCFB3|465F65
+Frullania dilatata|프룰라니아 딜라타타|water_pockets|835449|C68758|49684C
+Porella platyphylla|포렐라 플라티필라|flat_feather|4E894D|A4B76C|85643D
+Plagiochila asplenioides|플라기오킬라 아스플레니오이데스|toothed_arch|5B9C59|C0CA83|496F59
+Bazzania trilobata|세갈래바짜니아|three_tips|60894A|BAC376|6F5969
+Trichocolea tomentella|솜털트리코콜레아|wool_feather|85B7A1|D2E0C4|4D7B6C
+Aneura pinguis|기름태|fat_ribbon|A5AC41|D9CE82|727044
+Anthoceros agrestis|밭뿔이끼|long_horns|5A9150|C7BD63|6A443D
+Dendroceros crispus|덴드로케로스 크리스푸스|ruffled_horns|3B8B62|A7C88A|806148
+Notothylas orbicularis|짧은뿔이끼|short_horns|90AD4A|DECF81|735535
+Sphagnum palustre|습지물이끼|capitulum|8EA86B|D1C892|9B5263
+Polytrichum commune|솔이끼|haircap|4C7948|BE9F43|8C4334
+Funaria hygrometrica|꼬마이끼|twisted_seta|759C46|BBA765|9C5939
+Buxbaumia aphylla|잎없는북스바우미아|leafless_capsule|91814F|B9A47A|6B3E35
+Diphyscium foliosum|디피스키움 폴리오숨|sessile_capsule|67884B|D3B575|8D5D3A
+Tetraphis pellucida|네이빨이끼|stem_cups|6EAF66|D5C678|704E3D
+Schistostega pennata|발광이끼|luminous_frond|A1C66B|E0D78D|477E6B
+Leucobryum glaucum|흰털이끼|white_cushion|A1BBA3|E0E4CE|5A7E69
+''')
+
+LICHENS=rows('''
+Cladonia cristatella|붉은병정지의|scarlet_tips|78946A|D63B37|D0CE9D
+Cladonia pyxidata|잔지의|pixie_cups|8CA47A|CECE9D|6A6546
+Cladonia rangiferina|순록지의|reindeer|A6B7A5|DADCC5|6C8176
+Dolichousnea longissima|긴수염지의|long_beard|A7B67B|D5D6A4|718465
+Ramalina menziesii|레이스지의|lace|A0B093|D5D9BA|6A806B
+Alectoria sarmentosa|마녀머리지의|witch_hair|A2A66F|D1CB91|746F56
+Evernia prunastri|참나무이끼지의|oakmoss|8EA58D|D4D8BD|6A7860
+Letharia vulpina|늑대지의|wolf|C3C82F|ECE277|808B31
+Niorma chrysophthalma|금눈지의|golden_eye|C89926|EDB746|807F47
+Xanthoria parietina|노란벽지의|orange_lobes|D6952F|F0C761|887248
+Flavoparmelia caperata|주름황록지의|broad_rosette|A8B85B|D5D589|6A7D4D
+Parmelia sulcata|그물회색지의|net_gray|91A5A4|D0D7CD|586E74
+Hypogymnia physodes|주머니지의|inflated_lobes|9EAFAC|D5DACC|4A5865
+Lobaria pulmonaria|폐엽지의|lung|589245|A9B66D|76563D
+Peltigera canina|개지의|dog_pelt|7C8F63|BDBB83|5F3F32
+Nephroma arcticum|북극네프로마|paired_fruits|B3AD3D|D0C46B|A36436
+Solorina crocea|주황밑면솔로리나|orange_under|667960|D4802C|39483D
+Umbilicaria esculenta|석이|rock_tripe|5A5A55|9A9585|303E42
+Dermatocarpon miniatum|가죽방패지의|leather_shield|9E8068|CFB89B|55555B
+Sticta fuliginosa|구멍밑면스틱타|pored_under|7C8B6C|B7B999|665442
+Cora pavonia|부채코라지의|concentric_fan|5D9C88|ADC6A4|C6B58A
+Collema nigrescens|검은젤리지의|jelly|405A4B|7D8C64|232E30
+Leptogium cyanescens|청회색렙토기움|blue_ruffle|6B91A2|A2B8BC|526074
+Graphis scripta|문자지의|script|C3C6AE|3F4341|897B61
+Rhizocarpon geographicum|지도지의|map|C4C83C|3F4A44|D7D598
+Protoparmeliopsis muralis|돌꽃지의|stoneflower|9AAE68|C8C584|8C754E
+Ochrolechia tartarea|분홍과녁지의|bullseye|C3BCB3|D1A7AC|8B6970
+Dibaeis baeomyces|분홍막대지의|pink_lollipop|ADBDA8|DC8FA6|D7D6C0
+Icmadophila ericetorum|분홍원반지의|pink_discs|A0BDAE|DC9AAB|5F8C80
+Pleopsidium chlorophanum|노란각질지의|yellow_areoles|D7CB32|F3DE70|727D45
+Sphaerophorus globosus|구슬가지지의|black_tips|A9AD87|393D42|D1C7A2
+''')
+
+LAND_MOLLUSCS=rows('''
+Platymma tweediei|불꽃달팽이|fire|2C353B|D94B39|606B6C
+Geomalacus maculosus|얼룩케리민달팽이|spotted_slug|42494A|C6B16C|8B835B
+Limax maximus|표범민달팽이|leopard_slug|B3A482|504D43|D9CAB0
+Ariolimax columbianus|바나나민달팽이|banana_slug|CFB83A|E0CE6E|857A38
+Triboniophorus graeffei|붉은삼각민달팽이|triangle_slug|C9C4A4|C3464E|767D69
+Ibycus rachelae|긴꼬리이비쿠스|longtail_semi|91A359|B38A4C|D0CC86
+Testacella haliotidea|뒤조개민달팽이|tailcap_slug|A7A17E|BA8458|D4CCAD
+Daudebardia rufa|다우데바르디아 루파|earcap_semi|C49369|D1B28D|84685B
+Selenochlamys ysbryda|유령민달팽이|blind_slug|CBC9B7|E6E4D4|9E9E8C
+Oopelta capensis|케이프방패민달팽이|shield_slug|6C6655|9A876A|C2AE87
+Atopos smithi|아토포스 스미티|worm_slug|C29E7A|E2C6A5|8C6A58
+Plectostoma concinnum|플렉토스토마 콘킨눔|trumpet_shell|BE9A66|E2CCA1|6B7468
+Whittenia vermiculum|네축꼬임달팽이|uncoiled_shell|AE9A78|DBCFAC|746E5D
+Rhiostoma housei|돌출관달팽이|detached_tube|B0986A|D6C69D|5F776D
+Spiraculum parvum|날개입달팽이|winglip_shell|9C835C|D6C39A|687B68
+Cyclophorus volvulus|둥근입고리달팽이|roundlip_shell|8E633D|C7A96F|A5986E
+Diplommatina folliculus|디플로마티나 폴리쿨루스|ribbed_spire|BC8D54|DFC48A|8C754E
+Pupilla muscorum|이끼통달팽이|toothed_barrel|9F754B|C9AB79|6D7861
+Vertigo antivertigo|여덟이빨달팽이|toothed_egg|9A6946|D5B589|738A70
+Clausilia bidentata|두이빨왼돌이달팽이|left_spire|805E43|BC9A6D|A4AA89
+Rumina decollata|잘린탑달팽이|decollate|A08C6A|D3C29A|7F8D74
+Cerion uva|포도통달팽이|striped_barrel|C6B492|5E4C3F|DCD4B9
+Amphidromus inversus|암피드로무스 인베르수스|green_spire|A5B84E|DDD46D|C6A06F
+Liguus fasciatus|띠나무달팽이|painted_spire|D8CEAF|BC6B4A|797858
+Polymita picta|그림달팽이|painted_globe|D3B938|8C3F46|E5D9AC
+Megalobulimus oblongus|넓은입큰달팽이|pinklip_oval|B69D78|D79BA2|A59D86
+Powelliphanta superba|파월리판타 수페르바|amber_disc|8E6542|BD9151|414844
+Acavus haemastoma|붉은입아카부스|redlip_cone|A89571|C73E4F|657163
+Helicophanta bicingulata|헬리코판타 비킹굴라타|giant_egg|B8824D|D8B77C|756C5F
+Sphincterochila zonata|사막백색달팽이|chalk_globe|D1CCB9|9A947C|B2BAA1
+Trochulus hispidus|털껍질달팽이|hairy_disc|A68C63|D4BE91|6A6D5C
+''')
+
+POLYPS=rows('''
+Montipora capricornis|두루마리판산호|scroll_plates|B97554|D7AB76|91698B
+Pavona cactus|선인장잎산호|cactus_leaves|9DAD75|D0CCA0|748F86
+Turbinaria reniformis|콩팥컵산호|kidney_cups|C7AA4B|E9D18C|978B58
+Zoanthus sociatus|군생버튼폴립|button_colony|629A85|A8C26B|8F6E9D
+Palythoa tuberculosa|매몰팔리토아|embedded_polyps|9D8D6D|D1BB8D|817E63
+Anthelia glauca|푸른손안텔리아|mat_hands|93ACB5|C5D4D2|7F8A9B
+Corallium rubrum|붉은귀산호|red_skeleton|B84347|E0C8AF|8F3345
+Duncanopsammia axifuga|나팔던칸산호|trumpet_heads|7BA37D|BDCAA1|8F7C9E
+Sarcophyton glaucum|버섯가죽산호|leather_mushroom|A79562|C6BD8A|8BA578
+Lobophytum pauciflorum|손가락가죽산호|hand_leather|BC9C78|D6C2A2|967A61
+Sclerophytum flexibile|유연손가락산호|soft_fingers|A9AA74|D1CFA3|7E9769
+Dendronephthya hemprichi|분홍꽃양배추산호|cauliflower|CD7291|E9B8CD|B5476C
+Xenia umbellata|펄싱제니아산호|pulsing|BBA4A2|DDC8BD|9C838E
+Clavularia viridis|초록별폴립산호|star_mat|66A46B|B5CE96|7B6593
+Tubipora musica|오르간파이프산호|organ_pipes|BD4C4B|73A68D|E3CDA2
+Heliopora coerulea|푸른골격산호|blue_blades|5D92A7|A4C4C5|B3A17E
+Millepora complanata|판형불산호|fire_blades|C9AD58|E4CF86|A28C56
+Hydractinia echinata|가시히드라충|spiny_stolons|C88B79|E3BDB1|A47D91
+Obelia geniculata|무릎히드라충|zigzag_hydroid|B7B99B|D8DDC3|A3B9AE
+Sertularia cupressina|노송히드라충|cypress_hydroid|A18D68|C7BA8F|E0D9B8
+Eudendrium racemosum|송이히드라충|berry_hydroid|C9806C|E6B7A2|A86462
+Halecium halecinum|청어뼈히드라충|herringbone|BBA774|E0CBA0|988768
+Tubastraea coccinea|주황태양산호|sun_cups|D77939|F1C262|BF4842
+Fungia fungites|버섯돌산호|mushroom_septa|8B9F76|C4CAA3|697E85
+Herpolitha limax|긴입돌산호|elongate_slit|909D74|C5C99C|716B58
+Ctenactis echinata|가시슬리퍼산호|spiny_slipper|A7A27B|D9C9A5|818A72
+Cynarina lacrymalis|눈물살산호|fleshy_donut|9B4E71|D6869C|82A47D
+Fimbriaphyllia ancora|망치산호|hammer_tips|8DA36F|CFD5A2|8E75A4
+Goniopora stokesi|꽃화분산호|flowerpot|9BA75B|D1D299|A06D84
+Catalaphyllia jardinei|엘레강스산호|flared_tentacles|61A18D|B5CCA0|A37CB7
+Plerogyra sinuosa|거품산호|bubble|B4B797|E0DFC2|8B9B86
+''')
+
+TABLES=[('bryophytes','선태식물의 작은 숲',BRYOPHYTES),('lichens','공생 지의류의 생활형',LICHENS),('land_molluscs','육상 복족류의 몸과 패각',LAND_MOLLUSCS),('polyps','산호와 히드라충의 폴립 구조',POLYPS)]
+RECORDS={}
+for family,title,table in TABLES:
+    for scientific,name,form,*colors in table:
+        key=family+'_'+scientific.lower().replace(' ','_')
+        RECORDS[key]=dict(scientific_name=scientific,name=name,family=family,theme=title,form=form,palette=colors)
+COLORS={k:'#'+r['palette'][0] for k,r in RECORDS.items()}
+SUBJECTS={k:ObjectSpec(k,r['name'],'특집','decade_nature_b06_'+k,COLORS[k],1,1,64,64,r['scientific_name']+'; '+r['form']) for k,r in RECORDS.items()}
+SUBJECT_THEMES={k:r['theme'] for k,r in RECORDS.items()}
+EVENT_KINDS={k:[] for k in RECORDS}
+
+def curve(points,n=30):
+    p=np.array(points,float);out=[]
+    for i in range(len(p)-1):
+        p0=p[max(i-1,0)];p1=p[i];p2=p[i+1];p3=p[min(i+2,len(p)-1)]
+        for t in np.linspace(0,1,max(3,n//(len(p)-1)),endpoint=False):out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t*t*t))
+    return np.array(out+[p[-1]])
+
+def triangle_mesh(points,faces):
+    p=np.array(points,float);f=np.array(faces,int);q=p[f];n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]);norm=np.linalg.norm(n,axis=1);ok=norm>1e-9;q=q[ok];n=n[ok]/norm[ok,None]
+    return np.column_stack((q.reshape(-1,3),np.repeat(n,3,axis=0))).astype('f4'),np.arange(q.size//3,dtype='u4')
+
+def grid_mesh(grid):
+    g=np.array(grid);ny,nx=g.shape[:2];faces=[]
+    for y in range(ny-1):
+        for x in range(nx-1):
+            a=y*nx+x;faces.extend([(a,a+nx,a+1),(a+1,a+nx,a+nx+1)])
+    return triangle_mesh(g.reshape(-1,3),faces)
+
+def blade(s,points,width,c,twist=0,lobes=0):
+    p=curve(points,26);grid=[]
+    for i,pt in enumerate(p):
+        t=i/(len(p)-1);d=p[min(i+1,len(p)-1)]-p[max(0,i-1)];d/=max(np.linalg.norm(d),1e-8);side=np.cross(d,[0,0,1.])
+        if np.linalg.norm(side)<.01:side=np.cross(d,[0,1.,0])
+        side/=np.linalg.norm(side);normal=np.cross(side,d);a=twist*t;ss=side*math.cos(a)+normal*math.sin(a);nn=normal*math.cos(a)-side*math.sin(a)
+        w=width*(.10+.90*math.sin(math.pi*t)**.55)*(1+.16*math.sin(lobes*t*math.tau) if lobes else 1)
+        grid.append([pt+ss*w*u+nn*width*.18*(1-u*u)*math.sin(math.pi*t) for u in np.linspace(-1,1,7)])
+    s.add(grid_mesh(grid),c)
+    # A dark underside is a genuine second lamina, not a decorative base slab.
+    gg=np.array(grid);gg[:,:,2]-=.16;s.add(grid_mesh(gg[:,::-1]),tuple(x*.65 for x in c))
+
+def tube(s,points,radii,c,sides=12):
+    p=np.array(points,float);rr=np.broadcast_to(np.array(radii,float),len(p));verts=[]
+    for i,pt in enumerate(p):
+        d=p[min(i+1,len(p)-1)]-p[max(0,i-1)];d/=max(np.linalg.norm(d),1e-9);up=np.eye(3)[np.argmin(np.abs(d))];u=np.cross(d,up);u/=np.linalg.norm(u);w=np.cross(d,u)
+        verts.extend([pt+rr[i]*(u*math.cos(a)+w*math.sin(a)) for a in np.linspace(0,math.tau,sides,endpoint=False)])
+    faces=[]
+    for i in range(len(p)-1):
+        for j in range(sides):a=i*sides+j;b=i*sides+(j+1)%sides;faces.extend([(a,b,a+sides),(b,b+sides,a+sides)])
+    s.add(triangle_mesh(verts,faces),c)
+
+def cup(s,pos,r,h,c,inside=None,flute=0):
+    x,y,z=pos;grid=[]
+    for t in np.linspace(0,1,14):
+        rad=r*(.22+.78*t**.7)
+        grid.append([(x+rad*(1+.05*math.sin(flute*a))*math.cos(a),y+h*t,z+rad*(1+.05*math.sin(flute*a))*math.sin(a)) for a in np.linspace(0,math.tau,49)])
+    s.add(grid_mesh(grid),c);inner=np.array(grid);inner[:,:,0]=x+(inner[:,:,0]-x)*.88;inner[:,:,2]=z+(inner[:,:,2]-z)*.88;s.add(grid_mesh(inner[:,::-1]),inside if inside is not None else tuple(v*.65 for v in c))
+    s.ell((x,y+.5,z),(r*.23,.7,r*.23),c)
+
+def branch(s,start,length,angle,depth,c,radius=1.1,spread=.5,plane=.3):
+    p=np.array(start,float);end=p+[length*math.sin(angle),length*math.cos(angle),length*plane*.25];s.rod([tuple(p),tuple(end)],radius,c)
+    if depth:
+        for sign in (-1,1):branch(s,end,length*.64,angle+spread*sign,depth-1,c,radius*.65,spread,plane*-1)
+
+def shoot(s,points,leaf_length,leaf_width,c,arrangement=2,serrate=0):
+    p=curve(points,15);s.rod(p,.55,tuple(x*.64 for x in c))
+    for j in range(2,len(p)-1):
+        for q in range(arrangement):
+            a=q*math.tau/arrangement+(j%2)*.35;st=p[j];tip=st+[leaf_length*math.cos(a),leaf_length*.48,leaf_length*math.sin(a)*.7]
+            blade(s,[st,(st+tip)*.5+[0,.6,0],tip],leaf_width,c,twist=.25*math.sin(a),lobes=serrate)
+
+def bryophyte(s,f,a,b,c):
+    if f=='umbrella':
+        for sign in [-1,1]:blade(s,[(-20*sign,-17,0),(0,-12,2),(20*sign,-5,0)],7,a,lobes=3)
+        for x,h in [(-11,17),(9,29)]:
+            s.rod([(x,-9,0),(x,h,0)],.8,c)
+            for j in range(8):q=j*math.tau/8;blade(s,[(x,h,0),(x+6*math.cos(q),h+2,6*math.sin(q)),(x+10*math.cos(q),h-2,10*math.sin(q))],2.6,b)
+    elif f=='crescent':
+        for q in [-1,0,1]:blade(s,[(q*5,-20,0),(q*11,0,3),(q*16+3,22,0)],6,a,lobes=2)
+        for x,y in [(-11,3),(9,14),(2,-8)]:
+            pts=[(x+4*math.cos(t),y+2,4*math.sin(t)+4) for t in np.linspace(0,math.pi,30)];s.rod(pts,.65,b)
+            for j in range(5):s.ell((x-2+j,y+2,5),( .5,.5,.5),c)
+    elif f=='antler_thallus':
+        for side in [-1,1]:
+            blade(s,[(side*4,-26,0),(side*6,-1,2),(side*15,24,0)],1.8,a)
+            for j in range(7):
+                y=-19+j*6;x=side*(5+j)
+                for sign in [-1,1]:
+                    end=np.array([x+sign*(8+j%3*2),y+5,1]);blade(s,[(x,y,1),end],1.3,a)
+                    for q in [-1,1]:blade(s,[end,end+[q*4,5,1]],.8,b)
+    elif f=='floating_heart':
+        for x,y,z,ang in [(-13,7,0,-.4),(12,-5,4,.3)]:
+            for sign in [-1,1]:blade(s,[(x,y-12,z),(x+sign*9,y+4,z+3),(x+sign*3,y+12,z)],5.5,a)
+            for j in range(9):blade(s,[(x-8+j*2,y-8,z),(x-9+j*2,y-11,z-2),(x-10+j*2,y-13,z-4)],.7,c)
+    elif f=='snakeskin':
+        for sign in [-1,1]:
+            blade(s,[(0,-25,0),(sign*9,-5,3),(sign*17,20,0)],8,a,lobes=2)
+            for j in range(7):s.rod([(sign*3,-18+j*5,3),(sign*10,-15+j*5,4),(sign*16,-18+j*5,2)],.28,b)
+        s.rod([(0,-18,3),(0,15,3)],.5,c)
+    elif f in ('fan_thallus','broad_tongue','fat_ribbon'):
+        specs={'fan_thallus':[(0,-20,0,-25,17,4,8),(0,-20,0,2,26,2,9),(0,-20,0,25,13,8,7)],'broad_tongue':[(-17,-20,0,-8,22,3,10),(-2,-18,2,16,30,0,13)],'fat_ribbon':[(-25,-10,0,5,15,0,7),(0,-16,5,25,9,8,9)]}[f]
+        for x,y,z,tx,ty,tz,w in specs:blade(s,[(x,y,z),((x+tx)*.5,(y+ty)*.5+5,z+5),(tx,ty,tz)],w,a,twist=.3,lobes=2 if f!='fat_ribbon' else 0)
+    elif f=='balloon':
+        for j in range(17):
+            t=j*2.399;rr=4+math.sqrt(j)*4;x=rr*math.cos(t);z=rr*math.sin(t)*.6;cup(s,(x,-15,z),3.2,8+j%3*3,a,b)
+    elif f=='spiral_wing':
+        pts=[(3*math.sin(t*.3),t-24,3*math.cos(t*.3)) for t in np.linspace(0,48,65)];s.rod(pts,.55,c)
+        grid=[]
+        for t in np.linspace(0,48,90):grid.append([(3*math.sin(t*.3)+r*math.cos(t*.42),t-24,3*math.cos(t*.3)+r*math.sin(t*.42)) for r in np.linspace(0,8,9)])
+        s.add(grid_mesh(grid),a)
+        for h in [-15,2,19]:s.ell((4,h,4),(2,3,2),b)
+    elif f=='flask':
+        for sign in [-1,1]:blade(s,[(0,-24,0),(sign*10,-7,4),(sign*22,13,0)],6,a,lobes=4)
+        for x,y in [(-7,-1),(8,10)]:s.ell((x,y,5),(2.3,4,2),b);cup(s,(x,y+2,5),1.1,5,c)
+    elif f=='ruffle_purple':
+        for j in range(9):
+            x=-23+j*5.5;blade(s,[(x,-17,0),(x-4,-3,4),(x+3,12+j%3*4,2)],4.7,a if j%3 else c,twist=1.7,lobes=5)
+        for x in [-14,12]:s.rod([(x,-8,0),(x+3,25,0)],.7,c);s.ell((x+3,25,0),(3.4,3.4,3.4),c)
+    elif f in ('three_rank','shingles','rounded_leaf','water_pockets','flat_feather','toothed_arch','three_tips','wool_feather','luminous_frond'):
+        config={'three_rank':([(0,-22,0),(1,0,1),(4,24,0)],7,3,3), 'shingles':([(-13,-22,0),(-4,-1,2),(16,20,0)],8,4,2),'rounded_leaf':([(-23,-14,0),(-1,-4,3),(22,15,1)],6,4,2),'water_pockets':([(-15,-24,0),(0,0,2),(10,20,0)],5,3,2),'flat_feather':([(-23,-18,0),(0,0,1),(19,22,1)],8,2.2,2),'toothed_arch':([(-24,-20,0),(-16,15,0),(6,24,3),(25,9,5)],8,3,2),'three_tips':([(-12,-25,0),(0,0,2),(23,22,2)],7,2.6,3),'wool_feather':([(-20,-25,0),(-3,0,1),(17,22,0)],11,.8,2),'luminous_frond':([(-18,-18,0),(-2,1,0),(18,23,0)],7,1.5,2)}[f]
+        pts,L,w,n=config;shoot(s,pts,L,w,a,n,serrate=9 if f=='toothed_arch' else 0)
+        if f=='flat_feather':
+            for sign in [-1,1]:shoot(s,[(0,-2,0),(sign*17,2,0),(sign*26,14,1)],4,1.3,b,2)
+        if f=='water_pockets':
+            for y in range(-16,20,5):s.ell((4,y,4),(2,2.8,2),b)
+        if f=='three_tips':
+            for x,y in [(-6,-7),(4,7),(13,17)]:
+                for q in [-1,0,1]:blade(s,[(x,y,4),(x+q*2,y+3,5),(x+q*3,y+5,4)],.9,b)
+        if f=='wool_feather':
+            for sign in [-1,1]:
+                for y in range(-15,18,5):shoot(s,[(0,y,2),(sign*12,y+3,2),(sign*20,y+8,1)],3,.3,b,2)
+    elif f in ('long_horns','ruffled_horns','short_horns'):
+        for j in range(7):
+            t=j*math.tau/7;blade(s,[(0,-20,0),(12*math.cos(t),-16,7*math.sin(t)),(23*math.cos(t),-9,14*math.sin(t))],6,a,twist=.8 if f=='ruffled_horns' else .2,lobes=4)
+        for j in range(7 if f!='short_horns' else 3):
+            x=-18+j*5;y=-11;h=29+j%3*6 if f!='short_horns' else 8
+            pts=curve([(x,y,2),(x+2,y+h*.5,3),(x+4,y+h,1)],25);tube(s,pts,np.linspace(.8,.13,len(pts)),b if j%2 else c)
+    elif f=='capitulum':
+        for j in range(9):
+            t=j*2.399;x=math.cos(t)*math.sqrt(j)*6;z=math.sin(t)*math.sqrt(j)*4;y=-18+j%3*5
+            shoot(s,[(x,y-4,z),(x,y+13,z)],3,.8,a,3)
+            for q in range(5):aa=q*math.tau/5;shoot(s,[(x,y+12,z),(x+6*math.cos(aa),y+18,z+6*math.sin(aa))],2,.6,b,2)
+    elif f=='haircap':
+        for j in range(5):
+            x=-17+j*8;shoot(s,[(x,-25,0),(x+2,-6,2),(x+3,2+j%2*5,0)],6,1.2,a,5)
+            s.rod([(x+2,-3,0),(x+4,24+j%2*7,0)],.65,c);s.ell((x+4,25+j%2*7,0),(2.8,4,2.8),b);s.cone((x+4,28+j%2*7,0),3,6,c,sides=8)
+    elif f=='twisted_seta':
+        for j in range(5):
+            x=-18+j*8;shoot(s,[(x,-23,0),(x,-10,0)],3,1,a,3);s.rod(curve([(x,-12,0),(x+7,14+j%2*7,1),(x+2,21+j%2*7,4)],35),.5,c);s.ell((x+1,21+j%2*7,4),(4,2.2,2),b,angle=.6)
+    elif f=='leafless_capsule':
+        s.rod([(-7,-24,0),(-3,8,0)],1,c);s.ell((2,12,0),(10,6,5),b,angle=-.35);s.rod([(-6,10,5),(4,16,4),(12,13,3)],.7,c);cup(s,(12,12,0),2.1,3,c)
+        for j in range(6):blade(s,[(-7,-25,0),(-10+j*1.5,-21,1),(-12+j*2,-20,0)],.5,a)
+    elif f=='sessile_capsule':
+        for j in range(7):
+            aa=j*math.tau/7;blade(s,[(0,-19,0),(9*math.cos(aa),-6,7*math.sin(aa)),(15*math.cos(aa),12,10*math.sin(aa))],4,a)
+        s.ell((0,-2,0),(7,13,6),b);cup(s,(0,10,0),3,4,c)
+        for j in range(16):aa=j*math.tau/16;s.rod([(3*math.cos(aa),14,3*math.sin(aa)),(2*math.cos(aa),19,2*math.sin(aa))],.22,b)
+    elif f=='stem_cups':
+        for x,y in [(-17,-8),(0,5),(16,-1)]:shoot(s,[(x,-24,0),(x,y,0)],4,1.6,a,4);cup(s,(x,y,0),4,5,b)
+    elif f=='white_cushion':
+        for j in range(31):
+            t=j*2.399;rr=math.sqrt(j)*4;x=rr*math.cos(t);z=rr*math.sin(t)*.65;h=10+13*math.sqrt(max(0,1-(rr/25)**2));shoot(s,[(x,-20,z),(x*.85,-20+h,z*.85)],3,.9,a if j%3 else b,3)
+    else:raise KeyError(f)
+
+def lichen(s,f,a,b,c):
+    if f=='scarlet_tips':
+        for x,h,z in [(-19,12,0),(-7,25,3),(8,17,-3),(20,30,2)]:
+            s.rod(curve([(x,-20,z),(x-3,-3,z+2),(x,h,z)],24),1.8,a)
+            for j in [-1,0,1]:s.ell((x+j*1.8,h+j%2*1.2,z),(2.5,2.1,2.5),b)
+            for q in range(3):blade(s,[(x,-18,z),(x+q*2-2,-13,z+2),(x+q*3-3,-10,z)],1.8,c)
+    elif f=='pixie_cups':
+        for x,y,z,r,h in [(-17,-18,-3,7,17),(2,-20,4,10,28),(20,-18,-2,5,12)]:cup(s,(x,y,z),r,h,a,c,flute=8)
+    elif f in ('reindeer','wolf','black_tips'):
+        if f=='reindeer':
+            for x,y,z,L,ang in [(-18,-22,-5,17,-.3),(0,-24,3,23,.1),(18,-20,0,16,.4)]:branch(s,(x,y,z),L,ang,4,a,.9,.5,.5)
+        elif f=='wolf':
+            for q in [-1,1]:
+                branch(s,(0,-24,0),23,q*.4,3,a,1.4,.65,.7)
+                for j in range(5):blade(s,[(q*10,-2+j*5,2),(q*(17+j),2+j*5,3),(q*(25+j*.5),8+j*5,0)],2.3,b,twist=.8)
+        else:
+            for x,z,ang in [(-15,0,-.25),(1,4,.1),(17,-2,.3)]:
+                branch(s,(x,-25,z),22,ang,3,a,1.1,.45,.4)
+                for j in [-1,0,1]:s.ell((x+j*9,20-abs(j)*3,z+3),(2.7,3.4,2.7),b)
+    elif f in ('long_beard','witch_hair'):
+        for j in range(19 if f=='long_beard' else 28):
+            if f=='long_beard':pts=[(-12+j*1.2,26,0),(-20+j*1.8,6,j%3*2),(-12+j*1.2,-28-j%4*2,math.sin(j)*4)]
+            else:
+                t=j*2.399;pts=[(-18,10,0),(-4+18*math.sin(t),6+11*math.cos(t),j%4*3),(26+7*math.sin(t),-19+9*math.cos(t),j%3*3)]
+            s.rod(curve(pts,45),.4 if f=='long_beard' else .3,a if j%4 else b)
+    elif f=='lace':
+        for j in range(7):
+            for q in range(4):
+                x=-22+j*7;y=-20+q*12;pts=[(x+4.5*math.cos(t),y+7*math.sin(t),3*math.sin(t+j*.3)) for t in np.linspace(0,math.tau,35)];s.rod(pts,.65,a if q%2 else b)
+        s.rod([(-23,26,0),(-8,31,0),(19,27,0)],1.1,c)
+    elif f=='oakmoss':
+        for sign in [-1,1]:
+            blade(s,[(0,24,0),(sign*10,3,4),(sign*25,-19,0)],3.7,a,twist=1.)
+            for j in range(4):blade(s,[(sign*(5+j*4),15-j*7,2),(sign*(16+j*2),8-j*7,5),(sign*(24+j*2),-2-j*7,3)],2.1,b,twist=-.6)
+    elif f=='golden_eye':
+        for x,y,z,r in [(-16,-5,-1,5),(1,4,3,8),(20,-9,0,6)]:
+            cup(s,(x,y,z),r,5,a,b,flute=11)
+            for j in range(12):t=j*math.tau/12;s.rod([(x+r*math.cos(t),y+5,z+r*math.sin(t)),(x+(r+5)*math.cos(t),y+8,z+(r+5)*math.sin(t))],.4,c)
+        for q in [-1,1]:branch(s,(0,-25,0),19,q*.45,2,a,.9,.6)
+    elif f in ('orange_lobes','broad_rosette','net_gray','stoneflower'):
+        n,w,L={'orange_lobes':(11,5,24),'broad_rosette':(7,8,28),'net_gray':(5,6,32),'stoneflower':(18,2.6,24)}[f]
+        for j in range(n):
+            t=j*math.tau/n;st=np.array([0,-5,0]);tip=np.array([L*math.cos(t),L*math.sin(t)-5,2*math.sin(j)])
+            blade(s,[st,tip*.55+[0,0,4],tip],w,a,twist=.4 if j%2 else -.3,lobes=5 if f=='broad_rosette' else 2)
+            if f=='net_gray':
+                for q in [0,1,2]:
+                    mid=st*.3+tip*.7+[q-1,0,5];s.rod([tuple(st+[0,0,4]),tuple(mid),tuple(tip+[0,0,1])],.3,b)
+        if f in ('orange_lobes','stoneflower'):
+            for x,y,r in [(-9,0,3),(5,7,4),(13,-12,2.8),(-3,-15,3.6)]:cup(s,(x,y,5),r,1.8,b,c)
+    elif f=='inflated_lobes':
+        for j in range(6):
+            x=-20+j*8;pts=curve([(0,-20,0),(x,-4,j%2*3),(x+3,14+j%3*5,2)],30);tube(s,pts,np.linspace(3,4,len(pts)),a)
+            cup(s,(x+3,14+j%3*5,2),4,3,a,c)
+    elif f in ('lung','dog_pelt','paired_fruits','orange_under','rock_tripe','leather_shield','pored_under','jelly','blue_ruffle'):
+        layouts={
+          'lung':[(-4,-24,0,-25,12,5,12),(0,-20,2,7,29,0,14),(7,-15,4,30,11,0,10)],
+          'dog_pelt':[(-22,-12,0,-2,19,9,15),(-4,-15,0,24,12,0,13)],
+          'paired_fruits':[(-25,-14,0,-8,22,6,12),(-7,-18,0,21,20,7,13)],
+          'orange_under':[(-22,-23,0,-12,13,15,12),(-10,-16,3,25,18,0,15)],
+          'rock_tripe':[(-2,-15,0,-20,20,7,17),(1,-17,0,23,24,2,15)],
+          'leather_shield':[(0,-22,0,-28,10,7,15),(0,-22,0,3,28,3,14),(0,-22,0,25,8,6,12)],
+          'pored_under':[(-23,-17,0,-8,24,12,15),(-6,-17,0,24,18,4,13)],
+          'jelly':[(-26,-18,0,-10,22,0,8),(-12,-20,0,11,19,8,10),(3,-22,1,28,10,3,9)],
+          'blue_ruffle':[(-16,-20,0,-25,15,3,8),(-5,-21,0,-5,25,8,11),(6,-22,0,25,12,3,9)]}
+        for j,(x,y,z,tx,ty,tz,w) in enumerate(layouts[f]):
+            col=b if f in ('orange_under','pored_under') and j==0 else a
+            blade(s,[(x,y,z),((x+tx)*.5,(y+ty)*.5,10),(tx,ty,tz)],w,col,twist=1.6 if f in ('jelly','blue_ruffle','rock_tripe') else .9,lobes=9 if f=='blue_ruffle' else 4)
+        if f=='lung':
+            for q in range(5):
+                y=-14+q*7;pts=[(-19,y,7),(-9,y+3,10),(0,y,12),(9,y+3,10),(20,y,6)];s.rod(pts,.5,b)
+            for x in [-13,-4,5,14]:s.rod([(x,-12,8),(x+2,6,12),(x,19,6)],.4,b)
+        elif f=='dog_pelt':
+            for j in range(17):x=-23+j*2.5;s.rod([(x,-12,2),(x+1,-21-j%3*3,3)],.45,c)
+        elif f=='paired_fruits':
+            for x,y in [(-14,11),(15,13)]:s.ell((x,y,12),(6,4,2),c)
+        elif f=='rock_tripe':s.rod([(0,-21,0),(0,-29,-4)],2.5,c)
+        elif f=='pored_under':
+            for j in range(15):t=j*2.399;rr=4+3*math.sqrt(j);s.ell((-10+rr*math.cos(t),7+rr*math.sin(t),13),(1.3,1.3,.4),c)
+    elif f=='concentric_fan':
+        grid=[]
+        for r in np.linspace(2,31,28):grid.append([(r*math.cos(t),-18+r*math.sin(t),5*math.sin(r*.17)+.13*r) for t in np.linspace(0,math.pi,55)])
+        g=np.array(grid)
+        for j in range(len(g)-1):s.add(grid_mesh(g[j:j+2]),[a,b,c,a,b][j%5])
+    elif f in ('script','map','bullseye','yellow_areoles','pink_discs'):
+        # Required natural substrate is specific to this attached growth form.
+        if f=='script':
+            s.rod(curve([(-12,-28,-7),(0,-4,-9),(10,29,-6)],30),8,a)
+            for j in range(14):x=-7+j%4*4;y=-22+(j//4)*14;s.rod(curve([(x,y,1),(x-3,y+4,2),(x+2,y+8,2),(x+1,y+12,1)],19),.65,b)
+        elif f=='map':
+            s.fin([(-28,-16,-4),(-15,22,-7),(12,27,-5),(28,-3,-4),(8,-24,-2)],5,b)
+            for j in range(47):t=j*2.399;rr=math.sqrt(j)*3.3;x=rr*math.cos(t);y=rr*math.sin(t);s.ell((x,y,2),(2.4+j%3*.4,2.4,.7),a)
+        elif f=='bullseye':
+            blade(s,[(-25,-22,-4),(-11,10,-2),(25,20,-2)],15,a,lobes=6)
+            for x,y,r in [(-10,-10,6),(4,8,9),(19,19,4)]:cup(s,(x,y,2),r,1.4,a,b)
+        elif f=='yellow_areoles':
+            s.fin([(-12,-29,-4),(-24,-4,-7),(-8,26,-4),(11,19,-3),(22,-16,-1)],5,c)
+            for j in range(28):t=j*2.399;rr=math.sqrt(j)*3.3;s.ell((rr*math.cos(t),rr*math.sin(t),2),(2.7,3.2,1.2),a if j%4 else b)
+        else:
+            s.rod([(-23,-21,-6),(-3,0,-6),(20,24,-6)],6,a)
+            for x,y,r in [(-18,-13,5),(-5,2,8),(12,19,6)]:s.ell((x,y,2),(r,r,.9),b)
+    elif f=='pink_lollipop':
+        for x,h,z,r in [(-20,5,0,5),(-6,21,4,8),(13,11,-2,6),(24,27,0,5)]:
+            s.rod([(x,-22,z),(x-2,h,z)],1.2,c);s.ell((x-2,h,z),(r,r*.5,r),b)
+        for j in range(17):t=j*2.399;rr=math.sqrt(j)*4;s.ell((rr*math.cos(t),-23,rr*math.sin(t)*.45),(3,1.2,2),a)
+    else:raise KeyError(f)
+
+def soft_foot(s,points,width,height,c):
+    p=curve(points,45);grid=[]
+    for j,pt in enumerate(p):
+        t=j/(len(p)-1);w=width*(.07+.93*math.sin(math.pi*t)**.55);h=height*(.16+.84*math.sin(math.pi*t)**.5)
+        tangent=p[min(j+1,len(p)-1)]-p[max(j-1,0)];tangent/=max(np.linalg.norm(tangent),1e-8);side=np.cross(tangent,[0,1.,0])
+        if np.linalg.norm(side)<.05:side=np.array([0.,0,1.])
+        side/=np.linalg.norm(side);up=np.cross(side,tangent)
+        grid.append([pt+side*w*math.cos(q)+up*h*max(-.2,math.sin(q)) for q in np.linspace(0,math.tau,25)])
+    s.add(grid_mesh(grid),c);head=p[-3]
+    for sign in [-1,1]:
+        start=head+np.array([0,1,sign*width*.4]);tip=start+np.array([3,5,sign*3]);s.rod([start,tip],.4,c);s.ell(tip,(.7,.7,.7),rgb('333D3D'))
+        s.rod([head+[0,0,sign*.6],head+[3,1,sign*2]],.25,c)
+    return p
+
+def shell(s,center,R,turns,spire,a,b,c,style='plain',phase=0,flatten=1):
+    n=240;tt=np.linspace(0,turns*math.tau,n);progress=tt/tt[-1];angle=tt-tt[-1]+phase
+    radius=R*(.035+.965*progress**1.65);rad=radius*.43
+    pts=np.column_stack((radius*np.cos(angle),spire*(1-progress),radius*np.sin(angle)*flatten))+np.array(center)
+    if style=='decollate':keep=progress>.26;pts=pts[keep];rad=rad[keep]
+    if style=='ribbed':rad*=1+.09*np.sin(np.linspace(0,turns*math.tau*15,len(rad)))
+    tube(s,pts,rad,a,sides=20)
+    tube(s,pts[-45:],rad[-45:]*.86,c,sides=20)
+    # A lip is an open annulus following the actual tube, with a dark aperture.
+    end=pts[-1];tangent=pts[-1]-pts[-2];tangent/=np.linalg.norm(tangent);up=np.eye(3)[np.argmin(abs(tangent))];u=np.cross(tangent,up);u/=np.linalg.norm(u);v=np.cross(tangent,u)
+    ring=[]
+    for rr in [rad[-1]*.86,rad[-1]*1.04]:ring.append([end+rr*(u*math.cos(t)+v*math.sin(t)) for t in np.linspace(0,math.tau,49)])
+    s.add(grid_mesh(ring),b)
+    if style in ('bands','axial','painted','ribbed'):
+        for q in [-.7,.2,.8] if style!='axial' else [-.2,.6]:
+            line=[]
+            for j,pt in enumerate(pts):
+                d=pts[min(j+1,len(pts)-1)]-pts[max(0,j-1)];d/=max(np.linalg.norm(d),1e-8);su=np.cross(d,[0,1.,0]);su/=max(np.linalg.norm(su),1e-8);sv=np.cross(d,su);line.append(pt+rad[j]*(su*math.cos(q)+sv*math.sin(q)))
+            s.rod(line,.35,b)
+    return pts,rad,end,u,v
+
+def mollusc(s,f,a,b,c):
+    slug_forms={
+      'spotted_slug':([(-27,-4,0),(-4,-2,1),(24,6,3)],5,5),
+      'leopard_slug':([(-28,-13,0),(-15,8,1),(5,18,2),(24,4,3)],5,6),
+      'banana_slug':([(-26,-19,0),(-9,-8,1),(12,2,3),(22,22,2)],6,7),
+      'triangle_slug':([(-24,-6,0),(-7,-2,2),(14,5,3)],10,5),
+      'blind_slug':([(-27,-14,0),(-9,-2,2),(7,12,1),(21,15,0)],3,3),
+      'shield_slug':([(-20,-12,0),(-12,1,1),(7,12,0),(21,8,1)],8,7),
+      'worm_slug':([(-24,-24,0),(-21,-2,2),(-2,15,3),(22,22,0)],2.5,3),
+      'longtail_semi':([(-32,-20,0),(-13,-15,2),(3,-5,1),(17,16,0)],4,4),
+      'tailcap_slug':([(-26,12,0),(-12,1,2),(5,-7,2),(26,-6,0)],5,4),
+      'earcap_semi':([(-22,-20,0),(-7,-10,0),(8,3,2),(24,18,0)],5,5),
+    }
+    if f in slug_forms:
+        points,w,h=slug_forms[f];p=soft_foot(s,points,w,h,a)
+        if f in ('spotted_slug','leopard_slug'):
+            for j in range(24):
+                t=.13+.72*(j/24);ix=int(t*(len(p)-1));pt=p[ix]+[0,h*.65,(j%3-1)*w*.55];s.ell(pt,(1.2 if f=='spotted_slug' else 2.2,.5,.85),b)
+        elif f=='triangle_slug':
+            # Athoracophoridae has one, not two, pairs of sensory tentacles.
+            s.parts=[part for j,part in enumerate(s.parts) if j not in (3,6)]
+            for u,v in [((-11,1,7),(3,11,7)),((3,11,7),(11,3,7)),((11,3,7),(-11,1,7))]:s.rod([u,v],.8,b)
+        elif f=='shield_slug':
+            blade(s,[(-16,-9,4),(-5,12,7),(8,16,1)],8,b,twist=.5)
+        elif f=='banana_slug':
+            s.rod(curve([(-8,-6,6),(5,1,9),(17,15,4)],25),.5,b);s.ell((5,6,6),(1.2,1,.3),c)
+        elif f=='blind_slug':
+            # Eyeless subterranean species: replace external eyes with short
+            # sensory papillae rather than the standard long ocular stalks.
+            s.parts=s.parts[:1]
+            for sign in [-1,1]:s.rod([(18,15,sign),(21,16,sign*1.7)],.4,b)
+        elif f=='worm_slug':
+            for j in range(12):pt=p[4+j*3];s.rod([pt+[0,1.8,-1.7],pt+[0,2.2,1.7]],.25,b)
+        elif f=='longtail_semi':shell(s,(3,-2,0),6,2,5,b,c,a,'bands',phase=.5)
+        elif f=='tailcap_slug':
+            blade(s,[(-25,11,0),(-20,19,3),(-12,13,0)],5,b,twist=.8)
+        elif f=='earcap_semi':shell(s,(-13,-7,0),5,1.3,2,b,c,a,phase=-.3,flatten=.7)
+        return
+    if f=='uncoiled_shell':
+        # Whittenia's detached final whorls rotate around three additional
+        # axes, rather than pretending an ordinary one-axis helix is four-axis.
+        p=[];last=np.array([-8.,-22.,0.])
+        for j,axis in enumerate([(0,1,0),(1,0,0),(0,0,1),(1,1,.2)]):
+            axis=np.array(axis,float);axis/=np.linalg.norm(axis);up=np.eye(3)[np.argmin(abs(axis))];u=np.cross(axis,up);u/=np.linalg.norm(u);w=np.cross(axis,u);R=3+j*3
+            seg=[last+R*(u*(math.cos(t)-1)+w*math.sin(t))+axis*(t*.7) for t in np.linspace(0,math.tau*(1.7 if j==0 else .85),70)]
+            p.extend(seg);last=seg[-1]
+        p=np.array(p);tube(s,p,np.linspace(.35,2.7,len(p)),a,16);tube(s,p[-25:],np.linspace(1.9,2.3,25),c,16);return
+    if f in ('trumpet_shell','detached_tube'):
+        if f=='trumpet_shell':pts,rr,end,u,v=shell(s,(-7,-17,0),8,5,38,a,b,c,'ribbed')
+        else:pts,rr,end,u,v=shell(s,(-9,-6,-2),16,3,8,a,b,c,'bands')

```
