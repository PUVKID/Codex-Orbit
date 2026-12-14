"""Work-only 124 biological subjects; definitions are not completed images.
Scientific identities, aliases and diagnostic morphology are retained per row.
"""
import math
import numpy as np
from calendar_catalog import ObjectSpec
from decade_nature46 import _Sculpt
from calendar_renderer import sphere_mesh,_transformed,lathe
from fruit_surface import surface_tube

REVISION='46.nature.b06.1'
def rgb(h):return tuple((int(h.lstrip('#')[i:i+2],16)/255)**2.2 for i in (0,2,4))
def rows(text):return [x.split('|') for x in text.strip().splitlines()]

# scientific name | Korean display name | morphology/geometry branch | palette
BRYOPHYTES=rows('''
Marchantia polymorpha|우산이끼|umbrella|388954|B5C962|7B4A55
Lunularia cruciata|초승달우산이끼|crescent|478F53|D4D17E|553C65
Riccardia multifida|깃리카르디아|antler_thallus|84B747|D0DF8B|326F57
Ricciocarpos natans|부유리치오카르포스|floating_heart|729F3E|CECF80|754877
Conocephalum conicum|뱀가죽태|snakeskin|337B46|92BD65|764D38
Pellia epiphylla|펠리아 에피필라|fan_thallus|638F54|B4BF78|784654
Sphaerocarpos donnellii|스파이로카르포스 도넬리|balloon|95B95D|D9D6A0|526E48
Riella helicophylla|나선리엘라|spiral_wing|79983E|C5C86D|A87158
Blasia pusilla|블라시아 푸실라|flask|73A267|CED6A0|456C63
Fossombronia wondraczekii|포솜브로니아 본드라체키|ruffle_purple|77964A|BD657F|4F3D59
Monoclea forsteri|모노클레아 포르스테리|broad_tongue|367955|8CA46B|554966
Haplomitrium hookeri|하플로미트리움 후케리|three_rank|A5B35D|D3D19C|854C47
Treubia lacunosa|트레우비아 라쿠노사|shingles|4C784B|A6AC66|9A6C52
Calypogeia muelleriana|칼리포게아 뮐레리아나|rounded_leaf|74A67E|BDCFB3|465F65
Frullania dilatata|프룰라니아 딜라타타|water_pockets|835449|C68758|49684C
Porella platyphylla|포렐라 플라티필라|flat_feather|4E894D|A4B76C|85643D
Plagiochila asplenioides|플라기오킬라 아스플레니오이데스|toothed_arch|5B9C59|C0CA83|496F59
Bazzania trilobata|세갈래바짜니아|three_tips|60894A|BAC376|6F5969
Trichocolea tomentella|솜털트리코콜레아|wool_feather|85B7A1|D2E0C4|4D7B6C
Aneura pinguis|기름태|fat_ribbon|A5AC41|D9CE82|727044
Anthoceros agrestis|밭뿔이끼|long_horns|5A9150|C7BD63|6A443D
Dendroceros crispus|덴드로케로스 크리스푸스|ruffled_horns|3B8B62|A7C88A|806148
Notothylas orbicularis|짧은뿔이끼|short_horns|90AD4A|DECF81|735535
Sphagnum palustre|습지물이끼|capitulum|8EA86B|D1C892|9B5263
Polytrichum commune|솔이끼|haircap|4C7948|BE9F43|8C4334
Funaria hygrometrica|꼬마이끼|twisted_seta|759C46|BBA765|9C5939
Buxbaumia aphylla|잎없는북스바우미아|leafless_capsule|91814F|B9A47A|6B3E35
Diphyscium foliosum|디피스키움 폴리오숨|sessile_capsule|67884B|D3B575|8D5D3A
Tetraphis pellucida|네이빨이끼|stem_cups|6EAF66|D5C678|704E3D
Schistostega pennata|발광이끼|luminous_frond|A1C66B|E0D78D|477E6B
Leucobryum glaucum|흰털이끼|white_cushion|A1BBA3|E0E4CE|5A7E69
''')

LICHENS=rows('''
Cladonia cristatella|붉은병정지의|scarlet_tips|78946A|D63B37|D0CE9D
Cladonia pyxidata|잔지의|pixie_cups|8CA47A|CECE9D|6A6546
Cladonia rangiferina|순록지의|reindeer|A6B7A5|DADCC5|6C8176
Dolichousnea longissima|긴수염지의|long_beard|A7B67B|D5D6A4|718465
Ramalina menziesii|레이스지의|lace|A0B093|D5D9BA|6A806B
Alectoria sarmentosa|마녀머리지의|witch_hair|A2A66F|D1CB91|746F56
Evernia prunastri|참나무이끼지의|oakmoss|8EA58D|D4D8BD|6A7860
Letharia vulpina|늑대지의|wolf|C3C82F|ECE277|808B31
Niorma chrysophthalma|금눈지의|golden_eye|C89926|EDB746|807F47
Xanthoria parietina|노란벽지의|orange_lobes|D6952F|F0C761|887248
Flavoparmelia caperata|주름황록지의|broad_rosette|A8B85B|D5D589|6A7D4D
Parmelia sulcata|그물회색지의|net_gray|91A5A4|D0D7CD|586E74
Hypogymnia physodes|주머니지의|inflated_lobes|9EAFAC|D5DACC|4A5865
Lobaria pulmonaria|폐엽지의|lung|589245|A9B66D|76563D
Peltigera canina|개지의|dog_pelt|7C8F63|BDBB83|5F3F32
Nephroma arcticum|북극네프로마|paired_fruits|B3AD3D|D0C46B|A36436
Solorina crocea|주황밑면솔로리나|orange_under|667960|D4802C|39483D
Umbilicaria esculenta|석이|rock_tripe|5A5A55|9A9585|303E42
Dermatocarpon miniatum|가죽방패지의|leather_shield|9E8068|CFB89B|55555B
Sticta fuliginosa|구멍밑면스틱타|pored_under|7C8B6C|B7B999|665442
Cora pavonia|부채코라지의|concentric_fan|5D9C88|ADC6A4|C6B58A
Collema nigrescens|검은젤리지의|jelly|405A4B|7D8C64|232E30
Leptogium cyanescens|청회색렙토기움|blue_ruffle|6B91A2|A2B8BC|526074
Graphis scripta|문자지의|script|C3C6AE|3F4341|897B61
Rhizocarpon geographicum|지도지의|map|C4C83C|3F4A44|D7D598
Protoparmeliopsis muralis|돌꽃지의|stoneflower|9AAE68|C8C584|8C754E
Ochrolechia tartarea|분홍과녁지의|bullseye|C3BCB3|D1A7AC|8B6970
Dibaeis baeomyces|분홍막대지의|pink_lollipop|ADBDA8|DC8FA6|D7D6C0
Icmadophila ericetorum|분홍원반지의|pink_discs|A0BDAE|DC9AAB|5F8C80
Pleopsidium chlorophanum|노란각질지의|yellow_areoles|D7CB32|F3DE70|727D45
Sphaerophorus globosus|구슬가지지의|black_tips|A9AD87|393D42|D1C7A2
''')

LAND_MOLLUSCS=rows('''
Platymma tweediei|불꽃달팽이|fire|2C353B|D94B39|606B6C
Geomalacus maculosus|얼룩케리민달팽이|spotted_slug|42494A|C6B16C|8B835B
Limax maximus|표범민달팽이|leopard_slug|B3A482|504D43|D9CAB0
Ariolimax columbianus|바나나민달팽이|banana_slug|CFB83A|E0CE6E|857A38
Triboniophorus graeffei|붉은삼각민달팽이|triangle_slug|C9C4A4|C3464E|767D69
Ibycus rachelae|긴꼬리이비쿠스|longtail_semi|91A359|B38A4C|D0CC86
Testacella haliotidea|뒤조개민달팽이|tailcap_slug|A7A17E|BA8458|D4CCAD
Daudebardia rufa|다우데바르디아 루파|earcap_semi|C49369|D1B28D|84685B
Selenochlamys ysbryda|유령민달팽이|blind_slug|CBC9B7|E6E4D4|9E9E8C
Oopelta capensis|케이프방패민달팽이|shield_slug|6C6655|9A876A|C2AE87
Atopos smithi|아토포스 스미티|worm_slug|C29E7A|E2C6A5|8C6A58
Plectostoma concinnum|플렉토스토마 콘킨눔|trumpet_shell|BE9A66|E2CCA1|6B7468
Whittenia vermiculum|네축꼬임달팽이|uncoiled_shell|AE9A78|DBCFAC|746E5D
Rhiostoma housei|돌출관달팽이|detached_tube|B0986A|D6C69D|5F776D
Spiraculum parvum|날개입달팽이|winglip_shell|9C835C|D6C39A|687B68
Cyclophorus volvulus|둥근입고리달팽이|roundlip_shell|8E633D|C7A96F|A5986E
Diplommatina folliculus|디플로마티나 폴리쿨루스|ribbed_spire|BC8D54|DFC48A|8C754E
Pupilla muscorum|이끼통달팽이|toothed_barrel|9F754B|C9AB79|6D7861
Vertigo antivertigo|여덟이빨달팽이|toothed_egg|9A6946|D5B589|738A70
Clausilia bidentata|두이빨왼돌이달팽이|left_spire|805E43|BC9A6D|A4AA89
Rumina decollata|잘린탑달팽이|decollate|A08C6A|D3C29A|7F8D74
Cerion uva|포도통달팽이|striped_barrel|C6B492|5E4C3F|DCD4B9
Amphidromus inversus|암피드로무스 인베르수스|green_spire|A5B84E|DDD46D|C6A06F
Liguus fasciatus|띠나무달팽이|painted_spire|D8CEAF|BC6B4A|797858
Polymita picta|그림달팽이|painted_globe|D3B938|8C3F46|E5D9AC
Megalobulimus oblongus|넓은입큰달팽이|pinklip_oval|B69D78|D79BA2|A59D86
Powelliphanta superba|파월리판타 수페르바|amber_disc|8E6542|BD9151|414844
Acavus haemastoma|붉은입아카부스|redlip_cone|A89571|C73E4F|657163
Helicophanta bicingulata|헬리코판타 비킹굴라타|giant_egg|B8824D|D8B77C|756C5F
Sphincterochila zonata|사막백색달팽이|chalk_globe|D1CCB9|9A947C|B2BAA1
Trochulus hispidus|털껍질달팽이|hairy_disc|A68C63|D4BE91|6A6D5C
''')

POLYPS=rows('''
Montipora capricornis|두루마리판산호|scroll_plates|B97554|D7AB76|91698B
Pavona cactus|선인장잎산호|cactus_leaves|9DAD75|D0CCA0|748F86
Turbinaria reniformis|콩팥컵산호|kidney_cups|C7AA4B|E9D18C|978B58
Zoanthus sociatus|군생버튼폴립|button_colony|629A85|A8C26B|8F6E9D
Palythoa tuberculosa|매몰팔리토아|embedded_polyps|9D8D6D|D1BB8D|817E63
Anthelia glauca|푸른손안텔리아|mat_hands|93ACB5|C5D4D2|7F8A9B
Corallium rubrum|붉은귀산호|red_skeleton|B84347|E0C8AF|8F3345
Duncanopsammia axifuga|나팔던칸산호|trumpet_heads|7BA37D|BDCAA1|8F7C9E
Sarcophyton glaucum|버섯가죽산호|leather_mushroom|A79562|C6BD8A|8BA578
Lobophytum pauciflorum|손가락가죽산호|hand_leather|BC9C78|D6C2A2|967A61
Sclerophytum flexibile|유연손가락산호|soft_fingers|A9AA74|D1CFA3|7E9769
Dendronephthya hemprichi|분홍꽃양배추산호|cauliflower|CD7291|E9B8CD|B5476C
Xenia umbellata|펄싱제니아산호|pulsing|BBA4A2|DDC8BD|9C838E
Clavularia viridis|초록별폴립산호|star_mat|66A46B|B5CE96|7B6593
Tubipora musica|오르간파이프산호|organ_pipes|BD4C4B|73A68D|E3CDA2
Heliopora coerulea|푸른골격산호|blue_blades|5D92A7|A4C4C5|B3A17E
Millepora complanata|판형불산호|fire_blades|C9AD58|E4CF86|A28C56
Hydractinia echinata|가시히드라충|spiny_stolons|C88B79|E3BDB1|A47D91
Obelia geniculata|무릎히드라충|zigzag_hydroid|B7B99B|D8DDC3|A3B9AE
Sertularia cupressina|노송히드라충|cypress_hydroid|A18D68|C7BA8F|E0D9B8
Eudendrium racemosum|송이히드라충|berry_hydroid|C9806C|E6B7A2|A86462
Halecium halecinum|청어뼈히드라충|herringbone|BBA774|E0CBA0|988768
Tubastraea coccinea|주황태양산호|sun_cups|D77939|F1C262|BF4842
Fungia fungites|버섯돌산호|mushroom_septa|8B9F76|C4CAA3|697E85
Herpolitha limax|긴입돌산호|elongate_slit|909D74|C5C99C|716B58
Ctenactis echinata|가시슬리퍼산호|spiny_slipper|A7A27B|D9C9A5|818A72
Cynarina lacrymalis|눈물살산호|fleshy_donut|9B4E71|D6869C|82A47D
Fimbriaphyllia ancora|망치산호|hammer_tips|8DA36F|CFD5A2|8E75A4
Goniopora stokesi|꽃화분산호|flowerpot|9BA75B|D1D299|A06D84
Catalaphyllia jardinei|엘레강스산호|flared_tentacles|61A18D|B5CCA0|A37CB7
Plerogyra sinuosa|거품산호|bubble|B4B797|E0DFC2|8B9B86
''')

TABLES=[('bryophytes','선태식물의 작은 숲',BRYOPHYTES),('lichens','공생 지의류의 생활형',LICHENS),('land_molluscs','육상 복족류의 몸과 패각',LAND_MOLLUSCS),('polyps','산호와 히드라충의 폴립 구조',POLYPS)]
RECORDS={}
for family,title,table in TABLES:
    for scientific,name,form,*colors in table:
        key=family+'_'+scientific.lower().replace(' ','_')
        RECORDS[key]=dict(scientific_name=scientific,name=name,family=family,theme=title,form=form,palette=colors)
COLORS={k:'#'+r['palette'][0] for k,r in RECORDS.items()}
SUBJECTS={k:ObjectSpec(k,r['name'],'특집','decade_nature_b06_'+k,COLORS[k],1,1,64,64,r['scientific_name']+'; '+r['form']) for k,r in RECORDS.items()}
SUBJECT_THEMES={k:r['theme'] for k,r in RECORDS.items()}
EVENT_KINDS={k:[] for k in RECORDS}

def curve(points,n=30):
    p=np.array(points,float);out=[]
    for i in range(len(p)-1):
        p0=p[max(i-1,0)];p1=p[i];p2=p[i+1];p3=p[min(i+2,len(p)-1)]
        for t in np.linspace(0,1,max(3,n//(len(p)-1)),endpoint=False):out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t*t*t))
    return np.array(out+[p[-1]])

def triangle_mesh(points,faces):
    p=np.array(points,float);f=np.array(faces,int);q=p[f];n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]);norm=np.linalg.norm(n,axis=1);ok=norm>1e-9;q=q[ok];n=n[ok]/norm[ok,None]
    return np.column_stack((q.reshape(-1,3),np.repeat(n,3,axis=0))).astype('f4'),np.arange(q.size//3,dtype='u4')

def grid_mesh(grid):
    g=np.array(grid);ny,nx=g.shape[:2];faces=[]
    for y in range(ny-1):
        for x in range(nx-1):
            a=y*nx+x;faces.extend([(a,a+nx,a+1),(a+1,a+nx,a+nx+1)])
    return triangle_mesh(g.reshape(-1,3),faces)

def blade(s,points,width,c,twist=0,lobes=0):
    p=curve(points,26);grid=[]
    for i,pt in enumerate(p):
        t=i/(len(p)-1);d=p[min(i+1,len(p)-1)]-p[max(0,i-1)];d/=max(np.linalg.norm(d),1e-8);side=np.cross(d,[0,0,1.])
        if np.linalg.norm(side)<.01:side=np.cross(d,[0,1.,0])
        side/=np.linalg.norm(side);normal=np.cross(side,d);a=twist*t;ss=side*math.cos(a)+normal*math.sin(a);nn=normal*math.cos(a)-side*math.sin(a)
        w=width*(.10+.90*math.sin(math.pi*t)**.55)*(1+.16*math.sin(lobes*t*math.tau) if lobes else 1)
        grid.append([pt+ss*w*u+nn*width*.18*(1-u*u)*math.sin(math.pi*t) for u in np.linspace(-1,1,7)])
    s.add(grid_mesh(grid),c)
    # A dark underside is a genuine second lamina, not a decorative base slab.
    gg=np.array(grid);gg[:,:,2]-=.16;s.add(grid_mesh(gg[:,::-1]),tuple(x*.65 for x in c))

def tube(s,points,radii,c,sides=12):
    p=np.array(points,float);rr=np.broadcast_to(np.array(radii,float),len(p));verts=[]
    for i,pt in enumerate(p):
        d=p[min(i+1,len(p)-1)]-p[max(0,i-1)];d/=max(np.linalg.norm(d),1e-9);up=np.eye(3)[np.argmin(np.abs(d))];u=np.cross(d,up);u/=np.linalg.norm(u);w=np.cross(d,u)
        verts.extend([pt+rr[i]*(u*math.cos(a)+w*math.sin(a)) for a in np.linspace(0,math.tau,sides,endpoint=False)])
    faces=[]
    for i in range(len(p)-1):
        for j in range(sides):a=i*sides+j;b=i*sides+(j+1)%sides;faces.extend([(a,b,a+sides),(b,b+sides,a+sides)])
    s.add(triangle_mesh(verts,faces),c)

def cup(s,pos,r,h,c,inside=None,flute=0):
    x,y,z=pos;grid=[]
    for t in np.linspace(0,1,14):
        rad=r*(.22+.78*t**.7)
        grid.append([(x+rad*(1+.05*math.sin(flute*a))*math.cos(a),y+h*t,z+rad*(1+.05*math.sin(flute*a))*math.sin(a)) for a in np.linspace(0,math.tau,49)])
    s.add(grid_mesh(grid),c);inner=np.array(grid);inner[:,:,0]=x+(inner[:,:,0]-x)*.88;inner[:,:,2]=z+(inner[:,:,2]-z)*.88;s.add(grid_mesh(inner[:,::-1]),inside if inside is not None else tuple(v*.65 for v in c))
    s.ell((x,y+.5,z),(r*.23,.7,r*.23),c)

def branch(s,start,length,angle,depth,c,radius=1.1,spread=.5,plane=.3):
    p=np.array(start,float);end=p+[length*math.sin(angle),length*math.cos(angle),length*plane*.25];s.rod([tuple(p),tuple(end)],radius,c)
    if depth:
        for sign in (-1,1):branch(s,end,length*.64,angle+spread*sign,depth-1,c,radius*.65,spread,plane*-1)

def shoot(s,points,leaf_length,leaf_width,c,arrangement=2,serrate=0):
    p=curve(points,15);s.rod(p,.55,tuple(x*.64 for x in c))
    for j in range(2,len(p)-1):
        for q in range(arrangement):
            a=q*math.tau/arrangement+(j%2)*.35;st=p[j];tip=st+[leaf_length*math.cos(a),leaf_length*.48,leaf_length*math.sin(a)*.7]
            blade(s,[st,(st+tip)*.5+[0,.6,0],tip],leaf_width,c,twist=.25*math.sin(a),lobes=serrate)

def bryophyte(s,f,a,b,c):
    if f=='umbrella':
        for sign in [-1,1]:blade(s,[(-20*sign,-17,0),(0,-12,2),(20*sign,-5,0)],7,a,lobes=3)
        for x,h in [(-11,17),(9,29)]:
            s.rod([(x,-9,0),(x,h,0)],.8,c)
            for j in range(8):q=j*math.tau/8;blade(s,[(x,h,0),(x+6*math.cos(q),h+2,6*math.sin(q)),(x+10*math.cos(q),h-2,10*math.sin(q))],2.6,b)
    elif f=='crescent':
        for q in [-1,0,1]:blade(s,[(q*5,-20,0),(q*11,0,3),(q*16+3,22,0)],6,a,lobes=2)
        for x,y in [(-11,3),(9,14),(2,-8)]:
            pts=[(x+4*math.cos(t),y+2,4*math.sin(t)+4) for t in np.linspace(0,math.pi,30)];s.rod(pts,.65,b)
            for j in range(5):s.ell((x-2+j,y+2,5),( .5,.5,.5),c)
    elif f=='antler_thallus':
        for side in [-1,1]:
            blade(s,[(side*4,-26,0),(side*6,-1,2),(side*15,24,0)],1.8,a)
            for j in range(7):
                y=-19+j*6;x=side*(5+j)
                for sign in [-1,1]:
                    end=np.array([x+sign*(8+j%3*2),y+5,1]);blade(s,[(x,y,1),end],1.3,a)
                    for q in [-1,1]:blade(s,[end,end+[q*4,5,1]],.8,b)
    elif f=='floating_heart':
        for x,y,z,ang in [(-13,7,0,-.4),(12,-5,4,.3)]:
            for sign in [-1,1]:blade(s,[(x,y-12,z),(x+sign*9,y+4,z+3),(x+sign*3,y+12,z)],5.5,a)
            for j in range(9):blade(s,[(x-8+j*2,y-8,z),(x-9+j*2,y-11,z-2),(x-10+j*2,y-13,z-4)],.7,c)
    elif f=='snakeskin':
        for sign in [-1,1]:
            blade(s,[(0,-25,0),(sign*9,-5,3),(sign*17,20,0)],8,a,lobes=2)
            for j in range(7):s.rod([(sign*3,-18+j*5,3),(sign*10,-15+j*5,4),(sign*16,-18+j*5,2)],.28,b)
        s.rod([(0,-18,3),(0,15,3)],.5,c)
    elif f in ('fan_thallus','broad_tongue','fat_ribbon'):
        specs={'fan_thallus':[(0,-20,0,-25,17,4,8),(0,-20,0,2,26,2,9),(0,-20,0,25,13,8,7)],'broad_tongue':[(-17,-20,0,-8,22,3,10),(-2,-18,2,16,30,0,13)],'fat_ribbon':[(-25,-10,0,5,15,0,7),(0,-16,5,25,9,8,9)]}[f]
        for x,y,z,tx,ty,tz,w in specs:blade(s,[(x,y,z),((x+tx)*.5,(y+ty)*.5+5,z+5),(tx,ty,tz)],w,a,twist=.3,lobes=2 if f!='fat_ribbon' else 0)
    elif f=='balloon':
        for j in range(17):
            t=j*2.399;rr=4+math.sqrt(j)*4;x=rr*math.cos(t);z=rr*math.sin(t)*.6;cup(s,(x,-15,z),3.2,8+j%3*3,a,b)
    elif f=='spiral_wing':
        pts=[(3*math.sin(t*.3),t-24,3*math.cos(t*.3)) for t in np.linspace(0,48,65)];s.rod(pts,.55,c)
        grid=[]
        for t in np.linspace(0,48,90):grid.append([(3*math.sin(t*.3)+r*math.cos(t*.42),t-24,3*math.cos(t*.3)+r*math.sin(t*.42)) for r in np.linspace(0,8,9)])
        s.add(grid_mesh(grid),a)
        for h in [-15,2,19]:s.ell((4,h,4),(2,3,2),b)
    elif f=='flask':
        for sign in [-1,1]:blade(s,[(0,-24,0),(sign*10,-7,4),(sign*22,13,0)],6,a,lobes=4)
        for x,y in [(-7,-1),(8,10)]:s.ell((x,y,5),(2.3,4,2),b);cup(s,(x,y+2,5),1.1,5,c)
    elif f=='ruffle_purple':
        for j in range(9):
            x=-23+j*5.5;blade(s,[(x,-17,0),(x-4,-3,4),(x+3,12+j%3*4,2)],4.7,a if j%3 else c,twist=1.7,lobes=5)
        for x in [-14,12]:s.rod([(x,-8,0),(x+3,25,0)],.7,c);s.ell((x+3,25,0),(3.4,3.4,3.4),c)
    elif f in ('three_rank','shingles','rounded_leaf','water_pockets','flat_feather','toothed_arch','three_tips','wool_feather','luminous_frond'):
        config={'three_rank':([(0,-22,0),(1,0,1),(4,24,0)],7,3,3), 'shingles':([(-13,-22,0),(-4,-1,2),(16,20,0)],8,4,2),'rounded_leaf':([(-23,-14,0),(-1,-4,3),(22,15,1)],6,4,2),'water_pockets':([(-15,-24,0),(0,0,2),(10,20,0)],5,3,2),'flat_feather':([(-23,-18,0),(0,0,1),(19,22,1)],8,2.2,2),'toothed_arch':([(-24,-20,0),(-16,15,0),(6,24,3),(25,9,5)],8,3,2),'three_tips':([(-12,-25,0),(0,0,2),(23,22,2)],7,2.6,3),'wool_feather':([(-20,-25,0),(-3,0,1),(17,22,0)],11,.8,2),'luminous_frond':([(-18,-18,0),(-2,1,0),(18,23,0)],7,1.5,2)}[f]
        pts,L,w,n=config;shoot(s,pts,L,w,a,n,serrate=9 if f=='toothed_arch' else 0)
        if f=='flat_feather':
            for sign in [-1,1]:shoot(s,[(0,-2,0),(sign*17,2,0),(sign*26,14,1)],4,1.3,b,2)
        if f=='water_pockets':
            for y in range(-16,20,5):s.ell((4,y,4),(2,2.8,2),b)
        if f=='three_tips':
            for x,y in [(-6,-7),(4,7),(13,17)]:
                for q in [-1,0,1]:blade(s,[(x,y,4),(x+q*2,y+3,5),(x+q*3,y+5,4)],.9,b)
        if f=='wool_feather':
            for sign in [-1,1]:
                for y in range(-15,18,5):shoot(s,[(0,y,2),(sign*12,y+3,2),(sign*20,y+8,1)],3,.3,b,2)
    elif f in ('long_horns','ruffled_horns','short_horns'):
        for j in range(7):
            t=j*math.tau/7;blade(s,[(0,-20,0),(12*math.cos(t),-16,7*math.sin(t)),(23*math.cos(t),-9,14*math.sin(t))],6,a,twist=.8 if f=='ruffled_horns' else .2,lobes=4)
        for j in range(7 if f!='short_horns' else 3):
            x=-18+j*5;y=-11;h=29+j%3*6 if f!='short_horns' else 8
            pts=curve([(x,y,2),(x+2,y+h*.5,3),(x+4,y+h,1)],25);tube(s,pts,np.linspace(.8,.13,len(pts)),b if j%2 else c)
    elif f=='capitulum':
        for j in range(9):
            t=j*2.399;x=math.cos(t)*math.sqrt(j)*6;z=math.sin(t)*math.sqrt(j)*4;y=-18+j%3*5
            shoot(s,[(x,y-4,z),(x,y+13,z)],3,.8,a,3)
            for q in range(5):aa=q*math.tau/5;shoot(s,[(x,y+12,z),(x+6*math.cos(aa),y+18,z+6*math.sin(aa))],2,.6,b,2)
    elif f=='haircap':
        for j in range(5):
            x=-17+j*8;shoot(s,[(x,-25,0),(x+2,-6,2),(x+3,2+j%2*5,0)],6,1.2,a,5)
            s.rod([(x+2,-3,0),(x+4,24+j%2*7,0)],.65,c);s.ell((x+4,25+j%2*7,0),(2.8,4,2.8),b);s.cone((x+4,28+j%2*7,0),3,6,c,sides=8)
    elif f=='twisted_seta':
        for j in range(5):
            x=-18+j*8;shoot(s,[(x,-23,0),(x,-10,0)],3,1,a,3);s.rod(curve([(x,-12,0),(x+7,14+j%2*7,1),(x+2,21+j%2*7,4)],35),.5,c);s.ell((x+1,21+j%2*7,4),(4,2.2,2),b,angle=.6)
    elif f=='leafless_capsule':
        s.rod([(-7,-24,0),(-3,8,0)],1,c);s.ell((2,12,0),(10,6,5),b,angle=-.35);s.rod([(-6,10,5),(4,16,4),(12,13,3)],.7,c);cup(s,(12,12,0),2.1,3,c)
        for j in range(6):blade(s,[(-7,-25,0),(-10+j*1.5,-21,1),(-12+j*2,-20,0)],.5,a)
    elif f=='sessile_capsule':
        for j in range(7):
            aa=j*math.tau/7;blade(s,[(0,-19,0),(9*math.cos(aa),-6,7*math.sin(aa)),(15*math.cos(aa),12,10*math.sin(aa))],4,a)
        s.ell((0,-2,0),(7,13,6),b);cup(s,(0,10,0),3,4,c)
        for j in range(16):aa=j*math.tau/16;s.rod([(3*math.cos(aa),14,3*math.sin(aa)),(2*math.cos(aa),19,2*math.sin(aa))],.22,b)
    elif f=='stem_cups':
        for x,y in [(-17,-8),(0,5),(16,-1)]:shoot(s,[(x,-24,0),(x,y,0)],4,1.6,a,4);cup(s,(x,y,0),4,5,b)
    elif f=='white_cushion':
        for j in range(31):
            t=j*2.399;rr=math.sqrt(j)*4;x=rr*math.cos(t);z=rr*math.sin(t)*.65;h=10+13*math.sqrt(max(0,1-(rr/25)**2));shoot(s,[(x,-20,z),(x*.85,-20+h,z*.85)],3,.9,a if j%3 else b,3)
    else:raise KeyError(f)

def lichen(s,f,a,b,c):
    if f=='scarlet_tips':
        for x,h,z in [(-19,12,0),(-7,25,3),(8,17,-3),(20,30,2)]:
            s.rod(curve([(x,-20,z),(x-3,-3,z+2),(x,h,z)],24),1.8,a)
            for j in [-1,0,1]:s.ell((x+j*1.8,h+j%2*1.2,z),(2.5,2.1,2.5),b)
            for q in range(3):blade(s,[(x,-18,z),(x+q*2-2,-13,z+2),(x+q*3-3,-10,z)],1.8,c)
    elif f=='pixie_cups':
        for x,y,z,r,h in [(-17,-18,-3,7,17),(2,-20,4,10,28),(20,-18,-2,5,12)]:cup(s,(x,y,z),r,h,a,c,flute=8)
    elif f in ('reindeer','wolf','black_tips'):
        if f=='reindeer':
            for x,y,z,L,ang in [(-18,-22,-5,17,-.3),(0,-24,3,23,.1),(18,-20,0,16,.4)]:branch(s,(x,y,z),L,ang,4,a,.9,.5,.5)
        elif f=='wolf':
            for q in [-1,1]:
                branch(s,(0,-24,0),23,q*.4,3,a,1.4,.65,.7)
                for j in range(5):blade(s,[(q*10,-2+j*5,2),(q*(17+j),2+j*5,3),(q*(25+j*.5),8+j*5,0)],2.3,b,twist=.8)
        else:
            for x,z,ang in [(-15,0,-.25),(1,4,.1),(17,-2,.3)]:
                branch(s,(x,-25,z),22,ang,3,a,1.1,.45,.4)
                for j in [-1,0,1]:s.ell((x+j*9,20-abs(j)*3,z+3),(2.7,3.4,2.7),b)
    elif f in ('long_beard','witch_hair'):
        for j in range(19 if f=='long_beard' else 28):
            if f=='long_beard':pts=[(-12+j*1.2,26,0),(-20+j*1.8,6,j%3*2),(-12+j*1.2,-28-j%4*2,math.sin(j)*4)]
            else:
                t=j*2.399;pts=[(-18,10,0),(-4+18*math.sin(t),6+11*math.cos(t),j%4*3),(26+7*math.sin(t),-19+9*math.cos(t),j%3*3)]
            s.rod(curve(pts,45),.4 if f=='long_beard' else .3,a if j%4 else b)
    elif f=='lace':
        for j in range(7):
            for q in range(4):
                x=-22+j*7;y=-20+q*12;pts=[(x+4.5*math.cos(t),y+7*math.sin(t),3*math.sin(t+j*.3)) for t in np.linspace(0,math.tau,35)];s.rod(pts,.65,a if q%2 else b)
        s.rod([(-23,26,0),(-8,31,0),(19,27,0)],1.1,c)
    elif f=='oakmoss':
        for sign in [-1,1]:
            blade(s,[(0,24,0),(sign*10,3,4),(sign*25,-19,0)],3.7,a,twist=1.)
            for j in range(4):blade(s,[(sign*(5+j*4),15-j*7,2),(sign*(16+j*2),8-j*7,5),(sign*(24+j*2),-2-j*7,3)],2.1,b,twist=-.6)
    elif f=='golden_eye':
        for x,y,z,r in [(-16,-5,-1,5),(1,4,3,8),(20,-9,0,6)]:
            cup(s,(x,y,z),r,5,a,b,flute=11)
            for j in range(12):t=j*math.tau/12;s.rod([(x+r*math.cos(t),y+5,z+r*math.sin(t)),(x+(r+5)*math.cos(t),y+8,z+(r+5)*math.sin(t))],.4,c)
        for q in [-1,1]:branch(s,(0,-25,0),19,q*.45,2,a,.9,.6)
    elif f in ('orange_lobes','broad_rosette','net_gray','stoneflower'):
        n,w,L={'orange_lobes':(11,5,24),'broad_rosette':(7,8,28),'net_gray':(5,6,32),'stoneflower':(18,2.6,24)}[f]
        for j in range(n):
            t=j*math.tau/n;st=np.array([0,-5,0]);tip=np.array([L*math.cos(t),L*math.sin(t)-5,2*math.sin(j)])
            blade(s,[st,tip*.55+[0,0,4],tip],w,a,twist=.4 if j%2 else -.3,lobes=5 if f=='broad_rosette' else 2)
            if f=='net_gray':
                for q in [0,1,2]:
                    mid=st*.3+tip*.7+[q-1,0,5];s.rod([tuple(st+[0,0,4]),tuple(mid),tuple(tip+[0,0,1])],.3,b)
        if f in ('orange_lobes','stoneflower'):
            for x,y,r in [(-9,0,3),(5,7,4),(13,-12,2.8),(-3,-15,3.6)]:cup(s,(x,y,5),r,1.8,b,c)
    elif f=='inflated_lobes':
        for j in range(6):
            x=-20+j*8;pts=curve([(0,-20,0),(x,-4,j%2*3),(x+3,14+j%3*5,2)],30);tube(s,pts,np.linspace(3,4,len(pts)),a)
            cup(s,(x+3,14+j%3*5,2),4,3,a,c)
    elif f in ('lung','dog_pelt','paired_fruits','orange_under','rock_tripe','leather_shield','pored_under','jelly','blue_ruffle'):
        layouts={
          'lung':[(-4,-24,0,-25,12,5,12),(0,-20,2,7,29,0,14),(7,-15,4,30,11,0,10)],
          'dog_pelt':[(-22,-12,0,-2,19,9,15),(-4,-15,0,24,12,0,13)],
          'paired_fruits':[(-25,-14,0,-8,22,6,12),(-7,-18,0,21,20,7,13)],
          'orange_under':[(-22,-23,0,-12,13,15,12),(-10,-16,3,25,18,0,15)],
          'rock_tripe':[(-2,-15,0,-20,20,7,17),(1,-17,0,23,24,2,15)],
          'leather_shield':[(0,-22,0,-28,10,7,15),(0,-22,0,3,28,3,14),(0,-22,0,25,8,6,12)],
          'pored_under':[(-23,-17,0,-8,24,12,15),(-6,-17,0,24,18,4,13)],
          'jelly':[(-26,-18,0,-10,22,0,8),(-12,-20,0,11,19,8,10),(3,-22,1,28,10,3,9)],
          'blue_ruffle':[(-16,-20,0,-25,15,3,8),(-5,-21,0,-5,25,8,11),(6,-22,0,25,12,3,9)]}
        for j,(x,y,z,tx,ty,tz,w) in enumerate(layouts[f]):
            col=b if f in ('orange_under','pored_under') and j==0 else a
            blade(s,[(x,y,z),((x+tx)*.5,(y+ty)*.5,10),(tx,ty,tz)],w,col,twist=1.6 if f in ('jelly','blue_ruffle','rock_tripe') else .9,lobes=9 if f=='blue_ruffle' else 4)
        if f=='lung':
            for q in range(5):
                y=-14+q*7;pts=[(-19,y,7),(-9,y+3,10),(0,y,12),(9,y+3,10),(20,y,6)];s.rod(pts,.5,b)
            for x in [-13,-4,5,14]:s.rod([(x,-12,8),(x+2,6,12),(x,19,6)],.4,b)
        elif f=='dog_pelt':
            for j in range(17):x=-23+j*2.5;s.rod([(x,-12,2),(x+1,-21-j%3*3,3)],.45,c)
        elif f=='paired_fruits':
            for x,y in [(-14,11),(15,13)]:s.ell((x,y,12),(6,4,2),c)
        elif f=='rock_tripe':s.rod([(0,-21,0),(0,-29,-4)],2.5,c)
        elif f=='pored_under':
            for j in range(15):t=j*2.399;rr=4+3*math.sqrt(j);s.ell((-10+rr*math.cos(t),7+rr*math.sin(t),13),(1.3,1.3,.4),c)
    elif f=='concentric_fan':
        grid=[]
        for r in np.linspace(2,31,28):grid.append([(r*math.cos(t),-18+r*math.sin(t),5*math.sin(r*.17)+.13*r) for t in np.linspace(0,math.pi,55)])
        g=np.array(grid)
        for j in range(len(g)-1):s.add(grid_mesh(g[j:j+2]),[a,b,c,a,b][j%5])
    elif f in ('script','map','bullseye','yellow_areoles','pink_discs'):
        # Required natural substrate is specific to this attached growth form.
        if f=='script':
            s.rod(curve([(-12,-28,-7),(0,-4,-9),(10,29,-6)],30),8,a)
            for j in range(14):x=-7+j%4*4;y=-22+(j//4)*14;s.rod(curve([(x,y,1),(x-3,y+4,2),(x+2,y+8,2),(x+1,y+12,1)],19),.65,b)
        elif f=='map':
            s.fin([(-28,-16,-4),(-15,22,-7),(12,27,-5),(28,-3,-4),(8,-24,-2)],5,b)
            for j in range(47):t=j*2.399;rr=math.sqrt(j)*3.3;x=rr*math.cos(t);y=rr*math.sin(t);s.ell((x,y,2),(2.4+j%3*.4,2.4,.7),a)
        elif f=='bullseye':
            blade(s,[(-25,-22,-4),(-11,10,-2),(25,20,-2)],15,a,lobes=6)
            for x,y,r in [(-10,-10,6),(4,8,9),(19,19,4)]:cup(s,(x,y,2),r,1.4,a,b)
        elif f=='yellow_areoles':
            s.fin([(-12,-29,-4),(-24,-4,-7),(-8,26,-4),(11,19,-3),(22,-16,-1)],5,c)
            for j in range(28):t=j*2.399;rr=math.sqrt(j)*3.3;s.ell((rr*math.cos(t),rr*math.sin(t),2),(2.7,3.2,1.2),a if j%4 else b)
        else:
            s.rod([(-23,-21,-6),(-3,0,-6),(20,24,-6)],6,a)
            for x,y,r in [(-18,-13,5),(-5,2,8),(12,19,6)]:s.ell((x,y,2),(r,r,.9),b)
    elif f=='pink_lollipop':
        for x,h,z,r in [(-20,5,0,5),(-6,21,4,8),(13,11,-2,6),(24,27,0,5)]:
            s.rod([(x,-22,z),(x-2,h,z)],1.2,c);s.ell((x-2,h,z),(r,r*.5,r),b)
        for j in range(17):t=j*2.399;rr=math.sqrt(j)*4;s.ell((rr*math.cos(t),-23,rr*math.sin(t)*.45),(3,1.2,2),a)
    else:raise KeyError(f)

def soft_foot(s,points,width,height,c):
    p=curve(points,45);grid=[]
    for j,pt in enumerate(p):
        t=j/(len(p)-1);w=width*(.07+.93*math.sin(math.pi*t)**.55);h=height*(.16+.84*math.sin(math.pi*t)**.5)
        tangent=p[min(j+1,len(p)-1)]-p[max(j-1,0)];tangent/=max(np.linalg.norm(tangent),1e-8);side=np.cross(tangent,[0,1.,0])
        if np.linalg.norm(side)<.05:side=np.array([0.,0,1.])
        side/=np.linalg.norm(side);up=np.cross(side,tangent)
        grid.append([pt+side*w*math.cos(q)+up*h*max(-.2,math.sin(q)) for q in np.linspace(0,math.tau,25)])
    s.add(grid_mesh(grid),c);head=p[-3]
    for sign in [-1,1]:
        start=head+np.array([0,1,sign*width*.4]);tip=start+np.array([3,5,sign*3]);s.rod([start,tip],.4,c);s.ell(tip,(.7,.7,.7),rgb('333D3D'))
        s.rod([head+[0,0,sign*.6],head+[3,1,sign*2]],.25,c)
    return p

def shell(s,center,R,turns,spire,a,b,c,style='plain',phase=0,flatten=1):
    n=240;tt=np.linspace(0,turns*math.tau,n);progress=tt/tt[-1];angle=tt-tt[-1]+phase
    radius=R*(.035+.965*progress**1.65);rad=radius*.43
    pts=np.column_stack((radius*np.cos(angle),spire*(1-progress),radius*np.sin(angle)*flatten))+np.array(center)
    if style=='decollate':keep=progress>.26;pts=pts[keep];rad=rad[keep]
    if style=='ribbed':rad*=1+.09*np.sin(np.linspace(0,turns*math.tau*15,len(rad)))
    tube(s,pts,rad,a,sides=20)
    tube(s,pts[-45:],rad[-45:]*.86,c,sides=20)
    # A lip is an open annulus following the actual tube, with a dark aperture.
    end=pts[-1];tangent=pts[-1]-pts[-2];tangent/=np.linalg.norm(tangent);up=np.eye(3)[np.argmin(abs(tangent))];u=np.cross(tangent,up);u/=np.linalg.norm(u);v=np.cross(tangent,u)
    ring=[]
    for rr in [rad[-1]*.86,rad[-1]*1.04]:ring.append([end+rr*(u*math.cos(t)+v*math.sin(t)) for t in np.linspace(0,math.tau,49)])
    s.add(grid_mesh(ring),b)
    if style in ('bands','axial','painted','ribbed'):
        for q in [-.7,.2,.8] if style!='axial' else [-.2,.6]:
            line=[]
            for j,pt in enumerate(pts):
                d=pts[min(j+1,len(pts)-1)]-pts[max(0,j-1)];d/=max(np.linalg.norm(d),1e-8);su=np.cross(d,[0,1.,0]);su/=max(np.linalg.norm(su),1e-8);sv=np.cross(d,su);line.append(pt+rad[j]*(su*math.cos(q)+sv*math.sin(q)))
            s.rod(line,.35,b)
    return pts,rad,end,u,v

def mollusc(s,f,a,b,c):
    slug_forms={
      'spotted_slug':([(-27,-4,0),(-4,-2,1),(24,6,3)],5,5),
      'leopard_slug':([(-28,-13,0),(-15,8,1),(5,18,2),(24,4,3)],5,6),
      'banana_slug':([(-26,-19,0),(-9,-8,1),(12,2,3),(22,22,2)],6,7),
      'triangle_slug':([(-24,-6,0),(-7,-2,2),(14,5,3)],10,5),
      'blind_slug':([(-27,-14,0),(-9,-2,2),(7,12,1),(21,15,0)],3,3),
      'shield_slug':([(-20,-12,0),(-12,1,1),(7,12,0),(21,8,1)],8,7),
      'worm_slug':([(-24,-24,0),(-21,-2,2),(-2,15,3),(22,22,0)],2.5,3),
      'longtail_semi':([(-32,-20,0),(-13,-15,2),(3,-5,1),(17,16,0)],4,4),
      'tailcap_slug':([(-26,12,0),(-12,1,2),(5,-7,2),(26,-6,0)],5,4),
      'earcap_semi':([(-22,-20,0),(-7,-10,0),(8,3,2),(24,18,0)],5,5),
    }
    if f in slug_forms:
        points,w,h=slug_forms[f];p=soft_foot(s,points,w,h,a)
        if f in ('spotted_slug','leopard_slug'):
            for j in range(24):
                t=.13+.72*(j/24);ix=int(t*(len(p)-1));pt=p[ix]+[0,h*.65,(j%3-1)*w*.55];s.ell(pt,(1.2 if f=='spotted_slug' else 2.2,.5,.85),b)
        elif f=='triangle_slug':
            # Athoracophoridae has one, not two, pairs of sensory tentacles.
            s.parts=[part for j,part in enumerate(s.parts) if j not in (3,6)]
            for u,v in [((-11,1,7),(3,11,7)),((3,11,7),(11,3,7)),((11,3,7),(-11,1,7))]:s.rod([u,v],.8,b)
        elif f=='shield_slug':
            blade(s,[(-16,-9,4),(-5,12,7),(8,16,1)],8,b,twist=.5)
        elif f=='banana_slug':
            s.rod(curve([(-8,-6,6),(5,1,9),(17,15,4)],25),.5,b);s.ell((5,6,6),(1.2,1,.3),c)
        elif f=='blind_slug':
            # Eyeless subterranean species: replace external eyes with short
            # sensory papillae rather than the standard long ocular stalks.
            s.parts=s.parts[:1]
            for sign in [-1,1]:s.rod([(18,15,sign),(21,16,sign*1.7)],.4,b)
        elif f=='worm_slug':
            for j in range(12):pt=p[4+j*3];s.rod([pt+[0,1.8,-1.7],pt+[0,2.2,1.7]],.25,b)
        elif f=='longtail_semi':shell(s,(3,-2,0),6,2,5,b,c,a,'bands',phase=.5)
        elif f=='tailcap_slug':
            blade(s,[(-25,11,0),(-20,19,3),(-12,13,0)],5,b,twist=.8)
        elif f=='earcap_semi':shell(s,(-13,-7,0),5,1.3,2,b,c,a,phase=-.3,flatten=.7)
        return
    if f=='uncoiled_shell':
        # Whittenia's detached final whorls rotate around three additional
        # axes, rather than pretending an ordinary one-axis helix is four-axis.
        p=[];last=np.array([-8.,-22.,0.])
        for j,axis in enumerate([(0,1,0),(1,0,0),(0,0,1),(1,1,.2)]):
            axis=np.array(axis,float);axis/=np.linalg.norm(axis);up=np.eye(3)[np.argmin(abs(axis))];u=np.cross(axis,up);u/=np.linalg.norm(u);w=np.cross(axis,u);R=3+j*3
            seg=[last+R*(u*(math.cos(t)-1)+w*math.sin(t))+axis*(t*.7) for t in np.linspace(0,math.tau*(1.7 if j==0 else .85),70)]
            p.extend(seg);last=seg[-1]
        p=np.array(p);tube(s,p,np.linspace(.35,2.7,len(p)),a,16);tube(s,p[-25:],np.linspace(1.9,2.3,25),c,16);return
    if f in ('trumpet_shell','detached_tube'):
        if f=='trumpet_shell':pts,rr,end,u,v=shell(s,(-7,-17,0),8,5,38,a,b,c,'ribbed')
        else:pts,rr,end,u,v=shell(s,(-9,-6,-2),16,3,8,a,b,c,'bands')
        ext=curve([end,end+[9,-3,2],end+[16,-12,4],end+[11,-20,10]],36);radii=np.linspace(rr[-1],rr[-1]*1.3,len(ext));tube(s,ext,radii,a,18);tube(s,ext[-13:],radii[-13:]*.85,c,18)
        if f=='detached_tube':s.rod([tuple(end+[2,3,1]),tuple(end+[4,9,0]),tuple(end+[1,10,2])],1,b)
        return
    cfg={
     'fire':((-8,6,0),16,2.8,5,'plain',.15,.8,[(-26,-15,0),(-7,-10,1),(24,-3,0)],7,5),
     'winglip_shell':((-4,-3,0),19,2.4,4,'ribbed',-.4,.8,None,0,0),
     'roundlip_shell':((-8,1,-2),18,3.3,11,'bands',.4,1,[(-25,-17,0),(-2,-12,0),(27,-2,1)],5,4),
     'ribbed_spire':((-5,-25,0),8,8,49,'ribbed',0,1,None,0,0),
     'toothed_barrel':((-5,-26,0),12,6,38,'plain',.4,.9,None,0,0),
     'toothed_egg':((-3,-24,0),14,4.2,28,'plain',-.2,.8,None,0,0),
     'left_spire':((-4,-26,0),7,9.5,54,'ribbed',.4,-1,None,0,0),
     'decollate':((-8,-23,0),11,6,49,'decollate',.1,.9,[(-23,-25,0),(-6,-22,1),(22,-16,0)],4,3),
     'striped_barrel':((-7,-23,0),13,6.5,43,'axial',.15,.9,None,0,0),
     'green_spire':((-11,-18,0),13,5,38,'bands',-.5,1,[(-21,-23,0),(-1,-17,0),(20,-7,0)],4,4),
     'painted_spire':((4,-22,0),12,5.7,44,'painted',.8,1,None,0,0),
     'painted_globe':((-12,5,0),18,3.4,18,'bands',-.4,1,[(-27,-13,0),(0,-9,0),(26,9,1)],6,4),
     'pinklip_oval':((-7,-16,0),17,4.3,30,'plain',.35,1,[(-24,-24,0),(2,-16,0),(27,5,0)],7,5),
     'amber_disc':((0,6,0),22,3.2,4,'bands',-.6,.8,[(-25,-17,0),(-8,-12,1),(18,-20,2),(25,-7,1)],5,4),
     'redlip_cone':((-8,-16,0),18,4.8,27,'bands',.2,.9,None,0,0),
     'giant_egg':((-8,-18,0),19,4.2,33,'axial',-.4,.9,[(-24,-26,0),(-3,-20,0),(27,-10,0)],8,6),
     'chalk_globe':((-5,-6,0),21,3.8,14,'ribbed',.7,1,None,0,0),
     'hairy_disc':((-7,2,-2),20,3.5,5,'ribbed',.2,.8,[(-26,-14,0),(-1,-9,0),(25,2,0)],4,3),
    }
    if f not in cfg:raise KeyError(f)
    center,R,turns,spire,style,phase,flat,body,w,h=cfg[f]
    if body:soft_foot(s,body,w,h,b if f=='fire' else c)
    pts,rr,end,u,v=shell(s,center,R,turns,spire,a,b,c,style,phase,flat)
    if f in ('toothed_barrel','toothed_egg'):
        for j in range(3 if f=='toothed_barrel' else 8):
            t=j*math.tau/(3 if f=='toothed_barrel' else 8);point=end+rr[-1]*.7*(u*math.cos(t)+v*math.sin(t));tip=end+rr[-1]*.35*(u*math.cos(t)+v*math.sin(t));s.rod([point,tip],.6,b)
    elif f=='winglip_shell':
        blade(s,[end,end+[6,5,0],end+[12,3,5]],4,b,twist=.7)
    elif f=='hairy_disc':
        for j in range(30):ix=150+j*2;p=pts[ix];s.rod([p+[0,rr[ix],0],p+[1,rr[ix]+2.5,1]],.2,b)

def polyp(s,pos,r,a,b,number=8,length=4,hammer=False):
    x,y,z=pos;s.ell((x,y,z),(r,.6,r),a)
    for j in range(number):
        t=j*math.tau/number;tip=np.array([x+(r+length*.5)*math.cos(t),y+length,z+(r+length*.5)*math.sin(t)])
        s.rod(curve([(x+r*.5*math.cos(t),y,z+r*.5*math.sin(t)),(x+r*math.cos(t),y+length*.6,z+r*math.sin(t)),tip],15),.35 if number>12 else .45,b)
        if hammer:
            side=np.array([math.sin(t),0,-math.cos(t)])*1.4;s.rod([tip-side,tip+side],.65,b)

def coral(s,f,a,b,c):
    if f=='scroll_plates':
        for q in range(3):
            grid=[]
            for r in np.linspace(3,24-q*3,18):grid.append([(r*math.cos(t),-15+q*13+.014*r*r+3*math.sin(t*3),r*math.sin(t)) for t in np.linspace(-.3,math.tau-.7,70)])
            s.add(grid_mesh(grid),a if q%2 else b)
        s.rod([(0,-28,0),(0,8,0)],3,c)
    elif f=='cactus_leaves':
        for j in range(7):
            x=-22+j*7;blade(s,[(x*.5,-27,0),(x,-3,j%3*5),(x*.7+4,18+j%3*6,0)],6,a,twist=.9*math.sin(j),lobes=8)
            for y in range(-14,18,7):s.rod([(x-4,y,3),(x,y+1,5),(x+4,y,3)],.4,b)
    elif f=='kidney_cups':
        for x,y,z,r,h in [(-15,-18,-2,15,15),(11,-11,2,19,20),(4,13,-4,12,12)]:
            cup(s,(x,y,z),r,h,a,b,flute=8)
            for j in range(13):t=j*2.399;rr=r*math.sqrt(j/13);s.ell((x+rr*math.cos(t),y+h*.8,z+rr*math.sin(t)),(.65,.65,.65),c)
    elif f=='button_colony':
        for j in range(17):
            t=j*2.399;rr=math.sqrt(j)*5;x=rr*math.cos(t);z=rr*.7*math.sin(t);y=-14+j%3*4;s.rod([(x,y-8,z),(x,y,z)],1.6,c);polyp(s,(x,y,z),3.6,a,b,18,2.8)
    elif f=='embedded_polyps':
        for j in range(12):
            t=j*2.399;rr=math.sqrt(j)*6;x=rr*math.cos(t);z=rr*.7*math.sin(t);s.ell((x,-14,z),(7,5,6),a);cup(s,(x,-11,z),3.7,3,a,c);polyp(s,(x,-7,z),2.6,a,b,24,2.5)
    elif f=='mat_hands':
        for j in range(9):
            t=j*2.399;rr=math.sqrt(j)*6;x=rr*math.cos(t);z=rr*.6*math.sin(t);s.rod([(x,-25,z),(x+4,3+j%3*6,z)],1.4,a);polyp(s,(x+4,3+j%3*6,z),1.8,a,b,8,14)
    elif f=='red_skeleton':
        branch(s,(-9,-28,0),27,.15,3,a,2.4,.58,.4)
        for j in range(19):t=j*2.399;rr=8+j%5*3;pos=(rr*math.cos(t),rr*.8*math.sin(t)+6,2*math.sin(j));s.rod([(-1,-2,0),pos],.9,a);polyp(s,pos,.8,a,b,8,2.2)
    elif f=='trumpet_heads':
        for x,y,z,r in [(-17,-2,0,6),(0,16,2,9),(19,1,-3,7)]:
            s.rod([(0,-28,0),(x*.7,-15,z),(x,y-7,z)],2.6,c);cup(s,(x,y-7,z),r,7,c,a,flute=12);polyp(s,(x,y,z),r*.7,a,b,24,9)
    elif f in ('crook_pen','slender_pen','broad_pen'):
        if f=='crook_pen':pts=curve([(0,-28,0),(0,7,0),(1,27,0),(9,30,1)],50);s.rod(pts,1.6,a);n=12;span=12
        elif f=='slender_pen':pts=curve([(-8,-30,0),(-2,-5,0),(8,29,0)],50);s.rod(pts,.85,a);n=19;span=5
        else:pts=curve([(-1,-29,0),(0,-5,0),(3,28,0)],50);s.rod(pts,2.5,a);n=9;span=20
        for j in range(n):
            y=-15+j*(39/n);wide=span*(.3+.7*math.sin((j+1)/(n+1)*math.pi))
            for sign in [-1,1]:
                pts=[(y*.08,y,0),(sign*wide*.6,y+2,2),(sign*wide,y+4,0)]
                if f=='broad_pen':blade(s,pts,3.2,a,lobes=4)
                else:s.rod(curve(pts,15),.7,a)
                for q in range(3 if f!='slender_pen' else 1):polyp(s,(sign*wide*(.5+q*.25),y+4,1.5),.65,a,b,8,2)
    elif f=='kidney_pen':
        grid=[]
        for r in np.linspace(.05,1,18):
            ring=[]
            for t in np.linspace(0,math.tau,65):
                rad=23*(1-.3*math.cos(t));ring.append((r*rad*math.sin(t),-1+r*rad*.78*math.cos(t),4*(1-r*r)))
            grid.append(ring)
        s.add(grid_mesh(grid),a);s.rod([(0,-8,-2),(0,-24,-3)],2.8,c)
        for j in range(17):t=j*2.399;r=3+4*math.sqrt(j);polyp(s,(r*math.cos(t),r*.7*math.sin(t),5),1,a,b,8,2.5)
    elif f=='umbrella_pen':
        s.rod(curve([(-10,-31,0),(-5,-3,0),(0,17,0)],40),1,a)
        for j in range(7):t=j*math.tau/7;end=(13*math.cos(t),22,13*math.sin(t));s.rod([(0,17,0),end],1,a);polyp(s,end,2.5,a,b,8,8)
    elif f=='square_whip':
        pts=curve([(-16,-29,0),(-4,-4,0),(6,14,0),(18,29,0)],50)
        for j in range(len(pts)-1):
            if j%8==0:polyp(s,pts[j]+[1,0,1],1.1,a,b,8,4)
        # Faceted central axis with polyps alternately on its faces.
        tube(s,pts,1.3,a,sides=4)
    elif f in ('club_pen','cactus_pen'):
        if f=='club_pen':s.ell((0,2,0),(9,27,8),a);s.rod([(0,-31,0),(0,-18,0)],4,c);n=27
        else:s.ell((0,-5,0),(20,17,15),a);s.rod([(0,-29,0),(0,-15,0)],4,c);n=31
        for j in range(n):t=j*2.399;x=(7 if f=='club_pen' else 17)*math.cos(t);y=-15+j*(35/n);z=(7 if f=='club_pen' else 12)*math.sin(t);polyp(s,(x,y,z),.75,a,b,8,4 if f=='cactus_pen' else 2.8)
    elif f=='leather_mushroom':
        s.rod([(0,-27,0),(1,2,0)],6,a);grid=[]
        for r in np.linspace(.05,1,18):grid.append([(27*r*math.cos(t),6-9*r*r+3*r*math.sin(t*5),20*r*math.sin(t)) for t in np.linspace(0,math.tau,65)])
        s.add(grid_mesh(grid),a)
        for j in range(33):t=j*2.399;rr=math.sqrt(j/33)*23;polyp(s,(rr*math.cos(t),7-7*(rr/23)**2,rr*.75*math.sin(t)),.5,a,b,8,2)
    elif f in ('hand_leather','soft_fingers'):
        s.ell((0,-17,0),(17,10,11),a)
        paths=([(-17,9,-3),(-7,23,0),(4,15,3),(17,26,0),(26,7,-2)] if f=='hand_leather' else [(-21,24,-2),(-9,33,0),(8,23,3),(22,15,1)])
        for x,y,z in paths:
            pts=curve([(x*.45,-18,z),(x*.8,0,z+2),(x,y,z)],35);tube(s,pts,np.linspace(5 if f=='hand_leather' else 3.3,2.5,len(pts)),a)
            for j in range(5):pos=pts[6+j*5]+[1,0,2];polyp(s,pos,.4,a,b,8,1.7)
    elif f=='cauliflower':
        s.rod([(0,-28,0),(0,-3,0)],3,c)
        for j in range(7):
            t=j*2.399;end=np.array([18*math.cos(t),8+j%3*8,10*math.sin(t)]);s.rod([(0,-5,0),end],2.2,a)
            for q in range(7):
                aa=q*2.399;pos=end+[6*math.cos(aa),q%3*3,5*math.sin(aa)];s.rod([end,pos],.8,a);polyp(s,pos,1,a,b,8,2.6)
    elif f in ('pulsing','star_mat'):
        if f=='pulsing':
            for j in range(7):
                t=j*2.399;pos=(14*math.cos(t),-7+j%3*9,8*math.sin(t));s.rod([(0,-26,0),pos],2,a);polyp(s,pos,2.2,a,b,8,11)
        else:
            for j in range(19):
                t=j*2.399;rr=math.sqrt(j)*5;pos=(rr*math.cos(t),-12+3*math.sin(j),rr*.7*math.sin(t));s.rod([(pos[0],pos[1]-6,pos[2]),pos],.6,c);polyp(s,pos,1.2,a,b,8,5)
    elif f=='organ_pipes':
        for j in range(13):
            t=j*2.399;rr=math.sqrt(j)*4;x=rr*math.cos(t);z=rr*math.sin(t);h=20+j%4*5;s.rod([(x,-23,z),(x,-23+h,z)],1.4,a);cup(s,(x,-23+h,z),1.8,1.2,a,c);polyp(s,(x,-22+h,z),1.3,b,b,8,5)
        for y in [-17,-6]:
            for j in range(8):t=j*math.tau/8;s.rod([(0,y,0),(14*math.cos(t),y,14*math.sin(t))],.8,a)
    elif f in ('blue_blades','fire_blades'):
        for j in range(5 if f=='blue_blades' else 3):
            x=-21+j*(10 if f=='blue_blades' else 20);blade(s,[(x*.5,-27,0),(x,0,j%2*5),(x*.7+7,27-j%3*8,2)],6 if f=='blue_blades' else 11,a,twist=.6*j,lobes=2)
        if f=='blue_blades':
            # A natural broken edge reveals the diagnostic blue skeleton.
            s.rod([(-12,1,5),(-5,13,6),(3,20,4)],2,b)
        for j in range(25):x=-20+j%5*10;y=-16+j//5*8;s.ell((x,y,4),( .45,.6,.45),c)
    elif f=='spiny_stolons':
        for q in [-1,0,1]:
            s.rod(curve([(-26,q*8,0),(0,q*7,4),(25,q*6,0)],35),1.2,a)
            for j in range(6):
                x=-22+j*9;s.cone((x,q*7,3),1.5,6,c,sides=6);polyp(s,(x+3,q*7+7,1),1,a,b,12,4)
    elif f in ('zigzag_hydroid','cypress_hydroid','berry_hydroid','herringbone'):
        if f=='zigzag_hydroid':
            pts=[((-1)**j*2,-28+j*7,0) for j in range(9)];s.rod(pts,.6,a)
            for j,p in enumerate(pts[1:]):
                sign=(-1)**j;end=np.array(p)+[sign*10,4,1];s.rod([p,end],.4,a);cup(s,end,2.5,4,b,c,flute=8)
        elif f=='berry_hydroid':
            branch(s,(0,-28,0),23,.1,3,a,.75,.65,.3)
            for j in range(15):t=j*2.399;r=10+3*(j%4);pos=(r*math.cos(t),5+r*.7*math.sin(t),4*math.sin(j));s.rod([(0,-5,0),pos],.4,a);polyp(s,pos,1.5,a,b,12,3)
        else:
            s.rod([(-7,-29,0),(0,0,0),(8,30,0)],.85,a)
            n=12 if f=='cypress_hydroid' else 7
            for j in range(n):
                y=-23+j*48/n;span=(19 if f=='cypress_hydroid' else 24)*(1-(j/(n+1))*.6)
                for sign in [-1,1]:
                    s.rod([(y*.2,y,0),(sign*span,y+7,0)],.45,a)
                    for q in range(3):
                        p=(sign*span*(.3+.3*q),y+3+q*2,1);cup(s,p,1.2,2,b,c)
    elif f=='sun_cups':
        for x,y,z,r in [(-18,-17,-1,5),(-5,-6,3,6),(12,-14,1,7),(16,5,-2,5),(-13,11,-2,5),(1,20,0,4)]:
            cup(s,(x,y,z),r,8,a,c,flute=12);polyp(s,(x,y+7,z),r*.7,a,b,24,7)
    elif f in ('mushroom_septa','elongate_slit','spiny_slipper'):
        rx,rz=(27,23) if f=='mushroom_septa' else (31,12) if f=='elongate_slit' else (15,31)
        grid=[]
        for r in np.linspace(.03,1,19):grid.append([(rx*r*math.cos(t),4-8*r*r,rz*r*math.sin(t)) for t in np.linspace(0,math.tau,81)])
        s.add(grid_mesh(grid),a)
        n=68 if f=='mushroom_septa' else 48
        for j in range(n):
            t=j*math.tau/n;line=[(rx*r*math.cos(t),4-8*r*r+1.3,rz*r*math.sin(t)) for r in np.linspace(.10,1,25)];s.rod(line,.35,b)
            if f=='spiny_slipper' and j%2==0:s.cone((rx*.85*math.cos(t),1,rz*.85*math.sin(t)),.7,4,c,sides=5)
        if f=='mushroom_septa':s.ell((0,5,0),(3,.5,2),c)
        elif f=='elongate_slit':s.rod([(-22,5,0),(0,6,0),(23,5,0)],1.1,c)
        else:s.rod([(0,6,-18),(0,6,18)],1.3,c)
    elif f=='fleshy_donut':
        for j in range(16):
            t=j*math.tau/16;s.ell((17*math.cos(t),2,14*math.sin(t)),(6.5,8,5.5),a if j%3 else b,angle=t*.2)
        cup(s,(0,-6,0),11,9,c,b,flute=12);s.ell((0,4,0),(4,.6,2),b)
    elif f=='hammer_tips':
        for j in range(5):t=j*2.399;pos=(16*math.cos(t),-5+j%3*8,11*math.sin(t));s.rod([(0,-25,0),pos],3,c);polyp(s,pos,3,a,b,12,10,True)
    elif f=='flowerpot':
        s.ell((0,-17,0),(18,12,14),c)
        for j in range(19):t=j*2.399;r=math.sqrt(j)*4;pos=(r*math.cos(t),3+8*math.sin(j*.9),r*.75*math.sin(t));s.rod([(pos[0]*.8,-12,pos[2]*.8),pos],.8,a);polyp(s,pos,1.6,a,b,24,3.5)
    elif f=='flared_tentacles':
        blade(s,[(-29,-13,0),(0,0,3),(29,-11,0)],12,a,twist=.3,lobes=8)
        s.rod(curve([(-25,-9,7),(0,3,9),(25,-7,7)],35),1.1,c)
        for j in range(27):
            t=j*math.tau/27;x=26*math.cos(t);z=10*math.sin(t);tip=(x*1.2,14+3*math.sin(t*3),z*1.8);s.rod(curve([(x,-9,z),(x*1.1,6,z*1.4),tip],24),.65,b);s.ell(tip,(1.1,1.7,1.1),c)
    elif f=='bubble':
        for j in range(15):t=j*2.399;rr=math.sqrt(j)*5;x=rr*math.cos(t);z=rr*math.sin(t)*.7;y=-10+12*(1-rr/22);s.ell((x,y,z),(6+j%3,8+j%2*4,5+j%2),a if j%3 else b);s.rod([(x,-23,z),(x,y-5,z)],1,c)
    else:raise KeyError(f)

def geometry(spec,color,base_parts=None):
    if spec.key not in RECORDS:return base_parts
    row=RECORDS[spec.key];a,b,c=map(rgb,row['palette']);s=_Sculpt(a);family=row['family'];f=row['form']
    if family=='bryophytes':bryophyte(s,f,a,b,c)
    elif family=='lichens':lichen(s,f,a,b,c)
    elif family=='land_molluscs':mollusc(s,f,a,b,c)
    elif family=='polyps':coral(s,f,a,b,c)
    else:raise KeyError(family)
    # Moderate individually specified views; no generic pedestal or background.
    poses={'mushroom_septa':(.82,.25,-.15),'elongate_slit':(.75,-.15,.5),'spiny_slipper':(.6,.5,-.2),'fleshy_donut':(.75,.2,.2),'kidney_pen':(.7,-.2,.2),'concentric_fan':(.25,-.2,-.15),'map':(.15,.22,.18),'bullseye':(.1,-.18,-.2),'yellow_areoles':(.2,.3,-.1),'white_cushion':(.35,.2,.1),'capitulum':(.25,-.15,.1),'sun_cups':(.25,.2,-.15)}
    rx,ry,rz=poses.get(f,(.18,-.22,.03));cx,sx=math.cos(rx),math.sin(rx);cy,sy=math.cos(ry),math.sin(ry);cz,sz=math.cos(rz),math.sin(rz);rot=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
    for (v,ix),t,m,r in s.parts:v[:,:3]=v[:,:3]@rot.T;v[:,3:]=v[:,3:]@rot.T
    xyz=np.concatenate([x[0][0][:,:3] for x in s.parts]);lo=xyz.min(0);hi=xyz.max(0);center=(lo+hi)*.5;scale=64/max(hi-lo)
    for (v,ix),t,m,r in s.parts:v[:,:3]=(v[:,:3]-center)*scale
    return s.parts


SCIENTIFIC_SYNONYMS={'Dolichousnea longissima': ['Usnea longissima'], 'Niorma chrysophthalma': ['Teloschistes chrysophthalmus'], 'Pleopsidium chlorophanum': ['Acarospora chlorophana'], 'Whittenia vermiculum': ['Opisthostoma vermiculum'], 'Spiraculum parvum': ['Pterocyclos parvus'], 'Sphincterochila zonata': ['Sphincterochila boissieri'], 'Sclerophytum flexibile': ['Sinularia flexibilis']}
GBIF_IDS={'Marchantia polymorpha': 2688570, 'Lunularia cruciata': 5286308, 'Riccardia multifida': 2689535, 'Ricciocarpos natans': 2688638, 'Conocephalum conicum': 2688562, 'Pellia epiphylla': 2689550, 'Sphaerocarpos donnellii': 5286303, 'Riella helicophylla': 2688657, 'Blasia pusilla': 2688661, 'Fossombronia wondraczekii': 7527936, 'Monoclea forsteri': 2688636, 'Haplomitrium hookeri': 2689552, 'Treubia lacunosa': 7637151, 'Calypogeia muelleriana': 2689329, 'Frullania dilatata': 2688740, 'Porella platyphylla': 5286317, 'Plagiochila asplenioides': 2688970, 'Bazzania trilobata': 2689063, 'Trichocolea tomentella': 2689242, 'Aneura pinguis': 5286381, 'Anthoceros agrestis': 2689592, 'Dendroceros crispus': 7938484, 'Notothylas orbicularis': 8078388, 'Sphagnum palustre': 2669006, 'Polytrichum commune': 2683084, 'Funaria hygrometrica': 5281229, 'Buxbaumia aphylla': 2682840, 'Diphyscium foliosum': 2682864, 'Tetraphis pellucida': 5283400, 'Schistostega pennata': 2679339, 'Leucobryum glaucum': 2675719, 'Cladonia cristatella': 7082719, 'Cladonia pyxidata': 2607695, 'Cladonia rangiferina': 8597577, 'Dolichousnea longissima': 3407877, 'Ramalina menziesii': 2608124, 'Alectoria sarmentosa': 11022230, 'Evernia prunastri': 2605261, 'Letharia vulpina': 2605403, 'Niorma chrysophthalma': 10948985, 'Xanthoria parietina': 8197849, 'Flavoparmelia caperata': 2606178, 'Parmelia sulcata': 2605963, 'Hypogymnia physodes': 7247635, 'Lobaria pulmonaria': 5260693, 'Peltigera canina': 2601144, 'Nephroma arcticum': 2601181, 'Solorina crocea': 2601134, 'Umbilicaria esculenta': 5260525, 'Dermatocarpon miniatum': 5259681, 'Sticta fuliginosa': 8695592, 'Cora pavonia': 8624958, 'Collema nigrescens': 5260630, 'Leptogium cyanescens': 2601012, 'Graphis scripta': 7249709, 'Rhizocarpon geographicum': 2600423, 'Protoparmeliopsis muralis': 8622852, 'Ochrolechia tartarea': 2600216, 'Dibaeis baeomyces': 8690616, 'Icmadophila ericetorum': 2600369, 'Pleopsidium chlorophanum': 2600577, 'Sphaerophorus globosus': 5261338, 'Platymma tweediei': 9868635, 'Geomalacus maculosus': 4564441, 'Limax maximus': 2295438, 'Ariolimax columbianus': 2294090, 'Triboniophorus graeffei': 2297504, 'Ibycus rachelae': 9671019, 'Testacella haliotidea': 5190912, 'Daudebardia rufa': 4562640, 'Selenochlamys ysbryda': 9418736, 'Oopelta capensis': 9671310, 'Atopos smithi': 10792079, 'Plectostoma concinnum': 9963109, 'Whittenia vermiculum': 10682713, 'Rhiostoma housei': 10527383, 'Spiraculum parvum': 10729680, 'Cyclophorus volvulus': 8353772, 'Diplommatina folliculus': 7592828, 'Pupilla muscorum': 5190466, 'Vertigo antivertigo': 4567237, 'Clausilia bidentata': 4571002, 'Rumina decollata': 2294129, 'Cerion uva': 7884328, 'Amphidromus inversus': 9025651, 'Liguus fasciatus': 4304764, 'Polymita picta': 9187608, 'Megalobulimus oblongus': 9189798, 'Powelliphanta superba': 8167580, 'Acavus haemastoma': 10843401, 'Helicophanta bicingulata': 9928936, 'Sphincterochila zonata': 8808664, 'Trochulus hispidus': 7363930, 'Montipora capricornis': 2259946, 'Pavona cactus': 2260529, 'Turbinaria reniformis': 5184556, 'Zoanthus sociatus': 2257973, 'Palythoa tuberculosa': 5720714, 'Anthelia glauca': 5185290, 'Corallium rubrum': 5185014, 'Duncanopsammia axifuga': 2259554, 'Sarcophyton glaucum': 5185179, 'Lobophytum pauciflorum': 2262794, 'Sclerophytum flexibile': 12097309, 'Dendronephthya hemprichi': 2263519, 'Xenia umbellata': 5185329, 'Clavularia viridis': 9803118, 'Tubipora musica': 2263694, 'Heliopora coerulea': 2264328, 'Millepora complanata': 2265096, 'Hydractinia echinata': 2265871, 'Obelia geniculata': 2268160, 'Sertularia cupressina': 5186271, 'Eudendrium racemosum': 2266177, 'Halecium halecinum': 4283053, 'Tubastraea coccinea': 2259549, 'Fungia fungites': 2260627, 'Herpolitha limax': 2260647, 'Ctenactis echinata': 2260589, 'Cynarina lacrymalis': 2260335, 'Fimbriaphyllia ancora': 7014536, 'Goniopora stokesi': 2260465, 'Catalaphyllia jardinei': 2259226, 'Plerogyra sinuosa': 2259273}
GROUP_REFERENCES={
'bryophytes':['https://www.bibsbryology.org/learning/species-finder/','https://www.britishbryologicalsociety.org.uk/wp-content/uploads/2025/06/Key-to-British-Irish-Bryophytes-Liverworts.pdf','https://www.dcceew.gov.au/science-research/abrs/online-resources/bryophytes'],
'lichens':['https://britishlichensociety.org.uk/species','https://britishlichensociety.org.uk/resources/species-accounts/lobaria-pulmonaria','https://britishlichensociety.org.uk/sites/default/files/Dibaeis%20baeomyces.pdf'],
'land_molluscs':['https://pmc.ncbi.nlm.nih.gov/articles/PMC4034611/','https://zenodo.org/records/20255199','https://australian.museum/learn/animals/molluscs/red-triangle-slug/'],
'polyps':['https://www.marinespecies.org/','https://www.coralsoftheworld.org/coral_id/','https://qrius.si.edu/browse/object/10009244','https://www.coralsoftheworld.org/species_factsheets/species_factsheet_summary/plerogyra-sinuosa/'],
}
SOURCE_INFO={k:dict(source='분류·형태 자료에 근거해 작성한 자체 픽셀 3D 조형',license='프로젝트 라이선스; 외부 사진이나 메시를 복제하지 않음',scientific_name=row['scientific_name'],scientific_synonyms=SCIENTIFIC_SYNONYMS.get(row['scientific_name'],[]),taxonomy_url='https://www.gbif.org/species/'+str(GBIF_IDS[row['scientific_name']]),morphology_references=GROUP_REFERENCES[row['family']],geometry_note='실물의 주요 구조를 가독성 있게 단순화한 조형; 비율·미세구조의 학술 도판은 아님') for k,row in RECORDS.items()}
