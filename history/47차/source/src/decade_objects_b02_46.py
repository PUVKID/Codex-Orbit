"""Second authored everyday-object collection, grouped by real function.

Each recipe lists physical parts for one named object; there is no generic fallback.
The topic manifest partitions original and new subjects without duplicating keys.
"""
from __future__ import annotations
import math
import numpy as np
from calendar_catalog import ObjectSpec

class _Builder:
    def __init__(self,color):
        from calendar_renderer import sphere_mesh,box,lathe,_transformed
        from fruit_surface import surface_tube
        self.sphere=sphere_mesh;self.box=box;self.lathe=lathe;self.transform=_transformed;self.tube=surface_tube;self.parts=[]
        self.colors={'a':tuple(color),'m':(.45,.49,.53),'d':(.018,.025,.033),'w':(.78,.76,.68),'r':(.55,.035,.02),'b':(.025,.10,.37),'g':(.58,.35,.07),'t':(.26,.105,.035),'v':(.18,.39,.43)}
    def add(self,mesh,p=(0,0,0),s=(1,1,1),c='a'):
        self.parts.append((self.transform(mesh,p,s),self.colors[c],.7 if c in 'mg' else .05,.26 if c=='v' else .44))
    def B(self,p,s,c='a'):self.add(self.box(s,min(s)*.1,3),p,c=c)
    def E(self,p,s,c='a'):self.add(self.sphere(1,20,12),p,s,c)
    def R(self,a,b,r=1,c='m'):self.add(self.tube([a,b],r,False,10),c=c)
    def O(self,p,r,minor=1,c='m',plane='xy'):
        pts=[]
        for i in range(32):
            a=math.tau*i/32;x,y=r*math.cos(a),r*math.sin(a);q=(x,y,0) if plane=='xy' else (x,0,y) if plane=='xz' else (0,x,y);pts.append(np.asarray(p)+q)
        self.add(self.tube(pts,minor,True,10),c=c)
    def C(self,p,r,h,c='m'):self.add(self.lathe([(0,-h/2),(r,-h/2),(r,h/2),(0,h/2)],32),p,c=c)
    def L(self,p,profile,c='a'):self.add(self.lathe(profile,32),p,c=c)
    def P(self,points,depth,c='a'):
        vs=[];ix=[];n=len(points)
        for z,sign in ((-depth/2,-1),(depth/2,1)):
            start=len(vs)
            for x,y in points:vs.append((x,y,z,0,0,sign))
            for j in range(1,n-1):ix.extend((start,start+j,start+j+1) if sign==1 else (start,start+j+1,start+j))
        for j in range(n):
            a=np.array(points[j]);b=np.array(points[(j+1)%n]);normal=np.array([b[1]-a[1],a[0]-b[0],0.]);normal/=np.linalg.norm(normal);start=len(vs)
            for p,z in ((a,-depth/2),(b,-depth/2),(b,depth/2),(a,depth/2)):vs.append((*p,z,*normal))
            ix.extend((start,start+1,start+2,start,start+2,start+3))
        self.add((np.array(vs,dtype='f4'),np.array(ix,dtype='u4')),c=c)
    def grid(self,p,nx,ny,step,s,c='m'):
        for i in range(nx):
            for j in range(ny):self.B((p[0]+i*step[0],p[1]+j*step[1],p[2]),s,c)
    def wheels(self,xs=(-15,15),y=-13,z=10,r=6):
        for x in xs:
            for zz in (-z,z):self.O((x,y,zz),r,1.5,'d');self.E((x,y,zz),(2,2,2),'m')

# group|key|Korean name|explicit dimensional recipe. Commands use xyz then size.
_DATA = r'''
workshop|ball_peen_hammer|볼핀망치|B 0 -8 0 4 31 4 t;B -4 12 0 15 7 7 m;E 7 12 0 5 5 5 m
workshop|adze|자귀|R 0 -25 0 0 13 0 1.5 t;B 0 12 6 16 3 18 m;B 0 13 -6 6 6 9 m
workshop|wood_plane|대패|B 0 -6 0 39 9 15 t;B 0 -12 0 40 1 16 m;B 0 4 0 5 17 12 m;O -12 6 0 6 1.8 t xy;E 13 3 0 4 6 4 t
workshop|spokeshave|스포크셰이브|B 0 0 0 16 7 10 m;R -8 0 0 -26 2 0 2 t;R 8 0 0 26 2 0 2 t;B 0 -4 2 12 2 8 m;E -5 6 0 2 3 2 m;E 5 6 0 2 3 2 m
workshop|wood_chisel|목공끌|B 0 -16 0 6 20 5 t;R 0 -5 0 0 4 0 1.6 m;B 0 15 0 9 22 2 m
workshop|gimlet|송곳|R 0 -27 0 0 12 0 1 m;R -12 15 0 12 15 0 3 t;O 0 -7 0 2 0.4 m xz
workshop|coping_saw|실톱|R -15 -12 0 -15 17 0 1.5 m;R -15 17 0 18 17 0 1.5 m;R 18 17 0 18 -12 0 1.5 m;R -15 -12 0 18 -12 0 0.35 m;B -15 -23 0 5 18 5 t
workshop|brace_drill|목공핸드브레이스|R 0 -26 0 0 -9 0 1.2 m;R 0 -9 0 12 -1 0 1.5 m;R 12 -1 0 12 13 0 2 t;R 12 13 0 0 20 0 1.5 m;E 0 25 0 5 4 5 t
workshop|bolt_cutter|볼트절단기|R -2 4 0 -13 -27 0 2 r;R 2 4 0 13 -27 0 2 r;B 0 7 0 11 7 5 m;R -4 8 0 -7 20 0 2 m;R 4 8 0 7 20 0 2 m;R -7 20 0 -2 23 0 1.5 m;R 7 20 0 2 23 0 1.5 m
workshop|rivet_gun|리벳건|B 0 9 0 17 7 9 m;R -5 6 0 -13 -20 0 2 d;R 5 6 0 13 -20 0 2 d;R 0 12 0 0 23 0 1.5 m;E 0 3 2 2 2 2 m
workshop|wire_stripper|와이어스트리퍼|R -7 -24 0 -3 4 0 2 r;R 7 -24 0 3 4 0 2 r;B -4 13 0 4 19 3 m;B 4 13 0 4 19 3 m;O 0 14 0 2 0.5 d xy
workshop|ratchet_socket_wrench|라쳇복스렌치|R 0 -27 0 0 9 0 2 m;O 0 16 0 7 2 m xy;C 0 16 0 4 8 m;B 0 -19 0 5 17 5 d
workshop|hex_key|육각렌치|R -11 -24 0 -11 20 0 2 m;R -11 20 0 16 20 0 2 m
workshop|pipe_cutter|파이프커터|R -8 14 0 -16 14 0 3 m;R -16 14 0 -16 -13 0 3 m;R -16 -13 0 10 -13 0 3 m;R 8 -23 0 8 11 0 1.4 m;O 8 12 0 4 1.5 m xy;B 8 -23 0 13 4 7 d
workshop|tile_cutter|타일절단기|B 0 -15 0 43 5 20 m;R -20 -8 -6 20 -8 -6 1.1 m;R -20 -8 6 20 -8 6 1.1 m;B 0 -7 0 8 6 16 m;R 0 -3 0 -9 23 0 1.5 r;O 0 -10 0 3 1 m yz
kitchen|cleaver|중식도|B 0 10 0 22 23 2 m;B 0 -16 0 5 23 5 t;O -7 18 1 1 0.4 d xy
kitchen|peeler|감자칼|B 0 -16 0 5 22 4 d;R -8 9 0 -3 -5 0 1.4 m;R 8 9 0 3 -5 0 1.4 m;B 0 9 0 17 3 2 m
kitchen|garlic_press|마늘다지기|B 0 8 0 13 12 11 m;R -5 2 0 -9 -25 0 2 m;R 5 2 0 9 -25 0 2 m;B 0 14 0 10 2 9 d
kitchen|potato_masher|감자으깨개|B 0 19 0 5 17 5 t;R 0 10 0 0 -11 0 1.4 m;O 0 -15 0 11 1 m xz;R -9 -15 -4 9 -15 -4 0.8 m;R -10 -15 2 10 -15 2 0.8 m;R -7 -15 7 7 -15 7 0.8 m
kitchen|kitchen_tongs|주방집게|R -7 -22 0 0 22 0 1.5 m;R 7 -22 0 0 22 0 1.5 m;E -8 -23 0 4 6 1.5 m;E 8 -23 0 4 6 1.5 m
kitchen|skimmer|건지개|R 0 -27 0 0 3 0 1.1 m;O 0 13 0 10 1 m xy;R -8 9 0 8 9 0 0.4 m;R -9 14 0 9 14 0 0.4 m;R -6 19 0 6 19 0 0.4 m
kitchen|fish_slice|생선서빙주걱|B 0 -17 0 5 19 4 t;B 0 4 0 3 23 2 m;B 0 17 0 19 10 2 m
kitchen|pasta_server|파스타국자|R 0 -28 0 0 4 0 1.2 m;O 0 13 0 8 1.5 m xy;R -8 13 0 -12 17 0 1 m;R 8 13 0 12 17 0 1 m;R -5 19 0 -7 24 0 1 m;R 5 19 0 7 24 0 1 m
kitchen|pastry_wheel|페이스트리커터|B 0 -18 0 5 18 5 t;R 0 -9 0 0 10 0 1 m;O 0 17 0 8 1 m xy;E 0 17 0 7 7 0.8 m
kitchen|salad_spinner|샐러드스피너|E 0 -4 0 18 14 18 v;C 0 10 0 19 3 w;C 0 14 0 3 5 w;R 0 17 0 13 17 0 1.3 w;E 13 20 0 3 3 3 r
kitchen|mandoline_slicer|만돌린채칼|B 0 0 0 19 3 43 w;B 0 2 0 17 1 5 m;B 0 3 13 14 4 9 d;R -8 -2 -15 -8 -17 -15 1 m;R 8 -2 -15 8 -17 -15 1 m
kitchen|bamboo_steamer|대나무찜기|C 0 -4 0 18 18 t;C 0 8 0 19 3 t;O 0 13 0 4 1.3 t xy
kitchen|tagine|타진냄비|C 0 -14 0 20 5 t;L 0 0 0 0,-11/19,-11/6,20/4,22/0,22 t;E 0 24 0 4 3 4 t
kitchen|samovar|사모바르|E 0 0 0 13 19 13 g;C 0 -22 0 9 4 g;C 0 21 0 9 3 g;R 0 24 0 0 29 0 2 g;R 11 -8 0 21 -8 0 1.5 g;R 20 -7 0 20 -2 0 1 g;O -17 5 0 5 1 g xy;O 17 5 0 5 1 g xy
kitchen|sugar_tongs|각설탕집게|R 0 21 0 -7 -17 0 1.3 g;R 0 21 0 7 -17 0 1.3 g;E -8 -20 0 3 4 1 g;E 8 -20 0 3 4 1 g
appliances|electric_kettle|전기주전자|E 0 -4 0 12 18 11 w;C 0 -22 0 14 3 d;C 0 14 0 8 3 m;O 15 0 0 10 2 d xy;B 11 16 0 8 4 5 w
appliances|induction_hob|인덕션레인지|B 0 -3 0 43 5 29 d;O -10 0 0 9 0.5 w xz;O 11 0 0 7 0.5 w xz;B 14 0 10 7 0.5 2 r
appliances|electric_hotplate|전기열판|B 0 -6 0 30 10 26 w;C 0 1 0 10 3 d;E 0 -5 14 3 3 1 d;O 0 3 0 6 0.5 m xz
appliances|electric_blanket_controller|전기담요조절기|B 0 0 0 15 28 7 w;O 0 4 4 5 1 d xy;E 0 11 4 1 1 0.5 r;R 0 -14 0 0 -24 0 0.8 d;B 0 -27 0 7 5 4 d
appliances|dehumidifier|제습기|B 0 0 0 27 39 18 w;B 0 -10 10 23 13 1 v;B 0 12 10 22 7 1 d;B 0 21 0 13 2 5 d
appliances|humidifier|가습기|E 0 -11 0 15 9 12 w;E 0 6 0 12 15 10 v;B 0 21 0 9 3 6 w;R 0 23 0 4 26 0 1 v
appliances|air_purifier|공기청정기|C 0 -1 0 13 37 w;C 0 19 0 13 2 d;O 0 21 0 8 0.7 v xz;B 0 -3 13 16 24 1 m
appliances|food_dehydrator|식품건조기|B 0 -15 0 31 8 27 w;B 0 0 0 29 22 25 v;B 0 13 0 32 3 28 w;B 0 17 0 11 4 6 d
accessories|buttonhook|단추끼우개|B 0 -18 0 6 19 5 t;R 0 -8 0 0 15 0 0.8 m;R 0 15 0 5 22 0 0.8 m;R 5 22 0 11 18 0 0.8 m;R 11 18 0 8 13 0 0.8 m
accessories|tatting_shuttle|태팅셔틀|E 0 0 -2 21 6 1.5 t;E 0 0 2 21 6 1.5 t;C 0 0 0 3 7 w;R -18 0 0 -24 1 0 0.5 m
office|quill_pen|깃펜|R -2 -28 0 2 11 0 0.6 t;E 3 12 0 5 18 0.7 w;R 1 -1 1 5 27 1 0.3 t
office|dip_pen|딥펜|R 0 -27 0 0 14 0 1.3 t;L 0 0 0 0,27/2,15/1,12/0,12 g
office|chalk|분필|C 0 0 0 3 43 w;E 0 -22 0 3 1 3 w
office|chalkboard_eraser|칠판지우개|B 0 -2 0 29 7 15 d;B 0 3 0 30 4 16 t
office|inkstone|벼루|B 0 0 0 24 5 39 d;E 0 3 -9 9 0.6 7 v;B 0 3 7 17 0.7 19 m
office|calligraphy_brush|서예붓|R 0 -7 0 0 30 0 1.5 t;L 0 0 0 0,-28/3,-18/3,-7/0,-7 d;O 0 32 0 2 0.5 t xy
office|slide_rule|계산자|B 0 0 0 54 7 3 w;B 0 0 2 50 2 1 t;B 8 0 3 9 10 1 v;R 8 -5 4 8 5 4 0.3 r
office|calculator|계산기|B 0 0 0 21 31 5 d;B 0 10 3 17 6 1 v;G -6 -10 4 4 4 4 4 2.5 2.5 1 w
office|clipboard|클립보드|B 0 0 0 27 39 2 t;B 0 1 2 23 32 0.4 w;B 0 19 3 13 5 2 m
office|ring_binder|링바인더|B 0 0 -2 33 3 41 b;B -15 3 0 3 9 41 b;O -11 5 -12 4 0.6 m xy;O -11 5 12 4 0.6 m xy;B 1 4 1 25 1 36 w
office|letter_opener|편지칼|B 0 -17 0 5 19 4 g;L 0 0 0 0,29/2,17/2,-7/0,-7 m
office|sealing_wax_stamp|봉인도장|C 0 -17 0 8 5 g;R 0 -14 0 0 9 0 2 t;E 0 15 0 6 9 6 t
office|paper_guillotine|작두재단기|B 0 -9 0 36 3 31 t;R -16 -6 -15 -16 24 -15 1.5 m;R -16 24 -15 -16 24 19 1.5 m;B -16 24 20 5 4 9 d
office|book_press|제본프레스|B 0 -19 0 34 4 23 t;B 0 6 0 34 5 23 t;R -12 -16 0 -12 23 0 1.2 m;R 12 -16 0 12 23 0 1.2 m;R -18 24 0 18 24 0 1.3 t;B 0 -10 0 26 11 18 w
office|desk_organizer|책상정리함|B 0 -12 0 37 3 21 t;B -10 -2 0 14 18 18 t;B -10 8 0 10 1 14 d;B 10 -8 0 15 7 18 t;R -12 5 0 -15 27 0 1 r;R -8 5 0 -5 23 0 1 b
office|business_card_holder|명함꽂이|B 0 -7 0 32 3 17 m;B 0 2 -6 32 17 2 m;B 0 -2 7 32 8 2 m;B 0 2 0 27 14 4 w
office|document_scanner|문서스캐너|B 0 -3 0 33 7 41 w;B 0 1 0 29 1 36 v;B 0 6 -17 33 8 5 w;B 12 1 17 3 0.5 3 r
furniture|chaise_longue|긴안락의자|B 0 -6 0 47 7 19 a;E -18 6 0 10 18 10 a;R -19 -10 -7 -19 -23 -7 1.5 t;R 17 -10 7 17 -23 7 1.5 t;R -19 -10 7 -19 -23 7 1.5 t;R 17 -10 -7 17 -23 -7 1.5 t
furniture|ottoman|발받침의자|B 0 0 0 29 13 24 a;R -11 -6 -9 -11 -18 -9 1.4 t;R 11 -6 9 11 -18 9 1.4 t;R -11 -6 9 -11 -18 9 1.4 t;R 11 -6 -9 11 -18 -9 1.4 t
furniture|folding_screen|병풍|B -19 0 1 17 43 2 t;B 0 0 -4 17 43 2 t;B 19 0 1 17 43 2 t;B -19 0 3 13 37 1 w;B 0 0 -2 13 37 1 w;B 19 0 3 13 37 1 w
furniture|shoe_cabinet|신발장|B 0 0 -9 32 39 2 t;B -16 0 0 2 39 19 t;B 16 0 0 2 39 19 t;B 0 18 0 34 2 21 t;B 0 -18 0 34 2 21 t;B 0 0 10 30 34 2 t;R 10 -5 12 10 5 12 0.8 m
furniture|wine_rack|와인보관대|B -18 0 0 3 37 19 t;B 18 0 0 3 37 19 t;B 0 -18 0 39 3 19 t;B 0 18 0 39 3 19 t;G -12 -12 1 3 3 12 12 2 2 19 t
furniture|display_case|유리진열장|B 0 -18 0 34 5 25 t;B 0 2 0 32 35 23 v;B 0 20 0 35 3 26 t;B 0 -1 0 30 1 21 m;B 0 11 0 30 1 21 m
furniture|folding_cot|야전침대|B 0 0 0 53 3 23 a;R -23 0 -10 -12 -20 -10 1 m;R 23 0 -10 12 -20 -10 1 m;R -23 0 10 -12 -20 10 1 m;R 23 0 10 12 -20 10 1 m;R -12 -20 -10 12 -20 -10 1 m
furniture|vanity_table|화장대|B 0 -1 0 39 4 23 t;B 0 20 -9 25 31 3 t;E 0 20 -7 10 13 0.6 m;R -16 -3 -8 -16 -24 -8 1.5 t;R 16 -3 8 16 -24 8 1.5 t;R -16 -3 8 -16 -24 8 1.5 t;R 16 -3 -8 16 -24 -8 1.5 t
furniture|baby_high_chair|아기식탁의자|B 0 1 0 21 3 19 t;B 0 12 -8 21 20 3 t;B 0 10 7 29 3 13 w;R -8 0 -7 -13 -27 -10 1.3 t;R 8 0 7 13 -27 10 1.3 t;R -8 0 7 -13 -27 10 1.3 t;R 8 0 -7 13 -27 -10 1.3 t
furniture|music_stand|악보대|R 0 -24 0 0 9 0 1.3 m;B 0 18 0 35 23 2 d;B 0 6 2 35 2 5 d;R 0 -13 0 -15 -25 9 1 m;R 0 -13 0 15 -25 9 1 m;R 0 -13 0 0 -25 -14 1 m
furniture|step_stool|디딤대|B 0 4 0 28 3 21 t;B 0 -8 12 28 3 11 t;R -12 3 -8 -12 -22 -8 1.4 t;R 12 3 -8 12 -22 -8 1.4 t;R -12 3 8 -12 -22 16 1.4 t;R 12 3 8 12 -22 16 1.4 t
furniture|umbrella_stand|우산꽂이|O 0 18 0 12 1.3 m xz;C 0 -20 0 12 3 m;R -10 -18 0 -10 18 0 0.8 m;R 10 -18 0 10 18 0 0.8 m;R 0 -18 -10 0 18 -10 0.8 m;R 0 -18 10 0 18 10 0.8 m
housecare|squeegee|유리닦이|B 0 15 0 35 4 4 m;B 0 12 0 35 2 2 d;R 0 13 0 0 -24 0 1.5 t
housecare|feather_duster|먼지떨이|B 0 -17 0 4 20 4 t;E -5 10 0 6 17 4 w;E 0 13 0 6 20 5 w;E 5 10 0 6 17 4 w
housecare|lint_roller|먼지제거롤러|R 0 -25 0 0 18 0 1.5 d;C 0 10 0 6 23 w;B 0 -18 0 5 14 5 a
housecare|laundry_basket|빨래바구니|B 0 -15 0 29 3 23 w;B -15 -2 0 2 27 24 w;B 15 -2 0 2 27 24 w;B 0 -2 -12 30 27 2 w;B 0 -2 12 30 27 2 w;B 0 8 13 13 4 1 d
housecare|clothes_drying_rack|빨래건조대|R -20 15 -11 -20 -23 11 1 m;R -20 15 11 -20 -23 -11 1 m;R 20 15 -11 20 -23 11 1 m;R 20 15 11 20 -23 -11 1 m;R -20 15 -11 20 15 -11 1 m;R -20 15 0 20 15 0 1 m;R -20 15 11 20 15 11 1 m
housecare|bathtub_stop|욕조마개|C 0 0 0 12 5 d;O 0 5 0 4 1 m xy;R 0 7 0 17 18 0 0.6 m;O 20 20 0 3 0.7 m xy
housecare|sink_trap|세면대배수트랩|R -11 25 0 -11 -8 0 3.5 w;R -11 -8 0 -6 -17 0 3.5 w;R -6 -17 0 7 -17 0 3.5 w;R 7 -17 0 12 -8 0 3.5 w;R 12 -8 0 12 8 0 3.5 w;R 12 8 0 25 8 0 3.5 w
housecare|shower_caddy|욕실선반|O 0 24 0 6 1 m xy;R -9 20 0 -9 -18 0 0.8 m;R 9 20 0 9 -18 0 0.8 m;B 0 -16 5 25 2 13 m;B 0 3 5 25 2 13 m;B 0 -11 12 25 7 1 m
housecare|soap_dish|비누받침|B 0 -3 0 27 5 17 w;B 0 0 0 23 1 13 v;R -8 1 -6 -8 1 6 0.7 m;R 0 1 -6 0 1 6 0.7 m;R 8 1 -6 8 1 6 0.7 m
housecare|nail_clippers|손톱깎이|B 0 -3 0 9 3 35 m;B 0 2 0 9 2 35 m;R -3 4 -10 -3 9 10 1 m;B 0 10 8 8 2 15 m;B 0 1 18 9 5 2 m
accessories|belt_buckle|허리띠버클|B -13 0 0 3 19 3 m;B 13 0 0 3 19 3 m;B 0 -9 0 29 3 3 m;B 0 9 0 29 3 3 m;R 0 0 -2 13 0 2 1 m;B -23 0 0 17 15 2 t
accessories|suspender_clip|멜빵클립|B 0 0 0 17 21 3 m;B 0 2 3 15 14 2 m;O 0 17 0 7 1.2 m xy;B 0 30 0 13 16 2 d
accessories|cufflink|커프스단추|E 0 8 0 10 4 7 g;R 0 4 0 0 -8 0 1.3 g;B 0 -10 0 15 3 4 g
accessories|brooch|브로치|O 0 0 0 14 2 g xy;E 0 0 0 9 12 3 b;R -11 -7 -4 11 7 -4 0.7 m
accessories|tie_clip|넥타이핀|B 0 0 0 39 3 5 g;B 0 0 -4 35 2 2 g;B -18 0 -2 3 3 6 g
accessories|pocket_watch|회중시계|E 0 0 0 17 17 4 g;E 0 0 4 14 14 0.7 w;R 0 0 5 0 10 5 0.5 d;R 0 0 5 8 -3 5 0.5 d;O 0 22 0 5 1 g xy;C 0 18 0 3 4 g
accessories|wristwatch|손목시계|B 0 0 0 18 19 5 m;B 0 0 3 15 16 1 d;R 0 0 4 0 6 4 0.5 w;R 0 0 4 5 -2 4 0.5 w;B 0 20 0 13 21 2 t;B 0 -20 0 13 21 2 t
accessories|pocket_compass|휴대나침반|C 0 0 0 16 5 g;O 0 3 0 14 1 d xz;R -8 4 -8 8 4 8 1 r;O 0 0 -21 4 1 g xy
accessories|wallet|지갑|B 0 0 0 32 19 6 t;B 0 1 4 28 15 1 t;B 11 1 5 8 5 2 t;E 12 1 6 1 1 0.5 g
accessories|coin_purse|동전지갑|E 0 -5 0 15 13 5 t;R -13 7 0 13 7 0 1.2 g;E -2 11 0 2 2 2 g;E 2 11 0 2 2 2 g
accessories|eyeglass_case|안경집|B 0 0 0 42 10 14 t;B 0 4 0 40 2 12 t;B 0 0 8 5 3 1 g
accessories|thimble|골무|L 0 0 0 0,13/6,13/8,5/8,-12/7,-12/5,11/0,11 m;G -4 -7 8 3 4 4 4 1 1 0.5 d
accessories|seam_ripper|실뜯개|B 0 -15 0 6 24 5 r;R 0 -3 0 0 13 0 1 m;R 0 13 0 -4 22 0 0.6 m;R 0 13 0 4 17 0 0.6 m;E 4 18 0 1 1 1 r
accessories|needle_threader|실꿰기|E 0 -10 0 9 12 0.8 m;O 0 9 0 8 0.4 m xy
accessories|spool|실패|C 0 0 0 7 27 t;C 0 15 0 11 3 t;C 0 -15 0 11 3 t;C 0 0 0 8 23 w
accessories|pincushion|바늘방석|E 0 -7 0 15 8 13 r;R -8 -1 0 -14 17 0 0.4 m;R 0 0 0 1 23 0 0.4 m;R 8 -1 0 14 17 0 0.4 m;E -14 17 0 1 1 1 b;E 1 23 0 1 1 1 g;E 14 17 0 1 1 1 w
accessories|embroidery_hoop|자수틀|O 0 0 0 19 1.2 t xy;O 0 0 0 17 0.8 t xy;B 0 21 0 11 4 4 m;R -7 21 0 7 21 0 0.7 m
games|go_board|바둑판|B 0 -3 0 36 7 36 t;H -15 1 0 19 1 1.6666667 0 0.3 0.4 32 d;H 0 1 -15 1 19 0 1.6666667 32 0.4 0.3 d;E -6 2 3 1.4 0.8 1.4 d;E 3 2 -3 1.4 0.8 1.4 w
games|backgammon_board|백개먼판|B 0 -3 0 43 5 31 t;B 0 0 0 2 2 29 t;E -15 1 -10 2.5 0.6 2.5 w;E -15 2 -10 2.5 0.6 2.5 w;E 15 1 10 2.5 0.6 2.5 d;R -20 1 -3 -4 1 -13 0.6 r;R -20 1 -3 -20 1 -13 0.6 r
games|mancala_board|만칼라판|B 0 -3 0 47 7 19 t;E -19 1 0 3 0.5 6 d;E 19 1 0 3 0.5 6 d;G -12 1 -5 5 1 6 0 4 0.5 4 d;G -12 1 5 5 1 6 0 4 0.5 4 d
games|mahjong_tile|마작패|B 0 0 0 18 27 9 w;B 0 0 -5 18 27 2 b;R -6 7 5 6 7 5 0.8 r;R 0 13 5 0 -8 5 0.8 r;R -6 -2 5 6 -2 5 0.8 r
games|playing_card|트럼프카드|B 0 0 0 23 35 0.6 w;E -6 10 0.5 2 3 0.3 r;E 6 -10 0.5 2 3 0.3 r;E -2 3 0.5 4 4 0.3 r;E 2 3 0.5 4 4 0.3 r;E 0 -2 0.5 4 5 0.3 r
games|dice_cup|주사위컵|L 0 0 0 0,-16/10,-16/13,18/12,18/9,-14/0,-14 t;O 0 18 0 12 0.7 g xz
games|dice_tower|다이스타워|B 0 -19 0 28 3 31 t;B -9 1 -5 2 40 18 t;B 9 1 -5 2 40 18 t;B 0 1 -14 18 40 2 t;B 0 20 -5 18 2 18 t;B 0 -15 7 16 4 9 d;B 0 7 -7 17 2 13 t
games|jigsaw_piece|직소퍼즐조각|B 0 0 0 25 25 3 b;E 0 15 0 5 5 1.5 b;E 15 0 0 5 5 1.5 b;E 0 -12 2 4 4 0.5 d;E -12 0 2 4 4 0.5 d
games|tangram|칠교놀이|B 0 -3 0 37 3 37 t;R -17 0 -17 17 0 17 0.5 d;R -17 0 17 0 0 0 0.5 d;R 0 0 0 17 0 0 0.5 d;R 0 0 0 0 0 -17 0.5 d;R -8 0 -8 -8 0 8 0.5 d
games|soma_cube|소마큐브|B 0 0 0 27 27 27 t;B -9 1 14 8 24 1 r;B 5 -9 14 17 8 1 b;B 5 9 14 17 8 1 g;B -9 14 0 8 1 25 r;B 5 14 5 17 1 8 g
games|pentomino|펜토미노퍼즐|B 0 0 0 9 9 4 b;B -10 0 0 9 9 4 b;B 10 0 0 9 9 4 b;B 0 10 0 9 9 4 b;B 10 -10 0 9 9 4 b
games|chinese_checkers_board|차이니스체커판|C 0 -2 0 22 4 t;G -12 1 0 5 1 6 0 2 0.6 2 d;G -9 1 6 4 1 6 0 2 0.6 2 d;G -9 1 -6 4 1 6 0 2 0.6 2 d;E 0 3 16 2 3 2 r;E 0 3 -16 2 3 2 b
games|connect_four|사목게임판|B 0 0 0 35 29 5 b;G -12 -10 3 7 6 4 4 3 3 0.5 d;B -15 -17 0 6 5 17 b;B 15 -17 0 6 5 17 b;E -12 -9 4 2.5 2.5 0.5 r;E -6 -9 4 2.5 2.5 0.5 g
games|tower_blocks|젠가블록탑|G -9 -22 0 3 6 9 8 8 3.5 25 t;G 0 -18 -9 1 6 0 8 25 3.5 8 t
games|cup_and_ball|켄다마|R 0 -26 0 0 10 0 2 t;R -12 7 0 12 7 0 2 t;E -12 7 0 4 2 4 t;E 12 7 0 4 2 4 t;E 0 21 0 8 8 8 r;R 0 17 8 14 4 8 0.3 w;R 14 4 8 0 0 0 0.3 w
games|diabolo|디아볼로|E -8 0 0 7 13 13 r;E 8 0 0 7 13 13 r;R -5 0 0 5 0 0 1.3 m;R -12 4 -13 12 4 13 0.4 w;R -12 4 -13 -20 23 -13 0.8 t;R 12 4 13 20 23 13 0.8 t
games|jacobs_ladder|매직블록사다리|G 0 -24 0 1 6 0 9 15 7 4 t;R -5 -27 3 -5 25 3 0.4 r;R 5 -27 3 5 25 3 0.4 r
games|marble_run|구슬미로|B 0 -16 0 37 3 29 t;R -13 -14 -9 -13 20 -9 1.2 t;R 13 -14 9 13 17 9 1.2 t;R -14 18 -9 14 12 -9 1 m;R 14 11 -9 -14 3 9 1 m;R -14 2 9 14 -8 9 1 m;E 0 16 -9 2 2 2 b
games|pinball_machine|핀볼머신|B 0 -5 0 29 13 43 t;B 0 3 0 26 1 39 v;B 0 16 -19 29 25 4 b;E -5 5 -7 3 2 3 r;E 6 5 -4 3 2 3 g;R -8 5 13 -1 5 9 1 w;R 8 5 13 1 5 9 1 w
games|foosball_table|테이블축구|B 0 -1 0 43 9 29 t;B 0 4 0 39 1 25 a;R -25 7 -8 25 7 -8 0.8 m;R -25 7 0 25 7 0 0.8 m;R -25 7 8 25 7 8 0.8 m;G -12 10 0 4 1 8 0 3 7 3 r;R -17 -5 -10 -17 -22 -10 1.5 t;R 17 -5 10 17 -22 10 1.5 t
games|air_hockey_table|에어하키테이블|B 0 -2 0 47 9 29 b;B 0 4 0 43 1 25 w;O 0 5 0 7 0.5 r xz;E -13 6 0 4 1 4 r;E 13 6 0 4 1 4 b;E 0 6 0 2 0.5 2 d;R -19 -7 -10 -19 -24 -10 1.5 m;R 19 -7 10 19 -24 10 1.5 m
games|billiard_table|당구대|B 0 -4 0 49 10 31 t;B 0 2 0 43 1 25 a;E -22 3 -13 2 0.5 2 d;E 22 3 13 2 0.5 2 d;E -6 4 0 1.4 1.4 1.4 w;E 6 4 0 1.4 1.4 1.4 r;R -20 -8 -11 -20 -25 -11 2 t;R 20 -8 11 20 -25 11 2 t
sports|table_tennis_paddle|탁구라켓|E 0 10 0 12 15 1.8 r;B 0 -15 0 5 21 4 t;E 0 10 -2 12 15 0.5 d
sports|squash_racket|스쿼시라켓|O 0 11 0 11 1 a xy;R -8 2 0 0 -14 0 1 a;R 8 2 0 0 -14 0 1 a;B 0 -22 0 4 17 4 d;G -6 7 0 5 1 3 0 0.3 17 0.3 w;G 0 5 0 1 5 0 3 17 0.3 0.3 w
sports|cricket_bat|크리켓배트|B 0 -6 0 12 33 5 t;R 0 11 0 0 29 0 2 d;B 0 -23 0 10 2 4 t
sports|hockey_stick|하키스틱|R 0 28 0 0 -18 0 1.3 t;R 0 -18 0 7 -24 0 2 t;B 13 -24 0 15 4 3 t
sports|lacrosse_stick|라크로스스틱|R 0 -29 0 0 6 0 1.1 m;O 0 17 0 10 1 a xy;R -6 10 0 6 24 0 0.4 w;R 6 10 0 -6 24 0 0.4 w;R -9 17 0 9 17 0 0.4 w
sports|rugby_ball|럭비공|E 0 0 0 23 12 12 t;R -7 11 0 7 11 0 0.6 w;G -6 11 0 5 1 3 0 0.6 0.6 6 w
sports|sports_discus|원반|E 0 0 0 19 3 19 t;O 0 0 0 18 1.5 m xz;C 0 3 0 6 1 m
sports|shot_put|포환|E 0 0 0 14 14 14 m;O 0 0 0 14 0.3 d xz
sports|javelin|투창|R 0 -34 0 0 30 0 0.7 m;C 0 -3 0 1.1 13 r;L 0 0 0 0,38/1,28/0,28 m
sports|vaulting_pole|장대높이뛰기장대|R 0 -38 0 0 38 0 0.8 w;C 0 0 0 1.1 15 d;C 0 -37 0 1.2 2 d
vehicles|tricycle|세발자전거|O 14 -12 0 11 1.5 d xy;O -14 -14 -10 7 1.5 d xy;O -14 -14 10 7 1.5 d xy;R -14 -14 -10 -14 -14 10 1 m;R -14 -10 0 10 -10 0 1.5 r;R 10 -10 0 10 19 0 1.5 r;R 10 20 -7 10 20 7 1 d;B -8 2 0 12 3 11 d
vehicles|tandem_bicycle|탠덤자전거|O -25 -12 0 11 1.5 d xy;O 25 -12 0 11 1.5 d xy;R -25 -12 0 -15 12 0 1 a;R -15 12 0 0 -12 0 1 a;R 0 -12 0 8 12 0 1 a;R -15 12 0 18 12 0 1 a;R 18 12 0 25 -12 0 1 a;R -25 -12 0 25 -12 0 1 a;B -15 16 0 10 3 5 d;B 5 16 0 10 3 5 d
vehicles|recumbent_bicycle|리컴번트자전거|O -22 -13 0 9 1.5 d xy;O 22 -13 0 9 1.5 d xy;R -22 -13 0 22 -13 0 1.2 m;B -4 -6 0 19 3 9 d;B -12 4 0 4 22 9 d;R 22 -13 0 15 7 0 1 m;R 15 7 -6 15 7 6 1 d
vehicles|snowmobile|스노모빌|B -5 -3 0 31 13 19 r;B -5 6 0 19 5 13 d;B -9 -15 0 29 9 21 d;R 19 -7 -8 19 -19 -8 1 m;R 19 -7 8 19 -19 8 1 m;B 21 -20 -8 23 2 4 m;B 21 -20 8 23 2 4 m;B 7 12 0 3 11 13 v
vehicles|snowplow|제설차|B 0 -9 0 41 5 21 m;B -11 3 0 19 22 19 r;B 10 -1 0 21 13 19 r;B -10 6 11 13 8 1 v;B 25 -11 0 4 18 34 g;W -15,15 -15 11 6
vehicles|garbage_truck|쓰레기수거차|B 0 -8 0 45 5 21 m;B 15 2 0 15 21 19 w;B -9 4 0 30 26 22 a;B -25 -3 0 3 14 19 d;B 15 6 11 11 8 1 v;W -16,16 -15 11 6
vehicles|tanker_truck|탱크로리|B 0 -8 0 47 5 21 m;B 17 2 0 15 21 19 r;E -10 3 0 18 11 11 m;O -10 3 0 11 0.8 d yz;B -10 16 0 9 3 7 m;W -18,18 -15 11 6
vehicles|tow_truck|견인차|B 0 -9 0 45 5 21 m;B 15 2 0 16 22 19 g;B -11 -3 0 25 8 19 g;R -6 1 0 -21 21 0 2 m;R -21 21 0 -29 0 0 0.5 m;O -29 -3 0 3 0.7 m xy;W -16,16 -15 11 6
vehicles|snowcat|설상차|B 0 0 0 37 21 22 r;B 8 7 12 16 10 1 v;B 0 -14 -13 43 10 7 d;B 0 -14 13 43 10 7 d;B 0 13 0 39 3 25 w
vehicles|rickshaw|인력거|O -3 -15 -13 12 1.5 d xy;O -3 -15 13 12 1.5 d xy;B -4 -4 0 21 4 23 t;B -13 8 0 4 23 23 t;B -4 23 0 29 3 29 a;R -14 0 -13 -14 23 -13 1 m;R -14 0 13 -14 23 13 1 m;R 5 -5 -10 32 1 -10 1 t;R 5 -5 10 32 1 10 1 t
vehicles|dog_sled|개썰매|B 0 -8 0 39 3 21 t;B -17 5 0 3 25 21 t;R -22 -18 -11 26 -18 -11 1.5 t;R -22 -18 11 26 -18 11 1.5 t;R 26 -18 -11 31 -9 -11 1.5 t;R 26 -18 11 31 -9 11 1.5 t;R -16 -16 -11 -16 -9 -11 1 t;R 16 -16 11 16 -9 11 1 t
vehicles|airship|비행선|E 0 7 0 32 12 12 a;B 3 -9 0 21 7 9 w;B -25 16 0 11 15 2 a;B -25 7 0 11 2 23 a;E 9 -14 -6 4 2 2 d;E 9 -14 6 4 2 2 d
architecture|stupa|불탑|C 0 -24 0 22 5 w;E 0 -7 0 19 18 19 w;B 0 12 0 10 8 10 g;R 0 16 0 0 34 0 1 g;O 0 20 0 8 1 g xz;O 0 27 0 5 1 g xz
architecture|minaret|미나레트|C 0 -9 0 7 43 w;C 0 10 0 11 3 w;C 0 24 0 5 23 w;L 0 0 0 0,35/6,35/0,44 g;O 0 14 0 10 0.6 m xz
architecture|bell_tower|종탑|B -11 -5 -8 4 39 4 w;B 11 -5 -8 4 39 4 w;B -11 -5 8 4 39 4 w;B 11 -5 8 4 39 4 w;B 0 17 0 29 5 23 w;L 0 0 0 0,20/18,20/0,34 r;L 0 0 0 0,-2/8,-2/5,7/3,12/0,12 g
architecture|triumphal_column|기념기둥|B 0 -25 0 25 5 25 w;C 0 0 0 6 45 w;B 0 24 0 17 4 17 w;E 0 31 0 5 6 5 g
architecture|obelisk|오벨리스크|B 0 -27 0 25 5 25 w;L 0 0 0 0,-24/9,-24/5,29/0,37 w
architecture|geodesic_dome|지오데식돔|E 0 -12 0 25 24 25 v;O 0 -12 0 25 1 m xz;O 0 1 0 20 0.7 m xz;O 0 9 0 12 0.7 m xz;R -25 -12 0 0 13 0 0.8 m;R 25 -12 0 0 13 0 0.8 m;R 0 -12 -25 0 13 0 0.8 m;R 0 -12 25 0 13 0 0.8 m
architecture|yurt|유르트|C 0 -9 0 24 28 w;L 0 0 0 0,5/25,5/6,22/0,22 t;B 0 -9 25 11 23 2 t;O 0 22 0 6 1 m xz
architecture|sod_house|잔디지붕집|B 0 -6 0 39 27 29 t;B 0 10 0 47 7 37 a;B 0 -12 16 11 19 2 d;B -12 0 16 9 8 1 v;B 16 20 -7 6 19 6 w
physics|lever|지레|B 0 -15 0 25 4 17 t;L 0 0 0 0,-13/8,-13/0,0 m;R -29 2 0 29 2 0 1.6 t;B -22 5 0 9 8 9 m
physics|inclined_plane|빗면실험대|B 0 -14 0 43 3 23 t;R -20 -11 -10 20 15 -10 1.2 m;R -20 -11 10 20 15 10 1.2 m;R 20 -11 -10 20 15 -10 1.2 m;R 20 -11 10 20 15 10 1.2 m;E 0 4 0 5 5 5 m
physics|screw_jack|나사잭|B 0 -24 0 25 4 23 m;C 0 -10 0 7 25 m;R 0 -2 0 0 20 0 2.5 m;B 0 23 0 16 4 16 m;R -19 0 0 19 0 0 1.2 m
physics|hydraulic_jack|유압잭|B 0 -24 0 27 4 23 r;C -3 -9 0 7 26 r;C -3 12 0 3 17 m;B -3 22 0 12 3 11 m;R 7 -14 0 20 18 0 1.2 m
physics|flywheel|플라이휠|O 0 0 0 21 3 m xy;C 0 0 0 4 9 m;R -17 0 0 17 0 0 1.5 m;R 0 -17 0 0 17 0 1.5 m;R -12 -12 0 12 12 0 1.5 m;R -12 12 0 12 -12 0 1.5 m
physics|universal_joint|유니버설조인트|R 0 -29 0 0 -10 0 3 m;R 0 10 0 0 29 0 3 m;B 0 0 0 6 6 6 m;R -7 -10 0 -7 1 0 2 m;R 7 -10 0 7 1 0 2 m;R 0 -1 -7 0 10 -7 2 m;R 0 -1 7 0 10 7 2 m
physics|rack_and_pinion|랙과피니언|B 0 -10 0 47 5 7 m;G -21 -6 0 15 1 3 0 2 3 7 m;O 0 7 0 10 2 m xy;R -8 7 0 8 7 0 1 m;R 0 -1 0 0 15 0 1 m;C 0 7 0 3 7 m
physics|worm_gear|웜기어|O 0 6 0 14 2 g xy;R -10 6 0 10 6 0 1 g;R 0 -4 0 0 16 0 1 g;R -25 -12 0 25 -12 0 2 m;O -12 -12 0 4 1 m yz;O -6 -12 0 4 1 m yz;O 0 -12 0 4 1 m yz;O 6 -12 0 4 1 m yz;O 12 -12 0 4 1 m yz
physics|cam_follower|캠과종동절|E 0 -5 0 11 15 3 m;R 0 -5 -15 0 -5 15 2 m;R 0 8 0 0 29 0 1.5 m;B 0 29 0 12 3 9 m;O 0 15 0 4 1 g xz;O 0 20 0 4 1 g xz
physics|leaf_spring|판스프링|R -25 4 0 0 -8 0 1.5 m;R 0 -8 0 25 4 0 1.5 m;R -19 -2 0 0 -11 0 1.5 m;R 0 -11 0 19 -2 0 1.5 m;R -12 -8 0 0 -14 0 1.5 m;R 0 -14 0 12 -8 0 1.5 m;B 0 -11 0 7 14 7 m;O -26 4 0 3 1 m xy;O 26 4 0 3 1 m xy
physics|flange_coupling|플랜지축이음|R 0 -29 0 0 29 0 3 m;C 0 -3 0 12 4 m;C 0 3 0 12 4 m;R -8 -9 0 -8 9 0 1 m;R 8 -9 0 8 9 0 1 m;R 0 -9 -8 0 9 -8 1 m;R 0 -9 8 0 9 8 1 m
physics|capacitor|전해콘덴서|C 0 4 0 9 27 b;C 0 18 0 9 1 m;R -4 -9 0 -4 -28 0 0.6 m;R 4 -9 0 4 -24 0 0.6 m;R -5 19 0 5 19 0 0.5 d
physics|vacuum_tube|진공관|E 0 9 0 10 18 10 v;C 0 -10 0 10 8 d;B 0 7 0 6 21 4 m;R -6 -14 0 -6 -25 0 0.6 m;R 0 -14 -6 0 -25 -6 0.6 m;R 6 -14 0 6 -25 0 0.6 m;R 0 -14 6 0 -25 6 0.6 m
physics|knife_switch|칼날스위치|B 0 -6 0 34 5 23 t;B -12 0 0 5 9 7 g;B 12 0 0 5 9 7 g;R -12 3 0 8 20 0 1.5 m;B 10 22 0 8 5 6 d
physics|electroscope|검전기|B 0 -23 0 27 3 23 t;B 0 -1 0 23 39 18 v;R 0 31 0 0 -7 0 0.7 g;E 0 31 0 8 2 8 g;R 0 -7 0 -6 -17 0 0.6 g;R 0 -7 0 6 -17 0 0.6 g
laboratory|volumetric_flask|메스플라스크|E 0 -12 0 13 14 13 v;C 0 13 0 3 29 v;C 0 30 0 4 5 w;O 0 19 0 3.2 0.3 w xz
laboratory|separatory_funnel|분별깔때기|E 0 7 0 11 17 11 v;R 0 -10 0 0 -28 0 1.3 v;C 0 26 0 3 7 v;B 0 -13 0 12 3 3 m;C 0 31 0 4 3 w
laboratory|burette|뷰렛|C 0 8 0 2.5 43 v;R 0 -13 0 0 -30 0 0.7 v;R -6 -16 0 6 -16 0 1 m;G 3 -10 0 1 7 0 5 2 0.4 0.4 w
laboratory|wash_bottle|실험용세척병|C 0 -7 0 9 27 w;C 0 9 0 5 5 r;R 0 12 0 0 26 0 1.2 w;R 0 26 0 15 31 0 1.2 w;R 15 31 0 21 25 0 0.7 w
laboratory|buchner_funnel|부흐너깔때기|L 0 0 0 0,-26/2,-26/2,-5/11,0/11,19/10,19/10,1/0,1 w;G -6 2 6 4 4 4 4 1 0.5 1 d
laboratory|kipp_apparatus|키프장치|E 0 -14 0 11 10 11 v;E 0 5 0 10 10 10 v;E 0 24 0 9 9 9 v;R 0 -5 0 0 31 0 2 v;R 9 5 0 21 5 0 1.5 v;B 17 8 0 5 2 3 m
laboratory|reagent_bottle|시약병|L 0 0 0 0,-23/10,-23/10,8/4,14/4,24/0,24 t;C 0 27 0 6 5 d;B 0 -3 11 13 14 1 w
laboratory|laboratory_spatula|실험용스패출러|R 0 -15 0 0 16 0 0.8 m;B 0 24 0 6 15 1 m;E 0 -23 0 4 7 1.5 m
laboratory|crucible_tongs|도가니집게|O -7 -19 0 5 1 m xy;O 7 -19 0 5 1 m xy;R -7 -14 0 6 13 0 0.8 m;R 7 -14 0 -6 13 0 0.8 m;R -6 13 0 -10 23 0 0.8 m;R 6 13 0 10 23 0 0.8 m
laboratory|crucible|도가니|L 0 0 0 0,-13/7,-13/12,12/11,12/6,-11/0,-11 w;L 0 0 0 0,15/13,15/9,18/0,18 w;E 0 21 0 2 2 2 w
laboratory|muffle_furnace|머플로|B 0 0 0 37 34 29 w;B 0 3 16 25 23 3 d;B 0 3 18 17 15 1 r;B 0 -12 16 21 4 1 d;R 10 -3 19 10 9 19 1 m
laboratory|spectrophotometer|분광광도계|B 0 -6 0 39 19 27 w;B -9 4 0 14 2 21 d;B 10 4 3 15 2 10 v;B 10 6 10 11 1 3 d
laboratory|refractometer|굴절계|R 0 -25 0 0 15 0 4 d;B 0 20 0 12 14 9 m;B 0 22 6 9 9 2 v;O 0 -25 0 5 1 m xz
laboratory|thermometer|유리온도계|R 0 -25 0 0 30 0 2 v;R 0 -25 2 0 13 2 0.6 r;E 0 -26 0 3 4 3 r;G 4 -18 0 1 9 0 5 3 0.4 0.4 w
healthcare|otoscope|검이경|B 0 -16 0 6 23 6 d;B 0 4 0 10 13 8 m;R 0 11 0 13 17 0 3 d;E 15 17 0 2 2 2 d
healthcare|ophthalmoscope|검안경|B 0 -15 0 6 25 6 d;B 0 10 0 14 23 5 d;O 0 12 3 4 1 m xy;E 0 3 3 2 2 1 v
healthcare|reflex_hammer|반사망치|R 0 -28 0 0 17 0 1 m;B 0 19 0 19 5 7 d
healthcare|tongue_depressor|혀누르개|B 0 0 0 7 49 1.5 t;E 0 -25 0 3.5 2 0.75 t;E 0 25 0 3.5 2 0.75 t
healthcare|laryngoscope|후두경|B 0 -13 0 7 24 7 m;R 0 -1 0 0 16 0 2 m;R 0 16 0 19 19 0 2 m;B 17 18 0 9 3 7 m;E 6 17 0 1 1 1 w
healthcare|surgical_forceps|수술겸자|R -4 -23 0 0 22 0 0.8 m;R 4 -23 0 0 22 0 0.8 m;B 0 24 0 6 5 2 m
healthcare|hemostat|지혈겸자|O -7 -19 0 5 1 m xy;O 7 -19 0 5 1 m xy;R -7 -14 0 3 7 0 0.8 m;R 7 -14 0 -3 7 0 0.8 m;R -3 7 0 -2 25 0 0.8 m;R 3 7 0 2 25 0 0.8 m
healthcare|scalpel|메스|B 0 -13 0 4 29 2 m;B 0 8 0 3 13 1 m;L 0 0 0 0,28/3,17/1,12/0,12 m
healthcare|surgical_retractor|수술견인기|R 0 -26 0 0 16 0 1.4 m;R 0 16 0 12 16 0 1.4 m;B 12 16 4 4 3 12 m;O 0 -25 0 5 1 m xy
healthcare|dental_mirror|치경|R 0 -29 0 0 15 0 1 m;O 0 22 0 7 1 m xy;E 0 22 0 6 6 0.5 m
healthcare|dental_probe|치과탐침|R 0 -26 0 0 13 0 1 m;R 0 13 0 5 22 0 0.4 m;R 5 22 0 11 22 0 0.4 m;R 11 22 0 11 18 0 0.4 m
healthcare|dental_chair|치과진료의자|B 0 -4 0 29 7 17 a;B -15 10 0 7 27 17 a;E -19 26 0 7 4 8 a;B 18 -9 0 15 5 15 a;C 0 -18 0 6 21 m;B 0 -29 0 29 3 23 m
healthcare|sphygmomanometer|혈압계|B 0 -15 0 27 5 19 d;B -5 4 -5 13 35 4 m;B -5 4 -2 3 29 1 w;E 14 -1 0 4 7 4 d;R 7 -11 0 14 -6 0 1 d;B 0 -10 9 21 6 7 d
healthcare|pulse_oximeter|산소포화도측정기|B 0 -3 0 14 9 24 w;B 0 4 -2 14 7 20 b;B 0 8 -1 10 1 12 d;E 0 8 7 1 1 0.5 r
healthcare|ecg_machine|심전도기|B 0 -8 0 35 14 25 w;B -7 1 -2 15 2 13 v;B 9 1 4 11 2 12 d;B 0 -8 20 23 1 14 w;R -5 -7 14 -3 -7 25 0.4 r;R 3 -7 14 6 -7 25 0.4 r
healthcare|defibrillator|제세동기|B 0 -6 0 35 21 23 g;B -6 4 2 17 2 15 v;B -13 8 -4 8 6 10 d;B 13 8 -4 8 6 10 d;R -14 5 2 -22 -12 4 0.8 d;R 14 5 2 22 -12 4 0.8 d
healthcare|nebulizer|네뷸라이저|B -9 -12 0 23 13 21 w;C 13 -3 0 4 17 v;R 2 -10 0 15 -15 0 0.7 v;R 15 -15 0 13 -8 0 0.7 v;E 13 12 0 8 10 4 v
healthcare|oxygen_mask|산소마스크|E 0 0 0 11 16 6 v;C 0 -17 0 3 7 w;R 0 -20 0 0 -31 0 1 v;R -10 3 -1 -18 3 -11 0.5 w;R 10 3 -1 18 3 -11 0.5 w
healthcare|iv_stand|수액걸이|R 0 -27 0 0 28 0 1.3 m;R -12 25 0 12 25 0 0.8 m;O -12 23 0 3 0.6 m xy;O 12 23 0 3 0.6 m xy;R 0 -22 0 -14 -28 8 1 m;R 0 -22 0 14 -28 8 1 m;R 0 -22 0 0 -28 -14 1 m
healthcare|infusion_pump|수액펌프|B 0 0 0 21 31 15 w;B 0 7 8 15 9 1 v;B -4 -7 8 8 11 2 d;E 6 -8 9 2 2 1 g;R -3 16 0 -3 28 0 0.6 v;R -3 -16 0 -3 -29 0 0.6 v
healthcare|surgical_tray|수술기구트레이|B 0 -3 0 37 3 23 m;B -19 0 0 2 5 25 m;B 19 0 0 2 5 25 m;B 0 0 -12 37 5 2 m;B 0 0 12 37 5 2 m
healthcare|kidney_dish|곡반|E -7 0 0 15 3 11 m;E 10 0 0 11 3 10 m;E 2 2 7 9 0.5 7 d;E -8 2 -1 11 0.5 7 d
healthcare|ambulance_stretcher|구급들것|B 0 3 0 51 4 20 a;B -18 11 0 12 13 19 a;R -21 0 -9 -15 -18 -9 1.2 m;R 21 0 9 15 -18 9 1.2 m;R -21 0 9 -15 -18 9 1.2 m;R 21 0 -9 15 -18 -9 1.2 m;W -15,15 -21 9 3
healthcare|hospital_bed|병원침대|B 0 -2 0 51 7 25 w;B -25 6 0 3 25 27 m;B 25 2 0 3 17 27 m;B -15 4 0 12 3 21 w;R -20 -6 -10 -20 -21 -10 1.3 m;R 20 -6 10 20 -21 10 1.3 m;W -20,20 -23 10 3
healthcare|cervical_collar|목보호대|L 0 0 0 0,-9/14,-9/11,13/9,13/11,-7/0,-7 w;B 0 0 14 10 8 2 v
healthcare|hearing_aid|보청기|E 0 5 0 6 15 4 t;R 0 18 0 8 23 0 1 v;R 8 23 0 13 17 0 1 v;R 13 17 0 13 7 0 1 v;E 13 5 0 2 3 2 t
street|traffic_cone|안전콘|B 0 -22 0 29 3 29 d;L 0 0 0 0,-20/11,-20/2,22/0,23 r;O 0 -1 0 6.5 1.5 w xz
street|road_barrier|이동식도로차단대|B 0 4 0 53 8 4 w;R -19 2 0 -24 -23 -8 1 m;R -19 2 0 -14 -23 8 1 m;R 19 2 0 14 -23 -8 1 m;R 19 2 0 24 -23 8 1 m;G -20 5 3 6 1 8 0 4 6 0.5 r
street|guardrail|가드레일|B 0 2 0 61 10 3 m;R -20 0 -2 -20 -25 -2 1.7 m;R 20 0 -2 20 -25 -2 1.7 m;B 0 6 2 61 2 2 m;B 0 -2 2 61 2 2 m
street|pedestrian_signal|보행신호등|R 0 -28 0 0 11 0 1.5 m;B 0 15 0 15 23 8 d;E 0 20 5 2 2 0.5 r;R 0 18 5 0 9 5 0.6 r;R -4 14 5 4 14 5 0.6 r;R 0 9 5 -4 5 5 0.6 r;R 0 9 5 4 5 5 0.6 r
street|street_name_sign|도로명표지판|R 0 -28 0 0 29 0 1.3 m;B 0 20 0 41 10 2 b;B 0 20 2 27 2 0.5 w;B 0 7 0 32 8 2 b
street|bus_shelter|버스정류장쉼터|B 0 25 0 53 3 27 m;R -22 -25 -10 -22 24 -10 1.5 m;R 22 -25 -10 22 24 -10 1.5 m;B 0 0 -11 44 47 1 v;B 0 -10 0 33 3 11 t;R -12 -12 0 -12 -25 0 1.2 m;R 12 -12 0 12 -25 0 1.2 m
street|telephone_booth|공중전화부스|B 0 -26 0 27 3 25 r;B 0 25 0 29 3 27 r;R -12 -24 -11 -12 24 -11 1.5 r;R 12 -24 11 12 24 11 1.5 r;B 0 0 -12 25 47 1 v;B -13 0 0 1 47 23 v;B 13 0 0 1 47 23 v;B 0 4 -9 13 19 3 d
street|public_drinking_fountain|공공음수대|B 0 -6 0 13 36 13 m;E 0 13 0 16 3 13 m;R 9 13 0 9 20 0 1 m;R 9 20 0 3 20 0 1 m;B 0 -26 0 19 3 19 m
street|bicycle_rack|자전거거치대|R -21 -24 0 -21 14 0 1.5 m;R -21 14 0 -14 21 0 1.5 m;R -14 21 0 14 21 0 1.5 m;R 14 21 0 21 14 0 1.5 m;R 21 14 0 21 -24 0 1.5 m;B -21 -25 0 9 2 11 m;B 21 -25 0 9 2 11 m
street|parking_boom_gate|주차차단기|B -20 -9 0 13 31 13 g;R -20 5 0 32 18 0 1.5 w;G -14 8 0 6 1 8 0 3 5 4 r;E -20 10 0 4 3 4 r
street|speed_camera|과속단속카메라|R 0 -29 0 0 13 0 1.7 m;B 0 20 0 15 17 17 g;O 0 18 10 4 1 d xy;B 0 25 10 8 3 1 w
street|cctv_camera|방범카메라|R 0 -25 0 0 13 0 1.5 m;R 0 13 0 16 13 0 1.5 m;B 17 19 0 23 11 10 w;B 30 19 0 1 8 8 d;O 31 19 0 3 0.6 v yz
street|emergency_call_pillar|비상호출기둥|B 0 0 0 13 53 11 b;B 0 5 6 9 13 1 m;E 0 5 7 2 2 1 r;B 0 18 6 8 5 1 w;E 0 29 0 4 3 4 r
street|sand_bin|제설함|B 0 -5 0 37 27 25 g;B 0 10 0 40 4 28 d;B 0 0 14 15 8 1 d;B -17 14 0 4 5 5 d;B 17 14 0 4 5 5 d
street|tree_grate|가로수보호덮개|B -17 0 0 15 3 43 m;B 17 0 0 15 3 43 m;B 0 0 -17 19 3 9 m;B 0 0 17 19 3 9 m;O 0 2 0 11 1 d xz;G -21 2 -17 7 1 7 0 0.5 0.4 32 d
street|utility_pole|전신주|R 0 -34 0 0 34 0 2 t;R -18 23 0 18 23 0 1 m;C -15 27 0 2 6 w;C 0 27 0 2 6 w;C 15 27 0 2 6 w;B 5 11 0 9 17 8 m
street|sewer_vent|하수환기구|R 0 -25 0 0 18 0 3 m;R 0 18 0 7 24 0 3 m;R 7 24 0 13 18 0 3 m;R 13 18 0 13 11 0 3 m;O 13 10 0 3 0.7 d xz
'''

_ROWS = [row.split('|',3) for row in _DATA.strip().splitlines()]
SUBJECTS = {key:ObjectSpec(key,name,'특집','decade_objects_b02_'+key,'#83A9B1',1,1,24,36,name+'의 실제 부품 구조') for group,key,name,recipe in _ROWS}
RECIPES = {key:recipe for group,key,name,recipe in _ROWS}
TOPIC_KEYS = {}
for group,key,name,recipe in _ROWS:TOPIC_KEYS.setdefault(group,[]).append(key)

def geometry(spec,color):
    b=_Builder(color)
    for command in RECIPES[spec.key].split(';'):
        a=command.split();op=a[0]
        if op in ('B','E'):
            n=list(map(float,a[1:7]));getattr(b,op)(n[:3],n[3:],a[7])
        elif op=='R':
            n=list(map(float,a[1:8]));b.R(n[:3],n[3:6],n[6],a[8])
        elif op=='O':
            n=list(map(float,a[1:6]));b.O(n[:3],n[3],n[4],a[6],a[7])
        elif op=='C':
            n=list(map(float,a[1:6]));b.C(n[:3],n[3],n[4],a[6])
        elif op=='L':
            p=list(map(float,a[1:4]));profile=[tuple(map(float,x.split(','))) for x in a[4].split('/')];b.L(p,profile,a[5])
        elif op=='G':
            n=list(map(float,a[1:11]));b.grid(n[:3],int(n[3]),int(n[4]),n[5:7],n[7:10],a[11])
        elif op=='H':
            n=list(map(float,a[1:11]));
            for i in range(int(n[3])):
                for j in range(int(n[4])):b.B((n[0]+i*n[5],n[1],n[2]+j*n[6]),n[7:10],a[11])
        elif op=='W':b.wheels(tuple(map(float,a[1].split(','))),float(a[2]),float(a[3]),float(a[4]))
        else:raise ValueError('Unknown authored part '+op)
    return b.parts



