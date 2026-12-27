# Full comparison

[Index](README.md) · [Previous](part-014.md) · [Next](part-016.md)

```diff
+INTEGRATION={'candidate_only':True,'live_modules_changed':False,'global_scope_complete':False,'no_triangle_splitting':True,'excluded_date_aliases':['krapfen','paczki'],'dates_unchanged':True}
+
+_BASE_GEOMETRY=geometry
+def geometry(spec,color,base_parts):
+ parts=_BASE_GEOMETRY(spec,color,base_parts)
+ if spec.key not in PALETTES:return parts
+ import numpy as np
+ if len({tuple(c) for mesh,c,m,r in parts})>1 or len(parts)<2:return parts
+ p=PALETTES[spec.key]
+ # Cast metal rims, paper folds, braided dough strands and fine lattice members
+ # are existing separate physical parts. Contrast those parts, never triangles.
+ volumes=[float(np.prod(np.maximum(np.ptp(v[:,:3],axis=0),.05))) for (v,ix),c,m,r in parts]
+ largest=max(volumes);result=[]
+ for j,(mesh,c,m,r) in enumerate(parts):
+  role='body' if volumes[j]>=largest*.68 else 'accent'
+  result.append((mesh,_rgb(p[role]),m,r))
+ return result
--- before/src/botanical_flowers46.py
+++ after/src/botanical_flowers46.py
@@ -0,0 +1,118 @@
+"""Flower v4 candidate. Named per-species petal and reproductive-organ colors.
+The v2 species-specific corolla, calyx, spur, stamen and inflorescence meshes stay
+intact. No arbitrary triangle painting or shared pastel five-color palette.
+"""
+from types import MappingProxyType
+import botanical_visual46 as _v2
+_MARKER=(.12345,.54321,.23456)
+def _rgb(h):return _v2._linear('#'+h)
+def _same(a,b):return max(abs(float(x)-float(y)) for x,y in zip(a,b))<2e-5
+_ROWS='''
+bleeding_heart|D63178|F3CFD8|345E5E|7E2858|heart,흰물방울과진분홍심장
+columbine|6345AE|E5B72A|33785E|40376D|보라꽃받침과노랑중앙
+fuchsia|C71F75|723CA0|327E65|722650|진홍꽃받침과보라주름
+bird_of_paradise|EE9315|3556B8|3B8576|76593B|주황돛과코발트혀
+lady_slipper|D6B126|AA4F62|5D8B49|796A32|노랑주머니와자주줄무늬
+rafflesia|A82E25|E4C390|566C43|612D30|진홍큰반점육질꽃
+corpse_flower|7E254F|D9B14D|3C7159|4F2943|버건디불염포와황금육수
+bat_flower|35253F|7C4A70|376F62|241F35|먹보라박쥐포와자주수염
+hoya|D991BC|9F2959|43835E|79476C|로즈도자기별과루비중심
+stephanotis|D2E5E3|B7D061|357B70|577F8B|청백별과레몬초록목
+plumeria|EFD438|F7E8B4|40806A|BB8242|선명레몬목과따뜻한흰꽃잎
+ gardenia|EAE2A8|F1C95E|37674D|92864D|버터색겹꽃과금빛접힘
+jasmine|E1E9F1|BACCE5|4A8A75|7989AB|푸른백색별과라벤더목
+nerine|E54C90|F1B4CB|4E8F62|9C346D|진분홍구부러진좁은꽃잎
+agapanthus|557ACE|CFD9EC|397C76|4258A4|선명청색방사우산
+scabiosa|A54BB0|E0B7D3|4D805A|743C83|자주핀쿠션과로즈수술
+his_globe_thistle|4C84B6|B6D4D3|35786D|3C5C84|강철블루가시공
+strawflower|E9AA1A|9C5B21|5F8C4A|8F6B2A|황금종이꽃잎과갈색중심
+red_hot_poker|E65319|F4C936|4C8C5B|964728|불꽃주황원통과레몬끝
+banksia|CC9A27|EBD779|477965|816C35|황동솔원통과레몬수술
+bottlebrush|C52735|EAC25B|3B7C68|842C3A|루비긴수술솔과금빛꽃밥
+kangaroo_paw|C66728|9CB83F|4C7D56|804B32|주황털발과연두입구
+mimosa_flower|E7CB17|F4E277|4C8C65|917D2D|선명노랑솜공과청록잎
+jacaranda|9272D0|D2BEE8|3F815F|5A4E91|라벤더나팔과보라목
+bougainvillea|D52CA0|F0DAAF|3E8767|8B286E|진자주종이포와작은상아꽃
+poinsettia|C82835|E0BD27|336C53|8C2938|진홍방사포와황금꽃무리
+witch_hazel|D9C91F|9E623A|5D8D69|8C7C2B|레몬리본꽃잎과구리꽃받침
+ dogwood_bloom|E2E2CB|B9CB47|45786B|947C83|웜백네포와연두송이
+milkweed|BC65A5|E9B999|4C8C6E|82446F|로즈별송이와살구왕관
+borage|3B71CC|D8D4E9|4C8C81|4D4678|코발트오각별과먹보라수술
+comfrey|8D3B86|D5A0C0|51895A|643460|자주작은주머니와연보라입구
+solomons_seal|DBE9C0|81B36B|3B7A67|6F8C6B|연두백색아치종과초록끝
+lily_of_valley|D5E2E5|F0E4C8|3A8067|6B8D9C|차가운백색작은종
+muscari|4A45A3|AFABDB|3B7C64|332D74|진청보라포도송이
+ tuberose|EAD4CD|F1E5CB|4B866D|9D7482|로즈백색긴통과아이보리입술
+ gentian|3D40B6|9EAFE8|347965|2D3481|울트라마린깔때기와푸른목
+lisianthus|AB6AB8|E5B5D9|498263|714582|진라벤더주름과로즈안벽
+flowering_tobacco|BFD884|E7E5BD|4B8A72|7D9563|라임백색긴통별
+acanthus_flower|987EAA|E5CCD0|477B5E|654B79|보라포엽과로즈흰입술
+amaranth_flower|B72458|E2698A|427E67|75263F|루비늘어진곡립
+pincushion_protea|EB8E16|DABF27|4E8566|9E4F23|주황방사핀과황금끝
+strelitzia_nicolai|CBDCE2|304D9B|347466|6F91A3|청백돛과남색혀
+osmanthus|E7B526|F4D96D|487F59|9C7A32|황금작은네갈래꽃
+heather|C23D8B|ECA4C8|4C8069|85316B|진분홍작은수직종
+coral_bells|D65B79|F4C6CB|437F68|984363|코랄종과로즈목
+monkshood|5652A9|A1A1CF|3C7A61|34356F|깊은보라투구와푸른접힘
+sea_holly|5895AA|B1CFD3|377A7D|3C6585|터키블루가시포와은청중심
+teasel|93704E|C7A97B|4B7B5F|604B3C|황토갈고리공과청록포
+hepatica|AA78D4|E9D274|4B826C|72518E|라벤더별과레몬수술
+pulmonaria|5F87D0|D36FAD|4B8063|4D519C|코발트나팔과로즈새봉오리
+primula|D63A7B|F2CF31|4D885F|942D59|루비주름꽃과노랑눈
+adonis|E8CD19|F3E58B|568A59|9A8630|레몬많은꽃잎과황금수술
+ eranthis|E3BD24|F5DC6A|4A8E62|8F7832|호박노랑컵과초록프릴
+trillium|DDE4C8|AB749C|47775B|79946A|연두백색세꽃잎과보라중심
+uvularia|E6C842|F5E7A2|578567|AA984B|레몬구부러진처진꽃잎
+erythronium|BF64B1|EBC66E|477A64|814B86|자주뒤젖힌꽃잎과노랑꽃밥
+fritillaria|83536F|D4AC82|508363|5C3D58|갈색자주체크종과황금입구
+leucocoryne|B2A0DB|E5DAA5|4D8973|7764A0|밝은보라별과크림목
+camassia|5D79CC|D4DFEB|447F6A|435592|청색좁은별의꽃차례
+sparaxis|E7A522|9C373A|4D825C|A05E2D|선명주황별과적갈눈
+ixia|CE7DAC|E9CF62|4B856D|8B4D82|로즈별과레몬중심
+ tigridia|DD7628|A72F45|548662|914A37|호랑이주황세날개와루비반점
+watsonia|E27088|F1C5B5|488265|A54A69|살몬나팔과크림목
+verbena|AA329C|E4B8D3|497D68|732A79|진자주평탄한송이
+lantana|E8B623|D84C61|528D65|9B6942|노랑송이와코랄관
+pentas|D7456A|F0BFD0|478164|943557|루비스타송이와로즈목
+nemesia|D9C382|9B66AF|4A8466|907647|황토크림입술과보라목
+ diascia|E8769C|F1C8C7|45826A|A24D7C|코랄두꿀주머니와로즈입술
+ torenia|6454B7|DEC9E7|467B6B|43377C|진보라나팔과라벤더입술
+bacopa|D8E4D6|E2BB32|4A8D72|78958D|차가운백색다섯잎과금빛눈
+osteospermum|9C6AC4|405B8C|4D846A|694585|자주설상꽃과코발트중심
+calceolaria|E9C21B|C95B39|558B64|9C8130|노랑부푼주머니와주홍반점
+cleome|CC7EBE|E9C4DE|4F8A69|8F4D95|로즈긴수술거미꽃
+corydalis|5E8BCC|AABFE5|4C846F|4C5999|청색긴꿀주머니와라벤더목
+corylopsis|E5D76B|F2E5B7|5A8D70|9D9351|레몬처진종무리
+stachyurus|C3CA58|E8DF95|4C8269|8D9150|연두노랑구슬꽃차례
+ dicentra_cucullaria|D7E3DE|EAC84D|497D6D|7B8D9C|청백바지주머니와노랑끝
+parnassia|E0E9D9|B7CC54|4B8A71|769584|백록맥별과황록수술
+abelia|E2A9C8|C95384|498168|99647E|로즈백나팔과진분홍받침
+weigela|C92C70|ECA4BE|4A8064|8C2852|진홍나팔과연분홍목
+ deutzia|E1D9E7|C7A4C9|51896E|8A749E|라일락흰별과보라꽃밥
+philadelphus|EFE1B4|E0B423|447E65|9C8C56|바닐라네꽃잎과금빛수술
+kerria|E1BD17|F5DB6C|4C895F|9F8128|진노랑겹꽃과황금접힘
+chaenomeles|D83B56|F3C83C|488161|963147|코랄다섯꽃잎과레몬꽃밥
+spiraea|DED4D9|D6A668|488269|9B8098|로즈백많은꽃송이와호박꽃밥
+exochorda|DFE9E7|C4D097|48846E|7D99A8|청백큰진주꽃과연두눈
+ceanothus|4A76C7|C7D7EA|497F6A|3B5392|선명블루잔꽃송이
+ skimmia|D78AB4|9D375F|477760|985D80|로즈봉오리송이와루비꽃밥
+'''
+PALETTES={}
+for line in _ROWS.strip().splitlines():
+ k,body,inner,shell,accent,basis=[x.strip() for x in line.split('|')]
+ PALETTES[k]={'body':body,'inner':inner,'shell':shell,'accent':accent,'seam':accent,'basis':basis}
+COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
+def geometry(spec,color,base_parts):
+ if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
+ p=PALETTES[spec.key];mod=_v2._b02 if spec.key in _v2._b02.SUBJECTS else _v2._old
+ raw=_v2.geometry(spec,_MARKER,mod.geometry(spec,_MARKER));out=[]
+ for mesh,c,m,r in raw:
+  rr,g,b=map(float,c)
+  if _same(c,_MARKER):role='body'
+  elif g>rr*1.16 and g>b*1.12:role='shell'
+  elif min(c)>.48:role='inner'
+  elif max(c)<.13:role='accent'
+  else:role='inner'
+  out.append((mesh,_rgb(p[role]),m,r))
+ return out
+INTEGRATION={'candidate_only':True,'live_modules_changed':False,'global_scope_complete':False,'no_triangle_splitting':True,'scope':'88 botanical flowers; no parent legacy flowers'}
--- before/src/botanical_food_identity46.py
+++ after/src/botanical_food_identity46.py
@@ -0,0 +1,16 @@
+"""Two food identity fixes requested from the actual December GPU review."""
+from types import MappingProxyType
+import botanical_organs_meals46 as _current
+_v2=_current._v2
+COLORS=MappingProxyType({k:_current.COLORS[k] for k in ('tteokbokki','maki_roll')})
+def geometry(spec,color,base_parts):
+ p=_current.PALETTES[spec.key];mod=_v2._b02 if spec.key in _v2._b02.SUBJECTS else _v2._old
+ raw=_v2.geometry(spec,_current._MARKER,mod.geometry(spec,_current._MARKER));parts=[]
+ for mesh,c,m,r in raw:
+  role=_current._role(spec,c);rr,g,b=map(float,c)
+  if spec.key=='tteokbokki' and rr>g*1.5 and rr>b*1.4:role='body'
+  if spec.key=='maki_roll' and g>rr*1.15 and g>b*1.1:role='body'
+  parts.append((mesh,_current._rgb(p[role]),m,r))
+ return parts
+PALETTES={k:_current.PALETTES[k] for k in COLORS}
+INTEGRATION={'candidate_only':True,'live_modules_changed':False,'reason':'December GPU: red sauce and dark green nori keep ingredient identity.'}
--- before/src/botanical_fruits46.py
+++ after/src/botanical_fruits46.py
@@ -0,0 +1,89 @@
+"""V4 fruit material candidate: explicitly authored skin/flesh/seed palettes.
+Uses established anatomical cuts and texture meshes; colors whole real parts.
+"""
+from types import MappingProxyType
+import botanical_visual46 as _v2
+from decade_botanical_b02_46 import _Builder
+_MARKER=(.12345,.54321,.23456)
+def _rgb(h):return _v2._linear('#'+h)
+def _same(a,b):return max(abs(float(x)-float(y)) for x,y in zip(a,b))<2e-5
+_ROWS='''
+avocado|294F45|1C3935|D2D472|715037|6E9E68|먹청거친껍질과황록살갈색핵
+lychee|CD577A|893B5B|F0DCD4|4B3548|ECA7BC|분홍요철껍질과투명백색살
+rambutan|C43A4C|7A3040|EED7B6|543743|DAA346|진홍털과황금끝흰과육
+ durian|728B34|465D2D|E1C551|725744|B0B967|올리브큰가시와레몬방
+jackfruit|A6AC39|68772D|E9BA39|77562D|C4C75A|황록비늘과진한황금과육
+custard_apple|75AB83|47775E|E7E0B8|4E4A42|A8C99E|옥색큰비늘과아이보리방
+mangosteen|6D2B70|45244E|EEE0D6|744766|568B58|진보라껍질과흰마늘쪽과육
+passion_fruit|843B6A|592A4D|E9B530|4E3A47|D99A4A|버건디껍질과황금종자젤
+cacao_pod|CC6D2D|8D4527|EAD8B4|644333|EAA348|오렌지세로골과상아종자방
+ tamarind|9A6B45|634A36|B58145|49352D|C4A36C|갈색마디껍질과황토섬유
+physalis|DD9D27|967025|F4C150|86693D|BDB066|황금종이등과선명주황열매
+longan|BD8E51|80643B|F0DCB7|3B3441|D1B175|황토반구껍질과검은씨
+soursop|42896A|2B614D|DCE2C0|63604B|7CB486|청록연가시와백록과육
+breadfruit|8BA438|5A742D|DFD09A|69724B|B8C965|레몬녹색벌집과노란절단면
+jujube|A13A3D|6F2B35|E2C77F|72422C|C36A4E|적갈대추피와크림살
+ date_fruit|78413B|4C3031|BA8D59|392C2F|AE6D48|버건디말린주름과황금핵
+olive_fruit|315F62|23444E|A9BB7B|594B36|6B9293|청회올리브껍질과연두속
+ackee|CF4D37|8F302E|E6CB67|2D303E|EAA955|주홍세갈래껍질과검은씨
+bael|C1A247|897735|E2AC42|72512F|D3C37B|황올리브단단한껍질과오렌지방
+medlar|92533E|603E34|C99568|513A31|A67B57|적갈벌어진받침과황토살
+loquat|EDAC28|B27621|F3CB63|764C2E|E8C64C|밝은오렌지타원과큰갈색씨
+salak|9C3E36|672F2C|E6CCA2|432D2C|C7774F|적갈뱀비늘과크림세쪽
+santol|C59D6D|8C704D|E6D3B3|705242|CABE8D|구리황토솜털과백색섬유
+langsat|D3BF86|9C8B5C|EEE4B9|7F7150|B8BB72|회금색군집껍질과투명방
+jabuticaba|46315F|2C2943|D3B9C8|443641|6C5A89|먹보라줄기열매와로즈백육
+sapodilla|AC7E50|745C3A|D7AB72|42352D|C09A65|황갈까슬껍질과카라멜속
+mamey_sapote|A15338|6F3B2D|E7834F|42312D|C96B44|적갈큰타원과선명연어속
+abiu|E7C026|A58924|F0DCA0|674A33|D8A64B|레몬뾰족과피와투명크림속
+canistel|DFA12E|9B6E26|F2CB51|6E4C2E|E8B83C|황금달걀형과분질노랑살
+lucuma|849646|546B35|D7A14B|6E4D36|A8B16E|올리브얇은껍질과호박속
+feijoa|4B9B79|2D6A5D|CFE1AD|748C62|83BE96|청록타원껍질과옥색젤방
+pepino|CEBF6F|8B7C5F|E7D790|83517F|B99ABB|연한황금과피의자주세로띠
+tamarillo|BB374E|7E293E|E77849|713943|E9A13E|루비달걀껍질과오렌지씨방
+horned_melon|DE7D26|955024|85BC65|486D48|F0B34E|선명오렌지뿔과초록젤
+finger_lime|7E346A|50294E|B1D28B|68663E|D5BE72|진자주가는과피와연두구슬속
+buddhas_hand|E9CD26|A28D24|F1E48C|7D823F|BEC65D|선명레몬여러손가락과녹색꼭지
+rose_apple|D84E75|943451|EDB0BE|754459|75A673|진로즈종모양과연분홍속
+bilimbi|87B63F|528338|D6D998|738C55|B8D466|레몬녹색능선과연두종자방
+ambarella|9AB14C|687D38|E1C565|7D6942|BED083|황록매끈껍질과황금가시핵
+sea_buckthorn|E89422|A25D1E|F2C25F|7C5B3D|769A81|주황작은송이와청록긴잎
+blackcurrant|3D315C|282844|AD879D|4D3C52|66885A|먹인디고별받침과자주과육
+redcurrant|D52A49|8C253E|EE728D|693348|87A857|맑은루비송이와로즈속
+ gooseberry|9BBC57|658F42|DAE1A1|738C5D|B9D27F|연두공의청록세로맥
+saskatoon|59538E|3B3B6A|A996BD|534564|8F86AD|블루보라별받침과로즈씨
+hawthorn|BD3F37|7E2B2D|E4B47E|684130|D66E46|붉은작은이과와황금핵
+mulberry_fruit|873D73|58294F|C581A4|453345|A56393|자주작은알연결과로즈틈
+cloudberry|E7B12C|A87925|F0CE6E|7E6D40|B9BD61|황금여러방열매와녹색받침
+lingonberry|B82849|7A2540|E18D9A|613349|739A63|진홍광택공과연분홍속
+cranberry|9C2C59|672644|DB7D9C|5D344D|B84868|버건디긴공과로즈빛단면
+'''
+PALETTES={}
+for line in _ROWS.strip().splitlines():
+ k,*v=[x.strip() for x in line.split('|')];PALETTES[k]=dict(zip(('body','shell','inner','seam','accent','basis'),v))
+COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
+def geometry(spec,color,base_parts):
+ if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
+ p=PALETTES[spec.key];mod=_v2._b02 if spec.key in _v2._b02.SUBJECTS else _v2._old
+ raw=_v2.geometry(spec,_MARKER,mod.geometry(spec,_MARKER));parts=[]
+ for mesh,c,m,r in raw:
+  rr,g,bl=map(float,c)
+  if _same(c,_MARKER):role='body'
+  elif g>rr*1.15 and g>bl*1.10:role='accent'
+  elif max(c)<.13:role='seam'
+  elif min(c)>.48:role='inner'
+  elif rr>.25 and g<rr*.48:role='shell'
+  elif rr>g*1.3 and g>bl*1.2:role='seam'
+  else:role='inner'
+  parts.append((mesh,_rgb(p[role]),m,r))
+ return parts
+INTEGRATION={'candidate_only':True,'live_modules_changed':False,'no_triangle_splitting':True,'global_scope_complete':False}
+_FRUIT_GEOM=geometry
+def geometry(spec,color,base_parts):
+ parts=_FRUIT_GEOM(spec,color,base_parts)
+ if spec.key=='buddhas_hand':
+  p=PALETTES[spec.key];b=_Builder(_rgb(p['body']))
+  b.tube([(0,-25,0),(0,-32,0),(3,-36,0)],1.1,_rgb(p['accent']))
+  b.blade((0,-28,0),-.7,3,12,_rgb(p['accent']),1)
+  return parts+b.finish()
+ return parts
--- before/src/botanical_inventory_shape46.py
+++ after/src/botanical_inventory_shape46.py
@@ -0,0 +1,150 @@
+"""Inventory GPU follow-up: seven complete structural replacements.
+Preserves identities, source modules and palettes. No date/catalog mutations.
+"""
+import math
+from types import MappingProxyType
+import botanical_visual46 as _base
+import botanical_flowers46 as _flowers
+import botanical_fruits46 as _fruits
+from decade_botanical_b02_46 import _Builder
+_KEYS=('comfrey','solomons_seal','lily_of_valley','durian','jackfruit','soursop','breadfruit')
+PALETTES={k:(_flowers.PALETTES[k] if k in _flowers.PALETTES else _fruits.PALETTES[k]) for k in _KEYS}
+COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
+def _rgb(h):return _base._linear('#'+h)
+def _bell(b,pos,r,l,body,lip,angle=0,frill=5):
+ q=_Builder(body)
+ q.profile([(0,0),(r*.25,-.5),(r*.7,-l*.3),(r,-l*.78),(r*.94,-l),(r*.70,-l),(r*.58,-l*.3),(0,-.4)],color=body)
+ for j in range(frill):
+  t=j*math.tau/frill;q.ball((r*.85*math.cos(t),-l,r*.85*math.sin(t)),(r*.30,.45,r*.30),lip)
+ b.parts+=_base._copy_pose(q.finish(),(.32,0,angle),pos=pos)
+def _blade_vein(b,pos,ang,w,l,body,vein,curl=2):
+ b.blade(pos,ang,w,l,body,curl)
+ b.tube([(pos[0]-r*math.sin(ang),pos[1]+r*math.cos(ang),pos[2]+curl*(r/l)**2+.8) for r in b.np.linspace(1,l*.94,25)],.20,vein)
+def _flower(b,k,p):
+ body=_rgb(p['body']);inside=_rgb(p['inner']);green=_rgb(p['shell']);dark=_rgb(p['accent']);np=b.np
+ if k=='comfrey':
+  # Symphytum has broad rough basal leaves and a coiled scorpioid cyme,
+  # rather than a straight string of bells suspended from a semicircle.
+  b.tube([(-7,-31,0),(-5,-8,0),(1,9,0),(11,18,0),(23,14,0),(26,6,0)],1.0,green)
+  for pos,ang,w,l in [((-7,-30,-5),-.72,8,39),((-7,-29,-7),.58,7,33),((-5,-16,-6),-.95,6,27)]:
+   _blade_vein(b,pos,ang,w,l,green,inside,3)
+   for j in range(7):
+    r=5+j*3;x=pos[0]-r*math.sin(ang);y=pos[1]+r*math.cos(ang)
+    for ss in (-1,1):b.tube([(x+ss*w*.55,y,0),(x+ss*(w*.55+.6),y+.5,1)],.10,inside)
+  for pos,r,l,angle in [((4,11,1),3.4,9,-.20),((12,16,2),3.9,10,.12),((20,13,3),3.5,9,.38),((24,6,3),2.8,8,.55)]:
+   b.tube([(pos[0]-2,pos[1]+3,0),pos],.35,green);_bell(b,pos,r,l,body,inside,angle,5)
+  for x,y,s in [(22,4,2.1),(20,1,1.7),(17,1,1.3)]:b.ball((x,y,3),(s,s*1.3,s),body)
+ elif k=='solomons_seal':
+  # Polygonatum's leafy arch is built from alternating leaves at each node;
+  # flowers occur in separated pairs beneath those actual nodes.
+  pts=[(-28+56*u,-22+47*math.sin(u*math.pi*.7),0) for u in np.linspace(0,1,80)];b.tube(pts,1,green)
+  for j,u in enumerate((.13,.29,.46,.63,.80,.95)):
+   x=-28+56*u;y=-22+47*math.sin(u*math.pi*.7)
+   _blade_vein(b,(x,y,-3),-.9 if j%2 else .7,5,20-j*.6,green,inside,2)
+   if j in (1,2,3,4):
+    for ss in (-1,1):
+     px=x+ss*2.5;b.tube([(x,y,1),(px,y-5,2)],.3,green);_bell(b,(px,y-5,2),1.8,8,body,_rgb('79A45A'),ss*.07,6)
+  b.tube([(-28,-22,0),(-31,-33,0)],1.1,green)
+ else:
+  # Convallaria: two large sheathing basal leaves, a narrow raceme carrying
+  # six rounded bells down one side, with no shared umbrella-like arch.
+  _blade_vein(b,(-5,-33,-5),-.29,10,61,green,inside,5)
+  _blade_vein(b,(-5,-33,-7),.43,10,53,green,inside,4)
+  b.tube([(-3,-31,0),(-1,-4,0),(0,20,0),(7,31,0)],.65,green)
+  for j,(x,y,r) in enumerate([(6,27,2.3),(5,19,3),(5,10,3.7),(4,0,4.2),(3,-10,4.6),(2,-19,4.4)]):
+   b.tube([(0,y+4,1),(x,y+2,3),(x+2,y,4)],.25,green)
+   # Short near-spherical bells with rolled white teeth distinguish this
+   # species from comfrey's much longer straight purple tubes.
+   _bell(b,(x+2,y,4),r,r*1.1,body,inside,-.12,6)
+
+def _boat(b,pos,rx,ry,rz,outer,inner):
+ # An open fruit husk with a thick cut rim and a real concave inside.
+ np=b.np;pts=[];ix=[]
+ for j in range(29):
+  t=-math.pi/2+j/28*math.pi
+  for q in range(17):
+   u=q/16*math.pi;pts.append((pos[0]+rx*math.cos(t)*math.cos(u),pos[1]+ry*math.sin(t),pos[2]-rz*math.cos(t)*math.sin(u)))
+ for j in range(28):
+  for q in range(16):o=j*17+q;n=o+17;ix.extend((o,n,o+1,o+1,n,n+1))
+ b.mesh(pts,ix,outer)
+ # The inner skin follows the outer hull, remaining visible through the opening.
+ v=[(pos[0]+(x-pos[0])*.91,pos[1]+(y-pos[1])*.94,z+.7) for x,y,z in pts];b.mesh(v,ix,inner)
+ for ss in (-1,1):b.tube([(pos[0]+ss*rx*math.cos(t),pos[1]+ry*math.sin(t),pos[2]+.5) for t in np.linspace(-math.pi/2,math.pi/2,60)],.65,inner)
+
+def _fruit(b,k,p):
+ a=_rgb(p['body']);flesh=_rgb(p['inner']);detail=_rgb(p['accent']);np=b.np
+ if k=='durian':
+  # Three thick opened husk valves, each containing a few large cream arils.
+  for cx,cy,angle,scale in [(-15,2,-.38,.83),(14,0,.42,.86),(0,-9,0,.78)]:
+   q=_Builder(a);_boat(q,(0,0,0),11,28,7,a,flesh)
+   for j in range(5):q.ball(((-1)**j*2,-17+j*8,1),(6.5,7.5,3.4),flesh)
+   for side in (-1,1):
+    for j in range(12):
+     t=-1.35+j*.24;x=side*10*math.cos(t);y=27*math.sin(t)
+     q.tube([(x,y,-1),(x+side*3.5,y+1,-1.8)],.7,detail)
+   b.parts+=_base._copy_pose(q.finish(),(0,0,angle),(scale,scale,scale),(cx,cy,0))
+  b.tube([(0,18,-4),(0,33,-4)],1.8,detail)
+ elif k=='jackfruit':
+  # Huge elongated lengthwise section: dense tiny pebbled skin surrounds
+  # a white fibrous axis and many separate golden bulbs, not durian's few pods.
+  _boat(b,(0,0,0),31,16,9,a,_rgb('D6CF9B'))
+  b.ball((0,0,2),(25,3,1.5),_rgb('E4DCAE'))
+  for row in (-1,1):
+   for j in range(10):
+    x=-25+j*5.5;y=row*(7+2*math.sin(j*.3));b.ball((x,y,3),(3.2,5.3,2),flesh)
+    b.tube([(x,y-2,5),(x+.2,y+2,5)],.22,detail)
+  for j in range(120):
+   t=j*2.4;x=31*math.cos(t);y=16*math.sin(t);b.ball((x,y,-1),(1.0,1.0,.7),detail if j%5 else a)
+  b.tube([(-31,0,0),(-39,1,0)],2,detail)
+ elif k=='soursop':
+  # Asymmetric curved heart tapering to one side, sparse soft hooked spines.
+  pts=[];ix=[]
+  for row in range(33):
+   ph=row/32*math.pi;y=28*math.cos(ph);r=math.sin(ph)**.8;cx=6*(1-row/32)**2
+   for j in range(41):t=j*math.tau/40;pts.append((-9+cx+16*r*math.cos(t),y,13*r*math.sin(t)))
+  for row in range(32):
+   for j in range(40):o=row*41+j;n=o+41;ix.extend((o,n,o+1,o+1,n,n+1))
+  b.mesh(pts,ix,a)
+  for j in range(65):
+   ph=.25+(j+.5)/65*(math.pi-.5);t=j*2.4;y=28*math.cos(ph);r=math.sin(ph)**.8;cx=-9+6*(1-ph/math.pi)**2;x=cx+16*r*math.cos(t);z=13*r*math.sin(t)
+   b.tube([(x,y,z),(x+2*math.cos(t),y+2,z+2*math.sin(t)),(x+2.7*math.cos(t),y+2.6,z+1.6*math.sin(t))],.27,detail)
+  # A detached long triangular slice displays white flesh and flat black seeds.
+  q=_Builder(flesh);q.wedge([(-6,-21),(8,-18),(3,23)],5,flesh)
+  for j in range(9):z=-16+j*4.2;q.ball(((-1)**j*2,3,z),(1,.25,2),_rgb('343743'))
+  b.parts+=_base._copy_pose(q.finish(math.pi/2),(0,0,-.15),pos=(23,-3,3))
+  b.tube([(-8,27,0),(-11,35,0)],1.2,detail)
+ else:
+  # Breadfruit's skin has shallow polygonal areoles, never thorn cones.
+  b.ball((-9,5,-2),(22,22,21),a)
+  for row in range(7):
+   y=-12+row*5
+   for j in range(7):
+    x=-24+j*5+(row%2)*2.5;d=(x+9)**2+(y-5)**2
+    if d>19**2:continue
+    z=-2+21*math.sqrt(max(0,1-d/22**2));verts=[]
+    for q in range(7):t=q*math.tau/6;xx=x+2.5*math.cos(t);yy=y+2.5*math.sin(t);dd=(xx+9)**2+(yy-5)**2;zz=-2+21*math.sqrt(max(0,1-dd/22**2))+.25;verts.append((xx,yy,zz))
+    b.tube(verts,.17,detail)
+  q=_Builder(flesh);polygon=[(0,0)]+[(23*math.cos(t),23*math.sin(t)) for t in np.linspace(-.8,.85,30)];q.wedge(polygon,7,flesh)
+  for j in range(12):t=-.8+j*1.65/11;q.tube([(21*math.cos(t),4,21*math.sin(t)),(23*math.cos(t),4,23*math.sin(t))],.5,a)
+  b.parts+=_base._copy_pose(q.finish(math.pi/2),(0,0,-.25),pos=(15,-15,8))
+  b.tube([(-9,27,-2),(-11,35,-2)],1.4,detail)
+
+def geometry(spec,color,base_parts=None):
+ if spec.key not in COLORS:raise KeyError(spec.key)
+ p=PALETTES[spec.key];b=_Builder(_rgb(p['body']))
+ if spec.key in {'comfrey','solomons_seal','lily_of_valley'}:_flower(b,spec.key,p)
+ else:_fruit(b,spec.key,p)
+ parts=b.finish();np=b.np;xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
+ for (v,ix),c,m,r in parts:
+  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
+ return out
+REASONS={
+ 'comfrey':'큰 거친 뿌리잎+말린 전갈형 꽃차례+긴 보라 통꽃',
+ 'solomons_seal':'실제 줄기 각 마디의 어긋난 잎과 분리된 쌍꽃',
+ 'lily_of_valley':'두 큰 잎집과 한쪽 수직 총상꽃차례, 짧고 둥근 6갈래 종',
+ 'durian':'크고 적은 크림 과육을 담은 가시 껍질 3판 전개',
+ 'jackfruit':'넓고 긴 가로 절단면, 흰 섬유 축과 많은 독립 황금 과육',
+ 'soursop':'굽은 비대칭 심장형 몸과 성긴 연한 갈고리, 검은 씨의 긴 흰 절편',
+ 'breadfruit':'가시 없는 얕은 다각형 표피와 단단한 크림 부채꼴 절편',
+}
+INTEGRATION={'candidate_only':True,'source_modules_modified':False,'new_material_count':0,'replacement_keys':list(_KEYS),'gpu_review_status':'pending_parent'}
--- before/src/botanical_organs_meals46.py
+++ after/src/botanical_organs_meals46.py
@@ -0,0 +1,322 @@
+"""V4 third review candidate: plant organs, remaining seeds and savory foods.
+Named material palettes and whole anatomical parts; no triangle patch painter.
+"""
+import math
+from types import MappingProxyType
+import botanical_visual46 as _v2
+from decade_botanical_b02_46 import _Builder
+_MARKER=(.12345,.54321,.23456)
+def _rgb(h):return _v2._linear('#'+h)
+def _same(a,b):return max(abs(float(x)-float(y)) for x,y in zip(a,b))<2e-5
+_ROWS='''
+pitcher_plant|B74C68|68384F|DAA668|553848|639B63|진홍포충통과황금안벽
+sundew|9D4869|642D59|D498BE|663046|74A34F|로즈점액촉수와초록잎
+venus_flytrap|509E49|2D713F|D66B76|7B3B55|B6CB55|초록턱과진분홍포충면
+balloon_milkweed|B9CF71|6E9A5D|E5DCA8|8E637B|699A73|연두풍선과자주봉합
+venus_slipper_fern|2E816D|205752|9CB684|325A63|68AC8B|청록갈래잎과녹백맥
+staghorn_fern|618B9E|3C6175|BDCEBA|586A77|829D70|청회색사슴뿔엽과갈색받침
+horsetail|719C38|46682C|BED86B|7D5344|91B14B|올리브마디와금색절간
+cycad_cone|B77234|77492B|D4B965|604334|7A9A54|적동큰포자구과와황금비늘
+pine_cone|7B4E35|493A31|BB8B50|44302C|9C6B45|짙은목재비늘과호박절단
+cotton_boll|E6DCCA|927B60|FAF0DB|745242|56896A|흰목화솜과갈색열린방
+wheat_ear|D9B12A|956B26|F0D36F|6F7043|A6B25D|황금이삭과올리브까락
+barley_ear|A0B76C|5B8B67|D8D7A0|577B8C|75A99F|청록까락과연두낟알
+rice_panicle|C69C57|8D6541|EAD3A6|687B67|B58277|로즈황토늘어진낟알
+sorghum|A33D4A|6A293C|DE9853|543F3D|759653|적갈구형곡립의밀집송이
+millet|B9AD35|78742D|E0CE76|5D6E47|A2B75A|레몬올리브구슬곡식
+foxtail_grass|8B6E9D|5E4D78|C1A0BF|526C67|91A875|자주회색털꼬리와청록줄기
+cattail|965333|5D382B|CB9A61|415D4A|64915F|적갈곤봉과올리브긴잎
+papyrus|398D88|225E64|9FC5AC|4E6775|64B99B|터키색산형가지와밝은끝
+lotus_seedpod|8A9A4D|536C40|C6BA78|59665F|A6B174|청올리브벌집씨방
+poppy_seedpod|7D9EA7|516879|BAC9BE|8A5B79|A7B997|청회색구와자주왕관
+maple_samara|CA774F|844834|E8B87E|714F37|B9A64F|구리쌍날개와금빛씨
+sycamore_ball|9E694A|654337|CE9C6D|54424C|B5884A|적갈씨구의자주홈
+aloe_vera|449780|2B685F|AAD1AE|7A5872|78B6A0|옥색육질창잎과로즈가시
+agave|4F7B9B|33516E|A8BCC6|97614C|759EAE|은청색긴창과구리끝
+ echeveria|B488B0|755D84|E0BBCB|78526E|86B49E|로즈보라로제트와연두중심
+haworthia|346951|244C40|C6DDC3|485D6E|74A68E|깊은녹색삼각잎과흰띠
+lithops|B6A17C|7C6F58|D2C9A4|65475D|A97B87|모래색쌍둥이몸과자주균열
+saguaro|41856A|2C5C55|8AB994|826A43|709E80|청녹기둥과황동능선
+barrel_cactus|BDCB43|7B963A|E2DC7E|AA7445|D5AD55|황록구와적동가시
+prickly_pear|729E91|446F73|B7D0AD|B25C78|8FB693|청록납작패드와로즈가시
+fishbone_cactus|55975E|326A50|A3C77C|687A58|7EB08B|비취지그재그잎과황록중륵
+rhipsalis|82B643|4F8A3C|C8D771|726542|9CC05A|연두가는연결절간
+baseball_plant|9092B8|5D628C|C4C4C8|955A7B|9FB5A0|라벤더둥근능선과로즈봉합
+pony_tail_palm|A87C4F|71513B|D1B78B|5B6046|5C9478|구리팽대줄기와청록실잎
+ air_plant|89B8C1|587E99|D4DFD5|9D7BA2|AED0C6|은하늘방사잎과로즈기부
+spanish_moss|A2B5AB|687D82|D5DCCC|85728B|B9C3AD|은녹늘어진실과청회그늘
+resurrection_plant|B08254|79563F|D4B278|5C6853|6F9B68|적갈말린볼과연두새순
+clubmoss|66A165|3A704F|ADD395|546C4D|8FBE76|비취작은비늘가지
+quillwort|548D9E|365F7F|A6C4C8|71678B|80ACA9|청색송곳잎과보라기부
+welwitschia|809876|506F63|BBBC8E|866A5A|94B18C|회녹두띠잎과황토목질관
+baobab_pod|A8623B|72432D|E1C69A|57483E|C68C58|적동털열매와흰섬유속
+kapok_pod|8C7741|5D542E|E4DCC1|514637|B8A66C|올리브긴껍질과백색솜
+sweetgum_ball|9C5265|683A4E|C7928C|543A4B|BE7B77|자주단단한가시공
+ eucalyptus_capsule|76949C|4B657B|B8C2B3|7F5C72|8EAE9F|청회색나무컵과로즈개구
+ acacia_pod|B16C41|75452D|DFC17A|6E3D3E|759452|구리마디포드와황금씨
+wisteria_pod|A39DB4|6D6887|D1C6BA|6D4A67|98AD8D|연보라벨벳포드와자주봉합
+hakea_pod|7D5942|503C35|C19965|65444C|9E7B55|짙은나무쌍입과황금내벽
+banksia_cone|B48E3E|78602D|D4BF80|5E4C40|9FA65E|황동눈구멍구과와검은틈
+sycamore_seed|CB9358|8B613B|E8C593|715946|B5A67B|구리긴단날개와황토씨
+ash_samara|6E9C82|456B64|BDCCA7|7A6A51|99BA89|옥색가느다란날개와황금씨
+elm_samara|B7C342|7E922E|DFDC8B|756447|9BAA57|레몬원형날개와짙은씨중심
+bladder_senna|D09282|8F626B|E7C0A2|6E4D66|A3AE6D|로즈부푼막과자주봉합
+cardamom_pod|6FA44D|3E743D|C4CC8D|5E453E|A3BD66|초록세능선과검은작은씨
+star_anise|A34F36|703329|D19754|462E2C|CC7944|적갈여덟방별과황금씨
+sacha_inchi|4C8985|2F5F64|CBBF80|756344|94B4A1|청록별꼬투리와황동알
+moringa_seed|D4C7A4|A18F6F|EEE1B9|6F624C|BCB585|상아세종이날개와갈색심
+quinoa_panicle|C04B77|83345C|ED9EAF|536550|A7AF57|진로즈가지와레몬알
+buckwheat_seed|62506B|413C50|B8A879|7D5C46|9A7E88|먹보라삼각씨와황토능선
+pomegranate_aril|C9234E|7F253E|EC6584|552D47|F2C4A3|루비투명씨와로즈핵
+rice_grain|E2DCC4|8A9FAD|F6EBD3|8291A4|C4B66E|백금쌀과청회색배아홈
+barley_grain|C3A34C|7A6C37|E5D19B|6D584B|A9B37C|황토곡립과올리브능선
+maize_kernel|EBB524|A16E21|F3D45C|886231|D88728|선명옥수수황금과호박배아
+rice_ball|E4DED0|7E9690|F8EBD1|283F43|59966E|백미삼각과먹청김
+sushi_nigiri|C7734A|814A36|ECE0BF|A0433A|5B8E64|연어코랄편과아이보리쌀
+maki_roll|2F6D63|214B48|E7DDAD|273B43|C7474D|깊은청록김과노랑쌀빨간속
+kimbap|484B67|2D354F|ECE0B0|223B40|DD9A2C|남청김과황금단무지
+bibimbap|A25A3D|683B32|DCD3B4|385D78|BB333E|테라코타사발과색채나물
+ tteokbokki|D3382A|8B2E28|F0B674|543C32|54825B|주홍소스와밝은떡
+mandu|D5D4B4|8C9D88|EEE1BA|6B786E|628D7C|녹백주름반달과청록봉합
+baozi|E1CBD7|9A7E97|F1E0CC|7A5577|B998AB|연한로즈흰반죽과보라꼭지주름
+siu_mai|E0B52C|9B7826|F3D36D|8D3C49|CA6570|노랑꽃컵과로즈속
+zongzi|326E50|234C3F|D2CE92|B59150|72965A|짙은잎삼각과황금묶음
+spring_roll|B99B43|80692E|DFCC88|685035|849E58|올리브황토얇은관과볶은끝
+samosa|D0922C|8F5D23|EBC274|70502C|B5A04A|호박각뿔과황금봉합
+empanada|C77337|84472D|E5AB67|633B32|D99354|구리반달과찝은어깨
+pizza_slice|D7A22B|8D6226|F0C86F|87422D|CD353C|황금삼각치즈와빨간토마토
+ taco|E0C133|9A7B27|F0D77A|376C58|C74B3B|레몬접힘과청록속채소
+burrito|BCB79A|81816C|E7D6AB|4A685C|BC533F|회밀색또띠아와루비단면
+falafel|819B3A|526B30|C1BE6A|526148|A5B64A|올리브튀김과초록속
+hummus|C9AD7B|8C774F|E9D2A1|796341|AE7244|병아리콩크림과파프리카홈
+couscous|DBBF67|94783C|EBDC9D|726548|A2A267|밝은노랑알곡과올리브그릇
+paella|DB9B24|926126|F1CA60|2D5B6B|7DA53E|사프란밥과남청팬
+ramen|B33932|7C292D|ECC66F|2F3647|659B50|진홍라멘그릇과금색국물
+pho|348C88|215C64|D7DDB5|35666B|A1C363|터키색넓은접시와하얀납작면
+udon|4B4D92|313366|EEE0B7|6B3A3B|D69431|남보라각진우동그릇과굵은면
+pad_thai|CB8A32|89562B|E8C275|754631|A0B452|호박볶음면과레몬땅콩
+bibim_noodles|B82D4F|792940|E16A72|376467|80AC59|루비비빔소스와청록그릇
+korean_pancake_scallion|67A555|3C7441|D7C46F|715E37|94C869|녹색파전과황금바삭테두리
+japchae|87503D|5A3731|C48A62|4E705B|D3783D|붉은갈색투명당면과초록줄기
+risotto|D8C681|929763|EEE0AA|4D7E7C|B8A75A|레몬크림밥과청록사발
+arancini|D87924|964519|F3BA58|79392A|DCA43C|오렌지튀김구와황금쌀단면
+omurice|E3B92A|9D7821|F2D573|9C353D|D14A3D|선명노랑달걀돔과진홍케첩
+jumeok_bap_cylinder|B1B894|768773|E0DDAD|345D55|D29149|회녹쌀원통과김띠
+congee|DDD7D2|8BA5AD|F2E7CF|5E7F8F|87A775|청백죽과회청도자기
+polenta|E9C22E|A78326|F3DC77|8E6236|D7A13E|레몬옥수수원뿔대와황금면
+ tabouleh|409165|29694F|ACCB87|835B42|C24B52|초록잘게썬허브와붉은토마토
+biryani|C28C39|815C2D|E4B854|693C56|A58E52|황금향신밥과자주그릇
+nasi_tumpeng|C8B42A|8B7723|E6D46A|4D6E50|DF9645|레몬밥원뿔과초록받침
+soba|9B8878|665F59|CCBFA6|3C5967|75A689|회갈메밀면과남청접시
+naengmyeon|7F9DAF|536E89|D2D8C5|81596C|B6AA66|청회차가운그릇과자주메밀면
+kalguksu|D4C6A1|7D9F9F|EEE0BB|466F77|77A372|밀백칼면과청옥그릇
+jajangmyeon|463833|292A2E|B69967|5A3E41|6DAD72|흑갈짜장과비취오이
+laksa|D66B28|964122|EEAA54|5A3545|8AA65E|선명주황코코넛국물과자주소스
+bun_cha|A7794B|704D37|DFCAA4|42796A|A3BC6A|구리구운고기와청록허브
+pierogi|C8BFAD|8D837A|E9DAC0|707F78|BA8A51|회밀색반달과황금구움점
+khinkali|E3D6C2|9A8F89|F1E2CD|686B78|B39B86|백밀주름주머니와청회꼭지
+manti|D2C0A4|8D7B67|EADAC0|864945|C37B63|황토작은꽃주름과로즈소스
+pelmeni|C8D2C0|819784|E7E6C7|5F8477|A6B89A|연녹백작은고리와초록허브
+chebureki|BC6B31|7B4527|E4AD62|5D3B2F|D18E4C|적동큰반달과짙은튀김점
+kibbeh|915B37|5D3D2D|BF8D54|44382F|7A9854|짙은호두색방추와초록허브
+borek|D5A047|926D30|E9CC89|74593C|A19C5C|황금긴말이의파삭한층
+spanakopita|9BA341|667A35|D2CA79|446D47|B8B85B|올리브삼각반죽과초록시금치
+quiche|C58F43|855C2C|E5C276|714B35|A7A45B|황동타르트와노랑커스터드
+calzone|B47B42|7A512E|DDAD72|704631|C89556|갈색접힌돔과밀가루칼집
+'''
+PALETTES={}
+for line in _ROWS.strip().splitlines():
+ k,*v=[x.strip() for x in line.split('|')];PALETTES[k]=dict(zip(('body','shell','inner','seam','accent','basis'),v))
+COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
+
+def _grain(spec):
+ import numpy as np
+ k=spec.key
+ if k not in {'wheat_ear','barley_ear','rice_panicle','sorghum','millet','foxtail_grass'}:return None
+ p=PALETTES[k];b=_Builder(_rgb(p['body']));body=_rgb(p['body']);shell=_rgb(p['shell']);inner=_rgb(p['inner']);accent=_rgb(p['accent'])
+ if k=='wheat_ear':
+  # Two diagonally opposed compact ears; paired large wheat kernels.
+  for x,off,sign in [(-12,-7,-1),(13,8,1)]:
+   b.tube([(x+sign*y*.18,y+off,0) for y in np.linspace(-31,27,35)],.7,accent)
+   for j in range(8):
+    y=-8+j*4
+    for ss in (-1,1):
+     xx=x+sign*y*.18+ss*3;b.ball((xx,y+off,0),(2.8,4.3,1.8),body if ss<0 else inner)
+     b.tube([(xx,y+off+2,0),(xx+ss*3,y+off+8,0)],.15,shell)
+ elif k=='barley_ear':
+  # One horizontally swept spindle with very long fine radiating awns.
+  b.tube([(-30,-12,0),(-12,0,0),(24,12,0)],.8,accent)
+  for j in range(11):
+   x=-16+j*3.5;y=x*.35
+   for ss in (-1,1):
+    b.ball((x,y+ss*2,0),(3,2,1.7),body)
+    b.tube([(x,y+ss*3,0),(x+8,y+ss*(14+j*.4),0)],.17,inner)
+ elif k=='rice_panicle':
+  # A single heavy branching arch, dangling grains rather than an upright ear.
+  b.tube([(-22,-31,0),(-21,2,0),(-13,24,0),(5,28,0),(22,15,0)],.7,accent)
+  for j in range(8):
+   x=-15+j*5;y=26-.06*(x+3)**2;b.tube([(x,y,0),(x+2,y-11,0),(x+7,y-19,0)],.3,shell)
+   for q in range(4):b.ball((x+1+q*1.7,y-9-q*4,0),(1.5,3,1),body if q%2 else inner)
+ elif k=='sorghum':
+  b.tube([(0,-32,0),(0,10,0)],1.4,accent)
+  for j in range(130):
+   a=j*2.399;h=j/129;r=15*math.sin(math.pi*h)**.7;b.ball((r*math.cos(a),-2+34*h,r*math.sin(a)),(1.8,2,1.6),body if j%4 else inner)
+ elif k=='millet':
+  for side in (-1,1):
+   b.tube([(side*3,-31,0),(side*8,-2,0),(side*18,20,0),(side*24,12,0)],.7,accent)
+   for j in range(65):
+    a=j*2.399;u=j/64;r=5*math.sin(math.pi*u);b.ball((side*(8+16*u)+r*math.cos(a),-1+26*u-12*u*u,r*math.sin(a)),(1.4,1.6,1.4),body if j%3 else inner)
+ else:
+  # A curved fuzzy foxtail, with hundreds of fine radial bristles.
+  b.tube([(-18,-30,0),(-6,-8,0),(9,7,0),(19,25,0)],.65,accent)
+  for j in range(120):
+   u=j/119;a=j*2.399;r=5*math.sin(math.pi*u)**.4;x=-7+26*u;y=-8+33*u
+   b.ball((x+r*math.cos(a),y,r*math.sin(a)),(1.8,2,1.4),body)
+   b.tube([(x+r*math.cos(a),y,r*math.sin(a)),(x+(r+5)*math.cos(a),y+1,(r+5)*math.sin(a))],.12,inner)
+ return b.finish()
+
+def _noodle(spec):
+ import numpy as np
+ k=spec.key
+ if k not in {'ramen','pho','udon'}:return None
+ p=PALETTES[k];b=_Builder(_rgb(p['body']));body=_rgb(p['body']);inside=_rgb(p['inner']);dark=_rgb(p['seam']);accent=_rgb(p['accent'])
+ if k=='ramen':
+  b.profile([(0,-24),(12,-24),(23,-11),(25,9),(24,11),(21,6),(19,-6),(0,-8)],color=body)
+  b.ball((0,-2,0),(22,1,22),_rgb('CB8E29'))
+  for j in range(15):
+   a=j*.77;r=4+j*.95;b.tube([(r*math.cos(t),1+.3*math.sin(t*8),r*math.sin(t)) for t in np.linspace(a,a+math.pi*1.4,70)],.55,inside)
+  b.ball((10,3,1),(7,1.3,9),_rgb('EEE3BD'));b.ball((10,4.3,1),(3.4,.5,4.4),_rgb('E7AD24'));b.box((-12,8,-10),(9,17,1.2),dark)
+  for j in range(4):b.ring((-4+j*3,3,11),1.3,.4,accent)
+ elif k=='pho':
+  b.profile([(0,-14),(16,-14),(31,-1),(32,5),(30,6),(26,-1),(16,-7),(0,-7)],color=body)
+  b.ball((0,-4,0),(28,1,28),_rgb('B8AA6E'))
+  for j in range(10):
+   z=-13+j*3;b.tube([(x,0,z+2*math.sin(x*.14+j)) for x in np.linspace(-21,21,70)],.65,inside)
+  for j in range(5):b.blade((-15+j*6,1,12),j*.6,3,10,accent,1)
+  b.ball((15,2,-10),(8,.6,6),_rgb('AA7056'));b.ring((-18,3,-12),5,.8,_rgb('C6D576'))
+ else:
+  # Square lacquer container, not a third circular soup bowl.
+  b.box((0,-10,0),(52,5,42),body)
+  for x in (-25,25):b.box((x,-2,0),(3,18,43),body)
+  for z in (-20,20):b.box((0,-2,z),(49,18,3),body)
+  b.box((0,-2,0),(46,1,36),_rgb('A3713F'))
+  for j in range(6):
+   b.tube([(-20+40*u,2,(-13+j*5)+2.2*math.sin(u*math.tau)) for u in np.linspace(0,1,100)],1.45,inside)
+  b.tube([(-15,5,-10),(-5,6,0),(7,5,11)],3.3,_rgb('D5A12C'))
+  for j in range(3):b.box((10+j*3,5,-7+j*3),(1.7,1,9),accent,angle=.45)
+ return b.finish(.75)
+
+def _raw(spec):
+ parts=_grain(spec)
+ if parts is not None:return parts,True
+ parts=_noodle(spec)
+ if parts is not None:return parts,True
+ mod=_v2._b02 if spec.key in _v2._b02.SUBJECTS else _v2._old
+ return _v2.geometry(spec,_MARKER,mod.geometry(spec,_MARKER)),False
+
+def _role(spec,c):
+ if _same(c,_MARKER):return 'body'
+ r,g,b=map(float,c)
+ if g>r*1.15 and g>b*1.10:return 'body' if spec.key in _PLANTS else 'accent'
+ if max(c)<.13:return 'seam'
+ if min(c)>.48:return 'inner'
+ if r>.25 and g<r*.48:return 'accent'
+ if r>g*1.3 and g>b*1.2:return 'shell'
+ return 'inner'
+_PLANTS=set(list(PALETTES)[:62])
+def geometry(spec,color,base_parts):
+ if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
+ raw,direct=_raw(spec)
+ if direct:return raw
+ p=PALETTES[spec.key];out=[]
+ for mesh,c,m,r in raw:out.append((mesh,_rgb(p[_role(spec,c)]),m,r))
+ return out
+INTEGRATION={'candidate_only':True,'live_modules_changed':False,'no_triangle_splitting':True,'global_scope_complete':False,'rebuilt':['wheat_ear','barley_ear','rice_panicle','sorghum','millet','foxtail_grass','ramen','pho','udon']}
+
+_OLD_RAW=_raw
+
+def _succulent(spec):
+ k=spec.key
+ if k not in {'aloe_vera','agave','haworthia','lithops'}:return None
+ p=PALETTES[k];b=_Builder(_rgb(p['body']));body=_rgb(p['body']);inside=_rgb(p['inner']);seam=_rgb(p['seam']);accent=_rgb(p['accent'])
+ if k=='aloe_vera':
+  # Broad, sparsely spaced succulent leaves; one short leaf exposes gel cross section.
+  for j,a in enumerate([-.98,-.43,.1,.64,1.18]):
+   b.blade((0,-23,0),a,6,51-j*2,body,13)
+   for q in range(6):
+    r=8+q*6;x=-r*math.sin(a);y=-23+r*math.cos(a)
+    for ss in (-1,1):b.tube([(x+ss*4,y,4),(x+ss*5.7,y+1,4)],.24,seam)
+  b.ball((15,-20,12),(7,3,4),inside);b.ring((15,-20,12),5.5,.7,accent,axis='z')
+ elif k=='agave':
+  # A tall side profile of a vase-like fountain, not a flat symmetric star.
+  for j in range(13):
+   a=(j-6)*.20;b.blade((0,-29,-4+abs(j-6)*.8),a,2.6,59-abs(j-6)*3,body if j<6 else accent,17)
+   r=56-abs(j-6)*3;b.tube([(-r*math.sin(a),-29+r*math.cos(a),9),(-(r+3)*math.sin(a),-29+(r+3)*math.cos(a),11)],.38,seam)
+ elif k=='haworthia':
+  # A compact asymmetric colony of three tight cones with white transverse bands.
+  for cx,cy,sz in [(-13,-12,.72),(10,-17,.88),(1,9,.6)]:
+   for j in range(6):
+    a=j*math.tau/6;b.blade((cx,cy,0),a,3.4*sz,27*sz,body,3)
+    for q in range(4):
+     r=(7+q*4)*sz;xx=cx-r*math.sin(a);yy=cy+r*math.cos(a)
+     b.tube([(xx-1.4*math.cos(a),yy-1.4*math.sin(a),3),(xx+1.4*math.cos(a),yy+1.4*math.sin(a),3)],.35,inside)
+ else:
+  # One low, flattened split stone; polygonal window tops contrast its side skin.
+  for ss in (-1,1):
+   b.ball((ss*10,-4,0),(10,15,7),body);b.ball((ss*10,7,2),(9,5,6),inside)
+   for j in range(4):b.tube([(ss*10-5+j*3,5,7),(ss*10-3+j*2,10,6)],.27,seam)
+  b.tube([(0,-15,7),(0,1,9),(0,10,7)],.7,seam)
+ return b.finish()
+
+def _raw(spec):
+ p=_succulent(spec)
+ if p is not None:return p,True
+ return _OLD_RAW(spec)
+_OLD_GEOM=geometry
+_SINGLE_EXTRA={'echeveria','fishbone_cactus','rhipsalis','air_plant','spanish_moss','quillwort','buckwheat_seed'}
+def geometry(spec,color,base_parts):
+ if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
+ import numpy as np
+ raw,direct=_raw(spec)
+ if direct:return raw
+ p=PALETTES[spec.key];out=[]
+ for j,(mesh,c,m,r) in enumerate(raw):
+  role=_role(spec,c)
+  if c[1]>c[0]*1.15 and c[1]>c[2]*1.1 and not _same(c,_MARKER):role='accent'
+  if spec.key in {'baozi','pad_thai'} and _same(c,(.75,.64,.4)):role='body'
+  if spec.key in _SINGLE_EXTRA:
+   v,ix=mesh;center=v[:,:3].mean(0);ext=np.ptp(v[:,:3],axis=0)
+   # Small inner growing leaves and long outer mature leaves are actual organs.
+   if spec.key=='echeveria':role='inner' if max(ext)<20 else 'body'
+   elif spec.key in {'air_plant','quillwort'}:role='shell' if center[0]<-5 else 'body'
+   elif spec.key in {'fishbone_cactus','rhipsalis','spanish_moss'}:role='accent' if center[1]>8 else 'body'
+   elif spec.key=='buckwheat_seed':role='inner' if j else 'body'
+  out.append((mesh,_rgb(p[role]),m,r))
+ if spec.key in {'manti','borek'}:
+  b=_Builder(_rgb(p['body']))
+  if spec.key=='manti':
+   for x,z in [(-12,-10),(12,-10),(-12,10),(12,10)]:b.ball((x,8,z),(2,1.3,2),_rgb(p['accent']))
+  else:
+   for j in range(8):b.tube([(-4+j,-24+q,3+1.5*math.sin(q*.15)) for q in range(49)],.18,_rgb(p['shell']))
+  out+=b.finish(.65)
+ return out
+INTEGRATION['rebuilt']+=['aloe_vera','agave','haworthia','lithops']
+_FINAL_GEOM=geometry
+def geometry(spec,color,base_parts):
+ parts=_FINAL_GEOM(spec,color,base_parts)
+ if spec.key not in {'staghorn_fern','papyrus','rhipsalis','cardamom_pod','buckwheat_seed'}:return parts
+ p=PALETTES[spec.key];b=_Builder(_rgb(p['body']));seam=_rgb(p['seam']);inside=_rgb(p['inner'])
+ if spec.key=='staghorn_fern':
+  b.ball((0,-23,-7),(17,13,3),_rgb(p['shell']))
+  for j in range(5):b.tube([(-10+j*5,-30,-3),(-6+j*3,-16,-3)],.3,seam)
+ elif spec.key=='papyrus':
+  # Actual small terminal spikelets at the tips of umbrella spokes.
+  for j in range(16):a=j*math.tau/16;b.ball((22*math.cos(a),17+3*math.sin(a),22*math.sin(a)),(.8,1.7,.7),inside)
+ elif spec.key=='rhipsalis':
+  for pos in [(-12,6,1),(7,16,1),(14,-4,0),(-8,-13,0)]:b.ball(pos,(1.7,1.7,1.7),inside)
+ elif spec.key=='cardamom_pod':
+  b.tube([(0,y,9) for y in range(-22,23)],.45,seam)
+  for j in range(5):b.ball((2,-10+j*5,9),(1.2,1.5,.8),inside)
+ else:
+  for x in (-1,1):b.tube([(0,26,0),(x*13,-12,10),(0,-24,0)],.35,inside)
+ return parts+b.finish()
--- before/src/botanical_parts46.py
+++ after/src/botanical_parts46.py
@@ -0,0 +1,231 @@
+"""v4 candidate: different dominant palettes on named anatomical/material parts.
+
+No per-triangle color patches, normal-based cool zones, or shared pastel scheme.
+Each original mesh part keeps one semantic material. The five v3 silhouette
+replacements are retained, with a solid, visible three-piece macadamia shell.
+This candidate does not modify live sources or dates. Parent owns GPU execution.
+"""
+import math
+from types import MappingProxyType
+import botanical_visual46 as _v2
+import botanical_color46 as _v3
+from decade_botanical_b02_46 import _Builder
+
+# key | dominant body | outer shell/crust | exposed inside | seam/crease | real detail
+_ROWS='''
+chestnut|BC5C24|176D78|F1CA80|603622|E8AE54|구리빛통껍질,청록반사의밑둘레,밝은배꼽
+walnut|54295D|392340|D5A32E|261B2F|F0C957|짙은보라껍질과주름,노출된금빛알맹이
+peanut|DE7B23|A34D20|EEB76F|702535|C06528|주황껍질,버건디격자홈,따뜻한속알맹이
+pistachio|66AC2E|F0E6B7|D9DA9C|235A2C|99CD46|선명초록알맹이,상아색두껍질,진초록봉합
+cashew|E5C52E|BDA526|F3D861|284E9C|526AB2|레몬색연속C몸체,코발트안쪽곡선과주름
+almond|DC7058|6B3B28|EED19E|813D2D|F0A36F|코랄알맹이,짙은갈색속빈껍질과세로홈
+hazelnut|B3652A|3C7F2C|F0C85D|6C3D20|87AA3D|적갈온전한견과,짙은초록너덜총포,황금삼각단면
+pecan|A63752|70293D|E0A83F|582038|F1C46B|버건디반엽,살구금빛긴주름,짙은붉은골
+macadamia|EEE5CC|24588A|BFC5CB|804725|CCA466|상아원구,푸른세껍질조각,따뜻한갈색깨진립
+brazil_nut|D4A848|533A26|F0D889|225C67|AC7A2C|겨자속쐐기,짙은갈색세변,페트롤절단모서리
+acorn|C99B27|2B667A|ECD68D|694723|6C8C55|황금열매,짙은블루깍정이,올리브비늘
+pine_nut|E8CFA0|A38B65|F6E6BD|9A4747|D89460|살구크림씨,로즈봉합과붉은배면
+candlenut|D65E42|8D3B2A|E9C57D|633A2A|ED9567|테라코타큰씨,짙은적갈점홈,골드절단면
+pili_nut|227A79|155355|DBC291|634667|58A297|페트롤삼각견과,모브능선,크림뾰족면
+kola_nut|C83D45|8D2739|DBA43F|563527|F07550|석류빨강갈래껍질,진홍씨방,꿀색큰씨
+areca_nut|CA9C37|9A692B|E4C18D|215E74|437C8E|금갈색섬유껍질,짙은블루대리석결
+nutmeg|BC7E27|7F5125|D0A34F|6D3226|D13D31|황갈육두구,주홍가종피,짙은밤색주름
+ tonka_bean|3F334B|282130|AB7E35|181C28|6A546E|먹보라편평씨,금갈색높은주름,검은불규칙골
+coco_de_mer|166B63|104D49|9F8B4F|D0A14B|3B8673|깊은청록쌍둔덕과길게나뉜황금봉합
+lotus_seed|E7D0A7|B79E79|F1DFC2|58803E|A9B65B|따뜻한크림씨와실제작은녹색배아,허구의색패치없음
+ ginkgo_seed|E9CF39|9F8527|F4E3A1|4D6B2E|C0A640|선명레몬껍질,올리브세로능선
+water_caltrop|233C58|182A40|477283|C39B44|4D8088|먹네이비몸체,청록뿔,금색뿔끝
+foxnut|E7E9E2|B6C1C3|F0E0C3|5D6F8B|9AACC2|밝은터진씨와스틸블루팽창면,공통파스텔패치없음
+sunflower_seed|253D52|152734|EDD9A2|725535|D4B46A|먹블루로벌린두껍질,샴페인줄무늬와좁은밝은속알
+pumpkin_seed|55953F|2E6330|C4BE54|B58B34|8EC05E|선명잎초록평면,금색한줄테두리
+sesame_capsule|A44A34|783D29|DDA94E|355548|DE8148|녹슨붉은꼬투리,금색속벽,숲색갈라진모서리
+flax_capsule|4368A6|2C477A|DFBC62|C58E42|7A9AC7|코발트다섯방,금빛입과짙은블루홈
+castor_capsule|9D376D|66274A|D59B3F|3D5436|C36D91|자홍세방,어두운자주가시와꿀색가시끝
+coffee_bean|6C3428|412B24|A76834|2B2020|C58B3C|짙은에스프레소콩과또렷한금갈S봉합
+cacao_bean|9D442F|572D25|D47742|2F4E65|E1A363|구릿빛콩팥절반,오렌지파쇄단면,페트롤깨진모서리
+ guarana_seed|E47420|B34E16|F0D99D|262E40|4A4F66|선명주황껍질,짙은남색씨,크림가종피
+baguette|D0A03F|8E5724|F1D899|374E68|E2B85B|황금긴껍질과크림칼집,소수의청남구움홈
+croissant|B96923|7D431C|E9B45D|562C1F|DFA34D|진한캐러멜연속적층,밤색겹선
+pretzel|8A451F|502C1C|D4A048|3B2920|E0B65B|짙은적갈매듭과골드소금점
+bagel|B44954|6E2B3E|E6B290|492638|D96D67|베리로즈고리표면,버건디안쪽,따뜻한절단면
+brioche|E0B327|AF7620|F3D46C|79521E|EDD37E|사프란노란두돔,골드주름
+focaccia|69833E|3B5C2E|E2C17A|6B3822|ADAE52|올리브그린넓은판,갈색기공,황금속살
+sourdough|77452B|452E25|DABB7D|1E4E61|AD753D|짙은구운통빵과넓은크림십자단면
+naan|DFC98E|9D743F|EEE1B8|4C3423|BD9858|밝은밀반죽과큰차콜기포,허구의색띠없음
+pita|C8943D|87551E|E3C47E|763F25|E0B064|진한오커주머니와두꺼운황금립
+cinnamon_roll|A95C38|643625|D5A076|3C4F68|D57E4F|시나몬테라코타나선,짙은홈,크림겹면
+scone|A96135|693B26|D5B47B|4F344A|C98A50|붉은갈색삼각겹과따뜻한속살
+muffin|5A3C2F|322722|B58A55|6A2434|8E6043|초콜릿갈돔,짙은자주컵주름
+ciabatta|BB955C|79582F|E4C994|334B5C|D2B070|낮은밀빛덩이와어두운블루큰기공
+pumpernickel|332C2D|201E21|705841|946C2C|53484B|검은호밀사각빵,소수의황금낟알
+injera|7E697B|4D4057|B6A293|343044|A28B9C|플럼회색테프막과짙은기공
+lavash|B35730|72381F|DDAF6D|375940|D98746|토마토적갈얇은겹과크림접힘
+ grissini|698644|3D592F|CDB46F|8E5E2C|92AC5E|세이지긴막대,짙은초록측면과깨색립
+knackebrod|8D7954|51452F|C3AD7D|303C43|AF9359|회갈호밀바퀴,차콜압흔
+simit|C57925|8A431B|E7B75A|4F2B20|F1CE81|구리주황꼬임과밝은참깨
+pide|D58B28|96531D|D2B261|365C35|E6AF48|앰버배모양테두리,실제녹색소구획
+english_muffin|D2BA8B|99703D|E5D2AA|4C3A2D|B98E54|따뜻한회밀원통과어두운찢긴기공
+crumpet|D6A94A|98672B|E8CB83|6A2940|EDC46A|금빛구멍판,짙은버건디세로기공
+arepa|E6C334|B58F20|F1DB7D|467143|EBCF59|선명옥수수레몬원반,올리브구움점
+cornbread|DD9429|A65E1E|EBC15B|4C3C27|F2D67F|오렌지옥수수쐐기,따뜻한큰곡물층
+mantou|D7B8B0|A57875|F1D9CF|825367|E8C4BC|흰찐빵을따뜻한로즈밀색으로해석,동일민트없음
+fa_gao|D06E83|984254|EDB9BC|67354A|E69AA5|선명로즈찐쌀빵의네갈래와짙은핑크골
+appam|E9E4CF|746A4F|F5EDD5|234B62|C9C7AA|상아레이스그릇,깊은청남밑테두리
+idli|BDC9C6|687C7A|E4E7DB|3C6265|D5DBD2|스톤그린쌀원반과밝은부풀음
+parotta|A67F37|655026|CFAD65|824F31|E4C48A|올리브밀나선층과따뜻한갈색홈
+michetta|B95628|813C1E|E0AB62|403C29|D8773D|적동다섯갈래껍질과황금속살
+bread_bowl|8E6535|523D28|CFB480|294D57|B48B4D|짙은통빵사발과명확한페트롤내벽
+'''
+_DATA=[[x.strip() for x in line.split('|')] for line in _ROWS.strip().splitlines()]
+PALETTES={k:dict(zip(('body','shell','inner','seam','accent','basis'),rest)) for k,*rest in _DATA}
+COLORS=MappingProxyType({k:'#'+v['body'] for k,v in PALETTES.items()})
+_MARKER=(.12345,.54321,.23456)
+def _rgb(v):return tuple((int(v[i:i+2],16)/255.)**2.2 for i in (0,2,4))
+def _same(a,b):return max(abs(float(x)-float(y)) for x,y in zip(a,b))<2e-5
+
+_DESSERTS='''
+pancake|D69A31|8D4D20|F4D36C|643623|E7B249|황금팬케이크와버터층
+crepe|CC7442|9A4329|F2C598|713731|D94743|구리빛얇은접힘과베리필링
+mille_feuille|C28B32|8F5C26|F3D494|49372D|E3AC50|황동파삭층과바닐라크림
+opera_cake|513426|2C2424|CBA774|713F31|A88346|짙은커피초콜릿과금빛층
+swiss_roll|D85E72|993C55|F0D8B6|643047|EB9A99|로즈스펀지와밝은나선크림
+baumkuchen|AA7B2B|674C25|E7BD68|463C25|D4A43E|올리브황금나이테의동심층
+cheesecake|E5C729|A36E2A|F3E0A0|785B32|F4DB54|선명레몬치즈와비스킷받침
+pavlova|F0EADF|A6B4CA|FFF2DF|626D87|CE374E|흰머랭둥지와진홍베리
+panna_cotta|EBDCC3|A6C5C9|FFF1D9|7B304E|C33C68|바닐라푸딩과라즈베리소스
+creme_brulee|C87C21|355A7B|EBC66E|6E3F23|E3A63A|호박색탄설탕과코발트라메킨
+flan|D7932F|7D4225|F2C264|6F3122|E5B04C|캐러멜유약과노랑커스터드
+lokum|D94D82|9D2D61|F1A8BE|672545|F5D9DC|진분홍터키젤리와분가루
+halva|9DA648|677035|D6CB88|54472E|C5B75C|참깨피스타치오올리브결
+marzipan|E66D31|A94727|E9B67C|5B7239|F5CA6A|살구색아몬드반죽의모서리
+nougat|E8DDB9|A7824D|F7ECD0|63432B|71A044|아이보리누가와초록견과
+mochi|B05283|74375F|E9AFCB|512C47|D77BA5|자주찹쌀껍질과팥속
+ dorayaki|C47524|874623|E9B866|542E3E|DD9C3C|구리팬케이크와짙은자주팥
+ tanghulu|DB302A|98252D|ED7450|3D622F|FFD05D|진홍유리설탕막과황금반사
+sachertorte|59392D|33282B|99552C|20232E|C67A2B|짙은초콜릿과살구잼
+ dobos_torte|C18824|734626|E8B851|472A25|EEC44C|호박캐러멜부채와초콜릿층
+black_forest|44312E|27242A|F1DCD2|70263C|C92C44|흑초콜릿과흰크림빨간체리
+ tiramisu|946C37|4F3A2B|E4C99B|352A25|C49A57|코코아커피층과마스카르포네
+charlotte_cake|C85062|94374D|E7C79C|5B3543|EF8F8A|루비스폰지벽과베리중심
+fraiser|D72B45|8F2639|F2D8A3|386D40|EE8B91|딸기빨강단면과피스타치오테두리
+saint_honore|C39244|805221|EBD5A2|69422E|DCA755|구리슈껍질과바닐라나선
+paris_brest|A9742B|73461F|CBA361|4C3527|E4BE6E|헤이즐프랄린고리와구운껍질
+mont_blanc|784632|4D302B|C38E59|372839|E8CFA6|밤퓨레갈색가는실과흰중심
+baked_alaska|F0D9A1|B97B33|DA795A|6F432B|F3E7C8|그을린흰머랭과산호아이스
+trifle|B73767|71334F|F2C773|3F6843|EAD4AB|투명단층의베리와커스터드
+clafoutis|A34750|67303C|D9AA5D|382F42|D77265|버건디체리와구운커스터드
+far_breton|B77A31|744726|E7BC70|413443|D99A46|카라멜커스터드의짙은자두
+rice_pudding|D4E0D4|8CA9A1|F1E8CA|597D72|E3C24D|백록쌀푸딩과레몬씨앗
+semolina_halva|CB7B25|92531E|E8B64D|583C29|E5A33B|선명황토세몰리나와갈색견과
+kulfi|74A648|3F7137|BBDD7B|8B3C50|D0DC94|초록피스타치오아이스바
+ granita|C248A4|733386|ED92CE|3E3D86|EBB5E2|선명베리보라얼음결정
+cassata|4A9973|2D6A54|F0D895|86334D|DD6F39|시칠리아초록마지팬과과일단면
+malabi|EBDAD5|B5748E|F7E8DE|8F2E5C|D84479|백색밀크와진분홍장미시럽
+'''
+for line in _DESSERTS.strip().splitlines():
+    key,*values=[x.strip() for x in line.split('|')]
+    PALETTES[key]=dict(zip(('body','shell','inner','seam','accent','basis'),values))
+COLORS=MappingProxyType({k:'#'+v['body'] for k,v in PALETTES.items()})
+SEED_KEYS=tuple(x[0] for x in _DATA[:31])
+BREAD_KEYS=tuple(x[0] for x in _DATA[31:])
+DESSERT_KEYS=tuple(line.split('|')[0].strip() for line in _DESSERTS.strip().splitlines())
+
+def _raw(spec):
+    k=spec.key
+    if k=='macadamia':
+        # Three substantial hollow shell cups surround an intact spherical kernel.
+        b=_Builder(_MARKER)
+        b.ball((0,2,9),(12,12,12),_v2._linear('#F3E6C7'))
+        for pos,scale in [((-19,-15,-4),(11,13,8)),((19,-12,-5),(10,12,8)),((0,24,-6),(11,9,7))]:
+            _v2._shell(b,pos,*scale,_v2._linear('#845C35'),_v2._linear('#EAD5A4'))
+        return b.finish()
+    parts=_v3._composition(spec,_MARKER)
+    if parts is not None:return parts
+    parts=_v2._nuts(spec,_MARKER)
+    if parts is not None:return parts
+    mod=_v2._b02 if k in _v2._b02.SUBJECTS else _v2._old
+    parts=mod.geometry(spec,_MARKER)
+    # Preserve genuine v2 scoring, crumbs, pores, layers and topping geometry.
+    if k in BREAD_KEYS:parts=_v2._bread_details(spec,_MARKER,parts)
+    if k in DESSERT_KEYS:parts=_v2._dessert_details(spec,_MARKER,parts)
+    return _v2._anatomical_accents(spec,_MARKER,parts)
+
+def _role(spec,c,index):
+    k=spec.key
+    cream=_v2._linear('#EAD5A4');ochre=_v2._linear('#9A6C3B');ivory=_v2._linear('#F3E6C7');skin=_v2._linear('#A96A42')
+    if k in {'hazelnut','sunflower_seed','cacao_bean','tonka_bean'}:
+        p=_v3.PALETTES[k]
+        for old,role in [('cool','shell'),('inner','inner'),('seam','seam'),('highlight','accent')]:
+            if _same(c,_v3._rgb(p[old])):return role
+        if _same(c,_v3._rgb(p['body'])):return 'body'
+    if k=='macadamia':
+        if _same(c,ivory):return 'body'
+        if _same(c,cream):return 'inner'
+        return 'shell'
+    if k=='chestnut' and _same(c,cream):return 'shell'
+    if k=='pistachio':
+        if _same(c,_v2._linear('#9BA94A')):return 'body'
+        if _same(c,ivory):return 'shell'
+        if _same(c,_v2._linear('#915C74')):return 'seam'
+    if k=='walnut' and _same(c,ochre):return 'shell'
+    if k=='peanut' and _same(c,_v2._linear('#D9A08D')):return 'inner'
+    if k=='cashew' and _same(c,tuple(x*.7 for x in _MARKER)):return 'seam'
+    if k=='pecan':
+        if _same(c,tuple(x*.48 for x in _MARKER)):return 'seam'
+        if _same(c,tuple(x*1.12 for x in _MARKER)):return 'inner'
+    if _same(c,_MARKER):return 'body'
+    if _same(c,cream) or _same(c,ivory):return 'inner'
+    if _same(c,ochre):return 'shell'
+    if _same(c,skin):return 'seam'
+    r,g,b=map(float,c)
+    # Entire existing material parts, never triangles or position based patches.
+    if g>r*1.16 and g>b*1.14:return 'accent'
+    if max(c)<.16:return 'seam'
+    if min(c)>.45:return 'inner'
+    if r>.28 and g<r*.48:return 'accent'
+    if r>g*1.35 and g>b*1.2:return 'shell'
+    if r>.40 and g>.25 and b<.25:return 'shell'
+    return 'inner'
+
+def material_roles(spec):
+    return [_role(spec,c,j) for j,(mesh,c,m,r) in enumerate(_raw(spec))]
+
+def geometry(spec,color,base_parts):
+    if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
+    out=[];p=PALETTES[spec.key]
+    for j,(mesh,c,m,r) in enumerate(_raw(spec)):
+        role=_role(spec,c,j)
+        out.append((mesh,_rgb(p[role]),0.,.48 if role=='accent' and spec.key in DESSERT_KEYS else .79))
+    return _v2._copy_pose(out,_v2._POSE.get(spec.key,(.05,.17,-.13)),relief=.025)
+
+INTEGRATION={'candidate_only':True,'keys':list(PALETTES),'no_triangle_splitting':True,'live_modules_changed':False,'remaining_global_scope_incomplete':True,'dispatch':'Place before botanical_color46, pass raw base geometry; geometry creates semantic v2 details internally.'}
+
+# Material-specific overrides: these are complete authored mesh parts already
+# present in each recipe, not selections of triangles by screen position.
+_BASE_ROLE=_role
+_PRIMARY_WHITE={'mantou','cheesecake','pavlova','panna_cotta','nougat','mochi','malabi'}
+_BROWN_SPONGE={'opera_cake','sachertorte','dobos_torte','black_forest','tiramisu','fraiser','cassata'}
+def _role(spec,c,index):
+    k=spec.key
+    if k=='crepe':return 'body' if index==0 else 'seam'
+    if k in _PRIMARY_WHITE and (_same(c,(.82,.8,.7)) or _same(c,(.82,.8,.66))):return 'body'
+    if k in _BROWN_SPONGE and (_same(c,(.3,.17,.075)) or _same(c,(.32,.16,.055))):return 'body'
+    if k=='granita':return 'body' if _same(c,(.82,.8,.7)) else 'shell'
+    if k in {'rice_pudding','malabi'} and _same(c,(.59,.63,.58)):return 'shell'
+    if k=='trifle' and _same(c,(.49,.58,.56)):return 'shell'
+    if k=='tanghulu' and float(c[0])>float(c[1])*2:return 'body'
+    return _BASE_ROLE(spec,c,index)
+_BASE_RAW=_raw
+def _raw(spec):
+    parts=_BASE_RAW(spec)
+    if spec.key=='crepe':
+        # Existing recipe was one plain triangular sheet. Actual browned folded
+        # rims make its layers readable without inventing a second object.
+        import numpy as np
+        b=_Builder(_MARKER)
+        v=parts[0][0][0];xyz=v[:,:3];lo=xyz.min(0);hi=xyz.max(0)
+        for f in (.25,.6,.86):
+            y=lo[1]+(hi[1]-lo[1])*f
+            b.tube([(lo[0]*.6,y,hi[2]+.3),((lo[0]+hi[0])*.3,y+.5,hi[2]+.5),(hi[0]*.45,y+1,hi[2]+.3)],.32,(.1,.07,.04))
+        parts=parts+b.finish()
+    return parts
--- before/src/botanical_remaining46.py
+++ after/src/botanical_remaining46.py
@@ -0,0 +1,254 @@
+"""Second v4 candidate: vegetables and small pastries, separate from live art.
+Own palette families apply to genuine material parts. No random colors or
+triangle patches. The leek/scallion/celery/fennel quartet is rebuilt separately.
+"""
+import math
+from types import MappingProxyType
+import botanical_visual46 as _v2
+from decade_botanical_b02_46 import _Builder
+_MARKER=(.12345,.54321,.23456)
+def _rgb(h):return _v2._linear('#'+h)
+def _same(a,b):return max(abs(float(x)-float(y)) for x,y in zip(a,b))<2e-5
+_ROWS='''
+carrot|E38216|9B4E16|F4B43F|456925|287145|황금주황뿌리와청록깃잎
+radish|DDE1DD|8E9EAF|F1E9C5|707C9F|4C8C74|펄회백껍질과옅은레몬단면
+beetroot|AA224B|6B2444|E74D68|58233F|56815B|진홍동심단면과버건디껍질
+turnip|B98BC8|745185|F1DDB9|604260|669759|라일락어깨와크림절단면
+sweet_potato|AA3B72|6F294F|EBAB34|72264B|E9CF55|자주껍질과짙은황금단면
+potato|CDA544|8C662B|F2D272|745232|BD7F35|황동껍질과밝은레몬속
+cassava|75523B|403A37|E6D8AD|A77446|6B8F78|거친초콜릿껍질과아이보리섬유
+ taro|957892|634665|D7BDCE|673B66|BBC48E|자주회색껍질과보라점단면
+ ginger_root|D6B170|947142|F1D48F|93643B|DCA254|매듭황토뿌리와황금절단면
+ turmeric|E98014|AA4D17|F6B926|8E3F25|D9A43B|짙은감귤색근경과레몬속
+lotus_root|D9B892|9B7A58|EEDCB7|557B80|B0A980|황토연근의청회색천공내벽
+burdock|82603D|453D32|D7BD7D|62462E|A6844E|짙은나무껍질과가느다란황금속
+onion|D2A526|8D6B28|F4E1A2|89613B|709454|황금종이껍질과연한겹층
+shallot|B44970|75344E|F0BDCB|843B70|64916D|진로즈구근과자주동심층
+ garlic|D6D1E2|8D7C9D|EEE5CE|9C5A7F|A7B992|라벤더종이막과상아쪽
+leek|397C92|245565|E5D6B7|9D8250|6EAA77|하나의청록납작잎부채와아이보리잎집
+scallion|8CBA3F|3F7C37|E9E0AD|765B86|B3D064|연두속빈잎의교차사선과흰관단면
+asparagus|497D42|315B39|ABD07A|87516C|78A157|올리브줄기와자주비늘촉
+celery|3F9C73|276C5C|A8CB8F|456C55|75B396|청록넓은U형잎자루횡단면과한갈래잎
+fennel_bulb|C8D3B4|7F9B83|E8E6B7|466F71|4D8C81|납작한단구와수평겹잎의청회색경계
+broccoli|286E49|184937|6CA66D|234C3F|74B64F|짙은청록수관과선명연두줄기
+cauliflower|E4DEC5|94A57D|FFF0D2|657C68|387C60|크림꽃송이와푸른잎받침
+romanesco|B4CE36|729432|D8E86A|476E48|83B648|레몬초록프랙털과푸른기부
+artichoke|759356|3E6455|C3BD86|785078|A7AD63|회녹포엽과자주끝
+brussels_sprout|88B367|4E7D52|CCE09C|44654D|B1D077|연두구의짙은접힌잎맥
+cabbage|A8C6D3|637E9B|D9E1D8|697EAA|86B099|청백겹잎과남색잎맥
+napa_cabbage|C6CF5C|6D9B45|EEE8B9|5C895D|A8BF44|레몬잎가장자리와백색굵은중륵
+bok_choy|3D8C80|25665E|DFE5C6|738B65|76B6A0|청록숟가락잎과밝은부채잎집
+kale|315F72|263E59|648F95|6B467E|50887F|먹청색주름잎과보라맥
+spinach|397D35|245B2D|80B450|354B37|A1C65A|선명녹색화살잎과레몬맥
+okra|6DA551|3D713F|D8D486|796941|A5C167|초록별각깍지와레몬씨단면
+cucumber|237C6D|17534C|B8D6A0|527965|74B49B|청록사마귀껍질과연두씨방
+zucchini|AAC63E|637F31|E1E2A0|47795B|D0D857|황록줄무늬원통과크림별단면
+ eggplant|542E79|352849|D8C69B|8D5B97|418653|깊은보라광택과녹색꽃받침
+bell_pepper|D4B819|8E6C1C|EBDD75|467545|E7D44C|선명노랑세갈래껍질과초록태좌
+chili|C82C39|7F2434|ED7351|275D44|EBA138|진홍구부러진꼬투리와청록꼭지
+peas|4DA485|2B6B60|C2D869|3A785D|88C392|청록열린포드와연두구형씨
+broad_bean|9C9A35|676A2D|D5C984|60583F|BDB957|황올리브굵은포드와황금콩
+corn_cob|E3BE21|A67524|F5D777|58783C|72A656|선명노랑낟알과짙은녹색포엽
+bitter_melon|4C9254|2C694A|D7C587|8A6742|92B15B|청록혹껍질과황금속막
+chayote|99BB91|527F75|DADEB0|427B79|BDD4A5|연한옥색주름과청록봉합
+waffle|CB822A|875021|E6B56F|6B3928|D99A40|구리격자와짙은카라멜홈
+cannoli|B25C32|753D29|E9D9B4|53372F|57944F|붉은갈색관과아이보리속
+churro|D29423|935D1B|E7BD57|653E26|B98033|황금별각과계피홈
+macaron|D83F72|97304F|EFB596|682E50|F1738D|진분홍두껍질과살구필링
+madeleine|DFB735|A47426|F0D68A|8D6026|DB9F32|레몬조개등과구운골
+financier|8C7135|5F4A27|D4B774|475D3A|91A04D|피스타치오황토사각과갈색모서리
+cupcake|6550A1|43336F|DBC9DF|975431|BD79BE|보라컵과라벤더크림나선
+cream_puff|BE8141|805028|EDCF9C|5C382B|DBAA61|구리슈껍질과바닐라폭
+ eclair|563A32|322B29|D6B77F|713E30|9E5B3A|다크초콜릿긴유약과커스터드
+baklava|C69D30|866522|E6CF7A|475F31|7D9B43|황금박층과녹색견과
+meringue|D4E4E2|86A9B4|F3EBDA|698599|ACCAD0|아이스청백봉우리와진한접힘
+hotteok|BE7730|784925|E4B66D|694130|9C5730|구리팬구이원반과흑설탕단면
+bungeoppang|CBA248|8A612E|E7C482|583546|B27F39|호박물고기비늘과자주팥
+sfogliatella|D48C32|915823|F1CB86|6E432B|DEA54B|주황조개층과황금안벽
+palmiers|A64D2F|70382C|DD9661|58372E|CA6E43|계피적갈두나선
+kouign_amann|AF7320|76471E|E9B955|593A23|CE952E|깊은황동캐러멜접힘
+canele|653224|3F2825|DAAE68|2A292A|A2632C|짙은마호가니골기둥과노랑속
+pastel_de_nata|DCB225|9B6B25|F2D16B|6C392A|E9C24B|레몬커스터드와탄설탕점
+linzer_cookie|C84E66|883343|E1AF77|673440|EC8994|루비잼별창과구리쿠키
+stroopwafel|A97628|6C4A23|D1A358|533D28|D3AD5E|황올리브얇은격자와시럽층
+florentine|BB623B|763F2D|D9A867|3D3432|E49753|오렌지견과레이스와초콜릿등
+biscotti|C9AB63|8A713D|E4CF9A|67462D|75944C|회황토비스킷의녹색견과단면
+ tuille|E4C275|AD8A4F|F1DEAB|96724A|D9A45C|금빛얇은휘어진막
+ladyfinger|D8BB70|9A8148|EEE0AA|A16F43|E4CB91|담황설탕손가락과구운밑면
+amaretti|AD7545|754D35|D8B587|5E3E30|C38F5B|밤갈색갈라진반구와아몬드속
+polvoron|E6D5B3|AF9875|F3E6CC|99836E|D1B18B|밀크분말원통과다져진모서리
+shortbread|D8BB38|977D2A|EDDA85|7E6330|E6C95E|황금직사각의찍힌구멍
+ galette_bretonne|B64C31|793B2A|E8B070|593A2F|D77B43|적동원반의사선칼집
+fortune_cookie|C39C48|826231|E8CA80|6D4E30|E1B866|황토접힌주머니와금빛입구
+cigarette_cookie|D6C0A0|9F8264|EEE0C3|574039|BD784B|밀백색얇은관과초콜릿끝
+jammie_wheel|E35F32|9D3D29|F1C77A|7D263F|C62E51|산호비스킷과진홍잼중심
+rock_cake|8D6656|5E423F|CCAA8A|4B3540|B6816E|회갈색돌기과자의자주건포도
+'''
+PALETTES={}
+for line in _ROWS.strip().splitlines():
+ k,*v=[x.strip() for x in line.split('|')];PALETTES[k]=dict(zip(('body','shell','inner','seam','accent','basis'),v))
+COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
+
+def _stalk(spec):
+ k=spec.key;p=PALETTES[k];b=_Builder(_rgb(p['body']));inner=_rgb(p['inner']);accent=_rgb(p['accent']);seam=_rgb(p['seam'])
+ if k=='leek':
+  # One thick leaf sheath, not a bundle of five identical scallion rods.
+  b.profile([(0,-30),(5,-30),(6,-13),(5,8),(0,9)],color=inner,scale=(1,1,.8))
+  for j in range(7):
+   a=(j-3)*.25;b.blade((0,2,j*.25),a,4.5,36,_rgb(p['body']) if j%2 else accent,7)
+  for j in range(8):b.tube([((j-3.5)*.8,-30,0),((j-3.5)*1.3,-35,1),((j-3.5)*1.6,-38,1)],.22,seam)
+ elif k=='scallion':
+  # Three long hollow leaves crossed diagonally; front facing cut tube ends.
+  for j,(x,y,a) in enumerate([(-10,-8,-.40),(4,-1,.30),(15,7,.60)]):
+   b.tube([(x-8,-27+y,0),(x-1,-3+y,0)],2,inner)
+   b.tube([(x-1,-3+y,0),(x+8*a,18+y,1),(x+18*a,31+y,2)],1.7,_rgb(p['body']))
+   b.ring((x+18*a,31+y,2),1.7,.4,seam,axis='z')
+ elif k=='celery':
+  # One broad rib with a real open U-shaped transverse cross section.
+  for j in range(8):
+   a=j*math.pi/7;x=8*math.cos(a);z=5*math.sin(a)
+   b.tube([(x,-30,z),(x*1.1,-4,z),(x*1.3,14,z*.7)],1.3,_rgb(p['body']) if j%2 else accent)
+  b.tube([(0,8,0),(6,21,0),(17,30,0)],1.3,seam)
+  for j in range(5):b.blade((6+j*2,19+j*2,2),-.9+j*.32,4,10,accent,2,notches=2)
+  b.tube([(8*math.cos(a),-30,5*math.sin(a)) for a in [j*math.pi/30 for j in range(31)]],1,inner)
+ elif k=='fennel_bulb':
+  # Fan-shaped, flattened layered bulb with a single branching frond spray.
+  for j in range(7):
+   x=(j-3)*4;b.ball((x,-9+abs(j-3)*2,0),(6,17-abs(j-3)*2,5),inner if j%2 else _rgb(p['body']))
+   b.tube([(x,-21,5),(x*1.15,-7,6),(x*.65,7,4)],.32,seam)
+  for j in range(3):
+   b.tube([(0,5,0),((j-1)*8,17,0),((j-1)*14,27,0)],.7,accent)
+   for q in range(6):b.tube([((j-1)*8,15+q*2,0),((j-1)*8+(-1)**q*7,19+q*2,0)],.22,accent)
+ else:return None
+ return b.finish()
+
+def _raw(spec):
+ p=_stalk(spec)
+ if p is not None:return p
+ mod=_v2._b02 if spec.key in _v2._b02.SUBJECTS else _v2._old
+ return _v2.geometry(spec,_MARKER,mod.geometry(spec,_MARKER))
+def _role(spec,c):
+ p=PALETTES[spec.key]
+ if spec.key in {'leek','scallion','celery','fennel_bulb'}:
+  for role in ('body','shell','inner','seam','accent'):
+   if _same(c,_rgb(p[role])):return role
+ if _same(c,_MARKER):return 'body'
+ r,g,bl=map(float,c)
+ if g>r*1.15 and g>bl*1.1:return 'accent'
+ if max(c)<.13:return 'seam'
+ if min(c)>.48:return 'inner'
+ if r>.25 and g<r*.48:return 'accent'
+ if r>g*1.3 and g>bl*1.2:return 'shell'
+ return 'inner'
+def geometry(spec,color,base_parts):
+ if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
+ p=PALETTES[spec.key];parts=[]
+ for mesh,c,m,r in _raw(spec):parts.append((mesh,_rgb(p[_role(spec,c)]),m,r))
+ return parts
+INTEGRATION={'candidate_only':True,'live_modules_changed':False,'no_triangle_splitting':True,'global_scope_complete':False,'rebuilt':['leek','scallion','celery','fennel_bulb']}
+
+# Parent's GPU review follow-up: same identities, new representative structures.
+import botanical_parts46 as _first99
+for _k in ('appam','idli','swiss_roll','hazelnut'):
+ _p=_first99.PALETTES[_k].copy();_p['basis']+=';실제GPU후속조형보완';PALETTES[_k]=_p
+COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
+_BASE_RAW=_raw
+
+def _review_rebuild(spec):
+ k=spec.key;p=PALETTES[k];b=_Builder(_rgb(p['body']));body=_rgb(p['body']);inside=_rgb(p['inner']);seam=_rgb(p['seam']);accent=_rgb(p['accent'])
+ if k=='appam':

```
