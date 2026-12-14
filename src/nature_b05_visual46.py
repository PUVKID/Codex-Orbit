"""Work-only b05 visual rebuild; frozen subject identities remain unchanged."""
import math
from types import MappingProxyType
import numpy as np
import decade_nature_b05_46 as B

REVISION='46.b05.rocks.spatial.1'
COLORS=MappingProxyType(dict(B.COLORS))
_READABLE_ATOM_COLORS=dict(B.ATOM_COLORS)
_READABLE_ATOM_COLORS[6]='#889193'

def smooth_union(a,b,k=1.2):
    h=np.maximum(k-np.abs(a-b),0)/k
    return np.minimum(a,b)-h*h*k*.25

def implicit_mesh(positive,negative=(),resolution=38,planes=()):
    """Closed CSG surface, using local marching tetrahedra without dependencies.

    Ellipsoids are (x,y,z,rx,ry,rz,angle_z). Positive anatomical volumes blend;
    negative volumes make actual cavities and foramina, not dark painted dots.
    """
    pp=np.array([p[:6] for p in positive],float)
    ext=pp[:,3:].copy()
    for j,p in enumerate(positive):
        a=p[6] if len(p)>6 else 0;rx,ry=p[3:5]
        ext[j,0]=math.sqrt((rx*math.cos(a))**2+(ry*math.sin(a))**2);ext[j,1]=math.sqrt((rx*math.sin(a))**2+(ry*math.cos(a))**2)
    lo=(pp[:,:3]-ext).min(0)-3;hi=(pp[:,:3]+ext).max(0)+3
    axes=[np.linspace(lo[i],hi[i],resolution) for i in range(3)]
    xx,yy,zz=np.meshgrid(*axes,indexing='ij');field=np.full(xx.shape,1e5)
    def distance(p):
        x,y,z,rx,ry,rz=p[:6];a=p[6] if len(p)>6 else 0
        dx=(xx-x)*math.cos(a)+(yy-y)*math.sin(a);dy=-(xx-x)*math.sin(a)+(yy-y)*math.cos(a)
        power=p[7] if len(p)>7 else 2
        return ((np.abs(dx/rx)**power+np.abs(dy/ry)**power+np.abs((zz-z)/rz)**power)**(1/power)-1)*min(rx,ry,rz)
    for p in positive:field=smooth_union(field,distance(p))
    for p in negative:field=np.maximum(field,-distance(p))
    for nx,ny,nz,d in planes:field=np.maximum(field,(xx*nx+yy*ny+zz*nz-d)/math.sqrt(nx*nx+ny*ny+nz*nz))
    field+=.000071
    grads=np.stack(np.gradient(field,*[a[1]-a[0] for a in axes]),axis=-1)
    coords=np.stack((xx,yy,zz),axis=-1)
    corners=[(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)]
    cv=[];cp=[];cg=[]
    n=resolution-1
    for x,y,z in corners:
        sl=(slice(x,x+n),slice(y,y+n),slice(z,z+n));cv.append(field[sl].reshape(-1));cp.append(coords[sl].reshape(-1,3));cg.append(grads[sl].reshape(-1,3))
    cv=np.stack(cv,1);cp=np.stack(cp,1);cg=np.stack(cg,1);triangles=[];normals=[]
    for tet in [(0,5,1,6),(0,1,2,6),(0,2,3,6),(0,3,7,6),(0,7,4,6),(0,4,5,6)]:
        vals=cv[:,tet];code=np.sum((vals<0)*np.array([1,2,4,8]),axis=1)
        for mask in range(1,15):
            ids=np.flatnonzero(code==mask)
            if not len(ids):continue
            inside=[j for j in range(4) if mask&(1<<j)];outside=[j for j in range(4) if not mask&(1<<j)]
            if len(inside)==1:edges=[(inside[0],o) for o in outside];faces=[(0,1,2)]
            elif len(inside)==3:edges=[(outside[0],o) for o in inside];faces=[(0,1,2)]
            else:
                a,b=inside;c,d=outside;edges=[(a,c),(a,d),(b,c),(b,d)];faces=[(0,1,2),(1,3,2)]
            ep=[];en=[]
            for a,b in edges:
                aa=tet[a];bb=tet[b];fa=cv[ids,aa];fb=cv[ids,bb];t=fa/(fa-fb)
                ep.append(cp[ids,aa]+t[:,None]*(cp[ids,bb]-cp[ids,aa]));en.append(cg[ids,aa]+t[:,None]*(cg[ids,bb]-cg[ids,aa]))
            ep=np.stack(ep,1);en=np.stack(en,1)
            for face in faces:
                q=ep[:,face,:].copy();nn=en[:,face,:].copy();fc=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]);flip=np.sum(fc*nn.mean(1),1)<0
                q[flip]=q[flip][:,[0,2,1]];nn[flip]=nn[flip][:,[0,2,1]]
                good=np.linalg.norm(fc,axis=1)>1e-10
                triangles.append(q[good]);normals.append(nn[good])
    pos=np.concatenate(triangles).reshape(-1,3);nor=np.concatenate(normals).reshape(-1,3);length=np.linalg.norm(nor,axis=1);nor/=np.maximum(length[:,None],1e-12)
    return np.column_stack((pos,nor)).astype('f4'),np.arange(len(pos),dtype='u4')

def e(x,y,z,rx,ry,rz,a=0):return (x,y,z,rx,ry,rz,a)

def bone_volumes(f):
    # Each list follows that bone's particular landmarks and articular surfaces.
    if f=='mandible':
        p=[e(0,-20,7,17,6,5),e(-18,-14,3,7,9,5,-.3),e(18,-14,3,7,9,5,.3),e(-24,4,0,4,18,4),e(24,4,0,4,18,4),e(-24,22,0,6,4,5),e(24,22,0,6,4,5),e(-17,9,1,3,10,3,-.4),e(17,9,1,3,10,3,.4)];n=[]
    elif f=='hyoid':p=[e(0,-7,6,10,4,5),e(-13,-2,2,12,2.5,3,-.55),e(13,-2,2,12,2.5,3,.55),e(-22,7,-2,8,1.8,2,-.65),e(22,7,-2,8,1.8,2,.65)];n=[]
    elif f=='clavicle':p=[e(-21,0,0,10,3.4,3,.3),e(-7,5,1,11,2.9,3,.1),e(9,0,0,12,2.7,3,-.4),e(23,-5,-1,10,3.3,3),e(-29,-4,0,4,4,4),e(29,-3,0,4,4,4)];n=[]
    elif f=='scapula':p=[e(-10,5,0,18,18,4),e(-7,-12,0,10,15,3),e(11,12,0,13,8,4),e(-8,10,4,20,2.5,3),e(21,10,1,5,8,5),e(15,22,5,8,3,4)];n=[e(-8,-1,5,15,17,3.5),e(-13,19,4,13,7,2.5),e(25,9,2,4,6,4)]
    elif f=='sternum':p=[e(0,21,0,13,9,4),e(0,0,0,7,21,4),e(0,-24,0,3,8,2)];n=[e(-11,8,0,5,4,8),e(11,8,0,5,4,8)]
    elif f=='rib':
        pts=[(26,13),(20,23),(4,27),(-15,19),(-24,4),(-22,-12),(-11,-23),(5,-26)];p=[e(x,y,0,4.5,3,3) for x,y in pts]
        for a,b in zip(pts,pts[1:]):
            x,y=(np.array(a)+b)*.5;d=np.array(b)-a;p.append(e(x,y,0,np.linalg.norm(d)*.6,2.5,2.5,math.atan2(d[1],d[0])))
        n=[]
    elif f=='humerus':p=[e(0,0,0,3.6,23,4),e(-5,24,0,8,7,7),e(6,20,0,4.7,6,5),e(-5,-25,0,5,4,5),e(4,-25,0,6,4,6)];n=[e(0,-17,5,3,4,4)]
    elif f=='radius':p=[e(0,3,0,2.8,21,3),e(-3,-21,0,6,8,5),e(0,24,0,5,3,5),e(-8,-27,0,2,5,2)];n=[e(0,26,0,3.5,2,3.5)]
    elif f=='ulna':p=[e(-2,-3,0,3,25,3),e(-5,24,0,6,9,5),e(1,16,0,4,6,4),e(0,-28,0,2.4,3,2.4)];n=[e(2,25,2,5,5,6)]
    elif f=='sacrum':p=[e(0,11,0,19,16,6),e(0,-7,2,12,16,5),e(0,-22,4,6,9,4),e(-20,20,0,7,9,5),e(20,20,0,7,9,5)];n=[e(q*(13-j*2),16-j*10,0,2.5,3,12) for q in [-1,1] for j in range(4)]+[e(0,4,8,14,24,3)]
    elif f=='coccyx':p=[e(0,19,0,10,7,5),e(0,5,2,7,8,4),e(0,-8,4,4.5,7,3),e(0,-19,6,2.7,6,2),e(-7,26,0,2.3,6,2),e(7,26,0,2.3,6,2)];n=[]
    elif f=='femur':p=[e(1,0,0,4,25,4.5,.05),e(-7,22,0,10,4.5,4,.45),e(-14,27,0,7,7,7),e(6,22,0,5,7,5),e(-4,-26,0,6,5,6),e(7,-26,0,6,5,6)];n=[e(1,-25,5,2.8,5,3)]
    elif f=='patella':p=[e(0,8,0,17,18,7),e(0,-11,0,8,14,5)];n=[e(-8,8,-7,8,16,2),e(8,8,-7,8,16,2)]
    elif f=='tibia':p=[e(0,0,0,4.5,24,4),e(0,24,0,11,6,6),e(1,15,4,4,5,3),e(1,-24,0,6,5,5),e(-5,-28,0,2.8,5,3)];n=[e(0,28,0,3,2,9)]
    elif f=='fibula':p=[e(-1,0,0,1.8,27,2),e(-1,26,0,3.5,5,3),e(-3,-27,0,3,7,3)];n=[]
    elif f=='talus':p=[e(0,4,0,14,10,12),e(14,-1,2,12,6,8,-.5),e(24,-9,4,8,7,8),e(-14,0,0,5,7,7)];n=[e(0,16,0,10,6,15),e(9,0,10,5,5,3)]
    elif f=='calcaneus':p=[e(-14,-4,0,15,14,10),e(4,1,0,18,10,9),e(12,13,0,10,6,8),e(7,0,10,11,4,4)];n=[e(-4,11,6,8,7,6),e(5,-13,1,12,5,14)]
    elif f=='navicular':p=[e(0,-4,0,21,8,9),e(-21,-2,1,6,7,6)];n=[e(1,7,1,16,8,11)]
    elif f=='cuboid':p=[e(0,0,0,20,18,12),e(-9,9,0,11,9,9)];n=[e(0,-8,12,21,3,4,.1),e(22,8,0,7,15,15)]
    elif f=='scaphoid':p=[e(-16,-6,0,10,8,7,.4),e(-5,5,0,10,5,6,.7),e(9,11,0,12,8,8),e(-15,-11,5,4,4,4)];n=[e(0,-6,4,10,7,5)]
    elif f=='lunate':p=[e(0,0,0,20,23,10)];n=[e(10,1,0,19,16,17),e(-20,24,0,10,6,14),e(-20,-24,0,10,6,14)]
    elif f=='triquetrum':p=[e(-3,0,0,17,18,10),e(8,-8,0,14,9,9)];n=[e(17,18,0,17,10,14),e(-18,-16,0,10,7,14),e(-5,-2,12,8,9,3)]
    elif f=='pisiform':p=[e(0,0,0,11,15,10)];n=[e(0,1,-10,8,12,3)]
    elif f=='trapezium':p=[e(0,0,0,18,19,11),e(-13,-9,4,5,6,5)];n=[e(0,20,0,22,7,12),e(0,17,8,12,7,8),e(-7,-9,12,13,3,4)]
    elif f=='trapezoid':p=[e(0,0,0,17,17,10),e(7,-10,0,12,8,9)];n=[e(-20,16,0,12,12,14),e(18,19,0,8,10,14),e(0,-19,6,16,5,6)]
    elif f=='capitate':p=[e(0,16,0,12,13,11),e(0,-1,0,7,15,7),e(0,-19,0,14,9,10)];n=[e(13,0,7,9,10,6),e(-13,0,7,9,10,6)]
    elif f=='hamate':p=[e(0,-1,0,18,19,10),e(5,3,10,4,10,5),e(11,12,15,6,4,5)];n=[e(17,22,0,13,10,15),e(-21,21,0,12,10,15),e(14,7,19,5,5,5)]
    elif f=='atlas':p=[e(0,0,0,26,4.5,19),e(-18,2,0,7,6,9),e(18,2,0,7,6,9),e(-28,0,0,6,3,4),e(28,0,0,6,3,4)];n=[e(0,0,0,16,15,11)]
    elif f=='axis':p=[e(0,-10,0,21,4,16),e(0,-8,10,11,8,8),e(0,9,7,5,15,5),e(0,-10,-20,3,4,11),e(-13,-4,3,6,4,7),e(13,-4,3,6,4,7)];n=[e(0,-10,-3,11,14,7)]
    elif f=='sphenoid':p=[e(0,3,0,9,10,7),e(-17,14,0,14,10,4,-.3),e(17,14,0,14,10,4,.3),e(-11,-15,0,4,15,3),e(11,-15,0,4,15,3)];n=[e(-15,2,0,2,3,12),e(15,2,0,2,3,12),e(-8,17,4,8,5,2),e(8,17,4,8,5,2)]
    elif f=='ethmoid':
        p=[e(0,4,0,2.7,29,3),e(-11,-2,0,7,15,7),e(11,-2,0,7,15,7),e(0,11,0,21,2.8,9)]
        n=[e(q*(8+j*5),11,0,1.5,8,1.8) for q in [-1,1] for j in range(3)]+[e(q*13,-6,5,4,9,6) for q in [-1,1]]
    else:raise KeyError(f)
    return p,n

def bone(spec,color):
    f=B.RECIPES[spec.key][1];p,n=bone_volumes(f);s=B.S(color);s.add(implicit_mesh(p,n),color)
    # Retain only anatomically placed cartilage surfaces, never flat body plates.
    i=[r[0] for r in B.BONES].index(spec.key);cart=B.rgb(B.BONE_PALETTES[i][2])
    for part in B.geometry(spec,color):
        if tuple(part[1])==cart:s.parts.append(part)
    poses={'mandible':(.18,.3,0),'hyoid':(.55,.1,-.15),'clavicle':(.2,.2,-.2),'scapula':(.18,.34,-.1),'sternum':(.1,.2,-.16),'rib':(.2,.3,-.35),'humerus':(.1,.2,-.52),'radius':(.42,.15,.45),'ulna':(.1,.35,-.16),'sacrum':(.30,.25,.06),'coccyx':(.05,.65,-.2),'femur':(.1,-.25,.18),'patella':(.12,.72,.2),'tibia':(.14,.35,-.15),'fibula':(.1,.4,-.43),'talus':(.4,.4,-.12),'calcaneus':(.12,-.25,.1),'navicular':(-.15,.4,.2),'cuboid':(.2,.65,-.3),'scaphoid':(.15,.4,.45),'lunate':(.1,.3,-.1),'triquetrum':(.15,.65,.45),'pisiform':(.1,.3,-.35),'trapezium':(.35,.4,.2),'trapezoid':(.2,-.4,-.25),'capitate':(.1,.5,.25),'hamate':(.2,-.4,-.22),'atlas':(.65,.1,.15),'axis':(.35,.3,-.1),'sphenoid':(.15,.25,-.1),'ethmoid':(.3,.4,.1)}
    for axis,a in enumerate(poses[f]):
        c=math.cos(a);sn=math.sin(a);mat=np.eye(3);u=(axis+1)%3;vv=(axis+2)%3;mat[u,u]=c;mat[vv,vv]=c;mat[u,vv]=-sn;mat[vv,u]=sn
        for (vertices,ix),t,m,r in s.parts:
            vertices[:,:3]=vertices[:,:3]@mat.T;vertices[:,3:]=vertices[:,3:]@mat.T
    return s.parts

# Each molecule gets an authored representation, not a key-based colour hash.
MOLECULE_STYLES=[
('space',(15,-25,12)),('space',(0,30,64)),('hybrid',(0,-22,-28)),('space',(30,20,-15)),
('sticks',(20,36,40)),('wire',(30,-15,-15)),('functional',(14,35,75)),('space',(30,12,20)),
('hybrid',(-20,30,-35)),('sticks',(15,-35,55)),('heavy_surface',(30,-15,25)),('hybrid',(25,30,-25)),
('functional',(-20,25,70)),('ring_surface',(28,12,-20)),('wire',(22,-35,-45)),('hybrid',(-22,35,15)),
('functional',(35,-10,55)),('ring_surface',(15,25,-55)),('space',(-28,35,22)),('space',(25,-15,-35)),
('heavy_surface',(32,18,55)),('ring_surface',(-22,20,8)),('sticks',(25,-35,-36)),('space',(30,20,48)),
('hybrid',(-20,40,68)),('functional',(24,-30,35)),('heavy_surface',(30,10,-35)),('space',(-24,26,42)),
('hybrid',(25,-28,-25)),('wire',(30,32,55)),('ring_surface',(25,-12,30))]

def molecule(spec,color):
    i=[r[0] for r in B.MOLECULES].index(spec.key);mode,angles=MOLECULE_STYLES[i];cid=str(B.RECIPES[spec.key][1]);d=B.MOLECULE_DATA[cid];xyz=np.array(d['xyz'],float);xyz-=xyz.mean(0)
    _,_,rot=np.linalg.svd(xyz,full_matrices=True)
    if np.linalg.det(rot)<0:rot[-1]*=-1
    xyz=xyz@rot.T
    for axis,degrees in enumerate(angles):
        a=math.radians(degrees);c=math.cos(a);s=math.sin(a);mat=np.eye(3);u=(axis+1)%3;v=(axis+2)%3;mat[u,u]=c;mat[v,v]=c;mat[u,v]=-s;mat[v,u]=s;xyz=xyz@mat.T
    s=B.S(color)
    preview_scale=62/(max(np.ptp(xyz*5,axis=0))+14)
    for j,(p,el) in enumerate(zip(xyz,d['elements'])):
        col=B.rgb(_READABLE_ATOM_COLORS.get(el,'#A276A8'));r=B.ATOM_RADII.get(el,.5)
        if mode=='space':r*=2.5
        elif mode=='heavy_surface':r*=2.25 if el!=1 else .7
        elif mode=='sticks':r*=.48
        elif mode=='wire':r*=.30 if el in (1,6) else 1.4
        elif mode=='functional':r*=1.65 if el not in (1,6) else .4
        elif mode=='ring_surface':r*=2 if el==6 and p[0]<0 else .7
        else:r*=1.75 if p[0]<0 else .6
        r=max(r,(.72 if el==1 else 1.05)/(5*preview_scale))
        s.ell(tuple(p*5),(r*5,r*5,r*5),col)
    for a,b,order in d['bonds']:
        aa=xyz[a]*5;bb=xyz[b]*5;mid=(aa+bb)*.5;axis=bb-aa;basis=np.eye(3)[np.argmin(np.abs(axis))];side=np.cross(axis,basis);side/=np.linalg.norm(side)
        radius=.62/preview_scale
        separation=.95/preview_scale
        for off in ([0] if order==1 else [-separation,separation]):
            z=side*off
            s.rod([tuple(aa+z),tuple(mid+z)],radius,B.rgb(_READABLE_ATOM_COLORS.get(d['elements'][a],'#A276A8')))
            s.rod([tuple(mid+z),tuple(bb+z)],radius,B.rgb(_READABLE_ATOM_COLORS.get(d['elements'][b],'#A276A8')))
    return s.parts

ROCK_SHAPES=[
    # Each body is a different fractured volume, not a universal flat plaque.
    [(0,0,0,29,27,16,0,4)],[(0,1,0,24,30,15,.18,3)],[(0,0,0,25,29,18,-.25,4)],
    [(0,0,0,28,24,19,0,2)],[(0,0,0,30,24,13,.25,4)],[(0,0,0,22,30,17,-.15,4)],
    [(0,0,0,29,27,19,0,3)],[(0,0,0,30,22,13,-.35,2.8)],[(0,0,0,22,30,12,.1,3)],
    [(0,0,0,27,25,19,-.2,2.7)],[(0,0,0,30,24,14,-.25,3)],[(0,0,0,25,29,10,.35,3)],
    [(0,0,0,30,25,7,.1,2.8)],[(0,0,0,27,29,5,-.1,4),(-3,-2,-5,25,26,5,0,4)],
    [(0,0,0,24,30,17,-.1,3)],[(0,0,0,28,24,20,.3,2.5)],[(0,0,0,21,31,14,.35,4)],
    [(0,0,0,28,26,18,-.2,2.5)],[(0,0,0,30,24,15,0,2.8)],[(0,0,0,26,28,16,.3,4)],
    [(0,0,0,30,25,17,0,3)],[(0,0,0,30,22,10,-.32,4)],[(0,0,0,27,27,21,0,2.3)],
    [(0,0,0,29,24,16,.25,3)],[(0,0,0,24,29,15,-.15,3)],[(0,0,0,25,28,20,0,2)],
    [(0,0,0,28,25,17,.25,3)],[(0,0,0,22,30,17,-.2,4)],[(0,0,0,30,23,15,-.25,2.7)],
    [(0,0,0,23,29,18,.15,3)],[(0,0,0,29,25,18,0,2.7)],
]
ROCK_CUTS=[
    [(1,.6,0,35),(-1,-.3,0,30)],[(1,-.5,0,28),(-1,.9,0,34)],[(1,.5,.2,30),(-.4,1,0,30)],
    [(-1,.5,0,30),(1,.9,0,34)],[(.4,1,0,29),(-1,-.6,0,32)],[(1,.4,0,25),(-.6,1,0,29)],
    [(1,.9,0,35),(-1,-.3,0,28)],[(1,-.5,0,31),(-.3,1,0,24)],[(1,.7,0,27),(-1,.3,0,24),(.1,-1,0,28)],
    [(-1,.3,0,27),(1,.7,0,31)],[(1,-.7,0,34),(-.5,1,0,29)],[(1,.7,0,29),(-1,.2,0,24)],
    [(1,-.5,0,30),(-1,.4,0,31)],[(1,.2,0,26),(-.6,1,0,27)],[(1,.5,0,28),(-1,.8,0,31)],
    [(1,.4,0,32),(-1,-.6,0,31)],[(1,.6,0,28),(-1,.2,0,22)],[(1,-.7,0,32),(-1,.5,0,31)],
    [(1,.9,0,34),(-1,.2,0,31)],[(1,.6,0,30),(-1,.7,0,31)],[(1,-.5,0,32),(-1,-.7,0,34)],
    [(1,.6,0,31),(-1,-.4,0,33)],[(1,.5,0,32),(-1,.7,0,32)],[(1,.7,0,32),(-1,.3,0,30)],
    [(1,-.3,0,25),(-1,.8,0,30)],[(1,.3,0,29),(-1,-.4,0,28)],[(1,.7,0,32),(-1,-.5,0,31)],
    [(1,.3,0,23),(-1,.7,0,28)],[(1,.5,0,33),(-1,.7,0,30)],[(1,.6,0,28),(-1,.2,0,24)],
    [(1,.8,0,34),(-1,.5,0,32)],
]

def rock(spec,color):
    i=[r[0] for r in B.ROCKS].index(spec.key);f=B.RECIPES[spec.key][1];a,b,c=map(B.rgb,B.ROCK_COLORS[i]);s=B.S(color)
    pos=ROCK_SHAPES[i];planes=ROCK_CUTS[i]+[(0,0,1,9)];holes=[]
    if f=='pumice':
        for j in range(31):
            aa=j*2.399;r=4+j%6*3.5;holes.append(e(r*math.cos(aa),r*math.sin(aa),10,1.1+j%3*.55,2+j%4*.3,4.3))
    elif f=='obsidian':holes=[e(-11,-5,14,27,29,9)]
    elif f=='chert':holes=[e(8,4,17,25,28,10)]
    elif f=='coquina':
        for j in range(17):
            aa=j*2.399;r=4+j%5*4;holes.append(e(r*math.cos(aa),r*.8*math.sin(aa),10,1.5,1.8,4))
    elif f=='diatomite':holes=[e(-9,5,10,8,16,6),e(12,-10,10,6,9,5)]
    mesh=implicit_mesh(pos,holes,resolution=36,planes=planes)
    matrix=a if f not in ('diorite','gabbro','amphibolite','hornfels','eclogite','greywacke') else b if f!='eclogite' else a
    if f in ('marble','quartzite','anorthosite','diatomite','coquina'):matrix=c
    s.add(mesh,matrix,metal=.10 if f in ('obsidian','coal','schist','phyllite') else 0,rough=.28 if f=='obsidian' else .63)
    def valid(x,y):
        p=pos[0];ang=p[6];dx=(x-p[0])*math.cos(ang)+(y-p[1])*math.sin(ang);dy=-(x-p[0])*math.sin(ang)+(y-p[1])*math.cos(ang)
        return abs(dx/p[3])**p[7]+abs(dy/p[4])**p[7]<.76 and all(nx*x+ny*y<d-2 for nx,ny,nz,d in planes if nz==0)
    def centres(n=35):
        for j in range(n):
            aa=j*2.399963;r=4+21*math.sqrt((j+.5)/n);x=r*math.cos(aa);y=r*math.sin(aa)
            if valid(x,y):yield j,x,y
    def crystal(x,y,rx,ry,col,angle=0,thickness=2):
        # Every visible inclusion overlaps the matrix front at z=9.
        s.ell((x,y,8.5),(rx,ry,thickness),col,angle=angle)
    if f in ('granite','diorite','gabbro','syenite','anorthosite','aplite','arkose','greywacke','hornfels','amphibolite'):
        n={'granite':43,'diorite':89,'gabbro':31,'syenite':29,'anorthosite':23,'aplite':140,'arkose':98,'greywacke':110,'hornfels':135,'amphibolite':63}[f]
        for j,x,y in centres(n):
            if f=='granite':rx,ry=2.2+j%3*.65,2+j%4*.5
            elif f=='diorite':rx,ry=.7,1.6+j%2*.5
            elif f=='gabbro':rx,ry=1.7,4.2
            elif f=='syenite':rx,ry=2.1,4
            elif f=='anorthosite':rx,ry=3.6,5.3
            elif f=='amphibolite':rx,ry=.75,3.8
            else:rx,ry=.45+j%3*.17,.6+j%2*.2
            col=c if j%3 else b if f not in ('amphibolite','gabbro') else a
            crystal(x,y,rx,ry,col,.3+(j%4)*.35,2 if rx>1 else 1)
            if f=='anorthosite':
                for q in [-1,0,1]:s.rod([(x-2+q,y-3,10.4),(x+q,y+3,10.4)],.25,b)
    elif f in ('peridotite','eclogite','conglomerate','bauxite'):
        for j,x,y in centres(31 if f!='conglomerate' else 17):
            rr=2.4+j%3*.6 if f!='conglomerate' else 3.7+j%3
            col=c if j%5==0 else a if f=='conglomerate' else b if f=='eclogite' else a
            if f=='eclogite':rr=2.2+j%3*.7
            crystal(x,y,rr,rr*(1 if f!='conglomerate' else .76),col,j*.7,2.6)
            if f=='bauxite' and j%4==0:
                B.H.loop(s,(x,y,11),rr*.65,rr*.65,.25,c);crystal(x,y,rr*.3,rr*.3,b,0,.9)
    elif f=='pegmatite':
        for x,y,rx,ry,col in [(-12,7,9,13,a),(10,16,9,7,c),(13,-9,10,12,a),(-13,-15,8,7,c)]:crystal(x,y,rx,ry,col,.1,4)
        s.rod([(-4,-22,11),(-2,20,11)],2.8,b)
        for y in [-6,0,6,12]:s.rod([(-21,y,12),(-7,y+2,12)],.35,c)
    elif f=='obsidian':
        for j in range(5):B.H.loop(s,(-11,-5,7),12+j*3,13+j*3,.25,b if j%2 else c,start=-.45,end=1.65)
        s.rod([(-15,23,8),(-1,27,6),(16,19,8)],.7,c)
    elif f=='pumice':
        for j,x,y in centres(42):
            if j%4==0:s.ell((x,y,8),(1.2,1.8,.8),b)
    elif f in ('gneiss','phyllite','migmatite','mylonite'):
        n=7 if f=='gneiss' else 15 if f=='phyllite' else 4 if f=='migmatite' else 12
        for j in range(n):
            yy=-21+j*42/max(1,n-1);amp=1.5 if f=='phyllite' else 5 if f=='migmatite' else 2.8
            pts=[]
            for x in np.linspace(-26,26,90):
                y=yy+amp*math.sin(x*.14+j*.7)+(x*.19 if f=='mylonite' else 0)
                if valid(x,y):pts.append((x,y,9.2))
            if len(pts)>3:s.rod(pts,1 if f=='gneiss' else 1.45 if f=='migmatite' else .35,c if j%3 else b)
        if f=='mylonite':
            for x,y in [(-14,4),(9,-8),(6,15)]:
                crystal(x,y,5,2,a,-.2,2.1);s.rod([(x-10,y-3,10),(x,y-3,10),(x+11,y+3,10)],.55,c)
        if f=='phyllite':
            # A connected curled edge with a silky cleavage sheen.
            for j in range(3):s.rod([(20,-22,8),(24,-4,9+j),(22,17,11+j*2)],.8,c)
    elif f=='schist':
        for j,x,y in centres(42):
            s.fin([(x-3,y-2,9),(x-2,y+3,9),(x+3,y+2,9),(x+2,y-3,9)],.6,c if j%3 else a)
    elif f=='slate':
        for j in range(3):
            z=9+j*.7;s.rod([(-22+j*2,-23+j*2,z),(17,-24+j*2,z),(24,14+j*2,z)],.6,c)
        s.rod([(-12,-18,9),(-8,0,9),(8,19,9)],.5,b)
    elif f=='quartzite':
        for j,x,y in centres(67):crystal(x,y,1.1,1.1,a if j%3 else b,0,.9)
        s.rod([(-20,17,10),(-9,1,10),(4,-7,10),(16,-22,10)],1,c)
    elif f=='marble':
        for pts in [[(-24,-6,10),(-11,-3,10),(0,4,10),(10,2,10),(25,13,10)],[(-10,-2,10),(-14,18,10)],[(8,2,10),(13,-16,10)], [(-21,-18,10),(-8,-15,10),(9,-23,10)]]:s.rod(pts,.55,b)
        for j,x,y in centres(71):crystal(x,y,.45,.45,a,0,.5)
    elif f=='serpentinite':
        for pts in [[(-27,-9,10),(-15,-3,10),(-6,8,10),(6,4,10),(26,16,10)],[(-6,8,10),(-12,22,10)],[(6,4,10),(12,-10,10),(23,-17,10)]]:s.rod(pts,.8,c)
        for j,x,y in centres(14):crystal(x,y,1.7,1.2,b,0,1)
    elif f=='chert':
        # A pale cortex surrounds the dark conchoidal interior of this nodule.
        s.rod([(-17,-21,9),(-24,-7,9),(-22,12,8),(-9,25,7),(10,24,7),(22,10,8)],1.1,c)
        for j in range(4):B.H.loop(s,(8,4,7),10+j*3,13+j*3,.25,b,start=2,end=4.7)
    elif f=='tillite':
        crystal(-4,6,11,14,c,.3,3)
        for j in range(4):s.rod([(-10+j*3,17,12),(-3+j*3,-4,12)],.4,a)
        for j,x,y in centres(55):
            if (x+4)**2+(y-6)**2>200:crystal(x,y,.7+j%2*.5,1.2,a if j%3 else c,0,1)
    elif f=='coal':
        for j in range(7):s.rod([(-17,-22+j*7,9),(-2,-20+j*7,9),(17,-21+j*7,9)],.5,b)
        s.rod([(-18,-24,10),(-6,-7,10),(-7,7,10),(13,24,10)],.6,c)
    elif f=='coquina':
        for j,x,y in centres(24):
            for q in range(3):B.H.loop(s,(x,y,9.5),2.6+q*.6,2+q*.5,.4,c if j%2 else a,start=.15,end=4.8)
    elif f=='diatomite':
        # Two sectioned elongated frustules are embedded in porous pale matrix.
        for x,y,rx,ry in [(-9,5,7,15),(12,-10,5,8)]:
            B.H.loop(s,(x,y,9.2),rx,ry,.65,a)
            for j in range(9):
                yy=y-ry*.8+j*ry*.2;s.rod([(x-rx*.7,yy,9.5),(x+rx*.7,yy,9.5)],.3,a)
        for j,x,y in centres(37):crystal(x,y,.5,.7,b,0,.6)
    else:raise KeyError(f)
    return s.parts

def geometry(spec,color,base_parts=None):
    if spec.key not in COLORS:return base_parts
    family,f=B.RECIPES[spec.key]
    if family=='bones':parts=bone(spec,color)
    elif family=='molecules':parts=molecule(spec,color)
    elif family=='rocks':parts=rock(spec,color)
    else:return B.geometry(spec,color) if base_parts is None else base_parts
    return B.finish(parts)

ORGANS_REBUILT={'brain','lung','liver','kidney','stomach','pancreas','spleen','gallbladder','smallintestine','colon','diaphragm','thyroid','thymus','adrenal','salivary','tonsil','lymphnode'}

def curve(points,subdivisions=12):
    pp=np.array(points,float);out=[]
    for i in range(len(pp)-1):
        p0=pp[max(0,i-1)];p1=pp[i];p2=pp[i+1];p3=pp[min(len(pp)-1,i+2)]
        for t in np.linspace(0,1,subdivisions,endpoint=False):out.append(tuple(.5*(2*p1+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t*t*t)))
    out.append(tuple(pp[-1]));return out

def organ_rebuild(spec,color):
    f=B.RECIPES[spec.key][1];s=B.S(color);p=[];n=[];planes=[]
    if f=='brain':
        p=[e(-9,4,0,13,22,14),e(9,4,0,13,22,14),e(-12,-10,1,10,12,12),e(12,-10,1,10,12,12),e(0,-17,-7,8,7,7),e(-7,-22,-7,7,6,6),e(7,-22,-7,7,6,6),e(0,-29,-7,3,7,3)]
        n=[e(0,5,9,1,26,11)]
        paths=[[(5,23),(7,14),(4,6),(8,-4),(5,-13)],[(13,21),(17,14),(12,8),(17,0),(14,-11)],[(20,10),(17,6),(21,-2),(18,-10)],[(3,15),(11,17),(17,13)],[(3,0),(12,3),(19,-1)],[(4,-13),(11,-10),(17,-15)]]
        for q in [-1,1]:
            for path in paths:
                for x,y,_ in curve([(q*x,y,0) for x,y in path],6):
                    z=14*math.sqrt(max(.09,1-((x-q*9)/13)**2-((y-4)/23)**2));n.append(e(x,y,z+.8,1.6,1.6,2.1))
    elif f=='lung':
        p=[e(-13,0,0,12,24,10),e(-11,18,0,8,11,8),e(13,0,0,12,24,10),e(11,18,0,8,11,8)]
        n=[e(-3,-8,4,9,13,13),e(-14,-1,10,17,1.2,4,-.48),e(14,-4,10,17,1.2,4,.4),e(17,6,10,11,1.1,4,-.15)]
    elif f=='liver':
        p=[e(-10,-1,0,20,18,11),e(14,7,0,16,12,9),e(-19,7,0,10,11,9)]
        n=[e(6,-14,0,11,8,15),e(0,8,11,1.1,18,4,.13)]
    elif f=='kidney':
        p=[e(-5,0,0,18,26,12),e(-1,18,0,12,11,10),e(-1,-19,0,12,10,10)]
        n=[e(16,1,0,13,14,17),e(-5,0,15,13,19,6)]
    elif f=='stomach':
        p=[e(-7,-4,0,15,23,11),e(-15,13,0,9,10,10),e(12,-14,0,14,7,6),e(-9,26,0,3,10,3),e(26,-11,0,7,3,3)]
        n=[e(14,12,0,15,19,17)]
    elif f=='pancreas':
        p=[e(-23,-1,0,9,12,6),e(-11,3,0,12,7,6),e(4,6,0,12,5,5),e(20,6,0,10,4,4)]
        p +=[e(-26+j*4,3+3*math.sin(j*.4),4,3.5,3.7,3) for j in range(13)]
        n=[e(-30,5,0,5,8,10)]
    elif f=='spleen':p=[e(0,0,0,16,27,11,-.3)];n=[e(-13,11,1,4,3,15),e(-15,2,1,4,2,15),e(-6,1,11,3,15,4)]
    elif f=='gallbladder':
        p=[e(0,-7,0,11,19,9),e(0,7,0,6,10,5),e(2,17,0,3,9,3),e(7,23,0,7,2.3,2,.5),e(7,29,0,2,7,2,-.3)];n=[]
    elif f=='smallintestine':
        pts=[(-23,19,-1),(-10,23,1),(4,14,3),(19,19,0),(23,8,2),(6,4,6),(-15,13,1),(-24,3,0),(-7,-2,4),(11,-3,6),(19,-13,1),(6,-17,0),(-10,-10,6),(-22,-12,0),(-17,-24,2),(-1,-21,6),(10,-26,0),(22,-22,0)]
        path=curve(pts,16);s.rod(path,2.9,color)
        for j in range(0,len(path),17):
            x,y,z=path[j];s.rod([(x,y,z-2),(-1,-25,-5)],.35,B.GOLD)
        for pp in [path[0],path[-1]]:s.ell(pp,(2.9,2.9,2.9),color)
        return s.parts
    elif f=='colon':
        path=curve([(-21,-23,0),(-24,-6,0),(-21,19,0),(-9,25,0),(3,22,0),(20,25,0),(24,10,0),(22,-8,0),(12,-20,0),(1,-18,0),(-3,-29,0)],10)
        for j in range(0,len(path),2):
            x,y,z=path[j];r=4.4+.65*math.cos(j*.75);p.append(e(x,y,z,r,r,4.7))
    elif f=='diaphragm':
        p=[e(-11,1,0,18,9,20),e(11,3,0,18,11,20)];n=[e(-11,-3,0,17,10,19),e(11,-1,0,17,12,19),e(-2,9,-2,2.2,18,3),e(7,10,3,2,18,2.5)]
    elif f=='thyroid':
        p=[e(-11,4,0,8,21,7,-.15),e(-9,-10,0,9,10,7),e(12,0,0,7,18,7),e(11,16,0,5,7,6),e(0,-5,0,9,4,5)];n=[e(-19,10,6,3,7,4),e(18,-6,6,3,8,4)]
    elif f=='thymus':
        p=[e(-8,4,0,8,24,5,-.1),e(8,-3,0,10,20,5,.15),e(-6,23,0,5,7,4),e(9,13,0,6,9,4)];n=[e(-15,4,3,3,6,4),e(16,-7,3,4,7,4)]
    elif f=='adrenal':
        p=[e(0,-2,0,17,16,8),e(-5,16,0,6,12,5),e(17,-9,0,9,6,5)];n=[e(19,13,0,15,12,14),e(-18,-14,0,11,6,12)];planes=[(0,0,1,6)]
    elif f=='salivary':
        p=[e(-8,1,0,15,20,8),e(-17,7,0,8,10,7),e(-5,-17,0,9,8,6),e(1,7,0,8,10,7)]
        p +=[e(-18+j%4*7,-12+j//4*8,3,4.5,5,4) for j in range(16)];n=[e(8,-1,0,9,9,13)]
    elif f=='tonsil':
        p=[e(0,0,0,16,25,11)];n=[e(x,y,11,2.5,3.3,4) for x,y in [(-4,16),(6,11),(-7,4),(4,-4),(-5,-13),(3,-20)]]
    elif f=='lymphnode':p=[e(0,0,0,23,15,10)];n=[e(20,-4,0,10,7,15),e(0,0,14,19,11,6)]
    else:raise KeyError(f)
    s.add(implicit_mesh(p,n,resolution=38,planes=planes),color)
    if f=='brain':
        for q in [-1,1]:
            for j in range(5):s.rod(curve([(q*2,-20+j*.7,-2),(q*7,-18+j*.6,-1),(q*12,-21+j*.6,-3)],8),.35,B.PURPLE)
    elif f=='lung':
        s.rod([(0,31,0),(0,10,0)],2.6,B.CREAM)
        branches=[[(0,10,2),(-12,2,10),(-18,-13,10)],[(0,10,2),(12,2,10),(18,-13,10)],[(12,2,10),(20,8,9)],[(-12,2,10),(-20,8,9)]]
        for branch in branches:s.rod(curve(branch,10),1.1,B.BLUE)
        for j in range(7):B.H.loop(s,(0,13+j*2.6,0),2.8,2.8,.45,B.CART,plane='xz')
    elif f=='liver':
        for pts in [[(-9,-1,12),(0,3,12),(16,7,10)],[(0,3,12),(5,16,10)],[(0,3,12),(-16,12,11)]]:s.rod(curve(pts,10),1.05,B.BLUE)
    elif f=='kidney':
        for j in range(5):
            a=-1.4+j*.7;x=-7+10*math.cos(a);y=14*math.sin(a);s.cone((x,y-2,8),2.8,5,B.GOLD,8,angle=-a)
        s.rod(curve([(5,-5,5),(11,-16,3),(12,-31,1)],10),1.4,B.CREAM)
        s.rod([(5,0,8),(25,4,7)],1.5,B.RED);s.rod([(5,-3,8),(25,-4,7)],1.5,B.BLUE)
    elif f=='stomach':
        for j in range(6):s.rod(curve([(-17,10-j*5,8),(-10,8-j*5,10),(-3,8-j*4,10),(5,-1-j*3,7)],12),.6,B.RED)
    elif f=='pancreas':
        s.rod(curve([(-27,-7,6),(-20,2,8),(-6,5,7),(12,6,6),(27,5,3)],10),.8,B.CREAM)
        for j in range(5):s.rod([(-17+j*8,4,7),(-20+j*8,-1+(j%2)*9,6)],.4,B.PINK)
    elif f=='spleen':
        for pts in [[(-5,2,10),(-24,3,8)],[(-5,2,10),(-4,16,9)],[(-5,2,10),(2,-13,10)]]:s.rod(curve(pts,10),1.05,B.RED)
    elif f=='gallbladder':s.rod(curve([(-7,-14,7),(-4,0,9),(0,10,5)],10),.4,B.GOLD)
    elif f=='colon':
        for a,b in [(1,3),(3,5),(5,7),(7,9)]:
            # One longitudinal tenia follows the curvature of the sacculated gut.
            aa=path[a*10];bb=path[min(b*10,len(path)-1)];s.rod(curve([(aa[0],aa[1],4.5),((aa[0]+bb[0])/2,(aa[1]+bb[1])/2,5),(bb[0],bb[1],4.5)],12),.45,B.CREAM)
    elif f=='diaphragm':
        s.ell((0,7,0),(9,1.3,8),B.CREAM);B.H.tilt(s,.65)
    elif f=='thyroid':
        for q in [-1,1]:
            for j in range(4):s.rod(curve([(q*20,17-j*9,1),(q*14,12-j*8,7),(q*8,9-j*7,6)],10),.45,B.GOLD)
        for y in [-13,-6,1,8]:B.H.loop(s,(0,y,-7),4.7,4.7,.6,B.CART,plane='xz')
    elif f=='thymus':
        for q in [-1,1]:
            for j in range(6):s.rod(curve([(q*2,21-j*7,5),(q*8,18-j*7,6),(q*14,18-j*7,4)],10),.4,B.CREAM)
    elif f=='adrenal':
        inner=implicit_mesh([e(-1,-2,6,10,10,2.2),e(-3,11,6,3,6,2)],resolution=27);s.add(inner,B.RED)
        s.rod([(0,-3,8),(4,-18,7),(10,-28,6)],.9,B.BLUE)
    elif f=='salivary':
        s.rod(curve([(-4,4,9),(6,5,9),(13,10,7),(29,10,5)],12),1.2,B.CREAM)
        for j in range(5):s.rod(curve([(-4,4,9),(-12+j*3,-12+j*6,8),(-17+j*3,-15+j*6,6)],10),.4,B.PINK)
    elif f=='tonsil':
        for x,y in [(-4,16),(6,11),(-7,4),(4,-4),(-5,-13),(3,-20)]:s.ell((x,y,7.5),(1.8,2.4,.7),B.PURPLE)
    elif f=='lymphnode':
        for j in range(11):
            a=.15+j*math.pi*1.6/10;s.ell((17*math.cos(a),10.5*math.sin(a),7),(2.5,2.5,1.6),B.CREAM)
        for pts in [[(-10,0,8),(0,2,8),(12,-4,8)],[(12,-4,8),(27,-13,7)],[(-21,4,0),(-29,15,0)]]:s.rod(curve(pts,10),.8,B.GOLD if pts[0][0]>-15 else B.BLUE)
    return s.parts

_previous_geometry=geometry
def geometry(spec,color,base_parts=None):
    if spec.key in B.RECIPES:
        fam,f=B.RECIPES[spec.key]
        if fam=='organs':return B.finish(organ_rebuild(spec,color) if f in ORGANS_REBUILT else organ_more(spec,color))
    return _previous_geometry(spec,color,base_parts)

def organ_more(spec,color):
    f=B.RECIPES[spec.key][1];s=B.S(color);p=[];n=[]
    if f=='heart':
        p=[e(-7,4,0,12,17,10),e(7,1,0,12,19,11),e(2,-17,0,8,12,7),e(4,-26,0,3.5,5,3),e(-11,15,-1,7,8,7),e(10,15,-1,7,7,7)];n=[e(0,13,10,15,1.3,4,-.22)]
    elif f=='appendix':
        path=curve([(-13,24,0),(-11,13,1),(-3,5,4),(10,3,6),(18,-5,4),(16,-17,0),(6,-25,-2)],16)
        s.rod(path,2.8,color);s.ell(path[0],(4,5,4),color);s.ell(path[-1],(2.8,2.8,2.8),color)
        for j in range(8,len(path),17):
            x,y,z=path[j];s.rod([(-11,12,-2),(x,y,z-1)],.45,B.CREAM)
        s.rod(curve([(-12,13,2),(-1,5,6),(12,-2,7),(14,-16,3)],14),.65,B.RED)
        return s.parts
    elif f=='esophagus':
        p=[e(0,1,0,6,32,6),e(-2,-25,0,7,8,6)];n=[e(0,1,0,3.2,37,3.2),e(0,0,8,4.2,23,5)]
    elif f=='trachea':
        p=[e(0,15,0,5.8,19,5.8),e(-10,-15,0,4.5,18,4.5,-.7),e(11,-14,0,4.2,18,4.2,.7)]
        n=[e(0,15,0,3.8,23,3.8),e(-10,-15,0,2.6,23,2.6,-.7),e(11,-14,0,2.5,23,2.5,.7)]
    elif f=='bladder':p=[e(0,3,0,22,24,14),e(0,-14,0,12,12,9),e(0,-28,0,3,9,3)];n=[e(0,8,15,16,17,6)]
    elif f=='pituitary':p=[e(-5,-9,0,12,12,9),e(9,-7,0,8,10,8),e(1,14,-2,2.8,19,2.8),e(0,29,-2,6,4,4)];n=[e(3,-8,9,1,10,3)]
    elif f=='eye':
        # Scleral cutaway, retinal lining, lens and iris share one coherent globe.
        s.add(implicit_mesh([e(0,0,0,23,23,21)],[e(15,1,15,17,23,14)]),B.WHITE)
        s.ell((0,0,-1),(19.8,19.8,17.7),B.RED);s.ell((0,0,16),(7.8,7.8,3.2),B.CART)
        B.H.loop(s,(0,0,20),10.5,10.5,2.6,color);s.ell((0,0,20),(4.5,4.5,1),B.DARK)
        s.rod(curve([(0,0,-18),(6,-3,-27),(13,-7,-33)],12),3.8,B.PINK)
        for j in range(16):
            a=j*math.tau/16;s.rod([(6*math.cos(a),6*math.sin(a),21),(9*math.cos(a),9*math.sin(a),21)],.3,B.GOLD)
        B.H.tilt(s,-.12);return s.parts
    elif f=='cochlea':
        pts=[]
        for a in np.linspace(0,math.pi*5.2,220):
            r=24-a*1.1;pts.append((r*math.cos(a),r*math.sin(a),a*.92))
        s.rod(pts,3.4,color)
        for j in range(9):
            x,y,z=pts[20+j*17];s.rod(curve([(x,y,z-2),(12,3,-3),(25,9,-12)],12),.4,B.BLUE)
        s.rod([(23,0,0),(30,7,2),(29,14,3)],2.6,B.PINK);B.H.tilt(s,.35);return s.parts
    elif f=='tongue':p=[e(0,-1,0,17,27,7),e(0,20,-1,14,12,8)];n=[e(0,-1,7,1,23,2.2)]
    elif f=='tooth':
        p=[e(0,13,0,16,14,12),e(-7,-6,0,5.6,20,5,-.14),e(7,-6,0,5.6,20,5,.14),e(-12,-25,0,2.4,7,2.5),e(12,-25,0,2.4,7,2.5)]
        p +=[e(x,23,z,7,7,6) for x,z in [(-8,-6),(8,-6),(-8,6),(8,6)]]
        n=[e(4,2,14,12,24,6)]
    elif f=='skin':
        # Curved cut edge, wavy epidermis and embedded adipose lobules.
        s.add(implicit_mesh([(0,-3,0,27,11,15,0,4)],resolution=35,planes=[(0,1,0,6)]),B.RED)
        B.H.surface(s,lambda u,v:(-26+52*u,6+1.4*math.sin(u*math.pi*4)*math.cos(v*math.pi*2),-14+28*v),43,29,color)
        for j in range(12):s.ell((-23+j*4.2,-13+math.sin(j)*1.5,7),(2.6,4,3),B.GOLD)
        for pts in [[(-25,-4,15),(-10,-6,15),(2,-1,15),(24,-3,15)],[(2,-1,15),(9,4,15)],[(-10,-6,15),(-13,2,15)]]:s.rod(curve(pts,12),.65,B.BLUE)
        B.H.tilt(s,.18);return s.parts
    elif f=='hairfollicle':
        p=[e(-3,-16,0,6,15,5,-.2),e(-8,2,0,4.5,16,4,-.1),e(0,-26,0,8,8,7)];n=[e(-5,-7,6,3.3,22,4)]
    elif f=='uterus':p=[e(0,4,0,17,22,10),e(0,20,0,19,8,10),e(0,-23,0,5,11,5)];n=[e(0,5,13,12,18,6)]
    elif f=='placenta':
        p=[e(0,-2,0,27,23,6)]
        p +=[e(18*math.cos(j*2.4),-2+15*math.sin(j*2.4),4,7,6,3) for j in range(12)];n=[]
    else:raise KeyError(f)
    body=B.WHITE if f=='tooth' else color;s.add(implicit_mesh(p,n,resolution=38),body)
    if f=='heart':
        s.rod(curve([(-5,14,0),(-7,26,0),(1,30,0),(10,25,0),(12,17,0)],14),3.7,B.RED)
        for x,y in [(-3,29),(2,30),(7,28)]:s.rod([(x,y,0),(x+1,y+7,0)],1.4,B.RED)
        s.rod([(-14,10,-1),(-20,26,-1)],3,B.BLUE);s.rod(curve([(6,12,6),(16,21,6),(25,18,6)],12),2.5,B.BLUE)
        for pts in [[(-3,13,11),(-1,2,13),(5,-18,9)],[(0,3,13),(-12,-7,10)],[(2,-5,12),(13,-10,10)]]:s.rod(curve(pts,10),.65,B.GOLD)
    elif f=='esophagus':
        for x in [-2,0,2]:s.rod(curve([(x,-26,-1),(x+.6,-6,0),(x-.4,15,-1),(x,29,-1)],12),.5,B.CREAM)
        for y in [-21,-11,-1,9,19]:B.H.loop(s,(0,y,0),6.1,6.1,.35,B.RED,plane='xz',start=.2,end=4.9)
    elif f=='trachea':
        for j in range(12):B.H.loop(s,(0,-1+j*2.7,0),6,6,.75,B.CART,plane='xz',start=.15,end=5.9)
        for q in [-1,1]:
            for j in range(6):B.H.loop(s,(q*(4+j*2.8),-9-j*2.7,0),4.5,4.5,.6,B.CART,plane='xz',start=.2,end=5.8)
    elif f=='bladder':
        s.ell((0,-7,9),(7,9,1.2),B.RED)
        for q in [-1,1]:s.rod(curve([(q*9,12,-2),(q*15,23,-4),(q*20,30,-4)],10),1.2,B.CREAM)
        for j in range(5):s.rod(curve([(-12+j*6,14,10),(-13+j*6,2,12),(-7+j*3,-15,8)],10),.4,B.RED)
    elif f=='pituitary':s.ell((9,-7,0),(7.8,9.8,8),B.GOLD);B.H.tilt(s,.2)
    elif f=='tongue':
        for j in range(63):
            x=math.sin(j*2.399)*14;y=-23+(j*7)%47
            z=7*math.sqrt(max(.1,1-(x/17)**2-((y+1)/28)**2));s.ell((x,y,z+.35),(.6,.65,.5),B.RED if j%4 else B.PINK)
        for x,y in [(-11,14),(-7,11),(-3,9),(3,9),(7,11),(11,14)]:B.H.loop(s,(x,y,6),1.3,1.3,.35,B.CREAM)
        B.H.tilt(s,-.2)
    elif f=='tooth':
        s.add(implicit_mesh([e(0,12,8,11,12,4),e(-6,-6,6,3,17,3),e(6,-6,6,3,17,3)],resolution=29),B.GOLD)
        for q in [-1,1]:s.rod(curve([(0,15,12),(q*4,3,12),(q*8,-18,8)],12),.7,B.RED)
    elif f=='hairfollicle':
        s.rod(curve([(0,-27,0),(-6,-12,0),(-10,7,0),(-7,23,0),(0,34,0)],16),1.7,B.DARK)
        for x,y in [(1,2),(5,7),(2,11),(8,5)]:s.ell((x,y,0),(3.5,4,3),B.GOLD)
        s.rod([(15,15,0),(-7,-5,3)],1.5,B.RED)
        for q in [-1,1]:s.rod(curve([(q*6,-32,6),(q*4,-25,7),(0,-23,7)],10),.6,B.BLUE if q<0 else B.RED)
    elif f=='uterus':
        s.add(implicit_mesh([e(0,5,8,10,16,3),e(0,-19,4,2,10,2)],resolution=29),B.RED)
        for q in [-1,1]:s.rod(curve([(q*13,20,0),(q*24,25,1),(q*31,19,1),(q*29,11,0)],14),1.3,B.RED)
        s.rod([(0,19,11),(0,-23,7)],.55,B.CREAM)
    elif f=='placenta':
        path=curve([(0,-1,8),(6,7,10),(2,18,12),(10,31,15)],18);s.rod(path,3,B.CREAM)
        for j in range(14):
            a=j*math.tau/14;x=24*math.cos(a);y=-2+20*math.sin(a)
            s.rod(curve([(0,-2,8),(x*.45,y*.45,8),(x,y,5)],12),.55,B.BLUE if j%3==0 else B.RED)
        for q,c in [(-1,B.RED),(1,B.BLUE)]:s.rod([(x+q*.7,y,z+2.5) for x,y,z in path],.4,c)
        B.H.tilt(s,.4)
    return s.parts

# Continuous hand specimens. Volumes are authored in three dimensions; no shared
# frontal clipping plane and no flat backing plaques. Split pieces belong to
# the same fractured specimen, with complementary cleavage/fracture directions.
def re(x,y,z,rx,ry,rz,az=0,power=4):return (x,y,z,rx,ry,rz,az,power)

ROCK_SPATIAL={
'granite':([[re(-5,-5,-4,24,20,22,.15),re(14,11,-5,13,18,16,-.3)]],[],[(1,.55,.3,29),(-.5,1,-.3,28),(.3,-.2,1,19)],(.22,-.44,.12),'Broken coarse crystalline corner'),
'diorite':([[re(0,1,0,16,32,19,-.2)]],[],[(1,.15,.7,18),(-1,.3,-.2,19),(.2,1,.3,28)],(-.12,.65,-.25),'Tall salt-and-pepper wedge'),
'gabbro':([[re(-16,-3,-7,12,24,16,.25)],[re(12,5,7,15,20,15,-.35)]],[],[(1,.3,.2,30)],(.18,-.25,.28),'Two fractured coarse mafic masses'),
'peridotite':([[re(-5,0,0,24,25,24,.2,2.8)]],[e(13,9,19,17,20,19)],[],(.35,.4,-.22),'Deep fractured olivine-rich boulder'),
'syenite':([[re(-7,0,0,12,30,18,-.35),re(12,-17,2,17,10,16,.2)]],[],[(.2,1,.5,25),(-.5,-1,.2,28)],(.28,-.55,-.1),'Angled feldspathic blade and basal fracture'),
'anorthosite':([[re(-11,-8,-4,19,15,19,.05),re(9,14,3,15,22,14,-.2)]],[],[(1,.35,.4,27),(-.3,1,.2,32)],(-.3,.45,.1),'Stepped plagioclase-rich fracture'),
'pegmatite':([[re(0,-14,-7,25,13,19,.1),re(-16,4,0,10,17,14,.25),re(10,4,-5,16,17,15,-.3)]],[],[(0,-1,0,28)],(.23,-.38,.15),'Huge mutually interlocking crystal masses'),
'aplite':([[re(-11,0,0,8,32,18,-.15),re(4,-20,-2,17,9,18,.1)]],[],[(.1,1,.3,30)],(.3,.6,-.25),'Branching fine-grained intrusive vein fragment'),
'obsidian':([[re(0,0,0,25,29,17,.25,2.8)]],[e(-5,6,18,27,28,18),e(21,-14,-7,17,20,15)],[(1,.5,.3,26),(-1,-.4,.2,24)],(.1,-.72,-.15),'Thick conchoidal glass shard'),
'pumice':([[re(0,-3,-3,23,27,23,-.3,3),re(-15,16,-4,13,12,18,.3)]],[],[(1,.4,.2,27)],(.2,.3,.35),'Open vesicular broken cavity'),
'gneiss':([[re(-4,-14,-2,28,12,18,-.2),re(10,6,0,15,21,18,.4),re(-3,23,-3,26,10,17,-.2)]],[],[(1,.2,.3,31)],(.3,-.45,.15),'Thick folded banded S-shaped section'),
'schist':([[re(-3,-13,-3,25,14,17,.3),re(-12,8,-5,13,22,14,-.15),re(10,6,3,10,22,12,.15)]],[],[(1,.1,.4,26)],(.42,.3,-.25),'Splayed micaceous cleavage edges'),
'phyllite':([[re(-15,-13,0,16,12,8,.35),re(2,-4,-2,16,13,8,-.4),re(14,12,-1,10,18,9,.1)]],[],[],(.6,-.35,.25),'Crumpled silky foliation ribbon'),
'slate':([[re(-6,-5,-5,22,28,5,.15)],[re(9,-14,5,21,17,4,-.3)],[re(21,-22,11,14,9,3,-.3)]],[],[(1,.4,0,30),(-.4,1,0,29)],(.35,-.55,-.3),'Three partially separated cleavage leaves'),
'quartzite':([[re(-3,-2,-3,25,28,21,.2)]],[e(20,10,21,20,20,17)],[(1,.7,-.2,29),(-1,.2,.7,27),(.1,-1,-.4,26)],(-.22,.48,.25),'Hard angular fracture and missing corner'),
'marble':([[re(0,-2,0,14,34,19,-.1),re(-12,-20,-4,14,12,19,.25)]],[],[(.4,1,-.2,32),(1,.1,.7,23)],(.3,-.35,.45),'Veined deep columnar natural shear fragment'),
'amphibolite':([[re(-10,-2,-3,10,31,12,-.1),re(5,-5,0,8,27,13,.05),re(16,-16,-3,8,16,12,-.1)]],[],[(.1,1,.3,28)],(.2,.55,-.3),'Elongated amphibole-bearing prismatic mass'),
'eclogite':([[re(0,-5,-4,26,21,22,.2),re(-13,16,-4,13,14,19,-.2)]],[],[(1,.6,.4,27),(-.3,1,.5,29)],(.38,-.42,.2),'Thick garnet-bearing green corner'),
'serpentinite':([[re(-15,-12,-4,16,17,17,.4),re(5,-4,-1,20,11,19,-.1),re(15,15,-2,13,20,16,-.3)]],[e(-9,19,12,16,20,18)],[],(.4,.4,-.2),'Curved slickensided shear fracture'),
'hornfels':([[re(-13,-6,-5,17,24,18,-.2)],[re(17,-10,5,13,18,16,.3)],[re(5,21,0,13,9,14,-.4)]],[],[(1,.5,.4,29),(-.5,1,-.2,28)],(.35,-.4,.15),'Three sharp matching compact splinters'),
'migmatite':([[re(-17,-7,-5,17,22,16,.3),re(4,-13,0,20,14,17,-.2),re(12,12,-1,17,23,16,-.2)]],[],[],(.35,.5,-.2),'Lobate melt bands through folded dark host'),
'mylonite':([[re(-6,-5,-4,31,12,17,.45),re(13,10,-2,20,9,15,.45)]],[],[(1,.1,.5,31),(-1,-.2,.3,30)],(.3,-.4,-.25),'Long sheared augen wedge'),
'conglomerate':([[re(-9,-8,-5,24,20,19,.1),re(13,13,-3,17,23,19,-.2)]],[],[(1,.5,.4,30)],(.2,.55,.3),'Lobate coarse pebble matrix broken through clasts'),
'arkose':([[re(0,2,-3,25,30,18,-.25)]],[],[(1,.9,.2,25),(-.4,-1,.5,22),(-1,.4,.3,23)],(-.3,-.5,.2),'Angular pink feldspathic triangular wedge'),
'greywacke':([[re(-5,-7,-4,15,31,21,-.2),re(9,-20,-3,16,12,18,.2)]],[],[(.1,1,.6,23),(1,.6,.2,20)],(.4,.45,-.1),'Dark pointed matrix-rich fracture'),
'chert':([[re(-5,-2,-4,25,22,23,.2,2.2)],[re(21,-13,11,11,16,9,-.45,2.8)]],[e(4,8,19,21,24,18)],[],(.28,-.48,.3),'Broken cortex nodule with separate conchoidal flake'),
'tillite':([[re(-9,-8,-4,25,19,23,.2),re(7,14,-4,19,20,20,-.2)]],[e(21,0,15,13,25,16)],[],(.33,.3,-.25),'Broken diamictite with large striated clast'),
'coal':([[re(-17,-5,-5,12,23,18,-.15)],[re(4,4,1,13,31,14,.15)],[re(21,-17,5,10,13,14,-.4)]],[],[(1,.3,.5,32),(-.3,1,.4,32)],(.25,-.5,-.22),'Three glossy blocky fracture splinters'),
'coquina':([[re(-17,-10,-4,14,22,19,.1),re(0,-21,-4,23,10,20),re(17,4,-4,14,29,18,-.15)]],[e(0,5,4,10,20,25)],[],(.38,-.3,.15),'Broken porous shell hash surrounding open gap'),
'diatomite':([[re(-9,0,-3,17,30,19,.1),re(10,-18,-1,20,13,17,-.2)]],[e(10,15,9,13,18,20)],[(.1,1,.5,31)],(.3,.5,-.2),'Friable porous earth with deep broken interior'),
'bauxite':([[re(-14,-8,-2,16,22,21,.25),re(7,-2,-5,18,27,19,-.1),re(23,-19,-1,10,12,18)]],[e(-20,19,8,17,15,22)],[(1,.6,.4,29)],(.28,-.42,.3),'Pisolith-bearing iron-rich irregular crust'),
}

def rock_spatial(spec,color):
    i=[r[0] for r in B.ROCKS].index(spec.key);f=B.RECIPES[spec.key][1]
    groups,holes,planes,angles,description=ROCK_SPATIAL[f];a,b,c=map(B.rgb,B.ROCK_COLORS[i]);s=B.S(color)
    holes=list(holes)
    if f in ('pumice','coquina','diatomite'):
        for j in range(55 if f=='pumice' else 32):
            t=j*2.399963;rr=5+19*math.sqrt((j+.5)/55);x=rr*math.cos(t);y=rr*math.sin(t)
            holes.append(e(x,y,8+(j%4)*4,1.9+j%3*.6,3.4 if f=='pumice' else 2.2,8+j%3))
    palette=(a,b,c)
    if f in ('marble','quartzite','diatomite','coquina','anorthosite'):palette=(c,a,b)
    if f in ('gabbro','amphibolite','diorite','hornfels','greywacke'):palette=(b,c,a)
    for gi,volumes in enumerate(groups):
        vv,ix=implicit_mesh(volumes,holes,resolution=40,planes=planes)
        tri=vv[:,:3].reshape(-1,3,3).mean(1);x,y,z=tri.T
        # Material boundaries wrap through the whole bulk: cleavage bands,
        # stretched grains, or adjoining crystallized cells, never decals.
        if f in ('gneiss','migmatite','phyllite','mylonite','slate','schist'):
            wave=y+.38*x+(6 if f in ('gneiss','migmatite') else 1.6)*np.sin(x*.12+z*.08)
            period={'gneiss':11,'migmatite':18,'phyllite':3.8,'mylonite':5,'slate':7,'schist':5.5}[f]
            band=np.mod(wave/period,1);labels=np.where(band<.28,2,np.where(band<.43,1,0))
        elif f in ('obsidian','chert','coal'):
            labels=np.where(z<-8,2,0);labels=np.where((x+y*.3>16)&(z>3),1,labels)
        elif f in ('marble','serpentinite'):
            wave=np.sin(x*.13+y*.08+np.sin(z*.15))*3+z*.15-y*.11
            labels=np.where(np.abs(wave)<.3,2,np.where(np.abs(wave)<.55,1,0))
        else:
            size={'pegmatite':17,'granite':6,'gabbro':7,'peridotite':6,'anorthosite':10,'syenite':8,'conglomerate':13,'tillite':12,'eclogite':8,'bauxite':7}.get(f,3)
            # 3D Voronoi cells give mutually touching minerals and clasts.
            if size<6:
                # A fine intergrown fabric, with oblique nonperiodic-looking
                # boundaries rather than a checkerboard of square decals.
                noise=np.sin((x+.43*y-.27*z)/size*2.1)+np.sin((y+.31*z+.19*x)/size*2.8)+.7*np.sin((z-.56*x+.23*y)/size*3.7)
                labels=np.where(noise<.45,0,np.where(noise<1.25,4,6))
            else:
                seeds=[]
                n=max(45,min(230,int(180000/(size**3))))
                for j in range(n):seeds.append((29*math.sin(j*2.399+i*.17),31*math.sin(j*1.819+.7),25*math.sin(j*1.397+1.2)))
                sd=np.array(seeds);metric=(tri[:,None,:]-sd[None,:,:])/np.array([1,1.8 if f=='amphibolite' else 1,1])
                nearest=np.argmin((metric*metric).sum(2),axis=1);labels=nearest%7
            labels=np.where(labels<4,0,np.where(labels<6,1,2))
        for j,col in enumerate(palette):
            faces=np.flatnonzero(labels==j)
            if len(faces):
                ids=(faces[:,None]*3+np.arange(3)).reshape(-1);part=vv[ids].copy();s.add((part,np.arange(len(part),dtype='u4')),col,metal=.16 if f in ('coal','obsidian','schist') else .02,rough=.24 if f in ('obsidian','coal') else .63)
    if f=='pegmatite':
        # Large crystal masses grow directly out of the host, not loose blocks.
        for q,col in [(re(-12,13,-1,9,23,11,-.15,5),a),(re(10,14,-4,13,17,12,.25,5),c),(re(4,0,9,4,28,5,.18,5),b)]:s.add(implicit_mesh([q],resolution=26),col)
    if f in ('eclogite','conglomerate','tillite','bauxite'):
        # A few grains physically intersect broken edges; the main fabric is
        # already continuous above, so these cannot form a floating bead plate.
        for j in range(7 if f!='tillite' else 3):
            t=j*2.399;rr=13+j%3*3;x=rr*math.cos(t);y=rr*math.sin(t);rad=3.2 if f=='eclogite' else 5 if f!='tillite' else 9
            s.ell((x,y,10),(rad,rad*.8,rad),b if f=='eclogite' else c if j%2 else a)
    ax,ay,az=angles;cx,sx=math.cos(ax),math.sin(ax);cy,sy=math.cos(ay),math.sin(ay);cz,sz=math.cos(az),math.sin(az)
    rot=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
    for (v,ix),col,metal,rough in s.parts:v[:,:3]=v[:,:3]@rot.T;v[:,3:]=v[:,3:]@rot.T
    return s.parts

_geometry_before_spatial_rocks=geometry
def geometry(spec,color,base_parts=None):
    if spec.key in B.RECIPES and B.RECIPES[spec.key][0]=='rocks':return B.finish(rock_spatial(spec,color))
    return _geometry_before_spatial_rocks(spec,color,base_parts)
