"""45차 신규 소재. 이름만 바꾼 변형을 별도 소재로 등록하지 않습니다."""
from types import MappingProxyType
from calendar_catalog import ObjectSpec

NEW_SUBJECTS=MappingProxyType({
    key:ObjectSpec(key,name,'특집','daily45_'+recipe,color,1,1,24,30,feature)
    for key,name,recipe,color,feature in (
        ('rice_cake_soup','떡국','soup','#F1DFC0','국그릇 속 납작한 떡과 고명'),
        ('songpyeon','송편','songpyeon','#D5D9AC','반달 모양의 쌀떡'),
        ('diya','디야 등잔','diya','#EAAF52','흙으로 빚은 기름 등잔과 불꽃'),
        ('fanoos','파누스 등','fanoos','#6AC4C0','금속 틀과 색유리로 만든 등'),
        ('mooncake','월병','mooncake','#D3A264','꽃 테두리와 음각 무늬의 구운 과자'),
        ('gingerbread_house','진저브레드 하우스','gingerbread','#CA9669','설탕 지붕과 과자 벽의 집'),
        ('snow_globe','스노 글로브','snowglobe','#B5DCE6','눈사람을 담은 유리 구와 받침'),
        ('nutcracker','호두까기 인형','nutcracker','#BA4649','군모와 수염이 있는 나무 인형'),
    )
})

def new_geometry(spec,color):
    import math
    import numpy as np
    from calendar_renderer import sphere_mesh,box,lathe,_transformed,rotation
    from fruit_surface import surface_tube
    parts=[]
    cream=(.83,.77,.62);gold=(.63,.36,.08);dark=(.025,.027,.023)
    brown=(.25,.105,.038);red=(.50,.035,.035);green=(.055,.19,.06)
    def add(mesh,pos=(0,0,0),tint=color,metal=0.,rough=.55):
        parts.append((_transformed(mesh,pos),tint,metal,rough))
    def ball(pos,scale,tint=color,metal=0.,rough=.55):
        add(_transformed(sphere_mesh(1,32,20),scale=scale),pos,tint,metal,rough)
    def block(size,pos,tint=color,angle=0.):
        add(_transformed(box(size,min(size)/8,4),angle=angle),pos,tint)
    def stroke(points,radius,tint=color,metal=0.):
        add(surface_tube(points,radius,False,10),tint=tint,metal=metal)
    def ring(radius,y,tint,r=1.,z=0):
        stroke([(radius*math.cos(t),y,radius*math.sin(t)+z) for t in np.linspace(0,math.tau,65)],r,tint)
    recipe=spec.recipe.removeprefix('daily45_')
    if recipe=='soup':
        add(lathe([(0,-18),(12,-18),(22,-8),(29,7),(28,10),(26,10),(24,5),(0,5)],64),tint=(.13,.25,.24),rough=.28)
        add(lathe([(0,5),(25,5),(25,5.6),(0,5.6)],64),tint=(.67,.56,.33))
        ring(28,9,(.64,.72,.67),.8)
        for x,z,angle in [(-12,-8,.2),(4,-11,-.5),(14,2,.8),(-9,8,-.3),(3,7,.4)]:
            mesh=_transformed(sphere_mesh(1,28,16),scale=(7,1.6,4),angle=angle)
            add(mesh,(x,6.5,z),cream)
        for x,z in [(-5,-1),(6,-2),(0,12)]:
            block((7,1,2),(x,8,z),(.75,.56,.07),.4)
        for x,z in [(7,6),(-13,1),(2,-8)]:block((4,1,1),(x,8,z),green,.6)
    elif recipe=='songpyeon':
        # 반달 평면을 두께가 있는 닫힌 표면으로 구성합니다.
        vertices=[];indices=[];steps=48
        for i in range(steps+1):
            t=math.pi*i/steps
            for j in range(25):
                p=math.tau*j/24
                vertices.append((25*math.cos(t),8*math.sin(p)*math.sin(t),16*math.sin(t)+6*math.cos(p)*math.sin(t),0,math.sin(p),math.cos(p)))
        for i in range(steps):
            for j in range(24):
                a=i*25+j;b=a+25;indices.extend((a,b,a+1,a+1,b,b+1))
        add((np.asarray(vertices,dtype='f4'),np.asarray(indices,dtype='u4')),tint=(.62,.71,.43),rough=.7)
        stroke([(24*math.cos(t),.5,1) for t in np.linspace(0,math.pi,40)],.65,(.73,.79,.55))
    elif recipe=='diya':
        add(_transformed(lathe([(0,-9),(10,-9),(22,0),(24,5),(22,7),(19,3),(0,1)],64),scale=(1,1,.72)),tint=(.34,.10,.035),rough=.82)
        add(_transformed(lathe([(0,2),(19,2),(0,2.3)],48),scale=(1,1,.72)),tint=(.45,.22,.015),rough=.22)
        stroke([(12,3,7),(19,6,10),(22,9,11)],1.4,cream)
        ball((22,16,11),(3.5,9,3.5),(.95,.34,.015))
        ball((22,14,12),(1.7,5,1.7),(1.,.77,.18))
    elif recipe=='fanoos':
        add(lathe([(0,-30),(18,-30),(18,-26),(12,-23),(12,13),(20,17),(13,24),(6,28),(0,32)],6),tint=(.055,.25,.24),metal=.35,rough=.25)
        for j in range(6):
            t=math.tau*j/6
            x,z=13*math.cos(t),13*math.sin(t)
            stroke([(x,-24,z),(x,15,z)],1.15,gold,.7)
        for y,radius in [(-27,18),(-23,13),(16,20),(24,13)]:
            points=[(radius*math.cos(t),y,radius*math.sin(t)) for t in np.linspace(0,math.tau,7)]
            stroke(points,1.5,gold,.7)
        stroke([(4*math.cos(t),34+4*math.sin(t),0) for t in np.linspace(0,math.tau,33)],.8,gold,.7)
    elif recipe=='mooncake':
        add(lathe([(0,-8),(22,-8),(25,-5),(25,4),(23,8),(0,8)],12),tint=(.47,.23,.065),rough=.8)
        ring(20,8.5,(.67,.37,.12),1.3)
        for j in range(12):
            t=math.tau*j/12
            ball((24*math.cos(t),0,24*math.sin(t)),(3,6,3),(.56,.27,.07))
        for j in range(8):
            t=math.tau*j/8
            stroke([(5*math.cos(t),9,5*math.sin(t)),(15*math.cos(t+.25),9,15*math.sin(t+.25))],1.,(.72,.44,.18))
        ring(5,9,(.72,.44,.18),1.)
    elif recipe=='gingerbread':
        block((40,29,32),(0,-10,0),brown)
        for z,normal in [(16.,1.),(-16.,-1.)]:
            verts=np.asarray([(-20,4,z,0,0,normal),(20,4,z,0,0,normal),(0,22,z,0,0,normal)],dtype='f4')
            add((verts,np.asarray([0,1,2] if normal>0 else [2,1,0],dtype='u4')),tint=brown)
        block((29,4,39),(-10,12,0),(.43,.20,.07),.62)
        block((29,4,39),(10,12,0),(.43,.20,.07),-.62)
        stroke([(-24,4,21),(0,23,21),(24,4,21)],2.3,cream)
        stroke([(-24,4,-21),(0,23,-21),(24,4,-21)],2.3,cream)
        for side in [-1,1]:
            block((8,9,1),(side*12,-8,16.5),(.71,.49,.10))
            stroke([(side*12,-13,18),(side*12,-3,18)],.6,cream)
        block((9,17,2),(0,-16,17),(.25,.07,.028))
        for y in [-22,-16,-10]:ball((3,y,18.5),(1.3,1.3,.6),red)
        block((7,14,7),(10,22,-7),brown)
    elif recipe=='snowglobe':
        add(lathe([(0,-27),(23,-27),(25,-22),(24,-17),(20,-14),(0,-14)],48),tint=(.24,.095,.025),rough=.4)
        ball((0,-9,0),(14,11,14),cream)
        ball((0,7,0),(9,9,9),cream)
        block((16,3,15),(0,14,0),dark);block((11,10,10),(0,20,0),dark)
        for x in [-3,3]:ball((x,9,8),(1,1,.7),dark)
        ball((0,5,9),(1.5,1.5,4),(.8,.3,.025))
        # 유리 구를 불투명 덩어리로 채우지 않고 윤곽과 반사선으로 표현합니다.
        for angle in [-.85,.65]:
            points=[(25*math.sin(t)*math.cos(angle),6+27*math.cos(t),25*math.sin(t)*math.sin(angle)) for t in np.linspace(.15,2.25,60)]
            stroke(points,.65,(.55,.77,.82))
        for x,y,z in [(-16,8,4),(13,16,5),(-10,25,-4),(16,-4,4)]:ball((x,y,z),(1,1,1),cream)
    elif recipe=='nutcracker':
        for side in [-1,1]:
            block((8,24,8),(side*6,-22,0),dark)
            block((10,6,15),(side*6,-35,3),dark)
            block((6,25,7),(side*17,-2,0),red)
            ball((side*17,-15,0),(3,4,3),cream)
        block((25,28,13),(0,-1,0),red)
        block((26,4,14),(0,-11,0),dark)
        ball((0,23,0),(11,12,9),(.71,.46,.27))
        block((24,19,19),(0,41,0),dark)
        block((27,3,20),(0,32,0),gold)
        for x in [-4,4]:ball((x,25,8),(1,1.5,.7),dark)
        for side in [-1,1]:block((9,3,2),(side*5,18,9),cream,side*.2)
        block((8,8,3),(0,12,8),cream)
        for y in [-4,3,10]:ball((0,y,7.5),(1.4,1.4,.8),gold,.5)
    else:raise ValueError('45차 소재 미지원: '+recipe)
    if recipe in ('soup','songpyeon','diya','mooncake'):
        # 위에서 보여야 알아볼 수 있는 음식의 윗면을 회전 중에도 읽기 쉽게 기울입니다.
        matrix=rotation((1,0,0),.65)
        tilted=[]
        for (vertices,indices),tint,metal,rough in parts:
            vertices=vertices.copy()
            vertices[:,:3]=vertices[:,:3]@matrix.T
            vertices[:,3:]=vertices[:,3:]@matrix.T
            tilted.append(((vertices,indices),tint,metal,rough))
        parts=tilted
    return parts
