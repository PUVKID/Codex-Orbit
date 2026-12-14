"""Four existing roots/rhizomes: real cavities and branched storage tissue."""
import math
import numpy as np
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
COLORS={'lotus_root':'#B49C77','ginger_root':'#B68A51','turmeric':'#CF7E2B','burdock':'#80603F'}
def c(s):return tuple((int(s[j:j+2],16)/255)**2.2 for j in (1,3,5))
def perforated(b,pos,r,depth):
 # A sampled solid cross-section; every boundary edge closes an actual cavity.
 n=46;points={};verts=[];tri=[];step=2*r/n
 holes=[(0,0,2.8)]+[(r*.57*math.cos(a),r*.57*math.sin(a),2.9) for a in np.linspace(0,math.tau,8)[:-1]]
 def inside(x,y):return x*x+y*y<r*r and all((x-hx)**2+(y-hy)**2>hr*hr for hx,hy,hr in holes)
 def vi(i,j):
  if (i,j) not in points:points[i,j]=len(verts);verts.append((-r+i*step,-r+j*step))
  return points[i,j]
 for i in range(n):
  for j in range(n):
   for a in (((i,j),(i+1,j),(i,j+1)),((i+1,j),(i+1,j+1),(i,j+1))):
    xy=[(-r+u*step,-r+v*step) for u,v in a]
    if all(inside(x,y) for x,y in xy):tri.append(tuple(vi(*p) for p in a))
 counts={};directions={}
 for t in tri:
  for a,z in zip(t,t[1:]+t[:1]):
   edge=tuple(sorted((a,z)));counts[edge]=counts.get(edge,0)+1;directions[edge]=(a,z)
 nv=len(verts);p=[(pos[0]+x,pos[1]+y,pos[2]+z) for z in (-depth*.5,depth*.5) for x,y in verts];ix=[]
 for a,d,e in tri:ix.extend((a,e,d,nv+a,nv+d,nv+e))
 for (a,z),q in counts.items():
  if q==1:
   a,z=directions[a,z];ix.extend((a,z,nv+a,z,nv+z,nv+a))
 b.mesh(p,ix,c('#DDD0AD'))
 b.ring((pos[0],pos[1],pos[2]+depth*.5),r-.25,.6,c('#9A825E'),axis='z')

def geometry(spec,color,base_parts=None):
 k=spec.key
 if k not in COLORS:return base_parts
 b=_Builder(c(COLORS[k]));cream=c('#E3CD99');dark=c('#6C5035')
 if k=='lotus_root':
  perforated(b,(-9,10,-4),16,12);perforated(b,(13,-15,5),14,7)
  for j in range(8):a=j*math.tau/8;b.tube([(-9+16*math.cos(a),10+16*math.sin(a),-10),(-9+16*math.cos(a),10+16*math.sin(a),2)],.3,dark)
 elif k in ('ginger_root','turmeric'):
  if k=='ginger_root':org=[((0,-7,0),(18,10,10)),((-18,1,-1),(11,9,8)),((-24,12,0),(7,12,6)),((12,9,2),(8,15,8)),((23,-10,1),(11,7,7)),((-2,-20,4),(7,11,6))]
  else:org=[((-17,-6,0),(7,21,6)),((-2,3,-3),(7,24,7)),((14,-2,3),(6,19,6)),((24,-13,0),(5,12,5)),((-13,17,2),(8,9,7))]
  for j,(pos,r) in enumerate(org):
   b.ball(pos,r)
   for q in range(4):
    t=(q-1.5)*.3;y=pos[1]+r[1]*t;rr=math.sqrt(1-t*t)
    b.tube([(pos[0]+r[0]*rr*math.cos(a),y+.4*math.sin(a*3),pos[2]+r[2]*rr*math.sin(a)) for a in np.linspace(0,math.tau,20)],.42,dark,True)
  b.ball((27,-18,9),(6,7,1.5),cream if k=='ginger_root' else c('#EA9B31'))
 elif k=='burdock':
  b.profile([(0,-34),(2,-31),(4,-10),(5,16),(4.5,31),(0,31)])
  b.ball((0,31,0),(4.5,.6,4.5),cream)
  for j in range(13):
   a=j*2.399;y=-29+j*4.4;r=2.3+(y+29)*.037
   b.tube([(r*math.cos(a),y,r*math.sin(a)),((r+4)*math.cos(a),y-3,(r+4)*math.sin(a)),((r+5)*math.cos(a),y-6,(r+5)*math.sin(a))],.25,dark)
  b.profile([(0,-15),(4,-15),(4,9),(0,9)],(16,-13,6));b.ball((16,-4,6),(4,.7,4),cream)
 return _copy_pose(b.finish(),{'lotus_root':(.18,.3,.16),'ginger_root':(.12,-.22,-.28),'turmeric':(.12,.2,.35),'burdock':(.1,-.25,-.4)}[k])
