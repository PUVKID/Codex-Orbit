"""Fifth botanical/food batch: four new complete-food themes.
Distinct recipes and finished structures, not ingredient color variants or aliases.
Group publication is deliberately a work candidate; no dates or registry writes.
"""
import math
from types import MappingProxyType
from calendar_catalog import ObjectSpec
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
_SOUPS='''
gazpacho|가스파초|CB4237|E6865A|507E83|차가운 붉은 채소 퓌레를 병에서 넓은 사발로 따르는 장면
borscht|보르시|9E2054|E3A5B7|537F70|진한 비트 국물의 긴 채소와 중앙 흰 사워크림 나선
french_onion_soup|프렌치 어니언 수프|A16A35|D8BA6F|736077|손잡이 달린 그라탱 그릇을 덮은 빵과 치즈의 구운 막
bouillabaisse|부야베스|C77A2B|E7B75E|3D7D87|사프란 국물 위 서로 다른 생선 조각과 열린 홍합 껍데기
tom_yum|똠얌|D65D29|EBA05A|5E976C|맑은 붉은 국물의 굽은 새우와 버섯 및 레몬그라스
minestrone|미네스트로네|B95637|E8B86E|558B5B|깊은 냄비 속 여러 채소 입방과 흰 강낭콩
clam_chowder|클램 차우더|D6D6BE|F1E4C3|718D9B|낮은 크림 수프의 조개와 감자 및 굵은 국자
goulash_stew|굴라시|A73B32|DB8C4F|6D7161|붉은 파프리카 소스 속 큰 고기 덩어리와 뿌리채소
ratatouille|라타투이|85669C|D65A45|589560|얕은 넓은 팬에 조리한 가지와 애호박 및 토마토 덩어리
tagine_stew|타진 스튜|BC8545|E3BB6B|3F8B81|원뿔 뚜껑을 옆으로 들어 올린 도기 접시의 고기와 살구
cassoulet|카술레|B69D62|E7D6A3|8E5746|두꺼운 도기 위 흰 콩과 소시지 및 갈색으로 구운 표면
feijoada|페이조아다|45373E|9B7456|C88B40|검은 콩과 고기 조각이 짙게 섞인 둥근 철 냄비
gumbo|검보|92583E|CCA16B|4F8B71|짙은 갈색 국물의 별 모양 오크라와 새우 및 작은 밥 돔
mulligatawny|멀리가토니|D0AA31|E9D178|8B704C|노란 향신료 퓌레의 사과 조각과 밥 및 붓는 국자
harira|하리라|BC693B|E4B56D|43896D|토마토 국물의 병아리콩과 렌틸 및 잘게 썬 허브
avgolemono|아브골레모노|E0CF88|F1E3B6|8AA59B|달걀과 레몬으로 걸쭉해진 흰 국물과 가는 닭고기
pozole|포솔레|C5784B|E9D5A6|559563|큰 호미니 옥수수 알과 고기 위 얇은 무 원반
menudo_soup|메누도|B74B34|DF9A60|99784D|붉은 국물 속 벌집 무늬 소 위와 잘게 썬 양파
miso_soup|미소시루|A98357|E9D9AE|397C73|검은 칠기 사발의 맑은 된장 국물과 두부 및 미역
sundubu_jjigae|순두부찌개|CC3B2E|F0DDB8|514B65|뚝배기 속 붉은 국물과 큼직하게 흩어진 부드러운 흰 두부
kimchi_jjigae|김치찌개|A52D38|E68354|6D8B5B|진홍 국물에서 길게 들린 배추김치와 납작한 돼지고기
samgyetang|삼계탕|D5C49C|EFE2BE|73916B|배를 가른 통닭의 두 다리와 날개가 드러난 큰 탕그릇
matzo_ball_soup|마초볼 수프|D1B563|EBD8A6|5B9488|맑은 국물 위 크기가 다른 세 커다란 둥근 마초볼
egusi_soup|에구시 수프|C3B557|E1D198|438158|거친 멜론씨 페이스트와 녹색 잎 및 고기가 분리된 되직한 스튜
okro_soup|오크라 수프|7F9F4C|C9D18B|6A6949|별 단면 오크라를 국자로 들어 올릴 때 이어지는 긴 점성 실
caldo_verde|칼두 베르드|78A36B|C8D3A0|B2674F|잘게 채 썬 짙은 케일과 감자 국물 위 소시지 원반
pea_soup|완두콩 수프|96AF40|D2D77C|618B8A|초록 퓌레에 국자가 그린 굵은 홈과 작은 완두콩
vichyssoise|비시수아즈|D7D9C8|F0E8D2|719CA9|차가운 리크 감자 퓌레를 작은 주전자에서 얕은 사발로 따름
hot_sour_soup|산라탕|A66D46|DFBC86|886D86|짙은 신맛 국물에 달걀 실과 두부 막대 및 목이버섯
chanko_nabe|창코나베|BBA56A|E6D3A0|49806B|큰 양손 냄비 위 세워진 배추와 둥근 완자 및 긴 두부
chili_con_carne|칠리 콘 카르네|A33538|D17B4B|9C8949|붉은 강낭콩과 다진 고기가 선명한 되직한 칠리
dal_makhani|달 마카니|726452|C2AF7A|C68849|온전한 검은 렌틸 위 크림 곡선이 보이는 낮은 황동 그릇
'''
_SALADS='''
caesar_salad|시저 샐러드|72A267|E3C87B|AA7148|큰 로메인 잎 위 빵 입방과 얇게 깎인 치즈 및 드레싱
caprese_salad|카프레제|C9373C|E9DBBD|397F65|큰 토마토 원반과 흰 모차렐라 및 바질 잎의 교대 배열
greek_salad|그리스 샐러드|548E72|DECB97|B13F49|오이와 토마토 덩어리 위 커다란 페타 블록과 검은 올리브
cobb_salad|콥 샐러드|6B9D62|DAB277|A85361|서로 분리된 띠의 닭고기와 달걀 및 아보카도와 베이컨
nicoise_salad|니수아즈 샐러드|5B8B7B|E4CB82|BE6651|참치 덩어리와 삶은 달걀 및 가는 콩이 구역별로 놓인 접시
waldorf_salad|월도프 샐러드|BD5571|E4D4AE|8E7952|붉은 껍질 사과와 긴 셀러리 및 호두의 크림 드레싱
panzanella|판차넬라|C27344|E3B97B|4F926A|젖은 거친 빵 덩어리와 토마토 및 양파 고리
fattoush|파투시|8A9E45|D7BA6D|BD5B65|잎 채소와 큰 바삭한 삼각 피타 칩 및 붉은 무
coleslaw|코울슬로|A5C4C8|E6DCC2|BD6D93|길고 얇은 양배추 끈과 주황 당근의 높고 둥근 더미
olivier_salad|올리비에 샐러드|B7BC8A|E8D7A6|729D7B|감자와 완두콩 및 작은 당근 입방이 다져진 원통 돔
som_tam|쏨땀|A7C66F|E2D597|BB5A4B|큰 절구에서 무친 가느다란 초록 파파야 끈과 긴 콩
gado_gado|가도가도|5E925B|D3AD60|8C5F45|데친 채소와 두부 및 달걀 위 두꺼운 땅콩 소스
larb_salad|라브|A5785F|D2B389|42976E|거친 다진 고기와 허브 및 연보라 양파가 낮게 퍼진 접시
shuba_salad|슈바 샐러드|A42969|E3A3BF|6D4E75|선명한 비트 돔의 단면에 청어와 감자 및 당근 층
ceviche|세비체|D8C4BE|EFE0C8|B45192|흰 생선 조각과 자주 양파 고리가 옅은 감귤즙에 잠긴 접시
sunomono|스노모노|58A38C|C6D9AD|7F9BB3|매우 얇은 오이 원반과 투명한 식초 및 참깨
geotjeori|겉절이|CC4D39|E3A66E|558E62|붉은 양념이 묻은 길고 넓은 배추 잎이 접혀 쌓인 포기
palmito_salad|팔미토 샐러드|D9D8AF|EFE4C1|5B9B7E|큰 야자순 원통 단면과 아보카도 및 얇은 양파
salpicon_salad|살피콘|A75F4D|D4A579|53976B|길게 찢은 쇠고기 실과 신선한 채소가 성긴 원뿔 더미
lyonnaise_salad|리요네즈 샐러드|6A9563|E4C47C|A15F49|굽은 프리제 잎과 베이컨 위 흰 수란과 흐르는 노른자
esquites|에스키테스|DBBC37|F0D58B|AF6759|손으로 든 컵의 옥수수 알 위 흰 크림과 칠리 가루
wurstsalat|부르스트잘라트|C87887|E8B7A3|6C8F80|가늘고 긴 소시지 막대와 자주 양파 고리
lentil_salad|렌틸 샐러드|809059|C0B878|53937D|온전한 렌틸 낱알과 작은 채소가 낮고 넓게 펼쳐진 접시
bhel_puri|벨푸리|C5AB57|E4D18C|B65B68|길쭉한 퍼프 쌀과 바삭한 세브 및 잘게 썬 토마토
laphet_thoke|라페토크|58765C|C8B170|A27052|발효 찻잎을 중심으로 볶은 콩과 땅콩이 나뉜 접시
miang_kham|미앙캄|39876A|DEC28B|AD6B4B|큰 빈랑 잎 하나마다 접힌 작은 코코넛과 라임 및 땅콩
rujak_salad|루작|D4A440|E7CD86|A65B43|큼직한 과일 막대와 오이 위 짙은 타마린드 땅콩 소스
fennel_orange_salad|펜넬 오렌지 샐러드|DD9C31|EBD9AE|6EAE98|아주 얇은 흰 펜넬 부채와 커다란 오렌지 원반
zaalouk|잘루크|936D55|C8A278|B75549|숯불 가지의 잘게 찢긴 살과 토마토가 얕게 뭉친 샐러드
yusheng_salad|위셩|D58A54|E7C96C|599E8B|가늘게 썬 여러 채소가 큰 방사형 더미를 이루고 위에 생선 편
polvo_salad|문어 샐러드|A86F9A|D9B7CD|6A9B88|굽은 문어 팔 조각의 두 줄 흰 흡반과 양파 및 파슬리
piyaz|피야즈|D5D0AC|EEE3BF|8AAB94|큰 흰 콩과 양파를 묶는 타히니 소스 및 반달 달걀
'''
_SANDWICHES='''
hamburger|햄버거|C89135|E4B969|51956A|둥근 두 빵 사이 두꺼운 구운 패티와 잎 및 토마토
hot_dog|핫도그|D0A14F|C86B59|E4C647|세로로 열린 긴 빵과 한 줄 소시지 및 겨자 지그재그
banh_mi|반미|C4924F|E6C58F|559F75|금간 긴 바게트 속 가는 절임 채소와 고기 및 고수
reuben_sandwich|루벤 샌드위치|9E7249|CEAA77|B86572|짙은 호밀빵과 접힌 소금절임 쇠고기 및 사워크라우트
club_sandwich|클럽 샌드위치|B99A6B|E6D3A8|729D6B|세 장 빵이 만든 높은 삼각층을 꼬치가 관통한 구조
muffuletta|무풀레타|C2A14B|DCC184|88684F|커다란 둥근 빵의 한 조각 단면에 여러 육류와 올리브 층
monte_cristo|몬테크리스토|BC873F|E8D0A0|9E5767|달걀옷을 입혀 튀긴 사각 샌드위치의 잘린 햄 치즈 단면
katsu_sando|가츠산도|D9C9A9|B66E35|6F9B78|껍질 없는 흰 빵 두 장 안의 굵은 돈가스와 얇은 양배추
po_boy|포보이|C8A051|DFBB75|5C9F81|넓고 긴 빵에서 튀김 새우가 여러 개 튀어나온 구조
lobster_roll|로브스터 롤|D2AD6B|D35E5B|76AA98|위로 갈린 사각 브리오슈 속 큼직한 붉고 흰 랍스터 살
doner_kebab|되네르 케밥|C2AA6B|9C684C|589269|두꺼운 삼각 포켓빵의 입구에서 층진 구운 고기 편
roujiamo|러우자모|C9B37E|A06B4A|6A9879|납작하고 둥근 구운 빵의 좁은 틈에 잘게 썬 조림 돼지고기
vada_pav|바다 파브|CDA14B|DFB22E|B94A4A|작은 둥근 빵 안 커다란 노란 감자튀김 공과 붉은 양념
bunny_chow|버니 차우|B48A54|DDAD65|9D6544|사각 빵 덩어리를 깊게 파내고 가득 채운 커리
francesinha|프란세지냐|C8813C|E7BD5F|B14A3A|고기층 샌드위치를 덮은 녹은 치즈와 둘러싼 붉은 소스
pambazo|팜바소|B63B35|D96D49|71A06E|붉은 칠리 소스에 적셔 구운 빵과 감자 소시지 소
mollete|몰레테|A7874C|D9BE78|A54F4E|길게 가른 반쪽 빵 위 콩 퓌레와 구운 치즈
sabich|사비흐|BFAE72|E0D0A1|7B5091|활짝 열린 피타 안 큰 삶은 달걀과 튀긴 가지 및 채소
arayes|아라예스|B79D61|D7BE83|8C5E4E|얇은 삼각 피타 속 다진 고기를 함께 구운 줄무늬 단면
french_dip|프렌치 딥|B4925E|D9BC8B|8A5643|길고 좁은 구운 쇠고기 롤을 짙은 육즙 사발에 담그는 장면
sloppy_joe|슬로피 조|BF9148|BB5040|72975C|둥근 빵에서 넘쳐흐르는 되직한 다진 고기 소스
fluffernutter|플러퍼너터|D5BD8F|F0DFBC|AD7B4F|식빵을 벌리면 흰 마시멜로와 땅콩버터가 길게 늘어나는 구조
ice_cream_sandwich|아이스크림 샌드위치|5B403B|E5D4C6|AB7D69|구멍 난 두 초콜릿 비스킷 사이 두꺼운 사각 냉동 크림
mitraillette|미트라예트|C39E55|E0BC66|9D6251|열린 바게트 위 길게 쌓인 감자튀김과 구운 고기
smorrebrod|스뫼레브뢰|78604A|D8C39C|649D93|짙은 한 장 호밀빵 위 접힌 생선 편과 달걀 및 허브
croque_monsieur|크로크무슈|BD9D59|E5CC88|A36556|구운 식빵 사각 덩어리를 덮은 베샤멜과 갈색 치즈 막
welsh_rarebit|웰시 래빗|BE9436|E1BE66|7F7252|열린 한 장 토스트에서 가장자리로 흐르는 진한 치즈 맥주 소스
pan_bagnat|팡 바냐|B9A174|E0CAA0|5B9E7A|올리브유에 젖은 둥근 빵을 가로로 잘라 드러난 참치와 채소
 torta_de_tamal|토르타 데 타말|C0AB79|E0CEA0|8F7360|긴 빵 속 옥수수 잎 자국이 있는 커다란 찐 타말 한 덩어리
cubano_sandwich|쿠바노 샌드위치|BC994F|DEC17E|A97569|긴 빵을 눌러 구운 납작한 층의 돼지고기와 햄 및 피클
tortilla_bocadillo|토르티야 보카디요|CDA955|E3C45D|9E885B|가른 바게트 안 커다란 감자 달걀 오믈렛의 노란 단면
'''
_SAUCES='''
pesto_sauce|페스토|36865E|91B873|C9B76E|절구에서 으깬 바질과 잣이 거친 초록 페이스트
hollandaise_sauce|홀랜다이즈|DBBF43|F0DA83|AD8C4F|중탕 그릇에서 달걀과 버터를 거품기로 유화하는 장면
bechamel_sauce|베샤멜|DFD7B9|F3E8CB|9D8567|손잡이 냄비의 흰 루에 우유를 부어 매끈하게 섞는 장면
espagnole_sauce|에스파뇰|79513A|B68B57|526F79|갈색 루와 구운 채소가 있는 넓은 팬의 짙은 소스
marinara_sauce|마리나라|C63B31|E4774E|4E9466|부서진 토마토와 바질이 남은 붉은 조림 소스
romesco_sauce|로메스코|B95B35|E0A56B|99764B|구운 고추와 아몬드를 간 주황색 거친 소스
harissa_paste|하리사|B92E3B|DB6B52|795345|마른 붉은 고추를 빻아 만든 단단한 매운 페이스트
gochujang_paste|고추장|8F283B|C45447|A8794D|큰 옹기 항아리 입구의 윤기 나는 진홍 발효 페이스트
salsa_verde|살사 베르데|6EAB54|C4D589|518577|껍질 벗긴 토마티요를 돌 확에 갈아 놓은 연두 소스
chimichurri_sauce|치미추리|4C946C|BCD091|A86551|기름에 떠 있는 굵게 다진 파슬리와 마늘 및 붉은 고추
sauce_gribiche|그리비슈|CDBD7B|E9DAA8|73946C|삶은 달걀의 흰 조각과 작은 피클이 섞인 되직한 소스
mayonnaise_sauce|마요네즈|DFD6B1|F3E9C9|9DAA8D|기름을 가늘게 흘려 넣으며 휘핑한 흰 유화 소스
tahini_paste|타히니|C0A979|E5D1A1|94794F|참깨가 갈려 들어가며 깊은 원형 홈을 이루는 부드러운 페이스트
tzatziki_sauce|차지키|BED6C7|E9E8CE|5B9C86|흰 요구르트 안 가는 오이 끈과 딜이 있는 냉장 소스
nuoc_cham|느억쩜|D0A55C|E9C98D|B85B55|맑은 황갈 생선소스에 떠 있는 마늘과 붉은 고추 작은 조각
soy_sauce|간장|45333A|A06B49|8F8F6B|나무 발효통에서 짙은 검정 액체를 작은 사발로 뜨는 장면
teriyaki_sauce|데리야키|7C3D35|BE7C4D|A88B56|냄비에서 졸인 윤기 나는 갈색 소스가 굵게 떨어지는 장면
oyster_sauce|굴소스|584231|A67E4D|7B9397|굴 추출물을 졸인 짙은 갈색 소스와 열린 껍질
worcestershire_sauce|우스터 소스|804E3B|C29567|4D7D8C|길고 좁은 병의 적갈 발효 소스와 작은 발효 재료
prepared_mustard|머스터드|D4B12C|EAD37E|9B7F3E|한 개의 대표 겨자 페이스트와 으깨지는 작은 씨
horseradish_sauce|호스래디시 소스|D7DDD2|EDE7CC|719D8E|가늘게 강판에 간 흰 뿌리 섬유와 크림 소스
cranberry_sauce|크랜베리 소스|A52159|D56C95|947B9C|터진 붉은 베리가 서로 붙은 되직한 젤과 작은 원형 흔들림
satay_peanut_sauce|사테 땅콩 소스|B77F38|DEB778|9B674B|볶은 땅콩과 코코넛을 끓인 황토색 거친 소스
bagna_cauda|바냐 카우다|A28A55|D2BF85|7D6C8A|촛불 화로 위 따뜻하게 데우는 마늘 멸치 오일 소스
beurre_blanc_sauce|뵈르 블랑|D7D2AF|EEE4C5|9BAC9C|와인 환원액에 작은 차가운 버터 입방을 넣으며 유화하는 장면
caramel_sauce|캐러멜 소스|BD7925|E2AD56|8D6041|설탕을 녹인 구리 팬에서 흘러내리는 투명한 호박색 끈
chocolate_sauce|초콜릿 소스|543630|9E6D53|C19C7D|녹인 초콜릿이 주걱에서 넓은 리본으로 떨어지는 장면
creme_anglaise_sauce|크렘 앙글레즈|DDC885|F1E0AC|A98A61|우유 달걀 커스터드가 나무 숟가락 뒷면을 얇게 덮는 장면
rouille_sauce|루이유|D49036|E9BA6A|A3614B|빵과 마늘 및 사프란을 으깨 만든 황금색 유화 소스
skordalia|스코르달리아|D4D1B7|ECE2C2|849D81|으깬 감자와 마늘 및 기름이 만든 흰 부채 홈의 퓌레
maple_syrup|메이플 시럽|B67828|E6BB6A|886341|얕은 증발 팬에서 졸인 황금 단풍 수액과 굵은 한 방울
balsamic_reduction|발사믹 리덕션|4D2B42|A36D78|B89565|작은 팬에서 농축한 어두운 자주 시럽의 윤기 나는 가는 선
'''
_GROUP_TABLES=[('botanical_b05_soups','세계의 수프와 스튜',_SOUPS),('botanical_b05_salads','세계의 샐러드',_SALADS),('botanical_b05_sandwiches','세계의 샌드위치',_SANDWICHES),('botanical_b05_sauces','식탁의 소스와 양념',_SAUCES)]
_GROUPS={};_DATA=[]
for gid,title,table in _GROUP_TABLES:
 rows=[[v.strip() for v in line.split('|')] for line in table.strip().splitlines()];_GROUPS[gid]=[r[0] for r in rows];_DATA.extend((gid,title,*r) for r in rows)
SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_b05_'+k,'#'+a,1,1,28,32,f) for gid,title,k,n,a,b,c,f in _DATA})
COLORS=MappingProxyType({k:'#'+a for gid,title,k,n,a,b,c,f in _DATA})
SUBJECT_THEMES=MappingProxyType({k:title for gid,title,k,n,a,b,c,f in _DATA})
PALETTES={k:(a,b,c) for gid,title,k,n,a,b,c,f in _DATA};EVENT_KINDS=MappingProxyType({})
def _rgb(h):return tuple((int(h[j:j+2],16)/255.)**2.2 for j in (0,2,4))
def _p(k):return tuple(_rgb(h) for h in PALETTES[k])
_WHITE=_rgb('EEE2BF');_GREEN=_rgb('4B956C');_DARK=_rgb('463641');_BROWN=_rgb('8D5E3C');_RED=_rgb('C84D49');_GOLD=_rgb('DDBE48')
def _place(b,parts,pos=(0,0,0),scale=1,angles=(0,0,0)):b.parts+=_copy_pose(parts,angles,(scale,scale,scale),pos)
def _stream(b,start,end,r,c,bend=0):
 b.tube([(start[0]*(1-u)+end[0]*u+bend*math.sin(u*math.pi),start[1]*(1-u)+end[1]*u,start[2]*(1-u)+end[2]*u) for u in b.np.linspace(0,1,65)],r,c)
def _vessel(b,r=24,depth=18,y=-15,c=None,liquid=None,handles=False,square=False):
 if c is None:c=_rgb('577F88')
 if square:
  b.box((0,y-depth/2,0),(r*2,3,r*1.7),c)
  for ss in (-1,1):b.box((ss*r,y,0),(2.5,depth,r*1.7),c);b.box((0,y,ss*r*.85),(r*2,depth,2.5),c)
 else:b.profile([(0,y-depth*.5),(r*.55,y-depth*.5),(r,y+depth*.5),(r-1.5,y+depth*.5),(r*.5,y-depth*.34),(0,y-depth*.34)],color=c)
 top=y+depth*.30
 if liquid is not None:b.ball((0,top,0),(r-2,.7,r-2),liquid)
 if handles:
  for ss in (-1,1):b.tube([(ss*(r-1),y+depth*.3,0),(ss*(r+8),y+depth*.35,0),(ss*(r+9),y-depth*.05,0),(ss*(r-1),y-depth*.10,0)],.8,c)
 return top

def _plate(b,r=28,c=None):
 if c is None:c=_rgb('91ADB1')
 b.profile([(0,-15),(r*.8,-15),(r,-10),(r,-8.5),(r*.8,-12),(0,-12)],color=c)
 return -10

def _dice(b,pos,n,c,rx=18,rz=18,size=(3,3,3)):
 for j in range(n):
  t=j*2.4;r=math.sqrt((j+.5)/n);b.box((pos[0]+rx*r*math.cos(t),pos[1]+j%3*.7,pos[2]+rz*r*math.sin(t)),size,c,angle=t)
def _beans(b,pos,n,c,rx=18,rz=18,s=1.5):
 for j in range(n):
  t=j*2.4;r=math.sqrt((j+.5)/n);b.ball((pos[0]+rx*r*math.cos(t),pos[1]+j%3*.4,pos[2]+rz*r*math.sin(t)),(s,s*.65,s*1.5),c)
def _leaf(b,pos,ang,w,l,c,curl=3):b.blade(pos,ang,w,l,c,curl)
def _disc(b,pos,r,c,h=.8):b.profile([(0,-h/2),(r,-h/2),(r,h/2),(0,h/2)],pos,c)
def _egg(b,pos,s=1):
 b.ball(pos,(5*s,1.1*s,7*s),_WHITE);b.ball((pos[0],pos[1]+1.1*s,pos[2]),(2.8*s,.6*s,3.4*s),_GOLD)
def _bread(b,pos,size,c,crust=None):
 b.box(pos,size,_BROWN if crust is None else crust);b.box((pos[0],pos[1]+.2,pos[2]+.2),(size[0]*.93,size[1]*.88,size[2]*.96),c)
def _meat(b,pos,size,c):
 b.ball(pos,size,c)
 for j in range(4):x=pos[0]+(j-1.5)*size[0]*.4;b.tube([(x,pos[1]+size[1]*.9,pos[2]-size[2]*.8),(x+1,pos[1]+size[1],pos[2]+size[2]*.8)],.22,_BROWN)
def _spoon(b,pos,c,liquid,angle=-.5):
 q=_Builder(c);q.ball((0,0,0),(6,.6,9),c);q.ball((0,.6,0),(4,.3,6),liquid);q.tube([(0,0,-7),(0,0,-30)],.7,c);_place(b,q.finish(),pos,1,(.4,0,angle))

def _soup(b,k,p):
 a,inside,accent=p;np=b.np
 if k=='gazpacho':
  y=_vessel(b,21,10,-21,accent,a)
  q=_Builder(accent);q.profile([(0,-13),(10,-13),(11,4),(5,12),(4,22),(0,22)],color=accent);q.tube([(9,4,0),(18,4,0),(18,-8,0),(10,-10,0)],.8,inside);_place(b,q.finish(),(17,15,0),1,(0,0,.55))
  _stream(b,(7,29,2),(-7,y+1,3),1.1,a,3);_dice(b,(0,y+1,0),12,inside,16,15,(2,1,2))
 elif k=='borscht':
  y=_vessel(b,25,18,-14,accent,a,True)
  for j in range(24):z=-18+j*1.5;b.tube([(x,y+1,z+2*math.sin(x*.2+j)) for x in np.linspace(-16,16,30)],.36,_RED)
  b.tube([(u*11*math.cos(u*math.tau*2),y+2,u*11*math.sin(u*math.tau*2)) for u in np.linspace(0,1,80)],.8,_WHITE)
  _leaf(b,(13,y+1,5),-.4,4,14,_GREEN)
 elif k=='french_onion_soup':
  y=_vessel(b,23,18,-13,accent,a,True)
  b.ball((0,y+1,0),(21,3,20),_BROWN);b.ball((0,y+3,0),(20,1.3,19),inside)
  for j in range(30):t=j*2.4;r=18*math.sqrt(j/30);b.ball((r*math.cos(t),y+4,r*math.sin(t)),(.7,.15,1.3),a)
  _spoon(b,(26,8,6),accent,inside,-.3)
 elif k=='bouillabaisse':
  y=_vessel(b,28,12,-17,accent,a,True)
  for x,z,ang in [(-12,0,.2),(8,-9,-.7),(10,12,.5)]:
   q=_Builder(inside);_meat(q,(0,0,0),(8,2,4),inside);q.tube([(-6,2.2,-3),(0,2.4,-2),(6,2.2,-3)],.4,accent);_place(b,q.finish(),(x,y+1,z),1,(0,ang,0))
  for x,z in [(-18,12),(18,-3),(0,16)]:
   for ss in (-1,1):b.ball((x+ss*2,y+3,z),(2,4,6),_DARK)
   b.ball((x,y+4,z),(1.7,1,3),inside)
 elif k=='tom_yum':
  y=_vessel(b,26,17,-15,accent,a,True)
  b.profile([(4,y-4),(6,y-4),(5,20),(3,23),(3,y-4)],color=accent)
  for j in range(4):
   x=(-1)**j*(11+j%2*7);z=(-1)**(j//2)*10
   b.tube([(x+5*math.cos(t),y+1,z+5*math.sin(t)) for t in np.linspace(-.4,math.pi*1.3,40)],1.8,inside)
   b.ball((x-4,y+1,z-3),(2,1,3),_RED)
  for j in range(3):b.tube([(-18+j*7,y+1,-10),(-14+j*7,y+2,12)],.7,_GREEN)
 elif k=='minestrone':
  y=_vessel(b,25,17,-14,accent,a,True,True)
  for color,n in [(_GOLD,14),(_GREEN,16),(_RED,12)]:_dice(b,(0,y+1,0),n,color,20,19,(3.5,2,3))
  _beans(b,(0,y+2,0),15,inside,19,17,1.6)
 elif k=='clam_chowder':
  # The bread bowl is cut open, with a detached cap showing the real crumb.
  b.profile([(0,-27),(15,-27),(25,-10),(23,4),(19,4),(17,-13),(0,-18)],color=_BROWN)
  y=-1;b.ball((0,y,0),(20,1,20),a)
  _dice(b,(0,y+1,0),15,inside,16,16,(3.5,2,3.5))
  for x,z in [(-8,-10),(11,7),(1,13)]:b.ball((x,y+2,z),(3,1,2),accent)
  _spoon(b,(25,17,4),accent,a,-.4)
  b.ball((-21,-15,16),(8,2,10),_BROWN);b.ball((-21,-12.8,16),(7,.4,8),inside)
 elif k=='goulash_stew':
  y=_vessel(b,25,22,-11,accent,a)
  for ss in (-1,1):b.tube([(ss*24,-3,0),(ss*18,22,0),(0,29,0)],.8,accent)
  for j in range(11):t=j*2.4;r=18*math.sqrt(j/11);_meat(b,(r*math.cos(t),y+2,r*math.sin(t)),(4,2.6,3),inside)
  _dice(b,(0,y+1,0),10,_GOLD,18,17,(3,2.3,3))
 elif k=='ratatouille':
  y=_vessel(b,30,8,-16,accent,None,True)
  for j in range(22):t=j*2.4;r=24*math.sqrt(j/22);x=r*math.cos(t);z=r*math.sin(t)
  for j,c in enumerate((a,_GREEN,_RED)):
   for q in range(10):t=q*2.4+j;r=23*math.sqrt(q/10);b.ball((r*math.cos(t),y+2+j*.2,r*math.sin(t)),(4.6,1.5,3),c)
  for j in range(8):x=-18+j*5;b.box((x,y+1,-12+j%3*9),(4,3,4),inside,angle=j*.4)
 elif k=='tagine_stew':
  y=_vessel(b,25,9,-22,accent,a)
  _dice(b,(0,y+1,0),12,inside,19,18,(5,3,4));_beans(b,(0,y+3,0),13,_GOLD,18,17,1.8)
  q=_Builder(accent);q.profile([(0,-12),(23,-12),(4,25),(3,28),(0,28)],color=accent);q.ring((0,-9,0),21,.7,inside);_place(b,q.finish(),(20,18,-8),.9,(0,0,-.5))
 elif k=='cassoulet':
  y=_vessel(b,27,13,-18,accent,a)
  _beans(b,(0,y+1,0),95,inside,23,20,1.5)
  for x,z,t in [(-12,0,-.3),(5,8,.2),(14,-10,.9)]:b.tube([(x-6*math.cos(t),y+3,z-6*math.sin(t)),(x+6*math.cos(t),y+3,z+6*math.sin(t))],2.3,_BROWN)
  for j in range(30):t=j*2.4;r=21*math.sqrt(j/30);b.ball((r*math.cos(t),y+3,r*math.sin(t)),(.5,.2,.6),_BROWN)
 elif k=='feijoada':
  y=_vessel(b,24,23,-10,_DARK,a,True);_beans(b,(0,y+1,0),95,_DARK,19,18,1.3)
  for j in range(8):t=j*2.4;r=15*math.sqrt(j/8);_meat(b,(r*math.cos(t),y+3,r*math.sin(t)),(4,2,3),inside)
  for x,z in [(-10,-7),(12,9)]:_disc(b,(x,y+4,z),4,accent,2)
 elif k=='gumbo':
  y=_vessel(b,27,14,-17,accent,a)
  b.ball((11,y+3,5),(10,5,10),_WHITE)
  for j in range(25):t=j*2.4;r=8*math.sqrt(j/25);b.ball((11+r*math.cos(t),y+5,5+r*math.sin(t)),(.4,.2,.8),inside)
  for x,z in [(-12,-4),(-3,12),(-6,-14)]:
   _disc(b,(x,y+1,z),3,_GREEN,1);b.flower((x,y+2,z),5,1,2,inside,0,eye=False)
  b.tube([(-19+5*math.cos(t),y+2,9+5*math.sin(t)) for t in np.linspace(-.4,4,40)],1.5,inside)
 elif k=='mulligatawny':
  y=_vessel(b,23,13,-21,accent,a);_dice(b,(0,y+1,0),12,inside,18,16,(2.3,1.5,2.3))
  _spoon(b,(16,23,2),accent,a,-.5);_stream(b,(12,20,3),(-3,y+1,4),1.2,a,2)
  for j in range(8):t=j*2.4;b.ball((12*math.cos(t),y+1,12*math.sin(t)),(.5,.3,1.3),_WHITE)
 elif k=='harira':
  y=_vessel(b,26,15,-14,accent,a)
  _beans(b,(0,y+1,0),32,inside,21,20,1.6);_beans(b,(0,y+1,0),70,_BROWN,22,20,.65)
  for j in range(14):t=j*2.4;r=18*math.sqrt(j/14);_leaf(b,(r*math.cos(t),y+2,r*math.sin(t)),t,1,4,_GREEN,0)
  b.tube([(-23,y+4,-4),(-32,y+6,0),(-33,y+2,7)],1.1,accent)
 elif k=='avgolemono':
  y=_vessel(b,25,14,-17,accent,a)
  for j in range(18):t=j*2.4;r=20*math.sqrt(j/18);x=r*math.cos(t);z=r*math.sin(t);b.tube([(x-3,y+1,z),(x,y+1.5,z+2),(x+4,y+1,z+1)],.5,inside)
  # Lemon and whisk represent tempering eggs into broth, not noodle garnish.
  b.profile([(0,0),(7,0),(7,1),(0,1)],(20,11,-7),_GOLD)
  for j in range(9):t=j*math.tau/9;b.tube([(10,8,0),(10+4*math.cos(t),16,4*math.sin(t)),(10,24,0)],.18,accent)
  b.tube([(10,23,0),(17,37,0)],.8,_BROWN)
 elif k=='pozole':
  y=_vessel(b,25,17,-14,accent,a)
  for j in range(40):t=j*2.4;r=20*math.sqrt(j/40);x=r*math.cos(t);z=r*math.sin(t);b.ball((x,y+1,z),(1.8,1,2),inside);b.ball((x+.6,y+1.8,z),(.5,.3,.7),accent)
  for j in range(5):t=j*.9;_disc(b,(14*math.cos(t),y+3,14*math.sin(t)),4,_WHITE,.5);b.ring((14*math.cos(t),y+3.3,14*math.sin(t)),4,.25,_RED)
 elif k=='menudo_soup':
  y=_vessel(b,24,17,-19,accent,a)
  # A large lifted honeycomb tripe piece gives the recipe its identity.
  q=_Builder(inside);q.wedge([(-10,-10),(9,-8),(11,12),(-8,15)],1,inside)
  for row in range(5):
   for j in range(4):x=-7+j*4+(row%2)*2;z=-6+row*4;q.tube([(x+1.9*math.cos(t),1,z+1.9*math.sin(t)) for t in np.linspace(0,math.tau,7)],.25,_BROWN)
  _place(b,q.finish(.8),(12,17,4),1,(0,0,-.2));b.tube([(10,22,7),(27,36,6)],.65,_BROWN)
  _dice(b,(0,y+1,0),14,inside,17,16,(3,1,3))
 elif k=='miso_soup':
  y=_vessel(b,25,17,-15,_DARK,a)
  for x,z in [(-10,-5),(11,6),(5,-13),(-2,12)]:b.box((x,y+2,z),(6,3.5,5),inside,angle=x*.05)
  for j in range(7):t=j*2.4;_leaf(b,(13*math.cos(t),y+1,13*math.sin(t)),t,3,7,_GREEN,1)
 elif k=='sundubu_jjigae':
  y=_vessel(b,22,22,-12,_DARK,a,True)
  for j in range(7):t=j*2.4;r=15*math.sqrt(j/7);b.ball((r*math.cos(t),y+2,r*math.sin(t)),(5,2.7,4),inside)
  _egg(b,(5,y+4,0),.65)
  for j in range(5):b.ring((-12+j*5,y+3,9),1,.3,_GREEN)
 elif k=='kimchi_jjigae':
  y=_vessel(b,25,18,-18,accent,a)
  for j in range(4):_leaf(b,(-15+j*9,y+2,-12),(-1)**j*.5,5,19,inside,3)
  q=_Builder(inside);q.blade((0,-13,0),.1,7,32,inside,7)
  for j in range(5):q.tube([(-4,-7+j*4,2),(4,-4+j*4,3)],.4,_WHITE)
  _place(b,q.finish(),(11,10,8),1,(0,0,-.2))
  for x in (12,15):b.tube([(x,21,8),(x+13,37,8)],.45,_BROWN)
 elif k=='samgyetang':
  y=_vessel(b,29,17,-18,accent,a)
  b.ball((0,y+5,0),(13,7,18),inside)
  for ss in (-1,1):
   b.ball((ss*12,y+7,11),(6,4,8),inside);b.tube([(ss*15,y+6,13),(ss*19,y+8,23)],2.2,inside)
   b.ball((ss*12,y+3,-9),(5,3,9),a)
  b.ball((0,y+9,0),(7,1,11),a);_beans(b,(0,y+10,0),25,_WHITE,5,9,.6)
  b.tube([(-15,y+4,-18),(-10,y+4,-10),(-15,y+4,-6)],1,_GOLD)
 elif k=='matzo_ball_soup':
  y=_vessel(b,27,14,-16,accent,a)
  for x,z,r in [(-10,-5,8),(10,-6,7),(0,12,6)]:
   b.ball((x,y+r*.4,z),(r,r*.7,r),inside)
   for j in range(12):t=j*2.4;rr=r*.7*math.sqrt(j/12);b.ball((x+rr*math.cos(t),y+r*.95,z+rr*math.sin(t)),(.2,.13,.2),_BROWN)
  for j in range(5):_disc(b,(-17+j*8,y+1,15),2,_GOLD,.6)
 elif k=='egusi_soup':
  y=_vessel(b,26,17,-15,accent,a)
  for j in range(55):t=j*2.4;r=21*math.sqrt(j/55);b.ball((r*math.cos(t),y+1,r*math.sin(t)),(1.7,1,1.3),inside)
  for j in range(8):t=j*2.4;_leaf(b,(17*math.cos(t),y+2,17*math.sin(t)),t,2.7,10,_GREEN,1)
  for x,z in [(-8,4),(8,-9),(12,11)]:_meat(b,(x,y+2,z),(4,2.5,3),_BROWN)
 elif k=='okro_soup':
  y=_vessel(b,25,15,-20,accent,a)
  for j in range(12):t=j*2.4;r=18*math.sqrt(j/12);x=r*math.cos(t);z=r*math.sin(t);_disc(b,(x,y+1,z),3,_GREEN,1.2);b.flower((x,y+2,z),5,.7,1.8,inside,0,eye=False)
  _spoon(b,(13,25,3),accent,a,-.4)
  for j in range(7):_stream(b,(9+j*.9,23,4),(-5+j*2,y+1,5),.18,inside,2)
 elif k=='caldo_verde':
  y=_vessel(b,27,13,-16,accent,a)
  for j in range(40):z=-20+j;b.tube([(x,y+1,z+1.3*math.sin(x*.5+j)) for x in np.linspace(-19,19,30)],.20,_GREEN)
  for x,z in [(-12,-9),(11,8),(3,-14)]:_disc(b,(x,y+2,z),4,accent,1);b.ring((x,y+2.6,z),3,.3,inside)
 elif k=='pea_soup':
  y=_vessel(b,24,13,-20,accent,a)
  b.tube([(u*15*math.cos(u*math.pi*3),y+1,u*15*math.sin(u*math.pi*3)) for u in np.linspace(0,1,90)],.5,inside)
  for j in range(8):t=j*.8;b.ball((16*math.cos(t),y+1.3,16*math.sin(t)),(1.1,.7,1.1),a)
  _spoon(b,(18,18,4),accent,a,-.7)
 elif k=='vichyssoise':
  y=_vessel(b,21,10,-24,accent,a)
  q=_Builder(accent);q.profile([(0,-10),(10,-10),(12,4),(8,14),(0,14)],color=accent);q.tube([(-8,10,0),(-17,16,0),(-19,18,0)],1.2,accent);_place(b,q.finish(),(17,15,-2),1,(0,0,.4))
  _stream(b,(-1,28,1),(-6,y+1,3),1.2,inside,-2)
  for j in range(8):b.tube([(-10+j*3,y+1,-3),(-8+j*3,y+1,3)],.15,_GREEN)
 elif k=='hot_sour_soup':
  y=_vessel(b,25,17,-15,accent,a)
  for j in range(24):t=j*2.4;r=20*math.sqrt(j/24);x=r*math.cos(t);z=r*math.sin(t);b.tube([(x-4,y+1,z),(x,y+1.5,z+2),(x+5,y+1,z)],.21,inside)
  for j in range(7):b.box((-17+j*5,y+2,(-1)**j*8),(1.7,1.4,9),_WHITE,angle=j*.2)
  for x,z in [(-12,3),(7,-10),(14,9)]:b.blade((x,y+1,z),.3,3,8,_DARK,4)
 elif k=='chanko_nabe':
  y=_vessel(b,28,24,-18,accent,a,True)
  for j in range(6):_leaf(b,(-21+j*8,y+1,-11),(-1)**j*.25,5,34-abs(j-2)*3,inside if j%2 else _GREEN,6)
  for x,z in [(-13,9),(1,10),(14,8)]:b.ball((x,y+4,z),(4.2,3,4),_BROWN)
  for j in range(4):b.box((-8+j*5,y+8,0),(3.6,4,17),_WHITE,angle=.15)
 elif k=='chili_con_carne':
  y=_vessel(b,25,19,-14,accent,a,True,True)
  _beans(b,(0,y+1,0),65,_RED,21,19,1.7);_dice(b,(0,y+1,0),60,_BROWN,22,20,(1.4,1,1.3));_beans(b,(0,y+2,0),18,inside,17,17,.6)
 else:
  y=_vessel(b,25,16,-15,accent,a,True);_beans(b,(0,y+1,0),130,_DARK,21,20,.7)
  b.tube([(u*17*math.cos(u*math.pi*3),y+2,u*17*math.sin(u*math.pi*3)) for u in np.linspace(0,1,100)],.65,inside)

def _salad(b,k,p):
 a,inside,accent=p;np=b.np
 if k=='som_tam':
  y=_vessel(b,23,28,-14,_BROWN,None)
  for j in range(55):t=j*2.4;r=18*math.sqrt(j/55);x=r*math.cos(t);z=r*math.sin(t);b.tube([(x-5,y+1,z),(x,y+2,z+2),(x+7,y+1,z+1)],.25,a)
  b.tube([(7,y+3,0),(22,34,0)],3,accent)
  for j in range(5):b.tube([(-15+j*6,y+3,-12),(-11+j*6,y+3,14)],.7,_GREEN)
  _dice(b,(0,y+2,0),8,_RED,16,16,(3,2,3));return
 if k=='esquites':
  y=_vessel(b,16,38,-3,accent,a)
  _beans(b,(0,y+1,0),70,a,13,13,1.3)
  b.tube([(u*10*math.cos(u*math.pi*4),y+3,u*10*math.sin(u*math.pi*4)) for u in np.linspace(0,1,90)],.55,_WHITE)
  for j in range(40):t=j*2.4;r=11*math.sqrt(j/40);b.ball((r*math.cos(t),y+3,r*math.sin(t)),(.2,.15,.2),_RED)
  _spoon(b,(22,26,4),accent,a,.1);return
 y=_plate(b,29,accent)
 if k=='caesar_salad':
  for j in range(5):_leaf(b,(-12+j*6,y,12),(j-2)*.3,5,33,a,5)
  _dice(b,(0,y+6,0),12,inside,20,17,(4,3,4))
  for j in range(9):t=j*2.4;r=19*math.sqrt(j/9);b.box((r*math.cos(t),y+8,r*math.sin(t)),(5,.3,2),_WHITE,angle=t)
 elif k=='caprese_salad':
  for j in range(10):
   t=j*math.tau/10;x=19*math.cos(t);z=19*math.sin(t);_disc(b,(x,y+1,z),6.5,a if j%2==0 else inside,1.3)
   if j%2==0:_leaf(b,(x,y+2,z),t,2.3,8,_GREEN,1)
 elif k=='greek_salad':
  _dice(b,(0,y+1,0),18,_RED,23,21,(5,3,4));_dice(b,(0,y+2,0),16,a,23,20,(4,2,5))
  b.box((0,y+7,0),(20,5,17),inside,angle=.15)
  for j in range(7):t=j*math.tau/7;b.ball((18*math.cos(t),y+5,18*math.sin(t)),(2,1.3,2.5),_DARK)
  b.tube([(-8,y+10,-5),(6,y+10,5)],.25,_GREEN)
 elif k=='cobb_salad':
  for row,c in enumerate((a,_WHITE,_RED,_GOLD,accent,_GREEN)):
   for j in range(9):b.box((-21+row*8,y+2+j%2,(-4+j)*5),(5,2,3),c,angle=(j%2-.5)*.2)
  for x in (-12,12):_egg(b,(x,y+5,11),.7)
 elif k=='nicoise_salad':
  for j in range(6):t=j*math.tau/6;_leaf(b,(10*math.cos(t),y,10*math.sin(t)),t,4,18,a,3)
  _meat(b,(0,y+4,0),(11,2,9),inside)
  for x,z in [(-17,9),(17,-7)]:_egg(b,(x,y+3,z),.8)
  for j in range(7):b.tube([(-17+j*2,y+2,-14),(-14+j*2,y+3,2)],.55,_GREEN)
  _beans(b,(0,y+3,0),8,_DARK,23,20,1.4)
 elif k=='waldorf_salad':
  _dice(b,(0,y+2,0),24,inside,23,20,(4,3,4))
  for j in range(14):t=j*2.4;r=20*math.sqrt(j/14);x=r*math.cos(t);z=r*math.sin(t);b.box((x,y+4,z),(4,1,1),a,angle=t)
  for x,z in [(-12,-8),(12,10),(-3,16)]:
   for ss in (-1,1):b.ball((x+ss*1.5,y+4,z),(2.2,1,4),accent)
   b.tube([(x,y+5,z-3),(x,y+5,z+3)],.25,_BROWN)
 elif k=='panzanella':
  _dice(b,(0,y+3,0),12,a,22,20,(7,4,6));_dice(b,(0,y+3,0),10,_RED,20,19,(5,3,5))
  for j in range(4):b.ring((-12+j*8,y+7,-6+j%2*14),4,.35,inside)
  for j in range(5):t=j*2.4;_leaf(b,(12*math.cos(t),y+5,12*math.sin(t)),t,2,7,_GREEN,1)
 elif k=='fattoush':
  for j in range(7):t=j*2.4;_leaf(b,(12*math.cos(t),y+1,12*math.sin(t)),t,4,18,a,3)
  for pos,ang in [((-14,y+8,0),.5),((11,y+6,12),-.3),((2,y+8,-13),.2)]:
   q=_Builder(inside);q.wedge([(-8,-6),(8,-6),(0,11)],.8,inside);_place(b,q.finish(),pos,1,(.5,0,ang))
  for x,z in [(-19,10),(14,-8)]:_disc(b,(x,y+5,z),4,_WHITE,.6);b.ring((x,y+5.5,z),4,.3,_RED)
 elif k=='coleslaw':
  for j in range(80):t=j*2.4;r=21*math.sqrt(j/80);x=r*math.cos(t);z=r*math.sin(t);yy=y+2+14*(1-r/22);c=a if j%4 else accent if j%3 else _GOLD;b.tube([(x-5,yy,z-2),(x,yy+1,z),(x+6,yy,z+3)],.28,c)
 elif k=='olivier_salad':
  b.profile([(0,y),(18,y),(18,y+12),(0,y+13)],color=inside)
  _dice(b,(0,y+13,0),70,a,17,17,(1.6,1.2,1.6));_dice(b,(0,y+13,0),24,_GOLD,16,16,(1.5,1,1.5));_beans(b,(0,y+14,0),25,accent,16,16,.7)
  # Exposed molded side is dotted with the same actual diced ingredients.
  for j in range(35):t=j*2.4;yy=y+2+j%5*2;b.box((18*math.cos(t),yy,18*math.sin(t)),(1.2,1.3,1),a)
 elif k=='gado_gado':
  for j in range(6):b.tube([(-21+j*3,y+2,-16),(-19+j*3,y+2,12)],.7,a)
  for j in range(8):b.box((5+j%3*7,y+3,-13+j//3*10),(5,3,6),inside,angle=j*.3)
  for x,z in [(-7,12),(14,13)]:_egg(b,(x,y+6,z),.8)
  b.ball((0,y+6,-2),(16,1.1,13),accent)
 elif k=='larb_salad':
  _dice(b,(0,y+2,0),140,a,23,21,(1.4,1.0,1.2))
  for j in range(9):t=j*2.4;r=20*math.sqrt(j/9);_leaf(b,(r*math.cos(t),y+4,r*math.sin(t)),t,1.8,7,accent,1)
  for x,z in [(-13,4),(8,13),(10,-11)]:b.ring((x,y+5,z),4,.3,_rgb('B57B9A'))
 elif k=='shuba_salad':
  poly=[(-21,-19),(21,-19),(22,13),(0,22),(-21,13)]
  for j,c in enumerate((_DARK,_WHITE,_GOLD,a)):b.wedge(poly,4,c,y=y+2+j*4)
  b.wedge([(x*.95,z*.95) for x,z in poly],2,a,y=y+17)
  b.tube([(u*12*math.cos(u*math.tau*2),y+18.3,u*12*math.sin(u*math.tau*2)) for u in np.linspace(0,1,90)],.45,inside)
 elif k=='ceviche':
  b.ball((0,y,0),(25,.6,23),inside)
  for j in range(20):t=j*2.4;r=21*math.sqrt(j/20);b.ball((r*math.cos(t),y+2,r*math.sin(t)),(3.5,1.5,2.5),a)
  for j in range(7):b.ring((-16+j*5,y+5,(-1)**j*9),3.8,.25,accent)
  _beans(b,(18,y+3,-2),7,_GOLD,5,8,1.1)
 elif k=='sunomono':
  for j in range(26):t=j*.45;r=3+j*.7;x=r*math.cos(t);z=r*math.sin(t);_disc(b,(x,y+1+j*.08,z),4.5,inside,.35);b.ring((x,y+1.3+j*.08,z),4.5,.25,a)
  for j in range(24):t=j*2.4;r=17*math.sqrt(j/24);b.ball((r*math.cos(t),y+4,r*math.sin(t)),(.25,.1,.5),accent)
 elif k=='geotjeori':
  for j in range(5):
   q=_Builder(a);q.blade((0,-20,0),(j-2)*.12,7,35,a,7);q.tube([(0,-18,1),(1,10,6)],.9,inside)
   for z in range(5):q.tube([(0,-12+z*5,4),(-4, -9+z*5,4)],.3,inside)
   _place(b,q.finish(.5),(-12+j*6,y+8+j%2*2,0),1,(0,j*.3,.12*j))
 elif k=='palmito_salad':
  for x,z,r in [(-11,-9,5),(10,7,6),(9,-10,4),(-12,12,4.5)]:
   b.profile([(0,0),(r,0),(r,8),(0,8)],(x,y,z),a)
   for rr in (r*.4,r*.7):b.ring((x,y+8.3,z),rr,.22,inside)
  for j in range(4):b.ball((-4+j*3,y+4,15),(2,1,7),accent)
 elif k=='salpicon_salad':
  for j in range(70):t=j*2.4;r=22*math.sqrt(j/70);x=r*math.cos(t);z=r*math.sin(t);yy=y+2+10*(1-r/22);b.tube([(x-4,yy,z),(x,yy+2,z+2),(x+5,yy,z+1)],.38,a if j%4 else inside)
  for j in range(8):t=j*.8;_leaf(b,(18*math.cos(t),y+4,18*math.sin(t)),t,2,9,accent,1)
 elif k=='lyonnaise_salad':
  for j in range(22):t=j*2.4;r=20*math.sqrt(j/22);x=r*math.cos(t);z=r*math.sin(t);b.tube([(x+2*math.sin(u*13),y+u*10,z+u*5) for u in np.linspace(0,1,25)],.35,a)
  _dice(b,(0,y+4,0),15,accent,20,18,(2,1.5,5));b.ball((0,y+10,0),(9,3,9),_WHITE);b.ball((2,y+12,0),(4,1,4),inside);_stream(b,(3,y+12,1),(11,y+2,8),.85,inside,1)
 elif k=='wurstsalat':
  for j in range(45):t=j*2.4;r=22*math.sqrt(j/45);b.box((r*math.cos(t),y+2+j%4,r*math.sin(t)),(2.5,1.5,12-j%4),a,angle=t)
  for j in range(7):b.ring((-15+j*5,y+7,(-1)**j*9),4,.28,accent)
 elif k=='lentil_salad':
  _beans(b,(0,y+1,0),180,a,25,23,.75);_dice(b,(0,y+2,0),22,accent,23,20,(1.3,.8,1.3));_spoon(b,(21,19,5),accent,inside,-.6);_stream(b,(19,17,5),(2,y+3,5),.3,inside,2)
 elif k=='bhel_puri':
  for j in range(120):t=j*2.4;r=23*math.sqrt(j/120);b.ball((r*math.cos(t),y+3+8*(1-r/24),r*math.sin(t)),(.7,.4,2),inside)
  for j in range(35):t=j*2.4;r=19*math.sqrt(j/35);b.tube([(r*math.cos(t),y+8,r*math.sin(t)),(r*math.cos(t)+3,y+8,r*math.sin(t)+2)],.2,a)
  _dice(b,(0,y+7,0),18,accent,21,19,(1.7,1,1.5))
 elif k=='laphet_thoke':
  b.ball((0,y+3,0),(10,3,10),a)
  for j,c in enumerate((inside,accent,_WHITE,_GREEN,_GOLD)):
   ang=j*math.tau/5;_beans(b,(18*math.cos(ang),y+2,18*math.sin(ang)),18,c,6,6,.9)
  for j in range(10):t=j*2.4;b.blade((5*math.cos(t),y+5,5*math.sin(t)),t,1,5,_DARK,1)
 elif k=='miang_kham':
  for j in range(5):
   t=j*math.tau/5;x=17*math.cos(t);z=17*math.sin(t);q=_Builder(a);q.blade((0,-9,0),0,7,19,a,5)
   for zz in range(5):q.ball(((-1)**zz*2,zz*2-2,4),(1.5,.8,1.3),inside if zz%2 else accent)
   _place(b,q.finish(.65),(x,y+4,z),1,(0,t,0))
 elif k=='rujak_salad':
  for j,c in enumerate((a,_GREEN,inside)):
   for q in range(7):t=q*2.4+j;r=21*math.sqrt(q/7);b.box((r*math.cos(t),y+3+j*.5,r*math.sin(t)),(3.5,2,12),c,angle=t)
  for j in range(5):_stream(b,(-16+j*8,y+6,-12),(-13+j*8,y+6,14),.6,accent,2)
 elif k=='fennel_orange_salad':
  for j in range(5):x=-19+j*9;z=(-1)**j*10;_disc(b,(x,y+1,z),7,a,.7)
  for j in range(12):t=j*2.4;r=18*math.sqrt(j/12);b.tube([(r*math.cos(t)+5*math.cos(u),y+4,r*math.sin(t)+7*math.sin(u)) for u in np.linspace(-1.2,1.2,25)],.35,inside)
  for j in range(5):b.tube([(-10+j*5,y+5,-6),(-8+j*5,y+5,6)],.15,accent)
 elif k=='zaalouk':
  _dice(b,(0,y+2,0),100,a,23,20,(1.6,1,1.4));_dice(b,(0,y+3,0),25,accent,20,19,(2,1,2))
  b.ball((20,y+4,0),(7,2,17),_DARK);b.ball((20,y+6,0),(5.5,.8,14),inside);b.tube([(20,y+5,-16),(22,y+5,-24)],.8,_GREEN)
 elif k=='yusheng_salad':
  for j in range(7):
   ang=j*math.tau/7;c=(a,inside,accent,_WHITE,_GREEN,_RED,_GOLD)[j]
   for q in range(14):
    r=7+q*.9;x=r*math.cos(ang);z=r*math.sin(ang);b.tube([(x-2,y+3,z-2),(x,y+4+q*.15,z),(x+2,y+3,z+3)],.20,c)
  for j in range(5):b.ball((-10+j*5,y+8,0),(4,.5,7),_rgb('D693A0'))
 elif k=='polvo_salad':
  for j in range(5):
   t=j*math.tau/5;x=12*math.cos(t);z=12*math.sin(t);pts=[(x+6*math.cos(u+t),y+3,z+6*math.sin(u+t)) for u in np.linspace(0,4,40)];b.tube(pts,1.8,a)
   for q in range(8):u=q*.5;b.ring((x+6*math.cos(u+t),y+4.5,z+6*math.sin(u+t)),.65,.18,inside)
  _dice(b,(0,y+4,0),18,accent,21,20,(1,.7,1))
 else:
  _beans(b,(0,y+2,0),70,a,23,21,1.7)
  for j in range(7):b.ring((-17+j*5,y+5,(-1)**j*10),4,.3,accent)
  _egg(b,(0,y+7,0),1.15);_stream(b,(-20,y+6,-5),(18,y+6,6),.8,inside,1)

def _sandwich(b,k,p):
 a,inside,accent=p;np=b.np
 def bun(pos,rx,ry,rz,c,flat=False):
  b.ball(pos,(rx,ry,rz),c)
  if not flat:
   for j in range(20):t=j*2.4;r=math.sqrt(j/20);b.ball((pos[0]+rx*.8*r*math.cos(t),pos[1]+ry*.87,pos[2]+rz*.8*r*math.sin(t)),(.25,.12,.6),inside)
 def loaf(pos,rx,l,c):
  b.ball(pos,(rx,6,l),c)
  for j in range(5):z=pos[2]-l*.7+j*l*.35;b.tube([(pos[0]-rx*.6,pos[1]+5,z-2),(pos[0]+rx*.6,pos[1]+5,z+2)],.35,inside)
 if k=='hamburger':
  bun((0,-14,0),23,5,21,a,True);_meat(b,(0,-7,0),(22,4.5,20),_BROWN)
  for j in range(5):t=j*math.tau/5;_leaf(b,(9*math.cos(t),-3,9*math.sin(t)),t,4,16,accent,1)
  _disc(b,(0,0,0),18,_RED,1.5);bun((5,14,-5),23,8,21,a)
 elif k=='hot_dog':
  for ss in (-1,1):b.ball((ss*7,-4,0),(7,8,29),a)
  b.tube([(0,0,-26),(0,3,0),(0,0,26)],4.4,inside)
  b.tube([((-1)**j*3,7,-23+j*4) for j in range(13)],.48,accent)
 elif k=='banh_mi':
  loaf((-3,-8,0),13,32,a);loaf((7,8,-5),10,31,a)
  for j in range(13):z=-25+j*4;b.tube([(-6,-1,z),(-1,3,z+3),(6,1,z+2)],1.6,_BROWN)
  for j in range(21):z=-25+j*2.5;b.tube([(-7,3,z),(2,7,z+3),(9,4,z+1)],.35,inside if j%2 else _GOLD)
  for j in range(7):z=-22+j*7;_leaf(b,(-6,5,z),(-1)**j*.5,2,8,accent,2)
 elif k=='reuben_sandwich':
  _bread(b,(0,-14,0),(36,5,31),inside,a)
  for j in range(7):
   z=-13+j*4.3;b.tube([(-14,-5,z),(-4,1,z+2),(4,-4,z),(15,0,z)],1.8,accent)
  for j in range(20):x=-13+j*1.4;b.tube([(x,1,-9),(x+1,5,0),(x-1,2,10)],.22,_WHITE)
  _bread(b,(3,10,-1),(36,5,31),inside,a)
 elif k=='club_sandwich':
  poly=[(-23,-21),(23,-21),(-23,22)]
  for y,c in [(-15,inside),(-10,_GREEN),(-6,_WHITE),(-2,inside),(3,_RED),(7,accent),(11,inside)]:b.wedge(poly,2.5,c,y=y)
  b.tube([(-8,11,-5),(-8,31,-5)],.45,_BROWN);b.ball((-8,31,-5),(1,1,1),_RED)
 elif k=='muffuletta':
  from decade_botanical_b04_46 import _sector
  for y,c in [(-14,a),(-10,inside),(-6,accent),(-3,_WHITE),(0,_RED),(3,_GREEN),(7,inside),(12,a)]:_sector(b,25,3,.1,math.pi*1.75,c,(0,y,0))
  for j in range(18):t=j*2.4;r=20*math.sqrt(j/18);b.ball((r*math.cos(t),14,r*math.sin(t)),(.25,.1,.55),inside)
 elif k=='monte_cristo':
  for x,z,ang in [(-9,0,-.15),(17,13,.25)]:
   q=_Builder(a);poly=[(-15,-17),(15,-17),(-15,17)];q.wedge(poly,11,a);q.wedge([(xx*.96,zz*.96) for xx,zz in poly],3,accent,y=1)
   for j in range(25):t=j*2.4;r=11*math.sqrt(j/25);q.ball((-3+r*math.cos(t),5.8,-3+r*math.sin(t)),(.18,.1,.18),inside)
   _place(b,q.finish(),(x,-2,z),1,(0,0,ang))
 elif k=='katsu_sando':
  for yy in (-12,10):_bread(b,(0,yy,0),(39,6,31),a,a)
  b.box((0,-1,0),(37,13,29),inside)
  for j in range(85):t=j*2.4;z=-13+j%10*2.8;x=(j//10-4)*4;b.ball((x,5.7,z),(.5,.3,.5),_BROWN)
  for j in range(12):b.tube([(-17+j*3,6.3,-11),(-16+j*3,7.2,12)],.18,accent)
 elif k=='po_boy':
  for ss in (-1,1):b.ball((ss*8,-7,0),(8,7,32),a)
  for j in range(8):z=-25+j*7;b.tube([(5*math.cos(t),0,z+5*math.sin(t)) for t in np.linspace(-.6,4.3,35)],1.8,inside)
  for j in range(6):_leaf(b,(-7,0,-23+j*9),-.3,2.5,10,accent,1)
 elif k=='lobster_roll':
  for ss in (-1,1):b.box((ss*10,-5,0),(6,14,48),a)
  b.box((0,-11,0),(20,3,47),a)
  for j in range(9):z=-20+j*5;b.ball(((-1)**j*3,3,z),(5,3.5,4),inside);b.ball(((-1)**j*3+1,5,z),(3,.7,2),_WHITE)
  for j in range(8):b.tube([(-6+j*1.8,6,-14),(-5+j*1.8,6,-9)],.15,accent)
 elif k=='doner_kebab':
  b.wedge([(-26,-22),(26,-22),(0,26)],6,a,y=-7)
  for j in range(18):x=-17+j%6*6;z=-15+j//6*9;b.tube([(x,-1,z),(x+2,5,z+3),(x+6,2,z+6)],1,inside)
  for j in range(9):_leaf(b,(-18+j*4,3,-17),(-1)**j*.4,2.7,11,accent,1)
  q=_Builder(a);q.wedge([(-26,-22),(26,-22),(0,26)],3,a);_place(b,q.finish(),(0,9,-5),1,(.23,0,0))
 elif k=='roujiamo':
  bun((0,-8,0),25,4,24,a,True);_dice(b,(0,-1,0),100,inside,22,19,(1.7,1.2,1.5));_dice(b,(0,2,0),20,accent,20,18,(.8,.6,.8));bun((8,10,-6),24,3.5,23,a,True)
 elif k=='vada_pav':
  bun((0,-15,0),21,5,20,a,True);b.ball((0,-3,0),(17,13,17),inside)
  b.ball((0,8,0),(14,1,13),accent);bun((6,18,-4),21,6,20,a)
  b.tube([(-18,-5,13),(-24,4,12),(-21,13,11)],.75,_GREEN)
 elif k=='bunny_chow':
  b.box((0,-15,0),(42,6,38),a)
  for ss in (-1,1):b.box((ss*18,-2,0),(6,23,38),a);b.box((0,-2,ss*16),(31,23,6),a)
  _dice(b,(0,4,0),20,inside,14,12,(5,4,4));_dice(b,(0,7,0),10,accent,14,12,(3,2,3))
  b.box((25,-19,8),(9,7,10),inside,angle=.3)
 elif k=='francesinha':
  _plate(b,29,accent);b.ball((0,-10,0),(26,.6,25),accent)
  for yy,c in [(-6,a),(-1,_BROWN),(3,_RED),(7,a),(11,_GOLD)]:b.box((0,yy,0),(31,4,28),c)
  for ss in (-1,1):b.box((ss*15,6,0),(1,13,27),inside)
  b.box((0,14,0),(33,1.5,30),inside);_stream(b,(-15,13,3),(-19,-8,7),1,inside,1)
 elif k=='pambazo':
  bun((0,-10,0),25,6,21,a,True);_dice(b,(0,-1,0),23,inside,21,18,(4,3,4));_dice(b,(0,1,0),25,_BROWN,21,17,(2,1.5,2))
  for j in range(6):_leaf(b,(-17+j*6,3,-8),(-1)**j*.4,3,16,accent,1)
  bun((6,15,-5),24,7,21,a)
 elif k=='mollete':
  loaf((0,-10,0),17,31,a);b.ball((0,-3,0),(14,1,28),_BROWN)
  for j in range(10):z=-25+j*5;b.tube([(-11,0,z),(0,2,z+1),(12,0,z)],.75,inside)
  _dice(b,(0,1,0),16,accent,11,25,(2,1,2))
 elif k=='sabich':
  b.ball((0,-9,-2),(24,5,25),a)
  b.wedge([(-24,-24),(24,-24),(0,25)],2,a,y=10)
  for j in range(4):b.ball((-10+j*7,0,-5),(4,2,15),accent)
  _egg(b,(-11,5,12),1.0);_egg(b,(9,6,8),.9)
  for j in range(6):_leaf(b,(-17+j*6,3,-12),(j-3)*.2,2.5,12,_GREEN,2)
 elif k=='arayes':
  for j,(x,z,ang) in enumerate([(-15,-10,-.2),(14,-8,.4),(0,16,.1)]):
   q=_Builder(a);poly=[(-13,-12),(13,-12),(0,15)];q.wedge(poly,5,a);q.wedge([(-12,-11),(12,-11),(0,14)],2,accent,y=.5)
   q.mesh([(-12,-1,-12.1),(12,-1,-12.1),(12,1.5,-12.1),(-12,1.5,-12.1)],[0,1,2,0,2,3],accent)
   for xx in range(-8,10,4):q.tube([(xx,2.7,-8),(xx+3,2.7,7)],.45,_BROWN)
   _place(b,q.finish(),(x,-5,z),1,(0,0,ang))
 elif k=='french_dip':
  q=_Builder(a);q.ball((0,-6,0),(10,5,30),a);q.ball((5,6,0),(8,4,29),a)
  for j in range(10):z=-23+j*5;q.tube([(-7,0,z),(0,4,z+1),(7,1,z+3)],1.5,inside)
  _place(b,q.finish(),(6,13,0),.85,(.5,0,-.25))
  q=_Builder(accent);_vessel(q,15,13,-16,accent,_BROWN);_place(b,q.finish(),(-12,-13,3),1)
 elif k=='sloppy_joe':
  bun((0,-16,0),23,5,21,a,True);_dice(b,(0,-6,0),100,inside,21,20,(2.5,2,2))
  for j in range(9):t=j*.7;b.ball((23*math.cos(t),-11,22*math.sin(t)),(2,3,2),inside)
  bun((8,16,-6),23,7,21,a)
 elif k=='fluffernutter':
  q=_Builder(a);_bread(q,(0,0,0),(31,5,29),inside,a);q.box((0,3,0),(29,.8,27),accent);_place(b,q.finish(),(-15,-12,0),1,(0,0,-.3))
  q=_Builder(a);_bread(q,(0,0,0),(31,5,29),inside,a);q.box((0,-3,0),(29,.8,27),_WHITE);_place(b,q.finish(),(15,17,0),1,(0,0,-.4))
  for j in range(11):z=-12+j*2.4;_stream(b,(-5,-8,z),(5,12,z),.5,_WHITE,2*math.sin(j))
 elif k=='ice_cream_sandwich':
  for yy in (-9,9):
   b.box((0,yy,0),(48,4,28),a)
   for j in range(45):b.ball((-21+j%9*5.3,yy+2.1,-11+j//9*5.5),(.55,.2,.55),accent)
  b.box((0,0,0),(45,14,26),inside)
 elif k=='mitraillette':
  loaf((0,-13,0),16,32,a)
  for j in range(9):z=-25+j*6;_meat(b,(0,-5,z),(11,1.4,3),accent)
  for j in range(30):x=(j%6-2.5)*4;z=(j//6-2)*7;b.box((x,1+j%3*2,z),(2,2,17-j%4),inside,angle=j*.33)
  b.tube([((-1)**j*9,7,-24+j*4) for j in range(13)],.5,_WHITE)
 elif k=='smorrebrod':
  _bread(b,(0,-11,0),(44,5,31),a,_DARK)
  for j in range(4):x=-14+j*9;b.tube([(x,-4,-10),(x+3,3,-1),(x,-2,10)],2.7,accent)
  _egg(b,(9,5,5),.9)
  for j in range(4):_leaf(b,(-17+j*7,3,-9),(-1)**j*.4,2,8,_GREEN,1)
 elif k=='croque_monsieur':
  for yy,c in [(-10,a),(-5,accent),(0,inside),(4,a)]:b.box((0,yy,0),(40,4,33),c)
  b.box((0,7,0),(41,2,34),inside)
  for j in range(35):t=j*2.4;r=16*math.sqrt(j/35);b.ball((r*math.cos(t),8.2,r*math.sin(t)),(.8,.15,1.3),_BROWN)
 elif k=='welsh_rarebit':
  _bread(b,(0,-9,0),(47,6,32),inside,_BROWN);b.ball((0,-4,0),(24,1.5,17),a)
  for j in range(5):x=-17+j*8;_stream(b,(x,-4,14),(x+1,-14,19),.7,a,1)
  for j in range(20):t=j*2.4;r=20*math.sqrt(j/20);b.ball((r*math.cos(t),-2.4,r*.7*math.sin(t)),(.3,.13,.5),accent)
 elif k=='pan_bagnat':
  bun((0,-14,0),25,5,24,a,True);b.ball((0,-7,0),(22,1,20),inside)
  for j in range(15):t=j*2.4;r=18*math.sqrt(j/15);b.ball((r*math.cos(t),-3,r*math.sin(t)),(3,1.3,2),_BROWN)
  for j in range(7):t=j*math.tau/7;_leaf(b,(10*math.cos(t),1,10*math.sin(t)),t,2.5,12,accent,1)
  bun((14,16,-9),22,6,22,a)
 elif k=='torta_de_tamal':
  for ss in (-1,1):b.ball((ss*8,-5,0),(7,6,30),a)
  b.box((0,2,0),(17,12,45),inside)
  for j in range(15):z=-21+j*3;b.tube([(-8,8,z),(8,8,z)],.22,accent)
  _stream(b,(-5,9,-18),(5,9,19),.8,_RED,1)
 elif k=='cubano_sandwich':
  for yy,c in [(-8,a),(-4,_BROWN),(-1,accent),(2,_WHITE),(5,a)]:b.box((0,yy,0),(21,3,61),c)
  for j in range(8):z=-26+j*7;b.tube([(-9,6.8,z-2),(9,6.8,z+2)],.45,_BROWN)
  for z in (-15,3,17):b.box((0,0,z),(17,.7,5),_GREEN,angle=.1)
 else:
  for ss in (-1,1):b.ball((ss*9,-5,0),(8,6,31),a)
  b.wedge([(-11,-26),(11,-26),(12,23),(-10,23)],13,inside,y=1)
  for j in range(16):t=j*2.4;r=math.sqrt(j/16);b.ball((7*r*math.cos(t),7.7,22*r*math.sin(t)),(2,.3,2),accent)

def _sauce(b,k,p):
 a,inside,accent=p;np=b.np
 if k=='pesto_sauce':
  y=_vessel(b,22,22,-17,accent,a)
  for j in range(16):t=j*2.4;r=16*math.sqrt(j/16);_leaf(b,(r*math.cos(t),y+1,r*math.sin(t)),t,1.6,6,inside,1)
  _beans(b,(0,y+2,0),15,_WHITE,17,16,.65);b.tube([(5,y+2,3),(22,31,3)],3.2,_BROWN)
  for pos,t in [((-23,-16,7),-.7),((-17,-10,11),.3)]:_leaf(b,pos,t,4,14,_GREEN,2)
 elif k=='hollandaise_sauce':
  _vessel(b,23,22,-20,accent,None,True);y=_vessel(b,20,13,-4,inside,a)
  for j in range(10):t=j*math.tau/10;b.tube([(8,y+1,2),(8+4*math.cos(t),y+10,2+4*math.sin(t)),(8,y+18,2)],.18,accent)
  b.tube([(8,y+18,2),(19,36,2)],.8,_BROWN)
  for j in range(4):b.box((-24+j*4,-22,12),(3,2,3),_GOLD)
 elif k=='bechamel_sauce':
  y=_vessel(b,23,18,-18,accent,a)
  b.tube([(22,-13,0),(39,-5,0)],1.3,accent)
  q=_Builder(inside);q.profile([(0,-10),(9,-10),(10,4),(6,12),(0,12)],color=inside);q.tube([(-8,7,0),(-14,12,0)],1.1,inside);_place(b,q.finish(),(19,23,0),1,(0,0,.55))
  _stream(b,(4,32,2),(-2,y+1,3),.8,_WHITE,2)
 elif k=='espagnole_sauce':
  y=_vessel(b,29,9,-19,accent,a)
  b.tube([(28,-14,0),(42,-2,0)],1,accent)
  _dice(b,(0,y+1,0),16,inside,22,20,(4,2,4));_dice(b,(0,y+1,0),10,_GOLD,19,19,(3,1.5,3))
  _spoon(b,(7,22,5),_BROWN,a,-.45);_stream(b,(3,19,5),(-5,y+1,4),.6,a,-2)
 elif k=='marinara_sauce':
  y=_vessel(b,27,12,-16,accent,a,True)
  for j in range(22):t=j*2.4;r=21*math.sqrt(j/22);b.ball((r*math.cos(t),y+1,r*math.sin(t)),(2.5,1.3,2.4),inside)
  for j in range(5):t=j*1.2;_leaf(b,(12*math.cos(t),y+2,12*math.sin(t)),t,2.5,9,_GREEN,1)
  b.tube([(-9,y+1,0),(19,27,5)],1.1,_BROWN)
  b.ball((-25,-18,18),(5,4,5),a)
 elif k=='romesco_sauce':
  y=_vessel(b,19,15,-19,accent,a)
  for j in range(35):t=j*2.4;r=14*math.sqrt(j/35);b.ball((r*math.cos(t),y+1,r*math.sin(t)),(.45,.2,.5),inside)
  # Split roasted pepper is larger than the dipping bowl.
  b.ball((18,14,0),(9,23,5),_RED);b.ball((18,14,4),(6.5,19,1),a)
  for j in range(12):t=j*2.4;r=math.sqrt(j/12);b.ball((18+7*r*math.cos(t),14+18*r*math.sin(t),5),(.4,.2,1),_DARK)
  b.tube([(18,35,0),(23,40,0)],.9,_GREEN);_beans(b,(-22,-21,8),6,inside,6,8,1.3)
 elif k=='harissa_paste':
  y=_vessel(b,20,20,-19,_BROWN,a)
  b.tube([(0,y+1,0),(23,30,4)],3,accent)
  for j in range(4):
   x=-26+j*6;pts=[(x+5*math.sin(u*3),5+26*u,3) for u in np.linspace(0,1,45)];b.tube(pts,1.2,inside if j%2 else a);b.tube([(pts[-1][0],31,3),(pts[-1][0]+2,36,3)],.5,_GREEN)
  for j in range(15):t=j*2.4;r=14*math.sqrt(j/15);b.box((r*math.cos(t),y+1,r*math.sin(t)),(.8,.3,.9),_RED,angle=t)
 elif k=='gochujang_paste':
  b.profile([(0,-29),(17,-29),(23,-8),(22,14),(17,24),(17,27),(15,27),(16,20),(0,20)],color=accent)
  b.ball((0,24,0),(15,1.5,15),a);b.tube([(u*11*math.cos(u*math.pi*3),25.7,u*11*math.sin(u*math.pi*3)) for u in np.linspace(0,1,100)],.45,inside)
  q=_Builder(accent);q.profile([(0,-1),(23,-1),(23,2),(0,5)],color=accent);_place(b,q.finish(.7),(25,-19,12),.7,(0,0,.4))
  for yy in (-19,-8,3):b.ring((0,yy,0),21,.3,_BROWN)
 elif k=='salsa_verde':
  y=_vessel(b,22,16,-8,_DARK,a)
  for j in range(3):t=j*math.tau/3;b.tube([(15*math.cos(t),-15,15*math.sin(t)),(18*math.cos(t),-32,18*math.sin(t))],2.2,_DARK)
  b.tube([(8,y+1,0),(25,29,0)],2.7,accent)
  for x,z in [(-23,12),(21,15)]:
   b.ball((x,-18,z),(5,5,5),inside)
   for j in range(4):b.blade((x,-20,z-3),j*math.tau/4,2.6,10,accent,2)
  _dice(b,(0,y+1,0),25,inside,16,15,(1,.5,1))
 elif k=='chimichurri_sauce':
  y=_vessel(b,28,8,-22,accent,inside)
  _dice(b,(0,y+1,0),130,a,24,22,(1.5,.5,1));_dice(b,(0,y+1,0),25,_WHITE,22,20,(.8,.3,.8));_dice(b,(0,y+1,0),16,_RED,21,19,(.6,.3,.8))
  _spoon(b,(13,22,4),accent,a,-.3);_stream(b,(11,21,4),(-2,y+1,5),.4,a,1)
 elif k=='sauce_gribiche':
  y=_vessel(b,21,12,-20,accent,a);_dice(b,(0,y+1,0),40,_WHITE,17,17,(1.5,.8,1.5));_dice(b,(0,y+1,0),22,_GOLD,17,16,(1,.6,1));_beans(b,(0,y+2,0),15,accent,16,16,.8)
  q=_Builder(_WHITE);q.ball((0,0,0),(8,12,6),_WHITE);q.ball((0,0,5),(4,5,.8),_GOLD);_place(b,q.finish(),(23,13,5),1,(0,0,-.3))
 elif k=='mayonnaise_sauce':
  b.profile([(0,-27),(15,-27),(17,18),(15,23),(0,23)],color=a)
  for j in range(11):t=j*math.tau/11;b.tube([(0,8,0),(5*math.cos(t),22,5*math.sin(t)),(0,33,0)],.2,accent)
  b.tube([(0,32,0),(11,44,0)],.9,_BROWN)
  q=_Builder(accent);q.profile([(0,-10),(7,-10),(6,9),(3,15),(0,15)],color=accent);_place(b,q.finish(),(27,25,0),.8,(0,0,.8));_stream(b,(17,30,3),(2,20,4),.28,inside,2)
 elif k=='tahini_paste':
  # Two grinding millstones and an emerging ribbon of sesame paste.
  b.profile([(0,-21),(25,-21),(25,-12),(0,-12)],color=accent)
  q=_Builder(inside);q.profile([(4,-5),(22,-5),(22,5),(4,5),(4,-5)],color=inside);q.tube([(16,5,0),(16,20,0)],1,_BROWN);_place(b,q.finish(),(0,1,0),1,(0,0,.1))
  b.profile([(0,-12),(23,-12),(23,-9),(0,-9)],color=a)
  _stream(b,(20,-9,3),(30,-27,10),1.5,a,1);_beans(b,(0,7,0),50,_WHITE,14,13,.35)
 elif k=='tzatziki_sauce':
  y=_vessel(b,25,12,-20,accent,_WHITE)
  for j in range(30):t=j*2.4;r=20*math.sqrt(j/30);x=r*math.cos(t);z=r*math.sin(t);b.tube([(x-3,y+1,z),(x,y+2,z+2),(x+4,y+1,z+1)],.25,a)
  # Grated cucumber curls are lifted by a fork.
  for j in range(8):_stream(b,(14+j*.5,28,3),(1+j,y+2,4),.20,a,2*math.sin(j))
  b.tube([(16,23,2),(30,39,2)],.65,accent)
  for j in range(4):b.tube([(14+j*1.2,23,2),(12+j*1.2,28,2)],.2,accent)
 elif k=='nuoc_cham':
  y=_vessel(b,24,9,-21,accent,a)
  _dice(b,(0,y+1,0),35,_WHITE,20,19,(.8,.3,1));_dice(b,(0,y+1,0),16,_RED,20,18,(1,.4,1))
  _spoon(b,(17,20,3),accent,a,-.65)
  b.profile([(0,-.5),(9,-.5),(9,.5),(0,.5)],(-22,13,4),_GREEN)
  b.profile([(0,.7),(7.5,.7),(7.5,1),(0,1)],(-22,13,4),inside)
 elif k=='soy_sauce':
  b.profile([(0,-29),(22,-29),(25,-5),(23,21),(21,22),(21,17),(0,17)],color=accent)
  b.ball((0,18,0),(21,.6,21),a)
  for yy in (-23,-9,5,18):b.ring((0,yy,0),24,.7,_BROWN)
  for j in range(12):t=j*math.tau/12;b.tube([(23*math.cos(t),-26,23*math.sin(t)),(25*math.cos(t),-5,25*math.sin(t)),(23*math.cos(t),19,23*math.sin(t))],.2,inside)
  b.ball((11,32,3),(6,.8,5),_BROWN);b.ball((11,33,3),(4.5,.3,3.8),a);b.tube([(15,32,3),(32,42,3)],.8,_BROWN);_stream(b,(7,32,4),(-1,19,4),.6,a,1)
 elif k=='teriyaki_sauce':
  y=_vessel(b,25,8,-23,accent,a);b.tube([(24,-17,0),(40,-6,0)],1.1,accent)
  b.box((8,27,3),(11,2,8),_BROWN);b.tube([(8,28,3),(16,42,3)],1,_BROWN);b.box((8,25.8,3),(10,.5,7),a)
  _stream(b,(3,25,4),(-5,y+1,5),1.0,a,2)
 elif k=='oyster_sauce':
  y=_vessel(b,19,12,-24,accent,a)
  for x,y0,z,ang in [(-20,8,0,-.5),(9,17,-3,.4),(25,3,4,.7)]:
   q=_Builder(accent);q.ball((0,0,0),(8,1,13),accent);q.ball((0,1,0),(6,.5,10),_WHITE);q.ball((0,1.6,0),(3,.5,5),inside)
   for j in range(4):q.ring((0,1.8,0),3+j*2,.18,accent)
   _place(b,q.finish(.5),(x,y0,z),1,(0,0,ang))
  _stream(b,(10,20,2),(0,y+1,4),.7,a,1)
 elif k=='worcestershire_sauce':
  b.profile([(0,-30),(11,-30),(12,5),(6,14),(4,17),(4,34),(0,34)],color=a)
  b.profile([(0,31),(5,31),(5,36),(0,36)],color=accent)
  b.box((0,-1,11),(18,20,.5),inside)
  for j in range(3):b.tube([(19+j*3,-26,3),(26+j*2,-16,3),(21+j*3,-5,3)],1.1,_BROWN)
  for j in range(3):b.ball((-23+j*6,-20,6),(2,.6,7),accent)
 elif k=='prepared_mustard':
  _plate(b,27,accent);b.ball((0,-4,0),(20,8,18),a)
  for j in range(7):b.tube([(-17+j*5,3,-11),(-14+j*5,3.7,12)],.35,inside)
  _spoon(b,(17,23,4),accent,a,-.4);_stream(b,(14,22,4),(5,3,5),1.1,a,1)
  _beans(b,(-22,-9,13),40,_BROWN,6,6,.35)
 elif k=='horseradish_sauce':
  y=_vessel(b,19,11,-24,accent,a)
  # Functional grater, a root and actual falling shreds distinguish the sauce.
  q=_Builder(accent);q.box((0,0,0),(23,38,1.2),accent)
  for j in range(48):q.ring(((j%6-2.5)*3.4,(j//6-3.5)*4,1),.65,.18,_WHITE,axis='z')
  _place(b,q.finish(),(10,19,0),1,(0,0,-.4))
  b.tube([(20,20,4),(27,35,4)],3.8,inside)
  for j in range(18):_stream(b,(4+j%4,6,4),(-6+j%7,y+2,4),.13,inside,math.sin(j))
 elif k=='cranberry_sauce':
  _plate(b,28,accent)
  # Ring-ridged set cranberry gel and a broken scooped end are intrinsic forms.
  b.profile([(0,-8),(19,-8),(19,14),(0,14)],color=a)
  for yy in range(-6,15,3):b.ring((0,yy,0),19.2,.35,inside)
  for j in range(20):t=j*2.4;r=16*math.sqrt(j/20);b.ball((r*math.cos(t),14.2,r*math.sin(t)),(1.8,.6,1.5),a)
  _spoon(b,(25,16,3),accent,a,-.3)
 elif k=='satay_peanut_sauce':
  y=_vessel(b,24,13,-22,accent,a)
  _beans(b,(0,y+1,0),65,inside,19,18,.7)
  _spoon(b,(11,24,4),_BROWN,a,-.5);_stream(b,(7,22,4),(-6,y+1,4),1.1,a,1)
  for x,y0 in [(23,10),(28,19),(-24,7)]:
   for ss in (-1,1):b.ball((x+ss*1.1,y0,4),(1.7,4,1.7),inside)
   b.tube([(x,y0-3,6),(x,y0+3,6)],.25,accent)
 elif k=='bagna_cauda':
  y=_vessel(b,22,12,0,accent,a)
  # A candle burner below the warm anchovy-garlic dip is the serving structure.
  for j in range(3):t=j*math.tau/3;b.tube([(15*math.cos(t),-6,15*math.sin(t)),(18*math.cos(t),-27,18*math.sin(t))],1.1,accent)
  b.profile([(0,-29),(5,-29),(5,-23),(0,-23)],color=inside);b.blade((0,-23,0),0,2,8,_GOLD,1)
  _dice(b,(0,y+1,0),25,inside,17,16,(1.1,.6,1.8));b.tube([(-15,y+2,0),(-9,y+3,4),(-2,y+2,2)],.6,_BROWN)
 elif k=='beurre_blanc_sauce':
  y=_vessel(b,24,10,-22,accent,a)
  b.tube([(23,-17,0),(40,-7,0)],1,accent)
  for pos in [(-9,y+2,1),(3,y+2,-8),(12,y+2,7)]:b.box(pos,(5,3,5),inside)
  b.box((14,28,3),(12,2,9),accent);b.tube([(14,29,3),(28,43,3)],.8,_BROWN)
  b.box((13,25,3),(5,5,5),inside);b.box((8,12,3),(4,4,4),inside)
 elif k=='caramel_sauce':
  y=_vessel(b,25,9,-23,accent,a)
  b.tube([(24,-18,0),(39,-9,0)],1.2,accent)
  _spoon(b,(12,28,3),_BROWN,a,-.4);_stream(b,(7,25,4),(-5,y+1,4),.7,a,2)
  for j in range(6):b.box((-25+j*3,-24,17),(2.6,2.6,2.6),_WHITE,angle=j*.1)
  for j in range(5):_stream(b,(4+j*1.2,24,4),(2+j*2,y+1,4),.10,inside,2)
 elif k=='chocolate_sauce':
  y=_vessel(b,23,11,-22,accent,a)
  b.box((11,26,3),(12,2,10),_BROWN);b.box((11,24.9,3),(11,.8,9),a);b.tube([(11,27,3),(22,43,3)],.9,_BROWN)
  for j in range(4):_stream(b,(7+j*2,24,5),(-6+j*3,y+1,5),.7,a,1)
  for j in range(6):b.box((-25+j%2*7,2+j//2*7,3),(6,6,3),a);b.box((-25+j%2*7,2+j//2*7,5),(4,4,.2),inside)
 elif k=='creme_anglaise_sauce':
  y=_vessel(b,20,10,-24,accent,a)
  # Oversized wooden tasting spoon visibly carries a thin custard coating.
  q=_Builder(_BROWN);q.ball((0,0,0),(8,1,13),_BROWN);q.ball((0,1,0),(7,.35,11),inside)
  q.tube([(-5,1.5,-7),(0,1.5,0),(5,1.5,7)],.45,_BROWN);q.tube([(0,0,-11),(0,0,-34)],.9,_BROWN)
  _place(b,q.finish(.8),(8,22,4),1,(0,0,-.35));_stream(b,(9,13,7),(1,y+1,4),.35,a,1)
 elif k=='rouille_sauce':
  y=_vessel(b,21,15,-20,accent,a)
  b.tube([(3,y+1,2),(22,31,4)],2.8,_BROWN)
  for j in range(6):t=j*2.4;r=13*math.sqrt(j/6);b.ball((r*math.cos(t),y+1,r*math.sin(t)),(1,.5,1),inside)
  b.box((-25,12,2),(11,17,7),_BROWN,angle=-.3);b.box((-25,12,6),(9,15,.5),inside,angle=-.3)
  for j in range(3):b.ball((21+j*3,-20,12),(1.5,2.8,1.5),_WHITE)
 elif k=='skordalia':
  _plate(b,29,accent);b.ball((0,-5,0),(24,6,21),a)
  for j in range(9):t=-1.2+j*.3;b.tube([(u*21*math.sin(t),.8,u*19*math.cos(t)-9) for u in np.linspace(0,1,30)],.32,inside)
  b.ball((23,10,1),(7,9,5),_BROWN);b.ball((23,10,5),(5.5,7,.7),inside)
  b.tube([(-15,2,0),(20,28,4)],1,_BROWN)
 elif k=='maple_syrup':
  y=_vessel(b,29,8,-21,accent,a,True,True)
  for j in range(4):b.tube([(-25,y+1,-13+j*8),(25,y+1,-13+j*8)],.18,inside)
  q=_Builder(accent);q.profile([(0,-10),(10,-10),(14,11),(12,14),(0,14)],color=accent);q.tube([(-12,9,0),(-7,25,0),(8,25,0),(12,9,0)],.6,_BROWN);_place(b,q.finish(),(14,22,0),1,(0,0,.5))
  _stream(b,(2,29,3),(-8,y+1,4),.85,a,2)
 else:
  y=_vessel(b,21,8,-23,accent,a)
  _spoon(b,(13,25,3),_BROWN,a,-.3);_stream(b,(9,23,4),(-3,y+1,5),.38,a,1)
  q=_Builder(inside);q.profile([(0,-16),(7,-16),(7,3),(3,10),(2.5,23),(0,23)],color=inside);q.profile([(0,21),(3,21),(3,25),(0,25)],color=a);_place(b,q.finish(),(-23,11,-3),.9,(0,0,-.2))


def geometry(spec,color,base_parts=None):
 """Raw registry API and visual-owner API both return the complete authored scene."""
 k=spec.key
 if k not in SUBJECTS:raise KeyError(k)
 b=_Builder(_p(k)[0]);p=_p(k)
 if k in _GROUPS['botanical_b05_soups']:_soup(b,k,p)
 elif k in _GROUPS['botanical_b05_salads']:_salad(b,k,p)
 elif k in _GROUPS['botanical_b05_sandwiches']:_sandwich(b,k,p)
 else:_sauce(b,k,p)
 # All flat finished foods deliberately face the common orbit camera.
 tilt=.63 if k in _GROUPS['botanical_b05_salads'] else .50 if k in _GROUPS['botanical_b05_soups'] else .48 if k in _GROUPS['botanical_b05_sandwiches'] else .43
 parts=b.finish(tilt);np=b.np;xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
 for (v,ix),c,m,r in parts:
  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
 return out
