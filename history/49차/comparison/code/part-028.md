# Full comparison

[Index](README.md) · [Previous](part-027.md) · [Next](part-029.md)

```diff
+    _bird(s,(key,name,span,neck,bill,leg,base));hx=12;hy=leg+10+neck
+    dark=(.20,.28,.25);pale=(.82,.81,.65)
+    if f=='shoe':s.ell((hx+bill*.55,hy-1,0),(bill*.7,5,4));s.rod([(hx+bill,hy,0),(hx+bill+2,hy-3,0)],1.2)
+    if f in ('throat_sac','gular'):s.ell((hx-1,hy-7,0),(4,8,4),(.65,.40,.31))
+    if f=='upbill':s.rod([(hx+3,hy,0),(hx+10,hy+1,0),(hx+bill+4,hy+5,0)],.7,dark)
+    if f=='downbill':s.rod([(hx+3,hy,0),(hx+10,hy-2,0),(hx+bill+4,hy-8,0)],.85,dark)
+    if f in ('chisel','dagger','snipe'):s.ell((hx+bill*.5,hy,0),(bill*.7,.8,1.1),(.68,.49,.31))
+    if f=='peanut':s.ell((hx+4,hy+4,0),(6,3,3))
+    if f in ('ruff','whiskers'):
+        for z in (-1,1):
+            for i in range(7):s.rod([(hx-2,hy-2,z*3),(hx-7,hy-5+i,z*(7+i*.5))],.6,dark)
+    if f=='plume':s.rod([(hx-2,hy+3,0),(hx-5,hy+12,0),(hx-10,hy+14,0)],.8,dark)
+    if f in ('shield','moorhen'):s.ell((hx+2,hy+4,0),(2,3,2),pale)
+    if f=='collar':s.rod([(hx-3,hy-3,-4),(hx-4,hy-5,0),(hx-3,hy-3,4)],1,dark)
+    if f=='longtoes':
+        for z in (-1,1):
+            for j in range(4):s.rod([(3,1,z*3),(12+j*2,1,z*(3+(j-1.5)*3))],.45)
+    if f=='webbed':
+        for z in (-1,1):s.fin([(0,1,z*3),(8,1,z*7),(9,3,z*2)],.8,(.31,.58,.61))
+    if f in ('lyre','streamers','quetzal','bee_eater'):
+        for z in (-1,1):
+            end=-47 if f in ('quetzal','streamers') else -35
+            s.rod([(-10,leg+10,0),(end,leg+5,z*6),(end-5,leg+18,z*10)],1.5)
+            if f=='lyre':
+                for j in range(6):s.rod([(-12,leg+10,0),(-26-j*2,leg+10+j*3,z*(3+j))],.55)
+    if f in ('heart_face','round_face'):
+        s.ell((hx+2,hy,0),(2.5,6,6),pale)
+        if f=='heart_face':
+            for z in (-3,3):s.ell((hx+3,hy+2,z),(2,3.5,3),pale)
+            s.fin([(hx+3,hy-5,0),(hx+4,hy+1,-5),(hx+4,hy+1,5)],.5,pale)
+        s.eyes(hx+4,hy+1,3.5,1.1)
+
+def fish(s,r):
+    key,name,L,H,snout,tail,f=r;dark=(.27,.36,.34)
+    if f in ('garden_eel','ribbon_eel','frilled','lungfish','knife'):
+        pts=[(-L+i*L*.125,math.sin(i*.38)*8,0) for i in range(17)]
+        if f=='garden_eel':pts=[(math.sin(i*.18)*5,-L+i*L*.125,0) for i in range(17)]
+        s.rod(pts,H*.65);head=pts[-1];s.ell(head,(4,H,H));s.eyes(head[0]+2,head[1]+1,H*.8,.7)
+        if f!='garden_eel':
+            for i in range(16):s.fin([pts[i],pts[i+1],(pts[i+1][0],pts[i+1][1]-(H*2 if f=='knife' else -H*1.4),0)],.5)
+        if f=='lungfish':
+            for x in (-15,15):
+                for z in (-1,1):s.rod([(x,0,z*3),(x+5,-7,z*12)],.5)
+        if f=='ribbon_eel':
+            for z in (-2,2):s.fin([(head[0],head[1]+1,z),(head[0]+8,head[1]+6,z),(head[0]+4,head[1],z)],.4)
+        return
+    base={'whale_shark':'shark','gill_slits':'shark','thresher':'shark','goblin':'shark',
+          'ridged_shark':'shark','guitar':'ray','electric_ray':'ray','skate':'ray',
+          'gurnard':'fly','paddle':'saw','trumpet':'pipe','cornet':'pipe',
+          'razor':'angel','snipefish':'trigger','frogfish':'lure','stone':'lionfish'}.get(f,'tuna')
+    if f=='box':
+        s.add(box((L*1.5,H*1.6,H*1.4),2,5));s.eyes(L*.5,H*.4,H*.7)
+        for z in (-1,1):s.fin([(0,0,z*H*.7),(-8,-4,z*(H+6)),(-10,3,z*H*.7)],.5)
+        s.fin([(-L*.7,0,0),(-L-7,6,0),(-L-7,-6,0)],.7)
+        return
+    _fish(s,(key,name,L,H,snout,tail,base))
+    if f in ('whale_shark','ridged_shark'):
+        if f=='whale_shark':
+            for i in range(55):s.ell((-L*.7+(i%11)*L*.13,(i//11-2)*H*.25,H*.53),(.7,.7,.4),(.79,.81,.68))
+            s.ell((L*.8,0,0),(7,H*.65,H*.7))
+        else:
+            for y in (-H*.3,0,H*.3):s.rod([(-L*.6,y,H*.5),(L*.5,y,H*.5)],.7)
+    if f in ('gill_slits','frilled'):
+        for i in range(6):s.rod([(L*.4+i*2,H*.5,H*.3),(L*.4+i*2,-H*.4,H*.5)],.7,dark)
+    if f=='thresher':s.fin([(-L*.8,0,0),(-L-tail,H*3,0),(-L-tail*.4,1,0)],.8)
+    if f=='goblin':s.fin([(L*.7,H*.3,0),(L+snout,H*.6,0),(L*.7,0,0)],1);s.ell((L*.85,-H*.4,0),(9,2,3))
+    if f in ('electric_ray','skate','guitar'):
+        for z in (-1,1):
+            s.fin([(L*.4,2,z*4),(-5,8,z*L),(-L,1,z*L*.3)],1.3)
+    if f=='chimaera':s.rod([(-L*.8,0,0),(-L-tail*1.5,-4,0)],.75);s.cone((3,H,0),1.4,12)
+    if f=='bichir':
+        for i in range(11):s.fin([(-L*.7+i*4,H*.7,0),(-L*.7+i*4,H+7,0),(-L*.7+i*4+3,H*.7,0)],.6)
+    if f=='mudskipper':
+        for z in (-1,1):s.ell((L*.55,H,z*3),(2,3,2));s.rod([(L*.3,-3,z*4),(L*.3+4,-8,z*10)],1)
+    if f=='hatchet':s.fin([(L*.4,0,0),(0,-H*1.7,0),(-L*.5,-H,0)],1.8)
+    if f=='elephantnose':s.rod([(L*.8,-H*.4,0),(L+5,-H-4,0),(L+9,-H-3,0)],1.2)
+    if f in ('gar','arowana','arapaima'):
+        for i in range(25):s.ell((-L*.65+(i%9)*L*.14,(i//9-1)*H*.45,H*.52),(1.5,.6,.4),dark)
+        if f=='arowana':
+            for z in (-1,1):s.rod([(L+2,0,z),(L+8,3,z*2)],.4)
+        if f=='gar':s.ell((L+snout*.4,0,0),(snout,1.5,2))
+    if f in ('stone','frogfish','batfish'):
+        for i in range(22):s.ell((-L*.6+(i%6)*L*.22,(i//6)*3,H*.45),(2,2,1.5))
+        if f in ('frogfish','batfish'):
+            for z in (-1,1):s.rod([(L*.4,-H*.5,z*3),(L*.5,-H-4,z*8)],1.7)
+    if f=='paddle':s.ell((L+snout*.5,0,0),(snout*.7,1.3,5))
+
+def bug(s,r):
+    key,name,L,W,R,f=r
+    base={'orchid_mantis':'mantis','devil_mantis':'mantis','mole_cricket':'cricket',
+      'katydid':'hopper','lubber':'hopper','velvet_ant':'ant','treehopper':'cicada',
+      'lantern':'cicada','peanut':'cicada','lacewing':'dragonfly','antlion':'mandible',
+      'dobson':'dragonfly','mayfly':'damselfly','stonefly':'damselfly','caddis':'moth',
+      'mosquito':'wasp','horsefly':'bee','hoverfly':'bee','robber':'wasp',
+      'hawk_moth':'moth','atlas':'moth','luna':'moth','glasswing':'swallowtail','morpho':'swallowtail'}[f]
+    _bug(s,(key,name,L,W,R,base));dark=(.27,.35,.25)
+    if f in ('orchid_mantis','devil_mantis'):
+        for x in (-L*.3,L*.2):
+            for z in (-1,1):s.ell((x,2,z*R*.6),(5,5,1.5),angle=z*.5)
+        if f=='devil_mantis':s.cone((L*.6,4,0),2,9)
+    if f=='mole_cricket':
+        for z in (-1,1):
+            s.ell((L*.4,-1,z*9),(5,2,5))
+            for j in range(4):s.rod([(L*.4+j,-1,z*10),(L*.4+j+3,-2,z*14)],.6)
+    if f=='katydid':
+        for z in (-1,1):_membrane(s,(-L*.4,3,z*2),[(L*.1,12,z*8),(-L*.6,13,z*12),(-L*.8,2,z*4)])
+    if f=='treehopper':s.fin([(-L*.4,4,0),(0,16,0),(L*.7,10,0),(L*.4,4,0)],2)
+    if f=='peanut':s.ell((L*.85,4,0),(10,4,4));s.ell((L+5,4,0),(3,3,3))
+    if f=='lantern':s.rod([(L*.6,2,0),(L*.9,5,0)],2)
+    if f in ('mayfly','stonefly','mosquito'):
+        for z in (-1,1):s.rod([(-L*.5,0,0),(-L*1.3,1,z*8)],.35)
+    if f=='mosquito':s.rod([(L*.6,1,0),(L+12,-2,0)],.35)
+    if f=='dobson':
+        for z in (-1,1):s.rod([(L*.6,1,z*2),(L+8,1,z*8),(L+14,1,z*3)],.7)
+    if f in ('atlas','luna','hawk_moth'):
+        for z in (-1,1):
+            if f=='luna':s.rod([(-8,10,z*W*.7),(-30,8,z*W*.7),(-40,13,z*W*.6)],1.2)
+            if f=='atlas':s.ell((7,W*.75,z*W*.8),(5,4,1),(.63,.50,.32))
+            if f=='hawk_moth':s.ell((0,0,0),(L*.4,6,5))
+    if f=='lacewing':
+        for z in (-1,1):
+            for i in range(6):s.rod([(-9+i*3,3,z*3),(-6+i*2,W*.65,z*W*.8)],.25,dark)
+    if f=='velvet_ant':
+        s.ell((-L*.3,0,0),(8,6,5))
+        for i in range(38):
+            a=i*2.399;s.rod([(-L*.3+math.cos(a)*6,math.sin(a)*5,3),(-L*.3+math.cos(a)*7,math.sin(a)*7,4)],.3)
+
+def reptile(s,r):
+    key,name,L,H,snout,f=r
+    if f in ('glass','slowworm','caecilian','gaboon','horned_viper','vine','hognose'):
+        base='python';_reptile(s,(key,name,L,H,snout,base))
+        hx=L*.55;hy=26
+        if f=='gaboon':s.fin([(hx-4,hy,0),(hx+8,hy+2,-7),(hx+8,hy+2,7)],1.5)
+        if f=='horned_viper':
+            for z in (-3,3):s.cone((hx+2,hy+2,z),.8,4)
+        if f=='hognose':s.cone((hx+snout,hy,0),1.6,5,angle=-.7)
+        if f=='caecilian':
+            for i in range(18):s.ell((-L*.5+i*L*.06,1,0),(.5,H*1.1,H*1.1))
+        if f in ('glass','slowworm'):s.ell((hx+2,hy,0),(5,2,2))
+        return
+    turtle=f in ('matamata','leatherback','pig_nose','spiny_softshell')
+    base='turtle' if turtle else ('frog' if f=='pipa' else 'gecko')
+    _reptile(s,(key,name,L,H,snout,base))
+    if f in ('beard','thorny','gila','tuatara'):
+        for i in range(25):
+            x=-L*.6+(i%9)*L*.15;z=(i//9-1)*4
+            if f=='gila':s.ell((x,H+8,z),(1.6,1.6,1.6))
+            else:s.cone((x,H+7,z),1,5 if f=='thorny' else 2)
+        if f=='beard':
+            for z in (-1,1):s.fin([(L*.7,9,z*2),(L*.4,3,z*6),(L*.9,7,z*4)],.6)
+    if f in ('basilisk','sailfin'):
+        for i in range(14):s.fin([(-L*.8+i*3,9,0),(-L*.8+i*3,20-(i%4),0),(-L*.8+i*3+3,9,0)],.6)
+        if f=='basilisk':s.fin([(L*.6,12,0),(L*.6,23,0),(L*.9,13,0)],.8)
+    if f=='draco':
+        for z in (-1,1):_membrane(s,(L*.4,8,z*4),[(-L*.2,17,z*23),(-L*.7,5,z*19),(-L*.4,3,z*4)])
+    if turtle:
+        if f=='leatherback':
+            for z in range(-8,9,3):s.rod([(-L*.6,11,z),(0,17,z),(L*.6,11,z)],.7)
+        if f=='matamata':
+            s.fin([(L*.6,9,0),(L+5,9,-9),(L+5,9,9)],2)
+            for i in range(8):s.cone((-L*.6+i*L*.18,13,0),2,5)
+        if f=='pig_nose':s.ell((L*.8+snout,10,0),(3,2,3))
+        if f=='spiny_softshell':
+            for i in range(11):s.cone((L*.4,11,(i-5)*2),.7,3)
+    if f=='pipa':
+        s.add(_transformed(box((L,3,17),1,3),(0,8,0)))
+        for i in range(24):s.ell((-L*.4+(i%6)*3,10,(i//6-1.5)*3),(.8,.5,.8),(.41,.45,.31))
+
+def marine(s,r):
+    key,name,L,H,f=r;dark=(.33,.42,.35)
+    if f in ('basket','feather'):
+        s.ell((0,0,0),(6,6,3));arms=5 if f=='basket' else 10
+        for i in range(arms):
+            a=i*math.tau/arms;mid=np.array([math.cos(a),math.sin(a),0])*L*.55
+            end=np.array([math.cos(a+.22),math.sin(a+.22),0])*L
+            s.rod([(0,0,0),mid,end],1)
+            for j in range(1,7):
+                p=mid*j/6
+                for sign in (-1,1):
+                    q=p+np.array([-math.sin(a)*sign,math.cos(a)*sign,.1])*(5 if f=='feather' else 8)
+                    s.rod([p,q],.45)
+                    if f=='basket':s.rod([q,q+np.array([math.cos(a)*3,math.sin(a)*3,sign*3])],.3)
+        return
+    if f in ('pen','pansy'):
+        if f=='pen':
+            s.rod([(0,-H,0),(0,H,0)],2)
+            for i in range(17):
+                y=-H*.3+i*H*.07
+                for z in (-1,1):s.rod([(0,y,0),(z*L*(1-abs(y)/H),y+5,0)],1.3)
+        else:
+            s.ell((0,0,0),(L,L*.8,2))
+            for i in range(35):
+                a=i*2.399;rr=L*math.sqrt((i+.5)/35);s.cone((rr*math.cos(a),rr*.8*math.sin(a),2),1,4,angle=.25)
+        return
+    if f in ('colony','squirt','salp','pyrosome','comb','girdle','manowar'):
+        if f=='girdle':
+            pts=[(i*3-30,math.sin(i*.45)*8,math.cos(i*.45)*4) for i in range(21)]
+            for i in range(20):s.fin([pts[i],pts[i+1],(pts[i+1][0],pts[i+1][1]+8,pts[i+1][2]),(pts[i][0],pts[i][1]+8,pts[i][2])],1)
+        elif f=='colony':
+            for i in range(14):s.ell((math.cos(i*2.4)*L*.7,math.sin(i*2.4)*H,0),(8,6,5))
+        elif f=='squirt':
+            s.ell((0,0,0),(L,H,L*.6));s.add(_transformed(lathe([(5,0),(5,9),(3,9),(3,0)],20),(0,H*.8,0)))
+            s.add(_transformed(lathe([(4,0),(4,8),(2.5,8),(2.5,0)],20),(L*.7,4,0),angle=-.7))
+            for i in range(20):s.cone((math.cos(i*2.4)*L*.8,math.sin(i*2.4)*H*.7,6),1.3,3)
+        elif f in ('salp','pyrosome'):
+            s.add(lathe([(0,-H),(L*.6,-H),(L,H*.7),(L*.8,H),(L*.6,H),(L*.7,-H*.7),(0,-H*.7)],32))
+            for i in range(10):
+                pts=[(L*.95*math.cos(a),-H*.7+i*H*.16,L*.95*math.sin(a)) for a in np.linspace(0,math.tau,33)]
+                s.rod(pts,.65)
+        elif f=='comb':
+            s.ell((0,0,0),(L,H,L*.7))
+            for j in range(8):
+                a=j*math.tau/8
+                pts=[(L*math.sin(t)*math.cos(a),H*math.cos(t),L*.7*math.sin(t)*math.sin(a)) for t in np.linspace(.12,math.pi-.12,25)]
+                s.rod(pts,.8,(.73,.78,.65))
+        else:
+            s.ell((0,8,0),(L,7,7));s.fin([(-L*.8,10,0),(0,25,0),(L*.7,11,0)],1.5)
+            for i in range(17):s.rod([(-L*.7+i*L*.08,4,0),(-L*.7+i*L*.08-3,-16,math.sin(i)*3),(-L*.7+i*L*.08+3,-36-i%5,0)],.45)
+        return
+    if f in ('angel','butterfly','dragon','dancer','hare'):
+        s.ell((0,0,0),(L*.7,H*.7,5))
+        if f in ('angel','butterfly'):
+            s.ell((0,7,0),(5,7,4))
+            for z in (-1,1):_membrane(s,(0,2,z*3),[(L,15,z*9),(L*.6,-6,z*8),(-4,-4,z*3)])
+            if f=='butterfly':s.cone((0,-H,0),8,H*1.6)
+        elif f=='dragon':
+            for x in (-L*.5,0,L*.45):
+                for sign in (-1,1):
+                    for j in range(7):s.rod([(x,0,sign*3),(x-4,sign*(8+j*1.2),5+j*.4)],.7)
+        elif f=='dancer':
+            for i in range(35):
+                a=i*math.tau/35;s.ell((L*.8*math.cos(a),H*.9*math.sin(a),math.sin(a*6)*2),(4,3,1.5))
+        else:
+            for z in (-3,3):s.rod([(L*.6,5,z),(L*.8,13,z)],1.2)
+            for sign in (-1,1):s.ell((0,5,sign*4),(L*.6,7,2))
+        return
+    if f in ('chiton','limpet','razor_clam','shipworm','barnacle','acorn'):
+        if f=='chiton':
+            s.ell((0,0,0),(L,5,10))
+            for i in range(8):s.ell((-L*.75+i*L*.21,4,0),(L*.12,4,9),dark)
+        elif f=='limpet':s.add(lathe([(0,0),(L,0),(L*.9,4),(L*.4,H*.8),(0,H)],32))
+        elif f=='razor_clam':
+            for z in (-2,2):s.add(_transformed(box((L,H*2,3),1.4,4),(0,0,z)))
+            s.rod([(0,-H,0),(0,-H-13,0)],2)
+        elif f=='shipworm':
+            pts=[(math.sin(i*.4)*9,i*3-30,math.cos(i*.4)*4) for i in range(21)];s.rod(pts,3)
+            for z in (-2,2):s.ell((pts[-1][0],pts[-1][1],z),(4,4,2))
+        elif f=='barnacle':
+            for i in range(5):
+                x=(i-2)*6;s.rod([(x,0,0),(x-2,H*.6,0)],2)
+                s.ell((x-2,H*.75,0),(5,8,3));s.rod([(x-5,H*.8,3),(x,H*.6,3)],.6,dark)
+        else:
+            for i in range(7):
+                x=math.cos(i*2.4)*10;z=math.sin(i*2.4)*10
+                s.add(_transformed(lathe([(0,0),(6,0),(5,H*.7),(2,H),(1,H*.7),(0,3)],6,False),(x,0,z)))
+        return
+    if f in ('mantis_shrimp','isopod'):
+        for i in range(11):
+            x=-L+i*L*.2;s.ell((x,0,0),(4,H*(.7+.3*math.sin(i*.3)),H*.75))
+            for z in (-1,1):s.rod([(x,-2,z*3),(x-2,-7,z*10)],.7)
+        for z in (-1,1):
+            s.rod([(L*.8,2,z*3),(L+4,7,z*5)],.8);s.ell((L+4,7,z*5),(2,2,2))
+            if f=='mantis_shrimp':s.rod([(L*.6,-3,z*4),(L+6,4,z*10),(L+2,-2,z*10)],2)
+
+def fungus(s,r):
+    key,name,R,H,f=r;dark=(.38,.32,.24);pale=(.82,.78,.63)
+    if f=='cordyceps':
+        for i in range(11):s.ell(((i-5)*3,0,0),(2.5,4,3),dark)
+        for i in range(7):
+            x=(i-3)*4;s.rod([(x,2,0),(x+math.sin(i)*3,H,0)],1.3);s.ell((x+math.sin(i)*3,H,0),(2,5,2))
+        return
+    if f=='split_gill':
+        for i in range(5):
+            x=(i%2)*8;y=i*5;s.ell((x,y,0),(R,2,R*.6))
+            for j in range(16):
+                a=j*math.pi/15;s.rod([(x,y-2,0),(x+R*math.cos(a),y-2,R*.6*math.sin(a))],.5,pale)
+        return
+    if f in ('cauliflower','lattice','octopus','candles','fingers'):
+        if f=='cauliflower':
+            for i in range(45):
+                a=i*2.399;rr=R*math.sqrt((i+.5)/45)
+                s.ell((rr*math.cos(a),H*.4+math.sin(i*1.7)*5,rr*math.sin(a)),(6,1,4),angle=i*.6)
+        elif f=='lattice':
+            for j in range(7):
+                y=-H*.4+j*H*.14;rad=R*math.sqrt(max(.1,1-(y/(H*.6))**2))
+                pts=[(rad*math.cos(a),y,rad*math.sin(a)) for a in np.linspace(0,math.tau,25)];s.rod(pts,1.2)
+            for i in range(10):
+                a=i*math.tau/10;s.rod([(R*math.sin(t)*math.cos(a),H*.6*math.cos(t),R*math.sin(t)*math.sin(a)) for t in np.linspace(.1,math.pi-.1,25)],1.1)
+        elif f=='octopus':
+            s.ell((0,0,0),(7,4,7),pale)
+            for i in range(6):
+                a=i*math.tau/6;s.rod([(0,2,0),(math.cos(a)*R*.6,H,math.sin(a)*R*.6),(math.cos(a)*R,H*.7,math.sin(a)*R)],2)
+        else:
+            for i in range(7):
+                x=(i-3)*4;z=math.sin(i*2)*6
+                s.rod([(x,0,z),(x+math.sin(i)*3,H*(.6+.4*(i%3)/2),z)],2 if f=='fingers' else 1)
+                if f=='candles':
+                    for sign in (-1,1):s.rod([(x,H*.7,z),(x+sign*4,H,z)],.8,pale)
+        return
+    if f in ('beefsteak','saddle','chicken','conk','birch'):
+        s.rod([(0,0,0),(0,H*.5,0)],4)
+        shelves=5 if f=='chicken' else 1
+        for i in range(shelves):
+            x=7*(i%2);y=H*.5+i*4
+            s.ell((x,y,0),(R,3 if f!='conk' else 7,R*.65))
+            if f=='saddle':
+                for j in range(30):
+                    a=j*2.399;rr=R*math.sqrt((j+.5)/30);s.ell((x+rr*math.cos(a),y+3,rr*.65*math.sin(a)),(1.5,.6,1),dark)
+            if f=='beefsteak':
+                for j in range(8):s.rod([(-R*.6+j*R*.17,y+2,-R*.4),(-R*.6+j*R*.17,y+3,R*.4)],.45)
+        return
+    if f in ('trumpet','flared_trumpet'):
+        s.add(lathe([(0,0),(3,0),(R*.25,H*.4),(R,H),(R*.85,H),(R*.1,H*.35),(0,2)],32))
+        return
+    thick=f in ('porcini','bolete','scaber');stem=5 if thick else 2.5
+    s.rod([(0,0,0),(2,H*.45,0),(0,H,0)],stem)
+    profile=[(0,H-1),(R,H),(R*.8,H+6),(R*.3,H+10),(0,H+11)]
+    if f=='ink':profile=[(0,H*.6),(R,H*.6),(R*.7,H+8),(0,H+12)]
+    if f=='egg':profile=[(0,H*.6),(R*.8,H*.7),(R,H),(R*.6,H+11),(0,H+14)]
+    s.add(lathe(profile,32))
+    if f in ('egg','volva'):s.add(lathe([(0,0),(7,0),(8,5),(6,8),(5,3),(0,2)],24))
+    if f in ('volva','parasol','ink'):s.add(_transformed(lathe([(2,0),(8,0),(7,2),(2,3)],24),(0,H*.65,0)))
+    if f in ('parasol','scaber'):
+        for i in range(32):
+            a=i*2.399
+            if f=='scaber':s.ell((stem*math.cos(a),i*H/32,stem*math.sin(a)),(.7,1,.7),dark)
+            else:
+                rr=R*math.sqrt((i+.5)/32);s.ell((rr*math.cos(a),H+9*(1-rr/R),rr*math.sin(a)),(1.3,.7,1.3),dark)
+    if f in ('hedgehog','jelly_tooth'):
+        for i in range(45):
+            a=i*2.399;rr=R*.9*math.sqrt((i+.5)/45);x=rr*math.cos(a);z=rr*math.sin(a)
+            s.rod([(x,H,z),(x,H-5-(i%4),z)],.5,pale)
+    if f=='milkcap':
+        for j in range(5):
+            rr=R*(.2+j*.17);s.rod([(rr*math.cos(a),H+5,rr*math.sin(a)) for a in np.linspace(0,math.tau,35)],.55,dark)
+    if f in ('bolete','porcini','scaber'):
+        for i in range(24):
+            a=i*2.399;rr=R*.8*math.sqrt((i+.5)/24);s.ell((rr*math.cos(a),H-.3,rr*math.sin(a)),(.65,.4,.65),dark)
+
+def mineral(s,r):
+    key,name,n,H,N,f=r
+    palette={'azurite':(.30,.49,.65),'cuprite':(.62,.38,.32),'chrysocolla':(.36,.65,.61),
+      'goethite':(.51,.43,.30),'rutile':(.60,.37,.27),'galena':(.48,.54,.56),
+      'wulfenite':(.75,.59,.32),'vanadinite':(.68,.42,.29),'dioptase':(.30,.60,.49),
+      'rhodochrosite':(.71,.52,.49),'sphalerite':(.58,.46,.29)}
+    tint=palette.get(key,s.color)
+    for i in range(N):
+        a=i*2.399;rr=math.sqrt(i)*4;x=rr*math.cos(a);z=rr*math.sin(a);h=H*(.6+.4*(i%5)/4)
+        if f in ('crust','bubbles','massive','stalactite'):
+            if f=='stalactite':s.ell((x,h*.5,z),(3,h*.6,3),tint)
+            else:s.ell((x,math.sin(i)*3,z),(6,5 if f!='crust' else 2,6),tint)
+        elif f in ('plates','tablets','hexflakes','squareplates','barite'):
+            sides=6 if f=='hexflakes' else 4
+            thickness=1.3 if f in ('hexflakes','squareplates') else 3
+            mesh=lathe([(0,0),(6,0),(6,thickness),(0,thickness)],sides,False)
+            s.add(_transformed(mesh,(x,i*1.7,z),(1,1,1.6 if f in ('tablets','barite') else 1),angle=i*.4),tint,.35,.38)
+        elif f=='galena':s.add(_transformed(box((h*.65,h*.65,h*.65),.2,2),(x,h*.3,z),angle=i*.18),tint,.7,.3)
+        elif f=='tetra':
+            p=np.array([[0,h,0],[-7,0,-5],[7,0,-5],[0,0,8]],float)
+            v=[];ix=[]
+            for face in ((0,1,2),(0,2,3),(0,3,1),(1,3,2)):
+                q=p[list(face)];normal=np.cross(q[1]-q[0],q[2]-q[0]);normal/=np.linalg.norm(normal)
+                start=len(v);v.extend([(*list(t),*list(normal)) for t in q]);ix.extend((start,start+1,start+2))
+            s.add(_transformed((np.asarray(v,'f4'),np.asarray(ix,'u4')),(x,0,z)),tint,.4,.35)
+        elif f=='bladed_ball':
+            for j in range(7):s.ell((x,h*.3,z),(7,1,4),tint,angle=j*.45)
+        elif f=='sprigs':
+            for j in range(4):s.rod([(x,0,z),(x+math.cos(j)*5,h,z+math.sin(j)*5)],.8,tint)
+        else:
+            radius=2 if f=='rutile' else 5
+            profile=[(0,0),(radius,1),(radius,h*.8),(0,h)]
+            if f in ('cuprite','bipyramid','scheelite','wedge'):profile=[(0,0),(radius*1.4,h*.5),(0,h)]
+            if f in ('barrels','apatite'):profile=[(0,0),(radius,1),(radius,h),(0,h)]
+            mesh=lathe(profile,n,False)
+            if f=='rhombo':
+                v,ix=mesh;v[:,0]+=v[:,1]*.4;v[:,3]-=v[:,4]*.4;v[:,3:]/=np.linalg.norm(v[:,3:],axis=1)[:,None]
+            s.add(_transformed(mesh,(x,0,z),angle=(i%3-1)*.2),tint,.45,.35)
+            if f=='twins':s.add(_transformed(mesh,(x+4,0,z),angle=.7),tint,.45,.35)
+
+def geometry(spec,color):
+    family,row=RECIPES[spec.key];s=_Sculpt(color)
+    {'mammal':mammal,'bird':bird,'fish':fish,'bug':bug,'reptile':reptile,
+     'marine':marine,'fungus':fungus,'mineral':mineral}[family](s,row)
+    if not s.parts:raise ValueError('Missing anatomy: '+spec.key)
+    xyz=np.concatenate([p[0][0][:,:3] for p in s.parts]);lo=xyz.min(0);hi=xyz.max(0)
+    center=(lo+hi)*.5;factor=62/max(hi-lo)
+    for (v,ix),t,m,r in s.parts:v[:,:3]=(v[:,:3]-center)*factor
+    return s.parts
--- before/src/decade_nature_b03_46.py
+++ after/src/decade_nature_b03_46.py
@@ -0,0 +1,549 @@
+"""124 structural studies across geology, astronomy and microscopy.
+
+Finite, volumetric interpretive sculptures. Spatial scales and colours are
+deliberately compressed; these are not maps, medical models or measurements.
+"""
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from calendar_renderer import box,lathe,_transformed
+from decade_nature46 import _Sculpt
+
+LANDFORMS=[
+ ('land_mesa','메사','mesa'),('land_butte','뷰트','butte'),
+ ('land_inselberg','도상구릉','inselberg'),('land_tor','토르 암괴','tor'),
+ ('land_hoodoo','후두 침식기둥','hoodoo'),('land_natural_arch','자연암문','arch'),
+ ('land_balanced_rock','균형바위','balanced'),('land_canyon','협곡','canyon'),
+ ('land_badlands','악지','badlands'),('land_karst_tower','탑카르스트','karst'),
+ ('land_sinkhole','싱크홀','sinkhole'),('land_cuesta','케스타','cuesta'),
+ ('land_alluvial_fan','선상지','fan'),('land_river_delta','삼각주','delta'),
+ ('land_meander','감입곡류','meander'),('land_oxbow','우각호','oxbow'),
+ ('land_braided_river','망상하천','braid'),('land_waterfall','폭포','waterfall'),
+ ('land_rapids','급류 여울','rapids'),('land_point_bar','포인트바','pointbar'),
+ ('land_drumlin','드럼린','drumlin'),('land_esker','에스커','esker'),
+ ('land_moraine','빙퇴석 제방','moraine'),('land_cirque','권곡','cirque'),
+ ('land_arete','빙하 칼날능선','arete'),('land_hanging_valley','현곡','hanging'),
+ ('land_fjord','피오르','fjord'),('land_tombolo','육계사주','tombolo'),
+ ('land_spit','사취','spit'),('land_lagoon','석호','lagoon'),
+ ('land_barrier_island','장벽섬','barrier'),
+]
+VOLCANIC=[
+ ('geo_shield_volcano','순상화산','shield'),('geo_stratovolcano','성층화산','strato'),
+ ('geo_cinder_cone','분석구','cinder'),('geo_maar','마르 분화구','maar'),
+ ('geo_tuff_ring','응회환','tuff'),('geo_caldera','칼데라','caldera'),
+ ('geo_lava_dome','용암돔','dome'),('geo_spatter_cone','스패터콘','spatter'),
+ ('geo_fissure_eruption','열극 분화','fissure'),('geo_lava_fountain','용암분수','fountain'),
+ ('geo_lava_lake','용암호','lake'),('geo_lava_tube','용암동굴','tube'),
+ ('geo_lava_skylight','용암동굴 천창','skylight'),('geo_pahoehoe','새끼줄 용암','rope'),
+ ('geo_aa_lava','아아 용암','aa'),('geo_pillow_lava','베개 용암','pillow'),
+ ('geo_columnar_joint','주상절리','columns'),('geo_volcanic_neck','화산암경','neck'),
+ ('geo_dike','암맥','dike'),('geo_sill','암상','sill'),
+ ('geo_laccolith','병반','laccolith'),('geo_batholith','저반','batholith'),
+ ('geo_volcanic_bomb','화산탄','bomb'),('geo_lapilli_bed','화산력 퇴적층','lapilli'),
+ ('geo_ignimbrite','용결응회암층','ignimbrite'),('geo_volcanic_breccia','화산각력암','breccia'),
+ ('geo_fumarole','분기공','fumarole'),('geo_geyser','간헐천','geyser'),
+ ('geo_hot_spring','온천 분지','spring'),('geo_mud_pot','진흙탕 열수공','mud'),
+ ('geo_hydrothermal_terrace','열수 계단지형','terrace'),
+]
+ASTRONOMY=[
+ ('astro_spiral_galaxy','나선은하','spiral'),('astro_barred_galaxy','막대나선은하','barred'),
+ ('astro_elliptical_galaxy','타원은하','elliptical'),('astro_lenticular_galaxy','렌즈은하','lenticular'),
+ ('astro_irregular_galaxy','불규칙은하','irregular'),('astro_ring_galaxy','고리은하','ringgalaxy'),
+ ('astro_interacting_galaxies','상호작용 은하','interacting'),
+ ('astro_globular_cluster','구상성단','globular'),('astro_open_cluster','산개성단','open'),
+ ('astro_binary_star','쌍성','binary'),('astro_contact_binary','접촉쌍성','contact'),
+ ('astro_protoplanetary_disk','원시행성 원반','protoplanetary'),
+ ('astro_black_hole_disk','블랙홀 강착원반','blackhole'),
+ ('astro_crab_nebula','게성운','crab'),('astro_butterfly_nebula','나비성운','butterfly'),
+ ('astro_ring_nebula','고리성운','ringnebula'),('astro_horsehead_nebula','말머리성운','horsehead'),
+ ('astro_creation_pillars','창조의 기둥','pillars'),('astro_orion_nebula','오리온성운','orion'),
+ ('astro_comet','혜성','comet'),('astro_asteroid','소행성','asteroid'),
+ ('astro_saturn','토성','saturn'),('astro_lunar_crater','달 충돌구','impact'),
+ ('astro_solar_prominence','태양 홍염','prominence'),('astro_sunspot','태양 흑점','sunspot'),
+ ('astro_solar_corona','태양 코로나','corona'),('astro_cosmic_web','우주 거대 필라멘트','web'),
+ ('astro_einstein_ring','아인슈타인 고리','einstein_ring'),
+ ('astro_einstein_cross','아인슈타인 십자가','einstein_cross'),
+ ('astro_stellar_bow_shock','항성 활꼴충격파','bowshock'),
+ ('astro_supernova_1987a','초신성 1987A의 삼중고리','sn1987a'),
+]
+MICROSCOPY=[
+ ('micro_amoeba','아메바','amoeba'),('micro_paramecium','짚신벌레','paramecium'),
+ ('micro_stentor','나팔벌레','stentor'),('micro_vorticella','종벌레','vorticella'),
+ ('micro_didinium','디디니움','didinium'),('micro_euplotes','유플로테스','euplotes'),
+ ('micro_lacrymaria','라크리마리아','lacrymaria'),('micro_suctorian','흡관충','suctorian'),
+ ('micro_actinophrys','태양충','actinophrys'),('micro_radiolarian','방산충','radiolarian'),
+ ('micro_foraminifer','유공충','foraminifer'),('micro_choanoflagellate','깃편모충','choano'),
+ ('micro_giardia','람블편모충','giardia'),('micro_trichomonas','질편모충','trichomonas'),
+ ('micro_trypanosoma','트리파노소마','trypanosoma'),('micro_leishmania','리슈마니아','leishmania'),
+ ('micro_bacteriophage','박테리오파지','phage'),('micro_tobacco_mosaic','담배모자이크바이러스','tmv'),
+ ('micro_adenovirus','아데노바이러스','adeno'),('micro_coronavirus','코로나바이러스','corona'),
+ ('micro_ebola','에볼라바이러스','ebola'),('micro_rabies','광견병바이러스','rabies'),
+ ('micro_poxvirus','폭스바이러스','pox'),('micro_spirillum','나선균','spirillum'),
+ ('micro_micrococcus','마이크로코쿠스','tetrad'),('micro_streptococcus','연쇄구균','strepto'),
+ ('micro_staphylococcus','포도상구균','staph'),('micro_bacillus','바실루스','bacillus'),
+ ('micro_vibrio','비브리오균','vibrio'),('micro_caulobacter','카울로박터','caulo'),
+ ('micro_myxococcus','믹소코쿠스 자실체','myxo'),
+]
+TABLES=((LANDFORMS,'landforms'),(VOLCANIC,'volcanic'),(ASTRONOMY,'astronomy'),(MICROSCOPY,'microscopy'))
+RECIPES={r[0]:(family,r) for table,family in TABLES for r in table}
+PALETTE={'landforms':'#B7AA88','volcanic':'#9C9485','astronomy':'#92B9BE','microscopy':'#B4BD91'}
+SUBJECTS={k:ObjectSpec(k,r[1],'특집','decade_nature_b03_'+k,PALETTE[f],1,1,28,35,
+    '실제 '+r[1]+'의 구조를 축약한 입체 조형') for k,(f,r) in RECIPES.items()}
+
+WATER=(.39,.63,.65);ROCK=(.48,.45,.37);LAVA=(.76,.40,.23);LIGHT=(.82,.78,.58)
+def ring(s,center,rx,ry,r=.7,plane='xy',tint=None):
+    pts=[]
+    for a in np.linspace(0,math.tau,49):
+        p=(rx*math.cos(a),ry*math.sin(a),0) if plane=='xy' else (rx*math.cos(a),0,ry*math.sin(a))
+        pts.append(tuple(np.asarray(center)+p))
+    s.rod(pts,r,tint)
+
+def terrain(s,fn,extent=28,depth=4,tint=None):
+    """Closed height field with area-weighted nonzero vertex normals."""
+    n=32;vs=[];ix=[]
+    for j in range(n+1):
+        z=(j/n*2-1)*extent
+        for i in range(n+1):
+            x=(i/n*2-1)*extent;vs.append((x,float(fn(x,z)),z))
+    for j in range(n):
+        for i in range(n):
+            a=j*(n+1)+i;ix.extend((a,a+n+1,a+1,a+1,a+n+1,a+n+2))
+    boundary=list(range(n+1))+[j*(n+1)+n for j in range(1,n+1)]+[n*(n+1)+i for i in range(n-1,-1,-1)]+[j*(n+1) for j in range(n-1,0,-1)]
+    bottom=min(p[1] for p in vs)-depth;center=len(vs);vs.append((0,bottom,0))
+    for b in range(len(boundary)):
+        a=boundary[b];c=boundary[(b+1)%len(boundary)];ia=len(vs);vs.extend(((vs[a][0],bottom,vs[a][2]),(vs[c][0],bottom,vs[c][2])))
+        ix.extend((a,c,ia,ia,c,ia+1,center,ia+1,ia))
+    p=np.asarray(vs,float);idx=np.asarray(ix,'u4').reshape(-1,3)
+    normals=np.zeros_like(p);face=np.cross(p[idx[:,1]]-p[idx[:,0]],p[idx[:,2]]-p[idx[:,0]])
+    for j in range(3):np.add.at(normals,idx[:,j],face)
+    lengths=np.linalg.norm(normals,axis=1);normals[lengths<1e-8]=(0,-1,0)
+    normals/=np.linalg.norm(normals,axis=1)[:,None]
+    s.add((np.concatenate((p,normals),axis=1).astype('f4'),idx.reshape(-1)),tint)
+
+def channel(s,pts,width=2,tint=WATER):
+    s.rod(pts,width,tint)
+
+def landform(s,r):
+    f=r[2]
+    if f in ('mesa','butte','inselberg','badlands','karst','sinkhole','cuesta','canyon','cirque','arete','hanging','fjord'):
+        def height(x,z):
+            q=math.hypot(x,z)
+            if f=='mesa':return 2+20/(1+math.exp(min(50,(max(abs(x)*.8,abs(z))-16)*1.3)))
+            if f=='butte':return 2+28/(1+math.exp(min(50,(q-9)*1.5)))
+            if f=='inselberg':return 3+25*math.exp(-((x/11)**2+(z/15)**2))
+            if f=='badlands':return 4+16*(abs(math.sin(x*.19)*math.cos(z*.17))**.7)*(1-.35*abs(z)/28)
+            if f=='karst':return 2+sum(27*math.exp(-(((x-a)/4)**6+((z-b)/5)**6)) for a,b in ((-15,-8),(0,7),(14,-3),(-8,17)))
+            if f=='sinkhole':return 19-17*math.exp(-(q/12)**6)
+            if f=='cuesta':return 3+max(0,22*(1-(x+25)/48))*(1/(1+math.exp(min(50,-(x+17)*2))))
+            if f=='canyon':return 23-21*math.exp(-((x-5*math.sin(z*.1))/5)**6)
+            if f=='cirque':return 3+24*math.exp(-((q-16)/5)**2)*(1/(1+math.exp(-z*.4)))
+            if f=='arete':return 3+26*math.exp(-(x/3.5)**2)*(1-.3*(abs(z)/28))
+            if f=='hanging':return 4+20/(1+math.exp(min(50,-x))) - 9*math.exp(-((z-4)/5)**2)*(1/(1+math.exp(min(50,-x))))
+            return 3+25*(1-math.exp(-(x/8)**4))*(1-.2*abs(z)/28)
+        terrain(s,height)
+        if f in ('canyon','fjord'):channel(s,[(5*math.sin(z*.1) if f=='canyon' else 0,3,z) for z in range(-27,28)],2.3 if f=='canyon' else 5)
+        if f=='hanging':channel(s,[(24,15,4),(6,15,4),(0,15,4),(-1,4,4),(-15,4,4)],1.1)
+        return
+    if f in ('tor','hoodoo','balanced','arch'):
+        terrain(s,lambda x,z:1+.5*math.sin(x*.2)*math.cos(z*.2))
+        if f=='tor':
+            for j in range(5):
+                for i in range(2 if j<3 else 1):s.add(_transformed(box((14-j,5,10),1.3,4),((i-.5)*11,5+j*5,0),angle=j*.15))
+        if f=='hoodoo':
+            for x,h in ((-14,20),(0,30),(14,24)):
+                s.cone((x,2,0),5,h);s.ell((x,h+2,0),(8,2.5,5),ROCK)
+        if f=='balanced':s.rod([(0,2,0),(0,20,0)],3);s.ell((2,25,0),(15,8,8),ROCK)
+        if f=='arch':
+            pts=[(20*math.cos(t),3+27*math.sin(t),0) for t in np.linspace(0,math.pi,30)]
+            s.rod(pts,5,ROCK)
+        return
+    terrain(s,lambda x,z:1+(.1*z if f in ('fan','delta') else 0))
+    if f in ('fan','delta'):
+        if f=='fan':
+            for i in range(17):
+                a=-1+i/8;pts=[(math.sin(a)*j,4-j*.06,20-j*math.cos(a)) for j in range(1,40)]
+                s.rod(pts,1.2,(.70,.62,.43))
+        else:
+            channel(s,[(0,3,28),(0,3,8)],2)
+            for i in range(7):channel(s,[(0,3,8),((i-3)*3,3,-4),((i-3)*8,3,-26)],1.2)
+        return
+    if f in ('meander','pointbar','oxbow','braid','rapids','waterfall'):
+        if f=='braid':
+            for j in range(4):channel(s,[(math.sin(z*.15+j)*8+(j-1.5)*6,3,z) for z in range(-27,28)],1.2)
+        elif f=='waterfall':
+            s.add(_transformed(box((38,20,18),1,3),(0,11,12)),ROCK)
+            for x in range(-12,13,3):channel(s,[(x,22,20),(x,22,3),(x,4,0),(x,3,-12)],1.4)
+        elif f=='oxbow':
+            pts=[(17*math.cos(a),3,14*math.sin(a)) for a in np.linspace(-.8,4.0,45)];channel(s,pts,2)
+            channel(s,[(-24,3,-22),(0,3,-23),(24,3,-22)],1.5)
+        else:
+            pts=[(math.sin(z*.14)*12,3,z) for z in range(-27,28)];channel(s,pts,2.3)
+            if f=='pointbar':s.ell((8,3.2,9),(8,.7,9),(.72,.64,.44))
+            if f=='rapids':
+                for i in range(13):s.ell((math.sin(i)*9,5,(i-6)*4),(2,2,2),ROCK)
+        return
+    if f in ('drumlin','esker','moraine'):
+        if f=='drumlin':
+            for z in (-12,0,12):s.ell((0,4,z),(23,7,4),angle=.15)
+        elif f=='esker':s.rod([(math.sin(z*.14)*10,4,z) for z in range(-27,28)],3.2)
+        else:
+            for i in range(30):
+                a=-1.4+i*2.8/29;s.ell((22*math.sin(a),4,22*math.cos(a)-7),(2+i%3,2+i%4,3),ROCK)
+        return
+    if f in ('tombolo','spit','lagoon','barrier'):
+        s.ell((0,1,0),(30,1,30),WATER)
+        if f=='tombolo':
+            s.ell((-20,5,0),(10,7,12));s.ell((22,5,0),(7,8,9));s.rod([(-17,3,0),(0,3,0),(21,3,0)],2.2)
+        elif f=='spit':s.rod([(-25,4,-17),(-9,4,-12),(12,4,-10),(21,4,-4),(18,4,4)],2.2)
+        elif f=='lagoon':
+            ring(s,(0,3,0),22,18,2.4,'xz');s.ell((0,3,0),(16,.6,12),WATER)
+        else:
+            s.ell((-24,4,0),(5,4,28));s.rod([(8,3,-24),(12,4,-10),(10,4,8),(7,3,24)],2.2)
+
+def volcanic(s,r):
+    f=r[2]
+    if f in ('shield','strato','cinder','maar','tuff','caldera','dome','spatter','lake'):
+        heights={'shield':10,'strato':30,'cinder':19,'maar':4,'tuff':7,'caldera':16,'dome':22,'spatter':15,'lake':10}
+        h=heights[f]
+        def height(x,z):
+            q=math.hypot(x,z)
+            if f=='dome':return 2+math.sqrt(max(0,1-(q/16)**2))*h
+            radius=23 if f in ('maar','caldera','lake') else (17 if f=='tuff' else 25)
+            profile=h*max(0,1-q/radius)**(.65 if f=='shield' else 1.1)
+            hole=17*math.exp(-(q/13)**6) if f=='caldera' else h*.7*math.exp(-(q/(12 if f in ('maar','lake','tuff') else 4))**4)
+            return 3+profile-hole
+        terrain(s,height)
+        if f in ('maar','lake'):s.ell((0,0,0),(12,.7,12),WATER if f=='maar' else LAVA)
+        if f=='strato':
+            for j in range(4):ring(s,(0,5+j*4,0),21-j*4,21-j*4,.6,'xz',ROCK)
+        if f=='spatter':
+            for i in range(18):s.ell((math.cos(i*2.4)*6,7+i%6,math.sin(i*2.4)*6),(3,2,3))
+        return
+    if f in ('fissure','fountain','fumarole','geyser','spring','mud','terrace'):
+        terrain(s,lambda x,z:2+.7*math.sin(x*.15)*math.cos(z*.2))
+        if f=='fissure':
+            s.rod([(-24,4,-14),(-9,4,-6),(3,4,1),(24,4,14)],1.8,LAVA)
+            for x in range(-20,21,8):s.rod([(x,4,x*.6),(x,16+(x%7),x*.6)],1,LAVA)
+        elif f in ('fountain','geyser','fumarole'):
+            tint=LAVA if f=='fountain' else (.72,.77,.70)
+            ring(s,(0,3,0),5,5,1,'xz',ROCK)
+            for i in range(11):
+                a=i*2.4;h=22+i%4*3
+                pts=[(0,4,0),(math.cos(a)*3,h,math.sin(a)*3),(math.cos(a)*12,8,math.sin(a)*12)] if f!='fumarole' else [(0,4,0),(math.sin(i)*3,14,0),(math.sin(i+1)*6,25,i%3)]
+                s.rod(pts,.9 if f=='fumarole' else .65,tint)
+        elif f in ('spring','mud'):
+            ring(s,(0,3,0),20,15,2,'xz');s.ell((0,3,0),(18,.7,13),WATER if f=='spring' else (.60,.54,.42))
+            if f=='mud':
+                for x,z in ((-8,-3),(4,5),(9,-6)):s.ell((x,5,z),(3,3,3));ring(s,(x,4,z),5,5,.4,'xz')
+        else:
+            for j in range(7):
+                s.ell((j*3-8,3+j*3,0),(24-j*2,2,18-j*1.3));s.ell((j*3-8,5+j*3,0),(22-j*2,.5,16-j*1.3),WATER)
+        return
+    if f in ('tube','skylight'):
+        for j in range(10):
+            y=0 if f=='tube' else -6
+            pts=[(14*math.cos(a),y+14*math.sin(a),j*4-18) for a in np.linspace(0,math.pi,25)]
+            if f=='skylight' and 3<=j<=5:continue
+            s.rod(pts,2.5)
+        s.add(_transformed(box((30,3,42),1,3),(0,-2 if f=='tube' else -8,0)))
+        return
+    if f in ('rope','aa','pillow','columns','neck','bomb','lapilli','ignimbrite','breccia'):
+        if f=='bomb':
+            s.ell((0,0,0),(22,9,12),angle=.4)
+            for i in range(9):s.rod([(-18+i*4,5,-7),(-15+i*4,8,0),(-18+i*4,5,7)],.5,ROCK)
+            return
+        terrain(s,lambda x,z:1)
+        if f=='rope':
+            for j in range(12):s.rod([(x,4+math.sin(x*.13+j)*.7,j*4-22+math.sin(x*.1)*3) for x in range(-25,26,2)],1.4)
+        elif f in ('aa','breccia','lapilli'):
+            for i in range(65):
+                a=i*2.399;rr=25*math.sqrt((i+.5)/65);q=1.5 if f=='lapilli' else 2+i%4
+                s.cone((rr*math.cos(a),2,rr*math.sin(a)),q,q*2,ROCK,sides=5,angle=i*.5)
+        elif f=='pillow':
+            for j in range(4):
+                for i in range(5):s.ell(((i-2)*10+(j%2)*4,4+j*3,(j-1.5)*10),(7,4,5))
+        elif f in ('columns','neck'):
+            for i in range(19):
+                a=i*2.4;rr=4*math.sqrt(i);h=(23+i%6) if f=='columns' else (34-rr)
+                s.add(_transformed(lathe([(0,0),(3,0),(3,h),(0,h)],6,False),(rr*math.cos(a),2,rr*math.sin(a))))
+        else:
+            for j in range(5):
+                s.add(_transformed(box((48,3,30),.4,2),(0,4+j*3,0)))
+                for i in range(12):s.ell(((i%6-2.5)*7,5+j*3,(i//6-.5)*12),(3,.7,1),ROCK)
+        return
+    if f in ('dike','sill','laccolith','batholith'):
+        # Geological cutaways show the intrusive body and surrounding beds.
+        for j in range(5):s.add(_transformed(box((48,2,25),.3,2),(0,j*5,0)),(.61+j*.02,.57+j*.02,.45+j*.02))
+        if f=='dike':s.add(_transformed(box((5,36,30),.5,2),(0,14,0),angle=-.3),ROCK)
+        elif f=='sill':s.add(_transformed(box((52,4,30),.5,2),(0,12,0)),ROCK)
+        elif f=='laccolith':s.ell((0,13,0),(20,8,16),ROCK);s.rod([(0,-6,0),(0,12,0)],2.5,ROCK)
+        else:
+            for x,y,z,rx,ry,rz in ((-9,7,0,17,17,15),(10,9,0,15,20,13),(2,-7,0,20,13,16)):s.ell((x,y,z),(rx,ry,rz),ROCK)
+
+def star(s,p,r=1,tint=LIGHT):s.ell(p,(r,r,r),tint)
+def spiral(s,center=(0,0,0),arms=2,size=24,bar=False):
+    c=np.asarray(center);s.ell(center,(5,4,4),LIGHT)
+    if bar:s.ell(center,(12,2,2),LIGHT)
+    for j in range(arms):
+        pts=[]
+        for i in range(55):
+            a=i*.075+j*math.tau/arms;rr=4+i/54*size
+            pts.append(tuple(c+np.array([rr*math.cos(a),rr*.58*math.sin(a),math.sin(i*.4)*.6])))
+        s.rod(pts,1.3)
+        for i in range(0,55,5):star(s,pts[i],.7)
+
+def astronomy(s,r):
+    f=r[2];gas=(.56,.68,.66);dust=(.40,.46,.39)
+    if f in ('spiral','barred','interacting'):
+        if f=='interacting':
+            spiral(s,(-13,5,0),2,14);spiral(s,(17,-5,0),2,11)
+            s.rod([(-22,8,0),(-30,20,0),(-19,32,0)],1.2)
+        else:spiral(s,arms=2 if f=='barred' else 3,bar=f=='barred')
+        return
+    if f in ('elliptical','lenticular','irregular','ringgalaxy','globular','open','web'):
+        if f in ('elliptical','lenticular'):s.ell((0,0,0),(21,12 if f=='elliptical' else 3,9),gas)
+        if f=='lenticular':s.ell((0,0,0),(7,8,7),LIGHT);ring(s,(0,0,0),25,6,1)
+        if f=='ringgalaxy':
+            ring(s,(0,0,0),24,17,2);star(s,(7,1,0),3)
+            for j in range(12):
+                a=j*math.tau/12;s.rod([(7,1,0),(24*math.cos(a),17*math.sin(a),0)],.45,gas)
+                star(s,(24*math.cos(a),17*math.sin(a),0),1.5)
+        if f=='web':
+            nodes=[(-25,-15,0),(-8,8,2),(13,-11,-3),(27,19,0),(-19,25,3),(0,-26,4)]
+            for a,b in ((0,1),(1,2),(2,3),(1,4),(2,5),(0,5),(4,3)):
+                s.rod([nodes[a],nodes[b]],.7,gas)
+            for p in nodes:
+                for i in range(8):star(s,tuple(np.array(p)+np.array([math.sin(i)*2,math.cos(i)*2,math.sin(i*2)])),.7)
+            return
+        count=125 if f=='globular' else (45 if f in ('open','irregular') else 65)
+        for i in range(count):
+            a=i*2.399;rr=23*((i+.5)/count)**(.9 if f=='globular' else .5)
+            p=(rr*math.cos(a),rr*math.sin(a)*(1 if f in ('globular','open') else .55),math.sin(i*.7)*rr*.25)
+            if f=='irregular':p=(p[0]+math.sin(i*.31)*8,p[1]+math.cos(i*.17)*7,p[2]);s.ell(p,(3,2,2),gas)
+            else:star(s,p,.6)
+        return
+    if f in ('binary','contact','protoplanetary','blackhole','saturn'):
+        if f in ('binary','contact'):
+            star(s,(-12 if f=='binary' else -7,0,0),9)
+            star(s,(14 if f=='binary' else 7,0,0),8)
+            if f=='binary':ring(s,(0,0,0),27,13,.45,tint=dust)
+            else:s.ell((0,0,0),(8,4,4),LIGHT)
+        elif f=='saturn':
+            star(s,(0,0,0),12,gas)
+            for j in range(7):ring(s,(0,0,0),17+j*1.6,6+j*.6,.7,tint=(.72,.68,.51))
+        else:
+            if f=='blackhole':
+                star(s,(0,0,0),7,(.10,.17,.18))
+                ring(s,(0,0,0),10,10,1.8,tint=LIGHT)
+            else:star(s,(0,0,0),4,LIGHT)
+            for j in range(8):
+                if f=='protoplanetary' and j in (2,5):continue
+                ring(s,(0,0,0),12+j*2,4+j*.8,.9,tint=gas)
+        return
+    if f in ('crab','butterfly','ringnebula','horsehead','pillars','orion','bowshock','sn1987a'):
+        if f=='crab':
+            for j in range(16):
+                a=j*math.tau/16;s.rod([(0,0,0),(15*math.cos(a),12*math.sin(a),math.sin(j)*5),(26*math.cos(a+.14),21*math.sin(a+.14),0)],.9,gas)
+                s.rod([(15*math.cos(a),12*math.sin(a),0),(23*math.cos(a-.2),22*math.sin(a-.2),3)],.5,LIGHT)
+            star(s,(0,0,0),2)
+        elif f=='butterfly':
+            for sign in (-1,1):
+                for j in range(7):s.ell((sign*(9+j*2),j%3-1,0),(8,4+j,3+j*.5),gas,angle=sign*.4)
+            s.ell((0,0,0),(2,7,3),dust)
+        elif f=='ringnebula':
+            for z in (-3,0,3):ring(s,(0,0,z),22,16,2.2,tint=gas)
+            star(s,(0,0,0),.8)
+        elif f=='horsehead':
+            s.rod([(-5,-25,0),(-3,-5,0),(-8,9,0),(-1,19,0),(12,17,0),(15,10,0),(5,8,0)],5,dust)
+            s.cone((-2,18,0),2,8,dust,angle=.2)
+        elif f=='pillars':
+            for x,h,w in ((-17,27,5),(0,37,6),(17,20,4)):
+                s.rod([(x,-22,0),(x-3,h-23,0),(x+2,h-16,0)],w,dust);s.ell((x+2,h-16,0),(w+3,5,4),gas)
+        elif f=='orion':
+            for i in range(20):
+                a=i*2.399;rr=22*math.sqrt((i+.5)/20);s.ell((rr*math.cos(a),rr*.6*math.sin(a),math.sin(i)*3),(7,4,3),gas)
+            for x,y in ((-3,-1),(2,0),(0,4),(5,5)):star(s,(x,y,5),1.2)
+        elif f=='bowshock':
+            star(s,(0,0,0),3)
+            for j in range(4):
+                pts=[(18*math.cos(a)+j*2,24*math.sin(a),0) for a in np.linspace(-1.2,1.2,40)];s.rod(pts,.8,gas)
+        else:
+            ring(s,(0,0,0),18,9,1,tint=LIGHT)
+            for sign in (-1,1):ring(s,(0,sign*15,0),25,8,.8,tint=gas)
+            star(s,(0,0,0),1.5)
+        return
+    if f in ('comet','asteroid','impact'):
+        if f=='comet':
+            star(s,(15,2,0),5,dust);s.ell((15,2,0),(7,6,5),gas)
+            for j in range(9):s.rod([(12,2,0),(-8,j-4,0),(-32,8+j*.6,j*.5)],.7,gas)
+            s.rod([(15,2,0),(-34,1,0)],1.1,LIGHT)
+        elif f=='asteroid':
+            for p,size in (((-10,0,0),(12,9,8)),((6,2,0),(10,13,9)),((14,-3,0),(7,7,6))):s.ell(p,size,dust)
+            for j in range(8):ring(s,(j*4-14,3+math.sin(j)*3,7),2+j%2,2,.6,tint=gas)
+        else:
+            terrain(s,lambda x,z:2+8*math.exp(-((math.hypot(x,z)-16)/3)**2)-5*math.exp(-(math.hypot(x,z)/12)**6),tint=dust)
+            s.cone((0,-2,0),3,7,gas)
+        return
+    if f in ('prominence','sunspot','corona'):
+        if f=='sunspot':
+            s.ell((0,0,0),(26,7,23),LIGHT);s.ell((0,7,0),(12,1.5,9),dust);s.ell((0,8,0),(6,1,5),(.19,.27,.26))
+            for i in range(30):
+                a=i*math.tau/30;s.rod([(8*math.cos(a),8,6*math.sin(a)),(15*math.cos(a),7,12*math.sin(a))],.5,gas)
+        else:
+            star(s,(0,-9,0),17,LIGHT)
+            if f=='prominence':
+                for j in range(7):s.rod([(-13+j*.8,2,0),(-19+j,17,0),(-7+j,27,0),(8+j*.5,19,0),(12+j*.3,3,0)],.75,(.74,.45,.30))
+            else:
+                for i in range(32):
+                    a=i*math.tau/32;r=27+5*math.cos(a*2);s.rod([(17*math.cos(a),-9+17*math.sin(a),0),(r*math.cos(a),-9+r*math.sin(a),0)],.7,gas)
+        return
+    if f in ('einstein_ring','einstein_cross'):
+        s.ell((0,0,0),(5,7,4),gas)
+        if f=='einstein_ring':ring(s,(0,0,0),21,21,1.1,tint=LIGHT)
+        else:
+            for a in (0,math.pi/2,math.pi,math.pi*1.5):star(s,(18*math.cos(a),18*math.sin(a),0),2.3)
+
+def cilia(s,pos,size,n=35):
+    x,y,z=pos;rx,ry,rz=size
+    for i in range(n):
+        a=i*2.399;p=(x+rx*math.cos(a),y+ry*math.sin(a),z+rz*.7)
+        s.rod([p,(p[0]+math.cos(a)*2.7,p[1]+math.sin(a)*2.7,p[2]+1)],.3)
+
+def microbe(s,r):
+    f=r[2];dark=(.40,.48,.34);pale=(.78,.79,.61)
+    if f in ('amoeba','actinophrys','radiolarian','foraminifer'):
+        if f=='amoeba':
+            s.ell((0,0,0),(12,10,7))
+            for i in range(7):
+                a=i*math.tau/7;h=15+i%3*3;s.rod([(4*math.cos(a),4*math.sin(a),0),(h*math.cos(a),h*math.sin(a),math.sin(i)*3)],3)
+            s.ell((1,1,5),(4,4,2),dark)
+        elif f=='foraminifer':
+            for i in range(13):
+                a=i*.68;rr=2+i*1.25;q=2+i*.32;s.ell((rr*math.cos(a),rr*math.sin(a),0),(q,q,q*.7));ring(s,(rr*math.cos(a),rr*math.sin(a),q*.65),q*.5,q*.5,.35,tint=dark)
+        elif f=='radiolarian':
+            for i in range(9):
+                a=i*math.pi/9;pts=[(15*math.sin(t)*math.cos(a),15*math.cos(t),15*math.sin(t)*math.sin(a)) for t in np.linspace(0,math.tau,48)];s.rod(pts,.55)
+            for y in (-10,-5,0,5,10):ring(s,(0,y,0),math.sqrt(225-y*y),math.sqrt(225-y*y),.5,'xz')
+            for i in range(12):
+                a=i*2.399;s.rod([(12*math.cos(a),12*math.sin(a),0),(26*math.cos(a),26*math.sin(a),0)],.65)
+        else:
+            s.ell((0,0,0),(9,9,9))
+            for i in range(38):
+                a=i*2.399;phi=math.acos(1-2*(i+.5)/38);p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
+                s.rod([p*8,p*24],.4)
+        return
+    if f in ('paramecium','didinium','euplotes','lacrymaria','stentor','vorticella','suctorian','choano'):
+        if f in ('stentor','vorticella','choano'):
+            if f=='stentor':s.add(lathe([(0,-25),(2,-22),(3,-10),(9,12),(13,19),(11,20),(8,11),(0,-19)],28))
+            elif f=='vorticella':
+                pts=[(math.cos(i*.5)*3,i*.7-26,math.sin(i*.5)*3) for i in range(32)];s.rod(pts,.7)
+                s.add(_transformed(lathe([(0,0),(3,1),(8,10),(10,14),(8,15),(4,4),(0,2)],28),(0,-4,0)))
+            else:
+                s.ell((0,-4,0),(6,8,5))
+                for i in range(17):
+                    a=i*math.tau/17;s.rod([(5*math.cos(a),1,5*math.sin(a)),(10*math.cos(a),14,10*math.sin(a))],.4)
+                s.rod([(0,3,0),(1,18,0),(-3,29,0)],.5)
+            if f!='choano':
+                for i in range(30):
+                    a=i*math.tau/30;y=20 if f=='stentor' else 11;s.rod([(10*math.cos(a),y,10*math.sin(a)),(13*math.cos(a),y+3,13*math.sin(a))],.35)
+        elif f=='suctorian':
+            s.rod([(0,-23,0),(0,-4,0)],1.3);s.ell((0,3,0),(9,10,7))
+            for i in range(18):
+                a=i*2.399;p=(22*math.cos(a),3+22*math.sin(a),math.sin(i)*5);s.rod([(0,3,0),p],.65);s.ell(p,(1.4,1.4,1.4),pale)
+        elif f=='lacrymaria':
+            s.ell((0,-13,0),(9,12,6));s.rod([(0,-6,0),(2,8,0),(-4,22,0),(1,32,0)],1.5);s.ell((1,32,0),(3,4,3));cilia(s,(0,-13,0),(9,12,6),20)
+        else:
+            size=(11,23,6) if f=='paramecium' else ((12,12,9) if f=='didinium' else (17,11,5))
+            s.ell((0,0,0),size);s.ell((2,3,size[2]*.8),(4,7,1.5),dark)
+            if f=='didinium':
+                for y in (-6,6):
+                    for i in range(24):
+                        a=i*math.tau/24;s.rod([(10*math.cos(a),y,8*math.sin(a)),(15*math.cos(a),y+1,12*math.sin(a))],.4)
+                s.cone((0,10,0),4,9)
+            elif f=='euplotes':
+                for i in range(10):s.rod([(-13+i*3,-5,3),(-15+i*3,-14,4)],.7)
+            else:cilia(s,(0,0,0),size,60);s.rod([(6,-10,5),(4,0,6),(7,8,5)],1,dark)
+        return
+    if f in ('giardia','trichomonas','trypanosoma','leishmania'):
+        if f=='trypanosoma':
+            pts=[(math.sin(i*.35)*5,i*3-24,0) for i in range(17)];s.rod(pts,3);s.rod([(p[0]+3,p[1],2+math.sin(i)*2) for i,p in enumerate(pts)],.65,dark)
+        else:
+            s.ell((0,0,0),(11 if f=='giardia' else 7,18 if f=='giardia' else 12,5))
+            if f=='giardia':
+                for x in (-4,4):s.ell((x,4,4),(2.5,3,1),dark)
+                ring(s,(0,-4,4),7,8,.55,tint=dark)
+        n=8 if f=='giardia' else (4 if f=='trichomonas' else 1)
+        for i in range(n):
+            x=(i-(n-1)*.5)*2;s.rod([(x,-8,0),(x+math.sin(i)*5,-21,0),(x-4,-31,2)],.45)
+        if f=='trichomonas':s.rod([(5,9,0),(10,0,2),(5,-13,0)],1)
+        return
+    if f in ('phage','tmv','adeno','corona','ebola','rabies','pox'):
+        if f=='phage':
+            s.add(_transformed(lathe([(0,0),(9,4),(9,13),(0,18)],5,False),(0,5,0)))
+            s.rod([(0,5,0),(0,-15,0)],2)
+            for i in range(6):
+                a=i*math.tau/6;s.rod([(0,-12,0),(12*math.cos(a),-18,12*math.sin(a)),(18*math.cos(a),-28,18*math.sin(a))],.65)
+        elif f in ('tmv','ebola'):
+            pts=[(0,i*2-28,0) for i in range(29)] if f=='tmv' else [(math.sin(i*.18)*10,i*1.5-30,math.cos(i*.18)*3) for i in range(42)]
+            if f=='tmv':s.add(lathe([(4,-28),(4,28),(1.5,28),(1.5,-28),(4,-28)],28))
+            else:s.rod(pts,2)
+            if f=='tmv':
+                helix=[(4.5*math.cos(i*.35),i*.2-28,4.5*math.sin(i*.35)) for i in range(280)];s.rod(helix,.45,dark)
+            else:s.rod([(10,25,0),(7,32,0),(-1,32,0),(-4,25,0),(2,21,0)],2)
+        elif f=='rabies':
+            s.add(lathe([(0,-25),(9,-25),(9,8),(7,16),(3,20),(0,21)],24))
+            for j in range(7):ring(s,(0,j*5-21,0),9.3,9.3,.45,'xz',dark)
+        elif f=='pox':
+            s.add(box((25,36,18),5,5))
+            for i in range(30):s.ell(((i%6-2.5)*4,(i//6-2)*6,9),(1.4,2,.8),dark)
+        else:
+            if f=='adeno':
+                phi=(1+math.sqrt(5))/2;points=[]
+                for a in (-1,1):
+                    for b in (-phi,phi):points.extend(((0,a,b),(a,b,0),(b,0,a)))
+                p=np.array(points,float);vertices=[];indices=[]
+                for a in range(12):
+                    for b in range(a+1,12):
+                        for c in range(b+1,12):
+                            q=p[[a,b,c]]
+                            if not all(abs(np.linalg.norm(q[j]-q[(j+1)%3])-2)<1e-7 for j in range(3)):continue
+                            normal=np.cross(q[1]-q[0],q[2]-q[0]);normal/=np.linalg.norm(normal)
+                            if np.dot(normal,q.mean(0))<0:q=q[[0,2,1]];normal=-normal
+                            start=len(vertices);vertices.extend([(*list(t*7),*list(normal)) for t in q]);indices.extend((start,start+1,start+2))
+                s.add((np.asarray(vertices,'f4'),np.asarray(indices,'u4')))
+            else:s.ell((0,0,0),(13,13,13))
+            for i in range(30 if f=='corona' else 12):
+                a=i*2.399;phi=math.acos(1-2*(i+.5)/(30 if f=='corona' else 12));p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
+                s.rod([p*12,p*(18 if f=='corona' else 23)],.6)
+                if f=='corona':s.ell(p*19,(2,2,2),dark)
+        return
+    if f in ('spirillum','tetrad','strepto','staph','bacillus','vibrio','caulo','myxo'):
+        if f=='spirillum':s.rod([(math.cos(i*.2)*6,i*.7-28,math.sin(i*.2)*6) for i in range(80)],2)
+        elif f=='tetrad':
+            for x in (-6,6):
+                for y in (-6,6):s.ell((x,y,0),(6,6,6))
+        elif f=='strepto':
+            for i in range(11):s.ell((math.sin(i*.45)*7,i*5-25,0),(3.5,3.5,3.5))
+        elif f=='staph':
+            for i in range(25):
+                a=i*2.399;rr=14*math.sqrt((i+.5)/25);s.ell((rr*math.cos(a),rr*math.sin(a),math.sin(i*1.6)*6),(4,4,4))
+        elif f=='bacillus':
+            for i in range(4):s.ell((math.sin(i)*3,i*13-20,0),(5,7,5));s.ell((math.sin(i)*3,i*13-20,4),(2,3,1),dark)
+        elif f=='vibrio':
+            s.rod([(7*math.cos(a),12*math.sin(a),0) for a in np.linspace(-1.1,1.1,25)],3)
+            s.rod([(3,-11,0),(-5,-23,0),(2,-32,0),(-2,-39,0)],.5)
+        elif f=='caulo':
+            s.ell((0,8,0),(6,12,5));s.rod([(0,-3,0),(1,-24,0)],.8);s.ell((1,-25,0),(5,1.5,3),dark)
+            s.rod([(0,19,0),(5,28,0),(0,35,0)],.4)
+        else:
+            for x,h in ((-15,16),(0,28),(15,20)):
+                s.rod([(x,-12,0),(x,-12+h,0)],2);s.ell((x,-12+h,0),(7,6,6))
+
+def geometry(spec,color):
+    family,r=RECIPES[spec.key];s=_Sculpt(color)
+    {'landforms':landform,'volcanic':volcanic,'astronomy':astronomy,'microscopy':microbe}[family](s,r)
+    if not s.parts:raise ValueError('Missing structure: '+spec.key)
+    xyz=np.concatenate([p[0][0][:,:3] for p in s.parts]);lo=xyz.min(0);hi=xyz.max(0)
+    center=(lo+hi)*.5;factor=62/max(hi-lo)
+    for (v,ix),t,m,r in s.parts:v[:,:3]=(v[:,:3]-center)*factor
+    return s.parts
--- before/src/decade_nature_b04_46.py
+++ after/src/decade_nature_b04_46.py
@@ -0,0 +1,691 @@
+"""Candidate only: 124 natural structures, with explicit subject-level geometry.
+
+Colours are illustrative; dynamic atmospheric events are frozen spatial studies.
+No dates, registry changes or production claims are made by this module.
+"""
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from calendar_renderer import box, _transformed
+from decade_nature46 import _Sculpt
+
+ATMOSPHERE=[
+('weather_rainbow','무지개','rainbow'),('weather_sundogs','환일','sundogs'),
+('weather_sun_pillar','태양기둥','pillar'),('weather_glory','브로켄 광륜','glory'),
+('weather_circumzenithal_arc','천정호','zenith'),('weather_lightning','가지 번개','lightning'),
+('weather_sprite','스프라이트 방전','sprite'),('weather_blue_jet','블루 제트 방전','jet'),
+('weather_elves','엘브스 방전 고리','elves'),('weather_st_elmo_fire','세인트엘모의 불','elmo'),
+('weather_aurora','오로라 커튼','aurora'),('weather_crepuscular_rays','박명광선','rays'),
+('weather_green_flash','녹색 섬광','flash'),('weather_superior_mirage','상층 신기루','mirage'),
+('weather_fogbow','안개무지개','fogbow'),('weather_belt_venus','비너스의 띠','venus'),
+('weather_tornado','토네이도','tornado'),('weather_waterspout','용오름','waterspout'),
+('weather_dust_devil','먼지 회오리','dustdevil'),('weather_microburst','마이크로버스트','microburst'),
+('weather_gust_front','돌풍 전선','gust'),('weather_shelf_cloud','선반구름','shelf'),
+('weather_mammatus','유방구름','mammatus'),('weather_lenticular','렌즈구름','lenticular'),
+('weather_kelvin_helmholtz','켈빈 헬름홀츠 구름','kelvin'),('weather_fallstreak_hole','낙하줄무늬 구멍','fallstreak'),
+('weather_virga','미류','virga'),('weather_diamond_dust','다이아몬드 더스트','diamond'),
+('weather_hailstone','우박의 동심층','hail'),('weather_rain_splash','빗방울 충돌 왕관','splash'),
+('weather_snow_squall','스노 스콜','squall'),
+]
+ICE=[
+('ice_icicle','고드름','icicle'),('ice_hoarfrost','서리의 깃털','hoar'),
+('ice_rime','착빙의 바람맞이 돌기','rime'),('ice_glaze','투명한 우빙 껍질','glaze'),
+('ice_needle','서릿발','needle'),('ice_hair','머리카락 얼음','hair'),
+('ice_frost_flower','해빙 서리꽃','flower'),('ice_brinicle','브리니클','brinicle'),
+('ice_pancake','팬케이크 해빙','pancake'),('ice_frazil','프레이질 빙정','frazil'),
+('ice_nilas','닐라스 판빙','nilas'),('ice_rafting','겹쳐 밀린 해빙','rafting'),
+('ice_pressure_ridge','해빙 압력 능선','ridge'),('ice_hummock','빙구','hummock'),
+('ice_circle','회전 얼음 원반','circle'),('ice_shove','호숫가 빙압 더미','shove'),
+('ice_bubble_column','동결 기포 기둥','bubbles'),('ice_candle','촛대 얼음','candle'),
+('ice_glacier_crevasse','빙하 크레바스','crevasse'),('ice_serac','빙탑 세락','serac'),
+('ice_moulin','빙하 물구멍','moulin'),('ice_ogives','빙하 오자이브 띠','ogives'),
+('ice_cryoconite','크라이오코나이트 구멍','cryoconite'),('ice_iceberg','빙산','iceberg'),
+('ice_basal_icings','오페이스 얼음층','aufeis'),('ice_pingo','핑고','pingo'),
+('ice_wedge_polygon','얼음쐐기 다각형','wedge'),('ice_palsa','팔사 동토 둔덕','palsa'),
+('ice_penitentes','페니텐테스','penitentes'),('ice_sastrugi','사스트루기','sastrugi'),
+('ice_snow_roller','눈 두루마리','roller'),
+]
+SEDIMENT=[
+('sed_planar_crossbeds','평면 사층리','planar'),('sed_trough_crossbeds','곡상 사층리','trough'),
+('sed_herringbone','청어뼈 사층리','herringbone'),('sed_graded_bedding','점이층리','graded'),
+('sed_varves','연층','varves'),('sed_flaser','플레이저 층리','flaser'),
+('sed_lenticular_bedding','렌즈상 층리','lenses'),('sed_wavy_bedding','파상 층리','wavy'),
+('sed_current_ripples','유수 연흔','current'),('sed_wave_ripples','파랑 연흔','wave'),
+('sed_interference_ripples','간섭 연흔','interference'),('sed_mudcracks','건열','mudcracks'),
+('sed_syneresis','이액 균열','syneresis'),('sed_raindrop_impressions','빗방울 자국','raindrops'),
+('sed_flute_cast','플루트 캐스트','flute'),('sed_groove_cast','그루브 캐스트','groove'),
+('sed_tool_bounce','도구 도약 흔적','bounce'),('sed_load_cast','하중 구조','load'),
+('sed_flame_structure','불꽃 구조','flame'),('sed_ball_pillow','볼 앤드 필로 구조','ballpillow'),
+('sed_convolute','습곡엽층리','convolute'),('sed_slump_fold','슬럼프 습곡','slump'),
+('sed_dish_structure','접시 구조','dish'),('sed_pillar_escape','유체 탈출 기둥','escape'),
+('sed_sand_volcano','모래 화산','sandvolcano'),('sed_imbrication','자갈 와상구조','imbrication'),
+('sed_ripup_clasts','뜯김 역편','ripup'),('sed_oolitic','어란상 조직','ooids'),
+('sed_stromatolite','스트로마톨라이트','stromatolite'),('sed_stylolite','봉합선 구조','stylolite'),
+('sed_liesegang','리제강 띠','liesegang'),
+]
+ARCHITECTURE=[
+('home_weaver_nest','베짜는새의 매달린 둥지','weaver'),('home_oriole_nest','꾀꼬리의 주머니 둥지','oriole'),
+('home_penduline_nest','스윈호오목눈이의 병 둥지','penduline'),('home_sociable_weaver','사회베짜는새의 공동 둥지','communal'),
+('home_ovenbird','붉은가마새의 진흙 둥지','oven'),('home_cliff_swallow','벼랑제비의 진흙 단지','swallow'),
+('home_swiftlet','금사연의 타액 둥지','swiftlet'),('home_hummingbird','벌새의 거미줄 컵 둥지','hummingbird'),
+('home_grebe','논병아리의 부유 둥지','grebe'),('home_flamingo','플라밍고의 진흙탑 둥지','flamingo'),
+('home_brush_turkey','덤불칠면조의 발효 둔덕','mound'),('home_bowerbird','바우어새의 구애 정원','bower'),
+('home_woodpecker','딱따구리의 나무 굴','woodpecker'),('home_kingfisher','물총새의 둑 굴','kingfisher'),
+('home_beaver_lodge','비버의 오두막','lodge'),('home_beaver_dam','비버의 둑','dam'),
+('home_prairie_dog','프레리도그의 지하망','prairie'),('home_mole_tunnel','두더지의 터널','mole'),
+('home_termite_mound','흰개미의 환기탑','termite'),('home_leafcutter_chambers','잎꾼개미의 버섯방','leafcutter'),
+('home_honeycomb','꿀벌의 육각 밀랍집','honeycomb'),('home_paper_wasp','종이말벌의 노출 벌집','paperwasp'),
+('home_hornet_envelope','말벌집의 종이 외피','hornet'),('home_mud_dauber','진흙벌의 관형 집','dauber'),
+('home_potter_wasp','호리병벌의 흙 단지','potter'),('home_trapdoor','덫문거미의 경첩 굴','trapdoor'),
+('home_orb_web','왕거미의 원형 그물','orb'),('home_funnel_web','깔때기거미의 그물','funnel'),
+('home_bolas_web','볼라스거미의 점액 추','bolas'),('home_caddisfly_case','날도래 유충의 돌집','caddis'),
+('home_pufferfish_circle','복어의 모래 구애 원','puffer'),
+]
+TABLES=[('atmosphere',ATMOSPHERE,'대기의 빛과 움직임'),('ice',ICE,'눈과 얼음이 만드는 구조'),('sediment',SEDIMENT,'퇴적층에 새겨진 흔적'),('architecture',ARCHITECTURE,'동물이 짓는 집과 구조물')]
+RECIPES={r[0]:(fam,r[2]) for fam,rows,title in TABLES for r in rows}
+PALETTE={'atmosphere':'#4874C5','ice':'#16AFC1','sediment':'#B65C31','architecture':'#BC793A'}
+SUBJECTS={r[0]:ObjectSpec(r[0],r[1],'특집','decade_nature_b04_'+r[0],PALETTE[fam],1,1,28,35,'실제 '+r[1]+'의 관찰 구조를 축약한 입체 조형') for fam,rows,title in TABLES for r in rows}
+
+def rgb(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in (1,3,5))
+NAVY=rgb('#153047');BLUE=rgb('#197FB4');CYAN=rgb('#31C9DA');WHITE=rgb('#D7F0EE');SNOW=rgb('#E9F0DD');ORANGE=rgb('#EC7427');RED=rgb('#B02B38');GOLD=rgb('#E1AE39');BROWN=rgb('#74452B');SAND=rgb('#D9AD69');DARK=rgb('#263032');GREEN=rgb('#45795E');PURPLE=rgb('#8E47AB')
+
+class S(_Sculpt):
+    def block(self,p,size,c):self.add(_transformed(box(size,bevel=min(size)*.12,steps=3),p),c)
+
+def loop(s,c,rx,ry,r=.7,col=None,plane='xy',start=0,end=math.tau):
+    pts=[]
+    for a in np.linspace(start,end,61):
+        v=(rx*math.cos(a),ry*math.sin(a),0) if plane=='xy' else (rx*math.cos(a),0,ry*math.sin(a))
+        pts.append(tuple(np.array(c)+v))
+    s.rod(pts,r,col)
+
+def surface(s,fn,nx=25,nz=25,col=None):
+    # A genuine height field with face-derived smooth normals.
+    pts=np.array([fn(i/(nx-1),j/(nz-1)) for i in range(nx) for j in range(nz)],float)
+    ids=[]
+    for i in range(nx-1):
+        for j in range(nz-1):
+            a=i*nz+j;ids.extend((a,a+1,a+nz,a+1,a+nz+1,a+nz))
+    ids=np.array(ids,'u4');norm=np.zeros_like(pts)
+    for a,b,c in ids.reshape(-1,3):
+        n=np.cross(pts[b]-pts[a],pts[c]-pts[a]);norm[a]+=n;norm[b]+=n;norm[c]+=n
+    norm/=np.maximum(np.linalg.norm(norm,axis=1)[:,None],1e-12)
+    s.add((np.column_stack((pts,norm)).astype('f4'),ids),col)
+
+def ringwall(s,c,rx,rz,h,col,n=36):
+    for a in np.linspace(0,math.tau,n,endpoint=False):
+        x,y,z=c;s.rod([(x+rx*math.cos(a),y,z+rz*math.sin(a)),(x+rx*.96*math.cos(a+.04),y+h,z+rz*.96*math.sin(a+.04))],1,col)
+
+def layer(s,y,w=48,d=32,h=3,col=SAND):s.block((0,y,0),(w,h,d),col)
+
+def tilt(s,a=.50):
+    ca,sa=math.cos(a),math.sin(a)
+    for (v,ix),t,m,r in s.parts:
+        for start in (0,3):
+            yy=v[:,start+1].copy();zz=v[:,start+2].copy();v[:,start+1]=ca*yy-sa*zz;v[:,start+2]=sa*yy+ca*zz
+
+def atmosphere(s,f):
+    if f=='rainbow':
+        for i,h in enumerate(['#E94542','#F39C32','#F4D84C','#42AD73','#369BD1','#7A52B8']):loop(s,(0,-9,0),29-i*1.8,29-i*1.8,1.05,rgb(h),start=.12,end=math.pi-.12)
+        s.ell((-25,-10,0),(7,3,4),NAVY);s.ell((25,-10,0),(7,3,4),BLUE)
+    elif f=='sundogs':
+        s.ell((0,4,0),(4,4,2),GOLD)
+        loop(s,(0,4,-1),24,24,.55,WHITE)
+        for q in (-1,1):
+            for j,c in enumerate((RED,GOLD,CYAN)):s.block((q*(22+j),4,1),(1.3,9-j*2,2),c)
+        s.rod([(-31,4,0),(31,4,0)],.35,WHITE)
+    elif f=='pillar':
+        s.ell((0,-23,1),(6,3,3),ORANGE)
+        for j in range(19):s.block((math.sin(j)*.6,-21+j*2.6,0),(max(1,8-j*.35),1.4,2),GOLD if j<9 else RED)
+        s.rod([(-22,-25,0),(22,-25,0)],1,NAVY)
+    elif f=='glory':
+        for i,c in enumerate((RED,GOLD,GREEN,BLUE,PURPLE)):loop(s,(0,6,0),9+i*1.7,9+i*1.7,.6,c)
+        s.ell((0,6,2),(2.3,2.3,1),NAVY);s.rod([(0,3,2),(0,-8,2)],1.5,NAVY)
+        for q in (-1,1):s.rod([(0,-2,2),(q*7,-5,2)],.8,NAVY);s.rod([(0,-8,2),(q*4,-17,2)],.9,NAVY)
+    elif f=='zenith':
+        for j,c in enumerate((RED,ORANGE,GOLD,GREEN,BLUE)):loop(s,(0,30,0),29-j*1.4,29-j*1.4,.8,c,start=math.pi*1.17,end=math.pi*1.83)
+        s.ell((0,-24,0),(2.4,2.4,2),GOLD)
+    elif f=='lightning':
+        pts=[(-2,29,0),(3,19,1),(-5,11,0),(4,6,0),(-3,-6,0),(1,-14,0),(-5,-29,0)];s.rod(pts,1.3,CYAN);s.rod(pts,.45,WHITE)
+        for p,tip in [(pts[2],(-20,-1,2)),(pts[3],(22,-8,-2)),(pts[4],(-18,-22,0))]:s.rod([p,((p[0]+tip[0])/2,p[1]-3,1),tip],.55,BLUE)
+    elif f=='sprite':
+        for j in range(11):
+            x=(j-5)*3.1;s.rod([(x*.3,29,0),(x,13,math.sin(j)*2),(x*.9,2,0),(x*1.4,-16-j%3*3,2)],.6,RED)
+            s.rod([(x,13,0),(x-3,24,0)],.4,ORANGE)
+        s.ell((0,9,-1),(20,4,3),PURPLE)
+    elif f=='jet':
+        s.ell((0,-25,0),(17,4,10),NAVY)
+        for j in range(13):
+            x=(j-6)*2.4;s.rod([(0,-22,0),(x*.25,-6,1),(x,25-abs(j-6),math.sin(j)*4)],.6,BLUE if j%2 else CYAN)
+    elif f=='elves':
+        for j,c in enumerate((RED,ORANGE,PURPLE)):loop(s,(0,15+j*.7,0),29-j*2,15-j,1,c,plane='xz')
+        s.rod([(0,-27,0),(-3,-14,0),(2,-6,0),(0,4,0)],.65,CYAN)
+    elif f=='elmo':
+        for x,h in [(-19,2),(0,16),(19,8)]:
+            s.rod([(x,-25,0),(x,h,0)],.7,NAVY)
+            for j in range(7):s.rod([(x,h,0),(x+(j-3)*1.6,h+6,0),(x+(j-3)*2.1,h+11-abs(j-3),1)],.4,CYAN if j%2 else PURPLE)
+    elif f=='aurora':
+        for j in range(47):
+            x=-30+j*1.3;z=7*math.sin(j*.21);h=14+8*math.sin(j*.30)
+            s.rod([(x,-11+3*math.cos(j*.3),z),(x,4,z),(x,4+h,z)],.72,GREEN if j%4 else PURPLE)
+            s.rod([(x,-11,z),(x,-15,z)],.6,CYAN)
+    elif f=='rays':
+        s.ell((-18,19,0),(6,4,3),ORANGE)
+        for j in range(7):
+            x=-30+j*10;s.fin([(-17,17,0),(x,-27,2),(x+4,-27,2)],.4,GOLD if j%2 else ORANGE)
+        for x,y in [(-25,14),(-8,18),(7,12),(24,14)]:s.ell((x,y,-3),(12,4,5),NAVY)
+    elif f=='flash':
+        s.ell((0,-5,0),(15,5,4),ORANGE);s.rod([(-13,-1,3),(-5,1,3),(5,1,3),(13,-1,3)],1.3,rgb('#57E989'));layer(s,-13,54,16,3,NAVY)
+    elif f=='mirage':
+        for y,scale,c in [(0,1,BROWN),(14,.8,ORANGE),(-9,.55,BLUE)]:
+            s.block((-11,y,0),(8,13*scale,4),c);s.block((5,y+4*scale,0),(12,20*scale,5),c);s.block((18,y-2,0),(5,9*scale,4),c)
+        for y in [-16,-19]:s.rod([(-29,y,0),(29,y,0)],.7,CYAN)
+    elif f=='fogbow':
+        for k in range(5):loop(s,(0,-18,-k),29-k*.8,29-k*.8,1.3,WHITE,start=.07,end=math.pi-.07)
+        for x in [-24,-13,0,14,25]:s.ell((x,-20,1),(9,3.5,4),BLUE)
+    elif f=='venus':
+        for j,c in enumerate([NAVY,BLUE,PURPLE,RED,ORANGE]):
+            surface(s,lambda u,v,j=j:(-30+u*60,-15+j*3+5*math.sin(u*math.pi),-5+v*10),17,3,c)
+    elif f in ('tornado','waterspout','dustdevil'):
+        if f=='tornado':
+            for j in range(27):
+                y=-28+j*2;r=2+j*.38;loop(s,(math.sin(j*.09)*6,y,0),r,r,.95,NAVY if j%3 else BLUE,plane='xz')
+            for x in [-15,0,16]:s.ell((x,28,0),(17,5,9),NAVY)
+        elif f=='waterspout':
+            for j in range(30):
+                a=j*.44;r=3+j*.08;s.rod([(r*math.cos(a),-22+j*1.6,r*math.sin(a)),(r*math.cos(a+.5),-20+j*1.6,r*math.sin(a+.5))],1.2,CYAN)
+            for r in [7,13,20,28]:loop(s,(0,-25,0),r,r*.55,.65,BLUE,plane='xz')
+            s.ell((2,27,0),(21,4,9),WHITE)
+        else:
+            for j in range(76):
+                a=j*.42;y=-27+j*.72;r=4+8*j/76;s.ell((r*math.cos(a)+j*.08,y,r*math.sin(a)),(1.8,1.2,1.2),SAND if j%3 else ORANGE)
+            loop(s,(0,-28,0),24,13,1.5,BROWN,plane='xz')
+    elif f=='microburst':
+        s.ell((0,24,0),(24,5,12),NAVY)
+        for a in np.linspace(0,math.tau,15,endpoint=False):
+            s.rod([(0,20,0),(4*math.cos(a),0,4*math.sin(a)),(17*math.cos(a),-21,17*math.sin(a)),(29*math.cos(a),-23,29*math.sin(a))],.7,CYAN)
+    elif f=='gust':

```
