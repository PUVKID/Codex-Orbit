# Full comparison

[Index](README.md) · [Previous](part-019.md) · [Next](part-021.md)

```diff
+                for r in (9,17):
+                    for s in (-1,1):tube([(r*math.cos(a),1,r*math.sin(a)),((r+5)*math.cos(a+s*.25),1,(r+5)*math.sin(a+s*.25))],.5,brown)
+            for r in (8,17,25):ring((0,1,0),r,.4,brown)
+        elif kind=='cut_paper':
+            # A perforated flag is built from strips so holes are empty, not painted.
+            for x in (-30,30):block((x,0,0),(2,38,.6))
+            for y in (-19,19):block((0,y,0),(62,2,.6))
+            for x in range(-24,25,8):block((x,0,0),(2,35,.6))
+            for y in range(-12,13,8):block((0,y,0),(60,2,.6))
+            for s in (-1,1):
+                ring((s*12,0,0),8,.7,color,'z')
+            tilt=False
+        else:
+            block((0,0,0),(43 if kind!='stamped_cookie' else 27,2 if kind in ('perforated','stamped_cookie') else 17,43 if kind!='stamped_cookie' else 51))
+            if kind=='perforated':
+                for x in range(-18,19,5):
+                    for z in range(-18,19,5):ball((x,1.1,z),(.65,.2,.65),brown)
+            elif kind=='stamped_cookie':
+                block((0,2,0),(12,2,18),brown)
+                for q in range(4):a=q*math.pi/2;tube([(0,3,-4),(13*math.cos(a),3,13*math.sin(a)-4)],1.2,brown)
+                prof([(0,2),(7,2),(5,7),(0,7)],(0,0,15),brown)
+            else:flakes(9,20,20,90,white)
+    elif kind in ('triangle_cookie','star_pie','molded_cookie','sealed_half','date_spiral','pleated_peak','crimped_half'):
+        if kind=='triangle_cookie':
+            ball((0,0,0),(22,2,22));ball((0,2,0),(12,1,12),brown)
+            for q in range(3):a=q*math.tau/3;tube([(22*math.cos(a),2,22*math.sin(a)),(17*math.cos(a+1),5,17*math.sin(a+1)),(22*math.cos(a+2),2,22*math.sin(a+2))],4)
+        elif kind=='star_pie':
+            prof([(0,-8),(16,-8),(21,4),(19,6),(16,4),(0,4)]);ball((0,4,0),(17,.6,17),brown)
+            for q in range(5):a=q*math.tau/5;tube([(0,6,0),(15*math.cos(a),6,15*math.sin(a)),(6*math.cos(a+.6),6,6*math.sin(a+.6))],2.4)
+        elif kind=='molded_cookie':
+            prof([(0,-7),(17,-7),(22,0),(16,9),(0,10)])
+            for q in range(12):a=q*math.tau/12;tube([(19*math.cos(a),0,19*math.sin(a)),(7*math.cos(a),9,7*math.sin(a))],.7,brown)
+            ring((0,10,0),6,.6,brown)
+        elif kind=='date_spiral':
+            prof([(0,-6),(24,-6),(24,6),(0,6)])
+            tube([(r*math.cos(a),6.5,r*math.sin(a)) for a in np.linspace(0,math.tau*3,100) for r in [a*1.1]],1.2,brown)
+            for q in range(12):a=q*math.tau/12;ball((23*math.cos(a),3,23*math.sin(a)),(.7,1,.7),brown)
+        elif kind=='pleated_peak':
+            prof([(0,-24),(21,-24),(20,-13),(15,1),(6,20),(0,29)],t=white)
+            for q in range(13):a=q*math.tau/13;tube([(19*math.cos(a),-22,19*math.sin(a)),(15*math.cos(a),0,15*math.sin(a)),(1*math.cos(a),27,1*math.sin(a))],1,white)
+            tilt=False
+        else:
+            ball((0,-1,0),(26,8,14))
+            for q in range(14):a=q*math.pi/13;tube([(25*math.cos(a),0,14*math.sin(a)),(24*math.cos(a+.08),3,13*math.sin(a+.08))],1.2,brown)
+            if kind=='sealed_half':ball((0,2,12),(15,4,3),white);flakes(6,14,4,20,green)
+            else:tube([(-24,4,-5),(0,9,-7),(24,4,-5)],1.5,brown)
+    elif kind in ('jam_donut','iced_donut','grain_ball','shreds'):
+        if kind=='shreds':
+            for j in range(70):a=j*2.4;r=22*math.sqrt(j/70);tube([(r*math.cos(a)-5,j%4,r*math.sin(a)-4),(r*math.cos(a)+6,j%4+1,r*math.sin(a)+4)],.7)
+        elif kind=='grain_ball':
+            ball((0,0,0),(21,21,21))
+            for j in range(170):yy=1-2*(j+.5)/170;a=j*2.4;r=math.sqrt(1-yy*yy);ball((21*r*math.cos(a),21*yy,21*r*math.sin(a)),(1.8,1.8,1.8))
+            for j in range(4):ball((-5+j*3,20,0),(1,.7,4),green)
+        else:
+            ball((0,0,0),(24,13,24));ring((0,-2,0),23,1.3,white)
+            if kind=='iced_donut':ball((0,11,0),(21,2,21),white);flakes(13,18,18,25,brown)
+            else:ball((0,0,23),(3,2,1.5),red);flakes(13,18,18,45,white)
+            if k=='krapfen':tube([(-10,11,-14),(0,14,0),(12,11,13)],1,white)
+    elif kind in ('dome_loaf','star_tower','pudding','crown_cake','bone_bread','dove_bread','marzipan_balls','cross_bun','tall_iced','coin_cake','oval_ring','fruit_loaf','ring_tower','log_cake'):
+        if kind=='star_tower':
+            # Star cross section tapers with height; creases remain visible on all sides.
+            verts=[];ix=[]
+            for j in range(13):
+                y=-28+j*4.5;r=25-j*1.1
+                for q in range(17):a=q*math.tau/16;rr=r*(1 if q%2==0 else .6);verts.append((rr*math.cos(a),y,rr*math.sin(a),math.cos(a),.2,math.sin(a)))
+            for j in range(12):
+                for q in range(16):a=j*17+q;b=a+17;ix.extend((a,b,a+1,a+1,b,b+1))
+            add((np.array(verts,dtype='f4'),np.array(ix,dtype='u4')));tilt=False
+        elif kind=='ring_tower':
+            for j in range(12):ring((0,-29+j*4.5,0),24-j*1.6,2);ring((0,-27+j*4.5,0),24-j*1.6,.35,white)
+            tilt=False
+        elif kind=='dome_loaf':
+            prof([(0,-28),(22,-28),(22,7),(20,18),(11,26),(0,28)])
+            for q in range(20):a=q*math.tau/20;tube([(22*math.cos(a),-27,22*math.sin(a)),(22*math.cos(a),5,22*math.sin(a))],.4,brown)
+            flakes(22,13,13,30,brown);tilt=False
+        elif kind=='log_cake':
+            add(lathe([(0,-27),(15,-27),(15,27),(0,27)],24),angle=math.pi/2)
+            for q in range(15):a=q*math.tau/15;tube([(-26+j*3,15*math.cos(a)+math.sin(j)*.5,15*math.sin(a)) for j in range(18)],.6,brown)
+            tube([(28,r*math.cos(a),r*math.sin(a)) for a in np.linspace(0,math.tau*2,80) for r in [a]],.8,white);tilt=False
+        elif kind in ('crown_cake','oval_ring'):
+            if kind=='oval_ring':tube([(29*math.cos(a),0,17*math.sin(a)) for a in np.linspace(0,math.tau,70)],7,color,True)
+            else:
+                for s in (-1,1):tube([((19+s*2*math.sin(6*a))*math.cos(a),s*2*math.cos(a*6),(19+s*2*math.sin(6*a))*math.sin(a)) for a in np.linspace(0,math.tau,90)],5,color,True)
+            for q in range(8):a=q*math.tau/8;block(((29 if kind=='oval_ring' else 20)*math.cos(a),6,(17 if kind=='oval_ring' else 20)*math.sin(a)),(5,1,8),white if q%2 else red,a)
+        elif kind=='fruit_loaf':
+            block((0,-5,0),(35,25,44));ball((0,9,-6),(17,9,17));block((0,-3,23),(34,24,1),white)
+            for j in range(25):a=j*2.4;r=math.sqrt(j/25);ball((14*r*math.cos(a),-3+10*r*math.sin(a),24),(1,1,1),brown)
+        elif kind=='tall_iced':
+            prof([(0,-29),(18,-29),(18,22),(15,28),(0,29)])
+            ball((0,27,0),(19,3,19),white)
+            for q in range(12):a=q*math.tau/12;tube([(17*math.cos(a),27,17*math.sin(a)),(18*math.cos(a),19-q%3*3,18*math.sin(a))],1,white)
+            flakes(30,14,14,30,red);tilt=False
+        elif kind=='pudding':
+            prof([(0,-18),(25,-18),(24,-5),(18,14),(0,22)],t=brown);ball((0,20,0),(17,3,17),white)
+            for q in range(7):a=q*math.tau/7;tube([(14*math.cos(a),21,14*math.sin(a)),(19*math.cos(a),8+q%3,19*math.sin(a))],1.8,white)
+        else:
+            prof([(0,-13),(25,-13),(25,4),(21,11),(0,13)])
+            if kind=='bone_bread':
+                for s in (-1,1):
+                    tube([(-18,13,s*-18),(0,19,0),(18,13,s*18)],2,white)
+                    for x in (-15,15):ball((x,16,s*x),(4,3,4),white)
+                ball((0,23,0),(5,5,5))
+            elif kind=='dove_bread':
+                for s in (-1,1):ball((s*23,0,0),(12,8,16));ball((0,5,-25),(9,7,14));flakes(13,20,20,60,brown)
+            elif kind=='marzipan_balls':
+                prof([(0,13),(24,13),(24,15),(0,15)],t=white)
+                for q in range(11):a=q*math.tau/11;ball((21*math.cos(a),19,21*math.sin(a)),(3.3,3.3,3.3),white)
+            elif kind=='cross_bun':
+                tube([(-21,9,0),(0,15,0),(21,9,0)],1.7,white);tube([(0,9,-21),(0,15,0),(0,9,21)],1.7,white)
+            elif kind=='coin_cake':
+                for q in range(12):a=q*math.tau/12;tube([(4*math.cos(a),13,4*math.sin(a)),(21*math.cos(a),10,21*math.sin(a))],.5,brown)
+                ball((0,-3,25),(4,4,.8),gold)
+    elif kind in ('spiral_fry','loop_flower','lattice_disk','bow_fritter','heart_cookie'):
+        if kind=='spiral_fry':
+            tube([(r*math.cos(t)+3*math.sin(t*3),math.sin(t*2),r*math.sin(t)) for t in np.linspace(0,math.tau*4,150) for r in [4+t*.8]],1.8)
+        elif kind=='loop_flower':
+            ring((0,0,0),9,2)
+            for q in range(10):a=q*math.tau/10;ring((17*math.cos(a),0,17*math.sin(a)),6,1.7)
+        elif kind=='lattice_disk':
+            for r in (8,13,18,23,27):ring((0,0,0),r,.7)
+            for q in range(36):a=q*math.tau/36;tube([(r*math.cos(a+.05*math.sin(r)),math.sin(r)*.5,r*math.sin(a+.05*math.sin(r))) for r in np.linspace(8,27,20)],.6)
+        elif kind=='bow_fritter':
+            for s in (-1,1):
+                tube([(0,0,0),(s*10,2,-12),(s*24,0,-8),(s*25,-1,7),(s*12,-2,14),(0,0,0)],2.5)
+            tube([(-5,-3,-6),(0,4,0),(5,-3,6)],3)
+        else:
+            # A real heart outline, filled with shrinking parallel contours.
+            for scale in np.linspace(.04,1,16):
+                tube([(scale*1.5*16*math.sin(t)**3,0,scale*(-1.4)*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0,math.tau,65)],.9,color,True)
+            tube([(1.4*16*math.sin(t)**3,1.5,-1.3*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0,math.tau,65)],.7,white,True)
+    elif kind in ('leaf_rice','folded_leaf','leaf_spindle','stacked_mochi'):
+        if kind=='leaf_rice':
+            ball((0,0,0),(18,11,26));blade((-20,-11,-3),-.7,16,46,green)
+            for j in range(100):a=j*2.4;r=math.sqrt(j/100);ball((15*r*math.cos(a),9,22*r*math.sin(a)),(1,.8,1.5),white)
+        elif kind=='folded_leaf':
+            ball((0,2,0),(24,5,19),white);ball((0,8,-8),(24,4,11),white)
+            for s in (-1,1):blade((s*4,-5,-20),s*.5,13,42,green)
+            tube([(0,-5,-25),(0,5,25)],.6,brown)
+        elif kind=='leaf_spindle':
+            prof([(0,-33),(3,-28),(8,-10),(7,13),(2,30),(0,34)],t=green)
+            for q in range(8):ring((0,-25+q*7,0),5+2*math.sin(q*.5),.55,white)
+            tube([(0,30,0),(5,38,0),(9,35,0)],.6,white);tilt=False
+        else:
+            for y,r,h in ((-16,26,9),(1,19,7)):ball((0,y,0),(r,h,r),white)
+            ball((0,17,0),(8,7,8),(.74,.31,.05));blade((0,22,0),-.8,3,10,green);tilt=False
+    elif kind in ('seven_lamp','nine_lamp','wreath','orange_candle'):
+        tilt=False
+        if kind in ('seven_lamp','nine_lamp'):
+            count=3 if kind=='seven_lamp' else 4;prof([(0,-32),(16,-32),(16,-29),(5,-26),(3,-25),(0,-25)])
+            tube([(0,-28,0),(0,30 if kind=='nine_lamp' else 23,0)],1.7)
+            for j in range(1,count+1):
+                for s in (-1,1):tube([(0,-12+j*3,0),(s*j*6,-9+j*3,0),(s*j*7,5,0),(s*j*7,22,0)],1.4)
+            for j in range(-count,count+1):
+                y=30 if j==0 and kind=='nine_lamp' else 22;prof([(0,0),(3,0),(3,3),(0,3)],(j*7,y,0));flame((j*7,y+6,0))
+        elif kind=='wreath':
+            ring((0,-12,0),23,4,green)
+            for q in range(28):a=q*math.tau/28;blade((23*math.cos(a),-12,23*math.sin(a)),a,2,8,green)
+            for q in range(4):a=q*math.tau/4;prof([(0,0),(3,0),(3,24),(0,24)],(18*math.cos(a),-10,18*math.sin(a)),white);flame((18*math.cos(a),18,18*math.sin(a)))
+        else:
+            ball((0,-8,0),(22,22,22));ring((0,-8,0),22,2,red)
+            prof([(0,0),(2,0),(2,24),(0,24)],(0,11,0),white);flame((0,39,0))
+            for q in range(4):a=q*math.tau/4;tube([(0,0,0),(31*math.cos(a),5,31*math.sin(a))],.6,white);ball((31*math.cos(a),5,31*math.sin(a)),(3,3,3),red)
+    elif kind in ('spinning_top','bamboo_cut','sacred_rope','sugar_skull','banana_float','sacred_thread','powder_pattern','leaf_garland','ceremonial_paddle','ritual_arrow','amulet','cord_knot','bamboo_rake'):
+        tilt=False
+        if kind=='spinning_top':
+            block((0,2,0),(28,28,28));prof([(0,-30),(14,-12),(0,-12)]);tube([(0,16,0),(0,34,0)],2.3)
+            for s in (-1,1):tube([(s*7,7,14.5),(s*7,-4,14.5),(s*3,-4,14.5)],.8,brown)
+        elif kind=='bamboo_cut':
+            for j in range(3):
+                x=(j-1)*11;h=[20,35,27][j];mesh=lathe([(0,-29),(5,-29),(5,h),(4,h),(4,-24),(0,-24)],24);v,ii=mesh;v[:,1]+=np.where(v[:,1]>h-1,v[:,0]*.7,0);add((v,ii),(x,0,0),green)
+                for y in range(-24,h,10):ring((x,y,0),5.2,.5,brown)
+            prof([(0,-33),(22,-33),(22,-23),(0,-23)],t=brown)
+            for j in range(6):blade((j*4-10,-23,-4),(j-2.5)*.4,1,24,green)
+        elif kind=='sacred_rope':
+            for s in (-1,1):tube([(x,9+1.6*math.sin(x*.7+s),s*1.6*math.cos(x*.7)) for x in np.linspace(-32,32,90)],2.3)
+            for x in (-20,-7,7,20):zigzag(x,5,3,25)
+        elif kind=='sugar_skull':
+            ball((0,9,0),(22,23,13),white);block((0,-15,0),(27,17,19),white)
+            for s in (-1,1):ball((s*9,10,12),(6,7,1.8),dark);ring((s*9,10,13),7,.8,color,'z')
+            ball((0,0,13),(2,4,1),dark)
+            for q in range(7):block((-12+q*4,-15,10),(2,7,1),brown)
+        elif kind=='banana_float':
+            ring((0,-15,0),22,4,green)
+            for q in range(12):a=q*math.tau/12;blade((19*math.cos(a),-17,19*math.sin(a)),math.sin(a)*.3,4,24,green)
+            prof([(0,-18),(18,-18),(18,-13),(0,-13)],t=brown)
+            prof([(0,-13),(2,-13),(2,23),(0,23)],t=white);flame((0,28,0))
+        elif kind=='sacred_thread':
+            for s in (-1,1):
+                for q in range(3):tube([(s*x,-3+1.3*math.sin(x*.7+q),q*.5) for x in np.linspace(9,36,60)],.55,red)
+            prof([(0,-3),(10,-3),(12,0),(10,3),(0,3)],t=color)
+            ring((0,0,4),8,.8,gold,'z');ball((0,0,5),(3,3,1),red)
+        elif kind=='powder_pattern':
+            for q in range(8):a=q*math.tau/8;ring((14*math.cos(a),0,14*math.sin(a)),12,.8,color if q%2 else red)
+            for q in range(8):a=q*math.tau/8;tube([(0,1,0),(20*math.cos(a),1,20*math.sin(a))],1,white)
+            tilt=True
+        elif kind=='leaf_garland':
+            tube([(-34,22,0),(0,13,0),(34,22,0)],1,brown)
+            for j in range(9):x=(j-4)*7;y=13+abs(x)*.25;blade((x,y,0),math.pi+(j-4)*.05,3,23,green)
+        elif kind=='ceremonial_paddle':
+            block((0,-24,0),(8,24,3),brown);block((0,8,0),(27,39,4),brown)
+            for q in range(6):blade((0,6,3),q*math.tau/6,4,17,color)
+            ball((0,6,5),(4,4,2),gold)
+        elif kind=='ritual_arrow':
+            tube([(0,-37,0),(0,35,0)],.8,brown)
+            for j in range(5):
+                for s in (-1,1):blade((0,12+j*3,0),s*.7,2,11,white)
+            zigzag(6,7,1,22)
+        elif kind=='amulet':
+            block((0,-7,0),(27,36,8));tube([(-13,12,4),(0,23,4),(13,12,4)],1.2,gold)
+            tube([(-5,23,0),(-9,32,0),(0,38,0),(9,32,0),(5,23,0)],.7,gold)
+            for q in range(3):block((0,1-q*7,4.5),(8,2,.5),gold)
+        elif kind=='cord_knot':
+            for q in range(5):
+                a=q*.7
+                tube([(-31,-12+q,0),(-12,8+q,a),(0,-4+q,3),(17,13+q,a),(23,2+q,0),(0,-13+q,-2),(-23,2+q,0),(-17,13+q,-a),(0,-4+q,-3),(12,8+q,-a),(31,-12+q,0)],.6,red if q%2 else gold)
+        else:
+            tube([(0,-37,0),(0,2,0)],2,brown)
+            for j in range(11):x=(j-5)*5;tube([(0,-4,0),(x,9,0),(x,29-abs(j-5),5)],.8)
+            tube([(-26,11,0),(0,6,0),(26,11,0)],1.2,brown);ball((0,6,5),(9,12,4),gold)
+    else:raise KeyError(k)
+    if tilt:
+        m=rotation((1,0,0),.70)
+        for i,((v,ix),t,me,ro) in enumerate(p):v=v.copy();v[:,:3]=v[:,:3]@m.T;v[:,3:]=v[:,3:]@m.T;p[i]=((v,ix),t,me,ro)
+    return p
+
+# Unsupported regional festivals deliberately have no broad surrogate event tag.
+# In particular, Jewish and Eid food is not relabeled as East Asian Lunar New Year.
+_EVENT_OVERRIDES={
+    'challah':[], 'matzah':[], 'hamantaschen':[], 'rugelach':[], 'babka':[],
+    'king_cake':[], 'rosca_de_reyes':[], 'maamoul':['crescent'], 'qatayef':['crescent'], 'kleicha':['crescent'],
+    'pan_de_muerto':[], 'colomba_pasquale':[], 'simnel_cake':[], 'hot_cross_bun':[], 'kulich':[],
+    'sakuramochi':[], 'paczki':[], 'krapfen':[], 'faworki':[],
+    'ofrenda_sugar_skull':[], 'papel_picado':[], 'krathong':[], 'rakhri':[], 'kumade':[], 'parkin':[],
+}
+EVENT_KINDS=MappingProxyType({k:_EVENT_OVERRIDES.get(k,[event]) for k,n,c,kind,event,feature in _FESTIVE_DATA})
--- before/src/decade_botanical_b02_46.py
+++ after/src/decade_botanical_b02_46.py
@@ -0,0 +1,926 @@
+"""Second authored botanical/food batch. Topic identities are independent of dates.
+All geometry is triangulated, finite and repaired to unit nonzero normals before use.
+"""
+import math
+from types import MappingProxyType
+from calendar_catalog import ObjectSpec
+
+# key | Korean name | color | construction | a | b | c | identifying structure
+_ROWS='''
+hepatica|노루귀|C7A5C8|single|8|6|17|솜털 줄기 위 여덟 타원 꽃잎과 흰 수술
+pulmonaria|폐병초|B49FCB|forked|5|4|12|갈라진 꽃대의 다섯 갈래 작은 통꽃
+primula|앵초|D3A2BC|umbel|5|5|13|한 줄기 끝 방사형 꽃자루와 오목한 다섯 꽃잎
+adonis|복수초|D9C06B|single|16|3|23|가늘게 갈라진 잎 위 많은 광택 꽃잎
+eranthis|너도바람꽃|D6CA86|collar|6|6|18|짧은 꽃대와 꽃 바로 아래 바퀴 모양 잎
+trillium|연영초|DED9C3|triple|3|10|25|세 장의 넓은 잎 위 세 장의 꽃잎
+uvularia|우불라리아|D7C797|pendant|6|3|23|줄기 끝에 아래로 늘어진 꼬인 여섯 화피
+erythronium|얼레지|C3A1C3|reflex|6|4|26|뒤로 크게 젖혀진 여섯 화피와 긴 수술
+fritillaria|패모|B6A185|checkbell|6|5|18|네모 무늬의 아래를 향한 하나의 큰 종꽃
+leucocoryne|레우코코리네|C3BDDA|longstar|6|3|19|아주 긴 관 끝에 펼친 여섯 좁은 별꽃잎
+camassia|카마시아|A4B1D4|spike|6|3|15|긴 꽃대에 떨어져 피는 여섯 갈래 별꽃
+sparaxis|스파락시스|D5B072|marked|6|7|22|중앙의 어두운 삼각 무늬와 여섯 넓은 꽃잎
+ixia|익시아|D4B2BD|spike|6|5|11|가는 꽃대 양쪽에 달린 작은 잔 모양 꽃
+tigridia|티그리디아|D2A26E|tiger|3|12|27|큰 바깥 세 꽃잎과 얼룩진 작은 안쪽 세 꽃잎
+watsonia|왓소니아|CC9AA6|forkedspike|6|3|13|갈라지는 꽃대의 한쪽에 열린 관꽃
+verbena|버베나|C899BC|flatcluster|5|3|7|평평한 산방형 머리의 작은 다섯 갈래 꽃
+lantana|란타나|D4AE79|headcluster|4|3|8|거친 마주난 잎과 돔 모양의 네 갈래 통꽃 무리
+pentas|펜타스|CC9CAC|flatcluster|5|2|11|긴 통 끝의 뾰족한 다섯 갈래 꽃이 모인 머리
+nemesia|네메시아|D1C3AE|bilabiate|4|6|15|큰 아랫입술과 네 갈래의 작은 윗입술
+diascia|디아스키아|CF9EAD|twospur|5|5|14|넓은 아랫꽃잎 뒤쪽에 나란한 두 꿀주머니
+torenia|토레니아|AAA0CA|wishbone|4|6|17|투톤 입술형 통꽃 안의 활처럼 굽은 수술
+bacopa|바코파|DCD9C8|creeping|5|5|12|낮게 퍼지는 육질 줄기의 다섯 둥근 꽃잎
+osteospermum|오스테오스페르뭄|C8B9D2|spoonray|14|2|25|중간이 잘록한 숟가락형 방사 꽃잎과 짙은 눈
+calceolaria|칼세올라리아|D6BD78|pouch|2|12|22|아래쪽이 크게 부푼 속 빈 주머니형 꽃
+cleome|풍접초|CAA8C3|spider|4|5|19|위쪽 네 꽃잎 아래 매우 길게 뻗는 수술
+corydalis|현호색|AAA6CC|spurcluster|4|5|13|한쪽으로 긴 꿀주머니가 뻗은 입술형 꽃
+corylopsis|히어리|D5C588|hangingchain|5|4|9|짧은 가지 아래 사슬처럼 늘어진 작은 종꽃
+stachyurus|통조화|C7C99F|beadchain|4|3|8|수평 가지 아래 긴 줄로 늘어진 구슬 꽃차례
+dicentra_cucullaria|디켄트라 쿠쿨라리아|DCDAC5|breeches|2|7|14|바지의 두 다리처럼 갈라져 매달린 흰 꽃
+parnassia|물매화|DDD9C5|fringedstar|5|8|22|다섯 흰 꽃잎 사이 갈라진 선형 헛수술
+abelia|아벨리아|D4C5C0|pairedtubes|5|4|11|작은 마주난 잎 사이 한 쌍의 깔때기 꽃
+weigela|병꽃나무꽃|CDA6B6|branchbells|5|5|14|아치형 가지 마디에서 옆으로 열린 큰 통꽃
+deutzia|말발도리꽃|DDD6C7|doublepanicle|5|5|12|두 갈래 가지 끝에 모인 끝이 뾰족한 흰 꽃
+philadelphus|고광나무꽃|DDD5B6|fourbowl|4|10|22|넓은 네 꽃잎 안 촘촘히 모인 긴 수술
+kerria|황매화|D5BD6B|single|5|10|24|가는 녹색 가지 위 넓고 주름진 다섯 꽃잎
+chaenomeles|명자나무꽃|D19C9E|woodflower|5|8|20|목질 가지에 짧은 자루로 붙는 오목한 꽃
+spiraea|조팝나무꽃|DDD8C4|corymb|5|2|6|휘어진 가는 가지를 따라 작은 흰 꽃이 빽빽한 산방
+exochorda|가침박달꽃|DDD8C6|raceme|5|9|23|곧은 총상 꽃대에 붙는 큰 둥근 흰 꽃
+ceanothus|세아노서스|AAB9D4|tinybranch|5|1|4|아주 작은 꽃이 갈라진 원추 꽃차례를 채움
+skimmia|스키미아꽃|D2C7BD|budpanicle|4|2|6|두꺼운 잎 위 짧고 빽빽한 작은 십자꽃
+ackee|아키|CBA57B|splitfruit|3|22|24|세 갈래로 갈라진 붉은 껍질과 검은 씨
+bael|벨 열매|B9AD79|hardcut|8|24|23|단단한 둥근 껍질의 방사형 과육 방
+medlar|메들라|AF9976|openeye|5|21|18|납작한 열매 끝의 크게 열린 꽃받침 구멍
+loquat|비파 열매|D2B173|clusterfruit|3|11|17|큰 씨를 품은 타원 열매가 짧은 가지에 모임
+salak|살라크|A68A6A|snakefruit|18|20|25|물방울형 껍질 전체의 겹친 뱀비늘 무늬
+santol|산톨|BFA77B|segmentedcut|5|23|21|두꺼운 껍질 안 다섯 흰 과육 덩어리
+langsat|랑삿|C4B387|peelcluster|6|8|11|긴 가지에 붙은 작은 열매와 투명한 갈래 과육
+jabuticaba|자보티카바|8C8090|trunkfruit|11|6|7|짧은 나무줄기에 직접 붙은 둥근 열매
+sapodilla|사포딜라|B59B77|blackseeds|5|22|24|갈색 과육 중앙의 길고 검은 여러 씨
+mamey_sapote|마메이사포테|C39370|giantseed|1|24|31|긴 타원 껍질 안 하나의 크고 윤기 나는 씨
+abiu|아비우|D2BD7E|pointfruit|2|22|25|끝에 작은 젖꼭지 모양 돌출과 긴 씨
+canistel|카니스텔|D0B567|eggfruit|1|19|29|한쪽 끝이 뾰족한 달걀형과 진한 노른자색 과육
+lucuma|루쿠마|B6AC79|lobeseed|2|23|21|둥근 열매를 가른 단면의 두 큰 갈색 씨
+feijoa|페이조아|A5B48C|flowerend|4|15|26|긴 녹색 타원 아래 넓게 벌어진 마른 꽃받침
+pepino|페피노|CDBF95|stripedoval|7|22|26|타원 껍질의 굽은 세로 띠와 작은 중앙 씨방
+tamarillo|타마릴로|BF8D78|twoseedrooms|2|17|28|길쭉한 열매의 두 개 씨방에 든 작은 씨
+horned_melon|키와노|CBB86D|horned|12|22|28|긴 타원 몸체에서 떨어져 솟은 굵은 뿔
+finger_lime|핑거라임|A7AD7A|citruspearls|40|7|30|가는 원통 껍질 속 낱낱이 분리된 구슬 과육
+buddhas_hand|불수감|D3C478|fingers|9|4|27|하나의 밑동에서 갈라져 굽은 긴 손가락 열매
+rose_apple|장미사과|C6BA83|hollowbell|4|22|25|아래로 넓어지는 종형 열매와 빈 중심 구멍
+bilimbi|빌림비|AAB87D|ridgedcluster|6|8|23|긴 나무줄기에 직접 매달린 각진 오이형 열매
+ambarella|암바렐라|B8B67B|fibrousstone|1|22|26|단단한 타원 열매 중앙의 가시 섬유질 씨
+sea_buckthorn|산자나무 열매|D2AB66|berrybranch|18|4|6|좁은 잎을 가진 가지를 감싸는 작은 타원 열매
+blackcurrant|블랙커런트|8C8292|hangingberries|9|6|7|긴 가는 자루를 따라 늘어진 작은 열매와 별 꽃받침
+redcurrant|레드커런트|BA8B83|hangingberries|13|4|5|투명한 작은 열매가 느슨한 긴 총상으로 늘어짐
+gooseberry|구스베리|B8B887|ribbedberry|8|20|23|투명한 타원 껍질의 가는 세로 맥과 긴 마른 꽃끝
+saskatoon|준베리|9F91A3|crowncluster|5|8|10|짧게 갈라진 가지의 왕관 꽃받침 열매
+hawthorn|산사 열매|B58D7C|crowncluster|9|6|8|가는 자루의 작은 둥근 열매와 크게 패인 꽃자리
+mulberry_fruit|오디|92819C|longdrupe|45|6|30|긴 원통형으로 모인 조밀한 작은 핵과
+cloudberry|클라우드베리|C4AD7A|fewdrupe|9|8|13|적은 수의 크고 투명한 알갱이가 모인 열매
+lingonberry|링곤베리|B58E80|leafberry|7|6|7|작고 두꺼운 타원 잎 사이 끝에 모인 열매
+cranberry|크랜베리|B68A82|trailingberry|5|8|10|가는 덩굴에 긴 자루로 떨어져 달린 타원 열매
+pine_nut|잣|CEC39D|longseed|1|8|29|위아래가 뾰족하고 한쪽 면이 납작한 긴 씨
+candlenut|쿠쿠이 열매|B9A47E|roughnut|13|22|22|거친 단단한 구형 껍질과 갈라진 단면
+pili_nut|필리너트|BAA17B|triangularnut|3|12|29|세 능선이 뚜렷한 긴 삼각 뿔 견과
+kola_nut|콜라너트|B89A83|lobednut|5|13|22|별처럼 벌어진 두꺼운 껍질 속 큰 둥근 씨
+areca_nut|빈랑 열매|BEA57F|marblednut|13|20|24|세로 섬유 껍질 속 빽빽한 대리석 무늬 씨
+nutmeg|육두구|B7A17D|lacenut|14|19|24|타원 씨를 두르는 갈라진 붉은 그물 가종피
+tonka_bean|통카빈|9E8B70|wrinkledbean|11|10|29|납작하게 굽은 긴 씨의 깊은 세로 주름
+coco_de_mer|코코드메르|AF9A7D|doublenut|2|17|28|두 개의 큰 둔덕이 붙고 중앙 골이 깊은 야자 씨
+lotus_seed|연자육|D1C6A0|embryoseed|1|18|23|한쪽에 작은 구멍이 난 타원 씨와 내부 초록 배아
+ginkgo_seed|은행 열매 씨|D3C69D|ridgednut|3|15|25|얇은 단단한 껍질과 세로로 뻗은 능선
+water_caltrop|마름 열매|A89A7E|hornnut|2|24|12|가운데 몸체 양옆으로 휘어 뻗은 두 뿔
+foxnut|가시연 씨|D0C5A4|poppedseed|7|20|20|터져 나와 불규칙한 흰 면이 있는 둥근 씨
+sunflower_seed|해바라기 씨|B1A68A|stripeseed|7|12|29|끝이 뾰족한 납작 씨의 긴 줄무늬
+pumpkin_seed|호박씨|B9BE8C|flatseed|1|18|29|납작한 타원 씨의 솟은 가장자리 테두리
+sesame_capsule|참깨 꼬투리|B8AF87|splitcapsule|4|10|28|네 칸으로 세로 갈라진 긴 씨주머니
+flax_capsule|아마 씨방|B6AA85|fivecapsule|5|19|20|끝이 뾰족한 다섯 방의 둥근 마른 삭과
+castor_capsule|피마자 씨방|AEA286|spinycapsule|3|17|22|세 방이 붙은 가시투성이 열매
+coffee_bean|커피콩|AF9277|creasebean|1|17|25|평평한 안쪽 면 중앙의 굽은 깊은 홈
+cacao_bean|카카오빈|B09A7B|almondbean|9|16|25|통통한 납작 타원 씨의 불규칙한 미세 주름
+gu arana_seed|과라나 열매|C2AD9B|eye_capsule|3|14|20|세 갈래 껍질 속 흰 과육과 검은 둥근 씨
+cardamom_pod|카다멈|B5BA8C|triangularpod|3|13|28|세 갈래의 얇은 타원 껍질과 작은 검은 씨
+star_anise|팔각|B09A7A|star_capsules|8|6|23|여덟 배 모양 씨방이 방사형으로 붙은 별
+sacha_inchi|사차인치|B0A582|star_nut|5|13|24|다섯 뾰족한 방이 부푼 별 모양 견과 껍질
+moringa_seed|모링가 씨|C8BDA1|wingseed|3|12|24|둥근 씨 둘레에 붙은 세 장의 얇은 날개
+quinoa_panicle|퀴노아 이삭|B9B294|grain_panicle|70|2|4|갈라진 짧은 꽃대마다 모인 작은 원형 씨
+buckwheat_seed|메밀|B7A78B|tetra_seed|3|17|24|세 면과 뾰족한 꼭짓점이 드러난 삼각 씨
+pomegranate_aril|석류알|C09A90|jewel_aril|1|17|24|윗부분이 넓고 아랫끝이 좁은 반투명 과육 씨
+rice_grain|쌀알|D6CEB5|slendergrain|1|9|29|한쪽이 살짝 굽고 긴 세로 배면이 있는 낟알
+barley_grain|보리알|C8BE9D|creasegrain|2|13|27|가운데 깊은 홈과 양끝의 가는 까락 흔적
+maize_kernel|옥수수 낟알|CCBD81|flatkernel|1|20|22|윗면은 넓고 뿌리 쪽이 좁아지는 납작 낟알
+aloe_vera|알로에|A5B08A|tooth_rosette|12|5|34|두꺼운 육질 잎 양옆의 작은 톱니
+agave|용설란|A6B2A1|rigid_rosette|15|4|42|곧고 단단한 검 모양 잎과 끝의 긴 가시
+echeveria|에케베리아|B1B7A4|spoon_rosette|24|6|24|두꺼운 숟가락형 잎이 겹친 낮은 로제트
+haworthia|하월시아|A7B19D|zebra_rosette|13|4|28|삼각 육질 잎 뒷면의 가로 흰 융기
+lithops|리톱스|B0AA97|cleftpair|2|17|20|평평한 윗면이 갈라진 두 개의 돌 같은 잎
+saguaro|사와로선인장|A3AF8A|branchedcactus|6|8|38|세로 능선의 높은 줄기와 위로 꺾인 팔
+barrel_cactus|금호선인장|B6B78D|barrelcactus|21|22|25|둥근 통형 몸체의 깊은 능선과 방사 가시
+prickly_pear|백년초|A8B28C|padcactus|5|13|21|타원 납작 줄기가 마디로 연결된 선인장
+fishbone_cactus|생선뼈선인장|A5B18F|zigzagcactus|11|14|43|긴 납작 줄기 양옆의 깊은 물결 절개
+rhipsalis|립살리스|ADB592|hangingcactus|13|1|33|연필처럼 가는 원통 줄기가 갈라져 늘어짐
+baseball_plant|오베사|A9B099|ribball|8|22|23|잎 없이 둥근 몸체를 나누는 여덟 능선
+pony_tail_palm|덕구리란|B6B493|bottletrunk|19|2|39|부푼 밑동 위 긴 목과 아래로 휜 가는 잎
+air_plant|틸란드시아|BEC3AC|air_rosette|17|1|30|흙 없이 방사형으로 굽어 뻗은 좁은 잎
+spanish_moss|수염틸란드시아|B7BBA8|moss_hanging|24|1|37|얇고 꼬인 가지가 여러 가닥 길게 늘어짐
+resurrection_plant|부활초|A6AE8B|fernball|15|3|21|안으로 말리는 작은 잎가지가 모인 둥근 덩어리
+clubmoss|석송|A7B28B|club_stem|7|2|29|촘촘한 작은 잎의 갈라진 줄기 끝에 긴 포자낭수
+quillwort|물부추|B2BA95|quills|25|1|34|짧은 밑동에서 가늘고 곧은 잎이 빽빽한 부채
+welwitschia|웰위치아|B0B59B|two_ribbons|2|12|47|낮은 목질 밑동에서 길게 찢어져 뻗은 두 잎
+baobab_pod|바오바브 열매|B5A589|velvetpod|1|14|31|긴 자루 끝에 매달린 두꺼운 벨벳 타원 열매
+kapok_pod|케이폭 꼬투리|B9AA92|silkpod|5|13|31|긴 목질 껍질이 갈라져 드러난 솜 섬유
+sweetgum_ball|풍나무 열매|B2A287|spikedball|35|2|10|열린 씨방 구멍과 단단한 뾰족 돌기가 모인 공
+eucalyptus_capsule|유칼립투스 씨방|B8AF99|gumnut|4|20|22|두꺼운 항아리형 목질 씨방의 네 갈래 열린 입
+acacia_pod|아카시아 꼬투리|B6A587|coiledpod|6|3|28|길고 얇은 꼬투리가 여러 번 말린 나선
+wisteria_pod|등나무 꼬투리|B9AF93|velvetlegume|5|11|32|씨마다 부풀고 끝이 뾰족한 벨벳 꼬투리
+hakea_pod|하케아 열매|AAA18B|beakedpod|2|16|27|두꺼운 두 반쪽 끝이 부리처럼 굽은 목질 열매
+banksia_cone|뱅크시아 씨방|AC9B84|openfollicles|24|4|8|굵은 축 전체에 입처럼 벌어진 두꺼운 씨방
+sycamore_seed|플라타너스 수과|B9AD96|hairseed|1|10|24|가느다란 씨 밑동에 길게 난 털 다발
+ash_samara|물푸레나무 시과|BFB99F|singlewing|1|8|37|납작한 길쭉한 한 장의 날개와 아래 긴 씨
+elm_samara|느릅나무 시과|C6C5A4|roundwing|1|24|25|가운데 씨를 감싸는 얇은 원형 날개
+bladder_senna|방광덩굴 열매|C4BBA3|inflatedpod|2|21|31|얇은 막이 부푼 긴 타원 꼬투리
+ciabatta|치아바타|C6B58D|porous_loaf|15|22|31|납작한 긴 빵 안 불규칙하게 큰 기공
+pumpernickel|품퍼니켈|9E8B72|dense_loaf|30|23|30|짙고 촘촘한 사각 빵의 곡물 단면
+injera|인제라|C3B79A|porous_sheet|85|27|3|미세한 기공이 빽빽한 큰 얇은 발효 반죽
+lavash|라바시|CCBE9D|folded_sheet|3|23|35|아주 얇은 사각 빵이 느슨하게 접힌 층
+grissini|그리시니|C6B78E|bread_sticks|7|2|34|가늘고 길며 조금씩 굽은 단단한 빵 막대
+knackebrod|크네케브뢰드|B8AA89|crisp_wheel|35|27|3|중앙 구멍과 일정한 작은 압흔의 얇은 호밀 빵
+simit|시미트|C1AA7B|sesame_ring|95|21|5|두 줄을 꼬아 만든 고리 빵 표면의 많은 참깨
+pide|피데|C7B38B|boat_bread|7|16|31|길쭉한 배 모양으로 접은 빵 가장자리
+english_muffin|잉글리시머핀|CEBE9B|split_muffin|17|24|10|옆면이 갈라진 낮은 원통 빵과 거친 기공
+crumpet|크럼펫|CEC39F|hole_bread|38|25|8|윗면에 많은 깊은 세로 구멍이 난 두꺼운 빵
+arepa|아레파|D1C397|corn_disk|24|26|7|굵은 옥수수 결이 보이는 두꺼운 납작 빵
+cornbread|콘브레드|CFBD87|grain_wedge|40|24|13|삼각으로 잘린 거친 옥수수 빵
+mantou|만터우|D8D1B5|steamed_roll|4|21|28|매끈한 사각 원통형 찐빵의 감긴 단면
+fa_gao|파가오|D1C9AE|split_cup|4|23|25|높은 찐 쌀빵 꼭대기가 네 갈래로 크게 터짐
+appam|아팜|D4CBAF|lace_bowl|40|28|8|가운데가 두껍고 가장자리가 얇은 그릇형 빵
+idli|이들리|D8D3BC|rice_saucer|40|24|6|볼록한 타원 원반형 찐 쌀빵의 기공
+parotta|파로타|C8B990|flaky_spiral|16|27|5|가느다란 반죽 층이 여러 겹 감긴 납작 빵
+michetta|미케타|CAB992|segmented_roll|5|24|16|중앙 꼭지 둘레가 다섯 갈래로 갈라진 빈 빵
+bread_bowl|브레드볼|BFAA85|hollow_loaf|1|28|22|윗면을 도려낸 둥근 빵의 깊은 속 공간
+sfogliatella|스폴리아텔라|C3B08A|shell_layers|18|23|28|얇은 겹이 촘촘히 겹친 조개껍질형 페이스트리
+palmiers|팔미에|C2AC82|double_scroll|9|23|24|서로 반대로 말린 두 나선의 얇은 페이스트리
+kouign_amann|퀸아망|BDA47A|four_fold|4|25|16|네 모서리를 접어 올린 캐러멜 페이스트리
+canele|카눌레|A08A69|fluted_cup|12|19|26|깊은 세로 골과 움푹한 윗면의 높은 작은 과자
+pastel_de_nata|파스텔 드 나타|C5B387|custard_tart|18|24|12|여러 얇은 껍질 안 탄 점이 있는 커스터드
+linzer_cookie|린처쿠키|C8BA9A|cut_cookie|6|25|5|중앙 꽃 구멍으로 잼이 보이는 두 장의 비스킷
+stroopwafel|스트로프와플|BCA980|wafer_sandwich|8|27|4|촘촘한 다이아몬드 격자의 얇은 두 장 과자
+florentine|플로랑탱|BEAA86|nut_lace|42|25|3|얇은 캐러멜 막에 엉긴 아몬드 조각
+biscotti|비스코티|C4B28E|oblique_slice|17|11|30|비스듬한 긴 단면에 견과가 박힌 두 번 구운 과자
+tuille|튀일|CCBC9A|curved_wafer|9|24|20|기와처럼 둥글게 굽은 아주 얇은 과자
+ladyfinger|레이디핑거|CFC19E|finger_biscuit|22|9|31|길고 둥근 손가락형 비스킷과 설탕 표면
+amaretti|아마레티|C1AD89|cracked_cookie|13|23|16|불규칙한 깊은 균열이 난 둥근 아몬드 과자
+polvoron|폴보론|D0C5A9|pressed_powder|8|23|12|분가루처럼 부서지는 타원 압축 과자
+shortbread|쇼트브레드|D0C29F|forked_finger|14|11|29|넓고 낮은 직사각 과자와 규칙적인 포크 구멍
+galette_bretonne|브르타뉴 갈레트|C4B18B|crosshatch_disk|9|25|5|낮은 둥근 버터 과자 위 교차 칼집
+fortune_cookie|포춘쿠키|C9B68D|folded_cookie|2|25|22|반으로 접은 뒤 양끝을 구부린 속 빈 과자
+cigarette_cookie|시가렛쿠키|CDBE9A|wafer_tube|4|7|33|얇은 반죽을 여러 겹 감은 속 빈 긴 관
+jammie_wheel|잼 타르트|C9B992|jam_tart|12|24|10|물결 모양 가장자리 안 납작한 잼 표면
+rock_cake|록케이크|BCAE8C|rocky_scone|18|24|17|울퉁불퉁한 작은 봉우리와 건과일이 박힌 과자
+sachertorte|자허토르테|9F8770|glazed_wedge|3|25|18|삼각 초콜릿 케이크의 얇은 잼층과 매끈한 코팅
+dobos_torte|도보슈토르테|B49B78|caramel_fan|7|26|19|여러 크림층 위 부채꼴 캐러멜 판
+black_forest|블랙포레스트 케이크|B3A497|cherry_cake|3|25|22|짙은 시트와 크림 층 위 체리와 초콜릿 조각
+tiramisu|티라미수|B7A48A|powder_layers|4|25|19|사각 커피 시트 사이 두꺼운 크림과 코코아 가루
+charlotte_cake|샤를로트 케이크|C7B99F|biscuit_fence|17|25|23|긴 비스킷을 세워 두른 원통 크림 케이크
+fraiser|프레지에|C9B1A5|berry_section|7|26|20|투명한 옆면 둘레의 반으로 자른 딸기와 크림
+saint_honore|생토노레|C4AF8F|puff_ring|10|27|19|원형 과자 둘레의 작은 슈와 중앙 크림 능선
+paris_brest|파리브레스트|BFAC8B|cream_wheel|12|24|8|가운데 구멍 난 슈를 가른 두꺼운 크림층
+mont_blanc|몽블랑|B9A68F|cream_threads|15|24|25|낮은 받침 위 가는 밤크림이 겹친 높은 돔
+baked_alaska|베이크드 알래스카|D1C8B2|meringue_dome|16|25|27|굽은 흰 머랭 봉우리로 둘러싼 높은 아이스크림 돔
+trifle|트라이플|C6B8A7|glass_layers|6|25|26|깊은 유리잔 속 과일과 크림의 수평 층
+clafoutis|클라푸티|CAB99B|fruit_custard|22|27|8|낮은 커스터드 표면에 반쯤 잠긴 둥근 열매
+far_breton|파르 브르통|BFB194|prune_square|7|25|12|두꺼운 커스터드 단면에 드러난 검은 자두
+rice_pudding|라이스푸딩|D2CBB2|rice_pudding|70|25|15|작은 그릇에 담긴 낟알 질감의 되직한 크림
+semolina_halva|세몰리나 할바|C0AD88|grain_mould|17|25|21|고운 알갱이 결의 주름진 원뿔대 과자
+kulfi|쿨피|C9C39F|ice_cone|7|16|34|긴 원뿔형 냉과와 박힌 견과 조각
+granita|그라니타|C3BEAD|ice_shards|65|25|23|낮은 잔 속 불규칙하게 쌓인 얼음 결정
+cassata|카사타|BFB9A3|iced_round|9|26|20|밝은 원통 크림 케이크 위 방사형 설탕절임 과일
+malabi|말라비|D6CFC0|milk_cup|1|24|19|우유 푸딩 윗면의 얇은 시럽층과 잘게 부순 견과
+'''
+# Whitespace in keys is prohibited; this also catches accidental authoring typos.
+_DATA=[line.split('|') for line in _ROWS.strip().splitlines()]
+_DATA=[([v[0].replace(' ','')]+v[1:]) for v in _DATA]
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_b02_'+k,'#'+c,int(a),1,float(b),float(cc),f) for k,n,c,kind,a,b,cc,f in _DATA})
+_TYPES={k:kind for k,n,c,kind,*rest in _DATA}
+EVENT_KINDS=MappingProxyType({})
+SUBJECT_THEMES=MappingProxyType({})
+_MORE='''
+conchiglie|콘킬리에|D0C5A1|pasta_shell|13|24|27|굵은 홈이 난 속 빈 조개 모양 파스타
+orecchiette|오레키에테|D0C4A0|pasta_ear|1|25|12|가운데가 오목하고 가장자리가 두꺼운 작은 귀 모양
+rigatoni|리가토니|CFC39E|pasta_rib_tube|18|13|29|평평하게 자른 양끝과 깊은 세로 홈의 굵은 관
+tortellini|토르텔리니|D0C4A0|pasta_knot|1|24|19|가운데를 부풀려 접은 반죽의 양끝을 잇는 고리
+tagliatelle|탈리아텔레|D1C5A3|pasta_ribbon_nest|8|4|27|폭이 있는 긴 납작 반죽이 포개진 둥지
+pappardelle|파파르델레|D1C49E|pasta_broad_fold|4|12|32|아주 넓은 긴 반죽 띠가 느슨하게 접힌 형태
+cannelloni|카넬로니|CEC29C|pasta_filled_tube|7|14|32|긴 두꺼운 관 양끝에 보이는 다진 소
+rotelle|로텔레|D1C6A5|pasta_wheel|9|25|7|바깥 톱니 고리와 중심을 잇는 바퀴살
+radiatori|라디아토리|CFC39E|pasta_fins|10|21|25|두꺼운 중심축 양옆으로 촘촘한 평행 냉각핀
+cavatappi|카바타피|D0C5A0|pasta_corkscrew|3|10|30|속 빈 관이 크게 세 번 휘감긴 나선
+gemelli|제멜리|CFC4A1|pasta_twins|2|5|31|두 가닥이 평행하게 비틀려 붙은 짧은 반죽
+strozzapreti|스트로차프레티|CFC39D|pasta_twisted_sheet|3|8|29|납작한 반죽의 양끝을 반대로 비튼 형태
+garganelli|가르가넬리|D0C4A1|pasta_diagonal_roll|14|15|28|마름모 반죽을 대각으로 말아 겹침이 보이는 관
+campanelle|캄파넬레|CEC29D|pasta_flared_bell|7|24|29|한쪽이 좁고 넓은 입이 물결치는 나팔 모양
+mafaldine|마팔디네|D0C39E|pasta_frilled_ribbon|15|10|34|넓은 띠 양쪽 가장자리를 따라 물결 프릴
+stelline|스텔리네|CFC3A1|pasta_star_hole|5|24|6|가운데 작은 구멍이 있는 다섯 갈래 별
+anellini|아넬리니|D1C5A3|pasta_ring|1|22|7|균일한 굵기의 작고 매끈한 원형 고리
+risoni|리소니|D0C49D|pasta_rice|1|10|28|가운데가 통통하고 양끝이 뾰족한 쌀알형 반죽
+fregola|프레골라|C6B68D|pasta_toasted_beads|37|4|6|표면이 거친 구운 작은 둥근 반죽 알갱이
+gnocchi|뇨키|CFC5A4|pasta_grooved_pillow|7|17|25|한쪽이 파이고 포크의 짧은 평행 홈이 있는 덩어리
+cavatelli|카바텔리|D1C7A8|pasta_open_curl|1|21|28|가운데 길게 열린 홈이 있는 짧게 말린 반죽
+trofie|트로피에|CFC5A2|pasta_taper_twist|4|5|31|양끝이 가늘고 가운데가 단단히 꼬인 반죽
+busiate|부시아테|D0C4A1|pasta_spiral_tube|5|6|32|가는 막대에 느슨하게 감은 긴 속 빈 나선
+casarecce|카사레체|CFC39F|pasta_s_groove|2|10|29|두 가장자리가 반대로 감겨 S자 홈이 난 반죽
+pici|피치|CFC4A0|pasta_handcoil|9|2|30|손으로 밀어 굵기가 불규칙한 긴 반죽을 감은 고리
+risotto|리소토|C8C1A2|rice_mound|90|27|13|한 알씩 보이는 짧은 쌀알이 모인 되직한 요리
+arancini|아란치니|BEAB85|rice_cone|55|23|31|빵가루를 입힌 원뿔형 주먹밥의 드러난 소
+omurice|오므라이스|D0BE83|egg_blanket|1|29|18|밥을 감싼 길쭉한 달걀 막과 중앙의 소스
+jumeok_bap_cylinder|충무김밥|9BA48B|seaweed_cigar|6|7|29|속 재료 없이 밥을 가늘고 길게 감싼 김말이
+congee|죽|D2CBAD|rice_bowl|95|27|17|낟알이 풀어진 되직한 표면과 얇은 고명
+polenta|폴렌타|CEBD83|grain_cake|9|28|14|굵은 옥수수 결이 드러나는 낮은 원형 곡물 케이크
+tabouleh|타불레|A8B38A|herb_grains|100|27|15|작은 곡물과 잘게 잘린 잎이 엉긴 낮은 언덕
+biryani|비리야니|C9B995|longrice_heap|95|27|20|긴 쌀알이 층져 쌓인 봉긋한 향신료 밥
+nasi_tumpeng|툼펭|C9B776|rice_mountain|100|25|34|밥알 결이 촘촘한 높고 뾰족한 원뿔 밥
+soba|소바|B8AE94|noodle_mat|27|1|30|낮은 채반 위 나란히 놓인 가는 곧은 면
+naengmyeon|냉면|B5AC97|noodle_bowl_egg|23|1|27|큰 그릇 안 가는 면 둥지와 반으로 자른 달걀
+kalguksu|칼국수|D0C9AE|noodle_wide_bowl|20|2|29|그릇 안 폭이 불규칙한 납작 면과 채소 줄기
+jajangmyeon|짜장면|A5967F|black_noodle_mound|22|1|27|밝은 면 둥지 위 두꺼운 검은 소스와 오이채
+laksa|락사|C2AD8B|noodle_spiced_bowl|22|1|27|넓은 면과 주황 국물 위 구멍 난 두부 조각
+bun_cha|분짜|BFB79F|noodle_coils_herbs|16|1|25|잘게 감은 흰 쌀면 둥지 옆 긴 허브 줄기
+pierogi|피에로기|CCC1A1|dumpling_fold|9|27|16|낮고 넓은 반달 반죽의 도드라진 접합 가장자리
+khinkali|힌칼리|D1C7AA|dumpling_topknot|16|25|31|깊은 주름이 꼭대기 큰 매듭으로 모이는 주머니
+manti|만티|CEC3A2|dumpling_fourcorners|4|25|22|사각 반죽의 네 모서리를 중앙에서 잇는 찐만두
+pelmeni|펠메니|D0C5A5|dumpling_earring|1|24|17|작게 접은 반달의 양끝이 붙어 있는 귀 모양
+chebureki|체부레키|C4AF87|fried_flat_half|17|31|18|얇고 넓은 반달 튀김의 부푼 작은 기포
+kibbeh|키베|AE9A76|pointed_croquette|17|16|29|양끝이 뾰족한 두꺼운 곡물 껍질과 고기 소
+borek|뵈레크|C1AE89|rolled_spiral_pie|6|27|9|얇은 반죽 관이 큰 평면 나선으로 감긴 파이
+spanakopita|스파나코피타|BEAD8A|leafy_triangle|7|27|15|여러 얇은 삼각 반죽 층 안 녹색 잎 소
+quiche|키슈|C4B58F|custard_pie_wedge|12|29|18|높은 물결 껍질과 두꺼운 달걀 속의 삼각 단면
+calzone|칼초네|C5AF85|folded_pizza|13|30|18|두껍게 부푼 반달 피자와 꼬인 빵 가장자리
+'''
+_MORE_DATA=[line.split('|') for line in _MORE.strip().splitlines()]
+_DATA+=_MORE_DATA
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_b02_'+k,'#'+c,int(a),1,float(b),float(cc),f) for k,n,c,kind,a,b,cc,f in _DATA})
+_TYPES={k:kind for k,n,c,kind,*rest in _DATA}
+
+class _Builder:
+    def __init__(self,color):
+        import numpy as np
+        self.np=np;self.parts=[];self.color=color
+        self.green=(.15,.28,.065);self.brown=(.30,.17,.075);self.white=(.82,.80,.70);self.dark=(.055,.035,.025);self.gold=(.68,.48,.16);self.red=(.55,.10,.055)
+    def add(self,mesh,pos=(0,0,0),color=None,scale=(1,1,1),angle=0):
+        from calendar_renderer import _transformed
+        self.parts.append((_transformed(mesh,pos,scale,angle),self.color if color is None else color,0.,.78))
+    def ball(self,pos,scale,color=None):
+        from calendar_renderer import sphere_mesh
+        self.add(sphere_mesh(1,14,9),pos,color,scale)
+    def box(self,pos,size,color=None,angle=0):
+        from calendar_renderer import box
+        self.add(box(size,min(size)*.1,4),pos,color,angle=angle)
+    def tube(self,points,r=.7,color=None,closed=False):
+        from fruit_surface import surface_tube
+        self.add(surface_tube(points,r,closed,8),color=color)
+    def profile(self,points,pos=(0,0,0),color=None,scale=(1,1,1)):
+        from calendar_renderer import lathe
+        self.add(lathe(points,32),pos,color,scale)
+    def ring(self,pos,r,thick=1,color=None,axis='y'):
+        pts=[(pos[0]+r*math.cos(a),pos[1],pos[2]+r*math.sin(a)) if axis=='y' else (pos[0]+r*math.cos(a),pos[1]+r*math.sin(a),pos[2]) for a in self.np.linspace(0,math.tau,49)]
+        self.tube(pts,thick,color,True)
+    def mesh(self,positions,indices,color=None):
+        np=self.np;v=np.zeros((len(positions),6),dtype='f4');v[:,:3]=positions;ix=np.array(indices,dtype='u4');tr=ix.reshape(-1,3);norm=np.zeros((len(v),3));fn=np.cross(v[tr[:,1],:3]-v[tr[:,0],:3],v[tr[:,2],:3]-v[tr[:,0],:3])
+        for c in range(3):np.add.at(norm,tr[:,c],fn)
+        ll=np.linalg.norm(norm,axis=1);norm[ll<1e-10]=(0,0,1);norm/=np.linalg.norm(norm,axis=1)[:,None];v[:,3:]=norm;self.add((v,ix),color=color)
+    def blade(self,pos,a,w,l,color=None,curl=3,notches=0):
+        pts=[];ix=[]
+        for j in range(17):
+            t=j/16;spread=max(.008,math.sin(math.pi*t))**.68
+            for q in range(13):
+                b=q*math.tau/12;x=w*spread*math.cos(b)*(1+notches*.12*math.sin(t*40));y=l*t;z=.6*spread*math.sin(b)+curl*t*t
+                pts.append((pos[0]+x*math.cos(a)-y*math.sin(a),pos[1]+x*math.sin(a)+y*math.cos(a),pos[2]+z))
+        for j in range(16):
+            for q in range(12):o=j*13+q;n=o+13;ix.extend((o,n,o+1,o+1,n,n+1))
+        self.mesh(pts,ix,color)
+    def flower(self,pos,n,w,l,color=None,curl=3,offset=0,eye=True):
+        for j in range(n):self.blade(pos,j*math.tau/n+offset,w,l,color,curl)
+        if eye:self.ball((pos[0],pos[1],pos[2]+3),(2,2,1.5),self.gold)
+    def stem(self,top=(0,8,0),leaves=2):
+        self.tube([(0,-34,0),(-1,-15,0),top],.9,self.green)
+        for j in range(leaves):self.blade((0,-25+j*10,0),(-1)**j*.8,4,18,self.green,1)
+    def trumpet(self,pos,r,l,color=None):
+        self.profile([(0,0),(r*.22,0),(r*.28,l*.55),(r,l),(r*.86,l),(r*.15,l*.55),(0,0)],pos,color)
+    def scatter(self,pos,rx,rz,n,color=None,scale=(1,.6,1.6)):
+        for j in range(n):a=j*2.39996323;r=math.sqrt((j+.5)/n);self.ball((pos[0]+rx*r*math.cos(a),pos[1]+(j%3)*.15,pos[2]+rz*r*math.sin(a)),scale,color)
+    def wedge(self,polygon,height,color=None,y=0):
+        n=len(polygon);pts=[(x,yy+y,z) for yy in (-height/2,height/2) for x,z in polygon];ix=[]
+        for j in range(1,n-1):ix.extend((0,j+1,j,n,n+j,n+j+1))
+        for j in range(n):a=j;b=(j+1)%n;ix.extend((a,b,n+a,b,n+b,n+a))
+        self.mesh(pts,ix,color)
+    def plate(self):self.profile([(0,-22),(26,-22),(31,-18),(30,-16),(24,-18),(0,-18)],color=(.58,.62,.57))
+    def bowl(self):self.profile([(0,-26),(10,-26),(25,-10),(29,2),(27,3),(22,-10),(8,-22),(0,-22)],color=(.59,.63,.58))
+    def finish(self,tilt=0):
+        np=self.np
+        if tilt:
+            from calendar_renderer import rotation
+            mat=rotation((1,0,0),tilt)
+        out=[]
+        for (v,ix),c,m,r in self.parts:
+            v=v.copy();n=v[:,3:].astype('f8');nn=np.linalg.norm(n,axis=1);n[nn<1e-9]=(0,0,1);n/=np.linalg.norm(n,axis=1)[:,None];v[:,3:]=n
+            if tilt:v[:,:3]=v[:,:3]@mat.T;v[:,3:]=v[:,3:]@mat.T
+            out.append(((v.astype('f4'),ix.astype('u4')),c,m,r))
+        return out
+
+def _flowers(b,s,t):
+    n=s.count;w=s.width;l=s.length;np=b.np;g=b.green;d=b.dark;c=b.color
+    b.stem()
+    if t in {'single','collar','triple','marked','tiger','spoonray','fringedstar','fourbowl','woodflower'}:
+        if t=='triple':
+            for q in range(3):b.blade((0,-5,-3),q*math.tau/3,12,30,g,1)
+        if t=='collar':
+            for q in range(7):b.blade((0,5,-3),q*math.tau/7,2,20,g)
+        if t=='spoonray':
+            for q in range(n):
+                a=q*math.tau/n;b.blade((0,8,0),a,1,18,c);b.ball((-21*math.sin(a),8+21*math.cos(a),3),(2.8,2.8,1),c)
+            b.ball((0,8,3),(7,7,2),d)
+        else:b.flower((0,8,0),n,w,l,c,curl=4)
+        if t in ('marked','tiger'):
+            b.flower((0,8,4),3 if t=='tiger' else 6,4,12,d,curl=0)
+            for q in range(25):a=q*2.4;r=10*math.sqrt(q/25);b.ball((r*math.cos(a),8+r*math.sin(a),6),(.7,.7,.4),b.gold)
+        if t in ('fringedstar','single','fourbowl','woodflower'):
+            count=15 if t!='fringedstar' else 25
+            for q in range(count):a=q*math.tau/count;end=(8*math.cos(a),8+8*math.sin(a),9);b.tube([(0,8,3),end],.2,b.white);b.ball(end,(.65,.65,.65),b.gold)
+        if t=='woodflower':b.tube([(-14,-30,-3),(0,-5,-3),(17,26,-3)],1.6,b.brown)
+    elif t in ('pendant','reflex','checkbell','pouch','breeches'):
+        b.tube([(0,8,0),(4,28,0),(19,25,0),(21,19,0)],.9,g)
+        p=(21,17,0)
+        if t=='pouch':
+            b.ball((6,0,0),(15,18,12));b.ball((6,14,7),(6,3,2),d);b.blade((6,16,-1),0,5,10,c)
+        elif t=='breeches':
+            for j in range(5):
+                x=-12+j*7;y=12+j%2*5
+                for ss in (-1,1):b.profile([(0,0),(4,0),(4,8),(1,15),(0,16)],(x+ss*3,y,0),b.white)
+                b.ball((x,y-2,1),(3,3,2),b.gold)
+        elif t=='checkbell':
+            b.profile([(0,-17),(10,-17),(13,-10),(10,5),(4,10),(0,10)],p)
+            for j in range(8):
+                a=j*math.tau/8
+                for row in range(5):b.ball((21+12*math.cos(a),4+row*4,12*math.sin(a)),(1.5,1.8,.7),b.brown)
+        else:
+            for q in range(6):b.blade(p,(q-2.5)*.3+math.pi,3,l,c,curl=-13 if t=='reflex' else 7)
+            for q in range(6):b.tube([p,(19+(q-2.5)*1.3,-4,10)],.3,b.gold)
+    elif t in ('forked','umbel','flatcluster','headcluster','creeping','corymb','raceme','tinybranch','budpanicle','doublepanicle','longstar','spike','forkedspike'):
+        count={'forked':7,'umbel':7,'flatcluster':19,'headcluster':15,'creeping':5,'corymb':23,'raceme':5,'tinybranch':35,'budpanicle':23,'doublepanicle':9,'longstar':3,'spike':7,'forkedspike':8}[t]
+        for j in range(count):
+            if t in ('spike','raceme','forkedspike'):p=(((-1)**j)*(7+j%3*2),-7+j*6,3*math.sin(j))
+            elif t=='creeping':p=(-25+j*12,-14+4*math.sin(j),2)
+            else:
+                a=j*2.4;r=(19 if t!='longstar' else 12)*math.sqrt(j/max(1,count-1));p=(r*math.cos(a),12+(r*math.sin(a) if t not in ('flatcluster','headcluster') else (0 if t=='flatcluster' else 10*(1-r/23))),r*math.sin(a)*.3)
+            b.tube([(0,-4,0),p],.4,g)
+            if t in ('headcluster','longstar','forkedspike','forked'):b.trumpet(p,2,l*.7)
+            b.flower((p[0],p[1],p[2]+3),n,w,l,c,curl=1)
+    elif t in ('bilabiate','twospur','wishbone','spider','spurcluster','pairedtubes','branchbells'):
+        count=2 if t=='pairedtubes' else 5 if t not in ('spider','bilabiate') else 1
+        for j in range(count):
+            p=((j-(count-1)/2)*8,10+j%2*9,j%2*3);b.tube([(0,-3,0),p],.5,g)
+            if t=='spider':
+                for q in range(4):b.blade(p,(q-1.5)*.45,5,19,c)
+                for q in range(7):b.tube([p,(p[0]+(q-3)*7,p[1]-20,6+q)],.3,c)
+            else:
+                b.trumpet((p[0],p[1]-6,p[2]),w,l,c);b.blade(p,math.pi,8,15,c,2)
+                for q in range(4):b.blade(p,(q-1.5)*.4,3,9,c,3)
+                if t in ('twospur','spurcluster'):
+                    for ss in ((-1,1) if t=='twospur' else (1,)):b.tube([p,(p[0]+ss*7,p[1]-5,-8),(p[0]+ss*4,p[1]-8,-15)],1.2,c)
+                if t=='wishbone':b.tube([(p[0]-4,p[1]-2,p[2]+5),(p[0],p[1]+4,p[2]+7),(p[0]+4,p[1]-2,p[2]+5)],.5,b.white)
+    elif t in ('hangingchain','beadchain'):
+        b.tube([(-24,23,0),(0,24,0),(27,19,0)],1.2,b.brown)
+        for j in range(5):
+            x=(j-2)*10;b.tube([(x,23,0),(x,-13+j%2*5,0)],.5,g)
+            for q in range(6 if t=='beadchain' else 4):
+                y=15-q*6;b.ball((x,y,0),(3,3,2.5),c)
+                if t=='hangingchain':b.flower((x,y,2),5,1.5,4,c,1)
+    else:raise KeyError(t)
+    return b.finish()
+
+def _fruits(b,s,t):
+    n=s.count;w=s.width;l=s.length;g=b.green;br=b.brown;np=b.np
+    if t in ('clusterfruit','peelcluster','trunkfruit','ridgedcluster','berrybranch','hangingberries','crowncluster','leafberry','trailingberry'):
+        b.tube([(0,-31,0),(0,29,0)],2 if t=='trunkfruit' else .8,br)
+        for j in range(n):
+            a=j*2.4;y=-20+42*j/max(1,n-1);r=9 if t=='trunkfruit' else 11+7*math.sin(j);p=(r*math.cos(a),y,r*math.sin(a))
+            b.tube([(0,y+8,0),p],.35,br);b.ball(p,(w,l,w))
+            if t=='ridgedcluster':
+                for q in range(5):aa=q*math.tau/5;b.tube([(p[0]+w*math.cos(aa),y-l*.8,p[2]+w*math.sin(aa)),(p[0]+w*math.cos(aa),y+l*.8,p[2]+w*math.sin(aa))],.35,g)
+            if t in ('crowncluster','hangingberries'):
+                for q in range(5):b.blade((p[0],y-l,p[2]),q*math.tau/5,1,3,br)
+            if t in ('leafberry','berrybranch','trailingberry') and j%2==0:b.blade((0,y,0),a,3,12,g)
+        if t=='peelcluster':
+            b.ball((14,5,10),(9,12,7),b.white)
+            for q in range(3):b.tube([(12,0,15),(12+q*2,10,14)],.3,br)
+    elif t in ('splitfruit','hardcut','segmentedcut','blackseeds','giantseed','lobeseed','twoseedrooms','citruspearls','fibrousstone'):
+        b.ball((0,0,-2),(w,l,11));b.ball((0,0,6),(w*.83,l*.83,3),b.white if t in ('splitfruit','segmentedcut') else b.gold)
+        if t=='splitfruit':
+            for q in range(3):a=q*math.tau/3;b.blade((0,0,0),a,11,28,b.color,7);b.ball((9*math.cos(a),9*math.sin(a),9),(5,5,3),b.dark)
+        elif t=='citruspearls':
+            for j in range(n):a=j*2.4;r=math.sqrt(j/n);b.ball((w*.7*r*math.cos(a),l*.8*r*math.sin(a),10),(1.6,1.6,1.6),g)
+        elif t=='fibrousstone':
+            b.ball((0,0,11),(7,14,3),br)
+            for j in range(30):a=j*2.4;b.tube([(4*math.cos(a),10*math.sin(a),11),(12*math.cos(a),22*math.sin(a),12)],.3,br)
+        elif t=='twoseedrooms':
+            for ss in (-1,1):
+                b.ball((ss*7,0,10),(5,19,1),br)
+                for j in range(15):a=j*2.4;b.ball((ss*7+3*math.cos(a),16*math.sin(a),12),(.8,1,.5),b.gold)
+        elif t=='segmentedcut':
+            for q in range(5):a=q*math.tau/5;b.ball((8*math.cos(a),8*math.sin(a),10),(6,8,3),b.white)
+        elif t=='hardcut':
+            for q in range(n):a=q*math.tau/n;b.tube([(0,0,11),(w*.8*math.cos(a),l*.8*math.sin(a),10)],.7,br)
+        else:
+            for q in range(n):a=q*2.4;b.ball(((0 if n==1 else 8)*math.cos(a),4*math.sin(a),11),(8 if n<3 else 3,14 if n<3 else 8,3),b.dark)
+    elif t in ('longdrupe','fewdrupe'):
+        for j in range(n):
+            a=j*2.4;y=1-2*(j+.5)/n;r=math.sqrt(1-y*y);b.ball((w*r*math.cos(a),l*y,w*r*math.sin(a)),(3 if t=='longdrupe' else 8,3 if t=='longdrupe' else 8,3 if t=='longdrupe' else 7))
+        b.tube([(0,l,0),(4,l+7,0)],1,g)
+    elif t=='fingers':
+        b.ball((0,-15,0),(16,13,15))
+        for j in range(n):a=j*math.tau/n;b.tube([(11*math.cos(a),-9,11*math.sin(a)),(19*math.cos(a),8+j%3*4,19*math.sin(a)),(16*math.cos(a+.3),27+j%3*3,16*math.sin(a+.3))],3.2)
+    elif t in ('horned','snakefruit','ribbedberry','stripedoval','pointfruit','eggfruit','flowerend','hollowbell','openeye'):
+        if t in ('pointfruit','eggfruit','hollowbell'):
+            b.profile([(0,-l),(w*.8,-l*.8),(w,-l*.3),(w*.75,l*.6),(3,l),(0,l+4)],scale=(1,1,.85))
+        else:b.ball((0,0,0),(w,l,w*.85))
+        if t=='horned':
+            for j in range(n):a=j*2.4;yy=1-2*(j+.5)/n;r=math.sqrt(1-yy*yy);p=(w*r*math.cos(a),l*yy,w*.85*r*math.sin(a));b.tube([p,(p[0]*1.3,p[1]*1.15,p[2]*1.3)],2)
+        if t=='snakefruit':
+            for row in range(10):
+                y=-l*.8+row*l*.17;r=w*math.sqrt(max(.05,1-(y/l)**2))
+                for q in range(12):a=q*math.tau/12+row*.2;b.blade((r*math.cos(a),y,r*.85*math.sin(a)),a*.1,2.5,6,br,0)
+        if t in ('stripedoval','ribbedberry'):
+            for q in range(n):a=q*math.tau/n;b.tube([(w*math.cos(a)*math.sin(j*math.pi/16),l*math.cos(j*math.pi/16),w*.86*math.sin(a)*math.sin(j*math.pi/16)) for j in range(1,16)],.5,br)
+        if t in ('openeye','hollowbell','flowerend'):
+            b.ring((0,-l+2,0),9 if t=='openeye' else 5,1.2,br)
+            for q in range(n):b.blade((0,-l,0),q*math.tau/n,3,11,br)
+        b.tube([(0,l-1,0),(3,l+7,0)],1,g)
+    else:raise KeyError(t)
+    return b.finish()
+
+def _seeds(b,s,t):
+    n=s.count;w=s.width;l=s.length;np=b.np;br=b.brown;g=b.green
+    if t in ('hornnut','star_capsules','star_nut','wingseed','tetra_seed','triangularnut'):
+        if t=='hornnut':
+            b.ball((0,0,0),(15,10,10))
+            for ss in (-1,1):b.tube([(ss*10,1,0),(ss*24,7,0),(ss*29,18,0),(ss*22,23,0)],2.5)
+        elif t in ('tetra_seed','triangularnut'):
+            pts=[(-w,-l*.7,-w*.6),(w,-l*.7,-w*.6),(0,-l*.7,w),(0,l,0)];b.mesh(pts,[0,2,1,0,1,3,1,2,3,2,0,3])
+            if t=='triangularnut':
+                for p in pts[:3]:b.tube([p,pts[3]],.6,br)
+        elif t=='wingseed':
+            b.ball((0,0,0),(7,9,7),br)
+            for q in range(3):b.blade((0,0,0),q*math.tau/3,12,24,b.white,1)
+        else:
+            b.ball((0,0,0),(5,5,5),br)
+            for q in range(n):
+                a=q*math.tau/n;b.blade((0,0,0),a,6 if t=='star_capsules' else 12,l,b.color,2)
+                b.ball((-l*.55*math.sin(a),l*.55*math.cos(a),3),(2,3,1.3),b.dark)
+    elif t in ('lobednut','eye_capsule','splitcapsule','fivecapsule','triangularpod','spinycapsule'):
+        for q in range(n):
+            a=q*math.tau/n;p=(w*.5*math.cos(a),0,w*.5*math.sin(a));b.ball(p,(w*.6,l,w*.5))
+            if t in ('splitcapsule','triangularpod','eye_capsule'):b.blade((0,-l,0),a*.4,5,l*1.8,b.color,9)
+            if t in ('eye_capsule','lobednut'):b.ball((p[0],2,p[2]+w*.4),(6,8,5),b.white);b.ball((p[0],3,p[2]+w*.6),(4,5,3),b.dark)
+        if t=='spinycapsule':
+            for j in range(65):a=j*2.4;yy=1-2*(j+.5)/65;r=math.sqrt(1-yy*yy);p=(w*r*math.cos(a),l*yy,w*r*math.sin(a));b.tube([p,(p[0]*1.25,p[1]*1.13,p[2]*1.25)],.65,br)
+    elif t=='doublenut':
+        for ss in (-1,1):b.ball((ss*11,0,0),(16,27,15))
+        b.tube([(0,-24,12),(0,0,15),(0,24,10)],1.1,br)
+    elif t in ('lacenut','marblednut','roughnut','poppedseed'):
+        b.ball((0,0,0),(w,l,w*.85))
+        if t=='lacenut':
+            for q in range(14):a=q*math.tau/14;b.tube([(w*math.sin(u)*math.cos(a+.4*math.sin(u*5)),l*math.cos(u),w*.86*math.sin(u)*math.sin(a+.4*math.sin(u*5))) for u in np.linspace(.1,math.pi-.1,35)],.8,b.red)
+        elif t=='marblednut':
+            b.ball((0,0,12),(15,19,2),b.white)
+            for q in range(13):a=q*2.4;b.tube([(0,0,14),(8*math.cos(a),12*math.sin(a),14),(14*math.cos(a+.3),18*math.sin(a+.3),14)],.55,br)
+        else:
+            for j in range(n):a=j*2.4;r=math.sqrt(j/max(1,n));b.ball((w*r*math.cos(a),l*r*math.sin(a),w*.8),(3 if t=='poppedseed' else 1.5,3 if t=='poppedseed' else 1.5,2),b.white if t=='poppedseed' else br)
+    elif t=='grain_panicle':
+        b.stem((0,30,0))
+        for j in range(n):a=j*2.4;y=-3+35*j/n;r=8*(1-j/n)+2;p=(r*math.cos(a),y,r*math.sin(a));b.tube([(0,y-5,0),p],.2,b.green);b.ball(p,(2,2,1.5))
+    else:
+        flat=t in ('longseed','flatseed','stripeseed','creasebean','slendergrain','creasegrain','flatkernel','jewel_aril')
+        b.ball((0,0,0),(w,l,5 if flat else w*.65))
+        if t=='embryoseed':b.ball((0,l-3,5),(4,3,1),br);b.blade((0,-10,9),.15,2,22,g)
+        if t in ('creasebean','creasegrain'):b.tube([(-2*math.sin(y*.2),y,5.3) for y in np.linspace(-l*.8,l*.8,30)],1.1,br)
+        if t in ('wrinkledbean','almondbean','stripeseed','ridgednut'):
+            for q in range(n):a=q*math.tau/max(1,n);b.tube([(w*math.sin(u)*math.cos(a),l*math.cos(u), (5 if flat else w*.66)*math.sin(u)*math.sin(a)) for u in np.linspace(.1,math.pi-.1,30)],.4,br)
+        if t=='longseed':
+            for sign in (-1,1):b.tube([(sign*w*.7*math.sin(a),l*.92*math.cos(a),4.5) for a in np.linspace(.1,math.pi-.1,30)],.35,br)
+        if t=='slendergrain':
+            b.tube([(1.5*math.sin(y*.1),y,5.2) for y in np.linspace(-l*.85,l*.85,30)],.35,b.white)
+            b.ball((0,-l*.7,5),(2,3,.6),br)
+        if t=='flatseed':b.tube([(w*math.cos(a),l*math.sin(a),4) for a in np.linspace(0,math.tau,65)],1,b.white,True)
+        if t=='flatkernel':b.ball((0,-l*.7,1),(6,6,4),b.white);b.tube([(-w*.6,l*.6,4),(0,l*.8,5),(w*.6,l*.6,4)],.5,br)
+        if t=='jewel_aril':b.ball((0,-l*.7,4),(6,7,2),b.white)
+    return b.finish()
+
+def _organs(b,s,t):
+    n=s.count;w=s.width;l=s.length;np=b.np;g=b.green;br=b.brown
+    if t in ('tooth_rosette','rigid_rosette','spoon_rosette','zebra_rosette','air_rosette','quills'):
+        for j in range(n):
+            a=j*2.39996;layer=j//8;ll=l*(1-.13*layer);p=(4*math.sin(a),-22+layer*4,4*math.cos(a));b.blade(p,a,w,ll,b.color,4 if t not in ('air_rosette','quills') else -8)
+            if t in ('tooth_rosette','rigid_rosette'):
+                for q in range(8):
+                    rr=q/9*ll;ss=math.sin(math.pi*q/9)*w
+                    for sign in (-1,1):p0=(-rr*math.sin(a)+sign*ss*math.cos(a),-22+rr*math.cos(a),4);b.tube([p0,(p0[0]+sign*2*math.cos(a),p0[1]+sign*2*math.sin(a),5)],.25,br)
+            if t=='zebra_rosette':
+                for q in range(6):rr=(q+2)/9*ll;b.tube([(-rr*math.sin(a)-2*math.cos(a),-22+rr*math.cos(a)-2*math.sin(a),4),(-rr*math.sin(a)+2*math.cos(a),-22+rr*math.cos(a)+2*math.sin(a),4)],.55,b.white)
+    elif t in ('cleftpair','ribball','barrelcactus'):
+        if t=='cleftpair':
+            for ss in (-1,1):b.ball((ss*10,0,0),(13,18,16));b.ball((ss*10,14,0),(11,2,13),br)
+        else:
+            for q in range(n):a=q*math.tau/n;b.ball((4*math.cos(a),0,4*math.sin(a)),(w-3,l,w-3))
+            for q in range(n):
+                a=q*math.tau/n
+                for row in range(7):
+                    yy=-l*.75+row*l*.25;rr=w*math.sqrt(max(.1,1-(yy/l)**2));p=(rr*math.cos(a),yy,rr*math.sin(a))
+                    if t=='barrelcactus':
+                        for d in (-1,0,1):b.tube([p,(p[0]*1.2+d,p[1]+d*3,p[2]*1.2)],.3,b.gold)
+                    else:b.ball(p,(.8,.8,.8),br)
+    elif t in ('branchedcactus','padcactus','zigzagcactus','hangingcactus','bottletrunk','moss_hanging','fernball','club_stem','two_ribbons'):
+        if t=='branchedcactus':
+            b.tube([(0,-32,0),(0,34,0)],7)
+            for ss in (-1,1):b.tube([(0,-4,0),(ss*19,-4,0),(ss*23,5,0),(ss*23,21,0)],5)
+            for q in range(9):a=q*math.tau/9;b.tube([(7*math.cos(a),-28,7*math.sin(a)),(7*math.cos(a),30,7*math.sin(a))],.35,br)
+        elif t=='padcactus':
+            for j,(x,y,a) in enumerate(((0,-20,0),(-14,0,-.5),(14,3,.5),(-22,23,-.4),(22,26,.3))):
+                b.add(__import__('calendar_renderer').sphere_mesh(1,14,9),(x,y,0),scale=(11,17,3),angle=a)
+                for q in range(9):aa=q*2.4;r=math.sqrt(q/9);b.ball((x+8*r*math.cos(aa),y+13*r*math.sin(aa),3),(.7,.7,.5),br)
+        elif t=='zigzagcactus':
+            for j in range(15):
+                y=-32+j*4.5;b.box((0,y,0),(9+18*(j%2),5,3),angle=(-1)**j*.24)
+        elif t in ('hangingcactus','moss_hanging'):
+            for j in range(n):
+                x=(j-(n-1)/2)*2.5;b.tube([(x,29,0),(x+4*math.sin(j),4,2),(x+6*math.sin(j*2),-26-j%3*4,4)],.8 if t=='hangingcactus' else .25)
+                if t=='moss_hanging':
+                    for q in range(5):b.tube([(x,24-q*11,0),(x+(-1)**q*6,20-q*11,3)],.2)
+        elif t=='bottletrunk':
+            b.profile([(0,-31),(17,-31),(19,-19),(8,-4),(4,21),(0,24)],color=br)
+            for j in range(n):a=j*math.tau/n;b.tube([(0,23,0),(23*math.cos(a),28,23*math.sin(a)),(31*math.cos(a),-6,31*math.sin(a))],.45)
+        elif t=='two_ribbons':
+            b.ball((0,-22,0),(14,7,12),br)
+            for ss in (-1,1):
+                b.blade((ss*3,-21,0),ss*1.4,12,47,b.color,-10)
+                for q in range(4):b.tube([(ss*19,-15,q*3-5),(ss*34,-28,q*4-6)],1)
+        elif t=='club_stem':
+            for j in range(7):
+                x=(j-3)*7;b.tube([(0,-33,0),(x,2,0),(x,23,0)],1)
+                for q in range(14):b.blade((x,-10+q*2,0),(-1)**q*.5,1,5,g)
+                b.profile([(0,22),(2,22),(2,34),(0,37)],(x,0,0),br)
+        else:
+            for j in range(15):a=j*2.4;b.tube([(0,-8,0),(14*math.cos(a),10+8*math.sin(a),8*math.sin(a)),(8*math.cos(a),20,6*math.sin(a))],.6)
+            for j in range(30):a=j*2.4;b.blade((10*math.cos(a),6*math.sin(a),0),a,2,10,g)
+    else:
+        b.stem((0,25,0))
+        if t in ('velvetpod','velvetlegume','inflatedpod'):b.ball((0,-1,0),(w,l,w*.7))
+        elif t=='silkpod':
+            for q in range(5):a=q*math.tau/5;b.blade((0,-25,0),a*.25,6,50,br,12)
+            for q in range(8):a=q*2.4;b.ball((7*math.cos(a),q*5-20,6*math.sin(a)),(6,9,6),b.white)
+        elif t=='spikedball':
+            b.ball((0,0,0),(16,16,16))
+            for q in range(35):yy=1-2*(q+.5)/35;a=q*2.4;r=math.sqrt(1-yy*yy);p=(16*r*math.cos(a),16*yy,16*r*math.sin(a));b.tube([p,(p[0]*1.5,p[1]*1.5,p[2]*1.5)],.6,br)
+        elif t=='gumnut':
+            b.profile([(0,-18),(13,-18),(20,3),(18,15),(13,17),(10,12),(0,5)])
+            for q in range(4):a=q*math.tau/4;b.blade((10*math.cos(a),11,10*math.sin(a)),a,4,13,br)
+        elif t=='coiledpod':b.tube([(r*math.cos(a),0,r*math.sin(a)) for a in np.linspace(0,math.tau*2.5,110) for r in [4+a*1.3]],2.5)
+        elif t=='beakedpod':
+            for ss in (-1,1):b.ball((ss*5,0,0),(10,22,9));b.tube([(ss*5,12,0),(ss*7,26,0),(ss*2,33,0)],2,br)
+        elif t=='openfollicles':
+            b.ball((0,0,0),(15,31,15),br)
+            for q in range(24):a=q*2.4;y=-22+44*q/24;p=(15*math.cos(a),y,15*math.sin(a));b.ball(p,(5,3,5));b.tube([(p[0]-3,y,p[2]),(p[0]+3,y,p[2])],.9,b.dark)
+        elif t=='hairseed':
+            b.ball((0,8,0),(3,18,3),br)
+            for q in range(25):a=q*2.4;b.tube([(0,-7,0),(18*math.cos(a),-28,18*math.sin(a))],.18,b.white)
+        elif t=='singlewing':b.blade((0,-30,0),.1,8,53,b.color,1);b.ball((0,-23,1),(4,10,2),br)
+        elif t=='roundwing':
+            b.ball((0,0,0),(24,25,.7));b.ball((0,-1,1),(6,8,1.5),br);b.tube([(24*math.cos(a),25*math.sin(a),1) for a in np.linspace(.2,math.tau-.2,64)],.6,br)
+        else:raise KeyError(t)
+    return b.finish()
+
+def _baked(b,s,t):
+    n=s.count;w=s.width;l=s.length;np=b.np;br=b.brown;wh=b.white
+    if t in ('porous_loaf','dense_loaf','split_muffin','corn_disk','grain_wedge','rice_saucer','pressed_powder','finger_biscuit','oblique_slice','forked_finger','rocky_scone','cracked_cookie'):
+        if t=='grain_wedge':b.wedge([(-24,-22),(24,-22),(0,28)],13)
+        elif t in ('porous_loaf','dense_loaf','forked_finger'):b.box((0,0,0),(w*2,13 if t!='dense_loaf' else 29,l*1.7))
+        else:b.ball((0,0,0),(w, l if t in ('rocky_scone','cracked_cookie') else 5 if t=='rice_saucer' else 10, l if t in ('finger_biscuit','oblique_slice') else w*.92))
+        if t in ('porous_loaf','split_muffin'):
+            for j in range(n):a=j*2.4;r=math.sqrt((j+.5)/n);b.ball((w*.85*r*math.cos(a),7 if t=='porous_loaf' else 9,w*.8*r*math.sin(a)),(2+j%3,1,2),br)
+            if t=='split_muffin':b.ring((0,0,0),23,.8,br)
+        elif t=='cracked_cookie':
+            for q in range(7):a=q*math.tau/7;b.tube([(2*math.cos(a),16,2*math.sin(a)),(14*math.cos(a),11,14*math.sin(a)),(22*math.cos(a+.1),4,22*math.sin(a+.1))],.6,br)
+        elif t=='forked_finger':
+            for x in (-5,5):
+                for z in range(-22,23,6):b.ball((x,6.7,z),(.65,.3,.65),br)
+        else:
+            b.scatter((0,14 if t=='dense_loaf' else 8,0),w*.8,l*.65,n,br if t in ('dense_loaf','oblique_slice','rocky_scone') else wh,(1,.6,1.6))
+            if t=='rocky_scone':
+                for j in range(9):a=j*2.4;r=13*math.sqrt(j/9);b.ball((r*math.cos(a),11+j%3*2,r*math.sin(a)),(5,5,4))
+    elif t in ('porous_sheet','hole_bread','crisp_wheel','lace_bowl','jam_tart','custard_tart','crosshatch_disk','wafer_sandwich','nut_lace'):
+        if t in ('crisp_wheel','lace_bowl'):
+            b.profile([(7,-4),(26,-4),(29,0),(26,3),(7,0),(7,-4)])
+            if t=='lace_bowl':b.ball((0,-4,0),(16,2,16),wh)
+        elif t in ('jam_tart','custard_tart'):
+            b.profile([(0,-10),(18,-10),(25,2),(23,7),(18,3),(0,3)])
+            b.ball((0,3,0),(21,1.4,21),b.gold if t=='custard_tart' else b.red)
+            for q in range(n):a=q*math.tau/n;b.tube([(18*math.cos(a),-9,18*math.sin(a)),(25*math.cos(a),4,25*math.sin(a))],.6,br)
+        else:b.profile([(0,-5),(w,-5),(w,1),(0,1)])
+        if t=='wafer_sandwich':b.profile([(0,-1),(w-1,-1),(w-1,0),(0,0)],color=br)
+        if t in ('crosshatch_disk','wafer_sandwich'):
+            for sign in (-1,1):
+                for x in range(-20,21,5):
+                    ext=math.sqrt(max(0,w*w-x*x));b.tube([(x,2,-ext),(x+sign*6,2,ext)],.4,br)
+        elif t in ('nut_lace','custard_tart'):b.scatter((0,4 if t=='custard_tart' else 2,0),w*.78,w*.78,n,br,(1.5,.5,3))
+        else:
+            for j in range(n):a=j*2.4;r=math.sqrt((j+.5)/n);b.ball((w*.88*r*math.cos(a),2,w*.88*r*math.sin(a)),(.6+j%2*.5,.3,.6+j%2*.5),br)
+    elif t in ('folded_sheet','curved_wafer','folded_cookie','wafer_tube','bread_sticks','flaky_spiral','shell_layers','double_scroll','four_fold','steamed_roll','split_cup','sesame_ring','boat_bread','segmented_roll','hollow_loaf','fluted_cup','cut_cookie'):
+        if t=='folded_sheet':
+            for j in range(3):b.box((j*2,j*2,0),(43-j*5,.8,58-j*4),angle=(j-1)*.08)
+            b.tube([(-21,0,-28),(-23,4,0),(-19,7,26)],.8,br)
+        elif t=='curved_wafer':
+            pts=[];ix=[]
+            for j in range(13):

```
