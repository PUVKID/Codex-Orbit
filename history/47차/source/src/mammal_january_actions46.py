"""January mammals composed as individual actions, with small supporting terrain."""
import math
import numpy as np
import mammal_january_scene46 as B

# Action, camera (roll/pitch/yaw), terrain, four knee/foot offsets.
SCENES = {
 'elephant':('천천히 걷는 코끼리',(.02,.27,-.68),'ochre',[(5,2,9,0),(-7,9,-13,13),(-4,1,-8,0),(6,5,12,6)]),
 'giraffe':('긴 보폭의 기린',(-.04,.18,.78),'savanna',[(7,2,13,1),(-8,10,-17,14),(-6,1,-12,0),(8,6,16,8)]),
 'rhinoceros':('흙턱을 넘는 코뿔소',(.12,.22,-.92),'clay',[(5,5,10,12),(-4,2,-8,3),(-3,0,-5,0),(2,4,7,7)]),
 'hippopotamus':('물가에서 쉬는 하마',(.02,.35,.98),'water',[(0,4,-3,8),(-4,7,-9,11),(3,4,5,9),(-3,8,-7,12)]),
 'dromedary':('모래 언덕을 걷는 단봉낙타',(.09,.16,-.55),'dune',[(9,0,16,-1),(-8,9,-13,13),(-8,2,-14,0),(9,7,15,10)]),
 'llama':('돌길을 오르는 라마',(.15,.24,1.03),'slate',[(6,6,13,14),(-5,2,-9,5),(-4,0,-7,0),(4,6,8,9)]),
 'alpaca':('발을 모으고 쉬는 알파카',(-.04,.31,-.96),'meadow',[(1,6,-5,10),(-3,8,-10,14),(2,7,7,12),(0,9,6,15)]),
 'horse':('앞발을 드는 말',(.08,.21,.59),'earth',[(6,12,3,24),(-4,2,-7,1),(-2,0,-3,0),(3,3,6,2)]),
 'zebra':('방향을 바꾸는 얼룩말',(-.08,.30,-1.03),'drygrass',[(8,5,14,7),(-6,11,-10,15),(-4,1,-7,0),(7,4,11,5)]),
 'donkey':('좁은 길을 디디는 당나귀',(.10,.17,.86),'stonepath',[(3,4,7,8),(-3,1,-5,0),(-3,1,-6,0),(4,6,8,10)]),
 'tapir':('숲 가장자리의 맥',(-.03,.30,-.64),'forest',[(4,2,8,1),(-5,6,-9,8),(-2,1,-5,0),(5,4,8,5)]),
 'camel':('낮은 자세로 쉬는 쌍봉낙타',(-.04,.24,1.12),'gravel',[(0,8,-8,17),(-2,8,-10,18),(2,7,10,16),(0,7,8,16)]),
 'bison':('힘 있게 디디는 들소',(.06,.22,-1.14),'prairie',[(7,1,12,0),(-5,7,-10,10),(-4,0,-7,0),(6,5,10,6)]),
 'muskox':('눈밭에 선 사향소',(-.03,.20,.90),'snow',[(1,1,2,0),(-1,2,-3,2),(-1,0,-2,0),(2,2,3,1)]),
 'yak':('비탈길을 오르는 야크',(.15,.26,-.73),'ice_slate',[(4,6,8,13),(-3,2,-5,3),(-2,0,-3,0),(3,5,6,8)]),
 'water_buffalo':('진흙 둑의 물소',(.01,.30,1.02),'mud',[(3,2,7,1),(-4,5,-7,7),(-3,0,-4,0),(4,2,6,4)]),
 'moose':('습지를 건너는 말코손바닥사슴',(.04,.25,-.94),'wetland',[(6,10,11,19),(-4,1,-8,1),(-5,1,-9,0),(5,7,9,12)]),
 'reindeer':('눈길을 걷는 순록',(-.06,.21,.64),'snow_track',[(8,2,14,1),(-7,10,-13,14),(-5,0,-9,0),(7,5,12,7)]),
 'gazelle':('땅을 박차는 가젤',(.12,.15,-.45),'sandstone',[(3,9,-4,17),(-5,6,-10,11),(4,0,10,-1),(1,3,9,4)]),
 'ibex':('바위턱을 딛는 아이벡스',(.18,.27,.82),'crag',[(1,8,4,15),(-3,4,-5,8),(-1,0,-3,0),(4,4,7,6)]),
 'bighorn':('몸을 돌리는 큰뿔양',(-.07,.32,-1.06),'redrock',[(4,3,9,4),(-4,8,-9,12),(-2,0,-5,0),(6,3,11,4)]),
 'warthog':('빠른 걸음의 혹멧돼지',(.06,.20,.72),'dust',[(5,4,11,5),(-6,7,-12,11),(-3,1,-7,0),(6,4,12,5)]),
 'boar':('숲 바닥을 걷는 멧돼지',(-.04,.29,-.85),'leafsoil',[(4,2,8,1),(-4,8,-9,12),(-3,0,-6,0),(5,3,9,5)]),
 'anteater':('앞발을 들어 탐색하는 큰개미핥기',(.07,.22,.56),'loam',[(4,10,2,18),(-3,1,-5,0),(-3,0,-5,0),(3,4,6,6)]),
 'aardvark':('땅을 파는 땅돼지',(-.11,.26,-1.02),'burrow',[(6,-2,12,-1),(-4,7,2,12),(-3,1,-6,0),(4,2,7,2)]),
 'armadillo':('낮은 돌을 넘는 아르마딜로',(.11,.25,.96),'pebble',[(2,4,6,7),(-3,1,-5,1),(-2,0,-4,0),(4,3,7,5)]),
 'pangolin':('꼬리로 균형 잡는 천산갑',(.15,.24,-.62),'mossstone',[(1,8,-2,13),(-2,6,-5,10),(-2,0,-4,0),(3,2,6,3)]),
 'porcupine':('몸을 돌리는 호저',(-.05,.34,.79),'shale',[(2,3,5,4),(-3,6,-6,9),(-2,0,-4,0),(4,2,7,3)]),
 'cheetah':('전력으로 달리는 치타',(.03,.17,-.52),'sprint',[(6,-1,12,1),(-7,9,-16,17),(-8,-1,-14,0),(9,8,17,13)]),
 'hedgehog':('작은 발로 걷는 고슴도치',(-.06,.32,1.13),'humus',[(2,2,5,3),(-3,4,-5,6),(-1,0,-3,0),(3,2,5,3)]),
}
COLORS=dict(B.COLORS)
FEATURES={k:v[0] for k,v in SCENES.items()}
COLORS['beaver']='#865737'
FEATURES['beaver']='물가에서 네 발로 이동하는 비버 · 납작한 비늘 꼬리'
PALETTE={'snow':'B9D9E0','snow_track':'92BDCF','ice_slate':'667F99','water':'316E7E','wetland':'487C75','mud':'746150','meadow':'659565','savanna':'B19A55','drygrass':'8F9857','forest':'48775C','mossstone':'5C8776','leafsoil':'785B4E','humus':'66536B','clay':'B57050','redrock':'A45C49','sandstone':'C9A274','dune':'C7A065','ochre':'AA8851','earth':'92734F','slate':'667D8B','stonepath':'8D9292','gravel':'A39480','prairie':'8B8862','crag':'7A848A','dust':'B39473','loam':'816947','burrow':'9E744C','pebble':'9B917C','shale':'79878A','sprint':'B1A16E'}

def beaver_scene():
    b=B._Builder(B.base._hex_rgb('#865737'))
    b.colors.update(a=B.base._hex_rgb('#865737'),w=B.base._hex_rgb('#BC9562'),d=B.base._hex_rgb('#302D25'),ear=B.base._hex_rgb('#644737'),land=B.base._hex_rgb('#467D7C'),shadow=B.base._hex_rgb('#305D61'))
    B._loft(b,[(-33,10,3,4),(-24,12,13,12),(-8,14,17,14),(12,15,15,12),(24,15,9,8)],'a')
    B._sweep(b,[(20,16,0,8),(28,18,0,7)],'a')
    B._loft(b,[(23,20,5,6),(31,20,8,7),(41,15,5,6),(47,13,2,4)],'a')
    # A broad horizontal paddle, not an upright person-like silhouette.
    tail=[(-68,1,1,3),(-61,2,1.7,11),(-47,3,2,13),(-35,5,2,8),(-29,7,2,3)]
    B._loft(b,tail,'d')
    for x,z in [(-60,6),(-54,10),(-47,11),(-40,8)]:
        b.R((x-2,5,-z),(x+2,5,z),.35,'ear')
    for shoulder,knee,foot in [((15,8,-8),(22,0,-10),(27,-5,-11)),((16,8,8),(17,0,11),(19,-5,12)),((-21,7,-9),(-27,-1,-11),(-23,-7,-13)),((-20,7,9),(-25,-1,12),(-31,-7,14))]:
        B._sweep(b,[(*shoulder,3),(*knee,2),(*foot,1.4)],'a');B._foot(b,foot,1.8,'paw')
    for sign in (-1,1):
        B._eye(b,34,23,sign*6.8,.45)
        b.E((25,26,sign*6),(2.4,2.7,1.3),'a');b.E((25.4,26.4,sign*7),(1.4,1.6,.4),'ear')
        for y in (12,14,16):b.R((43,y,sign*4),(50,y+1,sign*10),.12,'w')
    b.E((46,15,0),(1.5,1.5,3.4),'d')
    for z in (-.9,.9):b.B((47,10,z),(1.2,2,1.5),'w')
    B._face(b,[(-28,-10,20),(25,-10,17),(34,-10,-8),(-17,-10,-14),(-39,-10,5)],'land')
    out=[];angle=-.67;c,s=math.cos(angle),math.sin(angle);matrix=np.array(((c,0,s),(0,1,0),(-s,0,c)))
    for (v,ix),t,m,r in b.parts:
        v=v.copy();v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T;out.append(((v,ix),t,.01,.8))
    return out

def geometry(spec,color,base_parts=None):
    if spec.key=='beaver':return beaver_scene()
    if spec.key not in SCENES:return base_parts
    k=spec.key;action,pose,terrain,deltas=SCENES[k]
    a,w,d,oldpose,body,neck,head,original=B.DATA[k]
    legs=[]
    for limb,(kx,ky,fx,fy) in zip(original,deltas):
        shoulder,knee,foot=limb
        legs.append([shoulder,(knee[0]+kx,knee[1]+ky,knee[2]),(foot[0]+fx,foot[1]+fy,foot[2])])
    b=B._Builder(B.base._hex_rgb('#'+a))
    b.colors.update(a=B.base._hex_rgb('#'+a),w=B.base._hex_rgb('#'+w),d=B.base._hex_rgb('#'+d),p=B.base._hex_rgb('#B68B7B'),s=B.base._hex_rgb('#88857A'),t=B.base._hex_rgb('#6D6856'),water=B.base._hex_rgb('#496F7A'))
    B._loft(b,body,'a');B._sweep(b,neck,'a');B._loft(b,head,'a')
    radii={'elephant':(7,5,4.5),'rhinoceros':(7,4.2,3.4),'hippopotamus':(7,4.4,3.5),'bison':(6,3.2,2.5),'water_buffalo':(5,3,2.5)}.get(k,(3.4,1.8,1.1) if k in ('giraffe','horse','zebra','donkey','llama','reindeer','gazelle','ibex','moose','cheetah') else (4,2.1,1.6))
    kind='elephant' if k=='elephant' else 'rhino' if k=='rhinoceros' else 'hippo' if k=='hippopotamus' else 'horse' if k in ('horse','zebra','donkey') else 'paw' if k in ('anteater','aardvark','armadillo','pangolin','porcupine','cheetah','hedgehog') else 'hoof'
    for points in legs:
        B._sweep(b,[(*p,r) for p,r in zip(points,radii)],'a');b.E(points[1],(radii[1]*1.05,radii[1]*1.2,radii[1]),'a');B._foot(b,points[-1],radii[-1]*1.3,kind)
    B._details(b,k)
    if k=='giraffe':B._giraffe_pattern(b)
    # A low irregular terrain patch occupies only the area underneath the animal.
    floor=min(p[-1][1] for p in legs)-3
    land=B.base._hex_rgb('#'+PALETTE[terrain]);shadow=tuple(x*.62 for x in land);b.colors.update(land=land,land_shadow=shadow)
    x0=min(p[-1][0] for p in legs)-6;x1=max(p[-1][0] for p in legs)+6
    edge=[(x0,floor,-10),(x0+7,floor,-19),(x1-5,floor,-17),(x1,floor,-5),(x1-4,floor,14),(x0+9,floor,18),(x0-2,floor,6)]
    B._face(b,list(reversed(edge)),'land')
    for p,q in zip(edge,edge[1:]+edge[:1]):B._face(b,[p,q,(q[0],floor-2,q[2]),(p[0],floor-2,p[2])],'land_shadow')
    # Distinct supporting ledges follow the authored steps, without extra decorative objects.
    if terrain in ('slate','crag','redrock','pebble','ice_slate','stonepath'):
        for j,limb in enumerate(legs):
            x,y,z=limb[-1]
            if y>floor+7:
                B._face(b,[(x-6,floor,z-5),(x+6,floor,z-5),(x+5,y-2,z-4),(x-4,y-2,z-4)],'land_shadow')
                B._face(b,[(x-4,y-2,z-4),(x+5,y-2,z-4),(x+6,y-2,z+4),(x-5,y-2,z+5)],'land')
    roll,pitch,yaw=pose;cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw)
    matrix=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    out=[]
    for (v,ix),t,metal,rough in b.parts:
        v=v.copy();v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T;out.append(((v,ix),t,.01,.78))
    return out
