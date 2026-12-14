"""Individual climbing mechanisms in spatially curved plants. Existing 31 taxa only."""
import math
import numpy as np
import decade_botanical_b08_46 as B
from botanical_visual46 import _copy_pose
from fern_reproductive_scene46 import organic_depth

KEYS=tuple(B.GROUPS['botanical_b08_climbers'])
COLORS={k:B.COLORS[k] for k in KEYS}
FEATURES={k:B.FEATURES[k]+' · 감김·갈고리·부착 기관 중심 입체 구성' for k in KEYS}
SOURCE_INFO={k:dict(B.SOURCE_INFO[k],display_scope='Authored pixel interpretation of attached climbing structures; not an engineering or botanical measurement') for k in KEYS}
VIEWS={
 'ancistrocladus_heyneanus':((.28,.36,-.62),(.6,-.2,.35)),
 'artabotrys_hexapetalus':((.24,-.3,.60),(-.4,.25,.4)),
 'uncaria_guianensis':((.35,.3,-.14),(.55,.2,-.4)),
 'hugonia_mystax':((.30,-.35,.26),(-.6,.3,.35)),
 'gnetum_ula':((.35,.32,-.55),(.5,-.15,.4)),
 'entada_rheedii':((.28,-.35,.36),(-.45,.3,-.3)),
 'schnella_guianensis':((.42,.35,-.3),(.65,.15,.3)),
 'desmoncus_polyacanthos':((.35,-.3,.66),(-.5,.3,.35)),
 'calamus_rotang':((.25,.42,-.58),(.6,-.2,-.35)),
 'lygodium_japonicum':((.38,-.35,.21),(-.55,.3,.4)),
 'gloriosa_superba':((.30,.28,-.4),(.4,.2,-.35)),
 'cobaea_scandens':((.32,-.34,.56),(-.5,.2,.4)),
 'bignonia_capreolata':((.35,.3,-.6),(.6,-.15,.4)),
 'amphilophium_crucigerum':((.30,-.38,.47),(-.45,.2,-.3)),
 'dolichandra_unguis_cati':((.35,.32,-.45),(.5,.2,.45)),
 'mutisia_spinosa':((.30,-.3,.35),(-.5,.2,.4)),
 'smilax_aspera':((.40,.28,-.58),(.6,-.25,.35)),
 'cissus_sulcicaulis':((.32,-.4,.62),(-.6,.25,.4)),
 'serjania_caracasana':((.36,.35,-.48),(.5,.2,-.4)),
 'thinouia_scandens':((.28,-.32,.56),(-.45,.2,.35)),
 'hippocratea_volubilis':((.32,.40,-.35),(.6,-.2,.4)),
 'perianthomega_vellozoi':((.40,-.3,.44),(-.5,.2,-.4)),
 'omphalea_diandra':((.28,.35,-.6),(.6,.15,.4)),
 'mendoncia_coccinea':((.36,-.32,.55),(-.4,.2,.35)),
 'congea_tomentosa':((.32,.35,-.26),(.55,-.2,-.35)),
 'petrea_volubilis':((.38,-.4,.28),(-.55,.15,.4)),
 'bomarea_edulis':((.32,.38,-.54),(.5,.2,-.4)),
 'anredera_cordifolia':((.38,-.3,.57),(-.45,.3,.35)),
 'pereskia_aculeata':((.26,.40,-.48),(.6,-.15,.4)),
 'celastrus_scandens':((.32,-.35,.38),(-.5,.2,-.4)),
 'manettia_cordifolia':((.40,.35,-.57),(.55,.15,.4)),
}

def hook(b,points,color,radius=1):
    p=np.asarray(points,dtype=float);smooth=[]
    for j in range(len(p)-1):
        p0,p1,p2,p3=p[max(0,j-1)],p[j],p[j+1],p[min(len(p)-1,j+2)]
        for t in np.linspace(0,1,9,endpoint=False):
            smooth.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t*t*t))
    smooth.append(p[-1]);b.tube(smooth,radius,color)

def tendril(b,anchor,radius,color,turns=1.3,hand=1,thickness=.7):
    x,y,z=anchor;points=[]
    for u in np.linspace(0,1,90):
        r=radius*(1-.76*u);angle=math.pi+hand*math.tau*turns*u
        points.append((x+hand*radius+hand*r*math.cos(angle),y+r*math.sin(angle),z+3*u))
    b.tube(points,thickness,color)

def pads(b,origin,stem,disc,spread=15):
    x,y,z=origin;joint=(x+8,y+4,z+2)
    b.tube([origin,joint],.8,stem)
    for offset in (-1,0,1):
        tip=(x+spread,y+12+offset*7,z+4+abs(offset)*2)
        b.tube([joint,((joint[0]+tip[0])*.5,tip[1]-5,tip[2]),tip],.50,stem)
        b.ball(tip,(2.1,2.4,.7),disc)

def details(b,k,a,organ,stem):
    if k=='ancistrocladus_heyneanus':
        hook(b,[(5,5,0),(15,10,2),(23,18,5),(22,28,6),(14,31,6),(9,26,6),(13,22,6)],organ,1.45)
    elif k=='artabotrys_hexapetalus':
        hook(b,[(2,2,0),(-3,10,1),(-12,14,3),(-22,12,4),(-23,4,5),(-18,0,5)],stem,1.7)
    elif k=='uncaria_guianensis':
        for side in (-1,1):hook(b,[(0,-10,0),(side*10,-15,3),(side*17,-12,5),(side*17,-4,6),(side*11,0,6),(side*8,-3,6)],stem,1.2)
    elif k=='hugonia_mystax':
        for side in (-1,1):
            b.tube([(0,-4,0),(side*9,0,2),(side*12,3,4)],1.3,stem)
            tendril(b,(side*12,3,4),6.2,organ,1.35,side,.95)
    elif k=='desmoncus_polyacanthos':
        hook(b,[(9,8,0),(20,15,3),(30,22,6),(34,30,8)],stem,.8)
        for x,y,z in [(18,14,3),(24,19,5),(29,24,7)]:
            for side in (-1,1):hook(b,[(x,y,z),(x+side*7,y-1,z+1),(x+side*8,y-6,z+2),(x+side*4,y-8,z+2)],organ,.75)
    elif k=='calamus_rotang':
        for y in (-20,-7,6,19):
            x=-10 if y<0 else -8
            for t in np.linspace(0,math.tau,7,endpoint=False):
                p=(x+2*math.cos(t),y,2*math.sin(t))
                hook(b,[p,(p[0]+5*math.cos(t),y-6,p[2]+5*math.sin(t))],organ,.45)
    elif k=='lygodium_japonicum':
        # A rachis, rather than an independent ornament, continues into the curl.
        hook(b,[(0,20,0),(6,25,1),(11,28,4)],stem,.8)
        tendril(b,(11,28,4),6,stem,1.1,1,.85)
    elif k=='gloriosa_superba':
        hook(b,[(19,-8,0),(23,-3,2),(24,5,4),(19,9,5),(15,6,5)],a,.8)
    elif k=='cobaea_scandens':
        for side in (-1,1):
            hook(b,[(-5,18,0),(side*8,24,2),(side*14,27,4)],stem,.65)
            tendril(b,(side*14,27,4),4,stem,1.2,side,.55)
    elif k=='bignonia_capreolata':pads(b,(-8,-4,1),stem,a,19)
    elif k=='amphilophium_crucigerum':pads(b,(2,22,0),stem,organ,14)
    elif k=='dolichandra_unguis_cati':
        joint=(2,0,4);b.tube([(-8,-3,1),joint],.85,stem)
        for j in range(3):
            x=8+j*6;y=7+j*3
            hook(b,[joint,(x,y,5),(x+3,y+5,6),(x+7,y+3,7),(x+6,y-3,7)],stem,.9)
    elif k=='mutisia_spinosa':
        hook(b,[(-5,3,0),(-18,12,2),(-25,18,4),(-25,25,6),(-20,28,6)],stem,.8)
    elif k=='smilax_aspera':
        for side in (-1,1):
            hook(b,[(3,7,0),(3+side*8,9,3)],stem,.55)
            tendril(b,(3+side*8,9,3),4,stem,1.35,side,.65)
    elif k=='cissus_sulcicaulis':
        # Longitudinal ridges and divided adhesive tendril are spatially separated.
        for offset in (-1.5,1.5):hook(b,[(-17+offset,-20,2.5),(-9+offset,0,2.5),(8+offset,23,2.5)],organ,.5)
        pads(b,(-8,-4,0),organ,a,20)
    elif k=='serjania_caracasana':
        b.tube([(-8,-11,0),(-13,-7,3)],.65,stem)
        tendril(b,(-13,-7,3),5,organ,1.6,-1,.6)
    elif k=='thinouia_scandens':
        for side in (-1,1):
            b.tube([(0,6,0),(side*8,9,2)],.6,stem)
            tendril(b,(side*8,9,2),4.8,organ,1.1,side,.65)
    elif k=='hippocratea_volubilis':
        hook(b,[(11,4,2),(22,8,3),(28,18,5),(24,28,8),(14,31,9),(8,25,9)],stem,1.8)
    elif k=='perianthomega_vellozoi':
        for side in (-1,1):
            b.tube([(-3,-7,0),(side*8,-2,3)],1,stem)
            tendril(b,(side*8,-2,3),5.3,stem,1.2,side,.9)
    elif k=='pereskia_aculeata':
        for x,y in [(-9,-4),(1,8),(10,16)]:
            for side in (-1,1):hook(b,[(x,y,0),(x+side*5,y-2,3),(x+side*6,y-7,4),(x+side*3,y-9,4)],stem,.8)

def geometry(spec,color,base_parts=None):
    k=spec.key
    if k not in COLORS:return base_parts
    a,organ,stem=map(B.C,B.DATA[k][3:6]);b=B._Builder(color)
    B._climber(b,k,a,organ,stem)
    details(b,k,a,organ,stem)
    angles,curvature=VIEWS[k]
    return _copy_pose(organic_depth(b.finish(),curvature),angles)
