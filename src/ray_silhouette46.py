"""Authored dorsal anatomy and distinct swimming attitudes for four fish."""
import math
from nature_visual46 import Sculpture, _hex_rgb, _transform, _normalized

COLORS={'hammerhead':'#718C96','sawfish':'#B59A62','manta':'#184C56','stingray':'#95704B'}
FEATURES={'hammerhead':'넓은 망치 머리와 높은 등지느러미를 가진 귀상어',
 'sawfish':'납작한 주둥이의 양쪽 톱니와 넓은 가슴지느러미를 가진 톱가오리',
 'manta':'접힌 삼각형 날개와 두 머리지느러미를 가진 만타가오리',
 'stingray':'황갈색 반점 원반과 가느다란 채찍 꼬리를 가진 노랑가오리'}

def geometry(spec,color,base_parts=None):
    k=spec.key;s=Sculpture(color);body=_hex_rgb(COLORS[k])
    pale=_hex_rgb('#E6DFCB');edge=_hex_rgb('#344956')
    if k=='hammerhead':
        s.ell((0,-2,0),(5.8,23,4.2),body);s.ell((0,20,0),(18,4,3.7),body)
        s.ell((0,-2,-2.8),(4,19,1.5),pale)
        for sign in (-1,1):
            s.eye_front(sign*17,21,2,1.2)
            s.fin([(sign*4,8,0),(sign*20,-4,-2),(sign*5,-7,0)],1.2,body)
            for j in range(5):s.rod([(sign*5,9-j*2,1),(sign*5.4,8-j*2,2)],.35,edge)
        s.fin([(0,7,3),(0,-7,3),(0,-1,17)],1.3,body)
        s.fin([(0,-22,0),(-5,-38,1),(0,-32,2),(9,-42,3),(3,-20,0)],1,edge)
        return _normalized(_transform(_transform(s.parts,angle=-.52),angle=.38,axis='y'))
    if k=='sawfish':
        s.ell((0,-8,0),(9,19,3.2),body)
        s.fin([(-2,4,0),(-1,37,0),(1,37,0),(2,4,0)],1,body)
        for sign in (-1,1):
            s.fin([(sign*5,0,0),(sign*23,-16,-1),(sign*6,-22,0)],1.2,body)
            s.eye_front(sign*4,1,3,1)
            for j in range(13):
                y=8+j*2.1;s.fin([(sign*1.6,y,0),(sign*5,y+.8,0),(sign*1.6,y+1.2,0)],.55,pale)
        s.fin([(0,-25,0),(-7,-39,0),(0,-33,0),(6,-39,0),(3,-24,0)],1,edge)
        s.fin([(0,-12,2),(0,-22,2),(0,-18,9)],1,body)
        return _normalized(_transform(s.parts,angle=.53))
    if k=='manta':
        s.ell((0,0,0),(8,18,3),body)
        for sign in (-1,1):
            s.fin([(sign*5,12,0),(sign*19,10,2),(sign*35,19,10),
                   (sign*26,-6,3),(sign*10,-19,-1),(0,-16,0)],2,body)
            s.rod([(sign*4,12,2),(sign*7,22,3),(sign*12,25,2),(sign*11,19,1)],1.8,body)
            s.eye_front(sign*8,13,3,1.1)
            s.fin([(sign*8,9,-2),(sign*26,11,0),(sign*20,-6,-2),(sign*7,-12,-3)],.7,pale)
        # Pale ventral tissue remains below the animal, never a ring on its back.
        s.ell((0,-2,-2.8),(7,13,.8),pale)
        s.rod([(0,-16,0),(2,-29,-2),(13,-39,-1),(20,-37,0)],.7,edge)
        return _normalized(_transform(s.parts,angle=-.27))
    s.ell((0,4,0),(22,23,3.7),body)
    for sign in (-1,1):
        s.fin([(sign*15,18,0),(sign*27,4,0),(sign*14,-17,-1)],1.5,body)
        s.eye_front(sign*5,15,3.4,1.2);s.ell((sign*8,11,3),(2.5,2,1),edge)
    for j in range(37):
        a=j*2.399963;rr=19*math.sqrt((j+.5)/37)
        s.ell((rr*math.cos(a),4+rr*math.sin(a),3.5),(.9,.9,.3),pale)
    s.rod([(0,-16,0),(-8,-27,0),(-3,-38,0),(17,-39,1),(27,-29,0)],.65,edge)
    return _normalized(_transform(s.parts,angle=.35))
