"""124 structural studies across geology, astronomy and microscopy.

Finite, volumetric interpretive sculptures. Spatial scales and colours are
deliberately compressed; these are not maps, medical models or measurements.
"""
import math
import numpy as np
from calendar_catalog import ObjectSpec
from calendar_renderer import box,lathe,_transformed
from decade_nature46 import _Sculpt

LANDFORMS=[
 ('land_mesa','메사','mesa'),('land_butte','뷰트','butte'),
 ('land_inselberg','도상구릉','inselberg'),('land_tor','토르 암괴','tor'),
 ('land_hoodoo','후두 침식기둥','hoodoo'),('land_natural_arch','자연암문','arch'),
 ('land_balanced_rock','균형바위','balanced'),('land_canyon','협곡','canyon'),
 ('land_badlands','악지','badlands'),('land_karst_tower','탑카르스트','karst'),
 ('land_sinkhole','싱크홀','sinkhole'),('land_cuesta','케스타','cuesta'),
 ('land_alluvial_fan','선상지','fan'),('land_river_delta','삼각주','delta'),
 ('land_meander','감입곡류','meander'),('land_oxbow','우각호','oxbow'),
 ('land_braided_river','망상하천','braid'),('land_waterfall','폭포','waterfall'),
 ('land_rapids','급류 여울','rapids'),('land_point_bar','포인트바','pointbar'),
 ('land_drumlin','드럼린','drumlin'),('land_esker','에스커','esker'),
 ('land_moraine','빙퇴석 제방','moraine'),('land_cirque','권곡','cirque'),
 ('land_arete','빙하 칼날능선','arete'),('land_hanging_valley','현곡','hanging'),
 ('land_fjord','피오르','fjord'),('land_tombolo','육계사주','tombolo'),
 ('land_spit','사취','spit'),('land_lagoon','석호','lagoon'),
 ('land_barrier_island','장벽섬','barrier'),
]
VOLCANIC=[
 ('geo_shield_volcano','순상화산','shield'),('geo_stratovolcano','성층화산','strato'),
 ('geo_cinder_cone','분석구','cinder'),('geo_maar','마르 분화구','maar'),
 ('geo_tuff_ring','응회환','tuff'),('geo_caldera','칼데라','caldera'),
 ('geo_lava_dome','용암돔','dome'),('geo_spatter_cone','스패터콘','spatter'),
 ('geo_fissure_eruption','열극 분화','fissure'),('geo_lava_fountain','용암분수','fountain'),
 ('geo_lava_lake','용암호','lake'),('geo_lava_tube','용암동굴','tube'),
 ('geo_lava_skylight','용암동굴 천창','skylight'),('geo_pahoehoe','새끼줄 용암','rope'),
 ('geo_aa_lava','아아 용암','aa'),('geo_pillow_lava','베개 용암','pillow'),
 ('geo_columnar_joint','주상절리','columns'),('geo_volcanic_neck','화산암경','neck'),
 ('geo_dike','암맥','dike'),('geo_sill','암상','sill'),
 ('geo_laccolith','병반','laccolith'),('geo_batholith','저반','batholith'),
 ('geo_volcanic_bomb','화산탄','bomb'),('geo_lapilli_bed','화산력 퇴적층','lapilli'),
 ('geo_ignimbrite','용결응회암층','ignimbrite'),('geo_volcanic_breccia','화산각력암','breccia'),
 ('geo_fumarole','분기공','fumarole'),('geo_geyser','간헐천','geyser'),
 ('geo_hot_spring','온천 분지','spring'),('geo_mud_pot','진흙탕 열수공','mud'),
 ('geo_hydrothermal_terrace','열수 계단지형','terrace'),
]
ASTRONOMY=[
 ('astro_spiral_galaxy','나선은하','spiral'),('astro_barred_galaxy','막대나선은하','barred'),
 ('astro_elliptical_galaxy','타원은하','elliptical'),('astro_lenticular_galaxy','렌즈은하','lenticular'),
 ('astro_irregular_galaxy','불규칙은하','irregular'),('astro_ring_galaxy','고리은하','ringgalaxy'),
 ('astro_interacting_galaxies','상호작용 은하','interacting'),
 ('astro_globular_cluster','구상성단','globular'),('astro_open_cluster','산개성단','open'),
 ('astro_binary_star','쌍성','binary'),('astro_contact_binary','접촉쌍성','contact'),
 ('astro_protoplanetary_disk','원시행성 원반','protoplanetary'),
 ('astro_black_hole_disk','블랙홀 강착원반','blackhole'),
 ('astro_crab_nebula','게성운','crab'),('astro_butterfly_nebula','나비성운','butterfly'),
 ('astro_ring_nebula','고리성운','ringnebula'),('astro_horsehead_nebula','말머리성운','horsehead'),
 ('astro_creation_pillars','창조의 기둥','pillars'),('astro_orion_nebula','오리온성운','orion'),
 ('astro_comet','혜성','comet'),('astro_asteroid','소행성','asteroid'),
 ('astro_saturn','토성','saturn'),('astro_lunar_crater','달 충돌구','impact'),
 ('astro_solar_prominence','태양 홍염','prominence'),('astro_sunspot','태양 흑점','sunspot'),
 ('astro_solar_corona','태양 코로나','corona'),('astro_cosmic_web','우주 거대 필라멘트','web'),
 ('astro_einstein_ring','아인슈타인 고리','einstein_ring'),
 ('astro_einstein_cross','아인슈타인 십자가','einstein_cross'),
 ('astro_stellar_bow_shock','항성 활꼴충격파','bowshock'),
 ('astro_supernova_1987a','초신성 1987A의 삼중고리','sn1987a'),
]
MICROSCOPY=[
 ('micro_amoeba','아메바','amoeba'),('micro_paramecium','짚신벌레','paramecium'),
 ('micro_stentor','나팔벌레','stentor'),('micro_vorticella','종벌레','vorticella'),
 ('micro_didinium','디디니움','didinium'),('micro_euplotes','유플로테스','euplotes'),
 ('micro_lacrymaria','라크리마리아','lacrymaria'),('micro_suctorian','흡관충','suctorian'),
 ('micro_actinophrys','태양충','actinophrys'),('micro_radiolarian','방산충','radiolarian'),
 ('micro_foraminifer','유공충','foraminifer'),('micro_choanoflagellate','깃편모충','choano'),
 ('micro_giardia','람블편모충','giardia'),('micro_trichomonas','질편모충','trichomonas'),
 ('micro_trypanosoma','트리파노소마','trypanosoma'),('micro_leishmania','리슈마니아','leishmania'),
 ('micro_bacteriophage','박테리오파지','phage'),('micro_tobacco_mosaic','담배모자이크바이러스','tmv'),
 ('micro_adenovirus','아데노바이러스','adeno'),('micro_coronavirus','코로나바이러스','corona'),
 ('micro_ebola','에볼라바이러스','ebola'),('micro_rabies','광견병바이러스','rabies'),
 ('micro_poxvirus','폭스바이러스','pox'),('micro_spirillum','나선균','spirillum'),
 ('micro_micrococcus','마이크로코쿠스','tetrad'),('micro_streptococcus','연쇄구균','strepto'),
 ('micro_staphylococcus','포도상구균','staph'),('micro_bacillus','바실루스','bacillus'),
 ('micro_vibrio','비브리오균','vibrio'),('micro_caulobacter','카울로박터','caulo'),
 ('micro_myxococcus','믹소코쿠스 자실체','myxo'),
]
TABLES=((LANDFORMS,'landforms'),(VOLCANIC,'volcanic'),(ASTRONOMY,'astronomy'),(MICROSCOPY,'microscopy'))
RECIPES={r[0]:(family,r) for table,family in TABLES for r in table}
PALETTE={'landforms':'#B7AA88','volcanic':'#9C9485','astronomy':'#92B9BE','microscopy':'#B4BD91'}
SUBJECTS={k:ObjectSpec(k,r[1],'특집','decade_nature_b03_'+k,PALETTE[f],1,1,28,35,
    '실제 '+r[1]+'의 구조를 축약한 입체 조형') for k,(f,r) in RECIPES.items()}

WATER=(.39,.63,.65);ROCK=(.48,.45,.37);LAVA=(.76,.40,.23);LIGHT=(.82,.78,.58)
def ring(s,center,rx,ry,r=.7,plane='xy',tint=None):
    pts=[]
    for a in np.linspace(0,math.tau,49):
        p=(rx*math.cos(a),ry*math.sin(a),0) if plane=='xy' else (rx*math.cos(a),0,ry*math.sin(a))
        pts.append(tuple(np.asarray(center)+p))
    s.rod(pts,r,tint)

def terrain(s,fn,extent=28,depth=4,tint=None):
    """Closed height field with area-weighted nonzero vertex normals."""
    n=32;vs=[];ix=[]
    for j in range(n+1):
        z=(j/n*2-1)*extent
        for i in range(n+1):
            x=(i/n*2-1)*extent;vs.append((x,float(fn(x,z)),z))
    for j in range(n):
        for i in range(n):
            a=j*(n+1)+i;ix.extend((a,a+n+1,a+1,a+1,a+n+1,a+n+2))
    boundary=list(range(n+1))+[j*(n+1)+n for j in range(1,n+1)]+[n*(n+1)+i for i in range(n-1,-1,-1)]+[j*(n+1) for j in range(n-1,0,-1)]
    bottom=min(p[1] for p in vs)-depth;center=len(vs);vs.append((0,bottom,0))
    for b in range(len(boundary)):
        a=boundary[b];c=boundary[(b+1)%len(boundary)];ia=len(vs);vs.extend(((vs[a][0],bottom,vs[a][2]),(vs[c][0],bottom,vs[c][2])))
        ix.extend((a,c,ia,ia,c,ia+1,center,ia+1,ia))
    p=np.asarray(vs,float);idx=np.asarray(ix,'u4').reshape(-1,3)
    normals=np.zeros_like(p);face=np.cross(p[idx[:,1]]-p[idx[:,0]],p[idx[:,2]]-p[idx[:,0]])
    for j in range(3):np.add.at(normals,idx[:,j],face)
    lengths=np.linalg.norm(normals,axis=1);normals[lengths<1e-8]=(0,-1,0)
    normals/=np.linalg.norm(normals,axis=1)[:,None]
    s.add((np.concatenate((p,normals),axis=1).astype('f4'),idx.reshape(-1)),tint)

def channel(s,pts,width=2,tint=WATER):
    s.rod(pts,width,tint)

def landform(s,r):
    f=r[2]
    if f in ('mesa','butte','inselberg','badlands','karst','sinkhole','cuesta','canyon','cirque','arete','hanging','fjord'):
        def height(x,z):
            q=math.hypot(x,z)
            if f=='mesa':return 2+20/(1+math.exp(min(50,(max(abs(x)*.8,abs(z))-16)*1.3)))
            if f=='butte':return 2+28/(1+math.exp(min(50,(q-9)*1.5)))
            if f=='inselberg':return 3+25*math.exp(-((x/11)**2+(z/15)**2))
            if f=='badlands':return 4+16*(abs(math.sin(x*.19)*math.cos(z*.17))**.7)*(1-.35*abs(z)/28)
            if f=='karst':return 2+sum(27*math.exp(-(((x-a)/4)**6+((z-b)/5)**6)) for a,b in ((-15,-8),(0,7),(14,-3),(-8,17)))
            if f=='sinkhole':return 19-17*math.exp(-(q/12)**6)
            if f=='cuesta':return 3+max(0,22*(1-(x+25)/48))*(1/(1+math.exp(min(50,-(x+17)*2))))
            if f=='canyon':return 23-21*math.exp(-((x-5*math.sin(z*.1))/5)**6)
            if f=='cirque':return 3+24*math.exp(-((q-16)/5)**2)*(1/(1+math.exp(-z*.4)))
            if f=='arete':return 3+26*math.exp(-(x/3.5)**2)*(1-.3*(abs(z)/28))
            if f=='hanging':return 4+20/(1+math.exp(min(50,-x))) - 9*math.exp(-((z-4)/5)**2)*(1/(1+math.exp(min(50,-x))))
            return 3+25*(1-math.exp(-(x/8)**4))*(1-.2*abs(z)/28)
        terrain(s,height)
        if f in ('canyon','fjord'):channel(s,[(5*math.sin(z*.1) if f=='canyon' else 0,3,z) for z in range(-27,28)],2.3 if f=='canyon' else 5)
        if f=='hanging':channel(s,[(24,15,4),(6,15,4),(0,15,4),(-1,4,4),(-15,4,4)],1.1)
        return
    if f in ('tor','hoodoo','balanced','arch'):
        terrain(s,lambda x,z:1+.5*math.sin(x*.2)*math.cos(z*.2))
        if f=='tor':
            for j in range(5):
                for i in range(2 if j<3 else 1):s.add(_transformed(box((14-j,5,10),1.3,4),((i-.5)*11,5+j*5,0),angle=j*.15))
        if f=='hoodoo':
            for x,h in ((-14,20),(0,30),(14,24)):
                s.cone((x,2,0),5,h);s.ell((x,h+2,0),(8,2.5,5),ROCK)
        if f=='balanced':s.rod([(0,2,0),(0,20,0)],3);s.ell((2,25,0),(15,8,8),ROCK)
        if f=='arch':
            pts=[(20*math.cos(t),3+27*math.sin(t),0) for t in np.linspace(0,math.pi,30)]
            s.rod(pts,5,ROCK)
        return
    terrain(s,lambda x,z:1+(.1*z if f in ('fan','delta') else 0))
    if f in ('fan','delta'):
        if f=='fan':
            for i in range(17):
                a=-1+i/8;pts=[(math.sin(a)*j,4-j*.06,20-j*math.cos(a)) for j in range(1,40)]
                s.rod(pts,1.2,(.70,.62,.43))
        else:
            channel(s,[(0,3,28),(0,3,8)],2)
            for i in range(7):channel(s,[(0,3,8),((i-3)*3,3,-4),((i-3)*8,3,-26)],1.2)
        return
    if f in ('meander','pointbar','oxbow','braid','rapids','waterfall'):
        if f=='braid':
            for j in range(4):channel(s,[(math.sin(z*.15+j)*8+(j-1.5)*6,3,z) for z in range(-27,28)],1.2)
        elif f=='waterfall':
            s.add(_transformed(box((38,20,18),1,3),(0,11,12)),ROCK)
            for x in range(-12,13,3):channel(s,[(x,22,20),(x,22,3),(x,4,0),(x,3,-12)],1.4)
        elif f=='oxbow':
            pts=[(17*math.cos(a),3,14*math.sin(a)) for a in np.linspace(-.8,4.0,45)];channel(s,pts,2)
            channel(s,[(-24,3,-22),(0,3,-23),(24,3,-22)],1.5)
        else:
            pts=[(math.sin(z*.14)*12,3,z) for z in range(-27,28)];channel(s,pts,2.3)
            if f=='pointbar':s.ell((8,3.2,9),(8,.7,9),(.72,.64,.44))
            if f=='rapids':
                for i in range(13):s.ell((math.sin(i)*9,5,(i-6)*4),(2,2,2),ROCK)
        return
    if f in ('drumlin','esker','moraine'):
        if f=='drumlin':
            for z in (-12,0,12):s.ell((0,4,z),(23,7,4),angle=.15)
        elif f=='esker':s.rod([(math.sin(z*.14)*10,4,z) for z in range(-27,28)],3.2)
        else:
            for i in range(30):
                a=-1.4+i*2.8/29;s.ell((22*math.sin(a),4,22*math.cos(a)-7),(2+i%3,2+i%4,3),ROCK)
        return
    if f in ('tombolo','spit','lagoon','barrier'):
        s.ell((0,1,0),(30,1,30),WATER)
        if f=='tombolo':
            s.ell((-20,5,0),(10,7,12));s.ell((22,5,0),(7,8,9));s.rod([(-17,3,0),(0,3,0),(21,3,0)],2.2)
        elif f=='spit':s.rod([(-25,4,-17),(-9,4,-12),(12,4,-10),(21,4,-4),(18,4,4)],2.2)
        elif f=='lagoon':
            ring(s,(0,3,0),22,18,2.4,'xz');s.ell((0,3,0),(16,.6,12),WATER)
        else:
            s.ell((-24,4,0),(5,4,28));s.rod([(8,3,-24),(12,4,-10),(10,4,8),(7,3,24)],2.2)

def volcanic(s,r):
    f=r[2]
    if f in ('shield','strato','cinder','maar','tuff','caldera','dome','spatter','lake'):
        heights={'shield':10,'strato':30,'cinder':19,'maar':4,'tuff':7,'caldera':16,'dome':22,'spatter':15,'lake':10}
        h=heights[f]
        def height(x,z):
            q=math.hypot(x,z)
            if f=='dome':return 2+math.sqrt(max(0,1-(q/16)**2))*h
            radius=23 if f in ('maar','caldera','lake') else (17 if f=='tuff' else 25)
            profile=h*max(0,1-q/radius)**(.65 if f=='shield' else 1.1)
            hole=17*math.exp(-(q/13)**6) if f=='caldera' else h*.7*math.exp(-(q/(12 if f in ('maar','lake','tuff') else 4))**4)
            return 3+profile-hole
        terrain(s,height)
        if f in ('maar','lake'):s.ell((0,0,0),(12,.7,12),WATER if f=='maar' else LAVA)
        if f=='strato':
            for j in range(4):ring(s,(0,5+j*4,0),21-j*4,21-j*4,.6,'xz',ROCK)
        if f=='spatter':
            for i in range(18):s.ell((math.cos(i*2.4)*6,7+i%6,math.sin(i*2.4)*6),(3,2,3))
        return
    if f in ('fissure','fountain','fumarole','geyser','spring','mud','terrace'):
        terrain(s,lambda x,z:2+.7*math.sin(x*.15)*math.cos(z*.2))
        if f=='fissure':
            s.rod([(-24,4,-14),(-9,4,-6),(3,4,1),(24,4,14)],1.8,LAVA)
            for x in range(-20,21,8):s.rod([(x,4,x*.6),(x,16+(x%7),x*.6)],1,LAVA)
        elif f in ('fountain','geyser','fumarole'):
            tint=LAVA if f=='fountain' else (.72,.77,.70)
            ring(s,(0,3,0),5,5,1,'xz',ROCK)
            for i in range(11):
                a=i*2.4;h=22+i%4*3
                pts=[(0,4,0),(math.cos(a)*3,h,math.sin(a)*3),(math.cos(a)*12,8,math.sin(a)*12)] if f!='fumarole' else [(0,4,0),(math.sin(i)*3,14,0),(math.sin(i+1)*6,25,i%3)]
                s.rod(pts,.9 if f=='fumarole' else .65,tint)
        elif f in ('spring','mud'):
            ring(s,(0,3,0),20,15,2,'xz');s.ell((0,3,0),(18,.7,13),WATER if f=='spring' else (.60,.54,.42))
            if f=='mud':
                for x,z in ((-8,-3),(4,5),(9,-6)):s.ell((x,5,z),(3,3,3));ring(s,(x,4,z),5,5,.4,'xz')
        else:
            for j in range(7):
                s.ell((j*3-8,3+j*3,0),(24-j*2,2,18-j*1.3));s.ell((j*3-8,5+j*3,0),(22-j*2,.5,16-j*1.3),WATER)
        return
    if f in ('tube','skylight'):
        for j in range(10):
            y=0 if f=='tube' else -6
            pts=[(14*math.cos(a),y+14*math.sin(a),j*4-18) for a in np.linspace(0,math.pi,25)]
            if f=='skylight' and 3<=j<=5:continue
            s.rod(pts,2.5)
        s.add(_transformed(box((30,3,42),1,3),(0,-2 if f=='tube' else -8,0)))
        return
    if f in ('rope','aa','pillow','columns','neck','bomb','lapilli','ignimbrite','breccia'):
        if f=='bomb':
            s.ell((0,0,0),(22,9,12),angle=.4)
            for i in range(9):s.rod([(-18+i*4,5,-7),(-15+i*4,8,0),(-18+i*4,5,7)],.5,ROCK)
            return
        terrain(s,lambda x,z:1)
        if f=='rope':
            for j in range(12):s.rod([(x,4+math.sin(x*.13+j)*.7,j*4-22+math.sin(x*.1)*3) for x in range(-25,26,2)],1.4)
        elif f in ('aa','breccia','lapilli'):
            for i in range(65):
                a=i*2.399;rr=25*math.sqrt((i+.5)/65);q=1.5 if f=='lapilli' else 2+i%4
                s.cone((rr*math.cos(a),2,rr*math.sin(a)),q,q*2,ROCK,sides=5,angle=i*.5)
        elif f=='pillow':
            for j in range(4):
                for i in range(5):s.ell(((i-2)*10+(j%2)*4,4+j*3,(j-1.5)*10),(7,4,5))
        elif f in ('columns','neck'):
            for i in range(19):
                a=i*2.4;rr=4*math.sqrt(i);h=(23+i%6) if f=='columns' else (34-rr)
                s.add(_transformed(lathe([(0,0),(3,0),(3,h),(0,h)],6,False),(rr*math.cos(a),2,rr*math.sin(a))))
        else:
            for j in range(5):
                s.add(_transformed(box((48,3,30),.4,2),(0,4+j*3,0)))
                for i in range(12):s.ell(((i%6-2.5)*7,5+j*3,(i//6-.5)*12),(3,.7,1),ROCK)
        return
    if f in ('dike','sill','laccolith','batholith'):
        # Geological cutaways show the intrusive body and surrounding beds.
        for j in range(5):s.add(_transformed(box((48,2,25),.3,2),(0,j*5,0)),(.61+j*.02,.57+j*.02,.45+j*.02))
        if f=='dike':s.add(_transformed(box((5,36,30),.5,2),(0,14,0),angle=-.3),ROCK)
        elif f=='sill':s.add(_transformed(box((52,4,30),.5,2),(0,12,0)),ROCK)
        elif f=='laccolith':s.ell((0,13,0),(20,8,16),ROCK);s.rod([(0,-6,0),(0,12,0)],2.5,ROCK)
        else:
            for x,y,z,rx,ry,rz in ((-9,7,0,17,17,15),(10,9,0,15,20,13),(2,-7,0,20,13,16)):s.ell((x,y,z),(rx,ry,rz),ROCK)

def star(s,p,r=1,tint=LIGHT):s.ell(p,(r,r,r),tint)
def spiral(s,center=(0,0,0),arms=2,size=24,bar=False):
    c=np.asarray(center);s.ell(center,(5,4,4),LIGHT)
    if bar:s.ell(center,(12,2,2),LIGHT)
    for j in range(arms):
        pts=[]
        for i in range(55):
            a=i*.075+j*math.tau/arms;rr=4+i/54*size
            pts.append(tuple(c+np.array([rr*math.cos(a),rr*.58*math.sin(a),math.sin(i*.4)*.6])))
        s.rod(pts,1.3)
        for i in range(0,55,5):star(s,pts[i],.7)

def astronomy(s,r):
    f=r[2];gas=(.56,.68,.66);dust=(.40,.46,.39)
    if f in ('spiral','barred','interacting'):
        if f=='interacting':
            spiral(s,(-13,5,0),2,14);spiral(s,(17,-5,0),2,11)
            s.rod([(-22,8,0),(-30,20,0),(-19,32,0)],1.2)
        else:spiral(s,arms=2 if f=='barred' else 3,bar=f=='barred')
        return
    if f in ('elliptical','lenticular','irregular','ringgalaxy','globular','open','web'):
        if f in ('elliptical','lenticular'):s.ell((0,0,0),(21,12 if f=='elliptical' else 3,9),gas)
        if f=='lenticular':s.ell((0,0,0),(7,8,7),LIGHT);ring(s,(0,0,0),25,6,1)
        if f=='ringgalaxy':
            ring(s,(0,0,0),24,17,2);star(s,(7,1,0),3)
            for j in range(12):
                a=j*math.tau/12;s.rod([(7,1,0),(24*math.cos(a),17*math.sin(a),0)],.45,gas)
                star(s,(24*math.cos(a),17*math.sin(a),0),1.5)
        if f=='web':
            nodes=[(-25,-15,0),(-8,8,2),(13,-11,-3),(27,19,0),(-19,25,3),(0,-26,4)]
            for a,b in ((0,1),(1,2),(2,3),(1,4),(2,5),(0,5),(4,3)):
                s.rod([nodes[a],nodes[b]],.7,gas)
            for p in nodes:
                for i in range(8):star(s,tuple(np.array(p)+np.array([math.sin(i)*2,math.cos(i)*2,math.sin(i*2)])),.7)
            return
        count=125 if f=='globular' else (45 if f in ('open','irregular') else 65)
        for i in range(count):
            a=i*2.399;rr=23*((i+.5)/count)**(.9 if f=='globular' else .5)
            p=(rr*math.cos(a),rr*math.sin(a)*(1 if f in ('globular','open') else .55),math.sin(i*.7)*rr*.25)
            if f=='irregular':p=(p[0]+math.sin(i*.31)*8,p[1]+math.cos(i*.17)*7,p[2]);s.ell(p,(3,2,2),gas)
            else:star(s,p,.6)
        return
    if f in ('binary','contact','protoplanetary','blackhole','saturn'):
        if f in ('binary','contact'):
            star(s,(-12 if f=='binary' else -7,0,0),9)
            star(s,(14 if f=='binary' else 7,0,0),8)
            if f=='binary':ring(s,(0,0,0),27,13,.45,tint=dust)
            else:s.ell((0,0,0),(8,4,4),LIGHT)
        elif f=='saturn':
            star(s,(0,0,0),12,gas)
            for j in range(7):ring(s,(0,0,0),17+j*1.6,6+j*.6,.7,tint=(.72,.68,.51))
        else:
            if f=='blackhole':
                star(s,(0,0,0),7,(.10,.17,.18))
                ring(s,(0,0,0),10,10,1.8,tint=LIGHT)
            else:star(s,(0,0,0),4,LIGHT)
            for j in range(8):
                if f=='protoplanetary' and j in (2,5):continue
                ring(s,(0,0,0),12+j*2,4+j*.8,.9,tint=gas)
        return
    if f in ('crab','butterfly','ringnebula','horsehead','pillars','orion','bowshock','sn1987a'):
        if f=='crab':
            for j in range(16):
                a=j*math.tau/16;s.rod([(0,0,0),(15*math.cos(a),12*math.sin(a),math.sin(j)*5),(26*math.cos(a+.14),21*math.sin(a+.14),0)],.9,gas)
                s.rod([(15*math.cos(a),12*math.sin(a),0),(23*math.cos(a-.2),22*math.sin(a-.2),3)],.5,LIGHT)
            star(s,(0,0,0),2)
        elif f=='butterfly':
            for sign in (-1,1):
                for j in range(7):s.ell((sign*(9+j*2),j%3-1,0),(8,4+j,3+j*.5),gas,angle=sign*.4)
            s.ell((0,0,0),(2,7,3),dust)
        elif f=='ringnebula':
            for z in (-3,0,3):ring(s,(0,0,z),22,16,2.2,tint=gas)
            star(s,(0,0,0),.8)
        elif f=='horsehead':
            s.rod([(-5,-25,0),(-3,-5,0),(-8,9,0),(-1,19,0),(12,17,0),(15,10,0),(5,8,0)],5,dust)
            s.cone((-2,18,0),2,8,dust,angle=.2)
        elif f=='pillars':
            for x,h,w in ((-17,27,5),(0,37,6),(17,20,4)):
                s.rod([(x,-22,0),(x-3,h-23,0),(x+2,h-16,0)],w,dust);s.ell((x+2,h-16,0),(w+3,5,4),gas)
        elif f=='orion':
            for i in range(20):
                a=i*2.399;rr=22*math.sqrt((i+.5)/20);s.ell((rr*math.cos(a),rr*.6*math.sin(a),math.sin(i)*3),(7,4,3),gas)
            for x,y in ((-3,-1),(2,0),(0,4),(5,5)):star(s,(x,y,5),1.2)
        elif f=='bowshock':
            star(s,(0,0,0),3)
            for j in range(4):
                pts=[(18*math.cos(a)+j*2,24*math.sin(a),0) for a in np.linspace(-1.2,1.2,40)];s.rod(pts,.8,gas)
        else:
            ring(s,(0,0,0),18,9,1,tint=LIGHT)
            for sign in (-1,1):ring(s,(0,sign*15,0),25,8,.8,tint=gas)
            star(s,(0,0,0),1.5)
        return
    if f in ('comet','asteroid','impact'):
        if f=='comet':
            star(s,(15,2,0),5,dust);s.ell((15,2,0),(7,6,5),gas)
            for j in range(9):s.rod([(12,2,0),(-8,j-4,0),(-32,8+j*.6,j*.5)],.7,gas)
            s.rod([(15,2,0),(-34,1,0)],1.1,LIGHT)
        elif f=='asteroid':
            for p,size in (((-10,0,0),(12,9,8)),((6,2,0),(10,13,9)),((14,-3,0),(7,7,6))):s.ell(p,size,dust)
            for j in range(8):ring(s,(j*4-14,3+math.sin(j)*3,7),2+j%2,2,.6,tint=gas)
        else:
            terrain(s,lambda x,z:2+8*math.exp(-((math.hypot(x,z)-16)/3)**2)-5*math.exp(-(math.hypot(x,z)/12)**6),tint=dust)
            s.cone((0,-2,0),3,7,gas)
        return
    if f in ('prominence','sunspot','corona'):
        if f=='sunspot':
            s.ell((0,0,0),(26,7,23),LIGHT);s.ell((0,7,0),(12,1.5,9),dust);s.ell((0,8,0),(6,1,5),(.19,.27,.26))
            for i in range(30):
                a=i*math.tau/30;s.rod([(8*math.cos(a),8,6*math.sin(a)),(15*math.cos(a),7,12*math.sin(a))],.5,gas)
        else:
            star(s,(0,-9,0),17,LIGHT)
            if f=='prominence':
                for j in range(7):s.rod([(-13+j*.8,2,0),(-19+j,17,0),(-7+j,27,0),(8+j*.5,19,0),(12+j*.3,3,0)],.75,(.74,.45,.30))
            else:
                for i in range(32):
                    a=i*math.tau/32;r=27+5*math.cos(a*2);s.rod([(17*math.cos(a),-9+17*math.sin(a),0),(r*math.cos(a),-9+r*math.sin(a),0)],.7,gas)
        return
    if f in ('einstein_ring','einstein_cross'):
        s.ell((0,0,0),(5,7,4),gas)
        if f=='einstein_ring':ring(s,(0,0,0),21,21,1.1,tint=LIGHT)
        else:
            for a in (0,math.pi/2,math.pi,math.pi*1.5):star(s,(18*math.cos(a),18*math.sin(a),0),2.3)

def cilia(s,pos,size,n=35):
    x,y,z=pos;rx,ry,rz=size
    for i in range(n):
        a=i*2.399;p=(x+rx*math.cos(a),y+ry*math.sin(a),z+rz*.7)
        s.rod([p,(p[0]+math.cos(a)*2.7,p[1]+math.sin(a)*2.7,p[2]+1)],.3)

def microbe(s,r):
    f=r[2];dark=(.40,.48,.34);pale=(.78,.79,.61)
    if f in ('amoeba','actinophrys','radiolarian','foraminifer'):
        if f=='amoeba':
            s.ell((0,0,0),(12,10,7))
            for i in range(7):
                a=i*math.tau/7;h=15+i%3*3;s.rod([(4*math.cos(a),4*math.sin(a),0),(h*math.cos(a),h*math.sin(a),math.sin(i)*3)],3)
            s.ell((1,1,5),(4,4,2),dark)
        elif f=='foraminifer':
            for i in range(13):
                a=i*.68;rr=2+i*1.25;q=2+i*.32;s.ell((rr*math.cos(a),rr*math.sin(a),0),(q,q,q*.7));ring(s,(rr*math.cos(a),rr*math.sin(a),q*.65),q*.5,q*.5,.35,tint=dark)
        elif f=='radiolarian':
            for i in range(9):
                a=i*math.pi/9;pts=[(15*math.sin(t)*math.cos(a),15*math.cos(t),15*math.sin(t)*math.sin(a)) for t in np.linspace(0,math.tau,48)];s.rod(pts,.55)
            for y in (-10,-5,0,5,10):ring(s,(0,y,0),math.sqrt(225-y*y),math.sqrt(225-y*y),.5,'xz')
            for i in range(12):
                a=i*2.399;s.rod([(12*math.cos(a),12*math.sin(a),0),(26*math.cos(a),26*math.sin(a),0)],.65)
        else:
            s.ell((0,0,0),(9,9,9))
            for i in range(38):
                a=i*2.399;phi=math.acos(1-2*(i+.5)/38);p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
                s.rod([p*8,p*24],.4)
        return
    if f in ('paramecium','didinium','euplotes','lacrymaria','stentor','vorticella','suctorian','choano'):
        if f in ('stentor','vorticella','choano'):
            if f=='stentor':s.add(lathe([(0,-25),(2,-22),(3,-10),(9,12),(13,19),(11,20),(8,11),(0,-19)],28))
            elif f=='vorticella':
                pts=[(math.cos(i*.5)*3,i*.7-26,math.sin(i*.5)*3) for i in range(32)];s.rod(pts,.7)
                s.add(_transformed(lathe([(0,0),(3,1),(8,10),(10,14),(8,15),(4,4),(0,2)],28),(0,-4,0)))
            else:
                s.ell((0,-4,0),(6,8,5))
                for i in range(17):
                    a=i*math.tau/17;s.rod([(5*math.cos(a),1,5*math.sin(a)),(10*math.cos(a),14,10*math.sin(a))],.4)
                s.rod([(0,3,0),(1,18,0),(-3,29,0)],.5)
            if f!='choano':
                for i in range(30):
                    a=i*math.tau/30;y=20 if f=='stentor' else 11;s.rod([(10*math.cos(a),y,10*math.sin(a)),(13*math.cos(a),y+3,13*math.sin(a))],.35)
        elif f=='suctorian':
            s.rod([(0,-23,0),(0,-4,0)],1.3);s.ell((0,3,0),(9,10,7))
            for i in range(18):
                a=i*2.399;p=(22*math.cos(a),3+22*math.sin(a),math.sin(i)*5);s.rod([(0,3,0),p],.65);s.ell(p,(1.4,1.4,1.4),pale)
        elif f=='lacrymaria':
            s.ell((0,-13,0),(9,12,6));s.rod([(0,-6,0),(2,8,0),(-4,22,0),(1,32,0)],1.5);s.ell((1,32,0),(3,4,3));cilia(s,(0,-13,0),(9,12,6),20)
        else:
            size=(11,23,6) if f=='paramecium' else ((12,12,9) if f=='didinium' else (17,11,5))
            s.ell((0,0,0),size);s.ell((2,3,size[2]*.8),(4,7,1.5),dark)
            if f=='didinium':
                for y in (-6,6):
                    for i in range(24):
                        a=i*math.tau/24;s.rod([(10*math.cos(a),y,8*math.sin(a)),(15*math.cos(a),y+1,12*math.sin(a))],.4)
                s.cone((0,10,0),4,9)
            elif f=='euplotes':
                for i in range(10):s.rod([(-13+i*3,-5,3),(-15+i*3,-14,4)],.7)
            else:cilia(s,(0,0,0),size,60);s.rod([(6,-10,5),(4,0,6),(7,8,5)],1,dark)
        return
    if f in ('giardia','trichomonas','trypanosoma','leishmania'):
        if f=='trypanosoma':
            pts=[(math.sin(i*.35)*5,i*3-24,0) for i in range(17)];s.rod(pts,3);s.rod([(p[0]+3,p[1],2+math.sin(i)*2) for i,p in enumerate(pts)],.65,dark)
        else:
            s.ell((0,0,0),(11 if f=='giardia' else 7,18 if f=='giardia' else 12,5))
            if f=='giardia':
                for x in (-4,4):s.ell((x,4,4),(2.5,3,1),dark)
                ring(s,(0,-4,4),7,8,.55,tint=dark)
        n=8 if f=='giardia' else (4 if f=='trichomonas' else 1)
        for i in range(n):
            x=(i-(n-1)*.5)*2;s.rod([(x,-8,0),(x+math.sin(i)*5,-21,0),(x-4,-31,2)],.45)
        if f=='trichomonas':s.rod([(5,9,0),(10,0,2),(5,-13,0)],1)
        return
    if f in ('phage','tmv','adeno','corona','ebola','rabies','pox'):
        if f=='phage':
            s.add(_transformed(lathe([(0,0),(9,4),(9,13),(0,18)],5,False),(0,5,0)))
            s.rod([(0,5,0),(0,-15,0)],2)
            for i in range(6):
                a=i*math.tau/6;s.rod([(0,-12,0),(12*math.cos(a),-18,12*math.sin(a)),(18*math.cos(a),-28,18*math.sin(a))],.65)
        elif f in ('tmv','ebola'):
            pts=[(0,i*2-28,0) for i in range(29)] if f=='tmv' else [(math.sin(i*.18)*10,i*1.5-30,math.cos(i*.18)*3) for i in range(42)]
            if f=='tmv':s.add(lathe([(4,-28),(4,28),(1.5,28),(1.5,-28),(4,-28)],28))
            else:s.rod(pts,2)
            if f=='tmv':
                helix=[(4.5*math.cos(i*.35),i*.2-28,4.5*math.sin(i*.35)) for i in range(280)];s.rod(helix,.45,dark)
            else:s.rod([(10,25,0),(7,32,0),(-1,32,0),(-4,25,0),(2,21,0)],2)
        elif f=='rabies':
            s.add(lathe([(0,-25),(9,-25),(9,8),(7,16),(3,20),(0,21)],24))
            for j in range(7):ring(s,(0,j*5-21,0),9.3,9.3,.45,'xz',dark)
        elif f=='pox':
            s.add(box((25,36,18),5,5))
            for i in range(30):s.ell(((i%6-2.5)*4,(i//6-2)*6,9),(1.4,2,.8),dark)
        else:
            if f=='adeno':
                phi=(1+math.sqrt(5))/2;points=[]
                for a in (-1,1):
                    for b in (-phi,phi):points.extend(((0,a,b),(a,b,0),(b,0,a)))
                p=np.array(points,float);vertices=[];indices=[]
                for a in range(12):
                    for b in range(a+1,12):
                        for c in range(b+1,12):
                            q=p[[a,b,c]]
                            if not all(abs(np.linalg.norm(q[j]-q[(j+1)%3])-2)<1e-7 for j in range(3)):continue
                            normal=np.cross(q[1]-q[0],q[2]-q[0]);normal/=np.linalg.norm(normal)
                            if np.dot(normal,q.mean(0))<0:q=q[[0,2,1]];normal=-normal
                            start=len(vertices);vertices.extend([(*list(t*7),*list(normal)) for t in q]);indices.extend((start,start+1,start+2))
                s.add((np.asarray(vertices,'f4'),np.asarray(indices,'u4')))
            else:s.ell((0,0,0),(13,13,13))
            for i in range(30 if f=='corona' else 12):
                a=i*2.399;phi=math.acos(1-2*(i+.5)/(30 if f=='corona' else 12));p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
                s.rod([p*12,p*(18 if f=='corona' else 23)],.6)
                if f=='corona':s.ell(p*19,(2,2,2),dark)
        return
    if f in ('spirillum','tetrad','strepto','staph','bacillus','vibrio','caulo','myxo'):
        if f=='spirillum':s.rod([(math.cos(i*.2)*6,i*.7-28,math.sin(i*.2)*6) for i in range(80)],2)
        elif f=='tetrad':
            for x in (-6,6):
                for y in (-6,6):s.ell((x,y,0),(6,6,6))
        elif f=='strepto':
            for i in range(11):s.ell((math.sin(i*.45)*7,i*5-25,0),(3.5,3.5,3.5))
        elif f=='staph':
            for i in range(25):
                a=i*2.399;rr=14*math.sqrt((i+.5)/25);s.ell((rr*math.cos(a),rr*math.sin(a),math.sin(i*1.6)*6),(4,4,4))
        elif f=='bacillus':
            for i in range(4):s.ell((math.sin(i)*3,i*13-20,0),(5,7,5));s.ell((math.sin(i)*3,i*13-20,4),(2,3,1),dark)
        elif f=='vibrio':
            s.rod([(7*math.cos(a),12*math.sin(a),0) for a in np.linspace(-1.1,1.1,25)],3)
            s.rod([(3,-11,0),(-5,-23,0),(2,-32,0),(-2,-39,0)],.5)
        elif f=='caulo':
            s.ell((0,8,0),(6,12,5));s.rod([(0,-3,0),(1,-24,0)],.8);s.ell((1,-25,0),(5,1.5,3),dark)
            s.rod([(0,19,0),(5,28,0),(0,35,0)],.4)
        else:
            for x,h in ((-15,16),(0,28),(15,20)):
                s.rod([(x,-12,0),(x,-12+h,0)],2);s.ell((x,-12+h,0),(7,6,6))

def geometry(spec,color):
    family,r=RECIPES[spec.key];s=_Sculpt(color)
    {'landforms':landform,'volcanic':volcanic,'astronomy':astronomy,'microscopy':microbe}[family](s,r)
    if not s.parts:raise ValueError('Missing structure: '+spec.key)
    xyz=np.concatenate([p[0][0][:,:3] for p in s.parts]);lo=xyz.min(0);hi=xyz.max(0)
    center=(lo+hi)*.5;factor=62/max(hi-lo)
    for (v,ix),t,m,r in s.parts:v[:,:3]=(v[:,:3]-center)*factor
    return s.parts
