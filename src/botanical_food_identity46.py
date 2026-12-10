"""Two food identity fixes requested from the actual December GPU review."""
from types import MappingProxyType
import botanical_organs_meals46 as _current
_v2=_current._v2
COLORS=MappingProxyType({k:_current.COLORS[k] for k in ('tteokbokki','maki_roll')})
def geometry(spec,color,base_parts):
 p=_current.PALETTES[spec.key];mod=_v2._b02 if spec.key in _v2._b02.SUBJECTS else _v2._old
 raw=_v2.geometry(spec,_current._MARKER,mod.geometry(spec,_current._MARKER));parts=[]
 for mesh,c,m,r in raw:
  role=_current._role(spec,c);rr,g,b=map(float,c)
  if spec.key=='tteokbokki' and rr>g*1.5 and rr>b*1.4:role='body'
  if spec.key=='maki_roll' and g>rr*1.15 and g>b*1.1:role='body'
  parts.append((mesh,_current._rgb(p[role]),m,r))
 return parts
PALETTES={k:_current.PALETTES[k] for k in COLORS}
INTEGRATION={'candidate_only':True,'live_modules_changed':False,'reason':'December GPU: red sauce and dark green nori keep ingredient identity.'}
