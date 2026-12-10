"""Hand-authored recognizable object assemblies; no date/name/colour variants.

Coordinates describe real structural parts in a small sculptural interpretation.
Rendering imports are deliberately lazy to avoid calendar registry import cycles.
"""
from __future__ import annotations
import math
import numpy as np
from calendar_catalog import ObjectSpec

# Each row is one actual subject, never a generated adjective or indexed variant.
_NAMES = '''
hammer|망치
claw_hammer|장도리
mallet|나무망치
screwdriver|드라이버
adjustable_wrench|몽키스패너
pipe_wrench|파이프렌치
pliers|펜치
locking_pliers|바이스플라이어
scissors|가위
handsaw|손톱
hacksaw|쇠톱
axe|도끼
pickaxe|곡괭이
shovel|삽
garden_fork|쇠스랑
rake|갈퀴
hoe|괭이
crowbar|쇠지렛대
spirit_level|수평계
tape_measure|줄자
vernier_caliper|버니어캘리퍼스
micrometer|마이크로미터
hand_drill|수동드릴
power_drill|전동드릴
soldering_iron|납땜인두
bench_vise|탁상바이스
c_clamp|C형 클램프
paint_roller|페인트롤러
paintbrush|페인트붓
putty_knife|퍼티나이프
trowel|미장흙손
staple_gun|타카
caulking_gun|코킹건
wheelbarrow|외바퀴손수레
ladder|사다리
stepladder|접이식발판사다리
fire_extinguisher|소화기
watering_can|물뿌리개
spray_bottle|분무기
bucket|양동이
frying_pan|프라이팬
saucepan|편수냄비
stockpot|곰솥
wok|웍
kettle|주전자
teapot|차주전자
coffee_pot|모카포트
french_press|프렌치프레스
coffee_grinder|수동커피그라인더
rolling_pin|밀대
whisk|거품기
ladle|국자
slotted_spatula|뒤집개
colander|소쿠리
strainer|체
grater|강판
corkscrew|코르크마개따개
can_opener|통조림따개
nutcracker_tool|호두까기집게
mortar_pestle|절구와공이
meat_grinder|고기분쇄기
toaster|토스터
blender|믹서기
stand_mixer|반죽기
microwave|전자레인지
refrigerator|냉장고
washing_machine|드럼세탁기
vacuum_cleaner|진공청소기
electric_iron|다리미
sewing_machine|재봉틀
desk_fan|탁상선풍기
hair_dryer|헤어드라이어
telephone|다이얼전화기
camera|사진기
binoculars|쌍안경
telescope|천체망원경
microscope|현미경
balance_scale|양팔저울
hourglass|모래시계
globe|지구본
abacus|주판
typewriter|타자기
computer_mouse|컴퓨터마우스
keyboard|컴퓨터키보드
monitor|컴퓨터모니터
printer|프린터
projector|영사기
radio|라디오
television|브라운관텔레비전
game_controller|게임컨트롤러
flashlight|손전등
table_lamp|탁상스탠드
street_lamp|가로등
traffic_light|신호등
mailbox|우편함
postbox|우체통
fire_hydrant|소화전
park_bench|공원벤치
rocking_chair|흔들의자
office_chair|사무용의자
stool|스툴
wheelchair|휠체어
shopping_cart|쇼핑카트
baby_stroller|유모차
suitcase|여행가방
backpack|배낭
umbrella|우산
spectacles|안경
padlock|자물쇠
key|열쇠
door_knob|문손잡이
door_hinge|경첩
zipper|지퍼
safety_pin|옷핀
clothespin|빨래집게
paperclip|종이클립
stapler|스테이플러
hole_punch|종이펀치
adhesive_tape_dispenser|테이프커터
pencil_sharpener|연필깎이
fountain_pen|만년필
compass_drawing|제도용컴퍼스
rubber_stamp|고무도장
ink_bottle|잉크병
book|책
chess_knight|체스나이트
chess_rook|체스룩
chess_bishop|체스비숍
chess_queen|체스퀸
chess_king|체스킹
chess_pawn|체스폰
domino|도미노패
die|주사위
spinning_top|팽이
yo_yo|요요
rubiks_cube|루빅스큐브
skateboard|스케이트보드
roller_skate|롤러스케이트
ice_skate|아이스스케이트
snowshoe|설피
ski|스키
sled|썰매
tennis_racket|테니스라켓
badminton_racket|배드민턴라켓
baseball_glove|야구글러브
baseball_bat|야구배트
golf_club|골프채
bowling_pin|볼링핀
bowling_ball|볼링공
basketball_hoop|농구골대
football_helmet|미식축구헬멧
fencing_mask|펜싱마스크
archery_bow|양궁활
fishing_rod|낚싯대
anchor|닻
lifebuoy|구명환
diving_fins|오리발
scuba_tank|스쿠버공기통
ship_wheel|배조타륜
propeller|프로펠러
bicycle|자전거
unicycle|외발자전거
kick_scooter|킥보드
motorcycle|오토바이
car|승용차
bus|버스
pickup_truck|픽업트럭
dump_truck|덤프트럭
fire_engine|소방차
ambulance|구급차
tractor|트랙터
excavator|굴착기
bulldozer|불도저
forklift|지게차
road_roller|로드롤러
concrete_mixer_truck|콘크리트믹서트럭
tower_crane|타워크레인
steam_locomotive|증기기관차
tram|전차
cable_car|케이블카
sailboat|돛단배
canoe|카누
submarine|잠수함
tugboat|예인선
airplane|비행기
helicopter|헬리콥터
glider|글라이더
rocket|로켓
space_shuttle|우주왕복선
satellite|인공위성
space_station|우주정거장
parachute|낙하산
wind_turbine|풍력발전기
water_wheel|물레방아
windmill|풍차
lighthouse|등대
water_tower|급수탑
pagoda|석탑
torii|도리이
triumphal_arch|개선문
suspension_bridge|현수교
drawbridge|도개교
igloo|이글루
tent|텐트
castle|성곽
pyramid|피라미드
observatory|천문대
radio_telescope|전파망원경
oil_derrick|유정탑
cooling_tower|냉각탑
grain_silo|곡물사일로
solar_panel|태양전지판
tesla_coil|테슬라코일
van_de_graaff|밴더그래프발생기
orrery|태양계의
gyroscope|자이로스코프
newtons_cradle|뉴턴의요람
prism|유리프리즘
horseshoe_magnet|말굽자석
electromagnet|전자석
electric_motor|전동기
transformer|변압기
oscilloscope|오실로스코프
multimeter|멀티미터
geiger_counter|가이거계수기
gears|맞물린기어
pulley|도르래
piston|피스톤
crankshaft|크랭크축
ball_bearing|볼베어링
coil_spring|코일스프링
chain|쇠사슬
bolt|볼트
wing_nut|나비너트
erlenmeyer_flask|삼각플라스크
round_bottom_flask|둥근바닥플라스크
beaker|비커
graduated_cylinder|메스실린더
test_tube_rack|시험관대
retort_stand|실험용스탠드
bunsen_burner|분젠버너
funnel|깔때기
pipette|피펫
syringe|주사기
centrifuge|원심분리기
petri_dish|페트리접시
desiccator|데시케이터
distillation_apparatus|증류장치
anemometer|풍속계
rain_gauge|우량계
barometer|기압계
sextant|육분의
surveying_theodolite|경위의
stethoscope|청진기
crutches|목발
walker|보행보조기
prosthetic_leg|의족
first_aid_box|구급상자
toilet|양변기
urinal|소변기
bathtub|욕조
washbasin|세면대
shower_head|샤워기
faucet|수도꼭지
radiator|난방라디에이터
boiler|보일러
air_conditioner|에어컨
ceiling_fan|천장선풍기
dishwasher|식기세척기
rice_cooker|전기밥솥
waffle_iron|와플기
sandwich_press|샌드위치프레스
citrus_press|감귤착즙기
food_scale|주방저울
pressure_cooker|압력솥
rotary_eggbeater|회전식거품기
pizza_cutter|피자커터
butter_churn|버터교반기
cheese_press|치즈프레스
bundt_pan|구겔호프틀
muffin_pan|머핀틀
ice_cube_tray|얼음틀
egg_cup|달걀받침
chopsticks|젓가락
spoon|숟가락
fork|포크
butter_dish|버터접시
toast_rack|토스트꽂이
napkin_holder|냅킨꽂이
dish_rack|식기건조대
trash_can|쓰레기통
dustpan|쓰레받기
broom|빗자루
mop|대걸레
carpet_beater|카펫먼지떨이
washboard|빨래판
plunger|압축뚫어뻥
toilet_brush|변기솔
toilet_paper_holder|휴지걸이
towel_rack|수건걸이
soap_dispenser|비누디스펜서
toothbrush|칫솔
razor|면도기
comb|빗
hairbrush|머리빗
hand_mirror|손거울
coat_stand|옷걸이스탠드
coat_hanger|옷걸이
shoehorn|구둣주걱
boot_jack|장화벗기개
shoe_last|구두골
mannequin|마네킹
dress_form|재단용인대
ironing_board|다림질판
crib|아기침대
bunk_bed|이층침대
hammock|해먹
bed|침대
sofa|소파
table|식탁
desk|책상
wardrobe|옷장
bookshelf|책장
filing_cabinet|서류캐비닛
dresser|서랍장
lectern|연단
easel|이젤
drafting_table|제도대
safe|금고
cash_register|금전등록기
banknote_counter|지폐계수기
vending_machine|자판기
atm|현금자동입출금기
ticket_gate|개찰구
turnstile|회전식출입구
parking_meter|주차미터기
bollard|볼라드
road_sign|도로표지판
speed_bump|과속방지턱
manhole_cover|맨홀뚜껑
drain_grate|배수구덮개
greenhouse|온실
gazebo|정자
barn|헛간
watermill|수차방앗간
quonset_hut|반원형격납고
truss_bridge|트러스교
cantilever_bridge|캔틸레버교
aqueduct|수로교
dam|댐
lock_gate|갑문
weir|보
harbor_breakwater|방파제
'''

SUBJECTS = {key: ObjectSpec(key, name, '특집', 'decade_objects_'+key,
    '#83A9B1', 1, 1, 24, 36, name+'의 실제 구조를 조립한 입체 모형')
    for key,name in (row.split('|') for row in _NAMES.strip().splitlines())}


def geometry(spec, color):
    from calendar_renderer import sphere_mesh, box, lathe, _transformed
    from fruit_surface import surface_tube
    k=spec.key; parts=[]
    palette={'body':tuple(color), 'metal':(.45,.49,.53), 'dark':(.018,.025,.033),
             'wood':(.26,.105,.035), 'white':(.78,.76,.68), 'red':(.55,.035,.02),
             'glass':(.18,.39,.43), 'gold':(.58,.35,.07), 'blue':(.025,.10,.37)}
    def add(mesh, p=(0,0,0), s=(1,1,1), a=0, c='body'):
        parts.append((_transformed(mesh,p,s,a),palette[c], .72 if c in ('metal','gold') else .06,.26 if c=='glass' else .42))
    def b(p,s,c='body',a=0): add(box(s,min(s)*.1,3),p,a=a,c=c)
    def e(p,s,c='body'): add(sphere_mesh(1,24,14),p,s,c=c)
    def l(profile,p=(0,0,0),c='body',sides=32): add(lathe(profile,sides),p,c=c)
    def t(points,r=1,c='metal',closed=False): add(surface_tube(points,r,closed,10),c=c)
    def rod(a,b_,r=1,c='metal'): t([a,b_],r,c)
    def ring(p,r,minor=1,c='metal',plane='xy'):
        pts=[]
        for i in range(32):
            a=math.tau*i/32; x,y=r*math.cos(a),r*math.sin(a)
            pts.append(tuple(np.array(p)+np.array((x,y,0) if plane=='xy' else (x,0,y) if plane=='xz' else (0,x,y))))
        t(pts,minor,c,True)
    def cyl(p,r,h,c='metal'): l([(0,-h/2),(r,-h/2),(r,h/2),(0,h/2)],p,c)
    def wheel(x,y,z,r=7):
        ring((x,y,z),r,1.65,'dark'); ring((x,y,z),r*.67,.6)
        for i in range(6):
            a=i*math.tau/6;rod((x,y,z),(x+r*.7*math.cos(a),y+r*.7*math.sin(a),z),.4)
        e((x,y,z),(1.5,1.5,1.7),'metal')
    def four_wheels(xs=(-13,13), y=-13,z=10,r=6):
        for x in xs:
            for zz in (-z,z): wheel(x,y,zz,r)
    def tripod(y=0):
        for a in (0,math.tau/3,math.tau*2/3):rod((0,y,0),(15*math.cos(a),-23,15*math.sin(a)),1)
    def teeth(p,count=9,step=3,axis='x',c='metal'):
        for i in range(count):
            q=list(p);q[0 if axis=='x' else 1]+=i*step;b(q,(1,3,2),c)
    def dial(p,r=6):
        e(p,(r,r,1.2),'white');rod(p,(p[0]+r*.5,p[1]+r*.4,p[2]+1.5),.5,'dark')
    def legs(top=-1, bottom=-22,width=12,depth=8,c='wood'):
        for x in (-width,width):
            for z in (-depth,depth):rod((x,top,z),(x,bottom,z),1.5,c)
    def hull(length=35,width=9):
        e((0,-5,0),(length/2,6,width),'wood');b((0,-1,0),(length*.8,2,width*1.7),'white')
    def panel(p,s):
        b(p,s,'blue')
        for xx in (-.3,0,.3):b((p[0]+s[0]*xx,p[1],p[2]+s[2]/2+.1),(.35,s[1],.2),'metal')
    def prism(points,depth,c='body'):
        # Convex polygon extruded along z with flat face normals.
        v=[];ix=[];n=len(points)
        for z,sign in ((-depth/2,-1),(depth/2,1)):
            start=len(v)
            for x,y in points:v.append((x,y,z,0,0,sign))
            for j in range(1,n-1):ix.extend((start,start+j,start+j+1) if sign==1 else (start,start+j+1,start+j))
        for j in range(n):
            a=np.array(points[j]);bb=np.array(points[(j+1)%n]);normal=np.array([bb[1]-a[1],a[0]-bb[0],0.]);normal/=np.linalg.norm(normal)
            start=len(v)
            for q,z in ((a,-depth/2),(bb,-depth/2),(bb,depth/2),(a,depth/2)):v.append((*q,z,*normal))
            ix.extend((start,start+1,start+2,start,start+2,start+3))
        add((np.asarray(v,dtype='f4'),np.asarray(ix,dtype='u4')),c=c)

    if k in ('hammer','claw_hammer','mallet','axe','pickaxe'):
        b((0,-7,0),(4,32,4),'wood')
        if k=='hammer':b((0,12,0),(20,7,7),'metal')
        elif k=='claw_hammer':
            b((-4,12,0),(13,7,8),'metal')
            for z in (-2,2):t([(2,12,z),(9,12,z),(13,8,z)],1.5)
        elif k=='mallet':cyl((0,12,0),7,12,'wood');b((0,12,0),(22,10,10),'wood')
        elif k=='axe':prism([(-3,16),(10,22),(15,3),(-3,9)],5,'metal')
        else:t([(-20,6,0),(-10,13,0),(0,15,0),(13,11,0),(20,6,0)],2)
    elif k=='screwdriver':
        l([(0,-22),(4,-21),(5,-8),(3,-5),(0,-5)],c='red');cyl((0,5,0),1.3,20);b((0,17,0),(4,5,1),'metal')
    elif k in ('adjustable_wrench','pipe_wrench'):
        b((0,-6,0),(4,29,3),'red' if k=='pipe_wrench' else 'metal');b((0,10,0),(10,6,4),'metal')
        b((-6,16,0),(4,15,4),'metal');b((0,22,0),(14,4,4),'metal');b((6,13,0),(4,8,4),'metal');cyl((2,8,0),2,5)
        if k=='pipe_wrench':teeth((-5,19,2),5,2);b((3,-16,0),(4,3,4),'metal')
    elif k in ('pliers','locking_pliers','scissors','nutcracker_tool'):
        if k=='scissors':
            for x,sgn in ((-7,-1),(7,1)):
                ring((x,-14,0),5,1.5,'red');rod((x,-9,0),(-sgn*7,22,0),1.2)
        else:
            for sign in (-1,1):
                t([(sign*8,-22,0),(sign*5,-7,0),(0,2,0),(sign*5,13,0),(sign*3,20,0)],2,'red' if k=='pliers' else 'metal')
            if k=='locking_pliers':rod((-7,-15,0),(5,-7,0));cyl((7,-21,0),2,5)
            if k=='nutcracker_tool':ring((0,9,0),6,2)
        e((0,1,1),(2,2,1),'gold')
    elif k in ('handsaw','hacksaw'):
        if k=='handsaw':
            prism([(-20,-8),(12,-8),(18,1),(-18,8)],2,'metal');ring((17,1,0),7,2,'wood');teeth((-19,-9,0),13,2.5)
        else:t([(-20,-7,0),(-18,12,0),(14,12,0),(18,-7,0)],2);rod((-20,-7,0),(18,-7,0),.6);b((20,-7,0),(5,16,5),'red')
    elif k in ('shovel','garden_fork','rake','hoe'):
        rod((0,-7,0),(0,23,0),1.5,'wood');ring((0,24,0),4,1,'wood')
        if k=='shovel':prism([(-8,-5),(8,-5),(8,-16),(0,-24),(-8,-16)],2,'metal')
        elif k=='garden_fork':
            rod((-8,-10,0),(8,-10,0),2)
            for x in (-8,-3,3,8):rod((x,-10,0),(x,-24,0),.9)
        elif k=='rake':
            rod((-17,-10,0),(17,-10,0),1.4)
            for x in range(-16,17,4):rod((x,-10,0),(x,-16,2),.7)
        else:b((0,-12,4),(18,2,13),'metal')
    elif k=='crowbar':t([(4,25,0),(0,22,0),(0,-17,0),(-6,-23,0),(-10,-23,0)],2)
    elif k=='spirit_level':
        b((0,0,0),(43,8,6),'gold')
        for x in (-14,0,14):e((x,0,3),(4,2.5,1),'glass');e((x+1,0,4),(1,1,1),'white')
    elif k=='tape_measure':b((0,0,0),(21,23,10),'gold');b((14,-9,0),(18,1,5),'white');b((24,-7,0),(2,5,6),'metal');ring((0,0,6),5,1,'dark')
    elif k=='vernier_caliper':
        b((0,0,0),(45,3,3),'metal');b((-18,7,0),(3,16,3),'metal');b((-12,-4,0),(3,9,3),'metal');b((3,3,0),(10,8,5),'metal');b((7,11,0),(3,16,3),'metal');b((6,-5,0),(3,9,3),'metal');teeth((-19,-2,2),15,2.5)
    elif k=='micrometer':t([(-5,12,0),(-15,12,0),(-20,0,0),(-15,-12,0),(0,-12,0),(9,-5,0)],2.5);rod((-7,12,0),(20,12,0),2);cyl((15,12,0),4,9)
    elif k=='hand_drill':rod((0,-20,0),(0,18,0),1.5);ring((4,0,0),9,1.5);b((0,23,0),(11,5,7),'wood');rod((12,0,0),(16,0,0),2);b((18,0,0),(5,10,5),'wood')
    elif k=='power_drill':b((0,8,0),(24,12,9),'red');b((3,-7,0),(7,23,8),'dark',-.2);b((5,-20,0),(15,5,11),'red');rod((-12,8,0),(-27,8,0),1.7);ring((-12,8,0),3,1,plane='yz')
    elif k=='soldering_iron':b((0,-8,0),(7,22,7),'dark');rod((0,3,0),(0,24,0),1);t([(0,-19,0),(8,-25,0),(17,-22,0)],.7,'dark')
    elif k=='bench_vise':b((0,-15,0),(26,5,17),'metal');b((0,-5,0),(12,17,10),'metal');b((-11,6,0),(6,13,17),'metal');b((8,6,0),(6,13,17),'metal');rod((-17,-2,0),(22,-2,0),2);rod((22,-10,0),(22,8,0),1)
    elif k=='c_clamp':t([(9,17,0),(-9,17,0),(-16,10,0),(-16,-12,0),(-8,-17,0),(9,-17,0)],3);rod((9,-25,0),(9,10,0),1.3);rod((3,-24,0),(16,-24,0),1);b((9,10,0),(8,3,8),'metal')
    elif k=='paint_roller':b((0,-16,0),(5,16,5),'dark');t([(0,-9,0),(0,3,0),(-12,3,0),(-12,15,0),(10,15,0)],1);b((0,15,0),(24,8,8),'white')
    elif k=='paintbrush':b((0,-11,0),(6,23,4),'wood');b((0,4,0),(12,7,4),'metal');b((0,14,0),(12,14,4),'white');teeth((-5,20,0),6,2,c='wood')
    elif k=='putty_knife':b((0,-13,0),(6,19,4),'wood');prism([(-2,-4),(2,-4),(10,18),(-10,18)],1,'metal')
    elif k=='trowel':prism([(-16,-3),(0,19),(16,-3)],2,'metal');rod((0,1,0),(0,1,8),2);b((0,1,11),(17,5,5),'wood')
    elif k=='staple_gun':prism([(-16,-10),(12,-10),(12,13),(-14,13),(-14,5),(4,5),(4,-2),(-16,-2)],8,'metal');rod((-10,15,0),(13,20,0),2,'dark')
    elif k=='caulking_gun':b((0,7,0),(34,9,9),'metal');b((11,-6,0),(5,21,5),'red',-.2);rod((-25,7,0),(18,7,0));prism([(-26,5),(-17,10),(-17,4)],4,'white');rod((18,7,0),(23,13,0),1)
    elif k=='wheelbarrow':
        e((0,0,0),(16,7,11),'body');wheel(-18,-12,0,7)
        for z in (-8,8):rod((-17,-8,z),(24,4,z),1.4);rod((5,-4,z),(8,-18,z),1)
    elif k in ('ladder','stepladder'):
        for x in (-10,10):rod((x,-25,0),(x,25,0),1.5)
        for y in range(-22,25,7):rod((-10,y,0),(10,y,0),1.2)
        if k=='stepladder':
            for x in (-10,10):rod((x,25,0),(x,-25,-19),1.5)
            b((0,25,0),(24,3,9),'red');rod((-10,0,0),(-10,-5,-13),1)
    elif k in ('fire_extinguisher','scuba_tank'):
        l([(0,-23),(6,-23),(8,-19),(8,13),(5,18),(2,18),(2,22),(0,22)],c='red' if k=='fire_extinguisher' else 'gold')
        b((0,23,0),(13,3,5),'metal')
        if k=='fire_extinguisher':t([(4,18,0),(12,16,0),(13,-5,0),(11,-12,0)],1.3,'dark');dial((0,18,5),3)
        else: b((0,0,8),(11,21,4),'dark');t([(0,22,0),(12,24,0),(17,14,0)],1,'dark')
    elif k=='watering_can':cyl((0,-5,0),11,22,'body');t([(-8,4,0),(-18,12,0),(-20,-3,0),(-10,-9,0)],1.5,'body');rod((9,-9,0),(22,11,0),2,'body');e((24,13,0),(5,2,5),'metal')
    elif k=='spray_bottle':l([(0,-22),(9,-22),(10,-4),(5,7),(4,16),(0,16)],c='glass');b((4,18,0),(17,5,6),'red');rod((8,17,0),(5,8,0),1,'red')
    elif k=='bucket':l([(0,-17),(10,-17),(14,12),(12,12),(9,-15),(0,-15)],c='metal');t([(-14,10,0),(-13,23,0),(0,28,0),(13,23,0),(14,10,0)],1)
    elif k in ('frying_pan','saucepan','stockpot','wok'):
        r=14;h={'frying_pan':5,'saucepan':13,'stockpot':21,'wok':9}[k]
        l([(0,-h/2),(8,-h/2),(r,h/2),(r-1,h/2),(7,-h/2+1),(0,-h/2+1)],c='metal')
        if k in ('frying_pan','saucepan'):b((24,h/2-2,0),(23,3,5),'dark')
        else:
            for sign in (-1,1):t([(sign*13,5,-4),(sign*20,5,-4),(sign*20,5,4),(sign*13,5,4)],1.3,'dark')
        if k=='stockpot':l([(0,12),(14,12),(10,14),(0,14)],c='metal');e((0,16,0),(3,2,3),'dark')
    elif k in ('kettle','teapot'):
        e((0,-5,0),(13,12,11),'metal' if k=='kettle' else 'white');l([(0,6),(8,6),(6,9),(0,9)],c='metal');e((0,10,0),(2,2,2),'dark')
        t([(10,-7,0),(18,-2,0),(22,10,0)],2.5,'metal')
        if k=='kettle':t([(-11,1,0),(-11,20,0),(9,20,0),(11,1,0)],1.6,'dark')
        else:t([(-10,3,0),(-20,7,0),(-22,-8,0),(-11,-12,0)],1.8,'white')
    elif k=='coffee_pot':l([(0,-20),(10,-20),(12,-6),(8,-4),(11,0),(10,15),(0,19)],c='metal',sides=8);t([(-10,12,0),(-19,13,0),(-19,0,0),(-10,-1,0)],2,'dark');prism([(9,15),(18,10),(9,8)],4,'metal');e((0,21,0),(2,2,2),'dark')
    elif k=='french_press':cyl((0,-3,0),9,29,'glass');cyl((0,13,0),10,3);rod((0,13,0),(0,23,0));e((0,24,0),(3,2,3),'dark');t([(9,10,0),(17,10,0),(17,-10,0),(9,-10,0)],1.5,'dark');ring((0,-16,0),9,1.5,plane='xz')
    elif k=='coffee_grinder':b((0,-10,0),(23,21,19),'wood');b((0,-12,10),(16,9,2),'wood');e((0,-12,12),(2,2,2),'metal');l([(0,1),(10,1),(13,10),(12,10),(0,3)],c='metal');rod((0,7,0),(0,16,0));rod((0,16,0),(18,16,0));e((18,19,0),(3,4,3),'wood')
    elif k=='rolling_pin':cyl((0,0,0),5,30,'wood');cyl((0,-20,0),2,10,'wood');cyl((0,20,0),2,10,'wood')
    elif k=='whisk':b((0,-17,0),(4,17,4),'dark');
    elif k=='ladle':rod((0,-10,0),(0,25,0),1.3);e((0,-16,0),(9,5,9),'metal');e((0,-14,0),(7,1,7),'dark')
    elif k=='slotted_spatula':b((0,-12,0),(4,25,3),'wood');b((0,11,0),(15,17,2),'metal');
    elif k in ('colander','strainer'):
        l([(0,-10),(7,-10),(16,5),(15,5),(6,-8),(0,-8)],c='metal')
        for y,r in ((-5,10),(0,13),(5,16)):
            for i in range(12):
                a=i*math.tau/12;e((r*math.cos(a),y,r*math.sin(a)),(.8,.8,.8),'dark')
        if k=='strainer':b((27,5,0),(24,2,4),'wood')
        else:
            for x in (-18,18):ring((x,5,0),4,.8,plane='xz')
    elif k=='grater':prism([(-12,-19),(12,-19),(8,14),(-8,14)],10,'metal');t([(-7,14,0),(-7,21,0),(7,21,0),(7,14,0)],1.5,'dark');
    elif k=='corkscrew':rod((-12,17,0),(12,17,0),3,'wood');rod((0,17,0),(0,8,0),1);t([(3*math.cos(i*.4),8-i*.6,3*math.sin(i*.4)) for i in range(48)],.7)
    elif k=='can_opener':b((0,-13,0),(5,25,4),'dark');b((7,-13,0),(4,25,4),'dark',.2);ring((0,5,0),5,1.7);rod((-6,9,0),(12,9,0),1.2);e((12,9,0),(2,5,2),'dark')
    elif k=='mortar_pestle':l([(0,-16),(10,-16),(14,1),(13,9),(11,8),(8,-8),(0,-8)],c='white');rod((2,-3,0),(14,23,0),3,'white')
    elif k=='meat_grinder':b((0,-1,0),(20,16,12),'metal');l([(0,7),(5,7),(5,16),(10,19),(0,19)],c='metal');ring((-12,-1,0),6,1.6,plane='yz');rod((11,-1,0),(18,-1,0),1.5);rod((18,-1,0),(18,-14,0),1.5);b((18,-15,0),(7,4,4),'wood');b((0,-17,0),(4,18,5),'metal')
    elif k=='toaster':b((0,0,0),(29,21,17),'metal');
    elif k=='blender':b((0,-17,0),(20,9,18),'white');l([(0,-12),(7,-12),(10,16),(9,16),(6,-10),(0,-10)],c='glass');cyl((0,18,0),10,3,'dark');t([(9,12,0),(17,12,0),(17,-2,0),(8,-2,0)],1.3,'white');e((0,-16,10),(2,2,1),'red')
    elif k=='stand_mixer':b((0,-20,0),(28,4,21),'white');b((-10,-6,0),(7,27,10),'body');b((0,12,0),(29,11,10),'body');rod((10,7,0),(10,-5,0));l([(0,-17),(8,-17),(13,-4),(12,-4),(7,-15),(0,-15)],(5,0,0),'metal')
    elif k in ('microwave','refrigerator','washing_machine'):
        if k=='microwave':b((0,0,0),(39,23,22),'white');b((-5,0,12),(26,17,1),'dark');b((15,0,13),(3,10,2),'metal');e((15,8,12),(2,2,1),'dark')
        elif k=='refrigerator':b((0,0,0),(24,46,22),'white');b((0,9,12),(23,1,1),'dark');b((8,16,13),(2,9,2),'metal');b((8,-2,13),(2,12,2),'metal')
        else:b((0,0,0),(32,35,26),'white');ring((0,-4,14),11,2,'metal');e((0,-4,13),(9,9,2),'glass');dial((9,13,14),3);b((-8,13,14),(11,4,1),'dark')
    elif k=='vacuum_cleaner':e((0,-12,0),(15,8,10),'red');four_wheels((-10,10),-17,8,4);t([(10,-8,0),(19,3,0),(18,22,0),(5,22,0),(-6,0,0)],2,'dark');rod((-6,0,0),(-16,-16,0),1.3);b((-17,-18,0),(17,4,7),'dark')
    elif k=='electric_iron':prism([(-17,-10),(17,-10),(13,0),(-13,7)],13,'white');b((0,-12,0),(35,2,15),'metal');t([(-10,5,0),(-8,14,0),(9,14,0),(12,1,0)],2.5,'dark')
    elif k=='sewing_machine':b((0,-18,0),(35,4,19),'white');b((11,-1,0),(9,31,12),'body');b((-1,13,0),(31,9,12),'body');b((-14,6,0),(6,13,8),'body');rod((-14,0,0),(-14,-13,0),.7);cyl((9,21,0),2,8,'red');ring((17,5,0),6,2,plane='yz')
    elif k=='desk_fan':b((0,-23,0),(22,4,15),'white');rod((0,-21,0),(0,0,0),2,'white');ring((0,7,0),15,1.2);e((0,7,0),(3,3,3),'metal');
    elif k=='hair_dryer':b((0,8,0),(28,12,12),'red');b((6,-7,0),(7,23,7),'dark',-.3);ring((-14,8,0),5,1.4,plane='yz');t([(10,-18,0),(16,-24,0),(23,-21,0)],.8,'dark')
    elif k=='telephone':b((0,-8,0),(33,12,23),'dark');ring((0,-1,7),7,1.7,'metal',plane='xz');t([(-15,7,0),(-12,12,0),(12,12,0),(15,7,0)],3,'dark');e((-15,5,0),(6,4,6),'dark');e((15,5,0),(6,4,6),'dark');t([(15,3,0),(22,-2,0),(20,-15,0),(14,-16,0)],1,'dark')
    elif k=='camera':b((0,0,0),(34,22,15),'dark');b((0,13,0),(12,5,10),'metal');ring((0,0,13),8,2);e((0,0,14),(6,6,2),'glass');b((12,13,0),(6,3,5),'red');b((-11,6,8),(5,4,2),'glass')
    elif k=='binoculars':
        for x in (-9,9):e((x,0,0),(7,18,7),'dark');cyl((x,19,0),5,4,'glass');cyl((x,-18,0),7,3,'glass')
        b((0,0,0),(18,7,5),'dark');cyl((0,4,0),3,6)
    elif k=='telescope':tripod(-1);rod((-17,10,0),(17,20,0),5,'white');ring((-18,10,0),5,1,plane='yz');rod((-19,10,0),(-23,10,0),2);b((0,2,0),(10,7,10),'metal')
    elif k=='microscope':b((0,-22,0),(28,4,19),'metal');t([(9,-20,0),(15,-7,0),(13,10,0),(4,17,0)],3,'white');b((-3,-4,0),(22,3,17),'dark');rod((3,15,0),(-5,23,0),3,'dark');rod((1,11,0),(-3,0,0),2);dial((14,0,6),3);e((-3,-14,0),(5,3,5),'white')
    elif k=='balance_scale':b((0,-22,0),(23,4,15),'wood');rod((0,-20,0),(0,20,0),2,'gold');rod((-19,15,0),(19,15,0),1.5,'gold');
    elif k=='hourglass':
        for y in (-22,22):cyl((0,y,0),12,3,'wood')
        for x in (-9,9):rod((x,-21,-6),(x,21,-6),1,'wood')
        l([(0,-20),(9,-20),(8,-14),(1,0),(8,14),(9,20),(0,20)],c='glass');l([(0,-19),(8,-19),(0,-7)],c='gold');rod((0,-7,0),(0,2,0),.35,'gold')
    elif k=='globe':e((0,6,0),(15,15,15),'blue');ring((0,6,0),18,1.2,'gold');rod((0,-12,0),(0,-22,0),2,'gold');cyl((0,-24,0),11,3,'wood');t([(-9,16,11),(-3,12,14),(1,5,14),(6,-2,12)],2,'body')
    elif k=='abacus':
        for x in (-20,20):b((x,0,0),(3,32,4),'wood')
        for y in (-16,16):b((0,y,0),(43,3,4),'wood')
        for y in (-11,-4,3,10):
            rod((-19,y,0),(19,y,0),.6)
            for x in (-14,-9,-4,5,10,15):e((x,y,0),(2,2.5,3),'wood')
    elif k in ('typewriter','keyboard','printer','monitor','computer_mouse','projector','radio','television','game_controller'):
        if k=='typewriter':b((0,-9,0),(38,12,27),'dark');b((0,1,-8),(35,9,6),'metal');rod((-22,5,-8),(22,5,-8),2);b((0,11,-10),(27,16,1),'white')
        elif k=='keyboard':b((0,0,0),(43,4,19),'dark')
        elif k=='printer':b((0,-3,0),(33,20,25),'white');b((0,8,-3),(25,3,18),'dark');b((0,-6,14),(24,3,3),'dark');b((0,-7,23),(23,1,17),'white');b((0,16,-10),(21,15,1),'white')
        elif k=='monitor':b((0,7,0),(39,26,5),'dark');b((0,7,3),(35,22,1),'blue');rod((0,-7,0),(0,-20,0),2);b((0,-22,0),(22,3,15),'metal')
        elif k=='computer_mouse':e((0,0,0),(10,5,17),'white');rod((0,5,0),(0,4,13),.4,'dark');e((0,5,6),(1.4,1,3),'dark');t([(0,0,16),(3,0,25),(13,0,25)],.6,'dark')
        elif k=='projector':b((0,-8,0),(29,18,19),'dark');ring((0,-7,12),6,2);e((0,-7,14),(4,4,2),'glass');
        elif k=='radio':b((0,0,0),(35,24,13),'wood');ring((-8,0,7),8,1.6,'dark');b((9,4,7),(12,6,1),'glass');dial((9,-6,8),3);rod((14,12,0),(23,30,0),.6);t([(-10,13,0),(-10,19,0),(10,19,0),(10,13,0)],1,'dark')
        elif k=='television':b((0,0,0),(38,29,23),'wood');e((-4,0,13),(14,11,2),'glass');dial((15,7,13),2);dial((15,-1,13),2);rod((0,15,0),(-13,29,0),.6);rod((0,15,0),(13,29,0),.6)
        else:e((0,3,0),(18,7,7),'dark');e((-13,-5,0),(6,13,6),'dark');e((13,-5,0),(6,13,6),'dark');b((-8,5,7),(3,9,1),'metal');b((-8,5,7),(9,3,1),'metal');
    elif k=='flashlight':cyl((0,-4,0),5,30,'dark');l([(0,11),(5,11),(9,18),(9,22),(0,22)],c='metal');cyl((0,23,0),7,1,'white');b((0,0,5),(3,6,1),'red')
    elif k in ('table_lamp','street_lamp','traffic_light'):
        cyl((0,-24,0),10,3,'dark');rod((0,-23,0),(0,18,0),1.6,'metal')
        if k=='table_lamp':l([(0,10),(13,10),(6,25),(0,25)],c='white')
        elif k=='street_lamp':t([(0,17,0),(0,25,0),(11,28,0),(17,24,0)],1.5);e((17,22,0),(7,3,5),'white')
        else:
            b((0,12,0),(12,30,9),'dark')
            for y,c in ((22,'red'),(12,'gold'),(2,'body')):e((0,y,5),(4,4,1),c);b((0,y+4,7),(10,1,6),'dark')
    elif k=='mailbox':b((0,-20,0),(4,18,4),'wood');b((0,0,0),(27,17,17),'blue');e((0,8,0),(13.5,5,8.5),'blue');b((14,0,0),(1,15,16),'dark');rod((0,3,10),(0,18,10));b((4,17,10),(9,5,1),'red')
    elif k=='postbox':b((0,-2,0),(23,34,19),'red');e((0,16,0),(11.5,5,9.5),'red');b((0,8,10),(15,3,1),'dark');b((0,-10,10),(17,13,1),'metal');legs(-19,-24,8,6,'dark')
    elif k=='fire_hydrant':cyl((0,-4,0),6,30,'red');e((0,12,0),(7,5,7),'red');rod((-13,1,0),(13,1,0),4,'red');ring((0,-18,0),8,1.5,plane='xz');b((0,18,0),(3,4,3),'metal')
    elif k in ('park_bench','rocking_chair','office_chair','stool'):
        width=20 if k=='park_bench' else 11;depth=7
        b((0,-1,0),(width*2,3,17),'wood' if k!='office_chair' else 'dark')
        if k!='stool':
            for y in (8,14,20):b((0,y,-7),(width*2,4,2),'wood' if k!='office_chair' else 'dark')
            for x in (-width+2,width-2):rod((x,-15,-7),(x,22,-7),1.3)
        if k=='office_chair':
            rod((0,-3,0),(0,-17,0),2)
            for i in range(5):
                a=i*math.tau/5;x,z=14*math.cos(a),14*math.sin(a);rod((0,-17,0),(x,-20,z));e((x,-22,z),(2,2,2),'dark')
        else:legs(-2,-19,width-3,6)
        if k=='rocking_chair':
            for x in (-10,10):t([(x,-18,-16),(x,-22,-8),(x,-23,0),(x,-22,8),(x,-18,16)],1.4,'wood')
    elif k in ('wheelchair','shopping_cart','baby_stroller'):
        if k=='wheelchair':
            for z in (-11,11):wheel(-3,-11,z,11);wheel(13,-18,z,4);t([(-12,16,z),(-10,16,z),(-10,-6,z),(12,-6,z),(16,-20,z)],1)
            b((0,-4,0),(22,3,19),'dark');b((-10,5,0),(3,22,19),'dark');b((16,-20,0),(9,2,18),'metal')
        elif k=='shopping_cart':
            four_wheels((-13,13),-20,9,3);b((0,-14,0),(29,2,18),'metal')
            for z in (-10,10):t([(-15,-17,z),(-18,20,z),(-23,22,z)],1);t([(-15,-4,z),(-15,14,z),(17,14,z),(13,-4,z),(-15,-4,z)],.8)
            rod((-23,22,-10),(-23,22,10),1.5,'red')
            for x in range(-12,15,4):rod((x,-4,-10),(x,14,-10),.5);rod((x,-4,10),(x,14,10),.5)
        else:
            four_wheels((-13,13),-20,9,4);b((0,-8,0),(25,3,19),'blue');b((-10,3,0),(4,25,19),'blue');e((-5,12,0),(12,10,12),'blue')
            for z in (-10,10):t([(-20,23,z),(-15,20,z),(13,-18,z)],1);rod((-13,-18,z),(12,3,z))
    elif k in ('suitcase','backpack'):
        b((0,-1,0),(27,33,13),'wood' if k=='suitcase' else 'blue');t([(-6,16,0),(-6,23,0),(6,23,0),(6,16,0)],1.4,'dark')
        if k=='suitcase':
            for x in (-10,10):b((x,0,7),(2,30,1),'gold');e((x,-19,0),(2,2,2),'dark')
        else:
            b((0,-5,8),(20,15,4),'body')
            for x in (-8,8):t([(x,12,-7),(x,12,-13),(x,-12,-13),(x,-12,-7)],1.5,'dark')
    elif k=='umbrella':
        l([(0,25),(8,23),(17,16),(22,10),(0,12)],c='blue');rod((0,25,0),(0,-18,0),.9);t([(0,-18,0),(0,-24,0),(5,-25,0),(8,-21,0)],1,'wood')
        for i in range(8):
            a=i*math.tau/8;rod((0,24,0),(22*math.cos(a),10,22*math.sin(a)),.4)
    elif k=='spectacles':
        for x in (-10,10):ring((x,0,0),8,1,'gold');rod((x*1.8,2,0),(x*1.8,2,-21),.7,'gold')
        t([(-2,1,0),(0,3,0),(2,1,0)],.8,'gold')
    elif k=='padlock':b((0,-8,0),(25,23,10),'gold');t([(-9,2,0),(-9,16,0),(-5,22,0),(5,22,0),(9,16,0),(9,2,0)],2.2);e((0,-6,6),(2,2,1),'dark');b((0,-9,6),(2,5,1),'dark')
    elif k=='key':ring((0,16,0),7,2,'gold');rod((0,9,0),(0,-21,0),2,'gold');b((5,-18,0),(10,4,3),'gold');b((5,-10,0),(10,3,3),'gold')
    elif k=='door_knob':ring((0,0,0),12,2);rod((0,0,0),(0,0,12),3);e((0,0,16),(7,7,6),'gold')
    elif k=='door_hinge':
        for x in (-9,9):b((x,0,0),(16,30,2),'metal')
        cyl((0,0,0),3,34)
        for x in (-11,11):
            for y in (-10,10):e((x,y,1.5),(2,2,.5),'dark')
    elif k=='zipper':
        for x in (-4,4):
            b((x,0,0),(5,45,1),'blue')
            for y in range(-20,22,4):b((x/2,y,1),(4,2,2),'metal')
        b((0,8,1),(9,7,4),'metal');ring((0,15,3),4,1,'metal')
    elif k=='safety_pin':t([(-5,18,0),(-7,-17,0),(-3,-22,0),(3,-22,0),(7,-17,0),(7,18,0),(2,21,0),(-3,18,0)],.9);b((0,20,0),(8,7,3),'metal')
    elif k=='clothespin':
        for z in (-2,2):b((0,0,z),(7,38,3),'wood',.08 if z>0 else -.08)
        ring((0,0,0),4,1,plane='yz');rod((-4,-4,3),(4,-4,3),1)
    elif k=='paperclip':t([(3,-14,0),(3,15,0),(-1,19,0),(-5,15,0),(-5,-17,0),(0,-23,0),(7,-17,0),(7,20,0),(1,26,0),(-9,20,0),(-9,-12,0)],.9)
    elif k=='stapler':b((0,-8,0),(12,4,35),'dark');b((0,0,0),(11,8,34),'red');b((0,-5,0),(8,2,30),'metal')
    elif k=='hole_punch':b((0,-10,0),(31,5,22),'dark');b((0,2,0),(29,5,17),'metal');
    elif k=='adhesive_tape_dispenser':prism([(-20,-12),(20,-12),(20,1),(12,1),(10,-6),(-3,-6),(-9,12),(-20,12)],12,'dark');ring((-12,4,0),7,2.5,'gold');rod((-7,9,0),(20,1,0),.6,'white');teeth((15,2,0),4,1.5)
    elif k=='pencil_sharpener':b((0,-5,0),(22,24,18),'wood');ring((0,3,10),4,1.5);rod((11,-1,0),(19,-1,0));rod((19,-1,0),(19,-12,0));b((19,-13,0),(6,3,4),'dark')
    elif k=='fountain_pen':l([(0,-26),(1,-24),(3,-12),(3,13),(2,21),(0,22)],c='dark');prism([(-2,21),(0,31),(2,21)],1,'gold');b((0,6,3),(1,12,1),'gold')
    elif k=='compass_drawing':e((0,20,0),(3,3,3),'metal');rod((0,20,0),(-13,-23,0),1.2);rod((0,20,0),(13,-23,0),1.2);rod((-6,0,0),(7,0,0),.7);b((0,26,0),(4,8,4),'dark')
    elif k=='rubber_stamp':b((0,-15,0),(25,4,16),'dark');cyl((0,-9,0),8,8,'wood');rod((0,-4,0),(0,7,0),4,'wood');e((0,14,0),(7,8,7),'wood')
    elif k=='ink_bottle':b((0,-7,0),(20,23,15),'glass');cyl((0,9,0),5,9,'glass');cyl((0,16,0),7,5,'dark');b((0,-6,8),(13,10,1),'white')
    elif k=='book':b((0,0,0),(30,5,39),'white');b((0,-3,0),(32,1,41),'red');b((0,3,0),(32,1,41),'red');b((-15,0,0),(2,7,41),'red');b((0,4,0),(15,.5,2),'gold')
    elif k.startswith('chess_'):
        l([(0,-23),(12,-23),(12,-20),(8,-16),(6,-12),(3,5),(0,7)],c='white')
        if k=='chess_pawn':e((0,9,0),(7,7,7),'white')
        elif k=='chess_rook':
            cyl((0,9,0),9,8,'white')
            for i in range(6):a=i*math.tau/6;b((8*math.cos(a),16,8*math.sin(a)),(4,6,4),'white')
        elif k=='chess_knight':prism([(-7,-1),(-7,15),(-3,25),(3,20),(12,12),(10,5),(3,8),(5,-1)],9,'white');e((3,16,5),(.8,.8,.7),'dark')
        elif k=='chess_bishop':e((0,12,0),(7,11,7),'white');rod((-3,13,6),(3,20,6),.7,'dark');e((0,24,0),(2,2,2),'white')
        elif k=='chess_queen':
            l([(0,3),(6,3),(9,17),(0,17)],c='white')
            for i in range(7):a=i*math.tau/7;e((8*math.cos(a),20,8*math.sin(a)),(2,3,2),'white')
        else:cyl((0,12,0),6,16,'white');b((0,25,0),(3,12,3),'white');b((0,26,0),(10,3,3),'white')
    elif k in ('domino','die'):
        if k=='domino':
            b((0,0,0),(18,35,5),'white');b((0,0,3),(16,.6,.6),'dark')
            for x,y in ((0,9),(-5,-7),(5,-7),(-5,-13),(5,-13)):e((x,y,3),(1.4,1.4,.5),'dark')
        else:
            b((0,0,0),(23,23,23),'white')
            for x,y in ((0,0),(-7,-7),(7,-7),(-7,7),(7,7)):e((x,y,12),(2,2,.5),'dark')
            for z in (-6,6):e((12,0,z),(.5,2,2),'dark');e((0,12,z),(2,.5,2),'dark')
    elif k=='spinning_top':l([(0,-23),(2,-17),(14,-3),(15,2),(6,10),(2,10),(2,21),(0,21)],c='wood')
    elif k=='yo_yo':
        for z in (-4,4):e((0,0,z),(14,14,3),'red');ring((0,0,z*1.6),9,.8,'gold')
        t([(0,0,0),(4,10,0),(1,24,0)],.4,'white')
    elif k=='rubiks_cube':
        colors=('red','blue','gold')
        for x in (-9,0,9):
            for y in (-9,0,9):
                for z in (-9,0,9):b((x,y,z),(8.2,8.2,8.2),colors[(int(x/9)+int(y/9)+int(z/9))%3])
    elif k in ('skateboard','roller_skate','ice_skate','ski','sled','snowshoe'):
        if k=='skateboard':b((0,0,0),(40,3,12),'wood');four_wheels((-12,12),-5,6,3)
        elif k in ('roller_skate','ice_skate'):
            b((0,-2,0),(31,7,12),'white');b((-10,8,0),(10,22,12),'white');b((0,-7,0),(33,2,13),'metal')
            if k=='roller_skate':four_wheels((-10,10),-12,7,4)
            else:t([(-17,-9,0),(-13,-16,0),(16,-16,0),(20,-12,0)],1.2)
            for y in (2,6,10,14):rod((-6,y,7),(-14,y,7),.6,'dark')
        elif k=='ski':
            for z in (-5,5):b((0,0,z),(49,2,6),'red');t([(-24,0,z),(-28,3,z),(-29,7,z)],1.5,'red');b((0,3,z),(11,4,4),'dark')
        elif k=='sled':
            for z in (-9,9):t([(-23,-8,z),(-18,-12,z),(21,-12,z),(25,-6,z),(23,0,z)],1.5);rod((-12,-11,z),(-12,0,z));rod((12,-11,z),(12,0,z))
            for z in (-6,-2,2,6):b((0,0,z),(35,3,3),'wood')
        else:
            pts=[(11*math.cos(a),22*math.sin(a),0) for a in np.linspace(0,math.tau,40,endpoint=False)];t(pts,1.2,'wood',True)
            for y in range(-15,16,5):rod((-8,y,0),(8,y,0),.5,'white')
            for x in (-6,-2,2,6):rod((x,-15,0),(x,15,0),.5,'white')
    elif k in ('tennis_racket','badminton_racket'):
        rx,ry=(12,16) if k=='tennis_racket' else (10,15)
        t([(rx*math.cos(a),9+ry*math.sin(a),0) for a in np.linspace(0,math.tau,40,endpoint=False)],1.1,'body',True)
        rod((0,-25,0),(0,-7,0),1.5,'dark')
        for x in range(-6,7,3):rod((x,0,0),(x,20,0),.25,'white')
        for y in range(0,22,3):rod((-8,y,0),(8,y,0),.25,'white')
        if k=='tennis_racket':rod((0,-15,0),(-7,-3,0));rod((0,-15,0),(7,-3,0))
    elif k=='baseball_glove':e((0,-6,0),(13,11,5),'wood');
    elif k=='baseball_bat':l([(0,-28),(2,-28),(2,-24),(1.5,-20),(2,-5),(4,12),(4,24),(2,28),(0,28)],c='wood')
    elif k=='golf_club':rod((0,-17,0),(0,28,0),.8);b((0,21,0),(3,16,3),'dark');e((6,-20,0),(9,4,5),'metal')
    elif k=='bowling_pin':l([(0,-23),(7,-23),(9,-13),(7,-3),(3,8),(3,14),(5,18),(4,24),(0,26)],c='white');cyl((0,10,0),3.2,3,'red')
    elif k=='bowling_ball':e((0,0,0),(17,17,17),'blue');
    elif k=='basketball_hoop':rod((0,-25,-7),(0,18,-7),1.7);b((0,18,0),(34,23,2),'white');b((0,14,2),(12,8,1),'red');ring((0,10,11),8,1,'red',plane='xz');
    elif k in ('football_helmet','fencing_mask'):
        e((0,5,0),(15,17,13),'body' if k=='football_helmet' else 'dark');e((0,1,10),(12,13,5),'dark')
        for y in (-5,2,9):t([(-13,y,7),(-10,y,18),(10,y,18),(13,y,7)],.8,'metal')
        if k=='fencing_mask':
            for x in range(-9,10,3):rod((x,-8,15),(x,17,15),.35)
    elif k=='archery_bow':t([(0,-27,0),(-8,-17,0),(-10,0,0),(-8,17,0),(0,27,0)],1.5,'wood');rod((0,-27,0),(0,27,0),.3,'white');rod((-8,0,0),(26,0,0),.6,'wood');prism([(24,-2),(29,0),(24,2)],1,'metal')
    elif k=='fishing_rod':rod((0,-26,0),(5,29,0),.65,'wood');b((0,-19,0),(3,14,3),'dark');ring((6,-12,0),4,1);t([(5,29,0),(13,-12,0),(13,-22,0),(16,-24,0),(18,-20,0)],.3,'white')
    elif k=='anchor':rod((0,-15,0),(0,22,0),2);ring((0,26,0),5,1.3);rod((-13,15,0),(13,15,0),1.5);t([(-19,-8,0),(-13,-18,0),(0,-23,0),(13,-18,0),(19,-8,0)],2);prism([(-23,-10),(-16,-8),(-17,-2)],2,'metal');prism([(23,-10),(16,-8),(17,-2)],2,'metal')
    elif k=='lifebuoy':ring((0,0,0),16,5,'white');
    elif k=='diving_fins':
        for z in (-6,6):prism([(-20,-9),(8,-6),(16,-2),(16,2),(8,6),(-20,9)],3,'blue');e((9,0,z),(8,4,3),'dark')
    elif k=='ship_wheel':ring((0,0,0),15,1.8,'wood');
    elif k=='propeller':
        e((0,0,0),(4,4,5),'metal')
        for i in range(3):
            a=i*math.tau/3;add(sphere_mesh(1,20,12),(12*math.cos(a),12*math.sin(a),0),(13,4,1.5),a,c='wood')
    elif k in ('bicycle','unicycle','kick_scooter','motorcycle'):
        if k=='unicycle':wheel(0,-10,0,12);rod((0,-10,0),(0,21,0),1.5);b((0,22,0),(15,3,6),'dark');rod((-6,-12,0),(6,-8,0),1);b((-7,-12,0),(5,2,5),'dark');b((7,-8,0),(5,2,5),'dark')
        else:
            for x in (-19,19):wheel(x,-12,0,8 if k=='kick_scooter' else 10)
            if k=='kick_scooter':b((0,-11,0),(32,3,7),'metal');rod((17,-12,0),(14,23,0),1.3);rod((6,23,0),(22,23,0),1.4,'dark')
            else:
                for a,bb in (((-19,-12,0),(-8,10,0)),((-8,10,0),(4,-12,0)),((4,-12,0),(-19,-12,0)),((-8,10,0),(12,10,0)),((12,10,0),(4,-12,0)),((12,10,0),(19,-12,0))):rod(a,bb,1,'body')
                b((-8,14,0),(11,3,6),'dark');rod((12,10,0),(11,20,0));rod((7,21,-4),(16,21,4))
                if k=='motorcycle':e((2,8,0),(11,6,6),'red');b((0,-4,0),(13,12,9),'metal');b((-12,12,0),(14,4,9),'dark');e((17,12,0),(3,4,4),'white')
    elif k in ('car','bus','pickup_truck','dump_truck','fire_engine','ambulance','tractor','excavator','bulldozer','forklift','road_roller','concrete_mixer_truck','steam_locomotive','tram'):
        four_wheels((-16,15),-14,10,7 if k=='tractor' else 6);b((0,-8,0),(43,5,20),'metal')
        if k=='car':b((0,-1,0),(43,9,21),'body');b((-2,8,0),(23,13,18),'body');b((-2,9,10),(18,7,1),'glass');b((11,8,0),(1,9,16),'glass')
        elif k in ('bus','tram','ambulance'):
            b((0,3,0),(44,26,21),'white' if k=='ambulance' else 'body')
            for x in range(-16,18,8):b((x,8,11),(6,9,1),'glass')
            if k=='ambulance':b((0,20,0),(17,4,9),'red');b((0,-1,11),(3,11,1),'red');b((0,-1,11),(11,3,1),'red')
            if k=='tram':t([(-4,17,0),(0,28,0),(8,22,0),(0,17,0)],.7);rod((-5,28,0),(6,28,0),1)
        elif k in ('pickup_truck','dump_truck','fire_engine','concrete_mixer_truck'):
            b((14,1,0),(15,21,20),'red' if k=='fire_engine' else 'body');b((14,5,11),(11,8,1),'glass')
            if k=='pickup_truck':b((-9,-1,-9),(27,10,2),'body');b((-9,-1,9),(27,10,2),'body');b((-22,-1,0),(2,10,20),'body')
            elif k=='dump_truck':b((-8,3,0),(27,17,23),'gold');b((-8,12,0),(24,1,20),'dark')
            elif k=='fire_engine':
                b((-9,-1,0),(27,14,20),'red')
                for z in (-5,5):rod((-23,13,z),(19,13,z),.8)
                for x in range(-21,20,4):rod((x,13,-5),(x,13,5),.6)
                b((15,14,0),(10,3,10),'blue')
            else:e((-8,6,0),(15,10,10),'white');ring((-8,6,0),10,.8,'red',plane='yz');b((-21,-1,0),(8,2,18),'metal')
        elif k=='tractor':b((8,-2,0),(26,15,15),'red');b((-10,10,0),(15,22,16),'glass');b((-10,23,0),(20,3,21),'red');rod((10,6,-5),(10,22,-5),1.5,'dark');
        elif k in ('excavator','bulldozer'):
            b((-8,5,0),(18,21,19),'glass');b((-8,17,0),(21,3,22),'gold')
            for z in (-12,12):b((0,-13,z),(42,10,5),'dark')
            if k=='excavator':rod((2,6,0),(13,30,0),3,'gold');rod((13,30,0),(30,7,0),2.5,'gold');prism([(25,8),(36,4),(34,-7),(23,-5)],13,'metal')
            else:rod((1,-7,-8),(25,-10,-8),1.5);rod((1,-7,8),(25,-10,8),1.5);b((26,-7,0),(4,18,31),'gold')
        elif k=='forklift':b((-9,-1,0),(22,17,19),'gold');b((11,6,0),(3,39,20),'metal');b((24,-14,7),(23,2,3),'metal');b((24,-14,-7),(23,2,3),'metal');b((-8,19,0),(23,3,23),'gold');rod((-17,0,-10),(-17,18,-10));rod((-17,0,10),(-17,18,10))
        elif k=='road_roller':b((-8,1,0),(19,19,18),'gold');b((-8,14,0),(24,3,23),'gold');e((17,-13,0),(9,9,14),'metal');
        else: # Steam locomotive: boiler, smokestack, cab and driving rods.
            e((4,0,0),(17,9,9),'dark');b((-16,6,0),(14,24,21),'red');b((-16,20,0),(19,3,25),'dark');cyl((12,16,0),3,16,'dark');cyl((0,12,0),4,7,'gold');rod((-17,-14,12),(15,-14,12),1.3)
        for z in (-7,7):e((22,-3,z),(1.3,2,2),'white')
    elif k=='tower_crane':
        b((0,-24,0),(20,3,20),'metal')
        for x in (-4,4):rod((x,-23,-4),(x,27,-4),1,'gold');rod((x,-23,4),(x,27,4),1,'gold')
        rod((-20,23,0),(35,23,0),2,'gold');rod((0,32,0),(-20,23,0),.5);rod((0,32,0),(35,23,0),.5);rod((0,23,0),(0,32,0),1);rod((28,23,0),(28,-3,0),.5);t([(28,-3,0),(28,-8,0),(32,-8,0),(33,-5,0)],1);b((-17,20,0),(9,9,10),'dark')
    elif k=='cable_car':b((0,-5,0),(29,23,22),'red');b((0,1,12),(24,10,1),'glass');b((0,8,0),(33,3,26),'dark');rod((0,9,0),(0,26,0),2);ring((0,27,0),4,1.5)
    elif k in ('sailboat','canoe','submarine','tugboat'):
        if k=='canoe':hull(49,7);rod((-19,0,0),(20,0,0),.8,'wood');b((0,1,0),(4,1,12),'wood');rod((-12,5,-14),(13,5,14),1,'wood');e((16,5,17),(7,1,4),'wood')
        elif k=='submarine':e((0,0,0),(26,9,10),'gold');b((0,12,0),(11,13,8),'gold');t([(0,18,0),(0,25,0),(6,25,0)],1.3);b((-22,0,0),(3,17,3),'metal');b((-22,0,0),(3,3,20),'metal');
        else:
            hull(43,10)
            if k=='sailboat':rod((0,-2,0),(0,32,0),1,'wood');prism([(1,30),(1,3),(22,3)],.8,'white');prism([(-2,25),(-18,3),(-2,3)],.8,'body')
            else:b((0,6,0),(18,13,15),'white');b((0,14,0),(23,3,20),'red');cyl((-8,20,0),3,13,'dark');ring((12,-3,10),4,1.4,'dark')
    elif k in ('airplane','glider','space_shuttle'):
        e((0,0,0),(6,6,29),'white');b((0,0,0),(55,2,12),'body');b((0,3,-23),(23,2,8),'body');b((0,9,-23),(2,17,10),'body');e((0,4,15),(4,3,9),'glass')
        if k=='airplane':
            for x in (-13,13):e((x,-3,3),(3,3,10),'metal')
        elif k=='glider':b((0,0,2),(68,1.3,8),'white')
        else:
            for x in (-6,0,6):e((x,-1,-28),(3,3,4),'dark')
            prism([(-25,-8),(0,23),(25,-8)],2,'white')
    elif k=='helicopter':e((0,0,0),(11,9,15),'body');e((0,2,10),(9,7,7),'glass');rod((0,0,-10),(0,4,-31),2,'body');rod((0,9,0),(0,17,0),1.5);b((0,18,0),(57,1,4),'dark');b((0,18,0),(4,1,42),'dark');b((0,8,-29),(15,1,3),'dark');
    elif k=='rocket':l([(0,-25),(8,-25),(8,12),(6,20),(0,32)],c='white');
    elif k in ('satellite','space_station'):
        cyl((0,0,0),7,25,'metal');ring((0,0,0),8,1,'gold',plane='xz')
        for x in (-23,23):panel((x,0,0),(25,24,1));rod((0,0,0),(x,0,0),1)
        if k=='satellite':l([(0,0),(11,7),(10,7),(0,2)],(0,15,0),'white');rod((0,18,0),(0,30,0),.6)
        else:
            for y in (-17,17):b((0,y,0),(12,8,12),'white');rod((-25,y,0),(25,y,0),1.2)
    elif k=='parachute':l([(0,28),(12,25),(22,17),(23,10),(0,13)],c='red');b((0,-24,0),(8,6,7),'wood');
    elif k=='wind_turbine':rod((0,-29,0),(0,22,0),2,'white');e((0,22,0),(4,4,4),'white');
    elif k=='water_wheel':ring((0,0,0),20,2,'wood');
    elif k in ('windmill','lighthouse','water_tower','grain_silo','cooling_tower'):
        if k=='windmill':l([(0,-26),(13,-26),(8,20),(0,29)],c='white',sides=8);e((0,12,10),(3,3,3),'wood')
        elif k=='lighthouse':l([(0,-26),(12,-26),(7,18),(11,18),(11,21),(7,21),(7,28),(0,33)],c='white');cyl((0,24,0),6,6,'gold');ring((0,19,0),11,1,'dark',plane='xz')
        elif k=='water_tower':
            legs(0,-27,10,10,'metal');l([(0,0),(14,3),(14,21),(0,27)],c='metal');rod((11,-25,11),(11,18,11),.8)
        elif k=='grain_silo':l([(0,-27),(13,-27),(13,20),(0,30)],c='metal');cyl((16,-10,0),2,35);rod((16,8,0),(0,25,0),1)
        else:l([(0,-26),(19,-26),(14,-12),(10,3),(13,23),(13,25),(11,25),(8,3),(12,-12),(17,-24),(0,-24)],c='white')
    elif k=='pagoda':
        b((0,-25,0),(34,4,30),'white')
        for y,w in ((-17,27),(-4,23),(9,19),(22,14)):b((0,y,0),(w*.55,9,w*.55),'white');l([(0,y+4),(w*.7,y+4),(w*.42,y+8),(0,y+8)],c='white',sides=4)
        rod((0,28,0),(0,35,0),1,'gold')
    elif k=='torii':
        for x in (-15,15):rod((x,-25,0),(x,22,0),2.5,'red')
        b((0,22,0),(48,4,6),'dark');b((0,13,0),(42,3,4),'red');b((0,18,0),(4,8,3),'red')
    elif k=='triumphal_arch':
        for x in (-15,15):b((x,-4,0),(12,40,16),'white');b((x,-25,0),(15,4,19),'white')
        b((0,20,0),(43,10,19),'white');t([(-9,4,0),(-8,10,0),(0,15,0),(8,10,0),(9,4,0)],3,'white')
    elif k in ('suspension_bridge','drawbridge'):
        b((0,-4,0),(65,3,16),'metal')
        for x in (-20,20):
            for z in (-8,8):rod((x,-20,z),(x,23,z),1.3)
            rod((x,20,-8),(x,20,8),1)
        if k=='suspension_bridge':
            for z in (-9,9):
                t([(-32,-2,z),(-20,24,z),(0,6,z),(20,24,z),(32,-2,z)],.7)
                for x in range(-16,17,4):rod((x,-3,z),(x,6+abs(x)*.8,z),.4)
        else:
            for z in (-8,8):rod((-20,22,z),(-2,6,z),.7);rod((20,22,z),(2,6,z),.7)
            b((-8,1,0),(22,3,16),'wood',.4);b((8,1,0),(22,3,16),'wood',-.4)
    elif k=='igloo':e((0,-7,0),(24,22,24),'white');b((0,-17,23),(19,17,18),'white');b((0,-19,33),(12,12,1),'dark');
    elif k=='tent':prism([(-23,-20),(0,22),(23,-20)],37,'body');prism([(-17,-20),(0,14),(17,-20)],1,'dark');
    elif k=='castle':
        b((0,-10,0),(38,23,22),'white');b((0,-15,12),(9,14,1),'dark')
        for x in (-21,21):
            for z in (-13,13):cyl((x,0,z),6,42,'white');l([(0,21),(8,21),(0,32)],(x,0,z),'red')
        for x in range(-15,16,6):b((x,5,10),(4,6,4),'white')
    elif k=='pyramid':
        # Four-sided pyramid, actual sloping triangular faces.
        v=[];ix=[]
        pts=[(-24,-20,-24),(24,-20,-24),(24,-20,24),(-24,-20,24)]
        for j in range(4):
            tri=np.array([pts[j],pts[(j+1)%4],(0,27,0)],dtype=float);n=np.cross(tri[1]-tri[0],tri[2]-tri[0]);n/=np.linalg.norm(n);start=len(v)
            v.extend([(*p,*n) for p in tri]);ix.extend((start,start+1,start+2))
        add((np.asarray(v,dtype='f4'),np.asarray(ix,dtype='u4')),c='gold');b((0,-20,0),(48,1,48),'gold')
    elif k=='observatory':cyl((0,-14,0),23,23,'white');e((0,0,0),(24,22,24),'metal');b((0,11,20),(7,24,2),'dark');rod((0,12,15),(0,26,29),3,'white')
    elif k=='radio_telescope':tripod(-5);rod((0,-5,0),(0,12,0),3);l([(0,0),(6,1),(14,5),(22,13),(21,13),(13,6),(5,2),(0,2)],(0,6,0),'white');
    elif k=='oil_derrick':
        for x,z in ((-13,-13),(-13,13),(13,-13),(13,13)):rod((x,-27,z),(x*.2,30,z*.2),1.2,'metal')
        for y in range(-20,30,9):w=13*(30-y)/57+2;b((0,y,0),(w*2,1,w*2),'metal')
        rod((0,-27,0),(0,30,0),1);b((17,-20,0),(10,10,13),'red')
    elif k=='solar_panel':panel((0,6,0),(43,30,2));legs(-7,-23,16,6,'metal');b((0,-24,0),(38,2,17),'metal')
    elif k=='tesla_coil':b((0,-25,0),(27,4,24),'wood');cyl((0,-3,0),5,39,'wood');
    elif k=='van_de_graaff':b((0,-26,0),(26,4,22),'dark');b((0,-8,0),(6,34,9),'glass');e((0,19,0),(15,15,15),'metal');e((20,-5,0),(4,4,4),'metal');rod((20,-8,0),(20,-25,0))
    elif k=='orrery':cyl((0,-24,0),13,4,'wood');rod((0,-22,0),(0,8,0),2,'gold');e((0,8,0),(7,7,7),'gold');
    elif k=='gyroscope':
        for plane,r in (('xy',19),('xz',16),('yz',13)):ring((0,0,0),r,1.2,'gold',plane)
        rod((0,-23,0),(0,23,0),1.2);e((0,0,0),(7,3,7),'metal');cyl((0,-25,0),8,3,'dark')
    elif k=='newtons_cradle':b((0,-22,0),(39,3,20),'wood');
    elif k=='prism':prism([(-18,-15),(18,-15),(0,19)],26,'glass')
    elif k=='horseshoe_magnet':t([(-11,19,0),(-11,-7,0),(-7,-17,0),(7,-17,0),(11,-7,0),(11,19,0)],4,'red');b((-11,20,0),(8,6,8),'white');b((11,20,0),(8,6,8),'blue')
    elif k=='electromagnet':b((0,-15,0),(31,5,10),'metal');
    elif k=='electric_motor':b((0,-15,0),(31,4,24),'metal');e((0,0,0),(15,12,12),'body');rod((-23,0,0),(23,0,0),2);b((0,14,0),(13,6,10),'dark');ring((-15,0,0),8,1.2,plane='yz')
    elif k=='transformer':b((0,-14,0),(31,5,23),'metal');b((0,0,0),(25,25,16),'metal');
    elif k in ('oscilloscope','multimeter','geiger_counter'):
        if k=='oscilloscope':b((0,0,0),(42,27,23),'white');b((-8,0,13),(21,18,1),'glass');t([(-17,-1,14),(-11,3,14),(-8,-4,14),(-5,5,14),(0,0,14)],.5,'body');
        elif k=='multimeter':b((0,0,0),(23,37,9),'gold');b((0,10,5),(17,8,1),'glass');dial((0,-3,6),6);t([(-5,-17,0),(-12,-28,0),(-19,-18,0)],.7,'red');rod((-19,-18,0),(-19,-4,0),1,'dark')
        else:b((0,-2,0),(29,22,15),'wood');dial((0,2,8),7);t([(14,4,0),(23,14,0),(28,10,0),(27,-10,0)],1,'dark');rod((27,-10,0),(27,-23,0),2.3,'metal')
    elif k in ('gears','pulley','piston','crankshaft','ball_bearing','coil_spring','chain','bolt','wing_nut'):
        if k=='gears':
            for x,r in ((-10,12),(13,9)):
                ring((x,0,0),r,2);e((x,0,0),(3,3,2),'metal')
                for i in range(16):a=i*math.tau/16;b((x+(r+1)*math.cos(a),(r+1)*math.sin(a),0),(3,3,4),'metal',a);rod((x,0,0),(x+r*math.cos(a),r*math.sin(a),0),.5)
        elif k=='pulley':ring((0,0,0),14,2.2);ring((0,0,2),14,1.5);rod((-18,19,0),(18,19,0),1.5);t([(-13,-23,0),(-13,1,0),(-9,12,0),(0,15,0),(10,11,0),(14,0,0),(14,-23,0)],.8,'wood');rod((0,0,-4),(0,19,-4),2)
        elif k=='piston':cyl((0,13,0),10,17);ring((0,17,0),10,.6,'dark',plane='xz');ring((0,11,0),10,.6,'dark',plane='xz');rod((0,5,0),(0,-15,0),2);ring((0,-19,0),6,2)
        elif k=='crankshaft':
            rod((0,-27,0),(0,27,0),2)
            for y,x in ((-17,-6),(0,6),(17,-6)):b((x/2,y,0),(12,4,7),'metal');rod((x,y-4,0),(x,y+4,0),2.5)
        elif k=='ball_bearing':ring((0,0,0),19,2);ring((0,0,0),11,2);
        elif k=='coil_spring':t([(10*math.cos(i*.22),-25+i*.45,10*math.sin(i*.22)) for i in range(112)],1.5)
        elif k=='chain':
            for y in range(-22,23,9):ring((0,y,0),6,1.4,plane='xy' if y%18 else 'yz')
        elif k=='bolt':cyl((0,17,0),9,7,'metal');l([(0,13),(4,13),(4,-23),(0,-23)],c='metal');t([(4.3*math.cos(i*.3),-23+i*.25,4.3*math.sin(i*.3)) for i in range(145)],.6)
        else:cyl((0,0,0),5,7);e((-10,1,0),(10,3,5),'metal');e((10,1,0),(10,3,5),'metal');ring((0,4,0),2.4,.6,'dark',plane='xz')
    elif k in ('erlenmeyer_flask','round_bottom_flask','beaker','graduated_cylinder','funnel','pipette','test_tube_rack','retort_stand','bunsen_burner','syringe','centrifuge','petri_dish','desiccator','distillation_apparatus'):
        if k=='erlenmeyer_flask':l([(0,-23),(14,-23),(14,-18),(4,9),(4,24),(3,24),(3,9),(12,-19),(0,-21)],c='glass');cyl((0,-18,0),11,4,'blue')
        elif k=='round_bottom_flask':e((0,-6,0),(15,15,15),'glass');cyl((0,15,0),4,25,'glass');ring((0,28,0),4,1,plane='xz')
        elif k=='beaker':l([(0,-19),(14,-19),(14,21),(13,21),(13,-17),(0,-17)],c='glass');
        elif k=='graduated_cylinder':cyl((0,-24,0),11,3,'glass');l([(0,-22),(5,-22),(5,26),(4,26),(4,-20),(0,-20)],c='glass');
        elif k=='funnel':l([(0,-25),(2,-25),(2,-4),(15,17),(14,18),(1,-3),(1,-25)],c='glass')
        elif k=='pipette':l([(0,-30),(1,-22),(1,-3),(3,0),(3,7),(1,10),(1,27),(0,27)],c='glass');e((0,28,0),(4,7,4),'red')
        elif k=='test_tube_rack':
            for y in (-18,3):b((0,y,0),(38,3,13),'wood')
            for x in (-18,18):rod((x,-18,0),(x,7,0),1,'wood')
            for x in (-12,-4,4,12):cyl((x,0,0),2.5,34,'glass');e((x,-17,0),(2.5,2.5,2.5),'glass')
        elif k=='retort_stand':b((0,-25,0),(29,3,21),'metal');rod((-10,-24,0),(-10,28,0),1.2);rod((-10,12,0),(11,12,0),1);ring((11,12,0),7,1,plane='xz')
        elif k=='bunsen_burner':cyl((0,-22,0),11,4,'metal');cyl((0,-2,0),3,36);rod((0,-15,0),(11,-15,0),2);e((0,24,0),(3,7,3),'blue')
        elif k=='syringe':cyl((0,2,0),4,29,'glass');rod((0,-14,0),(0,-30,0),.6);cyl((0,21,0),1.3,13);b((0,29,0),(12,2,4),'white');b((0,17,0),(17,2,5),'white')
        elif k=='centrifuge':cyl((0,-8,0),21,21,'white');cyl((0,3,0),19,2,'dark');
        elif k=='petri_dish':l([(0,-4),(21,-4),(21,4),(20,4),(20,-2),(0,-2)],c='glass');ring((0,5,0),22,.8,plane='xz');e((5,-1,6),(3,.4,4),'gold')
        elif k=='desiccator':l([(0,-23),(16,-23),(16,0),(20,3),(17,7),(15,20),(0,24)],c='glass');e((0,28,0),(4,3,4),'dark');cyl((0,-6,0),14,1,'white')
        else:
            e((-13,0,0),(10,10,10),'glass');rod((-13,8,0),(-13,27,0),2,'glass');rod((-10,10,0),(17,-4,0),2,'glass');e((22,-13,0),(8,8,8),'glass');rod((22,-6,0),(22,0,0),2,'glass');b((-13,-20,0),(15,3,15),'metal')
    elif k in ('anemometer','rain_gauge','barometer','sextant','surveying_theodolite'):
        if k=='anemometer':rod((0,-25,0),(0,17,0),1.5);cyl((0,-26,0),10,3,'dark');
        elif k=='rain_gauge':cyl((0,-24,0),11,3,'metal');cyl((0,0,0),7,43,'glass');l([(0,21),(13,27),(12,27),(0,23)],c='metal')
        elif k=='barometer':b((0,0,0),(20,48,5),'wood');dial((0,-10,4),8);b((0,11,4),(3,20,1),'white');rod((0,2,5),(0,16,5),.7,'red')
        elif k=='sextant':t([(0,24,0),(-22,-15,0),(0,-23,0),(22,-15,0),(0,24,0)],1.5,'gold');rod((0,24,0),(12,-19,0),1.2,'gold');rod((-18,-10,0),(17,-10,0),1.5);b((0,12,0),(7,5,5),'glass');ring((0,-2,0),6,1,'dark')
        else:tripod(-6);cyl((0,-5,0),9,5);b((0,5,0),(16,16,8),'gold');rod((-15,10,0),(15,10,0),3,'white');dial((0,0,6),5)
    elif k=='stethoscope':ring((0,-22,0),6,1.7);t([(0,-16,0),(0,3,0),(-11,10,0),(-10,25,0)],1,'dark');t([(0,3,0),(11,10,0),(10,25,0)],1,'dark');
    elif k=='crutches':
        for z in (-7,7):
            t([(-6,24,z),(-6,-6,z),(0,-12,z),(0,-28,z)],1.2);t([(6,24,z),(6,-6,z),(0,-12,z)],1.2);rod((-6,23,z),(6,23,z),2,'wood');rod((-6,6,z),(6,6,z),1.4,'wood')
    elif k=='walker':
        for x in (-14,14):t([(x,-25,9),(x,13,9),(x,21,3),(x,21,-7),(x,-25,-7)],1.3);rod((x,5,-7),(x,5,9),1)
        rod((-14,14,-7),(14,14,-7),1.2);rod((-14,-4,-7),(14,-4,-7),1.2)
    elif k=='prosthetic_leg':l([(0,27),(8,27),(7,10),(3,5),(0,5)],c='white');e((0,3,0),(4,4,4),'metal');rod((0,0,0),(0,-22,0),2);b((5,-25,0),(19,5,8),'dark')
    elif k=='first_aid_box':b((0,-2,0),(33,23,16),'white');t([(-6,10,0),(-6,18,0),(6,18,0),(6,10,0)],1.5,'metal');b((0,-2,9),(4,15,1),'red');b((0,-2,9),(15,4,1),'red')
    elif k=='toilet':
        e((0,-9,5),(13,11,17),'white');e((0,-1,7),(10,2,13),'dark');ring((0,0,7),10,2,'white',plane='xz');b((0,8,-9),(23,24,9),'white');b((0,21,-9),(25,2,11),'white');e((0,-23,2),(9,4,11),'white');b((10,14,-3),(3,2,4),'metal')
    elif k=='urinal':
        e((0,0,0),(13,24,11),'white');e((0,1,8),(9,18,5),'dark');e((0,-14,8),(11,4,7),'white');rod((0,24,0),(0,31,0),1);rod((0,30,0),(6,30,0),1)
    elif k=='bathtub':
        e((0,-5,0),(27,12,15),'white');e((0,3,0),(24,5,12),'glass')
        for x in (-18,18):
            for z in (-9,9):e((x,-17,z),(3,5,3),'metal')
        t([(-21,4,0),(-21,13,0),(-15,13,0)],1);e((-24,8,4),(2,2,2),'metal')
    elif k=='washbasin':
        e((0,0,0),(22,6,16),'white');e((0,3,2),(17,2,11),'glass');b((0,-17,-3),(9,29,10),'white');t([(0,2,-10),(0,15,-10),(0,17,-2),(0,12,1)],1.5);e((-8,6,-10),(3,2,3),'metal');e((8,6,-10),(3,2,3),'metal')
    elif k=='shower_head':
        t([(0,-27,0),(0,16,0),(8,24,0),(14,20,0)],1.8);e((15,17,0),(9,3,8),'metal')
        for x in (-5,0,5):
            for z in (-4,0,4):e((15+x,14,z),(.5,.5,.5),'dark')
    elif k=='faucet':
        cyl((0,-12,0),6,4);t([(0,-10,0),(0,14,0),(11,20,0),(20,15,0),(20,8,0)],2.4);rod((-8,-1,0),(8,-1,0),1.5);rod((0,-1,-8),(0,-1,8),1.5);e((0,-1,0),(3,3,3),'metal')
    elif k=='radiator':
        for x in range(-18,19,6):b((x,0,0),(4,33,10),'white');e((x,17,0),(2,2,5),'white')
        for y in (-13,13):rod((-22,y,0),(22,y,0),1.7,'white')
        rod((22,-13,0),(26,-13,0),1);ring((26,-9,0),3,1,'red',plane='xz')
    elif k=='boiler':
        b((0,0,0),(29,40,18),'white');dial((0,-4,10),5);b((0,10,10),(16,5,1),'dark');cyl((0,25,0),4,12)
        for x in (-9,0,9):t([(x,-20,0),(x,-27,0),(x+4,-30,0)],1.3,'gold')
    elif k=='air_conditioner':
        b((0,0,0),(48,18,15),'white');b((0,-5,8),(40,4,1),'dark')
        for x in range(-18,19,4):b((x,-5,9),(1,4,1),'metal')
        e((19,5,8),(1,1,.5),'body')
    elif k=='ceiling_fan':
        cyl((0,24,0),6,3,'white');rod((0,23,0),(0,6,0),1.5);e((0,4,0),(8,4,8),'metal')
        for i in range(4):a=i*math.tau/4;add(box((25,2,8),.4,3),(17*math.cos(a),3,17*math.sin(a)),c='wood');rod((0,4,0),(17*math.cos(a),3,17*math.sin(a)),1)
        e((0,-2,0),(6,4,6),'white')
    elif k=='dishwasher':
        b((0,0,0),(31,38,27),'white');b((0,-2,14),(28,30,1),'metal');b((0,10,15),(20,2,2),'dark');b((0,16,14),(23,3,1),'dark');e((11,16,15),(1,1,.5),'red')
    elif k=='rice_cooker':
        e((0,-3,0),(17,14,14),'white');e((0,10,0),(17,4,14),'metal');t([(-6,13,0),(-6,18,0),(6,18,0),(6,13,0)],1.5,'dark');b((0,-5,14),(12,9,2),'dark');e((0,-5,16),(2,2,1),'red');b((-17,0,0),(5,4,9),'dark');b((17,0,0),(5,4,9),'dark')
    elif k in ('waffle_iron','sandwich_press'):
        b((0,-5,0),(29,7,27),'dark');b((0,1,-9),(29,4,7),'metal');b((0,10,-6),(29,4,27),'metal');t([(-7,12,5),(-7,18,5),(7,18,5),(7,12,5)],1.4,'dark')
        if k=='waffle_iron':
            for x in range(-11,12,5):
                for z in range(-10,11,5):b((x,-1,z),(3,1,3),'gold')
        else:rod((-12,0,-11),(12,0,11),.7,'gold');rod((-12,0,11),(12,0,-11),.7,'gold')
    elif k=='citrus_press':
        b((0,-24,0),(27,3,24),'metal');rod((-10,-22,0),(-10,27,0),2);l([(0,-1),(12,5),(11,6),(0,1)],c='metal');cyl((0,7,0),7,3);rod((-10,25,0),(17,25,0),2,'dark');rod((0,23,0),(0,10,0),2);l([(0,10),(8,10),(0,17)],c='metal')
    elif k=='food_scale':b((0,-14,0),(27,10,22),'white');rod((0,-9,0),(0,0,0),2);cyl((0,2,0),15,3);dial((0,-13,12),7)
    elif k=='pressure_cooker':
        l([(0,-15),(11,-15),(14,-10),(14,10),(0,10)],c='metal');l([(0,10),(15,10),(11,15),(0,16)],c='metal');cyl((0,19,0),2,6,'dark')
        for x in (-20,20):b((x,6,0),(13,4,6),'dark')
        rod((-13,15,0),(13,15,0),1.5,'dark')
    elif k=='rotary_eggbeater':
        b((0,23,0),(5,10,5),'dark');rod((0,18,0),(0,3,0),1.2);ring((0,5,0),8,1.5);rod((8,5,0),(14,5,0),1);e((14,5,0),(2,3,2),'wood')
        for x in (-5,5):
            rod((x,0,0),(x,-12,0),.8)
            for z in (-3,3):t([(x,-8,z),(x-3,-18,z),(x,-24,z),(x+3,-18,z),(x,-8,z)],.55)
    elif k=='pizza_cutter':ring((0,10,0),11,2);e((0,10,0),(9,9,.6),'metal');rod((0,10,2),(0,-10,2),1.2);b((0,-18,2),(5,18,5),'wood')
    elif k=='butter_churn':l([(0,-23),(13,-23),(10,14),(0,14)],c='wood',sides=16);ring((0,-15,0),12,1,plane='xz');ring((0,7,0),11,1,plane='xz');rod((0,14,0),(0,31,0),1.4,'wood');b((0,31,0),(12,3,4),'wood')
    elif k=='cheese_press':
        b((0,-24,0),(33,3,23),'wood')
        for x in (-13,13):rod((x,-22,0),(x,24,0),2,'wood')
        b((0,23,0),(32,4,9),'wood');cyl((0,-9,0),11,20,'wood');rod((0,25,0),(0,2,0),1.5);b((0,0,0),(23,3,19),'wood');rod((-10,29,0),(10,29,0),1,'wood')
    elif k=='bundt_pan':l([(0,-6),(18,-6),(20,8),(18,8),(15,-3),(5,-3),(4,12),(3,12),(3,-6),(0,-6)],c='metal',sides=20)
    elif k in ('muffin_pan','ice_cube_tray'):
        cols,rows=(3,2) if k=='muffin_pan' else (4,3);b((0,-3,0),(cols*10+5,2,rows*10+5),'metal' if k=='muffin_pan' else 'blue')
        for i in range(cols):
            for j in range(rows):
                x,z=(i-(cols-1)/2)*10,(j-(rows-1)/2)*10
                if k=='muffin_pan':l([(0,-3),(3,-3),(4.5,4),(3.7,4),(2,-1),(0,-1)],(x,0,z),'metal')
                else:b((x,0,z),(9,6,9),'blue');b((x,3.2,z),(6,1,6),'glass')
    elif k=='egg_cup':l([(0,-18),(10,-18),(3,-15),(3,-6),(6,-3),(11,11),(10,12),(5,-2),(0,-3)],c='white')
    elif k=='chopsticks':
        rod((-4,-27,0),(-7,27,0),1,'wood');rod((4,-27,0),(7,27,0),1,'wood')
    elif k in ('spoon','fork'):
        rod((0,-27,0),(0,5,0),1.3,'metal')
        if k=='spoon':e((0,13,0),(7,11,2),'metal');e((0,14,1.7),(5,8,.5),'dark')
        else:
            b((0,9,0),(12,9,2),'metal')
            for x in (-5,-1.7,1.7,5):rod((x,12,0),(x,25,0),.65)
    elif k=='butter_dish':b((0,-7,0),(35,3,22),'white');b((0,0,0),(28,12,17),'white');e((0,8,0),(4,2,3),'gold')
    elif k=='toast_rack':
        b((0,-12,0),(34,2,17),'metal')
        for x in (-14,-7,0,7,14):t([(x,-11,-7),(x,8,-7),(x,15,0),(x,8,7),(x,-11,7)],.8)
        ring((0,20,0),5,1)
    elif k=='napkin_holder':
        b((0,-13,0),(27,3,15),'metal')
        for z in (-6,6):t([(-12,-12,z),(-12,5,z),(0,15,z),(12,5,z),(12,-12,z)],1)
        b((0,-1,0),(21,22,9),'white')
    elif k=='dish_rack':
        b((0,-10,0),(37,2,25),'metal')
        for x in range(-15,16,5):t([(x,-9,-11),(x,6,-11),(x,11,0),(x,6,11),(x,-9,11)],.7)
        b((22,-4,0),(8,13,9),'white')
    elif k=='trash_can':l([(0,-22),(12,-22),(15,17),(0,17)],c='metal');l([(0,18),(16,18),(12,21),(0,21)],c='metal');t([(-5,21,0),(-5,26,0),(5,26,0),(5,21,0)],1);rod((15,10,0),(19,10,0),1)
    elif k=='dustpan':prism([(-17,-15),(17,-15),(13,6),(-13,6)],3,'red');t([(-14,-15,0),(-14,6,0),(14,6,0),(14,-15,0)],1.5,'red');b((0,17,0),(5,22,5),'dark')
    elif k in ('broom','mop','toilet_brush'):
        rod((0,-3,0),(0,29,0),1.3,'wood')
        if k=='broom':prism([(-4,-2),(4,-2),(15,-25),(-15,-25)],6,'gold');
        elif k=='mop':
            b((0,-3,0),(22,4,7),'metal')
            for i in range(11):x=-12+i*2.4;t([(x*.7,-5,0),(x,-17,2),(x*.8,-25,0)],1,'white')
        else:
            e((0,-15,0),(7,10,7),'white')
            for a in np.linspace(0,math.tau,12,endpoint=False):rod((0,-13,0),(9*math.cos(a),-16,9*math.sin(a)),.6,'white')
    elif k=='carpet_beater':
        rod((0,-30,0),(0,-3,0),1.2,'wood')
        for x in (-6,0,6):t([(0,-3,0),(x-8,6,0),(x-7,22,0),(x+7,22,0),(x+8,6,0),(0,-3,0)],.8,'wood')
    elif k=='washboard':
        for x in (-14,14):b((x,0,0),(4,42,5),'wood')
        for y in (-20,20):b((0,y,0),(30,4,5),'wood')
        b((0,0,0),(24,33,2),'metal')
        for y in range(-15,16,3):rod((-11,y,2),(11,y,2),.7)
    elif k=='plunger':l([(0,-23),(12,-23),(11,-17),(6,-11),(0,-11)],c='red');rod((0,-11,0),(0,29,0),1.5,'wood')
    elif k=='toilet_paper_holder':
        for x in (-12,12):t([(x,0,-6),(x,0,6)],1.2)
        rod((-12,0,6),(12,0,6),1.2);e((0,0,6),(10,9,9),'white');b((0,-12,14),(18,17,1),'white')
    elif k=='towel_rack':
        for x in (-21,21):rod((x,0,-5),(x,0,5),1.3);e((x,0,-6),(3,3,1),'metal')
        rod((-21,0,5),(21,0,5),1.3);b((0,-13,6),(27,27,2),'white')
    elif k=='soap_dispenser':b((0,-8,0),(17,27,13),'glass');cyl((0,10,0),4,9,'metal');rod((0,16,0),(0,22,0),1.5);rod((0,22,0),(13,22,0),1.5)
    elif k=='toothbrush':b((0,-12,0),(4,30,3),'body');b((0,12,0),(6,15,3),'white');
    elif k=='razor':b((0,-11,0),(4,30,4),'dark');b((0,9,0),(17,8,5),'metal');b((0,10,3),(15,1,1),'dark');b((0,7,3),(15,1,1),'dark')
    elif k=='comb':b((0,11,0),(43,6,3),'wood');
    elif k=='hairbrush':b((0,-18,0),(5,20,4),'wood');e((0,6,0),(9,17,4),'wood');
    elif k=='hand_mirror':e((0,9,0),(13,17,2),'gold');e((0,9,2),(11,15,.5),'metal');b((0,-19,0),(5,23,4),'gold')
    elif k=='coat_stand':
        cyl((0,-27,0),13,3,'wood');rod((0,-26,0),(0,29,0),1.8,'wood')
        for i in range(6):a=i*math.tau/6;t([(0,17,0),(12*math.cos(a),22,12*math.sin(a)),(13*math.cos(a),28,13*math.sin(a))],1,'wood')
    elif k=='coat_hanger':t([(0,10,0),(-23,-5,0),(23,-5,0),(0,10,0),(0,17,0),(6,22,0),(10,17,0)],1.2,'wood')
    elif k=='shoehorn':rod((0,-26,0),(0,8,0),1.5,'metal');e((0,16,0),(6,12,1.5),'metal');ring((0,-27,0),3,.7)
    elif k=='boot_jack':prism([(-10,-24),(10,-24),(14,17),(5,17),(0,9),(-5,17),(-14,17)],5,'wood');b((0,1,-5),(20,5,8),'wood')
    elif k=='shoe_last':e((4,-5,0),(21,9,8),'wood');e((-10,6,0),(9,17,8),'wood');ring((-10,22,0),3,1,plane='xz')
    elif k in ('mannequin','dress_form'):
        e((0,6,0),(9,16,6),'white');e((0,-6,0),(10,7,7),'white')
        if k=='mannequin':
            e((0,27,0),(6,8,6),'white');rod((0,20,0),(0,23,0),2,'white')
            for x in (-7,7):rod((x,-10,0),(x,-31,0),2.5,'white');e((x,-32,2),(3,2,5),'white');rod((x,15,0),(x*2,-4,0),2,'white')
        else:rod((0,-12,0),(0,-29,0),1.5);cyl((0,-30,0),12,3,'dark');cyl((0,24,0),3,5,'white')
    elif k=='ironing_board':
        e((0,5,0),(28,2.5,10),'body')
        for z in (-6,6):rod((-17,-23,z),(17,3,z),1);rod((17,-23,z),(-17,3,z),1)
        rod((-19,-24,-9),(-19,-24,9),1);rod((19,-24,-9),(19,-24,9),1)
    elif k in ('crib','bunk_bed','bed'):
        levels=(-12,15) if k=='bunk_bed' else (-7,)
        for y in levels:b((0,y,0),(45,5,25),'white');b((0,y-4,0),(48,3,28),'wood');b((-13,y+4,0),(13,3,21),'white')
        for x in (-24,24):
            for z in (-14,14):rod((x,-25,z),(x,25 if k!='bed' else 8,z),1.5,'wood')
            b((x,10 if k=='bed' else 25,0),(3,4,29),'wood')
        if k=='crib':
            for x in range(-20,21,5):rod((x,-9,-14),(x,23,-14),.7,'wood');rod((x,-9,14),(x,23,14),.7,'wood')
        elif k=='bunk_bed':
            for y in range(-22,22,7):rod((15,y,15),(24,y,15),.8,'wood')
    elif k=='hammock':
        for x in (-28,28):rod((x,-22,0),(x,19,0),1.5,'wood')
        for z in np.linspace(-9,9,9):t([(-28,17,0),(-18,-1,z),(0,-8,z),(18,-1,z),(28,17,0)],.6,'white')
        rod((-30,-23,-8),(-30,-23,8),2,'wood');rod((30,-23,-8),(30,-23,8),2,'wood')
    elif k=='sofa':b((0,-10,0),(43,13,22),'body');b((0,3,-9),(43,23,7),'body');
    elif k in ('table','desk','drafting_table'):
        if k=='drafting_table':b((0,7,0),(43,3,29),'wood',.15);rod((-17,-23,-10),(-17,5,-10),1.5);rod((17,-23,-10),(17,5,-10),1.5);rod((-17,-23,10),(-17,0,10),1.5);rod((17,-23,10),(17,0,10),1.5)
        else:b((0,6,0),(47,4,29),'wood');legs(4,-24,20,11)
        if k=='desk':
            b((13,-4,0),(16,15,23),'wood')
            for y in (-7,0):b((13,y,13),(5,1,2),'metal')
    elif k in ('wardrobe','bookshelf','filing_cabinet','dresser'):
        width,height,depth=(33,53,20) if k in ('wardrobe','bookshelf') else (30,39,22)
        b((0,0,-depth/2),(width,height,2),'wood' if k!='filing_cabinet' else 'metal')
        for x in (-width/2,width/2):b((x,0,0),(2,height,depth),'wood' if k!='filing_cabinet' else 'metal')
        for y in (-height/2,height/2):b((0,y,0),(width,2,depth),'wood' if k!='filing_cabinet' else 'metal')
        if k=='bookshelf':
            for y in (-12,3,18):
                b((0,y,0),(width,2,depth),'wood')
                for x in (-11,-6,0,5,11):b((x,y+6,0),(3,11,12),'red' if x%2 else 'blue')
        elif k=='wardrobe':
            for x in (-8,8):b((x,0,11),(15,50,2),'wood');b((x/4,0,13),(1,9,1),'metal')
        else:
            for y in (-13,0,13):b((0,y,12),(27,11,2),'wood' if k=='dresser' else 'metal');b((0,y,14),(7,1.5,2),'dark')
    elif k=='lectern':b((0,-25,0),(28,3,20),'wood');b((0,-7,0),(15,34,11),'wood');b((0,13,0),(36,4,28),'wood',-.2);b((0,15,13),(34,3,3),'wood')
    elif k=='easel':
        for x in (-14,14):rod((x,-28,0),(x*.2,28,0),1.5,'wood')
        rod((0,23,0),(0,-28,-19),1.5,'wood');b((0,-8,2),(35,3,5),'wood');b((0,6,1),(27,31,2),'white');b((0,24,2),(9,3,4),'wood')
    elif k=='safe':b((0,0,0),(35,39,28),'dark');b((0,0,15),(29,33,3),'metal');dial((-5,5,18),6);rod((8,-7,18),(8,5,18),1.5);rod((3,-2,18),(13,-2,18),1.5)
    elif k=='cash_register':b((0,-12,0),(33,10,27),'dark');b((0,-1,-5),(30,16,16),'metal');b((0,15,-7),(25,12,4),'dark');b((0,15,-4),(21,8,1),'glass');
    elif k=='banknote_counter':b((0,-7,0),(31,18,23),'white');b((0,4,-7),(23,5,9),'dark');b((0,5,-10),(20,1,17),'white');b((0,-8,12),(24,7,3),'dark');b((0,3,8),(12,5,1),'glass')
    elif k in ('vending_machine','atm'):
        b((0,0,0),(32,55,23),'body')
        if k=='vending_machine':
            b((-3,5,13),(21,34,1),'glass')
            for y in (-7,4,15):
                b((-3,y-4,14),(20,1,1),'metal')
                for x in (-9,-3,3):cyl((x,y,14),2,6,'red' if x==-9 else 'gold')
            b((11,8,13),(3,13,1),'dark');b((0,-20,13),(22,6,1),'dark')
        else:b((0,10,13),(22,15,1),'glass');b((0,-2,15),(24,5,9),'metal');b((0,-14,13),(17,3,1),'dark');b((9,0,14),(3,3,1),'gold')
    elif k in ('ticket_gate','turnstile'):
        if k=='ticket_gate':
            for z in (-12,12):b((0,-6,z),(33,30,9),'metal');b((11,10,z),(8,2,6),'glass')
            b((0,-1,0),(3,20,19),'blue')
        else:
            cyl((0,-10,0),7,34);e((0,7,0),(5,5,5),'metal')
            for i in range(3):a=i*math.tau/3;rod((0,7,0),(23*math.cos(a),7+23*math.sin(a),0),1.5)
    elif k=='parking_meter':cyl((0,-26,0),8,3);rod((0,-25,0),(0,4,0),1.5);b((0,14,0),(16,22,9),'metal');dial((0,17,5),6);b((0,5,5),(9,2,1),'dark')
    elif k=='bollard':cyl((0,-25,0),8,3,'metal');cyl((0,0,0),4,48,'dark');cyl((0,15,0),4.2,5,'white');e((0,24,0),(4,2,4),'dark')
    elif k=='road_sign':rod((0,-29,0),(0,22,0),1.4);prism([(-14,9),(14,9),(14,26),(-14,26)],2,'blue');rod((-8,17,2),(8,17,2),1,'white');prism([(4,12),(11,17),(4,22)],1,'white')
    elif k=='speed_bump':e((0,-4,0),(29,5,12),'gold');
    elif k=='manhole_cover':cyl((0,0,0),22,3,'metal');ring((0,2,0),19,1,'dark',plane='xz');
    elif k=='drain_grate':
        for x in (-21,21):b((x,0,0),(3,4,31),'metal')
        for z in (-14,14):b((0,0,z),(44,4,3),'metal')
        for x in range(-16,17,5):b((x,0,0),(2,4,27),'metal')
    elif k=='greenhouse':
        b((0,-21,0),(43,3,31),'white');b((0,-3,0),(40,32,28),'glass');prism([(-20,13),(0,30),(20,13)],28,'glass')
        for x in (-20,-10,0,10,20):rod((x,-20,15),(x,13,15),.7,'white');rod((x,13,15),(0,30,15),.7,'white')
        b((0,-6,16),(10,26,1),'dark')
    elif k=='gazebo':
        cyl((0,-23,0),25,3,'wood');l([(0,14),(29,14),(0,32)],c='red',sides=6)
        for i in range(6):a=i*math.tau/6;rod((22*math.cos(a),-21,22*math.sin(a)),(22*math.cos(a),15,22*math.sin(a)),1.2,'wood')
    elif k in ('barn','watermill'):
        b((0,-5,0),(40,32,32),'red' if k=='barn' else 'white');prism([(-23,11),(0,29),(23,11)],37,'dark');b((0,-11,17),(17,24,2),'wood');rod((-8,-22,19),(8,1,19),.8,'white');rod((8,-22,19),(-8,1,19),.8,'white')
        if k=='watermill':
            ring((25,-8,0),17,2,'wood',plane='yz')
            for i in range(12):a=i*math.tau/12;rod((25,-8,0),(25,-8+17*math.cos(a),17*math.sin(a)),1,'wood');b((25,-8+17*math.cos(a),17*math.sin(a)),(11,3,3),'wood')
    elif k=='quonset_hut':
        b((0,-19,0),(45,2,39),'white');e((0,-17,0),(23,24,20),'metal');b((0,-20,0),(48,6,41),'dark');b((0,-6,21),(24,20,1),'dark')
        for x in (-8,0,8):rod((x,-16,22),(x,3,22),.6)
    elif k in ('truss_bridge','cantilever_bridge','aqueduct'):
        b((0,-8,0),(67,3,15),'metal' if k!='aqueduct' else 'white')
        if k=='aqueduct':
            for x in (-26,-13,0,13,26):b((x,-22,0),(5,27,12),'white')
            for x in (-19.5,-6.5,6.5,19.5):t([(x-4,-17,0),(x-4,-12,0),(x,-8,0),(x+4,-12,0),(x+4,-17,0)],2,'white')
            b((0,-4,-7),(67,5,2),'white');b((0,-4,7),(67,5,2),'white')
        else:
            for z in (-8,8):
                rod((-33,13,z),(33,13,z),1)
                for x in range(-30,31,10):rod((x,-7,z),(x,13,z),.8);rod((x,-7,z),(min(x+10,33),13,z),.8)
                if k=='cantilever_bridge':
                    for x in (-20,20):rod((x,-23,z),(x,28,z),1.5);rod((x,28,z),(0,-7,z),1.3);rod((x,28,z),(33 if x>0 else -33,-7,z),1.3)
    elif k=='dam':
        prism([(-29,-25),(29,-25),(21,23),(-21,23)],18,'white');b((0,25,0),(45,4,24),'white')
        for x in (-12,0,12):b((x,10,10),(6,23,2),'dark');b((x,24,0),(9,8,12),'metal')
        b((0,-22,14),(45,3,16),'glass')
    elif k=='lock_gate':
        for z in (-15,15):b((0,-7,z),(50,30,5),'white')
        for x in (-14,14):b((x,-6,0),(3,28,27),'wood');rod((x,11,-17),(x,11,17),1)
        b((0,-22,0),(50,2,25),'glass')
    elif k=='weir':
        b((0,-14,0),(54,14,16),'white');b((0,-5,-8),(54,5,5),'glass');b((0,-10,5),(52,2,24),'glass');
    elif k=='harbor_breakwater':
        b((0,-13,0),(59,13,17),'white')
        for x in (-24,-12,0,12,24):
            for z in (-13,13):rod((x,-9,z),(x+5,-19,z+5),3,'white');rod((x-4,-19,z),(x+4,-10,z),3,'white');rod((x,-17,z-5),(x,-13,z+5),3,'white')
        cyl((24,2,0),2,17,'red');e((24,13,0),(3,3,3),'white')
    else:raise KeyError('Unimplemented real object: '+k)

    # Deliberate small repeated components belong to ONE object, never new subjects.
    if k=='whisk':
        for a in np.linspace(0,math.pi,6,endpoint=False):
            t([(5*math.cos(a)*math.sin(u),-8+30*math.sin(u/2),5*math.sin(a)*math.sin(u)) for u in np.linspace(0,math.tau,28)],.55)
    elif k=='slotted_spatula':
        for x in (-4,0,4):b((x,12,1.2),(1,11,.4),'dark')
    elif k=='grater':
        for y in range(-13,13,5):
            for x in (-5,0,5):e((x,y,5.5),(1.5,1,.5),'dark')
    elif k=='toaster':
        for z in (-4,4):b((0,11,z),(23,1,3),'dark');b((0,14,z),(20,7,2),'wood')
        b((15,2,0),(2,4,3),'dark')
    elif k=='desk_fan':
        for i in range(3):a=i*math.tau/3;add(sphere_mesh(1,18,10),(7*math.cos(a),7+7*math.sin(a),0),(9,3,1),a,c='body')
        for i in range(12):a=i*math.tau/12;rod((0,7,2),(15*math.cos(a),7+15*math.sin(a),2),.4)
    elif k=='balance_scale':
        for x in (-18,18):
            for z in (-5,5):rod((x,15,0),(x,0,z),.4,'gold')
            l([(0,-2),(8,0),(7,1),(0,0)],(x,0,0),'gold')
    elif k in ('typewriter','keyboard'):
        for row in range(4):
            for col in range(10):b((-16+col*3.5,0 if k=='typewriter' else 3,-8+row*4),(2.5,1.3,2.8),'white')
        b((0,1 if k=='typewriter' else 3,8),(18,1.3,3),'white')
    elif k=='projector':
        for x in (-9,9):ring((x,13,0),9,2);e((x,13,0),(2,2,2),'metal')
    elif k=='game_controller':
        for x,y,c in ((10,7,'red'),(14,3,'blue'),(10,-1,'gold')):e((x,y,7),(1.6,1.6,1),c)
        for x in (-5,5):e((x,-1,7),(3,3,2),'metal')
    elif k=='hole_punch':
        for x in (-9,9):cyl((x,-4,0),2,11);b((x,-11,0),(5,2,7),'metal')
    elif k=='baseball_glove':
        for x,y,a in ((-12,5,-.6),(-6,12,-.2),(1,15,0),(8,12,.3),(14,4,.7)):add(sphere_mesh(1,18,12),(x,y,0),(4,10,4),a,c='wood')
        t([(-8,5,5),(-2,10,6),(5,10,6),(11,5,5)],.7,'gold')
    elif k=='bowling_ball':
        for x,y,z in ((-4,8,14),(4,8,14),(0,1,17)):e((x,y,z),(2,2,.7),'dark')
    elif k=='basketball_hoop':
        for i in range(10):a=i*math.tau/10;rod((8*math.cos(a),10,11+8*math.sin(a)),(5*math.cos(a),-2,11+5*math.sin(a)),.35,'white')
    elif k=='lifebuoy':
        for a in (0,math.pi/2,math.pi,math.pi*1.5):add(sphere_mesh(1,16,10),(16*math.cos(a),16*math.sin(a),0),(5,5,5.2),c='red')
    elif k=='ship_wheel':
        for i in range(8):a=i*math.tau/8;rod((0,0,0),(23*math.cos(a),23*math.sin(a),0),1.2,'wood')
        e((0,0,0),(4,4,3),'gold')
    elif k=='helicopter':
        for x in (-10,10):t([(x,-7,-7),(x,-14,-7),(x,-14,14),(x,-11,18)],1)
    elif k=='rocket':
        for a in (0,math.pi/2,math.pi,math.pi*1.5):
            x,z=12*math.cos(a),12*math.sin(a);b((x,-19,z),(3 if abs(x)<1 else 12,15,12 if abs(z)>1 else 3),'red')
        ring((0,5,0),8,.7,'red',plane='xz');cyl((0,-28,0),5,6,'dark')
    elif k=='parachute':
        for i in range(8):a=i*math.tau/8;rod((23*math.cos(a),10,23*math.sin(a)),(3*math.cos(a),-21,3*math.sin(a)),.35,'white')
    elif k in ('wind_turbine','windmill'):
        y,z=(22,1) if k=='wind_turbine' else (12,11)
        for i in range(3 if k=='wind_turbine' else 4):
            a=i*math.tau/(3 if k=='wind_turbine' else 4);add(box((25,3 if k=='wind_turbine' else 8,1.5),.2,2),(13*math.cos(a),y+13*math.sin(a),z),a=a,c='white' if k=='wind_turbine' else 'wood')
    elif k=='water_wheel':
        for i in range(12):a=i*math.tau/12;rod((0,0,0),(20*math.cos(a),20*math.sin(a),0),1,'wood');b((20*math.cos(a),20*math.sin(a),0),(7,3,13),'wood',a)
    elif k=='radio_telescope':
        for i in range(3):a=i*math.tau/3;rod((20*math.cos(a),18,20*math.sin(a)),(0,30,0),.7)
        e((0,30,0),(2,2,2),'dark')
    elif k=='tesla_coil':
        t([(5.4*math.cos(i*.35),-22+i*.15,5.4*math.sin(i*.35)) for i in range(250)],.45,'gold');ring((0,20,0),12,4,'metal',plane='xz')
    elif k=='orrery':
        for i,r in enumerate((12,18,25)):ring((0,8-i*4,0),r,.4,'gold',plane='xz');e((r,8-i*4,0),(2+i,2+i,2+i),'body' if i%2 else 'blue');rod((0,8-i*4,0),(r,8-i*4,0),.6,'gold')
    elif k=='newtons_cradle':
        for z in (-8,8):t([(-17,-20,z),(-17,20,z),(17,20,z),(17,-20,z)],1)
        for x in (-12,-6,0,6,12):
            e((x,-4,0),(3,3,3),'metal')
            for z in (-8,8):rod((x,20,z),(x,-4,0),.3,'white')
    elif k=='electromagnet':
        for x in (-10,10):cyl((x,2,0),3,29);t([(x+4*math.cos(i*.4),-10+i*.3,4*math.sin(i*.4)) for i in range(85)],.6,'gold')
        b((0,17,0),(28,4,9),'metal')
    elif k=='transformer':
        for x in (-7,7):
            for y in range(-8,10,3):ring((x,y,0),6,1.1,'gold',plane='xz')
        for x in (-10,10):rod((x,13,0),(x,20,0),1.5)
    elif k=='oscilloscope':
        for x in (8,16):
            for y in (-7,1,9):dial((x,y,13),2)
    elif k=='ball_bearing':
        for i in range(10):a=i*math.tau/10;e((15*math.cos(a),15*math.sin(a),0),(2.8,2.8,2.8),'metal')
    elif k in ('beaker','graduated_cylinder'):
        for y in range(-13,20,5):b((3,y,14 if k=='beaker' else 5),(5 if k=='beaker' else 3,.5,.5),'white')
    elif k=='centrifuge':
        for i in range(6):a=i*math.tau/6;e((12*math.cos(a),5,12*math.sin(a)),(3,2,3),'glass')
        e((0,5,0),(4,2,4),'metal')
    elif k=='anemometer':
        for i in range(3):a=i*math.tau/3;x,z=17*math.cos(a),17*math.sin(a);rod((0,17,0),(x,17,z),.8);e((x,17,z),(5,3,5),'metal')
    elif k=='stethoscope':
        for x in (-10,10):e((x,25,0),(2,3,2),'metal')
    if k=='broom':
        for x in range(-13,14,2):rod((x*.25,-4,3.1),(x,-24,3.1),.3,'wood')
    elif k in ('toothbrush','hairbrush'):
        for x in (-3,0,3):
            for y in range(7,20,3):rod((x,y,2),(x,y,7),.45,'white')
    elif k=='comb':
        for x in range(-19,20,2):rod((x,8,0),(x,-10,0),.5,'wood')
    elif k=='sofa':
        for x in (-21,21):b((x,-2,0),(7,20,25),'body');rod((x,-17,-7),(x,-23,-7),1.5,'wood');rod((x,-17,7),(x,-23,7),1.5,'wood')
        for x in (-11,11):b((x,-1,3),(19,5,18),'white')
    elif k=='cash_register':
        for x in (-10,-5,0,5,10):
            for z in (2,7,12):b((x,5,z),(3,2,3),'white')
        b((0,-11,15),(13,2,2),'metal')
    elif k=='speed_bump':
        for x in (-20,-10,0,10,20):b((x,0,0),(4,1,19),'dark')
    elif k=='manhole_cover':
        for x in (-12,-6,0,6,12):rod((x,2,-14),(x,2,14),.55,'dark');rod((-14,2,x),(14,2,x),.55,'dark')
    return parts
