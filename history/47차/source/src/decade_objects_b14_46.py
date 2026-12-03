"""Authored mining and ore-beneficiation structures with visible working parts."""
from types import MappingProxyType
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_objects_b02_46 import _Builder
from decade_objects_b08_46 import _command, _pose, _linear

ROWS=r'''
mining_drill_jumbo|갱도 천공 점보|D7AD48|557985|낮은 차대에서 서로 다른 방향으로 뻗는 두 천공 붐과 긴 가이드|B 0,-20,0 40,10,58 a;B 0,-5,19 28,22,22 s;B 0,8,19 31,4,24 a;R -14,-8,-20 -22,13,-30 4 m;R 14,-8,-20 22,23,-27 4 m;R -22,13,-30 -22,13,-51 2.4 s;R 22,23,-27 22,23,-48 2.4 s;R -22,13,-48 -22,13,-65 1 m;R 22,23,-45 22,23,-60 1 m;WHEELS 23 -25 19 7;B 0,-6,-13 17,14,21 d
mining_roadheader|갱도 굴진 로드헤더|B85743|D6BC81|무한궤도·전면 집광 삽과 붐 끝의 가로 절삭 드럼|B 0,-18,0 37,16,58 a;TRACKS 24 -28 23;B 0,-6,18 31,18,22 s;R 0,-4,-13 0,19,-37 6 m;R -17,20,-42 17,20,-42 9 a;TEETH -17,20,-42/17,20,-42 10 12 s;F -29,-23,-38/29,-23,-38/17,-17,-18/-17,-17,-18 m;R -15,-22,-30 -6,-21,-24 2 s;R 15,-22,-30 6,-21,-24 2 s
longwall_shearer|장벽식 채탄 전단기|D1C653|5B799B|길고 낮은 본체의 양끝에 높이가 다른 절삭 드럼|B 0,-6,0 71,15,23 a;R -24,-2,0 -40,12,0 5 s;R 25,-2,0 40,-15,0 5 s;R -40,12,-11 -40,12,11 14 m;R 40,-15,-11 40,-15,11 14 m;TEETH -40,12,-11/-40,12,11 15 14 s;TEETH 40,-15,-11/40,-15,11 15 14 s;B 0,-20,0 58,7,31 s;R -23,-23,0 23,-23,0 2 m;B -12,4,0 13,6,19 d;B 12,4,0 13,6,19 d
powered_roof_support|채탄 막장 유압 지보|709C8A|D4B672|넓은 지붕 받침판과 비스듬한 후방 방패·두 유압 지주|B 0,-32,0 57,7,62 s;B 0,28,-3 65,6,69 a;R -18,-28,8 -18,23,2 5 m;R 18,-28,8 18,23,2 5 m;F -27,-26,-28/27,-26,-28/27,24,-14/-27,24,-14 a;R -24,-25,-20 -24,22,-8 2 s;R 24,-25,-20 24,22,-8 2 s;B 0,-20,30 32,6,25 a;R 0,-23,19 0,-23,40 3 m
armoured_face_conveyor|막장 체인 컨베이어|6589A7|DAB25D|양옆 강판 사이 두 체인과 가로 스크레이퍼가 이어진 운반 수로|B 0,-8,0 37,5,85 a;B -19,-1,0 4,15,87 s;B 19,-1,0 4,15,87 s;R -10,-3,-39 -10,-3,39 1.5 m;R 10,-3,-39 10,-3,39 1.5 m;R -16,0,-30 16,0,-30 1.7 m;R -16,0,-15 16,0,-15 1.7 m;R -16,0,0 16,0,0 1.7 m;R -16,0,15 16,0,15 1.7 m;R -16,0,30 16,0,30 1.7 m;B 0,-5,46 43,20,16 a;R -25,-5,47 -37,-5,47 6 d
mine_headframe|수직 갱도 권양탑|9B6C9B|D4BC89|높은 격자 탑 꼭대기 권양 도르래와 뒤쪽 버팀 다리|R -20,-40,-16 -14,32,-12 2 a;R 20,-40,-16 14,32,-12 2 a;R -20,-40,16 -14,32,12 2 a;R 20,-40,16 14,32,12 2 a;B 0,30,0 35,4,33 s;O -7,39,0 11 2 m yz;O 7,39,0 11 2 m yz;R -20,-29,-16 20,-5,-16 1 s;R 20,-29,-16 -20,-5,-16 1 s;R -18,-5,-15 16,24,-12 1 s;R 18,-5,-15 -16,24,-12 1 s;R -13,29,-12 -28,-40,-40 2 m;R 13,29,-12 28,-40,-40 2 m;R -7,46,0 -7,-38,0 .7 d;R 7,46,0 7,-38,0 .7 d
mine_personnel_cage|광산 승강 케이지|4D9DA4|DBC58B|매달림 고리·두 층 바닥과 수직 안전 격자가 있는 승강실|B 0,-30,0 41,4,35 a;B 0,0,0 41,4,35 s;B 0,30,0 41,4,35 a;R -19,-28,-15 -19,28,-15 2 m;R 19,-28,-15 19,28,-15 2 m;R -19,-28,15 -19,28,15 2 m;R 19,-28,15 19,28,15 2 m;R -11,-27,17 -11,27,17 1 s;R 0,-27,17 0,27,17 1 s;R 11,-27,17 11,27,17 1 s;R -17,-17,-16 17,-17,-16 1 s;R -17,16,-16 17,16,-16 1 s;T -14,32,0/0,43,0/14,32,0 2 m;O 0,45,0 5 1 m xy
mine_skip_bucket|광석 권양 스킵|BB734A|6A8A9D|상부가 열린 깊은 광석 용기와 아래쪽 경사 배출 바닥|B -23,0,0 5,65,36 a;B 23,0,0 5,65,36 a;B 0,0,-16 42,65,5 s;B 0,3,16 42,58,5 a;F -21,-31,-15/21,-31,-15/21,-17,15/-21,-17,15 m;T -21,34,0/0,47,0/21,34,0 2 m;O 0,49,0 5 1 m xy;B 0,-34,-10 46,6,17 s;R -24,-21,0 24,-21,0 2 m
ore_transfer_chute|광석 이송 슈트|79A775|C99B5D|높은 유입 상자에서 비스듬히 꺾인 열린 낙하 통로|B -21,15,-14 5,39,29 a;B 21,15,-14 5,39,29 a;B 0,15,-27 38,39,4 a;F -19,-3,-27/19,-3,-27/19,-23,26/-19,-23,26 m;F -21,-3,-27/-21,17,-27/-21,-3,26/-21,-23,26 s;F 21,-3,-27/21,17,-27/21,-3,26/21,-23,26 s;R -28,-34,-16 -28,32,-16 2 m;R 28,-34,-16 28,32,-16 2 m;R -28,-34,20 -28,-17,20 2 m;R 28,-34,20 28,-17,20 2 m
grizzly_bar_screen|광석 격자 그리즐리|C5A652|608C9D|비스듬한 굵은 평행 봉 사이로 작은 광석이 빠지는 고정 격자|R -29,-5,33 -29,21,-32 3 a;R 29,-5,33 29,21,-32 3 a;R -29,-5,33 29,-5,33 2 m;R -29,21,-32 29,21,-32 2 m;R -20,-5,32 -20,21,-31 2 s;R -10,-5,32 -10,21,-31 2 s;R 0,-5,32 0,21,-31 2 s;R 10,-5,32 10,21,-31 2 s;R 20,-5,32 20,21,-31 2 s;R -29,-6,30 -29,-29,30 2 a;R 29,-6,30 29,-29,30 2 a;R -29,21,-30 -29,-29,-30 2 a;R 29,21,-30 29,-29,-30 2 a
jaw_rock_crusher|광석 조 크러셔|6579A6|D3AB58|위가 넓고 아래가 좁아지는 고정 턱·가동 턱과 큰 편심 바퀴|B 0,-25,0 61,7,43 s;B -27,0,0 7,46,39 a;B 27,0,0 7,46,39 a;F -22,-19,-5/22,-19,-5/22,23,-20/-22,23,-20 m;F -22,-19,4/22,-19,4/22,23,20/-22,23,20 s;R -30,8,0 -40,8,0 3 m;O -41,8,0 21 3 a yz;R -41,-12,0 -41,28,0 1 m;R -41,8,-20 -41,8,20 1 m;B 15,-12,-30 23,13,18 d
ore_trommel_screen|광석 회전 원통 체|A477A6|C7B46B|기울어진 원통 격자·두 원주 타이어와 하부 배출 깔때기|DRUMGRID 0,2,0 23 68 a m;B 0,-31,0 57,5,76 s;R -24,-28,-24 -24,-7,-24 3 m;R 24,-28,24 24,-7,24 3 m;F -21,-20,-28/21,-20,-28/10,-30,28/-10,-30,28 a;R 24,0,-29 35,0,-29 4 d;O 0,2,-32 23 2 s xy;O 0,2,32 23 2 s xy
spiral_ore_classifier|나선 광석 분급기|4E9C9D|DAB977|긴 침전조 안 한쪽으로 올라가는 나사 날과 상부 구동기|B 0,-20,0 48,5,81 a;B -22,-6,0 5,26,81 s;B 22,-6,0 5,26,81 s;B 0,-6,-39 40,26,4 a;SCREWCHANNEL 0,-3,0 16 70 5 m;B 0,6,-42 27,17,18 d;B 0,-19,44 35,5,18 s;R -20,-23,-26 -20,-34,-26 3 m;R 20,-23,26 20,-34,26 3 m
spiral_gravity_concentrator|나선 중력 선광기|C2814D|71A7A7|중심 기둥 주위를 내려가는 넓고 얕은 나선 수로와 분배구|SPIRALTROUGH 21 18 3.3 a s;R 0,-38,0 0,36,0 3 m;B 0,-42,0 54,5,48 s;C 0,39,0 12 8 s;R 0,35,0 20,29,0 2 m;R 22,-27,1 35,-32,9 2 a;R 22,-27,1 29,-37,-9 2 s
mineral_shaking_table|광물 진동 선광 테이블|B25559|D5B878|한쪽이 넓은 경사 데크·촘촘한 리플과 옆쪽 편심 구동부|P 0 4 -38,-24/38,-24/28,29/-30,29 a;R -32,-19,3 32,-19,3 .7 s;R -31,-12,3 31,-12,3 .7 s;R -31,-5,3 31,-5,3 .7 s;R -30,2,3 30,2,3 .7 s;R -30,9,3 30,9,3 .7 s;R -29,16,3 29,16,3 .7 s;R -28,23,3 28,23,3 .7 s;B 0,-23,-2 57,5,42 m;R -24,-19,-15 -24,-5,-15 2 m;R 24,-19,15 24,-5,15 2 m;B -43,-6,0 16,17,21 d;O -45,4,0 8 2 m xy
mineral_jig_separator|맥동식 광물 지그|6E9B78|D8BC7E|두 구획의 체 바닥과 옆 맥동실·아래 원추 배출구|B 0,10,-18 62,30,4 a;B -29,10,0 4,30,34 a;B 29,10,0 4,30,34 a;B 0,10,18 62,30,4 a;B 0,10,0 3,30,34 s;GRID 0,0,0 7 4 7 1 m;F -27,-4,-16/27,-4,-16/6,-31,0/-6,-31,0 s;F -27,-4,16/27,-4,16/6,-31,0/-6,-31,0 s;C 39,6,0 12 29 s;R 28,-5,0 39,-5,0 3 m;R 39,23,0 39,38,0 2 m;B 39,39,0 17,7,17 d
ore_flotation_cell|광물 부유 선광조|538AA7|D5C78C|열린 원형 탱크·중앙 회전 교반축과 가장자리 거품 넘침 홈|L 0,-4,0 27,-27/30,-22/30,23/26,23/26,-22/0,-22 a;R 0,-20,0 0,39,0 2 m;BLADES 0 -13 0 19 3 2 6 s;B 0,26,0 68,5,13 s;B 0,39,0 19,19,18 d;O 0,22,0 34 2 s xz;R 32,20,0 46,20,0 3 m;E -18,19,7 4,3,4 w;E -12,19,16 4,3,4 w;E 15,19,13 4,3,4 w;E 20,19,-4 4,3,4 w
magnetic_drum_separator|자력 드럼 선별기|8C70AF|D8B46C|원통 자석 드럼 위 투입부와 서로 갈라지는 두 배출 경사판|R -23,4,0 23,4,0 21 m;O -24,4,0 21 2 a yz;O 24,4,0 21 2 a yz;B 0,31,-5 43,8,28 s;F -21,-8,0/21,-8,0/21,-29,23/-21,-29,23 a;F -21,-8,-6/21,-8,-6/21,-26,-27/-21,-26,-27 s;R -26,-28,-18 -26,4,0 2 m;R 26,-28,-18 26,4,0 2 m;B 0,-31,0 62,5,58 a;R -24,4,0 -38,4,0 4 d
ore_riffle_splitter|광석 리플 시료 분할기|C5A86F|6C9AA0|연속된 좁은 홈이 좌우로 번갈아 갈라지는 시료 분할 수로|B -29,11,0 4,23,39 a;B 29,11,0 4,23,39 a;RIFFLES;B -18,-24,0 25,14,39 s;B 18,-24,0 25,14,39 s;B 0,-34,0 70,5,47 m;R -31,-31,-18 -31,2,-18 2 m;R 31,-31,-18 31,2,-18 2 m
rotary_sample_divider|회전식 광석 시료 분할기|679DA2|CABB8E|중앙 깔때기 아래 회전하는 원형 시료 컵 배열|C 0,-20,0 28 6 a;R 0,-18,0 0,27,0 3 m;CUPS 23 -8 8 8 s;L 0,27,0 4,-7/17,8/18,12/15,12/3,-7/4,-7 a;B -31,-30,0 10,44,31 s;B 0,-34,0 72,6,58 m;R -31,-7,0 0,-7,0 2 m;B 0,-27,0 18,11,18 d
xray_ore_sorter|엑스선 광석 선별기|7BA8B5|C9AD63|검사 터널을 지나는 짧은 벨트와 끝에서 갈라지는 배출판|B 0,-14,0 45,5,78 s;B 0,-10,0 37,3,77 d;B -25,6,0 8,36,30 a;B 25,6,0 8,36,30 a;B 0,25,0 57,6,30 a;B 0,15,-7 25,7,9 s;B 0,1,7 27,6,10 m;F -19,-12,40/19,-12,40/19,-30,57/-19,-30,57 a;F -19,-14,41/19,-14,41/19,-30,34/-19,-30,34 s;R -19,-18,-29 -19,-36,-29 3 m;R 19,-18,29 19,-36,29 3 m;B 33,9,0 12,21,23 d
ore_disc_pelletizer|원판형 광석 펠릿 성형기|C17A4F|5E9093|기울어진 넓은 접시·낮은 테두리와 한쪽 스크레이퍼 암|TILTEDPAN 34 8 a s;B 0,-32,0 58,6,48 s;R -22,-29,-15 -22,-4,-15 3 m;R 22,-29,-15 22,-4,-15 3 m;R 25,23,-14 1,12,4 2 m;B 25,22,-14 13,16,15 d;R 1,12,4 -19,11,11 1.5 s;E -8,1,6 3,3,3 t;E 11,4,-3 3,3,3 t;E 1,1,16 3,3,3 t
vacuum_drum_filter|광석 진공 드럼 여과기|6F97AB|D3BD85|일부 여과포를 열어 내부를 보인 드럼·아래 슬러리 받이와 측면 박리 칼|DRUMGRID 0,7,0 25 54 a s;B 0,-20,0 61,6,65 a;B -29,-10,0 4,21,63 s;B 29,-10,0 4,21,63 s;B 0,-10,-30 55,21,4 s;B 0,-10,30 55,21,4 s;R -25,8,24 25,8,24 1.4 m;F -25,5,25/25,5,25/25,-9,40/-25,-9,40 m;B 0,-31,0 63,5,68 m;R 29,7,0 43,7,0 4 m;B 46,7,0 14,19,17 d
ore_apron_feeder|광석 에이프런 피더|B6A34C|608990|겹치는 두꺼운 강판 팬·양옆 체인과 낮은 호퍼 입구|B 0,-18,0 43,5,83 s;APRONPANS;B -25,-3,-25 5,25,31 a;B 25,-3,-25 5,25,31 a;B 0,9,-38 45,4,5 a;O 0,-11,-37 12 2 d xy;O 0,-11,37 12 2 d xy;R -24,-20,-26 -24,-35,-26 3 m;R 24,-20,26 24,-35,26 3 m
cone_rock_crusher|광석 콘 크러셔|709B87|CCB57B|넓은 외부 원뿔과 안쪽 맨틀 사이의 환형 파쇄 틈|L 0,0,0 19,-24/30,-8/31,17/28,25/24,25/26,13/24,-6/15,-20/19,-24 a;L 0,0,0 0,-19/11,-19/19,4/8,24/0,29/0,-19 s;B 0,-30,0 66,7,55 m;R -23,-28,-18 -23,-37,-18 3 d;R 23,-28,18 23,-37,18 3 d;B 35,-14,0 18,20,23 d;R 26,-15,0 35,-15,0 3 m
mineral_sluice_box|광물 세척 선광 수로|A5784C|6F9FA3|긴 열린 수로 바닥의 가로 리플·입구 확폭판과 분리 격자|B 0,-6,0 33,4,85 a;B -17,0,0 3,12,85 s;B 17,0,0 3,12,85 s;R -14,-2,-27 14,-2,-27 1.5 m;R -14,-2,-14 14,-2,-14 1.5 m;R -14,-2,-1 14,-2,-1 1.5 m;R -14,-2,12 14,-2,12 1.5 m;R -14,-2,25 14,-2,25 1.5 m;F -29,-2,-49/29,-2,-49/15,-2,-34/-15,-2,-34 s;GRID 0,1,-31 4 3 7 .6 d;R -16,-9,21 -16,-25,21 2 m;R 16,-9,-21 16,-25,-21 2 m
gold_prospecting_pan|사금 선광 접시|4E87AA|D8B95E|넓고 얕은 접시 안으로 내려가는 경사면과 부분 리플|L 0,0,0 0,-12/20,-12/38,8/38,12/35,12/17,-8/0,-8 a;R -22,0,-13 22,0,-13 .9 s;R -27,5,-19 27,5,-19 .9 s;R -30,9,-25 30,9,-25 .9 s;E -4,-6,2 2,1,2 g;E 3,-6,-1 1.8,1,1.8 g;E 7,-6,5 1,1,1 g
mine_ventilation_fan|광산 주 환기 팬|BB6C72|749996|큰 원형 케이싱 안 방사형 날개·모터와 벌어진 배출 통로|PIPE 0,5,0 z 25 30 25 a;F -22,24,-12/22,24,-12/34,41,-12/-34,41,-12 s;F -22,24,12/22,24,12/34,41,12/-34,41,12 s;C 0,-31,0 13 5 d;B 0,-31,0 62,5,44 s;R -24,-28,0 -24,-10,0 3 m;R 24,-28,0 24,-10,0 3 m;FANFRONT 0 5 0 23 8 m;R 0,5,-12 0,5,-31 4 m;B 0,5,-37 22,22,17 d
mine_refuge_chamber|광산 비상 대피실|7E9F63|D6BD86|측면이 열린 밀폐실 단면의 벤치·생명 유지 장치와 둥근 출입문|B 0,-24,0 69,5,40 a;B 0,24,0 69,5,40 a;B -32,0,0 5,44,40 s;B 0,0,-18 61,43,4 a;B 0,-14,-10 47,6,13 s;B 13,-3,-12 20,19,8 d;B 13,7,-10 14,7,2 b;C -20,-5,-8 5 25 m;C -8,-5,-8 5 25 m;B 37,0,0 5,44,40 a;O 41,0,0 16 2 m yz;R 42,-12,-9 42,12,-9 1.2 m;R 42,12,-9 42,12,9 1.2 m;R 42,12,9 42,-12,9 1.2 m;B 44,0,0 2,15,13 s
cross_stream_sampler|광석 흐름 횡단 채취기|6D89AC|D7A85F|흐름을 가로지르는 좁은 채취 상자와 수평 왕복 레일|B 0,-27,0 74,6,47 s;R -32,-24,-16 -32,25,-16 3 a;R 32,-24,-16 32,25,-16 3 a;R -32,25,-16 32,25,-16 2 m;R -32,17,-16 32,17,-16 2 m;B 8,21,-16 14,14,12 a;B 8,4,0 13,24,25 s;B 1,4,0 2,24,25 a;B 15,4,0 2,24,25 a;B 8,4,-12 11,24,2 a;B 8,-10,0 9,5,23 m;R 8,-11,0 8,-27,0 3 m;B -36,21,-16 14,19,18 d
'''
DATA={}
for row in ROWS.strip().splitlines():
    k,n,a,s,feature,recipe=row.split('|');assert k not in DATA
    DATA[k]=(n,a,s,feature,recipe)
SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b14_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
SUBJECT_THEMES=MappingProxyType({k:'ore_extraction_beneficiation' for k in DATA})
EVENT_KINDS={}
SOURCE_INFO={k:{'kind':'authored_structural_interpretation','topic_fit':v[3],
    'source':'47차 자체 제작 채굴·선광 장치 메시','license':'프로젝트 라이선스',
    'references':['https://www.mining.sandvik/en/products/equipment/','https://www.metso.com/portfolio/spiral-concentrator/','https://www.multotec.com/en/mineral-processing'],
    'note':'핵심 구조를 드러낸 창작 픽셀 조형입니다. 실물 제품 복제나 작업·시공 지침이 아닙니다.'} for k,v in DATA.items()}

def face(b,pts,c):
    # Closed thin polygon with depth for both viewpoints.
    from decade_objects_b08_46 import _face
    _face(b,pts,c)

def _special(b,command):
    a=command.split();op=a[0];vec=lambda v:tuple(map(float,v.split(',')))
    if op=='WHEELS':
        x,y,z,r=map(float,a[1:])
        for side in (-1,1):
            for end in (-1,1):
                b.O((side*x,y,end*z),r*.73,r*.27,'d','yz');b.E((side*(x+1),y,end*z),(2,r*.42,r*.42),'m')
    elif op=='TRACKS':
        x,y,z=map(float,a[1:])
        for side in (-1,1):
            b.B((side*x,y,0),(9,10,z*2+12),'d')
            for p in np.linspace(-z,z,8):b.B((side*x,y-5,p),(10,2,3),'m')
            b.O((side*(x+5),y,z),5,1.3,'s','yz');b.O((side*(x+5),y,-z),5,1.3,'s','yz')
    elif op=='TEETH':
        p,q=map(vec,a[1].split('/'));r=float(a[2]);n=int(a[3]);axis=np.array(q)-p;u=axis/np.linalg.norm(axis)
        ref=np.array((0.,1.,0.)) if abs(u[1])<.9 else np.array((1.,0.,0.));v=np.cross(u,ref);v/=np.linalg.norm(v);w=np.cross(u,v)
        for j in range(n):
            t=j*math.tau/n;center=np.array(p)+axis*(.15+.7*(j%3)/2);d=v*math.cos(t)+w*math.sin(t)
            b.R(tuple(center+d*r),tuple(center+d*(r+3)),1.2,a[4])
    elif op=='DRUMGRID':
        x,y,z=vec(a[1]);radius,length=map(float,a[2:4]);c=a[4];metal=a[5]
        for zz in np.linspace(-length/2,length/2,6):b.O((x,y,z+zz),radius,1.2,c,'xy')
        for t in np.linspace(0,math.tau,18,endpoint=False):b.R((x+radius*math.cos(t),y+radius*math.sin(t),z-length/2),(x+radius*math.cos(t),y+radius*math.sin(t),z+length/2),.8,metal)
    elif op=='SCREWCHANNEL':
        x,y,z=vec(a[1]);r,length,turns=map(float,a[2:5]);c=a[5]
        b.R((x,y,z-length/2),(x,y,z+length/2),2,c)
        for t,u in zip(np.linspace(0,turns*math.tau,180)[:-1],np.linspace(0,turns*math.tau,180)[1:]):
            zz=lambda v:z-length/2+length*v/(turns*math.tau)
            face(b,[(x,y,zz(t)),(x+r*math.cos(t),y+r*math.sin(t),zz(t)),(x+r*math.cos(u),y+r*math.sin(u),zz(u)),(x,y,zz(u))],c)
    elif op=='SPIRALTROUGH':
        r,pitch,turns=map(float,a[1:4]);c=a[4];edge=a[5];ts=np.linspace(0,turns*math.tau,200)
        for t,u in zip(ts[:-1],ts[1:]):
            yy=lambda v:30-pitch*v/math.tau
            face(b,[((r-7)*math.cos(t),yy(t),(r-7)*math.sin(t)),((r+7)*math.cos(t),yy(t),(r+7)*math.sin(t)),((r+7)*math.cos(u),yy(u),(r+7)*math.sin(u)),((r-7)*math.cos(u),yy(u),(r-7)*math.sin(u))],c)
        for rad in (r-7,r+7):b.add(b.tube([(rad*math.cos(t),32-pitch*t/math.tau,rad*math.sin(t)) for t in ts],1,False,8),c=edge)
    elif op=='RIFFLES':
        for j,x in enumerate(np.linspace(-24,24,8)):
            z=16 if j%2 else -16
            face(b,[(x-2,19,-15),(x+2,19,-15),(x+2,-10,z),(x-2,-10,z)],'m')
            b.R((x-2,19,15),(x-2,-10,z),.6,'s')
    elif op=='CUPS':
        r,y,n,sz=map(float,a[1:5]);c=a[5]
        for t in np.linspace(0,math.tau,int(n),endpoint=False):b.L((r*math.cos(t),y,r*math.sin(t)),[(sz*.6,-9),(sz*.6,7),(sz*.4,7),(sz*.4,-7),(0,-7)],c)
    elif op=='TILTEDPAN':
        r,h=map(float,a[1:3]);start=len(b.parts);b.L((0,0,0),[(0,-3),(r,-3),(r,h),(r-3,h),(r-3,1),(0,1)],a[3]);_pose(b,start,.68,0,0)
    elif op=='APRONPANS':
        for z in np.linspace(-35,35,9):b.B((0,-7,z),(43,5,10),'m');b.B((-19,-3,z),(3,7,10),'a');b.B((19,-3,z),(3,7,10),'a')
    elif op=='FANFRONT':
        x,y,z,r,n=map(float,a[1:6]);c=a[6];b.E((x,y,z),(6,6,4),'s')
        for t in np.linspace(0,math.tau,int(n),endpoint=False):
            u=t+.6;face(b,[(x+5*math.cos(t),y+5*math.sin(t),z),(x+r*math.cos(u),y+r*math.sin(u),z-4),(x+r*math.cos(u+.3),y+r*math.sin(u+.3),z+2),(x+5*math.cos(t+.5),y+5*math.sin(t+.5),z+2)],c)
    else:_command(b,command)

def geometry(spec,color,base_parts=None):
    n,a,s,feature,recipe=DATA[spec.key];b=_Builder(_linear(a))
    b.colors.update(a=_linear(a),s=_linear(s),m=_linear('B6C7CE'),d=_linear('29343A'),w=_linear('DADAC8'),t=_linear('9A7451'),r=_linear('C77959'),b=_linear('6EA8BF'),g=_linear('D5B95F'),v=_linear('86B09A'))
    for index,command in enumerate(recipe.split(';')):
        _special(b,command.strip())
        if spec.key=='mineral_shaking_table' and index==7:_pose(b,0,0,math.pi/2-.13,0)
        if spec.key=='vacuum_drum_filter' and index==0:
            _pose(b,0,0,0,math.pi/2)
            for t,u in zip(np.linspace(.2,1.4,18)[:-1],np.linspace(.2,1.4,18)[1:]):
                face(b,[(-27,7+25*math.sin(t),25*math.cos(t)),(27,7+25*math.sin(t),25*math.cos(t)),(27,7+25*math.sin(u),25*math.cos(u)),(-27,7+25*math.sin(u),25*math.cos(u))],'w')
    _pose(b,0,.05,.44,-.28)
    return [(mesh,c,.68 if tuple(c)==b.colors['m'] else .02,.29 if tuple(c)==b.colors['m'] else .65) for mesh,c,_,__ in b.parts]
