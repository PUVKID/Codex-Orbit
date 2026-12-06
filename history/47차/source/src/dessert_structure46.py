"""Existing desserts rebuilt without shared circular-cake silhouettes."""
import math
import numpy as np
from decade_botanical_b02_46 import _Builder
from botanical_b05_finalcontrast46 import _finish

def C(h):
    a=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
    return tuple(np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4))

COLORS={'baumkuchen':'#D6A456','dobos_torte':'#BE702D',
        'paris_brest':'#B87B40','halva':'#C9B88C'}
FEATURES={'baumkuchen':'옆으로 세운 나이테 단면의 바움쿠헨과 잘라낸 호',
 'dobos_torte':'스펀지와 초콜릿 크림 단면 위로 솟은 캐러멜 부채 조각',
 'paris_brest':'열린 고리 슈와 굽은 프랄린 크림 물결, 비스듬히 얹은 뚜껑',
 'halva':'깨 섬유질 결이 드러난 부서진 직육면체 할바와 작은 부스러기'}

def geometry(spec,color,base_parts=None):
    k=spec.key;b=_Builder(color);cream=C('EAD5A6');dark=C('583023');gold=C('C4802C')
    if k=='baumkuchen':
        # Upright annular segment, alternating real concentric baked layers.
        for j in range(12):
            r=10+j*.95
            pts=[(r*math.cos(t),r*math.sin(t),z) for z in (-7,7)
                 for t in np.linspace(-.45,math.pi*1.5,90)]
            ix=[]
            for n in range(89):ix += [n,n+1,n+90,n+1,n+91,n+90]
            b.mesh(pts,ix,cream if j%2 else gold)
        for z in (-7,7):
            for j in range(12):
                r=10+j*.95;b.tube([(r*math.cos(t),r*math.sin(t),z)
                    for t in np.linspace(-.45,math.pi*1.5,90)],.55,cream if j%2 else gold)
        b.box((16,-22,11),(18,4,11),cream,angle=.3)
        for j in range(5):b.tube([(8,-20+j*.7,7),(24,-20+j*.7,14)],.35,gold)
    elif k=='dobos_torte':
        triangle=[(-22,-16),(23,-16),(-14,19)]
        for j in range(11):b.wedge(triangle,1.7,cream if j%2 else dark,y=-16+j*1.7)
        # Three angled sugar-glass sails, not another closed round cake.
        for j in range(3):
            x=-15+j*11;pts=[(x,2.7,-12),(x+9,2.7,-12),(x+8,25-j*3,4)]
            b.mesh(pts,[0,1,2,2,1,0],C('E4A127'))
            b.ball((x+4,2.5,-9),(3,2,3),dark)
        for j in range(14):b.ball((-20+j%5*8,-17,(-1)**j*14),(1,.6,1.3),gold)
    elif k=='paris_brest':
        arc=np.linspace(-.25,math.pi*1.65,95)
        b.tube([(22*math.cos(t),-13,16*math.sin(t)) for t in arc],4.5,C('95602C'))
        for j,t in enumerate(np.linspace(-.2,math.pi*1.6,29)):
            b.ball((22*math.cos(t),-6+math.sin(j*1.5),16*math.sin(t)),(3,5,3),C('C8A174'))
        b.tube([(22*math.cos(t),8+6*math.cos(t),16*math.sin(t)-5) for t in arc],4,C('D69B54'))
        for j,t in enumerate(np.linspace(0,math.pi*1.5,24)):
            b.ball((22*math.cos(t),11+6*math.cos(t),16*math.sin(t)-5),(1.8,.4,.8),cream)
    else:
        b.wedge([(-25,-13),(7,-13),(10,12),(-24,15)],22,C('D5C49A'),y=-18)
        b.box((20,-13,7),(12,10,14),C('BCA675'),angle=.45)
        for j in range(47):
            x=-23+(j%12)*2;z=-11+(j//12)*7
            b.tube([(x,-6.8,z),(x+2,-6.6,z+2),(x+4,-6.8,z+1)],.28,cream if j%3 else C('8D7851'))
        for j in range(13):
            t=j*2.399;b.ball((20+7*math.cos(t),-18,12*math.sin(t)),(.7+j%3,.6,1),C('C7B17E'))
    return _finish(b)
