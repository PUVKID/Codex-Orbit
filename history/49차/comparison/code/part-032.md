# Full comparison

[Index](README.md) · [Previous](part-031.md) · [Next](part-033.md)

```diff
+    elif k=='clothespin':
+        for z in (-2,2):b((0,0,z),(7,38,3),'wood',.08 if z>0 else -.08)
+        ring((0,0,0),4,1,plane='yz');rod((-4,-4,3),(4,-4,3),1)
+    elif k=='paperclip':t([(3,-14,0),(3,15,0),(-1,19,0),(-5,15,0),(-5,-17,0),(0,-23,0),(7,-17,0),(7,20,0),(1,26,0),(-9,20,0),(-9,-12,0)],.9)
+    elif k=='stapler':b((0,-8,0),(12,4,35),'dark');b((0,0,0),(11,8,34),'red');b((0,-5,0),(8,2,30),'metal')
+    elif k=='hole_punch':b((0,-10,0),(31,5,22),'dark');b((0,2,0),(29,5,17),'metal');
+    elif k=='adhesive_tape_dispenser':prism([(-20,-12),(20,-12),(20,1),(12,1),(10,-6),(-3,-6),(-9,12),(-20,12)],12,'dark');ring((-12,4,0),7,2.5,'gold');rod((-7,9,0),(20,1,0),.6,'white');teeth((15,2,0),4,1.5)
+    elif k=='pencil_sharpener':b((0,-5,0),(22,24,18),'wood');ring((0,3,10),4,1.5);rod((11,-1,0),(19,-1,0));rod((19,-1,0),(19,-12,0));b((19,-13,0),(6,3,4),'dark')
+    elif k=='fountain_pen':l([(0,-26),(1,-24),(3,-12),(3,13),(2,21),(0,22)],c='dark');prism([(-2,21),(0,31),(2,21)],1,'gold');b((0,6,3),(1,12,1),'gold')
+    elif k=='compass_drawing':e((0,20,0),(3,3,3),'metal');rod((0,20,0),(-13,-23,0),1.2);rod((0,20,0),(13,-23,0),1.2);rod((-6,0,0),(7,0,0),.7);b((0,26,0),(4,8,4),'dark')
+    elif k=='rubber_stamp':b((0,-15,0),(25,4,16),'dark');cyl((0,-9,0),8,8,'wood');rod((0,-4,0),(0,7,0),4,'wood');e((0,14,0),(7,8,7),'wood')
+    elif k=='ink_bottle':b((0,-7,0),(20,23,15),'glass');cyl((0,9,0),5,9,'glass');cyl((0,16,0),7,5,'dark');b((0,-6,8),(13,10,1),'white')
+    elif k=='book':b((0,0,0),(30,5,39),'white');b((0,-3,0),(32,1,41),'red');b((0,3,0),(32,1,41),'red');b((-15,0,0),(2,7,41),'red');b((0,4,0),(15,.5,2),'gold')
+    elif k.startswith('chess_'):
+        l([(0,-23),(12,-23),(12,-20),(8,-16),(6,-12),(3,5),(0,7)],c='white')
+        if k=='chess_pawn':e((0,9,0),(7,7,7),'white')
+        elif k=='chess_rook':
+            cyl((0,9,0),9,8,'white')
+            for i in range(6):a=i*math.tau/6;b((8*math.cos(a),16,8*math.sin(a)),(4,6,4),'white')
+        elif k=='chess_knight':prism([(-7,-1),(-7,15),(-3,25),(3,20),(12,12),(10,5),(3,8),(5,-1)],9,'white');e((3,16,5),(.8,.8,.7),'dark')
+        elif k=='chess_bishop':e((0,12,0),(7,11,7),'white');rod((-3,13,6),(3,20,6),.7,'dark');e((0,24,0),(2,2,2),'white')
+        elif k=='chess_queen':
+            l([(0,3),(6,3),(9,17),(0,17)],c='white')
+            for i in range(7):a=i*math.tau/7;e((8*math.cos(a),20,8*math.sin(a)),(2,3,2),'white')
+        else:cyl((0,12,0),6,16,'white');b((0,25,0),(3,12,3),'white');b((0,26,0),(10,3,3),'white')
+    elif k in ('domino','die'):
+        if k=='domino':
+            b((0,0,0),(18,35,5),'white');b((0,0,3),(16,.6,.6),'dark')
+            for x,y in ((0,9),(-5,-7),(5,-7),(-5,-13),(5,-13)):e((x,y,3),(1.4,1.4,.5),'dark')
+        else:
+            b((0,0,0),(23,23,23),'white')
+            for x,y in ((0,0),(-7,-7),(7,-7),(-7,7),(7,7)):e((x,y,12),(2,2,.5),'dark')
+            for z in (-6,6):e((12,0,z),(.5,2,2),'dark');e((0,12,z),(2,.5,2),'dark')
+    elif k=='spinning_top':l([(0,-23),(2,-17),(14,-3),(15,2),(6,10),(2,10),(2,21),(0,21)],c='wood')
+    elif k=='yo_yo':
+        for z in (-4,4):e((0,0,z),(14,14,3),'red');ring((0,0,z*1.6),9,.8,'gold')
+        t([(0,0,0),(4,10,0),(1,24,0)],.4,'white')
+    elif k=='rubiks_cube':
+        colors=('red','blue','gold')
+        for x in (-9,0,9):
+            for y in (-9,0,9):
+                for z in (-9,0,9):b((x,y,z),(8.2,8.2,8.2),colors[(int(x/9)+int(y/9)+int(z/9))%3])
+    elif k in ('skateboard','roller_skate','ice_skate','ski','sled','snowshoe'):
+        if k=='skateboard':b((0,0,0),(40,3,12),'wood');four_wheels((-12,12),-5,6,3)
+        elif k in ('roller_skate','ice_skate'):
+            b((0,-2,0),(31,7,12),'white');b((-10,8,0),(10,22,12),'white');b((0,-7,0),(33,2,13),'metal')
+            if k=='roller_skate':four_wheels((-10,10),-12,7,4)
+            else:t([(-17,-9,0),(-13,-16,0),(16,-16,0),(20,-12,0)],1.2)
+            for y in (2,6,10,14):rod((-6,y,7),(-14,y,7),.6,'dark')
+        elif k=='ski':
+            for z in (-5,5):b((0,0,z),(49,2,6),'red');t([(-24,0,z),(-28,3,z),(-29,7,z)],1.5,'red');b((0,3,z),(11,4,4),'dark')
+        elif k=='sled':
+            for z in (-9,9):t([(-23,-8,z),(-18,-12,z),(21,-12,z),(25,-6,z),(23,0,z)],1.5);rod((-12,-11,z),(-12,0,z));rod((12,-11,z),(12,0,z))
+            for z in (-6,-2,2,6):b((0,0,z),(35,3,3),'wood')
+        else:
+            pts=[(11*math.cos(a),22*math.sin(a),0) for a in np.linspace(0,math.tau,40,endpoint=False)];t(pts,1.2,'wood',True)
+            for y in range(-15,16,5):rod((-8,y,0),(8,y,0),.5,'white')
+            for x in (-6,-2,2,6):rod((x,-15,0),(x,15,0),.5,'white')
+    elif k in ('tennis_racket','badminton_racket'):
+        rx,ry=(12,16) if k=='tennis_racket' else (10,15)
+        t([(rx*math.cos(a),9+ry*math.sin(a),0) for a in np.linspace(0,math.tau,40,endpoint=False)],1.1,'body',True)
+        rod((0,-25,0),(0,-7,0),1.5,'dark')
+        for x in range(-6,7,3):rod((x,0,0),(x,20,0),.25,'white')
+        for y in range(0,22,3):rod((-8,y,0),(8,y,0),.25,'white')
+        if k=='tennis_racket':rod((0,-15,0),(-7,-3,0));rod((0,-15,0),(7,-3,0))
+    elif k=='baseball_glove':e((0,-6,0),(13,11,5),'wood');
+    elif k=='baseball_bat':l([(0,-28),(2,-28),(2,-24),(1.5,-20),(2,-5),(4,12),(4,24),(2,28),(0,28)],c='wood')
+    elif k=='golf_club':rod((0,-17,0),(0,28,0),.8);b((0,21,0),(3,16,3),'dark');e((6,-20,0),(9,4,5),'metal')
+    elif k=='bowling_pin':l([(0,-23),(7,-23),(9,-13),(7,-3),(3,8),(3,14),(5,18),(4,24),(0,26)],c='white');cyl((0,10,0),3.2,3,'red')
+    elif k=='bowling_ball':e((0,0,0),(17,17,17),'blue');
+    elif k=='basketball_hoop':rod((0,-25,-7),(0,18,-7),1.7);b((0,18,0),(34,23,2),'white');b((0,14,2),(12,8,1),'red');ring((0,10,11),8,1,'red',plane='xz');
+    elif k in ('football_helmet','fencing_mask'):
+        e((0,5,0),(15,17,13),'body' if k=='football_helmet' else 'dark');e((0,1,10),(12,13,5),'dark')
+        for y in (-5,2,9):t([(-13,y,7),(-10,y,18),(10,y,18),(13,y,7)],.8,'metal')
+        if k=='fencing_mask':
+            for x in range(-9,10,3):rod((x,-8,15),(x,17,15),.35)
+    elif k=='archery_bow':t([(0,-27,0),(-8,-17,0),(-10,0,0),(-8,17,0),(0,27,0)],1.5,'wood');rod((0,-27,0),(0,27,0),.3,'white');rod((-8,0,0),(26,0,0),.6,'wood');prism([(24,-2),(29,0),(24,2)],1,'metal')
+    elif k=='fishing_rod':rod((0,-26,0),(5,29,0),.65,'wood');b((0,-19,0),(3,14,3),'dark');ring((6,-12,0),4,1);t([(5,29,0),(13,-12,0),(13,-22,0),(16,-24,0),(18,-20,0)],.3,'white')
+    elif k=='anchor':rod((0,-15,0),(0,22,0),2);ring((0,26,0),5,1.3);rod((-13,15,0),(13,15,0),1.5);t([(-19,-8,0),(-13,-18,0),(0,-23,0),(13,-18,0),(19,-8,0)],2);prism([(-23,-10),(-16,-8),(-17,-2)],2,'metal');prism([(23,-10),(16,-8),(17,-2)],2,'metal')
+    elif k=='lifebuoy':ring((0,0,0),16,5,'white');
+    elif k=='diving_fins':
+        for z in (-6,6):prism([(-20,-9),(8,-6),(16,-2),(16,2),(8,6),(-20,9)],3,'blue');e((9,0,z),(8,4,3),'dark')
+    elif k=='ship_wheel':ring((0,0,0),15,1.8,'wood');
+    elif k=='propeller':
+        e((0,0,0),(4,4,5),'metal')
+        for i in range(3):
+            a=i*math.tau/3;add(sphere_mesh(1,20,12),(12*math.cos(a),12*math.sin(a),0),(13,4,1.5),a,c='wood')
+    elif k in ('bicycle','unicycle','kick_scooter','motorcycle'):
+        if k=='unicycle':wheel(0,-10,0,12);rod((0,-10,0),(0,21,0),1.5);b((0,22,0),(15,3,6),'dark');rod((-6,-12,0),(6,-8,0),1);b((-7,-12,0),(5,2,5),'dark');b((7,-8,0),(5,2,5),'dark')
+        else:
+            for x in (-19,19):wheel(x,-12,0,8 if k=='kick_scooter' else 10)
+            if k=='kick_scooter':b((0,-11,0),(32,3,7),'metal');rod((17,-12,0),(14,23,0),1.3);rod((6,23,0),(22,23,0),1.4,'dark')
+            else:
+                for a,bb in (((-19,-12,0),(-8,10,0)),((-8,10,0),(4,-12,0)),((4,-12,0),(-19,-12,0)),((-8,10,0),(12,10,0)),((12,10,0),(4,-12,0)),((12,10,0),(19,-12,0))):rod(a,bb,1,'body')
+                b((-8,14,0),(11,3,6),'dark');rod((12,10,0),(11,20,0));rod((7,21,-4),(16,21,4))
+                if k=='motorcycle':e((2,8,0),(11,6,6),'red');b((0,-4,0),(13,12,9),'metal');b((-12,12,0),(14,4,9),'dark');e((17,12,0),(3,4,4),'white')
+    elif k in ('car','bus','pickup_truck','dump_truck','fire_engine','ambulance','tractor','excavator','bulldozer','forklift','road_roller','concrete_mixer_truck','steam_locomotive','tram'):
+        four_wheels((-16,15),-14,10,7 if k=='tractor' else 6);b((0,-8,0),(43,5,20),'metal')
+        if k=='car':b((0,-1,0),(43,9,21),'body');b((-2,8,0),(23,13,18),'body');b((-2,9,10),(18,7,1),'glass');b((11,8,0),(1,9,16),'glass')
+        elif k in ('bus','tram','ambulance'):
+            b((0,3,0),(44,26,21),'white' if k=='ambulance' else 'body')
+            for x in range(-16,18,8):b((x,8,11),(6,9,1),'glass')
+            if k=='ambulance':b((0,20,0),(17,4,9),'red');b((0,-1,11),(3,11,1),'red');b((0,-1,11),(11,3,1),'red')
+            if k=='tram':t([(-4,17,0),(0,28,0),(8,22,0),(0,17,0)],.7);rod((-5,28,0),(6,28,0),1)
+        elif k in ('pickup_truck','dump_truck','fire_engine','concrete_mixer_truck'):
+            b((14,1,0),(15,21,20),'red' if k=='fire_engine' else 'body');b((14,5,11),(11,8,1),'glass')
+            if k=='pickup_truck':b((-9,-1,-9),(27,10,2),'body');b((-9,-1,9),(27,10,2),'body');b((-22,-1,0),(2,10,20),'body')
+            elif k=='dump_truck':b((-8,3,0),(27,17,23),'gold');b((-8,12,0),(24,1,20),'dark')
+            elif k=='fire_engine':
+                b((-9,-1,0),(27,14,20),'red')
+                for z in (-5,5):rod((-23,13,z),(19,13,z),.8)
+                for x in range(-21,20,4):rod((x,13,-5),(x,13,5),.6)
+                b((15,14,0),(10,3,10),'blue')
+            else:e((-8,6,0),(15,10,10),'white');ring((-8,6,0),10,.8,'red',plane='yz');b((-21,-1,0),(8,2,18),'metal')
+        elif k=='tractor':b((8,-2,0),(26,15,15),'red');b((-10,10,0),(15,22,16),'glass');b((-10,23,0),(20,3,21),'red');rod((10,6,-5),(10,22,-5),1.5,'dark');
+        elif k in ('excavator','bulldozer'):
+            b((-8,5,0),(18,21,19),'glass');b((-8,17,0),(21,3,22),'gold')
+            for z in (-12,12):b((0,-13,z),(42,10,5),'dark')
+            if k=='excavator':rod((2,6,0),(13,30,0),3,'gold');rod((13,30,0),(30,7,0),2.5,'gold');prism([(25,8),(36,4),(34,-7),(23,-5)],13,'metal')
+            else:rod((1,-7,-8),(25,-10,-8),1.5);rod((1,-7,8),(25,-10,8),1.5);b((26,-7,0),(4,18,31),'gold')
+        elif k=='forklift':b((-9,-1,0),(22,17,19),'gold');b((11,6,0),(3,39,20),'metal');b((24,-14,7),(23,2,3),'metal');b((24,-14,-7),(23,2,3),'metal');b((-8,19,0),(23,3,23),'gold');rod((-17,0,-10),(-17,18,-10));rod((-17,0,10),(-17,18,10))
+        elif k=='road_roller':b((-8,1,0),(19,19,18),'gold');b((-8,14,0),(24,3,23),'gold');e((17,-13,0),(9,9,14),'metal');
+        else: # Steam locomotive: boiler, smokestack, cab and driving rods.
+            e((4,0,0),(17,9,9),'dark');b((-16,6,0),(14,24,21),'red');b((-16,20,0),(19,3,25),'dark');cyl((12,16,0),3,16,'dark');cyl((0,12,0),4,7,'gold');rod((-17,-14,12),(15,-14,12),1.3)
+        for z in (-7,7):e((22,-3,z),(1.3,2,2),'white')
+    elif k=='tower_crane':
+        b((0,-24,0),(20,3,20),'metal')
+        for x in (-4,4):rod((x,-23,-4),(x,27,-4),1,'gold');rod((x,-23,4),(x,27,4),1,'gold')
+        rod((-20,23,0),(35,23,0),2,'gold');rod((0,32,0),(-20,23,0),.5);rod((0,32,0),(35,23,0),.5);rod((0,23,0),(0,32,0),1);rod((28,23,0),(28,-3,0),.5);t([(28,-3,0),(28,-8,0),(32,-8,0),(33,-5,0)],1);b((-17,20,0),(9,9,10),'dark')
+    elif k=='cable_car':b((0,-5,0),(29,23,22),'red');b((0,1,12),(24,10,1),'glass');b((0,8,0),(33,3,26),'dark');rod((0,9,0),(0,26,0),2);ring((0,27,0),4,1.5)
+    elif k in ('sailboat','canoe','submarine','tugboat'):
+        if k=='canoe':hull(49,7);rod((-19,0,0),(20,0,0),.8,'wood');b((0,1,0),(4,1,12),'wood');rod((-12,5,-14),(13,5,14),1,'wood');e((16,5,17),(7,1,4),'wood')
+        elif k=='submarine':e((0,0,0),(26,9,10),'gold');b((0,12,0),(11,13,8),'gold');t([(0,18,0),(0,25,0),(6,25,0)],1.3);b((-22,0,0),(3,17,3),'metal');b((-22,0,0),(3,3,20),'metal');
+        else:
+            hull(43,10)
+            if k=='sailboat':rod((0,-2,0),(0,32,0),1,'wood');prism([(1,30),(1,3),(22,3)],.8,'white');prism([(-2,25),(-18,3),(-2,3)],.8,'body')
+            else:b((0,6,0),(18,13,15),'white');b((0,14,0),(23,3,20),'red');cyl((-8,20,0),3,13,'dark');ring((12,-3,10),4,1.4,'dark')
+    elif k in ('airplane','glider','space_shuttle'):
+        e((0,0,0),(6,6,29),'white');b((0,0,0),(55,2,12),'body');b((0,3,-23),(23,2,8),'body');b((0,9,-23),(2,17,10),'body');e((0,4,15),(4,3,9),'glass')
+        if k=='airplane':
+            for x in (-13,13):e((x,-3,3),(3,3,10),'metal')
+        elif k=='glider':b((0,0,2),(68,1.3,8),'white')
+        else:
+            for x in (-6,0,6):e((x,-1,-28),(3,3,4),'dark')
+            prism([(-25,-8),(0,23),(25,-8)],2,'white')
+    elif k=='helicopter':e((0,0,0),(11,9,15),'body');e((0,2,10),(9,7,7),'glass');rod((0,0,-10),(0,4,-31),2,'body');rod((0,9,0),(0,17,0),1.5);b((0,18,0),(57,1,4),'dark');b((0,18,0),(4,1,42),'dark');b((0,8,-29),(15,1,3),'dark');
+    elif k=='rocket':l([(0,-25),(8,-25),(8,12),(6,20),(0,32)],c='white');
+    elif k in ('satellite','space_station'):
+        cyl((0,0,0),7,25,'metal');ring((0,0,0),8,1,'gold',plane='xz')
+        for x in (-23,23):panel((x,0,0),(25,24,1));rod((0,0,0),(x,0,0),1)
+        if k=='satellite':l([(0,0),(11,7),(10,7),(0,2)],(0,15,0),'white');rod((0,18,0),(0,30,0),.6)
+        else:
+            for y in (-17,17):b((0,y,0),(12,8,12),'white');rod((-25,y,0),(25,y,0),1.2)
+    elif k=='parachute':l([(0,28),(12,25),(22,17),(23,10),(0,13)],c='red');b((0,-24,0),(8,6,7),'wood');
+    elif k=='wind_turbine':rod((0,-29,0),(0,22,0),2,'white');e((0,22,0),(4,4,4),'white');
+    elif k=='water_wheel':ring((0,0,0),20,2,'wood');
+    elif k in ('windmill','lighthouse','water_tower','grain_silo','cooling_tower'):
+        if k=='windmill':l([(0,-26),(13,-26),(8,20),(0,29)],c='white',sides=8);e((0,12,10),(3,3,3),'wood')
+        elif k=='lighthouse':l([(0,-26),(12,-26),(7,18),(11,18),(11,21),(7,21),(7,28),(0,33)],c='white');cyl((0,24,0),6,6,'gold');ring((0,19,0),11,1,'dark',plane='xz')
+        elif k=='water_tower':
+            legs(0,-27,10,10,'metal');l([(0,0),(14,3),(14,21),(0,27)],c='metal');rod((11,-25,11),(11,18,11),.8)
+        elif k=='grain_silo':l([(0,-27),(13,-27),(13,20),(0,30)],c='metal');cyl((16,-10,0),2,35);rod((16,8,0),(0,25,0),1)
+        else:l([(0,-26),(19,-26),(14,-12),(10,3),(13,23),(13,25),(11,25),(8,3),(12,-12),(17,-24),(0,-24)],c='white')
+    elif k=='pagoda':
+        b((0,-25,0),(34,4,30),'white')
+        for y,w in ((-17,27),(-4,23),(9,19),(22,14)):b((0,y,0),(w*.55,9,w*.55),'white');l([(0,y+4),(w*.7,y+4),(w*.42,y+8),(0,y+8)],c='white',sides=4)
+        rod((0,28,0),(0,35,0),1,'gold')
+    elif k=='torii':
+        for x in (-15,15):rod((x,-25,0),(x,22,0),2.5,'red')
+        b((0,22,0),(48,4,6),'dark');b((0,13,0),(42,3,4),'red');b((0,18,0),(4,8,3),'red')
+    elif k=='triumphal_arch':
+        for x in (-15,15):b((x,-4,0),(12,40,16),'white');b((x,-25,0),(15,4,19),'white')
+        b((0,20,0),(43,10,19),'white');t([(-9,4,0),(-8,10,0),(0,15,0),(8,10,0),(9,4,0)],3,'white')
+    elif k in ('suspension_bridge','drawbridge'):
+        b((0,-4,0),(65,3,16),'metal')
+        for x in (-20,20):
+            for z in (-8,8):rod((x,-20,z),(x,23,z),1.3)
+            rod((x,20,-8),(x,20,8),1)
+        if k=='suspension_bridge':
+            for z in (-9,9):
+                t([(-32,-2,z),(-20,24,z),(0,6,z),(20,24,z),(32,-2,z)],.7)
+                for x in range(-16,17,4):rod((x,-3,z),(x,6+abs(x)*.8,z),.4)
+        else:
+            for z in (-8,8):rod((-20,22,z),(-2,6,z),.7);rod((20,22,z),(2,6,z),.7)
+            b((-8,1,0),(22,3,16),'wood',.4);b((8,1,0),(22,3,16),'wood',-.4)
+    elif k=='igloo':e((0,-7,0),(24,22,24),'white');b((0,-17,23),(19,17,18),'white');b((0,-19,33),(12,12,1),'dark');
+    elif k=='tent':prism([(-23,-20),(0,22),(23,-20)],37,'body');prism([(-17,-20),(0,14),(17,-20)],1,'dark');
+    elif k=='castle':
+        b((0,-10,0),(38,23,22),'white');b((0,-15,12),(9,14,1),'dark')
+        for x in (-21,21):
+            for z in (-13,13):cyl((x,0,z),6,42,'white');l([(0,21),(8,21),(0,32)],(x,0,z),'red')
+        for x in range(-15,16,6):b((x,5,10),(4,6,4),'white')
+    elif k=='pyramid':
+        # Four-sided pyramid, actual sloping triangular faces.
+        v=[];ix=[]
+        pts=[(-24,-20,-24),(24,-20,-24),(24,-20,24),(-24,-20,24)]
+        for j in range(4):
+            tri=np.array([pts[j],pts[(j+1)%4],(0,27,0)],dtype=float);n=np.cross(tri[1]-tri[0],tri[2]-tri[0]);n/=np.linalg.norm(n);start=len(v)
+            v.extend([(*p,*n) for p in tri]);ix.extend((start,start+1,start+2))
+        add((np.asarray(v,dtype='f4'),np.asarray(ix,dtype='u4')),c='gold');b((0,-20,0),(48,1,48),'gold')
+    elif k=='observatory':cyl((0,-14,0),23,23,'white');e((0,0,0),(24,22,24),'metal');b((0,11,20),(7,24,2),'dark');rod((0,12,15),(0,26,29),3,'white')
+    elif k=='radio_telescope':tripod(-5);rod((0,-5,0),(0,12,0),3);l([(0,0),(6,1),(14,5),(22,13),(21,13),(13,6),(5,2),(0,2)],(0,6,0),'white');
+    elif k=='oil_derrick':
+        for x,z in ((-13,-13),(-13,13),(13,-13),(13,13)):rod((x,-27,z),(x*.2,30,z*.2),1.2,'metal')
+        for y in range(-20,30,9):w=13*(30-y)/57+2;b((0,y,0),(w*2,1,w*2),'metal')
+        rod((0,-27,0),(0,30,0),1);b((17,-20,0),(10,10,13),'red')
+    elif k=='solar_panel':panel((0,6,0),(43,30,2));legs(-7,-23,16,6,'metal');b((0,-24,0),(38,2,17),'metal')
+    elif k=='tesla_coil':b((0,-25,0),(27,4,24),'wood');cyl((0,-3,0),5,39,'wood');
+    elif k=='van_de_graaff':b((0,-26,0),(26,4,22),'dark');b((0,-8,0),(6,34,9),'glass');e((0,19,0),(15,15,15),'metal');e((20,-5,0),(4,4,4),'metal');rod((20,-8,0),(20,-25,0))
+    elif k=='orrery':cyl((0,-24,0),13,4,'wood');rod((0,-22,0),(0,8,0),2,'gold');e((0,8,0),(7,7,7),'gold');
+    elif k=='gyroscope':
+        for plane,r in (('xy',19),('xz',16),('yz',13)):ring((0,0,0),r,1.2,'gold',plane)
+        rod((0,-23,0),(0,23,0),1.2);e((0,0,0),(7,3,7),'metal');cyl((0,-25,0),8,3,'dark')
+    elif k=='newtons_cradle':b((0,-22,0),(39,3,20),'wood');
+    elif k=='prism':prism([(-18,-15),(18,-15),(0,19)],26,'glass')
+    elif k=='horseshoe_magnet':t([(-11,19,0),(-11,-7,0),(-7,-17,0),(7,-17,0),(11,-7,0),(11,19,0)],4,'red');b((-11,20,0),(8,6,8),'white');b((11,20,0),(8,6,8),'blue')
+    elif k=='electromagnet':b((0,-15,0),(31,5,10),'metal');
+    elif k=='electric_motor':b((0,-15,0),(31,4,24),'metal');e((0,0,0),(15,12,12),'body');rod((-23,0,0),(23,0,0),2);b((0,14,0),(13,6,10),'dark');ring((-15,0,0),8,1.2,plane='yz')
+    elif k=='transformer':b((0,-14,0),(31,5,23),'metal');b((0,0,0),(25,25,16),'metal');
+    elif k in ('oscilloscope','multimeter','geiger_counter'):
+        if k=='oscilloscope':b((0,0,0),(42,27,23),'white');b((-8,0,13),(21,18,1),'glass');t([(-17,-1,14),(-11,3,14),(-8,-4,14),(-5,5,14),(0,0,14)],.5,'body');
+        elif k=='multimeter':b((0,0,0),(23,37,9),'gold');b((0,10,5),(17,8,1),'glass');dial((0,-3,6),6);t([(-5,-17,0),(-12,-28,0),(-19,-18,0)],.7,'red');rod((-19,-18,0),(-19,-4,0),1,'dark')
+        else:b((0,-2,0),(29,22,15),'wood');dial((0,2,8),7);t([(14,4,0),(23,14,0),(28,10,0),(27,-10,0)],1,'dark');rod((27,-10,0),(27,-23,0),2.3,'metal')
+    elif k in ('gears','pulley','piston','crankshaft','ball_bearing','coil_spring','chain','bolt','wing_nut'):
+        if k=='gears':
+            for x,r in ((-10,12),(13,9)):
+                ring((x,0,0),r,2);e((x,0,0),(3,3,2),'metal')
+                for i in range(16):a=i*math.tau/16;b((x+(r+1)*math.cos(a),(r+1)*math.sin(a),0),(3,3,4),'metal',a);rod((x,0,0),(x+r*math.cos(a),r*math.sin(a),0),.5)
+        elif k=='pulley':ring((0,0,0),14,2.2);ring((0,0,2),14,1.5);rod((-18,19,0),(18,19,0),1.5);t([(-13,-23,0),(-13,1,0),(-9,12,0),(0,15,0),(10,11,0),(14,0,0),(14,-23,0)],.8,'wood');rod((0,0,-4),(0,19,-4),2)
+        elif k=='piston':cyl((0,13,0),10,17);ring((0,17,0),10,.6,'dark',plane='xz');ring((0,11,0),10,.6,'dark',plane='xz');rod((0,5,0),(0,-15,0),2);ring((0,-19,0),6,2)
+        elif k=='crankshaft':
+            rod((0,-27,0),(0,27,0),2)
+            for y,x in ((-17,-6),(0,6),(17,-6)):b((x/2,y,0),(12,4,7),'metal');rod((x,y-4,0),(x,y+4,0),2.5)
+        elif k=='ball_bearing':ring((0,0,0),19,2);ring((0,0,0),11,2);
+        elif k=='coil_spring':t([(10*math.cos(i*.22),-25+i*.45,10*math.sin(i*.22)) for i in range(112)],1.5)
+        elif k=='chain':
+            for y in range(-22,23,9):ring((0,y,0),6,1.4,plane='xy' if y%18 else 'yz')
+        elif k=='bolt':cyl((0,17,0),9,7,'metal');l([(0,13),(4,13),(4,-23),(0,-23)],c='metal');t([(4.3*math.cos(i*.3),-23+i*.25,4.3*math.sin(i*.3)) for i in range(145)],.6)
+        else:cyl((0,0,0),5,7);e((-10,1,0),(10,3,5),'metal');e((10,1,0),(10,3,5),'metal');ring((0,4,0),2.4,.6,'dark',plane='xz')
+    elif k in ('erlenmeyer_flask','round_bottom_flask','beaker','graduated_cylinder','funnel','pipette','test_tube_rack','retort_stand','bunsen_burner','syringe','centrifuge','petri_dish','desiccator','distillation_apparatus'):
+        if k=='erlenmeyer_flask':l([(0,-23),(14,-23),(14,-18),(4,9),(4,24),(3,24),(3,9),(12,-19),(0,-21)],c='glass');cyl((0,-18,0),11,4,'blue')
+        elif k=='round_bottom_flask':e((0,-6,0),(15,15,15),'glass');cyl((0,15,0),4,25,'glass');ring((0,28,0),4,1,plane='xz')
+        elif k=='beaker':l([(0,-19),(14,-19),(14,21),(13,21),(13,-17),(0,-17)],c='glass');
+        elif k=='graduated_cylinder':cyl((0,-24,0),11,3,'glass');l([(0,-22),(5,-22),(5,26),(4,26),(4,-20),(0,-20)],c='glass');
+        elif k=='funnel':l([(0,-25),(2,-25),(2,-4),(15,17),(14,18),(1,-3),(1,-25)],c='glass')
+        elif k=='pipette':l([(0,-30),(1,-22),(1,-3),(3,0),(3,7),(1,10),(1,27),(0,27)],c='glass');e((0,28,0),(4,7,4),'red')
+        elif k=='test_tube_rack':
+            for y in (-18,3):b((0,y,0),(38,3,13),'wood')
+            for x in (-18,18):rod((x,-18,0),(x,7,0),1,'wood')
+            for x in (-12,-4,4,12):cyl((x,0,0),2.5,34,'glass');e((x,-17,0),(2.5,2.5,2.5),'glass')
+        elif k=='retort_stand':b((0,-25,0),(29,3,21),'metal');rod((-10,-24,0),(-10,28,0),1.2);rod((-10,12,0),(11,12,0),1);ring((11,12,0),7,1,plane='xz')
+        elif k=='bunsen_burner':cyl((0,-22,0),11,4,'metal');cyl((0,-2,0),3,36);rod((0,-15,0),(11,-15,0),2);e((0,24,0),(3,7,3),'blue')
+        elif k=='syringe':cyl((0,2,0),4,29,'glass');rod((0,-14,0),(0,-30,0),.6);cyl((0,21,0),1.3,13);b((0,29,0),(12,2,4),'white');b((0,17,0),(17,2,5),'white')
+        elif k=='centrifuge':cyl((0,-8,0),21,21,'white');cyl((0,3,0),19,2,'dark');
+        elif k=='petri_dish':l([(0,-4),(21,-4),(21,4),(20,4),(20,-2),(0,-2)],c='glass');ring((0,5,0),22,.8,plane='xz');e((5,-1,6),(3,.4,4),'gold')
+        elif k=='desiccator':l([(0,-23),(16,-23),(16,0),(20,3),(17,7),(15,20),(0,24)],c='glass');e((0,28,0),(4,3,4),'dark');cyl((0,-6,0),14,1,'white')
+        else:
+            e((-13,0,0),(10,10,10),'glass');rod((-13,8,0),(-13,27,0),2,'glass');rod((-10,10,0),(17,-4,0),2,'glass');e((22,-13,0),(8,8,8),'glass');rod((22,-6,0),(22,0,0),2,'glass');b((-13,-20,0),(15,3,15),'metal')
+    elif k in ('anemometer','rain_gauge','barometer','sextant','surveying_theodolite'):
+        if k=='anemometer':rod((0,-25,0),(0,17,0),1.5);cyl((0,-26,0),10,3,'dark');
+        elif k=='rain_gauge':cyl((0,-24,0),11,3,'metal');cyl((0,0,0),7,43,'glass');l([(0,21),(13,27),(12,27),(0,23)],c='metal')
+        elif k=='barometer':b((0,0,0),(20,48,5),'wood');dial((0,-10,4),8);b((0,11,4),(3,20,1),'white');rod((0,2,5),(0,16,5),.7,'red')
+        elif k=='sextant':t([(0,24,0),(-22,-15,0),(0,-23,0),(22,-15,0),(0,24,0)],1.5,'gold');rod((0,24,0),(12,-19,0),1.2,'gold');rod((-18,-10,0),(17,-10,0),1.5);b((0,12,0),(7,5,5),'glass');ring((0,-2,0),6,1,'dark')
+        else:tripod(-6);cyl((0,-5,0),9,5);b((0,5,0),(16,16,8),'gold');rod((-15,10,0),(15,10,0),3,'white');dial((0,0,6),5)
+    elif k=='stethoscope':ring((0,-22,0),6,1.7);t([(0,-16,0),(0,3,0),(-11,10,0),(-10,25,0)],1,'dark');t([(0,3,0),(11,10,0),(10,25,0)],1,'dark');
+    elif k=='crutches':
+        for z in (-7,7):
+            t([(-6,24,z),(-6,-6,z),(0,-12,z),(0,-28,z)],1.2);t([(6,24,z),(6,-6,z),(0,-12,z)],1.2);rod((-6,23,z),(6,23,z),2,'wood');rod((-6,6,z),(6,6,z),1.4,'wood')
+    elif k=='walker':
+        for x in (-14,14):t([(x,-25,9),(x,13,9),(x,21,3),(x,21,-7),(x,-25,-7)],1.3);rod((x,5,-7),(x,5,9),1)
+        rod((-14,14,-7),(14,14,-7),1.2);rod((-14,-4,-7),(14,-4,-7),1.2)
+    elif k=='prosthetic_leg':l([(0,27),(8,27),(7,10),(3,5),(0,5)],c='white');e((0,3,0),(4,4,4),'metal');rod((0,0,0),(0,-22,0),2);b((5,-25,0),(19,5,8),'dark')
+    elif k=='first_aid_box':b((0,-2,0),(33,23,16),'white');t([(-6,10,0),(-6,18,0),(6,18,0),(6,10,0)],1.5,'metal');b((0,-2,9),(4,15,1),'red');b((0,-2,9),(15,4,1),'red')
+    elif k=='toilet':
+        e((0,-9,5),(13,11,17),'white');e((0,-1,7),(10,2,13),'dark');ring((0,0,7),10,2,'white',plane='xz');b((0,8,-9),(23,24,9),'white');b((0,21,-9),(25,2,11),'white');e((0,-23,2),(9,4,11),'white');b((10,14,-3),(3,2,4),'metal')
+    elif k=='urinal':
+        e((0,0,0),(13,24,11),'white');e((0,1,8),(9,18,5),'dark');e((0,-14,8),(11,4,7),'white');rod((0,24,0),(0,31,0),1);rod((0,30,0),(6,30,0),1)
+    elif k=='bathtub':
+        e((0,-5,0),(27,12,15),'white');e((0,3,0),(24,5,12),'glass')
+        for x in (-18,18):
+            for z in (-9,9):e((x,-17,z),(3,5,3),'metal')
+        t([(-21,4,0),(-21,13,0),(-15,13,0)],1);e((-24,8,4),(2,2,2),'metal')
+    elif k=='washbasin':
+        e((0,0,0),(22,6,16),'white');e((0,3,2),(17,2,11),'glass');b((0,-17,-3),(9,29,10),'white');t([(0,2,-10),(0,15,-10),(0,17,-2),(0,12,1)],1.5);e((-8,6,-10),(3,2,3),'metal');e((8,6,-10),(3,2,3),'metal')
+    elif k=='shower_head':
+        t([(0,-27,0),(0,16,0),(8,24,0),(14,20,0)],1.8);e((15,17,0),(9,3,8),'metal')
+        for x in (-5,0,5):
+            for z in (-4,0,4):e((15+x,14,z),(.5,.5,.5),'dark')
+    elif k=='faucet':
+        cyl((0,-12,0),6,4);t([(0,-10,0),(0,14,0),(11,20,0),(20,15,0),(20,8,0)],2.4);rod((-8,-1,0),(8,-1,0),1.5);rod((0,-1,-8),(0,-1,8),1.5);e((0,-1,0),(3,3,3),'metal')
+    elif k=='radiator':
+        for x in range(-18,19,6):b((x,0,0),(4,33,10),'white');e((x,17,0),(2,2,5),'white')
+        for y in (-13,13):rod((-22,y,0),(22,y,0),1.7,'white')
+        rod((22,-13,0),(26,-13,0),1);ring((26,-9,0),3,1,'red',plane='xz')
+    elif k=='boiler':
+        b((0,0,0),(29,40,18),'white');dial((0,-4,10),5);b((0,10,10),(16,5,1),'dark');cyl((0,25,0),4,12)
+        for x in (-9,0,9):t([(x,-20,0),(x,-27,0),(x+4,-30,0)],1.3,'gold')
+    elif k=='air_conditioner':
+        b((0,0,0),(48,18,15),'white');b((0,-5,8),(40,4,1),'dark')
+        for x in range(-18,19,4):b((x,-5,9),(1,4,1),'metal')
+        e((19,5,8),(1,1,.5),'body')
+    elif k=='ceiling_fan':
+        cyl((0,24,0),6,3,'white');rod((0,23,0),(0,6,0),1.5);e((0,4,0),(8,4,8),'metal')
+        for i in range(4):a=i*math.tau/4;add(box((25,2,8),.4,3),(17*math.cos(a),3,17*math.sin(a)),c='wood');rod((0,4,0),(17*math.cos(a),3,17*math.sin(a)),1)
+        e((0,-2,0),(6,4,6),'white')
+    elif k=='dishwasher':
+        b((0,0,0),(31,38,27),'white');b((0,-2,14),(28,30,1),'metal');b((0,10,15),(20,2,2),'dark');b((0,16,14),(23,3,1),'dark');e((11,16,15),(1,1,.5),'red')
+    elif k=='rice_cooker':
+        e((0,-3,0),(17,14,14),'white');e((0,10,0),(17,4,14),'metal');t([(-6,13,0),(-6,18,0),(6,18,0),(6,13,0)],1.5,'dark');b((0,-5,14),(12,9,2),'dark');e((0,-5,16),(2,2,1),'red');b((-17,0,0),(5,4,9),'dark');b((17,0,0),(5,4,9),'dark')
+    elif k in ('waffle_iron','sandwich_press'):
+        b((0,-5,0),(29,7,27),'dark');b((0,1,-9),(29,4,7),'metal');b((0,10,-6),(29,4,27),'metal');t([(-7,12,5),(-7,18,5),(7,18,5),(7,12,5)],1.4,'dark')
+        if k=='waffle_iron':
+            for x in range(-11,12,5):
+                for z in range(-10,11,5):b((x,-1,z),(3,1,3),'gold')
+        else:rod((-12,0,-11),(12,0,11),.7,'gold');rod((-12,0,11),(12,0,-11),.7,'gold')
+    elif k=='citrus_press':
+        b((0,-24,0),(27,3,24),'metal');rod((-10,-22,0),(-10,27,0),2);l([(0,-1),(12,5),(11,6),(0,1)],c='metal');cyl((0,7,0),7,3);rod((-10,25,0),(17,25,0),2,'dark');rod((0,23,0),(0,10,0),2);l([(0,10),(8,10),(0,17)],c='metal')
+    elif k=='food_scale':b((0,-14,0),(27,10,22),'white');rod((0,-9,0),(0,0,0),2);cyl((0,2,0),15,3);dial((0,-13,12),7)
+    elif k=='pressure_cooker':
+        l([(0,-15),(11,-15),(14,-10),(14,10),(0,10)],c='metal');l([(0,10),(15,10),(11,15),(0,16)],c='metal');cyl((0,19,0),2,6,'dark')
+        for x in (-20,20):b((x,6,0),(13,4,6),'dark')
+        rod((-13,15,0),(13,15,0),1.5,'dark')
+    elif k=='rotary_eggbeater':
+        b((0,23,0),(5,10,5),'dark');rod((0,18,0),(0,3,0),1.2);ring((0,5,0),8,1.5);rod((8,5,0),(14,5,0),1);e((14,5,0),(2,3,2),'wood')
+        for x in (-5,5):
+            rod((x,0,0),(x,-12,0),.8)
+            for z in (-3,3):t([(x,-8,z),(x-3,-18,z),(x,-24,z),(x+3,-18,z),(x,-8,z)],.55)
+    elif k=='pizza_cutter':ring((0,10,0),11,2);e((0,10,0),(9,9,.6),'metal');rod((0,10,2),(0,-10,2),1.2);b((0,-18,2),(5,18,5),'wood')
+    elif k=='butter_churn':l([(0,-23),(13,-23),(10,14),(0,14)],c='wood',sides=16);ring((0,-15,0),12,1,plane='xz');ring((0,7,0),11,1,plane='xz');rod((0,14,0),(0,31,0),1.4,'wood');b((0,31,0),(12,3,4),'wood')
+    elif k=='cheese_press':
+        b((0,-24,0),(33,3,23),'wood')
+        for x in (-13,13):rod((x,-22,0),(x,24,0),2,'wood')
+        b((0,23,0),(32,4,9),'wood');cyl((0,-9,0),11,20,'wood');rod((0,25,0),(0,2,0),1.5);b((0,0,0),(23,3,19),'wood');rod((-10,29,0),(10,29,0),1,'wood')
+    elif k=='bundt_pan':l([(0,-6),(18,-6),(20,8),(18,8),(15,-3),(5,-3),(4,12),(3,12),(3,-6),(0,-6)],c='metal',sides=20)
+    elif k in ('muffin_pan','ice_cube_tray'):
+        cols,rows=(3,2) if k=='muffin_pan' else (4,3);b((0,-3,0),(cols*10+5,2,rows*10+5),'metal' if k=='muffin_pan' else 'blue')
+        for i in range(cols):
+            for j in range(rows):
+                x,z=(i-(cols-1)/2)*10,(j-(rows-1)/2)*10
+                if k=='muffin_pan':l([(0,-3),(3,-3),(4.5,4),(3.7,4),(2,-1),(0,-1)],(x,0,z),'metal')
+                else:b((x,0,z),(9,6,9),'blue');b((x,3.2,z),(6,1,6),'glass')
+    elif k=='egg_cup':l([(0,-18),(10,-18),(3,-15),(3,-6),(6,-3),(11,11),(10,12),(5,-2),(0,-3)],c='white')
+    elif k=='chopsticks':
+        rod((-4,-27,0),(-7,27,0),1,'wood');rod((4,-27,0),(7,27,0),1,'wood')
+    elif k in ('spoon','fork'):
+        rod((0,-27,0),(0,5,0),1.3,'metal')
+        if k=='spoon':e((0,13,0),(7,11,2),'metal');e((0,14,1.7),(5,8,.5),'dark')
+        else:
+            b((0,9,0),(12,9,2),'metal')
+            for x in (-5,-1.7,1.7,5):rod((x,12,0),(x,25,0),.65)
+    elif k=='butter_dish':b((0,-7,0),(35,3,22),'white');b((0,0,0),(28,12,17),'white');e((0,8,0),(4,2,3),'gold')
+    elif k=='toast_rack':
+        b((0,-12,0),(34,2,17),'metal')
+        for x in (-14,-7,0,7,14):t([(x,-11,-7),(x,8,-7),(x,15,0),(x,8,7),(x,-11,7)],.8)
+        ring((0,20,0),5,1)
+    elif k=='napkin_holder':
+        b((0,-13,0),(27,3,15),'metal')
+        for z in (-6,6):t([(-12,-12,z),(-12,5,z),(0,15,z),(12,5,z),(12,-12,z)],1)
+        b((0,-1,0),(21,22,9),'white')
+    elif k=='dish_rack':
+        b((0,-10,0),(37,2,25),'metal')
+        for x in range(-15,16,5):t([(x,-9,-11),(x,6,-11),(x,11,0),(x,6,11),(x,-9,11)],.7)
+        b((22,-4,0),(8,13,9),'white')
+    elif k=='trash_can':l([(0,-22),(12,-22),(15,17),(0,17)],c='metal');l([(0,18),(16,18),(12,21),(0,21)],c='metal');t([(-5,21,0),(-5,26,0),(5,26,0),(5,21,0)],1);rod((15,10,0),(19,10,0),1)
+    elif k=='dustpan':prism([(-17,-15),(17,-15),(13,6),(-13,6)],3,'red');t([(-14,-15,0),(-14,6,0),(14,6,0),(14,-15,0)],1.5,'red');b((0,17,0),(5,22,5),'dark')
+    elif k in ('broom','mop','toilet_brush'):
+        rod((0,-3,0),(0,29,0),1.3,'wood')
+        if k=='broom':prism([(-4,-2),(4,-2),(15,-25),(-15,-25)],6,'gold');
+        elif k=='mop':
+            b((0,-3,0),(22,4,7),'metal')
+            for i in range(11):x=-12+i*2.4;t([(x*.7,-5,0),(x,-17,2),(x*.8,-25,0)],1,'white')
+        else:
+            e((0,-15,0),(7,10,7),'white')
+            for a in np.linspace(0,math.tau,12,endpoint=False):rod((0,-13,0),(9*math.cos(a),-16,9*math.sin(a)),.6,'white')
+    elif k=='carpet_beater':
+        rod((0,-30,0),(0,-3,0),1.2,'wood')
+        for x in (-6,0,6):t([(0,-3,0),(x-8,6,0),(x-7,22,0),(x+7,22,0),(x+8,6,0),(0,-3,0)],.8,'wood')
+    elif k=='washboard':
+        for x in (-14,14):b((x,0,0),(4,42,5),'wood')
+        for y in (-20,20):b((0,y,0),(30,4,5),'wood')
+        b((0,0,0),(24,33,2),'metal')
+        for y in range(-15,16,3):rod((-11,y,2),(11,y,2),.7)
+    elif k=='plunger':l([(0,-23),(12,-23),(11,-17),(6,-11),(0,-11)],c='red');rod((0,-11,0),(0,29,0),1.5,'wood')
+    elif k=='toilet_paper_holder':
+        for x in (-12,12):t([(x,0,-6),(x,0,6)],1.2)
+        rod((-12,0,6),(12,0,6),1.2);e((0,0,6),(10,9,9),'white');b((0,-12,14),(18,17,1),'white')
+    elif k=='towel_rack':
+        for x in (-21,21):rod((x,0,-5),(x,0,5),1.3);e((x,0,-6),(3,3,1),'metal')
+        rod((-21,0,5),(21,0,5),1.3);b((0,-13,6),(27,27,2),'white')
+    elif k=='soap_dispenser':b((0,-8,0),(17,27,13),'glass');cyl((0,10,0),4,9,'metal');rod((0,16,0),(0,22,0),1.5);rod((0,22,0),(13,22,0),1.5)
+    elif k=='toothbrush':b((0,-12,0),(4,30,3),'body');b((0,12,0),(6,15,3),'white');
+    elif k=='razor':b((0,-11,0),(4,30,4),'dark');b((0,9,0),(17,8,5),'metal');b((0,10,3),(15,1,1),'dark');b((0,7,3),(15,1,1),'dark')
+    elif k=='comb':b((0,11,0),(43,6,3),'wood');
+    elif k=='hairbrush':b((0,-18,0),(5,20,4),'wood');e((0,6,0),(9,17,4),'wood');
+    elif k=='hand_mirror':e((0,9,0),(13,17,2),'gold');e((0,9,2),(11,15,.5),'metal');b((0,-19,0),(5,23,4),'gold')
+    elif k=='coat_stand':
+        cyl((0,-27,0),13,3,'wood');rod((0,-26,0),(0,29,0),1.8,'wood')
+        for i in range(6):a=i*math.tau/6;t([(0,17,0),(12*math.cos(a),22,12*math.sin(a)),(13*math.cos(a),28,13*math.sin(a))],1,'wood')
+    elif k=='coat_hanger':t([(0,10,0),(-23,-5,0),(23,-5,0),(0,10,0),(0,17,0),(6,22,0),(10,17,0)],1.2,'wood')
+    elif k=='shoehorn':rod((0,-26,0),(0,8,0),1.5,'metal');e((0,16,0),(6,12,1.5),'metal');ring((0,-27,0),3,.7)
+    elif k=='boot_jack':prism([(-10,-24),(10,-24),(14,17),(5,17),(0,9),(-5,17),(-14,17)],5,'wood');b((0,1,-5),(20,5,8),'wood')
+    elif k=='shoe_last':e((4,-5,0),(21,9,8),'wood');e((-10,6,0),(9,17,8),'wood');ring((-10,22,0),3,1,plane='xz')
+    elif k in ('mannequin','dress_form'):
+        e((0,6,0),(9,16,6),'white');e((0,-6,0),(10,7,7),'white')
+        if k=='mannequin':
+            e((0,27,0),(6,8,6),'white');rod((0,20,0),(0,23,0),2,'white')
+            for x in (-7,7):rod((x,-10,0),(x,-31,0),2.5,'white');e((x,-32,2),(3,2,5),'white');rod((x,15,0),(x*2,-4,0),2,'white')
+        else:rod((0,-12,0),(0,-29,0),1.5);cyl((0,-30,0),12,3,'dark');cyl((0,24,0),3,5,'white')
+    elif k=='ironing_board':
+        e((0,5,0),(28,2.5,10),'body')
+        for z in (-6,6):rod((-17,-23,z),(17,3,z),1);rod((17,-23,z),(-17,3,z),1)
+        rod((-19,-24,-9),(-19,-24,9),1);rod((19,-24,-9),(19,-24,9),1)
+    elif k in ('crib','bunk_bed','bed'):
+        levels=(-12,15) if k=='bunk_bed' else (-7,)
+        for y in levels:b((0,y,0),(45,5,25),'white');b((0,y-4,0),(48,3,28),'wood');b((-13,y+4,0),(13,3,21),'white')
+        for x in (-24,24):
+            for z in (-14,14):rod((x,-25,z),(x,25 if k!='bed' else 8,z),1.5,'wood')
+            b((x,10 if k=='bed' else 25,0),(3,4,29),'wood')
+        if k=='crib':
+            for x in range(-20,21,5):rod((x,-9,-14),(x,23,-14),.7,'wood');rod((x,-9,14),(x,23,14),.7,'wood')
+        elif k=='bunk_bed':
+            for y in range(-22,22,7):rod((15,y,15),(24,y,15),.8,'wood')
+    elif k=='hammock':
+        for x in (-28,28):rod((x,-22,0),(x,19,0),1.5,'wood')
+        for z in np.linspace(-9,9,9):t([(-28,17,0),(-18,-1,z),(0,-8,z),(18,-1,z),(28,17,0)],.6,'white')
+        rod((-30,-23,-8),(-30,-23,8),2,'wood');rod((30,-23,-8),(30,-23,8),2,'wood')
+    elif k=='sofa':b((0,-10,0),(43,13,22),'body');b((0,3,-9),(43,23,7),'body');
+    elif k in ('table','desk','drafting_table'):
+        if k=='drafting_table':b((0,7,0),(43,3,29),'wood',.15);rod((-17,-23,-10),(-17,5,-10),1.5);rod((17,-23,-10),(17,5,-10),1.5);rod((-17,-23,10),(-17,0,10),1.5);rod((17,-23,10),(17,0,10),1.5)
+        else:b((0,6,0),(47,4,29),'wood');legs(4,-24,20,11)
+        if k=='desk':
+            b((13,-4,0),(16,15,23),'wood')
+            for y in (-7,0):b((13,y,13),(5,1,2),'metal')
+    elif k in ('wardrobe','bookshelf','filing_cabinet','dresser'):
+        width,height,depth=(33,53,20) if k in ('wardrobe','bookshelf') else (30,39,22)
+        b((0,0,-depth/2),(width,height,2),'wood' if k!='filing_cabinet' else 'metal')
+        for x in (-width/2,width/2):b((x,0,0),(2,height,depth),'wood' if k!='filing_cabinet' else 'metal')
+        for y in (-height/2,height/2):b((0,y,0),(width,2,depth),'wood' if k!='filing_cabinet' else 'metal')
+        if k=='bookshelf':
+            for y in (-12,3,18):
+                b((0,y,0),(width,2,depth),'wood')
+                for x in (-11,-6,0,5,11):b((x,y+6,0),(3,11,12),'red' if x%2 else 'blue')
+        elif k=='wardrobe':
+            for x in (-8,8):b((x,0,11),(15,50,2),'wood');b((x/4,0,13),(1,9,1),'metal')
+        else:
+            for y in (-13,0,13):b((0,y,12),(27,11,2),'wood' if k=='dresser' else 'metal');b((0,y,14),(7,1.5,2),'dark')
+    elif k=='lectern':b((0,-25,0),(28,3,20),'wood');b((0,-7,0),(15,34,11),'wood');b((0,13,0),(36,4,28),'wood',-.2);b((0,15,13),(34,3,3),'wood')
+    elif k=='easel':
+        for x in (-14,14):rod((x,-28,0),(x*.2,28,0),1.5,'wood')
+        rod((0,23,0),(0,-28,-19),1.5,'wood');b((0,-8,2),(35,3,5),'wood');b((0,6,1),(27,31,2),'white');b((0,24,2),(9,3,4),'wood')
+    elif k=='safe':b((0,0,0),(35,39,28),'dark');b((0,0,15),(29,33,3),'metal');dial((-5,5,18),6);rod((8,-7,18),(8,5,18),1.5);rod((3,-2,18),(13,-2,18),1.5)
+    elif k=='cash_register':b((0,-12,0),(33,10,27),'dark');b((0,-1,-5),(30,16,16),'metal');b((0,15,-7),(25,12,4),'dark');b((0,15,-4),(21,8,1),'glass');
+    elif k=='banknote_counter':b((0,-7,0),(31,18,23),'white');b((0,4,-7),(23,5,9),'dark');b((0,5,-10),(20,1,17),'white');b((0,-8,12),(24,7,3),'dark');b((0,3,8),(12,5,1),'glass')
+    elif k in ('vending_machine','atm'):
+        b((0,0,0),(32,55,23),'body')
+        if k=='vending_machine':
+            b((-3,5,13),(21,34,1),'glass')
+            for y in (-7,4,15):
+                b((-3,y-4,14),(20,1,1),'metal')
+                for x in (-9,-3,3):cyl((x,y,14),2,6,'red' if x==-9 else 'gold')
+            b((11,8,13),(3,13,1),'dark');b((0,-20,13),(22,6,1),'dark')
+        else:b((0,10,13),(22,15,1),'glass');b((0,-2,15),(24,5,9),'metal');b((0,-14,13),(17,3,1),'dark');b((9,0,14),(3,3,1),'gold')
+    elif k in ('ticket_gate','turnstile'):
+        if k=='ticket_gate':
+            for z in (-12,12):b((0,-6,z),(33,30,9),'metal');b((11,10,z),(8,2,6),'glass')
+            b((0,-1,0),(3,20,19),'blue')
+        else:
+            cyl((0,-10,0),7,34);e((0,7,0),(5,5,5),'metal')
+            for i in range(3):a=i*math.tau/3;rod((0,7,0),(23*math.cos(a),7+23*math.sin(a),0),1.5)
+    elif k=='parking_meter':cyl((0,-26,0),8,3);rod((0,-25,0),(0,4,0),1.5);b((0,14,0),(16,22,9),'metal');dial((0,17,5),6);b((0,5,5),(9,2,1),'dark')
+    elif k=='bollard':cyl((0,-25,0),8,3,'metal');cyl((0,0,0),4,48,'dark');cyl((0,15,0),4.2,5,'white');e((0,24,0),(4,2,4),'dark')
+    elif k=='road_sign':rod((0,-29,0),(0,22,0),1.4);prism([(-14,9),(14,9),(14,26),(-14,26)],2,'blue');rod((-8,17,2),(8,17,2),1,'white');prism([(4,12),(11,17),(4,22)],1,'white')
+    elif k=='speed_bump':e((0,-4,0),(29,5,12),'gold');
+    elif k=='manhole_cover':cyl((0,0,0),22,3,'metal');ring((0,2,0),19,1,'dark',plane='xz');
+    elif k=='drain_grate':
+        for x in (-21,21):b((x,0,0),(3,4,31),'metal')
+        for z in (-14,14):b((0,0,z),(44,4,3),'metal')
+        for x in range(-16,17,5):b((x,0,0),(2,4,27),'metal')
+    elif k=='greenhouse':
+        b((0,-21,0),(43,3,31),'white');b((0,-3,0),(40,32,28),'glass');prism([(-20,13),(0,30),(20,13)],28,'glass')
+        for x in (-20,-10,0,10,20):rod((x,-20,15),(x,13,15),.7,'white');rod((x,13,15),(0,30,15),.7,'white')
+        b((0,-6,16),(10,26,1),'dark')
+    elif k=='gazebo':
+        cyl((0,-23,0),25,3,'wood');l([(0,14),(29,14),(0,32)],c='red',sides=6)
+        for i in range(6):a=i*math.tau/6;rod((22*math.cos(a),-21,22*math.sin(a)),(22*math.cos(a),15,22*math.sin(a)),1.2,'wood')
+    elif k in ('barn','watermill'):
+        b((0,-5,0),(40,32,32),'red' if k=='barn' else 'white');prism([(-23,11),(0,29),(23,11)],37,'dark');b((0,-11,17),(17,24,2),'wood');rod((-8,-22,19),(8,1,19),.8,'white');rod((8,-22,19),(-8,1,19),.8,'white')
+        if k=='watermill':
+            ring((25,-8,0),17,2,'wood',plane='yz')
+            for i in range(12):a=i*math.tau/12;rod((25,-8,0),(25,-8+17*math.cos(a),17*math.sin(a)),1,'wood');b((25,-8+17*math.cos(a),17*math.sin(a)),(11,3,3),'wood')
+    elif k=='quonset_hut':
+        b((0,-19,0),(45,2,39),'white');e((0,-17,0),(23,24,20),'metal');b((0,-20,0),(48,6,41),'dark');b((0,-6,21),(24,20,1),'dark')
+        for x in (-8,0,8):rod((x,-16,22),(x,3,22),.6)
+    elif k in ('truss_bridge','cantilever_bridge','aqueduct'):
+        b((0,-8,0),(67,3,15),'metal' if k!='aqueduct' else 'white')
+        if k=='aqueduct':
+            for x in (-26,-13,0,13,26):b((x,-22,0),(5,27,12),'white')
+            for x in (-19.5,-6.5,6.5,19.5):t([(x-4,-17,0),(x-4,-12,0),(x,-8,0),(x+4,-12,0),(x+4,-17,0)],2,'white')
+            b((0,-4,-7),(67,5,2),'white');b((0,-4,7),(67,5,2),'white')
+        else:
+            for z in (-8,8):
+                rod((-33,13,z),(33,13,z),1)
+                for x in range(-30,31,10):rod((x,-7,z),(x,13,z),.8);rod((x,-7,z),(min(x+10,33),13,z),.8)
+                if k=='cantilever_bridge':
+                    for x in (-20,20):rod((x,-23,z),(x,28,z),1.5);rod((x,28,z),(0,-7,z),1.3);rod((x,28,z),(33 if x>0 else -33,-7,z),1.3)
+    elif k=='dam':
+        prism([(-29,-25),(29,-25),(21,23),(-21,23)],18,'white');b((0,25,0),(45,4,24),'white')
+        for x in (-12,0,12):b((x,10,10),(6,23,2),'dark');b((x,24,0),(9,8,12),'metal')
+        b((0,-22,14),(45,3,16),'glass')
+    elif k=='lock_gate':
+        for z in (-15,15):b((0,-7,z),(50,30,5),'white')
+        for x in (-14,14):b((x,-6,0),(3,28,27),'wood');rod((x,11,-17),(x,11,17),1)
+        b((0,-22,0),(50,2,25),'glass')
+    elif k=='weir':
+        b((0,-14,0),(54,14,16),'white');b((0,-5,-8),(54,5,5),'glass');b((0,-10,5),(52,2,24),'glass');
+    elif k=='harbor_breakwater':
+        b((0,-13,0),(59,13,17),'white')
+        for x in (-24,-12,0,12,24):
+            for z in (-13,13):rod((x,-9,z),(x+5,-19,z+5),3,'white');rod((x-4,-19,z),(x+4,-10,z),3,'white');rod((x,-17,z-5),(x,-13,z+5),3,'white')
+        cyl((24,2,0),2,17,'red');e((24,13,0),(3,3,3),'white')
+    else:raise KeyError('Unimplemented real object: '+k)
+
+    # Deliberate small repeated components belong to ONE object, never new subjects.
+    if k=='whisk':
+        for a in np.linspace(0,math.pi,6,endpoint=False):
+            t([(5*math.cos(a)*math.sin(u),-8+30*math.sin(u/2),5*math.sin(a)*math.sin(u)) for u in np.linspace(0,math.tau,28)],.55)
+    elif k=='slotted_spatula':
+        for x in (-4,0,4):b((x,12,1.2),(1,11,.4),'dark')
+    elif k=='grater':
+        for y in range(-13,13,5):
+            for x in (-5,0,5):e((x,y,5.5),(1.5,1,.5),'dark')
+    elif k=='toaster':
+        for z in (-4,4):b((0,11,z),(23,1,3),'dark');b((0,14,z),(20,7,2),'wood')
+        b((15,2,0),(2,4,3),'dark')
+    elif k=='desk_fan':
+        for i in range(3):a=i*math.tau/3;add(sphere_mesh(1,18,10),(7*math.cos(a),7+7*math.sin(a),0),(9,3,1),a,c='body')
+        for i in range(12):a=i*math.tau/12;rod((0,7,2),(15*math.cos(a),7+15*math.sin(a),2),.4)
+    elif k=='balance_scale':
+        for x in (-18,18):
+            for z in (-5,5):rod((x,15,0),(x,0,z),.4,'gold')
+            l([(0,-2),(8,0),(7,1),(0,0)],(x,0,0),'gold')
+    elif k in ('typewriter','keyboard'):
+        for row in range(4):
+            for col in range(10):b((-16+col*3.5,0 if k=='typewriter' else 3,-8+row*4),(2.5,1.3,2.8),'white')
+        b((0,1 if k=='typewriter' else 3,8),(18,1.3,3),'white')
+    elif k=='projector':
+        for x in (-9,9):ring((x,13,0),9,2);e((x,13,0),(2,2,2),'metal')
+    elif k=='game_controller':
+        for x,y,c in ((10,7,'red'),(14,3,'blue'),(10,-1,'gold')):e((x,y,7),(1.6,1.6,1),c)
+        for x in (-5,5):e((x,-1,7),(3,3,2),'metal')
+    elif k=='hole_punch':
+        for x in (-9,9):cyl((x,-4,0),2,11);b((x,-11,0),(5,2,7),'metal')
+    elif k=='baseball_glove':
+        for x,y,a in ((-12,5,-.6),(-6,12,-.2),(1,15,0),(8,12,.3),(14,4,.7)):add(sphere_mesh(1,18,12),(x,y,0),(4,10,4),a,c='wood')
+        t([(-8,5,5),(-2,10,6),(5,10,6),(11,5,5)],.7,'gold')
+    elif k=='bowling_ball':
+        for x,y,z in ((-4,8,14),(4,8,14),(0,1,17)):e((x,y,z),(2,2,.7),'dark')
+    elif k=='basketball_hoop':
+        for i in range(10):a=i*math.tau/10;rod((8*math.cos(a),10,11+8*math.sin(a)),(5*math.cos(a),-2,11+5*math.sin(a)),.35,'white')
+    elif k=='lifebuoy':
+        for a in (0,math.pi/2,math.pi,math.pi*1.5):add(sphere_mesh(1,16,10),(16*math.cos(a),16*math.sin(a),0),(5,5,5.2),c='red')
+    elif k=='ship_wheel':
+        for i in range(8):a=i*math.tau/8;rod((0,0,0),(23*math.cos(a),23*math.sin(a),0),1.2,'wood')
+        e((0,0,0),(4,4,3),'gold')
+    elif k=='helicopter':
+        for x in (-10,10):t([(x,-7,-7),(x,-14,-7),(x,-14,14),(x,-11,18)],1)
+    elif k=='rocket':
+        for a in (0,math.pi/2,math.pi,math.pi*1.5):
+            x,z=12*math.cos(a),12*math.sin(a);b((x,-19,z),(3 if abs(x)<1 else 12,15,12 if abs(z)>1 else 3),'red')
+        ring((0,5,0),8,.7,'red',plane='xz');cyl((0,-28,0),5,6,'dark')
+    elif k=='parachute':
+        for i in range(8):a=i*math.tau/8;rod((23*math.cos(a),10,23*math.sin(a)),(3*math.cos(a),-21,3*math.sin(a)),.35,'white')
+    elif k in ('wind_turbine','windmill'):
+        y,z=(22,1) if k=='wind_turbine' else (12,11)
+        for i in range(3 if k=='wind_turbine' else 4):
+            a=i*math.tau/(3 if k=='wind_turbine' else 4);add(box((25,3 if k=='wind_turbine' else 8,1.5),.2,2),(13*math.cos(a),y+13*math.sin(a),z),a=a,c='white' if k=='wind_turbine' else 'wood')
+    elif k=='water_wheel':
+        for i in range(12):a=i*math.tau/12;rod((0,0,0),(20*math.cos(a),20*math.sin(a),0),1,'wood');b((20*math.cos(a),20*math.sin(a),0),(7,3,13),'wood',a)
+    elif k=='radio_telescope':
+        for i in range(3):a=i*math.tau/3;rod((20*math.cos(a),18,20*math.sin(a)),(0,30,0),.7)
+        e((0,30,0),(2,2,2),'dark')
+    elif k=='tesla_coil':
+        t([(5.4*math.cos(i*.35),-22+i*.15,5.4*math.sin(i*.35)) for i in range(250)],.45,'gold');ring((0,20,0),12,4,'metal',plane='xz')
+    elif k=='orrery':
+        for i,r in enumerate((12,18,25)):ring((0,8-i*4,0),r,.4,'gold',plane='xz');e((r,8-i*4,0),(2+i,2+i,2+i),'body' if i%2 else 'blue');rod((0,8-i*4,0),(r,8-i*4,0),.6,'gold')
+    elif k=='newtons_cradle':
+        for z in (-8,8):t([(-17,-20,z),(-17,20,z),(17,20,z),(17,-20,z)],1)
+        for x in (-12,-6,0,6,12):
+            e((x,-4,0),(3,3,3),'metal')
+            for z in (-8,8):rod((x,20,z),(x,-4,0),.3,'white')
+    elif k=='electromagnet':
+        for x in (-10,10):cyl((x,2,0),3,29);t([(x+4*math.cos(i*.4),-10+i*.3,4*math.sin(i*.4)) for i in range(85)],.6,'gold')
+        b((0,17,0),(28,4,9),'metal')
+    elif k=='transformer':
+        for x in (-7,7):
+            for y in range(-8,10,3):ring((x,y,0),6,1.1,'gold',plane='xz')
+        for x in (-10,10):rod((x,13,0),(x,20,0),1.5)
+    elif k=='oscilloscope':
+        for x in (8,16):
+            for y in (-7,1,9):dial((x,y,13),2)
+    elif k=='ball_bearing':
+        for i in range(10):a=i*math.tau/10;e((15*math.cos(a),15*math.sin(a),0),(2.8,2.8,2.8),'metal')
+    elif k in ('beaker','graduated_cylinder'):
+        for y in range(-13,20,5):b((3,y,14 if k=='beaker' else 5),(5 if k=='beaker' else 3,.5,.5),'white')
+    elif k=='centrifuge':
+        for i in range(6):a=i*math.tau/6;e((12*math.cos(a),5,12*math.sin(a)),(3,2,3),'glass')
+        e((0,5,0),(4,2,4),'metal')
+    elif k=='anemometer':
+        for i in range(3):a=i*math.tau/3;x,z=17*math.cos(a),17*math.sin(a);rod((0,17,0),(x,17,z),.8);e((x,17,z),(5,3,5),'metal')
+    elif k=='stethoscope':
+        for x in (-10,10):e((x,25,0),(2,3,2),'metal')
+    if k=='broom':
+        for x in range(-13,14,2):rod((x*.25,-4,3.1),(x,-24,3.1),.3,'wood')
+    elif k in ('toothbrush','hairbrush'):
+        for x in (-3,0,3):
+            for y in range(7,20,3):rod((x,y,2),(x,y,7),.45,'white')
+    elif k=='comb':
+        for x in range(-19,20,2):rod((x,8,0),(x,-10,0),.5,'wood')
+    elif k=='sofa':
+        for x in (-21,21):b((x,-2,0),(7,20,25),'body');rod((x,-17,-7),(x,-23,-7),1.5,'wood');rod((x,-17,7),(x,-23,7),1.5,'wood')
+        for x in (-11,11):b((x,-1,3),(19,5,18),'white')
+    elif k=='cash_register':
+        for x in (-10,-5,0,5,10):
+            for z in (2,7,12):b((x,5,z),(3,2,3),'white')
+        b((0,-11,15),(13,2,2),'metal')
+    elif k=='speed_bump':
+        for x in (-20,-10,0,10,20):b((x,0,0),(4,1,19),'dark')
+    elif k=='manhole_cover':
+        for x in (-12,-6,0,6,12):rod((x,2,-14),(x,2,14),.55,'dark');rod((-14,2,x),(14,2,x),.55,'dark')
+    return parts
--- before/src/decade_objects_b02_46.py
+++ after/src/decade_objects_b02_46.py
@@ -0,0 +1,302 @@
+"""Second authored everyday-object collection, grouped by real function.
+
+Each recipe lists physical parts for one named object; there is no generic fallback.
+The topic manifest partitions original and new subjects without duplicating keys.
+"""
+from __future__ import annotations
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+
+class _Builder:
+    def __init__(self,color):
+        from calendar_renderer import sphere_mesh,box,lathe,_transformed
+        from fruit_surface import surface_tube
+        self.sphere=sphere_mesh;self.box=box;self.lathe=lathe;self.transform=_transformed;self.tube=surface_tube;self.parts=[]
+        self.colors={'a':tuple(color),'m':(.45,.49,.53),'d':(.018,.025,.033),'w':(.78,.76,.68),'r':(.55,.035,.02),'b':(.025,.10,.37),'g':(.58,.35,.07),'t':(.26,.105,.035),'v':(.18,.39,.43)}
+    def add(self,mesh,p=(0,0,0),s=(1,1,1),c='a'):
+        self.parts.append((self.transform(mesh,p,s),self.colors[c],.7 if c in 'mg' else .05,.26 if c=='v' else .44))
+    def B(self,p,s,c='a'):self.add(self.box(s,min(s)*.1,3),p,c=c)
+    def E(self,p,s,c='a'):self.add(self.sphere(1,20,12),p,s,c)
+    def R(self,a,b,r=1,c='m'):self.add(self.tube([a,b],r,False,10),c=c)
+    def O(self,p,r,minor=1,c='m',plane='xy'):
+        pts=[]
+        for i in range(32):
+            a=math.tau*i/32;x,y=r*math.cos(a),r*math.sin(a);q=(x,y,0) if plane=='xy' else (x,0,y) if plane=='xz' else (0,x,y);pts.append(np.asarray(p)+q)
+        self.add(self.tube(pts,minor,True,10),c=c)
+    def C(self,p,r,h,c='m'):self.add(self.lathe([(0,-h/2),(r,-h/2),(r,h/2),(0,h/2)],32),p,c=c)
+    def L(self,p,profile,c='a'):self.add(self.lathe(profile,32),p,c=c)
+    def P(self,points,depth,c='a'):
+        vs=[];ix=[];n=len(points)
+        for z,sign in ((-depth/2,-1),(depth/2,1)):
+            start=len(vs)
+            for x,y in points:vs.append((x,y,z,0,0,sign))
+            for j in range(1,n-1):ix.extend((start,start+j,start+j+1) if sign==1 else (start,start+j+1,start+j))
+        for j in range(n):
+            a=np.array(points[j]);b=np.array(points[(j+1)%n]);normal=np.array([b[1]-a[1],a[0]-b[0],0.]);normal/=np.linalg.norm(normal);start=len(vs)
+            for p,z in ((a,-depth/2),(b,-depth/2),(b,depth/2),(a,depth/2)):vs.append((*p,z,*normal))
+            ix.extend((start,start+1,start+2,start,start+2,start+3))
+        self.add((np.array(vs,dtype='f4'),np.array(ix,dtype='u4')),c=c)
+    def grid(self,p,nx,ny,step,s,c='m'):
+        for i in range(nx):
+            for j in range(ny):self.B((p[0]+i*step[0],p[1]+j*step[1],p[2]),s,c)
+    def wheels(self,xs=(-15,15),y=-13,z=10,r=6):
+        for x in xs:
+            for zz in (-z,z):self.O((x,y,zz),r,1.5,'d');self.E((x,y,zz),(2,2,2),'m')
+
+# group|key|Korean name|explicit dimensional recipe. Commands use xyz then size.
+_DATA = r'''
+workshop|ball_peen_hammer|볼핀망치|B 0 -8 0 4 31 4 t;B -4 12 0 15 7 7 m;E 7 12 0 5 5 5 m
+workshop|adze|자귀|R 0 -25 0 0 13 0 1.5 t;B 0 12 6 16 3 18 m;B 0 13 -6 6 6 9 m
+workshop|wood_plane|대패|B 0 -6 0 39 9 15 t;B 0 -12 0 40 1 16 m;B 0 4 0 5 17 12 m;O -12 6 0 6 1.8 t xy;E 13 3 0 4 6 4 t
+workshop|spokeshave|스포크셰이브|B 0 0 0 16 7 10 m;R -8 0 0 -26 2 0 2 t;R 8 0 0 26 2 0 2 t;B 0 -4 2 12 2 8 m;E -5 6 0 2 3 2 m;E 5 6 0 2 3 2 m
+workshop|wood_chisel|목공끌|B 0 -16 0 6 20 5 t;R 0 -5 0 0 4 0 1.6 m;B 0 15 0 9 22 2 m
+workshop|gimlet|송곳|R 0 -27 0 0 12 0 1 m;R -12 15 0 12 15 0 3 t;O 0 -7 0 2 0.4 m xz
+workshop|coping_saw|실톱|R -15 -12 0 -15 17 0 1.5 m;R -15 17 0 18 17 0 1.5 m;R 18 17 0 18 -12 0 1.5 m;R -15 -12 0 18 -12 0 0.35 m;B -15 -23 0 5 18 5 t
+workshop|brace_drill|목공핸드브레이스|R 0 -26 0 0 -9 0 1.2 m;R 0 -9 0 12 -1 0 1.5 m;R 12 -1 0 12 13 0 2 t;R 12 13 0 0 20 0 1.5 m;E 0 25 0 5 4 5 t
+workshop|bolt_cutter|볼트절단기|R -2 4 0 -13 -27 0 2 r;R 2 4 0 13 -27 0 2 r;B 0 7 0 11 7 5 m;R -4 8 0 -7 20 0 2 m;R 4 8 0 7 20 0 2 m;R -7 20 0 -2 23 0 1.5 m;R 7 20 0 2 23 0 1.5 m
+workshop|rivet_gun|리벳건|B 0 9 0 17 7 9 m;R -5 6 0 -13 -20 0 2 d;R 5 6 0 13 -20 0 2 d;R 0 12 0 0 23 0 1.5 m;E 0 3 2 2 2 2 m
+workshop|wire_stripper|와이어스트리퍼|R -7 -24 0 -3 4 0 2 r;R 7 -24 0 3 4 0 2 r;B -4 13 0 4 19 3 m;B 4 13 0 4 19 3 m;O 0 14 0 2 0.5 d xy
+workshop|ratchet_socket_wrench|라쳇복스렌치|R 0 -27 0 0 9 0 2 m;O 0 16 0 7 2 m xy;C 0 16 0 4 8 m;B 0 -19 0 5 17 5 d
+workshop|hex_key|육각렌치|R -11 -24 0 -11 20 0 2 m;R -11 20 0 16 20 0 2 m
+workshop|pipe_cutter|파이프커터|R -8 14 0 -16 14 0 3 m;R -16 14 0 -16 -13 0 3 m;R -16 -13 0 10 -13 0 3 m;R 8 -23 0 8 11 0 1.4 m;O 8 12 0 4 1.5 m xy;B 8 -23 0 13 4 7 d
+workshop|tile_cutter|타일절단기|B 0 -15 0 43 5 20 m;R -20 -8 -6 20 -8 -6 1.1 m;R -20 -8 6 20 -8 6 1.1 m;B 0 -7 0 8 6 16 m;R 0 -3 0 -9 23 0 1.5 r;O 0 -10 0 3 1 m yz
+kitchen|cleaver|중식도|B 0 10 0 22 23 2 m;B 0 -16 0 5 23 5 t;O -7 18 1 1 0.4 d xy
+kitchen|peeler|감자칼|B 0 -16 0 5 22 4 d;R -8 9 0 -3 -5 0 1.4 m;R 8 9 0 3 -5 0 1.4 m;B 0 9 0 17 3 2 m
+kitchen|garlic_press|마늘다지기|B 0 8 0 13 12 11 m;R -5 2 0 -9 -25 0 2 m;R 5 2 0 9 -25 0 2 m;B 0 14 0 10 2 9 d
+kitchen|potato_masher|감자으깨개|B 0 19 0 5 17 5 t;R 0 10 0 0 -11 0 1.4 m;O 0 -15 0 11 1 m xz;R -9 -15 -4 9 -15 -4 0.8 m;R -10 -15 2 10 -15 2 0.8 m;R -7 -15 7 7 -15 7 0.8 m
+kitchen|kitchen_tongs|주방집게|R -7 -22 0 0 22 0 1.5 m;R 7 -22 0 0 22 0 1.5 m;E -8 -23 0 4 6 1.5 m;E 8 -23 0 4 6 1.5 m
+kitchen|skimmer|건지개|R 0 -27 0 0 3 0 1.1 m;O 0 13 0 10 1 m xy;R -8 9 0 8 9 0 0.4 m;R -9 14 0 9 14 0 0.4 m;R -6 19 0 6 19 0 0.4 m
+kitchen|fish_slice|생선서빙주걱|B 0 -17 0 5 19 4 t;B 0 4 0 3 23 2 m;B 0 17 0 19 10 2 m
+kitchen|pasta_server|파스타국자|R 0 -28 0 0 4 0 1.2 m;O 0 13 0 8 1.5 m xy;R -8 13 0 -12 17 0 1 m;R 8 13 0 12 17 0 1 m;R -5 19 0 -7 24 0 1 m;R 5 19 0 7 24 0 1 m
+kitchen|pastry_wheel|페이스트리커터|B 0 -18 0 5 18 5 t;R 0 -9 0 0 10 0 1 m;O 0 17 0 8 1 m xy;E 0 17 0 7 7 0.8 m
+kitchen|salad_spinner|샐러드스피너|E 0 -4 0 18 14 18 v;C 0 10 0 19 3 w;C 0 14 0 3 5 w;R 0 17 0 13 17 0 1.3 w;E 13 20 0 3 3 3 r
+kitchen|mandoline_slicer|만돌린채칼|B 0 0 0 19 3 43 w;B 0 2 0 17 1 5 m;B 0 3 13 14 4 9 d;R -8 -2 -15 -8 -17 -15 1 m;R 8 -2 -15 8 -17 -15 1 m
+kitchen|bamboo_steamer|대나무찜기|C 0 -4 0 18 18 t;C 0 8 0 19 3 t;O 0 13 0 4 1.3 t xy
+kitchen|tagine|타진냄비|C 0 -14 0 20 5 t;L 0 0 0 0,-11/19,-11/6,20/4,22/0,22 t;E 0 24 0 4 3 4 t
+kitchen|samovar|사모바르|E 0 0 0 13 19 13 g;C 0 -22 0 9 4 g;C 0 21 0 9 3 g;R 0 24 0 0 29 0 2 g;R 11 -8 0 21 -8 0 1.5 g;R 20 -7 0 20 -2 0 1 g;O -17 5 0 5 1 g xy;O 17 5 0 5 1 g xy
+kitchen|sugar_tongs|각설탕집게|R 0 21 0 -7 -17 0 1.3 g;R 0 21 0 7 -17 0 1.3 g;E -8 -20 0 3 4 1 g;E 8 -20 0 3 4 1 g
+appliances|electric_kettle|전기주전자|E 0 -4 0 12 18 11 w;C 0 -22 0 14 3 d;C 0 14 0 8 3 m;O 15 0 0 10 2 d xy;B 11 16 0 8 4 5 w
+appliances|induction_hob|인덕션레인지|B 0 -3 0 43 5 29 d;O -10 0 0 9 0.5 w xz;O 11 0 0 7 0.5 w xz;B 14 0 10 7 0.5 2 r
+appliances|electric_hotplate|전기열판|B 0 -6 0 30 10 26 w;C 0 1 0 10 3 d;E 0 -5 14 3 3 1 d;O 0 3 0 6 0.5 m xz
+appliances|electric_blanket_controller|전기담요조절기|B 0 0 0 15 28 7 w;O 0 4 4 5 1 d xy;E 0 11 4 1 1 0.5 r;R 0 -14 0 0 -24 0 0.8 d;B 0 -27 0 7 5 4 d
+appliances|dehumidifier|제습기|B 0 0 0 27 39 18 w;B 0 -10 10 23 13 1 v;B 0 12 10 22 7 1 d;B 0 21 0 13 2 5 d
+appliances|humidifier|가습기|E 0 -11 0 15 9 12 w;E 0 6 0 12 15 10 v;B 0 21 0 9 3 6 w;R 0 23 0 4 26 0 1 v
+appliances|air_purifier|공기청정기|C 0 -1 0 13 37 w;C 0 19 0 13 2 d;O 0 21 0 8 0.7 v xz;B 0 -3 13 16 24 1 m
+appliances|food_dehydrator|식품건조기|B 0 -15 0 31 8 27 w;B 0 0 0 29 22 25 v;B 0 13 0 32 3 28 w;B 0 17 0 11 4 6 d
+accessories|buttonhook|단추끼우개|B 0 -18 0 6 19 5 t;R 0 -8 0 0 15 0 0.8 m;R 0 15 0 5 22 0 0.8 m;R 5 22 0 11 18 0 0.8 m;R 11 18 0 8 13 0 0.8 m
+accessories|tatting_shuttle|태팅셔틀|E 0 0 -2 21 6 1.5 t;E 0 0 2 21 6 1.5 t;C 0 0 0 3 7 w;R -18 0 0 -24 1 0 0.5 m
+office|quill_pen|깃펜|R -2 -28 0 2 11 0 0.6 t;E 3 12 0 5 18 0.7 w;R 1 -1 1 5 27 1 0.3 t
+office|dip_pen|딥펜|R 0 -27 0 0 14 0 1.3 t;L 0 0 0 0,27/2,15/1,12/0,12 g
+office|chalk|분필|C 0 0 0 3 43 w;E 0 -22 0 3 1 3 w
+office|chalkboard_eraser|칠판지우개|B 0 -2 0 29 7 15 d;B 0 3 0 30 4 16 t
+office|inkstone|벼루|B 0 0 0 24 5 39 d;E 0 3 -9 9 0.6 7 v;B 0 3 7 17 0.7 19 m
+office|calligraphy_brush|서예붓|R 0 -7 0 0 30 0 1.5 t;L 0 0 0 0,-28/3,-18/3,-7/0,-7 d;O 0 32 0 2 0.5 t xy
+office|slide_rule|계산자|B 0 0 0 54 7 3 w;B 0 0 2 50 2 1 t;B 8 0 3 9 10 1 v;R 8 -5 4 8 5 4 0.3 r
+office|calculator|계산기|B 0 0 0 21 31 5 d;B 0 10 3 17 6 1 v;G -6 -10 4 4 4 4 4 2.5 2.5 1 w
+office|clipboard|클립보드|B 0 0 0 27 39 2 t;B 0 1 2 23 32 0.4 w;B 0 19 3 13 5 2 m
+office|ring_binder|링바인더|B 0 0 -2 33 3 41 b;B -15 3 0 3 9 41 b;O -11 5 -12 4 0.6 m xy;O -11 5 12 4 0.6 m xy;B 1 4 1 25 1 36 w
+office|letter_opener|편지칼|B 0 -17 0 5 19 4 g;L 0 0 0 0,29/2,17/2,-7/0,-7 m
+office|sealing_wax_stamp|봉인도장|C 0 -17 0 8 5 g;R 0 -14 0 0 9 0 2 t;E 0 15 0 6 9 6 t
+office|paper_guillotine|작두재단기|B 0 -9 0 36 3 31 t;R -16 -6 -15 -16 24 -15 1.5 m;R -16 24 -15 -16 24 19 1.5 m;B -16 24 20 5 4 9 d
+office|book_press|제본프레스|B 0 -19 0 34 4 23 t;B 0 6 0 34 5 23 t;R -12 -16 0 -12 23 0 1.2 m;R 12 -16 0 12 23 0 1.2 m;R -18 24 0 18 24 0 1.3 t;B 0 -10 0 26 11 18 w
+office|desk_organizer|책상정리함|B 0 -12 0 37 3 21 t;B -10 -2 0 14 18 18 t;B -10 8 0 10 1 14 d;B 10 -8 0 15 7 18 t;R -12 5 0 -15 27 0 1 r;R -8 5 0 -5 23 0 1 b
+office|business_card_holder|명함꽂이|B 0 -7 0 32 3 17 m;B 0 2 -6 32 17 2 m;B 0 -2 7 32 8 2 m;B 0 2 0 27 14 4 w
+office|document_scanner|문서스캐너|B 0 -3 0 33 7 41 w;B 0 1 0 29 1 36 v;B 0 6 -17 33 8 5 w;B 12 1 17 3 0.5 3 r
+furniture|chaise_longue|긴안락의자|B 0 -6 0 47 7 19 a;E -18 6 0 10 18 10 a;R -19 -10 -7 -19 -23 -7 1.5 t;R 17 -10 7 17 -23 7 1.5 t;R -19 -10 7 -19 -23 7 1.5 t;R 17 -10 -7 17 -23 -7 1.5 t
+furniture|ottoman|발받침의자|B 0 0 0 29 13 24 a;R -11 -6 -9 -11 -18 -9 1.4 t;R 11 -6 9 11 -18 9 1.4 t;R -11 -6 9 -11 -18 9 1.4 t;R 11 -6 -9 11 -18 -9 1.4 t
+furniture|folding_screen|병풍|B -19 0 1 17 43 2 t;B 0 0 -4 17 43 2 t;B 19 0 1 17 43 2 t;B -19 0 3 13 37 1 w;B 0 0 -2 13 37 1 w;B 19 0 3 13 37 1 w
+furniture|shoe_cabinet|신발장|B 0 0 -9 32 39 2 t;B -16 0 0 2 39 19 t;B 16 0 0 2 39 19 t;B 0 18 0 34 2 21 t;B 0 -18 0 34 2 21 t;B 0 0 10 30 34 2 t;R 10 -5 12 10 5 12 0.8 m
+furniture|wine_rack|와인보관대|B -18 0 0 3 37 19 t;B 18 0 0 3 37 19 t;B 0 -18 0 39 3 19 t;B 0 18 0 39 3 19 t;G -12 -12 1 3 3 12 12 2 2 19 t
+furniture|display_case|유리진열장|B 0 -18 0 34 5 25 t;B 0 2 0 32 35 23 v;B 0 20 0 35 3 26 t;B 0 -1 0 30 1 21 m;B 0 11 0 30 1 21 m
+furniture|folding_cot|야전침대|B 0 0 0 53 3 23 a;R -23 0 -10 -12 -20 -10 1 m;R 23 0 -10 12 -20 -10 1 m;R -23 0 10 -12 -20 10 1 m;R 23 0 10 12 -20 10 1 m;R -12 -20 -10 12 -20 -10 1 m
+furniture|vanity_table|화장대|B 0 -1 0 39 4 23 t;B 0 20 -9 25 31 3 t;E 0 20 -7 10 13 0.6 m;R -16 -3 -8 -16 -24 -8 1.5 t;R 16 -3 8 16 -24 8 1.5 t;R -16 -3 8 -16 -24 8 1.5 t;R 16 -3 -8 16 -24 -8 1.5 t
+furniture|baby_high_chair|아기식탁의자|B 0 1 0 21 3 19 t;B 0 12 -8 21 20 3 t;B 0 10 7 29 3 13 w;R -8 0 -7 -13 -27 -10 1.3 t;R 8 0 7 13 -27 10 1.3 t;R -8 0 7 -13 -27 10 1.3 t;R 8 0 -7 13 -27 -10 1.3 t
+furniture|music_stand|악보대|R 0 -24 0 0 9 0 1.3 m;B 0 18 0 35 23 2 d;B 0 6 2 35 2 5 d;R 0 -13 0 -15 -25 9 1 m;R 0 -13 0 15 -25 9 1 m;R 0 -13 0 0 -25 -14 1 m
+furniture|step_stool|디딤대|B 0 4 0 28 3 21 t;B 0 -8 12 28 3 11 t;R -12 3 -8 -12 -22 -8 1.4 t;R 12 3 -8 12 -22 -8 1.4 t;R -12 3 8 -12 -22 16 1.4 t;R 12 3 8 12 -22 16 1.4 t
+furniture|umbrella_stand|우산꽂이|O 0 18 0 12 1.3 m xz;C 0 -20 0 12 3 m;R -10 -18 0 -10 18 0 0.8 m;R 10 -18 0 10 18 0 0.8 m;R 0 -18 -10 0 18 -10 0.8 m;R 0 -18 10 0 18 10 0.8 m
+housecare|squeegee|유리닦이|B 0 15 0 35 4 4 m;B 0 12 0 35 2 2 d;R 0 13 0 0 -24 0 1.5 t
+housecare|feather_duster|먼지떨이|B 0 -17 0 4 20 4 t;E -5 10 0 6 17 4 w;E 0 13 0 6 20 5 w;E 5 10 0 6 17 4 w
+housecare|lint_roller|먼지제거롤러|R 0 -25 0 0 18 0 1.5 d;C 0 10 0 6 23 w;B 0 -18 0 5 14 5 a
+housecare|laundry_basket|빨래바구니|B 0 -15 0 29 3 23 w;B -15 -2 0 2 27 24 w;B 15 -2 0 2 27 24 w;B 0 -2 -12 30 27 2 w;B 0 -2 12 30 27 2 w;B 0 8 13 13 4 1 d
+housecare|clothes_drying_rack|빨래건조대|R -20 15 -11 -20 -23 11 1 m;R -20 15 11 -20 -23 -11 1 m;R 20 15 -11 20 -23 11 1 m;R 20 15 11 20 -23 -11 1 m;R -20 15 -11 20 15 -11 1 m;R -20 15 0 20 15 0 1 m;R -20 15 11 20 15 11 1 m
+housecare|bathtub_stop|욕조마개|C 0 0 0 12 5 d;O 0 5 0 4 1 m xy;R 0 7 0 17 18 0 0.6 m;O 20 20 0 3 0.7 m xy
+housecare|sink_trap|세면대배수트랩|R -11 25 0 -11 -8 0 3.5 w;R -11 -8 0 -6 -17 0 3.5 w;R -6 -17 0 7 -17 0 3.5 w;R 7 -17 0 12 -8 0 3.5 w;R 12 -8 0 12 8 0 3.5 w;R 12 8 0 25 8 0 3.5 w
+housecare|shower_caddy|욕실선반|O 0 24 0 6 1 m xy;R -9 20 0 -9 -18 0 0.8 m;R 9 20 0 9 -18 0 0.8 m;B 0 -16 5 25 2 13 m;B 0 3 5 25 2 13 m;B 0 -11 12 25 7 1 m
+housecare|soap_dish|비누받침|B 0 -3 0 27 5 17 w;B 0 0 0 23 1 13 v;R -8 1 -6 -8 1 6 0.7 m;R 0 1 -6 0 1 6 0.7 m;R 8 1 -6 8 1 6 0.7 m
+housecare|nail_clippers|손톱깎이|B 0 -3 0 9 3 35 m;B 0 2 0 9 2 35 m;R -3 4 -10 -3 9 10 1 m;B 0 10 8 8 2 15 m;B 0 1 18 9 5 2 m
+accessories|belt_buckle|허리띠버클|B -13 0 0 3 19 3 m;B 13 0 0 3 19 3 m;B 0 -9 0 29 3 3 m;B 0 9 0 29 3 3 m;R 0 0 -2 13 0 2 1 m;B -23 0 0 17 15 2 t
+accessories|suspender_clip|멜빵클립|B 0 0 0 17 21 3 m;B 0 2 3 15 14 2 m;O 0 17 0 7 1.2 m xy;B 0 30 0 13 16 2 d
+accessories|cufflink|커프스단추|E 0 8 0 10 4 7 g;R 0 4 0 0 -8 0 1.3 g;B 0 -10 0 15 3 4 g
+accessories|brooch|브로치|O 0 0 0 14 2 g xy;E 0 0 0 9 12 3 b;R -11 -7 -4 11 7 -4 0.7 m
+accessories|tie_clip|넥타이핀|B 0 0 0 39 3 5 g;B 0 0 -4 35 2 2 g;B -18 0 -2 3 3 6 g
+accessories|pocket_watch|회중시계|E 0 0 0 17 17 4 g;E 0 0 4 14 14 0.7 w;R 0 0 5 0 10 5 0.5 d;R 0 0 5 8 -3 5 0.5 d;O 0 22 0 5 1 g xy;C 0 18 0 3 4 g
+accessories|wristwatch|손목시계|B 0 0 0 18 19 5 m;B 0 0 3 15 16 1 d;R 0 0 4 0 6 4 0.5 w;R 0 0 4 5 -2 4 0.5 w;B 0 20 0 13 21 2 t;B 0 -20 0 13 21 2 t
+accessories|pocket_compass|휴대나침반|C 0 0 0 16 5 g;O 0 3 0 14 1 d xz;R -8 4 -8 8 4 8 1 r;O 0 0 -21 4 1 g xy
+accessories|wallet|지갑|B 0 0 0 32 19 6 t;B 0 1 4 28 15 1 t;B 11 1 5 8 5 2 t;E 12 1 6 1 1 0.5 g
+accessories|coin_purse|동전지갑|E 0 -5 0 15 13 5 t;R -13 7 0 13 7 0 1.2 g;E -2 11 0 2 2 2 g;E 2 11 0 2 2 2 g
+accessories|eyeglass_case|안경집|B 0 0 0 42 10 14 t;B 0 4 0 40 2 12 t;B 0 0 8 5 3 1 g
+accessories|thimble|골무|L 0 0 0 0,13/6,13/8,5/8,-12/7,-12/5,11/0,11 m;G -4 -7 8 3 4 4 4 1 1 0.5 d
+accessories|seam_ripper|실뜯개|B 0 -15 0 6 24 5 r;R 0 -3 0 0 13 0 1 m;R 0 13 0 -4 22 0 0.6 m;R 0 13 0 4 17 0 0.6 m;E 4 18 0 1 1 1 r
+accessories|needle_threader|실꿰기|E 0 -10 0 9 12 0.8 m;O 0 9 0 8 0.4 m xy
+accessories|spool|실패|C 0 0 0 7 27 t;C 0 15 0 11 3 t;C 0 -15 0 11 3 t;C 0 0 0 8 23 w
+accessories|pincushion|바늘방석|E 0 -7 0 15 8 13 r;R -8 -1 0 -14 17 0 0.4 m;R 0 0 0 1 23 0 0.4 m;R 8 -1 0 14 17 0 0.4 m;E -14 17 0 1 1 1 b;E 1 23 0 1 1 1 g;E 14 17 0 1 1 1 w
+accessories|embroidery_hoop|자수틀|O 0 0 0 19 1.2 t xy;O 0 0 0 17 0.8 t xy;B 0 21 0 11 4 4 m;R -7 21 0 7 21 0 0.7 m
+games|go_board|바둑판|B 0 -3 0 36 7 36 t;H -15 1 0 19 1 1.6666667 0 0.3 0.4 32 d;H 0 1 -15 1 19 0 1.6666667 32 0.4 0.3 d;E -6 2 3 1.4 0.8 1.4 d;E 3 2 -3 1.4 0.8 1.4 w
+games|backgammon_board|백개먼판|B 0 -3 0 43 5 31 t;B 0 0 0 2 2 29 t;E -15 1 -10 2.5 0.6 2.5 w;E -15 2 -10 2.5 0.6 2.5 w;E 15 1 10 2.5 0.6 2.5 d;R -20 1 -3 -4 1 -13 0.6 r;R -20 1 -3 -20 1 -13 0.6 r
+games|mancala_board|만칼라판|B 0 -3 0 47 7 19 t;E -19 1 0 3 0.5 6 d;E 19 1 0 3 0.5 6 d;G -12 1 -5 5 1 6 0 4 0.5 4 d;G -12 1 5 5 1 6 0 4 0.5 4 d
+games|mahjong_tile|마작패|B 0 0 0 18 27 9 w;B 0 0 -5 18 27 2 b;R -6 7 5 6 7 5 0.8 r;R 0 13 5 0 -8 5 0.8 r;R -6 -2 5 6 -2 5 0.8 r
+games|playing_card|트럼프카드|B 0 0 0 23 35 0.6 w;E -6 10 0.5 2 3 0.3 r;E 6 -10 0.5 2 3 0.3 r;E -2 3 0.5 4 4 0.3 r;E 2 3 0.5 4 4 0.3 r;E 0 -2 0.5 4 5 0.3 r
+games|dice_cup|주사위컵|L 0 0 0 0,-16/10,-16/13,18/12,18/9,-14/0,-14 t;O 0 18 0 12 0.7 g xz
+games|dice_tower|다이스타워|B 0 -19 0 28 3 31 t;B -9 1 -5 2 40 18 t;B 9 1 -5 2 40 18 t;B 0 1 -14 18 40 2 t;B 0 20 -5 18 2 18 t;B 0 -15 7 16 4 9 d;B 0 7 -7 17 2 13 t
+games|jigsaw_piece|직소퍼즐조각|B 0 0 0 25 25 3 b;E 0 15 0 5 5 1.5 b;E 15 0 0 5 5 1.5 b;E 0 -12 2 4 4 0.5 d;E -12 0 2 4 4 0.5 d
+games|tangram|칠교놀이|B 0 -3 0 37 3 37 t;R -17 0 -17 17 0 17 0.5 d;R -17 0 17 0 0 0 0.5 d;R 0 0 0 17 0 0 0.5 d;R 0 0 0 0 0 -17 0.5 d;R -8 0 -8 -8 0 8 0.5 d
+games|soma_cube|소마큐브|B 0 0 0 27 27 27 t;B -9 1 14 8 24 1 r;B 5 -9 14 17 8 1 b;B 5 9 14 17 8 1 g;B -9 14 0 8 1 25 r;B 5 14 5 17 1 8 g
+games|pentomino|펜토미노퍼즐|B 0 0 0 9 9 4 b;B -10 0 0 9 9 4 b;B 10 0 0 9 9 4 b;B 0 10 0 9 9 4 b;B 10 -10 0 9 9 4 b
+games|chinese_checkers_board|차이니스체커판|C 0 -2 0 22 4 t;G -12 1 0 5 1 6 0 2 0.6 2 d;G -9 1 6 4 1 6 0 2 0.6 2 d;G -9 1 -6 4 1 6 0 2 0.6 2 d;E 0 3 16 2 3 2 r;E 0 3 -16 2 3 2 b
+games|connect_four|사목게임판|B 0 0 0 35 29 5 b;G -12 -10 3 7 6 4 4 3 3 0.5 d;B -15 -17 0 6 5 17 b;B 15 -17 0 6 5 17 b;E -12 -9 4 2.5 2.5 0.5 r;E -6 -9 4 2.5 2.5 0.5 g
+games|tower_blocks|젠가블록탑|G -9 -22 0 3 6 9 8 8 3.5 25 t;G 0 -18 -9 1 6 0 8 25 3.5 8 t
+games|cup_and_ball|켄다마|R 0 -26 0 0 10 0 2 t;R -12 7 0 12 7 0 2 t;E -12 7 0 4 2 4 t;E 12 7 0 4 2 4 t;E 0 21 0 8 8 8 r;R 0 17 8 14 4 8 0.3 w;R 14 4 8 0 0 0 0.3 w
+games|diabolo|디아볼로|E -8 0 0 7 13 13 r;E 8 0 0 7 13 13 r;R -5 0 0 5 0 0 1.3 m;R -12 4 -13 12 4 13 0.4 w;R -12 4 -13 -20 23 -13 0.8 t;R 12 4 13 20 23 13 0.8 t
+games|jacobs_ladder|매직블록사다리|G 0 -24 0 1 6 0 9 15 7 4 t;R -5 -27 3 -5 25 3 0.4 r;R 5 -27 3 5 25 3 0.4 r
+games|marble_run|구슬미로|B 0 -16 0 37 3 29 t;R -13 -14 -9 -13 20 -9 1.2 t;R 13 -14 9 13 17 9 1.2 t;R -14 18 -9 14 12 -9 1 m;R 14 11 -9 -14 3 9 1 m;R -14 2 9 14 -8 9 1 m;E 0 16 -9 2 2 2 b
+games|pinball_machine|핀볼머신|B 0 -5 0 29 13 43 t;B 0 3 0 26 1 39 v;B 0 16 -19 29 25 4 b;E -5 5 -7 3 2 3 r;E 6 5 -4 3 2 3 g;R -8 5 13 -1 5 9 1 w;R 8 5 13 1 5 9 1 w
+games|foosball_table|테이블축구|B 0 -1 0 43 9 29 t;B 0 4 0 39 1 25 a;R -25 7 -8 25 7 -8 0.8 m;R -25 7 0 25 7 0 0.8 m;R -25 7 8 25 7 8 0.8 m;G -12 10 0 4 1 8 0 3 7 3 r;R -17 -5 -10 -17 -22 -10 1.5 t;R 17 -5 10 17 -22 10 1.5 t
+games|air_hockey_table|에어하키테이블|B 0 -2 0 47 9 29 b;B 0 4 0 43 1 25 w;O 0 5 0 7 0.5 r xz;E -13 6 0 4 1 4 r;E 13 6 0 4 1 4 b;E 0 6 0 2 0.5 2 d;R -19 -7 -10 -19 -24 -10 1.5 m;R 19 -7 10 19 -24 10 1.5 m
+games|billiard_table|당구대|B 0 -4 0 49 10 31 t;B 0 2 0 43 1 25 a;E -22 3 -13 2 0.5 2 d;E 22 3 13 2 0.5 2 d;E -6 4 0 1.4 1.4 1.4 w;E 6 4 0 1.4 1.4 1.4 r;R -20 -8 -11 -20 -25 -11 2 t;R 20 -8 11 20 -25 11 2 t
+sports|table_tennis_paddle|탁구라켓|E 0 10 0 12 15 1.8 r;B 0 -15 0 5 21 4 t;E 0 10 -2 12 15 0.5 d
+sports|squash_racket|스쿼시라켓|O 0 11 0 11 1 a xy;R -8 2 0 0 -14 0 1 a;R 8 2 0 0 -14 0 1 a;B 0 -22 0 4 17 4 d;G -6 7 0 5 1 3 0 0.3 17 0.3 w;G 0 5 0 1 5 0 3 17 0.3 0.3 w
+sports|cricket_bat|크리켓배트|B 0 -6 0 12 33 5 t;R 0 11 0 0 29 0 2 d;B 0 -23 0 10 2 4 t
+sports|hockey_stick|하키스틱|R 0 28 0 0 -18 0 1.3 t;R 0 -18 0 7 -24 0 2 t;B 13 -24 0 15 4 3 t
+sports|lacrosse_stick|라크로스스틱|R 0 -29 0 0 6 0 1.1 m;O 0 17 0 10 1 a xy;R -6 10 0 6 24 0 0.4 w;R 6 10 0 -6 24 0 0.4 w;R -9 17 0 9 17 0 0.4 w
+sports|rugby_ball|럭비공|E 0 0 0 23 12 12 t;R -7 11 0 7 11 0 0.6 w;G -6 11 0 5 1 3 0 0.6 0.6 6 w
+sports|sports_discus|원반|E 0 0 0 19 3 19 t;O 0 0 0 18 1.5 m xz;C 0 3 0 6 1 m
+sports|shot_put|포환|E 0 0 0 14 14 14 m;O 0 0 0 14 0.3 d xz
+sports|javelin|투창|R 0 -34 0 0 30 0 0.7 m;C 0 -3 0 1.1 13 r;L 0 0 0 0,38/1,28/0,28 m
+sports|vaulting_pole|장대높이뛰기장대|R 0 -38 0 0 38 0 0.8 w;C 0 0 0 1.1 15 d;C 0 -37 0 1.2 2 d
+vehicles|tricycle|세발자전거|O 14 -12 0 11 1.5 d xy;O -14 -14 -10 7 1.5 d xy;O -14 -14 10 7 1.5 d xy;R -14 -14 -10 -14 -14 10 1 m;R -14 -10 0 10 -10 0 1.5 r;R 10 -10 0 10 19 0 1.5 r;R 10 20 -7 10 20 7 1 d;B -8 2 0 12 3 11 d
+vehicles|tandem_bicycle|탠덤자전거|O -25 -12 0 11 1.5 d xy;O 25 -12 0 11 1.5 d xy;R -25 -12 0 -15 12 0 1 a;R -15 12 0 0 -12 0 1 a;R 0 -12 0 8 12 0 1 a;R -15 12 0 18 12 0 1 a;R 18 12 0 25 -12 0 1 a;R -25 -12 0 25 -12 0 1 a;B -15 16 0 10 3 5 d;B 5 16 0 10 3 5 d
+vehicles|recumbent_bicycle|리컴번트자전거|O -22 -13 0 9 1.5 d xy;O 22 -13 0 9 1.5 d xy;R -22 -13 0 22 -13 0 1.2 m;B -4 -6 0 19 3 9 d;B -12 4 0 4 22 9 d;R 22 -13 0 15 7 0 1 m;R 15 7 -6 15 7 6 1 d
+vehicles|snowmobile|스노모빌|B -5 -3 0 31 13 19 r;B -5 6 0 19 5 13 d;B -9 -15 0 29 9 21 d;R 19 -7 -8 19 -19 -8 1 m;R 19 -7 8 19 -19 8 1 m;B 21 -20 -8 23 2 4 m;B 21 -20 8 23 2 4 m;B 7 12 0 3 11 13 v

```
