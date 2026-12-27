# Full comparison

[Index](README.md) · [Previous](part-047.md) · [Next](part-049.md)

```diff
+            s.ell((sign*10,-24,3),(7,4,3),dark,angle=sign*.4)
+        s.ell((0,4,11),(7,4,2),_hex_rgb('#A28766'))
+        for j in range(5):s.rod([(-5+j*2,2,13),(0,8,13)],.3,light)
+        s.parts=_transform(s.parts,angle=-.35)
+    elif k in ('kangaroo','wallaby'):
+        if k=='kangaroo':
+            s.ell((0,0,0),(11,21,9),body,angle=-.4);s.rod([(5,15,0),(14,29,0)],4.5,body);_mammal_profile_face(s,(20,34,0),(8,6,5),body,light,4,5)
+            _variable_rod(s,[(-6,-16,0),(-23,-25,0),(-44,-23,0),(-53,-16,0)],[6,4,2,.1],body)
+            s.rod([(-6,-9,0),(-20,-27,2),(-6,-35,5),(9,-35,6)],3.5,body)
+            s.rod([(4,-12,-3),(19,-21,-3),(29,-30,-1),(42,-28,0)],3,body)
+            for sign in (-1,1):s.rod([(8,14,sign*3),(15,3,sign*5),(25,7,sign*6)],1.5,body)
+        else:
+            s.ell((0,-6,0),(18,23,12),body);s.rod([(2,11,0),(5,27,0)],4,body);s.face((9,8,6),(7,31,0),(6,3,3),light)
+            for sign in (-1,1):s.ell((7+sign*5,40,0),(2.5,8,2),body);s.ell((sign*12,-26,4),(11,4,5),dark)
+            s.ell((0,-2,10),(10,11,2),light);s.face((6,6,4),(0,2,11),(3,1.5,2),light)
+            for sign in (-1,1):s.ell((sign*3,9,11),(1.5,4,1.3),body);s.rod([(sign*13,7,3),(sign*11,-6,11)],1.7,body)
+            s.rod([(-8,-22,0),(-29,-29,0),(-40,-20,0)],4,body)
+    elif k=='lemur':
+        s.ell((0,-6,0),(12,19,8),body);s.face((9,9,6),(0,20,0),(4,3,3),light)
+        for sign in (-1,1):
+            s.ell((sign*5,21,5),(3.5,4,1),dark);s.eye_front(sign*5,22,6,1.3);s.ell((sign*9,27,0),(3,4,2),light)
+            s.rod([(sign*9,7,1),(sign*16,-6,4),(sign*8,-14,7)],1.7,body);s.ell((sign*10,-23,3),(8,4,5),light)
+        pts=[(-9,-21,-2),(-24,-17,-2),(-29,4,-2),(-21,27,-2),(-5,36,-2)];s.rod(pts,3.1,body)
+        for j in range(17):
+            t=j/16*4;q=min(3,int(t));a=t-q;p=np.array(pts[q])*(1-a)+np.array(pts[q+1])*a;s.ell(p,(3.4,1.5,3.4),light if j%2 else dark)
+    elif k in ('squirrel','red_panda'):
+        s.rod([(-32,-10,-4),(32,-4,-4)],3,wood)
+        if k=='squirrel':
+            s.ell((3,0,0),(11,19,8),body,angle=-.2);_mammal_profile_face(s,(11,19,0),(8,7,5),body,light,3,3)
+            tail=[(-4,-13,0),(-24,-4,0),(-31,18,0),(-20,33,0),(-5,24,0)];s.rod(tail,8,body)
+            for j in range(40):a=j*2.4;s.rod([(-23+math.cos(a)*8,5+j%5*4,4),(-27+math.cos(a)*8,9+j%5*4,7)],.5,light if j%4==0 else body)
+            s.ell((20,11,8),(4,5,3),wood)
+            s.rod([(9,7,2),(18,11,9)],1.5,body);s.ell((13,-14,3),(8,4,5),body)
+        else:
+            s.ell((-5,2,0),(23,12,11),body);s.face((11,9,7),(20,5,0),(6,3,4),light)
+            for sign in (-1,1):s.ell((20+sign*8,14,0),(3,4,2),light);s.rod([(sign*10,0,3),(sign*12,-17,6)],2.8,dark)
+            pts=[(-25,1,0),(-33,-9,0),(-29,-28,0),(-13,-37,0)];s.rod(pts,5,body)
+            for j in range(8):t=j/7*3;q=min(2,int(t));a=t-q;p=np.array(pts[q])*(1-a)+np.array(pts[q+1])*a;s.ell(p,(5.4,1.7,5.4),light if j%2 else body)
+    elif k in ('wolf','hyena'):
+        s.ell((-3,0,0),(24,13,10),body,angle=.12 if k=='hyena' else 0);s.ell((17,7,0),(12,16,9),body)
+        if k=='wolf':
+            s.rod([(18,12,0),(24,27,0)],6,body);s.ell((27,31,0),(9,9,6),body);s.ell((32,39,1),(5,10,4),light,angle=-.25);s.ell((33,47,3),(2,2,1.5),ink)
+            for x in (20,28):s.fin([(x,36,-1),(x-3,49,-1),(x+4,39,-1)],1.7,body)
+            s.eye_side(31,35,5,1.4)
+        else:_mammal_profile_face(s,(29,13,0),(12,9,7),body,light,4,7)
+        for x,z,h in ((-17,4,25),(-17,-4,23),(16,4,31),(16,-4,28)):
+            y=-h if k=='wolf' or x>0 else -h+8;s.rod([(x,-5,z),(x+2,y+6,z),(x+5,y,z+2)],2.2,body);s.ell((x+7,y,z+3),(5,2,3),dark)
+        _variable_rod(s,[(-25,0,0),(-36,-12,0),(-32,-23,0)],[4.5,5,.7],body)
+        if k=='hyena':
+            for j in range(35):a=j*2.4;s.ell((-23+j%12*4,math.sin(a)*8,8),(.9,1.2,.4),dark)
+            for j in range(8):s.cone((-14+j*3,13,0),1,3,dark,5)
+    elif k=='snow_leopard':
+        s.add(_transformed(box((48,10,25),2,3),(0,-21,-3)),_hex_rgb('#526F7C'))
+        s.ell((-6,-3,0),(24,12,10),body);s.face((11,9,8),(22,5,0),(7,4,4),light)
+        for sign in (-1,1):s.ell((sign*13,-14,9),(9,4,5),light)
+        pts=[(-29,-1,0),(-38,-16,0),(-26,-29,4),(-5,-30,7),(10,-23,8)];s.rod(pts,4.5,body)
+        for j in range(44):
+            a=j*2.399;x=-25+j%12*3.5;y=-7+j//12*5;_growth_ring(s,(x,y,8.7),1.4,1.1,dark,.35)
+        for j in range(12):s.ell((-35+j*3,-27,5),(1,2,1.5),dark)
+    elif k=='polar_bear':
+        s.ell((-8,-7,0),(19,27,13),body,angle=-.4);s.rod([(5,10,0),(18,22,0)],7,body);_mammal_profile_face(s,(26,25,0),(12,9,8),body,light,2.5,7)
+        s.ell((-3,-9,11),(10,21,2),light,angle=-.4)
+        for p,q in [((1,8,5),(33,-2,10)),((-15,-9,3),(-35,-20,8))]:s.rod([p,q],5.5,body);s.ell(q,(8,5,5),dark)
+        s.ell((-6,-28,3),(9,5,7),body)
+    elif k=='skunk':
+        s.ell((0,-7,0),(22,12,10),body);_mammal_profile_face(s,(23,-3,0),(9,7,6),body,light,2,4)
+        pts=[(-21,-7,0),(-28,5,0),(-22,28,0),(-1,35,0),(17,24,0)];s.rod(pts,7,body)
+        for sign in (-1,1):s.rod([(-24,0,sign*4),(-20,26,sign*5),(-2,34,sign*5),(14,25,sign*4)],1.7,light);s.rod([(-16,0,sign*5),(3,3,sign*7),(17,0,sign*4)],1.5,light)
+        for x in (-13,13):s.rod([(x,-13,2),(x,-24,5)],2,body)
+    elif k in ('numbat','agouti','paca','desman','muskrat'):
+        if k=='agouti':
+            s.ell((-5,3,0),(19,15,10),body,angle=-.15);_mammal_profile_face(s,(20,7,0),(9,7,6),body,light,3,4)
+            for p,q in [((-17,-6,0),(-24,-28,3)),((-6,-8,0),(1,-20,3)),((13,-1,0),(25,-19,3)),((13,2,-4),(18,17,-3))]:s.rod([p,q],1.7,dark)
+        elif k=='paca':
+            s.ell((-3,0,0),(26,17,13),body);_mammal_profile_face(s,(25,5,0),(12,10,8),body,light,2,5)
+            for x in (-17,15):s.rod([(x,-10,0),(x+2,-22,3)],2.3,dark)
+            for row in range(5):
+                for j in range(10):s.ell((-23+j*4.5,-9+row*4,11.8),(1.3,.9,.5),light)
+        else:
+            rx=23 if k=='muskrat' else 20;s.ell((-4,0,0),(rx,11,9),body);_mammal_profile_face(s,(19,6,0),(8,6,5),body,light,2,4 if k=='muskrat' else 8)
+            for x in (-16,10):
+                for sign in (-1,1):s.rod([(x,-5,sign*4),(x+3,-17,sign*7)],1.5,dark)
+            if k=='numbat':
+                for j in range(7):s.rod([(-22+j*4,-5,8),(-21+j*4,7,7)],1.0,light)
+                s.rod([(-23,0,0),(-35,10,0),(-42,7,0)],3.5,body)
+            elif k=='desman':
+                s.rod([(28,5,4),(37,2,5),(42,-5,6)],1.1,light);s.rod([(-24,0,0),(-42,-6,0)],1.1,dark)
+                for sign in (-1,1):s.fin([(-13,-10,sign*6),(-22,-20,sign*8),(-10,-21,sign*8)],1,dark)
+            else:
+                s.fin([(-24,-4,0),(-39,-16,0),(-46,-29,0),(-40,-24,0),(-23,-8,0)],1.7,dark)
+                for j in range(6):s.rod([(30,1,8),(38+j*2,18-j,8)],.35,_hex_rgb('#7F983F'))
+    elif k=='echidna':
+        s.ell((-3,-4,0),(23,18,15),body);s.ell((22,-4,0),(7,6,5),body);s.rod([(26,-4,2),(43,-10,3)],1.8,light)
+        for j in range(100):
+            a=j*2.399;phi=math.acos((j+.5)/100);n=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
+            base=np.array([-3,-4,0])+n*np.array([22,17,14]);s.rod([base,base+n*(9+j%3)],.55,light if j%4 else dark)
+        for x in (-15,13):s.ell((x,-19,5),(7,3,5),dark)
+        s.eye_side(26,-1,4,1.1)
+    elif k in ('jerboa','springhare','gerbil'):
+        s.ell((0,-3,0),(9 if k=='jerboa' else 14,15 if k=='jerboa' else 21,8),body);s.face((7,7,5),(3,19,0),(4,2,3),light)
+        for sign in (-1,1):
+            s.ell((3+sign*4,29,0),(2,9 if k!='gerbil' else 5,2),body)
+            s.rod([(sign*6,5,1),(sign*11,-2,5),(sign*5,0,8)],1,body)
+            if k=='jerboa':
+                s.rod([(sign*5,-12,0),(sign*15,-25,0),(sign*11,-41,1)],1.2,body);s.ell((sign*14,-42,2),(7,1.8,3),light)
+            else:s.ell((sign*10,-21,1),(10,4,5),light)
+        pts=[(-6,-13,0),(-24,-24,0),(-34,-7,0),(-26,8,0)] if k!='springhare' else [(-10,-20,0),(-34,-28,0),(-46,-20,0)]
+        s.rod(pts,1.1 if k!='springhare' else 2.3,body);s.ell(pts[-1],(3.5,4,3),dark)
+    elif k in ('microbat','flying_fox','colugo','flying_squirrel'):
+        if k=='microbat':
+            s.rod([(-20,29,-3),(20,29,-3)],2,wood);s.ell((0,2,0),(10,20,7),body);s.face((8,7,5),(0,-17,0),(4,2,3),light)
+            for sign in (-1,1):
+                s.fin([(sign*4,19,1),(sign*15,10,1),(sign*12,-19,0),(sign*3,-8,2)],1.2,dark)
+                s.rod([(sign*5,20,0),(sign*5,29,0)],1,body);s.ell((sign*6,-24,0),(3,8,2),body)
+            s.ell((0,-15,6),(3,3,1),light);s.ell((0,-15,7),(1.5,1.5,.5),ink)
+        elif k=='flying_fox':
+            s.ell((0,0,0),(6,16,5),body);_mammal_profile_face(s,(0,18,0),(7,7,5),body,light,3,4)
+            for sign in (-1,1):
+                joints=[(sign*4,8,0),(sign*21,24,0),(sign*45,13,0),(sign*28,-2,0),(sign*18,-20,0),(sign*5,-13,0)]
+                s.fin(joints,1,dark)
+                for q in joints[2:5]:s.rod([joints[0],joints[1],q],.65,light)
+        else:
+            s.ell((0,0,0),(8,17,5),body);s.face((9,7,5),(0,22,0),(4,2,3),light)
+            for sign in (-1,1):
+                s.fin([(sign*6,14,0),(sign*28,29,0),(sign*22,-24,0),(sign*3,-18,0)],1,body if k=='colugo' else light)
+                s.rod([(sign*5,13,1),(sign*27,29,2)],1.3,body);s.rod([(sign*5,-13,1),(sign*22,-24,2)],1.3,body)
+                s.eye_front(sign*4,24,4,2)
+            if k=='colugo':s.fin([(-20,-22,0),(0,-38,0),(20,-22,0)],1,body)
+            else:s.rod([(0,-16,0),(8,-34,0),(23,-39,0)],5,body)
+    elif k=='mountain_beaver':
+        s.ell((0,-7,0),(22,23,15),body);s.face((14,11,9),(7,15,0),(8,4,5),light)
+        for sign in (-1,1):s.ell((7+sign*11,24,0),(2,2,2),body);s.rod([(sign*15,0,4),(sign*11,9,13)],2.5,body);s.ell((sign*14,-25,5),(7,3,5),dark)
+        s.rod([(-18,-5,10),(18,10,11)],2,wood)
+        for j in range(5):s.rod([(-12+j*6,2+j,11),(-18+j*8,-9,13)],.6,wood)
+    return s
+
+BIRD_REVIEW6={
+ 'owl':'large eagle-owl head study with angular facial discs, strong brow, orange iris, black pupils, tall ear tufts and dense streaked chest; no toy side wings',
+ 'puffin':'cliff-perched side puffin with tall multicolour triangular bill, small dark eye, white cheek, black folded primaries and orange webbed feet',
+ 'cassowary':'running whole-body side cassowary with heavy black feather mantle, long blue neck, red wattles, brown casque and powerful clawed legs',
+ 'rooster':'crowing side rooster with raised red comb and wattles, arched golden neck, copper folded wings and long green sickle tail feathers',
+ 'eagle':'diagonal stooping eagle with swept-back asymmetric wings, lowered hooked head and forward-reaching yellow talons',
+ 'vulture':'landing vulture with high raised primary fans, long bare neck, small red head, white neck ruff and both feet reaching forward',
+}
+def _natural_eye(s,x,y,z,r,iris):
+    s.ell((x,y,z),(r*1.3,r*1.1,r*.45),_hex_rgb('#1A2935'))
+    s.ell((x,y,z+r*.3),(r,r,r*.35),iris)
+    s.ell((x,y,z+r*.55),(r*.5,r*.7,r*.2),_hex_rgb('#101B28'))
+    s.ell((x-r*.2,y+r*.28,z+r*.72),(r*.17,r*.17,r*.1),_hex_rgb('#E4DCB2'))
+
+def bird_review6(spec,color):
+    k=spec.key;s=Sculpture(color);ink=_hex_rgb('#1C2D39');gold=_hex_rgb('#C49B35');cream=_hex_rgb('#D2BC7B')
+    if k=='owl':
+        brown=_hex_rgb('#86552E');tan=_hex_rgb('#C19653');s.ell((0,-14,-3),(20,17,11),brown)
+        s.ell((0,10,0),(25,22,12),brown)
+        for sign in (-1,1):
+            s.ell((sign*11,12,10),(11,12,3),tan,angle=sign*.15)
+            for j in range(13):
+                a=j*math.tau/13;s.rod([(sign*11+math.cos(a)*10,12+math.sin(a)*11,12),(sign*11+math.cos(a)*13,12+math.sin(a)*14,10)],.55,brown)
+            _natural_eye(s,sign*11,15,14,3.2,_hex_rgb('#D99023'))
+            s.rod([(sign*3,22,14),(sign*13,24,13),(sign*23,19,10)],2,brown)
+            s.fin([(sign*14,25,0),(sign*22,44,0),(sign*24,22,0)],2.5,brown)
+            s.rod([(sign*16,26,2),(sign*21,38,2)],.7,tan)
+        _bird_bill(s,(0,9,13),(0,-1,20),3,ink)
+        for j in range(24):
+            x=(j%8-3.5)*4.6;y=-25+j//8*7;s.rod([(x,y+2,9),(x+1,y-3,10)],.8,tan)
+    elif k=='puffin':
+        s.add(_transformed(box((43,8,23),1.2,3),(0,-29,-4)),_hex_rgb('#546E78'))
+        s.ell((-5,-5,0),(13,22,9),ink,angle=.12);s.ell((4,-6,7),(9,17,3),_hex_rgb('#C7CCB2'))
+        s.ell((7,19,0),(13,11,8),ink);s.ell((11,20,6),(9,8,2.5),_hex_rgb('#CACAAE'))
+        _natural_eye(s,13,23,8,1.25,_hex_rgb('#8A7343'))
+        s.fin([(17,25,4),(37,17,3),(18,9,4)],3.0,_hex_rgb('#D98332'))
+        s.fin([(18,25,7),(25,22,7),(22,12,7),(18,10,7)],.7,_hex_rgb('#3D76A1'))
+        s.rod([(18,11,7),(35,17,6)],.7,_hex_rgb('#BD3F36'))
+        s.fin([(-14,9,4),(-20,-12,4),(-8,-27,2),(-3,-6,5)],1.7,ink)
+        for x in (-9,7):
+            s.rod([(x,-21,0),(x+3,-29,2)],1.3,_hex_rgb('#C96A2D'))
+            s.fin([(x-4,-28,2),(x+10,-29,10),(x+8,-31,1)],1,_hex_rgb('#D47B2D'))
+    elif k=='cassowary':
+        black=_hex_rgb('#213B42');blue=_hex_rgb('#1D789F');red=_hex_rgb('#BF3D45')
+        s.ell((-8,-2,0),(24,24,15),black,angle=.1)
+        for j in range(65):
+            a=j*2.399;x=-10+math.cos(a)*21;y=-2+math.sin(a)*20;s.rod([(x,y,10),(x-2,y-11,12)],.55,_hex_rgb('#355358') if j%3 else black)
+        s.rod([(6,15,0),(11,31,0),(21,40,0)],4.0,blue);s.ell((24,42,0),(8,6,5),blue)
+        s.fin([(18,45,0),(20,60,0),(28,55,0),(31,44,0)],3,_hex_rgb('#8A6939'))
+        _bird_bill(s,(29,42,2),(39,39,2),1.8,_hex_rgb('#8C854D'));_natural_eye(s,28,45,4.7,1,_hex_rgb('#C7A04F'))
+        for sign in (-1,1):s.rod([(14,30,sign*3),(13,17,sign*4)],1.8,red)
+        _bird_foot(s,(-16,-18,1),(-17,-35,1),(-4,-47,2),_hex_rgb('#8A8D6A'))
+        _bird_foot(s,(4,-18,-3),(18,-26,-3),(25,-40,-2),_hex_rgb('#8A8D6A'))
+        s.rod([(-5,-48,7),(2,-49,11)],.9,ink)
+    elif k=='rooster':
+        copper=_hex_rgb('#A35D29');green=_hex_rgb('#226A68');red=_hex_rgb('#BE3540');neck=_hex_rgb('#D0A33C')
+        s.ell((-3,-2,0),(19,17,11),copper);s.rod([(11,9,0),(17,27,0)],5,neck);s.ell((20,31,0),(7,7,5),neck)
+        _bird_bill(s,(25,32,2),(35,30,2),1.7,gold);_natural_eye(s,24,34,4.6,1.1,_hex_rgb('#D2AC46'))
+        for j in range(6):s.ell((14+j*2.6,38+j%2*2,0),(2.2,4.6,2),red)
+        s.ell((24,21,3),(3,7,2),red);s.ell((19,21,4),(3,6,2),red)
+        s.fin([(-12,8,7),(-18,-6,8),(2,-17,6),(9,-1,8)],2,copper)
+        for j in range(9):s.rod([(-14+j*2,5,9),(-7+j*2,-10,9)],.45,neck)
+        for j in range(7):
+            pts=[(-18,-2,0),(-29,16+j,0),(-39-j*2,23-j*1.4,0),(-42-j,5-j*3,0)]
+            s.rod(pts,1.7,green if j%2 else _hex_rgb('#274A62'))
+        for x in (-7,7):_bird_foot(s,(x,-14,0),(x,-28,0),(x+7,-33,2),gold)
+        for j in range(10):s.rod([(11+j*.6,23-j*1.5,3),(2+j*.7,2,9)],.45,neck)
+    elif k=='eagle':
+        body=_hex_rgb('#754D32');dark=_hex_rgb('#2B3B49');s.ell((1,0,0),(7,19,6),body,angle=.55)
+        # Swept upper wing and compact opposite wing create an asymmetric stoop.
+        _feather_wing(s,(-4,8,0),(-20,30,0),(-38,36,0),10,body,11,dark)
+        _feather_wing(s,(6,1,0),(22,13,0),(31,26,0),8,body,9,dark)
+        s.ell((13,-12,1),(7,8,5),body);_bird_bill(s,(17,-14,4),(27,-20,3),2,gold);s.rod([(26,-20,3),(24,-24,3)],.9,gold)
+        _natural_eye(s,17,-10,5,1.1,gold)
+        s.fin([(-8,12,0),(-25,28,0),(-17,31,0),(-3,16,0)],1.1,dark)
+        for sign in (-1,1):_bird_foot(s,(5+sign*3,-9,1),(18+sign*5,-23,4),(25+sign*5,-28,8),gold)
+        s.parts=_transform(s.parts,angle=-.28)
+    elif k=='vulture':
+        body=_hex_rgb('#51473A');feather=_hex_rgb('#A9935B');skin=_hex_rgb('#A14D3D');s.ell((0,-4,0),(11,20,8),body)
+        for sign in (-1,1):
+            _feather_wing(s,(sign*6,8,0),(sign*22,29,0),(sign*36,45,0),13,feather,10,body)
+            _bird_foot(s,(sign*5,-15,1),(sign*10,-22,4),(sign*16,-18,10),gold)
+        s.rod([(1,12,0),(9,29,0),(20,31,0),(24,22,0)],2.7,skin)
+        s.ell((24,20,0),(5,6,4),skin);_bird_bill(s,(27,19,3),(32,12,3),2.1,ink)
+        _natural_eye(s,26,23,3.4,1.0,gold)
+        for j in range(12):a=j*math.tau/12;s.ell((1+math.cos(a)*7,13+math.sin(a)*4,3),(2.2,2,.9),cream)
+        s.fin([(-5,-17,0),(-12,-30,0),(13,-29,0),(5,-17,0)],1.2,body)
+    return s
+
+
+FISH_LAST14={
+ 'whale_shark':'front-oblique broad flattened filter-feeding head, enormous transverse mouth, white spot grid and paired pectorals',
+ 'zebra_shark':'resting side shark with low ridged back, very long curled tail, short blunt snout and dark spots',
+ 'guitar_fish':'dorsal guitar-shaped animal with broad triangular pectoral head merging into a long narrow shark tail',
+ 'electric_ray':'rounded broad electric ray disc, short thick tail and two dorsal fins with lateral eyes and spiracles',
+ 'skate':'angular diamond skate with pointed snout, undulating wing lobes and slender thorned tail',
+ 'gar':'long armoured side body, very long toothed jaws, rhomboid ganoid scales and far posterior dorsal fin',
+ 'arapaima':'rising vertical arapaima with broad armoured skull, large scales and red caudal half',
+ 'arowana':'leaping curved body, upturned trapdoor mouth, paired chin barbels and extended posterior fin ribbon',
+ 'archerfish':'head-up hunting fish with contrasting flank bars and thin aimed water jet',
+ 'frogfish':'front squat anglerfish with enormous mouth, warty skin, walking pectoral elbows and recurved lure',
+ 'boxfish':'sharp yellow hexagonal box carapace with black spots, tiny protruding mouth and separate small fins',
+ 'razorfish':'head-down narrow blade body with sharp dorsal keel, extended tubular snout and small up-facing tail',
+ 'snipefish':'deep compressed round trunk with long thin tubular snout, projecting dorsal spine and fan fins',
+ 'garden_eel':'three differently curved half-emerged eels rising from individual burrows with real white-black spot pattern',
+}
+_FISH_LAST_ART={
+ 'whale_shark':('246E8B','C2CBA7','194658'),'zebra_shark':('A49454','D8BD76','534C34'),
+ 'guitar_fish':('8D8B46','CFBC78','476955'),'electric_ray':('5F6D92','B9B995','344D6D'),
+ 'skate':('8C674B','C5A471','493E3C'),'gar':('657F42','C6B675','3F5542'),
+ 'arapaima':('487C63','B45037','BAAA60'),'arowana':('B99845','DBBB66','506C73'),
+ 'archerfish':('8AB3A0','3C5966','D2B75A'),'frogfish':('CE8D35','E2B45A','725C3B'),
+ 'boxfish':('D6B72B','EDCD59','253F4D'),'razorfish':('4B8CA4','BCD0BA','2E526B'),
+ 'snipefish':('B55D4D','E4AF6D','565F84'),'garden_eel':('A0BDB0','2F4E58','D5B96E')}
+for _k,_p in _FISH_LAST_ART.items():COLORS[_k]='#'+_p[0]
+
+def fish_last14(spec,color):
+    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _FISH_LAST_ART[k]));ink=_hex_rgb('#1B2D3B')
+    if k=='whale_shark':
+        s.ell((0,-9,-6),(17,25,12),body);s.ell((0,18,0),(26,15,13),body)
+        s.rod([(-21,13,11),(0,10,15),(21,13,11)],2,ink);s.rod([(-21,10,11),(0,7,14),(21,10,11)],1.1,light)
+        for sign in (-1,1):
+            _natural_eye(s,sign*22,23,6,1.3,light);s.fin([(sign*12,-2,-2),(sign*36,-18,-1),(sign*18,-20,0)],1.5,body)
+            for j in range(4):s.rod([(sign*(17+j*.7),8-j*3,5),(sign*20,1-j*3,2)],.65,dark)
+        for row in range(6):
+            for j in range(9):s.ell(((j-4)*4.5,-4+row*5.5,11+math.sin(row)*1),(.7,.7,.5),light)
+        s.fin([(-3,-30,-4),(-18,-43,-4),(-3,-37,-3),(14,-39,-4),(4,-29,-4)],1.2,body)
+    elif k=='zebra_shark':
+        s.ell((-5,0,0),(22,8,7),body);s.ell((19,1,0),(10,6,6),body);s.eye_side(23,4,5,1.2)
+        _variable_rod(s,[(-26,0,0),(-41,3,0),(-43,21,0),(-26,31,0)],[5,3.5,1.8,.1],body)
+        for x in (-5,11):s.fin([(x,6,0),(x-9,16,0),(x+4,7,0)],.8,dark)
+        for sign in (-1,1):s.fin([(12,-3,sign*4),(20,-17,sign*7),(3,-10,sign*5)],1.1,body)
+        for j in range(50):
+            a=j*2.399;s.ell((-25+j%14*3.4,math.sin(a)*6,5.8),(.65,.8,.4),dark)
+    elif k in ('guitar_fish','electric_ray','skate'):
+        if k=='guitar_fish':
+            s.fin([(0,32,0),(-23,6,0),(-14,-9,0),(0,-17,0),(14,-9,0),(23,6,0)],3.5,body)
+            _variable_rod(s,[(0,-10,0),(0,-30,0),(8,-48,0)],[7,4,.4],body)
+            s.fin([(-2,-24,0),(-10,-18,0),(-1,-33,0)],1,dark)
+        elif k=='electric_ray':
+            s.ell((0,6,0),(27,26,4.5),body);_variable_rod(s,[(0,-13,0),(0,-30,0),(9,-40,0)],[6,4,.2],body)
+            for j in range(2):s.fin([(0,-20-j*9,0),(-8,-15-j*9,0),(0,-29-j*9,0)],.9,dark)
+            for j in range(26):a=j*2.399;rr=math.sqrt((j+.5)/26);s.ell((math.cos(a)*23*rr,6+math.sin(a)*21*rr,4.5),(1.5,1.5,.4),light)
+        else:
+            for sign in (-1,1):
+                s.fin([(0,31,0),(sign*31,4,0),(sign*19,-13,0),(0,-20,0)],2.0,body)
+                s.rod([(sign*31,4,1),(sign*22,-4,2),(sign*19,-13,1)],.8,light)
+            s.rod([(0,-16,0),(3,-39,0),(12,-45,0)],1.0,dark)
+            for j in range(14):s.cone((0,-5-j*2.2,3),.5,2,light,5)
+        for sign in (-1,1):
+            _natural_eye(s,sign*7,18,4,1.2,light);s.ell((sign*8,13,4.5),(2.2,1.2,.5),ink)
+    elif k=='gar':
+        _side_fish(s,35,5.5,4,body,light,dark,tail=10)
+        _bird_bill(s,(29,3,3),(54,2,3),2.2,body);s.rod([(29,0,5),(54,1,5)],.45,ink)
+        for j in range(14):s.cone((31+j*1.5,1,5),.3,1.8,light,5)
+        for row in range(4):
+            for j in range(20):
+                x=-31+j*3;y=-4+row*2.5;s.fin([(x,y,4),(x+1.5,y+1,4),(x+3,y,4),(x+1.5,y-1,4)],.18,dark if row%2 else light)
+        s.fin([(-20,4,0),(-28,15,0),(-14,7,0)],.8,body)
+    elif k=='arapaima':
+        s.ell((0,0,0),(12,28,8),body);s.ell((0,28,0),(12,13,8),body)
+        s.ell((0,36,6),(8,3,3),dark)
+        for sign in (-1,1):_natural_eye(s,sign*7,33,6,1.4,dark);s.fin([(sign*10,10,0),(sign*23,1,0),(sign*9,-4,0)],1.2,body)
+        for row in range(10):
+            for j in range(7):
+                x=(j-3)*2.9;y=-22+row*4.5;s.ell((x,y,7.6),(.9,1.3,.35),light if row>4 else dark)
+        _fan_fin(s,(0,-25,0),18,-2.8,-.4,light,.75)
+    elif k=='arowana':
+        _variable_rod(s,[(-27,-17,0),(-13,-12,0),(1,0,0),(13,18,0),(22,27,0)],[2,5,7,7,6],body)
+        s.ell((26,29,0),(9,7,5),body);s.fin([(24,28,5),(35,35,4),(36,27,4)],2,light);s.ell((32,29,6),(4,2,1),ink)
+        _natural_eye(s,28,33,4,1.4,dark)
+        for sign in (-1,1):s.rod([(35,30,4),(41,36+sign*2,5)],.45,light)
+        for j in range(12):s.fin([(-24+j*2,-14+j*.5,0),(-29+j*2,-25+j*.5,0),(-21+j*2,-14+j*.5,0)],.65,dark)
+        for j in range(25):s.ell((-20+j%9*4,-11+j//9*4,5),(.9,1.2,.35),light)
+    elif k=='archerfish':
+        s.ell((0,0,0),(12,21,6),body,angle=-.30);s.ell((7,20,0),(9,9,6),body)
+        s.ell((12,27,5),(3,2,2),ink);_natural_eye(s,10,23,5,1.4,dark)
+        s.rod([(13,28,5),(19,41,5),(26,53,5)],.55,_hex_rgb('#4E9DB8'))
+        for j in range(5):s.ell((27+j*1.6,55+j*1.4,5),(.6,.7,.6),_hex_rgb('#8BC5C9'))
+        for j in range(5):s.rod([(-9+j*.8,-13+j*8,5),(9+j*.3,-16+j*8,5)],1.2,light)
+        s.fin([(-3,-18,0),(-17,-29,0),(7,-31,0),(3,-18,0)],1,light)
+    elif k=='frogfish':
+        s.ell((0,-1,0),(23,22,15),body);s.ell((0,8,12),(15,10,3),ink);s.ell((0,4,15),(10,5,1.5),dark)
+        s.rod([(-15,8,13),(0,16,14),(15,8,13)],2.3,light)
+        for sign in (-1,1):
+            _natural_eye(s,sign*16,20,8,1.5,dark);s.rod([(sign*17,-4,0),(sign*28,-18,3),(sign*22,-26,6)],3,body)
+            s.fin([(sign*22,-24,6),(sign*32,-27,8),(sign*20,-29,8)],1.5,light)
+        s.rod([(0,20,0),(-5,37,0),(8,43,0),(17,36,0)],1.0,body);s.ell((17,34,0),(3,4,2),light)
+        for j in range(55):a=j*2.399;s.ell((math.cos(a)*20,math.sin(a)*18,9+math.sin(j)*3),(1.5,1.7,1.2),light if j%4==0 else body)
+    elif k=='boxfish':
+        pts=[(-15,-18,-9),(15,-18,-9),(-15,18,-9),(15,18,-9),(-15,-18,9),(15,-18,9),(-15,18,9),(15,18,9)]
+        s.add(_mineral_hull(pts),body);s.ell((0,21,6),(3,3,3),light);s.ell((0,23,8),(1.5,1.5,.8),ink)
+        for sign in (-1,1):_natural_eye(s,sign*12,16,8,1.4,dark);_fan_fin(s,(sign*15,1,0),9,-1,1,light,.8)
+        for j in range(28):x=(j%7-3)*4;y=-14+j//7*8;s.ell((x,y,9.2),(.9,.9,.35),dark)
+        s.rod([(0,-18,0),(0,-25,0)],2,body);_fan_fin(s,(0,-25,0),10,-2.8,-.4,light,.6)
+    elif k=='razorfish':
+        s.fin([(-3,33,0),(8,26,0),(4,-12,0),(0,-34,0),(-5,-14,0)],3,body)
+        s.rod([(0,-20,1),(0,-40,1)],1.1,light);_natural_eye(s,1,-15,3,1.0,dark)
+        s.rod([(-3,29,2),(-5,-10,2),(0,-33,2)],.7,dark)
+        _fan_fin(s,(2,30,0),10,.2,2.8,light,.6)
+    elif k=='snipefish':
+        s.ell((-7,-2,0),(15,18,5),body);s.rod([(2,7,1),(28,18,1)],1.6,light);s.ell((29,18,2),(2.5,2,1.5),body)
+        _natural_eye(s,2,12,4,1.6,dark);s.rod([(-7,15,0),(-16,38,0)],1.0,dark)
+        _fan_fin(s,(-18,-12,0),12,2,4,light,.8);_fan_fin(s,(-4,-17,0),10,-2.9,-.2,light,.65)
+    elif k=='garden_eel':
+        s.ell((0,-28,-2),(29,3,15),dark)
+        for x,h,dir in ((-19,42,-1),(0,57,1),(18,37,1)):
+            pts=[(x,-26,0),(x,-12,0),(x+dir*3,h-30,0),(x+dir*9,h-24,0)]
+            _variable_rod(s,pts,[2.4,2.4,2.2,2.1],body)
+            p=pts[-1];s.ell(p,(3,3,2.5),body);_natural_eye(s,p[0]+dir*1.4,p[1]+1,2,0.7,light)
+            for j in range(9):s.ell((x+dir*math.sin(j*.7)*2,-23+j*(h-3)/10,2),(.7,1,.4),light)
+            _growth_ring(s,(x,-26,1),4,2,ink,.6)
+    return s
+
+
+MAMMAL_REVIEW5={
+ 'colugo':'banked side glide with oblique continuous patagium stretching to tail, asymmetric limb perspective and side head; no frontal square wings',
+ 'flying_squirrel':'downward three-quarter glide with unevenly extended forelimbs, curved scalloped side membranes and large flattened fan tail',
+ 'jerboa':'side airborne leap with small body, unequal flexed and extended giant hindlegs, long ears and a long trailing brush-tipped tail',
+ 'springhare':'side crouched haunches and profile rabbitlike ears, giant folded thigh and broad feet, a forepaw on a rock and long black-tipped tail',
+ 'gerbil':'close food-holding head and shoulders with rounded short ears, black eyes, large cheek pads, whiskers and a seed between both paws',
+}
+def mammal_review5(spec,color):
+    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _MAMMAL_V4_ART[k]));ink=_hex_rgb('#1B2C37')
+    if k=='colugo':
+        s.ell((0,0,0),(9,22,5),body,angle=-.55)
+        _mammal_profile_face(s,(15,24,0),(10,7,6),body,light,2.5,4)
+        s.fin([(-7,11,-1),(-35,26,-4),(-25,-25,-4),(-6,-22,-1),(10,-35,-1),(20,-14,-2),(23,21,-1),(8,9,-1)],1.2,body)
+        s.rod([(-5,11,1),(-35,26,-2)],1.4,dark);s.rod([(7,9,1),(23,21,1)],1.5,dark)
+        s.rod([(-6,-13,0),(-25,-25,-2)],1.5,dark);s.rod([(5,-15,0),(20,-14,1)],1.5,dark)
+        s.rod([(-1,-20,0),(10,-35,0)],1.4,dark)
+        for j in range(18):
+            a=j*2.4;s.ell((-8+math.cos(a)*16,math.sin(a)*18,-1),(.9,.8,.35),light)
+        s.parts=_transform(s.parts,angle=.55,axis='y')
+    elif k=='flying_squirrel':
+        s.ell((0,0,0),(9,19,6),body,angle=.50);s.ell((-12,19,0),(12,9,7),body)
+        for x in (-18,-7):_natural_eye(s,x,22,6,1.8,ink)
+        s.ell((-16,15,6),(6,3,3),light);s.ell((-20,16,8),(1.6,1.2,1),ink)
+        s.fin([(-6,11,-1),(-33,10,-2),(-26,-21,-2),(-4,-17,-1)],1.0,light)
+        s.fin([(7,8,-1),(21,30,-2),(26,-14,-2),(6,-21,-1)],1.0,light)
+        for p,q in [((-6,8,0),(-33,10,1)),((6,8,0),(21,30,1)),((-4,-14,0),(-26,-21,1)),((6,-14,0),(26,-14,1))]:s.rod([p,q],1.4,body)
+        s.rod([(2,-15,0),(10,-32,0),(31,-37,0)],4.5,body)
+        for j in range(11):s.rod([(10,-31,1),(25+j,-44+j*.8,1)],.7,light if j%3==0 else body)
+        for sign in (-1,1):s.ell((-12+sign*8,28,0),(3,4,2),body)
+        s.parts=_transform(s.parts,angle=-.25)
+    elif k=='jerboa':
+        s.ell((-2,3,0),(9,12,7),body,angle=-.5);_mammal_profile_face(s,(10,17,0),(7,6,4),body,light,2,3)
+        s.ell((5,29,0),(2,11,1.5),body,angle=.25);s.ell((12,29,-1),(2,10,1.4),body,angle=-.2)
+        s.rod([(-5,-5,1),(-21,-14,1),(-5,-22,2),(11,-22,3)],1.6,body)
+        s.rod([(3,-5,-2),(19,-11,-2),(30,-30,-1),(44,-28,1)],1.4,body)
+        s.rod([(5,9,2),(17,4,3),(21,8,4)],.8,body)
+        s.rod([(-8,-2,0),(-27,4,0),(-41,19,0),(-42,31,0)],.8,body);s.ell((-42,33,0),(2.5,4,2),dark)
+        s.parts=_transform(s.parts,angle=-.25)
+    elif k=='springhare':
+        s.ell((-8,-3,0),(20,20,12),body);s.ell((12,2,0),(10,13,9),body)
+        _mammal_profile_face(s,(22,16,0),(10,8,6),body,light,2,5)
+        s.ell((15,32,0),(3,13,2),body,angle=.20);s.ell((23,33,-2),(3,12,2),body,angle=-.07)
+        s.ell((-1,-12,7),(12,9,6),body);s.rod([(5,-13,9),(1,-25,10),(24,-25,10)],3.0,light)
+        s.ell((-16,-24,-2),(16,4,5),body)
+        s.add(_transformed(box((18,8,16),1.2,3),(31,-20,-2)),dark)
+        s.rod([(16,7,2),(25,-4,5),(31,-16,7)],1.4,body)
+        s.rod([(-23,-9,0),(-36,-25,0),(-53,-24,0)],2.0,body);s.ell((-54,-24,0),(5,3,3),dark)
+    elif k=='gerbil':
+        s.ell((0,-18,-4),(17,14,10),body);s.ell((0,6,0),(22,20,12),body)
+        for sign in (-1,1):
+            s.ell((sign*15,24,0),(6,7,3.5),body);s.ell((sign*15,24,3),(3.7,4.5,1),light)
+            _natural_eye(s,sign*10,10,10,2,ink)
+            s.ell((sign*7,-1,10),(10,7,5),light)
+            s.rod([(sign*12,-13,4),(sign*10,-5,14),(sign*4,-8,17)],2.2,body)
+            for j in range(7):s.rod([(sign*8,-2+j*.6,14),(sign*(23+j*1.5),-6+j*1.5,17)],.20,light)
+        s.ell((0,1,16),(3,2,1.3),ink)
+        s.ell((0,-10,19),(5,8,2.5),dark,angle=.15);s.rod([(0,-16,21),(1,-5,21)],.5,light)
+        s.rod([(-14,-24,-4),(-29,-26,-3),(-31,-11,-3)],1.0,body);s.ell((-31,-9,-3),(2,2.5,2),dark)
+    return s
+
+
+FUNGUS_LAST15={
+ 'fly_agaric':'low-view scarlet convex cap with distinct pale veil warts, white lamellae, skirt ring and bulbous volva',
+ 'morel':'tall ovoid honeycomb cap with dark recessed pits and cream anastomosing ridges over hollow stalk',
+ 'oyster_mushroom':'overlapping lateral oyster shelves with decurrent white gill fans and short eccentric stems',
+ 'enoki':'tight unequal-height bundle of very slender stems topped by tiny glossy honey caps',
+ 'shiitake':'oblique broad brown cap with deep radial white cracking, thick pale gills and fibrous short stem',
+ 'king_oyster':'massive club-shaped white stem with small asymmetrical tan cap and strongly descending gills',
+ 'shaggy_inkcap':'tall closed cylindrical cap with overlapping shaggy white scales and black deliquescent dripping margin',
+ 'stinkhorn':'single long porous white stalk rising from ruptured egg, green slimy pitted conical head and apical pore',
+ 'black_trumpet':'open dark hollow trumpet with thin flared rippled rim and tapering continuous stalk',
+ 'saffron_milkcap':'top-oriented depressed orange cap with concentric growth zones, inrolled rim and orange latex drop',
+ 'shaggy_parasol':'very large flat scaly parasol over a tall thin snakeskin stem and prominent double ring',
+ 'amanita_caesarea':'orange egg-emerging cap and tall yellow stalk with yellow gills, white sac-like volva and hanging yellow ring',
+ 'destroying_angel':'single slender white mushroom with free lamellae, thin skirt ring and large basal sac, clean pointed cap',
+ 'inkcap':'dense curved group of small grey pleated bell caps with black fertile margins and pale slender stems',
+ 'blewit':'tilted violet mushroom exposing dense lilac gills, broad convex cap and short thick lavender stipe',
+}
+_FUNGUS_LAST_ART={
+ 'fly_agaric':('C9363D','D9C990','8D3E3A'),'morel':('A58138','D1B869','493B2C'),
+ 'oyster_mushroom':('8D8068','C4BE8C','536C65'),'enoki':('BF963C','DCC686','84663A'),
+ 'shiitake':('885131','C7B57B','4C4034'),'king_oyster':('BAAF7B','E0CEA0','8B744A'),
+ 'shaggy_inkcap':('BCBAA0','E0D1A9','293E46'),'stinkhorn':('B9C59A','6A8735','445F35'),
+ 'black_trumpet':('354D57','758C7E','1D3441'),'saffron_milkcap':('CB7D2F','E0AC43','8C4E2D'),
+ 'shaggy_parasol':('A58145','D2BB80','665137'),'amanita_caesarea':('DC8931','D6BA42','B7C4A4'),
+ 'destroying_angel':('C9D0B5','A9BCB2','708E91'),'inkcap':('687E80','C4C5A5','263C47'),
+ 'blewit':('8954A8','BC8BB9','4C4A8A')}
+for _k,_p in _FUNGUS_LAST_ART.items():COLORS[_k]='#'+_p[0]
+
+def _fungus_gills(s,center,rr,depth,tint,n=44):
+    x,y,z=center
+    for j in range(n):
+        a=j*math.tau/n;b=a+.022
+        s.fin([(x+math.cos(a)*rr*.16,y,z+math.sin(a)*rr*.16),(x+math.cos(a)*rr,y-depth*.15,z+math.sin(a)*rr),(x+math.cos(b)*rr,y-depth,z+math.sin(b)*rr),(x+math.cos(b)*rr*.16,y-depth*.65,z+math.sin(b)*rr*.16)],.18,tint)
+
+def _fungus_cap(s,center,rr,hh,tint,kind='dome'):
+    profiles={'dome':[(0,0),(rr,0),(rr*.93,hh*.55),(rr*.6,hh*.90),(0,hh)],'flat':[(0,0),(rr,0),(rr*.96,hh*.7),(rr*.4,hh),(0,hh)],'bell':[(0,0),(rr,0),(rr*.8,hh*.8),(rr*.35,hh),(0,hh)],'depressed':[(0,hh*.1),(rr*.35,hh*.15),(rr*.8,hh*.5),(rr,hh),(rr*.96,hh+1),(rr*.7,hh*.75),(rr*.2,hh*.3),(0,hh*.3)]}
+    s.add(_transformed(lathe(profiles[kind],40),center),tint)
+
+def fungus_last15(spec,color):
+    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _FUNGUS_LAST_ART[k]));iv=_hex_rgb('#D7C997')
+    if k=='fly_agaric':
+        s.ell((0,-18,0),(5,17,5),light);s.ell((0,-30,0),(9,7,8),light)
+        _fungus_cap(s,(0,6,0),28,15,body);_fungus_gills(s,(0,5,0),26,2,light)
+        s.add(_transformed(lathe([(4,0),(10,-4),(9,-6),(4,-1)],28),(0,-3,0)),light)
+        for j in range(55):
+            a=j*2.399;rr=25*math.sqrt((j+.5)/55);y=7+14*math.sqrt(max(.02,1-(rr/29)**2));s.ell((rr*math.cos(a),y,rr*math.sin(a)),(1.2+j%3*.3,.65,1.1),light)
+        s.parts=_b03_tilt(s.parts,.35)
+    elif k=='morel':
+        s.ell((0,-24,0),(6,12,5),light);s.ell((0,8,0),(14,27,11),dark)
+        for row in range(9):
+            y=-13+row*5.5;w=13*math.sqrt(max(.1,1-((y-8)/29)**2))
+            for j in range(9):
+                a=j*math.tau/9+(row%2)*.23;x=math.cos(a)*w;z=math.sin(a)*w*.8
+                pts=[(x-1.5,y-2,z),(x-2,y+2,z+.4),(x+1,y+4,z),(x+2.2,y,z),(x-1.5,y-2,z)]
+                s.rod(pts,.8,light if row%3 else body)
+        s.rod([(-6,-12,8),(-9,3,9),(-4,24,8)],.7,body)
+    elif k=='oyster_mushroom':
+        s.rod([(-17,-27,-5),(-14,21,-5)],5,dark)
+        for x,y,z,rr in ((-3,-16,1,22),(7,0,0,24),(-2,17,-2,18)):
+            s.ell((x,y,z),(rr,4,rr*.7),body);s.ell((x+2,y-2,z+1),(rr*.85,1,rr*.6),light)
+            for j in range(25):
+                a=-1.4+j*2.8/24;s.rod([(-13,y-1,-4),(x+math.cos(a)*rr,y-4,z+math.sin(a)*rr*.7)],.35,light)
+        s.parts=_b03_tilt(s.parts,.5)
+    elif k=='enoki':
+        for j in range(18):
+            a=j*2.399;rr=10*math.sqrt((j+.5)/18);x=math.cos(a)*rr;z=math.sin(a)*rr;h=28+j%7*4
+            s.rod([(x*.4,-29,z*.4),(x,-3,z),(x+math.sin(j)*2,h-29,z)],1.0,light)
+            _fungus_cap(s,(x+math.sin(j)*2,h-29,z),3.7,3.0,body)
+    elif k=='shiitake':
+        s.rod([(-3,-27,0),(0,0,0)],5,light);_fungus_cap(s,(0,2,0),29,12,body,'flat');_fungus_gills(s,(0,1,0),27,2.5,light)
+        for j in range(22):
+            a=j*2.399;rr=7+j%5*4;s.rod([(math.cos(a)*rr,12,math.sin(a)*rr),(math.cos(a+.1)*(rr+4),11,math.sin(a+.1)*(rr+4))],.8,light)
+        s.parts=_b03_tilt(s.parts,.7)
+    elif k=='king_oyster':
+        s.add(lathe([(0,-30),(9,-30),(13,-17),(10,2),(7,18),(0,18)],32),light)
+        _fungus_cap(s,(5,18,0),18,8,body);_fungus_gills(s,(5,16,0),17,4,light)
+        for j in range(10):s.rod([(-8+j*2,-25,10),(-5+j*1.3,11,8)],.25,body)
+    elif k=='shaggy_inkcap':
+        s.rod([(0,-33,0),(0,4,0)],3,light);_fungus_cap(s,(0,-6,0),15,38,body,'bell');_fungus_gills(s,(0,-7,0),14,4,dark)
+        for j in range(70):
+            a=j*2.399;y=-3+j%10*3;rr=14*(1-(y+6)/48*.45)
+            s.fin([(math.cos(a)*rr,y,math.sin(a)*rr),(math.cos(a+.12)*(rr+2),y+4,math.sin(a+.12)*(rr+2)),(math.cos(a+.24)*rr,y,math.sin(a+.24)*rr)],.7,light)
+        for j in range(12):a=j*math.tau/12;s.rod([(math.cos(a)*14,-5,math.sin(a)*14),(math.cos(a)*14,-10-j%4*2,math.sin(a)*14)],.65,dark)
+    elif k=='stinkhorn':
+        s.ell((0,-28,0),(11,9,10),light);s.add(lathe([(0,-28),(6,-28),(5,20),(0,20)],24),iv)
+        _fungus_cap(s,(0,16,0),11,17,light,'bell');s.ell((0,33,0),(3,.8,3),dark)
+        for j in range(48):a=j*2.399;y=18+j%6*2.4;rr=10*(1-(y-18)/22*.6);s.ell((math.cos(a)*rr,y,math.sin(a)*rr),(.8,1,.7),dark)
+    elif k=='black_trumpet':
+        for x,y,z,rr in ((-10,-28,0,21),(16,-21,-3,14)):
+            s.add(_transformed(lathe([(0,0),(2,0),(4,18),(rr,39),(rr*.92,40),(rr*.7,34),(2.5,16),(0,4)],36),(x,y,z)),body)
+            s.rod([(x+math.cos(a)*rr,y+40+math.sin(a*5)*1.5,z+math.sin(a)*rr) for a in np.linspace(0,math.tau,50)],.7,light)
+    elif k=='saffron_milkcap':
+        s.rod([(0,-24,0),(0,-2,0)],5,body);_fungus_cap(s,(0,0,0),29,8,body,'depressed');_fungus_gills(s,(0,-1,0),27,3,dark)
+        for rr in (8,13,18,24):
+            yy=2+(rr/29)*5;C.ring(s,(0,yy,0),rr,rr,.8,'xz',light if int(rr)%2 else dark)
+        s.ell((23,5,2),(1.7,3.3,1.7),light);s.parts=_b03_tilt(s.parts,.92)
+    elif k=='shaggy_parasol':
+        s.rod([(0,-39,0),(0,7,0)],3.5,light);_fungus_cap(s,(0,8,0),31,9,body,'flat');_fungus_gills(s,(0,7,0),29,2,light)
+        s.add(_transformed(lathe([(3,0),(9,-1),(9,-3),(3,-2)],24),(0,-8,0)),light)
+        for j in range(45):
+            a=j*2.399;rr=27*math.sqrt((j+.5)/45);s.fin([(math.cos(a)*rr,15,math.sin(a)*rr),(math.cos(a)*rr+2,17,math.sin(a)*rr),(math.cos(a)*rr+4,15,math.sin(a)*rr)],.6,dark)
+        for j in range(10):s.rod([(-2,-35+j*4,3), (2,-31+j*4,3)],.6,body)
+    elif k=='amanita_caesarea':
+        s.ell((0,-25,0),(12,12,11),dark);s.add(lathe([(0,-30),(9,-30),(10,-20),(7,-17),(0,-28)],30),_hex_rgb('#D2D0AB'))
+        s.rod([(0,-24,0),(0,8,0)],4,light);_fungus_cap(s,(0,9,0),25,16,body);_fungus_gills(s,(0,8,0),23,2.5,light)
+        s.add(_transformed(lathe([(3,0),(10,-5),(9,-7),(3,-1)],28),(0,-2,0)),light)
+    elif k=='destroying_angel':
+        s.rod([(0,-32,0),(0,12,0)],3,body);s.add(lathe([(0,-33),(10,-33),(10,-20),(7,-16),(0,-29)],30),body)
+        _fungus_cap(s,(0,13,0),25,13,body,'bell');_fungus_gills(s,(0,12,0),23,3,light)
+        s.add(_transformed(lathe([(3,0),(10,-7),(9,-8),(3,-1)],28),(0,-1,0)),light)
+        for j in range(8):s.rod([(-1+j*.35,-24,3),(-1+j*.35,8,3)],.2,dark)
+    elif k=='inkcap':
+        for x,y,z,rr in ((-18,-29,0,10),(-3,-30,-3,14),(17,-29,0,11),(8,-25,12,8)):
+            h=29+rr;s.rod([(x*.5,y,z*.5),(x,y+h,z)],1.8,light);_fungus_cap(s,(x,y+h-6,z),rr,rr*1.6,body,'bell')
+            for j in range(22):
+                a=j*math.tau/22;s.rod([(x+math.cos(a)*rr,y+h-6,z+math.sin(a)*rr),(x+math.cos(a)*rr*.45,y+h+rr*.9,z+math.sin(a)*rr*.45)],.4,dark)
+    elif k=='blewit':
+        s.ell((0,-17,0),(7,17,6),light);_fungus_cap(s,(0,0,0),29,10,body);_fungus_gills(s,(0,-1,0),28,4,light,64)
+        for j in range(14):s.rod([(-5+j*.7,-30,5),(-3+j*.5,-3,5)],.25,dark)
+        s.parts=_b03_tilt(s.parts,-.65)
+    return s
+
+
+BIRD_FOREST11={
+ 'woodpecker':'vertical trunk-clinging woodpecker with stiff bracing tail, chisel bill, zygodactyl claws and red crown',
+ 'parrot':'red macaw perched sideways with large curved bill, white facial skin lines, blue-green long wings and long scarlet tail',
+ 'hummingbird':'hovering small green bird with spread swept wings, ruby gorget and long needle bill',
+ 'kingfisher':'head-first diagonal dive with broad cobalt head, long spear bill, orange breast and tucked pointed wings',
+ 'hoopoe':'close head and shoulder study with huge opened black-tipped cinnamon crest and long curved black bill',
+ 'swallow':'fast banking aerial silhouette with long curved tapered wings, dark blue back, rust throat and deeply forked tail streamers',
+ 'magpie':'side hopping corvid with long stepped blue-green tail, white scapular panel and one lifted wing',
+ 'raven':'large black head study with massive wedge-shaped bill, small dark eye and shaggy throat feathers',
+ 'pigeon':'side perched pigeon with inflated iridescent green-purple crop, two strong wing bars and pink gripping feet',
+ 'robin':'twig-perched side robin with round orange breast and cheek, olive brown back, short fine bill and slender legs',
+ 'golden_pheasant':'side head and cape study with golden swept crest, black-orange striped neck ruff, scarlet breast and long spotted tail',
+}
+_BIRD_FOREST_ART={
+ 'woodpecker':('2C4353','C5C6A6','C73D42'),'parrot':('C94343','2C8D79','285DAB'),
+ 'hummingbird':('1B956B','B53D75','285B8A'),'kingfisher':('245FAD','D48A35','309EA9'),
+ 'hoopoe':('BD8340','D5B265','263B4B'),'swallow':('285780','BB653D','B3BFA3'),
+ 'magpie':('28455C','BCC7AE','2F838B'),'raven':('263B53','405B70','172B3C'),
+ 'pigeon':('63819A','8255A0','2F8A78'),'robin':('815F3C','D47935','C2AE6A'),
+ 'golden_pheasant':('C7423B','D7AC32','2B4A5D')}
+for _k,_p in _BIRD_FOREST_ART.items():COLORS[_k]='#'+_p[0]
+
+def bird_forest11(spec,color):
+    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _BIRD_FOREST_ART[k]));ink=_hex_rgb('#172D3B');gold=_hex_rgb('#C8A33E');wood=_hex_rgb('#78572F')
+    if k=='woodpecker':
+        s.add(_transformed(box((12,66,12),1,3),(-17,0,-6)),wood)
+        s.ell((0,-5,0),(10,22,7),body,angle=-.20);s.ell((2,19,0),(9,9,6),body)
+        s.ell((1,25,1),(7,4,4),dark);_bird_bill(s,(-4,20,4),(-25,17,4),2.2,ink);_natural_eye(s,-2,23,5,1.2,gold)
+        s.fin([(-3,8,5),(11,0,4),(5,-23,3),(-4,-12,5)],1.5,light)
+        for j in range(7):s.rod([(-3,-17+j*5,6),(7,-18+j*5,6)],.6,body)
+        s.fin([(-4,-21,0),(-13,-37,0),(1,-31,0),(4,-18,0)],1.2,body)
+        for y in (-6,5):
+            s.rod([(-4,y,1),(-14,y-1,4)],1.0,body)
+            for sign in (-1,1):s.rod([(-14,y-1,4),(-18,y+sign*4,3)],.6,ink)
+    elif k=='parrot':
+        s.rod([(-28,-28,-2),(26,-22,-2)],2.6,wood)
+        s.ell((-2,-4,0),(13,23,9),body,angle=.15);s.ell((7,24,0),(12,12,9),body)
+        s.ell((13,26,7),(7,7,2),_hex_rgb('#C4C7AE'));_natural_eye(s,14,28,8,1.4,gold)
+        s.ell((23,25,3),(7,9,5),_hex_rgb('#A8A779'));s.fin([(21,28,7),(32,24,6),(27,12,6),(24,22,7)],2,ink)
+        for j in range(4):s.rod([(9,23+j*2,9),(18,21+j*2,9)],.30,body)
+        s.fin([(-10,12,5),(-19,-2,5),(-8,-29,3),(6,-9,7),(5,9,7)],1.6,light)
+        for j in range(8):s.rod([(-15+j*2,2,7),(-11+j*2,-27,5)],.75,dark)
+        for j in range(5):s.fin([(-7+j*3,-19,0),(-20+j*3,-52,0),(-10+j*2,-45,1)],1,body if j%2 else dark)
+        for x in (-5,6):_bird_foot(s,(x,-20,0),(x+2,-25,1),(x+7,-25,2),ink)
+    elif k=='hummingbird':
+        s.ell((0,0,0),(6,13,5),body,angle=-.4);s.rod([(3,9,0),(10,18,0)],2.5,body);s.ell((13,20,0),(6,6,4),body)
+        s.ell((14,15,4),(4,4,1.2),light);_natural_eye(s,16,22,3.7,1.0,gold);_bird_bill(s,(18,21,2),(42,25,2),.8,ink)
+        _feather_wing(s,(-3,4,0),(-16,25,0),(-33,29,0),8,dark,7,body)
+        _feather_wing(s,(4,3,0),(20,18,-2),(35,12,-2),7,body,7,dark)
+        s.fin([(-2,-10,0),(-13,-23,0),(2,-19,0),(5,-10,0)],1,dark)
+        s.rod([(4,-6,0),(10,-10,4)],.55,ink)
+    elif k=='kingfisher':
+        s.ell((0,6,0),(8,20,6),body,angle=-.55);s.ell((4,2,5),(6,16,2),light,angle=-.55)
+        s.ell((14,-10,0),(12,10,7),body,angle=-.25);s.ell((17,-13,5),(7,3,1.7),light)
+        _bird_bill(s,(22,-14,2),(43,-33,2),2.5,ink);_natural_eye(s,19,-6,6,1.25,gold)
+        s.fin([(-8,21,2),(-20,34,1),(-6,8,3),(2,0,3)],1.5,dark)
+        s.fin([(2,20,-2),(10,34,-2),(8,7,-1)],1.2,body)
+        for j in range(7):s.ell((-8+j*2,18-j*2,5),(.6,.9,.3),dark)
+    elif k=='hoopoe':
+        s.ell((-4,-18,-2),(18,18,10),body);s.ell((0,1,0),(15,17,10),body)
+        for j in range(13):
+            a=.25+j*(math.pi-.5)/12;x=math.cos(a)*30;y=4+math.sin(a)*34
+            s.fin([(0,4,-3),(x-2,y,-2),(x+2,y,-2)],1.0,body);s.ell((x,y,-1),(2,4,1),dark)
+        _natural_eye(s,8,8,9,1.5,gold)
+        s.rod([(12,2,8),(25,-2,9),(33,-13,9),(35,-24,9)],1.2,dark)
+        for j in range(5):s.rod([(-18,-12+j*5,7),(-4,-17+j*4,9)],1.5,light if j%2 else dark)
+    elif k=='swallow':
+        s.ell((0,0,0),(5,15,4),body,angle=.25);s.ell((-2,15,0),(5,5,4),body);s.ell((-1,11,3),(4,4,1),light)
+        _bird_bill(s,(-3,17,2),(-8,21,2),1,ink);_natural_eye(s,0,17,3.5,.9,gold)
+        s.fin([(-3,6,0),(-18,24,0),(-39,20,0),(-18,6,0),(-4,-2,0)],1.2,body)
+        s.fin([(3,6,0),(20,16,0),(35,0,0),(15,5,0),(3,-2,0)],1.2,body)
+        for sign in (-1,1):s.fin([(sign*3,-11,0),(sign*18,-38,0),(sign*5,-22,0)],.8,body)
+        s.ell((0,-1,3),(4,8,1),dark);s.parts=_transform(s.parts,angle=-.38)
+    elif k=='magpie':
+        s.ell((-4,2,0),(15,15,10),body);s.ell((12,18,0),(10,9,7),body);_bird_bill(s,(19,18,3),(33,16,3),2,ink);_natural_eye(s,17,21,6,1.2,gold)
+        s.ell((-6,4,8),(9,11,2),light);s.fin([(-16,12,3),(-34,29,2),(-26,1,4),(-5,-5,4)],1.3,dark)
+        for j in range(5):s.fin([(-13+j*2,-7,0),(-49+j*4,-31-j,0),(-25+j*3,-22,0)],.9,dark if j%2 else body)
+        _bird_foot(s,(0,-8,0),(9,-21,0),(20,-22,2),ink);_bird_foot(s,(-9,-8,0),(-12,-20,0),(-8,-31,2),ink)
+    elif k=='raven':
+        s.ell((-12,-9,-3),(21,26,14),body);s.ell((1,13,0),(22,18,14),body)
+        s.fin([(15,20,6),(44,13,4),(40,5,4),(17,6,6)],4,ink);s.rod([(19,8,10),(42,9,8)],.65,light)
+        _natural_eye(s,12,22,12,1.8,_hex_rgb('#263341'))
+        for j in range(20):
+            x=-15+j%7*5;y=-22+j//7*6;s.fin([(x,y+8,8),(x+2,y-4,10),(x+4,y+7,8)],.8,light if j%4==0 else body)
+    elif k=='pigeon':
+        s.rod([(-26,-26,-3),(24,-23,-3)],2,wood);s.ell((-5,-3,0),(17,21,11),body);s.ell((10,14,0),(12,15,9),light);s.ell((14,28,0),(8,8,6),body)
+        s.ell((12,10,8),(8,10,1.6),dark);_bird_bill(s,(20,28,3),(31,26,3),1.5,ink);s.ell((21,29,4),(3,1.5,1),_hex_rgb('#C5C9AE'));_natural_eye(s,18,31,5.5,1.2,gold)
+        s.fin([(-15,12,6),(-24,-5,5),(-7,-23,5),(3,-3,8)],1.6,body)
+        for y in (-1,-8):s.rod([(-20,y,7),(-8,y-4,9)],1.2,ink)
+        for x in (-8,6):_bird_foot(s,(x,-18,0),(x,-24,1),(x+5,-25,2),_hex_rgb('#A8565B'))
+    elif k=='robin':
+        s.rod([(-25,-25,-3),(24,-14,-3)],1.4,wood);s.ell((-3,-3,0),(16,20,11),body);s.ell((8,8,5),(13,15,6),light);s.ell((10,21,0),(10,9,7),body);s.ell((14,18,6),(8,7,2),light)
+        _natural_eye(s,15,24,6,1.5,ink);_bird_bill(s,(18,20,4),(30,21,4),1.0,ink)
+        s.fin([(-15,7,5),(-18,-13,5),(-5,-23,4),(1,-1,7)],1.1,body)
+        s.fin([(-10,-17,0),(-25,-27,0),(-18,-11,0)],1,body)
+        for x in (-6,5):_bird_foot(s,(x,-18,0),(x,-24,1),(x+4,-23,2),dark)
+    elif k=='golden_pheasant':
+        s.ell((-6,-17,-3),(18,22,12),body);s.rod([(4,-2,0),(10,16,0)],5,light);s.ell((14,22,0),(10,9,6),light)
+        for j in range(9):
+            x=3+j*2;s.rod([(x,28,0),(x-14,35,0),(x-27,31,0)],1.0,light)
+        for j in range(10):
+            a=-1.1+j*.20;s.fin([(8,15,-1),(8+math.cos(a)*19,4+math.sin(a)*17,1),(8+math.cos(a+.10)*19,4+math.sin(a+.10)*17,1)],1.2,dark if j%2 else _hex_rgb('#D68A2D'))
+        _natural_eye(s,19,25,5.5,1.3,gold);_bird_bill(s,(21,22,3),(32,21,3),1.4,gold)
+        for j in range(4):
+            pts=[(-19,-20,0),(-37,-26+j,0),(-50,-11+j*3,0),(-44,10+j*4,0)];s.rod(pts,1.5,light if j%2 else dark)
+    return s
+
+
+BIRD_LAST29={
+ 'marabou':'side standing massive stork with bald pink head, long thick bill, pendulous throat sac and white neck ruff',
+ 'frigatebird':'displaying black frigatebird with enormous red inflated gular pouch, asymmetric long angular wings and forked tail',
+ 'blue_footed_booby':'front courtship dance with one raised enormous blue webbed foot, folded brown wings and pale pointed head',
+ 'gannet':'vertical plunge-diving arrow with long white neck, golden head, blue eye-ring and swept tightly angled wings',
+ 'cormorant':'drying wings with curved hooked neck, extended asymmetric dark feather panels and long stiff tail',
+ 'anhinga':'low swimming snake-neck bird with slender S-neck, straight spear bill and narrow submerged body',
+ 'great_crested_grebe':'floating frontal courting grebe with black paired crest, broad chestnut cheek ruff and straight pink bill',
+ 'loon':'low floating black-necked loon with dagger bill, white throat collar and checkerboard back',
+ 'avocet':'front head-neck study with black crown and sharply upcurved narrow bill, elongated blue legs',
+ 'curlew':'side head study with very long sickle-shaped bill and densely streaked brown face',
+ 'oystercatcher':'rock-perched black-white shorebird with long red chisel bill, red eye ring and short stout pink feet',
+ 'jacana':'front stepping bird with four enormously elongated toes on each foot, chestnut wings and yellow frontal shield',
+ 'lapwing':'banking flight with broad rounded green-black wings, pale belly and long upswept black crest',
+ 'ringed_plover':'low pebble-ground crouch with single bold black breast band, white forehead and orange legs',
+ 'sandpiper':'rear three-quarter feeding posture with a lowered long bill, exposed barred rump and small fanned tail',
+ 'snipe':'close side face with straight oversized probing bill, high-set eye and longitudinal cream crown stripes',
+ 'rail_bird':'walking through exposed reed stems with compact rusty body, raised short tail and long separated toes',
+ 'coot':'large frontal black head study with continuous white forehead shield and broad pale bill',
+ 'moorhen':'side cautious stepping bird with red shield and yellow-tipped bill, white flank stripes and raised white undertail',
+ 'bustard':'displaying male with inflated white throat balloon, reversed black-white wing plumage and short raised fan',
+ 'kori_bustard':'heavy long-legged side bustard with thick striped neck, black crown crest and mottled tan back',
+ 'lyrebird':'male display with two outer lyre-shaped tail feathers enclosing fine radiating silvery filaments above small brown body',
+ 'paradise_bird':'displaying plumed bird with arched gold flank streamers, emerald throat, scarlet breast and long central tail wires',
+ 'quetzal':'front perched emerald bird with scarlet belly, rounded crest and two exceptionally long curled green tail coverts',
+ 'trogon':'side branch-perched broad-headed bird with red belly, dark eye-ring and broad horizontally barred black-white tail',
+ 'bee_eater':'upward aerial turn with long curved bill, yellow throat, black eye stripe and two central tail streamers',
+ 'roller_bird':'front flapping blue roller with broad rounded cobalt outer wings, turquoise covert panels and stout head',
+ 'nightjar':'low camouflaged roost with exceptionally wide open gape, rictal bristles, flattened head and long folded pointed wings',
+ 'swift':'top-view dark boomerang flight silhouette with long rigid scythe wings, tiny head and short forked tail',
+}
+_BIRD_LAST_ART={
+ 'marabou':('334451','C19A73','AD625A'),'frigatebird':('253F4C','C63842','457784'),
+ 'blue_footed_booby':('8A7150','BFC6AB','2798B5'),'gannet':('C6CCB3','DBB25B','2B526E'),
+ 'cormorant':('24505A','678E7B','C1A54B'),'anhinga':('394B45','9A7D49','BCA86E'),
+ 'great_crested_grebe':('77634C','B76D35','293E4A'),'loon':('253E51','C1C5AA','4E7A7C'),
+ 'avocet':('C1C6AE','273C49','457A9A'),'curlew':('957441','CCAC66','4D4D3C'),
+ 'oystercatcher':('283F4D','C0C8B0','CE5837'),'jacana':('A96D37','364A4D','CDB445'),
+ 'lapwing':('22695F','B8BFA5','2D4260'),'ringed_plover':('A58C55','C9C49B','303E48'),
+ 'sandpiper':('9F885A','C9BA87','4E625C'),'snipe':('87653E','D0B376','414B40'),
+ 'rail_bird':('A87342','BCA36A','4B5D51'),'coot':('263F4B','C6C9AE','647E7F'),
+ 'moorhen':('335252','BD3E3B','C8B14C'),'bustard':('B8BA94','D4CA9D','354A47'),
+ 'kori_bustard':('A28B57','C7BA86','3E5450'),'lyrebird':('795337','B4AC7F','3D4D52'),
+ 'paradise_bird':('AD4C34','DAB343','278264'),'quetzal':('26856B','C63F4C','2E5F8B'),
+ 'trogon':('327A70','BB3D4D','283E51'),'bee_eater':('258F96','D4B443','4A69A8'),
+ 'roller_bird':('2B86A8','4CB4AD','3C4EA0'),'nightjar':('7B6F4E','B8A56A','3D4C48'),
+ 'swift':('2C465A','596F7F','9B9A73')}
+for _k,_p in _BIRD_LAST_ART.items():COLORS[_k]='#'+_p[0]
+
+def bird_last29(spec,color):
+    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _BIRD_LAST_ART[k]));ink=_hex_rgb('#192D39');gold=_hex_rgb('#CCA041');cream=_hex_rgb('#CEC59A');red=_hex_rgb('#BD493D');wood=_hex_rgb('#76552D')
+    if k=='marabou':
+        s.ell((-4,-2,0),(18,24,12),body);s.ell((10,-3,8),(10,19,2),cream)
+        s.rod([(8,17,0),(17,36,0)],4,dark);s.ell((20,40,0),(8,7,5),dark)
+        _bird_bill(s,(24,41,2),(48,36,2),3.2,light);_natural_eye(s,24,43,4.5,1.2,gold)
+        s.ell((17,19,5),(4,12,3),dark)
+        for j in range(9):a=j*math.tau/9;s.ell((8+math.cos(a)*8,16+math.sin(a)*4,2),(3,2,2),cream)
+        for x in (-12,4):_bird_foot(s,(x,-20,0),(x+2,-35,0),(x+5,-48,1),light)
+    elif k=='frigatebird':
+        s.ell((0,-4,0),(7,18,6),body);s.rod([(0,9,0),(1,25,0)],2.7,body);s.ell((2,28,0),(6,5,4),body)
+        s.ell((0,12,6),(12,15,8),light);_bird_bill(s,(6,29,2),(24,29,2),1.6,ink);s.rod([(23,29,2),(23,25,2)],.7,ink)
+        _natural_eye(s,5,30,3.5,1,gold)
+        _feather_wing(s,(-4,4,0),(-25,26,0),(-48,18,0),10,body,11,dark)
+        _feather_wing(s,(4,4,0),(21,15,0),(43,34,0),8,body,10,dark)
+        for sign in (-1,1):s.fin([(sign*3,-17,0),(sign*20,-41,0),(sign*6,-27,0)],1,body)
+    elif k=='blue_footed_booby':
+        s.ell((0,0,0),(13,23,9),cream);s.ell((0,26,0),(8,12,6),cream);_bird_bill(s,(0,28,6),(0,22,23),2.1,dark)
+        for sign in (-1,1):
+            _natural_eye(s,sign*5,30,5,1.3,gold);s.fin([(sign*8,13,3),(sign*16,-6,2),(sign*6,-25,1)],1.5,body)
+        _bird_foot(s,(-6,-20,0),(-11,-30,0),(-14,-37,2),dark)
+        s.fin([(-20,-37,2),(-4,-37,14),(-4,-40,1)],1.6,dark)
+        s.rod([(6,-20,0),(15,-25,0),(20,-14,4)],1.0,dark);s.fin([(14,-15,4),(29,-10,11),(27,-20,4)],1.5,dark)
+    elif k=='gannet':
+        s.ell((0,3,0),(7,23,6),body);s.rod([(0,-12,0),(0,-26,0)],3,body);s.ell((0,-29,0),(5,7,4),light)
+        _bird_bill(s,(0,-31,4),(0,-51,4),1.9,dark)
+        for sign in (-1,1):
+            s.fin([(sign*4,10,0),(sign*17,34,0),(sign*20,45,0),(sign*8,27,0),(sign*3,-3,0)],1.3,body)
+            s.fin([(sign*12,29,1),(sign*20,45,1),(sign*20,30,1)],.6,dark)
+            _natural_eye(s,sign*3,-27,3.7,1,_hex_rgb('#3897AB'))
+        s.fin([(-4,22,0),(-10,34,0),(10,34,0),(4,22,0)],1,body)
+        s.parts=_transform(s.parts,angle=.22)
+    elif k=='cormorant':
+        s.ell((0,-7,0),(10,23,7),body);s.rod([(0,8,0),(3,27,0),(14,34,0)],3.0,body);s.ell((17,34,0),(6,5,4),body)
+        _bird_bill(s,(20,35,2),(34,33,2),1.6,gold);s.rod([(33,33,2),(31,29,2)],.7,gold);_natural_eye(s,21,36,3.5,1.2,light)
+        _feather_wing(s,(-6,8,0),(-25,11,0),(-43,-1,0),13,body,12,light)
+        _feather_wing(s,(6,7,0),(23,19,0),(38,11,0),12,body,11,light)
+        s.fin([(-5,-22,0),(-14,-42,0),(12,-42,0),(5,-22,0)],1.2,body)
+        for x in (-5,5):_bird_foot(s,(x,-22,0),(x,-33,0),(x+4,-36,1),gold)
+    elif k=='anhinga':
+        s.ell((-9,-13,0),(25,5,7),body);s.rod([(9,-12,0),(20,1,0),(12,19,0),(22,31,0)],2.3,light)
+        s.ell((25,33,0),(5,4,3),body);_bird_bill(s,(28,33,1),(47,34,1),1.2,gold);_natural_eye(s,26,35,2.8,1,gold)
+        s.fin([(-28,-13,0),(-46,-9,0),(-43,-17,0)],1,dark)
+        for j in range(8):s.rod([(-28+j*5,-12,6),(-26+j*5,-15,6)],.5,light)
+    elif k=='great_crested_grebe':
+        s.ell((0,-16,0),(22,10,11),body);s.rod([(4,-10,0),(3,13,0)],3.8,cream);s.ell((2,20,0),(9,7,6),cream)
+        for sign in (-1,1):
+            s.fin([(sign*3,21,0),(sign*13,35,0),(sign*10,20,0)],1.2,dark)
+            for j in range(6):s.rod([(sign*6,14,4),(sign*(14+j),12-j*2,5)],1.1,light if j<4 else dark)
+            _natural_eye(s,2+sign*5,23,5,1.1,red)
+        _bird_bill(s,(2,20,6),(2,17,21),1.8,red)
+    elif k=='loon':
+        s.ell((-7,-12,0),(28,9,11),body);s.rod([(15,-10,0),(18,9,0)],4,body);s.ell((22,15,0),(9,8,6),body)
+        _bird_bill(s,(29,16,2),(45,17,2),2,ink);_natural_eye(s,27,18,5,1.2,red)
+        s.rod([(15,6,6),(23,4,7)],1.5,cream)
+        for row in range(4):
+            for j in range(11):s.ell((-31+j*4,-17+row*3,8.5),(1.3,.8,.4),cream if (row+j)%2 else body)
+    elif k=='avocet':
+        s.ell((0,-16,0),(12,17,8),body);s.rod([(0,-2,0),(1,19,0)],2.8,body);s.ell((2,24,0),(7,6,5),light)
+        s.rod([(3,22,5),(5,18,20),(10,24,33),(15,32,35)],.9,light)
+        for sign in (-1,1):_natural_eye(s,2+sign*4,27,4.5,1.1,gold);_bird_foot(s,(sign*5,-27,0),(sign*8,-40,0),(sign*12,-50,1),dark)
+    elif k in ('curlew','snipe'):
+        s.ell((-13,-12,-2),(18,23,12),body);s.ell((2,12,0),(19,16,12),body)
+        _natural_eye(s,9,19,10,1.7,ink)
+        if k=='curlew':s.rod([(17,12,9),(36,5,10),(44,-11,10),(41,-29,10)],1.4,dark)
+        else:_bird_bill(s,(17,11,8),(56,8,8),1.8,dark)
+        for j in range(17):
+            x=-23+j*2.5;s.rod([(x,-19,9),(x+7,11,10)],.55,light if j%2 else dark)
+        for j in range(3):s.rod([(-13+j*6,22,8),(8+j*4,25,8)],.8,light)
+    elif k=='oystercatcher':
+        s.add(_transformed(box((41,9,23),1.7,3),(0,-28,-4)),_hex_rgb('#5C747B'))
+        s.ell((-4,-3,0),(21,15,10),body);s.ell((2,-8,8),(14,8,2),light);s.rod([(12,6,0),(18,22,0)],4,body);s.ell((22,25,0),(8,7,5),body)
+        _bird_bill(s,(27,25,2),(49,24,2),2.4,dark);_natural_eye(s,25,28,4.5,1.5,dark)
+        for x in (-10,8):_bird_foot(s,(x,-15,0),(x,-23,0),(x+5,-27,1),dark)
+    elif k=='jacana':
+        s.ell((0,4,0),(12,18,8),body);s.rod([(0,16,0),(2,30,0)],3,light);s.ell((3,33,0),(7,6,5),light)
+        _bird_bill(s,(3,32,5),(3,28,16),1.7,dark);s.ell((3,38,2),(4,5,1.5),dark)
+        for sign in (-1,1):
+            _natural_eye(s,3+sign*4,35,4.5,1.1,gold)
+            s.rod([(sign*5,-10,0),(sign*12,-22,0),(sign*18,-30,2)],1.0,dark)
+            for j in range(4):s.rod([(sign*18,-30,2),(sign*(9+j*9),-43+j%2*3,4)],.55,dark)
+        s.fin([(-7,11,6),(-15,-8,5),(-7,-19,3),(0,-4,7)],1.2,body)
+    elif k=='lapwing':
+        s.ell((0,0,0),(7,16,5),body);s.ell((0,-3,4),(5,11,1.5),light);s.ell((1,18,0),(6,6,4),body)
+        s.rod([(0,22,0),(-4,34,0),(-12,37,0)],.65,dark);_bird_bill(s,(4,18,3),(12,17,3),1.4,ink)
+        for sign in (-1,1):
+            _feather_wing(s,(sign*5,8,0),(sign*24,18,0),(sign*36,4,0),18,body,10,dark)
+            s.fin([(sign*6,7,2),(sign*22,15,2),(sign*30,5,2),(sign*9,-3,2)],.7,light)
+        s.fin([(-4,-13,0),(-12,-27,0),(12,-27,0),(4,-13,0)],1,body);s.parts=_transform(s.parts,angle=.62)
+    elif k=='ringed_plover':
+        s.ell((-4,-7,0),(23,17,13),body);s.ell((14,10,0),(11,9,8),body);s.ell((17,8,6),(8,6,2),light)
+        s.rod([(4,3,10),(11,-1,12),(21,1,9)],2.8,dark);s.rod([(9,15,7),(17,17,6)],1.5,light)
+        _natural_eye(s,20,14,6,1.4,gold);_bird_bill(s,(23,10,4),(35,10,4),1.6,gold);s.ell((32,10,5),(3,1.5,1),dark)
+        for x in (-10,8):_bird_foot(s,(x,-17,0),(x,-26,0),(x+6,-27,2),gold)
+        for j in range(7):s.ell((-24+j*8,-29,1),(3,2,2),dark)
+    elif k=='sandpiper':
+        s.ell((0,3,0),(15,19,9),body,angle=-.5);s.rod([(9,14,0),(23,6,0),(27,-6,0)],3,body);s.ell((28,-9,0),(7,6,5),body)
+        _bird_bill(s,(31,-12,3),(39,-29,3),1.0,dark);_natural_eye(s,32,-7,4,1,gold)
+        for x in (-5,7):_bird_foot(s,(x,-9,0),(x-2,-23,0),(x+5,-32,1),dark)
+        for j in range(7):s.fin([(-6+j*2,17,0),(-20+j*5,30,0),(-6+j*2,8,0)],.8,light if j%2 else body)
+        for j in range(22):s.rod([(-12+j%6*4,-5+j//6*6,8),(-9+j%6*4,-6+j//6*6,8)],.45,dark)
+    elif k=='rail_bird':
+        s.ell((-7,-3,0),(23,14,11),body);s.rod([(10,5,0),(19,19,0)],4,body);s.ell((23,23,0),(9,7,6),body);_bird_bill(s,(29,23,3),(46,21,3),1.8,light)
+        _natural_eye(s,27,26,5,1.2,gold)
+        for x,h in ((-16,-30),(9,-22)):_bird_foot(s,(x,-11,0),(x+3,h+7,0),(x+9,h,2),dark)
+        s.fin([(-24,0,0),(-34,16,0),(-32,-1,0)],1,body)
+        for j in range(7):s.rod([(-29+j*9,-34,-7),(-27+j*9,8+j%3*7,-7)],.5,_hex_rgb('#8A9750'))
+    elif k=='coot':
+        s.ell((0,-10,-3),(23,25,15),body);s.ell((0,12,0),(21,20,14),body)
+        s.ell((0,25,12),(6,13,2),light);s.fin([(-8,9,13),(0,-9,22),(8,9,13),(0,16,13)],2,light)
+        for sign in (-1,1):_natural_eye(s,sign*12,17,11,1.8,_hex_rgb('#A74D3D'))
+        for j in range(17):x=-18+j*2.2;s.rod([(x,-26,9),(x+2,-9,13)],.3,dark)
+    elif k=='moorhen':
+        s.ell((-7,-2,0),(23,16,11),body);s.rod([(10,7,0),(18,22,0)],4,body);s.ell((23,26,0),(9,8,6),body)
+        s.ell((28,31,3),(4,6,2),light);_bird_bill(s,(29,26,3),(41,23,3),2,light);s.ell((39,23,4),(3,1.6,1),dark);_natural_eye(s,28,29,5,1.1,red)
+        for j in range(6):s.rod([(-23+j*5,-3,10),(-20+j*5,-8,9)],.9,cream)
+        s.fin([(-23,2,0),(-35,18,0),(-31,0,0)],1.1,cream)
+        _bird_foot(s,(-15,-13,0),(-12,-29,0),(-2,-34,2),dark);_bird_foot(s,(7,-12,0),(18,-22,0),(27,-18,2),dark)
+    elif k=='bustard':
+        s.ell((0,-9,0),(22,23,14),body);s.ell((0,17,5),(19,20,12),light);s.ell((7,31,0),(8,7,5),body);_bird_bill(s,(12,32,3),(23,30,3),2,dark)
+        for sign in (-1,1):
+            _feather_wing(s,(sign*8,2,0),(sign*22,13,0),(sign*28,3,0),17,light,8,dark)
+            _bird_foot(s,(sign*9,-25,0),(sign*10,-37,0),(sign*16,-43,1),dark)
+        for j in range(10):s.fin([(-3,-5,-6),(-23+j*5,29,-7),(-19+j*5,30,-7)],1,body if j%2 else dark)
+    elif k=='kori_bustard':
+        s.ell((-8,-3,0),(28,17,14),body);s.rod([(15,10,0),(19,31,0)],5,light);s.ell((24,36,0),(10,7,6),light)
+        _bird_bill(s,(31,36,3),(45,33,3),2.3,dark);_natural_eye(s,29,39,5,1.2,gold)
+        for j in range(8):s.rod([(18,40,0),(10+j*2,49+j%2*3,0)],.65,dark)
+        for y in range(14,31,3):s.rod([(16,y,4),(23,y-1,5)],.6,dark)
+        for x,z in ((-20,1),(8,1)):_bird_foot(s,(x,-15,z),(x+5,-33,z),(x+13,-44,z+2),dark)
+        for j in range(45):s.ell((-29+j%12*4,-9+j//12*5,11),(.8,1,.4),light if j%3 else dark)
+    elif k=='lyrebird':
+        s.ell((0,-22,3),(12,15,8),body);s.rod([(4,-10,3),(8,3,3)],2.8,body);s.ell((10,7,3),(6,5,4),body);_bird_bill(s,(14,7,6),(26,7,6),1.2,ink)
+        for sign in (-1,1):
+            pts=[(0,-24,-3),(sign*24,-10,-3),(sign*34,19,-3),(sign*23,37,-3),(sign*8,30,-3)];s.rod(pts,1.3,light)
+            for j in range(17):
+                s.rod([(0,-21,-2),(sign*(5+j*1.5),12+j*.8,-2),(sign*(5+j*1.5)-sign*5,24+j*.6,-2)],.28,light if j%2 else dark)
+        for x in (-5,5):_bird_foot(s,(x,-32,1),(x,-42,1),(x+6,-44,2),dark)
+    elif k=='paradise_bird':
+        s.ell((0,-5,0),(10,19,7),body);s.ell((0,18,0),(7,8,5),light);s.ell((0,11,5),(6,7,2),dark)
+        for sign in (-1,1):
+            for j in range(13):
+                pts=[(sign*7,3,-2),(sign*(17+j*.7),24,-2),(sign*(34+j*.8),28-j*.6,-2),(sign*(32+j*.8),-13-j*.9,-2)];s.rod(pts,.65,light)
+            s.rod([(sign*3,-18,0),(sign*10,-43,0),(sign*3,-55,0)],.55,body)
+            _natural_eye(s,sign*4,21,4.5,1,gold)
+        _bird_bill(s,(0,19,5),(0,17,13),1.5,ink)
+    elif k=='quetzal':
+        s.rod([(-24,-17,-3),(24,-11,-3)],2,wood)
+        s.ell((0,4,0),(11,23,8),body);s.ell((2,-2,7),(8,16,2),light);s.ell((0,29,0),(10,10,7),body);s.ell((0,36,-1),(8,8,6),body)
+        for sign in (-1,1):_natural_eye(s,sign*5,31,6,1.3,ink);_bird_foot(s,(sign*5,-14,0),(sign*6,-18,1),(sign*9,-16,2),gold)
+        _bird_bill(s,(0,28,6),(0,25,15),2,gold)
+        for sign in (-1,1):
+            pts=[(sign*5,-12,0),(sign*13,-31,0),(sign*16,-57,0),(sign*6,-72,0),(sign*18,-80,0)];s.rod(pts,2.0,body)
+            s.rod([(x+sign*2,y,z+.8) for x,y,z in pts],.55,dark)
+    elif k=='trogon':
+        s.rod([(-22,-20,-2),(22,-14,-2)],2,wood);s.ell((-3,0,0),(13,24,9),body);s.ell((5,-5,7),(9,18,2),light);s.ell((9,26,0),(13,11,8),body)
+        s.ell((16,28,7),(5,5,1),dark);_natural_eye(s,16,29,8,1.3,gold);_bird_bill(s,(20,24,4),(32,23,4),2,gold)
+        s.fin([(-12,12,6),(-20,-12,5),(-6,-25,4),(1,-3,7)],1.4,dark)
+        s.fin([(-9,-18,0),(-13,-51,0),(9,-51,0),(6,-17,0)],1.5,dark)
+        for y in range(-47,-18,5):s.rod([(-11,y,2),(8,y,2)],.9,cream)
+        for x in (-4,6):_bird_foot(s,(x,-16,0),(x,-20,1),(x+5,-18,2),gold)
+    elif k=='bee_eater':
+        s.ell((0,0,0),(6,18,5),body,angle=-.3);s.ell((7,20,0),(8,7,5),body);s.ell((11,14,4),(6,5,1.5),light)
+        s.rod([(8,22,5),(18,23,4)],1.1,ink);s.rod([(13,22,1),(29,28,1),(37,26,1)],1.0,ink);_natural_eye(s,13,23,4.5,1,gold)
+        _feather_wing(s,(-3,5,0),(-17,22,0),(-31,18,0),9,dark,8,body)
+        _feather_wing(s,(4,5,-1),(20,7,-1),(34,-4,-1),8,body,8,dark)
+        for x in (-2,2):s.rod([(x,-15,0),(x-5,-39,0)],.65,dark)
+        s.parts=_transform(s.parts,angle=-.25)
+    elif k=='roller_bird':
+        s.ell((0,-5,0),(10,19,7),body);s.ell((0,19,0),(10,10,7),light);_bird_bill(s,(0,18,6),(0,14,17),2.2,ink)
+        for sign in (-1,1):
+            _natural_eye(s,sign*6,22,6,1.3,gold)
+            _feather_wing(s,(sign*6,8,0),(sign*25,26,0),(sign*34,17,0),18,dark,10,body)
+            s.fin([(sign*8,8,2),(sign*24,23,2),(sign*26,11,2),(sign*10,-2,2)],.8,light)
+        s.fin([(-6,-20,0),(-13,-35,0),(12,-35,0),(6,-20,0)],1.1,body)
+    elif k=='nightjar':
+        s.ell((-5,-7,0),(28,10,12),body);s.ell((24,-1,0),(15,9,10),body)
+        s.ell((31,-2,9),(11,6,2),ink);s.rod([(21,1,10),(31,5,11),(41,0,10)],1.1,light)
+        _natural_eye(s,31,6,8,1.9,ink)
+        s.fin([(-24,0,7),(-33,-14,6),(4,-20,5),(15,-2,8)],1.2,dark)
+        for j in range(45):s.rod([(-29+j%12*4,-12+j//12*4,9),(-25+j%12*4,-13+j//12*4,9)],.45,light)
+        for j in range(7):s.rod([(23,0,10),(26+j*2,12+j*.5,12)],.3,light)
+    elif k=='swift':
+        s.ell((0,0,0),(4,14,3),body);s.ell((0,13,0),(4,4,3),body)
+        for sign in (-1,1):
+            s.fin([(sign*3,8,0),(sign*21,25,0),(sign*47,26,0),(sign*23,16,0),(sign*6,-4,0)],1.1,body)
+            for j in range(7):s.rod([(sign*10,10,1),(sign*(22+j*3),19+j*.8,1)],.28,light)
+        s.fin([(-3,-11,0),(-9,-25,0),(0,-20,0),(9,-25,0),(3,-11,0)],.8,body)
+        s.ell((0,10,2),(2.5,3,.5),dark)
+    return s
+
+
+FUNGUS_REVIEW2={
+ 'jelly_tooth':'three lateral gelatinous grey-blue fans growing directly from a log, short attachment and dense short underside teeth; no tall stalk',
+ 'hedgehog_mushroom':'large oblique underside study of one irregular ochre cap, individually enlarged short ivory teeth and thick off-centre bent stipe',
+}
+def fungus_review2(spec,color):
+    s=Sculpture(color)
+    if spec.key=='jelly_tooth':
+        gel=_hex_rgb('#8FAEA8');rim=_hex_rgb('#C2CCAF');teeth=_hex_rgb('#D1CFAB');wood=_hex_rgb('#685139')
+        s.add(_transformed(box((11,62,15),1,3),(-24,0,-6)),wood)
+        for x,y,z,rr in ((-5,-19,0,20),(2,2,-1,23),(-5,22,-3,17)):
+            s.add(_transformed(A.sphere_mesh(1,30,14),(x,y,z),(rr,3.5,rr*.67)),gel,rough=.28)
+            pts=[(x+math.cos(a)*rr,y+1,z+math.sin(a)*rr*.67) for a in np.linspace(-1.7,1.7,35)]
+            s.rod(pts,.65,rim)
+            for j in range(45):
+                a=j*2.399;rad=math.sqrt((j+.5)/45);xx=x+math.cos(a)*rr*.9*rad;zz=z+math.sin(a)*rr*.58*rad
+                _variable_rod(s,[(xx,y-2,zz),(xx,y-4,zz),(xx,y-6-j%2,zz)],[.55,.4,.05],teeth)
+        s.parts=_b03_tilt(s.parts,.28)
+    else:
+        cap=_hex_rgb('#BF964A');iv=_hex_rgb('#D9C792');stem=_hex_rgb('#AE9C69')
+        s.rod([(-15,-27,0),(-17,-12,0),(-10,2,0)],6.5,stem)
+        s.ell((0,9,0),(30,9,24),cap);s.ell((1,5,0),(27,1.8,21),iv)
+        for j in range(120):
+            a=j*2.399;rr=math.sqrt((j+.5)/120);x=math.cos(a)*27*rr;z=math.sin(a)*21*rr
+            if math.hypot((x+10)/1.0,z)<7:continue
+            _variable_rod(s,[(x,4,z),(x,.5,z),(x,-3-j%3,z)],[.8,.6,.05],iv)
+        s.parts=_b03_tilt(s.parts,-.75)
+    return s
+
+
+MARINE_LAST11={
+ 'oyster':'large open asymmetrical oyster with irregular layered outer valves, pale concave mantle, gill folds and adductor muscle',
+ 'conch':'parent-authored complete flared conch shell preserved, deep pink aperture and ochre exterior material separation and oblique view',
+ 'whelk':'parent-authored complete spiral whelk shell preserved, copper-brown whorls and darker siphonal region with oblique view',
+ 'abalone':'flattened ear-shaped shell with actual open respiratory perforations in the upper mesh, concentric ridges and iridescent inner foot',
+ 'comb_jelly':'ovoid comb jelly with eight meridional iridescent comb rows and two long looping tentacles with branched tentilla',
+ 'portuguese_manowar':'purple inflated asymmetric gas float with raised sail crest and long blue-pink helical tentacles hanging underneath',
+ 'sea_angel':'bare pelagic pteropod with tapering body, bright orange visceral core, broad wing-like parapodia and paired head lobes',
+ 'sea_butterfly':'shelled pelagic pteropod with small coiled translucent amber shell and two broad separate swimming lobes',
+ 'blue_dragon':'slender silver-blue nudibranch with three progressively smaller paired branched ceratal fans and tapered tail',
+ 'limpet':'strongly ribbed low conical shell with off-centre apex, thick striped mantle edge and broad grazing foot',
+ 'razor_clam':'two long narrow open brown valves in a V configuration, exposed pale muscular foot and paired siphons',
+}
+_MARINE_LAST_ART={
+ 'oyster':('5C776D','C8B98E','925A64'),'conch':('CA7549','DBA47A','954954'),
+ 'whelk':('A56035','D39B55','634537'),'abalone':('347D82','9C70AD','C1AB61'),
+ 'comb_jelly':('307BA9','8A5CB3','DBB75C'),'portuguese_manowar':('7A4BAB','319AB3','C95E97'),

```
