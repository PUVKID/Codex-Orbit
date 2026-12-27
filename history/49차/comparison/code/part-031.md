# Full comparison

[Index](README.md) · [Previous](part-030.md) · [Next](part-032.md)

```diff
+        ext=curve([end,end+[9,-3,2],end+[16,-12,4],end+[11,-20,10]],36);radii=np.linspace(rr[-1],rr[-1]*1.3,len(ext));tube(s,ext,radii,a,18);tube(s,ext[-13:],radii[-13:]*.85,c,18)
+        if f=='detached_tube':s.rod([tuple(end+[2,3,1]),tuple(end+[4,9,0]),tuple(end+[1,10,2])],1,b)
+        return
+    cfg={
+     'fire':((-8,6,0),16,2.8,5,'plain',.15,.8,[(-26,-15,0),(-7,-10,1),(24,-3,0)],7,5),
+     'winglip_shell':((-4,-3,0),19,2.4,4,'ribbed',-.4,.8,None,0,0),
+     'roundlip_shell':((-8,1,-2),18,3.3,11,'bands',.4,1,[(-25,-17,0),(-2,-12,0),(27,-2,1)],5,4),
+     'ribbed_spire':((-5,-25,0),8,8,49,'ribbed',0,1,None,0,0),
+     'toothed_barrel':((-5,-26,0),12,6,38,'plain',.4,.9,None,0,0),
+     'toothed_egg':((-3,-24,0),14,4.2,28,'plain',-.2,.8,None,0,0),
+     'left_spire':((-4,-26,0),7,9.5,54,'ribbed',.4,-1,None,0,0),
+     'decollate':((-8,-23,0),11,6,49,'decollate',.1,.9,[(-23,-25,0),(-6,-22,1),(22,-16,0)],4,3),
+     'striped_barrel':((-7,-23,0),13,6.5,43,'axial',.15,.9,None,0,0),
+     'green_spire':((-11,-18,0),13,5,38,'bands',-.5,1,[(-21,-23,0),(-1,-17,0),(20,-7,0)],4,4),
+     'painted_spire':((4,-22,0),12,5.7,44,'painted',.8,1,None,0,0),
+     'painted_globe':((-12,5,0),18,3.4,18,'bands',-.4,1,[(-27,-13,0),(0,-9,0),(26,9,1)],6,4),
+     'pinklip_oval':((-7,-16,0),17,4.3,30,'plain',.35,1,[(-24,-24,0),(2,-16,0),(27,5,0)],7,5),
+     'amber_disc':((0,6,0),22,3.2,4,'bands',-.6,.8,[(-25,-17,0),(-8,-12,1),(18,-20,2),(25,-7,1)],5,4),
+     'redlip_cone':((-8,-16,0),18,4.8,27,'bands',.2,.9,None,0,0),
+     'giant_egg':((-8,-18,0),19,4.2,33,'axial',-.4,.9,[(-24,-26,0),(-3,-20,0),(27,-10,0)],8,6),
+     'chalk_globe':((-5,-6,0),21,3.8,14,'ribbed',.7,1,None,0,0),
+     'hairy_disc':((-7,2,-2),20,3.5,5,'ribbed',.2,.8,[(-26,-14,0),(-1,-9,0),(25,2,0)],4,3),
+    }
+    if f not in cfg:raise KeyError(f)
+    center,R,turns,spire,style,phase,flat,body,w,h=cfg[f]
+    if body:soft_foot(s,body,w,h,b if f=='fire' else c)
+    pts,rr,end,u,v=shell(s,center,R,turns,spire,a,b,c,style,phase,flat)
+    if f in ('toothed_barrel','toothed_egg'):
+        for j in range(3 if f=='toothed_barrel' else 8):
+            t=j*math.tau/(3 if f=='toothed_barrel' else 8);point=end+rr[-1]*.7*(u*math.cos(t)+v*math.sin(t));tip=end+rr[-1]*.35*(u*math.cos(t)+v*math.sin(t));s.rod([point,tip],.6,b)
+    elif f=='winglip_shell':
+        blade(s,[end,end+[6,5,0],end+[12,3,5]],4,b,twist=.7)
+    elif f=='hairy_disc':
+        for j in range(30):ix=150+j*2;p=pts[ix];s.rod([p+[0,rr[ix],0],p+[1,rr[ix]+2.5,1]],.2,b)
+
+def polyp(s,pos,r,a,b,number=8,length=4,hammer=False):
+    x,y,z=pos;s.ell((x,y,z),(r,.6,r),a)
+    for j in range(number):
+        t=j*math.tau/number;tip=np.array([x+(r+length*.5)*math.cos(t),y+length,z+(r+length*.5)*math.sin(t)])
+        s.rod(curve([(x+r*.5*math.cos(t),y,z+r*.5*math.sin(t)),(x+r*math.cos(t),y+length*.6,z+r*math.sin(t)),tip],15),.35 if number>12 else .45,b)
+        if hammer:
+            side=np.array([math.sin(t),0,-math.cos(t)])*1.4;s.rod([tip-side,tip+side],.65,b)
+
+def coral(s,f,a,b,c):
+    if f=='scroll_plates':
+        for q in range(3):
+            grid=[]
+            for r in np.linspace(3,24-q*3,18):grid.append([(r*math.cos(t),-15+q*13+.014*r*r+3*math.sin(t*3),r*math.sin(t)) for t in np.linspace(-.3,math.tau-.7,70)])
+            s.add(grid_mesh(grid),a if q%2 else b)
+        s.rod([(0,-28,0),(0,8,0)],3,c)
+    elif f=='cactus_leaves':
+        for j in range(7):
+            x=-22+j*7;blade(s,[(x*.5,-27,0),(x,-3,j%3*5),(x*.7+4,18+j%3*6,0)],6,a,twist=.9*math.sin(j),lobes=8)
+            for y in range(-14,18,7):s.rod([(x-4,y,3),(x,y+1,5),(x+4,y,3)],.4,b)
+    elif f=='kidney_cups':
+        for x,y,z,r,h in [(-15,-18,-2,15,15),(11,-11,2,19,20),(4,13,-4,12,12)]:
+            cup(s,(x,y,z),r,h,a,b,flute=8)
+            for j in range(13):t=j*2.399;rr=r*math.sqrt(j/13);s.ell((x+rr*math.cos(t),y+h*.8,z+rr*math.sin(t)),(.65,.65,.65),c)
+    elif f=='button_colony':
+        for j in range(17):
+            t=j*2.399;rr=math.sqrt(j)*5;x=rr*math.cos(t);z=rr*.7*math.sin(t);y=-14+j%3*4;s.rod([(x,y-8,z),(x,y,z)],1.6,c);polyp(s,(x,y,z),3.6,a,b,18,2.8)
+    elif f=='embedded_polyps':
+        for j in range(12):
+            t=j*2.399;rr=math.sqrt(j)*6;x=rr*math.cos(t);z=rr*.7*math.sin(t);s.ell((x,-14,z),(7,5,6),a);cup(s,(x,-11,z),3.7,3,a,c);polyp(s,(x,-7,z),2.6,a,b,24,2.5)
+    elif f=='mat_hands':
+        for j in range(9):
+            t=j*2.399;rr=math.sqrt(j)*6;x=rr*math.cos(t);z=rr*.6*math.sin(t);s.rod([(x,-25,z),(x+4,3+j%3*6,z)],1.4,a);polyp(s,(x+4,3+j%3*6,z),1.8,a,b,8,14)
+    elif f=='red_skeleton':
+        branch(s,(-9,-28,0),27,.15,3,a,2.4,.58,.4)
+        for j in range(19):t=j*2.399;rr=8+j%5*3;pos=(rr*math.cos(t),rr*.8*math.sin(t)+6,2*math.sin(j));s.rod([(-1,-2,0),pos],.9,a);polyp(s,pos,.8,a,b,8,2.2)
+    elif f=='trumpet_heads':
+        for x,y,z,r in [(-17,-2,0,6),(0,16,2,9),(19,1,-3,7)]:
+            s.rod([(0,-28,0),(x*.7,-15,z),(x,y-7,z)],2.6,c);cup(s,(x,y-7,z),r,7,c,a,flute=12);polyp(s,(x,y,z),r*.7,a,b,24,9)
+    elif f in ('crook_pen','slender_pen','broad_pen'):
+        if f=='crook_pen':pts=curve([(0,-28,0),(0,7,0),(1,27,0),(9,30,1)],50);s.rod(pts,1.6,a);n=12;span=12
+        elif f=='slender_pen':pts=curve([(-8,-30,0),(-2,-5,0),(8,29,0)],50);s.rod(pts,.85,a);n=19;span=5
+        else:pts=curve([(-1,-29,0),(0,-5,0),(3,28,0)],50);s.rod(pts,2.5,a);n=9;span=20
+        for j in range(n):
+            y=-15+j*(39/n);wide=span*(.3+.7*math.sin((j+1)/(n+1)*math.pi))
+            for sign in [-1,1]:
+                pts=[(y*.08,y,0),(sign*wide*.6,y+2,2),(sign*wide,y+4,0)]
+                if f=='broad_pen':blade(s,pts,3.2,a,lobes=4)
+                else:s.rod(curve(pts,15),.7,a)
+                for q in range(3 if f!='slender_pen' else 1):polyp(s,(sign*wide*(.5+q*.25),y+4,1.5),.65,a,b,8,2)
+    elif f=='kidney_pen':
+        grid=[]
+        for r in np.linspace(.05,1,18):
+            ring=[]
+            for t in np.linspace(0,math.tau,65):
+                rad=23*(1-.3*math.cos(t));ring.append((r*rad*math.sin(t),-1+r*rad*.78*math.cos(t),4*(1-r*r)))
+            grid.append(ring)
+        s.add(grid_mesh(grid),a);s.rod([(0,-8,-2),(0,-24,-3)],2.8,c)
+        for j in range(17):t=j*2.399;r=3+4*math.sqrt(j);polyp(s,(r*math.cos(t),r*.7*math.sin(t),5),1,a,b,8,2.5)
+    elif f=='umbrella_pen':
+        s.rod(curve([(-10,-31,0),(-5,-3,0),(0,17,0)],40),1,a)
+        for j in range(7):t=j*math.tau/7;end=(13*math.cos(t),22,13*math.sin(t));s.rod([(0,17,0),end],1,a);polyp(s,end,2.5,a,b,8,8)
+    elif f=='square_whip':
+        pts=curve([(-16,-29,0),(-4,-4,0),(6,14,0),(18,29,0)],50)
+        for j in range(len(pts)-1):
+            if j%8==0:polyp(s,pts[j]+[1,0,1],1.1,a,b,8,4)
+        # Faceted central axis with polyps alternately on its faces.
+        tube(s,pts,1.3,a,sides=4)
+    elif f in ('club_pen','cactus_pen'):
+        if f=='club_pen':s.ell((0,2,0),(9,27,8),a);s.rod([(0,-31,0),(0,-18,0)],4,c);n=27
+        else:s.ell((0,-5,0),(20,17,15),a);s.rod([(0,-29,0),(0,-15,0)],4,c);n=31
+        for j in range(n):t=j*2.399;x=(7 if f=='club_pen' else 17)*math.cos(t);y=-15+j*(35/n);z=(7 if f=='club_pen' else 12)*math.sin(t);polyp(s,(x,y,z),.75,a,b,8,4 if f=='cactus_pen' else 2.8)
+    elif f=='leather_mushroom':
+        s.rod([(0,-27,0),(1,2,0)],6,a);grid=[]
+        for r in np.linspace(.05,1,18):grid.append([(27*r*math.cos(t),6-9*r*r+3*r*math.sin(t*5),20*r*math.sin(t)) for t in np.linspace(0,math.tau,65)])
+        s.add(grid_mesh(grid),a)
+        for j in range(33):t=j*2.399;rr=math.sqrt(j/33)*23;polyp(s,(rr*math.cos(t),7-7*(rr/23)**2,rr*.75*math.sin(t)),.5,a,b,8,2)
+    elif f in ('hand_leather','soft_fingers'):
+        s.ell((0,-17,0),(17,10,11),a)
+        paths=([(-17,9,-3),(-7,23,0),(4,15,3),(17,26,0),(26,7,-2)] if f=='hand_leather' else [(-21,24,-2),(-9,33,0),(8,23,3),(22,15,1)])
+        for x,y,z in paths:
+            pts=curve([(x*.45,-18,z),(x*.8,0,z+2),(x,y,z)],35);tube(s,pts,np.linspace(5 if f=='hand_leather' else 3.3,2.5,len(pts)),a)
+            for j in range(5):pos=pts[6+j*5]+[1,0,2];polyp(s,pos,.4,a,b,8,1.7)
+    elif f=='cauliflower':
+        s.rod([(0,-28,0),(0,-3,0)],3,c)
+        for j in range(7):
+            t=j*2.399;end=np.array([18*math.cos(t),8+j%3*8,10*math.sin(t)]);s.rod([(0,-5,0),end],2.2,a)
+            for q in range(7):
+                aa=q*2.399;pos=end+[6*math.cos(aa),q%3*3,5*math.sin(aa)];s.rod([end,pos],.8,a);polyp(s,pos,1,a,b,8,2.6)
+    elif f in ('pulsing','star_mat'):
+        if f=='pulsing':
+            for j in range(7):
+                t=j*2.399;pos=(14*math.cos(t),-7+j%3*9,8*math.sin(t));s.rod([(0,-26,0),pos],2,a);polyp(s,pos,2.2,a,b,8,11)
+        else:
+            for j in range(19):
+                t=j*2.399;rr=math.sqrt(j)*5;pos=(rr*math.cos(t),-12+3*math.sin(j),rr*.7*math.sin(t));s.rod([(pos[0],pos[1]-6,pos[2]),pos],.6,c);polyp(s,pos,1.2,a,b,8,5)
+    elif f=='organ_pipes':
+        for j in range(13):
+            t=j*2.399;rr=math.sqrt(j)*4;x=rr*math.cos(t);z=rr*math.sin(t);h=20+j%4*5;s.rod([(x,-23,z),(x,-23+h,z)],1.4,a);cup(s,(x,-23+h,z),1.8,1.2,a,c);polyp(s,(x,-22+h,z),1.3,b,b,8,5)
+        for y in [-17,-6]:
+            for j in range(8):t=j*math.tau/8;s.rod([(0,y,0),(14*math.cos(t),y,14*math.sin(t))],.8,a)
+    elif f in ('blue_blades','fire_blades'):
+        for j in range(5 if f=='blue_blades' else 3):
+            x=-21+j*(10 if f=='blue_blades' else 20);blade(s,[(x*.5,-27,0),(x,0,j%2*5),(x*.7+7,27-j%3*8,2)],6 if f=='blue_blades' else 11,a,twist=.6*j,lobes=2)
+        if f=='blue_blades':
+            # A natural broken edge reveals the diagnostic blue skeleton.
+            s.rod([(-12,1,5),(-5,13,6),(3,20,4)],2,b)
+        for j in range(25):x=-20+j%5*10;y=-16+j//5*8;s.ell((x,y,4),( .45,.6,.45),c)
+    elif f=='spiny_stolons':
+        for q in [-1,0,1]:
+            s.rod(curve([(-26,q*8,0),(0,q*7,4),(25,q*6,0)],35),1.2,a)
+            for j in range(6):
+                x=-22+j*9;s.cone((x,q*7,3),1.5,6,c,sides=6);polyp(s,(x+3,q*7+7,1),1,a,b,12,4)
+    elif f in ('zigzag_hydroid','cypress_hydroid','berry_hydroid','herringbone'):
+        if f=='zigzag_hydroid':
+            pts=[((-1)**j*2,-28+j*7,0) for j in range(9)];s.rod(pts,.6,a)
+            for j,p in enumerate(pts[1:]):
+                sign=(-1)**j;end=np.array(p)+[sign*10,4,1];s.rod([p,end],.4,a);cup(s,end,2.5,4,b,c,flute=8)
+        elif f=='berry_hydroid':
+            branch(s,(0,-28,0),23,.1,3,a,.75,.65,.3)
+            for j in range(15):t=j*2.399;r=10+3*(j%4);pos=(r*math.cos(t),5+r*.7*math.sin(t),4*math.sin(j));s.rod([(0,-5,0),pos],.4,a);polyp(s,pos,1.5,a,b,12,3)
+        else:
+            s.rod([(-7,-29,0),(0,0,0),(8,30,0)],.85,a)
+            n=12 if f=='cypress_hydroid' else 7
+            for j in range(n):
+                y=-23+j*48/n;span=(19 if f=='cypress_hydroid' else 24)*(1-(j/(n+1))*.6)
+                for sign in [-1,1]:
+                    s.rod([(y*.2,y,0),(sign*span,y+7,0)],.45,a)
+                    for q in range(3):
+                        p=(sign*span*(.3+.3*q),y+3+q*2,1);cup(s,p,1.2,2,b,c)
+    elif f=='sun_cups':
+        for x,y,z,r in [(-18,-17,-1,5),(-5,-6,3,6),(12,-14,1,7),(16,5,-2,5),(-13,11,-2,5),(1,20,0,4)]:
+            cup(s,(x,y,z),r,8,a,c,flute=12);polyp(s,(x,y+7,z),r*.7,a,b,24,7)
+    elif f in ('mushroom_septa','elongate_slit','spiny_slipper'):
+        rx,rz=(27,23) if f=='mushroom_septa' else (31,12) if f=='elongate_slit' else (15,31)
+        grid=[]
+        for r in np.linspace(.03,1,19):grid.append([(rx*r*math.cos(t),4-8*r*r,rz*r*math.sin(t)) for t in np.linspace(0,math.tau,81)])
+        s.add(grid_mesh(grid),a)
+        n=68 if f=='mushroom_septa' else 48
+        for j in range(n):
+            t=j*math.tau/n;line=[(rx*r*math.cos(t),4-8*r*r+1.3,rz*r*math.sin(t)) for r in np.linspace(.10,1,25)];s.rod(line,.35,b)
+            if f=='spiny_slipper' and j%2==0:s.cone((rx*.85*math.cos(t),1,rz*.85*math.sin(t)),.7,4,c,sides=5)
+        if f=='mushroom_septa':s.ell((0,5,0),(3,.5,2),c)
+        elif f=='elongate_slit':s.rod([(-22,5,0),(0,6,0),(23,5,0)],1.1,c)
+        else:s.rod([(0,6,-18),(0,6,18)],1.3,c)
+    elif f=='fleshy_donut':
+        for j in range(16):
+            t=j*math.tau/16;s.ell((17*math.cos(t),2,14*math.sin(t)),(6.5,8,5.5),a if j%3 else b,angle=t*.2)
+        cup(s,(0,-6,0),11,9,c,b,flute=12);s.ell((0,4,0),(4,.6,2),b)
+    elif f=='hammer_tips':
+        for j in range(5):t=j*2.399;pos=(16*math.cos(t),-5+j%3*8,11*math.sin(t));s.rod([(0,-25,0),pos],3,c);polyp(s,pos,3,a,b,12,10,True)
+    elif f=='flowerpot':
+        s.ell((0,-17,0),(18,12,14),c)
+        for j in range(19):t=j*2.399;r=math.sqrt(j)*4;pos=(r*math.cos(t),3+8*math.sin(j*.9),r*.75*math.sin(t));s.rod([(pos[0]*.8,-12,pos[2]*.8),pos],.8,a);polyp(s,pos,1.6,a,b,24,3.5)
+    elif f=='flared_tentacles':
+        blade(s,[(-29,-13,0),(0,0,3),(29,-11,0)],12,a,twist=.3,lobes=8)
+        s.rod(curve([(-25,-9,7),(0,3,9),(25,-7,7)],35),1.1,c)
+        for j in range(27):
+            t=j*math.tau/27;x=26*math.cos(t);z=10*math.sin(t);tip=(x*1.2,14+3*math.sin(t*3),z*1.8);s.rod(curve([(x,-9,z),(x*1.1,6,z*1.4),tip],24),.65,b);s.ell(tip,(1.1,1.7,1.1),c)
+    elif f=='bubble':
+        for j in range(15):t=j*2.399;rr=math.sqrt(j)*5;x=rr*math.cos(t);z=rr*math.sin(t)*.7;y=-10+12*(1-rr/22);s.ell((x,y,z),(6+j%3,8+j%2*4,5+j%2),a if j%3 else b);s.rod([(x,-23,z),(x,y-5,z)],1,c)
+    else:raise KeyError(f)
+
+def geometry(spec,color,base_parts=None):
+    if spec.key not in RECORDS:return base_parts
+    row=RECORDS[spec.key];a,b,c=map(rgb,row['palette']);s=_Sculpt(a);family=row['family'];f=row['form']
+    if family=='bryophytes':bryophyte(s,f,a,b,c)
+    elif family=='lichens':lichen(s,f,a,b,c)
+    elif family=='land_molluscs':mollusc(s,f,a,b,c)
+    elif family=='polyps':coral(s,f,a,b,c)
+    else:raise KeyError(family)
+    # Moderate individually specified views; no generic pedestal or background.
+    poses={'mushroom_septa':(.82,.25,-.15),'elongate_slit':(.75,-.15,.5),'spiny_slipper':(.6,.5,-.2),'fleshy_donut':(.75,.2,.2),'kidney_pen':(.7,-.2,.2),'concentric_fan':(.25,-.2,-.15),'map':(.15,.22,.18),'bullseye':(.1,-.18,-.2),'yellow_areoles':(.2,.3,-.1),'white_cushion':(.35,.2,.1),'capitulum':(.25,-.15,.1),'sun_cups':(.25,.2,-.15)}
+    rx,ry,rz=poses.get(f,(.18,-.22,.03));cx,sx=math.cos(rx),math.sin(rx);cy,sy=math.cos(ry),math.sin(ry);cz,sz=math.cos(rz),math.sin(rz);rot=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
+    for (v,ix),t,m,r in s.parts:v[:,:3]=v[:,:3]@rot.T;v[:,3:]=v[:,3:]@rot.T
+    xyz=np.concatenate([x[0][0][:,:3] for x in s.parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)*.5;scale=64/max(hi-lo)
+    for (v,ix),t,m,r in s.parts:v[:,:3]=(v[:,:3]-center)*scale
+    return s.parts
+
+
+SCIENTIFIC_SYNONYMS={'Dolichousnea longissima': ['Usnea longissima'], 'Niorma chrysophthalma': ['Teloschistes chrysophthalmus'], 'Pleopsidium chlorophanum': ['Acarospora chlorophana'], 'Whittenia vermiculum': ['Opisthostoma vermiculum'], 'Spiraculum parvum': ['Pterocyclos parvus'], 'Sphincterochila zonata': ['Sphincterochila boissieri'], 'Sclerophytum flexibile': ['Sinularia flexibilis']}
+GBIF_IDS={'Marchantia polymorpha': 2688570, 'Lunularia cruciata': 5286308, 'Riccardia multifida': 2689535, 'Ricciocarpos natans': 2688638, 'Conocephalum conicum': 2688562, 'Pellia epiphylla': 2689550, 'Sphaerocarpos donnellii': 5286303, 'Riella helicophylla': 2688657, 'Blasia pusilla': 2688661, 'Fossombronia wondraczekii': 7527936, 'Monoclea forsteri': 2688636, 'Haplomitrium hookeri': 2689552, 'Treubia lacunosa': 7637151, 'Calypogeia muelleriana': 2689329, 'Frullania dilatata': 2688740, 'Porella platyphylla': 5286317, 'Plagiochila asplenioides': 2688970, 'Bazzania trilobata': 2689063, 'Trichocolea tomentella': 2689242, 'Aneura pinguis': 5286381, 'Anthoceros agrestis': 2689592, 'Dendroceros crispus': 7938484, 'Notothylas orbicularis': 8078388, 'Sphagnum palustre': 2669006, 'Polytrichum commune': 2683084, 'Funaria hygrometrica': 5281229, 'Buxbaumia aphylla': 2682840, 'Diphyscium foliosum': 2682864, 'Tetraphis pellucida': 5283400, 'Schistostega pennata': 2679339, 'Leucobryum glaucum': 2675719, 'Cladonia cristatella': 7082719, 'Cladonia pyxidata': 2607695, 'Cladonia rangiferina': 8597577, 'Dolichousnea longissima': 3407877, 'Ramalina menziesii': 2608124, 'Alectoria sarmentosa': 11022230, 'Evernia prunastri': 2605261, 'Letharia vulpina': 2605403, 'Niorma chrysophthalma': 10948985, 'Xanthoria parietina': 8197849, 'Flavoparmelia caperata': 2606178, 'Parmelia sulcata': 2605963, 'Hypogymnia physodes': 7247635, 'Lobaria pulmonaria': 5260693, 'Peltigera canina': 2601144, 'Nephroma arcticum': 2601181, 'Solorina crocea': 2601134, 'Umbilicaria esculenta': 5260525, 'Dermatocarpon miniatum': 5259681, 'Sticta fuliginosa': 8695592, 'Cora pavonia': 8624958, 'Collema nigrescens': 5260630, 'Leptogium cyanescens': 2601012, 'Graphis scripta': 7249709, 'Rhizocarpon geographicum': 2600423, 'Protoparmeliopsis muralis': 8622852, 'Ochrolechia tartarea': 2600216, 'Dibaeis baeomyces': 8690616, 'Icmadophila ericetorum': 2600369, 'Pleopsidium chlorophanum': 2600577, 'Sphaerophorus globosus': 5261338, 'Platymma tweediei': 9868635, 'Geomalacus maculosus': 4564441, 'Limax maximus': 2295438, 'Ariolimax columbianus': 2294090, 'Triboniophorus graeffei': 2297504, 'Ibycus rachelae': 9671019, 'Testacella haliotidea': 5190912, 'Daudebardia rufa': 4562640, 'Selenochlamys ysbryda': 9418736, 'Oopelta capensis': 9671310, 'Atopos smithi': 10792079, 'Plectostoma concinnum': 9963109, 'Whittenia vermiculum': 10682713, 'Rhiostoma housei': 10527383, 'Spiraculum parvum': 10729680, 'Cyclophorus volvulus': 8353772, 'Diplommatina folliculus': 7592828, 'Pupilla muscorum': 5190466, 'Vertigo antivertigo': 4567237, 'Clausilia bidentata': 4571002, 'Rumina decollata': 2294129, 'Cerion uva': 7884328, 'Amphidromus inversus': 9025651, 'Liguus fasciatus': 4304764, 'Polymita picta': 9187608, 'Megalobulimus oblongus': 9189798, 'Powelliphanta superba': 8167580, 'Acavus haemastoma': 10843401, 'Helicophanta bicingulata': 9928936, 'Sphincterochila zonata': 8808664, 'Trochulus hispidus': 7363930, 'Montipora capricornis': 2259946, 'Pavona cactus': 2260529, 'Turbinaria reniformis': 5184556, 'Zoanthus sociatus': 2257973, 'Palythoa tuberculosa': 5720714, 'Anthelia glauca': 5185290, 'Corallium rubrum': 5185014, 'Duncanopsammia axifuga': 2259554, 'Sarcophyton glaucum': 5185179, 'Lobophytum pauciflorum': 2262794, 'Sclerophytum flexibile': 12097309, 'Dendronephthya hemprichi': 2263519, 'Xenia umbellata': 5185329, 'Clavularia viridis': 9803118, 'Tubipora musica': 2263694, 'Heliopora coerulea': 2264328, 'Millepora complanata': 2265096, 'Hydractinia echinata': 2265871, 'Obelia geniculata': 2268160, 'Sertularia cupressina': 5186271, 'Eudendrium racemosum': 2266177, 'Halecium halecinum': 4283053, 'Tubastraea coccinea': 2259549, 'Fungia fungites': 2260627, 'Herpolitha limax': 2260647, 'Ctenactis echinata': 2260589, 'Cynarina lacrymalis': 2260335, 'Fimbriaphyllia ancora': 7014536, 'Goniopora stokesi': 2260465, 'Catalaphyllia jardinei': 2259226, 'Plerogyra sinuosa': 2259273}
+GROUP_REFERENCES={
+'bryophytes':['https://www.bibsbryology.org/learning/species-finder/','https://www.britishbryologicalsociety.org.uk/wp-content/uploads/2025/06/Key-to-British-Irish-Bryophytes-Liverworts.pdf','https://www.dcceew.gov.au/science-research/abrs/online-resources/bryophytes'],
+'lichens':['https://britishlichensociety.org.uk/species','https://britishlichensociety.org.uk/resources/species-accounts/lobaria-pulmonaria','https://britishlichensociety.org.uk/sites/default/files/Dibaeis%20baeomyces.pdf'],
+'land_molluscs':['https://pmc.ncbi.nlm.nih.gov/articles/PMC4034611/','https://zenodo.org/records/20255199','https://australian.museum/learn/animals/molluscs/red-triangle-slug/'],
+'polyps':['https://www.marinespecies.org/','https://www.coralsoftheworld.org/coral_id/','https://qrius.si.edu/browse/object/10009244','https://www.coralsoftheworld.org/species_factsheets/species_factsheet_summary/plerogyra-sinuosa/'],
+}
+SOURCE_INFO={k:dict(source='분류·형태 자료에 근거해 작성한 자체 픽셀 3D 조형',license='프로젝트 라이선스; 외부 사진이나 메시를 복제하지 않음',scientific_name=row['scientific_name'],scientific_synonyms=SCIENTIFIC_SYNONYMS.get(row['scientific_name'],[]),taxonomy_url='https://www.gbif.org/species/'+str(GBIF_IDS[row['scientific_name']]),morphology_references=GROUP_REFERENCES[row['family']],geometry_note='실물의 주요 구조를 가독성 있게 단순화한 조형; 비율·미세구조의 학술 도판은 아님') for k,row in RECORDS.items()}
--- before/src/decade_nature_b07_46.py
+++ after/src/decade_nature_b07_46.py
@@ -0,0 +1,246 @@
+"""Thirty marine annelids: individually composed bodies, crowns and tubes."""
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from decade_botanical_b02_46 import _Builder
+from decade_botanical_b06_46 import C,place
+
+ROWS='''
+eunice_aphroditois|유니케 아프로디토이스|633951|C4A96C|다섯 머리 더듬이와 턱·길고 굽은 몸
+aphrodita_aculeata|아프로디타 아쿨레아타|A07C48|79A6C0|납작한 타원 몸과 황금빛 털·무지갯빛 강모
+alitta_virens|알리타 비렌스|438B82|91BAC6|청록색 긴 마디 몸·양옆의 다리 같은 돌기
+poeobius_meseres|포에오비우스 메세레스|BAD2CE|CE8E59|마디가 두드러지지 않는 젤라틴 몸과 내부 소화관
+swima_bombiviridis|스위마 봄비비리디스|AABED0|7CC775|머리 뒤 여덟 녹색 주머니와 긴 측면 강모
+tomopteris_helgolandica|토몹테리스 헬골란디카|79B6D3|CAE0E5|투명한 긴 몸·넓은 헤엄 돌기·가늘어진 꼬리
+chaetopterus_pugaporcinus|카이토프테루스 푸가포르키누스|D9A0B0|A675B3|둥근 두 덩이처럼 부푼 분홍색 부유 몸
+lagis_koreni|라기스 코레니|C5AC7F|C78B66|모래 알갱이의 굽은 원뿔 관·황금빛 머리 빗
+lanice_conchilega|라니케 콘킬레가|A89776|D8C7A4|모래 관 입구의 불규칙한 술과 긴 먹이 촉수
+sabellaria_alveolata|사벨라리아 알베올라타|AB855E|D6B475|벌집처럼 밀집한 모래 관과 작은 머리 뚜껑
+owenia_fusiformis|오웨니아 푸시포르미스|B8B0A0|A36F7A|모래 관 위의 짧고 갈라진 엽상 촉수
+arenicola_marina|아레니콜라 마리나|A96E63|B83E49|굵은 앞몸·중간의 가지 아가미·매끈한 꼬리
+alvinella_pompejana|알비넬라 폼페야나|9C9B97|B75D47|종이 같은 관·등의 가는 털·붉은 머리 아가미
+glycera_dibranchiata|글리케라 디브랑키아타|BD676D|553D47|붉고 길쭉한 몸·돌출한 주둥이와 네 턱
+nephtys_hombergii|네프티스 홈베르기|D5BA9E|C88A7B|두툼한 사각 마디와 양옆의 노 모양 돌기
+harmothoe_imbricata|하르모토에 임브리카타|8C799D|CEC4D1|열다섯 쌍의 겹친 등 비늘과 흰 강모
+lepidonotus_squamatus|레피도노투스 스콰마투스|B17F55|DBBF87|열두 쌍의 거친 등 비늘과 짧고 넓은 몸
+euphrosine_foliosa|유프로시네 폴리오사|C85A52|E4DFCC|짧은 붉은 몸 전체에 달린 빽빽한 흰 털 다발
+amphinome_rostrata|암피노메 로스트라타|547B9E|DEE4DC|긴 청색 몸과 양옆의 밝은 강모 띠
+hermodice_carunculata|헤르모디케 카룬쿨라타|BE655B|ECE0D4|붉은 마디·흰 강모·붉게 갈라진 등 아가미
+sabella_spallanzanii|사벨라 스팔란차니|C5A475|A47168|가느다란 관 위 나선으로 펼쳐진 깃털 관
+bispira_brunnea|비스피라 브룬네아|8D665A|C9B595|두 갈래로 나뉜 갈색 깃털 관과 띠무늬
+branchiomma_bombyx|브란키옴마 봄빅스|9C7D62|D5BD86|띠 있는 깃털 관과 촉수 가장자리의 눈점
+spirobranchus_giganteus|스피로브란쿠스 기간테우스|688ABD|C4D0E5|같은 색 두 원뿔 나선형 깃털 관
+serpula_vermicularis|세르풀라 베르미쿨라리스|DBCBB9|C75A64|굽은 석회관·붉은 말굽 모양 관·깔때기 뚜껑
+hydroides_elegans|히드로이데스 엘레간스|DBD5BC|9F8CA5|가느다란 흰 관·작은 관·가시 고리 뚜껑
+spirorbis_spirorbis|스피로르비스 스피로르비스|E3D9C7|C46658|납작하게 감긴 흰 석회관과 작은 붉은 관
+ditrupa_arietina|디트루파 아리에티나|E4D4AD|C98782|자유로운 상아 송곳니 모양 관·작은 깃털 관
+phragmatopoma_californica|프라그마토포마 칼리포르니카|A08E72|96749D|거친 모래 관 군락과 보라색 머리 관
+riftia_pachyptila|리프티아 파키프틸라|E2D4C3|BF4D59|키 큰 흰 관 끝의 붉은 아가미 깃
+'''
+DATA={r.split('|')[0]:r.split('|')[1:] for r in ROWS.strip().splitlines()}
+SUBJECTS={k:ObjectSpec(k,v[0],'특집','decade_nature_b07_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()}
+COLORS={k:s.color for k,s in SUBJECTS.items()}
+FEATURES={k:v[3] for k,v in DATA.items()}
+SUBJECT_THEMES={k:'marine_annelids' for k in DATA}
+EVENT_KINDS={}
+SOURCE_INFO={k:{'kind':'authored_marine_annelid','scientific_name':k.replace('_',' ').capitalize(),'topic_fit':v[3],
+ 'source':'47차 자체 제작 바다 환형동물 메시','license':'프로젝트 라이선스',
+ 'references':['https://australian.museum/learn/animals/worms/polychaetes/','https://seanet.stanford.edu/Polychaeta','https://www.mbari.org/animal/balloon-worm/','https://www.mbari.org/animal/bomber-worm/','https://www.mbari.org/animal/pompeii-worm/'],
+ 'visual_convention':'구조를 강조한 픽셀 모형이며 실제 크기 비교가 아닙니다. 반투명 종은 내부 관을 보이는 설명용 열린 윤곽으로 표현합니다. 한국어 이름은 학명 음역입니다.'} for k,v in DATA.items()}
+IVORY=C('E9DFCC');DARK=C('463D4D');GOLD=C('C8AA58');RED=C('C25859')
+
+def vec(p):return np.array(p,dtype=float)
+
+def aligned(b,p,d,length,width,color,depth=None):
+    """Orient a long-Y ellipsoid along a true three-dimensional tangent."""
+    from calendar_renderer import rotation
+    d=vec(d);d/=max(1e-9,np.linalg.norm(d));axis=np.cross((0,1,0),d)
+    dot=float(np.clip(d[1],-1,1));mat=rotation(axis/np.linalg.norm(axis),math.acos(dot)) if np.linalg.norm(axis)>1e-8 else (rotation((1,0,0),math.pi) if dot<0 else np.eye(3))
+    q=_Builder(color);q.ball((0,0,0),(width,length,width if depth is None else depth),color)
+    for (v,ix),c,m,r in q.parts:
+        v=v.copy();v[:,:3]=v[:,:3]@mat.T+vec(p);v[:,3:]=v[:,3:]@mat.T;b.parts.append(((v,ix),c,m,r))
+
+def curve(n=28,length=64,bend=11,z=5):
+    return [vec((bend*math.sin(t*math.tau*.8),length*(t-.5),z*math.sin(t*math.pi*1.5))) for t in np.linspace(0,1,n)]
+
+def worm(b,points,r,color,side,bristles=0,paddles=0,scales=0):
+    for j,p in enumerate(points):
+        t=j/(len(points)-1);w=r*(.45+.55*math.sin(math.pi*(.12+.8*t)))
+        direction=points[min(j+1,len(points)-1)]-points[max(0,j-1)]
+        aligned(b,p,direction,np.linalg.norm(direction)*.33,w,color,w*.7)
+        for sign in (-1,1):
+            q=p+vec((sign*w,0,0))
+            if paddles:aligned(b,q+vec((sign*paddles*.5,0,0)),(sign,0,.3),paddles,w*.5,side,w*.28)
+            for a in range(bristles):
+                b.tube([q,q+vec((sign*(5+a*.7),a-1,1+a*.3))],.28,side)
+        if scales:
+            for sign in (-1,1):b.ball(p+vec((sign*w*.48,0,w*.65)),(w*.9,w*.95,.9),side)
+    return points[-1]
+
+def shell(b,points,radii,color):
+    """Open-ended shell, with separate inside walls and annular lips."""
+    rings=[]
+    for j,p in enumerate(points):
+        tangent=vec(points[min(j+1,len(points)-1)])-vec(points[max(0,j-1)]);tangent/=np.linalg.norm(tangent)
+        u=np.cross(tangent,(0,0,1))
+        if np.linalg.norm(u)<1e-6:u=np.cross(tangent,(1,0,0))
+        u/=np.linalg.norm(u);v=np.cross(tangent,u)
+        rings.append([(vec(p)+radius*(math.cos(a)*u+math.sin(a)*v)).tolist() for radius in (radii[j],radii[j]*.76) for a in np.linspace(0,math.tau,13)[:-1]])
+    verts=sum(rings,[]);ix=[]
+    for j in range(len(points)-1):
+        for inner in (0,12):
+            for a in range(12):
+                x=j*24+inner+a;y=j*24+inner+(a+1)%12
+                ix.extend((x,y,x+24,y,y+24,x+24) if inner==0 else (x,x+24,y,y,x+24,y+24))
+    for j in (0,len(points)-1):
+        for a in range(12):
+            x=j*24+a;y=j*24+(a+1)%12;ix.extend((x,x+12,y,y,x+12,y+12))
+    b.mesh(verts,ix,color)
+
+def grit(b,points,radii,color,count=100):
+    for j in range(count):
+        f=(j*.61803398875)%1;u=f*(len(points)-1);i=min(int(u),len(points)-2);p=vec(points[i])*(1-u+i)+vec(points[i+1])*(u-i)
+        radius=radii[i];a=j*2.39996
+        b.ball(p+vec((radius*math.cos(a),0,radius*math.sin(a))),(1.1,.8,.9),tuple(min(1,x*(.7+.3*(j%4))) for x in color))
+
+def fan(b,p,n,r,height,color,band=False,eyes=False,split=0):
+    p=vec(p)
+    for j in range(n):
+        a=math.tau*j/n;end=p+vec((r*math.cos(a),height+split*math.sin(a),r*math.sin(a)))
+        b.tube([p,(p+end)/2+vec((0,3,0)),end],.4,color)
+        for k in (2,4,6,8):
+            t=k/10;q=p*(1-t)+end*t;w=(1-t)*3+.5;perp=vec((-math.sin(a),0,math.cos(a)))
+            b.tube([q-perp*w,q,q+perp*w],.24,IVORY if band and k==4 else color)
+        if eyes:b.ball(end*.94+p*.06,(.7,.7,.7),DARK)
+
+def normalize(b):
+    parts=b.finish(.12);xyz=np.concatenate([v[:,:3] for (v,_),*rest in parts]);low=xyz.min(0);high=xyz.max(0);center=(low+high)/2;scale=69/max(high-low)
+    return [(((np.column_stack(((v[:,:3]-center)*scale,v[:,3:]))).astype('f4'),ix),c,m,r) for (v,ix),c,m,r in parts]
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key;n,a,s,feature=DATA[k];A=C(a);S=C(s);b=_Builder(A)
+    if k=='eunice_aphroditois':
+        head=worm(b,curve(36,78,13,6),2.9,A,S,2,1.3)
+        for j in range(5):b.tube([head,head+vec(((j-2)*2,4,2)),head+vec(((j-2)*3,10,3))],.45,S)
+        for sign in (-1,1):b.tube([head,head+vec((sign*3,5,2)),head+vec((sign,7,4))],.8,DARK)
+    elif k=='aphrodita_aculeata':
+        b.ball((0,0,0),(16,28,10),A)
+        for j in range(95):
+            t=j*2.39996;y=(j/94-.5)*53;width=15*math.sqrt(max(.05,1-(y/29)**2));p=vec((width*math.cos(t),y,8*math.sin(t)))
+            b.tube([p,p+vec((math.cos(t)*7,2,math.sin(t)*5))],.35,GOLD if j%3 else S)
+    elif k=='alitta_virens':worm(b,curve(32,76,17,8),3.5,A,S,1,3.4)
+    elif k=='poeobius_meseres':
+        for a in np.linspace(0,math.tau,9)[:-1]:b.tube([(13*math.cos(a)*math.sin(t),20*math.cos(t),10*math.sin(a)*math.sin(t)) for t in np.linspace(.12,math.pi-.12,17)],.5,A)
+        b.tube([(-3,13,0),(-7,5,2),(4,-3,0),(1,-14,0)],2.5,S)
+        for sign in (-1,1):b.tube([(sign*3,18,0),(sign*10,25,0),(sign*14,19,1)],.65,A)
+    elif k=='swima_bombiviridis':
+        head=worm(b,curve(19,48,5,3),2.5,A,IVORY,3,1.4)
+        b.tube([(0,-20,3),(1,5,2),(0,20,3)],1.1,C('BA905C'))
+        for j in range(4):
+            for sign in (-1,1):b.ball(head+vec((sign*(3+j*.5),-j*2.4,3)),(1.8,2.4,1.8),S)
+    elif k=='tomopteris_helgolandica':
+        pts=curve(20,67,9,6);worm(b,pts,1.8,A,S,0,5)
+        b.tube([pts[0],pts[0]+vec((5,-16,2))],.6,A)
+        for sign in (-1,1):b.tube([pts[-1],pts[-1]+vec((sign*14,8,1))],.7,S)
+    elif k=='chaetopterus_pugaporcinus':
+        b.ball((0,-6,0),(20,23,16),A);b.ball((0,15,0),(15,14,13),S)
+        for sign in (-1,1):
+            b.ball((sign*15,5,5),(7,5,5),A);b.tube([(sign*11,18,3),(sign*20,26,2)],1.5,A)
+        for j in range(5):b.tube([(-8+j*4,-23,9),(-8+j*4,-27,8)],.4,S)
+    elif k=='lagis_koreni':
+        pts=[(0,-30,0),(-3,-12,0),(0,8,1),(7,24,2)];shell(b,pts,[2,5,8,10],A);grit(b,pts,[2,5,8,10],S,130)
+        for sign in (-1,1):
+            for j in range(7):b.tube([(7+sign*2,25,3),(7+sign*(4+j),31+j*.5,5)],.65,GOLD)
+        b.ball((7,25,1),(5,3,5),RED)
+    elif k=='lanice_conchilega':
+        pts=[(-4,-30,0),(0,-5,0),(1,17,0)];shell(b,pts,[6,6,6],A);grit(b,pts,[6]*3,S,100)
+        for j in range(13):
+            a=j*math.tau/13;p=vec((1+6*math.cos(a),17,6*math.sin(a)));b.tube([p,p+vec((4*math.cos(a),7+j%3,4*math.sin(a)))],.7,S)
+        for j in range(7):b.tube([(1,17,0),(-15+j*5,30+j%3,3),(-22+j*7,25,7)],.35,S)
+    elif k=='sabellaria_alveolata':
+        for j,(x,z,h) in enumerate([(-12,-6,15),(0,-7,21),(12,-5,18),(-7,6,27),(7,7,24),(0,17,13)]):
+            pts=[(x,-24,z),(x,h,z)];shell(b,pts,[5.7,5.7],A);grit(b,pts,[5.7]*2,S,27);b.ball((x,h-1,z),(3,1,3),DARK)
+            for a in np.linspace(0,math.tau,9)[:-1]:b.tube([(x,h,z),(x+4*math.cos(a),h+2,z+4*math.sin(a))],.5,GOLD)
+    elif k=='owenia_fusiformis':
+        pts=[(-6,-30,0),(0,0,0),(4,17,1)];shell(b,pts,[4,4,4],A);grit(b,pts,[4]*3,IVORY,65)
+        for j in range(6):
+            a=j*math.tau/6;aligned(b,(4+5*math.cos(a),23,5*math.sin(a)),(math.cos(a),1,math.sin(a)),8,2,S,1)
+    elif k=='arenicola_marina':
+        pts=curve(29,76,12,3);worm(b,pts,4,A,S)
+        for j in range(10,21):
+            for sign in (-1,1):
+                p=pts[j]+vec((sign*3,0,2));b.tube([p,p+vec((sign*5,2,1))],.6,S)
+                for t in (2,4):b.tube([p+vec((sign*t,t*.4,0)),p+vec((sign*(t+1),t*.4+3,2))],.35,S)
+        b.tube([pts[0],pts[0]+vec((-8,-13,0)),pts[0]+vec((-2,-20,0))],1.5,A)
+    elif k=='alvinella_pompejana':
+        shell(b,[(0,-29,0),(2,-8,1)], [8,8],C('AF9E8A'));pts=curve(16,44,5,0);head=worm(b,pts,4,A,IVORY,2,1)
+        for j in range(14):p=pts[j];b.tube([p+vec((0,0,3)),p+vec((4*math.sin(j),-3,11))],.3,IVORY)
+        for j in range(5):b.tube([head,head+vec(((j-2)*2,9+j%2,1)),head+vec(((j-2)*3,13,2))],1,S)
+    elif k=='glycera_dibranchiata':
+        pts=curve(32,72,18,3);head=worm(b,pts,3.2,A,S,1);b.tube([head,head+vec((0,10,1))],2.7,S)
+        for j in range(4):
+            a=j*math.tau/4;p=head+vec((2*math.cos(a),10,2*math.sin(a)));b.tube([p,p+vec((math.cos(a)*2,3,math.sin(a)*2)),p+vec((0,5,0))],.7,DARK)
+    elif k=='nephtys_hombergii':
+        pts=curve(24,67,7,2)
+        for j,p in enumerate(pts):b.box(p,(8*(.5+.5*math.sin((j+2)/27*math.pi)),2.7,4.8),A)
+        for p in pts[1:-1]:
+            for sign in (-1,1):aligned(b,p+vec((sign*6,0,0)),(sign,.2,0),4,1.8,S,.7)
+        for sign in (-1,1):b.tube([pts[-1],pts[-1]+vec((sign*4,5,0))],.4,S)
+    elif k in ('harmothoe_imbricata','lepidonotus_squamatus'):
+        count=15 if k.startswith('harmothoe') else 12;pts=curve(count,57 if count==15 else 45,4,1);worm(b,pts,5 if count==15 else 7,A,IVORY,2)
+        for j,p in enumerate(pts):
+            for sign in (-1,1):
+                q=p+vec((sign*3,1,3));b.ball(q,(4.4,3.5,1.7),S)
+                if count==12:
+                    for a in range(3):b.ball(q+vec(((a-1)*1.7,0,1.6)),(.5,.7,.4),A)
+    elif k in ('euphrosine_foliosa','amphinome_rostrata','hermodice_carunculata'):
+        short=k.startswith('euphrosine');pts=curve(16 if short else 27,40 if short else 70,7 if short else 14,3)
+        worm(b,pts,6 if short else 4,A,S,4 if short else 3,1.1)
+        if k.startswith('hermodice'):
+            for p in pts[2:-2]:
+                for sign in (-1,1):b.tube([p+vec((sign*2,0,3)),p+vec((sign*3,2,7)),p+vec((sign*5,4,8))],.6,RED)
+    elif k=='sabella_spallanzanii':
+        shell(b,[(-3,-32,0),(0,-5,0)],[3,4],A)
+        b.tube([(0,-6,0),(0,12,0)],1.3,S)
+        for j in range(25):
+            a=j*math.tau/12;r=8+j*.5;p=(r*math.cos(a),1+j*.85,r*math.sin(a))
+            b.tube([(0,-5,0),(r*.5*math.cos(a),j*.6,r*.5*math.sin(a)),p],.5,S)
+            fan(b,p,3,3,10,S,True)
+    elif k=='bispira_brunnea':
+        shell(b,[(0,-32,0),(0,-3,0)],[4,4],A)
+        for sign in (-1,1):fan(b,(sign*5,0,0),14,15,24,S,True,split=7*sign)
+    elif k=='branchiomma_bombyx':
+        shell(b,[(-3,-27,0),(0,-1,0)],[5,5],A);fan(b,(0,0,0),22,24,23,S,True,True)
+    elif k=='spirobranchus_giganteus':
+        shell(b,[(-12,-20,0),(0,-10,0),(9,-15,0)],[3,4,3],IVORY)
+        for sign in (-1,1):
+            b.tube([(0,-12,0),(sign*10,-10,0),(sign*14,22,0)],.8,A)
+            for j in range(8):
+                y=-7+j*4;r=14-j*1.5
+                pts=[(sign*14+r*math.cos(t),y+t/math.tau*3,r*math.sin(t)) for t in np.linspace(0,math.tau,19)]
+                b.tube(pts,.65,A)
+                for index,p in enumerate(pts[:-1]):
+                    a=index*math.tau/18;tip=vec(p)+vec((2*math.cos(a),2.8,2*math.sin(a)))
+                    b.tube([(sign*14,y,0),p,tip],.35,S)
+    elif k=='serpula_vermicularis':
+        shell(b,[(-19,-23,0),(-11,-29,2),(0,-15,0),(3,0,0)],[4,5,5,5],A);fan(b,(3,0,0),20,22,24,S,True,split=5)
+        b.tube([(3,0,0),(14,24,2)],.8,S);b.profile([(0,0),(1,0),(5,4),(0,3)],pos=(14,24,2),color=S)
+    elif k=='hydroides_elegans':
+        shell(b,[(-14,-25,0),(-4,-16,0),(-9,-4,0),(0,4,0)],[2.5]*4,A);fan(b,(0,4,0),12,12,15,S)
+        b.tube([(0,4,0),(15,22,0)],.6,S)
+        for j in range(8):
+            a=j*math.tau/8;p=vec((15+4*math.cos(a),22,4*math.sin(a)));b.tube([(15,22,0),p,p+vec((0,5,0))],.5,S)
+    elif k=='spirorbis_spirorbis':
+        pts=[(r*math.cos(t),r*math.sin(t),0) for t in np.linspace(0,math.tau*2.1,60) for r in [3+1.2*t]];shell(b,pts,[2.3]*len(pts),A)
+        p=pts[-1];fan(b,p,11,9,14,S)
+    elif k=='ditrupa_arietina':
+        pts=[(-13,-30,0),(-5,-16,0),(2,4,0),(15,22,0)];shell(b,pts,[.8,2.3,4,5],A);fan(b,pts[-1],12,8,10,S,True)
+    elif k=='phragmatopoma_californica':
+        for x,z,h in [(-12,-3,4),(0,-5,17),(12,0,10),(-4,8,0)]:
+            pts=[(x,-25,z),(x,h,z)];shell(b,pts,[5,5],A);grit(b,pts,[5,5],IVORY,32);fan(b,(x,h,z),9,7,10,S);b.ball((x,h+2,z),(3,1,3),DARK)
+    elif k=='riftia_pachyptila':
+        for x,z,h,lean in [(-13,-1,14,-3),(0,3,32,2),(13,0,23,5)]:
+            shell(b,[(x,-30,z),(x+lean*.4,0,z),(x+lean,h,z)],[3,3.2,3.5],A)
+            for j in range(7):aligned(b,(x+lean+(j-3)*.75,h+7+(3-abs(j-3)),z),(0,1,.13*(j-3)),8,1.1,S,.8)
+    else:raise KeyError(k)
+    return normalize(b)
--- before/src/decade_objects46.py
+++ after/src/decade_objects46.py
@@ -0,0 +1,1272 @@
+"""Hand-authored recognizable object assemblies; no date/name/colour variants.
+
+Coordinates describe real structural parts in a small sculptural interpretation.
+Rendering imports are deliberately lazy to avoid calendar registry import cycles.
+"""
+from __future__ import annotations
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+
+# Each row is one actual subject, never a generated adjective or indexed variant.
+_NAMES = '''
+hammer|망치
+claw_hammer|장도리
+mallet|나무망치
+screwdriver|드라이버
+adjustable_wrench|몽키스패너
+pipe_wrench|파이프렌치
+pliers|펜치
+locking_pliers|바이스플라이어
+scissors|가위
+handsaw|손톱
+hacksaw|쇠톱
+axe|도끼
+pickaxe|곡괭이
+shovel|삽
+garden_fork|쇠스랑
+rake|갈퀴
+hoe|괭이
+crowbar|쇠지렛대
+spirit_level|수평계
+tape_measure|줄자
+vernier_caliper|버니어캘리퍼스
+micrometer|마이크로미터
+hand_drill|수동드릴
+power_drill|전동드릴
+soldering_iron|납땜인두
+bench_vise|탁상바이스
+c_clamp|C형 클램프
+paint_roller|페인트롤러
+paintbrush|페인트붓
+putty_knife|퍼티나이프
+trowel|미장흙손
+staple_gun|타카
+caulking_gun|코킹건
+wheelbarrow|외바퀴손수레
+ladder|사다리
+stepladder|접이식발판사다리
+fire_extinguisher|소화기
+watering_can|물뿌리개
+spray_bottle|분무기
+bucket|양동이
+frying_pan|프라이팬
+saucepan|편수냄비
+stockpot|곰솥
+wok|웍
+kettle|주전자
+teapot|차주전자
+coffee_pot|모카포트
+french_press|프렌치프레스
+coffee_grinder|수동커피그라인더
+rolling_pin|밀대
+whisk|거품기
+ladle|국자
+slotted_spatula|뒤집개
+colander|소쿠리
+strainer|체
+grater|강판
+corkscrew|코르크마개따개
+can_opener|통조림따개
+nutcracker_tool|호두까기집게
+mortar_pestle|절구와공이
+meat_grinder|고기분쇄기
+toaster|토스터
+blender|믹서기
+stand_mixer|반죽기
+microwave|전자레인지
+refrigerator|냉장고
+washing_machine|드럼세탁기
+vacuum_cleaner|진공청소기
+electric_iron|다리미
+sewing_machine|재봉틀
+desk_fan|탁상선풍기
+hair_dryer|헤어드라이어
+telephone|다이얼전화기
+camera|사진기
+binoculars|쌍안경
+telescope|천체망원경
+microscope|현미경
+balance_scale|양팔저울
+hourglass|모래시계
+globe|지구본
+abacus|주판
+typewriter|타자기
+computer_mouse|컴퓨터마우스
+keyboard|컴퓨터키보드
+monitor|컴퓨터모니터
+printer|프린터
+projector|영사기
+radio|라디오
+television|브라운관텔레비전
+game_controller|게임컨트롤러
+flashlight|손전등
+table_lamp|탁상스탠드
+street_lamp|가로등
+traffic_light|신호등
+mailbox|우편함
+postbox|우체통
+fire_hydrant|소화전
+park_bench|공원벤치
+rocking_chair|흔들의자
+office_chair|사무용의자
+stool|스툴
+wheelchair|휠체어
+shopping_cart|쇼핑카트
+baby_stroller|유모차
+suitcase|여행가방
+backpack|배낭
+umbrella|우산
+spectacles|안경
+padlock|자물쇠
+key|열쇠
+door_knob|문손잡이
+door_hinge|경첩
+zipper|지퍼
+safety_pin|옷핀
+clothespin|빨래집게
+paperclip|종이클립
+stapler|스테이플러
+hole_punch|종이펀치
+adhesive_tape_dispenser|테이프커터
+pencil_sharpener|연필깎이
+fountain_pen|만년필
+compass_drawing|제도용컴퍼스
+rubber_stamp|고무도장
+ink_bottle|잉크병
+book|책
+chess_knight|체스나이트
+chess_rook|체스룩
+chess_bishop|체스비숍
+chess_queen|체스퀸
+chess_king|체스킹
+chess_pawn|체스폰
+domino|도미노패
+die|주사위
+spinning_top|팽이
+yo_yo|요요
+rubiks_cube|루빅스큐브
+skateboard|스케이트보드
+roller_skate|롤러스케이트
+ice_skate|아이스스케이트
+snowshoe|설피
+ski|스키
+sled|썰매
+tennis_racket|테니스라켓
+badminton_racket|배드민턴라켓
+baseball_glove|야구글러브
+baseball_bat|야구배트
+golf_club|골프채
+bowling_pin|볼링핀
+bowling_ball|볼링공
+basketball_hoop|농구골대
+football_helmet|미식축구헬멧
+fencing_mask|펜싱마스크
+archery_bow|양궁활
+fishing_rod|낚싯대
+anchor|닻
+lifebuoy|구명환
+diving_fins|오리발
+scuba_tank|스쿠버공기통
+ship_wheel|배조타륜
+propeller|프로펠러
+bicycle|자전거
+unicycle|외발자전거
+kick_scooter|킥보드
+motorcycle|오토바이
+car|승용차
+bus|버스
+pickup_truck|픽업트럭
+dump_truck|덤프트럭
+fire_engine|소방차
+ambulance|구급차
+tractor|트랙터
+excavator|굴착기
+bulldozer|불도저
+forklift|지게차
+road_roller|로드롤러
+concrete_mixer_truck|콘크리트믹서트럭
+tower_crane|타워크레인
+steam_locomotive|증기기관차
+tram|전차
+cable_car|케이블카
+sailboat|돛단배
+canoe|카누
+submarine|잠수함
+tugboat|예인선
+airplane|비행기
+helicopter|헬리콥터
+glider|글라이더
+rocket|로켓
+space_shuttle|우주왕복선
+satellite|인공위성
+space_station|우주정거장
+parachute|낙하산
+wind_turbine|풍력발전기
+water_wheel|물레방아
+windmill|풍차
+lighthouse|등대
+water_tower|급수탑
+pagoda|석탑
+torii|도리이
+triumphal_arch|개선문
+suspension_bridge|현수교
+drawbridge|도개교
+igloo|이글루
+tent|텐트
+castle|성곽
+pyramid|피라미드
+observatory|천문대
+radio_telescope|전파망원경
+oil_derrick|유정탑
+cooling_tower|냉각탑
+grain_silo|곡물사일로
+solar_panel|태양전지판
+tesla_coil|테슬라코일
+van_de_graaff|밴더그래프발생기
+orrery|태양계의
+gyroscope|자이로스코프
+newtons_cradle|뉴턴의요람
+prism|유리프리즘
+horseshoe_magnet|말굽자석
+electromagnet|전자석
+electric_motor|전동기
+transformer|변압기
+oscilloscope|오실로스코프
+multimeter|멀티미터
+geiger_counter|가이거계수기
+gears|맞물린기어
+pulley|도르래
+piston|피스톤
+crankshaft|크랭크축
+ball_bearing|볼베어링
+coil_spring|코일스프링
+chain|쇠사슬
+bolt|볼트
+wing_nut|나비너트
+erlenmeyer_flask|삼각플라스크
+round_bottom_flask|둥근바닥플라스크
+beaker|비커
+graduated_cylinder|메스실린더
+test_tube_rack|시험관대
+retort_stand|실험용스탠드
+bunsen_burner|분젠버너
+funnel|깔때기
+pipette|피펫
+syringe|주사기
+centrifuge|원심분리기
+petri_dish|페트리접시
+desiccator|데시케이터
+distillation_apparatus|증류장치
+anemometer|풍속계
+rain_gauge|우량계
+barometer|기압계
+sextant|육분의
+surveying_theodolite|경위의
+stethoscope|청진기
+crutches|목발
+walker|보행보조기
+prosthetic_leg|의족
+first_aid_box|구급상자
+toilet|양변기
+urinal|소변기
+bathtub|욕조
+washbasin|세면대
+shower_head|샤워기
+faucet|수도꼭지
+radiator|난방라디에이터
+boiler|보일러
+air_conditioner|에어컨
+ceiling_fan|천장선풍기
+dishwasher|식기세척기
+rice_cooker|전기밥솥
+waffle_iron|와플기
+sandwich_press|샌드위치프레스
+citrus_press|감귤착즙기
+food_scale|주방저울
+pressure_cooker|압력솥
+rotary_eggbeater|회전식거품기
+pizza_cutter|피자커터
+butter_churn|버터교반기
+cheese_press|치즈프레스
+bundt_pan|구겔호프틀
+muffin_pan|머핀틀
+ice_cube_tray|얼음틀
+egg_cup|달걀받침
+chopsticks|젓가락
+spoon|숟가락
+fork|포크
+butter_dish|버터접시
+toast_rack|토스트꽂이
+napkin_holder|냅킨꽂이
+dish_rack|식기건조대
+trash_can|쓰레기통
+dustpan|쓰레받기
+broom|빗자루
+mop|대걸레
+carpet_beater|카펫먼지떨이
+washboard|빨래판
+plunger|압축뚫어뻥
+toilet_brush|변기솔
+toilet_paper_holder|휴지걸이
+towel_rack|수건걸이
+soap_dispenser|비누디스펜서
+toothbrush|칫솔
+razor|면도기
+comb|빗
+hairbrush|머리빗
+hand_mirror|손거울
+coat_stand|옷걸이스탠드
+coat_hanger|옷걸이
+shoehorn|구둣주걱
+boot_jack|장화벗기개
+shoe_last|구두골
+mannequin|마네킹
+dress_form|재단용인대
+ironing_board|다림질판
+crib|아기침대
+bunk_bed|이층침대
+hammock|해먹
+bed|침대
+sofa|소파
+table|식탁
+desk|책상
+wardrobe|옷장
+bookshelf|책장
+filing_cabinet|서류캐비닛
+dresser|서랍장
+lectern|연단
+easel|이젤
+drafting_table|제도대
+safe|금고
+cash_register|금전등록기
+banknote_counter|지폐계수기
+vending_machine|자판기
+atm|현금자동입출금기
+ticket_gate|개찰구
+turnstile|회전식출입구
+parking_meter|주차미터기
+bollard|볼라드
+road_sign|도로표지판
+speed_bump|과속방지턱
+manhole_cover|맨홀뚜껑
+drain_grate|배수구덮개
+greenhouse|온실
+gazebo|정자
+barn|헛간
+watermill|수차방앗간
+quonset_hut|반원형격납고
+truss_bridge|트러스교
+cantilever_bridge|캔틸레버교
+aqueduct|수로교
+dam|댐
+lock_gate|갑문
+weir|보
+harbor_breakwater|방파제
+'''
+
+SUBJECTS = {key: ObjectSpec(key, name, '특집', 'decade_objects_'+key,
+    '#83A9B1', 1, 1, 24, 36, name+'의 실제 구조를 조립한 입체 모형')
+    for key,name in (row.split('|') for row in _NAMES.strip().splitlines())}
+
+
+def geometry(spec, color):
+    from calendar_renderer import sphere_mesh, box, lathe, _transformed
+    from fruit_surface import surface_tube
+    k=spec.key; parts=[]
+    palette={'body':tuple(color), 'metal':(.45,.49,.53), 'dark':(.018,.025,.033),
+             'wood':(.26,.105,.035), 'white':(.78,.76,.68), 'red':(.55,.035,.02),
+             'glass':(.18,.39,.43), 'gold':(.58,.35,.07), 'blue':(.025,.10,.37)}
+    def add(mesh, p=(0,0,0), s=(1,1,1), a=0, c='body'):
+        parts.append((_transformed(mesh,p,s,a),palette[c], .72 if c in ('metal','gold') else .06,.26 if c=='glass' else .42))
+    def b(p,s,c='body',a=0): add(box(s,min(s)*.1,3),p,a=a,c=c)
+    def e(p,s,c='body'): add(sphere_mesh(1,24,14),p,s,c=c)
+    def l(profile,p=(0,0,0),c='body',sides=32): add(lathe(profile,sides),p,c=c)
+    def t(points,r=1,c='metal',closed=False): add(surface_tube(points,r,closed,10),c=c)
+    def rod(a,b_,r=1,c='metal'): t([a,b_],r,c)
+    def ring(p,r,minor=1,c='metal',plane='xy'):
+        pts=[]
+        for i in range(32):
+            a=math.tau*i/32; x,y=r*math.cos(a),r*math.sin(a)
+            pts.append(tuple(np.array(p)+np.array((x,y,0) if plane=='xy' else (x,0,y) if plane=='xz' else (0,x,y))))
+        t(pts,minor,c,True)
+    def cyl(p,r,h,c='metal'): l([(0,-h/2),(r,-h/2),(r,h/2),(0,h/2)],p,c)
+    def wheel(x,y,z,r=7):
+        ring((x,y,z),r,1.65,'dark'); ring((x,y,z),r*.67,.6)
+        for i in range(6):
+            a=i*math.tau/6;rod((x,y,z),(x+r*.7*math.cos(a),y+r*.7*math.sin(a),z),.4)
+        e((x,y,z),(1.5,1.5,1.7),'metal')
+    def four_wheels(xs=(-13,13), y=-13,z=10,r=6):
+        for x in xs:
+            for zz in (-z,z): wheel(x,y,zz,r)
+    def tripod(y=0):
+        for a in (0,math.tau/3,math.tau*2/3):rod((0,y,0),(15*math.cos(a),-23,15*math.sin(a)),1)
+    def teeth(p,count=9,step=3,axis='x',c='metal'):
+        for i in range(count):
+            q=list(p);q[0 if axis=='x' else 1]+=i*step;b(q,(1,3,2),c)
+    def dial(p,r=6):
+        e(p,(r,r,1.2),'white');rod(p,(p[0]+r*.5,p[1]+r*.4,p[2]+1.5),.5,'dark')
+    def legs(top=-1, bottom=-22,width=12,depth=8,c='wood'):
+        for x in (-width,width):
+            for z in (-depth,depth):rod((x,top,z),(x,bottom,z),1.5,c)
+    def hull(length=35,width=9):
+        e((0,-5,0),(length/2,6,width),'wood');b((0,-1,0),(length*.8,2,width*1.7),'white')
+    def panel(p,s):
+        b(p,s,'blue')
+        for xx in (-.3,0,.3):b((p[0]+s[0]*xx,p[1],p[2]+s[2]/2+.1),(.35,s[1],.2),'metal')
+    def prism(points,depth,c='body'):
+        # Convex polygon extruded along z with flat face normals.
+        v=[];ix=[];n=len(points)
+        for z,sign in ((-depth/2,-1),(depth/2,1)):
+            start=len(v)
+            for x,y in points:v.append((x,y,z,0,0,sign))
+            for j in range(1,n-1):ix.extend((start,start+j,start+j+1) if sign==1 else (start,start+j+1,start+j))
+        for j in range(n):
+            a=np.array(points[j]);bb=np.array(points[(j+1)%n]);normal=np.array([bb[1]-a[1],a[0]-bb[0],0.]);normal/=np.linalg.norm(normal)
+            start=len(v)
+            for q,z in ((a,-depth/2),(bb,-depth/2),(bb,depth/2),(a,depth/2)):v.append((*q,z,*normal))
+            ix.extend((start,start+1,start+2,start,start+2,start+3))
+        add((np.asarray(v,dtype='f4'),np.asarray(ix,dtype='u4')),c=c)
+
+    if k in ('hammer','claw_hammer','mallet','axe','pickaxe'):
+        b((0,-7,0),(4,32,4),'wood')
+        if k=='hammer':b((0,12,0),(20,7,7),'metal')
+        elif k=='claw_hammer':
+            b((-4,12,0),(13,7,8),'metal')
+            for z in (-2,2):t([(2,12,z),(9,12,z),(13,8,z)],1.5)
+        elif k=='mallet':cyl((0,12,0),7,12,'wood');b((0,12,0),(22,10,10),'wood')
+        elif k=='axe':prism([(-3,16),(10,22),(15,3),(-3,9)],5,'metal')
+        else:t([(-20,6,0),(-10,13,0),(0,15,0),(13,11,0),(20,6,0)],2)
+    elif k=='screwdriver':
+        l([(0,-22),(4,-21),(5,-8),(3,-5),(0,-5)],c='red');cyl((0,5,0),1.3,20);b((0,17,0),(4,5,1),'metal')
+    elif k in ('adjustable_wrench','pipe_wrench'):
+        b((0,-6,0),(4,29,3),'red' if k=='pipe_wrench' else 'metal');b((0,10,0),(10,6,4),'metal')
+        b((-6,16,0),(4,15,4),'metal');b((0,22,0),(14,4,4),'metal');b((6,13,0),(4,8,4),'metal');cyl((2,8,0),2,5)
+        if k=='pipe_wrench':teeth((-5,19,2),5,2);b((3,-16,0),(4,3,4),'metal')
+    elif k in ('pliers','locking_pliers','scissors','nutcracker_tool'):
+        if k=='scissors':
+            for x,sgn in ((-7,-1),(7,1)):
+                ring((x,-14,0),5,1.5,'red');rod((x,-9,0),(-sgn*7,22,0),1.2)
+        else:
+            for sign in (-1,1):
+                t([(sign*8,-22,0),(sign*5,-7,0),(0,2,0),(sign*5,13,0),(sign*3,20,0)],2,'red' if k=='pliers' else 'metal')
+            if k=='locking_pliers':rod((-7,-15,0),(5,-7,0));cyl((7,-21,0),2,5)
+            if k=='nutcracker_tool':ring((0,9,0),6,2)
+        e((0,1,1),(2,2,1),'gold')
+    elif k in ('handsaw','hacksaw'):
+        if k=='handsaw':
+            prism([(-20,-8),(12,-8),(18,1),(-18,8)],2,'metal');ring((17,1,0),7,2,'wood');teeth((-19,-9,0),13,2.5)
+        else:t([(-20,-7,0),(-18,12,0),(14,12,0),(18,-7,0)],2);rod((-20,-7,0),(18,-7,0),.6);b((20,-7,0),(5,16,5),'red')
+    elif k in ('shovel','garden_fork','rake','hoe'):
+        rod((0,-7,0),(0,23,0),1.5,'wood');ring((0,24,0),4,1,'wood')
+        if k=='shovel':prism([(-8,-5),(8,-5),(8,-16),(0,-24),(-8,-16)],2,'metal')
+        elif k=='garden_fork':
+            rod((-8,-10,0),(8,-10,0),2)
+            for x in (-8,-3,3,8):rod((x,-10,0),(x,-24,0),.9)
+        elif k=='rake':
+            rod((-17,-10,0),(17,-10,0),1.4)
+            for x in range(-16,17,4):rod((x,-10,0),(x,-16,2),.7)
+        else:b((0,-12,4),(18,2,13),'metal')
+    elif k=='crowbar':t([(4,25,0),(0,22,0),(0,-17,0),(-6,-23,0),(-10,-23,0)],2)
+    elif k=='spirit_level':
+        b((0,0,0),(43,8,6),'gold')
+        for x in (-14,0,14):e((x,0,3),(4,2.5,1),'glass');e((x+1,0,4),(1,1,1),'white')
+    elif k=='tape_measure':b((0,0,0),(21,23,10),'gold');b((14,-9,0),(18,1,5),'white');b((24,-7,0),(2,5,6),'metal');ring((0,0,6),5,1,'dark')
+    elif k=='vernier_caliper':
+        b((0,0,0),(45,3,3),'metal');b((-18,7,0),(3,16,3),'metal');b((-12,-4,0),(3,9,3),'metal');b((3,3,0),(10,8,5),'metal');b((7,11,0),(3,16,3),'metal');b((6,-5,0),(3,9,3),'metal');teeth((-19,-2,2),15,2.5)
+    elif k=='micrometer':t([(-5,12,0),(-15,12,0),(-20,0,0),(-15,-12,0),(0,-12,0),(9,-5,0)],2.5);rod((-7,12,0),(20,12,0),2);cyl((15,12,0),4,9)
+    elif k=='hand_drill':rod((0,-20,0),(0,18,0),1.5);ring((4,0,0),9,1.5);b((0,23,0),(11,5,7),'wood');rod((12,0,0),(16,0,0),2);b((18,0,0),(5,10,5),'wood')
+    elif k=='power_drill':b((0,8,0),(24,12,9),'red');b((3,-7,0),(7,23,8),'dark',-.2);b((5,-20,0),(15,5,11),'red');rod((-12,8,0),(-27,8,0),1.7);ring((-12,8,0),3,1,plane='yz')
+    elif k=='soldering_iron':b((0,-8,0),(7,22,7),'dark');rod((0,3,0),(0,24,0),1);t([(0,-19,0),(8,-25,0),(17,-22,0)],.7,'dark')
+    elif k=='bench_vise':b((0,-15,0),(26,5,17),'metal');b((0,-5,0),(12,17,10),'metal');b((-11,6,0),(6,13,17),'metal');b((8,6,0),(6,13,17),'metal');rod((-17,-2,0),(22,-2,0),2);rod((22,-10,0),(22,8,0),1)
+    elif k=='c_clamp':t([(9,17,0),(-9,17,0),(-16,10,0),(-16,-12,0),(-8,-17,0),(9,-17,0)],3);rod((9,-25,0),(9,10,0),1.3);rod((3,-24,0),(16,-24,0),1);b((9,10,0),(8,3,8),'metal')
+    elif k=='paint_roller':b((0,-16,0),(5,16,5),'dark');t([(0,-9,0),(0,3,0),(-12,3,0),(-12,15,0),(10,15,0)],1);b((0,15,0),(24,8,8),'white')
+    elif k=='paintbrush':b((0,-11,0),(6,23,4),'wood');b((0,4,0),(12,7,4),'metal');b((0,14,0),(12,14,4),'white');teeth((-5,20,0),6,2,c='wood')
+    elif k=='putty_knife':b((0,-13,0),(6,19,4),'wood');prism([(-2,-4),(2,-4),(10,18),(-10,18)],1,'metal')
+    elif k=='trowel':prism([(-16,-3),(0,19),(16,-3)],2,'metal');rod((0,1,0),(0,1,8),2);b((0,1,11),(17,5,5),'wood')
+    elif k=='staple_gun':prism([(-16,-10),(12,-10),(12,13),(-14,13),(-14,5),(4,5),(4,-2),(-16,-2)],8,'metal');rod((-10,15,0),(13,20,0),2,'dark')
+    elif k=='caulking_gun':b((0,7,0),(34,9,9),'metal');b((11,-6,0),(5,21,5),'red',-.2);rod((-25,7,0),(18,7,0));prism([(-26,5),(-17,10),(-17,4)],4,'white');rod((18,7,0),(23,13,0),1)
+    elif k=='wheelbarrow':
+        e((0,0,0),(16,7,11),'body');wheel(-18,-12,0,7)
+        for z in (-8,8):rod((-17,-8,z),(24,4,z),1.4);rod((5,-4,z),(8,-18,z),1)
+    elif k in ('ladder','stepladder'):
+        for x in (-10,10):rod((x,-25,0),(x,25,0),1.5)
+        for y in range(-22,25,7):rod((-10,y,0),(10,y,0),1.2)
+        if k=='stepladder':
+            for x in (-10,10):rod((x,25,0),(x,-25,-19),1.5)
+            b((0,25,0),(24,3,9),'red');rod((-10,0,0),(-10,-5,-13),1)
+    elif k in ('fire_extinguisher','scuba_tank'):
+        l([(0,-23),(6,-23),(8,-19),(8,13),(5,18),(2,18),(2,22),(0,22)],c='red' if k=='fire_extinguisher' else 'gold')
+        b((0,23,0),(13,3,5),'metal')
+        if k=='fire_extinguisher':t([(4,18,0),(12,16,0),(13,-5,0),(11,-12,0)],1.3,'dark');dial((0,18,5),3)
+        else: b((0,0,8),(11,21,4),'dark');t([(0,22,0),(12,24,0),(17,14,0)],1,'dark')
+    elif k=='watering_can':cyl((0,-5,0),11,22,'body');t([(-8,4,0),(-18,12,0),(-20,-3,0),(-10,-9,0)],1.5,'body');rod((9,-9,0),(22,11,0),2,'body');e((24,13,0),(5,2,5),'metal')
+    elif k=='spray_bottle':l([(0,-22),(9,-22),(10,-4),(5,7),(4,16),(0,16)],c='glass');b((4,18,0),(17,5,6),'red');rod((8,17,0),(5,8,0),1,'red')
+    elif k=='bucket':l([(0,-17),(10,-17),(14,12),(12,12),(9,-15),(0,-15)],c='metal');t([(-14,10,0),(-13,23,0),(0,28,0),(13,23,0),(14,10,0)],1)
+    elif k in ('frying_pan','saucepan','stockpot','wok'):
+        r=14;h={'frying_pan':5,'saucepan':13,'stockpot':21,'wok':9}[k]
+        l([(0,-h/2),(8,-h/2),(r,h/2),(r-1,h/2),(7,-h/2+1),(0,-h/2+1)],c='metal')
+        if k in ('frying_pan','saucepan'):b((24,h/2-2,0),(23,3,5),'dark')
+        else:
+            for sign in (-1,1):t([(sign*13,5,-4),(sign*20,5,-4),(sign*20,5,4),(sign*13,5,4)],1.3,'dark')
+        if k=='stockpot':l([(0,12),(14,12),(10,14),(0,14)],c='metal');e((0,16,0),(3,2,3),'dark')
+    elif k in ('kettle','teapot'):
+        e((0,-5,0),(13,12,11),'metal' if k=='kettle' else 'white');l([(0,6),(8,6),(6,9),(0,9)],c='metal');e((0,10,0),(2,2,2),'dark')
+        t([(10,-7,0),(18,-2,0),(22,10,0)],2.5,'metal')
+        if k=='kettle':t([(-11,1,0),(-11,20,0),(9,20,0),(11,1,0)],1.6,'dark')
+        else:t([(-10,3,0),(-20,7,0),(-22,-8,0),(-11,-12,0)],1.8,'white')
+    elif k=='coffee_pot':l([(0,-20),(10,-20),(12,-6),(8,-4),(11,0),(10,15),(0,19)],c='metal',sides=8);t([(-10,12,0),(-19,13,0),(-19,0,0),(-10,-1,0)],2,'dark');prism([(9,15),(18,10),(9,8)],4,'metal');e((0,21,0),(2,2,2),'dark')
+    elif k=='french_press':cyl((0,-3,0),9,29,'glass');cyl((0,13,0),10,3);rod((0,13,0),(0,23,0));e((0,24,0),(3,2,3),'dark');t([(9,10,0),(17,10,0),(17,-10,0),(9,-10,0)],1.5,'dark');ring((0,-16,0),9,1.5,plane='xz')
+    elif k=='coffee_grinder':b((0,-10,0),(23,21,19),'wood');b((0,-12,10),(16,9,2),'wood');e((0,-12,12),(2,2,2),'metal');l([(0,1),(10,1),(13,10),(12,10),(0,3)],c='metal');rod((0,7,0),(0,16,0));rod((0,16,0),(18,16,0));e((18,19,0),(3,4,3),'wood')
+    elif k=='rolling_pin':cyl((0,0,0),5,30,'wood');cyl((0,-20,0),2,10,'wood');cyl((0,20,0),2,10,'wood')
+    elif k=='whisk':b((0,-17,0),(4,17,4),'dark');
+    elif k=='ladle':rod((0,-10,0),(0,25,0),1.3);e((0,-16,0),(9,5,9),'metal');e((0,-14,0),(7,1,7),'dark')
+    elif k=='slotted_spatula':b((0,-12,0),(4,25,3),'wood');b((0,11,0),(15,17,2),'metal');
+    elif k in ('colander','strainer'):
+        l([(0,-10),(7,-10),(16,5),(15,5),(6,-8),(0,-8)],c='metal')
+        for y,r in ((-5,10),(0,13),(5,16)):
+            for i in range(12):
+                a=i*math.tau/12;e((r*math.cos(a),y,r*math.sin(a)),(.8,.8,.8),'dark')
+        if k=='strainer':b((27,5,0),(24,2,4),'wood')
+        else:
+            for x in (-18,18):ring((x,5,0),4,.8,plane='xz')
+    elif k=='grater':prism([(-12,-19),(12,-19),(8,14),(-8,14)],10,'metal');t([(-7,14,0),(-7,21,0),(7,21,0),(7,14,0)],1.5,'dark');
+    elif k=='corkscrew':rod((-12,17,0),(12,17,0),3,'wood');rod((0,17,0),(0,8,0),1);t([(3*math.cos(i*.4),8-i*.6,3*math.sin(i*.4)) for i in range(48)],.7)
+    elif k=='can_opener':b((0,-13,0),(5,25,4),'dark');b((7,-13,0),(4,25,4),'dark',.2);ring((0,5,0),5,1.7);rod((-6,9,0),(12,9,0),1.2);e((12,9,0),(2,5,2),'dark')
+    elif k=='mortar_pestle':l([(0,-16),(10,-16),(14,1),(13,9),(11,8),(8,-8),(0,-8)],c='white');rod((2,-3,0),(14,23,0),3,'white')
+    elif k=='meat_grinder':b((0,-1,0),(20,16,12),'metal');l([(0,7),(5,7),(5,16),(10,19),(0,19)],c='metal');ring((-12,-1,0),6,1.6,plane='yz');rod((11,-1,0),(18,-1,0),1.5);rod((18,-1,0),(18,-14,0),1.5);b((18,-15,0),(7,4,4),'wood');b((0,-17,0),(4,18,5),'metal')
+    elif k=='toaster':b((0,0,0),(29,21,17),'metal');
+    elif k=='blender':b((0,-17,0),(20,9,18),'white');l([(0,-12),(7,-12),(10,16),(9,16),(6,-10),(0,-10)],c='glass');cyl((0,18,0),10,3,'dark');t([(9,12,0),(17,12,0),(17,-2,0),(8,-2,0)],1.3,'white');e((0,-16,10),(2,2,1),'red')
+    elif k=='stand_mixer':b((0,-20,0),(28,4,21),'white');b((-10,-6,0),(7,27,10),'body');b((0,12,0),(29,11,10),'body');rod((10,7,0),(10,-5,0));l([(0,-17),(8,-17),(13,-4),(12,-4),(7,-15),(0,-15)],(5,0,0),'metal')
+    elif k in ('microwave','refrigerator','washing_machine'):
+        if k=='microwave':b((0,0,0),(39,23,22),'white');b((-5,0,12),(26,17,1),'dark');b((15,0,13),(3,10,2),'metal');e((15,8,12),(2,2,1),'dark')
+        elif k=='refrigerator':b((0,0,0),(24,46,22),'white');b((0,9,12),(23,1,1),'dark');b((8,16,13),(2,9,2),'metal');b((8,-2,13),(2,12,2),'metal')
+        else:b((0,0,0),(32,35,26),'white');ring((0,-4,14),11,2,'metal');e((0,-4,13),(9,9,2),'glass');dial((9,13,14),3);b((-8,13,14),(11,4,1),'dark')
+    elif k=='vacuum_cleaner':e((0,-12,0),(15,8,10),'red');four_wheels((-10,10),-17,8,4);t([(10,-8,0),(19,3,0),(18,22,0),(5,22,0),(-6,0,0)],2,'dark');rod((-6,0,0),(-16,-16,0),1.3);b((-17,-18,0),(17,4,7),'dark')
+    elif k=='electric_iron':prism([(-17,-10),(17,-10),(13,0),(-13,7)],13,'white');b((0,-12,0),(35,2,15),'metal');t([(-10,5,0),(-8,14,0),(9,14,0),(12,1,0)],2.5,'dark')
+    elif k=='sewing_machine':b((0,-18,0),(35,4,19),'white');b((11,-1,0),(9,31,12),'body');b((-1,13,0),(31,9,12),'body');b((-14,6,0),(6,13,8),'body');rod((-14,0,0),(-14,-13,0),.7);cyl((9,21,0),2,8,'red');ring((17,5,0),6,2,plane='yz')
+    elif k=='desk_fan':b((0,-23,0),(22,4,15),'white');rod((0,-21,0),(0,0,0),2,'white');ring((0,7,0),15,1.2);e((0,7,0),(3,3,3),'metal');
+    elif k=='hair_dryer':b((0,8,0),(28,12,12),'red');b((6,-7,0),(7,23,7),'dark',-.3);ring((-14,8,0),5,1.4,plane='yz');t([(10,-18,0),(16,-24,0),(23,-21,0)],.8,'dark')
+    elif k=='telephone':b((0,-8,0),(33,12,23),'dark');ring((0,-1,7),7,1.7,'metal',plane='xz');t([(-15,7,0),(-12,12,0),(12,12,0),(15,7,0)],3,'dark');e((-15,5,0),(6,4,6),'dark');e((15,5,0),(6,4,6),'dark');t([(15,3,0),(22,-2,0),(20,-15,0),(14,-16,0)],1,'dark')
+    elif k=='camera':b((0,0,0),(34,22,15),'dark');b((0,13,0),(12,5,10),'metal');ring((0,0,13),8,2);e((0,0,14),(6,6,2),'glass');b((12,13,0),(6,3,5),'red');b((-11,6,8),(5,4,2),'glass')
+    elif k=='binoculars':
+        for x in (-9,9):e((x,0,0),(7,18,7),'dark');cyl((x,19,0),5,4,'glass');cyl((x,-18,0),7,3,'glass')
+        b((0,0,0),(18,7,5),'dark');cyl((0,4,0),3,6)
+    elif k=='telescope':tripod(-1);rod((-17,10,0),(17,20,0),5,'white');ring((-18,10,0),5,1,plane='yz');rod((-19,10,0),(-23,10,0),2);b((0,2,0),(10,7,10),'metal')
+    elif k=='microscope':b((0,-22,0),(28,4,19),'metal');t([(9,-20,0),(15,-7,0),(13,10,0),(4,17,0)],3,'white');b((-3,-4,0),(22,3,17),'dark');rod((3,15,0),(-5,23,0),3,'dark');rod((1,11,0),(-3,0,0),2);dial((14,0,6),3);e((-3,-14,0),(5,3,5),'white')
+    elif k=='balance_scale':b((0,-22,0),(23,4,15),'wood');rod((0,-20,0),(0,20,0),2,'gold');rod((-19,15,0),(19,15,0),1.5,'gold');
+    elif k=='hourglass':
+        for y in (-22,22):cyl((0,y,0),12,3,'wood')
+        for x in (-9,9):rod((x,-21,-6),(x,21,-6),1,'wood')
+        l([(0,-20),(9,-20),(8,-14),(1,0),(8,14),(9,20),(0,20)],c='glass');l([(0,-19),(8,-19),(0,-7)],c='gold');rod((0,-7,0),(0,2,0),.35,'gold')
+    elif k=='globe':e((0,6,0),(15,15,15),'blue');ring((0,6,0),18,1.2,'gold');rod((0,-12,0),(0,-22,0),2,'gold');cyl((0,-24,0),11,3,'wood');t([(-9,16,11),(-3,12,14),(1,5,14),(6,-2,12)],2,'body')
+    elif k=='abacus':
+        for x in (-20,20):b((x,0,0),(3,32,4),'wood')
+        for y in (-16,16):b((0,y,0),(43,3,4),'wood')
+        for y in (-11,-4,3,10):
+            rod((-19,y,0),(19,y,0),.6)
+            for x in (-14,-9,-4,5,10,15):e((x,y,0),(2,2.5,3),'wood')
+    elif k in ('typewriter','keyboard','printer','monitor','computer_mouse','projector','radio','television','game_controller'):
+        if k=='typewriter':b((0,-9,0),(38,12,27),'dark');b((0,1,-8),(35,9,6),'metal');rod((-22,5,-8),(22,5,-8),2);b((0,11,-10),(27,16,1),'white')
+        elif k=='keyboard':b((0,0,0),(43,4,19),'dark')
+        elif k=='printer':b((0,-3,0),(33,20,25),'white');b((0,8,-3),(25,3,18),'dark');b((0,-6,14),(24,3,3),'dark');b((0,-7,23),(23,1,17),'white');b((0,16,-10),(21,15,1),'white')
+        elif k=='monitor':b((0,7,0),(39,26,5),'dark');b((0,7,3),(35,22,1),'blue');rod((0,-7,0),(0,-20,0),2);b((0,-22,0),(22,3,15),'metal')
+        elif k=='computer_mouse':e((0,0,0),(10,5,17),'white');rod((0,5,0),(0,4,13),.4,'dark');e((0,5,6),(1.4,1,3),'dark');t([(0,0,16),(3,0,25),(13,0,25)],.6,'dark')
+        elif k=='projector':b((0,-8,0),(29,18,19),'dark');ring((0,-7,12),6,2);e((0,-7,14),(4,4,2),'glass');
+        elif k=='radio':b((0,0,0),(35,24,13),'wood');ring((-8,0,7),8,1.6,'dark');b((9,4,7),(12,6,1),'glass');dial((9,-6,8),3);rod((14,12,0),(23,30,0),.6);t([(-10,13,0),(-10,19,0),(10,19,0),(10,13,0)],1,'dark')
+        elif k=='television':b((0,0,0),(38,29,23),'wood');e((-4,0,13),(14,11,2),'glass');dial((15,7,13),2);dial((15,-1,13),2);rod((0,15,0),(-13,29,0),.6);rod((0,15,0),(13,29,0),.6)
+        else:e((0,3,0),(18,7,7),'dark');e((-13,-5,0),(6,13,6),'dark');e((13,-5,0),(6,13,6),'dark');b((-8,5,7),(3,9,1),'metal');b((-8,5,7),(9,3,1),'metal');
+    elif k=='flashlight':cyl((0,-4,0),5,30,'dark');l([(0,11),(5,11),(9,18),(9,22),(0,22)],c='metal');cyl((0,23,0),7,1,'white');b((0,0,5),(3,6,1),'red')
+    elif k in ('table_lamp','street_lamp','traffic_light'):
+        cyl((0,-24,0),10,3,'dark');rod((0,-23,0),(0,18,0),1.6,'metal')
+        if k=='table_lamp':l([(0,10),(13,10),(6,25),(0,25)],c='white')
+        elif k=='street_lamp':t([(0,17,0),(0,25,0),(11,28,0),(17,24,0)],1.5);e((17,22,0),(7,3,5),'white')
+        else:
+            b((0,12,0),(12,30,9),'dark')
+            for y,c in ((22,'red'),(12,'gold'),(2,'body')):e((0,y,5),(4,4,1),c);b((0,y+4,7),(10,1,6),'dark')
+    elif k=='mailbox':b((0,-20,0),(4,18,4),'wood');b((0,0,0),(27,17,17),'blue');e((0,8,0),(13.5,5,8.5),'blue');b((14,0,0),(1,15,16),'dark');rod((0,3,10),(0,18,10));b((4,17,10),(9,5,1),'red')
+    elif k=='postbox':b((0,-2,0),(23,34,19),'red');e((0,16,0),(11.5,5,9.5),'red');b((0,8,10),(15,3,1),'dark');b((0,-10,10),(17,13,1),'metal');legs(-19,-24,8,6,'dark')
+    elif k=='fire_hydrant':cyl((0,-4,0),6,30,'red');e((0,12,0),(7,5,7),'red');rod((-13,1,0),(13,1,0),4,'red');ring((0,-18,0),8,1.5,plane='xz');b((0,18,0),(3,4,3),'metal')
+    elif k in ('park_bench','rocking_chair','office_chair','stool'):
+        width=20 if k=='park_bench' else 11;depth=7
+        b((0,-1,0),(width*2,3,17),'wood' if k!='office_chair' else 'dark')
+        if k!='stool':
+            for y in (8,14,20):b((0,y,-7),(width*2,4,2),'wood' if k!='office_chair' else 'dark')
+            for x in (-width+2,width-2):rod((x,-15,-7),(x,22,-7),1.3)
+        if k=='office_chair':
+            rod((0,-3,0),(0,-17,0),2)
+            for i in range(5):
+                a=i*math.tau/5;x,z=14*math.cos(a),14*math.sin(a);rod((0,-17,0),(x,-20,z));e((x,-22,z),(2,2,2),'dark')
+        else:legs(-2,-19,width-3,6)
+        if k=='rocking_chair':
+            for x in (-10,10):t([(x,-18,-16),(x,-22,-8),(x,-23,0),(x,-22,8),(x,-18,16)],1.4,'wood')
+    elif k in ('wheelchair','shopping_cart','baby_stroller'):
+        if k=='wheelchair':
+            for z in (-11,11):wheel(-3,-11,z,11);wheel(13,-18,z,4);t([(-12,16,z),(-10,16,z),(-10,-6,z),(12,-6,z),(16,-20,z)],1)
+            b((0,-4,0),(22,3,19),'dark');b((-10,5,0),(3,22,19),'dark');b((16,-20,0),(9,2,18),'metal')
+        elif k=='shopping_cart':
+            four_wheels((-13,13),-20,9,3);b((0,-14,0),(29,2,18),'metal')
+            for z in (-10,10):t([(-15,-17,z),(-18,20,z),(-23,22,z)],1);t([(-15,-4,z),(-15,14,z),(17,14,z),(13,-4,z),(-15,-4,z)],.8)
+            rod((-23,22,-10),(-23,22,10),1.5,'red')
+            for x in range(-12,15,4):rod((x,-4,-10),(x,14,-10),.5);rod((x,-4,10),(x,14,10),.5)
+        else:
+            four_wheels((-13,13),-20,9,4);b((0,-8,0),(25,3,19),'blue');b((-10,3,0),(4,25,19),'blue');e((-5,12,0),(12,10,12),'blue')
+            for z in (-10,10):t([(-20,23,z),(-15,20,z),(13,-18,z)],1);rod((-13,-18,z),(12,3,z))
+    elif k in ('suitcase','backpack'):
+        b((0,-1,0),(27,33,13),'wood' if k=='suitcase' else 'blue');t([(-6,16,0),(-6,23,0),(6,23,0),(6,16,0)],1.4,'dark')
+        if k=='suitcase':
+            for x in (-10,10):b((x,0,7),(2,30,1),'gold');e((x,-19,0),(2,2,2),'dark')
+        else:
+            b((0,-5,8),(20,15,4),'body')
+            for x in (-8,8):t([(x,12,-7),(x,12,-13),(x,-12,-13),(x,-12,-7)],1.5,'dark')
+    elif k=='umbrella':
+        l([(0,25),(8,23),(17,16),(22,10),(0,12)],c='blue');rod((0,25,0),(0,-18,0),.9);t([(0,-18,0),(0,-24,0),(5,-25,0),(8,-21,0)],1,'wood')
+        for i in range(8):
+            a=i*math.tau/8;rod((0,24,0),(22*math.cos(a),10,22*math.sin(a)),.4)
+    elif k=='spectacles':
+        for x in (-10,10):ring((x,0,0),8,1,'gold');rod((x*1.8,2,0),(x*1.8,2,-21),.7,'gold')
+        t([(-2,1,0),(0,3,0),(2,1,0)],.8,'gold')
+    elif k=='padlock':b((0,-8,0),(25,23,10),'gold');t([(-9,2,0),(-9,16,0),(-5,22,0),(5,22,0),(9,16,0),(9,2,0)],2.2);e((0,-6,6),(2,2,1),'dark');b((0,-9,6),(2,5,1),'dark')
+    elif k=='key':ring((0,16,0),7,2,'gold');rod((0,9,0),(0,-21,0),2,'gold');b((5,-18,0),(10,4,3),'gold');b((5,-10,0),(10,3,3),'gold')
+    elif k=='door_knob':ring((0,0,0),12,2);rod((0,0,0),(0,0,12),3);e((0,0,16),(7,7,6),'gold')
+    elif k=='door_hinge':
+        for x in (-9,9):b((x,0,0),(16,30,2),'metal')
+        cyl((0,0,0),3,34)
+        for x in (-11,11):
+            for y in (-10,10):e((x,y,1.5),(2,2,.5),'dark')
+    elif k=='zipper':
+        for x in (-4,4):
+            b((x,0,0),(5,45,1),'blue')
+            for y in range(-20,22,4):b((x/2,y,1),(4,2,2),'metal')
+        b((0,8,1),(9,7,4),'metal');ring((0,15,3),4,1,'metal')
+    elif k=='safety_pin':t([(-5,18,0),(-7,-17,0),(-3,-22,0),(3,-22,0),(7,-17,0),(7,18,0),(2,21,0),(-3,18,0)],.9);b((0,20,0),(8,7,3),'metal')

```
