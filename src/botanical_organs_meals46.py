"""V4 third review candidate: plant organs, remaining seeds and savory foods.
Named material palettes and whole anatomical parts; no triangle patch painter.
"""
import math
from types import MappingProxyType
import botanical_visual46 as _v2
from decade_botanical_b02_46 import _Builder
_MARKER=(.12345,.54321,.23456)
def _rgb(h):return _v2._linear('#'+h)
def _same(a,b):return max(abs(float(x)-float(y)) for x,y in zip(a,b))<2e-5
_ROWS='''
pitcher_plant|B74C68|68384F|DAA668|553848|639B63|진홍포충통과황금안벽
sundew|9D4869|642D59|D498BE|663046|74A34F|로즈점액촉수와초록잎
venus_flytrap|509E49|2D713F|D66B76|7B3B55|B6CB55|초록턱과진분홍포충면
balloon_milkweed|B9CF71|6E9A5D|E5DCA8|8E637B|699A73|연두풍선과자주봉합
venus_slipper_fern|2E816D|205752|9CB684|325A63|68AC8B|청록갈래잎과녹백맥
staghorn_fern|618B9E|3C6175|BDCEBA|586A77|829D70|청회색사슴뿔엽과갈색받침
horsetail|719C38|46682C|BED86B|7D5344|91B14B|올리브마디와금색절간
cycad_cone|B77234|77492B|D4B965|604334|7A9A54|적동큰포자구과와황금비늘
pine_cone|7B4E35|493A31|BB8B50|44302C|9C6B45|짙은목재비늘과호박절단
cotton_boll|E6DCCA|927B60|FAF0DB|745242|56896A|흰목화솜과갈색열린방
wheat_ear|D9B12A|956B26|F0D36F|6F7043|A6B25D|황금이삭과올리브까락
barley_ear|A0B76C|5B8B67|D8D7A0|577B8C|75A99F|청록까락과연두낟알
rice_panicle|C69C57|8D6541|EAD3A6|687B67|B58277|로즈황토늘어진낟알
sorghum|A33D4A|6A293C|DE9853|543F3D|759653|적갈구형곡립의밀집송이
millet|B9AD35|78742D|E0CE76|5D6E47|A2B75A|레몬올리브구슬곡식
foxtail_grass|8B6E9D|5E4D78|C1A0BF|526C67|91A875|자주회색털꼬리와청록줄기
cattail|965333|5D382B|CB9A61|415D4A|64915F|적갈곤봉과올리브긴잎
papyrus|398D88|225E64|9FC5AC|4E6775|64B99B|터키색산형가지와밝은끝
lotus_seedpod|8A9A4D|536C40|C6BA78|59665F|A6B174|청올리브벌집씨방
poppy_seedpod|7D9EA7|516879|BAC9BE|8A5B79|A7B997|청회색구와자주왕관
maple_samara|CA774F|844834|E8B87E|714F37|B9A64F|구리쌍날개와금빛씨
sycamore_ball|9E694A|654337|CE9C6D|54424C|B5884A|적갈씨구의자주홈
aloe_vera|449780|2B685F|AAD1AE|7A5872|78B6A0|옥색육질창잎과로즈가시
agave|4F7B9B|33516E|A8BCC6|97614C|759EAE|은청색긴창과구리끝
 echeveria|B488B0|755D84|E0BBCB|78526E|86B49E|로즈보라로제트와연두중심
haworthia|346951|244C40|C6DDC3|485D6E|74A68E|깊은녹색삼각잎과흰띠
lithops|B6A17C|7C6F58|D2C9A4|65475D|A97B87|모래색쌍둥이몸과자주균열
saguaro|41856A|2C5C55|8AB994|826A43|709E80|청녹기둥과황동능선
barrel_cactus|BDCB43|7B963A|E2DC7E|AA7445|D5AD55|황록구와적동가시
prickly_pear|729E91|446F73|B7D0AD|B25C78|8FB693|청록납작패드와로즈가시
fishbone_cactus|55975E|326A50|A3C77C|687A58|7EB08B|비취지그재그잎과황록중륵
rhipsalis|82B643|4F8A3C|C8D771|726542|9CC05A|연두가는연결절간
baseball_plant|9092B8|5D628C|C4C4C8|955A7B|9FB5A0|라벤더둥근능선과로즈봉합
pony_tail_palm|A87C4F|71513B|D1B78B|5B6046|5C9478|구리팽대줄기와청록실잎
 air_plant|89B8C1|587E99|D4DFD5|9D7BA2|AED0C6|은하늘방사잎과로즈기부
spanish_moss|A2B5AB|687D82|D5DCCC|85728B|B9C3AD|은녹늘어진실과청회그늘
resurrection_plant|B08254|79563F|D4B278|5C6853|6F9B68|적갈말린볼과연두새순
clubmoss|66A165|3A704F|ADD395|546C4D|8FBE76|비취작은비늘가지
quillwort|548D9E|365F7F|A6C4C8|71678B|80ACA9|청색송곳잎과보라기부
welwitschia|809876|506F63|BBBC8E|866A5A|94B18C|회녹두띠잎과황토목질관
baobab_pod|A8623B|72432D|E1C69A|57483E|C68C58|적동털열매와흰섬유속
kapok_pod|8C7741|5D542E|E4DCC1|514637|B8A66C|올리브긴껍질과백색솜
sweetgum_ball|9C5265|683A4E|C7928C|543A4B|BE7B77|자주단단한가시공
 eucalyptus_capsule|76949C|4B657B|B8C2B3|7F5C72|8EAE9F|청회색나무컵과로즈개구
 acacia_pod|B16C41|75452D|DFC17A|6E3D3E|759452|구리마디포드와황금씨
wisteria_pod|A39DB4|6D6887|D1C6BA|6D4A67|98AD8D|연보라벨벳포드와자주봉합
hakea_pod|7D5942|503C35|C19965|65444C|9E7B55|짙은나무쌍입과황금내벽
banksia_cone|B48E3E|78602D|D4BF80|5E4C40|9FA65E|황동눈구멍구과와검은틈
sycamore_seed|CB9358|8B613B|E8C593|715946|B5A67B|구리긴단날개와황토씨
ash_samara|6E9C82|456B64|BDCCA7|7A6A51|99BA89|옥색가느다란날개와황금씨
elm_samara|B7C342|7E922E|DFDC8B|756447|9BAA57|레몬원형날개와짙은씨중심
bladder_senna|D09282|8F626B|E7C0A2|6E4D66|A3AE6D|로즈부푼막과자주봉합
cardamom_pod|6FA44D|3E743D|C4CC8D|5E453E|A3BD66|초록세능선과검은작은씨
star_anise|A34F36|703329|D19754|462E2C|CC7944|적갈여덟방별과황금씨
sacha_inchi|4C8985|2F5F64|CBBF80|756344|94B4A1|청록별꼬투리와황동알
moringa_seed|D4C7A4|A18F6F|EEE1B9|6F624C|BCB585|상아세종이날개와갈색심
quinoa_panicle|C04B77|83345C|ED9EAF|536550|A7AF57|진로즈가지와레몬알
buckwheat_seed|62506B|413C50|B8A879|7D5C46|9A7E88|먹보라삼각씨와황토능선
pomegranate_aril|C9234E|7F253E|EC6584|552D47|F2C4A3|루비투명씨와로즈핵
rice_grain|E2DCC4|8A9FAD|F6EBD3|8291A4|C4B66E|백금쌀과청회색배아홈
barley_grain|C3A34C|7A6C37|E5D19B|6D584B|A9B37C|황토곡립과올리브능선
maize_kernel|EBB524|A16E21|F3D45C|886231|D88728|선명옥수수황금과호박배아
rice_ball|E4DED0|7E9690|F8EBD1|283F43|59966E|백미삼각과먹청김
sushi_nigiri|C7734A|814A36|ECE0BF|A0433A|5B8E64|연어코랄편과아이보리쌀
maki_roll|2F6D63|214B48|E7DDAD|273B43|C7474D|깊은청록김과노랑쌀빨간속
kimbap|484B67|2D354F|ECE0B0|223B40|DD9A2C|남청김과황금단무지
bibimbap|A25A3D|683B32|DCD3B4|385D78|BB333E|테라코타사발과색채나물
 tteokbokki|D3382A|8B2E28|F0B674|543C32|54825B|주홍소스와밝은떡
mandu|D5D4B4|8C9D88|EEE1BA|6B786E|628D7C|녹백주름반달과청록봉합
baozi|E1CBD7|9A7E97|F1E0CC|7A5577|B998AB|연한로즈흰반죽과보라꼭지주름
siu_mai|E0B52C|9B7826|F3D36D|8D3C49|CA6570|노랑꽃컵과로즈속
zongzi|326E50|234C3F|D2CE92|B59150|72965A|짙은잎삼각과황금묶음
spring_roll|B99B43|80692E|DFCC88|685035|849E58|올리브황토얇은관과볶은끝
samosa|D0922C|8F5D23|EBC274|70502C|B5A04A|호박각뿔과황금봉합
empanada|C77337|84472D|E5AB67|633B32|D99354|구리반달과찝은어깨
pizza_slice|D7A22B|8D6226|F0C86F|87422D|CD353C|황금삼각치즈와빨간토마토
 taco|E0C133|9A7B27|F0D77A|376C58|C74B3B|레몬접힘과청록속채소
burrito|BCB79A|81816C|E7D6AB|4A685C|BC533F|회밀색또띠아와루비단면
falafel|819B3A|526B30|C1BE6A|526148|A5B64A|올리브튀김과초록속
hummus|C9AD7B|8C774F|E9D2A1|796341|AE7244|병아리콩크림과파프리카홈
couscous|DBBF67|94783C|EBDC9D|726548|A2A267|밝은노랑알곡과올리브그릇
paella|DB9B24|926126|F1CA60|2D5B6B|7DA53E|사프란밥과남청팬
ramen|B33932|7C292D|ECC66F|2F3647|659B50|진홍라멘그릇과금색국물
pho|348C88|215C64|D7DDB5|35666B|A1C363|터키색넓은접시와하얀납작면
udon|4B4D92|313366|EEE0B7|6B3A3B|D69431|남보라각진우동그릇과굵은면
pad_thai|CB8A32|89562B|E8C275|754631|A0B452|호박볶음면과레몬땅콩
bibim_noodles|B82D4F|792940|E16A72|376467|80AC59|루비비빔소스와청록그릇
korean_pancake_scallion|67A555|3C7441|D7C46F|715E37|94C869|녹색파전과황금바삭테두리
japchae|87503D|5A3731|C48A62|4E705B|D3783D|붉은갈색투명당면과초록줄기
risotto|D8C681|929763|EEE0AA|4D7E7C|B8A75A|레몬크림밥과청록사발
arancini|D87924|964519|F3BA58|79392A|DCA43C|오렌지튀김구와황금쌀단면
omurice|E3B92A|9D7821|F2D573|9C353D|D14A3D|선명노랑달걀돔과진홍케첩
jumeok_bap_cylinder|B1B894|768773|E0DDAD|345D55|D29149|회녹쌀원통과김띠
congee|DDD7D2|8BA5AD|F2E7CF|5E7F8F|87A775|청백죽과회청도자기
polenta|E9C22E|A78326|F3DC77|8E6236|D7A13E|레몬옥수수원뿔대와황금면
 tabouleh|409165|29694F|ACCB87|835B42|C24B52|초록잘게썬허브와붉은토마토
biryani|C28C39|815C2D|E4B854|693C56|A58E52|황금향신밥과자주그릇
nasi_tumpeng|C8B42A|8B7723|E6D46A|4D6E50|DF9645|레몬밥원뿔과초록받침
soba|9B8878|665F59|CCBFA6|3C5967|75A689|회갈메밀면과남청접시
naengmyeon|7F9DAF|536E89|D2D8C5|81596C|B6AA66|청회차가운그릇과자주메밀면
kalguksu|D4C6A1|7D9F9F|EEE0BB|466F77|77A372|밀백칼면과청옥그릇
jajangmyeon|463833|292A2E|B69967|5A3E41|6DAD72|흑갈짜장과비취오이
laksa|D66B28|964122|EEAA54|5A3545|8AA65E|선명주황코코넛국물과자주소스
bun_cha|A7794B|704D37|DFCAA4|42796A|A3BC6A|구리구운고기와청록허브
pierogi|C8BFAD|8D837A|E9DAC0|707F78|BA8A51|회밀색반달과황금구움점
khinkali|E3D6C2|9A8F89|F1E2CD|686B78|B39B86|백밀주름주머니와청회꼭지
manti|D2C0A4|8D7B67|EADAC0|864945|C37B63|황토작은꽃주름과로즈소스
pelmeni|C8D2C0|819784|E7E6C7|5F8477|A6B89A|연녹백작은고리와초록허브
chebureki|BC6B31|7B4527|E4AD62|5D3B2F|D18E4C|적동큰반달과짙은튀김점
kibbeh|915B37|5D3D2D|BF8D54|44382F|7A9854|짙은호두색방추와초록허브
borek|D5A047|926D30|E9CC89|74593C|A19C5C|황금긴말이의파삭한층
spanakopita|9BA341|667A35|D2CA79|446D47|B8B85B|올리브삼각반죽과초록시금치
quiche|C58F43|855C2C|E5C276|714B35|A7A45B|황동타르트와노랑커스터드
calzone|B47B42|7A512E|DDAD72|704631|C89556|갈색접힌돔과밀가루칼집
'''
PALETTES={}
for line in _ROWS.strip().splitlines():
 k,*v=[x.strip() for x in line.split('|')];PALETTES[k]=dict(zip(('body','shell','inner','seam','accent','basis'),v))
COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})

def _grain(spec):
 import numpy as np
 k=spec.key
 if k not in {'wheat_ear','barley_ear','rice_panicle','sorghum','millet','foxtail_grass'}:return None
 p=PALETTES[k];b=_Builder(_rgb(p['body']));body=_rgb(p['body']);shell=_rgb(p['shell']);inner=_rgb(p['inner']);accent=_rgb(p['accent'])
 if k=='wheat_ear':
  # Two diagonally opposed compact ears; paired large wheat kernels.
  for x,off,sign in [(-12,-7,-1),(13,8,1)]:
   b.tube([(x+sign*y*.18,y+off,0) for y in np.linspace(-31,27,35)],.7,accent)
   for j in range(8):
    y=-8+j*4
    for ss in (-1,1):
     xx=x+sign*y*.18+ss*3;b.ball((xx,y+off,0),(2.8,4.3,1.8),body if ss<0 else inner)
     b.tube([(xx,y+off+2,0),(xx+ss*3,y+off+8,0)],.15,shell)
 elif k=='barley_ear':
  # One horizontally swept spindle with very long fine radiating awns.
  b.tube([(-30,-12,0),(-12,0,0),(24,12,0)],.8,accent)
  for j in range(11):
   x=-16+j*3.5;y=x*.35
   for ss in (-1,1):
    b.ball((x,y+ss*2,0),(3,2,1.7),body)
    b.tube([(x,y+ss*3,0),(x+8,y+ss*(14+j*.4),0)],.17,inner)
 elif k=='rice_panicle':
  # A single heavy branching arch, dangling grains rather than an upright ear.
  b.tube([(-22,-31,0),(-21,2,0),(-13,24,0),(5,28,0),(22,15,0)],.7,accent)
  for j in range(8):
   x=-15+j*5;y=26-.06*(x+3)**2;b.tube([(x,y,0),(x+2,y-11,0),(x+7,y-19,0)],.3,shell)
   for q in range(4):b.ball((x+1+q*1.7,y-9-q*4,0),(1.5,3,1),body if q%2 else inner)
 elif k=='sorghum':
  b.tube([(0,-32,0),(0,10,0)],1.4,accent)
  for j in range(130):
   a=j*2.399;h=j/129;r=15*math.sin(math.pi*h)**.7;b.ball((r*math.cos(a),-2+34*h,r*math.sin(a)),(1.8,2,1.6),body if j%4 else inner)
 elif k=='millet':
  for side in (-1,1):
   b.tube([(side*3,-31,0),(side*8,-2,0),(side*18,20,0),(side*24,12,0)],.7,accent)
   for j in range(65):
    a=j*2.399;u=j/64;r=5*math.sin(math.pi*u);b.ball((side*(8+16*u)+r*math.cos(a),-1+26*u-12*u*u,r*math.sin(a)),(1.4,1.6,1.4),body if j%3 else inner)
 else:
  # A curved fuzzy foxtail, with hundreds of fine radial bristles.
  b.tube([(-18,-30,0),(-6,-8,0),(9,7,0),(19,25,0)],.65,accent)
  for j in range(120):
   u=j/119;a=j*2.399;r=5*math.sin(math.pi*u)**.4;x=-7+26*u;y=-8+33*u
   b.ball((x+r*math.cos(a),y,r*math.sin(a)),(1.8,2,1.4),body)
   b.tube([(x+r*math.cos(a),y,r*math.sin(a)),(x+(r+5)*math.cos(a),y+1,(r+5)*math.sin(a))],.12,inner)
 return b.finish()

def _noodle(spec):
 import numpy as np
 k=spec.key
 if k not in {'ramen','pho','udon'}:return None
 p=PALETTES[k];b=_Builder(_rgb(p['body']));body=_rgb(p['body']);inside=_rgb(p['inner']);dark=_rgb(p['seam']);accent=_rgb(p['accent'])
 if k=='ramen':
  b.profile([(0,-24),(12,-24),(23,-11),(25,9),(24,11),(21,6),(19,-6),(0,-8)],color=body)
  b.ball((0,-2,0),(22,1,22),_rgb('CB8E29'))
  for j in range(15):
   a=j*.77;r=4+j*.95;b.tube([(r*math.cos(t),1+.3*math.sin(t*8),r*math.sin(t)) for t in np.linspace(a,a+math.pi*1.4,70)],.55,inside)
  b.ball((10,3,1),(7,1.3,9),_rgb('EEE3BD'));b.ball((10,4.3,1),(3.4,.5,4.4),_rgb('E7AD24'));b.box((-12,8,-10),(9,17,1.2),dark)
  for j in range(4):b.ring((-4+j*3,3,11),1.3,.4,accent)
 elif k=='pho':
  b.profile([(0,-14),(16,-14),(31,-1),(32,5),(30,6),(26,-1),(16,-7),(0,-7)],color=body)
  b.ball((0,-4,0),(28,1,28),_rgb('B8AA6E'))
  for j in range(10):
   z=-13+j*3;b.tube([(x,0,z+2*math.sin(x*.14+j)) for x in np.linspace(-21,21,70)],.65,inside)
  for j in range(5):b.blade((-15+j*6,1,12),j*.6,3,10,accent,1)
  b.ball((15,2,-10),(8,.6,6),_rgb('AA7056'));b.ring((-18,3,-12),5,.8,_rgb('C6D576'))
 else:
  # Square lacquer container, not a third circular soup bowl.
  b.box((0,-10,0),(52,5,42),body)
  for x in (-25,25):b.box((x,-2,0),(3,18,43),body)
  for z in (-20,20):b.box((0,-2,z),(49,18,3),body)
  b.box((0,-2,0),(46,1,36),_rgb('A3713F'))
  for j in range(6):
   b.tube([(-20+40*u,2,(-13+j*5)+2.2*math.sin(u*math.tau)) for u in np.linspace(0,1,100)],1.45,inside)
  b.tube([(-15,5,-10),(-5,6,0),(7,5,11)],3.3,_rgb('D5A12C'))
  for j in range(3):b.box((10+j*3,5,-7+j*3),(1.7,1,9),accent,angle=.45)
 return b.finish(.75)

def _raw(spec):
 parts=_grain(spec)
 if parts is not None:return parts,True
 parts=_noodle(spec)
 if parts is not None:return parts,True
 mod=_v2._b02 if spec.key in _v2._b02.SUBJECTS else _v2._old
 return _v2.geometry(spec,_MARKER,mod.geometry(spec,_MARKER)),False

def _role(spec,c):
 if _same(c,_MARKER):return 'body'
 r,g,b=map(float,c)
 if g>r*1.15 and g>b*1.10:return 'body' if spec.key in _PLANTS else 'accent'
 if max(c)<.13:return 'seam'
 if min(c)>.48:return 'inner'
 if r>.25 and g<r*.48:return 'accent'
 if r>g*1.3 and g>b*1.2:return 'shell'
 return 'inner'
_PLANTS=set(list(PALETTES)[:62])
def geometry(spec,color,base_parts):
 if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
 raw,direct=_raw(spec)
 if direct:return raw
 p=PALETTES[spec.key];out=[]
 for mesh,c,m,r in raw:out.append((mesh,_rgb(p[_role(spec,c)]),m,r))
 return out
INTEGRATION={'candidate_only':True,'live_modules_changed':False,'no_triangle_splitting':True,'global_scope_complete':False,'rebuilt':['wheat_ear','barley_ear','rice_panicle','sorghum','millet','foxtail_grass','ramen','pho','udon']}

_OLD_RAW=_raw

def _succulent(spec):
 k=spec.key
 if k not in {'aloe_vera','agave','haworthia','lithops'}:return None
 p=PALETTES[k];b=_Builder(_rgb(p['body']));body=_rgb(p['body']);inside=_rgb(p['inner']);seam=_rgb(p['seam']);accent=_rgb(p['accent'])
 if k=='aloe_vera':
  # Broad, sparsely spaced succulent leaves; one short leaf exposes gel cross section.
  for j,a in enumerate([-.98,-.43,.1,.64,1.18]):
   b.blade((0,-23,0),a,6,51-j*2,body,13)
   for q in range(6):
    r=8+q*6;x=-r*math.sin(a);y=-23+r*math.cos(a)
    for ss in (-1,1):b.tube([(x+ss*4,y,4),(x+ss*5.7,y+1,4)],.24,seam)
  b.ball((15,-20,12),(7,3,4),inside);b.ring((15,-20,12),5.5,.7,accent,axis='z')
 elif k=='agave':
  # A tall side profile of a vase-like fountain, not a flat symmetric star.
  for j in range(13):
   a=(j-6)*.20;b.blade((0,-29,-4+abs(j-6)*.8),a,2.6,59-abs(j-6)*3,body if j<6 else accent,17)
   r=56-abs(j-6)*3;b.tube([(-r*math.sin(a),-29+r*math.cos(a),9),(-(r+3)*math.sin(a),-29+(r+3)*math.cos(a),11)],.38,seam)
 elif k=='haworthia':
  # A compact asymmetric colony of three tight cones with white transverse bands.
  for cx,cy,sz in [(-13,-12,.72),(10,-17,.88),(1,9,.6)]:
   for j in range(6):
    a=j*math.tau/6;b.blade((cx,cy,0),a,3.4*sz,27*sz,body,3)
    for q in range(4):
     r=(7+q*4)*sz;xx=cx-r*math.sin(a);yy=cy+r*math.cos(a)
     b.tube([(xx-1.4*math.cos(a),yy-1.4*math.sin(a),3),(xx+1.4*math.cos(a),yy+1.4*math.sin(a),3)],.35,inside)
 else:
  # One low, flattened split stone; polygonal window tops contrast its side skin.
  for ss in (-1,1):
   b.ball((ss*10,-4,0),(10,15,7),body);b.ball((ss*10,7,2),(9,5,6),inside)
   for j in range(4):b.tube([(ss*10-5+j*3,5,7),(ss*10-3+j*2,10,6)],.27,seam)
  b.tube([(0,-15,7),(0,1,9),(0,10,7)],.7,seam)
 return b.finish()

def _raw(spec):
 p=_succulent(spec)
 if p is not None:return p,True
 return _OLD_RAW(spec)
_OLD_GEOM=geometry
_SINGLE_EXTRA={'echeveria','fishbone_cactus','rhipsalis','air_plant','spanish_moss','quillwort','buckwheat_seed'}
def geometry(spec,color,base_parts):
 if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
 import numpy as np
 raw,direct=_raw(spec)
 if direct:return raw
 p=PALETTES[spec.key];out=[]
 for j,(mesh,c,m,r) in enumerate(raw):
  role=_role(spec,c)
  if c[1]>c[0]*1.15 and c[1]>c[2]*1.1 and not _same(c,_MARKER):role='accent'
  if spec.key in {'baozi','pad_thai'} and _same(c,(.75,.64,.4)):role='body'
  if spec.key in _SINGLE_EXTRA:
   v,ix=mesh;center=v[:,:3].mean(0);ext=np.ptp(v[:,:3],axis=0)
   # Small inner growing leaves and long outer mature leaves are actual organs.
   if spec.key=='echeveria':role='inner' if max(ext)<20 else 'body'
   elif spec.key in {'air_plant','quillwort'}:role='shell' if center[0]<-5 else 'body'
   elif spec.key in {'fishbone_cactus','rhipsalis','spanish_moss'}:role='accent' if center[1]>8 else 'body'
   elif spec.key=='buckwheat_seed':role='inner' if j else 'body'
  out.append((mesh,_rgb(p[role]),m,r))
 if spec.key in {'manti','borek'}:
  b=_Builder(_rgb(p['body']))
  if spec.key=='manti':
   for x,z in [(-12,-10),(12,-10),(-12,10),(12,10)]:b.ball((x,8,z),(2,1.3,2),_rgb(p['accent']))
  else:
   for j in range(8):b.tube([(-4+j,-24+q,3+1.5*math.sin(q*.15)) for q in range(49)],.18,_rgb(p['shell']))
  out+=b.finish(.65)
 return out
INTEGRATION['rebuilt']+=['aloe_vera','agave','haworthia','lithops']
_FINAL_GEOM=geometry
def geometry(spec,color,base_parts):
 parts=_FINAL_GEOM(spec,color,base_parts)
 if spec.key not in {'staghorn_fern','papyrus','rhipsalis','cardamom_pod','buckwheat_seed'}:return parts
 p=PALETTES[spec.key];b=_Builder(_rgb(p['body']));seam=_rgb(p['seam']);inside=_rgb(p['inner'])
 if spec.key=='staghorn_fern':
  b.ball((0,-23,-7),(17,13,3),_rgb(p['shell']))
  for j in range(5):b.tube([(-10+j*5,-30,-3),(-6+j*3,-16,-3)],.3,seam)
 elif spec.key=='papyrus':
  # Actual small terminal spikelets at the tips of umbrella spokes.
  for j in range(16):a=j*math.tau/16;b.ball((22*math.cos(a),17+3*math.sin(a),22*math.sin(a)),(.8,1.7,.7),inside)
 elif spec.key=='rhipsalis':
  for pos in [(-12,6,1),(7,16,1),(14,-4,0),(-8,-13,0)]:b.ball(pos,(1.7,1.7,1.7),inside)
 elif spec.key=='cardamom_pod':
  b.tube([(0,y,9) for y in range(-22,23)],.45,seam)
  for j in range(5):b.ball((2,-10+j*5,9),(1.2,1.5,.8),inside)
 else:
  for x in (-1,1):b.tube([(0,26,0),(x*13,-12,10),(0,-24,0)],.35,inside)
 return parts+b.finish()
