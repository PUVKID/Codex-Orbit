# Full comparison

[Index](README.md) · [Previous](part-033.md) · [Next](part-035.md)

```diff
+        for t in np.linspace(0,math.tau,12,endpoint=False):b.R((r*math.cos(t),lo,r*math.sin(t)),(r*math.cos(t),hi,r*math.sin(t)),.35,'m')
+    elif op=='MESHDISC':
+        x,y,z,r=map(float,a[1:5])
+        for xx in np.arange(-r+2,r,3):h=math.sqrt(r*r-xx*xx);b.R((x+xx,y-h,z),(x+xx,y+h,z),.35,'d')
+        for yy in np.arange(-r+2,r,3):w=math.sqrt(r*r-yy*yy);b.R((x-w,y+yy,z),(x+w,y+yy,z),.35,'d')
+    elif op=='SHOCKCORDS':
+        for t in np.linspace(0,math.tau,8,endpoint=False):b.R((28*math.cos(t),0,28*math.sin(t)),(14*math.cos(t+.5),19,14*math.sin(t+.5)),.8,'d')
+    elif op=='FADERS':
+        n=int(a[1])
+        for i,x in enumerate(np.linspace(-32,32,n)):
+            b.R((x,0,-8),(x,0,23),.7,'d');b.B((x,1,15-(i%4)*6),(5,3,4),'w')
+            for z in (-12,-18):b.C((x,2,z),1.8,3,'d')
+    elif op=='EQFADERS':
+        for i,x in enumerate(np.linspace(-34,28,14)):b.B((x,5*math.sin(i*.6),13),(3,3,3),'w')
+    elif op=='TUBES':
+        xs=list(map(float,a[1].split(',')));y,z,r,h=map(float,a[2:6])
+        for x in xs:b.C((x,y-h/2,z),r+1,4,'d');b.L((x,y,z),[(0,-h/2),(r,-h/2),(r,h*.3),(r*.6,h/2),(0,h/2)],'v');b.R((x,y-h*.3,z),(x,y+h*.3,z),1,'w')
+    elif op=='FINS':
+        x,y,z,n,w,d=map(float,a[1:7]);c=a[7]
+        for xx in np.linspace(-w/2,w/2,int(n)):b.B((x+xx,y,z),(1,10,d),c)
+    elif op=='SPRINGS':
+        for z in np.linspace(-8,8,int(a[1])):b.add(b.tube([(x,1+2*math.sin(x*2),z+2*math.cos(x*2)) for x in np.linspace(-25,25,400)],.55,False,8),c='m')
+    elif op=='ARC':
+        x,y,z,r,lo,hi=map(float,a[1:7]);c=a[7];b.add(b.tube([(x+r*math.cos(t),y+r*math.sin(t),z) for t in np.linspace(lo,hi,30)],.6,False,8),c=c)
+    elif op=='DIFFUSER':
+        for i in range(7):
+            for j in range(7):depth=4+((i*i+j*j)%7)*3;b.B((-27+i*9,-30+j*9,depth/2),(8,8,depth),'a' if (i+j)%3 else 'w')
+    elif op=='WEDGES':
+        n=int(a[1])
+        for x in np.linspace(-27,27,n):_face(b,[(x-4,-36,4),(x,-36,17),(x,36,17),(x-4,36,4)],'a');_face(b,[(x,-36,17),(x+4,-36,4),(x+4,36,4),(x,36,17)],'a')
+    else:raise ValueError('Unimplemented b05 operation '+op)
+
+def geometry(spec,color,base_parts=None):
+    n,theme,main,second,pose,recipe=DATA[spec.key];b=_Builder(_linear(main));b.colors.update(a=_linear(main),w=_linear(second),m=_linear('C0CFD5'),d=_linear('283F4B'),v=_linear('84B4BF'),g=_linear('D2AD54'),r=_linear('D86D54'),t=_linear('A67C4F'))
+    for command in recipe.split(';'):_command(b,command)
+    _pose(b,0,*pose)
+    return [(mesh,tint,.62 if tint==b.colors['m'] else .025,.30 if tint==b.colors['m'] else .52) for mesh,tint,metal,rough in b.parts]
+
+
+_STAGE_ROWS=r"""
+clapperboard|영화 클래퍼보드|stage|3E667A|E6D2A2|-.10,.30,.15|B 0 -4 0 69 42 4 a;B 0 19 0 71 7 5 w;CLAPSTICK;G -26 -5 3 5 2 13 12 9 2 1 w;R -31 3 3 31 3 3 .5 w;R 0 -23 3 0 14 3 .5 w
+camera_dolly|카메라 돌리|stage|4A8C88|D6AE61|.04,.62,.16|B 0 -17 0 69 8 43 a;WHEELS -27,27 -25 21 8;R -17 -11 0 -17 17 0 2 m;R 17 -11 0 17 17 0 2 m;R -17 17 0 17 17 0 2 m;B 0 19 0 39 5 27 w;T -30,-13,-17/-30,23,-17/-22,29,-17 2.5 a;B -20 2 -17 17 4 14 d
+camera_jib|촬영용 지브 암|stage|C99136|456D86|.05,.37,.13|B 0 -34 0 41 5 31 w;R 0 -31 0 0 2 0 4 a;R -40 -9 0 44 28 0 3 a;R -39 -2 0 45 35 0 1.5 m;R -40 -9 0 -39 -2 0 1.5 m;R 44 28 0 45 35 0 1.5 m;B -37 -12 0 17 16 21 d;R 44 28 0 44 13 0 2 m;B 44 10 0 14 5 17 w
+camera_slider|촬영 슬라이더|stage|93617C|D5B875|.07,.68,.14|R -43 -5 -12 43 -5 -12 2.5 m;R -43 -5 12 43 -5 12 2.5 m;B -44 -5 0 7 8 32 a;B 44 -5 0 7 8 32 a;B 4 0 0 26 5 34 w;O 4 4 0 9 1.5 m xz;B -39 -13 0 9 11 39 d;B 39 -13 0 9 11 39 d;R -35 -5 -16 35 -5 -16 .7 d
+steadicam_rig|몸 지지식 카메라 안정장치|stage|4C809F|D4BA83|-.10,.30,.20|B -20 3 0 16 40 5 a;T -26,26,0/-12,29,0/-10,-17,0/-26,-20,0 2.5 w;R -10 8 1 5 17 0 3 m;R 5 17 0 18 2 0 3 m;R 18 2 0 31 11 0 3 m;R 31 -30 0 31 33 0 2.5 m;B 31 35 0 28 5 18 w;B 31 -30 0 24 7 19 a;B 44 -25 0 13 12 15 d;O 31 11 0 7 1.5 w xz
+camera_blimp|영화 카메라 방음 하우징|stage|A57C50|567A8D|.05,.36,.13|B 0 -1 0 53 39 31 a;E -10 19 0 16 12 15 a;E 13 19 0 15 12 15 a;R 0 0 14 0 0 28 9 w;O 0 0 29 8 1 m xy;B 23 3 3 5 12 12 w;R -15 31 0 16 31 0 2 m;B 0 -24 0 31 7 25 w
+matte_box|카메라 매트박스|stage|436F86|D3B880|.07,.43,.15|B -22 0 0 5 35 15 a;B 22 0 0 5 35 15 a;B 0 -17 0 44 5 15 a;B 0 17 0 44 5 15 a;HOOD 44 34 20;R -16 -24 -12 -16 -24 28 2 m;R 16 -24 -12 16 -24 28 2 m;B 0 -24 0 39 4 7 w
+follow_focus|촬영용 팔로 포커스|stage|BD7B49|E0C995|-.15,.49,.18|O 0 5 0 21 2 a xy;GEAR 0 5 0 20 32;E 0 5 3 12 12 3 w;R 18 5 0 34 5 0 4 m;O 35 5 0 12 3 w yz;R -14 -15 -18 -14 -15 19 2 m;R 10 -15 -18 10 -15 19 2 m;B 0 -15 0 37 6 11 a
+teleprompter|방송용 텔레프롬프터|stage|526E94|92B6AF|.06,.42,.15|B 0 -15 0 55 7 36 a;B 0 -10 0 47 2 30 d;B 0 -8 0 39 1 23 w;PROMPTERGLASS;B 0 -29 0 17 23 12 m;B 0 -41 0 39 4 30 a
+film_rewind_bench|필름 되감기 작업대|stage|B67A4A|4D7F94|.03,.47,.12|B 0 -20 0 88 6 35 a;R -31 -17 0 -31 11 0 2 m;R 31 -17 0 31 11 0 2 m;REEL -31 17 0 18 5 m;REEL 31 17 0 18 5 w;R -31 3 4 31 3 4 .7 d;R 34 17 -3 43 17 -3 1.4 m;R 43 17 -3 43 9 -3 1.4 m;E 43 8 -3 3 3 3 a
+film_splicer|필름 접합기|stage|448F83|D8B76A|.08,.70,.13|B 0 -10 0 68 8 39 a;B 0 -3 0 57 6 13 m;G -25 1 -5 11 1 5 0 2 2 2 d;R -25 3 -5 25 3 5 1 w;R -24 -1 -12 -24 26 -12 2 m;R -24 26 -12 20 26 -12 2 m;R 20 26 -12 20 8 -12 2 m;B 21 6 -12 9 5 9 d
+film_editing_viewer|필름 편집 뷰어|stage|7D648F|D5BD85|.03,.33,.13|B 0 -19 0 61 10 35 a;B 0 3 -1 31 34 19 a;B 0 5 10 25 23 2 w;B 0 5 12 19 17 1 d;REEL -29 17 0 18 4 m;REEL 29 17 0 18 4 m;T -29,0,3/-17,-13,3/17,-13,3/29,0,3 .8 d;DIAL -22 -19 20 4 w;DIAL 22 -19 20 4 w
+optical_printer|광학 합성 인화기|stage|477B99|D8BA75|.04,.52,.14|B 0 -27 0 92 7 29 a;R -40 -20 -8 40 -20 -8 2 m;R -40 -20 8 40 -20 8 2 m;B -28 -3 0 23 27 24 w;B 28 -3 0 23 27 24 a;R -16 0 0 -3 0 0 7 d;R 3 0 0 16 0 0 7 d;REEL -30 23 0 12 3 m;REEL 30 23 0 12 3 m;B 0 -5 0 7 20 29 w
+film_development_tank|필름 현상 탱크|stage|528F97|D4B77D|.08,.43,.16|L 0 0 0 0,-27/22,-27/22,19/20,23/0,23 a;C 0 25 0 25 5 d;C 0 31 0 7 8 w;O 0 -10 0 23 1 m xz;FILMSPIRAL;B 0 -8 23 25 11 1 w
+animation_rostrum|애니메이션 로스트럼 촬영대|stage|B4864F|507E91|.04,.52,.13|B 0 -31 0 66 7 49 a;B 0 -25 0 53 4 38 w;R -30 -27 -20 -30 40 -20 2.5 m;R 30 -27 -20 30 40 -20 2.5 m;R -30 38 -20 30 38 -20 2.5 m;B 0 35 -17 23 13 20 a;R 0 29 -17 0 21 -17 5 d;B 0 -21 0 31 1 22 v;R -30 -5 -20 30 -5 -20 1 m
+multiplane_animation_camera|다층 애니메이션 카메라 장치|stage|4C8A79|D7BD82|.03,.50,.13|B 0 -35 0 57 6 43 a;R -25 -32 -18 -25 32 -18 2.5 a;R 25 -32 -18 25 32 -18 2.5 a;R -25 -32 18 -25 32 18 2.5 a;R 25 -32 18 25 32 18 2.5 a;GLASSLEVELS;B 0 36 0 28 11 24 w;R 0 29 0 0 20 0 6 d;E -9 -13 4 10 1 7 r;E 9 2 -3 8 1 6 w
+zoetrope|조이트로프|stage|9F5F78|D6B372|.06,.60,.13|C 0 -32 0 22 4 w;R 0 -29 0 0 -12 0 3 m;C 0 -11 0 29 4 a;SLOTTEDDRUM 29 32 16;O 0 22 0 29 1.5 w xz
+praxinoscope|프락시노스코프|stage|B67D49|56879A|.07,.64,.15|C 0 -31 0 21 4 a;R 0 -28 0 0 -10 0 3 m;C 0 -9 0 31 4 w;L 0 0 0 29,-7/31,-7/31,8/29,8/29,-7 a;MIRRORDRUM 12 12;O 0 8 0 31 1 w xz
+fresnel_stage_lantern|프레넬 무대 조명기|stage|4B7B95|D9BA70|.07,.37,.16|B 0 2 0 35 33 34 a;FRESNEL 0 2 19 14;B -21 -7 0 5 32 7 w;B 21 -7 0 5 32 7 w;R -21 -22 0 21 -22 0 2 w;R 0 -22 0 0 -34 0 2 m;O 0 -36 0 5 1 m xy;FINS 0 20 -3 8 29 24 m
+ellipsoidal_spotlight|타원 반사경 스포트라이트|stage|885E89|D5BA76|.08,.45,.18|R 0 0 -25 0 0 3 15 a;R 0 0 3 0 0 28 10 w;O 0 0 29 10 1.5 m xy;E 0 0 29 8 8 1 v;B -18 -8 -12 4 31 6 a;B 18 -8 -12 4 31 6 a;R -18 -23 -12 18 -23 -12 2 m;R 0 -23 -12 0 -35 -12 2 m;G -10 0 -17 3 1 10 0 3 3 3 d
+barn_door_light_modifier|조명 반도어|stage|3F718B|D3B880|.09,.33,.16|B -17 0 0 4 31 5 w;B 17 0 0 4 31 5 w;B 0 -15 0 31 4 5 w;B 0 15 0 31 4 5 w;BARNDOORS
+ gobo_wheel|고보 패턴 휠|stage|B58B46|526F8E|.08,.42,.15|O 0 0 0 34 2 a xy;O 0 0 0 8 2 w xy;GOBOS;R 0 -7 0 0 -30 0 2 m;B 0 -36 0 23 8 12 a
+ stage_color_scroller|무대 조명 컬러 스크롤러|stage|417E96|D4B777|.08,.37,.16|B -26 0 0 13 45 13 a;B 26 0 0 13 45 13 a;B 0 -24 0 65 5 13 a;B 0 24 0 65 5 13 a;B -12 0 0 24 43 1 r;B 12 0 0 24 43 1 v;R -26 -18 0 -26 18 0 4 m;R 26 -18 0 26 18 0 4 m
+ fog_machine|무대 연무기|stage|91627D|D5BC80|.05,.46,.14|B 0 -9 0 58 25 37 a;B 0 9 0 39 11 31 d;R -14 16 0 14 16 0 2 m;R -14 13 0 -14 16 0 2 m;R 14 13 0 14 16 0 2 m;R 0 -5 19 0 -5 31 5 m;E 0 -5 32 3 3 1 d;G -22 -7 20 4 1 5 0 2 11 1 w;B 20 6 -5 10 5 14 w
+ bubble_machine|무대 비눗방울 생성기|stage|459790|D5B779|.06,.45,.15|B 0 -17 0 48 16 35 a;O 0 7 0 23 2 w xy;BUBBLERINGS;R 0 7 -7 0 7 10 4 m;B 0 -19 20 39 9 10 w;B -27 -7 0 4 28 7 a;B 27 -7 0 4 28 7 a;R -27 7 0 27 7 0 2 m
+ snow_machine|무대 인공 눈 발생기|stage|6583A2|DAC68B|.08,.43,.15|B -10 -6 0 39 30 31 a;B 20 -2 0 24 21 25 w;R 33 -2 0 45 -2 0 9 a;O 46 -2 0 9 1.5 m yz;R -24 19 0 -4 19 0 2 m;R -24 9 0 -24 19 0 2 m;R -4 9 0 -4 19 0 2 m;B -16 -25 0 18 7 37 d
+ stage_fly_counterweight|무대 평형추 장치|stage|B47949|497B91|.05,.37,.12|R -12 -39 0 -12 40 0 2 a;R 12 -39 0 12 40 0 2 a;B 0 -28 0 27 5 17 w;G 0 -21 0 1 7 0 5 23 4 15 m;O 0 38 0 11 1.5 w xy;T -11,-35,0/-11,38,0/0,49,0/11,38,0/11,-35,0 1 d;B 0 -39 0 31 5 20 a
+ theatre_trapdoor|극장 승강 트랩도어|stage|795E91|CDAE72|.05,.59,.13|B -31 -15 0 8 34 54 a;B 31 -15 0 8 34 54 a;B 0 -32 0 68 5 54 a;B 0 7 0 55 5 44 w;R -23 -27 -17 23 3 -17 2 m;R 23 -27 -17 -23 3 -17 2 m;R -23 -27 17 23 3 17 2 m;R 23 -27 17 -23 3 17 2 m;C 0 -24 0 6 14 d;B -38 3 0 5 7 61 w;B 38 3 0 5 7 61 w
+ revolving_stage|회전 무대|stage|A46B58|547F93|.04,.71,.15|C 0 -10 0 41 8 a;C 0 -3 0 35 5 w;O 0 0 0 34 .7 d xz;R -34 1 0 34 1 0 .7 d;R 0 1 -34 0 1 34 .7 d;C 0 -18 0 15 8 m;B 30 -16 0 16 12 18 d;R 22 -14 0 31 -14 0 3 m
+ scenery_flat|무대 장치용 플랫|stage|4B8791|D0A66E|.05,.39,.14|B 0 0 -1 60 76 3 a;B -28 0 -4 5 75 5 w;B 28 0 -4 5 75 5 w;B 0 35 -4 53 5 5 w;B 0 -35 -4 53 5 5 w;R -26 -32 -4 26 32 -4 2 w;R -25 -34 -4 -25 -34 -33 2 m;R -25 12 -4 -25 -34 -33 2 m;B -25 -37 -27 12 4 25 d
+ cyclorama|무대 사이클로라마|stage|7FA9B8|D5BC86|.06,.45,.13|CYC;R -39 -27 -17 -39 33 -17 2 m;R 39 -27 -17 39 33 -17 2 m;R -39 33 -17 39 33 -17 2 m;B -39 -30 -17 17 4 31 w;B 39 -30 -17 17 4 31 w
+"""
+for row in _STAGE_ROWS.strip().splitlines():
+    k,n,t,a,w,pose,recipe=row.strip().split('|');DATA[k]=(n,t,a,w,tuple(map(float,pose.split(','))),recipe)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_objects_b05_'+k,'#'+a,1,1,32,32,recipe) for k,(n,t,a,w,pose,recipe) in DATA.items()});COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()});SUBJECT_THEMES=MappingProxyType({k:v[1] for k,v in DATA.items()})
+_AUDIO_COMMAND=_command
+
+def _command(b,command):
+    a=command.split();op=a[0]
+    if op=='CLAPSTICK':
+        start=len(b.parts);b.B((0,26,0),(71,6,5),'a')
+        for x in np.arange(-27,33,12):b.B((x,26,3),(6,6,1),'w')
+        vv0=np.array((-35,23,0));t=.3;m=np.array(((math.cos(t),-math.sin(t),0),(math.sin(t),math.cos(t),0),(0,0,1)))
+        for part in b.parts[start:]:vv=part[0][0];vv[:,:3]=(vv[:,:3]-vv0)@m.T+vv0;vv[:,3:]=vv[:,3:]@m.T
+    elif op=='WHEELS':
+        xs=list(map(float,a[1].split(',')));y,z,r=map(float,a[2:5])
+        for x in xs:
+            for zz in (-z,z):b.O((x,y,zz),r,2.2,'d','xy');b.E((x,y,zz),(r*.5,r*.5,2),'m')
+    elif op=='HOOD':
+        w,h,d=map(float,a[1:4]);_face(b,[(-w/2,-h/2,0),(-w/2,h/2,0),(-w*.7,h*.7,d),(-w*.7,-h*.7,d)],'d');_face(b,[(w/2,-h/2,0),(w/2,h/2,0),(w*.7,h*.7,d),(w*.7,-h*.7,d)],'d');_face(b,[(-w/2,h/2,0),(w/2,h/2,0),(w*.7,h*.7,d),(-w*.7,h*.7,d)],'a')
+    elif op=='GEAR':
+        x,y,z,r,n=map(float,a[1:6])
+        for t in np.linspace(0,math.tau,int(n),endpoint=False):b.R((x+(r-1)*math.cos(t),y+(r-1)*math.sin(t),z),(x+(r+1.5)*math.cos(t),y+(r+1.5)*math.sin(t),z),.7,'m')
+    elif op=='PROMPTERGLASS':_face(b,[(-26,-9,19),(26,-9,19),(26,25,-12),(-26,25,-12)],'v');_face(b,[(-28,-12,19),(-28,28,-12),(-28,-12,-18)],'d');_face(b,[(28,-12,19),(28,28,-12),(28,-12,-18)],'d')
+    elif op=='FILMSPIRAL':
+        start=len(b.parts);b.add(b.tube([(r*math.cos(t),0,r*math.sin(t)) for t in np.linspace(0,math.tau*5,300) for r in [3+t*.5]],.7,False,8),c='m');_pose(b,start,p=(33,0,0))
+    elif op=='GLASSLEVELS':
+        for y in (-22,-7,8):b.B((0,y,0),(48,1,34),'v');b.R((-25,y,-18),(25,y,-18),1,'w');b.R((-25,y,18),(25,y,18),1,'w')
+    elif op=='SLOTTEDDRUM':
+        r,h,n=map(float,a[1:4])
+        for t in np.linspace(0,math.tau,int(n),endpoint=False):
+            u=t+math.tau/n*.72;_face(b,[(r*math.cos(t),-9,r*math.sin(t)),(r*math.cos(u),-9,r*math.sin(u)),(r*math.cos(u),-9+h,r*math.sin(u)),(r*math.cos(t),-9+h,r*math.sin(t))],'a')
+    elif op=='MIRRORDRUM':
+        r,n=map(float,a[1:3])
+        for t in np.linspace(0,math.tau,int(n),endpoint=False):u=t+math.tau/n;_face(b,[(r*math.cos(t),-6,r*math.sin(t)),(r*math.cos(u),-6,r*math.sin(u)),(r*math.cos(u),20,r*math.sin(u)),(r*math.cos(t),20,r*math.sin(t))],'m')
+        b.C((0,21,0),r,2,'a')
+    elif op=='FRESNEL':
+        x,y,z,r=map(float,a[1:5]);b.E((x,y,z),(r,r,1),'v')
+        for rr in np.linspace(3,r,7):b.O((x,y,z+1),rr,.45,'m','xy')
+    elif op=='BARNDOORS':
+        _face(b,[(-17,-15,0),(-17,15,0),(-35,23,13),(-35,-23,13)],'a');_face(b,[(17,-15,0),(17,15,0),(35,23,13),(35,-23,13)],'a');_face(b,[(-17,15,0),(17,15,0),(25,33,14),(-25,33,14)],'d');_face(b,[(-17,-15,0),(17,-15,0),(25,-33,14),(-25,-33,14)],'d')
+    elif op=='GOBOS':
+        for t in np.linspace(0,math.tau,6,endpoint=False):
+            x,y=21*math.cos(t),21*math.sin(t);b.O((x,y,0),9,1,'w','xy')
+            for u in np.linspace(0,math.tau,5,endpoint=False):b.R((x,y,0),(x+8*math.cos(u),y+8*math.sin(u),0),.6,'m')
+    elif op=='BUBBLERINGS':
+        for t in np.linspace(0,math.tau,10,endpoint=False):x,y=17*math.cos(t),7+17*math.sin(t);b.O((x,y,0),4,.7,'a','xy');b.R((0,7,0),(x,y,0),.6,'m')
+    elif op=='CYC':
+        profile=[(-26,20),(-26,-10),(-24,-17),(-18,-23),(-10,-26),(23,-26)]
+        for (z,y),(zz,yy) in zip(profile,profile[1:]):_face(b,[(-37,y,z),(37,y,z),(37,yy,zz),(-37,yy,zz)],'a')
+    else:_AUDIO_COMMAND(b,command)
+
+
+_INDUSTRY_ROWS=r"""
+blast_furnace|제철 고로|industry|9C654F|527D91|.03,.42,.13|L 0 0 0 0,-29/20,-29/25,-15/21,12/13,28/9,34/0,34 a;C 0 37 0 13 6 m;R -30 -30 0 -30 22 0 2 m;R 30 -30 0 30 22 0 2 m;R -30 22 0 30 22 0 2 m;T 9,34,0/25,42,0/36,34,0/36,-5,0 3 w;T 0,-25,20/0,-32,35/0,-32,43 2.5 g;B 0 -35 0 69 6 47 m;G -17 -10 22 5 1 8 0 3 3 4 d
+cupola_furnace|주물 용선로|industry|567F94|CC9B57|.03,.36,.15|C 0 4 0 18 59 a;C 0 36 0 21 7 w;R -13 -27 -13 -13 -39 -13 3 m;R 13 -27 -13 13 -39 -13 3 m;R -13 -27 13 -13 -39 13 3 m;R 13 -27 13 13 -39 13 3 m;B 0 16 19 18 14 3 d;B 0 -20 20 14 7 7 w;T 0,-23,20/0,-28,35/0,-28,42 2.5 g;O 0 -11 0 20 2 m xz;R 18 -11 0 30 -11 0 4 m
+bessemer_converter|전로|industry|B47D49|4D7B92|-.30,.37,.14|L 0 0 0 0,-23/16,-23/25,-10/25,14/14,28/10,32/8,30/11,26/22,12/22,-8/0,-20 a;R -33 0 0 -23 0 0 5 m;R 23 0 0 33 0 0 5 m;B -33 -21 0 10 43 29 w;B 33 -21 0 10 43 29 w;B 0 -44 0 79 5 37 m;O 35 0 0 11 2 d yz
+electric_arc_furnace|전기 아크로|industry|7B5E91|D5AD65|.04,.49,.13|L 0 0 0 0,-22/26,-22/30,0/27,15/0,15 a;C 0 17 0 29 5 m;R -10 18 0 -10 43 0 3 d;R 10 18 0 10 43 0 3 d;R 0 18 -13 0 43 -13 3 d;B 0 44 -2 34 5 21 w;R -26 -13 0 -38 -18 0 4 m;B 0 -28 0 58 7 39 w;T 29,3,0/43,14,0/43,26,0 4 m
+continuous_caster|연속 주조기|industry|438C86|D4AC5C|.03,.46,.13|B -18 30 0 27 11 25 a;L -18 0 0 0,36/16,36/13,48/0,48 m;B -18 16 0 23 8 23 w;CASTPATH;R -35 -29 -13 -35 31 -13 2 m;R -1 -29 -13 -1 31 -13 2 m;B 24 -31 0 49 5 28 a;G 8 -26 0 8 1 6 0 3 3 27 m
+rolling_mill|금속 압연기|industry|547FA2|D6AE61|.03,.44,.14|B -31 0 0 12 65 33 a;B 31 0 0 12 65 33 a;B 0 34 0 75 6 33 a;ROLLPAIR 0 0 0 24 58;B 0 -35 0 79 8 41 w;B 0 -1 29 43 2 33 m;C -21 41 0 4 10 m;C 21 41 0 4 10 m
+metal_extrusion_press|금속 압출 프레스|industry|B26B4C|4E7F94|.04,.56,.13|B -34 -6 0 13 38 35 a;B 31 -6 0 11 38 35 a;R -31 10 -12 28 10 -12 2 m;R -31 -20 -12 28 -20 -12 2 m;R -31 10 12 28 10 12 2 m;R -31 -20 12 28 -20 12 2 m;R -30 -5 0 0 -5 0 10 w;R 0 -5 0 25 -5 0 4 m;R 37 -5 0 51 -5 0 2.5 g;B 0 -29 0 82 7 45 a
+wire_drawing_bench|금속 인발대|industry|4C9182|D2AC63|.03,.62,.12|B 0 -19 0 98 8 25 a;B -37 -3 0 12 27 29 w;R -30 -4 0 39 -4 0 .8 g;B 24 -8 0 15 13 19 w;R -44 -15 -9 44 -15 -9 1.5 m;R -44 -15 9 44 -15 9 1.5 m;B -37 -30 0 11 17 31 a;B 36 -30 0 11 17 31 a;O -49 -4 0 12 1.3 m yz
+forging_power_hammer|동력 단조 해머|industry|687FA3|D2A85A|.04,.38,.14|B 0 -37 0 59 8 44 a;B 0 -26 0 24 15 23 m;B -22 0 -5 12 61 27 a;B 22 0 -5 12 61 27 a;B 0 31 -5 55 11 31 a;R 0 27 -5 0 6 -5 6 m;B 0 2 -5 24 15 23 w;B 0 -17 0 17 5 15 g;R 25 19 0 35 19 0 2 d;O 36 19 0 11 2 w yz
+sheet_metal_guillotine|판금 전단기|industry|B66A6C|D6B97A|.04,.46,.13|B 0 -28 0 73 9 41 a;B -31 -3 -10 11 43 23 a;B 31 -3 -10 11 43 23 a;B 0 21 -10 73 8 25 w;B 0 1 0 59 15 5 m;B 0 -9 13 59 3 35 w;R -25 23 -10 -25 36 -10 3 m;R 25 23 -10 25 36 -10 3 m;G -22 -5 5 8 1 6 0 2 8 2 d
+press_brake|판금 절곡기|industry|438A9B|D5B76B|.04,.49,.14|B -30 -4 0 12 65 31 a;B 30 -4 0 12 65 31 a;B 0 28 0 72 9 32 a;B 0 -31 0 76 8 41 w;B 0 6 4 57 19 9 w;BENDDIE;B 0 -7 4 53 3 26 m;R -21 34 0 -21 43 0 3 m;R 21 34 0 21 43 0 3 m
+metal_spinning_lathe|금속 스피닝 선반|industry|B18746|4D7E92|.03,.56,.14|B 0 -22 0 91 9 30 a;B -34 -2 0 21 32 31 a;B 28 -7 0 15 22 23 w;R -23 -3 0 22 -3 0 3 m;SPINWORK;R 11 -7 12 28 5 21 1.4 m;B 9 -12 16 12 10 14 w;O -35 17 0 10 1.5 d xz;B -32 -34 0 13 17 35 a;B 30 -34 0 13 17 35 a
+injection_molding_machine|플라스틱 사출성형기|industry|4F8D7C|D6B56F|.04,.52,.14|B 0 -22 0 96 12 34 a;B -30 1 0 16 38 33 a;B 7 1 0 12 38 33 w;R -26 -10 -12 3 -10 -12 2 m;R -26 13 -12 3 13 -12 2 m;R -26 -10 12 3 -10 12 2 m;R -26 13 12 3 13 12 2 m;B -10 1 0 15 26 22 m;R 13 -1 0 42 -1 0 7 a;L 29 0 0 4,4/4,13/13,31/12,31/3,13/3,4 w;B 30 -11 0 30 11 25 a
+blow_molding_machine|중공 블로 성형기|industry|94658A|D3B46B|.04,.43,.13|B 0 -29 0 70 9 41 a;B -29 -1 0 10 51 36 a;B 29 -1 0 10 51 36 a;B 0 27 0 68 8 36 w;B -15 -3 0 15 33 25 m;B 15 -3 0 15 33 25 m;L 0 0 0 0,-16/6,-16/7,-10/7,4/3,10/3,20/0,20 v;R 0 26 0 0 16 0 2 m;R -23 -21 -13 23 -21 -13 2 m
+rotational_molding_machine|회전 성형기|industry|C18A3F|4E7D92|.05,.48,.14|B 0 -31 0 70 8 44 a;R 0 -27 0 0 0 0 4 m;O 0 10 0 28 2.5 a xy;O 0 10 0 19 2.5 w yz;E 0 10 0 12 16 11 m;B 31 9 0 13 17 19 d;R -28 10 0 -36 10 0 3 m
+vacuum_thermoformer|진공 열성형기|industry|4C8CA5|D9BD7E|.04,.58,.14|B 0 -24 0 67 17 49 a;B 0 -12 0 57 5 39 w;THERMOFORM;R -27 -9 -19 -27 26 -19 2 m;R 27 -9 -19 27 26 -19 2 m;B 0 28 -6 63 6 37 a;G -22 24 -7 9 1 5 0 2 2 25 g;DIAL 24 -24 26 4 w
+rubber_calender|고무 캘린더 롤|industry|AF6656|D7B575|.04,.46,.13|B -31 0 0 13 72 35 a;B 31 0 0 13 72 35 a;ROLL 0 -22 0 10 54 m;ROLL 0 0 0 10 54 m;ROLL 0 22 0 10 54 m;B 0 -39 0 78 7 45 w;T -27,0,12/0,0,12/25,-20,12/40,-22,12 1.5 d
+vulcanizing_press|고무 가황 프레스|industry|567C9B|D6AF63|.04,.41,.13|B 0 -31 0 65 9 45 a;B 0 31 0 65 9 45 a;R -25 -27 -16 -25 27 -16 3 m;R 25 -27 -16 25 27 -16 3 m;R -25 -27 16 -25 27 16 3 m;R 25 -27 16 25 27 16 3 m;B 0 -11 0 49 9 33 w;B 0 12 0 49 9 33 w;C 0 -23 0 10 13 m;O 0 -4 0 16 3 d xz
+ glass_lehr|유리 서냉로|industry|468E85|D0AC64|.04,.61,.14|B 0 -21 0 97 9 35 a;B 0 -1 -15 75 35 4 a;B 0 18 0 75 4 35 a;B 0 -1 15 75 35 4 a;G -44 -14 0 16 1 6 0 3 3 30 m;B -44 -33 0 10 21 39 w;B 44 -33 0 10 21 39 w;R -20 20 -8 -20 34 -8 3 m;R 20 20 -8 20 34 -8 3 m
+ float_glass_bath|플로트 유리 성형조|industry|B47D4B|547F94|.03,.70,.13|B 0 -15 0 95 12 47 a;B -44 -1 0 7 20 47 w;B 44 -1 0 7 20 47 w;B 0 -1 -21 84 20 5 w;B 0 -1 21 84 20 5 w;B 0 -6 0 83 2 36 m;B 13 -3 0 52 1 29 v;B -27 -2 0 19 1 29 g;R 44 -2 -15 51 -2 -15 2 m
+paper_pulper|제지 펄퍼|industry|497E9D|D5B877|.04,.44,.15|L 0 0 0 0,-20/21,-20/29,21/27,21/19,-17/0,-17 a;B 0 -25 0 48 7 41 w;R -26 25 0 26 25 0 2 m;R 0 -14 0 0 31 0 2 m;B 0 34 0 17 11 19 d;T 20,-16,0/35,-16,0/35,-28,0 3 m;PULPBLADES
+paper_machine|연속 초지기|industry|55978D|D6B577|.04,.67,.13|B 0 -21 0 107 8 41 a;ROLL -37 -8 0 10 34 m;ROLL 12 -8 0 10 34 m;ROLL 37 3 0 15 34 w;B -13 1 0 49 1 31 w;R -39 -12 -20 -39 15 -20 2 a;R -39 15 -20 -14 15 -20 2 a;B -32 9 0 20 8 31 a;R 38 20 0 38 35 0 2 m;O 38 36 0 9 1.5 a yz
+corrugator|골판지 성형기|industry|BA8A48|4A7D92|.03,.57,.14|B 0 -24 0 96 8 36 a;B -29 -1 -18 13 45 5 a;B 29 -1 -18 13 45 5 a;ROLL -10 4 0 14 37 m;ROLL 15 -9 0 14 37 m;CORRUGATEDSHEET;ROLL -35 -13 0 9 34 w;ROLL 37 -13 0 9 34 w;B -35 -35 0 12 16 41 a;B 35 -35 0 12 16 41 a
+cement_rotary_kiln|시멘트 회전 소성로|industry|B96D51|D2B26A|.04,.55,.13|R -43 5 0 43 -7 0 13 a;O -25 2 0 15 2 m yz;O 25 -4 0 15 2 m yz;B -25 -23 0 17 21 34 w;B 25 -26 0 17 21 34 w;B -47 5 0 11 31 36 w;R -50 6 0 -59 6 0 6 d;B 46 -11 0 12 17 33 a;R 45 -1 0 45 28 0 3 m
+ball_mill|볼 밀|industry|56809E|D3B775|.05,.54,.14|R -31 0 0 31 0 0 22 a;O -25 0 0 23 2 w yz;O 25 0 0 23 2 w yz;B -28 -27 0 15 13 41 m;B 28 -27 0 15 13 41 m;R -31 0 0 -44 0 0 5 m;B -47 -6 0 17 21 23 w;BALLWINDOW
+industrial_cyclone|산업용 사이클론 집진기|industry|4A9286|D8B568|.04,.40,.14|L 0 0 0 4,-28/4,-17/20,1/20,30/18,30/18,2/3,-17/3,-28 a;R -18 20 0 -38 20 0 6 w;R 0 30 0 0 44 0 6 m;R -20 -30 -13 -20 1 -13 2 m;R 20 -30 -13 20 1 -13 2 m;R -20 -30 13 -20 1 13 2 m;R 20 -30 13 20 1 13 2 m;B 0 -34 0 17 8 17 d
+filter_press|산업용 필터 프레스|industry|996786|D5B574|.04,.55,.14|B -36 -8 0 11 43 37 a;B 36 -8 0 11 43 37 a;R -31 3 -15 31 3 -15 2 m;R -31 3 15 31 3 15 2 m;FILTERPLATES;R 36 -7 0 51 -7 0 5 m;B 0 -33 0 91 7 43 a;B 0 -22 0 62 3 26 w
+spray_dryer|분무 건조기|industry|B38245|558198|.04,.41,.14|L 0 0 0 4,-30/5,-20/26,2/26,28/0,28 a;C 0 32 0 11 8 w;R 0 36 0 0 46 0 4 m;R -26 13 0 -41 13 0 6 w;T 24,14,0/36,14,0/36,-12,0 4 m;C 36 -21 0 8 15 w;R -21 -33 -14 -21 0 -14 2 m;R 21 -33 14 21 0 14 2 m
+ distillation_column|산업 증류탑|industry|547BA2|D4B470|.03,.34,.13|C 0 0 0 13 79 a;O 0 -24 0 14 1.2 m xz;O 0 -3 0 14 1.2 m xz;O 0 18 0 14 1.2 m xz;C 0 -42 0 21 5 w;R 18 -35 0 18 32 0 1.5 m;G 18 -31 0 1 17 0 4 9 1 2 m;T 0,41,0/27,41,0/27,3,0 3 w;C 27 -5 0 6 14 w;T -12,-29,0/-27,-29,0/-27,-39,0 3 m
+powder_ribbon_blender|리본형 분체 혼합기|industry|A36A51|4F8398|.04,.60,.14|B 0 -15 0 65 5 34 a;B 0 -4 -17 65 22 4 a;B 0 -4 17 65 22 4 a;B -31 -4 0 4 22 34 a;B 31 -4 0 4 22 34 a;RIBBON;R -36 -3 0 36 -3 0 2 m;B 43 -5 0 15 17 23 w;B -25 -30 0 7 26 31 a;B 25 -30 0 7 26 31 a
+screw_conveyor|스크루 컨베이어|industry|4D8F84|D7B16B|.04,.60,.14|B 0 -10 0 96 5 23 a;B 0 -3 -13 96 14 3 a;B 0 -3 13 96 14 3 a;R -45 0 0 45 0 0 2 m;SCREWFLIGHT;B -34 -25 0 7 28 31 w;B 34 -25 0 7 28 31 w;B -52 -3 0 15 18 22 w;L 34 0 0 4,2/4,10/14,26/13,26/3,10/3,2 a
+"""
+for row in _INDUSTRY_ROWS.strip().splitlines():
+    k,n,t,a,w,pose,recipe=row.strip().split('|');DATA[k]=(n,t,a,w,tuple(map(float,pose.split(','))),recipe)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_objects_b05_'+k,'#'+a,1,1,32,32,recipe) for k,(n,t,a,w,pose,recipe) in DATA.items()});COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()});SUBJECT_THEMES=MappingProxyType({k:v[1] for k,v in DATA.items()})
+_STAGE_COMMAND=_command
+
+def _command(b,command):
+    a=command.split();op=a[0]
+    if op=='ROLL':
+        x,y,z,r,w=map(float,a[1:6]);b.R((x,y,z-w/2),(x,y,z+w/2),r,a[6]);b.R((x,y,z-w/2-4),(x,y,z+w/2+4),r*.3,'m')
+    elif op=='ROLLPAIR':
+        x,y,z,r,w=map(float,a[1:6]);b.R((x-w/2,y-r*.55,z),(x+w/2,y-r*.55,z),r*.5,'m');b.R((x-w/2,y+r*.55,z),(x+w/2,y+r*.55,z),r*.5,'m')
+    elif op=='CASTPATH':
+        pts=[(-18,14,0),(-18,-2,0),(-14,-13,0),(-5,-22,0),(10,-25,0),(42,-25,0)];b.add(b.tube(pts,2.2,False,10),c='g')
+        for x,y,z in pts:b.R((x,y,-12),(x,y,12),4,'m')
+    elif op=='BENDDIE':
+        _face(b,[(-28,-17,-10),(28,-17,-10),(28,-11,0),(-28,-11,0)],'m');_face(b,[(-28,-11,0),(28,-11,0),(28,-17,10),(-28,-17,10)],'m');_face(b,[(-27,-7,-15),(27,-7,-15),(27,-12,0),(-27,-12,0)],'w')
+    elif op=='SPINWORK':
+        start=len(b.parts);b.L((0,0,0),[(0,0),(8,0),(14,10),(15,21),(13,21),(12,10),(6,2),(0,2)],'m');_pose(b,start,0,0,-math.pi/2,p=(-15,-3,0))
+    elif op=='THERMOFORM':
+        b.B((0,-8,0),(45,1,27),'v');b.E((-10,-5,0),(9,8,10),'v');b.E((11,-5,0),(7,8,10),'v');b.B((0,-7,-15),(53,4,3),'m');b.B((0,-7,15),(53,4,3),'m')
+    elif op=='PULPBLADES':
+        for t in (0,math.pi*.5,math.pi,math.pi*1.5):_face(b,[(0,-10,0),(17*math.cos(t),-10,17*math.sin(t)),(17*math.cos(t+.35),-6,17*math.sin(t+.35))],'m')
+    elif op=='CORRUGATEDSHEET':
+        for x in np.linspace(-33,33,24)[:-1]:_face(b,[(x,1+2*math.sin(x),-14),(x,1+2*math.sin(x),14),(x+2.87,1+2*math.sin(x+2.87),14),(x+2.87,1+2*math.sin(x+2.87),-14)],'w')
+    elif op=='BALLWINDOW':
+        b.O((0,0,23),12,2,'w','xy')
+        for x,y in ((-6,-4),(3,-7),(0,3),(7,3)):b.E((x,y,23),(4,4,3),'m')
+    elif op=='FILTERPLATES':
+        for x in np.linspace(-25,25,13):b.B((x,-7,0),(2,34,31),'w' if int(x)%2 else 'm')
+    elif op=='RIBBON':
+        for sign in (-1,1):b.add(b.tube([(x,-3+sign*8*math.sin(x*.2),sign*8*math.cos(x*.2)) for x in np.linspace(-27,27,180)],1,False,8),c='m')
+    elif op=='SCREWFLIGHT':
+        for i in range(180):
+            t=i*math.tau*6/180;u=(i+1)*math.tau*6/180;x=-43+i*86/180;xx=-43+(i+1)*86/180;_face(b,[(x,2*math.cos(t),2*math.sin(t)),(x,10*math.cos(t),10*math.sin(t)),(xx,10*math.cos(u),10*math.sin(u)),(xx,2*math.cos(u),2*math.sin(u))],'m')
+    else:_STAGE_COMMAND(b,command)
+
+
+_MARINE_ROWS=r"""
+mooring_capstan|계류용 캡스턴|marine|4B8D92|D6B369|.06,.54,.15|C 0 -27 0 27 6 a;L 0 0 0 0,-24/16,-24/11,-17/11,12/18,16/18,21/0,21 m;O 0 -13 0 13 2 d xz;O 0 -7 0 13 2 d xz;B 29 -18 0 19 15 25 w;R 12 -18 0 27 -18 0 4 m
+anchor_windlass|묘쇄 양묘기|marine|B7794D|4F7D92|.04,.48,.14|B 0 -27 0 74 7 39 a;R -32 -7 0 32 -7 0 5 m;O -22 -7 0 17 3 w yz;O 22 -7 0 17 3 w yz;R -11 -7 0 11 -7 0 12 a;B -32 -17 0 9 21 31 a;B 32 -17 0 9 21 31 a;CHAIN -22 -10 13 6;B 0 13 -9 25 15 21 w;R 0 -7 0 0 9 -9 3 m
+mooring_bitts|쌍주 계류 비트|marine|465F83|D5B378|.05,.48,.15|B 0 -25 0 69 8 34 a;C -19 -1 0 10 43 m;C 19 -1 0 10 43 m;C -19 22 0 15 6 a;C 19 22 0 15 6 a;R -22 -2 10 22 -2 10 2 w;R -22 2 -10 22 2 -10 2 w;O -19 4 0 11 1.5 d xz
+roller_fairlead|롤러 페어리드|marine|4D9284|D1AA62|.04,.57,.15|B 0 -22 0 72 6 37 a;R -28 -17 -13 -28 19 -13 3 m;R 28 -17 -13 28 19 -13 3 m;R -28 -17 13 -28 19 13 3 m;R 28 -17 13 28 19 13 3 m;ROLL 0 -12 0 6 57 w;ROLL 0 14 0 6 57 w;C -27 1 0 6 27 m;C 27 1 0 6 27 m;T -43,1,0/0,1,0/43,8,0 2 d
+panama_chock|파나마 초크|marine|B1804C|4D7D92|.06,.45,.14|B 0 -25 0 74 7 35 a;CHOCK;T -39,-7,8/-14,-1,8/11,-1,8/40,13,8 2.3 w
+quick_release_mooring_hook|급속 해제 계류 훅|marine|C99732|477D91|.05,.45,.16|B 0 -27 0 67 8 39 a;B -22 -12 0 11 25 29 w;R -22 -1 -17 -22 -1 17 3 m;T -22,-1,0/-8,7,0/13,7,0/21,16,0/16,23,0/6,22,0 5 a;R -18 -2 -10 26 -2 -10 2 m;B 27 -8 -10 7 17 13 d;O 13 18 1 12 2 w xy
+pneumatic_marine_fender|공기식 선박 방충재|marine|4B596C|D3AE63|.16,.54,.18|R -24 0 0 24 0 0 18 d;E -24 0 0 8 18 18 d;E 24 0 0 8 18 18 d;FENDERNET;O -33 0 0 5 1.5 m yz;O 33 0 0 5 1.5 m yz
+marine_loading_arm|선박 화물 로딩 암|marine|527F9F|D5AE63|.04,.48,.13|B -24 -38 0 29 6 29 a;R -24 -35 0 -24 1 0 5 a;R -24 1 0 0 37 0 4 m;R 0 37 0 29 14 0 4 a;R 29 14 0 37 -9 0 3 m;O -24 1 0 7 2 w xy;O 0 37 0 7 2 w xy;O 29 14 0 6 2 w xy;R 37 -9 0 37 -20 0 4 m;B 37 -22 0 13 6 15 w;R -18 -2 -7 -2 25 -7 1.7 d;E -26 7 -9 7 11 8 w
+ship_gangway|선박 승강 현문 사다리|marine|B98846|4D8096|.04,.60,.15|GANGWAY;B -43 -24 0 9 5 28 a;B 43 14 0 9 5 28 a;R -43 -21 -13 43 17 -13 1.7 m;R -43 -21 13 43 17 13 1.7 m;R -43 -4 -13 43 34 -13 1.5 w;R -43 -4 13 43 34 13 1.5 w;O -42 -29 0 6 1.6 d yz
+pilot_rope_ladder|도선사용 줄사다리|marine|A5774E|D5B974|.08,.37,.17|R -18 -40 0 -18 41 0 1.5 d;R 18 -40 0 18 41 0 1.5 d;G 0 -34 0 1 10 0 7 39 3 9 a;B 0 15 0 67 4 9 w;T -18,41,0/-29,47,0/-35,40,0 1.5 d;T 18,41,0/29,47,0/35,40,0 1.5 d
+lifeboat_davit|구명정 진수 데빗|marine|C07949|4D7F93|.05,.49,.15|B 0 -35 0 81 8 38 a;DAVIT -27;DAVIT 27;R -27 30 11 -27 -8 11 1 m;R 27 30 11 27 -8 11 1 m;T -27,-8,11/-27,-14,11/-23,-14,11 1.5 w;T 27,-8,11/27,-14,11/23,-14,11 1.5 w;B 0 -25 -4 21 12 23 w;O 0 -18 9 8 1.4 m xy
+ dry_dock|선박 건조 도크|marine|8B9B99|4E8197|.04,.70,.14|B 0 -24 0 93 9 61 a;B 0 -4 -28 93 36 7 a;B 0 -4 28 93 36 7 a;B -43 -4 0 7 36 53 a;DOCKBLOCKS;B 44 -11 0 5 20 55 w;R -40 17 -29 40 17 -29 1 m;R -40 17 29 40 17 29 1 m
+hydrophone_array|수중 청음기 배열|marine|4A8E95|D8B875|.08,.52,.17|T -42,0,0/-25,-7,0/0,-9,0/25,-2,0/43,9,0 1.8 d;HYDROPHONES;C -42 3 0 5 11 w;C 43 11 0 5 11 w;O 43 20 0 5 1 m xz
+ship_lift_platform|선박 수직 승강대|marine|547D9E|D4AE69|.04,.58,.14|B 0 -8 0 88 6 45 a;R -37 -32 -24 -37 29 -24 2.5 m;R 37 -32 -24 37 29 -24 2.5 m;R -37 -32 24 -37 29 24 2.5 m;R 37 -32 24 37 29 24 2.5 m;R -37 29 -24 37 29 -24 2.5 w;R -37 29 24 37 29 24 2.5 w;LIFTCABLES;G -28 -3 0 8 1 8 0 5 4 19 w
+slipway_cradle|슬립웨이 선박 거치대|marine|AC7150|4E7F94|.04,.66,.14|SLIPRAILS;B 0 -5 0 46 6 31 a;R -20 -3 -14 -14 16 -14 2.5 w;R 20 -3 -14 14 16 -14 2.5 w;R -20 -3 14 -14 16 14 2.5 w;R 20 -3 14 14 16 14 2.5 w;B 0 0 0 11 5 24 d;WHEELS -16,16 -12 16 5
+floating_pontoon|부유식 작업 폰툰|marine|4B8C83|D5BA7A|.05,.71,.14|B 0 0 0 82 6 53 a;R -31 -12 -19 31 -12 -19 8 w;R -31 -12 19 31 -12 19 8 w;G -33 4 0 12 1 6 0 4 1 49 t;R -34 7 -25 -34 22 -25 1.3 m;R 34 7 -25 34 22 -25 1.3 m;R -34 22 -25 34 22 -25 1.3 m;O -40 4 0 4 1 m xy;O 40 4 0 4 1 m xy
+navigation_buoy|항로 표지 부표|marine|C15B4B|D6BD78|.05,.39,.16|L 0 0 0 0,-26/16,-26/25,-16/25,-10/16,0/0,0 a;R -11 0 -7 -4 30 -3 1.5 m;R 11 0 -7 4 30 -3 1.5 m;R -11 0 7 -4 30 3 1.5 m;R 11 0 7 4 30 3 1.5 m;O 0 10 0 9 1.3 w xz;C 0 31 0 6 6 w;L 0 0 0 0,38/8,38/0,50 a;O 0 -31 0 5 1.2 m xy
+radar_reflector|선박 레이더 반사기|marine|C0C9C6|52829A|.06,.37,.17|REFLECTOR;R 0 -30 0 0 -10 0 2 a;B 0 -34 0 29 5 25 w
+ oil_spill_boom|기름 유출 차단 붐|marine|D39E32|4E7C90|.05,.68,.14|BOOMSEGMENTS;T -42,4,-9/-14,4,0/14,4,0/42,4,9 1.5 m;T -42,-19,-9/-14,-19,0/14,-19,0/42,-19,9 1.5 m
+weir_oil_skimmer|부유식 월류 기름 회수기|marine|4E8F85|D6B06B|.04,.67,.14|O 0 -1 0 27 5 a xz;L 0 0 0 9,-12/9,-5/20,7/18,7/7,-5/7,-12 m;R -24 0 -12 -37 0 -19 4 w;R 24 0 -12 37 0 -19 4 w;T 0,-12,0/0,-18,13/26,-18,29/40,-13,29 3.5 d;B -38 -1 -20 17 8 16 w;B 38 -1 -20 17 8 16 w
+ dredge_cutterhead|준설 커터 헤드|marine|AE7250|D1AA62|.07,.48,.19|CUTTERHEAD;R 0 -30 0 0 -7 0 5 m;O 0 -30 0 11 2 w xz
+ dredge_draghead|준설 드래그 헤드|marine|4D819D|D5B16B|.06,.60,.15|B 0 -6 0 69 14 33 a;B 0 -13 19 71 5 11 w;G -29 -13 25 13 1 5 0 2 6 9 m;R 0 2 -5 0 22 -14 8 m;R -25 0 -7 -11 22 -12 2 w;R 25 0 -7 11 22 -12 2 w;O 0 23 -15 10 2 a xz
+ subsea_manifold|해저 집유 매니폴드|marine|D1A337|4D7E93|.04,.55,.15|B 0 -26 0 78 7 49 a;R -32 -21 -20 -32 21 -20 2 a;R 32 -21 -20 32 21 -20 2 a;R -32 -21 20 -32 21 20 2 a;R 32 -21 20 32 21 20 2 a;B 0 24 0 74 5 45 a;MANIFOLDPIPES;B 0 2 -20 25 18 9 w
+ subsea_christmas_tree|해저 유정 밸브 트리|marine|B97844|527D93|.04,.46,.15|B 0 -33 0 57 7 41 a;C 0 -3 0 8 52 m;R -27 2 0 27 2 0 6 m;R 0 19 -17 0 19 17 5 m;VALVE -21 2 8 7;VALVE 21 2 8 7;VALVE 0 20 21 6;B 0 33 0 21 13 19 w;R -23 -27 -17 -23 30 -17 2 a;R 23 -27 -17 23 30 -17 2 a;R -23 30 -17 23 30 -17 2 a;B 18 -7 -13 14 19 9 d
+ diving_bell|잠수 작업 벨|marine|D0A43A|4F8094|.04,.43,.16|L 0 0 0 25,-25/25,-15/18,25/12,31/0,31 a;O 0 -24 0 25 2 m xz;O 0 38 0 7 1.8 m xy;DIAL 0 6 20 9 w;R -21 -26 -16 -21 29 -16 2 m;R 21 -26 -16 21 29 -16 2 m;R -21 29 -16 21 29 -16 2 m;T 12,30,0/22,40,0/35,36,0/38,21,0 2.5 d
+ decompression_chamber|잠수 감압 챔버|marine|568A9D|D6BC7A|.05,.53,.15|R -29 0 0 29 0 0 20 a;E -29 0 0 6 20 20 a;E 29 0 0 6 20 20 a;O 35 0 0 17 2 m yz;R 35 0 0 38 0 0 13 w;O 40 0 0 8 1.5 d yz;DIAL -12 3 21 7 w;DIAL 12 3 21 7 w;B -21 -26 0 13 13 31 m;B 21 -26 0 13 13 31 m;VALVE -12 26 0 7;VALVE 12 26 0 7
+rov_tether_management|수중 로봇 테더 관리 장치|marine|C89D36|4E7991|.05,.51,.15|B 0 -29 0 66 6 45 a;R -29 -26 -18 -29 27 -18 2.5 a;R 29 -26 -18 29 27 -18 2.5 a;R -29 -26 18 -29 27 18 2.5 a;R 29 -26 18 29 27 18 2.5 a;B 0 29 0 65 5 45 a;REEL 0 0 0 24 21 m;O 0 0 -10 19 3 d xy;O 0 0 10 19 3 d xy;T 19,-10,10/25,-17,18/37,-15,23/42,-28,25 1.5 d;B -27 5 0 12 17 16 w
+ acoustic_release|해저 계류 음향 해제기|marine|CFAC3D|547C93|.11,.33,.15|L 0 0 0 0,-27/8,-27/8,23/5,31/0,31 a;C 0 33 0 5 4 d;B -10 -30 0 4 17 9 m;B 10 -30 0 4 17 9 m;T -10,-35,0/-5,-43,0/4,-43,0/8,-36,0 2.5 m;R -10 -25 0 10 -25 0 2 m;O 0 8 0 9 1.3 w xz;O 0 -13 0 9 1.3 w xz
+ cable_plough|해저 케이블 매설 쟁기|marine|B78049|4F7E94|.04,.60,.15|B -27 -21 0 11 9 51 a;B 27 -21 0 11 9 51 a;R -27 -15 -19 0 15 0 3 m;R 27 -15 -19 0 15 0 3 m;R -27 -15 19 0 15 0 3 m;R 27 -15 19 0 15 0 3 m;B 0 0 0 9 30 15 a;PLOUGHSHARE;T 0,16,-28/0,16,0/0,-21,17/0,-27,27 2 w;O 0 17 -31 5 1.5 m xy
+subsea_cable_repeater|해저 통신 케이블 중계기|marine|4C7D98|D4B671|.28,.41,.32|R -28 0 0 28 0 0 13 m;L 0 0 0 0,-2/2,-2/2,2/0,2 a;R -28 0 0 -43 0 0 5 w;R 28 0 0 43 0 0 5 w;R -43 0 0 -53 0 0 2 d;R 43 0 0 53 0 0 2 d;O -24 0 0 14 1.5 a yz;O 24 0 0 14 1.5 a yz;B 0 -11 0 23 3 15 a
+ seawater_intake_screen|해수 취수 스크린|marine|4C8D87|D5B477|.08,.57,.17|INTAKESCREEN;R 0 -25 -4 0 -25 -25 8 a;O 0 -25 -27 10 2 m xy;R -25 -18 -13 -25 -33 -13 2 w;R 25 -18 13 25 -33 13 2 w
+"""
+for row in _MARINE_ROWS.strip().splitlines():
+    k,n,t,a,w,pose,recipe=row.strip().split('|');DATA[k]=(n,t,a,w,tuple(map(float,pose.split(','))),recipe)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_objects_b05_'+k,'#'+a,1,1,32,32,recipe) for k,(n,t,a,w,pose,recipe) in DATA.items()});COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()});SUBJECT_THEMES=MappingProxyType({k:v[1] for k,v in DATA.items()})
+_INDUSTRY_COMMAND=_command
+
+def _command(b,command):
+    a=command.split();op=a[0]
+    if op=='CHAIN':
+        x,y,z,n=map(float,a[1:5])
+        for i in range(int(n)):b.O((x,y-i*5,z),3,1,'m','xy' if i%2 else 'yz')
+    elif op=='CHOCK':
+        for z in (-8,8):b.add(b.tube([(-23,-19,z),(-28,-9,z),(-23,7,z),(0,14,z),(23,7,z),(28,-9,z),(23,-19,z),(-23,-19,z)],4,False,12),c='m')
+    elif op=='FENDERNET':
+        for x in np.linspace(-25,25,6):b.O((x,0,0),19,1.3,'m','yz')
+        for t in np.linspace(0,math.tau,8,endpoint=False):b.R((-25,19*math.cos(t),19*math.sin(t)),(25,19*math.cos(t),19*math.sin(t)),1.1,'m')
+    elif op=='GANGWAY':
+        for x in np.linspace(-40,40,17):y=-21+(x+43)*38/86;b.B((x,y,0),(5,2,24),'m');b.R((x,y,-13),(x,y+18,-13),.7,'m');b.R((x,y,13),(x,y+18,13),.7,'m')
+    elif op=='DAVIT':
+        x=float(a[1]);b.add(b.tube([(x,-30,-7),(x,4,-7),(x,25,3),(x,30,11)],3,False,12),c='a');b.O((x,30,11),5,1,'m','yz');b.R((x,-24,-8),(x,10,-7),1,'d')
+    elif op=='DOCKBLOCKS':
+        for x in np.linspace(-31,31,9):b.B((x,-16,0),(4,7,13),'w');b.B((x,-16,-17),(4,5,5),'d');b.B((x,-16,17),(4,5,5),'d')
+    elif op=='HYDROPHONES':
+        for i,x in enumerate(np.linspace(-32,32,9)):y=-8+abs(x)*.1;b.E((x,y,0),(3,6,3),'a');b.O((x,y,0),3.2,.5,'w','xz')
+    elif op=='LIFTCABLES':
+        for x in (-37,37):
+            for z in (-24,24):b.R((x,27,z),(x,-5,z),.7,'d');b.O((x,28,z),5,1,'m','xy')
+    elif op=='SLIPRAILS':
+        for z in (-18,18):b.R((-44,-29,z),(44,8,z),2.5,'m')
+        for x in np.linspace(-42,42,12):y=-29+(x+44)*37/88;b.R((x,y,-22),(x,y,22),1.5,'w')
+    elif op=='REFLECTOR':
+        _face(b,[(-25,0,0),(0,-22,0),(25,0,0),(0,22,0)],'m');_face(b,[(0,0,-25),(0,-22,0),(0,0,25),(0,22,0)],'m');_face(b,[(-25,0,0),(0,0,-25),(25,0,0),(0,0,25)],'m')
+    elif op=='BOOMSEGMENTS':
+        for x,z in ((-30,-5),(0,0),(30,5)):b.R((x-13,0,z-2),(x+13,0,z+2),5,'a');_face(b,[(x-14,-3,z-2),(x+14,-3,z+2),(x+14,-20,z+2),(x-14,-20,z-2)],'w')
+    elif op=='CUTTERHEAD':
+        b.O((0,-5,0),25,2,'a','xz');b.O((0,26,0),8,2,'w','xz')
+        for t in np.linspace(0,math.tau,6,endpoint=False):
+            pts=[(r*math.cos(t+y*.035),y,r*math.sin(t+y*.035)) for y in np.linspace(-5,26,24) for r in [25-(y+5)*17/31]];b.add(b.tube(pts,2.5,False,10),c='a')
+            for j in (3,9,15,21):q=np.array(pts[j]);b.R(q,q+np.array((3*math.cos(t),2,3*math.sin(t))),1.7,'m')
+    elif op=='MANIFOLDPIPES':
+        for x in (-22,0,22):b.add(b.tube([(x,-16,19),(x,3,12),(x,3,-12),(x,-16,-19)],3.5,False,12),c='m');b.O((x,-16,21),5,1,'w','xy');b.O((x,-16,-21),5,1,'w','xy');b.C((x,12,0),4,14,'w')
+    elif op=='VALVE':
+        x,y,z,r=map(float,a[1:5]);b.O((x,y,z),r,1.2,'w','xy');b.R((x-r,y,z),(x+r,y,z),.7,'w');b.R((x,y-r,z),(x,y+r,z),.7,'w');b.R((x,y,z-9),(x,y,z),1.5,'m')
+    elif op=='PLOUGHSHARE':_face(b,[(-4,-12,0),(4,-12,0),(8,-34,20),(-8,-34,20)],'m');_face(b,[(-8,-34,20),(8,-34,20),(0,-34,36)],'m')
+    elif op=='INTAKESCREEN':
+        b.O((-30,0,0),15,2,'a','yz');b.O((30,0,0),15,2,'a','yz')
+        for x in np.linspace(-29,29,38):b.O((x,0,0),15,.6,'m','yz')
+        for t in np.linspace(0,math.tau,8,endpoint=False):b.R((-30,14*math.cos(t),14*math.sin(t)),(30,14*math.cos(t),14*math.sin(t)),1,'a')
+    else:_INDUSTRY_COMMAND(b,command)
--- before/src/decade_objects_b06_46.py
+++ after/src/decade_objects_b06_46.py
@@ -0,0 +1,526 @@
+"""31 distinct spacecraft, derived from pinned NASA public 3D resources.
+Original model provenance and usage terms are retained per subject. No mission
+variant/pose is counted as another subject. Arrays are runtime data, not Draco.
+"""
+from pathlib import Path
+from functools import lru_cache
+import hashlib,io,math,sys
+import numpy as np
+from calendar_catalog import ObjectSpec
+DATA = {'apollo_lunar_module': {'name': '아폴로 달착륙선',
+                         'color': '#D2AD5C',
+                         'feature': '네 착륙 다리와 금박 하강단, 각진 승무원실',
+                         'asset': 'spacecraft46/apollo_lunar_module.npz',
+                         'asset_sha256': '7657d0ba6aeadc1b1394a8bf1e6620410da07fb2160d080119f412ec7cea99c2',
+                         'pose': (0.55, 0.2, 0.12),
+                         'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                         'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                         'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Apollo%20Lunar%20Module/Apollo%20Lunar%20Module.glb',
+                                         'source_sha256': '379101dfcee399267addf771709107c35e826b0b9e5233272f123e4c8a585c4e',
+                                         'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                         'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                         'asset_metadata': 'spacecraft46/apollo_lunar_module.npz',
+                                         'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                        'authored view: Codex Orbit.',
+                                         'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'cassini_orbiter': {'name': '카시니 탐사선',
+                     'color': '#D9AD50',
+                     'feature': '큰 안테나와 긴 본체, 측면 관측 장비',
+                     'asset': 'spacecraft46/cassini_orbiter.npz',
+                     'asset_sha256': 'be211a163d4967543d318ad319af5ae9d9de3d59e1c8778bcf6e000e0b9b57ee',
+                     'pose': (0.65, -0.25, 0.2),
+                     'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                     'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                     'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Cassini-Huygens%20%28A%29/Cassini-Huygens%20%28A%29%20%28without%20Hyugens%29.glb',
+                                     'source_sha256': '87424f2c11b8e0c6a212292221e317396735f5e0876b7bb1204351998dd22f2c',
+                                     'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                     'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                     'asset_metadata': 'spacecraft46/cassini_orbiter.npz',
+                                     'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                    'authored view: Codex Orbit.',
+                                     'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'chandra_observatory': {'name': '찬드라 X선 관측선',
+                         'color': '#849EB5',
+                         'feature': '긴 광학 경통과 펼친 태양 전지 날개',
+                         'asset': 'spacecraft46/chandra_observatory.npz',
+                         'asset_sha256': '92600866c2f25f2050defb8a2f09a9a2db7d072f888a6fc384390f1e5d5e68e9',
+                         'pose': (0.35, 0.4, -0.28),
+                         'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                         'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                         'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Chandra%20X-ray%20Observatory/Chandra%20X-ray%20Observatory.glb',
+                                         'source_sha256': '9383f44fc4c6eba73c40b0c2cfe33c08c90f1fb5230274bfdaa98e0c9f116a34',
+                                         'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                         'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                         'asset_metadata': 'spacecraft46/chandra_observatory.npz',
+                                         'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                        'authored view: Codex Orbit.',
+                                         'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'dawn_probe': {'name': '돈 탐사선',
+                'color': '#496FA0',
+                'feature': '크게 펼친 다층 태양전지와 소형 중심체',
+                'asset': 'spacecraft46/dawn_probe.npz',
+                'asset_sha256': 'a610d2b4cf1f8a1b69afc6d871cbffdfb3a31f80ff2df4e78b2c0ba29cfdda18',
+                'pose': (0.65, 0, 0.2),
+                'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Dawn/Dawn.glb',
+                                'source_sha256': '411249aed791994b6a2014894ad6bd7ca0445dbcf6d5342af9edc5df988f04b7',
+                                'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                'asset_metadata': 'spacecraft46/dawn_probe.npz',
+                                'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and authored '
+                                               'view: Codex Orbit.',
+                                'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'deep_impact_probe': {'name': '딥 임팩트 탐사선',
+                       'color': '#B7A264',
+                       'feature': '편측 전지판과 충돌체를 연결한 혜성 관측 구조',
+                       'asset': 'spacecraft46/deep_impact_probe.npz',
+                       'asset_sha256': 'f17ef53cab4fc791c8faab5d923de394a15facb85aa10731e686c5fa6cefe99a',
+                       'pose': (0.48, 0.2, -0.15),
+                       'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                       'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                       'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Deep%20Impact%20%28EPOXI%29/Deep%20Impact.glb',
+                                       'source_sha256': '01a51ff2230be474772c3301ad58f0b95694cf60b0d43f4205f8825bdb654cf8',
+                                       'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                       'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                       'asset_metadata': 'spacecraft46/deep_impact_probe.npz',
+                                       'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                      'authored view: Codex Orbit.',
+                                       'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'deep_space_one': {'name': '딥 스페이스 원',
+                    'color': '#668BB7',
+                    'feature': '양쪽 좁은 태양전지와 이온 추진 탐사선 구조',
+                    'asset': 'spacecraft46/deep_space_one.npz',
+                    'asset_sha256': '36d017e9909a3de3dd5d6d2565baf039e8b7659f65c97d47026de84e27dea972',
+                    'pose': (0.7, -0.1, 0.3),
+                    'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                    'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                    'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Deep%20Space%201/Deep%20Space%201.glb',
+                                    'source_sha256': '86751b676520496d6508c31e3d4baeeb7aca01331fb1e1ad819bb50584c07c12',
+                                    'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                    'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                    'asset_metadata': 'spacecraft46/deep_space_one.npz',
+                                    'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                   'authored view: Codex Orbit.',
+                                    'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'galileo_probe': {'name': '갈릴레오 탐사선',
+                   'color': '#BDA467',
+                   'feature': '펼쳐진 우산형 안테나와 긴 관측 붐',
+                   'asset': 'spacecraft46/galileo_probe.npz',
+                   'asset_sha256': 'd5f44dd5399975c95cd4c5f8af028ec0d5c22269c16639d6a732da345cb94bfb',
+                   'pose': (0.8, 0.2, -0.2),
+                   'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                   'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                   'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Galileo/Galileo.glb',
+                                   'source_sha256': 'd192caaa4973c99187aadf9d4758ac286c564e7edb4d15305787579476eba2f7',
+                                   'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                   'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                   'asset_metadata': 'spacecraft46/galileo_probe.npz',
+                                   'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and authored '
+                                                  'view: Codex Orbit.',
+                                   'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'hubble_telescope': {'name': '허블 우주망원경',
+                      'color': '#B5C8D4',
+                      'feature': '은빛 원통 광학실과 대칭 사각 전지판',
+                      'asset': 'spacecraft46/hubble_telescope.npz',
+                      'asset_sha256': '5be0b696a142477ce57bd9385a97ad530ada8133dc8f305b5dba3c5f47725fef',
+                      'pose': (0.2, 0.3, -0.35),
+                      'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                      'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                      'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Hubble%20Space%20Telescope%20%28A%29/Hubble%20Space%20Telescope%20%28A%29.glb',
+                                      'source_sha256': 'e5ba4de15c7d359ac8fa1ab7e286aff42dec09c0fadae3db99252587f39fa384',
+                                      'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                      'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                      'asset_metadata': 'spacecraft46/hubble_telescope.npz',
+                                      'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                     'authored view: Codex Orbit.',
+                                      'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'insight_lander': {'name': '인사이트 착륙선',
+                    'color': '#C8A15B',
+                    'feature': '원형 태양전지 두 장과 낮은 착륙 다리',
+                    'asset': 'spacecraft46/insight_lander.npz',
+                    'asset_sha256': '36aa10ec396d58dc84b83103b981bb1992cbe44f2e497e5a6b482dc71739ad3a',
+                    'pose': (0.65, 0.15, 0.08),
+                    'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                    'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                    'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/InSight%20Cruise%20Lander/InSight%20Cruise%20Lander%20%28panels%20deployed%29.glb',
+                                    'source_sha256': '4e4c0c8b034de9f265d2e0b52bd7547254b5547eb09edc97e694b3d990849fb8',
+                                    'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                    'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                    'asset_metadata': 'spacecraft46/insight_lander.npz',
+                                    'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                   'authored view: Codex Orbit.',
+                                    'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'webb_telescope': {'name': '제임스 웹 우주망원경',
+                    'color': '#D9AF49',
+                    'feature': '벌집형 금빛 거울과 다층 마름모 차광막',
+                    'asset': 'spacecraft46/webb_telescope.npz',
+                    'asset_sha256': 'ccd699878ccee6514b60e19a92a4ebfe550045e7c787051c2235758cf3c0da47',
+                    'pose': (0.7, -0.25, 0.2),
+                    'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                    'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                    'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/James%20Webb%20Space%20Telescope%20%28A%29/James%20Webb%20Space%20Telescope%20%28A%29.glb',
+                                    'source_sha256': 'ea4a53f71f1e7477d8b90e30d1299b2cb33faea18acdcaf831dc9d3ebf1b7750',
+                                    'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                    'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                    'asset_metadata': 'spacecraft46/webb_telescope.npz',
+                                    'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                   'authored view: Codex Orbit.',
+                                    'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'juno_probe': {'name': '주노 탐사선',
+                'color': '#4965A6',
+                'feature': '세 갈래 방사형 전지판과 중앙 안테나',
+                'asset': 'spacecraft46/juno_probe.npz',
+                'asset_sha256': 'c4319d49edf60811b12f23d7cd100ed8352cfbf8939b7e7c5b9e979586eb71ef',
+                'pose': (0.65, 0.2, -0.12),
+                'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Juno%20%28A%29/Juno%20%28A%29.glb',
+                                'source_sha256': '13f6bd48ff830a1890b21ef6e0182bb1043926feebb77af9733e7374b050367a',
+                                'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                'asset_metadata': 'spacecraft46/juno_probe.npz',
+                                'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and authored '
+                                               'view: Codex Orbit.',
+                                'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'kepler_telescope': {'name': '케플러 우주망원경',
+                      'color': '#A5ABAD',
+                      'feature': '큰 원통형 광학실 옆의 비대칭 곡면 전지판',
+                      'asset': 'spacecraft46/kepler_telescope.npz',
+                      'asset_sha256': '7f8802719fc56bbb923b8e77587fdecaf945362787ed1fa85a95d24ff7e1d79d',
+                      'pose': (0.35, 0.2, 0.32),
+                      'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                      'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                      'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Kepler%20%28A%29/Kepler%20%28A%29.glb',
+                                      'source_sha256': '382014d90e2cf3e1f23e931d233547e652fe3629fddfb5acb8a99e2ceb72ff19',
+                                      'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                      'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                      'asset_metadata': 'spacecraft46/kepler_telescope.npz',
+                                      'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                     'authored view: Codex Orbit.',
+                                      'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'ladee_probe': {'name': '라디 달 탐사선',
+                 'color': '#6A648E',
+                 'feature': '원통형 모듈을 둘러싼 다각 태양전지 몸체',
+                 'asset': 'spacecraft46/ladee_probe.npz',
+                 'asset_sha256': '664a24371874f0caa535054c42e6f2bbdfa35fd6cc440114f0a7fd6a0bc48469',
+                 'pose': (0.2, -0.3, 0.2),
+                 'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                 'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                 'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Lunar%20Atmosphere%20and%20Dust%20Environment%20Explorer%20%28LADEE%29/Lunar%20Atmosphere%20and%20Dust%20Environment%20Explorer%20%28LADEE%29.glb',
+                                 'source_sha256': '92d5c7b782ab620ea0f7eb8e26d1905de43daeffdf6bcae8eaac878f123c59a0',
+                                 'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                 'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                 'asset_metadata': 'spacecraft46/ladee_probe.npz',
+                                 'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and authored '
+                                                'view: Codex Orbit.',
+                                 'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'lro_probe': {'name': '달 정찰 궤도선',
+               'color': '#AD9858',
+               'feature': '긴 편측 태양전지와 꺾인 안테나 마스트',
+               'asset': 'spacecraft46/lro_probe.npz',
+               'asset_sha256': '6b82ba0a13c25dae427f66ee31b36be886c31de8cd5e940929b6e9367c01a2ef',
+               'pose': (0.65, 0.2, -0.3),
+               'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                               'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                               'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Lunar%20Reconnaissance%20Orbiter%20%28A%29/Lunar%20Reconnaissance%20Orbiter%20%28A%29.glb',
+                               'source_sha256': 'b9547bc7c8c37c44675a80c3c3e27b647a9ff1293cf40030ef36f806b9c616b1',
+                               'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                               'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                               'asset_metadata': 'spacecraft46/lro_probe.npz',
+                               'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and authored '
+                                              'view: Codex Orbit.',
+                               'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'messenger_probe': {'name': '메신저 수성 탐사선',
+                     'color': '#C3AF86',
+                     'feature': '넓은 내열 차양과 두 태양전지 날개',
+                     'asset': 'spacecraft46/messenger_probe.npz',
+                     'asset_sha256': 'bdb904f271acff363a9f99f107ffdd2910f891c90769583ebf9392af8752ebc9',
+                     'pose': (0.45, 0.2, 0.18),
+                     'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                     'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                     'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/MErcury%20Surface%2C%20Space%20ENvironment%2C%20GEochemistry%2C%20and%20Ranging%20%28MESSENGER%29/MErcury%20Surface%2C%20Space%20ENvironment%2C%20GEochemistry%2C%20and%20Ranging%20%28MESSENGER%29.glb',
+                                     'source_sha256': 'c0268bfed0910e68a54c45925aea8edfc6e479d8131a849de7949252e01b9875',
+                                     'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                     'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                     'asset_metadata': 'spacecraft46/messenger_probe.npz',
+                                     'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                    'authored view: Codex Orbit.',
+                                     'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'magellan_probe': {'name': '마젤란 금성 탐사선',
+                    'color': '#BC9158',
+                    'feature': '대형 원형 레이더 접시와 긴 골조 본체',
+                    'asset': 'spacecraft46/magellan_probe.npz',
+                    'asset_sha256': '2d7991f9ca7d27be4798868503066161c4d4003f39fc924794f2d830fde0a529',
+                    'pose': (0.8, 0.1, -0.25),
+                    'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                    'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                    'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Magellan/Magellan.glb',
+                                    'source_sha256': '8a7f61e467309865fb2bb3fc3b2d3efbc0898d9e15eb6afb2fd743b7cd9f5084',
+                                    'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                    'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                    'asset_metadata': 'spacecraft46/magellan_probe.npz',
+                                    'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                   'authored view: Codex Orbit.',
+                                    'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'perseverance_rover': {'name': '퍼서비어런스 탐사차',
+                        'color': '#C7B387',
+                        'feature': '여섯 바퀴 로커보기와 관측 마스트, 전면 로봇팔',
+                        'asset': 'spacecraft46/perseverance_rover.npz',
+                        'asset_sha256': 'f45b331012d952e48e7e03bbd8afc64ce974adefa6d4c046d5c802c3599b716b',
+                        'pose': (0.48, 0.2, 0.12),
+                        'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                        'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                        'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Mars%202020%20Perseverance%20Rover/Mars%202020%20Perseverance%20Rover.glb',
+                                        'source_sha256': '10db7c03a5e63a5a3b3e7baa6243aa4918ba045fa8ff0a731d0217491adc727f',
+                                        'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                        'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                        'asset_metadata': 'spacecraft46/perseverance_rover.npz',
+                                        'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                       'authored view: Codex Orbit.',
+                                        'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'near_shoemaker': {'name': '니어 슈메이커 탐사선',
+                    'color': '#657EAE',
+                    'feature': '네 갈래 사각 전지판과 원형 고이득 안테나',
+                    'asset': 'spacecraft46/near_shoemaker.npz',
+                    'asset_sha256': '8617217e2c049727ec1ae0db64ce0376502493145517722d37d42e42c2018006',
+                    'pose': (0.65, -0.15, 0.3),
+                    'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                    'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                    'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/NEAR%20Shoemaker/NEAR%20Shoemaker.glb',
+                                    'source_sha256': 'f3de2f87c97685b207be97e80d7cdca37d1567dd68204e1feb2d85f90e3adb0c',
+                                    'repository_commit': '11ebb4ee043715aefbba6aeec8a61746fad67fa7',
+                                    'usage_url': 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
+                                    'asset_metadata': 'spacecraft46/near_shoemaker.npz',
+                                    'attribution': '3D geometry: NASA / NASA-3D-Resources. Pixel rendering and '
+                                                   'authored view: Codex Orbit.',
+                                    'adaptation': '원본 정적 자세의 삼각형 메시를 보존하고 재질 묶음·텍스처 색 수·대표 시점을 위젯용으로 변환함.'}},
+ 'osiris_rex_probe': {'name': '오시리스 렉스 탐사선',
+                      'color': '#9D8D5D',
+                      'feature': '접힌 시료 채취 팔과 두 태양전지 날개',
+                      'asset': 'spacecraft46/osiris_rex_probe.npz',
+                      'asset_sha256': '5e5165fd4d99f66042121136ad3704b49d5651fd75629e9654f323a537e3abd1',
+                      'pose': (0.55, 0.25, -0.12),
+                      'source_info': {'source': 'NASA NASA-3D-Resources / 고정 원본 메시를 픽셀 위젯용으로 변환',
+                                      'license': 'NASA 공개 3D 자료 이용 지침 및 원본 권리 표시 준수',
+                                      'source_url': 'https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7/3D%20Models/Origins%2C%20Spectral%20Interpretation%2C%20Resource%20Identification%2C%20and%20Security%20-%20Regolith%20Explorer%20%28OSIRIS-REx%29/OSIRIS-REx.glb',

```
