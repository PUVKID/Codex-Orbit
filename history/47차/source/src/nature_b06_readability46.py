"""41 existing biological subjects re-sculpted. Work overlay; new materials 0.
Frozen base and its other 83 meshes are never mutated.
"""
import math
import numpy as np
import decade_nature_b06_46 as B
from decade_nature46 import _Sculpt

REVISION='46.nature.b06.readability.1'
BRY={'Lunularia cruciata','Ricciocarpos natans','Conocephalum conicum','Pellia epiphylla','Blasia pusilla','Monoclea forsteri'}
COR={'Lobophytum pauciflorum','Sclerophytum flexibile','Heliopora coerulea','Millepora complanata'}
KEYS={k for k,r in B.RECORDS.items() if r['family']=='land_molluscs' or r['scientific_name'] in BRY|COR}
COLORS={k:B.COLORS[k] for k in KEYS}
SOURCE_INFO={k:B.SOURCE_INFO[k] for k in KEYS}

def unit(v):
    v=np.asarray(v,float);return v/max(np.linalg.norm(v),1e-12)

def sweep(s,points,width,height,c,closed=True):
    """Stable body loft. Up is projected world Y; never flipped axis frames."""
    p=np.asarray(points,float);t=np.gradient(p,axis=0);g=[]
    width=np.broadcast_to(width,(len(p),));height=np.broadcast_to(height,(len(p),))
    for i,(v,d) in enumerate(zip(p,t)):
        forward=unit(d);side=unit(np.cross(forward,[0,1,0]));up=unit(np.cross(side,forward))
        g.append([v+side*width[i]*math.cos(a)+up*height[i]*math.sin(a) for a in np.linspace(0,math.tau,25)])
    s.add(B.grid_mesh(g),c)
    if closed:
        for j in (0,-1):s.add(B.triangle_mesh([p[j]]+g[j],[(0,i,i+1) for i in range(1,len(g[j]))]),c)
    return np.asarray(g)

def path(points,n=65):
    p=B.curve(points,n);u=np.linspace(0,1,len(p));v=np.linspace(0,1,n)
    return np.array([np.interp(v,u,p[:,j]) for j in range(3)]).T

def finish(parts,pose):
    x,y,z=pose;cx,sx=math.cos(x),math.sin(x);cy,sy=math.cos(y),math.sin(y);cz,sz=math.cos(z),math.sin(z)
    rot=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
    for (v,ix),t,m,r in parts:v[:,:3]=v[:,:3]@rot.T;v[:,3:]=v[:,3:]@rot.T
    xyz=np.concatenate([x[0][0][:,:3] for x in parts]);lo=xyz.min(0);hi=xyz.max(0);scale=64/max(hi-lo)
    for (v,ix),t,m,r in parts:v[:,:3]=(v[:,:3]-(lo+hi)/2)*scale
    return parts

# radius, axial rise/radius, radial generating ellipse, axial ellipse, turns,
# whorl expansion per revolution, actual aperture type. Not independent donuts.
SHELLS={
'fire':(15,.35,.72,.70,3.3,2.6,'round'),
'trumpet_shell':(9,2.5,.47,.84,4.2,1.7,'trumpet'),
'uncoiled_shell':(10,1.3,.46,.63,3.4,2.,'free'),
'detached_tube':(14,.55,.64,.70,3.4,2.4,'tube'),
'winglip_shell':(15,.7,.65,.68,3.7,2.3,'wing'),
'roundlip_shell':(18,.35,.72,.72,3.8,2.4,'round'),
'ribbed_spire':(9,3.3,.45,.91,4.6,1.65,'narrow'),
'toothed_barrel':(10,2.5,.55,.91,4.1,1.65,'teeth3'),
'toothed_egg':(12,1.9,.62,.96,3.6,1.8,'teeth8'),
'left_spire':(7,5.5,.43,1.18,6.7,1.48,'left'),
'decollate':(11,3.7,.48,1.03,3.4,1.55,'cut'),
'striped_barrel':(13,2.7,.57,1.04,4.5,1.7,'barrel'),
'green_spire':(14,2.5,.57,.94,4.5,1.8,'oval'),
'painted_spire':(12,3.8,.49,1.08,5.7,1.6,'oval'),
'painted_globe':(19,.45,.75,.78,3.7,2.6,'round'),
'pinklip_oval':(20,1.65,.65,.91,3.8,2.,'pink'),
'amber_disc':(23,.10,.70,.44,4.,2.35,'low'),
'redlip_cone':(19,1.1,.65,.74,4.5,2.,'red'),
'giant_egg':(22,1.5,.67,.92,4.2,2.,'egg'),
'chalk_globe':(20,.55,.74,.76,4.1,2.2,'chalk'),
'hairy_disc':(19,.13,.68,.40,4.,2.4,'hair')}

def shell(s,f,a,b,c,center=(0,0,0),scale=1):
    if f=='uncoiled_shell':return whittenia(s,a,b,c)
    R,H,kr,ky,turns,q,kind=SHELLS[f];R*=scale;center=np.asarray(center,float)
    handed=-1 if kind=='left' else 1
    start=0.21 if kind=='cut' else .012
    theta=np.linspace(math.log(start)/math.log(q)*math.tau,0,280)
    rr=R*np.exp(theta*math.log(q)/math.tau)
    progress=np.linspace(0,1,len(rr))
    if kind in ('barrel','teeth3','teeth8'):
        # Pupiform shells have near-parallel body whorls and an obtuse summit.
        peak=.36 if kind=='barrel' else .43 if kind=='teeth3' else .65
        rr=R*(.025+.975*np.minimum(1,progress/peak)**.57)
    ang=theta*handed
    # A varying generating ellipse creates one connected conispiral shell wall.
    radial=np.array([np.cos(ang),np.zeros(len(ang)),np.sin(ang)]).T
    centers=radial*rr[:,None];centers[:,1]=H*(R-rr)
    if kind in ('barrel','teeth3','teeth8'):centers[:,1]=H*R*(1-progress)
    if kind in ('trumpet','tube','free'):
        u=np.clip((theta-theta[-1]+1.9)/1.9,0,1)
        if kind=='trumpet':centers+=np.c_[u*u*R*.9,-u*u*R*.75,u*u*R*.30]
        elif kind=='tube':centers+=np.c_[u*u*R*.45,u*u*R*.35,u*u*R*.55]
        else:
            # Whittenia's late growth leaves the original coil and changes axes.
            centers+=np.c_[R*u*np.sin(u*4.2),R*u*u*.5,R*u*u*1.6]
    grid=[];angles=np.linspace(0,math.tau,49)
    for j,(r,t,rad,ctr) in enumerate(zip(rr,theta,radial,centers)):
        lip=1+.16*max(0,1+ t/.16) if t>-.16 else 1
        rib=1+(.035*math.cos(t*30) if f in ('ribbed_spire','striped_barrel','trumpet_shell') else 0)
        grid.append([center+ctr+rad*(kr*r*math.cos(v)*rib*lip)+[0,ky*r*math.sin(v)*rib*lip,0] for v in angles])
    grid=np.asarray(grid)
    # Part-local pigment follows growth bands rather than rods floating above it.
    patches={}
    for j in range(len(theta)-1):
        for h in range(48):
            tint=a
            if f in ('painted_globe','painted_spire','painted_spire','green_spire','striped_barrel','giant_egg','hairy_disc'):
                band=(h in (7,8,9,26,27,28)) if f!='striped_barrel' else (j//6)%5==0
                if band:tint=b
                elif f=='painted_globe' and (j//12)%6==0:tint=c
            v=[grid[j,h],grid[j+1,h],grid[j+1,h+1],grid[j,h+1]]
            patches.setdefault(tuple(tint),[]).extend([v[0],v[1],v[2],v[0],v[2],v[3]])
    for tint,points in patches.items():s.add(B.triangle_mesh(points,np.arange(len(points)).reshape(-1,3)),tint)
    # Rolled aperture with a real open centre, inner wall and dark depth.
    outer=grid[-1];inner=center+centers[-1]+(outer-center-centers[-1])*.87
    inward=np.array([0,0,-R*.65*handed])
    deep=center+centers[-1]+(inner-center-centers[-1])*.58+inward
    for h in range(48):
        tint=b if kind in ('pink','red','wing','chalk') else c
        s.add(B.triangle_mesh([outer[h],outer[h+1],inner[h+1],inner[h]],[(0,1,2),(0,2,3)]),tint)
        s.add(B.triangle_mesh([inner[h],inner[h+1],deep[h+1],deep[h]],[(0,1,2),(0,2,3)]),tuple(np.asarray(c)*.55+np.asarray(b)*.18))
    # Recessed interior (not a white disk filling the mouth).
    s.add(B.triangle_mesh([center+centers[-1]+inward]+list(deep),[(0,h+1,h+2) for h in range(48)]),B.rgb('514236'))
    if kind in ('teeth3','teeth8','left'):
        teeth=1 if kind=='teeth3' else 8 if kind=='teeth8' else 2
        for j in range(teeth):
            t=(j+.3)*math.tau/teeth;p=center+centers[-1]+np.array([kr*R*.82*math.cos(t),ky*R*.82*math.sin(t),-.2])
            s.rod([p,p+np.array([-math.cos(t)*R*.22,-math.sin(t)*R*.20,.2])],R*.06,b)
    if kind=='wing':
        B.blade(s,[tuple(center+centers[-1]+[0,ky*R*.4,0]),tuple(center+centers[-1]+[R*.4,ky*R*1.1,0]),tuple(center+centers[-1]+[R*.8,ky*R*.7,0])],R*.32,b)
    if kind=='cut':
        top=grid[0];s.add(B.triangle_mesh([center+centers[0]]+list(top),[(0,h+1,h+2) for h in range(48)]),c)
    if kind=='hair':
        for j in range(100,275,11):
            for h in (2,8,15,21,29,36):
                p=grid[j,h];d=unit(p-center-centers[j]);s.rod([p,p+d*scale*2.4],.12*scale,b)
    return grid

def whittenia(s,a,b,c):
    """Connected irregular shell: protoconch, raised coil, body and tuba axes.
    Axes follow Liew & Clements 2020 diagnosis; not four separate torus props.
    """
    p=[np.zeros(3)];radii=[]
    stages=[(2.4,[0,1,0],.35,3.4,1.4),(.65,[0,.35,.94],3.4,4.3,1.1),(1.1,[.65,.76,0],4.3,6.5,1.6),(.65,[.25,.43,.87],6.5,7.1,1.3)]
    for turns,axis,r0,r1,pitch in stages:
        axis=unit(axis);u=unit(np.cross(axis,[1,.1,.3]));v=unit(np.cross(axis,u));n=int(turns*100)
        for j in range(n):
            t=(j+.5)/n;ang=t*turns*math.tau;r=r0*(r1/r0)**t;step=turns*math.tau/n
            p.append(p[-1]+(-u*math.sin(ang)+v*math.cos(ang))*r*step-axis*pitch*step/math.tau);radii.append(.48+r*.30)
    p=np.asarray(p);radii=np.r_[radii[0],radii];g=[];d=np.gradient(p,axis=0);normal=unit(np.cross(unit(d[0]),[0,1,.1]))
    for j in range(len(p)):
        tangent=unit(d[j]);normal=unit(normal-tangent*np.dot(normal,tangent));binormal=unit(np.cross(tangent,normal))
        rib=1+.045*math.cos(j*1.5)
        g.append([p[j]+(normal*math.cos(phi)+binormal*math.sin(phi))*radii[j]*rib for phi in np.linspace(0,math.tau,33)])
    s.add(B.grid_mesh(g),a);g=np.asarray(g);outer=g[-1];inner=p[-1]+(outer-p[-1])*.82;back=p[-1]-unit(d[-1])*3;deep=back+(inner-p[-1])*.65
    s.add(B.grid_mesh([outer,inner]),b);s.add(B.grid_mesh([inner,deep]),c)
    s.add(B.triangle_mesh([back]+list(deep),[(0,h+1,h+2) for h in range(32)]),B.rgb('514236'))
    return g

SLUG_PATHS={
'spotted_slug':[(-27,0,-6),(-15,3,-10),(0,5,-6),(16,5,3),(25,8,8)],
'leopard_slug':[(-27,0,0),(-16,1,-7),(-3,5,-9),(12,15,-7),(14,25,0)],
'banana_slug':[(-24,0,-6),(-22,4,10),(-7,7,14),(13,8,7),(25,13,-3)],
'triangle_slug':[(-24,0,0),(-12,2,-3),(0,4,-4),(12,6,-3),(23,9,0)],
'longtail_semi':[(-14,2,4),(-25,0,-8),(-13,0,-20),(8,2,-12),(16,6,4),(5,9,13)],
'tailcap_slug':[(-26,0,0),(-14,1,2),(0,4,6),(15,8,9),(25,12,4)],
'earcap_semi':[(-24,0,-7),(-14,3,-5),(0,7,0),(15,12,3),(25,14,9)],
'blind_slug':[(-24,0,5),(-12,2,10),(4,5,10),(19,10,1),(16,14,-12)],
'shield_slug':[(-21,0,-7),(-13,3,0),(0,5,4),(14,5,2),(23,6,-4)],
'worm_slug':[(-20,0,-14),(-7,5,-5),(-13,10,12),(2,16,16),(18,22,4)]}

def slug(s,f,a,b,c):
    p=path(SLUG_PATHS[f]);t=np.linspace(0,1,len(p));profile=np.sin(np.pi*(t*.90+.035))**.65
    w,h={'spotted_slug':(5.5,5),'leopard_slug':(4,5.5),'banana_slug':(8,8),'triangle_slug':(9,4.7),'longtail_semi':(3.6,3.9),'tailcap_slug':(4.2,5),'earcap_semi':(5,5.2),'blind_slug':(4.5,5.8),'shield_slug':(9.5,5.4),'worm_slug':(2.9,4)}[f]
    g=sweep(s,p,profile*w+.15,profile*h+.15,a)
    # Real sole edge is a connected broad skirt along the body, not two beads.
    sole=p.copy();sole[:,1]-=profile*h*.55
    sweep(s,sole,profile*(w+.45)+.15,profile*.50+.12,c)
    idx=int(len(p)*(.64 if f!='shield_slug' else .48));mantle=p[idx]+[0,h*.62,0]
    s.ell(mantle,(w*.92,h*.6,w*1.3),a if f!='earcap_semi' else c)
    # Per-species actual skin diagnostics and mantle silhouette.
    if f in ('spotted_slug','leopard_slug'):
        for j in range(9,len(p)-5,4):
            for phi in (.38,1.,1.75,2.5):
                k=int(phi/math.tau*24);v=g[j,k];s.ell(v,(.8, .35,1.1 if f=='leopard_slug' else .65),b)
    if f=='leopard_slug':
        ridge=[tuple(p[j]+[0,profile[j]*h,0]) for j in range(2,idx)];s.rod(ridge,.55,b)
    if f=='triangle_slug':
        j=idx;z=p[j,2];x=p[j,0];y=mantle[1]+h*.59
        s.rod([(x-7,y,z-3),(x+7,y,z-3),(x,y+.2,z+8),(x-7,y,z-3)],.75,b)
    if f=='banana_slug':
        # Close-up breathing pore on right mantle, with a deeply shaded centre.
        s.ell(mantle+[w*.7,.1,2],(1.2,1.4,.7),b);s.ell(mantle+[w*.7,.2,2.5],(.6,.7,.25),B.rgb('504731'))
    if f in ('tailcap_slug','earcap_semi','longtail_semi'):
        pos=p[13 if f=='tailcap_slug' else 29]+[0,h*.65,0]
        s.ell(pos,(4.1 if f=='tailcap_slug' else 6.1,1.1 if f=='tailcap_slug' else 2.5,3.2),b)
        B.tube(s,path([pos+[-3,.6,0],pos+[0,1.7,2],pos+[3,.6,0]],20),np.linspace(.5,.25,20),c,8)
    if f=='shield_slug':
        for j in range(9,53,4):
            for k in (1,5,9):s.ell(g[j,k],(.65,.5,.65),b)
    if f=='worm_slug':
        for j in range(8,55,4):s.rod([g[j,2],g[j,6],g[j,10]],.22,b)
    forward=unit(p[-1]-p[-4]);side=unit(np.cross(forward,[0,1,0]));head=p[-1]+forward*1.5+[0,h*.35,0]
    s.ell(head,(w*.64,h*.7,w*.62),a)
    for sign in (-1,1):
        tip=head+forward*(3 if f=='blind_slug' else 4)+side*sign*(2 if f=='blind_slug' else 4)+[0,3 if f=='blind_slug' else 8,0]
        s.rod(path([head+side*sign*w*.35,tip+[0,-2,0],tip],14),.56,a)
        if f!='blind_slug':s.ell(tip,(.8,.85,.8),B.rgb('27322E'))
        if f not in ('triangle_slug','blind_slug'):s.rod([head+side*sign*w*.4,head+forward*4+side*sign*3+[0,-1,0]],.38,c)

def land(s,f,a,b,c):
    if f in SLUG_PATHS:slug(s,f,a,b,c);return
    if f=='fire':
        shell(s,f,a,c,b,(-4,8,0),.84)
        p=path([(-25,-7,0),(-8,-5,0),(11,-2,1),(24,2,4)])
        v=np.linspace(0,1,len(p));sweep(s,p,1+4*np.sin(v*np.pi),1+3*np.sin(v*np.pi),b)
        for sign in (-1,1):
            tip=(28,15,4+sign*4);s.rod([(22,3,4+sign*2),tip],.7,b);s.ell(tip,(.8,.8,.8),a)
    else:shell(s,f,a,b,c)

def thallus(s,pts,width,c,ruffle=0,groove=True):
    p=path(pts,45);grid=[]
    for j,v in enumerate(p):
        d=unit(p[min(j+1,44)]-p[max(j-1,0)]);side=unit(np.cross(d,[0,1,0]));t=j/44
        w=width*(.58+.42*math.sin(t*math.pi*.88))*(1-.20*t**8)
        grid.append([v+side*w*u+[0,.65*u*u+ruffle*(abs(u)**3)*math.sin(t*math.pi*9+u*2),0] for u in np.linspace(-1,1,13)])
    s.add(B.grid_mesh(grid),c);under=np.asarray(grid).copy();under[:,:,1]-=.45;s.add(B.grid_mesh(under),tuple(np.asarray(c)*.58))
    if groove:s.rod(p+[0,.15,0],.21,tuple(np.asarray(c)*.55))
    return np.asarray(grid)

def bryo(s,f,a,b,c):
    if f=='crescent':
        # Creeping, forked rounded thalli, crescent-shaped gemma receptacles.
        for pts,w in [([(-20,0,-9),(-5,1,-4),(11,2,-12),(23,2,-13)],5),([(-5,1,-4),(4,2,7),(17,3,13)],5.5),([(-20,0,-9),(-22,1,3),(-14,2,14)],4.7)]:thallus(s,pts,w,a)
        for x,z in [(-5,-4),(7,7),(-19,1)]:
            arc=[(x+3*math.cos(t),4,z+3*math.sin(t)) for t in np.linspace(.10,math.pi-.10,25)]
            s.rod(arc,.7,b)
            for j in range(6):s.ell((x-2+j*.8,3.1,z+.6),( .4,.35,.4),c)
    elif f=='floating_heart':
        # Floating bilobed rosette; violet ribbon-like ventral scales hang below.
        for j in range(5):
            t=j*math.tau/5
            for sign in (-1,1):
                e=np.array([math.cos(t),0,math.sin(t)]);v=np.cross(e,[0,1,0]);start=e*3;mid=e*11+v*sign*3;tip=e*18+v*sign*4
                thallus(s,[start,mid+[0,2,0],tip+[0,1,0]],4.7,a,groove=False)
            for q in range(3):
                start=e*(8+q*3);B.blade(s,[start,start+[0,-9,0],start+[3,-19+q*2,1]],1.3,c)
    elif f=='snakeskin':
        for pts,w in [([(-24,0,-8),(-7,1,-7),(5,2,-17),(23,4,-18)],6),([(-7,1,-7),(6,3,2),(25,5,3)],7),([(-24,0,-8),(-19,2,10),(-4,4,20)],6)]:
            g=thallus(s,pts,w,a)
            # Reticulate polygonal chambers with central air pores, on thallus.
            for j in range(5,40,5):
                for h in (3,7,10):
                    v=g[j,h]+[0,.3,0];s.rod([v+[-1.1,0,-.8],v+[1.1,0,-.8],v+[1.5,0,.7],v+[0,0,1.5],v+[-1.1,0,-.8]],.15,b);s.ell(v,(.28,.16,.28),c)
    elif f=='fan_thallus':
        # Pellia: a wrinkled spreading fan of irregular, translucent ribbons.
        for j,(x,z,ang) in enumerate([(-12,-5,-.8),(2,0,.1),(13,3,.9)]):
            for sign in (-1,1):thallus(s,[(x-9,0,z-9),(x,2,z),(x+10+sign*5,1,z+14+sign*5)],6.8,a if j%2 else b,2.6)
    elif f=='flask':
        # Small repeatedly forked thallus with flask-shaped gemma receptacles.
        for j in range(4):
            x=-20+j*12;thallus(s,[(x,0,-8),(x+4,1,2),(x+8,2,11)],3.2,a,1.0)
            thallus(s,[(x+3,1,0),(x-2,2,8),(x-4,2,14)],2.7,a)
            pos=(x+3,3,1);s.ell(pos,(2.2,3.3,2.1),b);B.cup(s,(x+3,5,1),.75,4,b,c)
            for z in (6,10):s.ell((x+2,1.7,z),(1,.7,1),B.rgb('214E4B'))
    elif f=='broad_tongue':
        # Monoclea: large, smooth overlapping lobes with broad rounded margins.
        thallus(s,[(-26,0,-12),(-6,2,-7),(19,4,-5)],12,a,1.2)
        thallus(s,[(-11,1,-5),(-2,4,9),(17,6,17)],11.3,b,1.6)
        thallus(s,[(-23,0,-5),(-24,3,10),(-12,5,22)],8,a,1.1)
        # Recessed reproductive cavity near the broad leading margin.
        s.ell((12,5.3,-5),(4,.35,1.1),c)

def sheet(s,rows,c,thick=.8):
    g=np.asarray(rows,float);s.add(B.grid_mesh(g),c);back=g.copy();back[:,:,2]-=thick;s.add(B.grid_mesh(back),tuple(np.asarray(c)*.62))
    for edge in (g[0],g[-1],g[:,0],g[:,-1]):s.rod(edge,.4,c)

def coral(s,f,a,b,c):
    if f=='hand_leather':
        # Lobophytum: continuous saddle/leather lobes, short folded ridges.
        rows=[]
        for v in np.linspace(-1,1,31):
            rows.append([(26*u,2+10*u*u+4*math.sin(v*4+u*2),18*v+3*math.sin(u*5)) for u in np.linspace(-1,1,43)])
        s.add(B.grid_mesh(rows),a)
        for x,z,h in [(-19,-5,10),(-7,8,13),(8,-6,9),(20,9,7)]:
            sweep(s,path([(x,2,z),(x-3,8,z+2),(x-2,8+h,z+5)],30),np.linspace(4.7,3.2,30),np.linspace(3.4,2.8,30),a)
        for j in range(70):
            x=23*math.sin(j*2.399)*math.sqrt((j+1)/70);z=15*math.cos(j*2.399)*math.sqrt((j+1)/70);y=2+10*(x/26)**2+4*math.sin(z/18*4+x/26*2)
            s.ell((x,y+.5,z),(.45,.5,.45),b)
    elif f=='soft_fingers':
        # Flexible tree-like soft coral, with slender lateral branch systems.
        B.tube(s,path([(-15,-26,0),(-13,-8,0),(0,8,0),(14,22,3)]),np.linspace(5,1.8,65),a)
        for i,(x,y,z,dx,dy,dz) in enumerate([(-13,-10,0,-16,11,2),(-6,0,0,-8,23,7),(1,8,0,18,1,-9),(9,17,3,12,16,6),(-8,-3,0,10,9,17)]):
            pp=path([(x,y,z),(x+dx*.7,y+dy*.45,z+dz*.5),(x+dx,y+dy,z+dz)],35);B.tube(s,pp,np.linspace(2.8,.8,35),b if i%2 else a)
            for sign in (-1,1):
                p=pp[19];tip=p+[sign*6,10,sign*4];B.tube(s,path([p,tip+[0,-3,0],tip],22),np.linspace(1.4,.45,22),a)
    elif f=='blue_blades':
        # Blue coral's thick fused calcified columns/plates; broken blue skeleton.
        s.ell((-5,-22,0),(14,7,10),c)
        for j,(x,z,h,w) in enumerate([(-17,0,29,9),(-2,-6,44,10),(11,3,35,8)]):
            rows=[]
            for t in np.linspace(0,1,31):rows.append([(x+w*u+4*t*t,-23+h*t,z+4*math.sin(u*2+t*3)) for u in np.linspace(-1,1,19)])
            sheet(s,rows,a,2.3)
            # Blue exposed calcareous growth margin, brown living tissue face.
            s.rod(rows[-1],1.0,b)
            for q in range(22):
                t=(q+1)/24;u=math.sin(q*2.399)*.8;p=(x+w*u+4*t*t,-23+h*t,z+4*math.sin(u*2+t*3)+.5);s.ell(p,(.45,.5,.45),c)
        s.rod([(-12,-8,1),(3,-3,2),(14,-5,3)],3,a)
    elif f=='fire_blades':
        # Fire coral: broad bent fan, connected blade network, blunt growing edge.
        for j,(z,yaw,w,h) in enumerate([(-5,-.3,26,39),(8,.65,20,29)]):
            rows=[]
            for t in np.linspace(0,1,33):
                rows.append([(u*w*(.30+.70*t),-23+h*t+2*math.cos(u*5)*t,z+math.sin(u*yaw*3)*7+4*t*t) for u in np.linspace(-1,1,45)])
            sheet(s,rows,a,1.4);s.rod(rows[-1],.65,b)
            for q in range(55):
                t=.12+.86*((q*.618)%1);u=math.sin(q*2.399)*.9;p=(u*w*(.3+.7*t),-23+h*t+2*math.cos(u*5)*t,z+math.sin(u*yaw*3)*7+4*t*t+.3);s.ell(p,(.3,.35,.3),c)

POSES={
'spotted_slug':(.65,.3,-.2),'leopard_slug':(.2,-.7,.1),'banana_slug':(.8,-.4,.25),'triangle_slug':(1.0,.1,-.12),
'longtail_semi':(.8,.45,-.25),'tailcap_slug':(.3,-.5,-.08),'earcap_semi':(.4,.8,.2),'blind_slug':(.9,-.1,.1),'shield_slug':(.85,-.6,-.15),'worm_slug':(.2,.3,-.35),
'crescent':(.9,.15,-.1),'floating_heart':(.5,-.4,.15),'snakeskin':(.85,-.25,.12),'fan_thallus':(.65,.45,-.2),'flask':(.75,-.3,.1),'broad_tongue':(.7,.2,.05),
'hand_leather':(.55,-.3,.1),'soft_fingers':(.05,.4,-.12),'blue_blades':(.15,-.3,.1),'fire_blades':(.12,.4,-.1),
'amber_disc':(.95,-.35,.2),'hairy_disc':(.8,.4,-.15),'painted_globe':(.25,-.3,.15),'pinklip_oval':(.1,-.15,-.28),'giant_egg':(.3,.2,.3),'left_spire':(.0,2.8,.3),'decollate':(.15,-.3,.2),'trumpet_shell':(.3,-.6,-.2),'uncoiled_shell':(.6,.25,.15),'detached_tube':(.4,-.4,-.2)}

def geometry(spec,color,base_parts=None):
    if spec.key not in KEYS:return base_parts if base_parts is not None else B.geometry(spec,color)
    row=B.RECORDS[spec.key];f=row['form'];a,b,c=map(B.rgb,row['palette']);s=_Sculpt(a)
    if row['family']=='land_molluscs':land(s,f,a,b,c)
    elif row['family']=='bryophytes':bryo(s,f,a,b,c)
    else:
        if f=='blue_blades':a,b,c=map(B.rgb,['8E815B','4185B4','C1B78D'])
        coral(s,f,a,b,c)
    return finish(s.parts,POSES.get(f,(.15,-.25,0)))
