"""V4 ritual objects candidate: hand authored named material palettes.
Actual paper, cloth, wood, metal, pastry and food components remain separate.
No event dates, keys, source geometry or registry entries are changed.
"""
from types import MappingProxyType
import botanical_visual46 as _v2
_MARKER=(.12345,.54321,.23456)
def _rgb(h):return _v2._linear('#'+h)
def _same(a,b):return max(abs(float(x)-float(y)) for x,y in zip(a,b))<2e-5
_ROWS='''
aarti_thali|C6A12B|E8D27D|B53838
advent_calendar|386A83|E9CF96|C84B46
advent_wreath|28654F|E3C67B|A83B65
akabeko|C93037|E7CDA1|293D5C
babka|965237|D9AE64|563146
barmbrack|7B623E|D1B37E|633448
barong_mask|BE5238|EBC84F|367D78
bauta_mask|DFDED6|B4C7D2|A46A3C
besamim_tower|6F9CA9|D6E1D7|B49145
buso_mask|924F35|D6A66C|3E5B62
catrina_figure|425A95|E3D8C5|D34886
cay_neu|4C9A6D|D0C483|C53B5F
challah|D49F32|F0D179|86502A
cheoyong_mask|BD3A37|E2C260|3C6D7E
chimaki|397E68|D5D4A3|A58749
chinese_endless_knot|B92145|E4BA48|743B64
chinese_lion_head|E0A72A|D4E0BE|C32D57
christingle|E9891E|E8DCA3|B92C42
christmas_bauble|285A9A|C4D8E5|D5AC3F
christmas_cracker|9050AE|E3C86A|C74377
christmas_pudding|523631|DCC7A0|A92E41
christmas_stocking|B9334A|E9DDC2|337769
colomba_pasquale|B9843C|E4C38C|817646
dano_fan|D5BE70|E9DFC3|477E9A
daruma|C92C39|E6D7B8|293B54
deepalakshmi|B98C28|E5C16B|8B334A
dhunuchi|A05938|D7AD71|E1C35F
dreidel|3F789E|D1DCCE|B99B42
ema_plaque|C28D54|E8CAA0|924B60
etrog_box|90A8B4|D1DDD7|D2AE31
faworki|D3B061|F0DEAD|AA7E45
firecracker_chain|C72A34|E3B52F|4D4B75
garba_pot|BA6737|EDC962|3D7C83
gegant|437C6C|E3B88B|A74062
ghanta|C59E3A|EDD486|4B6A83
ghevar|D3A529|F1D484|9D6A2F
gohei|DDE7E5|AAC8CF|775F8B
gujiya|C2994C|E8CB8C|876239
hagoita|C36F8C|EDD5C0|3D6588
hahoetal|AC6E35|DFB77E|613B2F
hamantaschen|BB7D40|DCC18C|7C344B
hamaya|D8BD83|A7CBD2|B13E5F
hanukkiah|538AA6|C6DCE2|D9B64B
havdalah_candle|CA8D46|EBD7A7|5A4B94
himmeli|CFAC3C|EAD683|536C86
hina_dolls|5A4B9E|E9D2B0|C33764
hongbao|C82641|E4BB32|7C355E
hot_cross_bun|AA783C|ECD6A1|785035
imarti|D85F1B|F0AD45|A43B22
inu_hariko|E5D8C9|B8CBD5|C84755
jalebi|EA9516|F3C24A|AA621F
jangseung|8E5136|CA9460|3E626B
jegi|DFB84F|E8D6B3|C74480
julbock|C9A954|E4CE86|A7413A
jultomte|A83B61|E2DACA|446A86
kabuto_display|3F526D|D8BC54|A93748
kadomatsu|418252|CFBC73|A74857
kagami_mochi|DEDCC8|E8B84B|3F7C6A
kalash|BD7B2C|E0B864|2F7B71
kapala|D8CABB|EDDCC3|98536E
kashiwamochi|4D8754|E6DEC0|A58052
khakkhara|B6A06E|DAD8C7|4D6985
king_cake|8F4A99|E6C443|4B9365
kleicha|A87837|DEC187|75472F
koinobori|317DA5|CEDDD5|C1465E
kourabiedes|E2D5BB|B69D7B|9F6C4E
kransekake|AF8E58|E4D5B1|916642
krapfen|B9893E|E5CB8A|B3395D
krathong|509B80|D4C260|C4488A
kukeri_mask|7F5442|CDB592|BD3F57
kulich|BF8849|E9D3AF|A95677
kumade|AD864D|E3C776|B33549
laddoo|E0AE21|F3D577|B07826
lakshmi_paduka|D0A237|E9CD7A|9B3D57
latke|A08A43|D3C17B|715C32
lebkuchen|885037|CAA36D|C58252
lotus_lantern|CE338A|EAC571|3A8D76
lulav_bundle|4D865C|C3C46A|896748
maamoul|D2BA81|EFE0B2|9B794F
mabkhara|BE923C|E2C475|426C81
mandala_offering|BEA031|E7D17E|53847A
maneki_neko|E0D9C2|B5CDBB|C23A51
mari_lwyd|D9DDE1|A8BFD0|BD478A
matzah|C3B083|E3D5AD|8C744E
megillah_case|3D7A87|CCB451|B8546E
melomakarono|A96930|D9A95A|6D4D32
menorah|C1A23D|E4CF86|546D8D
mince_pie|B98549|E2C696|73423B
misbaha|5D3D86|C29BA6|D1AE4C
mizuhiki|B72B50|E2C175|456D89
modak|DAD3AD|F2E6BD|9A7B51
moravian_star|E1C438|F4E29A|967943
nativity_manger|947746|D1BA85|657F71
nilavilakku|C7A431|EAD280|9C663B
ofrenda_sugar_skull|DFD5C9|C53D83|488CA0
omamori|6852A1|DBC78B|BB4E7D
omikuji|DDE4DE|B9CED3|C25070
paczki|B7753D|E1BF85|8C2E51
palace_lantern|C93243|DDB439|3B7288
pan_de_muerto|C68C41|E6C483|8D5A32
pandoro|D7B238|F0D780|AD7933
panettone|A66E36|DCC08A|8A3C4A
papel_picado|AC3B9F|E7B557|3A9B9B
paper_chain|D65668|E5BA42|3C91A0
parade_dragon|3B9561|E4B93B|B82D4B
parkin|72503B|BDA073|8C5C42
parol|D8B823|C5D9D8|4B769A
phurba|4B606D|B8B39C|A84054
pichkari|3C82B1|D9B844|CA4783
pizzelle|BEA55F|E1CD94|89743E
plague_doctor_mask|8F7562|D3C5A9|5A485C
prayer_wheel|AA7B36|DDC46F|337A83
qatayef|C3A15B|E4CD9B|8E6A3C
rabbit_lantern|E7D2DF|B4CCD8|C44A8C
raeuchermann|3B7785|C4AE83|BD5848
rakhri|C4386B|D7BA47|456E9D
rangda_mask|BA3D46|D9C799|3C7284
rangoli|DC9332|B14AA3|3A9A9A
ravana_effigy|7450A7|D5B33F|B83456
rosca_de_reyes|C79842|DFCA87|B4365C
rugelach|A56839|D6B881|6F4131
sakuramochi|D985AF|4B805C|E3C7AE
schwibbogen|B79A56|DFCD93|487A8A
seder_plate|7EACB5|D8E2CB|B38C46
seven_point_pinata|9A3AAF|E2B83D|2B969D
shimenawa|B7A273|DACB9C|BB4D63
shishimai_head|B72F3D|D6C65D|327A67
shofar|AD8A50|DAC398|745C49
simnel_cake|B8994B|E4D29C|925234
sky_lantern|D97835|ECD29A|A0476D
sotdae|9A7450|D0B58A|5F7D88
speculaas|A96D35|D1AA6C|714C32
stollen|B9A27B|E9DDC4|8F7159
straw_star|CFB14A|EAD685|9A7D40
sufganiyah|C48C3D|E9CD8B|B22F5D
tanabata_kazari|5D70B6|D9BF4D|C64C93
teru_teru_bozu|D6E0E1|A2C4D0|896BA6
toran|3C936C|DBA434|BC3B64
torma|C33352|E3BE45|467F8E
tsurushi_kazari|BD4E84|DEBD58|438B8D
vajra|BFA442|E3D185|5F7D94
vassilopita|CBA34B|EAD49A|9B703F
weihnachtspyramide|B48A43|E0C780|397C84
yuanbao|E1BB27|F4DC7B|A77B24
yule_log_cake|643F32|A37255|D9BE8E
zoumadeng|C1833D|E8CD7D|3F778A
'''
PALETTES={}
for line in _ROWS.strip().splitlines():
 k,body,inner,accent=line.split('|');PALETTES[k]={'body':body,'inner':inner,'accent':accent,'shell':accent,'seam':'443B43','basis':'명시한실제주재료색과종이·천·금속·속살부품의대비'}
COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
def geometry(spec,color,base_parts):
 if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
 p=PALETTES[spec.key];mod=_v2._b03 if spec.key in _v2._b03.SUBJECTS else _v2._old
 raw=_v2.geometry(spec,_MARKER,mod.geometry(spec,_MARKER));out=[]
 for mesh,c,m,r in raw:
  rr,g,b=map(float,c)
  if _same(c,_MARKER):role='body'
  elif g>rr*1.16 and g>b*1.12:
   # Actual evergreen branches and edible leaves keep their identifying green.
   out.append((mesh,_rgb('387B5C'),m,r));continue
  elif min(c)>.48:role='inner'
  elif max(c)<.13:role='seam'
  else:role='accent'
  out.append((mesh,_rgb(p[role]),m,r))
 return out
INTEGRATION={'candidate_only':True,'live_modules_changed':False,'global_scope_complete':False,'no_triangle_splitting':True,'excluded_date_aliases':['krapfen','paczki'],'dates_unchanged':True}

_BASE_GEOMETRY=geometry
def geometry(spec,color,base_parts):
 parts=_BASE_GEOMETRY(spec,color,base_parts)
 if spec.key not in PALETTES:return parts
 import numpy as np
 if len({tuple(c) for mesh,c,m,r in parts})>1 or len(parts)<2:return parts
 p=PALETTES[spec.key]
 # Cast metal rims, paper folds, braided dough strands and fine lattice members
 # are existing separate physical parts. Contrast those parts, never triangles.
 volumes=[float(np.prod(np.maximum(np.ptp(v[:,:3],axis=0),.05))) for (v,ix),c,m,r in parts]
 largest=max(volumes);result=[]
 for j,(mesh,c,m,r) in enumerate(parts):
  role='body' if volumes[j]>=largest*.68 else 'accent'
  result.append((mesh,_rgb(p[role]),m,r))
 return result
