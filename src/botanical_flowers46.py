"""Flower v4 candidate. Named per-species petal and reproductive-organ colors.
The v2 species-specific corolla, calyx, spur, stamen and inflorescence meshes stay
intact. No arbitrary triangle painting or shared pastel five-color palette.
"""
from types import MappingProxyType
import botanical_visual46 as _v2
_MARKER=(.12345,.54321,.23456)
def _rgb(h):return _v2._linear('#'+h)
def _same(a,b):return max(abs(float(x)-float(y)) for x,y in zip(a,b))<2e-5
_ROWS='''
bleeding_heart|D63178|F3CFD8|345E5E|7E2858|heart,흰물방울과진분홍심장
columbine|6345AE|E5B72A|33785E|40376D|보라꽃받침과노랑중앙
fuchsia|C71F75|723CA0|327E65|722650|진홍꽃받침과보라주름
bird_of_paradise|EE9315|3556B8|3B8576|76593B|주황돛과코발트혀
lady_slipper|D6B126|AA4F62|5D8B49|796A32|노랑주머니와자주줄무늬
rafflesia|A82E25|E4C390|566C43|612D30|진홍큰반점육질꽃
corpse_flower|7E254F|D9B14D|3C7159|4F2943|버건디불염포와황금육수
bat_flower|35253F|7C4A70|376F62|241F35|먹보라박쥐포와자주수염
hoya|D991BC|9F2959|43835E|79476C|로즈도자기별과루비중심
stephanotis|D2E5E3|B7D061|357B70|577F8B|청백별과레몬초록목
plumeria|EFD438|F7E8B4|40806A|BB8242|선명레몬목과따뜻한흰꽃잎
 gardenia|EAE2A8|F1C95E|37674D|92864D|버터색겹꽃과금빛접힘
jasmine|E1E9F1|BACCE5|4A8A75|7989AB|푸른백색별과라벤더목
nerine|E54C90|F1B4CB|4E8F62|9C346D|진분홍구부러진좁은꽃잎
agapanthus|557ACE|CFD9EC|397C76|4258A4|선명청색방사우산
scabiosa|A54BB0|E0B7D3|4D805A|743C83|자주핀쿠션과로즈수술
his_globe_thistle|4C84B6|B6D4D3|35786D|3C5C84|강철블루가시공
strawflower|E9AA1A|9C5B21|5F8C4A|8F6B2A|황금종이꽃잎과갈색중심
red_hot_poker|E65319|F4C936|4C8C5B|964728|불꽃주황원통과레몬끝
banksia|CC9A27|EBD779|477965|816C35|황동솔원통과레몬수술
bottlebrush|C52735|EAC25B|3B7C68|842C3A|루비긴수술솔과금빛꽃밥
kangaroo_paw|C66728|9CB83F|4C7D56|804B32|주황털발과연두입구
mimosa_flower|E7CB17|F4E277|4C8C65|917D2D|선명노랑솜공과청록잎
jacaranda|9272D0|D2BEE8|3F815F|5A4E91|라벤더나팔과보라목
bougainvillea|D52CA0|F0DAAF|3E8767|8B286E|진자주종이포와작은상아꽃
poinsettia|C82835|E0BD27|336C53|8C2938|진홍방사포와황금꽃무리
witch_hazel|D9C91F|9E623A|5D8D69|8C7C2B|레몬리본꽃잎과구리꽃받침
 dogwood_bloom|E2E2CB|B9CB47|45786B|947C83|웜백네포와연두송이
milkweed|BC65A5|E9B999|4C8C6E|82446F|로즈별송이와살구왕관
borage|3B71CC|D8D4E9|4C8C81|4D4678|코발트오각별과먹보라수술
comfrey|8D3B86|D5A0C0|51895A|643460|자주작은주머니와연보라입구
solomons_seal|DBE9C0|81B36B|3B7A67|6F8C6B|연두백색아치종과초록끝
lily_of_valley|D5E2E5|F0E4C8|3A8067|6B8D9C|차가운백색작은종
muscari|4A45A3|AFABDB|3B7C64|332D74|진청보라포도송이
 tuberose|EAD4CD|F1E5CB|4B866D|9D7482|로즈백색긴통과아이보리입술
 gentian|3D40B6|9EAFE8|347965|2D3481|울트라마린깔때기와푸른목
lisianthus|AB6AB8|E5B5D9|498263|714582|진라벤더주름과로즈안벽
flowering_tobacco|BFD884|E7E5BD|4B8A72|7D9563|라임백색긴통별
acanthus_flower|987EAA|E5CCD0|477B5E|654B79|보라포엽과로즈흰입술
amaranth_flower|B72458|E2698A|427E67|75263F|루비늘어진곡립
pincushion_protea|EB8E16|DABF27|4E8566|9E4F23|주황방사핀과황금끝
strelitzia_nicolai|CBDCE2|304D9B|347466|6F91A3|청백돛과남색혀
osmanthus|E7B526|F4D96D|487F59|9C7A32|황금작은네갈래꽃
heather|C23D8B|ECA4C8|4C8069|85316B|진분홍작은수직종
coral_bells|D65B79|F4C6CB|437F68|984363|코랄종과로즈목
monkshood|5652A9|A1A1CF|3C7A61|34356F|깊은보라투구와푸른접힘
sea_holly|5895AA|B1CFD3|377A7D|3C6585|터키블루가시포와은청중심
teasel|93704E|C7A97B|4B7B5F|604B3C|황토갈고리공과청록포
hepatica|AA78D4|E9D274|4B826C|72518E|라벤더별과레몬수술
pulmonaria|5F87D0|D36FAD|4B8063|4D519C|코발트나팔과로즈새봉오리
primula|D63A7B|F2CF31|4D885F|942D59|루비주름꽃과노랑눈
adonis|E8CD19|F3E58B|568A59|9A8630|레몬많은꽃잎과황금수술
 eranthis|E3BD24|F5DC6A|4A8E62|8F7832|호박노랑컵과초록프릴
trillium|DDE4C8|AB749C|47775B|79946A|연두백색세꽃잎과보라중심
uvularia|E6C842|F5E7A2|578567|AA984B|레몬구부러진처진꽃잎
erythronium|BF64B1|EBC66E|477A64|814B86|자주뒤젖힌꽃잎과노랑꽃밥
fritillaria|83536F|D4AC82|508363|5C3D58|갈색자주체크종과황금입구
leucocoryne|B2A0DB|E5DAA5|4D8973|7764A0|밝은보라별과크림목
camassia|5D79CC|D4DFEB|447F6A|435592|청색좁은별의꽃차례
sparaxis|E7A522|9C373A|4D825C|A05E2D|선명주황별과적갈눈
ixia|CE7DAC|E9CF62|4B856D|8B4D82|로즈별과레몬중심
 tigridia|DD7628|A72F45|548662|914A37|호랑이주황세날개와루비반점
watsonia|E27088|F1C5B5|488265|A54A69|살몬나팔과크림목
verbena|AA329C|E4B8D3|497D68|732A79|진자주평탄한송이
lantana|E8B623|D84C61|528D65|9B6942|노랑송이와코랄관
pentas|D7456A|F0BFD0|478164|943557|루비스타송이와로즈목
nemesia|D9C382|9B66AF|4A8466|907647|황토크림입술과보라목
 diascia|E8769C|F1C8C7|45826A|A24D7C|코랄두꿀주머니와로즈입술
 torenia|6454B7|DEC9E7|467B6B|43377C|진보라나팔과라벤더입술
bacopa|D8E4D6|E2BB32|4A8D72|78958D|차가운백색다섯잎과금빛눈
osteospermum|9C6AC4|405B8C|4D846A|694585|자주설상꽃과코발트중심
calceolaria|E9C21B|C95B39|558B64|9C8130|노랑부푼주머니와주홍반점
cleome|CC7EBE|E9C4DE|4F8A69|8F4D95|로즈긴수술거미꽃
corydalis|5E8BCC|AABFE5|4C846F|4C5999|청색긴꿀주머니와라벤더목
corylopsis|E5D76B|F2E5B7|5A8D70|9D9351|레몬처진종무리
stachyurus|C3CA58|E8DF95|4C8269|8D9150|연두노랑구슬꽃차례
 dicentra_cucullaria|D7E3DE|EAC84D|497D6D|7B8D9C|청백바지주머니와노랑끝
parnassia|E0E9D9|B7CC54|4B8A71|769584|백록맥별과황록수술
abelia|E2A9C8|C95384|498168|99647E|로즈백나팔과진분홍받침
weigela|C92C70|ECA4BE|4A8064|8C2852|진홍나팔과연분홍목
 deutzia|E1D9E7|C7A4C9|51896E|8A749E|라일락흰별과보라꽃밥
philadelphus|EFE1B4|E0B423|447E65|9C8C56|바닐라네꽃잎과금빛수술
kerria|E1BD17|F5DB6C|4C895F|9F8128|진노랑겹꽃과황금접힘
chaenomeles|D83B56|F3C83C|488161|963147|코랄다섯꽃잎과레몬꽃밥
spiraea|DED4D9|D6A668|488269|9B8098|로즈백많은꽃송이와호박꽃밥
exochorda|DFE9E7|C4D097|48846E|7D99A8|청백큰진주꽃과연두눈
ceanothus|4A76C7|C7D7EA|497F6A|3B5392|선명블루잔꽃송이
 skimmia|D78AB4|9D375F|477760|985D80|로즈봉오리송이와루비꽃밥
'''
PALETTES={}
for line in _ROWS.strip().splitlines():
 k,body,inner,shell,accent,basis=[x.strip() for x in line.split('|')]
 PALETTES[k]={'body':body,'inner':inner,'shell':shell,'accent':accent,'seam':accent,'basis':basis}
COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
def geometry(spec,color,base_parts):
 if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
 p=PALETTES[spec.key];mod=_v2._b02 if spec.key in _v2._b02.SUBJECTS else _v2._old
 raw=_v2.geometry(spec,_MARKER,mod.geometry(spec,_MARKER));out=[]
 for mesh,c,m,r in raw:
  rr,g,b=map(float,c)
  if _same(c,_MARKER):role='body'
  elif g>rr*1.16 and g>b*1.12:role='shell'
  elif min(c)>.48:role='inner'
  elif max(c)<.13:role='accent'
  else:role='inner'
  out.append((mesh,_rgb(p[role]),m,r))
 return out
INTEGRATION={'candidate_only':True,'live_modules_changed':False,'global_scope_complete':False,'no_triangle_splitting':True,'scope':'88 botanical flowers; no parent legacy flowers'}
