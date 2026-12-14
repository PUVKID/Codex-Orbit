"""기존 꽃·열매·잎·악기의 개별 아트 디렉션. 색 변형을 새 소재로 세지 않습니다."""
import math
import numpy as np
from calendar_catalog import POOLS
from calendar_month46 import FEBRUARY

def rgb(value):return tuple((int(value[i:i+2],16)/255)**2.2 for i in (1,3,5))

_PALETTES={
 'rose':('#B91855','#FF9C58'),'tulip':('#F52C46','#FFF4AA'),'daffodil':('#FFF266','#FF831E'),
 'lily':('#FFF8EF','#DF7495'),'lotus':('#FF77BB','#FFF0AD'),'cherry':('#FFD5E6','#E84889'),
 'plum':('#DA2056','#FFE097'),'camellia':('#E21E34','#F9CF43'),'magnolia':('#FFF5D8','#C77BBA'),
 'hibiscus':('#D665E2','#FFD5F4'),'sunflower':('#FFD324','#D96B12'),'daisy':('#FFFDF1','#FFC02A'),
 'cosmos':('#ED378C','#FFCEEA'),'chrysanthemum':('#F6AB18','#FFF183'),'gerbera':('#FF6C48','#FFF0B5'),
 'dahlia':('#8F42DB','#FBA7F1'),'zinnia':('#FF5367','#FFF9BD'),'marigold':('#FF9A1E','#FFE848'),
 'carnation':('#FF8F9E','#FFF5DC'),'peony':('#E846A7','#FFCFEC'),'poppy':('#FF473B','#761B40'),
 'anemone':('#7167F2','#C7D3FF'),'ranunculus':('#FFD77C','#FFF8D9'),'bellflower':('#6051E5','#E9DFFF'),
 'morning_glory':('#247EEA','#DAF7FF'),'petunia':('#C322AF','#F6AAEC'),'foxglove':('#C651B8','#FFF0D2'),
 'lavender':('#A16BF2','#E1CCFF'),'hydrangea':('#52BFD9','#C1F5C7'),'lilac':('#C28AE4','#F5D2FF'),
 'gujeolcho':('#F9EEE2','#FFCE51'),
 'apple':('#F43648','#FFD99A'),'pear':('#D4B94C','#FFF1A9'),'quince':('#E8CB25','#8BC047'),
 'peach':('#FFB1A1','#F75C85'),'apricot':('#FFB12E','#FFE9AC'),'plum_fruit':('#623297','#D472BA'),
 'cherry_fruit':('#BF1448','#FF7C8D'),'grape':('#7D48D2','#D28FF6'),'orange':('#FF9417','#FFE097'),
 'mandarin':('#FFB31D','#FFF0B2'),'lemon':('#F0E52C','#FAFFD4'),'lime':('#74C938','#DAFF98'),
 'grapefruit':('#FF8159','#FFD695'),'strawberry':('#F22562','#FFE9A3'),'raspberry':('#D9397F','#FFA4C8'),
 'blackberry':('#302D71','#9A7FCC'),'blueberry':('#477AD4','#B5DEFF'),'banana':('#FFE039','#FFF5B0'),
 'pineapple':('#E3A43B','#FDE17D'),'mango':('#FFAB21','#F64E64'),'papaya':('#FFA23A','#FFDC79'),
 'kiwi':('#8FB940','#E8FFAF'),'watermelon':('#368856','#FF6877'),'melon':('#A8C77B','#FFF0A1'),
 'persimmon':('#F88F20','#FFC86B'),'pomegranate':('#C52D4D','#FF8EA7'),'fig':('#8B458E','#FFABB8'),
 'starfruit':('#E2E632','#FFFFB0'),'dragonfruit':('#EB367F','#FBEDEB'),'coconut':('#93603F','#FFF8E9'),
 'maple':('#F05932','#FFC746'),'ginkgo':('#FFD42E','#FFF4AB'),'oak':('#BA702E','#EDBB58'),
 'birch':('#BCD82E','#FFEF8A'),'beech':('#BB4C45','#FAB085'),'elm':('#91B843','#D9EC7B'),
 'willow':('#68BA9F','#DAF5B6'),'olive':('#92A89E','#E4E9D8'),'eucalyptus':('#64BDBB','#B4E4E2'),
 'poplar':('#D9BF42','#EAF68C'),'linden':('#A8CC4D','#F0E77A'),'ivy':('#387A73','#A4D8B4'),
 'grape_leaf':('#BD6C75','#F1BA7F'),'fig_leaf':('#658B44','#C5DF80'),'monstera':('#247F67','#6DCEB7'),
 'philodendron':('#617D90','#C6C9E4'),'lotus_leaf':('#5B9D8F','#ABE8CA'),'nasturtium':('#ABC651','#E5F18E'),
 'clover':('#50AB65','#AAE28A'),'oxalis':('#8F3F86','#F0A3D7'),'horse_chestnut':('#C78B47','#FFCC71'),
 'ash':('#D2B74C','#F4DF89'),'rowan':('#DB5843','#FFB47B'),'fern':('#4C997A','#AAE2AF'),
 'palm':('#559F69','#D6DB67'),'bamboo':('#8AB34D','#E6E58D'),'pine':('#368585','#9CC4B7'),
 'fir':('#437C7A','#B0CED2'),'rosemary':('#7FA4B0','#D9DDE6'),'mint':('#6CC69A','#C9F7CF'),
 'sage':('#B0BBB3','#E6E4DC'),
 'violin':('#A94727','#EBA44B'),'viola':('#51264E','#D9869E'),'cello':('#DF9442','#6C3527'),
 'bass':('#413834','#B87B4D'),'guitar':('#F2CA7D','#71382F'),'ukulele':('#43A9A1','#F6DDA7'),
 'mandolin':('#CD563A','#F7D590'),'lute':('#D9AB59','#66523F'),'harp':('#EBC448','#1E7774'),
 'lyre':('#CB8160','#BFDCD0'),'piano':('#202E47','#F2E7D7'),'accordion':('#BB3159','#EBC66A'),
 'xylophone':('#38B5CC','#EB5E82'),'marimba':('#C45F39','#D9A94B'),'kalimba':('#537CBA','#EBC47A'),
 'flute':('#B9D7E5','#F5FAE6'),'recorder':('#F0D07A','#81412C'),'clarinet':('#273B45','#B7CADD'),
 'oboe':('#503531','#E1A75B'),'bassoon':('#A94E29','#EDD4A7'),'saxophone':('#E4AB2E','#FFF1A9'),
 'trumpet':('#F0CC46','#E47934'),'trombone':('#CCA278','#EAF3F5'),'horn':('#D4A849','#878997'),
 'tuba':('#C68239','#F7D98B'),'snare':('#287FBE','#E7F1EA'),'bongo':('#D98542','#71BAA4'),
 'timpani':('#B37349','#E9C9A4'),'tambourine':('#D74962','#F8D76B'),'triangle':('#B7C8ED','#F4DFAD'),
 'handbell':('#EED06A','#525173')}
_MONTH_COLORS={
 'orchid':('#C95BDD','#FFE6B5'),'iris':('#5B63ED','#F0C248'),'snowdrop':('#F4FFF5','#84DAA1'),
 'crocus':('#B17EF1','#FFAB28'),'cyclamen':('#EF3D90','#FFE0E6'),'hellebore':('#A7C969','#DE8FBD'),
 'freesia':('#FFE52F','#ED891F'),'gladiolus':('#F07982','#FFF8AE'),'delphinium':('#3488F5','#D0ECFF'),
 'lupine':('#8E49D0','#FFBDEB'),'protea':('#E15D8A','#F8EAC0'),'celosia':('#EA274A','#FF9E36'),
 'anthurium':('#D6204B','#FFDA42'),'calla':('#FFF4CD','#DAAD31'),'passionflower':('#9162DD','#F8FAF0'),
 'cornflower':('#267BD8','#A7DFF5'),'pansy':('#5933A4','#FFD347'),'snapdragon':('#FFAE63','#EB568E'),
 'hollyhock':('#F45491','#FFEDC8'),'evening_primrose':('#FFE245','#EF9945'),'crocosmia':('#FF5C20','#FFC43D'),
 'allium':('#B76EE7','#E9D3FE'),'forget_me_not':('#58B6EA','#FFE970'),'edelweiss':('#FFF9DE','#B7C6A8'),
 'bokjumeoni':('#E83572','#EAC94E'),'yut_sticks':('#C48A45','#A22F32'),'bokjori':('#D9AE57','#6C9B57')}
_PALETTES.update(_MONTH_COLORS)
_PALETTES.update({
 'diya':('#F58B2E','#FFDF76'),'fanoos':('#28C6BE','#F4BD43'),
 'gingerbread_house':('#C57635','#F7F0D9'),'mooncake':('#DB9D3B','#8B472B'),
 'nutcracker':('#E63B54','#2B5C92'),'rice_cake_soup':('#D8EFF5','#F4C859'),
 'snow_globe':('#68CBE5','#EAD9FF'),'songpyeon':('#98D487','#F3D5A9'),
 'special_children':('#2FBECF','#ED4886'),'special_christmas':('#199779','#FFD065'),
 'special_christmas_eve':('#D6446E','#78D4CB'),'special_halloween':('#FA9135','#925AC0'),
 'special_hangul':('#E6DABD','#E04B54'),'special_new_year':('#FFCA3A','#3DAFD2'),
 'special_valentine':('#EE4888','#F7CB85'),'special_year_end':('#8CAFE5','#E6C04C'),
 'city_festival_balloon':('#EB7344','#F5C744'),'city_festival_carnival':('#AF49C6','#40CBB9'),
 'city_festival_culture':('#EC994C','#586CC9'),'city_festival_film':('#4F7099','#E8CD89'),
 'city_festival_flowers':('#E5619C','#A3D487'),'city_festival_lights':('#FAC853','#F8778A'),
 'city_festival_music':('#408DCA','#ED6F9C'),'city_festival_snow':('#A1DCF0','#E8D6F9')})
COLORS={k:colors[0] for k,colors in _PALETTES.items()}

# 1차 꽃: 실제 꽃의 구조를 따라 서로 다른 꽃머리·배치·곡면을 명시합니다.
# n, layers, petal width/length, cup curvature, head radius, head tilt, presentation
_FLOWERS={
 'rose':(7,6,8,13,13,0,.12,'close'),'tulip':(6,1,10,22,20,0,-.3,'stem'),
 'daffodil':(6,1,7,18,3,0,.24,'trumpet'),'lily':(6,1,5,26,-8,0,-.24,'lily'),
 'lotus':(8,4,10,20,7,0,.12,'lotus'),'cherry':(5,1,8,13,3,0,-.4,'branch'),
 'plum':(5,1,7,10,5,0,.3,'branch'),'camellia':(7,3,11,15,5,3,-.15,'close'),
 'magnolia':(9,1,8,25,17,0,.5,'stem'),'hibiscus':(5,1,15,21,4,4,.05,'column'),
 'sunflower':(22,2,4,18,1,12,-.2,'sun'),'daisy':(15,1,3.4,16,2,5,.55,'stem'),
 'cosmos':(8,1,10,20,-2,3,-.4,'stem'),'chrysanthemum':(24,5,2,19,9,2,.04,'close'),
 'gerbera':(24,3,3.2,22,2,5,-.12,'close'),'dahlia':(12,6,4.5,19,9,1,.4,'close'),
 'zinnia':(12,4,6,15,4,5,-.4,'stem'),'marigold':(16,4,4,17,8,2,.32,'close'),
 'carnation':(11,5,9,13,10,2,-.24,'ruffle'),'peony':(9,4,14,20,12,3,.15,'close'),
 'poppy':(4,1,18,23,5,5,-.35,'poppy'),'anemone':(7,1,12,21,4,7,.15,'anemone'),
 'ranunculus':(15,7,6,13,11,1,.4,'close'),'bellflower':(5,1,7,25,9,2,-.45,'star'),
 'morning_glory':(5,1,18,24,14,2,-.3,'funnel'),'petunia':(5,1,22,19,9,4,.4,'funnel'),
 'foxglove':(5,1,5,9,11,1,.15,'bells'),'lavender':(4,1,2.6,4.5,3,1,-.3,'spires'),
 'hydrangea':(4,1,4.5,6,1,1,.15,'sphere'),'lilac':(4,1,3,5,2,1,.35,'cone'),
 'gujeolcho':(13,1,2.4,22,-2,4,-.2,'wild')}

def _normal_mesh(vertices,triangles):
    vertices=np.asarray(vertices,dtype='f4');indices=np.asarray(triangles,dtype='u4')
    normals=np.zeros_like(vertices);tri=indices.reshape(-1,3)
    face=np.cross(vertices[tri[:,1]]-vertices[tri[:,0]],vertices[tri[:,2]]-vertices[tri[:,0]])
    for corner in range(3):np.add.at(normals,tri[:,corner],face)
    lengths=np.linalg.norm(normals,axis=1);normals[lengths<1e-8]=(0,0,1);lengths=np.maximum(lengths,1e-8)
    normals/=np.maximum(np.linalg.norm(normals,axis=1,keepdims=True),1e-8)
    return np.concatenate((vertices,normals),axis=1).astype('f4'),indices

def _flower(spec):
    from calendar_renderer import sphere_mesh,_transformed,rotation
    from fruit_surface import surface_tube
    n,layers,w,length,cup,eye,tilt,presentation=_FLOWERS[spec.key]
    palette=_PALETTES[spec.key];a,b=map(rgb,palette);green=rgb('#358C69');deep=rgb('#193E53');gold=rgb('#FFD348')
    parts=[]
    def orb(pos,scale,tint):parts.append((_transformed(sphere_mesh(1,18,12),pos,scale),tint,0.,.63))
    def rod(points,r=.8,tint=green):parts.append((surface_tube(points,r,False,10),tint,0.,.7))
    def petal(center,theta,width,long,bend,tint,ruffle=0):
        vertices=[];tri=[]
        for side in (-1,1):
            for j in range(15):
                t=j/14;shape=math.sin(math.pi*t)**(.52 if presentation=='poppy' else .78)
                for i in range(9):
                    u=i/4-1;x=width*shape*u;y=long*t
                    z=bend*t*t+ruffle*math.sin(u*9+t*12)*shape+.6*u*u+side*.35*shape
                    vertices.append((center[0]+x*math.cos(theta)-y*math.sin(theta),center[1]+x*math.sin(theta)+y*math.cos(theta),center[2]+z))
        side_count=135
        for side in range(2):
            for j in range(14):
                for i in range(8):
                    p=side*side_count+j*9+i;q=p+9
                    tri.extend((p,q,p+1,p+1,q,q+1) if side else (p+1,q,p,q+1,q,p+1))
        parts.append((_normal_mesh(vertices,tri),tint,0.,.58))
    def bloom(center,scale=1,phase=0):
        for layer in range(layers):
            shrink=1-layer/(layers+1)*.67
            for j in range(n):
                theta=math.tau*j/n+phase+layer*.27
                blend=(layer/max(1,layers-1))*.62+(j%3)*.055
                tint=tuple(a[q]*(1-blend)+b[q]*blend for q in range(3))
                petal((center[0],center[1],center[2]+layer*1.5*scale),theta,w*shrink*scale,length*shrink*scale,cup*shrink*scale,tint,
                    2.2*scale if presentation in ('ruffle','poppy') else .35*scale)
        if eye:
            orb((center[0],center[1],center[2]+layers*1.5+1),(eye*scale,eye*scale,2.5*scale),deep if presentation in ('poppy','anemone','sun') else gold)
        if presentation in ('lily','column','anemone','poppy','sun'):
            count=37 if presentation=='sun' else 12 if presentation in ('anemone','poppy') else 6
            for j in range(count):
                t=j*2.4;r=math.sqrt(j/count)*eye*.9 if presentation=='sun' else (eye+3)*scale
                x=center[0]+r*math.cos(t);y=center[1]+r*math.sin(t)
                if presentation=='sun':orb((x,y,center[2]+6),(1.0,1.,.8),rgb('#8B531E'))
                else:rod([(center[0],center[1],center[2]+3),(x,y,center[2]+10*scale)],.35*scale,gold);orb((x,y,center[2]+10*scale),(1.,1.6,1.),gold)
        if presentation=='column':rod([(center[0],center[1],6),(center[0]+4,center[1]+5,26)],1.2,gold)
        if presentation=='trumpet':
            # Central fluted trumpet, viewed obliquely rather than a flat disc.
            for j in range(12):
                t=math.tau*j/12
                rod([(math.cos(t)*3,math.sin(t)*3,1),(math.cos(t)*5,math.sin(t)*5,13),(math.cos(t)*8,math.sin(t)*8,17)],1.3,b)
    if presentation=='branch':
        rod([(-28,-23,-4),(-8,-7,-1),(15,8,1),(27,25,2)],1.8,rgb('#804C3C'))
        centers=((-14,-12,0), (8,6,2),(22,21,1)) if spec.key=='cherry' else ((-21,-16,0),(3,3,2))
        for i,c in enumerate(centers):bloom(c,.55 if spec.key=='cherry' else .8,i*.4)
    elif presentation in ('bells','spires','cone','sphere'):
        rod([(-7,-34,-5),(-3,-10,-2),(0,21,0)],1.1)
        if presentation=='sphere':
            for j in range(43):
                t=j*2.4;z=1-2*(j+.5)/43;r=math.sqrt(1-z*z)
                # Multiple small four-petal flowers form one hydrangea head.
                center=(17*r*math.cos(t),10+17*z,8*r*math.sin(t));bloom(center,.65,j*.4)
        elif presentation=='spires':
            for stalk,height in ((-9,21),(0,30),(9,17)):
                rod([(stalk*.4,-33,-4),(stalk,-4,0),(stalk,height,0)],.65)
                for j in range(13):
                    t=j*2.4;y=height-23+j*1.8;r=2.6*(1-j/22)
                    bloom((stalk+r*math.cos(t),y,r*math.sin(t)),.65,t)
        elif presentation=='cone':
            for j in range(57):
                t=j*2.4;y=-8+j*.58;r=(26-y)*.36+1
                bloom((r*math.cos(t),y,r*math.sin(t)),.65,t)
        else:
            for j in range(11 if presentation!='spires' else 19):
                y=-15+j*(3 if presentation=='spires' else 4);r=(18-y)*.24+2
                if presentation=='bells':
                    center=(r*(-1 if j%2 else 1),y,2);bloom(center,.48,.7*j)
                else:
                    t=j*2.4;bloom((r*math.cos(t),y,r*math.sin(t)),.43 if presentation=='spires' else .48,t)
    else:
        if presentation not in ('close','lotus','ruffle'):
            rod([(-9,-42,-7),(-4,-24,-3),(0,0,0)],1.15)
            petal((-5,-25,-3),-1.1,5,17,2,green)
            if presentation in ('stem','wild','sun'):petal((-7,-31,-5),1.2,4,13,-2,rgb('#7EBF55'))
        bloom((0,0,0))
        if presentation=='lotus':
            for j in range(8):
                t=j*math.tau/8;petal((0,-3,-5),t,10,27,-1,rgb('#65BA8B'))
    # Each flower has its own photographed posture, while the runtime still rotates continuously.
    matrix=rotation((1,0,0),tilt)@rotation((0,0,1),-.12 if presentation=='stem' else .08)
    result=[]
    for (v,i),t,m,r in parts:
        v=v.copy();v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T
        result.append(((v,i),t,m,r))
    return result

_PRESENTATIONS={
 'violin':(.15,0,-.5),'viola':(-.22,.5,.24),'cello':(.1,-.2,0),'bass':(.3,.4,-.2),
 'guitar':(.1,.2,.5),'ukulele':(-.1,-.35,-.6),'mandolin':(.3,.5,.35),'lute':(-.4,-.35,-.35),
 'flute':(.45,0,.4),'recorder':(-.1,.2,-.5),'clarinet':(.4,-.3,.17),'oboe':(-.3,.35,-.25),
 'bassoon':(.5,.2,.3),'piano':(.25,-.25,0),'accordion':(-.1,.4,-.2),'xylophone':(.6,0,-.2),
 'marimba':(.25,.2,.1),'kalimba':(.6,-.15,.3),'snare':(.55,.1,0),'bongo':(.35,-.25,.1),
 'apple':(.1,.2,-.13),'pear':(-.2,.3,.35),'mango':(.25,.4,-.5),'papaya':(.5,-.3,.2),
 'coconut':(.3,.1,-.35),'watermelon':(.2,-.4,.1),'pineapple':(-.2,.3,.15),'banana':(.5,.2,-.3)}

def _fruit_section(spec):
    """단면은 각 과일의 실제 씨·과육·껍질 구조로 구분합니다."""
    from calendar_renderer import sphere_mesh,_transformed,lathe,rotation
    from fruit_surface import surface_tube
    parts=[];key=spec.key
    def ball(pos,scale,tint,rough=.6):parts.append((_transformed(sphere_mesh(1,20,12),pos,scale),rgb(tint),0.,rough))
    def line(points,r,tint):parts.append((surface_tube(points,r,False,10),rgb(tint),0.,.65))
    if key=='coconut':
        outer=lathe([(0,-25),(12,-22),(23,-10),(25,1),(23.5,1),(20,-10),(10,-21),(0,-23)],56)
        inner=lathe([(0,-21),(10,-19),(20,-8),(23,1),(20.5,1),(18,-7),(9,-17),(0,-19)],56)
        parts.extend(((outer,rgb('#8F4B2D'),0.,.9),(inner,rgb('#FFF6DE'),0.,.62)))
        for j in range(34):
            t=j*2.4;line([(24*math.cos(t),-1,24*math.sin(t)),(21*math.cos(t),-10,21*math.sin(t)),(12*math.cos(t),-21,12*math.sin(t))],.26,'#5B3527')
        mat=rotation((1,0,0),.65)
        return [((np.concatenate((v[:,:3]@mat.T,v[:,3:]@mat.T),axis=1).astype('f4'),i),c,m,r) for (v,i),c,m,r in parts]
    settings={
        'kiwi':(20,27,12,'#855934','#82D33B'),
        'papaya':(20,34,13,'#D49725','#FF8F35'),
        'mango':(24,30,13,'#EE7C26','#FFC632'),
        'grapefruit':(29,26,15,'#F9C451','#F56D8A'),
        'fig':(22,28,13,'#713569','#F58D9B'),
        'pomegranate':(25,26,14,'#BC2854','#FFE1B2'),
        'lime':(18,20,13,'#4C962D','#BAEB65'),
        'lemon':(18,30,12,'#F2D42E','#FFF3A1')}
    if key=='watermelon':
        vertices=[(-28,-19,0),(28,-19,0),(0,25,0),(-28,-19,-15),(28,-19,-15),(0,25,-15)]
        triangles=[0,1,2,5,4,3,0,3,1,1,3,4,1,4,2,2,4,5,2,5,0,0,5,3]
        parts.append((_normal_mesh(vertices,triangles),rgb('#FA526F'),0.,.6))
        line([(-28,-19,1),(-15,-23,1),(0,-25,1),(15,-23,1),(28,-19,1)],3.3,'#247E52')
        line([(-27,-17,2),(-14,-20,2),(0,-22,2),(14,-20,2),(27,-17,2)],1.2,'#D9F3A2')
        for x,y in ((-12,-7),(10,-6),(0,8),(-5,-15),(16,-14)):
            ball((x,y,1.8),(1.2,2.3,.65),'#402739')
        return parts
    if key not in settings:return None
    w,h,depth,skin,flesh=settings[key]
    vertices=[];triangles=[]
    for j in range(25):
        phi=math.pi*j/24
        for i in range(41):
            theta=math.pi*i/40
            vertices.append((w*math.sin(phi)*math.cos(theta),h*math.cos(phi),-depth*math.sin(phi)*math.sin(theta)))
    for j in range(24):
        for i in range(40):
            p=j*41+i;q=p+41;triangles.extend((p,q,p+1,p+1,q,q+1))
    parts.append((_normal_mesh(vertices,triangles),rgb(skin),0.,.7))
    cap=[(0,0,.1)]+[(w*.94*math.cos(t),h*.94*math.sin(t),.1) for t in np.linspace(0,math.tau,81)]
    fan=[]
    for i in range(1,81):fan.extend((0,i,i+1))
    parts.append((_normal_mesh(cap,fan),rgb(flesh),0.,.58))
    if key=='kiwi':
        ball((0,0,.6),(5,17,.6),'#FFF5C5')
        for j in range(31):
            t=j*math.tau/31;ball((10*math.cos(t),19*math.sin(t),.9),(.8,1.5,.55),'#2E2B34')
    elif key=='papaya':
        ball((0,0,.6),(9,24,.8),'#6B3025')
        for j in range(47):
            t=j*2.4;radius=math.sqrt((j+.5)/47)
            ball((7.5*radius*math.cos(t),22*radius*math.sin(t),2),(1.7,1.9,1.4),'#30293D',.3)
    elif key=='mango':
        for x in (-12,-4,4,12):line([(x,-21,.7),(x,-5,1.1),(x,13,.7)],.42,'#E59015')
        for y in (-14,-4,6,16):line([(-15,y,.7),(0,y,1.1),(15,y,.7)],.4,'#E59015')
    elif key in ('grapefruit','lime','lemon'):
        for j in range(11 if key=='grapefruit' else 8):
            t=j*math.tau/(11 if key=='grapefruit' else 8)
            line([(0,0,.5),(w*.89*math.cos(t),h*.89*math.sin(t),.5)],.52,'#FFF2CD')
        ball((0,0,.8),(2.5,3,.7),'#FFF6E0')
    elif key=='fig':
        for j in range(90):
            t=j*2.4;rr=math.sqrt((j+.5)/90)
            ball((w*.72*rr*math.cos(t),h*.82*rr*math.sin(t),.7),(.45,.9,.35),'#FDE1AC')
    elif key=='pomegranate':
        for j in range(63):
            t=j*2.4;rr=math.sqrt((j+.5)/63)
            ball((w*.8*rr*math.cos(t),h*.83*rr*math.sin(t),1),(1.7,2.0,1.3),'#D5225B',.24)
        for j in range(6):
            t=j*math.tau/6;line([(0,0,2),(w*.87*math.cos(t),h*.88*math.sin(t),1)],.8,'#FFE5BB')
    return parts

def geometry(spec,color,base_parts):
    if spec.key in _FLOWERS:return _flower(spec)
    if spec.category=='열매':
        section=_fruit_section(spec)
        if section is not None:return section
    from calendar_renderer import rotation
    key=spec.key;a,b=map(rgb,_PALETTES[key]);result=[]
    # Existing individually modeled anatomy is preserved; material zones are enhanced locally.
    all_points=np.concatenate([part[0][0][:,:3] for part in base_parts]);low=all_points.min(0);high=all_points.max(0)
    span=np.maximum(high-low,1e-3)
    pose=_PRESENTATIONS.get(key,(0,0,0));matrix=rotation((1,0,0),pose[0])@rotation((0,1,0),pose[1])@rotation((0,0,1),pose[2])
    for (v,i),t,metal,rough in base_parts:
        v=v.copy();centroid=v[:,:3].mean(0);height=(centroid[1]-low[1])/span[1]
        tint=np.asarray(t,dtype=float)
        if spec.category=='잎':
            blend=max(0,min(1,height))*.72
            tint=np.array(a)*(1-blend)+np.array(b)*blend
            # Curl and relief follow long-axis proportion; veins remain separate raised parts.
            v[:,2]+=np.sin((v[:,1]-low[1])/span[1]*math.pi)*(1.6+spec.width*.055)
        elif spec.category=='악기':
            if metal<.3 and np.max(tint)-np.min(tint)<.28:tint=np.array(a)*.75+np.array(b)*.25*height
            rough=min(rough,.42 if spec.recipe in ('bowed','guitar','lute','piano') else .6)
        else:
            # Stronger petal faces or ripe surfaces keep their authored secondary materials.
            saturation=float(np.max(tint)-np.min(tint))
            if saturation>.06 and np.linalg.norm(tint-np.array(color))<.6:
                tint=np.array(a)*(.82+.18*height)+np.array(b)*.13*height
        v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T
        lengths=np.linalg.norm(v[:,3:],axis=1,keepdims=True);v[:,3:]/=np.maximum(lengths,1e-8)
        result.append(((v,i),tuple(np.clip(tint,0,1)),metal,rough))
    return result
