# Full comparison

[Index](README.md) · [Previous](part-028.md) · [Next](part-030.md)

```diff
+        for z in range(-12,15,4):s.rod([(-28,-17,z),(-17,-10,z),(-11,1,z),(-3,7,z),(7,7,z),(14,1,z)],1.5,SAND)
+        for x in range(-28,26,8):s.rod([(x,-19,14),(x+13,-19,14)],.6,ORANGE)
+    elif f=='shelf':
+        for j in range(5):
+            surface(s,lambda u,v,j=j:(-31+62*u,12-j*4-5*math.sin(math.pi*u),-16+32*v+j*.5),25,7,NAVY if j%2 else BLUE)
+        for j in range(13):s.rod([(-27+j*4,1,-2),(-32+j*4,-20,1)],.4,CYAN)
+    elif f=='mammatus':
+        s.ell((0,18,0),(30,5,18),NAVY)
+        for ix in range(5):
+            for iz in range(3):s.ell((-24+ix*12,8-(ix+iz)%3*3,-12+iz*12),(6,8+(ix+iz)%3*2,6),ORANGE if (ix+iz)%3==0 else PURPLE)
+    elif f=='lenticular':
+        for y,r in [(-13,20),(-5,28),(3,25),(10,18),(16,10)]:s.ell((0,y,0),(r,3.7,r*.55),WHITE if y>0 else BLUE)
+        s.fin([(-25,-24,0),(-8,-6,0),(10,-24,0)],3,NAVY)
+    elif f=='kelvin':
+        for j in range(5):
+            x=-26+j*12;s.rod([(x,-10,0),(x+3,0,0),(x+10,8,0),(x+14,7,0),(x+15,2,0),(x+11,0,0)],2.7,CYAN if j%2 else WHITE)
+        s.rod([(-30,-12,0),(31,-12,0)],3,BLUE)
+    elif f=='fallstreak':
+        for j in range(45):
+            a=j*math.tau/45;s.ell((25*math.cos(a),8,17*math.sin(a)),(4,2,3),WHITE)
+        for j in range(15):
+            a=j*math.tau/15;s.rod([(14*math.cos(a),6,9*math.sin(a)),(7*math.cos(a),-9,5*math.sin(a)),(-3,-26,0)],.4,CYAN)
+    elif f=='virga':
+        for x,y in [(-19,16),(0,23),(20,17)]:s.ell((x,y,0),(12,5,7),NAVY)
+        for j in range(17):
+            x=-29+j*3.5;s.rod([(x,12,1),(x+3,-1,1),(x+9,-12-(j%4)*2,1)],.6,BLUE)
+    elif f=='diamond':
+        for j in range(37):
+            x=math.sin(j*2.4)*25;y=math.cos(j*1.4)*26;z=math.sin(j*.6)*13
+            s.fin([(x-1.4,y,z),(x,y+2.4,z),(x+1.4,y,z),(x,y-2.4,z)],.45,CYAN if j%3 else GOLD)
+    elif f=='hail':
+        s.ell((0,0,-3),(24,23,16),WHITE)
+        for j,c in enumerate([BLUE,WHITE,CYAN,WHITE,BLUE,WHITE]):
+            rr=22-j*3;s.ell((0,0,9+j*.3),(rr,rr,1),c)
+        for a in np.linspace(0,math.pi*1.7,9):s.ell((23*math.cos(a),23*math.sin(a),-3),(4,4,4),WHITE)
+    elif f=='splash':
+        for r in [14,22,29]:loop(s,(0,-13,0),r,r*.7,.65,BLUE,plane='xz')
+        for a in np.linspace(0,math.tau,13,endpoint=False):
+            x,z=13*math.cos(a),13*math.sin(a);s.fin([(x*.7,-13,z*.7),(x*1.05,3+3*math.sin(a*3),z*1.05),(x*1.24,-13,z*1.24)],.8,CYAN)
+            s.ell((x*1.18,10+4*math.sin(a*2),z*1.18),(1.2,1.8,1.2),BLUE)
+        s.ell((0,25,0),(2.5,3.5,2.5),CYAN)
+    elif f=='squall':
+        for j in range(30):
+            x=-29+(j*11)%59;y=22-(j%8)*6;z=math.sin(j)*10;s.rod([(x,y,z),(x+6,y-4,z)],.7,WHITE)
+        s.ell((-9,25,-6),(23,4,10),NAVY);s.rod([(-30,-27,0),(30,-27,0)],2,SNOW)
+    else:raise KeyError(f)
+
+def ice(s,f):
+    if f=='icicle':
+        layer(s,24,48,16,5,SNOW)
+        for x,h,r in [(-19,20,3),(-8,40,5),(6,31,4),(19,17,3)]:
+            s.cone((x,23,0),r,h,CYAN,7,angle=math.pi);s.rod([(x-r*.3,23-h*.8,2),(x-r*.3,21,2)],.35,WHITE)
+    elif f=='hoar':
+        s.rod([(-23,-19,0),(23,20,0)],1,BROWN)
+        for j in range(13):
+            x=-19+j*3;y=-16+j*2.6
+            for q in (-1,1):
+                s.rod([(x,y,0),(x+q*8,y+7,1),(x+q*11,y+13,1)],.6,WHITE)
+                for k in range(3):s.rod([(x+q*(4+k*2),y+4+k*2,1),(x+q*(9+k*2),y+6+k*3,1)],.3,CYAN)
+    elif f=='rime':
+        s.rod([(-21,-21,0),(20,18,0)],2,BROWN)
+        for j in range(19):
+            x=-19+j*2;y=-18+j*1.9;s.cone((x-9,y,0),2+(.5*j)%2,8,WHITE,7,angle=-1.1);s.ell((x-2,y,0),(3,3,3),CYAN)
+    elif f=='glaze':
+        for a,b in [((-25,-19,0),(19,20,0)),((-4,0,0),(-21,19,0)),((5,7,0),(27,14,0))]:
+            s.rod([a,b],3,CYAN);s.rod([(a[0],a[1],2.7),(b[0],b[1],2.7)],1,BROWN)
+        for x,y in [(-20,-13),(-7,0),(8,9),(22,14)]:s.ell((x,y-4,0),(3,5,3),BLUE)
+    elif f=='needle':
+        layer(s,-23,43,28,6,BROWN)
+        for j in range(40):
+            x=math.sin(j*2.1)*19;z=math.cos(j*1.7)*11;h=23+(j%7)*3
+            s.rod([(x,-20,z),(x+.6,-20+h,z)],.8,WHITE if j%2 else CYAN)
+        layer(s,19,32,19,2,BROWN)
+    elif f=='hair':
+        s.rod([(-25,-14,0),(23,-14,0)],5,BROWN)
+        for j in range(45):
+            x=-22+j;s.rod([(x,-10,math.sin(j)*3),(x,-1,math.sin(j)*6),(x-3,10,8),(x-10,20+math.sin(j)*4,7)],.32,WHITE)
+    elif f=='flower':
+        layer(s,-22,40,29,3,BLUE)
+        for cx,cz,h in [(-12,-5,27),(8,4,37),(16,-9,18)]:
+            s.rod([(cx,-20,cz),(cx,-20+h,cz)],.8,CYAN)
+            for j in range(6):
+                y=-16+j*h/7
+                for q in (-1,1):s.fin([(cx,y,cz),(cx+q*(7-j*.5),y+7,cz),(cx,y+3,cz+1)],.5,WHITE)
+    elif f=='brinicle':
+        layer(s,25,45,27,3,WHITE)
+        for j in range(36):
+            a=j*math.tau/36;s.rod([(5*math.cos(a),25,5*math.sin(a)),(4*math.cos(a)+2,0,4*math.sin(a)),(3*math.cos(a)+4,-24,3*math.sin(a))],.9,CYAN)
+        for j in range(7):s.rod([(4,-24,0),(-20+j*7,-25,math.sin(j)*16)],1.2,WHITE)
+    elif f=='pancake':
+        for x,z,r in [(-15,-10,12),(13,-10,15),(-12,14,14),(17,17,11)]:
+            s.ell((x,0,z),(r,1.6,r*.85),CYAN);loop(s,(x,1,z),r,r*.85,1.5,WHITE,plane='xz')
+        tilt(s,.6)
+    elif f=='frazil':
+        for j in range(39):
+            x=math.sin(j*2.4)*25;y=math.cos(j*1.6)*19;z=math.sin(j*.9)*16
+            s.fin([(x-3,y,z),(x,y+2,z),(x+3,y,z),(x,y-2,z)],.35,WHITE if j%2 else CYAN)
+    elif f=='nilas':
+        for j in range(6):
+            s.fin([(-28,-4+j*.5,-20+j*6),(23,-4+j*.5,-18+j*6),(27,-4+j*.5,-12+j*6),(-27,-4+j*.5,-14+j*6)],.35,CYAN if j%2 else BLUE)
+            s.rod([(-28,-3+j*.5,-20+j*6),(23,-3+j*.5,-18+j*6)],.5,WHITE)
+        tilt(s,.65)
+    elif f=='rafting':
+        for j in range(5):
+            s.block((-12+j*6,-8+j*3,0),(29,2,31),CYAN if j%2 else WHITE)
+        tilt(s,.38)
+    elif f=='ridge':
+        layer(s,-12,57,35,3,BLUE)
+        for j in range(13):
+            x=-28+j*4.5;s.fin([(x,-11,-5),(x+2,8+j%3*4,0),(x+5,-11,10)],3,WHITE if j%2 else CYAN)
+        tilt(s,.4)
+    elif f=='hummock':
+        for x,y,z,r in [(-16,-12,5,12),(0,0,0,18),(16,-10,2,11),(-5,-12,-12,13)]:
+            s.cone((x,y,z),r,r*1.1,CYAN if y==0 else WHITE,5)
+        for z in [-11,11]:s.rod([(-27,-15,z),(28,-15,z)],2,BLUE)
+    elif f=='circle':
+        s.ell((0,0,0),(25,2.3,25),CYAN);loop(s,(0,.7,0),25,25,1,WHITE,plane='xz')
+        for j in range(4):loop(s,(0,-1,0),28+j*2,28+j*2,.4,BLUE,plane='xz',start=j*.7,end=j*.7+math.pi*1.3)
+        tilt(s,.6)
+    elif f=='shove':
+        for j in range(17):
+            x=-27+(j*11)%55;z=-10+(j*7)%24;y=-14+j%5*3
+            s.fin([(x,y,z),(x+7,y+12+j%3*3,z),(x+13,y,z+3)],1.5,CYAN if j%2 else WHITE)
+    elif f=='bubbles':
+        for x,z in [(-14,0),(1,-6),(16,6)]:
+            s.rod([(x,-27,z),(x,27,z)],.45,BLUE)
+            for j in range(7):s.ell((x,-22+j*7,z),(2+j*.25,.8,2+j*.25),WHITE)
+        for x in [-23,24]:s.rod([(x,-29,-12),(x,29,-12)],.8,CYAN)
+    elif f=='candle':
+        for j in range(23):
+            x=-22+(j*8)%45;z=-12+(j*11)%26;h=23+j%7*3
+            s.cone((x,-24,z),2.5,h,CYAN if j%3 else WHITE,6)
+    elif f=='crevasse':
+        for q in (-1,1):
+            for j in range(4):s.block((q*(12+j*4),-8+j*4,0),(7,29-j*5,38),WHITE if j%2 else CYAN)
+        s.rod([(-3,-21,-19),(2,-25,0),(-2,-22,19)],1,NAVY);tilt(s,.5)
+    elif f=='serac':
+        for x,z,h in [(-17,-8,32),(-4,8,48),(11,-9,39),(22,9,26)]:
+            s.block((x,-22+h/2,z),(9,h,10),CYAN);s.fin([(x-5,-22+h,z-5),(x+4,-16+h,z),(x+4,-22+h,z+5)],2,WHITE)
+    elif f=='moulin':
+        for r in [12,17,23,28]:loop(s,(0,13-(r-12)*.5,0),r,r,2,CYAN if r%2 else WHITE,plane='xz')
+        for a in np.linspace(0,math.tau,18):s.rod([(10*math.cos(a),13,10*math.sin(a)),(8*math.cos(a),-26,8*math.sin(a))],.7,BLUE)
+        s.rod([(-29,18,0),(-18,18,0),(-9,13,0),(-5,-23,0)],1.5,CYAN);tilt(s,.5)
+    elif f=='ogives':
+        for j in range(11):
+            s.rod([(-26,-9+j*.5,-25+j*4.8),(0,-7+j*.5,-31+j*4.8),(26,-9+j*.5,-25+j*4.8)],1.5,BLUE if j%2 else WHITE)
+        tilt(s,.7)
+    elif f=='cryoconite':
+        layer(s,-8,51,36,4,CYAN)
+        for x,z,r in [(-15,-8,5),(8,-4,7),(16,12,4),(-10,12,6)]:
+            s.ell((x,-5,z),(r,1,r),NAVY);loop(s,(x,-4,z),r,r,.7,WHITE,plane='xz');s.ell((x,-3,z),(r*.35,.7,r*.35),BROWN)
+        tilt(s,.65)
+    elif f=='iceberg':
+        s.fin([(-29,-7,-7),(-18,14,-4),(-4,11,2),(6,27,0),(17,9,5),(29,-7,8)],11,WHITE)
+        s.fin([(-29,-9,-7),(-9,-31,0),(8,-24,0),(29,-9,8)],12,BLUE)
+        for x in [-18,-5,10,21]:s.rod([(x,0,13),(x+2,-6,14)],.5,CYAN)
+    elif f=='aufeis':
+        for j in range(8):
+            w=54-j*3;s.block((j*.7,-18+j*4,0),(w,2.7,33-j*2),WHITE if j%2 else CYAN)
+            s.rod([(-w/2,-16+j*4,15-j),(w/2,-16+j*4,15-j)],.5,BLUE)
+    elif f=='pingo':
+        s.ell((0,-12,0),(29,17,23),BROWN);s.ell((0,-9,3),(21,16,14),CYAN)
+        s.fin([(-25,-10,11),(-10,4,9),(0,11,6),(8,2,9),(25,-10,12)],2,GREEN)
+        s.rod([(-4,7,7),(0,0,12),(3,-9,15)],.8,NAVY)
+    elif f=='wedge':
+        layer(s,-12,53,35,16,BROWN)
+        for x,z in [(-15,-9),(9,-7),(-5,11)]:
+            loop(s,(x,-3,z),12,9,1,CYAN,plane='xz')
+            s.fin([(x-2,-3,z),(x+2,-3,z),(x,-25,z)],2,BLUE)
+        tilt(s,.6)
+    elif f=='palsa':
+        for x,z,r in [(-14,1,13),(12,-3,17),(1,15,9)]:
+            s.ell((x,-7,z),(r,9,r*.7),BROWN);s.ell((x,-3,z+1),(r*.85,5,r*.61),GREEN)
+        s.fin([(-11,-10,14),(10,-10,14),(8,-17,14),(-8,-17,14)],2,CYAN)
+    elif f=='penitentes':
+        for j in range(21):
+            x=-26+(j%7)*8.5;z=-12+j//7*11;h=15+(j*7)%28
+            s.fin([(x-3,-23,z),(x+1,-23+h,z),(x+4,-23,z)],2,WHITE if j%2 else CYAN)
+    elif f=='sastrugi':
+        for j in range(7):
+            x=-25+j*8;s.fin([(x,-10,-24),(x+2,3+j%3*3,-9),(x+5,7,4),(x+4,-10,26)],2,WHITE if j%2 else CYAN)
+        tilt(s,.3)
+    elif f=='roller':
+        pts=[]
+        for a in np.linspace(0,math.pi*5,180):
+            r=2+a*.9;pts.append((r*math.cos(a),r*math.sin(a),0))
+        s.rod(pts,1.5,WHITE)
+        for z in [-9,9]:s.rod([(x,y,z) for x,y,_ in pts],1.2,CYAN)
+        s.fin([(-27,-16,-10),(1,-16,-10),(1,-16,10),(-27,-16,10)],1,WHITE)
+    else:raise KeyError(f)
+
+def sediment(s,f):
+    if f in ('planar','trough','herringbone','graded','varves','flaser','lenses','wavy','convolute','slump','dish','escape','stylolite'):
+        if f=='planar':
+            for j in range(8):s.fin([(-27,-23+j*6,8),(27,-8+j*6,8),(27,-12+j*6,8),(-27,-27+j*6,8)],11,SAND if j%2 else RED)
+        elif f=='trough':
+            for j in range(8):s.rod([(-26,18-j*5,5),(-14,5-j*4,8),(0,-1-j*3,9),(14,5-j*4,8),(26,18-j*5,5)],1.6,ORANGE if j%2 else BROWN)
+            layer(s,-27,56,26,4,BROWN)
+        elif f=='herringbone':
+            for j in range(6):
+                y=-23+j*8;layer(s,y,54,27,2,BROWN)
+                for x in range(-25,25,8):s.rod([(x,y+1,15),(x+(7 if j%2 else -7),y+7,15)],.8,SAND)
+        elif f=='graded':
+            for j in range(8):
+                y=-24+j*6;r=3.5-j*.38
+                for k in range(12+j*2):s.ell((-25+(k*7) %51,y,math.sin(k)*8),(r,r,r),BROWN if j%2 else SAND)
+        elif f=='varves':
+            for j in range(28):layer(s,-25+j*1.8,50,26,.9 if j%2 else 1.7,BROWN if j%2 else SAND)
+        elif f=='flaser':
+            for j in range(6):
+                layer(s,-23+j*8,53,23,6,SAND)
+                for k in range(3):s.ell((-19+k*19,-19+j*8,13),(8,1.2,1),BROWN)
+        elif f=='lenses':
+            for j in range(8):
+                layer(s,-25+j*6,53,22,5,BROWN)
+                for k in range(2):s.ell((-13+k*26+3*math.sin(j),-23+j*6,12),(10,2,2),GOLD)
+        elif f=='wavy':
+            for j in range(12):s.rod([(x,-24+j*4+2*math.sin(x*.22+j*.3),7) for x in np.linspace(-27,27,48)],1.3,SAND if j%2 else BROWN)
+        elif f=='convolute':
+            for j in range(8):s.rod([(x,-20+j*5+7*math.sin(x*.18)*math.exp(-x*x/700),5+j*.3) for x in np.linspace(-26,26,75)],1.2,ORANGE if j%2 else SAND)
+        elif f=='slump':
+            for j in range(8):
+                s.rod([(x,-17+j*4+10*math.sin(x*.1+j*.08),0) for x in np.linspace(-28,28,55)],1.3,BROWN if j%2 else GOLD)
+                loop(s,(17,0+j*2,0),8-j*.6,9-j*.6,1,SAND,start=-math.pi*.5,end=math.pi*.6)
+        elif f=='dish':
+            for j in range(6):
+                y=-25+j*8;s.rod([(-26,y+5,0),(-14,y+1,0),(0,y,0),(15,y+1,0),(26,y+5,0)],1.7,SAND);s.rod([(-12,y+2,2),(0,y+1,2),(12,y+2,2)],.6,BROWN)
+        elif f=='escape':
+            for j in range(8):layer(s,-25+j*7,50,20,4,SAND if j%2 else BROWN)
+            for x in [-13,7]:s.rod([(x,-27,13),(x+2,-5,13),(x-2,20,13),(x+1,29,13)],2.3,BLUE)
+        else:
+            for y in [-17,17]:layer(s,y,54,24,24,SAND if y>0 else BROWN)
+            pts=[(-28+j,2+math.sin(j*1.2)*4+math.sin(j*2.7)*2,14) for j in range(57)];s.rod(pts,.7,DARK)
+        return
+    if f in ('current','wave','interference'):
+        def fn(u,v):
+            x=-28+56*u;z=-20+40*v
+            if f=='current':y=3*(2*((x+4*math.sin(z*.12))/9 %1)-1)
+            elif f=='wave':y=3*math.sin(x*.65)
+            else:y=2.5*math.sin(x*.55)+2.5*math.sin(z*.6)
+            return x,y,z
+        surface(s,fn,65,33,SAND);tilt(s,.65)
+    elif f=='mudcracks':
+        for x,z,r in [(-17,-10,9),(2,-12,10),(20,-8,9),(-20,10,8),(-3,9,11),(19,12,10)]:
+            pts=[(x+r*math.cos(a),0+math.sin(a)*1.5,z+r*math.sin(a)) for a in np.linspace(0,math.tau,6,endpoint=False)];s.fin(pts,2,BROWN)
+            loop(s,(x,1,z),r*.85,r*.85,.4,SAND,plane='xz')
+        tilt(s,.7)
+    elif f=='syneresis':
+        layer(s,-2,55,36,3,BROWN)
+        for x,z,a in [(-19,-8,.5),(-2,8,-.7),(16,-5,1),(22,13,.3),(-22,13,-1)]:
+            s.rod([(x-5,0,z),(x,0,z+2),(x+6,0,z+1)],.7,SAND);s.rod([(x,0,z+2),(x+2,0,z+6)],.55,SAND)
+        tilt(s,.7)
+    elif f=='raindrops':
+        layer(s,-3,54,36,4,BROWN)
+        for j in range(23):
+            x=-24+(j*13)%49;z=-15+(j*11)%31;r=1.4+(j%4)*.4;loop(s,(x,0,z),r,r,.5,SAND,plane='xz');s.ell((x,-.5,z),(r*.7,.3,r*.7),DARK)
+        tilt(s,.65)
+    elif f=='flute':
+        for j in range(5):
+            x=-22+j*11;s.ell((x,0,-11),(4,3.5,7),SAND);s.fin([(x-4,0,-9),(x,1,24),(x+4,0,-9)],1.5,BROWN)
+        tilt(s,.65)
+    elif f=='groove':
+        layer(s,-3,52,38,4,BROWN)
+        for x in [-22,-16,-3,2,13,21]:s.rod([(x,0,-19),(x+1,0,19)],1,SAND)
+        tilt(s,.7)
+    elif f=='bounce':
+        layer(s,-4,53,35,4,SAND)
+        for j in range(8):
+            z=-16+j*4.7;s.rod([(-24+j*6,-1,z),(-21+j*6,-1,z+3)],1,BROWN)
+        s.ell((25,1,20),(4,3,2),DARK);tilt(s,.7)
+    elif f=='load':
+        layer(s,15,54,23,18,SAND)
+        for x,r in [(-20,7),(-5,11),(15,9)]:s.ell((x,0,0),(r,12,r*.7),SAND)
+        layer(s,-19,54,22,12,BROWN)
+    elif f=='flame':
+        layer(s,-19,53,24,13,BROWN);layer(s,17,53,22,18,SAND)
+        for x,h in [(-20,24),(-4,34),(16,28)]:s.fin([(x-6,-12,13),(x-2,1,13),(x+3,-12+h,13),(x+1,-2,13),(x+6,-12,13)],2,BROWN)
+    elif f=='ballpillow':
+        layer(s,-22,55,29,8,BROWN)
+        for x,y,r in [(-18,-10,9),(5,-6,13),(22,7,8)]:
+            s.ell((x,y,0),(r,r*.8,9),SAND)
+            for a in [-.9,-.3,.3,.9]:s.rod([(x-r*.7,y+a*r*.6,8),(x,y+a*r*.5-2,10),(x+r*.7,y+a*r*.6,8)],.45,BROWN)
+    elif f=='sandvolcano':
+        for r,h in [(25,0),(20,3),(14,7),(7,11)]:loop(s,(0,h,0),r,r*.8,2,SAND,plane='xz')
+        s.ell((0,11,0),(5,1.2,4),DARK)
+        for a in [-2,-.4,1.2]:s.rod([(5*math.cos(a),10,5*math.sin(a)),(16*math.cos(a),3,16*math.sin(a)),(27*math.cos(a),0,27*math.sin(a))],1.4,ORANGE)
+        tilt(s,.6)
+    elif f=='imbrication':
+        for j in range(12):
+            x=-25+(j%6)*9;z=-7+(j//6)*15;s.ell((x,0,z),(6,2.4,8),BROWN if j%2 else SAND,angle=.5)
+        tilt(s,.4)
+    elif f=='ripup':
+        layer(s,-15,54,30,7,SAND)
+        for x,y,z,a in [(-18,-4,0,.3),(0,1,4,-.7),(20,-4,0,.7),(-7,12,-3,-.2)]:
+            s.add(_transformed(box((17,2,11),bevel=.2,steps=3),(x,y,z),angle=a),BROWN)
+    elif f=='ooids':
+        for j in range(17):
+            x=-23+(j*13)%48;y=-18+(j*7)%37;z=math.sin(j)*5;r=4+j%3
+            s.ell((x,y,z),(r,r,r),GOLD)
+            if j%3==0:
+                for k,c in enumerate((WHITE,BROWN,SAND)):s.ell((x,y,z+r*.88+k*.15),(r-1-k,r-1-k,.5),c)
+    elif f=='stromatolite':
+        for cx,r,h in [(-17,10,21),(0,14,35),(19,9,26)]:
+            for j in range(8):
+                rr=r*(1-j*.07);s.ell((cx,-20+j*h/8,0),(rr,2.4,rr*.75),GREEN if j%2 else SAND)
+    elif f=='liesegang':
+        layer(s,-1,52,28,4,SAND)
+        for j in range(10):loop(s,(3,2,2),3+j*2.5,2+j*1.6,.6,RED if j%2 else BROWN,plane='xz',start=.1,end=math.tau-.2)
+        tilt(s,.6)
+    else:raise KeyError(f)
+
+def branch(s):s.rod([(-29,22,-3),(27,26,0)],1.7,BROWN)
+def eggs(s,positions):
+    for p in positions:s.ell(p,(2.4,3.2,2.4),CYAN)
+def twigs(s,c,rx,rz,count=35,h=8):
+    x,y,z=c
+    for j in range(count):
+        a=j*2.4;b=a+2.1
+        s.rod([(x+rx*math.cos(a),y+(j%3),z+rz*math.sin(a)),(x+rx*math.cos(b),y+h*(j%5)/5,z+rz*math.sin(b))],.65,SAND if j%3 else BROWN)
+def pot(s,c,r,h,col,opening=.4):
+    x,y,z=c
+    for j in range(17):
+        yy=y+j*h/17;rr=r*math.sin(math.pi*(.12+j/21))
+        loop(s,(x,yy,z),rr,rr,.8,col,plane='xz')
+    loop(s,(x,y+h,z),r*opening,r*opening,1,col,plane='xz')
+
+def architecture(s,f):
+    if f=='weaver':
+        branch(s)
+        for j in range(23):
+            a=j*math.tau/23;s.rod([(10*math.cos(a),21,8*math.sin(a)),(17*math.cos(a),-1,13*math.sin(a)),(10*math.cos(a),-15,8*math.sin(a))],.6,GOLD)
+        for y,r in [(12,11),(4,16),(-4,17),(-11,13)]:loop(s,(0,y,0),r,r*.8,.75,SAND,plane='xz')
+        ringwall(s,(8,-26,6),4,4,17,BROWN);loop(s,(8,-26,6),4,4,.9,GOLD,plane='xz')
+    elif f=='oriole':
+        for q in (-1,1):s.rod([(q*22,25,0),(q*9,17,0)],1.4,BROWN)
+        for j in range(31):
+            a=j*math.tau/31;s.rod([(17*math.cos(a),20,10*math.sin(a)),(12*math.cos(a),-9,8*math.sin(a)),(2*math.cos(a),-23,2*math.sin(a))],.65,SAND)
+        for y,r in [(14,16),(7,15),(0,14),(-8,12),(-16,8)]:loop(s,(0,y,0),r,r*.65,.55,BROWN,plane='xz')
+    elif f=='penduline':
+        branch(s)
+        for j in range(28):
+            a=j*math.tau/28;s.rod([(0,24,0),(13*math.cos(a),10,10*math.sin(a)),(16*math.cos(a),-8,12*math.sin(a)),(5*math.cos(a),-23,4*math.sin(a))],1,WHITE)
+        loop(s,(10,6,14),5,6,2,BROWN);ringwall(s,(10,4,14),5,5,9,SAND)
+    elif f=='communal':
+        s.rod([(0,-29,-4),(0,14,-4),(-25,22,-4)],3,BROWN);s.rod([(0,14,-4),(26,20,-4)],2.5,BROWN)
+        s.ell((0,3,0),(30,13,20),SAND)
+        for x,z in [(-20,-8),(0,-10),(20,-7),(-12,10),(12,11)]:
+            s.ell((x,-8,z),(4,1,4),DARK);loop(s,(x,-8,z),5,4,.8,BROWN,plane='xz')
+        for j in range(40):s.rod([(-29+j*1.5,4,17),(-25+j*1.3,-10,18)],.35,BROWN)
+    elif f=='oven':
+        layer(s,-22,46,28,3,BROWN)
+        for j in range(19):
+            y=-20+j*2.4;rr=22*math.sqrt(max(.01,1-((y+1)/25)**2))
+            loop(s,(0,y,0),rr,rr*.75,1.5,ORANGE,plane='xz',start=.25,end=math.tau-.25)
+        loop(s,(14,-9,14),5,8,1.6,BROWN);s.ell((14,-9,13),(4,7,1),DARK)
+    elif f=='swallow':
+        s.block((0,8,-14),(55,38,5),BROWN)
+        for x,y in [(-17,-8),(0,8),(18,-2)]:
+            for j in range(12):loop(s,(x,y-8+j*1.4,-4),9*math.sin(.3+j*.19),6*math.sin(.3+j*.19),1,ORANGE,plane='xz')
+            s.rod([(x,y+3,0),(x,y+4,10)],3,SAND);s.ell((x,y+4,12),(2.2,2.2,1),DARK)
+    elif f=='swiftlet':
+        s.block((0,4,-8),(44,39,5),DARK)
+        for j in range(12):loop(s,(0,-13+j*.8,1),19-j*.7,9-j*.25,.65,WHITE,plane='xz',start=0,end=math.pi)
+        eggs(s,[(-4,-3,4),(4,-4,5)])
+    elif f=='hummingbird':
+        s.rod([(-28,-12,-5),(2,-4,0),(25,17,0)],2,BROWN);s.rod([(0,-4,0),(-14,15,0)],1,BROWN)
+        for j in range(12):loop(s,(0,-5+j*.9,2),8+j*.4,7+j*.3,.7,GREEN if j%3 else WHITE,plane='xz')
+        eggs(s,[(-3,7,2),(3,7,3)]);tilt(s,.25)
+    elif f=='grebe':
+        for r in [20,26,31]:loop(s,(0,-11,0),r,r*.66,.5,BLUE,plane='xz')
+        twigs(s,(0,-10,0),18,13,55,6);eggs(s,[(-5,-2,0),(2,-2,4),(7,-2,-3)]);tilt(s,.4)
+    elif f=='flamingo':
+        for j in range(15):loop(s,(0,-25+j*2.8,0),25-j*.9,21-j*.75,1.3,BROWN if j%3 else ORANGE,plane='xz')
+        loop(s,(0,17,0),10,8,2,SAND,plane='xz');eggs(s,[(0,19,0)])
+    elif f=='mound':
+        s.ell((0,-11,0),(30,18,24),BROWN)
+        for j in range(40):
+            a=j*2.4;r=5+j%6*4;x=r*math.cos(a);z=r*.75*math.sin(a);s.rod([(x,-1+j%5,z),(x+6,1+j%5,z+3)],.8,SAND if j%3 else GREEN)
+        s.fin([(-8,-13,23),(8,-13,23),(7,5,18),(-5,5,18)],2,ORANGE);eggs(s,[(0,-5,23)])
+    elif f=='bower':
+        for q in (-1,1):
+            for j in range(22):s.rod([(q*12,-21,-19+j*1.8),(q*(10+math.sin(j)),13+j%4*2,-16+j*1.6)],.6,BROWN)
+        for j in range(22):s.ell((-22+(j*7)%44,-22,12+(j%4)*3),(1.8,1.2,1.8),BLUE if j%2 else CYAN)
+        tilt(s,.2)
+    elif f=='woodpecker':
+        s.rod([(0,-29,0),(0,29,0)],12,BROWN)
+        s.ell((0,9,11),(5,7,1.5),DARK);loop(s,(0,9,13),5.5,7.5,.7,SAND)
+        s.fin([(-8,-15,12),(8,-15,12),(8,2,12),(-8,2,12)],1,SAND);eggs(s,[(0,-9,14)])
+    elif f=='kingfisher':
+        s.block((0,-4,-2),(53,43,22),ORANGE)
+        s.ell((-17,11,11),(5,5,1),DARK);s.rod([(-17,11,14),(-9,10,14),(4,9,14),(15,4,14)],2.6,BROWN)
+        loop(s,(17,1,14),8,7,1.5,SAND);eggs(s,[(16,-2,15),(21,0,15)])
+    elif f=='lodge':
+        for j in range(60):
+            a=j*2.4;r=24-(j%8)*2.2;y=-16+(j%8)*3;s.rod([(r*math.cos(a),y,r*.8*math.sin(a)),(r*math.cos(a+2),y+4,r*.8*math.sin(a+2))],1,BROWN if j%3 else SAND)
+        s.rod([(-25,-24,0),(-12,-17,0),(0,-12,0)],3,NAVY);loop(s,(0,-21,0),30,22,.7,BLUE,plane='xz')
+    elif f=='dam':
+        for j in range(34):
+            z=-18+j*1.1;s.rod([(-28,-10,z),(0,-3+j%4,z),(27,-11,z)],1.1,BROWN if j%3 else SAND)
+        for x in [-20,-7,9,22]:s.rod([(x,-18,-22),(x,2,3),(x,-10,23)],1.2,BROWN)
+        for x in [-16,0,15]:s.rod([(x,0,-19),(x,0,-5),(x,-19,10)],1.3,CYAN)
+    elif f=='prairie':
+        layer(s,20,55,23,5,SAND)
+        for x,y,r in [(-18,0,6),(4,-12,9),(21,4,7)]:
+            s.ell((x,y,6),(r,r*.7,2),DARK);loop(s,(x,y,9),r+1,r*.7+1,.8,ORANGE)
+        for pts in [[(-20,22,9),(-21,6,9),(-18,0,9),(4,-12,9)],[(4,-12,9),(12,-2,9),(21,4,9),(24,22,9)]]:s.rod(pts,2,BROWN)
+    elif f=='mole':
+        for x,z in [(-21,0),(-2,12),(20,-6)]:s.cone((x,2,z),9,8,BROWN,10)
+        s.rod([(-27,-11,0),(-13,-11,5),(0,-11,-1),(24,-11,-6)],3,ORANGE);s.rod([(-3,-11,1),(-3,-11,20)],2.5,ORANGE)
+        tilt(s,.3)
+    elif f=='termite':
+        for x,z,h,r in [(-17,0,30,8),(0,0,55,12),(17,2,35,7),(-8,11,24,7)]:
+            s.cone((x,-27,z),r,h,ORANGE if x==0 else BROWN,7)
+            for j in range(4):s.rod([(x-r*.6,-23+j*h/5,z+r*.7),(x-r*.2,-20+j*h/5,z+r)],.6,DARK)
+    elif f=='leafcutter':
+        for x,y,r in [(-18,14,8),(5,2,10),(-10,-18,9),(21,-17,7)]:
+            loop(s,(x,y,0),r,r*.8,1.6,BROWN);s.ell((x,y,0),(r*.7,r*.5,3),WHITE)
+            for j in range(6):s.ell((x+math.sin(j*2)*r*.6,y+math.cos(j)*r*.4,3),(2,1.5,1),GREEN)
+        s.rod([(-18,14,0),(-4,10,0),(5,2,0),(-10,-18,0),(21,-17,0)],1,ORANGE)
+    elif f in ('honeycomb','paperwasp'):
+        cells=[]
+        for i in range(-3,4):
+            for j in range(-2,3):
+                if (abs(i)+abs(j)<5 if f=='honeycomb' else i*i+j*j<8):cells.append((i*6.6,j*7.6+(i%2)*3.8))
+        for x,y in cells:
+            pts=[(x+4.3*math.cos(a),y+4.3*math.sin(a),0) for a in np.linspace(0,math.tau,7)]
+            s.rod(pts,.55,GOLD if f=='honeycomb' else BROWN)
+            s.rod([(a,b,6) for a,b,_ in pts],.5,SAND)
+            for a,b,_ in pts[:-1]:s.rod([(a,b,0),(a,b,6)],.4,SAND)
+            if (int(x)+int(y))%3==0:s.ell((x,y,1),(2,2,.6),ORANGE if f=='honeycomb' else WHITE)
+        if f=='paperwasp':
+            tilt(s,1.25);s.rod([(0,0,-2),(0,24,-3)],1.3,BROWN)
+    elif f=='hornet':
+        for j in range(27):
+            y=-27+j*2;r=math.sqrt(max(.01,1-((y-1)/30)**2))*22
+            loop(s,(0,y,0),r,r*.7,1.4,BROWN if j%3 else SAND,plane='xz')
+        s.ell((4,-19,11),(4.5,5,1),DARK);s.rod([(0,27,0),(2,33,0)],1.8,BROWN)
+    elif f=='dauber':
+        for j in range(6):
+            x=-20+j*8;s.rod([(x,-22,0),(x+1,20-j%3*4,0)],3.8,ORANGE)
+            loop(s,(x,-22,0),2.7,2.7,.8,SAND,plane='xz');s.ell((x,-22,0),(2,.5,2),DARK)
+    elif f=='potter':
+        s.rod([(-26,-13,-5),(25,16,-5)],2,BROWN);pot(s,(0,-17,0),15,25,ORANGE,.35)
+        for j in range(4):loop(s,(0,8+j*1.5,0),5.4,5.4,.75,SAND,plane='xz')
+        tilt(s,.3)
+    elif f=='trapdoor':
+        ringwall(s,(0,-26,0),9,9,43,BROWN);loop(s,(0,18,0),10,10,1.6,SAND,plane='xz')
+        s.ell((-8,23,-5),(12,2,11),BROWN);s.rod([(-9,18,-8),(-11,23,-8)],1,SAND)
+        for j in range(15):s.rod([(8*math.cos(j),-23,8*math.sin(j)),(8*math.cos(j),15,8*math.sin(j))],.25,WHITE)
+        tilt(s,.25)
+    elif f=='orb':
+        for a in np.linspace(0,math.tau,18,endpoint=False):s.rod([(0,0,0),(29*math.cos(a),27*math.sin(a),0)],.25,WHITE)
+        pts=[]
+        for a in np.linspace(0,math.tau*13,650):
+            r=2+a*.31;pts.append((r*math.cos(a),r*.93*math.sin(a),.5))
+        s.rod(pts,.22,CYAN);s.ell((3,-2,1),(2.5,3.2,1.5),BROWN)
+    elif f=='funnel':
+        for j in range(28):
+            a=j*math.tau/28;s.rod([(27*math.cos(a),12,20*math.sin(a)),(13*math.cos(a),5,10*math.sin(a)),(5*math.cos(a),-6,4*math.sin(a)),(4*math.cos(a),-26,3*math.sin(a))],.3,WHITE)
+        for y,r in [(12,27),(9,20),(5,13),(-3,7),(-12,5),(-23,4)]:loop(s,(0,y,0),r,r*.75,.3,CYAN,plane='xz')
+    elif f=='bolas':
+        branch(s);s.rod([(-16,23,0),(0,8,0),(19,-9,0),(15,-22,0)],.35,WHITE)
+        s.ell((15,-23,0),(4.5,5,4),CYAN);s.ell((0,8,0),(3,4,2),BROWN)
+        for q in (-1,1):
+            for j in range(3):s.rod([(q*2,8,0),(q*(7+j*2),13-j*5,0),(q*(12+j*2),10-j*5,0)],.5,BROWN)
+    elif f=='caddis':
+        for j in range(11):
+            y=-24+j*4.4;r=5+j*.45
+            for a in np.linspace(0,math.tau,8,endpoint=False):s.ell((r*math.cos(a),y,r*math.sin(a)),(2.6,2,2.2),BROWN if j%3 else SAND)
+        loop(s,(0,25,0),9.8,9.8,.9,DARK,plane='xz');s.ell((0,27,0),(4,4,4),BROWN)
+    elif f=='puffer':
+        for j in range(35):
+            a=j*math.tau/35;s.rod([(10*math.cos(a),0,10*math.sin(a)),(18*math.cos(a+.08),3,18*math.sin(a+.08)),(29*math.cos(a),0,29*math.sin(a))],1,SAND)
+        for r in [4,7,10]:loop(s,(0,0,0),r,r,.6,BROWN,plane='xz')
+        tilt(s,.7)
+    else:raise KeyError(f)
+
+def geometry(spec,color):
+    fam,f=RECIPES[spec.key];s=S(color)
+    {'atmosphere':atmosphere,'ice':ice,'sediment':sediment,'architecture':architecture}[fam](s,f)
+    if not s.parts:raise ValueError('Missing geometry: '+spec.key)
+    v=np.concatenate([p[0][0][:,:3] for p in s.parts]);lo=v.min(0);hi=v.max(0);fac=62/max(hi-lo);center=(hi+lo)*.5
+    for (v,ix),c,m,r in s.parts:v[:,:3]=(v[:,:3]-center)*fac
+    return s.parts
--- before/src/decade_nature_b05_46.py
+++ after/src/decade_nature_b05_46.py
@@ -0,0 +1,617 @@
+"""Work candidate: distinct anatomical and molecular natural structures.
+
+Scientific observations are compressed into friendly faceted educational art.
+No dates or registry entries are changed. Molecule coordinates are PubChem3D
+conformers; bonds and atom identities are preserved, not invented diagrams.
+"""
+import math
+from types import MappingProxyType
+import numpy as np
+from calendar_catalog import ObjectSpec
+from calendar_renderer import box,_transformed
+from fruit_surface import surface_tube
+from decade_nature46 import _Sculpt
+import decade_nature_b04_46 as H
+
+BONES=[
+('bone_mandible','아래턱뼈','mandible'),('bone_hyoid','목뿔뼈','hyoid'),('bone_clavicle','빗장뼈','clavicle'),
+('bone_scapula','어깨뼈','scapula'),('bone_sternum','복장뼈','sternum'),('bone_rib','갈비뼈','rib'),
+('bone_humerus','위팔뼈','humerus'),('bone_radius','노뼈','radius'),('bone_ulna','자뼈','ulna'),
+('bone_sacrum','엉치뼈','sacrum'),('bone_coccyx','꼬리뼈','coccyx'),('bone_femur','넙다리뼈','femur'),
+('bone_patella','무릎뼈','patella'),('bone_tibia','정강뼈','tibia'),('bone_fibula','종아리뼈','fibula'),
+('bone_talus','목말뼈','talus'),('bone_calcaneus','발꿈치뼈','calcaneus'),('bone_navicular','발배뼈','navicular'),
+('bone_cuboid','입방뼈','cuboid'),('bone_scaphoid','손배뼈','scaphoid'),('bone_lunate','반달뼈','lunate'),
+('bone_triquetrum','세모뼈','triquetrum'),('bone_pisiform','콩알뼈','pisiform'),('bone_trapezium','큰마름뼈','trapezium'),
+('bone_trapezoid','작은마름뼈','trapezoid'),('bone_capitate','알머리뼈','capitate'),('bone_hamate','갈고리뼈','hamate'),
+('bone_atlas','고리뼈','atlas'),('bone_axis','중쇠뼈','axis'),('bone_sphenoid','나비뼈','sphenoid'),
+('bone_ethmoid','벌집뼈','ethmoid'),
+]
+ORGANS=[
+('organ_brain','뇌','brain'),('organ_heart','심장','heart'),('organ_lung','폐','lung'),
+('organ_liver','간','liver'),('organ_kidney','콩팥','kidney'),('organ_stomach','위','stomach'),
+('organ_pancreas','췌장','pancreas'),('organ_spleen','지라','spleen'),('organ_gallbladder','쓸개','gallbladder'),
+('organ_small_intestine','작은창자','smallintestine'),('organ_colon','큰창자','colon'),('organ_appendix','충수','appendix'),
+('organ_esophagus','식도','esophagus'),('organ_trachea','기관','trachea'),('organ_diaphragm','가로막','diaphragm'),
+('organ_bladder','방광','bladder'),('organ_thyroid','갑상샘','thyroid'),('organ_thymus','가슴샘','thymus'),
+('organ_adrenal','부신','adrenal'),('organ_pituitary','뇌하수체','pituitary'),('organ_salivary','침샘','salivary'),
+('organ_tonsil','편도','tonsil'),('organ_lymph_node','림프절','lymphnode'),('organ_eye','눈','eye'),
+('organ_cochlea','달팽이관','cochlea'),('organ_tongue','혀','tongue'),('organ_tooth','치아','tooth'),
+('organ_skin','피부','skin'),('organ_hair_follicle','모낭','hairfollicle'),('organ_uterus','자궁','uterus'),
+('organ_placenta','태반','placenta'),
+]
+ROCKS=[
+('rock_granite','화강암','granite'),('rock_diorite','섬록암','diorite'),('rock_gabbro','반려암','gabbro'),
+('rock_peridotite','감람암','peridotite'),('rock_syenite','섬장암','syenite'),('rock_anorthosite','회장암','anorthosite'),
+('rock_pegmatite','페그마타이트','pegmatite'),('rock_aplite','반화강암','aplite'),('rock_obsidian','흑요암','obsidian'),
+('rock_pumice','부석','pumice'),('rock_gneiss','편마암','gneiss'),('rock_mica_schist','운모편암','schist'),
+('rock_phyllite','천매암','phyllite'),('rock_slate','점판암','slate'),('rock_quartzite','규암','quartzite'),
+('rock_marble','대리암','marble'),('rock_amphibolite','각섬암','amphibolite'),('rock_eclogite','에클로자이트','eclogite'),
+('rock_serpentinite','사문암','serpentinite'),('rock_hornfels','혼펠스','hornfels'),('rock_migmatite','미그마타이트','migmatite'),
+('rock_mylonite','압쇄암','mylonite'),('rock_conglomerate','역암','conglomerate'),('rock_arkose','장석질사암','arkose'),
+('rock_greywacke','잡사암','greywacke'),('rock_chert','처트','chert'),('rock_tillite','빙력암','tillite'),
+('rock_coal','석탄','coal'),('rock_coquina','패각암','coquina'),('rock_diatomite','규조토','diatomite'),
+('rock_bauxite','보크사이트','bauxite'),
+]
+# MOLECULES and MOLECULE_DATA are inserted below from recorded official data.
+MOLECULES=[('mol_water', '물', 962), ('mol_oxygen', '산소', 977), ('mol_carbon_dioxide', '이산화탄소', 280), ('mol_ammonia', '암모니아', 222), ('mol_ethanol', '에탄올', 702), ('mol_acetone', '아세톤', 180), ('mol_acetic_acid', '아세트산', 176), ('mol_oxalic_acid', '옥살산', 971), ('mol_citric_acid', '구연산', 311), ('mol_lactic_acid', '젖산', 612), ('mol_glucose', '포도당', 5793), ('mol_sucrose', '자당', 5988), ('mol_ascorbic_acid', '아스코르브산', 54670067), ('mol_caffeine', '카페인', 2519), ('mol_dopamine', '도파민', 681), ('mol_serotonin', '세로토닌', 5202), ('mol_melatonin', '멜라토닌', 896), ('mol_salicylic_acid', '살리실산', 338), ('mol_menthol', '멘톨', 1254), ('mol_camphor', '캠퍼', 2537), ('mol_limonene', '리모넨', 22311), ('mol_vanillin', '바닐린', 1183), ('mol_cinnamaldehyde', '신남알데하이드', 637511), ('mol_geraniol', '게라니올', 637566), ('mol_eugenol', '유제놀', 3314), ('mol_capsaicin', '캡사이신', 1548943), ('mol_cholesterol', '콜레스테롤', 5997), ('mol_beta_carotene', '베타카로틴', 5280489), ('mol_adenosine_triphosphate', '아데노신 삼인산', 5957), ('mol_glutathione', '글루타티온', 124886), ('mol_biotin', '비오틴', 171548)]
+MOLECULE_DATA={'962': {'elements': [8, 1, 1], 'xyz': [[0, 0, 0], [0.2774, 0.8929, 0.2544], [0.6068, -0.2383, -0.7169]], 'bonds': [[0, 1, 1], [0, 2, 1]]}, '977': {'elements': [8, 8], 'xyz': [[-0.616, 0, 0], [0.616, 0, 0]], 'bonds': [[0, 1, 2]]}, '280': {'elements': [8, 8, 6], 'xyz': [[-1.197, 0, 0], [1.197, 0, 0], [0, 0, 0]], 'bonds': [[0, 2, 2], [1, 2, 2]]}, '222': {'elements': [7, 1, 1, 1], 'xyz': [[0, 0, 0], [-0.4417, 0.2906, 0.8711], [0.7256, 0.6896, -0.1907], [0.4875, -0.8701, 0.2089]], 'bonds': [[0, 1, 1], [0, 2, 1], [0, 3, 1]]}, '702': {'elements': [8, 6, 6, 1, 1, 1, 1, 1, 1], 'xyz': [[-1.1712, 0.2997, 0], [-0.0463, -0.5665, 0], [1.2175, 0.2668, 0], [-0.0958, -1.212, 0.8819], [-0.0952, -1.1938, -0.8946], [2.105, -0.372, -0.0177], [1.2426, 0.9307, -0.8704], [1.2616, 0.9052, 0.8886], [-1.1291, 0.8364, 0.8099]], 'bonds': [[0, 1, 1], [0, 8, 1], [1, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1], [2, 6, 1], [2, 7, 1]]}, '180': {'elements': [8, 6, 6, 6, 1, 1, 1, 1, 1, 1], 'xyz': [[0.0003, -1.3171, -0.0002], [0, -0.0872, 0.0006], [1.281, 0.7024, -0.0002], [-1.2813, 0.7019, -0.0002], [1.3279, 1.3235, -0.898], [1.326, 1.3282, 0.8945], [2.1351, 0.0196, 0.0027], [-2.1352, 0.0187, 0.0027], [-1.3284, 1.323, -0.898], [-1.3266, 1.3278, 0.8945]], 'bonds': [[0, 1, 2], [1, 2, 1], [1, 3, 1], [2, 4, 1], [2, 5, 1], [2, 6, 1], [3, 7, 1], [3, 8, 1], [3, 9, 1]]}, '176': {'elements': [8, 8, 6, 6, 1, 1, 1, 1], 'xyz': [[-0.3035, 1.289, -0.0002], [-0.98, -0.8878, -0.0002], [1.3743, -0.3516, -0.0002], [-0.0907, -0.0496, 0.0006], [1.8368, 0.057, -0.9021], [1.84, 0.0676, 0.8952], [1.5207, -1.4356, 0.0064], [-1.2598, 1.5081, -0.0008]], 'bonds': [[0, 3, 1], [0, 7, 1], [1, 3, 2], [2, 3, 1], [2, 4, 1], [2, 5, 1], [2, 6, 1]]}, '971': {'elements': [8, 8, 8, 8, 6, 6, 1, 1], 'xyz': [[1.2736, -1.1946, 0.0001], [-1.2736, 1.1946, 0.0001], [1.3636, 1.0924, -0.0001], [-1.3636, -1.0924, -0.0002], [0.7541, 0.0422, 0], [-0.7541, -0.0421, 0.0001], [2.2545, -1.1852, 0], [-2.2545, 1.1852, -0.0001]], 'bonds': [[0, 4, 1], [0, 6, 1], [1, 5, 1], [1, 7, 1], [2, 4, 2], [3, 5, 2], [4, 5, 1]]}, '311': {'elements': [8, 8, 8, 8, 8, 8, 8, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[0.0296, 0.2095, 1.6069], [-0.8558, 1.7979, -1.4962], [-1.3554, 2.2689, 0.6622], [-2.3908, -2.3046, -0.7871], [3.5351, -0.4033, -0.9273], [-2.5559, -0.6265, 0.7317], [2.5438, -1.1245, 0.9835], [0.1007, 0.362, 0.1941], [-0.4905, -0.8791, -0.4971], [1.5374, 0.7096, -0.2266], [-0.765, 1.5773, -0.1587], [-1.9098, -1.2305, -0.1154], [2.5767, -0.3568, 0.03], [0.112, -1.7555, -0.2286], [-0.4574, -0.7614, -1.5866], [1.8842, 1.608, 0.3], [1.5589, 0.9361, -1.3004], [0.462, 0.9771, 2.0186], [-1.4293, 2.5669, -1.7015], [-3.3078, -2.5252, -0.5172], [4.1914, -1.1116, -0.7546]], 'bonds': [[0, 7, 1], [0, 17, 1], [1, 10, 1], [1, 18, 1], [2, 10, 2], [3, 11, 1], [3, 19, 1], [4, 12, 1], [4, 20, 1], [5, 11, 2], [6, 12, 2], [7, 8, 1], [7, 9, 1], [7, 10, 1], [8, 11, 1], [8, 13, 1], [8, 14, 1], [9, 12, 1], [9, 15, 1], [9, 16, 1]]}, '612': {'elements': [8, 8, 8, 6, 6, 6, 1, 1, 1, 1, 1, 1], 'xyz': [[-1.3875, 1.1182, 0.1968], [1.4877, -1.0368, 0.2617], [1.2263, 1.1148, -0.4123], [-0.7078, -0.1118, 0.4002], [-1.3669, -1.1626, -0.4759], [0.7481, 0.0781, 0.0295], [-0.7822, -0.3748, 1.4601], [-1.2848, -0.8968, -1.536], [-2.4357, -1.2376, -0.2485], [-0.91, -2.1472, -0.3365], [-1.0263, 1.7604, 0.8318], [2.4313, -0.9049, 0.0279]], 'bonds': [[0, 3, 1], [0, 10, 1], [1, 5, 1], [1, 11, 1], [2, 5, 2], [3, 4, 1], [3, 5, 1], [3, 6, 1], [4, 7, 1], [4, 8, 1], [4, 9, 1]]}, '5793': {'elements': [8, 8, 8, 8, 8, 8, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[-0.6679, 1.1587, 0.257], [-0.887, -2.4483, -0.3388], [1.8623, -2.0693, 0.4696], [2.8609, 0.5414, -0.4619], [1.1222, 2.6552, 0.2574], [-3.3742, 0.9717, -0.1865], [-0.3727, -1.247, 0.23], [1.0856, -1.0709, -0.194], [-1.2211, -0.0621, -0.2375], [1.6082, 0.3151, 0.1839], [0.6388, 1.4132, -0.2534], [-2.655, -0.1577, 0.274], [-0.4248, -1.3522, 1.3206], [1.2066, -1.2487, -1.2697], [-1.2548, -0.0098, -1.3343], [1.7952, 0.3598, 1.2636], [0.5967, 1.5141, -1.344], [-2.6916, -0.1535, 1.3685], [-3.1564, -1.0581, -0.0922], [-0.8514, -2.3615, -1.3066], [1.4973, -2.9356, 0.22], [2.7165, 0.4989, -1.4227], [1.4876, 2.5033, 1.1448], [-2.9192, 1.7652, 0.144]], 'bonds': [[0, 8, 1], [0, 10, 1], [1, 6, 1], [1, 19, 1], [2, 7, 1], [2, 20, 1], [3, 9, 1], [3, 21, 1], [4, 10, 1], [4, 22, 1], [5, 11, 1], [5, 23, 1], [6, 7, 1], [6, 8, 1], [6, 12, 1], [7, 9, 1], [7, 13, 1], [8, 11, 1], [8, 14, 1], [9, 10, 1], [9, 15, 1], [10, 16, 1], [11, 17, 1], [11, 18, 1]]}, '5988': {'elements': [8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[-1.468, 0.4385, -0.9184], [-0.6033, -0.8919, 0.8122], [0.9285, 0.4834, -0.3053], [-3.0702, -2.0054, 1.1933], [-4.62, 0.6319, 0.7326], [1.2231, 0.2156, 2.5658], [3.6108, -1.7286, 0.6379], [3.15, 1.8347, 1.1537], [-1.9582, -1.848, -2.43], [-1.3845, 3.245, -0.8933], [3.8369, 0.2057, -2.5044], [-1.4947, -0.8632, -0.3037], [-2.9301, -1.0229, 0.1866], [-3.229, 0.3737, 0.6887], [-2.5505, 1.2243, -0.3791], [0.7534, -0.7453, 0.3971], [1.6462, -0.7853, 1.639], [3.1147, -0.5553, 1.2746], [3.2915, 0.6577, 0.3521], [2.2579, 0.7203, -0.7858], [-1.0903, -1.9271, -1.3122], [-2.0027, 2.5323, 0.1653], [2.5886, -0.1903, -1.9666], [-3.6217, -1.2732, -0.6273], [-2.8148, 0.5301, 1.6917], [-3.2289, 1.4361, -1.215], [1.0588, -1.5992, -0.2109], [1.5257, -1.753, 2.1409], [3.6908, -0.4029, 2.1956], [4.31, 0.675, -0.0511], [2.2441, 1.7505, -1.1644], [-1.1311, -2.9324, -0.8803], [-0.0995, -1.7686, -1.74], [-1.2448, 2.3605, 0.9369], [-2.799, 3.1543, 0.5841], [1.821, -0.1132, -2.7443], [2.6532, -1.2446, -1.6891], [-3.98, -1.9485, 1.5318], [-4.7364, 1.5664, 0.9746], [0.2787, 0.0666, 2.7433], [4.549, -1.5769, 0.4327], [3.3427, 2.6011, 0.5871], [-1.6962, -2.5508, -3.0488], [-0.679, 2.6806, -1.2535], [3.7489, 1.1234, -2.8135]], 'bonds': [[0, 11, 1], [0, 14, 1], [1, 11, 1], [1, 15, 1], [2, 15, 1], [2, 19, 1], [3, 12, 1], [3, 37, 1], [4, 13, 1], [4, 38, 1], [5, 16, 1], [5, 39, 1], [6, 17, 1], [6, 40, 1], [7, 18, 1], [7, 41, 1], [8, 20, 1], [8, 42, 1], [9, 21, 1], [9, 43, 1], [10, 22, 1], [10, 44, 1], [11, 12, 1], [11, 20, 1], [12, 13, 1], [12, 23, 1], [13, 14, 1], [13, 24, 1], [14, 21, 1], [14, 25, 1], [15, 16, 1], [15, 26, 1], [16, 17, 1], [16, 27, 1], [17, 18, 1], [17, 28, 1], [18, 19, 1], [18, 29, 1], [19, 22, 1], [19, 30, 1], [20, 31, 1], [20, 32, 1], [21, 33, 1], [21, 34, 1], [22, 35, 1], [22, 36, 1]]}, '54670067': {'elements': [8, 8, 8, 8, 8, 8, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[0.0932, -1.1066, 0.6445], [-1.3436, 0.0892, -1.3863], [0.8392, 2.3901, 0.2844], [-3.8929, -0.204, -0.3326], [3.022, 0.5695, -0.6056], [1.9915, -2.156, -0.1376], [-0.3397, 0.2618, 0.7853], [-1.6059, 0.4585, -0.033], [0.8212, 1.0265, 0.2887], [-2.7464, -0.4082, 0.4863], [1.8077, 0.2273, -0.1049], [1.3536, -1.1481, 0.1108], [-0.5154, 0.4609, 1.8484], [-1.9162, 1.5092, -0.0432], [-2.4989, -1.4735, 0.4351], [-3.0013, -0.1462, 1.5179], [-1.0999, -0.8522, -1.3986], [0.0039, 2.6957, 0.678], [-4.6023, -0.7644, 0.0257], [3.5024, -0.2572, -0.7856]], 'bonds': [[0, 6, 1], [0, 11, 1], [1, 7, 1], [1, 16, 1], [2, 8, 1], [2, 17, 1], [3, 9, 1], [3, 18, 1], [4, 10, 1], [4, 19, 1], [5, 11, 2], [6, 7, 1], [6, 8, 1], [6, 12, 1], [7, 9, 1], [7, 13, 1], [8, 10, 2], [9, 14, 1], [9, 15, 1], [10, 11, 1]]}, '2519': {'elements': [8, 8, 7, 7, 7, 7, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[0.47, 2.5688, 0.0006], [-3.1271, -0.4436, -0.0003], [-0.9686, -1.3125, 0], [2.2182, 0.1412, -0.0003], [-1.3477, 1.0797, -0.0001], [1.4119, -1.9372, 0.0002], [0.8579, 0.2592, -0.0008], [0.3897, -1.0264, -0.0004], [0.0307, 1.422, -0.0006], [-1.9061, -0.2495, -0.0004], [2.5032, -1.1998, 0.0003], [-1.4276, -2.696, 0.0008], [3.1926, 1.2061, 0.0003], [-2.2969, 2.1881, 0.0007], [3.5163, -1.5787, 0.0008], [-1.0451, -3.1973, -0.8937], [-2.5186, -2.7596, 0.0011], [-1.0447, -3.1963, 0.8957], [4.1992, 0.7801, 0.0002], [3.0468, 1.8092, -0.8992], [3.0466, 1.8083, 0.9004], [-1.8087, 3.1651, -0.0003], [-2.9322, 2.1027, 0.8881], [-2.9346, 2.1021, -0.8849]], 'bonds': [[0, 8, 2], [1, 9, 2], [2, 7, 1], [2, 9, 1], [2, 11, 1], [3, 6, 1], [3, 10, 1], [3, 12, 1], [4, 8, 1], [4, 9, 1], [4, 13, 1], [5, 7, 1], [5, 10, 2], [6, 7, 2], [6, 8, 1], [10, 14, 1], [11, 15, 1], [11, 16, 1], [11, 17, 1], [12, 18, 1], [12, 19, 1], [12, 20, 1], [13, 21, 1], [13, 22, 1], [13, 23, 1]]}, '681': {'elements': [8, 8, 7, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[-2.2392, 1.9626, 0.0548], [-3.3557, -0.5612, 0.3868], [4.4081, 0.2624, 0.3445], [2.1628, -0.0212, -0.6613], [0.704, -0.1603, -0.385], [2.9862, 0.1008, 0.6289], [-0.0999, 0.9759, -0.2919], [0.1434, -1.4267, -0.2187], [-1.4642, 0.8456, -0.0326], [-1.2209, -1.557, 0.0407], [-2.0247, -0.4208, 0.1336], [2.5111, -0.8817, -1.2481], [2.3332, 0.8564, -1.2993], [2.849, -0.7888, 1.2541], [2.6457, 0.9593, 1.2192], [0.3315, 1.9659, -0.4187], [0.7594, -2.3195, -0.2869], [-1.6445, -2.5496, 0.1686], [4.5468, 1.0868, -0.2388], [4.7362, -0.5285, -0.2089], [-3.1541, 1.6866, 0.2377], [-3.5639, -1.5074, 0.4721]], 'bonds': [[0, 8, 1], [0, 20, 1], [1, 10, 1], [1, 21, 1], [2, 5, 1], [2, 18, 1], [2, 19, 1], [3, 4, 1], [3, 5, 1], [3, 11, 1], [3, 12, 1], [4, 6, 2], [4, 7, 1], [5, 13, 1], [5, 14, 1], [6, 8, 1], [6, 15, 1], [7, 9, 2], [7, 16, 1], [8, 10, 2], [9, 10, 1], [9, 17, 1]]}, '5202': {'elements': [8, 7, 7, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[2.7352, 2.462, 0.0975], [0.1121, -2.3478, -0.1123], [-4.2402, 1.5678, -0.288], [-1.1857, -0.604, 0.3372], [0.1487, -0.1361, 0.1781], [-2.3744, 0.2167, 0.644], [0.9428, -1.2499, -0.103], [-1.1761, -1.9673, 0.1523], [-3.0873, 0.7369, -0.6178], [0.7591, 1.132, 0.2466], [2.3223, -1.1586, -0.3198], [2.1379, 1.2386, 0.032], [2.9057, 0.1096, -0.2468], [-3.0828, -0.3736, 1.2406], [-2.0842, 1.0654, 1.2769], [-1.9688, -2.7018, 0.1846], [0.4109, -3.2968, -0.2895], [-3.4225, -0.1074, -1.2312], [-2.3888, 1.3212, -1.2284], [0.1635, 2.0149, 0.4625], [2.9207, -2.0371, -0.5368], [3.9762, 0.2086, -0.4111], [-4.6455, 1.9395, -1.1461], [-3.9363, 2.3734, 0.2574], [2.0601, 3.1324, 0.2995]], 'bonds': [[0, 11, 1], [0, 24, 1], [1, 6, 1], [1, 7, 1], [1, 16, 1], [2, 8, 1], [2, 22, 1], [2, 23, 1], [3, 4, 1], [3, 5, 1], [3, 7, 2], [4, 6, 2], [4, 9, 1], [5, 8, 1], [5, 13, 1], [5, 14, 1], [6, 10, 1], [7, 15, 1], [8, 17, 1], [8, 18, 1], [9, 11, 2], [9, 19, 1], [10, 12, 2], [10, 20, 1], [11, 12, 1], [12, 21, 1]]}, '896': {'elements': [8, 8, 7, 7, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[-1.3636, 3.0246, 0.297], [3.7267, 0.6738, 0.6109], [-2.0703, -2.3711, -0.3715], [2.3445, -0.61, -0.7547], [-0.1101, -1.7944, 0.4955], [-0.859, -0.6075, 0.2605], [1.2503, -1.8778, 1.0635], [-2.0848, -0.9972, -0.2836], [-0.8813, -2.8618, 0.097], [2.3739, -1.8247, 0.0151], [-0.611, 0.7654, 0.459], [-3.0788, -0.0792, -0.6406], [-1.5962, 1.695, 0.1067], [-2.8103, 1.277, -0.4346], [3.0269, 0.5423, -0.3899], [2.8456, 1.6577, -1.3843], [-0.1024, 3.3879, 0.8542], [1.3526, -2.8116, 1.6311], [1.3966, -1.0685, 1.7903], [-0.6921, -3.9263, 0.1033], [3.3454, -1.9117, 0.5137], [2.278, -2.6566, -0.6913], [-2.8284, -2.935, -0.7304], [0.3442, 1.0364, 0.8902], [-4.0243, -0.4036, -1.062], [-3.5659, 2.0117, -0.7032], [1.7948, -0.6075, -1.6092], [3.0749, 2.6144, -0.9071], [3.5238, 1.5023, -2.2277], [1.8151, 1.6892, -1.7492], [-0.0896, 4.4796, 0.9383], [0.7249, 3.1112, 0.1938], [0.0217, 2.99, 1.8672]], 'bonds': [[0, 12, 1], [0, 16, 1], [1, 14, 2], [2, 7, 1], [2, 8, 1], [2, 22, 1], [3, 9, 1], [3, 14, 1], [3, 26, 1], [4, 5, 1], [4, 6, 1], [4, 8, 2], [5, 7, 2], [5, 10, 1], [6, 9, 1], [6, 17, 1], [6, 18, 1], [7, 11, 1], [8, 19, 1], [9, 20, 1], [9, 21, 1], [10, 12, 2], [10, 23, 1], [11, 13, 2], [11, 24, 1], [12, 13, 1], [13, 25, 1], [14, 15, 1], [15, 27, 1], [15, 28, 1], [15, 29, 1], [16, 30, 1], [16, 31, 1], [16, 32, 1]]}, '338': {'elements': [8, 8, 8, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1], 'xyz': [[0.2626, -2.1794, -0.1866], [2.2319, 1.3945, -0.4792], [2.4659, -0.6561, 0.473], [0.279, 0.2094, 0.0344], [-0.4094, -0.9983, -0.0809], [-0.4275, 1.4075, 0.1399], [-1.8043, -1.0077, -0.0907], [-1.8223, 1.3979, 0.13], [-2.5108, 0.1904, 0.0146], [1.7349, 0.2418, 0.0455], [0.0796, 2.3632, 0.2437], [-2.3539, -1.941, -0.1801], [-2.3728, 2.3304, 0.215], [-3.5968, 0.1831, 0.0077], [-0.3805, -2.9057, -0.2573], [3.2128, 1.4077, -0.4679]], 'bonds': [[0, 4, 1], [0, 14, 1], [1, 9, 1], [1, 15, 1], [2, 9, 2], [3, 4, 1], [3, 5, 2], [3, 9, 1], [4, 6, 2], [5, 7, 1], [5, 10, 1], [6, 8, 1], [6, 11, 1], [7, 8, 2], [7, 12, 1], [8, 13, 1]]}, '1254': {'elements': [8, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[0.4167, 2.3656, 0.4212], [0.7056, -0.0351, 0.4283], [-0.0704, 1.1567, -0.156], [0.1195, -1.3636, -0.067], [-2.1491, -0.2825, -0.3743], [-1.5705, 1.0447, 0.1258], [-1.3769, -1.4666, 0.2195], [2.1959, 0.0476, 0.0872], [-3.6356, -0.3844, -0.038], [2.964, -1.0757, 0.7771], [2.4009, -0.0067, -1.4238], [0.6107, 0.0011, 1.5233], [0.0505, 1.2366, -1.2394], [0.6057, -2.217, 0.4162], [0.2458, -1.4865, -1.1471], [-2.0478, -0.3149, -1.4673], [-2.0912, 1.8891, -0.3438], [-1.7507, 1.1543, 1.204], [-1.7607, -2.4073, -0.1934], [-1.5344, -1.5097, 1.305], [2.5987, 0.9985, 0.4579], [-4.1928, 0.4445, -0.4872], [-4.0574, -1.319, -0.4227], [-3.8026, -0.3576, 1.0441], [2.7722, -2.0566, 0.3315], [4.042, -0.8974, 0.6899], [2.7273, -1.1242, 1.8452], [2.1015, -0.9567, -1.8739], [3.4719, 0.0983, -1.6398], [1.9134, 0.8109, -1.9586], [0.2875, 2.3126, 1.3836]], 'bonds': [[0, 2, 1], [0, 30, 1], [1, 2, 1], [1, 3, 1], [1, 7, 1], [1, 11, 1], [2, 5, 1], [2, 12, 1], [3, 6, 1], [3, 13, 1], [3, 14, 1], [4, 5, 1], [4, 6, 1], [4, 8, 1], [4, 15, 1], [5, 16, 1], [5, 17, 1], [6, 18, 1], [6, 19, 1], [7, 9, 1], [7, 10, 1], [7, 20, 1], [8, 21, 1], [8, 22, 1], [8, 23, 1], [9, 24, 1], [9, 25, 1], [9, 26, 1], [10, 27, 1], [10, 28, 1], [10, 29, 1]]}, '2537': {'elements': [8, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[-2.5236, 0.3669, 0.2597], [0.9678, 0.2884, 0.4111], [-0.2144, 0.5208, -0.5698], [0.6028, -1.2103, 0.6019], [-0.0159, -0.564, -1.6533], [0.5689, -1.7483, -0.8515], [-0.8584, -1.1836, 1.1146], [-1.3694, -0.0317, 0.2721], [2.3676, 0.5153, -0.1924], [0.9057, 1.1276, 1.7038], [-0.431, 1.919, -1.0963], [1.2723, -1.7778, 1.2529], [0.6783, -0.2453, -2.4382], [-0.9584, -0.8477, -2.1359], [-0.048, -2.6478, -0.9503], [1.5732, -2, -1.2082], [-0.9222, -0.9376, 2.1767], [-1.4018, -2.1053, 0.8944], [2.5336, 0.0122, -1.1475], [3.1412, 0.1571, 0.4966], [2.5459, 1.5824, -0.3673], [1.6122, 0.7384, 2.4456], [-0.0812, 1.1504, 2.1737], [1.1747, 2.171, 1.5025], [0.4428, 2.2768, -1.6497], [-1.2923, 1.9524, -1.7726], [-0.6326, 2.625, -0.2839]], 'bonds': [[0, 7, 2], [1, 2, 1], [1, 3, 1], [1, 8, 1], [1, 9, 1], [2, 4, 1], [2, 7, 1], [2, 10, 1], [3, 5, 1], [3, 6, 1], [3, 11, 1], [4, 5, 1], [4, 12, 1], [4, 13, 1], [5, 14, 1], [5, 15, 1], [6, 7, 1], [6, 16, 1], [6, 17, 1], [8, 18, 1], [8, 19, 1], [8, 20, 1], [9, 21, 1], [9, 22, 1], [9, 23, 1], [10, 24, 1], [10, 25, 1], [10, 26, 1]]}, '22311': {'elements': [6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[0.7192, -0.0434, -0.3658], [0.0421, -1.2082, 0.3534], [0.0383, 1.2842, -0.0178], [-1.4408, -1.2988, -0.0167], [-2.1402, 0.0377, -0.0377], [-1.4599, 1.197, -0.0219], [2.1674, 0.006, 0.0127], [-3.6392, -0.0018, -0.0797], [3.1503, -0.1695, -1.1067], [2.5629, 0.1968, 1.2801], [0.6243, -0.2083, -1.4484], [0.1131, -1.0963, 1.4436], [0.5319, -2.1584, 0.1048], [0.3467, 2.0435, -0.7479], [0.3327, 1.6654, 0.9672], [-1.9359, -1.9678, 0.6974], [-1.5405, -1.7572, -1.0086], [-1.9997, 2.1405, -0.0187], [-3.979, -0.5416, -0.9696], [-4.0784, 1.0009, -0.1102], [-4.031, -0.5107, 0.8069], [3.0066, -1.1416, -1.5896], [3.0161, 0.6165, -1.857], [4.1868, -0.1219, -0.7567], [3.6171, 0.2302, 1.5362], [1.8613, 0.3225, 2.0973]], 'bonds': [[0, 1, 1], [0, 2, 1], [0, 6, 1], [0, 10, 1], [1, 3, 1], [1, 11, 1], [1, 12, 1], [2, 5, 1], [2, 13, 1], [2, 14, 1], [3, 4, 1], [3, 15, 1], [3, 16, 1], [4, 5, 2], [4, 7, 1], [5, 17, 1], [6, 8, 1], [6, 9, 2], [7, 18, 1], [7, 19, 1], [7, 20, 1], [8, 21, 1], [8, 22, 1], [8, 23, 1], [9, 24, 1], [9, 25, 1]]}, '1183': {'elements': [8, 8, 8, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[2.2627, -0.987, 0], [2.3372, 1.7917, 0.0004], [-3.6702, -0.303, 0.0004], [1.1085, -0.2634, -0.0001], [-1.3066, -0.1985, -0.0002], [-0.1177, -0.9281, -0.0001], [1.146, 1.1309, -0.0002], [-1.269, 1.1959, -0.0002], [-0.0428, 1.8606, -0.0001], [-2.5853, -0.8912, -0.0001], [2.1371, -2.4077, 0.0001], [-0.2062, -2.0095, 0], [-2.1826, 1.7848, -0.0002], [-0.0279, 2.9473, 0], [-2.553, -1.994, -0.0004], [1.6477, -2.7702, -0.9105], [1.6479, -2.7701, 0.9106], [3.1516, -2.8203, 0], [2.1681, 2.7496, 0.0005]], 'bonds': [[0, 3, 1], [0, 10, 1], [1, 6, 1], [1, 18, 1], [2, 9, 2], [3, 5, 1], [3, 6, 2], [4, 5, 2], [4, 7, 1], [4, 9, 1], [5, 11, 1], [6, 8, 1], [7, 8, 2], [7, 12, 1], [8, 13, 1], [9, 14, 1], [10, 15, 1], [10, 16, 1], [10, 17, 1]]}, '637511': {'elements': [8, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[4.3579, 0.4145, -0.1669], [-0.4363, -0.2819, 0.0928], [-0.8263, 1.0571, 0.1133], [-1.397, -1.2865, -0.0224], [-2.1772, 1.3916, 0.0186], [-2.7479, -0.9521, -0.1173], [0.9725, -0.6306, 0.1911], [-3.1379, 0.387, -0.0968], [2.0042, 0.1995, -0.0732], [3.388, -0.2986, 0.0608], [-0.115, 1.871, 0.22], [-1.1121, -2.3357, -0.0415], [1.182, -1.6553, 0.4922], [-2.482, 2.4339, 0.0389], [-3.4962, -1.7341, -0.2071], [-4.1899, 0.6473, -0.1696], [1.8888, 1.2254, -0.4003], [3.5005, -1.3484, 0.379]], 'bonds': [[0, 9, 2], [1, 2, 2], [1, 3, 1], [1, 6, 1], [2, 4, 1], [2, 10, 1], [3, 5, 2], [3, 11, 1], [4, 7, 2], [4, 13, 1], [5, 7, 1], [5, 14, 1], [6, 8, 2], [6, 12, 1], [7, 15, 1], [8, 9, 1], [8, 16, 1], [9, 17, 1]]}, '637566': {'elements': [8, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[4.2204, -1.7134, -0.1687], [0.0505, 0.6359, 0.6315], [-0.938, 0.7573, -0.5357], [1.5036, 0.6658, 0.206], [-2.3721, 0.711, -0.086], [-3.1967, -0.3525, -0.0459], [1.9487, 1.9407, -0.4639], [2.3869, -0.3304, 0.4126], [-4.6158, -0.1965, 0.4324], [-2.8258, -1.7551, -0.4351], [3.8383, -0.3625, 0.0528], [-0.1211, 1.4494, 1.3486], [-0.1534, -0.295, 1.1772], [-0.7375, -0.023, -1.2788], [-0.7884, 1.7082, -1.0622], [-2.7618, 1.6728, 0.2458], [1.5131, 2.8068, 0.0468], [1.6202, 1.9571, -1.5079], [3.0314, 2.0908, -0.4436], [2.0179, -1.2125, 0.9354], [-4.7895, -0.8207, 1.3152], [-4.8543, 0.837, 0.7048], [-5.3153, -0.502, -0.3527], [-3.4147, -2.0746, -1.3011], [-1.7688, -1.8643, -0.6903], [-3.0285, -2.4424, 0.3932], [4.45, 0.0386, 0.8663], [4.0531, 0.1869, -0.8668], [4.1513, -2.1849, 0.6792]], 'bonds': [[0, 10, 1], [0, 28, 1], [1, 2, 1], [1, 3, 1], [1, 11, 1], [1, 12, 1], [2, 4, 1], [2, 13, 1], [2, 14, 1], [3, 6, 1], [3, 7, 2], [4, 5, 2], [4, 15, 1], [5, 8, 1], [5, 9, 1], [6, 16, 1], [6, 17, 1], [6, 18, 1], [7, 10, 1], [7, 19, 1], [8, 20, 1], [8, 21, 1], [8, 22, 1], [9, 23, 1], [9, 24, 1], [9, 25, 1], [10, 26, 1], [10, 27, 1]]}, '3314': {'elements': [8, 8, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[2.0666, 1.4819, 0.5333], [3.0579, -0.9369, -0.4101], [-0.9919, -0.5156, 0.4023], [-2.4471, -0.3684, 0.6927], [-0.1282, 0.5611, 0.6039], [1.233, 0.4237, 0.3316], [-0.4943, -1.7296, -0.0715], [1.7303, -0.7904, -0.1421], [0.8666, -1.867, -0.3438], [-3.2408, 0.1086, -0.496], [2.2644, 2.37, -0.5652], [-3.9163, 1.2627, -0.5351], [-2.86, -1.3313, 1.0209], [-2.5849, 0.3063, 1.5481], [-0.5103, 1.5101, 0.9727], [-1.1567, -2.5758, -0.2342], [1.2408, -2.8182, -0.7126], [-3.2737, -0.5407, -1.3677], [1.3175, 2.8354, -0.8569], [2.7003, 1.8386, -1.4172], [2.9576, 3.1548, -0.2508], [3.2185, -1.8416, -0.729], [-4.4748, 1.5427, -1.4215], [-3.9234, 1.9441, 0.3084]], 'bonds': [[0, 5, 1], [0, 10, 1], [1, 7, 1], [1, 21, 1], [2, 3, 1], [2, 4, 2], [2, 6, 1], [3, 9, 1], [3, 12, 1], [3, 13, 1], [4, 5, 1], [4, 14, 1], [5, 7, 2], [6, 8, 2], [6, 15, 1], [7, 8, 1], [8, 16, 1], [9, 11, 2], [9, 17, 1], [10, 18, 1], [10, 19, 1], [10, 20, 1], [11, 22, 1], [11, 23, 1]]}, '1548943': {'elements': [8, 8, 8, 7, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[-3.072, -1.1978, -1.6178], [0.1878, 2.8332, -1.6625], [1.4469, 3.4844, 0.7288], [-3.0435, -0.9878, 0.698], [-0.1532, -2.7807, -0.2617], [-1.3568, -3.4137, 0.4471], [1.1649, -2.9637, 0.4986], [-2.6677, -3.1597, -0.2969], [4.3193, -0.8137, -0.3766], [2.3448, -2.3597, -0.2073], [-2.9468, -1.6829, -0.4955], [3.1301, -1.4139, 0.3296], [-3.3105, 0.4304, 0.7665], [-2.0471, 1.2414, 0.7528], [5.5978, -1.0917, 0.4134], [4.1182, 0.6898, -0.563], [-1.5052, 1.6682, -0.4595], [-1.4152, 1.5683, 1.9527], [-0.3315, 2.4221, -0.4721], [-0.2414, 2.3217, 1.9401], [0.3004, 2.7488, 0.7277], [-0.5191, 2.4571, -2.8426], [-0.0604, -3.2152, -1.2653], [-0.3197, -1.7056, -0.4004], [-1.4166, -3.0305, 1.4722], [-1.2009, -4.4962, 0.5286], [1.0607, -2.54, 1.5052], [1.3588, -4.0354, 0.6292], [-3.5042, -3.5994, 0.2583], [-2.6391, -3.6413, -1.2812], [4.4308, -1.2656, -1.3705], [2.5632, -2.7349, -1.204], [2.9108, -1.0453, 1.3294], [-3.8754, 0.6149, 1.6874], [-3.9609, 0.7198, -0.0674], [-2.9424, -1.4861, 1.5768], [6.4701, -0.6796, -0.1053], [5.7589, -2.169, 0.5323], [5.5592, -0.6446, 1.4133], [4.0219, 1.2064, 0.3988], [4.9665, 1.1305, -1.0977], [3.2133, 0.8952, -1.1461], [-2.0405, 1.3881, -1.36], [-1.8264, 1.2398, 2.9035], [0.241, 2.5685, 2.8821], [1.7425, 3.6089, 1.647], [0.0349, 2.8663, -3.6938], [-1.5201, 2.9009, -2.8727], [-0.5401, 1.3694, -2.9714]], 'bonds': [[0, 10, 2], [1, 18, 1], [1, 21, 1], [2, 20, 1], [2, 45, 1], [3, 10, 1], [3, 12, 1], [3, 35, 1], [4, 5, 1], [4, 6, 1], [4, 22, 1], [4, 23, 1], [5, 7, 1], [5, 24, 1], [5, 25, 1], [6, 9, 1], [6, 26, 1], [6, 27, 1], [7, 10, 1], [7, 28, 1], [7, 29, 1], [8, 11, 1], [8, 14, 1], [8, 15, 1], [8, 30, 1], [9, 11, 2], [9, 31, 1], [11, 32, 1], [12, 13, 1], [12, 33, 1], [12, 34, 1], [13, 16, 2], [13, 17, 1], [14, 36, 1], [14, 37, 1], [14, 38, 1], [15, 39, 1], [15, 40, 1], [15, 41, 1], [16, 18, 1], [16, 42, 1], [17, 19, 2], [17, 43, 1], [18, 20, 2], [19, 20, 1], [19, 44, 1], [21, 46, 1], [21, 47, 1], [21, 48, 1]]}, '5997': {'elements': [8, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[7.4996, 1.5828, -0.3199], [-0.8177, -1.1082, -0.2032], [-0.1192, -0.4371, 0.9962], [1.4069, -0.5652, 0.9577], [1.9478, 0.0601, -0.3611], [-2.2919, -0.8444, 0.189], [-0.3507, -0.3835, -1.4733], [3.5192, -0.0819, -0.4669], [-0.8724, -0.9821, 2.2059], [1.1802, -0.4327, -1.6188], [-2.3228, -1.1293, 1.7092], [2.0419, 0.1295, 2.1715], [-3.3507, -1.6209, -0.5805], [-0.536, -2.6262, -0.3284], [4.1902, 0.2693, 0.8685], [4.025, 0.9005, -1.5654], [3.5099, 0.3709, 2.0236], [3.9298, -1.5261, -0.8427], [5.6816, 0.5131, 0.8483], [5.5422, 1.0788, -1.6005], [-4.7871, -1.2758, -0.1342], [6.0799, 1.5067, -0.2396], [-3.211, -1.3511, -2.0841], [-5.1857, 0.2026, -0.2341], [-6.595, 0.4923, 0.2927], [-7.021, 1.9641, 0.1265], [-6.9608, 2.4322, -1.3284], [-6.132, 2.8612, 0.9919], [-0.342, 0.643, 0.9624], [1.6832, -1.6247, 1.0013], [1.7287, 1.1384, -0.2924], [-2.4681, 0.2316, 0.0536], [-0.6679, 0.667, -1.4515], [-0.7587, -0.8152, -2.3872], [-0.8128, -0.3057, 3.0646], [-0.4762, -1.9538, 2.5211], [1.4682, -1.4584, -1.8669], [1.4577, 0.1809, -2.4834], [-2.6868, -2.138, 1.9354], [-2.9829, -0.4196, 2.2204], [1.8749, -0.4861, 3.0637], [1.5596, 1.0968, 2.3598], [-3.228, -2.6991, -0.4184], [-0.9839, -3.0472, -1.2333], [0.5324, -2.8514, -0.3834], [-0.9299, -3.1942, 0.5205], [3.5741, 1.89, -1.4087], [3.6971, 0.566, -2.5568], [4.0374, 0.6439, 2.9344], [3.6098, -1.7868, -1.8567], [5.0153, -1.6694, -0.8217], [3.5014, -2.2625, -0.155], [6.0427, 0.885, 1.816], [6.2092, -0.4372, 0.6979], [6.0327, 0.154, -1.9285], [5.8095, 1.8311, -2.3531], [-5.4968, -1.8725, -0.7224], [-4.9223, -1.6028, 0.9045], [5.7045, 2.5078, 0.0055], [-3.0371, -0.2938, -2.3068], [-4.1284, -1.6408, -2.6111], [-2.4266, -1.9624, -2.5342], [-4.4754, 0.806, 0.3359], [-5.1073, 0.5076, -1.2817], [7.8276, 1.8603, 0.5525], [-6.6571, 0.208, 1.3505], [-7.3119, -0.1425, -0.2432], [-8.0556, 2.0552, 0.4799], [-7.5096, 1.746, -1.9817], [-7.4214, 3.4218, -1.425], [-5.9346, 2.5173, -1.6989], [-6.107, 2.5091, 2.0285], [-6.526, 3.8837, 1.0014], [-5.1039, 2.9156, 0.6205]], 'bonds': [[0, 21, 1], [0, 64, 1], [1, 2, 1], [1, 5, 1], [1, 6, 1], [1, 13, 1], [2, 3, 1], [2, 8, 1], [2, 28, 1], [3, 4, 1], [3, 11, 1], [3, 29, 1], [4, 7, 1], [4, 9, 1], [4, 30, 1], [5, 10, 1], [5, 12, 1], [5, 31, 1], [6, 9, 1], [6, 32, 1], [6, 33, 1], [7, 14, 1], [7, 15, 1], [7, 17, 1], [8, 10, 1], [8, 34, 1], [8, 35, 1], [9, 36, 1], [9, 37, 1], [10, 38, 1], [10, 39, 1], [11, 16, 1], [11, 40, 1], [11, 41, 1], [12, 20, 1], [12, 22, 1], [12, 42, 1], [13, 43, 1], [13, 44, 1], [13, 45, 1], [14, 16, 2], [14, 18, 1], [15, 19, 1], [15, 46, 1], [15, 47, 1], [16, 48, 1], [17, 49, 1], [17, 50, 1], [17, 51, 1], [18, 21, 1], [18, 52, 1], [18, 53, 1], [19, 21, 1], [19, 54, 1], [19, 55, 1], [20, 23, 1], [20, 56, 1], [20, 57, 1], [21, 58, 1], [22, 59, 1], [22, 60, 1], [22, 61, 1], [23, 24, 1], [23, 62, 1], [23, 63, 1], [24, 25, 1], [24, 65, 1], [24, 66, 1], [25, 26, 1], [25, 27, 1], [25, 67, 1], [26, 68, 1], [26, 69, 1], [26, 70, 1], [27, 71, 1], [27, 72, 1], [27, 73, 1]]}, '5280489': {'elements': [6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[-12.8901, -0.8145, -0.5076], [12.8997, 0.441, 0.6411], [-14.2559, -0.0801, -0.4187], [13.9687, -0.5754, 1.1283], [-14.1325, 1.4021, -0.7232], [14.2584, -1.6458, 0.0914], [-11.7656, -0.011, 0.1873], [11.7051, -0.2704, -0.0369], [-13.1937, 2.0628, 0.2749], [12.9914, -2.4292, -0.2171], [-11.9254, 1.2838, 0.56], [11.7507, -1.5779, -0.3966], [-12.5294, -1.027, -1.9959], [-13.1074, -2.1999, 0.1487], [13.5556, 1.4186, -0.3613], [12.4673, 1.2391, 1.8955], [-10.5162, -0.7258, 0.3915], [10.5386, 0.5604, -0.2876], [-10.9033, 2.1251, 1.289], [10.6162, -2.364, -1.0125], [-9.3101, -0.1674, 0.2], [9.2794, 0.1212, -0.1333], [-8.0143, -0.8203, 0.3882], [8.0576, 0.8903, -0.3702], [-8.0214, -2.2597, 0.8498], [8.2067, 2.3079, -0.8682], [-6.8238, -0.2163, 0.1826], [6.8152, 0.3903, -0.1964], [-5.4906, -0.7696, 0.3389], [5.5378, 1.0456, -0.3959], [-4.3789, -0.0528, 0.0989], [4.3476, 0.4561, -0.1936], [-2.9988, -0.5222, 0.2249], [3.0244, 1.0661, -0.3595], [-2.7772, -1.9381, 0.6986], [2.9783, 2.4996, -0.8248], [-1.9244, 0.254, -0.033], [1.9379, 0.305, -0.1059], [-0.52, -0.0913, 0.054], [0.5427, 0.6895, -0.2053], [-14.9809, -0.5336, -1.1065], [-14.678, -0.1942, 0.5896], [14.9007, -0.0578, 1.3881], [13.6261, -1.0679, 2.0491], [-15.118, 1.8792, -0.6708], [-13.7657, 1.5561, -1.7445], [15.0309, -2.3289, 0.4631], [14.6555, -1.1947, -0.8253], [-12.9377, 3.0589, -0.1072], [-13.7245, 2.2123, 1.2241], [13.1799, -3.0184, -1.1229], [12.7999, -3.1441, 0.5935], [-13.3418, -1.5315, -2.5315], [-11.634, -1.6498, -2.1064], [-12.3301, -0.0788, -2.507], [-12.2784, -2.8883, -0.0477], [-14.0093, -2.6823, -0.2474], [-13.2289, -2.1122, 1.2346], [12.8973, 2.2601, -0.6035], [13.8132, 0.9231, -1.3038], [14.4766, 1.8465, 0.0515], [13.3367, 1.6674, 2.4081], [11.9395, 0.5977, 2.611], [11.8023, 2.0723, 1.6424], [-10.594, -1.7437, 0.7546], [10.735, 1.5667, -0.6416], [-11.4085, 2.7969, 1.9939], [-10.343, 2.7487, 0.5854], [-10.2131, 1.5415, 1.9032], [10.0172, -2.8518, -0.2374], [11.0083, -3.1587, -1.6589], [9.9808, -1.7688, -1.6729], [-9.2338, 0.8426, -0.1967], [9.0889, -0.8649, 0.2815], [-7.0523, -2.7392, 0.9778], [-8.5673, -2.8803, 0.1289], [-8.5251, -2.3381, 1.8208], [8.7409, 2.9103, -0.1238], [7.2876, 2.8471, -1.0927], [8.7877, 2.3189, -1.7983], [-6.844, 0.8237, -0.1458], [6.7362, -0.642, 0.1473], [-5.3867, -1.7974, 0.6561], [5.5437, 2.0792, -0.714], [-4.4832, 0.9825, -0.2248], [4.3471, -0.5839, 0.1336], [-3.275, -2.0922, 1.6638], [-3.2048, -2.644, -0.0234], [-1.7457, -2.2497, 0.8542], [3.4831, 3.1529, -0.1041], [1.9677, 2.8941, -0.9455], [3.4696, 2.6034, -1.799], [-2.1061, 1.2785, -0.3592], [2.0859, -0.7259, 0.2177], [-0.2764, -1.104, 0.3568], [0.3341, 1.7091, -0.5157]], 'bonds': [[0, 2, 1], [0, 6, 1], [0, 12, 1], [0, 13, 1], [1, 3, 1], [1, 7, 1], [1, 14, 1], [1, 15, 1], [2, 4, 1], [2, 40, 1], [2, 41, 1], [3, 5, 1], [3, 42, 1], [3, 43, 1], [4, 8, 1], [4, 44, 1], [4, 45, 1], [5, 9, 1], [5, 46, 1], [5, 47, 1], [6, 10, 2], [6, 16, 1], [7, 11, 2], [7, 17, 1], [8, 10, 1], [8, 48, 1], [8, 49, 1], [9, 11, 1], [9, 50, 1], [9, 51, 1], [10, 18, 1], [11, 19, 1], [12, 52, 1], [12, 53, 1], [12, 54, 1], [13, 55, 1], [13, 56, 1], [13, 57, 1], [14, 58, 1], [14, 59, 1], [14, 60, 1], [15, 61, 1], [15, 62, 1], [15, 63, 1], [16, 20, 2], [16, 64, 1], [17, 21, 2], [17, 65, 1], [18, 66, 1], [18, 67, 1], [18, 68, 1], [19, 69, 1], [19, 70, 1], [19, 71, 1], [20, 22, 1], [20, 72, 1], [21, 23, 1], [21, 73, 1], [22, 24, 1], [22, 26, 2], [23, 25, 1], [23, 27, 2], [24, 74, 1], [24, 75, 1], [24, 76, 1], [25, 77, 1], [25, 78, 1], [25, 79, 1], [26, 28, 1], [26, 80, 1], [27, 29, 1], [27, 81, 1], [28, 30, 2], [28, 82, 1], [29, 31, 2], [29, 83, 1], [30, 32, 1], [30, 84, 1], [31, 33, 1], [31, 85, 1], [32, 34, 1], [32, 36, 2], [33, 35, 1], [33, 37, 2], [34, 86, 1], [34, 87, 1], [34, 88, 1], [35, 89, 1], [35, 90, 1], [35, 91, 1], [36, 38, 1], [36, 92, 1], [37, 39, 1], [37, 93, 1], [38, 39, 2], [38, 94, 1], [39, 95, 1]]}, '5957': {'elements': [15, 15, 15, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 7, 7, 7, 7, 7, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[2.4265, -1.6857, -1.6031], [3.9689, 0.2041, 0.0446], [2.2747, 1.303, 2.1955], [-1.0178, -1.3778, 0.9927], [-4.3652, -2.3641, 0.1309], [-2.5758, -3.9668, 1.4015], [1.3208, -1.9591, -0.4537], [3.7219, -1.149, -0.8007], [2.8767, -3.1624, -2.087], [1.9724, -0.782, -2.7124], [2.7556, 0.2051, 1.1116], [3.5653, 1.383, -0.9853], [5.3343, 0.3384, 0.6516], [1.7777, 2.534, 1.2735], [0.8978, 0.6865, 2.7749], [3.3046, 1.6552, 3.2283], [-2.6388, 0.2831, 0.4989], [-3.6007, 2.2916, 0.3624], [-0.7069, 0.6511, -0.9276], [-0.682, 2.9223, -1.8204], [-2.3836, 4.5242, -1.3048], [-2.9897, -2.1242, -0.0859], [-2.123, -3.3336, 0.2049], [-2.4294, -1.1072, 0.8967], [-0.7601, -2.7011, 0.4686], [0.0836, -2.5627, -0.7909], [-1.841, 1.032, -0.3205], [-3.6828, 1.0847, 0.8822], [-2.4541, 2.2726, -0.3915], [-1.8319, 3.2377, -1.1771], [-0.1981, 1.6671, -1.658], [-2.8499, -1.7973, -1.1228], [-2.1212, -4.0831, -0.5917], [-2.8607, -1.2132, 1.8999], [-0.1966, -3.2397, 1.2389], [-0.4109, -1.9406, -1.5424], [0.2771, -3.5479, -1.2272], [-4.4943, -2.5765, 1.0706], [-3.4307, -4.3847, 1.2014], [-4.4692, 0.7349, 1.5371], [0.7256, 1.4585, -2.1836], [-3.2418, 4.7619, -0.8261], [-1.913, 5.208, -1.8817], [2.3128, -3.6443, -2.7289], [4.2015, 1.6396, -1.6863], [1.5146, 3.3749, 1.7047], [0.4457, 1.1452, 3.5146]], 'bonds': [[0, 6, 1], [0, 7, 1], [0, 8, 1], [0, 9, 2], [1, 7, 1], [1, 10, 1], [1, 11, 1], [1, 12, 2], [2, 10, 1], [2, 13, 1], [2, 14, 1], [2, 15, 2], [3, 23, 1], [3, 24, 1], [4, 21, 1], [4, 37, 1], [5, 22, 1], [5, 38, 1], [6, 25, 1], [8, 43, 1], [11, 44, 1], [13, 45, 1], [14, 46, 1], [16, 23, 1], [16, 26, 1], [16, 27, 1], [17, 27, 2], [17, 28, 1], [18, 26, 2], [18, 30, 1], [19, 29, 1], [19, 30, 2], [20, 29, 1], [20, 41, 1], [20, 42, 1], [21, 22, 1], [21, 23, 1], [21, 31, 1], [22, 24, 1], [22, 32, 1], [23, 33, 1], [24, 25, 1], [24, 34, 1], [25, 35, 1], [25, 36, 1], [26, 28, 1], [27, 39, 1], [28, 29, 2], [30, 40, 1]]}, '124886': {'elements': [16, 8, 8, 8, 8, 8, 8, 7, 7, 7, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[-1.7509, -1.5088, -2.1175], [1.2983, 2.0308, -0.8892], [-2.1637, -0.2769, 1.4389], [4.4181, -2.0946, 0.9251], [5.7469, -1.3999, -0.7759], [-4.9838, -1.16, -0.5671], [-6.6057, -0.8539, 0.9897], [-0.014, 0.2979, -0.0702], [6.0965, 1.0018, 0.5309], [-3.6061, 0.9555, 0.1037], [3.6846, 0.9528, 0.1116], [2.3556, 0.2273, 0.3324], [-1.2834, 0.7853, -0.5578], [4.8663, 0.2491, 0.7881], [1.1809, 0.9707, -0.2805], [-1.5867, 0.3012, -1.9779], [-2.3722, 0.4241, 0.4507], [5.08, -1.1415, 0.2183], [-4.7985, 0.7329, 0.8876], [-5.5621, -0.4936, 0.4591], [3.6029, 1.9786, 0.4951], [3.8644, 1.0381, -0.9689], [2.3815, -0.7699, -0.1211], [2.1658, 0.1108, 1.4059], [-1.2286, 1.8818, -0.5803], [4.717, 0.1804, 1.8714], [-0.0001, -0.5881, 0.4275], [-2.5107, 0.7446, -2.3611], [-0.781, 0.6059, -2.6549], [6.8683, 0.5812, 1.0476], [5.9982, 1.95, 0.892], [-3.6891, 1.5405, -0.7219], [-5.441, 1.6077, 0.7547], [-4.524, 0.6226, 1.9408], [-1.984, -1.5383, -3.4378], [4.549, -2.989, 0.544], [-5.4986, -1.9538, -0.8264]], 'bonds': [[0, 15, 1], [0, 34, 1], [1, 14, 2], [2, 16, 2], [3, 17, 1], [3, 35, 1], [4, 17, 2], [5, 19, 1], [5, 36, 1], [6, 19, 2], [7, 12, 1], [7, 14, 1], [7, 26, 1], [8, 13, 1], [8, 29, 1], [8, 30, 1], [9, 16, 1], [9, 18, 1], [9, 31, 1], [10, 11, 1], [10, 13, 1], [10, 20, 1], [10, 21, 1], [11, 14, 1], [11, 22, 1], [11, 23, 1], [12, 15, 1], [12, 16, 1], [12, 24, 1], [13, 17, 1], [13, 25, 1], [15, 27, 1], [15, 28, 1], [18, 19, 1], [18, 32, 1], [18, 33, 1]]}, '171548': {'elements': [16, 8, 8, 8, 7, 7, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'xyz': [[-2.4613, 1.9562, 1.0264], [-3.0282, -2.7745, 0.7862], [5.9601, -0.7286, -0.8625], [5.2345, -0.1562, 1.2118], [-1.6389, -1.0776, -0.0379], [-3.8653, -0.876, -0.3016], [-1.7963, 0.1561, -0.7847], [-3.3272, 0.3325, -0.8946], [-1.1759, 1.3861, -0.1164], [-3.7881, 1.5775, -0.1402], [0.1515, 1.155, 0.5864], [1.2536, 0.6369, -0.341], [-2.8641, -1.7026, 0.2196], [2.6265, 0.4376, 0.3075], [3.7018, -0.0234, -0.6757], [5.0173, -0.2989, 0.0167], [-1.349, -0.0162, -1.7704], [-3.6671, 0.3619, -1.9353], [-1.0542, 2.1751, -0.8686], [-3.8795, 2.4249, -0.8272], [-4.7428, 1.4441, 0.377], [0.4936, 2.1002, 1.0286], [0.0371, 0.4536, 1.423], [-0.7448, -1.4961, 0.1981], [-4.8538, -1.1054, -0.2752], [0.9495, -0.316, -0.7878], [1.3643, 1.343, -1.1743], [2.9441, 1.3772, 0.777], [2.5308, -0.2954, 1.1187], [3.8662, 0.749, -1.4347], [3.3792, -0.9469, -1.1688], [6.8176, -0.9066, -0.4205]], 'bonds': [[0, 8, 1], [0, 9, 1], [1, 12, 2], [2, 15, 1], [2, 31, 1], [3, 15, 2], [4, 6, 1], [4, 12, 1], [4, 23, 1], [5, 7, 1], [5, 12, 1], [5, 24, 1], [6, 7, 1], [6, 8, 1], [6, 16, 1], [7, 9, 1], [7, 17, 1], [8, 10, 1], [8, 18, 1], [9, 19, 1], [9, 20, 1], [10, 11, 1], [10, 21, 1], [10, 22, 1], [11, 13, 1], [11, 25, 1], [11, 26, 1], [13, 14, 1], [13, 27, 1], [13, 28, 1], [14, 15, 1], [14, 29, 1], [14, 30, 1]]}}
+
+
+def rgb(h):return H.rgb(h)
+IVORY=rgb('#D9CBA3');CORTEX=rgb('#AA8D62');CART=rgb('#729EA3');MARROW=rgb('#C54B44');VOID=rgb('#374552')
+PINK=rgb('#D76779');RED=rgb('#B63848');PURPLE=rgb('#745289');BLUE=rgb('#3B7BA4');TEAL=rgb('#408B83');GOLD=rgb('#D7AE58');CREAM=rgb('#E6D7B7');DARK=rgb('#303B46');WHITE=rgb('#E4E8D9')
+
+class S(_Sculpt):
+    def block(self,p,size,c):self.add(_transformed(box(size,bevel=min(size)*.13,steps=3),p),c)
+    def tube(self,pts,radii,c):
+        pts=np.array(pts,float);radii=np.broadcast_to(radii,(len(pts),))
+        v,ix=surface_tube(pts,1,sides=16)
+        for j,p in enumerate(pts):v[j*16:(j+1)*16,:3]=p+(v[j*16:(j+1)*16,:3]-p)*radii[j]
+        self.add((v,ix),c)
+
+def loop(s,c,rx,ry,r,c0,plane='xy',start=0,end=math.tau):H.loop(s,c,rx,ry,r,c0,plane,start,end)
+def plate(s,p,c=IVORY,t=3):s.fin(p,t,c)
+def ridge(s,pts,c=CORTEX,r=.65):s.rod(pts,r,c)
+def cap(s,p,sz,c=CART):s.ell(p,sz,c)
+
+def bone(s,f):
+    if f=='mandible':
+        pts=[(-24,22,0),(-24,-7,0),(-18,-20,7),(0,-25,11),(18,-20,7),(24,-7,0),(24,22,0)]
+        s.tube(pts,[3,4,4,5,4,4,3],IVORY)
+        for q in (-1,1):
+            s.ell((q*23,25,0),(5,3,4),CART);plate(s,[(q*24,3,0),(q*15,19,1),(q*17,-5,0)],IVORY,2)
+            for j in range(5):s.ell((q*(4+j*3.5),-19+j*.6,10-j*.7),(1.6,3,2),WHITE)
+        ridge(s,[(-16,-21,11),(0,-27,13),(16,-21,11)],CORTEX,1)
+    elif f=='hyoid':
+        s.tube([(-26,11,-5),(-17,0,0),(-10,-8,7),(0,-10,11),(10,-8,7),(17,0,0),(26,11,-5)],[1.5,2,3,4,3,2,1.5],IVORY)

```
