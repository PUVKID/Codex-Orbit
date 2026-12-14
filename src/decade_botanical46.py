"""Individually specified edible, botanical and festival meshes for the decade calendar.

Shared primitives are construction tools; each entry has its own structural recipe.
No dates, palette variants or cultivars create additional subject identities.
"""
import math
from types import MappingProxyType
from calendar_catalog import ObjectSpec

# key | Korean subject | display color | modeled identifying anatomy
_ROWS = '''
carrot|당근|D88839|좁아지는 원뿔 뿌리와 갈라진 잎
radish|무|E7E2C8|흰 긴 뿌리와 어깨의 잎자루
beetroot|비트|8F3450|납작한 뿌리와 붉은 잎맥
turnip|순무|B57AB7|넓은 어깨와 가는 뿌리꼬리
sweet_potato|고구마|9D5967|양끝이 가늘고 굽은 덩이뿌리
potato|감자|B89B64|비대칭 덩이줄기와 패인 눈
cassava|카사바|916C43|거친 긴 원통 뿌리의 흰 절단면
taro|토란|A08267|동심 섬유 고리가 있는 뾰족한 알줄기
ginger_root|생강|C9A471|갈라지는 마디와 둥근 지근
turmeric|강황|CC762E|가지 친 가는 뿌리와 주황 단면
lotus_root|연근|D5C39A|구멍이 방사형으로 뚫린 원통
burdock|우엉|A38760|가늘고 매우 긴 뿌리와 측근
onion|양파|D5AC73|층진 둥근 비늘줄기와 마른 목
shallot|샬롯|BB7886|쌍으로 갈라진 작은 긴 비늘줄기
garlic|마늘|E1D4AE|둥글게 둘러싼 독립된 마늘쪽
leek|리크|B3C9A2|굵은 흰 잎집과 펼쳐진 납작한 잎
scallion|대파|CFDDAD|긴 흰 잎집과 속이 빈 푸른 잎
asparagus|아스파라거스|789C4B|곧은 줄기와 비늘로 감싼 창끝
celery|셀러리|AEC482|세로 골이 있는 갈라진 잎자루
fennel_bulb|펜넬|D4DCAD|겹친 납작한 구근과 실 같은 잎
broccoli|브로콜리|54874C|두꺼운 가지와 작은 꽃봉오리 무리
cauliflower|콜리플라워|E3DDC2|조밀한 꽃봉오리와 감싸는 잎
romanesco|로마네스코|B4C879|나선으로 배치된 원뿔 꽃봉오리
artichoke|아티초크|7E9B6D|비늘처럼 겹쳐진 두꺼운 포엽
brussels_sprout|방울양배추|99B46F|작은 구형 잎눈의 감긴 잎
cabbage|양배추|B2C492|넓고 둥글게 포개진 잎
napa_cabbage|배추|D4DB9A|세로로 긴 결구와 흰 중심 잎맥
bok_choy|청경채|7FAD67|숟가락형 녹색 잎과 굵은 흰 자루
kale|케일|638753|깊게 주름진 넓은 잎
spinach|시금치|668E4E|삼각형 잎과 가는 줄기 묶음
okra|오크라|87A455|다섯 능선의 뾰족한 꼬투리
cucumber|오이|6D9251|긴 원통 몸체의 작은 돌기
zucchini|주키니|6A8F54|한쪽이 굵은 긴 몸체와 굵은 꼭지
eggplant|가지|71527E|아래가 불룩한 몸체와 별형 꽃받침
bell_pepper|파프리카|D19E42|세 개의 부푼 방과 짧은 굽은 꼭지
chili|고추|C95946|길게 휘어 끝이 가늘어지는 꼬투리
peas|완두콩|8FB66B|벌어진 긴 꼬투리 속 동그란 콩
broad_bean|잠두|A4B980|두꺼운 꼬투리와 납작한 콩
corn_cob|옥수수|D5BD62|규칙적인 낟알과 벗겨진 긴 포엽
pumpkin|호박|D49A4B|굵은 세로 골과 각진 꼭지
butternut_squash|버터넛호박|D4B386|긴 목과 팽창한 아래 씨방
bitter_melon|여주|8DAB5F|울퉁불퉁한 주름과 가는 양끝
chayote|차요테|AAC084|세로 접힘과 움푹한 한쪽 끝
avocado|아보카도|8B9A5F|두꺼운 껍질과 한 개의 큰 씨
lychee|리치|CA857B|거친 껍질 속 흰 과육과 갈색 씨
rambutan|람부탄|C86658|붉은 껍질 전체의 굽은 긴 털
durian|두리안|A3A16D|길쭉한 몸체 전체의 굵은 가시
jackfruit|잭프루트|AAA363|큰 원통 열매의 촘촘한 작은 돌기
custard_apple|커스터드애플|ABC08A|겹비늘처럼 나뉜 큰 표면 조각
mangosteen|망고스틴|794E76|두꺼운 둥근 껍질과 네 장의 꽃받침
passion_fruit|패션프루트|8F637A|반으로 열린 껍질 속 수많은 씨
cacao_pod|카카오 열매|B58B51|길쭉한 방추형의 깊은 세로 능선
tamarind|타마린드|AD895E|콩마다 잘록한 휘어진 갈색 꼬투리
physalis|꽈리|D38C48|종이 같은 다섯 모서리의 부푼 꽃받침
longan|용안|BAA477|얇은 껍질을 벗긴 투명 과육과 검은 씨
soursop|그라비올라|87A06B|하트형 큰 열매와 굽은 작은 가시
breadfruit|빵나무 열매|AAB97B|방사상 다각 무늬의 큰 구형 열매
jujube|대추|A65D4A|윤기 나는 타원과 깊은 꼭지 골
date_fruit|대추야자 열매|A97A4F|세로로 주름진 긴 열매와 큰 씨
olive_fruit|올리브 열매|929C5B|긴 타원과 한쪽에 열린 씨 자리
chestnut|밤|9B6846|뾰족한 꼭대기와 넓은 밝은 밑면
walnut|호두|AF926A|두 반쪽 껍질과 깊게 굽은 주름
peanut|땅콩|D1B889|두 개의 방과 촘촘한 껍질 격자
pistachio|피스타치오|C4BD8B|벌어진 두 껍질 속 녹색 알맹이
cashew|캐슈너트|D7C59C|비대칭으로 휘어진 콩팥형 알맹이
almond|아몬드|B98C5D|뾰족한 긴 타원과 세로 표면 홈
hazelnut|헤이즐넛|B58B59|둥근 알과 톱니 모양 포엽
pecan|피칸|AA8154|길쭉한 두쪽 알맹이의 깊은 골
macadamia|마카다미아|B79669|두꺼운 껍질의 둥근 절단면
brazil_nut|브라질너트|9E7C55|삼각 쐐기형의 굵은 껍질
acorn|도토리|AA8A5E|긴 견과와 거친 반구형 깍정이
baguette|바게트|D4AF75|긴 빵의 사선 칼집
croissant|크루아상|D3AA70|여러 겹이 감긴 초승달 빵
pretzel|프레첼|BD8D55|세 구멍이 있는 교차 매듭 빵
bagel|베이글|CEAD78|가운데가 뚫린 두꺼운 고리 빵
brioche|브리오슈|CDA56B|주름진 밑빵 위 작은 둥근 머리
focaccia|포카치아|CFB27C|납작한 사각 빵의 깊은 손가락 자국
sourdough|사워도우|B89968|둥근 빵의 벌어진 십자 칼집
naan|난|D7C18E|불규칙한 긴 물방울형과 부푼 기포
pita|피타|D2BB8B|입구가 열린 납작한 빵 주머니
waffle|와플|D0AB6B|돌출 테두리와 사각 격자 홈
pancake|팬케이크|D7B779|세 장의 얇은 원반과 녹는 버터
crepe|크레이프|D9C18C|접힌 얇은 삼각형 반죽의 층
cannoli|카놀리|BC945F|양끝이 열린 바삭한 관과 크림
churro|추로스|B98A53|별 모양 단면의 긴 튀김
cinnamon_roll|시나몬롤|CAAA78|윗면의 진한 소용돌이 층
macaron|마카롱|D09BA6|두 둥근 껍질 사이 크림과 거친 발
madeleine|마들렌|D3B47C|부채 모양 조개 홈과 등쪽 봉긋함
financier|피낭시에|BC945C|낮은 직사각형 빵과 솟은 중앙
scone|스콘|CBB187|쪼개지는 거친 층과 삼각 모서리
muffin|머핀|BDA06C|골이 진 종이컵 위 버섯형 빵
cupcake|컵케이크|CCA1B0|주름진 컵과 높이 감긴 크림
cream_puff|슈크림|CCAA72|갈라진 둥근 슈와 옆면 크림층
eclair|에클레어|AB7953|긴 슈 위 초콜릿 코팅
mille_feuille|밀푀유|C9AA7C|얇은 직사각 페이스트리와 크림 층
opera_cake|오페라 케이크|876447|정사각형의 얇은 커피크림 층
swiss_roll|롤케이크|D3BA8B|원통 단면의 나선 크림
baumkuchen|바움쿠헨|C8AA7C|가운데 구멍과 동심원 층
cheesecake|치즈케이크|DED0A1|삼각 치즈층 아래 과자 받침
pavlova|파블로바|E2DCCA|움푹한 머랭 둥지와 위의 크림
meringue|머랭|E5DED0|홈을 따라 뾰족해지는 나선 봉우리
panna_cotta|판나코타|E3DDC8|작은 뒤집은 푸딩과 과일 소스
creme_brulee|크렘브륄레|CDB17A|낮은 라메킨과 얇은 탄 설탕판
flan|플란|DBBB81|원뿔대 커스터드 위 흐른 캐러멜
baklava|바클라바|C6A471|마름모꼴 견과 페이스트리의 층
lokum|로쿰|D6B0AB|분가루를 입힌 반투명 사각 과자
halva|할바|C4B28C|얇은 결이 난 삼각 참깨 과자
marzipan|마지팬|D8C495|길쭉한 아몬드 반죽과 잘린 단면
nougat|누가|DBD0AF|직사각 흰 과자에 박힌 견과
rice_ball|주먹밥|D7D6BE|삼각 밥 덩어리를 감싼 김
sushi_nigiri|니기리 초밥|D3B3A0|낟알 밥 위 길고 얇은 생선살
maki_roll|김초밥|86926D|검은 원통 단면의 밥과 중앙 소
kimbap|김밥|8A966D|여러 색의 길쭉한 재료가 든 김말이
bibimbap|비빔밥|9AA36B|넓은 그릇 안 방사형 채소와 달걀
tteokbokki|떡볶이|BC6042|붉은 소스 속 짧은 원통 떡
mandu|만두|D6C7A2|반달 껍질의 접어 주름진 가장자리
baozi|바오쯔|D8D3B8|위로 모이는 나선 주름과 봉합점
siu_mai|슈마이|D3BF79|위가 열린 주름진 원통 피
zongzi|쭝쯔|7F915B|잎으로 싼 사면체와 교차 끈
mochi|모치|D7C8C4|납작한 둥근 찹쌀떡의 팥 단면
dorayaki|도라야키|B99661|두 원반 빵 사이 두꺼운 팥소
tanghulu|탕후루|C87363|긴 꼬치에 꿴 세 개의 설탕 과일
spring_roll|춘권|C5AB74|대각 접힘이 있는 튀긴 원통
samosa|사모사|C4A16B|부푼 삼각 주머니와 주름 봉합
empanada|엠파나다|C6A36B|반달 패스트리의 꼬인 가장자리
ravioli|라비올리|D3C18D|톱니 사각 테두리와 중앙 소
farfalle|파르팔레|D9C58A|중앙이 집힌 나비넥타이 파스타
fusilli|푸실리|D7C088|나선으로 꼬인 두꺼운 파스타
penne|펜네|D5C18D|비스듬한 양끝과 속 빈 관
lasagna|라자냐|BDA36E|물결 파스타와 두꺼운 소스 층
pizza_slice|피자 조각|CBAC67|삼각 도우 위 치즈와 높인 빵 테두리
taco|타코|C9B26F|U자 껍질 속 채소와 고기
burrito|부리토|C9B587|접힌 긴 토르티야와 한쪽 단면
falafel|팔라펠|A68D52|거칠고 납작한 콩 완자 단면
hummus|후무스|C7B98E|접시 중앙의 소용돌이 콩 퓌레
couscous|쿠스쿠스|C6B57E|접시 위 수많은 작은 알갱이 원뿔
paella|파에야|B6A152|낮은 양손 팬 속 쌀과 고리 재료
ramen|라멘|C8B786|깊은 그릇의 구불한 면과 반달 달걀
pho|포|B7B991|넓은 그릇의 긴 납작 면과 허브
udon|우동|C8C6A5|굵은 흰 면과 긴 파 조각
spaghetti|스파게티|C5AB74|접시 위 가늘고 긴 면의 소용돌이
pad_thai|팟타이|BCA674|넓은 면과 싹이 난 숙주
bibim_noodles|비빔국수|B17754|둥글게 감은 붉은 가는 면과 채소
hotteok|호떡|BF9B61|눌린 둥근 빵의 열린 설탕 소
bungeoppang|붕어빵|B9935C|타원 몸체와 넓은 꼬리의 구운 과자
jeon|전|B4A36B|얇은 둥근 반죽 속 길게 놓인 파
korean_pancake_scallion|파전|A6A276|긴 평행 파가 드러나는 얇은 반죽
japchae|잡채|A89B72|투명한 긴 당면과 길쭉한 채소
'''
_DATA = [line.split('|') for line in _ROWS.strip().splitlines()]
SUBJECTS = MappingProxyType({k:ObjectSpec(k,n,'특집','decade_botanical_'+k,'#'+c,1,1,24,30,f) for k,n,c,f in _DATA})

def geometry(spec, color):
    import numpy as np
    from calendar_renderer import sphere_mesh, box, lathe, _transformed
    from fruit_surface import surface_tube
    parts=[]
    green=(.18,.34,.07); white=(.82,.80,.66); cream=(.75,.64,.40)
    brown=(.32,.16,.055); dark=(.055,.07,.025); red=(.55,.08,.025)
    def add(mesh,pos=(0,0,0),tint=color,scale=(1,1,1),angle=0):
        parts.append((_transformed(mesh,pos,scale,angle),tint,0.,.72))
    def ball(pos,scale,tint=color):add(sphere_mesh(1,16,10),pos,tint,scale)
    def block(pos,size,tint=color,angle=0):add(box(size,min(size)*.12,4),pos,tint,angle=angle)
    def tube(points,r=1,tint=color,closed=False):add(surface_tube(points,r,closed,8),tint=tint)
    def ring(center,r,minor,tint=color,axis='y',start=0,end=math.tau):
        x,y,z=center
        points=[(x+r*math.cos(a),y,z+r*math.sin(a)) if axis=='y' else (x+r*math.cos(a),y+r*math.sin(a),z) for a in np.linspace(start,end,49)]
        tube(points,minor,tint,end-start>=math.tau-.01)
    def profile(p,pos=(0,0,0),tint=color,scale=(1,1,1),sides=32):add(lathe(p,sides),pos,tint,scale)
    def leaf(pos,angle,w=5,l=20,tint=green,ruffle=0):
        # Actual curved, two-sided leaf / dough sheet with separately computed normals.
        verts=[];ix=[]
        for side in (-1,1):
            for j in range(13):
                t=j/12
                for i in range(7):
                    u=i/3-1; x=w*math.sin(math.pi*t)**.65*u*(1+ruffle*.22*math.cos(t*math.pi*12))
                    y=l*t;z=2*t*t+u*u*(2+ruffle*math.sin(t*25))+.2*side
                    verts.append((x*math.cos(angle)-y*math.sin(angle)+pos[0],x*math.sin(angle)+y*math.cos(angle)+pos[1],z+pos[2],0,0,side))
        for side in range(2):
            for j in range(12):
                for i in range(6):
                    a=side*91+j*7+i;b=a+7
                    ix.extend((a,b,a+1,a+1,b,b+1) if side else (a+1,b,a,b+1,b,a+1))
        v=np.array(verts,dtype='f4');idx=np.array(ix,dtype='u4');tr=idx.reshape(-1,3);n=np.zeros((len(v),3))
        fn=np.cross(v[tr[:,1],:3]-v[tr[:,0],:3],v[tr[:,2],:3]-v[tr[:,0],:3])
        for c in range(3):np.add.at(n,tr[:,c],fn)
        norm=np.linalg.norm(n,axis=1);n[norm<1e-9]=(0,0,1);norm=np.linalg.norm(n,axis=1);v[:,3:]=n/norm[:,None]
        parts.append(((v,idx),tint,0.,.8))
    def roots(y=-25):
        for j in range(5):tube([(0,y,0),((j-2)*2,y-7,2*math.sin(j)),((j-2)*3,y-10,0)],.35,brown)
    def greens(y=10,n=5,l=24,w=4):
        for j in range(n):leaf((0,y,0),(j-(n-1)/2)*.35,w,l,green)
    def seeds(center,rx,rz,n=25,tint=brown):
        for j in range(n):
            a=j*2.39996;r=math.sqrt((j+.5)/n)
            ball((center[0]+rx*r*math.cos(a),center[1],center[2]+rz*r*math.sin(a)),(.8,.45,1.3),tint)
    def plate():profile([(0,-22),(27,-22),(31,-19),(30,-17),(24,-19),(0,-19)],tint=(.64,.66,.58))
    def bowl():profile([(0,-27),(10,-27),(21,-18),(28,0),(27,2),(25,0),(19,-16),(8,-23),(0,-23)],tint=(.62,.65,.55))
    def wedge(points,height,tint=color):
        # Closed arbitrary polygon extrusion, horizontal xz polygon.
        v=[];ix=[];n=len(points)
        for y in (-height/2,height/2):
            for x,z in points:v.append((x,y,z,0,1 if y>0 else -1,0))
        for j in range(1,n-1):ix.extend((0,j+1,j,n,n+j,n+j+1))
        for j in range(n):a=j;b=(j+1)%n;ix.extend((a,b,n+a,b,n+b,n+a))
        vv=np.array(v,dtype='f4');ii=np.array(ix,dtype='u4');tr=ii.reshape(-1,3);nn=np.zeros((len(v),3));fn=np.cross(vv[tr[:,1],:3]-vv[tr[:,0],:3],vv[tr[:,2],:3]-vv[tr[:,0],:3])
        for c in range(3):np.add.at(nn,tr[:,c],fn)
        nn/=np.maximum(np.linalg.norm(nn,axis=1)[:,None],1e-9);vv[:,3:]=nn;parts.append(((vv,ii),tint,0.,.8))
    k=spec.key
    if k in ('carrot','radish','beetroot','turnip','burdock'):
        recipes={'carrot':([(0,-30),(2,-25),(8,-1),(10,13),(6,18),(0,18)],7,27,2),'radish':([(0,-32),(2,-27),(9,-14),(12,8),(9,18),(0,19)],5,22,5),'beetroot':([(0,-28),(2,-16),(14,-8),(17,3),(13,13),(0,16)],4,25,7),'turnip':([(0,-29),(2,-20),(15,-8),(18,4),(12,12),(0,13)],6,23,5),'burdock':([(0,-36),(2,-30),(3.5,26),(2,31),(0,32)],2,8,2)}
        p,n,l,w=recipes[k];profile(p);roots(p[0][1]);greens(p[-1][1]-1,n,l,w)
        if k=='beetroot':
            for j in range(4):tube([(0,14,3),((j-1.5)*4,30,4)],.5,red)
        if k=='carrot':
            for j in range(6):tube([(-4+j*.4,-18+j*5,4),(4-j*.3,-19+j*5,6)],.4,brown)
    elif k in ('sweet_potato','potato','cassava','taro','ginger_root','turmeric'):
        if k in ('ginger_root','turmeric'):
            for j in range(5):
                a=(j-2)*.55;tube([(-19+j*8,-12,0),(-16+j*8,2,j%2*3),(-12+j*7,12+7*(j%2),4)],4 if k=='ginger_root' else 2.8)
                for q in range(3):ring((-15+j*8,-3+q*4,2),3.7,.32,brown)
        elif k=='cassava':
            profile([(0,-29),(5,-29),(7,-23),(8,23),(6,29),(0,29)]);profile([(0,29.1),(5.8,29.1),(0,29.3)],tint=white)
            for j in range(15):tube([(7*math.cos(j),-24,7*math.sin(j)),(8*math.cos(j+.1),22,8*math.sin(j+.1))],.3,brown)
        elif k=='taro':
            profile([(0,-24),(7,-20),(15,-6),(14,9),(7,22),(0,25)])
            for y in range(-15,20,4):ring((0,y,0),14*(1-(y/28)**2),.65,brown)
        else:
            ball((0,0,0),(13 if k=='sweet_potato' else 20,29 if k=='sweet_potato' else 16,12))
            if k=='sweet_potato':ball((5,20,0),(5,13,5));ball((-4,-22,0),(4,10,4))
            for j in range(12):
                a=j*2.399;ball((12*math.cos(a),13*math.sin(a),10),(.9,1.3,.35),brown)
    elif k in ('onion','shallot','garlic'):
        if k=='garlic':
            for j in range(9):
                a=j*math.tau/9;ball((10*math.cos(a),-4,10*math.sin(a)),(6,15,6),white)
            profile([(0,0),(4,0),(3,26),(1,32),(0,32)],tint=white);roots(-19)
        else:
            for x in ((-8,8) if k=='shallot' else (0,)):
                profile([(0,-20),(7,-18),(15,-5),(13,7),(4,19),(2,28),(0,30)],(x,0,0),scale=(.7,1,.7) if k=='shallot' else (1,1,1));roots(-20)
                for j in range(10):
                    a=j*math.tau/10;tube([(2*math.cos(a)+x,25,2*math.sin(a)),(13*math.cos(a)+x,0,13*math.sin(a)),(5*math.cos(a)+x,-17,5*math.sin(a))],.25,brown)
    elif k in ('leek','scallion','asparagus','celery','fennel_bulb'):
        if k=='fennel_bulb':
            for j in range(5):ball(((j-2)*3,-12,j%2*3),(9,17,6),white)
        for j in range(5 if k!='asparagus' else 1):
            x=(j-2)*5 if k!='asparagus' else 0
            tube([(x,-27,0),(x,0,0),(x+(j-2)*2,24,0)],2.5 if k!='asparagus' else 4.5,white if k in ('leek','scallion','fennel_bulb') else green)
            if k=='asparagus':
                for q in range(12):
                    a=q*2.399;leaf((3*math.cos(a),q*3-9,3*math.sin(a)),a,2,7,green)
                profile([(0,25),(4,22),(2,32),(0,36)],tint=green)
            elif k=='scallion':tube([(x,-2,0),(x,17,1),(x+(j-2)*3,34,2)],1.8,green)
            elif k=='leek':leaf((x,2,0),(j-2)*.18,3.4,36,green)
            elif k=='celery':greens(13+j,3,16,5)
            else:
                for q in range(5):leaf((x,12+q*3,0),(q-2)*.5,.6,16,green)
        if k in ('leek','scallion'):roots(-27)
    elif k in ('broccoli','cauliflower','romanesco'):
        tube([(0,-28,0),(0,-8,0)],5,green)
        for j in range(13):
            a=j*2.399;r=17*math.sqrt(j/13);x=r*math.cos(a);z=r*math.sin(a);y=6+12*(1-r/25)
            tube([(0,-11,0),(x,y-5,z)],2,green)
            if k=='romanesco':
                profile([(0,0),(5,0),(4,5),(2.5,10),(0,17)],(x,y-4,z))
                for q in range(7):ball((x+3*math.cos(q*2.4),y+q,z+3*math.sin(q*2.4)),(1.5,2,1.5))
            else:
                for q in range(7):ball((x+4*math.cos(q),y+q%3,z+4*math.sin(q)),(4,4.5,4),white if k=='cauliflower' else green)
        if k=='cauliflower':
            for a in (-1.3,-.7,.7,1.3):leaf((0,-24,-8),a,10,38,green)
    elif k in ('artichoke','brussels_sprout','cabbage','napa_cabbage','bok_choy','kale','spinach'):
        if k=='artichoke':
            tube([(0,-32,0),(0,-8,0)],3,green)
            for row in range(4):
                for j in range(9-row):
                    a=j*math.tau/(9-row)+row*.4;leaf((12*math.cos(a)*(1-row*.17),-13+row*8,12*math.sin(a)*(1-row*.17)),a*.18,5,19-row*2,green)
        elif k in ('cabbage','brussels_sprout'):
            ball((0,0,0),(20,20,20))
            if k=='brussels_sprout':tube([(0,-30,0),(0,-17,0)],3,green)
            for j in range(11):
                a=j*2.4;leaf((15*math.sin(a),-19,12*math.cos(a)),math.sin(a)*.8,12,36,color,1)
        elif k=='napa_cabbage':
            for j in range(8):
                a=j*math.tau/8;leaf((8*math.sin(a),-29,7*math.cos(a)),math.sin(a)*.25,10,53,color,1);tube([(8*math.sin(a),-29,7*math.cos(a)),(12*math.sin(a),12,9*math.cos(a))],1.5,white)
        else:
            for j in range(6):
                a=(j-2.5)*.35;x=math.sin(a)*7;tube([(0,-25,0),(x,0,j%2*3)],3 if k=='bok_choy' else .8,white if k=='bok_choy' else green)
                leaf((x,-4,j%2*3),a,10 if k!='spinach' else 6,29,green,3 if k=='kale' else .3)
    elif k in ('okra','cucumber','zucchini','eggplant','bell_pepper','chili','pumpkin','butternut_squash','bitter_melon','chayote','cacao_pod'):
        parameters={'okra':(5,30,5,.24),'cucumber':(9,30,0,0),'zucchini':(12,29,0,0),'eggplant':(17,24,0,0),'bell_pepper':(20,19,3,.17),'chili':(5,31,0,0),'pumpkin':(26,20,10,.14),'butternut_squash':(15,30,0,0),'bitter_melon':(10,29,10,.1),'chayote':(19,23,5,.1),'cacao_pod':(16,29,10,.17)}
        radius,h,lobes,amount=parameters[k];v=[];ix=[]
        for j in range(25):
            t=j/24;y=(t*2-1)*h;rr=max(.03,math.sin(math.pi*t))**(.6 if k in ('cucumber','zucchini') else .85)*radius
            if k in ('eggplant','butternut_squash'):rr*=1.3-.85*t
            if k=='chili':rr*=1.7*t+.08
            for q in range(33):
                a=q*math.tau/32;r=rr*(1+amount*math.cos(lobes*a));bend=7*math.sin(math.pi*t) if k=='chili' else 0
                v.append((r*math.cos(a)+bend,y,r*math.sin(a),math.cos(a),0,math.sin(a)))
        for j in range(24):
            for q in range(32):a=j*33+q;b=a+33;ix.extend((a,b,a+1,a+1,b,b+1))
        vv=np.array(v,dtype='f4');ii=np.array(ix,dtype='u4');tr=ii.reshape(-1,3);nn=np.zeros((len(v),3));fn=np.cross(vv[tr[:,1],:3]-vv[tr[:,0],:3],vv[tr[:,2],:3]-vv[tr[:,0],:3])
        for c in range(3):np.add.at(nn,tr[:,c],fn)
        nn/=np.maximum(np.linalg.norm(nn,axis=1)[:,None],1e-9);vv[:,3:]=nn;parts.append(((vv,ii),color,0.,.7))
        tube([(0,h-1,0),(0,h+6,0),(4,h+9,0)],2,green)
        if k in ('eggplant','bell_pepper','chili'):
            for q in range(5):leaf((0,h-3,0),q*math.tau/5,2.5,10,green)
        if k in ('cucumber','bitter_melon'):
            for q in range(80):
                a=q*2.4;y=(q%17/16*2-1)*h*.85;r=radius*math.sqrt(max(.1,1-(y/h)**2));ball((r*math.cos(a),y,r*math.sin(a)),(.9,2 if k=='bitter_melon' else .9,.9),green)
    elif k in ('peas','broad_bean'):
        for s in (-1,1):
            for j in range(12):
                t=j/11;y=-26+52*t;x=s*(3+5*math.sin(math.pi*t));ball((x,y,-2),(4,5,2),green)
        for j in range(6 if k=='peas' else 4):ball((0,-20+j*(8 if k=='peas' else 13),2),(4.5,4.5 if k=='peas' else 6,3.5),color)
        tube([(0,28,0),(4,33,0),(7,31,0)],.8,green)
    elif k=='corn_cob':
        for j in range(12):
            a=j*math.tau/12
            for q in range(12):ball((9*math.cos(a),-23+q*4,9*math.sin(a)),(2.6,2.2,2.6))
        for a in (-1.1,-.6,.6,1.1):leaf((0,-28,-3),a,6,46,green)
    elif k=='lotus_root':
        # Eight physical through holes, made with an outer contour and individual annuli.
        for q in range(8):
            a=q*math.tau/8;x=12*math.cos(a);z=12*math.sin(a);ring((x,0,z),3.8,2.6,color)
            tube([(x,-17,z),(x,17,z)],2,color)
        ring((0,0,0),20,3,color);ring((0,0,0),4,2,color)
        for y in (-17,17):
            ring((0,y,0),20,2,color)
            for q in range(8):a=q*math.tau/8;ring((12*math.cos(a),y,12*math.sin(a)),3.8,2.6,color)
    elif k in ('avocado','lychee','longan','passion_fruit','pistachio','macadamia'):
        scales={'avocado':(20,27,9),'lychee':(19,19,8),'longan':(17,17,7),'passion_fruit':(23,23,9),'pistachio':(11,22,6),'macadamia':(21,21,10)}
        sc=scales[k];ball((0,0,-2),sc,brown if k in ('pistachio','macadamia') else color)
        ball((0,0,5),(sc[0]*.83,sc[1]*.83,sc[2]*.5),green if k=='avocado' else white)
        if k=='passion_fruit':
            for j in range(30):a=j*2.4;r=15*math.sqrt(j/30);ball((r*math.cos(a),r*math.sin(a),10),(2,2,1),brown)
        else:ball((0,-3,10),(9 if k=='avocado' else 6,11 if k=='avocado' else 9,5),green if k=='pistachio' else dark if k=='longan' else brown)
        if k=='pistachio':
            for s in (-1,1):ball((s*8,0,1),(3,20,7),cream)
    elif k in ('rambutan','durian','jackfruit','custard_apple','mangosteen','soursop','breadfruit'):
        sc={'rambutan':(19,21,18),'durian':(22,29,20),'jackfruit':(21,33,20),'custard_apple':(23,24,20),'mangosteen':(23,20,22),'soursop':(21,30,20),'breadfruit':(25,25,24)}[k];ball((0,0,0),sc)
        n={'rambutan':65,'durian':100,'jackfruit':150,'custard_apple':40,'mangosteen':0,'soursop':55,'breadfruit':90}[k]
        for j in range(n):
            yy=1-2*(j+.5)/n;a=j*2.39996;rr=math.sqrt(1-yy*yy);p=np.array((sc[0]*rr*math.cos(a),sc[1]*yy,sc[2]*rr*math.sin(a)));normal=p/np.array(sc);normal/=np.linalg.norm(normal)
            if k in ('rambutan','soursop'):tube([p,p+normal*(6 if k=='rambutan' else 3),p+normal*(9 if k=='rambutan' else 5)+np.array((2,-1,0))],.55,green)
            elif k in ('custard_apple','breadfruit'):ball(p,(4 if k=='custard_apple' else 2.5,4 if k=='custard_apple' else 2.5,2.5),green)
            else:
                # Spines as individually oriented tapered pointed meshes.
                tip=p+normal*(4 if k=='durian' else 1.8);basis=np.cross(normal,(0,1,0));basis/=max(np.linalg.norm(basis),1e-8);other=np.cross(normal,basis)
                pts=[p+2*(basis*math.cos(q*math.tau/4)+other*math.sin(q*math.tau/4)) for q in range(4)];v=[];idx=[]
                for q in range(4):
                    tri=[pts[q],pts[(q+1)%4],tip];no=np.cross(tri[1]-tri[0],tri[2]-tri[0]);no/=max(np.linalg.norm(no),1e-8);o=len(v);v.extend([(*pp,*no) for pp in tri]);idx.extend((o,o+1,o+2))
                parts.append(((np.array(v,dtype='f4'),np.array(idx,dtype='u4')),green,0.,.8))
        tube([(0,sc[1]-2,0),(3,sc[1]+8,0)],2,brown)
        if k=='mangosteen':
            for q in range(4):leaf((0,17,0),q*math.tau/4,6,15,green)
    elif k=='tamarind':
        tube([(-22,16,0),(-13,4,0),(-4,-8,1),(10,-19,0),(23,-18,0)],5,brown)
        for j in range(4):ball((-18+j*12,10-j*9,0),(7,8,6))
    elif k=='physalis':
        ball((0,-3,0),(10,10,10),red)
        for q in range(5):leaf((0,-23,0),q*math.tau/5,10,44,color)
        tube([(0,22,0),(3,33,0)],1,green)
    elif k in ('jujube','date_fruit','olive_fruit','chestnut','walnut','peanut','cashew','almond','hazelnut','pecan','brazil_nut','acorn'):
        if k=='cashew':tube([(11,18,0),(-1,20,0),(-13,10,0),(-13,-4,0),(-5,-13,0),(5,-11,0)],6)
        elif k=='brazil_nut':wedge([(-13,-20),(16,-12),(6,24)],17)
        elif k=='peanut':
            for y in (-11,11):ball((0,y,0),(13,16,11))
            for y in range(-22,24,4):ring((0,y,0),10+2*abs(y)/24,.45,brown)
            for q in range(10):
                a=q*math.tau/10;tube([(12*math.cos(a),y,10*math.sin(a)) for y in range(-22,23,3)],.4,brown)
        else:
            sc={'jujube':(14,21,13),'date_fruit':(12,25,11),'olive_fruit':(13,22,12),'chestnut':(23,19,17),'walnut':(21,23,19),'almond':(11,24,9),'hazelnut':(20,20,18),'pecan':(12,28,10),'acorn':(14,24,13)}[k];ball((0,0,0),sc)
            if k in ('walnut','pecan','date_fruit','almond'):
                for q in range(9):
                    a=q*math.tau/9;tube([(sc[0]*math.cos(a)*(math.sqrt(max(.01,1-(y/sc[1])**2))),y,sc[2]*math.sin(a)*math.sqrt(max(.01,1-(y/sc[1])**2))+.8*math.sin(y*.8)) for y in np.linspace(-sc[1]*.92,sc[1]*.92,24)],.55,brown)
            if k=='chestnut':ball((0,-13,6),(18,6,13),cream);profile([(0,15),(5,15),(0,25)])
            if k in ('acorn','hazelnut'):
                profile([(0,14),(16,14),(17,19),(11,25),(0,26)],tint=brown)
                for q in range(35):a=q*2.4;r=15*math.sqrt(q/35);ball((r*math.cos(a),19+5*(1-r/15),r*math.sin(a)),(1.7,1.7,1.7),brown)
            if k=='olive_fruit':ball((0,9,11),(4,6,1),brown)
            tube([(0,sc[1]-2,0),(2,sc[1]+4,0)],1,brown)
    elif k in ('baguette','croissant','pretzel','bagel','brioche','focaccia','sourdough','naan','pita','waffle','pancake','crepe','cannoli','churro','cinnamon_roll'):
        if k=='baguette':
            ball((0,0,0),(10,34,9))
            for y in range(-22,25,11):tube([(-6,y-3,7),(0,y,10),(6,y+3,7)],1.2,cream)
        elif k=='croissant':
            for j in range(13):
                a=math.pi*.17+j*math.pi*.66/12;r=24;size=3+8*math.sin(math.pi*j/12)
                ball((r*math.cos(a),-10+r*math.sin(a),0),(size,size*.75,8*math.sin(math.pi*j/12)+2))
        elif k=='pretzel':
            tube([(-17,-13,0),(-25,0,0),(-23,18,0),(-10,23,0),(0,12,2),(14,-13,3),(22,-10,2),(25,3,0),(22,18,0),(10,23,0),(0,12,-2),(-14,-13,-3),(-17,-13,0)],4.3)
            for j in range(20):ball((19*math.sin(j*2.4),10*math.cos(j*2.4),4),(1,1,.7),white)
        elif k=='bagel':ring((0,0,0),15,8,axis='z');seeds((0,0,8),19,4,30,white)
        elif k=='brioche':
            profile([(0,-23),(15,-23),(20,-12),(21,0),(16,9),(0,14)]);ball((0,19,0),(10,10,10))
            for q in range(10):a=q*math.tau/10;tube([(15*math.cos(a),-23,15*math.sin(a)),(20*math.cos(a),-5,20*math.sin(a))],.6,brown)
        elif k=='focaccia':
            block((0,0,0),(48,11,37))
            for j in range(20):a=j*2.4;r=math.sqrt(j/20);ball((20*r*math.cos(a),5.5,15*r*math.sin(a)),(1.7,.6,1.7),brown)
        elif k=='sourdough':
            ball((0,-2,0),(26,19,23))
            for s in (-1,1):tube([(-18,11,s*10),(0,18,0),(18,11,-s*10)],1.5,cream)
        elif k=='naan':
            ball((0,0,0),(17,3,29))
            for j in range(16):a=j*2.4;r=math.sqrt(j/16);ball((14*r*math.cos(a),2.2,24*r*math.sin(a)),(3,1.6,3),brown)
        elif k=='pita':
            ball((0,-4,0),(24,5,23));ball((0,4,-6),(24,4,17));tube([(-20,3,8),(0,5,11),(20,3,8)],1,brown)
        elif k=='waffle':
            block((0,-3,0),(47,5,47))
            for q in range(-3,4):block((q*7,2,0),(2,5,47));block((0,2,q*7),(47,5,2))
        elif k=='pancake':
            for y in (-9,-3,3):profile([(0,y),(24,y),(25,y+2),(23,y+4),(0,y+4)])
            block((0,9,0),(10,3,9),(.82,.7,.27));tube([(-8,7,0),(2,7,5),(14,6,4),(22,1,7),(24,-5,7)],1.5,brown)
        elif k=='crepe':
            for j in range(4):
                start=len(parts);wedge([(-24,-20),(26,-14),(-17,28)],1.2,cream);mesh,t,m,r=parts[-1];parts[-1]=(_transformed(mesh,(0,j*1.6,0),scale=(1-j*.08,1,1-j*.08)),t,m,r)
        elif k=='cannoli':
            ring((0,0,0),9,2,axis='z');add(lathe([(9,-27),(11,-27),(11,27),(9,27),(9,-27)],24),angle=math.pi/2)
            for s in (-1,1):ball((s*27,0,0),(3,8,8),white)
        elif k=='churro':
            for q in range(8):a=q*math.tau/8;tube([(3.8*math.cos(a),y,3.8*math.sin(a)) for y in np.linspace(-31,31,8)],1.7)
        else:
            profile([(0,-8),(23,-8),(24,5),(21,9),(0,10)])
            tube([(r*math.cos(t),10,r*math.sin(t)) for t in np.linspace(0,math.tau*3.5,150) for r in [1+t*.94]],.9,brown)
    elif k in ('macaron','madeleine','financier','scone','muffin','cupcake','cream_puff','eclair','mille_feuille','opera_cake','swiss_roll','baumkuchen','cheesecake','pavlova','meringue','panna_cotta','creme_brulee','flan','baklava','lokum','halva','marzipan','nougat'):
        if k=='macaron':
            for y in (-7,7):ball((0,y,0),(24,7,22));ring((0,y*.5,0),21,2.5,color)
            profile([(0,-3),(23,-3),(23,3),(0,3)],tint=white)
        elif k=='madeleine':
            ball((0,0,0),(23,7,28))
            for q in range(-4,5):tube([(q*2,-1,-23),(q*4,7,0),(q*4,3,20)],.7,brown)
        elif k=='financier':block((0,0,0),(22,10,49));ball((0,5,0),(8,3,17),brown)
        elif k=='scone':
            wedge([(-23,-17),(23,-17),(0,24)],15)
            for y in (-3,1,4):tube([(-17,y,0),(0,y+1,19),(17,y,0)],.6,cream)
        elif k in ('muffin','cupcake'):
            profile([(0,-26),(14,-26),(19,0),(0,0)],tint=cream)
            for q in range(16):a=q*math.tau/16;tube([(14*math.cos(a),-26,14*math.sin(a)),(19*math.cos(a),0,19*math.sin(a))],.45,brown)
            if k=='muffin':ball((0,4,0),(23,14,23));seeds((0,15,0),16,16,12,brown)
            else:tube([(r*math.cos(t),2+t*1.4,r*math.sin(t)) for t in np.linspace(0,math.tau*3,100) for r in [max(.2,18-t*.9)]],3.7,white)
        elif k=='cream_puff':
            ball((0,-6,0),(23,14,21));ball((0,7,0),(24,12,22));ring((0,0,0),21,2,white)
            for q in range(7):a=q*math.tau/7;tube([(17*math.cos(a),15,17*math.sin(a)),(6*math.cos(a),18,6*math.sin(a))],1,brown)
        elif k=='eclair':ball((0,0,0),(11,8,32));ball((0,7,0),(10,2.5,29),brown);tube([(-10,-1,-25),(-11,0,0),(-10,-1,25)],1,white)
        elif k in ('mille_feuille','opera_cake','nougat','lokum'):
            if k=='lokum':block((0,0,0),(28,24,28));seeds((0,12.3,0),12,12,24,white)
            elif k=='nougat':
                block((0,0,0),(43,15,26),white)
                for j in range(18):a=j*2.4;r=math.sqrt(j/18);ball((18*r*math.cos(a),7.5,10*r*math.sin(a)),(2,1,3),brown if j%2 else green)
            else:
                for j in range(7 if k=='opera_cake' else 5):block((0,j*3.4-11,0),(40,3.2,31),brown if j%2==0 and k=='opera_cake' else color if j%2==0 else white)
                if k=='mille_feuille':
                    for x in (-12,-6,0,6,12):tube([(x,6,-14),(x+3,6,0),(x,6,14)],.4,brown)
        elif k in ('swiss_roll','baumkuchen'):
            if k=='baumkuchen':
                profile([(8,-13),(25,-13),(25,13),(8,13),(8,-13)])
                for r in range(10,25,2):ring((0,13.2,0),r,.35,brown)
            else:
                add(lathe([(0,-25),(18,-25),(18,25),(0,25)],32),angle=math.pi/2)
                tube([(26,r*math.cos(t),r*math.sin(t)) for t in np.linspace(0,math.tau*2.8,100) for r in [1+t*.85]],1.1,white)
        elif k in ('cheesecake','baklava','halva'):
            polygon=[(-22,-18),(23,-18),(-18,25)] if k!='baklava' else [(0,-27),(20,0),(0,27),(-20,0)]
            wedge(polygon,17,white if k=='cheesecake' else color)
            # Add thin distinct crumb/layer edges on both long sides.
            for y in ((-8,) if k=='cheesecake' else (-7,-3,1,5)):
                for a,b in zip(polygon,polygon[1:]+polygon[:1]):tube([(a[0],y,a[1]),(b[0],y,b[1])],.5,brown)
            if k=='baklava':seeds((0,9,0),9,17,30,green)
        elif k=='pavlova':
            profile([(0,-12),(23,-12),(26,0),(23,10),(17,7),(16,1),(0,0)],tint=white)
            for q in range(14):a=q*math.tau/14;tube([(22*math.cos(a),-10,22*math.sin(a)),(24*math.cos(a),7,24*math.sin(a))],1.1,white)
            ball((0,5,0),(16,7,16),white)
        elif k=='meringue':
            profile([(0,-19),(23,-19),(22,-10),(18,2),(10,15),(2,26),(0,29)],tint=white)
            for q in range(9):a=q*math.tau/9;tube([(r*math.cos(a+y*.03),y,r*math.sin(a+y*.03)) for y in np.linspace(-17,25,20) for r in [max(1,20-(y+17)*.46)]],1.1,white)
        elif k=='panna_cotta':profile([(0,-20),(22,-20),(18,16),(0,16)],tint=white);ball((0,16,0),(18,.8,18),red);plate()
        elif k=='creme_brulee':
            profile([(0,-15),(24,-15),(26,2),(24,4),(23,1),(0,1)],tint=white);profile([(0,2),(23,2),(23,3),(0,3)],tint=brown)
            seeds((0,3.4,0),21,21,40,cream)
        elif k=='flan':
            profile([(0,-20),(24,-20),(17,17),(0,17)]);profile([(0,17),(17,17),(18,18),(0,18)],tint=brown);plate()
            tube([(16,18,0),(18,8,0),(19,-2,0)],1.1,brown)
        elif k=='marzipan':
            block((0,0,0),(23,16,49));block((0,0,25),(22,15,1),white)
            for q in range(6):tube([(-10,8,-19+q*7),(10,8,-18+q*7)],.4,cream)
    elif k in ('rice_ball','sushi_nigiri','maki_roll','kimbap','bibimbap','tteokbokki','mandu','baozi','siu_mai','zongzi','mochi','dorayaki','taiyaki','tanghulu','spring_roll','samosa','empanada','ravioli','farfalle','fusilli','penne','lasagna','pizza_slice','taco','burrito','falafel','hummus','couscous','paella','ramen','pho','udon','spaghetti','pad_thai','bibim_noodles','hotteok','bungeoppang','jeon','korean_pancake_scallion','japchae'):
        if k=='rice_ball':
            wedge([(-24,-16),(24,-16),(0,25)],18,white);block((0,-1,-16),(17,21,2),dark)
            for j in range(20):a=j*2.4;r=math.sqrt(j/20);ball((16*r*math.cos(a),9.5,11*r*math.sin(a)),(1,.6,2),white)
        elif k=='sushi_nigiri':
            ball((0,-4,0),(15,9,26),white);ball((0,6,0),(18,3,31),(.72,.31,.22))
            for z in range(-22,24,6):tube([(-13,7,z),(0,9,z+3),(13,7,z+1)],.5,white)
        elif k in ('maki_roll','kimbap'):
            profile([(0,-16),(23,-16),(23,16),(0,16)],tint=dark);profile([(0,16.1),(21,16.1),(0,16.2)],tint=white)
            for j in range(5 if k=='kimbap' else 2):a=j*math.tau/5;ball((8*math.cos(a),16.6,8*math.sin(a)),(3,1,3),[green,red,cream,brown,white][j])
            if k=='maki_roll':ball((0,16.7,0),(6,1,6),red)
        elif k=='bibimbap':
            bowl();profile([(0,-5),(24,-5),(0,-4)],tint=white)
            for j in range(6):
                a=j*math.tau/6
                for q in range(6):tube([(r*math.cos(a+q*.05),-2+q*.25,r*math.sin(a+q*.05)) for r in range(6,24,3)],1,[green,red,brown][j%3])
            ball((0,1,0),(10,1,9),white);ball((0,3,0),(4,2,4),cream)
        elif k=='tteokbokki':
            plate();ball((0,-16,0),(25,2,25),red)
            for j in range(9):a=j*2.4;r=17*math.sqrt(j/9);add(lathe([(0,-7),(3,-7),(3,7),(0,7)],12),(r*math.cos(a),-12+j%2*3,r*math.sin(a)),red,angle=.8+j*.3)
        elif k in ('mandu','empanada'):
            ball((0,-6,0),(26,12,12))
            for q in range(13):a=math.pi*q/12;tube([(24*math.cos(a),-4+15*math.sin(a),0),(24*math.cos(a)+1,-3+15*math.sin(a),3)],1.4,brown if k=='empanada' else cream)
            tube([(-25,-5,0),(-15,8,0),(0,13,0),(15,8,0),(25,-5,0)],1.8)
            if k=='empanada':
                for q in range(6):tube([(-18+q*7,-2,10),(-15+q*7,2,10)],.5,brown)
        elif k=='baozi':
            profile([(0,-19),(18,-19),(25,-5),(22,10),(10,22),(0,24)],tint=white)
            for q in range(12):a=q*math.tau/12;tube([(22*math.cos(a),2,22*math.sin(a)),(12*math.cos(a+.2),18,12*math.sin(a+.2)),(2*math.cos(a+.4),24,2*math.sin(a+.4))],.7,cream)
        elif k=='siu_mai':
            profile([(0,-22),(17,-22),(20,13),(15,18),(12,11),(0,10)])
            for q in range(12):a=q*math.tau/12;tube([(17*math.cos(a),-21,17*math.sin(a)),(18*math.cos(a),17,18*math.sin(a))],1.3)
            seeds((0,13,0),11,11,23,brown);ball((0,16,0),(3,3,3),red)
        elif k in ('zongzi','samosa'):
            # Four triangulated faces of a stuffed tetrahedral packet.
            p=[(-24,-20,-17),(24,-20,-17),(0,-20,26),(0,25,0)];v=[];ii=[]
            for face in ((0,2,1),(0,1,3),(1,2,3),(2,0,3)):
                tri=np.array([p[q] for q in face]);n=np.cross(tri[1]-tri[0],tri[2]-tri[0]);n=n/np.linalg.norm(n);o=len(v);v.extend([(*pp,*n) for pp in tri]);ii.extend((o,o+1,o+2))
            parts.append(((np.array(v,dtype='f4'),np.array(ii,dtype='u4')),green if k=='zongzi' else color,0.,.8))
            if k=='zongzi':
                tube([(-14,-20,-17),(-10,10,-7),(0,24,0),(10,10,10),(14,-20,11),(-14,-20,-17)],.8,cream)
                tube([(-23,-19,-16),(0,-19,25),(23,-19,-16),(-23,-19,-16)],.8,cream)
            else:
                for q in range(9):ball((-21+q*5,-18,-17),(1.5,2,1.5),brown)
        elif k=='mochi':ball((0,-3,-2),(24,16,18),white);ball((0,-3,10),(18,12,3),brown)
        elif k=='dorayaki':
            for y in (-7,7):ball((0,y,0),(26,5,25))
            profile([(0,-4),(24,-4),(24,4),(0,4)],tint=brown)
        elif k in ('taiyaki','bungeoppang'):
            ball((-5,0,0),(23,6,15));wedge([(12,-4),(30,-19),(27,18)],9)
            ball((-21,5,3),(2,1,2),brown)
            for q in range(6):tube([(-19+q*6,5,-10),(-14+q*5,7,0),(-19+q*6,5,10)],.55,brown)
            if k=='taiyaki':leaf((-4,2,-8),math.pi,6,17,color)
            else:leaf((-3,2,10),0,8,15,color);tube([(-23,2,-5),(-26,3,0),(-23,2,5)],.8,brown)
        elif k=='tanghulu':
            tube([(0,-37,0),(0,31,0)],.85,cream)
            for j in range(3):ball((0,-13+j*19,0),(10,11,10),red);ball((3,-10+j*19,8),(2,3,1),white)
        elif k in ('spring_roll','burrito'):
            ball((0,0,0),(11,9,31));tube([(-9,4,-24),(8,8,-8),(-9,5,12),(7,4,26)],.6,brown)
            if k=='burrito':
                ball((0,0,29),(10,8,1.4),white)
                for j in range(12):a=j*2.4;r=7*math.sqrt(j/12);ball((r*math.cos(a),r*math.sin(a),31),(1.6,1.6,1),green if j%2 else brown)
        elif k=='ravioli':
            block((0,0,0),(38,3,38));ball((0,3,0),(13,6,13))
            for q in range(-4,5):
                for s in (-1,1):block((q*4,1,s*18),(2,2,5),cream);block((s*18,1,q*4),(5,2,2),cream)
        elif k=='farfalle':
            for s in (-1,1):wedge([(0,-4),(s*25,-17),(s*25,17),(0,4)],3)
            tube([(0,-4,-4),(0,4,0),(0,-4,4)],2,cream)
        elif k=='fusilli':
            tube([(7*math.cos(t),-29+t*3.2,7*math.sin(t)) for t in np.linspace(0,math.tau*3,100)],3)
            tube([(0,-29,0),(0,31,0)],1.5)
        elif k=='penne':
            # Slanted ends are modeled by moving each ring's vertices along y.
            mesh=lathe([(6,-25),(9,-25),(9,25),(6,25),(6,-25)],24);v,ix=mesh;v[:,1]+=v[:,0]*.65;add((v,ix))
            for q in range(16):a=q*math.tau/16;tube([(9*math.cos(a),-24+6*math.cos(a),9*math.sin(a)),(9*math.cos(a),24+6*math.cos(a),9*math.sin(a))],.4)
        elif k=='lasagna':
            for j in range(6):
                block((0,-15+j*5,0),(44,4,35),red if j%2 else cream)
                if j%2==0:
                    for s in (-1,1):tube([(-22+q*2,-13+j*5+math.sin(q)*1.2,s*18) for q in range(23)],.7,cream)
        elif k=='pizza_slice':
            wedge([(-24,-22),(24,-22),(0,28)],5,cream);tube([(-24,3,-22),(0,4,-26),(24,3,-22)],4,brown)
            for x,z in [(-10,-9),(10,-11),(0,6)]:profile([(0,4),(5,4),(5,5),(0,5)],(x,0,z),red)
        elif k=='taco':
            # Upright U shell; narrow ribbons of filling occupy the actual cavity.
            tube([(18*math.cos(a),18*math.sin(a)-10,-25) for a in np.linspace(math.pi,math.tau,32)],1.5)
            for z in range(-24,25,3):tube([(18*math.cos(a),18*math.sin(a)-10,z) for a in np.linspace(math.pi,math.tau,20)],1.7)
            for j in range(16):ball((8*math.sin(j*2.4),-8+j%3, -21+j*2.8),(3,3,3),green if j%2 else brown)
        elif k=='falafel':
            ball((0,0,-1),(23,18,17));ball((0,0,12),(18,14,3),green)
            for j in range(45):a=j*2.4;r=math.sqrt(j/45);ball((20*r*math.cos(a),15*r*math.sin(a),13),(1,1,1),brown)
        elif k=='hummus':
            plate();ball((0,-13,0),(25,7,25));tube([(r*math.cos(t),-5,r*math.sin(t)) for t in np.linspace(0,math.tau*3,120) for r in [t*1.2]],.7,brown)
        elif k=='couscous':
            plate()
            for j in range(190):a=j*2.4;r=24*math.sqrt(j/190);ball((r*math.cos(a),-17+(24-r)*.8,r*math.sin(a)),(1.3,1.2,1.3))
        elif k=='paella':
            profile([(0,-21),(27,-21),(30,-12),(28,-10),(0,-10)],tint=dark)
            for s in (-1,1):ring((s*32,-13,0),5,1.5,dark,axis='z')
            seeds((0,-8,0),25,25,100,cream)
            for j in range(6):a=j*math.tau/6;ring((17*math.cos(a),-6,17*math.sin(a)),3.5,1.2,white)
        elif k in ('ramen','pho','udon','spaghetti','pad_thai','bibim_noodles','japchae'):
            if k in ('ramen','pho','udon'):bowl();base=-5
            else:plate();base=-13
            thickness={'ramen':.65,'pho':.85,'udon':1.6,'spaghetti':.55,'pad_thai':1.,'bibim_noodles':.5,'japchae':.45}[k]
            tint=red if k=='bibim_noodles' else brown if k=='japchae' else white if k in ('udon','pho') else cream
            for j in range(16):
                a=j*2.4;r=3+j*1.15
                tube([(r*math.cos(t)+2*math.sin(t*6+j),base+j%4*.7,r*math.sin(t)) for t in np.linspace(a,a+math.tau*1.5,70)],thickness,tint)
            if k=='ramen':ball((9,base+4,1),(7,2,10),white);ball((9,base+6,1),(3,1.5,4),cream);block((-13,base+7,-10),(10,15,1),dark)
            elif k=='pho':
                for j in range(5):leaf((j*3-8,base+3,0),(j-2)*.5,2,12,green)
            elif k=='udon':
                for j in range(8):ring((-12+j*3,base+3,-7+j%3*4),1.8,.7,green)
            elif k=='spaghetti':ball((0,base+4,0),(11,3,11),red)
            elif k=='pad_thai':
                for j in range(12):tube([(-15+j*2,base+3,-10),(j-6,base+5,12)],.5,white);ball((j-6,base+5,12),(1.2,.7,1),cream)
            else:
                for j in range(9):tube([(-16+j*4,base+4,-10),(j*3-13,base+5,14)],.9,green if j%2 else red)
        elif k in ('hotteok','jeon','korean_pancake_scallion'):
            ball((0,0,0),(27,3.5,26))
            if k=='hotteok':ball((9,0,17),(12,2,4),brown)
            else:
                for j in range(10 if k=='jeon' else 17):
                    x=(j-8)*2.5 if k=='korean_pancake_scallion' else (j-4.5)*4
                    z=math.sqrt(max(0,23*23-x*x));tube([(x,3,-z),(x+2,4,z)],.9,green)
                if k=='jeon':
                    for j in range(6):ball((-14+j*5,4,j%2*14-7),(2,.7,3),red)
    else:
        raise KeyError('No authored botanical geometry for '+k)
    # Expose edible top surfaces to the fixed frontal calendar camera.
    top_view={'focaccia','naan','pita','waffle','pancake','crepe','cinnamon_roll','macaron','financier','scone','mille_feuille','opera_cake','baumkuchen','cheesecake','pavlova','panna_cotta','creme_brulee','flan','baklava','lokum','halva','nougat','rice_ball','sushi_nigiri','maki_roll','kimbap','bibimbap','tteokbokki','siu_mai','dorayaki','spring_roll','burrito','ravioli','farfalle','lasagna','pizza_slice','hummus','couscous','paella','ramen','pho','udon','spaghetti','pad_thai','bibim_noodles','hotteok','jeon','korean_pancake_scallion','japchae'}
    if k in top_view:
        from calendar_renderer import rotation
        matrix=rotation((1,0,0),.85 if k in {'bibimbap','ramen','pho','udon'} else .70)
        tilted=[]
        for (v,i),c,m,r in parts:
            v=v.copy();v[:,:3]=v[:,:3]@matrix.T;v[:,3:]=v[:,3:]@matrix.T
            tilted.append(((v,i),c,m,r))
        parts=tilted
    return parts

EVENT_KINDS = MappingProxyType({})
SUBJECT_THEMES = MappingProxyType({k:('식물과 식재료' if i<70 else '세계의 음식') for i,(k,*_) in enumerate(_DATA)})


# Botanical second batch: organs with different architecture, not palette variants.
_FLORA = '''
bleeding_heart|금낭화|D584A2|arched|7|14|24|휘어진 꽃대에 매달린 심장꽃과 흰 돌출 꽃잎
columbine|매발톱꽃|A081BA|spurred|5|9|21|다섯 꽃잎 뒤쪽으로 긴 꿀주머니
fuchsia|푸크시아|C56B9B|pendant|4|7|23|아래로 늘어진 긴 관과 젖혀진 네 꽃받침
bird_of_paradise|극락조화|D4A148|bird|3|5|32|수평의 배 모양 포와 솟은 좁은 꽃
lady_slipper|복주머니란|D1AE78|slipper|3|9|23|부푼 주머니형 입술꽃잎과 긴 옆 꽃잎
pitcher_plant|벌레잡이통풀|AE8170|pitcher|3|12|36|뚜껑 달린 속 빈 긴 벌레잡이통
sundew|끈끈이주걱|B77B7C|sundew|7|4|27|방사형 숟가락 잎의 끝마다 선모
venus_flytrap|파리지옥|9BAE75|trap|5|10|22|경첩처럼 열린 두 잎과 가장자리 긴 이빨
rafflesia|라플레시아|B86C59|rafflesia|5|13|24|두꺼운 다섯 갈래 화피와 깊은 중앙 구멍
corpse_flower|시체꽃|AB7C86|spadix|1|24|48|물결치는 큰 불염포와 높은 육수꽃차례
bat_flower|박쥐꽃|76617C|bat|4|14|25|검은 날개 같은 포와 아래로 처진 긴 실
hoya|호야|CEB6BB|wax|5|3|6|둥근 산형 꽃차례의 두 겹 별 모양 꽃
stephanotis|마다가스카르자스민|DEDFCC|tube|5|5|13|긴 흰 관 끝에 펼쳐진 다섯 두꺼운 꽃잎
plumeria|플루메리아|DECEA5|pinwheel|5|8|20|서로 한쪽을 덮는 다섯 주걱 꽃잎
gardenia|치자꽃|E0DDC8|spiral|7|9|17|광택 잎 위 나선으로 겹친 두꺼운 꽃잎
jasmine|재스민|E1DFCA|spray|7|3|10|마주난 작은 잎과 가지 끝의 흰 별꽃
nerine|네리네|CA89A6|curl|6|2|26|뒤틀린 가는 여섯 화피와 긴 수술
agapanthus|아가판서스|9FA7D0|umbel|6|3|10|긴 꽃자루가 방사형으로 뻗은 나팔꽃 산형
scabiosa|스카비오사|B18BC0|cushion|12|4|10|쿠션형 중심과 넓이가 다른 가장자리 꽃
his_globe_thistle|절굿대|92A2C4|thistle|35|1|9|방사형 뾰족한 가시꽃의 둥근 머리
strawflower|헬리크리섬|CFA55F|paper|18|3|15|여러 줄의 뾰족하고 마른 종이 같은 포
red_hot_poker|트리토마|C8874C|torch|28|2|9|촘촘한 늘어진 관꽃이 만드는 긴 원통 이삭
banksia|뱅크시아|C5AC6B|brush|52|1|7|굵은 원통 둘레의 빽빽한 긴 암술
bottlebrush|병솔나무꽃|B65A57|bottle|50|1|14|가느다란 축 둘레 방사형으로 긴 수술
kangaroo_paw|캥거루발톱꽃|B78868|paw|6|3|12|갈라진 끝에 손가락처럼 열리는 굽은 관꽃
mimosa_flower|은엽아카시아 꽃|D8C15E|pompom|17|2|6|두번 깃꼴 잎 위 여러 작은 구형 꽃차례
jacaranda|자카란다 꽃|A18FC5|bells|12|4|11|갈라진 가지에 모인 긴 종형 꽃
bougainvillea|부겐빌레아|CE83B1|bracts|3|9|19|세 장의 종이 같은 포 안 작은 관꽃
poinsettia|포인세티아|C86965|bract_star|9|8|27|위쪽에 펼쳐진 뾰족한 큰 포와 작은 중앙꽃
witch_hazel|풍년화|CCB75E|ribbon|4|1|27|네 개의 길고 꼬인 리본형 꽃잎
dogwood_bloom|산딸나무꽃|E0DDC9|four_bract|4|10|24|끝이 오목한 네 포엽 안 둥근 작은 꽃 무리
milkweed|박주가리꽃|BD9BAD|crown|5|5|13|뒤로 젖은 꽃잎 위 다섯 돌출 부화관
borage|보리지|91A5CE|star|5|5|19|뾰족한 별꽃과 중앙에 모인 검은 수술
comfrey|컴프리|B28DAA|coiled_bells|7|3|10|굽은 꽃대 한쪽에 늘어진 관형 꽃
solomons_seal|둥굴레꽃|D9DDC0|paired_bells|8|3|9|수평으로 휜 줄기 아래 쌍으로 매달린 꽃
lily_of_valley|은방울꽃|DFE3D1|bells_down|9|4|8|굽은 꽃대 한쪽의 아래로 열린 작은 방울꽃
muscari|무스카리|9496BA|urns|22|3|5|짧은 꽃대에 모인 항아리형 작은 꽃
 tuberose|튜베로즈|E0DCCC|double_spike|8|5|12|긴 꽃대의 마주난 두꺼운 흰 관꽃
gentian|용담|8D92C0|closed_trumpet|5|6|24|위로 좁게 열린 긴 다섯 갈래 통꽃
lisianthus|리시안셔스|B7A2CD|goblet|5|11|25|길게 선 꽃대 끝 넓은 잔 모양 꽃
flowering_tobacco|꽃담배|D2CCA9|long_tube|5|5|16|매우 긴 가는 관 끝의 납작한 다섯 갈래
acanthus_flower|아칸서스꽃|B6A0AD|hoods|9|4|10|높은 꽃대의 가시 포와 입술형 흰 꽃
amaranth_flower|아마란스꽃|B37C85|catkin|7|3|30|아래로 길게 처지는 구슬 같은 꽃 이삭
pincushion_protea|핀쿠션꽃|D2A255|pins|35|1|22|각각 끝이 둥근 길고 굽은 암술
strelitzia_nicolai|큰극락조화|DCD8C3|white_bird|3|5|35|짙은 수평 포에서 솟는 여러 좁은 화피
osmanthus|금목서꽃|D4B96F|axillary|4|2|6|마주난 긴 잎 겨드랑이에 모인 작은 네 갈래 꽃
heather|에리카|B88AA8|heather|30|2|5|가는 가지와 작은 바늘잎 사이 항아리꽃
coral_bells|휴케라꽃|C38E99|airy|14|2|6|아주 가는 가지 끝에 매달린 작은 종꽃
monkshood|투구꽃|9295BD|helmet|7|5|12|투구처럼 덮인 윗꽃잎과 아래 입술
balloon_milkweed|풍선덩굴 열매|BFC788|balloon|3|14|24|얇은 막 세 면이 부푼 풍선형 삭과
sea_holly|에린지움|9EAEB3|spiny|9|2|22|타원 꽃머리 아래 뾰족한 가시 포의 별
teasel|산토끼꽃|AA9A7B|teasel|36|1|7|긴 타원 꽃머리의 단단한 굽은 가시
venus_slipper_fern|아디안툼|8EA66F|maidenhair|22|3|8|검은 가는 줄기에 부채꼴 잎 조각
staghorn_fern|박쥐란|A3B38A|antlers|6|4|33|밑부분 둥근 잎과 사슴뿔처럼 갈라진 잎
horsetail|쇠뜨기|9CAF7E|jointed|8|1|16|마디마다 방사형 가는 가지가 난 속새
cycad_cone|소철 구과|B9A070|cone|60|3|5|두꺼운 축에 나선으로 쌓인 방패형 비늘
pine_cone|솔방울|A48765|pinecone|35|4|9|아래쪽이 벌어진 나선형 목질 비늘
cotton_boll|목화송이|DDD8C6|cotton|4|9|12|갈라진 마른 껍질 사이 네 솜 덩어리
wheat_ear|밀 이삭|CCBD85|wheat|14|2|6|중앙축에 교대로 달린 낟알과 긴 까락
barley_ear|보리 이삭|C3B57B|barley|20|2|7|세로줄 낟알보다 훨씬 길게 솟은 까락
rice_panicle|벼 이삭|C9BE88|rice|24|2|5|아래로 굽은 가지마다 늘어진 낟알
sorghum|수수 이삭|B59873|sorghum|75|2|4|갈라진 꽃대에 빽빽하게 모인 둥근 낟알
millet|조 이삭|C3B57A|millet|65|2|4|한쪽으로 굽은 굵은 원통 이삭
foxtail_grass|강아지풀|ACB779|foxtail|70|1|11|가는 줄기 끝의 부드러운 원통 꽃차례
cattail|부들|A88D69|cattail|1|8|30|굵고 매끈한 갈색 원통 꽃차례와 좁은 잎
papyrus|파피루스|A1AE70|papyrus|20|1|28|긴 줄기 끝에서 우산처럼 뻗는 실 같은 가지
lotus_seedpod|연밥|ACAA7D|seedpod|14|2|4|위가 넓고 구멍 속 씨가 보이는 역원뿔
poppy_seedpod|양귀비 씨방|A3AD8B|poppy_pod|9|2|14|둥근 삭과 위 방사형 암술머리 원반
maple_samara|단풍나무 시과|B6AA7F|samara|2|7|31|두 날개가 벌어진 쌍열매와 아래의 씨
sycamore_ball|플라타너스 열매|AA9476|sycamore|70|1|6|긴 자루 끝 방사형 수과가 모인 공
'''
_FLORA_DATA=[line.strip().split('|') for line in _FLORA.strip().splitlines()]
SUBJECTS=MappingProxyType({**SUBJECTS,**{k:ObjectSpec(k,n,'특집','decade_botanical_'+k,'#'+c,int(num),1,float(w),float(l),feature) for k,n,c,kind,num,w,l,feature in _FLORA_DATA}})
_FLORA_TYPES={k:kind for k,n,c,kind,*rest in _FLORA_DATA}
_food_geometry=geometry

def geometry(spec,color):
    if spec.key not in _FLORA_TYPES:return _food_geometry(spec,color)
    import numpy as np
    from calendar_renderer import sphere_mesh,lathe,_transformed
    from fruit_surface import surface_tube
    parts=[];green=(.13,.27,.055);brown=(.28,.15,.055);white=(.8,.79,.67);gold=(.65,.43,.09);dark=(.07,.035,.055)
    def add(mesh,pos=(0,0,0),tint=color,scale=(1,1,1),angle=0):parts.append((_transformed(mesh,pos,scale,angle),tint,0.,.76))
    def ball(p,s,t=color):add(sphere_mesh(1,12,8),p,t,s)
    def tube(p,r=.6,t=green):add(surface_tube(p,r,False,7),tint=t)
    def ring(p,r,minor=.5,t=color):tube([(p[0]+r*math.cos(a),p[1],p[2]+r*math.sin(a)) for a in np.linspace(0,math.tau,33)],minor,t)
    def petal(p,a,w,l,t=color,curl=3):
        # Smooth pointed, genuinely volumetric blade with variable centerline curvature.
        v=[];ix=[]
        for j in range(17):
            u=j/16;rad=max(.015,math.sin(math.pi*u))**.7
            for q in range(13):
                b=q*math.tau/12;x=w*rad*math.cos(b);y=l*u;z=.55*rad*math.sin(b)+curl*u*u
                v.append((p[0]+x*math.cos(a)-y*math.sin(a),p[1]+x*math.sin(a)+y*math.cos(a),p[2]+z,0,0,1))
        for j in range(16):
            for q in range(12):o=j*13+q;b=o+13;ix.extend((o,b,o+1,o+1,b,b+1))
        vv=np.array(v,dtype='f4');ii=np.array(ix,dtype='u4');tr=ii.reshape(-1,3);nn=np.zeros((len(v),3));fn=np.cross(vv[tr[:,1],:3]-vv[tr[:,0],:3],vv[tr[:,2],:3]-vv[tr[:,0],:3])
        for c in range(3):np.add.at(nn,tr[:,c],fn)
        nn/=np.maximum(np.linalg.norm(nn,axis=1)[:,None],1e-8);vv[:,3:]=nn;parts.append(((vv,ii),t,0.,.78))
    def flower(p,n,w,l,t=color,curl=3,eye=True):
        for q in range(n):petal(p,q*math.tau/n,w,l,t,curl)
        if eye:ball((p[0],p[1],p[2]+2),(2,2,1.5),gold)
    def trumpet(p,rad=5,length=12,t=color):
        add(lathe([(0,0),(rad*.25,0),(rad*.3,length*.5),(rad,length),(rad*.88,length),(rad*.2,length*.5),(0,0)],24),p,t)
    def stem(top=(0,8,0)):
        tube([(0,-35,0),(-1,-15,0),top],1)
        for a,y in ((-.8,-24),(.8,-15)):petal((0,y,0),a,4,19,green,1)
    kind=_FLORA_TYPES[spec.key];n=spec.count;w=spec.width;l=spec.length;k=spec.key
    if kind in ('arched','coiled_bells','paired_bells','bells_down','catkin'):
        stem((0,13,0));tube([(0,8,0),(3,28,0),(18,33,0),(32,24,0)],.9)
        for j in range(n):
            x=2+j*29/max(1,n-1);y=28+5*math.sin(j*math.pi/n)
            tube([(x,y,0),(x,y-7,0)],.4)
            if kind=='arched':
                for s in (-1,1):ball((x+s*2,y-10,0),(3,4,2.3));petal((x,y-10,2),math.pi,1.6,8,white)
            elif kind=='catkin':
                for q in range(12-j):ball((x+math.sin(q)*1.5,y-7-q*2,0),(2,2,2))
            else:
                add(lathe([(0,-10),(4,-10),(3,-7),(2,0),(0,0)],16),(x,y-6,0))
                if kind=='paired_bells':add(lathe([(0,-10),(3,-10),(2,-7),(1,0),(0,0)],16),(x+4,y-5,0))
    elif kind in ('spurred','pendant','slipper','bird','white_bird','spadix','bat','rafflesia','pitcher','trap','sundew'):
        if kind!='rafflesia':stem()
        if kind=='spurred':
            flower((0,5,0),5,8,22,curl=4)
            for q in range(5):a=q*math.tau/5;tube([(12*math.cos(a),5+12*math.sin(a),0),(17*math.cos(a),5+17*math.sin(a),-12),(9*math.cos(a),5+9*math.sin(a),-20)],1.5)
        elif kind=='pendant':
            tube([(0,8,0),(7,31,0),(20,24,0)],1)
            add(lathe([(0,-15),(5,-15),(8,-8),(4,5),(2,13),(0,13)],20),(20,10,0))
            for q in range(4):petal((20,9,0),q*math.tau/4,3,18,color,12)
            for q in range(8):tube([(20,0,0),(18+q*.7,-17,5)],.35,white)
        elif kind=='slipper':
            flower((0,12,-2),3,8,23);ball((0,-1,8),(12,12,10));ball((0,8,13),(8,2,3),dark)
            for s in (-1,1):petal((s*4,12,0),s*1.15,3,31,color,-4)
        elif kind in ('bird','white_bird'):
            petal((-24,1,0),-math.pi/2,6,49,green if kind=='bird' else dark,0)
            for j in range(3):petal((-8+j*8,3,0),-.4+j*.24,3,31+j*2,color,4)
            petal((4,6,3),-.8,2,25,(.15,.16,.42),1)
            if kind=='white_bird':
                petal((-21,18,-8),-math.pi/2,7,42,dark,0)
                for j in range(3):petal((-8+j*7,19,-8),-.35+j*.2,3,24+j*2,color,5)
                petal((-2,-32,-10),.35,9,50,green,1)
        elif kind=='spadix':
            for q in range(14):a=q*math.tau/14;petal((12*math.cos(a),-22,12*math.sin(a)),math.sin(a)*.5,7,48,color,8)
            add(lathe([(0,-8),(7,-8),(8,20),(4,37),(0,43)],24),tint=gold)
        elif kind=='bat':
            for s in (-1,1):petal((0,6,0),s*1.1,13,31,color,-2)
            for j in range(9):tube([((j-4)*2,10,3),((j-4)*5,-8,5),((j-4)*5,-34,2)],.35,color)
            flower((0,9,4),5,2,5)
        elif kind=='rafflesia':
            flower((0,0,-3),5,14,29,eye=False);add(lathe([(9,-4),(13,-4),(16,0),(11,10),(9,10),(10,1),(9,-4)],32),tint=color)
            for j in range(55):a=j*2.4;r=10+18*math.sqrt(j/55);ball((r*math.cos(a),r*math.sin(a),2),(1,.7,.5),white)
        elif kind=='pitcher':
            add(lathe([(0,-28),(7,-28),(11,-14),(10,13),(15,22),(12,24),(8,12),(6,-20),(0,-22)],32))
            petal((0,22,-8),0,14,20,green,4);ring((0,22,0),13,1.6,color)
            for q in range(8):a=q*math.tau/8;tube([(9*math.cos(a),-18,9*math.sin(a)),(9*math.cos(a),13,9*math.sin(a))],.3,green)
        elif kind=='trap':
            for j in range(5):
                a=(j-2)*.5;p=(20*math.sin(a),-6+15*math.cos(a),j%2*3)
                tube([(0,-30,0),p],.8)
                for s in (-1,1):
                    petal(p,s*.7,7,17,green,-s*7)
                    for q in range(7):tube([(p[0]+s*(3+q*1.2),p[1]+q*2,3),(p[0]+s*(5+q*1.2),p[1]+q*2+3,6)],.35,color)
        else:
            for j in range(7):
                a=j*math.tau/7;petal((0,-10,0),a,4,27,green,2)
                for q in range(9):
                    r=12+q;p=(-r*math.sin(a)+3*math.cos(q),-10+r*math.cos(a),3);tube([p,(p[0],p[1],7)],.2,color);ball((p[0],p[1],7),(.7,.7,.7),color)
    elif kind in ('wax','umbel','spray','axillary','pompom','bells','airy'):
        stem((0,8,0))
        count=15 if kind in ('wax','umbel') else 9 if kind in ('spray','pompom','bells') else 14
        for j in range(count):
            a=j*2.4;r=21*math.sqrt(j/count);p=(r*math.cos(a),10+r*math.sin(a),7*math.cos(j))
            tube([(0,2,0),p],.45)
            if kind=='pompom':
                ball(p,(4,4,4))
                for q in range(12):aa=q*2.4;tube([p,(p[0]+6*math.cos(aa),p[1]+6*math.sin(aa),p[2]+2)],.18,color)
            elif kind in ('bells','airy'):trumpet(p,w,l)
            else:
                flower(p,5 if kind=='wax' else 6 if kind=='umbel' else 4 if kind=='axillary' else 7,w,l,curl=2,eye=kind!='wax')
                if kind=='wax':flower((p[0],p[1],p[2]+3),5,1,3,white,0)
        if kind=='pompom':
            for s in (-1,1):
                for j in range(7):petal((s*j*2,-22+j,0),s*.8,1,8,green)
    elif kind in ('torch','brush','bottle','urns','double_spike','heather','hoods','helmet'):
        stem((0,33,0));count=n
        for j in range(count):
            y=-6+39*j/max(1,count-1);a=j*2.39996;rad=6 if kind!='bottle' else 3;p=(rad*math.cos(a),y,rad*math.sin(a))
            if kind in ('brush','bottle'):
                end=(p[0]+l*math.cos(a),y+2,p[2]+l*math.sin(a));tube([p,end],.28,color);ball(end,(.7,.7,.7),gold)
            elif kind in ('urns','heather'):ball(p,(3,4,3));ring((p[0],y+3,p[2]),1.4,.4,white)
            elif kind in ('helmet','hoods'):
                ball(p,(5,6,5));petal((p[0],y-4,p[2]+3),math.pi,3,8,white if kind=='hoods' else color)
                ball((p[0],y-2,p[2]+4),(3,2,1),dark)
            else:
                trumpet(p,w,l);petal((p[0],y,p[2]-2),a,1,8,green)
    elif kind in ('thistle','cushion','paper','pins','spiny','teasel'):
        stem();ball((0,8,0),(12,17 if kind=='teasel' else 11,12))
        if kind=='cushion':flower((0,8,6),12,4,23,color,3)
        if kind=='paper':
            for layer in range(3):flower((0,8,layer*2),18,3,23-layer*5,color,2)
        if kind=='spiny':flower((0,5,-3),9,2,30,green,-2)
        for j in range(35 if kind!='teasel' else 65):
            yy=1-2*(j+.5)/(35 if kind!='teasel' else 65);a=j*2.4;r=math.sqrt(1-yy*yy);p=(12*r*math.cos(a),8+yy*(17 if kind=='teasel' else 11),12*r*math.sin(a));end=(p[0]*1.6,p[1]+3,p[2]*1.6)
            tube([p,end],.35,color)
            if kind=='pins':ball(end,(1,1,1),gold)
    elif kind in ('maidenhair','antlers','jointed','papyrus'):
        stem((0,30,0))
        if kind=='jointed':
            for y in range(-20,29,7):
                ring((0,y,0),1.3,.5,brown)
                for q in range(8):a=q*math.tau/8;tube([(0,y,0),(12*math.cos(a),y+6,12*math.sin(a))],.35)
        elif kind=='papyrus':
            for q in range(20):
                a=q*math.tau/20;end=(27*math.cos(a),22+3*math.sin(q),27*math.sin(a));tube([(0,29,0),end],.45)
                for s in (-1,1):tube([end,(end[0]+s*4,end[1]-8,end[2]+s*3)],.2)
        elif kind=='antlers':
            ball((0,-24,0),(16,12,5),green)
            for s in (-1,1):
                tube([(0,-20,0),(s*10,1,0),(s*18,24,0)],3,green)
                for j in range(3):petal((s*(8+j*3),j*9-3,0),s*.7,4,17,green)
        else:
            for s in (-1,1):
                for j in range(5):
                    p=(s*(6+j*2),-18+j*9,0);tube([(0,-25,0),p],.35,brown)
                    for q in range(3):petal(p,(q-1)*.45+s*.7,3,8,green)
    elif kind in ('wheat','barley','rice','sorghum','millet','foxtail','cattail','cone','pinecone','sycamore'):
        stem((0,30,0))
        if kind=='cattail':
            add(lathe([(0,-2),(7,-2),(8,2),(8,26),(6,30),(0,30)],24),tint=brown)
            for s in (-1,1):petal((0,-35,0),s*.25,2,58,green)
        else:
            for j in range(n):
                a=j*2.4;y=-2+34*j/max(1,n-1)
                if kind in ('rice','millet'):bend=12*(j/n)**2
                else:bend=0
                r=4 if kind in ('wheat','barley','rice') else 9*math.sin(math.pi*(j+.5)/n) if kind in ('cone','pinecone') else 6
                if kind=='sycamore':
                    yy=1-2*(j+.5)/n;rr=math.sqrt(1-yy*yy);p=(15*rr*math.cos(a),10+15*yy,15*rr*math.sin(a));tube([(0,10,0),p],.7,brown);ball(p,(1.5,1.5,1.5),color)
                else:
                    p=(r*math.cos(a)+bend,y,r*math.sin(a))
                    if kind in ('cone','pinecone'):petal(p,a*.15,3.5 if kind=='pinecone' else 2.5,9 if kind=='pinecone' else 5,color,-3)
                    else:
                        ball(p,(2,4 if kind in ('wheat','barley','rice') else 2,2))
                        if kind in ('wheat','barley','foxtail'):tube([p,(p[0]+5*math.cos(a),y+(19 if kind=='barley' else 10),p[2]+5*math.sin(a))],.15,color)
    elif kind in ('cotton','balloon','seedpod','poppy_pod','samara'):
        stem((0,15,0))
        if kind=='cotton':
            for q in range(4):a=q*math.tau/4;ball((9*math.cos(a),12+7*math.sin(a),0),(10,11,9),white);petal((0,0,-3),a,4,23,brown)
        elif kind=='balloon':
            for q in range(3):a=q*math.tau/3;ball((8*math.cos(a),3,8*math.sin(a)),(9,21,9));tube([(0,-18,0),(15*math.cos(a),0,15*math.sin(a)),(0,24,0)],.5,green)
        elif kind=='seedpod':
            add(lathe([(0,-8),(5,-8),(22,12),(23,15),(0,15)],32))
            for j in range(14):a=j*2.4;r=18*math.sqrt(j/14);ball((r*math.cos(a),15.5,r*math.sin(a)),(2,1,2),dark);ball((r*math.cos(a),16,r*math.sin(a)),(1.2,.8,1.2),brown)
        elif kind=='poppy_pod':
            ball((0,6,0),(15,19,15));add(lathe([(0,24),(17,24),(18,26),(0,26)],24),tint=green)
            for q in range(9):a=q*math.tau/9;tube([(0,27,0),(16*math.cos(a),27,16*math.sin(a))],.6,brown)
        else:
            for s in (-1,1):ball((s*5,0,0),(5,7,4),brown);petal((s*5,0,0),s*1.1,7,31,color,2)
    else:
        stem()
        if kind in ('tube','closed_trumpet','long_tube','goblet','paw'):trumpet((0,0,0),10 if kind in ('closed_trumpet','goblet') else 4,24 if kind!='long_tube' else 33)
        center=(0,10 if kind not in ('long_tube','goblet','closed_trumpet') else 26,3)
        if kind=='spiral':
            for row in range(3):
                for q in range(n):petal((0,8,row*2),q*math.tau/n+row*.4,w,l-row*3,color,7)
        elif kind=='pinwheel':
            for q in range(5):petal((2*math.cos(q*math.tau/5),10+2*math.sin(q*math.tau/5),0),q*math.tau/5+.3,w,l,color,5)
        elif kind=='curl':
            flower(center,6,2,26,color,10)
            for q in range(6):a=q*math.tau/6;tube([(0,10,5),(15*math.cos(a),10+15*math.sin(a),15)],.35,white);ball((15*math.cos(a),10+15*math.sin(a),15),(1,1,1),gold)
        elif kind=='ribbon':
            for q in range(4):a=q*math.tau/4;tube([(-r*math.sin(a)+math.sin(r)*1.4,10+r*math.cos(a),3*math.sin(r*.5)) for r in np.linspace(1,27,45)],.8,color)
        elif kind in ('bracts','bract_star','four_bract'):
            flower((0,8,0),n,w,l,color,1,eye=False)
            for j in range(9):a=j*2.4;ball((4*math.cos(a),8+4*math.sin(a),4),(1.3,1.3,1.3),gold)
            if kind=='bracts':
                for q in range(3):trumpet((3*math.cos(q*2.1),10,4),1,7,white)
        elif kind=='crown':
            flower(center,5,5,13,color,-6)
            for q in range(5):a=q*math.tau/5;ball((5*math.cos(a),10+5*math.sin(a),8),(2,3,3),white)
        else:
            flower(center,n,w,l,color,4)
            if kind=='star':
                for q in range(5):a=q*math.tau/5;tube([(0,10,5),(2*math.cos(a),10+2*math.sin(a),13)],.7,dark)
    return parts
SUBJECT_THEMES=MappingProxyType({**SUBJECT_THEMES,**{k:'식물의 구조' for k in _FLORA_TYPES}})



# Canonical festival foods and ritual forms; these are objects, not event-label variants.
_FESTIVE = '''
challah|할라|C4A06A|braid|lunar_new_year|세 가닥이 교차한 긴 땋은 빵
matzah|마차|D3BD8D|perforated|harvest|작은 구멍 줄이 난 아주 얇은 정사각 빵
hamantaschen|하만타셴|BE9A64|triangle_cookie|lunar_new_year|세 모서리를 접어 중앙 소가 보이는 과자
sufganiyah|수프가니야|C5A16E|jam_donut|lights|구형 도넛 옆 주입구와 붉은 잼
latke|라트케|B69A5D|shreds|lights|불규칙한 감자 가닥을 눌러 튀긴 납작 전
rugelach|루겔라흐|B89461|small_crescent|lunar_new_year|삼각 반죽을 돌돌 말아 짧고 굽은 소형 빵
babka|바브카|AB865F|twisted_loaf|lunar_new_year|꼬인 초콜릿 반죽이 드러나는 직사각 빵
panettone|파네토네|BFA16F|dome_loaf|christmas|높은 종이 원통 위 크게 솟은 돔과 건과일
pandoro|판도로|D0B683|star_tower|christmas|위로 좁아지는 여덟 갈래 별 단면 빵
stollen|슈톨렌|CCBEA0|folded_loaf|christmas|한쪽 접힘이 길게 드러난 흰 가루 빵
lebkuchen|레프쿠헨|B5996F|heart_cookie|christmas|두꺼운 심장형 향신료 과자와 흰 테두리
speculaas|스페퀼라스|AA895E|stamped_cookie|christmas|돌출된 풍차 무늬를 새긴 긴 사각 비스킷
yule_log_cake|부슈 드 노엘|967457|log_cake|christmas|나무껍질 같은 줄무늬의 원통 롤케이크
mince_pie|민스파이|C6AA7B|star_pie|christmas|작은 원형 파이의 별 모양 덮개
christmas_pudding|크리스마스 푸딩|A18A68|pudding|christmas|반구형 짙은 푸딩과 위에서 흐른 흰 소스
king_cake|킹케이크|C6B18A|crown_cake|lunar_new_year|가운데 구멍 난 꼬인 고리 빵과 설탕 능선
pan_de_muerto|판 데 무에르토|BD9E6D|bone_bread|harvest|둥근 빵 위 교차한 뼈 모양 반죽
colomba_pasquale|콜롬바 파스콸레|C5AD7E|dove_bread|spring|새 모양으로 갈라지는 빵과 아몬드 껍질
simnel_cake|심넬 케이크|C9B991|marzipan_balls|spring|원형 과일 케이크 위 열한 개의 마지팬 공
hot_cross_bun|핫크로스번|C3A572|cross_bun|spring|작은 둥근 빵 위 도드라진 흰 십자
kulich|쿨리치|BCA57B|tall_iced|spring|높은 원통 빵과 가장자리로 흐른 흰 아이싱
maamoul|마아물|CCBB92|molded_cookie|lunar_new_year|방사형 깊은 틀 무늬의 작은 둥근 과자
qatayef|카타예프|BDA574|sealed_half|lunar_new_year|한쪽이 벌어진 반달 팬케이크와 견과 소
kleicha|클레이차|BEA777|date_spiral|lunar_new_year|대추야자 반죽을 감싼 납작한 나선 과자
modak|모다크|D8D0AB|pleated_peak|lights|깊은 세로 주름과 높은 뾰족한 끝의 찐 과자
gujiya|구지야|C5AA7E|crimped_half|lights|깊은 주름 테두리의 부푼 반달 과자
laddoo|라두|D2AD63|grain_ball|lights|작은 튀긴 알갱이가 뭉친 둥근 과자
jalebi|잘레비|CF9B48|spiral_fry|lights|가늘고 불규칙하게 교차하는 튀긴 반죽 고리
imarti|이마르티|C8954C|loop_flower|lights|중앙 고리 둘레에 규칙적인 겹 고리
 ghevar|게바르|C4AD7C|lattice_disk|lights|가운데가 뚫린 벌집처럼 촘촘한 튀김 원반
sakuramochi|사쿠라모치|D0AFB5|leaf_rice|spring|쌀알 질감의 긴 떡을 감싼 톱니 잎
kashiwamochi|가시와모치|D0CEB2|folded_leaf|children|반으로 접힌 납작 떡을 감싼 넓은 참나무 잎
chimaki|치마키|97A479|leaf_spindle|children|긴 잎으로 감싼 가느다란 방추형 떡과 매듭
kagami_mochi|가가미모치|DBD7BF|stacked_mochi|new_year|크기가 다른 두 둥근 떡 위 작은 감귤
vassilopita|바실로피타|C5AC79|coin_cake|new_year|윗면 방사선 칼집과 측면의 작은 동전
rosca_de_reyes|로스카 데 레예스|C4A16D|oval_ring|new_year|긴 타원 고리 빵의 번갈아 놓인 과일 띠
barmbrack|밤브랙|B7A17E|fruit_loaf|halloween|건포도가 박힌 높은 빵의 노출 단면
parkin|파킨|A38A61|oat_square|lights|거친 귀리 표면의 두꺼운 사각 케이크
kransekake|크란세카케|C6B58B|ring_tower|new_year|크기가 줄어드는 고리를 높이 쌓은 과자 탑
kourabiedes|쿠라비에데스|D6CEB9|powder_crescent|christmas|초승달 모양의 두꺼운 분가루 과자
melomakarono|멜로마카로나|BAA071|honey_oval|christmas|사선 홈이 찍힌 타원 쿠키와 부순 호두
faworki|파보르키|D2BF94|bow_fritter|carnival|중앙 구멍으로 뒤집어 넣은 얇은 반죽 매듭
paczki|퐁치키|BDA176|iced_donut|carnival|두꺼운 둥근 도넛의 밝은 띠와 넓은 아이싱
pizzelle|피첼레|CDB98F|snowflake_wafer|christmas|아주 얇은 원형 웨이퍼의 양각 눈꽃 격자
krapfen|크라프펜|C5AB80|jam_donut|carnival|잼을 넣은 두꺼운 둥근 튀김 빵
menorah|메노라|B5A46D|seven_lamp|lights|중앙 가지와 좌우 세 쌍의 일곱 등잔
hanukkiah|하누키아|B5A46D|nine_lamp|lights|높은 보조 촛대와 여덟 촛불 자리
dreidel|드레이들|B7A67D|spinning_top|lights|네모 몸통 아래 뾰족한 끝과 긴 손잡이
advent_wreath|대림환|78905C|wreath|christmas|둥근 가지 고리 위 네 개의 굵은 촛불
christingle|크리스팅글|C6A063|orange_candle|christmas|붉은 띠를 감은 오렌지 위 한 개의 긴 촛불
kadomatsu|가도마쓰|94A272|bamboo_cut|new_year|비스듬히 자른 높이가 다른 대나무 세 줄기
shimenawa|시메나와|C4B37D|sacred_rope|new_year|굵게 꼬인 볏짚 줄과 종이 지그재그 술
ofrenda_sugar_skull|설탕 해골|D8D0BA|sugar_skull|harvest|크고 둥근 눈구멍과 드러난 치아의 설탕 모형
papel_picado|파펠 피카도|C894AB|cut_paper|harvest|구멍을 대칭으로 낸 가로 종이 깃발
krathong|끄라통|9DAB74|banana_float|lights|접어 올린 바나나잎 그릇과 중앙 촛불
rakhri|라키|C3A16F|sacred_thread|harvest|중앙 원반 장식 양쪽으로 뻗은 꼰 실
rangoli|랑골리|C2A076|powder_pattern|lights|중앙 별과 겹치는 원형 색가루 무늬
toran|토란 장식|B3AE68|leaf_garland|lights|잎이 거꾸로 늘어진 문 위 장식 끈
hagoita|하고이타|B79877|ceremonial_paddle|new_year|넓은 주걱형 나무판 위 돌출된 깃꽃 장식
hamaya|하마야|B7A67A|ritual_arrow|new_year|긴 화살대 위 세 갈래 깃과 지그재그 종이
omamori|오마모리|B78A9B|amulet|new_year|위 모서리가 접힌 천 주머니와 꼰 고리 끈
mizuhiki|미즈히키|BEA47E|cord_knot|new_year|여러 평행 종이끈이 교차해 만든 매듭
kumade|구마데|B9A77D|bamboo_rake|harvest|넓게 휜 대나무 갈퀴와 중앙의 타원 장식
'''
_FESTIVE_DATA=[line.strip().split('|') for line in _FESTIVE.strip().splitlines()]
SUBJECTS=MappingProxyType({**SUBJECTS,**{k:ObjectSpec(k,n,'특집','decade_botanical_'+k,'#'+c,1,1,24,30,feature) for k,n,c,kind,event,feature in _FESTIVE_DATA}})
_FESTIVE_TYPES={k:kind for k,n,c,kind,*rest in _FESTIVE_DATA}
EVENT_KINDS=MappingProxyType({k:[event] for k,n,c,kind,event,feature in _FESTIVE_DATA})
SUBJECT_THEMES=MappingProxyType({**SUBJECT_THEMES,**{k:'세계의 명절과 의례' for k in _FESTIVE_TYPES}})
_botanical_geometry=geometry

def geometry(spec,color):
    if spec.key in ('pecan','cashew'):
        from seed_geometry46 import visual_override_geometry
        return visual_override_geometry(spec,color)
    if spec.key not in _FESTIVE_TYPES:return _botanical_geometry(spec,color)
    import numpy as np
    from calendar_renderer import sphere_mesh,box,lathe,_transformed,rotation
    from fruit_surface import surface_tube
    p=[];white=(.8,.79,.68);brown=(.3,.16,.06);green=(.15,.29,.06);dark=(.07,.035,.02);red=(.5,.07,.03);gold=(.64,.43,.12)
    def add(mesh,pos=(0,0,0),t=color,scale=(1,1,1),angle=0):p.append((_transformed(mesh,pos,scale,angle),t,0.,.75))
    def ball(pos,s,t=color):add(sphere_mesh(1,14,9),pos,t,s)
    def block(pos,s,t=color,a=0):add(box(s,min(s)*.12,4),pos,t,angle=a)
    def tube(pts,r=1,t=color,closed=False):add(surface_tube(pts,r,closed,8),t=t)
    def ring(pos,r,thick=1,t=color,axis='y'):
        pts=[(pos[0]+r*math.cos(a),pos[1],pos[2]+r*math.sin(a)) if axis=='y' else (pos[0]+r*math.cos(a),pos[1]+r*math.sin(a),pos[2]) for a in np.linspace(0,math.tau,49)];tube(pts,thick,t,True)
    def prof(pr,pos=(0,0,0),t=color):add(lathe(pr,32),pos,t)
    def flakes(y,rx,rz,n,t=white):
        for j in range(n):a=j*2.4;r=math.sqrt((j+.5)/n);ball((rx*r*math.cos(a),y,rz*r*math.sin(a)),(.8,.5,1.4),t)
    def blade(pos,a,w,l,t=green):
        # Closed leaf with an elliptic midrib and a sharp tip.
        v=[];ix=[]
        for j in range(13):
            u=j/12
            for q in range(9):
                b=q*math.tau/8;x=w*math.sin(math.pi*u)*math.cos(b);y=l*u;z=.5*math.sin(math.pi*u)*math.sin(b)+3*u*u
                v.append((pos[0]+x*math.cos(a)-y*math.sin(a),pos[1]+x*math.sin(a)+y*math.cos(a),pos[2]+z,0,0,1))
        for j in range(12):
            for q in range(8):a0=j*9+q;b=a0+9;ix.extend((a0,b,a0+1,a0+1,b,b+1))
        vv=np.array(v,dtype='f4');ii=np.array(ix,dtype='u4');tr=ii.reshape(-1,3);nn=np.zeros((len(v),3));fn=np.cross(vv[tr[:,1],:3]-vv[tr[:,0],:3],vv[tr[:,2],:3]-vv[tr[:,0],:3])
        for c in range(3):np.add.at(nn,tr[:,c],fn)
        nn/=np.maximum(np.linalg.norm(nn,axis=1)[:,None],1e-8);vv[:,3:]=nn;p.append(((vv,ii),t,0.,.8))
    def zigzag(x,y,z,length=20,t=white):
        # The paper is broad and flat, its folds are in depth as well as silhouette.
        for j in range(4):block((x+(-1)**j*2,y-j*length/4,z+j%2), (7,length/4+2,.5),t,(-1)**j*.4)
    def flame(pos):ball(pos,(1.5,4,1.3),(.83,.43,.045))
    kind=_FESTIVE_TYPES[spec.key];k=spec.key;tilt=True
    if kind in ('braid','twisted_loaf','small_crescent','folded_loaf','powder_crescent','honey_oval'):
        if kind=='braid':
            for q in range(3):tube([(8*math.cos(t+q*math.tau/3),-27+t*2.9,4*math.sin(t+q*math.tau/3)) for t in np.linspace(0,math.tau*3,90)],4.5)
        elif kind=='twisted_loaf':
            block((0,-8,0),(43,15,24))
            for q in range(2):tube([(x,3+5*math.sin(x*.24+q*math.pi),5*math.cos(x*.24+q*math.pi)) for x in np.linspace(-23,23,80)],5,brown if q else color)
        elif kind=='small_crescent':
            for q in range(8):ball(((q-3.5)*6,8*math.sin(q*math.pi/7),0),(4,4+4*math.sin(q*math.pi/7),6))
            for q in range(6):tube([(-14+q*6,4,-6),(-11+q*5,8,0),(-14+q*6,4,6)],.5,brown)
        elif kind=='folded_loaf':
            ball((0,0,0),(18,10,31));ball((7,6,0),(11,6,29),white);tube([(-3,8,-26),(-4,10,0),(-3,8,26)],.8,brown);flakes(10,12,26,45)
        elif kind=='powder_crescent':
            tube([(22*math.cos(a),0,22*math.sin(a)) for a in np.linspace(.2,math.pi-.2,45)],6,white);flakes(5,17,10,40)
        else:
            ball((0,0,0),(15,6,27))
            for q in range(-4,5):tube([(-11,5,q*4-4),(11,5,q*4+5)],.6,brown)
            flakes(7,10,22,30,brown)
    elif kind in ('perforated','stamped_cookie','oat_square','snowflake_wafer','cut_paper'):
        if kind=='snowflake_wafer':
            prof([(0,-2),(27,-2),(27,0),(0,0)])
            for q in range(8):
                a=q*math.tau/8;tube([(0,1,0),(25*math.cos(a),1,25*math.sin(a))],.6,brown)
                for r in (9,17):
                    for s in (-1,1):tube([(r*math.cos(a),1,r*math.sin(a)),((r+5)*math.cos(a+s*.25),1,(r+5)*math.sin(a+s*.25))],.5,brown)
            for r in (8,17,25):ring((0,1,0),r,.4,brown)
        elif kind=='cut_paper':
            # A perforated flag is built from strips so holes are empty, not painted.
            for x in (-30,30):block((x,0,0),(2,38,.6))
            for y in (-19,19):block((0,y,0),(62,2,.6))
            for x in range(-24,25,8):block((x,0,0),(2,35,.6))
            for y in range(-12,13,8):block((0,y,0),(60,2,.6))
            for s in (-1,1):
                ring((s*12,0,0),8,.7,color,'z')
            tilt=False
        else:
            block((0,0,0),(43 if kind!='stamped_cookie' else 27,2 if kind in ('perforated','stamped_cookie') else 17,43 if kind!='stamped_cookie' else 51))
            if kind=='perforated':
                for x in range(-18,19,5):
                    for z in range(-18,19,5):ball((x,1.1,z),(.65,.2,.65),brown)
            elif kind=='stamped_cookie':
                block((0,2,0),(12,2,18),brown)
                for q in range(4):a=q*math.pi/2;tube([(0,3,-4),(13*math.cos(a),3,13*math.sin(a)-4)],1.2,brown)
                prof([(0,2),(7,2),(5,7),(0,7)],(0,0,15),brown)
            else:flakes(9,20,20,90,white)
    elif kind in ('triangle_cookie','star_pie','molded_cookie','sealed_half','date_spiral','pleated_peak','crimped_half'):
        if kind=='triangle_cookie':
            ball((0,0,0),(22,2,22));ball((0,2,0),(12,1,12),brown)
            for q in range(3):a=q*math.tau/3;tube([(22*math.cos(a),2,22*math.sin(a)),(17*math.cos(a+1),5,17*math.sin(a+1)),(22*math.cos(a+2),2,22*math.sin(a+2))],4)
        elif kind=='star_pie':
            prof([(0,-8),(16,-8),(21,4),(19,6),(16,4),(0,4)]);ball((0,4,0),(17,.6,17),brown)
            for q in range(5):a=q*math.tau/5;tube([(0,6,0),(15*math.cos(a),6,15*math.sin(a)),(6*math.cos(a+.6),6,6*math.sin(a+.6))],2.4)
        elif kind=='molded_cookie':
            prof([(0,-7),(17,-7),(22,0),(16,9),(0,10)])
            for q in range(12):a=q*math.tau/12;tube([(19*math.cos(a),0,19*math.sin(a)),(7*math.cos(a),9,7*math.sin(a))],.7,brown)
            ring((0,10,0),6,.6,brown)
        elif kind=='date_spiral':
            prof([(0,-6),(24,-6),(24,6),(0,6)])
            tube([(r*math.cos(a),6.5,r*math.sin(a)) for a in np.linspace(0,math.tau*3,100) for r in [a*1.1]],1.2,brown)
            for q in range(12):a=q*math.tau/12;ball((23*math.cos(a),3,23*math.sin(a)),(.7,1,.7),brown)
        elif kind=='pleated_peak':
            prof([(0,-24),(21,-24),(20,-13),(15,1),(6,20),(0,29)],t=white)
            for q in range(13):a=q*math.tau/13;tube([(19*math.cos(a),-22,19*math.sin(a)),(15*math.cos(a),0,15*math.sin(a)),(1*math.cos(a),27,1*math.sin(a))],1,white)
            tilt=False
        else:
            ball((0,-1,0),(26,8,14))
            for q in range(14):a=q*math.pi/13;tube([(25*math.cos(a),0,14*math.sin(a)),(24*math.cos(a+.08),3,13*math.sin(a+.08))],1.2,brown)
            if kind=='sealed_half':ball((0,2,12),(15,4,3),white);flakes(6,14,4,20,green)
            else:tube([(-24,4,-5),(0,9,-7),(24,4,-5)],1.5,brown)
    elif kind in ('jam_donut','iced_donut','grain_ball','shreds'):
        if kind=='shreds':
            for j in range(70):a=j*2.4;r=22*math.sqrt(j/70);tube([(r*math.cos(a)-5,j%4,r*math.sin(a)-4),(r*math.cos(a)+6,j%4+1,r*math.sin(a)+4)],.7)
        elif kind=='grain_ball':
            ball((0,0,0),(21,21,21))
            for j in range(170):yy=1-2*(j+.5)/170;a=j*2.4;r=math.sqrt(1-yy*yy);ball((21*r*math.cos(a),21*yy,21*r*math.sin(a)),(1.8,1.8,1.8))
            for j in range(4):ball((-5+j*3,20,0),(1,.7,4),green)
        else:
            ball((0,0,0),(24,13,24));ring((0,-2,0),23,1.3,white)
            if kind=='iced_donut':ball((0,11,0),(21,2,21),white);flakes(13,18,18,25,brown)
            else:ball((0,0,23),(3,2,1.5),red);flakes(13,18,18,45,white)
            if k=='krapfen':tube([(-10,11,-14),(0,14,0),(12,11,13)],1,white)
    elif kind in ('dome_loaf','star_tower','pudding','crown_cake','bone_bread','dove_bread','marzipan_balls','cross_bun','tall_iced','coin_cake','oval_ring','fruit_loaf','ring_tower','log_cake'):
        if kind=='star_tower':
            # Star cross section tapers with height; creases remain visible on all sides.
            verts=[];ix=[]
            for j in range(13):
                y=-28+j*4.5;r=25-j*1.1
                for q in range(17):a=q*math.tau/16;rr=r*(1 if q%2==0 else .6);verts.append((rr*math.cos(a),y,rr*math.sin(a),math.cos(a),.2,math.sin(a)))
            for j in range(12):
                for q in range(16):a=j*17+q;b=a+17;ix.extend((a,b,a+1,a+1,b,b+1))
            add((np.array(verts,dtype='f4'),np.array(ix,dtype='u4')));tilt=False
        elif kind=='ring_tower':
            for j in range(12):ring((0,-29+j*4.5,0),24-j*1.6,2);ring((0,-27+j*4.5,0),24-j*1.6,.35,white)
            tilt=False
        elif kind=='dome_loaf':
            prof([(0,-28),(22,-28),(22,7),(20,18),(11,26),(0,28)])
            for q in range(20):a=q*math.tau/20;tube([(22*math.cos(a),-27,22*math.sin(a)),(22*math.cos(a),5,22*math.sin(a))],.4,brown)
            flakes(22,13,13,30,brown);tilt=False
        elif kind=='log_cake':
            add(lathe([(0,-27),(15,-27),(15,27),(0,27)],24),angle=math.pi/2)
            for q in range(15):a=q*math.tau/15;tube([(-26+j*3,15*math.cos(a)+math.sin(j)*.5,15*math.sin(a)) for j in range(18)],.6,brown)
            tube([(28,r*math.cos(a),r*math.sin(a)) for a in np.linspace(0,math.tau*2,80) for r in [a]],.8,white);tilt=False
        elif kind in ('crown_cake','oval_ring'):
            if kind=='oval_ring':tube([(29*math.cos(a),0,17*math.sin(a)) for a in np.linspace(0,math.tau,70)],7,color,True)
            else:
                for s in (-1,1):tube([((19+s*2*math.sin(6*a))*math.cos(a),s*2*math.cos(a*6),(19+s*2*math.sin(6*a))*math.sin(a)) for a in np.linspace(0,math.tau,90)],5,color,True)
            for q in range(8):a=q*math.tau/8;block(((29 if kind=='oval_ring' else 20)*math.cos(a),6,(17 if kind=='oval_ring' else 20)*math.sin(a)),(5,1,8),white if q%2 else red,a)
        elif kind=='fruit_loaf':
            block((0,-5,0),(35,25,44));ball((0,9,-6),(17,9,17));block((0,-3,23),(34,24,1),white)
            for j in range(25):a=j*2.4;r=math.sqrt(j/25);ball((14*r*math.cos(a),-3+10*r*math.sin(a),24),(1,1,1),brown)
        elif kind=='tall_iced':
            prof([(0,-29),(18,-29),(18,22),(15,28),(0,29)])
            ball((0,27,0),(19,3,19),white)
            for q in range(12):a=q*math.tau/12;tube([(17*math.cos(a),27,17*math.sin(a)),(18*math.cos(a),19-q%3*3,18*math.sin(a))],1,white)
            flakes(30,14,14,30,red);tilt=False
        elif kind=='pudding':
            prof([(0,-18),(25,-18),(24,-5),(18,14),(0,22)],t=brown);ball((0,20,0),(17,3,17),white)
            for q in range(7):a=q*math.tau/7;tube([(14*math.cos(a),21,14*math.sin(a)),(19*math.cos(a),8+q%3,19*math.sin(a))],1.8,white)
        else:
            prof([(0,-13),(25,-13),(25,4),(21,11),(0,13)])
            if kind=='bone_bread':
                for s in (-1,1):
                    tube([(-18,13,s*-18),(0,19,0),(18,13,s*18)],2,white)
                    for x in (-15,15):ball((x,16,s*x),(4,3,4),white)
                ball((0,23,0),(5,5,5))
            elif kind=='dove_bread':
                for s in (-1,1):ball((s*23,0,0),(12,8,16));ball((0,5,-25),(9,7,14));flakes(13,20,20,60,brown)
            elif kind=='marzipan_balls':
                prof([(0,13),(24,13),(24,15),(0,15)],t=white)
                for q in range(11):a=q*math.tau/11;ball((21*math.cos(a),19,21*math.sin(a)),(3.3,3.3,3.3),white)
            elif kind=='cross_bun':
                tube([(-21,9,0),(0,15,0),(21,9,0)],1.7,white);tube([(0,9,-21),(0,15,0),(0,9,21)],1.7,white)
            elif kind=='coin_cake':
                for q in range(12):a=q*math.tau/12;tube([(4*math.cos(a),13,4*math.sin(a)),(21*math.cos(a),10,21*math.sin(a))],.5,brown)
                ball((0,-3,25),(4,4,.8),gold)
    elif kind in ('spiral_fry','loop_flower','lattice_disk','bow_fritter','heart_cookie'):
        if kind=='spiral_fry':
            tube([(r*math.cos(t)+3*math.sin(t*3),math.sin(t*2),r*math.sin(t)) for t in np.linspace(0,math.tau*4,150) for r in [4+t*.8]],1.8)
        elif kind=='loop_flower':
            ring((0,0,0),9,2)
            for q in range(10):a=q*math.tau/10;ring((17*math.cos(a),0,17*math.sin(a)),6,1.7)
        elif kind=='lattice_disk':
            for r in (8,13,18,23,27):ring((0,0,0),r,.7)
            for q in range(36):a=q*math.tau/36;tube([(r*math.cos(a+.05*math.sin(r)),math.sin(r)*.5,r*math.sin(a+.05*math.sin(r))) for r in np.linspace(8,27,20)],.6)
        elif kind=='bow_fritter':
            for s in (-1,1):
                tube([(0,0,0),(s*10,2,-12),(s*24,0,-8),(s*25,-1,7),(s*12,-2,14),(0,0,0)],2.5)
            tube([(-5,-3,-6),(0,4,0),(5,-3,6)],3)
        else:
            # A real heart outline, filled with shrinking parallel contours.
            for scale in np.linspace(.04,1,16):
                tube([(scale*1.5*16*math.sin(t)**3,0,scale*(-1.4)*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0,math.tau,65)],.9,color,True)
            tube([(1.4*16*math.sin(t)**3,1.5,-1.3*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0,math.tau,65)],.7,white,True)
    elif kind in ('leaf_rice','folded_leaf','leaf_spindle','stacked_mochi'):
        if kind=='leaf_rice':
            ball((0,0,0),(18,11,26));blade((-20,-11,-3),-.7,16,46,green)
            for j in range(100):a=j*2.4;r=math.sqrt(j/100);ball((15*r*math.cos(a),9,22*r*math.sin(a)),(1,.8,1.5),white)
        elif kind=='folded_leaf':
            ball((0,2,0),(24,5,19),white);ball((0,8,-8),(24,4,11),white)
            for s in (-1,1):blade((s*4,-5,-20),s*.5,13,42,green)
            tube([(0,-5,-25),(0,5,25)],.6,brown)
        elif kind=='leaf_spindle':
            prof([(0,-33),(3,-28),(8,-10),(7,13),(2,30),(0,34)],t=green)
            for q in range(8):ring((0,-25+q*7,0),5+2*math.sin(q*.5),.55,white)
            tube([(0,30,0),(5,38,0),(9,35,0)],.6,white);tilt=False
        else:
            for y,r,h in ((-16,26,9),(1,19,7)):ball((0,y,0),(r,h,r),white)
            ball((0,17,0),(8,7,8),(.74,.31,.05));blade((0,22,0),-.8,3,10,green);tilt=False
    elif kind in ('seven_lamp','nine_lamp','wreath','orange_candle'):
        tilt=False
        if kind in ('seven_lamp','nine_lamp'):
            count=3 if kind=='seven_lamp' else 4;prof([(0,-32),(16,-32),(16,-29),(5,-26),(3,-25),(0,-25)])
            tube([(0,-28,0),(0,30 if kind=='nine_lamp' else 23,0)],1.7)
            for j in range(1,count+1):
                for s in (-1,1):tube([(0,-12+j*3,0),(s*j*6,-9+j*3,0),(s*j*7,5,0),(s*j*7,22,0)],1.4)
            for j in range(-count,count+1):
                y=30 if j==0 and kind=='nine_lamp' else 22;prof([(0,0),(3,0),(3,3),(0,3)],(j*7,y,0));flame((j*7,y+6,0))
        elif kind=='wreath':
            ring((0,-12,0),23,4,green)
            for q in range(28):a=q*math.tau/28;blade((23*math.cos(a),-12,23*math.sin(a)),a,2,8,green)
            for q in range(4):a=q*math.tau/4;prof([(0,0),(3,0),(3,24),(0,24)],(18*math.cos(a),-10,18*math.sin(a)),white);flame((18*math.cos(a),18,18*math.sin(a)))
        else:
            ball((0,-8,0),(22,22,22));ring((0,-8,0),22,2,red)
            prof([(0,0),(2,0),(2,24),(0,24)],(0,11,0),white);flame((0,39,0))
            for q in range(4):a=q*math.tau/4;tube([(0,0,0),(31*math.cos(a),5,31*math.sin(a))],.6,white);ball((31*math.cos(a),5,31*math.sin(a)),(3,3,3),red)
    elif kind in ('spinning_top','bamboo_cut','sacred_rope','sugar_skull','banana_float','sacred_thread','powder_pattern','leaf_garland','ceremonial_paddle','ritual_arrow','amulet','cord_knot','bamboo_rake'):
        tilt=False
        if kind=='spinning_top':
            block((0,2,0),(28,28,28));prof([(0,-30),(14,-12),(0,-12)]);tube([(0,16,0),(0,34,0)],2.3)
            for s in (-1,1):tube([(s*7,7,14.5),(s*7,-4,14.5),(s*3,-4,14.5)],.8,brown)
        elif kind=='bamboo_cut':
            for j in range(3):
                x=(j-1)*11;h=[20,35,27][j];mesh=lathe([(0,-29),(5,-29),(5,h),(4,h),(4,-24),(0,-24)],24);v,ii=mesh;v[:,1]+=np.where(v[:,1]>h-1,v[:,0]*.7,0);add((v,ii),(x,0,0),green)
                for y in range(-24,h,10):ring((x,y,0),5.2,.5,brown)
            prof([(0,-33),(22,-33),(22,-23),(0,-23)],t=brown)
            for j in range(6):blade((j*4-10,-23,-4),(j-2.5)*.4,1,24,green)
        elif kind=='sacred_rope':
            for s in (-1,1):tube([(x,9+1.6*math.sin(x*.7+s),s*1.6*math.cos(x*.7)) for x in np.linspace(-32,32,90)],2.3)
            for x in (-20,-7,7,20):zigzag(x,5,3,25)
        elif kind=='sugar_skull':
            ball((0,9,0),(22,23,13),white);block((0,-15,0),(27,17,19),white)
            for s in (-1,1):ball((s*9,10,12),(6,7,1.8),dark);ring((s*9,10,13),7,.8,color,'z')
            ball((0,0,13),(2,4,1),dark)
            for q in range(7):block((-12+q*4,-15,10),(2,7,1),brown)
        elif kind=='banana_float':
            ring((0,-15,0),22,4,green)
            for q in range(12):a=q*math.tau/12;blade((19*math.cos(a),-17,19*math.sin(a)),math.sin(a)*.3,4,24,green)
            prof([(0,-18),(18,-18),(18,-13),(0,-13)],t=brown)
            prof([(0,-13),(2,-13),(2,23),(0,23)],t=white);flame((0,28,0))
        elif kind=='sacred_thread':
            for s in (-1,1):
                for q in range(3):tube([(s*x,-3+1.3*math.sin(x*.7+q),q*.5) for x in np.linspace(9,36,60)],.55,red)
            prof([(0,-3),(10,-3),(12,0),(10,3),(0,3)],t=color)
            ring((0,0,4),8,.8,gold,'z');ball((0,0,5),(3,3,1),red)
        elif kind=='powder_pattern':
            for q in range(8):a=q*math.tau/8;ring((14*math.cos(a),0,14*math.sin(a)),12,.8,color if q%2 else red)
            for q in range(8):a=q*math.tau/8;tube([(0,1,0),(20*math.cos(a),1,20*math.sin(a))],1,white)
            tilt=True
        elif kind=='leaf_garland':
            tube([(-34,22,0),(0,13,0),(34,22,0)],1,brown)
            for j in range(9):x=(j-4)*7;y=13+abs(x)*.25;blade((x,y,0),math.pi+(j-4)*.05,3,23,green)
        elif kind=='ceremonial_paddle':
            block((0,-24,0),(8,24,3),brown);block((0,8,0),(27,39,4),brown)
            for q in range(6):blade((0,6,3),q*math.tau/6,4,17,color)
            ball((0,6,5),(4,4,2),gold)
        elif kind=='ritual_arrow':
            tube([(0,-37,0),(0,35,0)],.8,brown)
            for j in range(5):
                for s in (-1,1):blade((0,12+j*3,0),s*.7,2,11,white)
            zigzag(6,7,1,22)
        elif kind=='amulet':
            block((0,-7,0),(27,36,8));tube([(-13,12,4),(0,23,4),(13,12,4)],1.2,gold)
            tube([(-5,23,0),(-9,32,0),(0,38,0),(9,32,0),(5,23,0)],.7,gold)
            for q in range(3):block((0,1-q*7,4.5),(8,2,.5),gold)
        elif kind=='cord_knot':
            for q in range(5):
                a=q*.7
                tube([(-31,-12+q,0),(-12,8+q,a),(0,-4+q,3),(17,13+q,a),(23,2+q,0),(0,-13+q,-2),(-23,2+q,0),(-17,13+q,-a),(0,-4+q,-3),(12,8+q,-a),(31,-12+q,0)],.6,red if q%2 else gold)
        else:
            tube([(0,-37,0),(0,2,0)],2,brown)
            for j in range(11):x=(j-5)*5;tube([(0,-4,0),(x,9,0),(x,29-abs(j-5),5)],.8)
            tube([(-26,11,0),(0,6,0),(26,11,0)],1.2,brown);ball((0,6,5),(9,12,4),gold)
    else:raise KeyError(k)
    if tilt:
        m=rotation((1,0,0),.70)
        for i,((v,ix),t,me,ro) in enumerate(p):v=v.copy();v[:,:3]=v[:,:3]@m.T;v[:,3:]=v[:,3:]@m.T;p[i]=((v,ix),t,me,ro)
    return p

# Unsupported regional festivals deliberately have no broad surrogate event tag.
# In particular, Jewish and Eid food is not relabeled as East Asian Lunar New Year.
_EVENT_OVERRIDES={
    'challah':[], 'matzah':[], 'hamantaschen':[], 'rugelach':[], 'babka':[],
    'king_cake':[], 'rosca_de_reyes':[], 'maamoul':['crescent'], 'qatayef':['crescent'], 'kleicha':['crescent'],
    'pan_de_muerto':[], 'colomba_pasquale':[], 'simnel_cake':[], 'hot_cross_bun':[], 'kulich':[],
    'sakuramochi':[], 'paczki':[], 'krapfen':[], 'faworki':[],
    'ofrenda_sugar_skull':[], 'papel_picado':[], 'krathong':[], 'rakhri':[], 'kumade':[], 'parkin':[],
}
EVENT_KINDS=MappingProxyType({k:_EVENT_OVERRIDES.get(k,[event]) for k,n,c,kind,event,feature in _FESTIVE_DATA})
