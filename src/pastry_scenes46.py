"""납작한 과자를 단면·깨진 가장자리·성형 결·실제 속재료로 다시 조형합니다."""
import math
import numpy as np
from types import MappingProxyType
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
from paleo_visual46 import rgb

PALETTES={
 'cannoli':('BB682D','79973F'),'churro':('DC9533','60332D'),
 'hotteok':('B35B27','DABA68'),'financier':('D69C3A','617F40'),
 'bungeoppang':('E9A044','AE354C'),'palmiers':('C97336','E9C28A'),
 'kouign_amann':('BE5428','E3B13D'),'stroopwafel':('B97634','D9B47A'),
 'biscotti':('D6BC82','6C9856'),'madeleine':('E8B840','DFBBDD'),
 'tuille':('E4C58B','503139'),'ladyfinger':('E6C274','9C5940'),
 'polvoron':('D3E0A0','A44C69'),'shortbread':('E4BC40','4D7F89'),
 'galette_bretonne':('BA7B24','E8CB77'),'cigarette_cookie':('E2B56F','5C3234'),
 'waffle':('CE8B35','5D648C'),'cupcake':('5279AE','C487CD'),
 'cream_puff':('C58A48','F2D796'),'eclair':('66372B','D35972'),
 'baklava':('D8B44A','719344'),'sfogliatella':('D99037','EED4AB'),
 'canele':('853B2B','D2A35B'),'pastel_de_nata':('D79B37','F2D071'),
 'linzer_cookie':('DCA66B','B92C62'),'florentine':('A65E39','E3A048'),
 'macaron':('D44186','83BC9D'),'amaretti':('AF773E','EEE0B7'),
 'meringue':('F2EADB','D55E94'),'fortune_cookie':('DCAD61','F1E0B2')}
COLORS=MappingProxyType({k:'#'+v[0] for k,v in PALETTES.items()})

def _disc(b,pos,r,h,c):
    b.ball(pos,(r,r,h),c)

def _crumbs(b,pos,extent,n,c):
    for j in range(n):
        t=j*2.39996323;r=math.sqrt((j+.5)/n)
        b.ball((pos[0]+extent[0]*r*math.cos(t),pos[1]+extent[1]*r*math.sin(t),pos[2]+j%3*.4),(.6+j%3*.25,.7,.6),c)

def _wafer(b,w,h,z,c,a):
    b.box((0,0,z),(w,h,2.8),c)
    for x in np.arange(-w/2+2,w/2,4):b.tube([(x,-h/2,z+1.6),(x,h/2,z+1.6)],.45,a)
    for y in np.arange(-h/2+2,h/2,4):b.tube([(-w/2,y,z+1.6),(w/2,y,z+1.6)],.45,a)

def geometry(spec,color,base_parts=None):
    k=spec.key;c,a=map(rgb,PALETTES[k]);cream=rgb('EFE1BA');dark=rgb('53312C');b=_Builder(c)
    if k=='waffle':
        _wafer(b,42,42,0,c,rgb('A8602E'))
        for j in range(8):
            x=-15+j%4*10;y=-15+j//4*10
            b.ball((x,y,3),(3,3,.8),rgb('CC9E3E'))
        # A lifted broken triangular corner shows airy batter and a berry glaze.
        b.wedge([(0,0),(19,0),(0,19)],5,c)
        for j in range(6):b.ball((10+j%3*3,17+j//3*3,5),(2,2,1),a)
        b.tube([(-17,12,3),(-5,17,4),(12,12,4),(19,2,4)],1.4,cream)
    elif k=='cupcake':
        # A deep pleated wrapper, visible domed cake and piped colored cream.
        b.profile([(0,-20),(12,-20),(18,6),(0,6)],color=c)
        for j in range(20):
            t=j*math.tau/20;b.tube([(12*math.cos(t),-20,12*math.sin(t)),(18*math.cos(t),6,18*math.sin(t))],.45,cream)
        b.ball((0,6,0),(17,6,17),rgb('C59658'))
        pts=[]
        for t in np.linspace(0,math.tau*3.5,130):
            r=15*(1-t/(math.tau*3.8));pts.append((r*math.cos(t),10+t*.85,r*math.sin(t)))
        b.tube(pts,3.1,a)
        for j in range(12):
            t=j*2.4;b.ball((10*math.cos(t),13+j%5*3,10*math.sin(t)),(.7,.9,.7),rgb('F0CE72'))
    elif k=='cream_puff':
        # Open lid and piped cream expose an irregular choux cavity.
        b.ball((0,0,0),(21,19,8),c);b.ball((0,0,6),(17,15,2),rgb('75512E'))
        for j in range(13):
            t=j*math.tau/13;b.ball((12*math.cos(t),11*math.sin(t),9),(5,5,4),cream)
        q=_Builder(c);q.ball((0,0,0),(21,19,7),c)
        for j in range(15):
            t=j*2.4;q.ball((15*math.cos(t),13*math.sin(t),4),(4,4,3),a)
        b.parts+=_copy_pose(q.finish(),(.7,.2,-.2),pos=(0,17,14))
    elif k=='eclair':
        b.ball((0,0,0),(10,32,6),rgb('CE9A57'))
        b.ball((0,0,5),(9,31,2),c)
        for j in range(9):b.ball((0,-24+j*6,7),(3,3,2),a)
        for x in (-8,8):b.tube([(x,-23,1),(x,23,1)],1.5,cream)
        b.ball((0,-28,0),(7,3,4),cream)
        b.ball((0,-30,0),(3,1,2),rgb('C68B39'))
    elif k=='baklava':
        triangle=[(-22,-17),(22,-17),(0,23)]
        for j in range(9):b.wedge(triangle,1.2,c if j%2 else cream,y=j*1.5)
        for j in range(38):
            y=j//7*5-14;x=(j%7-3)*(1-(y+14)/42)*5
            b.ball((x,14,y),(1.3,.8,1.7),a if j%3 else rgb('966734'))
        b.tube([(-19,13,-14),(0,13,19),(19,13,-14),(-19,13,-14)],.8,rgb('E3B24B'))
    elif k=='sfogliatella':
        # Many open thin, fan-shaped laminated shells around a cream opening.
        for j in range(22):
            r=5+j*.8;yy=-19+j*1.4
            pts=[(r*math.cos(t),yy,r*.62*math.sin(t)) for t in np.linspace(0,math.pi,45)]
            b.tube(pts,.6,c if j%3 else a)
        b.ball((0,10,1),(15,3,6),cream)
        for j in range(8):b.ball((-10+j*3,11,3),(.7,.7,.6),rgb('D59A42'))
    elif k=='canele':
        points=[];ix=[];n=48
        for y,r in ((-19,18),(14,14),(20,11)):
            for j in range(n):
                t=j*math.tau/n;rr=r*(1+.10*math.cos(12*t));points.append((rr*math.cos(t),y,rr*math.sin(t)))
        for q in range(2):
            for j in range(n):o=q*n+j;p=q*n+(j+1)%n;ix.extend((o,p,o+n,p,p+n,o+n))
        b.mesh(points,ix,c);b.ball((0,20,0),(11,1.5,11),a)
        b.ball((0,21,0),(5,.7,5),rgb('5E2F28'))
        # A cut wedge alongside exposes egg-yellow custard rather than another cylinder.
        b.wedge([(19,-7),(31,-12),(35,10),(22,8)],18,a,y=-10)
        _crumbs(b,(26,0,0),(4,8),10,cream)
    elif k=='pastel_de_nata':
        b.profile([(0,-8),(15,-8),(23,0),(25,8),(21,8),(17,-3),(0,-3)],color=c)
        b.ball((0,5,0),(21,2.5,21),a)
        for j in range(19):
            t=j*2.4;r=3+j%5*3.3;b.ball((r*math.cos(t),7,r*math.sin(t)),(1+j%3,.5,1.5+j%2),rgb('83442B'))
        for j in range(9):b.ring((0,-5+j*1.4,0),17+j*.75,.4,cream)
    elif k=='linzer_cookie':
        _disc(b,(0,0,-3),22,3,c);_disc(b,(0,0,0),21,1,a)
        # A scalloped ring built around a true star-shaped open jam window.
        for j in range(24):
            t=j*math.tau/24;b.ball((17*math.cos(t),17*math.sin(t),3),(6,6,2.5),cream)
        for j in range(5):
            t=j*math.tau/5;b.box((6*math.cos(t),6*math.sin(t),3),(10,5,2),c,angle=t)
        _crumbs(b,(0,0,6),(20,20),50,cream)
    elif k=='florentine':
        # Thin irregular nut lace with a visibly lifted chocolate-coated back.
        _disc(b,(0,0,0),24,.9,c)
        for j in range(65):
            t=j*2.4;r=22*math.sqrt((j+.5)/65)
            b.ball((r*math.cos(t),r*math.sin(t),1),(1.5,3,.6),a if j%4 else cream)
        q=_Builder(dark);q.ball((0,0,0),(20,22,.8),dark)
        for j in range(8):q.tube([(-16+j*4,-15,1),(-16+j*4,15,1)],.4,c)
        b.parts+=_copy_pose(q.finish(),(.9,0,.45),pos=(17,16,9))
    elif k=='macaron':
        # Three disassembled layers reveal frilly feet and a thick green filling.
        for z,cc in ((-9,c),(0,a),(12,c)):
            b.ball((0,0,z),(21,21,4 if z else 2),cc)
            if z:
                for j in range(32):
                    t=j*math.tau/32;b.ball((20*math.cos(t),20*math.sin(t),z-2),(1.6,1.6,1),rgb('ED83B1'))
        b.tube([(-18,0,0),(-11,-12,0),(0,-17,0),(14,-8,0),(17,6,0)],1.7,cream)
    elif k=='amaretti':
        b.ball((0,0,0),(22,21,10),c)
        # Deep branching fissures show a coarse, pale almond interior.
        for j in range(7):
            t=j*math.tau/7
            pts=[(math.cos(t+math.sin(u*7)*.12)*u,math.sin(t+math.sin(u*7)*.12)*u,10*math.sqrt(max(0,1-(u/23)**2))+.3) for u in np.linspace(1,21,22)]
            b.tube(pts,.9,a)
        _crumbs(b,(0,0,10),(13,12),31,cream)
    elif k=='meringue':
        # A low eight-lobed piped nest distinguishes it from cupcake frosting.
        for rad,y in ((20,-3),(14,0),(8,3)):
            pts=[]
            for t in np.linspace(0,math.tau,100):
                r=rad+2*math.cos(t*8);pts.append((r*math.cos(t),y,r*math.sin(t)))
            b.tube(pts,3,c)
            b.tube([(x,y+2,z) for x,y,z in pts],.55,a)
        b.ball((0,2,0),(5,1.3,5),a)
    elif k=='fortune_cookie':
        # A curved hollow folded disk, pinched centrally with a visible paper fortune.
        pts=[];ix=[]
        for j in range(17):
            t=math.pi*j/16
            for q in range(13):
                u=-1+q/6;rr=23*math.sin(t)
                pts.append((rr*u,22*math.cos(t),8*(1-u*u)+12*abs(math.cos(t))-.8*rr))
        for j in range(16):
            for q in range(12):o=j*13+q;ix.extend((o,o+1,o+13,o+1,o+14,o+13))
        b.mesh(pts,ix,c)
        b.tube([(-22*math.sin(t),22*math.cos(t),12*abs(math.cos(t))-.8*23*math.sin(t)) for t in np.linspace(0,math.pi,45)],1,a)
        b.box((18,-3,-8),(26,7,.6),cream,angle=.25)
        for j in range(5):b.box((13+j*3,-3,-7.5),(1,3,.2),dark)
    elif k=='cannoli':
        # A hollow irregular fried shell along x, not a filled orange cylinder.
        points=[];ix=[];n=48
        for x,r in ((-27,8),(-24,7.5),(22,7.5),(27,9)):
            for j in range(n):
                t=math.tau*j/n;points.append((x,r*math.cos(t),r*math.sin(t)))
        for q in range(3):
            for j in range(n):o=q*n+j;p=q*n+(j+1)%n;ix.extend((o,p,o+n,p,p+n,o+n))
        b.mesh(points,ix,c)
        for x in (-26,26):
            b.ball((x,0,0),(5,7.2,7.2),cream)
            for j in range(11):
                t=j*2.4;b.ball((x+(-1 if x<0 else 1)*4,5*math.cos(t),5*math.sin(t)),(1.2,1.3,1.2),a if j%3 else dark)
        for j in range(10):b.ball((-19+j*4,1,7.7),(.6,1,.3),cream)
    elif k=='churro':
        for q in range(3):
            x=(q-1)*10;yy=(q%2)*10
            for j in range(9):
                t=j*math.tau/9;b.tube([(x+2.2*math.cos(t),-24+yy,2.2*math.sin(t)),(x+2.2*math.cos(t),27+yy,2.2*math.sin(t))],1.05,c)
            _crumbs(b,(x,yy,3),(2,23),28,cream)
        b.profile([(0,-4),(6,-4),(8,3),(7,4),(6,0),(0,0)],(24,-16,0),a)
        b.ball((24,0,-16),(6,.7,6),dark)
    elif k=='hotteok':
        # One folded-open bread reveals a dark syrup pool and walnut pieces.
        _disc(b,(-12,0,0),20,4,c)
        b.ball((-12,0,4),(16,16,.7),a)
        for j in range(14):
            t=j*2.4;b.ball((-12+11*math.cos(t),11*math.sin(t),5),(1.7,2.1,.6),dark)
        q=_Builder(c);_disc(q,(0,0,0),20,3,c);b.parts+=_copy_pose(q.finish(),(.75,.2,-.2),pos=(10,10,9))
        b.tube([(13,-3,4),(22,-13,1),(26,-17,0)],1.1,a)
    elif k=='financier':
        for z,c0 in ((0,c),(3,cream)):
            b.box((0,0,z),(24,44,5 if z==0 else .6),c0)
        b.box((-10,0,3),(3,44,2),c);b.box((10,0,3),(3,44,2),c)
        for y in (-12,0,12):b.ball((0,y,4),(4,6,.8),a)
        # A cut, raised end exposes a porous cross section.
        b.box((18,-22,8),(23,12,9),c,angle=.4)
        b.box((18,-27,9),(20,.7,7),cream,angle=.4)
        for j in range(10):b.ball((11+j%5*3,-27,7+j//5*3),(.5,.3,.7),dark)
    elif k=='bungeoppang':
        b.ball((0,0,0),(13,25,5),c)
        b.wedge([(-3,-23),(-14,-37),(0,-32),(14,-37),(3,-23)],4,c)
        b.ball((0,20,4),(6,8,2),c);b.ball((-6,18,5),(1,1,1),dark)
        for y in range(-15,15,5):
            for x in (-7,0,7):b.tube([(x-3,y,5),(x,y+2,6),(x+3,y,5)],.35,a)
        b.tube([(-12,-5,0),(-21,-2,0),(-10,7,0)],1.2,c)
        b.ball((11,-13,5),(7,9,3),cream);b.ball((13,-14,8),(5,6,1),a)
    elif k=='palmiers':
        for ss in (-1,1):
            for z in (-2,0,2):
                pts=[]
                for t in np.linspace(0,math.tau*2.4,110):
                    r=1+t*.9;pts.append((ss*(r*math.cos(t)+11),r*math.sin(t),z))
                b.tube(pts,1.3,c if z else a)
        _crumbs(b,(0,0,4),(23,12),42,cream)
    elif k=='kouign_amann':
        b.box((0,0,0),(34,34,9),c,angle=.15)
        for j in range(4):
            t=j*math.pi/2;pts=[(0,0,14),(21*math.cos(t-.6),21*math.sin(t-.6),2),(21*math.cos(t+.6),21*math.sin(t+.6),2)]
            b.mesh(pts,(0,1,2),a)
            for s in (0,.7,1.4):b.tube([(x,y,z+s) for x,y,z in pts]+[(0,0,14+s)],.5,c)
        b.ball((0,0,15),(4,4,1),rgb('82402A'))
    elif k=='stroopwafel':
        for z,cc in ((-2,c),(0,dark),(2,a)):_disc(b,(0,0,z),23,1.5,cc)
        for d in range(-18,19,5):
            h=math.sqrt(23**2-d*d);b.tube([(d,-h,3),(d,h,3)],.5,c);b.tube([(-h,d,3),(h,d,3)],.5,c)
        # Caramel ribbon pulled from the broken side, no second plain disk.
        b.tube([(19,2,1),(28,4,4),(33,12,10)],1.4,rgb('A55C2C'))
        b.box((29,17,11),(10,13,3),a,angle=.45)
    elif k=='biscotti':
        for n in range(3):
            q=_Builder(c);q.ball((0,0,0),(8,28,5),c);q.box((0,0,4),(12,48,1.8),cream)
            for j in range(17):
                x=(j%3-1)*3;y=-21+j//3*8;q.ball((x,y,5.2),(1.4,2,.8),a if j%3 else dark)
            b.parts+=_copy_pose(q.finish(),(.2*n,.25*n,-.6+n*.6),pos=(-14+n*15,n*3,n*6))
    elif k=='madeleine':
        b.ball((0,0,0),(15,25,5),c)
        for j in range(9):
            t=-1.3+j*.325
            # The shell grooves terminate on the cake rim, not beyond it.
            pts=[]
            for u in np.linspace(.02,.98,40):
                y=-24+48*u;x=math.sin(t)*15*math.sin(math.pi*u)**.55
                z=5*math.sqrt(max(0,1-(y/25)**2-(x/15)**2))+.35
                pts.append((x,y,z))
            b.tube(pts,.4,a)
        # Distinct dipped scallop tip, actual coating follows the shell outline.
        b.ball((0,-17,2),(11,9,4),a);_crumbs(b,(0,-17,6),(9,6),17,cream)
    elif k=='tuille':
        pts=[];ix=[]
        for j in range(21):
            y=-24+j*2.4
            for q in range(17):
                t=-1.3+q*2.6/16;pts.append((16*math.sin(t),y,16*(1-math.cos(t))+2*math.sin(y*.07)))
        for j in range(20):
            for q in range(16):o=j*17+q;ix.extend((o,o+1,o+17,o+1,o+18,o+17))
        b.mesh(pts,ix,c)
        for j in range(19):b.ball(((j%4-1.5)*6,-20+j//4*9,3),(2,3,.5),cream)
        b.tube([(-13,-23,9),(0,-25,0),(13,-23,9)],1.7,a)
    elif k=='ladyfinger':
        for n in range(3):
            q=_Builder(c);q.ball((0,0,0),(5,28,4),c);q.box((0,0,3),(7,43,1),cream)
            for j in range(28):q.ball(((j%3-1)*2,-23+j//3*5,4.1),(.3,.4,.3),cream)
            b.parts+=_copy_pose(q.finish(),(.15*n,0,-.5+n*.6),pos=(-12+n*12,n*5,n*3))
    elif k=='polvoron':
        # A compressed oval cake with a partially peeled bright paper wrapper.
        b.profile([(0,-5),(14,-5),(15,-3),(15,3),(13,5),(0,5)],color=c,scale=(1,1,.7))
        for ss in (-1,1):
            b.mesh([(ss*12,-6,-13),(ss*25,-4,-17),(ss*32,0,-9),(ss*20,3,6),(ss*11,2,8)],(0,1,2,0,2,3,0,3,4),a)
        _crumbs(b,(0,6,0),(12,8),32,cream)
    elif k=='shortbread':
        # A thick broken wedge with a scalloped rim and separate crumb edge.
        poly=[(0,0)]+[(26*math.cos(t),26*math.sin(t)) for t in np.linspace(-.8,.8,25)]
        b.wedge(poly,8,c)
        for j in range(11):
            t=-.8+j*.16;b.ball((26*math.cos(t),4,26*math.sin(t)),(1.3,.9,1.3),cream)
        for x,z in ((8,-2),(15,-7),(16,0),(15,7)):b.ball((x,4.5,z),(.6,.4,.6),dark)
        b.box((-9,-2,11),(13,8,15),c,angle=.5);_crumbs(b,(-3,4,0),(6,10),14,cream)
    elif k=='galette_bretonne':
        b.profile([(0,-5),(21,-5),(23,-3),(23,3),(21,5),(0,5)],color=c)
        for d in range(-17,18,6):
            h=math.sqrt(21**2-d*d);b.tube([(d,5,-h),(d,5,h)],.6,a);b.tube([(-h,5,d),(h,5,d)],.6,a)
        for j in range(26):
            t=j*math.tau/26;b.ball((22*math.cos(t),0,22*math.sin(t)),(1.2,4,1.2),a)
    elif k=='cigarette_cookie':
        for q in range(3):
            p=_Builder(c);p.profile([(4,-25),(5,-25),(5,25),(4,25),(4,-25)],color=c)
            for j in range(2):
                p.tube([(5.15*math.cos(t),t*5-20,5.15*math.sin(t)) for t in np.linspace(j*math.pi,j*math.pi+7,60)],.5,a)
            p.profile([(4,-25),(5.4,-25),(5.4,-13),(4,-13)],color=a)
            b.parts+=_copy_pose(p.finish(),(.35*q,0,-.3+q*.3),pos=(-12+q*12,0,q*4))
    poses={k:(.3,-.2,-.2) for k in PALETTES}
    poses.update(cannoli=(.2,.4,-.3),polvoron=(.4,.15,.15),shortbread=(.5,.1,-.6),galette_bretonne=(.6,.2,.3),bungeoppang=(.3,-.3,.3))
    parts=_copy_pose(b.finish(),poses[k]);xyz=np.concatenate([v[:,:3] for (v,i),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);mid=(lo+hi)/2;s=66/max(hi-lo)
    out=[]
    for (v,i),cc,m,r in parts:
        v=v.copy();v[:,:3]=(v[:,:3]-mid)*s;out.append(((v,i),cc,m,.8))
    return out
