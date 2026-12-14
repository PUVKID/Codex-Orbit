"""Second natural-history collection: explicit anatomy, no palette permutations.

Each row records a recognizable real organism or mineral and a structural recipe.
All sculptures retain full volume during rotation; display normalization is shared.
"""
import math
import numpy as np
from calendar_catalog import ObjectSpec
from calendar_renderer import sphere_mesh, box, lathe, _transformed
from fruit_surface import surface_tube
from decade_nature46 import _Sculpt, _mammal, _bird, _fish, _bug, _reptile

# key, Korean name, body half-length, leg length, neck, ears, diagnostic structure
MAMMALS=[
 ('red_panda','레서판다',16,7,2,3,'masked_tail'),
 ('capybara','카피바라',24,7,1,2,'capybara'),
 ('wombat','웜뱃',20,5,1,2,'wombat'),
 ('tasmanian_devil','태즈메이니아데빌',18,7,1,3,'devil'),
 ('numbat','주머니개미핥기',17,6,1,3,'numbat'),
 ('echidna','가시두더지',16,3,1,1,'echidna'),
 ('quokka','쿼카',13,8,2,4,'quokka'),
 ('jerboa','뛰는쥐',9,15,1,5,'jerboa'),
 ('springhare','뜀토끼',15,16,2,6,'springhare'),
 ('mole','두더지',18,3,1,1,'mole'),
 ('star_nosed_mole','별코두더지',16,3,1,1,'star_nose'),
 ('shrew','땃쥐',13,3,1,1,'shrew'),
 ('desman','데스만',17,3,1,1,'desman'),
 ('microbat','관박쥐',11,4,1,6,'bat'),
 ('flying_fox','큰박쥐',16,5,2,3,'fruit_bat'),
 ('colugo','날원숭이',19,5,1,2,'colugo'),
 ('flying_squirrel','하늘다람쥐',14,5,1,3,'glider'),
 ('dormouse','겨울잠쥐',12,4,1,3,'dormouse'),
 ('chinchilla','친칠라',15,7,1,6,'chinchilla'),
 ('guinea_pig','기니피그',17,3,1,2,'cavy'),
 ('agouti','아구티',20,11,1,2,'agouti'),
 ('paca','파카',22,6,1,2,'paca'),
 ('marmot','알프스마멋',19,6,2,2,'marmot'),
 ('prairie_dog','프레리도그',14,7,3,1,'prairie'),
 ('mountain_beaver','산비버',18,3,1,1,'mountain_beaver'),
 ('hamster','골든햄스터',13,3,1,2,'cheek'),
 ('gerbil','몽골저빌',13,7,1,3,'gerbil'),
 ('muskrat','사향쥐',18,5,1,2,'muskrat'),
 ('nutria','뉴트리아',23,5,2,2,'nutria'),
 ('coati','코아티',18,8,3,3,'coati'),
 ('caracal','카라칼',23,13,3,6,'ear_tuft'),
 ('saiga','사이가산양',23,16,5,3,'saiga'),
]

# wing span, neck, bill, legs; landmark controls are sculpted below.
BIRDS=[
 ('shoebill','넓적부리황새',23,14,14,17,'shoe'),
 ('marabou','아프리카대머리황새',26,14,12,20,'throat_sac'),
 ('frigatebird','군함조',35,4,8,3,'gular'),
 ('blue_footed_booby','푸른발부비새',25,5,8,5,'webbed'),
 ('gannet','가넷',29,6,10,5,'dagger'),
 ('cormorant','가마우지',25,10,7,5,'cormorant'),
 ('anhinga','뱀목가마우지',26,21,9,4,'anhinga'),
 ('great_crested_grebe','뿔논병아리',16,9,6,3,'ruff'),
 ('loon','아비',20,7,8,3,'loon'),
 ('avocet','뒷부리장다리물떼새',17,6,13,20,'upbill'),
 ('curlew','마도요',18,6,18,14,'downbill'),
 ('oystercatcher','검은머리물떼새',17,3,10,8,'chisel'),
 ('jacana','물꿩',16,4,4,12,'longtoes'),
 ('lapwing','댕기물떼새',19,3,3,9,'plume'),
 ('ringed_plover','흰죽지꼬마물떼새',12,2,3,5,'collar'),
 ('sandpiper','깝작도요',14,3,6,7,'sandpiper'),
 ('snipe','꺅도요',14,2,14,6,'snipe'),
 ('rail_bird','뜸부기',14,4,6,9,'rail'),
 ('coot','물닭',15,3,4,5,'shield'),
 ('moorhen','쇠물닭',15,4,4,7,'moorhen'),
 ('bustard','느시',25,8,4,18,'bustard'),
 ('kori_bustard','코리느시',29,10,5,21,'whiskers'),
 ('lyrebird','금조',16,6,3,8,'lyre'),
 ('paradise_bird','극락조',18,3,4,5,'streamers'),
 ('quetzal','케찰',15,3,3,4,'quetzal'),
 ('trogon','비단날개새',14,2,2,3,'trogon'),
 ('bee_eater','벌잡이새',17,2,8,3,'bee_eater'),
 ('roller_bird','파랑새',20,3,5,4,'roller'),
 ('nightjar','쏙독새',20,1,2,2,'gape'),
 ('swift','칼새',25,1,1,1,'scythe'),
 ('barn_owl','가면올빼미',22,1,2,5,'heart_face'),
 ('snowy_owl','흰올빼미',24,1,2,4,'round_face'),
]

FISH=[
 ('whale_shark','고래상어',40,11,8,14,'whale_shark'),
 ('basking_shark','돌묵상어',39,10,7,13,'gill_slits'),
 ('thresher_shark','환도상어',29,7,5,31,'thresher'),
 ('goblin_shark','마귀상어',30,7,14,12,'goblin'),
 ('frilled_shark','주름상어',43,4,4,5,'frilled'),
 ('zebra_shark','제브라상어',32,7,4,23,'ridged_shark'),
 ('guitar_fish','가래상어',27,4,8,12,'guitar'),
 ('electric_ray','전기가오리',22,4,3,7,'electric_ray'),
 ('skate','홍어',22,3,4,10,'skate'),
 ('chimaera','은상어',26,8,5,19,'chimaera'),
 ('gar','가아',37,5,18,9,'gar'),
 ('arapaima','피라루쿠',39,10,5,8,'arapaima'),
 ('arowana','아로와나',32,8,6,9,'arowana'),
 ('bichir','폴립테루스',37,5,4,8,'bichir'),
 ('lungfish','폐어',37,6,5,7,'lungfish'),
 ('mudskipper','말뚝망둥어',24,6,4,8,'mudskipper'),
 ('archerfish','물총고기',23,12,5,8,'archer'),
 ('hatchetfish','손도끼고기',14,17,3,7,'hatchet'),
 ('elephantnose_fish','코끼리고기',24,11,12,8,'elephantnose'),
 ('knifefish','칼고기',38,9,4,4,'knife'),
 ('stonefish','쑤기미',22,13,6,8,'stone'),
 ('frogfish','씬벵이',18,17,5,7,'frogfish'),
 ('batfish','붉은입술부치',23,5,4,9,'batfish'),
 ('boxfish','거북복',19,12,4,5,'box'),
 ('trumpetfish','대롱치',42,3,11,5,'trumpet'),
 ('cornetfish','홍대치',44,3,13,12,'cornet'),
 ('razorfish','대치',9,27,7,5,'razor'),
 ('snipefish','실비늘치',17,13,13,7,'snipefish'),
 ('gurnard','성대',23,9,6,11,'gurnard'),
 ('ribbon_eel','리본장어',44,3,4,3,'ribbon_eel'),
 ('garden_eel','정원장어',35,2,2,2,'garden_eel'),
 ('paddlefish','주걱철갑상어',30,8,23,12,'paddle'),
]

BUGS=[
 ('orchid_mantis','난초사마귀',25,15,17,'orchid_mantis'),
 ('devils_flower_mantis','악마꽃사마귀',29,17,20,'devil_mantis'),
 ('mole_cricket','땅강아지',23,7,12,'mole_cricket'),
 ('katydid','여치',27,16,20,'katydid'),
 ('lubber_grasshopper','루버메뚜기',28,8,17,'lubber'),
 ('velvet_ant','벨벳개미',23,0,11,'velvet_ant'),
 ('praying_leafhopper','뿔매미',17,10,9,'treehopper'),
 ('lanternfly','꽃매미',22,17,11,'lantern'),
 ('peanut_bug','땅콩머리매미',26,16,11,'peanut'),
 ('lacewing','풀잠자리',19,21,8,'lacewing'),
 ('antlion','개미귀신',18,0,13,'antlion'),
 ('dobsonfly','뱀잠자리',25,23,12,'dobson'),
 ('mayfly','하루살이',20,21,8,'mayfly'),
 ('stonefly','강도래',24,13,10,'stonefly'),
 ('caddisfly','날도래',20,17,9,'caddis'),
 ('mosquito','모기',20,15,20,'mosquito'),
 ('horsefly','등에',24,17,11,'horsefly'),
 ('hoverfly','꽃등에',19,16,9,'hoverfly'),
 ('robber_fly','파리매',27,17,14,'robber'),
 ('earless_moth','박각시',26,26,9,'hawk_moth'),
 ('atlas_moth','아틀라스나방',22,32,10,'atlas'),
 ('luna_moth','긴꼬리산누에나방',19,26,9,'luna'),
 ('glasswing','유리나비',18,23,8,'glasswing'),
 ('morpho','모르포나비',21,29,9,'morpho'),
]

REPTILES=[
 ('bearded_dragon','턱수염도마뱀',23,7,6,'beard'),
 ('basilisk','바실리스크도마뱀',27,8,5,'basilisk'),
 ('sailfin_lizard','돛도마뱀',31,8,6,'sailfin'),
 ('thorny_devil','가시도마뱀',17,5,4,'thorny'),
 ('gila_monster','독도마뱀',25,5,6,'gila'),
 ('skink','스킹크',26,3,4,'skink'),
 ('glass_lizard','유리도마뱀',41,2,4,'glass'),
 ('slowworm','느린도마뱀',35,2,3,'slowworm'),
 ('tuatara','옛도마뱀',28,7,6,'tuatara'),
 ('draco','날도마뱀',24,6,4,'draco'),
 ('matamata','마타마타거북',26,6,10,'matamata'),
 ('leatherback','장수거북',31,8,5,'leatherback'),
 ('mata_river_terrapin','돼지코거북',25,5,8,'pig_nose'),
 ('spiny_softshell','가시자라',27,4,11,'spiny_softshell'),
 ('gaboon_viper','가분살모사',38,6,8,'gaboon'),
 ('horned_viper','뿔살모사',30,5,5,'horned_viper'),
 ('vine_snake','덩굴뱀',45,2,7,'vine'),
 ('hognose','돼지코뱀',33,4,6,'hognose'),
 ('caecilian','무족영원',38,3,2,'caecilian'),
 ('surinam_toad','수리남두꺼비',22,4,5,'pipa'),
]

# Entirely new invertebrate body plans; each has an explicit diagnostic recipe.
MARINE=[
 ('basket_star','바구니거미불가사리',23,7,'basket'),
 ('feather_star','바다나리',25,8,'feather'),
 ('sea_pen','바다조름',13,30,'pen'),
 ('sea_pansy','바다팬지',24,7,'pansy'),
 ('sea_pork','군체멍게',24,12,'colony'),
 ('sea_squirt','멍게',17,25,'squirt'),
 ('salp','살파',16,27,'salp'),
 ('pyrosome','불우렁쉥이',14,34,'pyrosome'),
 ('comb_jelly','빗해파리',18,24,'comb'),
 ('venus_girdle','띠빗해파리',37,8,'girdle'),
 ('portuguese_manowar','고깔해파리',27,13,'manowar'),
 ('sea_angel','클리오네',13,26,'angel'),
 ('sea_butterfly','바다나비',17,19,'butterfly'),
 ('blue_dragon','푸른갯민숭달팽이',27,7,'dragon'),
 ('spanish_dancer','스페인무희갯민숭달팽이',28,9,'dancer'),
 ('sea_hare','군소',29,12,'hare'),
 ('chiton','군부',26,7,'chiton'),
 ('limpet','삿갓조개',20,17,'limpet'),
 ('razor_clam','맛조개',11,31,'razor_clam'),
 ('shipworm','배좀벌레조개',37,4,'shipworm'),
 ('goose_barnacle','거북손',15,27,'barnacle'),
 ('acorn_barnacle','따개비',18,16,'acorn'),
 ('mantis_shrimp','갯가재',32,9,'mantis_shrimp'),
 ('isopod','큰바다등각류',28,11,'isopod'),
]

FUNGI=[
 ('cauliflower_fungus','꽃송이버섯',25,20,'cauliflower'),
 ('beefsteak_fungus','소혀버섯',27,12,'beefsteak'),
 ('dryads_saddle','털구멍장이버섯',27,15,'saddle'),
 ('chicken_of_woods','덕다리버섯',26,16,'chicken'),
 ('artist_conk','잔나비불로초',25,17,'conk'),
 ('birch_polypore','자작나무버섯',23,13,'birch'),
 ('jelly_tooth','헛바늘목이',18,19,'jelly_tooth'),
 ('hedgehog_mushroom','턱수염버섯',22,21,'hedgehog'),
 ('black_trumpet','뿔나팔버섯',17,29,'trumpet'),
 ('split_gill','치마버섯',20,13,'split_gill'),
 ('saffron_milkcap','붉은젖버섯',24,17,'milkcap'),
 ('shaggy_parasol','큰갓버섯',26,28,'parasol'),
 ('amanita_caesarea','달걀버섯',21,25,'egg'),
 ('destroying_angel','흰알광대버섯',20,29,'volva'),
 ('inkcap','두엄먹물버섯',16,28,'ink'),
 ('blewit','민자주방망이버섯',23,18,'blewit'),
 ('cordyceps','동충하초',19,22,'cordyceps'),
 ('slippery_jack','비단그물버섯',23,18,'bolete'),
 ('porcini','그물버섯',25,23,'porcini'),
 ('birch_bolete','껄껄이그물버섯',22,27,'scaber'),
 ('lattice_stinkhorn','바구니버섯',21,28,'lattice'),
 ('octopus_stinkhorn','오징어버섯',25,14,'octopus'),
 ('candlesnuff','콩꼬투리버섯',17,29,'candles'),
 ('dead_mans_fingers','다형콩꼬투리버섯',18,27,'fingers'),
]

# Distinct mineral species / native elements, not gemstone colour varieties.
MINERALS=[
 ('azurite','남동석',6,24,7,'bladed_ball'),
 ('cuprite','적동석',4,18,5,'cuprite'),
 ('chrysocolla','규공작석',12,12,13,'crust'),
 ('goethite','침철석',5,29,11,'stalactite'),
 ('lepidocrocite','인철석',4,21,9,'plates'),
 ('rutile','금홍석',4,33,9,'rutile'),
 ('anatase','예추석',4,23,5,'bipyramid'),
 ('brookite','판티탄석',4,26,6,'tablets'),
 ('cassiterite','석석',4,24,7,'twins'),
 ('sphalerite','섬아연석',3,19,9,'tetra'),
 ('galena','방연석',4,18,7,'galena'),
 ('chalcopyrite','황동석',4,20,8,'wedge'),
 ('bornite','반동석',4,15,8,'massive'),
 ('molybdenite','휘수연석',6,19,7,'hexflakes'),
 ('wulfenite','울페나이트',4,23,8,'squareplates'),
 ('vanadinite','바나디나이트',6,18,11,'barrels'),
 ('apatite','인회석',6,26,7,'apatite'),
 ('scheelite','회중석',4,20,6,'scheelite'),
 ('celestine','천청석',4,28,7,'celestine'),
 ('barite','중정석',4,25,9,'barite'),
 ('strontianite','스트론튬석',4,27,12,'sprigs'),
 ('smithsonite','능아연석',12,12,13,'bubbles'),
 ('rhodochrosite','능망간석',4,22,6,'rhombo'),
 ('dioptase','취동석',6,24,9,'dioptase'),
]

_TABLES=((MAMMALS,'mammal'),(BIRDS,'bird'),(FISH,'fish'),(BUGS,'bug'),
         (REPTILES,'reptile'),(MARINE,'marine'),(FUNGI,'fungus'),(MINERALS,'mineral'))
RECIPES={r[0]:(family,r) for table,family in _TABLES for r in table}
COLORS={'mammal':'#AE9877','bird':'#ACBBAA','fish':'#83B1BB','bug':'#94AC80',
        'reptile':'#A4AC7C','marine':'#ADC2B4','fungus':'#C4AD8E','mineral':'#9FBAB9'}
SUBJECTS={k:ObjectSpec(k,r[1],'특집','decade_nature_b02_'+k,COLORS[family],1,1,25,35,
    '고유 구조를 입체로 조형한 '+r[1]) for k,(family,r) in RECIPES.items()}

def _membrane(s,root,points,tint=None):
    s.fin([root,*points],.75,tint)
    for p in points:s.rod([root,p],.45,tint)

def mammal(s,r):
    key,name,L,leg,neck,ear,f=r;dark=(.24,.25,.20);ivory=(.84,.79,.66)
    if f in ('bat','fruit_bat','colugo','glider'):
        s.ell((0,5,0),(5,10,4));s.ell((0,18,0),(4,4,3))
        s.eyes(2,19,2.8,.7)
        for z in (-1,1):
            s.ell((0,22,z*2),(1.5,ear,1.5))
            spread=30 if f=='fruit_bat' else (24 if f=='bat' else 20)
            root=(0,10,z*3)
            points=[(6,21,z*spread*.5),(4,18,z*spread),(-3,4,z*spread*.8),(-5,-6,z*9)]
            _membrane(s,root,points,(.44,.42,.32) if f in ('bat','fruit_bat') else None)
            s.rod([(-3,0,z*2),(-6,-9,z*7)],1)
        if f=='bat':s.ell((3,18,0),(1.5,2.5,1),dark)
        if f=='fruit_bat':s.ell((4,17,0),(4,2,2))
        if f=='glider':s.rod([(-5,-4,0),(-5,-18,0),(-1,-25,0)],2)
        return
    if f in ('jerboa','springhare','quokka','prairie','marmot','chinchilla'):
        s.ell((-2,12,0),(7 if f!='marmot' else 10,11,6))
        s.ell((4,25,0),(5,5,4));s.eyes(6,26,3.4,.8)
        for z in (-1,1):
            s.ell((3,29,z*3),(2,ear,1.7))
            s.ell((-4,5,z*5),(5,6,3));s.ell((5,1,z*5),(9 if f in ('jerboa','springhare') else 5,1.5,2))
            s.rod([(3,18,z*4),(8,13,z*4)],1)
        tail=29 if f in ('jerboa','springhare') else 12
        s.rod([(-7,7,0),(-tail,1,0),(-tail-5,4,0)],.9 if f=='jerboa' else 2)
        if f=='jerboa':s.ell((-tail-5,4,0),(3,2,2),dark)
        if f=='chinchilla':s.ell((-12,10,0),(6,5,4))
        return
    generic={'masked_tail':'raccoon','capybara':'hippo','wombat':'bear','devil':'hyena',
      'numbat':'anteater','echidna':'spines','mole':'badger','star_nose':'badger','shrew':'aardvark',
      'desman':'otter','dormouse':'raccoon','cavy':'hippo','agouti':'gazelle','paca':'hippo',
      'mountain_beaver':'badger','cheek':'hippo','gerbil':'wolf','muskrat':'otter','nutria':'otter',
      'coati':'raccoon','ear_tuft':'cheetah','saiga':'gazelle'}[f]
    _mammal(s,(key,name,L,leg,neck,ear,generic))
    hx=L*.79;hy=leg+8+neck
    if f in ('mole','star_nose'):
        for z in (-1,1):
            s.ell((L*.4,3,z*9),(5,2,5))
            for j in range(5):s.rod([(L*.4+j,3,z*10),(L*.4+j+3,2,z*14)],.55,ivory)
        if f=='star_nose':
            for i in range(22):
                a=i*math.tau/22;s.rod([(hx+9,hy-2,0),(hx+10,hy-2+math.cos(a)*4,math.sin(a)*4)],.35,(.64,.46,.38))
    if f=='echidna':
        s.ell((hx+9,hy-2,0),(9,1.5,1.5));s.ell((hx+17,hy-2,0),(1,1,1),dark)
    if f=='saiga':
        s.ell((hx+10,hy-2,0),(6,5,4));s.ell((hx+12,hy-5,0),(3,2,3))
        for z in (-3,3):s.rod([(hx,hy+4,z),(hx-1,hy+14,z)],1.2,ivory)
    if f=='ear_tuft':
        for z in (-4,4):s.rod([(hx,hy+10,z),(hx-2,hy+16,z)],.65,dark)
    if f in ('coati','desman','shrew','numbat'):
        s.rod([(hx+6,hy,0),(hx+13,hy-1,0),(hx+17,hy+1,0)],1.4)
    if f in ('numbat','paca','devil','masked_tail'):
        if f=='numbat':
            for x in range(-10,10,3):s.rod([(x,leg+8,-5),(x,leg+15,0),(x,leg+8,5)],.8,ivory)
        if f=='paca':
            for i in range(18):s.ell((-10+(i%6)*4,leg+7+(i//6)*2,6),(1,.65,.5),ivory)
        if f=='devil':s.rod([(L*.35,leg+10,-6),(L*.55,leg+7,0),(L*.35,leg+10,6)],1.7,ivory)
    if f in ('capybara','cavy','wombat','mountain_beaver','cheek'):
        s.ell((hx+4,hy-2,0),(7,5,5));s.ell((hx+9,hy,0),(1.5,1,2),dark)
        if f=='cheek':
            for z in (-5,5):s.ell((hx+4,hy-1,z),(4,4,3))
        if f=='wombat':s.add(_transformed(box((11,9,10),2,4),(hx+2,hy,0)))
    if f in ('nutria','muskrat','gerbil','dormouse'):
        pts=[(-L*.6,leg+7,0),(-L-12,2,0),(-L-22,3,0)]
        s.rod(pts,1 if f!='muskrat' else 1.5)
        if f=='nutria':
            for z in (-1,1):s.ell((hx+9,hy-3,z),(1,2,1),(.76,.49,.25))
    if f=='agouti':
        for z in (-5,5):s.ell((-L*.4,leg+3,z),(6,8,4))

def bird(s,r):
    key,name,span,neck,bill,leg,f=r
    # All birds have raised, solid spread wings and six primary flight feathers.
    base={'heart_face':'owl','round_face':'owl','anhinga':'heron','upbill':'heron',
          'downbill':'heron','longtoes':'heron','scythe':'forktail','streamers':'magpie',
          'quetzal':'parrot','lyre':'pheasant','gape':'falcon'}.get(f,'albatross')
    _bird(s,(key,name,span,neck,bill,leg,base));hx=12;hy=leg+10+neck
    dark=(.20,.28,.25);pale=(.82,.81,.65)
    if f=='shoe':s.ell((hx+bill*.55,hy-1,0),(bill*.7,5,4));s.rod([(hx+bill,hy,0),(hx+bill+2,hy-3,0)],1.2)
    if f in ('throat_sac','gular'):s.ell((hx-1,hy-7,0),(4,8,4),(.65,.40,.31))
    if f=='upbill':s.rod([(hx+3,hy,0),(hx+10,hy+1,0),(hx+bill+4,hy+5,0)],.7,dark)
    if f=='downbill':s.rod([(hx+3,hy,0),(hx+10,hy-2,0),(hx+bill+4,hy-8,0)],.85,dark)
    if f in ('chisel','dagger','snipe'):s.ell((hx+bill*.5,hy,0),(bill*.7,.8,1.1),(.68,.49,.31))
    if f=='peanut':s.ell((hx+4,hy+4,0),(6,3,3))
    if f in ('ruff','whiskers'):
        for z in (-1,1):
            for i in range(7):s.rod([(hx-2,hy-2,z*3),(hx-7,hy-5+i,z*(7+i*.5))],.6,dark)
    if f=='plume':s.rod([(hx-2,hy+3,0),(hx-5,hy+12,0),(hx-10,hy+14,0)],.8,dark)
    if f in ('shield','moorhen'):s.ell((hx+2,hy+4,0),(2,3,2),pale)
    if f=='collar':s.rod([(hx-3,hy-3,-4),(hx-4,hy-5,0),(hx-3,hy-3,4)],1,dark)
    if f=='longtoes':
        for z in (-1,1):
            for j in range(4):s.rod([(3,1,z*3),(12+j*2,1,z*(3+(j-1.5)*3))],.45)
    if f=='webbed':
        for z in (-1,1):s.fin([(0,1,z*3),(8,1,z*7),(9,3,z*2)],.8,(.31,.58,.61))
    if f in ('lyre','streamers','quetzal','bee_eater'):
        for z in (-1,1):
            end=-47 if f in ('quetzal','streamers') else -35
            s.rod([(-10,leg+10,0),(end,leg+5,z*6),(end-5,leg+18,z*10)],1.5)
            if f=='lyre':
                for j in range(6):s.rod([(-12,leg+10,0),(-26-j*2,leg+10+j*3,z*(3+j))],.55)
    if f in ('heart_face','round_face'):
        s.ell((hx+2,hy,0),(2.5,6,6),pale)
        if f=='heart_face':
            for z in (-3,3):s.ell((hx+3,hy+2,z),(2,3.5,3),pale)
            s.fin([(hx+3,hy-5,0),(hx+4,hy+1,-5),(hx+4,hy+1,5)],.5,pale)
        s.eyes(hx+4,hy+1,3.5,1.1)

def fish(s,r):
    key,name,L,H,snout,tail,f=r;dark=(.27,.36,.34)
    if f in ('garden_eel','ribbon_eel','frilled','lungfish','knife'):
        pts=[(-L+i*L*.125,math.sin(i*.38)*8,0) for i in range(17)]
        if f=='garden_eel':pts=[(math.sin(i*.18)*5,-L+i*L*.125,0) for i in range(17)]
        s.rod(pts,H*.65);head=pts[-1];s.ell(head,(4,H,H));s.eyes(head[0]+2,head[1]+1,H*.8,.7)
        if f!='garden_eel':
            for i in range(16):s.fin([pts[i],pts[i+1],(pts[i+1][0],pts[i+1][1]-(H*2 if f=='knife' else -H*1.4),0)],.5)
        if f=='lungfish':
            for x in (-15,15):
                for z in (-1,1):s.rod([(x,0,z*3),(x+5,-7,z*12)],.5)
        if f=='ribbon_eel':
            for z in (-2,2):s.fin([(head[0],head[1]+1,z),(head[0]+8,head[1]+6,z),(head[0]+4,head[1],z)],.4)
        return
    base={'whale_shark':'shark','gill_slits':'shark','thresher':'shark','goblin':'shark',
          'ridged_shark':'shark','guitar':'ray','electric_ray':'ray','skate':'ray',
          'gurnard':'fly','paddle':'saw','trumpet':'pipe','cornet':'pipe',
          'razor':'angel','snipefish':'trigger','frogfish':'lure','stone':'lionfish'}.get(f,'tuna')
    if f=='box':
        s.add(box((L*1.5,H*1.6,H*1.4),2,5));s.eyes(L*.5,H*.4,H*.7)
        for z in (-1,1):s.fin([(0,0,z*H*.7),(-8,-4,z*(H+6)),(-10,3,z*H*.7)],.5)
        s.fin([(-L*.7,0,0),(-L-7,6,0),(-L-7,-6,0)],.7)
        return
    _fish(s,(key,name,L,H,snout,tail,base))
    if f in ('whale_shark','ridged_shark'):
        if f=='whale_shark':
            for i in range(55):s.ell((-L*.7+(i%11)*L*.13,(i//11-2)*H*.25,H*.53),(.7,.7,.4),(.79,.81,.68))
            s.ell((L*.8,0,0),(7,H*.65,H*.7))
        else:
            for y in (-H*.3,0,H*.3):s.rod([(-L*.6,y,H*.5),(L*.5,y,H*.5)],.7)
    if f in ('gill_slits','frilled'):
        for i in range(6):s.rod([(L*.4+i*2,H*.5,H*.3),(L*.4+i*2,-H*.4,H*.5)],.7,dark)
    if f=='thresher':s.fin([(-L*.8,0,0),(-L-tail,H*3,0),(-L-tail*.4,1,0)],.8)
    if f=='goblin':s.fin([(L*.7,H*.3,0),(L+snout,H*.6,0),(L*.7,0,0)],1);s.ell((L*.85,-H*.4,0),(9,2,3))
    if f in ('electric_ray','skate','guitar'):
        for z in (-1,1):
            s.fin([(L*.4,2,z*4),(-5,8,z*L),(-L,1,z*L*.3)],1.3)
    if f=='chimaera':s.rod([(-L*.8,0,0),(-L-tail*1.5,-4,0)],.75);s.cone((3,H,0),1.4,12)
    if f=='bichir':
        for i in range(11):s.fin([(-L*.7+i*4,H*.7,0),(-L*.7+i*4,H+7,0),(-L*.7+i*4+3,H*.7,0)],.6)
    if f=='mudskipper':
        for z in (-1,1):s.ell((L*.55,H,z*3),(2,3,2));s.rod([(L*.3,-3,z*4),(L*.3+4,-8,z*10)],1)
    if f=='hatchet':s.fin([(L*.4,0,0),(0,-H*1.7,0),(-L*.5,-H,0)],1.8)
    if f=='elephantnose':s.rod([(L*.8,-H*.4,0),(L+5,-H-4,0),(L+9,-H-3,0)],1.2)
    if f in ('gar','arowana','arapaima'):
        for i in range(25):s.ell((-L*.65+(i%9)*L*.14,(i//9-1)*H*.45,H*.52),(1.5,.6,.4),dark)
        if f=='arowana':
            for z in (-1,1):s.rod([(L+2,0,z),(L+8,3,z*2)],.4)
        if f=='gar':s.ell((L+snout*.4,0,0),(snout,1.5,2))
    if f in ('stone','frogfish','batfish'):
        for i in range(22):s.ell((-L*.6+(i%6)*L*.22,(i//6)*3,H*.45),(2,2,1.5))
        if f in ('frogfish','batfish'):
            for z in (-1,1):s.rod([(L*.4,-H*.5,z*3),(L*.5,-H-4,z*8)],1.7)
    if f=='paddle':s.ell((L+snout*.5,0,0),(snout*.7,1.3,5))

def bug(s,r):
    key,name,L,W,R,f=r
    base={'orchid_mantis':'mantis','devil_mantis':'mantis','mole_cricket':'cricket',
      'katydid':'hopper','lubber':'hopper','velvet_ant':'ant','treehopper':'cicada',
      'lantern':'cicada','peanut':'cicada','lacewing':'dragonfly','antlion':'mandible',
      'dobson':'dragonfly','mayfly':'damselfly','stonefly':'damselfly','caddis':'moth',
      'mosquito':'wasp','horsefly':'bee','hoverfly':'bee','robber':'wasp',
      'hawk_moth':'moth','atlas':'moth','luna':'moth','glasswing':'swallowtail','morpho':'swallowtail'}[f]
    _bug(s,(key,name,L,W,R,base));dark=(.27,.35,.25)
    if f in ('orchid_mantis','devil_mantis'):
        for x in (-L*.3,L*.2):
            for z in (-1,1):s.ell((x,2,z*R*.6),(5,5,1.5),angle=z*.5)
        if f=='devil_mantis':s.cone((L*.6,4,0),2,9)
    if f=='mole_cricket':
        for z in (-1,1):
            s.ell((L*.4,-1,z*9),(5,2,5))
            for j in range(4):s.rod([(L*.4+j,-1,z*10),(L*.4+j+3,-2,z*14)],.6)
    if f=='katydid':
        for z in (-1,1):_membrane(s,(-L*.4,3,z*2),[(L*.1,12,z*8),(-L*.6,13,z*12),(-L*.8,2,z*4)])
    if f=='treehopper':s.fin([(-L*.4,4,0),(0,16,0),(L*.7,10,0),(L*.4,4,0)],2)
    if f=='peanut':s.ell((L*.85,4,0),(10,4,4));s.ell((L+5,4,0),(3,3,3))
    if f=='lantern':s.rod([(L*.6,2,0),(L*.9,5,0)],2)
    if f in ('mayfly','stonefly','mosquito'):
        for z in (-1,1):s.rod([(-L*.5,0,0),(-L*1.3,1,z*8)],.35)
    if f=='mosquito':s.rod([(L*.6,1,0),(L+12,-2,0)],.35)
    if f=='dobson':
        for z in (-1,1):s.rod([(L*.6,1,z*2),(L+8,1,z*8),(L+14,1,z*3)],.7)
    if f in ('atlas','luna','hawk_moth'):
        for z in (-1,1):
            if f=='luna':s.rod([(-8,10,z*W*.7),(-30,8,z*W*.7),(-40,13,z*W*.6)],1.2)
            if f=='atlas':s.ell((7,W*.75,z*W*.8),(5,4,1),(.63,.50,.32))
            if f=='hawk_moth':s.ell((0,0,0),(L*.4,6,5))
    if f=='lacewing':
        for z in (-1,1):
            for i in range(6):s.rod([(-9+i*3,3,z*3),(-6+i*2,W*.65,z*W*.8)],.25,dark)
    if f=='velvet_ant':
        s.ell((-L*.3,0,0),(8,6,5))
        for i in range(38):
            a=i*2.399;s.rod([(-L*.3+math.cos(a)*6,math.sin(a)*5,3),(-L*.3+math.cos(a)*7,math.sin(a)*7,4)],.3)

def reptile(s,r):
    key,name,L,H,snout,f=r
    if f in ('glass','slowworm','caecilian','gaboon','horned_viper','vine','hognose'):
        base='python';_reptile(s,(key,name,L,H,snout,base))
        hx=L*.55;hy=26
        if f=='gaboon':s.fin([(hx-4,hy,0),(hx+8,hy+2,-7),(hx+8,hy+2,7)],1.5)
        if f=='horned_viper':
            for z in (-3,3):s.cone((hx+2,hy+2,z),.8,4)
        if f=='hognose':s.cone((hx+snout,hy,0),1.6,5,angle=-.7)
        if f=='caecilian':
            for i in range(18):s.ell((-L*.5+i*L*.06,1,0),(.5,H*1.1,H*1.1))
        if f in ('glass','slowworm'):s.ell((hx+2,hy,0),(5,2,2))
        return
    turtle=f in ('matamata','leatherback','pig_nose','spiny_softshell')
    base='turtle' if turtle else ('frog' if f=='pipa' else 'gecko')
    _reptile(s,(key,name,L,H,snout,base))
    if f in ('beard','thorny','gila','tuatara'):
        for i in range(25):
            x=-L*.6+(i%9)*L*.15;z=(i//9-1)*4
            if f=='gila':s.ell((x,H+8,z),(1.6,1.6,1.6))
            else:s.cone((x,H+7,z),1,5 if f=='thorny' else 2)
        if f=='beard':
            for z in (-1,1):s.fin([(L*.7,9,z*2),(L*.4,3,z*6),(L*.9,7,z*4)],.6)
    if f in ('basilisk','sailfin'):
        for i in range(14):s.fin([(-L*.8+i*3,9,0),(-L*.8+i*3,20-(i%4),0),(-L*.8+i*3+3,9,0)],.6)
        if f=='basilisk':s.fin([(L*.6,12,0),(L*.6,23,0),(L*.9,13,0)],.8)
    if f=='draco':
        for z in (-1,1):_membrane(s,(L*.4,8,z*4),[(-L*.2,17,z*23),(-L*.7,5,z*19),(-L*.4,3,z*4)])
    if turtle:
        if f=='leatherback':
            for z in range(-8,9,3):s.rod([(-L*.6,11,z),(0,17,z),(L*.6,11,z)],.7)
        if f=='matamata':
            s.fin([(L*.6,9,0),(L+5,9,-9),(L+5,9,9)],2)
            for i in range(8):s.cone((-L*.6+i*L*.18,13,0),2,5)
        if f=='pig_nose':s.ell((L*.8+snout,10,0),(3,2,3))
        if f=='spiny_softshell':
            for i in range(11):s.cone((L*.4,11,(i-5)*2),.7,3)
    if f=='pipa':
        s.add(_transformed(box((L,3,17),1,3),(0,8,0)))
        for i in range(24):s.ell((-L*.4+(i%6)*3,10,(i//6-1.5)*3),(.8,.5,.8),(.41,.45,.31))

def marine(s,r):
    key,name,L,H,f=r;dark=(.33,.42,.35)
    if f in ('basket','feather'):
        s.ell((0,0,0),(6,6,3));arms=5 if f=='basket' else 10
        for i in range(arms):
            a=i*math.tau/arms;mid=np.array([math.cos(a),math.sin(a),0])*L*.55
            end=np.array([math.cos(a+.22),math.sin(a+.22),0])*L
            s.rod([(0,0,0),mid,end],1)
            for j in range(1,7):
                p=mid*j/6
                for sign in (-1,1):
                    q=p+np.array([-math.sin(a)*sign,math.cos(a)*sign,.1])*(5 if f=='feather' else 8)
                    s.rod([p,q],.45)
                    if f=='basket':s.rod([q,q+np.array([math.cos(a)*3,math.sin(a)*3,sign*3])],.3)
        return
    if f in ('pen','pansy'):
        if f=='pen':
            s.rod([(0,-H,0),(0,H,0)],2)
            for i in range(17):
                y=-H*.3+i*H*.07
                for z in (-1,1):s.rod([(0,y,0),(z*L*(1-abs(y)/H),y+5,0)],1.3)
        else:
            s.ell((0,0,0),(L,L*.8,2))
            for i in range(35):
                a=i*2.399;rr=L*math.sqrt((i+.5)/35);s.cone((rr*math.cos(a),rr*.8*math.sin(a),2),1,4,angle=.25)
        return
    if f in ('colony','squirt','salp','pyrosome','comb','girdle','manowar'):
        if f=='girdle':
            pts=[(i*3-30,math.sin(i*.45)*8,math.cos(i*.45)*4) for i in range(21)]
            for i in range(20):s.fin([pts[i],pts[i+1],(pts[i+1][0],pts[i+1][1]+8,pts[i+1][2]),(pts[i][0],pts[i][1]+8,pts[i][2])],1)
        elif f=='colony':
            for i in range(14):s.ell((math.cos(i*2.4)*L*.7,math.sin(i*2.4)*H,0),(8,6,5))
        elif f=='squirt':
            s.ell((0,0,0),(L,H,L*.6));s.add(_transformed(lathe([(5,0),(5,9),(3,9),(3,0)],20),(0,H*.8,0)))
            s.add(_transformed(lathe([(4,0),(4,8),(2.5,8),(2.5,0)],20),(L*.7,4,0),angle=-.7))
            for i in range(20):s.cone((math.cos(i*2.4)*L*.8,math.sin(i*2.4)*H*.7,6),1.3,3)
        elif f in ('salp','pyrosome'):
            s.add(lathe([(0,-H),(L*.6,-H),(L,H*.7),(L*.8,H),(L*.6,H),(L*.7,-H*.7),(0,-H*.7)],32))
            for i in range(10):
                pts=[(L*.95*math.cos(a),-H*.7+i*H*.16,L*.95*math.sin(a)) for a in np.linspace(0,math.tau,33)]
                s.rod(pts,.65)
        elif f=='comb':
            s.ell((0,0,0),(L,H,L*.7))
            for j in range(8):
                a=j*math.tau/8
                pts=[(L*math.sin(t)*math.cos(a),H*math.cos(t),L*.7*math.sin(t)*math.sin(a)) for t in np.linspace(.12,math.pi-.12,25)]
                s.rod(pts,.8,(.73,.78,.65))
        else:
            s.ell((0,8,0),(L,7,7));s.fin([(-L*.8,10,0),(0,25,0),(L*.7,11,0)],1.5)
            for i in range(17):s.rod([(-L*.7+i*L*.08,4,0),(-L*.7+i*L*.08-3,-16,math.sin(i)*3),(-L*.7+i*L*.08+3,-36-i%5,0)],.45)
        return
    if f in ('angel','butterfly','dragon','dancer','hare'):
        s.ell((0,0,0),(L*.7,H*.7,5))
        if f in ('angel','butterfly'):
            s.ell((0,7,0),(5,7,4))
            for z in (-1,1):_membrane(s,(0,2,z*3),[(L,15,z*9),(L*.6,-6,z*8),(-4,-4,z*3)])
            if f=='butterfly':s.cone((0,-H,0),8,H*1.6)
        elif f=='dragon':
            for x in (-L*.5,0,L*.45):
                for sign in (-1,1):
                    for j in range(7):s.rod([(x,0,sign*3),(x-4,sign*(8+j*1.2),5+j*.4)],.7)
        elif f=='dancer':
            for i in range(35):
                a=i*math.tau/35;s.ell((L*.8*math.cos(a),H*.9*math.sin(a),math.sin(a*6)*2),(4,3,1.5))
        else:
            for z in (-3,3):s.rod([(L*.6,5,z),(L*.8,13,z)],1.2)
            for sign in (-1,1):s.ell((0,5,sign*4),(L*.6,7,2))
        return
    if f in ('chiton','limpet','razor_clam','shipworm','barnacle','acorn'):
        if f=='chiton':
            s.ell((0,0,0),(L,5,10))
            for i in range(8):s.ell((-L*.75+i*L*.21,4,0),(L*.12,4,9),dark)
        elif f=='limpet':s.add(lathe([(0,0),(L,0),(L*.9,4),(L*.4,H*.8),(0,H)],32))
        elif f=='razor_clam':
            for z in (-2,2):s.add(_transformed(box((L,H*2,3),1.4,4),(0,0,z)))
            s.rod([(0,-H,0),(0,-H-13,0)],2)
        elif f=='shipworm':
            pts=[(math.sin(i*.4)*9,i*3-30,math.cos(i*.4)*4) for i in range(21)];s.rod(pts,3)
            for z in (-2,2):s.ell((pts[-1][0],pts[-1][1],z),(4,4,2))
        elif f=='barnacle':
            for i in range(5):
                x=(i-2)*6;s.rod([(x,0,0),(x-2,H*.6,0)],2)
                s.ell((x-2,H*.75,0),(5,8,3));s.rod([(x-5,H*.8,3),(x,H*.6,3)],.6,dark)
        else:
            for i in range(7):
                x=math.cos(i*2.4)*10;z=math.sin(i*2.4)*10
                s.add(_transformed(lathe([(0,0),(6,0),(5,H*.7),(2,H),(1,H*.7),(0,3)],6,False),(x,0,z)))
        return
    if f in ('mantis_shrimp','isopod'):
        for i in range(11):
            x=-L+i*L*.2;s.ell((x,0,0),(4,H*(.7+.3*math.sin(i*.3)),H*.75))
            for z in (-1,1):s.rod([(x,-2,z*3),(x-2,-7,z*10)],.7)
        for z in (-1,1):
            s.rod([(L*.8,2,z*3),(L+4,7,z*5)],.8);s.ell((L+4,7,z*5),(2,2,2))
            if f=='mantis_shrimp':s.rod([(L*.6,-3,z*4),(L+6,4,z*10),(L+2,-2,z*10)],2)

def fungus(s,r):
    key,name,R,H,f=r;dark=(.38,.32,.24);pale=(.82,.78,.63)
    if f=='cordyceps':
        for i in range(11):s.ell(((i-5)*3,0,0),(2.5,4,3),dark)
        for i in range(7):
            x=(i-3)*4;s.rod([(x,2,0),(x+math.sin(i)*3,H,0)],1.3);s.ell((x+math.sin(i)*3,H,0),(2,5,2))
        return
    if f=='split_gill':
        for i in range(5):
            x=(i%2)*8;y=i*5;s.ell((x,y,0),(R,2,R*.6))
            for j in range(16):
                a=j*math.pi/15;s.rod([(x,y-2,0),(x+R*math.cos(a),y-2,R*.6*math.sin(a))],.5,pale)
        return
    if f in ('cauliflower','lattice','octopus','candles','fingers'):
        if f=='cauliflower':
            for i in range(45):
                a=i*2.399;rr=R*math.sqrt((i+.5)/45)
                s.ell((rr*math.cos(a),H*.4+math.sin(i*1.7)*5,rr*math.sin(a)),(6,1,4),angle=i*.6)
        elif f=='lattice':
            for j in range(7):
                y=-H*.4+j*H*.14;rad=R*math.sqrt(max(.1,1-(y/(H*.6))**2))
                pts=[(rad*math.cos(a),y,rad*math.sin(a)) for a in np.linspace(0,math.tau,25)];s.rod(pts,1.2)
            for i in range(10):
                a=i*math.tau/10;s.rod([(R*math.sin(t)*math.cos(a),H*.6*math.cos(t),R*math.sin(t)*math.sin(a)) for t in np.linspace(.1,math.pi-.1,25)],1.1)
        elif f=='octopus':
            s.ell((0,0,0),(7,4,7),pale)
            for i in range(6):
                a=i*math.tau/6;s.rod([(0,2,0),(math.cos(a)*R*.6,H,math.sin(a)*R*.6),(math.cos(a)*R,H*.7,math.sin(a)*R)],2)
        else:
            for i in range(7):
                x=(i-3)*4;z=math.sin(i*2)*6
                s.rod([(x,0,z),(x+math.sin(i)*3,H*(.6+.4*(i%3)/2),z)],2 if f=='fingers' else 1)
                if f=='candles':
                    for sign in (-1,1):s.rod([(x,H*.7,z),(x+sign*4,H,z)],.8,pale)
        return
    if f in ('beefsteak','saddle','chicken','conk','birch'):
        s.rod([(0,0,0),(0,H*.5,0)],4)
        shelves=5 if f=='chicken' else 1
        for i in range(shelves):
            x=7*(i%2);y=H*.5+i*4
            s.ell((x,y,0),(R,3 if f!='conk' else 7,R*.65))
            if f=='saddle':
                for j in range(30):
                    a=j*2.399;rr=R*math.sqrt((j+.5)/30);s.ell((x+rr*math.cos(a),y+3,rr*.65*math.sin(a)),(1.5,.6,1),dark)
            if f=='beefsteak':
                for j in range(8):s.rod([(-R*.6+j*R*.17,y+2,-R*.4),(-R*.6+j*R*.17,y+3,R*.4)],.45)
        return
    if f in ('trumpet','flared_trumpet'):
        s.add(lathe([(0,0),(3,0),(R*.25,H*.4),(R,H),(R*.85,H),(R*.1,H*.35),(0,2)],32))
        return
    thick=f in ('porcini','bolete','scaber');stem=5 if thick else 2.5
    s.rod([(0,0,0),(2,H*.45,0),(0,H,0)],stem)
    profile=[(0,H-1),(R,H),(R*.8,H+6),(R*.3,H+10),(0,H+11)]
    if f=='ink':profile=[(0,H*.6),(R,H*.6),(R*.7,H+8),(0,H+12)]
    if f=='egg':profile=[(0,H*.6),(R*.8,H*.7),(R,H),(R*.6,H+11),(0,H+14)]
    s.add(lathe(profile,32))
    if f in ('egg','volva'):s.add(lathe([(0,0),(7,0),(8,5),(6,8),(5,3),(0,2)],24))
    if f in ('volva','parasol','ink'):s.add(_transformed(lathe([(2,0),(8,0),(7,2),(2,3)],24),(0,H*.65,0)))
    if f in ('parasol','scaber'):
        for i in range(32):
            a=i*2.399
            if f=='scaber':s.ell((stem*math.cos(a),i*H/32,stem*math.sin(a)),(.7,1,.7),dark)
            else:
                rr=R*math.sqrt((i+.5)/32);s.ell((rr*math.cos(a),H+9*(1-rr/R),rr*math.sin(a)),(1.3,.7,1.3),dark)
    if f in ('hedgehog','jelly_tooth'):
        for i in range(45):
            a=i*2.399;rr=R*.9*math.sqrt((i+.5)/45);x=rr*math.cos(a);z=rr*math.sin(a)
            s.rod([(x,H,z),(x,H-5-(i%4),z)],.5,pale)
    if f=='milkcap':
        for j in range(5):
            rr=R*(.2+j*.17);s.rod([(rr*math.cos(a),H+5,rr*math.sin(a)) for a in np.linspace(0,math.tau,35)],.55,dark)
    if f in ('bolete','porcini','scaber'):
        for i in range(24):
            a=i*2.399;rr=R*.8*math.sqrt((i+.5)/24);s.ell((rr*math.cos(a),H-.3,rr*math.sin(a)),(.65,.4,.65),dark)

def mineral(s,r):
    key,name,n,H,N,f=r
    palette={'azurite':(.30,.49,.65),'cuprite':(.62,.38,.32),'chrysocolla':(.36,.65,.61),
      'goethite':(.51,.43,.30),'rutile':(.60,.37,.27),'galena':(.48,.54,.56),
      'wulfenite':(.75,.59,.32),'vanadinite':(.68,.42,.29),'dioptase':(.30,.60,.49),
      'rhodochrosite':(.71,.52,.49),'sphalerite':(.58,.46,.29)}
    tint=palette.get(key,s.color)
    for i in range(N):
        a=i*2.399;rr=math.sqrt(i)*4;x=rr*math.cos(a);z=rr*math.sin(a);h=H*(.6+.4*(i%5)/4)
        if f in ('crust','bubbles','massive','stalactite'):
            if f=='stalactite':s.ell((x,h*.5,z),(3,h*.6,3),tint)
            else:s.ell((x,math.sin(i)*3,z),(6,5 if f!='crust' else 2,6),tint)
        elif f in ('plates','tablets','hexflakes','squareplates','barite'):
            sides=6 if f=='hexflakes' else 4
            thickness=1.3 if f in ('hexflakes','squareplates') else 3
            mesh=lathe([(0,0),(6,0),(6,thickness),(0,thickness)],sides,False)
            s.add(_transformed(mesh,(x,i*1.7,z),(1,1,1.6 if f in ('tablets','barite') else 1),angle=i*.4),tint,.35,.38)
        elif f=='galena':s.add(_transformed(box((h*.65,h*.65,h*.65),.2,2),(x,h*.3,z),angle=i*.18),tint,.7,.3)
        elif f=='tetra':
            p=np.array([[0,h,0],[-7,0,-5],[7,0,-5],[0,0,8]],float)
            v=[];ix=[]
            for face in ((0,1,2),(0,2,3),(0,3,1),(1,3,2)):
                q=p[list(face)];normal=np.cross(q[1]-q[0],q[2]-q[0]);normal/=np.linalg.norm(normal)
                start=len(v);v.extend([(*list(t),*list(normal)) for t in q]);ix.extend((start,start+1,start+2))
            s.add(_transformed((np.asarray(v,'f4'),np.asarray(ix,'u4')),(x,0,z)),tint,.4,.35)
        elif f=='bladed_ball':
            for j in range(7):s.ell((x,h*.3,z),(7,1,4),tint,angle=j*.45)
        elif f=='sprigs':
            for j in range(4):s.rod([(x,0,z),(x+math.cos(j)*5,h,z+math.sin(j)*5)],.8,tint)
        else:
            radius=2 if f=='rutile' else 5
            profile=[(0,0),(radius,1),(radius,h*.8),(0,h)]
            if f in ('cuprite','bipyramid','scheelite','wedge'):profile=[(0,0),(radius*1.4,h*.5),(0,h)]
            if f in ('barrels','apatite'):profile=[(0,0),(radius,1),(radius,h),(0,h)]
            mesh=lathe(profile,n,False)
            if f=='rhombo':
                v,ix=mesh;v[:,0]+=v[:,1]*.4;v[:,3]-=v[:,4]*.4;v[:,3:]/=np.linalg.norm(v[:,3:],axis=1)[:,None]
            s.add(_transformed(mesh,(x,0,z),angle=(i%3-1)*.2),tint,.45,.35)
            if f=='twins':s.add(_transformed(mesh,(x+4,0,z),angle=.7),tint,.45,.35)

def geometry(spec,color):
    family,row=RECIPES[spec.key];s=_Sculpt(color)
    {'mammal':mammal,'bird':bird,'fish':fish,'bug':bug,'reptile':reptile,
     'marine':marine,'fungus':fungus,'mineral':mineral}[family](s,row)
    if not s.parts:raise ValueError('Missing anatomy: '+spec.key)
    xyz=np.concatenate([p[0][0][:,:3] for p in s.parts]);lo=xyz.min(0);hi=xyz.max(0)
    center=(lo+hi)*.5;factor=62/max(hi-lo)
    for (v,ix),t,m,r in s.parts:v[:,:3]=(v[:,:3]-center)*factor
    return s.parts
