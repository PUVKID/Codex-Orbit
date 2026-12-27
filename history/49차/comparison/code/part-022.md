# Full comparison

[Index](README.md) · [Previous](part-021.md) · [Next](part-023.md)

```diff
+        for j in range(9):b.blade((j*7-30,7,0),0,2,9,red,1)
+    elif t=='lotus_lantern':
+        b.ball((0,0,0),(15,17,15),gold)
+        for row in range(2):
+            for q in range(9):
+                a=q*math.tau/9+row*.3;b.blade((9*math.cos(a),-20+row*6,9*math.sin(a)),math.sin(a)*.4,6,34-row*5,color,7)
+        b.ring((0,24,0),5,.6,br,'z');tassel((0,-23,0),15,color,11)
+    else:raise KeyError('Unmodeled artifact '+k)
+    tilt=.65 if t in ('ritual_tray','sacred_footprints','six_well_plate','manger','sycee','offering_tiers') else 0
+    return b.finish(tilt)
+
--- before/src/decade_botanical_b04_46.py
+++ after/src/decade_botanical_b04_46.py
@@ -0,0 +1,810 @@
+"""Fourth botanical production batch: four coherent new monthly subjects.
+
+All colors are authored sRGB palettes assigned to actual anatomical/material parts.
+Geometry is original, finite, normalized, and usable as raw or visual-owner API.
+No dates are assigned by this module.
+"""
+import math
+from types import MappingProxyType
+from calendar_catalog import ObjectSpec
+from decade_botanical_b02_46 import _Builder
+
+# key|Korean name|primary|inside|structural accent|recognizable physical structure
+_SPICES='''
+cinnamon_bark|계피 껍질|B56B37|E3B86C|694431|여러 얇은 껍질층이 말린 열린 나선관
+clove_bud|정향|713B3C|C28A5A|493240|긴 못자루 끝의 네 꽃받침과 둥근 봉오리
+vanilla_pod|바닐라 꼬투리|49372F|A78255|72543B|가늘게 휜 긴 두 꼬투리와 세로 봉합
+saffron_threads|사프란|C72C3B|EE8F29|7C2944|끝이 넓게 갈라진 가느다란 붉은 암술머리
+black_pepper_spike|흑후추|353A49|927754|566B55|짧은 이삭의 쭈글쭈글한 검은 작은 열매
+long_pepper|필발|976847|D4AB70|694D43|긴 원통에 촘촘히 박힌 작은 마디 열매
+cubeb_pepper|큐베브|5B4265|B39A7D|78603B|작은 둥근 열매마다 긴 꼬리 같은 과병
+allspice_berries|올스파이스|9A5C38|D6AC66|65412F|마른 구형 열매와 네 갈래 꽃받침 흉터
+juniper_berries|주니퍼 베리|416B9B|A8BBCE|315E58|푸른 분의 세 갈래 봉합 열매와 짧은 침엽
+cumin_seed|쿠민|C2A145|E6CB88|806535|가는 긴 씨의 깊은 평행 능선
+coriander_seed|고수 씨|D4B76A|EEE0B0|968547|반구로 갈라지는 작은 구형의 세로 골
+fenugreek_seed|호로파|D5A436|EFCE72|93682C|모서리진 마름모 씨의 깊은 가로 절흔
+nigella_seed|니겔라|292E46|777C9E|40455E|불규칙한 검은 삼각 피라미드 씨
+ajwain_seed|아주웨인|98A36A|D1D19A|66744B|짧은 타원 씨 표면의 굵은 다섯 능선
+caraway_seed|캐러웨이|96663F|D1A368|614832|양끝이 좁고 초승달로 휘어진 씨
+anise_seed|아니스|839B57|C4CA8B|526C42|짧은 배 모양 씨의 밝은 세로 능선
+ dill_seed|딜 씨|BA9B66|E4D4A4|806E4E|납작한 타원 날개와 짙은 중심 씨
+sumac_cluster|수마크|A52E53|D9708B|654C3E|가지 끝에 조밀한 자주색 털열매 원뿔
+annatto_pod|아나토|C95638|ED9B36|843D3D|뾰족한 가시 달린 열린 심장형 꼬투리와 빨간 씨
+asafoetida_resin|아사페티다 수지|D3B04B|EFE0A0|98783C|층이 부서진 황색 불규칙 수지 덩어리
+mastic_resin|매스틱 수지|B7CCD2|E9E8CB|718FA1|투명한 눈물형 작은 수지 방울
+frankincense_resin|유향|C5A34B|EDDA9B|827344|울퉁불퉁한 황금색 수지 알갱이
+myrrh_resin|몰약|9D473D|D28B5C|5B333C|각진 적갈색 수지 파편과 밝은 깨진 단면
+licorice_root|감초 뿌리|8C5D3C|DDBD63|563E2D|긴 나무질 뿌리의 밝은 섬유 단면
+ galangal_rhizome|갈랑갈|B55365|EDCDB0|79624D|붉은 고리 마디와 창백한 속의 굵은 근경
+lemongrass_stalk|레몬그라스|93B85B|E5DCA3|4E8A70|단단히 겹친 가는 잎집과 부푼 밑동
+pandan_leaf|판단 잎|317C68|88B695|244F51|넓고 긴 띠 잎을 한 번 매듭지은 구조
+curry_leaf_sprig|커리 잎|498959|B6C67B|315E4B|중앙 잎축 양옆에 어긋나는 광택 작은 잎
+bay_laurel_leaf|월계수 잎|688A77|B9C698|41665F|두껍고 긴 타원 잎과 고운 망상맥
+grains_of_paradise|그레인스 오브 파라다이스|B46D34|E4B779|5F4038|붉은 난형 열매의 흰 방 안 작은 각진 씨
+mahleb_kernel|마흘렙|C9AF81|EEE0BB|8C7257|배아 홈이 있는 작은 심장형 체리 종자
+sichuan_pepper|화자오|BC4C79|E4AF86|392F45|세 갈래로 벌어진 분홍 껍질과 분리된 검은 씨
+caper_bud|케이퍼|708D43|C4C47C|4A653B|겹친 꽃받침으로 닫힌 작은 타원 꽃봉오리
+'''
+_ALGAE='''
+sugar_kelp|주름다시마|9C8A35|C7B76A|4A7E7B|Saccharina latissima; 긴 한 장 잎의 물결 가장자리와 혹주름
+oarweed|손가락다시마|876647|D3A575|4A727D|Laminaria digitata; 긴 자루 끝이 손가락 띠로 갈라지는 잎
+giant_kelp|자이언트 켈프|9F8C32|D2BB61|477E78|Macrocystis pyrifera; 중앙 줄기에 기낭 달린 긴 잎이 번갈아 붙음
+bull_kelp|북방 황소켈프|A66E35|E1B15E|386F7A|Nereocystis luetkeana; 긴 한 줄기 끝 큰 기낭에서 여러 리본
+winged_kelp|날개다시마|5B8E72|ACC59A|B39F49|Alaria esculenta; 뚜렷한 중앙 중륵과 밑의 짧은 포자엽
+wakame_alga|미역|578844|B6C274|34675D|Undaria pinnatifida; 굵은 줄기 옆 깊게 갈린 잎과 밑의 주름 미역귀
+ecklonia_cava|감태|3B7C7A|8DBFA8|8EAA4D|Ecklonia cava; 짧은 자루 끝 여러 넓은 띠 엽체
+southern_bull_kelp|남방 황소켈프|9D6F42|D0AD6D|5D7F83|Durvillaea antarctica; 굵고 가죽 같은 여러 갈래의 원주 리본
+lessonia_alga|레소니아|6A5C81|B79CBC|4D8E88|Lessonia nigrescens; 굵은 분지 줄기마다 좁은 긴 날
+bladderwrack|기낭모자반말|8A923B|C4C06C|447E72|Fucus vesiculosus; 납작한 Y가지 중간의 쌍 기낭
+knotted_wrack|마디기낭말|647E91|A6C1C2|A69D4B|Ascophyllum nodosum; 긴 띠에 하나씩 큰 타원 기낭
+sargassum_muticum|외래모자반|7E9851|C7CD88|98654C|Sargassum muticum; 가는 가지에 작은 잎과 둥근 기낭
+sea_spaghetti|바다스파게티말|A27845|DEC080|537C7A|Himanthalia elongata; 단추형 기부에서 두 긴 끈이 Y분지
+channel_wrack|홈파래갈조|B2A04B|DED28F|73754A|Pelvetia canaliculata; 양 가장자리가 말린 홈 모양의 Y띠
+peacock_tail_alga|부채말|C3B28C|E4DCC1|7D9C94|Padina pavonica; 동심 띠를 가진 말린 부채형 얇은 엽체
+dictyota_alga|그물바탕말|9B684F|DCAD85|6D547B|Dictyota dichotoma; 같은 폭의 납작 리본이 반복 두 갈래
+veined_ribbon_alga|중륵그물말|BB6C69|E8B1A4|7A4364|Dictyopteris polypodioides; 중앙의 짙은 맥이 있는 분기 리본
+sea_lettuce|갈파래|77B345|D2DE92|3D8B73|Ulva lactuca; 얇고 구멍 난 밝은 잎판이 불규칙하게 주름
+ gutweed|창자파래|4B9E81|A7D2A2|2D6D73|Ulva intestinalis; 속이 빈 비틀린 가는 초록 관
+codium_fragile|청각|397B86|87B9BA|6B9C66|Codium fragile; 굵고 푹신한 원주 가지가 뿔처럼 갈라짐
+sea_grapes_alga|바다포도|56A36D|B1D486|2E7D77|Caulerpa lentillifera; 수평 포복경 위 포도알 달린 직립 가지
+feather_caulerpa|깃털옥덩굴|3B8B63|A2C58D|426F78|Caulerpa taxifolia; 한 줄기 양쪽 규칙적인 깃털형 소지
+halimeda_alga|부채마디말|9BC19A|DAE3BA|648F9A|Halimeda opuntia; 납작한 석회질 부채 마디가 사슬 연결
+mermaids_wineglass|인어술잔말|80B8AC|D9E9CC|5B91A3|Acetabularia acetabulum; 긴 한 줄기 위 방사살이 있는 작은 접시
+sailors_eyeball|바다구슬말|3F91A3|ADCFD0|315B82|Valonia ventricosa; 큰 하나의 빛나는 세포와 작은 부착돌기
+nori_alga|김 엽체|7D355E|C48FA4|4E3760|Porphyra umbilicalis; 얇은 자주색 넓은 막의 파상 가장자리
+dulse_alga|덜스|AE4B68|E4A1AC|754A78|Palmaria palmata; 납작한 손바닥형 분지와 갈라진 끝
+irish_moss_alga|아이리시모스|985A9D|D5A2C7|674B87|Chondrus crispus; 짧고 넓은 부채 가지가 여러 번 두 갈래
+false_irish_moss|돌기홍조말|BC526E|E8A9B5|79476A|Mastocarpus stellatus; 홈진 좁은 가지에 둥근 돌기가 밀집
+coralweed_alga|산호말|C66C9E|EEC5D0|8B5E9A|Corallina officinalis; 흰 관절로 나뉜 분홍 석회질 깃가지
+gracilaria_alga|꼬시래기|AD4C81|DEA4C2|654D89|Gracilaria gracilis; 둥글고 긴 붉은 줄기의 성긴 분지
+gelidium_alga|우뭇가사리|A0395D|DC90AB|62466F|Gelidium corneum; 납작한 줄기 양쪽의 촘촘한 빗살 가지
+'''
+_CHEESES='''
+emmental_cheese|에멘탈|E7C143|F5D986|9D753C|큰 둥근 구멍이 드러난 두꺼운 삼각 절편
+cheddar_cheese|체더|D79632|F0C77A|716468|천자국 원통의 부서진 단면과 작은 조각
+ gouda_cheese|하우다|C9A243|F1D386|A84E43|낮은 왁스 원반에서 빠진 부채꼴 절편
+brie_cheese|브리|E3DED0|F0D9A1|AA8A68|얇은 흰 곰팡이 원반의 흘러내리는 노랑 속
+roquefort_cheese|로크포르|C4D2C5|E8E3B5|3E7792|불규칙하게 깨진 단면의 깊은 청록 곰팡이 통로
+taleggio_cheese|탈레조|CD8664|E9CA9D|9C5363|네모난 붉은 세척 껍질과 눌린 부드러운 모서리
+epoisses_cheese|에푸아스|DA8C31|F1CB6E|98593B|주름진 주황 원반과 농후한 크림 중심
+mimolette_cheese|미몰레트|CD6028|EB9F42|825540|거친 껍질의 반구형 공과 깊은 주황 단면
+manchego_cheese|만체고|BD9B52|E4CD88|7E674B|지그재그 띠 무늬 원통 껍질과 가는 방사 홈
+valencay_cheese|발랑세|778393|E9DDC4|525C76|꼭대기가 잘린 회색 재 피라미드
+saint_maure_cheese|생트모르|72758B|E8DEC5|A68D58|가는 짚대가 중심을 관통한 재 덮인 긴 원통
+chabichou_cheese|샤비슈|DFD4C8|EDE4C8|A8998C|키가 작은 원뿔대의 불규칙한 잔주름
+neufchatel_cheese|뇌샤텔|DBD8D8|F0E1C8|B9929D|두꺼운 하트형의 흰 숙성 껍질
+langres_cheese|랑그르|CD8240|EDD1A1|9F6552|작은 원통 꼭대기의 깊은 오목 우물
+tete_de_moine|테트 드 무안|D8B15D|F0DC9B|9A7846|얇게 깎인 물결 장미 모양의 실제 치즈 로제트
+scamorza_cheese|스카모르차|B77B39|E0BA79|6F5239|가느다란 목에 끈을 묶은 훈연 배 모양
+oscypek_cheese|오스치펙|BA8445|E0BC7B|815B3A|양끝이 뾰족한 방추 몸통의 마름모 압인
+ oaxaca_cheese|오아하카|D3DCCB|ECE9CA|8CA89C|넓고 긴 치즈 띠가 실타래처럼 감긴 공
+mozzarella_cheese|모차렐라|E0E2D8|F2EBD8|A6C7C9|부드러운 흰 세 가닥을 땋은 긴 덩어리
+burrata_cheese|부라타|E6D5D5|F3E6CD|B28D9C|묶은 주머니의 열린 단면에서 크림 실이 흘러나옴
+halloumi_cheese|할루미|D8CA9E|F2E1AE|7B593D|접힌 두꺼운 직사각 위 짙은 구움 줄무늬
+feta_cheese|페타|E0E1D5|F3EDD5|8FAEAF|각진 흰 블록과 거칠게 부서진 소금물 조각
+paneer_cheese|파니르|DFCEAF|F0E3C5|9DA88A|고운 압착 기공이 있는 직육면체와 얇은 절단편
+ricotta_cheese|리코타|D5E0CF|F0EBD5|9AB6A8|바구니 자국 있는 과립성 낮은 원뿔 돔
+cottage_cheese|코티지 치즈|DDE6E1|F5EDD8|658E9C|따로 떨어진 불규칙 응유 알갱이와 약간의 유청
+mascarpone_cheese|마스카르포네|E6D5AB|F6E8C7|AD915E|넓게 펴 바른 매끈한 크림의 깊은 스패튤러 홈
+brunost_cheese|브루노스트|AE713B|D7A169|654A39|진한 캐러멜 갈색 직육면체와 얇게 말린 편
+leipajuusto_cheese|레이패유스토|C9B05C|EFDD9B|80583D|얇은 원반 위 불규칙한 짙은 구운 반점
+gamalost_cheese|가말로스트|9A6A4F|CCA375|5E4D43|매우 거친 기공이 있는 작은 갈색 입방 덩어리
+vacherin_cheese|바슈랭 몽도르|B49B6C|EED2A0|6D604D|얇은 나무띠 안의 물결진 연질 원반
+chhurpi_cheese|추르피|C2B28A|E4D2A4|8C7855|실에 꿴 단단한 작은 건조 응유 직육면체
+rushan_cheese|루샨|D5C99E|EEE1B4|A1895D|얇고 넓은 응유 시트가 열린 부채처럼 휜 구조
+'''
+_DRINKS='''
+matcha_drink|말차|4B8946|A3BF73|D5C35C|낮고 넓은 찻사발의 선명한 녹색 미세 거품
+mate_drink|마테|487355|97AB6A|B59C58|작은 박 잔의 잎 조각 표면과 굽은 금속 빨대
+rooibos_drink|루이보스|A84134|D07F51|678B9C|낮은 투명 유리잔의 붉은 차와 가는 침상 잎
+hibiscus_infusion|히비스커스 음료|B52667|DC6D9A|D2B35F|각진 유리잔의 루비색 맑은 차와 성긴 표면
+horchata_drink|오르차타|DDD6BC|F2E6C9|976B4B|큰 컵의 백색 타이거넛 음료와 갈색 가루 결
+boza_drink|보자|C5AE77|E7D6AB|8C7357|짧고 넓은 잔의 걸쭉한 발효 곡물과 둔한 기포
+kvass_drink|크바스|9D6233|D3A365|5D4938|짙은 호박색 발효 호밀 음료와 성긴 거품 고리
+salep_drink|살렙|D3C6B5|EEE0C6|AA7963|작은 컵의 뜨겁고 농후한 전분 음료와 갈색 분말
+sikhye_drink|식혜|D6B863|F0DCA6|6F9D9C|넓은 그릇의 맑은 황금 엿기름 음료와 뜬 쌀알
+sujeonggwa_drink|수정과|A74F32|D58D4F|6C8D84|넓고 낮은 잔의 적갈 음료와 둥근 곶감 및 잣
+cendol_drink|첸돌|387E5D|E9D6AB|AB693C|길쭉한 초록 젤리와 코코넛 흰층 및 갈색 시럽
+falooda_drink|팔루다|CF6E9D|EBCAD2|7960A4|가는 면과 바질씨가 든 로즈색 우유의 높고 긴 층
+bubble_tea_drink|버블티|AE8B69|E0C4A1|433D50|두꺼운 빨대 아래 검은 타피오카 구슬이 모인 잔
+lassi_drink|라씨|D9CEAF|F3E8CA|B99A53|손잡이 없는 금속 원통잔의 두꺼운 흰 요구르트 거품
+airag_drink|아이락|D9E2D5|F1EBD6|9AAEB5|넓은 나무 사발의 발효 말젖과 잔잔한 거품
+amazake_drink|아마자케|D5D3BD|EDE7CF|8D9D79|불투명한 발효 쌀 슬러리와 부드러운 쌀 입자
+makgeolli_drink|막걸리|D3DBCB|EEE8CB|5F858C|넓은 금속 사발의 흐린 쌀술과 얇은 거품테
+jaljeera_drink|잘지라|7E9A4A|C9CF8C|4C7C6B|허브 녹색 음료의 부순 향신료와 작은 기포
+aam_panna_drink|아암 판나|C3C85A|E6DEA0|6A9561|덜 익은 망고의 탁한 황록 음료와 얼음 조각
+atole_drink|아톨레|D2BA71|EEE0AF|A16D43|높은 도기잔의 매끈하고 걸쭉한 옥수수 음료
+tejuino_drink|테후이노|C89753|E9CA8D|B56939|황갈 발효 옥수수 음료의 잘게 부순 얼음과 거품
+pulque_drink|풀케|DAE3D7|F4EBDD|79A5A3|불투명 백색 아가베 발효액과 커다란 성긴 거품
+tej_drink|테지|DCAA21|F1D462|8E6C31|목이 긴 둥근 베렐레 병의 황금 벌꿀 발효주
+kombucha_drink|콤부차|BF7F3C|E6C78C|915A46|넓은 발효병 표면의 두꺼운 원형 셀룰로스 막
+switchel_drink|스위첼|9C673F|CDA06B|709C91|당밀 식초 음료의 짙은 호박층과 잔 거품
+eggnog_drink|에그노그|E0C16C|F0DFA0|A47B4B|노란 달걀 우유 음료와 높이 부푼 미세 거품
+chicha_morada_drink|치차 모라다|653575|AB6FA6|D69C4E|짙은 보라 옥수수 음료와 각진 투명 얼음
+palm_toddy_drink|토디|D4DDC9|EEE7C8|7D9D74|야자 수액 발효 음료와 얇은 기포층
+sugarcane_juice_drink|사탕수수즙|A6BE59|D5DD99|4B947F|연두색 갓 짠 수액과 세로 기포 줄기
+lemonade_drink|레모네이드|D9D15A|F0E6AA|689B8D|레몬빛 맑은 음료와 큰 얼음 및 얇은 레몬 고리
+sattu_drink|사투|A1AA75|D3D5A5|648C78|볶은 병아리콩 가루의 걸쭉한 연녹갈 음료
+kanji_drink|칸지|A64952|D88275|5A647E|당근과 겨자씨로 발효한 진홍 음료 속 긴 채소
+'''
+_GROUP_DATA=[('botanical_b04_spices','향신료 원물의 구조',_SPICES),('botanical_b04_algae','바다숲의 해조류',_ALGAE),('botanical_b04_cheese','치즈와 응고유의 형태',_CHEESES),('botanical_b04_drinks','세계의 전통 음료',_DRINKS)]
+_DATA=[];_GROUPS={}
+for gid,title,table in _GROUP_DATA:
+ rows=[[s.strip() for s in line.split('|')] for line in table.strip().splitlines()]
+ _GROUPS[gid]=[r[0] for r in rows]
+ _DATA.extend((gid,title,*r) for r in rows)
+SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_b04_'+k,'#'+a,1,1,26,32,f) for gid,title,k,n,a,b,c,f in _DATA})
+COLORS=MappingProxyType({k:'#'+a for gid,title,k,n,a,b,c,f in _DATA})
+SUBJECT_THEMES=MappingProxyType({k:title for gid,title,k,n,a,b,c,f in _DATA})
+_PALETTES={k:(a,b,c) for gid,title,k,n,a,b,c,f in _DATA}
+EVENT_KINDS=MappingProxyType({})
+def _rgb(h):return tuple((int(h[j:j+2],16)/255.)**2.2 for j in (0,2,4))
+def _palette(k):return tuple(_rgb(c) for c in _PALETTES[k])
+def _branch(b,points,r,c):b.tube(points,r,c)
+def _ribbon(b,points,width,c,curl=1):
+ # A continuous two sided sheet with a finite-thickness curved cross section.
+ np=b.np;pts=[];ix=[]
+ for j,(x,y,z) in enumerate(points):
+  u=j/max(1,len(points)-1)
+  for q in range(7):
+   v=(q/6-.5)*2;pts.append((x+v*width*(.65+.35*math.sin(math.pi*u)),y,z+curl*v*v))
+ for j in range(len(points)-1):
+  for q in range(6):o=j*7+q;n=o+7;ix.extend((o,n,o+1,o+1,n,n+1))
+ b.mesh(pts,ix,c)
+def _seed(b,pos,rx,ry,c,ridges=5,crease=None):
+ b.ball(pos,(rx,ry,rx*.55),c)
+ if crease is not None:
+  for j in range(ridges):
+   x=(j-(ridges-1)/2)*rx*1.3/max(1,ridges-1)
+   b.tube([(pos[0]+x*math.sin(t),pos[1]+ry*math.cos(t),pos[2]+rx*.55+.15) for t in b.np.linspace(.12,math.pi-.12,30)],.18,crease)
+def _placed(b,parts,pos,angles=(0,0,0),scale=(1,1,1)):
+ from botanical_visual46 import _copy_pose
+ b.parts+=_copy_pose(parts,angles,scale,pos)
+
+def _spice(b,k,p):
+ a,inside,accent=p;np=b.np
+ if k=='cinnamon_bark':
+  for z,offset,length in [(-5,-9,49),(7,13,38)]:
+   pts=[];ix=[]
+   for row in range(49):
+    t=row/48*math.tau*1.5;r=2+5*row/48
+    for q in range(9):pts.append((offset+r*math.cos(t),-length/2+length*q/8,z+r*math.sin(t)))
+   for row in range(48):
+    for q in range(8):o=row*9+q;n=o+9;ix.extend((o,n,o+1,o+1,n,n+1))
+   b.mesh(pts,ix,a)
+   b.tube([(offset+(2+5*u)*math.cos(u*math.tau*1.5),length/2+.2,z+(2+5*u)*math.sin(u*math.tau*1.5)) for u in np.linspace(0,1,80)],.35,inside)
+ elif k=='clove_bud':
+  for x,y,angle in [(-16,-5,-.5),(4,0,.15),(17,-13,.55)]:
+   q=_Builder(a);q.profile([(0,-20),(1.5,-20),(2.5,8),(4,13),(0,14)],color=a);q.ball((0,14,0),(4.5,4,4.5),inside)
+   for j in range(4):t=j*math.tau/4;q.blade((0,9,0),t,1.5,8,accent,3)
+   _placed(b,q.finish(),(x,y,0),(0,0,angle))
+ elif k=='vanilla_pod':
+  for side in (-1,1):
+   pts=[(side*8+3*math.sin(u*3),-32+64*u,side*3+2*math.sin(u*5)) for u in np.linspace(0,1,100)]
+   b.tube(pts,2,a);b.tube([(x+.7,y,z+1.7) for x,y,z in pts],.25,inside)
+   b.tube([pts[-1],(pts[-1][0]+side*3,35,pts[-1][2])],.6,accent)
+ elif k=='saffron_threads':
+  for j in range(15):
+   x=(j-7)*2.3;pts=[(x*.3+math.sin(u*5+j)*2,-26+u*(45+j%4*4),math.sin(j)*2+u*2) for u in np.linspace(0,1,45)]
+   b.tube(pts,.35,a if j%3 else inside);xx,yy,zz=pts[-1]
+   for ss in (-1,1):b.tube([(xx,yy,zz),(xx+ss*1.2,yy+3,zz+.3)],.25,inside)
+ elif k in {'black_pepper_spike','long_pepper','cubeb_pepper','allspice_berries','juniper_berries'}:
+  if k=='black_pepper_spike':
+   b.tube([(0,-29,0),(2,26,0)],.8,accent)
+   for j in range(15):
+    t=j*2.4;y=-22+j*3.2;pos=(5*math.cos(t),y,4*math.sin(t));b.ball(pos,(3.8,4,3.7),a)
+    for r in (-1,1):b.tube([(pos[0]+r*2,pos[1]-2,pos[2]+3),(pos[0]+r,pos[1]+2,pos[2]+3)],.19,inside)
+  elif k=='long_pepper':
+   for j in range(130):
+    t=j*2.4;u=j/129;r=6*math.sin(math.pi*u)**.3;b.ball((r*math.cos(t),-28+56*u,r*math.sin(t)),(1.8,2,1.5),a if j%5 else inside)
+   b.tube([(0,-28,0),(0,-36,0)],1,accent)
+  elif k=='cubeb_pepper':
+   for x,y in [(-16,8),(5,19),(16,-10),(-6,-18)]:
+    b.ball((x,y,0),(6,6,6),a);b.tube([(x,y-4,0),(x+3,y-17,0)],.55,accent)
+    b.ring((x,y,5.5),3.4,.2,inside,axis='z')
+  elif k=='allspice_berries':
+   for x,y,z,r in [(-12,11,0,10),(12,-8,2,11),(-13,-18,5,7)]:
+    b.ball((x,y,z),(r,r,r),a)
+    for j in range(4):t=j*math.tau/4;b.blade((x,y,z+r),t,1,4,accent,1)
+    b.ball((x,y,z+r),(1.1,1.1,.4),inside)
+  else:
+   b.tube([(-17,-29,0),(9,27,0)],.75,accent)
+   for j in range(10):y=-24+j*5;b.blade((-15+j*2.2,y,0),(-1)**j*1.1,.6,11,accent,1)
+   for x,y in [(-9,-8),(7,7),(5,24)]:
+    b.ball((x,y,5),(8,8,7),a)
+    for j in range(3):t=j*math.tau/3;b.tube([(x,y,12),(x+5*math.cos(t),y+5*math.sin(t),11)],.3,inside)
+ elif k in {'cumin_seed','coriander_seed','fenugreek_seed','nigella_seed','ajwain_seed','caraway_seed','anise_seed','dill_seed','mahleb_kernel'}:
+  if k=='coriander_seed':
+   for x,y,r in [(-13,5,11),(13,-12,9),(8,20,7)]:
+    b.ball((x,y,0),(r,r,r*.8),a)
+    for j in range(9):t=j*math.tau/9;b.tube([(x+r*math.sin(u)*math.cos(t),y+r*math.cos(u),r*.8*math.sin(u)*math.sin(t)+.3) for u in np.linspace(.08,math.pi-.08,30)],.3,accent)
+  elif k in {'fenugreek_seed','nigella_seed'}:
+   for j in range(7):
+    x=(j%3-1)*15;y=(j//3-1)*18
+    poly=[(-6,-5),(5,-5),(7,4),(-3,7)] if k=='fenugreek_seed' else [(-6,-5),(7,-4),(1,8)]
+    q=_Builder(a);q.wedge(poly,7,a);q.tube([(-5,3.8,0),(4,3.8,2)],.4,accent);_placed(b,q.finish(.6),(x,y,j%2*3),(0,0,j*.39))
+  elif k=='caraway_seed':
+   for j in range(6):
+    x=(j%3-1)*17;y=(j//3-.5)*23;pts=[(x+4*math.sin(u*math.pi),y-10+20*u,0) for u in np.linspace(0,1,60)];b.tube(pts,1.6,a);b.tube([(xx+1,yy,1) for xx,yy,z in pts],.24,inside)
+  elif k=='dill_seed':
+   for x,y,angle in [(-14,-12,-.4),(12,3,.3),(-9,21,-.6)]:
+    q=_Builder(a);q.ball((0,0,0),(8,12,.7),inside);q.ball((0,0,1),(4,9,1.4),a)
+    for j in (-1,0,1):q.tube([(j*2,-8,2),(j*2,8,2)],.25,accent)
+    _placed(b,q.finish(),(x,y,0),(0,0,angle))
+  elif k=='mahleb_kernel':
+   for x,y,s in [(-13,13,1),(12,-7,1.2),(-13,-18,.7)]:
+    b.ball((x-2*s,y,0),(5*s,8*s,4*s),a);b.ball((x+3*s,y,0),(5*s,8*s,4*s),a);b.tube([(x,y-6*s,4*s),(x+1,y,5*s),(x,y+6*s,4*s)],.3,accent)
+    b.ball((x,y+3*s,4.2*s),(1.5*s,2*s,.3),inside)
+  else:
+   n=7 if k=='cumin_seed' else 5 if k=='ajwain_seed' else 8
+   for j in range(n):
+    q=_Builder(a);rx,ry=(2,11) if k=='cumin_seed' else (3.7,6) if k=='ajwain_seed' else (2.7,7)
+    _seed(q,(0,0,0),rx,ry,a,5,accent);_placed(b,q.finish(),((j%3-1)*15,(j//3-1)*20,j%2),(0,0,(-.5+j*.31)))
+ elif k=='sumac_cluster':
+  b.tube([(0,-34,0),(0,26,0)],1,accent)
+  for j in range(130):
+   u=j/129;t=j*2.4;r=15*(1-u)**.65;b.ball((r*math.cos(t),-20+49*u,r*math.sin(t)),(2,2.3,1.7),a if j%6 else inside)
+ elif k=='annatto_pod':
+  for ss in (-1,1):
+   q=_Builder(a);q.ball((ss*11,0,0),(12,24,6),a);q.ball((ss*11,0,5),(9,20,1.2),inside)
+   for j in range(20):t=j*2.4;y=-21+j*2.1;q.tube([(ss*11+10*math.cos(t),y,5*math.sin(t)),(ss*11+14*math.cos(t),y+1,8*math.sin(t))],.35,a)
+   b.parts+=q.finish()
+  for j in range(17):t=j*2.4;r=8*math.sqrt(j/17);b.ball((r*math.cos(t),r*1.7*math.sin(t),8),(2,2,1.3),accent)
+ elif k in {'asafoetida_resin','mastic_resin','frankincense_resin','myrrh_resin'}:
+  if k=='mastic_resin':
+   for x,y,s in [(-15,14,1),(11,4,1.2),(-9,-18,.9),(15,-23,.6)]:
+    q=_Builder(a);q.profile([(0,-8),(4,-7),(5,-3),(4,1),(1,10),(0,11)],color=a,scale=(s,s,s));q.ball((-1,-4,4),(1.4,2,.6),inside);_placed(b,q.finish(),(x,y,0),(0,0,x*.02))
+  elif k=='frankincense_resin':
+   for j in range(6):
+    x=(j%3-1)*17;y=(j//3-.5)*26
+    for z in range(5):t=z*2.4;b.ball((x+4*math.cos(t),y+4*math.sin(t),z%2*2),(6+z%2,5+z%3,4),a if z else inside)
+  elif k=='asafoetida_resin':
+   for j,poly in enumerate([[(-18,-18),(12,-23),(23,-7),(8,7),(-20,5)],[(-15,-10),(16,-9),(22,8),(-12,14)],[(-10,-5),(12,-6),(10,8),(-8,12)]]):b.wedge(poly,5,a if j!=1 else inside,y=-6+j*5)
+   b.tube([(-18,-4,-14),(7,-4,-18),(18,-4,-7)],.6,accent)
+  else:
+   for j,poly in enumerate([[(-7,-9),(8,-5),(6,10),(-6,6)],[(-8,-6),(4,-9),(10,2),(-1,8)],[(-6,-5),(9,-2),(4,8)]]):
+    q=_Builder(a);q.wedge(poly,10,a);q.wedge([(x*.8,z*.8) for x,z in poly],.4,inside,y=5.2);_placed(b,q.finish(.5),((j-1)*18,(j%2-.5)*26,0),(0,0,j*.5))
+ elif k=='licorice_root':
+  for x,y,l in [(-17,-5,49),(0,4,57),(17,-8,39)]:
+   b.tube([(x,-l/2+y,0),(x+2,l/2+y,0)],3,a);b.ball((x+2,l/2+y,0),(3,.6,3),inside)
+   for ss in (-1,1):b.tube([(x+ss*1.5,-l/2+y,2.5),(x+2+ss*1.5,l/2+y,2.5)],.24,accent)
+ elif k=='galangal_rhizome':
+  for x,y,sz in [(-12,-15,1),(0,0,1.2),(13,14,.8)]:
+   b.ball((x,y,0),(10*sz,14*sz,8*sz),inside)
+   for q in range(4):b.ring((x,y-10*sz+q*6*sz,0),8*sz,.65,a)
+  b.ball((17,24,2),(7,2,6),inside);b.ring((17,24,2),6,.6,accent)
+ elif k=='lemongrass_stalk':
+  for j in range(3):
+   x=(j-1)*10;b.ball((x,-21,0),(4,11,3),inside);b.tube([(x,-25,0),(x+3,15,0),(x+(j-1)*7,35,0)],1.6,a)
+   b.tube([(x-1,-25,2),(x+2,15,1)],.25,accent)
+ elif k=='pandan_leaf':
+  _ribbon(b,[(-22+u*44,-24+5*math.sin(u*3),3) for u in np.linspace(0,1,35)],5,a,2)
+  _ribbon(b,[(6*math.sin(u*math.tau),-18+u*40,6*math.cos(u*math.tau)) for u in np.linspace(0,1,60)],4,a,1)
+  _ribbon(b,[(14-u*34,18+3*math.sin(u*5),0) for u in np.linspace(0,1,35)],4,inside,2)
+ elif k in {'curry_leaf_sprig','bay_laurel_leaf'}:
+  if k=='curry_leaf_sprig':
+   b.tube([(0,-32,0),(3,30,0)],.6,accent)
+   for j in range(7):
+    for ss in (-1,1):b.blade((j*.4,-23+j*7,0),ss*.95,3,12,a if j%2 else inside,1)
+  else:
+   b.blade((0,-30,0),-.1,12,58,a,2);b.tube([(0,-29,1),(2,25,3)],.5,accent)
+   for j in range(9):
+    y=-23+j*5
+    for ss in (-1,1):b.tube([(1,y,3),(ss*8,y+7,3)],.2,inside)
+ elif k=='grains_of_paradise':
+  b.ball((-10,0,-3),(16,26,11),a);b.ball((-8,0,6),(12,22,2),inside)
+  for j in range(42):t=j*2.4;r=math.sqrt(j/42);b.box((-8+9*r*math.cos(t),18*r*math.sin(t),8),(1.5,2,1.5),accent,angle=t)
+  b.tube([(-12,26,-2),(-10,35,0)],1.3,a)
+ elif k=='sichuan_pepper':
+  for x,y in [(-13,12),(12,-10),(-11,-20)]:
+   for j in range(3):
+    t=j*math.tau/3;b.ball((x+4*math.cos(t),y+4*math.sin(t),0),(4.3,4.3,2.5),a);b.ball((x+4*math.cos(t),y+4*math.sin(t),2),(3,3,.8),inside)
+   b.ball((x+6,y+8,5),(2.5,2.5,2.5),accent)
+ elif k=='caper_bud':
+  for x,y,sz in [(-12,13,1),(10,-8,1.3),(-13,-21,.65)]:
+   b.ball((x,y,0),(6*sz,10*sz,5*sz),a)
+   for j in range(4):t=j*math.tau/4;b.tube([(x,y-8*sz,0),(x+4*sz*math.cos(t),y,4*sz),(x,y+8*sz,0)],.3,inside)
+   b.tube([(x,y-8*sz,0),(x-2,y-17*sz,0)],.6,accent)
+ else:raise KeyError(k)
+
+def _alga(b,k,p):
+ a,inside,accent=p;np=b.np
+ def ribbon_path(x,y,ang,length,width,c,wave=2):
+  pts=[(x-u*length*math.sin(ang)+wave*math.sin(u*8),y+u*length*math.cos(ang),2*math.sin(u*5+ang)) for u in np.linspace(0,1,35)];_ribbon(b,pts,width,c,2)
+ def branch(x,y,ang,length,width,depth,c,flat=False):
+  xx=x-length*math.sin(ang);yy=y+length*math.cos(ang)
+  if flat:ribbon_path(x,y,ang,length,width,c,.6)
+  else:b.tube([(x,y,0),((x+xx)/2,(y+yy)/2,1),(xx,yy,0)],width,c)
+  if depth:
+   for ss in (-1,1):branch(xx,yy,ang+ss*(.35+depth*.05),length*.66,width*.75,depth-1,c,flat)
+ if k=='sugar_kelp':
+  pts=[(3*math.sin(u*5),-29+u*60,3*math.sin(u*12)) for u in np.linspace(0,1,60)];_ribbon(b,pts,11,a,3)
+  for ss in (-1,1):b.tube([(x+ss*(7+3*math.sin(j*.8)),y,z+1) for j,(x,y,z) in enumerate(pts)],.35,inside)
+ elif k=='oarweed':
+  b.tube([(0,-34,0),(0,-9,0)],1.1,accent)
+  for j in range(6):ribbon_path(0,-9,(j-2.5)*.22,43-abs(j-2.5)*3,3.2,a if j%2 else inside)
+ elif k=='giant_kelp':
+  b.tube([(-7,-32,0),(3,31,0)],.7,accent)
+  for j in range(7):
+   x=-6+j*1.4;y=-24+j*8;ss=(-1)**j;b.ball((x+ss*2,y+2,0),(2.5,3.5,2.3),inside);ribbon_path(x+ss*3,y+3,ss*.65,26,3.6,a)
+ elif k=='bull_kelp':
+  b.tube([(-16,-35,0),(-10,-8,0),(0,10,0)],1.2,accent);b.ball((0,10,0),(9,12,8),inside)
+  for j in range(9):ribbon_path((j-4)*1.4,17,(j-4)*.24,30+abs(j-4),1.8,a)
+ elif k=='winged_kelp':
+  ribbon_path(0,-27,-.1,61,10,a);b.tube([(0,-32,3),(5,33,3)],.75,inside)
+  for j in range(4):
+   for ss in (-1,1):b.blade((0,-26+j*4,2),ss*.9,2,9,accent,1)
+ elif k=='wakame_alga':
+  b.tube([(0,-30,0),(0,31,0)],.9,inside)
+  for j in range(7):
+   for ss in (-1,1):b.blade((0,-17+j*6,0),ss*.8,3+math.sin(j*.4),22-j,a,2)
+  for j in range(6):b.ring((0,-30+j*1.8,0),3+j*.5,.7,accent)
+ elif k=='ecklonia_cava':
+  b.tube([(0,-33,0),(0,-10,0)],1.5,accent)
+  for j in range(5):ribbon_path(0,-10,(j-2)*.35,40,5.3,a if j%2 else inside)
+ elif k=='southern_bull_kelp':
+  for j in range(4):
+   ss=(-1)**j;pts=[((j-1.5)*9+4*math.sin(u*5+j),-28+58*u,4*math.cos(u*6+j)) for u in np.linspace(0,1,60)];b.tube(pts,2.8,a if j%2 else inside)
+   b.tube([(pts[-1][0],pts[-1][1],pts[-1][2]),(pts[-1][0]+ss*5,38,0)],1.6,accent)
+ elif k=='lessonia_alga':
+  for ss in (-1,1):
+   b.tube([(0,-32,0),(ss*10,-9,0),(ss*19,10,0)],1.6,accent)
+   for j in range(3):ribbon_path(ss*10,-10+j*8,ss*(.15+j*.2),38-j*3,2.3,a)
+ elif k=='bladderwrack':
+  branch(0,-29,0,19,3,2,a,True)
+  for x,y in [(-7,-2),(7,-2),(-16,14),(16,14)]:
+   for ss in (-1,1):b.ball((x+ss*2.3,y,3),(2.4,3.5,2),inside)
+ elif k=='knotted_wrack':
+  for side in (-1,1):
+   pts=[(side*(8+4*math.sin(u*5)),-31+63*u,0) for u in np.linspace(0,1,40)];_ribbon(b,pts,1.8,a)
+   for j in range(3):b.ball((side*(8+4*math.sin((j/3)*5)),-21+j*20,1),(3.7,6,2.4),inside)
+ elif k=='sargassum_muticum':
+  b.tube([(0,-32,0),(2,33,0)],.5,accent)
+  for j in range(9):
+   ss=(-1)**j;y=-24+j*6;b.tube([(0,y,0),(ss*14,y+8,0)],.35,accent)
+   for q in range(3):x=ss*(4+q*4);b.blade((x,y+q*2,0),ss*.8,1.5,8,a,1);b.ball((x,y+q*2+5,1),(1.8,1.8,1.8),inside)
+ elif k=='sea_spaghetti':
+  b.profile([(0,-31),(6,-31),(5,-28),(0,-27)],color=inside)
+  for ss in (-1,1):branch(0,-28,ss*.12,26,.7,2,a)
+ elif k=='channel_wrack':
+  # Thick rolled-up ribbon margins form a physical longitudinal channel.
+  for ss in (-1,1):
+   pts=[(ss*(5+u*17),-28+55*u,2*math.sin(u*3)) for u in np.linspace(0,1,45)];_ribbon(b,pts,3,a,3.5)
+   for edge in (-1,1):b.tube([(x+edge*3,y,z+3) for x,y,z in pts],.35,inside)
+ elif k=='peacock_tail_alga':
+  for cx,cy,r in [(-11,-13,25),(12,0,22)]:
+   pts=[];ix=[]
+   for row in range(18):
+    rr=r*row/17
+    for j in range(33):t=-1.1+j/32*2.2;pts.append((cx+rr*math.sin(t),cy+rr*math.cos(t),2*math.sin(rr*.22)))
+   for row in range(17):
+    for j in range(32):o=row*33+j;n=o+33;ix.extend((o,n,o+1,o+1,n,n+1))
+   b.mesh(pts,ix,a)
+   for rr in (r*.4,r*.65,r*.9):b.tube([(cx+rr*math.sin(t),cy+rr*math.cos(t),2*math.sin(rr*.22)+.2) for t in np.linspace(-1.1,1.1,60)],.35,inside)
+ elif k in {'dictyota_alga','veined_ribbon_alga'}:
+  branch(0,-31,0,19,2.4,3,a,True)
+  if k=='veined_ribbon_alga':
+   for ss in (-1,1):b.tube([(0,-31,2),(0,-12,2),(ss*6,1,2),(ss*16,14,2)],.36,accent)
+  else:
+   for j in range(3):b.blade((-14+j*14,-22,0),(j-1)*.3,2,19,inside,1)
+ elif k=='sea_lettuce':
+  for j,(cx,cy,w,l,ang) in enumerate([(-10,-25,14,45,-.4),(8,-22,16,49,.4),(0,-18,11,43,0)]):
+   pts=[(cx+4*math.sin(u*8+j),cy+l*u,5*math.sin(u*12+j)) for u in np.linspace(0,1,45)];_ribbon(b,pts,w,a if j!=1 else inside,4)
+ elif k=='gutweed':
+  for j in range(8):
+   pts=[((j-3.5)*4+4*math.sin(u*9+j),-29+u*(45+j%3*7),4*math.sin(u*6+j)) for u in np.linspace(0,1,60)];b.tube(pts,1.6,a if j%3 else inside);b.ring(pts[-1],1.4,.35,accent,axis='z')
+ elif k=='codium_fragile':branch(0,-30,0,23,3,2,a);b.tube([(0,-30,2),(0,-9,3)],.5,inside)
+ elif k=='sea_grapes_alga':
+  b.tube([(-23,-25,0),(23,-25,0)],.8,accent)
+  for j in range(4):
+   x=-18+j*12;b.tube([(x,-25,0),(x,22-j%2*8,0)],.6,a)
+   for q in range(20-j*2):t=q*2.4;y=-20+q*2.2;b.ball((x+3*math.cos(t),y,3*math.sin(t)),(1.8,1.8,1.8),a if q%4 else inside)
+ elif k=='feather_caulerpa':
+  for z,x,ang in [(0,-12,-.2),(-3,10,.3)]:
+   b.tube([(x,-30,z),(x+4,30,z)],.65,accent)
+   for j in range(18):
+    y=-24+j*3
+    for ss in (-1,1):b.tube([(x+j*.2,y,z),(x+j*.2+ss*(8-abs(j-9)*.4),y+4,z)],.65,a if j%5 else inside)
+ elif k=='halimeda_alga':
+  for ss in (-1,1):
+   for j in range(5):
+    x=ss*(5+j*4);y=-26+j*10;b.ball((x,y,0),(7,6,1.2),a if j%2 else inside);b.tube([(x,y-5,0),(x-ss*3,y-9,0)],.5,accent)
+  b.ball((0,-29,0),(5,4,2),inside)
+ elif k=='mermaids_wineglass':
+  for x,y,r in [(-12,-27,11),(12,-24,15),(0,-31,8)]:
+   b.tube([(x,y,0),(x,y+38,0)],.45,accent)
+   b.profile([(0,0),(r,2),(r,3),(0,1)],(x,y+38,0),a)
+   for j in range(24):t=j*math.tau/24;b.tube([(x,y+39,0),(x+r*math.cos(t),y+41,r*math.sin(t))],.14,inside)
+ elif k=='sailors_eyeball':
+  b.ball((0,2,0),(24,26,22),a);b.ball((-9,14,17),(6,9,2),inside)
+  for j in range(6):t=j*math.tau/6;b.tube([(0,-21,0),(7*math.cos(t),-31,7*math.sin(t))],.45,accent)
+ elif k=='nori_alga':
+  pts=[];ix=[]
+  for row in range(33):
+   u=row/32
+   for j in range(25):v=(j/24-.5)*2;w=18*math.sin(math.pi*u)**.5;pts.append((v*w,-30+60*u,3*math.sin(u*16+v*4)+v*v*3))
+  for row in range(32):
+   for j in range(24):o=row*25+j;n=o+25;ix.extend((o,n,o+1,o+1,n,n+1))
+  b.mesh(pts,ix,a);b.tube([(0,-30,0),(0,-23,1)],1,accent)
+ elif k=='dulse_alga':
+  for j in range(5):b.blade((0,-21,0),(j-2)*.38,5,47-abs(j-2)*5,a if j%2 else inside,4,notches=1)
+ elif k=='irish_moss_alga':branch(0,-28,0,14,3,3,a,True);b.tube([(0,-28,1),(0,-13,2)],.4,inside)
+ elif k=='false_irish_moss':
+  branch(0,-28,0,17,2,2,a,True)
+  for j in range(30):t=j*2.4;u=j/29;x=18*math.sin(t)*u;y=-15+43*u;b.ball((x,y,3),(1.1,1.2,.8),inside)
+ elif k=='coralweed_alga':
+  b.tube([(0,-31,0),(0,31,0)],.6,inside)
+  for j in range(12):
+   y=-25+j*4.6
+   for ss in (-1,1):
+    for q in range(5):
+     x=ss*(q+1)*2.3;yy=y+q*1.8;b.tube([(x,yy,0),(x+ss*1.6,yy+1.1,0)],.7,a)
+     b.ball((x,yy,0),(.7,.5,.6),inside)
+ elif k=='gracilaria_alga':
+  for j in range(3):branch((j-1)*7,-29,(j-1)*.3,24,.75,2,a if j!=1 else inside)
+ elif k=='gelidium_alga':
+  for stem in (-1,1):
+   x=stem*8;b.tube([(x,-30,0),(x+stem*7,31,0)],.65,accent)
+   for j in range(20):
+    y=-24+j*2.7
+    for ss in (-1,1):b.tube([(x+stem*j*.3,y,0),(x+stem*j*.3+ss*(5+3*math.sin(j*.16)),y+2,0)],.45,a if j%4 else inside)
+ else:raise KeyError(k)
+ # The attachment holdfast is part of the organism, never a scenery pedestal.
+ if k not in {'sailors_eyeball','sea_lettuce','nori_alga','peacock_tail_alga','mermaids_wineglass','gutweed','sea_grapes_alga'}:
+  for j in range(5):t=j*math.tau/5;b.tube([(0,-29,-2),(5*math.cos(t),-33,4*math.sin(t)),(9*math.cos(t),-35,7*math.sin(t))],.4,accent)
+
+def _sector(b,r,h,start,end,c,center=(0,0,0),steps=50):
+ # A closed partial cheese wheel, including real radial cut walls.
+ pts=[];ix=[];cx,cy,cz=center
+ for yy in (cy-h/2,cy+h/2):
+  pts.append((cx,yy,cz))
+  pts.extend((cx+r*math.cos(t),yy,cz+r*math.sin(t)) for t in b.np.linspace(start,end,steps+1))
+ stride=steps+2
+ for j in range(steps):
+  ix.extend((0,j+2,j+1,stride,stride+j+1,stride+j+2))
+  x=j+1;y=j+2;ix.extend((x,y,stride+x,y,stride+y,stride+x))
+ ix.extend((0,1,stride,1,stride+1,stride,0,stride-1,stride,stride-1,stride*2-1,stride))
+ b.mesh(pts,ix,c)
+def _cheese(b,k,p):
+ a,inside,accent=p;np=b.np
+ if k=='emmental_cheese':
+  # Top and back faces are actually pierced; dark cavity walls have depth.
+  holes=[(-9,-7,4.6),(10,-12,5.2),(0,10,4),(-6,-23,2.1)]
+  pts=[];ix=[];step=1.5
+  for z in (-5,5):
+   for yy in np.arange(-27,26,step):
+    for xx in np.arange(-24,24,step):
+     if abs(xx)>24*(26-yy)/53:continue
+     if any((xx-hx)**2+(yy-hy)**2<(rr+.5)**2 for hx,hy,rr in holes):continue
+     n=len(pts);pts.extend([(xx,yy,z),(xx+step,yy,z),(xx+step,yy+step,z),(xx,yy+step,z)]);ix.extend((n,n+1,n+2,n,n+2,n+3))
+  b.mesh(pts,ix,a)
+  for x,y,r in holes:
+   q=[];ii=[]
+   for zz in (-5,5):q.extend((x+r*math.cos(t),y+r*math.sin(t),zz) for t in np.linspace(0,math.tau,41))
+   for j in range(40):ii.extend((j,j+1,j+41,j+1,j+42,j+41))
+   b.mesh(q,ii,accent)
+  for p1,p2 in [((-24,-27),(24,-27)),((24,-27),(0,26)),((0,26),(-24,-27))]:b.mesh([(p1[0],p1[1],-5),(p2[0],p2[1],-5),(p2[0],p2[1],5),(p1[0],p1[1],5)],[0,1,2,0,2,3],inside)
+  return
+ elif k=='cheddar_cheese':
+  _sector(b,21,28,0,math.pi*1.55,a,(-7,0,0));b.box((16,-3,10),(13,18,12),inside,angle=.25)
+  for j in range(8):b.box((12+j%3*5,-16+j//3*6,18),(3,4,3),a,angle=j*.3)
+  for y in range(-12,14,4):b.ring((-7,y,0),21,.25,accent)
+ elif k=='gouda_cheese':
+  _sector(b,25,10,.2,math.pi*1.7,accent,(-5,0,0));_sector(b,23,10.5,.2,math.pi*1.7,a,(-5,0,0));_sector(b,22,9,-.5,.2,inside,(17,0,8),15)
+ elif k=='brie_cheese':
+  _sector(b,25,8,.2,math.pi*1.8,a);_sector(b,23.5,7.3,.2,math.pi*1.8,inside)
+  for angle in (.2,math.pi*1.8):
+   dx=.05*math.sin(angle);dz=-.05*math.cos(angle);b.mesh([(dx,-3,dz),(23*math.cos(angle)+dx,-3,23*math.sin(angle)+dz),(23*math.cos(angle)+dx,3,23*math.sin(angle)+dz),(dx,3,dz)],[0,1,2,0,2,3],inside)
+  b.ball((15,1,14),(9,3,6),inside);b.tube([(18,3,8),(23,1,15),(27,-1,19)],1.2,inside)
+ elif k=='roquefort_cheese':
+  b.wedge([(-24,-20),(21,-17),(7,25),(-14,18)],20,inside)
+  for j in range(14):
+   x=-17+j*2.6;z=-13+math.sin(j*1.7)*8;b.tube([(x,10.3,z),(x+3,10.5,z+5),(x-1,10.2,z+12)],.45,accent)
+   for ss in (-1,1):b.tube([(x+2,10.4,z+4),(x+ss*4,10.4,z+7)],.25,accent)
+  for j in range(6):b.box((-20+j*7,-8,17-j%2*4),(3,4,3),a,angle=j*.3)
+ elif k=='taleggio_cheese':
+  b.box((0,0,0),(47,14,44),a);b.box((0,7.3,0),(43,1,40),inside)
+  for j in range(8):b.tube([(-22,-6+j*1.5,22),(0,-7+j*1.5,23),(22,-6+j*1.5,22)],.24,accent)
+  b.box((14,1,21),(8,8,7),inside)
+ elif k=='epoisses_cheese':
+  b.profile([(0,-6),(22,-6),(24,0),(22,7),(0,7)],color=a)
+  for j in range(18):t=j*math.tau/18;b.tube([(3*math.cos(t),7,3*math.sin(t)),(20*math.cos(t+.1),7.3,20*math.sin(t+.1))],.3,inside)
+  b.ball((0,7.5,0),(12,.7,12),inside)
+ elif k=='mimolette_cheese':
+  pts=[];ix=[]
+  for row in range(22):
+   ph=row/21*math.pi
+   for j in range(33):t=j/32*math.pi;pts.append((26*math.sin(ph)*math.cos(t),23*math.cos(ph),-24*math.sin(ph)*math.sin(t)))
+  for row in range(21):
+   for j in range(32):o=row*33+j;n=o+33;ix.extend((o,n,o+1,o+1,n,n+1))
+  b.mesh(pts,ix,accent);b.ball((0,0,.5),(25,22,.7),a)
+  for j in range(80):t=j*2.4;u=j/80;z=-24*u;r=24*math.sqrt(max(0,1-u*u));b.ball((r*math.cos(t),r*math.sin(t),z),(.55,.7,.4),inside)
+ elif k=='manchego_cheese':
+  b.profile([(0,-13),(23,-13),(23,13),(0,13)],color=a)
+  for j in range(32):
+   t=j*math.tau/32
+   for yy in (-8,0,8):b.tube([(23*math.cos(t-.05),yy-2,23*math.sin(t-.05)),(23.3*math.cos(t),yy,23.3*math.sin(t)),(23*math.cos(t-.05),yy+2,23*math.sin(t-.05))],.32,accent)
+  _sector(b,19,2,.1,1.1,inside,(0,14,0),20)
+ elif k=='valencay_cheese':
+  pts=[(-20,-20,-20),(20,-20,-20),(20,-20,20),(-20,-20,20),(-10,17,-10),(10,17,-10),(10,17,10),(-10,17,10)];ix=[0,1,4,1,5,4,1,2,5,2,6,5,2,3,6,3,7,6,3,0,7,0,4,7,4,5,6,4,6,7,0,3,2,0,2,1];b.mesh(pts,ix,a)
+  b.wedge([(-18,-17),(18,-17),(14,13),(-14,13)],1,inside,y=-12)
+ elif k=='saint_maure_cheese':
+  q=_Builder(a);q.profile([(0,-29),(8,-29),(9,29),(0,29)],color=a)
+  for j in range(16):t=j*math.tau/16;q.tube([(8.8*math.cos(t),-26,8.8*math.sin(t)),(8.9*math.cos(t+.04),26,8.9*math.sin(t+.04))],.18,inside)
+  q.ball((0,29,0),(8,.5,8),inside);q.tube([(0,-36,0),(0,37,0)],.5,accent);b.parts+=q.finish(.34)
+ elif k=='chabichou_cheese':
+  b.profile([(0,-22),(18,-22),(12,23),(0,23)],color=a)
+  for j in range(15):t=j*math.tau/15;b.tube([((17-5*u)*math.cos(t+.06*math.sin(u*17)),-20+42*u,(17-5*u)*math.sin(t+.06*math.sin(u*17))) for u in np.linspace(0,1,55)],.25,accent)
+  b.ball((0,23.3,0),(11,.6,11),inside)
+ elif k=='neufchatel_cheese':
+  pts=[]
+  for t in np.linspace(0,math.tau,61)[:-1]:pts.append((1.4*(16*math.sin(t)**3),1.4*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))))
+  b.wedge(pts,12,a);b.wedge([(x*.93,z*.93) for x,z in pts],.5,inside,y=6.5)
+ elif k=='langres_cheese':
+  b.profile([(0,-18),(16,-18),(18,4),(16,17),(9,15),(4,8),(0,8)],color=a)
+  b.ball((0,8.4,0),(8,.5,8),inside)
+  for j in range(12):t=j*math.tau/12;b.tube([(17*math.cos(t),-13,17*math.sin(t)),(18*math.cos(t+.04),3,18*math.sin(t+.04)),(14*math.cos(t),14,14*math.sin(t))],.35,accent)
+ elif k=='tete_de_moine':
+  for layer in range(4):
+   pts=[];ix=[]
+   for j in range(101):
+    t=j*math.tau/100;r=10+layer*4+2.5*math.sin(t*11)
+    for edge in (0,1):pts.append((r*math.cos(t),layer*2+edge*(8+4*math.sin(t*11)),r*math.sin(t)))
+   for j in range(100):o=j*2;ix.extend((o,o+1,o+2,o+1,o+3,o+2))
+   b.mesh(pts,ix,a if layer%2 else inside)
+ elif k=='scamorza_cheese':
+  b.profile([(0,-27),(11,-24),(16,-12),(14,1),(6,14),(7,21),(3,29),(0,30)],color=a)
+  b.ring((0,15,0),5.7,.5,accent);b.tube([(-5,15,0),(-2,33,0),(3,35,0),(6,16,0)],.45,inside)
+ elif k=='oscypek_cheese':
+  b.profile([(0,-33),(4,-29),(11,-17),(14,0),(11,17),(4,29),(0,33)],color=a)
+  for yy in range(-18,20,4):
+   rr=14-abs(yy)*.16
+   for j in range(16):t=j*math.tau/16;b.tube([(rr*math.cos(t-.1),yy-2,rr*math.sin(t-.1)),((rr+.3)*math.cos(t),yy,(rr+.3)*math.sin(t)),(rr*math.cos(t-.1),yy+2,rr*math.sin(t-.1))],.25,accent)
+ elif k=='oaxaca_cheese':
+  for j in range(8):
+   ang=j*.4;pts=[((20*math.cos(t))*math.cos(ang),20*math.sin(t),20*math.cos(t)*math.sin(ang)) for t in np.linspace(0,math.tau,90)];b.tube(pts,2.4,a if j%2 else inside)
+  b.tube([(0,-21,0),(10,-28,1),(23,-30,2)],2,accent)
+ elif k=='mozzarella_cheese':
+  for j in range(3):b.tube([(5*math.sin(u*math.pi*4+j*math.tau/3),-29+58*u,4*math.cos(u*math.pi*4+j*math.tau/3)) for u in np.linspace(0,1,150)],4.5,a if j!=1 else inside)
+  for y in (-29,29):b.ball((0,y,0),(5,3,5),accent)
+ elif k=='burrata_cheese':
+  b.profile([(0,-25),(13,-23),(21,-10),(20,4),(9,19),(4,22),(0,24)],color=a)
+  b.ball((0,-4,22),(13,13,1.5),inside)
+  for j in range(15):x=(j-7)*1.3;b.tube([(x,-2,18),(x+math.sin(j),-16,20),(x+4*math.sin(j),-26,23)],.45,inside)
+  for j in range(5):t=j*math.tau/5;b.blade((0,20,0),t,2,9,a,2)
+ elif k=='halloumi_cheese':
+  b.box((0,0,0),(42,12,28),a);b.box((0,3,9),(42,9,9),inside)
+  for x in range(-17,20,6):b.tube([(x,6.5,-12),(x+4,6.6,12)],.7,accent)
+ elif k=='feta_cheese':
+  b.box((-6,0,0),(31,22,28),a)
+  for j in range(9):b.box((14+j%3*5,-8+j//3*5,13+j%2*3),(4+j%2,4,4),inside,angle=j*.7)
+  for j in range(18):t=j*2.4;b.ball((-6+12*math.cos(t),11.4,11*math.sin(t)),(.35,.2,.4),accent)
+ elif k=='paneer_cheese':
+  b.box((-6,0,0),(35,25,27),a);b.box((20,-6,0),(4,25,27),inside,angle=-.13)
+  for j in range(65):t=j*2.4;r=math.sqrt(j/65);b.ball((-6+15*r*math.cos(t),12.6,11*r*math.sin(t)),(.25,.13,.3),accent)
+ elif k=='ricotta_cheese':
+  b.profile([(0,-19),(22,-19),(15,16),(0,17)],color=a)
+  for j in range(25):t=j*math.tau/25;b.tube([((21-6*u)*math.cos(t),-17+33*u,(21-6*u)*math.sin(t)) for u in np.linspace(0,1,25)],.32,accent)
+  for j in range(40):t=j*2.4;r=13*math.sqrt(j/40);b.ball((r*math.cos(t),17,r*math.sin(t)),(.9,.5,.8),inside)
+ elif k=='cottage_cheese':
+  for j in range(90):t=j*2.4;r=23*math.sqrt(j/90);b.ball((r*math.cos(t),-8+9*(1-r/24)+j%3,r*math.sin(t)),(1.8+j%3*.5,1.7,1.8),a if j%4 else inside)
+  b.ball((0,-10,0),(25,.8,24),accent)
+ elif k=='mascarpone_cheese':
+  b.ball((0,-4,0),(27,7,22),a)
+  for j in range(8):b.tube([(-22+44*u,2+2*math.sin(u*3),-14+j*4+2*math.sin(u*5)) for u in np.linspace(0,1,55)],.5,inside if j%2 else accent)
+ elif k=='brunost_cheese':
+  b.box((-9,0,0),(31,32,30),a)
+  for j in range(3):
+   pts=[(13+u*13, -12+22*u,6*j+4*math.sin(u*5)) for u in np.linspace(0,1,50)];_ribbon(b,pts,2.5,inside,2)
+ elif k=='leipajuusto_cheese':
+  b.profile([(0,-3),(27,-3),(27,3),(0,3)],color=a)
+  for j in range(37):t=j*2.4;r=24*math.sqrt(j/37);b.ball((r*math.cos(t),3.2,r*math.sin(t)),(1.5+j%3,.15,1+j%2),accent)
+  _sector(b,23,2,0,.4,inside,(0,4,0),10)
+ elif k=='gamalost_cheese':
+  b.box((0,0,0),(35,32,35),a)
+  for j in range(150):t=j*2.4;u=j/149;face=j%3;x=(u-.5)*32;y=14*math.sin(t)
+  # Connected open grooves show the dry porous matrix rather than pepper dots.
+  for j in range(25):x=-14+j%5*7;z=-14+j//5*7;b.ring((x,16.2,z),1.8,.5,accent)
+  for j in range(9):b.box((-15+j%3*14,17,-13+j//3*13),(3,2,3),inside)
+ elif k=='vacherin_cheese':
+  b.profile([(0,-9),(25,-9),(25,6),(0,6)],color=accent);b.profile([(0,-7),(23,-7),(23,7),(0,7)],color=a)
+  for j in range(7):b.tube([(x,7.3,-18+j*6+1.3*math.sin(x*.28+j)) for x in np.linspace(-20,20,60)],.4,inside)
+  for y in (-5,1,5):b.ring((0,y,0),25.3,.2,inside)
+ elif k=='chhurpi_cheese':
+  b.tube([(-24,15,0),(-9,-10,0),(12,-18,0),(27,8,0)],.35,accent)
+  for j,(x,y) in enumerate([(-21,10),(-13,-5),(0,-15),(15,-10),(24,4)]):b.box((x,y,0),(9,12,9),a,angle=(j-2)*.35);b.box((x,y,4.8),(6,9,.3),inside,angle=(j-2)*.35)
+ elif k=='rushan_cheese':
+  for j in range(3):
+   pts=[(-22+44*u,-11+j*9,10*math.cos((u-.5)*2.6)) for u in np.linspace(0,1,60)];_ribbon(b,pts,7,a if j%2 else inside,5)
+   b.tube([(x,y+6,z+1) for x,y,z in pts],.25,accent)
+ else:raise KeyError(k)
+
+# Each serving shape is authored; similar liquids do not share a recolored cup.
+_VESSELS={
+ 'matcha_drink':[(0,-18),(12,-18),(25,-2),(27,10)],
+ 'mate_drink':[(0,-26),(8,-25),(17,-15),(18,1),(12,15)],
+ 'rooibos_drink':[(0,-17),(17,-17),(20,0),(20,13)],
+ 'hibiscus_infusion':[(0,-25),(10,-25),(15,23)],
+ 'horchata_drink':[(0,-29),(15,-29),(19,28)],
+ 'boza_drink':[(0,-19),(21,-19),(26,14)],
+ 'kvass_drink':[(0,-28),(18,-28),(18,24)],
+ 'salep_drink':[(0,-22),(7,-22),(6,-17),(13,-12),(17,19)],
+ 'sikhye_drink':[(0,-15),(13,-15),(27,7)],
+ 'sujeonggwa_drink':[(0,-11),(18,-11),(30,6)],
+ 'cendol_drink':[(0,-31),(11,-31),(16,-15),(14,-3),(20,27)],
+ 'falooda_drink':[(0,-33),(8,-33),(5,-28),(9,-24),(18,28)],
+ 'bubble_tea_drink':[(0,-30),(15,-30),(20,29)],
+ 'lassi_drink':[(0,-28),(10,-28),(12,-12),(19,28)],
+ 'airag_drink':[(0,-17),(15,-17),(25,10)],
+ 'amazake_drink':[(0,-26),(13,-26),(14,24)],
+ 'makgeolli_drink':[(0,-11),(15,-11),(29,7)],
+ 'jaljeera_drink':[(0,-24),(15,-24),(17,25)],
+ 'aam_panna_drink':[(0,-23),(17,-23),(20,20)],
+ 'atole_drink':[(0,-24),(13,-24),(17,-4),(17,22)],
+ 'tejuino_drink':[(0,-17),(20,-17),(23,17)],
+ 'pulque_drink':[(0,-29),(9,-29),(7,-23),(14,-15),(18,24)],
+ 'tej_drink':[(0,-31),(11,-30),(21,-15),(21,0),(11,15),(5,20),(5,32)],
+ 'kombucha_drink':[(0,-30),(20,-30),(20,18),(17,23),(17,28)],
+ 'switchel_drink':[(0,-27),(18,-27),(20,12),(16,23)],
+ 'eggnog_drink':[(0,-26),(10,-26),(7,-21),(16,-10),(21,18)],
+ 'chicha_morada_drink':[(0,-29),(11,-29),(17,28)],
+ 'palm_toddy_drink':[(0,-16),(15,-15),(24,8)],
+ 'sugarcane_juice_drink':[(0,-33),(9,-33),(11,32)],
+ 'lemonade_drink':[(0,-28),(18,-28),(22,19),(19,25)],
+ 'sattu_drink':[(0,-23),(12,-23),(21,-6),(17,17)],
+ 'kanji_drink':[(0,-27),(16,-27),(18,16),(15,22),(15,27)],
+}
+def _drink(b,k,p):
+ a,inside,accent=p;np=b.np;profile=_VESSELS[k];r,top=profile[-1];bottom=profile[0][1]
+ # Body is the actual liquid silhouette. Mouth/rim and narrow structural sides
+ # describe the vessel without an opaque wall hiding the entire beverage.
+ b.profile(profile+[(0,top)],color=a)
+ b.ring((0,top+.4,0),r,.55,accent)
+ for ss in (-1,1):b.tube([(ss*rr,yy,0) for rr,yy in profile[1:]],.35,inside)
+ def disk(y,radius,c):b.ball((0,y,0),(radius,.65,radius),c)
+ def foam(y,radius,count,c,coarse=False):
+  for j in range(count):t=j*2.4;rr=radius*math.sqrt(j/count);s=(.55+j%3*.15)*(1.9 if coarse else 1);b.ball((rr*math.cos(t),y+(j%2)*.2,rr*math.sin(t)),(s,.3 if not coarse else .6,s),c)
+ def ice(y,rad,n):
+  for j in range(n):t=j*2.4;rr=rad*(.2+.6*(j+1)/n);b.box((rr*math.cos(t),y,rr*math.sin(t)),(5+j%2,2.8,4+j%3),inside,angle=t)
+ def handle(side=1):b.tube([(side*r,top-5,0),(side*(r+10),top-8,0),(side*(r+11),bottom+12,0),(side*(r-1),bottom+8,0)],1.1,accent)
+ if k=='matcha_drink':
+  disk(top+.1,r-1,a);foam(top+1,r-2,190,inside)
+  # Whisked foam has a fine spiral pool rather than large beer bubbles.
+  b.tube([(u*16*math.cos(u*math.pi*5),top+1.1,u*16*math.sin(u*math.pi*5)) for u in np.linspace(0,1,120)],.25,a)
+ elif k=='mate_drink':
+  disk(top+.4,r-1,inside)
+  for j in range(55):t=j*2.4;rr=10*math.sqrt(j/55);b.box((rr*math.cos(t),top+.9,rr*math.sin(t)),(.9,.2,2.5),a,angle=t)
+  b.tube([(-7,3,0),(-5,20,0),(0,34,0),(7,39,0)],.65,accent);b.ball((-7,2,0),(2.7,4,1.3),accent)
+ elif k=='rooibos_drink':
+  handle();disk(top+.1,r-1,a)
+  for j in range(10):t=j*2.4;rr=12*math.sqrt(j/10);b.tube([(rr*math.cos(t),top+.8,rr*math.sin(t)),(rr*math.cos(t)+2,top+.8,rr*math.sin(t)+1)],.15,inside)
+ elif k=='hibiscus_infusion':
+  # Actual faceted tumbler sides, not a second circular tea mug.
+  for j in range(6):t=j*math.tau/6;b.tube([(10*math.cos(t),bottom,10*math.sin(t)),(r*math.cos(t),top,r*math.sin(t))],.4,inside)
+  disk(top+.2,r-1,a);foam(top+.6,r-2,8,inside)
+ elif k=='horchata_drink':
+  disk(top+.1,r-1,inside)
+  for j in range(40):t=j*2.4;rr=14*math.sqrt(j/40);b.ball((rr*math.cos(t),top+.8,rr*math.sin(t)),(.2,.12,.3),accent)
+  for j in range(12):t=j*math.tau/12;b.tube([(15*math.cos(t),bottom,15*math.sin(t)),(19*math.cos(t),top,19*math.sin(t))],.2,inside)
+ elif k=='boza_drink':
+  disk(top+.3,r-1,a);foam(top+1,r-2,48,inside,True)
+  b.tube([(-12,top+1,0),(0,top+1.2,3),(14,top+1,0)],.45,accent)
+ elif k=='kvass_drink':
+  handle(-1);disk(top+.1,r-1,a);b.ring((0,top+.8,0),r-2,1.3,inside);foam(top+.8,r-2,25,inside,True)
+ elif k=='salep_drink':
+  handle();disk(top+.3,r-1,inside)
+  for j in range(70):t=j*2.4;rr=10*math.sqrt(j/70);b.ball((rr*math.cos(t),top+.95,rr*math.sin(t)),(.3,.12,.3),accent)
+ elif k=='sikhye_drink':
+  for j in range(30):t=j*2.4;rr=22*math.sqrt(j/30);b.ball((rr*math.cos(t),top+.7,rr*math.sin(t)),(.65,.25,1.7),inside)
+ elif k=='sujeonggwa_drink':
+  b.ball((0,top+1,0),(11,1.1,10),accent);b.ring((0,top+2,0),8,.5,inside)
+  for j in range(5):t=j*2.4;b.ball((16*math.cos(t),top+.8,16*math.sin(t)),(.7,.3,2.2),inside)
+ elif k in {'cendol_drink','falooda_drink','bubble_tea_drink'}:
+  if k=='cendol_drink':
+   disk(-17,15,accent);disk(5,16,inside);disk(top+.2,r-1,inside)
+   for j in range(40):t=j*2.4;rr=15*math.sqrt(j/40);x=rr*math.cos(t);z=rr*math.sin(t);b.tube([(x-1,top+1,z-2),(x,top+1.3,z),(x+1,top+1,z+3)],.7,a)
+   for j in range(11):t=j*math.tau/11;b.tube([(17*math.cos(t),3,17*math.sin(t)),(19*math.cos(t+.1),22,19*math.sin(t+.1))],.65,a)
+  elif k=='falooda_drink':
+   disk(-12,12,accent);disk(8,15,a);disk(top+.2,r-1,inside)
+   for j in range(18):z=-12+j*1.4;b.tube([(x,top+.8,z+math.sin(x*.3+j)) for x in np.linspace(-10,10,30)],.22,a)
+   for j in range(25):t=j*2.4;rr=15*math.sqrt(j/25);b.ball((rr*math.cos(t),top+1.1,rr*math.sin(t)),(.3,.2,.3),accent)
+   b.ball((0,top+5,0),(9,5,9),a)
+  else:
+   for j in range(23):t=j*2.4;rr=12*math.sqrt(j/23);b.ball((rr*math.cos(t),bottom+5+j%3,rr*math.sin(t)+6),(2.3,2.3,2.3),accent)
+   for j in range(5):b.ball((-12+j*6,-17,14),(2.2,2.2,2.2),accent)
+   disk(top+.3,r-1,inside);b.tube([(6,top-7,0),(9,top+19,0)],1.65,accent)
+ elif k=='lassi_drink':
+  disk(top+.2,r-1,inside);foam(top+1,r-3,100,inside)
+  for j in range(9):t=j*math.tau/9;b.tube([(11*math.cos(t),bottom+2,11*math.sin(t)),(r*math.cos(t),top,r*math.sin(t))],.3,accent)
+ elif k=='airag_drink':
+  disk(top+.2,r-1,inside);foam(top+.7,r-2,40,a)
+  for j in range(3):b.ring((0,bottom+3+j*7,0),16+j*3,.35,accent)
+ elif k=='amazake_drink':
+  disk(top+.3,r-1,a)
+  for j in range(38):t=j*2.4;rr=11*math.sqrt(j/38);b.ball((rr*math.cos(t),top+.8,rr*math.sin(t)),(.9,.4,1.2),inside)
+  b.ring((0,bottom+1,0),12,.6,accent)
+ elif k=='makgeolli_drink':
+  disk(top+.3,r-1,inside);foam(top+.7,r-2,45,a);b.ring((0,top+.5,0),r,.5,accent)
+  for ss in (-1,1):b.tube([(ss*27,top,0),(ss*34,top+1,0),(ss*34,top+3,0),(ss*27,top+2,0)],.6,accent)
+ elif k=='jaljeera_drink':
+  disk(top+.2,r-1,a);foam(top+.8,r-2,55,inside,True)
+  for j in range(25):t=j*2.4;rr=12*math.sqrt(j/25);b.ball((rr*math.cos(t),top+1,rr*math.sin(t)),(.25,.2,.6),accent)
+ elif k=='aam_panna_drink':disk(top+.1,r-1,a);ice(top+1,r-2,7);foam(top+.7,r-2,12,inside)
+ elif k=='atole_drink':
+  handle(-1);disk(top+.2,r-1,inside);b.tube([(-11,top+.9,-3),(0,top+1,0),(12,top+.9,3)],.3,a)
+ elif k=='tejuino_drink':
+  disk(top+.2,r-1,a)
+  for j in range(24):t=j*2.4;rr=18*math.sqrt(j/24);b.box((rr*math.cos(t),top+1+j%3,rr*math.sin(t)),(2,1.5,2.5),inside,angle=t)
+  foam(top+.9,r-1,30,inside,True)
+ elif k=='pulque_drink':disk(top+.2,r-1,inside);foam(top+1,r-2,65,inside,True);b.ring((0,top+1,0),r-2,.65,accent)
+ elif k=='tej_drink':
+  b.ring((0,top,0),5,.4,inside);b.tube([(-10,-25,17),(-14,-10,17),(-10,3,15)],.5,inside)
+  for yy in (21,26,30):b.ring((0,yy,0),5,.2,accent)
+ elif k=='kombucha_drink':
+  disk(top-.6,r-1,inside)
+  for j in range(3):b.ring((0,24+j*1.6,0),17,.3,accent)
+  b.tube([(x,top+.3,3*math.sin(x*.18)) for x in np.linspace(-14,14,50)],.3,a);b.ball((-3,top+1,5),(5,.4,4),accent)
+ elif k=='switchel_drink':handle();disk(top+.2,r-1,a);foam(top+.6,r-2,25,inside);ice(top+.8,r-2,3)
+ elif k=='eggnog_drink':
+  handle();disk(top+.2,r-1,inside);foam(top+1,r-2,130,inside)
+  for j in range(25):t=j*2.4;rr=10*math.sqrt(j/25);b.ball((rr*math.cos(t),top+1.4,rr*math.sin(t)),(.2,.1,.2),accent)
+ elif k=='chicha_morada_drink':
+  disk(top+.2,r-1,a);ice(top+1,r-1,6)
+  for j in range(7):t=j*math.tau/7;b.tube([(11*math.cos(t),bottom,11*math.sin(t)),(r*math.cos(t),top,r*math.sin(t))],.4,inside)
+ elif k=='palm_toddy_drink':
+  disk(top+.2,r-1,inside);foam(top+1,r-2,30,a)
+  for j in range(20):t=j*math.tau/20;b.tube([(3*math.cos(t),bottom,3*math.sin(t)),(r*math.cos(t),top,r*math.sin(t))],.25,accent)
+ elif k=='sugarcane_juice_drink':
+  disk(top+.2,r-1,a);foam(top+.8,r-1,40,inside)
+  for j in range(3):b.tube([(j*4-4,-25,9),(j*4-4,12,10)],.3,inside)
+ elif k=='lemonade_drink':
+  handle();disk(top+.2,r-1,a);ice(top+1,r-2,8)
+  b.ring((-9,top+3,3),7,.9,inside);b.ring((-9,top+3,3),5.3,.3,a)
+  for j in range(8):t=j*math.tau/8;b.tube([(-9,top+3,3),(-9+5*math.cos(t),top+3,3+5*math.sin(t))],.2,inside)
+  b.tube([(-r,top,0),(-r-6,top+2,0),(-r-3,top+5,0)],.6,accent)
+ elif k=='sattu_drink':disk(top+.2,r-1,a);foam(top+.7,r-2,24,inside);b.tube([(-10,top+.9,0),(0,top+1,2),(10,top+.9,0)],.3,accent)
+ elif k=='kanji_drink':
+  disk(top+.2,r-1,a)
+  for j in range(7):b.box(((j-3)*3,top+.8,(-1)**j*3),(1.8,.8,16-j),inside,angle=j*.3)
+  for j in range(25):t=j*2.4;rr=11*math.sqrt(j/25);b.ball((rr*math.cos(t),top+1.3,rr*math.sin(t)),(.35,.2,.35),accent)
+  for yy in (22,25,28):b.ring((0,yy,0),15,.3,inside)
+ else:raise KeyError(k)
+
+
+def geometry(spec,color,base_parts=None):
+ """Raw registry and visual owner interface, with identical authored art."""
+ k=spec.key
+ if k not in SUBJECTS:raise KeyError(k)
+ p=_palette(k);b=_Builder(p[0])
+ if k in _GROUPS['botanical_b04_spices']:_spice(b,k,p);tilt=.04
+ elif k in _GROUPS['botanical_b04_algae']:_alga(b,k,p);tilt=.05
+ elif k in _GROUPS['botanical_b04_cheese']:_cheese(b,k,p);tilt=.63 if k!='emmental_cheese' else .05
+ else:_drink(b,k,p);tilt=.53 if k not in {'tej_drink','bubble_tea_drink','falooda_drink'} else .26
+ parts=b.finish(tilt)
+ # Center and bound every composition before the common orbit camera sees it.
+ np=b.np;pos=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=pos.min(0);hi=pos.max(0);center=(lo+hi)/2;scale=66/max(hi-lo)
+ out=[]
+ for (v,ix),c,m,r in parts:
+  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale
+  out.append(((v,ix),c,m,.44 if k.endswith('_drink') else .78))
+ return out
--- before/src/decade_botanical_b05_46.py
+++ after/src/decade_botanical_b05_46.py
@@ -0,0 +1,862 @@
+"""Fifth botanical/food batch: four new complete-food themes.
+Distinct recipes and finished structures, not ingredient color variants or aliases.
+Group publication is deliberately a work candidate; no dates or registry writes.
+"""
+import math
+from types import MappingProxyType
+from calendar_catalog import ObjectSpec
+from decade_botanical_b02_46 import _Builder
+from botanical_visual46 import _copy_pose
+_SOUPS='''
+gazpacho|가스파초|CB4237|E6865A|507E83|차가운 붉은 채소 퓌레를 병에서 넓은 사발로 따르는 장면
+borscht|보르시|9E2054|E3A5B7|537F70|진한 비트 국물의 긴 채소와 중앙 흰 사워크림 나선
+french_onion_soup|프렌치 어니언 수프|A16A35|D8BA6F|736077|손잡이 달린 그라탱 그릇을 덮은 빵과 치즈의 구운 막
+bouillabaisse|부야베스|C77A2B|E7B75E|3D7D87|사프란 국물 위 서로 다른 생선 조각과 열린 홍합 껍데기
+tom_yum|똠얌|D65D29|EBA05A|5E976C|맑은 붉은 국물의 굽은 새우와 버섯 및 레몬그라스
+minestrone|미네스트로네|B95637|E8B86E|558B5B|깊은 냄비 속 여러 채소 입방과 흰 강낭콩
+clam_chowder|클램 차우더|D6D6BE|F1E4C3|718D9B|낮은 크림 수프의 조개와 감자 및 굵은 국자
+goulash_stew|굴라시|A73B32|DB8C4F|6D7161|붉은 파프리카 소스 속 큰 고기 덩어리와 뿌리채소
+ratatouille|라타투이|85669C|D65A45|589560|얕은 넓은 팬에 조리한 가지와 애호박 및 토마토 덩어리
+tagine_stew|타진 스튜|BC8545|E3BB6B|3F8B81|원뿔 뚜껑을 옆으로 들어 올린 도기 접시의 고기와 살구
+cassoulet|카술레|B69D62|E7D6A3|8E5746|두꺼운 도기 위 흰 콩과 소시지 및 갈색으로 구운 표면
+feijoada|페이조아다|45373E|9B7456|C88B40|검은 콩과 고기 조각이 짙게 섞인 둥근 철 냄비
+gumbo|검보|92583E|CCA16B|4F8B71|짙은 갈색 국물의 별 모양 오크라와 새우 및 작은 밥 돔
+mulligatawny|멀리가토니|D0AA31|E9D178|8B704C|노란 향신료 퓌레의 사과 조각과 밥 및 붓는 국자
+harira|하리라|BC693B|E4B56D|43896D|토마토 국물의 병아리콩과 렌틸 및 잘게 썬 허브
+avgolemono|아브골레모노|E0CF88|F1E3B6|8AA59B|달걀과 레몬으로 걸쭉해진 흰 국물과 가는 닭고기
+pozole|포솔레|C5784B|E9D5A6|559563|큰 호미니 옥수수 알과 고기 위 얇은 무 원반
+menudo_soup|메누도|B74B34|DF9A60|99784D|붉은 국물 속 벌집 무늬 소 위와 잘게 썬 양파
+miso_soup|미소시루|A98357|E9D9AE|397C73|검은 칠기 사발의 맑은 된장 국물과 두부 및 미역
+sundubu_jjigae|순두부찌개|CC3B2E|F0DDB8|514B65|뚝배기 속 붉은 국물과 큼직하게 흩어진 부드러운 흰 두부
+kimchi_jjigae|김치찌개|A52D38|E68354|6D8B5B|진홍 국물에서 길게 들린 배추김치와 납작한 돼지고기
+samgyetang|삼계탕|D5C49C|EFE2BE|73916B|배를 가른 통닭의 두 다리와 날개가 드러난 큰 탕그릇
+matzo_ball_soup|마초볼 수프|D1B563|EBD8A6|5B9488|맑은 국물 위 크기가 다른 세 커다란 둥근 마초볼
+egusi_soup|에구시 수프|C3B557|E1D198|438158|거친 멜론씨 페이스트와 녹색 잎 및 고기가 분리된 되직한 스튜
+okro_soup|오크라 수프|7F9F4C|C9D18B|6A6949|별 단면 오크라를 국자로 들어 올릴 때 이어지는 긴 점성 실
+caldo_verde|칼두 베르드|78A36B|C8D3A0|B2674F|잘게 채 썬 짙은 케일과 감자 국물 위 소시지 원반
+pea_soup|완두콩 수프|96AF40|D2D77C|618B8A|초록 퓌레에 국자가 그린 굵은 홈과 작은 완두콩
+vichyssoise|비시수아즈|D7D9C8|F0E8D2|719CA9|차가운 리크 감자 퓌레를 작은 주전자에서 얕은 사발로 따름
+hot_sour_soup|산라탕|A66D46|DFBC86|886D86|짙은 신맛 국물에 달걀 실과 두부 막대 및 목이버섯
+chanko_nabe|창코나베|BBA56A|E6D3A0|49806B|큰 양손 냄비 위 세워진 배추와 둥근 완자 및 긴 두부
+chili_con_carne|칠리 콘 카르네|A33538|D17B4B|9C8949|붉은 강낭콩과 다진 고기가 선명한 되직한 칠리
+dal_makhani|달 마카니|726452|C2AF7A|C68849|온전한 검은 렌틸 위 크림 곡선이 보이는 낮은 황동 그릇
+'''
+_SALADS='''
+caesar_salad|시저 샐러드|72A267|E3C87B|AA7148|큰 로메인 잎 위 빵 입방과 얇게 깎인 치즈 및 드레싱
+caprese_salad|카프레제|C9373C|E9DBBD|397F65|큰 토마토 원반과 흰 모차렐라 및 바질 잎의 교대 배열
+greek_salad|그리스 샐러드|548E72|DECB97|B13F49|오이와 토마토 덩어리 위 커다란 페타 블록과 검은 올리브
+cobb_salad|콥 샐러드|6B9D62|DAB277|A85361|서로 분리된 띠의 닭고기와 달걀 및 아보카도와 베이컨
+nicoise_salad|니수아즈 샐러드|5B8B7B|E4CB82|BE6651|참치 덩어리와 삶은 달걀 및 가는 콩이 구역별로 놓인 접시
+waldorf_salad|월도프 샐러드|BD5571|E4D4AE|8E7952|붉은 껍질 사과와 긴 셀러리 및 호두의 크림 드레싱
+panzanella|판차넬라|C27344|E3B97B|4F926A|젖은 거친 빵 덩어리와 토마토 및 양파 고리
+fattoush|파투시|8A9E45|D7BA6D|BD5B65|잎 채소와 큰 바삭한 삼각 피타 칩 및 붉은 무
+coleslaw|코울슬로|A5C4C8|E6DCC2|BD6D93|길고 얇은 양배추 끈과 주황 당근의 높고 둥근 더미
+olivier_salad|올리비에 샐러드|B7BC8A|E8D7A6|729D7B|감자와 완두콩 및 작은 당근 입방이 다져진 원통 돔
+som_tam|쏨땀|A7C66F|E2D597|BB5A4B|큰 절구에서 무친 가느다란 초록 파파야 끈과 긴 콩
+gado_gado|가도가도|5E925B|D3AD60|8C5F45|데친 채소와 두부 및 달걀 위 두꺼운 땅콩 소스
+larb_salad|라브|A5785F|D2B389|42976E|거친 다진 고기와 허브 및 연보라 양파가 낮게 퍼진 접시
+shuba_salad|슈바 샐러드|A42969|E3A3BF|6D4E75|선명한 비트 돔의 단면에 청어와 감자 및 당근 층
+ceviche|세비체|D8C4BE|EFE0C8|B45192|흰 생선 조각과 자주 양파 고리가 옅은 감귤즙에 잠긴 접시
+sunomono|스노모노|58A38C|C6D9AD|7F9BB3|매우 얇은 오이 원반과 투명한 식초 및 참깨
+geotjeori|겉절이|CC4D39|E3A66E|558E62|붉은 양념이 묻은 길고 넓은 배추 잎이 접혀 쌓인 포기
+palmito_salad|팔미토 샐러드|D9D8AF|EFE4C1|5B9B7E|큰 야자순 원통 단면과 아보카도 및 얇은 양파
+salpicon_salad|살피콘|A75F4D|D4A579|53976B|길게 찢은 쇠고기 실과 신선한 채소가 성긴 원뿔 더미
+lyonnaise_salad|리요네즈 샐러드|6A9563|E4C47C|A15F49|굽은 프리제 잎과 베이컨 위 흰 수란과 흐르는 노른자
+esquites|에스키테스|DBBC37|F0D58B|AF6759|손으로 든 컵의 옥수수 알 위 흰 크림과 칠리 가루
+wurstsalat|부르스트잘라트|C87887|E8B7A3|6C8F80|가늘고 긴 소시지 막대와 자주 양파 고리
+lentil_salad|렌틸 샐러드|809059|C0B878|53937D|온전한 렌틸 낱알과 작은 채소가 낮고 넓게 펼쳐진 접시
+bhel_puri|벨푸리|C5AB57|E4D18C|B65B68|길쭉한 퍼프 쌀과 바삭한 세브 및 잘게 썬 토마토
+laphet_thoke|라페토크|58765C|C8B170|A27052|발효 찻잎을 중심으로 볶은 콩과 땅콩이 나뉜 접시
+miang_kham|미앙캄|39876A|DEC28B|AD6B4B|큰 빈랑 잎 하나마다 접힌 작은 코코넛과 라임 및 땅콩
+rujak_salad|루작|D4A440|E7CD86|A65B43|큼직한 과일 막대와 오이 위 짙은 타마린드 땅콩 소스
+fennel_orange_salad|펜넬 오렌지 샐러드|DD9C31|EBD9AE|6EAE98|아주 얇은 흰 펜넬 부채와 커다란 오렌지 원반
+zaalouk|잘루크|936D55|C8A278|B75549|숯불 가지의 잘게 찢긴 살과 토마토가 얕게 뭉친 샐러드
+yusheng_salad|위셩|D58A54|E7C96C|599E8B|가늘게 썬 여러 채소가 큰 방사형 더미를 이루고 위에 생선 편
+polvo_salad|문어 샐러드|A86F9A|D9B7CD|6A9B88|굽은 문어 팔 조각의 두 줄 흰 흡반과 양파 및 파슬리
+piyaz|피야즈|D5D0AC|EEE3BF|8AAB94|큰 흰 콩과 양파를 묶는 타히니 소스 및 반달 달걀
+'''
+_SANDWICHES='''
+hamburger|햄버거|C89135|E4B969|51956A|둥근 두 빵 사이 두꺼운 구운 패티와 잎 및 토마토
+hot_dog|핫도그|D0A14F|C86B59|E4C647|세로로 열린 긴 빵과 한 줄 소시지 및 겨자 지그재그
+banh_mi|반미|C4924F|E6C58F|559F75|금간 긴 바게트 속 가는 절임 채소와 고기 및 고수
+reuben_sandwich|루벤 샌드위치|9E7249|CEAA77|B86572|짙은 호밀빵과 접힌 소금절임 쇠고기 및 사워크라우트
+club_sandwich|클럽 샌드위치|B99A6B|E6D3A8|729D6B|세 장 빵이 만든 높은 삼각층을 꼬치가 관통한 구조
+muffuletta|무풀레타|C2A14B|DCC184|88684F|커다란 둥근 빵의 한 조각 단면에 여러 육류와 올리브 층
+monte_cristo|몬테크리스토|BC873F|E8D0A0|9E5767|달걀옷을 입혀 튀긴 사각 샌드위치의 잘린 햄 치즈 단면
+katsu_sando|가츠산도|D9C9A9|B66E35|6F9B78|껍질 없는 흰 빵 두 장 안의 굵은 돈가스와 얇은 양배추
+po_boy|포보이|C8A051|DFBB75|5C9F81|넓고 긴 빵에서 튀김 새우가 여러 개 튀어나온 구조
+lobster_roll|로브스터 롤|D2AD6B|D35E5B|76AA98|위로 갈린 사각 브리오슈 속 큼직한 붉고 흰 랍스터 살
+doner_kebab|되네르 케밥|C2AA6B|9C684C|589269|두꺼운 삼각 포켓빵의 입구에서 층진 구운 고기 편
+roujiamo|러우자모|C9B37E|A06B4A|6A9879|납작하고 둥근 구운 빵의 좁은 틈에 잘게 썬 조림 돼지고기
+vada_pav|바다 파브|CDA14B|DFB22E|B94A4A|작은 둥근 빵 안 커다란 노란 감자튀김 공과 붉은 양념
+bunny_chow|버니 차우|B48A54|DDAD65|9D6544|사각 빵 덩어리를 깊게 파내고 가득 채운 커리
+francesinha|프란세지냐|C8813C|E7BD5F|B14A3A|고기층 샌드위치를 덮은 녹은 치즈와 둘러싼 붉은 소스
+pambazo|팜바소|B63B35|D96D49|71A06E|붉은 칠리 소스에 적셔 구운 빵과 감자 소시지 소
+mollete|몰레테|A7874C|D9BE78|A54F4E|길게 가른 반쪽 빵 위 콩 퓌레와 구운 치즈
+sabich|사비흐|BFAE72|E0D0A1|7B5091|활짝 열린 피타 안 큰 삶은 달걀과 튀긴 가지 및 채소
+arayes|아라예스|B79D61|D7BE83|8C5E4E|얇은 삼각 피타 속 다진 고기를 함께 구운 줄무늬 단면
+french_dip|프렌치 딥|B4925E|D9BC8B|8A5643|길고 좁은 구운 쇠고기 롤을 짙은 육즙 사발에 담그는 장면
+sloppy_joe|슬로피 조|BF9148|BB5040|72975C|둥근 빵에서 넘쳐흐르는 되직한 다진 고기 소스
+fluffernutter|플러퍼너터|D5BD8F|F0DFBC|AD7B4F|식빵을 벌리면 흰 마시멜로와 땅콩버터가 길게 늘어나는 구조
+ice_cream_sandwich|아이스크림 샌드위치|5B403B|E5D4C6|AB7D69|구멍 난 두 초콜릿 비스킷 사이 두꺼운 사각 냉동 크림
+mitraillette|미트라예트|C39E55|E0BC66|9D6251|열린 바게트 위 길게 쌓인 감자튀김과 구운 고기
+smorrebrod|스뫼레브뢰|78604A|D8C39C|649D93|짙은 한 장 호밀빵 위 접힌 생선 편과 달걀 및 허브
+croque_monsieur|크로크무슈|BD9D59|E5CC88|A36556|구운 식빵 사각 덩어리를 덮은 베샤멜과 갈색 치즈 막
+welsh_rarebit|웰시 래빗|BE9436|E1BE66|7F7252|열린 한 장 토스트에서 가장자리로 흐르는 진한 치즈 맥주 소스
+pan_bagnat|팡 바냐|B9A174|E0CAA0|5B9E7A|올리브유에 젖은 둥근 빵을 가로로 잘라 드러난 참치와 채소
+ torta_de_tamal|토르타 데 타말|C0AB79|E0CEA0|8F7360|긴 빵 속 옥수수 잎 자국이 있는 커다란 찐 타말 한 덩어리
+cubano_sandwich|쿠바노 샌드위치|BC994F|DEC17E|A97569|긴 빵을 눌러 구운 납작한 층의 돼지고기와 햄 및 피클
+tortilla_bocadillo|토르티야 보카디요|CDA955|E3C45D|9E885B|가른 바게트 안 커다란 감자 달걀 오믈렛의 노란 단면
+'''
+_SAUCES='''
+pesto_sauce|페스토|36865E|91B873|C9B76E|절구에서 으깬 바질과 잣이 거친 초록 페이스트
+hollandaise_sauce|홀랜다이즈|DBBF43|F0DA83|AD8C4F|중탕 그릇에서 달걀과 버터를 거품기로 유화하는 장면
+bechamel_sauce|베샤멜|DFD7B9|F3E8CB|9D8567|손잡이 냄비의 흰 루에 우유를 부어 매끈하게 섞는 장면
+espagnole_sauce|에스파뇰|79513A|B68B57|526F79|갈색 루와 구운 채소가 있는 넓은 팬의 짙은 소스
+marinara_sauce|마리나라|C63B31|E4774E|4E9466|부서진 토마토와 바질이 남은 붉은 조림 소스
+romesco_sauce|로메스코|B95B35|E0A56B|99764B|구운 고추와 아몬드를 간 주황색 거친 소스
+harissa_paste|하리사|B92E3B|DB6B52|795345|마른 붉은 고추를 빻아 만든 단단한 매운 페이스트
+gochujang_paste|고추장|8F283B|C45447|A8794D|큰 옹기 항아리 입구의 윤기 나는 진홍 발효 페이스트
+salsa_verde|살사 베르데|6EAB54|C4D589|518577|껍질 벗긴 토마티요를 돌 확에 갈아 놓은 연두 소스
+chimichurri_sauce|치미추리|4C946C|BCD091|A86551|기름에 떠 있는 굵게 다진 파슬리와 마늘 및 붉은 고추
+sauce_gribiche|그리비슈|CDBD7B|E9DAA8|73946C|삶은 달걀의 흰 조각과 작은 피클이 섞인 되직한 소스
+mayonnaise_sauce|마요네즈|DFD6B1|F3E9C9|9DAA8D|기름을 가늘게 흘려 넣으며 휘핑한 흰 유화 소스
+tahini_paste|타히니|C0A979|E5D1A1|94794F|참깨가 갈려 들어가며 깊은 원형 홈을 이루는 부드러운 페이스트
+tzatziki_sauce|차지키|BED6C7|E9E8CE|5B9C86|흰 요구르트 안 가는 오이 끈과 딜이 있는 냉장 소스
+nuoc_cham|느억쩜|D0A55C|E9C98D|B85B55|맑은 황갈 생선소스에 떠 있는 마늘과 붉은 고추 작은 조각
+soy_sauce|간장|45333A|A06B49|8F8F6B|나무 발효통에서 짙은 검정 액체를 작은 사발로 뜨는 장면
+teriyaki_sauce|데리야키|7C3D35|BE7C4D|A88B56|냄비에서 졸인 윤기 나는 갈색 소스가 굵게 떨어지는 장면
+oyster_sauce|굴소스|584231|A67E4D|7B9397|굴 추출물을 졸인 짙은 갈색 소스와 열린 껍질
+worcestershire_sauce|우스터 소스|804E3B|C29567|4D7D8C|길고 좁은 병의 적갈 발효 소스와 작은 발효 재료
+prepared_mustard|머스터드|D4B12C|EAD37E|9B7F3E|한 개의 대표 겨자 페이스트와 으깨지는 작은 씨
+horseradish_sauce|호스래디시 소스|D7DDD2|EDE7CC|719D8E|가늘게 강판에 간 흰 뿌리 섬유와 크림 소스
+cranberry_sauce|크랜베리 소스|A52159|D56C95|947B9C|터진 붉은 베리가 서로 붙은 되직한 젤과 작은 원형 흔들림

```
