# Full comparison

[Index](README.md) · [Previous](part-048.md) · [Next](part-050.md)

```diff
+ 'sea_angel':('5CA7AC','D27B3D','487CA6'),'sea_butterfly':('BA9B56','5FA7B5','735C9B'),
+ 'blue_dragon':('2B6CA6','A9C8C5','263F81'),'limpet':('8D6F3D','C6B16A','4B6252'),
+ 'razor_clam':('9D6840','D0BA83','4B716A')}
+for _k,_p in _MARINE_LAST_ART.items():COLORS[_k]='#'+_p[0]
+
+def marine_last11(spec,color,base_parts):
+    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _MARINE_LAST_ART[k]));ink=_hex_rgb('#1B3441')
+    if k in ('conch','whelk'):
+        # Preserve the exact parent-authored shell meshes and topology.
+        parts=[]
+        for (vv,ii),t,m,rr in base_parts:
+            tt=np.asarray(t,float)
+            if np.allclose(tt,color,rtol=.04,atol=.015):tt=body
+            elif np.mean(tt)>.65:tt=light
+            elif np.mean(tt)<.28:tt=dark
+            parts.append(((vv.copy(),ii.copy()),tuple(tt),min(m,.18),max(rr,.45)))
+        return _transform(parts,angle=.30 if k=='conch' else -.27)
+    if k=='oyster':
+        s.ell((0,-12,-1),(27,19,4),body,angle=.12);s.ell((0,-11,3),(23,15,2),light,angle=.12)
+        s.ell((0,17,-5),(26,23,4),body,angle=-.10);s.ell((1,18,-1),(22,19,2),light,angle=-.10)
+        for j in range(8):
+            a=-2.6+j*.7;pts=[(math.cos(t)*(24-j*.8),17+math.sin(t)*(21-j*.7),-1+j*.12) for t in np.linspace(0,math.tau,50)];s.rod(pts,.45,dark if j%3==0 else body)
+        s.ell((6,-9,6),(6,5,1),dark)
+        for j in range(13):s.rod([(-17+j*2.5,-20,4),(-10+j*1.4,-11,7),(12,-5,5)],.4,dark)
+        s.rod([(-21,-12,6),(0,-27,5),(23,-12,5)],1.1,_hex_rgb('#B28680'))
+    elif k=='abalone':
+        # Build a perforated dome; omitted quads are real respiratory openings.
+        n=48;verts=[];ix=[];side=n+1
+        for j in range(side):
+            z=(j/n*2-1)*22
+            for i in range(side):
+                x=(i/n*2-1)*30;u=(x/30)**2+(z/22)**2;y=12*math.sqrt(max(.01,1-u));normal=np.array([x/30**2,y/12**2,z/22**2]);normal/=np.linalg.norm(normal)
+                verts.append((x,y,z,*normal))
+        holes=[(-15,-13),(-17,-7),(-18,0),(-17,7),(-15,13)]
+        for j in range(n):
+            for i in range(n):
+                x=((i+.5)/n*2-1)*30;z=((j+.5)/n*2-1)*22
+                if (x/30)**2+(z/22)**2>.96 or any((x-a)**2+(z-b)**2<2.25**2 for a,b in holes):continue
+                a=j*side+i;ix.extend((a,a+side,a+1,a+1,a+side,a+side+1))
+        s.add((np.asarray(verts,dtype='f4'),np.asarray(ix,dtype='u4')),body,rough=.35)
+        C.ring(s,(0,2,0),29,21,1.1,'xz',light)
+        for rr in (10,16,22,27):
+            pts=[]
+            for aa in np.linspace(0,math.tau,70):
+                x=math.cos(aa)*rr;z=math.sin(aa)*rr*.72
+                if any((x-a)**2+(z-b)**2<3**2 for a,b in holes):
+                    if len(pts)>2:s.rod(pts,.45,dark)
+                    pts=[];continue
+                yy=12*math.sqrt(max(.02,1-(x/30)**2-(z/22)**2))+.3;pts.append((x,yy,z))
+            if len(pts)>2:s.rod(pts,.45,dark)
+        s.ell((2,-1,0),(27,3,19),light);s.parts=_b03_tilt(s.parts,.82)
+    elif k=='comb_jelly':
+        s.ell((0,9,0),(17,23,14),body)
+        for j in range(8):
+            aa=j*math.tau/8;pts=[]
+            for t in np.linspace(.12,math.pi-.12,45):pts.append((math.sin(t)*17*math.cos(aa),9+math.cos(t)*23,math.sin(t)*14*math.sin(aa)))
+            s.rod(pts,.6,light if j%2 else dark)
+            for q in range(2,43,2):
+                x,y,z=pts[q];s.ell((x,y,z),(.7,.35,.7),_hex_rgb('#61B5C1') if q%4 else dark)
+        for sign in (-1,1):
+            pts=[(sign*12,-3,0),(sign*26,-20,0),(sign*19,-40,0),(sign*31,-50,0)]
+            s.rod(pts,.55,light)
+            for q in range(12):s.rod([(sign*(16+q*.6),-14-q*2.2,1),(sign*(23+q*.5),-16-q*2.2,2)],.22,dark)
+    elif k=='portuguese_manowar':
+        s.ell((-1,23,0),(30,9,10),body,angle=.10)
+        s.fin([(-28,24,0),(-12,39,0),(7,42,0),(27,29,0),(20,24,0)],2.2,body)
+        s.rod([(-26,26,2),(-11,38,2),(7,40,2),(26,29,2)],.7,light)
+        for j in range(20):
+            x=-24+j*2.5;length=30+j%7*4
+            pts=[(x+math.sin(t*.3+j)*2,17-t,math.cos(t*.2+j)*2) for t in np.linspace(0,length,50)]
+            s.rod(pts,.4 if j%3 else .7,light if j%3 else dark)
+    elif k=='sea_angel':
+        s.ell((0,1,0),(7,21,5),body);s.ell((0,6,4),(3.2,12,1.5),light);s.ell((0,22,0),(6,5,4),body)
+        for sign in (-1,1):
+            s.fin([(sign*4,11,0),(sign*27,25,0),(sign*29,10,0),(sign*16,-2,0),(sign*4,3,0)],.8,body)
+            s.rod([(sign*5,10,1),(sign*16,17,1),(sign*26,15,1)],.45,dark)
+            s.ell((sign*3.5,27,0),(2.5,5,2),light)
+        s.fin([(-4,-14,0),(0,-33,0),(4,-14,0)],.8,dark)
+    elif k=='sea_butterfly':
+        # Shell and two parapodia are anatomically separate, unlike a bare sea angel.
+        s.ell((0,2,0),(10,12,7),body)
+        pts=[((1+t*.65)*math.cos(t),2+(1+t*.65)*math.sin(t),7) for t in np.linspace(0,math.pi*5,120)];s.rod(pts,.7,dark)
+        for sign in (-1,1):
+            s.fin([(sign*5,10,-1),(sign*26,30,-2),(sign*34,13,-2),(sign*23,-7,-1),(sign*8,-2,-1)],1,light)
+            for j in range(7):s.rod([(sign*8,6,0),(sign*(18+j*2),-2+j*4,0)],.30,dark)
+        s.rod([(0,-7,0),(1,-20,0),(-4,-25,0)],1.5,light)
+    elif k=='blue_dragon':
+        _variable_rod(s,[(0,-31,0),(0,-12,0),(0,8,0),(0,24,0)],[.2,2.7,4,3],light)
+        s.ell((0,27,0),(5,6,3),light)
+        for sign in (-1,1):
+            for row,(yy,span) in enumerate(((14,28),(0,21),(-13,14))):
+                s.rod([(sign*2,yy,0),(sign*span*.55,yy-2,0)],1.1,body)
+                for q in range(7):
+                    p=(sign*span*.45,yy-1,0);end=(sign*(span-abs(q-3)*1.8),yy+9-q*3,0)
+                    _variable_rod(s,[p,end],[1.0,.15],body if q%2 else dark)
+        s.rod([(0,26,2),(0,-25,2)],.7,body)
+    elif k=='limpet':
+        s.add(lathe([(0,-4),(28,-4),(29,-1),(22,3),(7,17),(0,19)],40),body)
+        for j in range(45):
+            a=j*math.tau/45;s.rod([(math.cos(a)*28,-1,math.sin(a)*28),(math.cos(a)*20,6,math.sin(a)*20),(3+math.cos(a)*3,17,math.sin(a)*3)],.65,light if j%3 else dark)
+        s.ell((0,-5,0),(27,3,25),dark);C.ring(s,(0,-3,0),29,29,.9,'xz',light);s.parts=_b03_tilt(s.parts,.60)
+    elif k=='razor_clam':
+        for sign in (-1,1):
+            s.add(_transformed(box((9,59,3),.3,3),(sign*8,0,0),angle=-sign*.12),body)
+            s.add(_transformed(box((6,54,1),.15,2),(sign*7,0,2),angle=-sign*.12),light)
+            for j in range(7):s.rod([(sign*5,-25+j*8,3),(sign*12,-24+j*8,3)],.35,dark)
+        s.rod([(0,-24,0),(1,-35,1),(7,-43,1)],3.0,light)
+        for sign in (-1,1):s.rod([(sign*2,22,0),(sign*4,38,0)],1.6,dark);s.ell((sign*4,38,0),(1.1,.6,1.1),ink)
+    return s.parts
+
+
+INVENTORY_REVIEW24={
+ 'conch':'actual PNG review: continuous thick three-dimensional expanding spiral shell, broad hollow pink aperture and flared outer lip; white disc removed',
+ 'whelk':'actual PNG review: continuous tall six-whorled spiral shell with broad hollow aperture and long open siphonal canal; zigzag tube removed',
+ 'muskox':'actual PNG pair review: frontal whole shaggy muskox with broad connected horn boss, curved horn tips and dense layered skirt; yak side pose retained',
+ 'sloth':'actual PNG pair review: upside-down three-toed sloth suspended by all four hooked limbs under a diagonal branch',
+ 'orangutan':'actual PNG pair review: seated broad-shouldered orangutan with large cheek flanges, one arm folded and one hand supporting body',
+ 'gibbon':'actual PNG pair review: one-arm swinging gibbon with extremely long raised arm, diagonal torso and opposite reaching arm',
+ 'raccoon':'actual PNG pair review: crouched whole raccoon with masked side head, hands reaching forward and curled visibly ringed tail',
+ 'badger':'actual PNG pair review: long side head study with wedge-shaped striped muzzle and enlarged digging foreclaw',
+ 'toucan':'actual PNG pair review: short perched side body with enormous three-colour high arched bill and red undertail',
+ 'hornbill':'actual PNG pair review: side head and neck study with prominent hollow casque, strongly decurved bill and wrinkled throat',
+ 'cockatoo':'actual PNG pair review: three-quarter head and shoulder with tall swept yellow crest, hooked bill and one raised gripping foot',
+ 'cricket':'actual PNG pair review: dorsal short-winged dark cricket with large bent femora, long antenna loops and visible rear cerci',
+ 'tarantula':'actual PNG pair review: rearing hairy tarantula with raised front legs, visible cheliceral fangs and robust bent rear legs',
+ 'glass_lizard':'actual PNG pair review: broad side head and upper trunk study with ear opening, visible eyelid and longitudinal stripes',
+ 'slowworm':'actual PNG pair review: compact low concentric coil with small rounded head, smooth bronze scales and short exposed tail',
+ 'halite':'actual PNG pair review: single three-dimensional cubic pink hopper facing forward, deep square growth recess and nested interior terraces',
+ 'chalcopyrite':'actual PNG pair review: one large unequal-edged tetragonal disphenoid twin with green oxidized crevice and small metallic satellites',
+ 'cuprite':'actual PNG pair review: ruby octahedral growth inside a dark open copper-bearing cavity rather than the magnetite matrix layout',
+ 'turkey_tail':'actual PNG pair review: broad overlapping frontal semicircular thin brackets with concentric brown cream blue growth bands',
+ 'chicken_of_woods':'actual PNG pair review: thick bright orange tiered shelves joined into a cascading colony, wide yellow margins and no thin concentric band template',
+ 'split_gill':'actual PNG pair review: one enlarged underside hairy fan with visibly forked radial split lamellae and eccentric attachment',
+ 'micro_trypanosoma':'actual PNG pair review: fusiform flattened cell with central nucleus, continuous undulating membrane and long free flagellum',
+ 'micro_suctorian':'actual PNG pair review: stalked pear-shaped suctorian with two anterior fascicles of capitate feeding tentacles, not a radial sun sphere',
+ 'micro_trichomonas':'actual PNG pair review: pear-shaped cell with anterior nucleus, four anterior flagella, side undulating membrane and posterior axostyle',
+}
+
+def _shell_continuous(s,kind):
+    conch=kind=='conch';turns=3.7 if conch else 5.8;end=math.tau*turns;N=230;M=48
+    exterior=_hex_rgb('#B97A45' if conch else '#A36B3E');inside=_hex_rgb('#D98C8B' if conch else '#C3A16A');lip=_hex_rgb('#ECBAA3' if conch else '#D4B87E');shadow=_hex_rgb('#754D46' if conch else '#62452F')
+    rings=[];basis=[];v=[];ix=[]
+    for j,t in enumerate(np.linspace(0,end,N)):
+        r=.55*math.exp(math.log((19 if conch else 16)/.55)*t/end);a=t-end
+        y=29-(45 if conch else 53)*(r/(19 if conch else 16))**.72
+        center=np.array([r*math.cos(a),y,r*math.sin(a)])
+        dr=r*math.log((19 if conch else 16)/.55)/end;dy=-(45 if conch else 53)*.72*(r/(19 if conch else 16))**.72*dr/r
+        tang=np.array([dr*math.cos(a)-r*math.sin(a),dy,dr*math.sin(a)+r*math.cos(a)]);tang/=np.linalg.norm(tang)
+        u=np.cross(tang,np.array([0.,1.,0.]));u/=np.linalg.norm(u);vv=np.cross(tang,u);vv/=np.linalg.norm(vv)
+        ra=.25+r*(.67 if conch else .71);rb=.25+r*(.85 if conch else .83);flare=max(0,(t/end-.95)/.05)
+        rings.append((center,u,vv,ra,rb,flare));basis.append(tang)
+        for q in range(M):
+            aa=q*math.tau/M;fx=1+(.70 if conch else .06)*flare*max(0,-math.cos(aa));n=u*math.cos(aa)+vv*math.sin(aa);n/=np.linalg.norm(n)
+            p=center+u*(ra*math.cos(aa)*fx)+vv*(rb*math.sin(aa));v.append((*p,*n))
+    for j in range(N-1):
+        for q in range(M):a=j*M+q;b=j*M+(q+1)%M;ix.extend((a,b,b+M,a,b+M,a+M))
+    # Close only the embryonic tip; the large terminal aperture stays open.
+    v.append((*rings[0][0],*list(-basis[0])));cap=len(v)-1
+    for q in range(M):ix.extend((cap,(q+1)%M,q))
+    s.add((np.asarray(v,'f4'),np.asarray(ix,'u4')),exterior,rough=.48)
+    # A real recessed inner shell wall connects to the terminal lip.
+    inner=[];ii=[];start=N-42
+    for center,u,vv,ra,rb,flare in rings[start:]:
+        for q in range(M):
+            aa=q*math.tau/M;fx=1+(.70 if conch else .06)*flare*max(0,-math.cos(aa));n=-(u*math.cos(aa)+vv*math.sin(aa));n/=np.linalg.norm(n)
+            p=center+u*((ra-.8)*math.cos(aa)*fx)+vv*((rb-.8)*math.sin(aa));inner.append((*p,*n))
+    for j in range(41):
+        for q in range(M):a=j*M+q;b=j*M+(q+1)%M;ii.extend((a,b+M,b,a,a+M,b+M))
+    s.add((np.asarray(inner,'f4'),np.asarray(ii,'u4')),inside,rough=.55)
+    c,u,vv,ra,rb,flare=rings[-1];pts=[]
+    for aa in np.linspace(0,math.tau,90):
+        fx=1+(.70 if conch else .06)*max(0,-math.cos(aa));pts.append(tuple(c+u*(ra*math.cos(aa)*fx)+vv*(rb*math.sin(aa))))
+    s.rod(pts,.75,lip)
+    # Delicate axial growth ribs sit on the continuous body surface.
+    for j in range(N//2,N-5,9 if conch else 6):
+        c0,u0,v0,a0,b0,f0=rings[j];pts=[]
+        for aa in np.linspace(-.3,math.pi*1.25,28):pts.append(tuple(c0+u0*(a0+.18)*math.cos(aa)+v0*(b0+.18)*math.sin(aa)))
+        s.rod(pts,.22,lip if conch else shadow)
+    if conch:
+        for j in range(N-65,N-13,9):
+            c0,u0,v0,a0,b0,f0=rings[j];p=c0+v0*b0*.96;s.cone(p,1.7,5.2,exterior,7,angle=.1)
+    else:
+        bottom=c-vv*(rb-.8);endp=bottom+np.array([1,-20,4]);side=u*2.5
+        for sign in (-1,1):s.rod([bottom+sign*side,bottom+np.array([1,-12,2])+sign*side*.7,endp+sign*side*.3],.8,exterior)
+        s.fin([bottom-side,bottom+side,endp+side*.3,endp-side*.3],.35,shadow)
+    s.parts=_transform(s.parts,angle=-.14 if conch else .10)
+    return s
+
+def inventory_review24(spec,color):
+    k=spec.key;s=Sculpture(color);ink=_hex_rgb('#20323B');cream=_hex_rgb('#D8C48A');wood=_hex_rgb('#6E522E')
+    if k in ('conch','whelk'):return _shell_continuous(s,k)
+    if k=='muskox':
+        body=_hex_rgb('#6B503A');fringe=_hex_rgb('#9A7950');horn=_hex_rgb('#B1B5A0')
+        s.ell((0,-5,0),(26,24,17),body);s.ell((0,20,3),(19,15,13),body)
+        for sign in (-1,1):
+            s.rod([(sign*2,31,3),(sign*14,29,4),(sign*25,13,4),(sign*32,20,4)],3.3,horn)
+            s.ell((sign*8,31,4),(7,5,4),horn);_natural_eye(s,sign*9,24,14,1.2,cream)
+            s.ell((sign*17,-28,4),(6,4,6),ink)
+        s.ell((0,12,15),(10,7,5),fringe);s.ell((0,13,20),(5,2,1),ink)
+        for j in range(31):
+            a=j*2.399;x=math.cos(a)*24;z=math.sin(a)*13;s.rod([(x,4,z),(x*.95,-27-j%4,z+2)],1.1,fringe if j%3 else body)
+    elif k in ('sloth','gibbon','orangutan'):
+        if k=='sloth':
+            body=_hex_rgb('#A09265');s.rod([(-32,19,-2),(33,32,-2)],2.5,wood)
+            s.ell((0,1,0),(22,11,10),body,angle=.20);s.ell((23,-1,1),(10,8,7),cream)
+            for sign in (-1,1):s.ell((23+sign*5,1,7),(3,1.7,.5),_hex_rgb('#74613F'));_natural_eye(s,23+sign*5,1,7.7,1,ink)
+            for a,b,c in [((-17,4,3),(-22,15,3),(-21,22,3)),((10,8,3),(20,18,3),(22,29,3)),((-12,-1,-4),(-4,12,-4),(-6,26,-4)),((12,3,-4),(29,16,-4),(28,31,-4))]:
+                s.rod([a,b,c],2.2,body)
+                for j in range(3):s.rod([(c[0]+j-1,c[1]-2,c[2]),(c[0]+j-1,c[1]+3,c[2]-1),(c[0]+j-1,c[1]+1,c[2]-3)],.45,cream)
+        elif k=='gibbon':
+            body=_hex_rgb('#C2A56F');s.rod([(-22,39,-2),(23,39,-2)],2,wood)
+            s.ell((2,-4,0),(9,18,7),body,angle=-.55);s.face((8,8,5),(14,14,0),(4,2,2),cream)
+            s.rod([(5,5,0),(-10,22,0),(-17,39,0)],2,body);s.rod([(10,5,0),(28,-2,1),(35,13,2)],2,body)
+            s.rod([(-4,-16,0),(-16,-30,0),(-7,-38,2)],2,body);s.rod([(6,-16,0),(13,-30,0),(24,-28,2)],2,body)
+        else:
+            body=_hex_rgb('#A75C32');s.ell((0,-6,0),(20,23,13),body);s.ell((1,20,0),(13,12,9),body)
+            for sign in (-1,1):
+                s.ell((1+sign*11,21,4),(7,10,3),_hex_rgb('#7A4933'));_natural_eye(s,1+sign*5,24,8,1.2,ink)
+                s.ell((sign*15,-28,3),(11,5,7),_hex_rgb('#714831'))
+            s.ell((2,15,9),(6,4,3),_hex_rgb('#BD8F68'));s.rod([(-15,5,0),(-29,-12,3),(-29,-30,6)],3.3,body)
+            s.rod([(15,6,0),(27,0,3),(11,-2,12)],3,body)
+            for j in range(30):s.rod([(-18+j%9*4,8-j//9*7,8),(-18+j%9*4,-3-j//9*7,11)],.55,body)
+    elif k in ('raccoon','badger'):
+        if k=='raccoon':
+            body=_hex_rgb('#647D82');light=_hex_rgb('#BFC4A6');s.ell((-6,-5,0),(24,14,12),body);s.ell((20,6,0),(12,10,8),light)
+            for sign in (-1,1):s.ell((20+sign*6,8,7),(4.3,3,1),ink);_natural_eye(s,20+sign*6,8,8,1.1,ink);s.ell((20+sign*8,15,0),(3,4,2),body)
+            s.ell((24,1,9),(6,3,4),light);s.ell((28,2,12),(2,1.3,1),ink)
+            for x in (-16,10):s.rod([(x,-10,2),(x+5,-23,6),(x+17,-22,9)],2,body)
+            pts=[(-27,-4,0),(-38,-18,0),(-25,-31,0),(-7,-26,0)];s.rod(pts,4.5,body)
+            for j in range(10):t=j/9*3;q=min(2,int(t));a=t-q;p=np.array(pts[q])*(1-a)+np.array(pts[q+1])*a;s.ell(p,(4.7,1.4,4.7),ink if j%2 else light)
+        else:
+            body=_hex_rgb('#7D8980');s.ell((-15,-11,-3),(18,23,14),body);s.ell((4,9,0),(22,14,12),cream,angle=-.1)
+            s.ell((23,1,5),(15,5,7),cream);s.ell((35,2,10),(3,2,2),ink)
+            s.rod([(-9,17,11),(8,13,12),(28,3,10)],3.0,ink);_natural_eye(s,10,14,12,1.3,ink)
+            s.rod([(-9,-13,3),(4,-23,11),(18,-20,15)],4,body)
+            for j in range(5):s.rod([(13+j*2,-19,16),(19+j*2,-28,17)],.7,cream)
+    elif k in ('toucan','hornbill','cockatoo'):
+        if k=='toucan':
+            black=_hex_rgb('#28414D');s.rod([(-24,-26,-3),(23,-20,-3)],2,wood);s.ell((-9,-4,0),(12,24,9),black);s.ell((-2,2,7),(8,17,2),_hex_rgb('#DAB64D'));s.ell((5,23,0),(13,11,8),black)
+            s.fin([(9,31,3),(35,30,3),(49,18,3),(41,11,3),(11,16,3)],5,_hex_rgb('#D7A235'))
+            s.fin([(11,16,8),(41,11,8),(46,17,8),(11,20,8)],.6,_hex_rgb('#AD4A38'));s.ell((42,20,7),(5,6,2),ink)
+            _natural_eye(s,8,26,7,1.5,_hex_rgb('#3C99A3'));s.fin([(-16,-21,0),(-22,-39,0),(-7,-38,0)],1.3,black)
+            for x in (-12,-4):_bird_foot(s,(x,-20,0),(x,-26,1),(x+6,-24,2),ink)
+        elif k=='hornbill':
+            body=_hex_rgb('#546D5E');s.ell((-14,-11,-3),(19,24,14),body);s.ell((-1,13,0),(19,16,13),body)
+            s.fin([(7,23,4),(39,20,4),(44,10,4),(35,-9,4),(24,-13,4),(31,6,4),(8,5,4)],4.5,_hex_rgb('#B79442'))
+            s.fin([(2,26,0),(9,41,0),(32,37,0),(36,23,0)],5,_hex_rgb('#C8A33E'))
+            s.rod([(7,29,6),(29,31,6)],.7,_hex_rgb('#6F6435'));_natural_eye(s,1,20,12,1.8,_hex_rgb('#BC603F'))
+            for j in range(6):s.rod([(-10,-13+j*4,11),(7,-14+j*4,13)],.6,cream)
+        else:
+            body=_hex_rgb('#C6C9AA');s.ell((-8,-13,-3),(19,22,12),body);s.ell((3,11,0),(20,18,13),body)
+            for j in range(9):s.rod([(-5+j*1.4,23,-1),(-3+j*2,40+j*.6,-1),(11+j*2,49-j*.6,-1)],1.5,_hex_rgb('#D2B53D'))
+            s.ell((19,8,6),(7,9,5),_hex_rgb('#4E5E60'));s.fin([(16,13,9),(28,9,8),(22,-3,8),(19,7,9)],2,ink);_natural_eye(s,10,18,12,1.6,ink)
+            s.rod([(-15,-21,0),(-27,-9,3),(-13,-1,12)],2.5,_hex_rgb('#8D9A8B'))
+            for j in range(3):s.rod([(-13+j,-1,13),(-5+j,2,16),(-7+j,6,16)],.7,ink)
+    elif k=='cricket':
+        body=_hex_rgb('#5F4434');s.ell((0,-6,0),(8,20,6),body);s.ell((0,18,0),(8,7,6),body)
+        for sign in (-1,1):
+            s.rod([(sign*4,23,0),(sign*18,38,0),(sign*32,31,0),(sign*35,7,0)],.5,ink)
+            s.rod([(sign*6,-5,0),(sign*24,11,1),(sign*28,-14,1),(sign*17,-32,2)],2,body)
+            s.rod([(sign*6,9,1),(sign*17,8,3),(sign*20,-2,4)],.8,body)
+            s.rod([(sign*3,-24,0),(sign*11,-37,0)],.6,cream);_natural_eye(s,sign*5,20,5,1,cream)
+        for sign in (-1,1):s.fin([(sign*1,10,5),(sign*7,5,5),(sign*4,-21,5),(0,-15,5)],.7,_hex_rgb('#8D683A'))
+    elif k=='tarantula':
+        body=_hex_rgb('#754638');s.ell((0,-14,0),(12,16,9),body);s.ell((0,7,0),(10,11,8),_hex_rgb('#3D3440'))
+        for sign in (-1,1):
+            s.rod([(sign*7,12,1),(sign*18,28,4),(sign*14,42,6)],2.3,body)
+            for j in range(3):s.rod([(sign*8,7-j*8,0),(sign*(24+j*3),6-j*9,4),(sign*(30+j),-11-j*8,6)],2.0,body)
+            s.rod([(sign*3,12,7),(sign*3,20,10),(sign*1,18,12)],1.3,_hex_rgb('#B66E3E'))
+        for j in range(80):
+            a=j*2.399;x=math.cos(a)*11;y=-8+math.sin(a)*20;s.rod([(x,y,7),(x+math.cos(a)*2,y+2,10)],.25,cream if j%5==0 else body)
+        for sign in (-1,1):s.ell((sign*3,14,8),(1,1,.5),ink)
+    elif k in ('glass_lizard','slowworm'):
+        body=_hex_rgb('#9C7A42');light=_hex_rgb('#CAB474')
+        if k=='glass_lizard':
+            s.ell((-17,-12,-3),(18,24,13),body,angle=.35);s.ell((0,10,0),(26,13,12),body)
+            s.ell((24,7,4),(15,7,8),light);s.ell((36,8,10),(2,1.5,1),ink);_natural_eye(s,12,17,10,2,ink)
+            s.ell((-10,14,11),(2,3,1),ink)
+            s.rod([(-27,-8,11),(-6,2,12),(29,3,11)],1.3,_hex_rgb('#5C583A'));s.rod([(-24,-2,11),(0,8,12),(31,8,11)],.7,light)
+        else:
+            pts=[((24-j*.7)*math.cos(j*.28),-7+(24-j*.7)*math.sin(j*.28)*.55,0) for j in range(32)]
+            s.rod(pts,3.8,body);p=pts[-1];s.ell((p[0]+3,p[1]+1,0),(6,4,4),body);_natural_eye(s,p[0]+6,p[1]+2,3.5,1,ink)
+            for j in range(3,len(pts)-2,3):q=pts[j];s.ell((q[0],q[1],3.2),(1.2,.7,.4),light)
+    elif k in ('halite','chalcopyrite','cuprite'):
+        if k=='halite':
+            pink=_hex_rgb('#C77E91');light=_hex_rgb('#E0B2A8');dark=_hex_rgb('#9A596D')
+            for j,w in enumerate((43,35,27,19,11)):
+                zz=12-j*4.3;t=3.6
+                for pos,size in (((0,-w/2,zz),(w,t,7)),((0,w/2,zz),(w,t,7)),((-w/2,0,zz),(t,w,7)),((w/2,0,zz),(t,w,7))):s.add(_transformed(box(size,.15,1),pos),pink if j%2 else light)
+            s.add(_transformed(box((10,10,2),.1,1),(0,0,-10)),dark);s.parts=_transform(s.parts,angle=.13,axis='y')
+        elif k=='chalcopyrite':
+            gold=_hex_rgb('#B79A31');green=_hex_rgb('#317669')
+            for pts in ([(-22,-22,-10),(23,-16,12),(-10,24,13),(15,19,-14)],[(-2,-20,-3),(27,0,9),(8,28,-8),(7,3,20)]):s.add(_mineral_hull(pts),gold,metal=.18,rough=.5)
+            s.rod([(-3,-18,15),(6,1,19),(10,18,14)],1.2,green)
+            _crystal(s,(-22,-19,5),6,14,4,_hex_rgb('#D2AD3F'),'tetra',.3)
+        else:
+            rock=_hex_rgb('#344B46');red=_hex_rgb('#AE2F48')
+            for j in range(12):
+                a=j*math.tau/12;s.add(_transformed(box((13,15,10),.8,2),(math.cos(a)*22,math.sin(a)*22,-5),angle=a),rock)
+            _crystal(s,(0,-13,1),16,31,4,red,'bipyramid',.10)
+            for x,y in ((-14,2),(12,-12)):_crystal(s,(x,y,1),6,13,4,_hex_rgb('#D45B59'),'bipyramid')
+    elif k in ('turkey_tail','chicken_of_woods','split_gill'):
+        if k=='turkey_tail':
+            for row,(cx,cy,rr) in enumerate(((-11,-17,23),(12,-3,25),(-10,15,20))):
+                for j in range(7):
+                    radius=rr-j*2.4;tint=(_hex_rgb('#75503A'),_hex_rgb('#C1AF77'),_hex_rgb('#566E77'),_hex_rgb('#9C7650'))[j%4]
+                    pts=[(cx,cy-5,0)]+[(cx+math.cos(a)*radius,cy+math.sin(a)*radius,row*2-j*.15) for a in np.linspace(0,math.pi,35)]
+                    s.fin(pts,.5,tint)
+        elif k=='chicken_of_woods':
+            s.add(_transformed(box((11,61,17),1,3),(-23,0,-6)),wood)
+            for j in range(6):
+                x=-3+j%2*6;y=-24+j*9;rr=27-j*.8
+                s.ell((x,y,0),(rr,4,rr*.60),_hex_rgb('#D57A26'))
+                s.rod([(x+math.cos(a)*rr,y+1,math.sin(a)*rr*.60) for a in np.linspace(-1.8,1.8,45)],1.6,_hex_rgb('#E6B735'))
+            s.parts=_b03_tilt(s.parts,.35)
+        else:
+            s.rod([(-27,-20,-3),(-18,-10,-3)],4,wood)
+            pts=[(-18,-13,0)]+[(math.cos(a)*29,3+math.sin(a)*26,0) for a in np.linspace(-.2,math.pi+.2,60)];s.fin(pts,2,_hex_rgb('#A79570'))
+            for j in range(38):
+                a=-.13+j*(math.pi+.26)/37;p=(-18,-13,3);q=(math.cos(a)*28,3+math.sin(a)*25,3)
+                m=np.array(p)*.55+np.array(q)*.45;s.rod([p,m,q],.55,_hex_rgb('#D5C89B'))
+                if j%2==0:s.rod([m,(q[0]+1.2,q[1],q[2])],.35,_hex_rgb('#655D48'))
+            for j in range(30):
+                a=j*.1;s.rod([(math.cos(a)*28,3+math.sin(a)*25,0),(math.cos(a)*31,3+math.sin(a)*28,-1)],.22,cream)
+    elif k in ('micro_trypanosoma','micro_suctorian','micro_trichomonas'):
+        if k=='micro_trypanosoma':
+            body=_hex_rgb('#CB783D');pts=[(math.sin(j*.25)*9,j*1.6-30,0) for j in range(39)]
+            radii=[.2+4.6*math.sin(j/(len(pts)-1)*math.pi) for j in range(len(pts))];_variable_rod(s,pts,radii,body)
+            s.ell((0,0,4),(3,6,1.2),_hex_rgb('#7153A2'))
+            edge=[]
+            for j,p in enumerate(pts):edge.append((p[0]+math.sin(j*.65)*2+4,p[1],1.5))
+            for j in range(len(pts)-1):s.fin([pts[j],edge[j],edge[j+1],pts[j+1]],.4,_hex_rgb('#6662A5'))
+            s.rod(edge+[(edge[-1][0]+8,edge[-1][1]+12,0)],.45,_hex_rgb('#3B679D'))
+        elif k=='micro_suctorian':
+            body=_hex_rgb('#7652AE');s.rod([(0,-32,0),(0,-9,0)],1.5,_hex_rgb('#3B92A5'));s.ell((0,-32,0),(7,2,4),_hex_rgb('#3B92A5'))
+            s.add(lathe([(0,-10),(7,-4),(10,9),(7,19),(0,22)],28),body);s.ell((1,6,7),(3,5,1.4),_hex_rgb('#B175A9'))
+            for sign in (-1,1):
+                for j in range(10):
+                    p=(sign*6,15,1);q=(sign*(10+j*2),27+j%4*2,math.sin(j)*5);s.rod([p,q],.5,_hex_rgb('#409EB2'));s.ell(q,(1.3,1.3,1.0),_hex_rgb('#D4A94A'))
+        else:
+            body=_hex_rgb('#985BAF');s.add(lathe([(0,-23),(3,-20),(8,-6),(11,11),(7,22),(0,25)],30),body);s.ell((-1,14,8),(4,6,1.3),_hex_rgb('#3A9FA7'))
+            edge=[(10+math.sin(j*.75)*3,22-j*1.7,2) for j in range(24)]
+            for j in range(23):s.fin([(7,22-j*1.7,0),edge[j],edge[j+1],(6,22-(j+1)*1.7,0)],.4,_hex_rgb('#CE9B43'))
+            s.rod(edge,.5,_hex_rgb('#2C7B95'))
+            for j in range(4):s.rod([(-2+j*1.3,23,0),(-10+j*8,37,1),(-16+j*9,42-j*2,2)],.45,_hex_rgb('#D4B24C'))
+            s.rod([(0,-12,2),(1,-35,2)],.7,_hex_rgb('#D4B24C'))
+    return s
--- before/src/notice_format.py
+++ after/src/notice_format.py
@@ -2,13 +2,68 @@
 import re
 from i18n import translate as t, get_language
 
+_REASON_MARKER = re.compile(
+    r'(?:핵심 이유|모델(?:·추론 강도)? 선택 이유|선택 이유|이유|'
+    r'\b(?:assignment reason|selection reason|reason|rationale))\s*[:：]\s*', re.I)
+_ENGLISH_PURPOSE = re.compile(r'\b(?:because|due to|in order to)\b', re.I)
+
+def display_model(value):
+    raw=str(value or t('확인 불가'))
+    match=re.fullmatch(r'gpt-(\d+(?:\.\d+)?)-(sol|astra|terra|luna)',raw,re.I)
+    if match:return 'GPT-'+match.group(1)+'-'+match.group(2).title()
+    return re.sub(r'^gpt-', 'GPT-', raw,flags=re.I)
+
+
+def observed_action(event):
+    """A verified action is a fallback description, never an invented motive."""
+    if event.get('kind')=='activity':
+        return t('기존 작업자에게 작업을 이어 달라고 요청했어요.') if event.get('activity_type')=='resumed' else t('새 작업자에게 작업을 맡겼어요.')
+    if event.get('kind')=='speed':
+        return t('패스트 모드')+': '+friendly_speed(event.get('speed_before'))+' → '+friendly_speed(event.get('speed_after'))
+    before=event.get('before') or {};after=event.get('after') or {}
+    changes=[]
+    if before.get('model')!=after.get('model') and after.get('model'):
+        changes.append(t('모델')+': '+display_model(before.get('model') or t('이전 기록 없음'))+' → '+display_model(after['model']))
+    if before.get('effort')!=after.get('effort') and after.get('effort'):
+        changes.append(t('추론 강도')+': '+friendly_effort(before.get('effort'))+' → '+friendly_effort(after['effort']))
+    return '\n'.join(changes) or t('현재 모델과 생각하는 깊이를 확인했어요.')
+
+def friendly_speed(value):
+    if value in ('fast','priority'):return t('켜짐 (빠른 응답)')
+    if value=='default':return t('꺼짐 (기본)')
+    if value is None:return 'Not observed' if get_language()=='en' else t('이전 기록 없음')
+    return t('확인된 값: ')+str(value)
+
+
+def _task_identifier(event):
+    name=public_text(event.get('task_name'),'',256) if event.get('kind')=='activity' else ''
+    return name if name not in ('확인 불가','확인되지 않음','현재 채팅') else ''
+
+
+def _same_public_text(left,right):
+    return bool(left and right and ' '.join(left.split()).casefold()==' '.join(right.split()).casefold())
+
+
+def task_display(event,limit=360):
+    text=public_text(event.get('task_summary'),'',1000000)
+    if text in ('','확인 불가','확인되지 않음'):
+        name=_task_identifier(event)
+        if name:text=t('작업 이름')+': '+name
+    if text in ('','확인 불가','확인되지 않음'):
+        # The public announcement can describe a task even when the tool's
+        # message is encrypted. Do not decrypt or infer the protected message.
+        text=public_text(event.get('reason'),'',1000000)
+    if text in ('','확인 불가','확인되지 않음'):
+        text=(t('기존 작업을 이어 달라는 요청') if event.get('activity_type')=='resumed' else t('새 작업자에게 작업을 맡기는 요청')) if event.get('kind')=='activity' else t('이 채팅의 모델과 생각하는 깊이 설정 확인')
+    return text if len(text)<=limit else text[:limit-1].rstrip()+'…'
+
 
 def notice_model_label(value):
     """확인된 모델 계열의 이모지만 붙이고 정확한 모델 ID를 보존합니다."""
     raw = str(value or t('확인 불가'))
-    family = re.fullmatch(r'gpt-\d+(?:\.\d+)?-(sol|astra|terra|luna)', raw)
-    emoji = {'sol': '☀️', 'astra': '✨', 'terra': '🌍', 'luna': '🌙'}.get(family.group(1) if family else '', '🤖')
-    return emoji + ' ' + raw
+    family = re.fullmatch(r'gpt-\d+(?:\.\d+)?-(sol|astra|terra|luna)', raw, re.I)
+    emoji = {'sol': '☀️', 'astra': '✨', 'terra': '🌍', 'luna': '🌙'}.get(family.group(1).lower() if family else '', '🤖')
+    return emoji + ' ' + display_model(raw)
 
 
 def notice_previous_model(value):
@@ -23,7 +78,7 @@
     raw = public_text(event.get('reason'), '', 1000000)
     missing = raw in ('', '확인 불가', '확인되지 않음')
     text = '' if missing else raw
-    marked = re.search(r'(?:핵심 이유|모델(?:·추론 강도)? 선택 이유|선택 이유|이유)\s*[:：]\s*', text)
+    marked = _REASON_MARKER.search(text)
     if marked:
         text = text[marked.end():]
     # 실행 식별자와 운영 메타 행은 선택 이유로 해석하지 않습니다.
@@ -34,8 +89,12 @@
     observed_problem = [sentence for sentence in sentences if re.search(r'실패했|실패하였|오류가|겹쳐|잘렸', sentence)]
     if observed_problem:
         sentences = [sentence for sentence in sentences if sentence in observed_problem or not re.search(r'(?:\d+개|\d+건).*(?:직접 실행|회귀|검증|확인)', sentence)]
-    important = [sentence for sentence in sentences if re.search(r'이유|때문|위해|겹쳐|실패했|실패하였|오류가', sentence)]
-    sentences = important + [sentence for sentence in sentences if sentence not in important]
+    important = [sentence for sentence in sentences if re.search(r'이유|때문|위해|겹쳐|실패했|실패하였|오류가', sentence)
+                 or _ENGLISH_PURPOSE.search(sentence)]
+    # The explicitly labelled purpose is stronger evidence than a later sentence
+    # which merely mentions the word "reason" (for example a formatting request).
+    labelled = sentences[:1] if marked else []
+    sentences = labelled + [sentence for sentence in important if sentence not in labelled] + [sentence for sentence in sentences if sentence not in important and sentence not in labelled]
     selected = []
     for sentence in sentences:
         sentence = sentence.strip()
@@ -49,19 +108,25 @@
             sentence = re.sub(original, plain, sentence)
         if len(' '.join(selected + [sentence])) <= limit:
             selected.append(sentence)
+        elif not selected:
+            excerpt=sentence[:max(1,limit-1)]
+            if ' ' in excerpt:excerpt=excerpt.rsplit(' ',1)[0]
+            selected.append(excerpt.rstrip()+'…')
         if len(selected) == max_sentences:
             break
     result = ' '.join(selected)
     if not result:
-        result = (t('이유가 기록되지 않았습니다.') if missing else t('설명이 길어 원문에서 전체 내용을 확인해 주세요.') if any(len(x.strip()) > limit for x in sentences) else t('공개된 선택 이유를 확인할 수 없습니다.'))
+        result = (observed_action(event) if missing else t('설명이 길어 원문에서 전체 내용을 확인해 주세요.') if any(len(x.strip()) > limit for x in sentences) else observed_action(event))
     if event.get('kind') == 'activity':
-        task = public_text(event.get('task_summary'), '', 1000000)
-        if task in ('', '확인 불가', '확인되지 않음'):
-            task = t('작업 설명이 비공개로 저장되어 읽을 수 없습니다.') if event.get('task_source') == '비공개 저장' else t('작업 설명이 기록되지 않았습니다.')
-        if task:
+        explicit_task=public_text(event.get('task_summary'),'',1000000)
+        identifier=_task_identifier(event)
+        task = task_display(event,100)
+        if task and (explicit_task or identifier) and not _same_public_text(explicit_task,raw):
             short_task = next((x.strip() for x in re.split(r'(?<=[.!?。])\s+|\n+', task) if x.strip() and len(x.strip()) <= 100), '')
-            if short_task:
-                result += '\n\n' + t('맡긴 일: ') + short_task
+            if not short_task:short_task=task[:99].rstrip()+'…' if len(task)>100 else task
+            if short_task and not _same_public_text(short_task,result):
+                label = '' if short_task.startswith(t('작업 이름') + ': ') else t('맡긴 일: ')
+                result += '\n\n' + label + short_task
     return result
 
 
@@ -69,7 +134,7 @@
     """공개로 판정된 전체 문장만 툴팁에 보존하고 보호된 본문은 제외합니다."""
     parts = [public_reason_original(event)]
     task = public_text(event.get('task_summary'), '', 1000000)
-    if event.get('kind') == 'activity' and task:
+    if event.get('kind') == 'activity' and task and not _same_public_text(task,parts[0]):
         parts.append(t('맡긴 일: ') + task)
     return '\n\n'.join(parts)
 
@@ -80,8 +145,10 @@
     # 기존 풀이와 정확한 원문 값 뒤에 강도별 이모지만 덧붙입니다.
     icons = {'none': '⚪', 'minimal': '💧', 'low': '🌱', 'medium': '⚖️',
              'high': '🔥', 'xhigh': '🚀', 'ultra': '⚡'}
-    return (t(labels.get(value, str(value or '미확인'))) + (f' ({value})' if value in labels else '')
-            + ' ' + icons.get(value, '❔'))
+    label=t(labels.get(value,str(value or '미확인')))
+    code=('XHigh' if value=='xhigh' else value.title()) if value in labels else ''
+    suffix=f' ({code})' if code and label.casefold()!=code.casefold() else ''
+    return label+suffix+' '+icons.get(value,'❔')
 
 
 def previous_field(value, key):
@@ -91,7 +158,7 @@
     raw = value.get(key) if isinstance(value, dict) else None
     if not isinstance(raw, str) or not raw:
         return t('확인 불가') + (' ❔' if key == 'effort' else '')
-    return friendly_effort(raw) if key == 'effort' else raw
+    return friendly_effort(raw) if key == 'effort' else display_model(raw)
 
 
 def short_reason(event, limit=180):
@@ -124,6 +191,15 @@
     if not isinstance(value, str) or not value.strip():
         return t(fallback)
     text = value.strip()
+    if text in {'확인 불가','확인되지 않음','이유가 기록되지 않았습니다.',
+                '공개된 설명이 기록되지 않았습니다.','작업 설명이 기록되지 않았습니다.',
+                '공개된 작업 설명이 기록되지 않았습니다.','모델·추론 강도 선택 이유는 공개되지 않았습니다.',
+                '작업 설명이 비공개로 저장되어 읽을 수 없습니다.',
+                'No reason was recorded.','No public explanation recorded.',
+                'No task description was recorded.','No public task description recorded.',
+                'No public model / reasoning selection rationale.',
+                'The task description is stored privately and cannot be read.'}:
+        return t(fallback)
     if (re.search(r'gAAAA[A-Za-z0-9_=-]{40,}|[A-Za-z0-9_+/=-]{160,}', text)
             or re.search(r'encrypted_content\s*[:=]|BEGIN ENCRYPTED|<analysis>|<private>', text, re.I)):
         return t(fallback)
@@ -133,11 +209,14 @@
 
 def public_reason_original(event):
     value = event.get('reason')
-    return str(value) if public_text(value, '', 1) else t('공개된 설명이 기록되지 않았습니다.')
+    return str(value) if public_text(value, '', 1) else observed_action(event)+'\n'+t('확인된 동작에 대한 설명입니다. 모델을 선택한 사람의 의도를 추측하지 않습니다.')
 
 
 def notice_reason_caption(event):
     """공개 선택 이유와 단순 작업 설명을 같은 의미로 표시하지 않습니다."""
+    if event.get('kind')=='speed':return t('변경 내용: ')
     raw = public_text(event.get('reason'), '', 1000000)
-    explained = re.search(r'이유|때문|위해|겹쳐|확인해|발견해', raw)
-    return t('이유: ') if explained or raw in ('', '확인 불가', '확인되지 않음') else t('작업 설명: ')
+    explained = (re.search(r'이유|때문|위해|겹쳐|확인해|발견해', raw)
+                 or _REASON_MARKER.search(raw) or _ENGLISH_PURPOSE.search(raw))
+    if raw in ('','확인 불가','확인되지 않음'):return t('변경 내용: ')
+    return t('이유: ') if explained else t('작업 설명: ')
--- before/src/notifier.py
+++ after/src/notifier.py
@@ -1,832 +1,948 @@
-"""현재 사용자 로컬 JSONL을 읽는 모델 변경 감시기. 외부 통신은 하지 않습니다."""
-import argparse
-import base64
-import ctypes
-import hashlib
-import json
-import os
-import re
-import subprocess
-import sys
-import time
-import uuid
-from datetime import datetime, timezone
-from pathlib import Path
-from core import read_jsonl_tail
-from activity import ActivityTracker, safe_public_text, explicit_lifecycle
-
-ROOT = Path(__file__).resolve().parents[1]
-APP_ID = 'Yunseok.Codex.ModelChangeNotifier'
-READ_BYTES = 512 * 1024
-MAX_RECORD = 2 * 1024 * 1024
-MAX_FILES = 4096
-LOG_BYTES = 2 * 1024 * 1024
-POLL_READ_BYTES = 8 * 1024 * 1024
-MAX_PENDING = 256
-POLL_INTERVAL_SECONDS = 0.2
-
-
-def stamp():
-    return datetime.now(timezone.utc).isoformat()
-
-
-def atomic_json(path, value):
-    """같은 폴더의 독립 임시 파일로 교체하며 Windows의 짧은 공유 경합만 재시도합니다."""
-    path = Path(path)
-    path.parent.mkdir(parents=True, exist_ok=True)
-    temp = path.with_name('.' + path.name + '.' + uuid.uuid4().hex + '.tmp')
-    failure = None
-    try:
-        with temp.open('x', encoding='utf-8') as handle:
-            handle.write(json.dumps(value, ensure_ascii=False))
-        delays = (0.02, 0.04, 0.08, 0.12)
-        for attempt in range(len(delays) + 1):
-            try:
-                os.replace(temp, path)
-                break
-            except OSError as error:
-                if getattr(error, 'winerror', None) not in (5, 32, 33) or attempt == len(delays):
-                    raise
-                time.sleep(delays[attempt])
-    except Exception as error:
-        failure = error
-        raise
-    finally:
-        try:
-            temp.unlink(missing_ok=True)
-        except OSError as cleanup_error:
-            if failure is None:
-                raise
-            failure.add_note('임시 파일 정리도 실패했습니다: ' + str(cleanup_error))
-
-
-def source_datetime(value):
-    """시간대가 있는 유효한 원본 시각만 비교하며 없는 시각은 추정하지 않습니다."""
-    if not isinstance(value, str):
-        return None
-    try:
-        parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
-        return parsed.astimezone(timezone.utc) if parsed.tzinfo is not None else None
-    except (ValueError, OverflowError):
-        return None
-
-
-def append_log(path, value):
-    path.parent.mkdir(parents=True, exist_ok=True)
-    if path.exists() and path.stat().st_size >= LOG_BYTES:
-        os.replace(path, path.with_suffix('.previous.jsonl'))
-    with path.open('a', encoding='utf-8', newline='\n') as handle:
-        handle.write(json.dumps(value, ensure_ascii=False) + '\n')
-
-
-class Watcher:
-    def __init__(self, sessions, work, sender):
-        self.sessions, self.work, self.sender = Path(sessions), Path(work), sender
-        self.work.mkdir(parents=True, exist_ok=True)
-        self.state_path = self.work / 'state.json'
-        self.state = {'schema_version': 3, 'initialized': False, 'files': {}, 'models': {}, 'settings': {},
-                      'declarations': {}, 'pending': [], 'reasons': {}, 'seen': []}
-        if self.state_path.exists():
-            if self.state_path.stat().st_size > 16 * 1024 * 1024:
-                raise ValueError('상태 파일이 16 MiB 상한을 초과했습니다. 원본 보존 후 점검이 필요합니다.')
-            original = self.state_path.read_bytes()
-            self.state = json.loads(original.decode('utf-8'))
-            if self.state.get('schema_version') not in (2, 3):
-                raise ValueError('구형 상태는 요청과 관측이 혼합되어 있습니다. 원본 보존 후 명시적 재기준선이 필요합니다.')
-            if not isinstance(self.state.get('files'), dict) or not isinstance(self.state.get('models'), dict):
-                raise ValueError('상태 파일 구조 오류입니다. 자동 초기화하지 않습니다.')
-            if not isinstance(self.state.get('declarations'), dict):
-                raise ValueError('명시 배정 상태 구조 오류입니다. 자동 초기화하지 않습니다.')
-            if self.state['schema_version'] == 2:
-                # 이미 소비한 위치를 고정해 재생합니다. 그 뒤 추가된 선택은 새 알림입니다.
-                digest = hashlib.sha256(original).hexdigest()
-                backup = self.work / ('state.before-settings-v3-' + digest + '.json')
-                if backup.exists():
-                    if backup.read_bytes() != original:
-                        raise ValueError('이전 상태 백업이 원본과 다릅니다. 자동 덮어쓰기하지 않습니다.')
-                else:
-                    with backup.open('xb') as handle:
-                        handle.write(original)
-                for info in self.state['files'].values():
-                    offset, end = info['offset'], info.get('baseline_end', 0)
-                    if any(isinstance(v, bool) or not isinstance(v, int) or v < 0 for v in (offset, end)):
-                        raise ValueError('이전 상태의 파일 위치가 올바르지 않습니다. 자동 초기화하지 않습니다.')
-                    info.update(offset=0, baseline_end=max(offset, end), legacy_offset=offset,
-                                sid=None, skipping=False)
-                self.state.update(schema_version=3, settings={})
-            if not isinstance(self.state.get('settings'), dict):
-                raise ValueError('채팅 선택 설정 상태 구조 오류입니다. 자동 초기화하지 않습니다.')
-            if 'activity' not in self.state:
-                digest = hashlib.sha256(original).hexdigest()
-                backup = self.work / ('state.before-activity-v1-' + digest + '.json')
-                if backup.exists():
-                    if backup.read_bytes() != original:
-                        raise ValueError('활동 이행 백업이 원본과 다릅니다. 자동 덮어쓰기하지 않습니다.')
-                else:
-                    with backup.open('xb') as handle:
-                        handle.write(original)
-                # 소비한 구간의 활동만 재생합니다. 기존 모델·선택·이력·대기는 바꾸지 않습니다.
-                for info in self.state['files'].values():
-                    end = info['offset']
-                    if isinstance(end, bool) or not isinstance(end, int) or end < 0:
-                        raise ValueError('활동 기준선의 파일 위치가 올바르지 않습니다.')
-                    if end:
-                        info.update(activity_replay_offset=0, activity_replay_end=end,
-                                    activity_replay_info={'expected_sid': info.get('sid') or info.get('expected_sid')})
-        self.state.setdefault('reasons', {})
-        self.state.setdefault('seen', [])
-        self.seen = set(self.state['seen'])
-        self.reason_reads = {}
-        self.state.setdefault('reason_read_problems', [])
-        if (not isinstance(self.state['reason_read_problems'], list)
-                or any(not isinstance(value, str) for value in self.state['reason_read_problems'])):
-            raise ValueError('이유 조회 진단 상태가 올바르지 않습니다. 원본을 초기화하지 않습니다.')
-        self.reason_budget = POLL_READ_BYTES
-        self.diagnostic_failures = []
-        self.activity = ActivityTracker(self.state)
-        self.lifecycle_queue = []
-        self.state.setdefault('lifecycle_seen', [])
-        if (not isinstance(self.state['lifecycle_seen'], list)
-                or any(not isinstance(value, str) for value in self.state['lifecycle_seen'])):
-            raise ValueError('생명주기 관측 상태 오류입니다. 원본을 초기화하지 않습니다.')
-        self.lifecycle_seen = set(self.state['lifecycle_seen'])
-
-    def drain_lifecycle(self):
-        """기존 sender 알림과 별도로 모은 명시 상태를 한 번만 소비합니다."""
-        rows, self.lifecycle_queue = self.lifecycle_queue, []
-        return rows
-
-    def diagnostic(self, error, **details):
-        value = {'time': stamp(), 'error': str(error)[:2000], **details}
-        try:
-            append_log(self.work / 'diagnostics.jsonl', value)
-        except Exception as diagnostic_error:
-            # 오류 기록 실패가 본래 오류를 바꾸거나 감시기를 종료시키지 않도록 쌍으로 전달합니다.
-            failure = {**value, 'diagnostic_error': str(diagnostic_error)[:2000]}
-            self.diagnostic_failures = (self.diagnostic_failures + [failure])[-5:]
-            return failure
-        return None
-
-    def event(self, sid, after, reason='확인 불가', evidence='로컬 turn_context 관측', **extra):
-        before = self.state['models'].get(sid)
-        declared = self.state['declarations'].get(sid)
-        if extra.get('kind') == 'settings':
-            # 선택의 이전값과 실행 관측의 이전값은 다를 수 있습니다.
-            before = extra.pop('settings_before')
-            if self.activity.observe(sid, after, before, **extra):
-                self.state['models'][sid] = after
-                return
-            if before == after:
-                return
-            self.state['models'][sid] = after
-            event = {'id': uuid.uuid4().hex, 'time': stamp(), 'target': sid,
-                'before': before, 'after': after, 'reason': reason[:12000], 'evidence': evidence, **extra}
-            self.state['pending'].append(event)
-            self.activity.note_first_observation(event)
-            return
-        if 'declared_before' in extra:
-            # 요청은 관측 기준선을 변경하지 않습니다. 동시에 대기하는 정확한 전후만 연결합니다.
-            pending = next((e for e in reversed(self.state['pending']) if e['target'] == sid
-                            and e['after'] == after and e['before'] == extra['declared_before']
-                            and e.get('kind') == 'observed'), None)
-            if pending is not None:
-                pending['runtime_evidence'] = pending['evidence']
-                pending['declared_before'] = extra['declared_before']
-                pending['declared_after'] = after
-                pending['declared_reason'] = reason[:12000]
-                pending['reason'] = reason[:12000]
-                pending['evidence'] = '로컬 관측 전후와 일치하는 명시 배정 이유; 실제 원인 인증 아님'
-                return
-            if before == after or (declared and declared['after'] == after):
-                return
-            event = {'id': uuid.uuid4().hex, 'time': stamp(), 'target': sid,
-                     'before': extra['declared_before'], 'after': after, 'reason': reason[:12000],
-                     'evidence': evidence, 'kind': 'declared', **extra}
-            self.state['declarations'][sid] = {**event, 'observed_before': before}
-            self.state['pending'].append(event)
-            return
-        if self.activity.observe(sid, after, before, **extra):
-            self.state['models'][sid] = after
-            return
-        if before == after:
-            return
-        self.state['models'][sid] = after
-        event = {'id': uuid.uuid4().hex, 'time': stamp(), 'target': sid, 'before': before,
-                 'after': after, 'reason': reason[:12000], 'evidence': evidence, 'kind': 'observed', **extra}
-        if declared:
-            # 다음 실제 변경에서 요청을 소비합니다. 다른 변화 뒤 오래된 요청 이유를 재사용하지 않습니다.
-            del self.state['declarations'][sid]
-            if declared['after'] == after and declared['before'] == before and declared['observed_before'] == before:
-                event['declaration_id'] = declared['id']
-                event['declared_reason'] = declared['reason']
-                append_log(self.work / 'observations.jsonl', event)
-                return
-        self.state['pending'].append(event)
-        self.activity.note_first_observation(event)
-
-    def duplicate_record(self, identity, baseline):
-        """원본 시각이 있는 복제 기록만 제외하며 기준선 재생의 순서는 복원합니다."""
-        fingerprint = hashlib.sha256(json.dumps(identity, sort_keys=True).encode('utf-8')).hexdigest()
-        duplicate = fingerprint in self.seen
-        if not duplicate:
-            self.seen.add(fingerprint)
-            self.state['seen'].append(fingerprint)
-            if len(self.state['seen']) > 8192:
-                self.seen.discard(self.state['seen'].pop(0))
-        return duplicate and not baseline
-
-    def settings_record(self, record, payload, info, baseline):
-        """자기 채팅의 native 설정 필드만 관측하며 변경 주체와 실행 모델은 추정하지 않습니다."""
-        values = payload.get('thread_settings')
-        if not isinstance(values, dict):
-            return
-        mode = values.get('collaboration_mode')
-        nested = mode.get('settings') if isinstance(mode, dict) else None
-        # 설치 앱의 선택기와 같이 활성 협업 모드의 모델 설정을 우선합니다.
-        selection_source = 'thread_settings'
-        if isinstance(nested, dict) and nested.get('model') is not None:
-            values = nested
-            selection_source = 'thread_settings.collaboration_mode.settings'
-        model, effort = values.get('model'), values.get('reasoning_effort')
-        if not isinstance(model, str) or not model.strip() or len(model) > 256:
-            return
-        if effort is not None and (not isinstance(effort, str) or not effort.strip() or len(effort) > 64):
-            return
-        sid = info['sid']
-        after = {'model': model, 'effort': effort if effort is not None else '확인 불가'}
-        if record.get('timestamp') and self.duplicate_record(
-                ['settings', sid, record['timestamp'], after], baseline):
-            return
-        self.activity.configuration(sid, after, info, record.get('timestamp'))
-        before = self.state['settings'].get(sid, self.state['models'].get(sid))
-        self.state['settings'][sid] = after
-        if baseline:
-            if before != after:
-                self.state['models'][sid] = after
-            return
-        evidence = '로컬 thread_settings_applied의 채팅 선택 설정 관측; 실행 모델 인증·변경 주체·이유 확인 불가'
-        self.event(sid, after, evidence=evidence, kind='settings', settings_before=before,
-                   configuration_evidence=evidence, selection_source=selection_source,
-                   role=info.get('role', '확인 불가'), parent=info.get('parent'),
-                   agent_path=info.get('agent_path'), source_time=record.get('timestamp'))
-
-    def record(self, record, info, baseline, activity_only=False):
-        kind, payload = record.get('type'), record.get('payload')
-        if not isinstance(payload, dict):
-            return
-        if kind == 'session_meta':
-            sid = payload.get('id')
-            if not info.get('sid'):
-                if not isinstance(sid, str):
-                    return
-                if info.get('expected_sid') and sid != info['expected_sid']:
-                    return
-                info['sid'] = sid
-                source = payload.get('source', {})
-                source = source if isinstance(source, dict) else {}
-                sub = source.get('subagent', {})
-                sub = sub if isinstance(sub, dict) else {}
-                spawn = sub.get('thread_spawn', {})
-                spawn = spawn if isinstance(spawn, dict) else {}
-                info['child'] = bool(spawn or payload.get('parent_thread_id'))
-                info['role'] = spawn.get('agent_role', payload.get('agent_role', 'main'))
-                info['parent'] = spawn.get('parent_thread_id', payload.get('parent_thread_id'))
-                info['agent_path'] = spawn.get('agent_path', payload.get('agent_path'))
-                info['owner_active'] = True
-                info['turns'] = []
-                self.activity.note_meta(sid, info)
-            elif sid != info['sid']:
-                # 자식의 첫 메타를 보존하고 그 뒤의 부모 복제 기록을 제외합니다.
-                info['owner_active'] = False
-            return
-        sid = info.get('sid')
-        if not sid:
-            return
-        if not baseline and not activity_only:
-            lifecycle = explicit_lifecycle(record, info)
-            if lifecycle is not None and lifecycle['id'] not in self.lifecycle_seen:
-                lifecycle['time'] = stamp()
-                self.lifecycle_queue.append(lifecycle)
-                del self.lifecycle_queue[:-512]
-                seen = self.state['lifecycle_seen']
-                seen.append(lifecycle['id'])
-                del seen[:-512]
-                self.lifecycle_seen = set(seen)
-        if kind == 'response_item' and info.get('owner_active'):
-            self.activity.response(payload, info)
-            if not activity_only:
-                self.public_reason(payload, info)
-        if kind == 'event_msg':
-            event_kind = payload.get('type')
-            if event_kind == 'thread_settings_applied':
-                info['owner_active'] = payload.get('thread_id') == sid
-                if info['owner_active'] and not activity_only:
-                    self.settings_record(record, payload, info, baseline)
-            if event_kind == 'item_completed':
-                result = self.activity.complete(record, info, baseline)
-                if result == 'unmatched' and not baseline and info.get('activity_replay_end'):
-                    if not self.activity.defer(record, info):
-                        self.diagnostic('활동 기준선 지연 대기 32개 상한: 원본 위치를 보존하고 다음 주기에 재시도합니다.')
-                        return False
-            if event_kind == 'token_usage_record' and payload.get('thread_id') == sid:
-                turn = payload.get('turn_id')
-                if turn and turn not in info['turns']:
-                    info['turns'] = (info['turns'] + [turn])[-128:]
-            if event_kind == 'task_started' and info.get('owner_active'):
-                turn = payload.get('turn_id')
-                if turn and turn not in info['turns']:
-                    info['turns'] = (info['turns'] + [turn])[-128:]
-            return
-        if activity_only:
-            return
-        # 비공개 reasoning과 임의의 메시지 본문은 수집하지 않습니다.
-        if kind != 'turn_context' or not isinstance(payload.get('model'), str):
-            return
-        if info.get('child') and payload.get('turn_id') not in info.get('turns', []):
-            return
-        after = {'model': payload['model'][:256], 'effort': str(payload.get('effort') or '확인 불가')[:64]}
-        if record.get('timestamp') and self.duplicate_record(
-                [sid, record['timestamp'], payload.get('turn_id'), after], baseline):
-            return
-        self.activity.configuration(sid, after, info, record.get('timestamp'))
-        if baseline:
-            self.state['models'][sid] = after
-        else:
-            self.event(sid, after, role=info.get('role', '확인 불가'), turn_id=payload.get('turn_id'),
-                       parent=info.get('parent'), agent_path=info.get('agent_path'),
-                       source_time=record.get('timestamp'))
-
-    def public_reason(self, payload, info):
-        kind = payload.get('type')
-        if kind == 'message' and payload.get('role') == 'assistant' and payload.get('phase') == 'commentary':
-            parts = [p.get('text', '') for p in payload.get('content', []) if isinstance(p, dict) and p.get('type') in ('output_text', 'text')]
-            info['commentary'] = safe_public_text('\n'.join(parts))
-            return
-        if kind == 'function_call':
-            # 다른 도구 호출이 사이에 있으면 '바로 직전 공개 설명'으로 연결하지 않습니다.
-            commentary = info.pop('commentary', '')
-            if payload.get('name') not in ('spawn_agent', 'collaboration.spawn_agent') or not commentary:
-                return
-            try:
-                arguments = json.loads(payload.get('arguments', '{}'))
-            except (ValueError, TypeError):
-                return
-            call_id = payload.get('call_id')
-            if not call_id or not isinstance(arguments.get('task_name'), str):
-                return
-            calls = info.setdefault('spawn_calls', {})
-            calls[call_id] = {'commentary': commentary, 'requested_task': arguments['task_name'],
-                              'model': arguments.get('model'), 'effort': arguments.get('reasoning_effort'),
-                              'role': arguments.get('agent_type')}
-            while len(calls) > 16:
-                del calls[next(iter(calls))]
-        elif kind == 'function_call_output':
-            call = info.setdefault('spawn_calls', {}).pop(payload.get('call_id'), None)
-            if not call:
-                return
-            try:
-                result = json.loads(payload.get('output', '{}'))
-            except (ValueError, TypeError):
-                return
-            task = result.get('task_name')
-            if not isinstance(task, str) or not task.startswith('/') or task.rsplit('/', 1)[-1] != call['requested_task']:
-                return
-            key = info['sid'] + '|' + task
-            self.state['reasons'][key] = {'text': call['commentary'], 'call_id': payload.get('call_id'),
-                                        'model': call.get('model'), 'effort': call.get('effort'),
-                                        'role': call.get('role')}
-            while len(self.state['reasons']) > 128:
-                del self.state['reasons'][next(iter(self.state['reasons']))]
-
-    def lookup_parent_reason(self, event):
-        """큰 부모 기록의 최근 공개 호출만 제한해서 읽으며 순차 감시 위치는 바꾸지 않습니다."""
-        try:
-            self._lookup_parent_reason(event)
-        except (OSError, ValueError, TypeError) as error:
-            self.diagnostic(error, parent=event.get('parent'), context='부모 이유 조회 실패; 관측 알림은 유지')
-
-    def _lookup_parent_reason(self, event):
-        parent = event.get('parent')
-        if not parent or not event.get('agent_path') or (event.get('before') is not None and event.get('kind') != 'activity'):
-            return
-        for filename, known in self.state['files'].items():
-            if known.get('sid') != parent and known.get('expected_sid') != parent:
-                continue
-            path = Path(filename)
-            stat = path.stat()
-            signature = (stat.st_mtime_ns, stat.st_size)
-            if self.reason_reads.get(filename) == signature or self.reason_budget <= 0:
-                continue
-            limit = min(4 * 1024 * 1024, self.reason_budget)
-            self.reason_budget -= limit
-            # 파일 이름만 믿지 않고 첫 메타의 실제 소유자를 대조합니다.
-            with path.open('rb') as handle:
-                first = handle.readline(MAX_RECORD + 1)
-            if len(first) > MAX_RECORD:
-                continue
-            meta = json.loads(first.decode('utf-8'))
-            if meta.get('type') != 'session_meta' or meta.get('payload', {}).get('id') != parent:
-                continue
-            rows, problems = read_jsonl_tail(path, max_bytes=limit, max_records=10000)
-            info = {'sid': parent, 'owner_active': True}
-            for row in rows:
-                payload = row.get('payload', {})
-                if not isinstance(payload, dict):
-                    continue
-                if row.get('type') == 'session_meta':
-                    info['owner_active'] = payload.get('id') == parent
-                elif row.get('type') == 'event_msg' and payload.get('type') == 'thread_settings_applied':
-                    info['owner_active'] = payload.get('thread_id') == parent
-                elif row.get('type') == 'response_item' and info['owner_active']:
-                    self.public_reason(payload, info)
-                    self.activity.response(payload, info)
-            self.reason_reads[filename] = signature
-            # 잘린 앞부분은 정상적인 제한 조회이며 잘못된 중간 레코드는 진단에 남깁니다.
-            for problem in problems:
-                if not problem.startswith('앞부분 생략:'):
-                    identity = re.sub(r'^읽은 범위의 레코드 \d+: ', '', problem)
-                    key = hashlib.sha256((filename + '\n' + identity).encode('utf-8')).hexdigest()
-                    if key not in self.state['reason_read_problems']:
-                        failure = self.diagnostic(problem, path=filename, context='부모 공개 이유 제한 조회')
-                        # 기록 실패는 다음 주기에 재시도하며, 성공한 동일 손상만 중복을 막습니다.
-                        if failure is None:
-                            self.state['reason_read_problems'] = (self.state['reason_read_problems'] + [key])[-256:]
-                        else:
-                            self.reason_reads.pop(filename, None)
-
-    def enrich_event(self, event):
-        """이미 전송한 이력도 새 알림 없이 정확히 연결된 첫 배정 이유만 보강합니다."""
-        if event.get('kind') == 'activity':
-            return self.activity.enrich(event)
-        value = dict(event)
-        if value.get('before') is not None or value.get('reason') != '확인 불가':
-            return value
-        reason = self.state['reasons'].get(str(value.get('parent')) + '|' + str(value.get('agent_path')))
-        if not reason:
-            return value
-        after = value.get('after') or {}
-        if any(reason.get(key) and reason[key] != after.get(key) for key in ('model', 'effort')):
-            return value
-        if reason.get('role') and value.get('role') not in (None, 'main', '확인 불가', reason['role']):
-            return value
-        value.update(reason=reason['text'], reason_call_id=reason['call_id'],
-                     evidence='배정 전 공개 설명: 부모 call_id/호출 결과/자식 경로 정확 연결; 서버 변경 원인 미확인')
-        if value.get('kind') == 'settings':
-            # 첫 자식 배정의 공개 이유를 연결해도 설정 관측 근거는 별도로 유지합니다.
-            value['evidence'] = str(value.get('configuration_evidence', '')) + '; ' + value['evidence']
-        return value
-
-    def replay_activity_prefix(self, path, info, budget):
-        """고정된 과거 소비 구간의 활동 메타만 파일별 기존 예산 안에서 복원합니다."""
-        end = info.get('activity_replay_end', 0)
-        offset = info.get('activity_replay_offset', 0)
-        total = 0
-        replay = info.get('activity_replay_info', {})
-        with path.open('rb') as handle:
-            handle.seek(offset)
-            while handle.tell() < end and total < budget:
-                position = handle.tell()
-                raw = handle.readline(min(MAX_RECORD + 1, end - position))
-                total += len(raw)
-                if not raw:
-                    break
-                if replay.get('skipping'):
-                    replay['skipping'] = not raw.endswith(b'\n')
-                elif len(raw) > MAX_RECORD:
-                    replay['skipping'] = not raw.endswith(b'\n')
-                    self.diagnostic('활동 기준선 레코드가 2 MiB 상한을 초과했습니다.', path=str(path), offset=position)
-                elif raw.endswith(b'\n'):
-                    try:
-                        record = json.loads(raw[:-1].decode('utf-8'))
-                        if not isinstance(record, dict):
-                            raise ValueError('JSON 객체가 아닙니다.')
-                        self.record(record, replay, True, activity_only=True)
-                    except (ValueError, TypeError, KeyError) as error:
-                        self.diagnostic('활동 기준선 레코드 오류: ' + str(error), path=str(path), offset=position)
-                else:
-                    self.diagnostic('활동 기준선 끝에 완전한 LF 레코드가 없습니다.', path=str(path), offset=position)
-                info['activity_replay_offset'] = handle.tell()
-        if info.get('activity_replay_offset', 0) >= end:
-            if 'activity_commentary' in replay and 'activity_commentary' not in info:
-                info['activity_commentary'] = replay['activity_commentary']
-            for key in ('activity_replay_offset', 'activity_replay_end', 'activity_replay_info'):
-                info.pop(key, None)
-            self.activity.retry_deferred((info.get('sid') or info.get('expected_sid'),))
-        else:
-            self.activity.retry_deferred()
-        return total
-
-    def read_file(self, path, info):
-        stat = path.stat()
-        identity = [stat.st_dev, stat.st_ino]
-        if info.get('identity') != identity or stat.st_size < max(info['offset'], info.get('legacy_offset', 0)):
-            changed = info.get('identity') is not None
-            info.update(offset=0, identity=identity, sid=None, skipping=False)
-            info.pop('legacy_offset', None)
-            if changed:
-                if info.get('activity_replay_end'):
-                    # 교체 전 소비 구간과 현재 파일을 혼동하지 않고 현재 길이를 한 번 기준선으로 둡니다.
-                    info['activity_baseline_end'] = stat.st_size
-                    for key in ('activity_replay_offset', 'activity_replay_end', 'activity_replay_info'):
-                        info.pop(key, None)
-                info['baseline_end'] = 0
-                self.diagnostic('파일 교체 또는 잘림: 현재 모델과 비교하여 재검사합니다.', path=str(path))
-        total = 0
-        with path.open('rb') as handle:
-            handle.seek(info['offset'])
-            while total < READ_BYTES and len(self.state['pending']) < MAX_PENDING:
-                position = handle.tell()
-                raw = handle.readline(MAX_RECORD + 1)
-                total += len(raw)
-                if not raw:
-                    break
-                if info.get('skipping'):
-                    info['offset'] = handle.tell()
-                    info['skipping'] = not raw.endswith(b'\n')
-                    continue
-                if len(raw) > MAX_RECORD:
-                    info['offset'] = handle.tell()
-                    info['skipping'] = not raw.endswith(b'\n')
-                    self.diagnostic('레코드가 2 MiB 상한을 초과하여 LF까지 건너뜁니다.', path=str(path), offset=position)
-                    continue
-                if not raw.endswith(b'\n'):
-                    # 완전한 LF 전까지 offset을 고정하여 분할 UTF-8을 다시 읽습니다.
-                    break
-                try:
-                    record = json.loads(raw[:-1].decode('utf-8'))

```
