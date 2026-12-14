"""Architectural components, individually authored cutaway and assembly models."""
from types import MappingProxyType
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_objects_b02_46 import _Builder
from decade_objects_b08_46 import _command,_pose,_linear,_face
VERSION='46.visual.2'
ROWS=r'''
hollow_clay_block|중공 점토 벽돌|envelope|C46742|D5A16F|B8C3C5|.05,.47,-.24|외벽과 얇은 격벽 사이에 실제로 뚫린 여섯 개의 셀|B -36,0,0 5,30,43 a;B 36,0,0 5,30,43 a;B 0,0,-19 67,30,5 a;B 0,0,19 67,30,5 a;B -12,0,0 4,30,35 s;B 12,0,0 4,30,35 s;B 0,0,0 67,30,3 a;R -33,15,-20 33,15,-20 .8 s;R -33,-15,20 33,-15,20 .8 s
concrete_masonry_block|콘크리트 조적 블록|envelope|9AABA6|758983|BBC6C7|.03,.43,.24|두 큰 수직 빈 공간과 두꺼운 중간 웨브·거친 표면|B -37,0,0 7,36,45 a;B 37,0,0 7,36,45 a;B 0,0,0 7,36,45 s;B 0,0,-20 68,36,5 a;B 0,0,20 68,36,5 a;E -23,3,23 3,2,1 s;E -9,-8,23 2,3,1 s;E 13,10,23 4,2,1 s;E 28,-5,23 2,3,1 s
insulated_concrete_form|단열 일체형 콘크리트 거푸집|envelope|D9DFCF|4E8F91|B9C6CB|.03,.49,-.26|양쪽 단열판을 연결하는 내부 타이와 가운데 철근 공간|B 0,0,-20 72,44,9 w;B 0,0,20 72,44,9 w;B -23,0,0 3,35,35 s;B 0,0,0 3,35,35 s;B 23,0,0 3,35,35 s;R -31,-10,0 31,-10,0 1.4 m;R -31,9,0 31,9,0 1.4 m;R -23,-22,0 -23,29,0 1.3 m;R 23,-22,0 23,29,0 1.3 m;B -23,26,-20 13,7,8 a;B 0,26,-20 13,7,8 a;B 23,26,-20 13,7,8 a
prestressed_hollowcore_slab|프리스트레스트 중공 슬래브|envelope|B8B6A5|D4CBAA|BBC8CB|.02,.49,.28|길게 이어지는 네 중공 통로와 아래 긴장 강선|B 0,9,0 80,5,58 a;B 0,-9,0 80,5,58 a;B 0,0,-27 80,14,4 a;B 0,0,-13 80,14,4 a;B 0,0,1 80,14,4 a;B 0,0,15 80,14,4 a;B 0,0,28 80,14,3 a;R -43,-7,-20 43,-7,-20 1 m;R -43,-7,-6 43,-7,-6 1 m;R -43,-7,8 43,-7,8 1 m;R -43,-7,22 43,-7,22 1 m
reinforcing_bar_cage|철근 보강 골조|envelope|A1714D|6E9197|A6B6BE|-.17,.43,-.28|길이 방향 철근을 둘러싼 여러 닫힌 띠철근과 결속부|R -16,-40,-16 -16,40,-16 1.9 a;R 16,-40,-16 16,40,-16 1.9 a;R -16,-40,16 -16,40,16 1.9 a;R 16,-40,16 16,40,16 1.9 a;T -18,-31,-18/18,-31,-18/18,-31,18/-18,-31,18/-18,-31,-18 1.3 m;T -18,-12,-18/18,-12,-18/18,-12,18/-18,-12,18/-18,-12,-18 1.3 m;T -18,8,-18/18,8,-18/18,8,18/-18,8,18/-18,8,-18 1.3 m;T -18,28,-18/18,28,-18/18,28,18/-18,28,18/-18,28,-18 1.3 m;R 16,28,16 23,32,19 .7 s
structural_steel_i_beam|구조용 강재 I형 보|envelope|5B8096|C7A064|BDCBD0|-.16,.47,.26|두 넓은 플랜지를 얇은 웨브로 연결한 압연 단면|B 0,20,0 41,5,77 a;B 0,-20,0 41,5,77 a;B 0,0,0 5,36,77 a;B 0,0,-22 34,32,3 s;R -16,23,-34 -16,23,34 .7 m;R 16,23,-34 16,23,34 .7 m;R -16,-23,-34 -16,-23,34 .7 m
light_gauge_steel_stud|경량 철골 스터드|envelope|80A2A5|DEC48C|C4CFD0|-.15,.39,-.26|열린 C형 얇은 판과 양쪽으로 말린 립·관통 설비 공간|B -13,0,0 3,83,32 m;B 0,0,-15 26,83,3 a;B 0,0,15 26,83,3 a;B 12,0,-11 3,83,8 s;B 12,0,11 3,83,8 s;B -14,13,0 2,14,16 d;B -14,-16,0 2,14,16 d
standing_seam_roof|돌출 이음 금속 지붕|envelope|3F8B91|BBD2CB|C1CDCE|.04,.53,.24|넓은 금속 면 사이 높게 접힌 이음과 끝의 겹침|B 0,-3,0 80,2,60 a;B -26,3,0 3,12,60 s;B 0,3,0 3,12,60 s;B 26,3,0 3,12,60 s;B -24,9,0 6,2,60 m;B 2,9,0 6,2,60 m;B 28,9,0 6,2,60 m;B 0,-7,-27 80,5,5 s
clay_pantile|S형 점토 기와|envelope|BF6947|D9A06C|BFC6C5|.02,.52,-.26|오목·볼록 곡면이 연결된 물결 단면과 걸림턱|F -32,-7,-28/-24,-3,-28/-16,6,-28/-8,10,-28/0,7,-28/8,-2,-28/16,-8,-28/24,-9,-28/32,-4,-28/32,-4,28/24,-9,28/16,-8,28/8,-2,28/0,7,28/-8,10,28/-16,6,28/-24,-3,28/-32,-7,28 a;T -32,-7,-28/-24,-3,-28/-16,6,-28/-8,10,-28/0,7,-28/8,-2,-28/16,-8,-28/24,-9,-28/32,-4,-28 2.4 s;B -10,10,-25 14,5,5 s
bituminous_shingle_strip|아스팔트 슁글|envelope|805E6A|C69A78|B6C1C7|.03,.51,.27|낟알 표면을 입힌 얇은 시트의 갈라진 겹침 탭|B 0,1,-11 77,3,33 a;B -27,-1,18 23,3,29 s;B 0,-1,18 23,3,29 a;B 27,-1,18 23,3,29 s;E -25,4,-16 2,1,2 t;E -9,4,-5 2,1,2 w;E 14,4,-19 2,1,2 t;E 30,4,-8 2,1,2 w;E -28,2,16 2,1,2 t;E -4,2,28 2,1,2 t;E 21,2,14 2,1,2 t
glass_masonry_block|유리 블록|envelope|77B9B5|B9DCD1|BDCED0|.04,.39,-.24|두 반쪽을 붙인 두꺼운 유리 테두리와 가운데 오목한 면|B 0,0,-10 49,49,4 a;B 0,0,10 49,49,4 s;B -23,0,0 5,49,20 a;B 23,0,0 5,49,20 a;B 0,-23,0 42,5,20 a;B 0,23,0 42,5,20 a;B 0,0,0 50,50,1 m;B 0,0,13 35,35,1 s;R -17,-18,14 17,18,14 .8 w;R -17,18,14 17,-18,14 .8 w
channel_glass_profile|U형 채널 유리|envelope|82B5C5|B7D8D2|C1D0D0|-.16,.43,.26|길게 뻗는 U형 유리의 두 깊은 리턴 플랜지|B 0,0,-10 38,82,4 a;B -17,0,0 4,82,22 s;B 17,0,0 4,82,22 s;R -10,-38,-7 -10,38,-7 .5 w;R 0,-38,-7 0,38,-7 .5 w;R 10,-38,-7 10,38,-7 .5 w
multiwall_polycarbonate|중공 폴리카보네이트 판|envelope|D3B967|80A9A2|B9C8CA|.03,.50,-.26|두 얇은 외피 사이에 이어지는 세로 리브와 열린 단면|B 0,-7,0 75,2,60 a;B 0,7,0 75,2,60 s;B -36,0,0 2,12,60 a;B -24,0,0 2,12,60 a;B -12,0,0 2,12,60 a;B 0,0,0 2,12,60 a;B 12,0,0 2,12,60 a;B 24,0,0 2,12,60 a;B 36,0,0 2,12,60 a;B 0,-1,0 73,1,60 s
aluminium_honeycomb_panel|알루미늄 허니컴 패널|envelope|A8BDC4|D3B66C|C2CDD1|.02,.50,.26|벗겨진 표면판 아래 실제 육각 셀로 이루어진 경량 심재|B 0,-7,0 78,2,56 m;HONEYCOMB 5 4 7 0 7 1 s;B -20,8,0 33,2,56 a;B -3,15,0 5,15,56 a;B 7,22,0 19,2,56 a
tensile_membrane_canopy|인장 막 지붕|envelope|EEE1B7|688F9A|BDC9CC|.03,.43,-.25|서로 다른 높이의 네 모서리를 당긴 안장 곡면|F -34,29,-26/-17,9,-13/0,3,0/17,9,13/34,29,26/17,9,13/0,3,0/-17,9,-13 w;F -34,29,-26/-17,9,-13/0,-4,-26/17,9,-13/34,29,26/17,9,13/0,-4,26/-17,9,13 w;R -34,-29,-26 -34,29,-26 1.5 m;R 34,-29,26 34,29,26 1.5 m;R 34,-29,-26 34,5,-26 1.5 m;R -34,-29,26 -34,5,26 1.5 m;R -34,29,-26 34,5,-26 .6 s;R -34,5,26 34,29,26 .6 s
rainscreen_anchor_bracket|통기 외벽 앵커 브래킷|envelope|B46D52|D8B479|BAC7CB|.04,.46,.27|직각 금속 브래킷·열교 차단 패드와 수직 레일 접속부|B -18,0,0 5,61,42 a;B 0,-12,0 40,5,42 a;P -18 4 -15,-10/18,-10/-15,26 s;P 18 4 -15,-10/18,-10/-15,26 s;B -23,0,0 5,57,38 t;B 22,7,0 6,75,19 m;B 30,7,0 14,75,4 m;R -27,20,0 -13,20,0 3 m;R -27,-19,0 -13,-19,0 3 m;R 17,-7,0 31,-7,0 3 m
curtainwall_mullion_section|커튼월 멀리언 단면|envelope|466C7E|82B2B8|BDCBD0|-.15,.41,-.26|속이 빈 알루미늄 압출재와 단열 브리지·분리된 압착 캡|B -15,0,-10 4,76,26 m;B 15,0,-10 4,76,26 m;B 0,0,-21 27,76,4 a;B 0,0,1 27,76,4 a;B -8,0,12 4,76,15 d;B 8,0,12 4,76,15 d;B 0,0,23 42,76,4 a;B 0,0,30 47,76,3 s;B -30,0,18 20,70,3 b;B 30,0,18 20,70,3 b
external_louver_bank|외벽 루버 모듈|envelope|BC9A56|427F87|BAC8CC|.02,.45,.24|열린 직사각 프레임 안으로 기울여 배치한 넓은 차양 날개|B -34,0,0 4,73,30 a;B 34,0,0 4,73,30 a;B 0,-35,0 64,4,30 a;B 0,35,0 64,4,30 a;P 0 62 -12,-28/12,-18/12,-15/-12,-25 s;P 0 62 -12,-8/12,2/12,5/-12,-5 s;P 0 62 -12,12/12,22/12,25/-12,15 s
expanded_metal_mesh|익스팬디드 메탈 망|envelope|679E8A|C9B079|BBC9C9|.02,.45,-.24|늘여 벌린 판의 연속 마름모 구멍과 결절|T -36,-30,0/-24,-15,2/-12,-30,0/0,-15,2/12,-30,0/24,-15,2/36,-30,0 1.6 a;T -36,0,0/-24,-15,2/-12,0,0/0,-15,2/12,0,0/24,-15,2/36,0,0 1.6 a;T -36,0,0/-24,15,2/-12,0,0/0,15,2/12,0,0/24,15,2/36,0,0 1.6 a;T -36,30,0/-24,15,2/-12,30,0/0,15,2/12,30,0/24,15,2/36,30,0 1.6 a;R -36,-30,0 -36,30,0 1 a;R 36,-30,0 36,30,0 1 a
gabion_basket|돌망태 옹벽 바스켓|envelope|9AA493|BC9A6C|899FA7|.02,.43,.26|철망 바구니 안 크기가 다른 모난 석재와 철선 결속|B 0,-21,0 72,3,45 s;E -23,-6,-9 13,12,11 a;E 1,-5,-10 15,14,12 s;E 24,-7,-8 12,12,11 a;E -22,-4,12 13,15,10 s;E 3,-3,12 14,13,11 a;E 25,-2,13 10,15,9 s;E -10,13,0 15,9,15 a;E 16,14,0 12,8,14 s;T -36,-21,-23/36,-21,-23/36,23,-23/-36,23,-23/-36,-21,-23 1 m;T -36,-21,23/36,-21,23/36,23,23/-36,23,23/-36,-21,23 1 m;R -36,23,-23 -36,23,23 1 m;R 36,23,-23 36,23,23 1 m;GRID 0,24,0 9 6 8 .6 m;R -24,-21,24 -24,23,24 .6 m;R -8,-21,24 -8,23,24 .6 m;R 8,-21,24 8,23,24 .6 m;R 24,-21,24 24,23,24 .6 m;R -36,0,24 36,0,24 .6 m
geocell_confinement|지오셀 토사 구속재|envelope|9B7851|BDAA77|ADBDC3|.03,.50,-.23|서로 접합한 벌집 셀의 높은 벽과 비어 있는 내부|HONEYCOMB 4 3 10 0 18 1 a;B -13,-10,-16 14,2,13 s;B 19,-10,0 14,2,13 s;E -11,-7,-14 4,3,3 t;E 20,-7,0 3,3,4 t
raised_floor_pedestal|이중 바닥 받침대|envelope|5F899E|D7B774|BCC9CF|-.16,.38,.24|넓은 사각 바닥판·나사 높이 조절축과 네 갈래 상판|B 0,-32,0 55,5,55 m;PIPE 0,-15,0 y 29 9 5 a;R 0,-14,0 0,29,0 4 m;HELIX 0,-9,0 4.8 4.2 8 .7 s;B 0,31,0 47,5,47 m;B 0,36,0 3,6,47 a;B 0,36,0 47,6,3 a;POLYTUBE 0,10,0 6 6 10 4 s
laminated_seismic_isolator|적층 고무 면진 받침|envelope|3E5861|BC9E65|BFCCD0|.03,.43,-.25|여러 고무층과 얇은 강판의 교대 적층·상하 볼트 플레이트|B 0,-27,0 68,6,58 m;B 0,27,0 68,6,58 m;C 0,-18,0 25 6 a;C 0,-11,0 25 2 m;C 0,-6,0 25 6 a;C 0,1,0 25 2 m;C 0,6,0 25 6 a;C 0,13,0 25 2 m;C 0,18,0 25 6 a;R -25,-35,-21 -25,-25,-21 2 s;R 25,-35,21 25,-25,21 2 s;R -25,25,21 -25,35,21 2 s;R 25,25,-21 25,35,-21 2 s
finger_expansion_joint|핑거형 신축 이음|envelope|9B8F63|4E8A98|BDCDD0|.03,.51,.27|서로 엇갈린 강재 손가락과 아래 배수 홈|B -29,0,0 24,7,61 a;B 29,0,0 24,7,61 s;B -7,0,-24 23,7,8 a;B -7,0,0 23,7,8 a;B -7,0,24 23,7,8 a;B 7,0,-12 23,7,8 s;B 7,0,12 23,7,8 s;T -18,-6,-29/-14,-19,-29/14,-19,-29/18,-6,-29 2 d;T -18,-6,29/-14,-19,29/14,-19,29/18,-6,29 2 d;B 0,-20,0 28,3,58 d
firestop_pipe_collar|관통부 방화 칼라|envelope|A14F4C|D9B47B|BFCBCD|.04,.44,-.26|관 둘레 팽창재와 금속 밴드·벽에 고정하는 여러 탭|PIPE 0,4,0 y 66 13 10 s;PIPE 0,-10,0 y 19 22 17 d;PIPE 0,-10,0 y 20 25 22 m;B -29,-17,0 13,3,12 m;B 29,-17,0 13,3,12 m;B 0,-17,-29 12,3,13 m;B 0,-17,29 12,3,13 m;R -31,-19,0 -31,-8,0 2 a;R 31,-19,0 31,-8,0 2 a;R 0,-19,-31 0,-8,-31 2 a;R 0,-19,31 0,-8,31 2 a
roof_drain_strainer|지붕 배수구 스트레이너|envelope|647F89|D2B374|BDCDD0|.02,.46,.27|돔형 거름망·넓은 방수 플랜지와 아래 배수관|C 0,-10,0 35 4 m;PIPE 0,-28,0 y 34 10 7 a;O 0,-5,0 25 2 s xz;T -24,-4,0/-19,10,0/-9,23,0/0,27,0/9,23,0/19,10,0/24,-4,0 1.6 m;T 0,-4,-24/0,10,-19/0,23,-9/0,27,0/0,23,9/0,10,19/0,-4,24 1.6 m;T -17,-4,-17/-13,10,-13/-6,23,-6/0,27,0/6,23,6/13,10,13/17,-4,17 1.6 m;O 0,11,0 17 1 m xz
gutter_downspout_elbow|빗물 홈통과 선홈통|envelope|598E7D|C9AB6D|B7C7CA|-.08,.42,-.26|길고 열린 반원 홈통·깔때기와 굽은 수직 배수관|B 0,22,-9 82,4,4 a;B 0,22,9 82,4,4 a;B 0,15,0 82,3,18 a;B -39,20,0 3,10,18 s;B 39,20,0 3,10,18 s;L 21,6,0 5,-8/13,8/13,11/5,-5/5,-8 m;T 21,-3,0/21,-14,0/30,-22,0/30,-43,0 5 a;O 30,-32,0 6 1.3 s xz;B 30,-32,-8 17,4,4 m
roof_snow_guard|지붕 눈 미끄럼 방지대|envelope|9A7054|D1B578|BCC9CC|.02,.46,.25|경사 지붕에 고정하는 받침판과 삼각 지지·횡방향 봉|B -22,-17,0 17,4,52 a;B 22,-17,0 17,4,52 a;P -22 5 -22,-15/20,-15/2,18 s;P 22 5 -22,-15/20,-15/2,18 s;R -40,18,2 40,18,2 3 m;R -40,4,11 40,4,11 3 m;B -22,-14,-17 7,5,7 m;B 22,-14,-17 7,5,7 m
terrazzo_floor_tile|테라초 바닥 타일|envelope|A98E9C|D1C6A1|A7BFC4|.02,.51,-.24|서로 다른 크기·각도의 골재 조각이 박힌 연마판 단면|B 0,-4,0 74,9,59 a;P 2 1 -25,-17/-14,-18/-19,-5 s;P 2 1 -4,-22/9,-18/5,-7 w;P 2 1 20,-16/30,-13/25,-4 t;P 2 1 -29,6/-18,2/-12,13/-25,18 w;P 2 1 -5,5/7,1/14,12/0,18 s;P 2 1 22,13/33,7/29,23 w;E -31,2,-3 2,1,2 t;E 15,2,-3 3,1,2 t;E -9,2,23 2,1,2 d
cross_laminated_timber_panel|직교 집성 목재 패널|envelope|CDA16A|9B6849|B9C6C9|.02,.51,.27|결 방향이 층마다 직각으로 바뀌는 다섯 목재층의 절개|B 0,-12,0 76,5,55 a;B 0,-6,0 76,5,55 s;B 0,0,0 76,5,55 a;B 0,6,0 76,5,55 s;B 0,12,0 76,5,55 a;R -32,15,-26 -32,15,26 .5 t;R -15,15,-26 -15,15,26 .5 t;R 3,15,-26 3,15,26 .5 t;R 22,15,-26 22,15,26 .5 t;R -37,-6,-18 37,-6,-18 .5 t;R -37,-6,0 37,-6,0 .5 t;R -37,-6,18 37,-6,18 .5 t
rammed_earth_wall_section|다짐 흙벽 단면|envelope|B99C68|965F47|BAC7C6|.03,.40,-.26|다져 올린 흙의 수평 층과 들쭉날쭉한 윗면·거푸집 구멍|B 0,-27,0 69,9,28 s;B 0,-17,0 69,10,28 a;B 0,-6,0 69,10,28 t;B 0,5,0 69,10,28 a;B 0,16,0 69,10,28 s;B -23,24,0 22,7,28 a;B 1,26,0 25,11,28 a;B 24,23,0 20,5,28 a;E -22,-12,15 3,3,1 d;E 22,-12,15 3,3,1 d;E -22,12,15 3,3,1 d;E 22,12,15 3,3,1 d
'''
DATA={}
for row in ROWS.strip().splitlines():
    k,n,t,a,s,m,p,feature,recipe=row.split('|')
    if k in DATA:raise ValueError(k)
    DATA[k]=(n,t,a,s,m,tuple(map(float,p.split(','))),feature,recipe)
SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b10_'+k,'#'+v[2],1,1,32,40,v[6]) for k,v in DATA.items()})
COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
SUBJECT_THEMES=MappingProxyType({k:'envelope' for k in DATA})
EVENT_KINDS={}
SOURCE_INFO={k:{'kind':'authored_structural_interpretation','note':'단면과 조립을 알아보기 위한 창작 픽셀 모형입니다. 치수·성능을 보증하는 설계 도면이 아닙니다.'} for k in DATA}
SOURCE_INFO['hollow_clay_block']['references']=['https://www.gobrick.com/media/file/41-hollow-brick-masonry.pdf']
SOURCE_INFO['channel_glass_profile']['references']=['https://www.pilkington.com/en/gbl/architectural-and-technical-glass/product-categories/glass-systems/pilkington-profilit']
SOURCE_INFO['cross_laminated_timber_panel']['references']=['https://research.fs.usda.gov/fpl/wood-handbook']
def geometry(spec,color,base_parts=None):
    n,t,a,s,m,pose,feature,recipe=DATA[spec.key];b=_Builder(_linear(a))
    b.colors.update(a=_linear(a),s=_linear(s),m=_linear(m),d=_linear('293138'),w=_linear('E7E2CB'),r=_linear('BD624C'),g=_linear('D3AF67'),b=_linear('7FB5BD'),v=_linear('779F8A'),t=_linear('795744'))
    for command in recipe.split(';'):
        command=command.strip()
        if command.startswith('HONEYCOMB '):
            args=command.split();args.pop(4);command=' '.join(args)
        if spec.key=='tensile_membrane_canopy' and command.startswith('F '):continue
        if spec.key=='clay_pantile' and command.startswith(('F ','T ')):continue
        if spec.key=='terrazzo_floor_tile' and command.startswith('P '):
            args=command.split();points=[tuple(map(float,p.split(','))) for p in args[3].split('/')]
            _face(b,[(x,2.1,z) for x,z in points],args[4]);continue
        _command(b,command)
    if spec.key=='tensile_membrane_canopy':
        xs=np.linspace(-34,34,13);zs=np.linspace(-26,26,13)
        point=lambda x,z:(x,17+12*x*z/(34*26),z)
        for x,u in zip(xs,xs[1:]):
            for z,v in zip(zs,zs[1:]):_face(b,[point(x,z),point(u,z),point(u,v),point(x,v)],'w')
        for edge in [[point(x,-26) for x in xs],[point(x,26) for x in xs],[point(-34,z) for z in zs],[point(34,z) for z in zs]]:b.add(b.tube(edge,.6,False,8),c='s')
    if spec.key=='clay_pantile':
        xs=np.linspace(-32,32,33);ys=lambda x:9*math.sin((x+24)*math.tau/64)
        for x,u in zip(xs,xs[1:]):
            _face(b,[(x,ys(x),-28),(u,ys(u),-28),(u,ys(u),28),(x,ys(x),28)],'a')
            _face(b,[(x,ys(x)-3,-28),(x,ys(x)-3,28),(u,ys(u)-3,28),(u,ys(u)-3,-28)],'s')
            for z in (-28,28):_face(b,[(x,ys(x),z),(x,ys(x)-3,z),(u,ys(u)-3,z),(u,ys(u),z)],'s')
    _pose(b,0,*pose)
    return [(mesh,c,.74 if tuple(c)==b.colors['m'] else .02,.26 if tuple(c)==b.colors['m'] else .67) for mesh,c,_,__ in b.parts]
