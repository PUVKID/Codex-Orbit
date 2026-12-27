# Full comparison

[Index](README.md) · [Previous](part-054.md) · [Next](part-056.md)

```diff
+for key,(main,*_) in _MEDICAL_MAP.items():COLORS[key]=main
+_PRE_MEDICAL_GEOMETRY=geometry
+
+def _medical_kidney(b,rx,rz,depth):
+    n=64;outline=[]
+    for t in np.linspace(0,math.tau,n,endpoint=False):s=math.sin(t);outline.append((rx*math.cos(t),rz*s*(1-.63*max(0,s)**4)))
+    rings=[[(x*.86,-depth,z*.86) for x,z in outline],[(x,2,z) for x,z in outline],[(x*.92,2,z*.92) for x,z in outline],[(x*.78,-depth+2,z*.78) for x,z in outline]];vs=[];ix=[]
+    for k in range(3):
+        for i in range(n):
+            q=np.array([rings[k][i],rings[k][(i+1)%n],rings[k+1][(i+1)%n],rings[k+1][i]])
+            for ids in ((0,1,2),(0,2,3)):
+                tri=q[list(ids)];norm=np.cross(tri[1]-tri[0],tri[2]-tri[0]);norm/=np.linalg.norm(norm);start=len(vs);vs.extend([(*p,*norm) for p in tri]);ix.extend((start,start+1,start+2))
+    b.add((np.array(vs,dtype='f4'),np.array(ix,dtype='u4')),c='m');_tool_prism(b,[(x*.78,z*.78) for x,z in outline],1,'m');vv=b.parts[-1][0][0];rot=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@rot.T+(0,-depth+2,0);vv[:,3:]=vv[:,3:]@rot.T
+
+def _medical_geometry(spec):
+    main,second,metal,pose,recipe=_MEDICAL_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear('#B58C5A'),w=_linear(second),b=_linear('#729AAD'),g=_linear('#C8A05B'),m=_linear(metal),d=_linear('#2C4451'),v=_linear('#92BBC4'),r=_linear('#C36566'))
+    for command in recipe.split(';'):
+        a=command.split();op=a[0]
+        if op=='KEYS':
+            x,y,z,nx,ny,sx,sz=map(float,a[1:8]);c=a[8]
+            for i in range(int(nx)):
+                for j in range(int(ny)):b.B((x+i*sx,y+j*.2,z-j*sz),(sx*.6,2,sz*.6),c)
+        elif op=='CRUTCH':
+            z=float(a[1]);b.add(b.tube([(-10,30,z),(-10,1,z),(0,-16,z),(0,-41,z)],2.2,False,12),c='m');b.add(b.tube([(10,30,z),(10,1,z),(0,-16,z)],2.2,False,12),c='m');b.B((0,32,z),(29,8,13),'a');b.R((-10,12,z),(10,12,z),3,'a');b.E((0,-42,z),(4,4,4),'d')
+        elif op=='CONE':
+            x,y,z,base,tip,length=map(float,a[1:7]);b.L((0,0,0),[(0,-length/2),(base,-length/2),(tip,length/2),(0,length/2)],a[7]);vv=b.parts[-1][0][0];rot=np.array(((0,1,0),(-1,0,0),(0,0,1)));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
+        elif op=='MASK':
+            x,y,z,rx,ry=map(float,a[1:6]);_care_bowl(b,np.array((x,y,z)),rx,ry,rx*.55,a[6],True);b.E((x,y+ry*.60,z),(rx*.28,ry*.4,rx*.22),a[6])
+        elif op=='KIDNEY':_medical_kidney(b,*map(float,a[1:4]))
+        elif op=='COLLAR':
+            r=float(a[1]);b.L((0,0,0),[(r*.55,-16),(r,-16),(r*.9,16),(r*.7,20),(r*.62,18),(r*.8,-13),(r*.55,-13)],'a');vv,ix=b.parts[-1][0];tri=ix.reshape(-1,3);mid=vv[tri,:3].mean(1);keep=~((mid[:,2]>r*.6)&(np.abs(mid[:,0])<8)&(mid[:,1]>-9)&(mid[:,1]<8));b.parts[-1]=((vv,tri[keep].reshape(-1).copy()),*b.parts[-1][1:])
+        elif op=='W':
+            xs=list(map(float,a[1].split(',')));y,z,r,t=map(float,a[2:6])
+            for x in xs:
+                for zz in (-z,z):
+                    b.O((x,y,zz),r,t,'d','xy');b.O((x,y,zz),r*.7,.9,'m','xy');b.E((x,y,zz),(r*.16,r*.16,t),'m')
+                    for angle in np.linspace(0,math.tau,10,endpoint=False):b.R((x,y,zz),(x+r*.7*math.cos(angle),y+r*.7*math.sin(angle),zz),.6,'m')
+        elif op=='J':
+            x,y,z,n,r,t=map(float,a[1:7]);c=a[7]
+            for angle in np.linspace(0,math.tau,int(n),endpoint=False):end=(x+r*math.cos(angle),y-6,z+r*math.sin(angle));b.R((x,y,z),end,t,c);b.E((end[0],end[1]-2,end[2]),(3,3,3),'d')
+        elif op=='P':_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
+        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
+        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
+        else:_parse(b,command)
+    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
+    out=[]
+    for (vv,ix),tint,mm,rr in b.parts:
+        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
+        mm,rr=(.65,.28) if tint==b.colors['m'] else (.025,.49)
+        out.append(((vv,ix),tint,mm,rr))
+    return out
+
+def geometry(spec,color,base_parts):return _medical_geometry(spec) if spec.key in _MEDICAL_MAP else _PRE_MEDICAL_GEOMETRY(spec,color,base_parts)
+CANDIDATE_REVISION='46.visual.2.medical.complete'
+
+# Built structures: open spans, actual roof surfaces, hemispheres and water paths.
+_ARCH_ROWS=r'''
+tower_crane|#D5A33D|#506F8A|#C5D6DB|-.03,.32,.10|LATTICE 0 -31 0 8 69 a;BEAM -35 29 0 57 29 0 9 a;R 0 45 0 -35 29 0 1.1 m;R 0 45 0 57 29 0 1.1 m;R 0 37 0 0 45 0 1.5 m;B -31 24 0 17 13 18 d;B 7 24 8 12 9 13 w;R 47 28 0 47 -11 0 1.2 m;T 47,-11,0/47,-19,0/53,-19,0/55,-14,0 1.7 m;B 0 -34 0 31 7 31 m
+wind_turbine|#E2DCCE|#3F8298|#C5D6DC|.06,.30,.08|L 0 0 0 0,-44/6,-44/3,26/0,26 a;E 0 27 -3 8 5 13 a;E 0 27 8 5 5 4 w;BLADE 0 27 10 3 38 a;C 0 -45 0 12 3 w
+water_wheel|#9D7749|#4C8497|#C4D5DA|.10,.25,.08|WHEEL 0 0 0 32 14 20 a;R 0 0 -19 0 0 19 5 m;B -22 -39 0 11 13 27 w;B 22 -39 0 11 13 27 w
+ windmill|#C6B99A|#5B8295|#C5D6DA|-.04,.30,.08|L 0 0 0 0,-35/19,-35/11,22/0,34 a;SAILS 0 17 17 37 w;B 0 -21 19 9 18 2 d;L 0 0 0 0,22/15,22/0,35 d
+ lighthouse|#C47159|#E3DAC2|#C5D6DB|.06,.26,.08|L 0 0 0 0,-39/17,-39/14,-18/0,-18 a;L 0 0 0 0,-18/14,-18/11,5/0,5 w;L 0 0 0 0,5/11,5/9,24/0,24 a;C 0 25 0 16 4 w;C 0 36 0 11 17 v;L 0 0 0 0,44/17,44/0,53 w;O 0 29 0 15 1 m xz;R -10 29 -7 -10 43 -7 1.1 m;R 10 29 -7 10 43 -7 1.1 m;R -10 29 7 -10 43 7 1.1 m;R 10 29 7 10 43 7 1.1 m;B 0 -27 17 8 14 1 d
+water_tower|#668CA4|#D3B26D|#C4D5DA|-.06,.30,.10|L 0 0 0 0,0/22,4/22,29/14,34/0,38 a;R -14 -37 -14 -14 5 -14 2.5 m;R 14 -37 -14 14 5 -14 2.5 m;R -14 -37 14 -14 5 14 2.5 m;R 14 -37 14 14 5 14 2.5 m;R -14 -32 -14 14 -1 -14 1.5 w;R 14 -32 -14 -14 -1 -14 1.5 w;R -14 -32 14 14 -1 14 1.5 w;R 14 -32 14 -14 -1 14 1.5 w;R 17 -35 14 17 31 14 1 m;G 17 -31 14 1 15 0 4 7 1 2 m
+ pagoda|#BCC6BD|#7D8B89|#C5D6DB|.04,.28,.10|B 0 -35 0 49 7 43 w;B 0 -27 0 39 8 35 a;B 0 -17 0 27 13 25 a;HIP 0 -11 0 43 39 8 w;B 0 2 0 21 13 20 a;HIP 0 8 0 36 33 8 w;B 0 21 0 17 11 16 a;HIP 0 26 0 29 27 8 w;R 0 35 0 0 46 0 2 a;O 0 38 0 6 1 a xz
+ torii|#BC5A48|#344B58|#C5D6DB|-.04,.24,.08|R -22 -40 0 -19 27 0 4 a;R 22 -40 0 19 27 0 4 a;B 0 18 0 59 5 7 a;T -37,31,0/-25,27,0/25,27,0/37,31,0 4.5 w;B 0 23 0 6 14 5 a;C -22 -38 0 6 6 d;C 22 -38 0 6 6 d
+triumphal_arch|#D6CEB7|#698999|#C5D6DB|-.04,.24,.10|B -25 -8 0 16 58 23 a;B 25 -8 0 16 58 23 a;ARCH 0 5 0 17 17 5 a;B 0 32 0 69 15 27 w;B -25 -39 0 21 7 28 a;B 25 -39 0 21 7 28 a;R -28 -32 13 -28 20 13 2 w;R -21 -32 13 -21 20 13 2 w;R 21 -32 13 21 20 13 2 w;R 28 -32 13 28 20 13 2 w;B 0 34 15 27 7 1 d
+suspension_bridge|#A76572|#D6B06A|#C5D6DB|.04,.44,.10|B 0 -8 0 102 5 23 a;R -29 -35 -12 -29 37 -12 2.8 m;R -29 -35 12 -29 37 12 2.8 m;R 29 -35 -12 29 37 -12 2.8 m;R 29 -35 12 29 37 12 2.8 m;R -29 29 -12 -29 29 12 2.5 a;R 29 29 -12 29 29 12 2.5 a;SUSPEND -12;SUSPEND 12
+ drawbridge|#658A9A|#CEAA68|#C5D6DB|-.04,.48,.10|B -37 -10 0 27 6 29 a;B 37 -10 0 27 6 29 a;RAISED -1;RAISED 1;R -29 -31 -14 -29 26 -14 2.8 m;R -29 -31 14 -29 26 14 2.8 m;R 29 -31 -14 29 26 -14 2.8 m;R 29 -31 14 29 26 14 2.8 m;R -29 25 -14 -4 8 -14 1 w;R 29 25 14 4 8 14 1 w
+igloo|#D4DFD9|#6F9EAE|#C5D6DB|.04,.32,.10|DOME 0 -29 0 33 31 1 a;ARCH 0 -20 35 12 19 4 a;R -12 -29 26 -12 -20 26 4 a;R 12 -29 26 12 -20 26 4 a;R -12 -29 43 -12 -20 43 4 a;R 12 -29 43 12 -20 43 4 a;ARCH 0 -20 26 12 19 4 a;B 0 -30 36 30 3 23 a;O 0 -13 0 27 .6 w xz
+castle|#B09F8B|#9B5864|#C5D6DB|-.04,.34,.12|CASTLE 31;B -15 -15 19 16 32 9 a;B 15 -15 19 16 32 9 a;ARCH 0 -5 19 7 12 4 a;B 0 8 19 43 12 9 a;G -19 19 19 7 1 6 0 4 8 9 a
+pyramid|#C29E62|#5C8295|#C5D6DB|.03,.28,.55|PYRAMID 39 66;B 0 -31 0 80 4 80 a;P -5,-30/5,-30/5,-16/0,-11/-5,-16 2 d
+ observatory|#D4D3C6|#5A7C98|#C5D6DC|.06,.30,.08|L 0 0 0 0,-35/29,-35/29,3/27,3/27,-32/0,-32 a;DOME 0 3 0 30 29 2 m;R 0 8 0 0 32 35 4 w;B 0 -17 29 10 23 2 d;O 0 3 0 30 1.5 w xz
+radio_telescope|#A8BEC5|#CFA861|#C5D6DB|-.06,.36,.10|R 0 -5 0 -22 -38 -13 2.5 w;R 0 -5 0 22 -38 -13 2.5 w;R 0 -5 0 0 -38 22 2.5 w;R 0 -5 0 0 12 0 5 m;DISH 0 12 0 36 19 a;R -30 25 0 0 46 0 1.5 m;R 30 25 0 0 46 0 1.5 m;R 0 25 -30 0 46 0 1.5 m;E 0 47 0 4 4 4 d
+ oil_derrick|#A96750|#647E8D|#C5D6DB|.06,.28,.08|DERRICK 0 -36 0 19 79 a;R 0 -38 0 0 43 0 2 m;B 29 -29 0 22 15 29 w;B 29 -27 16 12 8 1 d;B 0 -40 0 49 5 49 m
+cooling_tower|#B8BDB5|#627D8D|#C5D6DB|-.06,.30,.08|L 0 0 0 26,-26/19,-8/15,12/19,35/23,43/21,43/17,35/13,12/17,-8/24,-26 a;PILLARS 25 -35 -26 12 m;O 0 43 0 22 1 w xz
+ grain_silo|#6D87AC|#D3AE67|#C5D6DB|.06,.30,.08|L 0 0 0 0,-36/23,-36/23,25/0,42 a;O 0 -23 0 23 1 m xz;O 0 -9 0 23 1 m xz;O 0 5 0 23 1 m xz;O 0 19 0 23 1 m xz;C 30 -4 0 3 66 m;R 30 30 0 0 41 0 2 m;B 0 -23 24 12 19 2 w
+solar_panel|#456B97|#D5BB80|#C5D6DB|.04,.30,.10|B 0 9 0 71 49 3 a;GRIDXY 64 43 8 6 w;R -25 -14 -2 -25 -35 -20 2 m;R 25 -14 -2 25 -35 -20 2 m;R -25 15 -3 -25 -35 0 2 m;R 25 15 -3 25 -35 0 2 m;B 0 -36 -10 62 3 27 m
+greenhouse|#80AFAF|#D9D6BC|#C5D6DB|.06,.38,.10|B -29 -4 0 2 40 47 a;B 29 -4 0 2 40 47 a;B 0 -4 -24 58 40 2 a;ROOFGABLE 0 16 0 61 52 25 a;R -30 -24 -25 -30 18 -25 1.7 m;R 30 -24 -25 30 18 -25 1.7 m;R -30 -24 25 -30 18 25 1.7 m;R 30 -24 25 30 18 25 1.7 m;B -18 -4 25 23 40 2 a;B 18 -4 25 23 40 2 a;B 0 13 25 13 7 2 a;R -7 -25 26 -7 9 26 1.5 w;R 7 -25 26 7 9 26 1.5 w;G -24 -4 26 9 1 6 0 1 39 1 m
+ gazebo|#B8915A|#4F8A87|#C5D6DB|.04,.36,.10|GAZEBO 30;L 0 0 0 0,17/38,17/0,40 w;O 0 16 0 31 2 a xz
+barn|#AB594C|#4D657A|#C5D6DB|.04,.32,.10|B -28 -8 0 4 42 47 a;B 28 -8 0 4 42 47 a;B 0 -8 -23 56 42 4 a;ROOFGABLE 0 13 0 65 55 27 w;B -19 -8 25 18 41 3 a;B 19 -8 25 18 41 3 a;B 0 12 25 23 8 3 a;B -6 -10 26 11 37 2 a;B 6 -10 26 11 37 2 a;R -11 -27 28 11 7 28 1.5 m;R 11 -27 28 -11 7 28 1.5 m;G -24 -8 27 9 1 6 0 1 38 1 w
+watermill|#A47B50|#628998|#C5D6DB|-.04,.38,.10|B 0 -9 -4 47 37 36 a;ROOFGABLE 0 10 -4 58 46 23 d;WHEEL 0 -10 24 27 12 13 w;R 0 -10 16 0 -10 34 4 m;B -13 -10 -24 9 19 2 d;B 16 -2 15 10 11 1 v
+ quonset_hut|#688B9C|#D4B678|#C5D6DB|.06,.38,.10|BARREL 31 31 67 a;ARCH 0 -26 34 31 1 1.5 m;B 0 -28 0 67 4 71 m;R -31 -26 0 31 -26 0 1.5 m
+truss_bridge|#668C8F|#D4B16B|#C5D6DB|.06,.46,.10|B 0 -15 0 106 5 25 w;TRUSS -14 50 22 a;TRUSS 14 50 22 a;B -42 -30 0 13 26 31 m;B 42 -30 0 13 26 31 m
+cantilever_bridge|#A86C61|#D0B16C|#C5D6DB|-.04,.44,.10|B 0 -16 0 111 5 25 w;CANT -14;CANT 14;R -31 -39 -15 -31 28 -15 2 m;R -31 -39 15 -31 28 15 2 m;R 31 -39 -15 31 28 -15 2 m;R 31 -39 15 31 28 15 2 m
+ aqueduct|#C6BC9D|#5D8F9B|#C5D6DB|.04,.42,.10|B 0 19 0 108 6 21 a;B 0 23 -11 108 7 3 a;B 0 23 11 108 7 3 a;B 0 24 0 104 1 17 b;AQUEDUCT 6 16 15 a
+ dam|#B4BDB7|#5C859D|#C5D6DB|.04,.40,.10|B -37 -4 0 14 61 35 a;B 37 -4 0 14 61 35 a;B 0 -24 0 64 18 39 a;B -20 10 0 8 34 27 a;B 0 10 0 8 34 27 a;B 20 10 0 8 34 27 a;B 0 30 0 89 6 43 w;B 0 19 -26 72 2 24 b;SPILL -20;SPILL 0;SPILL 20
+ lock_gate|#658376|#D1AE69|#C5D6DB|.04,.56,.10|B 0 -26 0 79 4 65 a;B -39 -5 0 5 43 65 w;B 39 -5 0 5 43 65 w;B 0 -13 0 72 1 61 b;GATE -1;GATE 1;R -39 18 -31 -39 18 31 1.5 m;R 39 18 -31 39 18 31 1.5 m
+weir|#B6B7A3|#558B9A|#C5D6DB|.06,.67,.10|B 0 -22 0 83 7 65 a;B 0 -5 -17 79 27 18 a;B 0 -13 2 79 12 19 a;B 0 -18 21 79 5 19 a;B 0 8 -23 79 1 25 b;B 0 5 -10 79 2 9 b;B 0 -7 3 79 2 18 b;B 0 -14 22 79 1 19 b
+harbor_breakwater|#A6AEA8|#5A8297|#C5D6DB|.04,.50,.12|B 0 -25 0 98 9 43 a;TETRA -39 -12 -12;TETRA -13 -12 -12;TETRA 13 -12 -12;TETRA 39 -12 -12;TETRA -26 -12 13;TETRA 0 -12 13;TETRA 26 -12 13;R 42 -16 0 42 20 0 2 m;C 42 23 0 5 6 w
+stupa|#D8C9A4|#B78E51|#C5D6DB|.04,.30,.08|C 0 -34 0 33 6 a;C 0 -27 0 29 7 a;DOME 0 -24 0 26 25 0 a;B 0 6 0 15 13 15 w;R 0 12 0 0 44 0 2 g;L 0 0 0 0,14/15,14/8,18/0,18 g;L 0 0 0 0,25/11,25/6,29/0,29 g;L 0 0 0 0,36/7,36/3,40/0,40 g
+minaret|#6D9EAA|#D2C49F|#C5D6DB|-.04,.24,.08|C 0 -37 0 17 5 w;L 0 0 0 0,-34/11,-34/9,14/0,14 a;C 0 12 0 16 4 w;O 0 18 0 15 1 m xz;PILLARS 14 14 21 12 m;C 0 29 0 7 23 a;L 0 0 0 0,39/9,39/0,53 g;O 0 -11 0 10 1 w xz;O 0 0 0 10 1 w xz
+bell_tower|#A8644F|#5B8C8C|#C5D6DB|.04,.30,.08|B -18 -13 -14 8 52 8 a;B 18 -13 -14 8 52 8 a;B -18 -13 14 8 52 8 a;B 18 -13 14 8 52 8 a;B 0 -37 0 49 6 39 w;B 0 17 0 47 7 39 a;HIP 0 21 0 55 49 23 w;L 0 0 0 0,-8/13,-8/9,-4/7,9/3,14/0,14 g;R 0 14 0 0 20 0 2 m;E 0 -6 0 2 8 2 m;ARCH 0 3 17 14 1 3 a
+triumphal_column|#BD9A87|#D6C7A3|#C5D6DB|-.04,.28,.08|B 0 -38 0 37 7 37 a;B 0 -30 0 29 9 29 a;C 0 0 0 8 53 w;COLUMN 8 50;B 0 29 0 25 6 25 a;E 0 40 0 7 9 6 g;R -4 37 0 -11 30 0 1.6 g;R 4 37 0 13 44 0 1.6 g
+ obelisk|#9B7563|#D1B274|#C5D6DB|.04,.30,.28|B 0 -39 0 33 7 33 a;OBELISK 12 6 70;PYRAMIDION 6 10
+geodesic_dome|#7C9FA8|#D6C49B|#C5D6DB|.04,.34,.10|GEODESIC 35;O 0 -24 0 35 2 m xz;B 0 -27 0 72 4 72 w
+ yurt|#DDD2B6|#A46F56|#C5D6DB|.04,.38,.10|YURT 29;L 0 0 0 6,9/31,9/8,32/6,32 w;O 0 33 0 7 1.5 m xz;B -8 -13 29 4 28 4 w;B 8 -13 29 4 28 4 w;B 0 3 29 19 4 4 w;G -24 -6 26 3 1 6 0 1 25 1 w;G 12 -6 26 3 1 6 0 1 25 1 w
+sod_house|#A6855E|#638C56|#C5D6DB|.04,.40,.10|B -27 -10 0 5 36 43 a;B 27 -10 0 5 36 43 a;B 0 -10 -23 58 36 5 a;B -18 -10 23 18 36 5 a;B 18 -10 23 18 36 5 a;B 0 6 23 21 6 5 a;B 0 13 0 67 10 55 w;B 0 19 0 61 3 51 w;B -18 -2 26 12 11 1 v;B 18 -2 26 12 11 1 v;B 0 -15 25 15 25 2 d;B 19 27 -12 9 25 9 m
+'''
+_ARCH_MAP={}
+for row in _ARCH_ROWS.strip().splitlines():
+    key,main,second,metal,pose,recipe=row.strip().split('|');_ARCH_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
+assert set(_ARCH_MAP)==set(_GROUPS['architecture'])
+for key,(main,*_) in _ARCH_MAP.items():COLORS[key]=main
+_PRE_ARCH_GEOMETRY=geometry
+
+def _arch_dome(b,p,r,h,cut,c):
+    vs=[];ix=[];rows=16;cols=48
+    for j in range(rows):
+        for i in range(cols):
+            phi=(j+.5)/rows*math.pi/2;theta=(i+.5)/cols*math.tau
+            if cut==2 and abs(theta-math.pi/2)<.18:continue
+            if cut==1 and abs(theta-math.pi/2)<.36 and phi<.65:continue
+            pts=[]
+            for v,u in ((j,i),(j,i+1),(j+1,i+1),(j+1,i)):
+                ph=min(v/rows*math.pi/2,math.pi/2-.001);th=u/cols*math.tau;pos=np.array((r*math.cos(ph)*math.cos(th),h*math.sin(ph),r*math.cos(ph)*math.sin(th)));normal=np.array((pos[0]/r**2,pos[1]/h**2,pos[2]/r**2));normal/=np.linalg.norm(normal);pts.append((* (pos+np.array(p)),*normal))
+            start=len(vs);vs+=pts;ix.extend((start,start+1,start+2,start,start+2,start+3))
+    b.add((np.array(vs,dtype='f4'),np.array(ix,dtype='u4')),c=c)
+
+def _arch_roof(b,p,width,depth,h,c):
+    vs=[];ix=[];n=12
+    for i in range(n):
+        for j in range(n):
+            start=len(vs)
+            for x,z in ((i,j),(i+1,j),(i+1,j+1),(i,j+1)):
+                u=x/n*2-1;v=z/n*2-1;lift=3*abs(u*v)**4;y=h*(1-max(abs(u),abs(v)))+lift;eps=.0001
+                def yy(uu,vv):return h*(1-max(abs(uu),abs(vv)))+3*abs(uu*vv)**4
+                du=(yy(u+eps,v)-yy(u-eps,v))/(eps*width);dv=(yy(u,v+eps)-yy(u,v-eps))/(eps*depth);normal=np.array((-du,1,-dv));normal/=np.linalg.norm(normal);vs.append((p[0]+u*width/2,p[1]+y,p[2]+v*depth/2,*normal))
+            ix.extend((start,start+1,start+2,start,start+2,start+3))
+    b.add((np.array(vs,dtype='f4'),np.array(ix,dtype='u4')),c=c)
+
+def _arch_geometry(spec):
+    main,second,metal,pose,recipe=_ARCH_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),t=_linear('#AF8351'),w=_linear(second),b=_linear('#588DAB'),g=_linear('#BF9957'),m=_linear(metal),d=_linear('#2C444F'),v=_linear('#82B0B9'),r=_linear('#B76A56'))
+    for command in recipe.split(';'):
+        a=command.split();op=a[0]
+        if op=='DOME':x,y,z,r,h,cut=map(float,a[1:7]);_arch_dome(b,(x,y,z),r,h,int(cut),a[7])
+        elif op=='HIP':x,y,z,w,d,h=map(float,a[1:7]);_arch_roof(b,(x,y,z),w,d,h,a[7])
+        elif op=='ARCH':
+            x,y,z,r,depth,t=map(float,a[1:7]);c=a[7]
+            for zz in (z-depth/2,z+depth/2):pts=[(x+r*math.cos(t),y+r*math.sin(t),zz) for t in np.linspace(0,math.pi,33)];b.add(b.tube(pts,t,False,12),c=c)
+        elif op in ('LATTICE','DERRICK'):
+            x,y,z,w,h=map(float,a[1:6]);c=a[6];levels=7
+            for i in range(levels):
+                low=y+i*h/levels;high=y+(i+1)*h/levels;s0=w*(1-.82*i/levels) if op=='DERRICK' else w;s1=w*(1-.82*(i+1)/levels) if op=='DERRICK' else w
+                for xx,zz in ((-1,-1),(-1,1),(1,-1),(1,1)):b.R((x+xx*s0,low,z+zz*s0),(x+xx*s1,high,z+zz*s1),1.5,c)
+                for zz in (-1,1):b.R((x-s0,low,z+zz*s0),(x+s1,high,z+zz*s1),1,c);b.R((x+s0,low,z+zz*s0),(x-s1,high,z+zz*s1),1,c)
+        elif op=='BEAM':
+            x0,y0,z0,x1,y1,z1,w=map(float,a[1:8]);c=a[8]
+            for zz in (-w/2,w/2):b.R((x0,y0,z0+zz),(x1,y1,z1+zz),1.5,c);b.R((x0,y0+w,z0),(x1,y1+w,z1),1.5,c)
+            for x in np.arange(x0,x1,8):b.R((x,y0,-w/2),(x+7,y0+w,0),1,c);b.R((x+7,y0+w,0),(x,y0,w/2),1,c)
+        elif op=='BLADE':
+            x,y,z,n,r=map(float,a[1:6]);c=a[6]
+            for ang in np.linspace(0,math.tau,int(n),endpoint=False):_tool_prism(b,[(3,-2),(r*.55,-4),(r,-1),(r,1),(r*.5,2),(3,3)],1.5,c);vv=b.parts[-1][0][0];rot=np.array(((math.cos(ang),-math.sin(ang),0),(math.sin(ang),math.cos(ang),0),(0,0,1)));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
+        elif op=='WHEEL':
+            x,y,z,r,n,depth=map(float,a[1:7]);c=a[7];b.O((x,y,z-depth/2),r,2.5,c,'xy');b.O((x,y,z+depth/2),r,2.5,c,'xy')
+            for ang in np.linspace(0,math.tau,int(n),endpoint=False):
+                b.R((x,y,z),(x+r*math.cos(ang),y+r*math.sin(ang),z),1.7,c);b.B((0,0,0),(6,9,depth),c);vv=b.parts[-1][0][0];rot=np.array(((math.cos(ang),-math.sin(ang),0),(math.sin(ang),math.cos(ang),0),(0,0,1)));vv[:,:3]=vv[:,:3]@rot.T+(x+r*math.cos(ang),y+r*math.sin(ang),z);vv[:,3:]=vv[:,3:]@rot.T
+        elif op=='SAILS':
+            x,y,z,r=map(float,a[1:5]);c=a[5]
+            for angle in np.linspace(0,math.tau,4,endpoint=False):
+                rot=np.array(((math.cos(angle),-math.sin(angle),0),(math.sin(angle),math.cos(angle),0),(0,0,1)));start=len(b.parts)
+                for yy in (-4,4):b.R((5,yy,0),(r,yy,0),1,c)
+                for xx in np.linspace(6,r,7):b.R((xx,-4,0),(xx,4,0),1,c)
+                for part in b.parts[start:]:vv=part[0][0];vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
+        elif op=='SUSPEND':
+            z=float(a[1]);pts=[(-51,-5,z),(-29,36,z)]+[(x,5+31*(x/29)**2,z) for x in np.linspace(-28,28,25)]+[(29,36,z),(51,-5,z)];b.add(b.tube(pts,1,False,10),c='m')
+            for x in np.linspace(-26,26,14):b.R((x,-5,z),(x,5+31*(x/29)**2,z),.75,'m')
+        elif op=='RAISED':
+            sign=float(a[1]);b.B((sign*15,-5,0),(29,4,25),'w');vv=b.parts[-1][0][0];pivot=np.array((sign*30,-5,0));angle=-sign*.60;rot=np.array(((math.cos(angle),-math.sin(angle),0),(math.sin(angle),math.cos(angle),0),(0,0,1)));vv[:,:3]=(vv[:,:3]-pivot)@rot.T+pivot;vv[:,3:]=vv[:,3:]@rot.T
+        elif op=='CASTLE':
+            r=float(a[1]);b.B((0,-17,-19),(64,35,10),'a');b.B((-31,-17,0),(10,35,38),'a');b.B((31,-17,0),(10,35,38),'a')
+            for x in (-r,r):
+                for z in (-22,22):b.C((x,-1,z),10,69,'a');b.L((x,0,z),[(0,34),(14,34),(0,52)],'w')
+        elif op=='PYRAMID':
+            r,h=map(float,a[1:3]);corners=[(-r,-29,-r),(r,-29,-r),(r,-29,r),(-r,-29,r)]
+            for i in range(4):_sport_face(b,[corners[i],corners[(i+1)%4],(0,-29+h,0)],'a')
+        elif op=='DISH':
+            x,y,z,r,h=map(float,a[1:6]);c=a[6];b.L((0,0,0),[(0,0),(r*.3,h*.08),(r*.6,h*.34),(r,h),(r-.8,h+1),(r*.6,h*.34+1),(r*.3,h*.08+1),(0,1)],c);vv=b.parts[-1][0][0];angle=.35;rot=np.array(((1,0,0),(0,math.cos(angle),-math.sin(angle)),(0,math.sin(angle),math.cos(angle))));vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
+        elif op=='PILLARS':
+            r,lo,hi,n=map(float,a[1:5]);c=a[5]
+            for angle in np.linspace(0,math.tau,int(n),endpoint=False):b.R((r*math.cos(angle),lo,r*math.sin(angle)),(r*math.cos(angle),hi,r*math.sin(angle)),1.4,c)
+        elif op=='GRIDXY':
+            w,h,nx,ny=map(float,a[1:5]);c=a[5]
+            for xx in np.linspace(-w/2,w/2,int(nx)):b.R((xx,9-h/2,2),(xx,9+h/2,2),.7,c)
+            for yy in np.linspace(9-h/2,9+h/2,int(ny)):b.R((-w/2,yy,2),(w/2,yy,2),.7,c)
+        elif op=='ROOFGABLE':
+            x,y,z,w,d,h=map(float,a[1:7]);c=a[7];_sport_face(b,[(x-w/2,y,z-d/2),(x,y+h,z-d/2),(x,y+h,z+d/2),(x-w/2,y,z+d/2)],c);_sport_face(b,[(x,y+h,z-d/2),(x+w/2,y,z-d/2),(x+w/2,y,z+d/2),(x,y+h,z+d/2)],c);_sport_face(b,[(x-w/2,y,z-d/2),(x+w/2,y,z-d/2),(x,y+h,z-d/2)],c)
+        elif op=='GAZEBO':
+            r=float(a[1]);b.add(b.lathe([(0,-30),(r+3,-30),(r+3,-25),(0,-25)],8),c='a')
+            for ang in np.linspace(0,math.tau,8,endpoint=False):b.R((r*math.cos(ang),-25,r*math.sin(ang)),(r*math.cos(ang),17,r*math.sin(ang)),2.2,'a')
+        elif op=='BARREL':
+            r,h,length=map(float,a[1:4]);c=a[4]
+            for j in range(32):
+                ang0=j*math.pi/32;ang1=(j+1)*math.pi/32;_sport_face(b,[(r*math.cos(ang0),-26+h*math.sin(ang0),-length/2),(r*math.cos(ang0),-26+h*math.sin(ang0),length/2),(r*math.cos(ang1),-26+h*math.sin(ang1),length/2),(r*math.cos(ang1),-26+h*math.sin(ang1),-length/2)],c)
+            for zz in np.linspace(-length/2,length/2,9):pts=[(r*math.cos(t),-26+h*math.sin(t),zz) for t in np.linspace(0,math.pi,33)];b.add(b.tube(pts,.8,False,8),c='m')
+        elif op=='TRUSS':
+            z,r,h=map(float,a[1:4]);c=a[4];b.R((-r,-12,z),(r,-12,z),2,c);b.R((-r,-12+h,z),(r,-12+h,z),2,c)
+            for i,x in enumerate(np.linspace(-r,r,9)[:-1]):b.R((x,-12 if i%2==0 else -12+h,z),(x+r/4,-12+h if i%2==0 else -12,z),1.6,c)
+        elif op=='CANT':
+            z=float(a[1]);pts=[(-54,-12,z),(-31,29,z),(-6,-12,z),(6,-12,z),(31,29,z),(54,-12,z)];b.add(b.tube(pts,2,False,10),c='a');b.R((-54,-12,z),(54,-12,z),2,'a')
+            for x in (-45,-37,-29,-21,-13,13,21,29,37,45):h=max(0,29-abs(abs(x)-31)*1.7);b.R((x,-12,z),(x,h,z),1.4,'a')
+        elif op=='AQUEDUCT':
+            n,step,r=map(float,a[1:4]);c=a[4]
+            for i in range(int(n)+1):x=(i-n/2)*step;b.B((x,-12,0),(5,47,18),c)
+            for i in range(int(n)):x=(i-(n-1)/2)*step;pts=[(x+step*.5*math.cos(t),10+r*.5*math.sin(t),0) for t in np.linspace(0,math.pi,25)];b.add(b.tube(pts,2.5,False,10),c=c)
+        elif op=='SPILL':
+            x=float(a[1]);_sport_face(b,[(x-7,18,17),(x+7,18,17),(x+7,-32,39),(x-7,-32,39)],'b');b.R((x-8,18,17),(x-8,-32,39),1.5,'a');b.R((x+8,18,17),(x+8,-32,39),1.5,'a')
+        elif op=='GATE':
+            sign=float(a[1]);start=len(b.parts);b.B((sign*18,0,0),(35,35,4),'a');b.R((sign*35,-16,3),(sign*1,16,3),2,'w');b.R((sign*35,16,3),(sign*1,-16,3),2,'w');pivot=np.array((sign*37,0,0));angle=sign*.48;rot=np.array(((math.cos(angle),0,math.sin(angle)),(0,1,0),(-math.sin(angle),0,math.cos(angle))))
+            for part in b.parts[start:]:vv=part[0][0];vv[:,:3]=(vv[:,:3]-pivot)@rot.T+pivot;vv[:,3:]=vv[:,3:]@rot.T
+        elif op=='TETRA':
+            x,y,z=map(float,a[1:4]);center=np.array((x,y,z));b.E(center,(7,7,7),'a')
+            for direction in ((1,1,1),(-1,-1,1),(-1,1,-1),(1,-1,-1)):b.R(center,center+np.array(direction)*10,4.5,'a')
+        elif op=='COLUMN':
+            r,h=map(float,a[1:3])
+            for ang in np.linspace(0,math.tau,16,endpoint=False):b.R((r*math.cos(ang),-h/2,r*math.sin(ang)),(r*math.cos(ang),h/2,r*math.sin(ang)),.7,'a')
+        elif op in ('OBELISK','PYRAMIDION'):
+            if op=='OBELISK':lo,hi,h=map(float,a[1:4]);p0=[(-lo,-35,-lo),(lo,-35,-lo),(lo,-35,lo),(-lo,-35,lo)];p1=[(-hi,-35+h,-hi),(hi,-35+h,-hi),(hi,-35+h,hi),(-hi,-35+h,hi)];c='a'
+            else:lo,h=map(float,a[1:3]);p0=[(-lo,35,-lo),(lo,35,-lo),(lo,35,lo),(-lo,35,lo)];p1=[(0,35+h,0)]*4;c='w'
+            for i in range(4):pts=[p0[i],p0[(i+1)%4],p1[(i+1)%4]];pts += [p1[i]] if op=='OBELISK' else [];_sport_face(b,pts,c)
+        elif op=='GEODESIC':
+            r=float(a[1]);top=np.array((0.,1.,0.));equator=[np.array(p,dtype=float) for p in ((1,0,0),(0,0,1),(-1,0,0),(0,0,-1))];triangles=[(top,equator[i],equator[(i+1)%4]) for i in range(4)]
+            for _ in range(2):
+                new=[]
+                for u,v,w in triangles:a0=(u+v)/np.linalg.norm(u+v);b0=(v+w)/np.linalg.norm(v+w);c0=(w+u)/np.linalg.norm(w+u);new.extend([(u,a0,c0),(a0,v,b0),(c0,b0,w),(a0,b0,c0)])
+                triangles=new
+            edges=set()
+            for tri in triangles:
+                pts=[p*r+(0,-24,0) for p in tri];_sport_face(b,pts,'a')
+                for i in range(3):edge=tuple(sorted((tuple(np.round(pts[i],4)),tuple(np.round(pts[(i+1)%3],4)))));edges.add(edge)
+            for u,v in edges:b.R(u,v,.75,'m')
+        elif op=='YURT':
+            r=float(a[1]);b.L((0,0,0),[(0,-28),(r,-28),(r,9),(r-1.5,9),(r-1.5,-26),(0,-26)],'a');vv,ix=b.parts[-1][0];tri=ix.reshape(-1,3);mid=vv[tri,:3].mean(1);keep=~((mid[:,2]>r*.8)&(np.abs(mid[:,0])<7)&(mid[:,1]<0));b.parts[-1]=((vv,tri[keep].reshape(-1).copy()),*b.parts[-1][1:])
+        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
+        elif op=='P':_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
+        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
+        else:_parse(b,command)
+    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
+    out=[]
+    for (vv,ix),tint,mm,rr in b.parts:
+        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
+        mm,rr=(.52,.32) if tint==b.colors['m'] else (.025,.58)
+        out.append(((vv,ix),tint,mm,rr))
+    return out
+
+def geometry(spec,color,base_parts):return _arch_geometry(spec) if spec.key in _ARCH_MAP else _PRE_ARCH_GEOMETRY(spec,color,base_parts)
+CANDIDATE_REVISION='46.visual.2.architecture.complete'
+
+
+# Street infrastructure: functional openings, circulation mechanisms and surface relief.
+_STREET_ROWS=r"""
+fire_extinguisher|#DC4B38|#F0DAB1|#BECFD7|-.18,.23,.12|L 0 0 0 0,-36/10,-36/14,-30/14,19/10,27/5,29/0,29 a;B 0 1 14 17 20 1 w;C 0 31 0 4 7 m;R -2 34 0 15 35 0 2.3 d;R -2 38 0 17 40 0 2 a;T 6,30,-2/20,27,-2/23,12,0/24,-17,0/18,-26,0 2 d;R 18 -26 0 13 -34 0 3.5 d;O 4 33 5 4 .8 w xy;R 5 33 6 7 35 6 .5 d
+street_lamp|#365C77|#F3D690|#BBCBD2|.06,.30,.13|C 0 -36 0 13 5 m;L 0 0 0 0,-34/6,-34/3,-22/3,32/0,32 a;T 0,29,0/5,39,0/19,43,0/31,39,0 2.5 a;L 31 0 0 0,37/12,37/8,44/0,44 a;E 31 35 0 10 3 8 w;B -4 -26 4 7 11 2 w
+traffic_light|#D5A12C|#36494E|#C1CED3|.03,.28,.10|C -22 -36 0 8 4 m;R -22 -34 0 -22 34 0 3 m;R -22 30 0 7 30 0 3 m;B 4 8 0 22 61 13 w;SIGNAL 4 27 8 7 r;SIGNAL 4 8 8 7 g;SIGNAL 4 -11 8 7 v;B 4 8 -8 15 54 3 a
+mailbox|#347D9E|#E2C08A|#BDCED3|.04,.36,.12|B 0 -2 0 43 24 32 a;BARRELBOX 21 18 32 a;B 0 -2 17 39 21 2 a;R -17 9 19 17 9 19 1.5 w;B 0 -1 19 9 3 2 m;R 23 -8 2 23 29 2 1.4 m;B 30 26 2 14 10 2 r;B 0 -34 0 8 45 8 t;B 0 -41 0 27 4 24 m
+postbox|#C84D42|#EAD6AB|#C1D0D5|.05,.30,.12|L 0 0 0 0,-34/17,-34/17,31/14,38/0,39 a;C 0 -35 0 21 5 m;B 0 21 17 26 4 3 d;B 0 13 17 29 6 3 w;B 0 -12 17 25 28 3 a;R -12 -25 20 12 -25 20 1 m;B 10 -7 20 3 8 2 m;B 0 -4 20 17 3 1 w
+fire_hydrant|#E5AE2D|#C85043|#BECFD5|-.08,.30,.14|C 0 -32 0 17 6 m;C 0 -6 0 12 47 a;L 0 0 0 0,16/17,16/17,21/10,30/0,32 a;R -24 -1 0 24 -1 0 7 w;C 0 34 0 4 5 m;R -25 -1 0 -18 -1 0 10 m;R 18 -1 0 25 -1 0 10 m;R 0 0 4 0 0 20 8 a;E 0 0 21 9 9 3 m;T -23,-3,4/-23,-18,5/-12,-23,6/0,-13,8 1 d
+vending_machine|#2A8598|#EAC36F|#C2D1D6|.03,.29,.10|B 0 0 0 47 76 29 a;B -8 10 16 28 45 2 d;G -17 -5 19 4 3 6 13 3 9 5 w;B 16 18 17 7 15 3 w;B 16 2 17 3 8 2 d;B 16 -11 18 7 6 2 m;B -7 -27 16 29 10 4 d;B -8 -30 18 27 2 5 m;B -16 -41 0 8 6 20 d;B 16 -41 0 8 6 20 d
+atm|#6255A3|#88BFC3|#C1D0D5|-.04,.31,.10|B 0 -18 -4 43 43 31 a;B 0 19 -9 43 34 21 a;B 0 20 3 28 20 3 d;B 0 20 5 23 15 1 w;B 0 -4 16 34 7 23 m;KEYPAD -10 1 20 4 3 6 5;B 0 -26 13 29 5 3 d;B 12 6 16 5 3 4 g;B 0 -42 -2 50 5 36 d
+ticket_gate|#3C8392|#D3B26D|#C2D1D5|.03,.47,.10|B -26 -5 0 18 46 62 a;B 26 -5 0 18 46 62 a;B -26 21 0 20 5 64 m;B 26 21 0 20 5 64 m;B -26 24 -12 11 2 18 d;B 26 24 -12 11 2 18 d;B -12 -4 5 10 28 3 w;B 12 -4 5 10 28 3 w;B -26 24 17 12 2 9 v;B 26 24 17 12 2 9 r;R -26 -27 30 -26 -27 -30 2 d;R 26 -27 30 26 -27 -30 2 d
+turnstile|#D18743|#385D79|#C3D0D6|.07,.43,.18|B -14 -12 -6 22 47 25 a;B -14 15 -6 28 7 29 w;R -2 4 0 13 4 0 5 m;TRIPODARMS 14 4 0 31;B -14 20 -6 18 3 17 d;B -14 -38 -6 32 5 34 m
+parking_meter|#527A98|#E0C67D|#BECED3|-.13,.24,.10|C 0 -36 0 13 5 m;R 0 -34 0 0 10 0 3.5 m;B 0 24 0 26 32 16 a;E 0 40 0 13 6 8 a;B 0 30 9 18 11 2 d;B 0 30 11 14 7 1 w;B -5 15 9 3 7 2 m;E 6 14 9 4 4 2 w;R 6 10 11 6 17 11 .7 d
+bollard|#CF7144|#ECD69B|#BCCDD2|.10,.30,.20|L 0 0 0 0,-34/12,-34/8,-24/8,24/6,34/0,35 a;C 0 19 0 8.5 8 w;C 0 -33 0 15 4 m;O 0 1 0 8 .6 m xz
+road_sign|#347D66|#EBDBAF|#BFCED4|-.06,.35,.12|R 0 -40 0 0 30 0 3 m;OCTAGON 0 18 0 28 4 a;ARROW -16 17 4 30 w;B 0 -41 0 22 3 22 m
+speed_bump|#E2B52D|#394B56|#C0CFD4|.05,.70,.08|B 0 -14 0 87 4 38 d;HUMP 86 35 14 a;B -29 -5 0 12 2 37 d;B 0 -5 0 12 2 37 d;B 29 -5 0 12 2 37 d;E -38 -10 13 2 1 2 m;E 38 -10 13 2 1 2 m
+manhole_cover|#686A7C|#A58A62|#C0CDD2|.03,.77,.12|C 0 -4 0 35 7 a;O 0 0 0 32 2 w xz;RADIALGRATE 27 5;R -26 1 0 26 1 0 1 d;R 0 1 -26 0 1 26 1 d;B -19 2 0 7 2 4 d;B 19 2 0 7 2 4 d
+drain_grate|#67838B|#D0B27B|#BCCDD2|.12,.74,.08|B -37 -6 0 7 9 48 a;B 37 -6 0 7 9 48 a;B 0 -6 -22 72 9 5 a;B 0 -6 22 72 9 5 a;G -30 -3 0 11 1 6 0 3 3 40 m;B 0 -4 0 71 3 3 w
+traffic_cone|#EC7533|#EEE0BA|#BACAD2|-.10,.35,.18|B 0 -34 0 43 5 43 d;L 0 0 0 0,-31/17,-31/11,-8/0,-8 a;L 0 0 0 0,-8/11,-8/8,7/0,7 w;L 0 0 0 0,7/8,7/3,31/0,31 a;O 0 31 0 3 1 m xz
+road_barrier|#D8653C|#E9D9B0|#BFCDD3|.04,.35,.13|B 0 13 0 79 15 5 a;STRIPES 13 79 15 5;R -25 6 0 -36 -29 12 2 m;R -25 6 0 -14 -29 -12 2 m;R 25 6 0 14 -29 12 2 m;R 25 6 0 36 -29 -12 2 m;E -31 27 0 5 5 5 g;E 31 27 0 5 5 5 g
+guardrail|#A9BEC8|#537C91|#C3D0D4|.03,.43,.10|CORRUGATED 93 0 0;B -31 -20 -4 7 37 9 w;B 31 -20 -4 7 37 9 w;B -31 -38 -4 18 4 20 m;B 31 -38 -4 18 4 20 m;E -31 0 4 2 2 1 d;E 31 0 4 2 2 1 d
+pedestrian_signal|#3F657B|#DBB35E|#C0CED4|.05,.24,.13|R -19 -38 0 -19 28 0 3 m;R -19 23 0 0 23 0 2.5 m;B 4 15 0 27 39 13 a;B 4 15 8 22 34 2 d;PERSON 4 15 10;B -19 -38 0 20 4 20 m;B -17 0 4 7 10 4 w
+street_name_sign|#357F9E|#E9DAB6|#BFCDD3|-.04,.37,.13|R 0 -41 0 0 38 0 3 m;B -10 22 0 54 14 4 a;B 17 7 -2 51 13 4 w;ARROW -28 22 3 35 w;ARROW 2 7 1 32 a;E 0 40 0 5 5 5 w;B 0 -42 0 23 4 23 m
+bus_shelter|#735D9D|#94B9B2|#C0CED4|.03,.43,.10|B 0 29 0 88 6 50 a;R -35 -30 -19 -35 27 -19 2 m;R 35 -30 -19 35 27 -19 2 m;R -35 -30 19 -35 27 19 2 m;R 35 -30 19 35 27 19 2 m;B 0 -1 -20 72 51 2 w;B -35 -1 0 2 51 38 w;B 0 -16 0 59 4 17 t;R -21 -29 0 -21 -18 0 2 m;R 21 -29 0 21 -18 0 2 m;B 25 4 -17 17 31 2 a;B 25 8 -15 12 12 1 g
+telephone_booth|#2F7B91|#E2CB9B|#C0CFD4|.04,.34,.10|B 0 -36 0 40 5 36 a;B 0 34 0 44 6 39 a;B 0 40 0 34 6 31 a;R -18 -34 -16 -18 32 -16 2.3 a;R 18 -34 -16 18 32 -16 2.3 a;R -18 -34 16 -18 32 16 2.3 a;R 18 -34 16 18 32 16 2.3 a;B 0 0 -17 35 61 1 v;B -18 0 0 1 61 31 v;B 18 0 0 1 61 31 v;B 0 17 18 36 2 2 a;B 0 -4 18 36 2 2 a;B 0 -24 18 36 2 2 a;R 0 -33 18 0 31 18 1.5 a;B -6 6 -13 14 23 5 w;T -12,17,-9/-16,17,-9/-16,0,-9/-12,0,-9 2.5 d;B 11 -4 20 2 11 2 m
+public_drinking_fountain|#319783|#E7D8B7|#C1D0D6|.06,.40,.15|L 0 0 0 0,-34/17,-34/9,-28/7,10/0,10 a;BOWL 0 16 0 28 20 9 m;R 12 19 -9 12 31 -9 2 m;T 12,31,-9/12,35,-5/6,35,-2 2 m;E 6 35 -1 3 2 2 w;R -17 14 -5 -17 23 -5 1.5 m;B 0 -36 0 39 4 32 w;O -2 8 0 4 .8 d xz
+bicycle_rack|#C27846|#557D98|#C0CFD4|.04,.62,.12|R -38 -25 -22 -38 -25 22 3 a;R 38 -25 -22 38 -25 22 3 a;R -38 -25 0 38 -25 0 2.5 m;BIKELOOPS 4;B -38 -28 0 12 4 48 w;B 38 -28 0 12 4 48 w
+parking_boom_gate|#D4A531|#2F6286|#C1CDD3|-.04,.35,.16|B -30 -12 0 23 46 25 w;B -30 14 0 26 7 29 a;E -30 9 16 9 9 3 m;BOOM -30 13 14 83;B -30 -38 0 34 5 33 m;E -30 26 0 5 5 5 r
+speed_camera|#DCA22C|#394D63|#C0CDD4|.06,.30,.14|R -13 -37 -4 -13 5 -4 4 m;B 0 19 0 30 36 23 a;B 0 20 13 25 30 3 d;E 0 27 16 8 8 2 m;E 0 27 18 5 5 1 v;B 0 9 16 16 9 2 w;B 0 40 0 37 5 31 a;R -13 -13 -4 16 -13 -4 2 m;B 16 -13 -4 4 15 13 a;B -13 -39 -4 25 4 24 m
+cctv_camera|#D6D5C7|#527B92|#C0CDD4|-.12,.40,.22|B -30 -3 -7 6 31 26 w;R -27 -5 -7 4 -5 -7 3 m;R 4 -5 -7 4 11 -7 2.5 m;B 13 19 -6 43 16 22 a;B 16 30 -6 53 4 29 w;B 36 19 -6 4 18 24 d;E 39 19 -6 1.5 7 7 v;B 4 8 -6 14 5 14 m;R -27 -8 -6 -14 -19 -6 1.5 m
+emergency_call_pillar|#D3653F|#E2C384|#BCCDD3|.04,.28,.10|B 0 -1 0 24 76 20 a;B 0 14 11 17 29 3 d;B 0 19 13 13 14 2 w;G -4 21 15 3 3 4 4 1 1 2 d;E 0 0 14 5 5 2 r;B 0 -21 11 15 9 2 w;B 0 40 0 29 7 25 w;E 0 47 0 7 5 6 v;B 0 -41 0 34 5 30 m
+sand_bin|#D7B03B|#597B8F|#BECED3|.05,.40,.13|B 0 -10 0 59 34 43 a;HINGEDLID 59 43;B 0 -3 23 30 17 2 w;B -17 -31 0 9 8 31 d;B 17 -31 0 9 8 31 d;SAND 0 8 0
+ tree_grate|#477B70|#BCA171|#BFCED2|.06,.77,.15|TREEGRATE 35 12;O 0 0 0 13 2 w xz;B -34 -4 0 4 8 72 a;B 34 -4 0 4 8 72 a;B 0 -4 -34 64 8 4 a;B 0 -4 34 64 8 4 a
+utility_pole|#9E7853|#47788F|#BCCDD3|.07,.29,.13|R 0 -43 0 0 38 0 4 t;R -30 28 0 30 28 0 3 t;R -23 16 0 23 16 0 2.5 t;INSULATOR -26 34 0;INSULATOR 0 34 0;INSULATOR 26 34 0;INSULATOR -19 22 0;INSULATOR 19 22 0;C 11 3 -3 10 23 a;R 0 16 -2 11 16 -3 2 m;T -26,37,0/-26,43,0/-8,46,0/0,37,0 1 d;T 26,37,0/26,42,0/15,44,-3/11,15,-3 1 d;B 0 -41 0 21 5 21 m
+sewer_vent|#507A8F|#D1B56E|#C2CFD4|-.08,.34,.18|C 0 -33 0 17 6 m;C 0 -3 0 8 55 a;L 0 0 0 0,25/18,25/10,34/0,36 w;VENTS 14 27;O 0 23 0 17 1.5 m xz;B 0 -14 9 9 13 1 w
+"""
+_STREET_MAP={}
+for row in _STREET_ROWS.strip().splitlines():
+    key,main,second,metal,pose,recipe=row.strip().split('|');_STREET_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
+assert set(_STREET_MAP)==set(_GROUPS['street'])
+for key,(main,*_) in _STREET_MAP.items():COLORS[key]=main
+_PRE_STREET_GEOMETRY=geometry
+
+def _street_geometry(spec):
+    main,second,metal,pose,recipe=_STREET_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),w=_linear(second),m=_linear(metal),d=_linear('#253D4B'),t=_linear('#A27B4D'),g=_linear('#E5B73B'),r=_linear('#E6634E'),v=_linear('#65B4A3'))
+    for command in recipe.split(';'):
+        a=command.split();op=a[0]
+        if op=='SIGNAL':
+            x,y,z,r=map(float,a[1:5]);c=a[5];b.E((x,y,z),(r,r,2),c);b.add(b.tube([(x+r*math.cos(t),y+r*math.sin(t),z+2) for t in np.linspace(0,math.pi,20)],1.5,False,10),c='w')
+        elif op=='BARRELBOX':
+            r,h,depth=map(float,a[1:4]);c=a[4]
+            for j in range(24):
+                t=j*math.pi/24;u=(j+1)*math.pi/24;_sport_face(b,[(r*math.cos(t),10+h*math.sin(t),-depth/2),(r*math.cos(t),10+h*math.sin(t),depth/2),(r*math.cos(u),10+h*math.sin(u),depth/2),(r*math.cos(u),10+h*math.sin(u),-depth/2)],c)
+        elif op=='KEYPAD':
+            x,y,z,nx,ny,sx,sz=map(float,a[1:8])
+            for i in range(int(nx)):
+                for j in range(int(ny)):b.B((x+i*sx,y,z-j*sz),(sx*.65,2,sz*.65),'d')
+        elif op=='TRIPODARMS':
+            x,y,z,r=map(float,a[1:5])
+            for t in (0,math.tau/3,math.tau*2/3):b.R((x,y,z),(x,y+r*math.sin(t),z+r*math.cos(t)),2.5,'m');b.E((x,y,z),(5,5,5),'w')
+        elif op=='OCTAGON':
+            x,y,z,r,depth=map(float,a[1:6]);c=a[6];_tool_prism(b,[(x+r*math.cos(t+math.pi/8),y+r*math.sin(t+math.pi/8)) for t in np.linspace(0,math.tau,8,endpoint=False)],depth,c);b.parts[-1][0][0][:,2]+=z
+        elif op=='ARROW':
+            x,y,z,width=map(float,a[1:5]);c=a[5];_tool_prism(b,[(x,y-2),(x+width*.65,y-2),(x+width*.65,y-6),(x+width,y),(x+width*.65,y+6),(x+width*.65,y+2),(x,y+2)],1,c);b.parts[-1][0][0][:,2]+=z
+        elif op=='HUMP':
+            w,d,h=map(float,a[1:4]);c=a[4]
+            for i in range(16):
+                t=i*math.pi/16;u=(i+1)*math.pi/16;_sport_face(b,[(-w/2,-12+h*math.sin(t),d/2*math.cos(t)),(w/2,-12+h*math.sin(t),d/2*math.cos(t)),(w/2,-12+h*math.sin(u),d/2*math.cos(u)),(-w/2,-12+h*math.sin(u),d/2*math.cos(u))],c)
+        elif op=='RADIALGRATE':
+            r,n=map(float,a[1:3])
+            for k in range(1,int(n)+1):b.O((0,1,0),k*r/n,.75,'d','xz')
+        elif op=='STRIPES':
+            y,w,h,z=map(float,a[1:5])
+            for x in np.arange(-w/2+9,w/2-5,16):_sport_face(b,[(x-5,y-h/2,z),(x+1,y-h/2,z),(x+10,y+h/2,z),(x+4,y+h/2,z)],'w')
+        elif op=='CORRUGATED':
+            width,y,z=map(float,a[1:4]);points=[(-10,-1),(-7,3),(-2,3),(0,-1),(2,-1),(4,3),(8,3),(11,-1)]
+            for (yy,zz),(yyy,zzz) in zip(points,points[1:]):_sport_face(b,[(-width/2,y+yy,z+zz),(width/2,y+yy,z+zz),(width/2,y+yyy,z+zzz),(-width/2,y+yyy,z+zzz)],'a')
+        elif op=='PERSON':
+            x,y,z=map(float,a[1:4]);b.E((x,y+9,z),(3,3,1),'v');b.R((x,y+4,z),(x,y-3,z),2,'v');b.R((x,y-2,z),(x-6,y-11,z),1.5,'v');b.R((x,y-2,z),(x+6,y-11,z),1.5,'v');b.R((x,y+3,z),(x-7,y-1,z),1.3,'v');b.R((x,y+3,z),(x+7,y+6,z),1.3,'v')
+        elif op=='BOWL':x,y,z,rx,rz,d=map(float,a[1:7]);_care_bowl(b,np.array((x,y,z)),rx,rz,d,a[7])
+        elif op=='BIKELOOPS':
+            n=int(a[1])
+            for x in np.linspace(-30,30,n):pts=[(x,-25,-19),(x,-5,-19)]+[(x,-5+19*math.sin(t),19*math.cos(t)) for t in np.linspace(math.pi,0,20)]+[(x,-25,19)];b.add(b.tube(pts,2.3,False,12),c='a')
+        elif op=='BOOM':
+            x,y,z,w=map(float,a[1:5]);start=len(b.parts);b.B((w/2,0,0),(w,6,5),'w')
+            for xx in np.arange(7,w,16):b.B((xx,0,3),(8,6,1),'r')
+            angle=.26;rot=np.array(((math.cos(angle),-math.sin(angle),0),(math.sin(angle),math.cos(angle),0),(0,0,1)))
+            for part in b.parts[start:]:vv=part[0][0];vv[:,:3]=vv[:,:3]@rot.T+(x,y,z);vv[:,3:]=vv[:,3:]@rot.T
+        elif op=='HINGEDLID':
+            w,d=map(float,a[1:3]);b.B((0,9,0),(w+5,5,d+5),'w');vv=b.parts[-1][0][0];pivot=np.array((0,9,-d/2));t=-.55;rot=np.array(((1,0,0),(0,math.cos(t),-math.sin(t)),(0,math.sin(t),math.cos(t))));vv[:,:3]=(vv[:,:3]-pivot)@rot.T+pivot;vv[:,3:]=vv[:,3:]@rot.T
+        elif op=='SAND':
+            x,y,z=map(float,a[1:4]);b.E((x,y-4,z),(24,8,17),'w')
+        elif op=='TREEGRATE':
+            r,hole=map(float,a[1:3]);b.O((0,0,0),r,2,'a','xz')
+            for t in np.linspace(0,math.tau,24,endpoint=False):b.R((hole*math.cos(t),0,hole*math.sin(t)),(r*math.cos(t),0,r*math.sin(t)),1.2,'a')
+            for radius in (20,27):b.O((0,0,0),radius,.9,'a','xz')
+        elif op=='INSULATOR':
+            x,y,z=map(float,a[1:4]);b.C((x,y,z),2.5,9,'w')
+            for yy in (-3,0,3):b.C((x,y+yy,z),4,1.4,'w')
+        elif op=='VENTS':
+            r,y=map(float,a[1:3])
+            for t in np.linspace(0,math.tau,12,endpoint=False):b.R((r*math.cos(t),y-5,r*math.sin(t)),(r*math.cos(t),y+5,r*math.sin(t)),1.5,'m')
+        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
+        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
+        else:_parse(b,command)
+    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
+    out=[]
+    for (vv,ix),tint,mm,rr in b.parts:
+        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T;mm,rr=(.62,.28) if tint==b.colors['m'] else (.025,.53);out.append(((vv,ix),tint,mm,rr))
+    return out
+
+def geometry(spec,color,base_parts):return _street_geometry(spec) if spec.key in _STREET_MAP else _PRE_STREET_GEOMETRY(spec,color,base_parts)
+CANDIDATE_REVISION='46.visual.2.street.complete'
+
+
+# Focused review corrections: working heads dominate instead of repeated thin rods/cabs.
+_B03FIX_ROWS=r"""
+loom_reed|#AD7852|#82AFC2|#C0D0D6|.12,.56,.19|B 0 -17 0 85 7 9 a;B 0 17 0 85 7 9 a;REEDTEETH 38 30;B -42 0 0 5 37 9 a;B 42 0 0 5 37 9 a;R -35 -20 5 35 -20 5 1 w;R -35 20 5 35 20 5 1 w
+heddle_frame|#5C83AA|#DCC292|#C1CED5|-.06,.35,.10|B 0 -34 0 59 6 10 a;B 0 34 0 59 6 10 a;R -28 -31 0 -28 31 0 1.6 a;R 28 -31 0 28 31 0 1.6 a;HEDDLES 5;O -19 38 0 4 1.2 w xy;O 19 38 0 4 1.2 w xy
+etching_needle|#526E96|#DAC394|#C4D2D7|-.90,.35,.18|L 0 0 0 0,-32/5,-32/6,-24/5,-4/3,0/0,0 a;L 0 0 0 0,-4/3,-4/3,16/.6,40/0,43 m;O 0 -7 0 5 1.4 w xz;O 0 -14 0 5.5 1 w xz;O 0 -21 0 5.7 1 w xz;B 0 -15 6 4 10 1 w
+engraving_burin|#B97C49|#517B8E|#C3D0D6|.78,.46,.15|E 0 -22 0 16 13 13 a;L 0 0 0 0,-22/10,-22/7,-9/4,-5/0,-5 a;O 0 -5 0 5 1.5 w xz;BURINBLADE;B -4 -21 12 5 10 2 w
+engraving_roulette|#9B506C|#DAB76C|#C1D0D6|-.48,.48,.10|L 0 0 0 0,-37/6,-37/7,-28/5,-6/0,-5 a;O 0 -7 0 5 1.3 w xz;R 0 -5 0 -5 8 -2 2.3 m;R -5 8 -2 -5 20 -2 2.3 m;R -5 20 -2 0 20 -2 2 m;ROULETTE 0 22 0 16 32;E 0 22 4 3 3 2 w;R -4 -28 4 4 -28 4 .7 w
+ drypoint_burnisher|#4F998B|#D6B16B|#C2D1D6|1.02,.40,.15|L 0 0 0 0,-35/6,-35/7,-24/5,-2/0,0 a;O 0 -3 0 5 1.4 w xz;T 0,-2,0/0,9,0/4,17,0 2.7 m;BURNISHER;B 0 -18 7 4 13 1 w
+combine_harvester|#C2932B|#385F84|#C1D1D6|-.02,.40,.12|B -7 -1 -8 46 24 32 a;B -20 18 -8 24 13 29 a;B 14 14 -7 20 25 27 w;B 15 18 8 16 15 2 v;B 14 29 -7 26 4 32 a;W -21,20 -21 18 12 3;COMBINEREEL 0 -4 27 83 15;B 0 -18 30 87 4 22 w;T -27,12,-14/-41,20,-14/-51,20,-14 3.5 a;L -17 0 -7 0,9/17,9/18,21/0,21 a;B -6 -4 10 14 3 1 d
+reaper_binder|#C16D44|#DCC48B|#C1CED4|.04,.56,.16|B -7 -15 0 74 4 40 a;W -19,22 -26 17 12 3;R -36 -12 22 32 -12 22 2 m;CUTTER -34 -10 25 21;CONVEYOR -9 -9 0 48 28 7 w;T 17,-9,-15/17,15,-15/17,23,0/17,15,15 2.5 m;R 14 17 -12 30 -7 9 1.8 a;E 27 1 6 8 17 9 w;O 27 1 6 9 1.5 a xz;R -43 -15 0 -55 -5 0 2 w
+forage_harvester|#4C9783|#D6B564|#C3D0D4|.04,.52,.15|B -16 -4 -12 35 27 27 a;B 9 11 -14 23 25 28 w;B 9 16 1 17 15 2 v;W -22,15 -24 15 11 3;FORAGEHEAD 1 -4 24 24;T -18,8,-18/-18,31,-18/-9,42,-15/18,43,-10/34,33,-5 4.5 a;B 34 30 -5 11 7 13 w;B -20 13 -11 31 5 27 a;R 8 -23 -1 8 -9 17 1.5 m
+beet_harvester|#9B5869|#C9AD69|#C3D0D5|.04,.60,.13|B -17 -9 -11 35 11 26 a;W -26,21 -25 16 10 3;BEETCAGE 12 10 0 31 27 31;CONVEYOR -17 -1 19 30 21 15 w;LIFTER -31 -15 30;LIFTER -12 -15 30;LIFTER 7 -15 30;R 31 23 -10 35 33 -15 2 m;B -26 12 -14 16 20 22 w;B -26 15 -2 12 12 2 v
+cotton_picker|#D4C493|#76558F|#C2D0D5|.03,.44,.14|B -13 -8 -5 42 17 34 w;W -23,20 -26 20 12 3;COTTONBASKET -15 16 -10 46 34 37;B 18 11 -7 21 22 26 a;B 18 15 7 16 15 2 v;B 18 25 -7 27 4 31 w;PICKERDRUM -19 -9 28;PICKERDRUM 0 -9 28;PICKERDRUM 19 -9 28;T -19,1,27/-19,18,15/-20,31,-2 3 a;T 0,1,27/0,18,15/-8,31,-2 3 a
+corn_picker|#4B7DA5|#D6A849|#C2D0D6|-.04,.57,.12|B -4 -10 -16 43 22 30 a;W -17,20 -26 18 11 3;B -17 14 -19 21 24 24 w;B -17 18 -5 16 14 2 v;B -17 28 -19 27 4 29 a;CORNHEAD 0 -10 22 65 43;CONVEYOR 16 2 -17 19 21 33 w;B 17 24 -27 23 11 25 w;R 17 4 -17 17 25 -29 2 m
+"""
+_B03FIX_MAP={}
+for row in _B03FIX_ROWS.strip().splitlines():
+    key,main,second,metal,pose,recipe=row.strip().split('|');_B03FIX_MAP[key]=(main,second,metal,tuple(map(float,pose.split(','))),recipe)
+for key,(main,*_) in _B03FIX_MAP.items():COLORS[key]=main
+_PRE_B03FIX_GEOMETRY=geometry
+
+def _b03fix_geometry(spec):
+    main,second,metal,pose,recipe=_B03FIX_MAP[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),w=_linear(second),m=_linear(metal),d=_linear('#2C414A'),v=_linear('#77B5C1'),g=_linear('#D5AC52'),r=_linear('#BE6350'))
+    for command in recipe.split(';'):
+        a=command.split();op=a[0]
+        if op=='REEDTEETH':
+            half,h=map(float,a[1:3])
+            for x in np.linspace(-half,half,39):b.B((x,0,0),(.8,h,4),'m')
+        elif op=='HEDDLES':
+            n=int(a[1])
+            for x in np.linspace(-20,20,n):
+                b.R((x,-31,0),(x,-7,0),.85,'m');b.R((x,7,0),(x,31,0),.85,'m');b.add(b.tube([(x+3*math.cos(t),7*math.sin(t),0) for t in np.linspace(0,math.tau,33)],.85,False,10),c='w')
+        elif op=='BURINBLADE':
+            _tool_prism(b,[(-3,-5),(3,-5),(3,17),(8,31),(5,35),(-1,19)],4,'m');_sport_face(b,[(5,35,-2),(8,31,-2),(8,31,2),(5,35,2)],'w')
+        elif op=='ROULETTE':
+            x,y,z,r,n=map(float,a[1:6]);b.O((x,y,z),r,2,'m','xy');b.O((x,y,z),r*.73,1,'w','xy');b.E((x,y,z),(r*.4,r*.4,2),'m')
+            for t in np.linspace(0,math.tau,int(n),endpoint=False):b.R((x+(r-2)*math.cos(t),y+(r-2)*math.sin(t),z),(x+(r+2)*math.cos(t),y+(r+2)*math.sin(t),z),1,'m')
+        elif op=='BURNISHER':
+            _tool_prism(b,[(1,12),(7,13),(13,24),(13,33),(10,39),(6,35),(3,25)],3,'m');b.E((8,28,0),(4,10,2),'m')
+        elif op=='W':
+            xs=list(map(float,a[1].split(',')));y,z,r,t=map(float,a[2:6])
+            for x in xs:
+                for zz in (-z,z):b.O((x,y,zz),r,t,'d','xy');b.E((x,y,zz),(r*.57,r*.57,t),'m');b.E((x,y,zz+t*.4),(r*.25,r*.25,t),'w')
+        elif op=='COMBINEREEL':
+            x,y,z,w,r=map(float,a[1:6]);b.R((x-w/2,y,z),(x+w/2,y,z),2,'m')
+            for xx in (x-w/2,x+w/2):
+                b.O((xx,y,z),r,1.2,'a','yz')
+                for t in np.linspace(0,math.tau,6,endpoint=False):b.R((xx,y,z),(xx,y+r*math.cos(t),z+r*math.sin(t)),.85,'a')
+            for t in np.linspace(0,math.tau,6,endpoint=False):
+                yy=y+r*math.cos(t);zz=z+r*math.sin(t);b.R((x-w/2,yy,zz),(x+w/2,yy,zz),1,'a')
+                for xx in np.linspace(x-w/2+3,x+w/2-3,14):b.R((xx,yy,zz),(xx,yy-5,zz+2),.6,'m')
+        elif op=='CUTTER':
+            x,y,z,n=map(float,a[1:5])
+            for i in range(int(n)):_sport_face(b,[(x+i*3,y,z),(x+i*3+3,y,z),(x+i*3+1.5,y,z+6)],'m')
+        elif op=='CONVEYOR':
+            x,y,z,w,d,h=map(float,a[1:7]);_sport_face(b,[(x-w/2,y,z-d/2),(x+w/2,y,z-d/2),(x+w/2,y+h,z+d/2),(x-w/2,y+h,z+d/2)],'d')
+            for zz in np.linspace(-d/2,d/2,8):yy=y+h*(zz+d/2)/d;b.R((x-w/2,yy,z+zz),(x+w/2,yy,z+zz),1.5,'w')
+            for xx in (-w/2,w/2):b.R((x+xx,y,z-d/2),(x+xx,y+h,z+d/2),2,'a')
+        elif op=='FORAGEHEAD':
+            x,y,z,r=map(float,a[1:5])
+            for xx in (-r*.7,r*.7):
+                b.C((x+xx,y,z),r*.65,7,'a');b.O((x+xx,y+4,z),r*.65,1,'w','xz')
+                for t in np.linspace(0,math.tau,12,endpoint=False):b.R((x+xx+r*.55*math.cos(t),y+3,z+r*.55*math.sin(t)),(x+xx+r*.75*math.cos(t),y+3,z+r*.75*math.sin(t)),1,'m')
+            b.B((x,y+5,z-12),(r*2.7,9,7),'w')
+        elif op=='BEETCAGE':
+            x,y,z,w,h,d=map(float,a[1:7])
+            for yy in (-h/2,h/2):b.B((x,y+yy,z),(w,3,d),'a')
+            for xx in (-w/2,w/2):
+                for zz in np.linspace(-d/2,d/2,8):b.R((x+xx,y-h/2,z+zz),(x+xx,y+h/2,z+zz),.8,'m')
+            for zz in (-d/2,d/2):
+                for xx in np.linspace(-w/2,w/2,8):b.R((x+xx,y-h/2,z+zz),(x+xx,y+h/2,z+zz),.8,'m')
+        elif op=='LIFTER':
+            x,y,z=map(float,a[1:4]);b.R((x-5,y-4,z+8),(x-2,y+3,z-10),1.8,'m');b.R((x+5,y-4,z+8),(x+2,y+3,z-10),1.8,'m');b.O((x,y+5,z-15),7,1,'a','yz')
+        elif op=='COTTONBASKET':
+            x,y,z,w,h,d=map(float,a[1:7]);b.B((x,y-h/2,z),(w,3,d),'a');b.B((x,y+h/2,z),(w+5,3,d+5),'a')
+            for xx in (-w/2,w/2):
+                for zz in np.linspace(-d/2,d/2,8):b.R((x+xx,y-h/2,z+zz),(x+xx,y+h/2,z+zz),1,'w')
+            for zz in (-d/2,d/2):
+                for xx in np.linspace(-w/2,w/2,10):b.R((x+xx,y-h/2,z+zz),(x+xx,y+h/2,z+zz),1,'w')
+        elif op=='PICKERDRUM':
+            x,y,z=map(float,a[1:4]);b.C((x,y,z),7,23,'a');b.O((x,y+12,z),7,1,'m','xz');b.O((x,y-12,z),7,1,'m','xz')
+            for yy in (-7,0,7):
+                for t in np.linspace(0,math.tau,8,endpoint=False):b.R((x+6*math.cos(t),y+yy,z+6*math.sin(t)),(x+10*math.cos(t),y+yy,z+10*math.sin(t)),.7,'m')
+        elif op=='CORNHEAD':
+            x,y,z,w,d=map(float,a[1:6]);b.B((x,y,z-d/2),(w,8,8),'a')
+            for xx in np.linspace(-w/2+5,w/2-5,4):
+                _sport_face(b,[(x+xx-6,y,z-d/2),(x+xx+6,y,z-d/2),(x+xx,y-4,z+d/2)],'w');_sport_face(b,[(x+xx-6,y,z-d/2),(x+xx,y+9,z-d*.1),(x+xx,y-4,z+d/2)],'a');_sport_face(b,[(x+xx+6,y,z-d/2),(x+xx,y+9,z-d*.1),(x+xx,y-4,z+d/2)],'a')
+        elif op=='L':b.L(list(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
+        elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
+        else:_parse(b,command)
+    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
+    out=[]
+    for (vv,ix),tint,mm,rr in b.parts:
+        vv=vv.copy();vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T;mm,rr=(.67,.27) if tint==b.colors['m'] else (.025,.52);out.append(((vv,ix),tint,mm,rr))
+    return out
+
+def geometry(spec,color,base_parts):return _b03fix_geometry(spec) if spec.key in _B03FIX_MAP else _PRE_B03FIX_GEOMETRY(spec,color,base_parts)
+CANDIDATE_REVISION='46.visual.2.b03_followup.complete'
--- before/src/observatory_panel.py
+++ after/src/observatory_panel.py
@@ -3,24 +3,26 @@
 from copy import deepcopy
 from pathlib import Path
 import time
+from shiboken6 import isValid
 from PySide6.QtCore import Qt,QTimer,QSize,QRect
 from PySide6.QtGui import QPainter,QColor,QActionGroup
 from PySide6.QtWidgets import (QWidget,QFrame,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,
-    QListWidget,QListWidgetItem,QSlider,QComboBox,QFileDialog,QMessageBox,QApplication,QStackedWidget,QScrollArea,QSizePolicy,QWidgetAction,QCheckBox,QRadioButton,QLayout)
-from i18n import translate as t,get_language
+    QListWidget,QListWidgetItem,QSlider,QComboBox,QFileDialog,QMessageBox,QApplication,QStackedWidget,QScrollArea,QSizePolicy,QWidgetAction,QCheckBox,QRadioButton,QLayout,QStyle,QStyleOptionButton,QDialog)
+from emoji_widgets47 import EmojiLabel as QLabel
+from i18n import translate as t,get_language,translate_pair,provider_language
 from typography import app_font
 from ui_layout import OrbitComboBox as QComboBox,ResponsiveRow,PageStack as QStackedWidget
 
 
 def tr(ko,en):
-    return en if get_language()=='en' else ko
+    return translate_pair(ko,en)
 
 
 def present_event(event,private=False):
     """저장 원문은 유지하고 표시 사본만 정리합니다."""
     from orbit_features import clean_chat_title
     if private:
-        keys=('id','target','time','before','after','kind','role','activity_type','activity_action')
+        keys=('id','target','time','before','after','kind','role','activity_type','activity_action','speed_before','speed_after')
         value={key:deepcopy(event[key]) for key in keys if key in event}
         value.update(chat_name=tr('비공개 채팅','Private chat'),task_summary='',reason=tr('프라이버시 모드에서 설명을 가렸습니다.','Details hidden in privacy mode.'))
         return value
@@ -177,7 +179,8 @@
         target=last.get('target')
         selected=snapshot.get('selected',{}).get(target,{})
         executed=snapshot.get('executed',{}).get(target,{})
-        def setting(value):return str(value.get('model') or tr('미확인','Unknown'))+' / '+str(value.get('effort') or tr('미확인','Unknown'))
+        from notice_format import display_model,friendly_effort
+        def setting(value):return display_model(value.get('model'))+' / '+friendly_effort(value.get('effort'))
         self.observations.setText(tr('선택한 설정','Selected settings')+'\n'+(setting(selected) if selected else tr('선택 기록이 아직 없습니다.','No selection has been recorded yet.'))+'\n\n'+tr('최근 실행에서 확인','Observed in the latest run')+'\n'+(setting(executed) if executed else tr('실행 기록이 아직 없습니다.','No execution has been recorded yet.')))
         self.agents.fit_rows()
         summary=features.away_summary()
@@ -228,9 +231,9 @@
         self.install_navigation();self.install_controls();self.apply_text_size();self.feed_scene()
     def install_navigation(self):
         window=self.controller.window;layout=window.layout();tabs=window.tabs
-        layout.removeWidget(tabs);wrapper=QWidget();row=QHBoxLayout(wrapper);row.setContentsMargins(0,0,0,0)
+        page_index=layout.indexOf(tabs);layout.removeWidget(tabs);wrapper=QWidget();row=QHBoxLayout(wrapper);row.setContentsMargins(0,0,0,0)
         navigation=QFrame();navigation.setObjectName('navigationSurface')
-        nav=QVBoxLayout(navigation);nav.setContentsMargins(8,12,8,12);nav.setSpacing(4)
+        nav=QVBoxLayout(navigation);nav.setContentsMargins(8,12,8,12);nav.setSpacing(8)
         # 작은 창에서도 항목을 압축하지 않고 원래 탐색 프레임을 스크롤합니다.
         nav.setSizeConstraint(QLayout.SizeConstraint.SetMinimumSize)
         self.navigation_scroll=QScrollArea();self.navigation_scroll.setObjectName('navigationScroll')
@@ -240,14 +243,16 @@
         self.navigation_scroll.setMinimumWidth(172);self.navigation_scroll.setMaximumWidth(204)
         self.navigation_scroll.setWidget(navigation);row.addWidget(self.navigation_scroll)
         self.stack=QStackedWidget();self.stack.setSizePolicy(QSizePolicy.Policy.Expanding,QSizePolicy.Policy.Ignored);self.stack.addWidget(self.panel);self.stack.addWidget(tabs);self.stack.setCurrentIndex(1);row.addWidget(self.stack,1);tabs.tabBar().hide()
-        self.observatory_button=QPushButton(tr('작업 현황','Overview'));self.observatory_button.setCheckable(True);self.observatory_button.clicked.connect(lambda:(self.stack.setCurrentIndex(0),self.update_navigation()));nav.addWidget(self.observatory_button)
+        # Keep the private snapshot backend for bookmarks/replay; remove its old scene page from navigation.
+        self.observatory_button=QPushButton(tr('작업 현황','Overview'),navigation);self.observatory_button.setCheckable(True);self.observatory_button.setEnabled(False);self.observatory_button.hide()
         self.nav_buttons=[]
         for index,ko,en in ((0,'변경 기록','Activity'),(1,'사용 한도','Usage')):
             button=QPushButton(tr(ko,en));button.setMinimumWidth(130);button.setCheckable(True);button.clicked.connect(lambda checked=False,i=index:self.open_page(i));nav.addWidget(button);self.nav_buttons.append(button)
-        self.bookmarks=QPushButton(tr('★ 보관한 기록','★ Bookmarks'));self.bookmarks.clicked.connect(self.show_bookmarks);nav.addSpacing(12);nav.addWidget(self.bookmarks)
+        self.bookmarks=QPushButton(tr('★ 보관한 기록','★ Bookmarks'));self.bookmarks.clicked.connect(self.show_bookmarks);nav.addWidget(self.bookmarks)
         self.all_records=QPushButton(tr('전체 기록','All activity'));self.all_records.clicked.connect(self.show_all);nav.addWidget(self.all_records);nav.addStretch()
         tabs.currentChanged.connect(self.update_navigation);self.stack.currentChanged.connect(self.update_navigation)
-        self.update_navigation();layout.addWidget(wrapper,1)
+        tabs.currentChanged.connect(self.stack.reveal)
+        self.update_navigation();layout.insertWidget(page_index,wrapper,1)
     def update_navigation(self,*_):
         observatory=self.stack.currentIndex()==0
         self.observatory_button.setChecked(observatory)
@@ -258,27 +263,29 @@
     def install_controls(self):
         from PySide6.QtWidgets import QMenu
         c=self.controller;self.ui_labels=[]
-        self.controls=QFrame();self.controls.setObjectName('controlsBar');rows=QVBoxLayout(self.controls);rows.setContentsMargins(12,10,12,10);rows.setSpacing(8);c.window.layout().insertWidget(1,self.controls)
+        self.controls=QFrame();self.controls.setObjectName('controlsBar');rows=QVBoxLayout(self.controls);rows.setContentsMargins(12,10,12,10);rows.setSpacing(16);rows.setAlignment(Qt.AlignmentFlag.AlignTop);c.window.layout().insertWidget(1,self.controls)
         preference_groups=[]
-        c.window.layout().itemAt(0).layout().removeWidget(c.window.language_combo)
+        c.window.header_layout.removeWidget(c.window.language_combo)
         def group(ko,en,widget):
-            container=QWidget();layout=QHBoxLayout(container);layout.setContentsMargins(0,0,0,0);layout.setSpacing(8);label=QLabel(tr(ko,en));label.setObjectName('sectionCaption');self.ui_labels.append((label,ko,en));layout.addWidget(label);layout.addWidget(widget,1);preference_groups.append(container)
+            container=QWidget();layout=QHBoxLayout(container);layout.setContentsMargins(0,0,0,0);layout.setSpacing(8);label=QLabel(tr(ko,en));label.setObjectName('sectionCaption');label.setFixedWidth(110);label.setWordWrap(True);self.ui_labels.append((label,ko,en));layout.addWidget(label);layout.addWidget(widget,1);preference_groups.append(container)
         group('언어','Language',c.window.language_combo)
         self.theme_combo=QComboBox()
-        for ko,en,value in [('시스템','System','system'),('라이트','Light','light'),('다크','Dark','dark')]:self.theme_combo.addItem(tr(ko,en),value)
+        for ko,en,value in [('자동','Automatic','system'),('라이트','Light','light'),('다크','Dark','dark')]:self.theme_combo.addItem(tr(ko,en),value)
         self.theme_combo.setCurrentIndex(max(0,self.theme_combo.findData(c.settings.values.get('ui_theme','system'))));self.theme_combo.setAccessibleName(tr('화면 테마','Appearance'))
         self.theme_combo.currentIndexChanged.connect(lambda _:self.option('ui_theme',self.theme_combo.currentData()));group('화면 테마','Appearance',self.theme_combo)
         self.appearance_button=QPushButton(tr('색상 꾸미기','Customize colors'))
         self.appearance_button.setAccessibleName(tr('색상과 조명 설정','Colors and ambient light'))
         self.appearance_button.clicked.connect(self.show_appearance)
-        preference_groups[-1].layout().addWidget(self.appearance_button)
+        color_row=QWidget();color_layout=QHBoxLayout(color_row)
+        color_layout.setContentsMargins(0,0,0,0);color_layout.setSpacing(0)
+        color_layout.addSpacing(118);color_layout.addWidget(self.appearance_button,1)
+        preference_groups.append(color_row)
         self.text_size=QComboBox()
         for value in (90,100,115,130,150):self.text_size.addItem(str(value)+'%',value)
         self.text_size.setCurrentIndex(max(0,self.text_size.findData(c.settings.values.get('text_scale',100))));self.text_size.setAccessibleName(tr('글자 크기','Text size'))
-        self.text_size.currentIndexChanged.connect(lambda _:self.option('text_scale',self.text_size.currentData()));group('글자 크기','Text size',self.text_size);self.preferences=ResponsiveRow(preference_groups);rows.addWidget(self.preferences)
+        self.text_size.currentIndexChanged.connect(lambda _:self.option('text_scale',self.text_size.currentData()));group('글자 크기','Text size',self.text_size);self.preferences=ResponsiveRow(preference_groups,maximum_columns=1);rows.addWidget(self.preferences)
         row=QHBoxLayout();row.setSpacing(8);rows.addLayout(row)
-        self.view=QComboBox();self.view.addItem(tr('입체 관측소','3D observatory'),'observatory');self.view.addItem(tr('날짜별 조형','Daily sculpture'),'calendar')
-        self.view.setCurrentIndex(1 if c.settings.values.get('scene_mode','calendar')=='calendar' else 0);self.view.currentIndexChanged.connect(lambda _:self.option('scene_mode',self.view.currentData()));row.addWidget(self.view)
+        self.view=QComboBox(self.controls);self.view.addItem(tr('날짜별 조형','Daily sculpture'),'calendar');self.view.hide()
         self.play=QPushButton();self.play.setCheckable(True);self.play.setChecked(c.settings.values.get('motion_paused',False));self.play.toggled.connect(lambda v:self.option('motion_paused',v));row.addWidget(self.play)
         self.privacy=QPushButton();self.privacy.setCheckable(True);self.privacy.setChecked(c.settings.values.get('broadcast_mode',False));self.privacy.toggled.connect(lambda v:self.option('broadcast_mode',v));row.addWidget(self.privacy)
         self.more=QPushButton(tr('화면 설정','Display settings'));self.menu=QMenu(self.more);self.menu.setTitle(tr('화면 설정','Display settings'));self.more.setMenu(self.menu);row.addWidget(self.more);row.addStretch()
@@ -296,25 +303,25 @@
             action.setDefaultWidget(box);menu.addAction(action);self.menu_rows.append((button,label,ko,en,description_ko,description_en));return action,button
         for key,ko,en,dk,de in [('reduced_motion','움직임 줄이기','Reduce motion','입체 조형의 움직임을 최소화합니다.','Minimize animation of the sculpture.'),('edge_docking','화면 가장자리에 붙이기','Dock at screen edge','가장자리에서는 작게 접고 마우스를 올리면 펼칩니다.','Fold near the edge; hover to expand.'),('notification_sound','알림 소리','Notification sound','변경 알림이 올 때 짧은 소리를 냅니다.','Play a short sound for new notifications.')]:menu_row(self.menu,ko,en,dk,de,key)
         self.add_notice_position_menu(self.menu)
-        self.menu.addSeparator();quality=self.menu.addMenu(tr('성능·화질','Performance and quality'));self.quality_menu=quality;self.quality_group=QActionGroup(self.menu);self.quality_group.setExclusive(True)
-        for value,ko,en,dk,de in [('eco','절전','Eco','움직임을 초당 최대20회로 제한합니다.','Limit animation to 20 frames per second.'),('balanced','균형','Balanced','움직임을 초당 최대30회로 제한합니다.','Limit animation to 30 frames per second.'),('high','고화질','High quality','움직임을 초당 최대60회로 제한합니다.','Limit animation to 60 frames per second.')]:
+        self.menu.addSeparator();quality=self.menu.addMenu(tr('그래픽 옵션','Graphics options'));self.quality_menu=quality;self.quality_group=QActionGroup(self.menu);self.quality_group.setExclusive(True)
+        for value,ko,en,dk,de in [('eco','낮음 · 30 FPS','Low · 30 FPS','초당 30프레임을 목표로 자원 사용을 줄입니다.','Target 30 frames per second with lower resource use.'),('balanced','기본 · 60 FPS','Default · 60 FPS','초당 60프레임을 목표로 재생합니다.','Target 60 frames per second.'),('high','고성능 · 120 FPS','High performance · 120 FPS','초당 120프레임을 목표로 재생합니다. 실제 속도는 기기 성능과 원본 모션에 따라 달라집니다.','Target 120 frames per second. Actual motion depends on hardware and the source artwork.')]:
             action=quality.addAction(tr(ko,en));action.setCheckable(True);action.setData(value);action.setChecked(c.settings.values.get('render_quality','balanced')==value);self.quality_group.addAction(action);action.triggered.connect(lambda checked=False,v=value:self.option('render_quality',v));action.setToolTip(tr(dk,de))
         menu_heading('도움말과 업데이트','Help and updates')
         action,button=menu_row(self.menu,'문제 확인용 파일 저장','Save diagnostic file','개인 원문 없이 진단 ZIP을 저장합니다.','Save a diagnostic ZIP without private source records.');button.clicked.connect(lambda:(self.menu.hide(),self.diagnostics()))
         action,button=menu_row(self.menu,'새 버전 확인','Check for update','공식 저장소에서 새 버전을 확인합니다.','Check the official repository for a newer version.');button.clicked.connect(lambda:(self.menu.hide(),self.check_update()))
         for combo in (self.theme_combo,self.text_size,c.window.language_combo,self.view):combo.setMinimumHeight(38)
         motion=c.window.layout().takeAt(2).layout();c.window.motion_speed_slider.setMaximumWidth(340);motion.addStretch();rows.addLayout(motion)
-        location_row=QHBoxLayout()
         self.location_label=QLabel(tr('네트워크 추정 · 위치 정보 없음','Network estimate · Location unavailable'))
         self.location_label.setWordWrap(True)
         self.location_label.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
         set_ui_style(self.location_label,'font-size:12px;color:#55736b;')
         self.location_button=QPushButton(tr('지역 변경','Change location'))
         self.location_button.clicked.connect(c.show_weather_location)
-        location_row.addWidget(self.location_label,1);location_row.addWidget(self.location_button);rows.addLayout(location_row)
+        self.location_actions=ResponsiveRow([self.location_label,self.location_button])
+        rows.addWidget(self.location_actions)
         for widget in (self.view,self.play,self.privacy,self.more):row.removeWidget(widget)
         rows.removeItem(row);row.deleteLater()
-        self.motion_actions=ResponsiveRow([self.view,self.play,self.privacy,self.more])
+        self.motion_actions=ResponsiveRow([self.play,self.privacy,self.more])
         rows.insertWidget(1,self.motion_actions)
         self.controls.setMinimumWidth(0)
         self.controls.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)
@@ -323,16 +330,32 @@
         self.controls_scroll=QScrollArea();self.controls_scroll.setObjectName('displayPreferences')
         self.controls_scroll.setWidgetResizable(True);self.controls_scroll.setFrameShape(QFrame.Shape.NoFrame)
         self.controls_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
-        self.controls_scroll.setMaximumHeight(260);self.controls_scroll.setWidget(self.controls)
-        c.window.layout().insertWidget(1,self.controls_scroll)
+        self.controls_scroll.setWidget(self.controls)
+        self.controls_dialog=QDialog(c.window)
+        self.controls_dialog.setObjectName('orbitPreferences')
+        self.controls_dialog.setWindowTitle(tr('화면·위젯 설정','Display and widget'))
+        self.controls_dialog.setMinimumSize(620,400);self.controls_dialog.resize(900,460)
+        self.controls_dialog.setWindowModality(Qt.WindowModality.WindowModal)
+        preferences_layout=QVBoxLayout(self.controls_dialog);preferences_layout.setContentsMargins(18,16,18,20)
+        from window_chrome48 import install_dialog_chrome
+        install_dialog_chrome(self.controls_dialog,preferences_layout)
+        preferences_layout.addWidget(self.controls_scroll,1)
         self.controls_toggle=QPushButton(tr('화면·위젯 설정','Display and widget'))
         self.controls_toggle.setCheckable(True)
         self.controls_toggle.setAccessibleName(tr('화면·위젯 설정','Display and widget'))
         self.controls_toggle.setToolTip(tr('테마·언어·글자 크기·움직임·지역을 설정합니다.','Set theme, language, text size, motion and location.'))
-        self.controls_toggle.toggled.connect(self.controls_scroll.setVisible)
-        c.window.layout().itemAt(0).layout().insertWidget(2,self.controls_toggle)
-        self.controls_scroll.hide()
+        self.controls_toggle.toggled.connect(self.show_controls)
+        self.controls_dialog.finished.connect(lambda _:self.controls_toggle.setChecked(False))
+        c.window.header_layout.insertWidget(2,self.controls_toggle)
         self.update_labels()
+    def show_controls(self,visible):
+        if visible:
+            self.apply_text_size()
+            available=self.controller.window.screen().availableGeometry()
+            height=self.controls.layout().sizeHint().height()+self.controls_dialog.chrome.sizeHint().height()+54
+            self.controls_dialog.resize(min(900,available.width()-40),min(available.height()-40,max(400,height)))
+            self.controls_dialog.show();self.controls_dialog.raise_()
+        else:self.controls_dialog.hide()
     def add_notice_position_menu(self,menu):
         """저장한 알림 위치를 네 모서리 중 하나로 선택합니다."""
         self.notice_position_menu=menu.addMenu(tr('알림 위치','Notification position'))
@@ -359,6 +382,11 @@
 
     def update_labels(self):
         c=self.controller
+        self.controls_dialog.setWindowTitle(tr('화면·위젯 설정','Display and widget'))
+        self.stack.set_reduced_motion(bool(c.settings.values.get('reduced_motion',False)))
+        c.window.brand_mark.set_reduced_motion(bool(c.settings.values.get('reduced_motion',False)))
+        self.stack.set_quality(c.settings.values.get('render_quality','balanced'))
+        c.window.brand_mark.set_quality(c.settings.values.get('render_quality','balanced'))
         self.play.setText(tr('▶ 재생','▶ Play') if c.settings.values.get('motion_paused') else tr('Ⅱ 일시정지','Ⅱ Pause'))
         self.privacy.setToolTip(tr('화면에서 채팅 제목과 작업 설명을 가립니다. 저장된 기록은 그대로 유지됩니다.','Hide chat titles and task descriptions on screen. Stored records stay unchanged.'))
         self.privacy.setText(tr('프라이버시 모드 켜짐','Privacy on') if c.settings.values.get('broadcast_mode') else tr('프라이버시 모드','Privacy mode'))
@@ -368,9 +396,12 @@
         self.controls_toggle.setToolTip(tr('테마·언어·글자 크기·움직임·지역을 설정합니다.','Set theme, language, text size, motion and location.'))

```
