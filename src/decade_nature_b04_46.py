"""Candidate only: 124 natural structures, with explicit subject-level geometry.

Colours are illustrative; dynamic atmospheric events are frozen spatial studies.
No dates, registry changes or production claims are made by this module.
"""
import math
import numpy as np
from calendar_catalog import ObjectSpec
from calendar_renderer import box, _transformed
from decade_nature46 import _Sculpt

ATMOSPHERE=[
('weather_rainbow','무지개','rainbow'),('weather_sundogs','환일','sundogs'),
('weather_sun_pillar','태양기둥','pillar'),('weather_glory','브로켄 광륜','glory'),
('weather_circumzenithal_arc','천정호','zenith'),('weather_lightning','가지 번개','lightning'),
('weather_sprite','스프라이트 방전','sprite'),('weather_blue_jet','블루 제트 방전','jet'),
('weather_elves','엘브스 방전 고리','elves'),('weather_st_elmo_fire','세인트엘모의 불','elmo'),
('weather_aurora','오로라 커튼','aurora'),('weather_crepuscular_rays','박명광선','rays'),
('weather_green_flash','녹색 섬광','flash'),('weather_superior_mirage','상층 신기루','mirage'),
('weather_fogbow','안개무지개','fogbow'),('weather_belt_venus','비너스의 띠','venus'),
('weather_tornado','토네이도','tornado'),('weather_waterspout','용오름','waterspout'),
('weather_dust_devil','먼지 회오리','dustdevil'),('weather_microburst','마이크로버스트','microburst'),
('weather_gust_front','돌풍 전선','gust'),('weather_shelf_cloud','선반구름','shelf'),
('weather_mammatus','유방구름','mammatus'),('weather_lenticular','렌즈구름','lenticular'),
('weather_kelvin_helmholtz','켈빈 헬름홀츠 구름','kelvin'),('weather_fallstreak_hole','낙하줄무늬 구멍','fallstreak'),
('weather_virga','미류','virga'),('weather_diamond_dust','다이아몬드 더스트','diamond'),
('weather_hailstone','우박의 동심층','hail'),('weather_rain_splash','빗방울 충돌 왕관','splash'),
('weather_snow_squall','스노 스콜','squall'),
]
ICE=[
('ice_icicle','고드름','icicle'),('ice_hoarfrost','서리의 깃털','hoar'),
('ice_rime','착빙의 바람맞이 돌기','rime'),('ice_glaze','투명한 우빙 껍질','glaze'),
('ice_needle','서릿발','needle'),('ice_hair','머리카락 얼음','hair'),
('ice_frost_flower','해빙 서리꽃','flower'),('ice_brinicle','브리니클','brinicle'),
('ice_pancake','팬케이크 해빙','pancake'),('ice_frazil','프레이질 빙정','frazil'),
('ice_nilas','닐라스 판빙','nilas'),('ice_rafting','겹쳐 밀린 해빙','rafting'),
('ice_pressure_ridge','해빙 압력 능선','ridge'),('ice_hummock','빙구','hummock'),
('ice_circle','회전 얼음 원반','circle'),('ice_shove','호숫가 빙압 더미','shove'),
('ice_bubble_column','동결 기포 기둥','bubbles'),('ice_candle','촛대 얼음','candle'),
('ice_glacier_crevasse','빙하 크레바스','crevasse'),('ice_serac','빙탑 세락','serac'),
('ice_moulin','빙하 물구멍','moulin'),('ice_ogives','빙하 오자이브 띠','ogives'),
('ice_cryoconite','크라이오코나이트 구멍','cryoconite'),('ice_iceberg','빙산','iceberg'),
('ice_basal_icings','오페이스 얼음층','aufeis'),('ice_pingo','핑고','pingo'),
('ice_wedge_polygon','얼음쐐기 다각형','wedge'),('ice_palsa','팔사 동토 둔덕','palsa'),
('ice_penitentes','페니텐테스','penitentes'),('ice_sastrugi','사스트루기','sastrugi'),
('ice_snow_roller','눈 두루마리','roller'),
]
SEDIMENT=[
('sed_planar_crossbeds','평면 사층리','planar'),('sed_trough_crossbeds','곡상 사층리','trough'),
('sed_herringbone','청어뼈 사층리','herringbone'),('sed_graded_bedding','점이층리','graded'),
('sed_varves','연층','varves'),('sed_flaser','플레이저 층리','flaser'),
('sed_lenticular_bedding','렌즈상 층리','lenses'),('sed_wavy_bedding','파상 층리','wavy'),
('sed_current_ripples','유수 연흔','current'),('sed_wave_ripples','파랑 연흔','wave'),
('sed_interference_ripples','간섭 연흔','interference'),('sed_mudcracks','건열','mudcracks'),
('sed_syneresis','이액 균열','syneresis'),('sed_raindrop_impressions','빗방울 자국','raindrops'),
('sed_flute_cast','플루트 캐스트','flute'),('sed_groove_cast','그루브 캐스트','groove'),
('sed_tool_bounce','도구 도약 흔적','bounce'),('sed_load_cast','하중 구조','load'),
('sed_flame_structure','불꽃 구조','flame'),('sed_ball_pillow','볼 앤드 필로 구조','ballpillow'),
('sed_convolute','습곡엽층리','convolute'),('sed_slump_fold','슬럼프 습곡','slump'),
('sed_dish_structure','접시 구조','dish'),('sed_pillar_escape','유체 탈출 기둥','escape'),
('sed_sand_volcano','모래 화산','sandvolcano'),('sed_imbrication','자갈 와상구조','imbrication'),
('sed_ripup_clasts','뜯김 역편','ripup'),('sed_oolitic','어란상 조직','ooids'),
('sed_stromatolite','스트로마톨라이트','stromatolite'),('sed_stylolite','봉합선 구조','stylolite'),
('sed_liesegang','리제강 띠','liesegang'),
]
ARCHITECTURE=[
('home_weaver_nest','베짜는새의 매달린 둥지','weaver'),('home_oriole_nest','꾀꼬리의 주머니 둥지','oriole'),
('home_penduline_nest','스윈호오목눈이의 병 둥지','penduline'),('home_sociable_weaver','사회베짜는새의 공동 둥지','communal'),
('home_ovenbird','붉은가마새의 진흙 둥지','oven'),('home_cliff_swallow','벼랑제비의 진흙 단지','swallow'),
('home_swiftlet','금사연의 타액 둥지','swiftlet'),('home_hummingbird','벌새의 거미줄 컵 둥지','hummingbird'),
('home_grebe','논병아리의 부유 둥지','grebe'),('home_flamingo','플라밍고의 진흙탑 둥지','flamingo'),
('home_brush_turkey','덤불칠면조의 발효 둔덕','mound'),('home_bowerbird','바우어새의 구애 정원','bower'),
('home_woodpecker','딱따구리의 나무 굴','woodpecker'),('home_kingfisher','물총새의 둑 굴','kingfisher'),
('home_beaver_lodge','비버의 오두막','lodge'),('home_beaver_dam','비버의 둑','dam'),
('home_prairie_dog','프레리도그의 지하망','prairie'),('home_mole_tunnel','두더지의 터널','mole'),
('home_termite_mound','흰개미의 환기탑','termite'),('home_leafcutter_chambers','잎꾼개미의 버섯방','leafcutter'),
('home_honeycomb','꿀벌의 육각 밀랍집','honeycomb'),('home_paper_wasp','종이말벌의 노출 벌집','paperwasp'),
('home_hornet_envelope','말벌집의 종이 외피','hornet'),('home_mud_dauber','진흙벌의 관형 집','dauber'),
('home_potter_wasp','호리병벌의 흙 단지','potter'),('home_trapdoor','덫문거미의 경첩 굴','trapdoor'),
('home_orb_web','왕거미의 원형 그물','orb'),('home_funnel_web','깔때기거미의 그물','funnel'),
('home_bolas_web','볼라스거미의 점액 추','bolas'),('home_caddisfly_case','날도래 유충의 돌집','caddis'),
('home_pufferfish_circle','복어의 모래 구애 원','puffer'),
]
TABLES=[('atmosphere',ATMOSPHERE,'대기의 빛과 움직임'),('ice',ICE,'눈과 얼음이 만드는 구조'),('sediment',SEDIMENT,'퇴적층에 새겨진 흔적'),('architecture',ARCHITECTURE,'동물이 짓는 집과 구조물')]
RECIPES={r[0]:(fam,r[2]) for fam,rows,title in TABLES for r in rows}
PALETTE={'atmosphere':'#4874C5','ice':'#16AFC1','sediment':'#B65C31','architecture':'#BC793A'}
SUBJECTS={r[0]:ObjectSpec(r[0],r[1],'특집','decade_nature_b04_'+r[0],PALETTE[fam],1,1,28,35,'실제 '+r[1]+'의 관찰 구조를 축약한 입체 조형') for fam,rows,title in TABLES for r in rows}

def rgb(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in (1,3,5))
NAVY=rgb('#153047');BLUE=rgb('#197FB4');CYAN=rgb('#31C9DA');WHITE=rgb('#D7F0EE');SNOW=rgb('#E9F0DD');ORANGE=rgb('#EC7427');RED=rgb('#B02B38');GOLD=rgb('#E1AE39');BROWN=rgb('#74452B');SAND=rgb('#D9AD69');DARK=rgb('#263032');GREEN=rgb('#45795E');PURPLE=rgb('#8E47AB')

class S(_Sculpt):
    def block(self,p,size,c):self.add(_transformed(box(size,bevel=min(size)*.12,steps=3),p),c)

def loop(s,c,rx,ry,r=.7,col=None,plane='xy',start=0,end=math.tau):
    pts=[]
    for a in np.linspace(start,end,61):
        v=(rx*math.cos(a),ry*math.sin(a),0) if plane=='xy' else (rx*math.cos(a),0,ry*math.sin(a))
        pts.append(tuple(np.array(c)+v))
    s.rod(pts,r,col)

def surface(s,fn,nx=25,nz=25,col=None):
    # A genuine height field with face-derived smooth normals.
    pts=np.array([fn(i/(nx-1),j/(nz-1)) for i in range(nx) for j in range(nz)],float)
    ids=[]
    for i in range(nx-1):
        for j in range(nz-1):
            a=i*nz+j;ids.extend((a,a+1,a+nz,a+1,a+nz+1,a+nz))
    ids=np.array(ids,'u4');norm=np.zeros_like(pts)
    for a,b,c in ids.reshape(-1,3):
        n=np.cross(pts[b]-pts[a],pts[c]-pts[a]);norm[a]+=n;norm[b]+=n;norm[c]+=n
    norm/=np.maximum(np.linalg.norm(norm,axis=1)[:,None],1e-12)
    s.add((np.column_stack((pts,norm)).astype('f4'),ids),col)

def ringwall(s,c,rx,rz,h,col,n=36):
    for a in np.linspace(0,math.tau,n,endpoint=False):
        x,y,z=c;s.rod([(x+rx*math.cos(a),y,z+rz*math.sin(a)),(x+rx*.96*math.cos(a+.04),y+h,z+rz*.96*math.sin(a+.04))],1,col)

def layer(s,y,w=48,d=32,h=3,col=SAND):s.block((0,y,0),(w,h,d),col)

def tilt(s,a=.50):
    ca,sa=math.cos(a),math.sin(a)
    for (v,ix),t,m,r in s.parts:
        for start in (0,3):
            yy=v[:,start+1].copy();zz=v[:,start+2].copy();v[:,start+1]=ca*yy-sa*zz;v[:,start+2]=sa*yy+ca*zz

def atmosphere(s,f):
    if f=='rainbow':
        for i,h in enumerate(['#E94542','#F39C32','#F4D84C','#42AD73','#369BD1','#7A52B8']):loop(s,(0,-9,0),29-i*1.8,29-i*1.8,1.05,rgb(h),start=.12,end=math.pi-.12)
        s.ell((-25,-10,0),(7,3,4),NAVY);s.ell((25,-10,0),(7,3,4),BLUE)
    elif f=='sundogs':
        s.ell((0,4,0),(4,4,2),GOLD)
        loop(s,(0,4,-1),24,24,.55,WHITE)
        for q in (-1,1):
            for j,c in enumerate((RED,GOLD,CYAN)):s.block((q*(22+j),4,1),(1.3,9-j*2,2),c)
        s.rod([(-31,4,0),(31,4,0)],.35,WHITE)
    elif f=='pillar':
        s.ell((0,-23,1),(6,3,3),ORANGE)
        for j in range(19):s.block((math.sin(j)*.6,-21+j*2.6,0),(max(1,8-j*.35),1.4,2),GOLD if j<9 else RED)
        s.rod([(-22,-25,0),(22,-25,0)],1,NAVY)
    elif f=='glory':
        for i,c in enumerate((RED,GOLD,GREEN,BLUE,PURPLE)):loop(s,(0,6,0),9+i*1.7,9+i*1.7,.6,c)
        s.ell((0,6,2),(2.3,2.3,1),NAVY);s.rod([(0,3,2),(0,-8,2)],1.5,NAVY)
        for q in (-1,1):s.rod([(0,-2,2),(q*7,-5,2)],.8,NAVY);s.rod([(0,-8,2),(q*4,-17,2)],.9,NAVY)
    elif f=='zenith':
        for j,c in enumerate((RED,ORANGE,GOLD,GREEN,BLUE)):loop(s,(0,30,0),29-j*1.4,29-j*1.4,.8,c,start=math.pi*1.17,end=math.pi*1.83)
        s.ell((0,-24,0),(2.4,2.4,2),GOLD)
    elif f=='lightning':
        pts=[(-2,29,0),(3,19,1),(-5,11,0),(4,6,0),(-3,-6,0),(1,-14,0),(-5,-29,0)];s.rod(pts,1.3,CYAN);s.rod(pts,.45,WHITE)
        for p,tip in [(pts[2],(-20,-1,2)),(pts[3],(22,-8,-2)),(pts[4],(-18,-22,0))]:s.rod([p,((p[0]+tip[0])/2,p[1]-3,1),tip],.55,BLUE)
    elif f=='sprite':
        for j in range(11):
            x=(j-5)*3.1;s.rod([(x*.3,29,0),(x,13,math.sin(j)*2),(x*.9,2,0),(x*1.4,-16-j%3*3,2)],.6,RED)
            s.rod([(x,13,0),(x-3,24,0)],.4,ORANGE)
        s.ell((0,9,-1),(20,4,3),PURPLE)
    elif f=='jet':
        s.ell((0,-25,0),(17,4,10),NAVY)
        for j in range(13):
            x=(j-6)*2.4;s.rod([(0,-22,0),(x*.25,-6,1),(x,25-abs(j-6),math.sin(j)*4)],.6,BLUE if j%2 else CYAN)
    elif f=='elves':
        for j,c in enumerate((RED,ORANGE,PURPLE)):loop(s,(0,15+j*.7,0),29-j*2,15-j,1,c,plane='xz')
        s.rod([(0,-27,0),(-3,-14,0),(2,-6,0),(0,4,0)],.65,CYAN)
    elif f=='elmo':
        for x,h in [(-19,2),(0,16),(19,8)]:
            s.rod([(x,-25,0),(x,h,0)],.7,NAVY)
            for j in range(7):s.rod([(x,h,0),(x+(j-3)*1.6,h+6,0),(x+(j-3)*2.1,h+11-abs(j-3),1)],.4,CYAN if j%2 else PURPLE)
    elif f=='aurora':
        for j in range(47):
            x=-30+j*1.3;z=7*math.sin(j*.21);h=14+8*math.sin(j*.30)
            s.rod([(x,-11+3*math.cos(j*.3),z),(x,4,z),(x,4+h,z)],.72,GREEN if j%4 else PURPLE)
            s.rod([(x,-11,z),(x,-15,z)],.6,CYAN)
    elif f=='rays':
        s.ell((-18,19,0),(6,4,3),ORANGE)
        for j in range(7):
            x=-30+j*10;s.fin([(-17,17,0),(x,-27,2),(x+4,-27,2)],.4,GOLD if j%2 else ORANGE)
        for x,y in [(-25,14),(-8,18),(7,12),(24,14)]:s.ell((x,y,-3),(12,4,5),NAVY)
    elif f=='flash':
        s.ell((0,-5,0),(15,5,4),ORANGE);s.rod([(-13,-1,3),(-5,1,3),(5,1,3),(13,-1,3)],1.3,rgb('#57E989'));layer(s,-13,54,16,3,NAVY)
    elif f=='mirage':
        for y,scale,c in [(0,1,BROWN),(14,.8,ORANGE),(-9,.55,BLUE)]:
            s.block((-11,y,0),(8,13*scale,4),c);s.block((5,y+4*scale,0),(12,20*scale,5),c);s.block((18,y-2,0),(5,9*scale,4),c)
        for y in [-16,-19]:s.rod([(-29,y,0),(29,y,0)],.7,CYAN)
    elif f=='fogbow':
        for k in range(5):loop(s,(0,-18,-k),29-k*.8,29-k*.8,1.3,WHITE,start=.07,end=math.pi-.07)
        for x in [-24,-13,0,14,25]:s.ell((x,-20,1),(9,3.5,4),BLUE)
    elif f=='venus':
        for j,c in enumerate([NAVY,BLUE,PURPLE,RED,ORANGE]):
            surface(s,lambda u,v,j=j:(-30+u*60,-15+j*3+5*math.sin(u*math.pi),-5+v*10),17,3,c)
    elif f in ('tornado','waterspout','dustdevil'):
        if f=='tornado':
            for j in range(27):
                y=-28+j*2;r=2+j*.38;loop(s,(math.sin(j*.09)*6,y,0),r,r,.95,NAVY if j%3 else BLUE,plane='xz')
            for x in [-15,0,16]:s.ell((x,28,0),(17,5,9),NAVY)
        elif f=='waterspout':
            for j in range(30):
                a=j*.44;r=3+j*.08;s.rod([(r*math.cos(a),-22+j*1.6,r*math.sin(a)),(r*math.cos(a+.5),-20+j*1.6,r*math.sin(a+.5))],1.2,CYAN)
            for r in [7,13,20,28]:loop(s,(0,-25,0),r,r*.55,.65,BLUE,plane='xz')
            s.ell((2,27,0),(21,4,9),WHITE)
        else:
            for j in range(76):
                a=j*.42;y=-27+j*.72;r=4+8*j/76;s.ell((r*math.cos(a)+j*.08,y,r*math.sin(a)),(1.8,1.2,1.2),SAND if j%3 else ORANGE)
            loop(s,(0,-28,0),24,13,1.5,BROWN,plane='xz')
    elif f=='microburst':
        s.ell((0,24,0),(24,5,12),NAVY)
        for a in np.linspace(0,math.tau,15,endpoint=False):
            s.rod([(0,20,0),(4*math.cos(a),0,4*math.sin(a)),(17*math.cos(a),-21,17*math.sin(a)),(29*math.cos(a),-23,29*math.sin(a))],.7,CYAN)
    elif f=='gust':
        for z in range(-12,15,4):s.rod([(-28,-17,z),(-17,-10,z),(-11,1,z),(-3,7,z),(7,7,z),(14,1,z)],1.5,SAND)
        for x in range(-28,26,8):s.rod([(x,-19,14),(x+13,-19,14)],.6,ORANGE)
    elif f=='shelf':
        for j in range(5):
            surface(s,lambda u,v,j=j:(-31+62*u,12-j*4-5*math.sin(math.pi*u),-16+32*v+j*.5),25,7,NAVY if j%2 else BLUE)
        for j in range(13):s.rod([(-27+j*4,1,-2),(-32+j*4,-20,1)],.4,CYAN)
    elif f=='mammatus':
        s.ell((0,18,0),(30,5,18),NAVY)
        for ix in range(5):
            for iz in range(3):s.ell((-24+ix*12,8-(ix+iz)%3*3,-12+iz*12),(6,8+(ix+iz)%3*2,6),ORANGE if (ix+iz)%3==0 else PURPLE)
    elif f=='lenticular':
        for y,r in [(-13,20),(-5,28),(3,25),(10,18),(16,10)]:s.ell((0,y,0),(r,3.7,r*.55),WHITE if y>0 else BLUE)
        s.fin([(-25,-24,0),(-8,-6,0),(10,-24,0)],3,NAVY)
    elif f=='kelvin':
        for j in range(5):
            x=-26+j*12;s.rod([(x,-10,0),(x+3,0,0),(x+10,8,0),(x+14,7,0),(x+15,2,0),(x+11,0,0)],2.7,CYAN if j%2 else WHITE)
        s.rod([(-30,-12,0),(31,-12,0)],3,BLUE)
    elif f=='fallstreak':
        for j in range(45):
            a=j*math.tau/45;s.ell((25*math.cos(a),8,17*math.sin(a)),(4,2,3),WHITE)
        for j in range(15):
            a=j*math.tau/15;s.rod([(14*math.cos(a),6,9*math.sin(a)),(7*math.cos(a),-9,5*math.sin(a)),(-3,-26,0)],.4,CYAN)
    elif f=='virga':
        for x,y in [(-19,16),(0,23),(20,17)]:s.ell((x,y,0),(12,5,7),NAVY)
        for j in range(17):
            x=-29+j*3.5;s.rod([(x,12,1),(x+3,-1,1),(x+9,-12-(j%4)*2,1)],.6,BLUE)
    elif f=='diamond':
        for j in range(37):
            x=math.sin(j*2.4)*25;y=math.cos(j*1.4)*26;z=math.sin(j*.6)*13
            s.fin([(x-1.4,y,z),(x,y+2.4,z),(x+1.4,y,z),(x,y-2.4,z)],.45,CYAN if j%3 else GOLD)
    elif f=='hail':
        s.ell((0,0,-3),(24,23,16),WHITE)
        for j,c in enumerate([BLUE,WHITE,CYAN,WHITE,BLUE,WHITE]):
            rr=22-j*3;s.ell((0,0,9+j*.3),(rr,rr,1),c)
        for a in np.linspace(0,math.pi*1.7,9):s.ell((23*math.cos(a),23*math.sin(a),-3),(4,4,4),WHITE)
    elif f=='splash':
        for r in [14,22,29]:loop(s,(0,-13,0),r,r*.7,.65,BLUE,plane='xz')
        for a in np.linspace(0,math.tau,13,endpoint=False):
            x,z=13*math.cos(a),13*math.sin(a);s.fin([(x*.7,-13,z*.7),(x*1.05,3+3*math.sin(a*3),z*1.05),(x*1.24,-13,z*1.24)],.8,CYAN)
            s.ell((x*1.18,10+4*math.sin(a*2),z*1.18),(1.2,1.8,1.2),BLUE)
        s.ell((0,25,0),(2.5,3.5,2.5),CYAN)
    elif f=='squall':
        for j in range(30):
            x=-29+(j*11)%59;y=22-(j%8)*6;z=math.sin(j)*10;s.rod([(x,y,z),(x+6,y-4,z)],.7,WHITE)
        s.ell((-9,25,-6),(23,4,10),NAVY);s.rod([(-30,-27,0),(30,-27,0)],2,SNOW)
    else:raise KeyError(f)

def ice(s,f):
    if f=='icicle':
        layer(s,24,48,16,5,SNOW)
        for x,h,r in [(-19,20,3),(-8,40,5),(6,31,4),(19,17,3)]:
            s.cone((x,23,0),r,h,CYAN,7,angle=math.pi);s.rod([(x-r*.3,23-h*.8,2),(x-r*.3,21,2)],.35,WHITE)
    elif f=='hoar':
        s.rod([(-23,-19,0),(23,20,0)],1,BROWN)
        for j in range(13):
            x=-19+j*3;y=-16+j*2.6
            for q in (-1,1):
                s.rod([(x,y,0),(x+q*8,y+7,1),(x+q*11,y+13,1)],.6,WHITE)
                for k in range(3):s.rod([(x+q*(4+k*2),y+4+k*2,1),(x+q*(9+k*2),y+6+k*3,1)],.3,CYAN)
    elif f=='rime':
        s.rod([(-21,-21,0),(20,18,0)],2,BROWN)
        for j in range(19):
            x=-19+j*2;y=-18+j*1.9;s.cone((x-9,y,0),2+(.5*j)%2,8,WHITE,7,angle=-1.1);s.ell((x-2,y,0),(3,3,3),CYAN)
    elif f=='glaze':
        for a,b in [((-25,-19,0),(19,20,0)),((-4,0,0),(-21,19,0)),((5,7,0),(27,14,0))]:
            s.rod([a,b],3,CYAN);s.rod([(a[0],a[1],2.7),(b[0],b[1],2.7)],1,BROWN)
        for x,y in [(-20,-13),(-7,0),(8,9),(22,14)]:s.ell((x,y-4,0),(3,5,3),BLUE)
    elif f=='needle':
        layer(s,-23,43,28,6,BROWN)
        for j in range(40):
            x=math.sin(j*2.1)*19;z=math.cos(j*1.7)*11;h=23+(j%7)*3
            s.rod([(x,-20,z),(x+.6,-20+h,z)],.8,WHITE if j%2 else CYAN)
        layer(s,19,32,19,2,BROWN)
    elif f=='hair':
        s.rod([(-25,-14,0),(23,-14,0)],5,BROWN)
        for j in range(45):
            x=-22+j;s.rod([(x,-10,math.sin(j)*3),(x,-1,math.sin(j)*6),(x-3,10,8),(x-10,20+math.sin(j)*4,7)],.32,WHITE)
    elif f=='flower':
        layer(s,-22,40,29,3,BLUE)
        for cx,cz,h in [(-12,-5,27),(8,4,37),(16,-9,18)]:
            s.rod([(cx,-20,cz),(cx,-20+h,cz)],.8,CYAN)
            for j in range(6):
                y=-16+j*h/7
                for q in (-1,1):s.fin([(cx,y,cz),(cx+q*(7-j*.5),y+7,cz),(cx,y+3,cz+1)],.5,WHITE)
    elif f=='brinicle':
        layer(s,25,45,27,3,WHITE)
        for j in range(36):
            a=j*math.tau/36;s.rod([(5*math.cos(a),25,5*math.sin(a)),(4*math.cos(a)+2,0,4*math.sin(a)),(3*math.cos(a)+4,-24,3*math.sin(a))],.9,CYAN)
        for j in range(7):s.rod([(4,-24,0),(-20+j*7,-25,math.sin(j)*16)],1.2,WHITE)
    elif f=='pancake':
        for x,z,r in [(-15,-10,12),(13,-10,15),(-12,14,14),(17,17,11)]:
            s.ell((x,0,z),(r,1.6,r*.85),CYAN);loop(s,(x,1,z),r,r*.85,1.5,WHITE,plane='xz')
        tilt(s,.6)
    elif f=='frazil':
        for j in range(39):
            x=math.sin(j*2.4)*25;y=math.cos(j*1.6)*19;z=math.sin(j*.9)*16
            s.fin([(x-3,y,z),(x,y+2,z),(x+3,y,z),(x,y-2,z)],.35,WHITE if j%2 else CYAN)
    elif f=='nilas':
        for j in range(6):
            s.fin([(-28,-4+j*.5,-20+j*6),(23,-4+j*.5,-18+j*6),(27,-4+j*.5,-12+j*6),(-27,-4+j*.5,-14+j*6)],.35,CYAN if j%2 else BLUE)
            s.rod([(-28,-3+j*.5,-20+j*6),(23,-3+j*.5,-18+j*6)],.5,WHITE)
        tilt(s,.65)
    elif f=='rafting':
        for j in range(5):
            s.block((-12+j*6,-8+j*3,0),(29,2,31),CYAN if j%2 else WHITE)
        tilt(s,.38)
    elif f=='ridge':
        layer(s,-12,57,35,3,BLUE)
        for j in range(13):
            x=-28+j*4.5;s.fin([(x,-11,-5),(x+2,8+j%3*4,0),(x+5,-11,10)],3,WHITE if j%2 else CYAN)
        tilt(s,.4)
    elif f=='hummock':
        for x,y,z,r in [(-16,-12,5,12),(0,0,0,18),(16,-10,2,11),(-5,-12,-12,13)]:
            s.cone((x,y,z),r,r*1.1,CYAN if y==0 else WHITE,5)
        for z in [-11,11]:s.rod([(-27,-15,z),(28,-15,z)],2,BLUE)
    elif f=='circle':
        s.ell((0,0,0),(25,2.3,25),CYAN);loop(s,(0,.7,0),25,25,1,WHITE,plane='xz')
        for j in range(4):loop(s,(0,-1,0),28+j*2,28+j*2,.4,BLUE,plane='xz',start=j*.7,end=j*.7+math.pi*1.3)
        tilt(s,.6)
    elif f=='shove':
        for j in range(17):
            x=-27+(j*11)%55;z=-10+(j*7)%24;y=-14+j%5*3
            s.fin([(x,y,z),(x+7,y+12+j%3*3,z),(x+13,y,z+3)],1.5,CYAN if j%2 else WHITE)
    elif f=='bubbles':
        for x,z in [(-14,0),(1,-6),(16,6)]:
            s.rod([(x,-27,z),(x,27,z)],.45,BLUE)
            for j in range(7):s.ell((x,-22+j*7,z),(2+j*.25,.8,2+j*.25),WHITE)
        for x in [-23,24]:s.rod([(x,-29,-12),(x,29,-12)],.8,CYAN)
    elif f=='candle':
        for j in range(23):
            x=-22+(j*8)%45;z=-12+(j*11)%26;h=23+j%7*3
            s.cone((x,-24,z),2.5,h,CYAN if j%3 else WHITE,6)
    elif f=='crevasse':
        for q in (-1,1):
            for j in range(4):s.block((q*(12+j*4),-8+j*4,0),(7,29-j*5,38),WHITE if j%2 else CYAN)
        s.rod([(-3,-21,-19),(2,-25,0),(-2,-22,19)],1,NAVY);tilt(s,.5)
    elif f=='serac':
        for x,z,h in [(-17,-8,32),(-4,8,48),(11,-9,39),(22,9,26)]:
            s.block((x,-22+h/2,z),(9,h,10),CYAN);s.fin([(x-5,-22+h,z-5),(x+4,-16+h,z),(x+4,-22+h,z+5)],2,WHITE)
    elif f=='moulin':
        for r in [12,17,23,28]:loop(s,(0,13-(r-12)*.5,0),r,r,2,CYAN if r%2 else WHITE,plane='xz')
        for a in np.linspace(0,math.tau,18):s.rod([(10*math.cos(a),13,10*math.sin(a)),(8*math.cos(a),-26,8*math.sin(a))],.7,BLUE)
        s.rod([(-29,18,0),(-18,18,0),(-9,13,0),(-5,-23,0)],1.5,CYAN);tilt(s,.5)
    elif f=='ogives':
        for j in range(11):
            s.rod([(-26,-9+j*.5,-25+j*4.8),(0,-7+j*.5,-31+j*4.8),(26,-9+j*.5,-25+j*4.8)],1.5,BLUE if j%2 else WHITE)
        tilt(s,.7)
    elif f=='cryoconite':
        layer(s,-8,51,36,4,CYAN)
        for x,z,r in [(-15,-8,5),(8,-4,7),(16,12,4),(-10,12,6)]:
            s.ell((x,-5,z),(r,1,r),NAVY);loop(s,(x,-4,z),r,r,.7,WHITE,plane='xz');s.ell((x,-3,z),(r*.35,.7,r*.35),BROWN)
        tilt(s,.65)
    elif f=='iceberg':
        s.fin([(-29,-7,-7),(-18,14,-4),(-4,11,2),(6,27,0),(17,9,5),(29,-7,8)],11,WHITE)
        s.fin([(-29,-9,-7),(-9,-31,0),(8,-24,0),(29,-9,8)],12,BLUE)
        for x in [-18,-5,10,21]:s.rod([(x,0,13),(x+2,-6,14)],.5,CYAN)
    elif f=='aufeis':
        for j in range(8):
            w=54-j*3;s.block((j*.7,-18+j*4,0),(w,2.7,33-j*2),WHITE if j%2 else CYAN)
            s.rod([(-w/2,-16+j*4,15-j),(w/2,-16+j*4,15-j)],.5,BLUE)
    elif f=='pingo':
        s.ell((0,-12,0),(29,17,23),BROWN);s.ell((0,-9,3),(21,16,14),CYAN)
        s.fin([(-25,-10,11),(-10,4,9),(0,11,6),(8,2,9),(25,-10,12)],2,GREEN)
        s.rod([(-4,7,7),(0,0,12),(3,-9,15)],.8,NAVY)
    elif f=='wedge':
        layer(s,-12,53,35,16,BROWN)
        for x,z in [(-15,-9),(9,-7),(-5,11)]:
            loop(s,(x,-3,z),12,9,1,CYAN,plane='xz')
            s.fin([(x-2,-3,z),(x+2,-3,z),(x,-25,z)],2,BLUE)
        tilt(s,.6)
    elif f=='palsa':
        for x,z,r in [(-14,1,13),(12,-3,17),(1,15,9)]:
            s.ell((x,-7,z),(r,9,r*.7),BROWN);s.ell((x,-3,z+1),(r*.85,5,r*.61),GREEN)
        s.fin([(-11,-10,14),(10,-10,14),(8,-17,14),(-8,-17,14)],2,CYAN)
    elif f=='penitentes':
        for j in range(21):
            x=-26+(j%7)*8.5;z=-12+j//7*11;h=15+(j*7)%28
            s.fin([(x-3,-23,z),(x+1,-23+h,z),(x+4,-23,z)],2,WHITE if j%2 else CYAN)
    elif f=='sastrugi':
        for j in range(7):
            x=-25+j*8;s.fin([(x,-10,-24),(x+2,3+j%3*3,-9),(x+5,7,4),(x+4,-10,26)],2,WHITE if j%2 else CYAN)
        tilt(s,.3)
    elif f=='roller':
        pts=[]
        for a in np.linspace(0,math.pi*5,180):
            r=2+a*.9;pts.append((r*math.cos(a),r*math.sin(a),0))
        s.rod(pts,1.5,WHITE)
        for z in [-9,9]:s.rod([(x,y,z) for x,y,_ in pts],1.2,CYAN)
        s.fin([(-27,-16,-10),(1,-16,-10),(1,-16,10),(-27,-16,10)],1,WHITE)
    else:raise KeyError(f)

def sediment(s,f):
    if f in ('planar','trough','herringbone','graded','varves','flaser','lenses','wavy','convolute','slump','dish','escape','stylolite'):
        if f=='planar':
            for j in range(8):s.fin([(-27,-23+j*6,8),(27,-8+j*6,8),(27,-12+j*6,8),(-27,-27+j*6,8)],11,SAND if j%2 else RED)
        elif f=='trough':
            for j in range(8):s.rod([(-26,18-j*5,5),(-14,5-j*4,8),(0,-1-j*3,9),(14,5-j*4,8),(26,18-j*5,5)],1.6,ORANGE if j%2 else BROWN)
            layer(s,-27,56,26,4,BROWN)
        elif f=='herringbone':
            for j in range(6):
                y=-23+j*8;layer(s,y,54,27,2,BROWN)
                for x in range(-25,25,8):s.rod([(x,y+1,15),(x+(7 if j%2 else -7),y+7,15)],.8,SAND)
        elif f=='graded':
            for j in range(8):
                y=-24+j*6;r=3.5-j*.38
                for k in range(12+j*2):s.ell((-25+(k*7) %51,y,math.sin(k)*8),(r,r,r),BROWN if j%2 else SAND)
        elif f=='varves':
            for j in range(28):layer(s,-25+j*1.8,50,26,.9 if j%2 else 1.7,BROWN if j%2 else SAND)
        elif f=='flaser':
            for j in range(6):
                layer(s,-23+j*8,53,23,6,SAND)
                for k in range(3):s.ell((-19+k*19,-19+j*8,13),(8,1.2,1),BROWN)
        elif f=='lenses':
            for j in range(8):
                layer(s,-25+j*6,53,22,5,BROWN)
                for k in range(2):s.ell((-13+k*26+3*math.sin(j),-23+j*6,12),(10,2,2),GOLD)
        elif f=='wavy':
            for j in range(12):s.rod([(x,-24+j*4+2*math.sin(x*.22+j*.3),7) for x in np.linspace(-27,27,48)],1.3,SAND if j%2 else BROWN)
        elif f=='convolute':
            for j in range(8):s.rod([(x,-20+j*5+7*math.sin(x*.18)*math.exp(-x*x/700),5+j*.3) for x in np.linspace(-26,26,75)],1.2,ORANGE if j%2 else SAND)
        elif f=='slump':
            for j in range(8):
                s.rod([(x,-17+j*4+10*math.sin(x*.1+j*.08),0) for x in np.linspace(-28,28,55)],1.3,BROWN if j%2 else GOLD)
                loop(s,(17,0+j*2,0),8-j*.6,9-j*.6,1,SAND,start=-math.pi*.5,end=math.pi*.6)
        elif f=='dish':
            for j in range(6):
                y=-25+j*8;s.rod([(-26,y+5,0),(-14,y+1,0),(0,y,0),(15,y+1,0),(26,y+5,0)],1.7,SAND);s.rod([(-12,y+2,2),(0,y+1,2),(12,y+2,2)],.6,BROWN)
        elif f=='escape':
            for j in range(8):layer(s,-25+j*7,50,20,4,SAND if j%2 else BROWN)
            for x in [-13,7]:s.rod([(x,-27,13),(x+2,-5,13),(x-2,20,13),(x+1,29,13)],2.3,BLUE)
        else:
            for y in [-17,17]:layer(s,y,54,24,24,SAND if y>0 else BROWN)
            pts=[(-28+j,2+math.sin(j*1.2)*4+math.sin(j*2.7)*2,14) for j in range(57)];s.rod(pts,.7,DARK)
        return
    if f in ('current','wave','interference'):
        def fn(u,v):
            x=-28+56*u;z=-20+40*v
            if f=='current':y=3*(2*((x+4*math.sin(z*.12))/9 %1)-1)
            elif f=='wave':y=3*math.sin(x*.65)
            else:y=2.5*math.sin(x*.55)+2.5*math.sin(z*.6)
            return x,y,z
        surface(s,fn,65,33,SAND);tilt(s,.65)
    elif f=='mudcracks':
        for x,z,r in [(-17,-10,9),(2,-12,10),(20,-8,9),(-20,10,8),(-3,9,11),(19,12,10)]:
            pts=[(x+r*math.cos(a),0+math.sin(a)*1.5,z+r*math.sin(a)) for a in np.linspace(0,math.tau,6,endpoint=False)];s.fin(pts,2,BROWN)
            loop(s,(x,1,z),r*.85,r*.85,.4,SAND,plane='xz')
        tilt(s,.7)
    elif f=='syneresis':
        layer(s,-2,55,36,3,BROWN)
        for x,z,a in [(-19,-8,.5),(-2,8,-.7),(16,-5,1),(22,13,.3),(-22,13,-1)]:
            s.rod([(x-5,0,z),(x,0,z+2),(x+6,0,z+1)],.7,SAND);s.rod([(x,0,z+2),(x+2,0,z+6)],.55,SAND)
        tilt(s,.7)
    elif f=='raindrops':
        layer(s,-3,54,36,4,BROWN)
        for j in range(23):
            x=-24+(j*13)%49;z=-15+(j*11)%31;r=1.4+(j%4)*.4;loop(s,(x,0,z),r,r,.5,SAND,plane='xz');s.ell((x,-.5,z),(r*.7,.3,r*.7),DARK)
        tilt(s,.65)
    elif f=='flute':
        for j in range(5):
            x=-22+j*11;s.ell((x,0,-11),(4,3.5,7),SAND);s.fin([(x-4,0,-9),(x,1,24),(x+4,0,-9)],1.5,BROWN)
        tilt(s,.65)
    elif f=='groove':
        layer(s,-3,52,38,4,BROWN)
        for x in [-22,-16,-3,2,13,21]:s.rod([(x,0,-19),(x+1,0,19)],1,SAND)
        tilt(s,.7)
    elif f=='bounce':
        layer(s,-4,53,35,4,SAND)
        for j in range(8):
            z=-16+j*4.7;s.rod([(-24+j*6,-1,z),(-21+j*6,-1,z+3)],1,BROWN)
        s.ell((25,1,20),(4,3,2),DARK);tilt(s,.7)
    elif f=='load':
        layer(s,15,54,23,18,SAND)
        for x,r in [(-20,7),(-5,11),(15,9)]:s.ell((x,0,0),(r,12,r*.7),SAND)
        layer(s,-19,54,22,12,BROWN)
    elif f=='flame':
        layer(s,-19,53,24,13,BROWN);layer(s,17,53,22,18,SAND)
        for x,h in [(-20,24),(-4,34),(16,28)]:s.fin([(x-6,-12,13),(x-2,1,13),(x+3,-12+h,13),(x+1,-2,13),(x+6,-12,13)],2,BROWN)
    elif f=='ballpillow':
        layer(s,-22,55,29,8,BROWN)
        for x,y,r in [(-18,-10,9),(5,-6,13),(22,7,8)]:
            s.ell((x,y,0),(r,r*.8,9),SAND)
            for a in [-.9,-.3,.3,.9]:s.rod([(x-r*.7,y+a*r*.6,8),(x,y+a*r*.5-2,10),(x+r*.7,y+a*r*.6,8)],.45,BROWN)
    elif f=='sandvolcano':
        for r,h in [(25,0),(20,3),(14,7),(7,11)]:loop(s,(0,h,0),r,r*.8,2,SAND,plane='xz')
        s.ell((0,11,0),(5,1.2,4),DARK)
        for a in [-2,-.4,1.2]:s.rod([(5*math.cos(a),10,5*math.sin(a)),(16*math.cos(a),3,16*math.sin(a)),(27*math.cos(a),0,27*math.sin(a))],1.4,ORANGE)
        tilt(s,.6)
    elif f=='imbrication':
        for j in range(12):
            x=-25+(j%6)*9;z=-7+(j//6)*15;s.ell((x,0,z),(6,2.4,8),BROWN if j%2 else SAND,angle=.5)
        tilt(s,.4)
    elif f=='ripup':
        layer(s,-15,54,30,7,SAND)
        for x,y,z,a in [(-18,-4,0,.3),(0,1,4,-.7),(20,-4,0,.7),(-7,12,-3,-.2)]:
            s.add(_transformed(box((17,2,11),bevel=.2,steps=3),(x,y,z),angle=a),BROWN)
    elif f=='ooids':
        for j in range(17):
            x=-23+(j*13)%48;y=-18+(j*7)%37;z=math.sin(j)*5;r=4+j%3
            s.ell((x,y,z),(r,r,r),GOLD)
            if j%3==0:
                for k,c in enumerate((WHITE,BROWN,SAND)):s.ell((x,y,z+r*.88+k*.15),(r-1-k,r-1-k,.5),c)
    elif f=='stromatolite':
        for cx,r,h in [(-17,10,21),(0,14,35),(19,9,26)]:
            for j in range(8):
                rr=r*(1-j*.07);s.ell((cx,-20+j*h/8,0),(rr,2.4,rr*.75),GREEN if j%2 else SAND)
    elif f=='liesegang':
        layer(s,-1,52,28,4,SAND)
        for j in range(10):loop(s,(3,2,2),3+j*2.5,2+j*1.6,.6,RED if j%2 else BROWN,plane='xz',start=.1,end=math.tau-.2)
        tilt(s,.6)
    else:raise KeyError(f)

def branch(s):s.rod([(-29,22,-3),(27,26,0)],1.7,BROWN)
def eggs(s,positions):
    for p in positions:s.ell(p,(2.4,3.2,2.4),CYAN)
def twigs(s,c,rx,rz,count=35,h=8):
    x,y,z=c
    for j in range(count):
        a=j*2.4;b=a+2.1
        s.rod([(x+rx*math.cos(a),y+(j%3),z+rz*math.sin(a)),(x+rx*math.cos(b),y+h*(j%5)/5,z+rz*math.sin(b))],.65,SAND if j%3 else BROWN)
def pot(s,c,r,h,col,opening=.4):
    x,y,z=c
    for j in range(17):
        yy=y+j*h/17;rr=r*math.sin(math.pi*(.12+j/21))
        loop(s,(x,yy,z),rr,rr,.8,col,plane='xz')
    loop(s,(x,y+h,z),r*opening,r*opening,1,col,plane='xz')

def architecture(s,f):
    if f=='weaver':
        branch(s)
        for j in range(23):
            a=j*math.tau/23;s.rod([(10*math.cos(a),21,8*math.sin(a)),(17*math.cos(a),-1,13*math.sin(a)),(10*math.cos(a),-15,8*math.sin(a))],.6,GOLD)
        for y,r in [(12,11),(4,16),(-4,17),(-11,13)]:loop(s,(0,y,0),r,r*.8,.75,SAND,plane='xz')
        ringwall(s,(8,-26,6),4,4,17,BROWN);loop(s,(8,-26,6),4,4,.9,GOLD,plane='xz')
    elif f=='oriole':
        for q in (-1,1):s.rod([(q*22,25,0),(q*9,17,0)],1.4,BROWN)
        for j in range(31):
            a=j*math.tau/31;s.rod([(17*math.cos(a),20,10*math.sin(a)),(12*math.cos(a),-9,8*math.sin(a)),(2*math.cos(a),-23,2*math.sin(a))],.65,SAND)
        for y,r in [(14,16),(7,15),(0,14),(-8,12),(-16,8)]:loop(s,(0,y,0),r,r*.65,.55,BROWN,plane='xz')
    elif f=='penduline':
        branch(s)
        for j in range(28):
            a=j*math.tau/28;s.rod([(0,24,0),(13*math.cos(a),10,10*math.sin(a)),(16*math.cos(a),-8,12*math.sin(a)),(5*math.cos(a),-23,4*math.sin(a))],1,WHITE)
        loop(s,(10,6,14),5,6,2,BROWN);ringwall(s,(10,4,14),5,5,9,SAND)
    elif f=='communal':
        s.rod([(0,-29,-4),(0,14,-4),(-25,22,-4)],3,BROWN);s.rod([(0,14,-4),(26,20,-4)],2.5,BROWN)
        s.ell((0,3,0),(30,13,20),SAND)
        for x,z in [(-20,-8),(0,-10),(20,-7),(-12,10),(12,11)]:
            s.ell((x,-8,z),(4,1,4),DARK);loop(s,(x,-8,z),5,4,.8,BROWN,plane='xz')
        for j in range(40):s.rod([(-29+j*1.5,4,17),(-25+j*1.3,-10,18)],.35,BROWN)
    elif f=='oven':
        layer(s,-22,46,28,3,BROWN)
        for j in range(19):
            y=-20+j*2.4;rr=22*math.sqrt(max(.01,1-((y+1)/25)**2))
            loop(s,(0,y,0),rr,rr*.75,1.5,ORANGE,plane='xz',start=.25,end=math.tau-.25)
        loop(s,(14,-9,14),5,8,1.6,BROWN);s.ell((14,-9,13),(4,7,1),DARK)
    elif f=='swallow':
        s.block((0,8,-14),(55,38,5),BROWN)
        for x,y in [(-17,-8),(0,8),(18,-2)]:
            for j in range(12):loop(s,(x,y-8+j*1.4,-4),9*math.sin(.3+j*.19),6*math.sin(.3+j*.19),1,ORANGE,plane='xz')
            s.rod([(x,y+3,0),(x,y+4,10)],3,SAND);s.ell((x,y+4,12),(2.2,2.2,1),DARK)
    elif f=='swiftlet':
        s.block((0,4,-8),(44,39,5),DARK)
        for j in range(12):loop(s,(0,-13+j*.8,1),19-j*.7,9-j*.25,.65,WHITE,plane='xz',start=0,end=math.pi)
        eggs(s,[(-4,-3,4),(4,-4,5)])
    elif f=='hummingbird':
        s.rod([(-28,-12,-5),(2,-4,0),(25,17,0)],2,BROWN);s.rod([(0,-4,0),(-14,15,0)],1,BROWN)
        for j in range(12):loop(s,(0,-5+j*.9,2),8+j*.4,7+j*.3,.7,GREEN if j%3 else WHITE,plane='xz')
        eggs(s,[(-3,7,2),(3,7,3)]);tilt(s,.25)
    elif f=='grebe':
        for r in [20,26,31]:loop(s,(0,-11,0),r,r*.66,.5,BLUE,plane='xz')
        twigs(s,(0,-10,0),18,13,55,6);eggs(s,[(-5,-2,0),(2,-2,4),(7,-2,-3)]);tilt(s,.4)
    elif f=='flamingo':
        for j in range(15):loop(s,(0,-25+j*2.8,0),25-j*.9,21-j*.75,1.3,BROWN if j%3 else ORANGE,plane='xz')
        loop(s,(0,17,0),10,8,2,SAND,plane='xz');eggs(s,[(0,19,0)])
    elif f=='mound':
        s.ell((0,-11,0),(30,18,24),BROWN)
        for j in range(40):
            a=j*2.4;r=5+j%6*4;x=r*math.cos(a);z=r*.75*math.sin(a);s.rod([(x,-1+j%5,z),(x+6,1+j%5,z+3)],.8,SAND if j%3 else GREEN)
        s.fin([(-8,-13,23),(8,-13,23),(7,5,18),(-5,5,18)],2,ORANGE);eggs(s,[(0,-5,23)])
    elif f=='bower':
        for q in (-1,1):
            for j in range(22):s.rod([(q*12,-21,-19+j*1.8),(q*(10+math.sin(j)),13+j%4*2,-16+j*1.6)],.6,BROWN)
        for j in range(22):s.ell((-22+(j*7)%44,-22,12+(j%4)*3),(1.8,1.2,1.8),BLUE if j%2 else CYAN)
        tilt(s,.2)
    elif f=='woodpecker':
        s.rod([(0,-29,0),(0,29,0)],12,BROWN)
        s.ell((0,9,11),(5,7,1.5),DARK);loop(s,(0,9,13),5.5,7.5,.7,SAND)
        s.fin([(-8,-15,12),(8,-15,12),(8,2,12),(-8,2,12)],1,SAND);eggs(s,[(0,-9,14)])
    elif f=='kingfisher':
        s.block((0,-4,-2),(53,43,22),ORANGE)
        s.ell((-17,11,11),(5,5,1),DARK);s.rod([(-17,11,14),(-9,10,14),(4,9,14),(15,4,14)],2.6,BROWN)
        loop(s,(17,1,14),8,7,1.5,SAND);eggs(s,[(16,-2,15),(21,0,15)])
    elif f=='lodge':
        for j in range(60):
            a=j*2.4;r=24-(j%8)*2.2;y=-16+(j%8)*3;s.rod([(r*math.cos(a),y,r*.8*math.sin(a)),(r*math.cos(a+2),y+4,r*.8*math.sin(a+2))],1,BROWN if j%3 else SAND)
        s.rod([(-25,-24,0),(-12,-17,0),(0,-12,0)],3,NAVY);loop(s,(0,-21,0),30,22,.7,BLUE,plane='xz')
    elif f=='dam':
        for j in range(34):
            z=-18+j*1.1;s.rod([(-28,-10,z),(0,-3+j%4,z),(27,-11,z)],1.1,BROWN if j%3 else SAND)
        for x in [-20,-7,9,22]:s.rod([(x,-18,-22),(x,2,3),(x,-10,23)],1.2,BROWN)
        for x in [-16,0,15]:s.rod([(x,0,-19),(x,0,-5),(x,-19,10)],1.3,CYAN)
    elif f=='prairie':
        layer(s,20,55,23,5,SAND)
        for x,y,r in [(-18,0,6),(4,-12,9),(21,4,7)]:
            s.ell((x,y,6),(r,r*.7,2),DARK);loop(s,(x,y,9),r+1,r*.7+1,.8,ORANGE)
        for pts in [[(-20,22,9),(-21,6,9),(-18,0,9),(4,-12,9)],[(4,-12,9),(12,-2,9),(21,4,9),(24,22,9)]]:s.rod(pts,2,BROWN)
    elif f=='mole':
        for x,z in [(-21,0),(-2,12),(20,-6)]:s.cone((x,2,z),9,8,BROWN,10)
        s.rod([(-27,-11,0),(-13,-11,5),(0,-11,-1),(24,-11,-6)],3,ORANGE);s.rod([(-3,-11,1),(-3,-11,20)],2.5,ORANGE)
        tilt(s,.3)
    elif f=='termite':
        for x,z,h,r in [(-17,0,30,8),(0,0,55,12),(17,2,35,7),(-8,11,24,7)]:
            s.cone((x,-27,z),r,h,ORANGE if x==0 else BROWN,7)
            for j in range(4):s.rod([(x-r*.6,-23+j*h/5,z+r*.7),(x-r*.2,-20+j*h/5,z+r)],.6,DARK)
    elif f=='leafcutter':
        for x,y,r in [(-18,14,8),(5,2,10),(-10,-18,9),(21,-17,7)]:
            loop(s,(x,y,0),r,r*.8,1.6,BROWN);s.ell((x,y,0),(r*.7,r*.5,3),WHITE)
            for j in range(6):s.ell((x+math.sin(j*2)*r*.6,y+math.cos(j)*r*.4,3),(2,1.5,1),GREEN)
        s.rod([(-18,14,0),(-4,10,0),(5,2,0),(-10,-18,0),(21,-17,0)],1,ORANGE)
    elif f in ('honeycomb','paperwasp'):
        cells=[]
        for i in range(-3,4):
            for j in range(-2,3):
                if (abs(i)+abs(j)<5 if f=='honeycomb' else i*i+j*j<8):cells.append((i*6.6,j*7.6+(i%2)*3.8))
        for x,y in cells:
            pts=[(x+4.3*math.cos(a),y+4.3*math.sin(a),0) for a in np.linspace(0,math.tau,7)]
            s.rod(pts,.55,GOLD if f=='honeycomb' else BROWN)
            s.rod([(a,b,6) for a,b,_ in pts],.5,SAND)
            for a,b,_ in pts[:-1]:s.rod([(a,b,0),(a,b,6)],.4,SAND)
            if (int(x)+int(y))%3==0:s.ell((x,y,1),(2,2,.6),ORANGE if f=='honeycomb' else WHITE)
        if f=='paperwasp':
            tilt(s,1.25);s.rod([(0,0,-2),(0,24,-3)],1.3,BROWN)
    elif f=='hornet':
        for j in range(27):
            y=-27+j*2;r=math.sqrt(max(.01,1-((y-1)/30)**2))*22
            loop(s,(0,y,0),r,r*.7,1.4,BROWN if j%3 else SAND,plane='xz')
        s.ell((4,-19,11),(4.5,5,1),DARK);s.rod([(0,27,0),(2,33,0)],1.8,BROWN)
    elif f=='dauber':
        for j in range(6):
            x=-20+j*8;s.rod([(x,-22,0),(x+1,20-j%3*4,0)],3.8,ORANGE)
            loop(s,(x,-22,0),2.7,2.7,.8,SAND,plane='xz');s.ell((x,-22,0),(2,.5,2),DARK)
    elif f=='potter':
        s.rod([(-26,-13,-5),(25,16,-5)],2,BROWN);pot(s,(0,-17,0),15,25,ORANGE,.35)
        for j in range(4):loop(s,(0,8+j*1.5,0),5.4,5.4,.75,SAND,plane='xz')
        tilt(s,.3)
    elif f=='trapdoor':
        ringwall(s,(0,-26,0),9,9,43,BROWN);loop(s,(0,18,0),10,10,1.6,SAND,plane='xz')
        s.ell((-8,23,-5),(12,2,11),BROWN);s.rod([(-9,18,-8),(-11,23,-8)],1,SAND)
        for j in range(15):s.rod([(8*math.cos(j),-23,8*math.sin(j)),(8*math.cos(j),15,8*math.sin(j))],.25,WHITE)
        tilt(s,.25)
    elif f=='orb':
        for a in np.linspace(0,math.tau,18,endpoint=False):s.rod([(0,0,0),(29*math.cos(a),27*math.sin(a),0)],.25,WHITE)
        pts=[]
        for a in np.linspace(0,math.tau*13,650):
            r=2+a*.31;pts.append((r*math.cos(a),r*.93*math.sin(a),.5))
        s.rod(pts,.22,CYAN);s.ell((3,-2,1),(2.5,3.2,1.5),BROWN)
    elif f=='funnel':
        for j in range(28):
            a=j*math.tau/28;s.rod([(27*math.cos(a),12,20*math.sin(a)),(13*math.cos(a),5,10*math.sin(a)),(5*math.cos(a),-6,4*math.sin(a)),(4*math.cos(a),-26,3*math.sin(a))],.3,WHITE)
        for y,r in [(12,27),(9,20),(5,13),(-3,7),(-12,5),(-23,4)]:loop(s,(0,y,0),r,r*.75,.3,CYAN,plane='xz')
    elif f=='bolas':
        branch(s);s.rod([(-16,23,0),(0,8,0),(19,-9,0),(15,-22,0)],.35,WHITE)
        s.ell((15,-23,0),(4.5,5,4),CYAN);s.ell((0,8,0),(3,4,2),BROWN)
        for q in (-1,1):
            for j in range(3):s.rod([(q*2,8,0),(q*(7+j*2),13-j*5,0),(q*(12+j*2),10-j*5,0)],.5,BROWN)
    elif f=='caddis':
        for j in range(11):
            y=-24+j*4.4;r=5+j*.45
            for a in np.linspace(0,math.tau,8,endpoint=False):s.ell((r*math.cos(a),y,r*math.sin(a)),(2.6,2,2.2),BROWN if j%3 else SAND)
        loop(s,(0,25,0),9.8,9.8,.9,DARK,plane='xz');s.ell((0,27,0),(4,4,4),BROWN)
    elif f=='puffer':
        for j in range(35):
            a=j*math.tau/35;s.rod([(10*math.cos(a),0,10*math.sin(a)),(18*math.cos(a+.08),3,18*math.sin(a+.08)),(29*math.cos(a),0,29*math.sin(a))],1,SAND)
        for r in [4,7,10]:loop(s,(0,0,0),r,r,.6,BROWN,plane='xz')
        tilt(s,.7)
    else:raise KeyError(f)

def geometry(spec,color):
    fam,f=RECIPES[spec.key];s=S(color)
    {'atmosphere':atmosphere,'ice':ice,'sediment':sediment,'architecture':architecture}[fam](s,f)
    if not s.parts:raise ValueError('Missing geometry: '+spec.key)
    v=np.concatenate([p[0][0][:,:3] for p in s.parts]);lo=v.min(0);hi=v.max(0);fac=62/max(hi-lo);center=(hi+lo)*.5
    for (v,ix),c,m,r in s.parts:v[:,:3]=(v[:,:3]-center)*fac
    return s.parts
