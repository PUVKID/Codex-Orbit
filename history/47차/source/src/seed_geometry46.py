"""실제 시트 검토에 근거한 피칸 주름과 캐슈 곡면 보완."""
import math

def visual_override_geometry(spec,color):
    import numpy as np
    from calendar_renderer import sphere_mesh,_transformed
    from fruit_surface import surface_tube
    parts=[]
    def add(mesh,tint=color):parts.append((mesh,tint,0.,.78))
    def ball(p,s,tint=color):add(_transformed(sphere_mesh(1,24,16),p,s),tint)
    def tube(points,r,tint=color):add(surface_tube(points,r,False,20),tint)
    if spec.key=='cashew':
        # Analytic kidney curve, continuously rounded from the upper to lower tip.
        theta=np.linspace(-.62,3.82,121)
        pts=[(13*math.cos(t)+3*math.sin(t)*math.sin(t),16*math.sin(t)+2*math.cos(t),0) for t in theta]
        tube(pts,5.9)
        ball(pts[0],(5.9,5.9,5.9));ball(pts[-1],(5.9,5.9,5.9))
        for t in np.linspace(.4,2.8,5):
            tube([(13*math.cos(t)+3*math.sin(t)**2,16*math.sin(t)+2*math.cos(t),5.8),(13*math.cos(t+.12)+3*math.sin(t+.12)**2,16*math.sin(t+.12)+2*math.cos(t+.12),5.8)],.25,tuple(c*.7 for c in color))
    elif spec.key=='pecan':
        dark=tuple(c*.48 for c in color);light=tuple(min(1,c*1.12) for c in color)
        # Exposed kernel half: two major lobes, each with two long convoluted folds.
        for side in (-1,1):
            ball((side*6,0,-2),(7.3,27,4.7))
            for rib in range(2):
                pts=[]
                for y in np.linspace(-24,24,100):
                    taper=math.sqrt(max(.04,1-(y/27)**2))
                    x=side*(3.5+rib*5.1+1.5*math.sin(y*.57+rib))*taper
                    pts.append((x,y,3+1.3*math.cos(y*.57+rib)))
                tube(pts,2.15,light)
            # Branching transverse fissures break up the long folds into brain-like cells.
            for j in range(11):
                y=-22+j*4.4;taper=math.sqrt(max(.04,1-(y/27)**2))
                pts=[(side*(2+q*1.6)*taper,y+1.3*math.sin(q*.8+j),5.1+.3*math.cos(q)) for q in range(7)]
                tube(pts,.55,dark)
        tube([(0,y,3.8+.4*math.sin(y*.4)) for y in np.linspace(-25,25,90)],.8,dark)
    else:return None
    return parts

