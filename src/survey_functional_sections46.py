"""Expose a geophone section and align the tribrach's actual supporting feet."""
import math
import numpy as np
import decade_objects_b11_46 as B
from decade_objects_b08_46 import _command,_pose,_linear,_face
from decade_objects_b02_46 import _Builder
from waterworks_cutaways46 import sector
KEYS={'survey_tribrach','geophone_sensor','automatic_optical_level'}
COLORS={k:B.COLORS[k] for k in KEYS}
def geometry(spec,color,base_parts=None):
    n,t,a,s,m,pose,feature,recipe=B.DATA[spec.key];b=_Builder(_linear(a))
    b.colors.update(a=_linear(a),s=_linear(s),m=_linear(m),d=_linear('25343B'),w=_linear('E5E1C9'),r=_linear('C05C43'),g=_linear('D3B164'),b=_linear('70A7B4'),v=_linear('6D9D84'),t=_linear('78563F'))
    if spec.key=='survey_tribrach':
        outline=[(-31,-18),(31,-18),(0,34)]
        _face(b,[(x,4,z) for x,z in outline],'a')
        _face(b,[(x,-3,z) for x,z in reversed(outline)],'a')
        for j in range(3):
            x,z=outline[j];u,v=outline[(j+1)%3]
            _face(b,[(x,-3,z),(x,4,z),(u,4,v),(u,-3,v)],'s')
        _command(b,'PIPE 0,8,0 y 9 13 8 m')
        for x,z in [(-23,-12),(23,-12),(0,24)]:
            b.C((x,-9,z),7,7,'s');b.R((x,-18,z),(x,-7,z),2,'m');b.C((x,-20,z),6,3,'m')
        b.B((21,5,0),(12,6,6),'s');b.E((-9,6,9),(4,1.4,4),'b')
    else:
        for index,command in enumerate(recipe.split(';')):
            if spec.key=='geophone_sensor' and index==0:
                sector(b,[(16,-14),(19,-14),(19,28),(16,28),(16,-14)],'a');continue
            _command(b,command.strip())
        if spec.key=='automatic_optical_level':b.E((0,7,30.5),(8.8,8.8,.7),'b')
    _pose(b,0,*pose)
    return [(mesh,c,.72 if tuple(c)==b.colors['m'] else .02,.26 if tuple(c)==b.colors['m'] else .65) for mesh,c,_,__ in b.parts]
