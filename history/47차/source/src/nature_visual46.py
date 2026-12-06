"""Semantic visual direction for all natural-history subjects.

No keys, identities or source recipes are changed. Colour choices are authored
by named organism/material; forms add diagnostic anatomy and distinct poses.
"""
import math
import numpy as np
import decade_nature46 as A
import decade_nature_b02_46 as B
import decade_nature_b03_46 as C
from calendar_renderer import box,lathe,_transformed
from decade_nature46 import _Sculpt

REVISION='46.nature.visual.3'
ALL={**A.SUBJECTS,**B.SUBJECTS,**C.SUBJECTS}
RECIPES={**A.RECIPES,**B.RECIPES,**C.RECIPES}
# Explicit semantic families provide a finite material palette, never key hashes.
_COLORS={
 'elephant':'#82A5AB','giraffe':'#E4BC65','rhinoceros':'#9AA1B8','hippopotamus':'#BE91AA',
 'camel':'#BB8A54','dromedary':'#DAAE6D','llama':'#D8C6A3','alpaca':'#E9D5B7',
 'horse':'#BA7651','zebra':'#ECE9D8','donkey':'#9DA4A7','tapir':'#576474',
 'bison':'#7D5645','muskox':'#9F8062','yak':'#5A5F66','water_buffalo':'#778E98',
 'moose':'#A5784F','reindeer':'#BA9979','gazelle':'#DFBA73','ibex':'#AB9B86',
 'bighorn':'#C6AE8A','warthog':'#AA8C87','boar':'#8F7463','anteater':'#A6A498',
 'aardvark':'#DBAE9E','armadillo':'#ADA6AA','pangolin':'#C4A56D','porcupine':'#B8A394',
 'hedgehog':'#D6B88D','cheetah':'#E4BE66','polar_bear':'#E8E7D6','panda':'#EFE6D4',
 'bear':'#94735A','lion':'#D4A464','tiger':'#E0A059','snow_leopard':'#CDD1C4',
 'wolf':'#A6B1B5','fox':'#D28B58','fennec':'#E3C79E','raccoon':'#9BA9A9',
 'badger':'#B3B8AF','skunk':'#586173','meerkat':'#CCAE7D','hyena':'#AC9C7A',
 'gorilla':'#6C8185','orangutan':'#C68B5C','gibbon':'#D7BE91','baboon':'#A98D78',
 'lemur':'#B2BCC3','squirrel':'#C48D62','rabbit':'#DBCABB','kangaroo':'#CC9D79',
 'wallaby':'#B9A38C','koala':'#A3BEC2','sloth':'#B2A491','beaver':'#AD8057',
 'platypus':'#B99A75','otter':'#A28972','red_panda':'#D39061','capybara':'#BC9B79',
 'wombat':'#A7958C','tasmanian_devil':'#64717A','numbat':'#CD9D69','echidna':'#B39C88',
 'quokka':'#C4A582','jerboa':'#E0C39A','springhare':'#C99464','mole':'#8B99A3',
 'star_nosed_mole':'#B798A5','shrew':'#B6ADA4','desman':'#A3ABAA',
 'microbat':'#A28DAD','flying_fox':'#BE966E','colugo':'#B6B59D','flying_squirrel':'#C8B3A6',
 'dormouse':'#C9B6A4','chinchilla':'#B5C4C7','guinea_pig':'#D6B393','agouti':'#BFA16B',
 'paca':'#B79A7F','marmot':'#B09B7C','prairie_dog':'#D1B68D','mountain_beaver':'#AD9682',
 'hamster':'#DFBD87','gerbil':'#D1B293','muskrat':'#A78F7A','nutria':'#BA9271',
 'coati':'#C59873','caracal':'#D6A77D','saiga':'#D6BC97',
 'eagle':'#9A8C72','owl':'#BBA889','falcon':'#82979E','vulture':'#A9A091',
 'albatross':'#E2E6D9','pelican':'#DDE0C7','flamingo':'#E6A5B2','heron':'#A5BDCB',
 'crane':'#E1E3D4','stork':'#D9DCC8','ibis':'#C6A8A3','spoonbill':'#DDD2BF',
 'swan':'#EBE6D4','goose':'#B6B8A5','duck':'#80A38A','mandarin_duck':'#CC9D68',
 'puffin':'#8295A0','penguin':'#586F7C','ostrich':'#9F9D9A','emu':'#A89D84',
 'cassowary':'#739FB4','kiwi_bird':'#A49077','peacock':'#57A7B0','turkey':'#A78173',
 'pheasant':'#C2A06D','rooster':'#CD946D','quail':'#C3AD85','woodpecker':'#90A6A2',
 'toucan':'#71949B','hornbill':'#A9B89F','parrot':'#D5907C','cockatoo':'#E1D99F',
 'hummingbird':'#66B1A0','kingfisher':'#62ADC4','hoopoe':'#D9AF7C','swallow':'#739CB6',
 'magpie':'#7CA7B1','raven':'#6D7E9B','pigeon':'#A1B4C3','robin':'#DAA071',
 'golden_pheasant':'#D5B66B','secretary_bird':'#AFBBC0',
 'shoebill':'#A1B4BC','marabou':'#A2A6A3','frigatebird':'#7B91A3','blue_footed_booby':'#ACBCC0',
 'gannet':'#D9D7B6','cormorant':'#728E91','anhinga':'#9C9A83','great_crested_grebe':'#B89F86',
 'loon':'#8EA3AC','avocet':'#D0D6CC','curlew':'#B8A989','oystercatcher':'#92A6A7',
 'jacana':'#BC9B83','lapwing':'#8FAEAB','ringed_plover':'#D3C3A0','sandpiper':'#B9B9A7',
 'snipe':'#B1A186','rail_bird':'#B5A88F','coot':'#8198A0','moorhen':'#8AA89B',
 'bustard':'#C3B28F','kori_bustard':'#B5A485','lyrebird':'#C1A28D','paradise_bird':'#D2AA73',
 'quetzal':'#63B19C','trogon':'#88B898','bee_eater':'#91C2B2','roller_bird':'#74B5CA',
 'nightjar':'#BBAE95','swift':'#9CA9A8','barn_owl':'#D9C5A7','snowy_owl':'#E6E6D7',
 'shark':'#8CACB6','hammerhead':'#A1B5BE','sawfish':'#BEBD97','manta':'#688899',
 'stingray':'#B8B3A1','swordfish':'#87ABC1','marlin':'#6296B5','tuna':'#87A4B8',
 'salmon':'#B6C2B2','trout':'#B0C4B8','pike':'#95B7A0','catfish':'#B0ADBC',
 'carp':'#C6AB7A','goldfish':'#E7AC6F','angelfish':'#C7D5C8','discus':'#ACBDCA',
 'betta':'#BF90C4','seahorse':'#E2C585','pipefish':'#B2C092','eel':'#A1B3A5',
 'moray':'#A5AB78','pufferfish':'#D8CEA0','porcupinefish':'#C6B397','sunfish':'#A9BFBE',
 'lionfish':'#D7A38F','anglerfish':'#A3AAA0','flyingfish':'#99C6CF','flatfish':'#B9AD8B',
 'triggerfish':'#D5BCA0','parrotfish':'#79B9B0','clownfish':'#E8AB7B',
 'sturgeon':'#9EAFAC','oarfish':'#D2D5C9','coelacanth':'#8FAABD',
 'whale_shark':'#819FAF','basking_shark':'#A6B1A6','thresher_shark':'#98ABB8',
 'goblin_shark':'#D5ADA8','frilled_shark':'#A4A2A8','zebra_shark':'#C9BC8E',
 'guitar_fish':'#BCB69C','electric_ray':'#BEB29E','skate':'#B4A694','chimaera':'#C3C6BD',
 'gar':'#A8BB94','arapaima':'#A9B39D','arowana':'#D2C6A5','bichir':'#A6AC83',
 'lungfish':'#B8B39B','mudskipper':'#BAC1AD','archerfish':'#C3CAB4','hatchetfish':'#C1D5D0',
 'elephantnose_fish':'#A8A6B6','knifefish':'#8EA5AD','stonefish':'#C0AE98',
 'frogfish':'#DEBD90','batfish':'#C5AA97','boxfish':'#D9CA8A','trumpetfish':'#CBBA86',
 'cornetfish':'#A2C1BE','razorfish':'#B9CFCA','snipefish':'#D7B5A3','gurnard':'#D59F88',
 'ribbon_eel':'#86B7CC','garden_eel':'#D5D4B8','paddlefish':'#ABB6B7',
}
# Organism-bound palettes: the names describe anatomy, not arbitrary colour codes.
BUG_PALETTES={
 'stag_beetle':('#8C6D55','#D8B68C','#4C5158'),'rhinoceros_beetle':('#A27E60','#D2A978','#5E5C65'),
 'ladybird':('#DE967F','#F0D5AC','#555A69'),'weevil':('#A6B29A','#D2C7A0','#6A827F'),
 'longhorn_beetle':('#A79C88','#E3C49B','#64777C'),'firefly':('#9DBF9C','#E5DC91','#6B8692'),
 'scarab':('#8EB5A1','#C8D2A2','#698D99'),'jewel_beetle':('#84B9AF','#B9D4AA','#788DAD'),
 'butterfly':('#E4C78B','#E6AF8D','#6D7991'),'moth':('#D7CFB2','#ECE1C4','#AAA98F'),
 'dragonfly':('#7DB4BE','#C0E0D8','#8E9AB5'),'damselfly':('#8AC5C1','#D0DFCA','#6A98AD'),
 'bee':('#D8BC7D','#EEE0B1','#788795'),'bumblebee':('#D7B677','#EDDCA7','#747A89'),
 'wasp':('#DBBE87','#EFE0B0','#7D8192'),'ant':('#B98C7D','#D5B293','#7E8E91'),
 'mantis':('#B0C7A0','#D7D7AF','#8AA9A5'),'grasshopper':('#B4C18E','#DED1A3','#8EA990'),
 'cricket':('#B6A187','#DCC4A1','#899697'),'cicada':('#A7BCA0','#D3DCC8','#8AA2A7'),
 'stick_insect':('#BDAE86','#D6CBA6','#8FA69B'),'leaf_insect':('#A9C69A','#D1D8A9','#83A89C'),
 'earwig':('#B99986','#DBC0A0','#8F969B'),'silverfish':('#B8C8CB','#E1E3D3','#8AABAF'),
 'water_strider':('#A6B7B7','#D5D6BD','#8798AE'),'flea':('#C7A58F','#E2C6A7','#9AA6A6'),
 'centipede':('#CDAC8E','#E4CBA4','#91A4A3'),'millipede':('#A7B3A0','#CCD1AE','#899CA2'),
 'scorpion':('#CBB28E','#E7D1A8','#99A5A4'),'spider':('#B5B19E','#DDD5B4','#8EA2AA'),
 'tarantula':('#BE9D8B','#DFC0A8','#9DA9B0'),'tick':('#C6ABA5','#E0C4B4','#99A6AA'),
 'orchid_mantis':('#E7C8D4','#EFE0C4','#B9C6B2'),'devils_flower_mantis':('#BCD2AE','#E4D4AB','#9BAA9D'),
 'mole_cricket':('#C4A286','#E0BE9C','#9FA69B'),'katydid':('#AACB9C','#D2DCAF','#8BAAA0'),
 'lubber_grasshopper':('#C6BE89','#E6D5A4','#A1A895'),'velvet_ant':('#D7A18B','#E8C4AA','#8E9DA6'),
 'praying_leafhopper':('#A7BD9A','#D6D7AB','#91A5A1'),'lanternfly':('#D5B3A6','#E5D6BF','#9AB0AC'),
 'peanut_bug':('#B7B794','#DFD1AF','#9BAA9B'),'lacewing':('#B1D0AD','#D9E3C3','#9CBAB5'),
 'antlion':('#BCAE91','#DAC8AA','#9AA8A4'),'dobsonfly':('#A4B9B2','#CDD9C6','#8EA8B0'),
 'mayfly':('#BDC9AA','#DFE5CA','#A1B9B1'),'stonefly':('#ACB9A8','#D3DAC2','#92ABA8'),
 'caddisfly':('#C5B7A0','#E1D4B7','#A6B6A5'),'mosquito':('#B8B9AB','#D8DCC5','#98B4B7'),
 'horsefly':('#AABCA7','#D3DCC2','#9AB0B0'),'hoverfly':('#D0C089','#E7DCA9','#9EB5AD'),
 'robber_fly':('#B6AD9A','#DAD0B2','#92AAA9'),'earless_moth':('#C4B4A1','#E1D1B6','#AAB5AB'),
 'atlas_moth':('#D5AE92','#E7C8A7','#A5B4B4'),'luna_moth':('#B9D5AA','#E3E2BC','#9DBDB2'),
 'glasswing':('#BECFD1','#E2DCCA','#B6B5CC'),'morpho':('#83B7D0','#C3D8E2','#A4AEC9'),
}
FUNGUS_PALETTES={
 'fly_agaric':('#DE958C','#F0DFBD','#9DB9A4'),'morel':('#C6AB7A','#E7D5B1','#8F9C8A'),
 'chanterelle':('#E0BC72','#EDD9A1','#AFBC96'),'oyster_mushroom':('#B3C8CF','#E1E0CB','#A6B8AF'),
 'enoki':('#E5D6AC','#F2E8C9','#B4C5AD'),'shiitake':('#BA9479','#E8D3AF','#A6B49C'),
 'king_oyster':('#CCA984','#EAE0BD','#A6B9A2'),'shaggy_inkcap':('#DBDAC5','#EFE4C7','#8FA6AB'),
 'puffball':('#DDDAC2','#EEE7CB','#B2C3AD'),'earthstar':('#C4B58F','#E2D7B7','#A6BCAA'),
 'stinkhorn':('#BCC1A0','#E8DCC0','#9DAF9D'),'lions_mane':('#E8DDBB','#F1E8CA','#BBC9B4'),
 'coral_fungus':('#D7C29C','#EEE0BF','#ACC4B1'),'turkey_tail':('#BDB1AA','#E0CCA9','#99B7AE'),
 'wood_ear':('#B18E87','#D5B79F','#92ABA7'),'reishi':('#C29B79','#E4C9A0','#9EB7AA'),
 'bird_nest_fungus':('#C7B498','#E6D8BD','#A6BBAE'),'cup_fungus':('#D3A798','#E9C7B0','#9DB8AD'),
 'cauliflower_fungus':('#DEDAB5','#EFE8C8','#AFC5B2'),'beefsteak_fungus':('#D49D93','#EAC7AB','#A2B5A5'),
 'dryads_saddle':('#C9B48A','#E7D7B6','#ACBAA5'),'chicken_of_woods':('#E2BD7F','#F0D6A4','#AFC1A7'),
 'artist_conk':('#B8B3A7','#E0D5B9','#A7BEAC'),'birch_polypore':('#D2C5A4','#E9E0C4','#B6C6B0'),
 'jelly_tooth':('#C8DDD7','#E8E4CB','#ABC3BB'),'hedgehog_mushroom':('#D9C19B','#EDE0BE','#B4C9AF'),
 'black_trumpet':('#8F9FAA','#BBC7C5','#9FB3AC'),'split_gill':('#D1C9C2','#E7E0C9','#B4C3AF'),
 'saffron_milkcap':('#DFB28A','#EED0A8','#ACC5AC'),'shaggy_parasol':('#C7AF96','#E9DDC0','#ABC1AF'),
 'amanita_caesarea':('#E0B17D','#F1DDB0','#ADC5AF'),'destroying_angel':('#DCE4DC','#F1E9D0','#BACABC'),
 'inkcap':('#B2BAC0','#E2DECE','#9CB4B4'),'blewit':('#BCA8CC','#E1CFDA','#AABDB6'),
 'cordyceps':('#D4B16F','#EACF9C','#A6BEAD'),'slippery_jack':('#C5AA80','#E9D5AA','#AABDA7'),
 'porcini':('#B89D83','#E3D3AF','#ACBDAA'),'birch_bolete':('#C7B398','#E8DCC1','#AEC3AF'),
 'lattice_stinkhorn':('#DCAD9E','#EACFBC','#A5C0AF'),'octopus_stinkhorn':('#D89D9B','#E6C2BB','#A2BBB2'),
 'candlesnuff':('#AAB9B8','#E2DCC6','#A2BDB0'),'dead_mans_fingers':('#9DABAF','#CAD3C9','#9CB7AE'),
}
REPTILE_PALETTES={
 'crocodile':('#91A98C','#D6C99E','#6D8D80'),'alligator':('#819F9D','#D2CCA7','#688692'),
 'chameleon':('#A8CEA2','#DFCE9B','#77AAA0'),'iguana':('#A7BA88','#DCD0A1','#7DA18D'),
 'gecko':('#D2BD98','#EEE0BD','#A0B3A2'),'komodo':('#A3AC9B','#D8CDAA','#839997'),
 'frilled_lizard':('#CBA58D','#E6C7A0','#9DB19B'),'horned_lizard':('#C4B08E','#DFCCAA','#91AA96'),
 'tortoise':('#A9AE8C','#DCCD9E','#829F8A'),'sea_turtle':('#91B9B4','#DAD9AF','#719FA5'),
 'snapping_turtle':('#A0A694','#D2C8A7','#7F9C92'),'softshell':('#BDCAA6','#E3DDB6','#A0B8A2'),
 'cobra':('#C6B792','#E3D4A9','#A6BAA3'),'python':('#C7B293','#DFD0AA','#8FA68F'),
 'rattlesnake':('#CCB69E','#E5D3B7','#A5B6A6'),'sea_snake':('#A6C3C0','#E2DCBB','#8EABB5'),
 'frog':('#B2CC96','#DFDCA8','#91B29B'),'toad':('#BDB59B','#DED1B2','#A3B59D'),
 'tree_frog':('#B6D5AC','#E6DDB2','#94BCAD'),'axolotl':('#E4BFCC','#EFDCE0','#B3C9C3'),
 'salamander':('#A9BAC0','#E3D49D','#8EA9AA'),'newt':('#B7BA9B','#E1C9A2','#93B0A1'),
}
MARINE_PALETTES={
 'blue_whale':('#8EAAB9','#D1D8CF','#7195A7'),'humpback':('#8699AC','#DCE0D4','#879FB6'),
 'sperm_whale':('#99A8AB','#D4D2C0','#819FA4'),'orca':('#5E7B8E','#E5E4D2','#86AEB5'),
 'dolphin':('#9CBAC9','#E0E2D4','#86B4C0'),'narwhal':('#B4BDC1','#E6DDC6','#9EB3BA'),
 'beluga':('#DAE1D5','#EEE4C9','#B3CCD0'),'walrus':('#BDA393','#E4CFAC','#A5BAB2'),
 'seal':('#ACBFC0','#E0DEBF','#91B6BA'),'sea_lion':('#B99D84','#E4CEAB','#A8BEB1'),
 'manatee':('#A7BBB1','#DDDBC1','#95B5AC'),'dugong':('#B7C9C2','#E5DDC1','#AAC3B7'),
 'octopus':('#D4A6B9','#E8CFBD','#A3C8C0'),'squid':('#D0B2A5','#EEE0C6','#A5C6BE'),
 'cuttlefish':('#D0C3A4','#E8DFC0','#A5C4AE'),'nautilus':('#D7B68C','#F0E0BA','#9EBDB1'),
 'jellyfish':('#C5C5DE','#EEE0DF','#A3D3D0'),'starfish':('#DFAE9A','#EACBB2','#A1C7B6'),
 'brittle_star':('#CBB8B1','#E5D2BB','#A5C8B8'),'sea_urchin':('#B4A8C9','#E3D4DC','#99C2C1'),
 'sand_dollar':('#D1D4B5','#ECE3C2','#AFCCB8'),'sea_cucumber':('#ACBCA1','#D6D4B0','#99B9A7'),
 'crab':('#DEAC98','#EFD6B9','#9CC5BA'),'lobster':('#C99EA6','#E9CEB6','#98BAC1'),
 'shrimp':('#E1BDA9','#F0DDC3','#A8CBBF'),'hermit_crab':('#CDAA91','#E8D0AD','#ABC2AD'),
 'horseshoe_crab':('#B6B39A','#DDD3B0','#9BBDB0'),'scallop':('#DABCC0','#EFDDD3','#A8C8BF'),
 'clam':('#C1C9C4','#E8DFC9','#A8C4BB'),'mussel':('#92ACBE','#D7D8D7','#9BC2BC'),
 'oyster':('#C3C6B1','#E7E0C6','#A6C4B0'),'conch':('#E1C3AB','#F0DFC7','#AEC7B4'),
 'whelk':('#CBB495','#E9D8B8','#9DBCAE'),'abalone':('#9CC5C7','#E1E2CF','#A3B1D0'),
 'sea_anemone':('#D9B6CA','#EDDBD9','#A9CBB8'),'brain_coral':('#C5C498','#E7DAB5','#A3BCAA'),
 'staghorn_coral':('#DFBDA3','#EDE0C4','#AFCCB9'),'sea_fan':('#C8ABC7','#E7D3DB','#A9CABC'),
 'tube_sponge':('#D4C39A','#EDDEB6','#A7C5B5'),'nudibranch':('#B4C4D9','#ECDBCB','#A6CAB9'),
}

def _hex_rgb(value):return tuple((int(value[i:i+2],16)/255)**2.2 for i in (1,3,5))

# Further species inherit deliberately chosen related tissue materials; the full
# colour table is nevertheless explicit by key at publication time.
COLORS={k:_COLORS.get(k,s.color) for k,s in ALL.items()}
for table in (BUG_PALETTES,FUNGUS_PALETTES,REPTILE_PALETTES,MARINE_PALETTES):
    for k,p in table.items():COLORS[k]=p[0]

class Sculpture(_Sculpt):
    def __init__(self,color):super().__init__(color)
    def eye_front(self,x,y,z,r=1.25):
        self.ell((x,y,z),(r,r*1.1,r*.65),(.20,.27,.32));self.ell((x-r*.25,y+r*.35,z+r*.55),(r*.28,r*.28,r*.15),(.98,.95,.83))
    def eye_side(self,x,y,z,r=1.1):
        self.ell((x,y,z),(r,r,r*.6),(.20,.27,.32));self.ell((x+.2,y+.35,z+.6),(r*.3,r*.3,r*.2),(.98,.95,.85))
    def face(self,size=(10,12,8),pos=(0,17,0),muzzle=(6,4,4),tint=None):
        self.ell(pos,size);x,y,z=pos
        self.ell((x,y-5,z+size[2]*.8),muzzle,tint or (.84,.76,.63))
        for sign in (-1,1):self.eye_front(x+sign*size[0]*.43,y+2,z+size[2]*.9,1.3)
        self.ell((x,y-4,z+size[2]+muzzle[2]),(2,1.4,1),(.31,.34,.35))
    def arc(self,points,r=1,tint=None):self.rod(points,r,tint)

CREAM=(.93,.86,.69);DARK=(.27,.31,.35);BROWN=(.45,.33,.27);PINK=(.80,.57,.57)
def _hooves(s,feet,tint=DARK):
    for x,y,z in feet:s.ell((x,y,z),(2.7,1.5,2),tint)

PRIORITY={
 'elephant':'대각선으로 걷는 전신, 큰 귀·말린 코·상아',
 'giraffe':'길게 솟은 목과 얼굴, 기하학적인 갈색 반점',
 'rhinoceros':'정면 얼굴과 앞으로 솟는 두 뿔',
 'hippopotamus':'입을 벌린 정면 얼굴, 분리된 위턱·아래턱과 이',
 'dromedary':'앞발을 뻗어 걷는 단봉 몸통과 긴 다리·넓은 굽발·굽은 목',
 'llama':'목과 긴 귀를 강조한 상반신 초상',
 'alpaca':'둥글게 앉은 몸과 풍성한 머리털',
 'horse':'앞다리를 든 전신과 흐르는 갈기',
 'zebra':'긴 얼굴 정면 초상과 명확한 흑백 줄무늬',
 'donkey':'큰 두 귀와 밝은 주둥이의 삼사분 초상',
 'tapir':'낮은 전신과 흰 허리띠, 짧은 코',
 'camel':'두 봉우리와 굽은 긴 목의 옆모습',
 'bison':'거대한 이마와 턱수염을 강조한 정면 초상',
 'muskox':'둥근 털망토 전신과 맞닿은 뿔 이마',
 'yak':'옆으로 늘어진 긴 털, 흰 이마와 긴 뿔',
 'water_buffalo':'양옆으로 넓게 벌어진 뿔의 정면 초상',
 'moose':'손바닥형 뿔과 늘어진 주둥이의 상반신',
 'reindeer':'높게 가지친 뿔과 흰 목털의 걷는 전신',
 'gazelle':'앞뒤로 뻗은 다리의 도약 자세',
 'ibex':'높은 바위 위 앞발과 뒤로 휜 능선 뿔',
 'bighorn':'동그랗게 말린 두 뿔을 강조한 얼굴',
 'warthog':'벌어진 엄니·볼 사마귀·넓은 주둥이',
 'boar':'땅을 향한 머리와 등 갈기를 보이는 전신',
 'anteater':'긴 관형 주둥이와 커다란 꼬리 부채',
 'aardvark':'웅크린 몸과 긴 귀·가느다란 꼬리',
 'armadillo':'구른 갑옷 몸과 삐져나온 작은 얼굴',
 'pangolin':'굽은 등과 꼬리를 덮는 겹비늘',
 'porcupine':'얼굴 둘레로 길게 퍼지는 가시',
 'hedgehog':'작은 얼굴과 짧은 가시의 낮은 전신',
 'cheetah':'달리는 날씬한 전신과 반점·눈물무늬',
}

def priority_mammal(spec,color):
    k=spec.key;s=Sculpture(color)
    if k in ('rhinoceros','zebra','donkey','bison','water_buffalo','moose','bighorn','warthog','llama'):
        if k=='llama':
            s.ell((0,-3,0),(9,18,6));s.face((7,11,6),(0,19,0),(5,4,4),(.78,.63,.46))
            for sign in (-1,1):s.ell((sign*4,34,0),(2.4,9,2));s.ell((sign*4,34,1.5),(1,6,1),PINK)
            for i in range(6):s.ell((i*2-5,28,1),(2,3,2),CREAM)
            return s
        if k=='bison':
            s.face((15,15,9),(0,16,0),(8,5,5),(.66,.51,.38))
            for i in range(9):s.ell((i*3-12,28+math.sin(i)*2,0),(4,5,4),BROWN)
            s.ell((0,-1,4),(6,10,5),BROWN)
        elif k=='moose':
            s.ell((0,-3,0),(10,16,7));s.face((9,12,8),(0,17,0),(8,7,5),(.64,.48,.34));s.ell((0,-4,6),(3,7,2))
        else:
            size=(13,13,9) if k=='rhinoceros' else ((8,16,7) if k in ('zebra','donkey') else (11,12,8))
            s.face(size,(0,15,0),(8 if k=='warthog' else 6,4,5),CREAM if k in ('donkey','bighorn') else None)
        for sign in (-1,1):
            if k not in ('moose','bighorn'):s.ell((sign*10,27,-1),(4,6 if k!='donkey' else 12,2))
        if k=='rhinoceros':
            s.rod([(0,12,11),(0,22,19),(0,30,20)],3,CREAM);s.rod([(0,23,6),(0,30,10)],2,CREAM)
            s.ell((0,0,0),(17,6,9))
        if k=='zebra':
            for j in range(7):
                y=2+j*4
                for sign in (-1,1):s.rod([(sign*7,y,6),(sign*3,y+2,7.6),(0,y+2,8)],.9,DARK)
            s.ell((0,0,6),(6,4,4),DARK)
        if k=='donkey':
            for i in range(6):s.rod([(i-3,28,0),(i-3,34,1)],.8,DARK)
            s.ell((0,3,7),(6,4,4),CREAM)
        if k in ('bison','water_buffalo'):
            for sign in (-1,1):
                pts=[(sign*9,23,0),(sign*21,20,1),(sign*29,25,3),(sign*30,31,4)] if k=='water_buffalo' else [(sign*11,26,0),(sign*18,28,0),(sign*17,35,1)]
                s.rod(pts,1.8,CREAM)
        if k=='moose':
            for sign in (-1,1):
                s.rod([(sign*5,26,0),(sign*15,35,0),(sign*28,37,0)],1.4,CREAM)
                s.fin([(sign*13,31,0),(sign*32,34,0),(sign*26,47,0),(sign*15,43,0)],1.4,CREAM)
                for j in range(5):s.rod([(sign*(16+j*3),40,0),(sign*(14+j*4),49-j*.6,0)],1,CREAM)
        if k=='bighorn':
            for sign in (-1,1):
                pts=[(sign*(12+8*math.cos(a)),20+10*math.sin(a),-1+math.sin(a)*2) for a in np.linspace(.1,math.tau*.9,38)]
                s.rod(pts,3.4,(.75,.65,.49))
                for j in range(10):s.ell(pts[j*3],(3.6,1,3.3),(.64,.55,.44))
        if k=='warthog':
            for sign in (-1,1):
                s.ell((sign*10,12,6),(3,3,3));s.rod([(sign*6,7,11),(sign*13,10,13),(sign*16,18,12)],1.8,CREAM)
                s.ell((sign*3,9,13),(1.5,1,1),DARK)
            for j in range(6):s.rod([(j-2.5,26,0),(j-2.5,35,-1)],.7,DARK)
        return s
    if k=='hippopotamus':
        s.ell((0,14,0),(18,11,10));s.ell((0,-1,4),(15,5,11));s.ell((0,8,10),(13,10,2),(.45,.29,.38))
        s.ell((0,-1,9),(10,2.5,5),PINK);s.ell((0,18,8),(15,5,7))
        for sign in (-1,1):
            s.eye_front(sign*9,23,7,1.4);s.ell((sign*13,27,-1),(3,3,2))
            s.ell((sign*7,20,14),(2,1.3,1),DARK);s.rod([(sign*9,0,10),(sign*8,9,12)],2,CREAM)
            s.ell((sign*18,-7,0),(8,1,11),(.55,.74,.73))
        return s
    if k=='giraffe':
        s.ell((0,-10,0),(13,7,8));s.rod([(0,-8,0),(0,11,0),(3,31,0)],5)
        s.ell((7,34,0),(10,5,5));s.eye_side(11,36,4.6,1.4)
        for sign in (-1,1):s.ell((2,39,sign*5),(5,2,2));s.rod([(1,38,sign*3),(1,45,sign*3)],1.2,BROWN);s.ell((1,46,sign*3),(2,2,2),BROWN)
        for i in range(19):
            y=-10+i*2.3;x=(-2.5 if i%2 else 2.5);s.add(_transformed(box((3,3.5,1),.6,2),(x,y,4.4)),(.57,.39,.27))
        s.rod([(-4,-8,-2),(-4,27,-2)],.9,BROWN)
        return s
    if k=='alpaca':
        s.ell((0,2,0),(13,14,9));s.ell((0,24,0),(9,10,7))
        for j in range(26):
            a=j*2.399;y=5+(j%4)*6;s.ell((math.cos(a)*(10 if y<15 else 7),y,math.sin(a)*6),(4,4,4),CREAM)
        s.ell((0,21,7),(5,4,3),(.72,.57,.45))
        for sign in (-1,1):s.ell((sign*5,35,0),(2.5,5,2));s.eye_front(sign*4,27,7,1.3);s.ell((sign*7,-9,3),(4,2,4),BROWN)
        return s
    if k in ('armadillo','pangolin','porcupine','hedgehog'):
        if k=='pangolin':
            pts=[(-22,0,0),(-16,13,0),(-4,21,0),(9,17,0),(16,8,0),(18,1,0)]
            s.rod(pts,6);s.ell((19,1,0),(7,4,4));s.eye_side(22,3,3.4,1)
            for j,p in enumerate(pts[:-1]):
                for i in range(7):
                    a=i*math.pi/6;s.fin([(p[0]-3,p[1]+math.sin(a)*5,math.cos(a)*5),(p[0]+3,p[1]+math.sin(a)*7,math.cos(a)*7),(p[0]+7,p[1]+math.sin(a)*5,math.cos(a)*5)],.7,(.66+j*.015,.52+j*.02,.32+j*.02))
        else:
            size=(19,18,11) if k=='armadillo' else ((17,15,11) if k=='porcupine' else (19,10,11))
            s.ell((0,8,0),size);s.ell((8,-1,9),(7,5,5),CREAM);s.eye_front(7,1,13,1.1);s.eye_front(13,0,11,1.1);s.ell((13,-2,14),(2,1.6,1.5),DARK)
            if k=='armadillo':
                for j in range(9):
                    x=-15+j*3.5;rad=math.sqrt(max(0,1-(x/20)**2))
                    s.rod([(x,8+17*rad*math.sin(a),11*rad*math.cos(a)) for a in np.linspace(0,math.pi,28)],1.2,(.58,.60,.64))
            else:
                for i in range(75):
                    a=i*2.399;u=(i+.5)/75;y=math.sqrt(max(0,1-u*u));p=np.array([size[0]*u*math.cos(a),8+size[1]*y,size[2]*u*math.sin(a)])
                    d=np.array([math.cos(a)*u,y,math.sin(a)*u]);length=12 if k=='porcupine' else 3.7
                    s.rod([p,p+d*length],.7 if k=='porcupine' else .5,CREAM if i%3 else BROWN)
            for x in (-7,8):s.ell((x,-6,5),(3,1.5,3),PINK)
        return s
    # Species-specific quadruped constructions below use different poses rather
    # than one shared body decorated with an ear or horn.
    if k=='dromedary':
        s.ell((-5,22,0),(17,8,8));s.ell((-8,31,0),(8,11,6))
        s.rod([(8,24,0),(15,32,0),(15,41,0),(24,47,1)],3.2)
        s.ell((28,46,1),(6,3.8,3.6));s.eye_side(30,48,4.1,1.15)
        s.ell((32,44,1),(4,2,3),(.82,.66,.43))
        for sign in (-1,1):
            z=sign*5
            fore=[(9,18,z),(14,10,z),(22,7,z)] if sign==1 else [(9,18,z),(11,7,z),(14,0,z)]
            hind=[(-16,18,z),(-20,8,z),(-13,1,z)] if sign==1 else [(-16,18,z),(-21,8,z),(-26,0,z)]
            s.rod(fore,1.7);s.rod(hind,1.7)
            for p in (fore[-1],hind[-1]):s.ell((p[0]+1,p[1],p[2]),(4,1.3,3),(.72,.58,.38))
            s.ell((24,50,sign*3),(2.5,2,1.4))
        s.rod([(-21,24,0),(-28,20,0),(-30,14,0)],.8,BROWN)
        s.ell((-30,14,0),(1.8,2.2,1.5),BROWN)
        s.ell((3,20,6),(6,3,2),(.86,.73,.51))
        return s
    if k=='camel':
        sitting=k=='dromedary';y=7 if sitting else 17
        s.ell((-4,y,0),(18,8,8))
        for x in ((-11,3) if k=='camel' else (-3,)):s.ell((x,y+8,0),(7,9,6))
        s.rod([(11,y+2,0),(16,y+15,0),(24,y+21,0)],3.5);s.ell((27,y+20,0),(7,4,4));s.eye_side(29,y+22,3.5)
        for z in (-5,5):
            if sitting:
                s.rod([(-12,y,z),(-19,2,z),(-8,1,z)],2.2);s.rod([(10,y,z),(15,2,z),(22,1,z)],2.2)
            else:
                s.rod([(-13,y,z),(-14,7,z),(-11,0,z)],1.8);s.rod([(10,y,z),(13,7,z),(11,0,z)],1.8)
        s.rod([(-20,y+2,0),(-28,y-3,0)],.9,BROWN);return s
    if k in ('elephant','horse','tapir','reindeer','gazelle','ibex','muskox','yak','boar','anteater','aardvark','cheetah'):
        y=16;body=(17,9,8);head=(22,22,0);legs=[]
        if k=='elephant':body=(18,12,11);head=(16,23,0)
        if k=='horse':body=(12,17,8);head=(15,38,0);y=20
        if k=='gazelle':body=(19,6,5);head=(25,25,0);y=22
        if k=='cheetah':body=(22,6,5);head=(27,19,0);y=19
        if k=='muskox':body=(19,15,11);head=(20,16,0);y=13
        if k in ('anteater','aardvark'):body=(16,7,7);head=(21,11,0);y=12
        if k=='boar':body=(18,11,8);head=(20,9,0);y=14
        s.ell((0,y,0),body,angle=-.35 if k=='horse' else (.12 if k=='boar' else 0))
        neck=[(10,y+2,0),(head[0]-4,head[1]-2,0),head]
        s.rod(neck,4 if k not in ('gazelle','cheetah') else 2.7)
        hsize=(8,7,7) if k=='elephant' else (6,4.5,4)
        s.ell(head,hsize);s.eye_side(head[0]+2,head[1]+1.5,hsize[2]*.93,1.25)
        s.ell((head[0]+5,head[1]-2,0),(5,2.7,3),CREAM if k in ('reindeer','ibex','yak') else None)
        for z in (-1,1):
            if k=='horse':
                pts=[(6,27,z*5),(13,24,z*7),(18,31,z*7)];back=[(-7,13,z*5),(-11,5,z*6),(-7,0,z*6)]
            elif k in ('gazelle','cheetah'):
                pts=[(11,y-2,z*4),(20,10,z*5),(32,9,z*5)];back=[(-12,y-2,z*4),(-24,13,z*5),(-34,4,z*5)]
            else:
                fore_y=8 if k=='ibex' else 0;pts=[(11,y-4,z*6),(12,7+fore_y,z*6),(17,fore_y,z*6)];back=[(-11,y-4,z*6),(-14,5,z*6),(-11,0,z*6)]
            s.rod(pts,2.8 if k=='elephant' else 1.8);s.rod(back,2.8 if k=='elephant' else 1.8);legs.extend((pts[-1],back[-1]))
        _hooves(s,legs)
        if k=='elephant':
            for z in (-7,7):s.ell((10,24,z),(6,10,4))
            s.rod([(22,23,0),(27,15,0),(28,4,0),(35,4,0),(38,11,0)],2.8)
            for z in (-4,4):s.rod([(20,19,z),(27,17,z),(32,20,z)],1.2,CREAM)
        if k=='horse':
            s.rod([(0,28,-2),(6,35,-2),(12,42,-2)],2.7,BROWN);s.rod([(-9,18,0),(-23,19,0),(-26,10,0)],3.5,BROWN)
            s.rod([(head[0]+4,head[1]+2,3),(head[0]+6,head[1]-2,3)],1.4,CREAM)
        if k=='tapir':
            s.ell((-1,y,0),(9,9.3,8.2),CREAM);s.rod([(27,21,0),(32,16,0),(32,12,0)],2.3)
        if k in ('reindeer','ibex','gazelle','yak','muskox'):
            for sign in (-1,1):
                p=(head[0]-2,head[1]+3,sign*3)
                if k=='ibex':
                    pts=[(p[0]-10*math.sin(a),p[1]+17*math.cos(a),p[2]) for a in np.linspace(0,2.2,28)];s.rod([p,*pts],1.7,CREAM)
                    for i in range(0,28,3):s.ell(pts[i],(2,.65,2),(.62,.56,.45))
                    s.add(_transformed(box((15,8,16),1,3),(17,3,0)),(.63,.71,.69))
                elif k=='reindeer':
                    s.rod([p,(p[0]-3,p[1]+13,p[2]*1.7),(p[0]-11,p[1]+24,p[2]*2)],1.1,CREAM)
                    for j in range(4):s.rod([(p[0]-j*2,p[1]+7+j*3,p[2]*1.6),(p[0]+7-j,p[1]+13+j*3,p[2]*2.4)],.7,CREAM)
                elif k=='gazelle':s.rod([p,(p[0]-2,p[1]+9,p[2]),(p[0]-7,p[1]+16,p[2])],1,DARK)
                else:s.rod([p,(p[0]+2,p[1]+7,sign*10),(p[0]-4,p[1]+13,sign*13)],1.5,CREAM)
            if k=='reindeer':s.ell((14,y+4,0),(4,10,6),CREAM)
        if k in ('muskox','yak'):
            for x in range(-16,15,3):
                for z in (-7,7):s.rod([(x,y+3,z),(x-2,1,z*1.25)],1.8,BROWN if k=='muskox' else None)
            if k=='yak':s.ell((head[0],head[1]+2,3),(3,4,2),CREAM)
        if k=='boar':
            s.ell((26,5,0),(7,3,4))
            for i in range(12):s.rod([(-12+i*2.5,y+8,0),(-14+i*2.5,y+14,0)],.7,BROWN)
        if k=='anteater':
            s.ell((29,9,0),(15,1.8,2));s.rod([(-13,14,0),(-25,20,0),(-32,30,0)],5,BROWN)
            for i in range(12):s.rod([(-18,16,0),(-28-i*.7,17+i,(-1 if i%2 else 1)*3)],1.4,BROWN)
            s.rod([(9,18,-5),(3,13,6),(-4,8,6)],2.3,DARK)
        if k=='aardvark':
            for z in (-3,3):s.ell((head[0]-1,head[1]+10,z),(2.3,9,1.8))
            s.ell((30,10,0),(10,2.5,2));s.rod([(-13,14,0),(-29,6,0),(-35,8,0)],1.4,PINK)
        if k=='cheetah':
            for i in range(48):
                x=-17+(i%12)*3;yspot=y+(i//12-1.5)*2.6
                s.ell((x,yspot,4.7),(1,.8,.5),BROWN)
            s.rod([(-18,20,0),(-32,24,0),(-42,19,0)],2)
            for x in (-37,-41):s.ell((x,21,0),(1,2,2),DARK)
            s.rod([(28,21,3.6),(30,17,3)],.6,DARK)
        return s
    raise KeyError(k)

MAMMAL_LAYOUTS={
 'lion':'mane portrait','tiger':'seated striped body','snow_leopard':'perched long tail',
 'wolf':'howling profile','fox':'sleeping curl','fennec':'large ear portrait',
 'bear':'standing heavy body','polar_bear':'long neck walking','panda':'seated black white body',
 'raccoon':'masked face','badger':'striped face','skunk':'arched plume tail','meerkat':'alert upright',
 'hyena':'sloping spotted body','gorilla':'knuckle stance','orangutan':'long arm hanging',
 'gibbon':'overhead swinging','baboon':'muzzle portrait','lemur':'ring tail display',
 'squirrel':'raised bush tail','rabbit':'ear portrait','kangaroo':'bounding body',
 'wallaby':'seated body','koala':'clinging body','sloth':'hanging body',
 'beaver':'flat paddle tail','platypus':'bill portrait','otter':'floating supine',
 'red_panda':'perched striped tail','capybara':'broad muzzle portrait','wombat':'square cheek portrait',
 'tasmanian_devil':'open cheek portrait','numbat':'striped low body','echidna':'radiating spines',
 'quokka':'smiling portrait','jerboa':'springing long feet','springhare':'long ear running',
 'mole':'spread digging hands','star_nosed_mole':'star snout portrait','shrew':'long snout portrait',
 'desman':'narrow swimming body','microbat':'open scalloped wings','flying_fox':'folded hanging wings',
 'colugo':'broad gliding membrane','flying_squirrel':'long tail glide','dormouse':'curled sleeping body',
 'chinchilla':'round ear portrait','guinea_pig':'plump cheek portrait','agouti':'high rump crouch',
 'paca':'spotted flank body','marmot':'heavy standing body','prairie_dog':'sentinel upright',
 'mountain_beaver':'low round body','hamster':'full cheek portrait','gerbil':'long tail leap',
 'muskrat':'lateral swimming tail','nutria':'incisor portrait','coati':'extended snout portrait',
 'caracal':'ear tuft portrait','saiga':'inflated nose portrait',
}
PORTRAITS={
 'lion':(11,11,7,3,3),'fennec':(8,9,5,6,13),'raccoon':(10,10,6,4,4),
 'badger':(10,8,7,3,3),'baboon':(9,12,5,3,3),'rabbit':(8,10,5,3,16),
 'platypus':(10,8,10,2,2),'capybara':(14,10,10,2,3),'wombat':(13,11,9,3,3),
 'tasmanian_devil':(11,10,7,4,5),'quokka':(10,10,6,4,6),
 'mole':(10,8,5,1,1),'star_nosed_mole':(9,8,5,1,1),'shrew':(8,7,4,2,3),
 'chinchilla':(12,11,7,6,8),'guinea_pig':(13,10,9,3,3),'hamster':(13,11,10,3,4),
 'nutria':(12,10,8,3,3),'coati':(9,10,5,3,4),'caracal':(9,10,5,4,8),
 'saiga':(10,13,9,3,4),
}

def portrait_mammal(spec,color):
    k=spec.key;w,h,m,ew,eh=PORTRAITS[k];s=Sculpture(color)
    s.face((w,h,8),(0,14,0),(m,4,4),CREAM)
    for sign in (-1,1):
        s.ell((sign*w*.78,14+h,0),(ew,eh,2.5))
        if ew>2:s.ell((sign*w*.78,14+h,2),(ew*.52,eh*.7,.8),PINK)
    s.ell((0,-1,0),(w*.9,7,6))
    if k=='lion':
        for i in range(26):
            a=i*math.tau/26;s.ell((16*math.cos(a),14+16*math.sin(a),-1),(5,5,4),(.68,.47,.30))
        s.ell((0,9,10),(5,3,4),CREAM)
    if k in ('raccoon','badger'):
        for sign in (-1,1):
            if k=='raccoon':s.ell((sign*4.8,16,7.7),(4.5,3.5,1),DARK)
            else:s.rod([(sign*4,23,7),(sign*5,16,8),(sign*4,8,9)],2,DARK)
            s.eye_front(sign*4.8,16,9,1.4)
    if k in ('capybara','wombat','guinea_pig','hamster','nutria'):
        for sign in (-1,1):s.ell((sign*m*.55,8,9),(m*.65,5,4),CREAM)
        s.ell((0,11,12),(2.5,1.4,1),DARK)
        if k in ('hamster','nutria'):
            for sign in (-1,1):s.ell((sign*1.3,5,12),(1,2,1),(.85,.65,.38) if k=='nutria' else CREAM)
        if k=='wombat':s.add(_transformed(box((14,8,8),2,4),(0,8,10)),CREAM)
    if k=='platypus':
        s.ell((0,7,12),(13,2.5,10),(.62,.55,.41));s.ell((-4,9,18),(1,.6,1),DARK);s.ell((4,9,18),(1,.6,1),DARK)
    if k in ('star_nosed_mole','coati','shrew','saiga'):
        if k=='star_nosed_mole':
            for i in range(22):
                a=i*math.tau/22;s.rod([(0,8,13),(5*math.cos(a),8+4*math.sin(a),15)],.55,PINK)
        elif k=='saiga':s.ell((0,7,12),(7,6,7));s.ell((0,3,15),(5,3,3))
        else:s.ell((0,7,13),(3,3,10));s.ell((0,7,22),(1.6,1.3,1),DARK)
    if k=='caracal':
        for sign in (-1,1):s.rod([(sign*7,30,0),(sign*9,39,0)],.8,DARK)
    if k=='mole':
        for sign in (-1,1):
            s.ell((sign*15,3,8),(6,3,5),PINK)
            for j in range(5):s.rod([(sign*(11+j*2),3,11),(sign*(12+j*2),0,16)],.65,CREAM)
    if k in ('fennec','rabbit','chinchilla'):
        for sign in (-1,1):s.rod([(sign*5,10,12),(sign*14,10,15)],.25,CREAM)
    if k=='quokka':s.rod([(-4,7,12),(0,5,13),(4,7,12)],.45,BROWN)
    return s

def arboreal_mammal(spec,color):
    k=spec.key;s=Sculpture(color)
    if k in ('gorilla','bear','panda','meerkat','prairie_dog','marmot','tiger'):
        heavy=k in ('gorilla','bear','panda','marmot','tiger');w=11 if heavy else 6
        s.ell((0,8,0),(w,16,8 if heavy else 5));s.face((8 if heavy else 5,8,6),(0,28,0),(5,3,4),CREAM)
        for sign in (-1,1):
            s.ell((sign*7,-5,4),(5,3,6),DARK)
            s.rod([(sign*w,17,0),(sign*(w+7),5,1),(sign*(w+7),-6,5)],3 if heavy else 1.3)
            s.ell((sign*6,35,0),(3,3,2))
        if k=='gorilla':s.ell((0,15,7),(9,9,2),(.55,.61,.61))
        if k=='panda':
            for sign in (-1,1):
                s.ell((sign*5,29,5),(3.5,3,1),DARK);s.eye_front(sign*5,29,7,1.2);s.ell((sign*6,35,0),(3,3,2),DARK)
                s.rod([(sign*10,17,0),(sign*15,5,3)],3,DARK)
        if k=='tiger':
            for sign in (-1,1):
                for j in range(6):s.rod([(sign*10,-1+j*4,6),(sign*4,1+j*4,8)],.9,BROWN)
                for j in range(3):s.rod([(sign*7,25+j*3,5),(sign*3,26+j*3,7)],.6,BROWN)
        if k in ('meerkat','prairie_dog'):s.rod([(-3,-3,0),(-13,-8,0),(-21,-6,0)],1.3)
        return s
    if k in ('orangutan','gibbon','sloth','koala'):
        s.ell((0,2,0),(8,12,6));s.face((7,8,6),(0,18,0),(4,3,3),(.72,.58,.44))
        if k=='koala':
            s.rod([(-11,-22,-2),(-11,30,-2)],3,(.57,.48,.36))
            for sign in (-1,1):s.ell((sign*8,23,0),(6,5,3));s.rod([(sign*7,8,0),(-12,4+sign*6,3)],2.5)
            s.ell((0,16,7),(2.5,4,2),DARK)
        else:
            s.rod([(-25,29,-2),(0,32,-2),(25,29,-2)],1.7,(.62,.52,.37))
            for sign in (-1,1):
                s.rod([(sign*7,10,0),(sign*18,19,0),(sign*21,30,0)],2.5 if k=='orangutan' else 1.8)
                s.rod([(sign*5,-7,0),(sign*11,-16,4),(sign*5,-20,6)],2)
                if k=='sloth':
                    for j in range(3):s.rod([(sign*21,30,0),(sign*(21+j),33,2)],.5,CREAM)
            if k=='orangutan':
                for j in range(15):s.rod([((j%5-2)*3,8+j//5*4,5),((j%5-2)*3,2+j//5*4,5)],.65,(.77,.51,.32))
        return s
    if k in ('fox','dormouse'):
        s.ell((0,0,0),(20,10,13));s.rod([(-12,4,0),(-20,9,0),(-8,12,11),(10,6,13)],4 if k=='fox' else 2.5)
        s.ell((9,3,10),(8,5,5),CREAM);s.ell((15,3,12),(3,2,3));s.ell((19,3,13),(1.3,1,1),DARK)
        for sign in (-1,1):s.ell((6+sign*4,10,9),(2,5,2));s.rod([(6+sign*3,5,14),(9+sign*3,4,14)],.35,DARK)
        if k=='fox':s.ell((10,6,13),(5,3,3),CREAM)
        return s
    return None

def _copy(parts):return [((v.copy(),ix.copy()),tuple(t),m,r) for (v,ix),t,m,r in parts]
def _transform(parts,angle=0,scale=(1,1,1),offset=(0,0,0),axis='z'):
    c=math.cos(angle);s=math.sin(angle)
    mat=np.array([[c,-s,0],[s,c,0],[0,0,1]]) if axis=='z' else np.array([[c,0,s],[0,1,0],[-s,0,c]])
    scale=np.asarray(scale,float);offset=np.asarray(offset,float)
    result=[]
    for (v,ix),t,m,r in parts:
        v=v.copy();v[:,:3]=(v[:,:3]*scale)@mat.T+offset
        normals=(v[:,3:]/scale)@mat.T;normals/=np.linalg.norm(normals,axis=1)[:,None];v[:,3:]=normals
        result.append(((v,ix.copy()),t,m,r))
    return result

def _bounds(parts):
    xyz=np.concatenate([p[0][0][:,:3] for p in parts]);return xyz.min(0),xyz.max(0)
def _normalized(parts):
    lo,hi=_bounds(parts);center=(lo+hi)*.5;factor=62/max(hi-lo)
    return _transform(parts,scale=(factor,)*3,offset=-center*factor)

def _eyes_with_glints(parts):
    result=[];extra=Sculpture((.8,.8,.7))
    for (v,ix),t,m,r in parts:
        result.append(((v,ix),t,m,r))
        if max(t)<.30:
            lo=v[:,:3].min(0);hi=v[:,:3].max(0);size=hi-lo
            if .25<max(size)<4 and min(size)>.15:
                p=(lo+hi)*.5;extra.ell(p+np.array([.15,size[1]*.18,size[2]*.42]),(.27,.27,.2),(.97,.94,.84))
    return result+extra.parts

def _anatomical_recolour(parts,color,palette,mode):
    primary,light,accent=map(_hex_rgb,palette);lo,hi=_bounds(parts);mid=(lo+hi)*.5
    result=[]
    for (v,ix),t,m,r in parts:
        pmin=v[:,:3].min(0);pmax=v[:,:3].max(0);span=pmax-pmin;p=(pmin+pmax)*.5
        # Keep authored eyes, ivory, gill patterns and species markings intact.
        if np.allclose(t,color,atol=.015):
            if mode=='bird':
                tint=light if abs(p[2])>(hi[2]-lo[2])*.18 else (accent if p[1]>mid[1]+(hi[1]-lo[1])*.2 else primary)
            elif mode=='bug':
                tint=light if span[1]>span[2]*1.4 and abs(p[2])>(hi[2]-lo[2])*.15 else (accent if max(span)<8 else primary)
            elif mode=='fungus':
                tint=primary if span[0]>span[1]*1.7 else (light if p[1]<mid[1] else accent)
            elif mode=='mineral':
                tint=light if p[1]>mid[1]+(hi[1]-lo[1])*.12 else (accent if span[1]<span[0]*.45 else primary)
            elif mode=='marine':
                tint=light if p[1]<mid[1] or max(span)<5 else (accent if abs(p[2])>(hi[2]-lo[2])*.22 else primary)
            else:tint=light if p[1]<mid[1]-(hi[1]-lo[1])*.18 else (accent if max(span)<6 else primary)
            result.append(((v.copy(),ix.copy()),tint,m,r))
        else:result.append(((v.copy(),ix.copy()),tuple(t),m,r))
    return result

_MORE_PRIMARY='''
bearded_dragon D8B58D
basilisk A8C99C
sailfin_lizard 8ABBB0
thorny_devil D9B097
gila_monster C89F9A
skink B9C3A2
glass_lizard C4CDB7
slowworm BCB2A1
tuatara A0B7A7
draco B8C7A0
matamata B1AB92
leatherback 8DAAB8
mata_river_terrapin B9D0BA
spiny_softshell C6CBA7
gaboon_viper CBAE9E
horned_viper D7BF9D
vine_snake B4D2AB
hognose CDB6A3
caecilian B1ABC0
surinam_toad C3B29D
basket_star BFA2BE
feather_star D5AF97
sea_pen DCB8BB
sea_pansy B7C3D9
sea_pork DCC7A6
sea_squirt D2A693
salp B7D5CF
pyrosome BDCCE0
comb_jelly C9C0E1
venus_girdle E3C6CF
portuguese_manowar B6BBE0
sea_angel CEDDD5
sea_butterfly D7C7DF
blue_dragon 92BFD7
spanish_dancer DFA6A4
sea_hare B0C6A3
chiton 9FB9AF
limpet D1BAA4
razor_clam CDBD9D
shipworm D2C3B8
goose_barnacle C3CBBF
acorn_barnacle BBC8C0
mantis_shrimp B6C7A0
isopod AABCCA
quartz C6DDE0
pyrite D9C47D
fluorite BCB1D7
calcite E0D2AF
gypsum D8DFDC
aragonite D7C7AB
halite E0BDB8
bismuth AEC6CF
stibnite A1B6CA
kyanite 96BBD2
tourmaline A6C1B2
beryl B1D5C6
garnet CE9A9D
magnetite 93A4AB
malachite 91BCA3
hematite ACB5BF
sulfur E5D18D
copper C99E82
azurite 8DAED2
cuprite CB9B93
chrysocolla 8FC7BF
goethite B8A179
lepidocrocite C4A88E
rutile CB9E85
anatase ADBBCF
brookite BFA992
cassiterite C4AE8D
sphalerite CBB480
galena A8BCC6
chalcopyrite D6C197
bornite BBA7BE
molybdenite AABBC5
wulfenite E3BE8C
vanadinite D9A793
apatite B2CABB
scheelite DDC49C
celestine B7D4DE
barite C7C9DD
strontianite C9D9B5
smithsonite B1D0C1
rhodochrosite DBB4C2
dioptase 98C3AC
tyrannosaurus A8BC97
allosaurus 9FB8C9
spinosaurus B4B4CC
baryonyx A1C1B7
carnotaurus CEAD9D
dilophosaurus B9C895
ceratosaurus C0AE9E
cryolophosaurus ACBECB
velociraptor C8B78E
deinonychus B6AB99
microraptor 94ADC2
archaeopteryx C8BA9F
oviraptor A9C2BD
gigantoraptor C9B8CD
therizinosaurus A8C5AB
deinocheirus B8BCA5
gallimimus D5BD94
compsognathus B8CEB0
triceratops B4BEA0
styracosaurus C8A9A7
pachyrhinosaurus B6B8CD
protoceratops D2BA98
psittacosaurus BEC99E
stegosaurus A1BBB3
kentrosaurus B8B6CC
ankylosaurus B4BDA6
edmontonia C3B79B
pachycephalosaurus B3CAD0
parasaurolophus D2B797
corythosaurus B3C9B1
lambeosaurus C8B2BD
tsintaosaurus B4C7B9
edmontosaurus B6B6A6
iguanodon A9C6A2
ouranosaurus C8B791
diplodocus 9FBEC6
brachiosaurus B4C4AD
apatosaurus B1B1C9
amargasaurus C2B49A
mamenchisaurus A8C4BB
argentinosaurus BCC6C2
pteranodon C7B8A9
quetzalcoatlus B2C8C5
rhamphorhynchus C1B1C8
dimorphodon CCB49B
plesiosaurus A4BBCD
elasmosaurus B2C9C2
mosasaurus 9AAFB8
ichthyosaurus B4C7D1
dunkleosteus B8B4AC
dimetrodon B9BB9B
lystrosaurus CCBBA5
smilodon D3B689
mammoth BDA28E
woolly_rhino B1ACA4
megatherium C4B59A
glyptodon B6B6AA
megaceros CDB28C
dodo BDC5C2
moa BFB399
'''
for row in _MORE_PRIMARY.strip().splitlines():
    key,h=row.split();COLORS[key]='#'+h

NATURE_STRUCTURE_PALETTES={
 'landforms':('#D2B894','#E7D7B0','#A5C7BD'),
 'volcanic':('#A9B6BF','#D8C6B1','#D8A394'),
 'astronomy':('#A4C9D4','#ECD8AB','#C7ACD4'),
 'microscopy':('#BCD6B6','#EAD8BF','#C4B5D8'),
}
_NEW_STRUCTURE_COLORS='''
land_mesa D6AF94
land_butte CBB79B
land_inselberg B6C5BD
land_tor C6BBB0
land_hoodoo D1ACA0
land_natural_arch DBC099
land_balanced_rock B7B5BC
land_canyon D3AA8C
land_badlands C6AE9A
land_karst_tower B3C4B5
land_sinkhole B9CDBD
land_cuesta D3BCA0
land_alluvial_fan D9C29C
land_river_delta B6C7A5
land_meander B8D1B9
land_oxbow B4C9C0
land_braided_river C5D0B4
land_waterfall B1C5C7
land_rapids B9CCC5
land_point_bar D2C7A6
land_drumlin C1C9AD
land_esker CDBDAA
land_moraine B4C1C7
land_cirque AEBFCC
land_arete BBC8D4
land_hanging_valley B1C6C3
land_fjord A8C4CF
land_tombolo D8CAA9
land_spit D5BEA2
land_lagoon B8D1BD
land_barrier_island C8D0AD
geo_shield_volcano A7B5B8
geo_stratovolcano B8ADB8
geo_cinder_cone C7A69B
geo_maar B4C8B9
geo_tuff_ring CCBEA7
geo_caldera ADBAB7
geo_lava_dome B6B0B8
geo_spatter_cone C5A398
geo_fissure_eruption BAA6A3
geo_lava_fountain CBA89C
geo_lava_lake B9A8AF
geo_lava_tube A3B5BD
geo_lava_skylight B7B7B0
geo_pahoehoe ACB8B2
geo_aa_lava B8ADAA
geo_pillow_lava A5BFBC
geo_columnar_joint AABAC6
geo_volcanic_neck B6ACC1
geo_dike ACB8BD
geo_sill BDB8AF
geo_laccolith C0B2BF
geo_batholith B5B8AE
geo_volcanic_bomb C3B0A1
geo_lapilli_bed D1B99E
geo_ignimbrite D1AFA6
geo_volcanic_breccia C0B6A5
geo_fumarole B6C5C0
geo_geyser B1CCD0
geo_hot_spring C3D1B7
geo_mud_pot CABAA5
geo_hydrothermal_terrace DED0AB
astro_spiral_galaxy A3C4DB
astro_barred_galaxy B8B6D7
astro_elliptical_galaxy E1CCA5
astro_lenticular_galaxy C0C9D5
astro_irregular_galaxy C9B4D2
astro_ring_galaxy A9CDD0
astro_interacting_galaxies C5B8D9
astro_globular_cluster E4D3AB
astro_open_cluster B6D0DE
astro_binary_star D8C6AD
astro_contact_binary E2B9A2
astro_protoplanetary_disk CDBAA8
astro_black_hole_disk CBB3C3
astro_crab_nebula CAA8BA
astro_butterfly_nebula B4CDD0
astro_ring_nebula B8C7DA
astro_horsehead_nebula A5B1BB
astro_creation_pillars B8BA9D
astro_orion_nebula C7B8D7
astro_comet B1D2D3
astro_asteroid BEB7AA
astro_saturn DCCAA5
astro_lunar_crater BDC8D0
astro_solar_prominence E4BEA0
astro_sunspot DFCCA8
astro_solar_corona EADBB7
astro_cosmic_web B5C1DB
astro_einstein_ring B5D4D4
astro_einstein_cross DCC4D6
astro_stellar_bow_shock BFD3B7
astro_supernova_1987a D8BBC4
micro_amoeba BED7B4
micro_paramecium B5D1CD
micro_stentor B7CADD
micro_vorticella D2C0DC
micro_didinium D3D7AD
micro_euplotes C7D6C0
micro_lacrymaria E1C9B3
micro_suctorian BCC9DB
micro_actinophrys DBD2AE
micro_radiolarian B1CEDA
micro_foraminifer DDCFB6
micro_choanoflagellate C3D4B7
micro_giardia BBD3C9
micro_trichomonas D8C3D1
micro_trypanosoma CCBAD6
micro_leishmania D8CAA9
micro_bacteriophage A9C6D6
micro_tobacco_mosaic C7D2A3
micro_adenovirus C8B1D5
micro_coronavirus D8B6C8
micro_ebola CCB6A6
micro_rabies B9C5D8
micro_poxvirus D4C4B6
micro_spirillum B9D2BC
micro_micrococcus DED2AD
micro_streptococcus C6BDDB
micro_staphylococcus DCC4B2
micro_bacillus B4D0D0
micro_vibrio C1D4B4
micro_caulobacter D3C3DA
micro_myxococcus DCC7A9
'''
for row in _NEW_STRUCTURE_COLORS.strip().splitlines():
    key,h=row.split();COLORS[key]='#'+h

BIRD_PORTRAITS={'owl','barn_owl','snowy_owl','toucan','hornbill','rooster','cockatoo','puffin','penguin','kiwi_bird','shoebill','ostrich','cassowary'}
def bird_portrait(spec,color):
    k=spec.key;s=Sculpture(color);pale=(.94,.89,.72)
    head_y=19;headsize=(10,11,8)
    if k=='ostrich':
        s.rod([(0,-25,0),(0,3,0),(1,23,0)],3);headsize=(6,6,5);head_y=28
    else:s.ell((0,-2,0),(12,15,8))
    if k=='kiwi_bird':headsize=(6,6,5);head_y=6;s.ell((-4,-4,0),(18,15,12))
    if k=='penguin':headsize=(8,9,7);s.ell((0,0,6),(8,13,3),pale)
    s.ell((0,head_y,0),headsize)
    for sign in (-1,1):
        if k not in ('kiwi_bird','ostrich'):s.ell((sign*12,-1,-1),(4,11,3),pale if k=='cockatoo' else (.54,.64,.66),angle=sign*.25)
        s.eye_front(sign*headsize[0]*.43,head_y+1,headsize[2]*.9,1.6 if k in ('owl','barn_owl','snowy_owl') else 1.3)
    if k in ('owl','barn_owl','snowy_owl'):
        for sign in (-1,1):
            s.ell((sign*4.8,head_y,7),(5,6,2),pale);s.eye_front(sign*4.8,head_y+1,9,1.8)
            if k=='owl':s.cone((sign*7,head_y+7,0),2,8)
        s.cone((0,head_y-2,10),1.6,4,(.65,.52,.34),angle=math.pi)
        if k=='barn_owl':s.fin([(-9,head_y+3,7),(0,head_y-10,8),(9,head_y+3,7)],.6,pale)
    elif k in ('toucan','hornbill','shoebill'):
        length=23 if k=='toucan' else (18 if k=='hornbill' else 14)
        s.ell((length*.45,head_y-2,5),(length*.7,5 if k!='shoebill' else 7,4),(.86,.72,.42))
        s.ell((length,head_y-3,5),(2.5,3.5,4),(.46,.50,.49))
        if k=='hornbill':s.ell((7,head_y+6,2),(9,5,3),(.77,.63,.40))
    elif k in ('rooster','cockatoo','cassowary'):
        s.ell((0,head_y-4,10),(3,2,4),(.81,.67,.40))
        for i in range(6):
            if k=='rooster':s.ell((i*2-5,head_y+11,0),(2,4+i%2,2),(.83,.48,.45))
            elif k=='cockatoo':s.rod([(i-3,head_y+6,0),(i*2-7,head_y+19-i*.5,0)],1.4,(.88,.77,.44))
        if k=='cassowary':s.cone((0,head_y+8,-1),4,12,(.63,.63,.48))
    elif k=='kiwi_bird':s.rod([(5,head_y,5),(16,head_y-2,8),(30,head_y-5,7)],.8,(.77,.66,.48))
    else:s.ell((0,head_y-4,9),(3,2.4,4),(.86,.65,.41))
    if k=='puffin':
        for sign in (-1,1):s.ell((sign*5,head_y,6),(4,6,2),pale);s.eye_front(sign*5,head_y+1,8,1.3)
        s.ell((0,head_y-2,10),(5,4,2),(.84,.59,.43))
    return s

def _bird_marks(spec,color,parts):
    k=spec.key;s=Sculpture(color);lo,hi=_bounds(parts)
    # Painted feather tracts are shallow physical overlays, never backdrop tiles.
    if k in ('duck','mandarin_duck','peacock','parrot','kingfisher','robin','quetzal','bee_eater','roller_bird','golden_pheasant'):
        head_candidates=[((v[:,:3].max(0)+v[:,:3].min(0))*.5,v[:,:3].max(0)-v[:,:3].min(0)) for (v,ix),t,m,r in parts if max(v[:,:3].max(0)-v[:,:3].min(0))<13 and min(t)>.25]
        if head_candidates:
            p,sz=max(head_candidates,key=lambda q:q[0][1]);s.ell(p,(max(2,sz[0]*.45),max(2,sz[1]*.45),max(1.4,sz[2]*.48)),(.39,.64,.61) if k in ('duck','peacock','quetzal') else (.83,.62,.43))
    if k in ('eagle','falcon','vulture','albatross','crane','stork','swan','goose','woodpecker','magpie','gannet','cormorant','anhinga'):
        for (v,ix),t,m,r in parts:
            p=(v[:,:3].max(0)+v[:,:3].min(0))*.5;span=v[:,:3].max(0)-v[:,:3].min(0)
            if abs(p[2])>(hi[2]-lo[2])*.22 and span[0]>4:
                s.rod([(p[0]-span[0]*.25,p[1],p[2]),(p[0]+span[0]*.25,p[1]+1,p[2])],.6,(.42,.52,.58))
    if k in ('flamingo','heron','crane','stork','ibis','spoonbill','secretary_bird','avocet','curlew','jacana'):
        return _transform(parts+s.parts,angle=.10 if k in ('flamingo','avocet') else -.08)
    if k in ('hummingbird','swallow','swift','frigatebird','bee_eater'):
        return _transform(parts+s.parts,angle=.22,scale=(1.08,.87,1.07))
    return parts+s.parts

def _fish_marks(spec,color,parts):
    k=spec.key;s=Sculpture(color);lo,hi=_bounds(parts);size=hi-lo
    # The first body mesh establishes genuine anatomical placement of markings.
    v=parts[0][0][0];a=v[:,:3].min(0);b=v[:,:3].max(0);c=(a+b)*.5;rad=(b-a)*.5
    spot_species={'trout','pufferfish','porcupinefish','whale_shark','zebra_shark','grouper','garden_eel','moray'}
    stripe_species={'angelfish','discus','clownfish','triggerfish','archerfish','boxfish','lionfish'}
    if k in spot_species and rad[0]>4:
        for i in range(28):
            x=c[0]+rad[0]*(-.7+(i%7)*.23);y=c[1]+rad[1]*(i//7-1.5)*.35
            z=c[2]+rad[2]*math.sqrt(max(.05,1-((x-c[0])/rad[0])**2-((y-c[1])/rad[1])**2))
            s.ell((x,y,z),(.6,.6,.4),CREAM if k in ('whale_shark','moray') else (.45,.55,.51))
    if k in stripe_species and rad[0]>4:
        n=3 if k=='clownfish' else 6
        for i in range(n):
            x=c[0]+rad[0]*(-.65+i*1.3/max(n-1,1));z=c[2]+rad[2]*math.sqrt(max(.05,1-((x-c[0])/rad[0])**2))
            s.rod([(x,c[1]-rad[1]*.6,z*.8),(x,c[1]+rad[1]*.7,z*.8)],.9,CREAM if k=='clownfish' else (.48,.58,.59))
    if k in ('tuna','salmon','swordfish','marlin','flyingfish','sailfish','arowana','arapaima','gar','pike'):
        s.rod([(c[0]-rad[0]*.65,c[1],c[2]+rad[2]*.85),(c[0]+rad[0]*.7,c[1],c[2]+rad[2]*.85)],.65,(.87,.88,.72))
    if k in ('anglerfish','frogfish','catfish','pufferfish','sunfish'):
        x=c[0]+rad[0]*.73;s.ell((x,c[1]-rad[1]*.1,c[2]+rad[2]*.8),(rad[0]*.15,rad[1]*.35,1),(.35,.43,.46))
        s.ell((x,c[1]-rad[1]*.18,c[2]+rad[2]*.8+.7),(rad[0]*.1,rad[1]*.1,.6),(.85,.65,.60))
    if k in ('seahorse','razorfish','snipefish'):return _transform(parts+s.parts,angle=-.12)
    if k in ('manta','stingray','guitar_fish','electric_ray','skate'):return _transform(parts+s.parts,angle=.18,scale=(.9,1.1,1.04))
    if k in ('betta','goldfish','discus'):return _transform(parts+s.parts,angle=.13)
    return parts+s.parts

BUTTERFLIES={'butterfly','moth','earless_moth','atlas_moth','luna_moth','glasswing','morpho'}
def butterfly_geometry(spec,color):
    k=spec.key;s=Sculpture(color);p=BUG_PALETTES[k];primary,light,accent=map(_hex_rgb,p)
    width={'butterfly':25,'moth':21,'earless_moth':23,'atlas_moth':31,'luna_moth':24,'glasswing':23,'morpho':29}[k]
    s.ell((0,0,0),(2.4,14,2.4),accent);s.ell((0,12,0),(3.2,3,2.8),primary)
    for sign in (-1,1):
        s.eye_front(sign*1.7,13,2.2,.8);s.rod([(sign*1.5,14,0),(sign*5,21,0),(sign*9,22,0)],.4,accent)
        wing=[(sign*2,7,0),(sign*(width*.5),24,0),(sign*width,25 if k!='earless_moth' else 14,0),(sign*(width*.85),3,0),(sign*5,-4,0)]
        s.fin(wing,1.2,primary)
        hind=[(sign*2,-3,0),(sign*(width*.75),5,0),(sign*(width*.87),-14,0),(sign*(width*.45),-21,0),(sign*2,-10,0)]
        s.fin(hind,1,light)
        for outer in wing[1:4]:s.rod([(sign*2,6,1.4),(outer[0]*.95,outer[1]*.95,1.4)],.45,accent)
        for outer in hind[1:4]:s.rod([(sign*2,-4,1.2),(outer[0]*.95,outer[1]*.95,1.2)],.4,accent)
        if k in ('atlas_moth','moth','luna_moth'):
            s.ell((sign*width*.54,10,1.7),(4,5,.8),accent);s.ell((sign*width*.54,10,2.4),(2.2,3,.5),light)
        if k in ('butterfly','morpho'):
            for j in range(6):s.ell((sign*(width*.72+j%2*2),18-j*4,1.8),(1.2,1.6,.6),light if k=='butterfly' else accent)
        if k in ('luna_moth','butterfly'):
            s.rod([(sign*width*.55,-15,0),(sign*width*.47,-27,0),(sign*width*.3,-35,0)],1.5 if k=='luna_moth' else .9,primary)
        if k=='glasswing':
            # Translucent areas are pale physical membranes bordered by veins.
            s.fin([(sign*4,8,1.3),(sign*19,20,1.3),(sign*18,6,1.3)],.3,(.81,.89,.85))
        if k=='earless_moth':s.ell((0,0,0),(4.5,13,3),primary)
    return s

def bug_details(spec,color,parts):
    k=spec.key;s=Sculpture(color)
    if k in ('dragonfly','damselfly'):
        parts=_transform(parts,angle=math.pi/2,scale=(1,.9,1))
    if k in ('bee','bumblebee','wasp','hoverfly'):
        lo,hi=_bounds(parts);body=parts[0][0][0];a=body[:,:3].min(0);b=body[:,:3].max(0);p=(a+b)*.5;rad=(b-a)*.5
        s.ell((p[0],p[1],p[2]+1),(rad[0]*1.05,rad[1]*1.3,rad[2]*1.05),_hex_rgb(BUG_PALETTES[k][0]))
        if k in ('bee','bumblebee'):
            for z in (-1,1):s.ell((0,-8,z*7),(2.3,2.5,2),(.88,.72,.39))
            for j in range(22):
                a=j*2.399;s.rod([(p[0]+rad[0]*math.cos(a),p[1]+rad[1]*math.sin(a),rad[2]*.6),(p[0]+rad[0]*math.cos(a)*1.13,p[1]+rad[1]*math.sin(a)*1.2,rad[2]*.75)],.3,CREAM)
    if k in ('ladybird','scarab','jewel_beetle','weevil','longhorn_beetle','stag_beetle','rhinoceros_beetle'):
        # Elytra highlights follow their actual two-shell longitudinal division.
        body_parts=[p for p in parts if np.ptp(p[0][0][:,0])>8 and np.ptp(p[0][0][:,1])>5]
        if body_parts:
            v=max(body_parts,key=lambda p:len(p[0][0]))[0][0];lo=v[:,:3].min(0);hi=v[:,:3].max(0);center=(lo+hi)*.5
            s.rod([(center[0]-(hi[0]-lo[0])*.3,hi[1],center[2]),(center[0]+(hi[0]-lo[0])*.3,hi[1],center[2])],.45,CREAM)
    return parts+s.parts

BUG_REBUILD={'ant','mantis','grasshopper','cricket','cicada','stick_insect','leaf_insect','earwig','silverfish','water_strider','flea','centipede','millipede','scorpion','spider','tarantula','tick','firefly','orchid_mantis','devils_flower_mantis','mole_cricket','katydid','lubber_grasshopper','velvet_ant','praying_leafhopper','lanternfly','peanut_bug','lacewing','antlion','dobsonfly','mayfly','stonefly','caddisfly','mosquito','horsefly','robber_fly'}
def arthropod_geometry(spec,color):
    k=spec.key;s=Sculpture(color);p=BUG_PALETTES[k];primary,light,accent=map(_hex_rgb,p)
    if k in ('centipede','millipede'):
        n=24 if k=='millipede' else 16
        for j in range(n):
            if k=='millipede':
                a=j*.25;rr=9+j*.6;x=rr*math.cos(a);y=rr*math.sin(a)*.8
            else:x=math.sin(j*.25)*9;y=j*3-24
            s.ell((x,y,0),(3.5,3,3),primary if k=='centipede' else accent)
            for sign in (-1,1):
                s.rod([(x+sign*2,y,0),(x+sign*(6 if k=='centipede' else 4),y-2,2),(x+sign*(9 if k=='centipede' else 5),y-4,1)],.55,light)
        for sign in (-1,1):s.rod([(x+sign*2,y+2,0),(x+sign*7,y+10,0)],.5,accent)
        s.eye_front(x-1.5,y+2,2.5,.7);s.eye_front(x+1.5,y+2,2.5,.7);return s
    if k in ('spider','tarantula','tick','scorpion'):
        s.ell((0,-6,0),(9 if k!='tick' else 13,12 if k!='tick' else 14,7),primary)
        s.ell((0,10,0),(6,7,5),accent)
        for sign in (-1,1):
            for j in range(4):
                extent=23 if k in ('spider','tarantula') else (15 if k=='scorpion' else 13)
                pts=[(sign*5,8-j*4,0),(sign*extent,16-j*10,1),(sign*(extent+4),6-j*11,3)]
                s.rod(pts,1.7 if k=='tarantula' else .9,accent)
                if k=='tarantula':
                    for t in range(4):s.rod([(sign*(10+t*3),13-j*8,2),(sign*(11+t*3),16-j*8,3)],.3,light)
            s.eye_front(sign*2,13,4.7,.9)
        if k=='spider':
            for j in range(4):s.ell((0,-10+j*4,6.6),(3-j*.4,1,.5),light)
        if k=='scorpion':
            tail=[(0,-14,0),(-10,-19,1),(-19,-8,3),(-18,10,3),(-12,21,2),(-4,23,2),(0,17,3)]
            for j in range(len(tail)-1):s.rod([tail[j],tail[j+1]],1.9);s.ell(tail[j],(2.5,2.5,2.5),accent)
            for sign in (-1,1):
                s.rod([(sign*5,11,0),(sign*14,24,1)],1.7);s.ell((sign*17,27,1),(5,7,2),primary)
                s.rod([(sign*17,27,1),(sign*21,36,1)],1.2);s.rod([(sign*17,27,1),(sign*12,34,1)],1.1)
        return s
    if k in ('mantis','orchid_mantis','devils_flower_mantis'):
        s.ell((0,-10,0),(5,13,4));s.rod([(0,-5,0),(0,19,0)],2)
        s.fin([(-7,24,0),(7,24,0),(0,16,0)],2,primary)
        for sign in (-1,1):
            s.eye_front(sign*5,23,2,1.2)
            s.rod([(sign*2,12,0),(sign*13,20,0),(sign*15,8,2),(sign*8,12,3)],1.1,accent)
            for y in (-14,-4):s.rod([(sign*3,y,0),(sign*17,y-4,0),(sign*20,y+4,2)],.7)
            s.rod([(sign*3,24,0),(sign*7,35,0)],.35,accent)
            if k!='mantis':
                for y in (-12,0,12):s.ell((sign*(7 if y==12 else 12),y,1),(4,6,1),light)
        if k=='devils_flower_mantis':s.cone((0,24,0),2,8,accent)
        return s
    if k in ('grasshopper','cricket','mole_cricket','katydid','lubber_grasshopper','flea'):
        # Lateral view exposes the true enlarged jumping or digging hind legs.
        s.ell((0,0,0),(14 if k!='flea' else 8,5 if k!='flea' else 12,4));s.ell((13,4,0),(5,5,4))
        s.eye_side(15,6,3.7,1.2)
        for sign in (-1,1):
            if k=='mole_cricket':
                s.ell((17,-2,sign*7),(5,2,5),accent)
                for j in range(4):s.rod([(17+j,-2,sign*8),(19+j,-4,sign*12)],.7,light)
            else:
                s.rod([(-7,0,sign*3),(-12,13,sign*7),(-25,-5,sign*8)],1.8,accent)
                s.rod([(-12,13,sign*7),(-4,8,sign*5)],1.1,light)
            for x in (0,8):s.rod([(x,-2,sign*3),(x+4,-10,sign*7)],.65)
            s.rod([(15,8,sign*2),(23,19,sign*5),(19,27,sign*6)],.35,accent)
        if k in ('katydid','grasshopper'):
            s.fin([(-12,2,3),(1,10,3),(12,3,3)],1,light)
            for j in range(6):s.rod([(-10+j*3,3,4),(-4+j*2,8,4)],.3,accent)
        if k=='flea':
            for j in range(6):s.rod([(-7+j*2,-7,3),(-6+j*2,10,3)],.5,accent)
        return s
    if k in ('stick_insect','leaf_insect'):
        s.ell((0,0,0),(2 if k=='stick_insect' else 13,23,2.5),primary)
        if k=='leaf_insect':
            for sign in (-1,1):
                for j in range(6):s.fin([(0,-15+j*6,3),(sign*16,-13+j*6,2),(sign*10,-7+j*6,2)],.5,light)
            s.rod([(0,-22,3),(0,21,3)],.55,accent)
        for sign in (-1,1):
            for y in (-13,0,13):s.rod([(0,y,0),(sign*18,y+6,0),(sign*23,y-3,2)],.65,accent)
            s.rod([(sign,23,0),(sign*6,35,0)],.3,accent)
        s.ell((0,24,0),(3,4,2));return s
    # Remaining true insects have separately scaled head, thorax, abdomen,
    # appendages, wing plans and species-specific terminal structures.
    elongated=k in ('silverfish','earwig','mosquito','robber_fly','mayfly','stonefly','dobsonfly')
    s.ell((0,-10,0),(4 if elongated else 8,13 if elongated else 11,4),primary)
    s.ell((0,7,0),(5,6,4),accent);s.ell((0,17,0),(4,4,3),primary)
    for sign in (-1,1):
        s.eye_front(sign*2.2,18,2.6,1);s.rod([(sign*2,20,0),(sign*7,31,0)],.35,accent)
        reach=29 if k=='water_strider' else 13
        for j in range(3):s.rod([(sign*3,6-j*5,0),(sign*reach,13-j*11,0),(sign*(reach+3),7-j*11,1)],.5 if k in ('water_strider','mosquito') else .8,accent)
    winged=k in ('cicada','firefly','praying_leafhopper','lanternfly','peanut_bug','lacewing','dobsonfly','mayfly','stonefly','caddisfly','mosquito','horsefly','robber_fly')
    if winged:
        width=24 if k in ('lacewing','mayfly','dobsonfly') else (15 if k in ('firefly','mosquito') else 20)
        for sign in (-1,1):
            s.fin([(sign*3,11,0),(sign*width,20,0),(sign*(width+3),-2,0),(sign*7,-19,0)],.7,light)
            for j in range(5):s.rod([(sign*3,8,1),(sign*(width-j),15-j*6,1)],.3,accent)
    if k=='firefly':s.ell((0,-16,3),(6,6,3),(.83,.86,.44))
    if k=='praying_leafhopper':s.fin([(-6,11,0),(0,31,-1),(10,11,0)],2,primary)
    if k=='peanut_bug':s.ell((0,28,0),(5,11,4))
    if k=='lanternfly':
        for sign in (-1,1):
            for j in range(7):s.ell((sign*(9+j%2*3),13-j*3,1.4),(1,1,.4),accent)
    if k in ('silverfish','mayfly','stonefly'):
        for sign in (-1,0,1):s.rod([(0,-22,0),(sign*10,-37,0)],.35,accent)
    if k in ('earwig','antlion','dobsonfly'):
        for sign in (-1,1):
            y=-22 if k=='earwig' else 20;end=-34 if k=='earwig' else 32
            s.rod([(sign*2,y,0),(sign*9,(y+end)*.5,0),(sign*4,end,0)],1.2,accent)
    if k=='mosquito':s.rod([(0,20,1),(0,35,3)],.3,accent)
    if k=='ant':
        s.ell((0,-10,0),(8,9,6));s.ell((0,0,0),(2.5,3,3));s.ell((0,17,0),(6,6,4))
    if k=='velvet_ant':
        for i in range(24):
            a=i*2.399;s.rod([(7*math.cos(a),-10+8*math.sin(a),4),(9*math.cos(a),-10+10*math.sin(a),5)],.3,light)
    return s

SNAKES={'cobra','python','rattlesnake','sea_snake','gaboon_viper','horned_viper','vine_snake','hognose','glass_lizard','slowworm','caecilian'}
def snake_geometry(spec,color):
    k=spec.key;s=Sculpture(color)
    if k=='cobra':
        pts=[(-26,-17,0),(-20,-7,0),(-6,-8,0),(2,-18,0),(16,-17,0),(19,-7,0),(9,2,0),(7,18,0),(11,29,0)]
    elif k in ('python','rattlesnake'):
        pts=[((8+i*.6)*math.cos(i*.28),(8+i*.6)*math.sin(i*.28)*.55-5,math.sin(i*.2)*2) for i in range(35)]
        pts.extend(((15,13,0),(10,24,0)))
    elif k in ('gaboon_viper','horned_viper'):
        pts=[(-25,-7,0),(-18,3,0),(-7,2,0),(-8,-9,0),(7,-11,0),(17,-4,0),(11,10,0),(0,15,3)]
    elif k=='hognose':pts=[(-23,-14,0),(-16,-6,0),(-4,-12,0),(9,-9,0),(13,3,0),(4,14,0),(6,24,1)]
    else:pts=[(math.sin(i*.32)*12,i*2.1-30,math.sin(i*.16)*3) for i in range(30)]
    thick=4.5 if k=='gaboon_viper' else (3 if k in ('python','horned_viper') else (1.5 if k in ('vine_snake','caecilian') else 2.2))
    for j in range(len(pts)-1):s.rod([pts[j],pts[j+1]],thick*(.4+.6*min(1,(j+2)/6)))
    p=np.asarray(pts[-1]);s.ell(p,(5 if k=='gaboon_viper' else 4,3.5,3.5))
    for sign in (-1,1):s.eye_front(p[0]+sign*1.8,p[1]+1,p[2]+3,1)
    if k=='cobra':s.ell((p[0]-3,p[1]-10,p[2]-1),(8,11,1.5));s.ell((p[0]-3,p[1]-10,p[2]+.5),(4,8,.6),CREAM)
    if k=='gaboon_viper':s.fin([(p[0],p[1]+5,p[2]),(p[0]-9,p[1]-2,p[2]),(p[0]+9,p[1]-2,p[2])],2)
    if k=='horned_viper':
        for sign in (-1,1):s.cone((p[0]+sign*2,p[1]+3,p[2]),.7,5)
    if k=='rattlesnake':
        for j in range(6):s.ell((pts[0][0]-j*1.7,pts[0][1],0),(1.4,1.5,1.3),CREAM)
    if k=='sea_snake':s.ell(pts[0],(4,6,1),(.65,.74,.69))
    if k=='hognose':s.ell(p+np.array([0,3,3]),(2,3,2),CREAM)
    if k in ('python','gaboon_viper','rattlesnake','sea_snake','caecilian'):
        for j in range(2,len(pts)-2,2):
            q=np.array(pts[j]);s.ell(q+np.array([0,0,thick*.85]),(thick,thick*.6,.5),(.55,.61,.48) if k!='sea_snake' else (.85,.85,.67))
    s.rod([p+np.array([0,-1,3]),p+np.array([0,-5,8])],.3,PINK)
    return s

def amphibian_geometry(spec,color):
    k=spec.key;s=Sculpture(color)
    if k=='axolotl':
        s.ell((0,0,0),(11,17,7));s.face((13,8,8),(0,20,0),(7,2,2),(.91,.77,.76))
        for sign in (-1,1):
            for j in range(3):
                a=(sign*(15+j*3),20+j*5,0);s.rod([(sign*10,20,0),a],1.2,(.78,.49,.61))
                for t in range(4):s.rod([(a[0]-sign*t,a[1]-t*2,0),(a[0]+sign*4,a[1]-t*2+2,0)],.45,(.87,.61,.70))
            s.rod([(sign*7,-5,0),(sign*16,-12,2)],1.6)
        s.rod([(0,-12,0),(5,-27,0),(16,-33,0)],3);return s
    s.ell((0,2,0),(13,13,8));s.ell((0,16,0),(16,8,9));s.ell((0,0,6),(10,10,3),CREAM)
    for sign in (-1,1):
        s.ell((sign*9,23,1),(5,5,4));s.eye_front(sign*9,23,4,1.8)
        s.ell((sign*15,-7,0),(9,6,5));s.rod([(sign*10,7,2),(sign*11,-8,6)],1.7)
        for j in range(4):
            p=(sign*(9+j*2),-11,8+j*.8);s.rod([(sign*11,-7,6),p],.55)
            if k=='tree_frog':s.ell(p,(1.5,1.2,.8),(.81,.71,.42))
    s.rod([(-8,13,8),(0,11,10),(8,13,8)],.45,(.51,.59,.43))
    if k in ('toad','surinam_toad'):
        for i in range(30):
            a=i*2.399;rr=10*math.sqrt((i+.5)/30);s.ell((rr*math.cos(a),rr*math.sin(a),8),(.8,.8,.6),(.62,.63,.45))
    return s

TURTLES={'tortoise','sea_turtle','snapping_turtle','softshell','matamata','leatherback','mata_river_terrapin','spiny_softshell'}
REPTILE_NEW={'crocodile','alligator','chameleon','iguana','gecko','komodo','frilled_lizard','horned_lizard','salamander','newt','bearded_dragon','basilisk','sailfin_lizard','thorny_devil','gila_monster','skink','tuatara','draco'}|TURTLES
def reptile_geometry(spec,color):
    k=spec.key;s=Sculpture(color);scute=(.49,.61,.49);warm=(.88,.77,.54)
    if k in TURTLES:
        sea=k in ('sea_turtle','leatherback','mata_river_terrapin');flat=k in ('softshell','spiny_softshell','matamata')
        w=17 if k!='leatherback' else 13;h=19 if k!='leatherback' else 24
        s.ell((0,2,0),(w,h,4 if flat else 9));s.ell((0,-h-2,1),(7 if k=='snapping_turtle' else 5,7,4))
        for sign in (-1,1):
            s.eye_front(sign*3,-h-2,4,1.1)
            if sea:
                s.ell((sign*(w+5),12,0),(12,4,2),angle=sign*.6)
                s.ell((sign*(w*.8),-13,0),(6,3,2),angle=-sign*.4)
            else:
                for y in (-11,12):
                    s.rod([(sign*w*.7,y,0),(sign*(w+6),y-4,2)],2)
                    for j in range(3):s.rod([(sign*(w+5),y-4+j,2),(sign*(w+9),y-5+j,2)],.5,warm)
        if k=='leatherback':
            for j in range(7):
                x=(j-3)*3;s.rod([(x,-17,5),(x,3,9),(x,21,5)],.7,warm)
        elif not flat:
            for j in range(3):
                y=-11+j*11
                for x in (-7,7):
                    pts=[(x+6*math.cos(a),y+6*math.sin(a),7.5) for a in np.linspace(0,math.tau,7)];s.rod(pts,.6,warm)
        if flat:
            s.rod([(0,-h,0),(0,-h-13,3)],2 if k!='matamata' else 3)
            s.ell((0,-h-15,3),(3,2,2),warm)
            if k=='matamata':
                s.fin([(-11,-h+1,1),(0,-h-12,2),(11,-h+1,1)],1.7)
                for j in range(10):s.cone((-16+j*3.5,0,4),1.5,6,angle=(j-5)*.12)
        if k=='mata_river_terrapin':s.ell((0,-h-7,4),(4,3,3),warm)
        if k=='snapping_turtle':
            s.ell((0,-h-4,5),(5,4,1),DARK)
            for sign in (-1,1):s.cone((sign*3,-h-2,6),1,4,warm,angle=math.pi)
        return s
    if k in ('alligator','frilled_lizard','bearded_dragon','horned_lizard','thorny_devil'):
        s.ell((0,-7,0),(10,13,7));s.face((13 if k=='alligator' else 11,9,8),(0,17,0),(9 if k=='alligator' else 6,4,4),warm)
        if k=='alligator':
            s.ell((0,5,10),(11,5,8));s.ell((0,11,11),(10,4,1.4),DARK)
            for sign in (-1,1):
                for j in range(5):s.cone((sign*(2+j*1.8),13,12),.6,3,CREAM,angle=math.pi)
        if k=='frilled_lizard':
            for j in range(26):
                a=j*math.tau/26;p=(24*math.cos(a),15+24*math.sin(a),-2)
                s.fin([(0,15,-3),p,(24*math.cos(a+.24),15+24*math.sin(a+.24),-2)],.7,(.79,.61,.43))
                s.rod([(0,15,-1),p],.5,warm)
        if k=='bearded_dragon':
            s.fin([(-10,13,6),(0,0,8),(10,13,6)],1.5)
            for j in range(15):s.cone((-10+j*1.4,11-abs(j-7)*.7,8),.6,4,warm,angle=math.pi)
        if k in ('horned_lizard','thorny_devil'):
            for j in range(30):
                a=j*2.399;s.rod([(math.cos(a)*9,14+math.sin(a)*7,5),(math.cos(a)*15,14+math.sin(a)*13,7)],.9,warm)
        for sign in (-1,1):s.rod([(sign*7,-9,0),(sign*16,-20,3)],2)
        return s
    # Full bodies have an upright or diagonal anatomical display with complete
    # toes, varied tail gestures and genuine crest/membrane/skin landmarks.
    width={'gecko':7,'komodo':12,'gila_monster':11,'skink':6,'salamander':7,'newt':6,'draco':6}.get(k,8)
    height=22 if k in ('komodo','sailfin_lizard','skink') else 17
    s.ell((0,0,0),(width,height,5));s.face((7 if k!='komodo' else 10,7,5),(0,height+3,0),(4,2.5,3),warm)
    tail=[(0,-height+3,0),(-6,-height-13,0),(5,-height-23,0),(17,-height-20,0)]
    if k=='chameleon':tail=[(0,-14,0),(-16,-21,0),(-24,-12,0),(-19,-3,0),(-11,-6,0),(-13,-13,0)]
    if k=='skink':tail=[(0,-height+3,0),(7,-height-15,0),(0,-height-30,0)]
    s.rod(tail,2.5)
    for sign in (-1,1):
        for y in (-8,9):
            length=17 if k in ('gecko','draco','basilisk') else (10 if k=='skink' else 13)
            s.rod([(sign*width*.7,y,0),(sign*length,y-3,2),(sign*(length+3),y+3,3)],1.3 if k!='komodo' else 2)
            for j in range(4):
                p=(sign*(length+3+j*.7),y+5+j,3);s.rod([(sign*(length+3),y+3,3),p],.4)
                if k=='gecko':s.ell(p,(1.2,1.2,.6),(.78,.67,.43))
    if k in ('iguana','basilisk','sailfin_lizard','tuatara','newt'):
        for j in range(15):
            y=-height+j*(height*2/14);h=8 if k in ('basilisk','sailfin_lizard') else 4
            s.fin([(-width*.3,y,-3),(-width-h,y+2,-3),(-width*.3,y+4,-3)],.7,(.62,.75,.55))
        if k=='iguana':s.ell((0,height-5,5),(5,7,1.5),(.76,.67,.45))
    if k=='chameleon':
        for sign in (-1,1):s.ell((sign*5,height+3,3),(3,3,3));s.eye_front(sign*5,height+3,5.7,1.1)
        s.rod([(0,height,7),(5,height+2,16),(1,height+5,23)],.55,PINK)
    if k=='draco':
        for sign in (-1,1):
            s.fin([(sign*4,10,-1),(sign*25,14,-2),(sign*29,-7,-1),(sign*5,-12,-1)],.7,(.83,.66,.43))
            for j in range(5):s.rod([(sign*4,4,-.2),(sign*(24+j),12-j*5,-.2)],.4,warm)
    if k in ('gila_monster','salamander'):
        for j in range(40):
            a=j*2.399;rr=math.sqrt((j+.5)/40);s.ell((rr*width*math.cos(a),rr*height*math.sin(a),4.6),(1.5 if k=='gila_monster' else 2,1.4,.7),(.82,.63,.45) if k=='gila_monster' else (.87,.74,.42))
    if k=='newt':s.ell((0,0,4.7),(4,height*.8,1),(.82,.63,.45))
    if k in ('skink','komodo'):s.rod([(0,height,7),(0,height-3,15),(-3,height-7,18)],.65,(.47,.61,.75) if k=='skink' else PINK)
    return s

MARINE_REBUILT={'beluga','walrus','seal','sea_lion','manatee','orca','dolphin'}
def marine_portrait(spec,color):
    k=spec.key;s=Sculpture(color)
    if k=='dolphin':
        s.rod([(-20,-16,0),(-17,0,0),(-5,15,0),(12,18,0)],6)
        s.ell((14,17,0),(9,6,5));s.ell((25,14,0),(10,2.5,3));s.eye_side(18,19,4.6,1.3)
        for sign in (-1,1):s.fin([(-8,9,sign*4),(-15,0,sign*19),(1,5,sign*5)],1.1,(.62,.77,.80))
        s.fin([(-19,-12,0),(-31,-20,0),(-21,-23,0),(-9,-19,0)],1.5)
        s.fin([(-13,10,0),(-21,20,0),(-1,16,0)],1)
        return s
    if k=='orca':
        s.ell((0,-3,0),(17,24,10));s.ell((0,12,0),(15,13,11));s.ell((0,4,9),(10,15,3),CREAM)
        for sign in (-1,1):
            s.ell((sign*11,17,7),(5,3,2),CREAM);s.eye_front(sign*9,16,9,1.2)
            s.ell((sign*20,-3,0),(12,4,2),angle=sign*.4)
        s.cone((0,18,-6),4,22)
        return s
    if k=='sea_lion':
        s.ell((0,-10,0),(16,11,9));s.rod([(0,-2,0),(0,14,0),(3,29,0)],5);s.face((7,7,6),(3,31,0),(5,3,4),CREAM)
        for sign in (-1,1):s.ell((sign*15,-11,0),(12,3,4));s.ell((sign*7,32,0),(1.5,2.4,1))
    elif k=='walrus':
        s.ell((0,0,0),(20,18,12));s.face((17,12,10),(0,19,0),(11,5,5),(.83,.72,.57))
        for sign in (-1,1):
            s.rod([(sign*8,14,13),(sign*9,2,17),(sign*7,-6,17)],2.2,CREAM)
            for j in range(8):s.rod([(sign*4,14+j*.5,13),(sign*(13+j*.7),13+j*.6,16)],.3,CREAM)
            s.ell((sign*20,-12,0),(10,3,5))
    else:
        s.ell((0,-6,0),(16 if k!='manatee' else 20,20,10));s.face((13,11,9),(0,20,0),(9 if k=='manatee' else 7,4,5),(.83,.85,.73))
        if k=='beluga':s.ell((0,29,1),(12,9,9));s.ell((0,16,11),(8,3,5))
        for sign in (-1,1):s.ell((sign*17,-2,0),(9,4,3),angle=sign*.5)
        if k=='seal':
            for j in range(25):
                a=j*2.399;s.ell((math.cos(a)*12,math.sin(a)*14-5,8),(.9,.7,.4),(.52,.64,.65))
        if k=='manatee':
            for sign in (-1,1):
                for j in range(7):s.rod([(sign*6,15+j*.5,13),(sign*(14+j*.4),15+j,15)],.3,CREAM)
    return s

MINERAL_LAYOUTS={
 'quartz':'cluster','pyrite':'three cubes','fluorite':'single octahedron','calcite':'rhombo twins',
 'gypsum':'fan blades','aragonite':'radial needles','halite':'stepped pair','bismuth':'hopper monument',
 'stibnite':'needle fountain','kyanite':'blade spread','tourmaline':'single fluted column','beryl':'single flat column',
 'garnet':'faceted pair','magnetite':'stacked octahedra','malachite':'rounded crust','hematite':'iron rose',
 'sulfur':'three crystals','copper':'branch specimen','azurite':'blue rosette','cuprite':'single ruby octahedron',
 'chrysocolla':'broad crust','goethite':'stalactite group','lepidocrocite':'plate spray','rutile':'twinned needles',
 'anatase':'single bipyramid','brookite':'tabular pair','cassiterite':'knee twins','sphalerite':'tetrahedron group',
 'galena':'cleavage block pair','chalcopyrite':'wedge trio','bornite':'massive nugget','molybdenite':'hexagonal flakes',
 'wulfenite':'thin square stack','vanadinite':'hexagonal barrels','apatite':'two hexagonal columns',
 'scheelite':'single bipyramid','celestine':'long prism group','barite':'tabular fan',
 'strontianite':'branching needles','smithsonite':'botryoidal dome','rhodochrosite':'pink rhombo pair','dioptase':'short emerald prisms',
}
def mineral_composition(spec,color,parts):
    k=spec.key;layout=MINERAL_LAYOUTS[k];s=Sculpture(color)
    # Single crystals, twins and groups are materially different viewing choices.
    if layout.startswith('single'):
        ranked=sorted(parts,key=lambda p:np.prod(np.maximum(np.ptp(p[0][0][:,:3],axis=0),.1)),reverse=True)
        parts=ranked[:1]
    elif any(word in layout for word in ('pair','twins','trio','three','two')):
        count=3 if 'three' in layout or 'trio' in layout else 2
        ranked=sorted(parts,key=lambda p:np.ptp(p[0][0][:,1]),reverse=True)[:count]
        arranged=[]
        for j,p in enumerate(ranked):
            lo,hi=_bounds([p]);center=(lo+hi)*.5
            arranged+=_transform([p],angle=(j-(count-1)*.5)*.23,offset=np.array([(j-(count-1)*.5)*13,0,0])-center)
        parts=arranged
    if k=='tourmaline':
        lo,hi=_bounds(parts);x=(lo[0]+hi[0])*.5
        for j in range(7):s.rod([(x-2+j*.65,lo[1]+2,hi[2]),(x-2+j*.65,hi[1]-2,hi[2])],.25,(.71,.83,.73))
    if k in ('malachite','smithsonite','chrysocolla'):
        for j,p in enumerate(parts):
            v=p[0][0];lo=v[:,:3].min(0);hi=v[:,:3].max(0);c=(lo+hi)*.5
            if hi[0]-lo[0]>5:
                for a in np.linspace(0,math.pi,3):s.ell((c[0]+math.cos(a)*2,c[1]+math.sin(a)*2,hi[2]),(.6,.6,.3),(.77,.84,.67))
    return parts+s.parts

_GILLED={'fly_agaric','shiitake','oyster_mushroom','enoki','king_oyster','shaggy_inkcap','saffron_milkcap','shaggy_parasol','amanita_caesarea','destroying_angel','inkcap','blewit'}
def fungus_details(spec,color,parts):
    k=spec.key;s=Sculpture(color)
    if k in _GILLED:
        caps=[]
        for p in parts:
            v=p[0][0];lo=v[:,:3].min(0);hi=v[:,:3].max(0);span=hi-lo
            if span[0]>span[1]*1.6 and span[0]>6:caps.append((lo,hi))
        for lo,hi in caps[:5]:
            c=(lo+hi)*.5;rx=(hi[0]-lo[0])*.43;rz=(hi[2]-lo[2])*.43;y=lo[1]+.2
            for j in range(18):
                a=j*math.tau/18;s.rod([(c[0]+rx*.22*math.cos(a),y,c[2]+rz*.22*math.sin(a)),(c[0]+rx*math.cos(a),y,c[2]+rz*math.sin(a))],.23,(.73,.68,.53))
    if k in ('fly_agaric','shaggy_parasol','amanita_caesarea'):parts=_transform(parts,angle=.13)
    if k in ('morel','black_trumpet','stinkhorn'):parts=_transform(parts,angle=-.10,scale=(.91,1.08,.95))
    return parts+s.parts

def marine_details(spec,color,parts):
    k=spec.key;s=Sculpture(color)
    if k in ('orca','dolphin','blue_whale','humpback','sperm_whale','beluga','narwhal','seal','sea_lion','manatee','dugong','walrus'):
        v=parts[0][0][0];lo=v[:,:3].min(0);hi=v[:,:3].max(0);c=(lo+hi)*.5;rad=(hi-lo)*.5
        s.ell((c[0]+rad[0]*.15,c[1]-rad[1]*.38,c[2]+rad[2]*.5),(rad[0]*.65,rad[1]*.5,rad[2]*.43),(.87,.89,.77))
        if k=='orca':s.ell((c[0]+rad[0]*.62,c[1]+rad[1]*.32,c[2]+rad[2]*.69),(rad[0]*.1,rad[1]*.24,.7),CREAM)
        if k=='humpback':
            for j in range(14):s.ell((c[0]+rad[0]*(.32+(j%7)*.08),c[1]+(j//7)*2,hi[2]*.85),(.6,.6,.5),CREAM)
        if k in ('dolphin','beluga'):parts=_transform(parts,angle=.17)
        elif k in ('blue_whale','sperm_whale'):parts=_transform(parts,angle=-.08,scale=(1.06,.93,1))
    if k in ('octopus','squid','cuttlefish'):
        for p in parts[1:11]:
            v=p[0][0];lo=v[:,:3].min(0);hi=v[:,:3].max(0)
            if max(hi-lo)>10 and min(hi-lo)>1:
                c=(lo+hi)*.5
                for j in range(3):s.ell((c[0],c[1]-j*2,c[2]+2),(1,.7,.5),CREAM)
    if k in ('jellyfish','comb_jelly','portuguese_manowar','sea_angel','sea_butterfly','blue_dragon'):parts=_transform(parts,angle=-.12)
    if k in ('conch','whelk','nautilus','scallop','oyster','clam','mussel','abalone','limpet','razor_clam'):parts=_transform(parts,angle=.16)
    return parts+s.parts

def mammal_details(spec,color,parts):
    k=spec.key;s=Sculpture(color)
    body=parts[0][0][0];lo=body[:,:3].min(0);hi=body[:,:3].max(0);c=(lo+hi)*.5;rad=(hi-lo)*.5
    if k in ('red_panda','raccoon','lemur','skunk','snow_leopard','numbat','paca','squirrel','hyena'):
        if k in ('paca','snow_leopard','hyena'):
            for j in range(32):
                x=c[0]+rad[0]*(-.75+(j%8)*.21);y=c[1]+rad[1]*(j//8-1.5)*.34
                z=c[2]+rad[2]*math.sqrt(max(.1,1-((x-c[0])/max(rad[0],.1))**2-((y-c[1])/max(rad[1],.1))**2))
                if k=='snow_leopard':
                    for a in (0,math.pi*.5,math.pi,math.pi*1.5):s.ell((x+math.cos(a)*.6,y+math.sin(a)*.6,z),(.4,.4,.3),(.50,.54,.52))
                else:s.ell((x,y,z),(.7,.6,.4),CREAM if k=='paca' else BROWN)
        elif k in ('squirrel','numbat'):
            for j in range(5):
                if k=='numbat':s.rod([(c[0]-rad[0]*.7+j*rad[0]*.3,c[1]-rad[1]*.4,hi[2]*.8),(c[0]-rad[0]*.7+j*rad[0]*.3,hi[1],c[2])],.7,CREAM)
                else:s.rod([(lo[0]*.75,c[1]+(j-2)*1.2,hi[2]*.7),(hi[0]*.75,c[1]+(j-2)*1.2,hi[2]*.7)],.55,CREAM if j%2 else BROWN)
        elif k=='skunk':
            for z in (-2,2):s.rod([(lo[0]*.7,hi[1]-.5,z),(c[0],hi[1]+.5,z),(hi[0]*.7,hi[1]-.5,z)],1,CREAM)
        elif k in ('red_panda','lemur'):
            gl,gh=_bounds(parts)
            for j in range(7):s.ell((gl[0]+3+j*2,gl[1]+7+j*.4,0),(1,2,2),CREAM if j%2 else BROWN)
    if k=='wolf':
        hinge=np.array([hi[0]*.75,c[1]+rad[1]*.4,0]);result=[]
        for p in parts:
            v=p[0][0];center=(v[:,:3].min(0)+v[:,:3].max(0))*.5
            if center[0]>hinge[0]:
                shifted=_transform([p],offset=-hinge);shifted=_transform(shifted,angle=.63,offset=hinge);result+=shifted
            else:result.append(p)
        parts=result
    if k in ('kangaroo','jerboa','springhare','gerbil'):parts=_transform(parts,angle=.13,scale=(1.08,.95,1))
    if k in ('microbat','colugo','flying_squirrel'):parts=_transform(parts,angle=.10,scale=(1.08,.94,1.06))
    if k=='otter':parts=_transform(parts,angle=.12,scale=(1,.9,1.1),axis='y')
    if k=='red_panda':
        gl,gh=_bounds(parts);s.rod([(gl[0],gl[1]+2,-2),(gh[0]*.65,gl[1]+2,-2)],1.5,(.64,.52,.37))
    return parts+s.parts

def _paleo_details(spec,color,parts):
    k=spec.key;s=Sculpture(color);lo,hi=_bounds(parts)
    # Bony crests, dorsal plates and flight membranes receive a distinct tissue.
    if k in ('spinosaurus','ouranosaurus','dimetrodon','amargasaurus','stegosaurus','kentrosaurus'):
        transformed=[]
        for (v,ix),t,m,r in parts:
            center=(v[:,:3].min(0)+v[:,:3].max(0))*.5;extent=np.ptp(v[:,:3],axis=0)
            if extent[2]<3 and center[1]>(lo[1]+hi[1])*.5:t=(.77,.54,.52)
            transformed.append(((v,ix),t,m,r))
        parts=transformed
    if k in ('velociraptor','deinonychus','microraptor','archaeopteryx','pteranodon','quetzalcoatlus','rhamphorhynchus','dimorphodon'):
        parts=_transform(parts,angle=.12)
    if k in ('triceratops','styracosaurus','pachyrhinosaurus','protoceratops'):
        # Existing complete frill anatomy is viewed from the front quarter.
        parts=_transform(parts,angle=-.47,axis='y')
    if k in ('tyrannosaurus','allosaurus','carnotaurus','baryonyx'):
        body=parts[0][0][0];bl=body[:,:3].min(0);bh=body[:,:3].max(0);c=(bl+bh)*.5
        for j in range(7):s.rod([(bl[0]*.6+j*(bh[0]-bl[0])*.1,bh[1]*.9,1),(bl[0]*.6+j*(bh[0]-bl[0])*.1,c[1],bh[2]*.9)],.6,(.52,.61,.51))
    return parts+s.parts

def _structural_materials(spec,color,parts,family):
    palette=NATURE_STRUCTURE_PALETTES[family]
    primary=_hex_rgb(COLORS[spec.key]);light=_hex_rgb(palette[1]);accent=_hex_rgb(palette[2])
    result=[]
    for (v,ix),t,m,r in parts:
        if not np.allclose(t,color,atol=.015):
            # Existing lava, liquid, nuclei, dust and starlight remain separate.
            result.append(((v.copy(),ix.copy()),tuple(t),m,r));continue
        if family in ('landforms','volcanic') and len(v)>700:
            # Exposed faces and upper relief become separate geological surfaces.
            tri=ix.reshape(-1,3);cent=v[tri,:3].mean(1);lo=v[:,1].min();hi=v[:,1].max()
            normal=v[tri,3:].mean(1);classes=np.where(normal[:,1]<.1,0,np.where(cent[:,1]>(lo+hi)*.55,2,1))
            for code,tint in ((0,accent),(1,primary),(2,light)):
                chosen=tri[classes==code]
                if len(chosen):result.append(((v.copy(),chosen.reshape(-1).copy()),tint,m,r))
        else:
            span=np.ptp(v[:,:3],axis=0)
            tint=accent if max(span)<6 else (light if min(span)<max(span)*.12 else primary)
            result.append(((v.copy(),ix.copy()),tint,m,r))
    return result

# Saturated pigments are used where the named species supplies them. Other
# subjects retain naturally quiet skin, fur, shell and stone materials.
COLORS.update({'peacock':'#459EAB','parrot':'#CF7D69','flamingo':'#DE8EA9','hummingbird':'#59AA94',
 'kingfisher':'#569FC4','quetzal':'#53A68F','roller_bird':'#67AACA','ladybird':'#D77F70',
 'morpho':'#629FC9','bee':'#D2AE65','bumblebee':'#CEAC68','fly_agaric':'#D88781',
 'chanterelle':'#DCB267','saffron_milkcap':'#D8A373'})
for k,p in list(BUG_PALETTES.items()):BUG_PALETTES[k]=(COLORS[k],p[1],p[2])
for k,p in list(FUNGUS_PALETTES.items()):FUNGUS_PALETTES[k]=(COLORS[k],p[1],p[2])

def geometry(spec,color,base_parts):
    """Core hook: return actual parts for every registered natural-history key."""
    k=spec.key
    if k not in ALL:return base_parts
    family,row=RECIPES[k]
    if k in INVENTORY_REVIEW24:return _normalized(inventory_review24(spec,color).parts)
    if k in MARINE_LAST11:return _normalized(marine_last11(spec,color,base_parts))
    if k in FUNGUS_REVIEW2:return _normalized(fungus_review2(spec,color).parts)
    if k in BIRD_LAST29:return _normalized(bird_last29(spec,color).parts)
    if k in BIRD_FOREST11:return _normalized(bird_forest11(spec,color).parts)
    if k in FUNGUS_LAST15:return _normalized(fungus_last15(spec,color).parts)
    if k in MAMMAL_REVIEW5:return _normalized(mammal_review5(spec,color).parts)
    if k in FISH_LAST14:return _normalized(fish_last14(spec,color).parts)
    if k in BIRD_REVIEW6:return _normalized(bird_review6(spec,color).parts)
    if k in MAMMAL_V4:return _normalized(mammal_composition_v4(spec,color).parts)
    if k in BIRD_V4:return _normalized(bird_composition_v4(spec,color).parts)
    if k in MARINE_V4:return _normalized(marine_composition_v4(spec,color).parts)
    if k in FISH_V4:return _normalized(fish_composition_v4(spec,color).parts)
    if k in MINERAL_V4:return _normalized(mineral_composition_v4(spec,color).parts)
    if k in REPTILE_V4:return _normalized(reptile_composition_v4(spec,color).parts)
    if k in ARTHROPOD_V4:return _normalized(arthropod_composition_v4(spec,color).parts)
    if k in PRIORITY:return _normalized(priority_mammal(spec,color).parts)
    if family=='mammal':
        if k in PORTRAITS:return _normalized(portrait_mammal(spec,color).parts)
        rebuilt=arboreal_mammal(spec,color)
        if rebuilt is not None:return _normalized(rebuilt.parts)
    if family=='bird' and k in BIRD_PORTRAITS:return _normalized(bird_portrait(spec,color).parts)
    if k in BUTTERFLIES:return _normalized(butterfly_geometry(spec,color).parts)
    if k in BUG_REBUILD:return _normalized(arthropod_geometry(spec,color).parts)
    if k in SNAKES:return _normalized(snake_geometry(spec,color).parts)
    if k in ('frog','toad','tree_frog','axolotl','surinam_toad'):return _normalized(amphibian_geometry(spec,color).parts)
    if k in REPTILE_NEW:return _normalized(reptile_geometry(spec,color).parts)
    if k in B03_ART:return _normalized(b03_direction(spec,color))
    if k in FUNGI_REBUILT_V3:return _normalized(fungal_composition(spec,color).parts)
    if k in MARINE_MAMMAL_COMPOSITIONS:return _normalized(marine_mammal_composition(spec,color).parts)
    if k in FISH_REBUILT:return _normalized(fish_redesign(spec,color).parts)
    if k in MARINE_REDESIGNED:return _normalized(marine_redesign(spec,color,base_parts).parts)
    if k in MARINE_REBUILT:return _normalized(marine_portrait(spec,color).parts)
    if family in NATURE_STRUCTURE_PALETTES:return _normalized(_structural_materials(spec,color,base_parts,family))
    if family=='bug':palette=BUG_PALETTES[k]
    elif family=='fungus':palette=FUNGUS_PALETTES[k]
    elif family=='reptile':palette=REPTILE_PALETTES.get(k,(COLORS[k],'E6D4AF','95B3A2'))
    elif family=='marine':palette=MARINE_PALETTES.get(k,(COLORS[k],'E8DDC0','A6C8BD'))
    elif family=='mineral':palette=(COLORS[k],'E1DCC4','99B9C1')
    elif family=='bird':palette=(COLORS[k],'E7DFC5','7EACB4')
    elif family=='fish':palette=(COLORS[k],'E1DCC0','87ADBF')
    elif family=='paleo':palette=(COLORS[k],'E5D3AE','ACB9C8')
    else:palette=(COLORS[k],'E6D5B8','9FAEA8')
    palette=tuple(p if p.startswith('#') else '#'+p for p in palette)
    parts=_anatomical_recolour(base_parts,color,palette,family)
    if family=='mammal':parts=mammal_details(spec,color,parts)
    elif family=='bird':parts=_bird_marks(spec,color,parts)
    elif family=='fish':parts=_fish_marks(spec,color,parts)
    elif family=='bug':parts=bug_details(spec,color,parts)
    elif family=='fungus':parts=fungus_details(spec,color,parts)
    elif family=='marine':parts=marine_details(spec,color,parts)
    elif family=='mineral':parts=mineral_composition(spec,color,parts)
    elif family=='paleo':parts=_paleo_details(spec,color,parts)
    return _normalized(_eyes_with_glints(parts))

def treatment(key):
    """Honest key-level provenance for the parent visual inspection record."""
    family,row=RECIPES[key]
    if key in INVENTORY_REVIEW24:return {'level':'reconstructed','form':INVENTORY_REVIEW24[key]}
    if key in MARINE_LAST11:return {'level':'recomposed' if key in ('conch','whelk') else 'reconstructed','form':MARINE_LAST11[key]}
    if key in FUNGUS_REVIEW2:return {'level':'reconstructed','form':FUNGUS_REVIEW2[key]}
    if key in BIRD_LAST29:return {'level':'reconstructed','form':BIRD_LAST29[key]}
    if key in BIRD_FOREST11:return {'level':'reconstructed','form':BIRD_FOREST11[key]}
    if key in FUNGUS_LAST15:return {'level':'reconstructed','form':FUNGUS_LAST15[key]}
    if key in MAMMAL_REVIEW5:return {'level':'reconstructed','form':MAMMAL_REVIEW5[key]}
    if key in FISH_LAST14:return {'level':'reconstructed','form':FISH_LAST14[key]}
    if key in BIRD_REVIEW6:return {'level':'reconstructed','form':BIRD_REVIEW6[key]}
    if key in MAMMAL_V4:return {'level':'reconstructed','form':MAMMAL_V4[key]}
    if key in BIRD_V4:return {'level':'reconstructed','form':BIRD_V4[key]}
    if key in MARINE_V4:return {'level':'reconstructed','form':MARINE_V4[key]}
    if key in FISH_V4:return {'level':'reconstructed','form':FISH_V4[key]}
    if key in MINERAL_V4:return {'level':'reconstructed','form':MINERAL_V4[key]}
    if key in REPTILE_V4:return {'level':'reconstructed','form':REPTILE_V4[key]}
    if key in ARTHROPOD_V4:return {'level':'reconstructed','form':ARTHROPOD_V4[key]}
    if key in PRIORITY:return {'level':'reconstructed','form':PRIORITY[key]}
    if key in PORTRAITS:return {'level':'reconstructed','form':MAMMAL_LAYOUTS[key]+'; new head/ears/muzzle/cheeks anatomy'}
    if key in ('gorilla','bear','panda','meerkat','prairie_dog','marmot','tiger','orangutan','gibbon','sloth','koala','fox','dormouse'):
        return {'level':'reconstructed','form':MAMMAL_LAYOUTS[key]+'; new torso, grasping limbs and facial layout'}
    if key in BIRD_PORTRAITS:return {'level':'reconstructed','form':'folded-wing upper-body portrait with species-specific beak, face disc, crest or casque'}
    if key in BUTTERFLIES:return {'level':'reconstructed','form':'raised bilateral forewings/hindwings, veins, antennae and real diagnostic tails/eyespots'}
    if key in BUG_REBUILD:return {'level':'reconstructed','form':'new '+key+' anatomy: explicit body segmentation, wing plan, mouthparts, true limb arrangement and terminal structures'}
    if key in SNAKES:return {'level':'reconstructed','form':'species-specific tapering coil/raised neck, head, hood/rattle/horns/paddle'}
    if key in ('frog','toad','tree_frog','axolotl','surinam_toad'):return {'level':'reconstructed','form':'front-facing crouch or external gill display, separate belly, toes and prominent eyes'}
    if key in REPTILE_NEW:return {'level':'reconstructed','form':'new full reptile anatomy: shell/scutes/flippers or frill/crest/dewlap/toes, articulated tail and face; no source body mesh reused'}
    if key in B03_ART:return {'level':'recomposed','form':B03_FORM[key]}
    if key in FUNGI_REBUILT_V3:return {'level':'reconstructed','form':FUNGI_REBUILT_V3[key]+'; separately authored fruiting body and diagnostic fertile surfaces'}
    if key in MARINE_MAMMAL_COMPOSITIONS:return {'level':'reconstructed','form':MARINE_MAMMAL_COMPOSITIONS[key]}
    if key in FISH_REBUILT:return {'level':'reconstructed','form':'GPU-review redesign: species-specific front/vertical/profile composition, diagnostic fins, mouth and true anatomical markings; deep pigment and contrasting tissues'}
    if key in MARINE_REDESIGNED:return {'level':'recomposed' if key=='nautilus' else 'reconstructed','form':'GPU-review redesign: diagnostic '+key+' body plan, limbs, shell or mouth; deep pigment and contrasting tissues; parent nautilus shell geometry preserved' if key=='nautilus' else 'GPU-review redesign: new '+key+' body, articulated appendages and representative display pose with deep pigment and contrasting tissues'}
    if key in MARINE_REBUILT:return {'level':'reconstructed','form':'new '+key+' composition: head portrait, upright pinniped or leaping body with muzzle, flippers and diagnostic skin/teeth'}
    if family=='mammal':return {'level':'augmented','form':MAMMAL_LAYOUTS[key]+'; existing anatomy retained, anatomical markings/pose and tissue materials amended'}
    if family=='bird':return {'level':'augmented','form':'existing species anatomy retained; separate head/wing/primary feather materials and feather tracts, flight/wading presentation'}
    if family=='fish':return {'level':'augmented' if key in ('trout','pufferfish','porcupinefish','whale_shark','zebra_shark','garden_eel','moray','angelfish','discus','clownfish','triggerfish','archerfish','boxfish','lionfish','tuna','salmon','swordfish','marlin','flyingfish','arowana','arapaima','gar','pike','anglerfish','frogfish','catfish','sunfish','seahorse','razorfish','snipefish','manta','stingray','guitar_fish','electric_ray','skate','betta','goldfish') else 'materials_only','form':'existing '+row[-1]+' anatomy; fin/body materials, true flank markings and mouth details where applicable'}
    if family=='bug':return {'level':'augmented' if key in ('dragonfly','damselfly','bee','bumblebee','wasp','hoverfly','ladybird','scarab','jewel_beetle','weevil','longhorn_beetle','stag_beetle','rhinoceros_beetle') else 'materials_only','form':'existing '+row[-1]+' anatomy; wing membranes/veins, elytra, legs and body tissues separated'}
    if family=='fungus':return {'level':'augmented' if key in _GILLED or key in ('morel','black_trumpet','stinkhorn') else 'materials_only','form':'existing '+row[-1]+' fruiting body; cap/stipe material separation and actual gills when present'}
    if family=='mineral':return {'level':'recomposed' if any(w in MINERAL_LAYOUTS[key] for w in ('single','pair','twins','three','trio','two')) or key in ('tourmaline','malachite','smithsonite','chrysocolla') else 'materials_only','form':MINERAL_LAYOUTS[key]+'; original crystal habit retained'}
    if family=='marine':return {'level':'augmented' if key in ('orca','dolphin','blue_whale','humpback','sperm_whale','beluga','narwhal','seal','sea_lion','manatee','dugong','walrus','octopus','squid','cuttlefish','jellyfish','comb_jelly','portuguese_manowar','sea_angel','sea_butterfly','blue_dragon','conch','whelk','nautilus','scallop','oyster','clam','mussel','abalone','limpet','razor_clam') else 'materials_only','form':'existing '+row[-1]+' body plan; belly, tentacles/suckers, shell and soft tissues separated'}
    if family=='paleo':return {'level':'augmented' if key in ('spinosaurus','ouranosaurus','dimetrodon','amargasaurus','stegosaurus','kentrosaurus','velociraptor','deinonychus','microraptor','archaeopteryx','pteranodon','quetzalcoatlus','rhamphorhynchus','dimorphodon','triceratops','styracosaurus','pachyrhinosaurus','protoceratops','tyrannosaurus','allosaurus','carnotaurus','baryonyx') else 'materials_only','form':'existing '+row[-1]+' silhouette; interpretive skin, membrane, plate and horn materials'}
    return {'level':'materials_only','form':'existing '+row[-1]+' structure; substrate/relief or cytoplasm/capsid/appendage materials separated'}

# GPU review refinement: deliberately deep base pigments and clear secondary
# tissue colours. RGB hex values are decoded to linear light by _hex_rgb.
_FISH_ART={
 'shark':('#386886','#DCE9DE','#183F5C'),'hammerhead':('#2A8F9A','#CBE4C8','#1B526E'),
 'sawfish':('#B9A04E','#E9DB9D','#387A75'),'manta':('#233D72','#D7DDD2','#356DA9'),
 'stingray':('#9B7348','#D9BC87','#4C6357'),'swordfish':('#296AA1','#DAE4D5','#14456B'),
 'marlin':('#2057A8','#D2DDD2','#6C4EA7'),'tuna':('#245B9E','#CBDDD9','#E0B447'),
 'salmon':('#658C5C','#D9CBA0','#D77765'),'trout':('#4D9B8A','#DBCE95','#C95772'),
 'pike':('#658841','#DDCE81','#BB923A'),'catfish':('#52658F','#C9CCA4','#9C8AB3'),
 'carp':('#C28D32','#E5C66A','#7C5C28'),'goldfish':('#ED8825','#F3CA69','#C95323'),
 'angelfish':('#D1D4AF','#F0E5BC','#263E4D'),'discus':('#22A9B0','#DBB75C','#E27634'),
 'betta':('#278A9F','#DC5C66','#2F4F92'),'seahorse':('#DBAD36','#F2D073','#8B7132'),
 'pipefish':('#5FAD80','#D7D884','#42775C'),'eel':('#566E4E','#C2C284','#303F38'),
 'moray':('#8C9F29','#D7CA75','#3B6046'),'pufferfish':('#D8BE39','#EEE0A0','#2B8791'),
 'porcupinefish':('#A67B43','#E7CF91','#6E512F'),'sunfish':('#5A8F9C','#C9D9C4','#2D6478'),
 'lionfish':('#A54B3D','#EAD5AA','#634B68'),'anglerfish':('#4B6075','#B7BA84','#E6C548'),
 'flyingfish':('#369DB6','#D2E5CC','#2D608E'),'flatfish':('#94844F','#D6C28A','#5E663E'),
 'triggerfish':('#7DB9A0','#E4BE5E','#2D6684'),'parrotfish':('#249F8D','#D3768D','#315CA4'),
 'clownfish':('#E77D28','#F1DFC0','#263D4B'),'sturgeon':('#4D7D8A','#CED0AE','#8A9E87'),
 'oarfish':('#A8B8B7','#E5D9AF','#C95E55'),'coelacanth':('#426CA5','#A8C6BB','#233F75'),
}
for _k,_p in _FISH_ART.items():COLORS[_k]=_p[0]

def _fan_fin(s,anchor,radius,start,end,tint,stretch=1.,ribs=10):
    a=np.asarray(anchor,float);outline=[]
    for t in np.linspace(start,end,28):outline.append(tuple(a+np.array([math.cos(t)*radius,math.sin(t)*radius*stretch,0])))
    s.fin([anchor,*outline],.75,tint)
    for i in range(0,len(outline),max(1,len(outline)//ribs)):
        p=outline[i];s.rod([tuple(a+np.array([0,0,.8])),(p[0],p[1],p[2]+.8)],.28,tuple(min(1,c*1.35+.015) for c in tint))

def _side_fish(s,L,H,depth,body,belly,fin,eye=1.15,tail=12):
    s.ell((0,0,0),(L,H,depth),body)
    s.ell((L*.1,-H*.3,depth*.55),(L*.68,H*.47,depth*.48),belly)
    s.eye_side(L*.67,H*.25,depth*.81,eye)
    s.fin([(-L*.75,0,0),(-L-tail,H*.8,0),(-L-tail*.72,0,0),(-L-tail,-H*.8,0)],1,fin)
    s.fin([(-L*.2,H*.7,0),(L*.05,H*1.8,0),(L*.35,H*.6,0)],.7,fin)
    s.fin([(-L*.15,-H*.7,0),(-L*.4,-H*1.45,0),(L*.3,-H*.6,0)],.7,fin)
    s.fin([(L*.4,0,depth*.5),(0,-H*.7,depth+5),(-L*.2,0,depth*.5)],.7,fin)
    s.rod([(L*.5,H*.45,depth*.78),(L*.45,-H*.5,depth*.8)],.45,tuple(c*.65 for c in fin))

FISH_REBUILT=set(_FISH_ART)
def fish_redesign(spec,color):
    k=spec.key;s=Sculpture(color);body,belly,fin=map(_hex_rgb,_FISH_ART[k]);ink=_hex_rgb('#263D4B')
    if k in ('hammerhead','sawfish','manta','stingray'):
        if k=='hammerhead':
            s.ell((0,-2,0),(6,21,5),body);s.ell((0,20,1),(20,4,4),body)
            for sign in (-1,1):s.eye_front(sign*18,21,4,1.4)
            s.fin([(-4,8,0),(-20,-3,0),(-5,-4,0)],1,fin);s.fin([(4,8,0),(20,-3,0),(5,-4,0)],1,fin)
            s.fin([(-2,-18,0),(-10,-36,0),(0,-29,0),(6,-37,0),(3,-18,0)],1,fin)
            s.ell((0,14,4),(5,6,1.5),belly)
        elif k=='sawfish':
            s.ell((0,-9,0),(10,17,4),body);s.rod([(0,3,0),(0,35,0)],2,body)
            for sign in (-1,1):
                s.fin([(sign*3,-4,0),(sign*22,-14,0),(sign*6,-18,0)],1,fin)
                for j in range(11):s.rod([(sign*1.8,6+j*2.5,0),(sign*5,6+j*2.5+.5,0)],.6,belly)
                s.eye_front(sign*4,1,3.4,1)
            s.fin([(-2,-23,0),(-9,-38,0),(0,-31,0),(5,-38,0),(3,-23,0)],.8,fin)
        else:
            if k=='manta':
                s.fin([(0,14,0),(-31,8,0),(-17,-10,0),(0,-18,0),(17,-10,0),(31,8,0)],2.7,body)
                s.ell((0,-1,1),(9,17,3),body)
                for sign in (-1,1):s.rod([(sign*5,12,1),(sign*7,20,0),(sign*12,21,0)],1.5,body);s.eye_front(sign*8,12,2.5,1.1)
                s.ell((0,-1,3.2),(7,11,.6),belly)
                s.rod([(0,-16,0),(0,-30,0),(6,-39,0)],.65,fin)
            else:
                s.ell((0,3,0),(21,22,3.5),body)
                s.fin([(-16,17,0),(-27,2,0),(-7,-18,0)],1.3,fin);s.fin([(16,17,0),(27,2,0),(7,-18,0)],1.3,fin)
                s.rod([(0,-16,0),(-5,-30,0),(6,-38,0),(18,-30,0)],.65,fin)
                for sign in (-1,1):s.eye_front(sign*5,13,3.5,1.2)
                for j in range(32):
                    a=j*2.399;rr=17*math.sqrt((j+.5)/32);s.ell((rr*math.cos(a),3+rr*math.sin(a),3.4),(.65,.65,.35),belly)
        return s
    if k in ('goldfish','betta'):
        if k=='goldfish':
            _side_fish(s,12,10,6,body,belly,fin,1.3,tail=3)
            for z in (-2,2):
                _fan_fin(s,(-10,0,z),24,math.pi*.55,math.pi*1.45,body,stretch=.85)
                _fan_fin(s,(-9,-2,z),18,math.pi*.9,math.pi*1.7,belly,stretch=.8)
            _fan_fin(s,(0,5,0),14,.6,2.5,fin,.7)
        else:
            _side_fish(s,12,5,4,body,_hex_rgb('#76C7B2'),fin,1.2,tail=2)
            _fan_fin(s,(-8,0,0),27,math.pi*.45,math.pi*1.55,belly,.92,14)
            _fan_fin(s,(0,2,0),18,.2,2.7,_hex_rgb('#2F8FAF'),.85)
            _fan_fin(s,(0,-2,0),18,3.4,6.1,_hex_rgb('#A73F61'),.85)
        return s
    if k in ('angelfish','discus','sunfish','flatfish','triggerfish'):
        if k=='angelfish':
            s.ell((0,0,0),(12,17,3.3),body)
            s.fin([(-5,-10,0),(-9,-32,0),(10,-7,0)],.7,body);s.fin([(-6,9,0),(-7,32,0),(10,8,0)],.7,body)
            s.fin([(-10,0,0),(-25,10,0),(-25,-10,0)],1,fin)
            for x in (-8,0,8):s.rod([(x,-13,2.9),(x,13,2.9)],1.3,fin)
            for x in (5,9):s.rod([(x,-11,0),(x+3,-34,0)],.4,fin)
            s.eye_side(8,4,3,1.35)
        elif k=='discus':
            s.ell((0,0,0),(23,24,4),body);s.fin([(-20,0,0),(-32,9,0),(-32,-9,0)],.8,fin)
            for j in range(9):
                x=-18+j*4.2;limit=21*math.sqrt(max(.03,1-(x/23)**2))
                s.rod([(x+math.sin(y*.3)*1.2,y,3.6) for y in np.linspace(-limit,limit,23)],.65,fin)
            s.eye_side(15,4,3.8,1.5);s.ell((22,0,0),(3,2,2),belly)
        elif k=='sunfish':
            s.ell((0,0,0),(16,24,7),body);s.ell((1,-2,5),(12,18,3),belly)
            s.fin([(-5,17,0),(-13,41,0),(5,20,0)],1.6,fin);s.fin([(-5,-17,0),(-13,-38,0),(5,-20,0)],1.6,fin)
            s.ell((-16,-1,0),(3,17,4),fin);s.eye_side(10,7,6.4,1.7);s.ell((16,1,0),(2.5,2.5,3),belly)
        elif k=='flatfish':
            s.ell((0,0,0),(28,15,2.8),body)
            for j in range(42):
                a=j*math.tau/42;s.rod([(26*math.cos(a),14*math.sin(a),0),(30*math.cos(a),18*math.sin(a),0)],.6,fin)
            for p in ((16,5,2.8),(19,-1,2.8)):s.eye_front(*p,1.3)
            for j in range(40):
                a=j*2.399;rr=math.sqrt((j+.5)/40);s.ell((rr*24*math.cos(a),rr*11*math.sin(a),2.8),(1.3,.7,.4),belly if j%2 else fin)
        else:
            s.fin([(-16,0,0),(0,24,0),(20,4,0),(12,-15,0),(-6,-19,0)],3.5,body)
            s.fin([(-14,0,0),(-31,11,0),(-29,-10,0)],1,fin)
            s.rod([(3,18,0),(3,33,0)],1,fin);s.ell((21,4,0),(4,2,2),belly);s.eye_side(12,9,3.2,1.3)
            s.rod([(-9,-8,3.7),(7,4,3.7),(12,12,3.7)],2,fin)
            s.rod([(-4,-15,3.7),(11,-1,3.7)],1.2,belly)
        return s
    if k in ('catfish','moray','pufferfish','porcupinefish','anglerfish','trout'):
        if k=='moray':
            s.rod([(-12,-27,0),(-13,-7,0),(-3,12,0),(7,23,0)],7,body)
            s.ell((9,24,0),(12,10,8),body);s.ell((10,17,7),(9,7,1.5),ink)
            for j in range(7):s.cone((4+j*2,23,8),.7,4,belly,angle=math.pi)
            s.eye_front(5,28,7,1.3);s.eye_front(15,28,6,1.3)
            for j in range(24):
                a=j*2.4;s.ell((math.cos(a)*9,math.sin(a)*19+2,6),(.9,.9,.5),fin)
        elif k=='catfish':
            s.ell((0,-14,0),(9,17,6),body);s.ell((0,13,0),(20,12,8),body);s.ell((0,6,7),(13,4,3),belly)
            for sign in (-1,1):
                s.eye_front(sign*11,19,6,1.5)
                for j in range(3):s.rod([(sign*8,8+j,8),(sign*(20+j*3),8-j*5,7),(sign*(28+j*2),-2-j*6,6)],.45,belly)
            s.fin([(-6,-24,0),(-12,-39,0),(0,-34,0),(12,-39,0),(6,-24,0)],1,fin)
        elif k in ('pufferfish','porcupinefish'):
            s.ell((0,0,0),(21,21,16),body);s.ell((0,-7,11),(15,12,7),belly)
            for sign in (-1,1):s.eye_front(sign*9,8,13,2);s.ell((sign*23,-1,0),(7,3,2),fin,angle=sign*.3)
            s.ell((0,0,17),(3.5,2,1),fin)
            if k=='porcupinefish':
                for j in range(62):
                    a=j*2.399;phi=math.acos(1-2*(j+.5)/62);p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
                    s.rod([p*np.array([20,20,15]),p*np.array([28,28,23])],.65,fin)
            else:
                for j in range(25):
                    a=j*2.399;rr=17*math.sqrt((j+.5)/25);s.ell((rr*math.cos(a),rr*math.sin(a),14),(.9,.9,.6),fin)
        elif k=='anglerfish':
            s.ell((0,0,0),(24,22,15),body);s.ell((0,-3,13),(18,16,3),ink);s.ell((0,-9,16),(12,5,1),_hex_rgb('#A96B71'))
            for j in range(18):
                a=j*math.tau/18;p=(17*math.cos(a),-3+15*math.sin(a),16)
                s.rod([p,(p[0]*.65,-3+(p[1]+3)*.65,18)],.7,belly)
            for sign in (-1,1):s.eye_front(sign*15,15,11,1.6)
            s.rod([(0,19,0),(-3,35,0),(12,40,0),(19,31,2)],.7,fin);s.ell((19,30,2),(3,4,3),_hex_rgb('#E7CF47'))
        else:
            s.ell((0,1,0),(19,22,12),body);s.ell((0,-8,9),(16,9,5),belly)
            for sign in (-1,1):s.eye_front(sign*9,11,10,1.6);s.rod([(sign*17,0,0),(sign*28,-9,0)],1.3,fin)
            for j in range(24):
                a=j*2.399;rr=15*math.sqrt((j+.5)/24);s.ell((rr*math.cos(a),3+rr*math.sin(a),11),(.65,.65,.4),ink)
            s.rod([(-16,-1,7),(0,-4,13),(16,-1,7)],1.5,fin)
        return s
    if k in ('seahorse','pipefish','eel','oarfish'):
        if k=='seahorse':
            pts=[(-10,-18,0),(-17,-20,0),(-20,-14,0),(-14,-9,0),(-4,-13,0),(1,-5,0),(-2,9,0),(5,23,0)]
            for j in range(len(pts)-1):s.rod([pts[j],pts[j+1]],1+j*.45,body)
            s.ell((8,24,0),(7,5,4),body);s.ell((17,21,0),(9,2,2),belly);s.eye_side(10,26,3.6,1.4)
            for j in range(13):s.rod([(-3+math.sin(j*.5)*2,-9+j*2.5,3),(3+math.sin(j*.5)*2,-9+j*2.5,3)],.45,fin)
            s.fin([(-3,4,0),(-14,13,0),(-8,-4,0)],.8,fin)
            for j in range(4):s.cone((4+j*2,27,0),.8,4,fin)
        elif k=='pipefish':
            s.rod([(-7,-34,0),(-2,-4,0),(0,24,0)],1.8,body);s.ell((1,25,0),(4,3,3));s.rod([(3,25,0),(19,25,0)],1,belly);s.eye_side(1,26,2.7,1)
            s.fin([(-1,4,0),(-8,8,0),(-6,-3,0)],.4,fin)
        else:
            pts=[(math.sin(j*.25)*17,j*1.6-32,math.sin(j*.13)*2) for j in range(41)]
            for j in range(40):s.rod([pts[j],pts[j+1]],(2.5 if k=='eel' else 1.7)*(.35+.65*min(1,j/8)),body)
            s.ell(pts[-1],(4,3,3),body);s.eye_front(pts[-1][0]+1,pts[-1][1]+1,3,1)
            for j in range(0,40,2):
                p=pts[j];s.fin([p,pts[min(j+2,40)],(p[0]-5,p[1]+2,p[2])],.5,fin)
        return s
    if k in ('lionfish','flyingfish'):
        if k=='lionfish':
            _side_fish(s,15,9,5,body,belly,fin,1.3,8)
            for j in range(13):
                a=.2+j*math.pi*.85/12;p=(-5+math.cos(a)*30,math.sin(a)*30,0)
                s.rod([(-2,0,0),p],.8,body);s.rod([(-2,0,1),(p[0]*.7,p[1]*.7,1)],.3,belly)
            _fan_fin(s,(3,-2,5),23,3.5,6.4,fin,.65)
            for x in (-9,-3,3,9):s.rod([(x,-6,4),(x,7,4)],1,belly)
        else:
            s.ell((0,0,0),(5,25,4),body);s.eye_front(-2,18,3.3,1.1);s.eye_front(2,18,3.3,1.1)
            for sign in (-1,1):
                s.fin([(sign*3,12,0),(sign*32,8,0),(sign*29,-10,0),(sign*3,-5,0)],1,fin)
                for j in range(7):s.rod([(sign*3,10-j*2,1),(sign*30,7-j*2.5,1)],.3,belly)
            s.fin([(-3,-21,0),(-10,-39,0),(0,-29,0),(6,-36,0),(3,-21,0)],.8,fin)
        return s
    # The remaining named fish retain side profiles, but each has a different
    # body proportion, anatomical fin plan and strongly separated tissue colours.
    shapes={'shark':(28,9,6),'swordfish':(24,7,5),'marlin':(22,8,5),'tuna':(27,11,7),
      'salmon':(24,9,6),'pike':(32,5,4),'carp':(19,14,7),'parrotfish':(22,13,7),
      'clownfish':(19,11,6),'sturgeon':(30,6,5),'coelacanth':(23,13,8)}
    L,H,D=shapes[k];_side_fish(s,L,H,D,body,belly,fin,1.3,12 if k not in ('carp','clownfish') else 7)
    if k=='shark':
        s.ell((L*.8,-H*.23,D*.55),(7,2,1),ink)
        for j in range(7):s.cone((L*.55+j*1.2,-1,D*.8),.5,2.4,belly,angle=math.pi)
        s.parts=_transform(s.parts,angle=.26)
    if k in ('swordfish','marlin'):
        s.rod([(L*.8,1,0),(L+25,4,0)],1 if k=='swordfish' else 1.5,body)
        if k=='marlin':
            s.fin([(-L*.5,H*.7,0),(-L*.3,26,0),(8,28,0),(L*.6,H*.4,0)],1,fin)
            s.parts=_transform(s.parts,angle=.57)
        else:s.parts=_transform(s.parts,angle=-.18)
    if k=='tuna':
        for j in range(6):
            x=-L*.7+j*3
            for sign in (-1,1):s.fin([(x,sign*H*.45,0),(x-2,sign*(H*.45+3),0),(x+2,sign*H*.45,0)],.5,fin)
    if k in ('carp','parrotfish','coelacanth'):
        for j in range(42):
            x=-L*.65+(j%7)*L*.2;y=(j//7-2.5)*H*.25;z=D*math.sqrt(max(.1,1-(x/L)**2-(y/H)**2))
            s.ell((x,y,z),(1.7,1.3,.35),belly if k=='carp' else fin)
        if k=='parrotfish':s.ell((L,0,0),(4,4,4),_hex_rgb('#D0D3AF'))
        if k=='carp':s.parts=_transform(s.parts,angle=.32)
    if k=='salmon':s.rod([(-L*.6,0,D*.85),(L*.7,0,D*.85)],1.2,fin);s.ell((L*.95,-H*.2,0),(6,1.5,2),body)
    if k=='pike':
        s.ell((L*.9,0,0),(12,2,3),body)
        for j in range(18):s.ell((-22+(j%9)*5,(j//9-.5)*3,3.7),(.7,1.4,.4),belly)
    if k=='clownfish':
        for x in (-12,0,12):
            z=D*math.sqrt(max(.1,1-(x/L)**2));pts=[(x,-H*.76,z*.7),(x,0,z),(x,H*.77,z*.7)]
            s.rod(pts,2.1,fin);s.rod([(a,b,c+.5) for a,b,c in pts],1.4,belly)
    if k=='sturgeon':
        for j in range(13):s.cone((-L*.7+j*3,H*.8,0),1,3,belly)
    return s

_MARINE_ART={
 'blue_whale':('#285E97','#9EC9CD','#173A68'),'humpback':('#354D68','#D3DED3','#6A9BA6'),
 'sperm_whale':('#586074','#B5C5B6','#334251'),'orca':('#172B3A','#EEE5CE','#214E72'),
 'dolphin':('#25949B','#B4D9C5','#1D5A7D'),'narwhal':('#718BA0','#CCD8C5','#3D566D'),
 'beluga':('#B7DCD6','#E4E7CE','#729FA8'),'walrus':('#986547','#E2C893','#604435'),
 'seal':('#638794','#C0D1B7','#385D70'),'sea_lion':('#956839','#D1AE75','#58482E'),
 'manatee':('#6C947E','#C8D2AA','#417064'),'dugong':('#589C8B','#B8D4AF','#366F6C'),
 'octopus':('#93529D','#DC8F95','#5D3B87'),'squid':('#CC674A','#E7BC86','#833A48'),
 'cuttlefish':('#408F84','#DDCD91','#254F66'),'nautilus':('#C68E49','#E8D3A1','#85543B'),
 'jellyfish':('#627CC1','#B7CADD','#9D71BB'),'starfish':('#D66E53','#E7AB77','#99484E'),
 'brittle_star':('#755796','#BB96B6','#433A6F'),'sea_urchin':('#485D9C','#78ABB4','#292F65'),
 'sand_dollar':('#C7B67A','#E2D5A3','#8F8151'),'sea_cucumber':('#648A4C','#BFC486','#3D633E'),
 'crab':('#D2633F','#EBC28A','#9F3E34'),'lobster':('#346F98','#C7B783','#183F69'),
 'shrimp':('#D48A7D','#E8CBA9','#8F5C69'),'hermit_crab':('#C16A42','#DCB578','#445F91'),
 'horseshoe_crab':('#80714B','#B7B383','#4A5E59'),'scallop':('#CB7B8C','#E4B39E','#934E72'),
 'clam':('#AFAE8B','#DDCCA7','#6E8178'),'mussel':('#2E5088','#92B9BA','#503D75'),
}
for _k,_p in _MARINE_ART.items():COLORS[_k]=_p[0];MARINE_PALETTES[_k]=_p
MARINE_REDESIGNED=set(_MARINE_ART)

def marine_redesign(spec,color,base_parts):
    k=spec.key;s=Sculpture(color);body,light,accent=map(_hex_rgb,_MARINE_ART[k])
    if k in ('orca','dolphin','beluga','walrus','seal','sea_lion','manatee'):
        s=marine_portrait(spec,color)
        # Source reconstruction already has a unique composition; strengthen its
        # small secondary tissues without flooding the entire animal in white.
        converted=[]
        for (v,ix),t,m,r in s.parts:
            t=np.array(t,float)
            if np.allclose(t,color,atol=.01):t=body
            elif t.mean()>.55 and not(k in ('orca','beluga') and t.min()>.65):t=light
            converted.append(((v,ix),tuple(t),m,.40))
        s.parts=converted;return s
    if k=='blue_whale':
        s.rod([(-26,-3,0),(-11,7,0),(9,9,0),(26,3,0)],8,body)
        s.ell((26,2,0),(12,9,8),body);s.eye_side(29,5,7.3,1.3)
        s.ell((17,-2,5),(18,4,4),light)
        for j in range(7):s.rod([(7+j*3,-3,7),(8+j*3,2,7.4)],.45,accent)
        for sign in (-1,1):s.fin([(-2,2,sign*4),(7,-12,sign*12),(10,0,sign*4)],1,accent)
        s.fin([(-24,-2,0),(-38,9,0),(-31,-3,0),(-38,-12,0)],1.6,body)
        return s
    if k=='humpback':
        s.ell((0,0,0),(11,27,9),body);s.ell((0,5,7),(8,23,3),light);s.ell((0,24,0),(10,9,9),body)
        for sign in (-1,1):
            s.rod([(sign*7,8,0),(sign*19,2,0),(sign*32,-13,0)],3,light)
            s.eye_front(sign*6,26,7.4,1.3)
            for j in range(7):s.ell((sign*(j%3*2+2),21+j*1.5,8),(.7,.7,.5),accent)
        s.fin([(-2,-22,0),(-17,-34,0),(0,-29,0),(17,-34,0),(2,-22,0)],1.4,body)
        return s
    if k=='sperm_whale':
        s.add(_transformed(box((29,23,20),5,5),(12,4,0)),body)
        s.rod([(5,1,0),(-15,-3,0),(-27,-15,0)],7,body)
        s.rod([(25,-7,7),(1,-8,7),(-7,-6,6)],1,light);s.eye_side(4,3,9,1.2)
        s.fin([(-24,-12,0),(-39,-10,0),(-29,-20,0),(-20,-29,0)],1.5,accent)
        s.fin([(-2,-2,6),(-8,-14,15),(3,-7,7)],1.2,light)
        return s
    if k in ('narwhal','dugong'):
        s.ell((0,-6,0),(12,24,9),body);s.ell((0,15,0),(11,10,9),body)
        for sign in (-1,1):
            s.eye_front(sign*5,17,7.7,1.3);s.ell((sign*17,0,0),(10,3,2),accent,angle=sign*.5)
        s.ell((0,4,7),(8,16,2),light)
        s.fin([(-2,-25,0),(-17,-35,0),(0,-30,0),(17,-35,0),(2,-25,0)],1.7,accent)
        if k=='narwhal':
            s.rod([(1,18,8),(23,42,8)],1.3,light)
            for j in range(12):s.ell((2+j*1.7,19+j*1.8,8),(1.3,.5,1.3),accent)
            for j in range(30):
                a=j*2.399;s.ell((math.cos(a)*9,math.sin(a)*20,7),(.7,.7,.4),accent)
        else:
            s.ell((0,10,8),(9,5,5),light)
            for sign in (-1,1):s.rod([(sign*5,10,12),(sign*10,8,15)],.3,accent)
        return s
    if k in ('octopus','squid','cuttlefish'):
        if k=='octopus':
            s.ell((0,14,0),(15,18,12),body)
            for sign in (-1,1):s.eye_front(sign*8,13,10,1.8)
            for j in range(8):
                a=j*math.tau/8
                pts=[(math.cos(a)*7,-1,math.sin(a)*4),(math.cos(a)*23,-16,math.sin(a)*10),(math.cos(a+.35)*31,-21,math.sin(a+.35)*11),(math.cos(a+.6)*30,-10,math.sin(a+.6)*10)]
                for t in range(3):s.rod([pts[t],pts[t+1]],3-t*.7,body if j%2 else accent)
                for t in range(4):
                    p=np.array(pts[1])*(1-t/4)+np.array(pts[2])*(t/4);s.ell(p+np.array([0,1.5,2]),(1.5,.8,1),light)
        elif k=='squid':
            s.add(lathe([(0,40),(5,31),(10,12),(7,0),(0,-3)],32),body)
            for sign in (-1,1):
                s.fin([(sign*4,32,0),(sign*20,17,0),(sign*8,6,0)],1,accent)
                s.eye_front(sign*5,-1,5,1.4)
            for j in range(8):
                x=(j-3.5)*1.7;s.rod([(x,-4,0),(x*2,-19,0),(x*1.7+math.sin(j)*5,-27,2)],1.1,light)
            for sign in (-1,1):
                s.rod([(sign*3,-4,0),(sign*14,-26,0),(sign*25,-39,0)],.8,accent);s.ell((sign*25,-39,0),(3,5,2),body)
        else:
            s.ell((0,8,0),(17,26,6),body);s.ell((0,-13,0),(13,7,6),light)
            for sign in (-1,1):
                s.eye_front(sign*9,-12,5,1.6)
                for j in range(25):
                    y=-13+j*1.8;x=sign*(17+math.sin(j*.8)*2);s.ell((x,y,0),(3.2,2,1.3),accent)
            for j in range(14):s.rod([(-12,-10+j*3.1,5.3),(0,-8+j*3.1,6),(12,-10+j*3.1,5.3)],.55,light)
            for j in range(8):s.rod([((j-3.5)*2,-15,0),((j-3.5)*3,-27,0),((j-3.5)*2,-30,1)],1.1,body)
        return s
    if k=='nautilus':
        for (v,ix),t,m,r in base_parts:
            span=np.ptp(v[:,:3],axis=0);p=(v[:,:3].min(0)+v[:,:3].max(0))*.5
            tint=body if max(span)>12 else (light if p[1]>0 else accent)
            if max(t)<.3:tint=_hex_rgb('#253A42')
            s.parts.append(((v.copy(),ix.copy()),tint,m,.38))
        return s
    if k=='jellyfish':
        s.add(lathe([(0,12),(9,11),(17,6),(22,-3),(20,-6),(10,-1),(0,0)],40),body)
        for j in range(22):
            a=j*math.tau/22;x=19*math.cos(a);z=19*math.sin(a)
            s.rod([(x,-5,z),(x+math.sin(j)*3,-22,z),(x+math.cos(j)*5,-40-j%4,z)],.45,accent)
        for j in range(4):s.rod([((j-1.5)*5,-2,0),((j-1.5)*8,-18,0),((j-1.5)*5,-34,2)],2,light)
        return s
    if k in ('starfish','brittle_star','sea_urchin','sand_dollar','sea_cucumber'):
        if k in ('starfish','brittle_star'):
            s.ell((0,0,0),(8 if k=='starfish' else 5,8 if k=='starfish' else 5,3),body)
            for j in range(5):
                a=j*math.tau/5+math.pi/2
                if k=='starfish':
                    p=(27*math.cos(a),27*math.sin(a),0)
                    s.fin([(-5*math.sin(a),5*math.cos(a),0),p,(5*math.sin(a),-5*math.cos(a),0)],3,body)
                    s.rod([(0,0,2),(p[0]*.65,p[1]*.65,2)],2,body)
                    for t in range(6):s.ell(((t+1)*3.7*math.cos(a),(t+1)*3.7*math.sin(a),3),(.7,.7,.4),light)
                else:
                    pts=[((4+i*1.1)*math.cos(a+math.sin(i*.25)*.12),(4+i*1.1)*math.sin(a+math.sin(i*.25)*.12),0) for i in range(24)]
                    s.rod(pts,.9,body)
                    for i in range(1,24,2):s.ell(pts[i],(1.3,1.3,.7),light)
        elif k=='sea_urchin':
            s.ell((0,0,0),(14,14,13),body)
            for j in range(110):
                a=j*2.399;phi=math.acos(1-2*(j+.5)/110);p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
                s.rod([p*13,p*(25+(j%3)*2)],.6,accent if j%3 else light)
        elif k=='sand_dollar':
            s.ell((0,0,0),(24,25,2.4),body)
            for j in range(5):
                a=j*math.tau/5
                for sign in (-1,1):
                    pts=[]
                    for t in np.linspace(0,math.pi,22):
                        rr=11*(1-math.cos(t));side=sign*math.sin(t)*3
                        pts.append((rr*math.cos(a)-side*math.sin(a),rr*math.sin(a)+side*math.cos(a),2.4))
                    s.rod(pts,.45,accent)
            ring=C.ring;ring(s,(0,0,0),23,24,.6,tint=light)
        else:
            pts=[(-24,-4,0),(-12,5,0),(0,7,0),(13,1,0),(23,-8,0)]
            s.rod(pts,7,body)
            for j in range(44):
                x=-23+(j%11)*4.2;y=math.sin((x+23)/46*math.pi)*8+(j//11-1.5)*2
                s.ell((x,y,6),(1,1,.8),accent)
            for j in range(12):
                a=j*math.tau/12;s.rod([(23,-7,0),(28,-5+math.cos(a)*5,math.sin(a)*5)],.7,light)
        return s
    if k in ('crab','lobster','shrimp','hermit_crab','horseshoe_crab'):
        if k=='horseshoe_crab':
            s.ell((0,8,0),(22,20,7),body);s.ell((0,-12,0),(13,11,5),body);s.rod([(0,-20,0),(0,-45,0)],1.3,accent)
            for sign in (-1,1):
                for j in range(5):s.rod([(sign*8,-8+j*4,0),(sign*20,-15+j*4,1)],1,accent)
                s.eye_front(sign*10,13,6,1)
            C.ring(s,(0,8,0),21,19,.9,tint=light)
            return s
        if k=='crab':
            s.ell((0,0,0),(18,11,7),body)
            for sign in (-1,1):
                for j in range(4):s.rod([(sign*13,3-j*4,0),(sign*25,6-j*7,0),(sign*29,-1-j*7,1)],1.1,accent)
                s.rod([(sign*12,7,0),(sign*25,17,0)],1.7,body);s.ell((sign*27,22,0),(6,8,3),body)
                s.rod([(sign*27,22,0),(sign*34,30,0)],1.5,body);s.rod([(sign*27,22,0),(sign*23,32,0)],1.5,light)
                s.rod([(sign*7,8,0),(sign*8,16,0)],1,accent);s.eye_front(sign*8,17,1.5,1.2)
        elif k=='lobster':
            s.ell((0,5,0),(9,15,6),body)
            for j in range(8):s.ell((0,-10-j*3.6,0),(8-j*.55,2.6,5-j*.3),body);s.rod([(-6+j*.4,-10-j*3.6,3),(6-j*.4,-10-j*3.6,3)],.4,light)
            for sign in (-1,1):
                for j in range(5):s.rod([(sign*7,10-j*4,0),(sign*18,10-j*6,1)],.8,accent)
                s.rod([(sign*7,13,0),(sign*18,24,0)],2,body);s.ell((sign*21,31,0),(7,10,3),body)
                s.rod([(sign*21,31,0),(sign*28,41,0)],1.8,body);s.rod([(sign*21,31,0),(sign*18,42,0)],1.6,light)
                s.rod([(sign*3,18,0),(sign*10,41,0),(sign*18,48,0)],.4,light)
            s.fin([(-3,-33,0),(-15,-42,0),(0,-39,0),(15,-42,0),(3,-33,0)],1.1,accent)
        elif k=='shrimp':
            pts=[(-19,-12,0),(-20,1,0),(-9,13,0),(5,17,0),(20,12,0)]
            for j in range(4):s.rod([pts[j],pts[j+1]],4+j*.5,body)
            for j in range(10):s.ell((-18+j*3,7+math.sin(j*.3)*8,4),(1,3,.6),light)
            s.eye_side(20,15,4.5,1.3)
            for j in range(7):s.rod([(j*4-7,8,0),(j*4-14,-8,0),(j*4-11,-12,0)],.7,accent)
            for sign in (-1,1):s.rod([(23,12,0),(32,24,sign*4),(22,34,sign*7)],.35,light)
            s.fin([(-19,-9,0),(-33,-17,0),(-20,-19,0),(-9,-22,0)],1,accent)
        else:
            s.ell((-3,5,0),(17,18,10),accent)
            pts=[((2+j*.28)*math.cos(j*.22)-3,5+(2+j*.28)*math.sin(j*.22),8) for j in range(55)]
            s.rod(pts,1.4,light);s.ell((13,-9,4),(9,6,6),body)
            for sign in (-1,1):
                s.rod([(13,-8,sign*3),(sign*17,-17,sign*6)],1.2,body);s.ell((sign*19,-17,sign*6),(4,3,2),body)
            s.eye_front(12,-3,9,1.1);s.eye_front(18,-3,8,1.1)
        return s
    if k in ('scallop','clam','mussel'):
        if k=='scallop':
            edge=[(25*math.cos(a),-12+29*math.sin(a),0) for a in np.linspace(0,math.pi,42)]
            s.fin([(0,-24,0),*edge],3,body)
            for j in range(19):
                a=j*math.pi/18;s.rod([(0,-23,3),(24*math.cos(a),-12+28*math.sin(a),3)],.8,light if j%2 else accent)
            s.fin([(-8,-19,0),(-15,-26,0),(15,-26,0),(8,-19,0)],2,body)
        elif k=='clam':
            s.ell((0,4,-3),(24,19,5),body);s.ell((0,-8,1),(23,14,4),body)
            s.ell((0,-2,4),(18,6,2),accent);s.ell((0,-5,6),(14,3,2),light)
            for j in range(14):
                a=j*math.pi/13;s.rod([(0,-12,1),(21*math.cos(a),4+16*math.sin(a),1)],.5,light)
        else:
            s.ell((0,0,0),(13,29,7),body,angle=-.23);s.ell((1,-4,4),(10,22,3),accent,angle=-.23)
            s.rod([(-2,-25,6),(7,-5,7),(5,17,5)],1.2,light)
            for j in range(9):s.rod([(-8+j*.8,-21+j*2,5),(6,15+j*.4,5)],.35,light)
        return s
    return s


# Second actual-GPU review: separate composition and anatomy, not six round torsos.
MARINE_MAMMAL_COMPOSITIONS={
 'beluga':'curving three-quarter swimming whole body, high melon forehead, small beak, no dorsal fin, broad flukes',
 'walrus':'large side cheek and broad whisker pad portrait, two long ivory tusks with uneven viewing depth; no round torso',
 'seal':'long reclining body, tucked foreflipper, rear flippers, long lateral whiskers and spotted skin',
 'sea_lion':'alert seated S-neck and deep chest, weight-bearing long foreflippers, visible ear flaps and raised muzzle',
 'manatee':'large bifid muzzle and lip portrait, nostrils, bristle pads, eye folds and layered neck wrinkles',
 'dugong':'horizontal swimming body, downturned muscular muzzle, small pectoral flippers and wide crescent flukes',
}
def marine_mammal_composition(spec,color):
    k=spec.key;s=Sculpture(color)
    pale=_hex_rgb('#D9E1D3');ink=_hex_rgb('#263F46');ivory=_hex_rgb('#F0DBAA')
    if k=='beluga':
        # Back arches diagonally into a slim caudal peduncle: an entire swimming whale.
        _variable_rod(s,[(-30,-18,-1),(-20,-17,0),(-8,-9,1),(1,6,0),(8,17,0)],[2.0,4.0,8.0,10.0,8.0])
        s.ell((9,19,0),(10,11,8),pale);s.ell((15,15,5),(9,4,5),_hex_rgb('#A9C4C2'))
        s.ell((18,12,6),(6,2.3,3),pale);s.eye_side(15,20,7.3,1.0)
        s.rod([(15,11,9),(20,10.5,9),(24,11.5,8)],.35,ink)
        s.fin([(-29,-17,0),(-41,-9,1),(-37,-20,1),(-29,-23,0),(-22,-27,0),(-20,-20,1)],1.6,color)
        s.fin([(-1,3,5),(-14,-7,9),(-9,4,7),(1,9,5)],1.5,_hex_rgb('#91B9BD'))
        s.fin([(6,4,-5),(15,-3,-9),(11,9,-6)],1.2,_hex_rgb('#91B9BD'))
        s.ell((6,27,2),(2.2,.6,1.1),ink)
    elif k=='walrus':
        # Enlarged side face, cheek and jowl rather than a front-facing toy body.
        s.ell((-5,6,-2),(22,25,15),_hex_rgb('#9B592F'),angle=.18)
        s.ell((7,-2,9),(17,15,10),_hex_rgb('#B57C42'),angle=-.23)
        s.ell((16,-4,14),(13,7,7),_hex_rgb('#D2A868'))
        s.ell((21,0,16),(4,2.7,2),ink);s.eye_side(5,17,12.8,1.7)
        _variable_rod(s,[(12,-8,18),(12,-20,20),(9,-34,19)],[2.8,2.1,.5],ivory)
        _variable_rod(s,[(22,-8,10),(23,-18,13),(22,-30,13)],[2.4,1.8,.4],_hex_rgb('#CABB91'))
        for j in range(11):
            y=-1-j*.8;s.rod([(15,y,20),(29+j*.7,y-3,22),(35+j*.45,y-8,20)],.24,ivory)
        for j in range(5):s.rod([(-20,5+j*3,8),(-15,4+j*3,12),(-9,4+j*3,13)],.3,_hex_rgb('#724429'))
        s.ell((-21,11,0),(2,3,2),_hex_rgb('#724429'))
    elif k=='seal':
        # Relaxed long body resting sideways. Short front flipper lies over the belly.
        s.ell((-5,-8,0),(29,12,10),_hex_rgb('#497B8A'),angle=.08)
        s.ell((20,0,0),(11,10,8),_hex_rgb('#6C9B9C'),angle=.26)
        s.ell((25,-3,6),(7,4,4),pale);s.ell((28,-1,9),(2,1.5,1.4),ink)
        s.eye_side(24,5,6.7,1.45)
        s.fin([(-31,-8,0),(-43,-4,0),(-40,-13,0),(-32,-14,0)],1.6,_hex_rgb('#375566'))
        s.fin([(-31,-10,0),(-42,-18,2),(-30,-17,3)],1.3,_hex_rgb('#456E7A'))
        s.fin([(11,-6,8),(-2,-14,13),(11,-14,10),(17,-8,6)],1.9,_hex_rgb('#345D70'))
        for sign in (-1,1):
            for j in range(7):s.rod([(25,-4+j*.5,9),(34+j*.7,-7+j*.85,sign*2+11)],.20,ivory)
        for j in range(30):
            a=j*2.399;x=-23+(j%10)*4.2;y=-8+math.sin(a)*6
            s.ell((x,y,8.5),(.8+j%3*.3,.65,.25),_hex_rgb('#284C60'))
    elif k=='sea_lion':
        # A deep tapering chest and arched neck carry the raised head.
        _variable_rod(s,[(-9,-19,0),(-4,-10,0),(0,3,0),(3,15,0),(11,24,0)],[13,14,9,5.5,5])
        s.ell((14,26,0),(7,6,5),_hex_rgb('#795124'),angle=.18)
        s.ell((21,27,3),(8,3.2,3.5),_hex_rgb('#B68542'),angle=.15)
        s.ell((26,29,5),(2,1.3,1.2),ink);s.eye_side(16,29,4.3,1.15)
        s.ell((8,28,-1),(1.4,2.7,1.4),_hex_rgb('#523D22'),angle=-.3)
        for sign in (-1,1):
            s.fin([(sign*4,-2,sign*4),(sign*23,-23,sign*5),(sign*26,-25,sign*3),(sign*11,-20,sign*2)],2.1,_hex_rgb('#5E4429'))
        s.fin([(-17,-22,-2),(-29,-25,-2),(-23,-30,-1),(-7,-26,0)],1.5,_hex_rgb('#62492C'))
        s.fin([(-8,-24,0),(4,-30,0),(11,-26,1),(0,-22,2)],1.5,_hex_rgb('#62492C'))
        for j in range(4):s.rod([(17,24+j*.5,6),(28,22+j*.9,8)],.18,ivory)
    elif k=='manatee':
        # Head study: independently lobed prehensile lips dominate, with no torso stamp.
        base=_hex_rgb('#427A68');lip=_hex_rgb('#9AAA76');fold=_hex_rgb('#254D48')
        s.ell((0,8,-4),(23,23,15),base)
        s.ell((-11,-4,10),(14,12,10),lip,angle=-.18);s.ell((11,-4,10),(14,12,10),lip,angle=.18)
        s.ell((0,-15,6),(18,7,8),_hex_rgb('#6E9268'))
        for sign in (-1,1):
            s.eye_front(sign*19,13,6,1.6)
            s.ell((sign*6,6,18),(2.8,1.3,1),fold,angle=sign*.2)
            s.rod([(sign*19,18,3),(sign*22,15,5),(sign*22,10,5)],.55,fold)
            for j in range(11):
                a=j*2.4;x=sign*(8+3*math.cos(a));y=-5+6*math.sin(a)
                s.ell((x,y,19),(.38,.4,.25),fold)
                if j%2==0:s.rod([(x,y,19),(x+sign*4,y-1,22)],.18,ivory)
        s.rod([(0,-13,20),(0,-5,21),(0,1,20)],.55,fold)
        for j in range(4):
            y=-20-j*2.8;s.rod([(-17+j,y,0),(0,y-2,8),(17-j,y,0)],.7,fold)
    elif k=='dugong':
        # Clear horizontal sirenian, with a downturned muzzle and crescent flukes.
        back=_hex_rgb('#368D88');belly=_hex_rgb('#AAC49A')
        _variable_rod(s,[(-29,-2,0),(-17,0,0),(0,3,0),(16,5,0)],[2.5,6.2,11,8.5],back)
        s.ell((19,5,0),(11,8,7),back);s.ell((26,0,3),(7,7,5),belly,angle=.40)
        s.ell((29,-5,5),(5,3,3),_hex_rgb('#7B9C73'));s.eye_side(24,9,5.5,1.15)
        s.ell((31,-4,7),(1.7,1.0,1),ink)
        s.ell((4,-2,7),(14,4,2),belly,angle=.12)
        s.fin([(-29,-1,0),(-43,11,0),(-41,0,1),(-34,-5,0),(-43,-12,0),(-28,-6,0)],1.7,_hex_rgb('#236862'))
        s.fin([(13,1,5),(3,-13,10),(14,-8,8),(18,1,4)],1.7,_hex_rgb('#235F60'))
        s.fin([(11,0,-5),(17,-8,-8),(21,-4,-6)],1.4,_hex_rgb('#235F60'))
        for j in range(4):s.rod([(25,-4-j*.6,7),(34,-7-j,8)],.18,ivory)
    return s


def _variable_rod(s,points,radii,tint=None):
    # Closed tapered ring loft with interpolated cross sections and finite normals.
    p=np.asarray(points,float);samples=[];rr=[]
    for j in range(len(p)-1):
        for t in np.linspace(0,1,7,endpoint=False):
            samples.append(p[j]*(1-t)+p[j+1]*t);rr.append(radii[j]*(1-t)+radii[j+1]*t)
    samples.append(p[-1]);rr.append(radii[-1]);p=np.asarray(samples);verts=[];ix=[];sides=16
    for j,pt in enumerate(p):
        tangent=p[min(j+1,len(p)-1)]-p[max(j-1,0)];tangent/=np.linalg.norm(tangent)
        ref=np.array([0.,0.,1.]) if abs(tangent[2])<.9 else np.array([0.,1.,0.])
        u=np.cross(tangent,ref);u/=np.linalg.norm(u);v=np.cross(tangent,u)
        for q in range(sides):
            aa=2*math.pi*q/sides;n=u*math.cos(aa)+v*math.sin(aa);verts.append((*list(pt+n*rr[j]),*list(n)))
    for j in range(len(p)-1):
        for q in range(sides):
            x=j*sides+q;y=j*sides+(q+1)%sides;ix.extend((x,y,y+sides,x,y+sides,x+sides))
    for endpoint,normal in ((0,(p[0]-p[1])),(len(p)-1,(p[-1]-p[-2]))):
        normal=normal/np.linalg.norm(normal);center=len(verts);verts.append((*list(p[endpoint]),*list(normal)))
        for q in range(sides):ix.extend((center,endpoint*sides+q,endpoint*sides+(q+1)%sides))
    s.add((np.asarray(verts,dtype='f4'),np.asarray(ix,dtype='u4')),tint)


FUNGI_REBUILT_V3={
 'chanterelle':'trumpet cap with wavy rim, decurrent blunt ridges and forked stipe',
 'puffball':'single pear-shaped warty puffball, torn apical pore and short sterile base',
 'earthstar':'thick split star rays around raised spore sac and central pore',
 'lions_mane':'pendulous ivory toothed cascade attached to an offset tree stub',
 'coral_fungus':'dichotomous many-forked upright coral fruiting body',
 'turkey_tail':'overlapping semicircular shelves with concentric fertile bands',
 'wood_ear':'folded translucent ear lobes with raised rolled margins',
 'reishi':'single kidney-shaped lacquered bracket on lateral stipe, concentric growth zones',
 'bird_nest_fungus':'three open splash cups containing individual lentil peridioles',
 'cup_fungus':'wide asymmetrical open cup with contrasting inner hymenium',
 'cauliflower_fungus':'ribbon-like folded fronds forming a dense cauliflower crown',
 'beefsteak_fungus':'tongue-shaped red fleshy bracket with white granular pores below',
 'dryads_saddle':'wide scaly saddle cap on dark lateral stalk, ochre mosaic scales',
 'chicken_of_woods':'tiered undulating orange shelves with sulphur yellow margins',
 'artist_conk':'thick woody hoof bracket with broad white undersurface and brown crust',
 'birch_polypore':'smooth pale kidney bracket attached directly to birch stub',
 'jelly_tooth':'gelatinous tongue cap with distinct hanging underside teeth',
 'hedgehog_mushroom':'irregular cream cap over a stout off-centre stipe with dense teeth',
 'split_gill':'small hairy fan cluster with radially split gill blades',
 'cordyceps':'orange club stalks emerging from a recognisable segmented insect host',
 'slippery_jack':'glossy convex brown cap, yellow pore layer and conspicuous stalk ring',
 'porcini':'bulbous reticulated stem beneath a broad chestnut cushion cap',
 'birch_bolete':'slender scabrous stem beneath a compact brown dome cap',
 'lattice_stinkhorn':'hollow red cage formed by joined polygonal ribs emerging from an egg',
 'octopus_stinkhorn':'spread red split arms with dark fertile strips and pale ruptured egg',
 'candlesnuff':'forked flattened black stalks tipped with white powder',
 'dead_mans_fingers':'thick irregular black club group with pale rounded growing tips',
}
_FUNGAL_STRONG={'chanterelle':'D79725','puffball':'D8BF85','earthstar':'9C7649','lions_mane':'E0CA8E','coral_fungus':'D79B43','turkey_tail':'6E453B','wood_ear':'8D493C','reishi':'A03824','bird_nest_fungus':'9D7B42','cup_fungus':'BD5B37','cauliflower_fungus':'D9B966','beefsteak_fungus':'AF293D','dryads_saddle':'AA752D','chicken_of_woods':'E58524','artist_conk':'6C4930','birch_polypore':'C1AC84','jelly_tooth':'AE9C75','hedgehog_mushroom':'DBB967','split_gill':'B99572','cordyceps':'DB7323','slippery_jack':'975422','porcini':'875033','birch_bolete':'906036','lattice_stinkhorn':'CE3545','octopus_stinkhorn':'CE4142','candlesnuff':'303C45','dead_mans_fingers':'344552'}
for _k,_v in _FUNGAL_STRONG.items():COLORS[_k]='#'+_v

def _cup(s,center,r,h,tint,inside):
    profile=[(.1,0),(r*.55,h*.04),(r*.9,h*.45),(r,h),(r*.86,h*.96),(r*.73,h*.46),(r*.34,h*.25),(.1,h*.24)]
    s.add(_transformed(lathe(profile,36),center),tint)
    # Inner fertile disk is recessed far below the open rim.
    s.ell((center[0],center[1]+h*.25,center[2]),(r*.60,.7,r*.60),inside)

def _growth_ring(s,center,r,yr,tint,width=.65,arc=2*math.pi):
    pts=[(center[0]+math.cos(a)*r,center[1]+math.sin(a)*yr,center[2]) for a in np.linspace(0,arc,50)]
    s.rod(pts,width,tint)

def fungal_composition(spec,color):
    k=spec.key;s=Sculpture(color);iv=_hex_rgb('#E8D4A0');deep=_hex_rgb('#493B2A');gold=_hex_rgb('#EAB936')
    if k=='chanterelle':
        s.rod([(-3,-27,0),(-2,-12,0),(2,0,0)],4.3,gold)
        # A rippled, trumpet-shaped annulus; continuous angular sectors.
        n=36
        for j in range(n):
            a=2*math.pi*j/n;b=2*math.pi*(j+1)/n
            r1=22+2*math.sin(a*7);r2=22+2*math.sin(b*7)
            s.fin([(math.cos(a)*5,0,math.sin(a)*5),(math.cos(a)*r1,13+math.sin(a*7)*2,math.sin(a)*r1),(math.cos(b)*r2,13+math.sin(b*7)*2,math.sin(b)*r2),(math.cos(b)*5,0,math.sin(b)*5)],.9,color)
            if j%2==0:s.rod([(-2,-14,0),(math.cos(a)*7,-1,math.sin(a)*7),(math.cos(a)*r1,11,math.sin(a)*r1)],.6,gold)
    elif k=='puffball':
        s.ell((0,-15,0),(11,13,10),_hex_rgb('#A89265'));s.ell((0,5,0),(22,23,19),color)
        for j in range(100):
            z=1-2*(j+.5)/100;a=j*2.399;r=math.sqrt(1-z*z);x=r*math.cos(a);y=z;zz=r*math.sin(a)
            s.cone((x*21,5+y*22,zz*18),.8,1.8,iv,sides=5)
        s.ell((0,27,1),(5.5,1.3,5.5),deep);s.ell((0,27.7,1),(3.2,.6,3.2),_hex_rgb('#272D25'))
    elif k=='earthstar':
        for j in range(7):
            a=j*2*math.pi/7;rad=np.array([math.cos(a),0,math.sin(a)]);side=np.array([-math.sin(a),0,math.cos(a)])
            p0=rad*8;p1=rad*19+side*7;p1[1]=-3;p2=rad*31;p2[1]=-13;p3=rad*19-side*7;p3[1]=-3
            s.fin([p0,p1,p2,p3],1.9,color)
        s.ell((0,4,0),(15,15,15),iv);s.cone((0,16,0),4,5,deep);s.ell((0,21,0),(2,.8,2),deep)
    elif k=='lions_mane':
        s.ell((-11,4,-7),(9,23,7),deep)
        for row in range(5):
            for j in range(9-row//2):
                x=-15+j*4+row;y=18-row*7;z=7+math.sin(j*1.3)*5
                s.ell((x,y,z),(5,5,5),iv)
                _variable_rod(s,[(x,y,z),(x+1,y-7,z+2),(x+.5,y-15-row,z+1)],[2.4,1.9,.2],iv)
    elif k=='coral_fungus':
        def branch(x,y,z,dx,dy,dz,r,depth):
            end=(x+dx,y+dy,z+dz);s.rod([(x,y,z),end],r,color)
            if depth:
                for sign in (-1,1):branch(*end,dx*.35+sign*4,dy*.67,dz*.5+sign*2,r*.65,depth-1)
            else:s.ell(end,(r*1.3,2.5,r*1.3),gold)
        for j in range(4):branch(-8+j*5,-24,0,(j-1.5)*3,19,j%2*4-2,2.8,3)
    elif k in ('turkey_tail','chicken_of_woods','split_gill'):
        s.rod([(-12,-24,-6),(-9,22,-6)],5,deep)
        for row in range(5 if k!='split_gill' else 7):
            x=(-1 if row%2 else 1)*(5+row*1.7);y=-17+row*8;radius=17-row*.7
            tip=color if k!='chicken_of_woods' else gold
            for j in range(16):
                a=-.9+j*1.8/15;b=a+1.8/15
                p=(x,y,-3);q=(x+math.cos(a)*radius,y+math.sin(a)*radius*.4,8+math.sin(a)*3);t=(x+math.cos(b)*radius,y+math.sin(b)*radius*.4,8+math.sin(b)*3)
                s.fin([p,q,t],1.5,color)
                if k=='split_gill':s.rod([p,q],.45,iv)
            for rr in (radius*.5,radius*.72,radius*.93):
                pts=[(x+math.cos(a)*rr,y+math.sin(a)*rr*.4,8+math.sin(a)*3) for a in np.linspace(-.9,.9,25)]
                s.rod(pts,.8,tip if rr>radius*.8 else (iv if k=='turkey_tail' else _hex_rgb('#B45C25')))
    elif k=='wood_ear':
        for j,(x,y,z,ang) in enumerate([(-12,0,0,-.3),(9,6,-3,.4),(1,-14,5,.1)]):
            s.ell((x,y,z),(13,18,3.4),color,angle=ang)
            s.ell((x+2,y+2,z+3),(8,12,1),_hex_rgb('#5C2B2C'),angle=ang)
            pts=[(x+math.cos(a)*12,y+math.sin(a)*17,z+3.5) for a in np.linspace(-1.2,4.6,36)]
            s.rod(pts,1.8,_hex_rgb('#B87556'));s.rod([(x,y-12,z),(x+3,y,z+4),(x+7,y+10,z+3)],1.4,color)
    elif k in ('reishi','dryads_saddle','artist_conk','birch_polypore','beefsteak_fungus'):
        if k=='reishi':
            s.rod([(-16,-29,0),(-13,-12,0),(-9,1,0)],3.5,_hex_rgb('#6E2F21'))
            s.ell((3,10,0),(26,8,17),color,angle=.08)
            for rr in (10,16,22):_growth_ring(s,(3,10,15),rr,rr*.25,gold if rr==22 else _hex_rgb('#CC7230'),.85)
        elif k=='dryads_saddle':
            s.rod([(-13,-25,-2),(-10,0,0)],5,deep);s.ell((4,8,0),(28,7,21),gold)
            for j in range(50):
                a=j*2.399;rr=4+20*math.sqrt((j+.5)/50);x=4+math.cos(a)*rr;z=math.sin(a)*rr*.7
                s.ell((x,13,z),(2.3,.7,1.6),color,angle=a)
        else:
            s.rod([(-22,-25,-7),(-22,24,-7)],6,deep)
            size=(27,8,18) if k=='beefsteak_fungus' else (24,13,19)
            s.ell((1,3,0),size,color)
            s.ell((3,-3,3),(size[0]*.86,3,size[2]*.86),iv)
            if k=='beefsteak_fungus':
                for j in range(65):
                    a=j*2.399;rr=math.sqrt((j+.5)/65);s.ell((3+math.cos(a)*22*rr,-5,3+math.sin(a)*14*rr),(.4,.6,.4),_hex_rgb('#F0C5A4'))
            if k=='artist_conk':
                for j in range(5):s.rod([(-18+j*2,8+j*.7,10),(0,13+j*.8,16),(20-j,8+j*.7,10)],.8,_hex_rgb('#8D683C'))
    elif k=='bird_nest_fungus':
        for x,y,z,r in [(-15,-15,0,12),(13,-10,-5,14),(1,5,-7,11)]:
            _cup(s,(x,y,z),r,17,color,deep)
            for j in range(5):
                a=j*2.4;s.ell((x+math.cos(a)*r*.35,y+7,z+math.sin(a)*r*.35),(3.2,1.3,2.7),iv)
    elif k=='cup_fungus':
        _cup(s,(0,-18,0),27,31,color,_hex_rgb('#723D28'))
        pts=[(math.cos(a)*(27+2*math.sin(a*5)),13+2*math.sin(a*3),math.sin(a)*27) for a in np.linspace(0,2*math.pi,55)]
        s.rod(pts,1.2,_hex_rgb('#D78850'))
    elif k=='cauliflower_fungus':
        s.ell((0,-20,0),(9,8,8),deep)
        for j in range(32):
            a=j*2.399;rr=5+18*math.sqrt((j+.5)/32);x=math.cos(a)*rr;z=math.sin(a)*rr;y=-7+(1-rr/26)*20
            pts=[]
            for t in np.linspace(0,1,10):pts.append((x+math.sin(t*9+j)*3,y+t*10,z+math.cos(t*7+j)*2))
            s.rod(pts,2.3,iv if j%3 else color)
    elif k in ('jelly_tooth','hedgehog_mushroom','slippery_jack','porcini','birch_bolete'):
        size={'jelly_tooth':(19,5,13),'hedgehog_mushroom':(25,6,20),'slippery_jack':(25,9,21),'porcini':(28,11,24),'birch_bolete':(21,10,19)}[k]
        stalk=9 if k=='porcini' else 4 if k=='birch_bolete' else 5
        s.ell((-3,-10,0),(stalk,20,stalk),iv);s.ell((0,12,0),size,color)
        if k in ('jelly_tooth','hedgehog_mushroom'):
            for j in range(90):
                a=j*2.399;rr=math.sqrt((j+.5)/90);x=math.cos(a)*size[0]*rr*.9;z=math.sin(a)*size[2]*rr*.9
                _variable_rod(s,[(x,8,z),(x,4,z),(x,0-j%3,z)],[.7,.6,.05],iv)
        elif k=='slippery_jack':
            s.ell((0,7,0),(22,1.8,18),gold);s.ell((-3,-4,0),(9,1.5,9),iv)
            s.ell((-7,18,8),(7,1.2,3.5),_hex_rgb('#C1873A'))
        elif k=='porcini':
            for j in range(7):
                y=-25+j*4
                for sign in (-1,1):s.rod([(-3+sign*7,y,3),(-3,y+3,8),(-3-sign*7,y+6,3)],.35,_hex_rgb('#A58C58'))
        else:
            for j in range(40):
                a=j*2.399;s.ell((-3+math.cos(a)*4,-26+j*.8,math.sin(a)*4),(.5,.8,.5),deep)
    elif k=='cordyceps':
        for j in range(8):s.ell((-18+j*5,-18,0),(3.2,4,4),_hex_rgb('#765038'))
        for j in range(6):
            x=-13+j*5;y=12+j%3*7;s.rod([(x,-16,0),(x-2,-1,0),(x+1,y,0)],1.5,color);s.ell((x+1,y,0),(2.8,8,2.5),gold)
        for sign in (-1,1):
            for j in range(5):s.rod([(-10+j*5,-19,sign*3),(-13+j*5,-25,sign*7)],.6,deep)
    elif k=='lattice_stinkhorn':
        s.ell((0,-24,0),(13,7,12),iv)
        # Latitude rings with interleaved diagonal meridians leave genuine open holes.
        for y,rr in [(-16,16),(0,23),(16,17)]:
            pts=[(math.cos(a)*rr,y,math.sin(a)*rr) for a in np.linspace(0,2*math.pi,49)];s.rod(pts,2.8,color)
        for j in range(8):
            a=j*math.pi/4;pts=[]
            for t in np.linspace(0,1,20):
                rr=24*math.sin(math.pi*t)*.9;aa=a+math.sin(t*math.pi*2)*.17;pts.append((math.cos(aa)*rr,-24+t*49,math.sin(aa)*rr))
            s.rod(pts,2.6,color)
    elif k=='octopus_stinkhorn':
        s.ell((0,-20,0),(12,10,11),iv)
        for j in range(6):
            a=j*math.pi/3;pts=[(0,-15,0),(math.cos(a)*8,0,math.sin(a)*8),(math.cos(a)*25,12,math.sin(a)*25),(math.cos(a)*31,5,math.sin(a)*31)]
            _variable_rod(s,pts,[4,3.8,2.5,.3],color)
            s.rod([(p[0],p[1]+1,p[2]+2) for p in pts[1:]],1.1,_hex_rgb('#413F2B'))
    elif k in ('candlesnuff','dead_mans_fingers'):
        for j,(x,y,z) in enumerate([(-17,1,0),(-8,13,-3),(3,19,0),(15,8,-4),(5,-1,7)]):
            r=2.3 if k=='candlesnuff' else 5
            pts=[(x*.4,-26,z),(x,-9,z),(x,y,z)];_variable_rod(s,pts,[r*1.1,r,r*.8],color)
            if k=='candlesnuff':
                for sign in (-1,1):s.rod([(x,y-7,z),(x+sign*5,y+1,z),(x+sign*6,y+8,z)],1.5,iv)
            else:s.ell((x,y,z),(r*.85,5,r*.85),_hex_rgb('#9DADA5'))
    return s


# Explicit per-object scientific illustration palettes. Channels are real material
# roles at construction time, never arbitrary spatial patches on a common mesh.
B03_ART={}
_B03_LAND=[
 ('B76C35','E2AF58','176CA3'),('9E4B38','C58B45','196E91'),('815B54','A3AD52','308A8D'),
 ('666D79','A6AD65','367C9F'),('C06437','784B39','157789'),('B66C39','E3A658','3B8D85'),
 ('8B5742','C49B60','468A77'),('AD4E32','DD9847','187AAB'),('A66B52','DBC065','477D79'),
 ('708D4E','AFB16F','236C89'),('6F9149','AB7B45','1C82A5'),('AA8A42','687D49','3E7EA4'),
 ('C68B45','E9BC6C','287E9A'),('6A9C45','B8A14F','187DB0'),('698747','C8A45D','157CA8'),
 ('6B9C55','D6B766','206CA4'),('AA9B61','E1C88B','167DAA'),('5E7752','B2AB70','238FB9'),
 ('7F8F52','B0A276','25799F'),('729844','DCBA6C','1575A4'),('8B9753','C2AF78','3F8D9B'),
 ('AD975A','81834A','31768E'),('7B7666','A69D80','2F86A0'),('627B6F','ACC5B4','3184A0'),
 ('667C8F','B8C8BE','397B9C'),('728679','CAD2BF','287FAD'),('497668','9BBAA4','146193'),
 ('C8AA61','758D46','187EB0'),('DBBA69','A8924A','237F9E'),('8AAB53','D2BA71','167F99'),
 ('C2A967','688A48','226DA5')]
_B03_GEO=[
 ('323F49','BE4A21','F29426'),('4B4652','C74D26','F6B83B'),('5D3735','B44729','E88825'),
 ('596954','A18A51','238CAC'),('90764D','BFA95C','376CA6'),('57524D','8C7544','228D99'),
 ('494257','87584B','D26537'),('6D3632','BD4C24','ED8C24'),('393A44','C33D22','F49B25'),
 ('3F3E48','DD4921','F6B32B'),('393A45','CD341E','F49A21'),('344A4B','1E8D9F','BD6E34'),
 ('41484D','248E9A','E78225'),('4A4142','965431','DF6B2C'),('484249','86604A','BA6035'),
 ('275A63','4D8590','A59155'),('3C5863','718D86','C7AD61'),('574D67','8C6F6D','B59B58'),
 ('8B6843','4D5263','C7A962'),('A2784E','384E64','D9B269'),('9B7651','5A566E','CC995A'),
 ('806C5D','5B4A62','B68A63'),('6D4139','A26037','E59642'),('635047','A38761','C2A96F'),
 ('9D7051','C29866','603D43'),('6E5448','AD8555','383D49'),('4D5F57','93B49D','D5BD72'),
 ('547464','2795B8','BBD9CC'),('A07D43','1A9DA7','D3AF4F'),('7F6753','AC9572','D6B985'),
 ('B8914B','2B9E9E','E7C171')]
_B03_ASTRO=[
 ('316CB8','BD53AE','F4BD5B'),('9257B5','3C98C0','F2B249'),('BD773E','DBAD63','F4CE84'),
 ('4D79AC','BE8A49','F0C66A'),('248FA8','C2468E','F4BF58'),('2D91AE','BB4B87','EDC569'),
 ('8D56B1','297DB3','F1B56B'),('4375B4','BE7C42','EDC984'),('286DB1','C25943','B7D7E2'),
 ('277BB5','D95B35','F4CA6A'),('CE643D','2C87B7','F3BC59'),('87532F','C6853C','F0C15A'),
 ('192631','CC4D25','F1A92C'),('2789B2','C34458','E7A33F'),('3474B6','B84488','E6B34D'),
 ('2996B2','AF4DA4','E7B94F'),('612D46','AF3E67','E78553'),('576C35','2B8D9F','DBAC45'),
 ('B84585','2868AB','E9B95D'),('2392B2','9D7446','C7E2D7'),('7C6554','A18763','C7AD7B'),
 ('C69B4D','886540','E0BA74'),('6E7C88','A7AD91','324C62'),('BD3D1E','E97221','F4BA35'),
 ('D99527','5C362C','ECBA46'),('D57B24','E4A836','F2D476'),('4051A4','934CA1','D3A05B'),
 ('2D77B5','AF7450','E4BE72'),('7350AE','286CA7','D8BB72'),('277AA1','B85A49','E8BA61'),
 ('BC5088','5578C3','F0C278')]
_B03_MICRO=[
 ('29A29A','AD3D75','EBC25A'),('249AB6','C75A8D','D8B54B'),('3384BB','D36B44','E4BE54'),
 ('9755B3','2DA7B1','F0BC5D'),('A5A13E','B84E62','3A92B0'),('2B9B8D','A24AA2','E7B14C'),
 ('B45A7F','337EB5','E8BB64'),('5851B1','31A6B3','E6A64B'),('C6962D','9255AD','45A7AD'),
 ('2695AE','C9A44D','6249A0'),('C6A354','407B9C','D47753'),('40A377','C4683F','8A53B4'),
 ('3197A2','B3447F','E0BE43'),('9D56B5','35A29C','DEAE3A'),('C66B3B','5350A3','DBC44D'),
 ('A59D35','B44672','309AA6'),('327EBB','D48A38','9656AC'),('A99F35','405AA9','C45B50'),
 ('8754B5','DB9F3A','2C919E'),('AA4F91','D8A43B','3C9DA9'),('BD6544','4F65B5','D6B64A'),
 ('367BA9','D29D3D','AD4669'),('AC6540','3A91A0','C493B5'),('2BA193','CB7B3D','7154AB'),
 ('D2A139','9063B5','418CB0'),('8755B5','C79B3D','2B8C9E'),('D37A38','AE4484','41949A'),
 ('2E91AD','CAAA42','9F4B8A'),('43A783','AC4E9E','D0A540'),('8F55AF','D1A344','3A9C9F'),
 ('B43E59','E0A43D','469598')]
for _table,_pal in ((C.LANDFORMS,_B03_LAND),(C.VOLCANIC,_B03_GEO),(C.ASTRONOMY,_B03_ASTRO),(C.MICROSCOPY,_B03_MICRO)):
    assert len(_table)==len(_pal)==31
    for _row,_colors in zip(_table,_pal):B03_ART[_row[0]]=tuple('#'+v for v in _colors);COLORS[_row[0]]=B03_ART[_row[0]][0]
B03_FORM={k:('authored '+C.RECIPES[k][1][2]+' structure; '+('oblique raised terrain view with water, soil and exposed rock materials' if k.startswith('land_') else 'dark igneous substrate, actual lava/water/intrusion/steam materials and oblique surface view' if k.startswith('geo_') else 'separate nebular gas, dust and stellar populations with object-specific colours and structure' if k.startswith('astro_') else 'separate cytoplasm/capsid, nucleus/genome and cilia/spikes/appendages with explanatory contrasting colours')) for k in B03_ART}

def _b03_tilt(parts,angle):
    c=math.cos(angle);ss=math.sin(angle);mat=np.array([[1,0,0],[0,c,-ss],[0,ss,c]])
    out=[]
    for (v,ix),t,m,rr in parts:
        v=v.copy();v[:,:3]=v[:,:3]@mat.T;v[:,3:]=v[:,3:]@mat.T;out.append(((v,ix.copy()),t,m,rr))
    return out

class _B03Sculpt(Sculpture):
    def __init__(self,color,key):
        super().__init__(color);self.key=key
        self.body,self.secondary,self.accent=tuple(_hex_rgb(x) for x in B03_ART[key])
    def add(self,mesh,tint=None,metal=0.,rough=.70):
        super().add(mesh,self.body if tint is None else tint,metal,rough)

def b03_direction(spec,color):
    family,row=C.RECIPES[spec.key];s=_B03Sculpt(color,spec.key)
    {'landforms':_b03_landform,'volcanic':_b03_volcanic,'astronomy':_b03_astronomy,'microscopy':_b03_microbe}[family](s,row)
    b03_anatomical_details(s,family,row)
    parts=s.parts
    if family=='landforms':parts=_b03_tilt(parts,1.02 if row[2] in ('fan','delta','meander','oxbow','braid','rapids','pointbar','esker','moraine','tombolo','spit','lagoon','barrier','sinkhole') else .58)
    elif family=='volcanic':parts=_b03_tilt(parts,.83 if row[2] in ('shield','maar','tuff','caldera','spatter','lake','fissure','rope','aa','pillow','lapilli','spring','mud','terrace','skylight') else .35)
    elif row[2] in ('impact','sunspot'):parts=_b03_tilt(parts,.90)
    return parts

def _b03_ring(s,center,rx,ry,r=.7,plane='xy',tint=None):
    tint=s.accent if tint is None else tint
    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
    pts=[]
    for a in np.linspace(0,math.tau,49):
        p=(rx*math.cos(a),ry*math.sin(a),0) if plane=='xy' else (rx*math.cos(a),0,ry*math.sin(a))
        pts.append(tuple(np.asarray(center)+p))
    s.rod(pts,r,tint)

def _b03_terrain(s,fn,extent=28,depth=4,tint=None):
    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
    """Closed height field with area-weighted nonzero vertex normals."""
    n=32;vs=[];ix=[]
    for j in range(n+1):
        z=(j/n*2-1)*extent
        for i in range(n+1):
            x=(i/n*2-1)*extent;vs.append((x,float(fn(x,z)),z))
    for j in range(n):
        for i in range(n):
            a=j*(n+1)+i;ix.extend((a,a+n+1,a+1,a+1,a+n+1,a+n+2))
    boundary=list(range(n+1))+[j*(n+1)+n for j in range(1,n+1)]+[n*(n+1)+i for i in range(n-1,-1,-1)]+[j*(n+1) for j in range(n-1,0,-1)]
    bottom=min(p[1] for p in vs)-depth;center=len(vs);vs.append((0,bottom,0))
    for b in range(len(boundary)):
        a=boundary[b];c=boundary[(b+1)%len(boundary)];ia=len(vs);vs.extend(((vs[a][0],bottom,vs[a][2]),(vs[c][0],bottom,vs[c][2])))
        ix.extend((a,c,ia,ia,c,ia+1,center,ia+1,ia))
    p=np.asarray(vs,float);idx=np.asarray(ix,'u4').reshape(-1,3)
    normals=np.zeros_like(p);face=np.cross(p[idx[:,1]]-p[idx[:,0]],p[idx[:,2]]-p[idx[:,0]])
    for j in range(3):np.add.at(normals,idx[:,j],face)
    lengths=np.linalg.norm(normals,axis=1);normals[lengths<1e-8]=(0,-1,0)
    normals/=np.linalg.norm(normals,axis=1)[:,None]
    s.add((np.concatenate((p,normals),axis=1).astype('f4'),idx.reshape(-1)),tint)

def _b03_channel(s,pts,width=2,tint=None):
    tint=s.accent if tint is None else tint
    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
    s.rod(pts,width,tint)

def _b03_landform(s,r):
    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
    f=r[2]
    if f in ('mesa','butte','inselberg','badlands','karst','sinkhole','cuesta','canyon','cirque','arete','hanging','fjord'):
        def height(x,z):
            q=math.hypot(x,z)
            if f=='mesa':return 2+20/(1+math.exp(min(50,(max(abs(x)*.8,abs(z))-16)*1.3)))
            if f=='butte':return 2+28/(1+math.exp(min(50,(q-9)*1.5)))
            if f=='inselberg':return 3+25*math.exp(-((x/11)**2+(z/15)**2))
            if f=='badlands':return 4+16*(abs(math.sin(x*.19)*math.cos(z*.17))**.7)*(1-.35*abs(z)/28)
            if f=='karst':return 2+sum(27*math.exp(-(((x-a)/4)**6+((z-b)/5)**6)) for a,b in ((-15,-8),(0,7),(14,-3),(-8,17)))
            if f=='sinkhole':return 19-17*math.exp(-(q/12)**6)
            if f=='cuesta':return 3+max(0,22*(1-(x+25)/48))*(1/(1+math.exp(min(50,-(x+17)*2))))
            if f=='canyon':return 23-21*math.exp(-((x-5*math.sin(z*.1))/5)**6)
            if f=='cirque':return 3+24*math.exp(-((q-16)/5)**2)*(1/(1+math.exp(-z*.4)))
            if f=='arete':return 3+26*math.exp(-(x/3.5)**2)*(1-.3*(abs(z)/28))
            if f=='hanging':return 4+20/(1+math.exp(min(50,-x))) - 9*math.exp(-((z-4)/5)**2)*(1/(1+math.exp(min(50,-x))))
            return 3+25*(1-math.exp(-(x/8)**4))*(1-.2*abs(z)/28)
        _b03_terrain(s,height)
        if f in ('canyon','fjord'):_b03_channel(s,[(5*math.sin(z*.1) if f=='canyon' else 0,3,z) for z in range(-27,28)],2.3 if f=='canyon' else 5)
        if f=='hanging':_b03_channel(s,[(24,15,4),(6,15,4),(0,15,4),(-1,4,4),(-15,4,4)],1.1)
        return
    if f in ('tor','hoodoo','balanced','arch'):
        _b03_terrain(s,lambda x,z:1+.5*math.sin(x*.2)*math.cos(z*.2))
        if f=='tor':
            for j in range(5):
                for i in range(2 if j<3 else 1):s.add(_transformed(box((14-j,5,10),1.3,4),((i-.5)*11,5+j*5,0),angle=j*.15))
        if f=='hoodoo':
            for x,h in ((-14,20),(0,30),(14,24)):
                s.cone((x,2,0),5,h);s.ell((x,h+2,0),(8,2.5,5),rock)
        if f=='balanced':s.rod([(0,2,0),(0,20,0)],3);s.ell((2,25,0),(15,8,8),rock)
        if f=='arch':
            pts=[(20*math.cos(t),3+27*math.sin(t),0) for t in np.linspace(0,math.pi,30)]
            s.rod(pts,5,rock)
        return
    _b03_terrain(s,lambda x,z:1+(.1*z if f in ('fan','delta') else 0))
    if f in ('fan','delta'):
        if f=='fan':
            for i in range(17):
                a=-1+i/8;pts=[(math.sin(a)*j,4-j*.06,20-j*math.cos(a)) for j in range(1,40)]
                s.rod(pts,1.2,s.secondary)
        else:
            _b03_channel(s,[(0,3,28),(0,3,8)],2)
            for i in range(7):_b03_channel(s,[(0,3,8),((i-3)*3,3,-4),((i-3)*8,3,-26)],1.2)
        return
    if f in ('meander','pointbar','oxbow','braid','rapids','waterfall'):
        if f=='braid':
            for j in range(4):_b03_channel(s,[(math.sin(z*.15+j)*8+(j-1.5)*6,3,z) for z in range(-27,28)],1.2)
        elif f=='waterfall':
            s.add(_transformed(box((38,20,18),1,3),(0,11,12)),rock)
            for x in range(-12,13,3):_b03_channel(s,[(x,22,20),(x,22,3),(x,4,0),(x,3,-12)],1.4)
        elif f=='oxbow':
            pts=[(17*math.cos(a),3,14*math.sin(a)) for a in np.linspace(-.8,4.0,45)];_b03_channel(s,pts,2)
            _b03_channel(s,[(-24,3,-22),(0,3,-23),(24,3,-22)],1.5)
        else:
            pts=[(math.sin(z*.14)*12,3,z) for z in range(-27,28)];_b03_channel(s,pts,2.3)
            if f=='pointbar':s.ell((8,3.2,9),(8,.7,9),s.secondary)
            if f=='rapids':
                for i in range(13):s.ell((math.sin(i)*9,5,(i-6)*4),(2,2,2),rock)
        return
    if f in ('drumlin','esker','moraine'):
        if f=='drumlin':
            for z in (-12,0,12):s.ell((0,4,z),(23,7,4),angle=.15)
        elif f=='esker':s.rod([(math.sin(z*.14)*10,4,z) for z in range(-27,28)],3.2)
        else:
            for i in range(30):
                a=-1.4+i*2.8/29;s.ell((22*math.sin(a),4,22*math.cos(a)-7),(2+i%3,2+i%4,3),rock)
        return
    if f in ('tombolo','spit','lagoon','barrier'):
        s.ell((0,1,0),(30,1,30),water)
        if f=='tombolo':
            s.ell((-20,5,0),(10,7,12));s.ell((22,5,0),(7,8,9));s.rod([(-17,3,0),(0,3,0),(21,3,0)],2.2)
        elif f=='spit':s.rod([(-25,4,-17),(-9,4,-12),(12,4,-10),(21,4,-4),(18,4,4)],2.2)
        elif f=='lagoon':
            _b03_ring(s,(0,3,0),22,18,2.4,'xz');s.ell((0,3,0),(16,.6,12),water)
        else:
            s.ell((-24,4,0),(5,4,28));s.rod([(8,3,-24),(12,4,-10),(10,4,8),(7,3,24)],2.2)

def _b03_volcanic(s,r):
    water=_hex_rgb(B03_WATER.get(s.key,B03_ART[s.key][2]));rock=s.body;lava=s.accent;light=s.accent
    f=r[2]
    if f in ('shield','strato','cinder','maar','tuff','caldera','dome','spatter','lake'):
        heights={'shield':10,'strato':30,'cinder':19,'maar':4,'tuff':7,'caldera':16,'dome':22,'spatter':15,'lake':10}
        h=heights[f]
        def height(x,z):
            q=math.hypot(x,z)
            if f=='dome':return 2+math.sqrt(max(0,1-(q/16)**2))*h
            radius=23 if f in ('maar','caldera','lake') else (17 if f=='tuff' else 25)
            profile=h*max(0,1-q/radius)**(.65 if f=='shield' else 1.1)
            hole=17*math.exp(-(q/13)**6) if f=='caldera' else h*.7*math.exp(-(q/(12 if f in ('maar','lake','tuff') else 4))**4)
            return 3+profile-hole
        _b03_terrain(s,height)
        if f in ('maar','lake'):s.ell((0,0,0),(12,.7,12),water if f=='maar' else lava)
        if f=='strato':
            for j in range(4):_b03_ring(s,(0,5+j*4,0),21-j*4,21-j*4,.6,'xz',rock)
        if f=='spatter':
            for i in range(18):s.ell((math.cos(i*2.4)*6,7+i%6,math.sin(i*2.4)*6),(3,2,3))
        return
    if f in ('fissure','fountain','fumarole','geyser','spring','mud','terrace'):
        _b03_terrain(s,lambda x,z:2+.7*math.sin(x*.15)*math.cos(z*.2))
        if f=='fissure':
            s.rod([(-24,4,-14),(-9,4,-6),(3,4,1),(24,4,14)],1.8,lava)
            for x in range(-20,21,8):s.rod([(x,4,x*.6),(x,16+(x%7),x*.6)],1,lava)
        elif f in ('fountain','geyser','fumarole'):
            tint=lava if f=='fountain' else s.accent
            _b03_ring(s,(0,3,0),5,5,1,'xz',rock)
            for i in range(11):
                a=i*2.4;h=22+i%4*3
                pts=[(0,4,0),(math.cos(a)*3,h,math.sin(a)*3),(math.cos(a)*12,8,math.sin(a)*12)] if f!='fumarole' else [(0,4,0),(math.sin(i)*3,14,0),(math.sin(i+1)*6,25,i%3)]
                s.rod(pts,.9 if f=='fumarole' else .65,tint)
        elif f in ('spring','mud'):
            _b03_ring(s,(0,3,0),20,15,2,'xz');s.ell((0,3,0),(18,.7,13),water if f=='spring' else s.secondary)
            if f=='mud':
                for x,z in ((-8,-3),(4,5),(9,-6)):s.ell((x,5,z),(3,3,3));_b03_ring(s,(x,4,z),5,5,.4,'xz')
        else:
            for j in range(7):
                s.ell((j*3-8,3+j*3,0),(24-j*2,2,18-j*1.3));s.ell((j*3-8,5+j*3,0),(22-j*2,.5,16-j*1.3),water)
        return
    if f in ('tube','skylight'):
        for j in range(10):
            y=0 if f=='tube' else -6
            pts=[(14*math.cos(a),y+14*math.sin(a),j*4-18) for a in np.linspace(0,math.pi,25)]
            if f=='skylight' and 3<=j<=5:continue
            s.rod(pts,2.5)
        s.add(_transformed(box((30,3,42),1,3),(0,-2 if f=='tube' else -8,0)))
        return
    if f in ('rope','aa','pillow','columns','neck','bomb','lapilli','ignimbrite','breccia'):
        if f=='bomb':
            s.ell((0,0,0),(22,9,12),angle=.4)
            for i in range(9):s.rod([(-18+i*4,5,-7),(-15+i*4,8,0),(-18+i*4,5,7)],.5,rock)
            return
        _b03_terrain(s,lambda x,z:1)
        if f=='rope':
            for j in range(12):s.rod([(x,4+math.sin(x*.13+j)*.7,j*4-22+math.sin(x*.1)*3) for x in range(-25,26,2)],1.4)
        elif f in ('aa','breccia','lapilli'):
            for i in range(65):
                a=i*2.399;rr=25*math.sqrt((i+.5)/65);q=1.5 if f=='lapilli' else 2+i%4
                s.cone((rr*math.cos(a),2,rr*math.sin(a)),q,q*2,rock,sides=5,angle=i*.5)
        elif f=='pillow':
            for j in range(4):
                for i in range(5):s.ell(((i-2)*10+(j%2)*4,4+j*3,(j-1.5)*10),(7,4,5))
        elif f in ('columns','neck'):
            for i in range(19):
                a=i*2.4;rr=4*math.sqrt(i);h=(23+i%6) if f=='columns' else (34-rr)
                s.add(_transformed(lathe([(0,0),(3,0),(3,h),(0,h)],6,False),(rr*math.cos(a),2,rr*math.sin(a))))
        else:
            for j in range(5):
                s.add(_transformed(box((48,3,30),.4,2),(0,4+j*3,0)))
                for i in range(12):s.ell(((i%6-2.5)*7,5+j*3,(i//6-.5)*12),(3,.7,1),rock)
        return
    if f in ('dike','sill','laccolith','batholith'):
        # Geological cutaways show the intrusive body and surrounding beds.
        for j in range(5):s.add(_transformed(box((48,2,25),.3,2),(0,j*5,0)),s.secondary if j%2 else s.accent)
        if f=='dike':s.add(_transformed(box((5,36,30),.5,2),(0,14,0),angle=-.3),rock)
        elif f=='sill':s.add(_transformed(box((52,4,30),.5,2),(0,12,0)),rock)
        elif f=='laccolith':s.ell((0,13,0),(20,8,16),rock);s.rod([(0,-6,0),(0,12,0)],2.5,rock)
        else:
            for x,y,z,rx,ry,rz in ((-9,7,0,17,17,15),(10,9,0,15,20,13),(2,-7,0,20,13,16)):s.ell((x,y,z),(rx,ry,rz),rock)

def _b03_star(s,p,r=1,tint=None):s.ell(p,(r,r,r),s.accent if tint is None else tint)

def _b03_spiral(s,center=(0,0,0),arms=2,size=24,bar=False):
    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
    c=np.asarray(center);s.ell(center,(5,4,4),light)
    if bar:s.ell(center,(12,2,2),light)
    for j in range(arms):
        pts=[]
        for i in range(55):
            a=i*.075+j*math.tau/arms;rr=4+i/54*size
            pts.append(tuple(c+np.array([rr*math.cos(a),rr*.58*math.sin(a),math.sin(i*.4)*.6])))
        s.rod(pts,1.3)
        for i in range(0,55,5):_b03_star(s,pts[i],.7)

def _b03_astronomy(s,r):
    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
    f=r[2];gas=s.body;dust=s.secondary
    if f in ('spiral','barred','interacting'):
        if f=='interacting':
            _b03_spiral(s,(-13,5,0),2,14);_b03_spiral(s,(17,-5,0),2,11)
            s.rod([(-22,8,0),(-30,20,0),(-19,32,0)],1.2)
        else:_b03_spiral(s,arms=2 if f=='barred' else 3,bar=f=='barred')
        return
    if f in ('elliptical','lenticular','irregular','ringgalaxy','globular','open','web'):
        if f in ('elliptical','lenticular'):s.ell((0,0,0),(21,12 if f=='elliptical' else 3,9),gas)
        if f=='lenticular':s.ell((0,0,0),(7,8,7),light);_b03_ring(s,(0,0,0),25,6,1)
        if f=='ringgalaxy':
            _b03_ring(s,(0,0,0),24,17,2);_b03_star(s,(7,1,0),3)
            for j in range(12):
                a=j*math.tau/12;s.rod([(7,1,0),(24*math.cos(a),17*math.sin(a),0)],.45,gas)
                _b03_star(s,(24*math.cos(a),17*math.sin(a),0),1.5)
        if f=='web':
            nodes=[(-25,-15,0),(-8,8,2),(13,-11,-3),(27,19,0),(-19,25,3),(0,-26,4)]
            for a,b in ((0,1),(1,2),(2,3),(1,4),(2,5),(0,5),(4,3)):
                s.rod([nodes[a],nodes[b]],.7,gas)
            for p in nodes:
                for i in range(8):_b03_star(s,tuple(np.array(p)+np.array([math.sin(i)*2,math.cos(i)*2,math.sin(i*2)])),.7)
            return
        count=125 if f=='globular' else (45 if f in ('open','irregular') else 65)
        for i in range(count):
            a=i*2.399;rr=23*((i+.5)/count)**(.9 if f=='globular' else .5)
            p=(rr*math.cos(a),rr*math.sin(a)*(1 if f in ('globular','open') else .55),math.sin(i*.7)*rr*.25)
            if f=='irregular':p=(p[0]+math.sin(i*.31)*8,p[1]+math.cos(i*.17)*7,p[2]);s.ell(p,(3,2,2),gas)
            else:_b03_star(s,p,.6)
        return
    if f in ('binary','contact','protoplanetary','blackhole','saturn'):
        if f in ('binary','contact'):
            _b03_star(s,(-12 if f=='binary' else -7,0,0),9)
            _b03_star(s,(14 if f=='binary' else 7,0,0),8)
            if f=='binary':_b03_ring(s,(0,0,0),27,13,.45,tint=dust)
            else:s.ell((0,0,0),(8,4,4),light)
        elif f=='saturn':
            _b03_star(s,(0,0,0),12,gas)
            for j in range(7):_b03_ring(s,(0,0,0),17+j*1.6,6+j*.6,.7,tint=s.secondary)
        else:
            if f=='blackhole':
                _b03_star(s,(0,0,0),7,_hex_rgb('#0B1521'))
                _b03_ring(s,(0,0,0),10,10,1.8,tint=None)
            else:_b03_star(s,(0,0,0),4,light)
            for j in range(8):
                if f=='protoplanetary' and j in (2,5):continue
                _b03_ring(s,(0,0,0),12+j*2,4+j*.8,.9,tint=gas)
        return
    if f in ('crab','butterfly','ringnebula','horsehead','pillars','orion','bowshock','sn1987a'):
        if f=='crab':
            for j in range(16):
                a=j*math.tau/16;s.rod([(0,0,0),(15*math.cos(a),12*math.sin(a),math.sin(j)*5),(26*math.cos(a+.14),21*math.sin(a+.14),0)],.9,gas)
                s.rod([(15*math.cos(a),12*math.sin(a),0),(23*math.cos(a-.2),22*math.sin(a-.2),3)],.5,light)
            _b03_star(s,(0,0,0),2)
        elif f=='butterfly':
            for sign in (-1,1):
                for j in range(7):s.ell((sign*(9+j*2),j%3-1,0),(8,4+j,3+j*.5),gas,angle=sign*.4)
            s.ell((0,0,0),(2,7,3),dust)
        elif f=='ringnebula':
            for z in (-3,0,3):_b03_ring(s,(0,0,z),22,16,2.2,tint=gas)
            _b03_star(s,(0,0,0),.8)
        elif f=='horsehead':
            s.rod([(-5,-25,0),(-3,-5,0),(-8,9,0),(-1,19,0),(12,17,0),(15,10,0),(5,8,0)],5,dust)
            s.cone((-2,18,0),2,8,dust,angle=.2)
        elif f=='pillars':
            for x,h,w in ((-17,27,5),(0,37,6),(17,20,4)):
                s.rod([(x,-22,0),(x-3,h-23,0),(x+2,h-16,0)],w,dust);s.ell((x+2,h-16,0),(w+3,5,4),gas)
        elif f=='orion':
            for i in range(20):
                a=i*2.399;rr=22*math.sqrt((i+.5)/20);s.ell((rr*math.cos(a),rr*.6*math.sin(a),math.sin(i)*3),(7,4,3),gas)
            for x,y in ((-3,-1),(2,0),(0,4),(5,5)):_b03_star(s,(x,y,5),1.2)
        elif f=='bowshock':
            _b03_star(s,(0,0,0),3)
            for j in range(4):
                pts=[(18*math.cos(a)+j*2,24*math.sin(a),0) for a in np.linspace(-1.2,1.2,40)];s.rod(pts,.8,gas)
        else:
            _b03_ring(s,(0,0,0),18,9,1,tint=None)
            for sign in (-1,1):_b03_ring(s,(0,sign*15,0),25,8,.8,tint=gas)
            _b03_star(s,(0,0,0),1.5)
        return
    if f in ('comet','asteroid','impact'):
        if f=='comet':
            _b03_star(s,(15,2,0),5,dust);s.ell((15,2,0),(7,6,5),gas)
            for j in range(9):s.rod([(12,2,0),(-8,j-4,0),(-32,8+j*.6,j*.5)],.7,gas)
            s.rod([(15,2,0),(-34,1,0)],1.1,light)
        elif f=='asteroid':
            for p,size in (((-10,0,0),(12,9,8)),((6,2,0),(10,13,9)),((14,-3,0),(7,7,6))):s.ell(p,size,dust)
            for j in range(8):_b03_ring(s,(j*4-14,3+math.sin(j)*3,7),2+j%2,2,.6,tint=gas)
        else:
            _b03_terrain(s,lambda x,z:2+8*math.exp(-((math.hypot(x,z)-16)/3)**2)-5*math.exp(-(math.hypot(x,z)/12)**6),tint=dust)
            s.cone((0,-2,0),3,7,gas)
        return
    if f in ('prominence','sunspot','corona'):
        if f=='sunspot':
            s.ell((0,0,0),(26,7,23),light);s.ell((0,7,0),(12,1.5,9),dust);s.ell((0,8,0),(6,1,5),_hex_rgb('#25151A'))
            for i in range(30):
                a=i*math.tau/30;s.rod([(8*math.cos(a),8,6*math.sin(a)),(15*math.cos(a),7,12*math.sin(a))],.5,gas)
        else:
            _b03_star(s,(0,-9,0),17,light)
            if f=='prominence':
                for j in range(7):s.rod([(-13+j*.8,2,0),(-19+j,17,0),(-7+j,27,0),(8+j*.5,19,0),(12+j*.3,3,0)],.75,s.body)
            else:
                for i in range(32):
                    a=i*math.tau/32;r=27+5*math.cos(a*2);s.rod([(17*math.cos(a),-9+17*math.sin(a),0),(r*math.cos(a),-9+r*math.sin(a),0)],.7,gas)
        return
    if f in ('einstein_ring','einstein_cross'):
        s.ell((0,0,0),(5,7,4),gas)
        if f=='einstein_ring':_b03_ring(s,(0,0,0),21,21,1.1,tint=None)
        else:
            for a in (0,math.pi/2,math.pi,math.pi*1.5):_b03_star(s,(18*math.cos(a),18*math.sin(a),0),2.3)

def _b03_cilia(s,pos,size,n=35):
    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
    x,y,z=pos;rx,ry,rz=size
    for i in range(n):
        a=i*2.399;p=(x+rx*math.cos(a),y+ry*math.sin(a),z+rz*.7)
        s.rod([p,(p[0]+math.cos(a)*2.7,p[1]+math.sin(a)*2.7,p[2]+1)],.3,s.accent)

def _b03_microbe(s,r):
    water=s.accent;rock=s.secondary;lava=s.accent;light=s.accent
    f=r[2];dark=s.secondary;pale=s.accent
    if f in ('amoeba','actinophrys','radiolarian','foraminifer'):
        if f=='amoeba':
            s.ell((0,0,0),(12,10,7))
            for i in range(7):
                a=i*math.tau/7;h=15+i%3*3;s.rod([(4*math.cos(a),4*math.sin(a),0),(h*math.cos(a),h*math.sin(a),math.sin(i)*3)],3)
            s.ell((1,1,5),(4,4,2),dark)
        elif f=='foraminifer':
            for i in range(13):
                a=i*.68;rr=2+i*1.25;q=2+i*.32;s.ell((rr*math.cos(a),rr*math.sin(a),0),(q,q,q*.7));_b03_ring(s,(rr*math.cos(a),rr*math.sin(a),q*.65),q*.5,q*.5,.35,tint=dark)
        elif f=='radiolarian':
            for i in range(9):
                a=i*math.pi/9;pts=[(15*math.sin(t)*math.cos(a),15*math.cos(t),15*math.sin(t)*math.sin(a)) for t in np.linspace(0,math.tau,48)];s.rod(pts,.55)
            for y in (-10,-5,0,5,10):_b03_ring(s,(0,y,0),math.sqrt(225-y*y),math.sqrt(225-y*y),.5,'xz')
            for i in range(12):
                a=i*2.399;s.rod([(12*math.cos(a),12*math.sin(a),0),(26*math.cos(a),26*math.sin(a),0)],.65)
        else:
            s.ell((0,0,0),(9,9,9))
            for i in range(38):
                a=i*2.399;phi=math.acos(1-2*(i+.5)/38);p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
                s.rod([p*8,p*24],.4,s.accent)
        return
    if f in ('paramecium','didinium','euplotes','lacrymaria','stentor','vorticella','suctorian','choano'):
        if f in ('stentor','vorticella','choano'):
            if f=='stentor':s.add(lathe([(0,-25),(2,-22),(3,-10),(9,12),(13,19),(11,20),(8,11),(0,-19)],28))
            elif f=='vorticella':
                pts=[(math.cos(i*.5)*3,i*.7-26,math.sin(i*.5)*3) for i in range(32)];s.rod(pts,.7)
                s.add(_transformed(lathe([(0,0),(3,1),(8,10),(10,14),(8,15),(4,4),(0,2)],28),(0,-4,0)))
            else:
                s.ell((0,-4,0),(6,8,5))
                for i in range(17):
                    a=i*math.tau/17;s.rod([(5*math.cos(a),1,5*math.sin(a)),(10*math.cos(a),14,10*math.sin(a))],.4)
                s.rod([(0,3,0),(1,18,0),(-3,29,0)],.5)
            if f!='choano':
                for i in range(30):
                    a=i*math.tau/30;y=20 if f=='stentor' else 11;s.rod([(10*math.cos(a),y,10*math.sin(a)),(13*math.cos(a),y+3,13*math.sin(a))],.35,s.accent)
        elif f=='suctorian':
            s.rod([(0,-23,0),(0,-4,0)],1.3);s.ell((0,3,0),(9,10,7))
            for i in range(18):
                a=i*2.399;p=(22*math.cos(a),3+22*math.sin(a),math.sin(i)*5);s.rod([(0,3,0),p],.65,s.secondary);s.ell(p,(1.4,1.4,1.4),pale)
        elif f=='lacrymaria':
            s.ell((0,-13,0),(9,12,6));s.rod([(0,-6,0),(2,8,0),(-4,22,0),(1,32,0)],1.5);s.ell((1,32,0),(3,4,3));_b03_cilia(s,(0,-13,0),(9,12,6),20)
        else:
            size=(11,23,6) if f=='paramecium' else ((12,12,9) if f=='didinium' else (17,11,5))
            s.ell((0,0,0),size);s.ell((2,3,size[2]*.8),(4,7,1.5),dark)
            if f=='didinium':
                for y in (-6,6):
                    for i in range(24):
                        a=i*math.tau/24;s.rod([(10*math.cos(a),y,8*math.sin(a)),(15*math.cos(a),y+1,12*math.sin(a))],.4,s.accent)
                s.cone((0,10,0),4,9)
            elif f=='euplotes':
                for i in range(10):s.rod([(-13+i*3,-5,3),(-15+i*3,-14,4)],.7,s.accent)
            else:_b03_cilia(s,(0,0,0),size,60);s.rod([(6,-10,5),(4,0,6),(7,8,5)],1,dark)
        return
    if f in ('giardia','trichomonas','trypanosoma','leishmania'):
        if f=='trypanosoma':
            pts=[(math.sin(i*.35)*5,i*3-24,0) for i in range(17)];s.rod(pts,3);s.rod([(p[0]+3,p[1],2+math.sin(i)*2) for i,p in enumerate(pts)],.65,dark)
        else:
            s.ell((0,0,0),(11 if f=='giardia' else 7,18 if f=='giardia' else 12,5))
            if f=='giardia':
                for x in (-4,4):s.ell((x,4,4),(2.5,3,1),dark)
                _b03_ring(s,(0,-4,4),7,8,.55,tint=dark)
        n=8 if f=='giardia' else (4 if f=='trichomonas' else 1)
        for i in range(n):
            x=(i-(n-1)*.5)*2;s.rod([(x,-8,0),(x+math.sin(i)*5,-21,0),(x-4,-31,2)],.45)
        if f=='trichomonas':s.rod([(5,9,0),(10,0,2),(5,-13,0)],1)
        return
    if f in ('phage','tmv','adeno','corona','ebola','rabies','pox'):
        if f=='phage':
            s.add(_transformed(lathe([(0,0),(9,4),(9,13),(0,18)],5,False),(0,5,0)))
            s.rod([(0,5,0),(0,-15,0)],2,s.secondary)
            for i in range(6):
                a=i*math.tau/6;s.rod([(0,-12,0),(12*math.cos(a),-18,12*math.sin(a)),(18*math.cos(a),-28,18*math.sin(a))],.65,s.accent)
        elif f in ('tmv','ebola'):
            pts=[(0,i*2-28,0) for i in range(29)] if f=='tmv' else [(math.sin(i*.18)*10,i*1.5-30,math.cos(i*.18)*3) for i in range(42)]
            if f=='tmv':s.add(lathe([(4,-28),(4,28),(1.5,28),(1.5,-28),(4,-28)],28))
            else:s.rod(pts,2)
            if f=='tmv':
                helix=[(4.5*math.cos(i*.35),i*.2-28,4.5*math.sin(i*.35)) for i in range(280)];s.rod(helix,.45,dark)
            else:s.rod([(10,25,0),(7,32,0),(-1,32,0),(-4,25,0),(2,21,0)],2)
        elif f=='rabies':
            s.add(lathe([(0,-25),(9,-25),(9,8),(7,16),(3,20),(0,21)],24))
            for j in range(7):_b03_ring(s,(0,j*5-21,0),9.3,9.3,.45,'xz',dark)
        elif f=='pox':
            s.add(box((25,36,18),5,5))
            for i in range(30):s.ell(((i%6-2.5)*4,(i//6-2)*6,9),(1.4,2,.8),dark)
        else:
            if f=='adeno':
                phi=(1+math.sqrt(5))/2;points=[]
                for a in (-1,1):
                    for b in (-phi,phi):points.extend(((0,a,b),(a,b,0),(b,0,a)))
                p=np.array(points,float);vertices=[];indices=[]
                for a in range(12):
                    for b in range(a+1,12):
                        for c in range(b+1,12):
                            q=p[[a,b,c]]
                            if not all(abs(np.linalg.norm(q[j]-q[(j+1)%3])-2)<1e-7 for j in range(3)):continue
                            normal=np.cross(q[1]-q[0],q[2]-q[0]);normal/=np.linalg.norm(normal)
                            if np.dot(normal,q.mean(0))<0:q=q[[0,2,1]];normal=-normal
                            start=len(vertices);vertices.extend([(*list(t*7),*list(normal)) for t in q]);indices.extend((start,start+1,start+2))
                s.add((np.asarray(vertices,'f4'),np.asarray(indices,'u4')))
            else:s.ell((0,0,0),(13,13,13))
            for i in range(30 if f=='corona' else 12):
                a=i*2.399;phi=math.acos(1-2*(i+.5)/(30 if f=='corona' else 12));p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
                s.rod([p*12,p*(18 if f=='corona' else 23)],.6,s.accent)
                if f=='corona':s.ell(p*19,(2,2,2),dark)
        return
    if f in ('spirillum','tetrad','strepto','staph','bacillus','vibrio','caulo','myxo'):
        if f=='spirillum':s.rod([(math.cos(i*.2)*6,i*.7-28,math.sin(i*.2)*6) for i in range(80)],2)
        elif f=='tetrad':
            for x in (-6,6):
                for y in (-6,6):s.ell((x,y,0),(6,6,6))
        elif f=='strepto':
            for i in range(11):s.ell((math.sin(i*.45)*7,i*5-25,0),(3.5,3.5,3.5))
        elif f=='staph':
            for i in range(25):
                a=i*2.399;rr=14*math.sqrt((i+.5)/25);s.ell((rr*math.cos(a),rr*math.sin(a),math.sin(i*1.6)*6),(4,4,4))
        elif f=='bacillus':
            for i in range(4):s.ell((math.sin(i)*3,i*13-20,0),(5,7,5));s.ell((math.sin(i)*3,i*13-20,4),(2,3,1),dark)
        elif f=='vibrio':
            s.rod([(7*math.cos(a),12*math.sin(a),0) for a in np.linspace(-1.1,1.1,25)],3)
            s.rod([(3,-11,0),(-5,-23,0),(2,-32,0),(-2,-39,0)],.5)
        elif f=='caulo':
            s.ell((0,8,0),(6,12,5));s.rod([(0,-3,0),(1,-24,0)],.8);s.ell((1,-25,0),(5,1.5,3),dark)
            s.rod([(0,19,0),(5,28,0),(0,35,0)],.4)
        else:
            for x,h in ((-15,16),(0,28),(15,20)):
                s.rod([(x,-12,0),(x,-12+h,0)],2);s.ell((x,-12+h,0),(7,6,6))


B03_WATER={'geo_maar':'#238CAC','geo_caldera':'#228D99','geo_hot_spring':'#1A9DA7','geo_hydrothermal_terrace':'#2B9E9E','geo_geyser':'#2795B8'}
def b03_anatomical_details(s,family,row):
    f=row[2]
    if family=='volcanic':
        if f in ('shield','strato','cinder','dome','spatter'):
            h={'shield':10,'strato':30,'cinder':19,'dome':22,'spatter':15}[f]
            # Surface-following lava lobes belong to each actual volcanic edifice.
            for j,(az,extent) in enumerate(((.4,19),(2.6,14),(4.6,22))):
                pts=[]
                for rr in np.linspace(3,extent,26):
                    a=az+.10*math.sin(rr*.6+j)
                    y=3+h*max(0,1-rr/25)**(.65 if f=='shield' else 1.1)
                    if f=='dome':y=2+math.sqrt(max(0,1-(rr/16)**2))*h
                    pts.append((math.cos(a)*rr,y+1.0,math.sin(a)*rr))
                s.rod(pts,1.1,_hex_rgb('#D64B1E'));s.rod(pts,.43,_hex_rgb('#F7B329'))
            s.ell((0,3+h*.3,0),(3,.8,3),_hex_rgb('#EF8322'))
        elif f=='caldera':s.ell((0,-1,0),(11,.8,11),_hex_rgb('#1C8D97'))
        elif f in ('tube','skylight'):
            s.rod([(-5,-.5,z) for z in range(-19,20)],1.3,_hex_rgb('#D16927'))
            s.rod([(6,-.5,z) for z in range(-18,19)],.6,_hex_rgb('#238FA1'))
        elif f=='fountain':
            for j in range(24):
                a=j*2.399;y=8+j%7*3;s.ell((math.cos(a)*8,y,math.sin(a)*8),(.6,.9,.6),s.accent)
    elif family=='landforms':
        if f in ('mesa','butte','canyon','cuesta'):
            # Visible sedimentary beds wrap the eroded cliffs, not random patches.
            if f=='canyon':
                for y in (7,13,19):
                    for sign in (-1,1):s.rod([(sign*7+5*math.sin(z*.1),y,z) for z in range(-27,28)],.45,s.secondary)
            elif f in ('mesa','butte'):
                rr=16 if f=='mesa' else 9
                for y in (7,13,19):_b03_ring(s,(0,y,0),rr,rr,.55,'xz',s.secondary)
        elif f=='waterfall':
            s.ell((0,3,-13),(15,.8,9),s.accent)
            for j in range(12):s.ell((math.sin(j)*11,4,-10+math.cos(j*2)*4),(1,.5,1),_hex_rgb('#C7E2D3'))
    elif family=='astronomy':
        if f=='horsehead':
            # Emission curtain behind the dark dust silhouette.
            for j in range(12):s.rod([(-29+j*5,-27,-8),(-28+j*5,0,-9),(-27+j*5,27,-8)],2.1,_hex_rgb('#A03960'))
        elif f=='pillars':
            for x,h in ((-17,27),(0,37),(17,20)):
                for j in range(4):s.rod([(x-4,-20+j*5,3),(x+3,-18+j*5,5)],.6,s.accent)
        elif f=='butterfly':
            for sign in (-1,1):
                for j in range(6):s.rod([(sign*3,0,4),(sign*(15+j),-9+j*3,5),(sign*28,-14+j*5,4)],.65,s.secondary)
        elif f=='crab':
            for j in range(22):
                a=j*2.399;rr=10+j%4*4;s.ell((math.cos(a)*rr,math.sin(a)*rr*.8,2),(1.3,.8,.8),s.secondary)
        elif f=='saturn':
            for y in (-7,-3,1,5):
                rr=math.sqrt(12**2-y*y);_b03_ring(s,(0,y,0),rr,rr,.65,'xz',s.secondary)
        elif f=='contact':
            s.ell((-7,0,7),(7,7,2),_hex_rgb('#CF5B32'));s.ell((7,0,6),(6,6,2),_hex_rgb('#2E83BD'))
        elif f=='binary':
            s.ell((-12,0,7),(7,7,2),_hex_rgb('#D15E32'));s.ell((14,0,6),(6,6,2),_hex_rgb('#2B8CBD'))
    elif family=='microscopy':
        if f in ('stentor','vorticella'):
            y=17 if f=='stentor' else 9;rr=8 if f=='stentor' else 6
            s.ell((0,y,0),(rr,.6,rr),s.secondary)
        elif f in ('amoeba','paramecium','euplotes','giardia','trichomonas','leishmania'):
            for j in range(6):
                a=j*2.399;s.ell((math.cos(a)*5,-3+math.sin(a)*9,5.8),(1.2,1.2,.5),s.accent)
        elif f=='phage':
            # Genomic core visible as an inset contrasting helix on the capsid.
            s.rod([(math.sin(j*.5)*3,10+j*.35,7.5) for j in range(24)],.5,s.secondary)


ARTHROPOD_V4={
 'stag_beetle':'close head and antler mandibles portrait with toothed curved jaws, frontal shield and short forelegs',
 'rhinoceros_beetle':'side profile heavy convex elytra, rising curved horn, opposing thoracic horn and digging forelegs',
 'ladybird':'round upright ladybird with open spotted red elytra and unfolded veined hindwings',
 'weevil':'side head study dominated by long curved snout and elbowed antennae',
 'longhorn_beetle':'vertical elongated striped body with enormous outward looping antennae and articulated legs',
 'scarab':'dung-rolling stance, blue-green beetle behind a large sculpted dung ball with digging tibiae',
 'jewel_beetle':'tapered emerald elytral shields with copper pronotum and longitudinal metallic ribs',
 'firefly':'upright airborne beetle with separated elytra, dark head and large yellow abdominal light organ',
 'dragonfly':'diagonal hovering body and four broad independent tapered amber-veined wing membranes',
 'damselfly':'slender curved blue abdomen and four narrow raised folded wings with teal veins',
 'bee':'side flying honeybee, orange striped tapering abdomen, broad veined wings and visible pollen baskets',
 'bumblebee':'compact hairy side crouch, broad black-yellow bands, short folded amber wings and bent foraging legs',
 'wasp':'upright hunting pose with narrow petiole, curved pointed striped abdomen and long angular legs',
 'hoverfly':'front hovering fly with oversized red compound eyes, short antennae and one broad wing pair',
 'butterfly':'high-contrast black and golden swallowtail forewing-hindwing display with actual tails and blue marginal spots',
 'moth':'broad roofed cream silkmoth with thick hairy thorax, comb antennae and distinct discal markings',
}
_ARTHROPOD_STRONG={
 'stag_beetle':('694027','C69842','252C35'),'rhinoceros_beetle':('7B4027','BD8038','282A32'),
 'ladybird':('D53332','E5B54E','172737'),'weevil':('357B79','B09243','173F4D'),
 'longhorn_beetle':('A6762E','DDC76B','273A45'),'firefly':('2B5A56','E2C43C','1D2C36'),
 'scarab':('236F79','AC8731','143E53'),'jewel_beetle':('168C75','C07832','244D8C'),
 'butterfly':('D9B53A','263649','2A83B5'),'moth':('C8B685','8B6B47','3F4A54'),
 'dragonfly':('247F9C','5BA89F','A67836'),'damselfly':('279EBA','385B83','73B38A'),
 'bee':('CD9230','503B27','6B9E9F'),'bumblebee':('D8A832','27323B','A58B4D'),
 'wasp':('DDA72D','293642','6598A6'),'ant':('A44A32','D28B44','432B28'),
 'mantis':('639A3D','B5B64C','2F6658'),'grasshopper':('83A83F','D4AF3D','355A3F'),
 'cricket':('71513A','BB8A45','303A3C'),'cicada':('498B60','BFA344','2E646E'),
 'stick_insect':('92703D','C39C50','4D6742'),'leaf_insect':('4D9F43','A6B643','2F7263'),
 'earwig':('8D4A32','C29147','303844'),'silverfish':('4B8D9B','A4B9AE','315978'),
 'water_strider':('344A5F','A98742','427E8B'),'flea':('9D5B32','D09B48','4D3434'),
 'centipede':('AC6B31','D3AE4A','3D645D'),'millipede':('3D5F55','A98B3E','293A43'),
 'scorpion':('AB7F36','D1AD5A','3D535D'),'spider':('535B3B','BD9C4C','304856'),
 'tarantula':('8A4B34','D09243','3D3545'),'tick':('8E4047','BF7652','394D51'),
 'hoverfly':('CBA33E','35404B','A54735')}
for _k,_p in _ARTHROPOD_STRONG.items():BUG_PALETTES[_k]=tuple('#'+c for c in _p);COLORS[_k]=BUG_PALETTES[_k][0]

def _insect_wing(s,anchor,tip,width,tint,vein):
    a=np.array(anchor,float);t=np.array(tip,float);d=t-a;side=np.array([-d[1],d[0],0]);side=side/np.linalg.norm(side)*width
    pts=[a,a+d*.45+side,a+d*.88+side*.5,t,a+d*.75-side*.55,a+d*.2-side*.38]
    s.fin(pts,.5,tint)
    for j in range(1,5):s.rod([a,a+d*(j/5)+side*(math.sin(j/5*math.pi)*.8),t],.22,vein)

def arthropod_composition_v4(spec,color):
    k=spec.key;s=Sculpture(color);primary,secondary,accent=map(_hex_rgb,BUG_PALETTES[k]);ink=_hex_rgb('#14242C');iv=_hex_rgb('#DDC884')
    if k=='stag_beetle':
        s.ell((0,-10,0),(19,16,9),primary);s.ell((0,0,5),(16,13,8),primary)
        for sign in (-1,1):
            _variable_rod(s,[(sign*10,8,6),(sign*20,23,7),(sign*16,36,7),(sign*8,39,7)],[4,3.3,2,.6],primary)
            for j in range(4):s.cone((sign*(15-j*.5),15+j*5,8),1.2,3.5,secondary,6,angle=-sign*1.2)
            s.eye_front(sign*13,2,11,1.8)
            s.rod([(sign*15,-10,0),(sign*26,-17,3),(sign*28,-29,4)],1.5,accent)
            s.rod([(sign*16,3,0),(sign*26,12,1),(sign*32,10,2)],.9,accent)
        s.rod([(-8,-8,13),(0,-6,14),(8,-8,13)],.5,secondary)
    elif k=='rhinoceros_beetle':
        s.ell((-9,-5,0),(23,17,13),primary);s.ell((13,-5,0),(11,10,9),accent)
        _variable_rod(s,[(20,0,3),(28,8,4),(30,23,4),(21,32,4)],[4,3.2,2,.2],primary)
        _variable_rod(s,[(6,8,1),(9,21,2),(19,24,2)],[4,2,.2],primary)
        s.eye_side(18,-1,8,1.3)
        for j in range(3):
            x=-21+j*16;s.rod([(x,-13,3),(x-6,-25,8),(x+2,-31,9)],1.7,accent)
            for q in range(3):s.fin([(x-5,-24+q*2,8),(x-11,-25+q*2,9),(x-5,-28+q*2,8)],.65,secondary)
        s.rod([(-25,6,9),(-8,12,11),(3,7,10)],.45,secondary)
    elif k=='weevil':
        s.ell((-11,1,0),(16,18,11),primary);s.ell((4,9,3),(11,10,8),primary)
        _variable_rod(s,[(12,10,5),(25,3,6),(30,-12,6),(24,-23,6)],[3.7,3,2.3,1.5],primary)
        s.ell((24,-23,6),(2.5,2,2),accent);s.eye_side(7,14,9,2)
        for sign in (-1,1):s.rod([(23,1,6),(32,8,sign*6),(35,19,sign*8)],.8,secondary);s.ell((35,19,sign*8),(2,3,2),accent)
        for j in range(5):s.rod([(-20+j*4,-11,8),(-21+j*4,9,10)],.45,secondary)
        for j in range(3):s.rod([(-15+j*7,-10,3),(-23+j*8,-25,7)],1.1,accent)
    elif k=='longhorn_beetle':
        s.ell((0,-7,0),(8,22,6),primary);s.ell((0,17,0),(7,8,6),accent);s.ell((0,26,0),(6,5,5),primary)
        for sign in (-1,1):
            s.eye_front(sign*4,27,4,1.3)
            s.rod([(sign*4,29,0),(sign*18,39,0),(sign*34,32,1),(sign*39,11,2)],.9,accent)
            for j in range(3):s.rod([(sign*6,10-j*11,0),(sign*(18+j*3),9-j*13,3),(sign*(25+j*2),-4-j*11,5)],1,accent)
            s.rod([(sign*3,-27,5),(sign*4,-7,6),(sign*3,13,5)],.6,secondary)
    elif k=='scarab':
        # Ball and inverted pushing legs create a silhouette unique to this beetle.
        s.ell((-14,8,0),(19,20,18),_hex_rgb('#70582E'))
        for j in range(20):
            a=j*2.4;s.ell((-14+math.cos(a)*15,8+math.sin(a)*16,12),(2,2,1.5),_hex_rgb('#95753A'))
        s.ell((19,-12,0),(11,14,8),primary,angle=-.4);s.ell((12,0,1),(7,8,6),primary)
        for sign in (-1,1):
            s.rod([(14,-1,sign*4),(4,8,sign*8),(-1,16,sign*6)],1.5,accent)
            s.rod([(23,-10,sign*5),(32,-14,sign*10),(32,-28,sign*11)],1.3,accent)
            s.fin([(6,7,sign*7),(-1,15,sign*8),(6,16,sign*7)],.9,secondary)
        s.eye_front(14,3,6,1.2)
    elif k=='jewel_beetle':
        s.ell((0,20,0),(11,8,5),secondary);s.ell((0,27,0),(7,5,4),primary)
        for sign in (-1,1):
            s.fin([(sign*.5,17,1),(sign*12,12,1),(sign*11,-11,1),(0,-31,1)],4.2,primary)
            for j in range(4):s.rod([(sign*(2+j*2),14,5),(sign*(3+j*2),-5,5),(sign*1,-27,4)],.45,accent)
            s.eye_front(sign*5,28,4,1.2)
            for j in range(3):s.rod([(sign*8,13-j*10,0),(sign*18,7-j*12,2),(sign*20,-3-j*12,3)],.9,accent)
    elif k in ('ladybird','firefly'):
        if k=='ladybird':
            s.ell((0,-1,0),(12,18,7),accent);s.ell((0,17,1),(11,8,6),accent);s.ell((0,24,2),(7,5,4),ink)
            for sign in (-1,1):
                s.ell((sign*15,4,5),(11,18,3),primary,angle=-sign*.45)
                for x,y in ((11,15),(18,5),(20,-5)):s.ell((sign*x,y,8),(2.7,3.2,.7),ink)
                _insect_wing(s,(sign*5,9,0),(sign*29,-20,1),7,secondary,accent)
        else:
            s.ell((0,-9,0),(8,19,6),accent);s.ell((0,-22,5),(7,8,2.5),secondary)
            s.ell((0,12,0),(8,8,6),_hex_rgb('#9A4D30'));s.ell((0,22,0),(6,5,4),ink)
            for sign in (-1,1):
                s.ell((sign*11,4,1),(5,17,3),primary,angle=-sign*.48)
                _insect_wing(s,(sign*5,11,-1),(sign*26,-11,0),5,_hex_rgb('#5B8C91'),accent)
        for sign in (-1,1):
            s.eye_front(sign*4,24,5,1.1)
            for j in range(3):s.rod([(sign*7,10-j*7,2),(sign*18,9-j*9,3),(sign*21,1-j*9,4)],.8,accent)
    elif k in ('dragonfly','damselfly'):
        thin=k=='damselfly';s.ell((0,19,0),(5,8,4),primary);s.ell((0,28,0),(6,4,4),accent)
        _variable_rod(s,[(0,12,0),(0,-4,0),(4,-22,0),(11,-34,0)],[2.8,2.2,1.3,.6],primary)
        for sign in (-1,1):
            s.eye_front(sign*4,29,3,2.1)
            if thin:
                _insect_wing(s,(sign*3,18,-1),(sign*12,48,0),3,secondary,primary)
                _insect_wing(s,(sign*3,13,1),(sign*19,43,2),3.2,secondary,accent)
            else:
                _insect_wing(s,(sign*3,20,0),(sign*38,29,1),7,secondary,accent)
                _insect_wing(s,(sign*3,11,1),(sign*34,-6,2),8,secondary,accent)
            for j in range(3):s.rod([(sign*3,16-j*3,3),(sign*11,9-j*4,6)],.7,accent)
        for j in range(10):s.ell((max(0,j-4)*.7,7-j*3.7,2),(2,.55,.5),accent)
    elif k in ('bee','bumblebee','wasp','hoverfly'):
        if k=='hoverfly':
            s.ell((0,-8,0),(8,17,6),primary);s.ell((0,13,0),(10,10,7),accent)
            for sign in (-1,1):
                s.ell((sign*7,21,4),(5,8,4),_hex_rgb('#AC4334'))
                _insect_wing(s,(sign*7,9,0),(sign*35,-4,1),9,_hex_rgb('#6EADA5'),accent)
            for j in range(4):s.ell((0,-18+j*6,5),(7,1.3,1),secondary)
        elif k=='wasp':
            s.ell((0,19,0),(7,9,6),secondary);s.ell((0,30,0),(6,5,5),primary)
            s.rod([(0,12,0),(2,0,0)],1.4,accent)
            _variable_rod(s,[(2,0,0),(11,-10,0),(17,-23,0),(11,-32,0)],[3,6,4,.2],primary)
            for j in range(4):s.ell((5+j*2.5,-5-j*5,4),(4,.9,1),secondary)
            for sign in (-1,1):_insect_wing(s,(sign*4,19,-1),(sign*27,-6,0),5,accent,secondary)
        else:
            furry=k=='bumblebee';s.ell((-7,-2,0),(18 if furry else 17,12 if furry else 9,9),primary)
            s.ell((12,3,0),(11 if furry else 8,11 if furry else 8,8),secondary);s.ell((23,5,0),(7,7,6),secondary)
            s.eye_side(26,8,5,2)
            for x in (-17,-6,4):s.ell((x,-1,7),(2,9,2),secondary)
            _insect_wing(s,(9,9,-1),(-8,36,0),8,accent,secondary)
            if not furry:_insect_wing(s,(5,8,1),(-24,24,2),6,accent,secondary)
            if furry:
                for j in range(55):
                    a=j*2.4;x=-20+j%10*4;y=math.sin(a)*9;s.rod([(x,y,5),(x+math.cos(a)*2,y+2,8)],.35,primary if j%3 else iv)
            s.rod([(27,1,0),(35,-5,0)],.8,secondary)
        for sign in (-1,1):
            for j in range(3):
                x=9-j*9 if k in ('bee','bumblebee') else sign*5;y=-5-j*3
                s.rod([(x,y,sign*4),(x+sign*10,y-10,sign*7),(x+sign*15,y-18,sign*6)],.9,secondary)
                if k=='bee' and j==2:s.ell((x+sign*11,y-12,sign*7),(3.2,4,2.5),_hex_rgb('#D9AC35'))
        if k not in ('bee','bumblebee'):
            for sign in (-1,1):s.rod([(sign*3,29,1),(sign*7,37,2)],.65,secondary)
    elif k=='moth':
        s.ell((0,0,3),(6,17,5),primary);s.ell((0,14,4),(7,7,5),primary)
        for sign in (-1,1):
            s.fin([(sign*3,11,2),(sign*28,17,-3),(sign*29,-10,-5),(sign*10,-21,-1),(sign*2,-12,2)],1.6,primary)
            s.rod([(sign*5,5,5),(sign*22,-3,0),(sign*27,-11,-2)],1.2,secondary)
            s.ell((sign*16,7,1),(3.5,4,.8),secondary);s.ell((sign*16,7,2),(1.3,2,.5),accent)
            s.rod([(sign*3,18,3),(sign*10,30,3)],.7,accent)
            for j in range(8):s.rod([(sign*(3+j*.8),19+j*1.3,3),(sign*(7+j*1.2),19+j*1.3,3)],.45,accent)
            s.eye_front(sign*4,18,7,1.1)
        for j in range(35):
            a=j*2.4;s.rod([(math.cos(a)*5,-10+j%8*3,6),(math.cos(a)*7,-10+j%8*3,8)],.3,iv)
    elif k=='butterfly':
        return butterfly_geometry(spec,color)
    return s


REPTILE_V4={
 'crocodile':'long horizontal whole body, narrow V rostrum, raised back scutes and strongly sweeping tail',
 'alligator':'large three-quarter U-shaped head with broad snout, raised eyes, nostrils and open jaw teeth',
 'chameleon':'side profile perched on branch with curled spiral tail, turret eye, casque and grasping mitten feet',
 'iguana':'head and neck portrait with large dewlap, jowl scale, high dorsal spines and long cheek',
 'komodo':'low heavy diagonal walking whole body with muscular limbs, long tail and forked tongue',
 'gecko':'sprawled climbing whole body with wide round toe pads, broad flattened head and curved thick tail',
 'frilled_lizard':'three-quarter open frill and high head with radial membrane ribs, small chest and folded arms',
 'horned_lizard':'wide flattened dorsal disc body, short pointed tail, crown horns and lateral spiny fringe',
 'bearded_dragon':'triangular face close-up with expanding dark pointed throat beard and spiny cheek scales',
 'basilisk':'running biped pose with huge hindfeet, raised crested head, held-up forelimbs and long counterbalancing tail',
 'sailfin_lizard':'side whole body with broad dorsal membrane, long muscular tail and swimming toes',
 'thorny_devil':'arched side body with real large conical spikes, false head hump and short angular legs',
 'gila_monster':'wide short-limbed dorsal body, beaded orange black skin bands and blunt fat tail',
 'skink':'side low smooth streamlined body, very short legs, longitudinal stripes and disproportionately long tail',
 'salamander':'curved crawling black whole body with irregular yellow skin patches and blunt tail',
 'newt':'lateral swimming profile with orange belly, tall continuous tail crest and webbed paddles',
 'tortoise':'side standing high-domed shell on four elephantine feet, neck and visible marginal scutes',
 'sea_turtle':'diagonal swimming body with swept large foreflippers and contrasting polygonal shell scutes',
 'snapping_turtle':'large triangular hooked-beak head portrait, open mouth and tuberculate neck',
 'softshell':'flat circular leathery shell, elongated snorkel neck, small webbed feet and pale rim',
 'python':'hanging heavy double coils wrapped around branch with broad head and tan saddle markings',
 'rattlesnake':'low compact coiled spiral with raised triangular head and separate upright segmented warning rattle',
 'sea_snake':'flowing vertical sea-swimming S with contrasting encircling bands and broad compressed paddle tail',
 'frog':'leaping diagonal body with very long outstretched hindlegs, webbed toes and lateral dorsolateral folds',
 'toad':'low broad squat body with wide parotoid glands, pebbled skin and short planted forearms',
 'tree_frog':'diagonal branch-climbing pose with long spread limbs and enlarged bright adhesive toe disks',
}
_REPTILE_ART={
 'crocodile':('527C3F','B3AD5D','243E34'),'alligator':('2F5B50','99AA70','152F31'),
 'chameleon':('3C9D58','C7B448','2D697E'),'iguana':('2D8A71','BE983F','31525E'),
 'komodo':('746451','B39865','3B4144'),'gecko':('C29440','7B4F37','E0BD64'),
 'frilled_lizard':('9C633A','D9943F','673744'),'horned_lizard':('B38B46','DEBF73','6B573D'),
 'bearded_dragon':('B27A38','DAB25C','4A4444'),'basilisk':('359158','C3AF43','285C57'),
 'sailfin_lizard':('347B78','B48A3E','314C8A'),'thorny_devil':('B45F35','DDA652','784335'),
 'gila_monster':('B96A3B','E3AC5C','252D38'),'skink':('A17943','D9B45B','3B575A'),
 'salamander':('243C3E','DDBA35','416D5D'),'newt':('326C69','DE8A35','336789'),
 'tortoise':('7E6838','C6A45A','423D31'),'sea_turtle':('307E80','BEA54C','244B59'),
 'snapping_turtle':('6B7350','B8A56C','394B43'),'softshell':('8A954E','D4C77C','506A4D'),
 'cobra':('B58E36','DAC366','3B4145'),'python':('91682F','D3B45C','3B4938'),
 'rattlesnake':('A08040','D9BD70','574A32'),'sea_snake':('287C9C','D2BA56','203C55'),
 'frog':('668D3C','D1BA5B','2D5E44'),'toad':('8B754A','BEA970','4D5C3D'),
 'tree_frog':('2B9E58','E0AA42','286F76'),'axolotl':('C66A8D','E7A188','8A3F72'),
 'glass_lizard':('7C6F3F','D0B069','405D58'),'slowworm':('9E7743','C9A971','554437')}
for _k,_p in _REPTILE_ART.items():REPTILE_PALETTES[_k]=tuple('#'+c for c in _p);COLORS[_k]=REPTILE_PALETTES[_k][0]

def _reptile_toes(s,root,end,tint,pad=False):
    s.rod([root,end],1.2,tint)
    for j in range(4):
        p=(end[0]+(j-1.5)*2.3,end[1]-4-j%2*2,end[2]+1)
        s.rod([end,p],.5,tint)
        if pad:s.ell(p,(1.5,1.5,.7),tint)

def reptile_composition_v4(spec,color):
    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,REPTILE_PALETTES[k]);ink=_hex_rgb('#1B3035');iv=_hex_rgb('#DDCC94')
    if k=='crocodile':
        s.ell((-2,-2,0),(24,8,8),body);s.ell((24,1,0),(13,6,6),body)
        s.fin([(22,6,3),(49,1,2),(46,-3,2),(21,-3,3)],3,body)
        s.rod([(21,-4,5),(45,-2,5)],.7,iv);s.eye_side(27,5,5,1.5)
        _variable_rod(s,[(-23,-2,0),(-36,0,0),(-46,12,0),(-42,24,0)],[6,4,2,.2],body)
        for j in range(20):s.cone((-31+j*3.2,5,0),1.4,3.3,dark,5)
        for x in (-13,14):
            for sign in (-1,1):_reptile_toes(s,(x,-5,sign*4),(x-6,-17,sign*9),light)
    elif k=='alligator':
        s.ell((0,4,-2),(21,24,11),body);s.ell((0,-13,8),(21,13,10),body)
        s.ell((0,-20,13),(17,5,5),light);s.ell((0,-15,16),(16,4,1.5),ink)
        for sign in (-1,1):
            s.ell((sign*12,19,4),(6,8,6),body);s.eye_front(sign*12,21,9,1.8)
            s.ell((sign*8,-23,17),(2,1,1),ink)
            for j in range(7):s.cone((sign*(2+j*2.2),-13,17),.65,3,iv,6,angle=math.pi)
        for j in range(10):s.ell((math.sin(j*2.4)*14,4+j%4*4,9),(2,2,1),dark)
    elif k=='chameleon':
        s.rod([(-31,-20,-1),(31,-15,-1)],2.5,_hex_rgb('#675533'))
        s.ell((-5,0,0),(18,14,7),body);s.ell((15,8,0),(11,10,7),body)
        s.fin([(8,15,0),(12,29,0),(20,14,0)],2.5,dark)
        s.ell((20,12,5),(5,5,4),light);s.eye_front(21,12,8.3,1.3)
        s.rod([(19,2,7),(30,4,8)],.6,dark)
        pts=[(-19,-4,0),(-29,-12,0)]
        pts += [(-23+9*math.cos(a),-4+9*math.sin(a),0) for a in np.linspace(math.pi,math.pi*3,40)]
        s.rod(pts,2.1,body)
        for x in (-13,10):
            s.rod([(x,-4,3),(x+4,-12,5),(x,-19,5)],1.6,body)
            s.ell((x,-19,5),(3,2,2),light)
        for j in range(10):s.cone((-19+j*3,10,0),.6,3,light,5)
    elif k in ('iguana','bearded_dragon'):
        s.ell((-8,-10,-2),(15,22,12),body);s.ell((1,10,0),(20,14,13),body)
        s.ell((17,8,5),(13,7,8),light);s.eye_side(9,18,11,2)
        if k=='iguana':
            s.ell((-3,-2,11),(7,7,2),light)
            s.fin([(-3,0,3),(17,-4,4),(0,-29,4),(-9,-11,3)],1.5,light)
            for j in range(11):s.cone((-19, -20+j*4,0),1,5+j%3,body,5,angle=-.45)
            s.ell((8,0,12),(5,5,1.3),dark)
        else:
            s.fin([(-20,11,9),(1,-17,13),(22,9,9)],2,dark)
            for j in range(21):
                x=-18+j*1.8;y=-10+abs(j-10)*1.5;s.cone((x,y,13),.8,4,body,5,angle=math.pi)
        s.rod([(9,5,13),(27,6,11)],.6,dark)
    elif k=='komodo':
        s.ell((-3,2,0),(23,11,10),body,angle=.18);s.rod([(15,5,0),(26,9,0)],7,body)
        s.ell((32,11,1),(13,6,6),body,angle=.1);s.eye_side(36,15,5,1.4)
        s.rod([(39,9,6),(50,5,8)],.6,_hex_rgb('#C35A71'))
        for d in (-1,1):s.rod([(50,5,8),(54,5+d*2,8)],.45,_hex_rgb('#C35A71'))
        _variable_rod(s,[(-24,-1,0),(-35,-10,0),(-41,-23,0),(-29,-30,0)],[7,4.5,2,.2],body)
        for x,y,ex,ey in ((-15,-5,-25,-21),(10,0,12,-20),(-15,6,-32,11),(10,8,19,22)):_reptile_toes(s,(x,y,1),(ex,ey,5),light)
        for j in range(20):s.ell((-18+j%10*4,0+j//10*6,8),(.7,.7,.5),dark)
    elif k=='gecko':
        s.ell((0,0,0),(8,18,5),body,angle=.30);s.ell((-7,19,0),(12,10,6),body,angle=.3)
        for sign in (-1,1):s.eye_front(-7+sign*7,23,5,2)
        _variable_rod(s,[(5,-14,0),(18,-24,0),(28,-15,0),(24,1,0)],[4,5,3,.2],body)
        for p,q in [((-5,9,1),(-24,13,3)),((5,6,1),(24,15,3)),((-1,-9,1),(-17,-19,3)),((8,-5,1),(26,-8,3))]:_reptile_toes(s,p,q,light,True)
        for j in range(20):s.ell((math.sin(j)*5,-10+j*1.4,5),(.9,1,.3),dark)
    elif k=='frilled_lizard':
        s.ell((0,-17,0),(7,14,5),body);s.ell((0,12,4),(9,9,7),body)
        for j in range(32):
            a=j*math.tau/32;b=a+math.tau/32
            p=(math.cos(a)*28,9+math.sin(a)*26,-3+math.cos(a)*5);q=(math.cos(b)*28,9+math.sin(b)*26,-3+math.cos(b)*5)
            s.fin([(0,10,-4),p,q],.75,light if j%4 else body);s.rod([(0,10,-2),p],.5,dark)
        for sign in (-1,1):
            s.eye_front(sign*5,16,10,1.5);s.rod([(sign*5,-10,1),(sign*14,-18,4),(sign*9,-24,5)],1.3,body)
        s.rod([(0,-28,0),(-10,-36,0)],2,body)
    elif k in ('horned_lizard','gila_monster'):
        w=19 if k=='horned_lizard' else 15;s.ell((0,0,0),(w,22,7),body);s.ell((0,23,0),(10,9,6),body)
        for sign in (-1,1):
            s.eye_front(sign*6,27,5,1.4)
            for y in (-12,11):_reptile_toes(s,(sign*w*.7,y,1),(sign*(w+9),y-7,3),light)
        _variable_rod(s,[(0,-18,0),(0,-32,0),(8,-39,0)],[6 if k=='gila_monster' else 4,4,.2],body)
        if k=='horned_lizard':
            for sign in (-1,1):
                for j in range(8):s.cone((sign*(w-1),-17+j*5,1),1.4,5,light,5,angle=-sign*1.1)
                for j in range(3):s.cone((sign*(3+j*3),29,0),1,5+j,light,5,angle=-sign*.3)
        else:
            for j in range(130):
                a=j*2.399;rr=math.sqrt((j+.5)/130);x=rr*13*math.cos(a);y=rr*20*math.sin(a)
                s.ell((x,y,6),(1.1,1.1,.8),dark if int((y+24)/6)%2 else light)
    elif k in ('basilisk','sailfin_lizard','thorny_devil','skink','salamander','newt'):
        # These share no pose: profile swimmer, runner, low crawler or arched thorny body.
        if k=='basilisk':
            s.ell((0,0,0),(7,17,6),body,angle=-.4);s.rod([(3,11,0),(12,22,0)],4,body);s.ell((17,26,0),(10,5,5),body)
            s.fin([(8,27,0),(10,40,0),(21,29,0)],1.3,dark);s.eye_side(20,29,4,1.3)
            for p,q in [((-3,-8,0),(-20,-25,3)),((4,-9,0),(22,-17,3)),((1,11,0),(-11,8,3)),((6,12,0),(18,9,3))]:_reptile_toes(s,p,q,light)
            s.rod([(-5,-11,0),(-24,-12,0),(-40,-3,0)],2.3,body)
        else:
            thick=8 if k=='thorny_devil' else 5;s.ell((-4,0,0),(23,thick,6),body)
            s.ell((24,3,0),(10,6,5),body);s.eye_side(29,7,4,1.2)
            tail=[(-25,-1,0),(-38,4,0),(-44,16,0)] if k=='salamander' else [(-25,0,0),(-40,-6,0),(-53,-2,0)]
            _variable_rod(s,tail,[5,3,.2],body)
            for x in (-15,12):
                for sign in (-1,1):_reptile_toes(s,(x,sign*3,0),(x-6,sign*(14 if k!='skink' else 8),4),light)
            if k in ('sailfin_lizard','newt'):
                height=19 if k=='sailfin_lizard' else 10
                for j in range(16):s.fin([(-24+j*3,4,0),(-24+j*3,height+math.sin(j*.25)*3,0),(-21+j*3,4,0)],.8,dark if j%3 else light)
                s.ell((2,-3,5),(18,2,1),light)
            elif k=='thorny_devil':
                s.ell((-5,9,0),(7,7,5),body)
                for j in range(25):s.cone((-23+j%9*6,4+j//9*3,math.sin(j)*4),1.7,6+j%3,light,5,angle=(j%3-1)*.35)
            elif k=='salamander':
                for j in range(25):s.ell((-23+j%12*4,math.sin(j*2.4)*4,5),(2,1.4,.6),light)
            else:
                for yy in (-2,2):s.rod([(-23,yy,5),(0,yy,6),(27,yy+2,4)],.7,light)
    elif k in ('tortoise','sea_turtle','softshell'):
        if k=='tortoise':
            s.ell((0,4,0),(25,22,15),body);s.ell((0,-8,2),(25,3,14),light)
            for x in (-15,14):
                for z in (-8,8):s.ell((x,-18,z),(5,10,5),dark)
            s.rod([(19,-6,0),(31,-5,0)],5,body);s.ell((34,-3,0),(7,5,5),light);s.eye_side(37,0,4,1.2)
            for j in range(4):s.rod([(-20+j*13,-5,12),(-19+j*13,12,11),(-13+j*10,23,1)],.7,dark)
        elif k=='sea_turtle':
            s.ell((0,0,0),(15,22,8),body);s.rod([(0,17,0),(0,29,0)],4,body);s.ell((0,31,0),(6,7,5),light)
            for sign in (-1,1):
                s.eye_front(sign*3,33,4,1.1);s.fin([(sign*11,10,0),(sign*34,25,0),(sign*29,8,1),(sign*13,-2,0)],1.6,body)
                s.fin([(sign*9,-15,0),(sign*22,-28,0),(sign*12,-30,0)],1.2,light)
            for j in range(4):
                y=-15+j*10;pts=[(6*math.cos(a),y+5*math.sin(a),7.4) for a in np.linspace(0,math.tau,7)];s.rod(pts,.75,light)
            s.parts=_transform(s.parts,angle=.50)
        else:
            s.ell((0,-3,0),(25,22,3.2),body);_growth_ring(s,(0,-3,3),24,21,light,1.2)
            s.rod([(0,15,0),(8,29,0),(18,35,0)],2.8,body);s.ell((19,36,0),(4,4,3),light);s.eye_front(20,38,2,1)
            s.rod([(21,36,0),(27,38,0)],1,light)
            for sign in (-1,1):
                for y in (-15,11):_reptile_toes(s,(sign*19,y,0),(sign*31,y-2,1),light)
    elif k=='snapping_turtle':
        s.ell((0,-9,-4),(17,24,13),body)
        s.fin([(-23,15,3),(0,31,2),(23,15,3),(12,-6,4),(-12,-6,4)],6,body)
        s.ell((0,0,12),(16,6,4),ink);s.ell((0,-7,12),(13,4,5),light);s.cone((0,3,15),3,8,body,7,angle=math.pi)
        for sign in (-1,1):s.eye_front(sign*14,19,8,1.8)
        for j in range(25):s.cone((math.sin(j*2.4)*14,-23+j%8*4,8),1.5,4,light,5)
    elif k in ('python','rattlesnake','sea_snake'):
        if k=='python':
            s.rod([(-32,2,-5),(32,2,-5)],3,_hex_rgb('#5D4E31'))
            pts=[(-24,-23,0),(-16,-6,0),(-16,14,0),(-5,23,0),(5,12,0),(4,-9,0),(15,-22,0),(24,-10,0),(22,13,0),(13,25,0)]
        elif k=='rattlesnake':
            pts=[((24-i*.5)*math.cos(i*.34),-12+(24-i*.5)*math.sin(i*.34)*.5,0) for i in range(32)];pts.extend(((3,8,0),(2,22,0)))
        else:pts=[(math.sin(j*.23)*17,j*2.3-34,0) for j in range(29)]
        radius=4 if k=='python' else 3 if k=='rattlesnake' else 2.3
        s.rod(pts,radius,body);head=np.array(pts[-1]);s.ell(head,(6 if k!='sea_snake' else 4,4,4),body)
        for sign in (-1,1):s.eye_front(head[0]+sign*3,head[1]+1,3,1.1)
        for j,q in enumerate(pts[1:-1]):
            if j%2==0:s.ell((q[0],q[1],radius*.8),(radius*.95,1.1,.6),dark if k!='sea_snake' else light)
        if k=='rattlesnake':
            p=pts[0]
            for j in range(7):s.ell((p[0]+3,p[1]+j*2.2,0),(2.3,1.5,2),light)
        if k=='sea_snake':s.ell(pts[0],(7,10,1.2),dark)
    elif k in ('frog','toad','tree_frog'):
        if k=='frog':
            s.ell((0,0,0),(12,19,8),body,angle=-.5);s.ell((9,18,0),(15,9,8),body,angle=-.3)
            for p,q in [((-5,-12,0),(-25,-26,2)),((7,-11,0),(31,-19,2)),((1,11,0),(-18,17,3)),((13,11,0),(29,22,3))]:_reptile_toes(s,p,q,light)
            for sign in (-1,1):s.eye_front(9+sign*9,23,6,1.8)
        elif k=='toad':
            s.ell((0,-5,0),(23,18,9),body);s.ell((0,12,0),(20,10,10),body)
            for sign in (-1,1):
                s.ell((sign*15,10,6),(5,8,3),light);s.eye_front(sign*11,20,7,1.8)
                s.ell((sign*22,-11,0),(9,8,5),body);_reptile_toes(s,(sign*12,1,3),(sign*13,-21,6),light)
            for j in range(70):
                a=j*2.4;rr=math.sqrt((j+.5)/70);s.ell((math.cos(a)*20*rr,-7+math.sin(a)*14*rr,8),(1.1,1.1,.6),dark)
        else:
            s.rod([(-32,-23,-4),(32,26,-4)],2.3,_hex_rgb('#68562F'))
            s.ell((0,0,0),(10,16,6),body,angle=-.5);s.ell((8,15,0),(12,8,7),body)
            for sign in (-1,1):s.eye_front(8+sign*8,21,5,2.3)
            for p,q in [((-4,-10,1),(-23,-7,3)),((6,-5,1),(20,-20,3)),((0,10,1),(-15,23,3)),((13,10,1),(31,20,3))]:_reptile_toes(s,p,q,light,True)
    return s


MINERAL_V4={
 'quartz':'large clear smoky hexagonal termination with small satellites and iron-rich root',
 'pyrite':'three sharp interpenetrating striated brass cubes, not rounded nodules',
 'fluorite':'purple cubic cluster with green internal cleavage cubes and dark matrix',
 'calcite':'two sheared honey rhombohedra with parallel cleavage edges',
 'gypsum':'broad translucent swallowtail twin with divergent flat blades',
 'aragonite':'six-armed pseudohexagonal radiating tawny crystal star',
 'halite':'pink cubic stepped hopper with square recessed growth terraces',
 'bismuth':'single large nested stepped angular hopper with iridescent oxide bands',
 'stibnite':'fan of long metallic grey sharply terminated prismatic needles',
 'magnetite':'black octahedral crystals on contrasting rusty rock matrix',
 'kyanite':'deep blue flat bladed crystal fan with longitudinal cleavage grooves',
 'malachite':'cut botryoidal mass showing multiple concentric green growth bands',
 'tourmaline':'large dark green trigonal fluted column with pink termination and basal striae',
 'beryl':'single aquamarine flat-terminated hexagonal column with smaller root crystals',
 'garnet':'wine-red rhombic dodecahedral crystal in pale host rock',
 'hematite':'dark red-black iron rose of overlapping angular tabular petals',
 'sulfur':'bright yellow orthorhombic bipyramid group with low sulphurous matrix',
 'copper':'branching twisted native copper dendrite with flat angular leaves',
 'azurite':'deep blue blocky rosette and sparse malachite overgrowth on earthy root',
 'cuprite':'ruby red octahedral crystal group growing from dark copper-bearing matrix',
 'chrysocolla':'rough turquoise broad crust with blue-green rounded islands and copper vein',
 'goethite':'brown-black stalactitic radiating fingers with ochre fracture interior',
 'lepidocrocite':'rust-red mica-like thin radial tabular sprays with sharp rectangular edges',
 'rutile':'red-brown slender knee-twinned tetragonal prisms with intersecting needle sprays',
 'anatase':'deep blue sharply elongated tetragonal bipyramid pair with white substrate',
 'brookite':'single broad reddish tabular orthorhombic crystal with dark axial growth bands',
 'cassiterite':'brown-black elbow twin with short tetragonal prism terminations',
 'sphalerite':'amber tetrahedral crystal aggregate with deep triangular cleavage and dark roots',
 'galena':'large sharp lead-grey cubic cleavage steps with crisp square faces',
 'chalcopyrite':'brass disphenoid wedge crystals with deep green oxidized crevices',
 'bornite':'copper red massive nugget with broad blue-purple tarnish crusts and golden fracture',
 'molybdenite':'stacked dark steel hexagonal flakes with layered bent edges',
 'wulfenite':'thin orange square tabular crystals perched on contrasting dark matrix',
 'vanadinite':'red flat-topped hexagonal barrels across a tan desert matrix',
 'celestine':'long pale-blue pointed tabular prismatic geode interior',
 'barite':'large honey tabular rosette with staggered broad square blades',
 'strontianite':'cream acicular arborescent sheaf, fine needles with red mineral root',
 'smithsonite':'blue-green botryoidal cluster on dark fractured substrate',
 'rhodochrosite':'pink rhombohedral stair cluster with white growth bands',
 'dioptase':'short deep emerald six-sided prisms on chalky fractured white host',
 'apatite':'two blue-green hexagonal barrels with pale calcite root',
 'scheelite':'orange tetragonal bipyramid growing from dark chlorite matrix',
}
_MINERAL_ART={
 'quartz':('6B9EAA','B4D0CA','8F653C'),'pyrite':('B79329','D8B947','4E492C'),
 'fluorite':('7550B1','3E987A','3F445D'),'calcite':('C3963F','E1BC62','7F6540'),
 'gypsum':('9AAFA5','D7CE9F','786849'),'aragonite':('B38142','D0AA65','66513C'),
 'halite':('C97891','E3B6AD','965469'),'bismuth':('38958B','A9519D','CBA13E'),
 'stibnite':('52646F','809498','2F414C'),'magnetite':('253F47','55747A','A56535'),
 'kyanite':('245C9B','4E9BBD','233F60'),'malachite':('13875A','53B75D','153F3F'),
 'tourmaline':('226B53','C15D8F','142E38'),'beryl':('2D9CA5','8AC7B8','4A7070'),
 'garnet':('9F2D4E','C35B5C','AC9C73'),'hematite':('3F3944','9E4A43','262D39'),
 'sulfur':('DDBB24','EFCE47','A58B32'),'copper':('B76A37','4F8B72','D9A35A'),
 'azurite':('2054A5','1C916E','8C6946'),'cuprite':('AE2445','D36552','344D46'),
 'chrysocolla':('15989D','247BB0','A07843'),'goethite':('61493A','AE7E36','2D3940'),
 'lepidocrocite':('AF4F37','D08745','5C3E3C'),'rutile':('9B4332','CF7D3B','654130'),
 'anatase':('24558B','5A9CA9','B9BA98'),'brookite':('97572E','CB8D40','493D3E'),
 'cassiterite':('65503B','A57B42','292E39'),'sphalerite':('BB852D','E2AC3D','60442A'),
 'galena':('425C70','839AA3','2B3C4D'),'chalcopyrite':('B89C2B','D9B54F','266D62'),
 'bornite':('AC5F3C','3559AA','9D4FA4'),'molybdenite':('385A72','638898','283C51'),
 'wulfenite':('DB8130','E9AF4C','665744'),'vanadinite':('BA4730','D77E39','AD9559'),
 'celestine':('468DA9','98C6C2','756751'),'barite':('BA9148','D5B568','80653F'),
 'strontianite':('C6B574','DCCB8E','A15940'),'smithsonite':('279F91','70BAA1','3B625B'),
 'rhodochrosite':('C45285','E0A2AA','8F4762'),'dioptase':('168B66','49B176','B6B795'),
 'apatite':('2B8B8F','63B8A4','BCA66B'),'scheelite':('CE8D2D','E3B548','365D50')}
for _k,_p in _MINERAL_ART.items():COLORS[_k]='#'+_p[0]

def _mineral_hull(points):
    # Flat face normals preserve actual polyhedral habits and sharp cleavage.
    p=np.asarray(points,float);facets={};n=len(p)
    for a in range(n):
        for b in range(a+1,n):
            for c in range(b+1,n):
                norm=np.cross(p[b]-p[a],p[c]-p[a]);ll=np.linalg.norm(norm)
                if ll<1e-7:continue
                norm/=ll;dist=(p-p[a])@norm
                if not (max(dist)<1e-6 or min(dist)>-1e-6):continue
                if np.dot(norm,p[a]-p.mean(0))<0:norm=-norm
                ids=tuple(np.where(abs((p-p[a])@norm)<1e-6)[0]);facets[ids]=norm
    vv=[];ix=[]
    for ids,norm in facets.items():
        pts=p[list(ids)];center=pts.mean(0);u=pts[0]-center;u/=np.linalg.norm(u);v=np.cross(norm,u)
        order=np.argsort(np.arctan2((pts-center)@v,(pts-center)@u));pts=pts[order];base=len(vv)
        vv.extend([(*q,*norm) for q in pts])
        for j in range(1,len(pts)-1):ix.extend((base,base+j,base+j+1))
    return np.asarray(vv,dtype='f4'),np.asarray(ix,dtype='u4')

def _crystal(s,pos,w,h,sides,tint,habit='prism',angle=0):
    if habit=='rhombo':
        pts=[(x+w*.5*y/h,y,z) for x in (-w,w) for y in (0,h) for z in (-w,w)];mesh=_mineral_hull(pts)
    elif habit=='tetra':mesh=_mineral_hull([(w,h,w),(-w,h,-w),(-w,0,w),(w,0,-w)])
    elif habit=='garnet':mesh=_mineral_hull([(x*w,y*w,z*w) for x in (-1,1) for y in (-1,1) for z in (-1,1)]+[(2*w,0,0),(-2*w,0,0),(0,2*w,0),(0,-2*w,0),(0,0,2*w),(0,0,-2*w)])
    elif habit=='bipyramid':mesh=lathe([(0,0),(w,h*.48),(0,h)],sides,smooth=False)
    else:mesh=lathe([(0,0),(w,0),(w,h*.78),(0,h)] if habit=='point' else [(0,0),(w,0),(w,h),(0,h)],sides,smooth=False)
    s.add(_transformed(mesh,pos,angle=angle),tint,metal=.12,rough=.46)

def mineral_composition_v4(spec,color):
    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _MINERAL_ART[k]))
    # Exposed matrix is deliberately subordinate and dark, not a white plinth.
    matrix=k in ('magnetite','garnet','cuprite','azurite','chrysocolla','anatase','wulfenite','vanadinite','dioptase','scheelite','smithsonite')
    if matrix:
        for j,(x,z) in enumerate(((-12,-4),(8,-5),(-5,10),(14,9))):s.add(_transformed(box((19,7+j%2*2,15),1.2,3),(x,-16+j%2,z),angle=j*.5),dark,rough=.85)
    if k in ('quartz','beryl','tourmaline','apatite','dioptase','vanadinite','celestine','scheelite','anatase','cuprite','magnetite'):
        if k=='quartz':
            _crystal(s,(0,-23,0),10,47,6,body,'point',.13)
            for x,z,h in ((-15,0,27),(13,6,22),(-4,-10,19)):_crystal(s,(x,-22,z),5,h,6,light,'point',x*.01)
        elif k=='beryl':
            _crystal(s,(-3,-25,0),12,49,6,body);_crystal(s,(13,-24,8),5,20,6,light)
            for j in range(8):s.rod([(-12+j*3,-23,10),(-12+j*3,20,10)],.3,light)
        elif k=='tourmaline':
            _crystal(s,(0,-27,0),11,49,3,body);_crystal(s,(0,17,0),11,7,3,light)
            for j in range(12):
                a=j*math.tau/12;s.rod([(10*math.cos(a),-25,10*math.sin(a)),(10*math.cos(a),16,10*math.sin(a))],.4,dark)
        elif k in ('apatite','dioptase','vanadinite'):
            configs={'apatite':[(-10,-20,0,10,35),(11,-19,3,8,27)],'dioptase':[(-15,-13,0,6,17),(0,-12,4,8,23),(14,-12,0,5,15)],'vanadinite':[(-15,-11,0,7,17),(0,-10,0,8,21),(14,-10,1,7,15),(-2,-11,13,5,14)]}[k]
            for x,y,z,w,h in configs:_crystal(s,(x,y,z),w,h,6,body)
        elif k=='celestine':
            for j in range(9):_crystal(s,((j-4)*5,-22,math.sin(j)*6),3,27+14*math.cos(j*.7),4,body,'point',(j-4)*.12)
        elif k in ('anatase','scheelite'):
            _crystal(s,(-5,-14,0),11,38,4,body,'bipyramid',-.16)
            if k=='anatase':_crystal(s,(14,-12,5),6,23,4,light,'bipyramid',.35)
        else:
            for j,(x,z,w) in enumerate(((-13,0,9),(6,0,12),(15,12,6))):_crystal(s,(x,-13,z),w,w*1.8,4,body,'bipyramid',j*.3)
    elif k in ('pyrite','fluorite','galena','halite','bismuth'):
        if k in ('halite','bismuth'):
            for j in range(8):
                size=39-j*4;yy=-20+j*4
                tint=(body,light,dark,light)[j%4] if k=='bismuth' else body if j%2 else light
                for dx,dz,ww,dd in ((0,-size/2,size,2.3),(0,size/2,size,2.3),(-size/2,0,2.3,size),(size/2,0,2.3,size)):
                    s.add(_transformed(box((ww,3,dd),.05,1),(dx,yy,dz)),tint,metal=.2,rough=.43)
        else:
            cfg={'pyrite':[(-12,-15,0,23,.15),(10,-7,1,21,-.3),(1,10,-1,16,.3)],'fluorite':[(-12,-13,0,26,.1),(12,-1,-3,22,.15),(5,-14,13,14,-.15)],'galena':[(0,-12,0,34,0),(-14,9,0,16,0),(15,-4,12,15,0)]}[k]
            for j,(x,y,z,w,a) in enumerate(cfg):
                s.add(_transformed(box((w,w,w),.08,1),(x,y,z),angle=a),body if j!=2 else light,metal=.2,rough=.48)
                if k in ('pyrite','galena'):
                    for q in range(7):s.rod([(x-w*.4+q*w*.13,y-w*.4,z+w*.51),(x-w*.4+q*w*.13,y+w*.4,z+w*.51)],.18,dark)
    elif k in ('calcite','rhodochrosite'):
        for j,(x,y,z) in enumerate(((-10,-22,0),(12,-12,2),(4,7,-1))):
            _crystal(s,(x,y,z),10 if j<2 else 7,22,4,body,'rhombo',j*.17)
            if k=='rhodochrosite':
                for t in (.3,.6):s.rod([(x-9+5*t,y+22*t,z+10),(x+9+5*t,y+22*t,z+10)],.8,light)
    elif k=='garnet':_crystal(s,(0,0,0),13,25,12,body,'garnet')
    elif k in ('gypsum','kyanite','stibnite','aragonite','rutile','strontianite'):
        n={'gypsum':2,'kyanite':5,'stibnite':11,'aragonite':6,'rutile':5,'strontianite':24}[k]
        for j in range(n):
            a=(j-(n-1)/2)*(.38 if n<12 else .065);h=40+(j%3-1)*5
            width=9 if k=='gypsum' else 5 if k=='kyanite' else 1.3 if k=='strontianite' else 2.4
            mesh=lathe([(0,0),(width,0),(width,h*.85),(0,h)],4 if k!='aragonite' else 6,smooth=False)
            mesh=_transformed(mesh,((j-(n-1)/2)*1.6,-22,0),(.22 if k in ('gypsum','kyanite') else 1,1,1),a)
            s.add(mesh,body if j%3 else light,metal=.10,rough=.48)
            if k=='kyanite':s.rod([((j-2)*3,-20,3),((j-2)*7,15,3)],.3,dark)
        if k=='rutile':
            _crystal(s,(10,-8,1),3,32,4,light,'point',-.9)
    elif k in ('malachite','smithsonite','chrysocolla','goethite','bornite'):
        for j in range(14 if k!='bornite' else 7):
            a=j*2.399;rr=17*math.sqrt((j+.5)/14);x=math.cos(a)*rr;y=math.sin(a)*rr*.7;z=math.sin(j)*3
            if k=='goethite':
                _variable_rod(s,[(x,-22,z),(x,-4,z),(x,y+17,z)],[3.5,4,2],body);s.ell((x,y+17,z),(2.5,3,2.5),dark)
            else:
                rad=8 if k!='bornite' else 13;s.ell((x,y,z),(rad,rad*.8,rad*.65),body if j%3 else light)
                if k=='malachite':
                    for rr2 in (rad*.4,rad*.7):_growth_ring(s,(x,y,z+rad*.62),rr2,rr2*.8,light if rr2>rad*.5 else dark,.75)
                elif k=='bornite':s.ell((x+2,y+3,z+rad*.5),(rad*.65,rad*.4,1.5),light if j%2 else dark)
                elif k=='chrysocolla':s.rod([(x-4,y,z+5),(x,y+4,z+6),(x+4,y+2,z+5)],.65,dark)
    elif k in ('hematite','azurite','lepidocrocite','molybdenite','barite','wulfenite'):
        n=13 if k!='wulfenite' else 6
        for j in range(n):
            a=j*2.399;rr=5+math.sqrt(j)*3;x=math.cos(a)*rr;y=math.sin(a)*rr;z=-j*.5
            if k=='molybdenite':
                s.add(_transformed(lathe([(0,0),(17-j*.4,0),(17-j*.4,1.5),(0,1.5)],6,False),(j*.5-3,-18+j*3,0),angle=j*.13),body if j%3 else light,metal=.2,rough=.45)
            else:
                w=14 if k in ('hematite','barite') else 10;h=17 if k!='wulfenite' else 19
                s.add(_transformed(box((w,h,1.5 if k!='azurite' else 5),.08,1),(x,y,z),angle=a),body if j%4 else light,metal=.1,rough=.5)
                if k=='wulfenite':s.rod([(x,y-h*.45,z+1),(x+w*.4,y-h*.45,z+1),(x+w*.4,y+h*.4,z+1)],.35,light)
    elif k in ('sulfur','sphalerite','chalcopyrite'):
        for j in range(7):
            a=j*2.399;rr=math.sqrt(j)*6;_crystal(s,(math.cos(a)*rr,-18+j%3*5,math.sin(a)*rr),8+j%3,20+j%2*8,4,body if j%3 else light,'bipyramid' if k=='sulfur' else 'tetra',j*.3)
    elif k=='copper':
        for j in range(8):
            a=j*2.399;end=(math.cos(a)*23,-10+j*5,math.sin(a)*10)
            s.rod([(0,-23,0),(math.cos(a)*10,-8+j*2,0),end],1.6,body)
            for sign in (-1,1):s.fin([end,(end[0]+sign*8,end[1]+8,end[2]),(end[0]+sign*5,end[1]-1,end[2])],1,light if j%3==0 else body)
    elif k=='brookite':
        points=[(-14,-25,-4),(14,-25,-4),(18,13,-3),(9,26,0),(-9,26,0),(-18,13,-3),(-14,-25,4),(14,-25,4),(18,13,3),(9,26,3),(-9,26,3),(-18,13,3)]
        s.add(_mineral_hull(points),body)
        for x in (-9,-5,0,5,9):s.rod([(x,-23,4.2),(x,19,4.2)],.55,dark)
    elif k=='cassiterite':
        _crystal(s,(-10,-23,0),11,36,4,body,'point',.52);_crystal(s,(12,-10,0),11,36,4,light,'point',-.52)
    return s

FISH_V4={
 'basking_shark':'head-on conical open feeding mouth with gill rakers and tapered dark body',
 'thresher_shark':'curved whole body with upper caudal lobe as long as torso',
 'goblin_shark':'side head study with long flattened rostrum and protrusible toothed jaw',
 'frilled_shark':'long folded eel-like body with six red frilled gill slits and terminal fins',
 'chimaera':'front-heavy high head and large pectoral wings, single tall dorsal spine and whip tail',
 'bichir':'long armoured body, independent dorsal finlets and paired lobed pectorals',
 'lungfish':'coiled thick trunk, thin filamentous paired fins and continuous dorsal tail',
 'mudskipper':'front perched stance on weight-bearing pectoral fins and protruding paired turret eyes',
 'hatchetfish':'deep silver abdominal keel, tiny back and upward eye, long delicate trailing fins',
 'elephantnose_fish':'vertical-turn profile with downturned electric trunk, high back and caudal peduncle',
 'knifefish':'arched knife-shaped trunk with one continuous long ventral fin and narrow tail',
 'stonefish':'front rocky warty head and upward mouth, tall venomous dorsal spines',
 'batfish':'broad flattened disc with distinct walking limb fins and protruding red lips',
 'trumpetfish':'upright compressed stalk body with long tubular snout and tiny caudal fins',
 'cornetfish':'long diagonal filament body with huge thin snout and forked whip caudal extension',
 'gurnard':'spread bright blue-rimmed wing fins and six separate walking pectoral rays',
 'ribbon_eel':'tall flowing S ribbon with yellow dorsal edging and flared nasal leaflets',
 'paddlefish':'front-oblique long flattened paddle rostrum, wide mouth, barbels and deeply forked tail',
}
_FISH_V4_COLOR={'basking_shark':'42676A','thresher_shark':'315579','goblin_shark':'B66A89','frilled_shark':'5C6563','chimaera':'6F8E91','bichir':'858C36','lungfish':'7E6C46','mudskipper':'8D7540','hatchetfish':'78ADC5','elephantnose_fish':'4D5464','knifefish':'334369','stonefish':'A47455','batfish':'BA744F','trumpetfish':'D7AC3D','cornetfish':'44978B','gurnard':'B85C3A','ribbon_eel':'1E76AA','paddlefish':'477A91'}
for _k,_v in _FISH_V4_COLOR.items():COLORS[_k]='#'+_v

def fish_composition_v4(spec,color):
    k=spec.key;s=Sculpture(color);pale=_hex_rgb('#D1D6AD');ink=_hex_rgb('#192C38');red=_hex_rgb('#B75053');gold=_hex_rgb('#E6BD39')
    if k=='basking_shark':
        s.ell((0,-4,-4),(17,27,12),color)
        # The conical mouth is an annular open funnel, clearly readable head-on.
        s.add(_transformed(lathe([(13,0),(17,6),(15,15),(12,14),(11,5),(4,0)],36),(0,12,7),angle=math.pi/2),pale)
        s.ell((0,16,19),(11,12,1),ink)
        for j in range(15):
            a=j*2*math.pi/15;s.rod([(math.cos(a)*11,16+math.sin(a)*12,20),(math.cos(a)*7,16+math.sin(a)*8,21)],.35,pale)
        for sign in (-1,1):
            s.eye_front(sign*14,25,11,1.3);s.fin([(sign*13,0,0),(sign*29,-13,1),(sign*9,-8,0)],1.2,color)
            for j in range(5):s.rod([(sign*(13+j*.4),3-j*2,8),(sign*17,-3-j*2,5)],.7,ink)
        s.fin([(-3,-26,0),(-16,-35,0),(0,-31,0),(12,-33,0),(5,-25,0)],1.3,color)
    elif k=='thresher_shark':
        _side_fish(s,34,7,5,color,pale,color,tail=2)
        _variable_rod(s,[(-30,0,0),(-36,12,0),(-28,28,0),(-10,38,0)],[4,3,1.7,.1],color)
        s.fin([(-28,-1,0),(-38,-10,0),(-30,-7,0)],1.1,color)
        s.fin([(-4,4,0),(0,17,0),(5,6,0)],1.1,color)
    elif k=='goblin_shark':
        s.ell((-7,5,0),(21,13,10),color)
        s.fin([(0,13,5),(37,15,1),(28,10,0),(-1,7,5)],2.4,color)
        s.ell((16,-5,8),(18,4,5),_hex_rgb('#CF9296'),angle=-.20)
        s.rod([(2,0,13),(17,-5,14),(32,-3,9)],1.8,pale)
        for j in range(11):s.cone((6+j*2.2,-5+j*.17,14),.5,3.5,pale,6)
        s.eye_side(-1,13,9,1.6)
        for j in range(5):s.rod([(-21+j*2,5,8),(-24+j*2,-3,7)],.55,red)
    elif k in ('frilled_shark','lungfish','ribbon_eel'):
        pts=[(-13,-29,0),(-22,-16,0),(-7,-3,0),(12,5,0),(20,18,0),(13,29,0)]
        radii=[.6,3,5,6,6.5,7] if k!='ribbon_eel' else [.3,1.7,2.2,2.7,3,3.8]
        _variable_rod(s,pts,radii,color);s.ell((11,30,0),(8,5,5),color);s.eye_side(14,32,4,1.1)
        if k=='ribbon_eel':
            s.rod([(x,y+4,z) for x,y,z in pts],.9,gold)
            for sign in (-1,1):s.fin([(13,31,sign*2),(23,38,sign*3),(17,29,sign*3)],.65,gold)
            s.ell((18,29,3),(5,1,2),ink)
        elif k=='frilled_shark':
            for j in range(6):s.rod([(14+j*.8,17+j*1.6,4),(20+j*.5,16+j*1.6,3)],.75,red)
            for j in range(7):s.cone((7+j*1.3,27,4.6),.35,2,pale,5)
            s.fin([(-13,-28,0),(-26,-31,1),(-22,-17,0)],1.1,color)
        else:
            for x,y in ((10,16),(-4,-3)):
                for sign in (-1,1):s.rod([(x,y,sign*2),(x+sign*17,y-7,sign*5),(x+sign*20,y-19,sign*3)],.7,pale)
            for j in range(24):s.ell((math.sin(j)*4+2,6+j*.7,5),(.6,.4,.3),ink)
    elif k=='chimaera':
        s.ell((7,9,0),(13,18,10),color);s.ell((11,22,2),(10,9,8),pale)
        for sign in (-1,1):
            s.eye_front(sign*7,24,8,2);s.fin([(sign*10,13,0),(sign*31,-1,0),(sign*22,-12,1),(sign*5,0,0)],1.4,color)
        _variable_rod(s,[(0,0,0),(-7,-18,0),(-16,-33,0),(-27,-38,0)],[8,4,1.6,.1],color)
        s.fin([(-1,12,-1),(-10,35,-1),(-12,18,0)],1.1,ink)
        s.rod([(-6,20,0),(-9,38,0)],.7,pale)
    elif k=='bichir':
        _variable_rod(s,[(-33,-4,0),(-18,-1,0),(0,1,0),(21,2,0)],[1.7,5,6,6],color)
        s.ell((24,3,0),(10,5,5),color);s.eye_side(29,5,4,1.1)
        for j in range(10):s.fin([(-25+j*4,3,0),(-23+j*4,12,0),(-20+j*4,3,0)],.7,gold)
        for sign in (-1,1):s.ell((12,-4,sign*5),(6,3,5),pale,angle=sign*.4)
        s.fin([(-31,-3,0),(-40,3,0),(-40,-8,0),(-31,-7,0)],1.2,color)
        for j in range(45):s.ell((-24+j%15*3,-2+j//15*2,4),(.7,.5,.3),ink)
    elif k=='mudskipper':
        s.ell((0,-7,0),(17,13,10),color);s.ell((0,8,3),(15,10,10),color)
        for sign in (-1,1):
            s.ell((sign*8,19,3),(4,6,5),gold);s.eye_front(sign*8,20,7,2.5)
            s.rod([(sign*13,-2,3),(sign*22,-13,6),(sign*28,-15,9)],2.6,color)
            s.fin([(sign*21,-12,5),(sign*32,-14,11),(sign*29,-19,9),(sign*19,-16,5)],1.2,gold)
        s.rod([(-8,5,12),(0,3,14),(8,5,12)],.7,ink)
        s.rod([(-4,-16,-3),(-20,-23,-4),(-31,-19,-4)],4,color)
        s.fin([(-15,-20,-3),(-23,-31,-4),(-32,-25,-4)],1,color)
    elif k=='hatchetfish':
        s.fin([(-18,12,0),(12,14,0),(23,6,0),(7,-22,0),(-14,-16,0)],4,color)
        s.eye_side(13,13,4,3);s.ell((21,12,2),(4,1.5,2),ink)
        s.fin([(-15,8,0),(-28,16,0),(-27,5,0)],.7,pale)
        for j in range(4):s.rod([(-3+j*4,-15,1),(-9+j*3,-34,1)],.4,pale)
        for j in range(7):s.ell((-12+j*4,-13+abs(3-j),4.1),(.8,.8,.4),gold)
    elif k=='elephantnose_fish':
        s.ell((-3,2,0),(14,24,7),color,angle=-.24);s.ell((7,20,0),(9,9,7),color)
        _variable_rod(s,[(13,18,3),(21,9,4),(21,-4,4),(13,-12,4)],[3,2,1.3,.6],pale)
        s.eye_side(10,25,6,1.4);s.rod([(-10,-16,0),(-21,-29,0)],3,color)
        s.fin([(-21,-27,0),(-31,-26,0),(-28,-36,0),(-19,-31,0)],1,pale)
        s.fin([(-12,3,0),(-22,-5,0),(-17,-16,0)],.9,color)
    elif k=='knifefish':
        s.fin([(-34,2,0),(-19,10,0),(7,13,0),(27,8,0),(30,1,0),(10,-5,0),(-22,-8,0)],4,color)
        s.eye_side(24,9,4,1.4)
        for j in range(24):
            x=-29+j*2.25;y=-7+math.sin(j*.25)*2
            s.fin([(x,y,0),(x+1,y-8-math.sin(j*.2)*3,0),(x+3,y-7,0),(x+2,y,0)],.6,_hex_rgb('#657BA6'))
        s.rod([(-34,2,0),(-44,-5,0)],1.4,pale)
    elif k=='stonefish':
        s.ell((0,-5,0),(26,17,15),color);s.ell((0,0,10),(21,11,8),_hex_rgb('#80594C'))
        for sign in (-1,1):s.ell((sign*13,11,8),(5,6,4),color);s.eye_front(sign*13,13,11,1.8)
        s.rod([(-12,2,17),(0,6,19),(12,2,17)],1.9,ink)
        for j in range(11):s.cone((-22+j*4.4,10,0),1.7,8+j%3*3,color,7)
        for j in range(45):
            a=j*2.399;s.ell((math.cos(a)*22,math.sin(a*1.3)*12,10+math.sin(a)*5),(2.3,2,2),pale if j%5==0 else color)
        for sign in (-1,1):s.fin([(sign*15,-8,0),(sign*34,-15,3),(sign*25,-20,4)],1.5,color)
    elif k=='batfish':
        s.fin([(-24,-1,0),(-16,21,0),(0,29,0),(16,21,0),(24,-1,0),(9,-19,0),(-9,-19,0)],4,color)
        for sign in (-1,1):
            s.eye_front(sign*8,17,5,1.8);s.rod([(sign*17,-6,0),(sign*27,-16,3),(sign*31,-23,4)],2.3,pale)
            s.fin([(sign*26,-18,2),(sign*35,-22,5),(sign*27,-26,4)],1.2,color)
        s.ell((0,8,5),(7,2.4,2.2),red);s.rod([(0,-16,0),(0,-32,0)],3,color)
    elif k in ('trumpetfish','cornetfish'):
        pts=[(-7,-33,0),(-2,-15,0),(3,4,0),(7,25,0)] if k=='trumpetfish' else [(-37,-17,0),(-18,-7,0),(4,4,0),(29,18,0)]
        _variable_rod(s,pts,[2,3.2,2.2,1.5],color)
        s.ell(pts[-1],(3,3,2.5),pale);s.eye_side(pts[2][0]+1,pts[2][1]+1,2,1.0)
        x,y,z=pts[0];s.fin([(x,y,0),(x-9,y-9,0),(x+2,y-6,0),(x+6,y-12,0),(x+2,y+2,0)],1,color)
        if k=='cornetfish':s.rod([(x-5,y-5,0),(x-18,y-7,0)],.45,gold)
        for sign in (-1,1):s.fin([(pts[1][0],pts[1][1],0),(pts[1][0]+sign*8,pts[1][1]+2,1),(pts[1][0]+sign*4,pts[1][1]-4,0)],.6,pale)
    elif k=='gurnard':
        s.ell((0,2,0),(8,22,6),color);s.ell((0,20,2),(10,9,7),color)
        for sign in (-1,1):
            s.eye_front(sign*6,25,6,1.6)
            s.fin([(sign*6,9,0),(sign*33,11,0),(sign*31,-11,0),(sign*17,-19,0),(sign*5,-7,0)],1.2,_hex_rgb('#255D85'))
            s.rod([(sign*33,11,1),(sign*31,-11,1),(sign*17,-19,1)],1.1,_hex_rgb('#29A6BA'))
            for j in range(5):s.rod([(sign*7,7,1),(sign*(15+j*4),-15+j*4,1)],.5,gold)
            for j in range(3):s.rod([(sign*8,12-j*3,2),(sign*(17+j*3),-1-j*6,5)],.8,color)
        s.fin([(-2,-19,0),(-10,-31,0),(10,-31,0),(2,-19,0)],1,color)
    elif k=='paddlefish':
        s.ell((0,-5,0),(12,22,8),color);s.ell((0,12,1),(13,10,8),color)
        s.fin([(-7,15,5),(-9,40,4),(0,46,4),(9,40,4),(7,15,5)],2.6,pale)
        s.ell((0,12,9),(9,3,1),ink)
        for sign in (-1,1):
            s.eye_front(sign*11,17,5,1.2);s.fin([(sign*9,2,0),(sign*26,-11,0),(sign*9,-7,0)],1.2,color)
            s.rod([(sign*5,21,7),(sign*6,16,10)],.5,pale)
        s.fin([(-3,-25,0),(-18,-38,0),(0,-31,0),(13,-35,0),(3,-25,0)],1.3,color)
    return s


MARINE_V4={
 'sea_anemone':'broad oral disc with three concentric ranks of individually tapered waving tentacles and folded muscular column',
 'brain_coral':'hemispherical hard coral skeleton with continuous convoluted valley and ridge maze',
 'staghorn_coral':'three-dimensional dichotomous antler branches, blunt white growing tips and side corallites',
 'sea_fan':'wide upright red reticulate fan with connected crossing branches and a short basal holdfast',
 'tube_sponge':'three unequal open hollow purple tubes with gold pore walls and visible recessed central cavities',
 'nudibranch':'low blue gastropod with orange-edged undulating mantle, front rhinophores and rear branching gill crown',
 'basket_star':'central disc and five repeatedly bifurcating curled branched arms, open basket-like silhouette',
 'feather_star':'raised central cup with ten curved pinnate arms and grasping basal cirri',
 'sea_pen':'upright pink axial stalk with ranked feather-like polyp-bearing pinnae and buried peduncle',
 'sea_pansy':'flat kidney-shaped purple colonial disc with central stalk and distinct tiny raised polyps',
 'sea_pork':'orange lobed encrusting ascidian colony with repeated stellate siphon apertures',
 'sea_squirt':'single asymmetrical leathery tunic with a tall oral siphon and shorter lateral atrial siphon',
 'salp':'curved chain of transparent barrel zooids with separate transverse muscle bands and orange gut nuclei',
 'pyrosome':'large open tubular colony with visible central lumen and dense separate zooid apertures',
 'venus_girdle':'long undulating flattened ribbon comb jelly with continuous twin comb-row margins',
 'spanish_dancer':'broad red swimming nudibranch with strongly folded skirt margin and central feather gill crown',
 'sea_hare':'crouched purple sea slug with folded parapodia, long rabbit-ear rhinophores and broad head tentacles',
 'chiton':'elongate oval mollusc with eight overlapping transverse shell plates and granular girdle',
 'shipworm':'long vermiform bivalve within opened wood tunnel, reduced boring valves at head and paired posterior siphons',
 'goose_barnacle':'three flexible orange stalks with five distinct pale shell plates and visible feeding cirri',
 'acorn_barnacle':'cluster of six ridged conical shells with dark opercular apertures and hinged central plates',
 'mantis_shrimp':'curved segmented body with stalked compound eyes, massive folded striking clubs and broad uropod fan',
 'isopod':'flattened giant isopod with seven overlapping broad tergites, fourteen walking legs and pleotelson',
}
_MARINE_V4_ART={
 'sea_anemone':('A54195','E38246','2C8B87'),'brain_coral':('3A9978','B5B848','255B65'),
 'staghorn_coral':('C46B39','E5B86B','8F4B38'),'sea_fan':('BE3D50','E17A5B','71364E'),
 'tube_sponge':('7A45A5','C79640','372A62'),'nudibranch':('256EB4','E6A535','173C70'),
 'basket_star':('874DA8','D6A75C','4A3982'),'feather_star':('9F3F72','D67A43','523E76'),
 'sea_pen':('BD5B87','E3A074','6F3D74'),'sea_pansy':('6D4DA1','AD72B1','D6AF57'),
 'sea_pork':('C87B32','E7AA49','8B4B30'),'sea_squirt':('B17C3D','D5AC57','5F5C3A'),
 'salp':('2B91A5','8BC7B8','D68B3D'),'pyrosome':('B65B9C','DF9BB8','714F9F'),
 'venus_girdle':('1F93B3','795EB7','E1B95B'),'spanish_dancer':('C9324D','EE8B65','6A3873'),
 'sea_hare':('855297','BE7D97','563D73'),'chiton':('5B6E5A','B88746','324C55'),
 'shipworm':('C9B477','886137','E2D0A0'),'goose_barnacle':('C67B3F','D7C390','506D79'),
 'acorn_barnacle':('A69765','D6C58E','42605C'),'mantis_shrimp':('269B86','D87336','4E58A4'),
 'isopod':('596F82','9AA48C','35435D')}
for _k,_p in _MARINE_V4_ART.items():COLORS[_k]='#'+_p[0]

def marine_composition_v4(spec,color):
    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _MARINE_V4_ART[k]));ink=_hex_rgb('#1B3240')
    if k=='sea_anemone':
        s.add(lathe([(0,-20),(11,-20),(13,-8),(17,0),(18,4),(0,4)],32),dark)
        s.ell((0,4,0),(19,2,19),body);s.ell((0,6,0),(5,.7,4),ink)
        for j in range(48):
            a=j*2.399;rr=7+j%3*5;h=11+j%7*2
            pts=[(math.cos(a)*rr,5,math.sin(a)*rr),(math.cos(a)*(rr+4),5+h*.6,math.sin(a)*(rr+4)),(math.cos(a+.15)*(rr+2),5+h,math.sin(a+.15)*(rr+2))]
            _variable_rod(s,pts,[1.4,1,.15],body if j%3 else light)
    elif k=='brain_coral':
        s.ell((0,-4,0),(25,19,21),dark)
        for j in range(10):
            z=(j-4.5)*4.0;limit=24*math.sqrt(max(.05,1-(z/22)**2));pts=[]
            for x in np.linspace(-limit,limit,55):
                zz=z+math.sin(x*.65+j)*1.4;yy=-4+19*math.sqrt(max(.02,1-(x/26)**2-(zz/23)**2))
                pts.append((x,yy,zz))
            s.rod(pts,1.2,body);s.rod([(x,y+.4,z+.65) for x,y,z in pts],.35,light)
        s.parts=_b03_tilt(s.parts,.60)
    elif k=='staghorn_coral':
        def br(p,vec,rr,depth):
            q=np.array(p)+np.array(vec);s.rod([p,q],rr,body)
            if depth:
                for sign in (-1,1):br(q,(vec[0]*.3+sign*7,vec[1]*.7,vec[2]*.4+sign*4),rr*.63,depth-1)
            else:s.ell(q,(rr,rr*1.2,rr),light)
        for x,z in ((-9,-3),(7,0),(0,9)):br((x,-25,z),(x*.3,22,z*.4),2.8,3)
    elif k=='sea_fan':
        s.rod([(0,-30,0),(0,-14,0)],2.5,dark)
        for j in range(11):
            x=(j-5)*4.6;y=-14;endY=25-abs(j-5)*2
            pts=[(0,-14,0),(x*.6,0,math.sin(j)*2),(x,endY,math.sin(j)*3)];s.rod(pts,1.0,body)
        for row in range(8):
            yy=-8+row*4.5;span=17+5*math.sin(row*.4)
            s.rod([(x,yy+2*math.sin(x*.3+row),math.sin(x*.2)*2) for x in np.linspace(-span,span,35)],.65,body if row%3 else light)
    elif k=='tube_sponge':
        for x,y,z,rr,hh in ((-15,-22,-1,8,34),(4,-23,0,10,49),(18,-21,9,7,27)):
            s.add(_transformed(lathe([(rr*.6,0),(rr,0),(rr*1.15,hh),(rr*.75,hh),(rr*.62,5)],28),(x,y,z)),body)
            C.ring(s,(x,y+hh,z),rr*.94,rr*.94,1.0,'xz',light)
            s.ell((x,y+5,z),(rr*.58,.5,rr*.58),ink)
            for j in range(12):
                a=j*2.4;s.ell((x+math.cos(a)*rr,y+8+j%6*4,z+math.sin(a)*rr),(.5,.7,.5),light)
    elif k in ('nudibranch','spanish_dancer','sea_hare'):
        if k=='sea_hare':
            s.ell((-4,-4,0),(22,14,13),body);s.ell((18,4,1),(12,9,8),body)
            for sign in (-1,1):
                s.fin([(-19,1,sign*9),(-12,19,sign*8),(4,15,sign*9),(15,1,sign*8)],1.8,light)
                _variable_rod(s,[(20,8,sign*4),(22,22,sign*5),(16,28,sign*6)],[2.4,1.7,.3],body)
                s.rod([(25,3,sign*5),(35,9,sign*8)],1.7,light)
            s.eye_side(25,10,6,1)
        else:
            s.ell((0,0,0),(24,5,10),body)
            for sign in (-1,1):
                pts=[]
                for x in np.linspace(-26,26,60):
                    w=math.sqrt(max(.05,1-(x/27)**2))* (20 if k=='spanish_dancer' else 12)
                    pts.append((x,2+math.sin(x*.55)* (5 if k=='spanish_dancer' else 2),sign*w))
                for j in range(len(pts)-1):s.fin([(pts[j][0],0,0),pts[j],pts[j+1],(pts[j+1][0],0,0)],.8,body)
                s.rod(pts,.8,light)
            for sign in (-1,1):s.rod([(18,4,sign*4),(20,14,sign*4)],1.3,light)
            for j in range(8):
                a=j*math.tau/8;tip=(-12+math.cos(a)*7,14,math.sin(a)*7)
                s.rod([(-12,4,0),tip],.8,light)
                for q in range(4):s.rod([(-12+math.cos(a)*q*1.4,6+q*1.5,math.sin(a)*q*1.4),(tip[0]+math.cos(a+.7)*3,8+q*2,tip[2]+math.sin(a+.7)*3)],.4,light)
        s.parts=_b03_tilt(s.parts,.65)
    elif k=='basket_star':
        s.ell((0,0,0),(7,7,3),body)
        def arm(p,ang,length,depth):
            q=np.array(p)+np.array([math.cos(ang)*length,math.sin(ang)*length,math.sin(ang*2)])
            s.rod([p,q],.35+depth*.32,body if depth else light)
            if depth:
                for sign in (-1,1):arm(q,ang+sign*.55,length*.57,depth-1)
            else:s.rod([q,q+np.array([math.cos(ang+.8)*2,math.sin(ang+.8)*2,0])],.3,light)
        for j in range(5):arm((0,0,0),j*math.tau/5,12,4)
    elif k=='feather_star':
        s.ell((0,0,0),(4,5,4),dark)
        for j in range(10):
            a=j*math.tau/10;pts=[]
            for t in np.linspace(0,1,23):pts.append((math.cos(a+t*.4)*t*29,math.sin(a+t*.4)*t*29,math.sin(t*math.pi)*3))
            s.rod(pts,.7,body)
            for q in range(2,22):
                x,y,z=pts[q];a2=a+q*.018
                for sign in (-1,1):s.rod([(x,y,z),(x+math.cos(a2+sign*1.1)*4,y+math.sin(a2+sign*1.1)*4,z+.5)],.25,light)
        for j in range(10):a=j*2.4;s.rod([(0,0,-2),(math.cos(a)*8,math.sin(a)*8,-7)],.5,dark)
    elif k=='sea_pen':
        s.rod([(0,-31,0),(0,30,0)],2,body)
        for j in range(14):
            y=-18+j*3.1;w=15*math.sin((j+2)/18*math.pi)
            for sign in (-1,1):
                s.fin([(0,y,0),(sign*w,y+7,0),(sign*(w+2),y+3,1),(0,y-2,0)],1,body)
                for q in range(5):s.ell((sign*w*q/5,y+q*.8,1.4),(.7,.9,.5),light)
    elif k=='sea_pansy':
        s.ell((0,0,0),(25,19,3.5),body);s.ell((0,-17,0),(7,6,4),dark)
        for j in range(60):
            a=j*2.399;rr=math.sqrt((j+.5)/60);x=math.cos(a)*23*rr;y=math.sin(a)*16*rr
            s.rod([(x,y,3),(x,y,5)],.4,light)
            for q in range(5):aa=q*math.tau/5;s.rod([(x,y,5),(x+math.cos(aa)*1,y+math.sin(aa),5.5)],.18,light)
    elif k=='sea_pork':
        for j in range(14):
            a=j*2.399;rr=18*math.sqrt((j+.5)/14);x=math.cos(a)*rr;y=math.sin(a)*rr*.7
            s.ell((x,y,0),(8,7,5),body)
            for q in range(6):
                aa=q*math.tau/6;s.ell((x+math.cos(aa)*3,y+math.sin(aa)*3,4.5),(.6,.9,.4),dark)
            s.ell((x,y,5),(.9,.9,.4),ink)
    elif k=='sea_squirt':
        s.ell((0,-6,0),(17,23,13),body)
        for pos,rr,hh in (((-5,12,0),8,17),((13,4,0),6,14)):
            s.add(_transformed(lathe([(rr,0),(rr,hh),(rr*.65,hh),(rr*.60,2)],24),pos),body)
            C.ring(s,(pos[0],pos[1]+hh,pos[2]),rr*.8,rr*.8,.7,'xz',light)
            s.ell((pos[0],pos[1]+2,pos[2]),(rr*.5,.5,rr*.5),ink)
        for j in range(12):s.rod([(-14+j*2,-23,7),(-17+j*2,6,8)],.35,dark)
    elif k=='salp':
        for j in range(6):
            x=math.sin(j*.8)*12;y=-29+j*11
            s.add(_transformed(lathe([(5,-5),(7,-3),(7,4),(5,6),(4,6),(5,3),(5,-3),(4,-5)],20),(x,y,0)),body)
            for q in range(3):C.ring(s,(x,y-3+q*3,0),7,7,.55,'xz',light)
            s.ell((x+3,y,4),(2,2,1.5),dark)
    elif k=='pyrosome':
        s.add(lathe([(12,-28),(15,-25),(15,25),(12,29),(10,29),(11,-22)],32),body)
        for j in range(90):
            a=j*2.399;y=-24+(j%15)*3.5;x=math.cos(a)*15;z=math.sin(a)*15
            s.ell((x,y,z),(1.1,1.6,1.1),light)
        C.ring(s,(0,29,0),11,11,1,'xz',dark)
    elif k=='venus_girdle':
        pts=[(math.sin(t*.12)*18,t,math.cos(t*.1)*4) for t in np.linspace(-35,35,90)]
        for j in range(len(pts)-1):
            x,y,z=pts[j];xx,yy,zz=pts[j+1];w=4.5+math.sin(y*.2)*1
            s.fin([(x-w,y,z),(x+w,y,z),(xx+w,yy,zz),(xx-w,yy,zz)],.4,body)
        for sign in (-1,1):s.rod([(x+sign*5,y,z+.5) for x,y,z in pts],.6,light if sign<0 else dark)
    elif k=='chiton':
        s.ell((0,0,0),(17,29,5),light)
        for j in range(8):
            y=-23+j*6.5;w=12*math.sqrt(max(.12,1-(y/31)**2));s.ell((0,y,4),(w,4.6,5),body)
            s.rod([(-w,y,6),(0,y+2,9),(w,y,6)],.65,dark)
        for j in range(80):
            a=j*math.tau/80;s.ell((math.cos(a)*16,math.sin(a)*28,3),(.7,.7,.6),dark)
    elif k=='shipworm':
        # Two wood halves expose the burrow, not a generic white worm on a stand.
        for sign in (-1,1):s.add(_transformed(box((9,62,10),1.4,3),(sign*12,0,-5)),light)
        pts=[(math.sin(j*.22)*5,j*1.4-28,0) for j in range(41)];s.rod(pts,2.1,body)
        for sign in (-1,1):s.ell((sign*3,-29,1),(4,5,3),dark);s.rod([(0,28,0),(sign*4,38,0)],.7,body)
        for j in range(7):s.rod([(-15,-27+j*9,1),(-9,-23+j*9,1)],.5,dark)
    elif k=='goose_barnacle':
        for x,y,ang in ((-16,-4,-.2),(0,8,.1),(18,-9,.25)):
            s.rod([(x*.4,-29,0),(x-3,-12,0),(x,y,0)],2.7,body)
            s.fin([(x-7,y+2,2),(x-8,y+16,2),(x,y+25,2),(x+8,y+16,2),(x+7,y+2,2)],3,light)
            s.rod([(x,y+3,5),(x,y+24,5)],.6,dark)
            s.rod([(x-7,y+10,5),(x,y+15,5),(x+7,y+10,5)],.5,dark)
            for j in range(7):s.rod([(x+3,y+16,4),(x+13,y+17+j,5),(x+18,y+11+j,4)],.3,dark)
    elif k=='acorn_barnacle':
        for j,(x,y,z,rr) in enumerate(((-16,-14,0,10),(3,-12,0,12),(17,-7,-4,8),(-7,8,-3,9),(11,15,-5,9),(-21,14,-6,7))):
            s.add(_transformed(lathe([(rr,0),(rr*.5,rr*1.5),(rr*.34,rr*1.5),(rr*.5,3)],6,False),(x,y,z),angle=0),body)
            s.ell((x,y+rr*1.4,z),(rr*.4,.6,rr*.4),ink)
            for q in range(6):a=q*math.tau/6;s.rod([(x+rr*math.cos(a),y,z+rr*math.sin(a)),(x+rr*.5*math.cos(a),y+rr*1.5,z+rr*.5*math.sin(a))],.45,light)
        s.parts=_b03_tilt(s.parts,.9)
    elif k=='mantis_shrimp':
        for j in range(9):
            x=math.sin(j*.23)*7;y=15-j*5;s.ell((x,y,0),(8-j*.3,3.8,5),body)
            s.rod([(x-6,y+2,4),(x,y+3,5),(x+6,y+2,4)],.55,dark)
        s.ell((0,20,1),(9,8,6),body)
        for sign in (-1,1):
            s.rod([(sign*4,24,1),(sign*9,32,3)],1.1,light);s.ell((sign*10,33,3),(4,2.5,3),dark);s.ell((sign*11,33,5),(1.6,1.4,.8),ink)
            s.rod([(sign*7,14,2),(sign*18,23,4),(sign*21,10,5)],2.4,body);s.ell((sign*21,10,5),(4,7,4),light)
            for j in range(6):s.rod([(sign*7,5-j*4,0),(sign*16,3-j*4,3),(sign*17,-2-j*4,4)],.85,light)
            s.fin([(6,-22,0),(sign*20,-30,1),(6,-33,1),(3,-24,0)],1,dark)
        s.rod([(-3,26,1),(-18,37,1)],.5,light);s.rod([(3,26,1),(22,39,1)],.5,light)
    elif k=='isopod':
        s.ell((0,23,0),(11,7,5),body)
        for j in range(7):
            y=15-j*5.8;w=15+3*math.sin(j*.4);s.ell((0,y,0),(w,4.5,7),body)
            s.rod([(-w,y,4),(0,y+2,7),(w,y,4)],.6,light)
            for sign in (-1,1):s.rod([(sign*w*.8,y,0),(sign*(w+7),y-3,2),(sign*(w+10),y-9,3)],1,dark)
        s.ell((0,-27,0),(16,7,4),body)
        for sign in (-1,1):s.eye_front(sign*7,26,4,1.7);s.rod([(sign*7,27,1),(sign*15,37,1),(sign*25,37,2)],.65,light)
    return s


BIRD_V4={
 'eagle':'front three-quarter soaring eagle with broad fingered wings, hooked beak and tucked yellow talons',
 'falcon':'perched compact falcon with long folded pointed wings, dark moustachial stripe and barred breast',
 'vulture':'spread-wing soaring vulture with small bare head, long neck ruff and contrasting flight feathers',
 'albatross':'gliding whole body with extremely long narrow tapered wings and long hooked yellow bill',
 'pelican':'large head and long bill with expanded orange gular pouch over short neck and shoulder',
 'flamingo':'full side flamingo with pink wing panel, S-shaped neck, black hooked bill and one bent leg',
 'heron':'stalking body with folded angular S neck, long spear bill, raised crest and long planted legs',
 'crane':'courtship full body with lifted wings, red crown, elongated tertial feathers and spread long legs',
 'stork':'upright nest stance with long straight red bill, black folded primaries and red legs',
 'ibis':'bent feeding stance, white wing, bare red face and long strongly curved dark bill',
 'spoonbill':'head-on white wader with flat long black spatulate bill and nape crest',
 'swan':'floating side body with high arched S neck, folded raised wings and orange bill',
 'goose':'diagonal flying goose with extended neck, broad swept wings and patterned grey back',
 'duck':'low swimming mallard with glossy green head, narrow white collar, chestnut breast and blue speculum',
 'mandarin_duck':'floating mandarin with raised orange sail feathers, white brow and green-red crested head',
 'ostrich':'complete running whole body with huge feathered torso, long bare neck and powerful two-toed legs',
 'emu':'upright shaggy narrow-backed whole body with drooping brown feather mantle, turquoise head and long legs',
 'kiwi_bird':'low walking pear-shaped feathered body, tiny wings, stout feet and long slender probing bill',
 'peacock':'frontal displaying peacock with radiating blue-green eyespotted train and cobalt narrow neck',
 'turkey':'frontal strutting turkey with broad banded tail fan, drooped side wings, blue face and red snood',
 'pheasant':'long-tailed side pheasant perched with green head, white neck ring and patterned copper wing',
 'quail':'round low ground quail with short pointed tail, small head and alternating cream chest chevrons',
 'secretary_bird':'tall ground-striking raptor with raised long leg, black feather quills behind head and long tail streamers',
}
_BIRD_V4_ART={
 'eagle':('754D32','B28D43','263B49'),'falcon':('36576F','C6AB70','253543'),
 'vulture':('4C4439','AE9F6C','984D3B'),'albatross':('AEBDB7','355265','D4AC44'),
 'pelican':('B8C0A7','CF8A31','3B7786'),'flamingo':('D36B8B','EC9A87','3E3746'),
 'heron':('547C91','BECAAD','334A5E'),'crane':('B9C4B4','263C4B','BA383A'),
 'stork':('B6C4B6','293C4C','CB5937'),'ibis':('C1C6AC','B94B43','314656'),
 'spoonbill':('C4CBB6','D2BA61','334958'),'swan':('CBD0B9','E1C98B','D48635'),
 'goose':('71816D','B8BC91','334A4C'),'duck':('237F67','9E5437','355FA2'),
 'mandarin_duck':('CF8132','2B847B','9A3A50'),'ostrich':('37464A','BFA989','D1A372'),
 'emu':('6A5542','287E8D','B0925E'),'kiwi_bird':('8B633A','BB9B58','574632'),
 'peacock':('1B719C','2E996D','C6AC3F'),'turkey':('745035','BE8F49','A83246'),
 'pheasant':('B17432','2D7D6F','934247'),'quail':('A67C42','D8BA77','4B4F42'),
 'secretary_bird':('8B9A92','293E4A','D39A43'),'owl':('9F743B','CFB775','3F4C53'),
 'puffin':('263E4D','C2C7AD','D78635'),'penguin':('283F4B','D1CEAC','C69A36'),
 'cassowary':('2A4448','2C8AA1','C6573E'),'rooster':('AC6531','B73E43','2A7975')}
for _k,_p in _BIRD_V4_ART.items():COLORS[_k]='#'+_p[0]

def _feather_wing(s,anchor,elbow,tip,width,tint,feathers=9,edge=None):
    a=np.array(anchor,float);e=np.array(elbow,float);t=np.array(tip,float)
    s.fin([a,e,t,t+np.array([0,-width,0]),a+np.array([0,-width*.7,0])],1.3,tint)
    for j in range(feathers):
        q=e+(t-e)*(j+.3)/feathers;end=q+np.array([0,-width*(.5+.5*j/feathers),1])
        s.fin([q+np.array([-1,0,0]),q+np.array([1.5,0,0]),end+np.array([1,-1,0]),end+np.array([-1,-1,0])],.65,tint if edge is None or j<feathers//2 else edge)

def _bird_bill(s,start,end,width,tint):
    x,y,z=start;xx,yy,zz=end
    s.fin([(x,y+width,z),(xx,yy,zz),(x,y-width,z)],width*.6,tint)

def _bird_foot(s,hip,knee,ankle,tint):
    s.rod([hip,knee,ankle],.9,tint)
    for j in range(3):s.rod([ankle,(ankle[0]+(j-1)*4,ankle[1]-2,ankle[2]+5)],.5,tint)

def bird_composition_v4(spec,color):
    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _BIRD_V4_ART[k]));ink=_hex_rgb('#1C303D');cream=_hex_rgb('#DCCB91');red=_hex_rgb('#B84236');gold=_hex_rgb('#C89A35')
    if k in ('eagle','vulture','albatross','goose'):
        if k=='goose':
            s.ell((0,0,0),(9,17,6),body,angle=-.4);s.rod([(4,9,0),(17,24,0),(26,29,0)],3.5,body);s.ell((29,30,0),(6,5,4),dark)
            _bird_bill(s,(31,29,2),(40,29,2),2,gold)
            for sign in (-1,1):_feather_wing(s,(sign*5,6,0),(sign*25,19,0),(sign*38,9,0),15,body,10,dark)
        else:
            s.ell((0,-3,0),(7,17,6),body)
            span=51 if k=='albatross' else 36
            for sign in (-1,1):
                _feather_wing(s,(sign*5,4,0),(sign*25,11,0),(sign*span,4 if k=='albatross' else 14,0),6 if k=='albatross' else 17,light if k=='vulture' else body,12,dark)
            if k=='vulture':
                s.rod([(0,10,0),(0,24,0)],2.4,dark);s.ell((0,27,0),(5,6,4),dark);_growth_ring(s,(0,15,1),6,4,light,1.4)
            else:s.ell((0,17,1),(6,7,5),light if k=='albatross' else body)
            _bird_bill(s,(0,18,5),(0,15,16 if k=='albatross' else 11),2.2,gold)
            s.rod([(0,15,15 if k=='albatross' else 10),(0,12,15 if k=='albatross' else 10)],.8,gold)
            for sign in (-1,1):s.eye_front(sign*3.5,21,5,1.2)
        s.fin([(-5,-15,0),(-11,-28,0),(11,-28,0),(5,-15,0)],1.1,dark)
        if k=='eagle':
            for sign in (-1,1):_bird_foot(s,(sign*4,-10,1),(sign*8,-13,3),(sign*6,-18,7),gold)
    elif k=='falcon':
        s.rod([(-22,-24,-2),(24,-24,-2)],2.3,_hex_rgb('#655237'))
        s.ell((0,-4,0),(12,20,8),body);s.ell((4,19,0),(10,9,7),body);s.ell((4,-1,6),(8,16,3),light)
        for sign in (-1,1):
            s.fin([(sign*8,11,2),(sign*15,0,2),(sign*9,-27,1),(sign*2,-8,3)],1.2,dark)
            s.eye_front(4+sign*5,22,6,1.4);s.rod([(4+sign*5,18,7),(4+sign*6,9,7)],1.5,dark)
            _bird_foot(s,(sign*5,-15,0),(sign*7,-21,1),(sign*7,-25,2),gold)
        for j in range(7):s.rod([(-3,-12+j*4,9),(9,-11+j*4,9)],.45,dark)
        _bird_bill(s,(9,18,4),(17,16,4),2.2,gold)
    elif k=='pelican':
        s.ell((-12,-11,0),(16,19,11),body);s.rod([(-11,-3,0),(-9,15,0),(0,26,0)],7,body);s.ell((3,27,0),(10,9,8),body)
        _bird_bill(s,(7,28,4),(42,20,3),2.7,light)
        s.fin([(8,24,5),(42,20,4),(20,-4,6),(5,8,5)],3,light)
        s.rod([(7,24,8),(42,20,6)],.7,dark);s.eye_side(7,31,7,1.8)
    elif k in ('flamingo','heron','crane','stork','ibis','spoonbill','secretary_bird'):
        if k=='flamingo':
            s.ell((-9,0,0),(15,10,8),body);s.ell((-13,2,5),(10,6,2),red)
            s.rod([(1,1,0),(9,7,0),(4,19,0),(9,30,0),(20,31,0)],3,body);s.ell((21,31,0),(5,5,4),body)
            _bird_bill(s,(24,31,2),(28,21,2),2.6,dark)
            _bird_foot(s,(-11,-7,0),(-14,-20,0),(-10,-39,0),light)
            s.rod([(-2,-7,0),(8,-24,0),(-5,-30,0)],.9,light)
        elif k=='heron':
            s.ell((-10,0,0),(17,12,8),body,angle=-.18);s.rod([(1,1,0),(12,9,0),(5,18,0),(15,28,0)],3.3,light);s.ell((18,28,0),(7,5,4),body)
            _bird_bill(s,(22,29,2),(43,25,2),2.1,gold);s.eye_side(19,30,3.5,1.2)
            s.rod([(12,31,0),(0,33,0),(-8,27,0)],1,ink)
            for x in (-16,-4):_bird_foot(s,(x,-7,0),(x+4,-20,0),(x-3,-34,1),gold)
            _feather_wing(s,(-2,4,5),(-16,-4,6),(-31,-9,4),7,dark,6)
        elif k=='crane':
            s.ell((0,-1,0),(10,17,7),body);s.rod([(0,9,0),(4,29,0)],3,body);s.ell((5,31,0),(6,5,4),body);s.ell((5,35,0),(4,1.5,3),dark)
            _bird_bill(s,(9,31,2),(21,29,2),1.9,ink)
            for sign in (-1,1):_feather_wing(s,(sign*6,3,0),(sign*24,21,0),(sign*30,36,0),13,body,9,light)
            _bird_foot(s,(-4,-13,0),(-13,-25,0),(-18,-38,0),ink);_bird_foot(s,(4,-13,0),(14,-19,0),(23,-27,0),ink)
        elif k=='stork':
            s.ell((-5,-2,0),(13,18,8),body);s.rod([(1,11,0),(6,31,0)],3,body);s.ell((7,34,0),(6,5,4),body)
            _bird_bill(s,(11,34,1),(31,29,1),2.1,dark)
            s.fin([(-14,9,5),(-17,-13,5),(0,-22,3),(4,-7,6)],1.5,light)
            for x in (-9,0):_bird_foot(s,(x,-14,0),(x,-26,0),(x+4,-40,0),dark)
            for j in range(8):s.rod([(-27+j*7,-42,0),(-20+j*5,-39,6),(20-j*3,-43,9)],.7,_hex_rgb('#856A37'))
        elif k=='ibis':
            s.ell((-11,-3,0),(16,12,8),body);s.rod([(1,3,0),(11,16,0)],3,body);s.ell((14,17,0),(6,5,4),light)
            s.rod([(19,18,2),(29,13,3),(32,3,3),(30,-4,3)],1.3,dark);s.eye_side(15,20,3.5,1.2)
            for x in (-17,-6):_bird_foot(s,(x,-11,0),(x+4,-22,0),(x+8,-31,0),light)
            s.ell((-15,0,6),(10,7,2),cream)
        elif k=='spoonbill':
            s.ell((0,-7,0),(11,17,7),body);s.rod([(0,7,0),(0,28,0)],3,body);s.ell((0,30,0),(6,5,4),body)
            s.rod([(0,30,5),(0,18,16),(0,6,21)],1.5,dark);s.ell((0,4,21),(5,2.5,1),dark)
            for sign in (-1,1):s.eye_front(sign*3.5,32,3.5,1.1);_bird_foot(s,(sign*5,-18,0),(sign*7,-30,0),(sign*8,-42,0),dark)
            for j in range(7):s.rod([(0,31,-2),((j-3)*2,38+j%3*2,-2)],.65,light)
        else:
            s.ell((0,0,0),(11,17,7),body);s.rod([(0,11,0),(5,29,0)],3.5,body);s.ell((7,32,0),(7,6,4),body);_bird_bill(s,(11,31,2),(19,27,2),2,gold)
            for j in range(8):s.rod([(2,32,-1),(-14+j*2,42+j%3*3,-2)],.8,light)
            s.fin([(-7,9,5),(-13,-16,4),(-5,-24,3),(0,-5,5)],1.3,light)
            _bird_foot(s,(-5,-14,0),(-7,-31,0),(-7,-47,0),gold);_bird_foot(s,(5,-14,0),(21,-24,0),(23,-37,0),gold)
            s.rod([(-4,-16,0),(-14,-41,0)],2,light);s.rod([(4,-16,0),(-4,-40,0)],1.7,light)
    elif k in ('swan','duck','mandarin_duck'):
        s.ell((-5,-5,0),(25,11,11),body);s.fin([(-26,-2,0),(-36,8,0),(-31,-6,0)],1.3,light)
        if k=='swan':
            s.rod([(13,-2,0),(22,9,0),(16,25,0),(25,33,0)],3.8,body);s.ell((27,33,0),(7,5,4),body);_bird_bill(s,(31,33,2),(41,30,2),2.3,dark)
            for sign in (-1,1):s.fin([(-21,-1,sign*7),(-14,18,sign*8),(5,10,sign*8),(11,-2,sign*7)],2,light)
            s.eye_side(30,35,3.4,1.2)
        else:
            s.ell((17,7,0),(10,10,7),light if k=='mandarin_duck' else body);s.ell((11,-2,2),(8,9,6),_hex_rgb('#925039'))
            _bird_bill(s,(23,8,2),(36,8,2),2.6,gold if k=='duck' else dark);s.eye_side(21,11,6,1.4)
            if k=='duck':
                _growth_ring(s,(15,0,5),6,2,cream,.7);s.ell((-9,-2,9),(10,5,1.5),dark)
            else:
                for x in (-13,-3):s.fin([(x,-2,6),(x-2,22,5),(x+11,14,5),(x+9,-1,6)],1.3,body)
                s.rod([(12,12,6),(18,16,5),(26,14,3)],1.2,cream);s.fin([(12,15,0),(0,20,0),(7,4,-1)],1.5,dark)
    elif k in ('ostrich','emu'):
        s.ell((-1,0,0),(20,19,13),body);s.rod([(6,13,0),(8,34,0),(15,43,0)],2.9,light if k=='emu' else dark)
        s.ell((17,45,0),(6,5,4),light);_bird_bill(s,(21,45,2),(29,44,2),1.7,gold);s.eye_side(19,47,3.5,1.2)
        for sign in (-1,1):
            _bird_foot(s,(sign*8,-12,0),(sign*12,-29,0),(sign*20,-44,2),dark)
        if k=='ostrich':
            s.ell((-18,0,6),(12,8,4),cream);s.fin([(-16,5,0),(-33,12,0),(-28,-4,0)],2,cream)
        else:
            for j in range(50):
                a=j*2.4;x=math.cos(a)*16;y=math.sin(a)*14;s.rod([(x,y,8),(x+2,y-8,10)],.65,light if j%4==0 else body)
    elif k=='kiwi_bird':
        s.ell((-6,-3,0),(22,20,14),body);s.ell((15,7,0),(8,8,7),body);_bird_bill(s,(21,7,4),(43,-5,4),1.1,light);s.eye_side(18,11,6,1.1)
        for x in (-14,3):_bird_foot(s,(x,-17,0),(x,-26,0),(x+5,-29,2),dark)
        for j in range(40):
            a=j*2.399;s.rod([(-7+math.cos(a)*18,math.sin(a)*16,8),(-3+math.cos(a)*19,-4+math.sin(a)*16,10)],.45,light if j%4==0 else body)
    elif k in ('peacock','turkey'):
        # Two real display fans: eyespotted train versus barred rectrices.
        n=23 if k=='peacock' else 15
        for j in range(n):
            a=.12+j*(math.pi-.24)/(n-1);rr=38 if k=='peacock' else 31;x=math.cos(a)*rr;y=-5+math.sin(a)*rr
            s.fin([(0,-14,-4),(x-2,y,-4),(x,y+3,-4),(x+2,y,-4)],1,light if k=='peacock' else body)
            s.rod([(0,-14,-2),(x,y+2,-2)],.5,dark)
            if k=='peacock':
                s.ell((x*.84,-4+(y+4)*.84,-1),(3.2,4,1),gold);s.ell((x*.84,-4+(y+4)*.84,.2),(1.8,2.4,.6),body);s.ell((x*.84,-4+(y+4)*.84,1),(1,1.4,.5),ink)
            else:s.rod([(x*.75,-8+(y+8)*.75,-1),(x*.87,-7+(y+7)*.87,-1)],2.0,light)
        s.ell((0,-13,3),(11,17,8),body);s.rod([(0,-1,3),(0,17,3)],3.5,body);s.ell((0,20,3),(6,6,5),body if k=='peacock' else _hex_rgb('#337A9A'))
        for sign in (-1,1):s.eye_front(sign*3,22,7,1.1);_bird_foot(s,(sign*5,-25,1),(sign*7,-33,1),(sign*9,-36,2),gold)
        _bird_bill(s,(0,20,8),(0,17,14),1.8,gold)
        if k=='turkey':s.rod([(1,24,8),(3,15,10),(0,9,9)],2.0,dark)
        else:
            for j in range(5):s.rod([(0,24,3),((j-2)*3,32+j%2,3)],.5,body);s.ell(((j-2)*3,32+j%2,3),(1.2,1.6,.8),body)
    elif k=='pheasant':
        s.ell((-2,0,0),(21,12,9),body);s.rod([(13,3,0),(20,17,0)],4,light);s.ell((23,21,0),(7,6,5),light)
        _growth_ring(s,(19,13,5),5,2,cream,.8);s.ell((26,22,4),(3,3,1),dark);s.eye_side(26,23,5,1.2);_bird_bill(s,(28,22,2),(36,22,2),1.5,gold)
        for j in range(6):s.fin([(-15+j,0,0),(-55+j*4,-20+j,0),(-44+j*4,-4+j,0)],.9,body if j%2 else dark)
        for x in (-8,8):_bird_foot(s,(x,-9,0),(x+1,-20,0),(x+7,-24,1),gold)
        for j in range(25):s.ell((-17+j%8*4,-5+j//8*4,8),(.7,1.1,.4),light)
    elif k=='quail':
        s.ell((0,-3,0),(20,21,13),body);s.ell((9,18,0),(9,8,7),body);s.eye_side(12,21,6,1.5);_bird_bill(s,(15,18,3),(24,17,3),1.5,dark)
        for j in range(20):
            y=-15+j//5*7;x=(j%5-2)*6;s.rod([(x-2,y+2,11),(x,y-2,12),(x+2,y+2,11)],.65,light)
        for x in (-7,7):_bird_foot(s,(x,-18,0),(x,-26,0),(x+3,-29,1),dark)
        s.fin([(-15,0,1),(-27,8,0),(-24,-4,0)],1,body)
    return s


MAMMAL_V4={
 'beaver':'upright gnawing pose holding a bitten log, broad paddle tail exposed sideways and orange incisors',
 'otter':'supine floating body with long tail, raised forepaws holding a shell over pale belly and webbed hindfeet',
 'kangaroo':'mid-leap whole body with long bracing tail, powerful extended hindlegs and small folded forearms',
 'wallaby':'compact crouched mother with joey head visible in pouch, large hindfeet and short forest tail',
 'lemur':'sitting grasping primate with black-white face mask and long raised ringed tail',
 'squirrel':'branch-clinging side rodent, nut held in hands and enormous curled bushy tail',
 'wolf':'howling side silhouette with elevated long muzzle, pointed ears, deep chest and planted long legs',
 'snow_leopard':'reclining rock-top cat with large paws, very long curling tail and black rosette coat pattern',
 'polar_bear':'three-quarter swimming bear with long neck, small ears, large reaching paws and cool shaded belly',
 'skunk':'arched warning posture, enormous overhead plume and two continuous cream back-to-tail stripes',
 'hyena':'side standing sloping back, massive neck and jaws, long front legs and shorter hindquarters with spots',
 'red_panda':'draped over a branch with chestnut face, pale cheek mask and long banded dangling tail',
 'numbat':'low striped marsupial with long pointed face, short legs, white transverse rump bands and tufted tail',
 'echidna':'rounded spiny back with dozens of long pale quills, tiny feet and long thin probing snout',
 'jerboa':'airborne tiny round body on extremely long hindlegs, broad hindfeet, oversized ears and brush-tipped tail',
 'springhare':'upright large-rumped rodent with long rabbit ears, huge flat hindfeet and dark-tipped tail',
 'desman':'low aquatic shrew with long flexible proboscis, broad webbed hindfeet and narrow scaly tail',
 'microbat':'inverted roosting bat with folded pointed wing membranes, hooked feet and horseshoe nose leaf',
 'flying_fox':'full spread membranous bat wings with visible finger bones, copper neck ruff and foxlike muzzle',
 'colugo':'gliding kite-shaped patagium joining fingers, toes and tail, broad flat head and large eyes',
 'flying_squirrel':'outstretched glide with square patagium, large nocturnal eyes and wide flattened bushy tail',
 'agouti':'long-legged running rodent with arched copper rump, small ears and tiny tail',
 'paca':'heavy crouching tropical rodent with five longitudinal rows of white flank spots and a broad blunt muzzle',
 'mountain_beaver':'root-holding compact burrowing rodent with nearly hidden rounded ears, short limbs and stub tail',
 'gerbil':'alert sitting desert rodent with large hindfeet, short forearms and long curved tufted tail',
 'muskrat':'waterside rounded rodent with dark wet coat, long vertically flattened tail and grass held at mouth',
}
_MAMMAL_V4_ART={
 'beaver':('87522F','C09248','43362D'),'otter':('6F4C34','C8AF72','314C52'),
 'kangaroo':('B0783F','D7B073','68513A'),'wallaby':('776250','B39C6A','384B4B'),
 'lemur':('697E80','D4C997','263C45'),'squirrel':('A95C2E','D09A4C','543928'),
 'wolf':('657F84','B7BEA4','354B59'),'snow_leopard':('B3B9A4','D2C58B','35424F'),
 'polar_bear':('D3D0AC','A6BDBC','527E92'),'skunk':('293A49','D5CE9E','506776'),
 'hyena':('A68B44','CFB573','5A5140'),'red_panda':('B85830','D4C293','3E3838'),
 'numbat':('9B6334','D1BE7B','4C4436'),'echidna':('76513A','C5AA68','3D4039'),
 'jerboa':('BA8E46','E0C477','6F5735'),'springhare':('A27238','D4B16A','403B38'),
 'desman':('665648','B39C65','37545B'),'microbat':('4C4058','A6765C','322F47'),
 'flying_fox':('683D36','BA7436','2A3545'),'colugo':('8B7F59','B8A776','4E645D'),
 'flying_squirrel':('796B4E','C6AD73','40535E'),'agouti':('AB7039','D3A653','5B4834'),
 'paca':('805033','D5BA7B','4D3D31'),'mountain_beaver':('705741','A88E58','3D4949'),
 'gerbil':('B99049','DEBE79','6B5638'),'muskrat':('634A35','AC8D50','304C50')}
for _k,_p in _MAMMAL_V4_ART.items():COLORS[_k]='#'+_p[0]

def _mammal_profile_face(s,pos,size,body,light,ear=3,muzzle=5):
    x,y,z=pos;rx,ry,rz=size;s.ell(pos,size,body);s.ell((x+rx*.7,y-ry*.25,z+rz*.35),(muzzle,ry*.45,rz*.65),light)
    s.ell((x+rx*.7+muzzle*.8,y-ry*.16,z+rz*.7),(1.5,1.1,1.2),_hex_rgb('#24323A'))
    s.eye_side(x+rx*.4,y+ry*.4,z+rz*.8,1.25);s.ell((x-rx*.25,y+ry*.9,z),(ear,ear*1.2,ear*.8),body)

def mammal_composition_v4(spec,color):
    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _MAMMAL_V4_ART[k]));ink=_hex_rgb('#1F303B');cream=_hex_rgb('#DCC998');wood=_hex_rgb('#74532C')
    if k=='beaver':
        s.ell((0,-5,0),(17,23,11),body);s.face((13,10,8),(0,19,1),(8,4,4),light)
        s.ell((-23,-20,0),(18,10,3),dark,angle=-.3)
        for j in range(6):s.rod([(-34+j*4,-26,2),(-29+j*4,-14,2)],.3,light)
        s.rod([(-13,-3,9),(14,-5,10)],4,wood)
        for sign in (-1,1):s.rod([(sign*11,3,4),(sign*10,-5,12)],2,body);s.ell((sign*8,-24,4),(6,3,5),dark)
        for sign in (-1,1):s.ell((sign*2,12,11),(1.8,3,1),_hex_rgb('#CE8C31'))
    elif k=='otter':
        s.ell((0,-4,0),(12,24,7),body);s.ell((0,-2,6),(9,18,2),light);s.face((10,8,7),(0,23,0),(6,3,3),light)
        s.rod([(0,-24,0),(-8,-35,0),(-20,-39,0)],3,body)
        for sign in (-1,1):
            s.rod([(sign*9,7,3),(sign*15,1,6),(sign*6,5,10)],1.8,body)
            s.ell((sign*10,-24,3),(7,4,3),dark,angle=sign*.4)
        s.ell((0,4,11),(7,4,2),_hex_rgb('#A28766'))
        for j in range(5):s.rod([(-5+j*2,2,13),(0,8,13)],.3,light)
        s.parts=_transform(s.parts,angle=-.35)
    elif k in ('kangaroo','wallaby'):
        if k=='kangaroo':
            s.ell((0,0,0),(11,21,9),body,angle=-.4);s.rod([(5,15,0),(14,29,0)],4.5,body);_mammal_profile_face(s,(20,34,0),(8,6,5),body,light,4,5)
            _variable_rod(s,[(-6,-16,0),(-23,-25,0),(-44,-23,0),(-53,-16,0)],[6,4,2,.1],body)
            s.rod([(-6,-9,0),(-20,-27,2),(-6,-35,5),(9,-35,6)],3.5,body)
            s.rod([(4,-12,-3),(19,-21,-3),(29,-30,-1),(42,-28,0)],3,body)
            for sign in (-1,1):s.rod([(8,14,sign*3),(15,3,sign*5),(25,7,sign*6)],1.5,body)
        else:
            s.ell((0,-6,0),(18,23,12),body);s.rod([(2,11,0),(5,27,0)],4,body);s.face((9,8,6),(7,31,0),(6,3,3),light)
            for sign in (-1,1):s.ell((7+sign*5,40,0),(2.5,8,2),body);s.ell((sign*12,-26,4),(11,4,5),dark)
            s.ell((0,-2,10),(10,11,2),light);s.face((6,6,4),(0,2,11),(3,1.5,2),light)
            for sign in (-1,1):s.ell((sign*3,9,11),(1.5,4,1.3),body);s.rod([(sign*13,7,3),(sign*11,-6,11)],1.7,body)
            s.rod([(-8,-22,0),(-29,-29,0),(-40,-20,0)],4,body)
    elif k=='lemur':
        s.ell((0,-6,0),(12,19,8),body);s.face((9,9,6),(0,20,0),(4,3,3),light)
        for sign in (-1,1):
            s.ell((sign*5,21,5),(3.5,4,1),dark);s.eye_front(sign*5,22,6,1.3);s.ell((sign*9,27,0),(3,4,2),light)
            s.rod([(sign*9,7,1),(sign*16,-6,4),(sign*8,-14,7)],1.7,body);s.ell((sign*10,-23,3),(8,4,5),light)
        pts=[(-9,-21,-2),(-24,-17,-2),(-29,4,-2),(-21,27,-2),(-5,36,-2)];s.rod(pts,3.1,body)
        for j in range(17):
            t=j/16*4;q=min(3,int(t));a=t-q;p=np.array(pts[q])*(1-a)+np.array(pts[q+1])*a;s.ell(p,(3.4,1.5,3.4),light if j%2 else dark)
    elif k in ('squirrel','red_panda'):
        s.rod([(-32,-10,-4),(32,-4,-4)],3,wood)
        if k=='squirrel':
            s.ell((3,0,0),(11,19,8),body,angle=-.2);_mammal_profile_face(s,(11,19,0),(8,7,5),body,light,3,3)
            tail=[(-4,-13,0),(-24,-4,0),(-31,18,0),(-20,33,0),(-5,24,0)];s.rod(tail,8,body)
            for j in range(40):a=j*2.4;s.rod([(-23+math.cos(a)*8,5+j%5*4,4),(-27+math.cos(a)*8,9+j%5*4,7)],.5,light if j%4==0 else body)
            s.ell((20,11,8),(4,5,3),wood)
            s.rod([(9,7,2),(18,11,9)],1.5,body);s.ell((13,-14,3),(8,4,5),body)
        else:
            s.ell((-5,2,0),(23,12,11),body);s.face((11,9,7),(20,5,0),(6,3,4),light)
            for sign in (-1,1):s.ell((20+sign*8,14,0),(3,4,2),light);s.rod([(sign*10,0,3),(sign*12,-17,6)],2.8,dark)
            pts=[(-25,1,0),(-33,-9,0),(-29,-28,0),(-13,-37,0)];s.rod(pts,5,body)
            for j in range(8):t=j/7*3;q=min(2,int(t));a=t-q;p=np.array(pts[q])*(1-a)+np.array(pts[q+1])*a;s.ell(p,(5.4,1.7,5.4),light if j%2 else body)
    elif k in ('wolf','hyena'):
        s.ell((-3,0,0),(24,13,10),body,angle=.12 if k=='hyena' else 0);s.ell((17,7,0),(12,16,9),body)
        if k=='wolf':
            s.rod([(18,12,0),(24,27,0)],6,body);s.ell((27,31,0),(9,9,6),body);s.ell((32,39,1),(5,10,4),light,angle=-.25);s.ell((33,47,3),(2,2,1.5),ink)
            for x in (20,28):s.fin([(x,36,-1),(x-3,49,-1),(x+4,39,-1)],1.7,body)
            s.eye_side(31,35,5,1.4)
        else:_mammal_profile_face(s,(29,13,0),(12,9,7),body,light,4,7)
        for x,z,h in ((-17,4,25),(-17,-4,23),(16,4,31),(16,-4,28)):
            y=-h if k=='wolf' or x>0 else -h+8;s.rod([(x,-5,z),(x+2,y+6,z),(x+5,y,z+2)],2.2,body);s.ell((x+7,y,z+3),(5,2,3),dark)
        _variable_rod(s,[(-25,0,0),(-36,-12,0),(-32,-23,0)],[4.5,5,.7],body)
        if k=='hyena':
            for j in range(35):a=j*2.4;s.ell((-23+j%12*4,math.sin(a)*8,8),(.9,1.2,.4),dark)
            for j in range(8):s.cone((-14+j*3,13,0),1,3,dark,5)
    elif k=='snow_leopard':
        s.add(_transformed(box((48,10,25),2,3),(0,-21,-3)),_hex_rgb('#526F7C'))
        s.ell((-6,-3,0),(24,12,10),body);s.face((11,9,8),(22,5,0),(7,4,4),light)
        for sign in (-1,1):s.ell((sign*13,-14,9),(9,4,5),light)
        pts=[(-29,-1,0),(-38,-16,0),(-26,-29,4),(-5,-30,7),(10,-23,8)];s.rod(pts,4.5,body)
        for j in range(44):
            a=j*2.399;x=-25+j%12*3.5;y=-7+j//12*5;_growth_ring(s,(x,y,8.7),1.4,1.1,dark,.35)
        for j in range(12):s.ell((-35+j*3,-27,5),(1,2,1.5),dark)
    elif k=='polar_bear':
        s.ell((-8,-7,0),(19,27,13),body,angle=-.4);s.rod([(5,10,0),(18,22,0)],7,body);_mammal_profile_face(s,(26,25,0),(12,9,8),body,light,2.5,7)
        s.ell((-3,-9,11),(10,21,2),light,angle=-.4)
        for p,q in [((1,8,5),(33,-2,10)),((-15,-9,3),(-35,-20,8))]:s.rod([p,q],5.5,body);s.ell(q,(8,5,5),dark)
        s.ell((-6,-28,3),(9,5,7),body)
    elif k=='skunk':
        s.ell((0,-7,0),(22,12,10),body);_mammal_profile_face(s,(23,-3,0),(9,7,6),body,light,2,4)
        pts=[(-21,-7,0),(-28,5,0),(-22,28,0),(-1,35,0),(17,24,0)];s.rod(pts,7,body)
        for sign in (-1,1):s.rod([(-24,0,sign*4),(-20,26,sign*5),(-2,34,sign*5),(14,25,sign*4)],1.7,light);s.rod([(-16,0,sign*5),(3,3,sign*7),(17,0,sign*4)],1.5,light)
        for x in (-13,13):s.rod([(x,-13,2),(x,-24,5)],2,body)
    elif k in ('numbat','agouti','paca','desman','muskrat'):
        if k=='agouti':
            s.ell((-5,3,0),(19,15,10),body,angle=-.15);_mammal_profile_face(s,(20,7,0),(9,7,6),body,light,3,4)
            for p,q in [((-17,-6,0),(-24,-28,3)),((-6,-8,0),(1,-20,3)),((13,-1,0),(25,-19,3)),((13,2,-4),(18,17,-3))]:s.rod([p,q],1.7,dark)
        elif k=='paca':
            s.ell((-3,0,0),(26,17,13),body);_mammal_profile_face(s,(25,5,0),(12,10,8),body,light,2,5)
            for x in (-17,15):s.rod([(x,-10,0),(x+2,-22,3)],2.3,dark)
            for row in range(5):
                for j in range(10):s.ell((-23+j*4.5,-9+row*4,11.8),(1.3,.9,.5),light)
        else:
            rx=23 if k=='muskrat' else 20;s.ell((-4,0,0),(rx,11,9),body);_mammal_profile_face(s,(19,6,0),(8,6,5),body,light,2,4 if k=='muskrat' else 8)
            for x in (-16,10):
                for sign in (-1,1):s.rod([(x,-5,sign*4),(x+3,-17,sign*7)],1.5,dark)
            if k=='numbat':
                for j in range(7):s.rod([(-22+j*4,-5,8),(-21+j*4,7,7)],1.0,light)
                s.rod([(-23,0,0),(-35,10,0),(-42,7,0)],3.5,body)
            elif k=='desman':
                s.rod([(28,5,4),(37,2,5),(42,-5,6)],1.1,light);s.rod([(-24,0,0),(-42,-6,0)],1.1,dark)
                for sign in (-1,1):s.fin([(-13,-10,sign*6),(-22,-20,sign*8),(-10,-21,sign*8)],1,dark)
            else:
                s.fin([(-24,-4,0),(-39,-16,0),(-46,-29,0),(-40,-24,0),(-23,-8,0)],1.7,dark)
                for j in range(6):s.rod([(30,1,8),(38+j*2,18-j,8)],.35,_hex_rgb('#7F983F'))
    elif k=='echidna':
        s.ell((-3,-4,0),(23,18,15),body);s.ell((22,-4,0),(7,6,5),body);s.rod([(26,-4,2),(43,-10,3)],1.8,light)
        for j in range(100):
            a=j*2.399;phi=math.acos((j+.5)/100);n=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
            base=np.array([-3,-4,0])+n*np.array([22,17,14]);s.rod([base,base+n*(9+j%3)],.55,light if j%4 else dark)
        for x in (-15,13):s.ell((x,-19,5),(7,3,5),dark)
        s.eye_side(26,-1,4,1.1)
    elif k in ('jerboa','springhare','gerbil'):
        s.ell((0,-3,0),(9 if k=='jerboa' else 14,15 if k=='jerboa' else 21,8),body);s.face((7,7,5),(3,19,0),(4,2,3),light)
        for sign in (-1,1):
            s.ell((3+sign*4,29,0),(2,9 if k!='gerbil' else 5,2),body)
            s.rod([(sign*6,5,1),(sign*11,-2,5),(sign*5,0,8)],1,body)
            if k=='jerboa':
                s.rod([(sign*5,-12,0),(sign*15,-25,0),(sign*11,-41,1)],1.2,body);s.ell((sign*14,-42,2),(7,1.8,3),light)
            else:s.ell((sign*10,-21,1),(10,4,5),light)
        pts=[(-6,-13,0),(-24,-24,0),(-34,-7,0),(-26,8,0)] if k!='springhare' else [(-10,-20,0),(-34,-28,0),(-46,-20,0)]
        s.rod(pts,1.1 if k!='springhare' else 2.3,body);s.ell(pts[-1],(3.5,4,3),dark)
    elif k in ('microbat','flying_fox','colugo','flying_squirrel'):
        if k=='microbat':
            s.rod([(-20,29,-3),(20,29,-3)],2,wood);s.ell((0,2,0),(10,20,7),body);s.face((8,7,5),(0,-17,0),(4,2,3),light)
            for sign in (-1,1):
                s.fin([(sign*4,19,1),(sign*15,10,1),(sign*12,-19,0),(sign*3,-8,2)],1.2,dark)
                s.rod([(sign*5,20,0),(sign*5,29,0)],1,body);s.ell((sign*6,-24,0),(3,8,2),body)
            s.ell((0,-15,6),(3,3,1),light);s.ell((0,-15,7),(1.5,1.5,.5),ink)
        elif k=='flying_fox':
            s.ell((0,0,0),(6,16,5),body);_mammal_profile_face(s,(0,18,0),(7,7,5),body,light,3,4)
            for sign in (-1,1):
                joints=[(sign*4,8,0),(sign*21,24,0),(sign*45,13,0),(sign*28,-2,0),(sign*18,-20,0),(sign*5,-13,0)]
                s.fin(joints,1,dark)
                for q in joints[2:5]:s.rod([joints[0],joints[1],q],.65,light)
        else:
            s.ell((0,0,0),(8,17,5),body);s.face((9,7,5),(0,22,0),(4,2,3),light)
            for sign in (-1,1):
                s.fin([(sign*6,14,0),(sign*28,29,0),(sign*22,-24,0),(sign*3,-18,0)],1,body if k=='colugo' else light)
                s.rod([(sign*5,13,1),(sign*27,29,2)],1.3,body);s.rod([(sign*5,-13,1),(sign*22,-24,2)],1.3,body)
                s.eye_front(sign*4,24,4,2)
            if k=='colugo':s.fin([(-20,-22,0),(0,-38,0),(20,-22,0)],1,body)
            else:s.rod([(0,-16,0),(8,-34,0),(23,-39,0)],5,body)
    elif k=='mountain_beaver':
        s.ell((0,-7,0),(22,23,15),body);s.face((14,11,9),(7,15,0),(8,4,5),light)
        for sign in (-1,1):s.ell((7+sign*11,24,0),(2,2,2),body);s.rod([(sign*15,0,4),(sign*11,9,13)],2.5,body);s.ell((sign*14,-25,5),(7,3,5),dark)
        s.rod([(-18,-5,10),(18,10,11)],2,wood)
        for j in range(5):s.rod([(-12+j*6,2+j,11),(-18+j*8,-9,13)],.6,wood)
    return s

BIRD_REVIEW6={
 'owl':'large eagle-owl head study with angular facial discs, strong brow, orange iris, black pupils, tall ear tufts and dense streaked chest; no toy side wings',
 'puffin':'cliff-perched side puffin with tall multicolour triangular bill, small dark eye, white cheek, black folded primaries and orange webbed feet',
 'cassowary':'running whole-body side cassowary with heavy black feather mantle, long blue neck, red wattles, brown casque and powerful clawed legs',
 'rooster':'crowing side rooster with raised red comb and wattles, arched golden neck, copper folded wings and long green sickle tail feathers',
 'eagle':'diagonal stooping eagle with swept-back asymmetric wings, lowered hooked head and forward-reaching yellow talons',
 'vulture':'landing vulture with high raised primary fans, long bare neck, small red head, white neck ruff and both feet reaching forward',
}
def _natural_eye(s,x,y,z,r,iris):
    s.ell((x,y,z),(r*1.3,r*1.1,r*.45),_hex_rgb('#1A2935'))
    s.ell((x,y,z+r*.3),(r,r,r*.35),iris)
    s.ell((x,y,z+r*.55),(r*.5,r*.7,r*.2),_hex_rgb('#101B28'))
    s.ell((x-r*.2,y+r*.28,z+r*.72),(r*.17,r*.17,r*.1),_hex_rgb('#E4DCB2'))

def bird_review6(spec,color):
    k=spec.key;s=Sculpture(color);ink=_hex_rgb('#1C2D39');gold=_hex_rgb('#C49B35');cream=_hex_rgb('#D2BC7B')
    if k=='owl':
        brown=_hex_rgb('#86552E');tan=_hex_rgb('#C19653');s.ell((0,-14,-3),(20,17,11),brown)
        s.ell((0,10,0),(25,22,12),brown)
        for sign in (-1,1):
            s.ell((sign*11,12,10),(11,12,3),tan,angle=sign*.15)
            for j in range(13):
                a=j*math.tau/13;s.rod([(sign*11+math.cos(a)*10,12+math.sin(a)*11,12),(sign*11+math.cos(a)*13,12+math.sin(a)*14,10)],.55,brown)
            _natural_eye(s,sign*11,15,14,3.2,_hex_rgb('#D99023'))
            s.rod([(sign*3,22,14),(sign*13,24,13),(sign*23,19,10)],2,brown)
            s.fin([(sign*14,25,0),(sign*22,44,0),(sign*24,22,0)],2.5,brown)
            s.rod([(sign*16,26,2),(sign*21,38,2)],.7,tan)
        _bird_bill(s,(0,9,13),(0,-1,20),3,ink)
        for j in range(24):
            x=(j%8-3.5)*4.6;y=-25+j//8*7;s.rod([(x,y+2,9),(x+1,y-3,10)],.8,tan)
    elif k=='puffin':
        s.add(_transformed(box((43,8,23),1.2,3),(0,-29,-4)),_hex_rgb('#546E78'))
        s.ell((-5,-5,0),(13,22,9),ink,angle=.12);s.ell((4,-6,7),(9,17,3),_hex_rgb('#C7CCB2'))
        s.ell((7,19,0),(13,11,8),ink);s.ell((11,20,6),(9,8,2.5),_hex_rgb('#CACAAE'))
        _natural_eye(s,13,23,8,1.25,_hex_rgb('#8A7343'))
        s.fin([(17,25,4),(37,17,3),(18,9,4)],3.0,_hex_rgb('#D98332'))
        s.fin([(18,25,7),(25,22,7),(22,12,7),(18,10,7)],.7,_hex_rgb('#3D76A1'))
        s.rod([(18,11,7),(35,17,6)],.7,_hex_rgb('#BD3F36'))
        s.fin([(-14,9,4),(-20,-12,4),(-8,-27,2),(-3,-6,5)],1.7,ink)
        for x in (-9,7):
            s.rod([(x,-21,0),(x+3,-29,2)],1.3,_hex_rgb('#C96A2D'))
            s.fin([(x-4,-28,2),(x+10,-29,10),(x+8,-31,1)],1,_hex_rgb('#D47B2D'))
    elif k=='cassowary':
        black=_hex_rgb('#213B42');blue=_hex_rgb('#1D789F');red=_hex_rgb('#BF3D45')
        s.ell((-8,-2,0),(24,24,15),black,angle=.1)
        for j in range(65):
            a=j*2.399;x=-10+math.cos(a)*21;y=-2+math.sin(a)*20;s.rod([(x,y,10),(x-2,y-11,12)],.55,_hex_rgb('#355358') if j%3 else black)
        s.rod([(6,15,0),(11,31,0),(21,40,0)],4.0,blue);s.ell((24,42,0),(8,6,5),blue)
        s.fin([(18,45,0),(20,60,0),(28,55,0),(31,44,0)],3,_hex_rgb('#8A6939'))
        _bird_bill(s,(29,42,2),(39,39,2),1.8,_hex_rgb('#8C854D'));_natural_eye(s,28,45,4.7,1,_hex_rgb('#C7A04F'))
        for sign in (-1,1):s.rod([(14,30,sign*3),(13,17,sign*4)],1.8,red)
        _bird_foot(s,(-16,-18,1),(-17,-35,1),(-4,-47,2),_hex_rgb('#8A8D6A'))
        _bird_foot(s,(4,-18,-3),(18,-26,-3),(25,-40,-2),_hex_rgb('#8A8D6A'))
        s.rod([(-5,-48,7),(2,-49,11)],.9,ink)
    elif k=='rooster':
        copper=_hex_rgb('#A35D29');green=_hex_rgb('#226A68');red=_hex_rgb('#BE3540');neck=_hex_rgb('#D0A33C')
        s.ell((-3,-2,0),(19,17,11),copper);s.rod([(11,9,0),(17,27,0)],5,neck);s.ell((20,31,0),(7,7,5),neck)
        _bird_bill(s,(25,32,2),(35,30,2),1.7,gold);_natural_eye(s,24,34,4.6,1.1,_hex_rgb('#D2AC46'))
        for j in range(6):s.ell((14+j*2.6,38+j%2*2,0),(2.2,4.6,2),red)
        s.ell((24,21,3),(3,7,2),red);s.ell((19,21,4),(3,6,2),red)
        s.fin([(-12,8,7),(-18,-6,8),(2,-17,6),(9,-1,8)],2,copper)
        for j in range(9):s.rod([(-14+j*2,5,9),(-7+j*2,-10,9)],.45,neck)
        for j in range(7):
            pts=[(-18,-2,0),(-29,16+j,0),(-39-j*2,23-j*1.4,0),(-42-j,5-j*3,0)]
            s.rod(pts,1.7,green if j%2 else _hex_rgb('#274A62'))
        for x in (-7,7):_bird_foot(s,(x,-14,0),(x,-28,0),(x+7,-33,2),gold)
        for j in range(10):s.rod([(11+j*.6,23-j*1.5,3),(2+j*.7,2,9)],.45,neck)
    elif k=='eagle':
        body=_hex_rgb('#754D32');dark=_hex_rgb('#2B3B49');s.ell((1,0,0),(7,19,6),body,angle=.55)
        # Swept upper wing and compact opposite wing create an asymmetric stoop.
        _feather_wing(s,(-4,8,0),(-20,30,0),(-38,36,0),10,body,11,dark)
        _feather_wing(s,(6,1,0),(22,13,0),(31,26,0),8,body,9,dark)
        s.ell((13,-12,1),(7,8,5),body);_bird_bill(s,(17,-14,4),(27,-20,3),2,gold);s.rod([(26,-20,3),(24,-24,3)],.9,gold)
        _natural_eye(s,17,-10,5,1.1,gold)
        s.fin([(-8,12,0),(-25,28,0),(-17,31,0),(-3,16,0)],1.1,dark)
        for sign in (-1,1):_bird_foot(s,(5+sign*3,-9,1),(18+sign*5,-23,4),(25+sign*5,-28,8),gold)
        s.parts=_transform(s.parts,angle=-.28)
    elif k=='vulture':
        body=_hex_rgb('#51473A');feather=_hex_rgb('#A9935B');skin=_hex_rgb('#A14D3D');s.ell((0,-4,0),(11,20,8),body)
        for sign in (-1,1):
            _feather_wing(s,(sign*6,8,0),(sign*22,29,0),(sign*36,45,0),13,feather,10,body)
            _bird_foot(s,(sign*5,-15,1),(sign*10,-22,4),(sign*16,-18,10),gold)
        s.rod([(1,12,0),(9,29,0),(20,31,0),(24,22,0)],2.7,skin)
        s.ell((24,20,0),(5,6,4),skin);_bird_bill(s,(27,19,3),(32,12,3),2.1,ink)
        _natural_eye(s,26,23,3.4,1.0,gold)
        for j in range(12):a=j*math.tau/12;s.ell((1+math.cos(a)*7,13+math.sin(a)*4,3),(2.2,2,.9),cream)
        s.fin([(-5,-17,0),(-12,-30,0),(13,-29,0),(5,-17,0)],1.2,body)
    return s


FISH_LAST14={
 'whale_shark':'front-oblique broad flattened filter-feeding head, enormous transverse mouth, white spot grid and paired pectorals',
 'zebra_shark':'resting side shark with low ridged back, very long curled tail, short blunt snout and dark spots',
 'guitar_fish':'dorsal guitar-shaped animal with broad triangular pectoral head merging into a long narrow shark tail',
 'electric_ray':'rounded broad electric ray disc, short thick tail and two dorsal fins with lateral eyes and spiracles',
 'skate':'angular diamond skate with pointed snout, undulating wing lobes and slender thorned tail',
 'gar':'long armoured side body, very long toothed jaws, rhomboid ganoid scales and far posterior dorsal fin',
 'arapaima':'rising vertical arapaima with broad armoured skull, large scales and red caudal half',
 'arowana':'leaping curved body, upturned trapdoor mouth, paired chin barbels and extended posterior fin ribbon',
 'archerfish':'head-up hunting fish with contrasting flank bars and thin aimed water jet',
 'frogfish':'front squat anglerfish with enormous mouth, warty skin, walking pectoral elbows and recurved lure',
 'boxfish':'sharp yellow hexagonal box carapace with black spots, tiny protruding mouth and separate small fins',
 'razorfish':'head-down narrow blade body with sharp dorsal keel, extended tubular snout and small up-facing tail',
 'snipefish':'deep compressed round trunk with long thin tubular snout, projecting dorsal spine and fan fins',
 'garden_eel':'three differently curved half-emerged eels rising from individual burrows with real white-black spot pattern',
}
_FISH_LAST_ART={
 'whale_shark':('246E8B','C2CBA7','194658'),'zebra_shark':('A49454','D8BD76','534C34'),
 'guitar_fish':('8D8B46','CFBC78','476955'),'electric_ray':('5F6D92','B9B995','344D6D'),
 'skate':('8C674B','C5A471','493E3C'),'gar':('657F42','C6B675','3F5542'),
 'arapaima':('487C63','B45037','BAAA60'),'arowana':('B99845','DBBB66','506C73'),
 'archerfish':('8AB3A0','3C5966','D2B75A'),'frogfish':('CE8D35','E2B45A','725C3B'),
 'boxfish':('D6B72B','EDCD59','253F4D'),'razorfish':('4B8CA4','BCD0BA','2E526B'),
 'snipefish':('B55D4D','E4AF6D','565F84'),'garden_eel':('A0BDB0','2F4E58','D5B96E')}
for _k,_p in _FISH_LAST_ART.items():COLORS[_k]='#'+_p[0]

def fish_last14(spec,color):
    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _FISH_LAST_ART[k]));ink=_hex_rgb('#1B2D3B')
    if k=='whale_shark':
        s.ell((0,-9,-6),(17,25,12),body);s.ell((0,18,0),(26,15,13),body)
        s.rod([(-21,13,11),(0,10,15),(21,13,11)],2,ink);s.rod([(-21,10,11),(0,7,14),(21,10,11)],1.1,light)
        for sign in (-1,1):
            _natural_eye(s,sign*22,23,6,1.3,light);s.fin([(sign*12,-2,-2),(sign*36,-18,-1),(sign*18,-20,0)],1.5,body)
            for j in range(4):s.rod([(sign*(17+j*.7),8-j*3,5),(sign*20,1-j*3,2)],.65,dark)
        for row in range(6):
            for j in range(9):s.ell(((j-4)*4.5,-4+row*5.5,11+math.sin(row)*1),(.7,.7,.5),light)
        s.fin([(-3,-30,-4),(-18,-43,-4),(-3,-37,-3),(14,-39,-4),(4,-29,-4)],1.2,body)
    elif k=='zebra_shark':
        s.ell((-5,0,0),(22,8,7),body);s.ell((19,1,0),(10,6,6),body);s.eye_side(23,4,5,1.2)
        _variable_rod(s,[(-26,0,0),(-41,3,0),(-43,21,0),(-26,31,0)],[5,3.5,1.8,.1],body)
        for x in (-5,11):s.fin([(x,6,0),(x-9,16,0),(x+4,7,0)],.8,dark)
        for sign in (-1,1):s.fin([(12,-3,sign*4),(20,-17,sign*7),(3,-10,sign*5)],1.1,body)
        for j in range(50):
            a=j*2.399;s.ell((-25+j%14*3.4,math.sin(a)*6,5.8),(.65,.8,.4),dark)
    elif k in ('guitar_fish','electric_ray','skate'):
        if k=='guitar_fish':
            s.fin([(0,32,0),(-23,6,0),(-14,-9,0),(0,-17,0),(14,-9,0),(23,6,0)],3.5,body)
            _variable_rod(s,[(0,-10,0),(0,-30,0),(8,-48,0)],[7,4,.4],body)
            s.fin([(-2,-24,0),(-10,-18,0),(-1,-33,0)],1,dark)
        elif k=='electric_ray':
            s.ell((0,6,0),(27,26,4.5),body);_variable_rod(s,[(0,-13,0),(0,-30,0),(9,-40,0)],[6,4,.2],body)
            for j in range(2):s.fin([(0,-20-j*9,0),(-8,-15-j*9,0),(0,-29-j*9,0)],.9,dark)
            for j in range(26):a=j*2.399;rr=math.sqrt((j+.5)/26);s.ell((math.cos(a)*23*rr,6+math.sin(a)*21*rr,4.5),(1.5,1.5,.4),light)
        else:
            for sign in (-1,1):
                s.fin([(0,31,0),(sign*31,4,0),(sign*19,-13,0),(0,-20,0)],2.0,body)
                s.rod([(sign*31,4,1),(sign*22,-4,2),(sign*19,-13,1)],.8,light)
            s.rod([(0,-16,0),(3,-39,0),(12,-45,0)],1.0,dark)
            for j in range(14):s.cone((0,-5-j*2.2,3),.5,2,light,5)
        for sign in (-1,1):
            _natural_eye(s,sign*7,18,4,1.2,light);s.ell((sign*8,13,4.5),(2.2,1.2,.5),ink)
    elif k=='gar':
        _side_fish(s,35,5.5,4,body,light,dark,tail=10)
        _bird_bill(s,(29,3,3),(54,2,3),2.2,body);s.rod([(29,0,5),(54,1,5)],.45,ink)
        for j in range(14):s.cone((31+j*1.5,1,5),.3,1.8,light,5)
        for row in range(4):
            for j in range(20):
                x=-31+j*3;y=-4+row*2.5;s.fin([(x,y,4),(x+1.5,y+1,4),(x+3,y,4),(x+1.5,y-1,4)],.18,dark if row%2 else light)
        s.fin([(-20,4,0),(-28,15,0),(-14,7,0)],.8,body)
    elif k=='arapaima':
        s.ell((0,0,0),(12,28,8),body);s.ell((0,28,0),(12,13,8),body)
        s.ell((0,36,6),(8,3,3),dark)
        for sign in (-1,1):_natural_eye(s,sign*7,33,6,1.4,dark);s.fin([(sign*10,10,0),(sign*23,1,0),(sign*9,-4,0)],1.2,body)
        for row in range(10):
            for j in range(7):
                x=(j-3)*2.9;y=-22+row*4.5;s.ell((x,y,7.6),(.9,1.3,.35),light if row>4 else dark)
        _fan_fin(s,(0,-25,0),18,-2.8,-.4,light,.75)
    elif k=='arowana':
        _variable_rod(s,[(-27,-17,0),(-13,-12,0),(1,0,0),(13,18,0),(22,27,0)],[2,5,7,7,6],body)
        s.ell((26,29,0),(9,7,5),body);s.fin([(24,28,5),(35,35,4),(36,27,4)],2,light);s.ell((32,29,6),(4,2,1),ink)
        _natural_eye(s,28,33,4,1.4,dark)
        for sign in (-1,1):s.rod([(35,30,4),(41,36+sign*2,5)],.45,light)
        for j in range(12):s.fin([(-24+j*2,-14+j*.5,0),(-29+j*2,-25+j*.5,0),(-21+j*2,-14+j*.5,0)],.65,dark)
        for j in range(25):s.ell((-20+j%9*4,-11+j//9*4,5),(.9,1.2,.35),light)
    elif k=='archerfish':
        s.ell((0,0,0),(12,21,6),body,angle=-.30);s.ell((7,20,0),(9,9,6),body)
        s.ell((12,27,5),(3,2,2),ink);_natural_eye(s,10,23,5,1.4,dark)
        s.rod([(13,28,5),(19,41,5),(26,53,5)],.55,_hex_rgb('#4E9DB8'))
        for j in range(5):s.ell((27+j*1.6,55+j*1.4,5),(.6,.7,.6),_hex_rgb('#8BC5C9'))
        for j in range(5):s.rod([(-9+j*.8,-13+j*8,5),(9+j*.3,-16+j*8,5)],1.2,light)
        s.fin([(-3,-18,0),(-17,-29,0),(7,-31,0),(3,-18,0)],1,light)
    elif k=='frogfish':
        s.ell((0,-1,0),(23,22,15),body);s.ell((0,8,12),(15,10,3),ink);s.ell((0,4,15),(10,5,1.5),dark)
        s.rod([(-15,8,13),(0,16,14),(15,8,13)],2.3,light)
        for sign in (-1,1):
            _natural_eye(s,sign*16,20,8,1.5,dark);s.rod([(sign*17,-4,0),(sign*28,-18,3),(sign*22,-26,6)],3,body)
            s.fin([(sign*22,-24,6),(sign*32,-27,8),(sign*20,-29,8)],1.5,light)
        s.rod([(0,20,0),(-5,37,0),(8,43,0),(17,36,0)],1.0,body);s.ell((17,34,0),(3,4,2),light)
        for j in range(55):a=j*2.399;s.ell((math.cos(a)*20,math.sin(a)*18,9+math.sin(j)*3),(1.5,1.7,1.2),light if j%4==0 else body)
    elif k=='boxfish':
        pts=[(-15,-18,-9),(15,-18,-9),(-15,18,-9),(15,18,-9),(-15,-18,9),(15,-18,9),(-15,18,9),(15,18,9)]
        s.add(_mineral_hull(pts),body);s.ell((0,21,6),(3,3,3),light);s.ell((0,23,8),(1.5,1.5,.8),ink)
        for sign in (-1,1):_natural_eye(s,sign*12,16,8,1.4,dark);_fan_fin(s,(sign*15,1,0),9,-1,1,light,.8)
        for j in range(28):x=(j%7-3)*4;y=-14+j//7*8;s.ell((x,y,9.2),(.9,.9,.35),dark)
        s.rod([(0,-18,0),(0,-25,0)],2,body);_fan_fin(s,(0,-25,0),10,-2.8,-.4,light,.6)
    elif k=='razorfish':
        s.fin([(-3,33,0),(8,26,0),(4,-12,0),(0,-34,0),(-5,-14,0)],3,body)
        s.rod([(0,-20,1),(0,-40,1)],1.1,light);_natural_eye(s,1,-15,3,1.0,dark)
        s.rod([(-3,29,2),(-5,-10,2),(0,-33,2)],.7,dark)
        _fan_fin(s,(2,30,0),10,.2,2.8,light,.6)
    elif k=='snipefish':
        s.ell((-7,-2,0),(15,18,5),body);s.rod([(2,7,1),(28,18,1)],1.6,light);s.ell((29,18,2),(2.5,2,1.5),body)
        _natural_eye(s,2,12,4,1.6,dark);s.rod([(-7,15,0),(-16,38,0)],1.0,dark)
        _fan_fin(s,(-18,-12,0),12,2,4,light,.8);_fan_fin(s,(-4,-17,0),10,-2.9,-.2,light,.65)
    elif k=='garden_eel':
        s.ell((0,-28,-2),(29,3,15),dark)
        for x,h,dir in ((-19,42,-1),(0,57,1),(18,37,1)):
            pts=[(x,-26,0),(x,-12,0),(x+dir*3,h-30,0),(x+dir*9,h-24,0)]
            _variable_rod(s,pts,[2.4,2.4,2.2,2.1],body)
            p=pts[-1];s.ell(p,(3,3,2.5),body);_natural_eye(s,p[0]+dir*1.4,p[1]+1,2,0.7,light)
            for j in range(9):s.ell((x+dir*math.sin(j*.7)*2,-23+j*(h-3)/10,2),(.7,1,.4),light)
            _growth_ring(s,(x,-26,1),4,2,ink,.6)
    return s


MAMMAL_REVIEW5={
 'colugo':'banked side glide with oblique continuous patagium stretching to tail, asymmetric limb perspective and side head; no frontal square wings',
 'flying_squirrel':'downward three-quarter glide with unevenly extended forelimbs, curved scalloped side membranes and large flattened fan tail',
 'jerboa':'side airborne leap with small body, unequal flexed and extended giant hindlegs, long ears and a long trailing brush-tipped tail',
 'springhare':'side crouched haunches and profile rabbitlike ears, giant folded thigh and broad feet, a forepaw on a rock and long black-tipped tail',
 'gerbil':'close food-holding head and shoulders with rounded short ears, black eyes, large cheek pads, whiskers and a seed between both paws',
}
def mammal_review5(spec,color):
    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _MAMMAL_V4_ART[k]));ink=_hex_rgb('#1B2C37')
    if k=='colugo':
        s.ell((0,0,0),(9,22,5),body,angle=-.55)
        _mammal_profile_face(s,(15,24,0),(10,7,6),body,light,2.5,4)
        s.fin([(-7,11,-1),(-35,26,-4),(-25,-25,-4),(-6,-22,-1),(10,-35,-1),(20,-14,-2),(23,21,-1),(8,9,-1)],1.2,body)
        s.rod([(-5,11,1),(-35,26,-2)],1.4,dark);s.rod([(7,9,1),(23,21,1)],1.5,dark)
        s.rod([(-6,-13,0),(-25,-25,-2)],1.5,dark);s.rod([(5,-15,0),(20,-14,1)],1.5,dark)
        s.rod([(-1,-20,0),(10,-35,0)],1.4,dark)
        for j in range(18):
            a=j*2.4;s.ell((-8+math.cos(a)*16,math.sin(a)*18,-1),(.9,.8,.35),light)
        s.parts=_transform(s.parts,angle=.55,axis='y')
    elif k=='flying_squirrel':
        s.ell((0,0,0),(9,19,6),body,angle=.50);s.ell((-12,19,0),(12,9,7),body)
        for x in (-18,-7):_natural_eye(s,x,22,6,1.8,ink)
        s.ell((-16,15,6),(6,3,3),light);s.ell((-20,16,8),(1.6,1.2,1),ink)
        s.fin([(-6,11,-1),(-33,10,-2),(-26,-21,-2),(-4,-17,-1)],1.0,light)
        s.fin([(7,8,-1),(21,30,-2),(26,-14,-2),(6,-21,-1)],1.0,light)
        for p,q in [((-6,8,0),(-33,10,1)),((6,8,0),(21,30,1)),((-4,-14,0),(-26,-21,1)),((6,-14,0),(26,-14,1))]:s.rod([p,q],1.4,body)
        s.rod([(2,-15,0),(10,-32,0),(31,-37,0)],4.5,body)
        for j in range(11):s.rod([(10,-31,1),(25+j,-44+j*.8,1)],.7,light if j%3==0 else body)
        for sign in (-1,1):s.ell((-12+sign*8,28,0),(3,4,2),body)
        s.parts=_transform(s.parts,angle=-.25)
    elif k=='jerboa':
        s.ell((-2,3,0),(9,12,7),body,angle=-.5);_mammal_profile_face(s,(10,17,0),(7,6,4),body,light,2,3)
        s.ell((5,29,0),(2,11,1.5),body,angle=.25);s.ell((12,29,-1),(2,10,1.4),body,angle=-.2)
        s.rod([(-5,-5,1),(-21,-14,1),(-5,-22,2),(11,-22,3)],1.6,body)
        s.rod([(3,-5,-2),(19,-11,-2),(30,-30,-1),(44,-28,1)],1.4,body)
        s.rod([(5,9,2),(17,4,3),(21,8,4)],.8,body)
        s.rod([(-8,-2,0),(-27,4,0),(-41,19,0),(-42,31,0)],.8,body);s.ell((-42,33,0),(2.5,4,2),dark)
        s.parts=_transform(s.parts,angle=-.25)
    elif k=='springhare':
        s.ell((-8,-3,0),(20,20,12),body);s.ell((12,2,0),(10,13,9),body)
        _mammal_profile_face(s,(22,16,0),(10,8,6),body,light,2,5)
        s.ell((15,32,0),(3,13,2),body,angle=.20);s.ell((23,33,-2),(3,12,2),body,angle=-.07)
        s.ell((-1,-12,7),(12,9,6),body);s.rod([(5,-13,9),(1,-25,10),(24,-25,10)],3.0,light)
        s.ell((-16,-24,-2),(16,4,5),body)
        s.add(_transformed(box((18,8,16),1.2,3),(31,-20,-2)),dark)
        s.rod([(16,7,2),(25,-4,5),(31,-16,7)],1.4,body)
        s.rod([(-23,-9,0),(-36,-25,0),(-53,-24,0)],2.0,body);s.ell((-54,-24,0),(5,3,3),dark)
    elif k=='gerbil':
        s.ell((0,-18,-4),(17,14,10),body);s.ell((0,6,0),(22,20,12),body)
        for sign in (-1,1):
            s.ell((sign*15,24,0),(6,7,3.5),body);s.ell((sign*15,24,3),(3.7,4.5,1),light)
            _natural_eye(s,sign*10,10,10,2,ink)
            s.ell((sign*7,-1,10),(10,7,5),light)
            s.rod([(sign*12,-13,4),(sign*10,-5,14),(sign*4,-8,17)],2.2,body)
            for j in range(7):s.rod([(sign*8,-2+j*.6,14),(sign*(23+j*1.5),-6+j*1.5,17)],.20,light)
        s.ell((0,1,16),(3,2,1.3),ink)
        s.ell((0,-10,19),(5,8,2.5),dark,angle=.15);s.rod([(0,-16,21),(1,-5,21)],.5,light)
        s.rod([(-14,-24,-4),(-29,-26,-3),(-31,-11,-3)],1.0,body);s.ell((-31,-9,-3),(2,2.5,2),dark)
    return s


FUNGUS_LAST15={
 'fly_agaric':'low-view scarlet convex cap with distinct pale veil warts, white lamellae, skirt ring and bulbous volva',
 'morel':'tall ovoid honeycomb cap with dark recessed pits and cream anastomosing ridges over hollow stalk',
 'oyster_mushroom':'overlapping lateral oyster shelves with decurrent white gill fans and short eccentric stems',
 'enoki':'tight unequal-height bundle of very slender stems topped by tiny glossy honey caps',
 'shiitake':'oblique broad brown cap with deep radial white cracking, thick pale gills and fibrous short stem',
 'king_oyster':'massive club-shaped white stem with small asymmetrical tan cap and strongly descending gills',
 'shaggy_inkcap':'tall closed cylindrical cap with overlapping shaggy white scales and black deliquescent dripping margin',
 'stinkhorn':'single long porous white stalk rising from ruptured egg, green slimy pitted conical head and apical pore',
 'black_trumpet':'open dark hollow trumpet with thin flared rippled rim and tapering continuous stalk',
 'saffron_milkcap':'top-oriented depressed orange cap with concentric growth zones, inrolled rim and orange latex drop',
 'shaggy_parasol':'very large flat scaly parasol over a tall thin snakeskin stem and prominent double ring',
 'amanita_caesarea':'orange egg-emerging cap and tall yellow stalk with yellow gills, white sac-like volva and hanging yellow ring',
 'destroying_angel':'single slender white mushroom with free lamellae, thin skirt ring and large basal sac, clean pointed cap',
 'inkcap':'dense curved group of small grey pleated bell caps with black fertile margins and pale slender stems',
 'blewit':'tilted violet mushroom exposing dense lilac gills, broad convex cap and short thick lavender stipe',
}
_FUNGUS_LAST_ART={
 'fly_agaric':('C9363D','D9C990','8D3E3A'),'morel':('A58138','D1B869','493B2C'),
 'oyster_mushroom':('8D8068','C4BE8C','536C65'),'enoki':('BF963C','DCC686','84663A'),
 'shiitake':('885131','C7B57B','4C4034'),'king_oyster':('BAAF7B','E0CEA0','8B744A'),
 'shaggy_inkcap':('BCBAA0','E0D1A9','293E46'),'stinkhorn':('B9C59A','6A8735','445F35'),
 'black_trumpet':('354D57','758C7E','1D3441'),'saffron_milkcap':('CB7D2F','E0AC43','8C4E2D'),
 'shaggy_parasol':('A58145','D2BB80','665137'),'amanita_caesarea':('DC8931','D6BA42','B7C4A4'),
 'destroying_angel':('C9D0B5','A9BCB2','708E91'),'inkcap':('687E80','C4C5A5','263C47'),
 'blewit':('8954A8','BC8BB9','4C4A8A')}
for _k,_p in _FUNGUS_LAST_ART.items():COLORS[_k]='#'+_p[0]

def _fungus_gills(s,center,rr,depth,tint,n=44):
    x,y,z=center
    for j in range(n):
        a=j*math.tau/n;b=a+.022
        s.fin([(x+math.cos(a)*rr*.16,y,z+math.sin(a)*rr*.16),(x+math.cos(a)*rr,y-depth*.15,z+math.sin(a)*rr),(x+math.cos(b)*rr,y-depth,z+math.sin(b)*rr),(x+math.cos(b)*rr*.16,y-depth*.65,z+math.sin(b)*rr*.16)],.18,tint)

def _fungus_cap(s,center,rr,hh,tint,kind='dome'):
    profiles={'dome':[(0,0),(rr,0),(rr*.93,hh*.55),(rr*.6,hh*.90),(0,hh)],'flat':[(0,0),(rr,0),(rr*.96,hh*.7),(rr*.4,hh),(0,hh)],'bell':[(0,0),(rr,0),(rr*.8,hh*.8),(rr*.35,hh),(0,hh)],'depressed':[(0,hh*.1),(rr*.35,hh*.15),(rr*.8,hh*.5),(rr,hh),(rr*.96,hh+1),(rr*.7,hh*.75),(rr*.2,hh*.3),(0,hh*.3)]}
    s.add(_transformed(lathe(profiles[kind],40),center),tint)

def fungus_last15(spec,color):
    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _FUNGUS_LAST_ART[k]));iv=_hex_rgb('#D7C997')
    if k=='fly_agaric':
        s.ell((0,-18,0),(5,17,5),light);s.ell((0,-30,0),(9,7,8),light)
        _fungus_cap(s,(0,6,0),28,15,body);_fungus_gills(s,(0,5,0),26,2,light)
        s.add(_transformed(lathe([(4,0),(10,-4),(9,-6),(4,-1)],28),(0,-3,0)),light)
        for j in range(55):
            a=j*2.399;rr=25*math.sqrt((j+.5)/55);y=7+14*math.sqrt(max(.02,1-(rr/29)**2));s.ell((rr*math.cos(a),y,rr*math.sin(a)),(1.2+j%3*.3,.65,1.1),light)
        s.parts=_b03_tilt(s.parts,.35)
    elif k=='morel':
        s.ell((0,-24,0),(6,12,5),light);s.ell((0,8,0),(14,27,11),dark)
        for row in range(9):
            y=-13+row*5.5;w=13*math.sqrt(max(.1,1-((y-8)/29)**2))
            for j in range(9):
                a=j*math.tau/9+(row%2)*.23;x=math.cos(a)*w;z=math.sin(a)*w*.8
                pts=[(x-1.5,y-2,z),(x-2,y+2,z+.4),(x+1,y+4,z),(x+2.2,y,z),(x-1.5,y-2,z)]
                s.rod(pts,.8,light if row%3 else body)
        s.rod([(-6,-12,8),(-9,3,9),(-4,24,8)],.7,body)
    elif k=='oyster_mushroom':
        s.rod([(-17,-27,-5),(-14,21,-5)],5,dark)
        for x,y,z,rr in ((-3,-16,1,22),(7,0,0,24),(-2,17,-2,18)):
            s.ell((x,y,z),(rr,4,rr*.7),body);s.ell((x+2,y-2,z+1),(rr*.85,1,rr*.6),light)
            for j in range(25):
                a=-1.4+j*2.8/24;s.rod([(-13,y-1,-4),(x+math.cos(a)*rr,y-4,z+math.sin(a)*rr*.7)],.35,light)
        s.parts=_b03_tilt(s.parts,.5)
    elif k=='enoki':
        for j in range(18):
            a=j*2.399;rr=10*math.sqrt((j+.5)/18);x=math.cos(a)*rr;z=math.sin(a)*rr;h=28+j%7*4
            s.rod([(x*.4,-29,z*.4),(x,-3,z),(x+math.sin(j)*2,h-29,z)],1.0,light)
            _fungus_cap(s,(x+math.sin(j)*2,h-29,z),3.7,3.0,body)
    elif k=='shiitake':
        s.rod([(-3,-27,0),(0,0,0)],5,light);_fungus_cap(s,(0,2,0),29,12,body,'flat');_fungus_gills(s,(0,1,0),27,2.5,light)
        for j in range(22):
            a=j*2.399;rr=7+j%5*4;s.rod([(math.cos(a)*rr,12,math.sin(a)*rr),(math.cos(a+.1)*(rr+4),11,math.sin(a+.1)*(rr+4))],.8,light)
        s.parts=_b03_tilt(s.parts,.7)
    elif k=='king_oyster':
        s.add(lathe([(0,-30),(9,-30),(13,-17),(10,2),(7,18),(0,18)],32),light)
        _fungus_cap(s,(5,18,0),18,8,body);_fungus_gills(s,(5,16,0),17,4,light)
        for j in range(10):s.rod([(-8+j*2,-25,10),(-5+j*1.3,11,8)],.25,body)
    elif k=='shaggy_inkcap':
        s.rod([(0,-33,0),(0,4,0)],3,light);_fungus_cap(s,(0,-6,0),15,38,body,'bell');_fungus_gills(s,(0,-7,0),14,4,dark)
        for j in range(70):
            a=j*2.399;y=-3+j%10*3;rr=14*(1-(y+6)/48*.45)
            s.fin([(math.cos(a)*rr,y,math.sin(a)*rr),(math.cos(a+.12)*(rr+2),y+4,math.sin(a+.12)*(rr+2)),(math.cos(a+.24)*rr,y,math.sin(a+.24)*rr)],.7,light)
        for j in range(12):a=j*math.tau/12;s.rod([(math.cos(a)*14,-5,math.sin(a)*14),(math.cos(a)*14,-10-j%4*2,math.sin(a)*14)],.65,dark)
    elif k=='stinkhorn':
        s.ell((0,-28,0),(11,9,10),light);s.add(lathe([(0,-28),(6,-28),(5,20),(0,20)],24),iv)
        _fungus_cap(s,(0,16,0),11,17,light,'bell');s.ell((0,33,0),(3,.8,3),dark)
        for j in range(48):a=j*2.399;y=18+j%6*2.4;rr=10*(1-(y-18)/22*.6);s.ell((math.cos(a)*rr,y,math.sin(a)*rr),(.8,1,.7),dark)
    elif k=='black_trumpet':
        for x,y,z,rr in ((-10,-28,0,21),(16,-21,-3,14)):
            s.add(_transformed(lathe([(0,0),(2,0),(4,18),(rr,39),(rr*.92,40),(rr*.7,34),(2.5,16),(0,4)],36),(x,y,z)),body)
            s.rod([(x+math.cos(a)*rr,y+40+math.sin(a*5)*1.5,z+math.sin(a)*rr) for a in np.linspace(0,math.tau,50)],.7,light)
    elif k=='saffron_milkcap':
        s.rod([(0,-24,0),(0,-2,0)],5,body);_fungus_cap(s,(0,0,0),29,8,body,'depressed');_fungus_gills(s,(0,-1,0),27,3,dark)
        for rr in (8,13,18,24):
            yy=2+(rr/29)*5;C.ring(s,(0,yy,0),rr,rr,.8,'xz',light if int(rr)%2 else dark)
        s.ell((23,5,2),(1.7,3.3,1.7),light);s.parts=_b03_tilt(s.parts,.92)
    elif k=='shaggy_parasol':
        s.rod([(0,-39,0),(0,7,0)],3.5,light);_fungus_cap(s,(0,8,0),31,9,body,'flat');_fungus_gills(s,(0,7,0),29,2,light)
        s.add(_transformed(lathe([(3,0),(9,-1),(9,-3),(3,-2)],24),(0,-8,0)),light)
        for j in range(45):
            a=j*2.399;rr=27*math.sqrt((j+.5)/45);s.fin([(math.cos(a)*rr,15,math.sin(a)*rr),(math.cos(a)*rr+2,17,math.sin(a)*rr),(math.cos(a)*rr+4,15,math.sin(a)*rr)],.6,dark)
        for j in range(10):s.rod([(-2,-35+j*4,3), (2,-31+j*4,3)],.6,body)
    elif k=='amanita_caesarea':
        s.ell((0,-25,0),(12,12,11),dark);s.add(lathe([(0,-30),(9,-30),(10,-20),(7,-17),(0,-28)],30),_hex_rgb('#D2D0AB'))
        s.rod([(0,-24,0),(0,8,0)],4,light);_fungus_cap(s,(0,9,0),25,16,body);_fungus_gills(s,(0,8,0),23,2.5,light)
        s.add(_transformed(lathe([(3,0),(10,-5),(9,-7),(3,-1)],28),(0,-2,0)),light)
    elif k=='destroying_angel':
        s.rod([(0,-32,0),(0,12,0)],3,body);s.add(lathe([(0,-33),(10,-33),(10,-20),(7,-16),(0,-29)],30),body)
        _fungus_cap(s,(0,13,0),25,13,body,'bell');_fungus_gills(s,(0,12,0),23,3,light)
        s.add(_transformed(lathe([(3,0),(10,-7),(9,-8),(3,-1)],28),(0,-1,0)),light)
        for j in range(8):s.rod([(-1+j*.35,-24,3),(-1+j*.35,8,3)],.2,dark)
    elif k=='inkcap':
        for x,y,z,rr in ((-18,-29,0,10),(-3,-30,-3,14),(17,-29,0,11),(8,-25,12,8)):
            h=29+rr;s.rod([(x*.5,y,z*.5),(x,y+h,z)],1.8,light);_fungus_cap(s,(x,y+h-6,z),rr,rr*1.6,body,'bell')
            for j in range(22):
                a=j*math.tau/22;s.rod([(x+math.cos(a)*rr,y+h-6,z+math.sin(a)*rr),(x+math.cos(a)*rr*.45,y+h+rr*.9,z+math.sin(a)*rr*.45)],.4,dark)
    elif k=='blewit':
        s.ell((0,-17,0),(7,17,6),light);_fungus_cap(s,(0,0,0),29,10,body);_fungus_gills(s,(0,-1,0),28,4,light,64)
        for j in range(14):s.rod([(-5+j*.7,-30,5),(-3+j*.5,-3,5)],.25,dark)
        s.parts=_b03_tilt(s.parts,-.65)
    return s


BIRD_FOREST11={
 'woodpecker':'vertical trunk-clinging woodpecker with stiff bracing tail, chisel bill, zygodactyl claws and red crown',
 'parrot':'red macaw perched sideways with large curved bill, white facial skin lines, blue-green long wings and long scarlet tail',
 'hummingbird':'hovering small green bird with spread swept wings, ruby gorget and long needle bill',
 'kingfisher':'head-first diagonal dive with broad cobalt head, long spear bill, orange breast and tucked pointed wings',
 'hoopoe':'close head and shoulder study with huge opened black-tipped cinnamon crest and long curved black bill',
 'swallow':'fast banking aerial silhouette with long curved tapered wings, dark blue back, rust throat and deeply forked tail streamers',
 'magpie':'side hopping corvid with long stepped blue-green tail, white scapular panel and one lifted wing',
 'raven':'large black head study with massive wedge-shaped bill, small dark eye and shaggy throat feathers',
 'pigeon':'side perched pigeon with inflated iridescent green-purple crop, two strong wing bars and pink gripping feet',
 'robin':'twig-perched side robin with round orange breast and cheek, olive brown back, short fine bill and slender legs',
 'golden_pheasant':'side head and cape study with golden swept crest, black-orange striped neck ruff, scarlet breast and long spotted tail',
}
_BIRD_FOREST_ART={
 'woodpecker':('2C4353','C5C6A6','C73D42'),'parrot':('C94343','2C8D79','285DAB'),
 'hummingbird':('1B956B','B53D75','285B8A'),'kingfisher':('245FAD','D48A35','309EA9'),
 'hoopoe':('BD8340','D5B265','263B4B'),'swallow':('285780','BB653D','B3BFA3'),
 'magpie':('28455C','BCC7AE','2F838B'),'raven':('263B53','405B70','172B3C'),
 'pigeon':('63819A','8255A0','2F8A78'),'robin':('815F3C','D47935','C2AE6A'),
 'golden_pheasant':('C7423B','D7AC32','2B4A5D')}
for _k,_p in _BIRD_FOREST_ART.items():COLORS[_k]='#'+_p[0]

def bird_forest11(spec,color):
    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _BIRD_FOREST_ART[k]));ink=_hex_rgb('#172D3B');gold=_hex_rgb('#C8A33E');wood=_hex_rgb('#78572F')
    if k=='woodpecker':
        s.add(_transformed(box((12,66,12),1,3),(-17,0,-6)),wood)
        s.ell((0,-5,0),(10,22,7),body,angle=-.20);s.ell((2,19,0),(9,9,6),body)
        s.ell((1,25,1),(7,4,4),dark);_bird_bill(s,(-4,20,4),(-25,17,4),2.2,ink);_natural_eye(s,-2,23,5,1.2,gold)
        s.fin([(-3,8,5),(11,0,4),(5,-23,3),(-4,-12,5)],1.5,light)
        for j in range(7):s.rod([(-3,-17+j*5,6),(7,-18+j*5,6)],.6,body)
        s.fin([(-4,-21,0),(-13,-37,0),(1,-31,0),(4,-18,0)],1.2,body)
        for y in (-6,5):
            s.rod([(-4,y,1),(-14,y-1,4)],1.0,body)
            for sign in (-1,1):s.rod([(-14,y-1,4),(-18,y+sign*4,3)],.6,ink)
    elif k=='parrot':
        s.rod([(-28,-28,-2),(26,-22,-2)],2.6,wood)
        s.ell((-2,-4,0),(13,23,9),body,angle=.15);s.ell((7,24,0),(12,12,9),body)
        s.ell((13,26,7),(7,7,2),_hex_rgb('#C4C7AE'));_natural_eye(s,14,28,8,1.4,gold)
        s.ell((23,25,3),(7,9,5),_hex_rgb('#A8A779'));s.fin([(21,28,7),(32,24,6),(27,12,6),(24,22,7)],2,ink)
        for j in range(4):s.rod([(9,23+j*2,9),(18,21+j*2,9)],.30,body)
        s.fin([(-10,12,5),(-19,-2,5),(-8,-29,3),(6,-9,7),(5,9,7)],1.6,light)
        for j in range(8):s.rod([(-15+j*2,2,7),(-11+j*2,-27,5)],.75,dark)
        for j in range(5):s.fin([(-7+j*3,-19,0),(-20+j*3,-52,0),(-10+j*2,-45,1)],1,body if j%2 else dark)
        for x in (-5,6):_bird_foot(s,(x,-20,0),(x+2,-25,1),(x+7,-25,2),ink)
    elif k=='hummingbird':
        s.ell((0,0,0),(6,13,5),body,angle=-.4);s.rod([(3,9,0),(10,18,0)],2.5,body);s.ell((13,20,0),(6,6,4),body)
        s.ell((14,15,4),(4,4,1.2),light);_natural_eye(s,16,22,3.7,1.0,gold);_bird_bill(s,(18,21,2),(42,25,2),.8,ink)
        _feather_wing(s,(-3,4,0),(-16,25,0),(-33,29,0),8,dark,7,body)
        _feather_wing(s,(4,3,0),(20,18,-2),(35,12,-2),7,body,7,dark)
        s.fin([(-2,-10,0),(-13,-23,0),(2,-19,0),(5,-10,0)],1,dark)
        s.rod([(4,-6,0),(10,-10,4)],.55,ink)
    elif k=='kingfisher':
        s.ell((0,6,0),(8,20,6),body,angle=-.55);s.ell((4,2,5),(6,16,2),light,angle=-.55)
        s.ell((14,-10,0),(12,10,7),body,angle=-.25);s.ell((17,-13,5),(7,3,1.7),light)
        _bird_bill(s,(22,-14,2),(43,-33,2),2.5,ink);_natural_eye(s,19,-6,6,1.25,gold)
        s.fin([(-8,21,2),(-20,34,1),(-6,8,3),(2,0,3)],1.5,dark)
        s.fin([(2,20,-2),(10,34,-2),(8,7,-1)],1.2,body)
        for j in range(7):s.ell((-8+j*2,18-j*2,5),(.6,.9,.3),dark)
    elif k=='hoopoe':
        s.ell((-4,-18,-2),(18,18,10),body);s.ell((0,1,0),(15,17,10),body)
        for j in range(13):
            a=.25+j*(math.pi-.5)/12;x=math.cos(a)*30;y=4+math.sin(a)*34
            s.fin([(0,4,-3),(x-2,y,-2),(x+2,y,-2)],1.0,body);s.ell((x,y,-1),(2,4,1),dark)
        _natural_eye(s,8,8,9,1.5,gold)
        s.rod([(12,2,8),(25,-2,9),(33,-13,9),(35,-24,9)],1.2,dark)
        for j in range(5):s.rod([(-18,-12+j*5,7),(-4,-17+j*4,9)],1.5,light if j%2 else dark)
    elif k=='swallow':
        s.ell((0,0,0),(5,15,4),body,angle=.25);s.ell((-2,15,0),(5,5,4),body);s.ell((-1,11,3),(4,4,1),light)
        _bird_bill(s,(-3,17,2),(-8,21,2),1,ink);_natural_eye(s,0,17,3.5,.9,gold)
        s.fin([(-3,6,0),(-18,24,0),(-39,20,0),(-18,6,0),(-4,-2,0)],1.2,body)
        s.fin([(3,6,0),(20,16,0),(35,0,0),(15,5,0),(3,-2,0)],1.2,body)
        for sign in (-1,1):s.fin([(sign*3,-11,0),(sign*18,-38,0),(sign*5,-22,0)],.8,body)
        s.ell((0,-1,3),(4,8,1),dark);s.parts=_transform(s.parts,angle=-.38)
    elif k=='magpie':
        s.ell((-4,2,0),(15,15,10),body);s.ell((12,18,0),(10,9,7),body);_bird_bill(s,(19,18,3),(33,16,3),2,ink);_natural_eye(s,17,21,6,1.2,gold)
        s.ell((-6,4,8),(9,11,2),light);s.fin([(-16,12,3),(-34,29,2),(-26,1,4),(-5,-5,4)],1.3,dark)
        for j in range(5):s.fin([(-13+j*2,-7,0),(-49+j*4,-31-j,0),(-25+j*3,-22,0)],.9,dark if j%2 else body)
        _bird_foot(s,(0,-8,0),(9,-21,0),(20,-22,2),ink);_bird_foot(s,(-9,-8,0),(-12,-20,0),(-8,-31,2),ink)
    elif k=='raven':
        s.ell((-12,-9,-3),(21,26,14),body);s.ell((1,13,0),(22,18,14),body)
        s.fin([(15,20,6),(44,13,4),(40,5,4),(17,6,6)],4,ink);s.rod([(19,8,10),(42,9,8)],.65,light)
        _natural_eye(s,12,22,12,1.8,_hex_rgb('#263341'))
        for j in range(20):
            x=-15+j%7*5;y=-22+j//7*6;s.fin([(x,y+8,8),(x+2,y-4,10),(x+4,y+7,8)],.8,light if j%4==0 else body)
    elif k=='pigeon':
        s.rod([(-26,-26,-3),(24,-23,-3)],2,wood);s.ell((-5,-3,0),(17,21,11),body);s.ell((10,14,0),(12,15,9),light);s.ell((14,28,0),(8,8,6),body)
        s.ell((12,10,8),(8,10,1.6),dark);_bird_bill(s,(20,28,3),(31,26,3),1.5,ink);s.ell((21,29,4),(3,1.5,1),_hex_rgb('#C5C9AE'));_natural_eye(s,18,31,5.5,1.2,gold)
        s.fin([(-15,12,6),(-24,-5,5),(-7,-23,5),(3,-3,8)],1.6,body)
        for y in (-1,-8):s.rod([(-20,y,7),(-8,y-4,9)],1.2,ink)
        for x in (-8,6):_bird_foot(s,(x,-18,0),(x,-24,1),(x+5,-25,2),_hex_rgb('#A8565B'))
    elif k=='robin':
        s.rod([(-25,-25,-3),(24,-14,-3)],1.4,wood);s.ell((-3,-3,0),(16,20,11),body);s.ell((8,8,5),(13,15,6),light);s.ell((10,21,0),(10,9,7),body);s.ell((14,18,6),(8,7,2),light)
        _natural_eye(s,15,24,6,1.5,ink);_bird_bill(s,(18,20,4),(30,21,4),1.0,ink)
        s.fin([(-15,7,5),(-18,-13,5),(-5,-23,4),(1,-1,7)],1.1,body)
        s.fin([(-10,-17,0),(-25,-27,0),(-18,-11,0)],1,body)
        for x in (-6,5):_bird_foot(s,(x,-18,0),(x,-24,1),(x+4,-23,2),dark)
    elif k=='golden_pheasant':
        s.ell((-6,-17,-3),(18,22,12),body);s.rod([(4,-2,0),(10,16,0)],5,light);s.ell((14,22,0),(10,9,6),light)
        for j in range(9):
            x=3+j*2;s.rod([(x,28,0),(x-14,35,0),(x-27,31,0)],1.0,light)
        for j in range(10):
            a=-1.1+j*.20;s.fin([(8,15,-1),(8+math.cos(a)*19,4+math.sin(a)*17,1),(8+math.cos(a+.10)*19,4+math.sin(a+.10)*17,1)],1.2,dark if j%2 else _hex_rgb('#D68A2D'))
        _natural_eye(s,19,25,5.5,1.3,gold);_bird_bill(s,(21,22,3),(32,21,3),1.4,gold)
        for j in range(4):
            pts=[(-19,-20,0),(-37,-26+j,0),(-50,-11+j*3,0),(-44,10+j*4,0)];s.rod(pts,1.5,light if j%2 else dark)
    return s


BIRD_LAST29={
 'marabou':'side standing massive stork with bald pink head, long thick bill, pendulous throat sac and white neck ruff',
 'frigatebird':'displaying black frigatebird with enormous red inflated gular pouch, asymmetric long angular wings and forked tail',
 'blue_footed_booby':'front courtship dance with one raised enormous blue webbed foot, folded brown wings and pale pointed head',
 'gannet':'vertical plunge-diving arrow with long white neck, golden head, blue eye-ring and swept tightly angled wings',
 'cormorant':'drying wings with curved hooked neck, extended asymmetric dark feather panels and long stiff tail',
 'anhinga':'low swimming snake-neck bird with slender S-neck, straight spear bill and narrow submerged body',
 'great_crested_grebe':'floating frontal courting grebe with black paired crest, broad chestnut cheek ruff and straight pink bill',
 'loon':'low floating black-necked loon with dagger bill, white throat collar and checkerboard back',
 'avocet':'front head-neck study with black crown and sharply upcurved narrow bill, elongated blue legs',
 'curlew':'side head study with very long sickle-shaped bill and densely streaked brown face',
 'oystercatcher':'rock-perched black-white shorebird with long red chisel bill, red eye ring and short stout pink feet',
 'jacana':'front stepping bird with four enormously elongated toes on each foot, chestnut wings and yellow frontal shield',
 'lapwing':'banking flight with broad rounded green-black wings, pale belly and long upswept black crest',
 'ringed_plover':'low pebble-ground crouch with single bold black breast band, white forehead and orange legs',
 'sandpiper':'rear three-quarter feeding posture with a lowered long bill, exposed barred rump and small fanned tail',
 'snipe':'close side face with straight oversized probing bill, high-set eye and longitudinal cream crown stripes',
 'rail_bird':'walking through exposed reed stems with compact rusty body, raised short tail and long separated toes',
 'coot':'large frontal black head study with continuous white forehead shield and broad pale bill',
 'moorhen':'side cautious stepping bird with red shield and yellow-tipped bill, white flank stripes and raised white undertail',
 'bustard':'displaying male with inflated white throat balloon, reversed black-white wing plumage and short raised fan',
 'kori_bustard':'heavy long-legged side bustard with thick striped neck, black crown crest and mottled tan back',
 'lyrebird':'male display with two outer lyre-shaped tail feathers enclosing fine radiating silvery filaments above small brown body',
 'paradise_bird':'displaying plumed bird with arched gold flank streamers, emerald throat, scarlet breast and long central tail wires',
 'quetzal':'front perched emerald bird with scarlet belly, rounded crest and two exceptionally long curled green tail coverts',
 'trogon':'side branch-perched broad-headed bird with red belly, dark eye-ring and broad horizontally barred black-white tail',
 'bee_eater':'upward aerial turn with long curved bill, yellow throat, black eye stripe and two central tail streamers',
 'roller_bird':'front flapping blue roller with broad rounded cobalt outer wings, turquoise covert panels and stout head',
 'nightjar':'low camouflaged roost with exceptionally wide open gape, rictal bristles, flattened head and long folded pointed wings',
 'swift':'top-view dark boomerang flight silhouette with long rigid scythe wings, tiny head and short forked tail',
}
_BIRD_LAST_ART={
 'marabou':('334451','C19A73','AD625A'),'frigatebird':('253F4C','C63842','457784'),
 'blue_footed_booby':('8A7150','BFC6AB','2798B5'),'gannet':('C6CCB3','DBB25B','2B526E'),
 'cormorant':('24505A','678E7B','C1A54B'),'anhinga':('394B45','9A7D49','BCA86E'),
 'great_crested_grebe':('77634C','B76D35','293E4A'),'loon':('253E51','C1C5AA','4E7A7C'),
 'avocet':('C1C6AE','273C49','457A9A'),'curlew':('957441','CCAC66','4D4D3C'),
 'oystercatcher':('283F4D','C0C8B0','CE5837'),'jacana':('A96D37','364A4D','CDB445'),
 'lapwing':('22695F','B8BFA5','2D4260'),'ringed_plover':('A58C55','C9C49B','303E48'),
 'sandpiper':('9F885A','C9BA87','4E625C'),'snipe':('87653E','D0B376','414B40'),
 'rail_bird':('A87342','BCA36A','4B5D51'),'coot':('263F4B','C6C9AE','647E7F'),
 'moorhen':('335252','BD3E3B','C8B14C'),'bustard':('B8BA94','D4CA9D','354A47'),
 'kori_bustard':('A28B57','C7BA86','3E5450'),'lyrebird':('795337','B4AC7F','3D4D52'),
 'paradise_bird':('AD4C34','DAB343','278264'),'quetzal':('26856B','C63F4C','2E5F8B'),
 'trogon':('327A70','BB3D4D','283E51'),'bee_eater':('258F96','D4B443','4A69A8'),
 'roller_bird':('2B86A8','4CB4AD','3C4EA0'),'nightjar':('7B6F4E','B8A56A','3D4C48'),
 'swift':('2C465A','596F7F','9B9A73')}
for _k,_p in _BIRD_LAST_ART.items():COLORS[_k]='#'+_p[0]

def bird_last29(spec,color):
    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _BIRD_LAST_ART[k]));ink=_hex_rgb('#192D39');gold=_hex_rgb('#CCA041');cream=_hex_rgb('#CEC59A');red=_hex_rgb('#BD493D');wood=_hex_rgb('#76552D')
    if k=='marabou':
        s.ell((-4,-2,0),(18,24,12),body);s.ell((10,-3,8),(10,19,2),cream)
        s.rod([(8,17,0),(17,36,0)],4,dark);s.ell((20,40,0),(8,7,5),dark)
        _bird_bill(s,(24,41,2),(48,36,2),3.2,light);_natural_eye(s,24,43,4.5,1.2,gold)
        s.ell((17,19,5),(4,12,3),dark)
        for j in range(9):a=j*math.tau/9;s.ell((8+math.cos(a)*8,16+math.sin(a)*4,2),(3,2,2),cream)
        for x in (-12,4):_bird_foot(s,(x,-20,0),(x+2,-35,0),(x+5,-48,1),light)
    elif k=='frigatebird':
        s.ell((0,-4,0),(7,18,6),body);s.rod([(0,9,0),(1,25,0)],2.7,body);s.ell((2,28,0),(6,5,4),body)
        s.ell((0,12,6),(12,15,8),light);_bird_bill(s,(6,29,2),(24,29,2),1.6,ink);s.rod([(23,29,2),(23,25,2)],.7,ink)
        _natural_eye(s,5,30,3.5,1,gold)
        _feather_wing(s,(-4,4,0),(-25,26,0),(-48,18,0),10,body,11,dark)
        _feather_wing(s,(4,4,0),(21,15,0),(43,34,0),8,body,10,dark)
        for sign in (-1,1):s.fin([(sign*3,-17,0),(sign*20,-41,0),(sign*6,-27,0)],1,body)
    elif k=='blue_footed_booby':
        s.ell((0,0,0),(13,23,9),cream);s.ell((0,26,0),(8,12,6),cream);_bird_bill(s,(0,28,6),(0,22,23),2.1,dark)
        for sign in (-1,1):
            _natural_eye(s,sign*5,30,5,1.3,gold);s.fin([(sign*8,13,3),(sign*16,-6,2),(sign*6,-25,1)],1.5,body)
        _bird_foot(s,(-6,-20,0),(-11,-30,0),(-14,-37,2),dark)
        s.fin([(-20,-37,2),(-4,-37,14),(-4,-40,1)],1.6,dark)
        s.rod([(6,-20,0),(15,-25,0),(20,-14,4)],1.0,dark);s.fin([(14,-15,4),(29,-10,11),(27,-20,4)],1.5,dark)
    elif k=='gannet':
        s.ell((0,3,0),(7,23,6),body);s.rod([(0,-12,0),(0,-26,0)],3,body);s.ell((0,-29,0),(5,7,4),light)
        _bird_bill(s,(0,-31,4),(0,-51,4),1.9,dark)
        for sign in (-1,1):
            s.fin([(sign*4,10,0),(sign*17,34,0),(sign*20,45,0),(sign*8,27,0),(sign*3,-3,0)],1.3,body)
            s.fin([(sign*12,29,1),(sign*20,45,1),(sign*20,30,1)],.6,dark)
            _natural_eye(s,sign*3,-27,3.7,1,_hex_rgb('#3897AB'))
        s.fin([(-4,22,0),(-10,34,0),(10,34,0),(4,22,0)],1,body)
        s.parts=_transform(s.parts,angle=.22)
    elif k=='cormorant':
        s.ell((0,-7,0),(10,23,7),body);s.rod([(0,8,0),(3,27,0),(14,34,0)],3.0,body);s.ell((17,34,0),(6,5,4),body)
        _bird_bill(s,(20,35,2),(34,33,2),1.6,gold);s.rod([(33,33,2),(31,29,2)],.7,gold);_natural_eye(s,21,36,3.5,1.2,light)
        _feather_wing(s,(-6,8,0),(-25,11,0),(-43,-1,0),13,body,12,light)
        _feather_wing(s,(6,7,0),(23,19,0),(38,11,0),12,body,11,light)
        s.fin([(-5,-22,0),(-14,-42,0),(12,-42,0),(5,-22,0)],1.2,body)
        for x in (-5,5):_bird_foot(s,(x,-22,0),(x,-33,0),(x+4,-36,1),gold)
    elif k=='anhinga':
        s.ell((-9,-13,0),(25,5,7),body);s.rod([(9,-12,0),(20,1,0),(12,19,0),(22,31,0)],2.3,light)
        s.ell((25,33,0),(5,4,3),body);_bird_bill(s,(28,33,1),(47,34,1),1.2,gold);_natural_eye(s,26,35,2.8,1,gold)
        s.fin([(-28,-13,0),(-46,-9,0),(-43,-17,0)],1,dark)
        for j in range(8):s.rod([(-28+j*5,-12,6),(-26+j*5,-15,6)],.5,light)
    elif k=='great_crested_grebe':
        s.ell((0,-16,0),(22,10,11),body);s.rod([(4,-10,0),(3,13,0)],3.8,cream);s.ell((2,20,0),(9,7,6),cream)
        for sign in (-1,1):
            s.fin([(sign*3,21,0),(sign*13,35,0),(sign*10,20,0)],1.2,dark)
            for j in range(6):s.rod([(sign*6,14,4),(sign*(14+j),12-j*2,5)],1.1,light if j<4 else dark)
            _natural_eye(s,2+sign*5,23,5,1.1,red)
        _bird_bill(s,(2,20,6),(2,17,21),1.8,red)
    elif k=='loon':
        s.ell((-7,-12,0),(28,9,11),body);s.rod([(15,-10,0),(18,9,0)],4,body);s.ell((22,15,0),(9,8,6),body)
        _bird_bill(s,(29,16,2),(45,17,2),2,ink);_natural_eye(s,27,18,5,1.2,red)
        s.rod([(15,6,6),(23,4,7)],1.5,cream)
        for row in range(4):
            for j in range(11):s.ell((-31+j*4,-17+row*3,8.5),(1.3,.8,.4),cream if (row+j)%2 else body)
    elif k=='avocet':
        s.ell((0,-16,0),(12,17,8),body);s.rod([(0,-2,0),(1,19,0)],2.8,body);s.ell((2,24,0),(7,6,5),light)
        s.rod([(3,22,5),(5,18,20),(10,24,33),(15,32,35)],.9,light)
        for sign in (-1,1):_natural_eye(s,2+sign*4,27,4.5,1.1,gold);_bird_foot(s,(sign*5,-27,0),(sign*8,-40,0),(sign*12,-50,1),dark)
    elif k in ('curlew','snipe'):
        s.ell((-13,-12,-2),(18,23,12),body);s.ell((2,12,0),(19,16,12),body)
        _natural_eye(s,9,19,10,1.7,ink)
        if k=='curlew':s.rod([(17,12,9),(36,5,10),(44,-11,10),(41,-29,10)],1.4,dark)
        else:_bird_bill(s,(17,11,8),(56,8,8),1.8,dark)
        for j in range(17):
            x=-23+j*2.5;s.rod([(x,-19,9),(x+7,11,10)],.55,light if j%2 else dark)
        for j in range(3):s.rod([(-13+j*6,22,8),(8+j*4,25,8)],.8,light)
    elif k=='oystercatcher':
        s.add(_transformed(box((41,9,23),1.7,3),(0,-28,-4)),_hex_rgb('#5C747B'))
        s.ell((-4,-3,0),(21,15,10),body);s.ell((2,-8,8),(14,8,2),light);s.rod([(12,6,0),(18,22,0)],4,body);s.ell((22,25,0),(8,7,5),body)
        _bird_bill(s,(27,25,2),(49,24,2),2.4,dark);_natural_eye(s,25,28,4.5,1.5,dark)
        for x in (-10,8):_bird_foot(s,(x,-15,0),(x,-23,0),(x+5,-27,1),dark)
    elif k=='jacana':
        s.ell((0,4,0),(12,18,8),body);s.rod([(0,16,0),(2,30,0)],3,light);s.ell((3,33,0),(7,6,5),light)
        _bird_bill(s,(3,32,5),(3,28,16),1.7,dark);s.ell((3,38,2),(4,5,1.5),dark)
        for sign in (-1,1):
            _natural_eye(s,3+sign*4,35,4.5,1.1,gold)
            s.rod([(sign*5,-10,0),(sign*12,-22,0),(sign*18,-30,2)],1.0,dark)
            for j in range(4):s.rod([(sign*18,-30,2),(sign*(9+j*9),-43+j%2*3,4)],.55,dark)
        s.fin([(-7,11,6),(-15,-8,5),(-7,-19,3),(0,-4,7)],1.2,body)
    elif k=='lapwing':
        s.ell((0,0,0),(7,16,5),body);s.ell((0,-3,4),(5,11,1.5),light);s.ell((1,18,0),(6,6,4),body)
        s.rod([(0,22,0),(-4,34,0),(-12,37,0)],.65,dark);_bird_bill(s,(4,18,3),(12,17,3),1.4,ink)
        for sign in (-1,1):
            _feather_wing(s,(sign*5,8,0),(sign*24,18,0),(sign*36,4,0),18,body,10,dark)
            s.fin([(sign*6,7,2),(sign*22,15,2),(sign*30,5,2),(sign*9,-3,2)],.7,light)
        s.fin([(-4,-13,0),(-12,-27,0),(12,-27,0),(4,-13,0)],1,body);s.parts=_transform(s.parts,angle=.62)
    elif k=='ringed_plover':
        s.ell((-4,-7,0),(23,17,13),body);s.ell((14,10,0),(11,9,8),body);s.ell((17,8,6),(8,6,2),light)
        s.rod([(4,3,10),(11,-1,12),(21,1,9)],2.8,dark);s.rod([(9,15,7),(17,17,6)],1.5,light)
        _natural_eye(s,20,14,6,1.4,gold);_bird_bill(s,(23,10,4),(35,10,4),1.6,gold);s.ell((32,10,5),(3,1.5,1),dark)
        for x in (-10,8):_bird_foot(s,(x,-17,0),(x,-26,0),(x+6,-27,2),gold)
        for j in range(7):s.ell((-24+j*8,-29,1),(3,2,2),dark)
    elif k=='sandpiper':
        s.ell((0,3,0),(15,19,9),body,angle=-.5);s.rod([(9,14,0),(23,6,0),(27,-6,0)],3,body);s.ell((28,-9,0),(7,6,5),body)
        _bird_bill(s,(31,-12,3),(39,-29,3),1.0,dark);_natural_eye(s,32,-7,4,1,gold)
        for x in (-5,7):_bird_foot(s,(x,-9,0),(x-2,-23,0),(x+5,-32,1),dark)
        for j in range(7):s.fin([(-6+j*2,17,0),(-20+j*5,30,0),(-6+j*2,8,0)],.8,light if j%2 else body)
        for j in range(22):s.rod([(-12+j%6*4,-5+j//6*6,8),(-9+j%6*4,-6+j//6*6,8)],.45,dark)
    elif k=='rail_bird':
        s.ell((-7,-3,0),(23,14,11),body);s.rod([(10,5,0),(19,19,0)],4,body);s.ell((23,23,0),(9,7,6),body);_bird_bill(s,(29,23,3),(46,21,3),1.8,light)
        _natural_eye(s,27,26,5,1.2,gold)
        for x,h in ((-16,-30),(9,-22)):_bird_foot(s,(x,-11,0),(x+3,h+7,0),(x+9,h,2),dark)
        s.fin([(-24,0,0),(-34,16,0),(-32,-1,0)],1,body)
        for j in range(7):s.rod([(-29+j*9,-34,-7),(-27+j*9,8+j%3*7,-7)],.5,_hex_rgb('#8A9750'))
    elif k=='coot':
        s.ell((0,-10,-3),(23,25,15),body);s.ell((0,12,0),(21,20,14),body)
        s.ell((0,25,12),(6,13,2),light);s.fin([(-8,9,13),(0,-9,22),(8,9,13),(0,16,13)],2,light)
        for sign in (-1,1):_natural_eye(s,sign*12,17,11,1.8,_hex_rgb('#A74D3D'))
        for j in range(17):x=-18+j*2.2;s.rod([(x,-26,9),(x+2,-9,13)],.3,dark)
    elif k=='moorhen':
        s.ell((-7,-2,0),(23,16,11),body);s.rod([(10,7,0),(18,22,0)],4,body);s.ell((23,26,0),(9,8,6),body)
        s.ell((28,31,3),(4,6,2),light);_bird_bill(s,(29,26,3),(41,23,3),2,light);s.ell((39,23,4),(3,1.6,1),dark);_natural_eye(s,28,29,5,1.1,red)
        for j in range(6):s.rod([(-23+j*5,-3,10),(-20+j*5,-8,9)],.9,cream)
        s.fin([(-23,2,0),(-35,18,0),(-31,0,0)],1.1,cream)
        _bird_foot(s,(-15,-13,0),(-12,-29,0),(-2,-34,2),dark);_bird_foot(s,(7,-12,0),(18,-22,0),(27,-18,2),dark)
    elif k=='bustard':
        s.ell((0,-9,0),(22,23,14),body);s.ell((0,17,5),(19,20,12),light);s.ell((7,31,0),(8,7,5),body);_bird_bill(s,(12,32,3),(23,30,3),2,dark)
        for sign in (-1,1):
            _feather_wing(s,(sign*8,2,0),(sign*22,13,0),(sign*28,3,0),17,light,8,dark)
            _bird_foot(s,(sign*9,-25,0),(sign*10,-37,0),(sign*16,-43,1),dark)
        for j in range(10):s.fin([(-3,-5,-6),(-23+j*5,29,-7),(-19+j*5,30,-7)],1,body if j%2 else dark)
    elif k=='kori_bustard':
        s.ell((-8,-3,0),(28,17,14),body);s.rod([(15,10,0),(19,31,0)],5,light);s.ell((24,36,0),(10,7,6),light)
        _bird_bill(s,(31,36,3),(45,33,3),2.3,dark);_natural_eye(s,29,39,5,1.2,gold)
        for j in range(8):s.rod([(18,40,0),(10+j*2,49+j%2*3,0)],.65,dark)
        for y in range(14,31,3):s.rod([(16,y,4),(23,y-1,5)],.6,dark)
        for x,z in ((-20,1),(8,1)):_bird_foot(s,(x,-15,z),(x+5,-33,z),(x+13,-44,z+2),dark)
        for j in range(45):s.ell((-29+j%12*4,-9+j//12*5,11),(.8,1,.4),light if j%3 else dark)
    elif k=='lyrebird':
        s.ell((0,-22,3),(12,15,8),body);s.rod([(4,-10,3),(8,3,3)],2.8,body);s.ell((10,7,3),(6,5,4),body);_bird_bill(s,(14,7,6),(26,7,6),1.2,ink)
        for sign in (-1,1):
            pts=[(0,-24,-3),(sign*24,-10,-3),(sign*34,19,-3),(sign*23,37,-3),(sign*8,30,-3)];s.rod(pts,1.3,light)
            for j in range(17):
                s.rod([(0,-21,-2),(sign*(5+j*1.5),12+j*.8,-2),(sign*(5+j*1.5)-sign*5,24+j*.6,-2)],.28,light if j%2 else dark)
        for x in (-5,5):_bird_foot(s,(x,-32,1),(x,-42,1),(x+6,-44,2),dark)
    elif k=='paradise_bird':
        s.ell((0,-5,0),(10,19,7),body);s.ell((0,18,0),(7,8,5),light);s.ell((0,11,5),(6,7,2),dark)
        for sign in (-1,1):
            for j in range(13):
                pts=[(sign*7,3,-2),(sign*(17+j*.7),24,-2),(sign*(34+j*.8),28-j*.6,-2),(sign*(32+j*.8),-13-j*.9,-2)];s.rod(pts,.65,light)
            s.rod([(sign*3,-18,0),(sign*10,-43,0),(sign*3,-55,0)],.55,body)
            _natural_eye(s,sign*4,21,4.5,1,gold)
        _bird_bill(s,(0,19,5),(0,17,13),1.5,ink)
    elif k=='quetzal':
        s.rod([(-24,-17,-3),(24,-11,-3)],2,wood)
        s.ell((0,4,0),(11,23,8),body);s.ell((2,-2,7),(8,16,2),light);s.ell((0,29,0),(10,10,7),body);s.ell((0,36,-1),(8,8,6),body)
        for sign in (-1,1):_natural_eye(s,sign*5,31,6,1.3,ink);_bird_foot(s,(sign*5,-14,0),(sign*6,-18,1),(sign*9,-16,2),gold)
        _bird_bill(s,(0,28,6),(0,25,15),2,gold)
        for sign in (-1,1):
            pts=[(sign*5,-12,0),(sign*13,-31,0),(sign*16,-57,0),(sign*6,-72,0),(sign*18,-80,0)];s.rod(pts,2.0,body)
            s.rod([(x+sign*2,y,z+.8) for x,y,z in pts],.55,dark)
    elif k=='trogon':
        s.rod([(-22,-20,-2),(22,-14,-2)],2,wood);s.ell((-3,0,0),(13,24,9),body);s.ell((5,-5,7),(9,18,2),light);s.ell((9,26,0),(13,11,8),body)
        s.ell((16,28,7),(5,5,1),dark);_natural_eye(s,16,29,8,1.3,gold);_bird_bill(s,(20,24,4),(32,23,4),2,gold)
        s.fin([(-12,12,6),(-20,-12,5),(-6,-25,4),(1,-3,7)],1.4,dark)
        s.fin([(-9,-18,0),(-13,-51,0),(9,-51,0),(6,-17,0)],1.5,dark)
        for y in range(-47,-18,5):s.rod([(-11,y,2),(8,y,2)],.9,cream)
        for x in (-4,6):_bird_foot(s,(x,-16,0),(x,-20,1),(x+5,-18,2),gold)
    elif k=='bee_eater':
        s.ell((0,0,0),(6,18,5),body,angle=-.3);s.ell((7,20,0),(8,7,5),body);s.ell((11,14,4),(6,5,1.5),light)
        s.rod([(8,22,5),(18,23,4)],1.1,ink);s.rod([(13,22,1),(29,28,1),(37,26,1)],1.0,ink);_natural_eye(s,13,23,4.5,1,gold)
        _feather_wing(s,(-3,5,0),(-17,22,0),(-31,18,0),9,dark,8,body)
        _feather_wing(s,(4,5,-1),(20,7,-1),(34,-4,-1),8,body,8,dark)
        for x in (-2,2):s.rod([(x,-15,0),(x-5,-39,0)],.65,dark)
        s.parts=_transform(s.parts,angle=-.25)
    elif k=='roller_bird':
        s.ell((0,-5,0),(10,19,7),body);s.ell((0,19,0),(10,10,7),light);_bird_bill(s,(0,18,6),(0,14,17),2.2,ink)
        for sign in (-1,1):
            _natural_eye(s,sign*6,22,6,1.3,gold)
            _feather_wing(s,(sign*6,8,0),(sign*25,26,0),(sign*34,17,0),18,dark,10,body)
            s.fin([(sign*8,8,2),(sign*24,23,2),(sign*26,11,2),(sign*10,-2,2)],.8,light)
        s.fin([(-6,-20,0),(-13,-35,0),(12,-35,0),(6,-20,0)],1.1,body)
    elif k=='nightjar':
        s.ell((-5,-7,0),(28,10,12),body);s.ell((24,-1,0),(15,9,10),body)
        s.ell((31,-2,9),(11,6,2),ink);s.rod([(21,1,10),(31,5,11),(41,0,10)],1.1,light)
        _natural_eye(s,31,6,8,1.9,ink)
        s.fin([(-24,0,7),(-33,-14,6),(4,-20,5),(15,-2,8)],1.2,dark)
        for j in range(45):s.rod([(-29+j%12*4,-12+j//12*4,9),(-25+j%12*4,-13+j//12*4,9)],.45,light)
        for j in range(7):s.rod([(23,0,10),(26+j*2,12+j*.5,12)],.3,light)
    elif k=='swift':
        s.ell((0,0,0),(4,14,3),body);s.ell((0,13,0),(4,4,3),body)
        for sign in (-1,1):
            s.fin([(sign*3,8,0),(sign*21,25,0),(sign*47,26,0),(sign*23,16,0),(sign*6,-4,0)],1.1,body)
            for j in range(7):s.rod([(sign*10,10,1),(sign*(22+j*3),19+j*.8,1)],.28,light)
        s.fin([(-3,-11,0),(-9,-25,0),(0,-20,0),(9,-25,0),(3,-11,0)],.8,body)
        s.ell((0,10,2),(2.5,3,.5),dark)
    return s


FUNGUS_REVIEW2={
 'jelly_tooth':'three lateral gelatinous grey-blue fans growing directly from a log, short attachment and dense short underside teeth; no tall stalk',
 'hedgehog_mushroom':'large oblique underside study of one irregular ochre cap, individually enlarged short ivory teeth and thick off-centre bent stipe',
}
def fungus_review2(spec,color):
    s=Sculpture(color)
    if spec.key=='jelly_tooth':
        gel=_hex_rgb('#8FAEA8');rim=_hex_rgb('#C2CCAF');teeth=_hex_rgb('#D1CFAB');wood=_hex_rgb('#685139')
        s.add(_transformed(box((11,62,15),1,3),(-24,0,-6)),wood)
        for x,y,z,rr in ((-5,-19,0,20),(2,2,-1,23),(-5,22,-3,17)):
            s.add(_transformed(A.sphere_mesh(1,30,14),(x,y,z),(rr,3.5,rr*.67)),gel,rough=.28)
            pts=[(x+math.cos(a)*rr,y+1,z+math.sin(a)*rr*.67) for a in np.linspace(-1.7,1.7,35)]
            s.rod(pts,.65,rim)
            for j in range(45):
                a=j*2.399;rad=math.sqrt((j+.5)/45);xx=x+math.cos(a)*rr*.9*rad;zz=z+math.sin(a)*rr*.58*rad
                _variable_rod(s,[(xx,y-2,zz),(xx,y-4,zz),(xx,y-6-j%2,zz)],[.55,.4,.05],teeth)
        s.parts=_b03_tilt(s.parts,.28)
    else:
        cap=_hex_rgb('#BF964A');iv=_hex_rgb('#D9C792');stem=_hex_rgb('#AE9C69')
        s.rod([(-15,-27,0),(-17,-12,0),(-10,2,0)],6.5,stem)
        s.ell((0,9,0),(30,9,24),cap);s.ell((1,5,0),(27,1.8,21),iv)
        for j in range(120):
            a=j*2.399;rr=math.sqrt((j+.5)/120);x=math.cos(a)*27*rr;z=math.sin(a)*21*rr
            if math.hypot((x+10)/1.0,z)<7:continue
            _variable_rod(s,[(x,4,z),(x,.5,z),(x,-3-j%3,z)],[.8,.6,.05],iv)
        s.parts=_b03_tilt(s.parts,-.75)
    return s


MARINE_LAST11={
 'oyster':'large open asymmetrical oyster with irregular layered outer valves, pale concave mantle, gill folds and adductor muscle',
 'conch':'parent-authored complete flared conch shell preserved, deep pink aperture and ochre exterior material separation and oblique view',
 'whelk':'parent-authored complete spiral whelk shell preserved, copper-brown whorls and darker siphonal region with oblique view',
 'abalone':'flattened ear-shaped shell with actual open respiratory perforations in the upper mesh, concentric ridges and iridescent inner foot',
 'comb_jelly':'ovoid comb jelly with eight meridional iridescent comb rows and two long looping tentacles with branched tentilla',
 'portuguese_manowar':'purple inflated asymmetric gas float with raised sail crest and long blue-pink helical tentacles hanging underneath',
 'sea_angel':'bare pelagic pteropod with tapering body, bright orange visceral core, broad wing-like parapodia and paired head lobes',
 'sea_butterfly':'shelled pelagic pteropod with small coiled translucent amber shell and two broad separate swimming lobes',
 'blue_dragon':'slender silver-blue nudibranch with three progressively smaller paired branched ceratal fans and tapered tail',
 'limpet':'strongly ribbed low conical shell with off-centre apex, thick striped mantle edge and broad grazing foot',
 'razor_clam':'two long narrow open brown valves in a V configuration, exposed pale muscular foot and paired siphons',
}
_MARINE_LAST_ART={
 'oyster':('5C776D','C8B98E','925A64'),'conch':('CA7549','DBA47A','954954'),
 'whelk':('A56035','D39B55','634537'),'abalone':('347D82','9C70AD','C1AB61'),
 'comb_jelly':('307BA9','8A5CB3','DBB75C'),'portuguese_manowar':('7A4BAB','319AB3','C95E97'),
 'sea_angel':('5CA7AC','D27B3D','487CA6'),'sea_butterfly':('BA9B56','5FA7B5','735C9B'),
 'blue_dragon':('2B6CA6','A9C8C5','263F81'),'limpet':('8D6F3D','C6B16A','4B6252'),
 'razor_clam':('9D6840','D0BA83','4B716A')}
for _k,_p in _MARINE_LAST_ART.items():COLORS[_k]='#'+_p[0]

def marine_last11(spec,color,base_parts):
    k=spec.key;s=Sculpture(color);body,light,dark=map(_hex_rgb,('#'+v for v in _MARINE_LAST_ART[k]));ink=_hex_rgb('#1B3441')
    if k in ('conch','whelk'):
        # Preserve the exact parent-authored shell meshes and topology.
        parts=[]
        for (vv,ii),t,m,rr in base_parts:
            tt=np.asarray(t,float)
            if np.allclose(tt,color,rtol=.04,atol=.015):tt=body
            elif np.mean(tt)>.65:tt=light
            elif np.mean(tt)<.28:tt=dark
            parts.append(((vv.copy(),ii.copy()),tuple(tt),min(m,.18),max(rr,.45)))
        return _transform(parts,angle=.30 if k=='conch' else -.27)
    if k=='oyster':
        s.ell((0,-12,-1),(27,19,4),body,angle=.12);s.ell((0,-11,3),(23,15,2),light,angle=.12)
        s.ell((0,17,-5),(26,23,4),body,angle=-.10);s.ell((1,18,-1),(22,19,2),light,angle=-.10)
        for j in range(8):
            a=-2.6+j*.7;pts=[(math.cos(t)*(24-j*.8),17+math.sin(t)*(21-j*.7),-1+j*.12) for t in np.linspace(0,math.tau,50)];s.rod(pts,.45,dark if j%3==0 else body)
        s.ell((6,-9,6),(6,5,1),dark)
        for j in range(13):s.rod([(-17+j*2.5,-20,4),(-10+j*1.4,-11,7),(12,-5,5)],.4,dark)
        s.rod([(-21,-12,6),(0,-27,5),(23,-12,5)],1.1,_hex_rgb('#B28680'))
    elif k=='abalone':
        # Build a perforated dome; omitted quads are real respiratory openings.
        n=48;verts=[];ix=[];side=n+1
        for j in range(side):
            z=(j/n*2-1)*22
            for i in range(side):
                x=(i/n*2-1)*30;u=(x/30)**2+(z/22)**2;y=12*math.sqrt(max(.01,1-u));normal=np.array([x/30**2,y/12**2,z/22**2]);normal/=np.linalg.norm(normal)
                verts.append((x,y,z,*normal))
        holes=[(-15,-13),(-17,-7),(-18,0),(-17,7),(-15,13)]
        for j in range(n):
            for i in range(n):
                x=((i+.5)/n*2-1)*30;z=((j+.5)/n*2-1)*22
                if (x/30)**2+(z/22)**2>.96 or any((x-a)**2+(z-b)**2<2.25**2 for a,b in holes):continue
                a=j*side+i;ix.extend((a,a+side,a+1,a+1,a+side,a+side+1))
        s.add((np.asarray(verts,dtype='f4'),np.asarray(ix,dtype='u4')),body,rough=.35)
        C.ring(s,(0,2,0),29,21,1.1,'xz',light)
        for rr in (10,16,22,27):
            pts=[]
            for aa in np.linspace(0,math.tau,70):
                x=math.cos(aa)*rr;z=math.sin(aa)*rr*.72
                if any((x-a)**2+(z-b)**2<3**2 for a,b in holes):
                    if len(pts)>2:s.rod(pts,.45,dark)
                    pts=[];continue
                yy=12*math.sqrt(max(.02,1-(x/30)**2-(z/22)**2))+.3;pts.append((x,yy,z))
            if len(pts)>2:s.rod(pts,.45,dark)
        s.ell((2,-1,0),(27,3,19),light);s.parts=_b03_tilt(s.parts,.82)
    elif k=='comb_jelly':
        s.ell((0,9,0),(17,23,14),body)
        for j in range(8):
            aa=j*math.tau/8;pts=[]
            for t in np.linspace(.12,math.pi-.12,45):pts.append((math.sin(t)*17*math.cos(aa),9+math.cos(t)*23,math.sin(t)*14*math.sin(aa)))
            s.rod(pts,.6,light if j%2 else dark)
            for q in range(2,43,2):
                x,y,z=pts[q];s.ell((x,y,z),(.7,.35,.7),_hex_rgb('#61B5C1') if q%4 else dark)
        for sign in (-1,1):
            pts=[(sign*12,-3,0),(sign*26,-20,0),(sign*19,-40,0),(sign*31,-50,0)]
            s.rod(pts,.55,light)
            for q in range(12):s.rod([(sign*(16+q*.6),-14-q*2.2,1),(sign*(23+q*.5),-16-q*2.2,2)],.22,dark)
    elif k=='portuguese_manowar':
        s.ell((-1,23,0),(30,9,10),body,angle=.10)
        s.fin([(-28,24,0),(-12,39,0),(7,42,0),(27,29,0),(20,24,0)],2.2,body)
        s.rod([(-26,26,2),(-11,38,2),(7,40,2),(26,29,2)],.7,light)
        for j in range(20):
            x=-24+j*2.5;length=30+j%7*4
            pts=[(x+math.sin(t*.3+j)*2,17-t,math.cos(t*.2+j)*2) for t in np.linspace(0,length,50)]
            s.rod(pts,.4 if j%3 else .7,light if j%3 else dark)
    elif k=='sea_angel':
        s.ell((0,1,0),(7,21,5),body);s.ell((0,6,4),(3.2,12,1.5),light);s.ell((0,22,0),(6,5,4),body)
        for sign in (-1,1):
            s.fin([(sign*4,11,0),(sign*27,25,0),(sign*29,10,0),(sign*16,-2,0),(sign*4,3,0)],.8,body)
            s.rod([(sign*5,10,1),(sign*16,17,1),(sign*26,15,1)],.45,dark)
            s.ell((sign*3.5,27,0),(2.5,5,2),light)
        s.fin([(-4,-14,0),(0,-33,0),(4,-14,0)],.8,dark)
    elif k=='sea_butterfly':
        # Shell and two parapodia are anatomically separate, unlike a bare sea angel.
        s.ell((0,2,0),(10,12,7),body)
        pts=[((1+t*.65)*math.cos(t),2+(1+t*.65)*math.sin(t),7) for t in np.linspace(0,math.pi*5,120)];s.rod(pts,.7,dark)
        for sign in (-1,1):
            s.fin([(sign*5,10,-1),(sign*26,30,-2),(sign*34,13,-2),(sign*23,-7,-1),(sign*8,-2,-1)],1,light)
            for j in range(7):s.rod([(sign*8,6,0),(sign*(18+j*2),-2+j*4,0)],.30,dark)
        s.rod([(0,-7,0),(1,-20,0),(-4,-25,0)],1.5,light)
    elif k=='blue_dragon':
        _variable_rod(s,[(0,-31,0),(0,-12,0),(0,8,0),(0,24,0)],[.2,2.7,4,3],light)
        s.ell((0,27,0),(5,6,3),light)
        for sign in (-1,1):
            for row,(yy,span) in enumerate(((14,28),(0,21),(-13,14))):
                s.rod([(sign*2,yy,0),(sign*span*.55,yy-2,0)],1.1,body)
                for q in range(7):
                    p=(sign*span*.45,yy-1,0);end=(sign*(span-abs(q-3)*1.8),yy+9-q*3,0)
                    _variable_rod(s,[p,end],[1.0,.15],body if q%2 else dark)
        s.rod([(0,26,2),(0,-25,2)],.7,body)
    elif k=='limpet':
        s.add(lathe([(0,-4),(28,-4),(29,-1),(22,3),(7,17),(0,19)],40),body)
        for j in range(45):
            a=j*math.tau/45;s.rod([(math.cos(a)*28,-1,math.sin(a)*28),(math.cos(a)*20,6,math.sin(a)*20),(3+math.cos(a)*3,17,math.sin(a)*3)],.65,light if j%3 else dark)
        s.ell((0,-5,0),(27,3,25),dark);C.ring(s,(0,-3,0),29,29,.9,'xz',light);s.parts=_b03_tilt(s.parts,.60)
    elif k=='razor_clam':
        for sign in (-1,1):
            s.add(_transformed(box((9,59,3),.3,3),(sign*8,0,0),angle=-sign*.12),body)
            s.add(_transformed(box((6,54,1),.15,2),(sign*7,0,2),angle=-sign*.12),light)
            for j in range(7):s.rod([(sign*5,-25+j*8,3),(sign*12,-24+j*8,3)],.35,dark)
        s.rod([(0,-24,0),(1,-35,1),(7,-43,1)],3.0,light)
        for sign in (-1,1):s.rod([(sign*2,22,0),(sign*4,38,0)],1.6,dark);s.ell((sign*4,38,0),(1.1,.6,1.1),ink)
    return s.parts


INVENTORY_REVIEW24={
 'conch':'actual PNG review: continuous thick three-dimensional expanding spiral shell, broad hollow pink aperture and flared outer lip; white disc removed',
 'whelk':'actual PNG review: continuous tall six-whorled spiral shell with broad hollow aperture and long open siphonal canal; zigzag tube removed',
 'muskox':'actual PNG pair review: frontal whole shaggy muskox with broad connected horn boss, curved horn tips and dense layered skirt; yak side pose retained',
 'sloth':'actual PNG pair review: upside-down three-toed sloth suspended by all four hooked limbs under a diagonal branch',
 'orangutan':'actual PNG pair review: seated broad-shouldered orangutan with large cheek flanges, one arm folded and one hand supporting body',
 'gibbon':'actual PNG pair review: one-arm swinging gibbon with extremely long raised arm, diagonal torso and opposite reaching arm',
 'raccoon':'actual PNG pair review: crouched whole raccoon with masked side head, hands reaching forward and curled visibly ringed tail',
 'badger':'actual PNG pair review: long side head study with wedge-shaped striped muzzle and enlarged digging foreclaw',
 'toucan':'actual PNG pair review: short perched side body with enormous three-colour high arched bill and red undertail',
 'hornbill':'actual PNG pair review: side head and neck study with prominent hollow casque, strongly decurved bill and wrinkled throat',
 'cockatoo':'actual PNG pair review: three-quarter head and shoulder with tall swept yellow crest, hooked bill and one raised gripping foot',
 'cricket':'actual PNG pair review: dorsal short-winged dark cricket with large bent femora, long antenna loops and visible rear cerci',
 'tarantula':'actual PNG pair review: rearing hairy tarantula with raised front legs, visible cheliceral fangs and robust bent rear legs',
 'glass_lizard':'actual PNG pair review: broad side head and upper trunk study with ear opening, visible eyelid and longitudinal stripes',
 'slowworm':'actual PNG pair review: compact low concentric coil with small rounded head, smooth bronze scales and short exposed tail',
 'halite':'actual PNG pair review: single three-dimensional cubic pink hopper facing forward, deep square growth recess and nested interior terraces',
 'chalcopyrite':'actual PNG pair review: one large unequal-edged tetragonal disphenoid twin with green oxidized crevice and small metallic satellites',
 'cuprite':'actual PNG pair review: ruby octahedral growth inside a dark open copper-bearing cavity rather than the magnetite matrix layout',
 'turkey_tail':'actual PNG pair review: broad overlapping frontal semicircular thin brackets with concentric brown cream blue growth bands',
 'chicken_of_woods':'actual PNG pair review: thick bright orange tiered shelves joined into a cascading colony, wide yellow margins and no thin concentric band template',
 'split_gill':'actual PNG pair review: one enlarged underside hairy fan with visibly forked radial split lamellae and eccentric attachment',
 'micro_trypanosoma':'actual PNG pair review: fusiform flattened cell with central nucleus, continuous undulating membrane and long free flagellum',
 'micro_suctorian':'actual PNG pair review: stalked pear-shaped suctorian with two anterior fascicles of capitate feeding tentacles, not a radial sun sphere',
 'micro_trichomonas':'actual PNG pair review: pear-shaped cell with anterior nucleus, four anterior flagella, side undulating membrane and posterior axostyle',
}

def _shell_continuous(s,kind):
    conch=kind=='conch';turns=3.7 if conch else 5.8;end=math.tau*turns;N=230;M=48
    exterior=_hex_rgb('#B97A45' if conch else '#A36B3E');inside=_hex_rgb('#D98C8B' if conch else '#C3A16A');lip=_hex_rgb('#ECBAA3' if conch else '#D4B87E');shadow=_hex_rgb('#754D46' if conch else '#62452F')
    rings=[];basis=[];v=[];ix=[]
    for j,t in enumerate(np.linspace(0,end,N)):
        r=.55*math.exp(math.log((19 if conch else 16)/.55)*t/end);a=t-end
        y=29-(45 if conch else 53)*(r/(19 if conch else 16))**.72
        center=np.array([r*math.cos(a),y,r*math.sin(a)])
        dr=r*math.log((19 if conch else 16)/.55)/end;dy=-(45 if conch else 53)*.72*(r/(19 if conch else 16))**.72*dr/r
        tang=np.array([dr*math.cos(a)-r*math.sin(a),dy,dr*math.sin(a)+r*math.cos(a)]);tang/=np.linalg.norm(tang)
        u=np.cross(tang,np.array([0.,1.,0.]));u/=np.linalg.norm(u);vv=np.cross(tang,u);vv/=np.linalg.norm(vv)
        ra=.25+r*(.67 if conch else .71);rb=.25+r*(.85 if conch else .83);flare=max(0,(t/end-.95)/.05)
        rings.append((center,u,vv,ra,rb,flare));basis.append(tang)
        for q in range(M):
            aa=q*math.tau/M;fx=1+(.70 if conch else .06)*flare*max(0,-math.cos(aa));n=u*math.cos(aa)+vv*math.sin(aa);n/=np.linalg.norm(n)
            p=center+u*(ra*math.cos(aa)*fx)+vv*(rb*math.sin(aa));v.append((*p,*n))
    for j in range(N-1):
        for q in range(M):a=j*M+q;b=j*M+(q+1)%M;ix.extend((a,b,b+M,a,b+M,a+M))
    # Close only the embryonic tip; the large terminal aperture stays open.
    v.append((*rings[0][0],*list(-basis[0])));cap=len(v)-1
    for q in range(M):ix.extend((cap,(q+1)%M,q))
    s.add((np.asarray(v,'f4'),np.asarray(ix,'u4')),exterior,rough=.48)
    # A real recessed inner shell wall connects to the terminal lip.
    inner=[];ii=[];start=N-42
    for center,u,vv,ra,rb,flare in rings[start:]:
        for q in range(M):
            aa=q*math.tau/M;fx=1+(.70 if conch else .06)*flare*max(0,-math.cos(aa));n=-(u*math.cos(aa)+vv*math.sin(aa));n/=np.linalg.norm(n)
            p=center+u*((ra-.8)*math.cos(aa)*fx)+vv*((rb-.8)*math.sin(aa));inner.append((*p,*n))
    for j in range(41):
        for q in range(M):a=j*M+q;b=j*M+(q+1)%M;ii.extend((a,b+M,b,a,a+M,b+M))
    s.add((np.asarray(inner,'f4'),np.asarray(ii,'u4')),inside,rough=.55)
    c,u,vv,ra,rb,flare=rings[-1];pts=[]
    for aa in np.linspace(0,math.tau,90):
        fx=1+(.70 if conch else .06)*max(0,-math.cos(aa));pts.append(tuple(c+u*(ra*math.cos(aa)*fx)+vv*(rb*math.sin(aa))))
    s.rod(pts,.75,lip)
    # Delicate axial growth ribs sit on the continuous body surface.
    for j in range(N//2,N-5,9 if conch else 6):
        c0,u0,v0,a0,b0,f0=rings[j];pts=[]
        for aa in np.linspace(-.3,math.pi*1.25,28):pts.append(tuple(c0+u0*(a0+.18)*math.cos(aa)+v0*(b0+.18)*math.sin(aa)))
        s.rod(pts,.22,lip if conch else shadow)
    if conch:
        for j in range(N-65,N-13,9):
            c0,u0,v0,a0,b0,f0=rings[j];p=c0+v0*b0*.96;s.cone(p,1.7,5.2,exterior,7,angle=.1)
    else:
        bottom=c-vv*(rb-.8);endp=bottom+np.array([1,-20,4]);side=u*2.5
        for sign in (-1,1):s.rod([bottom+sign*side,bottom+np.array([1,-12,2])+sign*side*.7,endp+sign*side*.3],.8,exterior)
        s.fin([bottom-side,bottom+side,endp+side*.3,endp-side*.3],.35,shadow)
    s.parts=_transform(s.parts,angle=-.14 if conch else .10)
    return s

def inventory_review24(spec,color):
    k=spec.key;s=Sculpture(color);ink=_hex_rgb('#20323B');cream=_hex_rgb('#D8C48A');wood=_hex_rgb('#6E522E')
    if k in ('conch','whelk'):return _shell_continuous(s,k)
    if k=='muskox':
        body=_hex_rgb('#6B503A');fringe=_hex_rgb('#9A7950');horn=_hex_rgb('#B1B5A0')
        s.ell((0,-5,0),(26,24,17),body);s.ell((0,20,3),(19,15,13),body)
        for sign in (-1,1):
            s.rod([(sign*2,31,3),(sign*14,29,4),(sign*25,13,4),(sign*32,20,4)],3.3,horn)
            s.ell((sign*8,31,4),(7,5,4),horn);_natural_eye(s,sign*9,24,14,1.2,cream)
            s.ell((sign*17,-28,4),(6,4,6),ink)
        s.ell((0,12,15),(10,7,5),fringe);s.ell((0,13,20),(5,2,1),ink)
        for j in range(31):
            a=j*2.399;x=math.cos(a)*24;z=math.sin(a)*13;s.rod([(x,4,z),(x*.95,-27-j%4,z+2)],1.1,fringe if j%3 else body)
    elif k in ('sloth','gibbon','orangutan'):
        if k=='sloth':
            body=_hex_rgb('#A09265');s.rod([(-32,19,-2),(33,32,-2)],2.5,wood)
            s.ell((0,1,0),(22,11,10),body,angle=.20);s.ell((23,-1,1),(10,8,7),cream)
            for sign in (-1,1):s.ell((23+sign*5,1,7),(3,1.7,.5),_hex_rgb('#74613F'));_natural_eye(s,23+sign*5,1,7.7,1,ink)
            for a,b,c in [((-17,4,3),(-22,15,3),(-21,22,3)),((10,8,3),(20,18,3),(22,29,3)),((-12,-1,-4),(-4,12,-4),(-6,26,-4)),((12,3,-4),(29,16,-4),(28,31,-4))]:
                s.rod([a,b,c],2.2,body)
                for j in range(3):s.rod([(c[0]+j-1,c[1]-2,c[2]),(c[0]+j-1,c[1]+3,c[2]-1),(c[0]+j-1,c[1]+1,c[2]-3)],.45,cream)
        elif k=='gibbon':
            body=_hex_rgb('#C2A56F');s.rod([(-22,39,-2),(23,39,-2)],2,wood)
            s.ell((2,-4,0),(9,18,7),body,angle=-.55);s.face((8,8,5),(14,14,0),(4,2,2),cream)
            s.rod([(5,5,0),(-10,22,0),(-17,39,0)],2,body);s.rod([(10,5,0),(28,-2,1),(35,13,2)],2,body)
            s.rod([(-4,-16,0),(-16,-30,0),(-7,-38,2)],2,body);s.rod([(6,-16,0),(13,-30,0),(24,-28,2)],2,body)
        else:
            body=_hex_rgb('#A75C32');s.ell((0,-6,0),(20,23,13),body);s.ell((1,20,0),(13,12,9),body)
            for sign in (-1,1):
                s.ell((1+sign*11,21,4),(7,10,3),_hex_rgb('#7A4933'));_natural_eye(s,1+sign*5,24,8,1.2,ink)
                s.ell((sign*15,-28,3),(11,5,7),_hex_rgb('#714831'))
            s.ell((2,15,9),(6,4,3),_hex_rgb('#BD8F68'));s.rod([(-15,5,0),(-29,-12,3),(-29,-30,6)],3.3,body)
            s.rod([(15,6,0),(27,0,3),(11,-2,12)],3,body)
            for j in range(30):s.rod([(-18+j%9*4,8-j//9*7,8),(-18+j%9*4,-3-j//9*7,11)],.55,body)
    elif k in ('raccoon','badger'):
        if k=='raccoon':
            body=_hex_rgb('#647D82');light=_hex_rgb('#BFC4A6');s.ell((-6,-5,0),(24,14,12),body);s.ell((20,6,0),(12,10,8),light)
            for sign in (-1,1):s.ell((20+sign*6,8,7),(4.3,3,1),ink);_natural_eye(s,20+sign*6,8,8,1.1,ink);s.ell((20+sign*8,15,0),(3,4,2),body)
            s.ell((24,1,9),(6,3,4),light);s.ell((28,2,12),(2,1.3,1),ink)
            for x in (-16,10):s.rod([(x,-10,2),(x+5,-23,6),(x+17,-22,9)],2,body)
            pts=[(-27,-4,0),(-38,-18,0),(-25,-31,0),(-7,-26,0)];s.rod(pts,4.5,body)
            for j in range(10):t=j/9*3;q=min(2,int(t));a=t-q;p=np.array(pts[q])*(1-a)+np.array(pts[q+1])*a;s.ell(p,(4.7,1.4,4.7),ink if j%2 else light)
        else:
            body=_hex_rgb('#7D8980');s.ell((-15,-11,-3),(18,23,14),body);s.ell((4,9,0),(22,14,12),cream,angle=-.1)
            s.ell((23,1,5),(15,5,7),cream);s.ell((35,2,10),(3,2,2),ink)
            s.rod([(-9,17,11),(8,13,12),(28,3,10)],3.0,ink);_natural_eye(s,10,14,12,1.3,ink)
            s.rod([(-9,-13,3),(4,-23,11),(18,-20,15)],4,body)
            for j in range(5):s.rod([(13+j*2,-19,16),(19+j*2,-28,17)],.7,cream)
    elif k in ('toucan','hornbill','cockatoo'):
        if k=='toucan':
            black=_hex_rgb('#28414D');s.rod([(-24,-26,-3),(23,-20,-3)],2,wood);s.ell((-9,-4,0),(12,24,9),black);s.ell((-2,2,7),(8,17,2),_hex_rgb('#DAB64D'));s.ell((5,23,0),(13,11,8),black)
            s.fin([(9,31,3),(35,30,3),(49,18,3),(41,11,3),(11,16,3)],5,_hex_rgb('#D7A235'))
            s.fin([(11,16,8),(41,11,8),(46,17,8),(11,20,8)],.6,_hex_rgb('#AD4A38'));s.ell((42,20,7),(5,6,2),ink)
            _natural_eye(s,8,26,7,1.5,_hex_rgb('#3C99A3'));s.fin([(-16,-21,0),(-22,-39,0),(-7,-38,0)],1.3,black)
            for x in (-12,-4):_bird_foot(s,(x,-20,0),(x,-26,1),(x+6,-24,2),ink)
        elif k=='hornbill':
            body=_hex_rgb('#546D5E');s.ell((-14,-11,-3),(19,24,14),body);s.ell((-1,13,0),(19,16,13),body)
            s.fin([(7,23,4),(39,20,4),(44,10,4),(35,-9,4),(24,-13,4),(31,6,4),(8,5,4)],4.5,_hex_rgb('#B79442'))
            s.fin([(2,26,0),(9,41,0),(32,37,0),(36,23,0)],5,_hex_rgb('#C8A33E'))
            s.rod([(7,29,6),(29,31,6)],.7,_hex_rgb('#6F6435'));_natural_eye(s,1,20,12,1.8,_hex_rgb('#BC603F'))
            for j in range(6):s.rod([(-10,-13+j*4,11),(7,-14+j*4,13)],.6,cream)
        else:
            body=_hex_rgb('#C6C9AA');s.ell((-8,-13,-3),(19,22,12),body);s.ell((3,11,0),(20,18,13),body)
            for j in range(9):s.rod([(-5+j*1.4,23,-1),(-3+j*2,40+j*.6,-1),(11+j*2,49-j*.6,-1)],1.5,_hex_rgb('#D2B53D'))
            s.ell((19,8,6),(7,9,5),_hex_rgb('#4E5E60'));s.fin([(16,13,9),(28,9,8),(22,-3,8),(19,7,9)],2,ink);_natural_eye(s,10,18,12,1.6,ink)
            s.rod([(-15,-21,0),(-27,-9,3),(-13,-1,12)],2.5,_hex_rgb('#8D9A8B'))
            for j in range(3):s.rod([(-13+j,-1,13),(-5+j,2,16),(-7+j,6,16)],.7,ink)
    elif k=='cricket':
        body=_hex_rgb('#5F4434');s.ell((0,-6,0),(8,20,6),body);s.ell((0,18,0),(8,7,6),body)
        for sign in (-1,1):
            s.rod([(sign*4,23,0),(sign*18,38,0),(sign*32,31,0),(sign*35,7,0)],.5,ink)
            s.rod([(sign*6,-5,0),(sign*24,11,1),(sign*28,-14,1),(sign*17,-32,2)],2,body)
            s.rod([(sign*6,9,1),(sign*17,8,3),(sign*20,-2,4)],.8,body)
            s.rod([(sign*3,-24,0),(sign*11,-37,0)],.6,cream);_natural_eye(s,sign*5,20,5,1,cream)
        for sign in (-1,1):s.fin([(sign*1,10,5),(sign*7,5,5),(sign*4,-21,5),(0,-15,5)],.7,_hex_rgb('#8D683A'))
    elif k=='tarantula':
        body=_hex_rgb('#754638');s.ell((0,-14,0),(12,16,9),body);s.ell((0,7,0),(10,11,8),_hex_rgb('#3D3440'))
        for sign in (-1,1):
            s.rod([(sign*7,12,1),(sign*18,28,4),(sign*14,42,6)],2.3,body)
            for j in range(3):s.rod([(sign*8,7-j*8,0),(sign*(24+j*3),6-j*9,4),(sign*(30+j),-11-j*8,6)],2.0,body)
            s.rod([(sign*3,12,7),(sign*3,20,10),(sign*1,18,12)],1.3,_hex_rgb('#B66E3E'))
        for j in range(80):
            a=j*2.399;x=math.cos(a)*11;y=-8+math.sin(a)*20;s.rod([(x,y,7),(x+math.cos(a)*2,y+2,10)],.25,cream if j%5==0 else body)
        for sign in (-1,1):s.ell((sign*3,14,8),(1,1,.5),ink)
    elif k in ('glass_lizard','slowworm'):
        body=_hex_rgb('#9C7A42');light=_hex_rgb('#CAB474')
        if k=='glass_lizard':
            s.ell((-17,-12,-3),(18,24,13),body,angle=.35);s.ell((0,10,0),(26,13,12),body)
            s.ell((24,7,4),(15,7,8),light);s.ell((36,8,10),(2,1.5,1),ink);_natural_eye(s,12,17,10,2,ink)
            s.ell((-10,14,11),(2,3,1),ink)
            s.rod([(-27,-8,11),(-6,2,12),(29,3,11)],1.3,_hex_rgb('#5C583A'));s.rod([(-24,-2,11),(0,8,12),(31,8,11)],.7,light)
        else:
            pts=[((24-j*.7)*math.cos(j*.28),-7+(24-j*.7)*math.sin(j*.28)*.55,0) for j in range(32)]
            s.rod(pts,3.8,body);p=pts[-1];s.ell((p[0]+3,p[1]+1,0),(6,4,4),body);_natural_eye(s,p[0]+6,p[1]+2,3.5,1,ink)
            for j in range(3,len(pts)-2,3):q=pts[j];s.ell((q[0],q[1],3.2),(1.2,.7,.4),light)
    elif k in ('halite','chalcopyrite','cuprite'):
        if k=='halite':
            pink=_hex_rgb('#C77E91');light=_hex_rgb('#E0B2A8');dark=_hex_rgb('#9A596D')
            for j,w in enumerate((43,35,27,19,11)):
                zz=12-j*4.3;t=3.6
                for pos,size in (((0,-w/2,zz),(w,t,7)),((0,w/2,zz),(w,t,7)),((-w/2,0,zz),(t,w,7)),((w/2,0,zz),(t,w,7))):s.add(_transformed(box(size,.15,1),pos),pink if j%2 else light)
            s.add(_transformed(box((10,10,2),.1,1),(0,0,-10)),dark);s.parts=_transform(s.parts,angle=.13,axis='y')
        elif k=='chalcopyrite':
            gold=_hex_rgb('#B79A31');green=_hex_rgb('#317669')
            for pts in ([(-22,-22,-10),(23,-16,12),(-10,24,13),(15,19,-14)],[(-2,-20,-3),(27,0,9),(8,28,-8),(7,3,20)]):s.add(_mineral_hull(pts),gold,metal=.18,rough=.5)
            s.rod([(-3,-18,15),(6,1,19),(10,18,14)],1.2,green)
            _crystal(s,(-22,-19,5),6,14,4,_hex_rgb('#D2AD3F'),'tetra',.3)
        else:
            rock=_hex_rgb('#344B46');red=_hex_rgb('#AE2F48')
            for j in range(12):
                a=j*math.tau/12;s.add(_transformed(box((13,15,10),.8,2),(math.cos(a)*22,math.sin(a)*22,-5),angle=a),rock)
            _crystal(s,(0,-13,1),16,31,4,red,'bipyramid',.10)
            for x,y in ((-14,2),(12,-12)):_crystal(s,(x,y,1),6,13,4,_hex_rgb('#D45B59'),'bipyramid')
    elif k in ('turkey_tail','chicken_of_woods','split_gill'):
        if k=='turkey_tail':
            for row,(cx,cy,rr) in enumerate(((-11,-17,23),(12,-3,25),(-10,15,20))):
                for j in range(7):
                    radius=rr-j*2.4;tint=(_hex_rgb('#75503A'),_hex_rgb('#C1AF77'),_hex_rgb('#566E77'),_hex_rgb('#9C7650'))[j%4]
                    pts=[(cx,cy-5,0)]+[(cx+math.cos(a)*radius,cy+math.sin(a)*radius,row*2-j*.15) for a in np.linspace(0,math.pi,35)]
                    s.fin(pts,.5,tint)
        elif k=='chicken_of_woods':
            s.add(_transformed(box((11,61,17),1,3),(-23,0,-6)),wood)
            for j in range(6):
                x=-3+j%2*6;y=-24+j*9;rr=27-j*.8
                s.ell((x,y,0),(rr,4,rr*.60),_hex_rgb('#D57A26'))
                s.rod([(x+math.cos(a)*rr,y+1,math.sin(a)*rr*.60) for a in np.linspace(-1.8,1.8,45)],1.6,_hex_rgb('#E6B735'))
            s.parts=_b03_tilt(s.parts,.35)
        else:
            s.rod([(-27,-20,-3),(-18,-10,-3)],4,wood)
            pts=[(-18,-13,0)]+[(math.cos(a)*29,3+math.sin(a)*26,0) for a in np.linspace(-.2,math.pi+.2,60)];s.fin(pts,2,_hex_rgb('#A79570'))
            for j in range(38):
                a=-.13+j*(math.pi+.26)/37;p=(-18,-13,3);q=(math.cos(a)*28,3+math.sin(a)*25,3)
                m=np.array(p)*.55+np.array(q)*.45;s.rod([p,m,q],.55,_hex_rgb('#D5C89B'))
                if j%2==0:s.rod([m,(q[0]+1.2,q[1],q[2])],.35,_hex_rgb('#655D48'))
            for j in range(30):
                a=j*.1;s.rod([(math.cos(a)*28,3+math.sin(a)*25,0),(math.cos(a)*31,3+math.sin(a)*28,-1)],.22,cream)
    elif k in ('micro_trypanosoma','micro_suctorian','micro_trichomonas'):
        if k=='micro_trypanosoma':
            body=_hex_rgb('#CB783D');pts=[(math.sin(j*.25)*9,j*1.6-30,0) for j in range(39)]
            radii=[.2+4.6*math.sin(j/(len(pts)-1)*math.pi) for j in range(len(pts))];_variable_rod(s,pts,radii,body)
            s.ell((0,0,4),(3,6,1.2),_hex_rgb('#7153A2'))
            edge=[]
            for j,p in enumerate(pts):edge.append((p[0]+math.sin(j*.65)*2+4,p[1],1.5))
            for j in range(len(pts)-1):s.fin([pts[j],edge[j],edge[j+1],pts[j+1]],.4,_hex_rgb('#6662A5'))
            s.rod(edge+[(edge[-1][0]+8,edge[-1][1]+12,0)],.45,_hex_rgb('#3B679D'))
        elif k=='micro_suctorian':
            body=_hex_rgb('#7652AE');s.rod([(0,-32,0),(0,-9,0)],1.5,_hex_rgb('#3B92A5'));s.ell((0,-32,0),(7,2,4),_hex_rgb('#3B92A5'))
            s.add(lathe([(0,-10),(7,-4),(10,9),(7,19),(0,22)],28),body);s.ell((1,6,7),(3,5,1.4),_hex_rgb('#B175A9'))
            for sign in (-1,1):
                for j in range(10):
                    p=(sign*6,15,1);q=(sign*(10+j*2),27+j%4*2,math.sin(j)*5);s.rod([p,q],.5,_hex_rgb('#409EB2'));s.ell(q,(1.3,1.3,1.0),_hex_rgb('#D4A94A'))
        else:
            body=_hex_rgb('#985BAF');s.add(lathe([(0,-23),(3,-20),(8,-6),(11,11),(7,22),(0,25)],30),body);s.ell((-1,14,8),(4,6,1.3),_hex_rgb('#3A9FA7'))
            edge=[(10+math.sin(j*.75)*3,22-j*1.7,2) for j in range(24)]
            for j in range(23):s.fin([(7,22-j*1.7,0),edge[j],edge[j+1],(6,22-(j+1)*1.7,0)],.4,_hex_rgb('#CE9B43'))
            s.rod(edge,.5,_hex_rgb('#2C7B95'))
            for j in range(4):s.rod([(-2+j*1.3,23,0),(-10+j*8,37,1),(-16+j*9,42-j*2,2)],.45,_hex_rgb('#D4B24C'))
            s.rod([(0,-12,2),(1,-35,2)],.7,_hex_rgb('#D4B24C'))
    return s
