"""b07 ecology plants: whole organisms, distinct taxa, no cultivar/color variants.
Work candidate only. Actual capture and visual approval are not CPU completion.
"""
import math
from types import MappingProxyType
import numpy as np
from calendar_catalog import ObjectSpec
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
_AQUATIC='''
riccia_fluitans|리치아 플루이탄스|72A98C|C8D1A3|9A806A|뿌리 없이 두 갈래씩 갈라지는 납작한 리본 몸체가 수면에 뜬 간이끼
pistia_stratiotes|물상추|79AF6B|B5D293|8D7763|두꺼운 주름진 부채 잎의 떠 있는 로제트와 긴 깃털 뿌리
pontederia_crassipes|부레옥잠|4B9B7A|A67DB2|B9976C|부푼 공기주머니 잎자루와 둥근 잎 및 늘어진 검은 뿌리
pontederia_cordata|폰테데리아 코르다타|547F86|B47FB8|C2AA73|크게 솟은 심장형 잎과 곧은 보라 꽃이삭을 단 한 포기
hydrocharis_dubia|자라풀|6C9D60|E2DDB6|9C7A62|물 위에 낮게 뜬 둥근 하트 잎과 잎 아랫면의 두꺼운 통기조직
limnobium_laevigatum|아마존 프로그비트|4D9D8E|C4D787|AE8C69|부드러운 타원 부엽과 두툼한 흰 아랫면 및 매우 긴 단일 뿌리 다발
stratiotes_aloides|물알로에|729C81|D0DDB1|A47F67|날카로운 톱니를 가진 긴 칼잎이 별처럼 퍼진 수중 로제트
lemna_minor|좀개구리밥|A6BE51|DADE90|9B896B|작은 타원 잎마다 한 가닥 뿌리가 매달린 세대 연결 군집
spirodela_polyrhiza|개구리밥|70965F|A55C7D|D3BC87|납작한 넓은 원반의 붉은 아랫면과 한 잎에서 나오는 여러 뿌리
wolffia_arrhiza|분개구리밥|B4BC43|E6D77C|789C8C|뿌리 없이 떠 있는 작은 볼록한 낱알 몸체가 느슨하게 모인 군락
azolla_filiculoides|붉은물개구리밥|AA5266|72985C|D2B48C|작은 겹비늘 잎이 양쪽으로 나뉜 붉은 삼각 고사리 군락
salvinia_natans|생이가래|8CAD57|D0D98E|A77C63|두 장씩 짝지은 털 난 타원 잎과 아래로 갈라진 뿌리 모양의 잠긴 잎
marsilea_quadrifolia|네가래|4D9C82|A8C87B|B28D71|가는 긴 잎자루 끝 네 장의 부채 잎과 옆으로 뻗는 포복줄기
nymphaea_alba|흰수련|548A79|F0DEBF|B57888|깊은 갈라짐이 있는 넓은 부엽과 물 위의 흰 꽃 및 굵은 근경
victoria_amazonica|아마존빅토리아수련|6A9C5E|B35469|DBC597|높은 테두리가 선 거대한 둥근 잎과 붉은 아랫면 격자 맥
nuphar_lutea|노랑개연|568F6A|E4BF44|A98B64|큰 타원 부엽 사이 둥근 잔 모양 노란 꽃과 굵은 가지근경
nymphoides_peltata|노랑어리연꽃|779F55|E6C84C|B59670|작고 갈라진 부엽을 잇는 가는 포복줄기와 가장자리가 술진 노란 별꽃
aponogeton_madagascariensis|마다가스카르 레이스플랜트|5D9B8D|B8C7A1|9D7569|잎몸 대신 촘촘한 사각 맥 격자로 이루어진 길고 넓은 레이스 잎
vallisneria_spiralis|나사말|519471|ABC47A|C49C7C|뿌리에서 길게 뻗은 물결 리본 잎과 나선형 꽃자루
elodea_canadensis|엘로데아 카나덴시스|5D9C65|B9D590|C3A58B|가는 줄기의 각 마디에 세 장씩 붙는 작은 잎과 꺾인 수중 가지
ceratophyllum_demersum|붕어마름|50877D|99B892|BC9C74|뿌리 없이 떠 있고 마디마다 두 번 갈라진 바늘 잎이 빽빽한 줄기
myriophyllum_spicatum|이삭물수세미|7B8F58|B7677F|CFB68C|길고 가는 줄기의 네 방향에 정교한 깃털 잎이 돌아나는 형태
cabomba_caroliniana|카봄바|64987B|B0C891|B58273|가느다란 줄기 양쪽에 대칭으로 펼쳐진 반원 부채 맥 잎
ludwigia_sedoides|모자이크플랜트|8E9E4A|C56360|DEC792|길쭉한 줄기 끝 마름모 잎들이 방사형 모자이크를 이루는 부엽
ludwigia_repens|루드위지아 레펜스|A35E72|CF9D88|779B82|붉은 수중 줄기와 마디마다 마주난 타원 잎 및 짧은 뿌리
rotala_rotundifolia|로탈라 로툰디폴리아|BD7E84|D8B295|689D8B|긴 분홍 줄기에 작은 가는 잎들이 여러 층으로 촘촘히 붙는 군락
hygrophila_difformis|워터위스테리아|5C9D77|BDD39B|9E836D|큰 잎의 양쪽 가장자리가 깊게 깃털처럼 갈라진 수중 포기
ottelia_alismoides|물질경이|7A9E61|E4DAB6|B59A70|넓게 주름진 타원 잎과 뿌리에서 홀로 솟은 세 장 흰 꽃
sagittaria_sagittifolia|벗풀|548B80|E7D9B5|C79C76|끝과 양쪽 밑부분이 날카로운 화살촉 잎 및 층층이 달린 작은 꽃
alisma_plantago_aquatica|큰택사|709262|D5B6D0|BEA07C|뿌리 로제트의 긴 타원 잎 위 매우 성긴 세 갈래 꽃차례
hydrocleys_nymphoides|워터포피|5E9B85|E8C75C|C5A081|긴 잎자루와 두꺼운 둥근 잎 및 세 장의 큰 노란 꽃잎
'''
_EPIPHYTES='''
asplenium_nidus|새둥지고사리|3E9875|ABC582|977861|긴 통잎이 중앙 깔때기를 둘러선 큰 둥지와 갈색 중앙 뿌리
davallia_fejeensis|토끼발고사리|9AAB52|C6D2A0|AE8C70|털로 덮인 굵은 기는 근경 위 잘게 갈라진 삼각 잎
phlebodium_aureum|블루스타고사리|538BAF|B5CEC0|B89066|푸른빛 납작한 손가락 갈래 잎과 황금빛 비늘 근경
microsorum_diversifolium|캥거루고사리|7D9A61|BDCB89|A47967|가는 근경에서 솟은 비대칭 세 갈래부터 다섯 갈래의 잎
lecanopteris_carnosa|개미고사리|8F8C9B|C3C89D|9C8269|개미가 사는 부푼 속 빈 근경과 구멍 및 긴 갈래 잎
aglaomorpha_coronans|아글라오모르파 코로난스|438F90|C6CF92|9E715C|높게 선 긴 깃꼴 포자엽과 밑부분을 감싼 갈색 받침잎
drynaria_quercifolia|참나무잎고사리|B37D4D|64976F|D2C092|참나무 모양 갈색 둥지잎과 길게 뻗는 녹색 갈래잎의 대비
pyrrosia_lingua|석위|8CA889|D1B783|A47663|가는 기는 근경 위 두꺼운 타원 잎과 갈색 포자낭이 깔린 뒷면
vittaria_lineata|슈스트링고사리|3A7D8B|B3C6A0|A48B72|가늘고 긴 녹색 끈 잎들이 나무껍질에서 폭포처럼 늘어짐
pleopeltis_polypodioides|부활고사리|A09A50|C2BA89|8E6C5C|짧은 둥근 잎조각이 붙은 마른 말림 잎과 펼친 잎의 한 포기
elaphoglossum_crinitum|털혀고사리|B49C64|D3CBA1|A77E68|긴 단순한 타원 잎의 가장자리와 잎자루를 덮는 긴 갈색 털
ophioderma_pendulum|리본고사리|78A99C|BBD095|B18D70|크게 늘어진 굵은 리본 잎이 끝에서 둘로 갈라지는 착생 포기
psilotum_nudum|솔잎란|A7B653|D8B75B|A78266|잎 없이 두 갈래로 거듭 갈라진 녹색 가지와 작은 노란 세 갈래 포자낭
phlegmariurus_phlegmaria|플레그마리우루스 플레그마리아|609380|C9C894|B18C73|매달린 긴 줄기에 작은 좁은 잎들이 촘촘히 돌려붙는 가지
myrmecodia_tuberosa|미르메코디아 투베로사|AD7862|698E79|C7B18A|가시와 입구 구멍이 있는 큰 부푼 개미집 줄기 및 짧은 잎 가지
hydnophytum_formicarum|히드노피툼 포르미카룸|C19A70|5F9C7B|DAC39B|매끈한 둥근 개미집 줄기의 열린 내부 방과 여러 굵은 가지
dischidia_major|디스키디아 마요르|B0B95E|D7C894|709C8C|작은 잎이 달린 덩굴과 부푼 주머니잎 안쪽으로 뻗는 뿌리
marcgravia_umbellata|마르크그라비아 움벨라타|36856F|B56973|C7A67D|나무를 타고 붙는 둥근 어린 잎과 방사형으로 달린 주머니 모양 꿀샘
rhaphidophora_cryptantha|라피도포라 크립탄타|388D87|BCC9A0|A48267|목질 지지면에 바짝 겹쳐 붙는 타원 잎 두 줄과 흰 잎맥
scindapsus_pictus|스킨답서스 픽투스|8BACB4|CCD4BD|9E806A|굽은 덩굴의 두꺼운 은빛 심장 잎과 짧은 기근 마디
aechmea_fasciata|에크메아 파시아타|A1A5BB|C986A4|B4A66D|회청색 띠무늬 넓은 잎이 만든 물저장 탱크와 분홍 가시 포엽
neoregelia_ampullacea|네오레겔리아 암풀라케아|A78C56|BC5269|DAC991|작은 병 모양 탱크들이 짧은 기는 줄기로 연결된 군락
billbergia_nutans|빌베르기아 누탄스|438C91|D16F91|DBBF6D|매우 가는 길쭉한 잎통과 옆으로 늘어진 분홍 포엽 꽃대
 catopsis_berteroniana|카톱시스 베르테로니아나|CBD198|E9D9AD|799D8F|왁스 가루가 덮인 창백한 잎과 넓고 얕은 물저장 깔때기
 brocchinia_reducta|브로키니아 레둑타|A8B66A|DCD5A1|8C9B7D|거의 평행하게 선 세 장의 긴 잎이 만든 높은 관 모양 탱크
 hymenophyllum_tunbrigense|필미고사리|5C968B|BDD0BB|9D7A68|매우 얇고 반투명한 작은 갈래 잎들이 모인 이끼 같은 착생 군락
 lepismium_cruciforme|레피스미움 크루키포르메|A66C85|6C9F83|C8A47A|모서리가 굵고 삼각 단면인 긴 분절 줄기가 십자 모양으로 뻗음
 hatiora_salicornioides|하티오라 살리코르니오이데스|7DA05A|CFBC77|9E7C65|작은 병 모양 마디들이 가지 끝마다 연속으로 갈라진 선인장
 schlumbergera_truncata|게발선인장|589880|C5678D|D6BA8C|납작하고 끝이 톱니진 마디들이 연속으로 이어진 늘어진 줄기
 peperomia_prostrata|페페로미아 프로스트라타|7DA57D|C9CE96|A08069|아주 가는 포복줄기의 둥근 작은 잎과 거북등처럼 갈라진 맥
 clusia_rosea|클루시아 로세아|598E6B|D7BB94|AB8070|굵은 가죽질 잎과 나무를 감싸며 아래로 내리는 굵은 기근
'''
_PARASITES='''
hydnora_africana|히드노라 아프리카나|A65B51|D7A982|8D7760|땅속 혹진 줄기와 세 갈래 두꺼운 턱 및 입 안쪽의 강한 털
prosopanche_americana|프로소판케 아메리카나|BC9A73|E2D0A1|8D725F|땅속 갈라진 줄기 위 세 장의 긴 살색 꽃덮이와 깊은 꽃통
cynomorium_coccineum|시노모리움 코키네움|9D3D59|C98B82|8F785D|뿌리에서 솟은 짙은 적갈색 곤봉과 조밀한 미세 꽃 표면
balanophora_fungosa|발라노포라 풍고사|B7854D|DDC48C|A35D70|혹진 덩이 위 여러 가는 줄기 끝 둥근 황갈색 꽃머리
thonningia_sanguinea|토닝기아 상귀네아|B73F59|E28A87|8F725D|나무뿌리의 덩이에서 밀려 나온 진홍색 비늘 포엽 머리 군집
lophophytum_mirabile|로포피툼 미라빌레|9D704A|C6A16B|8B6574|큰 혹진 지하 덩이 위 파인애플처럼 조밀한 길쭉한 꽃이삭
helosis_cayennensis|헬로시스 카예넨시스|B5A078|E1D4B2|92745C|가는 무엽 줄기 끝 타원 머리와 촘촘한 연한 꽃 실
scybalium_fungiforme|스키발리움 풍기포르메|AD5E76|DAADB4|8C735F|낮게 퍼진 기생 덩이 위 넓고 납작한 버섯 모양 꽃머리
langsdorffia_hypogaea|랑스도르피아 히포가이아|BD4C51|DEAA60|92765E|지하 갈래 줄기에서 솟은 붉은 비늘 줄기와 노란 꽃 표면
 dactylanthus_taylorii|닥틸란투스 타일로리|9E8063|D0B792|8B6C58|나무장미처럼 방사상 골이 생긴 숙주뿌리 위 낮은 둥근 꽃머리
 mitrastemon_yamamotoi|미트라스테몬 야마모토이|B4A45E|E6D293|8A735A|나무뿌리에서 바로 솟은 짧은 잔 모양 몸체와 중앙 기둥
 pilostyles_thurberi|필로스틸레스 투르베리|B3516C|E1B6BB|93745B|목질 숙주 줄기 껍질에 직접 점점이 붙은 작은 붉은 별꽃
 apodanthes_caseariae|아포단테스 카세아리아이|D9C79F|EFE2BF|886D5D|숙주 가지 껍질의 틈을 뚫고 나온 작은 창백한 통꽃
 sapria_himalayana|사프리아 히말라야나|BB4258|E4B65B|8B705B|숙주덩굴 뿌리 위 열 장의 두꺼운 붉은 꽃덮이와 노란 점
 rhizanthes_lowii|리잔테스 로위이|D3B99F|9B5F57|88725F|중앙 꽃통에서 매우 길고 가는 열여섯 갈래 꽃덮이가 퍼지는 형태
 cytinus_hypocistis|시티누스 히포키스티스|C76A4A|E7CC62|8D765E|숙주뿌리 위 붉은 포엽 안에 모인 낮고 살진 노란 꽃
 bdallophytum_americanum|브달로피툼 아메리카눔|C38A9E|E6C2C8|8D755E|잎 없이 선 긴 창백한 꽃대에 붙은 작은 분홍 꽃 다발
 lennoa_madreporoides|렌노아 마드레포로이데스|A77A9E|D3ADC8|937660|짧게 갈라진 살진 줄기와 빽빽한 보라색 작은 관꽃 머리
 pholisma_sonorae|폴리스마 소노라이|B69B73|B59ABB|92765F|모래 속 큰 지하 덩이와 납작한 우산 모양의 작은 연보라 꽃머리
 orobanche_rapum_genistae|오로반케 라품 게니스테|A27961|D8BD9A|947C6A|갈색 무엽 줄기의 비늘과 한쪽으로 굽은 여러 통꽃
 cistanche_tubulosa|시스탄케 투불로사|C5A35B|A2749A|92765B|두꺼운 노란 비늘 줄기 위 빽빽한 연보라 관꽃 기둥
 boschniakia_rossica|곱새더부살이|9B605C|CB9E8D|8E765F|짧고 굵은 적갈색 이삭과 겹치는 넓은 비늘 및 작은 꽃입
 conopholis_americana|코노폴리스 아메리카나|AE8752|DBBC8A|89745F|여러 곧은 황갈색 솔방울형 무엽 이삭과 촘촘한 삼각 비늘
 epifagus_virginiana|에피파구스 비르기니아나|9D7B67|D0AE9B|86705C|가늘고 거듭 갈라진 갈색 가지의 마디마다 작은 잔과 통꽃
 lathraea_squamaria|라트라이아 스콰마리아|C78EAB|E8C9D6|957861|땅속 흰 비늘덩이에서 나와 한쪽으로 휘어 늘어진 분홍 관꽃
 striga_hermonthica|스트리가 헤르몬티카|6E9675|BD7FA6|B19571|가는 녹색 줄기와 좁은 마주난 잎 및 큰 분홍 다섯 갈래 꽃
 cuscuta_campestris|미국실새삼|D4A14D|E7C88E|6E9777|숙주 줄기를 빽빽하게 감아 오르는 노란 실 같은 무엽 덩굴
 viscum_album|겨우살이|759A63|E7DFC1|A18467|두 갈래씩 갈라지는 초록 가지의 두꺼운 마주난 잎과 흰 열매
 nuytsia_floribunda|누이치아 플로리분다|71955E|E09735|A58163|굵게 갈라진 작은 나무의 긴 잎과 끝마다 핀 주황 꽃 다발 및 흡기뿌리
 arceuthobium_pusillum|아르케우토비움 푸실룸|B89B60|D5BD88|6D917C|숙주 가지 한쪽에서 무더기로 돋은 매우 짧은 마디형 무엽 가지
 santalum_album|백단향나무|5D946F|D3C18E|A48365|마주난 둥근 잎의 작은 나무와 다른 뿌리에 접속한 지하 흡기
'''
_HALOPHYTES='''
salicornia_europaea|퉁퉁마디|B35F72|CEAA88|7D9C82|잎 없이 통통한 마디가 Y자로 갈라진 붉은 줄기와 얕은 뿌리
suaeda_maritima|갯나문재|73956D|C69D84|A58269|살진 좁은 잎들이 번갈아 달린 퍼지는 염생 관목
soda_inermis|아그레티|7C9C58|C7C57D|9E7E65|밑동에서 다발로 뻗는 살진 가는 바늘 잎과 굵은 붉은 기부
batis_maritima|바티스 마리티마|75A382|C8D69A|A58268|마주난 짧고 굵은 원통 잎들이 교차하는 낮은 가지
sesuvium_portulacastrum|해안쇠비름|84A668|D27E96|B59975|붉은 포복줄기의 마디마다 붙은 두꺼운 주걱 잎과 작은 분홍 꽃
halimione_portulacoides|할리미오네 포르툴라코이데스|B2BDB0|DDD8B4|9C7D66|은빛 비늘을 덮은 작은 타원 잎과 낮게 뻗는 목질 가지
atriplex_halimus|아트리플렉스 할리무스|92ADB7|D0D3B9|9C7D66|넓은 은회색 마름모 잎과 위쪽으로 갈라지는 큰 관목
limonium_vulgare|리모니움 불가레|6C9278|B888B2|AF8C6D|바닥의 가죽질 로제트 위 성긴 보라 꽃구름 가지
armeria_maritima|아르메리아 마리티마|709C7D|CA8DAA|B09376|작은 바늘 잎 쿠션에서 가는 꽃대 끝 둥근 분홍 머리가 솟음
plantago_maritima|갯질경이|7A9A6B|D0B57C|A38469|뿌리의 가는 살진 잎 다발과 길고 조밀한 원통 꽃이삭
triglochin_maritima|갯지채|68998A|B9BF75|B09673|좁은 칼잎 사이 긴 꽃대에 여섯 갈래 열매가 성기게 붙음
sporobolus_alterniflorus|갯줄풀|93A76E|D4BB8A|A88268|긴 포복뿌리와 굵은 곧은 줄기 옆으로 붙은 한쪽 방향 꽃이삭
 distichlis_spicata|디스티클리스 스피카타|879F65|C9BE8D|A78068|길게 가는 땅속줄기와 두 줄로 촘촘히 교대한 뻣뻣한 잎
juncus_gerardii|염습지골풀|718F9B|AA7E69|B49C77|가늘고 둥근 줄기가 모인 포기와 끝에서 갈라진 작은 갈색 꽃차례
 bolboschoenus_maritimus|매자기|7E9E72|B38B61|C2A27E|땅속 덩이줄기와 세모진 줄기 끝 큰 갈색 이삭 뭉치
schoenoplectus_americanus|스코이노플렉투스 아메리카누스|3F8C85|C1B087|A17F65|굵고 삼각형인 긴 무엽 줄기 한쪽에서 붙는 작은 이삭 다발
phragmites_australis|갈대|C5A65E|C9A78C|A48165|마디가 있는 긴 줄기와 넓게 펼친 잎 및 큰 깃털 이삭
 tamarix_gallica|타마릭스 갈리카|7A9B86|C88EAA|A17E68|미세한 비늘 잎을 가진 성긴 목질 가지 끝의 분홍 꽃 꼬리
 nitraria_retusa|니트라리아 레투사|7E9B7D|D5BC8E|A58265|가시 달린 가지에 모인 작은 살진 주걱 잎과 얕게 퍼진 뿌리
 frankenia_laevis|프랑케니아 라이비스|729A80|D19AAA|AE9272|바닥을 기는 작은 가지 위 뒤로 말린 잎과 작은 분홍 별꽃
 crithmum_maritimum|록샘파이어|93AA6A|D8CE92|A38469|굵고 살진 갈래 잎과 낮고 넓은 연두색 겹산형 꽃차례
 cakile_maritima|갯무아재비|759C7D|D1A5BD|B59876|두껍게 갈라진 잎과 두 부분으로 부푼 긴 뿔 모양 열매
 crambe_maritima|씨케일|7D9E9C|D9D8BD|A4886F|두껍고 청회색인 큰 물결 잎과 땅속 굵은 뿌리
 euphorbia_paralias|해안대극|8BA65E|CFD187|AC8269|곧은 줄기를 촘촘히 감싼 잎과 꼭대기의 노란 잔 모양 가지
 spergularia_marina|갯개미자리|92A475|D4A0B3|B79976|낮게 퍼진 가는 마디줄기와 바늘 잎 및 작은 다섯 갈래 꽃
 lepidium_latifolium|큰다닥냉이|809E74|D6DCC2|AF9071|넓은 밑잎과 높이 갈라지는 잔가지 끝 흰 꽃 무리
 cochlearia_danica|코클레아리아 다니카|679C83|E4DCC6|B28F72|두꺼운 하트 잎의 낮은 로제트와 짧은 흰 꽃대
 lysimachia_maritima|갯봄맞이|779C76|D1A6B6|B39472|작은 줄기에 마주난 살진 잎과 잎겨드랑이에 직접 붙은 분홍 꽃
 honckenya_peploides|갯별꽃|8EAA6A|E1D7B7|AC8B6E|모래 위를 기는 굵은 줄기의 네 방향 살진 잎과 끝의 흰 꽃
 rhizophora_mangle|붉은맹그로브|588E74|C9A173|A17961|몸통을 받치는 여러 큰 지주뿌리와 긴 매달린 태생 종자
 avicennia_marina|회색맹그로브|82A59D|D0CBB2|9A7B67|은회색 작은 나무 주위로 수많은 짧은 호흡뿌리가 솟은 구조
'''
TABLES=[('botanical_b07_freshwater','담수 수생식물의 생활형',_AQUATIC),('botanical_b07_epiphytes','나무 위 착생식물',_EPIPHYTES),('botanical_b07_parasites','숙주와 이어진 기생식물',_PARASITES),('botanical_b07_halophytes','해안의 염생 관속식물',_HALOPHYTES)]
DATA={};GROUPS={};THEMES={}
for gid,title,table in TABLES:
 rows=[r.strip().split('|') for r in table.strip().splitlines()];GROUPS[gid]=[r[0] for r in rows]
 for k,n,a,i,c,note in rows:DATA[k]=(n,a,i,c,note);THEMES[k]=title
SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_b07_'+k,'#'+a,1,1,30,30,note) for k,(n,a,i,c,note) in DATA.items()})
COLORS=MappingProxyType({k:'#'+v[1] for k,v in DATA.items()});SUBJECT_THEMES=MappingProxyType(THEMES);EVENT_KINDS=MappingProxyType({})
def C(h):return tuple((int(h[j:j+2],16)/255)**2.2 for j in (0,2,4))
W=C('E4D3AC');D=C('594B45');G=C('658E74')
def place(b,q,pos=(0,0,0),rot=(0,0,0),sc=1):b.parts+=_copy_pose(q.finish(),rot,(sc,sc,sc),pos)
def blade(b,p,end,w,c,vein=None,lobes=0,curl=2):
 p=np.array(p,float);v=np.array(end,float)-p;side=np.cross(v,(0,1,0))
 if np.linalg.norm(side)<.001:side=np.array((1.,0,0))
 side/=np.linalg.norm(side);vs=[];cent=[]
 for j,t in enumerate(np.linspace(0,1,35)):
  mid=p+v*t+np.array((0,curl*math.sin(t*math.pi),0));ww=w*math.sin(math.pi*t)**.65*(1 if not lobes else .45+.55*(.5+.5*math.cos(t*math.tau*lobes)))
  vs.extend([tuple(mid-side*ww),tuple(mid+np.array((0,.4,0))),tuple(mid+side*ww)]);cent.append(tuple(mid+np.array((0,.5,0))))
 ix=[]
 for j in range(34):q=j*3;ix += [q,q+1,q+3,q+1,q+4,q+3,q+1,q+2,q+4,q+2,q+5,q+4]
 b.mesh(vs,ix,c)
 if vein is not None:b.tube(cent,.16,vein)
def roots(b,p,c,n=8,length=17,spread=8):
 for j in range(n):
  t=j*2.4;r=spread*(.4+.6*(j+.5)/n);b.tube([p,(p[0]+r*.3*math.cos(t),p[1]-length*.4,p[2]+r*.3*math.sin(t)),(p[0]+r*math.cos(t),p[1]-length,p[2]+r*math.sin(t))],.2,c)
def pad(b,p,r,c,notch=.22,thick=.3):
 pts=[p]+[(p[0]+r*math.cos(t),p[1]+thick*math.sin(t*2),p[2]+r*.85*math.sin(t)) for t in np.linspace(notch,math.tau-notch,60)]
 b.mesh(pts,[v for j in range(1,60) for v in (0,j,j+1)],c)
def bloom(b,p,n,r,c,center=W):
 for j in range(n):
  t=j*math.tau/n;blade(b,p,(p[0]+r*math.cos(t),p[1]+r*.15,p[2]+r*math.sin(t)),r*.33,c,curl=r*.1)
 b.ball((p[0],p[1]+.4,p[2]),(r*.18,.5,r*.18),center)
def stalk(b,p,end,c,r=.5):b.tube([p,((p[0]+end[0])*.5,(p[1]+end[1])*.5+1,(p[2]+end[2])*.5),end],r,c)
def hostroot(b,c,p=(-23,-18,-5),end=(23,-15,5),n=4):
 b.tube([p,(-10,-18,-1),(5,-16,3),end],2.1,c)
 for j in range(n):b.tube([(-16+j*10,-17,j-2),(-14+j*9,-20,8),(-19+j*10,-22,16)],.6,c)
def branch(b,c,pos=(0,0,0),angle=0,scale=1):
 q=_Builder(c);q.tube([(-21,-17,0),(-7,-4,0),(11,10,0),(23,19,0)],2.3,c);q.tube([(-6,-3,0),(-7,8,1),(-14,17,1)],1,c);place(b,q,pos,(0,0,angle),scale)
def leaves_on_stem(b,p,end,n,c,stem,leaflen=10,width=3,opposite=True):
 stalk(b,p,end,stem,.5)
 for j in range(n):
  t=(j+1)/(n+1);q=np.array(p)*(1-t)+np.array(end)*t
  for side in (-1,1) if opposite else [(-1)**j]:blade(b,q,(q[0]+side*leaflen,q[1]+leaflen*.35,q[2]+(-1)**j*3),width,c,stem,curl=2)
def frond(b,p,end,n,c,vein,width=6):
 stalk(b,p,end,vein,.35)
 p=np.array(p,float);v=np.array(end)-p
 for j in range(n):
  t=(j+1)/(n+1);q=p+v*t;rr=width*math.sin(t*math.pi)**.6
  for side in (-1,1):blade(b,q,(q[0]+side*rr,q[1]+2,q[2]+4),rr*.32,c,vein,curl=1)
def root_crown(b,c,n=8):roots(b,(0,-9,0),c,n,15,11)
def hair(b,p,sc,c,n=40):
 for j in range(n):
  t=j*2.4;u=(j+.5)/n;v=1-2*u;r=math.sqrt(1-v*v);x=p[0]+sc[0]*r*math.cos(t);y=p[1]+sc[1]*v;z=p[2]+sc[2]*r*math.sin(t);b.tube([(x,y,z),(x+1.3*r*math.cos(t),y+1.5*v,z+1.3*r*math.sin(t))],.12,c)
def _aquatic(b,k,a,i,c):
 if k=='riccia_fluitans':
  def fork(p,t,length,depth):
   end=(p[0]+length*math.cos(t),p[1]+.5,p[2]+length*math.sin(t));blade(b,p,end,1.1,a,i,curl=.3)
   if depth:
    for off in (-.5,.5):fork(end,t+off,length*.72,depth-1)
  for j in range(5):fork((-10+j*5,-2,(-1)**j*8),j*1.3,9,3)
 elif k=='pistia_stratiotes':
  for j in range(11):
   t=j*2.4;r=15+j%3*3;end=(r*math.cos(t),6+j%3*2,r*math.sin(t));blade(b,(0,0,0),end,6,a,i,curl=7)
   for off in (-2,2):b.tube([(off*.3,1,0),(end[0]*.6+off,8,end[2]*.6),(end[0],end[1],end[2])],.18,i)
  roots(b,(0,-1,0),c,18,26,10)
 elif k=='pontederia_crassipes':
  for j in range(6):
   t=j*math.tau/6;x=12*math.cos(t);z=12*math.sin(t);b.ball((x*.6,1,z*.6),(3.5,6,3.5),a);stalk(b,(x*.6,5,z*.6),(x,12,z),i,.5);blade(b,(x,10,z),(x*1.5,14,z*1.5),6,a,i,curl=3)
  stalk(b,(0,0,0),(0,28,-3),a,.5)
  for j in range(8):bloom(b,(3*math.cos(j),15+j*1.5,-3+3*math.sin(j)),6,3.6,i,YELLOW)
  roots(b,(0,-4,0),c,15,24,10)
 elif k=='pontederia_cordata':
  root_crown(b,c,9)
  for j,(x,z,y) in enumerate([(-19,0,8),(16,7,13),(-6,-12,20)]):
   stalk(b,(0,-8,0),(x,y,z),a,.6);blade(b,(x*.65,y-4,z*.65),(x*1.25,y+9,z*1.25),8,a,i,curl=4)
  stalk(b,(0,-8,0),(4,29,-3),a,.7)
  for j in range(24):t=j*2.4;b.ball((4+2*math.cos(t),13+j*.65,-3+2*math.sin(t)),(1.3,.8,1.5),i)
 elif k=='hydrocharis_dubia':
  for j in range(5):
   x=16*math.cos(j*2.4);z=12*math.sin(j*2.4);stalk(b,(0,-3,0),(x,1,z),c,.3);b.ball((x,-.5,z),(7,1.5,6),i);pad(b,(x,1,z),8,a,.35)
  roots(b,(0,-3,0),c,9,18,8);bloom(b,(4,4,6),3,5,W,YELLOW)
 elif k=='limnobium_laevigatum':
  for j in range(4):
   x=(-1)**j*(7+j*2);z=-10+j*7;b.ball((x,0,z),(8,2,7),i);pad(b,(x,2,z),8,a,.05)
   b.tube([(x,-1,z),(x-2,-15,z+2),(x+2,-32,z+4)],.3,c)
   for n in range(4):b.tube([(x,-9-n*4,z+2),(x+(-1)**n*5,-12-n*4,z+4)],.12,c)
  b.tube([(-12,0,-9),(10,0,11)],.4,c)
 elif k=='stratiotes_aloides':
  for j in range(15):
   t=j*2.4;end=(22*math.cos(t),3+j%4*5,22*math.sin(t));blade(b,(0,-4,0),end,2,a,i,curl=4)
   for n in range(1,7):
    u=n/8;x=end[0]*u;y=-4*(1-u)+end[1]*u+4*math.sin(math.pi*u);z=end[2]*u;b.tube([(x,y,z),(x+(-1)**n*1.2,y+1,z)],.12,W)
  roots(b,(0,-5,0),c,9,19,9)
 elif k=='lemna_minor':
  for j in range(9):
   x=-16+j%3*15;z=-12+j//3*12;b.ball((x,0,z),(4,.7,5),a);b.ball((x+4,.4,z+3),(2.6,.5,3),i);b.tube([(x,-1,z),(x+1,-14-j%3*2,z+2)],.16,c)
 elif k=='spirodela_polyrhiza':
  for j in range(5):
   t=j*2.4;x=15*math.cos(t);z=10*math.sin(t);b.ball((x,-.8,z),(7,.7,6),i);pad(b,(x,.2,z),7,a,.04);roots(b,(x,-1,z),c,7,13+j%2*5,4)
 elif k=='wolffia_arrhiza':
  for j in range(45):
   t=j*2.4;r=22*math.sqrt((j+.5)/45);b.ball((r*math.cos(t),j%3*.2,r*.7*math.sin(t)),(1.7,1.2,2.3),a if j%4 else i)
 elif k=='azolla_filiculoides':
  for j in range(7):
   x=-18+j*6;stalk(b,(x,0,-16),(x,0,17-abs(j-3)*4),c,.25)
   for n in range(8-abs(j-3)):
    for side in (-1,1):b.ball((x+side*2,1,-12+n*4),(2,1,3),a if n%3 else i)
   roots(b,(x,-1,-5),c,2,8,2)
 elif k=='salvinia_natans':
  for j in range(6):
   z=-20+j*8;stalk(b,(0,0,z),(0,0,z+8),c,.25)
   for side in (-1,1):b.ball((side*5,.2,z),(4,1,5),a);hair(b,(side*5,.2,z),(4,1,5),i,17)
   for n in range(5):b.tube([(0,-1,z),((-2+n),-8,z+3),((-4+n*2),-15,z+4)],.15,c)
 elif k=='marsilea_quadrifolia':
  b.tube([(-21,-14,0),(22,-14,0)],.6,c)
  for j in range(4):
   x=-18+j*12;stalk(b,(x,-14,0),(x,7+j%2*6,0),a,.3);roots(b,(x,-14,0),c,3,8,4)
   for n in range(4):t=n*math.pi/2+math.pi/4;blade(b,(x,7+j%2*6,0),(x+8*math.cos(t),8+j%2*6,8*math.sin(t)),3.5,a,i,curl=.3)
 elif k=='nymphaea_alba':
  b.tube([(-17,-19,0),(15,-18,0)],2.5,c);roots(b,(0,-19,0),c,6,7,10)
  for x,z in [(-17,-4),(14,-8),(6,13)]:stalk(b,(0,-18,0),(x,2,z),c,.35);pad(b,(x,2,z),11,a,.35)
  stalk(b,(0,-18,0),(0,7,0),a,.45)
  for r,n in [(10,10),(7,8),(4.5,6)]:
   for j in range(n):t=j*math.tau/n;blade(b,(0,7,0),(r*math.cos(t),9+(10-r)*.4,r*math.sin(t)),r*.24,i,curl=3)
  b.ball((0,11,0),(2,1.5,2),YELLOW)
 elif k=='victoria_amazonica':
  pad(b,(0,2,0),25,a,.025)
  b.tube([(25*math.cos(t),5,21.25*math.sin(t)) for t in np.linspace(0,math.tau,100)],.8,i,True)
  for j in range(16):
   t=j*math.tau/16;b.tube([(0,1,0),(24*math.cos(t),1,20*math.sin(t))],.3,i)
  for rr in (9,16,22):b.tube([(rr*math.cos(t),1,rr*.85*math.sin(t)) for t in np.linspace(0,math.tau,70)],.18,i,True)
  stalk(b,(0,0,0),(10,-26,2),c,.65);roots(b,(10,-26,2),c,4,6,6)
 elif k=='nuphar_lutea':
  b.tube([(-20,-20,0),(-7,-19,2),(15,-17,0)],2.3,c)
  for j in range(3):
   x=-17+j*17;stalk(b,(0,-18,0),(x,1,(-1)**j*9),a,.4);pad(b,(x,1,(-1)**j*9),11,a,.15)
  stalk(b,(0,-18,0),(3,12,0),a,.5);b.profile([(0,0),(3,0),(6,3),(6,7),(4,7),(4,3),(0,3)],(3,10,0),i);roots(b,(0,-19,0),c,8,8,9)
 elif k=='nymphoides_peltata':
  for j in range(7):
   t=j*2.4;x=19*math.cos(t);z=13*math.sin(t);stalk(b,(0,-7,0),(x,1,z),c,.2);pad(b,(x,1,z),6,a,.4)
  for x,z in [(-8,5),(10,-3)]:
   stalk(b,(0,-7,0),(x,6,z),a,.25);bloom(b,(x,6,z),5,5.5,i,W)
   for n in range(30):t=n*math.tau/30;b.tube([(x+4.7*math.cos(t),6.5,z+4.7*math.sin(t)),(x+5.5*math.cos(t),6.9,z+5.5*math.sin(t))],.1,W)
  roots(b,(0,-7,0),c,7,12,9)
 elif k=='aponogeton_madagascariensis':
  root_crown(b,c,7)
  for j,(x,y,z) in enumerate([(-23,9,0),(0,26,-3),(22,15,8),(-8,11,23)]):
   # Real leaf holes: only a lattice of longitudinal and transverse veins.
   q=_Builder(a)
   for off in np.linspace(-1,1,7):q.tube([(off*5*math.sin(t*math.pi),t*31,2*math.sin(t*math.pi)) for t in np.linspace(0,1,45)],.19,a)
   for t in np.linspace(.08,.94,15):q.tube([(-5*math.sin(t*math.pi),t*31,2*math.sin(t*math.pi)),(5*math.sin(t*math.pi),t*31,2*math.sin(t*math.pi))],.17,i)
   place(b,q,(0,-8,0),(0,math.atan2(z,x),-.7 if x<0 else .7 if x>5 else 0),.9)
 elif k=='vallisneria_spiralis':
  for j in range(9):
   q=_Builder(a);pts=[]
   for t in np.linspace(0,1,50):mid=(2*math.sin(t*6+j),-8+t*42,2*math.cos(t*5+j));pts.extend([(mid[0]-1,mid[1],mid[2]),(mid[0]+1,mid[1],mid[2])])
   ix=[v for n in range(49) for v in (n*2,n*2+1,n*2+2,n*2+1,n*2+3,n*2+2)];q.mesh(pts,ix,a);place(b,q,((j-4)*2,-5,0),(0,j*.7,(j-4)*.07))
  b.tube([(6+4*math.cos(t),-10+t*2.5,4*math.sin(t)) for t in np.linspace(0,math.pi*5,100)],.22,i);roots(b,(0,-14,0),c,9,12,7)
 elif k=='elodea_canadensis':
  for side in (-1,1):
   p=(side*5,-19,0);end=(side*13,24,side*4);stalk(b,p,end,c,.45)
   for j in range(10):
    y=-15+j*4;x=side*(5+j*.8)
    for n in range(3):t=n*math.tau/3+j*.15;blade(b,(x,y,side*2),(x+6*math.cos(t),y+2,side*2+6*math.sin(t)),1.3,a,i,curl=.5)
  roots(b,(0,-20,0),c,5,8,8)
 elif k=='ceratophyllum_demersum':
  stalk(b,(-15,-24,0),(12,25,0),c,.45)
  for j in range(11):
   y=-20+j*4;x=-13+j*2.4
   for n in range(6):
    t=n*math.tau/6;ex=x+8*math.cos(t);ez=8*math.sin(t);b.tube([(x,y,0),(ex,y+3,ez)],.18,a)
    for off in (-.4,.4):b.tube([(x+4*math.cos(t),y+1.5,4*math.sin(t)),(x+10*math.cos(t+off),y+4,10*math.sin(t+off))],.15,i)
 elif k=='myriophyllum_spicatum':
  stalk(b,(0,-24,0),(2,25,0),i,.4)
  for j in range(7):
   for n in range(4):
    q=_Builder(a);frond(q,(0,0,0),(0,0,12),8,a,c,4);place(b,q,(j*.3,-19+j*6,0),(0,n*math.pi/2,.1))
  roots(b,(0,-24,0),c,4,6,6)
 elif k=='cabomba_caroliniana':
  stalk(b,(0,-24,0),(0,25,0),c,.35)
  for j in range(6):
   y=-20+j*8
   for side in (-1,1):
    for n in range(13):t=-1.2+n*.2;b.tube([(0,y,0),(side*(4+5*math.cos(t)),y+5*math.sin(t),6*math.sin(t))],.16,a)
  roots(b,(0,-24,0),c,5,6,7)
 elif k=='ludwigia_sedoides':
  for j in range(16):
   t=j*math.tau/16;r=15+(j%2)*4;pts=[(r*.4*math.cos(t),1,r*.4*math.sin(t)),(r*math.cos(t-.14),1,r*math.sin(t-.14)),((r+5)*math.cos(t),1,(r+5)*math.sin(t)),(r*math.cos(t+.14),1,r*math.sin(t+.14))];b.mesh(pts,[0,1,2,0,2,3],a if j%3 else i)
  stalk(b,(0,0,0),(7,-23,0),c,.5);roots(b,(7,-23,0),c,6,8,7)
 elif k=='ludwigia_repens':
  for j in range(3):leaves_on_stem(b,(-12+j*12,-19,0),(-15+j*15,23-j*3,(-1)**j*5),7,a,i,7,2.7);roots(b,(-12+j*12,-19,0),c,3,9,5)
 elif k=='rotala_rotundifolia':
  for j in range(5):
   x=-12+j*6;stalk(b,(x,-21,0),(x+3,25-abs(j-2)*3,3),a,.3)
   for n in range(13):
    y=-17+n*3
    for side in (-1,1):blade(b,(x,y,0),(x+side*4,y+2,side*2),.8,i,a,curl=.5)
  roots(b,(0,-21,0),c,7,8,8)
 elif k=='hygrophila_difformis':
  root_crown(b,c,10)
  for j in range(7):
   t=j*2.4;blade(b,(0,-7,0),(21*math.cos(t),7+j%3*7,19*math.sin(t)),6,a,i,lobes=8,curl=3)
  stalk(b,(0,-8,0),(1,25,0),a,.6);blade(b,(1,13,0),(-13,27,3),5,a,i,lobes=7)
 elif k=='ottelia_alismoides':
  root_crown(b,c,11)
  for j in range(7):
   t=j*2.4;blade(b,(0,-9,0),(18*math.cos(t),9+j%3*4,18*math.sin(t)),7,a,i,lobes=3,curl=4)
  stalk(b,(0,-8,0),(3,25,0),a,.5);bloom(b,(3,25,0),3,7,i,YELLOW)
 elif k=='sagittaria_sagittifolia':
  root_crown(b,c,8)
  for j,(x,y,z) in enumerate([(-17,14,0),(18,20,5),(-5,25,-11)]):
   stalk(b,(0,-8,0),(x*.7,y-9,z),a,.5);b.mesh([(x,y,z),(x-8,y-15,z),(x,y-10,z+.5),(x+8,y-15,z)],[0,1,2,0,2,3],a);b.tube([(x,y-10,z+.6),(x,y,z)],.25,i)
  stalk(b,(0,-9,0),(0,27,10),a,.45)
  for y in (9,17,25):
   for n in range(3):t=n*math.tau/3;bloom(b,(5*math.cos(t),y,10+5*math.sin(t)),3,2.3,W,YELLOW)
 elif k=='alisma_plantago_aquatica':
  root_crown(b,c,7)
  for j in range(6):t=j*2.4;blade(b,(0,-9,0),(17*math.cos(t),4+j%2*4,17*math.sin(t)),4.5,a,c,curl=4)
  stalk(b,(0,-9,0),(0,27,0),a,.4)
  for y,r in [(6,17),(15,12),(23,7)]:
   for n in range(3):
    t=n*math.tau/3;end=(r*math.cos(t),y+4,r*math.sin(t));stalk(b,(0,y,0),end,a,.22)
    for off in (-3,3):stalk(b,end,(end[0]+off,end[1]+4,end[2]),a,.15);bloom(b,(end[0]+off,end[1]+4,end[2]),3,1.5,i)
 elif k=='hydrocleys_nymphoides':
  for j in range(4):
   t=j*2.4;x=17*math.cos(t);z=13*math.sin(t);stalk(b,(0,-16,0),(x,1,z),c,.4);pad(b,(x,1,z),8,a,.05)
  stalk(b,(0,-16,0),(1,12,0),a,.45);bloom(b,(1,12,0),3,11,i,D);roots(b,(0,-16,0),c,7,11,9)
YELLOW=C('DFC14F')
def _epiphyte(b,k,a,i,c):
 if k=='asplenium_nidus':
  b.ball((0,-9,0),(7,5,7),c)
  for j in range(13):
   t=j*2.4;blade(b,(0,-6,0),(21*math.cos(t),5+j%4*5,21*math.sin(t)),4,a,i,curl=10)
  roots(b,(0,-10,0),c,10,10,14)
 elif k=='davallia_fejeensis':
  for j in range(4):
   p=(-17+j*11,-10,(-1)**j*4);b.tube([p,(p[0]+5,-8,p[2]+9),(p[0]+9,-11,p[2]+16)],1.6,c);hair(b,p,(4,2,5),i,28)
   for n in range(2):frond(b,p,(p[0]+(-1)**n*8,20-n*5,p[2]-3),10,a,c,8)
 elif k=='phlebodium_aureum':
  b.tube([(-19,-14,0),(0,-11,0),(20,-14,0)],1.8,c);hair(b,(0,-12,0),(17,2,2),i,50)
  for j in range(5):
   t=j*2.4;blade(b,(0,-10,0),(24*math.cos(t),15+j%2*7,18*math.sin(t)),7,a,i,lobes=6,curl=3)
 elif k=='microsorum_diversifolium':
  b.tube([(-21,-13,0),(0,-10,2),(20,-12,0)],.9,c)
  for j in range(5):
   x=-17+j*8;end=(x+(-1)**j*7,16+j%2*9,(-1)**j*8);stalk(b,(x,-11,0),(x,3,0),c,.35)
   for n in range(3 if j%2 else 5):blade(b,(x,3,0),(end[0]+(n-2)*4,end[1]-abs(n-2)*3,end[2]),2,a,i,curl=2)
 elif k=='lecanopteris_carnosa':
  # Ant rhizome is a thick hollow branching organ, not a host-tree trunk.
  for j in range(4):
   x=-17+j*11;b.ball((x,-10,j%2*4),(7,4,6),c);b.ball((x,-8,5+j%2*4),(1.5,1,1),D);frond(b,(x,-6,j%2*4),(x+(-1)**j*8,22,j%2*7),7,a,i,5)
 elif k=='aglaomorpha_coronans':
  for j in range(4):
   t=j*math.pi/2;blade(b,(0,-12,0),(12*math.cos(t),-3,12*math.sin(t)),7,c,W,lobes=3,curl=5)
  for j in range(5):frond(b,(0,-8,0),(-20+j*10,29-abs(j-2)*4,(-1)**j*5),13,a,i,8)
  roots(b,(0,-14,0),c,6,10,9)
 elif k=='drynaria_quercifolia':
  for j in range(5):
   t=j*2.4;blade(b,(0,-8,0),(17*math.cos(t),5,17*math.sin(t)),10,a,W,lobes=4,curl=4)
  for j in range(3):frond(b,(0,-6,0),(-15+j*15,29,j*3-3),11,i,c,8)
  b.tube([(-15,-13,0),(15,-13,2)],1.4,c)
 elif k=='pyrrosia_lingua':
  b.tube([(-23,-11,0),(0,-8,2),(23,-11,0)],.7,c)
  for j in range(7):
   x=-20+j*7;blade(b,(x,-9,0),(x+(-1)**j*6,15+j%2*5,(-1)**j*4),4,a,i,curl=3)
   if j%2==0:
    for n in range(8):b.ball((x+(-1)**j*4,-1+n*1.7,3),(.55,.55,.25),i)
 elif k=='vittaria_lineata':
  b.ball((0,18,0),(8,3,6),c)
  for j in range(16):
   q=_Builder(a);blade(q,(0,0,0),(3*math.sin(j),-43-j%3*3,3*math.cos(j)),.55,a,i,curl=2);place(b,q,(-9+j*1.2,18,j%3*2),(0,0,(j-7)*.015))
  roots(b,(0,17,0),c,7,10,13)
 elif k=='pleopeltis_polypodioides':
  b.tube([(-22,-13,0),(0,-11,0),(22,-13,0)],1,c)
  for j in range(3):frond(b,(-13+j*13,-10,0),(-18+j*17,13,0),9,a,i,5)
  for j in range(3):
   x=-10+j*10;b.tube([(x,-9,5),(x+6,0,5),(x+4,6,5),(x,7,5),(x-1,3,5)],1.2,i)
 elif k=='elaphoglossum_crinitum':
  for j in range(5):
   t=j*2.4;end=(19*math.cos(t),12+j%3*5,12*math.sin(t));blade(b,(0,-10,0),end,5,a,i,curl=3)
   for n in range(10):u=.15+n*.075;x=end[0]*u;y=-10*(1-u)+end[1]*u;z=end[2]*u;b.tube([(x-3*u,y,z),(x-4*u,y+1,z+1)],.1,c);b.tube([(x+3*u,y,z),(x+4*u,y+1,z+1)],.1,c)
  roots(b,(0,-11,0),c,7,10,12)
 elif k=='ophioderma_pendulum':
  b.ball((0,20,0),(6,3,5),c)
  for j in range(4):
   x=-9+j*6;blade(b,(0,19,0),(x,-12,4),3,a,i,curl=2)
   for side in (-1,1):blade(b,(x,-8,4),(x+side*5,-30-j%2*3,5),1.5,a,i,curl=1)
  roots(b,(0,18,0),c,6,8,10)
 elif k=='psilotum_nudum':
  def fork(p,ang,length,depth):
   end=(p[0]+length*math.sin(ang),p[1]+length*math.cos(ang),p[2]+depth*.25);stalk(b,p,end,a,.35)
   if depth:
    for off in (-.45,.45):fork(end,ang+off,length*.7,depth-1)
   else:
    for j in range(3):b.ball((end[0]+1.2*math.cos(j*2.1),end[1],end[2]+1.2*math.sin(j*2.1)),(.7,.8,.7),i)
  for ang in (-.35,.2):fork((0,-17,0),ang,17,3)
  roots(b,(0,-17,0),c,8,8,10)
 elif k=='phlegmariurus_phlegmaria':
  for j in range(5):
   x=-12+j*6;stalk(b,(0,21,0),(x,-25,5),c,.45)
   for n in range(17):
    y=18-n*2.5
    for side in (-1,1):blade(b,(x*(21-y)/46,y,3),(x*(21-y)/46+side*3,y-2,side*2+3),.6,a,i,curl=.2)
  roots(b,(0,22,0),c,5,9,9)
 elif k=='myrmecodia_tuberosa':
  b.ball((0,-7,0),(16,12,12),a)
  for j in range(65):
   t=j*2.4;y=-16+j%9*2;x=13*math.cos(t);z=10*math.sin(t);b.tube([(x,y,z),(x*1.17,y+2,z*1.17)],.28,c)
  for x,z in [(-8,10),(7,9),(0,-11)]:b.ball((x,-5,z),(1.7,1.1,.5),D)
  for j in range(3):leaves_on_stem(b,(0,0,0),(-13+j*13,25-j%2*5,0),3,i,c,8,3.6)
 elif k=='hydnophytum_formicarum':
  back=_Builder(a);back.ball((0,-4,0),(17,13,13),a);place(b,back,rot=(0,0,-.15));b.ball((0,-3,11),(12,8,.6),D)
  for j in range(5):b.tube([(-10+j*5,-8,12),(-9+j*4,1,12),(0,3,12)],.9,i)
  for j in range(3):leaves_on_stem(b,(-7+j*7,5,-3),(-17+j*17,26,0),2,i,c,7,3)
 elif k=='dischidia_major':
  b.tube([(-19,19,0),(-6,5,0),(4,-7,0),(20,-23,0)],.45,c)
  for j in range(4):
   x=-14+j*9;y=14-j*11;b.ball((x,y,0),(6,8,4),a);b.ball((x,y+5,3),(2,.6,1.5),D)
   roots(b,(x,y+5,3),i,3,6,2);blade(b,(x,y,0),(x+7,y+2,3),2,i,c,curl=1)
 elif k=='marcgravia_umbellata':
  branch(b,c,scale=.8)
  for j in range(7):
   x=-10+j*4;y=-14+j*4;b.ball((x,y,2),(4,.5,4),a)
  for j in range(8):
   t=j*math.tau/8;stalk(b,(9,13,0),(9+12*math.cos(t),14,12*math.sin(t)),c,.2);b.profile([(0,-3),(2,-3),(2.7,2),(2,3),(1.3,2),(1.5,-1),(0,-1)],(9+12*math.cos(t),11,12*math.sin(t)),i)
 elif k=='rhaphidophora_cryptantha':
  # A partial real trunk supports two shingled leaf columns.
  b.tube([(0,-25,0),(0,25,0)],3,c)
  for j in range(8):
   y=-20+j*6;side=(-1)**j;blade(b,(0,y,3),(side*10,y+8,3.2),5,a,i,curl=.7);b.tube([(0,y,3),(side*6,y+4,4)],.25,i)
 elif k=='scindapsus_pictus':
  b.tube([(-20,20,0),(-8,11,0),(2,-2,2),(18,-21,2)],.65,c)
  for j in range(5):
   x=-15+j*8;y=16-j*9;blade(b,(x,y,1),(x+(-1)**j*11,y-8,4),6,a,i,curl=2)
   for n in range(3):b.ball((x+(-1)**j*(4+n),y-4,4),(1,.3,1.5),i)
   roots(b,(x,y,0),c,2,5,3)
 elif k=='aechmea_fasciata':
  for j in range(9):
   t=j*2.4;end=(20*math.cos(t),10+j%3*3,20*math.sin(t));blade(b,(0,-12,0),end,4,a,i,curl=10)
   for n in range(3):u=.3+n*.18;x=end[0]*u;y=-12*(1-u)+end[1]*u+10*math.sin(u*math.pi);z=end[2]*u;b.tube([(x-2,y+.5,z),(x+2,y+.5,z)],.3,W)
  for j in range(11):t=j*2.4;blade(b,(0,2,0),(6*math.cos(t),22-j%3*3,6*math.sin(t)),2.5,i,curl=2)
  roots(b,(0,-13,0),c,7,8,10)
 elif k=='neoregelia_ampullacea':
  b.tube([(-19,-13,0),(0,-10,2),(20,-13,0)],1,c)
  for j in range(3):
   x=-16+j*16
   for n in range(6):t=n*math.tau/6;blade(b,(x,-10,0),(x+8*math.cos(t),7,8*math.sin(t)),2.7,a,i,curl=4)
   b.ring((x,2,0),3.2,.5,i);roots(b,(x,-12,0),c,3,7,4)
 elif k=='billbergia_nutans':
  for j in range(7):
   t=j*2.4;blade(b,(0,-12,0),(12*math.cos(t),24-j%3*6,10*math.sin(t)),1.7,a,W,curl=3)
  b.tube([(0,-10,0),(0,20,0),(12,28,0),(23,15,0)],.5,c)
  for j in range(4):
   x=12+j*3;y=25-j*3;blade(b,(x,y,0),(x+4,y-13,1),2,i,YELLOW,curl=1)
  roots(b,(0,-13,0),c,7,8,9)
 elif k=='catopsis_berteroniana':
  for j in range(10):
   t=j*2.4;blade(b,(0,-13,0),(18*math.cos(t),10+j%4*4,18*math.sin(t)),4,a,i,curl=5)
  b.ring((0,-3,0),5,.6,i);roots(b,(0,-14,0),c,7,9,12)
 elif k=='brocchinia_reducta':
  for j in range(3):
   t=j*math.tau/3;blade(b,(0,-18,0),(7*math.cos(t),30,7*math.sin(t)),4,a,i,curl=1)
  b.ring((0,-12,0),4,.6,i);roots(b,(0,-19,0),c,6,10,10)
 elif k=='hymenophyllum_tunbrigense':
  b.tube([(-22,-13,0),(0,-11,2),(22,-13,0)],.65,c)
  for j in range(9):
   x=-19+j*5;q=_Builder(a);frond(q,(0,0,0),(0,14,0),6,a,i,4);place(b,q,(x,-11,j%2*5),(0,0,(j-4)*.09))
   for n in range(5):b.ball((x-2+n,-1+j%2,2),(1,.35,.8),i)
 elif k=='lepismium_cruciforme':
  def segment(p,end,depth):
   b.tube([p,end],1.5,a)
   for off in (-1.1,1.1):b.tube([(p[0]+off,p[1],p[2]+.8),(end[0]+off,end[1],end[2]+.8)],.35,i)
   if depth:
    for side in (-1,1):segment(end,(end[0]+side*9,end[1]-13,end[2]+2),depth-1)
  segment((0,23,0),(0,9,0),2);roots(b,(0,22,0),c,5,8,9)
 elif k=='hatiora_salicornioides':
  def bottle(p,ang,length,depth):
   q=_Builder(a);q.profile([(0,0),(.8,0),(1,1),(1.8,length*.65),(1.3,length),(0,length)],color=a);place(b,q,p,(0,0,ang));end=(p[0]-length*math.sin(ang),p[1]+length*math.cos(ang),p[2])
   if depth:
    for off in (-.65,.65):bottle(end,ang+off,length*.7,depth-1)
  for ang in (-.3,.3):bottle((0,-19,0),ang,13,3)
  roots(b,(0,-20,0),c,7,8,8)
 elif k=='schlumbergera_truncata':
  for side in (-1,1):
   for j in range(5):
    x=side*j*6;y=16-j*8;blade(b,(x,y,0),(x+side*6,y-10,0),3.5,a,i,lobes=3,curl=.6)
  for j in range(3):
   x=-10+j*10;blade(b,(0,16,0),(x,4,9),3,a,i,lobes=3)
  roots(b,(0,17,0),c,6,8,10)
 elif k=='peperomia_prostrata':
  for j in range(4):
   x=-12+j*8;b.tube([(x,20,0),(x+3,0,2),(x-3,-24,4)],.2,c)
   for n in range(9):
    yy=17-n*5;xx=x+(-1)**n*3;b.ball((xx,yy,3),(3,.6,3),a);b.tube([(xx-2,yy+.7,3),(xx+2,yy+.7,3)],.13,i);b.tube([(xx,yy+.7,1),(xx,yy+.7,5)],.13,i)
 elif k=='clusia_rosea':
  b.tube([(0,-15,0),(0,0,0),(7,19,0)],1.8,c)
  for side in (-1,1):leaves_on_stem(b,(0,0,0),(side*17,21,side*3),3,a,i,8,4)
  for j in range(7):
   x=-15+j*5;b.tube([(x*.3,6,0),(x,-9,2),(x+(-1)**j*4,-24,6)],.7,c)
def _parasite(b,k,a,i,c):
 if k=='hydnora_africana':
  # Three thick jaws around a chamber, and a knobbly underground rhizome.
  b.tube([(-21,-18,-3),(-4,-15,0),(21,-17,6)],2,c)
  for j in range(7):b.ball((-17+j*6,-14,j%2*4),(3,2,3),a)
  b.profile([(0,-15),(6,-15),(7,0),(5,8),(3,8),(4,-7),(0,-7)],color=a)
  for j in range(3):
   t=j*math.tau/3;blade(b,(3*math.cos(t),2,3*math.sin(t)),(12*math.cos(t),20,12*math.sin(t)),4.5,a,i,curl=2)
   for n in range(8):u=n/9;x=(3+7*u)*math.cos(t);z=(3+7*u)*math.sin(t);b.tube([(x,4+14*u,z),(x-2*math.cos(t),5+14*u,z-2*math.sin(t))],.18,i)
 elif k=='prosopanche_americana':
  b.tube([(-24,-19,0),(-7,-15,0),(7,-16,4),(24,-20,7)],2.4,c)
  for j in range(4):b.tube([(-16+j*10,-17,2),(-14+j*9,-22,10)],1.3,a)
  b.profile([(0,-16),(4,-16),(5,2),(7,8),(5,10),(3,6),(3,-5),(0,-5)],color=a)
  for j in range(3):t=j*math.tau/3;blade(b,(4*math.cos(t),8,4*math.sin(t)),(16*math.cos(t),14,16*math.sin(t)),4,i,a,curl=3)
 elif k=='cynomorium_coccineum':
  hostroot(b,c,(-23,-22,-3),(19,-18,6),3);b.profile([(0,-18),(3,-18),(4,-7),(6,9),(4,23),(0,25)],color=a)
  for j in range(160):
   t=j*2.4;y=-3+j%25;x=(4.5+math.sin(y*.1)) *math.cos(t);z=(4.5+math.sin(y*.1))*math.sin(t);b.ball((x,y,z),(.45,.35,.45),i)
 elif k=='balanophora_fungosa':
  b.ball((0,-13,0),(14,5,9),c)
  for j in range(7):
   t=j*2.4;x=13*math.cos(t);z=9*math.sin(t);stalk(b,(x*.5,-11,z*.5),(x,4+j%3*7,z),a,.7);b.ball((x,7+j%3*7,z),(4,5,4),a);hair(b,(x,7+j%3*7,z),(4,5,4),i,30)
  hostroot(b,c,(-24,-17,0),(22,-19,0),3)
 elif k=='thonningia_sanguinea':
  hostroot(b,c,(-21,-19,-4),(24,-17,5),5)
  for j in range(5):
   x=-17+j*8;z=(-1)**j*5;b.ball((x,-12,z),(4,3,4),c)
   for n in range(13):t=n*2.4;blade(b,(x,-12,z),(x+5*math.cos(t),5+n%4*3,z+5*math.sin(t)),1.8,a,i,curl=1)
 elif k=='lophophytum_mirabile':
  b.ball((-3,-12,0),(20,7,13),c)
  for j in range(18):b.ball((15*math.cos(j),-11,9*math.sin(j)),(3,2,4),a)
  b.profile([(0,-11),(6,-11),(9,2),(7,16),(0,23)],(0,0,0),a)
  for j in range(55):t=j*2.4;y=-3+j%18;b.ball((7*math.cos(t),y,7*math.sin(t)),(1,1.2,1),i)
  b.tube([(-22,-17,-4),(21,-18,7)],1.8,c)
 elif k=='helosis_cayennensis':
  b.tube([(-22,-18,0),(23,-18,2)],1.4,c)
  for j in range(4):
   x=-16+j*11;stalk(b,(x,-18,0),(x+2,12+j%2*7,0),a,.5);b.ball((x+2,16+j%2*7,0),(4,6,4),a)
   for n in range(35):t=n*2.4;b.tube([(x+2+3*math.cos(t),12+j%2*7+n%9,3*math.sin(t)),(x+2+4*math.cos(t),13+j%2*7+n%9,4*math.sin(t))],.13,i)
 elif k=='scybalium_fungiforme':
  b.ball((0,-16,0),(21,4,13),c)
  for j in range(3):
   x=(j-1)*15;b.profile([(0,-13),(2,-13),(3,-4),(8,-3),(9,0),(6,3),(0,3)],(x,0,j%2*8),a)
   for n in range(16):t=n*2.4;b.ball((x+6*math.cos(t),3,j%2*8+5*math.sin(t)),(.6,.4,.6),i)
  roots(b,(0,-17,0),c,7,7,17)
 elif k=='langsdorffia_hypogaea':
  b.tube([(-24,-19,1),(0,-16,0),(23,-21,-1)],2,c)
  for j in range(3):
   x=(j-1)*16;b.profile([(0,-16),(3,-16),(4,6+j%2*5),(6,7+j%2*5),(0,10+j%2*5)],(x,0,0),a)
   for n in range(18):t=n*2.4;blade(b,(x,-10+n%6*2,0),(x+4*math.cos(t),-8+n%6*2,4*math.sin(t)),1,a,i,curl=.5)
   b.ball((x,10+j%2*5,0),(6,2,5),i)
 elif k=='dactylanthus_taylorii':
  # Woodrose is deformation of the real host-root connection, not a display base.
  for j in range(21):
   t=j*math.tau/21;b.tube([(0,-12,0),(11*math.cos(t),-17,9*math.sin(t)),(24*math.cos(t),-19,18*math.sin(t))],1.1,c)
  for j in range(4):
   x=-12+j*8;b.ball((x,-7,0),(4,3,4),a)
   for n in range(12):t=n*2.4;b.tube([(x+2*math.cos(t),-5,2*math.sin(t)),(x+4*math.cos(t),-2,4*math.sin(t))],.17,i)
 elif k=='mitrastemon_yamamotoi':
  hostroot(b,c,(-23,-15,-2),(24,-18,3),3)
  for j in range(4):
   x=-15+j*10;b.profile([(0,-12),(3,-12),(5,-5),(4,3),(3,4),(0,4)],(x,0,j%2*7),a);b.profile([(0,1),(1.8,1),(1.8,9),(0,10)],(x,0,j%2*7),i)
   for n in range(4):t=n*math.pi/2;blade(b,(x,-8,j%2*7),(x+4*math.cos(t),-3,j%2*7+4*math.sin(t)),1.5,i,c,curl=1)
 elif k=='pilostyles_thurberi':
  branch(b,c,angle=-.3,scale=1.1)
  for j in range(22):
   x=-15+j*1.6;y=-15+j*1.7;bloom(b,(x,y,2.8),5,1.7,a,i)
 elif k=='apodanthes_caseariae':
  b.tube([(0,-27,0),(-3,0,0),(1,27,0)],3,c);b.tube([(-3,-1,0),(15,15,0)],1.5,c)
  for j in range(12):
   x=(-1)**j*2;y=-21+j*4;b.profile([(0,0),(.8,0),(1.2,3),(1.8,4),(1.1,5),(.6,3),(0,3)],(x,y,2),a);b.ball((x,y+4,3),(.5,.3,.5),i)
 elif k=='sapria_himalayana':
  hostroot(b,c,(-23,-16,0),(23,-18,0),3)
  for j in range(10):
   t=j*math.tau/10;end=(23*math.cos(t),-6,21*math.sin(t));blade(b,(6*math.cos(t),-9,6*math.sin(t)),end,5,a,i,curl=3)
   for n in range(7):u=.4+n*.07;b.ball((end[0]*u,-4.8,end[2]*u),(.6,.4,.6),i)
  b.profile([(0,-13),(7,-13),(8,-4),(6,1),(4,-1),(4,-8),(0,-8)],color=a)
 elif k=='rhizanthes_lowii':
  b.profile([(0,-14),(5,-14),(7,-8),(6,-3),(0,-3)],color=i)
  for j in range(16):
   t=j*math.tau/16;blade(b,(4*math.cos(t),-6,4*math.sin(t)),(27*math.cos(t),-9,24*math.sin(t)),1.5,a,i,curl=2)
  hostroot(b,c,(-24,-18,-4),(23,-18,4),3)
 elif k=='cytinus_hypocistis':
  hostroot(b,c,(-21,-18,-3),(24,-17,7),4)
  for j in range(5):
   x=-16+j*8;z=j%2*6
   for n in range(4):t=n*math.pi/2;blade(b,(x,-13,z),(x+5*math.cos(t),-4,z+5*math.sin(t)),2,a,c,curl=2)
   bloom(b,(x,-2,z),4,4,i,W);b.profile([(0,-10),(2,-10),(3,-3),(0,-3)],(x,0,z),i)
 elif k=='bdallophytum_americanum':
  hostroot(b,c,(-22,-21,0),(23,-19,2),3)
  for j in range(3):
   x=(j-1)*14;stalk(b,(x,-19,0),(x+2,26-j%2*8,0),a,.5)
   for n in range(12):t=n*2.4;bloom(b,(x+2+3*math.cos(t),-1+n*2,3*math.sin(t)),5,2.5,a,i)
 elif k=='lennoa_madreporoides':
  b.tube([(-20,-16,0),(0,-14,0),(20,-16,0)],1.7,c)
  for j in range(6):
   x=-18+j*7;stalk(b,(x,-15,0),(x+(-1)**j*3,-3,2),a,1)
   for n in range(7):t=n*2.4;b.profile([(0,0),(.8,0),(1.2,3),(0,3)],(x+3*math.cos(t),-2,2+3*math.sin(t)),a);bloom(b,(x+3*math.cos(t),1,2+3*math.sin(t)),5,1.5,i,a)
 elif k=='pholisma_sonorae':
  b.ball((0,-13,0),(12,11,10),c);b.profile([(0,-10),(5,-10),(4,5),(10,7),(0,7)],color=a)
  for j in range(38):t=j*2.4;r=11*math.sqrt((j+.5)/38);bloom(b,(r*math.cos(t),8,r*.8*math.sin(t)),5,1.6,i,W)
  b.tube([(-24,-19,-3),(0,-16,0),(23,-21,7)],1.3,c)
 elif k=='orobanche_rapum_genistae':
  hostroot(b,c,(-19,-23,0),(23,-21,4),4);stalk(b,(0,-20,0),(2,29,0),a,.9)
  for j in range(11):
   y=-10+j*3.3;side=(-1)**j;blade(b,(0,y,0),(side*3,y+4,0),1.1,a,c,curl=.4);b.tube([(1,y,0),(side*6,y+4,0),(side*8,y+2,0)],1.1,i);bloom(b,(side*9,y+2,0),4,1.7,i,a)
 elif k=='cistanche_tubulosa':
  b.profile([(0,-20),(4,-20),(5,8),(3,25),(0,28)],color=a)
  for j in range(45):
   t=j*2.4;y=-17+j%17*2;blade(b,(0,y,0),(5*math.cos(t),y+4,5*math.sin(t)),1.7,a,W,curl=.5)
  for j in range(27):t=j*2.4;y=-2+j%10*2.7;b.tube([(3*math.cos(t),y,3*math.sin(t)),(7*math.cos(t),y+2,7*math.sin(t))],.8,i);bloom(b,(8*math.cos(t),y+2,8*math.sin(t)),5,1.7,i,W)
  hostroot(b,c,(-20,-22,-2),(20,-21,2),3)
 elif k=='boschniakia_rossica':
  hostroot(b,c,(-21,-20,0),(22,-18,0),4)
  for j in range(3):
   x=(j-1)*12;b.profile([(0,-16),(4,-16),(5,-1),(3,14),(0,18)],(x,0,j%2*5),a)
   for n in range(20):t=n*2.4;y=-10+n%8*3;blade(b,(x,y,j%2*5),(x+5*math.cos(t),y+4,j%2*5+5*math.sin(t)),2,a,i,curl=.5);b.ball((x+5*math.cos(t),y+3,j%2*5+5*math.sin(t)),(1,.5,1),i)
 elif k=='conopholis_americana':
  hostroot(b,c,(-23,-21,-2),(24,-19,4),4)
  for j in range(5):
   x=-18+j*9;h=20-j%2*7;b.profile([(0,-17),(3,-17),(4,0),(2,h-4),(0,h)],(x,0,0),a)
   for n in range(20):t=n*2.4;y=-12+n%9*3;blade(b,(x,y,0),(x+4*math.cos(t),y+4,4*math.sin(t)),1.6,i,a,curl=.3)
 elif k=='epifagus_virginiana':
  hostroot(b,c,(-20,-22,0),(22,-22,3),3)
  for j in range(3):
   x=(j-1)*13;stalk(b,(0,-20,0),(x,26-j%2*7,0),a,.4)
   for n in range(5):
    y=-7+n*6;end=(x+(-1)**n*6,y+6,2);stalk(b,(x,y,0),end,a,.25);b.profile([(0,0),(1,0),(1.5,2),(1,3),(0,3)],end,i)
 elif k=='lathraea_squamaria':
  hostroot(b,c,(-23,-21,0),(23,-19,0),4)
  for j in range(10):b.ball((-15+j*3,-16,j%2*3),(2,3,3),W)
  b.tube([(0,-14,0),(2,4,0),(11,15,0),(22,13,0)],.8,a)
  for j in range(9):x=3+j*2;y=2+10*math.sin(j*.2);b.tube([(x,y,0),(x,y-7,0),(x+2,y-9,1)],1.3,a);bloom(b,(x+2,y-9,1),4,2,i,a)
 elif k=='striga_hermonthica':
  hostroot(b,c,(-24,-22,-6),(22,-21,3),4);b.ball((0,-19,0),(3,2,3),i)
  leaves_on_stem(b,(0,-18,0),(0,27,0),7,a,c,7,1.2)
  for j in range(4):
   x=(-1)**j*4;y=8+j*5;b.tube([(0,y-3,0),(x,y,0)],.5,c);bloom(b,(x,y,0),5,4,i,W)
 elif k=='cuscuta_campestris':
  # Host stalk only; the parasite is the rootless yellow network wound around it.
  leaves_on_stem(b,(0,-24,0),(0,28,0),4,c,G,10,3)
  for j in range(4):
   pts=[]
   for t in np.linspace(0,math.pi*7,150):pts.append((5*math.cos(t+j)+j, -22+t*2.1,5*math.sin(t+j)))
   b.tube(pts,.35,a)
  for j in range(9):bloom(b,(6*math.cos(j),-10+j*3,6*math.sin(j)),5,1.5,i,W)
 elif k=='viscum_album':
  b.tube([(-23,-17,0),(19,-12,2)],2,c)
  def fork(p,ang,length,depth):
   end=(p[0]+length*math.sin(ang),p[1]+length*math.cos(ang),p[2]+1);stalk(b,p,end,a,.6)
   if depth:
    for off in (-.6,.6):fork(end,ang+off,length*.65,depth-1)
   else:
    for side in (-1,1):blade(b,end,(end[0]+side*6,end[1]+5,end[2]),2.5,a,c,curl=1)
    b.ball((end[0],end[1],end[2]+2),(1.3,1.3,1.3),i)
  fork((0,-14,0),0,17,2)
 elif k=='nuytsia_floribunda':
  b.tube([(0,-21,0),(0,-3,0),(0,17,0)],1.3,c)
  for j in range(5):
   t=j*2.4;end=(16*math.cos(t),15+j%2*9,12*math.sin(t));stalk(b,(0,-3,0),end,c,.65)
   for n in range(4):u=(n+1)/5;mid=(end[0]*u,-3*(1-u)+end[1]*u,end[2]*u);blade(b,mid,(mid[0]+5,mid[1]+4,mid[2]),1,a,c,curl=.4)
   for n in range(13):b.ball((end[0]+3*math.cos(n),end[1]+n%4,end[2]+3*math.sin(n)),(.7,1,.7),i)
  hostroot(b,c,(-24,-23,-3),(22,-21,4),5);roots(b,(0,-21,0),c,5,8,14)
 elif k=='arceuthobium_pusillum':
  b.tube([(-26,-12,0),(-6,-8,0),(23,-5,0)],2,c)
  for j in range(10):
   x=-18+j*4;stalk(b,(x,-8,0),(x+(-1)**j*3,5+j%3*4,0),a,.6)
   for side in (-1,1):stalk(b,(x,0,0),(x+side*4,4,0),a,.3);b.ball((x+side*4,4,0),(.7,1,.7),i)
  for j in range(5):blade(b,(-23+j*10,-8,0),(-26+j*10,-3,5),.3,c,G,curl=.2)
 elif k=='santalum_album':
  leaves_on_stem(b,(0,-15,0),(0,26,0),5,a,c,9,3.3)
  for side in (-1,1):leaves_on_stem(b,(0,-1,0),(side*16,19,1),3,a,c,6,2.3)
  roots(b,(0,-15,0),c,7,10,17);b.tube([(-24,-24,6),(21,-23,2)],1.7,c)
  for j in range(4):b.ball((-12+j*8,-22,4),(1.8,1,1.5),i)
def _halophyte(b,k,a,i,c):
 if k=='salicornia_europaea':
  def joint(p,ang,length,depth):
   end=(p[0]+length*math.sin(ang),p[1]+length*math.cos(ang),p[2]);b.tube([p,end],1.6,a);b.ball(end,(1.7,1,1.7),i)
   if depth:
    for off in (-.55,.55):joint(end,ang+off,length*.72,depth-1)
  joint((0,-16,0),0,14,3);roots(b,(0,-17,0),c,7,9,12)
 elif k=='suaeda_maritima':
  for j in range(5):
   t=j*2.4;end=(20*math.cos(t),8+j%3*6,14*math.sin(t));stalk(b,(0,-12,0),end,c,.7)
   for n in range(7):u=(n+1)/8;p=(end[0]*u,-12*(1-u)+end[1]*u,end[2]*u);b.ball((p[0]+(-1)**n*2,p[1]+2,p[2]),(1.1,3,1.3),a)
  roots(b,(0,-13,0),c,9,10,13)
 elif k=='soda_inermis':
  b.ball((0,-14,0),(4,3,4),C('B16D6D'))
  for j in range(21):
   t=j*2.4;r=7+j%4*3;b.tube([(0,-13,0),(r*.6*math.cos(t),5,r*.6*math.sin(t)),(r*math.cos(t),17+j%4*3,r*math.sin(t))],.45,a)
  roots(b,(0,-16,0),c,8,10,10)
 elif k=='batis_maritima':
  for j in range(3):
   x=(j-1)*13;stalk(b,(0,-14,0),(x,23-j%2*5,0),c,.5)
   for n in range(8):
    y=-10+n*4
    for side in (-1,1):b.ball((x*(y+14)/37+side*3,y,(-1)**n*2),(1.6,2.3,1.6),a)
  roots(b,(0,-15,0),c,7,10,12)
 elif k=='sesuvium_portulacastrum':
  b.tube([(-28,-8,0),(-9,-10,2),(8,-9,-2),(28,-8,0)],.8,C('AC6874'))
  for j in range(7):
   x=-24+j*8
   for side in (-1,1):blade(b,(x,-9,0),(x+side*5,-4,side*7),2.5,a,c,curl=1)
   roots(b,(x,-10,0),c,2,7,3)
   if j%3==0:bloom(b,(x,-2,1),5,3.3,i,YELLOW)
 elif k=='halimione_portulacoides':
  b.tube([(-23,-12,0),(0,-7,0),(23,-12,0)],1,c)
  for j in range(5):leaves_on_stem(b,(-18+j*9,-10,0),(-22+j*11,8+j%2*6,4),4,a,c,5,2.4)
  roots(b,(0,-11,0),c,8,11,16)
 elif k=='atriplex_halimus':
  b.tube([(0,-18,0),(0,0,0),(2,25,0)],1.3,c)
  for j in range(5):
   t=j*2.4;end=(18*math.cos(t),14+j%2*8,11*math.sin(t));stalk(b,(0,-2,0),end,c,.55)
   for n in range(4):
    u=(n+1)/5;p=np.array((0,-2,0))*(1-u)+np.array(end)*u;blade(b,p,(p[0]+(-1)**n*7,p[1]+6,p[2]),3,a,i,curl=1)
  roots(b,(0,-19,0),c,9,10,13)
 elif k=='limonium_vulgare':
  for j in range(7):t=j*2.4;blade(b,(0,-16,0),(18*math.cos(t),-10,16*math.sin(t)),3,a,c,curl=2)
  stalk(b,(0,-16,0),(0,18,0),c,.6)
  for j in range(7):
   t=j*2.4;end=(18*math.cos(t),21+j%3*2,12*math.sin(t));stalk(b,(0,9,0),end,c,.28)
   for n in range(5):bloom(b,(end[0]+2*math.cos(n),end[1]+n%2,end[2]+2*math.sin(n)),5,1.6,i,W)
  roots(b,(0,-17,0),c,8,9,9)
 elif k=='armeria_maritima':
  for j in range(27):t=j*2.4;blade(b,(0,-15,0),(13*math.cos(t),-5+j%3*2,10*math.sin(t)),.4,a,i,curl=2)
  for j in range(5):
   x=-15+j*7.5;y=15+j%2*8;stalk(b,(x*.3,-13,0),(x,y,j%2*6),a,.25)
   for n in range(18):t=n*2.4;b.ball((x+3*math.cos(t),y+3*math.sin(t),j%2*6+2*math.sin(n*1.7)),(.8,.6,.8),i)
  roots(b,(0,-16,0),c,9,9,12)
 elif k=='plantago_maritima':
  for j in range(11):t=j*2.4;blade(b,(0,-15,0),(17*math.cos(t),4+j%3*4,13*math.sin(t)),1,a,i,curl=4)
  for x,y in [(-7,18),(4,27),(12,11)]:
   stalk(b,(0,-15,0),(x,y,0),a,.35)
   for n in range(24):t=n*2.4;b.ball((x+1.3*math.cos(t),y-11+n%12,1.3*math.sin(t)),(.6,.5,.6),i)
  roots(b,(0,-16,0),c,7,10,8)
 elif k=='triglochin_maritima':
  for j in range(7):t=j*2.4;blade(b,(0,-18,0),(9*math.cos(t),10+j%2*9,9*math.sin(t)),.6,a,c,curl=2)
  for x,y in [(-9,23),(7,28)]:
   stalk(b,(0,-18,0),(x,y,0),a,.4)
   for n in range(12):
    yy=-4+n*2.5
    for z in range(6):t=z*math.tau/6;b.ball((x+1.4*math.cos(t),yy,1.4*math.sin(t)),(.5,1.2,.5),i)
  roots(b,(0,-19,0),c,8,9,10)
 elif k=='sporobolus_alterniflorus':
  b.tube([(-28,-19,0),(0,-20,0),(28,-19,0)],1.3,c)
  for j in range(3):
   x=(j-1)*20;stalk(b,(x,-19,0),(x+5,23,0),a,.7);roots(b,(x,-20,0),c,3,8,5)
   for n in range(4):blade(b,(x+2,-9+n*7,0),(x+(-1)**n*13,-4+n*7,3),1.2,a,i,curl=1)
   for n in range(6):b.tube([(x+5,12+n*2,0),(x+11,14+n*2,1)],.3,i)
 elif k=='distichlis_spicata':
  b.tube([(-29,-14,0),(-9,-14,0),(12,-13,0),(29,-14,0)],1,c)
  for j in range(6):
   x=-25+j*10;stalk(b,(x,-14,0),(x,10+j%2*5,0),a,.35)
   for n in range(7):blade(b,(x,-12+n*3,0),(x+(-1)**n*7,-8+n*3,0),.6,a,i,curl=.3)
   roots(b,(x,-15,0),c,2,8,3)
 elif k=='juncus_gerardii':
  for j in range(12):
   x=-10+j*1.8;b.tube([(0,-17,0),(x,5,j%3*2),(x+2,17+j%3*4,j%3*2)],.22,a)
   for n in range(3):b.tube([(x,13,j%3*2),(x+(-1)**n*(2+n),18+n*2,j%3*2)],.12,c);b.ball((x+(-1)**n*(2+n),18+n*2,j%3*2),(.7,.8,.6),i)
  roots(b,(0,-18,0),c,13,10,11)
 elif k=='bolboschoenus_maritimus':
  for j in range(3):
   x=(j-1)*15;b.ball((x,-17,0),(3.5,2.5,4),c);stalk(b,(x,-15,0),(x,20,0),a,.7)
   for n in range(3):t=n*math.tau/3;blade(b,(x,15,0),(x+12*math.cos(t),20,12*math.sin(t)),.8,a,i,curl=1);b.ball((x+4*math.cos(t),22,4*math.sin(t)),(1.7,4,1.7),i)
   roots(b,(x,-18,0),c,3,7,5)
  b.tube([(-17,-17,0),(17,-17,0)],.7,c)
 elif k=='schoenoplectus_americanus':
  for j in range(4):
   x=-10+j*7;end=(x+3,28-j%2*7,0);b.mesh([(x-1,-19,-.6),(x+1,-19,-.6),(x,-19,1),(end[0]-1,end[1],-.6),(end[0]+1,end[1],-.6),(end[0],end[1],1)],[0,1,3,1,4,3,1,2,4,2,5,4,2,0,5,0,3,5],a)
   for n in range(3):b.ball((end[0]+2+n*1.7,end[1]-9+n,1),(1,1.8,1),i)
  b.tube([(-18,-19,0),(19,-19,0)],1.2,c);roots(b,(0,-20,0),c,8,8,14)
 elif k=='phragmites_australis':
  for j in range(2):
   x=(-1)**j*9;stalk(b,(x,-23,0),(x,20+j*5,0),c,.7)
   for n in range(5):b.ring((x,-17+n*7,0),.85,.18,i);blade(b,(x,-15+n*7,0),(x+(-1)**n*16,-9+n*7,1),1.5,a,i,curl=2)
   for n in range(27):
    yy=11+n%10*1.6;r=5*math.sin((yy-9)/20*math.pi);b.tube([(x,yy,0),(x+r*math.cos(n*2.4),yy+5,r*math.sin(n*2.4))],.2,i)
  b.tube([(-20,-24,0),(19,-24,0)],1.3,c);roots(b,(0,-24,0),c,8,7,13)
 elif k=='tamarix_gallica':
  for j in range(7):
   t=j*2.4;end=(20*math.cos(t),15+j%3*4,12*math.sin(t));stalk(b,(0,-17,0),end,c,.45)
   for n in range(15):u=(n+1)/16;p=np.array((0,-17,0))*(1-u)+np.array(end)*u;b.ball(tuple(p),(1.2,.5,.7),a)
   for n in range(8):b.ball((end[0]+math.sin(n)*1.1,end[1]+n*.8,end[2]),(.8,.6,.8),i)
  roots(b,(0,-18,0),c,8,10,13)
 elif k=='nitraria_retusa':
  for j in range(4):
   end=(-20+j*13,17-j%2*8,(-1)**j*6);stalk(b,(0,-14,0),end,c,.8)
   for n in range(5):
    u=(n+1)/6;p=np.array((0,-14,0))*(1-u)+np.array(end)*u
    for side in (-1,1):blade(b,p,(p[0]+side*4,p[1]+3,p[2]+2),1.8,a,i,curl=.8)
    b.tube([tuple(p),(p[0]+(-1)**n*4,p[1]+3,p[2])],.22,c)
  roots(b,(0,-15,0),c,10,11,15)
 elif k=='frankenia_laevis':
  for j in range(4):
   t=j*math.pi/2;end=(25*math.cos(t),-7,18*math.sin(t));stalk(b,(0,-10,0),end,c,.35)
   for n in range(7):u=(n+1)/8;p=np.array((0,-10,0))*(1-u)+np.array(end)*u;b.ball((p[0],p[1]+1,p[2]),(1.5,.6,2),a)
   bloom(b,end,5,3,i,W)
  roots(b,(0,-11,0),c,9,8,14)
 elif k=='crithmum_maritimum':
  for j in range(5):
   t=j*2.4;end=(15*math.cos(t),10+j%2*7,12*math.sin(t));stalk(b,(0,-15,0),end,c,.7)
   for n in range(3):blade(b,(end[0]*.5,-1,end[2]*.5),(end[0]+(-1)**n*6,7,end[2]+3*n),1.2,a,i,lobes=3,curl=2)
   for n in range(6):
    u=n*math.tau/6;p=(end[0]+5*math.cos(u),end[1]+3,end[2]+5*math.sin(u));stalk(b,end,p,a,.17);b.ball(p,(1.6,.8,1.6),i)
  roots(b,(0,-16,0),c,7,13,12)
 elif k=='cakile_maritima':
  leaves_on_stem(b,(0,-16,0),(-8,17,0),5,a,c,10,3)
  for j in range(5):
   p=(0,-7+j*6,0);end=(14+j%2*4,-3+j*6,2);stalk(b,p,end,c,.3);b.ball(end,(1.2,3.5,1.2),a);b.ball((end[0],end[1]+4.5,end[2]),(.8,2,.8),i)
  for j in range(3):bloom(b,(-10+j*5,20,0),4,2.5,i,W)
  roots(b,(0,-17,0),c,8,10,12)
 elif k=='crambe_maritima':
  for j in range(8):
   t=j*2.4;blade(b,(0,-11,0),(23*math.cos(t),2+j%3*5,21*math.sin(t)),9,a,i,lobes=7,curl=5)
  b.tube([(0,-12,0),(0,-24,0),(5,-29,3)],2.2,c);roots(b,(0,-18,0),c,7,10,10)
 elif k=='euphorbia_paralias':
  for j in range(3):
   x=(j-1)*13;stalk(b,(0,-18,0),(x,24-j%2*5,0),c,.6)
   for n in range(14):t=n*2.4;y=-14+n*2.6;blade(b,(x*(y+18)/42,y,0),(x*(y+18)/42+4*math.cos(t),y+5,4*math.sin(t)),1.6,a,i,curl=.7)
   for n in range(4):t=n*math.pi/2;bloom(b,(x+4*math.cos(t),23-j%2*5,4*math.sin(t)),3,2.3,i,W)
  roots(b,(0,-19,0),c,7,10,10)
 elif k=='spergularia_marina':
  for j in range(5):
   t=j*2.4;end=(22*math.cos(t),-4,17*math.sin(t));stalk(b,(0,-12,0),end,c,.25)
   for n in range(5):
    u=(n+1)/6;p=np.array((0,-12,0))*(1-u)+np.array(end)*u
    for side in (-1,1):blade(b,p,(p[0]+side*5,p[1]+1,p[2]),.3,a,i,curl=.5)
   bloom(b,(end[0],end[1]+1,end[2]),5,2.5,i,W)
  roots(b,(0,-13,0),c,7,9,12)
 elif k=='lepidium_latifolium':
  for j in range(5):t=j*2.4;blade(b,(0,-16,0),(18*math.cos(t),-5,15*math.sin(t)),4,a,c,curl=3)
  stalk(b,(0,-16,0),(0,26,0),c,.6)
  for j in range(7):
   t=j*2.4;end=(14*math.cos(t),16+j%3*5,10*math.sin(t));stalk(b,(0,4,0),end,c,.25)
   for n in range(7):bloom(b,(end[0]+2*math.cos(n),end[1]+n%3,end[2]+2*math.sin(n)),4,1.3,i,W)
  roots(b,(0,-17,0),c,8,11,13)
 elif k=='cochlearia_danica':
  for j in range(9):
   t=j*2.4;blade(b,(0,-12,0),(15*math.cos(t),-7,13*math.sin(t)),5,a,c,curl=3)
  for j in range(3):
   x=(j-1)*10;stalk(b,(0,-10,0),(x,15-j%2*4,0),a,.3)
   for n in range(6):bloom(b,(x+3*math.cos(n),10+n%3*2-j%2*3,3*math.sin(n)),4,2.1,i,YELLOW)
  roots(b,(0,-13,0),c,7,10,12)
 elif k=='lysimachia_maritima':
  for j in range(4):
   x=-15+j*10;leaves_on_stem(b,(x,-16,0),(x+2,17-j%2*5,0),6,a,c,4,1.5)
   for n in range(3):bloom(b,(x+2,0+n*6,2),5,1.8,i,W)
  b.tube([(-18,-17,0),(20,-17,0)],.7,c);roots(b,(0,-18,0),c,8,8,15)
 elif k=='honckenya_peploides':
  for j in range(3):
   x=-16+j*16;stalk(b,(x,-16,0),(x+2,9+j%2*6,0),c,.6)
   for n in range(6):
    yy=-13+n*4
    for side in (-1,1):blade(b,(x,yy,0),(x+side*5,yy+3,(-1)**n*3),2,a,i,curl=.5)
   bloom(b,(x+2,12+j%2*6,0),5,3.5,W,YELLOW)
  b.tube([(-24,-17,0),(24,-17,0)],1,c);roots(b,(0,-17,0),c,10,9,16)
 elif k=='rhizophora_mangle':
  b.tube([(0,-8,0),(0,10,0),(3,27,0)],1.5,c)
  for j in range(7):
   t=j*math.tau/7;b.tube([(0,2+j%2*4,0),(13*math.cos(t),-11,10*math.sin(t)),(23*math.cos(t),-23,18*math.sin(t))],.9,c)
  for side in (-1,1):leaves_on_stem(b,(0,12,0),(side*16,27,2),3,a,i,7,3)
  for x in (-12,12):b.tube([(x,23,2),(x+1,8,2),(x,1,2)],.7,a)
 elif k=='avicennia_marina':
  b.tube([(0,-16,0),(0,0,0),(0,23,0)],1.7,c)
  for j in range(4):leaves_on_stem(b,(0,0,0),(-20+j*13,18+j%2*6,(-1)**j*5),3,a,i,5,2.5)
  # Pencil pneumatophores are anatomical organs of this tree, not a fence/platform.
  for j in range(24):
   t=j*2.4;r=24*math.sqrt((j+.5)/24);x=r*math.cos(t);z=r*.7*math.sin(t);b.tube([(x,-23,z),(x,-17+j%4,z)],.3,c)
  b.tube([(-24,-24,0),(24,-24,0)],1,c)

def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in DATA:return base_parts
 b=_Builder(color);n,aa,ii,cc,note=DATA[k];a,i,c=C(aa),C(ii),C(cc)
 if k in GROUPS['botanical_b07_freshwater']:_aquatic(b,k,a,i,c)
 elif k in GROUPS['botanical_b07_epiphytes']:_epiphyte(b,k,a,i,c)
 elif k in GROUPS['botanical_b07_parasites']:_parasite(b,k,a,i,c)
 else:_halophyte(b,k,a,i,c)
 if not b.parts:raise ValueError('Missing authored ecology geometry: '+k)
 parts=b.finish(.72 if k in GROUPS['botanical_b07_freshwater'] else .12);xyz=np.concatenate([v[:,:3] for (v,ix),co,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
 for (v,ix),co,m,r in parts:
  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),co,m,r))
 return out
# Readability revision from the actual four eight-view sheets. Original batch is untouched.
REVISION='b07.readable.1'
_original_aquatic=_aquatic
_original_epiphyte=_epiphyte
_original_parasite=_parasite
_original_halophyte=_halophyte
_ORIGINAL_NOTES={k:v[4] for k,v in DATA.items()}
NATIVE_BODY={
'pistia_stratiotes':'67AD64','pontederia_crassipes':'369E65','pontederia_cordata':'418D65','hydrocharis_dubia':'579F55','limnobium_laevigatum':'389F74','stratiotes_aloides':'438E6B','lemna_minor':'88B84F','spirodela_polyrhiza':'5F9D55','wolffia_arrhiza':'9AB846','azolla_filiculoides':'B74F60','salvinia_natans':'80B34F','marsilea_quadrifolia':'399C70','nymphaea_alba':'408B66','victoria_amazonica':'509548','nuphar_lutea':'4F945D','nymphoides_peltata':'7FA544','aponogeton_madagascariensis':'459876','vallisneria_spiralis':'3E985B','elodea_canadensis':'4C9E50','ceratophyllum_demersum':'3B9066','myriophyllum_spicatum':'62954B','cabomba_caroliniana':'4A9D6E','ludwigia_sedoides':'91A347','ludwigia_repens':'B45162','rotala_rotundifolia':'B96172','hygrophila_difformis':'419A65','ottelia_alismoides':'5D9E58','sagittaria_sagittifolia':'3E9365','alisma_plantago_aquatica':'5A9857','hydrocleys_nymphoides':'449A6B',
'asplenium_nidus':'3F985C','davallia_fejeensis':'7CA343','phlebodium_aureum':'4F99A4','microsorum_diversifolium':'58954D','lecanopteris_carnosa':'658E6D','aglaomorpha_coronans':'368F72','drynaria_quercifolia':'AA7849','pyrrosia_lingua':'679C69','vittaria_lineata':'39886E','pleopeltis_polypodioides':'839449','elaphoglossum_crinitum':'8F9D50','ophioderma_pendulum':'3E966B','psilotum_nudum':'8AAE43','phlegmariurus_phlegmaria':'4B9862','dischidia_major':'93B55E','marcgravia_umbellata':'358D60','rhaphidophora_cryptantha':'2F9066','scindapsus_pictus':'6B9E86','aechmea_fasciata':'7CA598','neoregelia_ampullacea':'779B4F','billbergia_nutans':'3F9673','catopsis_berteroniana':'BCCB87','brocchinia_reducta':'9AB75F','hymenophyllum_tunbrigense':'3E9473','lepismium_cruciforme':'6A956A','hatiora_salicornioides':'74A34C','schlumbergera_truncata':'3F976A','peperomia_prostrata':'5B9C68','clusia_rosea':'418C57',
'salicornia_europaea':'B85C68','suaeda_maritima':'5D9356','soda_inermis':'70A145','batis_maritima':'4D9C6D','sesuvium_portulacastrum':'75A45A','halimione_portulacoides':'A9B7A0','atriplex_halimus':'90AEA3','limonium_vulgare':'548E61','armeria_maritima':'58945C','plantago_maritima':'65914D','triglochin_maritima':'45966D','sporobolus_alterniflorus':'8EA453','distichlis_spicata':'6F994E','juncus_gerardii':'4E9284','bolboschoenus_maritimus':'659755','schoenoplectus_americanus':'3B9278','phragmites_australis':'C2A15B','tamarix_gallica':'659B7E','nitraria_retusa':'69975E','frankenia_laevis':'59976A','crithmum_maritimum':'88AB52','cakile_maritima':'5F9D69','crambe_maritima':'6CA59C','euphorbia_paralias':'87A94B','spergularia_marina':'7CA354','lepidium_latifolium':'6B9C60','cochlearia_danica':'459A69','lysimachia_maritima':'5C985D','honckenya_peploides':'7FA94F','rhizophora_mangle':'3E8C5B','avicennia_marina':'79A79A'}
for _key,_hx in NATIVE_BODY.items():
 _n,_a,_i,_c,_note=DATA[_key];DATA[_key]=(_n,_hx,_i,_c,_note)
COLORS=MappingProxyType({k:'#'+v[1] for k,v in DATA.items()})

def blade(b,p,end,w,c,vein=None,lobes=0,curl=2):
 # Width is in the projected leaf plane, not hidden along camera depth.
 p=np.array(p,float);v=np.array(end,float)-p;s=np.cross(v,(0,0,1))
 if np.linalg.norm(s)<.001:s=np.array((1.,0,0))
 s/=np.linalg.norm(s);n=np.cross(s,v);n/=max(np.linalg.norm(n),1e-8)
 if n[2]<0:n=-n
 vs=[];mids=[];nt=35
 for back in (False,True):
  for j,t in enumerate(np.linspace(0,1,nt)):
   mid=p+v*t+n*(curl*.65*math.sin(t*math.pi));ww=w*math.sin(math.pi*t)**.65*(1 if not lobes else .45+.55*(.5+.5*math.cos(t*math.tau*lobes)))
   thickness=(.22 if back else -.22)*math.sin(t*math.pi)
   for u in (-1,0,1):vs.append(tuple(mid+s*ww*u+n*(.45*(1-u*u)*math.sin(t*math.pi)+thickness)))
   if not back:mids.append(tuple(mid+n*.8))
 ix=[];off=nt*3
 for j in range(nt-1):
  q=j*3
  for cell in (0,1):
   u=q+cell;ix += [u,u+1,u+3,u+1,u+4,u+3,u+off,u+3+off,u+1+off,u+1+off,u+3+off,u+4+off]
  for e in (0,2):u=q+e;ix += [u,u+3,u+off,u+3,u+3+off,u+off]
 b.mesh(vs,ix,c)
 if vein is not None:b.tube(mids,.20,vein)
def roots(b,p,c,n=8,length=17,spread=8):
 n=min(n,6);length*=.52;spread*=.65
 for j in range(n):
  t=j*2.4;r=spread*(.5+.5*(j+.5)/n);b.tube([p,(p[0]+r*.5*math.cos(t),p[1]-length*.45,p[2]+r*.5*math.sin(t)),(p[0]+r*math.cos(t),p[1]-length,p[2]+r*math.sin(t))],.28,c)
def bloom(b,p,n,r,c,center=W):
 # A representative oblique face makes the real lobes visible in the widget view.
 for j in range(n):
  t=j*math.tau/n;blade(b,p,(p[0]+r*math.cos(t),p[1]+r*math.sin(t),p[2]+.5*math.sin(t)),r*.33,c,curl=.7)
 b.ball((p[0],p[1],p[2]+.7),(r*.19,r*.19,.6),center)
def hostroot(b,c,p=(-23,-18,-5),end=(23,-15,5),n=4):
 # Only the actual short organic junction is shown. No common parallel support bar.
 x=(p[0]+end[0])*.5;y=(p[1]+end[1])*.5;z=(p[2]+end[2])*.5
 b.tube([(x-5,y-2,z-2),(x-2,y,z),(x+1,y-1,z+3),(x+5,y+1,z+4)],1.6,c)
 b.tube([(x,y-1,z),(x+2,y-4,z+4),(x+1,y-5,z+7)],.65,c)
def _aquatic(b,k,a,i,c):
 if k=='riccia_fluitans':
  # Three broad bifurcating thalli, a representative enlarged living fragment.
  def fork(p,ang,L,depth):
   end=(p[0]+L*math.cos(ang),p[1]+L*math.sin(ang),p[2]+.5);blade(b,p,end,2.3,a,i,curl=.8)
   if depth:
    for off in (-.6,.6):fork(end,ang+off,L*.73,depth-1)
  for ang in (-.25,1.8,3.6):fork((0,0,0),ang,11,2)
 elif k=='wolffia_arrhiza':
  # Budding daughters are attached to mother fronds: not loose anonymous grains.
  for j,(x,y,sc) in enumerate([(-14,0,1),(8,8,.85),(10,-10,.8)]):
   b.ball((x,y,0),(7*sc,4*sc,5*sc),a);b.ball((x+6*sc,y+1,1),(4*sc,2.7*sc,3.5*sc),i);b.tube([(x+3*sc,y+1,3.5*sc),(x+4.5*sc,y+2,3*sc)],.3,C('6D9745'))
 elif k=='azolla_filiculoides':
  def sprig(p,ang,L):
   end=(p[0]+L*math.cos(ang),p[1]+L*math.sin(ang),p[2]);stalk(b,p,end,c,.4)
   for j in range(6):
    u=(j+.5)/6;q=np.array(p)*(1-u)+np.array(end)*u
    for side in (-1,1):blade(b,q,(q[0]+side*3,q[1]+2,q[2]+.4),1.8,a if j%3 else C('57955B'),i,curl=.3)
  for j in range(5):sprig((0,-12,0),.3+j*.6,18+j%2*5)
  roots(b,(0,-12,0),c,3,8,7)
 elif k=='salvinia_natans':
  stalk(b,[(0,-12,0),(0,15,0)][0],(0,15,0),c,.4)
  for j in range(3):
   yy=-10+j*11
   for side in (-1,1):
    blade(b,(0,yy,0),(side*15,yy+4,0),5,a,i,curl=3)
    for n in range(8):x=side*(4+n*.9);b.tube([(x,yy+2,2),(x,yy+2.8,3)],.12,W)
   for n in range(3):b.tube([(0,yy,-1),(-4+n*4,yy-6,-3)],.3,c)
 elif k=='aponogeton_madagascariensis':
  for j,(x,y,ang) in enumerate([(-8,-16,-.4),(8,-15,.3)]):
   q=_Builder(a)
   for off in np.linspace(-1,1,7):q.tube([(off*8*math.sin(t*math.pi),t*35,2*math.sin(t*math.pi)) for t in np.linspace(0,1,60)],.3,a)
   for t in np.linspace(.06,.94,12):q.tube([(-8*math.sin(t*math.pi),t*35,2*math.sin(t*math.pi)),(8*math.sin(t*math.pi),t*35,2*math.sin(t*math.pi))],.28,i)
   place(b,q,(x,y,0),(0,0,ang))
  roots(b,(0,-17,0),c,4,10,10)
 elif k=='vallisneria_spiralis':
  for j in range(5):
   x=-8+j*4;pts=[]
   for t in np.linspace(0,1,70):
    xx=x+6*math.sin(t*4+j*.5);yy=-18+40*t;zz=3*math.cos(t*5+j);pts.extend([(xx-1.4,yy,zz),(xx+1.4,yy,zz+.5)])
   b.mesh(pts,[v for n in range(69) for v in (n*2,n*2+1,n*2+2,n*2+1,n*2+3,n*2+2)],a)
  b.tube([(13+3*math.cos(t),-10+t*2.1,3*math.sin(t)) for t in np.linspace(0,math.pi*5,100)],.35,i);roots(b,(0,-19,0),c,5,10,10)
 elif k=='elodea_canadensis':
  stalk(b,(-17,-20,0),(15,23,1),c,.7)
  for j in range(6):
   p=(-13+j*5.1,-15+j*6.8,j*.1)
   for n in range(3):t=n*math.tau/3+j*.15;blade(b,p,(p[0]+10*math.cos(t),p[1]+4*math.sin(t),p[2]+3*math.sin(t)),2,a,i,curl=1.4)
  roots(b,(-17,-20,0),c,3,8,8)
 elif k=='ceratophyllum_demersum':
  stalk(b,(-23,-8,0),(22,9,1),c,.55)
  for j in range(5):
   x=-17+j*9;y=-6+j*3.5
   for n in range(6):
    t=n*math.tau/6;mid=(x+6*math.cos(t),y+6*math.sin(t),1);b.tube([(x,y,0),mid],.35,a)
    for off in (-.3,.3):b.tube([mid,(x+13*math.cos(t+off),y+13*math.sin(t+off),1.5)],.3,i if n%3==0 else a)
 elif k=='myriophyllum_spicatum':
  stalk(b,(-9,-19,0),(8,19,0),i,.55)
  for j,(p,end,ang) in enumerate([((-5,-8,0),(-22,12,0),0),((0,0,0),(19,20,0),0),((4,9,0),(-9,28,0),0)]):frond(b,p,end,10,a,c,9)
  roots(b,(-9,-19,0),c,3,8,8)
 elif k=='cabomba_caroliniana':
  stalk(b,(-2,-19,0),(1,20,0),c,.55)
  for y,side in [(-8,-1),(8,1)]:
   for n in range(17):
    t=-1.35+n*.168;end=(side*(5+13*math.cos(t)),y+13*math.sin(t),1);mid=(side*(3+7*math.cos(t)),y+7*math.sin(t),.5);b.tube([(0,y,0),mid,end],.28,a)
    b.tube([mid,(end[0]+side*2,end[1]+1,1.3)],.25,i)
  roots(b,(-2,-19,0),c,3,8,7)
 elif k=='rotala_rotundifolia':
  for j,(x,y,tilt) in enumerate([(-8,23,.4),(9,15,-.3)]):
   q=_Builder(a);stalk(q,(0,-19,0),(0,y,0),a,.5)
   for n in range(10):
    yy=-15+n*(y+12)/10
    for side in (-1,1):blade(q,(0,yy,0),(side*7,yy+3,side*1.5),1.8,C('A8596E') if n>5 else C('6F9D53'),i,curl=.7)
   place(b,q,(x,0,0),(0,0,tilt))
  roots(b,(0,-20,0),c,4,8,12)
 else:_original_aquatic(b,k,a,i,c)

def _epiphyte(b,k,a,i,c):
 if k=='vittaria_lineata':
  # Fewer representative strap leaves, broad enough to expose their real curved face.
  for j in range(7):
   x=-10+j*3.3;blade(b,(x*.4,20,0),(x,-24-j%2*4,4),1.05,a,i,curl=4)
  b.tube([(-6,20,0),(0,22,0),(6,20,0)],1.3,c);roots(b,(0,20,0),c,4,9,10)
 elif k=='ophioderma_pendulum':
  for j in range(3):
   x=-9+j*9;blade(b,(0,21,0),(x,-5,1),4.5,a,i,curl=2)
   for side in (-1,1):blade(b,(x,-1,1),(x+side*7,-27-j%2*3,4),2.8,a,i,curl=2)
  roots(b,(0,21,0),c,4,8,10)
 elif k=='schlumbergera_truncata':
  for j in range(3):
   x=-11+j*11;yy=19
   for n in range(3):
    end=(x+(-1)**j*5,yy-13,2);blade(b,(x,yy,0),end,4.5,a,i,lobes=3,curl=1);x=end[0];yy=end[1]
  roots(b,(0,21,0),c,4,8,10)
 elif k=='peperomia_prostrata':
  for j in range(3):
   x=-13+j*13;stalk(b,(x,20,0),(x+3,-24,2),c,.3)
   for n in range(6):
    yy=16-n*7;xx=x+(-1)**n*4;b.ball((xx,yy,2),(4.5,3.5,.9),a)
    for off in (-1.5,1.5):b.tube([(xx-3,yy+off,3),(xx,yy+off+.4,3),(xx+3,yy+off,3)],.2,i)
    b.tube([(xx,yy-3,3),(xx,yy+3,3)],.2,i)
 else:_original_epiphyte(b,k,a,i,c)

# Large diagnostic flowers replace the repeated host rail / upright skewer scene.
def _parasite(b,k,a,i,c):
 if k=='hydnora_africana':
  b.ball((0,-13,-2),(8,8,7),a);b.ball((0,-7,3),(5,7,3),C('351D21'))
  for j,t in enumerate((.3,2.4,4.5)):
   p=(4*math.cos(t),-6+4*math.sin(t),4);end=(22*math.cos(t),-3+22*math.sin(t),5)
   blade(b,p,end,6,a,i,curl=5)
   for u in np.linspace(.25,.85,8):
    q=np.array(p)*(1-u)+np.array(end)*u;b.tube([q,(q[0]*.82,q[1]*.82,8)],.36,i)
  b.tube([(-10,-19,-3),(-4,-17,-2),(7,-20,-3)],2,c)
 elif k=='prosopanche_americana':
  b.profile([(0,-18),(5,-18),(7,-5),(5,8),(3,8),(3,-8),(0,-8)],color=a)
  for t in (0,2.1,4.2):blade(b,(3*math.cos(t),4,3*math.sin(t)),(23*math.cos(t),17+6*math.sin(t),8*math.sin(t)),5,i,a,curl=7)
  b.tube([(-9,-20,0),(-3,-17,0),(5,-19,2),(10,-16,4)],1.8,c)
 elif k=='cynomorium_coccineum':
  q=_Builder(a);q.profile([(0,-21),(3,-21),(4,-10),(8,7),(7,20),(3,25),(0,26)],color=a)
  for j in range(180):
   t=j*2.4;y=-7+j%29;rr=7*math.sqrt(max(.1,1-((y-7)/24)**2));q.ball((rr*math.cos(t),y,rr*math.sin(t)),(.75,.7,.75),i)
  place(b,q,rot=(.15,0,-.32));roots(b,(6,-21,-1),c,3,6,7)
 elif k=='balanophora_fungosa':
  for p,sc in [((-11,-1,0),.82),((8,7,-2),1),((15,-10,5),.58)]:
   x,y,z=p;b.tube([(x*.6,-18,z),(x,y-6,z)],1.3,a);b.ball(p,(6*sc,8*sc,5*sc),a);hair(b,p,(6*sc,8*sc,5*sc),i,60)
  for p in [(-8,-18,0),(1,-17,2),(8,-20,-1)]:b.ball(p,(6,4,5),c)
 elif k=='thonningia_sanguinea':
  b.ball((0,-12,0),(8,5,6),c)
  for j in range(24):
   t=j*2.4;rr=3+j%4*2;p=(rr*.4*math.cos(t),-13+j%3,rr*.4*math.sin(t));end=(rr*math.cos(t),5+j%6*2,rr*math.sin(t));blade(b,p,end,3.7,a,i,curl=3)
  bloom(b,(0,13,4),7,5,i,a)
 elif k=='lophophytum_mirabile':
  for j in range(9):b.ball((-14+j%3*9,-12+j//3*3,j%2*3),(7,6,6),c)
  b.ball((4,5,0),(11,16,9),a)
  for j in range(65):
   t=j*2.4;y=-5+j%15*1.7;rr=10*math.sqrt(max(.1,1-((y-5)/17)**2));b.ball((4+rr*math.cos(t),y,rr*.8*math.sin(t)),(2,1.3,1.5),i)
 elif k=='helosis_cayennensis':
  for p,rot in [((-10,5,0),-.4),((11,-4,4),.55)]:
   q=_Builder(a);q.tube([(0,-19,0),(2,-9,0),(0,-3,0)],1.2,a);q.ball((0,7,0),(6,12,5),a);hair(q,(0,7,0),(6,12,5),i,100);place(b,q,p,(.1,0,rot))
  b.ball((0,-18,-2),(9,4,6),c)
 elif k=='scybalium_fungiforme':
  b.tube([(-12,-16,-2),(-3,-10,0),(0,1,0)],3,c);b.ball((0,6,0),(22,6,13),a)
  for j in range(90):
   t=j*2.4;rr=20*math.sqrt((j+.5)/90);b.ball((rr*math.cos(t),8+3*(1-rr/20),rr*.6*math.sin(t)),(1.2,1,1),i)
  for j in range(13):t=j*math.tau/13;blade(b,(0,2,0),(22*math.cos(t),2,13*math.sin(t)),2.7,a,curl=1)
 elif k=='langsdorffia_hypogaea':
  b.profile([(0,-21),(5,-21),(8,-12),(6,4),(0,5)],color=a)
  for j in range(26):
   t=j*2.4;y=-18+j%8*2.5;blade(b,(0,y,0),(8*math.cos(t),y+6,7*math.sin(t)),2.4,a,c,curl=1)
  b.ball((0,10,0),(14,7,10),i)
  for j in range(70):t=j*2.4;rr=13*math.sqrt((j+.5)/70);b.tube([(rr*math.cos(t),10,rr*.7*math.sin(t)),(rr*math.cos(t),15+2*math.sin(t),rr*.7*math.sin(t))],.45,W)
 elif k=='mitrastemon_yamamotoi':
  b.profile([(0,-18),(7,-18),(10,-7),(8,1),(5,3),(5,-7),(0,-7)],color=a)
  b.ring((0,1,0),7,1.5,i);b.profile([(0,-2),(4,-2),(4,10),(2,15),(0,15)],color=i)
  for x,y,z,sc in [(-16,-12,1,.55),(15,-16,-3,.4)]:
   b.ball((x,y,z),(7*sc,10*sc,6*sc),a);b.ball((x,y+8*sc,z),(3*sc,3*sc,3*sc),i)
  roots(b,(0,-20,0),c,3,7,9)
 elif k in ('pilostyles_thurberi','apodanthes_caseariae'):
  b.tube([(-19,-14,-5),(-8,-4,-2),(1,5,-3),(14,14,-4)],3.5,c)
  for j in range(5):b.tube([(-17+j*6,-13+j*6,-.5),(-11+j*6,-10+j*6,0)],.4,i)
  if k=='pilostyles_thurberi':
   for p,r in [((-10,-7,4),8),((7,7,3),11),((16,-7,2),6)]:bloom(b,p,5,r,a,i)
  else:
   for p,r in [((-8,-8,4),7),((8,8,4),10),((17,-6,2),5)]:
    x,y,z=p;b.ball(p,(r*.6,r*.7,2),i);bloom(b,(x,y,z+3),4,r,a,C('8D733A'))
 elif k in ('sapria_himalayana','rhizanthes_lowii'):
  n=10 if k=='sapria_himalayana' else 16;r=24 if n==10 else 29;w=5 if n==10 else 1.7
  for j in range(n):
   t=j*math.tau/n;blade(b,(5*math.cos(t),5*math.sin(t),0),(r*math.cos(t),r*math.sin(t),1),w,a,i,curl=3)
   if n==10:
    for u in (.4,.6,.8):b.ball((r*u*math.cos(t),r*u*math.sin(t),3),(1,.8,.4),i)
  b.ball((0,0,1),(8,8,4),a);b.ring((0,0,5),6,1.8,i,axis='z');b.ball((0,0,5),(3.8,3.8,.7),C('362326'));roots(b,(0,-10,-4),c,3,6,8)
 elif k=='cytinus_hypocistis':
  for x,y,z,r in [(-12,-4,0,8),(5,8,1,10),(13,-10,3,6)]:
   b.ball((x,y-6,z),(r*.65,r*.55,r*.5),a)
   for t in np.arange(4)*math.pi/2:blade(b,(x,y-6,z),(x+r*math.cos(t),y+3+r*.7*math.sin(t),z+1),3,a,curl=1)
   bloom(b,(x,y,z+4),4,r,i,W)
  roots(b,(0,-17,-3),c,3,6,8)
 elif k=='bdallophytum_americanum':
  b.tube([(-12,-22,0),(-4,-8,0),(-7,7,1),(5,22,0)],1.5,a)
  for j in range(8):
   t=j*2.4;x=-5+8*math.cos(t);y=-9+j*4;b.tube([(-6,y,0),(x,y+2,3)],.7,a);bloom(b,(x,y+3,4),5,5.8,a,i)
  b.ball((-12,-23,0),(5,3,4),c)
 elif k=='lennoa_madreporoides':
  for p,r in [((-13,-4,0),7),((0,5,1),9),((13,-5,1),7),((-5,-14,3),6),((13,11,-2),5)]:
   x,y,z=p;b.tube([(x*.5,-17,-2),(x,y-3,z)],2,a);b.ball(p,(r,r*.8,r*.7),a);bloom(b,(x,y+2,z+5),5,r*.85,i,W)
 elif k=='pholisma_sonorae':
  b.ball((-6,-15,-4),(8,7,5),c);b.tube([(-6,-13,-4),(0,-5,0)],3,a);b.ball((0,3,0),(23,10,12),a)
  for j in range(40):
   t=j*2.4;r=21*math.sqrt((j+.5)/40);x=r*math.cos(t);y=3+r*.42*math.sin(t);bloom(b,(x,y,7+4*(1-r/21)),5,3.3,i,W)
 elif k in ('orobanche_rapum_genistae','cistanche_tubulosa','lathraea_squamaria'):
  if k=='lathraea_squamaria':
   pts=[(-16,-15,0),(-10,3,0),(0,13,0),(18,12,0)]
   for j in range(7):b.ball((-16+j*3,-17+j%2,0),(3,4,3),W)
   flowers=[(-9+j*5,7+3*math.sin(j*.4),2) for j in range(5)]
  elif k=='cistanche_tubulosa':
   pts=[(10,-23,0),(3,-8,0),(-4,10,0),(-5,25,0)];flowers=[(-8+(-1)**j*7,-4+j*5,3) for j in range(6)]
   for j in range(13):y=-19+j*3;blade(b,(6-y*.2,y,0),(12-y*.2,y+7,2),3,a,i,curl=1)
  else:pts=[(-8,-23,0),(-4,-8,0),(3,7,0),(-1,24,0)];flowers=[(5+(-1)**j*8,-7+j*6,3) for j in range(5)]
  b.tube(pts,1.6 if k!='cistanche_tubulosa' else 3,a)
  for x,y,z in flowers:
   side=-1 if x<0 else 1;b.tube([(x-side*5,y+3,z-2),(x,y+3,z),(x+side*3,y-2,z+1)],2,i);bloom(b,(x+side*3,y-3,z+3),5,4.5,i,W)
  roots(b,pts[0],c,3,6,8)
 elif k in ('boschniakia_rossica','conopholis_americana'):
  for p,angle,sc in [((-7,-10,0),-.5,1),((13,-16,-3),.5,.62)]:
   q=_Builder(a);q.profile([(0,-10),(5,-10),(8,1),(5,15),(0,19)],color=a)
   for j in range(28):t=j*2.4;y=-8+j%9*2.6;blade(q,(0,y,0),(8*math.cos(t),y+7,7*math.sin(t)),2.7,i,a,curl=.8)
   place(b,q,p,(.15,0,angle),sc)
  roots(b,(0,-20,-3),c,3,6,9)
 elif k=='epifagus_virginiana':
  b.tube([(-13,-23,0),(-8,-8,0),(0,4,0),(8,24,0)],.95,a);b.tube([(0,4,0),(-13,14,0),(-18,24,1)],.75,a)
  for x,y in [(-12,-7),(-1,1),(8,10),(9,20),(-13,14),(-18,22)]:
   b.ball((x,y,2),(2.8,4,2.5),i);b.tube([(x-2,y+2,4),(x,y+3,4),(x+2,y+2,4)],.4,a)
  roots(b,(-13,-23,0),c,3,5,6)
 elif k=='viscum_album':
  b.tube([(-9,-20,-3),(-2,-15,-1),(7,-19,0)],2.4,c)
  for x,y in [(-12,9),(12,17)]:
   stalk(b,(0,-15,0),(x,y,0),a,1.1)
   for side in (-1,1):blade(b,(x,y-3,0),(x+side*10,y+10,1),3.5,a,i,curl=2)
   for dx,dy in [(-3,0),(3,1),(0,5)]:b.ball((x+dx,y+dy,4),(3.5,3.5,3),W)
 elif k=='arceuthobium_pusillum':
  b.tube([(-15,-18,-3),(-4,-12,0),(9,-15,-2)],2.6,c)
  for j in range(3):
   x=-8+j*8;end=(x+(-1)**j*6,12+j%2*8,0);b.tube([(x,-13,0),(x,0,0),end],1.4,a)
   for n in range(3):y=-3+n*7;b.ring((x,y,0),1.7,.5,i);b.ball((x+3,y+2,2),(2,3,1.8),i)
  for j in range(4):t=j*.7;blade(b,(7,-15,-2),(17+j*2,-3+j*4,0),.5,C('3A7059'),curl=1)
 elif k=='nuytsia_floribunda':
  b.tube([(-15,-22,-2),(-6,-6,-1),(5,7,0),(15,18,0)],1.4,c)
  for j in range(5):
   x=-10+j*6;y=-15+j*7;blade(b,(x,y,0),(x+(-1)**j*14,y+10,0),2,a,C('B7BC61'),curl=1)
  for x,y in [(-8,5),(7,19),(17,4)]:
   b.tube([(0,0,0),(x,y,0)],.8,c)
   for j in range(7):t=j*2.4;bloom(b,(x+5*math.cos(t),y+5*math.sin(t),3),6,4,i,YELLOW)
 elif k=='santalum_album':
  b.tube([(-12,-21,-1),(-3,-7,0),(3,12,0),(17,21,1)],1.4,c)
  for j in range(6):
   x=-6+j*4;y=-12+j*6;blade(b,(x,y,0),(x+(-1)**j*15,y+8,1),4,a,i,curl=2)
  for p in [(3,12,3),(12,20,3),(-9,2,3)]:bloom(b,p,4,4,C('984A50'),YELLOW)
  b.ball((-12,-22,0),(5,3,4),i);roots(b,(-12,-23,0),c,3,5,8)
 else:_original_parasite(b,k,a,i,c)

# Salt-marsh grass examples are close representative shoots, not thin whole clumps.
def _halophyte(b,k,a,i,c):
 if k=='armeria_maritima':
  for j in range(8):
   t=j*2.4;blade(b,(0,-20,0),(17*math.cos(t),-8+8*math.sin(t),3*math.sin(t)),1.2,a,i,curl=1)
  stalk(b,(0,-20,0),(-5,10,0),a,1);b.ball((-5,13,0),(12,10,8),i)
  for j in range(45):
   t=j*2.4;rr=11*math.sqrt((j+.5)/45);bloom(b,(-5+rr*math.cos(t),13+rr*.7*math.sin(t),5+3*(1-rr/11)),5,2.8,C('D86E9F'),W)
  stalk(b,(0,-20,0),(17,-1,-1),a,.7);b.ball((17,-1,-1),(4,5,4),i);roots(b,(0,-21,0),c,3,6,9)
 elif k=='limonium_vulgare':
  for x,y in [(-14,-7),(13,-11),(-2,-3)]:blade(b,(0,-20,-1),(x,y,0),5,a,i,curl=2)
  b.tube([(0,-19,0),(-5,-2,0),(3,12,0),(0,23,0)],1,a)
  for x,y in [(-18,7),(14,13),(-10,23),(8,28)]:
   b.tube([(-3,1,0),(x,y,0)],.7,a)
   for j in range(7):t=j*2.4;bloom(b,(x+3.2*math.cos(t),y+3.2*math.sin(t),2),5,2.6,C('9C6EC0'),W)
  roots(b,(0,-20,0),c,3,5,7)
 elif k=='plantago_maritima':
  for j in range(6):
   t=-1.2+j*.48;blade(b,(0,-21,0),(22*math.sin(t),-1+15*math.cos(t),3*math.sin(t)),1.5,a,i,curl=3)
  for p,end,r in [((-5,-20,-1),(-12,20,0),3.2),((5,-20,-2),(14,12,2),2.6)]:
   stalk(b,p,end,a,.65);b.tube([(end[0],end[1]-14,end[2]),end],r,c)
   for j in range(35):t=j*2.4;y=end[1]-13+j%12;b.ball((end[0]+r*math.cos(t),y,end[2]+r*math.sin(t)),(.75,.7,.65),i)
  roots(b,(0,-22,0),c,3,5,6)
 elif k=='triglochin_maritima':
  b.tube([(-4,-22,0),(-1,-4,0),(3,24,0)],.9,a)
  for j in range(9):
   y=-7+j*3.7;x=-1+j*.45
   for n in range(6):t=n*math.tau/6;b.ball((x+2.8*math.cos(t),y,2.8*math.sin(t)),(1.3,2.1,1.2),i if n%2 else a)
  for side in (-1,1):blade(b,(-4,-22,0),(side*18,8,1),1.1,a,i,curl=4)
  roots(b,(-4,-23,0),c,3,6,7)
 elif k=='sporobolus_alterniflorus':
  b.tube([(-17,-24,0),(-8,-7,0),(3,9,0),(13,27,0)],1,a)
  for x,y,side in [(-9,-9,-1),(0,4,1),(8,17,-1)]:
   blade(b,(x,y,0),(x+side*20,y+8,1),1.8,a,i,curl=4)
  for j in range(4):
   x=4+j*2.6;y=11+j*4;end=(x-13,y+5,0);b.tube([(x,y,0),end],.6,c)
   for n in range(7):u=(n+.5)/7;xx=x+(end[0]-x)*u;yy=y+5*u;b.ball((xx,yy+1,1),(1,2.5,.7),i)
  roots(b,(-17,-24,0),c,3,5,7)
 elif k=='distichlis_spicata':
  b.tube([(-17,-20,0),(-10,-16,0),(-3,-18,1),(6,-15,2)],1.4,c);b.tube([(-7,-17,0),(-6,0,0),(2,23,0)],.9,a)
  for j in range(9):
   y=-13+j*4;side=(-1)**j;blade(b,(-6+j*.75,y,0),(-6+j*.75+side*(14-j*.6),y+8,1),1.5,a,i,curl=1)
  for j in range(9):t=j*2.4;b.ball((3+2*math.cos(t),22+j%3*2,2*math.sin(t)),(1.6,2.5,1),c)
  roots(b,(-10,-18,0),c,3,6,7)
 elif k=='juncus_gerardii':
  for p,end in [((-4,-22,0),(-10,23,0)),((0,-22,1),(9,16,1)),((3,-22,-1),(18,9,2))]:b.tube([p,((p[0]+end[0])*.3,0,0),end],.85,a)
  blade(b,(0,-22,0),(-21,4,2),1.1,a,i,curl=4)
  for x,y in [(-10,12),(-2,18),(7,8)]:
   b.tube([(-9,9,0),(x,y,1)],.55,a)
   for j in range(7):t=j*2.4;b.ball((x+2.2*math.cos(t),y+2.2*math.sin(t),2),(1.2,1.7,1.2),C('78543E'));b.tube([(x,y,2),(x+3*math.cos(t),y+4,2)],.25,i)
  roots(b,(0,-23,0),c,4,6,8)
 elif k=='bolboschoenus_maritimus':
  b.ball((-7,-21,0),(5,4,3),c);b.tube([(-7,-20,0),(-2,-2,0),(3,18,0)],1.3,a)
  for j in range(3):blade(b,(-5,-14+j*10,0),((-1)**j*23,4+j*9,1),1.7,a,i,curl=3)
  for x,y,z,sc in [(-7,14,0,1),(5,22,0,1.1),(13,11,2,.85),(-1,10,5,.8)]:
   b.tube([(3,14,0),(x,y,z)],.7,a);b.ball((x,y,z),(3*sc,6*sc,2.7*sc),c)
   for j in range(16):t=j*2.4;b.ball((x+2.7*sc*math.cos(t),y-4*sc+j%6*1.5,z+2.2*sc*math.sin(t)),(.8,1,.7),i)
  roots(b,(-7,-22,0),c,3,5,7)
 elif k=='schoenoplectus_americanus':
  # Triangular culm is the actual stem anatomy, not an auxiliary display pedestal.
  vs=[(-2,-23,-1),(2,-23,-1),(0,-23,2),(-1,26,0),(1,26,0),(0,26,1)]
  b.mesh(vs,[0,1,2,0,3,1,1,3,4,1,4,2,2,4,5,2,5,0,0,5,3,3,5,4],a)
  for j in range(5):
   t=j*2.4;x=2+4*math.cos(t);y=12+3*math.sin(t);b.tube([(0,10,0),(x,y,0)],.5,a);b.ball((x,y,1),(2.2,4,2),c)
   for n in range(5):b.ring((x,y-3+n*1.3,1),1.8,.25,i)
  blade(b,(0,-22,0),(-18,2,1),1.6,a,i,curl=2);roots(b,(0,-24,0),c,3,6,7)
 elif k=='phragmites_australis':
  b.tube([(-10,-23,0),(-3,-5,0),(4,14,0),(6,27,0)],1.2,C('B09155'))
  for j in range(4):
   x=-8+j*3.3;y=-17+j*10;b.ring((x,y,0),1.5,.4,i);blade(b,(x,y,0),(x+(-1)**j*24,y+6,1),2.1,a,i,curl=5)
  for j in range(19):
   y=9+j*.9;spread=12*(1-(y-9)/22);side=(-1)**j;x=5+side*spread
   b.tube([(5,y-3,0),(x,y+4,0)],.55,c)
   for n in range(5):u=(n+.5)/5;b.ball((5+(x-5)*u,y-3+7*u,1),(.9,2,.7),C('D4B987'))
  roots(b,(-10,-24,0),c,3,5,7)
 elif k=='lepidium_latifolium':
  blade(b,(-4,-21,0),(-24,2,0),5,a,i,curl=2);blade(b,(-4,-18,0),(18,-5,1),4,a,i,curl=2)
  b.tube([(-4,-21,0),(0,0,0),(-7,16,0)],1,a);b.tube([(0,0,0),(15,11,0)],.8,a)
  for x,y,rr in [(-7,18,12),(15,12,8)]:
   for j in range(22):t=j*2.4;r=rr*math.sqrt((j+.5)/22);b.tube([(x,y-9,0),(x+r*math.cos(t),y+r*.3*math.sin(t),1)],.24,a);bloom(b,(x+r*math.cos(t),y+r*.3*math.sin(t),2),4,2.1,W,YELLOW)
  roots(b,(-4,-22,0),c,3,5,8)
 elif k in ('lysimachia_maritima','honckenya_peploides'):
  b.tube([(-22,-12,0),(-9,-9,0),(1,-3,1),(15,3,0),(22,12,0)],.85,c)
  for j in range(6):
   x=-18+j*7;y=-10+j*4
   for side in (-1,1):blade(b,(x,y,0),(x+side*7,y+6,1),3.2 if k=='honckenya_peploides' else 2.7,a,i,curl=1.3)
   if k=='lysimachia_maritima':bloom(b,(x+2,y-1,4),5,3.5,C('C8789F'),W)
  if k=='honckenya_peploides':
   for p in [(-17,-4,4),(3,7,4),(22,16,3)]:bloom(b,p,5,4,W,YELLOW)
  roots(b,(-16,-11,0),c,2,5,5)
 elif k=='avicennia_marina':
  b.tube([(-4,-17,0),(0,-3,0),(-7,12,0),(5,22,0)],1.7,c)
  for j in range(7):
   x=-5+j%3*5;y=-3+j*3.5;blade(b,(x,y,0),(x+(-1)**j*15,y+8,1),4.3,a,i,curl=2)
  for p,end in [((-4,-17,0),(-19,-22,0)),((-4,-17,0),(16,-21,6)),((-4,-17,0),(5,-24,-6))]:b.tube([p,end],1.3,c)
  for x,y,z in [(-18,-22,0),(-10,-21,5),(2,-24,-6),(13,-21,6),(5,-22,2)]:b.tube([(x,y,z),(x+1,y+7,z)],.7,c)
 else:_original_halophyte(b,k,a,i,c)

_readable_parasite=_parasite
def _parasite(b,k,a,i,c):
 if k!='conopholis_americana':return _readable_parasite(b,k,a,i,c)
 # Squawroot's pale crowded flower spike is one short oblique mass, not the
 # paired red scaly cones used for Boschniakia.
 q=_Builder(a);q.profile([(0,-18),(6,-18),(10,-7),(10,6),(7,17),(0,23)],color=C('B69C5B'))
 for j in range(32):
  t=j*2.4;y=-15+j%12*2.6;rr=9*math.sqrt(max(.15,1-((y-1)/24)**2));p=(rr*math.cos(t),y,rr*.8*math.sin(t))
  blade(q,p,(p[0]*1.15,y+7,p[2]*1.15),2.8,C('C9AA68'),C('927545'),curl=1)
 for j in range(11):
  t=j*2.4;y=-6+j%7*3.5;xx=8*math.cos(t);zz=7*math.sin(t)
  q.tube([(xx,y,zz),(xx*1.4,y+3,zz+2)],1.6,C('E2D79C'));bloom(q,(xx*1.4,y+3,zz+4),4,3.2,C('EEE4B5'),C('A78346'))
 place(b,q,rot=(.1,0,-.52));roots(b,(8,-20,-3),c,3,6,8)
