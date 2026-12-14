"""Open actual vessel walls; do not cover the interior with a black solid box."""
import math
import numpy as np
import decade_objects_b09_46 as B
from decade_objects_b08_46 import _command,_pose,_linear,_face
from decade_objects_b02_46 import _Builder
KEYS={'stilling_well_gauge','packed_tower_aerator','pressure_sand_filter','activated_carbon_adsorber','rotating_biological_contactor','reverse_osmosis_spiral_element','cup_current_meter'}
COLORS={k:B.COLORS[k] for k in KEYS}
def sector(b,profile,c):
    # A genuine missing 120-degree sector, including exposed wall thickness.
    angles=np.linspace(math.pi*.84,math.pi*2.16,41)
    for lo,hi in zip(profile,profile[1:]):
        for u,v in zip(angles,angles[1:]):
            points=[(lo[0]*math.cos(u),lo[1],lo[0]*math.sin(u)),(lo[0]*math.cos(v),lo[1],lo[0]*math.sin(v)),(hi[0]*math.cos(v),hi[1],hi[0]*math.sin(v)),(hi[0]*math.cos(u),hi[1],hi[0]*math.sin(u))]
            points=list(dict.fromkeys(points))
            if len(points)>=3:_face(b,points,c)
    for t in (angles[0],angles[-1]):
        _face(b,[(r*math.cos(t),y,r*math.sin(t)) for r,y in profile[:-1]],c)
def geometry(spec,color,base_parts=None):
    n,t,a,s,m,pose,feature,recipe=B.DATA[spec.key];b=_Builder(_linear(a))
    b.colors.update(a=_linear(a),s=_linear(s),m=_linear(m),d=_linear('263239'),w=_linear('E7DFC9'),r=_linear('C95F41'),g=_linear('D5AD50'),b=_linear('4AA6B9'),v=_linear('7CA28C'),t=_linear('80634F'))
    commands=recipe.split(';');key=spec.key
    profiles={'stilling_well_gauge':[(20,-39),(23,-39),(23,27),(20,27),(20,-39)],'packed_tower_aerator':[(21,-35.5),(24,-35.5),(24,39.5),(21,39.5),(21,-35.5)],'activated_carbon_adsorber':[(18,-35),(21,-35),(21,35),(18,35),(18,-35)],'pressure_sand_filter':[(0,-36),(15,-33),(23,-23),(23,23),(15,34),(0,37),(0,34),(13,31),(20,21),(20,-21),(13,-30),(0,-33),(0,-36)]}
    for idx,cmd in enumerate(commands):
        if key in profiles and idx==0:
            sector(b,profiles[key],'a');continue
        if key in profiles and idx==1 and cmd.startswith('B '):continue
        if key=='rotating_biological_contactor' and cmd.startswith('O '):
            p=tuple(map(float,cmd.split()[1].split(',')));start=len(b.parts);b.C((0,0,0),23,2.2,'a');_pose(b,start,0,0,math.pi/2)
            for mesh,*_ in b.parts[start:]:mesh[0][:,:3]+=p
            continue
        if key=='reverse_osmosis_spiral_element' and idx in (1,2,3):
            if idx==1:
                angles=np.linspace(0,math.tau*3.4,160)
                for j,(u,v) in enumerate(zip(angles,angles[1:])):
                    ru=6+u*.86;rv=6+v*.86
                    _face(b,[(ru*math.cos(u),-25,ru*math.sin(u)),(rv*math.cos(v),-25,rv*math.sin(v)),(rv*math.cos(v),25,rv*math.sin(v)),(ru*math.cos(u),25,ru*math.sin(u))],'a' if j//46%2==0 else 's')
            continue
        if key=='cup_current_meter' and cmd.startswith('E '):continue
        _command(b,cmd)
    if key=='cup_current_meter':
        profile=[(8*math.sin(t),-5*math.cos(t)) for t in np.linspace(0,math.pi/2,12)]
        profile += [(7*math.sin(t),-4*math.cos(t)+.3) for t in np.linspace(math.pi/2,0,12)]
        for p in [(-24,-6,0),(12,-6,21),(12,-6,-21)]:b.L(p,profile,'a')
    _pose(b,0,*pose)
    return [(mesh,c,.72 if tuple(c)==b.colors['m'] else .02,.26 if tuple(c)==b.colors['m'] else .66) for mesh,c,_,__ in b.parts]
