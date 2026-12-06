"""Work-only b04 visual overlay. Frozen source and registry remain unchanged.

Per-subject material palettes; sedimentary structures use differing observation
cuts rather than uniformly extruded stacks. GPU appearance remains unreviewed.
"""
import math
from types import MappingProxyType
import numpy as np
import decade_nature_b04_46 as B

REVISION='46.b04.contrast.1'
# Order: dominant material, companion material, lit surface, deep recess.
# These are authored material/illumination choices, never hashes or random hue.
ICE_PALETTES=[
('138CA8','214B84','DCEBE6','142F4B'), # clear hanging ice, cool shade
('A7C9C4','637B9D','F3ECD9','253746'), # feathery dawn frost
('8B9EB6','36546C','DADACF','243C52'), # wind-compacted gray rime
('649D91','305F5B','C6DAD2','183D38'), # clear glazed brown twig
('A5C5D3','695844','E3E4CD','263D4F'), # dirty soil-lifted needles
('C9C0A4','635547','F2EAD5','3E434D'), # fine ivory hair on dead wood
('96B6B8','5A6A92','E1E1CF','253D55'), # brine-surface frost rosettes
('279DA8','1A4871','B3DAD0','102D4B'), # saline underwater tube
('7399A9','304E72','D6D7C7','1B374B'), # rolled cream pancake rims
('9AA6CA','41628F','DEDCE5','1C3551'), # suspended lavender spicules
('4B8A95','264C60','B4D1C5','143A4D'), # thin transparent gray-green ice
('7EAEAD','49678F','DDE7CE','213D58'), # alternating overlapping blue slabs
('518BA4','354C7A','DAE1D9','193552'), # angular pressure ridge
('8C9AB4','5D5B86','DDDCE5','27394D'), # violet evening hummock
('6FAD9E','295E6C','D0DCC2','193F46'), # green lake ice disc
('729FB9','4A577D','E0E0D8','203A53'), # shoreline shards
('6C91B2','2E4E7B','D5DEC9','172F4B'), # bubbles in dark blue lake ice
('A9C0B1','566E70','E6E5CD','2D4550'), # thawing candled ice
('337DA9','1E426D','BBD7D5','102B4B'), # deep crevasse blues
('83ADB4','496990','ECE9DC','1E3655'), # sunlit glacial seracs
('258A9B','254677','C5DBCB','0E2C44'), # water-eroded moulin
('9DB1BA','4B658C','E2DFD1','2B3C53'), # dirty banded glacier
('5C9A9A','364F64','CCD5BA','172F3C'), # sediment in green glacial surface
('89A9C3','3F5790','E2E2DF','182F50'), # blue-violet iceberg
('89BBA9','396D76','E0DDC8','1B4048'), # spring overflow icing
('6B9B9C','745341','B7CFC2','243D3C'), # earth-cored pingo
('507F91','765746','B9C6BA','203D48'), # exposed wedge ice in brown soil
('91AFA0','5D4D39','CDD2B4','2D413C'), # peat mound, pale frozen core
('A4BACA','5D709A','EEE6CF','2C405C'), # alpine sunlit penitentes
('C4CAB3','788C99','E9E5CE','35455B'), # wind polished snow under low sun
('C3B9CC','6A7796','EDE3D4','35445A'), # rolled snow, purple cavity shade
]
SED_PALETTES=[
('B94938','7A363B','E6B483','3A2531'), # red-bed sandstone
('B6B8AC','647774','E6DDC5','293D3D'), # gray-green trough sandstone
('D9B069','A34C39','F0DFC0','503B34'), # alternating tidal sands
('9F9B83','464951','DCD7BB','222D37'), # graded greywacke
('D7CFB2','343F49','EFE8CC','202B35'), # pale/dark annual couplets
('D1B490','3B4B54','E3D7BB','202F37'), # mud drapes in pale sand
('BBBC9A','53665F','EBE7CE','273C38'), # sand lenses in green mud
('A37A89','4C536A','E7D8C8','2B3449'), # purple gray wavy siltstone
('CF7950','873E30','E4B585','402A27'), # current ripples red sand
('D4C5A1','7D8E81','F0E7CD','3E4D4E'), # wave ripples pale carbonate sand
('8FAD9E','4B726D','D0D7BA','244648'), # interlaced tidal mud ripples
('A65437','653A33','D09961','342A2A'), # cracked rusty mud
('9A949E','494F63','D2CBD0','293649'), # submerged purple-gray mud
('AC8267','65514B','DCC1A1','3D302D'), # rain impressions wet clay
('ABBAB1','52796F','D9E2CF','284D45'), # pale green flute sole
('B3A5B8','625C7B','E0D8DB','34344B'), # grooved violet siltstone
('BBA66F','625D45','E0D3A7','36382F'), # dragged quartz clast in sand
('D1BE92','43515B','E6DEBD','26343F'), # pale loaded sand, dark mud
('AFBAB1','725567','DBDFCE','3F344A'), # flames of purple shale
('CDB9A0','63556B','ECE3CC','302B41'), # isolated cream sand pillows
('B77C53','414B4F','E4C199','25363B'), # crumpled fine turbidites
('8F9F86','563A40','D4D4B4','312B37'), # slump green sediment/red clay
('CCB79C','7C716F','E5D8BF','3E4249'), # dish carbonate-rich sandstone
('9C8B72','434F51','D4C7A4','243538'), # bleached water escape column
('B2A57D','738D83','E2D2A2','364A47'), # sand boil with damp green rim
('9D8D7D','4B5D62','D5D1BA','273E43'), # dark slate and pale quartz pebbles
('A56B52','536A6A','D6B58C','2D4143'), # torn shale chips in red sand
('E2D8B9','9A8B70','F3ECD8','544C3C'), # white calcitic ooids
('75967A','A47B50','D5CE9D','314A40'), # microbial dark green carbonate
('C9C2AD','55505D','E5E0CB','2B2B37'), # gray limestone dissolution seam
('D5BEA0','A64A31','F0DCC0','64372F'), # iron oxide diffusion bands
]
HOME_PALETTES=[
('91A354','544B2F','D9C892','25382B'),('BBA55C','69604A','E6D7A8','393B30'),
('CEC8AD','6C755F','ECE9CD','394A3B'),('B5AA76','6F5B3F','DBD0A7','3C402E'),
('BB4F35','784335','E9A16C','492E2D'),('D8B7A0','7C6A5C','EFE1C4','3A3F3D'),
('C6CFC0','5D6871','ECEFE0','293C48'),('7D9C78','5E5344','CFD4B4','30463C'),
('818658','485E4D','C4B386','263D3C'),('B7A8A0','6D6B70','DEDBCA','46424B'),
('8D7653','526B45','C4B780','2F4232'),('8C8C5A','5C583C','C3C29A','2B3D36'),
('A38862','51534A','D7C7A0','283B33'),('D2B397','8B6650','EDDBC0','44382E'),
('929180','5D594B','C9C4A3','2C3E3A'),('879F7B','665747','C8C09C','2D4441'),
('A99C7A','6A6859','D2C6A6','393F36'),('AA7962','5E5345','D6B895','343A32'),
('B0583C','765945','D39A70','49312E'),('8D9072','5A6C52','CFD4AE','344A39'),
('D9AF3D','805728','F0D58A','4A371F'),('9C9D95','545F65','DFDDD0','303C45'),
('B0ADA5','666C73','E4DFD2','39424D'),('C1AA8E','756B60','E0D3BC','47423C'),
('9B5C42','5E4A43','D4A177','3B3030'),('8D876D','655547','C7BEA0','2F3E34'),
('A0D8D1','526F7A','E1F0E0','253D4A'),('C0CBC6','5C7181','F0EDDC','2B4051'),
('B7D6BD','685949','E1EBD6','34453F'),('9B9D8C','4F666C','DBD2B5','2E4147'),
('CAB88D','8F9A76','E7D9B2','3D5146'),
]
WEATHER_PALETTES=[
('E94542','396FA9','E4E6D0','152B43'),('E0AD46','667FAD','E0E7DA','1D3653'),
('DC793D','79527D','ECC482','293748'),('8D5CB7','3E6995','DDD8D5','172F46'),
('EBAD47','5A6CB5','E8DDAF','25364B'),('4EC8E8','306DAA','D8F2ED','15344D'),
('C5455E','713D92','EAA36B','273050'),('3A8CE0','5363AD','9FDCDC','1D3250'),
('D65378','714A9A','ECAFA0','23364E'),('45B5CE','6453B1','D6E6D3','263A4D'),
('57B392','7051A0','D1D5BC','163F43'),('E9AE5C','5B6485','F0D9A4','25374D'),
('61C48B','657BA4','DDE1B5','1A3D4E'),('CC8D6E','5F7397','E1CAB5','354153'),
('B3D1D1','63889F','EDF0DD','243E51'),('CB7E96','5F709C','E3B8BD','303A5E'),
('6781AB','3A526F','C2D0D4','213447'),('579FAF','386B97','D8E2D7','203D4F'),
('CB9B65','92654E','E1CC9D','543D34'),('668EAD','37547F','C6D8D2','1A344A'),
('A58C67','5D7187','D7C49D','334453'),('6A7F9B','425373','C0D1D5','25344C'),
('B9889E','7B5D97','DBB9A8','3D3B5A'),('9DAFB8','566D99','E4DFCE','293B53'),
('92BBC6','4C709E','DDE2D5','273D56'),('ACBFC5','6579A0','E4E5D7','30465D'),
('7393B6','456085','CEDCD4','263D52'),('A9C5C2','7285B4','EEE9D6','2D455E'),
('A3C1C7','5A89B6','EBE9D4','304A62'),('539BB1','397598','D2E5DD','274455'),
('A8BACA','6C7C9D','E7E4D6','30415A'),
]
PALETTES={}
for (_,rows,_),palettes in zip(B.TABLES,[WEATHER_PALETTES,ICE_PALETTES,SED_PALETTES,HOME_PALETTES]):
    if len(rows)!=len(palettes):raise ValueError('Unspecified per-key palette')
    PALETTES.update({r[0]:tuple('#'+h for h in pal) for r,pal in zip(rows,palettes)})
COLORS=MappingProxyType({k:p[0] for k,p in PALETTES.items()})

def materials(key,parts):
    fam,_=B.RECIPES[key];p,q,l,d=map(B.rgb,PALETTES[key])
    # Explicit roles preserve real water, organic matter, clay, ice and cavities.
    roles={B.SAND:p,B.BROWN:q,B.GOLD:l,B.ORANGE:p,B.RED:q,B.DARK:d}
    if fam=='ice':roles.update({B.CYAN:p,B.BLUE:q,B.WHITE:l,B.SNOW:l,B.NAVY:d,B.GREEN:B.rgb('#637C4D'),B.BROWN:B.rgb('#665144'),B.ORANGE:B.rgb('#B27D5D')})
    elif fam=='sediment':roles.update({B.GREEN:p,B.WHITE:l,B.NAVY:d,B.BLUE:B.rgb('#739798'),B.CYAN:B.rgb('#9BB5AF')})
    elif fam=='architecture':roles.update({B.WHITE:l,B.GREEN:B.rgb('#587B4B'),B.NAVY:B.rgb('#23474E'),B.BLUE:B.rgb('#37718F'),B.CYAN:B.rgb('#DADDC2')})
    else:roles.update({B.CYAN:p,B.BLUE:q,B.WHITE:l,B.NAVY:d,B.PURPLE:B.rgb('#8C5C9C')})
    return [(mesh,roles.get(tuple(t),tuple(t)),metal,rough) for mesh,t,metal,rough in parts]

def normalize(parts):
    xyz=np.concatenate([m[0][:,:3] for m,*_ in parts]);lo=xyz.min(0);hi=xyz.max(0);scale=62/max(hi-lo)
    out=[]
    for (v,ix),c,m,r in parts:
        v=v.copy();v[:,:3]=(v[:,:3]-(lo+hi)*.5)*scale;out.append(((v,ix),c,m,r))
    return out

def poly(s,pts,c,thick=2):s.fin(pts,thick,c)
def stone_base(s,c=B.BROWN):
    poly(s,[(-27,-21,0),(-23,-27,0),(13,-27,0),(28,-17,0),(26,-13,0),(-19,-15,0)],c,11)

SEDIMENT_FORMS={'planar','trough','herringbone','graded','varves','flaser','lenses','wavy','current','wave','interference','convolute','slump','dish','escape','stylolite','ripup','imbrication'}
ICE_FORMS={'ridge','shove','candle','penitentes','brinicle','flower','moulin','bubbles','wedge','roller'}
WEATHER_FORMS={'venus','elves','elmo','gust'}

def sediment(s,f):
    if f=='planar':
        # Two intersecting broken sandstone faces expose truncation of foresets.
        for j in range(9):
            y=-24+j*5.2
            poly(s,[(-27,y,4),(4,y+11,4),(4,y+7,4),(-27,y-4,4)],B.RED if j%3 else B.SAND,7)
            poly(s,[(4,y+11,4),(27,y+2,-13),(27,y-2,-13),(4,y+7,4)],B.BROWN if j%2 else B.SAND,1)
        poly(s,[(-29,22,3),(4,27,4),(28,13,-13),(7,12,-14)],B.SAND,1)
    elif f=='trough':
        # Open spoon-shaped scour, oblique 3D nested concave laminae.
        for j in range(9):
            h=-22+j*4.9;r=25-j*.9
            pts=[(r*math.cos(a),h+9*math.sin(a)**2,16*math.sin(a)) for a in np.linspace(.12,math.pi*1.94,86)]
            s.rod(pts,1.2,B.WHITE if j%3==0 else B.BLUE)
        B.tilt(s,.40)
    elif f=='herringbone':
        # Upright tidal slab broken diagonally, opposing sets of foresets.
        stone_base(s,B.BROWN)
        for j in range(4):
            y=-16+j*11
            for x in range(-22,23,7):
                xx=x+(7 if j%2 else -7);s.rod([(x,y,12),(xx,y+8,12)],1.25,B.RED if j%2 else B.SAND)
            s.rod([(-25,y,12),(24-j*3,y,12)],.8,B.WHITE)
        for z in [-2,5]:s.rod([(-25,-17,z),(-25,27,z)],1,B.BROWN)
    elif f=='graded':
        # Single tilted sediment core with coarse basal clasts to fine cap.
        for j in range(16):
            y=-27+j*3.5;r=3.8-j*.19
            for a in np.linspace(0,math.tau,8+j,endpoint=False):
                rr=10 if j<12 else 9;s.ell((rr*math.cos(a),y,rr*math.sin(a)),(r,r*.8,r),B.DARK if j%4==0 else B.SAND)
        for j in range(4):B.loop(s,(0,17+j*3,0),11,11,.8,B.BROWN,plane='xz')
        # lean of a recovered core; no extra display stand.
        for (v,ix),*rest in s.parts:
            v[:,0]+=v[:,1]*.18
    elif f=='varves':
        # A split fan of annual laminae retains a black shale fold behind it.
        for j in range(25):
            y=-23+j*1.8;right=15+6*math.sin(j*.17)
            poly(s,[(-22,y,0),(right,y+4,0),(right+2,y+5.4,0),(-22,y+1.3,0)],B.SAND if j%2 else B.DARK,7)
        for j in range(9):s.rod([(14,-19+j*4,10),(23,-16+j*4,10),(28,-9+j*4,7)],.7,B.WHITE if j%2 else B.BROWN)
    elif f=='flaser':
        # A close tidal sand-ripple cross section with thin discontinuous mud caps.
        for j in range(4):
            y=-22+j*12
            poly(s,[(-27,y,0),(-17,y+8,0),(-2,y+3,0),(10,y+10,0),(26,y+2,0),(27,y-2,0),(-27,y-3,0)],B.SAND,11)
            for x,xx in [(-20,-9),(3,16)]:s.rod([(x,y+6,12),(x+5,y+5,12),(xx,y+4,12)],.9,B.DARK)
        B.tilt(s,-.12)
    elif f=='lenses':
        # One torn dark mudstone flake containing just two isolated pale lenses.
        poly(s,[(-27,-17,0),(-21,23,0),(0,28,0),(28,12,0),(22,-23,0),(-10,-27,0)],B.BROWN,6)
        s.ell((-10,9,7),(13,3.6,1.5),B.SAND,angle=.25)
        s.ell((11,-12,7),(9,2.6,1.5),B.WHITE,angle=.25)
        for x,y in [(-20,-15),(15,15),(-2,22)]:s.rod([(x,y,7),(x+6,y+2,7)],.45,B.DARK)
    elif f=='wavy':
        # Broken curled flagstone, three waves continuing over the top edge.
        for j in range(12):
            s.rod([(x,-22+j*4+3*math.sin(x*.23),5+3*math.cos(x*.08)) for x in np.linspace(-27,27,65)],1.15,B.SAND if j%2 else B.BROWN)
        for j in range(5):s.rod([(x,24+3*math.sin(x*.23),5-j*3) for x in np.linspace(-27,27,55)],.7,B.WHITE if j%2 else B.BROWN)
        B.tilt(s,.20)
    elif f=='current':
        # Five asymmetrical dune cross sections seen along the flow direction.
        for j in range(5):
            x=-26+j*11
            poly(s,[(x,-8,-16),(x+8,5,-16),(x+10,-8,-16)],B.SAND,2)
            for z in [-10,0,10,18]:s.rod([(x,-8,z),(x+8,5,z),(x+10,-8,z)],.65,B.ORANGE)
            poly(s,[(x,-8,-16),(x+8,5,-16),(x+8,5,18),(x,-8,18)],B.SAND,1)
        B.tilt(s,.45)
    elif f=='wave':
        # Eroded oval beach slab with symmetrical wave crests, oblique axis.
        def fn(u,v):
            a=(u-.5)*math.pi;r=4+21*math.cos(a);z=-21+42*u;x=(-1+2*v)*r
            return (x,3.8*math.sin(z*.66),z)
        B.surface(s,fn,65,31,B.WHITE);B.tilt(s,.8)
        for z in [-14,-5,4,13]:s.rod([(-15,4*math.sin(z*.66)+.3,z),(15,4*math.sin(z*.66)+.3,z)],.4,B.BLUE)
    elif f=='interference':
        # Two crossing crest directions meet in a diamond tidal fragment.
        def fn(u,v):
            x=-25+50*u;z=(-1+2*v)*(26-abs(x)*.65)
            return x,2.8*math.sin((x+z)*.5)+2.8*math.sin((x-z)*.5),z
        B.surface(s,fn,57,51,B.GREEN);B.tilt(s,.75)
    elif f=='convolute':
        # Isolated mushroom-shaped overturned fold, sliced through a small core.
        for j in range(9):
            r=4+j*1.7
            pts=[(r*math.cos(a),6+r*.8*math.sin(a),0) for a in np.linspace(-.2,math.pi*1.27,70)]
            pts.extend([(-r*.6,-14,1),(-r*.35,-27,2)])
            s.rod(pts,.95,B.BROWN if j%2 else B.SAND)
        for j in range(4):s.rod([(-17,-25+j*3,0),(16,-25+j*3,0)],.6,B.WHITE)
    elif f=='slump':
        # Entire detached slump package curls into a sideways recumbent roll.
        for j in range(10):
            r=9+j*1.45
            pts=[(r*math.cos(a)+4,r*.7*math.sin(a)-1,5*math.sin(a*.5)) for a in np.linspace(-math.pi*.7,math.pi*1.1,100)]
            pts.insert(0,(-29,-24+j*1.8,0));s.rod(pts,.85,B.GREEN if j%2 else B.RED)
        poly(s,[(-29,-25,0),(-28,-30,0),(21,-26,0),(19,-22,0)],B.BROWN,9)
    elif f=='dish':
        # Triangular fresh fracture showing discontinuous nested dish pockets.
        for j in range(5):
            y=-25+j*11;w=26-j*3.8
            for off in [-w*.4,w*.4]:s.rod([(off-w*.55,y+5,0),(off,y,1),(off+w*.55,y+5,0)],1.4,B.SAND)
        for j in range(3):s.rod([(-20+j*14,-27,0),(-15+j*12,-13,0)],.5,B.BROWN)
    elif f=='escape':
        # One bleached conduit fans into several fingers through a dark core.
        for j in range(11):
            y=-26+j*5
            s.rod([(-17,y,0),(-3,y+1,0),(17,y+2,0)],1.4,B.BROWN if j%2 else B.SAND)
        s.rod([(-3,-28,3),(-1,-10,3),(1,8,3),(0,26,3)],3,B.WHITE)
        for x,y in [(-11,18),(12,25),(-12,2)]:s.rod([(0,y-12,3),(x,y,3)],1.4,B.WHITE)
    elif f=='stylolite':
        # A single limestone hand specimen retains the irregular pressure seam.
        poly(s,[(-27,-20,0),(-25,17,0),(-9,27,0),(25,19,0),(29,-15,0),(8,-26,0)],B.WHITE,9)
        s.rod([(-26+j,math.sin(j*.7)*2+math.sin(j*2.4)*1.7,10) for j in range(54)],.75,B.DARK)
        for j in range(7):s.rod([(-20+j*7,0,10),(-19+j*7,5+(j%3)*2,10)],.55,B.BROWN)
        s.rod([(25,0,9),(25,-1,-8)],.6,B.DARK)
    elif f=='ripup':
        poly(s,[(-27,-20,0),(-20,4,0),(22,10,0),(28,-18,0),(10,-27,0)],B.ORANGE,9)
        for x,y,a in [(-15,-10,.7),(3,-2,-.6),(15,-13,.2),(-9,9,-.3)]:
            poly(s,[(x-7,y-1,11),(x-2,y+4,11),(x+8,y+1,11),(x+3,y-3,11)],B.BROWN,1)
        s.rod([(-27,-22,10),(27,-19,10)],.7,B.SAND)
    elif f=='imbrication':
        # Side-on bank exposes overlapping inclined flat pebbles in one channel.
        for j in range(9):
            x=-28+j*6.5;s.ell((x,-8+j*.7,0),(8,2.2,10),B.DARK if j%3 else B.WHITE,angle=.65)
            s.rod([(x-4,-11+j*.7,8),(x+4,-5+j*.7,8)],.45,B.SAND)
        for z in [-8,8]:s.rod([(-30,-18,z),(27,-13,z)],1,B.BROWN)
    else:raise KeyError(f)

def ice(s,f):
    if f=='ridge':
        for x,y,z,h,a in [(-23,-14,0,19,-.6),(-10,-5,-4,27,.3),(4,-2,0,35,-.2),(16,-11,2,25,.6),(26,-18,0,12,-.4)]:
            poly(s,[(x-6,y,z),(x-4,y+h,z),(x+1,y+h+3,z),(x+7,y+2,z)],B.WHITE if x<0 else B.CYAN,3)
            s.rod([(x-2,y+3,z+4),(x-1,y+h-2,z+4)],.5,B.BLUE)
        B.tilt(s,.12)
    elif f=='shove':
        # Wide inclined lake-ice fan and one thick foreground broken sheet.
        for j in range(11):
            a=-.7+j*.12;x=-21+j*4
            poly(s,[(x-7,-22,-6),(x+13,1+j%3*5,-9),(x+21,5+j%3*5,-7),(x+3,-22,0)],B.WHITE if j%3 else B.CYAN,1.2)
        poly(s,[(-29,-24,9),(-10,-7,9),(17,-11,9),(27,-25,9)],B.CYAN,2)
    elif f=='candle':
        # One thawed ice chunk separates into a comb of unequal prism columns.
        for j in range(13):
            x=-20+j*3.4;h=23+(j*7)%27
            s.cone((x,-25,0),2.1,h,B.WHITE if j%3 else B.CYAN,5,angle=(j-6)*.015)
        for j in range(5):s.ell((-16+j*8,-25,8),(3,1.2,3),B.BLUE)
    elif f=='penitentes':
        # Three dominant eroded snow blades with narrow troughs, not 21 cones.
        for x,h,w in [(-19,27,7),(0,55,11),(21,37,8)]:
            poly(s,[(x-w,-26,0),(x-2,-26+h,0),(x+1,-24+h,0),(x+w,-26,0)],B.WHITE,4)
            poly(s,[(x,-24+h,4),(x+w,-26,4),(x+3,-26,7)],B.BLUE,1)
        s.rod([(-28,-26,8),(28,-26,8)],1.3,B.CYAN)
    elif f=='brinicle':
        # Cutaway reveals a hollow saline tube and flared lower frozen footprint.
        for j in range(23):
            a=.25+j*math.tau/26
            s.rod([(6*math.cos(a),25,6*math.sin(a)),(5*math.cos(a)+3,0,5*math.sin(a)),(4*math.cos(a)+6,-23,4*math.sin(a))],.75,B.WHITE if j%3 else B.CYAN)
        for y,r,x in [(25,6,0),(0,5,3),(-23,4,6)]:B.loop(s,(x,y,0),r,r,.8,B.BLUE,plane='xz',start=.25,end=math.tau-.25)
        for j in range(8):
            a=j*math.tau/8;s.rod([(6,-24,0),(6+19*math.cos(a),-26,13*math.sin(a))],1,B.CYAN)
        poly(s,[(-26,25,-8),(25,25,-8),(25,25,8),(-26,25,8)],B.WHITE,1.2)
        B.tilt(s,.18)
    elif f=='flower':
        # A single enlarged low rosette grows radially out of saline surface ice.
        for j in range(13):
            a=j*math.tau/13;end=np.array((23*math.cos(a),10+3*math.sin(j),17*math.sin(a)))
            s.rod([(0,-13,0),tuple(end)],.9,B.CYAN)
            for k in range(1,5):
                p=np.array((0,-13,0))+(end-np.array((0,-13,0)))*k/5
                q=np.array((-math.sin(a)*5,5,math.cos(a)*4))
                s.rod([tuple(p-q),tuple(p),tuple(p+q)],.5,B.WHITE)
        B.loop(s,(0,-15,0),12,9,.7,B.BLUE,plane='xz');B.tilt(s,.20)
    elif f=='moulin':
        # Asymmetric translucent broken rim surrounds a dark glacial shaft.
        for j in range(13):
            a=j*math.tau/13;x=19*math.cos(a);z=15*math.sin(a)
            s.rod([(x,10+3*math.sin(j),z),(x*.58,-26,z*.58)],2,B.CYAN if j%3 else B.WHITE)
        B.loop(s,(0,11,0),20,15,2,B.WHITE,plane='xz',start=.3,end=math.tau-.1)
        s.rod([(-29,19,-5),(-20,17,-3),(-8,9,0),(-5,-22,2)],2,B.BLUE);B.tilt(s,.58)
    elif f=='bubbles':
        # A hand specimen has one major bubble ladder and a few tiny satellites.
        for j in range(9):s.ell((0,-25+j*5.8,3),(5.8-j*.3,1.3,4.8-j*.2),B.WHITE)
        for j in range(12):s.ell((-15+(j*7)%31,-22+(j*11)%46,-1),(1.1,1.2,.9),B.CYAN)
        for x in [-22,22]:s.rod([(x,-28,-6),(x,28,-6)],1.3,B.BLUE)
        s.rod([(-22,-28,-6),(22,-28,-6),(22,28,-6),(-22,28,-6)],.7,B.CYAN)
    elif f=='wedge':
        # Deep V of clear wedge ice splits a single soil cutaway polygon.
        poly(s,[(-29,23,0),(-7,23,0),(0,-28,0),(-26,-25,0)],B.BROWN,10)
        poly(s,[(7,23,0),(29,20,0),(25,-25,0),(0,-28,0)],B.BROWN,10)
        poly(s,[(-7,23,11),(7,23,11),(0,-27,11)],B.CYAN,2)
        for x in [-4,-1,3]:s.rod([(x,21,14),(x*.1,-18,14)],.5,B.WHITE)
        s.rod([(-29,24,0),(-7,24,0),(0,21,0),(7,24,0),(29,21,0)],1.2,B.GREEN)
    elif f=='roller':
        # Thick hollow roll: broad sheet arcs replace three disconnected spirals.
        for j in range(5):
            r=7+j*2.8
            for z in np.linspace(-10,10,12):B.loop(s,(0,0,z),r,r,1,B.WHITE if j%2 else B.CYAN,start=.1+j*.11,end=math.tau-.22)
        poly(s,[(-29,-21,-10),(5,-21,-10),(5,-21,10),(-29,-21,10)],B.WHITE,1.4)
    else:raise KeyError(f)

def weather(s,f):
    if f=='venus':
        # Front-facing curved earth shadow and rose belt, rather than edge-on strips.
        for j,c in enumerate([B.rgb('#344C77'),B.rgb('#677FB0'),B.rgb('#BD7A9E'),B.rgb('#DCA1AF'),B.rgb('#CEB8BE')]):
            pts=[(-30,-20+j*6,0)]
            pts.extend((x,-20+j*6+8*math.sin((x+30)*math.pi/60),0) for x in np.linspace(-30,30,30))
            pts.extend((x,-15+j*6+8*math.sin((x+30)*math.pi/60),0) for x in np.linspace(30,-30,30))
            poly(s,pts,c,1.5)
    elif f=='elves':
        for j,c in enumerate([B.rgb('#D15C91'),B.rgb('#E68E9C'),B.rgb('#7758AB')]):
            B.loop(s,(0,18+j,0),29-j*1.4,14-j*.5,1.25,c,plane='xz')
        s.rod([(0,-28,0),(-5,-13,0),(1,-5,0),(-2,5,0)],1.1,B.CYAN)
        s.ell((0,-27,0),(10,2,5),B.NAVY);B.tilt(s,.4)
    elif f=='elmo':
        for x,h in [(-21,-1),(0,12),(21,2)]:
            s.rod([(x,-26,0),(x,h,0)],1.1,B.WHITE)
            for j in range(7):
                s.rod([(x,h,0),(x+(j-3)*1.5,h+6,0),(x+(j-3)*2.1,h+12-abs(j-3),0)],.85,B.CYAN if j%2 else B.PURPLE)
            s.ell((x,h+1,0),(2,3,2),B.WHITE)
        s.rod([(-28,-26,0),(28,-26,0)],1.1,B.BLUE)
    elif f=='gust':
        # A wide rolling wall with a curled upper lip, not one thin elbow line.
        for j in range(16):
            z=-14+j*1.8;s.rod([(-28,-20,z),(-18,-9,z),(-13,6,z),(-3,14,z),(10,14,z),(18,7,z),(16,1,z)],1.25,B.SAND if j%3 else B.WHITE)
        for x in [-23,-8,7,22]:s.rod([(x,-24,17),(x+6,-23,17)],.8,B.ORANGE)
    else:raise KeyError(f)

def geometry(spec,color,base_parts=None):
    if spec.key not in COLORS:return base_parts
    family,feature=B.RECIPES[spec.key]
    if (family=='sediment' and feature in SEDIMENT_FORMS) or (family=='ice' and feature in ICE_FORMS) or (family=='atmosphere' and feature in WEATHER_FORMS):
        s=B.S(color)
        {'sediment':sediment,'ice':ice,'atmosphere':weather}[family](s,feature)
        return normalize(materials(spec.key,s.parts))
    parts=B.geometry(spec,color) if base_parts is None else base_parts
    return materials(spec.key,parts)
