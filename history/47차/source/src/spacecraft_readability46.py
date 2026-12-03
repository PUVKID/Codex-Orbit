"""Work-only NASA mesh view/readability overlay. No mission is a new subject.

All triangles come from the frozen NASA-derived NPZ arrays. Only the explicitly
listed thin instrument booms use a diagrammatic length adaptation. Solar wings,
reflectors, bodies, landing gear and mission-specific equipment are retained.
"""
from functools import lru_cache
import copy,math
import numpy as np
import decade_objects_b06_46 as B

REVISION='46.spacecraft.readability.1'
COLORS=dict(B.COLORS)
SUBJECTS=B.SUBJECTS

def matrix(pose):
    rx,ry,rz=pose;cx,sx=math.cos(rx),math.sin(rx);cy,sy=math.cos(ry),math.sin(ry);cz,sz=math.cos(rz),math.sin(rz)
    return np.array(((cz,-sz,0),(sz,cz,0),(0,0,1)))@np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cx,-sx),(0,sx,cx)))

# Absolute NASA-array Euler poses, in radians; chosen from the actual eight-view
# source review and the principal faces of the native antenna / optical meshes.
POSES={
 'apollo_lunar_module':(.55,.2,.12),
 'cassini_orbiter':(1.12,-.34,-.23),
 'chandra_observatory':(.95,.40,-.3),
 'dawn_probe':(2.93,.22,.12),
 'deep_impact_probe':(.48,2.55,-.15),
 'deep_space_one':(.7,-.1,.3),
 'galileo_probe':(.95,-.15,-.3),
 'hubble_telescope':(.2,.3,-.35),
 'insight_lander':(1.12,.18,-.12),
 'webb_telescope':(.24,-1.26,-.2),
 'juno_probe':(1.22,.18,.28),
 'kepler_telescope':tuple(B.DATA['kepler_telescope']['pose']),
 'ladee_probe':tuple(B.DATA['ladee_probe']['pose']),
 'lro_probe':tuple(B.DATA['lro_probe']['pose']),
 'messenger_probe':(.15,1.12,-.22),
 'magellan_probe':tuple(B.DATA['magellan_probe']['pose']),
 'perseverance_rover':tuple(B.DATA['perseverance_rover']['pose']),
 'near_shoemaker':tuple(B.DATA['near_shoemaker']['pose']),
 'osiris_rex_probe':(.4,.85,.18),
 'parker_solar_probe':(.3,2.8,.15),
 'pioneer_ten':tuple(B.DATA['pioneer_ten']['pose']),
 'spitzer_telescope':tuple(B.DATA['spitzer_telescope']['pose']),
 'stardust_probe':(.4,.75,.2),
 'ulysses_probe':(1.15,.25,-.28),
 'viking_lander':tuple(B.DATA['viking_lander']['pose']),
 'voyager_probe':(1.15,-.25,.3),
 'ingenuity_helicopter':tuple(B.DATA['ingenuity_helicopter']['pose']),
 'fermi_telescope':(1.3,.2,1.3),
 'wmap_probe':tuple(B.DATA['wmap_probe']['pose']),
 'swift_observatory':tuple(B.DATA['swift_observatory']['pose']),
 'tess_telescope':tuple(B.DATA['tess_telescope']['pose']),
}
VIEW_NOTES={
 'cassini_orbiter':'Large high-gain dish with visible gold bus; side magnetometer boom shortened.',
 'chandra_observatory':'Optical tube shown obliquely with solar wings separated in projection.',
 'dawn_probe':'Solar-cell face rather than silver panel backs; bus and ion-engine end remain visible.',
 'deep_impact_probe':'Three-quarter instrument/bus view instead of dark circular end-on silhouette.',
 'webb_telescope':'Gold segmented primary faces the viewer while five-layer shield remains oblique.',
 'juno_probe':'Three solar wings open toward the viewer; no solar-panel scaling.',
 'messenger_probe':'Panel faces and gold/thermal-shield bus shown together.',
 'parker_solar_probe':'Heat-shield face and offset bus separate in a three-quarter view.',
 'ulysses_probe':'Dish and box bus enlarged by shortening only the exceptionally long transverse antenna.',
 'voyager_probe':'High-gain dish and asymmetric bus/RTG assembly; outer magnetometer boom shortened.',
 'fermi_telescope':'Detector box and broad solar-cell faces instead of edge-on wing silhouette.',
 'insight_lander':'Higher view opens two circular solar arrays and lander deck.',
 'galileo_probe':'Umbrella antenna and main bus shown separately from observation boom.',
 'stardust_probe':'Collector/bus and solar faces shown together.',
 'osiris_rex_probe':'Sampling spacecraft bus and solar wings retain a three-quarter view.',
}
# Native-coordinate hinge, outer-length multiplier. Central vertices do not move.
# Units refer to the frozen NPZ normalization, not metres.
BOOM_ADAPTATIONS={
 'ulysses_probe':dict(axes=[(0,0.,1.35,.065),(1,3.6,2.5,.15)],reason='Long transverse wire antenna and thin axial antenna; central dish/bus unchanged'),
 'cassini_orbiter':dict(axes=[(0,0.,12.,.20),(1,9.,12.,.20),(2,16.,12.,.20)],reason='Thin instrument appendages outside central dish/bus protected native box; retained 20% of outer length'),
 'voyager_probe':dict(axes=[(2,-4.,16.,.36)],reason='Outer magnetometer boom, beyond main dish/bus extent'),
}
# Only dark source materials on these spacecraft receive an exposure floor.
# Colour ratios survive; gold, white blankets, solar blue and copper stay local.
DARK_LIFT={
 'cassini_orbiter':.075,'chandra_observatory':.075,'dawn_probe':.085,
 'deep_impact_probe':.065,'webb_telescope':.085,'juno_probe':.075,
 'messenger_probe':.07,'parker_solar_probe':.085,'ulysses_probe':.095,
 'voyager_probe':.07,'fermi_telescope':.085,'insight_lander':.065,
 'stardust_probe':.07,'osiris_rex_probe':.065,
}

SOURCE_INFO=copy.deepcopy(B.SOURCE_INFO)
for key,row in SOURCE_INFO.items():
    row['attribution']=B.SOURCE_INFO[key]['attribution']+' Readability view/material adaptation: Codex Orbit.'
    row['readability_pose_radians']=POSES[key]
    row['readability_note']=VIEW_NOTES.get(key,'Preserve the already readable source-review pose and material relationships.')
    row['readability_boom_adaptation']=BOOM_ADAPTATIONS.get(key)
    row['readability_framing']='Uniform 96-unit bounding-sphere diameter' if key in DARK_LIFT else 'Preserve original framing' if key not in VIEW_NOTES else 'Uniform 76-unit bounding-sphere diameter'
    row['geometry_origin']='All source triangles remain NASA-derived; this overlay does not substitute authored spacecraft geometry.'

@lru_cache(maxsize=31)
def _parts(key):
    # The base owns integrity checking and its immutable source-pose cache.
    original=B._parts(key);undo=matrix(B.DATA[key]['pose']);rot=matrix(POSES[key]);parts=[]
    if key not in VIEW_NOTES:
        return [((v.copy(),idx.copy()),c,m,r) for (v,idx),c,m,r in original]
    adaptation=BOOM_ADAPTATIONS.get(key)
    for (old,idx),tint,metal,rough in original:
        v=old.copy();v[:,:3]=v[:,:3]@undo;v[:,3:]=v[:,3:]@undo
        if adaptation:
            for axis,origin,hinge,ratio in adaptation['axes']:
                d=v[:,axis]-origin;outer=np.abs(d)>hinge;derivative=np.where(outer,ratio,1.)
                v[:,axis]=origin+np.sign(d)*(np.minimum(np.abs(d),hinge)+np.maximum(np.abs(d)-hinge,0)*ratio)
                v[:,3+axis]/=derivative
            v[:,3:]/=np.linalg.norm(v[:,3:],axis=1)[:,None]
        v[:,:3]=v[:,:3]@rot.T;v[:,3:]=v[:,3:]@rot.T
        c=np.array(tint,float);floor=DARK_LIFT.get(key,0);lum=float(c@[.2126,.7152,.0722])
        if floor and lum<.085:
            c=np.clip(c+(floor-lum)*np.array([.94,.99,1.04]),0,1)
            # Dark foils stay satin charcoal and cannot disappear into backdrop.
            rough=max(rough,.43);metal=min(metal,.55)
        parts.append(((v,idx.copy()),tuple(c),metal,rough))
    a=np.concatenate([p[0][0][:,:3] for p in parts]);lo=a.min(0);hi=a.max(0);center=(lo+hi)*.5
    # A uniform camera-framing enlargement preserves physical panel/body ratios.
    # Bounding sphere, rather than frontal extent, guarantees every yaw fits.
    target=96. if key in DARK_LIFT else 76.
    scale=target/(2*np.linalg.norm(a-center,axis=1).max())
    for (v,idx),c,m,r in parts:v[:,:3]=(v[:,:3]-center)*scale
    return parts

def geometry(spec,color,base_parts=None):
    if spec.key not in COLORS:return base_parts
    return _parts(spec.key)
