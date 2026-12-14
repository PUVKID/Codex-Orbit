"""Individually authored instruments for weather and atmospheric observations."""
from types import MappingProxyType
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_objects_b02_46 import _Builder
from decade_objects_b08_46 import _linear,_pose

ROWS=r'''
weather_wind_vane|풍향계|C67545|68A3AD|수직 회전축 위 화살촉·넓은 꼬리 날개와 아래 방향 지시 십자
weather_stevenson_screen|백엽상|93B8B0|D1AB60|네 다리 위 겹지붕·통풍 루버와 안쪽 관측 공간
weather_radiosonde|라디오존데|D5AC53|538CAB|단열 센서 상자의 가는 안테나·돌출 센서 암과 매다는 고리
weather_sounding_balloon|기상 관측 기구|CDA0BA|6CA8A0|부풀어 오른 고무 기구 아래 목·현수선과 접힌 낙하산
weather_ceilometer|레이저 운고계|589B93|CDBF7F|비스듬히 열린 큰 광학 창 두 개와 햇빛 가림 덮개가 있는 하우징
weather_laser_disdrometer|레이저 강수 입자계|AF7555|72A4B1|마주 보는 송광·수광 헤드 사이 열린 낙하 입자 측정 틈
weather_visibility_transmissometer|시정 투과계|717FAC|CEAB67|멀리 떨어져 마주 선 두 광학 탑과 긴 광학 기준 거리
weather_freezing_rain_sensor|착빙 감지기|B1A574|6A8EA3|가느다란 진동 감지봉과 아래 전자부·원뿔형 빗물 흘림부
weather_electric_field_mill|대기 전기장계|7BA7A5|C99A67|방사형 회전 차폐판 아래 교대로 드러나는 고정 감지 전극
weather_lightning_direction_finder|낙뢰 방향 탐지기|AB83AC|719E7D|서로 직교한 두 루프 안테나와 수직 전기장 안테나
weather_sunshine_recorder|캠벨 스토크스 일조계|BD985D|6E9EA8|유리 구체를 둘러싼 곡선 기록지 받침과 기울기 조절 발
weather_pyranometer|전천 일사계|BD7B68|7196B7|수평 원판의 이중 유리 돔·검은 감지면과 수평 조절 나사
weather_pyrheliometer|직달 일사계|6F9BA8|C4A969|태양을 향하는 긴 시준관과 작은 조준핀·회전 지지대
weather_net_radiometer|순복사계|9E83AB|71A994|수평 팔의 위·아래를 보는 장파·단파 감지면 네 개
weather_all_sky_camera|전천 카메라|629C9C|D0AA6A|위로 열린 어안 렌즈·두꺼운 방수 돔과 둥근 카메라 받침
weather_sun_photometer|태양 광도계|C09862|718DB3|여러 시준관이 모인 광학 헤드와 두 축 추적 받침
weather_brewer_spectrophotometer|브루어 분광 광도계|8DA77E|B686AA|길쭉한 광학함의 접힌 광로·회절격자와 회전 입사 프리즘
weather_aerosol_nephelometer|에어로졸 산란계|B8775D|7B9EAA|긴 시료 통로 옆 직각 수광부와 양끝 공기 유입·배출관
weather_aethalometer|검댕 흡광계|777FB1|C0A35D|두 필터 릴 사이 측정점·광원 헤드와 전면의 기록 화면
weather_high_volume_sampler|고용량 대기 시료 채취기|83A39B|C78F68|높이 뜬 우산형 덮개 아래 넓은 필터 면·흡인 팬과 받침함
weather_cascade_impactor|다단 관성 충돌 채취기|C19867|7895AE|서로 분리되는 다단 원판과 노즐·입자 포집판의 단면
weather_deposition_collector|습식 건식 침적 채취기|A881A1|71A598|나란한 두 수집 통 중 하나를 덮는 이동 뚜껑과 강수 감지판
weather_evaporation_pan|증발 접시|B18E68|6FA3B2|얕고 넓은 물통 안 고요한 우물·수위 훅과 아래 통풍 받침
weather_dew_collector|이슬 포집기|729CAA|C6A66B|밤하늘을 향한 경사 복사 냉각판과 아래 물받이 홈·수집병
weather_snow_pillow|스노 필로|A7A77B|8099BA|얇고 넓은 밀폐 압력 패드·연결관과 수직 압력 기록함
weather_snow_stake|적설 표척|C08762|739CA2|눈 위에 세운 넓은 세로 눈금판과 높이별 교대 표식
weather_snow_core_sampler|적설 코어 채취기|6C8DAE|C5AA73|분리형 긴 중공 채취관·톱니 절단 끝과 옆의 매다는 저울
weather_assmann_psychrometer|아스만 통풍 건습계|A59D70|8094AF|평행한 두 온도관의 반사 보호관과 위쪽 흡인 팬
weather_hair_hygrograph|모발 자기 습도계|9F789D|B3A16D|모발 다발의 지렛대가 펜으로 회전 원통에 기록하는 열린 함
weather_wind_profiler_radar|상층 바람 프로파일러|709C87|BD8E68|낮은 격자 반사면 위 다수의 교차 다이폴 소자 배열
weather_sodar_array|소다 음향 탐측기|9A83AC|6CA4A0|방음 벽 안 서로 다른 방향을 향한 세 음향 혼과 중앙 전자부
'''
DATA={}
for row in ROWS.strip().splitlines():
    k,n,a,s,f=row.split('|');assert k not in DATA;DATA[k]=(n,a,s,f)
SUBJECTS=MappingProxyType({k:ObjectSpec(k,v[0],'특집','decade_objects_b16_'+k,'#'+v[1],1,1,32,40,v[3]) for k,v in DATA.items()})
COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
FEATURES=MappingProxyType({k:v[3] for k,v in DATA.items()})
SUBJECT_THEMES=MappingProxyType({k:'atmospheric_instruments' for k in DATA})
EVENT_KINDS={}
REFERENCES=['https://www.weather.gov/asos/TechnicalOverview.html','https://gml.noaa.gov/grad/instruments.html','https://gmd-int.cmdl.noaa.gov/aero/instrumentation/inst_desc.html','https://weather.metoffice.gov.uk/guides/observations/how-we-measure-sunshine','https://www.nrcs.usda.gov/resources/education-and-teaching-materials/water-and-climate-data-collection-and-stewardship']
SOURCE_INFO={k:{'kind':'authored_instrument_interpretation','topic_fit':v[3],'source':'47차 자체 제작 기상·대기 관측 장비 메시','license':'프로젝트 라이선스','references':REFERENCES,'visual_convention':'주요 구조를 설명하는 단순화 모형입니다. 색은 부품 구별용이며 특정 제조사의 제품·정확한 설치 간격·측정 결과를 재현하지 않습니다.'} for k,v in DATA.items()}

def base(b,width=36,depth=30,y=-29):b.B((0,y,0),(width,4,depth),'s')
def pipe(b,p,r,h,wall=1.5,c='m'):
    b.L(p,[(r,-h/2),(r,h/2),(r-wall,h/2),(r-wall,-h/2),(r,-h/2)],c)
def rodpath(b,points,r=1,c='m'):
    for p,q in zip(points,points[1:]):b.R(p,q,r,c)
def tripod(b,y=-26,top=-3,spread=18):
    for t in (0,math.tau/3,math.tau*2/3):b.R((0,top,0),(spread*math.cos(t),y,spread*math.sin(t)),1.7,'m')
def rotated(b,fn,angles,offset=(0,0,0)):
    first=len(b.parts);fn();x,y,z=angles;_pose(b,first,z,x,y)
    for (v,ix),*rest in b.parts[first:]:v[:,:3]+=offset
def panel(b,y=-3):
    b.B((0,y,0),(36,3,27),'a')
    for x in (-15,15):b.B((x,y+8,0),(3,17,27),'a')
    b.B((0,y+8,-12),(29,17,3),'a')

def geometry(spec,color,base_parts=None):
    name,main,secondary,feature=DATA[spec.key];b=_Builder(_linear(main))
    b.colors.update(a=_linear(main),s=_linear(secondary),m=_linear('B5C4CB'),w=_linear('E4E1D3'),d=_linear('233540'),v=_linear('91C5CD'),r=_linear('C46D58'),g=_linear('D3B86F'))
    k=spec.key
    if k=='weather_wind_vane':
        base(b,28,25);b.R((0,-27,0),(0,27,0),1.7);b.C((0,25,0),3,5,'s');b.R((-29,27,0),(23,27,0),1.3,'m')
        rotated(b,lambda:b.P([(-30,-4),(-30,4),(-41,0)],2,'a'),(0,0,0),(0,27,0))
        b.B((22,27,0),(18,16,2),'s');b.R((-18,5,0),(18,5,0),.8);b.R((0,5,-18),(0,5,18),.8)
        b.E((0,5,20),(2,3,1),'r')
    elif k=='weather_stevenson_screen':
        for x in (-19,19):
            for z in (-14,14):b.B((x,-21,z),(3,31,3),'s')
        b.B((0,-5,0),(44,4,34),'w');b.B((0,29,0),(51,3,41),'w');b.B((0,34,0),(55,3,45),'a')
        for y in range(1,27,5):
            b.B((0,y,-16),(43,2,3),'w');b.B((0,y,16),(43,2,3),'w');b.B((-21,y,0),(3,2,30),'w');b.B((21,y,0),(3,2,30),'w')
        b.B((0,12,17),(2,29,2),'s');b.E((4,12,19),(1.5,1.5,1),'m')
    elif k=='weather_radiosonde':
        b.B((0,-7,0),(28,35,21),'w');b.B((0,-10,12),(19,17,2),'a');b.O((0,14,0),5,1,'m','xy')
        rodpath(b,[(8,10,0),(24,21,0),(29,33,0)],1,'s');b.E((29,34,0),(2,3,1),'v');b.R((-7,-25,0),(-11,-44,0),.55,'m')
        b.B((0,-4,-12),(25,5,3),'s')
    elif k=='weather_sounding_balloon':
        b.E((0,18,0),(24,28,24),'a');b.L((0,-12,0),[(8,0),(5,-7),(2,-13),(0,-13)],'a')
        b.R((0,-25,0),(0,-34,0),.5,'w')
        rotated(b,lambda:b.P([(-10,0),(0,-14),(10,0)],1.5,'s'),(0,0,0),(0,-36,0))
        b.R((0,-49,0),(0,-58,0),.5,'m')
    elif k=='weather_ceilometer':
        base(b,41,31);b.B((0,-5,0),(30,43,23),'a')
        rotated(b,lambda:b.B((0,0,0),(34,3,29),'s'),(.3,0,0),(0,19,0))
        for x in (-8,8):b.E((x,18,3),(6,2,6),'d');b.O((x,19,3),6,.6,'m','xz')
        b.B((0,24,-12),(38,3,9),'w');b.B((0,-13,13),(16,6,1),'w')
    elif k=='weather_laser_disdrometer':
        base(b,66,22);b.B((0,-13,0),(62,10,18),'a')
        for side in (-1,1):
            b.B((side*24,2,0),(14,29,18),'s');b.E((side*16,4,0),(1,6,6),'d');b.B((side*25,18,0),(19,3,23),'a')
        b.R((28,-18,0),(28,-27,0),2);b.E((0,8,0),(1,2,1),'v');b.E((4,-1,-2),(1,1.5,1),'v')
    elif k=='weather_visibility_transmissometer':
        b.B((0,-26,0),(88,3,27),'s')
        for side in (-1,1):
            x=side*35;b.B((x,-24,0),(15,3,23),'w');b.R((x,-23,0),(x,8,0),2.3)
            b.R((x-side*9,11,0),(x+side*6,11,0),6,'a');b.E((x-side*10,11,0),(1,4,4),'d');b.B((x,18,0),(18,2,17),'w')
    elif k=='weather_freezing_rain_sensor':
        base(b,26,24);b.C((0,-15,0),10,21,'a');b.L((0,0,0),[(13,-4),(7,8),(0,8)],'s');b.R((0,8,0),(0,32,0),1.5)
        b.C((0,-28,0),4,7,'m');b.B((0,-12,11),(9,6,2),'w')
    elif k=='weather_electric_field_mill':
        tripod(b);b.C((0,1,0),18,9,'a');b.C((0,8,0),6,4,'s')
        for j in range(8):
            t=math.tau*j/8;p=[(5*math.cos(t-.16),5*math.sin(t-.16)),(18*math.cos(t-.16),18*math.sin(t-.16)),(18*math.cos(t+.16),18*math.sin(t+.16)),(5*math.cos(t+.16),5*math.sin(t+.16))]
            first=len(b.parts);b.P(p,1.5,'m' if j%2 else 'd');_pose(b,first,0,math.pi/2,0)
            for (v,ix),*rest in b.parts[first:]:v[:,1]+=11 if j%2 else 6
        b.R((0,1,0),(0,16,0),1.3,'m')
    elif k=='weather_lightning_direction_finder':
        base(b,29,27);b.C((0,-16,0),8,18,'a');b.R((0,-7,0),(0,32,0),1,'m')
        for plane in ('xy','yz'):b.O((0,8,0),18,1.5,'s',plane)
        b.R((0,26,0),(0,40,0),.7,'m')
    elif k=='weather_sunshine_recorder':
        base(b,42,30);b.C((0,-21,0),13,10,'s');b.E((0,5,0),(16,16,16),'v')
        for y in (-5,5):
            points=[(23*math.cos(t),y,23*math.sin(t)) for t in np.linspace(.12,math.pi-.12,30)];rodpath(b,points,1.5,'g')
        for t in np.linspace(.12,math.pi-.12,14):b.R((23*math.cos(t),-5,23*math.sin(t)),(23*math.cos(t),5,23*math.sin(t)),1,'w')
        b.R((-20,-20,0),(-20,4,0),2);b.R((20,-20,0),(20,4,0),2)
    elif k=='weather_pyranometer':
        b.C((0,-6,0),24,5,'w');b.C((0,-1,0),13,5,'a');b.E((0,5,0),(11,8,11),'v');b.C((0,0,0),7,1.2,'d')
        for j in range(3):t=j*math.tau/3;x=19*math.cos(t);z=19*math.sin(t);b.R((x,-16,z),(x,-6,z),1.4,'m');b.E((x,-17,z),(3,1,3),'s')
        b.R((21,-6,0),(32,-6,0),2,'s')
    elif k=='weather_pyrheliometer':
        base(b);b.C((0,-18,0),9,16,'a');b.R((-9,-6,0),(9,-6,0),3,'s')
        rotated(b,lambda:(pipe(b,(0,0,0),7,56,2,'m'),b.C((0,-29,0),8,3,'a'),b.R((8,-21,0),(8,22,0),.6,'s')),(.6,0,-.65),(0,9,0))
    elif k=='weather_net_radiometer':
        base(b,26,24);b.R((0,-27,0),(0,7,0),2,'s');b.B((0,9,0),(65,4,11),'a')
        for x in (-24,24):
            b.C((x,13,0),9,3,'m');b.E((x,17,0),(7,5,7),'v');b.C((x,4,0),9,3,'w');b.E((x,1,0),(7,4,7),'d')
        b.R((0,-18,0),(15,-21,6),1,'m')
    elif k=='weather_all_sky_camera':
        b.C((0,-12,0),20,22,'a');b.C((0,0,0),25,4,'s');b.E((0,9,0),(20,16,20),'v');b.E((0,15,0),(8,5,8),'d');b.E((0,17,0),(4,2,4),'m')
        for x in (-15,15):b.B((x,-27,0),(5,9,28),'s')
    elif k=='weather_sun_photometer':
        tripod(b);b.C((0,-3,0),11,12,'a');b.B((0,8,0),(31,10,20),'s')
        rotated(b,lambda:(b.C((0,0,0),14,15,'a'),*[pipe(b,(x,13,z),3,14,1,'m') for x,z in ((-7,0),(7,0),(0,-7),(0,7))]),(.5,0,-.3),(0,15,0))
    elif k=='weather_brewer_spectrophotometer':
        base(b,62,35);b.B((0,-9,0),(56,24,31),'a');b.B((0,6,-13),(56,3,6),'s');b.B((0,6,13),(56,3,6),'s')
        for x in (-15,3,20):b.B((x,5,0),(3,14,18),'m')
        b.E((3,12,0),(7,2,6),'v');b.R((-26,10,0),(-37,27,0),6,'w');b.R((-37,27,0),(-30,32,0),4,'s')
        for x in range(-21,24,5):b.R((x,-4,16),(x,0,16),.6,'s')
    elif k=='weather_aerosol_nephelometer':
        b.R((-31,0,0),(31,0,0),9,'a');b.R((0,0,0),(0,0,24),6,'s');b.E((0,0,25),(4,4,1),'d')
        rodpath(b,[(-32,0,0),(-40,0,0),(-40,18,0)],2,'m');rodpath(b,[(32,0,0),(40,0,0),(40,-15,0)],2,'m')
        for x in (-20,20):b.B((x,-13,0),(7,11,25),'m')
        b.B((0,12,0),(19,6,13),'w')
    elif k=='weather_aethalometer':
        panel(b,-17);b.B((0,-3,13),(35,24,3),'a');b.B((-8,2,16),(14,8,1),'d');b.B((9,-5,16),(8,5,1),'s')
        for x in (-10,10):b.O((x,0,0),7,2,'w','xz');b.C((x,0,0),2,5,'m')
        b.B((0,2,0),(13,1,4),'w');b.B((0,7,0),(6,8,7),'s');b.E((0,2,4),(2,1,1),'d')
        rodpath(b,[(-15,3,-9),(-23,16,-9),(-23,22,0)],1.1,'m')
    elif k=='weather_high_volume_sampler':
        base(b,40,34);b.B((0,-12,0),(30,25,24),'a');b.B((0,3,0),(35,4,28),'m');b.B((0,7,0),(27,1,20),'w')
        for x in (-17,17):b.R((x,5,-10),(x,24,-10),1.1,'m')
        rotated(b,lambda:b.P([(-26,0),(0,11),(26,0)],36,'s'),(0,0,0),(0,24,0))
        for x in range(-9,12,5):b.B((x,-12,13),(2,13,1),'d')
    elif k=='weather_cascade_impactor':
        base(b,36,31)
        for j in range(6):
            y=-20+j*9;b.C((0,y,0),15,5,'a' if j%2 else 'm');b.C((0,y+3,0),10,1,'w')
            for t in np.linspace(0,math.tau,7)[:-1]:b.C((7*math.cos(t),y+4,7*math.sin(t)),.9,1,'d')
        b.L((0,35,0),[(0,0),(5,0),(16,-9),(15,-12),(3,-2),(0,-2)],'s');b.R((0,-23,0),(24,-23,0),2,'m')
    elif k=='weather_deposition_collector':
        base(b,61,34);b.B((0,-17,0),(55,8,26),'a')
        for x in (-16,16):pipe(b,(x,0,0),12,27,1.5,'w')
        b.B((-16,16,0),(27,3,27),'s');b.R((-16,20,-17),(16,20,-17),1.5,'m');b.R((-16,20,-17),(-16,16,0),1.1,'m')
        b.R((29,-17,0),(29,25,0),1.3,'m');b.B((29,26,0),(10,2,9),'s')
    elif k=='weather_evaporation_pan':
        b.L((0,-3,0),[(0,-7),(31,-7),(31,7),(29,7),(29,-4),(0,-4)],'m');b.C((0,0,0),28,1,'v')
        pipe(b,(14,6,0),5,15,1,'s');b.R((14,7,0),(14,19,0),.65,'m');b.R((14,19,0),(6,19,0),.65,'m');b.R((6,19,0),(6,10,0),.65,'m')
        for z in (-17,17):b.B((0,-14,z),(60,5,7),'a')
    elif k=='weather_dew_collector':
        base(b,49,38);rotated(b,lambda:b.B((0,0,0),(49,2,38),'w'),(.6,0,0),(0,9,0))
        for x in (-21,21):b.R((x,-26,-15),(x,18,-15),1.4,'a');b.R((x,-26,15),(x,-2,15),1.4,'a')
        b.R((-25,-2,17),(25,-2,17),2,'s');rodpath(b,[(24,-2,17),(29,-7,17),(29,-19,17)],.9,'m');b.C((29,-23,17),5,10,'v')
    elif k=='weather_snow_pillow':
        b.B((-4,-8,0),(56,5,47),'s');b.B((-4,-5,0),(51,2,42),'a')
        for z in (-24,24):b.R((-30,-7,z),(22,-7,z),.7,'m')
        rodpath(b,[(24,-7,0),(35,-7,0),(35,11,0)],1,'m');b.B((35,17,0),(14,27,13),'w');b.B((35,19,7),(8,9,1),'d')
    elif k=='weather_snow_stake':
        b.B((0,0,0),(12,85,3),'w');b.B((0,-39,0),(25,5,21),'a')
        for j in range(9):
            y=-34+j*8;b.B((-3,y,2),(6,3,1),'a' if j%2 else 's');b.R((1,y+2,2),(5,y+2,2),.4,'d')
        b.P([(-6,42),(0,49),(6,42)],3,'s')
    elif k=='weather_snow_core_sampler':
        pipe(b,(-10,0,0),5,65,1,'m');b.O((-10,33,0),5,1,'s','xz')
        for t in np.linspace(0,math.tau,9)[:-1]:
            x=-10+4.5*math.cos(t);z=4.5*math.sin(t);b.R((x,-32,z),(x,-36,z),.6,'m')
        b.B((-10,13,0),(13,3,12),'a');b.R((10,29,0),(10,-25,0),1.2,'s');b.C((10,13,0),5,25,'a')
        rodpath(b,[(10,-25,0),(7,-29,0),(10,-33,0),(14,-29,0)],.8,'m');b.O((10,35,0),4,1,'m','xy')
    elif k=='weather_assmann_psychrometer':
        for x in (-8,8):
            pipe(b,(x,-8,0),4,42,1,'m');b.R((x,-21,0),(x,13,0),.7,'v');b.E((x,-26,0),(1.6,2,1.6),'v')
        b.B((0,13,0),(25,5,13),'s');b.C((0,23,0),14,15,'a');b.C((0,32,0),9,3,'m')
        b.B((8,-25,0),(9,7,9),'w');b.O((0,39,0),5,1,'m','xy')
    elif k=='weather_hair_hygrograph':
        panel(b,-20);b.C((9,-3,0),9,26,'w');b.C((9,11,0),10,2,'s');b.C((9,-17,0),10,2,'m')
        for yy in (-12,-5,2,8):b.O((9,yy,0),9.2,.3,'d','xz')
        for x in (-13,-11,-9,-7):b.R((x,-15,-4),(x,12,-4),.3,'g')
        b.R((-10,8,-4),(-3,0,4),.8,'m');b.R((-3,0,4),(8,0,10),.6,'s');b.B((0,16,-13),(35,22,3),'a')
    elif k=='weather_wind_profiler_radar':
        b.B((0,-10,0),(66,4,58),'s')
        for x in range(-28,29,7):b.R((x,-7,-26),(x,-7,26),.35,'m')
        for z in range(-25,26,7):b.R((-30,-7,z),(30,-7,z),.35,'m')
        for x in (-21,-7,7,21):
            for z in (-18,0,18):
                b.R((x,-7,z),(x,1,z),.65,'m');b.R((x-5,3,z-5),(x+5,3,z+5),.7,'a');b.R((x-5,3,z+5),(x+5,3,z-5),.7,'a')
        for x in (-26,26):b.B((x,-17,0),(4,11,49),'m')
    elif k=='weather_sodar_array':
        base(b,62,55)
        for angle,offset in ((0,(-17,-14,-9)),(.32,(16,-14,-7)),(-.35,(0,-14,19))):
            rotated(b,lambda:b.L((0,0,0),[(0,0),(5,0),(12,20),(10,20),(3,3),(0,3)],'s'),(angle,0,-angle),offset)
        for x in (-30,30):b.B((x,-9,0),(3,35,55),'a')
        b.B((0,-9,-26),(60,35,3),'a');b.B((0,-24,0),(12,7,10),'d')
    else:raise KeyError(k)
    _pose(b,0,.06,.42,-.22)
    xyz=np.concatenate([v[:,:3] for (v,_),*rest in b.parts]);center=(xyz.min(0)+xyz.max(0))/2;scale=69/max(xyz.max(0)-xyz.min(0))
    result=[]
    for (v,ix),co,m,r in b.parts:
        v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;result.append(((v,ix),co,m,r))
    return result
