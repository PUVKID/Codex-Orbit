"""Furniture-only functional redesign; consumes the frozen accumulated base.
All original subject IDs/names are preserved. Other objects are not registered here.
"""
import math
import numpy as np
from dataclasses import replace
from types import MappingProxyType
import objects_visual46 as base
from decade_objects_b02_46 import _Builder
import decade_objects46,decade_objects_b02_46,decade_objects_b03_46
VERSION='46.visual.2'
ROWS=r"""
park_bench|B9743E|E4C18A|8C542F|26352F|.05,.32,.16|BENCHSLATS;BENCHENDS
rocking_chair|B84836|E5CC93|9C653A|2A302B|-.04,.28,.25|ROCKERS;R -14 -1 -12 -13 32 -17 2 a;R 14 -1 -12 13 32 -17 2 a;T -13,32,-17/0,38,-18/13,32,-17 2.5 a;SPINDLES;CANESEAT;B -17 12 0 4 4 29 a;B 17 12 0 4 4 29 a;R -15 12 9 -12 -21 12 2 t;R 15 12 9 12 -21 12 2 t
 office_chair|D44937|333C42|A48252|22282D|.03,.28,.36|CUSH 0 -3 0 36 9 31 a;MESHBACK;R 0 -9 0 0 -25 0 3 m;CASTERSTAR;R -17 -6 4 -21 7 2 2 m;R 17 -6 4 21 7 2 2 m;B -21 9 0 6 4 24 d;B 21 9 0 6 4 24 d;T 0,-7,-10/0,9,-18/0,28,-17 2.5 m;R 5 -8 7 21 -9 10 1.3 m;E 22 -9 10 3 2 3 d
stool|F0E2C6|375D9F|AA7647|33383D|.10,.60,.17|SADDLESEAT;R -11 0 -8 -18 -30 -13 3 t;R 11 0 -8 18 -30 -13 3 t;R 0 0 11 0 -30 20 3 t;R -15 -16 -11 15 -16 -11 1.5 w;R -15 -16 -11 0 -16 15 1.5 w;R 15 -16 -11 0 -16 15 1.5 w;E -11 4 -8 2 1 2 d;E 11 4 -8 2 1 2 d;E 0 4 11 2 1 2 d
coat_stand|302E36|DA9A46|9F6C3D|25272C|-.06,.30,.17|L 0 0 0 0,-34/6,-34/3,-23/3,27/0,30 t;COATHOOKS;T -21,-36,0/-12,-32,0/0,-25,0/12,-32,0/21,-36,0 2.8 a;R 0 -27 0 0 -36 -18 2.8 a;O 0 14 0 10 1 a xz
coat_hanger|DDA86A|E7D1A7|A96C38|33373B|-.13,.34,.17|HANGERSHOULDERS;R -26 -10 0 26 -10 0 2.5 t;T 0,7,0/0,18,0/4,27,0/10,28,0/15,23,0/15,18,0 1.7 m;R 0 4 0 0 11 0 2 m;E -25 -9 0 3 2 2 a;E 25 -9 0 3 2 2 a
crib|EDE4CD|D99485|B88A56|343D42|.03,.51,.17|B 0 -11 0 57 7 34 t;CUSH 0 -5 0 52 8 29 w;CRIBENDS;R -28 -27 -16 -28 28 -16 2.2 a;R 28 -27 -16 28 28 -16 2.2 a;R -28 -27 16 -28 28 16 2.2 a;R 28 -27 16 28 28 16 2.2 a;CRIBRAIL;CUSH -16 1 0 13 3 23 w;T -22,7,17/0,6,17/22,7,17 .7 t
bunk_bed|33529B|E6D4AF|A57345|2B353F|-.04,.43,.15|BUNKFRAME;B 0 -18 0 63 5 34 t;B 0 19 0 63 5 34 t;CUSH 0 -13 0 58 7 31 w;CUSH 0 24 0 58 7 31 w;CUSH -20 -8 0 14 3 27 a;CUSH -20 29 0 14 3 27 a;BUNKGUARD;LADDER 20 -30 21 58 7
hammock|DA7337|F2DDB0|9D643B|343A35|.04,.68,.23|HAMMOCKFABRIC;HAMMOCKSTAND;T -40,19,-7/-34,7,-11/0,-13,-14/34,7,-11/40,19,-7 1 w;T -40,19,7/-34,7,11/0,-13,14/34,7,11/40,19,7 1 w
bed|365E85|D7916D|A16F43|2A3540|.03,.61,.18|B 0 -13 0 70 9 43 t;CUSH 0 -4 0 67 12 39 w;CUSH 12 4 0 39 7 39 a;CUSH -24 6 0 17 5 34 w;HEADBOARD;TURNEDFEET 29 -23 16 4 t;BEDSEAMS
sofa|D1A135|395F71|99683C|343B37|-.02,.33,.21|CUSH 0 -11 0 75 13 38 a;CUSH -18 -1 2 31 10 32 a;CUSH 18 -1 2 31 10 32 a;CUSH 0 18 -14 68 30 12 a;SOFAARMS;CUSH -23 15 -3 15 15 6 w;CUSH 22 14 -4 17 16 6 w;SOFATUFTS;TURNEDFEET 28 -25 13 4 t
 table|AB603B|E4C595|80502E|303938|.04,.76,.17|OVALTOP;TRESTLES;TABLEJOINERY
 desk|E4DDD0|C76F4C|A4774B|333B3F|-.04,.66,-.15|B 0 8 0 77 5 41 a;B 24 -3 -1 21 18 33 t;DRAWER 24 -3 20 18 12 26 w;SLEDLEG -29;B 0 2 -14 47 3 3 m;B 0 12 -18 68 4 3 t;T -32,13,16/-9,13,17/12,13,16 .6 t;DESKGRAIN
wardrobe|9B3E46|DCC9A4|A77648|313A3B|.03,.35,.20|CABINET 0 0 0 49 69 31 a;ARCHCROWN;HINGEDDOOR -23 0 17 23 61 -1.0 a;B 13 -14 14 19 33 3 a;R -19 18 -4 19 18 -4 1.5 m;B 0 -17 -1 44 3 27 w;E 7 -10 17 2 2 2 g;TURNEDFEET 18 -40 10 4 t
bookshelf|573647|DCC49D|A8784B|2D3542|-.02,.36,.16|B -30 -2 0 5 73 23 a;B 30 -2 0 5 73 23 a;B 0 -38 0 66 5 27 a;B 0 35 0 66 5 27 a;B 0 -15 0 60 4 23 t;B -14 9 0 32 4 23 t;B 17 20 0 25 4 23 t;B 3 10 0 4 45 23 a;BOOKROWS;B 0 0 -12 59 70 2 w
filing_cabinet|CE8F9C|343F49|A67B4C|30383E|.04,.43,.17|CABINET 0 -1 0 43 66 36 a;B 0 -24 20 37 15 3 a;B 0 -4 20 37 15 3 a;DRAWER 0 17 26 37 16 31 a;B 0 -23 23 16 2 3 m;B 0 -3 23 16 2 3 m;B 0 -29 0 39 5 32 d;DRAWERSLIDES 0 15 25 18
 dresser|AF7544|E8DDC5|7C4A2D|353B3B|-.03,.42,-.13|CABINET 0 -2 0 65 49 31 t;B 0 25 0 71 6 35 w;B -17 13 18 28 13 3 a;DRAWER 17 13 24 28 13 27 w;B 0 -3 18 60 14 3 a;B 0 -20 18 60 14 3 a;DRESSERHANDLES;TURNEDFEET 25 -32 10 4 t;R -30 22 18 30 22 18 .6 t
 lectern|9EB8C0|B97A4A|A37043|3A4D59|.05,.34,.49|B 0 -35 0 45 5 33 w;LECTERNSHEET;READINGTOP;B 0 25 19 47 3 4 w;R 12 23 -5 12 41 -5 1.2 d;E 12 42 -5 2 2 2 d
 easel|A66C3B|EEE4C9|75482C|31403D|-.05,.28,.28|R -9 34 0 -28 -35 5 3 t;R 9 34 0 28 -35 5 3 t;R 0 31 -3 0 -35 -27 3 a;B 0 -10 4 53 5 11 a;B 0 9 5 43 38 3 w;B 0 34 4 15 5 8 a;O 0 36 8 3 1 m xy;CANVAS;R -24 -27 4 24 -27 4 1.6 t
 drafting_table|364B67|D5B277|A27848|303A40|.04,.41,.30|B 0 -35 0 69 6 41 a;R -24 -32 0 -24 3 0 3 m;R 24 -32 0 24 3 0 3 m;R -24 3 0 24 3 0 3 m;TILTBOARD;O 27 4 0 12 1.7 w yz;GEARADJUST;R -24 -18 -13 -24 -18 13 2 a;R 24 -18 -13 24 -18 13 2 a
 mannequin|BD8857|E5C896|8F603B|333B3B|.08,.30,-.08|ARTICULATEDBODY
 dress_form|B84E69|E1CBA4|986D45|34414A|-.04,.34,.18|FORMTORSO;R 0 -15 0 0 -33 0 2 m;TRIPODBASE 0 -31 0 20 m;O 0 6 0 9 .6 w xz;FORMSEAMS;C 0 35 0 4 4 t
chaise_longue|3E7B75|D8B97B|956139|2F3C43|.05,.55,.15|CHAISESURFACE;T -34,-10,-14/-24,-26,-14/18,-26,-14/31,-9,-14 2.5 m;T -34,-10,14/-24,-26,14/18,-26,14/31,-9,14 2.5 m;CUSH -29 18 0 18 8 27 w;R -24 -25 -14 -24 -25 14 2 m;R 23 -22 -14 23 -22 14 2 m
ottoman|B25D3D|E7C58B|85552F|343936|.06,.66,.18|CUSH 0 -3 0 53 28 43 a;OTTOMANSEAMS;B 0 -19 0 46 4 36 t;TURNEDFEET 19 -25 14 3 t;TUFTBUTTONS
folding_screen|36568F|DFD5B5|936333|273845|-.02,.30,.17|SCREENPANELS
shoe_cabinet|E8E1CE|567A91|9C6D43|313C41|.03,.45,.18|CABINET 0 0 0 53 59 28 a;TILTSHOEDOOR -15 -.15;TILTSHOEDOOR 15 .55;B 0 -34 0 51 6 25 t;B 0 32 0 59 5 31 t
wine_rack|85553A|D4B27B|AA7947|303A3D|.04,.46,.15|WINERACK;B -32 0 0 5 55 28 t;B 32 0 0 5 55 28 t;B 0 -29 0 69 5 32 a;B 0 29 0 69 5 32 a;R -30 -26 -13 30 26 -13 1.5 m
 display_case|31434D|D3AD65|A77A4A|263A48|.03,.50,.15|VITRINE;B 0 -31 0 62 9 39 a;B 0 -35 0 55 4 33 w;B 0 26 -7 62 4 25 a;B 0 -12 0 55 1 34 v;B 0 7 0 55 1 34 v;R -28 -26 -16 -28 24 -16 1.4 m;R 28 -26 -16 28 24 -16 1.4 m;R -28 -26 16 -28 24 8 1.4 m;R 28 -26 16 28 24 8 1.4 m;E -14 -8 0 5 7 5 w;E 12 13 0 6 6 6 w
folding_cot|6D8144|D8B479|9A6C42|303D3E|-.03,.72,.22|COTFABRIC;COTSCISSORS;CUSH -22 7 0 17 6 27 w;T -30,3,-14/30,3,-14 2 m;T -30,3,14/30,3,14 2 m
vanity_table|D7A7A9|E5DAC2|AD8050|3E4249|.02,.48,.16|KIDNEYTOP;VANITYMIRRORS;B -19 -12 0 16 17 25 a;B 19 -12 0 16 17 25 a;B -19 -11 15 13 12 2 w;B 19 -11 15 13 12 2 w;E -19 -11 18 2 2 2 g;E 19 -11 18 2 2 2 g;CABRIOLE -25 -21 -10;CABRIOLE 25 -21 -10;CABRIOLE -25 -21 10;CABRIOLE 25 -21 10
baby_high_chair|DF8239|E8DFC7|B18250|333D3C|.04,.42,.17|HIGHCHAIRSIDES;CUSH 0 -2 0 31 6 27 w;CUSH 0 17 -10 29 28 7 a;TRAY;B 0 -18 11 29 4 13 t;B 0 -31 12 35 4 17 t;R -12 -5 7 -12 11 10 1.5 m;R 12 -5 7 12 11 10 1.5 m;B 0 5 10 4 15 4 d
 music_stand|D6C39A|3E5867|A37949|232B33|-.06,.35,.27|R 0 -35 0 0 5 0 2 m;TRIPODBASE 0 -31 0 23 m;FOLDINGBOOKREST;R 0 -6 0 9 -4 0 1.4 w;E 11 -4 0 2 2 2 d
step_stool|C64A36|E5C99A|AD7946|363C3A|.03,.68,.16|STEPFRAME;B 0 11 -7 41 4 22 w;B 0 -7 12 41 4 21 t;R -18 -27 -13 18 -27 -13 1.5 a;R -18 -27 19 18 -27 19 1.5 a
umbrella_stand|D6B5A6|C09355|A37649|2D3B42|.04,.58,.17|C 0 -30 0 20 5 a;O 0 28 0 18 1.6 m xz;UMBRELLABASKET;O 0 -24 0 18 1.5 m xz;B 0 -34 0 35 3 31 d
"""
DATA={}
for row in ROWS.strip().splitlines():
    key,a,w,t,d,pose,recipe=row.strip().split('|');DATA[key]=(a,w,t,d,tuple(map(float,pose.split(','))),recipe)
assert set(DATA)==set(base._GROUPS['furniture'])
all_specs={**decade_objects46.SUBJECTS,**decade_objects_b02_46.SUBJECTS,**decade_objects_b03_46.SUBJECTS}
COLORS=MappingProxyType({k:'#'+r[0] for k,r in DATA.items()})
SUBJECTS=MappingProxyType({k:replace(all_specs[k],color=COLORS[k]) for k in DATA})

def _pose(b,start,roll=0,pitch=0,yaw=0,p=(0,0,0)):
    cr,sr=math.cos(roll),math.sin(roll);cp,sp=math.cos(pitch),math.sin(pitch);cy,sy=math.cos(yaw),math.sin(yaw);m=np.array(((cy,0,sy),(0,1,0),(-sy,0,cy)))@np.array(((1,0,0),(0,cp,-sp),(0,sp,cp)))@np.array(((cr,-sr,0),(sr,cr,0),(0,0,1)))
    for part in b.parts[start:]:vv=part[0][0];vv[:,:3]=vv[:,:3]@m.T+p;vv[:,3:]=vv[:,3:]@m.T

def _face(b,pts,c):base._sport_face(b,pts,c)

def _cushion(b,p,w,h,d,c):
    vs=[];ix=[];n=32;q=16;axes=np.array((w,h,d))/2
    for j in range(q):
        for i in range(n):
            start=len(vs)
            for jj,ii in ((j,i),(j,i+1),(j+1,i+1),(j+1,i)):
                phi=np.clip(-math.pi/2+jj/q*math.pi,-math.pi/2+.0001,math.pi/2-.0001);th=ii/n*math.tau;u=np.array((math.cos(phi)*math.cos(th),math.sin(phi),math.cos(phi)*math.sin(th)));u/=np.sum(np.abs(u)**4)**.25;pos=u*axes;normal=np.sign(u)*np.abs(u)**3/axes;normal/=np.linalg.norm(normal);vs.append((* (pos+np.array(p)),*normal))
            ix.extend((start,start+1,start+2,start,start+2,start+3))
    b.add((np.array(vs,'f4'),np.array(ix,'u4')),c=c)

def _fabric(b,length,width,profile,c,lines=False):
    # ruled textile surface with a real longitudinal sag/bend profile
    xx=np.array([p[0] for p in profile]);yy=np.array([p[1] for p in profile]);pts=[]
    for i in range(32):
        x0=-length/2+i*length/32;x1=x0+length/32;y0=float(np.interp(x0,xx,yy));y1=float(np.interp(x1,xx,yy))
        for j in range(12):
            z0=-width/2+j*width/12;z1=z0+width/12;drop=lambda z:2*(1-(z/(width/2))**2)
            _face(b,[(x0,y0-drop(z0),z0),(x1,y1-drop(z0),z0),(x1,y1-drop(z1),z1),(x0,y0-drop(z1),z1)],c)
    if lines:
        for z in np.linspace(-width/2,width/2,11):b.add(b.tube([(x,float(np.interp(x,xx,yy))-2*(1-(z/(width/2))**2)+.25,z) for x in np.linspace(-length/2,length/2,40)],.35,False,8),c='w')

def _cabinet(b,p,w,h,d,c):
    x,y,z=p;b.B((x-w/2,y,z),(4,h,d),c);b.B((x+w/2,y,z),(4,h,d),c);b.B((x,y-h/2,z),(w+4,4,d+3),c);b.B((x,y+h/2,z),(w+4,4,d+3),c);b.B((x,y,z-d/2+1),(w,h,2),c)

def _drawer(b,x,y,z,w,h,d,c):
    b.B((x,y-h/2,z-d/2),(w,2,d),c);b.B((x-w/2,y,z-d/2),(2,h,d),c);b.B((x+w/2,y,z-d/2),(2,h,d),c);b.B((x,y,z-d),(w,h,2),c);b.B((x,y,z),(w+2,h+2,3),c);b.R((x-w*.23,y,z+3),(x+w*.23,y,z+3),1,'m')

def _command(b,command):
    a=command.split();op=a[0]
    if op=='CUSH':_cushion(b,tuple(map(float,a[1:4])),*map(float,a[4:7]),a[7])
    elif op=='CABINET':_cabinet(b,tuple(map(float,a[1:4])),*map(float,a[4:7]),a[7])
    elif op=='DRAWER':_drawer(b,*map(float,a[1:7]),a[7])
    elif op=='B':b.B(tuple(map(float,a[1:4])),tuple(map(float,a[4:7])),a[7])
    elif op=='E':b.E(tuple(map(float,a[1:4])),tuple(map(float,a[4:7])),a[7])
    elif op=='R':b.R(tuple(map(float,a[1:4])),tuple(map(float,a[4:7])),float(a[7]),a[8])
    elif op=='O':b.O(tuple(map(float,a[1:4])),float(a[4]),float(a[5]),a[6],a[7])
    elif op=='L':b.L(tuple(map(float,a[1:4])),[tuple(map(float,p.split(','))) for p in a[4].split('/')],a[5])
    elif op=='T':b.add(b.tube([tuple(map(float,p.split(','))) for p in a[1].split('/')],float(a[2]),False,12),c=a[3])
    elif op=='C':b.C(tuple(map(float,a[1:4])),float(a[4]),float(a[5]),a[6])
    elif op=='BENCHSLATS':
        for z in np.linspace(-13,13,6):b.B((0,0,z),(75,3,4),'t')
        for y in (10,17,24,31):b.B((0,y,-15-(y-10)*.12),(75,4,3),'t')
        for x in (-29,29):b.R((x,-3,-14),(x,32,-19),2,'d')
    elif op=='BENCHENDS':
        for x in (-32,32):
            b.add(b.tube([(x,-28,-14),(x,-17,-10),(x,-4,-12),(x,6,-8),(x,11,1),(x,10,14)],2.5,False,12),c='d');b.R((x,-28,17),(x,-3,12),2.5,'d');b.R((x,-2,-13),(x,-2,14),2.5,'d');b.O((x,-11,0),8,1.5,'d','yz')
    elif op=='ROCKERS':
        for x in (-15,15):
            pts=[(x,-29+12*(z/31)**2,z) for z in np.linspace(-31,31,40)];b.add(b.tube(pts,2.8,False,12),c='a');b.R((x,-24,-16),(x,-2,-12),2.2,'t')
    elif op=='SPINDLES':
        for x in np.linspace(-10,10,7):b.R((x,0,-12),(x,33,-17),1.1,'t')
    elif op=='CANESEAT':
        for x in np.linspace(-13,13,14):b.R((x,-1,-12),(x,-1,13),.7,'w')
        for z in np.linspace(-12,13,13):b.R((-13,0,z),(13,0,z),.7,'w')
        b.add(b.tube([(-14,-1,-13),(-14,-1,14),(14,-1,14),(14,-1,-13)],2,True,12),c='a')
    elif op=='MESHBACK':
        b.add(b.tube([(-17,1,-13),(-18,26,-17),(-11,37,-16),(11,37,-16),(18,26,-17),(17,1,-13)],2,False,12),c='d')
        for y in np.linspace(4,32,13):w=17-3*max(0,y-24)/10;b.R((-w,y,-14-y*.07),(w,y,-14-y*.07),.65,'w')
        for x in np.linspace(-14,14,11):b.R((x,3,-14),(x,33,-16),.6,'d')
        b.B((0,8,-12),(27,5,4),'d')
    elif op=='CASTERSTAR':
        for t in np.linspace(0,math.tau,5,endpoint=False):x,z=23*math.cos(t),23*math.sin(t);b.R((0,-25,0),(x,-30,z),2,'m');b.O((x,-33,z),3,1.3,'d','xy')
    elif op=='SADDLESEAT':
        for i in range(20):
            x=-20+i*2;xx=x+2;y=4+5*(x/20)**2;yy=4+5*(xx/20)**2;_face(b,[(x,y,-14),(xx,yy,-14),(xx,yy,14),(x,y,14)],'a')
        b.B((0,1,0),(34,5,25),'w')
    elif op=='COATHOOKS':
        for t in np.linspace(0,math.tau,6,endpoint=False):
            pts=[(r*math.cos(t),y,r*math.sin(t)) for r,y in ((2,14),(8,22),(15,31),(16,37),(13,41),(10,38))];b.add(b.tube(pts,1.8,False,12),c='a');b.E(pts[-1],(2.6,2.6,2.6),'w')
    elif op=='HANGERSHOULDERS':
        for sign in (-1,1):b.add(b.tube([(0,6,0),(sign*10,4,0),(sign*22,-3,0),(sign*29,-9,0)],4,False,16),c='t')
        b.R((-26,-10,0),(26,-10,0),1.8,'w')
    elif op=='CRIBENDS':
        for x in (-28,28):
            b.B((x,4,0),(4,42,32),'a');b.add(b.tube([(x,25,-16),(x,31,0),(x,25,16)],2,False,12),c='t')
    elif op=='CRIBRAIL':
        b.B((0,22,-16),(56,4,3),'a')
        for x in np.linspace(-24,24,13):b.R((x,-10,-16),(x,22,-16),1,'a')
        start=len(b.parts);b.B((0,15,17),(51,4,3),'a');b.B((0,-8,17),(51,3,3),'a')
        for x in np.linspace(-23,23,12):b.R((x,-8,17),(x,15,17),1,'a')
        for x in (-25,25):b.O((x,-8,17),2.5,.7,'m','xy')
    elif op=='BUNKFRAME':
        for x in (-32,32):
            for z in (-17,17):b.add(b.tube([(x,-32,z),(x,35,z),(x*.9,40,z)],2.2,False,12),c='a')
    elif op=='BUNKGUARD':
        for z in (-18,18):b.R((-29,36,z),(29,36,z),1.7,'a');b.R((-29,29,z),(29,29,z),1.3,'a')
    elif op=='LADDER':
        x,y,z,h,n=map(float,a[1:6]);b.R((x-6,y,z),(x-6,y+h,z),1.6,'a');b.R((x+6,y,z),(x+6,y+h,z),1.6,'a')
        for yy in np.linspace(y+4,y+h-4,int(n)):b.R((x-6,yy,z),(x+6,yy,z),1.3,'w')
    elif op=='HAMMOCKFABRIC':
        _fabric(b,70,27,[(-35,8),(-28,-3),(0,-15),(28,-3),(35,8)],'a',True)
        for x in (-35,35):
            b.R((x,8,-14),(x,8,14),1.5,'t')
            for z in np.linspace(-13,13,11):b.R((x,8,z),(x/35*42,21,0),.5,'w')
    elif op=='HAMMOCKSTAND':
        for z in (-7,7):b.add(b.tube([(-44,24,z),(-32,-16,z),(0,-31,z),(32,-16,z),(44,24,z)],3,False,16),c='t')
        b.R((-28,-25,-20),(-28,-25,20),3,'d');b.R((28,-25,-20),(28,-25,20),3,'d')
    elif op=='HEADBOARD':
        _cushion(b,(-35,12,0),8,45,45,'a')
        for z in (-13,0,13):b.E((-29,15,z),(1,1.3,1.3),'w')
        b.R((-34,-12,-20),(-34,34,-20),1,'t');b.R((-34,-12,20),(-34,34,20),1,'t')
    elif op=='TURNEDFEET':
        x,y,z,r=map(float,a[1:5]);c=a[5]
        for xx in (-x,x):
            for zz in (-z,z):b.L((xx,y,zz),[(0,-5),(r*.6,-5),(r,-2),(r*.7,2),(r,5),(0,5)],c)
    elif op=='BEDSEAMS':
        for z in (-18,18):b.R((-31,1,z),(31,1,z),.55,'t')
        for x in (0,8,16,24):b.R((x,8,-18),(x,8,18),.5,'w')
    elif op=='SOFAARMS':
        for x in (-37,37):
            _cushion(b,(x,0,0),13,24,40,'a');b.add(b.tube([(x,10,16),(x,15,11),(x,16,-8),(x,22,-15)],3,False,12),c='w')
    elif op=='SOFATUFTS':
        for x in (-24,-12,0,12,24):b.E((x,22,-6),(1.2,1.2,1),'w');b.add(b.tube([(x-5,28,-7),(x,22,-6),(x+5,28,-7)],.4,False,8),c='w')
    elif op=='OVALTOP':
        b.add(b.lathe([(0,-2),(1,-2),(1,2),(0,2)],64),(0,8,0),(43,1,25),'t')
        for z in np.linspace(-18,18,8):x=40*math.sqrt(1-(z/24)**2);b.R((-x,10.2,z),(x,10.2,z),.20,'s')
    elif op=='TRESTLES':
        for x in (-25,25):
            b.R((x,5,-15),(x,-29,-23),3.2,'a');b.R((x,5,15),(x,-29,23),3.2,'a');b.R((x,-15,-19),(x,-15,19),2.5,'t');b.R((x,4,-17),(x,4,17),3,'t')
        b.R((-27,-15,0),(27,-15,0),3,'a')
    elif op=='TABLEJOINERY':
        for x in (-28,28):b.B((x,-14,0),(2,9,11),'w');b.R((x,5,-12),(x,5,12),.6,'d')
    elif op=='SLEDLEG':
        x=float(a[1]);b.add(b.tube([(x,5,-16),(x,-29,-17),(x,-29,17),(x,5,16)],2.4,False,12),c='d')
    elif op=='DESKGRAIN':
        for z in (-10,-4,3,9):b.R((-34,10.8,z),(34,10.8,z),.2,'t')
    elif op=='ARCHCROWN':
        b.add(b.tube([(-26,35,0),(-15,40,0),(0,42,0),(15,40,0),(26,35,0)],2.5,False,16),c='a')
    elif op=='HINGEDDOOR':
        x,y,z,w,h,angle=map(float,a[1:7]);c=a[7];start=len(b.parts);b.B((w/2,0,0),(w,h,3),c);b.B((w/2,0,2),(w-5,h-8,1),'w');b.E((w-4,0,4),(1.5,1.5,1.5),'g');_pose(b,start,0,0,angle,p=(x,y,z))
        for yy in (-h*.32,h*.32):b.C((x,yy,z),1.3,5,'m')
    elif op=='BOOKROWS':
        for i,x in enumerate(np.linspace(-24,-4,5)):b.B((x,-27,3),(3,19+(i%2)*4,16),'w' if i%2 else 't')
        for i,x in enumerate(np.linspace(-24,-4,6)):b.B((x,-1,3),(2.7,16,15),'a' if i%2 else 'w')
        for i,x in enumerate((10,15,20,25)):b.B((x,27,3),(3,10,16),'t' if i%2 else 'w')
        b.B((17,-32,3),(23,6,17),'w')
    elif op=='DRAWERSLIDES':
        x,y,z,w=map(float,a[1:5]);b.R((x-w,y-6,5),(x-w,y-6,z),1,'m');b.R((x+w,y-6,5),(x+w,y-6,z),1,'m')
    elif op=='DRESSERHANDLES':
        for y in (-20,-3):
            for x in (-17,17):b.add(b.tube([(x-4,y+1,20),(x-3,y-2,22),(x+3,y-2,22),(x+4,y+1,20)],.9,False,10),c='g')
        b.E((-17,13,21),(1.8,1.8,1.8),'g')
    elif op=='LECTERNSHEET':
        _face(b,[(-12,-32,-8),(12,-32,-8),(8,17,9),(-8,17,9)],'v');b.R((-12,-32,-8),(-8,17,9),1.3,'m');b.R((12,-32,-8),(8,17,9),1.3,'m')
    elif op=='READINGTOP':_face(b,[(-26,19,-16),(26,19,-16),(26,27,20),(-26,27,20)],'v');b.R((-26,27,20),(26,27,20),1.2,'m')
    elif op=='CANVAS':
        _face(b,[(-19,-7,7),(19,-7,7),(19,25,7),(-19,25,7)],'w');_face(b,[(-15,-4,7.3),(14,-4,7.3),(14,9,7.3),(-15,15,7.3)],'a');b.E((8,18,7.5),(4,4,.3),'w')
    elif op=='TILTBOARD':
        start=len(b.parts);b.B((0,15,0),(67,4,45),'t');b.B((0,18,0),(57,1,36),'w');b.B((0,19,20),(65,3,3),'a');_pose(b,start,.0,.48,.0,p=(0,0,0));b.R((-24,1,0),(-24,10,14),2,'m');b.R((24,1,0),(24,10,14),2,'m')
    elif op=='GEARADJUST':
        for t in np.linspace(0,math.tau,16,endpoint=False):b.R((29,4+10*math.cos(t),10*math.sin(t)),(29,4+13*math.cos(t),13*math.sin(t)),.7,'w')
        b.R((29,4,0),(36,4,0),1.5,'m');b.R((36,4,0),(36,12,0),1.5,'m');b.E((36,14,0),(2,3,2),'d')
    elif op=='ARTICULATEDBODY':
        b.E((0,9,0),(11,16,6),'t');b.E((0,32,0),(7,9,6),'w');b.E((0,-8,0),(9,6,6),'t')
        joints=[(-9,18,0),(-17,4,3),(-13,-9,7),(9,18,0),(22,25,0),(17,38,2),(-5,-12,0),(-11,-27,1),(-10,-43,4),(5,-12,0),(12,-26,-7),(18,-38,-2)]
        for j in joints:b.E(j,(3.4,3.4,3.4),'w')
        for i in (0,3,6,9):b.R(joints[i],joints[i+1],2.7,'t');b.R(joints[i+1],joints[i+2],2.1,'t')
        b.E((-10,-44,8),(4,2,7),'a');b.E((18,-39,2),(4,2,7),'a');b.R((0,23,0),(0,26,0),2,'m')
    elif op=='FORMTORSO':
        b.L((0,0,0),[(0,-16),(15,-16),(13,-8),(8,4),(11,16),(15,22),(8,28),(4,29),(4,34),(0,34)],'a');b.E((-6,18,7),(5,5,3),'a');b.E((6,18,7),(5,5,3),'a')
    elif op=='TRIPODBASE':
        x,y,z,r=map(float,a[1:5]);c=a[5]
        for t in np.linspace(0,math.tau,3,endpoint=False):b.R((x,y,z),(x+r*math.cos(t),y-6,z+r*math.sin(t)),2,c)
    elif op=='FORMSEAMS':
        for t in np.linspace(0,math.tau,8,endpoint=False):b.add(b.tube([(r*math.cos(t),y,r*math.sin(t)) for r,y in ((15,-15),(13,-8),(8,4),(11,16),(14,22),(8,28))],.4,False,8),c='w')
    elif op=='CHAISESURFACE':
        _fabric(b,77,32,[(-38,31),(-29,15),(-18,-3),(7,-8),(24,-1),(38,-6)],'a',False)
        for z in (-16,16):b.add(b.tube([(x,y,z) for x,y in ((-38,31),(-29,15),(-18,-3),(7,-8),(24,-1),(38,-6))],2,False,14),c='m')
        for x in np.linspace(-20,30,9):y=float(np.interp(x,[-38,-29,-18,7,24,38],[31,15,-3,-8,-1,-6]));b.R((x,y+.3,-14),(x,y+.3,14),.5,'w')
    elif op=='OTTOMANSEAMS':
        for z in (-18,18):b.R((-22,10,z),(22,10,z),.6,'w')
        for x in (-23,23):b.R((x,10,-18),(x,10,18),.6,'w')
    elif op=='TUFTBUTTONS':
        for x in (-12,0,12):
            for z in (-10,10):b.E((x,11,z),(1.3,.8,1.3),'w')
    elif op=='SCREENPANELS':
        for x,ang in ((-24,-.43),(0,.38),(24,-.43)):
            start=len(b.parts);b.B((-11,0,0),(3,65,5),'a');b.B((11,0,0),(3,65,5),'a');b.B((0,31,0),(21,3,5),'a');b.B((0,-31,0),(21,3,5),'a');b.B((0,0,0),(19,59,1),'w')
            for xx in (-6,0,6):b.R((xx,-28,1),(xx,28,1),.7,'t')
            for yy in (-20,-7,7,20):b.R((-9,yy,1),(9,yy,1),.7,'t')
            _pose(b,start,0,0,ang,p=(x,0,0))
        for x in (-12,12):
            for y in (-22,22):b.C((x,y,2),1.2,6,'m')
    elif op=='TILTSHOEDOOR':
        y,ang=map(float,a[1:3]);start=len(b.parts);b.B((0,0,15),(46,25,3),'w');b.B((0,-10,5),(43,3,19),'t');b.B((0,8,18),(21,2,3),'d')
        for x in (-15,-5,5,15):b.B((x,-1,17),(2,10,1),'a')
        pivot=np.array((0,-12.5,15))
        for part in b.parts[start:]:part[0][0][:,:3]-=pivot
        _pose(b,start,0,ang,0,p=(0,y-12.5,15))
    elif op=='WINERACK':
        for x in (-22,0,22):
            for y in (-17,8):
                for z in (-10,10):b.O((x,y,z),11,1.8,'t','xy')
                for t in np.linspace(0,math.tau,6,endpoint=False):b.R((x+11*math.cos(t),y+11*math.sin(t),-10),(x+11*math.cos(t),y+11*math.sin(t),10),1.3,'t')
    elif op=='VITRINE':
        for x in (-29,29):
            b.add(b.tube([(x,-26,17),(x,4,16),(x,19,11),(x,25,3),(x,25,-17)],1.5,False,12),c='m')
        for y,z in ((-23,16),(8,15),(22,8)):b.R((-29,y,z),(29,y,z),.6,'v')
        b.B((0,0,-17),(56,50,.6),'v')
    elif op=='COTFABRIC':_fabric(b,65,29,[(-32,3),(-22,1),(0,-1),(22,1),(32,3)],'a',True)
    elif op=='COTSCISSORS':
        for z in (-15,15):b.R((-27,0,z),(11,-29,z),2,'m');b.R((27,0,z),(-11,-29,z),2,'m');b.O((0,-20,z),3,1,'w','xy')
        b.R((-11,-29,-15),(-11,-29,15),2,'m');b.R((11,-29,-15),(11,-29,15),2,'m')
    elif op=='KIDNEYTOP':
        pts=[(x,math.sin(t)*18*(1-.35*max(0,math.sin(t)))) for t in np.linspace(0,math.tau,48,endpoint=False) for x in [34*math.cos(t)]];base._tool_prism(b,pts,4,'t');vv=b.parts[-1][0][0];m=np.array(((1,0,0),(0,0,-1),(0,1,0)));vv[:,:3]=vv[:,:3]@m.T+(0,0,0);vv[:,3:]=vv[:,3:]@m.T
    elif op=='VANITYMIRRORS':
        for x,w,ang in ((-23,15,-.4),(0,25,0),(23,15,.4)):
            start=len(b.parts);b.B((0,24,-12),(w,35,3),'a');b.B((0,24,-10),(w-4,31,1),'m');b.B((0,2,-12),(w+2,4,5),'w');_pose(b,start,0,0,ang,p=(x,0,0))
    elif op=='CABRIOLE':
        x,y,z=map(float,a[1:4]);sign=1 if x>0 else -1;b.add(b.tube([(x,y,z),(x+sign*3,y-5,z),(x,y-13,z),(x-sign*3,y-19,z)],2,False,12),c='t')
    elif op=='HIGHCHAIRSIDES':
        for x in (-18,18):
            b.add(b.tube([(x,-34,22),(x,-29,19),(x,25,-12),(x,30,-13)],3,False,14),c='t');b.add(b.tube([(x,-34,-20),(x,-28,-17),(x,-2,-5)],3,False,14),c='t')
            for y in (-27,-20,-13):b.E((x,y,12-y*.2),(1,1,1),'d')
        b.R((-18,-28,-16),(18,-28,-16),2,'m')
    elif op=='TRAY':
        b.add(b.lathe([(0,-2),(1,-2),(1,1),(.9,2),(0,2)],48),(0,11,15),(24,1,13),'w');b.add(b.tube([(-21,13,13),(-18,13,23),(18,13,23),(21,13,13)],1,False,12),c='a')
    elif op=='FOLDINGBOOKREST':
        for sign in (-1,1):
            b.R((0,6,0),(sign*25,6,0),1.2,'a');b.R((0,6,0),(sign*25,34,-5),1.2,'a');b.R((0,34,-5),(sign*25,6,0),1.2,'a');b.R((sign*25,6,0),(sign*25,34,-5),1.2,'a');b.R((0,34,-5),(sign*25,34,-5),1.2,'a');b.B((sign*12,5,3),(25,3,9),'a')
        b.R((0,6,0),(0,34,-5),1.4,'m')
    elif op=='STEPFRAME':
        for x in (-20,20):
            pts=[(x,-28,-19),(x,9,-19),(x,11,-7),(x,-5,4),(x,-7,21),(x,-28,21)];b.add(b.tube(pts,2.5,False,12),c='a');b.R((x,-28,-19),(x,-28,21),2.5,'a');b.R((x,-28,10),(x,-9,10),1.7,'a')
    elif op=='UMBRELLABASKET':
        for t in np.linspace(0,math.tau,16,endpoint=False):b.add(b.tube([(17*math.cos(t),-27,17*math.sin(t)),(15*math.cos(t),0,15*math.sin(t)),(18*math.cos(t),28,18*math.sin(t))],1.2,False,10),c='a')
        b.O((0,0,0),15,1.2,'m','xz')
    else:raise ValueError('Unimplemented furniture operation '+op)

def geometry(spec,color,base_parts=None):
    # Preserve the current accumulated renderer as the source of truth for fallback.
    original=base.geometry(spec,color,base_parts)
    if spec.key not in DATA:return original
    a,w,t,d,pose,recipe=DATA[spec.key];b=_Builder(base._linear('#'+a));b.colors.update(a=base._linear('#'+a),w=base._linear('#'+w),t=base._linear('#'+t),d=base._linear('#'+d),m=base._linear('#C4CDCE'),v=base._linear('#9BB5BD'),g=base._linear('#C5A15C'),s=tuple(v*.62 for v in base._linear('#'+t)))
    for command in recipe.split(';'):_command(b,command)
    _pose(b,0,*pose)
    return [(mesh,tint,.58 if tint==b.colors['m'] else .06 if tint==b.colors['v'] else .02,.27 if tint==b.colors['m'] else .17 if tint==b.colors['v'] else .62 if tint in (b.colors['a'],b.colors['w']) else .47) for mesh,tint,mm,rr in b.parts]
