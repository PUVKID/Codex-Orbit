# Full comparison

[Index](README.md) · [Previous](part-051.md) · [Next](part-053.md)

```diff
+projector|G -12 -6 11 1 5 0 2 7 0.5 0.5 d;O 0 -7 14 6 0.5 g xy;R -9 13 2 9 13 2 0.5 w
+radio|G -15 -7 8 8 1 2 0 0.5 15 0.5 g;R 4 4 9 13 4 9 0.4 w;E 9 -6 10 1 1 0.5 g
+television|B -4 -12 13 23 1 1 g;G 13 -9 13 5 1 1 0 0.4 5 0.6 d;B -14 -17 0 5 6 7 d;B 14 -17 0 5 6 7 d
+game_controller|O -5 -1 8 2.8 0.4 g xy;O 5 -1 8 2.8 0.4 g xy;B 0 6 7 5 2 1 w
+desk_fan|O 0 7 2 11 0.5 w xy;O 0 7 2 6 0.5 w xy;E 0 7 3 3 3 1 g;B 0 -20 5 9 1 3 d
+ceiling_fan|O 0 4 0 7 0.5 g xz;C 0 -4 0 4 2 g;R 3 -1 0 3 -16 0 0.3 g;E 3 -17 0 1 1 1 g
+flashlight|O 0 18 0 9 0.5 g xz;O 0 -17 0 5 0.5 g xz;G -4 -5 4 5 1 2 0 0.5 9 0.5 w
+table_lamp|O 0 10 0 13 0.6 g xz;O 0 25 0 6 0.5 g xz;B 0 -23 6 7 1 2 d;R 0 -22 -5 5 -27 -13 0.5 d
+radiator|C 22 18 0 3 3 g;B 0 -18 -4 29 2 3 d;B 0 18 -4 29 2 3 d
+boiler|G -10 14 10 7 1 3.3 0 1 5 0.5 d;O 0 -4 11 5 0.4 g xy;B 0 -16 11 21 1 1 g
+air_conditioner|R -20 -7 9 20 -7 9 0.5 g;G -15 4 9 11 1 3 0 0.5 1 0.5 d;B 16 6 9 5 2 1 w
+dishwasher|B -14 -2 15 1 29 1 g;B 14 -2 15 1 29 1 g;G -7 16 15 5 1 3 0 1 1 0.5 w
+rice_cooker|O 0 9 0 16 0.6 g xz;B 0 -2 16 7 1 0.5 w;E 7 11 0 2 1 2 g
+waffle_iron|B 0 -1 12 23 1 1 g;B 11 13 -3 3 1 2 r;B 6 13 -3 3 1 2 w
+sandwich_press|B -14 -2 0 1 3 21 g;B 14 -2 0 1 3 21 g;B 10 13 -6 3 1 2 r
+electric_kettle|O 0 -21 0 13 0.5 g xz;B 5 -8 11 3 16 1 v;B -2 16 0 7 2 5 d
+induction_hob|B 0 -3 15 41 2 1 g;E 14 1 10 1 0.5 1 w;G -15 0 12 5 1 3 0 1 0.4 1 w
+electric_hotplate|O 0 3 0 10 0.5 g xz;B 0 -11 11 23 1 1 d;R 0 -7 -12 5 -15 -17 0.5 d
+electric_blanket_controller|B -5 -9 4 1 8 0.6 g;E 0 11 5 1.3 1.3 0.5 r;B 0 -3 4 9 1 0.6 w
+dehumidifier|G -8 12 11 9 1 2 0 0.5 6 0.5 w;B 0 -17 11 17 1 1 g;E 0 -18 0 9 1 5 d
+humidifier|O 0 -17 0 13 0.5 g xz;O 0 19 0 6 0.5 g xz;E 7 -7 11 2 2 0.7 g
+air_purifier|G -7 -3 14 8 1 2 0 0.5 23 0.5 d;O 0 19 0 12 0.5 g xz;E 0 21 0 1 0.5 1 w
+food_dehydrator|B 0 -16 14 17 4 1 d;B 0 -10 13 27 1 1 g;B 0 -3 13 27 1 1 g;B 0 4 13 27 1 1 g;B 0 11 13 27 1 1 g
+tie_clip|B 0 2 1 17 1 2 w;E 13 2 2 1 0.5 1 g
+book|R 15 -1 -18 15 -1 18 0.2 g;R 15 1 -18 15 1 18 0.2 g;B -16 0 -9 1 5 2 g;B -16 0 9 1 5 2 g
+"""
+_DETAIL_MAP.update({key:recipe for key,recipe in (row.split('|',1) for row in _APPLIANCE_DETAILS.strip().splitlines())})
+
+_VESSELS=set('frying_pan saucepan stockpot wok kettle teapot coffee_pot french_press colander strainer mortar_pestle pressure_cooker bundt_pan egg_cup butter_churn cheese_press samovar bamboo_steamer tagine bucket watering_can toilet urinal bathtub washbasin soap_dish beaker graduated_cylinder erlenmeyer_flask round_bottom_flask volumetric_flask separatory_funnel burette reagent_bottle crucible desiccator petri_dish funnel buchner_funnel ink_bottle'.split())
+_UPHOLSTERY=set('office_chair sofa bed bunk_bed crib chaise_longue ottoman baby_high_chair folding_cot hammock wheelchair baby_stroller dental_chair ambulance_stretcher hospital_bed'.split())
+_OPTICS=set('camera binoculars telescope microscope projector refractometer dental_mirror ophthalmoscope otoscope spectacles hand_mirror'.split())
+_LEATHER=set('suitcase backpack wallet coin_purse eyeglass_case baseball_glove rugby_ball football_helmet belt_buckle suspender_clip'.split())
+_BALLS=set('bowling_ball rugby_ball shot_put'.split())
+_PIPEWORK=set('faucet shower_head sink_trap bathtub_stop toilet_paper_holder towel_rack door_knob door_hinge stethoscope crutches walker'.split())
+_BOARDS=set('go_board backgammon_board mancala_board chinese_checkers_board tangram soma_cube connect_four pinball_machine foosball_table air_hockey_table billiard_table'.split())
+_AIRCRAFT=set('airplane glider helicopter rocket space_shuttle satellite space_station airship'.split())
+_WATERCRAFT=set('sailboat canoe submarine tugboat anchor ship_wheel propeller'.split())
+# Planned dimensions are preserved; small object-specific mounting attitudes
+# open up bowls, controls, cutting edges and reading surfaces in a rotating view.
+_POSE={
+'grip':(-.12,.08),'kitchen':(.08,-.12),'panel':(.04,-.08),
+'document':(.08,-.10),'furniture':(-.025,.10),'housecare':(.07,-.08),
+'accessory':(-.13,.09),'game':(.11,-.10),'sport':(-.14,.08),
+'vehicle':(.025,-.04),'architecture':(0,.06),'mechanism':(-.08,.10),
+'laboratory':(.06,-.08),'medical':(-.07,.08),'street':(.025,-.05)}
+
+_ATTITUDES={}
+def _attitude(roll,pitch,keys):
+    for key in keys.split():_ATTITUDES[key]=(roll,pitch)
+_attitude(-.30,.10,'hammer claw_hammer mallet ball_peen_hammer pickaxe axe adze')
+_attitude(.23,-.06,'screwdriver wood_chisel gimlet soldering_iron brace_drill hand_drill')
+_attitude(.32,.12,'pliers locking_pliers scissors bolt_cutter rivet_gun wire_stripper')
+_attitude(-.06,-.21,'handsaw hacksaw coping_saw wood_plane spokeshave tile_cutter')
+_attitude(.10,-.12,'adjustable_wrench pipe_wrench ratchet_socket_wrench hex_key pipe_cutter')
+_attitude(-.23,-.09,'shovel garden_fork rake hoe crowbar ladder stepladder')
+_attitude(.02,-.035,'spirit_level tape_measure vernier_caliper micrometer bench_vise c_clamp')
+_attitude(.16,-.18,'paint_roller paintbrush putty_knife trowel staple_gun caulking_gun power_drill wheelbarrow')
+_attitude(-.10,-.28,'frying_pan saucepan stockpot wok colander strainer pressure_cooker bundt_pan muffin_pan ice_cube_tray bamboo_steamer')
+_attitude(.09,-.12,'kettle teapot coffee_pot french_press coffee_grinder samovar tagine')
+_attitude(-.25,.13,'rolling_pin whisk ladle slotted_spatula grater corkscrew can_opener nutcracker_tool rotary_eggbeater pizza_cutter')
+_attitude(.29,-.06,'chopsticks spoon fork sugar_tongs peeler cleaver potato_masher kitchen_tongs skimmer fish_slice pasta_server pastry_wheel')
+_attitude(.02,-.30,'mortar_pestle egg_cup butter_dish toast_rack napkin_holder dish_rack salad_spinner')
+_attitude(-.09,.12,'meat_grinder citrus_press food_scale butter_churn cheese_press garlic_press mandoline_slicer')
+
+_ROLE_COLORS={
+'m':(.45,.49,.53),'d':(.018,.025,.033),'t':(.26,.105,.035),
+'w':(.78,.76,.68),'r':(.55,.035,.02),'b':(.025,.10,.37),
+'g':(.58,.35,.07),'v':(.18,.39,.43)}
+
+def _role(tint,color):
+    if np.allclose(tint,color,atol=1e-7):return 'a'
+    for role,c in _ROLE_COLORS.items():
+        if np.allclose(tint,c,atol=1e-6):return role
+    return 'a'
+
+def _box_loop(builder,lo,hi,c='m',plane='xy',inset=.08,r=.35):
+    center=(lo+hi)/2;span=hi-lo
+    if plane=='xy':
+        x=span[0]*(.5-inset);y=span[1]*(.5-inset);z=hi[2]+r*.5
+        pts=[(center[0]-x,center[1]-y,z),(center[0]+x,center[1]-y,z),(center[0]+x,center[1]+y,z),(center[0]-x,center[1]+y,z)]
+    else:
+        x=span[0]*(.5-inset);z=span[2]*(.5-inset);y=hi[1]+r*.5
+        pts=[(center[0]-x,y,center[2]-z),(center[0]+x,y,center[2]-z),(center[0]+x,y,center[2]+z),(center[0]-x,y,center[2]+z)]
+    if min(x,y if plane=='xy' else z)>.15:builder.add(builder.tube(pts,r,True,8),c=c)
+
+def _ellipse_loop(builder,lo,hi,c='m',plane='xz',r=.45):
+    center=(lo+hi)/2;span=(hi-lo)/2;pts=[]
+    for i in range(40):
+        a=i*math.tau/40
+        if plane=='xz':p=(center[0]+span[0]*math.cos(a),hi[1],center[2]+span[2]*math.sin(a))
+        elif plane=='xy':p=(center[0]+span[0]*math.cos(a),center[1]+span[1]*math.sin(a),center[2])
+        else:p=(center[0],center[1]+span[1]*math.cos(a),center[2]+span[2]*math.sin(a))
+        pts.append(p)
+    builder.add(builder.tube(pts,r,True,8),c=c)
+
+def _barrel_grip(v,axis):
+    """Rebuild contact sections as tapered, gently barrelled ergonomic grips."""
+    p=v[:,:3];n=v[:,3:];lo=p.min(0);hi=p.max(0);center=(lo+hi)/2;half=max((hi[axis]-lo[axis])/2,1e-3)
+    q=(p[:,axis]-center[axis])/half;s=.88+.14*(1-q*q);ds=-.28*q/half
+    others=[j for j in range(3) if j!=axis];old=p[:,others]-center[others]
+    corrected=n.copy();corrected[:,axis]-=np.sum(n[:,others]*old,axis=1)*ds/s
+    corrected[:,others]/=s[:,None];corrected/=np.linalg.norm(corrected,axis=1)[:,None]
+    p[:,others]=center[others]+old*s[:,None];v[:,3:]=corrected
+
+
+def _parse(builder,recipe):
+    for command in recipe.split(';'):
+        a=command.split();op=a[0]
+        if op in ('B','E'):
+            n=list(map(float,a[1:7]));getattr(builder,op)(n[:3],n[3:],a[7])
+        elif op=='R':
+            n=list(map(float,a[1:8]));builder.R(n[:3],n[3:6],n[6],a[8])
+        elif op=='O':
+            n=list(map(float,a[1:6]));builder.O(n[:3],n[3],n[4],a[6],a[7])
+        elif op=='C':
+            n=list(map(float,a[1:6]));builder.C(n[:3],n[3],n[4],a[6])
+        elif op=='G':
+            n=list(map(float,a[1:11]));builder.grid(n[:3],int(n[3]),int(n[4]),n[5:7],n[7:10],a[11])
+        else:raise ValueError(op)
+
+
+_WIRE=set('paperclip safety_pin crowbar hex_key coil_spring chain knitting_needle'.split())
+def _round(v):
+    return sum(len(np.unique(np.round(v[:,i],3)))>14 for i in range(3))>=2
+
+def _rim(builder,v,c='g',fraction=1.):
+    lo=v[:,:3].min(0);hi=v[:,:3].max(0);target=lo[1]+(hi[1]-lo[1])*fraction
+    distance=np.abs(v[:,1]-target);near=v[distance<=max(float(distance.min())+.01,(hi[1]-lo[1])*.025),:3]
+    a=near.min(0);z=near.max(0)
+    if min(z[0]-a[0],z[2]-a[2])>.7:
+        _ellipse_loop(builder,a,z,c,'xz',.35)
+
+def _joint(builder,v,c='g'):
+    lo=v[:,:3].min(0);hi=v[:,:3].max(0)
+    if _round(v):_rim(builder,v,c,.55)
+    else:_box_loop(builder,lo,hi,c,'xy',.06,.32)
+
+
+_REBUILT=set('airplane glider space_shuttle ceiling_fan'.split())
+def _rebuild(key,color,base_parts):
+    if key not in _REBUILT:return base_parts
+    b=_Builder(color)
+    matrix=np.array(((1,0,0),(0,0,-1),(0,1,0)),dtype=float)
+    if key in ('airplane','glider','space_shuttle'):
+        if key=='airplane':polygons=[[(-27,-6),(-5,-2),(-5,7),(-27,-1)],[(5,-2),(27,-6),(27,-1),(5,7)]];remove={1}
+        elif key=='glider':polygons=[[(-34,-2),(-5,-5),(-5,5),(-34,1)],[(5,-5),(34,-2),(34,1),(5,5)]];remove={1,5}
+        else:polygons=[[(-25,-18),(-5,-5),(-5,13),(-25,-15)],[(5,-5),(25,-18),(25,-15),(5,13)]];remove={1,len(base_parts)-1}
+        for polygon in polygons:
+            b.P(polygon,1.2 if key=='glider' else 1.8,'a')
+            vv=b.parts[-1][0][0];vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
+        return [part for i,part in enumerate(base_parts) if i not in remove]+b.parts
+    # Correct four real fan blades: each has a tapered planform and its own
+    # radial orientation, rather than four parallel rectangular blocks.
+    remove={3,5,7,9}
+    for i in range(4):
+        b.P([(5,-2),(29,-4),(31,3),(5,2)],1.2,'t');vv=b.parts[-1][0][0]
+        a=i*math.tau/4;c,s=math.cos(a),math.sin(a);yaw=np.array(((c,0,s),(0,1,0),(-s,0,c)))
+        vv[:,:3]=(vv[:,:3]@matrix.T)@yaw.T+(0,3,0);vv[:,3:]=(vv[:,3:]@matrix.T)@yaw.T
+    return [part for i,part in enumerate(base_parts) if i not in remove]+b.parts
+
+def geometry(spec,color,base_parts):
+    key=spec.key;base_parts=_rebuild(key,color,base_parts);finish,mode=_DESIGNS[key];swatches=tuple(_linear(c) for c in _FINISHES[finish]);body,secondary,trim,dark=swatches
+    parts=[];roles=[];bounds=[];changed=0
+    for (v,ix),tint,metal,rough in base_parts:
+        v=v.copy();ix=ix.copy();role=_role(tint,color);lo=v[:,:3].min(0);hi=v[:,:3].max(0);span=hi-lo;axis=int(span.argmax())
+        # Grip silhouettes are rebuilt per existing physical handle, never by key hash.
+        if role in ('d','t') and span[axis]>12 and span[axis]>max(span[j] for j in range(3) if j!=axis)*2.4 and mode not in ('architecture','game'):
+            _barrel_grip(v,axis);changed+=1
+        roles.append(role);bounds.append((lo,hi,span))
+        if role=='m':out=tuple(np.asarray(trim)*.4+np.asarray(secondary)*.25+np.asarray((.3,.34,.39))*.35);mm,rr=.92,.19
+        elif role=='g':out=trim;mm,rr=.84,.24
+        elif role=='d':out=dark;mm,rr=.01,.68
+        elif role=='v':out=tuple(np.asarray(secondary)*.55+np.asarray(body)*.2+np.asarray((.12,.23,.29))*.25);mm,rr=.22,.10
+        elif role=='w':out=secondary;mm,rr=.03,.29
+        elif role=='t':out=tuple(np.asarray(body)*.6+np.asarray(secondary)*.4);mm,rr=.02,.46
+        elif role=='r':out=body;mm,rr=.12,.32
+        elif role=='b':out=secondary;mm,rr=.18,.30
+        else:out=body;mm,rr=.14,.30
+        parts.append(((v,ix),out,mm,rr))
+    b=_Builder(color)
+    if key in _DETAIL_MAP:_parse(b,_DETAIL_MAP[key])
+    allv=np.vstack([p[0][0][:,:3] for p in parts]);lo=allv.min(0);hi=allv.max(0);span=hi-lo;center=(lo+hi)/2
+    primary=max(range(len(bounds)),key=lambda i:float(np.prod(bounds[i][2])))
+    plo,phi,pspan=bounds[primary];pc=(plo+phi)/2
+    # Rolled mouths, lens retaining rings, upholstery welt, stitched leather,
+    # casing joints and cast-metal ribs follow the REAL individual part bounds.
+    if key in _VESSELS:
+        if mode in ('laboratory','kitchen'):
+            # Find the actual top opening, rather than drawing a giant circle at
+            # the top of a spout or another accessory.
+            candidates=[i for i,r in enumerate(roles) if r in ('m','g','v','w','t','a') and bounds[i][2][0]>5 and bounds[i][2][2]>4]
+            i=max(candidates,key=lambda j:float(bounds[j][2][0]*bounds[j][2][2])) if candidates else primary
+            _rim(b,base_parts[i][0][0],'g',1.)
+        else:_rim(b,base_parts[primary][0][0],'m',1.)
+    elif key=='chain':
+        for y in (-22,-13,-4,5,14,23):b.E((0,y+5.8,0),(1.7,1.2,1.7),'g')
+    elif key=='coil_spring':
+        b.O((0,-25,0),10,1.5,'g','xz');b.O((0,25,0),10,1.5,'g','xz')
+    elif key in _WIRE:
+        pass
+    elif key in _OPTICS:
+        candidates=[i for i,r in enumerate(roles) if r=='v']
+        for i in candidates or [primary]:
+            a,z,s=bounds[i];plane=('yz','xz','xy')[int(s.argmin())];_ellipse_loop(b,a,z,'g',plane,.5)
+    elif key in _UPHOLSTERY:
+        for i,r in enumerate(roles):
+            a,z,s=bounds[i]
+            if r in ('a','d','w','t','b') and s[0]>9 and s[2]>7 and s[1]<s[0]:
+                if _round(base_parts[i][0][0]):
+                    aa=a.copy();zz=z.copy();aa[1]=zz[1]=(a[1]+z[1])/2;_ellipse_loop(b,aa,zz,'w','xz',.4)
+                else:_box_loop(b,a,z,'w','xz',.06,.4)
+    elif key in _LEATHER:
+        if _round(base_parts[primary][0][0]):
+            _ellipse_loop(b,plo,phi,'w','xy',.3)
+            for a in np.linspace(0,math.tau,16,endpoint=False):
+                p=pc+np.array((pspan[0]*.47*math.cos(a),pspan[1]*.47*math.sin(a),.5));q=pc+np.array((pspan[0]*.45*math.cos(a),pspan[1]*.45*math.sin(a),.5));b.R(p,q,.15,'g')
+        else:
+            _box_loop(b,plo,phi,'w','xy',.08,.35)
+            for x in np.linspace(plo[0]+2,phi[0]-2,9):b.R((x,phi[1]-2,phi[2]+.3),(x+.5,phi[1]-3,phi[2]+.3),.17,'g')
+    elif key in _PIPEWORK:
+        for i,r in enumerate(roles):
+            a,z,s=bounds[i]
+            if s.max()>6 and s.min()>1 and r in ('m','g','w'):_ellipse_loop(b,a,z,'g',('yz','xz','xy')[int(s.argmin())],.3)
+    elif key in _BALLS:
+        _ellipse_loop(b,plo,phi,'w','xy',.25);_ellipse_loop(b,plo,phi,'g','xz',.25)
+    elif key in _BOARDS:
+        _box_loop(b,plo,phi,'g','xz',.025,.5)
+    elif key in set('bicycle unicycle kick_scooter tricycle tandem_bicycle recumbent_bicycle rickshaw'.split()):
+        for i,r in enumerate(roles):
+            a,z,ss=bounds[i]
+            if r=='d' and ss[0]>4 and ss[1]>4 and ss[2]<min(ss[0],ss[1])*.7:
+                _ellipse_loop(b,a,z,'m','xy',.35);pp=(a+z)/2
+                b.E((pp[0]+ss[0]*.28,pp[1],z[2]+.3),(1.5,.65,.3),'g');b.E((pp[0]-ss[0]*.28,pp[1],z[2]+.3),(1.5,.65,.3),'w')
+    elif key=='dog_sled':
+        b.R((-20,-19,-11),(25,-19,-11),.5,'m');b.R((-20,-19,11),(25,-19,11),.5,'m')
+    elif mode=='vehicle':
+        if key in _AIRCRAFT:
+            for z in (-.25,.25):b.R((center[0]-.2*span[0],center[1],center[2]+z*span[2]),(center[0]+.2*span[0],center[1],center[2]+z*span[2]),.4,'g')
+            _ellipse_loop(b,plo,phi,'m','xz',.4)
+        elif key in _WATERCRAFT:
+            _ellipse_loop(b,plo,phi,'g','xz',.5)
+            b.R((center[0]-.3*span[0],lo[1]+span[1]*.25,hi[2]),(center[0]+.3*span[0],lo[1]+span[1]*.25,hi[2]),.5,'w')
+        else:
+            for i,r in enumerate(roles):
+                a,z,s=bounds[i]
+                if r=='d' and s[0]>4 and s[1]>4 and s[2]<min(s[0],s[1])*.7:_ellipse_loop(b,a,z,'m','xy',.4)
+            # Safety lighting and bumper form use the actual front/rear envelope.
+            for z in (-.3,.3):b.E((hi[0]-.5,lo[1]+span[1]*.35,center[2]+z*span[2]),(.8,1.3,1.8),'w');b.E((lo[0]+.5,lo[1]+span[1]*.35,center[2]+z*span[2]),(.7,1.2,1.5),'r')
+    elif mode=='architecture':
+        for i,r in enumerate(roles):
+            a,z,s=bounds[i]
+            if not _round(base_parts[i][0][0]) and s[0]>12 and s[1]>15 and s[2]>5:
+                b.R((a[0],a[1]+s[1]*.35,z[2]+.25),(z[0],a[1]+s[1]*.35,z[2]+.25),.28,'g');b.R((a[0],a[1]+s[1]*.7,z[2]+.25),(z[0],a[1]+s[1]*.7,z[2]+.25),.28,'g')
+        _rim(b,base_parts[primary][0][0],'m',.65) if _round(base_parts[primary][0][0]) else _box_loop(b,plo,phi,'m','xz',.015,.45)
+    elif mode in ('panel','document','medical','street'):
+        _joint(b,base_parts[primary][0][0],'g')
+        # Deliberately visible, dimensional corner fixings: tailored to the real panel.
+        for x in (plo[0]+pspan[0]*.12,phi[0]-pspan[0]*.12):
+            for y in (plo[1]+pspan[1]*.12,phi[1]-pspan[1]*.12):
+                if not _round(base_parts[primary][0][0]) and pspan[0]>8 and pspan[1]>8:b.E((x,y,phi[2]+.35),(.55,.55,.35),'m')
+    elif mode=='furniture':
+        # Mortise pins and a shaped edge belong to the existing boards, not a
+        # repeated replacement furniture body.
+        for i,r in enumerate(roles):
+            a,z,s=bounds[i]
+            if s[0]>10 and s[0]>s[1]*2 and s[2]>3:
+                b.R((a[0]+1,z[1]+.25,a[2]+1),(z[0]-1,z[1]+.25,a[2]+1),.35,'g')
+                for x in (a[0]+2,z[0]-2):b.E((x,z[1]+.4,(a[2]+z[2])/2),(.65,.35,.65),'m')
+    elif mode=='laboratory':
+        _box_loop(b,plo,phi,'g','xy',.10,.3)
+        if pspan[1]>12:
+            for y in np.linspace(plo[1]+2,phi[1]-2,7):b.R((phi[0]-3,y,phi[2]+.3),(phi[0]-.5,y,phi[2]+.3),.17,'w')
+    elif mode=='mechanism':
+        _ellipse_loop(b,plo,phi,'m',('yz','xz','xy')[int(pspan.argmin())],.45) if pspan.min()<pspan.max()*.35 else _rim(b,base_parts[primary][0][0],'m',.55)
+        if key not in ('coil_spring','chain','prism','horseshoe_magnet'):
+            for x in (-.28,.28):b.E((pc[0]+x*pspan[0],pc[1],phi[2]+.5),(.8,.8,.4),'g')
+    elif mode=='grip':
+        # Most tools also have individually authored hardware above.
+        if key not in _DETAIL_MAP:_ellipse_loop(b,plo,phi,'g',('yz','xz','xy')[int(pspan.argmin())],.4)
+    elif mode in ('accessory','sport','housecare','game','kitchen'):
+        if mode=='game' and key.startswith('chess_'):_ellipse_loop(b,plo,phi,'g','xz',.4)
+        else:_joint(b,base_parts[primary][0][0],'g')
+    # Every open solid rod receives proper dimensional end ferrules. This also
+    # corrects the visibly open cut ends of the original surface-tube rods.
+    for (v,ix),tint,metal,rough in base_parts:
+        if len(v)%10==0 and len(ix)==6*(len(v)-10):
+            first=v[:10,:3];last=v[-10:,:3];p=first.mean(0);q=last.mean(0)
+            r=float(np.linalg.norm(first-p,axis=1).mean())
+            if .25<r<3.5 and np.linalg.norm(q-p)>r*3:
+                b.E(p,(r,r,r),'m');b.E(q,(r,r,r),'m')
+    # Added parts pass through the SAME semantic finish map, preserving rubber,
+    # glass and machined-metal roughness instead of coating the whole sculpture.
+    for mesh,tint,metal,rough in b.parts:
+        role=_role(tint,color)
+        if role=='m':tint=tuple(np.asarray(trim)*.5+np.asarray((.3,.34,.39))*.5);metal,rough=.92,.2
+        elif role=='g':tint=trim;metal,rough=.8,.24
+        elif role=='w':tint=secondary;metal,rough=.04,.32
+        elif role=='d':tint=dark;metal,rough=.01,.67
+        elif role=='r':tint=body;metal,rough=.12,.31
+        elif role=='v':tint=secondary;metal,rough=.25,.10
+        else:tint=body;metal,rough=.1,.35
+        parts.append((mesh,tint,metal,rough))
+    # Small mounting inclinations reveal functional faces in 360-degree rotation.
+    roll,pitch=_POSE[mode]
+    if key in _VESSELS:roll,pitch=.04,-.16
+    if key in _BOARDS:roll,pitch=.02,-.23
+    if key in _ATTITUDES:roll,pitch=_ATTITUDES[key]
+    cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch)
+    rz=np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)));rx=np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)));matrix=rx@rz
+    result=[]
+    for (v,ix),tint,metal,rough in parts:
+        v=v.copy();v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T
+        result.append(((v,ix),tint,metal,rough))
+    return result
+# GPU review correction: large-area, explicitly authored 96px tool designs.
+# These rebuild the actual working head and contact surfaces, rather than adding
+# tiny coloured end caps to the old beige/silver line silhouettes.
+_TOOL_STYLES=r'''
+hammer|#F16B4C|#55D5C3|#FFE49B|-0.26|0.08
+claw_hammer|#3869E8|#FFB757|#D2F4E7|0.23|-0.08
+mallet|#52CDB5|#C46AF0|#FFE4A1|-0.08|-0.15
+screwdriver|#AC5CE8|#F6BD43|#EBDFFA|0.27|-0.06
+adjustable_wrench|#12BEB4|#FF8057|#D9F1E7|-0.12|0.12
+pipe_wrench|#EC5576|#57CBBE|#FFE3B8|0.18|-0.05
+pliers|#F36BA1|#45C9CF|#FFF1A6|-0.22|-0.12
+locking_pliers|#EFBF34|#7654D8|#E0F3EB|0.17|0.12
+scissors|#29B8C9|#FF9266|#FFF0B3|-0.19|-0.05
+handsaw|#FF8355|#436BE0|#F1E9C9|-0.08|-0.15
+hacksaw|#9455E3|#2AD6B6|#FFE9B6|0.15|-0.10
+axe|#FA9239|#27C9AB|#F5DEB0|-0.30|0.11
+pickaxe|#E45CAE|#F7C638|#E8F4C8|0.14|-0.05
+shovel|#26C5B4|#9565E5|#FFE3A4|-0.20|0.19
+garden_fork|#EFC52D|#F46384|#D5F2D8|0.19|0.12
+rake|#F26499|#4CCFBB|#FFF0AA|-0.16|0.26
+hoe|#7989F0|#FFB43B|#C8F5DE|0.24|0.49
+crowbar|#3976EA|#FF8249|#E5F3D9|0.31|0.12
+spirit_level|#F3C82A|#315DE1|#DCFFF1|0.04|-0.16
+tape_measure|#D65ABB|#4FD6BD|#FFF099|-0.11|0.08
+vernier_caliper|#33BE9A|#FF9E53|#DFEEFF|0.48|0.07
+micrometer|#F17486|#7264DB|#FFF3C7|-0.06|-0.14
+hand_drill|#F38A35|#4D77D9|#FFF0A3|0.25|-0.09
+power_drill|#E9674B|#23BFC2|#FFF0A4|-0.13|0.11
+soldering_iron|#3D86E9|#FFA443|#D7F7E7|0.32|-0.12
+bench_vise|#E25A70|#54C8BE|#FCE8AC|0.02|-0.17
+c_clamp|#DFCC30|#875BE2|#E6F8D5|-0.11|0.13
+paint_roller|#36BFC7|#F2C63E|#F7D8EA|0.22|-0.10
+paintbrush|#F58B61|#426FE2|#FFF0AB|-0.25|0.10
+putty_knife|#BD5CCA|#43CDB5|#FFE6B1|0.19|-0.12
+trowel|#9ACF3B|#F66E86|#E3F1FF|-0.04|0.24
+staple_gun|#4EA8E1|#F68A4D|#EAF4C8|0.08|-0.16
+caulking_gun|#E9AC35|#A365D4|#D8F4E1|-0.12|0.15
+wheelbarrow|#F17A53|#44BEB9|#EEE4B4|0.07|-0.13
+ladder|#E6BF31|#4D79D4|#DEF5D8|-0.15|0.17
+stepladder|#3ABBA9|#D36AA1|#FFE8B5|0.14|-0.16
+ball_peen_hammer|#EF7E49|#4F90D6|#E8F5CE|0.16|-0.08
+adze|#5879DB|#F2AF3C|#D4F4E3|-0.27|0.12
+wood_plane|#27BBA9|#DE748C|#F8E1AD|0.08|-0.25
+spokeshave|#B36ACF|#F1BA42|#DFEFC3|-0.04|-0.19
+wood_chisel|#F2A134|#37BFB7|#ECE4FF|0.30|-0.08
+gimlet|#D867B1|#5793DF|#FFF0AD|-0.29|0.10
+coping_saw|#23B8C7|#F28451|#F1DFB4|0.12|-0.13
+brace_drill|#D29B32|#8C67DA|#D8F5EA|-0.11|0.17
+bolt_cutter|#E36C57|#4CBBB7|#FFE9AA|0.18|-0.10
+rivet_gun|#9D65D6|#F4B53C|#D8F3DA|-0.13|0.09
+wire_stripper|#4F8BDD|#ED799B|#FFF0B1|0.23|-0.06
+ratchet_socket_wrench|#30BCA4|#F59B4A|#EDE5FF|-0.22|0.11
+hex_key|#DE6E99|#4EBAC7|#F6E8AD|0.31|-0.08
+pipe_cutter|#F0B832|#696FD4|#D7F5E3|-0.10|-0.16
+tile_cutter|#D96C86|#42B8B0|#F4E5B1|0.04|-0.24
+'''
+_TOOL_ROWS=[r.split('|') for r in _TOOL_STYLES.strip().splitlines()]
+_TOOL_COLORS={r[0]:r[1:4] for r in _TOOL_ROWS}
+_TOOL_POSES={r[0]:(float(r[4]),float(r[5])) for r in _TOOL_ROWS}
+COLORS.update({key:colors[0] for key,colors in _TOOL_COLORS.items()})
+_TOOL_REBUILD=r'''
+hammer|B 0 -5 0 6 25 6 a;E 0 -17 0 4 3 4 r;B 0 10 0 24 9 9 m;B -12 10 0 3 11 11 d;B 12 10 0 3 11 11 m;B 0 -4 3.2 3 15 1 r
+claw_hammer|B 0 -5 0 6 25 6 a;E 0 -17 0 4 3 4 r;B -5 10 0 15 10 10 m;B -13 10 0 4 12 12 m;R 2 12 -2 13 9 -2 2.2 m;R 13 9 -2 15 5 -2 1.5 m;R 2 12 2 13 9 2 2.2 m;R 13 9 2 15 5 2 1.5 m;B 0 -4 3.2 3 15 1 r
+mallet|B 0 -8 0 7 23 7 a;B 0 9 0 28 14 13 a;B -14 9 0 3 14 13 t;B 14 9 0 3 14 13 t;B 0 -7 4 3 14 1 r;E 0 -20 0 4 2 4 r
+screwdriver|E 0 -8 0 6 13 5 a;B 0 -10 0 9 17 8 a;C 0 4 0 5 3 r;R 0 5 0 0 22 0 1.7 m;B 0 24 0 5 5 1 m;G -3 -12 5 3 1 3 0 1 11 1 r
+adjustable_wrench|B 0 -10 0 8 21 6 a;B 0 2 0 10 7 7 a;B -8 12 0 6 19 7 m;B 0 21 0 20 5 7 m;B 8 11 0 6 11 7 m;B 0 6 0 13 7 8 a;C 1 7 0 3 6 g;B 0 -10 3.5 4 13 1 r
+pipe_wrench|B 0 -9 0 8 25 7 a;B -8 12 0 6 21 8 a;B 0 22 0 22 6 8 a;B 8 10 0 6 13 8 m;B 0 3 0 13 7 8 a;G -6 19 5 7 1 2 0 1 3 1 d;G 4 13 5 3 1 2 0 1 4 1 d;B 0 -10 4 4 15 1 r
+pliers|R -7 -17 0 -3 2 0 3 a;R 7 -17 0 3 2 0 3 a;E -8 -18 0 4 3 4 r;E 8 -18 0 4 3 4 r;B 0 3 0 11 8 6 m;R -3 6 0 -7 17 0 2.3 m;R 3 6 0 7 17 0 2.3 m;R -7 17 0 -3 21 0 2 m;R 7 17 0 3 21 0 2 m;E 0 3 4 3 3 1 g
+locking_pliers|R -8 -19 0 -3 0 0 3 a;R 8 -19 0 3 0 0 3 a;B 0 4 0 13 9 7 m;R -4 6 0 -8 17 0 2.5 m;R 4 6 0 8 17 0 2.5 m;R -8 17 0 -3 21 0 2 m;R 8 17 0 3 21 0 2 m;R -5 -10 3 5 -4 3 1.2 r;C 8 -21 0 2.5 5 g;E 0 4 4 3 3 1 g
+scissors|O -8 -12 0 6.8 2.5 a xy;O 8 -12 0 6.8 2.5 r xy;R -7 -6 0 7 21 0 1.8 m;R 7 -6 0 -7 21 0 1.8 m;E 0 3 2 3 3 1 g
+handsaw|P -22,-8/10,-8/17,2/-19,9 2 m;O 18 1 0 8 3 a xy;B 19 1 0 3 15 5 a;G -21 -9 0 14 1 2.5 0 1 2.5 2 m;B -4 5 1.3 21 3 0.5 r;E 18 1 3 2 2 1 g
+hacksaw|R -20 -8 0 -19 15 0 3 a;R -19 15 0 15 15 0 3 a;R 15 15 0 19 -8 0 3 a;R -20 -8 0 19 -8 0 0.8 m;B 20 -9 0 8 19 8 r;G -18 -9 0 18 1 2 0 0.7 1.5 1 m;B 20 -9 4.5 3 11 1 w
+axe|B 0 -7 0 7 25 7 a;P -4,17/11,23/18,0/-4,8 6 m;R 17 1 3 12 21 3 0.6 g;B 0 -9 4 3 15 1 r;E 0 -21 0 4 2 4 r
+pickaxe|B 0 -7 0 7 25 7 a;R -22 5 0 -12 13 0 3 m;R -12 13 0 0 17 0 3.5 m;R 0 17 0 13 12 0 3.5 m;R 13 12 0 23 5 0 2 m;B 0 -8 4 3 15 1 r
+shovel|R 0 -1 0 0 15 0 2.4 a;O 0 20 0 6 2 r xy;P -10,-1/10,-1/11,-13/0,-24/-11,-13 4 a;R -10 -13 2 0 -23 2 1 m;R 0 -23 2 10 -13 2 1 m;R 0 -2 3 0 -17 3 0.8 r
+garden_fork|R 0 -1 0 0 15 0 2.5 a;O 0 20 0 6 2 r xy;B 0 -5 0 23 6 6 a;R -10 -7 0 -10 -23 0 1.8 m;R -3 -7 0 -3 -23 0 1.8 m;R 3 -7 0 3 -23 0 1.8 m;R 10 -7 0 10 -23 0 1.8 m;B 0 8 3 3 9 1 r
+rake|R 0 -3 0 0 22 0 2.7 a;B 0 -6 0 34 6 6 a;G -15 -13 2 9 1 3.75 0 2 11 3 m;B 0 10 3 4 13 1 r;E 0 24 0 3.2 2 3.2 r
+hoe|R 0 -2 0 0 25 0 3 a;R 0 -2 0 0 -10 7 2.2 m;B 0 -13 9 28 4 19 a;B 0 -13 19 28 3 2 m;B 0 10 3.5 4 15 1 r
+crowbar|R 3 24 0 -2 18 0 3 m;R -2 18 0 -2 -11 0 3 a;R -2 -11 0 -7 -19 0 3 a;R -7 -19 0 -16 -20 0 2.5 m;B -2 3 3 4 17 1 r;B -16 -20 0 7 3 5 m
+spirit_level|B 0 0 0 45 12 9 a;B -22 0 0 4 13 10 r;B 22 0 0 4 13 10 r;E -13 0 5 5 3.2 1 d;E 0 0 5 5 3.2 1 d;E 13 0 5 5 3.2 1 d;E -13 0 6 3.8 2 0.5 v;E 0 0 6 3.8 2 0.5 v;E 13 0 6 3.8 2 0.5 v;B 0 5 4.5 31 1 1 w
+tape_measure|B -4 0 0 24 26 13 a;B -4 0 7 16 18 2 r;O -4 0 8 5.5 1 d xy;B 14 -10 0 23 2 7 w;B 26 -8 0 3 6 9 m;G 6 -8 4 9 1 2 0 0.7 2 0.5 d;B -13 -11 0 5 5 14 d
+vernier_caliper|B 0 0 0 45 6 5 a;B -18 11 0 6 23 6 a;B -12 -7 0 5 12 6 m;B 4 5 0 13 11 8 a;B 10 14 0 6 21 6 m;B 9 -8 0 5 13 6 m;G -19 2 3 21 1 2 0 0.4 2 0.6 w;B 2 5 5 6 5 1 r
+micrometer|R -3 13 0 -16 13 0 4 a;R -16 13 0 -23 3 0 4 a;R -23 3 0 -21 -12 0 4 a;R -21 -12 0 -10 -18 0 4 a;R -10 -18 0 4 -15 0 4 a;R 4 -15 0 10 -8 0 4 a;R -3 13 0 25 13 0 2.3 m;R 14 13 0 24 13 0 4.5 r;O 14 13 0 4.5 0.7 g yz;B -20 -1 4 4 12 1 w
+hand_drill|O -3 1 0 13 2.5 a xy;R -15 1 0 9 1 0 1.1 m;R -3 -11 0 -3 13 0 1.1 m;R -3 -21 0 -3 18 0 2.2 m;E -3 24 0 8 4 7 r;B -3 -15 0 6 9 6 d;R 10 1 0 19 1 0 1.7 m;B 20 1 0 6 13 6 a;E -3 1 3 3 3 1 g
+power_drill|B 0 9 0 28 15 13 a;B 4 -8 0 10 23 10 r;B 5 -22 0 21 6 14 a;R -15 9 0 -27 9 0 2 m;R -12 9 0 -18 9 0 4.5 d;G -9 12 7 6 1 3 0 1 5 1 d;B 7 -7 6 4 11 1 w
+soldering_iron|E 0 -10 0 6 13 5 a;B 0 -11 0 9 19 8 a;C 0 3 0 6 4 r;R 0 5 0 0 19 0 2.2 m;R 0 19 0 0 26 0 1 m;R 0 -23 0 7 -28 0 1.2 d;R 7 -28 0 18 -24 0 1.2 d;B 0 -10 5 3 11 1 w
+bench_vise|B 0 -17 0 31 6 23 a;B 0 -6 0 18 20 15 a;B -12 7 0 9 17 23 a;B 10 7 0 9 17 23 a;B -12 16 0 9 3 25 m;B 10 16 0 9 3 25 m;R -18 -3 0 25 -3 0 2.8 m;R 25 -13 0 25 8 0 1.8 r;E 25 -13 0 2.6 2.6 2.6 r;E 25 8 0 2.6 2.6 2.6 r;B 0 -11 8 11 3 1 r
+c_clamp|P 11,21/-10,21/-21,10/-21,-13/-9,-22/11,-22/11,-13/-7,-13/-12,-8/-12,7/-6,13/11,13 8 a;R 10 -29 0 10 10 0 2 m;B 10 10 0 12 4 12 m;R 1 -27 0 20 -27 0 1.7 r;B -17 -1 5 5 11 1 w
+paint_roller|B 0 -17 0 9 19 8 r;R 0 -7 0 0 3 0 1.8 m;R 0 3 0 -15 3 0 1.8 m;R -15 3 0 -15 17 0 1.8 m;R -15 17 0 15 17 0 1.8 m;B 0 17 0 31 13 13 a;B 0 -17 4.5 4 11 1 w;O -15 17 0 6 0.5 w yz;O 15 17 0 6 0.5 w yz
+paintbrush|B 0 -12 0 9 22 6 a;B 0 2 0 17 7 7 m;B 0 15 0 17 19 6 w;B 0 21 0 17 7 6 r;G -7 13 4 8 1 2 0 0.4 17 0.6 r;B 0 -12 3.7 4 13 1 r
+putty_knife|B 0 -14 0 9 21 7 a;P -3,-4/3,-4/13,19/-13,19 2.5 m;R -12 19 2 12 19 2 0.6 g;B 0 -14 4 4 13 1 r;B 0 -4 0 11 3 8 r
+trowel|P -20,-9/0,21/20,-9 3 m;R 0 1 1 0 1 11 2 m;B 0 1 15 23 8 8 a;B 0 1 19.5 13 3 1 r;E -9 1 15 2 4 4 r;E 9 1 15 2 4 4 r
+staple_gun|P -18,-13/14,-13/14,14/-16,14/-16,5/3,5/3,-3/-18,-3 11 a;R -13 16 0 15 22 0 3 r;B -15 -12 0 7 4 12 m;G -12 12 6 7 1 4 0 1 1 0.8 w
+caulking_gun|B 0 8 0 37 13 13 a;B 12 -9 0 8 25 8 r;R -26 8 0 20 8 0 2 m;P -30,6/-19,13/-19,4 5 w;R 20 8 0 25 16 0 1.5 m;B 0 8 7 21 5 1 w
+wheelbarrow|E 0 0 0 19 10 13 a;E 0 7 0 16 3 10 r;O -22 -13 0 9 2.5 d xy;E -22 -13 0 3 3 3 m;R -20 -7 -10 28 6 -10 2 m;R -20 -7 10 28 6 10 2 m;B 25 6 -10 11 5 5 r;B 25 6 10 11 5 5 r;R 5 -7 -9 10 -23 -9 2 a;R 5 -7 9 10 -23 9 2 a
+ladder|B -11 0 0 5 51 7 a;B 11 0 0 5 51 7 a;G 0 -20 0 1 6 0 8 22 3.5 5 r;B -11 -26 0 7 4 9 d;B 11 -26 0 7 4 9 d;B 0 27 0 27 3 7 r
+stepladder|R -12 -26 9 -12 25 0 2.7 a;R 12 -26 9 12 25 0 2.7 a;R -12 25 0 -12 -26 -20 2.7 a;R 12 25 0 12 -26 -20 2.7 a;B 0 25 0 29 6 15 r;G 0 -19 6 1 5 0 9 25 3 11 w;R -12 0 7 -12 -5 -13 1.5 m;R 12 0 7 12 -5 -13 1.5 m
+ball_peen_hammer|B 0 -6 0 7 25 7 a;B -5 10 0 16 10 10 m;E 9 10 0 6 6 6 m;B 0 -6 4 3 15 1 r;E 0 -20 0 4 2 4 r
+adze|B 0 -6 0 7 25 7 a;B 0 13 -3 9 9 13 m;P -11,5/11,5/12,-6/-12,-6 3 m;R -11 -6 2 11 -6 2 0.7 g;B 0 -7 4 3 15 1 r
+wood_plane|B 0 -7 0 43 13 19 a;B 0 -14 0 45 2 20 m;B 1 7 0 7 19 15 m;O -13 7 0 8 2.8 r xy;E 15 5 0 5 8 5 r;B 0 -1 10 25 3 1 w;E 1 9 8 3 3 1 g
+spokeshave|B 0 0 0 21 11 13 a;R -10 0 0 -28 1 0 3.5 r;R 10 0 0 28 1 0 3.5 r;B 0 -6 4 17 3 9 m;E -6 8 0 3 2 3 g;E 6 8 0 3 2 3 g;B 0 1 7 9 3 1 w
+wood_chisel|E 0 -12 0 5.5 13 5 a;B 0 -12 0 9 19 8 a;C 0 2 0 5 4 r;B 0 15 0 13 23 3 m;B 0 27 0 14 2 2 m;B 0 -12 5 3 13 1 w
+gimlet|R 0 -28 0 0 9 0 1.8 m;R -15 14 0 15 14 0 4.5 a;E -16 14 0 3 5 5 r;E 16 14 0 3 5 5 r;O 0 -7 0 3 0.7 g xz;O 0 -13 0 2.6 0.7 g xz;O 0 -19 0 2.2 0.7 g xz
+coping_saw|R -18 -10 0 -18 19 0 2.4 a;R -18 19 0 18 19 0 2.4 a;R 18 19 0 18 -10 0 2.4 a;R -18 -10 0 18 -10 0 0.7 m;B -18 -22 0 9 21 8 r;B -18 -22 4.5 3 13 1 w
+brace_drill|R 0 -27 0 0 -10 0 2 m;R 0 -10 0 15 -1 0 2.5 m;R 15 -1 0 15 15 0 4 a;R 15 15 0 0 23 0 2.5 m;E 0 28 0 8 4 8 r;B 15 7 4.5 4 11 1 w;C 0 -17 0 4 7 d
+bolt_cutter|R -3 3 0 -14 -26 0 3.5 a;R 3 3 0 14 -26 0 3.5 a;B 0 8 0 15 11 9 m;R -6 10 0 -9 21 0 3 m;R 6 10 0 9 21 0 3 m;R -9 21 0 -2 25 0 2 m;R 9 21 0 2 25 0 2 m;E 0 8 5 3 3 1 g;B -13 -20 3 4 9 1 r;B 13 -20 3 4 9 1 r
+rivet_gun|B 0 12 0 23 11 13 a;R -6 7 0 -13 -23 0 3.5 a;R 6 7 0 13 -23 0 3.5 r;R 0 17 0 0 28 0 2.5 m;E 0 7 7 3 3 1 g;B 0 13 7 11 3 1 w
+wire_stripper|R -4 1 0 -11 -22 0 3.5 a;R 4 1 0 11 -22 0 3.5 r;B -5 13 0 6 23 5 m;B 5 13 0 6 23 5 m;O 0 14 3 3 0.7 d xy;E 0 3 4 3 3 1 g;B -10 -14 3 3 9 1 w
+ratchet_socket_wrench|B 0 -10 0 8 27 7 a;R 0 3 0 0 12 0 3 m;O 0 18 0 10 3 m xy;E 0 18 0 7 7 2.5 r;E 0 18 3 3 3 1 g;B 0 -10 4 4 17 1 r
+hex_key|R -11 -25 0 -11 20 0 3 a;R -11 20 0 19 20 0 3 a;R -11 -25 0 -11 -19 0 3 m;R 14 20 0 21 20 0 3 m;B -11 0 3 3 17 1 r
+pipe_cutter|P 11,20/-12,20/-22,10/-22,-16/12,-16/12,-8/-10,-8/-10,11/11,11 9 a;R 8 -28 0 8 11 0 2 m;O 8 13 0 6 2 m xy;B 8 -27 0 21 6 11 r;G 0 -27 6 7 1 2.5 0 1 3 1 w
+tile_cutter|B 0 -16 0 49 7 27 a;R -22 -9 -8 22 -9 -8 1.8 m;R -22 -9 8 22 -9 8 1.8 m;B 0 -8 0 11 8 23 r;R 0 -3 0 -13 26 0 2.5 m;B -13 26 0 8 13 8 r;O 0 -11 0 4 1.4 m yz;B 0 -12 14 35 2 1 w
+'''
+_TOOL_RECIPES={key:recipe for key,recipe in (row.split('|',1) for row in _TOOL_REBUILD.strip().splitlines() if row.strip())}
+assert set(_TOOL_RECIPES)==set(_TOOL_COLORS)
+_PRE_TOOL_GEOMETRY=geometry
+
+
+def _tool_prism(builder,points,depth,color):
+    # Ear clipping preserves real C/U-shaped voids; triangle fans would fill
+    # the clamp throat and staple-gun handle with erroneous overlapping faces.
+    points=np.asarray(points,dtype=float)
+    signed=sum(points[i,0]*points[(i+1)%len(points),1]-points[(i+1)%len(points),0]*points[i,1] for i in range(len(points)))
+    if signed<0:points=points[::-1]
+    remaining=list(range(len(points)));triangles=[]
+    def cross(a,b):return a[0]*b[1]-a[1]*b[0]
+    while len(remaining)>3:
+        found=False
+        for j,ib in enumerate(remaining):
+            ia=remaining[j-1];ic=remaining[(j+1)%len(remaining)];a,b,c=points[[ia,ib,ic]]
+            if cross(b-a,c-b)<=1e-8:continue
+            inside=False
+            for ip in remaining:
+                if ip in (ia,ib,ic):continue
+                p=points[ip]
+                if min(cross(b-a,p-a),cross(c-b,p-b),cross(a-c,p-c))>=-1e-8:inside=True;break
+            if inside:continue
+            triangles.append((ia,ib,ic));remaining.pop(j);found=True;break
+        if not found:raise ValueError('Invalid tool silhouette polygon')
+    triangles.append(tuple(remaining))
+    vertices=[];indices=[]
+    for z,sign in ((-depth/2,-1),(depth/2,1)):
+        start=len(vertices)
+        vertices.extend((x,y,z,0,0,sign) for x,y in points)
+        for a,b,c in triangles:indices.extend((start+a,start+b,start+c) if sign==1 else (start+a,start+c,start+b))
+    for j,a in enumerate(points):
+        b=points[(j+1)%len(points)];n=np.array((b[1]-a[1],a[0]-b[0],0.));n/=np.linalg.norm(n);start=len(vertices)
+        for q,z in ((a,-depth/2),(b,-depth/2),(b,depth/2),(a,depth/2)):vertices.append((*q,z,*n))
+        indices.extend((start,start+1,start+2,start,start+2,start+3))
+    builder.add((np.asarray(vertices,dtype='f4'),np.asarray(indices,dtype='u4')),c=color)
+
+def _tool_geometry(key):
+    primary,secondary,light=map(_linear,_TOOL_COLORS[key]);b=_Builder(primary)
+    b.colors.update(a=primary,r=secondary,w=light,g=_linear('#E8D296'),m=_linear('#9AADB8'),d=_linear('#233143'),t=_linear('#D6B985'),v=_linear('#8CDFCA'),b=secondary)
+    for command in _TOOL_RECIPES[key].split(';'):
+        a=command.split()
+        if a[0]=='P':_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
+        else:_parse(b,command)
+    roll,pitch=_TOOL_POSES[key];cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch)
+    matrix=np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
+    out=[]
+    for (v,ix),tint,metal,rough in b.parts:
+        v=v.copy();v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T
+        if np.allclose(tint,b.colors['m']):metal,rough=.64,.31
+        elif np.allclose(tint,b.colors['g']):metal,rough=.55,.32
+        elif np.allclose(tint,b.colors['v']):metal,rough=.12,.15
+        else:metal,rough=.025,.46
+        out.append(((v,ix),tint,metal,rough))
+    return out
+
+def geometry(spec,color,base_parts):
+    return _tool_geometry(spec.key) if spec.key in _TOOL_RECIPES else _PRE_TOOL_GEOMETRY(spec,color,base_parts)
+
+CANDIDATE_REVISION='46.visual.2.tools.2'
+
+
+# b03 additions; the first573 definitions above are preserved verbatim.
+_register('b03_landmarks','eiffel_tower statue_of_liberty leaning_tower_of_pisa colosseum parthenon pantheon_rome hagia_sophia sagrada_familia sydney_opera_house burj_khalifa taipei_101 petronas_towers marina_bay_sands cn_tower space_needle gateway_arch atomium lotus_temple fallingwater villa_savoye guggenheim_new_york brasilia_cathedral notre_dame_paris st_basils_cathedral taj_mahal angkor_wat borobudur el_castillo_chichen_itza tower_bridge_london golden_gate_bridge millau_viaduct pont_du_gard','porcelain','b03_landmarks')
+_register('b03_weaving','drop_spindle spinning_wheel distaff hand_carders drum_carder wool_combs cotton_gin flax_break scutching_board flax_hackle niddy_noddy yarn_swift yarn_ball_winder warping_mill warping_board loom_shuttle loom_reed heddle_frame reed_hook warping_paddle tablet_weaving_card lucet knitting_needles crochet_hook knitting_dolly circular_knitting_machine flatbed_knitting_machine floor_loom backstrap_loom warp_weighted_loom rug_tufting_gun quilting_frame','olive','b03_weaving')
+_register('b03_printshop','screw_printing_press platen_printing_press cylinder_printing_press offset_printing_press rotary_web_press linotype_machine monotype_keyboard type_case composing_stick printing_chase metal_type_sort galley_tray printers_quoin inking_balls lithographic_stone etching_press etching_needle mezzotint_rocker engraving_burin engraving_roulette drypoint_burnisher aquatint_box screenprinting_frame screenprinting_squeegee screenprinting_carousel plate_exposure_unit paper_folding_machine saddle_stitcher perfect_binder spiral_binding_machine foil_stamping_press book_sewing_frame','carbon','b03_printshop')
+_register('b03_agriculture','mouldboard_plough disc_harrow row_crop_cultivator seed_drill broadcast_spreader rice_transplanter combine_harvester reaper_binder hay_baler hay_rake_machine hay_tedder forage_harvester potato_digger beet_harvester cotton_picker corn_picker grain_auger bucket_grain_elevator threshing_machine winnowing_fan rice_huller corn_sheller feed_chopper oilseed_expeller sugarcane_crusher milking_machine cream_separator beehive_smoker honey_extractor egg_incubator poultry_feeder livestock_waterer sheep_shearing_machine','ochre','b03_agriculture')
+_FINISHES.update({
+'patina':('#6DA593','#DFD9BC','#D8B86A','#304C53'),
+'iron':('#65564B','#D3C9AD','#9DADA9','#242D35'),
+'curtain_glass':('#71ABBB','#DCE5E6','#B1BFC7','#284C63'),
+'vermilion':('#C9583B','#E7C59A','#8EAAB7','#3B4049'),
+'marble':('#F1ECE0','#D8C3A5','#7DA9B1','#40576D'),
+'brick':('#B55743','#ECD7A2','#4E9B88','#304862'),
+'basalt':('#6C7169','#DBD2AD','#83A19C','#343D42'),
+'bridge_blue':('#DCD1B8','#5288B2','#ACB9BE','#2E465D')})
+_finish('iron','eiffel_tower gateway_arch atomium')
+_finish('patina','statue_of_liberty taipei_101')
+_finish('curtain_glass','burj_khalifa petronas_towers marina_bay_sands')
+_finish('marble','leaning_tower_of_pisa parthenon pantheon_rome hagia_sophia sydney_opera_house cn_tower space_needle lotus_temple villa_savoye guggenheim_new_york brasilia_cathedral notre_dame_paris taj_mahal millau_viaduct')
+_finish('brick','st_basils_cathedral sagrada_familia')
+_finish('clay','fallingwater colosseum angkor_wat el_castillo_chichen_itza pont_du_gard')
+_finish('basalt','borobudur')
+_finish('bridge_blue','tower_bridge_london')
+_finish('vermilion','golden_gate_bridge')
+_finish('berry','drop_spindle distaff hand_carders wool_combs niddy_noddy loom_shuttle lucet knitting_dolly')
+_finish('lagoon','spinning_wheel drum_carder cotton_gin yarn_ball_winder circular_knitting_machine flatbed_knitting_machine rug_tufting_gun')
+_finish('ochre','flax_break scutching_board flax_hackle warping_mill warping_board loom_reed heddle_frame warping_paddle')
+_finish('clay','yarn_swift tablet_weaving_card floor_loom backstrap_loom warp_weighted_loom quilting_frame')
+_finish('cobalt','reed_hook knitting_needles crochet_hook')
+_finish('berry','screw_printing_press type_case composing_stick galley_tray inking_balls book_sewing_frame')
+_finish('lagoon','platen_printing_press cylinder_printing_press etching_press screenprinting_carousel plate_exposure_unit paper_folding_machine')
+_finish('cobalt','offset_printing_press rotary_web_press linotype_machine monotype_keyboard saddle_stitcher perfect_binder spiral_binding_machine')
+_finish('brass','printing_chase metal_type_sort printers_quoin lithographic_stone etching_needle mezzotint_rocker engraving_burin engraving_roulette drypoint_burnisher aquatint_box screenprinting_frame screenprinting_squeegee foil_stamping_press')
+_finish('olive','mouldboard_plough disc_harrow row_crop_cultivator seed_drill combine_harvester hay_baler forage_harvester cotton_picker feed_chopper')
+_finish('coral','broadcast_spreader rice_transplanter reaper_binder hay_rake_machine potato_digger corn_picker threshing_machine corn_sheller')
+_finish('ochre','hay_tedder beet_harvester grain_auger bucket_grain_elevator winnowing_fan rice_huller oilseed_expeller sugarcane_crusher')
+_finish('lagoon','milking_machine cream_separator beehive_smoker honey_extractor egg_incubator poultry_feeder livestock_waterer sheep_shearing_machine')
+COLORS={key:_FINISHES[finish][0] for key,(finish,mode) in _DESIGNS.items()}
+COLORS.update({key:colors[0] for key,colors in _TOOL_COLORS.items()})
+_B03_KEYS={key for key,(finish,mode) in _DESIGNS.items() if mode.startswith('b03_')}
+_SITE_STONE={
+'colosseum':'#B9AB91','parthenon':'#DBD5BE','pantheon_rome':'#C7B49B',
+'sagrada_familia':'#D1B69B','fallingwater':'#A79B83','marina_bay_sands':'#89664D',
+'notre_dame_paris':'#637D81','angkor_wat':'#A89A82','borobudur':'#6B6E65',
+'el_castillo_chichen_itza':'#C9C6B4','tower_bridge_london':'#DDD2B9','pont_du_gard':'#D0B78B'}
+_SITE_METAL={
+'eiffel_tower':'#6D594B','burj_khalifa':'#7FA9B8','petronas_towers':'#9DADB7',
+'marina_bay_sands':'#D4D6CD','cn_tower':'#5A8DA7','gateway_arch':'#B4C1C7',
+'atomium':'#AFBAC1','tower_bridge_london':'#4A8BB9'}
+_B03_FINISH_REASONS={
+'b03_landmarks':'고유한 실존 건축 재료의 밝은 석재·벽돌·청동 녹청·강재·유리·금박을 원본 실제 부품 역할로 분리.',
+'b03_weaving':'도장·옻칠 목재와 금속 바늘·북·잉아, 실제 섬유 경로·실타래의 크림색 실을 분리.',
+'b03_printshop':'주철 프레임의 유색 에나멜, 가공 롤러·활자 금속, 종이·잉크·목재 손잡이를 분리.',
+'b03_agriculture':'작업 프레임 도장, 흙을 가르는 강재 날·디스크, 검은 타이어·밝은 호퍼·유리 운전석을 분리.'}
+_B03_DETAILS=r'''
+eiffel_tower|R -13 -9 -9 13 -9 -9 0.6 w;R -13 -9 9 13 -9 9 0.6 w;B 0 15 0 9 3 7 d
+statue_of_liberty|B 0 -31 0 31 2 25 w;G -8 -20 10 5 1 4 0 1 8 0.7 d;B 7 3 7 7 11 0.7 w
+leaning_tower_of_pisa|G -5 -28 16 5 1 3 0 2 1 5 w;O 0 -25 0 16 0.5 g xz
+colosseum|B 0 -24 0 61 3 47 t;B 0 -22 23 43 1 5 w
+parthenon|G -20 10 16 10 1 4.5 0 2 3 1 t;B 0 -26 0 55 2 37 w;B 0 -29 0 59 2 41 t
+pantheon_rome|O 0 23 -4 5 1 d xz;B 0 -25 24 47 2 17 t;B 0 -28 26 51 2 19 w
+hagia_sophia|O 0 8 0 14.5 0.6 g xz;B 0 -12 16 11 17 1 d;G -14 -1 15 5 1 7 0 3 7 0.7 v
+sagrada_familia|O -15 23 8 3.5 0.5 a xz;O -5 31 8 3.5 0.5 g xz;O 5 31 8 3.5 0.5 r xz;O 15 23 8 3.5 0.5 b xz;B 0 -26 0 43 2 33 w
+sydney_opera_house|B 0 -22 0 61 2 41 t;B 0 -24 24 47 2 9 w;B 0 -26 27 51 2 9 w
+burj_khalifa|G 0 -21 11 1 9 0 6 17 0.5 0.6 d;G 1 3 8 1 6 0 5 11 0.5 0.6 w;B 0 -30 0 39 2 31 w
+taipei_101|G 0 -3 10 1 5 0 11 21 1 1 g;G 0 -3 -10 1 5 0 11 21 1 1 g;B 0 -32 0 29 3 29 t
+petronas_towers|O -12 15 0 8 0.6 w xz;O 12 15 0 8 0.6 w xz;B 0 2 3 25 1 1 g;B 0 -31 0 49 2 27 w
+marina_bay_sands|G -21 -17 9 1 7 0 6 9 0.5 0.6 d;G 0 -17 9 1 7 0 6 9 0.5 0.6 d;G 21 -17 9 1 7 0 6 9 0.5 0.6 d;B 0 30 -4 43 0.8 5 v
+cn_tower|O 0 16 0 12 0.5 d xz;O 0 20 0 9 0.5 g xz;B 0 -32 0 23 2 19 w
+space_needle|O 0 20 0 15 0.5 d xz;O 0 17 0 16 0.5 g xz;B 0 -32 0 31 2 27 t
+gateway_arch|B -26 -31 0 11 2 13 w;B 26 -31 0 11 2 13 w;B 0 -33 0 67 1 29 a
+atomium|O -17 17 -11 7 0.4 d xy;O 17 -17 11 7 0.4 d xy;B 0 -32 0 59 2 45 w
+lotus_temple|C 0 -24 0 29 2 w;O 0 -22 0 27 1 v xz;B 0 -26 0 65 2 57 a
+fallingwater|B 14 -12 17 17 3 5 a;B -15 2 11 15 3 5 a;R -20 -16 20 24 -16 20 0.5 m;R -23 -2 14 16 -2 14 0.5 m
+villa_savoye|B 0 -30 0 59 2 45 a;R -22 18 17 22 18 17 0.5 m;R -22 18 -17 22 18 -17 0.5 m;B 0 -26 0 19 2 37 t
+guggenheim_new_york|O 0 -17 0 15 0.5 d xz;O 0 -4 0 19 0.5 d xz;O 0 10 0 23 0.5 d xz;B 0 -28 0 59 3 45 t
+brasilia_cathedral|O 0 -24 0 25 0.7 v xz;R 0 28 0 0 37 0 0.6 g;R -3 34 0 3 34 0 0.6 g;B 0 -29 0 61 2 51 w
+notre_dame_paris|O 0 2 15 5.5 0.4 v xy;G -19 19 20 2 1 30 0 2 9 0.7 d;B 0 -27 0 51 3 41 w
+st_basils_cathedral|B 0 -27 0 51 3 39 w;G -17 -17 17 6 1 7 0 2 7 0.6 w;O 0 0 0 7 0.6 g xz
+taj_mahal|B 0 -25 0 61 2 45 w;B 0 -27 21 47 2 9 t;B 0 -29 30 7 1 21 v;G -10 -5 14 3 1 10 0 3 11 0.7 t
+angkor_wat|G -17 -15 17 9 1 4 0 1 9 0.6 d;B 0 -29 0 65 2 45 t;B 0 -27 26 19 2 13 w
+borobudur|B 0 -29 0 65 3 55 t;G -17 -17 22 9 1 4 0 2 3 1 d;B 0 -25 27 9 2 7 w
+el_castillo_chichen_itza|G 0 -21 25 1 9 0 4 9 1 3 w;B 0 25 0 21 3 19 t;B 0 -29 0 61 3 57 t
+tower_bridge_london|G -22 -8 11 2 4 38 7 2 4 0.7 d;R -19 20 -5 19 20 -5 0.5 b;R -19 20 5 19 20 5 0.5 b;B 0 -12 0 71 2 19 t
+golden_gate_bridge|R -22 13 -8 -22 13 8 1 r;R 22 13 -8 22 13 8 1 r;B 0 -8 -7 73 1 1 w;B 0 -8 7 73 1 1 w
+millau_viaduct|B 0 6 -7 79 1 1 m;B 0 6 7 79 1 1 m;B -27 -33 0 13 3 17 t;B 0 -33 0 13 3 17 t;B 27 -33 0 13 3 17 t
+pont_du_gard|B 0 31 -5 73 3 2 t;B 0 31 5 73 3 2 t;B 0 30 0 71 0.5 7 v;B 0 -27 0 79 3 21 w
+
+drop_spindle|O 0 -5 0 4.5 0.5 w xz;O 0 -1 0 4.5 0.5 a xz;R 1 -1 2 11 17 2 0.3 w
+spinning_wheel|R -22 -11 0 4 15 0 0.6 g;R -22 15 0 4 -11 0 0.6 g;R -9 20 0 18 15 0 0.3 w;R -9 -17 0 18 11 0 0.3 w;B 1 -21 11 15 1 1 w
+distaff|O 0 8 0 5.5 0.4 r xz;O 0 17 0 7 0.4 a xz;R 4 25 2 9 31 2 0.3 w
+hand_carders|G -17 7 -7 7 1 2 0 0.5 5 0.5 m;G 5 -1 7 7 1 2 0 0.5 5 0.5 m;B -11 4 24 3 1 9 w
+wool_combs|E -9 -6 3 1.3 1.3 0.5 g;E 10 4 -1 1.3 1.3 0.5 g;G -16 14 1 8 1 2 0 0.4 3 0.4 g
+drum_carder|O -5 -3 13 14 0.5 g xy;O 16 -7 13 6 0.5 g xy;B 24 -9 0 11 1 19 w;B 0 -18 -13 33 1 1 w
+cotton_gin|G -10 3 14 11 1 2 0 0.4 17 0.5 m;B 0 -7 20 23 1 5 w;B 0 19 -5 23 1 13 a
+flax_break|B 0 -6 -8 43 1 1 w;B 0 -6 8 43 1 1 w;E -23 -5 3 2 2 1 g;B 23 23 3 5 1 7 w
+scutching_board|G -8 -11 3 9 1 2 0 0.3 23 0.4 w;B 18 4 2 5 23 0.5 g;B 0 -26 0 23 1 13 d
+flax_hackle|B 0 -6 -12 25 1 1 g;B 0 -6 12 25 1 1 g;G -10 15 0 6 1 4 0 0.6 3 19 m
+niddy_noddy|R -17 24 0 0 -24 -17 0.4 a;R 17 24 0 0 -24 17 0.4 a;O 0 0 0 2 0.4 g xz
+yarn_swift|R -24 10 0 0 10 -24 0.5 w;R 0 10 -24 24 10 0 0.5 w;R 24 10 0 0 10 24 0.5 w;R 0 10 24 -24 10 0 0.5 w;C 0 -4 0 3 3 g
+yarn_ball_winder|O -8 15 0 4 0.4 w xz;O -8 12 0 4 0.4 a xz;R -8 18 0 18 20 0 0.3 w;B 8 -13 3 3 5 0.7 w
+warping_mill|R -19 17 0 0 15 -19 0.4 w;R 0 15 -19 19 13 0 0.4 w;R 19 13 0 0 11 19 0.4 a;R 0 11 19 -19 9 0 0.4 a;B 0 -30 0 27 2 23 t
+warping_board|R -17 17 9 7 -17 9 0.3 a;R 7 -17 9 -9 17 9 0.3 a;R -9 17 9 15 -17 9 0.3 w;B 0 23 0 23 1 1 g
+loom_shuttle|R -14 4 -2 14 4 -2 0.4 w;R -14 4 2 14 4 2 0.4 w;E -21 0 0 1 1 1 g;R 12 4 0 24 12 0 0.3 a
+loom_reed|B 0 15 0 41 1 1 g;B 0 -15 0 41 1 1 g;G -18 0 1 19 1 2 0 0.2 21 0.5 w
+heddle_frame|O -20 0 0 1.3 0.4 g xy;O 20 0 0 1.3 0.4 g xy;R -20 0 1 20 0 1 0.3 w
+reed_hook|B 0 -17 3 3 11 0.5 w;O 0 -7 0 2 0.4 g xz;R 5 23 0 8 21 0 0.3 g
+warping_paddle|G -6 10 3 5 1 3 0 0.3 19 0.3 w;E 0 -22 3 1.3 1.3 0.4 g
+tablet_weaving_card|R -8 8 1 -8 27 1 0.3 w;R 8 8 1 8 27 1 0.3 a;B -10 0 1 1 13 0.3 g;B 10 0 1 1 13 0.3 g
+lucet|R -6 7 2 6 12 2 0.5 w;R 6 12 2 -6 17 2 0.5 a;R -6 17 2 6 22 2 0.5 w;O 0 -21 2 1.5 0.4 g xy
+knitting_needles|O -8 -24 0 1.2 0.3 g xz;O 8 -24 0 1.2 0.3 g xz;R -6 6 0 6 10 0 0.4 w;R 6 10 0 -6 14 0 0.4 a
+crochet_hook|B 0 -10 2 2 13 0.5 w;O 0 7 0 1.2 0.3 g xz;R -7 23 0 0 21 0 0.4 w
+knitting_dolly|O 0 13 0 9 0.5 g xz;R -5 25 0 5 25 0 0.4 w;R 0 25 -5 0 25 5 0.4 a;E -3 13 7 1 1 0.5 d;E 3 13 7 1 1 0.5 d
+circular_knitting_machine|O 0 10 0 17 0.5 g xz;O 0 4 0 17 0.5 w xz;B 0 -13 18 9 5 1 d;G -15 17 0 7 1 5 0 0.3 9 0.3 w
+flatbed_knitting_machine|B -12 12 0 13 1 13 g;G -27 4 -3 28 1 2 0 0.3 1 5 w;B 0 -10 10 51 1 1 w;B 0 -26 0 27 2 19 t
+floor_loom|G -16 0 5 17 1 2 0 0.3 1 17 a;R -21 15 16 21 15 16 0.5 g;B 0 -23 17 17 1 1 w;B -22 -28 14 5 2 7 d;B 22 -28 14 5 2 7 d
+backstrap_loom|G -16 1 0 17 1 2 0 0.3 0.3 35 a;B 0 0 34 17 1 3 w;R -20 2 0 20 2 0 0.4 g
+warp_weighted_loom|G -18 8 2 10 1 4 0 0.3 25 0.3 a;E -18 -17 2 0.7 0.7 0.5 g;E 18 -17 2 0.7 0.7 0.5 g;R -21 21 0 21 21 0 0.4 w
+rug_tufting_gun|G -9 8 5 6 1 3 0 1 5 0.5 d;B 6 -13 4 3 11 0.7 w;R -2 26 1 -21 8 1 0.3 w;O -27 7 1 3 0.5 g xy
+quilting_frame|G -20 4 0 11 1 4 0 0.2 0.3 31 a;B 0 4 -15 41 0.3 0.3 g;B 0 4 15 41 0.3 0.3 g;R -20 4 -15 20 4 15 0.2 r;R -20 4 15 20 4 -15 0.2 r
+screw_printing_press|G -11 -13 15 7 3 3.5 3 2 1 2 d;B 0 -6 0 27 1 19 g;O 0 16 0 3 0.5 g xz;B -19 -28 0 8 2 17 d;B 19 -28 0 8 2 17 d
+platen_printing_press|O 20 -1 0 14 0.5 g yz;B 0 5 12 19 19 0.6 w;B 0 -25 16 11 1 3 g;R -11 8 0 11 -9 7 0.7 m
+cylinder_printing_press|O -2 7 15 12 0.5 g xy;B 0 -8 24 35 1 11 w;B -21 5 15 2 7 1 g;B 21 5 15 2 7 1 g
+offset_printing_press|G -18 -10 13 3 1 18 0 11 7 1 d;G -18 13 0 3 1 18 0 10 1 17 g;B -31 -7 0 13 1 17 w
+rotary_web_press|R -26 28 15 26 28 15 0.7 g;O 0 24 18 6 0.5 g xy;B 0 -26 0 51 1 21 d;B 0 2 17 27 1 1 w
+linotype_machine|G -19 22 -4 9 1 3 0 0.5 15 0.6 w;B -10 -2 21 21 1 1 g;O 22 7 1 7 0.5 g yz;B 12 -13 10 11 5 1 d
+monotype_keyboard|B 0 -7 15 37 1 1 g;B -7 25 -5 17 1 0.5 w;R 18 24 -7 18 24 8 0.5 w;O 18 15 -6 8 0.5 g xy
+type_case|G -18 2 -9 7 4 6 6 3 1 3 m;B 0 0 19 13 2 3 g;B -24 -5 0 1 1 31 d
+composing_stick|G -16 3 1 7 1 3 0 1 1 3 d;E 9 5 3 1 1 0.5 g;B 0 -4 6 39 1 1 g
+printing_chase|B -24 3 0 1 1 31 g;B 24 3 0 1 1 31 g;G -12 3 0 9 1 3 0 2 1 11 m
+metal_type_sort|B 0 -12 8 9 1 0.4 g;B 0 -6 8 9 1 0.4 g;B 0 12 0 12 1 12 g
+galley_tray|B 0 -4 0 43 1 29 d;G -17 3 -7 12 4 3 4 1 1 2 d;B 0 0 17 13 2 1 g
+printers_quoin|G -13 3 0 9 1 3 0 0.4 1 7 g;O 0 7 0 2 0.4 g xz;E -6 19 0 1.5 1.5 1.5 d;E 6 19 0 1.5 1.5 1.5 d
+inking_balls|O -11 -8 0 8 0.5 g xz;O 11 -8 0 8 0.5 g xz;B -11 9 3 2 11 0.5 w;B 11 9 3 2 11 0.5 w
+lithographic_stone|B 0 -10 0 45 1 33 d;R -13 2 0 13 2 0 0.3 a;O 0 2 0 5 0.3 a xz
+etching_press|O 26 4 0 14 0.6 g yz;B 0 -13 27 33 1 15 w;C -11 25 0 3 2 g;C 11 25 0 3 2 g
+etching_needle|O 0 3 0 3 0.5 g xz;G -2 -21 3 3 1 2 0 0.5 17 0.6 w;R 0 23 0 0 29 0 0.3 g
+mezzotint_rocker|B 0 -15 1 21 1 0.6 g;G -10 -20 1 21 1 1 0 0.3 2 0.4 m;B 0 17 3 3 13 0.5 w
+engraving_burin|O 0 -10 0 4 0.5 g xz;B 0 11 1 1 17 0.6 g;E 0 -23 0 5 2 5 a
+engraving_roulette|G -5 19 1 11 1 1 0 0.3 1 0.5 g;E 0 19 2 1.5 1.5 0.6 g;B 0 -17 3 3 13 0.5 w
+drypoint_burnisher|O 0 -1 0 3 0.5 g xz;R -1 18 1 0 27 1 0.3 g;B 0 -13 3 2 15 0.6 w
+aquatint_box|B 0 -1 18 25 1 1 g;O 0 0 19 4.5 0.4 g xy;B 0 -22 24 23 1 1 w;B -18 -25 0 3 3 19 d;B 18 -25 0 3 3 19 d
+screenprinting_frame|G -18 1 0 19 1 2 0 0.2 0.2 27 w;B 0 2 -17 35 1 1 g;B 0 2 17 35 1 1 g
+screenprinting_squeegee|B 0 1 4 39 1 0.7 g;E -14 7 4 1 1 0.5 m;E 14 7 4 1 1 0.5 m
+screenprinting_carousel|B -23 12 0 21 0.5 15 v;B 23 12 0 21 0.5 15 v;B 0 12 -23 15 0.5 21 v;B 0 12 23 15 0.5 21 v;O 0 11 0 5 0.5 g xz
+plate_exposure_unit|B 0 1 0 35 0.5 23 w;G -17 20 -11 9 1 4 0 0.5 31 0.5 v;B 18 -4 17 1 3 0.5 r
+paper_folding_machine|B 0 -9 24 23 1 17 w;B -13 7 -8 15 1 19 w;G -13 -2 14 9 1 3 0 1 1 0.7 g;R 15 -17 -8 15 -23 -8 1 m
+saddle_stitcher|O -8 13 0 3 0.5 g yz;O 8 13 0 3 0.5 g yz;B 0 3 0 23 0.5 23 w;B 0 -27 0 29 1 21 d
+perfect_binder|B -10 15 0 11 1 15 w;B 13 9 0 13 1 17 g;G -7 -12 17 5 1 3 0 1 3 0.5 w;B -23 -21 0 3 5 19 d
+spiral_binding_machine|G -19 0 5 20 1 2 0 0.5 1 3 g;B 0 -2 14 35 0.5 19 w;B 0 26 9 31 1 1 w
+foil_stamping_press|B 0 -12 0 25 1 19 w;B 0 5 0 17 1 13 g;B 0 35 11 9 1 0.6 w;O 0 18 -7 3 0.5 g xz
+book_sewing_frame|B 0 -13 8 27 1 13 w;R -12 -12 1 0 -10 1 0.3 a;R 0 -10 1 12 -12 1 0.3 a;O -18 23 0 2 0.5 g xz;O 18 23 0 2 0.5 g xz
+mouldboard_plough|B 0 6 -2 19 5 7 a;R -22 10 0 -11 6 0 2.3 a;P 1,-19/22,-19/8,1/-1,0 5 m;R -18 15 0 -12 27 0 2.5 r
+disc_harrow|B 0 3 0 45 3 21 a;R -17 -7 -11 18 -7 -11 1.8 m;R -17 -7 11 18 -7 11 1.8 m;B 0 2 -15 11 3 13 r
+row_crop_cultivator|B 0 8 0 53 3 9 a;B -17 -18 0 11 3 12 m;B -4 -18 0 11 3 12 m;B 10 -18 0 11 3 12 m;B 23 -18 0 11 3 12 m;B 0 9 -17 9 3 9 r
+seed_drill|B 0 16 0 39 2 13 r;B 0 8 9 31 5 1 w;O -21 -13 2 5 0.6 g xy;O 21 -13 2 5 0.6 g xy;G -17 -13 1 6 1 7 0 2 5 2 m
+broadcast_spreader|O 0 21 0 18 0.6 r xz;C 0 -11 0 13 2 m;R -11 -11 0 11 -11 0 1.4 g;B 0 -18 9 23 2 1 w
+rice_transplanter|B -14 14 0 13 1 33 a;G -17 14 -12 1 6 0 5 9 1 1 w;B 7 9 0 11 3 11 r;B 12 18 0 9 3 15 d;O 15 -15 13 4 0.6 g xy
+combine_harvester|B -8 16 0 21 5 19 r;B 16 24 0 19 3 23 a;G 25 -8 -18 1 10 0 4 12 2 2 m;B -5 -4 13 23 5 1 w;O -15 -17 14 5 0.7 g xy
+reaper_binder|B 0 5 0 25 3 17 r;G 21 7 -12 1 7 0 4 1 1 2 g;B 0 -5 12 19 3 1 w;B -10 -15 -12 4 2 3 g
+hay_baler|B -5 11 0 21 3 21 r;B -29 -7 0 17 7 15 w;G -12 0 14 5 1 5 0 1 9 0.5 d;B 11 2 13 7 3 1 w;O -3 -15 16 4 0.5 g xy
+hay_rake_machine|O -19 -7 0 11 1 r xy;O -6 -7 0 11 1 r xy;O 7 -7 0 11 1 r xy;O 20 -7 0 11 1 r xy;B 0 3 -11 11 4 17 a
+hay_tedder|B 0 7 0 43 3 11 a;O -14 -3 0 9 0.6 r xz;O 14 -3 0 9 0.6 r xz;R 0 7 0 0 13 -25 2 a;B 0 13 -21 7 3 7 w
+forage_harvester|B 12 25 0 19 3 23 a;B 0 12 0 21 5 19 r;G 22 -7 -17 1 9 0 4 13 2 2 m;R -10 23 0 -27 29 0 2.5 a;O -15 -17 14 5 0.7 g xy
+potato_digger|G -18 0 0 18 1 2 0 1.2 1 23 g;B 0 -7 -13 35 3 3 a;B 0 -7 13 35 3 3 a;P 19,-7/35,-13/19,-13 27 m;O -12 -15 14 4 0.5 g xy
+beet_harvester|B -5 16 0 35 3 29 r;B 18 25 0 19 3 25 a;G 31 -2 -12 1 7 0 4 11 2 2 m;B -8 2 15 21 5 1 w;O 16 -17 16 6 0.7 g xy
+cotton_picker|B -12 29 0 31 3 29 w;B -12 18 15 27 5 1 r;B 15 23 0 17 3 25 a;G 30 -5 -8 1 5 0 4 7 1 1 m;O -15 -18 16 5 0.7 g xy
+corn_picker|B 15 22 0 17 3 23 a;B 0 12 0 23 3 21 r;R 24 -6 -12 37 -11 -12 2.7 a;R 24 -6 0 37 -11 0 2.7 a;R 24 -6 12 37 -11 12 2.7 a;B -7 0 13 13 4 1 w
+grain_auger|R -26 -18 0 26 21 0 3.5 a;B -11 -19 0 15 7 13 r;O -14 -25 11 3.5 0.5 g xy;B 0 -1 4 11 3 1 w
+bucket_grain_elevator|B 0 0 8 7 57 1 d;G 0 -24 10 1 9 0 6 9 3 4 r;B 0 33 0 19 2 19 a;B 0 -33 0 23 2 19 a;R 0 29 0 17 20 0 2.5 a
+threshing_machine|B 0 12 14 35 5 1 r;B 0 -11 20 29 1 7 w;O -15 6 16 10 0.5 g xy;G 21 4 0 1 9 0 2 11 1 1 m;B -17 22 0 15 2 23 a
+winnowing_fan|B -10 12 0 21 3 23 a;B 14 -7 11 21 3 1 r;O -10 3 17 7 0.5 g xy;O 12 18 0 12 0.5 g xz;B 0 -19 0 35 3 19 a
+rice_huller|B 0 7 0 25 3 21 a;O 0 23 0 16 0.6 r xz;B 0 -5 11 17 5 1 w;B 15 -3 0 11 2 9 m;O -13 -4 14 7 0.5 g xy
+corn_sheller|B 0 2 11 15 9 1 a;O 13 4 0 12 0.5 g yz;O 0 25 0 9 0.5 r xz;B 0 -21 0 31 2 25 a;B 24 -7 3 3 7 1 w
+feed_chopper|B 0 7 0 27 3 23 a;B 22 5 0 23 1 13 w;O -16 3 0 15 0.5 r yz;B 0 -6 12 19 5 1 w;B -13 -28 -9 5 2 7 d;B 13 -28 9 5 2 7 d
+oilseed_expeller|O -9 19 0 13 0.6 r xz;B 0 -1 7 21 4 1 a;B 13 -7 0 17 3 17 r;O 25 0 0 6 0.5 g yz;B 0 -22 0 41 2 21 d
+sugarcane_crusher|B 0 15 0 37 3 25 a;O 23 6 0 16 0.5 r yz;B 0 -7 25 25 1 11 w;G -12 8 15 9 1 3 0 0.6 5 0.7 m;B 0 -21 0 35 2 23 d
+milking_machine|O -8 8 0 11 0.5 g xz;B 13 -14 10 13 3 1 a;C 17 12 -6 2.4 4 r;C 23 12 0 2.4 4 r;C 17 12 6 2.4 4 r;B -8 -21 0 17 2 17 d
+cream_separator|O 0 23 0 17 0.7 g xz;B 0 -11 6 7 11 1 a;E 19 7 0 2 2 2 r;E -17 11 0 2 2 2 r;B 0 -27 0 25 2 21 d
+beehive_smoker|O 0 -4 0 9.5 0.6 g xz;O 0 6 0 9.5 0.6 g xz;B -20 -5 0 3 21 13 a;B -21 -5 0 1 15 9 r;O 0 22 0 2.5 0.4 d xz
+honey_extractor|O 0 18 0 18 0.6 g xz;O 0 -17 0 18 0.6 g xz;B 0 0 19 21 9 1 a;B 0 0 20 11 2 0.5 w;C 24 -10 0 2 5 r
+egg_incubator|B 0 1 16 29 7 1 a;B 0 2 17 15 3 0.5 w;B 0 11 0 39 2 29 g;E 0 17 0 2 1 2 r;B -17 -20 0 5 3 23 d;B 17 -20 0 5 3 23 d
+poultry_feeder|O 0 -14 0 20 0.7 r xz;O 0 19 0 8 0.5 g xz;B 0 -2 11 11 5 1 a;B 0 -2 12 5 2 0.5 w
+livestock_waterer|B 0 -15 0 33 2 25 a;B 0 12 -8 31 3 7 a;B 0 8 -5 7 3 1 r;B 0 -1 12 23 2 1 g
+sheep_shearing_machine|B 0 -9 5 5 19 1 a;B 0 -9 6 2 11 0.6 w;B 0 12 4 15 2 1 g;G -8 24 0 9 1 2 0 0.7 3 3 m
+'''
+_B03_DETAIL_MAP={key:recipe for key,recipe in (row.split('|',1) for row in _B03_DETAILS.strip().splitlines() if row.strip())}
+assert set(_B03_DETAIL_MAP)==_B03_KEYS
+_PRE_B03_GEOMETRY=geometry
+_B03_MAJOR_REBUILDS={'colosseum','sydney_opera_house','lotus_temple','st_basils_cathedral'}
+_B03_POSES={
+'b03_landmarks':(0.,-.06),
+'b03_weaving':(-.09,-.13),
+'b03_printshop':(.04,-.18),
+'b03_agriculture':(.04,-.13)}
+_SITE_POSES={
+'eiffel_tower':(-.02,-.07),'statue_of_liberty':(.06,-.05),'leaning_tower_of_pisa':(0.,-.09),
+'colosseum':(.03,-.22),'parthenon':(.02,-.17),'pantheon_rome':(-.03,-.13),
+'hagia_sophia':(.025,-.11),'sagrada_familia':(-.025,-.10),'sydney_opera_house':(.02,-.22),
+'burj_khalifa':(-.02,-.04),'taipei_101':(.02,-.07),'petronas_towers':(-.01,-.08),
+'marina_bay_sands':(.015,-.14),'cn_tower':(-.04,-.06),'space_needle':(.03,-.12),
+'gateway_arch':(.015,-.10),'atomium':(.06,-.12),'lotus_temple':(-.02,-.23),
+'fallingwater':(.03,-.23),'villa_savoye':(-.02,-.18),'guggenheim_new_york':(.02,-.16),
+'brasilia_cathedral':(-.015,-.14),'notre_dame_paris':(.01,-.11),'st_basils_cathedral':(-.02,-.15),
+'taj_mahal':(.025,-.16),'angkor_wat':(-.01,-.19),'borobudur':(.03,-.25),
+'el_castillo_chichen_itza':(-.02,-.24),'tower_bridge_london':(.015,-.16),
+'golden_gate_bridge':(-.015,-.11),'millau_viaduct':(.02,-.15),'pont_du_gard':(-.02,-.12)}
+
+def _sail(builder,pos,width,height,length,angle=0.,color='w'):
+    # A tapered curved shell, with a true thin surface and shared smooth normals.
+    rows,cols=24,20;points=[]
+    ca,sa=math.cos(angle),math.sin(angle)
+    for i in range(rows+1):
+        u=.008+.992*i/rows
+        for j in range(cols+1):
+            v=j/cols
+            x=width*u*(v-.5)
+            y=height*(1-u)+height*.14*math.sin(math.pi*v)*math.sin(math.pi*u)
+            z=length*u-length*.35*math.sin(math.pi*v)*math.sin(math.pi*u)
+            points.append((pos[0]+ca*x+sa*z,pos[1]+y,pos[2]-sa*x+ca*z))
+    points=np.array(points,dtype=float);ix=[]
+    for i in range(rows):
+        for j in range(cols):
+            a=i*(cols+1)+j;b=a+cols+1;ix.extend((a,a+1,b,a+1,b+1,b))
+    ix=np.array(ix,dtype='u4');tri=points[ix.reshape(-1,3)];face=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
+    normals=np.zeros_like(points)
+    for k in range(3):np.add.at(normals,ix.reshape(-1,3)[:,k],face)
+    normals/=np.maximum(np.linalg.norm(normals,axis=1)[:,None],1e-12)
+    builder.add((np.column_stack((points,normals)).astype('f4'),ix),c=color)
+
+def _b03_rebuild(key,color,base_parts):
+    if key not in _B03_MAJOR_REBUILDS:return list(base_parts)
+    b=_Builder(color)
+    if key=='colosseum':
+        b.B((0,-23,0),(61,3,47),'t')
+        for y in (-20,-7,6,19):
+            b.L((0,y,0),[(23,-1),(27,-1),(27,1),(23,1),(23,-1)],'t')
+            vv=b.parts[-1][0][0];vv[:,2]*=.74;nn=vv[:,3:];nn[:,2]/=.74;nn/=np.linalg.norm(nn,axis=1)[:,None]
+        for level,y in enumerate((-19,-6,7)):
+            count=24 if level<2 else 17
+            for i in range(count):
+                a=math.tau*i/24;bb=math.tau*(i+1)/24
+                b.R((26*math.cos(a),y,19.25*math.sin(a)),(26*math.cos(a),y+8,19.25*math.sin(a)),1.,'t')
+                arc=[(26*math.cos(a+(bb-a)*u),y+8+3*math.sin(math.pi*u),19.25*math.sin(a+(bb-a)*u)) for u in np.linspace(0,1,10)]
+                b.add(b.tube(arc,.75,False,8),c='t')
+        return b.parts
+    if key=='sydney_opera_house':
+        b.B((0,-19,0),(57,6,37),'t')
+        for pos,w,h,l,a in (((-16,-16,-11),15,30,18,-.2),((-2,-16,-10),19,40,22,-.08),((14,-16,-9),17,33,18,.12),((-11,-16,9),14,22,16,-.15),((8,-16,10),16,29,18,.15)):
+            _sail(b,pos,w,h,l,a,'w')
+        return b.parts
+    if key=='lotus_temple':
+        b.C((0,-21,0),26,3,'w')
+        for i in range(9):
+            a=i*math.tau/9
+            _sail(b,(10*math.sin(a),-19,10*math.cos(a)),15,32,16,a,'w')
+        for i in range(9):
+            a=(i+.5)*math.tau/9
+            _sail(b,(17*math.sin(a),-19,17*math.cos(a)),16,20,12,a,'w')
+        return b.parts
+    # Replace egg-like roof blobs with actual onion-dome profiles, necks and
+    # Orthodox crosses. Distinct colour finishes follow the four towers.
+    kept=[part for i,part in enumerate(base_parts) if i not in (2,4,6,8)]
+    for p,r,h,c in (((0,9,0),9,25,'g'),((-17,4,0),7,20,'a'),((17,4,0),7,20,'b'),((0,-2,15),7,20,'r')):
+        b.L(p,[(0,0),(r*.62,0),(r,6),(r*.9,10),(r*.5,15),(r*.18,18),(0,h)],c)
+        b.R((p[0],p[1]+h,p[2]),(p[0],p[1]+h+6,p[2]),.45,'g')
+        b.R((p[0]-2,p[1]+h+4,p[2]),(p[0]+2,p[1]+h+4,p[2]),.45,'g')
+    return kept+b.parts
+
+def _b03_role_finish(key,role,span,vertices):
+    finish,mode=_DESIGNS[key];primary,secondary,trim,dark=map(_linear,_FINISHES[finish])
+    if mode=='b03_landmarks':
+        if role=='a' and key in ('fallingwater','villa_savoye','gateway_arch','lotus_temple','taj_mahal'):return _linear('#437E5A'),.015,.70
+        if role=='a' and key in ('st_basils_cathedral','sagrada_familia'):return _linear('#42A88D'),.025,.36
+        if role=='t':return _linear(_SITE_STONE.get(key,'#C3B397')),.03,.60
+        if role=='w':return _linear('#EEEDE1'),.02,.37
+        if role=='m':return _linear(_SITE_METAL.get(key,'#8198A5')),.62,.26
+        if role=='g':return _linear('#CCAE63'),.65,.28
+        if role=='v':return _linear('#5793AF'),.14,.13
+        if role=='r':return _linear('#C65238'),.03,.48
+        if role=='b':return _linear('#3D78AD'),.03,.36
+        if role=='d':return _linear('#273E4A'),.015,.65
+        return primary,.04,.45
+    if role=='d':return _linear('#23323A'),.01,.70
+    if role=='v':return _linear('#63ADC3'),.12,.14
+    if role=='g':return trim,.37,.32
+    if role=='m':
+        # Cast frame boxes are enamel-coated. Rollers, needles, blades, discs,
+        # thin tines and shafts stay actual machined metal.
+        box_like=not _round(vertices)
+        if box_like and span.min()>2.5 and span.max()>10:return primary,.035,.45
+        if key in ('knitting_needles','crochet_hook','reed_hook'):return primary,.12,.34
+        return _linear('#9EAFB8'),.65,.30
+    if role=='w':
+        if mode=='b03_printshop' and span.min()>2 and span.max()>10:return secondary,.025,.46
+        return _linear('#F0E6C8'),.025,.65
+    if role=='t':return primary,.02,.48
+    if role in ('r','b'):return secondary,.025,.43
+    return primary,.025,.45
+
+def _b03_geometry(spec,color,base_parts):
+    key=spec.key;raw=_b03_rebuild(key,color,base_parts)
+    b=_Builder(color)
+    for command in _B03_DETAIL_MAP[key].split(';'):
+        a=command.split()
+        if a[0]=='P':_tool_prism(b,[tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),a[3])
+        else:_parse(b,command)
+    if key=='taj_mahal':
+        b.B((-8,-29,30),(7,1,21),'a');b.B((8,-29,30),(7,1,21),'a')
+    if key=='sydney_opera_house':b.B((0,-25,-3),(67,1,43),'v')
+    raw+=b.parts;out=[]
+    roll,pitch=_SITE_POSES.get(key,_B03_POSES[_DESIGNS[key][1]])
+    cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch)
+    matrix=np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
+    for (vv,ix),tint,metal,rough in raw:
+        vv=vv.copy();span=np.ptp(vv[:,:3],axis=0);role=_role(tint,color)
+        # Important 96px contact tools are visibly thick, coloured shafts.
+        if key in ('knitting_needles','crochet_hook','reed_hook','etching_needle','engraving_burin','drypoint_burnisher') and span[1]>20 and max(span[0],span[2])<4:
+            center=vv[:,:3].mean(0);vv[:,0]=center[0]+(vv[:,0]-center[0])*1.7;vv[:,2]=center[2]+(vv[:,2]-center[2])*1.7
+            vv[:,3]/=1.7;vv[:,5]/=1.7;vv[:,3:]/=np.linalg.norm(vv[:,3:],axis=1)[:,None]
+        tint,metal,rough=_b03_role_finish(key,role,span,vv)
+        vv[:,:3]=vv[:,:3]@matrix.T;vv[:,3:]=vv[:,3:]@matrix.T
+        out.append(((vv,ix),tint,metal,rough))
+    return out
+
+def geometry(spec,color,base_parts):
+    return _b03_geometry(spec,color,base_parts) if spec.key in _B03_KEYS else _PRE_B03_GEOMETRY(spec,color,base_parts)
+
+CANDIDATE_REVISION='46.visual.2.b03.complete'
+
+# Second visual pass: independent, full kitchen meshes, authored at widget scale.
+# Actual enamel/ceramic/silicone colour occupies the body, not a tiny end cap.
+_KITCHEN2=r'''
+frying_pan|#E56C44|#333B43|#D7DEE1|-.28,.22|L 0 0 0 0,-7/12,-7/20,-2/20,1/18,1/12,-4/0,-4 a;B 30 -1 0 23 5 8 d;R 18 -2 0 23 -1 0 2 m
+saucepan|#38B8AD|#F7EAD0|#C8D3D7|.24,.10|L 0 0 0 0,-12/13,-12/14,10/12,10/11,-9/0,-9 a;B 28 4 0 24 6 9 d;R 12 4 0 18 4 0 2 m;O 0 10 0 13 1 m xz
+stockpot|#AD3D59|#E6D6B1|#D2D7D5|-.06,-.12|L 0 0 0 0,-20/16,-20/17,15/14,15/14,-17/0,-17 a;L 0 0 0 0,16/17,16/13,20/0,20 a;E 0 23 0 5 3 4 d;O -20 10 0 5 2 d yz;O 20 10 0 5 2 d yz
+wok|#35434D|#D8793A|#B8C8D1|.18,.38|L 0 0 0 0,-11/7,-11/15,-5/23,7/22,8/14,-3/5,-8/0,-8 a;R 22 6 0 33 15 0 3 d;E 35 17 0 5 3 4 t;O -25 7 0 4 1.7 m yz
+kettle|#E8BC3F|#334C5C|#CFD8D7|-.12,-.03|L 0 0 0 0,-17/12,-17/16,-8/14,6/8,12/0,12 a;C 0 13 0 9 3 m;E 0 17 0 3 3 3 d;R 12 -7 0 22 0 0 4 a;R 22 0 0 26 13 0 3 a;R -12 4 0 -12 25 0 2.5 d;R -12 25 0 10 25 0 3 d;R 10 25 0 13 4 0 2.5 d
+teapot|#3A69B8|#F2E6CC|#CBAB64|.12,.08|E 0 -4 0 16 12 12 a;C 0 9 0 9 2 w;E 0 12 0 3 2 3 g;R 12 -5 0 21 2 0 3 a;R 21 2 0 24 11 0 2 a;O -20 1 0 8 2.2 w xy;C 0 -16 0 10 2 w
+coffee_pot|#B14A3E|#242E37|#D1D8D4|.18,-.09|L 0 0 0 0,-22/11,-22/14,-5/8,-1/13,4/11,18/0,22 a;B -18 9 0 5 18 8 d;B -12 18 0 10 5 8 d;B -12 0 0 10 4 8 d;P 10,17/21,11/12,7 7 m;E 0 24 0 3 2 3 d
+french_press|#4B9D8D|#243844|#C6D5DB|-.18,.13|L 0 0 0 0,-19/11,-19/11,15/10,15/10,-17/0,-17 v;C 0 -20 0 12 4 a;C 0 16 0 12 3 a;R 0 17 0 0 27 0 1.5 m;E 0 28 0 4 2 4 d;R 12 12 0 20 12 0 2 d;R 20 12 0 20 -10 0 2 d;R 20 -10 0 12 -10 0 2 d;R -8 -17 8 -8 14 8 1 a;R 8 -17 8 8 14 8 1 a
+coffee_grinder|#6F4A84|#E0B26E|#C9D7D9|.06,-.12|B 0 -11 0 28 23 24 a;B 0 -12 13 20 11 2 t;E 0 -12 16 2 2 2 g;L 0 0 0 0,2/7,2/15,13/14,15/5,5/0,5 m;R 0 6 0 0 22 0 1.8 m;R 0 22 0 20 22 0 1.5 m;E 20 25 0 4 5 4 t
+rolling_pin|#DFA261|#477A94|#C5D5D8|.65,.1|C 0 0 0 7 31 t;C 0 -22 0 3.8 12 a;C 0 22 0 3.8 12 a;O 0 -15 0 7 .8 g xz;O 0 15 0 7 .8 g xz
+whisk|#E36A9A|#F3E1CA|#BECBD2|-.38,.1|E 0 -15 0 4.5 12 4 a;R 0 -4 0 0 2 0 2 m;R -7 10 0 0 2 0 1 m;R 7 10 0 0 2 0 1 m;O 0 14 0 8 1 m xy;O 0 14 0 7 1 m yz;R 0 22 0 0 24 0 1 m
+ladle|#EE8D3C|#304354|#D6DDE0|.5,.3|E 0 -15 0 12 6 10 a;E 0 -12 0 10 2 8 d;R 0 -9 0 0 10 0 2.3 m;E 0 19 0 4.5 12 3.5 a;O 0 25 3 2 .6 d xy
+slotted_spatula|#6D4FA0|#DDE9BD|#D4DEE0|-.5,.12|B 0 -15 0 7 22 6 a;R 0 -3 0 0 6 0 2 m;B -8 17 0 3 21 3 a;B 0 17 0 3 21 3 a;B 8 17 0 3 21 3 a;B 0 6 0 19 3 3 a;B 0 27 0 19 3 3 a
+colander|#E65D4B|#F1DEB0|#CFD5D5|.12,.42|L 0 0 0 0,-13/9,-13/21,6/20,7/8,-10/0,-10 a;O 0 7 0 21 1.5 w xz;O -24 5 0 5 2 a xy;O 24 5 0 5 2 a xy;C 0 -15 0 8 3 w
+strainer|#41A7AE|#EACD78|#B8C6CE|-.35,.55|O 0 4 0 17 1.6 a xz;R 16 4 0 24 4 0 2 m;B 32 4 0 17 6 7 a;R -16 4 0 0 -9 0 .8 m;R 16 4 0 0 -9 0 .8 m;R 0 4 -16 0 -9 0 .8 m;R 0 4 16 0 -9 0 .8 m;O 0 -3 0 9 .8 m xz
+ grater|#D3DCDD|#DD764D|#2B414B|-.08,.1|P -15,-20/15,-20/10,15/-10,15 17 m;B 0 -22 0 32 5 21 a;R -8 16 0 -8 25 0 2 a;R -8 25 0 8 25 0 2 a;R 8 25 0 8 16 0 2 a;G -8 -13 9 4 5 5 5 2 1 1 d
+corkscrew|#D6943E|#4A334B|#CFD8DC|.6,.02|E 0 20 0 18 5 5 a;R 0 20 0 0 10 0 2 m;S 0 9 0 4 7 2.7 1 m
+can_opener|#2D8AB6|#EDD54B|#C3D0D4|-.3,-.05|E -5 -12 0 4 16 4 a;E 6 -12 0 4 16 4 a;O 0 7 0 7 2 m xy;E 0 7 0 4 4 1 d;R -7 11 0 13 11 0 2 m;E 15 11 0 3 6 3 w
+nutcracker_tool|#B7567B|#E2B98B|#C6D5D9|.22,.05|R -2 5 0 -9 -23 0 3 a;R 2 5 0 9 -23 0 3 a;R -2 5 0 -10 22 0 2.5 m;R 2 5 0 10 22 0 2.5 m;G -7 12 0 4 1 4 0 2 3 5 m;E 0 5 2 3 3 1 g
+mortar_pestle|#364F58|#C3B8A3|#B8C4C6|-.15,.25|L 0 0 0 0,-19/12,-19/18,6/16,12/12,11/8,-8/0,-8 a;R 0 -5 0 18 28 0 4.5 w;E 19 29 0 5 4 5 w
+meat_grinder|#72ADA8|#DE7B4E|#C0CBD0|.15,.08|B 0 0 0 25 19 18 a;L 0 0 0 0,9/6,9/7,18/14,22/13,24/5,15/0,15 m;O -15 0 0 8 2 m yz;R 14 0 0 24 0 0 2 m;R 24 0 0 24 -17 0 2 m;E 24 -20 0 4 6 4 t;B 0 -20 0 6 23 8 a;B 0 -30 0 20 3 12 a
+citrus_press|#D84D5A|#F3C959|#CAD5D9|-.12,.07|B 0 -25 0 31 5 26 a;R -9 -22 0 -9 24 0 3 a;R -9 23 0 16 23 0 3 m;R 16 23 0 27 17 0 3 d;L 0 0 0 0,-4/12,-4/15,4/14,5/10,-1/0,-1 m;L 0 0 0 0,1/6,1/0,13 w;R 0 21 0 0 13 0 2 m
+food_scale|#F1C649|#3A919C|#D2DADA|.06,.10|B 0 -13 0 34 15 25 a;O 0 -11 13 9 1.3 d xy;E 0 -11 13 8 8 .7 w;R 0 -11 14 4 -6 14 .7 d;C 0 0 0 4 10 m;L 0 0 0 0,4/16,4/19,8/18,9/15,6/0,6 m
+pressure_cooker|#6879AA|#C4D9D5|#D3DFDF|-.08,.20|L 0 0 0 0,-16/15,-16/17,10/15,12/13,-13/0,-13 a;C 0 13 0 18 3 m;B 0 17 0 23 5 7 d;B -24 5 0 14 6 8 d;B 24 5 0 14 6 8 d;C -8 19 0 2 5 r
+rotary_eggbeater|#4DB1A4|#EFBA56|#CBD5D8|.28,.12|B 0 26 0 20 6 8 a;R -8 24 0 -8 9 0 2 a;R 8 24 0 8 9 0 2 a;O 0 9 0 9 1.7 m xy;R 0 9 0 15 9 0 1.6 m;E 16 9 0 3 4 3 a;R -5 1 0 -5 -12 0 1.3 m;R 5 1 0 5 -12 0 1.3 m;O -5 -20 0 5 1 m xy;O 5 -20 0 5 1 m xy;O -5 -20 0 4 1 m yz;O 5 -20 0 4 1 m yz
+pizza_cutter|#E96834|#3E4651|#D4DBDA|-.55,.1|E 0 -16 0 5 13 4 a;R 0 -3 0 0 7 0 2 m;E 0 17 0 13 13 1.7 m;E 0 17 2 3 3 1 d;O 0 17 0 13 .6 m xy
+butter_churn|#577A9A|#EDB66A|#CED8DC|.04,-.12|L 0 0 0 0,-22/11,-22/14,-15/12,14/10,18/0,18 t;C 0 19 0 13 3 a;R 0 20 0 0 33 0 2 a;B 0 34 0 19 4 5 a;O 0 -17 0 12 1.4 a xz;O 0 10 0 13 1.4 a xz
+cheese_press|#82AB63|#E4B97F|#CBD4D4|-.10,.1|B 0 -26 0 39 5 28 t;B -16 -2 0 5 46 7 a;B 16 -2 0 5 46 7 a;B 0 20 0 37 6 12 a;R 0 30 0 0 -1 0 2.5 m;R -12 30 0 12 30 0 2 t;C 0 -9 0 13 20 w;C 0 1 0 14 3 t;G -11 -17 11 6 1 4 0 1.5 13 1 d
+bundt_pan|#D49248|#562F46|#D3D8D8|-.12,.52|L 0 0 0 6,-11/18,-11/23,9/21,11/17,-8/8,-8/5,12/3,12/4,-11 a;O 0 10 0 22 1 m xz
+muffin_pan|#526C87|#D3DADB|#DDB975|-.08,.55|B 0 -8 0 47 3 34 a;U -15 -3 -8 6 9 m;U 0 -3 -8 6 9 m;U 15 -3 -8 6 9 m;U -15 -3 8 6 9 m;U 0 -3 8 6 9 m;U 15 -3 8 6 9 m
+ice_cube_tray|#55C6B5|#F2E7B2|#D4E0E1|.20,.58|B 0 -6 0 45 4 32 a;B -23 -1 0 3 8 35 a;B 23 -1 0 3 8 35 a;B 0 -1 -17 47 8 3 a;B 0 -1 17 47 8 3 a;B -8 -1 0 2 8 32 a;B 8 -1 0 2 8 32 a;B 0 -1 0 44 8 2 a
+ egg_cup|#E36E95|#F4E8CE|#BFCFD3|.18,.15|L 0 0 0 0,-23/12,-23/12,-20/4,-18/4,-5/10,0/13,14/11,15/8,0/0,-5 a;O 0 11 0 12 1 w xz

```
