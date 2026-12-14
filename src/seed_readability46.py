"""Existing seed scenes: repair non-anatomical colours and repeated placeholders.
No new materials or date assignments are introduced.
"""
import math
import numpy as np
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
COLORS={'walnut':'#976540','cashew':'#D4B98B','macadamia':'#886043','acorn':'#9A6D39','pili_nut':'#704D31','nutmeg':'#9A6946','coco_de_mer':'#6D4933','water_caltrop':'#4A3027','foxnut':'#E7DDC8','flax_capsule':'#B29A6B','castor_capsule':'#90704F','candlenut':'#BAA382'}
def rgb(x):return tuple((int(x[j:j+2],16)/255)**2.2 for j in (1,3,5))

def ridges(b,pos,radii,n,c):
 x,y,z=pos;rx,ry,rz=radii
 for j in range(n):
  a=j*math.tau/n
  b.tube([(x+rx*math.sin(t)*math.cos(a),y+ry*math.cos(t),z+rz*math.sin(t)*math.sin(a)) for t in np.linspace(.13,math.pi-.13,22)],.45,c)

def taper(b,points,radii,c):
 pts=[];ix=[]
 for (x,y,z),r in zip(points,radii):
  for a in np.linspace(0,math.tau,13):pts.append((x,y+r*math.cos(a),z+r*math.sin(a)))
 for j in range(len(points)-1):
  for q in range(12):o=j*13+q;n=o+13;ix.extend((o,n,o+1,o+1,n,n+1))
 b.mesh(pts,ix,c)

def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in COLORS:return base_parts
 skin=rgb(COLORS[k]);cream=rgb('#E4D1A9');dark=rgb('#503827');b=_Builder(skin)
 if k=='walnut':
  b.ball((-12,3,-2),(17,23,14));ridges(b,(-12,3,-2),(17.3,23.3,14.3),11,dark)
  b.tube([(-12+2*math.sin(t*5),3+23*math.cos(t),12*math.sin(t)) for t in np.linspace(0,math.pi,35)],.9,cream)
  b.ball((18,-8,6),(12,16,4),dark)
  for s in (-1,1):
   for j in range(4):b.ball((18+s*(4+j%2),-18+j*7,10),(4.1,5,2.6),cream)
  b.tube([(18,-22,10),(18,7,10)],.7,skin)
 elif k=='cashew':
  ts=np.linspace(-2.05,2.05,45);taper(b,[(17*math.cos(t),21*math.sin(t),1.5*math.sin(t)) for t in ts],[3+4.6*math.sin(math.pi*j/(len(ts)-1))**.6 for j in range(len(ts))],skin)
  b.tube([(17*math.cos(t),21*math.sin(t),5.8) for t in ts[4:-4]],.55,cream)
 elif k=='macadamia':
  b.ball((-12,5,-3),(18,18,18));b.tube([(-12+18*math.sin(t),5+18*math.cos(t),-2) for t in np.linspace(0,math.pi,27)],.6,dark)
  b.ball((18,-12,3),(14,14,6),dark);b.ball((18,-12,8),(11.5,11.5,3),cream)
  b.ball((17,-10,11),(6,8,1.5),rgb('#F1E6C7'))
 elif k=='acorn':
  b.profile([(0,-28),(7,-25),(12,-17),(13,5),(10,14),(0,16)])
  b.profile([(0,8),(13,8),(15,13),(13,19),(5,22),(0,22)],color=dark)
  for row in range(4):
   for j in range(13):a=(j+row*.5)*math.tau/13;r=14-row*1.8;b.ball((r*math.cos(a),12+row*2.4,r*math.sin(a)),(1.7,1.5,1.5),rgb('#A58B61'))
  b.tube([(0,21,0),(2,29,-1),(-1,32,0)],1.4,dark)
 elif k=='pili_nut':
  b.wedge([(-15,-8),(12,-7),(5,12)],38,skin)
  for j in range(3):b.tube([(-10+j*8,-18,-7),(-12+j*8,2,-8),(-8+j*7,18,-5)],.5,dark)
  b.ball((18,-16,4),(6,15,5),cream)
 elif k=='nutmeg':
  b.ball((-8,2,0),(18,24,16));ridges(b,(-8,2,0),(18.3,24.1,16.2),17,rgb('#6F4934'))
  for j in range(6):
   a=j*math.tau/6;pts=[(-8+21*math.sin(t)*math.cos(a+t*.3),2+26*math.cos(t),19*math.sin(t)*math.sin(a+t*.3)) for t in np.linspace(.2,2.8,24)];b.tube(pts,1.25,rgb('#BD623E'))
  b.ball((20,-15,5),(10,12,2.5),cream)
  for j in range(7):b.tube([(20+7*math.sin(t+j),-15+9*math.cos(t),8) for t in np.linspace(j*.4,j*.4+3,12)],.55,dark)
 elif k=='coco_de_mer':
  for s in (-1,1):b.ball((s*12,-5,-2),(15,25,15));ridges(b,(s*12,-5,-2),(15.2,25.2,15.2),9,dark)
  b.tube([(0,-27,10),(-1,-12,12),(0,2,12),(0,17,8)],1,cream)
  b.ball((0,19,-1),(12,9,10),skin)
 elif k=='water_caltrop':
  b.ball((0,-5,0),(16,11,11))
  for s in (-1,1):taper(b,[(s*x,y,0) for x,y in [(9,-4),(18,-1),(25,7),(28,16),(27,24)]],[7,6,4,2,.15],skin)
  b.ball((0,2,8),(7,5,4),dark)
 elif k=='foxnut':
  for j,(x,y,z,r) in enumerate([(-14,10,0,10),(11,13,-3,12),(-4,-12,5,13),(21,-14,0,8)]):
   b.ball((x,y,z),(r,r*.9,r*.8))
   for q in range(9):a=q*2.399;b.ball((x+r*.66*math.cos(a),y+r*.61*math.sin(a),z+r*.68),(.8,1.2,.6),dark)
 elif k=='flax_capsule':
  b.tube([(-5,-32,0),(-3,-12,0),(0,5,0)],1.1,rgb('#727A4D'))
  b.ball((0,8,0),(15,18,14));ridges(b,(0,8,0),(15.3,18.2,14.2),10,dark)
  b.profile([(0,24),(5,24),(0,31)],color=skin)
  for x,y in ((20,-18),(25,-7),(13,-24)):b.ball((x,y,7),(3.5,6,1.6),rgb('#8A4E2E'))
 elif k=='castor_capsule':
  for j in range(3):
   a=j*math.tau/3;x=9*math.cos(a);y=9*math.sin(a);b.ball((x,y,0),(13,16,12))
   for q in range(21):
    t=q*2.399;r=math.sqrt((q+.5)/21);xx=x+11*r*math.cos(t);yy=y+14*r*math.sin(t);zz=10*math.sqrt(max(0,1-r*r));b.tube([(xx,yy,zz),(xx*1.10,yy*1.08,zz+3)],.55,dark)
  b.ball((22,-23,8),(6.5,10,4),rgb('#9E6F4B'));b.ball((22,-13,8),(3,2,3),cream)
 elif k=='candlenut':
  b.ball((-13,5,0),(18,21,16));ridges(b,(-13,5,0),(18,21,16),8,rgb('#8B7459'))
  b.ball((17,-11,5),(11,15,5),cream)
  for j in range(14):a=j*2.399;r=math.sqrt((j+.5)/14);b.ball((17+8*r*math.cos(a),-11+12*r*math.sin(a),9),(1.3,1,1),rgb('#B9AA8B'))
 poses={'walnut':(.15,.23,-.12),'cashew':(.13,-.2,.32),'macadamia':(.12,-.2,-.14),'acorn':(.12,.24,-.29),'pili_nut':(.5,-.3,.32),'nutmeg':(.1,-.22,-.2),'coco_de_mer':(.12,.23,.14),'water_caltrop':(.18,-.18,-.1),'foxnut':(.1,.15,.31),'flax_capsule':(.12,.12,-.32),'castor_capsule':(.18,-.23,.24),'candlenut':(.08,.22,.23)}
 return _copy_pose(b.finish(),poses[k])
