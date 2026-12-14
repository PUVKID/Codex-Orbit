"""Individually authored railway infrastructure and working components."""
from types import MappingProxyType
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_objects_b02_46 import _Builder
from decade_objects_b08_46 import _command,_pose,_linear

ROWS=r'''
railway_turnout|철도 분기기|A27E54|689B9F|한 직선 선로에서 옆 선로로 갈라지는 두 텅 레일과 연결봉|TIES 0 0 8 54 77;RAILPATH -11,0,-43/-11,0,43 m;RAILPATH 11,0,-43/11,0,43 m;RAILPATH -11,0,-40/-10,0,-10/0,0,17/21,0,43 m;RAILPATH 11,0,-40/13,0,-10/22,0,17/43,0,43 m;R -12,-1,-19 14,-1,-19 1.2 a;B -28,-1,-19 13,10,17 s
railway_crossing_frog|철도 크로싱 노즈|7E9E92|C4AB69|두 주행 가장자리가 만나는 V자 노즈와 바퀴 플랜지 통로|TIES 0 0 5 62 58;RAILPATH -27,0,-34/2,0,11/17,0,34 m;RAILPATH 27,0,-34/-2,0,11/-17,0,34 m;FROGNOSE;B -26,-2,1 9,3,23 s;B 26,-2,1 9,3,23 s
railway_diamond_crossing|철도 평면 교차|A17D9B|BCA871|서로 비스듬히 가로지르는 두 선로의 네 교차부와 가이드 간격|TIES 0 0 7 70 70;DIAMOND;R -31,-5,-31 31,-5,31 1 s
railway_point_machine|철도 전철기 구동 장치|5B99A3|D4B97A|뚜껑을 열어 모터·기어·왕복 구동봉을 보인 전철기|B 0,-14,0 68,5,41 a;B -32,-2,0 4,20,41 a;B 32,-2,0 4,20,41 a;B 0,-2,-18 60,20,4 a;R -19,-2,-7 -19,-2,9 8 d;O 2,-1,0 12 2 m xz;C 2,-2,0 9 4 s;R 2,2,0 20,2,5 2 m;R 19,2,5 45,2,5 2 m;B 0,14,-21 65,25,4 s;B 18,-5,-6 16,5,11 d
rail_expansion_joint|레일 신축 이음|BD8557|63939C|길게 뾰족해진 레일 끝이 옆 레일과 어긋나 미끄러지는 이음|TIES 0 0 6 47 76;RAILPATH -8,0,-43/-8,0,-5/-5,0,24 m;RAILPATH 8,0,43/8,0,6/5,0,-24 m;P -3 4 -7,-24/-2,-24/6,24/1,24 a;B -13,-2,-6 5,8,25 s;B 13,-2,6 5,8,25 s;B 0,-10,0 40,4,24 d
insulated_rail_joint|레일 절연 이음|719CA9|D4B87C|두 레일 사이 얇은 절연 간격·절연 이음판과 여섯 볼트|RAIL 0,0,-24 46 m;RAIL 0,0,24 46 m;B 0,0,0 12,17,1 w;B -5,-1,0 3,9,43 a;B 5,-1,0 3,9,43 a;BOLTSX -7 -1 -15/-5/5/15;BOLTSX 7 -1 -15/-5/5/15;B 0,-12,0 34,5,51 s
elastic_rail_fastener|탄성 레일 체결 클립|BC7752|668F94|둥글게 두 번 휜 강철 클립과 레일 발을 누르는 두 접점|B 0,-14,0 51,5,42 s;B -10,-8,0 15,7,21 d;T -22,-7,-11/-22,7,-11/-12,14,-11/0,8,-11/0,0,-11/11,-1,-11/19,7,-11/19,10,5/9,13,11/-3,6,11/-3,-4,11 3 a;B 4,-10,0 33,3,37 m;O -15,-4,0 3 1 m xz
ribbed_rail_baseplate|리브형 레일 받침판|8C7FA4|D2AD65|경사진 레일 좌면·양옆 리브와 네 고정 볼트 자리|B 0,-4,0 61,7,43 a;B -18,3,0 7,10,39 m;B 18,3,0 7,10,39 m;B 0,1,0 27,4,39 s;O -26,0,-14 3 1 d xz;O 26,0,-14 3 1 d xz;O -26,0,14 3 1 d xz;O 26,0,14 3 1 d xz;B 0,-9,0 49,3,31 d
railway_buffer_stop|철도 차막이|B96951|71969C|레일 끝의 굵은 가로 완충대와 뒤쪽 삼각 버팀 구조|TIES 0 0 4 56 57;RAIL -15,0,0 66 m;RAIL 15,0,0 66 m;R -22,-2,-20 -22,25,13 4 a;R 22,-2,-20 22,25,13 4 a;R -22,0,29 -22,25,13 3 m;R 22,0,29 22,25,13 3 m;B 0,25,15 65,14,11 s;E -20,25,23 8,7,3 d;E 20,25,23 8,7,3 d;B 0,28,22 14,9,2 r
rail_derail_device|철도 탈선기|C7A74B|65869B|굴러가는 차량이 보호 구간에 진입하지 않도록 이탈시키는 레일 위 쐐기와 회전 잠금 암|RAIL 0,-4,0 73 m;B 0,6,8 25,9,27 a;P 0 17 -11,3/11,3/11,18/-11,8 s;R -13,3,0 -26,3,0 2 m;O -28,3,0 5 1 m yz;R -27,3,0 -27,23,0 1.5 m;E -27,25,0 4,3,4 a;B 0,-17,0 44,5,48 d
track_circuit_bond|궤도 회로 본드선|4D9F9C|C8A86A|레일 접속부 양끝에 붙은 두 단자와 유연하게 휘어진 전기 연결선|RAIL 0,0,0 76 m;B -7,-2,-25 5,7,10 a;B -7,-2,25 5,7,10 a;T -9,-1,-25/-20,-1,-16/-23,-1,0/-20,-1,16/-9,-1,25 1.7 t;T -9,1,-25/-25,1,-12/-27,1,9/-9,1,25 1.3 m;B 0,-13,-24 35,4,12 s;B 0,-13,24 35,4,12 s
rail_axle_counter|철도 차축 계수 센서|6C83AE|D2B064|레일 양쪽에 고정된 두 센서 헤드와 아래로 빠지는 케이블|RAIL 0,0,0 64 m;B -12,1,4 13,12,21 a;B 12,1,4 13,12,21 a;R -18,-1,-4 18,-1,-4 2 m;R -18,-1,12 18,-1,12 2 m;B -19,3,4 2,5,12 d;B 19,3,4 2,5,12 d;T -14,-4,14/-26,-12,20/-30,-13,34 1.2 s;B -30,-13,35 10,7,11 s
rail_balise|열차 위치 발리스|D4B148|6A9BA0|침목 사이의 낮고 넓은 유도 송수신판과 네 모서리 고정쇠|B 0,0,0 53,9,34 a;B 0,5,0 42,2,25 s;R -18,7,-8 18,7,-8 .7 a;R -18,7,0 18,7,0 .7 a;R -18,7,8 18,7,8 .7 a;B -31,-5,0 12,4,28 m;B 31,-5,0 12,4,28 m;O -33,-2,0 3 1 d xz;O 33,-2,0 3 1 d xz;B 0,-9,0 76,4,16 t
rail_semaphore_signal|철도 완목 신호기|C46C57|D5C79F|긴 기둥 위 회전 신호 날개·색유리 원판과 아래 조작 연결봉|R -13,-43,0 -13,37,0 3 m;B -13,37,0 12,8,11 d;B 9,37,0 39,7,3 a;B 17,37,2 6,7,1 w;O -12,29,0 10 2 d xy;E -17,29,2 4,4,1 r;E -8,25,2 4,4,1 v;R -18,-33,-3 -18,29,-3 1 s;R -4,-42,-5 -4,29,-5 1 m;R -4,-30,-5 -13,-30,-5 .8 m;R -4,-15,-5 -13,-15,-5 .8 m;R -4,0,-5 -13,0,-5 .8 m;R -4,15,-5 -13,15,-5 .8 m;B -13,-45,0 31,4,25 s
rail_signal_gantry|철도 신호 가대|819E9A|D0AD65|두 기둥 사이 격자 가로보와 매달린 서로 다른 신호 헤드|R -35,-32,0 -35,24,0 3 a;R 35,-32,0 35,24,0 3 a;R -38,26,-5 38,26,-5 2 m;R -38,36,-5 38,36,-5 2 m;R -35,26,-5 -20,36,-5 1 s;R -20,36,-5 -5,26,-5 1 s;R -5,26,-5 10,36,-5 1 s;R 10,36,-5 25,26,-5 1 s;R 25,26,-5 37,36,-5 1 s;B -18,11,2 12,24,9 d;B 18,14,2 17,19,9 d;E -18,16,8 3,3,1 v;E -18,6,8 3,3,1 r;E 13,14,8 3,3,1 r;E 23,14,8 3,3,1 w;B -35,-35,0 21,4,25 s;B 35,-35,0 21,4,25 s
rail_check_rail|철도 가드 레일|A07C52|6F99A6|주행 레일 안쪽의 짧은 보조 레일과 양끝의 벌어진 유도부|TIES 0 0 5 48 71;RAIL 0,0,0 82 m;RAILPATH -18,0,-38/-12,0,-26/-12,0,26/-18,0,38 a;R -14,-3,-20 3,-3,-20 1.2 s;R -14,-3,20 3,-3,20 1.2 s;B -9,-10,0 26,4,31 d
catenary_cantilever_mast|전차선 가동 브래킷 지지주|6C93A8|C6AA78|긴 지지주에서 사선으로 뻗는 지지 팔·애자와 조가선|R -27,-42,0 -27,41,0 3 m;R -25,27,0 32,27,0 2 a;R -25,42,0 25,27,0 1.3 m;INSULATOR -17,27,0 x 13 5 s;R 25,27,0 25,12,0 1 s;R 25,12,0 35,9,0 1.2 a;T 35,9,-28/35,9,28 1 t;B -27,-45,0 27,5,27 s;B -27,-11,0 8,5,7 a
catenary_section_insulator|전차선 구분 애자|A47C98|C5B78B|두 접촉선 사이 절연 막대·아래로 이어지는 평행 주행 금속띠|INSULATOR 0,7,0 z 55 6 a;R -11,-4,-34 -11,-4,34 1.2 m;R 11,-4,-34 11,-4,34 1.2 m;R -11,-4,-34 0,7,-27 1.2 s;R 11,-4,-34 0,7,-27 1.2 s;R -11,-4,34 0,7,27 1.2 s;R 11,-4,34 0,7,27 1.2 s;R 0,7,-27 0,7,-44 1.5 t;R 0,7,27 0,7,44 1.5 t
catenary_tension_weights|전차선 장력 조정 추|9DAB78|D4BB81|도르래를 거친 강선 끝의 여러 원판 추와 수직 안내 봉|R -15,-40,0 -15,37,0 3 m;O -5,32,0 11 1.5 a xy;R -15,30,0 -5,32,0 2 m;T 7,44,0/7,33,0/6,21,0/0,12,0 1 t;R 0,13,0 0,-35,0 1.6 m;WEIGHTS 0 -27 0 13 7 5 s;R -17,-37,0 17,-37,0 2 m;R 17,-37,0 17,18,0 1.5 a;B -15,-43,0 27,5,25 s
third_rail_assembly|전력 공급 제3궤조|69A9A3|D7BC7E|작은 지지 애자 위 옆으로 놓인 전력 레일과 덮개 단면|RAIL 0,0,0 79 m;B 0,13,0 23,3,82 a;B -11,9,0 3,9,82 a;INSULATOR 0,-19,-25 y 16 6 s;INSULATOR 0,-19,25 y 16 6 s;B 0,-30,-25 29,4,17 m;B 0,-30,25 29,4,17 m
rail_impedance_bond|철도 임피던스 본드|8B789F|CBB373|뚜껑을 연 철심 코일 상자·굵은 양측 단자와 중앙 귀선 연결|B 0,-14,0 60,5,41 a;B -28,-2,0 4,21,41 a;B 28,-2,0 4,21,41 a;B 0,-2,-18 54,21,4 a;B -11,-4,0 15,14,28 m;B 11,-4,0 15,14,28 m;O -11,0,0 8 2 t yz;O 11,0,0 8 2 t yz;R -31,0,0 -43,0,0 3 s;R 31,0,0 43,0,0 3 s;R 0,-4,18 0,-4,33 3 m;B 0,17,-21 58,24,4 s
rail_switch_heater|분기기 융설 히터|C09555|6B999B|레일 발 안쪽의 긴 발열 막대·고정 클립과 방수 전원 연결함|RAIL 0,0,0 85 m;R -8,-4,-34 -8,-4,34 1.6 a;B -9,-2,-22 5,4,5 m;B -9,-2,0 5,4,5 m;B -9,-2,22 5,4,5 m;B -26,-6,-31 21,14,19 s;T -8,-4,-34/-15,-4,-43/-26,-7,-40 1 d;B 0,-12,0 29,3,18 t
rail_lubricator|레일 도유 장치|6D9E78|D2B977|윤활 저장함에서 레일 옆 도포 바까지 이어지는 펌프와 호스|B -21,-3,0 29,31,33 a;B -21,15,0 31,4,35 s;E -21,18,0 6,3,6 d;RAIL 22,0,0 73 m;B 15,-1,0 6,8,31 s;R 13,3,-12 20,3,-12 1 t;R 13,3,0 20,3,0 1 t;R 13,3,12 20,3,12 1 t;T -5,-9,6/1,-14,17/12,-9,18/15,-3,10 1.3 d;B -21,-22,0 41,5,41 m
hot_axlebox_detector|차축 베어링 과열 검지기|B47783|74A5A8|레일 옆에서 차축 하부를 향하는 두 광학 검지 창과 배선함|RAIL -19,0,0 76 m;RAIL 19,0,0 76 m;B -32,-7,0 15,16,29 a;B 32,-7,0 15,16,29 a;F -39,2,-11/-25,8,-11/-25,8,11/-39,2,11 s;F 39,2,-11/25,8,-11/25,8,11/39,2,11 s;E -29,7,0 4,1,6 d;E 29,7,0 4,1,6 d;B 0,-15,0 57,4,17 m;T -32,-10,14/0,-17,22/32,-10,14 1 d
wheel_impact_detector|차륜 충격 하중 검지 구간|7398AF|D4B36A|두 주행 레일 아래 늘어선 계측 지지대와 작은 스트레인 센서|RAIL -17,3,0 82 m;RAIL 17,3,0 82 m;B -17,-11,-27 17,8,12 a;B 17,-11,-27 17,8,12 a;B -17,-11,0 17,8,12 a;B 17,-11,0 17,8,12 a;B -17,-11,27 17,8,12 a;B 17,-11,27 17,8,12 a;B 0,-19,-27 65,5,15 s;B 0,-19,0 65,5,15 s;B 0,-19,27 65,5,15 s;B -27,-8,-27 5,5,6 b;B 27,-8,0 5,5,6 b;B -27,-8,27 5,5,6 b;B 38,-15,28 12,15,19 d
mechanical_interlocking_frame|철도 기계식 연동 레버대|9B7654|72999D|색이 다른 긴 레버와 아래 서로 물리는 잠금 봉·톱니 판|B 0,-29,0 74,7,45 s;LEVERBANK;R -31,-22,-12 31,-22,-12 2 m;R -31,-17,0 31,-17,0 2 m;B 0,-12,-16 63,4,9 m;B -31,-39,0 5,13,37 a;B 31,-39,0 5,13,37 a
platform_screen_door|승강장 안전문|69A3AE|C8B781|중앙에서 양옆으로 열리는 두 문·큰 창과 위쪽 구동 레일|B -34,0,0 5,71,8 m;B 34,0,0 5,71,8 m;B 0,37,0 73,8,11 a;B 0,-36,0 73,5,11 s;B -16,-15,0 29,31,5 a;B 16,-15,0 29,31,5 a;WINDOWFRAME -16 16 28 30 b;WINDOWFRAME 16 16 28 30 b;R -2,-29,4 -2,31,4 .8 s;R 2,-29,4 2,31,4 .8 s;B -16,2,4 26,3,1 s;B 16,2,4 26,3,1 s;E -24,38,8 2,2,1 r;E 24,38,8 2,2,1 v
rail_trip_stop|열차 자동 정지 트립 암|BC9A48|6D98A6|레일 옆 구동함 위로 솟은 짧은 접촉 암과 회전축|RAIL 19,-5,0 76 m;B -8,-8,0 33,14,39 a;B -8,0,0 35,4,41 s;R -23,3,0 -4,3,0 4 m;R -17,3,0 -17,26,0 3 a;B -17,29,0 21,8,7 s;B -8,-18,0 43,5,47 m;T -21,-8,-17/-35,-14,-23/-35,-14,-37 1 d
railway_turntable|철도 회전대|9D7A6A|6B9EA5|원형 피트 가장자리 안에서 회전하는 선로 다리와 양끝 난간|O 0,-8,0 38 3 a xz;C 0,-12,0 37 4 d;B 0,-3,0 24,6,79 s;RAIL -8,5,0 78 m;RAIL 8,5,0 78 m;R -17,0,-35 -17,14,-35 1 m;R -17,14,-35 -17,14,35 1 m;R -17,14,35 -17,0,35 1 m;R 17,0,-35 17,14,-35 1 m;R 17,14,-35 17,14,35 1 m;R 17,14,35 17,0,35 1 m;C 0,-4,0 8 8 m
rail_transfer_table|철도 횡이동대|6CA193|D2B37A|평행한 횡단 레일 위를 가로로 옮기는 긴 차량 탑재 플랫폼|B 0,-14,0 74,4,71 d;RAILPATH -34,-5,-26/34,-5,-26 m;RAILPATH -34,-5,26/34,-5,26 m;B 9,0,0 29,5,73 a;RAIL 0,8,0 72 m;RAIL 18,8,0 72 m;B 26,8,24 10,19,17 s;R -7,4,-31 -7,18,-31 1 m;R -7,18,-31 -7,18,31 1 m;R -7,18,31 -7,4,31 1 m;O 0,-1,-26 4 1 d yz;O 18,-1,26 4 1 d yz
steam_rail_water_crane|증기 기관차 급수주|769894|D1B483|높은 회전 급수 관·가로 스파우트와 매달린 유연 급수 호스|R -18,-37,0 -18,25,0 6 a;R -18,25,0 21,25,0 5 a;R 21,25,0 28,18,0 4 a;T 28,18,0/31,7,0/28,-12,0 4 d;O -18,-16,0 10 1.5 s yz;R -18,-16,-10 -18,-16,10 1 m;R -18,-26,0 -18,-26,17 2 m;B -18,-42,0 35,5,31 s;T -18,33,0/0,36,0/19,29,0 1 m
'''
DATA={}
for row in ROWS.strip().splitlines():
    k,n,a,s,feature,recipe=row.split('|');assert k not in DATA
    DATA[k]=(n,a,s,feature,recipe)
SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b15_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
SUBJECT_THEMES=MappingProxyType({k:'railway_infrastructure' for k in DATA})
EVENT_KINDS={}
SOURCE_INFO={k:{'kind':'authored_structural_interpretation','topic_fit':v[3],
    'source':'47차 자체 제작 철도 선로·운행 설비 메시','license':'프로젝트 라이선스',
    'references':['https://www.networkrail.co.uk/our-work/looking-after-the-railway/track/','https://www.voestalpine.com/railway-systems/en/products/turnout-systems/turnouts/','https://www.mobility.siemens.com/global/en/portfolio/rail-infrastructure/components/wayside-components/axle-counting-systems.html','https://www.macton.com/transfer-tables/'],
    'note':'식별 구조를 표현한 창작 픽셀 모형입니다. 실제 시공 도면·신호 현시표·운영 지침이 아니며 모든 국가의 설비가 같은 외형이라고 주장하지 않습니다.'} for k,v in DATA.items()}

def rail(b,p,length,c):
    x,y,z=p;b.B((x,y+5,z),(10,4,length),c);b.B((x,y-1,z),(3,9,length),c);b.B((x,y-7,z),(14,3,length),c)

def railpath(b,points,c):
    for p,q in zip(points[:-1],points[1:]):
        dx=q[0]-p[0];dz=q[2]-p[2];length=math.hypot(dx,dz);start=len(b.parts)
        rail(b,(0,0,0),length,c);_pose(b,start,0,0,math.atan2(dx,dz))
        for mesh,*_ in b.parts[start:]:mesh[0][:,:3]+=(np.array(p)+q)/2

def special(b,command):
    a=command.split();op=a[0];vec=lambda s:tuple(map(float,s.split(',')))
    if op=='FROGNOSE':
        start=len(b.parts);b.P([(-3,-13),(3,-13),(9,31),(-9,31)],11,'a');_pose(b,start,0,math.pi/2,0)
    elif op=='DIAMOND':
        for x in (-13,13):
            centers=sorted(.55*x+offset for offset in (-12,12));cuts=[(-42,centers[0]-3.5),(centers[0]+3.5,centers[1]-3.5),(centers[1]+3.5,42)]
            for first,last in cuts:railpath(b,[(x,0,first),(x,0,last)],'m')
        for offset in (-12,12):
            for first,last in ((-42,-16.5),(-9.5,9.5),(16.5,42)):
                railpath(b,[(first,0,.55*first+offset),(last,0,.55*last+offset)],'m')
        for x in (-13,13):
            for offset in (-12,12):b.B((x,-6,.55*x+offset),(15,4,14),'a')
    elif op=='RAIL':rail(b,vec(a[1]),float(a[2]),a[3])
    elif op=='RAILPATH':railpath(b,[vec(x) for x in a[1].split('/')],a[2])
    elif op=='TIES':
        x,z,n,width,length=map(float,a[1:])
        for zz in np.linspace(-length/2,length/2,int(n)):b.B((x,-12,z+zz),(width,5,7),'t')
    elif op=='BOLTSX':
        x,y=map(float,a[1:3])
        for z in map(float,a[3].split('/')):b.E((x,y,z),(2,2.8,2.8),'m')
    elif op=='INSULATOR':
        p=vec(a[1]);axis=a[2];length,r=map(float,a[3:5]);c=a[5];start=len(b.parts)
        b.C((0,0,0),r*.45,length,'m')
        for yy in np.linspace(-length/2+2,length/2-2,max(3,int(length/5))):b.C((0,yy,0),r,1.6,c)
        _pose(b,start,math.pi/2 if axis=='x' else 0,math.pi/2 if axis=='z' else 0,0)
        for mesh,*_ in b.parts[start:]:mesh[0][:,:3]+=p
    elif op=='WEIGHTS':
        x,y,z,r,n,step=map(float,a[1:7]);c=a[7]
        for j in range(int(n)):b.C((x,y+j*step,z),r,step*.7,c)
    elif op=='LEVERBANK':
        colors=('r','b','w','d','b','r')
        for j,x in enumerate(np.linspace(-26,26,6)):
            zz=-8 if j%2 else 8;b.R((x,-23,0),(x,20,zz),1.6,colors[j]);b.R((x,20,zz),(x,30,zz),2,'d');b.O((x,-21,0),5,1,'m','yz');b.B((x,-10,-15),(5,4,25),'m')
    elif op=='WINDOWFRAME':
        x,y,w,h=map(float,a[1:5]);c=a[5];b.B((x,y,0),(w-3,h-3,1.8),c)
        b.B((x-w/2,y,0),(2,h,5),'m');b.B((x+w/2,y,0),(2,h,5),'m');b.B((x,y-h/2,0),(w,2,5),'m');b.B((x,y+h/2,0),(w,2,5),'m')
    else:_command(b,command)

POSES={'railway_crossing_frog':(.0,.71,-.3),'insulated_rail_joint':(.07,.40,-.58),
       'elastic_rail_fastener':(.0,.43,.32),'ribbed_rail_baseplate':(.03,.65,-.27),
       'track_circuit_bond':(.02,.60,-.5),'catenary_section_insulator':(.12,.39,.35)}

def geometry(spec,color,base_parts=None):
    n,a,s,feature,recipe=DATA[spec.key];b=_Builder(_linear(a))
    b.colors.update(a=_linear(a),s=_linear(s),m=_linear('B9C8CB'),d=_linear('29353B'),w=_linear('E5DFCE'),t=_linear('A17D57'),r=_linear('C86C55'),b=_linear('709EB4'),v=_linear('8DB793'),g=_linear('D4B45F'))
    for command in recipe.split(';'):special(b,command.strip())
    _pose(b,0,*POSES.get(spec.key,(.04,.43,-.28)))
    return [(mesh,c,.72 if tuple(c)==b.colors['m'] else .02,.28 if tuple(c)==b.colors['m'] else .65) for mesh,c,_,__ in b.parts]
