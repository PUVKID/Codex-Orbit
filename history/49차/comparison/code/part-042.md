# Full comparison

[Index](README.md) · [Previous](part-041.md) · [Next](part-043.md)

```diff
+bighorn|A58B69|E0CEAC|4F4437|.01,.07,.40|-30,10,4,5/-22,13,14,11/-3,16,17,13/15,20,19,13/25,23,11,9|20,25,0,9/28,33,0,7|24,35,5,5/32,35,9,7/43,28,5,5/48,24,3,4|18,11,-8/24,-9,-9/24,-28,-9;18,11,8/15,-8,9/10,-26,10;-22,8,-8/-29,-10,-9/-23,-28,-9;-22,8,8/-20,-9,9/-28,-26,10
+warthog|A4866D|D3C1A3|514337|-.01,.09,-.25|-31,5,3,4/-23,8,12,9/-3,11,15,11/16,10,13,10/25,8,8,7|21,8,0,8/28,6,0,8|24,9,5,6/34,8,8,9/46,2,7,8/54,0,4,6|18,3,-7/29,-12,-8/20,-25,-8;18,3,7/28,-11,9/18,-23,10;-23,2,-7/-26,-10,-8/-21,-25,-8;-23,2,7/-20,-10,9/-28,-23,10
+boar|72523C|B79A70|352E28|.02,.11,.35|-32,4,3,4/-24,8,14,10/-3,15,19,13/16,17,19,13/27,13,11,9|22,12,0,9/31,8,0,8|27,12,6,7/35,10,10,8/47,0,6,6/54,-5,3,5|19,5,-8/23,-11,-9/23,-27,-9;19,5,8/15,-10,9/10,-25,10;-24,3,-8/-28,-11,-9/-23,-27,-9;-24,3,8/-22,-10,9/-28,-25,10
+anteater|9B9C89|DBD8B9|313C3E|.02,.12,-.26|-34,8,3,4/-25,12,12,10/-8,15,14,11/12,16,15,11/23,17,9,7|20,16,0,7/30,14,0,5|26,15,3,4/34,12,5,4/47,4,2.5,2/61,-1,.9,1|17,7,-7/27,-7,-8/24,-25,-8;17,7,7/22,-9,8/17,-23,9;-25,5,-7/-31,-9,-8/-25,-25,-8;-25,5,7/-22,-9,8/-31,-23,9
+aardvark|C59983|E3C3A3|795A48|.01,.12,.32|-30,5,3,4/-22,10,14,11/-4,14,17,13/15,15,17,12/25,14,9,7|20,15,0,7/28,17,0,6|25,20,4,5/33,20,8,6/45,10,4,4/52,5,2,3|18,5,-8/24,-9,-9/22,-26,-9;18,5,8/15,-9,9/10,-23,10;-23,3,-8/-28,-9,-9/-22,-26,-9;-23,3,8/-19,-10,9/-27,-24,10
+armadillo|A09984|D1C2A1|5A584E|-.01,.16,-.27|-28,3,2,3/-20,6,10,9/-3,8,13,12/15,8,12,10/23,6,6,6|19,6,0,5/26,4,0,4|23,7,3,4/30,4,5,4/39,-3,2,2/43,-5,1,1.5|15,1,-7/21,-7,-8/20,-15,-8;15,1,7/17,-7,8/12,-14,8;-21,0,-7/-25,-8,-8/-22,-16,-8;-21,0,7/-19,-8,8/-26,-14,8
+pangolin|A27C43|CDB27D|5D4D34|.02,.12,.34|-28,5,2,3/-21,9,10,9/-4,13,13,11/14,14,12,9/23,12,6,5|20,11,0,4/26,8,0,3|23,10,2,3/31,7,4,3/40,1,1.5,1.5/44,-1,.7,1|15,6,-6/20,-4,-7/17,-14,-8;15,6,6/23,-3,7/20,-12,8;-20,3,-6/-25,-5,-7/-22,-15,-8;-20,3,6/-18,-5,7/-26,-13,8
+porcupine|584C3F|E2D3A6|2D302B|.01,.13,-.31|-26,2,2,3/-18,6,12,11/-2,9,16,14/14,9,13,10/23,7,6,5|18,7,0,5/25,5,0,4|22,7,2,3/29,4,5,4/38,-1,2,2/42,-2,1,1.5|14,0,-7/19,-8,-8/18,-16,-8;14,0,7/16,-8,8/11,-15,8;-19,-1,-7/-23,-8,-8/-20,-17,-8;-19,-1,7/-17,-8,8/-25,-15,8
+cheetah|D1A24D|E6D5AA|30302A|-.02,.08,.23|-35,13,3,4/-27,15,9,7/-12,16,11,8/5,19,14,10/22,20,13,9/29,20,6,5|24,23,0,6/30,30,0,5|28,32,3,4/34,33,7,6/42,29,5,5/47,26,2,3|23,13,-6/33,-3,-7/38,-27,-8;23,13,6/21,-2,8/16,-24,9;-26,10,-6/-37,-5,-7/-28,-27,-8;-26,10,6/-22,-7,8/-35,-24,9
+hedgehog|937651|D5BA8A|453E32|.02,.15,.41|-23,0,2,3/-16,4,10,9/-1,7,12,11/13,7,10,9/20,5,5,5|17,4,0,4/23,2,0,3|20,4,2,3/26,2,4,4/34,-3,1.5,2/38,-4,.7,1|12,-1,-6/16,-7,-7/15,-13,-7;12,-1,6/14,-7,7/10,-12,7;-16,-2,-6/-20,-8,-7/-18,-14,-7;-16,-2,6/-14,-8,7/-21,-12,7
+"""
+DATA={}
+for row in ROWS.strip().splitlines():
+    k,a,w,d,pose,body,neck,head,legs=row.strip().split('|');parse=lambda s:[tuple(map(float,p.split(','))) for p in s.split('/')];DATA[k]=(a,w,d,tuple(map(float,pose.split(','))),parse(body),parse(neck),parse(head),[parse(l) for l in legs.split(';')])
+assert len(DATA)==30
+# Per-animal representative directions, avoiding a repeated side-on herd.
+POSE_OVERRIDES={'rhinoceros':(.01,.10,.84),'hippopotamus':(.01,.08,-.78),'bison':(.01,.09,.72),'water_buffalo':(.01,.06,.92),'muskox':(-.01,.10,-.87),'boar':(.02,.10,-.72),'llama':(-.02,.09,.86),'alpaca':(.02,.10,-.69),'donkey':(.01,.09,1.04),'camel':(-.02,.07,-.68),'dromedary':(.01,.08,.46),'moose':(-.01,.06,.55),'reindeer':(.01,.07,-.48),'bighorn':(.01,.06,.77),'cheetah':(-.02,.04,-.23)}
+for k,pose in POSE_OVERRIDES.items():v=list(DATA[k]);v[3]=pose;DATA[k]=tuple(v)
+v=list(DATA['cheetah']);v[4]=[(-35,8,3,4),(-27,10,8,6),(-12,10,9,7),(7,12,11,8),(24,14,11,8),(29,15,5,5)];v[5]=[(24,16,0,6),(32,20,0,5),(38,21,0,4)];v[6]=[(34,23,3,4),(43,23,6,5),(51,18,3,4),(55,16,1.5,2.5)];v[7]=[[(24,8,-5),(40,-1,-6),(54,-15,-7)],[(24,8,5),(32,-6,7),(36,-25,8)],[(-26,4,-5),(-43,-6,-6),(-56,-11,-7)],[(-26,4,5),(-35,-10,7),(-46,-28,8)]];DATA['cheetah']=tuple(v)
+
+COLORS=MappingProxyType({k:'#'+v[0] for k,v in DATA.items()})
+SUBJECTS=MappingProxyType({k:replace(base.ALL[k],color=COLORS[k]) for k in DATA})
+
+def _face(b,pts,c):
+    v=np.array(pts,float);normal=np.cross(v[1]-v[0],v[2]-v[0]);normal/=np.linalg.norm(normal);vv=np.hstack((v,np.tile(normal,(len(v),1)))).astype('f4');ix=np.array([x for i in range(1,len(v)-1) for x in (0,i,i+1)],'u4');b.add((vv,ix),c=c)
+
+def _loft(b,sections,c):
+    # Each species supplies its own torso/face sections; flat ring normals are
+    # computed from the actual taper, not copied from a sphere portrait.
+    s=np.array(sections,float);rings=[]
+    for i in range(len(s)-1):
+        for t in np.linspace(0,1,5,endpoint=False):rings.append(s[i]*(1-t)+s[i+1]*t)
+    rings.append(s[-1]);vs=[];ix=[];n=32
+    for j in range(len(rings)-1):
+        for i in range(n):
+            pts=[]
+            for jj,ii in ((j,i),(j,i+1),(j+1,i+1),(j+1,i)):
+                x,y,ry,rz=rings[jj];t=ii/n*math.tau;pts.append((x,y+ry*math.cos(t),rz*math.sin(t)))
+            v=np.array(pts);normal=np.cross(v[1]-v[0],v[2]-v[0]);normal/=np.linalg.norm(normal);start=len(vs);vs.extend([(*p,*normal) for p in v]);ix.extend((start,start+1,start+2,start,start+2,start+3))
+    b.add((np.array(vs,'f4'),np.array(ix,'u4')),c=c)
+
+def _sweep(b,points,c):
+    # Tapered anatomical sweep, with radii authored at every joint/curve point.
+    data=np.array(points,float);samples=[]
+    for i in range(len(data)-1):
+        for t in np.linspace(0,1,5,endpoint=False):samples.append(data[i]*(1-t)+data[i+1]*t)
+    samples.append(data[-1]);samples=np.array(samples);frames=[]
+    for i,p in enumerate(samples):
+        tangent=samples[min(i+1,len(samples)-1),:3]-samples[max(0,i-1),:3];tangent/=np.linalg.norm(tangent);ref=np.array((0.,0.,1.)) if abs(tangent[2])<.85 else np.array((0.,1.,0.));u=np.cross(tangent,ref);u/=np.linalg.norm(u);v=np.cross(tangent,u);frames.append((u,v))
+    vs=[];ix=[];n=16
+    for j in range(len(samples)-1):
+        for i in range(n):
+            pts=[]
+            for jj,ii in ((j,i),(j,i+1),(j+1,i+1),(j+1,i)):
+                t=ii/n*math.tau;u,v=frames[jj];pts.append(samples[jj,:3]+samples[jj,3]*(u*math.cos(t)+v*math.sin(t)))
+            q=np.array(pts);normal=np.cross(q[1]-q[0],q[2]-q[0]);length=np.linalg.norm(normal)
+            if length<1e-8:continue
+            normal/=length;start=len(vs);vs.extend([(*p,*normal) for p in q]);ix.extend((start,start+1,start+2,start,start+2,start+3))
+    b.add((np.array(vs,'f4'),np.array(ix,'u4')),c=c)
+
+def _eye(b,x,y,z,r=.65):
+    # Small lateral aperture with a hide-coloured brow; no shared two-corner face.
+    sign=1 if z>0 else -1;b.E((x,y,z),(r,r*.65,r*.3),'d');b.R((x-r,y+r*.45,z),(x+r,y+r*.55,z),r*.22,'a');b.E((x+r*.2,y+r*.15,z+sign*.18),(r*.15,r*.15,r*.12),'w')
+
+def _ear(b,points,c='a'):
+    center=np.mean(np.array(points),axis=0);center[2]+=.4;_face(b,[points[0],points[1],center],c);_face(b,[points[1],points[2],center],c);_face(b,[points[2],points[0],center],c)
+    inner=[tuple(np.array(p)*.7+center*.3) for p in points];_face(b,inner,'p')
+
+def _foot(b,p,size,kind):
+    x,y,z=p
+    if kind=='hoof':
+        for zz in (-size*.35,size*.35):b.B((x+size*.2,y-1,z+zz),(size*1.7,2.5,size*.55),'d')
+    elif kind=='horse':b.B((x+.5,y-1,z),(size*1.7,3,size*1.4),'d');b.R((x-size*.5,y+.3,z-size*.6),(x+size*.5,y+.3,z-size*.6),.25,'w')
+    elif kind in ('elephant','rhino','hippo'):b.E((x,y,z),(size*1.2,2.5,size),'a');[b.B((x+size*.75,y-.4,z+zz),(size*.5,1,size*.3),'w') for zz in (-size*.6,0,size*.6)]
+    else:
+        b.E((x+.5,y-.5,z),(size*1.3,1.8,size),'a')
+        for zz in (-size*.6,0,size*.6):_sweep(b,[(x+size*.7,y,z+zz,.5),(x+size*1.6,y-1,z+zz,.12)],'w')
+
+def _horn(b,pts,c='w'):_sweep(b,pts,c)
+
+def _details(b,k):
+    if k=='elephant':
+        _sweep(b,[(51,23,0,7),(56,10,0,6),(59,-8,0,4.8),(67,-23,0,3),(76,-22,0,2),(80,-13,0,.8)],'a')
+        for z in (-14,14):
+            sign=1 if z>0 else -1
+            for pts in [[(27,43,z),(14,34,z+sign*7),(17,16,z+sign*10)],[(27,43,z),(17,16,z+sign*10),(29,7,z+sign*5)],[(27,43,z),(29,7,z+sign*5),(36,23,z)]]:_face(b,pts,'a')
+            _eye(b,44,32,z*.9,.75);_horn(b,[(48,17,z*.62,2.8),(59,11,z*.72,1.7),(68,13,z*.85,.15)],'w')
+        _sweep(b,[(-36,22,0,1.7),(-45,7,0,1),(-44,-10,1,.5)],'a');b.E((-44,-11,1),(1.5,4,1.7),'d')
+        for y,x in ((12,56),(3,58),(-7,59)):b.R((x,y,-4),(x,y,4),.45,'d')
+    elif k=='giraffe':
+        for z in (-4,4):_eye(b,39,86,z,.5);_ear(b,[(32,86,z),(28,94,z*2),(37,91,z*1.7)]);_horn(b,[(32,89,z*.7,1.1),(31,98,z,1),(31,99,z,.1)],'d')
+        for x,y,z in ((-17,36,8),(-6,39,10),(9,40,9),(20,42,7),(23,53,4),(27,65,4),(30,76,3)):
+            for sign in (-1,1):_face(b,[(x-3,y-4,z*sign),(x+3,y-3,z*sign),(x+4,y+2,z*sign),(x-2,y+4,z*sign)],'d')
+        _sweep(b,[(-26,29,0,1),(-34,13,0,.8),(-33,1,0,.3)],'a');b.E((-33,0,0),(1.7,4,2),'d');b.R((43,80,-3),(49,78,-3),.35,'d')
+    elif k=='rhinoceros':
+        _horn(b,[(46,9,0,4.2),(49,20,0,2.8),(52,28,0,.2)],'w');_horn(b,[(36,19,0,2.7),(37,26,0,1.7),(38,31,0,.1)],'w')
+        for z in (-9,9):_eye(b,38,18,z,.6);_ear(b,[(28,23,z),(25,35,z*1.4),(33,30,z*1.3)]);b.R((48,4,z*.7),(53,3,z*.65),.5,'d');b.R((33,1,z),(46,-2,z*.8),.4,'d')
+        for x in (-19,12):b.add(b.tube([(x,31,-12),(x,40,0),(x,31,12)],.7,False,10),c='d')
+        _sweep(b,[(-35,15,0,1.5),(-44,5,0,.8),(-44,-8,0,.3)],'a')
+    elif k=='hippopotamus':
+        _loft(b,[(29,0,6,11),(40,-2,7,16),(53,0,5,14),(57,2,1,10)],'a');_face(b,[(55,4,-12),(55,4,12),(55,15,12),(55,15,-12)],'p')
+        for z in (-13,13):_eye(b,37,28,z,.7);b.E((29,28,z),(3,3,2),'a');_horn(b,[(47,4,z*.65,1.5),(49,13,z*.65,.8),(49,17,z*.65,.1)],'w');b.R((49,21,z*.6),(54,21,z*.55),.6,'d')
+        _sweep(b,[(-34,12,0,1.3),(-40,1,0,.8),(-43,-2,0,.2)],'a')
+    elif k in ('dromedary','camel'):
+        humps=[(-5,29,0,14,22,11)] if k=='dromedary' else [(-18,21,0,11,18,10),(7,23,0,11,20,10)]
+        for x,y,z,rx,ry,rz in humps:b.E((x,y,z),(rx,ry,rz),'a')
+        eyex,eyey,earx,eary=(45,55,38,59) if k=='dromedary' else (46,49,38,52)
+        for z in (-4,4):_eye(b,eyex,eyey,z,.55);_ear(b,[(earx,eary,z),(earx-3,eary+7,z*1.7),(earx+4,eary+5,z*1.5)]);b.R((53,eyey-5,z*.7),(56,eyey-6,z*.7),.45,'d');b.R((49,eyey-9,z*.8),(57,eyey-8,z*.8),.3,'d')
+        if k=='camel':_fur(b,-29,22,10,14,9,9,'a');_fur(b,20,34,28,9,5,6,'d')
+        _sweep(b,[(-31,17 if k=='dromedary' else 10,0,1.5),(-39,2,0,.9),(-40,-12,0,.3)],'a');b.E((-40,-13,0),(1.8,4,2),'d')
+    elif k in ('llama','alpaca'):
+        y=50 if k=='llama' else 41;x=29 if k=='llama' else 31
+        for z in (-5,5):
+            _eye(b,x,y+2,z,.55);sign=1 if z>0 else -1
+            if k=='llama':_ear(b,[(23,y+5,z),(20,y+18,z+sign*2),(27,y+14,z+sign*3)])
+            else:_ear(b,[(23,y+6,z),(24,y+13,z+sign*1.4),(29,y+9,z+sign*2)]);b.E((25,y+6,z*.6),(6,4,5),'a')
+            b.R((34,y-2,z*.65),(38,y-3,z*.6),.3,'d')
+        _fur(b,-24,20,10 if k=='alpaca' else 14,15,11,13 if k=='alpaca' else 8,'a');_sweep(b,[(-24,14,0,2),(-29,21,0,2),(-33,19,0,.3)],'a')
+    elif k in ('horse','zebra','donkey'):
+        h={'horse':(39,46,34,53,6),'zebra':(35,42,29,48,5),'donkey':(35,41,28,48,6)}[k];ex,ey,earx,eary,ez=h
+        for z in (-ez,ez):
+            _eye(b,ex,ey,z,.6);height=17 if k=='donkey' else 8;_ear(b,[(earx,eary,z*.6),(earx-1,eary+height,z),(earx+5,eary+height*.7,z*1.2)])
+        muzzle={'horse':(53,29,3.5),'zebra':(48,28,3.5),'donkey':(48,29,3.5)}[k];x,y,z=muzzle
+        for sign in (-1,1):b.R((x-2,y+2,z*sign),(x+1,y+1,z*sign),.5,'d');b.R((x-5,y-2,z*sign),(x+2,y-3,z*sign),.3,'d')
+        if k=='donkey':b.E((47,29,0),(5,4,4),'w')
+        mane=[(18,23,0),(23,34,0),(29,42,0),(33,49,0)] if k=='horse' else [(18,23,0),(22,33,0),(28,43,0)]
+        for x,y,z in mane:b.add(b.tube([(x,y,0),(x-5,y-3,0),(x-7,y-8,0)],1.8 if k=='horse' else 1.1,False,10),c='d')
+        _sweep(b,[(-33,18,0,2),(-43,13,0,3 if k=='horse' else 1),(-47,-4,1,2 if k=='horse' else .8),(-45,-21,2,.2)],'d' if k=='horse' else 'a')
+        if k!='horse':b.E((-45,-21,2),(2,4,2),'d')
+        if k=='zebra':_zebra(b)
+    elif k=='tapir':
+        _loft(b,[(-13,12,19.7,15.8),(-4,12.5,20,16),(12,13,20,15.5),(16,13,19.5,14.8)],'w')
+        for z in (-7,7):_eye(b,36,20,z,.5);b.E((29,25,z),(3,5,2),'a');b.add(b.tube([(27,27,z),(28,30,z),(31,28,z)],.9,False,10),c='w')
+        _sweep(b,[(46,11,0,4),(52,5,0,3),(54,-2,0,1.8),(52,-5,0,.6)],'a');_sweep(b,[(-32,9,0,1),(-38,3,0,.5)],'a')
+    elif k in ('bison','muskox','yak','water_buffalo'):
+        hx,hy={'bison':(35,15),'muskox':(36,12),'yak':(36,21),'water_buffalo':(38,17)}[k]
+        for z in (-8,8):_eye(b,hx,hy,z,.55);_ear(b,[(hx-7,hy+4,z),(hx-12,hy+7,z*1.9),(hx-5,hy+8,z*1.6)])
+        if k=='bison':
+            _fur(b,-4,28,18,21,14,15,'d');b.E((28,20,0),(13,13,11),'d');_sweep(b,[(38,0,0,5),(37,-10,0,3),(35,-16,0,.1)],'d')
+            for sign in (-1,1):_horn(b,[(29,23,sign*9,3),(30,27,sign*15,2),(33,35,sign*17,.1)])
+        elif k=='muskox':
+            _fur(b,-28,24,10,20,14,26,'a')
+            for sign in (-1,1):_horn(b,[(30,18,sign*4,4),(31,17,sign*11,3.5),(34,7,sign*18,2.7),(41,10,sign*22,1.7),(43,20,sign*22,.1)])
+        elif k=='yak':
+            _fur(b,-31,24,14,21,13,24,'a')
+            for sign in (-1,1):_horn(b,[(30,28,sign*6,3),(27,32,sign*16,2.3),(29,45,sign*22,1.4),(34,51,sign*22,.1)])
+        else:
+            for sign in (-1,1):_horn(b,[(31,24,sign*7,3.5),(25,25,sign*19,3),(20,30,sign*32,1.8),(27,36,sign*38,.1)])
+        tailx=-36 if k in ('yak','water_buffalo') else -33;_sweep(b,[(tailx,15,0,1.4),(tailx-10,2,0,1),(tailx-9,-14,0,.3)],'a');b.E((tailx-9,-15,0),(3 if k=='yak' else 1.8,6,2),'d')
+        for z in (-5,5):b.R((42,4,z),(46,2,z),.4,'d')
+    elif k in ('moose','reindeer','gazelle','ibex','bighorn'):
+        ey={'moose':(39,49,6),'reindeer':(35,41,5),'gazelle':(34,48,4),'ibex':(35,39,5),'bighorn':(34,38,6)}[k];ex,eyy,ez=ey
+        for z in (-ez,ez):_eye(b,ex,eyy,z,.55);_ear(b,[(ex-7,eyy+1,z),(ex-15,eyy+7,z*2),(ex-5,eyy+8,z*1.8)])
+        for sign in (-1,1):
+            if k=='moose':_moose_antler(b,sign);_sweep(b,[(35,25,0,3),(33,16,0,2),(32,12,0,.1)],'d')
+            elif k=='reindeer':
+                _horn(b,[(28,44,sign*4,2),(24,56,sign*9,1.6),(15,66,sign*13,1),(10,70,sign*12,.1)])
+                for x,y,z in ((25,50,8),(21,59,11),(16,65,13)):_horn(b,[(x,y,sign*z,1.1),(x+10,y+4,sign*(z+3),.7),(x+14,y+9,sign*(z+3),.1)])
+                _horn(b,[(28,45,sign*4,1.3),(35,50,sign*6,1),(40,57,sign*7,.1)]);_fur(b,18,28,27,8,6,8,'w')
+            elif k=='gazelle':
+                _horn(b,[(29,51,sign*3,1.7),(24,61,sign*4,1.4),(25,70,sign*5,1),(31,75,sign*5,.1)],'d');_rings_horn(b,[(29,51,sign*3),(24,61,sign*4),(25,70,sign*5)],1.8)
+                _face(b,[(-22,24,sign*7.5),(14,26,sign*7.5),(13,21,sign*8),(-23,20,sign*7)],'d');_face(b,[(-22,20,sign*7.2),(13,21,sign*7.8),(10,15,sign*6),(-20,14,sign*6)],'w')
+            elif k=='ibex':
+                _horn(b,[(28,43,sign*4,3),(22,57,sign*8,2.7),(8,61,sign*11,2),(0,54,sign*12,1.1),(-2,47,sign*12,.1)]);_rings_horn(b,[(28,43,sign*4),(22,57,sign*8),(8,61,sign*11),(0,54,sign*12)],3)
+                _sweep(b,[(39,25,0,2),(38,18,0,1.5),(36,15,0,.1)],'d')
+            else:_horn(b,[(29,41,sign*7,4.5),(42,42,sign*10,4),(50,31,sign*12,3.3),(45,19,sign*13,2.5),(32,19,sign*13,1.6),(28,29,sign*13,.15)],'w')
+        if k=='ibex':_rock(b)
+        _sweep(b,[(-29,18,0,1.4),(-36,13,0,1),(-37,8,0,.1)],'a')
+    elif k in ('warthog','boar'):
+        y=10 if k=='warthog' else 13
+        for z in (-8,8):_eye(b,36,y+2,z,.5);_ear(b,[(29,y+5,z),(26,y+17,z*1.3),(35,y+12,z*1.5)])
+        for z in (-4,4):b.R((50,-1 if k=='warthog' else -5,z),(53,-2 if k=='warthog' else -6,z),.4,'d')
+        for sign in (-1,1):
+            _horn(b,[(45,0,sign*6,2),(53,5,sign*9,1.5),(55,14,sign*10,.1)] if k=='warthog' else [(46,-4,sign*5,1.2),(52,1,sign*7,.8),(52,7,sign*8,.1)])
+            if k=='warthog':b.E((35,9,sign*9),(3.5,2.5,2.5),'a')
+        _bristles(b,-24,25,23 if k=='boar' else 20,5 if k=='boar' else 8,'d')
+        _sweep(b,[(-30,12,0,1.2),(-38,25,0,.8),(-40,36,1,.3)],'a') if k=='warthog' else _sweep(b,[(-31,10,0,1),(-39,11,0,.7),(-40,4,0,.3)],'a')
+    elif k=='anteater':
+        for sign in (-1,1):
+            _eye(b,33,16,sign*4,.4);_ear(b,[(22,22,sign*5),(20,28,sign*8),(27,25,sign*7)])
+            _face(b,[(18,24,sign*8),(8,26,sign*11),(-15,1,sign*9),(-10,-1,sign*8)],'d');b.R((15,25,sign*8),(6,26,sign*11),1,'w')
+        _plume_tail(b);b.R((51,1,1.6),(61,-1,1),.18,'d')
+    elif k=='aardvark':
+        for z in (-5,5):_eye(b,35,23,z,.45);_ear(b,[(28,27,z),(22,47,z*1.3),(32,45,z*1.7)]);b.R((47,9,z*.5),(51,6,z*.5),.3,'d')
+        _sweep(b,[(-28,11,0,5),(-42,3,0,3.5),(-55,-9,1,1.7),(-61,-13,3,.1)],'a')
+    elif k=='armadillo':
+        _armor(b)
+        for z in (-4,4):_eye(b,31,8,z,.35);_ear(b,[(25,10,z),(25,21,z*1.3),(30,18,z*1.5)])
+        _sweep(b,[(-27,7,0,3),(-41,0,0,2),(-52,-6,0,.6),(-58,-4,0,.1)],'a')
+        for x,y in ((-34,4),(-42,0),(-49,-4)):b.O((x,y,0),2,.45,'d','yz')
+    elif k=='pangolin':
+        _scales(b);_sweep(b,[(-27,10,0,5),(-40,6,0,4.5),(-51,-2,4,3),(-60,-6,14,2),(-61,1,23,1),(-55,6,26,.1)],'a')
+        for z in (-2.5,2.5):_eye(b,31,10,z,.3)
+        for i,(x,y,z) in enumerate(((-32,9,0),(-39,7,0),(-46,3,2),(-53,-1,6),(-58,-2,12))):_scale(b,(x,y+3,z),6,4,'w' if i%3==0 else 'a')
+    elif k in ('porcupine','hedgehog'):
+        _quills(b,k)
+        for z in (-3,3):_eye(b,30 if k=='porcupine' else 27,5 if k=='porcupine' else 3,z,.35);b.E((24 if k=='porcupine' else 22,8 if k=='porcupine' else 7,z*1.5),(1.7,2.7,1),'a')
+        b.E((41,-2,0) if k=='porcupine' else (37,-4,0),(1.1,.8,1),'d')
+        if k=='porcupine':_sweep(b,[(-24,5,0,2),(-34,-1,0,1),(-39,-7,0,.1)],'a')
+    elif k=='cheetah':
+        _spots(b)
+        for z in (-5,5):_eye(b,44,26,z,.5);_ear(b,[(37,28,z),(37,35,z*1.2),(43,32,z*1.3)]);b.R((45,24,z),(50,18,z*.75),.6,'d');b.R((50,17,z*.5),(54,16,z*.3),.3,'d')
+        _sweep(b,[(-34,10,0,2.2),(-48,23,0,2),(-62,20,3,1.7),(-68,8,9,1.1),(-65,1,13,.2)],'a')
+        for x,y,z in ((-53,22,1),(-58,21,2),(-63,18,4),(-66,14,7)):b.O((x,y,z),1.8,.7,'d','yz')
+    else:raise ValueError('Missing authored mammal details '+k)
+
+# Surface markings and hair are placed on the anatomical envelope, not floating
+# around a shared ball. The fixed rows are authored by organism, never key hashes.
+def _fur(b,x0,x1,y,ry,rz,n,c):
+    for i,x in enumerate(np.linspace(x0,x1,n)):
+        for sign in (-1,1):
+            yy=y-ry*.25;z=sign*rz;tipy=y-ry-4-(i%3)*1.3;_face(b,[(x-2,yy,z*.92),(x+3,yy,z*.92),(x+1,tipy,z*.72)],c)
+
+def _zebra(b):
+    for i,x in enumerate(np.linspace(-28,21,14)):
+        ry=14+3*math.sin((x+28)/49*math.pi);cy=15+(x+28)/49*3;rz=11.5
+        for sign in (-1,1):_face(b,[(x-1,cy+ry*.7,sign*rz*.72),(x+1,cy+ry*.7,sign*rz*.72),(x+3,cy-ry*.5,sign*rz*.91),(x,cy-ry*.6,sign*rz*.86)],'d')
+    for x,y in ((22,27),(25,32),(28,37)):b.add(b.tube([(x-4,y+2,-4),(x+1,y+1,-7),(x+4,y-2,0),(x+1,y+1,7),(x-4,y+2,4)],.85,False,10),c='d')
+
+def _moose_antler(b,sign):
+    _horn(b,[(27,52,sign*4,2),(22,57,sign*13,1.8),(15,58,sign*23,1)],'w')
+    pts=[(22,56,sign*13),(7,57,sign*25),(5,63,sign*26),(18,65,sign*24),(29,61,sign*18)];_face(b,pts[:3],'w');_face(b,[pts[0],pts[2],pts[3],pts[4]],'w')
+    for x,y,z,h in ((7,61,25,9),(13,64,25,10),(20,64,23,9),(27,61,19,8)):_horn(b,[(x,y,sign*z,1.2),(x+2,y+h,sign*(z+1),.1)],'w')
+
+def _rings_horn(b,pts,r):
+    for p,q in zip(pts,pts[1:]):
+        p,q=np.array(p),np.array(q)
+        for t in (.2,.5,.8):v=p*(1-t)+q*t;b.E(v,(r*.6,.5,r*.6),'d')
+
+def _rock(b):
+    vertices=[(22,-20,-17),(47,-20,-16),(51,-19,14),(24,-21,17),(26,-10,-12),(42,-8,-8),(44,-7,10),(27,-12,12)]
+    for face in ((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)):_face(b,[vertices[i] for i in face],'s')
+
+def _bristles(b,x0,x1,y,h,c):
+    for i,x in enumerate(np.linspace(x0,x1,17)):_sweep(b,[(x,y,0,.5),(x-3,y+h+(i%3),0,.1)],c)
+
+def _plume_tail(b):
+    for sign in (-1,1):_face(b,[(-30,18,sign*3),(-49,20,sign*9),(-70,-12,sign*6),(-55,-22,sign*10),(-34,-3,sign*6)],'d')
+    for x in np.linspace(-65,-34,13):b.R((x,7,5),(x-7,-17,7),.8,'a')
+
+def _armor(b):
+    for j,x in enumerate(np.linspace(-22,18,9)):
+        ry=12*math.sqrt(max(.15,1-(x/29)**2));rz=11*math.sqrt(max(.15,1-(x/29)**2))
+        for t in np.linspace(-math.pi*.48,math.pi*.48,14)[:-1]:u=t+math.pi*.96/13;_face(b,[(x-2,8+ry*math.cos(t),rz*math.sin(t)),(x+2,8+ry*math.cos(t),rz*math.sin(t)),(x+2,8+ry*math.cos(u),rz*math.sin(u)),(x-2,8+ry*math.cos(u),rz*math.sin(u))],'w' if j%3==0 else 'a')
+        b.add(b.tube([(x+2,8+ry*math.cos(t),rz*math.sin(t)) for t in np.linspace(-math.pi*.48,math.pi*.48,20)],.55,False,8),c='d')
+
+def _scale(b,p,w,h,c):
+    x,y,z=p;_face(b,[(x+w*.5,y,z-h*.5),(x-w*.4,y+.8,z-h*.5),(x-w*.7,y+1.4,z),(x-w*.4,y+.8,z+h*.5),(x+w*.5,y,z+h*.5)],c)
+
+def _scales(b):
+    for i,x in enumerate(np.linspace(-24,20,11)):
+        for t in np.linspace(-1.3,1.3,9):y=12+13*math.cos(t)*math.sqrt(max(.2,1-(x/30)**2));z=11*math.sin(t);_scale(b,(x+(2 if int(t*10)%2 else 0),y,z),5,4,'w' if i%4==0 else 'a')
+
+def _quills(b,k):
+    por=k=='porcupine';x0,x1=(-23,13) if por else (-20,12);n=13 if por else 17
+    for i,x in enumerate(np.linspace(x0,x1,n)):
+        for j,t in enumerate(np.linspace(-1.45,1.45,13 if por else 17)):
+            rr=math.sqrt(max(.15,1-(x/(29 if por else 25))**2));y=(9 if por else 7)+(15 if por else 12)*math.cos(t)*rr;z=(14 if por else 11)*math.sin(t)*rr;length=(13+(i%3)*2) if por else (4.5+(i%3)*.7);v=np.array((-length*.6,length*.8*math.cos(t),length*.65*math.sin(t)));p=np.array((x,y,z));mid=p+v*.65;end=p+v
+            _sweep(b,[(*p,.7 if por else .38),(*mid,.35 if por else .22),(*end,.04)],'w' if (i+j)%3 else 'd')
+
+def _spots(b):
+    for i,x in enumerate(np.linspace(-29,24,15)):
+        ry=10+3*math.sin((x+29)/53*math.pi);rz=8.4;cy=16+(x+29)/53*3
+        for t in np.linspace(-1.25,1.25,8):b.E((x+(1.7 if i%2 else 0),cy+ry*math.cos(t),rz*math.sin(t)),(.8,.5,.7),'d')
+    for z in (-5,5):b.E((34,37,z),(.7,.5,.3),'d');b.E((41,32,z*.9),(.6,.4,.3),'d')
+
+def _section_at(sections,x):
+    a=np.array(sections,float);return np.array([x,*[np.interp(x,a[:,0],a[:,i]) for i in (1,2,3)]])
+
+def _surface_polygon(b,sections,x,theta,outline,c,offset=.55):
+    pts=[]
+    for dx,dt in outline:
+        xx,cy,ry,rz=_section_at(sections,x+dx);th=theta+dt;pts.append((xx,cy+(ry+offset)*math.cos(th),(rz+offset)*math.sin(th)))
+    # Curved small markings are triangulated from their actual attachment points.
+    for i in range(1,len(pts)-1):_face(b,[pts[0],pts[i],pts[i+1]],c)
+
+def _zebra(b):
+    body=DATA['zebra'][4]
+    for x in np.linspace(-28,22,15):
+        left=_section_at(body,x-.8);right=_section_at(body,x+.8);left[2:]+= .28;right[2:]+=.28;_loft(b,[left,right],'d')
+    neck=np.array(DATA['zebra'][5],float)
+    for a,q in zip(neck,neck[1:]):
+        for t in (.2,.55,.85):u=a*(1-t)+q*t;v=a*(1-(t+.08))+q*(t+.08);u[3]+=.2;v[3]+=.2;_sweep(b,[u,v],'d')
+    for x in (30,34,38,42,46):
+        left=_section_at(DATA['zebra'][6],x-.5);right=_section_at(DATA['zebra'][6],x+.5);left[2:]+=.18;right[2:]+=.18;_loft(b,[left,right],'d')
+
+def _spots(b):
+    body=DATA['cheetah'][4]
+    for i,x in enumerate(np.linspace(-30,25,18)):
+        for theta in np.linspace(-2.1,2.1,12):_surface_polygon(b,body,x+(1.4 if i%2 else 0),theta,[(-.8,-.06),(.7,-.07),(1,.02),(.3,.09),(-.8,.06)],'d',.22)
+    for sign in (-1,1):b.E((43,28,sign*4.5),(.6,.5,.2),'d')
+
+def _armor(b):
+    body=DATA['armadillo'][4]
+    for j,x in enumerate(np.linspace(-23,19,9)):
+        xx,cy,ry,rz=_section_at(body,x);ry+=1.1;rz+=1.1
+        for t in np.linspace(-1.65,1.65,15)[:-1]:u=t+3.3/14;_face(b,[(x-2,cy+ry*math.cos(t),rz*math.sin(t)),(x+2,cy+ry*math.cos(t),rz*math.sin(t)),(x+2,cy+ry*math.cos(u),rz*math.sin(u)),(x-2,cy+ry*math.cos(u),rz*math.sin(u))],'w' if j%3==0 else 'a')
+        b.add(b.tube([(x+2,cy+(ry+.2)*math.cos(t),(rz+.2)*math.sin(t)) for t in np.linspace(-1.65,1.65,24)],.8,False,10),c='d')
+
+def _scales(b):
+    body=DATA['pangolin'][4]
+    for i,x in enumerate(np.linspace(-24,20,12)):
+        for theta in np.linspace(-1.7,1.7,9):_surface_polygon(b,body,x+(1.5 if i%2 else 0),theta,[(3,-.18),(-1.5,-.20),(-3.8,0),(-1.5,.20),(3,.18)],'w' if i%4==0 else 'a',.85)
+
+def _plume_tail(b):
+    _loft(b,[(-73,-10,1,1),(-63,-6,11,7),(-48,4,19,10),(-35,13,11,7),(-29,17,3,3)],'t')
+    for x in np.linspace(-65,-36,12):b.R((x,0,8),(x-5,-16,7),.6,'a')
+
+def _giraffe_pattern(b):
+    body=DATA['giraffe'][4]
+    for i,x in enumerate(np.linspace(-22,22,8)):
+        for theta in (-1.7,-1.05,-.4,.4,1.05,1.7):_surface_polygon(b,body,x+(2 if i%2 else 0),theta,[(-2.7,-.18),(1.9,-.22),(3.1,0),(1.5,.21),(-2.5,.16)],'d',.35)
+    for x,y,r in ((21,43,7),(23,52,6),(26,61,5.5),(29,70,5),(32,78,4)):
+        for sign in (-1,1):b.E((x,y,sign*(r+.15)),(2,3,.3),'d')
+
+def geometry(spec,color,base_parts=None):
+    if spec.key not in DATA:return base.geometry(spec,color,base_parts)
+    # Call the current source for interface compatibility, then replace only the
+    # thirty named January mammals. Other workers' species are never registered.
+    base.geometry(spec,color,base_parts)
+    k=spec.key;a,w,d,pose,body,neck,head,legs=DATA[k];b=_Builder(base._hex_rgb('#'+a));b.colors.update(a=base._hex_rgb('#'+a),w=base._hex_rgb('#'+w),d=base._hex_rgb('#'+d),p=base._hex_rgb('#B68B7B'),s=base._hex_rgb('#88857A'),t=base._hex_rgb('#6D6856'),water=base._hex_rgb('#496F7A'))
+    _loft(b,body,'a');_sweep(b,neck,'a');_loft(b,head,'a')
+    massive={'elephant':(7,5,4.5),'rhinoceros':(7,4.2,3.4),'hippopotamus':(7,4.4,3.5),'bison':(6,3.2,2.5),'water_buffalo':(5,3,2.5)}
+    slim=k in ('giraffe','horse','zebra','donkey','llama','reindeer','gazelle','ibex','moose','cheetah')
+    radii=massive.get(k,(3.4,1.8,1.1) if slim else (4,2.1,1.6));foot='elephant' if k=='elephant' else 'rhino' if k=='rhinoceros' else 'hippo' if k=='hippopotamus' else 'horse' if k in ('horse','zebra','donkey') else 'paw' if k in ('anteater','aardvark','armadillo','pangolin','porcupine','cheetah','hedgehog') else 'hoof'
+    for i,points in enumerate(legs):
+        _sweep(b,[(*p,r) for p,r in zip(points,radii)],'a');b.E(points[1],(radii[1]*1.05,radii[1]*1.2,radii[1]),'a');_foot(b,points[-1],radii[-1]*1.3,foot)
+    _details(b,k)
+    if k=='giraffe':_giraffe_pattern(b)
+    if k=='water_buffalo':
+        b.add(b.lathe([(0,-.6),(1,-.6),(1,.6),(0,.6)],64),(0,-13,0),(53,1,30),'water')
+        for z in (-18,18):b.add(b.tube([(-31,-12,z),(-15,-12,z*1.2),(10,-12,z*1.2),(31,-12,z)],.45,False,10),c='w')
+    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);m=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
+    out=[]
+    for (v,i),t,me,ro in b.parts:v=v.copy();v[:,:3]=v[:,:3]@m.T;v[:,3:]=v[:,3:]@m.T;out.append(((v,i),t,.01,.78))
+    return out
--- before/src/mathematical_space_visual46.py
+++ after/src/mathematical_space_visual46.py
@@ -0,0 +1,36 @@
+"""첫 실제 GPU 모음에서 납작하게 보인 수학 구조의 시점·선 굵기를 보완합니다."""
+import math
+import numpy as np
+from types import MappingProxyType
+import decade_objects_b04_46 as source
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+from paleo_visual46 import rgb
+KEYS=('klein','cyclide','koch','dragon','voronoi','apollonian','lorenz','rossler','stereographic')
+COLORS=MappingProxyType({k:source.COLORS[k] for k in KEYS})
+FEATURES={'klein':'자가교차를 허용한 클라인 병의 3차원 곡면 몰입 표현'}
+
+def geometry(spec,color,base_parts=None):
+    k=spec.key
+    if k=='cyclide':
+        c,a=map(rgb,source.DATA[k][1:3]);b=_Builder(c)
+        def fn(u,v):
+            p=np.array(((2+.7*math.cos(v))*math.cos(u)-.55,.7*math.sin(v),(2+.7*math.cos(v))*math.sin(u)))
+            return p/(p@p)
+        source.grid(b,fn,(0,math.tau),(0,math.tau),c,a,80,36)
+        parts=_copy_pose(b.finish(),(.6,.4,.2))
+    else:
+        parts=source.geometry(spec,color)
+        poses={'koch':(1.1,0,.1),'dragon':(1.15,.15,-.2),'voronoi':(1.1,.1,.15),'apollonian':(1.,.2,0),'stereographic':(.4,.15,0),'lorenz':(1.25,.1,0)}
+        if k in poses:parts=_copy_pose(parts,poses[k])
+        if k in {'lorenz','rossler','stereographic'}:
+            repaired=[]
+            for (v,i),c,m,r in parts:
+                v=v.copy();v[:,:3]+=v[:,3:]*(.28 if k!='stereographic' else .18)
+                repaired.append(((v,i),c,m,r))
+            parts=repaired
+    xyz=np.concatenate([v[:,:3] for (v,i),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);mid=(lo+hi)/2;s=64/max(hi-lo)
+    out=[]
+    for (v,i),c,m,r in parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-mid)*s;out.append(((v,i),c,m,r))
+    return out
--- before/src/monitor_reads48.py
+++ after/src/monitor_reads48.py
@@ -0,0 +1,55 @@
+"""Reuse unchanged monitor inputs without changing the observation interval."""
+from collections import OrderedDict
+from copy import deepcopy
+from pathlib import Path
+import core
+
+
+def _file_signature(path):
+    path=Path(path)
+    try:info=path.stat()
+    except FileNotFoundError:return (str(path),None)
+    return (str(path),info.st_dev,info.st_ino,info.st_size,info.st_mtime_ns,info.st_ctime_ns)
+
+
+def _title_signature(index_path,cache_path):
+    index_path=Path(index_path);cache_path=Path(cache_path)
+    databases=sorted(index_path.parent.glob('state_*.sqlite'),key=lambda item:str(item))
+    paths=[index_path,cache_path]
+    # Committed renames may still be in WAL while the database writer is open.
+    for path in databases:paths.extend((path,Path(str(path)+'-wal')))
+    return tuple(_file_signature(path) for path in paths)
+
+
+class MonitorReadCache:
+    def __init__(self,max_tails=8):
+        if type(max_tails) is not int or not 1<=max_tails<=32:raise ValueError('Invalid tail cache capacity')
+        self.max_tails=max_tails;self._tails=OrderedDict();self._titles=None
+
+    def titles(self,index_path,cache_path):
+        try:before=_title_signature(index_path,cache_path)
+        except OSError:before=None
+        if before is not None and self._titles is not None and self._titles[0]==before:
+            return deepcopy(self._titles[1])
+        errors=[]
+        value=core.title_catalog(index_path,cache_path,on_error=errors.append)
+        try:after=_title_signature(index_path,cache_path)
+        except OSError:after=None
+        if before is not None and before==after and not errors:self._titles=(before,deepcopy(value))
+        else:self._titles=None
+        return value
+
+    def tail(self,path,max_bytes=core.MAX_TEXT_BYTES,max_records=500):
+        key=(str(Path(path).absolute()),max_bytes,max_records)
+        before=_file_signature(path)
+        entry=self._tails.get(key)
+        if entry is not None and entry[0]==before:
+            self._tails.move_to_end(key)
+            return deepcopy(entry[1])
+        value=core.read_jsonl_tail(path,max_bytes=max_bytes,max_records=max_records)
+        after=_file_signature(path)
+        if before==after:
+            self._tails[key]=(after,deepcopy(value));self._tails.move_to_end(key)
+            while len(self._tails)>self.max_tails:self._tails.popitem(last=False)
+        else:self._tails.pop(key,None)
+        return value
--- before/src/month_topics46.py
+++ after/src/month_topics46.py
@@ -0,0 +1,119 @@
+"""월마다 하나의 통일된 주제. 정해지지 않은 주제를 다른 소재로 대체하지 않습니다."""
+from pathlib import Path
+import json,re,sys,hashlib
+from daily_subjects import identity,MATERIAL_GROUPS,SubjectCatalogError
+
+def root():
+    return Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/daily-subjects'
+
+def editorial_fingerprint(group):
+    """Bind human editorial review to the actual names, features and membership."""
+    from calendar_specials import subject_for_id
+    payload={'title':group['title'],'description':group['description'],'subjects':[]}
+    for key in group['subjects']:
+        spec=subject_for_id(key);payload['subjects'].append({'key':key,'name':spec.name,'feature':spec.feature})
+    return hashlib.sha256(json.dumps(payload,ensure_ascii=False,sort_keys=True).encode('utf-8')).hexdigest()
+
+def classic_groups(folder=None):
+    from calendar_catalog import POOLS
+    from calendar_month46 import MONTH_SUBJECTS
+    folder=Path(folder or root())
+    baseline=folder.parents[1]/'work/10년단위제작_시작백업46/assignments.json'
+    # 보존된 최초 날짜 배정에서 1월의 일반 꽃을 그대로 가져옵니다.
+    jan=[]
+    if baseline.exists():
+        for row in json.loads(baseline.read_bytes())['assignments']:
+            if row['date'].startswith('2026-01') and not row.get('event_kind'):jan.append(row['subject'].removeprefix('builtin:'))
+    if not jan:jan=[spec.key for spec in POOLS['꽃'] if spec.key!='rose']
+    feb=[key for key in MONTH_SUBJECTS if key not in ('bokjumeoni','yut_sticks','bokjori')]
+    return [
+        {'id':'classic_garden_flowers','title':'꽃의 정원','theme_family':'flowers','description':'서로 다른 꽃의 형태와 꽃차례','subjects':jan+feb,'preferred_month':'2026-01'},
+        {'id':'classic_orchard_fruits','title':'과수원의 열매','theme_family':'fruits','description':'과일의 형태와 단면','subjects':[s.key for s in POOLS['열매'] if s.key!='muscat'],'preferred_month':'2026-04'},
+        {'id':'classic_forest_leaves','title':'숲의 잎','description':'서로 다른 식물의 잎 형태','subjects':[s.key for s in POOLS['잎']],'preferred_month':'2026-06'},
+        {'id':'classic_musical_instruments','title':'악기의 소리','description':'현악기·관악기·타악기의 구조','subjects':[s.key for s in POOLS['악기']],'preferred_month':'2026-07'},
+    ]
+
+def load_groups(folder=None):
+    folder=Path(folder or root());groups=classic_groups(folder)
+    for path in sorted((folder/'topic-groups').glob('*.json')):
+        data=json.loads(path.read_bytes())
+        if data.get('schema_version')!=1:raise SubjectCatalogError('주제 파일 버전 오류: '+path.name)
+        groups.extend(data['groups'])
+    # 같은 꽃/과일 분야를 제목만 바꾸어 여러 달의 새 주제로 세지 않습니다.
+    families={group['theme_family']:group for group in groups if group['id'].startswith('classic_') and group.get('theme_family')}
+    merged=[]
+    for group in groups:
+        owner=families.get(group.get('theme_family'))
+        if owner is not None and owner is not group:
+            owner['subjects'].extend(group['subjects'])
+        else:merged.append(group)
+    groups=merged
+    scope_path=folder/'scope.json'
+    if scope_path.exists():
+        scope=json.loads(scope_path.read_bytes())
+        for group in groups:
+            moved=scope.get('relocated_topics',{}).get(group['id'])
+            if moved:group['preferred_month']=moved['to']
+    ids=set();titles=set();members={};result={}
+    from calendar_specials import subject_for_id
+    for source in groups:
+        group=dict(source);key=group['id'];title=identity(group['title'])
+        if not re.fullmatch('[a-z][a-z0-9_]+',key) or key in ids or title in titles:raise SubjectCatalogError('월별 주제 이름·ID 중복: '+key)
+        if not group.get('description'):raise SubjectCatalogError('주제 설명 없음: '+key)
+        ids.add(key);titles.add(title);valid=[];excluded=[]
+        for render_key in group['subjects']:
+            canonical=MATERIAL_GROUPS.get(render_key,render_key)
+            if canonical!=render_key:excluded.append(render_key);continue
+            subject_for_id(render_key)
+            if render_key in members:raise SubjectCatalogError('주제 사이의 소재 중복: '+render_key+' / '+members[render_key]+' / '+key)
+            members[render_key]=key;valid.append(render_key)
+        if len(valid)!=len(set(valid)):raise SubjectCatalogError('주제 안의 같은 소재 반복: '+key)
+        group['subjects']=valid;group['excluded_duplicates']=excluded;result[key]=group
+    return result
+
+def validate_topic_assignments(groups,plan,index):
+    """정의된 주제의 소속을 검사합니다. 정의 자체의 의미 검토를 대신하지 않습니다."""
+    owners={};titles={};ordinary=0;festive=0
+    scope_file=root()/'scope.json'
+    separate=scope_file.exists() and json.loads(scope_file.read_bytes()).get('special_layout')=='separate'
+    review_file=root()/'monthly-editorial-reviews.json'
+    reviews=json.loads(review_file.read_bytes()).get('groups',{}) if review_file.exists() else {}
+    for month,row in plan['months'].items():
+        group_id=row.get('group_id')
+        if not group_id:continue
+        if group_id not in groups:raise SubjectCatalogError('등록되지 않은 월별 주제: '+group_id)
+        reviewed=reviews.get(group_id)
+        if reviewed and reviewed.get('status')=='reviewed' and reviewed.get('fingerprint')!=editorial_fingerprint(groups[group_id]):
+            raise SubjectCatalogError('검토 후 월별 소재 이름·설명·구성이 변경됨: '+group_id)
+        if group_id in owners:raise SubjectCatalogError('다른 달에 같은 주제 반복: '+month+' / '+owners[group_id])
+        title=identity(groups[group_id]['title'])
+        if title in titles:raise SubjectCatalogError('다른 달에 같은 주제 제목 반복')
+        owners[group_id]=month;titles[title]=month
+    # Check planned dates too, before any new artwork is rendered or saved.
+    # A festival must never silently replace a monthly subject in separate mode.
+    for day,intent in plan['days'].items():
+        group_id=plan['months'][day[:7]].get('group_id')
+        if intent.get('topic_id')!=group_id:raise SubjectCatalogError('계획 날짜의 월별 주제 불일치: '+day)
+        if separate and (intent.get('event_kind') or intent.get('festival_exception')):
+            raise SubjectCatalogError('지역 특집을 일반 월별 달력에 배정할 수 없습니다: '+day)
+        key=intent.get('render_key')
+        if key and not intent.get('event_kind') and (not group_id or key not in groups[group_id]['subjects']):
+            raise SubjectCatalogError('계획에 그 달 주제와 다른 소재가 포함됨: '+day+' / '+key)
+    for day,row in index.items():
+        if row.get('status')!='prepared':continue
+        if separate and (row.get('event_kind') or row.get('festival_exception')):
+            raise SubjectCatalogError('일반 월별 달력에 지역 특집이 섞임: '+day)
+        month=day[:7];assigned=plan['months'][month];group_id=assigned.get('group_id')
+        if not group_id:raise SubjectCatalogError('주제 없이 준비 완료로 표시된 날짜: '+day)
+        if row.get('topic_id')!=group_id:raise SubjectCatalogError('날짜와 월의 주제 불일치: '+day)
+        render_key=row['subject']['render_key']
+        intent=plan['days'][day]
+        if render_key!=intent.get('render_key') or row.get('event_kind')!=intent.get('event_kind'):
+            raise SubjectCatalogError('계획된 날짜의 소재와 불일치: '+day)
+        if row.get('event_kind'):
+            if row['event_kind'] not in row['subject'].get('event_kinds',[]):raise SubjectCatalogError('검토되지 않은 행사 예외: '+day)
+            festive+=1
+        else:
+            if render_key not in groups[group_id]['subjects']:raise SubjectCatalogError('그 달 주제와 다른 소재: '+day+' / '+render_key)
+            ordinary+=1
+    return {'ordinary_days':ordinary,'festival_exception_days':festive,'planned_months':len(owners),'total_months':len(plan['months'])}
--- before/src/motion_label.py
+++ after/src/motion_label.py
@@ -1,59 +1,60 @@
-"""같은 논리 크기의 최신 모션 이미지를 부모 재배치 없이 표시합니다."""
-from PySide6.QtGui import QIcon, QPainter
-from PySide6.QtWidgets import QLabel, QStyle
-
-
-class MotionImageLabel(QLabel):
-    """최신 이미지 한 개를 보관하고 크기·DPR 변경 때만 기본 크기 힌트를 갱신합니다."""
-    def __init__(self, *args, **kwargs):
-        super().__init__(*args, **kwargs)
-        self._motion_icon = None
-        self._motion_size = None
-        self._motion_geometry = None
-
-    def setPixmap(self, pixmap):
-        logical = pixmap.deviceIndependentSize()
-        geometry = (logical.width(), logical.height(), pixmap.devicePixelRatioF())
-        self._motion_icon = QIcon(pixmap)
-        self._motion_size = logical.toSize()
-        if self._motion_geometry != geometry:
-            self._motion_geometry = geometry
-            super().setPixmap(pixmap)
-        else:
-            self.update()
-
-    def pixmap(self):
-        if self._motion_icon is None:
-            return super().pixmap()
-        # 현재 Qt QLabel과 같이 논리 크기의 QIcon 표본을 반환합니다.
-        return self._motion_icon.pixmap(self._motion_size)
-
-    def setText(self, text):
-        # 현재 Qt의 같은 문자열 no-op 계약도 그대로 보존합니다.
-        if text != super().text():
-            self._motion_icon = None
-            self._motion_size = None
-            self._motion_geometry = None
-        super().setText(text)
-
-    def clear(self):
-        self._motion_icon = None
-        self._motion_size = None
-        self._motion_geometry = None
-        super().clear()
-
-    def paintEvent(self, event):
-        if self._motion_icon is None or self._motion_icon.isNull():
-            return super().paintEvent(event)
-        painter = QPainter(self)
-        try:
-            self.drawFrame(painter)
-            rect = self.contentsRect()
-            margin = self.margin()
-            rect.adjust(margin, margin, -margin, -margin)
-            alignment = QStyle.visualAlignment(self.layoutDirection(), self.alignment())
-            mode = QIcon.Mode.Normal if self.isEnabled() else QIcon.Mode.Disabled
-            image = self._motion_icon.pixmap(self._motion_size, self.devicePixelRatioF(), mode)
-            self.style().drawItemPixmap(painter, rect, alignment.value, image)
-        finally:
-            painter.end()
+"""같은 논리 크기의 최신 모션 이미지를 부모 재배치 없이 표시합니다."""
+from PySide6.QtGui import QIcon, QPainter
+from PySide6.QtWidgets import QLabel, QStyle
+from emoji_widgets47 import EmojiLabel as QLabel
+
+
+class MotionImageLabel(QLabel):
+    """최신 이미지 한 개를 보관하고 크기·DPR 변경 때만 기본 크기 힌트를 갱신합니다."""
+    def __init__(self, *args, **kwargs):
+        super().__init__(*args, **kwargs)
+        self._motion_icon = None
+        self._motion_size = None
+        self._motion_geometry = None
+
+    def setPixmap(self, pixmap):
+        logical = pixmap.deviceIndependentSize()
+        geometry = (logical.width(), logical.height(), pixmap.devicePixelRatioF())
+        self._motion_icon = QIcon(pixmap)
+        self._motion_size = logical.toSize()
+        if self._motion_geometry != geometry:
+            self._motion_geometry = geometry
+            super().setPixmap(pixmap)
+        else:
+            self.update()
+
+    def pixmap(self):
+        if self._motion_icon is None:
+            return super().pixmap()
+        # 현재 Qt QLabel과 같이 논리 크기의 QIcon 표본을 반환합니다.
+        return self._motion_icon.pixmap(self._motion_size)
+
+    def setText(self, text):
+        # 현재 Qt의 같은 문자열 no-op 계약도 그대로 보존합니다.
+        if text != super().text():
+            self._motion_icon = None
+            self._motion_size = None
+            self._motion_geometry = None
+        super().setText(text)
+
+    def clear(self):
+        self._motion_icon = None
+        self._motion_size = None
+        self._motion_geometry = None
+        super().clear()
+
+    def paintEvent(self, event):
+        if self._motion_icon is None or self._motion_icon.isNull():
+            return super().paintEvent(event)
+        painter = QPainter(self)
+        try:
+            self.drawFrame(painter)
+            rect = self.contentsRect()
+            margin = self.margin()
+            rect.adjust(margin, margin, -margin, -margin)
+            alignment = QStyle.visualAlignment(self.layoutDirection(), self.alignment())
+            mode = QIcon.Mode.Normal if self.isEnabled() else QIcon.Mode.Disabled
+            image = self._motion_icon.pixmap(self._motion_size, self.devicePixelRatioF(), mode)
+            self.style().drawItemPixmap(painter, rect, alignment.value, image)
+        finally:
+            painter.end()
--- before/src/motion_timing48.py
+++ after/src/motion_timing48.py
@@ -0,0 +1,8 @@
+"""UI animation pacing targets; this is not a monitor presentation measurement."""
+QUALITY_FPS={'eco':30,'balanced':60,'high':120}
+
+def target_fps(quality):
+    return QUALITY_FPS.get(quality,60) if isinstance(quality,str) else 60
+
+def frame_interval(quality):
+    return max(1,round(1000/target_fps(quality)))
--- before/src/motion_widgets48.py
+++ after/src/motion_widgets48.py
@@ -0,0 +1,63 @@
+"""Small event-driven brand animation; no artwork or background GPU work."""
+import math,time
+from PySide6.QtCore import Qt,QTimer,QPointF,QRectF
+from PySide6.QtGui import QPainter,QColor,QPolygonF,QLinearGradient,QPixmap,QIcon,QPen,QPainterPath
+from PySide6.QtWidgets import QWidget
+from theme import colors
+from motion_timing48 import frame_interval
+
+class MotionLogo(QWidget):
+    def __init__(self,size=44,parent=None):
+        super().__init__(parent);self.setFixedSize(size,size);self.reduced=False
+        self.started=time.monotonic();self.timer=QTimer(self);self.timer.setTimerType(Qt.TimerType.PreciseTimer);self.timer.setInterval(frame_interval('balanced'))
+        self.timer.timeout.connect(self.update);self.setAccessibleName('Codex Orbit')
+    def set_quality(self,quality):
+        interval=frame_interval(quality)
+        if self.timer.interval()!=interval:self.timer.setInterval(interval)
+    def set_reduced_motion(self,value):
+        if self.reduced==bool(value):return
+        self.reduced=bool(value)
+        if self.isVisible() and not self.reduced:self.timer.start()
+        else:self.timer.stop()
+        self.update()
+    def showEvent(self,event):
+        super().showEvent(event)
+        if not self.reduced:self.timer.start()
+    def hideEvent(self,event):self.timer.stop();super().hideEvent(event)
+    def paintEvent(self,event):
+        p=QPainter(self)
+        try:
+            p.setRenderHint(QPainter.RenderHint.Antialiasing)
+            p.scale(self.width()/48,self.height()/48)
+            phase=0 if self.reduced else time.monotonic()-self.started
+            p.translate(0,math.sin(phase*1.5)*1.4)
+            accent=QColor(colors()['accent']);p.setPen(Qt.PenStyle.NoPen)
+            facets=[([(24,7),(40,16),(24,25),(8,16)],1.25),
+                    ([(8,19),(22,27),(22,42),(8,34)],.65),
+                    ([(26,27),(40,19),(40,34),(26,42)],1.0)]
+            for points,strength in facets:
+                gradient=QLinearGradient(0,7,40,42)
+                gradient.setColorAt(0,accent.lighter(round(110+30*strength)))
+                gradient.setColorAt(1,accent.darker(round(100/strength)))
+                p.setBrush(gradient);p.drawPolygon(QPolygonF([QPointF(*v) for v in points]))
+        finally:p.end()
+
+def navigation_icon(kind,color):
+    pixmap=QPixmap(48,48);pixmap.fill(Qt.GlobalColor.transparent);p=QPainter(pixmap)
+    try:
+        p.setRenderHint(QPainter.RenderHint.Antialiasing);p.scale(2,2)
+        p.setPen(QPen(QColor(color),1.7,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap,Qt.PenJoinStyle.RoundJoin))
+        p.setBrush(Qt.BrushStyle.NoBrush)
+        if kind=='usage':
+            p.drawArc(QRectF(3,3,18,18),0,180*16);p.drawLine(QPointF(12,12),QPointF(17,6))
+            p.drawLine(QPointF(4,18),QPointF(20,18))
+        elif kind=='bookmark':
+            path=QPainterPath();path.moveTo(6,3);path.lineTo(18,3);path.lineTo(18,21);path.lineTo(12,16);path.lineTo(6,21);path.closeSubpath();p.drawPath(path)
+        elif kind=='center':
+            path=QPainterPath();path.moveTo(4,17);path.cubicTo(9,12,4,5,12,4);path.cubicTo(20,5,15,12,20,17);path.closeSubpath();p.drawPath(path);p.drawArc(QRectF(9,18,6,4),180*16,180*16)
+        elif kind=='all':
+            for x,y in ((4,4),(14,4),(4,14),(14,14)):p.drawRoundedRect(QRectF(x,y,6,6),1.5,1.5)
+        else:
+            for y in (5,12,19):p.drawLine(QPointF(8,y),QPointF(21,y));p.drawEllipse(QPointF(3,y),.8,.8)
+    finally:p.end()
+    return QIcon(pixmap)
--- before/src/nature_b04_visual46.py
+++ after/src/nature_b04_visual46.py
@@ -0,0 +1,381 @@
+"""Work-only b04 visual overlay. Frozen source and registry remain unchanged.
+
+Per-subject material palettes; sedimentary structures use differing observation
+cuts rather than uniformly extruded stacks. GPU appearance remains unreviewed.
+"""
+import math
+from types import MappingProxyType
+import numpy as np
+import decade_nature_b04_46 as B
+
+REVISION='46.b04.contrast.1'
+# Order: dominant material, companion material, lit surface, deep recess.
+# These are authored material/illumination choices, never hashes or random hue.
+ICE_PALETTES=[
+('138CA8','214B84','DCEBE6','142F4B'), # clear hanging ice, cool shade
+('A7C9C4','637B9D','F3ECD9','253746'), # feathery dawn frost
+('8B9EB6','36546C','DADACF','243C52'), # wind-compacted gray rime
+('649D91','305F5B','C6DAD2','183D38'), # clear glazed brown twig
+('A5C5D3','695844','E3E4CD','263D4F'), # dirty soil-lifted needles
+('C9C0A4','635547','F2EAD5','3E434D'), # fine ivory hair on dead wood
+('96B6B8','5A6A92','E1E1CF','253D55'), # brine-surface frost rosettes
+('279DA8','1A4871','B3DAD0','102D4B'), # saline underwater tube
+('7399A9','304E72','D6D7C7','1B374B'), # rolled cream pancake rims
+('9AA6CA','41628F','DEDCE5','1C3551'), # suspended lavender spicules
+('4B8A95','264C60','B4D1C5','143A4D'), # thin transparent gray-green ice
+('7EAEAD','49678F','DDE7CE','213D58'), # alternating overlapping blue slabs
+('518BA4','354C7A','DAE1D9','193552'), # angular pressure ridge
+('8C9AB4','5D5B86','DDDCE5','27394D'), # violet evening hummock
+('6FAD9E','295E6C','D0DCC2','193F46'), # green lake ice disc
+('729FB9','4A577D','E0E0D8','203A53'), # shoreline shards
+('6C91B2','2E4E7B','D5DEC9','172F4B'), # bubbles in dark blue lake ice
+('A9C0B1','566E70','E6E5CD','2D4550'), # thawing candled ice
+('337DA9','1E426D','BBD7D5','102B4B'), # deep crevasse blues
+('83ADB4','496990','ECE9DC','1E3655'), # sunlit glacial seracs
+('258A9B','254677','C5DBCB','0E2C44'), # water-eroded moulin
+('9DB1BA','4B658C','E2DFD1','2B3C53'), # dirty banded glacier
+('5C9A9A','364F64','CCD5BA','172F3C'), # sediment in green glacial surface
+('89A9C3','3F5790','E2E2DF','182F50'), # blue-violet iceberg
+('89BBA9','396D76','E0DDC8','1B4048'), # spring overflow icing
+('6B9B9C','745341','B7CFC2','243D3C'), # earth-cored pingo
+('507F91','765746','B9C6BA','203D48'), # exposed wedge ice in brown soil
+('91AFA0','5D4D39','CDD2B4','2D413C'), # peat mound, pale frozen core
+('A4BACA','5D709A','EEE6CF','2C405C'), # alpine sunlit penitentes
+('C4CAB3','788C99','E9E5CE','35455B'), # wind polished snow under low sun
+('C3B9CC','6A7796','EDE3D4','35445A'), # rolled snow, purple cavity shade
+]
+SED_PALETTES=[
+('B94938','7A363B','E6B483','3A2531'), # red-bed sandstone
+('B6B8AC','647774','E6DDC5','293D3D'), # gray-green trough sandstone
+('D9B069','A34C39','F0DFC0','503B34'), # alternating tidal sands
+('9F9B83','464951','DCD7BB','222D37'), # graded greywacke
+('D7CFB2','343F49','EFE8CC','202B35'), # pale/dark annual couplets
+('D1B490','3B4B54','E3D7BB','202F37'), # mud drapes in pale sand
+('BBBC9A','53665F','EBE7CE','273C38'), # sand lenses in green mud
+('A37A89','4C536A','E7D8C8','2B3449'), # purple gray wavy siltstone
+('CF7950','873E30','E4B585','402A27'), # current ripples red sand
+('D4C5A1','7D8E81','F0E7CD','3E4D4E'), # wave ripples pale carbonate sand
+('8FAD9E','4B726D','D0D7BA','244648'), # interlaced tidal mud ripples
+('A65437','653A33','D09961','342A2A'), # cracked rusty mud
+('9A949E','494F63','D2CBD0','293649'), # submerged purple-gray mud
+('AC8267','65514B','DCC1A1','3D302D'), # rain impressions wet clay
+('ABBAB1','52796F','D9E2CF','284D45'), # pale green flute sole
+('B3A5B8','625C7B','E0D8DB','34344B'), # grooved violet siltstone
+('BBA66F','625D45','E0D3A7','36382F'), # dragged quartz clast in sand
+('D1BE92','43515B','E6DEBD','26343F'), # pale loaded sand, dark mud
+('AFBAB1','725567','DBDFCE','3F344A'), # flames of purple shale
+('CDB9A0','63556B','ECE3CC','302B41'), # isolated cream sand pillows
+('B77C53','414B4F','E4C199','25363B'), # crumpled fine turbidites
+('8F9F86','563A40','D4D4B4','312B37'), # slump green sediment/red clay
+('CCB79C','7C716F','E5D8BF','3E4249'), # dish carbonate-rich sandstone
+('9C8B72','434F51','D4C7A4','243538'), # bleached water escape column
+('B2A57D','738D83','E2D2A2','364A47'), # sand boil with damp green rim
+('9D8D7D','4B5D62','D5D1BA','273E43'), # dark slate and pale quartz pebbles
+('A56B52','536A6A','D6B58C','2D4143'), # torn shale chips in red sand
+('E2D8B9','9A8B70','F3ECD8','544C3C'), # white calcitic ooids
+('75967A','A47B50','D5CE9D','314A40'), # microbial dark green carbonate
+('C9C2AD','55505D','E5E0CB','2B2B37'), # gray limestone dissolution seam
+('D5BEA0','A64A31','F0DCC0','64372F'), # iron oxide diffusion bands
+]
+HOME_PALETTES=[
+('91A354','544B2F','D9C892','25382B'),('BBA55C','69604A','E6D7A8','393B30'),
+('CEC8AD','6C755F','ECE9CD','394A3B'),('B5AA76','6F5B3F','DBD0A7','3C402E'),
+('BB4F35','784335','E9A16C','492E2D'),('D8B7A0','7C6A5C','EFE1C4','3A3F3D'),
+('C6CFC0','5D6871','ECEFE0','293C48'),('7D9C78','5E5344','CFD4B4','30463C'),
+('818658','485E4D','C4B386','263D3C'),('B7A8A0','6D6B70','DEDBCA','46424B'),
+('8D7653','526B45','C4B780','2F4232'),('8C8C5A','5C583C','C3C29A','2B3D36'),
+('A38862','51534A','D7C7A0','283B33'),('D2B397','8B6650','EDDBC0','44382E'),
+('929180','5D594B','C9C4A3','2C3E3A'),('879F7B','665747','C8C09C','2D4441'),
+('A99C7A','6A6859','D2C6A6','393F36'),('AA7962','5E5345','D6B895','343A32'),
+('B0583C','765945','D39A70','49312E'),('8D9072','5A6C52','CFD4AE','344A39'),
+('D9AF3D','805728','F0D58A','4A371F'),('9C9D95','545F65','DFDDD0','303C45'),
+('B0ADA5','666C73','E4DFD2','39424D'),('C1AA8E','756B60','E0D3BC','47423C'),
+('9B5C42','5E4A43','D4A177','3B3030'),('8D876D','655547','C7BEA0','2F3E34'),
+('A0D8D1','526F7A','E1F0E0','253D4A'),('C0CBC6','5C7181','F0EDDC','2B4051'),
+('B7D6BD','685949','E1EBD6','34453F'),('9B9D8C','4F666C','DBD2B5','2E4147'),
+('CAB88D','8F9A76','E7D9B2','3D5146'),
+]
+WEATHER_PALETTES=[
+('E94542','396FA9','E4E6D0','152B43'),('E0AD46','667FAD','E0E7DA','1D3653'),
+('DC793D','79527D','ECC482','293748'),('8D5CB7','3E6995','DDD8D5','172F46'),
+('EBAD47','5A6CB5','E8DDAF','25364B'),('4EC8E8','306DAA','D8F2ED','15344D'),
+('C5455E','713D92','EAA36B','273050'),('3A8CE0','5363AD','9FDCDC','1D3250'),
+('D65378','714A9A','ECAFA0','23364E'),('45B5CE','6453B1','D6E6D3','263A4D'),
+('57B392','7051A0','D1D5BC','163F43'),('E9AE5C','5B6485','F0D9A4','25374D'),
+('61C48B','657BA4','DDE1B5','1A3D4E'),('CC8D6E','5F7397','E1CAB5','354153'),
+('B3D1D1','63889F','EDF0DD','243E51'),('CB7E96','5F709C','E3B8BD','303A5E'),
+('6781AB','3A526F','C2D0D4','213447'),('579FAF','386B97','D8E2D7','203D4F'),
+('CB9B65','92654E','E1CC9D','543D34'),('668EAD','37547F','C6D8D2','1A344A'),
+('A58C67','5D7187','D7C49D','334453'),('6A7F9B','425373','C0D1D5','25344C'),
+('B9889E','7B5D97','DBB9A8','3D3B5A'),('9DAFB8','566D99','E4DFCE','293B53'),
+('92BBC6','4C709E','DDE2D5','273D56'),('ACBFC5','6579A0','E4E5D7','30465D'),
+('7393B6','456085','CEDCD4','263D52'),('A9C5C2','7285B4','EEE9D6','2D455E'),
+('A3C1C7','5A89B6','EBE9D4','304A62'),('539BB1','397598','D2E5DD','274455'),
+('A8BACA','6C7C9D','E7E4D6','30415A'),
+]
+PALETTES={}
+for (_,rows,_),palettes in zip(B.TABLES,[WEATHER_PALETTES,ICE_PALETTES,SED_PALETTES,HOME_PALETTES]):
+    if len(rows)!=len(palettes):raise ValueError('Unspecified per-key palette')
+    PALETTES.update({r[0]:tuple('#'+h for h in pal) for r,pal in zip(rows,palettes)})
+COLORS=MappingProxyType({k:p[0] for k,p in PALETTES.items()})
+
+def materials(key,parts):
+    fam,_=B.RECIPES[key];p,q,l,d=map(B.rgb,PALETTES[key])
+    # Explicit roles preserve real water, organic matter, clay, ice and cavities.
+    roles={B.SAND:p,B.BROWN:q,B.GOLD:l,B.ORANGE:p,B.RED:q,B.DARK:d}
+    if fam=='ice':roles.update({B.CYAN:p,B.BLUE:q,B.WHITE:l,B.SNOW:l,B.NAVY:d,B.GREEN:B.rgb('#637C4D'),B.BROWN:B.rgb('#665144'),B.ORANGE:B.rgb('#B27D5D')})
+    elif fam=='sediment':roles.update({B.GREEN:p,B.WHITE:l,B.NAVY:d,B.BLUE:B.rgb('#739798'),B.CYAN:B.rgb('#9BB5AF')})
+    elif fam=='architecture':roles.update({B.WHITE:l,B.GREEN:B.rgb('#587B4B'),B.NAVY:B.rgb('#23474E'),B.BLUE:B.rgb('#37718F'),B.CYAN:B.rgb('#DADDC2')})
+    else:roles.update({B.CYAN:p,B.BLUE:q,B.WHITE:l,B.NAVY:d,B.PURPLE:B.rgb('#8C5C9C')})
+    return [(mesh,roles.get(tuple(t),tuple(t)),metal,rough) for mesh,t,metal,rough in parts]
+
+def normalize(parts):
+    xyz=np.concatenate([m[0][:,:3] for m,*_ in parts]);lo=xyz.min(0);hi=xyz.max(0);scale=62/max(hi-lo)
+    out=[]
+    for (v,ix),c,m,r in parts:
+        v=v.copy();v[:,:3]=(v[:,:3]-(lo+hi)*.5)*scale;out.append(((v,ix),c,m,r))
+    return out
+
+def poly(s,pts,c,thick=2):s.fin(pts,thick,c)
+def stone_base(s,c=B.BROWN):
+    poly(s,[(-27,-21,0),(-23,-27,0),(13,-27,0),(28,-17,0),(26,-13,0),(-19,-15,0)],c,11)
+
+SEDIMENT_FORMS={'planar','trough','herringbone','graded','varves','flaser','lenses','wavy','current','wave','interference','convolute','slump','dish','escape','stylolite','ripup','imbrication'}
+ICE_FORMS={'ridge','shove','candle','penitentes','brinicle','flower','moulin','bubbles','wedge','roller'}
+WEATHER_FORMS={'venus','elves','elmo','gust'}
+
+def sediment(s,f):
+    if f=='planar':
+        # Two intersecting broken sandstone faces expose truncation of foresets.
+        for j in range(9):
+            y=-24+j*5.2
+            poly(s,[(-27,y,4),(4,y+11,4),(4,y+7,4),(-27,y-4,4)],B.RED if j%3 else B.SAND,7)
+            poly(s,[(4,y+11,4),(27,y+2,-13),(27,y-2,-13),(4,y+7,4)],B.BROWN if j%2 else B.SAND,1)
+        poly(s,[(-29,22,3),(4,27,4),(28,13,-13),(7,12,-14)],B.SAND,1)
+    elif f=='trough':
+        # Open spoon-shaped scour, oblique 3D nested concave laminae.
+        for j in range(9):
+            h=-22+j*4.9;r=25-j*.9
+            pts=[(r*math.cos(a),h+9*math.sin(a)**2,16*math.sin(a)) for a in np.linspace(.12,math.pi*1.94,86)]
+            s.rod(pts,1.2,B.WHITE if j%3==0 else B.BLUE)
+        B.tilt(s,.40)
+    elif f=='herringbone':
+        # Upright tidal slab broken diagonally, opposing sets of foresets.
+        stone_base(s,B.BROWN)
+        for j in range(4):
+            y=-16+j*11
+            for x in range(-22,23,7):
+                xx=x+(7 if j%2 else -7);s.rod([(x,y,12),(xx,y+8,12)],1.25,B.RED if j%2 else B.SAND)
+            s.rod([(-25,y,12),(24-j*3,y,12)],.8,B.WHITE)
+        for z in [-2,5]:s.rod([(-25,-17,z),(-25,27,z)],1,B.BROWN)
+    elif f=='graded':
+        # Single tilted sediment core with coarse basal clasts to fine cap.
+        for j in range(16):
+            y=-27+j*3.5;r=3.8-j*.19
+            for a in np.linspace(0,math.tau,8+j,endpoint=False):
+                rr=10 if j<12 else 9;s.ell((rr*math.cos(a),y,rr*math.sin(a)),(r,r*.8,r),B.DARK if j%4==0 else B.SAND)
+        for j in range(4):B.loop(s,(0,17+j*3,0),11,11,.8,B.BROWN,plane='xz')
+        # lean of a recovered core; no extra display stand.
+        for (v,ix),*rest in s.parts:
+            v[:,0]+=v[:,1]*.18
+    elif f=='varves':
+        # A split fan of annual laminae retains a black shale fold behind it.
+        for j in range(25):
+            y=-23+j*1.8;right=15+6*math.sin(j*.17)
+            poly(s,[(-22,y,0),(right,y+4,0),(right+2,y+5.4,0),(-22,y+1.3,0)],B.SAND if j%2 else B.DARK,7)
+        for j in range(9):s.rod([(14,-19+j*4,10),(23,-16+j*4,10),(28,-9+j*4,7)],.7,B.WHITE if j%2 else B.BROWN)
+    elif f=='flaser':
+        # A close tidal sand-ripple cross section with thin discontinuous mud caps.
+        for j in range(4):
+            y=-22+j*12
+            poly(s,[(-27,y,0),(-17,y+8,0),(-2,y+3,0),(10,y+10,0),(26,y+2,0),(27,y-2,0),(-27,y-3,0)],B.SAND,11)
+            for x,xx in [(-20,-9),(3,16)]:s.rod([(x,y+6,12),(x+5,y+5,12),(xx,y+4,12)],.9,B.DARK)
+        B.tilt(s,-.12)
+    elif f=='lenses':
+        # One torn dark mudstone flake containing just two isolated pale lenses.
+        poly(s,[(-27,-17,0),(-21,23,0),(0,28,0),(28,12,0),(22,-23,0),(-10,-27,0)],B.BROWN,6)
+        s.ell((-10,9,7),(13,3.6,1.5),B.SAND,angle=.25)
+        s.ell((11,-12,7),(9,2.6,1.5),B.WHITE,angle=.25)
+        for x,y in [(-20,-15),(15,15),(-2,22)]:s.rod([(x,y,7),(x+6,y+2,7)],.45,B.DARK)
+    elif f=='wavy':
+        # Broken curled flagstone, three waves continuing over the top edge.
+        for j in range(12):
+            s.rod([(x,-22+j*4+3*math.sin(x*.23),5+3*math.cos(x*.08)) for x in np.linspace(-27,27,65)],1.15,B.SAND if j%2 else B.BROWN)
+        for j in range(5):s.rod([(x,24+3*math.sin(x*.23),5-j*3) for x in np.linspace(-27,27,55)],.7,B.WHITE if j%2 else B.BROWN)
+        B.tilt(s,.20)
+    elif f=='current':
+        # Five asymmetrical dune cross sections seen along the flow direction.
+        for j in range(5):
+            x=-26+j*11
+            poly(s,[(x,-8,-16),(x+8,5,-16),(x+10,-8,-16)],B.SAND,2)
+            for z in [-10,0,10,18]:s.rod([(x,-8,z),(x+8,5,z),(x+10,-8,z)],.65,B.ORANGE)
+            poly(s,[(x,-8,-16),(x+8,5,-16),(x+8,5,18),(x,-8,18)],B.SAND,1)
+        B.tilt(s,.45)
+    elif f=='wave':
+        # Eroded oval beach slab with symmetrical wave crests, oblique axis.
+        def fn(u,v):
+            a=(u-.5)*math.pi;r=4+21*math.cos(a);z=-21+42*u;x=(-1+2*v)*r
+            return (x,3.8*math.sin(z*.66),z)
+        B.surface(s,fn,65,31,B.WHITE);B.tilt(s,.8)
+        for z in [-14,-5,4,13]:s.rod([(-15,4*math.sin(z*.66)+.3,z),(15,4*math.sin(z*.66)+.3,z)],.4,B.BLUE)
+    elif f=='interference':
+        # Two crossing crest directions meet in a diamond tidal fragment.
+        def fn(u,v):
+            x=-25+50*u;z=(-1+2*v)*(26-abs(x)*.65)
+            return x,2.8*math.sin((x+z)*.5)+2.8*math.sin((x-z)*.5),z
+        B.surface(s,fn,57,51,B.GREEN);B.tilt(s,.75)
+    elif f=='convolute':
+        # Isolated mushroom-shaped overturned fold, sliced through a small core.
+        for j in range(9):
+            r=4+j*1.7
+            pts=[(r*math.cos(a),6+r*.8*math.sin(a),0) for a in np.linspace(-.2,math.pi*1.27,70)]
+            pts.extend([(-r*.6,-14,1),(-r*.35,-27,2)])
+            s.rod(pts,.95,B.BROWN if j%2 else B.SAND)
+        for j in range(4):s.rod([(-17,-25+j*3,0),(16,-25+j*3,0)],.6,B.WHITE)
+    elif f=='slump':
+        # Entire detached slump package curls into a sideways recumbent roll.
+        for j in range(10):
+            r=9+j*1.45
+            pts=[(r*math.cos(a)+4,r*.7*math.sin(a)-1,5*math.sin(a*.5)) for a in np.linspace(-math.pi*.7,math.pi*1.1,100)]
+            pts.insert(0,(-29,-24+j*1.8,0));s.rod(pts,.85,B.GREEN if j%2 else B.RED)
+        poly(s,[(-29,-25,0),(-28,-30,0),(21,-26,0),(19,-22,0)],B.BROWN,9)
+    elif f=='dish':
+        # Triangular fresh fracture showing discontinuous nested dish pockets.
+        for j in range(5):
+            y=-25+j*11;w=26-j*3.8
+            for off in [-w*.4,w*.4]:s.rod([(off-w*.55,y+5,0),(off,y,1),(off+w*.55,y+5,0)],1.4,B.SAND)
+        for j in range(3):s.rod([(-20+j*14,-27,0),(-15+j*12,-13,0)],.5,B.BROWN)
+    elif f=='escape':
+        # One bleached conduit fans into several fingers through a dark core.
+        for j in range(11):
+            y=-26+j*5
+            s.rod([(-17,y,0),(-3,y+1,0),(17,y+2,0)],1.4,B.BROWN if j%2 else B.SAND)
+        s.rod([(-3,-28,3),(-1,-10,3),(1,8,3),(0,26,3)],3,B.WHITE)
+        for x,y in [(-11,18),(12,25),(-12,2)]:s.rod([(0,y-12,3),(x,y,3)],1.4,B.WHITE)
+    elif f=='stylolite':
+        # A single limestone hand specimen retains the irregular pressure seam.
+        poly(s,[(-27,-20,0),(-25,17,0),(-9,27,0),(25,19,0),(29,-15,0),(8,-26,0)],B.WHITE,9)
+        s.rod([(-26+j,math.sin(j*.7)*2+math.sin(j*2.4)*1.7,10) for j in range(54)],.75,B.DARK)
+        for j in range(7):s.rod([(-20+j*7,0,10),(-19+j*7,5+(j%3)*2,10)],.55,B.BROWN)
+        s.rod([(25,0,9),(25,-1,-8)],.6,B.DARK)
+    elif f=='ripup':
+        poly(s,[(-27,-20,0),(-20,4,0),(22,10,0),(28,-18,0),(10,-27,0)],B.ORANGE,9)
+        for x,y,a in [(-15,-10,.7),(3,-2,-.6),(15,-13,.2),(-9,9,-.3)]:
+            poly(s,[(x-7,y-1,11),(x-2,y+4,11),(x+8,y+1,11),(x+3,y-3,11)],B.BROWN,1)
+        s.rod([(-27,-22,10),(27,-19,10)],.7,B.SAND)
+    elif f=='imbrication':
+        # Side-on bank exposes overlapping inclined flat pebbles in one channel.
+        for j in range(9):
+            x=-28+j*6.5;s.ell((x,-8+j*.7,0),(8,2.2,10),B.DARK if j%3 else B.WHITE,angle=.65)
+            s.rod([(x-4,-11+j*.7,8),(x+4,-5+j*.7,8)],.45,B.SAND)
+        for z in [-8,8]:s.rod([(-30,-18,z),(27,-13,z)],1,B.BROWN)
+    else:raise KeyError(f)
+
+def ice(s,f):
+    if f=='ridge':
+        for x,y,z,h,a in [(-23,-14,0,19,-.6),(-10,-5,-4,27,.3),(4,-2,0,35,-.2),(16,-11,2,25,.6),(26,-18,0,12,-.4)]:
+            poly(s,[(x-6,y,z),(x-4,y+h,z),(x+1,y+h+3,z),(x+7,y+2,z)],B.WHITE if x<0 else B.CYAN,3)
+            s.rod([(x-2,y+3,z+4),(x-1,y+h-2,z+4)],.5,B.BLUE)
+        B.tilt(s,.12)
+    elif f=='shove':
+        # Wide inclined lake-ice fan and one thick foreground broken sheet.
+        for j in range(11):
+            a=-.7+j*.12;x=-21+j*4
+            poly(s,[(x-7,-22,-6),(x+13,1+j%3*5,-9),(x+21,5+j%3*5,-7),(x+3,-22,0)],B.WHITE if j%3 else B.CYAN,1.2)
+        poly(s,[(-29,-24,9),(-10,-7,9),(17,-11,9),(27,-25,9)],B.CYAN,2)
+    elif f=='candle':
+        # One thawed ice chunk separates into a comb of unequal prism columns.
+        for j in range(13):
+            x=-20+j*3.4;h=23+(j*7)%27
+            s.cone((x,-25,0),2.1,h,B.WHITE if j%3 else B.CYAN,5,angle=(j-6)*.015)
+        for j in range(5):s.ell((-16+j*8,-25,8),(3,1.2,3),B.BLUE)
+    elif f=='penitentes':
+        # Three dominant eroded snow blades with narrow troughs, not 21 cones.
+        for x,h,w in [(-19,27,7),(0,55,11),(21,37,8)]:
+            poly(s,[(x-w,-26,0),(x-2,-26+h,0),(x+1,-24+h,0),(x+w,-26,0)],B.WHITE,4)
+            poly(s,[(x,-24+h,4),(x+w,-26,4),(x+3,-26,7)],B.BLUE,1)
+        s.rod([(-28,-26,8),(28,-26,8)],1.3,B.CYAN)
+    elif f=='brinicle':
+        # Cutaway reveals a hollow saline tube and flared lower frozen footprint.
+        for j in range(23):
+            a=.25+j*math.tau/26
+            s.rod([(6*math.cos(a),25,6*math.sin(a)),(5*math.cos(a)+3,0,5*math.sin(a)),(4*math.cos(a)+6,-23,4*math.sin(a))],.75,B.WHITE if j%3 else B.CYAN)
+        for y,r,x in [(25,6,0),(0,5,3),(-23,4,6)]:B.loop(s,(x,y,0),r,r,.8,B.BLUE,plane='xz',start=.25,end=math.tau-.25)
+        for j in range(8):
+            a=j*math.tau/8;s.rod([(6,-24,0),(6+19*math.cos(a),-26,13*math.sin(a))],1,B.CYAN)
+        poly(s,[(-26,25,-8),(25,25,-8),(25,25,8),(-26,25,8)],B.WHITE,1.2)
+        B.tilt(s,.18)
+    elif f=='flower':
+        # A single enlarged low rosette grows radially out of saline surface ice.
+        for j in range(13):
+            a=j*math.tau/13;end=np.array((23*math.cos(a),10+3*math.sin(j),17*math.sin(a)))
+            s.rod([(0,-13,0),tuple(end)],.9,B.CYAN)
+            for k in range(1,5):
+                p=np.array((0,-13,0))+(end-np.array((0,-13,0)))*k/5
+                q=np.array((-math.sin(a)*5,5,math.cos(a)*4))
+                s.rod([tuple(p-q),tuple(p),tuple(p+q)],.5,B.WHITE)
+        B.loop(s,(0,-15,0),12,9,.7,B.BLUE,plane='xz');B.tilt(s,.20)
+    elif f=='moulin':
+        # Asymmetric translucent broken rim surrounds a dark glacial shaft.
+        for j in range(13):
+            a=j*math.tau/13;x=19*math.cos(a);z=15*math.sin(a)
+            s.rod([(x,10+3*math.sin(j),z),(x*.58,-26,z*.58)],2,B.CYAN if j%3 else B.WHITE)
+        B.loop(s,(0,11,0),20,15,2,B.WHITE,plane='xz',start=.3,end=math.tau-.1)
+        s.rod([(-29,19,-5),(-20,17,-3),(-8,9,0),(-5,-22,2)],2,B.BLUE);B.tilt(s,.58)
+    elif f=='bubbles':
+        # A hand specimen has one major bubble ladder and a few tiny satellites.
+        for j in range(9):s.ell((0,-25+j*5.8,3),(5.8-j*.3,1.3,4.8-j*.2),B.WHITE)
+        for j in range(12):s.ell((-15+(j*7)%31,-22+(j*11)%46,-1),(1.1,1.2,.9),B.CYAN)
+        for x in [-22,22]:s.rod([(x,-28,-6),(x,28,-6)],1.3,B.BLUE)

```
