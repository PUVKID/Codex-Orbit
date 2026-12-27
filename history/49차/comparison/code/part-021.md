# Full comparison

[Index](README.md) · [Previous](part-020.md) · [Next](part-022.md)

```diff
+                a=(j/12-.5)*2
+                for q in range(9):pts.append((24*math.sin(a),12*math.cos(a)-10,(q/8-.5)*40))
+            for j in range(12):
+                for q in range(8):o=j*9+q;z=o+9;ix.extend((o,z,o+1,o+1,z,z+1))
+            b.mesh(pts,ix);b.scatter((0,2,0),15,15,9,br,(1,.3,1))
+        elif t=='folded_cookie':
+            for ss in (-1,1):b.tube([(0,0,-12),(ss*14,8,-5),(ss*23,2,12),(ss*17,-3,20)],4)
+            b.tube([(-18,-3,12),(0,-7,5),(18,-3,12)],3)
+        elif t=='wafer_tube':
+            from calendar_renderer import lathe
+            b.add(lathe([(4,-32),(7,-32),(7,32),(4,32),(4,-32)],24),angle=math.pi/2)
+            b.tube([(x,6*math.cos(x*.3),6*math.sin(x*.3)) for x in np.linspace(-31,31,90)],.4,br)
+        elif t=='bread_sticks':
+            for j in range(n):b.tube([((j-3)*5,-31,0),((j-3)*5+math.sin(j)*2,0,2),((j-3)*5,31,0)],1.6)
+        elif t=='flaky_spiral':
+            b.profile([(0,-4),(27,-4),(27,0),(0,0)])
+            for q in range(6):b.tube([(r*math.cos(a),q*.3,r*math.sin(a)) for a in np.linspace(0,math.tau*4,130) for r in [1+a*.95]],.35,wh)
+        elif t=='shell_layers':
+            for j in range(n):
+                scale=1-j/(n+2);b.tube([(scale*24*math.cos(a),j*.7,scale*29*math.sin(a)-j) for a in np.linspace(0,math.pi,35)],1.2)
+        elif t=='double_scroll':
+            for ss in (-1,1):b.tube([(ss*(11+r*math.cos(a)),math.sin(a)*.3,r*math.sin(a)) for a in np.linspace(0,math.tau*2.7,100) for r in [a*.6]],1.1)
+        elif t=='four_fold':
+            b.box((0,-5,0),(40,10,40))
+            for q in range(4):a=q*math.pi/2;b.blade((19*math.cos(a),1,19*math.sin(a)),a+math.pi/2,8,24,b.color,3)
+        elif t=='steamed_roll':
+            b.box((0,0,0),(35,28,46),wh)
+            b.tube([(18,r*math.cos(a),r*math.sin(a)) for a in np.linspace(0,math.tau*2,80) for r in [a*.9]],.4,br)
+        elif t=='split_cup':
+            b.profile([(0,-19),(17,-19),(23,8),(15,18),(0,13)])
+            for q in range(4):a=q*math.pi/2;b.blade((0,7,0),a,8,20,wh,10)
+        elif t=='sesame_ring':
+            for ss in (-1,1):b.tube([((21+ss*1.3*math.sin(a*9))*math.cos(a),ss*1.3*math.cos(a*9),(21+ss*1.3*math.sin(a*9))*math.sin(a)) for a in np.linspace(0,math.tau,110)],3.4,closed=True)
+            for j in range(n):a=j*2.4;b.ball((21*math.cos(a),4,21*math.sin(a)),(.6,.4,1.4),wh)
+        elif t=='boat_bread':
+            b.ball((0,-3,0),(16,3,31));b.tube([(-1,2,-31),(-15,4,-15),(-17,4,0),(-15,4,15),(0,2,31),(15,4,15),(17,4,0),(15,4,-15),(-1,2,-31)],2.7)
+            b.scatter((0,1,0),11,22,35,br,(1,.6,1))
+        elif t=='segmented_roll':
+            for q in range(n):a=q*math.tau/n;b.ball((10*math.cos(a),0,10*math.sin(a)),(13,14,13))
+            b.ball((0,14,0),(7,5,7))
+        elif t=='hollow_loaf':
+            b.profile([(0,-20),(20,-20),(28,0),(24,18),(17,20),(14,12),(17,-9),(0,-13)])
+            b.ring((0,18,0),20,.8,br)
+        elif t=='fluted_cup':
+            b.profile([(0,-25),(15,-25),(20,20),(17,25),(8,22),(0,22)])
+            for q in range(n):a=q*math.tau/n;b.tube([(15*math.cos(a),-24,15*math.sin(a)),(20*math.cos(a),20,20*math.sin(a))],1.3,br)
+        else:
+            b.profile([(0,-5),(25,-5),(25,-1),(0,-1)],color=b.red)
+            # Ring-shaped upper cookie leaves the jam physically exposed.
+            b.profile([(9,0),(25,0),(25,4),(9,4),(9,0)])
+            for q in range(6):a=q*math.tau/6;b.ball((9*math.cos(a),4,9*math.sin(a)),(2,.4,2),br)
+    else:raise KeyError(t)
+    return b.finish(.70)
+
+def _desserts(b,s,t):
+    n=s.count;w=s.width;l=s.length;np=b.np;wh=b.white;br=b.brown
+    if t in ('glazed_wedge','caramel_fan','cherry_cake','powder_layers','berry_section','prune_square','iced_round','custard_pie_wedge'):
+        wedge=t in ('glazed_wedge','custard_pie_wedge');square=t in ('powder_layers','prune_square','berry_section')
+        if t=='prune_square':b.box((0,0,0),(48,20,39))
+        else:
+            for j in range(6 if t in ('caramel_fan','powder_layers') else 4):
+                y=-14+j*5;tint=br if j%2==0 else wh
+                if wedge:b.wedge([(-25,-22),(25,-22),(0,29)],4,tint,y)
+                elif square:b.box((0,y,0),(48,4,39),tint)
+                else:b.profile([(0,y-2),(25,y-2),(25,y+2),(0,y+2)],color=tint)
+        if t=='caramel_fan':
+            for q in range(8):a=q*math.tau/8;b.wedge([(0,0),(25*math.cos(a),25*math.sin(a)),(25*math.cos(a+.65),25*math.sin(a+.65))],1,b.gold,17)
+        elif t=='cherry_cake':
+            for q in range(8):a=q*math.tau/8;b.ball((19*math.cos(a),13,19*math.sin(a)),(3,3,3),b.red)
+            for q in range(15):a=q*2.4;b.box((14*math.cos(a),13,14*math.sin(a)),(3,1,7),br,angle=a)
+        elif t=='berry_section':
+            for j in range(7):b.ball((-20+j*6.7,-3,20),(3,7,1.2),b.red);b.ball((-20+j*6.7,-2,21),(1,2,.4),wh)
+        elif t=='prune_square':
+            for q in range(7):a=q*2.4;b.ball((18*math.cos(a),10,14*math.sin(a)),(4,1,5),b.dark)
+        elif t=='powder_layers':b.scatter((0,16,0),21,17,100,br,(.6,.3,.6))
+        elif t=='glazed_wedge':b.wedge([(-25,-22),(25,-22),(0,29)],1,br,8);b.tube([(-21,6,-21),(0,8,25),(21,6,-21)],.5,b.gold)
+        elif t=='iced_round':
+            for q in range(9):a=q*math.tau/9;b.blade((0,9,0),a,3,21,b.red if q%2 else b.green,0)
+        else:
+            b.tube([(-25,-12,-22),(-25,9,-22),(0,11,-25),(25,9,-22),(25,-12,-22)],2)
+            b.scatter((0,8,0),15,15,12,b.green,(2,1,3))
+    elif t in ('biscuit_fence','puff_ring','cream_wheel','cream_threads','meringue_dome','glass_layers','fruit_custard','rice_pudding','grain_mould','ice_cone','ice_shards','milk_cup'):
+        if t=='biscuit_fence':
+            b.profile([(0,-20),(24,-20),(24,15),(0,15)],color=wh)
+            for q in range(17):a=q*math.tau/17;b.ball((24*math.cos(a),-1,24*math.sin(a)),(3,22,3))
+            b.scatter((0,16,0),19,19,25,b.red,(2,2,2))
+        elif t in ('puff_ring','cream_wheel'):
+            for yy in (-7,7):b.ring((0,yy,0),19,5)
+            b.ring((0,0,0),19,3,wh)
+            if t=='puff_ring':
+                for q in range(10):a=q*math.tau/10;b.ball((22*math.cos(a),14,22*math.sin(a)),(5,5,5))
+                for q in range(7):b.blade((0,5,0),q*math.tau/7,3,17,wh,4)
+            else:
+                for q in range(12):a=q*math.tau/12;b.ball((19*math.cos(a),0,19*math.sin(a)),(3.5,4,3.5),wh)
+                b.scatter((0,12,0),21,21,30,wh,(1,.4,2))
+        elif t in ('cream_threads','meringue_dome'):
+            b.profile([(0,-23),(24,-23),(24,-17),(0,-17)])
+            b.ball((0,-5,0),(21,25,21),wh)
+            if t=='cream_threads':
+                for j in range(15):
+                    y=-16+j*2.5;r=21*math.sqrt(max(.04,1-((y+5)/25)**2));b.tube([(r*math.cos(a),y+.6*math.sin(a*9+j),r*math.sin(a)) for a in np.linspace(0,math.tau,85)],.6,closed=True)
+            else:
+                for q in range(16):a=q*2.4;r=17*math.sqrt(q/16);b.profile([(0,0),(4,0),(3,5),(0,10)],(r*math.cos(a),5+(1-r/21)*15,r*math.sin(a)),wh)
+        elif t=='glass_layers':
+            b.profile([(0,-27),(15,-27),(23,25),(22,26),(20,19),(12,-23),(0,-23)],color=(.49,.58,.56))
+            for j in range(6):b.profile([(0,-19+j*7),(13+j*1.4,-19+j*7),(13+j*1.4,-13+j*7),(0,-13+j*7)],color=wh if j%2 else b.red)
+        elif t in ('rice_pudding','milk_cup','ice_shards'):
+            b.bowl();b.ball((0,-5,0),(25,4,25),wh)
+            if t=='rice_pudding':b.scatter((0,-1,0),23,23,70,b.color,(.8,.5,2))
+            elif t=='milk_cup':b.ball((0,-1,0),(23,.7,23),b.red);b.scatter((0,0,0),20,20,35,b.green,(.7,.4,1.4))
+            else:
+                for q in range(65):a=q*2.4;r=21*math.sqrt(q/65);y=-2+(21-r)*.7;b.wedge([(-2,-2),(3,-1),(0,4)],3,b.white,y);mesh,c,m,rr=b.parts[-1];b.parts[-1]=((__import__('calendar_renderer')._transformed(mesh,(r*math.cos(a),0,r*math.sin(a)))),c,m,rr)
+        elif t=='grain_mould':
+            b.profile([(0,-20),(25,-20),(18,17),(0,17)])
+            for q in range(17):a=q*math.tau/17;b.tube([(24*math.cos(a),-18,24*math.sin(a)),(18*math.cos(a),16,18*math.sin(a))],.7,br)
+            b.scatter((0,18,0),15,15,45,wh,(.7,.4,.7))
+        elif t=='ice_cone':
+            b.profile([(0,-31),(9,-28),(17,27),(0,29)])
+            b.tube([(0,-43,0),(0,-27,0)],1,br)
+            for q in range(7):a=q*math.tau/7;b.tube([(7*math.cos(a),-25,7*math.sin(a)),(16*math.cos(a),25,16*math.sin(a))],.6,wh)
+            b.scatter((0,28,0),12,12,20,b.green,(1,.5,2))
+        else:
+            b.profile([(0,-11),(26,-11),(29,-3),(27,4),(0,4)])
+            b.ball((0,3,0),(25,2,25),wh);b.scatter((0,5,0),23,23,22,br,(2.3,.9,2.3))
+    else:raise KeyError(t)
+    return b.finish(.85 if t in ('rice_pudding','milk_cup','ice_shards','glass_layers') else .70)
+
+def _pasta(b,s,t):
+    n=s.count;w=s.width;l=s.length;np=b.np;br=b.brown
+    if t in ('pasta_shell','pasta_ear','pasta_open_curl','pasta_flared_bell'):
+        pts=[];ix=[]
+        for j in range(17):
+            u=j/16
+            for q in range(25):
+                a=q/24*math.pi*(1.65 if t!='pasta_ear' else 2)
+                if t=='pasta_ear':r=25*u;x=r*math.cos(a);z=r*math.sin(a);y=12*(1-u*u)
+                elif t=='pasta_flared_bell':r=3+21*u;x=r*math.cos(a)*(1+.08*math.sin(a*7));z=r*math.sin(a)*(1+.08*math.sin(a*7));y=-27+54*u
+                elif t=='pasta_open_curl':r=8;x=r*math.cos(a);y=-26+52*u;z=r*math.sin(a)+4*math.sin(u*math.pi)
+                else:r=4+22*math.sin(u*math.pi*.8);x=r*math.cos(a);z=r*math.sin(a);y=-23+46*u
+                pts.append((x,y,z))
+        for j in range(16):
+            for q in range(24):a=j*25+q;c=a+25;ix.extend((a,c,a+1,a+1,c,c+1))
+        b.mesh(pts,ix)
+        if t=='pasta_shell':
+            for q in range(13):a=q/12*math.pi*1.65;b.tube([((4+22*math.sin(u*math.pi*.8))*math.cos(a),-23+46*u,(4+22*math.sin(u*math.pi*.8))*math.sin(a)) for u in np.linspace(0,1,30)],.6)
+        elif t=='pasta_ear':b.ring((0,0,0),25,1.6)
+    elif t in ('pasta_rib_tube','pasta_filled_tube','pasta_diagonal_roll'):
+        from calendar_renderer import lathe
+        b.add(lathe([(w-3,-l),(w,-l),(w,l),(w-3,l),(w-3,-l)],32))
+        for q in range(n):a=q*math.tau/n;b.tube([(w*math.cos(a),-l,w*math.sin(a)),(w*math.cos(a),l,w*math.sin(a))],.45)
+        if t=='pasta_diagonal_roll':b.tube([(w*math.cos(a),-l+a*l/math.pi,w*math.sin(a)) for a in np.linspace(0,math.tau,80)],.8,br)
+        if t=='pasta_filled_tube':
+            for yy in (-l,l):b.scatter((0,yy,0),w-3,w-3,25,br,(1,.5,1))
+    elif t in ('pasta_knot','pasta_twins','pasta_corkscrew','pasta_spiral_tube','pasta_taper_twist','pasta_handcoil'):
+        if t=='pasta_knot':
+            b.ring((0,0,0),15,6);b.ball((0,-7,9),(16,9,10));b.tube([(-15,0,0),(0,8,4),(15,0,0)],1.5,br)
+        elif t=='pasta_twins':
+            for ss in (-1,1):b.tube([(ss*4*math.cos(y*.18),y,ss*4*math.sin(y*.18)) for y in np.linspace(-31,31,85)],2.7)
+        elif t=='pasta_handcoil':
+            for j in range(9):b.ring((0,j*1.1,0),4+j*2.5,1.3+.25*math.sin(j))
+        else:
+            turns=3 if t=='pasta_corkscrew' else 5 if t=='pasta_spiral_tube' else 4
+            rad=10 if t=='pasta_corkscrew' else 6 if t=='pasta_spiral_tube' else 3
+            pts=[(rad*math.cos(a)* (math.sin(a/(turns*2)) if t=='pasta_taper_twist' else 1),-30+a*60/(math.tau*turns),rad*math.sin(a)) for a in np.linspace(0,math.tau*turns,100)]
+            b.tube(pts,2.4 if t!='pasta_spiral_tube' else 1.6)
+            if t=='pasta_corkscrew':
+                for p in (pts[0],pts[-1]):b.ring(p,2.4,.4,br)
+    elif t in ('pasta_ribbon_nest','pasta_broad_fold','pasta_twisted_sheet','pasta_frilled_ribbon','pasta_s_groove'):
+        if t=='pasta_ribbon_nest':
+            for j in range(8):b.tube([((12+j*1.6)*math.cos(a),j*1.2,(12+j*1.6)*math.sin(a)) for a in np.linspace(0,math.tau,70)],1.6,closed=True)
+        else:
+            pts=[];ix=[]
+            for j in range(33):
+                u=j/32;y=-31+62*u
+                for q in range(9):
+                    x=(q/8*2-1)*w;z=3*math.sin(u*math.pi*3)
+                    if t=='pasta_twisted_sheet':xx=x*math.cos(u*math.pi*2);z+=x*math.sin(u*math.pi*2);x=xx
+                    if t=='pasta_frilled_ribbon':z+=abs(q/4-1)**3*3*math.sin(u*math.pi*14)
+                    if t=='pasta_s_groove':z+=5*math.sin(x/w*math.pi)
+                    if t=='pasta_broad_fold':z+=12*math.cos(u*math.pi*3)
+                    pts.append((x,y,z))
+            for j in range(32):
+                for q in range(8):a=j*9+q;c=a+9;ix.extend((a,c,a+1,a+1,c,c+1))
+            b.mesh(pts,ix)
+    elif t in ('pasta_wheel','pasta_fins','pasta_star_hole','pasta_ring','pasta_rice','pasta_toasted_beads','pasta_grooved_pillow'):
+        if t=='pasta_wheel':
+            b.ring((0,0,0),23,2);b.ring((0,0,0),5,2)
+            for q in range(n):a=q*math.tau/n;b.tube([(5*math.cos(a),0,5*math.sin(a)),(23*math.cos(a),0,23*math.sin(a))],1.3)
+            for q in range(27):a=q*math.tau/27;b.ball((25*math.cos(a),0,25*math.sin(a)),(1.3,2,1.3))
+        elif t=='pasta_fins':
+            b.tube([(0,-27,0),(0,27,0)],5)
+            for j in range(10):b.profile([(5,0),(19,0),(19,1.3),(5,1.3),(5,0)],(0,-24+j*5,0))
+        elif t=='pasta_star_hole':
+            for q in range(5):a=q*math.tau/5;b.wedge([(7*math.cos(a-.3),7*math.sin(a-.3)),(25*math.cos(a),25*math.sin(a)),(7*math.cos(a+.3),7*math.sin(a+.3))],4)
+            b.ring((0,0,0),7,2)
+        elif t=='pasta_ring':b.ring((0,0,0),22,4)
+        elif t=='pasta_rice':b.ball((0,0,0),(10,28,7));b.tube([(0,-23,7),(2,0,8),(0,23,7)],.25,br)
+        elif t=='pasta_toasted_beads':
+            for j in range(n):a=j*2.4;r=22*math.sqrt(j/n);b.ball((r*math.cos(a),j%4*3,r*math.sin(a)),(3,3,3));b.ball((r*math.cos(a),j%4*3+2.6,r*math.sin(a)),(.5,.5,.5),br)
+        else:
+            b.ball((0,0,0),(17,12,25));b.ball((0,3,11),(7,3,12),br)
+            for j in range(7):b.tube([(-13,-5+j*3,-13),(0,5+j*.4,-18),(13,-5+j*3,-13)],.6)
+    else:raise KeyError(t)
+    return b.finish(.65)
+
+def _savory(b,s,t):
+    n=s.count;np=b.np;br=b.brown;wh=b.white;g=b.green
+    if t in ('rice_mound','rice_bowl','longrice_heap','rice_mountain','herb_grains','noodle_bowl_egg','noodle_wide_bowl','black_noodle_mound','noodle_spiced_bowl','noodle_coils_herbs','noodle_mat'):
+        if t in ('rice_bowl','noodle_bowl_egg','noodle_wide_bowl','noodle_spiced_bowl'):b.bowl();base=-6
+        else:b.plate();base=-16
+        if t.startswith('rice') or t in ('longrice_heap','herb_grains'):
+            for j in range(n):
+                a=j*2.4;r=24*math.sqrt(j/n);height=(24-r)*(1.9 if t=='rice_mountain' else .55 if t!='rice_bowl' else .06)
+                b.ball((r*math.cos(a),base+height,r*math.sin(a)),(.8 if t!='herb_grains' else 1.2,.6,2 if t in ('longrice_heap','rice_mound','rice_mountain') else 1.2),g if t=='herb_grains' and j%2 else b.color)
+        else:
+            for j in range(20):
+                if t=='noodle_mat':pts=[(-24+q*2.5,base+j%3*.5,(j-10)*2) for q in range(20)]
+                else:pts=[((4+j)*math.cos(a),base+j%4*.8,(4+j)*math.sin(a)) for a in np.linspace(j,j+math.tau*1.3,70)]
+                b.tube(pts,1.2 if t=='noodle_wide_bowl' else .55,br if t=='noodle_bowl_egg' else wh)
+            if t=='noodle_bowl_egg':b.ball((9,base+5,0),(7,2,10),wh);b.ball((9,base+7,0),(3,1.5,4),b.gold)
+            elif t=='black_noodle_mound':b.ball((0,base+5,0),(17,3,17),b.dark)
+            elif t=='noodle_spiced_bowl':
+                for j in range(5):b.box((-16+j*8,base+6,-5),(6,4,7),b.gold);b.ball((-16+j*8,base+8,-5),(1.2,.4,1.2),br)
+            elif t=='noodle_coils_herbs':
+                for q in range(4):b.blade((16,base+5,-4),q*.3,2,18,g)
+            else:
+                for q in range(6):b.tube([(-15+q*6,base+4,-12),(-10+q*5,base+4,12)],.8,g)
+    elif t in ('rice_cone','egg_blanket','seaweed_cigar','grain_cake','pointed_croquette','leafy_triangle','rolled_spiral_pie','folded_pizza','fried_flat_half','dumpling_fold','dumpling_topknot','dumpling_fourcorners','dumpling_earring'):
+        if t=='rice_cone':
+            b.profile([(0,-27),(23,-27),(20,-8),(6,22),(0,31)])
+            for j in range(55):a=j*2.4;yy=-23+j*48/55;r=23*(1-(yy+23)/65);b.ball((r*math.cos(a),yy,r*math.sin(a)),(.9,.8,.9),br)
+        elif t=='egg_blanket':b.ball((0,0,0),(29,14,18),b.gold);b.tube([(-17,12,0),(0,15,2),(17,12,0)],2,b.red)
+        elif t=='seaweed_cigar':
+            b.profile([(0,-29),(7,-29),(7,29),(0,29)],color=b.dark)
+            for yy in (-29,29):b.profile([(0,yy),(6,yy),(0,yy+.1)],color=wh)
+        elif t=='grain_cake':
+            b.profile([(0,-9),(27,-9),(28,7),(0,7)]);b.scatter((0,8,0),24,24,60,b.gold,(.8,.4,.8))
+        elif t=='pointed_croquette':
+            b.profile([(0,-31),(9,-20),(16,0),(9,20),(0,31)])
+            for q in range(17):a=q*2.4;b.ball((12*math.cos(a),15*math.sin(a),12),(.8,.8,.8),br)
+            b.ball((0,0,12),(10,17,2),br)
+        elif t=='leafy_triangle':
+            for j in range(7):b.wedge([(-25,-20),(25,-20),(0,27)],1.3,wh if j%2 else b.color,-5+j*1.5)
+            b.tube([(-20,2,-19),(0,2,22),(20,2,-19)],1.5,g)
+        elif t=='rolled_spiral_pie':b.tube([(r*math.cos(a),0,r*math.sin(a)) for a in np.linspace(0,math.tau*3,120) for r in [2+a*1.3]],3.2)
+        elif t=='dumpling_topknot':
+            b.profile([(0,-25),(21,-25),(25,-10),(16,11),(6,24),(5,31),(0,32)],color=wh)
+            for q in range(16):a=q*math.tau/16;b.tube([(23*math.cos(a),-10,23*math.sin(a)),(13*math.cos(a),13,13*math.sin(a)),(5*math.cos(a),30,5*math.sin(a))],.6,br)
+        elif t=='dumpling_fourcorners':
+            b.box((0,-4,0),(35,9,35),wh);b.ball((0,0,0),(15,12,15),wh)
+            for q in range(4):a=q*math.pi/2+.8;b.blade((18*math.cos(a),-2,18*math.sin(a)),a+math.pi/2,6,24,wh,7)
+        elif t=='dumpling_earring':b.ring((0,0,0),14,5,wh);b.ball((0,-6,6),(17,8,12),wh);b.tube([(-15,0,0),(0,9,3),(15,0,0)],.8,br)
+        else:
+            b.ball((0,0,0),(31 if t in ('folded_pizza','fried_flat_half') else 27,12 if t=='folded_pizza' else 7,18))
+            for q in range(n):a=q*math.pi/max(1,n-1);b.ball(((30 if t!='dumpling_fold' else 26)*math.cos(a),1,17*math.sin(a)),(2,2,2),br)
+            if t=='fried_flat_half':
+                for j in range(20):a=j*2.4;r=math.sqrt(j/20);b.ball((22*r*math.cos(a),6,12*r*math.sin(a)),(1.5,1,1.5))
+            elif t=='folded_pizza':b.tube([(-27,6,-7),(0,13,-9),(27,6,-7)],2,br)
+            else:b.tube([(-24,3,-12),(0,7,-15),(24,3,-12)],1,wh)
+    else:raise KeyError(t)
+    return b.finish(.85 if t in ('rice_bowl','noodle_bowl_egg','noodle_wide_bowl','noodle_spiced_bowl') else .70)
+
+# Dispatch is explicit and derived from the section boundaries of the authoring table.
+_KEYS=[r[0] for r in _DATA]
+_FLOWER_KEYS=set(_KEYS[:_KEYS.index('ackee')])
+_FRUIT_KEYS=set(_KEYS[_KEYS.index('ackee'):_KEYS.index('pine_nut')])
+_SEED_KEYS=set(_KEYS[_KEYS.index('pine_nut'):_KEYS.index('aloe_vera')])
+_ORGAN_KEYS=set(_KEYS[_KEYS.index('aloe_vera'):_KEYS.index('ciabatta')])
+_BAKED_KEYS=set(_KEYS[_KEYS.index('ciabatta'):_KEYS.index('sachertorte')])
+_DESSERT_KEYS=set(_KEYS[_KEYS.index('sachertorte'):_KEYS.index('conchiglie')])
+_PASTA_KEYS=set(_KEYS[_KEYS.index('conchiglie'):_KEYS.index('risotto')])
+_SAVORY_KEYS=set(_KEYS[_KEYS.index('risotto'):])
+
+def geometry(spec,color):
+    b=_Builder(color);k=spec.key;t=_TYPES[k]
+    if t=='custard_pie_wedge':return _desserts(b,spec,t)
+    for keys,fn in ((_FLOWER_KEYS,_flowers),(_FRUIT_KEYS,_fruits),(_SEED_KEYS,_seeds),(_ORGAN_KEYS,_organs),(_BAKED_KEYS,_baked),(_DESSERT_KEYS,_desserts),(_PASTA_KEYS,_pasta),(_SAVORY_KEYS,_savory)):
+        if k in keys:return fn(b,spec,t)
+    raise KeyError(k)
+
+
+
+
+SUBJECT_THEMES=MappingProxyType({'hepatica': '꽃의 정원', 'pulmonaria': '꽃의 정원', 'primula': '꽃의 정원', 'adonis': '꽃의 정원', 'eranthis': '꽃의 정원', 'trillium': '꽃의 정원', 'uvularia': '꽃의 정원', 'erythronium': '꽃의 정원', 'fritillaria': '꽃의 정원', 'leucocoryne': '꽃의 정원', 'camassia': '꽃의 정원', 'sparaxis': '꽃의 정원', 'ixia': '꽃의 정원', 'tigridia': '꽃의 정원', 'watsonia': '꽃의 정원', 'verbena': '꽃의 정원', 'lantana': '꽃의 정원', 'pentas': '꽃의 정원', 'nemesia': '꽃의 정원', 'diascia': '꽃의 정원', 'torenia': '꽃의 정원', 'bacopa': '꽃의 정원', 'osteospermum': '꽃의 정원', 'calceolaria': '꽃의 정원', 'cleome': '꽃의 정원', 'corydalis': '꽃의 정원', 'corylopsis': '꽃의 정원', 'stachyurus': '꽃의 정원', 'dicentra_cucullaria': '꽃의 정원', 'parnassia': '꽃의 정원', 'abelia': '꽃의 정원', 'weigela': '꽃의 정원', 'deutzia': '꽃의 정원', 'philadelphus': '꽃의 정원', 'kerria': '꽃의 정원', 'chaenomeles': '꽃의 정원', 'spiraea': '꽃의 정원', 'exochorda': '꽃의 정원', 'ceanothus': '꽃의 정원', 'skimmia': '꽃의 정원', 'ackee': '과수원과 열대의 과일', 'bael': '과수원과 열대의 과일', 'medlar': '과수원과 열대의 과일', 'loquat': '과수원과 열대의 과일', 'salak': '과수원과 열대의 과일', 'santol': '과수원과 열대의 과일', 'langsat': '과수원과 열대의 과일', 'jabuticaba': '과수원과 열대의 과일', 'sapodilla': '과수원과 열대의 과일', 'mamey_sapote': '과수원과 열대의 과일', 'abiu': '과수원과 열대의 과일', 'canistel': '과수원과 열대의 과일', 'lucuma': '과수원과 열대의 과일', 'feijoa': '과수원과 열대의 과일', 'pepino': '과수원과 열대의 과일', 'tamarillo': '과수원과 열대의 과일', 'horned_melon': '과수원과 열대의 과일', 'finger_lime': '과수원과 열대의 과일', 'buddhas_hand': '과수원과 열대의 과일', 'rose_apple': '과수원과 열대의 과일', 'bilimbi': '과수원과 열대의 과일', 'ambarella': '과수원과 열대의 과일', 'sea_buckthorn': '과수원과 열대의 과일', 'blackcurrant': '과수원과 열대의 과일', 'redcurrant': '과수원과 열대의 과일', 'gooseberry': '과수원과 열대의 과일', 'saskatoon': '과수원과 열대의 과일', 'hawthorn': '과수원과 열대의 과일', 'mulberry_fruit': '과수원과 열대의 과일', 'cloudberry': '과수원과 열대의 과일', 'lingonberry': '과수원과 열대의 과일', 'cranberry': '과수원과 열대의 과일', 'pine_nut': '씨앗과 견과의 세계', 'candlenut': '씨앗과 견과의 세계', 'pili_nut': '씨앗과 견과의 세계', 'kola_nut': '씨앗과 견과의 세계', 'areca_nut': '씨앗과 견과의 세계', 'nutmeg': '씨앗과 견과의 세계', 'tonka_bean': '씨앗과 견과의 세계', 'coco_de_mer': '씨앗과 견과의 세계', 'lotus_seed': '씨앗과 견과의 세계', 'ginkgo_seed': '씨앗과 견과의 세계', 'water_caltrop': '씨앗과 견과의 세계', 'foxnut': '씨앗과 견과의 세계', 'sunflower_seed': '씨앗과 견과의 세계', 'pumpkin_seed': '씨앗과 견과의 세계', 'sesame_capsule': '씨앗과 견과의 세계', 'flax_capsule': '씨앗과 견과의 세계', 'castor_capsule': '씨앗과 견과의 세계', 'coffee_bean': '씨앗과 견과의 세계', 'cacao_bean': '씨앗과 견과의 세계', 'guarana_seed': '씨앗과 견과의 세계', 'cardamom_pod': '씨앗과 견과의 세계', 'star_anise': '씨앗과 견과의 세계', 'sacha_inchi': '씨앗과 견과의 세계', 'moringa_seed': '씨앗과 견과의 세계', 'quinoa_panicle': '씨앗과 견과의 세계', 'buckwheat_seed': '씨앗과 견과의 세계', 'pomegranate_aril': '씨앗과 견과의 세계', 'rice_grain': '씨앗과 견과의 세계', 'barley_grain': '씨앗과 견과의 세계', 'maize_kernel': '씨앗과 견과의 세계', 'aloe_vera': '식물의 생장 구조', 'agave': '식물의 생장 구조', 'echeveria': '식물의 생장 구조', 'haworthia': '식물의 생장 구조', 'lithops': '식물의 생장 구조', 'saguaro': '식물의 생장 구조', 'barrel_cactus': '식물의 생장 구조', 'prickly_pear': '식물의 생장 구조', 'fishbone_cactus': '식물의 생장 구조', 'rhipsalis': '식물의 생장 구조', 'baseball_plant': '식물의 생장 구조', 'pony_tail_palm': '식물의 생장 구조', 'air_plant': '식물의 생장 구조', 'spanish_moss': '식물의 생장 구조', 'resurrection_plant': '식물의 생장 구조', 'clubmoss': '식물의 생장 구조', 'quillwort': '식물의 생장 구조', 'welwitschia': '식물의 생장 구조', 'baobab_pod': '식물의 생장 구조', 'kapok_pod': '식물의 생장 구조', 'sweetgum_ball': '식물의 생장 구조', 'eucalyptus_capsule': '식물의 생장 구조', 'acacia_pod': '식물의 생장 구조', 'wisteria_pod': '식물의 생장 구조', 'hakea_pod': '식물의 생장 구조', 'banksia_cone': '식물의 생장 구조', 'sycamore_seed': '식물의 생장 구조', 'ash_samara': '식물의 생장 구조', 'elm_samara': '식물의 생장 구조', 'bladder_senna': '식물의 생장 구조', 'ciabatta': '세계의 빵', 'pumpernickel': '세계의 빵', 'injera': '세계의 빵', 'lavash': '세계의 빵', 'grissini': '세계의 빵', 'knackebrod': '세계의 빵', 'simit': '세계의 빵', 'pide': '세계의 빵', 'english_muffin': '세계의 빵', 'crumpet': '세계의 빵', 'arepa': '세계의 빵', 'cornbread': '세계의 빵', 'mantou': '세계의 빵', 'fa_gao': '세계의 빵', 'appam': '세계의 빵', 'idli': '세계의 빵', 'parotta': '세계의 빵', 'michetta': '세계의 빵', 'bread_bowl': '세계의 빵', 'sfogliatella': '작은 과자와 페이스트리', 'palmiers': '작은 과자와 페이스트리', 'kouign_amann': '작은 과자와 페이스트리', 'canele': '작은 과자와 페이스트리', 'pastel_de_nata': '작은 과자와 페이스트리', 'linzer_cookie': '작은 과자와 페이스트리', 'stroopwafel': '작은 과자와 페이스트리', 'florentine': '작은 과자와 페이스트리', 'biscotti': '작은 과자와 페이스트리', 'tuille': '작은 과자와 페이스트리', 'ladyfinger': '작은 과자와 페이스트리', 'amaretti': '작은 과자와 페이스트리', 'polvoron': '작은 과자와 페이스트리', 'shortbread': '작은 과자와 페이스트리', 'galette_bretonne': '작은 과자와 페이스트리', 'fortune_cookie': '작은 과자와 페이스트리', 'cigarette_cookie': '작은 과자와 페이스트리', 'jammie_wheel': '작은 과자와 페이스트리', 'rock_cake': '작은 과자와 페이스트리', 'sachertorte': '층과 크림의 디저트', 'dobos_torte': '층과 크림의 디저트', 'black_forest': '층과 크림의 디저트', 'tiramisu': '층과 크림의 디저트', 'charlotte_cake': '층과 크림의 디저트', 'fraiser': '층과 크림의 디저트', 'saint_honore': '층과 크림의 디저트', 'paris_brest': '층과 크림의 디저트', 'mont_blanc': '층과 크림의 디저트', 'baked_alaska': '층과 크림의 디저트', 'trifle': '층과 크림의 디저트', 'clafoutis': '층과 크림의 디저트', 'far_breton': '층과 크림의 디저트', 'rice_pudding': '층과 크림의 디저트', 'semolina_halva': '층과 크림의 디저트', 'kulfi': '층과 크림의 디저트', 'granita': '층과 크림의 디저트', 'cassata': '층과 크림의 디저트', 'malabi': '층과 크림의 디저트', 'conchiglie': '파스타의 조형', 'orecchiette': '파스타의 조형', 'rigatoni': '파스타의 조형', 'tortellini': '파스타의 조형', 'tagliatelle': '파스타의 조형', 'pappardelle': '파스타의 조형', 'cannelloni': '파스타의 조형', 'rotelle': '파스타의 조형', 'radiatori': '파스타의 조형', 'cavatappi': '파스타의 조형', 'gemelli': '파스타의 조형', 'strozzapreti': '파스타의 조형', 'garganelli': '파스타의 조형', 'campanelle': '파스타의 조형', 'mafaldine': '파스타의 조형', 'stelline': '파스타의 조형', 'anellini': '파스타의 조형', 'risoni': '파스타의 조형', 'fregola': '파스타의 조형', 'gnocchi': '파스타의 조형', 'cavatelli': '파스타의 조형', 'trofie': '파스타의 조형', 'busiate': '파스타의 조형', 'casarecce': '파스타의 조형', 'pici': '파스타의 조형', 'risotto': '밥과 면, 속을 채운 반죽', 'arancini': '밥과 면, 속을 채운 반죽', 'omurice': '밥과 면, 속을 채운 반죽', 'jumeok_bap_cylinder': '밥과 면, 속을 채운 반죽', 'congee': '밥과 면, 속을 채운 반죽', 'polenta': '밥과 면, 속을 채운 반죽', 'tabouleh': '밥과 면, 속을 채운 반죽', 'biryani': '밥과 면, 속을 채운 반죽', 'nasi_tumpeng': '밥과 면, 속을 채운 반죽', 'soba': '밥과 면, 속을 채운 반죽', 'naengmyeon': '밥과 면, 속을 채운 반죽', 'kalguksu': '밥과 면, 속을 채운 반죽', 'jajangmyeon': '밥과 면, 속을 채운 반죽', 'laksa': '밥과 면, 속을 채운 반죽', 'bun_cha': '밥과 면, 속을 채운 반죽', 'pierogi': '밥과 면, 속을 채운 반죽', 'khinkali': '밥과 면, 속을 채운 반죽', 'manti': '밥과 면, 속을 채운 반죽', 'pelmeni': '밥과 면, 속을 채운 반죽', 'chebureki': '밥과 면, 속을 채운 반죽', 'kibbeh': '밥과 면, 속을 채운 반죽', 'borek': '밥과 면, 속을 채운 반죽', 'spanakopita': '밥과 면, 속을 채운 반죽', 'quiche': '밥과 면, 속을 채운 반죽', 'calzone': '밥과 면, 속을 채운 반죽'})
--- before/src/decade_botanical_b03_46.py
+++ after/src/decade_botanical_b03_46.py
@@ -0,0 +1,551 @@
+"""Authored festival and ritual objects, not ordinary-month theme filler.
+
+All objects are recognizable cultural artifacts. Event metadata is conservative:
+regional events absent from the application's schema retain an empty event list.
+No country-specific dates are assigned here. See ready manifest for source scope.
+"""
+import math
+from types import MappingProxyType
+from calendar_catalog import ObjectSpec
+from decade_botanical_b02_46 import _Builder
+
+# key|Korean name|color|construction|event kind (blank means unsupported)|structure
+_ROWS='''
+julbock|율보크 짚염소|C5B28A|straw_goat|christmas|빨간 끈으로 묶은 짚 몸통과 네 다리 및 굽은 뿔
+himmeli|힘멜리|C8BC9A|straw_mobile|christmas|가는 짚대가 빈 팔면체를 이루는 입체 모빌
+weihnachtspyramide|크리스마스 피라미드|B8A584|rotor_pyramid|christmas|층층이 놓인 원반과 위의 큰 바람개비 회전자
+schwibbogen|슈비프보겐|C1AE88|candle_arch|christmas|위에 촛불이 일렬로 선 나무 반원 아치
+raeuchermann|로이헤르만|B6A184|incense_smoker|christmas|입에 작은 파이프를 문 속 빈 나무 사람 인형
+moravian_star|헤른후트 별|CEC7A7|many_point_star|christmas|여러 방향으로 길게 솟는 다면체 입체 별
+christmas_stocking|크리스마스 양말|B9908C|stocking|christmas|넓은 흰 입구와 옆으로 굽은 발끝이 있는 긴 천 양말
+christmas_cracker|크리스마스 크래커|C1A38F|cracker|christmas|중앙 원통 양쪽에 주름진 종이 날개와 묶음끈
+advent_calendar|대림절 달력|B7AB95|calendar_doors|christmas|여러 작은 여닫이 문이 모인 집 모양의 달력
+christmas_bauble|유리 크리스마스 구슬|B8AB9C|glass_bauble|christmas|얇은 유리 구 아래 돌출부와 위의 금속 캡 및 고리
+paper_chain|크리스마스 종이사슬|BDA897|paper_chain|christmas|납작한 종이 띠 고리가 서로 직각으로 이어진 사슬
+nativity_manger|성탄 구유|BDAE92|manger|christmas|교차한 나무 받침과 사각 건초 요람 속 작은 포대기
+straw_star|짚별 장식|C5BA99|flat_straw_star|christmas|납작한 방사형 짚대 여덟 방향을 묶은 별
+jultomte|율톰테 인형|B7A099|gnome|christmas|눈을 덮는 높은 구부러진 모자와 긴 흰 수염
+mari_lwyd|마리 루이드|C1BCAF|horse_skull_pole|christmas|긴 말 두개골 모형 아래 흰 천과 옆의 긴 리본
+parol|파롤|C7B48E|star_lantern|christmas|대나무 틀의 큰 오각 별등과 아래 두 긴 술
+hongbao|홍바오|C49B90|red_envelope|lunar_new_year|접힌 뒷면 덮개와 금빛 테두리를 가진 붉은 돈 봉투
+firecracker_chain|폭죽 타래|BE9385|firecracker_chain|lunar_new_year|굵은 중심 줄 양쪽에 짧은 원통 폭죽이 촘촘하게 달림
+chinese_lion_head|중국 사자춤 머리|BEA58D|chinese_lion|lunar_new_year|크게 튀어나온 둥근 눈과 뿔 및 넓은 수염이 있는 탈
+parade_dragon|용춤 꼭두각시|B4AC8B|dragon_puppet|lunar_new_year|긴 용 몸통의 여러 고리와 아래 조종 막대
+palace_lantern|궁등|BAA990|palace_lantern|lunar_new_year|각진 기둥과 처마 지붕을 가진 육각 매달림 등
+rabbit_lantern|토끼등|CBC4AD|rabbit_lantern|lunar_new_year|긴 귀가 선 종이 토끼 몸체와 아래 작은 수레바퀴
+lotus_lantern|연꽃등|C6A8B2|lotus_lantern||겹친 종이 연꽃잎 사이 둥근 빈 등 몸체
+zoumadeng|주마등|C4B797|revolving_lantern|lunar_new_year|통 안의 회전축과 윗바람개비 및 바깥 종이 창
+sky_lantern|천등|CFC7AE|sky_lantern||위가 부푼 종이 주머니와 열린 밑고리의 십자 틀
+yuanbao|위안바오|C5B67E|sycee|lunar_new_year|가운데가 낮고 양끝이 위로 들린 배 모양 금괴
+cay_neu|꺼이네우|B6B899|newyear_pole|lunar_new_year|긴 대나무 장대 끝의 둥근 고리와 매달린 작은 장식
+chinese_endless_knot|중국 매듭 장식|BC9A91|endless_knot|lunar_new_year|격자로 교차하는 끈과 아래 긴 술의 길상 매듭
+daruma|다루마|BBA399|daruma|new_year|바닥이 둥근 오뚝이 몸체에 깊은 눈썹과 큰 두 눈
+shishimai_head|시시마이 머리|B59E85|japanese_lion|new_year|각진 나무 얼굴의 넓은 이빨 입과 뒤로 드리운 천
+akabeko|아카베코|B79A8F|bobble_ox|new_year|낮고 긴 종이소 몸체와 따로 흔들리는 작은 머리
+inu_hariko|이누하리코|C6C0AB|paper_dog|new_year|앞가슴이 곧고 꼬리가 위로 말린 통통한 종이 개 인형
+maneki_neko|마네키네코|C9C4B2|beckoning_cat||곧게 앉은 고양이 인형의 위로 든 앞발과 목방울
+hina_dolls|히나 인형|B8A59F|hina_pair||층층이 넓어지는 예복 위 두 작은 얼굴과 부채
+kabuto_display|고가쓰 가부토|B5AC8D|festival_helmet|children|넓게 펼쳐진 목가리개와 앞의 큰 초승달형 장식 투구
+koinobori|고이노보리|B6AF9E|carp_streamer|children|입고리가 열린 긴 천 물고기와 두 갈래 꼬리
+ tanabata_kazari|다나바타 장식|B9B2AB|festival_streamers||종이 공 아래 폭이 다른 긴 종이 띠가 여러 겹 늘어짐
+teru_teru_bozu|테루테루보즈|CCC9B9|weather_doll||둥근 머리를 묶은 흰 천이 아래로 넓게 펼쳐진 인형
+ema_plaque|에마|BCAE90|votive_plaque|new_year|오각 지붕 모양 나무판과 두 구멍의 매다는 끈
+omikuji|오미쿠지|CBC7B9|tied_fortune|new_year|접힌 긴 종이의 가운데를 묶고 양끝을 늘어뜨린 매듭
+tsurushi_kazari|쓰루시 장식|B9A6A2|doll_mobile||둥근 고리 아래 여러 줄로 매달린 작은 천 주머니 인형
+jegi|제기|C2B9A6|kick_shuttle|lunar_new_year|납작한 무게추 위 얇은 종이 띠가 풍성하게 펼쳐짐
+jangseung|장승|AF9D82|guardian_post||긴 나무 몸체에 크게 새긴 눈과 이빨 및 높은 관
+sotdae|솟대|B3A78B|bird_pole||긴 나무 기둥 위 가로로 앉은 간결한 나무 새
+hahoetal|하회탈|BAA287|hahoetal||볼록한 광대와 비대칭 눈 및 따로 움직이는 아래턱
+cheoyong_mask|처용탈|BAA192|cheoyong||넓은 붉은 얼굴 위 검은 관과 옆의 꽃모양 장식
+ dano_fan|단오선|C3B99D|festival_fan||방사형 대나무 살이 보이는 둥근 종이 부채
+vajra|금강저|B5AC8E|vajra||양끝의 여러 금속 갈래가 안으로 모이는 짧은 의식구
+ghanta|금강령|B6AE96|vajra_bell||큰 종 몸체 위 짧은 금강저 모양 손잡이
+prayer_wheel|마니차|B6A58A|prayer_wheel||긴 손잡이 위 회전 원통과 옆으로 뻗은 사슬추
+phurba|푸르바|AFA68D|ritual_dagger||세 면의 긴 쐐기 날 위 세 얼굴과 짧은 금강저 손잡이
+torma|토르마|C3A993|ritual_sculpture||높은 반죽 원뿔 둘레에 불꽃형 판과 둥근 버터 장식
+mandala_offering|만다라 공양구|BCAE88|offering_tiers||크기가 줄어드는 세 원반과 중앙 높은 꼭대기
+kapala|카팔라|B8B19C|skull_cup||치아가 없는 두개골 윗부분 모양의 얕은 잔과 삼각 받침
+khakkhara|석장|B5AC90|ring_staff||긴 지팡이 끝의 빈 원형 금속 틀에 여러 고리가 달림
+gohei|고헤이|C7C3B3|paper_wand||곧은 나무 막대 양옆의 넓은 지그재그 흰 종이
+nilavilakku|닐라빌라쿠|B8AE88|standing_oil_lamp|lights|높은 금속 기둥 위 넓은 기름 접시와 새 모양 꼭대기
+deepalakshmi|디팔락슈미|B7A98A|woman_lamp|lights|두 손으로 얕은 등잔을 받쳐 든 긴 치마의 금속 인물
+dhunuchi|두누치|B7A58D|clay_censer||잘록한 높은 발과 밖으로 크게 벌어진 흙 향로
+aarti_thali|아르티 탈리|BCAA87|ritual_tray|lights|낮은 금속 공양 접시와 중앙의 큰 불꽃형 다구 등잔
+kalash|칼라시|C0B18E|sacred_pot|lights|넓은 금속 단지 입에서 펼친 잎과 위의 코코넛
+pichkari|피치카리|B4AD9C|water_syringe||긴 원통의 옆 손잡이와 뒤로 뺀 물총 피스톤
+ravana_effigy|라바나 허수아비|BDA899|ten_head_effigy||넓은 몸통 위 가로로 펼쳐진 열 머리와 긴 왕관
+ garba_pot|가르바 항아리|BAA58A|perforated_pot||몸체 전체에 여러 빈 구멍이 난 둥근 흙 항아리
+lakshmi_paduka|락슈미 파두카|B9AB85|sacred_footprints|lights|발가락과 발바닥 윤곽이 솟은 한 쌍의 작은 금속 발
+shofar|쇼파르|BAAB8D|ram_horn||좁은 취구에서 넓어지며 크게 굽은 마디진 양뿔
+etrog_box|에트로그 상자|BAB5A6|citron_box||타원 금속 상자 아래 네 발과 위 힌지 및 손잡이
+lulav_bundle|룰라브|B4B89B|palm_bundle||중앙의 긴 곧은 야자 잎과 양옆 낮은 잎가지 묶음
+havdalah_candle|하브달라 초|C6BCA5|braided_candle||여러 가닥 왁스가 꼬여 하나가 되는 굵은 초
+besamim_tower|브사밈 향료함|B7B5A6|spice_tower||빈 창이 난 금속 탑 몸체 아래 높은 발과 작은 깃발
+seder_plate|세데르 접시|C3BDA9|six_well_plate||커다란 원형 접시 둘레의 여섯 독립된 오목한 자리
+megillah_case|메길라 두루마리함|B8AF9E|scroll_case||긴 원통 함의 위아래 둥근 손잡이와 옆 작은 말림축
+misbaha|미스바하|B8B19B|prayer_beads|crescent|긴 타원으로 이어진 작은 구슬과 하나의 긴 술
+mabkhara|마브카라|B7A88B|square_censer|crescent|네 발 위 각진 향로 몸체와 높게 열린 사각 입
+seven_point_pinata|칠각 피냐타|BDB09C|seven_cone_pinata|christmas|둥근 종이 몸체에서 일곱 원뿔이 솟고 끝에 종이 술
+bauta_mask|바우타 가면|CEC8B5|bauta||코 아래가 앞으로 돌출되어 턱선이 넓게 벌어진 흰 탈
+plague_doctor_mask|메디코 델라 페스테 가면|BCBAAF|plague_mask||두 둥근 눈구멍 아래 아주 길게 뻗은 새부리 모양 코
+barong_mask|바롱 가면|B9AA92|barong||넓은 턱과 굵은 이빨 및 양옆 큰 둥근 귀의 의례 탈
+rangda_mask|랑다 가면|B7A195|rangda||크게 튀어나온 눈과 긴 송곳니 및 아래로 길게 나온 혀
+kukeri_mask|쿠케리 가면|B6AA98|kukeri||높은 원뿔 머리장식에 격자 천과 옆의 긴 방울줄
+buso_mask|부쇼 가면|B6A18D|buso||큰 두 뿔의 나무 얼굴 둘레를 감싸는 두꺼운 양털
+catrina_figure|카트리나 인형|C3B9AA|skeleton_lady||넓은 모자를 쓴 해골 얼굴 아래 드러난 갈비와 긴 치마
+gegant|제간트|BAAB9D|processional_giant||높은 치마형 운반 틀 위 큰 머리와 가는 팔의 행렬 인형
+'''
+_DATA=[[v.strip() for v in line.split('|')] for line in _ROWS.strip().splitlines()]
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_b03_'+k,'#'+c,1,1,24,30,f) for k,n,c,t,e,f in _DATA})
+_TYPES={k:t for k,n,c,t,e,f in _DATA}
+EVENT_KINDS=MappingProxyType({k:[e] if e else [] for k,n,c,t,e,f in _DATA})
+SUBJECT_THEMES=MappingProxyType({k:'세계의 명절과 의례 물건' for k in SUBJECTS})
+
+def geometry(spec,color):
+    import numpy as np
+    from calendar_renderer import lathe,_transformed,rotation
+    b=_Builder(color);k=spec.key;t=_TYPES[k];wh=b.white;br=b.brown;g=b.green;gold=b.gold;red=b.red;dark=b.dark
+    def stick(points,r=.8,c=None):b.tube(points,r,color if c is None else c)
+    def candle(x,y,z,h=12):
+        b.profile([(0,0),(1.8,0),(1.8,h),(0,h)],(x,y,z),wh);b.ball((x,y+h+2,z),(1,2.4,.9),gold)
+    def octa(cx,cy,cz,r,h,c=None):
+        pts=[(cx,cy+h,cz),(cx,cy-h,cz),(cx+r,cy,cz),(cx,cy,cz+r),(cx-r,cy,cz),(cx,cy,cz-r)]
+        for a,d in ((2,3),(3,4),(4,5),(5,2)):
+            for top in (0,1):stick([pts[top],pts[a],pts[d],pts[top]],.5,c)
+    def cone(p,tip,r,c=None):
+        p=np.asarray(p,dtype=float);tip=np.asarray(tip,dtype=float);axis=tip-p;axis/=np.linalg.norm(axis);up=np.eye(3)[np.argmin(abs(axis))];side=np.cross(axis,up);side/=np.linalg.norm(side);other=np.cross(axis,side);pts=[];ix=[]
+        for q in range(17):a=q*math.tau/16;pts.append(p+r*(side*math.cos(a)+other*math.sin(a)))
+        pts.append(tip);pts.append(p)
+        for q in range(16):ix.extend((q,q+1,17,18,q+1,q))
+        b.mesh(pts,ix,c)
+    def tassel(p,length=14,c=None,count=9):
+        b.ball(p,(2,3,2),c)
+        for q in range(count):a=q*math.tau/count;stick([p,(p[0]+2*math.cos(a),p[1]-length,p[2]+2*math.sin(a))],.3,c)
+    def person(pos=(0,0,0),size=1,hat=True):
+        x,y,z=pos;b.profile([(0,-19),(11,-19),(8,0),(4,8),(0,8)],pos,scale=(size,size,size))
+        b.ball((x,y+12*size,z),(5*size,6*size,4.5*size),wh)
+        for ss in (-1,1):stick([(x+ss*5*size,y+5*size,z),(x+ss*13*size,y-3*size,z)],1.6*size)
+        if hat:cone((x,y+16*size,z),(x,y+29*size,z),7*size,br)
+    def face_shell(w=22,h=28,depth=9,c=None):
+        # Curved shell with physical eye holes; discarded triangles leave openings.
+        pts=[];ix=[];cols=33;rows=41
+        for j in range(rows):
+            yy=(j/(rows-1)*2-1)*h
+            for q in range(cols):
+                xx=(q/(cols-1)*2-1)*w;z=depth*math.sqrt(max(.01,1-(xx/w)**2))*(1-.12*(yy/h)**2);pts.append((xx,yy,z))
+        for j in range(rows-1):
+            for q in range(cols-1):
+                x=(q+.5)/(cols-1)*2*w-w;y=(j+.5)/(rows-1)*2*h-h
+                inside=(x/w)**2+(y/h)**2<1
+                eyes=any(((x-ss*w*.39)/(w*.22))**2+((y-h*.20)/(h*.13))**2<1 for ss in (-1,1))
+                if inside and not eyes:
+                    a=j*cols+q;d=a+cols;ix.extend((a,d,a+1,a+1,d,d+1))
+        b.mesh(pts,ix,c)
+    def horn(p,sign=1,length=20,c=None):
+        pts=[]
+        for u in np.linspace(0,1,45):pts.append((p[0]+sign*length*.55*math.sin(u*math.pi*.8),p[1]+length*u,p[2]+length*.25*math.sin(u*math.pi)))
+        # Nested tapered segments are individually capped, retaining a pointed silhouette.
+        for j in range(0,42,3):cone(pts[j],pts[min(j+5,44)],3*(1-j/45)+.3,c)
+    if t in ('straw_goat','bobble_ox','paper_dog','beckoning_cat','rabbit_lantern'):
+        if t=='straw_goat':
+            b.ball((0,-1,0),(19,9,8))
+            for x in (-12,12):
+                for z in (-5,5):stick([(x,-3,z),(x-2,-25,z)],3)
+            stick([(13,0,0),(21,17,0)],5);b.ball((23,18,0),(9,5,5))
+            for z in (-3,3):stick([(20,20,z),(15,30,z),(5,31,z),(4,24,z)],1.7)
+            for x in (-10,0,10):b.ring((x,-1,0),8,1,red,axis='z')
+            for q in range(15):a=q*math.tau/15;stick([(-17,7*math.cos(a),7*math.sin(a)),(16,7*math.cos(a),7*math.sin(a))],.3,wh)
+        elif t=='rabbit_lantern':
+            b.ball((0,-6,0),(20,13,11),wh);b.ball((16,5,0),(9,9,8),wh)
+            for z in (-4,4):b.blade((16,11,z),-.15,3,23,wh,0)
+            for x in (-12,12):
+                for z in (-9,9):b.ring((x,-19,z),4,1.3,br,axis='z')
+            b.ball((21,7,7),(1.1,1.1,.7),red)
+        elif t=='bobble_ox':
+            b.box((0,-6,0),(36,15,16));b.ball((23,1,0),(9,7,7))
+            stick([(14,0,0),(19,1,0)],.7,dark)
+            for x in (-12,12):
+                for z in (-5,5):b.box((x,-17,z),(5,13,5))
+            for z in (-6,6):horn((21,7,z),1,7,wh)
+            b.ball((28,3,5),(1,1,.6),dark);stick([(-19,-5,0),(-25,-13,0)],.8)
+        elif t=='paper_dog':
+            b.ball((0,-10,0),(15,15,12),wh);b.ball((8,10,0),(12,11,9),wh)
+            for ss in (-1,1):cone((8+ss*7,16,0),(8+ss*8,29,0),4,br)
+            for x in (-10,11):b.ball((x,-23,7),(6,3,6),wh)
+            stick([(-13,-2,0),(-24,6,0),(-21,15,0),(-14,11,0)],3,wh)
+            b.ball((18,11,6),(3,2,2),dark);b.ball((8,12,8),(1,1,.6),dark)
+        else:
+            b.ball((0,-10,0),(16,19,12),wh);b.ball((0,14,0),(14,12,10),wh)
+            for ss in (-1,1):cone((ss*9,20,0),(ss*13,32,0),4,wh)
+            stick([(12,-8,4),(23,3,4),(23,21,4)],4,wh)
+            for ss in (-1,1):b.ball((ss*5,16,9),(1.3,1.3,.7),dark)
+            b.ball((0,3,11),(3,3,1.5),gold);b.box((-7,-14,11),(9,16,2),gold)
+    elif t in ('straw_mobile','flat_straw_star','many_point_star','seven_cone_pinata','star_lantern','paper_chain','endless_knot'):
+        if t=='straw_mobile':
+            octa(0,10,0,15,23)
+            for q in range(4):a=q*math.tau/4;octa(20*math.cos(a),-18,20*math.sin(a),7,10)
+            stick([(0,33,0),(0,43,0)],.25)
+        elif t=='flat_straw_star':
+            for q in range(8):
+                a=q*math.tau/8
+                for d in (-1,0,1):stick([(d*1.2,0,0),(30*math.cos(a)+d*1.2,30*math.sin(a),0)],.45)
+            b.ring((0,0,0),7,.5,red,axis='z')
+            stick([(0,30,0),(0,39,0)],.25)
+        elif t=='many_point_star':
+            b.ball((0,0,0),(12,12,12))
+            directions=[(ss,0,0) for ss in (-1,1)]+[(0,ss,0) for ss in (-1,1)]+[(0,0,ss) for ss in (-1,1)]
+            directions +=[(x,y,z) for x in (-1,1) for y in (-1,1) for z in (-1,1)]
+            directions +=[(x,y,0) for x in (-1,1) for y in (-1,1)]+[(0,y,z) for y in (-1,1) for z in (-1,1)]+[(x,0,z) for x in (-1,1) for z in (-1,1)]
+            for d in directions:axis=np.array(d,dtype=float);axis/=np.linalg.norm(axis);cone(axis*10,axis*31,5)
+        elif t=='seven_cone_pinata':
+            b.ball((0,0,0),(17,17,17))
+            for q in range(7):
+                a=q*math.tau/7;p=np.array((math.cos(a),math.sin(a),.3*(-1)**q));p/=np.linalg.norm(p);cone(p*13,p*36,8,red if q%2 else gold);tassel(tuple(p*36),12,wh,5)
+        elif t=='star_lantern':
+            for q in range(5):
+                a=q*math.tau/5+math.pi/2;n=(q+2)*math.tau/5+math.pi/2;stick([(27*math.cos(a),27*math.sin(a),0),(27*math.cos(n),27*math.sin(n),0)],1.3,gold)
+                cone((0,0,0),(27*math.cos(a),27*math.sin(a),0),7)
+            for x in (-15,15):tassel((x,-19,0),21,red,11)
+        elif t=='paper_chain':
+            for j in range(7):b.ring(((j-3)*8,(j-3)*5,0),7,1.5,red if j%2 else color,axis='z' if j%2 else 'y')
+        else:
+            for j in range(4):
+                v=(j-1.5)*6
+                stick([(-18,v,0),(-18,20,0),(v,20,0),(v,-17,1),(18,-17,1),(18,v,0),(-18,v,0)],.8)
+            tassel((0,-19,0),22,red,13);b.ring((0,25,0),5,.5,color,'z')
+    elif t in ('rotor_pyramid','candle_arch','calendar_doors','palace_lantern','revolving_lantern','sky_lantern','newyear_pole','festival_streamers','doll_mobile'):
+        if t=='rotor_pyramid':
+            for yy,r in ((-28,25),(-9,18),(9,12)):b.profile([(0,yy),(r,yy),(r,yy+2),(0,yy+2)])
+            for ss in (-1,1):stick([(ss*24,-28,0),(ss*7,27,0)],1.2,br)
+            stick([(0,-27,0),(0,38,0)],1.2,br)
+            for q in range(8):a=q*math.tau/8;b.blade((0,36,0),a,4,24,gold,4)
+            for x in (-20,20):candle(x,-26,4,12)
+            person((0,-12,1),.45,False)
+        elif t=='candle_arch':
+            stick([(29*math.cos(a),-21+39*math.sin(a),0) for a in np.linspace(0,math.pi,65)],2.2,br)
+            b.box((0,-24,0),(65,5,14),br)
+            for q in range(7):a=q*math.pi/6;candle(29*math.cos(a),-20+39*math.sin(a),0,9)
+            for x in (-12,0,12):cone((x,-21,0),(x,-4,0),7,g)
+        elif t=='calendar_doors':
+            b.box((0,-3,0),(49,53,6),br);b.wedge([(-28,-3),(28,-3),(0,10)],3,br,y=28)
+            for row in range(6):
+                for col in range(4):b.box((-18+col*12,-24+row*9,4),(10,7,1));b.ball((-15+col*12,-24+row*9,5),(1,.7,.6),gold)
+        elif t in ('palace_lantern','revolving_lantern'):
+            sides=6 if t=='palace_lantern' else 8;r=18
+            for q in range(sides):
+                a=q*math.tau/sides;x=r*math.cos(a);z=r*math.sin(a);stick([(x,-19,z),(x,18,z)],1.1,br)
+                nexta=(q+1)*math.tau/sides;stick([(x,-19,z),(r*math.cos(nexta),-19,r*math.sin(nexta))],1,br);stick([(x,18,z),(r*math.cos(nexta),18,r*math.sin(nexta))],1,br)
+                tassel((x,-19,z),11,red,4)
+            b.profile([(0,26),(22,20),(24,18),(0,18)],color=gold)
+            if t=='palace_lantern':
+                for q in range(6):a=q*math.tau/6;stick([(0,27,0),(24*math.cos(a),19,24*math.sin(a)),(27*math.cos(a),23,27*math.sin(a))],.6,br)
+            else:
+                stick([(0,-17,0),(0,27,0)],.8,br)
+                for q in range(6):b.blade((0,24,0),q*math.tau/6,3,14,wh,3)
+                for q in range(4):person((10*math.cos(q*math.pi/2),-8,10*math.sin(q*math.pi/2)),.35,False)
+            b.ring((0,32,0),5,.6,br,'z')
+        elif t=='sky_lantern':
+            b.profile([(12,-25),(19,-18),(23,12),(19,27),(0,29),(0,27),(17,25),(21,11),(17,-17),(12,-25)],color=wh)
+            b.ring((0,-25,0),12,.5,br)
+            for a in (0,math.pi/2):stick([(-12*math.cos(a),-25,-12*math.sin(a)),(12*math.cos(a),-25,12*math.sin(a))],.3,br)
+        elif t=='newyear_pole':
+            stick([(0,-38,0),(0,38,0)],1.3,g)
+            for yy in range(-30,36,9):b.ring((0,yy,0),1.5,.35,br)
+            b.ring((0,29,0),10,.5,gold)
+            for q in range(4):a=q*math.tau/4;tassel((10*math.cos(a),29,10*math.sin(a)),16,red,5)
+        elif t=='festival_streamers':
+            b.ball((0,22,0),(17,13,17))
+            for j in range(19):a=j*math.tau/19;x=14*math.cos(a);z=14*math.sin(a);b.box((x,-9+j%3*2,z),(2,43-j%4*3,.4),red if j%3==0 else color)
+        else:
+            b.ring((0,25,0),22,.8,br)
+            for q in range(6):
+                a=q*math.tau/6;x=22*math.cos(a);z=22*math.sin(a);stick([(x,25,z),(x,-32,z)],.2,br)
+                for row in range(4):b.ball((x,16-row*13,z),(3.5,4,2.5),red if row%2 else color)
+    elif t in ('stocking','cracker','glass_bauble','red_envelope','sycee','votive_plaque','tied_fortune','kick_shuttle','festival_fan','carp_streamer','paper_wand'):
+        if t=='stocking':
+            b.box((0,3,0),(20,48,7),red);b.ball((10,-22,0),(20,8,7),red);b.box((0,26,0),(25,10,9),wh)
+            for y in range(-16,20,4):stick([(-8,y,4),(-5,y+1,4)],.3,wh)
+        elif t=='cracker':
+            b.add(lathe([(0,-20),(7,-20),(7,20),(0,20)],24),angle=math.pi/2)
+            for ss in (-1,1):
+                cone((ss*22,0,0),(ss*20,0,0),3,red)
+                b.add(lathe([(3,20),(9,31),(9,33),(3,23),(3,20)],16),(0,0,0),red,angle=-ss*math.pi/2)
+                b.ring((ss*20,0,0),6,.6,gold,'z')
+        elif t=='glass_bauble':
+            b.ball((0,-2,0),(24,24,24));b.profile([(0,21),(6,21),(6,27),(0,27)],color=gold);b.ring((0,32,0),5,.7,gold,'z');b.ball((0,-28,0),(3,4,3))
+            b.ring((0,-2,0),24,.45,wh)
+        elif t=='red_envelope':
+            b.box((0,0,0),(29,49,1.5),red);b.wedge([(-14,-.9),(14,-.9),(0,12)],.5,gold,y=17)
+            for ss in (-1,1):stick([(ss*12,-22,1),(ss*12,22,1)],.45,gold)
+            stick([(-12,-22,1),(12,-22,1)],.45,gold)
+        elif t=='sycee':
+            b.ball((0,-5,0),(27,8,14),gold)
+            for ss in (-1,1):b.ball((ss*22,6,0),(8,12,14),gold)
+            b.ball((0,2,0),(16,5,10),br)
+        elif t=='votive_plaque':
+            b.wedge([(-23,-25),(23,-25),(23,12),(0,27),(-23,12)],3,br)
+            # Rotate horizontal polygon into a vertical wooden votive board.
+            mesh,c,m,r=b.parts[-1];v,ix=mesh;mat=rotation((1,0,0),math.pi/2);v[:,:3]=v[:,:3]@mat.T;v[:,3:]=v[:,3:]@mat.T
+            stick([(-10,19,2),(-12,33,2),(12,33,2),(10,19,2)],.5,gold)
+            b.ring((0,-2,3),9,.7,gold,'z')
+        elif t=='tied_fortune':
+            for ss in (-1,1):
+                for j in range(5):b.box((ss*(3+j*2),ss*(4+j*4),j%2),(7,7,.5),wh,angle=ss*.4)
+            stick([(-7,0,0),(0,6,0),(7,0,0),(0,-6,0),(-7,0,0)],1,wh)
+        elif t=='kick_shuttle':
+            b.profile([(0,-28),(9,-28),(10,-24),(8,-20),(0,-20)],color=br)
+            for j in range(28):a=j*2.4;stick([(0,-20,0),(8*math.cos(a),-2,8*math.sin(a)),(21*math.cos(a),28,21*math.sin(a))],.55,wh if j%3 else color)
+        elif t=='festival_fan':
+            b.profile([(0,-20),(24,-20),(26,-15),(22,-12),(0,-12)],scale=(1,.2,1))
+            # Broad fan plane, with radiating bamboo ribs and a separate long handle.
+            b.ball((0,10,0),(27,24,.8),wh)
+            for j in range(19):a=j*math.pi/18;stick([(0,-13,2),(27*math.cos(a),10+24*math.sin(a),2)],.35,br)
+            stick([(0,-13,0),(0,-38,0)],1.3,br)
+        elif t=='carp_streamer':
+            b.profile([(8,-28),(11,-28),(12,-15),(10,11),(4,29),(0,32)],scale=(1,1,.45))
+            for ss in (-1,1):b.blade((0,24,0),ss*.55,7,18,color,-3)
+            b.ball((6,-18,4),(2.5,2.5,.7),wh);b.ball((6,-18,4.7),(1.2,1.2,.4),dark)
+            for row in range(7):
+                for q in range(5):a=q*math.pi/4;stick([(-8+q*4,-10+row*5,5),(-6+q*4,-7+row*5,5),(-4+q*4,-10+row*5,5)],.4,br)
+        else:
+            stick([(0,-37,0),(0,30,0)],1,br)
+            for ss in (-1,1):
+                for j in range(4):b.box((ss*(6+j%2*5),18-j*10,1),(11,6,.5),wh,angle=ss*(-1)**j*.65)
+    elif t in ('incense_smoker','gnome','manger','horse_skull_pole','daruma','hina_pair','festival_helmet','guardian_post','bird_pole','ten_head_effigy','woman_lamp','ritual_sculpture','skeleton_lady','processional_giant','weather_doll'):
+        if t=='incense_smoker':
+            person(hat=True);b.ball((0,11,5),(2.5,1.4,1.4),dark);stick([(0,10,6),(10,8,8),(12,11,8)],.8,br);b.profile([(0,0),(3,0),(3,4),(0,4)],(12,10,8),br)
+            for x in (-5,5):b.ball((x,-23,3),(5,3,8),dark)
+        elif t=='gnome':
+            b.ball((0,-12,0),(17,16,13));cone((0,3,0),(9,36,0),17,red);b.ball((0,3,12),(4,3,3),wh)
+            for j in range(13):a=j*2.4;b.blade((8*math.cos(a),4,10+2*math.sin(a)),math.pi+(j-6)*.055,2.4,28-j%4*2,wh,1)
+        elif t=='manger':
+            b.box((0,-4,0),(36,7,23),br)
+            for ss in (-1,1):
+                for z in (-8,8):stick([(ss*18,-21,z),(-ss*18,2,z)],1.5,br)
+            for j in range(22):stick([(-16+j*1.5,1,-9),(-15+j*1.4,2,10)],.3,gold)
+            b.ball((0,6,0),(7,5,13),wh);b.ball((0,9,-10),(4,4,4),wh)
+        elif t=='horse_skull_pole':
+            stick([(0,-36,0),(0,15,0)],1.2,br);b.ball((0,19,0),(11,10,8),wh);b.ball((12,14,0),(18,7,6),wh)
+            b.ball((3,21,6),(4,4,1),dark);b.ball((25,16,4),(3,2,1),dark)
+            for q in range(9):b.box((3+q*2.7,7,5),(1.6,3,1),dark)
+            for ss in (-1,1):b.blade((ss*4,13,-4),ss*.3,15,45,wh,5);tassel((ss*9,22,0),27,red,5)
+        elif t=='daruma':
+            b.profile([(0,-29),(14,-28),(23,-12),(23,10),(14,28),(0,31)],color=red);b.ball((0,11,17),(16,13,5),wh)
+            for ss in (-1,1):
+                b.ball((ss*7,12,22),(4,4,.8),wh);b.ring((ss*7,12,22.6),3,.6,dark,'z');stick([(ss*2,19,22),(ss*8,21,21),(ss*13,17,20)],.8,dark)
+            stick([(-8,0,22),(0,-3,23),(8,0,22)],.8,dark)
+            for j in range(5):stick([(-15+j*7,-20,15),(-13+j*6,-6,21)],.5,gold)
+        elif t=='hina_pair':
+            b.box((0,-25,0),(61,6,26),br)
+            for ss in (-1,1):
+                x=ss*16;b.profile([(0,-22),(15,-22),(13,-12),(7,0),(0,3)],(x,0,0),red if ss<0 else color)
+                b.ball((x,7,0),(5,6,4),wh);b.profile([(0,11),(7,11),(4,18),(0,18)],(x,0,0),dark)
+                if ss<0:b.blade((x,-5,8),0,9,12,gold,0)
+                else:stick([(x-5,-9,8),(x+6,3,8)],.8,br)
+        elif t=='festival_helmet':
+            b.ball((0,7,0),(20,17,16),dark)
+            for row in range(5):b.profile([(15+row*2,0),(17+row*2,0),(19+row*2,-2),(17+row*2,-3),(15+row*2,0)],(0,-5-row*3,0),color)
+            for ss in (-1,1):horn((ss*4,16,13),ss,21,gold)
+            b.box((0,-24,0),(55,7,34),br)
+        elif t=='guardian_post':
+            b.profile([(0,-38),(9,-38),(10,26),(6,35),(0,36)],color=br)
+            for ss in (-1,1):b.ball((ss*4,21,8),(3,2,.8),wh);b.ball((ss*4,21,9),(1,1,.4),dark)
+            b.box((0,11,9),(14,6,1),dark)
+            for x in range(-5,6,3):b.box((x,11,10),(1.4,3,.6),wh)
+            cone((0,32,0),(0,44,0),10,br)
+        elif t=='bird_pole':
+            stick([(0,-40,0),(0,30,0)],2,br);b.ball((0,32,0),(13,4,4),br);b.ball((11,36,0),(4,4,3),br);cone((14,36,0),(23,36,0),2,br)
+            b.blade((-8,32,0),math.pi/2,3,17,br,0)
+        elif t=='weather_doll':
+            b.ball((0,19,0),(12,12,12),wh)
+            b.profile([(0,-29),(24,-29),(19,-12),(6,9),(0,9)],color=wh)
+            b.ring((0,7,0),6,.5,red);stick([(0,30,0),(0,42,0)],.2,br)
+            for ss in (-1,1):b.ball((ss*4,21,10),(1,1,.4),dark)
+        elif t=='ten_head_effigy':
+            b.box((0,-7,0),(29,37,12));b.box((0,-30,0),(36,9,17),br)
+            for q in range(10):
+                x=(q-4.5)*6;b.ball((x,22,0),(3,4,3),wh);cone((x,25,0),(x,33+q%2*2,0),3,gold)
+            for ss in (-1,1):stick([(ss*15,7,0),(ss*27,-7,0)],2.5);stick([(ss*8,-25,0),(ss*10,-40,0)],3)
+        elif t=='woman_lamp':
+            person((0,-2,0),1,False);b.profile([(0,19),(6,19),(3,31),(0,33)],color=gold)
+            for ss in (-1,1):stick([(ss*6,2,0),(ss*14,0,8),(ss*9,6,14)],1.3,gold)
+            b.profile([(0,5),(12,5),(15,10),(13,11),(0,8)],(0,0,14),gold)
+            for q in range(5):a=q*math.tau/5;b.ball((12*math.cos(a),13,14+12*math.sin(a)),(1,3,1),gold)
+        elif t=='ritual_sculpture':
+            b.profile([(0,-28),(22,-28),(22,-23),(16,-18),(6,24),(0,31)],color=red)
+            for q in range(9):a=q*math.tau/9;b.blade((10*math.cos(a),-15,10*math.sin(a)),a*.3,4,29,gold,4)
+            for y,r in ((-18,14),(-3,10),(12,5)):b.ring((0,y,0),r,1,wh)
+        elif t=='skeleton_lady':
+            b.profile([(0,-33),(22,-33),(13,-11),(7,0),(0,1)],color=dark)
+            stick([(0,-3,0),(0,20,0)],1,wh);b.ball((0,28,0),(8,10,7),wh)
+            for ss in (-1,1):b.ball((ss*3,29,6),(2,2,.8),dark);stick([(0,13,0),(ss*13,7,0),(ss*9,-6,4)],.8,wh)
+            for y in range(1,16,3):stick([(-8,y,2),(0,y+1,5),(8,y,2)],.6,wh)
+            b.profile([(0,36),(24,36),(24,38),(8,38),(7,43),(0,43)],color=color)
+        else:
+            person((0,3,0),1.1,False);b.profile([(0,-35),(21,-35),(17,-20),(12,-6),(0,-6)],color=br)
+            for q in range(8):a=q*math.tau/8;stick([(21*math.cos(a),-35,21*math.sin(a)),(11*math.cos(a),-5,11*math.sin(a))],.5,wh)
+            b.ball((0,23,0),(10,12,8),wh);b.profile([(0,33),(13,33),(8,42),(0,42)],color=br)
+    elif t in ('chinese_lion','japanese_lion','hahoetal','cheoyong','bauta','plague_mask','barong','rangda','kukeri','buso'):
+        face_shell(22,27,9,color)
+        if t=='chinese_lion':
+            for ss in (-1,1):
+                b.ball((ss*12,12,7),(10,10,9),wh);b.ball((ss*12,12,16),(5,5,1),dark)
+                b.ring((ss*12,12,17),6,1,gold,'z');b.ball((ss*24,8,0),(8,10,3),red)
+            b.ball((0,0,12),(10,6,6),red);b.box((0,-11,10),(30,7,5),wh);cone((0,25,0),(0,38,4),5,gold)
+            for q in range(15):tassel(((q-7)*3,-18,7),18,wh,3)
+        elif t=='japanese_lion':
+            b.box((0,-7,12),(36,14,9));b.box((0,-10,17),(30,6,1),wh)
+            for x in range(-12,13,5):b.box((x,-10,18),(1.5,5,.6),dark)
+            b.ball((0,6,13),(10,7,5));b.blade((0,-24,-4),math.pi,22,27,g,2)
+        elif t=='hahoetal':
+            for ss in (-1,1):b.ball((ss*11,-1,10),(8,10,4));stick([(ss*4,14,10),(ss*15,11,9)],1,br)
+            b.ball((0,0,12),(4,9,5));b.box((0,-22,7),(27,9,7));stick([(-10,-16,12),(0,-18,14),(10,-15,12)],1,dark)
+        elif t=='cheoyong':
+            b.ball((0,0,12),(7,8,6));b.profile([(0,21),(22,21),(20,33),(15,39),(0,39)],color=dark)
+            for ss in (-1,1):b.flower((ss*24,19,0),6,2,7,gold,1);tassel((ss*24,8,0),17,wh,5)
+            stick([(-11,-10,13),(0,-14,15),(11,-10,13)],1.3,dark)
+        elif t=='bauta':
+            b.wedge([(-18,-8),(18,-8),(23,17),(-23,17)],1.2,wh,y=-20)
+            cone((0,0,8),(0,-12,27),7,wh)
+        elif t=='plague_mask':
+            cone((0,3,8),(0,-9,48),10,color)
+            for ss in (-1,1):b.ring((ss*9,10,10),6,1.2,dark,'z')
+            for q in range(5):b.ball((q%2*3-1.5,-2-q*2,24+q*3),(.6,.6,.6),dark)
+        elif t=='barong':
+            for ss in (-1,1):b.ring((ss*26,2,0),12,2,gold,'z');b.ball((ss*10,9,12),(7,7,5),wh);b.ball((ss*10,9,17),(3,3,.8),dark)
+            b.box((0,-12,10),(37,9,8),wh)
+            for ss in (-1,1):cone((ss*12,-5,13),(ss*14,-22,16),3,wh)
+            for q in range(9):b.blade((q*4-16,28,0),(q-4)*.2,3,14,gold,1)
+        elif t=='rangda':
+            for ss in (-1,1):b.ball((ss*10,9,10),(7,7,6),wh);b.ball((ss*10,9,16),(3,3,1),dark);cone((ss*9,-1,13),(ss*15,-24,16),3,wh)
+            b.blade((0,-10,14),math.pi,7,37,red,5)
+            for q in range(19):tassel(((q-9)*2.4,24,0),43,dark,2)
+        elif t=='kukeri':
+            cone((0,19,0),(0,60,0),20,br)
+            for row in range(7):
+                for q in range(5):b.box(((q-2)*5,23+row*4,12-row*.9),(3,3,1),red if (row+q)%2 else wh)
+            for ss in (-1,1):
+                for j in range(5):b.ball((ss*(23+j%2*3),15-j*9,0),(3,4,3),gold)
+        else:
+            for ss in (-1,1):horn((ss*13,24,0),ss,31,br)
+            for j in range(35):a=j*math.tau/35;b.ball((25*math.cos(a),31*math.sin(a),-2),(5,6,5),wh)
+            cone((0,1,8),(0,-6,19),5,br);b.box((0,-13,10),(24,5,3),dark)
+    elif t in ('vajra','vajra_bell','prayer_wheel','ritual_dagger','offering_tiers','skull_cup','ring_staff','standing_oil_lamp','clay_censer','ritual_tray','sacred_pot','water_syringe','perforated_pot','sacred_footprints','ram_horn','citron_box','palm_bundle','braided_candle','spice_tower','six_well_plate','scroll_case','prayer_beads','square_censer'):
+        if t in ('vajra','vajra_bell','ritual_dagger'):
+            if t=='vajra_bell':b.profile([(0,-29),(22,-29),(20,-23),(13,-7),(6,1),(0,2)],color=gold);center=13
+            elif t=='ritual_dagger':
+                b.mesh([(-6,-5,-4),(6,-5,-4),(0,-5,7),(0,-41,0)],[0,2,1,0,1,3,1,2,3,2,0,3],gold);b.ball((0,5,0),(8,10,8));center=21
+            else:center=0
+            stick([(0,center-10,0),(0,center+10,0)],2,gold)
+            for ss in ((1,) if t!='vajra' else (-1,1)):
+                for q in range(4):a=q*math.tau/4;stick([(0,center+ss*5,0),(8*math.cos(a),center+ss*13,8*math.sin(a)),(5*math.cos(a),center+ss*23,5*math.sin(a)),(0,center+ss*27,0)],1,gold)
+        elif t=='prayer_wheel':
+            stick([(0,-38,0),(0,22,0)],2,br);b.profile([(0,-2),(16,-2),(16,21),(0,21)],color=gold)
+            for yy in (0,6,14,20):b.ring((0,yy,0),16,.6,br)
+            stick([(16,8,0),(28,3,0),(32,-8,0)],.35,br);b.ball((32,-9,0),(3,4,3),gold)
+        elif t=='offering_tiers':
+            for yy,r in ((-27,25),(-12,19),(3,13)):b.profile([(0,yy),(r,yy),(r,yy+5),(0,yy+5)],color=gold)
+            b.profile([(0,8),(8,8),(6,20),(0,31)],color=gold)
+            for yy,r in ((-20,22),(-5,16),(10,9)):b.ring((0,yy,0),r,.7,red)
+        elif t=='skull_cup':
+            b.profile([(0,-8),(10,-8),(22,2),(25,13),(22,15),(18,2),(0,-2)],color=wh)
+            for q in range(3):a=q*math.tau/3;stick([(7*math.cos(a),-8,7*math.sin(a)),(16*math.cos(a),-25,16*math.sin(a))],1.5,gold)
+            stick([(-15,11,0),(-4,12,8),(5,11,5),(18,12,0)],.3,br)
+        elif t=='ring_staff':
+            stick([(0,-42,0),(0,18,0)],1.7,br);b.ring((0,30,0),13,1,gold,'z')
+            for ss in (-1,1):
+                for q in range(3):b.ring((ss*12,26-q*4,q*.8),5,.5,gold,'z')
+        elif t=='standing_oil_lamp':
+            b.profile([(0,-34),(19,-34),(19,-30),(6,-25),(4,12),(15,16),(19,20),(16,22),(5,19),(2,32),(0,35)],color=gold)
+            b.ball((0,34,0),(5,3,3),gold);cone((4,35,0),(10,36,0),1,gold)
+            for q in range(5):a=q*math.tau/5;b.ball((17*math.cos(a),23,17*math.sin(a)),(1,3,1),gold)
+        elif t=='clay_censer':b.profile([(0,-30),(14,-30),(15,-25),(5,-20),(6,-2),(18,4),(27,17),(25,20),(20,11),(8,4),(0,0)],color=br)
+        elif t=='ritual_tray':
+            b.profile([(0,-16),(29,-16),(32,-12),(30,-10),(25,-13),(0,-13)],color=gold)
+            for q in range(5):a=q*math.tau/5;x=14*math.cos(a);z=14*math.sin(a);b.profile([(0,-11),(5,-11),(7,-7),(5,-5),(0,-6)],(x,0,z),gold);b.ball((x,-1,z),(1.4,4,1.4),gold)
+            stick([(0,-12,0),(0,13,0),(7,22,0)],1.5,gold)
+        elif t=='sacred_pot':
+            b.profile([(0,-29),(13,-29),(22,-10),(21,2),(12,11),(14,15),(10,17),(0,13)],color=gold)
+            for q in range(5):b.blade((0,13,0),q*math.tau/5,4,24,g,5)
+            b.ball((0,28,0),(10,14,9),br)
+            for q in range(5):a=q*math.tau/5;stick([(9*math.cos(a),20,8*math.sin(a)),(3*math.cos(a),40,3*math.sin(a))],.3,wh)
+        elif t=='water_syringe':
+            b.profile([(0,-25),(6,-25),(6,20),(3,24),(1,34),(0,35)]);stick([(0,-25,0),(0,-42,0)],1.7,br);b.box((0,-42,0),(17,4,4),br);b.box((8,-9,0),(10,13,5))
+        elif t=='perforated_pot':
+            # Actual empty lattice shell rather than painted dots.
+            for yy,rr in ((-21,12),(-13,20),(-4,24),(5,23),(14,17),(21,11)):b.ring((0,yy,0),rr,1.8,br)
+            for q in range(12):a=q*math.tau/12;stick([(rr*math.cos(a),yy,rr*math.sin(a)) for yy,rr in ((-21,12),(-13,20),(-4,24),(5,23),(14,17),(21,11))],1.5,br)
+        elif t=='sacred_footprints':
+            for ss in (-1,1):
+                b.ball((ss*11,-6,0),(7,18,1.3),gold)
+                for j in range(5):b.ball((ss*11+(j-2)*3,14-j*.9,0),(1.5,2.3-j*.2,1),gold)
+                b.ring((ss*11,-12,1),3,.5,br,'z')
+        elif t=='ram_horn':
+            pts=[]
+            for a in np.linspace(-.8,3.8,120):pts.append((18*math.cos(a),17*math.sin(a),2*math.sin(a*2)))
+            for j in range(0,116,3):cone(pts[j],pts[min(j+5,119)],2+j/119*5,br)
+            for j in range(8,116,8):b.ring(pts[j],2+j/119*5,.3,gold)
+        elif t=='citron_box':
+            b.ball((0,0,0),(27,14,15));b.ring((0,0,0),15,.45,br,axis='z')
+            for ss in (-1,1):
+                for z in (-9,9):stick([(ss*17,-9,z),(ss*20,-23,z)],1.6,gold)
+            b.ring((0,17,0),6,1,gold,'z');b.box((0,0,15),(5,4,1),gold)
+        elif t=='palm_bundle':
+            for q in range(7):b.blade((0,-32,0),(q-3)*.06,1,69-abs(q-3)*8,g,1)
+            for ss in (-1,1):
+                stick([(0,-31,0),(ss*13,12,0)],.6,br)
+                for j in range(7):b.blade((ss*j*1.5,-23+j*5,0),ss*.7,2,8,g,0)
+            for yy in (-23,-13,-3):b.ring((0,yy,0),4,.6,gold)
+        elif t=='braided_candle':
+            for q in range(4):stick([(5*math.cos(y*.22+q*math.pi/2),y,5*math.sin(y*.22+q*math.pi/2)) for y in np.linspace(-32,29,100)],2,wh)
+            for q in range(4):a=q*math.pi/2;b.ball((4*math.cos(a),33,4*math.sin(a)),(1.2,4,1.2),gold)
+        elif t=='spice_tower':
+            b.profile([(0,-32),(15,-32),(6,-25),(3,-20),(3,-9),(0,-8)],color=gold)
+            for yy in (-8,15):b.box((0,yy,0),(24,2,24),gold)
+            for x in (-11,11):
+                for z in (-11,11):stick([(x,-8,z),(x,15,z)],.9,gold)
+            for q in range(5):b.ring((0,-5+q*4,0),10,.45,gold)
+            cone((0,16,0),(0,35,0),16,gold);stick([(0,34,0),(0,44,0)],.5,gold);b.box((5,41,0),(10,5,.7),gold)
+        elif t=='six_well_plate':
+            b.profile([(0,-3),(30,-3),(31,0),(28,2),(0,2)])
+            for q in range(6):a=q*math.tau/6;x=20*math.cos(a);z=20*math.sin(a);b.ring((x,3,z),7,1.3,gold);b.ball((x,2.3,z),(5.5,.4,5.5),br)
+        elif t=='scroll_case':
+            b.profile([(0,-28),(9,-28),(9,28),(0,28)],color=gold)
+            for yy in (-33,33):b.ball((0,yy,0),(12,5,12),br)
+            stick([(14,-27,0),(14,27,0)],1.5,br)
+            for yy in (-19,-8,4,15):b.ring((0,yy,0),9,.5,br)
+        elif t=='prayer_beads':
+            for q in range(33):a=q*math.tau/33;b.ball((17*math.cos(a),28*math.sin(a),0),(2,2,2),br if q%11 else gold)
+            tassel((0,-31,0),17,color,13)
+        else:
+            b.box((0,0,0),(31,23,31));b.box((0,13,0),(39,4,39),gold)
+            for ss in (-1,1):
+                for z in (-12,12):cone((ss*12,-11,z),(ss*17,-30,z),3,gold)
+            for x in (-10,0,10):
+                for z in (-10,0,10):b.box((x,15,z),(6,1,6),dark)
+    elif t=='firecracker_chain':
+        stick([(0,-39,0),(0,38,0)],1,br)
+        for j in range(17):
+            for ss in (-1,1):
+                mesh=lathe([(0,-5),(2,-5),(2,5),(0,5)],12)
+                b.add(mesh,(ss*5,-31+j*4,0),red,angle=ss*.65)
+                b.ball((ss*7,-29+j*4,0),(1,1,1),gold)
+        tassel((0,-39,0),12,red,7)
+    elif t=='dragon_puppet':
+        pts=[(-32+j*4,8*math.sin(j*.5),0) for j in range(17)]
+        stick(pts,5,g)
+        for j in range(0,17,2):
+            x,y,z=pts[j];b.ring((x,y,z),6,.7,gold,axis='z');stick([(x,y,0),(x,y-24,0)],.7,br)
+        b.ball((34,7,0),(12,8,8),g);b.ball((43,5,0),(10,4,5),g)
+        for ss in (-1,1):horn((32,13,ss*5),ss,13,gold);b.ball((39,11,ss*6),(2,2,1),wh)

```
