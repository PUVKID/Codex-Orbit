"""Object-specific art direction for authored botanical/food/ritual inventories.

No key hashing/random palettes. Pigment choices follow the real material; cut
shells, crumb, glaze, seed arils and carved/metal/cloth surfaces have separate
materials. All callers receive real triangulated parts, never None.
"""
import math
from types import MappingProxyType
import decade_botanical46 as _old
import decade_botanical_b02_46 as _b02
import decade_botanical_b03_46 as _b03
from decade_botanical_b02_46 import _Builder

_SPECS={**_old.SUBJECTS,**_b02.SUBJECTS,**_b03.SUBJECTS}
# The explicit palette names and anatomical color choices deliberately replace
# the previous almost uniformly desaturated tan authoring placeholders.
_PALETTES='''
carrot E87920
radish F1EFDC
beetroot 963449
turnip C9A7C5
sweet_potato 9B506A
potato B79B68
cassava 796044
taro 94765B
ginger_root C9A56B
turmeric E88821
lotus_root D8BF8A
burdock 89704F
onion D3A85E
shallot BB7380
garlic ECE3C9
leek A8C77B
scallion E3E8BE
asparagus 5F8C3E
celery 90B867
fennel_bulb CDD6A1
broccoli 407D38
cauliflower E9E0BE
romanesco A5BD54
artichoke 718958
brussels_sprout 8DA95A
cabbage AAC37C
napa_cabbage D8DB96
bok_choy 6FA94F
kale 3F7041
spinach 4B873E
okra 7C9C3C
cucumber 4A7838
zucchini 477A3C
eggplant 53305E
bell_pepper E7B12A
chili C84229
peas 91B95C
broad_bean A6BD72
corn_cob E5C14D
pumpkin D88C24
butternut_squash CCA16A
bitter_melon 81A645
chayote A4BB69
avocado 798C37
lychee C77265
rambutan C23D31
durian 9A9E4D
jackfruit 9AA546
custard_apple 96B773
mangosteen 5C365E
passion_fruit 70405E
cacao_pod B77B35
tamarind 9C7144
physalis E18A2C
longan B9A16F
soursop 7F9F57
breadfruit A0B756
jujube A1482F
date_fruit 9D5F2B
olive_fruit 718542
chestnut 8A4B23
walnut A27642
peanut C3A56B
pistachio BCB878
cashew E2C997
almond B58147
hazelnut B1864B
pecan A76532
macadamia E3D5B4
brazil_nut 785133
acorn A5804B
ackee D0643F
bael B7A34C
medlar 9E7B4B
loquat E8B84E
salak 82512E
santol C9A45E
langsat C9B477
jabuticaba 494052
sapodilla B18A53
mamey_sapote B7773F
abiu E2C341
canistel E8B82B
lucuma 8A9743
feijoa 7EA255
pepino E7D6A2
tamarillo CA6044
horned_melon DEAB30
finger_lime 6C8744
buddhas_hand E2CE40
rose_apple E4CD8B
bilimbi 96B254
ambarella B4B65E
sea_buckthorn D98F1C
blackcurrant 494052
redcurrant BE3B38
gooseberry B2BE6A
saskatoon 666084
hawthorn BF5141
mulberry_fruit 4B345D
cloudberry E2AC45
lingonberry B84C45
cranberry B83F45
pine_nut E8DAB4
candlenut C2AE82
pili_nut B58A58
kola_nut A56C5D
areca_nut B08452
nutmeg A57B4E
tonka_bean 594435
coco_de_mer 8A6043
lotus_seed E7DAB3
ginkgo_seed E2CD84
water_caltrop 353E42
foxnut F1E8D0
sunflower_seed 645B4E
pumpkin_seed 849B52
sesame_capsule B49F64
flax_capsule B4A06C
castor_capsule 8E9E61
coffee_bean 6C4230
cacao_bean 845238
guarana_seed E67642
cardamom_pod 91A45D
star_anise 93613D
sacha_inchi 8E724A
moringa_seed C4AE7F
quinoa_panicle BD5567
buckwheat_seed 7D6449
pomegranate_aril C4444E
rice_grain EFE8D2
barley_grain C5AE70
maize_kernel E5BD44
aloe_vera 7B9D68
agave 779F8E
echeveria 9FB3A5
haworthia 486E4D
lithops A09D7D
saguaro 668E5A
barrel_cactus 96A75B
prickly_pear 7FA15E
fishbone_cactus 6C9656
rhipsalis 82A358
baseball_plant 91A78D
pony_tail_palm A29872
air_plant B7C7B0
spanish_moss B9C3B1
resurrection_plant 839466
clubmoss 669D50
quillwort 83A95A
welwitschia 94A079
baobab_pod 9D845B
kapok_pod A68B61
sweetgum_ball 92714E
eucalyptus_capsule 929B7A
acacia_pod A07945
wisteria_pod A5926C
hakea_pod 7E6F50
banksia_cone 8D7652
sycamore_seed C6B894
ash_samara C1B486
elm_samara C0C899
bladder_senna C5B185
'''
_REAL_COLORS={k:'#'+v for k,v in (line.split() for line in _PALETTES.strip().splitlines())}
_FLOWER_PALETTES='''
bleeding_heart D66391
columbine 8C6BB8
fuchsia C24C87
bird_of_paradise E09B2A
lady_slipper D6AC5E
rafflesia AE4936
corpse_flower 804657
bat_flower 4D394B
hoya E5C7D0
stephanotis E9E9D9
plumeria F0D185
gardenia E9E7D4
jasmine E9E8D8
nerine D46C99
agapanthus 8C9CD4
scabiosa 9F72B4
his_globe_thistle 7796BD
strawflower DBAB48
red_hot_poker E18A2C
banksia CEB04F
bottlebrush B63336
kangaroo_paw BC703E
mimosa_flower E4C443
jacaranda 9C81CB
bougainvillea D36BAE
poinsettia C64442
witch_hazel DCC53F
dogwood_bloom EBE9D7
milkweed BD9BC0
borage 7F9ED5
comfrey B16B9B
solomons_seal DCE3C2
lily_of_valley E8EBD9
muscari 7D80BA
tuberose E9E8D5
gentian 6B76BC
lisianthus B29BD1
flowering_tobacco D8D4A0
acanthus_flower B092AA
amaranth_flower B54864
pincushion_protea E29D25
strelitzia_nicolai E4E4D6
osmanthus E5BE51
heather BB77A1
coral_bells CB6E8E
monkshood 777DBB
sea_holly 8DA6B1
teasel A38E62
hepatica C6A4DA
pulmonaria 899ED1
primula D56F9F
adonis E5C638
eranthis E8D66B
trillium EBE7D3
uvularia E3CA78
erythronium CB8DBA
fritillaria A47D98
leucocoryne C1B5DD
camassia 849CD4
sparaxis E6A944
ixia D6A1BB
tigridia DD913A
watsonia D7819F
verbena BC6EAA
lantana E6B54D
pentas CF6F93
nemesia E4D3A9
diascia D781A3
torenia 8677BD
bacopa E6E9D7
osteospermum B393CD
calceolaria E5BD37
cleome D397C3
corydalis 859BCC
corylopsis E4D58B
stachyurus C4CA88
dicentra_cucullaria E7E8D9
parnassia E8E9D7
abelia DCB9CE
weigela CD819E
deutzia E8E4D2
philadelphus E7DEBF
kerria E2C431
chaenomeles D46C76
spiraea E9E7D7
exochorda E7E5D4
ceanothus 7C9CCA
skimmia D6BECC
'''
_REAL_COLORS.update({k:'#'+v for k,v in (line.split() for line in _FLOWER_PALETTES.strip().splitlines())})
_FOOD_TYPES={k:v for k,v in _b02._TYPES.items() if k in _b02._BAKED_KEYS|_b02._DESSERT_KEYS|_b02._PASTA_KEYS|_b02._SAVORY_KEYS}
# Named actual materials, not arbitrary per-key color permutations.
for _key,_typ in _FOOD_TYPES.items():
    _REAL_COLORS.setdefault(_key,'#D9C38F' if _typ.startswith('pasta_') else '#CBA565' if _key in _b02._BAKED_KEYS else '#D8C7A4' if _key in _b02._DESSERT_KEYS else '#D0BD8C')
_REAL_COLORS.update({k:'#'+v for k,v in (line.split() for line in '''
baguette C6954F
croissant D0A24F
pretzel A87334
bagel BB8B43
brioche C49442
focaccia C6A35B
sourdough B28B50
naan D9BD7B
pita D9BF84
cinnamon_roll BF8C4F
macaron D5A7B3
madeleine D2B16A
financier B98A49
scone C8AE7A
muffin AD8950
cupcake D796AF
cream_puff C5A15B
eclair A77A4D
mille_feuille CAA569
opera_cake 856044
swiss_roll D9BA7D
baumkuchen C9A25F
cheesecake E8D49C
pavlova ECE6D6
meringue ECE5D3
panna_cotta EEE7D4
creme_brulee C0A04F
flan D9B864
baklava C4A15B
lokum D8A0A8
halva CBB98B
marzipan E5CEA0
nougat E4D9B8
mochi DDB6C6
dorayaki B68A43
tanghulu C84A3D
ciabatta C6A976
pumpernickel 65513C
injera B5A785
lavash D8C18A
grissini BFA15B
knackebrod A58851
simit B9853D
pide CBA35E
english_muffin D5C496
crumpet D6C996
arepa E4CC82
cornbread E0BD55
mantou ECE8D7
fa_gao E7DFD0
appam EAE5CC
idli ECE9D8
parotta CEB273
michetta CAA65D
bread_bowl AC7D39
canele 744B2E
pastel_de_nata E5CA70
linzer_cookie D3BD85
stroopwafel B88A45
florentine C0924A
biscotti C8AF78
tuille D6BD7C
ladyfinger D9C587
amaretti B8975B
polvoron E2D6B7
shortbread DBC88B
galette_bretonne C69B4F
fortune_cookie D4B66D
cigarette_cookie D5BE7F
jammie_wheel D2B67C
rock_cake BBA16B
sachertorte 684332
dobos_torte B38D4C
black_forest 624539
tiramisu A28562
charlotte_cake D0B578
fraiser E0B7AE
saint_honore BD9453
paris_brest BA9658
mont_blanc B99A70
baked_alaska E8DFCA
trifle D0A5A8
clafoutis D8C68C
far_breton CCB67D
rice_pudding E4DCC0
semolina_halva BEA266
kulfi DACC98
granita C6D8CF
cassata C6D2A5
malabi E9DED6
rice_ball E8E3CB
sushi_nigiri D97C65
maki_roll 75834E
kimbap 7C8C48
bibimbap 87A54B
tteokbokki C74629
mandu E1D7B8
baozi ECE4CD
siu_mai DCC455
zongzi 687D3C
spring_roll C5A052
samosa C09A4D
empanada BF9245
pizza_slice E0B94D
taco C9AF54
burrito D6BD8B
falafel 98813D
hummus D9C488
couscous D7BF71
paella D2AE37
ramen D6B862
pho D7D4A8
udon E6E3CB
pad_thai C5A26C
bibim_noodles C84B30
hotteok B38A3E
bungeoppang B68E40
korean_pancake_scallion 90A54E
japchae B0A47B
arancini B58C37
omurice E6C149
polenta D9BF4F
tabouleh 87A34C
biryani D9BB69
nasi_tumpeng DCC14E
soba 9D9271
naengmyeon A49E82
jajangmyeon 69503A
laksa D2914B
kibbeh A7864B
spanakopita BAA15D
quiche D0B874
calzone BC924B
'''.strip().splitlines())})
for _k,_n,_c,_t,_e,_f in _old._FESTIVE_DATA:
    _REAL_COLORS.setdefault(_k,'#'+_c)
for _k,_n,_c,_t,_e,_f in _b03._DATA:
    _REAL_COLORS.setdefault(_k,{'straw_goat':'#CDA955','straw_mobile':'#D4BC77','flat_straw_star':'#DBC27A','stocking':'#BD343D','red_envelope':'#C93E35','chinese_lion':'#D4AD37','daruma':'#C73E32','japanese_lion':'#A83A32','bobble_ox':'#BE3C36','paper_dog':'#EEE8D4','beckoning_cat':'#EDE9D5','horse_skull_pole':'#E8E0C9','glass_bauble':'#BA4B47','palace_lantern':'#CB5438','lotus_lantern':'#D88CB5','rabbit_lantern':'#EAE6D3','many_point_star':'#E7D594','cracker':'#346F74','calendar_doors':'#856248','gnome':'#A13C3A','star_lantern':'#D5A947','sycee':'#DBBD4F','festival_streamers':'#A798CC','prayer_beads':'#87624B'}.get(_t,'#'+_c))
COLORS=MappingProxyType({k:_REAL_COLORS.get(k,s.color) for k,s in _SPECS.items()})

def _linear(hexcode):
    return tuple((int(hexcode[i:i+2],16)/255.)**2.2 for i in (1,3,5))

def _shell(b,pos,rx,ry,rz,outer,inner):
    """An opened nutshell with actual hollow interior and a chipped ellipse rim."""
    np=b.np
    for side in (0,1):
        pts=[];ix=[]
        for row in range(17):
            a=row/16*math.pi
            for col in range(25):
                q=math.pi+col/24*math.pi;shrink=1 if side==0 else .88
                pts.append((pos[0]+rx*shrink*math.sin(a)*math.cos(q),pos[1]+ry*shrink*math.cos(a),pos[2]+rz*shrink*math.sin(a)*math.sin(q)))
        for row in range(16):
            for col in range(24):
                o=row*25+col;n=o+25;ix.extend((o,n,o+1,o+1,n,n+1) if not side else (o+1,n,o,n+1,n,o+1))
        b.mesh(pts,ix,outer if side==0 else inner)
    b.tube([(pos[0]+rx*math.cos(a),pos[1]+ry*math.sin(a),pos[2]+.45*math.sin(a*13)) for a in np.linspace(0,math.tau,90)],.7,outer,True)

def _nuts(spec,color):
    import numpy as np
    from seed_geometry46 import visual_override_geometry
    k=spec.key
    if k in ('pecan','cashew'):return visual_override_geometry(spec,color)
    if k not in {'walnut','almond','peanut','hazelnut','pistachio','macadamia','brazil_nut','chestnut','acorn'}:return None
    b=_Builder(color);cream=_linear('#EAD5A4');ochre=_linear('#9A6C3B');ivory=_linear('#F3E6C7');skin=_linear('#A96A42');np=b.np
    if k=='walnut':
        _shell(b,(-15,-2,-3),12,21,10,ochre,cream)
        for side in (-1,1):
            b.ball((12+side*5,1,3),(6,23,6),cream)
            for j in range(13):
                y=-20+j*3.3
                b.tube([(12+side*(3+q*1.4),y+1.6*math.sin(q*1.2+j*.7),8+.5*math.cos(q)) for q in range(6)],.65,ochre)
        b.tube([(12,y,7.8) for y in np.linspace(-22,22,40)],.7,skin)
    elif k=='almond':
        _shell(b,(-13,-3,-4),11,25,8,ochre,cream)
        b.ball((12,2,4),(8,24,5),color)
        for j in range(7):
            x=(j-3)*1.8;b.tube([(12+x*math.sin(a),24*math.cos(a)+2,8.6+.25*math.sin(a*5+j)) for a in np.linspace(.15,math.pi-.15,55)],.25,skin)
        for j in range(35):a=j*2.4;r=math.sqrt(j/35);b.ball((-13+8*r*math.cos(a),-3+22*r*math.sin(a),-3),(.8,1,.4),skin)
    elif k=='peanut':
        for y in (-10,11):_shell(b,(-11,y,-3),11,14,8,color,cream)
        for y in (-10,11):
            b.ball((11,y,3),(7,10,6),_linear('#D9A08D'));b.tube([(11,y-8,8),(10,y,9),(11,y+8,8)],.35,ivory)
        for y in range(-20,24,4):b.tube([(-20,y,0),(-11,y+1,1),(-2,y,0)],.5,ochre)
    elif k=='hazelnut':
        _shell(b,(-10,0,-3),17,19,12,ochre,cream);b.ball((13,3,6),(11,13,10),ivory)
        b.profile([(0,-19),(12,-19),(16,-10),(0,-10)],(-10,0,-3),_linear('#806237'))
        for j in range(17):a=j*2.4;b.ball((-10+12*math.cos(a),-12+3*math.sin(a),7),(1.6,1.6,1),ochre)
    elif k=='pistachio':
        for side in (-1,1):_shell(b,(side*7,0,-4),6,24,9,ivory,cream)
        b.ball((0,0,4),(6,19,7),_linear('#9BA94A'))
        for y in (-13,-3,8):b.tube([(-4,y,9),(0,y+1,11),(4,y,9)],.35,_linear('#915C74'))
    elif k=='macadamia':
        _shell(b,(-12,-2,-3),17,17,15,_linear('#845C35'),cream);b.ball((14,3,8),(13,13,12),ivory)
        b.tube([(10,-9,17),(14,0,20),(15,14,15)],.3,cream)
    elif k=='brazil_nut':
        b.wedge([(-15,-25),(18,-16),(6,28)],12,ivory)
        for p,q in zip([(-15,-25),(18,-16),(6,28)],[ (18,-16),(6,28),(-15,-25)]):b.tube([(p[0],6,p[1]),(q[0],6,q[1])],1.3,_linear('#775136'))
        for j in range(13):b.tube([(-10+j*.8,6.4,-18+j*2),(9,6.6,-12+j*2)],.22,cream)
    elif k=='chestnut':
        b.profile([(0,-23),(13,-21),(24,-8),(25,6),(17,19),(3,28),(0,31)],color=color,scale=(1,1,.72))
        b.ball((0,-13,14),(19,9,1),cream)
        for j in range(13):a=j*math.pi/12;b.tube([(19*math.cos(a),-13+7*math.sin(a),15),(15*math.cos(a),-19,13)],.25,ochre)
    else:
        b.profile([(0,-26),(10,-23),(14,-8),(13,9),(0,16)],color=color)
        b.profile([(0,9),(15,9),(16,14),(12,24),(0,27)],color=ochre)
        for row in range(4):
            for j in range(11):a=j*math.tau/11+row*.3;r=15-row*2;b.ball((r*math.cos(a),12+row*3,r*math.sin(a)),(1.4,1.4,1.3),skin)
        b.tube([(0,27,0),(2,35,0)],1,ochre)
    return b.finish()

# These cuts/poses are deliberately tied to actual anatomy or preparation.
_CUT_VEGETABLES={'beetroot':(17,16,'#A92743',8),'radish':(13,24,'#F2ECD4',0),'turnip':(18,17,'#E8E4D0',5),'sweet_potato':(13,28,'#E4AA46',0),'potato':(21,16,'#E4D29E',6),'cassava':(9,28,'#F3E4BE',0),'taro':(15,24,'#D7C0B4',35),'ginger_root':(8,15,'#E8CB88',0),'turmeric':(6,17,'#EB9C24',0),'burdock':(4,28,'#DBCCA2',0),'onion':(18,21,'#EFE4C4',9),'shallot':(11,24,'#E9CBC8',7),'fennel_bulb':(16,22,'#EDF0CD',6),'cucumber':(10,26,'#C8DC94',15),'zucchini':(13,27,'#E3E6B4',16),'eggplant':(18,24,'#E0DDAD',32),'bell_pepper':(21,20,'#EFD66F',12),'chayote':(20,23,'#D5DCA8',1)}
_BREAD_KEYS=set('baguette croissant pretzel bagel brioche focaccia sourdough naan pita cinnamon_roll scone muffin'.split())|set(list(_b02._KEYS)[list(_b02._KEYS).index('ciabatta'):list(_b02._KEYS).index('sfogliatella')])
_DESSERT_KEYS=set('waffle pancake crepe cannoli churro macaron madeleine financier cupcake cream_puff eclair mille_feuille opera_cake swiss_roll baumkuchen cheesecake pavlova meringue panna_cotta creme_brulee flan baklava lokum halva marzipan nougat mochi dorayaki tanghulu hotteok bungeoppang'.split())|_b02._DESSERT_KEYS|(_b02._BAKED_KEYS-_BREAD_KEYS)
_SHELL_SEED_KEYS={'candlenut','pili_nut','kola_nut','areca_nut','nutmeg','tonka_bean','coco_de_mer','lotus_seed','ginkgo_seed','water_caltrop','foxnut','sunflower_seed','pumpkin_seed','sesame_capsule','flax_capsule','castor_capsule','coffee_bean','cacao_bean','guarana_seed','cardamom_pod','star_anise','sacha_inchi','moringa_seed','quinoa_panicle','buckwheat_seed','pomegranate_aril','rice_grain','barley_grain','maize_kernel','pine_nut'}

# Relative orientation is semantic, not the position of a key in a generated list.
_POSE={
 'baguette':(0,0,-.38),'croissant':(.08,.24,.12),'pretzel':(.18,.1,-.15),'bagel':(.27,-.15,.17),
 'brioche':(.12,-.25,.07),'focaccia':(0,.22,-.22),'sourdough':(.1,-.18,.12),'naan':(0,.12,-.18),'pita':(.1,.23,.18),
 'carrot':(0,.1,-.22),'radish':(.06,-.13,.15),'beetroot':(.14,.25,-.08),'turnip':(.1,-.21,.1),'sweet_potato':(.18,.25,-.38),'potato':(.15,-.23,.33),
 'cassava':(.12,.3,-.35),'taro':(.12,-.22,.12),'ginger_root':(.12,.25,-.1),'turmeric':(.1,-.2,.25),'burdock':(.1,.18,-.32),
 'lotus_root':(.64,.2,-.2),'onion':(.08,.21,-.12),'shallot':(.1,-.2,.15),'garlic':(.1,.27,.05),'leek':(.08,.2,-.25),'scallion':(.04,-.2,.18),
 'asparagus':(.05,.22,-.15),'celery':(.12,.25,.13),'fennel_bulb':(.15,.18,-.17),'broccoli':(.08,-.25,-.15),'cauliflower':(.2,.23,.08),
 'romanesco':(.1,-.2,.14),'artichoke':(.14,.25,-.1),'brussels_sprout':(.1,-.3,.2),'cabbage':(.15,.23,-.12),'napa_cabbage':(.08,.2,.18),
 'bok_choy':(.15,-.22,-.13),'kale':(.08,.24,.16),'spinach':(.1,-.3,-.17),'okra':(.13,.2,-.32),'cucumber':(.13,-.2,.3),
 'zucchini':(.14,.24,-.25),'eggplant':(.05,-.25,.25),'bell_pepper':(.18,.25,.08),'chili':(.08,-.15,-.28),'peas':(.12,.2,-.21),
 'broad_bean':(.15,-.2,.18),'corn_cob':(.14,.23,-.2),'bitter_melon':(.12,-.3,.27),'chayote':(.14,.25,-.14),
 'walnut':(.05,-.2,-.08),'almond':(.1,.24,-.25),'peanut':(.08,-.2,.26),'pistachio':(.08,.25,-.2),'hazelnut':(.12,-.2,.17),
 'macadamia':(.08,.22,-.12),'brazil_nut':(.7,.2,-.15),'chestnut':(.12,-.18,.1),'acorn':(.08,.2,-.2),
 'coffee_bean':(.12,.24,-.42),'cacao_bean':(.12,-.25,.26),'rice_grain':(.06,.2,-.25),'maize_kernel':(.2,-.3,.2),'water_caltrop':(.15,.18,-.2),
 'sunflower_seed':(.1,-.25,-.3),'pumpkin_seed':(.1,.22,.25),'pomegranate_aril':(.1,-.2,-.1),'buckwheat_seed':(.12,.3,.2),'pine_nut':(.08,-.2,.32),
}

def _copy_pose(parts,angles=(0,0,0),scale=(1,1,1),pos=(0,0,0),relief=0):
    import numpy as np
    from calendar_renderer import rotation
    matrix=rotation((0,0,1),angles[2])@rotation((0,1,0),angles[1])@rotation((1,0,0),angles[0]);out=[]
    scale=np.array(scale,dtype=float)
    for (v,i),c,m,r in parts:
        v=v.copy();xyz=v[:,:3].astype(float);nn=v[:,3:].astype(float)
        if relief:
            # A deterministic, material-scale surface grain; never key/hash noise.
            delta=relief*np.sin(xyz[:,0]*1.7)*np.cos(xyz[:,1]*1.13)*np.sin(xyz[:,2]*1.41)
            xyz+=nn*delta[:,None]
        v[:,:3]=(xyz*scale)@matrix.T+pos
        nn=(nn/scale)@matrix.T;ll=np.linalg.norm(nn,axis=1);nn[ll<1e-9]=(0,0,1);nn/=np.linalg.norm(nn,axis=1)[:,None];v[:,3:]=nn
        out.append(((v,i),c,m,r))
    return out

def _cut_root(spec,color,base):
    import numpy as np
    k=spec.key;rx,ry,flesh,n=_CUT_VEGETABLES[k];b=_Builder(color);fc=_linear(flesh);dark=_linear('#9F7045');skin=color
    # An intact specimen and its cut portion remain one ingredient subject.
    intact=_copy_pose(base,_POSE.get(k,(.08,.2,-.17)),(.70,.70,.70),(-13,2,-4),.04)
    x=15;y=-7;sx=rx*.68;sy=min(ry*.7,19)
    b.ball((x,y,3),(sx+1.1,sy+1.1,2.7),skin);b.ball((x,y,5),(sx,sy,1.2),fc)
    if k in ('onion','shallot','fennel_bulb'):
        for j in range(1,n+1):
            rr=j/(n+1);b.tube([(x+sx*rr*math.cos(a),y+sy*rr*math.sin(a),6.2) for a in np.linspace(0,math.tau,70)],.22,_linear('#BFA69B') if k=='shallot' else _linear('#C4C89E'),True)
    elif k=='beetroot':
        for rr in (.28,.52,.75):b.tube([(x+sx*rr*math.cos(a),y+sy*rr*math.sin(a),6.2) for a in np.linspace(0,math.tau,70)],.3,_linear('#F0A0AD'),True)
        b.ball((x,y,6.4),(1.4,1.7,.5),_linear('#EBB5C2'))
    elif k in ('cucumber','zucchini','bell_pepper','eggplant'):
        for j in range(n):
            a=j*2.39996;r=.38+.2*math.sin(j*.9);b.ball((x+sx*r*math.cos(a),y+sy*r*math.sin(a),6.4),(.45,1.1,.35),_linear('#EDE1AF') if k!='bell_pepper' else _linear('#FAE6B3'))
        if k=='bell_pepper':
            for j in range(3):a=j*math.tau/3;b.ball((x+sx*.55*math.cos(a),y+sy*.55*math.sin(a),6.3),(sx*.2,sy*.3,.4),_linear('#C5911E'))
    elif k=='taro':
        for j in range(n):a=j*2.4;r=math.sqrt(j/n);b.ball((x+sx*.85*r*math.cos(a),y+sy*.85*r*math.sin(a),6.3),(.25,.6,.25),_linear('#9B6D88'))
    elif n:
        for j in range(n):a=j*2.4;b.ball((x+sx*.7*math.cos(a),y+sy*.6*math.sin(a),6.3),(.6,.7,.3),dark)
    else:
        for j in range(7):
            xx=x+(j-3)*sx/4;b.tube([(xx,y-sy*.8,6.2),(xx+.4,y,6.4),(xx,y+sy*.8,6.2)],.12,_linear('#C7AE78'))
    return intact+b.finish()

def _bread_details(spec,color,parts):
    import numpy as np
    b=_Builder(color);k=spec.key;cream=_linear('#EED7A0');crust=_linear('#895B2A');seed=_linear('#F1DFAC')
    if k=='croissant':
        # Replace the previous visible bead chain with one continuous laminated body.
        pts=[];ix=[];rows=65;cols=25
        for j in range(rows):
            u=j/(rows-1);a=.12*math.pi+u*.76*math.pi;cx=27*math.cos(a);cy=-10+20*math.sin(a);rad=2+9*math.sin(math.pi*u)**.7
            for q in range(cols):
                t=q*math.tau/(cols-1);pts.append((cx+rad*math.cos(a)*math.cos(t),cy+rad*math.sin(a)*math.cos(t),rad*.86*math.sin(t)))
        for j in range(rows-1):
            for q in range(cols-1):o=j*cols+q;n=o+cols;ix.extend((o,n,o+1,o+1,n,n+1))
        b.mesh(pts,ix,color)
        for j in range(1,14):
            u=j/14;a=.12*math.pi+u*.76*math.pi;cx=27*math.cos(a);cy=-10+20*math.sin(a);rr=2+9*math.sin(math.pi*u)**.7
            b.tube([(cx+rr*math.cos(a)*math.cos(t),cy+rr*math.sin(a)*math.cos(t),rr*.87*math.sin(t)) for t in np.linspace(0,math.pi,45)],.36,crust)
        return b.finish()
    if k=='baguette':
        for y in (-23,-12,-1,10,21):
            b.blade((-6,y-3,7),-1.1,1.4,14,cream,1)
            b.tube([(-6,y-3,8),(0,y,10),(6,y+3,8)],.3,crust)
    elif k in ('bagel','simit'):
        for j in range(60):a=j*2.4;r=15 if k=='bagel' else 21;b.ball((r*math.cos(a),5 if k=='simit' else r*math.sin(a),r*math.sin(a) if k=='simit' else 8),(.45,.45,1.1),seed)
    elif k in ('ciabatta','pumpernickel'):
        # A large, pale cut face with open crumb makes the loaf identity legible.
        b.box((0,0,27),(35,12 if k=='ciabatta' else 23,1.2),_linear('#D2BF95') if k!='pumpernickel' else _linear('#8A7453'))
        for j in range(28 if k=='ciabatta' else 45):
            a=j*2.4;r=math.sqrt(j/45);xx=15*r*math.cos(a);yy=(5 if k=='ciabatta' else 10)*r*math.sin(a);b.ball((xx,yy,28),(1.5 if k=='ciabatta' else .5,.8,.3),crust if k=='ciabatta' else seed)
    elif k=='sourdough':
        for ss in (-1,1):
            b.tube([(-19,10,ss*12),(0,19,0),(19,10,-ss*12)],1,cream)
            for j in range(9):b.tube([(-17+j*4,12+4*math.sin(j/8*math.pi),ss*(10-j*2)),(-16+j*4,12+4*math.sin(j/8*math.pi),ss*(8-j*2))],.3,crust)
    elif k=='focaccia':
        for j in range(17):a=j*2.4;r=math.sqrt(j/17);b.ball((19*r*math.cos(a),6,14*r*math.sin(a)),(1.3,.5,1.5),_linear('#605C2B'))
        for j in range(7):b.blade((-16+j*5,6,-8+j%2*9),.5, .45,5,_linear('#648045'),0)
    elif k in ('naan','lavash','parotta','injera','appam','idli','arepa','cornbread','knackebrod','crumpet','english_muffin'):
        # Brown blister marks and pale flour are distinct actual surface features.
        for j in range(23):
            a=j*2.4;r=math.sqrt(j/23);xx=20*r*math.cos(a);zz=20*r*math.sin(a)
            b.ball((xx,4 if k in ('naan','injera','lavash','parotta','knackebrod') else 8,zz),(1.4 if k not in ('idli','appam') else .5,.35,1.7),crust if k not in ('idli','appam') else seed)
    elif k in ('mantou','fa_gao'):
        for j in range(5):b.tube([(-12+j*6,13,-10),(-10+j*5,16,0),(-12+j*6,13,10)],.3,cream)
    else:
        # Existing molded structures stay exposed; their material grain is revised below.
        pass
    extra_tilt=.70 if k in _b02._BAKED_KEYS or k in {'focaccia','naan','pita','cinnamon_roll'} else 0
    return parts+b.finish(extra_tilt)

def _dessert_details(spec,color,parts):
    import numpy as np
    b=_Builder(color);k=spec.key;cream=_linear('#F3E9CF');chocolate=_linear('#603A2B');berry=_linear('#C84860');pistachio=_linear('#96A64B')
    if k in ('sachertorte','eclair','opera_cake','black_forest','tiramisu','dobos_torte','swiss_roll','baumkuchen'):
        if k in ('eclair','sachertorte'):b.tube([(-15,9,-14),(0,11,0),(15,9,14)],.45,cream)
        elif k=='swiss_roll':b.tube([(27,r*math.cos(a),r*math.sin(a)) for a in np.linspace(0,math.tau*2.6,105) for r in [1+a*.8]],.7,cream)
        elif k=='baumkuchen':
            for rr in (11,14,17,20,23):b.ring((0,13.6,0),rr,.2,cream)
        else:
            for j in range(15):a=j*2.4;r=16*math.sqrt(j/15);b.box((r*math.cos(a),15,r*math.sin(a)),(2,.8,5),chocolate,angle=a)
    elif k in ('strawberry_tart','fraiser','charlotte_cake','trifle','pavlova','cassata','clafoutis'):
        for j in range(7):a=j*math.tau/7;r=17;b.ball((r*math.cos(a),15 if k not in ('clafoutis','trifle') else 8,r*math.sin(a)),(2.7,3.5,2.7),berry)
    elif k in ('macaron','cupcake','panna_cotta','malabi','lokum','mochi'):
        if k=='macaron':b.ring((0,0,0),22,1.5,cream)
        elif k=='cupcake':
            for j in range(13):a=j*2.4;r=10*math.sqrt(j/13);b.ball((r*math.cos(a),20-j%3*3,r*math.sin(a)),(.5,.8,.5),berry)
        else:
            for j in range(12):a=j*2.4;r=12*math.sqrt(j/12);b.ball((r*math.cos(a),17 if k=='panna_cotta' else 13,r*math.sin(a)),(.5,.3,1.1),pistachio)
    elif k in ('nougat','halva','baklava','florentine','kulfi','biscotti'):
        for j in range(21):a=j*2.4;r=16*math.sqrt(j/21);b.ball((r*math.cos(a),9 if k not in ('kulfi',) else 29,r*math.sin(a)),(1,.5,2.5),pistachio if j%2 else cream)
    else:
        # Preserve the actual molded surface; no floating generic garnish is added.
        pass
    extra_tilt=.70 if k in _b02._DESSERT_KEYS|_b02._BAKED_KEYS or k in {'macaron','financier','scone','mille_feuille','opera_cake','swiss_roll','baumkuchen','cheesecake','pavlova','panna_cotta','creme_brulee','flan','baklava','lokum','halva','nougat'} else 0
    return parts+b.finish(extra_tilt)


_FLOWER_KEYS=(set(_old._FLORA_TYPES)-{'pitcher_plant','sundew','venus_flytrap','balloon_milkweed'}-set(r[0] for r in _old._FLORA_DATA[52:]))|_b02._FLOWER_KEYS
_CROP_KEYS={r[0] for r in _old._DATA[:43]}
_FRUIT_KEYS={r[0] for r in _old._DATA[43:60]}|_b02._FRUIT_KEYS
_NUT_KEYS={r[0] for r in _old._DATA[60:71]}|_SHELL_SEED_KEYS
_ORGAN_KEYS=(_b02._ORGAN_KEYS|{r[0] for r in _old._FLORA_DATA[52:]}|{'pitcher_plant','sundew','venus_flytrap','balloon_milkweed'})
_PASTA_KEYS=_b02._PASTA_KEYS|{'ravioli','farfalle','fusilli','penne','lasagna','spaghetti'}
_FOOD_KEYS={r[0] for r in _old._DATA[71:]}|_b02._BAKED_KEYS|_b02._DESSERT_KEYS|_b02._PASTA_KEYS|_b02._SAVORY_KEYS|set(_old._FESTIVE_TYPES)-{'menorah','hanukkiah','dreidel','advent_wreath','christingle','kadomatsu','shimenawa','ofrenda_sugar_skull','papel_picado','krathong','rakhri','rangoli','toran','hagoita','hamaya','omamori','mizuhiki','kumade'}
_METAL_TYPES={'vajra','vajra_bell','ring_staff','standing_oil_lamp','woman_lamp','ritual_tray','sacred_pot','sacred_footprints','citron_box','spice_tower','scroll_case','offering_tiers','sycee','square_censer'}
_FABRIC_TYPES={'stocking','festival_streamers','doll_mobile','weather_doll','paper_dog','beckoning_cat','carp_streamer','paper_wand','paper_chain','red_envelope','sky_lantern','lotus_lantern','star_lantern'}


def _retone(spec,color,parts):
    import numpy as np
    typ=_b03._TYPES.get(spec.key,_b02._TYPES.get(spec.key,_old._FLORA_TYPES.get(spec.key,'')))
    metal_object=typ in _METAL_TYPES or spec.key in {'menorah','hanukkiah','rakhri'}
    out=[]
    for (v,ix),c,m,r in parts:
        cc=np.asarray(c,dtype=float);dist=np.linalg.norm(cc-np.asarray(color))
        # Preserve the requested natural primary pigment; separate actual materials.
        if dist<.025:tint=color
        elif cc[1]>cc[0]*1.18 and cc[1]>cc[2]*1.14:
            tint=_linear('#5D8F45') if spec.key not in {'kale','spinach','broccoli','eggplant'} else _linear('#3F703D')
        elif min(cc)>.50 and max(cc)-min(cc)<.33:tint=_linear('#EEE6CF')
        elif cc[0]>.45 and cc[1]>.28 and cc[2]<.22:tint=_linear('#D7AF4F') if metal_object else _linear('#D5B56D')
        elif cc[0]<.12 and cc[1]<.12 and cc[2]<.12:tint=_linear('#40342C')
        elif cc[0]>.18 and cc[1]<cc[0]*.4 and cc[2]<cc[0]*.5:tint=_linear('#BF3E42')
        elif cc[0]>.18 and cc[0]>cc[1]*1.35 and cc[1]>cc[2]*1.25:
            tint=_linear('#71482F') if spec.key not in _DESSERT_KEYS else _linear('#65412E')
        else:tint=tuple(cc)
        if metal_object:m=.65;r=.32
        elif spec.key in _FRUIT_KEYS:r=.42 if spec.key in {'mangosteen','jabuticaba','tamarillo','olive_fruit','redcurrant','blackcurrant'} else .64
        elif spec.key in _NUT_KEYS:r=.79 if spec.key not in {'pomegranate_aril','coffee_bean'} else .44
        elif spec.key in _BREAD_KEYS:r=.91
        elif typ in _FABRIC_TYPES:r=.91
        elif typ=='glass_bauble':m=.13;r=.19
        else:r=min(.88,max(.44,r))
        out.append(((v,ix),tuple(tint),m,r))
    return out


def _anatomical_accents(spec,color,parts):
    """Only place additional details where the actual object owns that anatomy."""
    import numpy as np
    b=_Builder(color);k=spec.key;typ=_b02._TYPES.get(k,_old._FLORA_TYPES.get(k,''));ivory=_linear('#F2E6BD');brown=_linear('#765034')
    if k in {'coffee_bean','cacao_bean','pine_nut','rice_grain','barley_grain','maize_kernel'}:
        if k=='coffee_bean':
            b.tube([(-1.6*math.sin(y*.15),y,5.6) for y in np.linspace(-19,19,75)],.75,_linear('#3D2921'))
            b.tube([(2-1.6*math.sin(y*.15),y,5.6) for y in np.linspace(-19,19,75)],.25,_linear('#B48A5A'))
        elif k=='cacao_bean':
            for j in range(9):
                a=j*math.tau/9;b.tube([(16*math.sin(u)*math.cos(a),25*math.cos(u),11*math.sin(u)*math.sin(a)+.5*math.sin(u*18+j)) for u in np.linspace(.15,math.pi-.15,65)],.3,brown)
        elif k=='rice_grain':
            b.ball((0,-21,5),(2,4,.6),_linear('#D8C8A2'));b.tube([(1.3*math.sin(y*.09),y,5.3) for y in np.linspace(-22,22,60)],.18,_linear('#D4C49F'))
        elif k=='pine_nut':
            for ss in (-1,1):b.tube([(ss*5*math.sin(a),27*math.cos(a),5.1) for a in np.linspace(.13,math.pi-.13,60)],.25,_linear('#BAA674'))
        elif k=='barley_grain':
            b.tube([(0,y,5.5) for y in np.linspace(-22,22,50)],.6,_linear('#8E774A'))
            for ss in (-1,1):b.tube([(ss*3,-21,3),(ss*4,-30,0)],.2,ivory)
        else:
            b.ball((0,-14,6),(7,6,1),ivory);b.tube([(-12,13,5),(0,18,6),(12,13,5)],.35,_linear('#B98C2D'))
    elif k in _FLOWER_KEYS and typ in {'single','collar','triple','marked','tiger','fringedstar','fourbowl','woodflower','star','pinwheel','crown'}:
        # Species-specific petal number/width defines the vein fan and stamens.
        n=max(3,min(18,spec.count));w=spec.width;l=spec.length;center=(0,8,5)
        for j in range(n):
            a=j*math.tau/n
            b.tube([(center[0]-r*math.sin(a),center[1]+r*math.cos(a),5+.006*r*r) for r in np.linspace(4,min(l*.73,18),16)],.13,ivory)
        if typ=='fringedstar':
            for j in range(15):a=j*math.tau/15;b.tube([(2*math.cos(a),8+2*math.sin(a),6),(9*math.cos(a),8+9*math.sin(a),11)],.18,_linear('#B7BE79'))
    elif k in {'lychee','mangosteen','passion_fruit','longan','avocado'}:
        # Existing cut anatomy receives contrasting seed rims, never a fictitious garnish.
        if k=='avocado':b.tube([(8*math.cos(a),-3+11*math.sin(a),15) for a in np.linspace(0,math.tau,60)],.35,_linear('#7C542E'),True)
        elif k=='longan':b.ball((1,1,15),(2,2,.6),ivory)
        elif k=='mangosteen':
            for q in range(4):a=q*math.tau/4;b.blade((0,17,0),a,4,13,_linear('#547E39'),3)
    elif k in {'rambutan','durian','jackfruit','salak','horned_melon','bitter_melon'}:
        # The existing full surface is the distinguishing texture; keep it unoccluded.
        pass
    return parts+b.finish()


def geometry(spec,color,base_parts):
    """Complete art-directed geometry for every COLORS key, with no external IO/GPU."""
    k=spec.key
    if k not in COLORS:raise KeyError(k)
    if not base_parts:
        module=_b03 if k in _b03.SUBJECTS else _b02 if k in _b02.SUBJECTS else _old
        base_parts=module.geometry(spec,color)
    rebuilt=_nuts(spec,color)
    if rebuilt is not None:
        parts=rebuilt
    elif k in _CUT_VEGETABLES:
        parts=_cut_root(spec,color,base_parts)
    else:
        parts=list(base_parts)
        if k in _BREAD_KEYS:parts=_bread_details(spec,color,parts)
        elif k in _DESSERT_KEYS:parts=_dessert_details(spec,color,parts)
        parts=_anatomical_accents(spec,color,parts)
    parts=_retone(spec,color,parts)
    typ=_b03._TYPES.get(k,_b02._TYPES.get(k,_old._FLORA_TYPES.get(k,'')))
    if k in _CUT_VEGETABLES:angles=(.02,.08,0);scale=(1,1,1)
    elif k in _POSE:angles=_POSE[k];scale=(1,1,1)
    elif k in _FLOWER_KEYS:
        if typ in {'arched','pendant','coiled_bells','paired_bells','bells_down','hangingchain','beadchain','checkbell','breeches'}:angles=(.05,-.18,.14)
        elif typ in {'spike','torch','brush','bottle','urns','double_spike','heather','hoods','helmet','forkedspike','raceme'}:angles=(.08,.26,-.14)
        elif typ in {'single','triple','collar','pinwheel','star','fourbowl','marked','tiger','fringedstar'}:angles=(.04,-.15,.18)
        else:angles=(.06,.22,-.1)
        scale=(1.03,1,.96)
    elif k in _FRUIT_KEYS:angles=(.08,-.23,.16) if typ not in {'hangingberries','clusterfruit','peelcluster','berrybranch'} else (.04,.27,-.18);scale=(1,.98,1.04)
    elif k in _NUT_KEYS:angles=(.08,.22,-.19);scale=(.97,1.03,1)
    elif k in _ORGAN_KEYS:angles=(.05,.3,-.12);scale=(1,1,.95)
    elif k in _PASTA_KEYS:
        angles=(.06,.26,.22) if typ in {'pasta_wheel','pasta_star_hole','pasta_ring','pasta_ear'} else (.08,-.28,-.18);scale=(1,1,1)
    elif k in _FOOD_KEYS:angles=(.03,.18,-.12);scale=(1.04,1,.96)
    else:
        angles=(.04,.22,-.08) if typ not in {'calendar_doors','red_envelope','votive_plaque','stocking','paper_wand'} else (.02,.12,.1)
        scale=(1,1,1)
    relief=.07 if k in _BREAD_KEYS else .035 if k in _NUT_KEYS|_FRUIT_KEYS|_ORGAN_KEYS else .018
    return _copy_pose(parts,angles,scale,relief=relief)


# Hand-selected pigments for the actual ceremonial materials and garments.
_RITUAL_PALETTE={
 'raeuchermann':'#487A83','christmas_bauble':'#4B8977','weihnachtspyramide':'#B68A4E','schwibbogen':'#C9A365',
 'advent_calendar':'#5A776D','nativity_manger':'#A4824D','mari_lwyd':'#E6E1CF','parol':'#E4B64A',
 'firecracker_chain':'#C63D2F','parade_dragon':'#57995B','palace_lantern':'#CE4A35','zoumadeng':'#D7B773',
 'cay_neu':'#779A52','chinese_endless_knot':'#C43A3C','hina_dolls':'#4C6E96','kabuto_display':'#AB8C49',
 'koinobori':'#477D9E','tanabata_kazari':'#A28BC6','ema_plaque':'#C09C65','omikuji':'#EEEADA','tsurushi_kazari':'#B55D75',
 'jegi':'#CEB99A','jangseung':'#956D42','sotdae':'#A27C4C','hahoetal':'#996440','cheoyong_mask':'#B43A36',
 'dano_fan':'#DACFA8','vajra':'#B89F55','ghanta':'#AD985D','prayer_wheel':'#B58B48','phurba':'#7B8075',
 'torma':'#B74D43','mandala_offering':'#C1A35B','kapala':'#DDD3B4','khakkhara':'#BDA55E','gohei':'#EEE9D9',
 'nilavilakku':'#C0A34C','deepalakshmi':'#B69643','dhunuchi':'#9D6844','aarti_thali':'#C0A45D','kalash':'#BC9A4E',
 'pichkari':'#477F9D','ravana_effigy':'#7C6294','garba_pot':'#AB7649','lakshmi_paduka':'#C4A44C','shofar':'#B6A17A',
 'etrog_box':'#A5ACA7','lulav_bundle':'#8EA65B','havdalah_candle':'#D8BC65','besamim_tower':'#AFB4AE',
 'seder_plate':'#A9B4B1','megillah_case':'#B7A06E','misbaha':'#8B5E43','mabkhara':'#B99354',
 'seven_point_pinata':'#8D73AD','bauta_mask':'#E4DECA','plague_doctor_mask':'#8D7152','barong_mask':'#B44C39',
 'rangda_mask':'#B74E44','kukeri_mask':'#8F6650','buso_mask':'#8B5B3B','catrina_figure':'#4C667D','gegant':'#4E7D6A',
}
COLORS=MappingProxyType({**COLORS,**_RITUAL_PALETTE})

