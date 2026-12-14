"""수학이 만드는 공간: 이름·색만 바꾸지 않는 31개의 실제 곡면·곡선·재귀 구조.
Models are finite illustrative windows, not claims of embedding every mathematical
object without self-intersection. No dates or production manifest are edited here.
"""
import math
import cmath
import numpy as np
from types import MappingProxyType
from calendar_catalog import ObjectSpec
from decade_botanical_b02_46 import _Builder
from botanical_visual46 import _copy_pose
from paleo_visual46 import rgb

ROWS='''
mobius|뫼비우스 띠|D95083|F2C369|한 번 비틀어 이어진 하나의 넓은 띠
klein|클라인 병의 공간 표현|438BCD|E8AD61|목이 자기 몸체를 통과하는 병의 3차원 몰입 표현
catenoid|카테노이드|28AD9E|E9D26B|가운데가 잘록하고 위아래가 열린 현수면
helicoid|헬리코이드|EB793E|82C6C9|축을 따라 계속 이어지는 넓은 나선면
enneper|엔네퍼 곡면|8B65CE|DFB7D6|세 방향으로 말려 올라가는 다항 최소곡면
dini|디니 곡면|CDB838|5A9C79|좁은 목과 내려오는 나선 가장자리
pseudosphere|유사구면|3E9BCA|F0C892|끝으로 길게 좁아지는 회전 트랙트릭스
saddle|쌍곡포물면|B74867|B8D582|서로 반대 방향으로 굽는 안장 면
scherk|셰르크 최소곡면|6CBA83|DCA066|네 변이 번갈아 위아래로 뻗는 열린 면
gyroid|자이로이드|2BA7B5|E2A6D5|세 방향의 통로가 비스듬히 이어지는 주기 곡면
schwarz_p|슈바르츠 P 곡면|D6AB4D|6E9AC7|서로 수직인 여섯 구멍을 연결하는 주기 곡면
schwarz_d|슈바르츠 D 곡면|AA72C2|85C7B7|대각선 방향으로 갈라지는 다이아몬드 통로
trefoil|세잎 매듭|E95B4C|EDD27C|끊기지 않고 세 번 교차하는 하나의 닫힌 곡선
figure_eight|팔자 매듭|4D7AC6|CFDB8D|네 교차를 가진 하나의 공간 매듭
borromean|보로메오 고리|A6BC48|D36C9A|어느 둘은 풀려 있지만 셋이 연결되는 세 성분
sierpinski|시에르핀스키 사면체|D680BF|86B7CF|작은 사면체 네 개를 세 번 재귀로 쌓은 빈 구조
menger|멩거 스펀지|D1BA80|4D9D96|각 단계에서 중앙 관통 부위를 비운 재귀 입방체
koch|코흐 눈송이 경계|72BCCE|E8C364|모든 선분 가운데를 삼각 돌기로 바꾸는 재귀 경계
morton|모턴 Z 공간 순서|CF8060|AFB8E0|세 좌표의 비트를 번갈아 읽는 입체 격자 경로
lorenz|로렌츠 끌개|D65185|E8C76C|결정론적 미분방정식에서 생기는 두 날개 궤적
rossler|뢰슬러 끌개|64BC91|BE9FDA|평면 나선이 세로로 접혀 돌아오는 궤적
hopf|호프 올다발의 원들|527DD4|E6A866|서로 연결된 원들의 유한 입체 표본
stereographic|입체 사영|CE9D49|64C0B5|구면의 점과 평면의 점을 연결하는 투영선
voronoi|보로노이 공간 분할|9C75C4|E4B479|서로 다른 기준점에 가장 가까운 영역의 기둥
pythagoras|피타고라스 나무|4B9D73|D6BD51|직각삼각형을 사이에 둔 정사각형 가지의 재귀
dragon|드래곤 곡선|D65C62|85BFE0|직각으로 접는 순서가 반복되는 연속 경계
apollonian|아폴로니오스 원 채움|3E9CA9|E6BC7A|서로 접하는 세 원 사이를 다른 접원으로 채움
cantor|칸토어 집합 구성|B978B2|AFCF75|각 구간의 가운데 삼분의 일을 반복해서 제거
tensegrity|텐세그리티 프리즘|DEAE51|6B9CB9|서로 닿지 않는 압축봉과 연결된 인장선
cyclide|뒤팽 사이클라이드|8BBE4C|DA8C9D|비대칭으로 두꺼워졌다 좁아지는 환형 곡면
lissajous|리사주 공간 곡선|9A80D4|E9C666|서로 다른 세 주파수가 만드는 닫힌 입체 궤적
'''
DATA={k:(n,a,b,f) for k,n,a,b,f in (line.split('|') for line in ROWS.strip().splitlines())}
SUBJECTS=MappingProxyType({k:ObjectSpec(k,n,'특집','decade_objects_b04_'+k,'#'+a,1,1,32,32,f) for k,(n,a,b,f) in DATA.items()})
COLORS=MappingProxyType({k:s.color for k,s in SUBJECTS.items()})
EVENT_KINDS={}
SUBJECT_THEMES={k:'수학이 만드는 공간' for k in DATA}

def grid(b,fn,ur,vr,c,a,nu=64,nv=28):
    pts=[fn(u,v) for u in np.linspace(*ur,nu+1) for v in np.linspace(*vr,nv+1)]
    ix=[]
    for j in range(nu):
        for q in range(nv):
            o=j*(nv+1)+q;ix.extend((o,o+1,o+nv+1,o+1,o+nv+2,o+nv+1))
    b.mesh(pts,ix,c)
    for vv in (vr[0],vr[1]):b.tube([fn(u,vv) for u in np.linspace(*ur,nu+1)],.025,a)

def iso(b,fn,c,a):
    # Marching tetrahedra: a real connected implicit surface, not stacked discs.
    n=17;axis=np.linspace(-math.pi,math.pi,n);xyz=np.stack(np.meshgrid(axis,axis,axis,indexing='ij'),axis=-1)
    val=fn(xyz[...,0],xyz[...,1],xyz[...,2]);pts=[];ix=[]
    corners=((0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1))
    tetra=((0,5,1,6),(0,1,2,6),(0,2,3,6),(0,3,7,6),(0,7,4,6),(0,4,5,6))
    for x in range(n-1):
      for y in range(n-1):
       for z in range(n-1):
        p=[xyz[x+i,y+j,z+k] for i,j,k in corners];v=[val[x+i,y+j,z+k] for i,j,k in corners]
        for tet in tetra:
            neg=[q for q in tet if v[q]<0];pos=[q for q in tet if v[q]>=0]
            if not neg or not pos:continue
            cross=[p[i]+(p[j]-p[i])*(-v[i])/(v[j]-v[i]) for i in neg for j in pos]
            if len(cross)==4:cross=[cross[i] for i in (0,1,3,2)]
            start=len(pts);pts.extend(cross)
            ix.extend((start,start+1,start+2))
            if len(cross)==4:ix.extend((start,start+2,start+3))
    b.mesh(pts,ix,c)
    # Exposed section edges intentionally reveal the finite-window cut.
    for y in (-math.pi,math.pi):
        b.tube([(-math.pi,y,-math.pi),(math.pi,y,-math.pi)],.025,a)

def tetrahedron(b,center,s,c):
    p=np.asarray(((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)))*s+center
    b.mesh(p,(0,2,1,0,1,3,0,3,2,1,2,3),c)

def geometry(spec,color,base_parts=None):
    k=spec.key;c,a=map(rgb,DATA[k][1:3]);b=_Builder(c);pi=math.pi;ta=math.tau
    if k=='mobius':grid(b,lambda u,v:((2+v*math.cos(u/2))*math.cos(u),v*math.sin(u/2),(2+v*math.cos(u/2))*math.sin(u)),(0,ta),(-.7,.7),c,a)
    elif k=='klein':
        def fn(u,v):
            r=2+math.cos(u/2)*math.sin(v)-math.sin(u/2)*math.sin(2*v)
            return (r*math.cos(u),math.sin(u/2)*math.sin(v)+math.cos(u/2)*math.sin(2*v),r*math.sin(u))
        grid(b,fn,(0,ta),(0,ta),c,a,80,48)
    elif k=='catenoid':grid(b,lambda u,v:(math.cosh(v)*math.cos(u),v,math.cosh(v)*math.sin(u)),(0,ta),(-1.25,1.25),c,a)
    elif k=='helicoid':grid(b,lambda u,v:(v*math.cos(u),u*.33,v*math.sin(u)),(-pi*1.6,pi*1.6),(-1.6,1.6),c,a,100,24)
    elif k=='enneper':grid(b,lambda u,v:(u-u**3/3+u*v*v,u*u-v*v,v-v**3/3+v*u*u),(-1.65,1.65),(-1.65,1.65),c,a)
    elif k=='dini':grid(b,lambda u,v:(math.cos(u)*math.sin(v),math.cos(v)+math.log(math.tan(v/2))+.16*u,math.sin(u)*math.sin(v)),(0,pi*4),(.18,1.5),c,a,110,32)
    elif k=='pseudosphere':grid(b,lambda u,v:(math.cos(u)/math.cosh(v),v-math.tanh(v),math.sin(u)/math.cosh(v)),(0,ta),(0,3.4),c,a)
    elif k=='saddle':grid(b,lambda u,v:(u,.6*(u*u-v*v),v),(-1.6,1.6),(-1.6,1.6),c,a)
    elif k=='scherk':grid(b,lambda u,v:(u,.55*math.log(math.cos(v)/math.cos(u)),v),(-1.4,1.4),(-1.4,1.4),c,a)
    elif k in {'gyroid','schwarz_p','schwarz_d'}:
        f={'gyroid':lambda x,y,z:np.sin(x)*np.cos(y)+np.sin(y)*np.cos(z)+np.sin(z)*np.cos(x),
           'schwarz_p':lambda x,y,z:np.cos(x)+np.cos(y)+np.cos(z),
           'schwarz_d':lambda x,y,z:np.sin(x)*np.sin(y)*np.sin(z)+np.sin(x)*np.cos(y)*np.cos(z)+np.cos(x)*np.sin(y)*np.cos(z)+np.cos(x)*np.cos(y)*np.sin(z)}[k]
        iso(b,f,c,a)
    elif k in {'trefoil','figure_eight','lissajous'}:
        if k=='trefoil':fn=lambda t:((2+math.cos(3*t))*math.cos(2*t),math.sin(3*t),(2+math.cos(3*t))*math.sin(2*t))
        elif k=='figure_eight':fn=lambda t:((2+math.cos(2*t))*math.cos(3*t),math.sin(4*t),(2+math.cos(2*t))*math.sin(3*t))
        else:fn=lambda t:(2*math.sin(3*t+.37),2*math.sin(4*t),2*math.sin(5*t))
        pts=[fn(t) for t in np.linspace(0,ta,401)];b.tube(pts,.14 if k!='lissajous' else .08,c,True)
        b.tube([tuple(np.asarray(p)*1.035) for p in pts],.022,a,True)
    elif k=='borromean':
        for j,cc in enumerate((c,a,rgb('75A4D0'))):
            pts=[]
            for t in np.linspace(0,ta,100):
                p=(2*math.cos(t),1.1*math.sin(t),0)
                pts.append(tuple(np.roll(p,j)))
            b.tube(pts,.09,cc,True)
    elif k=='sierpinski':
        nodes=[np.zeros(3)];offsets=np.asarray(((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)))
        for level in range(3):nodes=[p+q*(2**(2-level)) for p in nodes for q in offsets]
        for j,p in enumerate(nodes):tetrahedron(b,p,.9,c if j%4 else a)
    elif k=='menger':
        for x in (-1,0,1):
          for y in (-1,0,1):
           for z in (-1,0,1):
            if (x==0)+(y==0)+(z==0)>1:continue
            for i in (-1,0,1):
             for j in (-1,0,1):
              for q in (-1,0,1):
               if (i==0)+(j==0)+(q==0)>1:continue
               b.box((x*3+i,y*3+j,z*3+q),(.94,.94,.94),c if y>=0 else a)
    elif k=='koch':
        pts=[complex(math.cos(t),math.sin(t)) for t in (0,ta/3,2*ta/3,ta)]
        for level in range(3):
            out=[]
            for p,q in zip(pts,pts[1:]):d=(q-p)/3;out.extend((p,p+d,p+d+d*cmath.exp(-1j*pi/3),p+2*d))
            pts=out+[pts[-1]]
        for y,cc in ((-.08,a),(.08,c)):b.tube([(p.real,y,p.imag) for p in pts],.018,cc,True)
    elif k=='morton':
        pts=[]
        for index in range(64):
            xyz=[sum(((index>>(3*j+q))&1)<<j for j in range(2)) for q in range(3)];pts.append(xyz)
        b.tube(pts,.035,c)
        for j,p in enumerate(pts):b.ball(p,(.07,.07,.07),a if j%8==0 else c)
    elif k in {'lorenz','rossler'}:
        p=np.array((.1,.1,.1));pts=[]
        for j in range(6500):
            x,y,z=p
            d=np.array((10*(y-x),x*(28-z)-y,x*y-8*z/3)) if k=='lorenz' else np.array((-y-z,x+.2*y,.2+z*(x-5.7)))
            p=p+d*(.004 if k=='lorenz' else .014)
            if j>600 and j%3==0:pts.append(tuple(p*.08))
        b.tube(pts,.014,c)
        for j in range(0,len(pts)-100,260):b.tube(pts[j:j+100],.019,a)
    elif k=='hopf':
        for j in range(9):
            phase=j*ta/9;pts=[]
            for t in np.linspace(0,ta,160):
                den=1-.6*math.sin(t+phase)
                pts.append((.8*math.cos(t)/den,.8*math.sin(t)/den,.6*math.cos(t+phase)/den))
            b.tube(pts,.025,c if j%2 else a,True)
    elif k=='stereographic':
        for y in np.linspace(-.9,.9,8):b.ring((0,y,0),math.sqrt(1-y*y),.012,c)
        for t in np.linspace(0,ta,10):b.tube([(math.sin(u)*math.cos(t),math.cos(u),math.sin(u)*math.sin(t)) for u in np.linspace(0,pi,70)],.012,c)
        b.box((0,-1.2,0),(4,.04,4),a)
        for j in range(7):
            t=j*ta/7;p=np.array((.6*math.cos(t),-.4,.6*math.sin(t)));q=np.array((0,1,0));end=q+(p-q)*(2.2/1.4)
            b.tube([q,p,end],.012,rgb('D75874'));b.ball(end,(.05,.05,.05),c)
    elif k=='voronoi':
        seeds=np.array(((-1,-1),(.8,-.8),(.1,.2),(-1.1,.9),(1.15,1)))
        for j,p in enumerate(seeds):
            poly=[np.array(q) for q in ((-1.7,-1.7),(1.7,-1.7),(1.7,1.7),(-1.7,1.7))]
            for q in seeds:
                if np.array_equal(p,q):continue
                normal=q-p;limit=(q@q-p@p)/2;out=[]
                for v,w in zip(poly,poly[1:]+poly[:1]):
                    av=v@normal-limit;aw=w@normal-limit
                    if av<=0:out.append(v)
                    if (av<=0)!=(aw<=0):out.append(v+(w-v)*av/(av-aw))
                poly=out
            b.wedge([(x,z) for x,z in poly],.3+j*.22,c if j%2 else a,y=.15+j*.11)
    elif k=='pythagoras':
        def rec(p,q,depth):
            v=q-p;n=np.array((-v[1],v[0]));r=q+n;s=p+n
            b.mesh([(p[0],p[1],0),(q[0],q[1],0),(r[0],r[1],0),(s[0],s[1],0)],(0,1,2,0,2,3),c if depth>2 else a)
            if depth:
                apex=(r+s)/2+n/2;rec(s,apex,depth-1);rec(apex,r,depth-1)
        rec(np.array((-.5,-2.)),np.array((.5,-2.)),6)
    elif k=='dragon':
        sequence=[]
        for j in range(9):sequence=sequence+[1]+[-x for x in reversed(sequence)]
        p=0j;heading=1+0j;pts=[(0,0,0)]
        for turn in sequence:p+=heading;pts.append((p.real,0,p.imag));heading*=1j if turn==1 else -1j
        b.tube(pts,.12,c);b.tube([(x,.3,z) for x,y,z in pts],.025,a)
    elif k=='apollonian':
        # Exact tangencies via Descartes' theorem, including the enclosing circle.
        circles=[(-1.,0j),(1+2/math.sqrt(3),complex(0,2/math.sqrt(3)-1)),(1+2/math.sqrt(3),complex(-1/math.sqrt(3),-1/math.sqrt(3)+.5)),(1+2/math.sqrt(3),complex(1/math.sqrt(3),-1/math.sqrt(3)+.5))]
        # Normalize the three equal centers to their internally tangent radius.
        kk=1+2/math.sqrt(3);rr=1-1/kk;circles=[(-1,0j)]+[(kk,rr*cmath.exp(1j*t)) for t in (pi/2,pi/2+ta/3,pi/2+2*ta/3)]
        seen=set()
        def rec(cs,depth):
            if not depth:return
            for j in range(4):
                other=[cs[q] for q in range(4) if q!=j];nk=2*sum(x[0] for x in other)-cs[j][0]
                nz=(2*sum(x[0]*x[1] for x in other)-cs[j][0]*cs[j][1])/nk
                code=(round(nk,6),round(nz.real,6),round(nz.imag,6))
                if code in seen or nk<0:continue
                seen.add(code);circles.append((nk,nz));new=list(cs);new[j]=(nk,nz);rec(new,depth-1)
        rec(circles[:],3)
        for j,(curv,z) in enumerate(circles):b.ring((z.real,0,z.imag),abs(1/curv),.008 if j>3 else .015,c if j%2 else a)
    elif k=='cantor':
        intervals=[(-1.5,1.5)]
        for level in range(5):
            for l,r in intervals:b.box(((l+r)/2,level*.4,0),(r-l,.15,.6),c if level%2 else a)
            intervals=[p for l,r in intervals for p in ((l,l+(r-l)/3),(r-(r-l)/3,r))]
    elif k=='tensegrity':
        lower=[np.array((math.cos(t),-1,math.sin(t))) for t in (0,ta/3,2*ta/3)]
        upper=[np.array((math.cos(t+pi/3),1,math.sin(t+pi/3))) for t in (0,ta/3,2*ta/3)]
        for j in range(3):
            b.tube([lower[j],upper[(j+1)%3]],.065,c)
            for p,q in ((lower[j],lower[(j+1)%3]),(upper[j],upper[(j+1)%3]),(lower[j],upper[j])):b.tube([p,q],.012,a)
    elif k=='cyclide':
        # Invert a torus in an off-centre sphere to obtain a Dupin cyclide.
        def fn(u,v):
            p=np.array(((2+.7*math.cos(v))*math.cos(u)-1.25,.7*math.sin(v),(2+.7*math.cos(v))*math.sin(u)))
            return p/(p@p)
        grid(b,fn,(0,ta),(0,ta),c,a,80,36)
    else:raise KeyError(k)
    poses={'mobius':(.4,.2,.3),'klein':(.3,.5,.1),'enneper':(.5,.4,-.2),'saddle':(.35,.3,.3),'sierpinski':(.2,.5,.3),'menger':(.4,.5,0),'pythagoras':(.2,.25,.15),'apollonian':(.55,.2,0),'cantor':(.3,.2,0)}
    parts=_copy_pose(b.finish(),poses.get(k,(.25,.3,.1)))
    xyz=np.concatenate([v[:,:3] for (v,i),cc,m,r in parts]);lo=xyz.min(0);hi=xyz.max(0);mid=(lo+hi)/2;scale=64/max(hi-lo)
    out=[]
    for (v,i),cc,m,r in parts:
        v=v.copy();v[:,:3]=(v[:,:3]-mid)*scale;out.append(((v,i),cc,.12,.5))
    return out
