"""31 independently composed original sculptures; no existing artwork is copied.

Each recipe specifies a separate composition, not a recolored stock mesh.
The titles identify these newly authored works, not historical objects.
"""
import numpy as np
from calendar_catalog import ObjectSpec
from decade_objects_b02_46 import _Builder
from decade_objects_b07_46 import _command,_linear,_pose

def plate(b,command):
    """Give authored panels two visible faces and closed, shallow edges."""
    _command(b,command)
    (v,ix),tint,metal,rough=b.parts.pop()
    front=v.copy();front[:,:3]+=front[:,3:6]*.45
    back=v.copy();back[:,:3]-=back[:,3:6]*.45;back[:,3:6]*=-1
    b.parts.append(((front,ix),tint,metal,rough))
    b.parts.append(((back,ix.reshape(-1,3)[:,::-1].copy().reshape(-1)),tint,metal,rough))
    fields=command.split();points=np.array([tuple(map(float,p.split(','))) for p in fields[1].split('/')])
    normal=v[0,3:6]
    for j,a in enumerate(points):
        d=points[(j+1)%len(points)];side=np.cross(d-a,normal)
        if np.linalg.norm(side)<1e-8:continue
        side/=np.linalg.norm(side)
        corners=[a+normal*.45,d+normal*.45,d-normal*.45,a-normal*.45]
        mesh=np.array([(*p,*side) for p in corners],dtype='f4')
        b.parts.append(((mesh,np.array([0,1,2,0,2,3],dtype='u4')),tint,metal,rough))

# key|title|body|accent|identifying composition|explicit parts
ROWS='''
orbit_folded_horizon|접힌 지평선|EB6947|62CFC5|지그재그로 접힌 넓은 주홍 판과 끝에서 떨어지는 청록 방울|F -30,-17,-13/-8,-17,-13/-8,5,10/-30,5,10 a;F -8,5,10/13,5,10/13,24,-9/-8,24,-9 a;F 13,24,-9/32,24,-9/32,10,10/13,10,10 s;E 28,0,10 5,9,5 s
orbit_suspended_cove|매달린 만|4D93DA|F6CB59|반원형 파란 아치 안으로 두 높이의 금빛 추를 매단 열린 공간|ARC 0 -4 0 28 0 3.14159 4 a;B -23,-24,0 10,6,17 a;B 23,-24,0 10,6,17 a;R -12,21,0 -12,-5,0 .7 m;E -12,-10,0 7,7,7 s;R 11,22,0 11,7,0 .7 m;P 0 5 4,7/18,7/11,-5 s
orbit_coral_ladder|산호 계단|E382A8|80B79B|가로로 벌어지며 올라가는 다섯 단과 꼭대기 비대칭 잎|B -22,-23,0 16,7,17 a;B -12,-16,0 16,7,17 a;B -2,-9,0 16,7,17 a;B 8,-2,0 16,7,17 a;B 18,5,0 16,7,17 a;R 18,8,0 18,26,0 1.5 s;F 18,24,0/3,29,5/8,15,8 s
orbit_cobalt_sail|코발트 돛|316AC5|F5D9AC|세 꼭짓점을 휘어진 지지대에 걸친 큰 삼각 막과 낮은 주춧돌|B 0,-25,0 41,5,22 s;T -21,-22,0/-24,0,0/-10,29,0 2 m;F -10,29,0/28,-17,9/-22,-17,-6 a;R 28,-17,9 13,-23,0 1 m
orbit_twin_comets|엇갈린 혜성|E5B640|8E72D3|서로 비껴가는 길고 짧은 두 꼬리와 크기가 다른 두 타원|S -27,-22,0,1/-6,-8,0,3/20,21,0,5 a;E 20,21,0 9,6,6 a;S 26,-22,10,1/13,-7,10,2/-15,16,10,3 s;E -15,16,10 6,9,5 s
orbit_green_courtyard|초록 중정|62AD79|F1C18A|네모 벽을 벌려 만든 빈 마당과 중앙의 낮은 붉은 씨앗|B -23,0,0 5,45,33 a;B 0,-21,0 42,5,33 a;B 23,8,-10 5,29,13 a;B 0,21,-12 42,5,9 a;E 6,-13,6 7,5,7 s
orbit_amber_balance|호박빛 균형|D99035|4F91A2|작은 받침 위로 기울어진 긴 막대와 양끝의 판·구체|B 0,-24,0 23,5,19 s;P 0 12 -10,-21/10,-21/0,0 s;R -30,4,0 29,14,0 2.5 a;C -27,7,0 9 4 a;E 25,18,0 8,8,8 s
orbit_violet_rain|보랏빛 비|9974C6|64CFC9|옆으로 긴 지붕 아래 길이가 서로 다른 네 줄기와 물방울|F -30,24,-9/25,24,-9/31,17,9/-24,17,9 a;R -22,18,0 -22,-8,0 1 s;E -22,-12,0 3,5,3 s;R -7,18,0 -7,-19,0 1 a;E -7,-23,0 4,6,4 a;R 8,18,0 8,0,0 1 s;E 8,-5,0 3,5,3 s;R 23,18,0 23,-12,0 1 a;E 23,-18,0 4,6,4 a
orbit_split_sun|갈라진 해|EF824A|5277A5|한쪽은 반원 부채이고 다른 쪽은 사선 막대로 열린 해 모양|P 0 8 0,-23/0,24/-18,18/-27,0/-18,-18 a;R 4,0,0 29,18,0 2 s;R 4,-2,0 33,-1,0 2 s;R 4,-5,0 26,-23,0 2 s;C 0,-29,0 12 4 m
orbit_teal_fountain|청록 분수|3FAFAE|E5A5B6|가운데서 바깥으로 펼쳐지는 세 굵은 곡선과 서로 다른 종점|T 0,-25,0/0,0,0/-22,13,0/-30,4,0 3 a;T 0,-25,0/3,3,0/9,28,0/21,29,0 3 a;T 0,-25,0/9,-6,12/28,4,15/32,-8,15 3 s;E -30,3,0 4,4,4 s;E 21,29,0 5,5,5 s;C 0,-28,0 14 5 m
orbit_paper_thunder|종이 번개|E5D4B0|EDB83F|수직으로 꺾인 두꺼운 번개 판과 뒤의 작은 받침 쐐기|P 0 12 -9,32/16,32/0,8/19,8/-16,-32/-6,-5/-23,-5 a;P -12 8 1,-29/24,-29/18,-14 s
orbit_red_canopy|붉은 차양|CA594F|E1B96B|세 다리 위에 높이가 어긋나는 세 개의 넓은 곡면 돔|R -21,-26,-8 -21,8,-8 2 m;R 18,-26,-8 18,8,-8 2 m;R 0,-26,17 0,14,17 2 m;E -15,11,-6 18,5,16 a;E 15,16,-6 17,5,16 a;E 0,24,10 18,5,15 s
orbit_blue_echo|파란 메아리|477FB4|D0C77C|점점 작아지는 반원 세 개가 서로 다른 깊이로 벌어지는 구조|ARC 0 -4 -10 29 0 3.14159 3 a;ARC 0 -4 0 21 0 3.14159 3 s;ARC 0 -4 10 12 0 3.14159 3 a;R -29,-4,-10 -12,-4,10 2 m;R 29,-4,-10 12,-4,10 2 m;B 0,-14,0 59,5,26 a
orbit_apricot_bridge|살구빛 다리|EEA477|9D89BD|두 개의 비스듬한 다리 위를 가로지르는 접힌 얇은 상판|P -8 13 -28,-25/-20,-25/-5,12/-13,12 a;P -8 13 17,-25/25,-25/14,12/6,12 s;F -31,12,-16/0,22,-16/31,12,-16/31,12,16/0,22,16/-31,12,16 a
orbit_silver_nest|은빛 둥지|BBCAD0|D98568|세 방향으로 걸친 막대 바구니와 안에 떠 있는 구리 타원|T -27,-18,-12/0,10,-12/27,-18,-12 2 a;T -27,-18,12/0,10,12/27,-18,12 2 a;R -27,-18,-12 27,-18,12 2 a;R -27,-18,12 27,-18,-12 2 a;R 0,10,-12 0,10,12 2 a;E 0,-3,0 11,8,9 s
orbit_lemon_turn|레몬빛 전환|E5CC47|6B8BBC|위에서 아래로 방향이 바뀌는 두 판과 그 틈의 작은 구체|B -15,13,0 10,32,22 a;B 10,-16,0 38,9,22 s;E 10,12,4 8,8,8 s;R -15,-3,-8 -15,-16,-8 2 m
orbit_rose_pendulum|장밋빛 진자|D47A9D|6AB8A0|두 비대칭 기둥 사이 대각선 와이어에 달린 납작한 추|B -26,-5,0 5,51,12 a;B 25,-13,0 5,35,12 a;R -26,21,0 25,5,0 .7 m;R -5,14,0 0,-9,0 .8 m;E 0,-17,0 11,9,4 s;B 0,-30,0 57,4,20 s
orbit_indigo_fan|남빛 부채벽|5558A3|E2AC6C|중앙 바닥에서 세 각도로 펼친 높이가 다른 세 평면|F 0,-27,0/-31,8,-11/-22,20,-15 a;F 0,-27,0/-5,33,0/9,31,0 s;F 0,-27,0/22,23,13/33,6,9 a;C 0,-29,0 15 4 m
orbit_mint_cantilever|민트빛 외팔보|75BFA6|E8C197|왼쪽 무거운 블록에서 오른쪽으로 길게 뻗은 얇은 판|B -21,-15,0 17,23,25 a;B -21,8,0 17,23,15 a;B 5,22,0 66,5,16 s;E 29,29,0 5,5,5 a
orbit_copper_orbit|구리빛 궤적|C38558|72A6C2|수직 구리 나선이 위로 갈수록 열리고 끝에 파란 쐐기가 놓임|T -22,-25,0/3,-25,14/23,-12,2/11,4,-17/-13,10,-14/-22,18,4/-9,30,13 3 a;P 13 7 -17,25/2,23/-5,38 s;B 0,-29,0 39,4,24 m
orbit_saffron_gate|샛노란 문턱|E6B93D|BA667A|앞은 삼각 문이고 뒤는 작은 사각 문인 깊이 있는 통로|T -29,-25,10/0,30,10/29,-25,10 3.5 a;T -14,-23,-15/-14,11,-15/14,11,-15/14,-23,-15 3 s;R -29,-25,10 -14,-23,-15 2 m;R 29,-25,10 14,-23,-15 2 m
orbit_white_wake|흰 물결 자국|E4E5D8|5EACBE|갈라지는 흰 물결 두 줄과 그 사이 솟은 청록 날개|S -32,-15,0,3/-13,-6,0,6/7,-13,0,4/31,0,0,1 a;S -29,-21,12,2/-5,-17,12,4/18,-23,12,2/32,-15,12,1 a;F -3,-10,1/2,30,-7/15,5,7 s
orbit_plum_cradle|자두빛 요람|97557D|DAB46A|평행한 두 곡선 받침 위에서 기울어진 황금 접시|ARC 0 0 -12 25 3.14159 6.28318 3 a;ARC 0 0 12 25 3.14159 6.28318 3 a;R -25,0,-12 -25,0,12 2 a;R 25,0,-12 25,0,12 2 a;L 0,6,0 0,-4/18,-4/22,1/18,4/0,4 s
orbit_aqua_trellis|물빛 격자|62B8CF|E58E67|서로 다른 크기의 직사각 틀 세 개가 비스듬히 겹친 열린 탑|T -24,-27,0/-24,18,0/5,18,0/5,-27,0/-24,-27,0 2.5 a;T -7,-17,10/-7,30,10/20,30,10/20,-17,10/-7,-17,10 2.5 s;R -24,-27,0 20,-17,10 2 m;R -24,18,0 20,30,10 2 m
orbit_burnt_orange_beacon|주황 봉화|D8793E|7BA9AE|네 갈래 낮은 발에서 올라온 가는 축과 위의 네모 불꽃|R -23,-26,-13 0,-13,0 3 a;R 23,-26,-13 0,-13,0 3 a;R -23,-26,13 0,-13,0 3 a;R 23,-26,13 0,-13,0 3 a;R 0,-13,0 0,13,0 2 m;P 0 10 0,10/14,23/0,37/-10,23 s
orbit_periwinkle_cloud|연보라 구름칸|9899D0|D7C17B|높고 낮은 세 둥근 덩어리가 가는 다리 위로 퍼진 구름|E -18,12,0 15,11,12 a;E 2,23,-3 19,12,13 a;E 23,12,3 12,10,13 s;R -18,-24,0 -18,5,0 1.2 m;R 3,-24,-3 3,15,-3 1.2 m;R 23,-24,3 23,6,3 1.2 m
orbit_carmine_crosswind|진홍 횡풍|BD4D69|79C2B6|세로 날개 두 장을 가로 바람 판이 비켜 가며 통과하는 조형|F -20,-27,-5/-20,29,-5/-8,13,7/-8,-20,7 a;F 13,-23,8/13,20,8/26,30,-5/26,-27,-5 a;F -31,-1,-12/32,9,-12/32,14,8/-31,4,8 s
orbit_olive_spiral_steps|올리브 나선 단|9CAC62|E6A377|기둥 둘레로 방향을 바꾸며 올라가는 다섯 개의 직육면체 단|R 0,-29,0 0,29,0 2 m;B -13,-21,0 29,5,12 a;B 0,-10,-12 12,5,29 s;B 13,1,0 29,5,12 a;B 0,12,12 12,5,29 s;B -13,23,0 29,5,12 a
orbit_peach_seesaw|복숭아빛 시소|DFA18D|728FBD|긴 얇은 렌즈 위에서 비켜 놓인 작은 원판과 큰 타원이 균형|P 0 14 -10,-25/10,-25/0,-6 s;S -34,0,0,1/0,1,0,4/34,7,0,1 a;C -25,8,0 8 4 s;E 22,16,0 11,8,6 a
orbit_turquoise_drift|터키석 표류|3AA8A6|D69BC4|공중에 벌어진 다섯 마름모 판이 짧은 선으로 이어진 흐름|P -5 4 -33,-11/-22,0/-11,-11/-22,-22 a;P 0 4 -12,6/0,19/12,6/0,-7 s;P 8 4 12,19/23,31/34,19/23,7 a;R -11,-11,-5 -12,6,0 1 m;R 12,6,0 12,19,8 1 m;R 0,-7,0 10,-26,0 1 m;E 10,-26,0 4,4,4 s
orbit_gold_afterimage|금빛 잔상|D6B260|8DB9CD|멀어지며 낮아지는 네 수직판과 맨 앞 작은 파란 구슬|B -23,3,-12 5,53,20 a;B -8,-3,-4 5,41,20 s;B 7,-10,4 5,27,20 a;B 22,-16,12 5,15,20 s;E 30,-21,22 5,5,5 s
'''
DATA={r.split('|')[0]:r.split('|')[1:] for r in ROWS.strip().splitlines()}
SUBJECTS={k:ObjectSpec(k,v[0],'특집','decade_objects_b21_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()}
COLORS={k:s.color for k,s in SUBJECTS.items()}
FEATURES={k:v[3] for k,v in DATA.items()}
SUBJECT_THEMES={k:'original_balance_sculptures' for k in DATA}
EVENT_KINDS={}
SOURCE_INFO={k:{'kind':'authored_original_sculpture','source':'48차 독립 창작 조각',
    'license':'프로젝트 라이선스','topic_fit':v[3],
    'original_composition':True,'existing_artwork_depiction':False,
    'visual_convention':'실존 조각 작품의 재현이 아닌 자체 창작물입니다. 얇은 판과 지지대의 연결을 구별하는 배색입니다.'} for k,v in DATA.items()}

def geometry(spec,color,base_parts=None):
    name,main,accent,feature,recipe=DATA[spec.key]
    b=_Builder(_linear(main));b.colors.update(a=_linear(main),s=_linear(accent),m=_linear('AFC2CA'))
    for command in recipe.split(';'):
        if command.startswith('F '):plate(b,command)
        else:_command(b,command)
    _pose(b,0,.05,.27,-.12)
    xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2
    scale=68/max(xyz.max(0)-xyz.min(0));out=[]
    for (v,ix),c,m,r in b.parts:
        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
    return out
