"""Drink production compositions requested from the actual 2029-12 GPU sheet.
All 32 identities stay unchanged. Ingredient/process geometry is part of the drink
composition, never registered as new materials or extra date assignments.
"""
import math
from types import MappingProxyType
import decade_botanical_b04_46 as _src
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
_KEYS=tuple(_src._GROUPS['botanical_b04_drinks'])
COLORS=MappingProxyType({k:_src.COLORS[k] for k in _KEYS})
PALETTES={k:_src._PALETTES[k] for k in _KEYS}
def _rgb(h):return _src._rgb(h)
def _place(b,parts,pos,scale=1,angles=(0,0,0)):b.parts+=_copy_pose(parts,angles,(scale,scale,scale),pos)
def _cup(b,s,pos=(-13,-19,-2),scale=.5,angle=0):_place(b,_src.geometry(s,(1,1,1)),pos,scale,(0,0,angle))
def _pot(b,pos,r,h,body,liquid,angle=0):
 q=_Builder(body);q.profile([(0,-h/2),(r*.55,-h/2),(r,h*.15),(r*.92,h/2),(r*.8,h/2),(r*.7,0),(0,-h*.33)],color=body);q.ball((0,h*.35,0),(r*.81,.7,r*.81),liquid)
 q.ring((0,h/2,0),r*.90,.7,body);_place(b,q.finish(.65),pos,1,(0,0,angle))
def _leaf(b,pos,angle,w,l,c):b.blade(pos,angle,w,l,c,2)
def _whisk(b,pos,angle,length,wood):
 q=_Builder(wood);q.tube([(0,0,0),(0,length,0)],.8,wood)
 for j in range(14):t=j*math.tau/14;q.tube([(0,0,0),(3.5*math.cos(t),-6,3.5*math.sin(t)),(4*math.cos(t),-13,4*math.sin(t)),(1.6*math.cos(t),-16,1.6*math.sin(t))],.2,wood)
 _place(b,q.finish(),pos,1,(0,0,angle))
def _stream(b,start,end,r,c,bend=0):
 np=b.np;b.tube([(start[0]*(1-u)+end[0]*u+bend*math.sin(u*math.pi),start[1]*(1-u)+end[1]*u,start[2]*(1-u)+end[2]*u) for u in np.linspace(0,1,70)],r,c)
def _mound(b,pos,rx,ry,rz,c,count=50,grain=(1,.6,1)):
 for j in range(count):
  t=j*2.4;rr=math.sqrt(j/count);b.ball((pos[0]+rx*rr*math.cos(t),pos[1]+ry*(1-rr*rr),pos[2]+rz*rr*math.sin(t)),grain,c)
def _carafe(b,pos,body,inside,angle):
 q=_Builder(body);q.profile([(0,-14),(9,-14),(13,0),(7,11),(5,18),(0,18)],color=body);q.ball((0,18,0),(4,.4,4),inside);q.tube([(9,10,0),(19,9,0),(20,-4,0),(12,-10,0)],1,inside);_place(b,q.finish(.25),pos,1,(0,0,angle))

def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in COLORS:raise KeyError(k)
 a,inside,accent=tuple(_rgb(c) for c in PALETTES[k]);b=_Builder(a);np=b.np;wood=_rgb('B18B58');green=_rgb('477B56');white=_rgb('EDE3C9');dark=_rgb('403541')
 if k=='matcha_drink':
  _cup(b,spec,(-3,-17,0),.73);_whisk(b,(6,0,8),-.45,33,wood)
  _mound(b,(-25,-17,8),7,3,6,a,35,(.5,.3,.5))
 elif k=='mate_drink':
  _cup(b,spec,(-13,-11,0),.76)
  # Fresh yerba leaves branch from the opposite side of the characteristic gourd.
  b.tube([(12,-29,-2),(16,4,-2),(23,26,-2)],.65,wood)
  for j in range(6):
   y=-19+j*7
   for ss in (-1,1):_leaf(b,(14+j,y,-2),ss*.8,3,12,green if j%2 else inside)
 elif k=='rooibos_drink':
  _cup(b,spec,(-13,-18,0),.58)
  for j in range(3):
   x=10+j*5;b.tube([(x,-20,-3),(x-5,30-j*4,-3)],.4,wood)
   for q in range(15):
    y=-15+q*2.7
    for ss in (-1,1):b.tube([(x-q*.25,y,-2),(x-q*.25+ss*4,y+2,-2)],.22,accent if q%4 else a)
 elif k=='hibiscus_infusion':
  _cup(b,spec,(-14,-17,0),.57)
  # Large fleshy roselle calyx, the actual infusion ingredient, cut open.
  for j in range(5):t=j*math.tau/5;_leaf(b,(15,5,0),t,5,23,a)
  b.ball((15,5,2),(7,10,5),accent);b.ball((15,5,6),(5,8,1),inside)
  b.tube([(15,-8,0),(20,-18,0)],.8,green)
 elif k=='horchata_drink':
  _pot(b,(-13,-20,0),15,12,accent,inside)
  # A straining cloth bag visibly releases the white nut suspension.
  q=_Builder(white);q.profile([(0,-11),(8,-10),(10,1),(4,12),(0,14)],color=white)
  for j in range(9):t=j*math.tau/9;q.tube([(3*math.cos(t),12,3*math.sin(t)),(9*math.cos(t),-2,9*math.sin(t)),(1*math.cos(t),-11,1*math.sin(t))],.2,accent)
  _place(b,q.finish(),(13,16,2),1,(0,0,-.35));_stream(b,(15,5,3),(-10,-12,3),1.1,inside,3)
  for x,y in [(20,-15),(28,-19),(24,-27)]:b.ball((x,y,5),(3,4,2.5),wood);b.tube([(x,y-3,7),(x,y+3,7)],.25,accent)
 elif k=='boza_drink':
  _cup(b,spec,(-16,-22,0),.46);_carafe(b,(12,10,0),accent,a,.78);_stream(b,(2,17,5),(-14,-12,4),1.5,a,3)
  for j in range(5):b.ball((-23+j*4,-26,8),(1.5,1.5,1.4),inside)
 elif k=='kvass_drink':
  _cup(b,spec,(-18,-16,0),.51)
  # Fermentation vessel with actual dark rye bread chunks at the open top.
  _pot(b,(13,4,-4),16,37,accent,a)
  for x,y,z in [(7,17,4),(19,15,3),(11,20,-4)]:
   b.box((x,y,z),(9,6,8),dark,angle=.24);b.box((x,y+3.3,z),(7,.3,6),wood,angle=.24)
  for j in range(6):t=j*2.4;b.ball((13+8*math.cos(t),19,8*math.sin(t)),(.7,.4,.7),inside)
 elif k=='salep_drink':
  _cup(b,spec,(-15,-20,0),.52)
  # A spoon lifts the thick hot starch drink into a continuous hanging ribbon.
  b.ball((13,20,3),(8,1,5),accent);b.tube([(18,20,3),(32,31,3)],.7,wood);b.ball((12,21,3),(6,.8,4),inside)
  _stream(b,(10,20,3),(-14,-10,5),1.35,inside,-2)
  for j,(x,y) in enumerate([(20,-18),(29,-22)]):b.ball((x,y,3),(3.5,6,2.8),white);b.tube([(x,y+5,3),(x+2,y+9,3)],.3,accent)
 elif k=='sikhye_drink':
  _cup(b,spec,(-8,-15,0),.76)
  # Malt mesh pouch pulled from sweet rice liquid; rice grains remain visible.
  q=_Builder(wood);q.ball((0,0,0),(11,13,7),inside)
  for j in range(9):x=(j-4)*2;q.tube([(x,-10,6),(x,10,6)],.18,wood)
  for y in range(-10,11,3):q.tube([(-8,y,6),(8,y,6)],.18,wood)
  q.tube([(0,11,0),(3,25,0)],.4,accent);_place(b,q.finish(),(20,16,-1),.8)
  _stream(b,(17,5,0),(3,-5,4),.3,a,1)
 elif k=='sujeonggwa_drink':
  _pot(b,(0,-13,0),26,21,accent,a)
  # Large flattened dried persimmon and cinnamon bark visibly infuse together.
  b.ball((-8,-2,10),(10,3,9),_rgb('B56934'));b.ring((-8,1,10),6,.4,inside)
  for j in range(2):
   q=_Builder(wood);q.tube([(0,-18,0),(0,18,0)],2.4,wood);q.tube([(1,-18,1),(1,18,1)],.4,a);_place(b,q.finish(),(12+j*6,10,0),1,(0,0,.6+j*.3))
 elif k=='cendol_drink':
  _cup(b,spec,(-9,-22,0),.48)
  # Slotted pressing tray produces the green rice-starch jelly over the drink.
  b.box((8,22,0),(35,3,24),accent)
  for j in range(18):
   x=-5+j%6*5;z=-8+j//6*6;b.ring((x,20,z),1,.25,inside)
   if j%2==0:_stream(b,(x,20,z),(-8+(j%5-2)*2,-10,z*.4+4),.65,a,(-1)**j*2)
  b.box((8,28,0),(26,3,18),inside);b.tube([(8,30,0),(8,40,0)],1.3,wood)
 elif k=='falooda_drink':
  _cup(b,spec,(-10,-10,0),.68)
  b.ball((17,28,3),(6,.8,4),accent);b.tube([(21,28,3),(30,39,3)],.6,accent)
  for j in range(13):_stream(b,(13+(j-6)*.5,28,4),(-7+(j-6)*.7,8,6),.24,a,1.5*math.sin(j))
 elif k=='bubble_tea_drink':
  _cup(b,spec,(-16,-20,0),.55)
  # A metal shaker pours the pearl milk tea; dark pearls follow the stream.
  q=_Builder(accent);q.profile([(0,-16),(9,-16),(10,12),(6,17),(0,17)],color=accent);q.ring((0,13,0),9,.5,inside);_place(b,q.finish(),(15,17,0),1,(0,0,.9))
  _stream(b,(3,24,4),(-15,-5,4),1.2,a,4)
  for j in range(8):u=j/7;b.ball((3*(1-u)-15*u+4*math.sin(u*math.pi),24*(1-u)-5*u,5),(1.7,1.7,1.7),dark)
 elif k=='lassi_drink':
  # Churning scene, rather than a fourth beige serving tumbler.
  _pot(b,(0,-12,0),23,34,_rgb('9C7657'),inside)
  b.tube([(0,-12,0),(0,36,0)],1.1,wood)
  for j in range(5):t=j*math.tau/5;b.box((4*math.cos(t),-6,4*math.sin(t)),(2,9,2),wood,angle=t)
  for j in range(55):t=j*2.4;r=17*math.sqrt(j/55);b.ball((r*math.cos(t),1.5,r*math.sin(t)),(.8,.3,.8),white)
  b.tube([(-13,27,0),(13,27,0)],.5,accent);_cup(b,spec,(27,-24,8),.25)
 elif k=='airag_drink':
  # UNESCO khokhuur leather fermentation bag with churning paddle and milk.
  b.profile([(0,-29),(16,-28),(21,-9),(17,12),(8,22),(8,28),(0,28)],color=_rgb('956845'),scale=(1,1,.43))
  b.ball((0,27,0),(7,.6,3),inside);b.tube([(0,7,0),(0,42,0)],.7,wood)
  for ss in (-1,1):b.tube([(ss*8,21,0),(ss*25,12,0),(ss*23,-11,0)],.7,accent)
  for j in range(10):b.tube([(-14,-23+j*4,7),(14,-23+j*4,7)],.2,wood)
  _cup(b,spec,(26,-24,8),.33)
 elif k=='amazake_drink':
  _cup(b,spec,(-17,-19,0),.46)
  # Koji rice clumps on a shallow wooden tray visibly identify the grain mash.
  b.box((14,10,0),(32,3,29),wood)
  for ss in (-1,1):b.box((14+ss*16,13,0),(1.5,6,30),accent);b.box((14,13,ss*14),(32,6,1.5),accent)
  _mound(b,(14,13,0),13,3,11,inside,110,(.6,.45,1.1))
  _stream(b,(0,11,7),(-14,-8,5),.7,a,-2)
 elif k=='makgeolli_drink':
  _cup(b,spec,(-13,-20,0),.65)
  # Broad kettle with arched handle pours cloudy rice wine into a low metal bowl.
  q=_Builder(accent);q.profile([(0,-12),(14,-12),(17,1),(10,12),(0,12)],color=accent)
  q.tube([(-14,0,0),(-23,5,0),(-27,14,0)],2.2,accent);q.tube([(-12,9,0),(-9,25,0),(9,25,0),(12,9,0)],.8,wood)
  _place(b,q.finish(),(15,15,0),.9,(0,0,.37));_stream(b,(-10,24,2),(-15,-8,4),1.0,inside,3)
 elif k=='jaljeera_drink':
  _cup(b,spec,(-21,-22,0),.40)
  # Mint/cumin grinding in a squat mortar is the principal action.
  _pot(b,(11,-4,0),18,19,accent,a)
  b.tube([(9,-2,4),(25,28,4)],3,wood);b.ball((9,-2,4),(4,5,4),wood)
  for j in range(8):t=j*2.4;_leaf(b,(10+7*math.cos(t),1,7*math.sin(t)),t,2.7,10,green)
  for j in range(10):b.ball((9+(j%5-2)*3,3,(j//5-1)*6),(.3,.2,.9),wood)
 elif k=='aam_panna_drink':
  _cup(b,spec,(-17,-20,0),.46)
  # Roasted unripe mango splits open above the glass; pale pulp is visible.
  b.ball((13,13,0),(14,21,10),green);b.ball((13,13,8),(11,17,1.5),inside)
  for j in range(14):t=j*2.4;r=math.sqrt(j/14);b.ball((13+12*r*math.cos(t),13+18*r*math.sin(t),9),(.8,1.4,.25),dark)
  _stream(b,(8,-2,9),(-15,-9,5),1.5,a,2)
 elif k=='atole_drink':
  _pot(b,(-3,-17,0),24,24,accent,inside)
  # A large ladle demonstrates the cooked masa drink's thick, continuous flow.
  b.ball((15,20,3),(10,2,8),accent);b.ball((15,22,3),(8,.8,6),a);b.tube([(22,20,3),(35,38,3)],.9,wood)
  _stream(b,(9,20,5),(-7,-4,5),2,a,1)
  for j in range(6):b.ball((-25+j*3,-27,12),(1.2,.8,1.8),inside)
 elif k=='tejuino_drink':
  _cup(b,spec,(0,-16,0),.76)
  # A high mound of shaved ice and a lime wheel dominate the squat serving.
  for j in range(90):t=j*2.4;u=j/89;r=16*(1-u);b.box((r*math.cos(t),-1+24*u,r*math.sin(t)+6),(2,1.5,2),inside,angle=t)
  q=_Builder(green);q.profile([(0,-1),(9,-1),(9,1),(0,1)],color=green);q.profile([(0,1.2),(7.5,1.2),(7.5,1.6),(0,1.6)],color=white);_place(b,q.finish(math.pi/2),(17,13,9),1,(0,0,.3))
 elif k=='pulque_drink':
  # A wide, vigorously foaming fermentation tub, behind cut agave source leaves.
  _pot(b,(-4,-4,-4),25,36,_rgb('AA8262'),inside)
  for j in range(80):t=j*2.4;r=21*math.sqrt(j/80);b.ball((-4+r*math.cos(t),10+j%2,r*math.sin(t)),(1.3,.7,1.3),white)
  for j in range(5):_leaf(b,(10,-31,8),(j-2)*.45,3,26,green)
  _cup(b,spec,(29,-20,12),.26)
 elif k=='tej_drink':
  _cup(b,spec,(-10,-11,0),.74)
  # Honeycomb ingredient and an unbroken amber honey thread identify the mead.
  for row in range(4):
   for j in range(4):
    x=10+j*4+(row%2)*2;y=14+row*3.5;points=[(x+2.2*math.cos(t),y+2.2*math.sin(t),1) for t in np.linspace(0,math.tau,7)];b.tube(points,.4,accent)
  _stream(b,(10,13,1),(-6,11,3),.65,a,1)
 elif k=='kombucha_drink':
  _cup(b,spec,(-10,-18,-2),.62)
  # Lifted, folded cellulose SCOBY is much larger than a decorative tea topping.
  pts=[(15+12*math.sin(u*math.pi),7+28*u,4*math.cos(u*5)) for u in np.linspace(0,1,60)];_src._ribbon(b,pts,11,inside,3)
  for j in range(3):_stream(b,(16+j*4,7,4),(-4+j*3,-4,5),.25,a,1)
  b.tube([(21,33,2),(34,40,2)],.7,wood)
 elif k=='switchel_drink':
  _cup(b,spec,(-17,-18,0),.49)
  # Vinegar crock and molasses ribbon contrast with the pale ginger rhizome.
  _carafe(b,(14,15,0),accent,a,.6);_stream(b,(5,25,4),(-16,-5,4),.65,dark,4)
  for x,y in [(14,-17),(22,-22),(28,-16)]:b.ball((x,y,5),(6,4,3),wood)
  for x,y in [(14,-17),(28,-16)]:b.ring((x,y,7),2,.3,inside,axis='z')
 elif k=='eggnog_drink':
  _pot(b,(0,-15,0),26,23,accent,inside);_whisk(b,(4,0,8),-.65,27,wood)
  # Cracked shell, exposed yolk, and the punch bowl are one preparation scene.
  q=_Builder(white);q.profile([(0,-7),(7,-7),(9,-1),(7,3),(0,3)],color=white);q.ball((0,2.5,0),(6,.4,6),a);_place(b,q.finish(.6),(-25,-11,10),1)
  for j in range(55):t=j*2.4;r=21*math.sqrt(j/55);b.ball((r*math.cos(t),-4,r*math.sin(t)),(.9,.4,.9),inside)
 elif k=='chicha_morada_drink':
  _cup(b,spec,(-18,-21,0),.46)
  # Purple maize cob has rows of large purple kernels, not a generic glass garnish.
  for row in range(13):
   y=-11+row*3.3;r=6*math.sin((row+1)/14*math.pi)**.4
   for j in range(9):t=j*math.tau/9;b.ball((14+r*math.cos(t),y,r*math.sin(t)),(1.6,2,1.4),a if j%3 else accent)
  for ss in (-1,1):_leaf(b,(14,-18,-2),ss*.35,4,26,wood)
 elif k=='palm_toddy_drink':
  _pot(b,(-13,-19,0),18,16,accent,inside)
  # A cut palm inflorescence drains into a suspended collection pot.
  b.tube([(14,-22,-3),(17,0,-3),(13,23,-3),(25,34,-3)],2.5,wood)
  for j in range(8):b.tube([(14,17+j*1.5,-3),(25+j%3*2,13+j*1.4,-2)],.5,green)
  _stream(b,(13,24,-1),(-11,-9,4),.35,white,-5)
  b.tube([(-28,-12,0),(-18,12,0),(-2,-12,0)],.4,wood)
 elif k=='sugarcane_juice_drink':
  _cup(b,spec,(-17,-23,0),.38)
  # Two counter-rotating press rollers physically squeeze a cane stalk.
  for yy in (8,21):
   q=_Builder(accent);q.profile([(0,-14),(6,-14),(6,14),(0,14)],color=accent);_place(b,q.finish(),(9,yy,0),1,(0,0,math.pi/2))
  b.tube([(-22,16,0),(33,16,0)],1.8,green)
  for x in range(-20,34,8):b.ring((x,16,0),1.8,.3,wood,axis='z')
  _stream(b,(9,6,0),(-16,-12,4),.75,a,1)
  for ss in (-1,1):b.box((9+ss*17,14,-3),(2,29,3),accent)
 elif k=='lemonade_drink':
  _cup(b,spec,(13,0,-1),.80,-.5)
  q=_Builder(inside);q.profile([(0,-15),(8,-15),(9,8),(0,8)],color=inside);q.ball((0,8,0),(8,.4,8),a);_place(b,q.finish(.5),(-23,-23,5),.7)
  _stream(b,(-8,19,4),(-23,-17,6),.7,a,-4)
  for x,y in [(-18,25),(-8,31)]:b.ball((x,y,2),(6,4,3),a);b.tube([(x-5,y,5),(x+5,y,5)],.3,inside)
 elif k=='sattu_drink':
  _cup(b,spec,(-17,-22,0),.42)
  # Roasted chickpea flour mound and a loaded spoon contrast with a small cup.
  _mound(b,(16,-15,3),17,12,13,a,150,(.65,.45,.6))
  b.ball((14,19,3),(9,1,6),accent);b.tube([(20,19,3),(33,30,3)],.7,wood);b.ball((14,20,3),(7,.7,4),a)
  for j in range(25):u=j/24;b.ball((13*(1-u)-17*u+math.sin(u*8),18*(1-u)-11*u,4),(.35,.45,.35),inside)
 elif k=='kanji_drink':
  _cup(b,spec,(-6,-8,-2),.76)
  # Visible long fermented carrot batons and a peeled cloth cover at the mouth.
  for j in range(5):b.box((-14+j*5,5+j%2*4,9),(2,34,2),inside,angle=(j-2)*.08)
  _src._ribbon(b,[(8+u*24,13+12*math.sin(u*2),3) for u in np.linspace(0,1,35)],6,white,2)
  for j in range(30):t=j*2.4;r=10*math.sqrt(j/30);b.ball((-5+r*math.cos(t),12,r*math.sin(t)+8),(.4,.3,.4),dark)
 else:raise KeyError(k)
 parts=b.finish();xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
 for (v,ix),c,m,r in parts:
  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
 return out
INTEGRATION={'candidate_only':True,'source_modules_modified':False,'new_material_count':0,'replacement_keys':list(_KEYS),'gpu_review_status':'pending_parent','scene_scope':'Ingredients and process tools belong to existing drink compositions; no extra dates or identities.'}
