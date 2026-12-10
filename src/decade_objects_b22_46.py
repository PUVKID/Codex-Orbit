"""Original apiary equipment studies, kept outside the published registry until review.

Source photographs are not redistributed. Geometry is authored from functional
descriptions, and simplified parts are not claimed as exact product replicas.
"""
import numpy as np
from calendar_catalog import ObjectSpec
from decade_objects_b02_46 import _Builder
from decade_objects_b07_46 import _command, _linear, _pose

# key|Korean name|main|accent|identifying structure|explicit construction
ROWS='''
apiary_queen_excluder|여왕벌 격리판|B6C6D2|D3A261|넓은 나무 틀 안에 촘촘히 평행한 금속 막대를 건 격리판|B -29,0,0 4,49,4 s;B 29,0,0 4,49,4 s;B 0,24,0 62,4,4 s;B 0,-24,0 62,4,4 s
apiary_empty_frame|벌집 지지 틀|CB9557|704B32|윗막대 양끝이 돌출된 빈 직사각 소초 지지 틀|B 0,24,0 70,5,5 a;B -27,0,0 5,48,4 a;B 27,0,0 5,48,4 a;B 0,-24,0 56,4,4 s;R -24,-14,0 24,-14,0 .45 m;R -24,0,0 24,0,0 .45 m;R -24,14,0 24,14,0 .45 m
apiary_entrance_reducer|벌통 출입구 조절대|E3B87F|568B9A|길쭉한 목재 바에 서로 폭이 다른 두 출입 홈|B -25,0,0 15,12,10 a;B 0,3,0 36,6,10 a;B 27,0,0 10,12,10 a;B -8,-3,0 20,6,10 s
apiary_entrance_feeder|벌통 입구 급이기|82BCC8|F0CB73|납작한 입구 받침과 뒤집힌 투명 용기·꿀색 내용물|B 0,-24,0 47,6,29 s;B -23,-21,0 18,5,18 a;L 8,0,0 0,-20/13,-20/14,-15/14,19/10,24/0,24 a;C 8,-17,0 14 4 m;L 8,-3,0 0,-12/11,-12/11,13/0,13 s
apiary_pollen_trap|화분 채집기|609E73|E4BB61|벌이 통과하는 구멍판과 아래로 빠지는 서랍|B -26,2,0 4,36,30 a;B 26,2,0 4,36,30 a;B 0,20,0 56,4,30 a;B 0,-12,0 48,5,27 s;B 0,-24,4 54,14,36 s;B 0,-24,24 13,4,4 m
apiary_propolis_mat|프로폴리스 채취 매트|9C6951|D6B68A|탄성 직사각 매트의 서로 직교하는 가는 틈|B -30,0,0 3,48,2 a;B 30,0,0 3,48,2 a;B 0,-24,0 62,3,2 a;B 0,24,0 62,3,2 a
apiary_porter_escape|포터식 탈봉기|E4D8A6|768A9F|타원 덮개 안에 한쪽으로 모이는 두 금속 스프링 문|E 0,0,0 30,18,3 a;B 0,0,4 43,15,2 s;R -19,7,6 0,1,6 .8 m;R -19,-7,6 0,-1,6 .8 m;R 19,7,6 2,1,6 .8 m;R 19,-7,6 2,-1,6 .8 m;B 0,0,7 4,4,2 d
apiary_queen_shipping_cage|여왕벌 운송 상자|D2AA72|759CB0|한쪽 먹이마개와 세 개의 둥근 방을 가진 망 덮개 상자|B 0,0,-3 66,24,10 a;B 26,0,3 11,21,9 w;O -19,0,5 8 1 m xy;O 0,0,5 8 1 m xy;O 17,0,5 6 1 m xy
apiary_queen_marking_tube|여왕벌 표시용 관|77B8C4|F1D7A1|열린 투명 원통과 위쪽 격자·아래쪽 밀어 올리는 피스톤|L 0,0,0 12,-25/14,-25/14,24/12,24/12,-25 a;C 0,-19,0 11 6 w;R 0,-43,0 0,-19,0 2 s;C 0,-43,0 10 3 s;O 0,25,0 14 1.5 m xz
apiary_larva_grafting_tool|유충 이충침|C45243|F0C77A|붉은 손잡이 끝에 휘어진 가는 유충 받침 촉|L 0,-7,0 0,-28/4,-27/5,-20/4,12/2,18/0,18 a;R 0,11,0 0,29,0 .9 m;T 0,29,0/2,34,0/7,35,0 .7 s;E 8,35,0 3,.7,1 s;O 0,-12,0 5 .5 s xz
apiary_queen_cell_bar|왕대 육성 막대|D8AC68|B86842|나무 막대 아래 일렬로 매단 다섯 작은 왕완|B 0,17,0 70,6,9 a;B -32,24,0 5,12,9 s;B 32,24,0 5,12,9 s
apiary_comb_spacing_comb|벌집 간격 맞춤 빗|598DB1|D6B477|손잡이 아래로 아홉 굵은 이가 내려오는 간격 빗|B 0,7,0 68,8,5 a;B 0,24,0 22,8,8 s;R -8,20,0 -8,11,0 2 m;R 8,20,0 8,11,0 2 m
apiary_frame_lifting_grip|벌집 틀 집게|B58C62|97AEB9|두 손잡이가 관절을 사이에 두고 아래의 넓은 턱을 오므리는 집게|R -18,30,0 -7,5,0 3 a;R 18,30,0 7,5,0 3 a;R -7,5,0 19,-17,0 2.5 m;R 7,5,0 -19,-17,0 2.5 m;C 0,0,0 5 7 m;B -19,-20,0 10,7,11 s;B 19,-20,0 10,7,11 s
apiary_frame_rest|벌집 틀 임시 걸이|ABBDC8|CFA26E|벌통 벽에 걸치는 두 갈고리와 밖으로 뻗는 평행 지지 팔|T -22,24,-8/-22,31,-8/-22,31,4/-22,-20,4/-22,-20,29 2 a;T 22,24,-8/22,31,-8/22,31,4/22,-20,4/22,-20,29 2 a;R -22,-20,29 22,-20,29 2 m;R -22,-1,4 22,-1,4 1.3 s
apiary_uncapping_knife|밀개 제거 칼|915D3F|D5DDE0|긴 목재 손잡이와 넓고 얇으며 끝이 둥근 가열 칼날|B -22,0,0 27,9,8 a;R -8,0,0 1,0,0 2 m;P 0 2 0,-8/32,-8/40,-4/40,4/32,8/0,8 s;T -35,0,0/-42,-8,0/-40,-18,0 1 d
apiary_uncapping_fork|밀개 제거 포크|C86F43|B9C8D1|주황 손잡이 끝에서 넓게 펼쳐지는 열두 가는 바늘|L 0,-13,0 0,-25/5,-23/6,-8/4,10/0,12 a;P 0 3 -13,-1/13,-1/17,11/-17,11 s
apiary_uncapping_tray|밀개 받침 통|76A8B9|E7D5A3|높은 직사각 받침 통과 가로로 얹힌 벌집 지지 가로대|B 0,-24,0 60,4,35 a;B -29,-5,0 3,38,35 a;B 29,-5,0 3,38,35 a;B 0,-5,-17 60,38,3 a;B 0,-5,17 60,38,3 a;B 0,17,0 66,5,6 s;R 20,-22,18 20,-22,26 2 m
apiary_solar_wax_melter|태양열 밀랍 용해기|6B837B|E9BE62|경사진 유리 뚜껑 아래 검은 흡열판과 낮은 밀랍 수집 홈|B 0,-22,0 62,5,42 a;P 0 42 -30,-20/30,-20/30,17/-30,-4 a;F -28,-3,-20/28,17,-20/28,17,20/-28,-3,20 s;B 14,-17,0 21,5,30 d;R -30,-23,-15 -30,-31,-15 2 m;R 30,-23,15 30,-31,15 2 m
apiary_spur_wire_embedder|소초 철선 매입 바퀴|D2A36D|D5B16B|목제 손잡이 끝의 작은 톱니 금속 원판|L 0,-12,0 0,-24/4,-23/5,-10/3,12/0,14 a;R 0,3,0 0,21,0 1.5 m;C 0,24,0 7 3 s
apiary_wax_tube_fastener|소초 밀랍 접착관|BC8155|AABEC9|액체 밀랍을 담는 긴 원통 관과 뾰족한 출구·측면 손잡이|L 0,0,0 0,-28/2,-26/8,-17/8,21/10,24/0,24 s;T 8,11,0/19,11,0/19,-8,0/8,-8,0 2 a;R 0,-26,0 0,-37,0 1.2 m;O 0,25,0 10 1 m xz
apiary_frame_wiring_jig|벌집 틀 철선 작업대|548A99|DEB67B|넓은 평판의 고정 핀과 한쪽 릴·조임 손잡이|B 0,-13,0 66,5,46 a;B -28,-5,-15 5,12,7 s;B 28,-5,-15 5,12,7 s;B -28,-5,15 5,12,7 s;B 28,-5,15 5,12,7 s;C -22,5,0 9 10 m;R -22,-2,0 -22,16,0 1.5 m;R 18,-7,0 18,8,0 2 m;R 18,8,0 28,8,0 2 s
apiary_comb_section_cutter|벌집꿀 절단 틀|B9CED0|BA794F|손잡이가 달린 속 빈 사각 금속 절단 프레임|B -23,0,0 2,39,18 a;B 23,0,0 2,39,18 a;B 0,-19,0 46,2,18 a;B 0,19,0 46,2,18 a;T -13,20,0/-13,32,0/13,32,0/13,20,0 2 s
apiary_honey_gate|채밀 통 꿀 배출 밸브|E7B75A|8EACB4|넓은 원형 배출구와 회전하는 문·나비나사|C 0,0,0 16 8 a;O 0,0,6 15 3 s xy;E 8,10,11 15,15,2 a;R 17,18,4 17,18,17 2 m;B 17,18,18 13,3,4 s;C -17,0,0 5 12 m
apiary_queen_cup_mould|왕완 성형봉|A47B53|EAD2A3|굵은 손잡이 아래의 매끈한 둥근 밀랍 성형 촉|L 0,0,0 0,-34/3,-33/4,-29/4,-8/8,-4/9,9/7,25/0,29 a;O 0,-6,0 7 1 s xz;O 0,13,0 8 1 s xz
apiary_langstroth_hive|가동식 벌통|6DABB7|E6C776|층층이 쌓은 벌통 상자와 금속 덮개·넓은 출입 발판|B 0,-21,0 48,20,35 a;B 0,0,0 48,19,35 w;B 0,19,0 48,17,35 s;B 0,30,0 55,5,42 m;B 0,-34,5 57,5,51 s;B 0,-29,18 25,3,3 d;B 0,-19,19 17,3,3 s;B 0,1,19 17,3,3 a;B 0,20,19 17,3,3 w;B -19,-39,-11 6,8,7 a;B 19,-39,18 6,8,7 a
apiary_bee_veil|양봉 방충 모자|DFD6B4|63829C|넓은 챙 아래 얼굴 둘레를 감싸는 검은 망과 어깨 깃|E 0,23,0 17,9,16 a;L 0,18,0 0,0/28,0/28,2/0,2 s;O 0,-20,0 23 1 a xz;L 0,-23,0 0,-2/29,-2/23,3/0,3 a
apiary_queen_clip_catcher|여왕벌 포획 클립|8DBD99|D9D5A0|통풍 틈이 있는 두 곡면 턱과 위로 벌어진 누름 손잡이|E -8,-5,0 11,20,12 a;E 8,-5,0 11,20,12 a;B -10,23,0 8,22,5 s;B 10,23,0 8,22,5 s;C 0,12,0 5 16 m
apiary_wire_crimper|벌집 철선 장력기|D45E53|B9C8C4|납작한 붉은 손잡이 앞에 나란히 물리는 두 홈 바퀴|B 0,-16,0 19,34,7 a;B -8,6,0 6,16,5 a;B 8,6,0 6,16,5 a;C -6,15,0 6 5 s;C 6,15,0 6 5 s;R -6,15,-5 -6,15,5 1 m;R 6,15,-5 6,15,5 1 m
apiary_uncapping_roller|밀개 제거 롤러|EEE0B5|C18458|가시가 촘촘한 넓은 흰 롤러와 ㄱ자로 꺾인 손잡이|C 0,15,0 8 40 w;T 0,15,-23/17,15,-23/17,-13,-23 1.7 m;L 17,-20,-23 0,-14/4,-13/5,-6/4,10/0,12 s
apiary_queen_cell_protector|왕대 보호 덮개|BD854A|D9BA82|왕대 주위를 감싸는 세로 틈의 길쭉한 개방 보호관|O 0,24,0 12 1.5 s xz;O 0,-24,0 8 1.5 s xz;C 0,28,0 14 4 a
apiary_honey_bottle_filler|꿀 정량 충전기|7BA6A0|C3CDD4|받침 위의 펌프 본체와 위로 휘어진 충전 노즐·발 스위치|B 0,-26,0 61,5,43 s;B -13,-8,-6 28,32,25 a;C -13,11,-6 11 6 m;B -13,-3,8 19,12,2 d;T -4,11,-6/15,24,-6/26,24,-6/26,1,-6 2 s;B 22,-20,-5 21,4,19 a;B -25,-29,30 15,4,9 d;T -25,-29,30/-35,-28,22/-33,-16,-10/-24,-14,-10 .7 d
'''
DATA={r.split('|')[0]:r.split('|')[1:] for r in ROWS.strip().splitlines()}
SUBJECTS={k:ObjectSpec(k,v[0],'특집','decade_objects_b22_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()}
COLORS={k:s.color for k,s in SUBJECTS.items()}
FEATURES={k:v[3] for k,v in DATA.items()}
SUBJECT_THEMES={k:'apiary_equipment' for k in DATA}
EVENT_KINDS={}
SOURCE_INFO={k:{'kind':'authored_equipment_interpretation','source':'Texas Master Beekeeper Program: Beekeeping Equipment',
 'url':'https://extensionentomology.tamu.edu/wp-content/uploads/sites/5/2016/10/Beekeeping-Equipment_Texas.pdf',
 'license':'자체 제작 기하 · 출처 사진 미포함','topic_fit':v[3],
 'visual_convention':'교육용 구조 단순화와 구별용 배색입니다. 제품 치수 재현이 아닙니다.',
 'photographic_review_complete':False} for k,v in DATA.items()}

def geometry(spec,color,base_parts=None):
    name,main,accent,feature,recipe=DATA[spec.key]
    b=_Builder(_linear(main));b.colors.update(a=_linear(main),s=_linear(accent),m=_linear('B8C8D2'),d=_linear('293239'),w=_linear('EEE1C7'))
    for command in recipe.split(';'):_command(b,command)
    key=spec.key
    if key=='apiary_queen_excluder':
        for x in range(-24,25,4):b.R((x,-21,0),(x,21,0),.7,'m')
    elif key=='apiary_entrance_feeder':
        # Open the front of the jar to expose the liquid and feed outlet.
        (v,ix),tint,metal,rough=b.parts[2]
        triangles=ix.reshape(-1,3);keep=v[triangles,2].mean(axis=1)<0
        b.parts[2]=((v,triangles[keep].reshape(-1)),tint,metal,rough)
        b.O((8,24,0),10,.65,'m','xz');b.O((8,-15,0),14,.65,'m','xz')
    elif key=='apiary_propolis_mat':
        for x in range(-26,27,4):b.R((x,-22,0),(x,22,0),.65,'a')
        for y in range(-20,21,4):b.R((-28,y,0),(28,y,0),.65,'s')
    elif key=='apiary_pollen_trap':
        for x in range(-21,22,7):
            for y in (-4,4,12):b.O((x,y,16),2.5,.7,'m','xy')
    elif key=='apiary_queen_shipping_cage':
        for x in range(-29,24,4):b.R((x,-10,7),(x,10,7),.35,'m')
    elif key=='apiary_queen_marking_tube':
        for x in range(-10,11,5):b.R((x,25,-9),(x,25,9),.45,'m')
        for z in range(-10,11,5):b.R((-9,25,z),(9,25,z),.45,'m')
    elif key=='apiary_queen_cell_bar':
        for x in (-26,-13,0,13,26):b.L((x,0,0),[(0,-12),(3,-11),(5,2),(6,9),(4.5,9),(3.5,2),(1,-9),(0,-9)],'s')
        b.B((-35,-1,0),(4,40,9),'a');b.B((35,-1,0),(4,40,9),'a')
    elif key=='apiary_comb_spacing_comb':
        for x in range(-28,29,7):b.B((x,-8,0),(4,23,4),'a')
    elif key=='apiary_uncapping_fork':
        for x in np.linspace(-16,16,12):b.R((float(x),10,0),(float(x),31,3),.48,'m')
    elif key=='apiary_spur_wire_embedder':
        for a in np.linspace(0,np.pi*2,15,endpoint=False):b.E((8*np.cos(a),24,8*np.sin(a)),(1.2,1.8,1.2),'s')
    elif key=='apiary_bee_veil':
        for angle in np.linspace(0,np.pi*2,28,endpoint=False):
            x=23*np.cos(angle);z=23*np.sin(angle);b.R((x,-20,z),(x,17,z),.4,'d')
        for y in range(-18,18,5):b.O((0,y,0),23,.4,'d','xz')
    elif key=='apiary_queen_clip_catcher':
        for y in range(-20,10,5):
            b.R((-18,y,10),(-2,y,10),.8,'d');b.R((2,y,10),(18,y,10),.8,'d')
    elif key=='apiary_uncapping_roller':
        for y in range(-3,34,5):
            for angle in np.linspace(0,np.pi*2,12,endpoint=False):
                x=8*np.cos(angle);z=8*np.sin(angle)
                b.R((x,y,z),(x*1.27,y,z*1.27),.7,'w')
    elif key=='apiary_queen_cell_protector':
        for angle in np.linspace(0,np.pi*2,14,endpoint=False):
            x=np.cos(angle);z=np.sin(angle);b.R((8*x,-24,8*z),(12*x,24,12*z),.8,'a')
    _pose(b,0,.08,.31,-.13)
    xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2
    scale=68/max(xyz.max(0)-xyz.min(0));out=[]
    for (v,ix),c,m,r in b.parts:
        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
    return out

# Additional primary catalog references for equipment absent from the course slides.
for _key in ('apiary_uncapping_roller','apiary_honey_bottle_filler','apiary_wire_crimper','apiary_queen_clip_catcher'):
    SOURCE_INFO[_key]['source']='Dadant & Sons, beekeeping equipment catalog'
    SOURCE_INFO[_key]['url']='https://www.dadant.com/wp-content/uploads/2026/03/2026_DADANT_CATALOG_Complete_Links.pdf'
SOURCE_INFO['apiary_entrance_feeder']['visual_convention']='앞쪽 용기 벽을 연 단면 표현입니다. 내부 급이액과 입구 받침을 보여 주며 투명 재질을 완전히 재현하지 않습니다.'
