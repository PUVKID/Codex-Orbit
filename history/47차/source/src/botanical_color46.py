"""v3 candidate only: intentional colored anatomical zones and distinct compositions.

Do not replace the live module during GPU production. Parent may integrate this
candidate after reviewing it. No date/catalog/new-material identities are changed.
Colors are a deliberate illustrative treatment (warm material, cool reflected
surface, contrasting cut faces), not a claim of literal botanical pigmentation.
"""
import math
from types import MappingProxyType
import botanical_visual46 as _v2
from decade_botanical_b02_46 import _Builder

# Hand selected: body | cool reflected plane | inner/cut face | seam | highlight.
# An anatomical principal axis and the cool-plane share are authored per subject.
_SEED_ROWS='''
chestnut|B96B36|358D99|F0D7A4|753A61|F2B6C4|x|.34|적동빛껍질과청록측면,넓은밑면의로즈크림
walnut|B38D57|657AB5|E3C1CF|503C72|A9D9D0|y|.42|황동껍질·인디고주름·라벤더속면
peanut|D08C4E|9A7DB5|E4B8AF|536D9C|F4E3AF|x|.35|구운껍질·라일락그물홈·살구속알맹이
pistachio|B8C65A|7977B7|F0DDB0|386D79|E6B8CE|y|.32|피스타치오중심과보라껍질음영·페트롤봉합
cashew|E8CFA0|71B5B5|F6E9BA|8D648B|C4D9ED|x|.40|크림의연속C곡면에넓은터키색·로즈반사
almond|C48A72|547AB4|EFDFC1|855278|F0C5C3|y|.38|로즈껍질과울트라마린측면·상아속살
hazelnut|B77B43|3E9B94|E8D1A7|7E4D6D|B4D0A0|x|.37|청록총포·적갈껍질·로즈절단면
pecan|C18A4C|8264A9|E5C3AF|4C507B|C6D7A1|y|.38|호박색긴능선·깊은자주홈·레몬반사
macadamia|D7CEB4|5E83C0|EEE8D5|3F8088|E4B2C7|x|.44|코발트3분할껍질과크림원구·로즈림
brazil_nut|AF754E|4E9EA8|EEE1BC|795590|F1BDAD|x|.34|청록측면의삼각껍질과크림쐐기
acorn|C3A04B|537FA3|DBD7A4|437B76|E8A6A2|y|.40|머스터드열매·블루깍정이·코랄광택
pine_nut|E6D5AE|B482B1|F3E9C8|667DAF|B7DBDA|x|.36|가느다란크림씨의로즈측면·푸른봉합선
candlenut|B7C6D5|8179AF|E4DDB8|506C8D|F1D66C|x|.46|펄블루껍질·보라점홈·레몬빛단면
pili_nut|B38A55|4C91BD|DEC8B0|996B87|E6CE7D|x|.54|삼각능선의아주르·로즈면과금빛모서리
kola_nut|BB7488|4E9B9E|E9C3AD|5F548F|F1DA7A|y|.42|로즈갈라진방·페트롤씨껍질·보라음영
areca_nut|C9A361|B978A1|E9D1AD|566FA7|B9DAD7|x|.37|황금섬유껍질·로즈대리석결·푸른속면
nutmeg|C98E48|A75D92|EDD19C|527E83|A6C8BE|y|.36|앰버몸체·마젠타가종피·민트반사
 tonka_bean|665370|8B82B7|A9B8C3|324D69|D1A56D|x|.48|검보라편평씨·라일락구김·청록골·골드능선
coco_de_mer|93684C|6572AC|C5B9B0|3C7E83|D7A6BE|x|.40|쌍둔덕의초콜릿·페트롤·보라반사
lotus_seed|E5D8BC|83B6CB|F1E5BF|AA7A9F|DAD273|x|.43|상아씨의스카이블루측면과연한로즈눈
 ginkgo_seed|E8D378|5F9BA4|EEE4B7|9585BA|F0CAB1|y|.38|레몬능선·청록옆면·라일락봉합
water_caltrop|405D7A|3D9A9A|B49B74|574A83|AFCAD2|x|.44|먹색뿔을네이비·청록·옅은황동능선으로분리
foxnut|D9E7DF|9B9DCA|F0D6CF|6C8EA5|F2E2AE|x|.42|아이스민트흰씨·라벤더터진면·로즈속면
sunflower_seed|586C8B|527F9B|F0DFC0|925C79|E4BDA3|x|.45|네이비로벌린두껍질과밝은속알맹이·크림줄
pumpkin_seed|8DA86D|637DAA|E2D783|A77F9D|D5DEC2|y|.38|제이드평면·인디고측면·레몬테두리
sesame_capsule|ADB96E|3D9797|E9D7A2|876A9F|E7B5B1|y|.40|올리브껍질·청록속벽·플럼갈라진모서리
flax_capsule|D4C179|577DB6|ECCCB7|7B8C91|BC9CC0|x|.43|버터빛다섯방·코발트깊은홈·로즈가장자리
castor_capsule|A8BF7D|568CA3|D5A5A6|855F98|E7CB6D|x|.40|민트세방·블루그늘·플럼가시·레몬끝
coffee_bean|9B5967|397E88|D2A08A|4C4F87|D6B286|x|.45|버건디곡면·페트롤옆면·코발트S봉합
cacao_bean|9D657D|6E88B1|DBAEA5|514363|CBBF90|y|.43|플럼콩팥몸체·블루파쇄모서리·로즈단면
 guarana_seed|D97A4D|5882B7|EEE1B8|3F5379|C994AF|x|.36|주홍껍질·코발트그늘·크림과육·블루검정씨
'''
_SEED_ROWS=[[x.strip() for x in row.split('|')] for row in _SEED_ROWS.strip().splitlines()]
PALETTES={k:{'body':a,'cool':c,'inner':i,'seam':s,'highlight':h,'axis':axis,'cool_share':float(share),'basis':basis} for k,a,c,i,s,h,axis,share,basis in _SEED_ROWS}
# Bread colors describe the same material under graphic reflected light. No
# unrelated fruit/icing/garnish is introduced to manufacture color diversity.
_BREAD_ROWS='''
baguette|CB944E|447F8C|F0D7A1|805D8E|D9B0AD|y|.30|긴칼집의크림면·청록구운껍질측면
croissant|D4A054|8D77AA|F0D39A|577F8A|E5B2AA|x|.35|적층능선의앰버·라일락·민트반사
pretzel|B8783C|4E8598|E6C6A3|826081|E8D787|y|.38|세매듭의적갈등면과넓은블루측면
bagel|C49E59|8B82B5|EAD9B5|496F83|DBADBB|x|.36|두꺼운고리의라벤더측면·크림안쪽
brioche|CE9F55|5B9291|E4CE8F|956B8D|E4B9C4|y|.32|머리와아랫주름의웜골드·청록면분리
focaccia|CAA764|A27B9F|E8D7AC|557D9C|BBCDAE|x|.38|납작한기공판의로즈·블루꺼진면
sourdough|B9915E|617EA9|E9D5AE|A3768D|B8D1C8|y|.39|십자갈림의크림속살·인디고껍질측면
naan|D8BE84|6B9DA4|EBDCB9|997B9A|E2C69E|x|.34|얇은기포지붕의청록그늘·로즈구움면
pita|D6BC83|9284BA|EEE0B4|547D8E|D9ADA9|y|.38|열린주머니속라일락·크림립
cinnamon_roll|C59559|658F9F|EFD7B0|996787|E7BAA9|x|.37|나선의플럼안쪽과터키색겹면
scone|C8AE80|7B9B9C|EBDDBD|A87D9A|DCD094|x|.40|삼각층단면의쿨민트와로즈틈
muffin|B28D5D|7A79AC|DFC89D|4F8185|E4B4AF|y|.37|돔·종이주름의보라그늘·청록절곡
ciabatta|C6AD82|5D90AA|E8D9B9|9C7C9D|D9C18F|x|.39|큰불규칙기공의블루속벽·로즈껍질
pumpernickel|7F6854|496C8B|BDA889|8C638E|D4C285|y|.45|짙은사각곡물층의네이비·플럼결
injera|B7A98C|589193|DCD2B1|9F7593|DCC48A|x|.38|얇은기공막의터키그늘·연한로즈능선
lavash|D8C08A|7A8BAF|EBDCB5|A27791|BDD3BD|y|.36|겹친얇은종이빵의블루측면과핑크접힘
 grissini|C7A56B|618F9C|E8D6A7|91729B|E0B8B4|x|.35|가는막대의청록옆면·로즈반사
knackebrod|AD925C|657FA6|D7CA9F|93708E|BCD4C5|y|.40|호밀바퀴의넓은인디고구움면
simit|C18B42|7A6C9D|E4CC96|447D8C|DFB2B2|x|.37|두줄꼬임의앰버·퍼플홈·민트깨빛
pide|CCA65E|5A919B|E9D5A7|A17497|E9C3B1|y|.34|배모양빵의청록속벽과로즈접힘
english_muffin|D2C39A|8A86B8|EEE1BD|4F8793|D6ACA9|x|.39|갈라진단면의라일락기공과청록측면
crumpet|D0BE8F|5A8FA5|EBDDB6|97749C|DFB6A6|y|.38|세로구멍의블루속벽·로즈윗면
arepa|DCC37A|7A93A9|EFE0AC|A27A9B|C3D7BE|x|.36|두꺼운옥수수원반의쿨측면·레몬립
cornbread|D8B958|547E9A|EDD993|9A6C87|D6B4AD|y|.38|쐐기단면의골드·블루·로즈곡물층
mantou|E8DEC6|85B5C5|F4E9D0|A48DBD|E9C5C5|x|.41|흰찐빵의스카이블루측면·연보라접힘
fa_gao|DFD3B8|A48BBB|F2E3BC|638FA3|E9B4B4|y|.38|터진네갈래의라일락속벽·민트주름
appam|E2D7B6|6FADA9|F0E6C7|A991B6|E7B6BF|x|.37|얇은레이스그릇의민트·로즈광택
idli|E7E0C9|8BA9CE|F3EAD4|A789AE|E6CBB5|y|.42|흰쌀원반의펄블루측면·로즈기공
parotta|CFB374|9A83B3|EAD8AB|4F8C93|E8B5AF|x|.38|여러얇은나선층의보라홈과청록립
michetta|D0AF73|5A8D9B|E8D5AD|A97899|DEC295|y|.35|다섯구획빵의청록홈·로즈깃
bread_bowl|BC9254|687DAA|E5CBA0|A07791|BAD5C9|x|.40|빈속사발의인디고내벽·크림테두리
'''
_BREAD_ROWS=[[x.strip() for x in row.split('|')] for row in _BREAD_ROWS.strip().splitlines()]
PALETTES.update({k:{'body':a,'cool':c,'inner':i,'seam':s,'highlight':h,'axis':axis,'cool_share':float(share),'basis':basis} for k,a,c,i,s,h,axis,share,basis in _BREAD_ROWS})
COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})

def _rgb(v):return tuple((int(v[i:i+2],16)/255.)**2.2 for i in (0,2,4))

def _composition(spec,color):
    """Five silhouette/composition replacements requested from the March sheet."""
    import numpy as np
    from calendar_renderer import rotation
    k=spec.key
    if k not in {'hazelnut','macadamia','sunflower_seed','cacao_bean','tonka_bean'}:return None
    b=_Builder(color);p=PALETTES[k];inside=_rgb(p['inner']);seam=_rgb(p['seam']);cream=_rgb(p['highlight'])
    if k=='hazelnut':
        # One whole pointed nut in a genuinely ragged surrounding involucre.
        b.profile([(0,-26),(12,-23),(18,-9),(17,7),(10,21),(0,25)],color=color)
        for q in range(7):
            a=q*math.tau/7
            b.blade((10*math.cos(a),-23,8*math.sin(a)),a*.28,7,29,_rgb(p['cool']),8,notches=2)
            for j in range(4):
                rr=12+j*3;xx=-rr*math.sin(a*.28)+10*math.cos(a);yy=-23+rr*math.cos(a*.28)
                b.tube([(xx,yy,5),(xx+(-1)**j*4,yy+5,6)],.7,_rgb(p['cool']))
        # A triangular opening in the shell reveals a small faceted kernel face.
        b.wedge([(-8,-8),(10,-7),(0,15)],1,inside,y=0)
        mesh,c,m,r=b.parts[-1];v,ix=mesh;mat=rotation((1,0,0),math.pi/2);v[:,:3]=v[:,:3]@mat.T+(0,3,16);v[:,3:]=v[:,3:]@mat.T
        b.tube([(-8,-5,17),(0,17,17),(10,-4,17)],.6,seam)
    elif k=='macadamia':
        # The white round kernel and three thick cracked shell segments form a triangle,
        # not the hazelnut's previous two-part hemisphere+ball composition.
        b.ball((0,-5,7),(13,13,13),inside)
        for q in range(3):
            a=q*math.tau/3+math.pi/2;cx=19*math.cos(a);cy=19*math.sin(a);pts=[];ix=[]
            for row in range(14):
                phi=.15+row/13*math.pi*.72
                for j in range(17):
                    th=-.65+j/16*1.3;rr=17
                    x=rr*math.sin(phi)*math.cos(th);y=rr*math.cos(phi);z=-rr*math.sin(phi)*math.sin(th)
                    pts.append((cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a),z-6))
            for row in range(13):
                for j in range(16):o=row*17+j;n=o+17;ix.extend((o,n,o+1,o+1,n,n+1))
            b.mesh(pts,ix,_rgb(p['cool']))
            b.tube([(cx+15*math.cos(a+th),cy+15*math.sin(a+th),4) for th in np.linspace(-.6,.6,25)],.85,cream)
    elif k=='sunflower_seed':
        # Two long dark boat shells open apart around a single narrow ivory kernel.
        for side in (-1,1):
            pts=[];ix=[]
            for row in range(25):
                u=row/24;yy=-30+60*u;ww=6*math.sin(math.pi*u)**.8
                for j in range(13):
                    a=j/12*math.pi;pts.append((side*11+ww*math.cos(a)+side*2*u,yy,-5+4*math.sin(a)))
            for row in range(24):
                for j in range(12):o=row*13+j;n=o+13;ix.extend((o,n,o+1,o+1,n,n+1))
            b.mesh(pts,ix,_rgb(p['body']))
            for j in range(4):
                off=(j-1.5)*1.8;b.tube([(side*11+off*math.sin(u*math.pi)+side*2*u,-29+58*u,.2) for u in np.linspace(0,1,65)],.25,cream)
        b.profile([(0,-28),(2,-25),(5,-11),(5,12),(2,25),(0,29)],color=inside,scale=(1,1,.7))
        b.tube([(0,y,3.7) for y in np.linspace(-23,23,50)],.22,seam)
    elif k=='tonka_bean':
        # One narrow, flattened asymmetrical seed with nonuniform ends and relief
        # wrinkles; deliberately no open shell or duplicate kernels around it.
        pts=[];ix=[]
        for row in range(41):
            u=row/40;yy=-31+62*u;ww=9*math.sin(math.pi*u)**.6*(1+.15*math.sin(u*11))
            for j in range(25):
                a=j*math.tau/24;xx=ww*math.cos(a)+2.5*math.sin(u*4);zz=2.7*math.sin(a)*(1+.2*math.sin(yy*.63+j*.7));pts.append((xx,yy,zz))
        for row in range(40):
            for j in range(24):o=row*25+j;n=o+25;ix.extend((o,n,o+1,o+1,n,n+1))
        b.mesh(pts,ix,color)
        for j in range(9):
            xx=(j-4)*1.6;b.tube([(xx*math.sin(u*math.pi)+2.5*math.sin(u*4)+.6*math.sin(u*27+j),-29+58*u,2.8+.15*math.cos(u*20+j)) for u in np.linspace(0,1,90)],.28,seam if j%2 else cream)
    else:
        # Broad reniform bean half, with an exposed broken end and two nib fragments.
        pts=[];ix=[]
        for row in range(33):
            phi=row/32*math.pi;yy=23*math.cos(phi)
            for j in range(33):
                a=j*math.tau/32;r=math.sin(phi);xx=16*r*math.cos(a)+3*math.cos(phi)**2;zz=9*r*math.sin(a)*(1-.23*math.cos(a));pts.append((xx-5,yy+8,zz))
        for row in range(32):
            for j in range(32):o=row*33+j;n=o+33;ix.extend((o,n,o+1,o+1,n,n+1))
        b.mesh(pts,ix,color)
        b.tube([(-5+2*math.sin(y*.14),y+8,9) for y in np.linspace(-17,17,70)],.75,seam)
        b.ball((-4,-10,6),(11,5,3),inside)
        for polygon,pos in [([(-6,-4),(5,-6),(8,4),(-3,7)],(16,-23,3)),([(-4,-5),(6,-2),(1,7)],(2,-32,3))]:
            b.wedge(polygon,5,inside);mesh,c,m,r=b.parts[-1];v,ii=mesh;mat=rotation((1,0,0),.6);v[:,:3]=v[:,:3]@mat.T+pos;v[:,3:]=v[:,3:]@mat.T
            b.tube([(pos[0]-4,pos[1]+2,pos[2]+3),(pos[0]+5,pos[1],pos[2]+3)],.5,seam)
    return b.finish()


def _zone_parts(spec,parts):
    """Split existing surface triangles along real faces/rims/concavities.

    The wide cool plane is an authored reflected-light surface, not a background
    sticker. Cut faces and dark creases retain their anatomical material role.
    Surface triangles are reused without fake geometry or separate decor objects.
    """
    import numpy as np
    p=PALETTES[spec.key];axis={'x':0,'y':1,'z':2}[p['axis']];allpos=np.concatenate([v[:,:3] for (v,ix),c,m,r in parts]);lo=allpos.min(0);hi=allpos.max(0);extent=np.maximum(hi-lo,1e-6);center=(lo+hi)/2
    palette={role:_rgb(p[role]) for role in ('body','cool','inner','seam','highlight')}
    source_primary=_rgb(p['body']);out=[]
    for (v,ix),source_c,m,r in parts:
        tri=ix.reshape(-1,3)
        if len(tri)<80:
            # Subdivide coarse planar facets in-place so a real cut face can hold
            # distinct rim/light/inside zones without changing its silhouette.
            vv=[];ii=[]
            for face in tri:
                a,b,c=v[face];ab=(a+b)/2;bc=(b+c)/2;ca=(c+a)/2
                for trip in ((a,ab,ca),(ab,b,bc),(ca,bc,c),(ab,bc,ca)):
                    start=len(vv);vv.extend(trip);ii.extend((start,start+1,start+2))
            v=np.asarray(vv,dtype='f4');nn=v[:,3:];nn/=np.maximum(np.linalg.norm(nn,axis=1)[:,None],1e-8);tri=np.asarray(ii,dtype='u4').reshape(-1,3)
        cent=v[tri,:3].mean(1);normal=v[tri,3:].mean(1);normal/=np.maximum(np.linalg.norm(normal,axis=1)[:,None],1e-8)
        cc=np.asarray(source_c);is_primary=np.linalg.norm(cc-np.asarray(source_primary))<.03
        # Actual cut flesh is light; deep grooves are dark. This preserves their
        # role while reflecting a different hand-selected palette on each object.
        is_inner=not is_primary and cc.mean()>.43
        is_seam=not is_primary and cc.max()<.14
        u=(cent[:,axis]-lo[axis])/extent[axis]
        side=(cent[:,0]-center[0])/extent[0]
        cool=(u<p['cool_share']) | ((normal[:,0]<-.30)&(cent[:,2]>center[2]-extent[2]*.2))
        light=(normal[:,2]>.32)&(normal[:,1]>.08)&(u>.70)
        rim=(abs(side)>.37)&(normal[:,2]>.1)
        roles=np.full(len(tri),'inner' if is_inner else 'seam' if is_seam else 'body',dtype=object)
        roles[cool]='cool'
        # Avoid washing all large frontal cut faces back into ivory.
        roles[light]='highlight'
        roles[rim & ~cool]='inner'
        roles[(normal[:,1]>.18)&(u>.45)&(u<.64)&~cool]='body'
        roles[(normal[:,1]<-.12)&(u>.40)&(u<.75)&~cool]='seam'
        if is_seam:roles[~light & ~cool]='seam'
        for role in ('body','cool','inner','seam','highlight'):
            use=tri[roles==role]
            if not len(use):continue
            used,inv=np.unique(use.reshape(-1),return_inverse=True);vv=v[used].copy();ii=inv.astype('u4')
            # Smooth normals are preserved across palette borders; this is a
            # physical surface zone, not a faceted deformation of the identity.
            tint=palette[role];metal=.08 if role in ('cool','highlight') else 0.;rough=.60 if role in ('cool','highlight') else .80
            out.append(((vv,ii),tint,metal,rough))
    return out


def geometry(spec,color,base_parts):
    if spec.key not in PALETTES:return _v2.geometry(spec,color,base_parts)
    parts=_composition(spec,color)
    if parts is None:parts=_v2.geometry(spec,color,base_parts)
    return _zone_parts(spec,parts)

INTEGRATION={
 'candidate_only':True,
 'dispatch':'For key in this COLORS use this geometry directly with raw base_parts. It calls visual v2 internally for all non-rebuilt keys; do not run v2 twice.',
 'illustrative_palette':'Cool reflected surfaces and contrasting anatomical faces are deliberately stylized, not literal natural pigment claims.',
 'march_keys': [row[0] for row in _SEED_ROWS],
 'bread_keys':[row[0] for row in _BREAD_ROWS],
 'silhouette_replacements':['hazelnut','macadamia','sunflower_seed','cacao_bean','tonka_bean'],
 'live_modules_changed':False,
}

_DESSERT_ROWS='''
pancake|D5B56F|6E9FAB|EAD8AE|9B729A|EAB4B2|x|.34|겹친원반의민트측면과로즈버터반사
crepe|D9C08C|9387BB|F0DFB9|597F98|E2ABA9|y|.38|얇은접힘의라일락·청록면분리
mille_feuille|D0AB6F|6E8EB3|EDDBC0|A66B8E|D6C78A|x|.37|파삭한층의코발트그늘·로즈크림립
opera_cake|947158|5C7F9B|DAB9B4|715183|DEBA7B|y|.42|커피층의초콜릿·페트롤·로즈단면
swiss_roll|D5B678|A180AA|EDDDBD|577F9C|B6D8D0|x|.35|나선크림의퍼플안벽·터키색겉면
baumkuchen|C7A164|718AAE|E7D2AB|A16F8D|C6D7B6|y|.39|동심나이테의블루층·로즈반사
cheesecake|E4CF8D|75A8B7|F3E3B5|AC87B0|E8B8B7|x|.40|레몬쐐기의블루측면·라일락크러스트립
pavlova|EADFCC|9AADD2|F2E8D6|AD7D9D|B8D8CD|y|.36|머랭둥지의펄블루·로즈안쪽·민트그늘
panna_cotta|E8DDC5|7DAFC4|F0D5D4|A784B6|DDD08B|x|.42|흰푸딩곡면의넓은스카이블루·로즈윗면
creme_brulee|CEAA60|8A83B4|E7CE9F|547F96|E6B3B6|y|.35|탄설탕판의골드·보라반사·청록라메킨측면
flan|D9B568|639A9E|E9D6AC|A57298|D9ACAE|x|.38|캐러멜원뿔대의터키측면·로즈광택
lokum|D8A1B1|6F9AB9|E8CBD6|8F669F|EDD990|y|.40|로즈분가루사각면의블루와레몬광택
halva|CDBB8A|8F85B2|E5D8B4|5E8C92|E0B7B8|x|.39|참깨결쐐기의라일락·민트반사
marzipan|D9C48E|80AABD|ECD7AB|AD83AF|E3B6A4|y|.36|아몬드반죽의스카이블루절단면·로즈능선
nougat|E0D3AC|91A8C6|EDD5BF|9D739C|BCD49E|x|.40|밝은사각과자의블루속벽·로즈견과자리
mochi|D7ACBF|7CA7B5|ECD5D2|906FAD|E7D591|y|.41|로즈찹쌀껍질의민트곡면·보라팥자리
 dorayaki|C29A56|817CB0|E4CBA6|547E8F|E5B4AE|x|.37|두원반사이의퍼플팥층·청록빵측면
 tanghulu|C96963|638EB8|EAC7BE|81578B|BDD9D4|y|.34|설탕막의로즈·블루반사와크림광택
sachertorte|805B4B|527F9D|C997A4|77598D|D9B978|x|.50|초콜릿쐐기의페트롤코팅·로즈잼층
 dobos_torte|BC9758|8B7AAF|E3CCAB|4C8591|DFADA8|y|.38|캐러멜부채의보라그늘·민트크림층
black_forest|74534E|668FAD|DDB7C4|805E9E|B6D8CF|x|.42|짙은시트의블루·로즈크림·보라체리반사
 tiramisu|B69B7A|6D94AA|E1C9B8|946E9D|D8C98C|y|.41|코코아층의쿨블루·로즈마스카르포네
charlotte_cake|D1B77D|818DBB|E8D4B5|A675A0|BDD9CE|x|.38|비스킷울타리의라일락측면·민트크림원통
fraiser|D8AAB0|689DAC|EBD1CC|925E8C|D5D587|y|.36|딸기단면의로즈·페트롤반사·레몬립
saint_honore|C99F5C|8392BD|E9D7B8|AA719C|B4D1BF|x|.37|슈고리의블루측면·로즈크림능선
paris_brest|C2A16A|5C929B|E5CFB0|9673A7|E4B4B1|y|.40|고리슈의터키그늘·라일락크림층
mont_blanc|B69A7B|8C7AAD|DFC4B4|4D8194|D9BF88|x|.43|밤크림실의퍼플골·청록반사·로즈절단면
baked_alaska|E4D9C5|82ADC5|EFDECF|AA84B4|D2D591|y|.41|머랭봉우리의스카이블루그늘·로즈끝
trifle|CEA7B8|5999A4|E4CBD3|8B6CAE|E3D18D|x|.40|유리속수평층의로즈·청록·라일락대비
clafoutis|D1BD83|8B86B2|E5D4B1|647E98|DFA7B5|y|.37|커스터드평면의라일락음영·블루과일자리
far_breton|C8B17B|69959F|E2CBAF|9673A3|DCADA8|x|.39|두꺼운절단면의터키그늘·자두플럼층
rice_pudding|E3D8BA|91AEC9|EEDCC6|AC86B2|E5CD91|y|.41|쌀크림낟알의펄블루·로즈·레몬
semolina_halva|C7AA6A|8B7FB1|E2CEA6|4F8799|DFB0AD|x|.40|주름진곡물원뿔대의퍼플홈·청록측면
kulfi|D5C386|68A1AE|E9D9AE|9A7AAD|E3B6B5|y|.39|긴냉과원뿔의민트벽·로즈견과면
 granita|B7D3D4|898DC4|E3CCD8|5A90A9|DDD68E|x|.43|얼음파편의아이스블루·라벤더·로즈반사
cassata|B9CE9A|668EB8|E3D8B9|A679A3|E4B9AE|y|.36|밝은피스타치오코팅의블루측면·로즈과일층
malabi|E2CBD0|74A8B5|EEDBDD|9A7EAF|DED48F|x|.40|우유푸딩의로즈윗면·민트곡면·라일락시럽면
'''
_DESSERT_ROWS=[[x.strip() for x in row.split('|')] for row in _DESSERT_ROWS.strip().splitlines()]
PALETTES.update({k:{'body':a,'cool':c,'inner':i,'seam':s,'highlight':h,'axis':axis,'cool_share':float(share),'basis':basis} for k,a,c,i,s,h,axis,share,basis in _DESSERT_ROWS})
COLORS=MappingProxyType({k:'#'+p['body'] for k,p in PALETTES.items()})
INTEGRATION['dessert_keys']=[row[0] for row in _DESSERT_ROWS]

