"""Second authored botanical/food batch. Topic identities are independent of dates.
All geometry is triangulated, finite and repaired to unit nonzero normals before use.
"""
import math
from types import MappingProxyType
from calendar_catalog import ObjectSpec

# key | Korean name | color | construction | a | b | c | identifying structure
_ROWS='''
hepatica|노루귀|C7A5C8|single|8|6|17|솜털 줄기 위 여덟 타원 꽃잎과 흰 수술
pulmonaria|폐병초|B49FCB|forked|5|4|12|갈라진 꽃대의 다섯 갈래 작은 통꽃
primula|앵초|D3A2BC|umbel|5|5|13|한 줄기 끝 방사형 꽃자루와 오목한 다섯 꽃잎
adonis|복수초|D9C06B|single|16|3|23|가늘게 갈라진 잎 위 많은 광택 꽃잎
eranthis|너도바람꽃|D6CA86|collar|6|6|18|짧은 꽃대와 꽃 바로 아래 바퀴 모양 잎
trillium|연영초|DED9C3|triple|3|10|25|세 장의 넓은 잎 위 세 장의 꽃잎
uvularia|우불라리아|D7C797|pendant|6|3|23|줄기 끝에 아래로 늘어진 꼬인 여섯 화피
erythronium|얼레지|C3A1C3|reflex|6|4|26|뒤로 크게 젖혀진 여섯 화피와 긴 수술
fritillaria|패모|B6A185|checkbell|6|5|18|네모 무늬의 아래를 향한 하나의 큰 종꽃
leucocoryne|레우코코리네|C3BDDA|longstar|6|3|19|아주 긴 관 끝에 펼친 여섯 좁은 별꽃잎
camassia|카마시아|A4B1D4|spike|6|3|15|긴 꽃대에 떨어져 피는 여섯 갈래 별꽃
sparaxis|스파락시스|D5B072|marked|6|7|22|중앙의 어두운 삼각 무늬와 여섯 넓은 꽃잎
ixia|익시아|D4B2BD|spike|6|5|11|가는 꽃대 양쪽에 달린 작은 잔 모양 꽃
tigridia|티그리디아|D2A26E|tiger|3|12|27|큰 바깥 세 꽃잎과 얼룩진 작은 안쪽 세 꽃잎
watsonia|왓소니아|CC9AA6|forkedspike|6|3|13|갈라지는 꽃대의 한쪽에 열린 관꽃
verbena|버베나|C899BC|flatcluster|5|3|7|평평한 산방형 머리의 작은 다섯 갈래 꽃
lantana|란타나|D4AE79|headcluster|4|3|8|거친 마주난 잎과 돔 모양의 네 갈래 통꽃 무리
pentas|펜타스|CC9CAC|flatcluster|5|2|11|긴 통 끝의 뾰족한 다섯 갈래 꽃이 모인 머리
nemesia|네메시아|D1C3AE|bilabiate|4|6|15|큰 아랫입술과 네 갈래의 작은 윗입술
diascia|디아스키아|CF9EAD|twospur|5|5|14|넓은 아랫꽃잎 뒤쪽에 나란한 두 꿀주머니
torenia|토레니아|AAA0CA|wishbone|4|6|17|투톤 입술형 통꽃 안의 활처럼 굽은 수술
bacopa|바코파|DCD9C8|creeping|5|5|12|낮게 퍼지는 육질 줄기의 다섯 둥근 꽃잎
osteospermum|오스테오스페르뭄|C8B9D2|spoonray|14|2|25|중간이 잘록한 숟가락형 방사 꽃잎과 짙은 눈
calceolaria|칼세올라리아|D6BD78|pouch|2|12|22|아래쪽이 크게 부푼 속 빈 주머니형 꽃
cleome|풍접초|CAA8C3|spider|4|5|19|위쪽 네 꽃잎 아래 매우 길게 뻗는 수술
corydalis|현호색|AAA6CC|spurcluster|4|5|13|한쪽으로 긴 꿀주머니가 뻗은 입술형 꽃
corylopsis|히어리|D5C588|hangingchain|5|4|9|짧은 가지 아래 사슬처럼 늘어진 작은 종꽃
stachyurus|통조화|C7C99F|beadchain|4|3|8|수평 가지 아래 긴 줄로 늘어진 구슬 꽃차례
dicentra_cucullaria|디켄트라 쿠쿨라리아|DCDAC5|breeches|2|7|14|바지의 두 다리처럼 갈라져 매달린 흰 꽃
parnassia|물매화|DDD9C5|fringedstar|5|8|22|다섯 흰 꽃잎 사이 갈라진 선형 헛수술
abelia|아벨리아|D4C5C0|pairedtubes|5|4|11|작은 마주난 잎 사이 한 쌍의 깔때기 꽃
weigela|병꽃나무꽃|CDA6B6|branchbells|5|5|14|아치형 가지 마디에서 옆으로 열린 큰 통꽃
deutzia|말발도리꽃|DDD6C7|doublepanicle|5|5|12|두 갈래 가지 끝에 모인 끝이 뾰족한 흰 꽃
philadelphus|고광나무꽃|DDD5B6|fourbowl|4|10|22|넓은 네 꽃잎 안 촘촘히 모인 긴 수술
kerria|황매화|D5BD6B|single|5|10|24|가는 녹색 가지 위 넓고 주름진 다섯 꽃잎
chaenomeles|명자나무꽃|D19C9E|woodflower|5|8|20|목질 가지에 짧은 자루로 붙는 오목한 꽃
spiraea|조팝나무꽃|DDD8C4|corymb|5|2|6|휘어진 가는 가지를 따라 작은 흰 꽃이 빽빽한 산방
exochorda|가침박달꽃|DDD8C6|raceme|5|9|23|곧은 총상 꽃대에 붙는 큰 둥근 흰 꽃
ceanothus|세아노서스|AAB9D4|tinybranch|5|1|4|아주 작은 꽃이 갈라진 원추 꽃차례를 채움
skimmia|스키미아꽃|D2C7BD|budpanicle|4|2|6|두꺼운 잎 위 짧고 빽빽한 작은 십자꽃
ackee|아키|CBA57B|splitfruit|3|22|24|세 갈래로 갈라진 붉은 껍질과 검은 씨
bael|벨 열매|B9AD79|hardcut|8|24|23|단단한 둥근 껍질의 방사형 과육 방
medlar|메들라|AF9976|openeye|5|21|18|납작한 열매 끝의 크게 열린 꽃받침 구멍
loquat|비파 열매|D2B173|clusterfruit|3|11|17|큰 씨를 품은 타원 열매가 짧은 가지에 모임
salak|살라크|A68A6A|snakefruit|18|20|25|물방울형 껍질 전체의 겹친 뱀비늘 무늬
santol|산톨|BFA77B|segmentedcut|5|23|21|두꺼운 껍질 안 다섯 흰 과육 덩어리
langsat|랑삿|C4B387|peelcluster|6|8|11|긴 가지에 붙은 작은 열매와 투명한 갈래 과육
jabuticaba|자보티카바|8C8090|trunkfruit|11|6|7|짧은 나무줄기에 직접 붙은 둥근 열매
sapodilla|사포딜라|B59B77|blackseeds|5|22|24|갈색 과육 중앙의 길고 검은 여러 씨
mamey_sapote|마메이사포테|C39370|giantseed|1|24|31|긴 타원 껍질 안 하나의 크고 윤기 나는 씨
abiu|아비우|D2BD7E|pointfruit|2|22|25|끝에 작은 젖꼭지 모양 돌출과 긴 씨
canistel|카니스텔|D0B567|eggfruit|1|19|29|한쪽 끝이 뾰족한 달걀형과 진한 노른자색 과육
lucuma|루쿠마|B6AC79|lobeseed|2|23|21|둥근 열매를 가른 단면의 두 큰 갈색 씨
feijoa|페이조아|A5B48C|flowerend|4|15|26|긴 녹색 타원 아래 넓게 벌어진 마른 꽃받침
pepino|페피노|CDBF95|stripedoval|7|22|26|타원 껍질의 굽은 세로 띠와 작은 중앙 씨방
tamarillo|타마릴로|BF8D78|twoseedrooms|2|17|28|길쭉한 열매의 두 개 씨방에 든 작은 씨
horned_melon|키와노|CBB86D|horned|12|22|28|긴 타원 몸체에서 떨어져 솟은 굵은 뿔
finger_lime|핑거라임|A7AD7A|citruspearls|40|7|30|가는 원통 껍질 속 낱낱이 분리된 구슬 과육
buddhas_hand|불수감|D3C478|fingers|9|4|27|하나의 밑동에서 갈라져 굽은 긴 손가락 열매
rose_apple|장미사과|C6BA83|hollowbell|4|22|25|아래로 넓어지는 종형 열매와 빈 중심 구멍
bilimbi|빌림비|AAB87D|ridgedcluster|6|8|23|긴 나무줄기에 직접 매달린 각진 오이형 열매
ambarella|암바렐라|B8B67B|fibrousstone|1|22|26|단단한 타원 열매 중앙의 가시 섬유질 씨
sea_buckthorn|산자나무 열매|D2AB66|berrybranch|18|4|6|좁은 잎을 가진 가지를 감싸는 작은 타원 열매
blackcurrant|블랙커런트|8C8292|hangingberries|9|6|7|긴 가는 자루를 따라 늘어진 작은 열매와 별 꽃받침
redcurrant|레드커런트|BA8B83|hangingberries|13|4|5|투명한 작은 열매가 느슨한 긴 총상으로 늘어짐
gooseberry|구스베리|B8B887|ribbedberry|8|20|23|투명한 타원 껍질의 가는 세로 맥과 긴 마른 꽃끝
saskatoon|준베리|9F91A3|crowncluster|5|8|10|짧게 갈라진 가지의 왕관 꽃받침 열매
hawthorn|산사 열매|B58D7C|crowncluster|9|6|8|가는 자루의 작은 둥근 열매와 크게 패인 꽃자리
mulberry_fruit|오디|92819C|longdrupe|45|6|30|긴 원통형으로 모인 조밀한 작은 핵과
cloudberry|클라우드베리|C4AD7A|fewdrupe|9|8|13|적은 수의 크고 투명한 알갱이가 모인 열매
lingonberry|링곤베리|B58E80|leafberry|7|6|7|작고 두꺼운 타원 잎 사이 끝에 모인 열매
cranberry|크랜베리|B68A82|trailingberry|5|8|10|가는 덩굴에 긴 자루로 떨어져 달린 타원 열매
pine_nut|잣|CEC39D|longseed|1|8|29|위아래가 뾰족하고 한쪽 면이 납작한 긴 씨
candlenut|쿠쿠이 열매|B9A47E|roughnut|13|22|22|거친 단단한 구형 껍질과 갈라진 단면
pili_nut|필리너트|BAA17B|triangularnut|3|12|29|세 능선이 뚜렷한 긴 삼각 뿔 견과
kola_nut|콜라너트|B89A83|lobednut|5|13|22|별처럼 벌어진 두꺼운 껍질 속 큰 둥근 씨
areca_nut|빈랑 열매|BEA57F|marblednut|13|20|24|세로 섬유 껍질 속 빽빽한 대리석 무늬 씨
nutmeg|육두구|B7A17D|lacenut|14|19|24|타원 씨를 두르는 갈라진 붉은 그물 가종피
tonka_bean|통카빈|9E8B70|wrinkledbean|11|10|29|납작하게 굽은 긴 씨의 깊은 세로 주름
coco_de_mer|코코드메르|AF9A7D|doublenut|2|17|28|두 개의 큰 둔덕이 붙고 중앙 골이 깊은 야자 씨
lotus_seed|연자육|D1C6A0|embryoseed|1|18|23|한쪽에 작은 구멍이 난 타원 씨와 내부 초록 배아
ginkgo_seed|은행 열매 씨|D3C69D|ridgednut|3|15|25|얇은 단단한 껍질과 세로로 뻗은 능선
water_caltrop|마름 열매|A89A7E|hornnut|2|24|12|가운데 몸체 양옆으로 휘어 뻗은 두 뿔
foxnut|가시연 씨|D0C5A4|poppedseed|7|20|20|터져 나와 불규칙한 흰 면이 있는 둥근 씨
sunflower_seed|해바라기 씨|B1A68A|stripeseed|7|12|29|끝이 뾰족한 납작 씨의 긴 줄무늬
pumpkin_seed|호박씨|B9BE8C|flatseed|1|18|29|납작한 타원 씨의 솟은 가장자리 테두리
sesame_capsule|참깨 꼬투리|B8AF87|splitcapsule|4|10|28|네 칸으로 세로 갈라진 긴 씨주머니
flax_capsule|아마 씨방|B6AA85|fivecapsule|5|19|20|끝이 뾰족한 다섯 방의 둥근 마른 삭과
castor_capsule|피마자 씨방|AEA286|spinycapsule|3|17|22|세 방이 붙은 가시투성이 열매
coffee_bean|커피콩|AF9277|creasebean|1|17|25|평평한 안쪽 면 중앙의 굽은 깊은 홈
cacao_bean|카카오빈|B09A7B|almondbean|9|16|25|통통한 납작 타원 씨의 불규칙한 미세 주름
gu arana_seed|과라나 열매|C2AD9B|eye_capsule|3|14|20|세 갈래 껍질 속 흰 과육과 검은 둥근 씨
cardamom_pod|카다멈|B5BA8C|triangularpod|3|13|28|세 갈래의 얇은 타원 껍질과 작은 검은 씨
star_anise|팔각|B09A7A|star_capsules|8|6|23|여덟 배 모양 씨방이 방사형으로 붙은 별
sacha_inchi|사차인치|B0A582|star_nut|5|13|24|다섯 뾰족한 방이 부푼 별 모양 견과 껍질
moringa_seed|모링가 씨|C8BDA1|wingseed|3|12|24|둥근 씨 둘레에 붙은 세 장의 얇은 날개
quinoa_panicle|퀴노아 이삭|B9B294|grain_panicle|70|2|4|갈라진 짧은 꽃대마다 모인 작은 원형 씨
buckwheat_seed|메밀|B7A78B|tetra_seed|3|17|24|세 면과 뾰족한 꼭짓점이 드러난 삼각 씨
pomegranate_aril|석류알|C09A90|jewel_aril|1|17|24|윗부분이 넓고 아랫끝이 좁은 반투명 과육 씨
rice_grain|쌀알|D6CEB5|slendergrain|1|9|29|한쪽이 살짝 굽고 긴 세로 배면이 있는 낟알
barley_grain|보리알|C8BE9D|creasegrain|2|13|27|가운데 깊은 홈과 양끝의 가는 까락 흔적
maize_kernel|옥수수 낟알|CCBD81|flatkernel|1|20|22|윗면은 넓고 뿌리 쪽이 좁아지는 납작 낟알
aloe_vera|알로에|A5B08A|tooth_rosette|12|5|34|두꺼운 육질 잎 양옆의 작은 톱니
agave|용설란|A6B2A1|rigid_rosette|15|4|42|곧고 단단한 검 모양 잎과 끝의 긴 가시
echeveria|에케베리아|B1B7A4|spoon_rosette|24|6|24|두꺼운 숟가락형 잎이 겹친 낮은 로제트
haworthia|하월시아|A7B19D|zebra_rosette|13|4|28|삼각 육질 잎 뒷면의 가로 흰 융기
lithops|리톱스|B0AA97|cleftpair|2|17|20|평평한 윗면이 갈라진 두 개의 돌 같은 잎
saguaro|사와로선인장|A3AF8A|branchedcactus|6|8|38|세로 능선의 높은 줄기와 위로 꺾인 팔
barrel_cactus|금호선인장|B6B78D|barrelcactus|21|22|25|둥근 통형 몸체의 깊은 능선과 방사 가시
prickly_pear|백년초|A8B28C|padcactus|5|13|21|타원 납작 줄기가 마디로 연결된 선인장
fishbone_cactus|생선뼈선인장|A5B18F|zigzagcactus|11|14|43|긴 납작 줄기 양옆의 깊은 물결 절개
rhipsalis|립살리스|ADB592|hangingcactus|13|1|33|연필처럼 가는 원통 줄기가 갈라져 늘어짐
baseball_plant|오베사|A9B099|ribball|8|22|23|잎 없이 둥근 몸체를 나누는 여덟 능선
pony_tail_palm|덕구리란|B6B493|bottletrunk|19|2|39|부푼 밑동 위 긴 목과 아래로 휜 가는 잎
air_plant|틸란드시아|BEC3AC|air_rosette|17|1|30|흙 없이 방사형으로 굽어 뻗은 좁은 잎
spanish_moss|수염틸란드시아|B7BBA8|moss_hanging|24|1|37|얇고 꼬인 가지가 여러 가닥 길게 늘어짐
resurrection_plant|부활초|A6AE8B|fernball|15|3|21|안으로 말리는 작은 잎가지가 모인 둥근 덩어리
clubmoss|석송|A7B28B|club_stem|7|2|29|촘촘한 작은 잎의 갈라진 줄기 끝에 긴 포자낭수
quillwort|물부추|B2BA95|quills|25|1|34|짧은 밑동에서 가늘고 곧은 잎이 빽빽한 부채
welwitschia|웰위치아|B0B59B|two_ribbons|2|12|47|낮은 목질 밑동에서 길게 찢어져 뻗은 두 잎
baobab_pod|바오바브 열매|B5A589|velvetpod|1|14|31|긴 자루 끝에 매달린 두꺼운 벨벳 타원 열매
kapok_pod|케이폭 꼬투리|B9AA92|silkpod|5|13|31|긴 목질 껍질이 갈라져 드러난 솜 섬유
sweetgum_ball|풍나무 열매|B2A287|spikedball|35|2|10|열린 씨방 구멍과 단단한 뾰족 돌기가 모인 공
eucalyptus_capsule|유칼립투스 씨방|B8AF99|gumnut|4|20|22|두꺼운 항아리형 목질 씨방의 네 갈래 열린 입
acacia_pod|아카시아 꼬투리|B6A587|coiledpod|6|3|28|길고 얇은 꼬투리가 여러 번 말린 나선
wisteria_pod|등나무 꼬투리|B9AF93|velvetlegume|5|11|32|씨마다 부풀고 끝이 뾰족한 벨벳 꼬투리
hakea_pod|하케아 열매|AAA18B|beakedpod|2|16|27|두꺼운 두 반쪽 끝이 부리처럼 굽은 목질 열매
banksia_cone|뱅크시아 씨방|AC9B84|openfollicles|24|4|8|굵은 축 전체에 입처럼 벌어진 두꺼운 씨방
sycamore_seed|플라타너스 수과|B9AD96|hairseed|1|10|24|가느다란 씨 밑동에 길게 난 털 다발
ash_samara|물푸레나무 시과|BFB99F|singlewing|1|8|37|납작한 길쭉한 한 장의 날개와 아래 긴 씨
elm_samara|느릅나무 시과|C6C5A4|roundwing|1|24|25|가운데 씨를 감싸는 얇은 원형 날개
bladder_senna|방광덩굴 열매|C4BBA3|inflatedpod|2|21|31|얇은 막이 부푼 긴 타원 꼬투리
ciabatta|치아바타|C6B58D|porous_loaf|15|22|31|납작한 긴 빵 안 불규칙하게 큰 기공
pumpernickel|품퍼니켈|9E8B72|dense_loaf|30|23|30|짙고 촘촘한 사각 빵의 곡물 단면
injera|인제라|C3B79A|porous_sheet|85|27|3|미세한 기공이 빽빽한 큰 얇은 발효 반죽
lavash|라바시|CCBE9D|folded_sheet|3|23|35|아주 얇은 사각 빵이 느슨하게 접힌 층
grissini|그리시니|C6B78E|bread_sticks|7|2|34|가늘고 길며 조금씩 굽은 단단한 빵 막대
knackebrod|크네케브뢰드|B8AA89|crisp_wheel|35|27|3|중앙 구멍과 일정한 작은 압흔의 얇은 호밀 빵
simit|시미트|C1AA7B|sesame_ring|95|21|5|두 줄을 꼬아 만든 고리 빵 표면의 많은 참깨
pide|피데|C7B38B|boat_bread|7|16|31|길쭉한 배 모양으로 접은 빵 가장자리
english_muffin|잉글리시머핀|CEBE9B|split_muffin|17|24|10|옆면이 갈라진 낮은 원통 빵과 거친 기공
crumpet|크럼펫|CEC39F|hole_bread|38|25|8|윗면에 많은 깊은 세로 구멍이 난 두꺼운 빵
arepa|아레파|D1C397|corn_disk|24|26|7|굵은 옥수수 결이 보이는 두꺼운 납작 빵
cornbread|콘브레드|CFBD87|grain_wedge|40|24|13|삼각으로 잘린 거친 옥수수 빵
mantou|만터우|D8D1B5|steamed_roll|4|21|28|매끈한 사각 원통형 찐빵의 감긴 단면
fa_gao|파가오|D1C9AE|split_cup|4|23|25|높은 찐 쌀빵 꼭대기가 네 갈래로 크게 터짐
appam|아팜|D4CBAF|lace_bowl|40|28|8|가운데가 두껍고 가장자리가 얇은 그릇형 빵
idli|이들리|D8D3BC|rice_saucer|40|24|6|볼록한 타원 원반형 찐 쌀빵의 기공
parotta|파로타|C8B990|flaky_spiral|16|27|5|가느다란 반죽 층이 여러 겹 감긴 납작 빵
michetta|미케타|CAB992|segmented_roll|5|24|16|중앙 꼭지 둘레가 다섯 갈래로 갈라진 빈 빵
bread_bowl|브레드볼|BFAA85|hollow_loaf|1|28|22|윗면을 도려낸 둥근 빵의 깊은 속 공간
sfogliatella|스폴리아텔라|C3B08A|shell_layers|18|23|28|얇은 겹이 촘촘히 겹친 조개껍질형 페이스트리
palmiers|팔미에|C2AC82|double_scroll|9|23|24|서로 반대로 말린 두 나선의 얇은 페이스트리
kouign_amann|퀸아망|BDA47A|four_fold|4|25|16|네 모서리를 접어 올린 캐러멜 페이스트리
canele|카눌레|A08A69|fluted_cup|12|19|26|깊은 세로 골과 움푹한 윗면의 높은 작은 과자
pastel_de_nata|파스텔 드 나타|C5B387|custard_tart|18|24|12|여러 얇은 껍질 안 탄 점이 있는 커스터드
linzer_cookie|린처쿠키|C8BA9A|cut_cookie|6|25|5|중앙 꽃 구멍으로 잼이 보이는 두 장의 비스킷
stroopwafel|스트로프와플|BCA980|wafer_sandwich|8|27|4|촘촘한 다이아몬드 격자의 얇은 두 장 과자
florentine|플로랑탱|BEAA86|nut_lace|42|25|3|얇은 캐러멜 막에 엉긴 아몬드 조각
biscotti|비스코티|C4B28E|oblique_slice|17|11|30|비스듬한 긴 단면에 견과가 박힌 두 번 구운 과자
tuille|튀일|CCBC9A|curved_wafer|9|24|20|기와처럼 둥글게 굽은 아주 얇은 과자
ladyfinger|레이디핑거|CFC19E|finger_biscuit|22|9|31|길고 둥근 손가락형 비스킷과 설탕 표면
amaretti|아마레티|C1AD89|cracked_cookie|13|23|16|불규칙한 깊은 균열이 난 둥근 아몬드 과자
polvoron|폴보론|D0C5A9|pressed_powder|8|23|12|분가루처럼 부서지는 타원 압축 과자
shortbread|쇼트브레드|D0C29F|forked_finger|14|11|29|넓고 낮은 직사각 과자와 규칙적인 포크 구멍
galette_bretonne|브르타뉴 갈레트|C4B18B|crosshatch_disk|9|25|5|낮은 둥근 버터 과자 위 교차 칼집
fortune_cookie|포춘쿠키|C9B68D|folded_cookie|2|25|22|반으로 접은 뒤 양끝을 구부린 속 빈 과자
cigarette_cookie|시가렛쿠키|CDBE9A|wafer_tube|4|7|33|얇은 반죽을 여러 겹 감은 속 빈 긴 관
jammie_wheel|잼 타르트|C9B992|jam_tart|12|24|10|물결 모양 가장자리 안 납작한 잼 표면
rock_cake|록케이크|BCAE8C|rocky_scone|18|24|17|울퉁불퉁한 작은 봉우리와 건과일이 박힌 과자
sachertorte|자허토르테|9F8770|glazed_wedge|3|25|18|삼각 초콜릿 케이크의 얇은 잼층과 매끈한 코팅
dobos_torte|도보슈토르테|B49B78|caramel_fan|7|26|19|여러 크림층 위 부채꼴 캐러멜 판
black_forest|블랙포레스트 케이크|B3A497|cherry_cake|3|25|22|짙은 시트와 크림 층 위 체리와 초콜릿 조각
tiramisu|티라미수|B7A48A|powder_layers|4|25|19|사각 커피 시트 사이 두꺼운 크림과 코코아 가루
charlotte_cake|샤를로트 케이크|C7B99F|biscuit_fence|17|25|23|긴 비스킷을 세워 두른 원통 크림 케이크
fraiser|프레지에|C9B1A5|berry_section|7|26|20|투명한 옆면 둘레의 반으로 자른 딸기와 크림
saint_honore|생토노레|C4AF8F|puff_ring|10|27|19|원형 과자 둘레의 작은 슈와 중앙 크림 능선
paris_brest|파리브레스트|BFAC8B|cream_wheel|12|24|8|가운데 구멍 난 슈를 가른 두꺼운 크림층
mont_blanc|몽블랑|B9A68F|cream_threads|15|24|25|낮은 받침 위 가는 밤크림이 겹친 높은 돔
baked_alaska|베이크드 알래스카|D1C8B2|meringue_dome|16|25|27|굽은 흰 머랭 봉우리로 둘러싼 높은 아이스크림 돔
trifle|트라이플|C6B8A7|glass_layers|6|25|26|깊은 유리잔 속 과일과 크림의 수평 층
clafoutis|클라푸티|CAB99B|fruit_custard|22|27|8|낮은 커스터드 표면에 반쯤 잠긴 둥근 열매
far_breton|파르 브르통|BFB194|prune_square|7|25|12|두꺼운 커스터드 단면에 드러난 검은 자두
rice_pudding|라이스푸딩|D2CBB2|rice_pudding|70|25|15|작은 그릇에 담긴 낟알 질감의 되직한 크림
semolina_halva|세몰리나 할바|C0AD88|grain_mould|17|25|21|고운 알갱이 결의 주름진 원뿔대 과자
kulfi|쿨피|C9C39F|ice_cone|7|16|34|긴 원뿔형 냉과와 박힌 견과 조각
granita|그라니타|C3BEAD|ice_shards|65|25|23|낮은 잔 속 불규칙하게 쌓인 얼음 결정
cassata|카사타|BFB9A3|iced_round|9|26|20|밝은 원통 크림 케이크 위 방사형 설탕절임 과일
malabi|말라비|D6CFC0|milk_cup|1|24|19|우유 푸딩 윗면의 얇은 시럽층과 잘게 부순 견과
'''
# Whitespace in keys is prohibited; this also catches accidental authoring typos.
_DATA=[line.split('|') for line in _ROWS.strip().splitlines()]
_DATA=[([v[0].replace(' ','')]+v[1:]) for v in _DATA]
SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_b02_'+k,'#'+c,int(a),1,float(b),float(cc),f) for k,n,c,kind,a,b,cc,f in _DATA})
_TYPES={k:kind for k,n,c,kind,*rest in _DATA}
EVENT_KINDS=MappingProxyType({})
SUBJECT_THEMES=MappingProxyType({})
_MORE='''
conchiglie|콘킬리에|D0C5A1|pasta_shell|13|24|27|굵은 홈이 난 속 빈 조개 모양 파스타
orecchiette|오레키에테|D0C4A0|pasta_ear|1|25|12|가운데가 오목하고 가장자리가 두꺼운 작은 귀 모양
rigatoni|리가토니|CFC39E|pasta_rib_tube|18|13|29|평평하게 자른 양끝과 깊은 세로 홈의 굵은 관
tortellini|토르텔리니|D0C4A0|pasta_knot|1|24|19|가운데를 부풀려 접은 반죽의 양끝을 잇는 고리
tagliatelle|탈리아텔레|D1C5A3|pasta_ribbon_nest|8|4|27|폭이 있는 긴 납작 반죽이 포개진 둥지
pappardelle|파파르델레|D1C49E|pasta_broad_fold|4|12|32|아주 넓은 긴 반죽 띠가 느슨하게 접힌 형태
cannelloni|카넬로니|CEC29C|pasta_filled_tube|7|14|32|긴 두꺼운 관 양끝에 보이는 다진 소
rotelle|로텔레|D1C6A5|pasta_wheel|9|25|7|바깥 톱니 고리와 중심을 잇는 바퀴살
radiatori|라디아토리|CFC39E|pasta_fins|10|21|25|두꺼운 중심축 양옆으로 촘촘한 평행 냉각핀
cavatappi|카바타피|D0C5A0|pasta_corkscrew|3|10|30|속 빈 관이 크게 세 번 휘감긴 나선
gemelli|제멜리|CFC4A1|pasta_twins|2|5|31|두 가닥이 평행하게 비틀려 붙은 짧은 반죽
strozzapreti|스트로차프레티|CFC39D|pasta_twisted_sheet|3|8|29|납작한 반죽의 양끝을 반대로 비튼 형태
garganelli|가르가넬리|D0C4A1|pasta_diagonal_roll|14|15|28|마름모 반죽을 대각으로 말아 겹침이 보이는 관
campanelle|캄파넬레|CEC29D|pasta_flared_bell|7|24|29|한쪽이 좁고 넓은 입이 물결치는 나팔 모양
mafaldine|마팔디네|D0C39E|pasta_frilled_ribbon|15|10|34|넓은 띠 양쪽 가장자리를 따라 물결 프릴
stelline|스텔리네|CFC3A1|pasta_star_hole|5|24|6|가운데 작은 구멍이 있는 다섯 갈래 별
anellini|아넬리니|D1C5A3|pasta_ring|1|22|7|균일한 굵기의 작고 매끈한 원형 고리
risoni|리소니|D0C49D|pasta_rice|1|10|28|가운데가 통통하고 양끝이 뾰족한 쌀알형 반죽
fregola|프레골라|C6B68D|pasta_toasted_beads|37|4|6|표면이 거친 구운 작은 둥근 반죽 알갱이
gnocchi|뇨키|CFC5A4|pasta_grooved_pillow|7|17|25|한쪽이 파이고 포크의 짧은 평행 홈이 있는 덩어리
cavatelli|카바텔리|D1C7A8|pasta_open_curl|1|21|28|가운데 길게 열린 홈이 있는 짧게 말린 반죽
trofie|트로피에|CFC5A2|pasta_taper_twist|4|5|31|양끝이 가늘고 가운데가 단단히 꼬인 반죽
busiate|부시아테|D0C4A1|pasta_spiral_tube|5|6|32|가는 막대에 느슨하게 감은 긴 속 빈 나선
casarecce|카사레체|CFC39F|pasta_s_groove|2|10|29|두 가장자리가 반대로 감겨 S자 홈이 난 반죽
pici|피치|CFC4A0|pasta_handcoil|9|2|30|손으로 밀어 굵기가 불규칙한 긴 반죽을 감은 고리
risotto|리소토|C8C1A2|rice_mound|90|27|13|한 알씩 보이는 짧은 쌀알이 모인 되직한 요리
arancini|아란치니|BEAB85|rice_cone|55|23|31|빵가루를 입힌 원뿔형 주먹밥의 드러난 소
omurice|오므라이스|D0BE83|egg_blanket|1|29|18|밥을 감싼 길쭉한 달걀 막과 중앙의 소스
jumeok_bap_cylinder|충무김밥|9BA48B|seaweed_cigar|6|7|29|속 재료 없이 밥을 가늘고 길게 감싼 김말이
congee|죽|D2CBAD|rice_bowl|95|27|17|낟알이 풀어진 되직한 표면과 얇은 고명
polenta|폴렌타|CEBD83|grain_cake|9|28|14|굵은 옥수수 결이 드러나는 낮은 원형 곡물 케이크
tabouleh|타불레|A8B38A|herb_grains|100|27|15|작은 곡물과 잘게 잘린 잎이 엉긴 낮은 언덕
biryani|비리야니|C9B995|longrice_heap|95|27|20|긴 쌀알이 층져 쌓인 봉긋한 향신료 밥
nasi_tumpeng|툼펭|C9B776|rice_mountain|100|25|34|밥알 결이 촘촘한 높고 뾰족한 원뿔 밥
soba|소바|B8AE94|noodle_mat|27|1|30|낮은 채반 위 나란히 놓인 가는 곧은 면
naengmyeon|냉면|B5AC97|noodle_bowl_egg|23|1|27|큰 그릇 안 가는 면 둥지와 반으로 자른 달걀
kalguksu|칼국수|D0C9AE|noodle_wide_bowl|20|2|29|그릇 안 폭이 불규칙한 납작 면과 채소 줄기
jajangmyeon|짜장면|A5967F|black_noodle_mound|22|1|27|밝은 면 둥지 위 두꺼운 검은 소스와 오이채
laksa|락사|C2AD8B|noodle_spiced_bowl|22|1|27|넓은 면과 주황 국물 위 구멍 난 두부 조각
bun_cha|분짜|BFB79F|noodle_coils_herbs|16|1|25|잘게 감은 흰 쌀면 둥지 옆 긴 허브 줄기
pierogi|피에로기|CCC1A1|dumpling_fold|9|27|16|낮고 넓은 반달 반죽의 도드라진 접합 가장자리
khinkali|힌칼리|D1C7AA|dumpling_topknot|16|25|31|깊은 주름이 꼭대기 큰 매듭으로 모이는 주머니
manti|만티|CEC3A2|dumpling_fourcorners|4|25|22|사각 반죽의 네 모서리를 중앙에서 잇는 찐만두
pelmeni|펠메니|D0C5A5|dumpling_earring|1|24|17|작게 접은 반달의 양끝이 붙어 있는 귀 모양
chebureki|체부레키|C4AF87|fried_flat_half|17|31|18|얇고 넓은 반달 튀김의 부푼 작은 기포
kibbeh|키베|AE9A76|pointed_croquette|17|16|29|양끝이 뾰족한 두꺼운 곡물 껍질과 고기 소
borek|뵈레크|C1AE89|rolled_spiral_pie|6|27|9|얇은 반죽 관이 큰 평면 나선으로 감긴 파이
spanakopita|스파나코피타|BEAD8A|leafy_triangle|7|27|15|여러 얇은 삼각 반죽 층 안 녹색 잎 소
quiche|키슈|C4B58F|custard_pie_wedge|12|29|18|높은 물결 껍질과 두꺼운 달걀 속의 삼각 단면
calzone|칼초네|C5AF85|folded_pizza|13|30|18|두껍게 부푼 반달 피자와 꼬인 빵 가장자리
'''
_MORE_DATA=[line.split('|') for line in _MORE.strip().splitlines()]
_DATA+=_MORE_DATA
SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_b02_'+k,'#'+c,int(a),1,float(b),float(cc),f) for k,n,c,kind,a,b,cc,f in _DATA})
_TYPES={k:kind for k,n,c,kind,*rest in _DATA}

class _Builder:
    def __init__(self,color):
        import numpy as np
        self.np=np;self.parts=[];self.color=color
        self.green=(.15,.28,.065);self.brown=(.30,.17,.075);self.white=(.82,.80,.70);self.dark=(.055,.035,.025);self.gold=(.68,.48,.16);self.red=(.55,.10,.055)
    def add(self,mesh,pos=(0,0,0),color=None,scale=(1,1,1),angle=0):
        from calendar_renderer import _transformed
        self.parts.append((_transformed(mesh,pos,scale,angle),self.color if color is None else color,0.,.78))
    def ball(self,pos,scale,color=None):
        from calendar_renderer import sphere_mesh
        self.add(sphere_mesh(1,14,9),pos,color,scale)
    def box(self,pos,size,color=None,angle=0):
        from calendar_renderer import box
        self.add(box(size,min(size)*.1,4),pos,color,angle=angle)
    def tube(self,points,r=.7,color=None,closed=False):
        from fruit_surface import surface_tube
        self.add(surface_tube(points,r,closed,8),color=color)
    def profile(self,points,pos=(0,0,0),color=None,scale=(1,1,1)):
        from calendar_renderer import lathe
        self.add(lathe(points,32),pos,color,scale)
    def ring(self,pos,r,thick=1,color=None,axis='y'):
        pts=[(pos[0]+r*math.cos(a),pos[1],pos[2]+r*math.sin(a)) if axis=='y' else (pos[0]+r*math.cos(a),pos[1]+r*math.sin(a),pos[2]) for a in self.np.linspace(0,math.tau,49)]
        self.tube(pts,thick,color,True)
    def mesh(self,positions,indices,color=None):
        np=self.np;v=np.zeros((len(positions),6),dtype='f4');v[:,:3]=positions;ix=np.array(indices,dtype='u4');tr=ix.reshape(-1,3);norm=np.zeros((len(v),3));fn=np.cross(v[tr[:,1],:3]-v[tr[:,0],:3],v[tr[:,2],:3]-v[tr[:,0],:3])
        for c in range(3):np.add.at(norm,tr[:,c],fn)
        ll=np.linalg.norm(norm,axis=1);norm[ll<1e-10]=(0,0,1);norm/=np.linalg.norm(norm,axis=1)[:,None];v[:,3:]=norm;self.add((v,ix),color=color)
    def blade(self,pos,a,w,l,color=None,curl=3,notches=0):
        pts=[];ix=[]
        for j in range(17):
            t=j/16;spread=max(.008,math.sin(math.pi*t))**.68
            for q in range(13):
                b=q*math.tau/12;x=w*spread*math.cos(b)*(1+notches*.12*math.sin(t*40));y=l*t;z=.6*spread*math.sin(b)+curl*t*t
                pts.append((pos[0]+x*math.cos(a)-y*math.sin(a),pos[1]+x*math.sin(a)+y*math.cos(a),pos[2]+z))
        for j in range(16):
            for q in range(12):o=j*13+q;n=o+13;ix.extend((o,n,o+1,o+1,n,n+1))
        self.mesh(pts,ix,color)
    def flower(self,pos,n,w,l,color=None,curl=3,offset=0,eye=True):
        for j in range(n):self.blade(pos,j*math.tau/n+offset,w,l,color,curl)
        if eye:self.ball((pos[0],pos[1],pos[2]+3),(2,2,1.5),self.gold)
    def stem(self,top=(0,8,0),leaves=2):
        self.tube([(0,-34,0),(-1,-15,0),top],.9,self.green)
        for j in range(leaves):self.blade((0,-25+j*10,0),(-1)**j*.8,4,18,self.green,1)
    def trumpet(self,pos,r,l,color=None):
        self.profile([(0,0),(r*.22,0),(r*.28,l*.55),(r,l),(r*.86,l),(r*.15,l*.55),(0,0)],pos,color)
    def scatter(self,pos,rx,rz,n,color=None,scale=(1,.6,1.6)):
        for j in range(n):a=j*2.39996323;r=math.sqrt((j+.5)/n);self.ball((pos[0]+rx*r*math.cos(a),pos[1]+(j%3)*.15,pos[2]+rz*r*math.sin(a)),scale,color)
    def wedge(self,polygon,height,color=None,y=0):
        n=len(polygon);pts=[(x,yy+y,z) for yy in (-height/2,height/2) for x,z in polygon];ix=[]
        for j in range(1,n-1):ix.extend((0,j+1,j,n,n+j,n+j+1))
        for j in range(n):a=j;b=(j+1)%n;ix.extend((a,b,n+a,b,n+b,n+a))
        self.mesh(pts,ix,color)
    def plate(self):self.profile([(0,-22),(26,-22),(31,-18),(30,-16),(24,-18),(0,-18)],color=(.58,.62,.57))
    def bowl(self):self.profile([(0,-26),(10,-26),(25,-10),(29,2),(27,3),(22,-10),(8,-22),(0,-22)],color=(.59,.63,.58))
    def finish(self,tilt=0):
        np=self.np
        if tilt:
            from calendar_renderer import rotation
            mat=rotation((1,0,0),tilt)
        out=[]
        for (v,ix),c,m,r in self.parts:
            v=v.copy();n=v[:,3:].astype('f8');nn=np.linalg.norm(n,axis=1);n[nn<1e-9]=(0,0,1);n/=np.linalg.norm(n,axis=1)[:,None];v[:,3:]=n
            if tilt:v[:,:3]=v[:,:3]@mat.T;v[:,3:]=v[:,3:]@mat.T
            out.append(((v.astype('f4'),ix.astype('u4')),c,m,r))
        return out

def _flowers(b,s,t):
    n=s.count;w=s.width;l=s.length;np=b.np;g=b.green;d=b.dark;c=b.color
    b.stem()
    if t in {'single','collar','triple','marked','tiger','spoonray','fringedstar','fourbowl','woodflower'}:
        if t=='triple':
            for q in range(3):b.blade((0,-5,-3),q*math.tau/3,12,30,g,1)
        if t=='collar':
            for q in range(7):b.blade((0,5,-3),q*math.tau/7,2,20,g)
        if t=='spoonray':
            for q in range(n):
                a=q*math.tau/n;b.blade((0,8,0),a,1,18,c);b.ball((-21*math.sin(a),8+21*math.cos(a),3),(2.8,2.8,1),c)
            b.ball((0,8,3),(7,7,2),d)
        else:b.flower((0,8,0),n,w,l,c,curl=4)
        if t in ('marked','tiger'):
            b.flower((0,8,4),3 if t=='tiger' else 6,4,12,d,curl=0)
            for q in range(25):a=q*2.4;r=10*math.sqrt(q/25);b.ball((r*math.cos(a),8+r*math.sin(a),6),(.7,.7,.4),b.gold)
        if t in ('fringedstar','single','fourbowl','woodflower'):
            count=15 if t!='fringedstar' else 25
            for q in range(count):a=q*math.tau/count;end=(8*math.cos(a),8+8*math.sin(a),9);b.tube([(0,8,3),end],.2,b.white);b.ball(end,(.65,.65,.65),b.gold)
        if t=='woodflower':b.tube([(-14,-30,-3),(0,-5,-3),(17,26,-3)],1.6,b.brown)
    elif t in ('pendant','reflex','checkbell','pouch','breeches'):
        b.tube([(0,8,0),(4,28,0),(19,25,0),(21,19,0)],.9,g)
        p=(21,17,0)
        if t=='pouch':
            b.ball((6,0,0),(15,18,12));b.ball((6,14,7),(6,3,2),d);b.blade((6,16,-1),0,5,10,c)
        elif t=='breeches':
            for j in range(5):
                x=-12+j*7;y=12+j%2*5
                for ss in (-1,1):b.profile([(0,0),(4,0),(4,8),(1,15),(0,16)],(x+ss*3,y,0),b.white)
                b.ball((x,y-2,1),(3,3,2),b.gold)
        elif t=='checkbell':
            b.profile([(0,-17),(10,-17),(13,-10),(10,5),(4,10),(0,10)],p)
            for j in range(8):
                a=j*math.tau/8
                for row in range(5):b.ball((21+12*math.cos(a),4+row*4,12*math.sin(a)),(1.5,1.8,.7),b.brown)
        else:
            for q in range(6):b.blade(p,(q-2.5)*.3+math.pi,3,l,c,curl=-13 if t=='reflex' else 7)
            for q in range(6):b.tube([p,(19+(q-2.5)*1.3,-4,10)],.3,b.gold)
    elif t in ('forked','umbel','flatcluster','headcluster','creeping','corymb','raceme','tinybranch','budpanicle','doublepanicle','longstar','spike','forkedspike'):
        count={'forked':7,'umbel':7,'flatcluster':19,'headcluster':15,'creeping':5,'corymb':23,'raceme':5,'tinybranch':35,'budpanicle':23,'doublepanicle':9,'longstar':3,'spike':7,'forkedspike':8}[t]
        for j in range(count):
            if t in ('spike','raceme','forkedspike'):p=(((-1)**j)*(7+j%3*2),-7+j*6,3*math.sin(j))
            elif t=='creeping':p=(-25+j*12,-14+4*math.sin(j),2)
            else:
                a=j*2.4;r=(19 if t!='longstar' else 12)*math.sqrt(j/max(1,count-1));p=(r*math.cos(a),12+(r*math.sin(a) if t not in ('flatcluster','headcluster') else (0 if t=='flatcluster' else 10*(1-r/23))),r*math.sin(a)*.3)
            b.tube([(0,-4,0),p],.4,g)
            if t in ('headcluster','longstar','forkedspike','forked'):b.trumpet(p,2,l*.7)
            b.flower((p[0],p[1],p[2]+3),n,w,l,c,curl=1)
    elif t in ('bilabiate','twospur','wishbone','spider','spurcluster','pairedtubes','branchbells'):
        count=2 if t=='pairedtubes' else 5 if t not in ('spider','bilabiate') else 1
        for j in range(count):
            p=((j-(count-1)/2)*8,10+j%2*9,j%2*3);b.tube([(0,-3,0),p],.5,g)
            if t=='spider':
                for q in range(4):b.blade(p,(q-1.5)*.45,5,19,c)
                for q in range(7):b.tube([p,(p[0]+(q-3)*7,p[1]-20,6+q)],.3,c)
            else:
                b.trumpet((p[0],p[1]-6,p[2]),w,l,c);b.blade(p,math.pi,8,15,c,2)
                for q in range(4):b.blade(p,(q-1.5)*.4,3,9,c,3)
                if t in ('twospur','spurcluster'):
                    for ss in ((-1,1) if t=='twospur' else (1,)):b.tube([p,(p[0]+ss*7,p[1]-5,-8),(p[0]+ss*4,p[1]-8,-15)],1.2,c)
                if t=='wishbone':b.tube([(p[0]-4,p[1]-2,p[2]+5),(p[0],p[1]+4,p[2]+7),(p[0]+4,p[1]-2,p[2]+5)],.5,b.white)
    elif t in ('hangingchain','beadchain'):
        b.tube([(-24,23,0),(0,24,0),(27,19,0)],1.2,b.brown)
        for j in range(5):
            x=(j-2)*10;b.tube([(x,23,0),(x,-13+j%2*5,0)],.5,g)
            for q in range(6 if t=='beadchain' else 4):
                y=15-q*6;b.ball((x,y,0),(3,3,2.5),c)
                if t=='hangingchain':b.flower((x,y,2),5,1.5,4,c,1)
    else:raise KeyError(t)
    return b.finish()

def _fruits(b,s,t):
    n=s.count;w=s.width;l=s.length;g=b.green;br=b.brown;np=b.np
    if t in ('clusterfruit','peelcluster','trunkfruit','ridgedcluster','berrybranch','hangingberries','crowncluster','leafberry','trailingberry'):
        b.tube([(0,-31,0),(0,29,0)],2 if t=='trunkfruit' else .8,br)
        for j in range(n):
            a=j*2.4;y=-20+42*j/max(1,n-1);r=9 if t=='trunkfruit' else 11+7*math.sin(j);p=(r*math.cos(a),y,r*math.sin(a))
            b.tube([(0,y+8,0),p],.35,br);b.ball(p,(w,l,w))
            if t=='ridgedcluster':
                for q in range(5):aa=q*math.tau/5;b.tube([(p[0]+w*math.cos(aa),y-l*.8,p[2]+w*math.sin(aa)),(p[0]+w*math.cos(aa),y+l*.8,p[2]+w*math.sin(aa))],.35,g)
            if t in ('crowncluster','hangingberries'):
                for q in range(5):b.blade((p[0],y-l,p[2]),q*math.tau/5,1,3,br)
            if t in ('leafberry','berrybranch','trailingberry') and j%2==0:b.blade((0,y,0),a,3,12,g)
        if t=='peelcluster':
            b.ball((14,5,10),(9,12,7),b.white)
            for q in range(3):b.tube([(12,0,15),(12+q*2,10,14)],.3,br)
    elif t in ('splitfruit','hardcut','segmentedcut','blackseeds','giantseed','lobeseed','twoseedrooms','citruspearls','fibrousstone'):
        b.ball((0,0,-2),(w,l,11));b.ball((0,0,6),(w*.83,l*.83,3),b.white if t in ('splitfruit','segmentedcut') else b.gold)
        if t=='splitfruit':
            for q in range(3):a=q*math.tau/3;b.blade((0,0,0),a,11,28,b.color,7);b.ball((9*math.cos(a),9*math.sin(a),9),(5,5,3),b.dark)
        elif t=='citruspearls':
            for j in range(n):a=j*2.4;r=math.sqrt(j/n);b.ball((w*.7*r*math.cos(a),l*.8*r*math.sin(a),10),(1.6,1.6,1.6),g)
        elif t=='fibrousstone':
            b.ball((0,0,11),(7,14,3),br)
            for j in range(30):a=j*2.4;b.tube([(4*math.cos(a),10*math.sin(a),11),(12*math.cos(a),22*math.sin(a),12)],.3,br)
        elif t=='twoseedrooms':
            for ss in (-1,1):
                b.ball((ss*7,0,10),(5,19,1),br)
                for j in range(15):a=j*2.4;b.ball((ss*7+3*math.cos(a),16*math.sin(a),12),(.8,1,.5),b.gold)
        elif t=='segmentedcut':
            for q in range(5):a=q*math.tau/5;b.ball((8*math.cos(a),8*math.sin(a),10),(6,8,3),b.white)
        elif t=='hardcut':
            for q in range(n):a=q*math.tau/n;b.tube([(0,0,11),(w*.8*math.cos(a),l*.8*math.sin(a),10)],.7,br)
        else:
            for q in range(n):a=q*2.4;b.ball(((0 if n==1 else 8)*math.cos(a),4*math.sin(a),11),(8 if n<3 else 3,14 if n<3 else 8,3),b.dark)
    elif t in ('longdrupe','fewdrupe'):
        for j in range(n):
            a=j*2.4;y=1-2*(j+.5)/n;r=math.sqrt(1-y*y);b.ball((w*r*math.cos(a),l*y,w*r*math.sin(a)),(3 if t=='longdrupe' else 8,3 if t=='longdrupe' else 8,3 if t=='longdrupe' else 7))
        b.tube([(0,l,0),(4,l+7,0)],1,g)
    elif t=='fingers':
        b.ball((0,-15,0),(16,13,15))
        for j in range(n):a=j*math.tau/n;b.tube([(11*math.cos(a),-9,11*math.sin(a)),(19*math.cos(a),8+j%3*4,19*math.sin(a)),(16*math.cos(a+.3),27+j%3*3,16*math.sin(a+.3))],3.2)
    elif t in ('horned','snakefruit','ribbedberry','stripedoval','pointfruit','eggfruit','flowerend','hollowbell','openeye'):
        if t in ('pointfruit','eggfruit','hollowbell'):
            b.profile([(0,-l),(w*.8,-l*.8),(w,-l*.3),(w*.75,l*.6),(3,l),(0,l+4)],scale=(1,1,.85))
        else:b.ball((0,0,0),(w,l,w*.85))
        if t=='horned':
            for j in range(n):a=j*2.4;yy=1-2*(j+.5)/n;r=math.sqrt(1-yy*yy);p=(w*r*math.cos(a),l*yy,w*.85*r*math.sin(a));b.tube([p,(p[0]*1.3,p[1]*1.15,p[2]*1.3)],2)
        if t=='snakefruit':
            for row in range(10):
                y=-l*.8+row*l*.17;r=w*math.sqrt(max(.05,1-(y/l)**2))
                for q in range(12):a=q*math.tau/12+row*.2;b.blade((r*math.cos(a),y,r*.85*math.sin(a)),a*.1,2.5,6,br,0)
        if t in ('stripedoval','ribbedberry'):
            for q in range(n):a=q*math.tau/n;b.tube([(w*math.cos(a)*math.sin(j*math.pi/16),l*math.cos(j*math.pi/16),w*.86*math.sin(a)*math.sin(j*math.pi/16)) for j in range(1,16)],.5,br)
        if t in ('openeye','hollowbell','flowerend'):
            b.ring((0,-l+2,0),9 if t=='openeye' else 5,1.2,br)
            for q in range(n):b.blade((0,-l,0),q*math.tau/n,3,11,br)
        b.tube([(0,l-1,0),(3,l+7,0)],1,g)
    else:raise KeyError(t)
    return b.finish()

def _seeds(b,s,t):
    n=s.count;w=s.width;l=s.length;np=b.np;br=b.brown;g=b.green
    if t in ('hornnut','star_capsules','star_nut','wingseed','tetra_seed','triangularnut'):
        if t=='hornnut':
            b.ball((0,0,0),(15,10,10))
            for ss in (-1,1):b.tube([(ss*10,1,0),(ss*24,7,0),(ss*29,18,0),(ss*22,23,0)],2.5)
        elif t in ('tetra_seed','triangularnut'):
            pts=[(-w,-l*.7,-w*.6),(w,-l*.7,-w*.6),(0,-l*.7,w),(0,l,0)];b.mesh(pts,[0,2,1,0,1,3,1,2,3,2,0,3])
            if t=='triangularnut':
                for p in pts[:3]:b.tube([p,pts[3]],.6,br)
        elif t=='wingseed':
            b.ball((0,0,0),(7,9,7),br)
            for q in range(3):b.blade((0,0,0),q*math.tau/3,12,24,b.white,1)
        else:
            b.ball((0,0,0),(5,5,5),br)
            for q in range(n):
                a=q*math.tau/n;b.blade((0,0,0),a,6 if t=='star_capsules' else 12,l,b.color,2)
                b.ball((-l*.55*math.sin(a),l*.55*math.cos(a),3),(2,3,1.3),b.dark)
    elif t in ('lobednut','eye_capsule','splitcapsule','fivecapsule','triangularpod','spinycapsule'):
        for q in range(n):
            a=q*math.tau/n;p=(w*.5*math.cos(a),0,w*.5*math.sin(a));b.ball(p,(w*.6,l,w*.5))
            if t in ('splitcapsule','triangularpod','eye_capsule'):b.blade((0,-l,0),a*.4,5,l*1.8,b.color,9)
            if t in ('eye_capsule','lobednut'):b.ball((p[0],2,p[2]+w*.4),(6,8,5),b.white);b.ball((p[0],3,p[2]+w*.6),(4,5,3),b.dark)
        if t=='spinycapsule':
            for j in range(65):a=j*2.4;yy=1-2*(j+.5)/65;r=math.sqrt(1-yy*yy);p=(w*r*math.cos(a),l*yy,w*r*math.sin(a));b.tube([p,(p[0]*1.25,p[1]*1.13,p[2]*1.25)],.65,br)
    elif t=='doublenut':
        for ss in (-1,1):b.ball((ss*11,0,0),(16,27,15))
        b.tube([(0,-24,12),(0,0,15),(0,24,10)],1.1,br)
    elif t in ('lacenut','marblednut','roughnut','poppedseed'):
        b.ball((0,0,0),(w,l,w*.85))
        if t=='lacenut':
            for q in range(14):a=q*math.tau/14;b.tube([(w*math.sin(u)*math.cos(a+.4*math.sin(u*5)),l*math.cos(u),w*.86*math.sin(u)*math.sin(a+.4*math.sin(u*5))) for u in np.linspace(.1,math.pi-.1,35)],.8,b.red)
        elif t=='marblednut':
            b.ball((0,0,12),(15,19,2),b.white)
            for q in range(13):a=q*2.4;b.tube([(0,0,14),(8*math.cos(a),12*math.sin(a),14),(14*math.cos(a+.3),18*math.sin(a+.3),14)],.55,br)
        else:
            for j in range(n):a=j*2.4;r=math.sqrt(j/max(1,n));b.ball((w*r*math.cos(a),l*r*math.sin(a),w*.8),(3 if t=='poppedseed' else 1.5,3 if t=='poppedseed' else 1.5,2),b.white if t=='poppedseed' else br)
    elif t=='grain_panicle':
        b.stem((0,30,0))
        for j in range(n):a=j*2.4;y=-3+35*j/n;r=8*(1-j/n)+2;p=(r*math.cos(a),y,r*math.sin(a));b.tube([(0,y-5,0),p],.2,b.green);b.ball(p,(2,2,1.5))
    else:
        flat=t in ('longseed','flatseed','stripeseed','creasebean','slendergrain','creasegrain','flatkernel','jewel_aril')
        b.ball((0,0,0),(w,l,5 if flat else w*.65))
        if t=='embryoseed':b.ball((0,l-3,5),(4,3,1),br);b.blade((0,-10,9),.15,2,22,g)
        if t in ('creasebean','creasegrain'):b.tube([(-2*math.sin(y*.2),y,5.3) for y in np.linspace(-l*.8,l*.8,30)],1.1,br)
        if t in ('wrinkledbean','almondbean','stripeseed','ridgednut'):
            for q in range(n):a=q*math.tau/max(1,n);b.tube([(w*math.sin(u)*math.cos(a),l*math.cos(u), (5 if flat else w*.66)*math.sin(u)*math.sin(a)) for u in np.linspace(.1,math.pi-.1,30)],.4,br)
        if t=='longseed':
            for sign in (-1,1):b.tube([(sign*w*.7*math.sin(a),l*.92*math.cos(a),4.5) for a in np.linspace(.1,math.pi-.1,30)],.35,br)
        if t=='slendergrain':
            b.tube([(1.5*math.sin(y*.1),y,5.2) for y in np.linspace(-l*.85,l*.85,30)],.35,b.white)
            b.ball((0,-l*.7,5),(2,3,.6),br)
        if t=='flatseed':b.tube([(w*math.cos(a),l*math.sin(a),4) for a in np.linspace(0,math.tau,65)],1,b.white,True)
        if t=='flatkernel':b.ball((0,-l*.7,1),(6,6,4),b.white);b.tube([(-w*.6,l*.6,4),(0,l*.8,5),(w*.6,l*.6,4)],.5,br)
        if t=='jewel_aril':b.ball((0,-l*.7,4),(6,7,2),b.white)
    return b.finish()

def _organs(b,s,t):
    n=s.count;w=s.width;l=s.length;np=b.np;g=b.green;br=b.brown
    if t in ('tooth_rosette','rigid_rosette','spoon_rosette','zebra_rosette','air_rosette','quills'):
        for j in range(n):
            a=j*2.39996;layer=j//8;ll=l*(1-.13*layer);p=(4*math.sin(a),-22+layer*4,4*math.cos(a));b.blade(p,a,w,ll,b.color,4 if t not in ('air_rosette','quills') else -8)
            if t in ('tooth_rosette','rigid_rosette'):
                for q in range(8):
                    rr=q/9*ll;ss=math.sin(math.pi*q/9)*w
                    for sign in (-1,1):p0=(-rr*math.sin(a)+sign*ss*math.cos(a),-22+rr*math.cos(a),4);b.tube([p0,(p0[0]+sign*2*math.cos(a),p0[1]+sign*2*math.sin(a),5)],.25,br)
            if t=='zebra_rosette':
                for q in range(6):rr=(q+2)/9*ll;b.tube([(-rr*math.sin(a)-2*math.cos(a),-22+rr*math.cos(a)-2*math.sin(a),4),(-rr*math.sin(a)+2*math.cos(a),-22+rr*math.cos(a)+2*math.sin(a),4)],.55,b.white)
    elif t in ('cleftpair','ribball','barrelcactus'):
        if t=='cleftpair':
            for ss in (-1,1):b.ball((ss*10,0,0),(13,18,16));b.ball((ss*10,14,0),(11,2,13),br)
        else:
            for q in range(n):a=q*math.tau/n;b.ball((4*math.cos(a),0,4*math.sin(a)),(w-3,l,w-3))
            for q in range(n):
                a=q*math.tau/n
                for row in range(7):
                    yy=-l*.75+row*l*.25;rr=w*math.sqrt(max(.1,1-(yy/l)**2));p=(rr*math.cos(a),yy,rr*math.sin(a))
                    if t=='barrelcactus':
                        for d in (-1,0,1):b.tube([p,(p[0]*1.2+d,p[1]+d*3,p[2]*1.2)],.3,b.gold)
                    else:b.ball(p,(.8,.8,.8),br)
    elif t in ('branchedcactus','padcactus','zigzagcactus','hangingcactus','bottletrunk','moss_hanging','fernball','club_stem','two_ribbons'):
        if t=='branchedcactus':
            b.tube([(0,-32,0),(0,34,0)],7)
            for ss in (-1,1):b.tube([(0,-4,0),(ss*19,-4,0),(ss*23,5,0),(ss*23,21,0)],5)
            for q in range(9):a=q*math.tau/9;b.tube([(7*math.cos(a),-28,7*math.sin(a)),(7*math.cos(a),30,7*math.sin(a))],.35,br)
        elif t=='padcactus':
            for j,(x,y,a) in enumerate(((0,-20,0),(-14,0,-.5),(14,3,.5),(-22,23,-.4),(22,26,.3))):
                b.add(__import__('calendar_renderer').sphere_mesh(1,14,9),(x,y,0),scale=(11,17,3),angle=a)
                for q in range(9):aa=q*2.4;r=math.sqrt(q/9);b.ball((x+8*r*math.cos(aa),y+13*r*math.sin(aa),3),(.7,.7,.5),br)
        elif t=='zigzagcactus':
            for j in range(15):
                y=-32+j*4.5;b.box((0,y,0),(9+18*(j%2),5,3),angle=(-1)**j*.24)
        elif t in ('hangingcactus','moss_hanging'):
            for j in range(n):
                x=(j-(n-1)/2)*2.5;b.tube([(x,29,0),(x+4*math.sin(j),4,2),(x+6*math.sin(j*2),-26-j%3*4,4)],.8 if t=='hangingcactus' else .25)
                if t=='moss_hanging':
                    for q in range(5):b.tube([(x,24-q*11,0),(x+(-1)**q*6,20-q*11,3)],.2)
        elif t=='bottletrunk':
            b.profile([(0,-31),(17,-31),(19,-19),(8,-4),(4,21),(0,24)],color=br)
            for j in range(n):a=j*math.tau/n;b.tube([(0,23,0),(23*math.cos(a),28,23*math.sin(a)),(31*math.cos(a),-6,31*math.sin(a))],.45)
        elif t=='two_ribbons':
            b.ball((0,-22,0),(14,7,12),br)
            for ss in (-1,1):
                b.blade((ss*3,-21,0),ss*1.4,12,47,b.color,-10)
                for q in range(4):b.tube([(ss*19,-15,q*3-5),(ss*34,-28,q*4-6)],1)
        elif t=='club_stem':
            for j in range(7):
                x=(j-3)*7;b.tube([(0,-33,0),(x,2,0),(x,23,0)],1)
                for q in range(14):b.blade((x,-10+q*2,0),(-1)**q*.5,1,5,g)
                b.profile([(0,22),(2,22),(2,34),(0,37)],(x,0,0),br)
        else:
            for j in range(15):a=j*2.4;b.tube([(0,-8,0),(14*math.cos(a),10+8*math.sin(a),8*math.sin(a)),(8*math.cos(a),20,6*math.sin(a))],.6)
            for j in range(30):a=j*2.4;b.blade((10*math.cos(a),6*math.sin(a),0),a,2,10,g)
    else:
        b.stem((0,25,0))
        if t in ('velvetpod','velvetlegume','inflatedpod'):b.ball((0,-1,0),(w,l,w*.7))
        elif t=='silkpod':
            for q in range(5):a=q*math.tau/5;b.blade((0,-25,0),a*.25,6,50,br,12)
            for q in range(8):a=q*2.4;b.ball((7*math.cos(a),q*5-20,6*math.sin(a)),(6,9,6),b.white)
        elif t=='spikedball':
            b.ball((0,0,0),(16,16,16))
            for q in range(35):yy=1-2*(q+.5)/35;a=q*2.4;r=math.sqrt(1-yy*yy);p=(16*r*math.cos(a),16*yy,16*r*math.sin(a));b.tube([p,(p[0]*1.5,p[1]*1.5,p[2]*1.5)],.6,br)
        elif t=='gumnut':
            b.profile([(0,-18),(13,-18),(20,3),(18,15),(13,17),(10,12),(0,5)])
            for q in range(4):a=q*math.tau/4;b.blade((10*math.cos(a),11,10*math.sin(a)),a,4,13,br)
        elif t=='coiledpod':b.tube([(r*math.cos(a),0,r*math.sin(a)) for a in np.linspace(0,math.tau*2.5,110) for r in [4+a*1.3]],2.5)
        elif t=='beakedpod':
            for ss in (-1,1):b.ball((ss*5,0,0),(10,22,9));b.tube([(ss*5,12,0),(ss*7,26,0),(ss*2,33,0)],2,br)
        elif t=='openfollicles':
            b.ball((0,0,0),(15,31,15),br)
            for q in range(24):a=q*2.4;y=-22+44*q/24;p=(15*math.cos(a),y,15*math.sin(a));b.ball(p,(5,3,5));b.tube([(p[0]-3,y,p[2]),(p[0]+3,y,p[2])],.9,b.dark)
        elif t=='hairseed':
            b.ball((0,8,0),(3,18,3),br)
            for q in range(25):a=q*2.4;b.tube([(0,-7,0),(18*math.cos(a),-28,18*math.sin(a))],.18,b.white)
        elif t=='singlewing':b.blade((0,-30,0),.1,8,53,b.color,1);b.ball((0,-23,1),(4,10,2),br)
        elif t=='roundwing':
            b.ball((0,0,0),(24,25,.7));b.ball((0,-1,1),(6,8,1.5),br);b.tube([(24*math.cos(a),25*math.sin(a),1) for a in np.linspace(.2,math.tau-.2,64)],.6,br)
        else:raise KeyError(t)
    return b.finish()

def _baked(b,s,t):
    n=s.count;w=s.width;l=s.length;np=b.np;br=b.brown;wh=b.white
    if t in ('porous_loaf','dense_loaf','split_muffin','corn_disk','grain_wedge','rice_saucer','pressed_powder','finger_biscuit','oblique_slice','forked_finger','rocky_scone','cracked_cookie'):
        if t=='grain_wedge':b.wedge([(-24,-22),(24,-22),(0,28)],13)
        elif t in ('porous_loaf','dense_loaf','forked_finger'):b.box((0,0,0),(w*2,13 if t!='dense_loaf' else 29,l*1.7))
        else:b.ball((0,0,0),(w, l if t in ('rocky_scone','cracked_cookie') else 5 if t=='rice_saucer' else 10, l if t in ('finger_biscuit','oblique_slice') else w*.92))
        if t in ('porous_loaf','split_muffin'):
            for j in range(n):a=j*2.4;r=math.sqrt((j+.5)/n);b.ball((w*.85*r*math.cos(a),7 if t=='porous_loaf' else 9,w*.8*r*math.sin(a)),(2+j%3,1,2),br)
            if t=='split_muffin':b.ring((0,0,0),23,.8,br)
        elif t=='cracked_cookie':
            for q in range(7):a=q*math.tau/7;b.tube([(2*math.cos(a),16,2*math.sin(a)),(14*math.cos(a),11,14*math.sin(a)),(22*math.cos(a+.1),4,22*math.sin(a+.1))],.6,br)
        elif t=='forked_finger':
            for x in (-5,5):
                for z in range(-22,23,6):b.ball((x,6.7,z),(.65,.3,.65),br)
        else:
            b.scatter((0,14 if t=='dense_loaf' else 8,0),w*.8,l*.65,n,br if t in ('dense_loaf','oblique_slice','rocky_scone') else wh,(1,.6,1.6))
            if t=='rocky_scone':
                for j in range(9):a=j*2.4;r=13*math.sqrt(j/9);b.ball((r*math.cos(a),11+j%3*2,r*math.sin(a)),(5,5,4))
    elif t in ('porous_sheet','hole_bread','crisp_wheel','lace_bowl','jam_tart','custard_tart','crosshatch_disk','wafer_sandwich','nut_lace'):
        if t in ('crisp_wheel','lace_bowl'):
            b.profile([(7,-4),(26,-4),(29,0),(26,3),(7,0),(7,-4)])
            if t=='lace_bowl':b.ball((0,-4,0),(16,2,16),wh)
        elif t in ('jam_tart','custard_tart'):
            b.profile([(0,-10),(18,-10),(25,2),(23,7),(18,3),(0,3)])
            b.ball((0,3,0),(21,1.4,21),b.gold if t=='custard_tart' else b.red)
            for q in range(n):a=q*math.tau/n;b.tube([(18*math.cos(a),-9,18*math.sin(a)),(25*math.cos(a),4,25*math.sin(a))],.6,br)
        else:b.profile([(0,-5),(w,-5),(w,1),(0,1)])
        if t=='wafer_sandwich':b.profile([(0,-1),(w-1,-1),(w-1,0),(0,0)],color=br)
        if t in ('crosshatch_disk','wafer_sandwich'):
            for sign in (-1,1):
                for x in range(-20,21,5):
                    ext=math.sqrt(max(0,w*w-x*x));b.tube([(x,2,-ext),(x+sign*6,2,ext)],.4,br)
        elif t in ('nut_lace','custard_tart'):b.scatter((0,4 if t=='custard_tart' else 2,0),w*.78,w*.78,n,br,(1.5,.5,3))
        else:
            for j in range(n):a=j*2.4;r=math.sqrt((j+.5)/n);b.ball((w*.88*r*math.cos(a),2,w*.88*r*math.sin(a)),(.6+j%2*.5,.3,.6+j%2*.5),br)
    elif t in ('folded_sheet','curved_wafer','folded_cookie','wafer_tube','bread_sticks','flaky_spiral','shell_layers','double_scroll','four_fold','steamed_roll','split_cup','sesame_ring','boat_bread','segmented_roll','hollow_loaf','fluted_cup','cut_cookie'):
        if t=='folded_sheet':
            for j in range(3):b.box((j*2,j*2,0),(43-j*5,.8,58-j*4),angle=(j-1)*.08)
            b.tube([(-21,0,-28),(-23,4,0),(-19,7,26)],.8,br)
        elif t=='curved_wafer':
            pts=[];ix=[]
            for j in range(13):
                a=(j/12-.5)*2
                for q in range(9):pts.append((24*math.sin(a),12*math.cos(a)-10,(q/8-.5)*40))
            for j in range(12):
                for q in range(8):o=j*9+q;z=o+9;ix.extend((o,z,o+1,o+1,z,z+1))
            b.mesh(pts,ix);b.scatter((0,2,0),15,15,9,br,(1,.3,1))
        elif t=='folded_cookie':
            for ss in (-1,1):b.tube([(0,0,-12),(ss*14,8,-5),(ss*23,2,12),(ss*17,-3,20)],4)
            b.tube([(-18,-3,12),(0,-7,5),(18,-3,12)],3)
        elif t=='wafer_tube':
            from calendar_renderer import lathe
            b.add(lathe([(4,-32),(7,-32),(7,32),(4,32),(4,-32)],24),angle=math.pi/2)
            b.tube([(x,6*math.cos(x*.3),6*math.sin(x*.3)) for x in np.linspace(-31,31,90)],.4,br)
        elif t=='bread_sticks':
            for j in range(n):b.tube([((j-3)*5,-31,0),((j-3)*5+math.sin(j)*2,0,2),((j-3)*5,31,0)],1.6)
        elif t=='flaky_spiral':
            b.profile([(0,-4),(27,-4),(27,0),(0,0)])
            for q in range(6):b.tube([(r*math.cos(a),q*.3,r*math.sin(a)) for a in np.linspace(0,math.tau*4,130) for r in [1+a*.95]],.35,wh)
        elif t=='shell_layers':
            for j in range(n):
                scale=1-j/(n+2);b.tube([(scale*24*math.cos(a),j*.7,scale*29*math.sin(a)-j) for a in np.linspace(0,math.pi,35)],1.2)
        elif t=='double_scroll':
            for ss in (-1,1):b.tube([(ss*(11+r*math.cos(a)),math.sin(a)*.3,r*math.sin(a)) for a in np.linspace(0,math.tau*2.7,100) for r in [a*.6]],1.1)
        elif t=='four_fold':
            b.box((0,-5,0),(40,10,40))
            for q in range(4):a=q*math.pi/2;b.blade((19*math.cos(a),1,19*math.sin(a)),a+math.pi/2,8,24,b.color,3)
        elif t=='steamed_roll':
            b.box((0,0,0),(35,28,46),wh)
            b.tube([(18,r*math.cos(a),r*math.sin(a)) for a in np.linspace(0,math.tau*2,80) for r in [a*.9]],.4,br)
        elif t=='split_cup':
            b.profile([(0,-19),(17,-19),(23,8),(15,18),(0,13)])
            for q in range(4):a=q*math.pi/2;b.blade((0,7,0),a,8,20,wh,10)
        elif t=='sesame_ring':
            for ss in (-1,1):b.tube([((21+ss*1.3*math.sin(a*9))*math.cos(a),ss*1.3*math.cos(a*9),(21+ss*1.3*math.sin(a*9))*math.sin(a)) for a in np.linspace(0,math.tau,110)],3.4,closed=True)
            for j in range(n):a=j*2.4;b.ball((21*math.cos(a),4,21*math.sin(a)),(.6,.4,1.4),wh)
        elif t=='boat_bread':
            b.ball((0,-3,0),(16,3,31));b.tube([(-1,2,-31),(-15,4,-15),(-17,4,0),(-15,4,15),(0,2,31),(15,4,15),(17,4,0),(15,4,-15),(-1,2,-31)],2.7)
            b.scatter((0,1,0),11,22,35,br,(1,.6,1))
        elif t=='segmented_roll':
            for q in range(n):a=q*math.tau/n;b.ball((10*math.cos(a),0,10*math.sin(a)),(13,14,13))
            b.ball((0,14,0),(7,5,7))
        elif t=='hollow_loaf':
            b.profile([(0,-20),(20,-20),(28,0),(24,18),(17,20),(14,12),(17,-9),(0,-13)])
            b.ring((0,18,0),20,.8,br)
        elif t=='fluted_cup':
            b.profile([(0,-25),(15,-25),(20,20),(17,25),(8,22),(0,22)])
            for q in range(n):a=q*math.tau/n;b.tube([(15*math.cos(a),-24,15*math.sin(a)),(20*math.cos(a),20,20*math.sin(a))],1.3,br)
        else:
            b.profile([(0,-5),(25,-5),(25,-1),(0,-1)],color=b.red)
            # Ring-shaped upper cookie leaves the jam physically exposed.
            b.profile([(9,0),(25,0),(25,4),(9,4),(9,0)])
            for q in range(6):a=q*math.tau/6;b.ball((9*math.cos(a),4,9*math.sin(a)),(2,.4,2),br)
    else:raise KeyError(t)
    return b.finish(.70)

def _desserts(b,s,t):
    n=s.count;w=s.width;l=s.length;np=b.np;wh=b.white;br=b.brown
    if t in ('glazed_wedge','caramel_fan','cherry_cake','powder_layers','berry_section','prune_square','iced_round','custard_pie_wedge'):
        wedge=t in ('glazed_wedge','custard_pie_wedge');square=t in ('powder_layers','prune_square','berry_section')
        if t=='prune_square':b.box((0,0,0),(48,20,39))
        else:
            for j in range(6 if t in ('caramel_fan','powder_layers') else 4):
                y=-14+j*5;tint=br if j%2==0 else wh
                if wedge:b.wedge([(-25,-22),(25,-22),(0,29)],4,tint,y)
                elif square:b.box((0,y,0),(48,4,39),tint)
                else:b.profile([(0,y-2),(25,y-2),(25,y+2),(0,y+2)],color=tint)
        if t=='caramel_fan':
            for q in range(8):a=q*math.tau/8;b.wedge([(0,0),(25*math.cos(a),25*math.sin(a)),(25*math.cos(a+.65),25*math.sin(a+.65))],1,b.gold,17)
        elif t=='cherry_cake':
            for q in range(8):a=q*math.tau/8;b.ball((19*math.cos(a),13,19*math.sin(a)),(3,3,3),b.red)
            for q in range(15):a=q*2.4;b.box((14*math.cos(a),13,14*math.sin(a)),(3,1,7),br,angle=a)
        elif t=='berry_section':
            for j in range(7):b.ball((-20+j*6.7,-3,20),(3,7,1.2),b.red);b.ball((-20+j*6.7,-2,21),(1,2,.4),wh)
        elif t=='prune_square':
            for q in range(7):a=q*2.4;b.ball((18*math.cos(a),10,14*math.sin(a)),(4,1,5),b.dark)
        elif t=='powder_layers':b.scatter((0,16,0),21,17,100,br,(.6,.3,.6))
        elif t=='glazed_wedge':b.wedge([(-25,-22),(25,-22),(0,29)],1,br,8);b.tube([(-21,6,-21),(0,8,25),(21,6,-21)],.5,b.gold)
        elif t=='iced_round':
            for q in range(9):a=q*math.tau/9;b.blade((0,9,0),a,3,21,b.red if q%2 else b.green,0)
        else:
            b.tube([(-25,-12,-22),(-25,9,-22),(0,11,-25),(25,9,-22),(25,-12,-22)],2)
            b.scatter((0,8,0),15,15,12,b.green,(2,1,3))
    elif t in ('biscuit_fence','puff_ring','cream_wheel','cream_threads','meringue_dome','glass_layers','fruit_custard','rice_pudding','grain_mould','ice_cone','ice_shards','milk_cup'):
        if t=='biscuit_fence':
            b.profile([(0,-20),(24,-20),(24,15),(0,15)],color=wh)
            for q in range(17):a=q*math.tau/17;b.ball((24*math.cos(a),-1,24*math.sin(a)),(3,22,3))
            b.scatter((0,16,0),19,19,25,b.red,(2,2,2))
        elif t in ('puff_ring','cream_wheel'):
            for yy in (-7,7):b.ring((0,yy,0),19,5)
            b.ring((0,0,0),19,3,wh)
            if t=='puff_ring':
                for q in range(10):a=q*math.tau/10;b.ball((22*math.cos(a),14,22*math.sin(a)),(5,5,5))
                for q in range(7):b.blade((0,5,0),q*math.tau/7,3,17,wh,4)
            else:
                for q in range(12):a=q*math.tau/12;b.ball((19*math.cos(a),0,19*math.sin(a)),(3.5,4,3.5),wh)
                b.scatter((0,12,0),21,21,30,wh,(1,.4,2))
        elif t in ('cream_threads','meringue_dome'):
            b.profile([(0,-23),(24,-23),(24,-17),(0,-17)])
            b.ball((0,-5,0),(21,25,21),wh)
            if t=='cream_threads':
                for j in range(15):
                    y=-16+j*2.5;r=21*math.sqrt(max(.04,1-((y+5)/25)**2));b.tube([(r*math.cos(a),y+.6*math.sin(a*9+j),r*math.sin(a)) for a in np.linspace(0,math.tau,85)],.6,closed=True)
            else:
                for q in range(16):a=q*2.4;r=17*math.sqrt(q/16);b.profile([(0,0),(4,0),(3,5),(0,10)],(r*math.cos(a),5+(1-r/21)*15,r*math.sin(a)),wh)
        elif t=='glass_layers':
            b.profile([(0,-27),(15,-27),(23,25),(22,26),(20,19),(12,-23),(0,-23)],color=(.49,.58,.56))
            for j in range(6):b.profile([(0,-19+j*7),(13+j*1.4,-19+j*7),(13+j*1.4,-13+j*7),(0,-13+j*7)],color=wh if j%2 else b.red)
        elif t in ('rice_pudding','milk_cup','ice_shards'):
            b.bowl();b.ball((0,-5,0),(25,4,25),wh)
            if t=='rice_pudding':b.scatter((0,-1,0),23,23,70,b.color,(.8,.5,2))
            elif t=='milk_cup':b.ball((0,-1,0),(23,.7,23),b.red);b.scatter((0,0,0),20,20,35,b.green,(.7,.4,1.4))
            else:
                for q in range(65):a=q*2.4;r=21*math.sqrt(q/65);y=-2+(21-r)*.7;b.wedge([(-2,-2),(3,-1),(0,4)],3,b.white,y);mesh,c,m,rr=b.parts[-1];b.parts[-1]=((__import__('calendar_renderer')._transformed(mesh,(r*math.cos(a),0,r*math.sin(a)))),c,m,rr)
        elif t=='grain_mould':
            b.profile([(0,-20),(25,-20),(18,17),(0,17)])
            for q in range(17):a=q*math.tau/17;b.tube([(24*math.cos(a),-18,24*math.sin(a)),(18*math.cos(a),16,18*math.sin(a))],.7,br)
            b.scatter((0,18,0),15,15,45,wh,(.7,.4,.7))
        elif t=='ice_cone':
            b.profile([(0,-31),(9,-28),(17,27),(0,29)])
            b.tube([(0,-43,0),(0,-27,0)],1,br)
            for q in range(7):a=q*math.tau/7;b.tube([(7*math.cos(a),-25,7*math.sin(a)),(16*math.cos(a),25,16*math.sin(a))],.6,wh)
            b.scatter((0,28,0),12,12,20,b.green,(1,.5,2))
        else:
            b.profile([(0,-11),(26,-11),(29,-3),(27,4),(0,4)])
            b.ball((0,3,0),(25,2,25),wh);b.scatter((0,5,0),23,23,22,br,(2.3,.9,2.3))
    else:raise KeyError(t)
    return b.finish(.85 if t in ('rice_pudding','milk_cup','ice_shards','glass_layers') else .70)

def _pasta(b,s,t):
    n=s.count;w=s.width;l=s.length;np=b.np;br=b.brown
    if t in ('pasta_shell','pasta_ear','pasta_open_curl','pasta_flared_bell'):
        pts=[];ix=[]
        for j in range(17):
            u=j/16
            for q in range(25):
                a=q/24*math.pi*(1.65 if t!='pasta_ear' else 2)
                if t=='pasta_ear':r=25*u;x=r*math.cos(a);z=r*math.sin(a);y=12*(1-u*u)
                elif t=='pasta_flared_bell':r=3+21*u;x=r*math.cos(a)*(1+.08*math.sin(a*7));z=r*math.sin(a)*(1+.08*math.sin(a*7));y=-27+54*u
                elif t=='pasta_open_curl':r=8;x=r*math.cos(a);y=-26+52*u;z=r*math.sin(a)+4*math.sin(u*math.pi)
                else:r=4+22*math.sin(u*math.pi*.8);x=r*math.cos(a);z=r*math.sin(a);y=-23+46*u
                pts.append((x,y,z))
        for j in range(16):
            for q in range(24):a=j*25+q;c=a+25;ix.extend((a,c,a+1,a+1,c,c+1))
        b.mesh(pts,ix)
        if t=='pasta_shell':
            for q in range(13):a=q/12*math.pi*1.65;b.tube([((4+22*math.sin(u*math.pi*.8))*math.cos(a),-23+46*u,(4+22*math.sin(u*math.pi*.8))*math.sin(a)) for u in np.linspace(0,1,30)],.6)
        elif t=='pasta_ear':b.ring((0,0,0),25,1.6)
    elif t in ('pasta_rib_tube','pasta_filled_tube','pasta_diagonal_roll'):
        from calendar_renderer import lathe
        b.add(lathe([(w-3,-l),(w,-l),(w,l),(w-3,l),(w-3,-l)],32))
        for q in range(n):a=q*math.tau/n;b.tube([(w*math.cos(a),-l,w*math.sin(a)),(w*math.cos(a),l,w*math.sin(a))],.45)
        if t=='pasta_diagonal_roll':b.tube([(w*math.cos(a),-l+a*l/math.pi,w*math.sin(a)) for a in np.linspace(0,math.tau,80)],.8,br)
        if t=='pasta_filled_tube':
            for yy in (-l,l):b.scatter((0,yy,0),w-3,w-3,25,br,(1,.5,1))
    elif t in ('pasta_knot','pasta_twins','pasta_corkscrew','pasta_spiral_tube','pasta_taper_twist','pasta_handcoil'):
        if t=='pasta_knot':
            b.ring((0,0,0),15,6);b.ball((0,-7,9),(16,9,10));b.tube([(-15,0,0),(0,8,4),(15,0,0)],1.5,br)
        elif t=='pasta_twins':
            for ss in (-1,1):b.tube([(ss*4*math.cos(y*.18),y,ss*4*math.sin(y*.18)) for y in np.linspace(-31,31,85)],2.7)
        elif t=='pasta_handcoil':
            for j in range(9):b.ring((0,j*1.1,0),4+j*2.5,1.3+.25*math.sin(j))
        else:
            turns=3 if t=='pasta_corkscrew' else 5 if t=='pasta_spiral_tube' else 4
            rad=10 if t=='pasta_corkscrew' else 6 if t=='pasta_spiral_tube' else 3
            pts=[(rad*math.cos(a)* (math.sin(a/(turns*2)) if t=='pasta_taper_twist' else 1),-30+a*60/(math.tau*turns),rad*math.sin(a)) for a in np.linspace(0,math.tau*turns,100)]
            b.tube(pts,2.4 if t!='pasta_spiral_tube' else 1.6)
            if t=='pasta_corkscrew':
                for p in (pts[0],pts[-1]):b.ring(p,2.4,.4,br)
    elif t in ('pasta_ribbon_nest','pasta_broad_fold','pasta_twisted_sheet','pasta_frilled_ribbon','pasta_s_groove'):
        if t=='pasta_ribbon_nest':
            for j in range(8):b.tube([((12+j*1.6)*math.cos(a),j*1.2,(12+j*1.6)*math.sin(a)) for a in np.linspace(0,math.tau,70)],1.6,closed=True)
        else:
            pts=[];ix=[]
            for j in range(33):
                u=j/32;y=-31+62*u
                for q in range(9):
                    x=(q/8*2-1)*w;z=3*math.sin(u*math.pi*3)
                    if t=='pasta_twisted_sheet':xx=x*math.cos(u*math.pi*2);z+=x*math.sin(u*math.pi*2);x=xx
                    if t=='pasta_frilled_ribbon':z+=abs(q/4-1)**3*3*math.sin(u*math.pi*14)
                    if t=='pasta_s_groove':z+=5*math.sin(x/w*math.pi)
                    if t=='pasta_broad_fold':z+=12*math.cos(u*math.pi*3)
                    pts.append((x,y,z))
            for j in range(32):
                for q in range(8):a=j*9+q;c=a+9;ix.extend((a,c,a+1,a+1,c,c+1))
            b.mesh(pts,ix)
    elif t in ('pasta_wheel','pasta_fins','pasta_star_hole','pasta_ring','pasta_rice','pasta_toasted_beads','pasta_grooved_pillow'):
        if t=='pasta_wheel':
            b.ring((0,0,0),23,2);b.ring((0,0,0),5,2)
            for q in range(n):a=q*math.tau/n;b.tube([(5*math.cos(a),0,5*math.sin(a)),(23*math.cos(a),0,23*math.sin(a))],1.3)
            for q in range(27):a=q*math.tau/27;b.ball((25*math.cos(a),0,25*math.sin(a)),(1.3,2,1.3))
        elif t=='pasta_fins':
            b.tube([(0,-27,0),(0,27,0)],5)
            for j in range(10):b.profile([(5,0),(19,0),(19,1.3),(5,1.3),(5,0)],(0,-24+j*5,0))
        elif t=='pasta_star_hole':
            for q in range(5):a=q*math.tau/5;b.wedge([(7*math.cos(a-.3),7*math.sin(a-.3)),(25*math.cos(a),25*math.sin(a)),(7*math.cos(a+.3),7*math.sin(a+.3))],4)
            b.ring((0,0,0),7,2)
        elif t=='pasta_ring':b.ring((0,0,0),22,4)
        elif t=='pasta_rice':b.ball((0,0,0),(10,28,7));b.tube([(0,-23,7),(2,0,8),(0,23,7)],.25,br)
        elif t=='pasta_toasted_beads':
            for j in range(n):a=j*2.4;r=22*math.sqrt(j/n);b.ball((r*math.cos(a),j%4*3,r*math.sin(a)),(3,3,3));b.ball((r*math.cos(a),j%4*3+2.6,r*math.sin(a)),(.5,.5,.5),br)
        else:
            b.ball((0,0,0),(17,12,25));b.ball((0,3,11),(7,3,12),br)
            for j in range(7):b.tube([(-13,-5+j*3,-13),(0,5+j*.4,-18),(13,-5+j*3,-13)],.6)
    else:raise KeyError(t)
    return b.finish(.65)

def _savory(b,s,t):
    n=s.count;np=b.np;br=b.brown;wh=b.white;g=b.green
    if t in ('rice_mound','rice_bowl','longrice_heap','rice_mountain','herb_grains','noodle_bowl_egg','noodle_wide_bowl','black_noodle_mound','noodle_spiced_bowl','noodle_coils_herbs','noodle_mat'):
        if t in ('rice_bowl','noodle_bowl_egg','noodle_wide_bowl','noodle_spiced_bowl'):b.bowl();base=-6
        else:b.plate();base=-16
        if t.startswith('rice') or t in ('longrice_heap','herb_grains'):
            for j in range(n):
                a=j*2.4;r=24*math.sqrt(j/n);height=(24-r)*(1.9 if t=='rice_mountain' else .55 if t!='rice_bowl' else .06)
                b.ball((r*math.cos(a),base+height,r*math.sin(a)),(.8 if t!='herb_grains' else 1.2,.6,2 if t in ('longrice_heap','rice_mound','rice_mountain') else 1.2),g if t=='herb_grains' and j%2 else b.color)
        else:
            for j in range(20):
                if t=='noodle_mat':pts=[(-24+q*2.5,base+j%3*.5,(j-10)*2) for q in range(20)]
                else:pts=[((4+j)*math.cos(a),base+j%4*.8,(4+j)*math.sin(a)) for a in np.linspace(j,j+math.tau*1.3,70)]
                b.tube(pts,1.2 if t=='noodle_wide_bowl' else .55,br if t=='noodle_bowl_egg' else wh)
            if t=='noodle_bowl_egg':b.ball((9,base+5,0),(7,2,10),wh);b.ball((9,base+7,0),(3,1.5,4),b.gold)
            elif t=='black_noodle_mound':b.ball((0,base+5,0),(17,3,17),b.dark)
            elif t=='noodle_spiced_bowl':
                for j in range(5):b.box((-16+j*8,base+6,-5),(6,4,7),b.gold);b.ball((-16+j*8,base+8,-5),(1.2,.4,1.2),br)
            elif t=='noodle_coils_herbs':
                for q in range(4):b.blade((16,base+5,-4),q*.3,2,18,g)
            else:
                for q in range(6):b.tube([(-15+q*6,base+4,-12),(-10+q*5,base+4,12)],.8,g)
    elif t in ('rice_cone','egg_blanket','seaweed_cigar','grain_cake','pointed_croquette','leafy_triangle','rolled_spiral_pie','folded_pizza','fried_flat_half','dumpling_fold','dumpling_topknot','dumpling_fourcorners','dumpling_earring'):
        if t=='rice_cone':
            b.profile([(0,-27),(23,-27),(20,-8),(6,22),(0,31)])
            for j in range(55):a=j*2.4;yy=-23+j*48/55;r=23*(1-(yy+23)/65);b.ball((r*math.cos(a),yy,r*math.sin(a)),(.9,.8,.9),br)
        elif t=='egg_blanket':b.ball((0,0,0),(29,14,18),b.gold);b.tube([(-17,12,0),(0,15,2),(17,12,0)],2,b.red)
        elif t=='seaweed_cigar':
            b.profile([(0,-29),(7,-29),(7,29),(0,29)],color=b.dark)
            for yy in (-29,29):b.profile([(0,yy),(6,yy),(0,yy+.1)],color=wh)
        elif t=='grain_cake':
            b.profile([(0,-9),(27,-9),(28,7),(0,7)]);b.scatter((0,8,0),24,24,60,b.gold,(.8,.4,.8))
        elif t=='pointed_croquette':
            b.profile([(0,-31),(9,-20),(16,0),(9,20),(0,31)])
            for q in range(17):a=q*2.4;b.ball((12*math.cos(a),15*math.sin(a),12),(.8,.8,.8),br)
            b.ball((0,0,12),(10,17,2),br)
        elif t=='leafy_triangle':
            for j in range(7):b.wedge([(-25,-20),(25,-20),(0,27)],1.3,wh if j%2 else b.color,-5+j*1.5)
            b.tube([(-20,2,-19),(0,2,22),(20,2,-19)],1.5,g)
        elif t=='rolled_spiral_pie':b.tube([(r*math.cos(a),0,r*math.sin(a)) for a in np.linspace(0,math.tau*3,120) for r in [2+a*1.3]],3.2)
        elif t=='dumpling_topknot':
            b.profile([(0,-25),(21,-25),(25,-10),(16,11),(6,24),(5,31),(0,32)],color=wh)
            for q in range(16):a=q*math.tau/16;b.tube([(23*math.cos(a),-10,23*math.sin(a)),(13*math.cos(a),13,13*math.sin(a)),(5*math.cos(a),30,5*math.sin(a))],.6,br)
        elif t=='dumpling_fourcorners':
            b.box((0,-4,0),(35,9,35),wh);b.ball((0,0,0),(15,12,15),wh)
            for q in range(4):a=q*math.pi/2+.8;b.blade((18*math.cos(a),-2,18*math.sin(a)),a+math.pi/2,6,24,wh,7)
        elif t=='dumpling_earring':b.ring((0,0,0),14,5,wh);b.ball((0,-6,6),(17,8,12),wh);b.tube([(-15,0,0),(0,9,3),(15,0,0)],.8,br)
        else:
            b.ball((0,0,0),(31 if t in ('folded_pizza','fried_flat_half') else 27,12 if t=='folded_pizza' else 7,18))
            for q in range(n):a=q*math.pi/max(1,n-1);b.ball(((30 if t!='dumpling_fold' else 26)*math.cos(a),1,17*math.sin(a)),(2,2,2),br)
            if t=='fried_flat_half':
                for j in range(20):a=j*2.4;r=math.sqrt(j/20);b.ball((22*r*math.cos(a),6,12*r*math.sin(a)),(1.5,1,1.5))
            elif t=='folded_pizza':b.tube([(-27,6,-7),(0,13,-9),(27,6,-7)],2,br)
            else:b.tube([(-24,3,-12),(0,7,-15),(24,3,-12)],1,wh)
    else:raise KeyError(t)
    return b.finish(.85 if t in ('rice_bowl','noodle_bowl_egg','noodle_wide_bowl','noodle_spiced_bowl') else .70)

# Dispatch is explicit and derived from the section boundaries of the authoring table.
_KEYS=[r[0] for r in _DATA]
_FLOWER_KEYS=set(_KEYS[:_KEYS.index('ackee')])
_FRUIT_KEYS=set(_KEYS[_KEYS.index('ackee'):_KEYS.index('pine_nut')])
_SEED_KEYS=set(_KEYS[_KEYS.index('pine_nut'):_KEYS.index('aloe_vera')])
_ORGAN_KEYS=set(_KEYS[_KEYS.index('aloe_vera'):_KEYS.index('ciabatta')])
_BAKED_KEYS=set(_KEYS[_KEYS.index('ciabatta'):_KEYS.index('sachertorte')])
_DESSERT_KEYS=set(_KEYS[_KEYS.index('sachertorte'):_KEYS.index('conchiglie')])
_PASTA_KEYS=set(_KEYS[_KEYS.index('conchiglie'):_KEYS.index('risotto')])
_SAVORY_KEYS=set(_KEYS[_KEYS.index('risotto'):])

def geometry(spec,color):
    b=_Builder(color);k=spec.key;t=_TYPES[k]
    if t=='custard_pie_wedge':return _desserts(b,spec,t)
    for keys,fn in ((_FLOWER_KEYS,_flowers),(_FRUIT_KEYS,_fruits),(_SEED_KEYS,_seeds),(_ORGAN_KEYS,_organs),(_BAKED_KEYS,_baked),(_DESSERT_KEYS,_desserts),(_PASTA_KEYS,_pasta),(_SAVORY_KEYS,_savory)):
        if k in keys:return fn(b,spec,t)
    raise KeyError(k)




SUBJECT_THEMES=MappingProxyType({'hepatica': '꽃의 정원', 'pulmonaria': '꽃의 정원', 'primula': '꽃의 정원', 'adonis': '꽃의 정원', 'eranthis': '꽃의 정원', 'trillium': '꽃의 정원', 'uvularia': '꽃의 정원', 'erythronium': '꽃의 정원', 'fritillaria': '꽃의 정원', 'leucocoryne': '꽃의 정원', 'camassia': '꽃의 정원', 'sparaxis': '꽃의 정원', 'ixia': '꽃의 정원', 'tigridia': '꽃의 정원', 'watsonia': '꽃의 정원', 'verbena': '꽃의 정원', 'lantana': '꽃의 정원', 'pentas': '꽃의 정원', 'nemesia': '꽃의 정원', 'diascia': '꽃의 정원', 'torenia': '꽃의 정원', 'bacopa': '꽃의 정원', 'osteospermum': '꽃의 정원', 'calceolaria': '꽃의 정원', 'cleome': '꽃의 정원', 'corydalis': '꽃의 정원', 'corylopsis': '꽃의 정원', 'stachyurus': '꽃의 정원', 'dicentra_cucullaria': '꽃의 정원', 'parnassia': '꽃의 정원', 'abelia': '꽃의 정원', 'weigela': '꽃의 정원', 'deutzia': '꽃의 정원', 'philadelphus': '꽃의 정원', 'kerria': '꽃의 정원', 'chaenomeles': '꽃의 정원', 'spiraea': '꽃의 정원', 'exochorda': '꽃의 정원', 'ceanothus': '꽃의 정원', 'skimmia': '꽃의 정원', 'ackee': '과수원과 열대의 과일', 'bael': '과수원과 열대의 과일', 'medlar': '과수원과 열대의 과일', 'loquat': '과수원과 열대의 과일', 'salak': '과수원과 열대의 과일', 'santol': '과수원과 열대의 과일', 'langsat': '과수원과 열대의 과일', 'jabuticaba': '과수원과 열대의 과일', 'sapodilla': '과수원과 열대의 과일', 'mamey_sapote': '과수원과 열대의 과일', 'abiu': '과수원과 열대의 과일', 'canistel': '과수원과 열대의 과일', 'lucuma': '과수원과 열대의 과일', 'feijoa': '과수원과 열대의 과일', 'pepino': '과수원과 열대의 과일', 'tamarillo': '과수원과 열대의 과일', 'horned_melon': '과수원과 열대의 과일', 'finger_lime': '과수원과 열대의 과일', 'buddhas_hand': '과수원과 열대의 과일', 'rose_apple': '과수원과 열대의 과일', 'bilimbi': '과수원과 열대의 과일', 'ambarella': '과수원과 열대의 과일', 'sea_buckthorn': '과수원과 열대의 과일', 'blackcurrant': '과수원과 열대의 과일', 'redcurrant': '과수원과 열대의 과일', 'gooseberry': '과수원과 열대의 과일', 'saskatoon': '과수원과 열대의 과일', 'hawthorn': '과수원과 열대의 과일', 'mulberry_fruit': '과수원과 열대의 과일', 'cloudberry': '과수원과 열대의 과일', 'lingonberry': '과수원과 열대의 과일', 'cranberry': '과수원과 열대의 과일', 'pine_nut': '씨앗과 견과의 세계', 'candlenut': '씨앗과 견과의 세계', 'pili_nut': '씨앗과 견과의 세계', 'kola_nut': '씨앗과 견과의 세계', 'areca_nut': '씨앗과 견과의 세계', 'nutmeg': '씨앗과 견과의 세계', 'tonka_bean': '씨앗과 견과의 세계', 'coco_de_mer': '씨앗과 견과의 세계', 'lotus_seed': '씨앗과 견과의 세계', 'ginkgo_seed': '씨앗과 견과의 세계', 'water_caltrop': '씨앗과 견과의 세계', 'foxnut': '씨앗과 견과의 세계', 'sunflower_seed': '씨앗과 견과의 세계', 'pumpkin_seed': '씨앗과 견과의 세계', 'sesame_capsule': '씨앗과 견과의 세계', 'flax_capsule': '씨앗과 견과의 세계', 'castor_capsule': '씨앗과 견과의 세계', 'coffee_bean': '씨앗과 견과의 세계', 'cacao_bean': '씨앗과 견과의 세계', 'guarana_seed': '씨앗과 견과의 세계', 'cardamom_pod': '씨앗과 견과의 세계', 'star_anise': '씨앗과 견과의 세계', 'sacha_inchi': '씨앗과 견과의 세계', 'moringa_seed': '씨앗과 견과의 세계', 'quinoa_panicle': '씨앗과 견과의 세계', 'buckwheat_seed': '씨앗과 견과의 세계', 'pomegranate_aril': '씨앗과 견과의 세계', 'rice_grain': '씨앗과 견과의 세계', 'barley_grain': '씨앗과 견과의 세계', 'maize_kernel': '씨앗과 견과의 세계', 'aloe_vera': '식물의 생장 구조', 'agave': '식물의 생장 구조', 'echeveria': '식물의 생장 구조', 'haworthia': '식물의 생장 구조', 'lithops': '식물의 생장 구조', 'saguaro': '식물의 생장 구조', 'barrel_cactus': '식물의 생장 구조', 'prickly_pear': '식물의 생장 구조', 'fishbone_cactus': '식물의 생장 구조', 'rhipsalis': '식물의 생장 구조', 'baseball_plant': '식물의 생장 구조', 'pony_tail_palm': '식물의 생장 구조', 'air_plant': '식물의 생장 구조', 'spanish_moss': '식물의 생장 구조', 'resurrection_plant': '식물의 생장 구조', 'clubmoss': '식물의 생장 구조', 'quillwort': '식물의 생장 구조', 'welwitschia': '식물의 생장 구조', 'baobab_pod': '식물의 생장 구조', 'kapok_pod': '식물의 생장 구조', 'sweetgum_ball': '식물의 생장 구조', 'eucalyptus_capsule': '식물의 생장 구조', 'acacia_pod': '식물의 생장 구조', 'wisteria_pod': '식물의 생장 구조', 'hakea_pod': '식물의 생장 구조', 'banksia_cone': '식물의 생장 구조', 'sycamore_seed': '식물의 생장 구조', 'ash_samara': '식물의 생장 구조', 'elm_samara': '식물의 생장 구조', 'bladder_senna': '식물의 생장 구조', 'ciabatta': '세계의 빵', 'pumpernickel': '세계의 빵', 'injera': '세계의 빵', 'lavash': '세계의 빵', 'grissini': '세계의 빵', 'knackebrod': '세계의 빵', 'simit': '세계의 빵', 'pide': '세계의 빵', 'english_muffin': '세계의 빵', 'crumpet': '세계의 빵', 'arepa': '세계의 빵', 'cornbread': '세계의 빵', 'mantou': '세계의 빵', 'fa_gao': '세계의 빵', 'appam': '세계의 빵', 'idli': '세계의 빵', 'parotta': '세계의 빵', 'michetta': '세계의 빵', 'bread_bowl': '세계의 빵', 'sfogliatella': '작은 과자와 페이스트리', 'palmiers': '작은 과자와 페이스트리', 'kouign_amann': '작은 과자와 페이스트리', 'canele': '작은 과자와 페이스트리', 'pastel_de_nata': '작은 과자와 페이스트리', 'linzer_cookie': '작은 과자와 페이스트리', 'stroopwafel': '작은 과자와 페이스트리', 'florentine': '작은 과자와 페이스트리', 'biscotti': '작은 과자와 페이스트리', 'tuille': '작은 과자와 페이스트리', 'ladyfinger': '작은 과자와 페이스트리', 'amaretti': '작은 과자와 페이스트리', 'polvoron': '작은 과자와 페이스트리', 'shortbread': '작은 과자와 페이스트리', 'galette_bretonne': '작은 과자와 페이스트리', 'fortune_cookie': '작은 과자와 페이스트리', 'cigarette_cookie': '작은 과자와 페이스트리', 'jammie_wheel': '작은 과자와 페이스트리', 'rock_cake': '작은 과자와 페이스트리', 'sachertorte': '층과 크림의 디저트', 'dobos_torte': '층과 크림의 디저트', 'black_forest': '층과 크림의 디저트', 'tiramisu': '층과 크림의 디저트', 'charlotte_cake': '층과 크림의 디저트', 'fraiser': '층과 크림의 디저트', 'saint_honore': '층과 크림의 디저트', 'paris_brest': '층과 크림의 디저트', 'mont_blanc': '층과 크림의 디저트', 'baked_alaska': '층과 크림의 디저트', 'trifle': '층과 크림의 디저트', 'clafoutis': '층과 크림의 디저트', 'far_breton': '층과 크림의 디저트', 'rice_pudding': '층과 크림의 디저트', 'semolina_halva': '층과 크림의 디저트', 'kulfi': '층과 크림의 디저트', 'granita': '층과 크림의 디저트', 'cassata': '층과 크림의 디저트', 'malabi': '층과 크림의 디저트', 'conchiglie': '파스타의 조형', 'orecchiette': '파스타의 조형', 'rigatoni': '파스타의 조형', 'tortellini': '파스타의 조형', 'tagliatelle': '파스타의 조형', 'pappardelle': '파스타의 조형', 'cannelloni': '파스타의 조형', 'rotelle': '파스타의 조형', 'radiatori': '파스타의 조형', 'cavatappi': '파스타의 조형', 'gemelli': '파스타의 조형', 'strozzapreti': '파스타의 조형', 'garganelli': '파스타의 조형', 'campanelle': '파스타의 조형', 'mafaldine': '파스타의 조형', 'stelline': '파스타의 조형', 'anellini': '파스타의 조형', 'risoni': '파스타의 조형', 'fregola': '파스타의 조형', 'gnocchi': '파스타의 조형', 'cavatelli': '파스타의 조형', 'trofie': '파스타의 조형', 'busiate': '파스타의 조형', 'casarecce': '파스타의 조형', 'pici': '파스타의 조형', 'risotto': '밥과 면, 속을 채운 반죽', 'arancini': '밥과 면, 속을 채운 반죽', 'omurice': '밥과 면, 속을 채운 반죽', 'jumeok_bap_cylinder': '밥과 면, 속을 채운 반죽', 'congee': '밥과 면, 속을 채운 반죽', 'polenta': '밥과 면, 속을 채운 반죽', 'tabouleh': '밥과 면, 속을 채운 반죽', 'biryani': '밥과 면, 속을 채운 반죽', 'nasi_tumpeng': '밥과 면, 속을 채운 반죽', 'soba': '밥과 면, 속을 채운 반죽', 'naengmyeon': '밥과 면, 속을 채운 반죽', 'kalguksu': '밥과 면, 속을 채운 반죽', 'jajangmyeon': '밥과 면, 속을 채운 반죽', 'laksa': '밥과 면, 속을 채운 반죽', 'bun_cha': '밥과 면, 속을 채운 반죽', 'pierogi': '밥과 면, 속을 채운 반죽', 'khinkali': '밥과 면, 속을 채운 반죽', 'manti': '밥과 면, 속을 채운 반죽', 'pelmeni': '밥과 면, 속을 채운 반죽', 'chebureki': '밥과 면, 속을 채운 반죽', 'kibbeh': '밥과 면, 속을 채운 반죽', 'borek': '밥과 면, 속을 채운 반죽', 'spanakopita': '밥과 면, 속을 채운 반죽', 'quiche': '밥과 면, 속을 채운 반죽', 'calzone': '밥과 면, 속을 채운 반죽'})
