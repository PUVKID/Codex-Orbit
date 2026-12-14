"""v4 candidate: different dominant palettes on named anatomical/material parts.

No per-triangle color patches, normal-based cool zones, or shared pastel scheme.
Each original mesh part keeps one semantic material. The five v3 silhouette
replacements are retained, with a solid, visible three-piece macadamia shell.
This candidate does not modify live sources or dates. Parent owns GPU execution.
"""
import math
from types import MappingProxyType
import botanical_visual46 as _v2
import botanical_color46 as _v3
from decade_botanical_b02_46 import _Builder

# key | dominant body | outer shell/crust | exposed inside | seam/crease | real detail
_ROWS='''
chestnut|BC5C24|176D78|F1CA80|603622|E8AE54|구리빛통껍질,청록반사의밑둘레,밝은배꼽
walnut|54295D|392340|D5A32E|261B2F|F0C957|짙은보라껍질과주름,노출된금빛알맹이
peanut|DE7B23|A34D20|EEB76F|702535|C06528|주황껍질,버건디격자홈,따뜻한속알맹이
pistachio|66AC2E|F0E6B7|D9DA9C|235A2C|99CD46|선명초록알맹이,상아색두껍질,진초록봉합
cashew|E5C52E|BDA526|F3D861|284E9C|526AB2|레몬색연속C몸체,코발트안쪽곡선과주름
almond|DC7058|6B3B28|EED19E|813D2D|F0A36F|코랄알맹이,짙은갈색속빈껍질과세로홈
hazelnut|B3652A|3C7F2C|F0C85D|6C3D20|87AA3D|적갈온전한견과,짙은초록너덜총포,황금삼각단면
pecan|A63752|70293D|E0A83F|582038|F1C46B|버건디반엽,살구금빛긴주름,짙은붉은골
macadamia|EEE5CC|24588A|BFC5CB|804725|CCA466|상아원구,푸른세껍질조각,따뜻한갈색깨진립
brazil_nut|D4A848|533A26|F0D889|225C67|AC7A2C|겨자속쐐기,짙은갈색세변,페트롤절단모서리
acorn|C99B27|2B667A|ECD68D|694723|6C8C55|황금열매,짙은블루깍정이,올리브비늘
pine_nut|E8CFA0|A38B65|F6E6BD|9A4747|D89460|살구크림씨,로즈봉합과붉은배면
candlenut|D65E42|8D3B2A|E9C57D|633A2A|ED9567|테라코타큰씨,짙은적갈점홈,골드절단면
pili_nut|227A79|155355|DBC291|634667|58A297|페트롤삼각견과,모브능선,크림뾰족면
kola_nut|C83D45|8D2739|DBA43F|563527|F07550|석류빨강갈래껍질,진홍씨방,꿀색큰씨
areca_nut|CA9C37|9A692B|E4C18D|215E74|437C8E|금갈색섬유껍질,짙은블루대리석결
nutmeg|BC7E27|7F5125|D0A34F|6D3226|D13D31|황갈육두구,주홍가종피,짙은밤색주름
 tonka_bean|3F334B|282130|AB7E35|181C28|6A546E|먹보라편평씨,금갈색높은주름,검은불규칙골
coco_de_mer|166B63|104D49|9F8B4F|D0A14B|3B8673|깊은청록쌍둔덕과길게나뉜황금봉합
lotus_seed|E7D0A7|B79E79|F1DFC2|58803E|A9B65B|따뜻한크림씨와실제작은녹색배아,허구의색패치없음
 ginkgo_seed|E9CF39|9F8527|F4E3A1|4D6B2E|C0A640|선명레몬껍질,올리브세로능선
water_caltrop|233C58|182A40|477283|C39B44|4D8088|먹네이비몸체,청록뿔,금색뿔끝
foxnut|E7E9E2|B6C1C3|F0E0C3|5D6F8B|9AACC2|밝은터진씨와스틸블루팽창면,공통파스텔패치없음
sunflower_seed|253D52|152734|EDD9A2|725535|D4B46A|먹블루로벌린두껍질,샴페인줄무늬와좁은밝은속알
pumpkin_seed|55953F|2E6330|C4BE54|B58B34|8EC05E|선명잎초록평면,금색한줄테두리
sesame_capsule|A44A34|783D29|DDA94E|355548|DE8148|녹슨붉은꼬투리,금색속벽,숲색갈라진모서리
flax_capsule|4368A6|2C477A|DFBC62|C58E42|7A9AC7|코발트다섯방,금빛입과짙은블루홈
castor_capsule|9D376D|66274A|D59B3F|3D5436|C36D91|자홍세방,어두운자주가시와꿀색가시끝
coffee_bean|6C3428|412B24|A76834|2B2020|C58B3C|짙은에스프레소콩과또렷한금갈S봉합
cacao_bean|9D442F|572D25|D47742|2F4E65|E1A363|구릿빛콩팥절반,오렌지파쇄단면,페트롤깨진모서리
 guarana_seed|E47420|B34E16|F0D99D|262E40|4A4F66|선명주황껍질,짙은남색씨,크림가종피
baguette|D0A03F|8E5724|F1D899|374E68|E2B85B|황금긴껍질과크림칼집,소수의청남구움홈
croissant|B96923|7D431C|E9B45D|562C1F|DFA34D|진한캐러멜연속적층,밤색겹선
pretzel|8A451F|502C1C|D4A048|3B2920|E0B65B|짙은적갈매듭과골드소금점
bagel|B44954|6E2B3E|E6B290|492638|D96D67|베리로즈고리표면,버건디안쪽,따뜻한절단면
brioche|E0B327|AF7620|F3D46C|79521E|EDD37E|사프란노란두돔,골드주름
focaccia|69833E|3B5C2E|E2C17A|6B3822|ADAE52|올리브그린넓은판,갈색기공,황금속살
sourdough|77452B|452E25|DABB7D|1E4E61|AD753D|짙은구운통빵과넓은크림십자단면
naan|DFC98E|9D743F|EEE1B8|4C3423|BD9858|밝은밀반죽과큰차콜기포,허구의색띠없음
pita|C8943D|87551E|E3C47E|763F25|E0B064|진한오커주머니와두꺼운황금립
cinnamon_roll|A95C38|643625|D5A076|3C4F68|D57E4F|시나몬테라코타나선,짙은홈,크림겹면
scone|A96135|693B26|D5B47B|4F344A|C98A50|붉은갈색삼각겹과따뜻한속살
muffin|5A3C2F|322722|B58A55|6A2434|8E6043|초콜릿갈돔,짙은자주컵주름
ciabatta|BB955C|79582F|E4C994|334B5C|D2B070|낮은밀빛덩이와어두운블루큰기공
pumpernickel|332C2D|201E21|705841|946C2C|53484B|검은호밀사각빵,소수의황금낟알
injera|7E697B|4D4057|B6A293|343044|A28B9C|플럼회색테프막과짙은기공
lavash|B35730|72381F|DDAF6D|375940|D98746|토마토적갈얇은겹과크림접힘
 grissini|698644|3D592F|CDB46F|8E5E2C|92AC5E|세이지긴막대,짙은초록측면과깨색립
knackebrod|8D7954|51452F|C3AD7D|303C43|AF9359|회갈호밀바퀴,차콜압흔
simit|C57925|8A431B|E7B75A|4F2B20|F1CE81|구리주황꼬임과밝은참깨
pide|D58B28|96531D|D2B261|365C35|E6AF48|앰버배모양테두리,실제녹색소구획
english_muffin|D2BA8B|99703D|E5D2AA|4C3A2D|B98E54|따뜻한회밀원통과어두운찢긴기공
crumpet|D6A94A|98672B|E8CB83|6A2940|EDC46A|금빛구멍판,짙은버건디세로기공
arepa|E6C334|B58F20|F1DB7D|467143|EBCF59|선명옥수수레몬원반,올리브구움점
cornbread|DD9429|A65E1E|EBC15B|4C3C27|F2D67F|오렌지옥수수쐐기,따뜻한큰곡물층
mantou|D7B8B0|A57875|F1D9CF|825367|E8C4BC|흰찐빵을따뜻한로즈밀색으로해석,동일민트없음
fa_gao|D06E83|984254|EDB9BC|67354A|E69AA5|선명로즈찐쌀빵의네갈래와짙은핑크골
appam|E9E4CF|746A4F|F5EDD5|234B62|C9C7AA|상아레이스그릇,깊은청남밑테두리
idli|BDC9C6|687C7A|E4E7DB|3C6265|D5DBD2|스톤그린쌀원반과밝은부풀음
parotta|A67F37|655026|CFAD65|824F31|E4C48A|올리브밀나선층과따뜻한갈색홈
michetta|B95628|813C1E|E0AB62|403C29|D8773D|적동다섯갈래껍질과황금속살
bread_bowl|8E6535|523D28|CFB480|294D57|B48B4D|짙은통빵사발과명확한페트롤내벽
'''
_DATA=[[x.strip() for x in line.split('|')] for line in _ROWS.strip().splitlines()]
PALETTES={k:dict(zip(('body','shell','inner','seam','accent','basis'),rest)) for k,*rest in _DATA}
COLORS=MappingProxyType({k:'#'+v['body'] for k,v in PALETTES.items()})
_MARKER=(.12345,.54321,.23456)
def _rgb(v):return tuple((int(v[i:i+2],16)/255.)**2.2 for i in (0,2,4))
def _same(a,b):return max(abs(float(x)-float(y)) for x,y in zip(a,b))<2e-5

_DESSERTS='''
pancake|D69A31|8D4D20|F4D36C|643623|E7B249|황금팬케이크와버터층
crepe|CC7442|9A4329|F2C598|713731|D94743|구리빛얇은접힘과베리필링
mille_feuille|C28B32|8F5C26|F3D494|49372D|E3AC50|황동파삭층과바닐라크림
opera_cake|513426|2C2424|CBA774|713F31|A88346|짙은커피초콜릿과금빛층
swiss_roll|D85E72|993C55|F0D8B6|643047|EB9A99|로즈스펀지와밝은나선크림
baumkuchen|AA7B2B|674C25|E7BD68|463C25|D4A43E|올리브황금나이테의동심층
cheesecake|E5C729|A36E2A|F3E0A0|785B32|F4DB54|선명레몬치즈와비스킷받침
pavlova|F0EADF|A6B4CA|FFF2DF|626D87|CE374E|흰머랭둥지와진홍베리
panna_cotta|EBDCC3|A6C5C9|FFF1D9|7B304E|C33C68|바닐라푸딩과라즈베리소스
creme_brulee|C87C21|355A7B|EBC66E|6E3F23|E3A63A|호박색탄설탕과코발트라메킨
flan|D7932F|7D4225|F2C264|6F3122|E5B04C|캐러멜유약과노랑커스터드
lokum|D94D82|9D2D61|F1A8BE|672545|F5D9DC|진분홍터키젤리와분가루
halva|9DA648|677035|D6CB88|54472E|C5B75C|참깨피스타치오올리브결
marzipan|E66D31|A94727|E9B67C|5B7239|F5CA6A|살구색아몬드반죽의모서리
nougat|E8DDB9|A7824D|F7ECD0|63432B|71A044|아이보리누가와초록견과
mochi|B05283|74375F|E9AFCB|512C47|D77BA5|자주찹쌀껍질과팥속
 dorayaki|C47524|874623|E9B866|542E3E|DD9C3C|구리팬케이크와짙은자주팥
 tanghulu|DB302A|98252D|ED7450|3D622F|FFD05D|진홍유리설탕막과황금반사
sachertorte|59392D|33282B|99552C|20232E|C67A2B|짙은초콜릿과살구잼
 dobos_torte|C18824|734626|E8B851|472A25|EEC44C|호박캐러멜부채와초콜릿층
black_forest|44312E|27242A|F1DCD2|70263C|C92C44|흑초콜릿과흰크림빨간체리
 tiramisu|946C37|4F3A2B|E4C99B|352A25|C49A57|코코아커피층과마스카르포네
charlotte_cake|C85062|94374D|E7C79C|5B3543|EF8F8A|루비스폰지벽과베리중심
fraiser|D72B45|8F2639|F2D8A3|386D40|EE8B91|딸기빨강단면과피스타치오테두리
saint_honore|C39244|805221|EBD5A2|69422E|DCA755|구리슈껍질과바닐라나선
paris_brest|A9742B|73461F|CBA361|4C3527|E4BE6E|헤이즐프랄린고리와구운껍질
mont_blanc|784632|4D302B|C38E59|372839|E8CFA6|밤퓨레갈색가는실과흰중심
baked_alaska|F0D9A1|B97B33|DA795A|6F432B|F3E7C8|그을린흰머랭과산호아이스
trifle|B73767|71334F|F2C773|3F6843|EAD4AB|투명단층의베리와커스터드
clafoutis|A34750|67303C|D9AA5D|382F42|D77265|버건디체리와구운커스터드
far_breton|B77A31|744726|E7BC70|413443|D99A46|카라멜커스터드의짙은자두
rice_pudding|D4E0D4|8CA9A1|F1E8CA|597D72|E3C24D|백록쌀푸딩과레몬씨앗
semolina_halva|CB7B25|92531E|E8B64D|583C29|E5A33B|선명황토세몰리나와갈색견과
kulfi|74A648|3F7137|BBDD7B|8B3C50|D0DC94|초록피스타치오아이스바
 granita|C248A4|733386|ED92CE|3E3D86|EBB5E2|선명베리보라얼음결정
cassata|4A9973|2D6A54|F0D895|86334D|DD6F39|시칠리아초록마지팬과과일단면
malabi|EBDAD5|B5748E|F7E8DE|8F2E5C|D84479|백색밀크와진분홍장미시럽
'''
for line in _DESSERTS.strip().splitlines():
    key,*values=[x.strip() for x in line.split('|')]
    PALETTES[key]=dict(zip(('body','shell','inner','seam','accent','basis'),values))
COLORS=MappingProxyType({k:'#'+v['body'] for k,v in PALETTES.items()})
SEED_KEYS=tuple(x[0] for x in _DATA[:31])
BREAD_KEYS=tuple(x[0] for x in _DATA[31:])
DESSERT_KEYS=tuple(line.split('|')[0].strip() for line in _DESSERTS.strip().splitlines())

def _raw(spec):
    k=spec.key
    if k=='macadamia':
        # Three substantial hollow shell cups surround an intact spherical kernel.
        b=_Builder(_MARKER)
        b.ball((0,2,9),(12,12,12),_v2._linear('#F3E6C7'))
        for pos,scale in [((-19,-15,-4),(11,13,8)),((19,-12,-5),(10,12,8)),((0,24,-6),(11,9,7))]:
            _v2._shell(b,pos,*scale,_v2._linear('#845C35'),_v2._linear('#EAD5A4'))
        return b.finish()
    parts=_v3._composition(spec,_MARKER)
    if parts is not None:return parts
    parts=_v2._nuts(spec,_MARKER)
    if parts is not None:return parts
    mod=_v2._b02 if k in _v2._b02.SUBJECTS else _v2._old
    parts=mod.geometry(spec,_MARKER)
    # Preserve genuine v2 scoring, crumbs, pores, layers and topping geometry.
    if k in BREAD_KEYS:parts=_v2._bread_details(spec,_MARKER,parts)
    if k in DESSERT_KEYS:parts=_v2._dessert_details(spec,_MARKER,parts)
    return _v2._anatomical_accents(spec,_MARKER,parts)

def _role(spec,c,index):
    k=spec.key
    cream=_v2._linear('#EAD5A4');ochre=_v2._linear('#9A6C3B');ivory=_v2._linear('#F3E6C7');skin=_v2._linear('#A96A42')
    if k in {'hazelnut','sunflower_seed','cacao_bean','tonka_bean'}:
        p=_v3.PALETTES[k]
        for old,role in [('cool','shell'),('inner','inner'),('seam','seam'),('highlight','accent')]:
            if _same(c,_v3._rgb(p[old])):return role
        if _same(c,_v3._rgb(p['body'])):return 'body'
    if k=='macadamia':
        if _same(c,ivory):return 'body'
        if _same(c,cream):return 'inner'
        return 'shell'
    if k=='chestnut' and _same(c,cream):return 'shell'
    if k=='pistachio':
        if _same(c,_v2._linear('#9BA94A')):return 'body'
        if _same(c,ivory):return 'shell'
        if _same(c,_v2._linear('#915C74')):return 'seam'
    if k=='walnut' and _same(c,ochre):return 'shell'
    if k=='peanut' and _same(c,_v2._linear('#D9A08D')):return 'inner'
    if k=='cashew' and _same(c,tuple(x*.7 for x in _MARKER)):return 'seam'
    if k=='pecan':
        if _same(c,tuple(x*.48 for x in _MARKER)):return 'seam'
        if _same(c,tuple(x*1.12 for x in _MARKER)):return 'inner'
    if _same(c,_MARKER):return 'body'
    if _same(c,cream) or _same(c,ivory):return 'inner'
    if _same(c,ochre):return 'shell'
    if _same(c,skin):return 'seam'
    r,g,b=map(float,c)
    # Entire existing material parts, never triangles or position based patches.
    if g>r*1.16 and g>b*1.14:return 'accent'
    if max(c)<.16:return 'seam'
    if min(c)>.45:return 'inner'
    if r>.28 and g<r*.48:return 'accent'
    if r>g*1.35 and g>b*1.2:return 'shell'
    if r>.40 and g>.25 and b<.25:return 'shell'
    return 'inner'

def material_roles(spec):
    return [_role(spec,c,j) for j,(mesh,c,m,r) in enumerate(_raw(spec))]

def geometry(spec,color,base_parts):
    if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
    out=[];p=PALETTES[spec.key]
    for j,(mesh,c,m,r) in enumerate(_raw(spec)):
        role=_role(spec,c,j)
        out.append((mesh,_rgb(p[role]),0.,.48 if role=='accent' and spec.key in DESSERT_KEYS else .79))
    return _v2._copy_pose(out,_v2._POSE.get(spec.key,(.05,.17,-.13)),relief=.025)

INTEGRATION={'candidate_only':True,'keys':list(PALETTES),'no_triangle_splitting':True,'live_modules_changed':False,'remaining_global_scope_incomplete':True,'dispatch':'Place before botanical_color46, pass raw base geometry; geometry creates semantic v2 details internally.'}

# Material-specific overrides: these are complete authored mesh parts already
# present in each recipe, not selections of triangles by screen position.
_BASE_ROLE=_role
_PRIMARY_WHITE={'mantou','cheesecake','pavlova','panna_cotta','nougat','mochi','malabi'}
_BROWN_SPONGE={'opera_cake','sachertorte','dobos_torte','black_forest','tiramisu','fraiser','cassata'}
def _role(spec,c,index):
    k=spec.key
    if k=='crepe':return 'body' if index==0 else 'seam'
    if k in _PRIMARY_WHITE and (_same(c,(.82,.8,.7)) or _same(c,(.82,.8,.66))):return 'body'
    if k in _BROWN_SPONGE and (_same(c,(.3,.17,.075)) or _same(c,(.32,.16,.055))):return 'body'
    if k=='granita':return 'body' if _same(c,(.82,.8,.7)) else 'shell'
    if k in {'rice_pudding','malabi'} and _same(c,(.59,.63,.58)):return 'shell'
    if k=='trifle' and _same(c,(.49,.58,.56)):return 'shell'
    if k=='tanghulu' and float(c[0])>float(c[1])*2:return 'body'
    return _BASE_ROLE(spec,c,index)
_BASE_RAW=_raw
def _raw(spec):
    parts=_BASE_RAW(spec)
    if spec.key=='crepe':
        # Existing recipe was one plain triangular sheet. Actual browned folded
        # rims make its layers readable without inventing a second object.
        import numpy as np
        b=_Builder(_MARKER)
        v=parts[0][0][0];xyz=v[:,:3];lo=xyz.min(0);hi=xyz.max(0)
        for f in (.25,.6,.86):
            y=lo[1]+(hi[1]-lo[1])*f
            b.tube([(lo[0]*.6,y,hi[2]+.3),((lo[0]+hi[0])*.3,y+.5,hi[2]+.5),(hi[0]*.45,y+1,hi[2]+.3)],.32,(.1,.07,.04))
        parts=parts+b.finish()
    return parts
