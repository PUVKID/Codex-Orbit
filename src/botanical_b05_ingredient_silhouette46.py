"""Remove only explicitly authored board parts; rebuild the two leaf-cluster lookalikes.
No broad flat-mesh heuristic: board provenance is captured at the actual board() call.
"""
import math
import types
import numpy as np
import botanical_b05_scenes46 as old
import decade_botanical_b05_46 as food
from decade_botanical_b02_46 import _Builder
BOARD_KEYS='caesar_salad caprese_salad greek_salad nicoise_salad waldorf_salad panzanella coleslaw gado_gado sunomono palmito_salad salpicon_salad wurstsalat lentil_salad laphet_thoke rujak_salad'.split()
KEYS=BOARD_KEYS+['larb_salad']
COLORS={k:old.COLORS[k] for k in KEYS}
REVISION='b05.ingredient_silhouette.1'
W=food._rgb('EEE1BC');G=food._rgb('4E9559');D=food._rgb('725043');Y=food._rgb('DDBE5C')
def _parts(spec,color):
 b=_Builder(color);k=spec.key;palette=food._p(k)
 removed=[]
 if k=='caesar_salad':
  # One long horizontal split romaine heart, open as a boat. No vertical triplet.
  for side in (-1,1):
   positions=[]
   for j,z in enumerate(np.linspace(-26,26,40)):
    width=11*math.sin((j+.5)/40*math.pi)**.6
    positions += [(0,-13,z),(side*width,-10+5*abs(z/26),z)]
   ix=[]
   for j in range(39):q=j*2;ix += [q,q+1,q+2,q+1,q+3,q+2]
   b.mesh(positions,ix,G if side<0 else food._rgb('7CA64F'))
  b.tube([(0,-11,z) for z in np.linspace(-25,25,60)],1.1,W)
  for j in range(8):
   z=-21+j*6;b.tube([(0,-10,z),((-1)**j*8,-7,z+4)],.45,W)
  for j in range(6):
   x=(-1)**j*3;z=-17+j*7;b.box((x,-7,z),(5,4,5),food._rgb('AF743C'),angle=j*.45)
   b.box((-x,-3,z+2),(3,.4,8),W,angle=j*.3)
  b.tube([(-4,-6,-18),(3,-5,-8),(-3,-5,4),(4,-5,18)],.55,Y)
 elif k=='larb_salad':
  # Low loose mince and herb mound, no repeated large lettuce leaf silhouettes.
  a,i,c=palette
  for j in range(95):
   t=j*2.4;r=20*math.sqrt((j+.5)/95);x=r*math.cos(t);z=r*.7*math.sin(t);y=-12+(1-r/21)*6
   b.ball((x,y,z),(1.8,1,2.4),a if j%3 else i)
  for j in range(5):
   x=-17+j*8;z=(-1)**j*7;b.ring((x,-4,z),3.8,.45,food._rgb('B96C9D'))
  for j in range(9):
   t=j*2.4;x=15*math.cos(t);z=10*math.sin(t)
   # Small flattened mint leaves are a real ingredient, not a structural background.
   b.ball((x,-3,z),(3.5,.4,1.7),G);b.tube([(x-3,-2.4,z),(x+3,-2.4,z)],.16,W)
  b.wedge([(17,-17),(25,-13),(18,-7)],3,food._rgb('9EB951'),-12)
 else:
  def tracked_board(builder,*args,**kwargs):
   start=len(builder.parts);old.board(builder,*args,**kwargs);removed.extend(range(start,len(builder.parts)))
  namespace=dict(old.salad.__globals__);namespace['board']=tracked_board
  authored=types.FunctionType(old.salad.__code__,namespace,old.salad.__name__,old.salad.__defaults__,old.salad.__closure__)
  authored(b,k,*palette)
  # These indices come only from board(), never from geometric flatness or color.
  assert len(removed)==1,(k,removed)
  b.parts=[part for index,part in enumerate(b.parts) if index not in set(removed)]
 return b,removed

def geometry(spec,color,base_parts=None):
 if spec.key not in COLORS:return base_parts
 b,removed=_parts(spec,color);parts=b.finish(.60)
 xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
 for (v,ix),c,m,r in parts:
  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
 return out
