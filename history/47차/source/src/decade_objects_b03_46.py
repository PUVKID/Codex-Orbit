"""Four functional monthly collections of newly authored real objects.

Recipes name dimensional parts of identifiable real structures. Existing subjects
are not re-registered; primitive assembly utilities are shared with batch b02.
"""
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_objects_b02_46 import _Builder

TOPICS={
'landmarks':('세계의 실존 건축과 기념물','고유한 실루엣과 구조로 구분되는 실존 건축물과 기념물.'),
'weaving':('실과 직물을 만드는 장치','섬유 정리·방적·정경·직조·편직·직물 제작의 실제 장치와 도구.'),
'printshop':('인쇄소의 기계와 도구','활판·판화·스크린인쇄·제판·후가공·제책에 쓰는 실제 기계와 도구.'),
'agriculture':('농업의 파종과 수확·가공 장치','경운·파종·수확·곡물 가공·축산·양봉에 쓰는 실제 농업 장비.')}
_DATA=r'''
landmarks|eiffel_tower|에펠탑|R -20 -29 -13 -5 17 -4 1.5 m;R 20 -29 -13 5 17 -4 1.5 m;R -20 -29 13 -5 17 4 1.5 m;R 20 -29 13 5 17 4 1.5 m;B 0 -9 0 27 3 19 m;B 0 14 0 13 3 11 m;R 0 15 0 0 40 0 2 m;B 0 -23 0 37 2 25 m
landmarks|statue_of_liberty|자유의여신상|B 0 -26 0 23 11 19 w;B 0 -18 0 17 9 15 w;L 0 0 0 0,-15/10,-15/6,13/0,13 a;E 0 20 0 5 7 5 a;R -5 9 0 -15 32 0 2 a;C -16 35 0 2 8 g;B 7 4 5 9 15 2 a;R 4 11 0 11 0 5 2 a
landmarks|leaning_tower_of_pisa|피사의사탑|C 0 -25 0 17 4 w;C 0 -3 0 12 43 w;C 0 23 0 9 9 w;O 0 -18 0 13 1 w xz;O 0 -10 0 13 1 w xz;O 0 -2 0 13 1 w xz;O 0 6 0 13 1 w xz;O 0 14 0 13 1 w xz
landmarks|colosseum|콜로세움|L 0 0 0 0,-19/27,-19/27,17/23,17/23,-16/0,-16 w;B 18 12 0 21 16 40 d;O 0 -8 0 27 0.8 t xz;O 0 4 0 27 0.8 t xz
landmarks|parthenon|파르테논신전|B 0 -23 0 51 4 33 w;B 0 12 0 47 4 29 w;P -25,14/0,27/25,14 33 w;G -20 -5 -13 8 1 5.7 0 2 32 2 w;G -20 -5 13 8 1 5.7 0 2 32 2 w
landmarks|pantheon_rome|로마판테온|C 0 -4 -4 23 31 w;E 0 12 -4 23 12 23 w;C 0 25 -4 3 1 d;B 0 -7 23 41 27 4 w;P -23,8/0,20/23,8 13 w;G -17 -7 29 6 1 7 0 2 26 2 w
landmarks|hagia_sophia|하기아소피아|B 0 -12 0 37 25 29 w;E 0 7 0 15 13 15 t;E -19 -1 0 10 10 12 t;E 19 -1 0 10 10 12 t;C -25 4 -18 2 57 w;C 25 4 -18 2 57 w;C -25 4 18 2 57 w;C 25 4 18 2 57 w
landmarks|sagrada_familia|사그라다파밀리아|B 0 -15 0 35 19 27 t;L -15 0 8 0,-5/4,-5/3,27/0,35 t;L -5 0 8 0,-5/4,-5/3,35/0,43 t;L 5 0 8 0,-5/4,-5/3,35/0,43 t;L 15 0 8 0,-5/4,-5/3,27/0,35 t;L 0 0 -7 0,-8/7,-8/3,40/0,49 w;B 0 -12 15 7 15 1 d
landmarks|sydney_opera_house|시드니오페라하우스|B 0 -19 0 55 7 35 t;E -16 -2 -8 7 19 13 w;E 0 6 -6 10 27 16 w;E 16 0 -5 8 21 13 w;E -10 -5 12 7 16 11 w;E 8 -1 12 8 20 12 w;B 0 -17 20 49 3 8 w
landmarks|burj_khalifa|부르즈할리파|B 0 -13 0 22 29 20 m;B 0 9 0 15 21 14 m;B 1 25 0 10 15 9 m;B 2 37 0 5 11 5 m;R 2 42 0 2 55 0 0.7 m;B -13 -19 0 11 17 13 m;B 10 -16 5 9 23 11 m
landmarks|taipei_101|타이베이101|B 0 -25 0 23 11 23 a;B 0 -15 0 17 11 17 a;B 0 -3 0 19 10 19 a;B 0 8 0 18 10 18 a;B 0 19 0 17 10 17 a;B 0 30 0 15 10 15 a;C 0 40 0 3 9 m;R 0 44 0 0 53 0 0.6 m
landmarks|petronas_towers|페트로나스트윈타워|C -12 -4 0 8 49 m;C 12 -4 0 8 49 m;L -12 0 0 0,21/7,21/4,31/0,39 m;L 12 0 0 0,21/7,21/4,31/0,39 m;B 0 2 0 25 4 5 m;R -12 -3 0 0 1 0 0.8 m;R 12 -3 0 0 1 0 0.8 m
landmarks|marina_bay_sands|마리나베이샌즈|B -21 -2 0 9 49 17 m;B 0 -2 0 9 49 17 m;B 21 -2 0 9 49 17 m;E 0 25 0 36 4 13 t;B 0 28 0 57 1 13 v
landmarks|cn_tower|CN타워|L 0 0 0 0,-30/7,-30/3,12/0,12 w;C 0 16 0 12 7 m;L 0 0 0 0,20/10,20/4,25/0,25 w;R 0 25 0 0 48 0 1 m
landmarks|space_needle|스페이스니들|R -12 -30 -7 -3 13 -2 1.3 w;R 12 -30 -7 3 13 -2 1.3 w;R 0 -30 12 0 13 3 1.3 w;L 0 0 0 0,12/17,17/15,21/0,26 w;C 0 17 0 16 3 v;R 0 25 0 0 36 0 0.6 m
landmarks|gateway_arch|게이트웨이아치|R -26 -30 0 -20 10 0 2 m;R -20 10 0 -11 29 0 1.8 m;R -11 29 0 0 35 0 1.5 m;R 0 35 0 11 29 0 1.5 m;R 11 29 0 20 10 0 1.8 m;R 20 10 0 26 -30 0 2 m
landmarks|atomium|아토미움|E 0 0 0 7 7 7 m;E -17 -17 -11 7 7 7 m;E 17 -17 -11 7 7 7 m;E -17 17 -11 7 7 7 m;E 17 17 -11 7 7 7 m;E -17 -17 11 7 7 7 m;E 17 -17 11 7 7 7 m;E -17 17 11 7 7 7 m;E 17 17 11 7 7 7 m
landmarks|lotus_temple|로터스사원|C 0 -20 0 25 3 w;E 0 2 -10 8 23 7 w;E -12 -3 -4 8 20 8 w;E 12 -3 -4 8 20 8 w;E -17 -9 9 9 13 10 w;E 17 -9 9 9 13 10 w;E 0 -5 13 11 18 7 w
landmarks|fallingwater|낙수장|B -8 -5 -4 19 39 13 t;B 4 -15 7 51 4 25 w;B -5 -1 0 47 4 26 w;B 4 14 -5 41 4 25 w;B 1 -8 3 33 10 19 v;B 0 7 -3 31 10 19 v;B 0 -25 0 61 4 39 t
landmarks|villa_savoye|빌라사보아|B 0 2 0 47 19 35 w;B 0 2 19 39 5 1 d;B 0 15 0 49 3 37 w;G -18 -16 -12 4 1 12 0 2 23 2 w;G -18 -16 12 4 1 12 0 2 23 2 w;B 7 23 -6 19 13 13 w
landmarks|guggenheim_new_york|뉴욕구겐하임미술관|L 0 0 0 0,-24/12,-24/24,18/24,22/0,22 w;C 0 24 0 22 3 w;B -21 -8 -12 12 31 25 w;O 0 -8 0 17 1 d xz;O 0 3 0 21 1 d xz;O 0 15 0 24 1 d xz
landmarks|brasilia_cathedral|브라질리아대성당|C 0 -25 0 25 3 w;E 0 -8 0 21 18 21 v;R -24 -24 0 -6 12 0 1.5 w;R -6 12 0 -14 29 0 1.5 w;R 24 -24 0 6 12 0 1.5 w;R 6 12 0 14 29 0 1.5 w;R 0 -24 -24 0 12 -6 1.5 w;R 0 12 -6 0 29 -14 1.5 w;R 0 -24 24 0 12 6 1.5 w;R 0 12 6 0 29 14 1.5 w
landmarks|notre_dame_paris|파리노트르담대성당|B 0 -10 -4 41 29 31 w;B -15 9 12 13 35 13 w;B 15 9 12 13 35 13 w;O 0 2 13 7 1 t xy;B 0 -16 13 9 15 1 d;P -18,7/0,20/18,7 29 t;R 0 12 -7 0 35 -7 1.3 m
landmarks|st_basils_cathedral|성바실리대성당|B 0 -18 0 43 15 31 r;C 0 0 0 7 29 r;E 0 21 0 9 12 9 g;C -17 -5 0 5 23 r;E -17 13 0 7 9 7 a;C 17 -5 0 5 23 r;E 17 13 0 7 9 7 b;C 0 -8 15 5 17 r;E 0 7 15 7 9 7 g
landmarks|taj_mahal|타지마할|B 0 -21 0 55 4 39 w;B 0 -6 0 29 25 25 w;E 0 16 0 12 14 12 w;R 0 29 0 0 35 0 0.6 g;B 0 -7 14 9 17 1 d;C -24 -1 -16 2 39 w;C 24 -1 -16 2 39 w;C -24 -1 16 2 39 w;C 24 -1 16 2 39 w
landmarks|angkor_wat|앙코르와트|B 0 -25 0 59 4 39 t;B 0 -18 0 43 10 31 t;B 0 -9 0 29 9 25 t;L 0 0 0 0,-5/7,-5/5,16/0,30 t;L -15 0 -10 0,-13/5,-13/4,7/0,17 t;L 15 0 -10 0,-13/5,-13/4,7/0,17 t;L -15 0 10 0,-13/5,-13/4,7/0,17 t;L 15 0 10 0,-13/5,-13/4,7/0,17 t
landmarks|borobudur|보로부두르|B 0 -25 0 57 4 47 t;B 0 -19 0 49 7 41 t;B 0 -12 0 41 7 35 t;C 0 -4 0 19 7 t;C 0 3 0 15 7 t;L 0 0 0 0,7/8,7/5,19/0,30 t
landmarks|el_castillo_chichen_itza|치첸이트사엘카스티요|B 0 -25 0 53 5 49 t;B 0 -19 0 47 6 43 t;B 0 -13 0 41 6 37 t;B 0 -7 0 35 6 31 t;B 0 -1 0 29 6 25 t;B 0 5 0 23 6 19 t;B 0 16 0 17 16 15 t;B 0 16 8 7 12 1 d;R 0 -26 25 0 9 10 3 t
landmarks|tower_bridge_london|런던타워브리지|B 0 -8 0 65 3 15 m;B -19 3 0 11 39 19 t;B 19 3 0 11 39 19 t;P -26,23/-19,35/-12,23 23 t;P 12,23/19,35/26,23 23 t;B 0 18 0 29 4 9 m;R -32 -5 0 -19 19 0 0.7 b;R 19 19 0 32 -5 0 0.7 b
landmarks|golden_gate_bridge|금문교|B 0 -10 0 75 3 13 r;R -22 -29 -8 -22 29 -8 1.5 r;R -22 -29 8 -22 29 8 1.5 r;R 22 -29 -8 22 29 -8 1.5 r;R 22 -29 8 22 29 8 1.5 r;R -22 25 -8 -22 25 8 1 r;R 22 25 -8 22 25 8 1 r
landmarks|millau_viaduct|미요대교|B 0 4 0 79 2 13 w;R -27 -31 0 -27 24 0 1.4 w;R 0 -31 0 0 24 0 1.4 w;R 27 -31 0 27 24 0 1.4 w;R -27 24 0 -39 5 0 0.4 m;R -27 24 0 -14 5 0 0.4 m;R 0 24 0 -13 5 0 0.4 m;R 0 24 0 13 5 0 0.4 m;R 27 24 0 14 5 0 0.4 m;R 27 24 0 39 5 0 0.4 m
landmarks|pont_du_gard|퐁뒤가르|B 0 -23 0 71 4 13 t;B 0 -6 0 71 3 11 t;B 0 12 0 71 3 9 t;B 0 28 0 71 3 7 t;G -32 -15 0 6 1 13 0 4 17 11 t;G -32 3 0 8 1 9 0 3 17 9 t;G -33 20 0 12 1 6 0 2 15 7 t
weaving|drop_spindle|방추|R 0 -30 0 0 30 0 0.8 t;C 0 -11 0 9 4 t;R 0 30 0 5 32 0 0.5 m;C 0 -3 0 4 13 w
weaving|spinning_wheel|방적물레|O -9 2 0 19 1.5 t xy;R -27 2 0 9 2 0 0.8 t;R -9 -16 0 -9 20 0 0.8 t;B 5 -24 0 43 4 19 t;R -9 -20 0 -9 2 0 1.3 t;R 18 -22 0 18 14 0 1.3 t;R 8 13 0 28 13 0 1 t;E 18 13 0 6 4 4 w;B 1 -21 8 17 2 8 t
weaving|distaff|디스타프섬유지지대|R 0 -32 0 0 31 0 1.2 t;E 0 18 0 7 16 6 w;R -5 4 3 5 29 3 0.5 r;R 5 4 3 -5 29 3 0.5 r
weaving|hand_carders|양모핸드카더|B -11 4 0 17 3 21 t;B 11 -4 0 17 3 21 t;R -11 4 11 -11 4 28 1.5 t;R 11 -4 -11 11 -4 -28 1.5 t;G -17 6 0 5 1 3 0 0.5 4 17 m;G 5 -2 0 5 1 3 0 0.5 4 17 m
weaving|drum_carder|드럼카더|B 0 -17 0 39 4 27 t;E -5 -3 0 14 14 12 m;E 16 -7 0 6 6 12 m;R -5 -3 -15 -5 -3 18 1.5 m;R -5 -3 18 7 -3 18 1.2 m;R 7 -3 18 7 -12 18 1.2 t;B 24 -11 0 13 2 23 t
weaving|wool_combs|양모정련빗|B -9 -5 0 16 5 5 t;R -9 -7 0 -9 -28 0 1.7 t;G -16 5 0 8 1 2 0 0.4 19 0.4 m;B 10 5 -4 16 5 5 t;R 10 2 -4 10 -20 -4 1.7 t;G 3 15 -4 8 1 2 0 0.4 19 0.4 m
weaving|cotton_gin|조면기|B 0 -17 0 35 5 25 t;B -17 0 0 3 29 25 t;B 17 0 0 3 29 25 t;E 0 3 0 13 11 11 m;B 0 14 -5 29 9 17 t;R 17 3 0 26 3 0 1 m;R 26 3 0 26 -11 0 1 t;B 0 -8 15 27 2 13 t
weaving|flax_break|아마쇄기|B 0 -7 0 47 5 17 t;R -19 -9 -6 -19 -26 -6 1.5 t;R 19 -9 6 19 -26 6 1.5 t;B 0 7 -5 47 4 3 t;B 0 7 5 47 4 3 t;R -23 -5 0 23 21 0 2 t;B 23 23 0 7 4 9 t
weaving|scutching_board|아마타면판|B 0 -3 0 21 47 5 t;B 0 -27 0 29 3 19 t;B 0 22 0 21 3 7 t;B 18 3 0 7 27 2 t;B 18 23 0 4 13 4 t
weaving|flax_hackle|아마빗|B 0 -9 0 29 5 25 t;G -10 4 0 6 1 4 0 0.5 23 21 m;B -21 -9 0 13 5 5 t;B 21 -9 0 13 5 5 t
weaving|niddy_noddy|타래틀|R 0 -24 0 0 24 0 1.4 t;R -18 24 0 18 24 0 1.3 t;R 0 -24 -18 0 -24 18 1.3 t;R -17 24 0 0 -24 17 0.6 w;R 17 24 0 0 -24 -17 0.6 w
weaving|yarn_swift|실타래우산감개|R 0 -28 0 0 27 0 1.2 t;C 0 -28 0 9 3 t;R 0 -5 0 -24 10 0 0.8 t;R 0 -5 0 24 10 0 0.8 t;R 0 -5 0 0 10 -24 0.8 t;R 0 -5 0 0 10 24 0.8 t;R -24 10 0 0 23 0 0.8 t;R 24 10 0 0 23 0 0.8 t;R 0 10 -24 0 23 0 0.8 t;R 0 10 24 0 23 0 0.8 t
weaving|yarn_ball_winder|실뭉치감개|B 0 -17 0 23 4 19 m;R -8 -15 0 -8 9 0 1.3 m;C -8 14 0 3 15 w;R 2 -13 0 18 17 0 0.8 m;O 18 20 0 4 0.7 m xy;R -8 -4 0 8 -4 0 1 m;R 8 -4 0 8 -14 0 1 t
weaving|warping_mill|정경릴|R 0 -28 0 0 29 0 1.5 t;R -19 -22 0 19 -22 0 1 t;R 0 -22 -19 0 -22 19 1 t;R -19 22 0 19 22 0 1 t;R 0 22 -19 0 22 19 1 t;R -19 -22 0 -19 22 0 1 t;R 19 -22 0 19 22 0 1 t;R 0 -22 -19 0 22 -19 1 t;R 0 -22 19 0 22 19 1 t
weaving|warping_board|정경판|B -21 0 0 3 43 5 t;B 21 0 0 3 43 5 t;B 0 -21 0 45 3 5 t;B 0 21 0 45 3 5 t;G -17 -17 5 5 2 8 34 2 2 9 t;R -17 -17 9 15 17 9 0.5 w;R 15 17 9 -9 -17 9 0.5 w
weaving|loom_shuttle|직조용북|E 0 0 0 27 5 6 t;B 0 3 0 31 1 6 d;R -13 3 0 13 3 0 0.6 m;E 0 3 0 11 2 2 w
weaving|loom_reed|직조바디|B 0 -13 0 43 3 4 t;B 0 13 0 43 3 4 t;G -20 0 0 41 1 1 0 0.25 23 1 m
weaving|heddle_frame|잉아틀|B -21 0 0 3 35 4 t;B 21 0 0 3 35 4 t;B 0 -17 0 45 3 4 t;B 0 17 0 45 3 4 t;G -18 0 0 13 1 3 0 0.3 29 0.5 m;O 0 0 0 2 0.3 m xy
weaving|reed_hook|바디통과바늘|B 0 -18 0 6 19 4 t;R 0 -7 0 0 19 0 0.6 m;R 0 19 0 5 24 0 0.6 m;R 5 24 0 8 19 0 0.6 m
weaving|warping_paddle|정경패들|B 0 9 0 19 29 2 t;B 0 -17 0 6 25 4 t;G -6 10 2 5 1 3 0 1 19 0.4 d
weaving|tablet_weaving_card|카드직조판|B 0 0 0 25 25 1 t;E -8 -8 1 1.5 1.5 0.5 d;E -8 8 1 1.5 1.5 0.5 d;E 8 -8 1 1.5 1.5 0.5 d;E 8 8 1 1.5 1.5 0.5 d;R -8 -8 1 -8 -28 1 0.5 r;R 8 -8 1 8 -28 1 0.5 b
weaving|lucet|루셋|B 0 -16 0 6 25 5 t;B -7 10 0 5 27 4 t;B 7 10 0 5 27 4 t;B 0 -3 0 17 7 4 t;O 0 -8 0 2 0.6 d xy
weaving|knitting_needles|대바늘|R -8 -27 0 -3 27 0 0.9 m;R 8 -27 0 3 27 0 0.9 m;E -8 -29 0 2 2 2 t;E 8 -29 0 2 2 2 t
weaving|crochet_hook|코바늘|R 0 -29 0 0 19 0 1 m;B 0 -10 0 4 21 3 a;E 0 23 0 2.5 4 2 m;E 2 23 1 1 2 1 d
weaving|knitting_dolly|뜨개인형|L 0 0 0 0,-21/7,-21/5,3/9,13/8,20/0,20 t;R -5 19 0 -5 27 0 0.7 m;R 5 19 0 5 27 0 0.7 m;R 0 19 -5 0 27 -5 0.7 m;R 0 19 5 0 27 5 0.7 m;R 0 -21 0 0 -31 0 1 w
weaving|circular_knitting_machine|환편기|C 0 -19 0 23 5 m;C 0 -3 0 17 27 m;O 0 12 0 21 1 m xz;C 0 13 0 11 3 d;R -21 -20 -13 -21 -29 -13 1.5 m;R 21 -20 13 21 -29 13 1.5 m;R 0 13 0 0 29 0 1 m
weaving|flatbed_knitting_machine|횡편기|B 0 -5 0 61 9 19 m;B 0 1 0 58 1 9 d;B -12 6 0 17 10 17 m;R -10 11 0 -10 24 0 1 m;R -10 24 0 3 24 0 1 m;G -27 2 5 28 1 2 0 0.3 2 5 m;R 0 -8 0 0 -25 0 1.5 m
weaving|floor_loom|발직기|B -22 -7 -14 4 43 4 t;B 22 -7 -14 4 43 4 t;B -22 -7 14 4 43 4 t;B 22 -7 14 4 43 4 t;B 0 14 0 47 4 31 t;R -20 0 0 20 0 0 2 t;B 0 -9 5 39 1 19 w;B 0 -23 15 27 2 7 t;G -16 6 0 17 1 2 0 0.2 17 0.5 w
weaving|backstrap_loom|요직기|R -21 0 -21 21 0 -21 1.5 t;R -21 0 21 21 0 21 1.5 t;B 0 0 0 35 1 37 w;R -22 2 0 22 2 0 1 t;R -20 0 21 -11 0 33 1 t;R 20 0 21 11 0 33 1 t;B 0 0 33 21 2 5 t
weaving|warp_weighted_loom|추걸이직기|R -21 -28 0 -21 28 0 1.8 t;R 21 -28 0 21 28 0 1.8 t;R -21 26 0 21 26 0 2 t;B 0 9 0 36 1 31 w;R -21 0 3 21 0 3 1 t;G -18 -16 0 10 1 4 0 3 7 3 t;G -18 -4 0 10 1 4 0 0.3 19 0.3 w
weaving|rug_tufting_gun|터프팅건|B 0 7 0 27 11 9 a;B 6 -10 0 7 25 7 d;R -13 7 0 -29 7 0 1 m;O -27 7 0 5 0.7 m yz;R -2 14 0 -2 25 0 0.7 m;O -2 27 0 3 0.6 m xy
weaving|quilting_frame|퀼팅틀|B -25 3 0 3 3 39 t;B 25 3 0 3 3 39 t;B 0 3 -19 53 3 3 t;B 0 3 19 53 3 3 t;B 0 3 0 47 0.7 33 w;R -22 1 -15 -22 -25 -15 1.5 t;R 22 1 15 22 -25 15 1.5 t
printshop|screw_printing_press|목제나사인쇄기|B 0 -27 0 43 5 29 t;B -19 1 0 5 55 9 t;B 19 1 0 5 55 9 t;B 0 27 0 43 5 11 t;R 0 29 0 0 -3 0 2 m;B 0 -5 0 31 4 23 t;B 0 -17 8 35 4 39 t;R -16 9 0 16 9 0 1.5 t
printshop|platen_printing_press|평압인쇄기|B 0 -25 0 29 4 23 m;R -11 -23 0 -6 13 0 2 m;R 11 -23 0 6 13 0 2 m;B 0 4 -7 23 25 3 m;B 0 -1 10 23 25 3 m;O 20 -1 0 15 1.5 m yz;R 0 -18 0 0 -25 14 1 m;B 0 -25 15 13 2 8 t
printshop|cylinder_printing_press|원압인쇄기|B 0 -15 0 51 7 27 m;B -22 -3 0 3 21 27 m;B 22 -3 0 3 21 27 m;E -2 7 0 13 13 14 m;B 0 -9 20 43 2 23 t;R -2 7 13 -2 7 23 1 m;R -2 7 23 9 7 23 1 m
printshop|offset_printing_press|오프셋인쇄기|B 0 -21 0 61 5 25 m;B -18 -2 0 15 35 23 w;B 0 -2 0 15 35 23 w;B 18 -2 0 15 35 23 w;E -18 7 0 6 6 13 m;E 0 7 0 6 6 13 m;E 18 7 0 6 6 13 m;B -31 -9 0 17 2 21 w;B 31 -13 0 15 2 21 w
printshop|rotary_web_press|윤전인쇄기|B -26 0 0 5 53 29 m;B 26 0 0 5 53 29 m;E 0 -15 0 10 10 17 w;E 0 7 0 8 8 17 m;E 0 24 0 6 6 17 m;B 0 -4 11 33 1 1 w;B 0 16 -10 31 1 1 w;B 0 29 0 55 3 29 m
printshop|linotype_machine|라이노타이프|B 0 -25 0 43 5 29 m;B 12 -4 -5 17 35 19 m;B -10 -9 13 25 9 19 d;B -7 22 -9 31 21 7 m;G -20 -3 17 8 3 3 3 2 1 2 w;O 22 7 0 9 1.5 m yz;B 0 8 -10 29 3 9 m
printshop|monotype_keyboard|모노타이프조판키보드|B 0 -13 0 43 11 31 m;G -17 -5 0 12 6 3 3 1.8 1 1.8 d;O 18 15 -7 9 1.3 m xy;B -7 15 -9 21 19 5 m;B 0 -1 13 35 1 2 w
printshop|type_case|활자서랍|B 0 -4 0 49 3 35 t;B -24 0 0 2 7 35 t;B 24 0 0 2 7 35 t;B 0 0 -17 49 7 2 t;B 0 0 17 49 7 2 t;G -18 0 0 7 1 6 0 1 6 31 t;G 0 0 -12 1 5 0 6 45 6 1 t
printshop|composing_stick|조판막대|B 0 -3 0 43 3 13 m;B 0 1 -6 43 7 2 m;B -21 1 0 2 7 13 m;B 9 1 0 3 7 13 m;G -16 0 0 7 1 3 0 2 4 6 m;B 9 5 0 7 2 15 m
printshop|printing_chase|활판틀|B -24 0 0 4 5 37 m;B 24 0 0 4 5 37 m;B 0 0 -17 47 5 4 m;B 0 0 17 47 5 4 m;B -2 1 0 31 3 21 d
printshop|metal_type_sort|금속활자|B 0 -7 0 15 31 15 m;B 0 10 0 13 3 13 m;B 0 13 0 2 3 11 d;B 0 13 0 11 3 2 d;B -4 13 -4 2 3 3 d;B 4 13 4 2 3 3 d
printshop|galley_tray|활자받침판|B 0 -2 0 47 3 33 m;B -23 1 0 2 5 33 m;B 23 1 0 2 5 33 m;B 0 1 -16 45 5 2 m;G -17 1 -7 12 4 3 4 2 2 3 m
printshop|printers_quoin|활판쐐기|B -10 0 0 17 5 13 m;B 10 0 0 17 5 13 m;R -16 0 0 16 0 0 1 m;B 0 4 0 4 3 5 d;R 0 7 0 0 19 0 0.8 m;R -6 19 0 6 19 0 1 m
printshop|inking_balls|잉크볼|E -11 -9 0 9 6 9 d;E 11 -9 0 9 6 9 d;R -11 -3 0 -11 17 0 2 t;R 11 -3 0 11 17 0 2 t;E -11 21 0 4 5 4 t;E 11 21 0 4 5 4 t
printshop|lithographic_stone|석판인쇄석|B 0 -5 0 43 11 31 t;B 0 1 0 39 1 27 w;O 0 2 0 8 0.4 d xz;R -14 2 -8 14 2 8 0.5 d;R -14 2 8 14 2 -8 0.5 d
printshop|etching_press|동판인쇄프레스|B 0 -14 0 39 4 43 m;B -19 0 0 4 31 23 m;B 19 0 0 4 31 23 m;E 0 4 0 7 7 21 m;E 0 -7 0 5 5 21 m;B 0 15 0 43 4 19 m;R -11 13 0 -11 25 0 1 m;R 11 13 0 11 25 0 1 m;O 26 4 0 15 1.5 m yz
printshop|etching_needle|에칭바늘|B 0 -11 0 5 29 5 t;R 0 4 0 0 29 0 0.5 m;C 0 4 0 3 4 m
printshop|mezzotint_rocker|메조틴트로커|B 0 17 0 6 19 5 t;B 0 -5 0 23 23 2 m;E 0 -17 0 12 4 1 m;G -11 -19 0 12 1 2 0 0.6 3 2 m
printshop|engraving_burin|뷰린조각도|E 0 -17 0 8 9 7 t;R 0 -9 0 0 22 0 1.2 m;P -1,20/2,27/2,20 2 m
printshop|engraving_roulette|룰렛조각도|B 0 -17 0 5 21 5 t;R 0 -5 0 0 13 0 0.8 m;O 0 19 0 6 1 m xy;E 0 19 0 5 5 0.7 m
printshop|drypoint_burnisher|드라이포인트버니셔|B 0 -13 0 5 25 5 t;R 0 0 0 0 17 0 1.1 m;E 0 22 0 3 6 1.5 m
printshop|aquatint_box|아쿼틴트상자|B 0 0 0 39 47 29 t;B 0 0 16 31 35 2 t;O 0 0 18 6 1 d xy;R 21 0 0 28 0 0 1 m;R 28 0 0 28 -11 0 1 t;B 0 -22 20 31 2 9 t
printshop|screenprinting_frame|스크린인쇄틀|B -23 0 0 4 4 35 t;B 23 0 0 4 4 35 t;B 0 0 -17 47 4 4 t;B 0 0 17 47 4 4 t;B 0 0 0 41 0.5 29 v;B 0 1 0 19 0.3 11 d
printshop|screenprinting_squeegee|스크린인쇄스퀴지|B 0 6 0 43 11 7 t;B 0 -4 0 43 11 2 d;B 0 -10 0 43 1 1 d
printshop|screenprinting_carousel|회전식스크린인쇄기|C 0 -19 0 9 4 m;R 0 -18 0 0 10 0 3 m;B -23 10 0 25 3 19 t;B 23 10 0 25 3 19 t;B 0 10 -23 19 3 25 t;B 0 10 23 19 3 25 t;R -11 5 0 11 5 0 1.5 m;R 0 5 -11 0 5 11 1.5 m;C 0 11 0 5 5 m
printshop|plate_exposure_unit|제판노광기|B 0 -9 0 43 15 31 m;B 0 -1 0 39 1 27 v;B 0 19 -15 43 39 3 m;G -15 20 -12 6 1 6 0 2 31 1 w;B 19 -5 16 3 5 1 d
printshop|paper_folding_machine|종이접지기|B 0 -13 0 37 15 27 w;B -13 5 -8 19 3 23 m;B 11 12 -4 21 3 23 m;E 0 -1 0 4 4 14 m;B 0 -11 23 27 2 19 m;B 0 -9 23 25 1 16 w
printshop|saddle_stitcher|중철제본기|B 0 -24 0 33 4 25 m;R 0 -22 0 0 3 0 3 m;P -17,0/0,12/17,0 27 m;B 0 22 -6 25 5 9 m;B -8 15 0 5 17 6 m;B 8 15 0 5 17 6 m;B 0 31 -6 17 13 11 m
printshop|perfect_binder|무선제본기|B 0 -12 0 47 19 29 w;B -10 4 0 17 15 21 m;B 13 1 0 19 9 23 m;B 13 7 0 17 3 21 d;B -10 13 0 15 5 19 m;B 2 -12 16 23 6 1 d
printshop|spiral_binding_machine|와이어제본기|B 0 -9 0 43 11 27 m;B 0 3 -7 43 13 9 w;G -19 -2 4 20 1 2 0 0.6 2 5 m;R -20 9 -7 -20 26 8 1 m;R 20 9 -7 20 26 8 1 m;R -20 26 8 20 26 8 1.5 d
printshop|foil_stamping_press|박인쇄프레스|B 0 -23 0 33 5 25 m;R -13 -20 -7 -13 18 -7 2 m;R 13 -20 -7 13 18 -7 2 m;B 0 17 -7 33 5 13 m;B 0 2 0 21 5 17 g;B 0 -15 0 29 3 23 m;R 0 19 -7 0 34 8 1.5 m;B 0 35 8 13 3 5 d
printshop|book_sewing_frame|제책재봉틀|B 0 -23 0 43 4 31 t;R -18 -20 0 -18 25 0 1.5 t;R 18 -20 0 18 25 0 1.5 t;R -18 24 0 18 24 0 1.5 t;R -12 22 0 -12 -20 0 0.5 w;R 0 22 0 0 -20 0 0.5 w;R 12 22 0 12 -20 0 0.5 w;B 0 -17 8 31 5 17 w
agriculture|mouldboard_plough|쟁기|R -25 12 0 10 1 0 2 t;R -18 15 0 -12 27 0 1.5 t;R -7 6 0 -2 -17 0 1.7 m;P -2,-19/20,-19/8,0/-3,0 4 m;R -23 9 0 -29 1 0 1.3 m
agriculture|disc_harrow|원판써레|B 0 0 0 43 4 19 m;R -18 -3 -11 18 -3 -11 1.4 m;R -18 -3 11 18 -3 11 1.4 m;G -17 -7 -11 6 1 7 0 1 13 13 m;G -17 -7 11 6 1 7 0 1 13 13 m;R 0 1 0 29 6 0 1.5 m
agriculture|row_crop_cultivator|중경제초기|B 0 5 0 51 4 7 r;R -20 3 0 -17 -17 0 1.3 m;R -7 3 0 -4 -17 0 1.3 m;R 7 3 0 10 -17 0 1.3 m;R 20 3 0 23 -17 0 1.3 m;B -17 -19 0 9 2 9 m;B -4 -19 0 9 2 9 m;B 10 -19 0 9 2 9 m;B 23 -19 0 9 2 9 m;R 0 7 0 0 15 -19 1.5 m
agriculture|seed_drill|곡물파종기|B 0 7 0 43 15 15 r;B 0 16 0 45 3 17 m;O -21 -13 0 10 1.7 d xy;O 21 -13 0 10 1.7 d xy;G -17 -8 0 6 1 7 0 1 17 1 m;R 0 -1 0 29 0 0 1.5 m
agriculture|broadcast_spreader|원심살포기|L 0 0 0 0,-7/7,-7/19,21/18,21/6,-5/0,-5 r;C 0 -11 0 13 2 m;B 0 -17 0 31 4 15 m;O -14 -19 0 7 1.5 d xy;O 14 -19 0 7 1.5 d xy;R 0 -15 0 0 -7 -23 1.2 m
agriculture|rice_transplanter|이앙기|B 0 -5 0 35 11 21 w;B 7 6 0 11 3 11 d;R 7 4 0 14 18 0 1 m;R 14 18 -6 14 18 6 1 m;B -14 12 0 13 3 35 a;G -16 3 -13 1 6 0 5 1 17 1 m;W -15,15 -15 12 7
agriculture|combine_harvester|콤바인수확기|B -5 1 0 31 27 23 r;B 16 10 0 15 25 20 v;B 16 24 0 19 3 23 w;B 30 -8 0 17 5 41 m;R 27 -3 -20 27 -3 20 1.5 m;R -20 9 -6 -29 21 -6 2 m;W -15,15 -17 13 8
agriculture|reaper_binder|바인더수확기|B 0 -4 0 31 15 21 r;B 19 -7 0 17 4 31 m;R 18 -4 -14 18 12 -14 0.8 m;R 18 -4 14 18 12 14 0.8 m;R 18 12 -14 18 12 14 1 m;G 18 -4 -12 1 7 0 4 3 13 1 m;W -12,12 -15 11 7
agriculture|hay_baler|건초베일러|B 0 -1 0 31 21 25 r;B 17 -9 0 15 9 21 m;E -15 1 0 11 12 13 r;O -3 -15 -14 8 1.5 d xy;O -3 -15 14 8 1.5 d xy;R 20 -6 0 33 -2 0 1.5 m;B -29 -8 0 15 5 13 t
agriculture|hay_rake_machine|목초집초기|R -25 1 0 25 1 0 1.5 r;O -19 -7 0 11 1 m xy;O -6 -7 0 11 1 m xy;O 7 -7 0 11 1 m xy;O 20 -7 0 11 1 m xy;R 0 2 0 0 8 -25 1.5 m;R -19 -17 0 -19 4 0 0.5 m;R -6 -17 0 -6 4 0 0.5 m;R 7 -17 0 7 4 0 0.5 m
agriculture|hay_tedder|목초반전기|B 0 5 0 43 4 9 r;C -14 -3 0 9 3 m;C 14 -3 0 9 3 m;R -14 -3 0 -25 -8 11 0.7 m;R -14 -3 0 -25 -8 -11 0.7 m;R -14 -3 0 -2 -8 0 0.7 m;R 14 -3 0 25 -8 11 0.7 m;R 14 -3 0 25 -8 -11 0.7 m;R 14 -3 0 2 -8 0 0.7 m;R 0 7 0 0 13 -25 1.5 m
agriculture|forage_harvester|사료작물수확기|B 0 -1 0 33 21 23 a;B 12 14 0 15 21 19 v;B 24 -9 0 15 5 39 m;R -10 12 0 -10 31 0 2 m;R -10 31 0 -28 31 0 2 m;R -28 31 0 -32 24 0 2 m;W -15,15 -17 13 8
agriculture|potato_digger|감자수확기|B 0 -5 0 43 4 25 m;B 12 3 0 25 3 21 m;G -20 -3 0 18 1 2 0 1 2 23 m;O -12 -15 -13 8 1.5 d xy;O -12 -15 13 8 1.5 d xy;P 19,-7/33,-13/19,-13 25 m;R -20 -3 0 -33 0 0 1.5 m
agriculture|beet_harvester|사탕무수확기|B -5 1 0 35 27 27 g;B 18 13 0 16 23 21 v;B 31 -7 0 16 7 31 m;B -21 18 0 11 3 25 g;R -20 18 0 -30 31 0 2 m;W -15,16 -17 15 9
agriculture|cotton_picker|목화수확기|B -6 2 0 31 31 27 r;B 15 10 0 13 23 23 v;B 24 -7 -8 17 13 9 m;B 24 -7 8 17 13 9 m;B -12 23 0 29 9 27 w;W -15,15 -18 15 8
agriculture|corn_picker|옥수수수확기|B 0 0 0 29 23 23 g;B 15 11 0 14 19 19 v;R 22 -7 -12 37 -11 -12 2 g;R 22 -7 0 37 -11 0 2 g;R 22 -7 12 37 -11 12 2 g;B 23 -7 0 9 5 29 m;W -13,13 -16 13 7
agriculture|grain_auger|곡물오거|R -29 -20 0 29 23 0 3 m;R -7 -4 0 -14 -25 -9 1.5 m;R -7 -4 0 -14 -25 9 1.5 m;O -14 -25 -10 7 1.5 d xy;O -14 -25 10 7 1.5 d xy;L -29 -20 0 0,-3/9,3/8,4/0,0 m
agriculture|bucket_grain_elevator|버킷곡물승강기|B 0 0 0 13 61 13 m;B 0 31 0 19 5 17 m;B 0 -31 0 21 5 17 m;B 0 0 8 7 57 1 d;G 0 -24 10 1 9 0 6 8 3 3 g;R 0 29 0 17 20 0 2 m;B -11 -24 0 15 7 17 m
agriculture|threshing_machine|탈곡기|B 0 -3 0 41 27 25 t;B 21 2 0 13 3 29 t;O -15 6 15 11 1.5 m xy;B -17 17 0 15 9 23 t;B 0 -15 18 31 3 15 t;W -15,15 -21 14 6
agriculture|winnowing_fan|풍구|B -10 -1 0 25 27 25 t;E -10 3 0 12 12 13 t;B 15 -8 0 25 13 19 t;L 12 0 0 0,0/4,0/12,18/11,18/0,3 t;O -10 3 15 8 1 m xy;R -10 3 15 -10 -8 15 1 t;R -19 -15 -9 -19 -27 -9 1.3 t;R 21 -15 9 21 -27 9 1.3 t
agriculture|rice_huller|도정기|B 0 -16 0 31 5 25 m;B 0 -4 0 25 21 19 m;L 0 0 0 0,7/5,7/16,23/15,23/0,10 m;B 15 -5 0 11 5 9 m;O -13 -4 12 8 1.2 m xy;B -13 -20 0 5 9 7 m
agriculture|corn_sheller|옥수수탈립기|B 0 0 0 21 29 19 m;O 13 4 0 13 1.5 m yz;R 13 4 0 24 4 0 1 m;R 24 4 0 24 -7 0 1 t;L 0 0 0 0,13/5,13/9,25/8,25/0,16 m;B 0 -19 0 31 4 25 t
agriculture|feed_chopper|사료절단기|B 0 -3 0 29 21 21 m;B 22 3 0 27 3 17 t;O -16 3 0 16 1.5 m yz;R -16 3 0 -16 3 19 1.2 m;R -16 3 19 -16 -8 19 1 t;B 0 -18 0 33 4 25 t;R -13 -19 -9 -13 -28 -9 1.3 t;R 13 -19 9 13 -28 9 1.3 t
agriculture|oilseed_expeller|유지종자압착기|B 0 -19 0 43 4 23 m;R -18 0 0 22 0 0 6 m;L -9 0 0 0,3/4,3/13,19/12,19/0,6 m;B 13 -13 0 17 9 17 m;O 25 0 0 7 1 m yz;B -17 -8 0 9 17 13 m
agriculture|sugarcane_crusher|사탕수수압착기|B 0 -19 0 37 4 25 m;B -16 -1 0 4 31 23 m;B 16 -1 0 4 31 23 m;E 0 6 0 11 8 14 m;E 0 -6 0 11 5 14 m;O 23 6 0 17 1.5 m yz;B 0 -9 22 29 2 19 m
agriculture|milking_machine|착유기|C -8 -7 0 10 27 m;C -8 8 0 11 3 m;B 13 -19 0 19 8 17 m;E 13 -11 0 7 5 7 m;R -8 10 0 8 23 0 1 d;R 8 23 0 19 10 0 1 d;C 17 8 -6 2 13 m;C 23 8 0 2 13 m;C 17 8 6 2 13 m
agriculture|cream_separator|크림분리기|B 0 -24 0 25 4 21 m;C 0 -8 0 5 29 m;L 0 0 0 0,7/6,7/18,22/17,23/0,11 m;R 3 7 0 19 7 0 1.3 m;R 0 11 0 -17 11 0 1.3 m;O 10 -5 0 9 1 m xy;R 10 -5 0 22 -5 0 1 m
agriculture|beehive_smoker|양봉훈연기|C 0 -6 0 9 27 m;L 0 0 0 0,8/10,8/3,21/0,21 m;B -15 -5 0 6 23 13 t;B -19 -5 0 2 21 11 t;R -10 -13 0 -15 -13 0 1 m;O 11 0 0 5 0.8 m xy
agriculture|honey_extractor|꿀원심분리기|C 0 0 0 18 37 m;C 0 20 0 19 3 v;R 0 22 0 0 28 0 1 m;R 0 28 0 16 28 0 1 m;E 16 31 0 2 3 2 t;R -13 -18 -9 -13 -30 -9 1.5 m;R 13 -18 9 13 -30 9 1.5 m;R 15 -13 0 24 -13 0 1.5 m
agriculture|egg_incubator|부화기|B 0 -4 0 39 25 29 w;B 0 10 0 39 3 29 v;B 0 14 0 15 5 11 w;E 0 17 0 2 1 2 r;G -12 -6 0 5 3 6 7 4 5 4 t;B 0 -18 0 41 3 31 w
agriculture|poultry_feeder|가금류급이기|C 0 -16 0 21 3 r;L 0 0 0 0,-14/10,-14/8,20/0,20 m;O 0 -9 0 20 1 m xz;R -19 -14 0 -19 -9 0 0.7 m;R 19 -14 0 19 -9 0 0.7 m;O 0 25 0 4 0.7 m xy
agriculture|livestock_waterer|가축자동급수기|B 0 -9 0 31 13 23 m;E 0 -1 0 13 1 9 v;B 0 5 -9 31 16 5 m;B 0 6 -5 9 7 3 d;R 0 13 -9 0 24 -9 1.2 m
agriculture|sheep_shearing_machine|전동양털깎이|B 0 -9 0 9 29 9 d;B 0 12 0 17 11 7 m;G -8 21 0 9 1 2 0 0.8 11 3 m;R 0 -24 0 4 -32 0 0.7 d
'''
_ROWS=[row.split('|',3) for row in _DATA.strip().splitlines()]
SUBJECTS={key:ObjectSpec(key,name,'특집','decade_objects_b03_'+key,'#83A9B1',1,1,24,36,name+'의 고유 구조와 실제 부품') for group,key,name,recipe in _ROWS}
RECIPES={key:recipe for group,key,name,recipe in _ROWS}
TOPIC_KEYS={group:[key for g,key,name,recipe in _ROWS if g==group] for group in TOPICS}

def geometry(spec,color):
    b=_Builder(color)
    for command in RECIPES[spec.key].split(';'):
        a=command.split();op=a[0]
        if op in ('B','E'):
            n=list(map(float,a[1:7]));getattr(b,op)(n[:3],n[3:],a[7])
        elif op=='R':
            n=list(map(float,a[1:8]));b.R(n[:3],n[3:6],n[6],a[8])
        elif op=='O':
            n=list(map(float,a[1:6]));b.O(n[:3],n[3],n[4],a[6],a[7])
        elif op=='C':
            n=list(map(float,a[1:6]));b.C(n[:3],n[3],n[4],a[6])
        elif op=='L':
            p=list(map(float,a[1:4]));profile=[tuple(map(float,x.split(','))) for x in a[4].split('/')];b.L(p,profile,a[5])
        elif op=='P':b.P([tuple(map(float,x.split(','))) for x in a[1].split('/')],float(a[2]),a[3])
        elif op=='G':
            n=list(map(float,a[1:11]));b.grid(n[:3],int(n[3]),int(n[4]),n[5:7],n[7:10],a[11])
        elif op=='W':b.wheels(tuple(map(float,a[1].split(','))),float(a[2]),float(a[3]),float(a[4]))
        else:raise ValueError('Unknown authored part '+op)
    _details(spec.key,b)
    return b.parts

def _details(key,b):
    if key=='leaning_tower_of_pisa':
        # Lean the tower about its foot, leaving its ground slab horizontal.
        a=-.075;c,s=math.cos(a),math.sin(a);matrix=np.array(((c,-s,0),(s,c,0),(0,0,1)))
        for (v,ix),t,m,r in b.parts[1:]:
            v[:,:3]=(v[:,:3]-(0,-25,0))@matrix.T+(0,-25,0);v[:,3:]=v[:,3:]@matrix.T
    elif key=='atomium':
        corners=[(x,y,z) for x in (-17,17) for y in (-17,17) for z in (-11,11)]
        for p in corners:b.R((0,0,0),p,1.2)
        for p in corners:
            for q in corners:
                if sum(x!=y for x,y in zip(p,q))==1 and p<q:b.R(p,q,1.2)
        b.R((-17,-17,-11),(-23,-30,-15),1.5);b.R((17,-17,11),(23,-30,15),1.5)
    elif key=='statue_of_liberty':
        for i in range(7):
            a=math.pi*.1+i*math.pi*.8/6;b.R((4*math.cos(a),22+4*math.sin(a),0),(9*math.cos(a),22+9*math.sin(a),0),.5,'a')
        b.L((-16,0,0),[(0,37),(3,39),(0,46)],'g')
    elif key=='eiffel_tower':
        for z in (-10,10):
            for sign in (-1,1):
                for y,w in ((-25,17),(-16,13),(-5,9),(5,7)):b.R((sign*w,y,z*.6),(sign*(w-3),y+9,z*.4),.5);b.R((sign*w,y+9,z*.4),(sign*(w-3),y,z*.6),.5)
    elif key in ('colosseum','leaning_tower_of_pisa'):
        pass
    elif key=='golden_gate_bridge':
        for z in (-8,8):
            points=[(-38,-8,z),(-22,28,z),(-11,3,z),(0,-1,z),(11,3,z),(22,28,z),(38,-8,z)]
            b.add(b.tube(points,.6,False,10),c='r')
            for x in range(-18,19,4):b.R((x,-9,z),(x,-1+29*(abs(x)/22)**2,z),.35,'r')
    elif key=='borobudur':
        for radius,y,count in ((14,2,12),(10,9,8)):
            for i in range(count):
                a=i*math.tau/count;b.L((radius*math.cos(a),y,radius*math.sin(a)),[(0,0),(2.5,0),(1.5,5),(0,9)],'t')
    elif key=='heddle_frame':
        for x in range(-18,19,3):b.O((x,0,0),1.1,.2)
    elif key=='circular_knitting_machine':
        for i in range(32):
            a=i*math.tau/32;b.R((15*math.cos(a),9,15*math.sin(a)),(15*math.cos(a),19,15*math.sin(a)),.3)
    elif key=='hay_rake_machine':
        for x in (-19,-6,7,20):
            for i in range(12):a=i*math.tau/12;b.R((x,-7,0),(x+12*math.cos(a),-7+12*math.sin(a),0),.3)
    elif key=='disc_harrow':
        # Individual disc rims distinguish the gang from tined cultivators.
        for x in (-17,-10,-3,4,11,18):
            for z in (-11,11):b.O((x,-7,z),6,.4,'d','yz')
    elif key=='rotary_web_press':
        for y,z in ((-3,10),(16,-10)):b.B((0,y,z),(31,10,.4),'w')
