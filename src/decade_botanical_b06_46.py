"""b06: distinct finished preparations. CPU-authored; actual GPU review belongs to producer.
No dates, registry writes, or live group publication. Each row is one canonical food.
"""
import math
from types import MappingProxyType
import numpy as np
from calendar_catalog import ObjectSpec
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
import decade_botanical_b05_46 as h
_MEAT='''
beef_wellington|비프 웰링턴|B78338|D57B75|4D7E88|금빛 격자 페이스트리를 자른 단면의 붉은 쇠고기와 짙은 버섯층
crown_roast|크라운 로스트|91505F|E2CFAB|687C94|원형으로 세운 갈비뼈 왕관과 중앙의 빈 공간
porchetta|포르케타|C68A45|DFBF88|5D8C6A|둥근 바삭한 껍질과 허브가 말린 돼지고기 나선 단면
meatloaf|미트로프|A83C59|C99B6F|527A8B|붉은 글레이즈의 큰 직육면체 다진 고기와 떨어진 한 조각
rouladen|룰라덴|89503E|C6A07A|738E52|얇은 고기에 피클과 베이컨이 말린 세 개의 작은 롤 단면
schnitzel|슈니첼|D2A24B|E8C983|698991|가장자리가 물결치는 넓고 얇은 튀김 커틀릿
cordon_bleu|코르동 블뢰|B78338|E6C451|A95F75|절개된 두꺼운 커틀릿에서 햄과 치즈가 겹쳐 흘러나오는 단면
osso_buco|오소부코|956071|D8B67F|548E6D|가운데 커다란 골수 원형이 드러난 정강이 고기 두 덩어리
haggis|해기스|576153|B6A06B|5D8C86|부풀어 오른 주머니의 열린 부분에서 거친 곡물 내장 소가 쏟아지는 모양
steak_tartare|스테이크 타르타르|BC4B59|E7B742|60967B|거칠게 다진 붉은 고기 원통 위 움푹한 홈과 큰 노른자
carpaccio|카르파초|C75D72|E0B5A0|44876C|겹친 얇고 넓은 붉은 쇠고기 편과 흰 지방 줄무늬
bulgogi|불고기|A76A43|CBA367|589774|얇은 고기 편이 불룩하게 접혀 석쇠 위에 쌓인 구도
galbi|갈비구이|80394E|D3B58C|779956|뼈 두 줄 사이 펼쳐진 갈비살의 깊은 사선 칼집
bossam|보쌈|D1AC8A|EEE0BD|478A5C|층이 선명한 삶은 삼겹살 편과 한 장 크게 펼친 쌈 잎
jokbal|족발|92513A|CEAA7C|4C8493|윤기 있는 통족과 잘린 편의 껍질 및 힘줄 단면
lechon|레촌|B5773D|E4C287|588B82|네 다리와 코가 드러난 통구이 돼지의 긴 실루엣
smoked_brisket|훈연 브리스킷|353E53|A97460|818F62|검고 두꺼운 바크와 붉은 훈연 띠가 있는 긴 고기 슬래브
kofta|코프타|A18A45|C9AC76|559474|길쭉한 다진 고기를 평평한 금속 꼬치에 눌러 감싼 구조
steak_frites|스테이크 프리트|A65F47|E4BD55|5C879A|격자 구이 자국이 있는 두꺼운 스테이크와 키 큰 감자튀김 다발
pate_en_croute|파테 앙 크루트|B69051|D3AE95|8F5674|단단한 파이 외벽 안 다진 고기와 지방 덩어리가 박힌 네모 단면
meat_terrine|미트 테린|9E6578|DDBFA0|5C9A88|다양한 고기 입방이 반투명 젤 안에 눌린 직사각 층 단면
khorkhog|허르헉|9C7556|C5AD7C|677F85|검은 뜨거운 돌 사이 양고기와 뿌리채소를 함께 익힌 금속 통
pachamanca|파차만카|AD7352|DBC08A|688C5F|흙가마의 검은 돌과 넓게 들린 잎 아래 구운 고기 덩어리
bobotie|보보티|CBAC59|EAD59D|9B6652|노란 달걀 커스터드 막 아래 다진 고기 층이 드러난 구운 캐서롤
moussaka|무사카|9D7453|E9D7B3|795778|가지 껍질과 고기층 위 두꺼운 흰 베샤멜의 높은 사각 조각
shepherds_pie|셰퍼드 파이|A67B51|E5CA85|649274|물결무늬 감자 매시 지붕을 잘라 고기와 채소를 드러낸 파이
pigs_in_blankets|베이컨 소시지 말이|B46757|DAB38D|678D71|작은 구운 소시지를 베이컨 지방 띠가 비스듬히 감싸는 여섯 개의 말이
kokorec|코코레치|B57848|D7B58D|598487|긴 꼬챙이에 장이 촘촘히 감긴 원통과 잘린 동심원 단면
liver_onions|간과 양파 볶음|654964|C89C79|678D93|큰 두 갈래 간 조각 위 두꺼운 반투명 양파 고리
sweetbreads|스위트브레드 구이|BA9672|E1C5A1|7C935D|여러 엽으로 갈라진 둥근 흉선 조각과 구운 표면
beef_tongue|삶은 우설|C28B90|E1BBB2|568C82|뒤쪽이 두껍고 앞이 가늘어진 혀와 길이 방향의 얇은 편
'''
_POULTRY='''
roast_chicken|로스트 치킨|C68B3D|E6C68B|72955A|둥근 가슴과 묶은 두 다리 및 접힌 날개가 있는 통닭
peking_duck|베이징덕|A34F32|E3B67A|588C8E|목과 부리가 긴 매달린 구운 오리와 얇게 썬 껍질 편
confit_duck|오리 콩피|AA713C|DABD85|739356|한 개의 큰 오리 다리와 바삭한 갈색 껍질 및 밝은 뼈 끝
chicken_tandoori|탄두리 치킨|D85B36|E1A469|698C94|크게 펼친 반 마리 닭의 붉은 양념 표면과 검은 숯 자국
fried_chicken|프라이드 치킨|D1A349|E9C879|7D658D|모양이 다른 세 조각 닭튀김의 굵고 불규칙한 튀김옷
chicken_lollipop|치킨 롤리팝|BF653B|E5B47B|66958B|긴 노출 뼈 끝에 고기가 한쪽으로 모인 세 닭봉
beggars_chicken|거지닭|9D6A4C|D7BA83|598462|깨진 흙 껍질과 크게 벗긴 연잎 안에 들어 있는 통닭
 turducken|터더킨|AA794B|E3C69A|A16378|여러 겹 새 고기가 동심원으로 겹친 큰 구이 단면
 yakitori|야키토리|A47242|DDBD7B|5D966B|고기와 대파가 번갈아 꿰어진 세 개의 나무 꼬치
 chicken_feet|닭발 요리|B34645|D7A46F|5C8B8C|구부러진 세 발가락이 읽히는 양념 닭발 세 개
 poularde_en_vessie|폴라르드 앙 베시|D1B79B|F0E1BE|79769A|커다란 팽팽한 반투명 주머니 속 통닭과 묶인 윗부분
 shakshuka|샥슈카|C74437|F0DDBA|4D9568|걸쭉한 토마토와 피망 소스의 홈에 박힌 세 달걀
 eggs_benedict|에그 베네딕트|D1AC62|E5C966|8F5969|작은 빵과 햄 위 높이 쌓인 수란에 흐르는 홀랜다이즈
 scotch_egg|스카치 에그|B88B49|E7CFA0|718D6A|튀긴 고기 껍질을 자른 구형 단면 안 온전한 흰자와 노른자
 deviled_egg|데빌드 에그|E8DCC3|DEB744|9A5D79|반으로 자른 흰자배 안에 크게 짠 노란 소용돌이
 tamagoyaki|다마고야키|D8B64C|EBD88F|698E91|여러 겹 달걀 시트가 말린 긴 사각 막대와 나선 단면
 chawanmushi|차완무시|E1C991|F0E2BF|6A8E71|작은 뚜껑 잔 속 매끈한 달걀찜과 버섯 및 새우
 frittata|프리타타|CFAB49|E3CF8D|55956A|두꺼운 원반 달걀구이에서 잘려 나온 삼각 조각과 채소 단면
 savory_souffle|세이보리 수플레|C8A265|E8D2A1|81749A|골이 있는 작은 라메킨 위 높이 부푼 갈라진 달걀 반죽
 huevos_rancheros|우에보스 란체로스|C24E3D|E5C47A|4A966A|큰 토르티야 위 붉은 소스와 달걀 및 검은 콩 구역
 cilbir|츨브르|EEE1C5|D56F37|609889|흰 요구르트 골짜기에 수란 두 개와 붉은 버터의 넓은 띠
 egg_foo_young|에그 푸영|B89046|E1C67D|649671|콩나물이 뻗은 두꺼운 달걀 패티 세 개와 갈색 그레이비
 egg_curry|달걀 커리|C17936|EADAB4|4E9673|큰 삶은 달걀의 흰 반쪽을 감싼 되직한 향신료 소스
 century_egg|피단|594638|B49152|4F8A88|반투명 짙은 갈색 흰자와 회녹색 노른자의 쐐기 단면
 salted_duck_egg|소금절임 오리알|E3DFCB|D77932|738E8A|둥근 흰자 반구와 기름기 있는 선명한 주황 노른자
 cloud_egg|클라우드 에그|EAE3CF|E7BA3D|8C708E|부풀고 구불구불한 흰자 둥지 중앙의 둥근 노른자
 egg_in_a_hole|에그 인 어 홀|BC985D|ECE0BA|D9B348|사각 빵에 뚫린 큰 둥근 구멍 안 달걀과 떨어진 빵 원반
 egg_bhurji|에그 부르지|D1AE42|E5CA80|4D9874|큼직한 노란 스크램블 덩어리와 붉은 토마토 및 초록 고추
 tortang_talong|토르탕 탈롱|B88E43|DDC77E|785783|긴 가지 꼭지에서 펼쳐진 부채 모양의 달걀옷
 khai_yat_sai|카이 얏 사이|D4B451|E7D39B|5A9A76|네 모서리를 접은 달걀 꾸러미 중앙에서 보이는 고기 채소 소
 cha_trung_hap|짜 쯩 합|D0AD5D|E2C99B|788D67|노란 표면 아래 고기와 검은 목이버섯이 보이는 찐 달걀 로프
 jellied_egg|달걀 아스픽|91AAA0|EEE1BE|6D9994|투명한 원통 젤 안 온전한 삶은 달걀과 허브가 보이는 단면
'''
_SEAFOOD='''
fish_and_chips|피시 앤 칩스|CCA04B|E6CC8E|648F9B|큰 타원 생선 튀김의 벌어진 흰 살과 굵은 감자튀김
fish_en_papillote|피시 앙 파피요트|D4BE98|F0E1BA|758E69|양끝을 꼬아 열린 종이 안 분홍 생선 필레와 감귤 원반
stuffed_squid|속을 채운 오징어|D9B4A0|C99476|8C6894|속이 꽉 찬 길쭉한 오징어 몸체와 잘라낸 원형 단면
calamari|칼라마리|CAA35D|E8D3A4|6D8E8B|모양과 기울기가 다른 굵은 오징어 튀김 고리 더미
lobster_thermidor|로브스터 테르미도르|B94E44|E8CA86|59967D|길게 갈라진 붉은 랍스터 껍질 두 판 안의 구운 크림 살
 oysters_rockefeller|오이스터 록펠러|829278|D9CB9C|4F8961|길쭉한 굴 껍질 세 개 안 초록 시금치와 구운 빵가루
 escargot|에스카르고|8C755B|E1C775|4E956E|큰 나선 달팽이 껍질 안 녹색 허브 버터가 드러난 모습
 fish_pie|피시 파이|D0AD6F|E4D2AB|8B6E91|흰 생선 살과 완두콩 위 물결 감자 매시를 덮은 오븐 접시
 brandade|브랑다드|D5CEAC|EEE2C0|61958D|섬유질 생선 살이 섞인 흰 퓌레를 높게 떠낸 넓은 주걱
 gravlax|그라브락스|D98770|EBC2A0|4A8E68|초록 딜 껍질을 가진 큰 연어 필레와 얇게 펼친 주황 살 편
 rollmops|롤몹스|809DAB|D9CDB8|629780|피클 심을 감싼 은빛 청어 세 롤을 꼬치가 고정한 모양
 kippers|키퍼|AA7E49|D8BB86|638C97|나비처럼 활짝 펴진 훈제 청어와 가운데 척추 골
 bottarga|보타르가|CF8C3E|E9BE73|738D83|두 개가 붙은 납작한 어란 주머니와 얇은 주황 슬라이스
 kamaboko|가마보코|E5D8C4|E9B5B4|72988B|작은 나무판 위 반원 기둥의 매끈한 흰 생선묵과 잘린 편
 gefilte_fish|게필테 피시|C8B699|E8D9B9|729366|매끈하지 않은 큰 타원 생선 완자와 주황 당근 원반
 fish_amok|피시 아목|D5B45B|E8D394|57966D|네 모서리를 세운 바나나잎 잔 속의 노란 생선 커스터드
 otak_otak|오탁오탁|B17950|DAB77A|4D8464|길쭉하게 접은 그을린 잎을 열어 보인 얇은 생선 페이스트
 pulpo_gallega|풀포 아 가예가|B7728F|E3BBC3|AD623B|도톰한 문어 팔 단면들의 흡반과 붉은 파프리카 가루
 bacalhau_bras|바칼라우 아 브라스|D4B458|E8D290|6C926F|가느다란 감자와 흰 대구 섬유가 달걀에 엉긴 더미
 sashimi|사시미|D57781|EDC4B4|4A8D78|결과 두께가 읽히는 넓은 날생선 편이 계단처럼 선 배열
 tempura|덴푸라|D6BB76|EEE0AC|849B73|굽은 새우와 긴 채소가 바삭한 노란 튀김옷 속에 큰 부채로 펼침
 takoyaki|다코야키|B98445|DBB67A|648E83|둥근 구이 여섯 알 위 소스와 마요네즈 및 얇은 가쓰오 조각
 ankimo|안키모|D6A38C|E8CAB0|7C6D9A|둥근 아귀 간 롤의 잘린 두꺼운 편과 매끈한 주황 단면
 shirako|시라코|E6D3D4|F0E8D7|7E9A8C|가늘게 굽고 접힌 흰 이리의 복잡한 주름 덩어리
 crab_cake|크랩 케이크|B79859|E3CF9D|679983|넓고 납작한 구운 게살 패티가 갈라져 흰 섬유가 드러남
 lowcountry_boil|로컨트리 보일|B44F3E|E3B447|6B8F78|신문 위 커다란 새우와 옥수수 및 감자와 소시지를 쏟은 식사
 clambake|클램베이크|9E8B6A|E5D3A4|507F6F|검은 돌과 해초 위 조개와 옥수수를 덮었다 벗긴 천
 fish_escabeche|피시 에스카베체|A38655|DFBD83|728F98|튀긴 생선 필레와 식초에 절인 큰 양파 및 당근의 굵은 띠
 chikuwa|지쿠와|B79057|E6DCC3|658E88|속이 뚫린 긴 구운 생선묵 원통과 갈색 띠
 hanpen|한펜|EEE5D2|DCDAC8|7A9FA3|기포가 있는 부드러운 흰 사각 생선묵을 찢은 폭신한 단면
 fish_coulibiac|쿨리비아크|B98842|E8C795|C67C83|긴 구운 파이 단면 안 생선과 달걀 및 곡물이 여러 층으로 쌓임
 braised_sea_cucumber|해삼 조림|5D443B|BD8D5B|58966A|굵은 돌기가 있는 윤기 나는 해삼 두 개와 길고 큰 대파
'''
_PRESERVED='''
kimchi|배추김치|C84A34|E6B976|538C64|길게 펼친 붉은 배춧잎과 반 포기가 발효 옹기 가장자리에 걸친 모양
sauerkraut|사우어크라우트|C8C48F|EBDFB5|7B99A0|긴 연노랑 양배추 실이 눌린 발효 통과 누름돌
umeboshi|우메보시|B84857|E19188|6F8E7B|주름진 붉은 매실이 대나무 채반에서 마르는 장면
 takuan|다쿠안|DFBF45|EBD57E|678F9A|겨에 묻힌 긴 노란 무와 두꺼운 반달 단면
 torshi|토르시|B89B66|DCCB9B|5D8D84|유리병 안 큰 콜리플라워와 당근 및 오이가 층을 이룬 절임
 preserved_lemon|소금절임 레몬|D4B137|E8D58C|668E99|깊게 네 갈래 칼집 난 레몬에 흰 소금이 박힌 항아리
 pickled_walnut|호두 피클|50423B|A19A72|648E83|잘린 검은 연호두의 부드러운 속과 긴 절임 병
 natto|낫토|B79451|DFC38B|729C75|큰 콩을 들어 올릴 때 가느다란 흰 실이 이어지는 발효 콩
 tempeh|템페|DCD4AE|B69E69|68998E|흰 균사체 안 온전한 콩 알이 붙어 있는 큰 납작한 벽돌
 fermented_tofu|발효 두부|B9604C|E1C8A2|7C7397|붉은 발효액에서 건진 작은 두부 입방의 크림 단면
 tapai|타파이|DFD3B3|EFE5CC|6E9C7E|발효한 카사바 긴 토막이 잎 위에 부드럽게 갈라진 장면
 kenkey|켄키|C3B388|E5D5B1|7A9170|옥수수 껍질을 벗긴 원뿔 발효 반죽의 큰 단면
 gari|가리|D2C48E|EEE2BA|858C9C|납작한 채와 볶은 카사바의 굵은 건조 알갱이 더미
 chikwangue|치콴게|B5BE95|DBDDC0|4F8C6A|긴 잎에 단단히 묶은 발효 카사바 원통의 풀린 한쪽
 poi|포이|A27B9A|CFB5C8|6C969A|보라빛 타로 발효 퓌레의 넓고 두꺼운 주걱 자국
 surstromming|수르스트뢰밍|A29B88|D8C6A4|738E96|열린 낮은 원형 깡통 안 발효한 은빛 생선이 층을 이룸
 hakarl|하우카르틀|C6B596|E8DBBE|728E91|작은 흰 발효 상어육 입방과 거칠고 짙은 껍질이 달린 긴 원육
 shiokara|시오카라|A66F68|D9AAA1|698F91|작은 열린 병에서 들어 올린 발효 오징어의 짙은 분홍 띠
 pemmican|페미컨|745245|BC8A6C|6E8F84|마른 고기와 붉은 열매 조각이 지방에 굳은 벽돌과 부순 단면
 meat_jerky|육포|854C37|C1895C|6B8997|섬유가 길게 찢어진 얇은 마른 고기 띠가 건조대에 걸림
 salami|살라미|A65763|E7CAB2|648D82|흰 곰팡이 껍질 안 선명한 지방 입방이 박힌 긴 발효 소시지
 prosciutto|프로슈토|BD7680|E8C6AC|668F86|굽은 발굽이 달린 커다란 건조 햄과 투명하게 얇은 살 편
 bacon|베이컨|BA6B64|E7C4A6|749097|넓고 구불구불한 훈연 삼겹살 띠의 붉고 흰 지방층
 canned_meat|통조림 햄|BB8794|E2B5BE|638A91|열린 사각 깡통에서 빠져나온 모서리 둥근 분홍 고기 블록
 corned_beef|콘비프|AD737C|DBB1AC|7A936E|굵은 결의 소금절임 삶은 쇠고기와 잘린 붉은 고기 편
 blood_sausage|블러드 소시지|49333E|A37A65|729788|거의 검은 피 소시지 곡선과 곡물이 박힌 원형 단면
 mortadella|모르타델라|D4909B|EBCDB7|6C956D|매우 굵은 분홍 익힌 소시지에 커다란 흰 지방과 초록 피스타치오
 rillettes|리예트|AD8C78|E0C5A5|7A6C94|작은 도기 안 굵게 찢긴 보존 고기와 두꺼운 흰 지방 봉인막
 potted_shrimps|버터 보존 새우|D39A7F|E9CD82|6D9298|작은 투명 잔 안 분홍 새우가 노란 버터 층에 잠겨 있는 모양
 katsuobushi|가쓰오부시|704C3E|C29972|6F9590|딱딱한 검은 생선 덩어리를 대패로 밀어 얇은 부스러기가 나옴
 stockfish|스톡피시|B9AF8D|DED4B4|79979B|나무 건조대에 매단 길고 딱딱한 말린 생선의 벌어진 몸체
 fruit_leather|과일 가죽|B65764|D48E72|6A9182|얇게 말린 과일 퓌레 시트를 벗겨 길게 말아 올린 모양
'''
TABLES=[('botanical_b06_meat','육류와 내장의 완성요리',_MEAT),('botanical_b06_poultry_eggs','가금류와 알의 요리',_POULTRY),('botanical_b06_seafood','해산물의 조리 구조',_SEAFOOD),('botanical_b06_preserved','발효와 저장의 식탁',_PRESERVED)]
GROUPS={};DATA={};THEMES={}
for gid,title,table in TABLES:
 rows=[line.strip().split('|') for line in table.strip().splitlines()];GROUPS[gid]=[r[0] for r in rows]
 for k,n,a,i,c,note in rows:DATA[k]=(n,a,i,c,note);THEMES[k]=title
SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_b06_'+k,'#'+a,1,1,30,30,note) for k,(n,a,i,c,note) in DATA.items()})
COLORS=MappingProxyType({k:'#'+v[1] for k,v in DATA.items()});SUBJECT_THEMES=MappingProxyType(THEMES);EVENT_KINDS=MappingProxyType({})
def C(hx):return h._rgb(hx)
W=C('F0DDB5');D=C('49313C');G=C('4F945E');R=C('C64F42');Y=C('E5B945');WOOD=C('A67E53')
def place(b,q,pos=(0,0,0),rot=(0,0,0),scale=1):b.parts+=_copy_pose(q.finish(),rot,(scale,scale,scale),pos)
def board(b,c=WOOD,size=(54,2,36)):b.box((0,-19,0),size,c)
def disc(b,p,r,c,thick=1):h._disc(b,p,r,c,thick)
def leaf(b,p,w=7,l=25,ang=0,c=G):h._leaf(b,p,ang,w,l,c,5)
def plate(b,c,r=25):return h._plate(b,r,c)
def bowl(b,c,fill,r=21,d=13,y=-14):return h._vessel(b,r,d,y,c,fill)
def eggs(b,p,scale=1):h._egg(b,p,scale)
def beans(b,p,n,c=W,rx=16,rz=10,size=1.5):h._beans(b,p,n,c,rx,rz,size)
def dice(b,p,n,c,rx=15,rz=10,size=(3,3,3)):h._dice(b,p,n,c,rx,rz,size)
def texture(b,p,sc,c,n=45):
 for j in range(n):
  t=j*2.4;u=(j+.5)/n;y=1-2*u;r=math.sqrt(max(0,1-y*y));b.ball((p[0]+sc[0]*r*math.cos(t),p[1]+sc[1]*y,p[2]+sc[2]*r*math.sin(t)),(.7,.7,.7),c)
def scored(b,p,size,c,stroke=D,n=5):
 b.ball(p,size,c)
 for j in range(n):
  x=p[0]+(j-(n-1)/2)*size[0]*1.3/n;b.tube([(x-size[0]*.18,p[1]+size[1]*.85,p[2]-size[2]*.65),(x+size[0]*.18,p[1]+size[1],p[2]+size[2]*.65)],.45,stroke)
def cutroll(b,p,rad,length,outer,inner,axis='z'):
 q=_Builder(outer);q.profile([(0,-length/2),(rad,-length/2),(rad,length/2),(0,length/2)],color=outer);disc(q,(0,length/2+.1,0),rad*.82,inner,.5);place(b,q,p,(math.pi/2,0,0) if axis=='z' else (0,0,0))
def spiral(b,p,r,c,thick=.6,turns=2):
 b.tube([(p[0]+r*t*math.cos(t*math.tau*turns),p[1],p[2]+r*t*math.sin(t*math.tau*turns)) for t in np.linspace(.05,1,100)],thick,c)
def skin(b,p,size,a,i):
 b.ball(p,size,a);b.ball((p[0],p[1]+size[1]*.35,p[2]+size[2]*.75),(size[0]*.8,size[1]*.8,size[2]*.3),i)
def bird(b,p,a,i,scale=1,flat=False):
 q=_Builder(a);q.ball((0,0,0),(12,7 if flat else 10,17),a)
 for side in (-1,1):
  q.ball((side*11,-2,10),(6,4,9),a);q.tube([(side*13,-2,13),(side*8,-1,23)],2.4,i);q.ball((side*12,0,-4),(4,3,9),a)
 q.tube([(-8,0,22),(8,0,22)],.7,W);place(b,q,p,scale=scale)
def grains(b,p,n,c,rx=16,rz=10):
 for j in range(n):
  t=j*2.4;f=math.sqrt((j+.5)/n);b.ball((p[0]+rx*f*math.cos(t),p[1]+(j%3)*.4,p[2]+rz*f*math.sin(t)),(.6,.45,1.4),c)
def fish(b,p,a,i,sc=1,open=False):
 q=_Builder(a);q.ball((0,0,0),(6 if not open else 11,2,22),a);q.wedge([(-7,-22),(7,-22),(0,-13)],1.4,a)
 if open:
  for side in (-1,1):q.ball((side*5,1,0),(4.5,1.3,18),i)
 else:q.ball((0,1.5,16),(4,2,6),a);q.ball((2.5,2.5,18),(1,.4,1),D)
 q.tube([(0,2,-17),(0,2,16)],.6,W)
 for j in range(8):q.tube([(-4,2,-13+j*4),(4,2,-11+j*4)],.35,W)
 place(b,q,p,scale=sc)
def prawn(b,p,c,sc=1):
 q=_Builder(c);pts=[(8*math.cos(t),0,8*math.sin(t)) for t in np.linspace(.1,4.8,45)];q.tube(pts,2.3,c)
 for j in range(7):t=.3+j*.6;q.tube([(7*math.cos(t),2,7*math.sin(t)),(9*math.cos(t),2,9*math.sin(t))],.3,W)
 q.wedge([(-5,-8),(-1,-8),(-7,-12)],1,c);place(b,q,p,scale=sc)
def shell(b,p,outer,inside,scale=1,tilt=.2):
 q=_Builder(outer);q.ball((0,0,0),(8,1.5,13),outer);q.ball((0,1.5,0),(6.5,.6,11),inside)
 for j in range(5):q.tube([(-5+j*2.5,1,-10),(-7+j*3.5,1,9)],.25,W)
 place(b,q,p,(tilt,0,0),scale)
def _meat(b,k,a,i,c):
 if k=='beef_wellington':
  cutroll(b,(0,-4,0),15,32,a,D);q=_Builder(a);disc(q,(0,0,0),12,D,1);disc(q,(0,1,0),10,i,1);place(b,q,(0,-4,17),(math.pi/2,0,0))
  for j in range(7):b.tube([(-11,7,-13+j*4),(0,12,-9+j*4),(11,7,-5+j*4)],.7,W)
  cutroll(b,(19,-9,16),13,5,a,i)
 elif k=='crown_roast':
  for j in range(11):
   t=j*math.tau/11;x=17*math.cos(t);z=17*math.sin(t);b.ball((x,-9,z),(5,7,5),a);b.tube([(x,-4,z),(x*1.2,15,z*1.2)],1.4,W);b.ball((x*1.2,15,z*1.2),(2,1.8,2),W)
  b.ring((0,-8,0),17,.7,D)
 elif k=='porchetta':
  cutroll(b,(-3,-4,-1),16,29,a,i);q=_Builder(i);disc(q,(0,0,0),14,i,.8);spiral(q,(0,1,0),13,G,1.3,2.4);place(b,q,(-3,-4,14),(math.pi/2,0,0))
  for z in (-10,0,9):b.ring((-3,-4,z),16,.5,W,axis='z')
 elif k=='meatloaf':
  b.box((-5,-7,-3),(30,20,28),a);b.box((-5,4,-3),(31,1,29),R);b.box((20,-11,5),(8,14,25),i)
  dice(b,(-5,4.8,-3),22,c,13,11,(1,.4,1));dice(b,(20,-3,5),10,D,2,10,(1,.7,1))
 elif k=='rouladen':
  for j in range(3):
   x=(j-1)*17;cutroll(b,(x,-8,j%2*5),7,23,a,i);q=_Builder(i);spiral(q,(0,1,0),5,R,.7);q.ball((0,2,0),(2,.8,3),G);place(b,q,(x,-8,12+j%2*5),(math.pi/2,0,0))
 elif k=='schnitzel':
  b.mesh([(-24,-11,-10),(-12,-8,-18),(6,-10,-16),(24,-9,-4),(17,-11,12),(0,-9,17),(-20,-10,9)],[0,1,6,1,2,6,2,3,4,2,4,5,2,5,6],a)
  for j in range(95):t=j*2.4;r=math.sqrt((j+.5)/95);b.ball((22*r*math.cos(t),-8,15*r*math.sin(t)),(.9,.7,.8),i)
  disc(b,(20,-7,-10),7,Y,2);b.tube([(16,-5,-14),(24,-5,-6)],.6,W)
 elif k=='cordon_bleu':
  for x,z,rot in [(-11,-3,-.2),(12,8,.4)]:
   q=_Builder(a);q.ball((0,0,0),(12,6,16),a);q.box((0,0,14),(17,6,3),i);q.box((0,0,16),(15,2,1.5),c);texture(q,(0,0,0),(12,6,16),W,30);place(b,q,(x,-7,z),(0,rot,0))
  b.tube([(8,-5,22),(12,-10,24),(19,-14,24)],1.7,i)
 elif k=='osso_buco':
  for x,z in [(-12,-5),(12,7)]:
   b.ball((x,-10,z),(12,5,13),a);disc(b,(x,-4,z),6,W,2);disc(b,(x,-2.7,z),3.7,Y,.7)
   for j in range(5):b.ball((x+8*math.cos(j),-4,z+8*math.sin(j)),(2,1.4,2),c)
 elif k=='haggis':
  b.ball((-4,-6,0),(18,11,14),a);b.tube([(-22,-6,0),(-27,-4,0)],2,W)
  for j in range(5):b.tube([(-17+j*6,1,-7),(-15+j*6,4,8)],.5,W)
  disc(b,(11,-2,6),8,D,1);grains(b,(17,-1,9),95,i,11,8);beans(b,(15,0,11),15,c,9,6,1)
 elif k=='steak_tartare':
  b.profile([(0,-17),(18,-17),(18,-3),(0,-3)],color=a);dice(b,(0,-2,0),85,i,17,16,(2.5,1.2,2));b.ring((0,0,0),7,2,a);b.ball((0,2,0),(5,3.5,5),Y)
  for j in range(10):b.ball((14*math.cos(j),0,13*math.sin(j)),(.7,.5,.7),G)
 elif k=='carpaccio':
  for j in range(8):
   t=j*math.tau/8;q=_Builder(a);q.ball((0,0,0),(10,.45,15),a);q.tube([(-6,.6,-11),(-1,.8,-3),(3,.6,7)],.5,i);place(b,q,(14*math.cos(t),-12+j*.12,11*math.sin(t)),(0,t,0))
  for j in range(4):leaf(b,(0,-9,0),2,15,j*1.7,G)
 elif k=='bulgogi':
  # Actual open wire grill under folded slices, no opaque platform.
  for j in range(9):b.tube([(-23+j*5,-16,-16),(-23+j*5,-16,16)],.4,c)
  for j in range(3):b.tube([(-23,-16,-15+j*15),(23,-16,-15+j*15)],.4,c)
  for j in range(11):
   t=j*2.4;x=14*math.cos(t);z=10*math.sin(t);b.tube([(x-5,-12,z-5),(x,-7,z),(x+5,-11,z+7)],2.3,a)
  for j in range(4):b.tube([(-17+j*10,-6,-12),(-11+j*10,-4,12)],.7,G)
 elif k=='galbi':
  b.box((0,-9,0),(38,9,29),a)
  for x in (-13,0,13):b.tube([(x,-9,-19),(x,-9,19)],1.6,W)
  for j in range(7):b.tube([(-19+j*6,-3,-14),(-9+j*5,-3,14)],.6,D);b.tube([(-19+j*6,-3,14),(-9+j*5,-3,-14)],.55,D)
 elif k=='bossam':
  leaf(b,(-5,-15,-12),18,42,.2,G)
  for j in range(6):
   x=-18+j*7;b.box((x,-7,3),(5,10,21),a);b.box((x,-2,3),(5,2,21),W);b.box((x,-6,3),(5,2,21),W)
  b.tube([(-24,-8,-12),(-8,-2,-8),(4,-4,-12)],1.1,R)
 elif k=='jokbal':
  b.ball((-9,-4,-4),(14,11,19),a);b.ball((-7,-9,17),(10,6,9),a)
  for j in range(4):
   q=_Builder(a);q.ball((0,0,0),(9,2,12),a);q.ball((0,1,1),(6,.7,9),i);q.ball((0,2,1),(2,.5,5),W);place(b,q,(15+j*2,-12+j*2,-9+j*8),(0,j*.25,0))
 elif k=='lechon':
  b.ball((0,-3,0),(11,9,25),a);b.ball((0,-4,27),(7,6,8),a);b.ball((0,-3,34),(5,3,2),i)
  for x in (-7,7):
   for z in (-15,15):b.tube([(x,-5,z),(x*1.6,-11,z+5)],2.6,a)
  for x in (-5,5):b.wedge([(x-3,23),(x+3,23),(x,31)],6,a,-1)
  b.tube([(0,0,-23),(1,3,-29),(-2,4,-31),(0,4,-29)],.8,a)
 elif k=='smoked_brisket':
  b.box((-8,-6,-3),(29,19,31),a);b.box((-8,-3,13),(26,13,1),i);b.box((-8,4,13),(27,1.5,1),R)
  for j in range(4):b.box((13+j*3,-11+j*.5,4),(2.2,14,27),i);b.box((13+j*3,-4+j*.5,4),(2.2,1,27),R)
  texture(b,(-8,-6,-3),(15,10,16),D,70)
 elif k=='kofta':
  for j in range(3):
   q=_Builder(a);q.box((0,0,0),(2,2,53),c);scored(q,(0,1,0),(5,4,17),a,i,5);place(b,q,((j-1)*16,-10,j%2*4),(0,(j-1)*.12,0))
 elif k=='steak_frites':
  scored(b,(-10,-9,0),(16,6,20),a,D,6)
  for j in range(14):
   q=_Builder(Y);q.box((0,0,0),(2.4,3,24),Y);place(b,q,(17+(j%4)*2,-12+j//4*2,(-1)**j*4),(0,(j-7)*.12,.03*j))
 elif k=='pate_en_croute':
  b.box((-7,-6,-3),(29,22,30),a);b.box((-7,-4,13),(23,17,1),i)
  for j in range(12):b.box((-16+j%4*6,-9+j//4*5,14),(2,2,1),W)
  b.box((18,-9,6),(9,17,24),a);b.box((18,-8,18),(6,12,1),i)
  for j in range(3):b.profile([(0,0),(2,0),(2,3),(0,3)],(-15+j*9,6,-3),D)
 elif k=='meat_terrine':
  b.box((-8,-6,0),(25,22,29),i)
  for j in range(22):b.box((-19+j%5*5,-13+j//5*4,15),(3,2,1),a if j%2 else W,angle=j*.3)
  b.box((17,-10,5),(12,15,27),i);dice(b,(17,-1,5),12,a,4,10,(3,.8,3));b.box((-8,6,0),(25,1,29),c)
 elif k=='khorkhog':
  b.profile([(0,-23),(18,-23),(20,5),(17,8),(16,5),(16,-18),(0,-18)],color=c)
  for j in range(10):b.ball((13*math.cos(j),3+j%2*4,12*math.sin(j)),(5,3,5),D if j%2 else a)
  for j in range(3):b.ball((-12+j*12,8,0),(3,4,4),i)
  b.ring((0,11,0),22,.8,c)
 elif k=='pachamanca':
  for j in range(12):b.ball((22*math.cos(j),-15,18*math.sin(j)),(5,3,5),D)
  for j in range(4):leaf(b,(0,-14,0),10,31,j*math.tau/4,G)
  for j in range(6):scored(b,(13*math.cos(j),-7,10*math.sin(j)),(7,4,6),a,i,3)
  leaf(b,(-17,1,-15),13,35,-.5,c)
 elif k=='bobotie':
  b.box((-5,-10,0),(38,14,29),D);b.box((-5,-1,0),(38,3,29),a)
  for j in range(3):leaf(b,(-14+j*10,2,0),2,10,.3,G)
  b.box((20,-12,16),(11,13,17),D);b.box((20,-4,16),(11,2,17),a);dice(b,(-5,-3,0),30,i,16,12,(2,.7,2))
 elif k=='moussaka':
  for y,col,ht in [(-16,a,5),(-11,D,2),(-8,i,5),(-3,a,4),(2,W,7)]:b.box((0,y,0),(34,ht,25),col)
  for j in range(4):b.tube([(-17,-10,-9+j*6),(17,-10,-9+j*6)],.8,c)
  dice(b,(0,6,0),22,a,14,10,(1,.4,1))
 elif k=='shepherds_pie':
  b.box((-6,-12,-3),(35,12,28),a);dice(b,(-6,-4,-3),25,G,14,10,(2,1,2))
  for j in range(10):b.tube([(-21+j*3.5,0,-17),(-19+j*3.5,2,0),(-21+j*3.5,0,11)],1.6,i)
  b.box((20,-12,13),(12,11,17),a)
  for j in range(4):b.tube([(15+j*3,-4,5),(16+j*3,-2,20)],1.4,i)
 elif k=='pigs_in_blankets':
  for j in range(6):
   q=_Builder(a);q.ball((0,0,0),(4,3,10),a)
   for yy,col in [(0,i),(.6,a)]:q.tube([(4.1*math.cos(v),3.1*math.sin(v),-8+16*n/79) for n,v in enumerate(np.linspace(0,math.tau*2.2,80))],.9,col)
   place(b,q,(-15+j%3*15,-10+j//3*3,-9+j//3*18),(0,(j-2)*.08,0))
 elif k=='kokorec':
  b.tube([(-29,-4,0),(29,-4,0)],1.3,c)
  for j in range(26):b.tube([(-22+j*1.7,-4+8*math.cos(t),8*math.sin(t)) for t in np.linspace(0,math.tau,60)],.8,a,True)
  q=_Builder(i);disc(q,(0,0,0),9,i,2);spiral(q,(0,1.5,0),8,a,.8,3);place(b,q,(18,-12,15),(.3,0,0))
 elif k=='liver_onions':
  b.ball((-7,-10,-3),(18,4,14),a);b.ball((14,-11,9),(10,3,11),a)
  for j in range(5):b.ring((-18+j*8,-3,(-1)**j*5),5+j%2,.7,i)
 elif k=='sweetbreads':
  for j in range(7):
   t=j*2.4;b.ball((13*math.cos(t),-8+j%2*3,10*math.sin(t)),(6,4,7),a);texture(b,(13*math.cos(t),-8+j%2*3,10*math.sin(t)),(6,4,7),i,12)
  for j in range(3):leaf(b,(-10+j*10,-1,0),2,10,j,G)
 elif k=='beef_tongue':
  b.ball((-7,-8,-4),(10,6,21),a);b.ball((-7,-10,17),(7,4,10),a);b.tube([(-7,-2,-20),(-7,-1,9),(-7,-5,23)],.5,i)
  for j in range(5):b.ball((9+j*3,-12+j*.7,-5+j*5),(5,.8,12),i)
def _poultry(b,k,a,i,c):
 if k=='roast_chicken':
  bird(b,(0,-6,0),a,i);b.tube([(-7,-4,21),(0,0,20),(7,-4,21)],.7,W)
  for j in range(4):b.ball((16*math.cos(j),-14,17*math.sin(j)),(4,3,5),Y)
 elif k=='peking_duck':
  q=_Builder(a);q.ball((0,0,0),(10,8,20),a);q.tube([(0,0,18),(0,7,24),(0,19,25)],3,a);q.ball((0,21,25),(4,3,5),a);q.ball((0,20,31),(3,1,4),i)
  for x in (-7,7):q.tube([(x,-2,-15),(x*1.4,-3,-25)],2,a)
  place(b,q,(-8,2,0),(0,0,.5));b.tube([(-14,21,20),(-14,29,20),(-6,29,20)],.5,c)
  for j in range(5):b.ball((17+j,-15,-5+j*6),(6,.6,8),i);b.ball((17+j,-14.2,-5+j*6),(5,.3,7),a)
 elif k=='confit_duck':
  scored(b,(-5,-8,0),(14,5,17),a,D,6);b.ball((9,-6,10),(7,4,9),a);b.tube([(12,-5,14),(21,0,24)],2.3,W);b.ball((22,1,25),(3,2,2),W)
  for j in range(3):b.ball((-17+j*8,-13,-18),(4,3,5),Y)
 elif k=='chicken_tandoori':
  bird(b,(0,-9,0),a,i,1.1,True)
  for j in range(13):b.ball((14*math.cos(j),-1,17*math.sin(j)),(2,.5,3),D)
  for j in range(2):disc(b,((-1)**j*22,-8,-4),6,Y,2)
 elif k=='fried_chicken':
  for x,y,z,sc in [(-14,-9,-4,(9,6,14)),(10,-10,10,(11,5,11)),(9,-2,-13,(7,9,9))]:
   b.ball((x,y,z),sc,a);texture(b,(x,y,z),sc,i,75)
  b.tube([(-16,-8,6),(-22,-6,16)],1.8,W)
 elif k=='chicken_lollipop':
  for j in range(3):
   x=(j-1)*17;b.tube([(x,-12,0),(x+2,14,3)],1.5,W);b.ball((x,-8,0),(7,7,8),a);texture(b,(x,-8,0),(7,7,8),i,35);b.ball((x+2,15,3),(2,2,2),W)
 elif k=='beggars_chicken':
  for j in range(5):
   t=j*math.tau/5;b.wedge([(17*math.cos(t),17*math.sin(t)),(29*math.cos(t-.25),23*math.sin(t-.25)),(30*math.cos(t+.25),23*math.sin(t+.25))],3,a,-15)
  for j in range(3):leaf(b,(0,-14,-5),14,39,j*2.1,G)
  bird(b,(0,-7,0),i,W,.8)
 elif k=='turducken':
  cutroll(b,(-6,-3,-2),18,28,a,i)
  q=_Builder(i);disc(q,(0,0,0),16,i,1)
  for rr,col in [(12,c),(9,W),(6,a),(3,c)]:disc(q,(0,1+(16-rr)*.1,0),rr,col,.7)
  place(b,q,(-6,-3,13),(math.pi/2,0,0));cutroll(b,(19,-12,13),14,5,a,c)
 elif k=='yakitori':
  for j in range(3):
   q=_Builder(a);q.tube([(0,0,-26),(0,0,27)],.5,WOOD)
   for n in range(6):q.box((0,0,-17+n*7),(6,5,5),a if n%2==0 else G,angle=n*.3)
   place(b,q,((j-1)*15,-10,j%2*6),(0,(j-1)*.15,0))
 elif k=='chicken_feet':
  for j in range(3):
   q=_Builder(a);q.tube([(0,0,-13),(0,2,0)],2.4,a)
   for n in range(3):q.tube([(0,2,0),((n-1)*5,0,8),((n-1)*6,2,13)],1.25,a)
   q.tube([(0,1,-1),(-5,-1,-5)],.9,a)
   for n in range(3):q.tube([((n-1)*5-1,1,7),((n-1)*5,1.8,8),((n-1)*5+1,1,8)],.25,i)
   place(b,q,((j-1)*17,-10,j%2*10),(0,(j-1)*.25,0))
 elif k=='poularde_en_vessie':
  # Open cutaway opaque wall lets the actual bird remain visible.
  for j in range(11):
   t=j*math.pi/10;b.tube([(23*math.cos(t),-15,16*math.sin(t)),(20*math.cos(t),9,15*math.sin(t)),(8*math.cos(t),24,5*math.sin(t))],1.6,a)
  bird(b,(0,-7,0),i,W,.78);b.tube([(-8,24,0),(0,28,0),(8,24,0)],2,a);b.tube([(-10,25,0),(10,25,0)],.6,c)
 elif k=='shakshuka':
  y=bowl(b,C('644B55'),a,24,8,-15)
  for j in range(3):eggs(b,(13*math.cos(j*2.1),y+1,11*math.sin(j*2.1)),1)
  for j in range(12):b.box((18*math.cos(j),y+1,16*math.sin(j)),(3,2,4),G,angle=j)
  b.tube([(22,-12,0),(32,-12,0),(34,-10,0)],1,C('644B55'))
 elif k=='eggs_benedict':
  for x,z in [(-13,-2),(13,5)]:
   disc(b,(x,-14,z),10,a,5);disc(b,(x,-10,z),9,c,1);b.ball((x,-5,z),(8,4,8),W);b.ball((x,-1,z),(7,.6,7),i);b.tube([(x+5,-1,z),(x+8,-5,z+2),(x+9,-8,z+3)],1.2,i)
 elif k=='scotch_egg':
  b.ball((-12,-4,-3),(12,14,12),a);texture(b,(-12,-4,-3),(12,14,12),i,80)
  q=_Builder(a);disc(q,(0,0,0),13,a,5);disc(q,(0,3,0),10,D,.7);disc(q,(0,3.8,0),7,W,.8);disc(q,(0,4.7,0),4,Y,.6);place(b,q,(14,-7,10),(.8,0,0))
 elif k=='deviled_egg':
  for j in range(4):
   x=-20+j*13;z=(-1)**j*6;b.ball((x,-11,z),(6,2,9),W)
   b.tube([(x+3*(1-t)*math.cos(t*math.pi*6),-8+5*t,z+4*(1-t)*math.sin(t*math.pi*6)) for t in np.linspace(0,1,65)],1.2,i)
   b.ball((x,-2,z),(.7,.4,.7),R)
 elif k=='tamagoyaki':
  b.box((-8,-5,0),(25,16,28),a)
  for j in range(5):b.tube([(-19,-10+j*3,15),(-14,-12+j*3,15),(3,-11+j*3,15),(5,-8+j*3,15)],.5,i)
  for j in range(3):b.box((12+j*5,-10+j,6),(4,14,24),a);b.tube([(10+j*5,-5+j,18),(14+j*5,-5+j,18)],.4,i)
 elif k=='chawanmushi':
  y=bowl(b,c,a,15,27,-5);b.profile([(0,0),(15,0),(16,2),(12,4),(0,4)],(-16,16,-9),c);b.ball((-16,22,-9),(3,2,3),c)
  b.ball((-4,y+1,0),(5,1,4),D);prawn(b,(5,y+2,2),R,.65);leaf(b,(-5,y+1,-6),2,8,.3,G)
 elif k=='frittata':
  from decade_botanical_b04_46 import _sector
  _sector(b,23,9,.45,math.tau-.45,a)
  for j in range(14):b.box((16*math.cos(j),10,15*math.sin(j)),(3,1.4,4),G if j%2 else R,angle=j)
  q=_Builder(a);_sector(q,23,9,-.4,.4,a);place(b,q,(15,-7,16),(0,.25,0),.8)
 elif k=='savory_souffle':
  b.profile([(0,-20),(14,-20),(16,0),(0,0)],color=c)
  for j in range(18):t=j*math.tau/18;b.tube([(13*math.cos(t),-19,13*math.sin(t)),(15*math.cos(t),-1,15*math.sin(t))],.5,W)
  b.ball((0,1,0),(16,12,16),a)
  for j in range(7):t=j*2.4;b.ball((10*math.cos(t),8,10*math.sin(t)),(5,5,5),i)
  b.tube([(-12,7,0),(-4,11,3),(3,9,1),(11,8,5)],.65,D)
 elif k=='huevos_rancheros':
  disc(b,(0,-16,0),25,i,1.5);b.ball((0,-14,0),(21,.9,20),a);eggs(b,(-6,-12,0),1.6);beans(b,(15,-11,5),22,D,6,12,1.7);leaf(b,(-17,-11,-12),3,12,.2,G)
 elif k=='cilbir':
  # Broad uneven yogurt bed, no plate silhouette.
  for j in range(6):b.ball((12*math.cos(j),-14,10*math.sin(j)),(11,1.5,11),W)
  for x in (-10,10):b.ball((x,-10,0),(9,4,10),W);b.ball((x+2,-7,3),(3.5,.8,3.5),Y)
  b.tube([(-20,-10,-7),(-5,-9,-5),(4,-11,9),(21,-10,13)],1.4,i)
 elif k=='egg_foo_young':
  for j in range(3):
   x=(j-1)*15;z=j%2*10;b.ball((x,-12+j*2,z),(11,3.5,12),a);b.ball((x,-8+j*2,z),(8,.5,8),D)
   for n in range(6):b.tube([(x-10+n*4,-9+j*2,z-12),(x-5+n*3,-6+j*2,z+12)],.4,W)
 elif k=='egg_curry':
  b.ball((0,-17,0),(24,1.6,21),a)
  for j in range(4):eggs(b,(-16+j*10,-12,(-1)**j*7),1.2)
  for j in range(6):leaf(b,(16*math.cos(j),-10,14*math.sin(j)),2,8,j,G)
 elif k=='century_egg':
  b.ball((-13,-7,-5),(9,12,9),a)
  for j in range(3):
   q=_Builder(a);q.wedge([(-6,-8),(6,-8),(0,11)],5,a);q.ball((0,5,1),(4,.5,5),C('79816A'));place(b,q,(8+j*8,-10,j*6),(0,.25*j,0))
  for j in range(4):b.tube([(-20+j*3,-5,-7),(-17+j*3,2,-3)],.35,C('B9A66B'))
 elif k=='salted_duck_egg':
  for j in range(2):
   x=(-1)**j*12;b.ball((x,-10,0),(11,4,13),W);b.ball((x,-5,0),(6,2.5,7),i)
  q=_Builder(W);q.ball((0,0,0),(8,11,8),W);place(b,q,(0,3,-14),scale=.8)
  grains(b,(1,-12,18),26,W,7,4)
 elif k=='cloud_egg':
  for j in range(14):
   t=j*2.4;r=15*math.sqrt((j+.5)/14);b.ball((r*math.cos(t),-10+j%2*2,r*math.sin(t)),(6,4,6),W)
  b.ball((0,-4,0),(7,3.6,7),i)
 elif k=='egg_in_a_hole':
  b.box((0,-13,0),(42,4,34),a)
  # Rectangular frame made from four strips gives a real open hole, not a painted circle.
  b.box((0,-10,-12),(37,1,7),W);b.box((0,-10,12),(37,1,7),W)
  for x in (-15,15):b.box((x,-10,0),(7,1,17),W)
  b.ball((0,-10,0),(12,.8,11),W);b.ball((1,-8,0),(5,2,5),Y);disc(b,(25,-13,14),8,a,3)
 elif k=='egg_bhurji':
  for j in range(38):
   t=j*2.4;r=19*math.sqrt((j+.5)/38);b.ball((r*math.cos(t),-10+j%4,r*.7*math.sin(t)),(3.5,2,3),a)
  dice(b,(0,-5,0),18,R,17,11,(2,1.5,2))
  for j in range(6):b.ring((-14+j*6,-4,(-1)**j*7),1.4,.4,G)
 elif k=='tortang_talong':
  b.mesh([(-7,-12,-20),(6,-12,-20),(22,-11,5),(19,-11,19),(-18,-11,20),(-24,-11,4)],[0,1,2,0,2,3,0,3,4,0,4,5],a)
  b.tube([(0,-10,-28),(0,-8,-18)],2,G)
  for j in range(10):b.tube([(-3+j*.7,-10,-18),(-20+j*4,-8,13)],.6,c)
  texture(b,(0,-12,2),(19,2,16),i,50)
 elif k=='khai_yat_sai':
  b.box((0,-11,0),(29,7,25),a)
  for x,z in [(-14,0),(14,0),(0,-12),(0,12)]:b.wedge([(x-8,z-8),(x+8,z-8),(0,0)],3,i,-5)
  dice(b,(0,-2,0),28,R,6,6,(2,1.6,2));beans(b,(0,-1,0),15,G,6,6,1)
 elif k=='cha_trung_hap':
  b.box((-6,-6,0),(32,20,27),i);b.box((-6,5,0),(32,2,27),a)
  for j in range(14):b.tube([(-20+j%5*6,-12+j//5*5,14),(-17+j%5*6,-10+j//5*5,14)],.7,D)
  b.box((20,-11,11),(10,14,24),i);b.box((20,-3,11),(10,2,24),a)
 elif k=='jellied_egg':
  # Cutaway aspic wall, front left open to make the egg and suspended herbs visible.
  b.profile([(0,-18),(17,-18),(17,-16),(0,-16)],color=a)
  for j in range(10):t=j*math.pi/9;b.tube([(16*math.cos(t),-16,16*math.sin(t)),(16*math.cos(t),12,16*math.sin(t))],1.1,a)
  b.ball((0,-4,0),(9,12,9),W);disc(b,(0,8,0),15,a,1)
  for j in range(5):leaf(b,(12*math.cos(j),-8,12*math.sin(j)),2,8,j,G)
def _seafood(b,k,a,i,c):
 if k=='fish_and_chips':
  b.ball((-8,-8,0),(12,5,25),a);texture(b,(-8,-8,0),(12,5,25),i,90);b.ball((-5,-5,17),(7,2,9),W)
  for j in range(12):
   q=_Builder(Y);q.box((0,0,0),(3,3,22),Y);place(b,q,(15+j%3*4,-13+j//3*2,-5+j%2*8),(0,.15*(j-5),0))
 elif k=='fish_en_papillote':
  # Open crumpled baking paper is part of this cooking method.
  b.mesh([(-24,-15,-19),(24,-15,-19),(24,-15,19),(-24,-15,19),(-31,-1,0),(31,-1,0)],[0,1,2,0,2,3,0,3,4,1,5,2],a)
  b.ball((0,-11,0),(10,3,20),C('D78C7B'))
  for j in range(4):disc(b,(-4+j*3,-6,-10+j*7),5,Y,1);leaf(b,(5,-5,-10+j*6),1.6,9,.3,G)
  for x in (-30,30):b.tube([(x-2,-2,-4),(x+2,3,1),(x-1,0,5)],1,W)
 elif k=='stuffed_squid':
  b.ball((-8,-6,-5),(9,5,21),a);b.wedge([(-17,-18),(1,-18),(-8,-29)],1.5,a,-8)
  for j in range(5):b.tube([(-8,-6,15),(-17+j*4,-8,24),(-19+j*5,-6,30)],.8,a)
  for j in range(3):
   q=_Builder(a);disc(q,(0,0,0),8,a,3);disc(q,(0,2,0),6.4,i,1);grains(q,(0,2.8,0),14,W,5,5);place(b,q,(13+j*5,-11,1+j*8),(.2,0,0))
 elif k=='calamari':
  for j in range(9):
   q=_Builder(a);q.ring((0,0,0),5+j%3,1.8,a);texture(q,(0,0,0),(6,1.5,6),i,20);place(b,q,(16*math.cos(j*2.4),-12+j%3*3,12*math.sin(j*2.4)),(.3*(j%3),.2*j,.1*j))
 elif k=='lobster_thermidor':
  for x in (-10,10):
   shell(b,(x,-10,0),a,i,1.5,.05);b.ball((x,-7,0),(6,.6,15),Y)
   for j in range(7):b.tube([(x-5,-5,-12+j*4),(x+5,-5,-11+j*4)],.4,WOOD)
   for j in range(4):b.box((x,-9,-18-j*2),(12-j*2,2,2),a)
  b.ball((-20,-12,20),(5,2,8),a);b.ball((20,-12,20),(5,2,8),a)
 elif k=='oysters_rockefeller':
  for j in range(3):
   x=(j-1)*19;z=j%2*9;shell(b,(x,-13,z),a,W,1,.2);b.ball((x,-10,z),(6,1.8,9),c);grains(b,(x,-7,z),20,i,5,7)
 elif k=='escargot':
  for j in range(3):
   q=_Builder(a);q.ball((0,0,0),(8,7,9),a)
   for rr in (2.5,4.5,6.5):q.ring((0,0,7),rr,.8,i,axis='z')
   q.ball((0,-3,8),(4,2,3),G);place(b,q,((j-1)*18,-8,(-1)**j*7),(0,j*.4,0))
 elif k=='fish_pie':
  b.box((-5,-12,0),(38,12,28),i);dice(b,(-5,-4,0),28,W,16,11,(3,2,5));beans(b,(-5,-2,0),18,G,16,11,1)
  for j in range(9):b.tube([(-21+j*4,1,-14),(-19+j*4,3,0),(-21+j*4,1,14)],1.4,a)
  b.box((21,-12,14),(11,10,15),i);dice(b,(21,-5,14),8,W,4,5,(2,1,3))
 elif k=='brandade':
  q=_Builder(c);q.box((0,0,0),(20,1.5,24),c);q.tube([(0,0,-11),(0,0,-32)],1.6,WOOD);q.ball((0,4,1),(10,4,12),W)
  for j in range(16):q.tube([(-8+j,7,-6),(-6+j,8,8)],.45,i)
  place(b,q,(0,6,0),(.6,0,.15));b.ball((-12,-14,13),(15,2.5,10),W)
 elif k=='gravlax':
  b.wedge([(-23,-16),(15,-12),(23,14),(-17,17)],8,a,-14)
  for j in range(10):b.tube([(-19+j*4,-4,-13),(-12+j*3,-4,15)],.55,W)
  for j in range(5):b.ball((-16+j*8,-4,-15),(2,.5,2),G)
  for j in range(4):b.ball((10+j*5,-14,13+j*3),(9,.5,12),a)
 elif k=='rollmops':
  for j in range(3):
   x=(j-1)*17;cutroll(b,(x,-10,0),7,18,a,W)
   q=_Builder(W);spiral(q,(0,1,0),6,a,.5,2);q.ball((0,2,0),(2,.4,3),G);place(b,q,(x,-10,10),(math.pi/2,0,0));b.tube([(x,-17,0),(x,6,0)],.4,WOOD)
 elif k=='kippers':
  fish(b,(-7,-10,0),a,i,1.1,True)
  for j in range(3):b.ball((17+j*3,-13,-5+j*6),(4,.8,14),i)
 elif k=='bottarga':
  for x in (-7,7):b.ball((x,-6,-3),(7,3.5,24),a);b.tube([(x-1,-2,-21),(x,-1,10)],.35,i)
  for j in range(5):disc(b,(18+j*.8,-13+j*.8,-6+j*6),6,i,.7)
 elif k=='kamaboko':
  # Semicircular arch: physical cross-section rather than a tinted rectangular cake.
  q=_Builder(a);pts=[(-12,-16),(12,-16)]+[(12*math.cos(t),-16+12*math.sin(t)) for t in np.linspace(0,math.pi,25)]
  verts=[(x,y,z) for z in (-16,16) for x,y in pts];n=len(pts);ix=[]
  for j in range(1,n-1):ix += [0,j,j+1,n,n+j+1,n+j]
  for j in range(n):t=(j+1)%n;ix += [j,t,n+j,t,n+t,n+j]
  q.mesh(verts,ix,a);place(b,q,(-6,0,0));b.box((-6,-17,0),(29,2,35),WOOD)
  for j in range(3):b.ball((15+j*3,-12,7+j*6),(5,1,10),W)
 elif k=='gefilte_fish':
  for j in range(3):
   x=(j-1)*17;b.ball((x,-9,(-1)**j*5),(8,5,12),a);texture(b,(x,-9,(-1)**j*5),(8,5,12),W,28);disc(b,(x,-3,(-1)**j*5),4,Y,1)
 elif k=='fish_amok':
  b.box((0,-12,0),(29,5,27),G)
  for x in (-15,15):b.box((x,-5,0),(1,17,29),G)
  for z in (-14,14):b.box((0,-5,z),(29,17,1),G)
  b.ball((0,-4,0),(14,3,13),a);b.tube([(-10,1,-2),(0,1,3),(10,1,-1)],.8,W);leaf(b,(0,1,-6),2,10,.5,G)
 elif k=='otak_otak':
  for j in range(2):
   x=(-1)**j*12;b.box((x,-14,0),(17,1,43),G);b.box((x,-12,0),(12,3,32),a)
   for n in range(6):b.tube([(x-6,-10,-13+n*5),(x+6,-10,-12+n*5)],.55,D)
   leaf(b,(x,-10,-20),8,29,.35 if j else -.5,c)
 elif k=='pulpo_gallega':
  for j in range(8):
   t=j*2.4;x=18*math.cos(t);z=12*math.sin(t);disc(b,(x,-13+j%2*3,z),6,a,3);disc(b,(x,-10+j%2*3,z),4,W,.5)
   for n in range(4):b.ball((x+4*math.cos(n*1.6),-9+j%2*3,z+4*math.sin(n*1.6)),(.9,.5,.9),i)
  grains(b,(0,-6,0),30,R,19,12)
 elif k=='bacalhau_bras':
  for j in range(60):
   t=j*2.4;r=19*math.sqrt((j+.5)/60);b.tube([(r*math.cos(t),-11+j%4,r*.7*math.sin(t)),(r*math.cos(t)+7,-8+j%4,r*.7*math.sin(t)+5)],.65,Y if j%3 else W)
  for j in range(7):b.ball((15*math.cos(j),-4,10*math.sin(j)),(2,1.3,2),D)
 elif k=='sashimi':
  for j in range(7):
   q=_Builder(a);q.box((0,0,0),(10,4,20),a if j<4 else W)
   for n in range(4):q.tube([(-5+n*3,2.2,-9),(-2+n*2,2.2,9)],.4,i)
   place(b,q,(-20+j*6,-13+j*1.5,0),(0,-.1*j,0))
  for j in range(16):b.tube([(-22+j,-15,-12),(-17+j,-10,-20)],.3,W)
 elif k=='tempura':
  for j in range(3):
   q=_Builder(a);q.tube([(0,0,-17),(3,2,-3),(1,0,13)],3,a);q.wedge([(-3,14),(3,14),(0,21)],1,R);texture(q,(1,1,0),(3,2,14),W,40);place(b,q,((j-1)*13,-10,j%2*6),(0,(j-1)*.3,0))
  for j in range(2):b.tube([(-21+j*39,-13,-15),(-14+j*29,-7,13)],2.2,G)
 elif k=='takoyaki':
  for j in range(6):
   x=-14+j%3*14;z=-8+j//3*16;b.ball((x,-10,z),(6,6,6),a);b.ball((x,-5,z),(5,.6,5),D)
   b.tube([(x-4,-4,z-3),(x+4,-4,z-1),(x-3,-4,z+2),(x+4,-4,z+3)],.4,W)
   b.box((x,-3,z),(1,.3,5),i,angle=j*.6)
 elif k=='ankimo':
  cutroll(b,(-10,-6,-2),11,27,a,i)
  for j in range(4):
   q=_Builder(a);disc(q,(0,0,0),10,a,3);disc(q,(0,2,0),8,i,.5);place(b,q,(10+j*4,-12,2+j*6),(.2+j*.1,0,0))
  b.ball((18,-7,17),(2,1,2),R)
 elif k=='shirako':
  for j in range(8):
   x=(j%4-1.5)*10;z=(j//4-.5)*17;b.tube([(x-4,-13,z-5),(x-1,-6,z-7),(x+4,-9,z),(x+1,-3,z+6),(x-4,-7,z+8)],2.5,W)
  for j in range(6):b.tube([(-17+j*7,-12,-10),(-12+j*5,-5,8)],.35,i)
 elif k=='crab_cake':
  for x,z in [(-11,-2),(13,9)]:
   b.ball((x,-11,z),(12,4,13),a);texture(b,(x,-11,z),(12,4,13),i,65)
  for j in range(12):b.tube([(8+j*.6,-6,15),(11+j*.5,-8,22)],.7,W)
 elif k=='lowcountry_boil':
  # Ingredients themselves, no unrelated decorative platform.
  for j in range(3):prawn(b,(-19+j*17,-9,-4+j%2*15),a,1.1)
  for x,z in [(-12,-14),(16,12)]:
   b.profile([(0,-8),(5,-8),(5,8),(0,8)],(x,-3,z),Y)
   for n in range(6):t=n*math.tau/6;b.tube([(x+5*math.cos(t),-10,z+5*math.sin(t)),(x+5*math.cos(t),5,z+5*math.sin(t))],.6,i)
  for j in range(4):b.ball((-22+j*14,-12,(-1)**j*13),(4,3,5),WOOD)
 elif k=='clambake':
  for j in range(10):b.ball((22*math.cos(j),-15,17*math.sin(j)),(5,3,5),D)
  for j in range(5):leaf(b,(0,-13,0),3,28,j*1.4,G)
  for j in range(4):
   x=-19+j*13;z=j%2*10;shell(b,(x,-7,z),a,W,.8,.1);shell(b,(x,-5,z-7),a,W,.8,1.1)
  b.box((0,-14,-19),(42,1,9),W)
 elif k=='fish_escabeche':
  scored(b,(0,-10,0),(12,3,23),a,D,5)
  for j in range(5):b.ring((-11+j*6,-5,(-1)**j*7),5,.7,i)
  for j in range(5):b.tube([(-16+j*7,-4,-13),(-12+j*7,-2,13)],1.1,Y)
 elif k=='chikuwa':
  for j in range(3):
   q=_Builder(a);q.profile([(3,-23),(5,-23),(5,23),(3,23),(3,-23)],color=i)
   for yy in (-12,-5,2,9):q.profile([(4.8,yy),(5.2,yy),(5.2,yy+2),(4.8,yy+2)],color=a)
   place(b,q,((j-1)*15,-10,j%2*6),(math.pi/2,0,(j-1)*.1))
 elif k=='hanpen':
  b.box((-8,-7,-2),(31,12,29),W);b.box((15,-11,12),(12,8,17),W,angle=.3)
  for j in range(30):
   x=-22+j%7*4;y=-11+j//7*2.3;b.ball((x,y,13),(.6,.5,.3),i)
  for j in range(8):b.ball((5+j*.6,-2,10+math.sin(j)*3),(2,1,2),W)
 elif k=='fish_coulibiac':
  cutroll(b,(-5,-3,0),17,31,a,i);q=_Builder(i);disc(q,(0,0,0),15,i,1);q.box((0,1,0),(23,1,8),a);q.box((0,2,0),(20,1,5),c)
  for xx in (-7,7):q.ball((xx,2,5),(4,.5,4),W);q.ball((xx,2.6,5),(2,.4,2),Y)
  place(b,q,(-5,-3,16),(math.pi/2,0,0));b.tube([(-18,7,-12),(0,13,0),(8,8,12)],.8,W)
 elif k=='braised_sea_cucumber':
  for j in range(2):
   x=(-1)**j*12;b.ball((x,-9,0),(7,4,24),a)
   for n in range(20):t=n*2.4;b.profile([(0,0),(1.4,0),(0,4)],(x+5*math.cos(t),-6,-19+n*2),a)
  for x in (-23,0,23):b.tube([(x,-14,-20),(x+3,-7,18)],1.7,G)
def _preserved(b,k,a,i,c):
 if k=='kimchi':
  b.profile([(0,-25),(14,-25),(20,-16),(19,0),(15,7),(14,7),(17,-15),(12,-21),(0,-21)],color=C('71503D'))
  for j in range(7):
   q=_Builder(a);leaf(q,(0,0,0),6,32,j*.12,a);q.tube([(0,1,1),(0,3,27)],.7,i);place(b,q,(-9+j*3,1,-2),(0,0,(j-3)*.11))
  for j in range(4):leaf(b,(16,-7,8),5,24,.4+j*.15,a)
 elif k=='sauerkraut':
  b.profile([(0,-23),(19,-23),(19,4),(17,4),(17,-19),(0,-19)],color=WOOD)
  for j in range(12):t=j*math.tau/12;b.tube([(19*math.cos(t),-21,19*math.sin(t)),(19*math.cos(t),3,19*math.sin(t))],.4,D)
  for yy in (-17,-1):b.ring((0,yy,0),19.5,.7,c)
  for j in range(65):t=j*2.4;r=16*math.sqrt((j+.5)/65);b.tube([(r*math.cos(t),1,r*math.sin(t)),(r*math.cos(t)+4,4,r*math.sin(t)+7)],.5,i)
  b.ball((0,7,0),(8,3,8),C('8D9693'))
 elif k=='umeboshi':
  # A real open bamboo drying sieve, not a filled colored platform.
  for j in range(11):b.tube([(-25+j*5,-17,-19),(-25+j*5,-17,19)],.35,WOOD)
  for j in range(9):b.tube([(-25,-17,-20+j*5),(25,-17,-20+j*5)],.35,WOOD)
  for j in range(9):
   x=-17+j%3*17;z=-11+j//3*11;b.ball((x,-12,z),(4.5,4,5),a)
   for n in range(4):t=n*1.6;b.tube([(x+3*math.cos(t),-10,z+3*math.sin(t)),(x+2*math.cos(t),-8,z+2*math.sin(t))],.25,D)
 elif k=='takuan':
  b.ball((-6,-8,-2),(7,5,26),a)
  for j in range(5):b.tube([(-11,-6,-20+j*9),(-1,-6,-19+j*9)],.3,i)
  for j in range(5):disc(b,(13+j*2,-13+j,1+j*5),6,a,1.3)
  grains(b,(-12,-13,-17),90,WOOD,11,7)
 elif k=='torshi':
  # Cutaway jar rails reveal ingredients rather than opaque colored glass.
  b.profile([(0,-22),(15,-22),(16,-19),(15,-18),(0,-18)],color=c)
  for j in range(7):t=j*math.pi/6;b.tube([(15*math.cos(t),-20,15*math.sin(t)),(16*math.cos(t),13,16*math.sin(t))],.6,c)
  b.ring((0,14,0),16,1,c)
  for j in range(8):
   x=10*math.cos(j);z=10*math.sin(j);b.ball((x,-12+j*3,z),(4,3,4),W if j%3==0 else Y if j%3==1 else G)
  b.box((20,-15,15),(8,2,13),a)
 elif k=='preserved_lemon':
  b.profile([(0,-24),(14,-24),(18,-13),(17,2),(13,7),(11,7),(14,-14),(11,-20),(0,-20)],color=c)
  for x,z,y in [(-7,0,3),(7,3,5),(0,-5,14)]:
   b.ball((x,y,z),(7,8,7),a);b.tube([(x-5,y+5,z),(x,y+1,z),(x+5,y+5,z)],.8,W);b.tube([(x,y+5,z-5),(x,y+1,z),(x,y+5,z+5)],.8,W)
  grains(b,(0,18,-5),35,W,5,4)
 elif k=='pickled_walnut':
  b.profile([(0,-22),(10,-22),(10,17),(8,19),(7,17),(8,-19),(0,-19)],(-8,0,0),c)
  for j in range(4):b.ball((-8,-14+j*8,0),(7,5,7),a)
  for j in range(3):
   q=_Builder(a);disc(q,(0,0,0),7,a,2);spiral(q,(0,1.5,0),5,i,.5,1.5);place(b,q,(15,-12+j*3,j*7),(.2,0,0))
 elif k=='natto':
  # Straw packet is specific packaging, open and trailing behind the sticky beans.
  for j in range(15):b.tube([(-20+j*2.8,-18,-28),(-22+j*3,-14,14),(-15+j*2,-9,22)],.45,WOOD)
  beans(b,(0,-10,0),65,a,17,11,1.8)
  for j in range(10):b.tube([(-5+j,-7,0),(-1+j,15,-2)],.18,W)
  b.tube([(-4,17,-7),(20,28,-15)],.5,WOOD);b.tube([(-3,18,-3),(21,29,-11)],.5,WOOD);beans(b,(4,17,-3),8,a,4,3,1.5)
 elif k=='tempeh':
  b.box((-6,-6,-2),(34,19,27),W)
  for j in range(42):b.ball((-21+j%7*5,-13+j//7*3,12),(1.8,1.1,.6),i)
  for j in range(3):b.box((15+j*4,-11+j,5),(3,13,24),W);beans(b,(15+j*4,-3+j,5),12,i,1,10,1.1)
 elif k=='fermented_tofu':
  y=bowl(b,c,a,17,20,-14)
  for j in range(4):
   x=-8+j%2*15;z=-7+j//2*14;b.box((x,y+2,z),(10,8,10),a);b.box((x,y+6.2,z),(8,1,8),i)
  q=_Builder(a);q.box((0,0,0),(10,9,10),a);q.box((0,0,5),(7,6,1),i);place(b,q,(20,10,0),(0,0,.2))
 elif k=='tapai':
  leaf(b,(0,-17,-18),20,43,.1,G)
  for j in range(4):
   x=-18+j*12;b.ball((x,-9,0),(5,3,18),W);b.tube([(x,-5,-15),(x+1,-3,1),(x,-5,15)],.6,i)
  b.ball((16,-6,18),(6,3,8),W)
 elif k=='kenkey':
  b.profile([(0,-18),(15,-18),(17,-12),(12,9),(0,22)],color=i)
  for j in range(6):leaf(b,(0,-17,-1),8,42,j*math.tau/6,a)
  # Exposed dough face stands proud of the parted corn husk.
  b.wedge([(-7,8),(7,8),(0,-8)],4,i,-5)
 elif k=='gari':
  for j in range(9):b.tube([(-24+j*6,-17,-18),(-24+j*6,-17,18)],.4,WOOD)
  for j in range(7):b.tube([(-24,-17,-18+j*6),(24,-17,-18+j*6)],.4,WOOD)
  grains(b,(0,-14,0),220,i,21,16);b.box((22,-10,4),(4,8,15),c)
 elif k=='chikwangue':
  b.profile([(0,-26),(8,-26),(9,25),(0,25)],color=a)
  for yy in (-18,-5,8,20):b.ring((0,yy,0),9,.6,WOOD)
  leaf(b,(-7,9,-1),9,35,-1.1,G);b.profile([(0,24),(7,24),(7,27),(0,27)],color=i);b.tube([(0,28,0),(0,33,0)],.5,WOOD)
 elif k=='poi':
  y=bowl(b,c,a,22,12,-16);b.ball((0,y+2,0),(19,2,18),a)
  for j in range(4):b.tube([(-15+j*8,y+3,-12),(-10+j*6,y+4,0),(-15+j*8,y+3,12)],.9,i)
  q=_Builder(WOOD);q.box((0,0,0),(11,1,19),WOOD);q.tube([(0,0,-8),(0,0,-27)],1,WOOD);q.ball((0,2,0),(5,2,8),a);place(b,q,(19,6,-2),(.8,0,.4))
 elif k=='surstromming':
  b.profile([(0,-19),(24,-19),(24,-9),(22,-9),(22,-16),(0,-16)],color=c)
  for j in range(4):fish(b,(-16+j*10,-13,0),a,i,.55)
  q=_Builder(c);disc(q,(0,0,0),23,c,1);q.ring((0,1,0),21,.5,W);place(b,q,(0,8,-22),(.95,0,0))
 elif k=='hakarl':
  b.box((-12,-7,-4),(17,18,29),i);b.box((-12,3,-4),(17,2,29),a)
  for j in range(9):b.box((4+j%3*9,-13+j//3*4,4+j//3*8),(6,5,7),i,angle=j*.2)
  for j in range(4):b.tube([(-19+j*4,4,-15),(-18+j*4,4,10)],.4,D)
 elif k=='shiokara':
  y=bowl(b,c,a,12,18,-15)
  for j in range(12):b.tube([(-7+j*1.3,y,-6),(-4+j,y+3,2),(-7+j*1.2,y,8)],.8,i)
  for j in range(4):b.tube([(-2+j,y,0),(4+j,14,1),(9+j,20,2)],.75,a)
  b.tube([(2,20,-2),(24,29,-5)],.4,WOOD);b.tube([(3,21,4),(25,30,1)],.4,WOOD)
 elif k=='pemmican':
  b.box((-7,-6,0),(31,17,28),a)
  for j in range(30):b.box((-21+j%6*5,-12+j//6*3,14),(2,1.5,1),R if j%3==0 else i,angle=j*.2)
  for j in range(5):b.wedge([(10+j*3,4),(15+j*3,9),(13+j*3,18)],4,a,-13+j)
 elif k=='meat_jerky':
  for x in (-25,25):b.tube([(x,-21,-3),(x,23,-3)],1,WOOD)
  b.tube([(-25,22,-3),(25,22,-3)],1,WOOD)
  for j in range(5):
   x=-20+j*10;pts=[]
   for n in range(10):pts.extend([(x-3,19-n*4,-3+math.sin(n)*2),(x+3,19-n*4,-3+math.sin(n)*2)])
   ix=[]
   for n in range(9):q=n*2;ix += [q,q+1,q+2,q+1,q+3,q+2]
   b.mesh(pts,ix,a)
   for off in (-1,1):b.tube([(x+off,18,-2),(x+off,-15,-1)],.2,i)
 elif k=='salami':
  cutroll(b,(-8,-4,0),11,37,W,a)
  for j in range(22):b.box((-16+j%5*4,-11+j//5*3,19),(1.6,1.2,1),i,angle=j*.4)
  for j in range(4):disc(b,(12+j*4,-14+j*.5,5+j*4),9,a,1);beans(b,(12+j*4,-13+j*.5,5+j*4),10,W,6,6,.7)
 elif k=='prosciutto':
  b.ball((-5,1,-3),(15,18,19),a);b.tube([(-5,7,-17),(-5,20,-26)],3.5,i);b.ball((-5,23,-27),(4,4,5),D)
  b.ball((-5,0,15),(12,13,3),i)
  for j in range(4):b.tube([(-18+j*9,-15,12),(-11+j*8,-10,18),(-15+j*9,-14,25)],2.5,a)
 elif k=='bacon':
  for j in range(4):
   x=(j-1.5)*13;verts=[]
   for n,z in enumerate(np.linspace(-24,24,40)):
    y=-10+3*math.sin(z*.23+j);verts.extend([(x-5,y,z),(x-1,y,z),(x+2,y,z),(x+5,y,z)])
   for strip in range(3):
    ix=[]
    for n in range(39):q=n*4+strip;ix += [q,q+1,q+4,q+1,q+5,q+4]
    b.mesh(verts,ix,a if strip%2==0 else i)
 elif k=='canned_meat':
  b.box((-10,-10,-4),(25,18,28),c);b.box((-10,0,-4),(21,1,24),D);b.box((10,-4,10),(26,21,25),a)
  texture(b,(10,-4,10),(13,10,12),i,70);b.box((-13,-10,17),(21,1,24),c,angle=.2)
 elif k=='corned_beef':
  b.box((-7,-5,-3),(29,20,30),a)
  for j in range(8):b.tube([(-19+j*3,-13,13),(-16+j*3,4,13)],.4,i)
  for j in range(4):b.box((13+j*4,-12+j*.5,6),(3,14,26),a);b.tube([(12+j*4,-4+j*.5,-6),(13+j*4,-4+j*.5,18)],.4,i)
 elif k=='blood_sausage':
  pts=[(19*math.cos(t),-9,14*math.sin(t)) for t in np.linspace(.1,math.pi*1.75,70)];b.tube(pts,4,a)
  for j in range(3):disc(b,(-12+j*10,-13,18),5,a,3);grains(b,(-12+j*10,-11,18),12,i,3,3)
 elif k=='mortadella':
  cutroll(b,(-8,-2,-4),17,30,a,a)
  for j in range(17):
   t=j*2.4;r=14*math.sqrt((j+.5)/17);b.ball((-8+r*math.cos(t),-2+r*math.sin(t),12),(2,2,.6),W if j%3 else G)
  for j in range(3):disc(b,(16+j*4,-13+j*.7,12+j*3),12,a,1)
 elif k=='rillettes':
  y=bowl(b,c,a,18,15,-15)
  for j in range(37):
   t=j*2.4;r=15*math.sqrt((j+.5)/37);b.tube([(r*math.cos(t),y+1,r*.8*math.sin(t)),(r*math.cos(t)+3,y+3,r*.8*math.sin(t)+6)],.7,i)
  q=_Builder(W);q.wedge([(-16,-12),(15,-12),(10,12),(-16,8)],1,W);place(b,q,(0,y+5,-6),(.35,0,0));b.box((22,y+10,3),(2,15,7),c)
 elif k=='potted_shrimps':
  b.profile([(0,-21),(15,-21),(15,-17),(13,-17),(0,-17)],color=c)
  for j in range(7):t=j*math.pi/6;b.tube([(15*math.cos(t),-19,15*math.sin(t)),(15*math.cos(t),8,15*math.sin(t))],.6,c)
  for j in range(7):prawn(b,(8*math.cos(j),-13+j*2,8*math.sin(j)),a,.55)
  disc(b,(0,5,0),14,i,2);b.wedge([(-3,-3),(12,-3),(10,9)],3,i,8)
 elif k=='katsuobushi':
  b.wedge([(-20,-21),(-8,-25),(5,18),(-11,23)],6,a,-12)
  b.box((12,-8,0),(15,7,31),WOOD);b.box((12,-3,0),(12,1,3),c)
  for j in range(25):
   x=-5+j%7*4;z=6+j//7*4;b.tube([(x,-14,z),(x+2,-10,z+3),(x+5,-13,z+5)],.3,i)
 elif k=='stockfish':
  for x in (-25,25):b.tube([(x,-24,0),(x,24,0)],1,WOOD)
  b.tube([(-25,22,0),(25,22,0)],1,WOOD)
  for j in range(3):
   q=_Builder(a);fish(q,(0,0,0),a,i,.65,True);place(b,q,((j-1)*16,0,0),(math.pi/2,0,0));b.tube([((j-1)*16,17,0),((j-1)*16,22,0)],.4,W)
 elif k=='fruit_leather':
  # Flexible continuous dried puree sheet, lifted from a real drying screen.
  for j in range(8):b.tube([(-24+j*7,-18,-19),(-24+j*7,-18,19)],.35,c)
  for j in range(7):b.tube([(-24,-18,-18+j*6),(24,-18,-18+j*6)],.35,c)
  b.box((-8,-16,0),(30,.8,32),a)
  b.tube([(10+5*math.cos(t),-10+5*math.sin(t),z) for z in (-15,-5,5,15) for t in np.linspace(0,math.tau,70)],.7,a)
  q=_Builder(a);q.mesh([(6,-14,-16),(6,-14,16),(18,12,-16),(18,12,16),(24,16,-16),(24,16,16)],[0,1,2,1,3,2,2,3,4,3,5,4],a);place(b,q)

def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in DATA:return base_parts
 b=_Builder(color);n,aa,ii,cc,note=DATA[k];a,i,c=C(aa),C(ii),C(cc)
 if k in GROUPS['botanical_b06_meat']:_meat(b,k,a,i,c)
 elif k in GROUPS['botanical_b06_poultry_eggs']:_poultry(b,k,a,i,c)
 elif k in GROUPS['botanical_b06_seafood']:_seafood(b,k,a,i,c)
 else:_preserved(b,k,a,i,c)
 if not b.parts:raise ValueError('Missing authored geometry: '+k)
 parts=b.finish(.53);xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
 for (v,ix),c,m,r in parts:
  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
 return out
