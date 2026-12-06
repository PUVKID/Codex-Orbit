"""Reproductive fern morphology staged as three-dimensional plants and underside studies.

Existing taxa only. No new subject, hue-derived identity, or date-seeded geometry.
"""
import math
import numpy as np
import decade_botanical_b08_46 as B
from botanical_visual46 import _copy_pose

KEYS=tuple(B.GROUPS['botanical_b08_fern_sporophytes'])
COLORS={k:B.COLORS[k] for k in KEYS}
SOURCE_INFO={k:dict(B.SOURCE_INFO[k],display_scope='Pixel interpretation: reproductive structure and curved frond, not a botanical measurement') for k in KEYS}
# Authored orientation and continuous depth curvature, preserving connected organs.
VIEWS={
 'osmunda_regalis':((.24,-.45,-.34),(.45,-.2,.30)),
 'osmundastrum_cinnamomeum':((.12,.36,.10),(-.35,.24,.40)),
 'botrychium_lunaria':((.35,-.35,.55),(.50,.24,-.35)),
 'ophioglossum_vulgatum':((.30,.18,-.62),(.65,-.20,.30)),
 'angiopteris_evecta':((.20,.36,.21),(-.45,.35,.45)),
 'ptisana_salicina':((.35,-.35,-.47),(.6,.15,-.30)),
 'sphaeropteris_medullaris':((.35,.35,-.12),(.45,-.40,.25)),
 'dicksonia_antarctica':((.25,-.4,.34),(-.5,.4,-.25)),
 'leptopteris_hymenophylloides':((.45,.12,-.36),(.75,-.2,.35)),
 'todea_barbara':((.20,-.32,.53),(-.35,.25,.45)),
 'dipteris_conjugata':((.45,.2,.08),(.70,.10,-.25)),
 'matonia_pectinata':((.35,-.25,-.54),(-.5,.15,.35)),
 'schizaea_dichotoma':((.15,.25,.26),(.35,-.2,-.3)),
 'actinostachys_pennula':((.30,-.2,-.4),(-.45,.3,.25)),
 'anemia_mexicana':((.28,.22,.26),(.6,-.2,.35)),
 'onoclea_sensibilis':((.25,-.4,-.29),(-.40,.3,.3)),
 'matteuccia_struthiopteris':((.38,.32,.12),(.45,.20,-.4)),
 'oceaniopteris_gibba':((.28,-.3,-.46),(-.35,-.15,.5)),
 'diplazium_esculentum':((.38,-.34,-.67),(.35,-.2,.45)),
 'athyrium_filix_femina':((.28,.28,.63),(-.45,.25,.35)),
 'asplenium_scolopendrium':((.42,-.25,.37),(.70,.2,-.4)),
 'polystichum_aculeatum':((.25,.42,-.29),(-.4,.25,.5)),
 'dryopteris_filix_mas':((.40,-.32,.56),(.65,-.25,.35)),
 'pteris_cretica':((.38,.35,-.38),(-.5,.15,.5)),
 'adiantopsis_radiata':((.45,-.28,.42),(.45,-.3,.25)),
 'astrolepis_sinuata':((.25,.4,-.53),(.65,.2,-.4)),
 'parahemionitis_arifolia':((.45,-.3,.28),(-.5,.25,.35)),
 'pellaea_rotundifolia':((.36,.4,-.47),(.4,-.15,-.5)),
 'cyrtomium_falcatum':((.30,-.38,.61),(-.5,.3,.45)),
 'woodwardia_radicans':((.42,.26,-.28),(.7,-.25,.3)),
 'cibotium_barometz':((.22,-.4,.45),(-.4,.25,-.35)),
}
MACROS={
 'ptisana_salicina':('synangium',15,0),
 'diplazium_esculentum':('paired',12,1),
 'athyrium_filix_femina':('j',17,5),
 'asplenium_scolopendrium':('line',10,0),
 'polystichum_aculeatum':('shield',14,6),
 'dryopteris_filix_mas':('kidney',16,3),
 'astrolepis_sinuata':('scales',10,2),
 'parahemionitis_arifolia':('net',19,0),
 'cyrtomium_falcatum':('round',15,1),
}
FEATURES={k:B.FEATURES[k]+' · 입체 잎과 생식 구조 중심 구성' for k in KEYS}

def macro_leaf(b,k,a,fertile,stem):
    kind,width,lobes=MACROS[k]
    start=(-6,-26,0);end=(5,29,0)
    B.twig(b,(-10,-34,-1),start,stem,1)
    if kind=='net':B.veinleaf(b,start,end,width,a,stem,n=7,heart=True)
    else:B.leaf(b,start,end,width,a,stem,lobes=lobes)
    count=9 if kind in ('line','paired') else 7
    for j in range(count):
        u=.18+j*.67/(count-1);y=-26+55*u;x=-6+11*u
        radius=width*math.sin(math.pi*u)**.65
        if lobes:radius*=.65+.35*math.cos(u*math.tau*lobes)
        radius*=.84
        z=2*math.sin(math.pi*u)+1.3
        for side in (-1,1):
            px=x+side*radius*.46
            if kind=='line':
                b.tube([(x+side*.9,y,z),(x+side*radius*.84,y+3.4,z)],.60,fertile)
            elif kind=='paired':
                for delta in (-.8,.8):b.tube([(x+side*2,y+delta,z),(x+side*radius*.81,y+3+delta,z)],.38,fertile)
            elif kind=='net':
                b.tube([(x,y,z),(x+side*radius*.78,y+3,z),(x+side*radius*.4,y+8,z)],.46,fertile)
            elif kind=='scales':
                for n in range(3):
                    q=(x+side*radius*(.25+n*.22),y+1.4*n,z)
                    for dx,dy in ((-1.2,0),(1.2,0),(0,-1.2),(0,1.2)):b.tube([q,(q[0]+dx,q[1]+dy,q[2]+.2)],.22,fertile)
            elif kind=='round':
                for n in range(2):b.ball((x+side*radius*(.34+n*.30),y+n*2,z),(1.1,1.1,.6),fertile)
            else:B.sori(b,(px,y,z),1,fertile,kind,step=3)
    if k=='asplenium_scolopendrium':
        # Continuous blade and parallel lines form a tongue, not a second pinnate branch.
        for side in (-1,1):b.tube([(-6+11*u+side*width*math.sin(math.pi*u)**.65,-26+55*u,2*math.sin(math.pi*u)) for u in np.linspace(.05,.96,45)],.32,a)
    if k=='ptisana_salicina':
        # A broad attached fertile pinna with paired fused sporangia.
        b.ball((-10,-30,-2),(5,4,4),stem)
    if k=='cyrtomium_falcatum':
        B.twig(b,(-10,-34,-2),(-19,-9,-3),stem,.65)
        B.leaf(b,(-19,-9,-3),(-30,10,-3),6,a,stem,1)

def organic_depth(parts,coefficients):
    ax,ay,twist=coefficients;output=[]
    for (vertices,indices),color,metal,rough in parts:
        v=vertices.copy();x=v[:,0].astype(float);y=v[:,1].astype(float)
        v[:,2]+=ax*x*x/70+ay*y*y/70+twist*x*y/70
        dx=(2*ax*x+twist*y)/70;dy=(2*ay*y+twist*x)/70
        normals=v[:,3:].astype(float);normals[:,0]-=dx*normals[:,2];normals[:,1]-=dy*normals[:,2]
        normals/=np.maximum(np.linalg.norm(normals,axis=1)[:,None],1e-12);v[:,3:]=normals
        output.append(((v,indices),color,.01,.72))
    return output

def geometry(spec,color,base_parts=None):
    k=spec.key
    if k not in COLORS:return base_parts
    a,fertile,stem=map(B.C,B.DATA[k][3:6]);b=B._Builder(color)
    if k in MACROS:macro_leaf(b,k,a,fertile,stem)
    else:
        B._fern(b,k,a,fertile,stem)
        if k=='osmundastrum_cinnamomeum':
            # Dense central cinnamon fertile crown gains volume around its stem.
            B.fertile_panicle(b,(1,-18,5),(5,32,5),fertile,19,4.8)
        elif k=='matteuccia_struthiopteris':
            for angle in (-.55,.75):
                q=B._Builder(color);B.fern(q,(0,-23,0),(0,24,0),10,8,a,stem,1.6)
                b.parts+=_copy_pose(q.finish(),(.10,angle,.1 if angle<0 else -.1))
        elif k=='woodwardia_radicans':
            for x,z in ((23,-2),(27,1),(29,3)):b.tube([(26,-9,1),(x,-14,z),(x-2,-24,z+1)],.30,stem)
        elif k=='cibotium_barometz':
            B.crozier(b,(5,13,6),9,fertile,stem)
    angles,curvature=VIEWS[k]
    result=organic_depth(b.finish(),curvature)
    return _copy_pose(result,angles)
