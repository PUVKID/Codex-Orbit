"""Durian-only follow-up after actual GPU review: husk and flesh separation."""
import math
from types import MappingProxyType
from decade_botanical_b02_46 import _Builder
import botanical_inventory_shape46 as _shape
from botanical_visual46 import _copy_pose,_linear
COLORS=MappingProxyType({'durian':'#53682D'})
def geometry(spec,color,base_parts=None):
 if spec.key!='durian':raise KeyError(spec.key)
 shell=_linear('#53682D');spine=_linear('#6F5735');inner_husk=_linear('#C7BC8D');flesh=_linear('#F0DCA7');b=_Builder(shell);np=b.np
 for cx,cy,angle,scale in [(-16,3,-.40,.83),(15,1,.45,.86),(0,-11,0,.78)]:
  q=_Builder(shell);_shape._boat(q,(0,0,0),14,28,8,shell,inner_husk)
  # A substantial dark outer cut edge, anatomically separate from pale pith.
  for ss in (-1,1):
   pts=[(ss*13.8*math.cos(t),27.8*math.sin(t),1.2) for t in np.linspace(-math.pi/2,math.pi/2,70)]
   q.tube(pts,1.35,shell)
   for j in range(15):
    t=-1.35+j*.19;x=ss*14*math.cos(t);y=27*math.sin(t)
    q.tube([(x,y,.7),(x+ss*3.2,y+1.5,.5)],.75,spine)
  for j in range(4):
   y=-16+j*10;q.ball(((-1)**j*1.7,y,2),(6.0,8,3.7),flesh)
   q.tube([(-2,y-5,5.6),(-.5,y,6),(0,y+5,5.6)],.19,inner_husk)
  b.parts+=_copy_pose(q.finish(),(0,0,angle),(scale,scale,scale),(cx,cy,0))
 b.tube([(0,19,-4),(0,34,-4)],1.9,spine)
 parts=b.finish();xyz=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)/2;scale=66/max(hi-lo);out=[]
 for (v,ix),c,m,r in parts:
  v=v.copy();v[:,:3]=(v[:,:3]-center)*scale;out.append(((v,ix),c,m,r))
 return out
INTEGRATION={'candidate_only':True,'source_modules_modified':False,'new_material_count':0,'gpu_review_status':'pending_parent','reason':'Actual GPU: three yellow valves resembled a banana cluster. Dark olive husk, brown thorns, beige pith and cream arils now occupy separate physical parts.'}
