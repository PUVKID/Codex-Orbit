"""Three distinct cereal dishes used to replace off-topic December assignments."""
import math,random
from decade_objects_b02_46 import _Builder
from decade_objects_b08_46 import _pose,_linear,_face
COLORS={'congee':'#DFDBC8','polenta':'#D5AD43','biryani':'#CD9A48','udon':'#4D798D','jumeok_bap_cylinder':'#4A5E43'}
FEATURES={'congee':'얕은 도자기 그릇의 부드럽게 풀어진 쌀죽과 남은 짧은 쌀알','polenta':'옥수수 알갱이 결이 보이는 두꺼운 폴렌타 조각의 절단면','biryani':'양손 냄비 안에 봉긋하게 쌓인 길쭉한 향신료 쌀알','udon':'깊은 그릇의 국물 안에 부드럽게 휜 굵고 둥근 밀가루 면과 파 고명','jumeok_bap_cylinder':'김으로 감싼 작고 가는 흰밥 말이와 매운 무·오징어 곁들임을 담은 충무김밥'}
SOURCE_INFO={k:{'kind':'authored_food_interpretation','topic_fit':'쌀 또는 옥수수가 주재료인 곡물 식사. 콩 퓌레·콩 완자는 포함하지 않음.'} for k in COLORS}
def geometry(spec,color,base_parts=None):
    b=_Builder(_linear(COLORS[spec.key]));b.colors.update(a=_linear(COLORS[spec.key]),w=_linear('EFE9D5'),s=_linear('ADAFA0'),d=_linear('8A6B43'),g=_linear('608358'),r=_linear('C98238'),m=_linear('A87951'),t=_linear('E1C881'))
    rng=random.Random({'congee':31,'polenta':47,'biryani':83,'udon':91,'jumeok_bap_cylinder':109}[spec.key])
    if spec.key=='congee':
        b.L((0,0,0),[(0,-19),(19,-19),(33,-8),(37,5),(35,7),(32,0),(26,-9),(0,-12)],'s')
        b.E((0,-1,0),(32,4,32),'w');b.O((0,6,0),35,1,'s','xz')
        for _ in range(65):
            theta=rng.random()*math.tau;r=math.sqrt(rng.random())*29;start=len(b.parts)
            b.E((r*math.cos(theta),2+rng.random(),r*math.sin(theta)),(1.9,.45,.6),'a');_pose(b,start,0,0,rng.uniform(-.5,.5))
        for x,z in [(-9,3),(1,-7),(12,5),(0,11)]:b.O((x,4,z),1.8,.55,'g','xz')
    elif spec.key=='polenta':
        outline=[(-32,-19),(24,-23),(34,17),(-19,28)]
        _face(b,[(x,8,z) for x,z in outline],'a');_face(b,[(x,-10,z) for x,z in reversed(outline)],'d')
        for j,(x,z) in enumerate(outline):
            u,v=outline[(j+1)%len(outline)];_face(b,[(x,-10,z),(x,8,z),(u,8,v),(u,-10,v)],'t')
        for _ in range(85):
            x=rng.uniform(-24,24);z=rng.uniform(-17,17);b.E((x,8.4,z),(.65,.38,.65),'t' if rng.random()<.7 else 'w')
        for _ in range(26):b.E((rng.uniform(-29,21),rng.uniform(-7,5),-21.4),(.5,.5,.3),'a')
    elif spec.key=='biryani':
        b.L((0,0,0),[(0,-19),(23,-19),(36,-9),(38,0),(36,2),(33,-5),(0,-11)],'m')
        b.O((0,1,0),36,1.1,'m','xz');b.E((0,1,0),(32,14,29),'t')
        for side in (-1,1):b.add(b.tube([(side*34,-3,-9),(side*44,0,-8),(side*45,1,8),(side*34,-3,9)],1.5,False,10),c='m')
        for _ in range(230):
            theta=rng.random()*math.tau;rho=math.sqrt(rng.random())*.96;x=31*rho*math.cos(theta);z=28*rho*math.sin(theta);y=1+14*math.sqrt(1-rho*rho)
            start=len(b.parts);b.E((0,0,0),(2.6,.6,.65),rng.choice(['w','a','t','r']));_pose(b,start,0,rng.uniform(-.18,.18),theta+rng.uniform(-.8,.8))
            for mesh,*_ in b.parts[start:]:mesh[0][:,:3]+=(x,y,z)
        for x,z in [(-8,-7),(10,2),(0,13)]:b.add(b.tube([(x,15,z),(x+4,16,z+1),(x+7,15,z+3)],.35,False,6),c='r')
    elif spec.key=='udon':
        b.L((0,0,0),[(0,-22),(18,-22),(32,-11),(38,9),(36,11),(32,1),(26,-10),(0,-15)],'a')
        b.E((0,1,0),(33,1.5,31),'d');b.O((0,10,0),36,1,'s','xz')
        for j in range(10):
            angle=j*.68;radius=8+j*1.7;points=[]
            for i in range(39):
                u=-2.2+i*4.8/38;x=radius*math.cos(u);z=(6+j*1.4)*math.sin(u)
                points.append((x*math.cos(angle)-z*math.sin(angle),4+1.1*math.sin(u*2+j),x*math.sin(angle)+z*math.cos(angle)))
            b.add(b.tube(points,1.45,False,9),c='w')
        for x,z in [(-9,12),(-1,16),(8,14),(14,8)]:b.O((x,7,z),2.1,.7,'g','xz')
    else:
        b.E((0,-13,0),(43,2,32),'s')
        for x,z in [(-22,-12),(-6,-12),(-22,12),(-6,12)]:
            start=len(b.parts);b.C((0,0,0),6.7,20,'a');_pose(b,start,0,math.pi/2,0)
            for mesh,*_ in b.parts[start:]:mesh[0][:,:3]+=(x,-4,z)
            for end in (-1,1):
                b.E((x,-4,z+end*10.2),(5.8,5.8,.6),'w')
                for j in range(7):
                    u=j*math.tau/7;b.E((x+3.8*math.cos(u),-4+3.8*math.sin(u),z+end*10.8),(.5,.8,.25),'t')
        for x,z in [(18,-15),(29,-10),(20,-4),(27,14)]:b.E((x,-7,z),(5,3,4),'r')
        for j in range(4):
            x=15+j*3;b.add(b.tube([(x,-7,6),(x+2,-5,13),(x-1,-6,20)],1.5,False,8),c='r')
    _pose(b,0,.03,.43,-.23 if spec.key!='polenta' else .28)
    return [(mesh,c,.32 if tuple(c)==b.colors['m'] else .02,.46 if tuple(c)==b.colors['m'] else .73) for mesh,c,_,__ in b.parts]
