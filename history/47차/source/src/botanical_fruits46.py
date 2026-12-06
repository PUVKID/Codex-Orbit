"""V4 fruit material candidate: explicitly authored skin/flesh/seed palettes.
Uses established anatomical cuts and texture meshes; colors whole real parts.
"""
from types import MappingProxyType
import botanical_visual46 as _v2
from decade_botanical_b02_46 import _Builder
_MARKER=(.12345,.54321,.23456)
def _rgb(h):return _v2._linear('#'+h)
def _same(a,b):return max(abs(float(x)-float(y)) for x,y in zip(a,b))<2e-5
_ROWS='''
avocado|294F45|1C3935|D2D472|715037|6E9E68|먹청거친껍질과황록살갈색핵
lychee|CD577A|893B5B|F0DCD4|4B3548|ECA7BC|분홍요철껍질과투명백색살
rambutan|C43A4C|7A3040|EED7B6|543743|DAA346|진홍털과황금끝흰과육
 durian|728B34|465D2D|E1C551|725744|B0B967|올리브큰가시와레몬방
jackfruit|A6AC39|68772D|E9BA39|77562D|C4C75A|황록비늘과진한황금과육
custard_apple|75AB83|47775E|E7E0B8|4E4A42|A8C99E|옥색큰비늘과아이보리방
mangosteen|6D2B70|45244E|EEE0D6|744766|568B58|진보라껍질과흰마늘쪽과육
passion_fruit|843B6A|592A4D|E9B530|4E3A47|D99A4A|버건디껍질과황금종자젤
cacao_pod|CC6D2D|8D4527|EAD8B4|644333|EAA348|오렌지세로골과상아종자방
 tamarind|9A6B45|634A36|B58145|49352D|C4A36C|갈색마디껍질과황토섬유
physalis|DD9D27|967025|F4C150|86693D|BDB066|황금종이등과선명주황열매
longan|BD8E51|80643B|F0DCB7|3B3441|D1B175|황토반구껍질과검은씨
soursop|42896A|2B614D|DCE2C0|63604B|7CB486|청록연가시와백록과육
breadfruit|8BA438|5A742D|DFD09A|69724B|B8C965|레몬녹색벌집과노란절단면
jujube|A13A3D|6F2B35|E2C77F|72422C|C36A4E|적갈대추피와크림살
 date_fruit|78413B|4C3031|BA8D59|392C2F|AE6D48|버건디말린주름과황금핵
olive_fruit|315F62|23444E|A9BB7B|594B36|6B9293|청회올리브껍질과연두속
ackee|CF4D37|8F302E|E6CB67|2D303E|EAA955|주홍세갈래껍질과검은씨
bael|C1A247|897735|E2AC42|72512F|D3C37B|황올리브단단한껍질과오렌지방
medlar|92533E|603E34|C99568|513A31|A67B57|적갈벌어진받침과황토살
loquat|EDAC28|B27621|F3CB63|764C2E|E8C64C|밝은오렌지타원과큰갈색씨
salak|9C3E36|672F2C|E6CCA2|432D2C|C7774F|적갈뱀비늘과크림세쪽
santol|C59D6D|8C704D|E6D3B3|705242|CABE8D|구리황토솜털과백색섬유
langsat|D3BF86|9C8B5C|EEE4B9|7F7150|B8BB72|회금색군집껍질과투명방
jabuticaba|46315F|2C2943|D3B9C8|443641|6C5A89|먹보라줄기열매와로즈백육
sapodilla|AC7E50|745C3A|D7AB72|42352D|C09A65|황갈까슬껍질과카라멜속
mamey_sapote|A15338|6F3B2D|E7834F|42312D|C96B44|적갈큰타원과선명연어속
abiu|E7C026|A58924|F0DCA0|674A33|D8A64B|레몬뾰족과피와투명크림속
canistel|DFA12E|9B6E26|F2CB51|6E4C2E|E8B83C|황금달걀형과분질노랑살
lucuma|849646|546B35|D7A14B|6E4D36|A8B16E|올리브얇은껍질과호박속
feijoa|4B9B79|2D6A5D|CFE1AD|748C62|83BE96|청록타원껍질과옥색젤방
pepino|CEBF6F|8B7C5F|E7D790|83517F|B99ABB|연한황금과피의자주세로띠
tamarillo|BB374E|7E293E|E77849|713943|E9A13E|루비달걀껍질과오렌지씨방
horned_melon|DE7D26|955024|85BC65|486D48|F0B34E|선명오렌지뿔과초록젤
finger_lime|7E346A|50294E|B1D28B|68663E|D5BE72|진자주가는과피와연두구슬속
buddhas_hand|E9CD26|A28D24|F1E48C|7D823F|BEC65D|선명레몬여러손가락과녹색꼭지
rose_apple|D84E75|943451|EDB0BE|754459|75A673|진로즈종모양과연분홍속
bilimbi|87B63F|528338|D6D998|738C55|B8D466|레몬녹색능선과연두종자방
ambarella|9AB14C|687D38|E1C565|7D6942|BED083|황록매끈껍질과황금가시핵
sea_buckthorn|E89422|A25D1E|F2C25F|7C5B3D|769A81|주황작은송이와청록긴잎
blackcurrant|3D315C|282844|AD879D|4D3C52|66885A|먹인디고별받침과자주과육
redcurrant|D52A49|8C253E|EE728D|693348|87A857|맑은루비송이와로즈속
 gooseberry|9BBC57|658F42|DAE1A1|738C5D|B9D27F|연두공의청록세로맥
saskatoon|59538E|3B3B6A|A996BD|534564|8F86AD|블루보라별받침과로즈씨
hawthorn|BD3F37|7E2B2D|E4B47E|684130|D66E46|붉은작은이과와황금핵
mulberry_fruit|873D73|58294F|C581A4|453345|A56393|자주작은알연결과로즈틈
cloudberry|E7B12C|A87925|F0CE6E|7E6D40|B9BD61|황금여러방열매와녹색받침
lingonberry|B82849|7A2540|E18D9A|613349|739A63|진홍광택공과연분홍속
cranberry|9C2C59|672644|DB7D9C|5D344D|B84868|버건디긴공과로즈빛단면
'''
PALETTES={}
for line in _ROWS.strip().splitlines():
 k,*v=[x.strip() for x in line.split('|')];PALETTES[k]=dict(zip(('body','shell','inner','seam','accent','basis'),v))
COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
def geometry(spec,color,base_parts):
 if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
 p=PALETTES[spec.key];mod=_v2._b02 if spec.key in _v2._b02.SUBJECTS else _v2._old
 raw=_v2.geometry(spec,_MARKER,mod.geometry(spec,_MARKER));parts=[]
 for mesh,c,m,r in raw:
  rr,g,bl=map(float,c)
  if _same(c,_MARKER):role='body'
  elif g>rr*1.15 and g>bl*1.10:role='accent'
  elif max(c)<.13:role='seam'
  elif min(c)>.48:role='inner'
  elif rr>.25 and g<rr*.48:role='shell'
  elif rr>g*1.3 and g>bl*1.2:role='seam'
  else:role='inner'
  parts.append((mesh,_rgb(p[role]),m,r))
 return parts
INTEGRATION={'candidate_only':True,'live_modules_changed':False,'no_triangle_splitting':True,'global_scope_complete':False}
_FRUIT_GEOM=geometry
def geometry(spec,color,base_parts):
 parts=_FRUIT_GEOM(spec,color,base_parts)
 if spec.key=='buddhas_hand':
  p=PALETTES[spec.key];b=_Builder(_rgb(p['body']))
  b.tube([(0,-25,0),(0,-32,0),(3,-36,0)],1.1,_rgb(p['accent']))
  b.blade((0,-28,0),-.7,3,12,_rgb(p['accent']),1)
  return parts+b.finish()
 return parts
