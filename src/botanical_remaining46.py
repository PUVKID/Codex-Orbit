"""Second v4 candidate: vegetables and small pastries, separate from live art.
Own palette families apply to genuine material parts. No random colors or
triangle patches. The leek/scallion/celery/fennel quartet is rebuilt separately.
"""
import math
from types import MappingProxyType
import botanical_visual46 as _v2
from decade_botanical_b02_46 import _Builder
_MARKER=(.12345,.54321,.23456)
def _rgb(h):return _v2._linear('#'+h)
def _same(a,b):return max(abs(float(x)-float(y)) for x,y in zip(a,b))<2e-5
_ROWS='''
carrot|E38216|9B4E16|F4B43F|456925|287145|황금주황뿌리와청록깃잎
radish|DDE1DD|8E9EAF|F1E9C5|707C9F|4C8C74|펄회백껍질과옅은레몬단면
beetroot|AA224B|6B2444|E74D68|58233F|56815B|진홍동심단면과버건디껍질
turnip|B98BC8|745185|F1DDB9|604260|669759|라일락어깨와크림절단면
sweet_potato|AA3B72|6F294F|EBAB34|72264B|E9CF55|자주껍질과짙은황금단면
potato|CDA544|8C662B|F2D272|745232|BD7F35|황동껍질과밝은레몬속
cassava|75523B|403A37|E6D8AD|A77446|6B8F78|거친초콜릿껍질과아이보리섬유
 taro|957892|634665|D7BDCE|673B66|BBC48E|자주회색껍질과보라점단면
 ginger_root|D6B170|947142|F1D48F|93643B|DCA254|매듭황토뿌리와황금절단면
 turmeric|E98014|AA4D17|F6B926|8E3F25|D9A43B|짙은감귤색근경과레몬속
lotus_root|D9B892|9B7A58|EEDCB7|557B80|B0A980|황토연근의청회색천공내벽
burdock|82603D|453D32|D7BD7D|62462E|A6844E|짙은나무껍질과가느다란황금속
onion|D2A526|8D6B28|F4E1A2|89613B|709454|황금종이껍질과연한겹층
shallot|B44970|75344E|F0BDCB|843B70|64916D|진로즈구근과자주동심층
 garlic|D6D1E2|8D7C9D|EEE5CE|9C5A7F|A7B992|라벤더종이막과상아쪽
leek|397C92|245565|E5D6B7|9D8250|6EAA77|하나의청록납작잎부채와아이보리잎집
scallion|8CBA3F|3F7C37|E9E0AD|765B86|B3D064|연두속빈잎의교차사선과흰관단면
asparagus|497D42|315B39|ABD07A|87516C|78A157|올리브줄기와자주비늘촉
celery|3F9C73|276C5C|A8CB8F|456C55|75B396|청록넓은U형잎자루횡단면과한갈래잎
fennel_bulb|C8D3B4|7F9B83|E8E6B7|466F71|4D8C81|납작한단구와수평겹잎의청회색경계
broccoli|286E49|184937|6CA66D|234C3F|74B64F|짙은청록수관과선명연두줄기
cauliflower|E4DEC5|94A57D|FFF0D2|657C68|387C60|크림꽃송이와푸른잎받침
romanesco|B4CE36|729432|D8E86A|476E48|83B648|레몬초록프랙털과푸른기부
artichoke|759356|3E6455|C3BD86|785078|A7AD63|회녹포엽과자주끝
brussels_sprout|88B367|4E7D52|CCE09C|44654D|B1D077|연두구의짙은접힌잎맥
cabbage|A8C6D3|637E9B|D9E1D8|697EAA|86B099|청백겹잎과남색잎맥
napa_cabbage|C6CF5C|6D9B45|EEE8B9|5C895D|A8BF44|레몬잎가장자리와백색굵은중륵
bok_choy|3D8C80|25665E|DFE5C6|738B65|76B6A0|청록숟가락잎과밝은부채잎집
kale|315F72|263E59|648F95|6B467E|50887F|먹청색주름잎과보라맥
spinach|397D35|245B2D|80B450|354B37|A1C65A|선명녹색화살잎과레몬맥
okra|6DA551|3D713F|D8D486|796941|A5C167|초록별각깍지와레몬씨단면
cucumber|237C6D|17534C|B8D6A0|527965|74B49B|청록사마귀껍질과연두씨방
zucchini|AAC63E|637F31|E1E2A0|47795B|D0D857|황록줄무늬원통과크림별단면
 eggplant|542E79|352849|D8C69B|8D5B97|418653|깊은보라광택과녹색꽃받침
bell_pepper|D4B819|8E6C1C|EBDD75|467545|E7D44C|선명노랑세갈래껍질과초록태좌
chili|C82C39|7F2434|ED7351|275D44|EBA138|진홍구부러진꼬투리와청록꼭지
peas|4DA485|2B6B60|C2D869|3A785D|88C392|청록열린포드와연두구형씨
broad_bean|9C9A35|676A2D|D5C984|60583F|BDB957|황올리브굵은포드와황금콩
corn_cob|E3BE21|A67524|F5D777|58783C|72A656|선명노랑낟알과짙은녹색포엽
bitter_melon|4C9254|2C694A|D7C587|8A6742|92B15B|청록혹껍질과황금속막
chayote|99BB91|527F75|DADEB0|427B79|BDD4A5|연한옥색주름과청록봉합
waffle|CB822A|875021|E6B56F|6B3928|D99A40|구리격자와짙은카라멜홈
cannoli|B25C32|753D29|E9D9B4|53372F|57944F|붉은갈색관과아이보리속
churro|D29423|935D1B|E7BD57|653E26|B98033|황금별각과계피홈
macaron|D83F72|97304F|EFB596|682E50|F1738D|진분홍두껍질과살구필링
madeleine|DFB735|A47426|F0D68A|8D6026|DB9F32|레몬조개등과구운골
financier|8C7135|5F4A27|D4B774|475D3A|91A04D|피스타치오황토사각과갈색모서리
cupcake|6550A1|43336F|DBC9DF|975431|BD79BE|보라컵과라벤더크림나선
cream_puff|BE8141|805028|EDCF9C|5C382B|DBAA61|구리슈껍질과바닐라폭
 eclair|563A32|322B29|D6B77F|713E30|9E5B3A|다크초콜릿긴유약과커스터드
baklava|C69D30|866522|E6CF7A|475F31|7D9B43|황금박층과녹색견과
meringue|D4E4E2|86A9B4|F3EBDA|698599|ACCAD0|아이스청백봉우리와진한접힘
hotteok|BE7730|784925|E4B66D|694130|9C5730|구리팬구이원반과흑설탕단면
bungeoppang|CBA248|8A612E|E7C482|583546|B27F39|호박물고기비늘과자주팥
sfogliatella|D48C32|915823|F1CB86|6E432B|DEA54B|주황조개층과황금안벽
palmiers|A64D2F|70382C|DD9661|58372E|CA6E43|계피적갈두나선
kouign_amann|AF7320|76471E|E9B955|593A23|CE952E|깊은황동캐러멜접힘
canele|653224|3F2825|DAAE68|2A292A|A2632C|짙은마호가니골기둥과노랑속
pastel_de_nata|DCB225|9B6B25|F2D16B|6C392A|E9C24B|레몬커스터드와탄설탕점
linzer_cookie|C84E66|883343|E1AF77|673440|EC8994|루비잼별창과구리쿠키
stroopwafel|A97628|6C4A23|D1A358|533D28|D3AD5E|황올리브얇은격자와시럽층
florentine|BB623B|763F2D|D9A867|3D3432|E49753|오렌지견과레이스와초콜릿등
biscotti|C9AB63|8A713D|E4CF9A|67462D|75944C|회황토비스킷의녹색견과단면
 tuille|E4C275|AD8A4F|F1DEAB|96724A|D9A45C|금빛얇은휘어진막
ladyfinger|D8BB70|9A8148|EEE0AA|A16F43|E4CB91|담황설탕손가락과구운밑면
amaretti|AD7545|754D35|D8B587|5E3E30|C38F5B|밤갈색갈라진반구와아몬드속
polvoron|E6D5B3|AF9875|F3E6CC|99836E|D1B18B|밀크분말원통과다져진모서리
shortbread|D8BB38|977D2A|EDDA85|7E6330|E6C95E|황금직사각의찍힌구멍
 galette_bretonne|B64C31|793B2A|E8B070|593A2F|D77B43|적동원반의사선칼집
fortune_cookie|C39C48|826231|E8CA80|6D4E30|E1B866|황토접힌주머니와금빛입구
cigarette_cookie|D6C0A0|9F8264|EEE0C3|574039|BD784B|밀백색얇은관과초콜릿끝
jammie_wheel|E35F32|9D3D29|F1C77A|7D263F|C62E51|산호비스킷과진홍잼중심
rock_cake|8D6656|5E423F|CCAA8A|4B3540|B6816E|회갈색돌기과자의자주건포도
'''
PALETTES={}
for line in _ROWS.strip().splitlines():
 k,*v=[x.strip() for x in line.split('|')];PALETTES[k]=dict(zip(('body','shell','inner','seam','accent','basis'),v))
COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})

def _stalk(spec):
 k=spec.key;p=PALETTES[k];b=_Builder(_rgb(p['body']));inner=_rgb(p['inner']);accent=_rgb(p['accent']);seam=_rgb(p['seam'])
 if k=='leek':
  # One thick leaf sheath, not a bundle of five identical scallion rods.
  b.profile([(0,-30),(5,-30),(6,-13),(5,8),(0,9)],color=inner,scale=(1,1,.8))
  for j in range(7):
   a=(j-3)*.25;b.blade((0,2,j*.25),a,4.5,36,_rgb(p['body']) if j%2 else accent,7)
  for j in range(8):b.tube([((j-3.5)*.8,-30,0),((j-3.5)*1.3,-35,1),((j-3.5)*1.6,-38,1)],.22,seam)
 elif k=='scallion':
  # Three long hollow leaves crossed diagonally; front facing cut tube ends.
  for j,(x,y,a) in enumerate([(-10,-8,-.40),(4,-1,.30),(15,7,.60)]):
   b.tube([(x-8,-27+y,0),(x-1,-3+y,0)],2,inner)
   b.tube([(x-1,-3+y,0),(x+8*a,18+y,1),(x+18*a,31+y,2)],1.7,_rgb(p['body']))
   b.ring((x+18*a,31+y,2),1.7,.4,seam,axis='z')
 elif k=='celery':
  # One broad rib with a real open U-shaped transverse cross section.
  for j in range(8):
   a=j*math.pi/7;x=8*math.cos(a);z=5*math.sin(a)
   b.tube([(x,-30,z),(x*1.1,-4,z),(x*1.3,14,z*.7)],1.3,_rgb(p['body']) if j%2 else accent)
  b.tube([(0,8,0),(6,21,0),(17,30,0)],1.3,seam)
  for j in range(5):b.blade((6+j*2,19+j*2,2),-.9+j*.32,4,10,accent,2,notches=2)
  b.tube([(8*math.cos(a),-30,5*math.sin(a)) for a in [j*math.pi/30 for j in range(31)]],1,inner)
 elif k=='fennel_bulb':
  # Fan-shaped, flattened layered bulb with a single branching frond spray.
  for j in range(7):
   x=(j-3)*4;b.ball((x,-9+abs(j-3)*2,0),(6,17-abs(j-3)*2,5),inner if j%2 else _rgb(p['body']))
   b.tube([(x,-21,5),(x*1.15,-7,6),(x*.65,7,4)],.32,seam)
  for j in range(3):
   b.tube([(0,5,0),((j-1)*8,17,0),((j-1)*14,27,0)],.7,accent)
   for q in range(6):b.tube([((j-1)*8,15+q*2,0),((j-1)*8+(-1)**q*7,19+q*2,0)],.22,accent)
 else:return None
 return b.finish()

def _raw(spec):
 p=_stalk(spec)
 if p is not None:return p
 mod=_v2._b02 if spec.key in _v2._b02.SUBJECTS else _v2._old
 return _v2.geometry(spec,_MARKER,mod.geometry(spec,_MARKER))
def _role(spec,c):
 p=PALETTES[spec.key]
 if spec.key in {'leek','scallion','celery','fennel_bulb'}:
  for role in ('body','shell','inner','seam','accent'):
   if _same(c,_rgb(p[role])):return role
 if _same(c,_MARKER):return 'body'
 r,g,bl=map(float,c)
 if g>r*1.15 and g>bl*1.1:return 'accent'
 if max(c)<.13:return 'seam'
 if min(c)>.48:return 'inner'
 if r>.25 and g<r*.48:return 'accent'
 if r>g*1.3 and g>bl*1.2:return 'shell'
 return 'inner'
def geometry(spec,color,base_parts):
 if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
 p=PALETTES[spec.key];parts=[]
 for mesh,c,m,r in _raw(spec):parts.append((mesh,_rgb(p[_role(spec,c)]),m,r))
 return parts
INTEGRATION={'candidate_only':True,'live_modules_changed':False,'no_triangle_splitting':True,'global_scope_complete':False,'rebuilt':['leek','scallion','celery','fennel_bulb']}

# Parent's GPU review follow-up: same identities, new representative structures.
import botanical_parts46 as _first99
for _k in ('appam','idli','swiss_roll','hazelnut'):
 _p=_first99.PALETTES[_k].copy();_p['basis']+=';실제GPU후속조형보완';PALETTES[_k]=_p
COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
_BASE_RAW=_raw

def _review_rebuild(spec):
 k=spec.key;p=PALETTES[k];b=_Builder(_rgb(p['body']));body=_rgb(p['body']);inside=_rgb(p['inner']);seam=_rgb(p['seam']);accent=_rgb(p['accent'])
 if k=='appam':
  # A thin, genuinely deep concave bowl pancake; center disk remains recessed.
  b.profile([(0,-14),(6,-14),(14,-11),(21,-4),(27,8),(29,16),(28,17),(25,8),(19,-3),(12,-9),(0,-10)],color=body)
  b.ball((0,-9,0),(12,1.1,12),inside)
  for j in range(46):
   a=j*2.399;r=18+8*(j%5)/5;y=-5+(r-18)*2.4
   b.ball((r*math.cos(a),y,r*math.sin(a)),(.55,.4,.55),seam)
  return b.finish(.65)
 if k=='idli':
  # Three small porous domed rice cakes overlap along a visible diagonal.
  for x,y,z in [(-15,-13,0),(10,-1,-4),(-5,17,3)]:
   b.ball((x,y,z),(15,11,5),body);b.ring((x,y,z+1),12,.45,seam,axis='z')
   for j in range(9):
    a=j*2.399;r=10*math.sqrt(j/9);b.ball((x+r*math.cos(a),y+r*math.sin(a),z+4.7),(.55,.6,.25),inside)
  return b.finish()
 if k=='swiss_roll':
  # Horizontal cylindrical sponge whose front cross section actually shows its spiral.
  b.profile([(0,-20),(15,-20),(16,-17),(16,15),(14,18),(0,18)],color=body)
  parts=b.finish(math.pi/2);b=_Builder(body)
  b.ball((0,18,0),(14,1,14),inside)
  pts=[]
  for j in range(260):
   t=j/259*math.pi*6;r=1+12*j/259;pts.append((r*math.cos(t),19,r*math.sin(t)))
  b.tube(pts,1.05,seam)
  return _v2._copy_pose(parts+b.finish(math.pi/2),(.03,-.25,.23))
 if k=='hazelnut':
  # Small nut exposed above a large ragged star-like involucre, unlike chestnut.
  b.profile([(0,-19),(11,-18),(15,-5),(12,14),(0,23)],color=body,scale=(1,1,.85))
  for j in range(9):
   a=j*math.tau/9;b.blade((0,-12,-1),a,7,32,accent,9,notches=4)
   b.tube([(0,-12,3),(-19*math.sin(a),-12+19*math.cos(a),6)],.45,seam)
  return b.finish()
 return None

def _raw(spec):
 if spec.key in {'appam','idli','swiss_roll','hazelnut'}:return _review_rebuild(spec)
 return _BASE_RAW(spec)
_BASE_ROLE=_role

def _role(spec,c):
 if spec.key in {'appam','idli','swiss_roll','hazelnut'}:
  for r in ('body','shell','inner','seam','accent'):
   if _same(c,_rgb(PALETTES[spec.key][r])):return r
 return _BASE_ROLE(spec,c)

# Entire physical part classification makes ridges, a wafer's folded seam,
# small leaf petioles or individual cereal pores distinct from broad surfaces.
_SINGLE_STRUCTURE={'lotus_root','asparagus','broccoli','artichoke','cabbage','kale','spinach','waffle','churro','meringue','sfogliatella','palmiers','kouign_amann','fortune_cookie'}
def geometry(spec,color,base_parts):
 if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
 import numpy as np
 p=PALETTES[spec.key];parts=[];raw=_raw(spec)
 sizes=[float(np.prod(np.maximum(v[:,:3].max(0)-v[:,:3].min(0),.01))) for (v,ix),c,m,r in raw]
 largest=max(sizes)
 for j,(mesh,c,m,r) in enumerate(raw):
  role=_role(spec,c)
  if spec.key in _SINGLE_STRUCTURE:
   v,ix=mesh;extent=v[:,:3].max(0)-v[:,:3].min(0)
   if spec.key=='lotus_root':role='body' if j==0 else 'seam'
   elif spec.key=='waffle':role='body' if j==0 else 'shell'
   elif spec.key=='fortune_cookie':role='body' if j<2 else 'seam'
   elif sizes[j]<largest*.12:role='seam'
   elif max(extent)>min(extent)*7:role='shell'
   else:role='body'
  parts.append((mesh,_rgb(p[role]),m,r))
 return parts

_PRE_FINISH=geometry
def geometry(spec,color,base_parts):
 parts=_PRE_FINISH(spec,color,base_parts)
 if spec.key not in {'broccoli','artichoke','cabbage','churro','palmiers'}:return parts
 import numpy as np
 p=PALETTES[spec.key];b=_Builder(_rgb(p['body']));seam=_rgb(p['seam']);inner=_rgb(p['inner'])
 if spec.key=='broccoli':
  # Exposed stalk cross-section at its existing cut base.
  b.ball((0,-28,0),(5,1,5),inner)
  for j in range(5):a=j*math.tau/5;b.tube([(0,-29,0),(4*math.cos(a),-29,4*math.sin(a))],.3,seam)
 elif spec.key in {'artichoke','cabbage'}:
  # Existing outer broad leaves and small inner heart are distinct real parts.
  reassigned=[]
  for (v,ix),c,m,r in parts:
   center=v[:,:3].mean(0);span=np.ptp(v[:,:3],axis=0)
   role='shell' if spec.key=='cabbage' and max(span)>26 else 'accent' if spec.key=='artichoke' and center[1]>12 else 'body'
   reassigned.append(((v,ix),_rgb(p[role]),m,r))
  parts=reassigned
  if spec.key=='cabbage':b.tube([(0,-25,0),(0,-15,0)],3.2,inner)
 elif spec.key=='churro':
  # A single narrow strip of adhered sugar grains follows a real fried ridge.
  for j in range(19):b.ball((4,-27+j*3,3),(.65,.7,.55),inner)
 else:
  # Caramelized central cleft where the two pastry scrolls meet.
  b.tube([(0,-5,z) for z in np.linspace(-19,19,40)],.65,seam)
 return parts+b.finish()
INTEGRATION['rebuilt']=['leek','scallion','celery','fennel_bulb','appam','idli','swiss_roll','hazelnut']
INTEGRATION['new_keys']=73
INTEGRATION['previously_reviewed_followups']=4
