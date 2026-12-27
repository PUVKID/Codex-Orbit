# Full comparison

[Index](README.md) · [Previous](part-026.md) · [Next](part-028.md)

```diff
+('gibbon','긴팔원숭이',12,25,1,2,'gibbon'),('baboon','개코원숭이',18,10,2,2,'baboon'),
+('lemur','여우원숭이',13,9,2,4,'ringtail'),('squirrel','다람쥐',12,5,2,3,'squirrel'),
+('rabbit','토끼',14,6,1,12,'rabbit'),('fennec','사막여우',17,7,3,10,'fennec'),
+('wolf','늑대',24,12,4,5,'wolf'),('fox','붉은여우',19,9,3,6,'fox'),
+('lion','사자',25,12,4,3,'lion'),('tiger','호랑이',26,10,3,3,'tiger'),
+('cheetah','치타',24,15,3,3,'cheetah'),('snow_leopard','눈표범',22,9,3,3,'leopard'),
+('bear','불곰',25,10,2,3,'bear'),('polar_bear','북극곰',27,12,7,2,'polar'),
+('panda','대왕판다',20,8,1,4,'panda'),('raccoon','라쿤',17,5,2,3,'raccoon'),
+('badger','오소리',21,4,1,2,'badger'),('skunk','스컹크',17,5,2,2,'skunk'),
+('meerkat','미어캣',10,8,6,2,'meerkat'),('hyena','하이에나',22,11,4,4,'hyena'),
+]
+
+# wing span, neck, beak length, leg length and distinctive silhouette
+BIRDS = [
+('eagle','검독수리',25,3,5,7,'raptor'),('owl','수리부엉이',17,1,2,4,'owl'),
+('falcon','매',20,2,3,5,'falcon'),('vulture','대머리수리',27,10,5,6,'vulture'),
+('albatross','앨버트로스',38,4,7,4,'albatross'),('pelican','펠리컨',25,11,15,5,'pouch'),
+('flamingo','홍학',15,23,6,27,'flamingo'),('heron','왜가리',19,20,11,21,'heron'),
+('crane','두루미',24,17,7,23,'crane'),('stork','황새',24,15,10,20,'stork'),
+('ibis','따오기',18,10,12,14,'ibis'),('spoonbill','저어새',19,11,12,14,'spoon'),
+('swan','백조',23,23,5,4,'swan'),('goose','기러기',21,12,4,5,'goose'),
+('duck','청둥오리',16,4,6,3,'duck'),('mandarin_duck','원앙',15,3,4,3,'sail'),
+('puffin','퍼핀',13,2,7,3,'puffin'),('penguin','황제펭귄',10,2,4,2,'penguin'),
+('ostrich','타조',13,22,4,23,'ostrich'),('emu','에뮤',8,19,3,21,'emu'),
+('cassowary','화식조',7,13,4,18,'casque'),('kiwi_bird','키위새',3,2,13,5,'kiwi'),
+('peacock','공작',16,9,3,8,'peacock'),('turkey','칠면조',17,6,3,7,'turkey'),
+('pheasant','꿩',16,4,3,7,'pheasant'),('rooster','수탉',14,4,3,7,'comb'),
+('quail','메추라기',10,1,2,3,'quail'),('woodpecker','딱따구리',13,3,7,5,'woodpecker'),
+('toucan','큰부리새',14,2,16,4,'toucan'),('hornbill','코뿔새',19,4,14,5,'hornbill'),
+('parrot','금강앵무',20,3,5,5,'parrot'),('cockatoo','유황앵무',17,3,4,5,'crest'),
+('hummingbird','벌새',16,1,12,1,'hover'),('kingfisher','물총새',13,1,10,2,'kingfisher'),
+('hoopoe','후투티',14,3,9,5,'hoopoe'),('swallow','제비',22,1,2,2,'forktail'),
+('magpie','까치',16,2,4,5,'magpie'),('raven','큰까마귀',22,3,6,6,'raven'),
+('pigeon','비둘기',15,3,2,4,'pigeon'),('robin','울새',11,1,2,3,'robin'),
+('golden_pheasant','금계',14,3,3,6,'cape'),('secretary_bird','뱀잡이수리',20,11,4,24,'secretary'),
+]
+
+# length, body height, snout, tail outline, diagnostic anatomy
+FISH = [
+('shark','백상아리',36,9,6,12,'shark'),('hammerhead','귀상어',33,7,4,11,'hammer'),
+('sawfish','톱가오리',28,4,20,10,'saw'),('manta','만타가오리',20,3,3,5,'manta'),
+('stingray','노랑가오리',17,3,3,4,'ray'),('swordfish','황새치',31,7,22,12,'sword'),
+('marlin','청새치',31,7,17,13,'sail'),('tuna','참다랑어',30,11,3,14,'tuna'),
+('salmon','연어',29,9,3,10,'salmon'),('trout','무지개송어',26,8,3,9,'trout'),
+('pike','강꼬치고기',34,5,8,9,'pike'),('catfish','메기',29,8,5,9,'whisker'),
+('carp','잉어',25,12,3,10,'carp'),('goldfish','금붕어',15,12,2,18,'goldfish'),
+('angelfish','엔젤피시',15,22,3,9,'angel'),('discus','디스커스',14,19,2,7,'discus'),
+('betta','베타',16,9,2,20,'betta'),('seahorse','해마',10,17,7,3,'horse'),
+('pipefish','실고기',36,2,8,3,'pipe'),('eel','뱀장어',42,3,3,3,'eel'),
+('moray','곰치',36,6,6,4,'moray'),('pufferfish','복어',16,16,3,5,'puffer'),
+('porcupinefish','가시복',18,17,3,5,'spiky'),('sunfish','개복치',18,23,2,2,'sun'),
+('lionfish','쏠배감펭',18,12,3,9,'lionfish'),('anglerfish','아귀',20,17,8,7,'lure'),
+('flyingfish','날치',23,5,3,8,'fly'),('flatfish','넙치',24,3,3,9,'flat'),
+('triggerfish','쥐치',18,17,6,8,'trigger'),('parrotfish','파랑비늘돔',23,13,6,9,'beak'),
+('clownfish','흰동가리',18,12,2,7,'clown'),('sturgeon','철갑상어',33,6,8,12,'scute'),
+('oarfish','산갈치',46,3,2,2,'ribbon'),('coelacanth','실러캔스',27,11,4,10,'lobes'),
+]
+
+# body length, wing size, leg radius, structural feature
+BUGS = [
+('stag_beetle','사슴벌레',20,8,10,'mandible'),('rhinoceros_beetle','장수풍뎅이',19,9,9,'horn'),
+('ladybird','무당벌레',13,11,6,'ladybird'),('weevil','바구미',15,8,7,'rostrum'),
+('longhorn_beetle','하늘소',20,7,10,'antenna'),('firefly','반딧불이',18,6,8,'lamp'),
+('scarab','쇠똥구리',15,10,9,'scarab'),('jewel_beetle','비단벌레',21,6,7,'jewel'),
+('butterfly','호랑나비',18,21,5,'swallowtail'),('moth','누에나방',17,19,5,'moth'),
+('dragonfly','잠자리',32,24,7,'dragonfly'),('damselfly','실잠자리',35,16,5,'damselfly'),
+('bee','꿀벌',18,12,7,'bee'),('bumblebee','뒤영벌',17,12,8,'bumble'),
+('wasp','말벌',24,14,9,'wasp'),('ant','개미',23,0,12,'ant'),
+('mantis','사마귀',30,10,15,'mantis'),('grasshopper','메뚜기',26,9,18,'hopper'),
+('cricket','귀뚜라미',23,7,16,'cricket'),('cicada','매미',23,18,8,'cicada'),
+('stick_insect','대벌레',39,0,17,'stick'),('leaf_insect','나뭇잎벌레',25,16,13,'leaf'),
+('earwig','집게벌레',24,5,9,'forceps'),('silverfish','좀벌레',22,0,6,'silverfish'),
+('water_strider','소금쟁이',20,0,26,'strider'),('flea','벼룩',14,0,15,'flea'),
+('centipede','지네',40,0,7,'centipede'),('millipede','노래기',36,0,4,'millipede'),
+('scorpion','전갈',23,0,12,'scorpion'),('spider','왕거미',16,0,19,'spider'),
+('tarantula','타란툴라',21,0,21,'tarantula'),('tick','진드기',15,0,8,'tick'),
+]
+
+REPTILES = [
+('crocodile','악어',35,5,5,'croc'),('alligator','앨리게이터',32,6,8,'gator'),
+('chameleon','카멜레온',21,9,4,'chameleon'),('iguana','이구아나',28,7,6,'iguana'),
+('gecko','도마뱀붙이',21,5,5,'gecko'),('komodo','코모도왕도마뱀',32,7,7,'komodo'),
+('frilled_lizard','목도리도마뱀',21,7,4,'frill'),('horned_lizard','뿔도마뱀',18,5,4,'horned'),
+('tortoise','육지거북',21,10,4,'tortoise'),('sea_turtle','바다거북',25,6,4,'turtle'),
+('snapping_turtle','늑대거북',24,7,7,'snapper'),('softshell','자라',24,4,10,'softshell'),
+('cobra','코브라',35,4,5,'cobra'),('python','비단뱀',42,6,4,'python'),
+('rattlesnake','방울뱀',36,4,4,'rattle'),('sea_snake','바다뱀',37,3,4,'seasnake'),
+('frog','개구리',18,9,5,'frog'),('toad','두꺼비',20,10,4,'toad'),
+('tree_frog','청개구리',16,7,5,'treefrog'),('axolotl','아홀로틀',24,5,6,'axolotl'),
+('salamander','도롱뇽',26,5,5,'salamander'),('newt','영원',23,4,4,'newt'),
+]
+
+MARINE = [
+('blue_whale','대왕고래',43,10,'whale'),('humpback','혹등고래',35,11,'humpback'),
+('sperm_whale','향유고래',36,12,'sperm'),('orca','범고래',33,10,'orca'),
+('dolphin','돌고래',29,7,'dolphin'),('narwhal','일각고래',29,8,'narwhal'),
+('beluga','흰돌고래',28,10,'beluga'),('walrus','바다코끼리',26,13,'walrus'),
+('seal','물범',27,10,'seal'),('sea_lion','바다사자',26,11,'sealion'),
+('manatee','매너티',31,13,'manatee'),('dugong','듀공',30,11,'dugong'),
+('octopus','문어',13,15,'octopus'),('squid','오징어',12,25,'squid'),
+('cuttlefish','갑오징어',18,20,'cuttle'),('nautilus','앵무조개',19,20,'nautilus'),
+('jellyfish','해파리',21,13,'jelly'),('starfish','불가사리',22,6,'star'),
+('brittle_star','거미불가사리',25,4,'brittle'),('sea_urchin','성게',13,13,'urchin'),
+('sand_dollar','연잎성게',21,2,'dollar'),('sea_cucumber','해삼',27,7,'cucumber'),
+('crab','게',20,8,'crab'),('lobster','바닷가재',30,8,'lobster'),
+('shrimp','새우',26,6,'shrimp'),('hermit_crab','소라게',19,15,'hermit'),
+('horseshoe_crab','투구게',25,6,'horseshoe'),('scallop','가리비',24,5,'scallop'),
+('clam','대합',23,10,'clam'),('mussel','홍합',15,23,'mussel'),
+('oyster','굴',22,9,'oyster'),('conch','소라',20,23,'conch'),
+('whelk','고둥',16,30,'whelk'),('abalone','전복',25,7,'abalone'),
+('sea_anemone','말미잘',17,18,'anemone'),('brain_coral','뇌산호',23,18,'brain'),
+('staghorn_coral','가지산호',22,25,'coral'),('sea_fan','부채산호',27,27,'fan'),
+('tube_sponge','관해면',17,25,'sponge'),('nudibranch','갯민숭달팽이',27,6,'nudibranch'),
+]
+
+FUNGI = [
+('fly_agaric','광대버섯',21,17,1,'spots'),('morel','곰보버섯',12,28,1,'morel'),
+('chanterelle','꾀꼬리버섯',22,17,1,'funnel'),('oyster_mushroom','느타리버섯',18,13,5,'shelves'),
+('enoki','팽이버섯',5,29,13,'cluster'),('shiitake','표고버섯',22,14,1,'cracks'),
+('king_oyster','새송이버섯',13,24,1,'thick'),('shaggy_inkcap','먹물버섯',13,29,1,'shaggy'),
+('puffball','말불버섯',20,14,1,'puff'),('earthstar','땅별버섯',16,12,7,'earthstar'),
+('stinkhorn','말뚝버섯',10,31,1,'stinkhorn'),('lions_mane','노루궁뎅이버섯',22,23,1,'teeth'),
+('coral_fungus','싸리버섯',17,28,11,'branches'),('turkey_tail','구름버섯',19,8,7,'bracket'),
+('wood_ear','목이버섯',18,15,4,'ear'),('reishi','영지버섯',23,13,1,'reishi'),
+('bird_nest_fungus','찻잔버섯',16,13,4,'nest'),('cup_fungus','술잔버섯',20,13,1,'cup'),
+]
+
+MINERALS = [
+('quartz','수정',6,28,7,'prism'),('pyrite','황철석',4,16,6,'cubes'),
+('fluorite','형석',4,18,4,'octa'),('calcite','방해석',4,23,5,'rhombo'),
+('gypsum','석고',3,33,7,'blades'),('aragonite','아라고나이트',6,19,12,'needles'),
+('halite','암염',4,17,5,'steps'),('bismuth','비스무트 결정',4,26,6,'hopper'),
+('stibnite','휘안석',3,35,15,'spray'),('kyanite','남정석',4,31,6,'kyanite'),
+('tourmaline','전기석',3,29,5,'columns'),('beryl','녹주석',6,23,4,'beryl'),
+('garnet','석류석',12,19,5,'garnet'),('magnetite','자철석',4,21,5,'magnetite'),
+('malachite','공작석',12,11,14,'botryoid'),('hematite','적철석',6,12,17,'rosette'),
+('sulfur','자연황',7,16,8,'sulfur'),('copper','자연동',4,25,14,'dendrite'),
+]
+
+PALEO = [
+('tyrannosaurus','티라노사우루스',29,22,8,'tyrant'),
+('allosaurus','알로사우루스',27,20,9,'brow'),
+('spinosaurus','스피노사우루스',32,15,17,'sailback'),
+('baryonyx','바리오닉스',29,17,14,'fishclaw'),
+('carnotaurus','카르노타우루스',26,22,8,'bullhorn'),
+('dilophosaurus','딜로포사우루스',24,20,7,'doublecrest'),
+('ceratosaurus','케라토사우루스',26,18,10,'nosehorn'),
+('cryolophosaurus','크리올로포사우루스',25,21,9,'crosscrest'),
+('velociraptor','벨로키랍토르',23,15,8,'sickle'),
+('deinonychus','데이노니쿠스',25,17,9,'deinonychus'),
+('microraptor','미크로랍토르',19,11,5,'fourwing'),
+('archaeopteryx','시조새',17,12,6,'archaeopteryx'),
+('oviraptor','오비랍토르',19,17,4,'oviraptor'),
+('gigantoraptor','기간토랍토르',25,25,5,'gigantoraptor'),
+('therizinosaurus','테리지노사우루스',26,23,4,'longclaw'),
+('deinocheirus','데이노케이루스',30,22,12,'spoonbill'),
+('gallimimus','갈리미무스',23,26,5,'ostrich'),
+('compsognathus','콤프소그나투스',17,13,5,'tiny'),
+('triceratops','트리케라톱스',27,10,8,'threehorn'),
+('styracosaurus','스티라코사우루스',25,10,7,'spikefrill'),
+('pachyrhinosaurus','파키리노사우루스',26,10,7,'boss'),
+('protoceratops','프로토케라톱스',20,8,5,'smallfrill'),
+('psittacosaurus','프시타코사우루스',18,13,4,'parrotbeak'),
+('stegosaurus','스테고사우루스',29,10,5,'plates'),
+('kentrosaurus','켄트로사우루스',25,11,5,'shoulderspike'),
+('ankylosaurus','안킬로사우루스',28,7,6,'club'),
+('edmontonia','에드몬토니아',26,8,6,'sidearmor'),
+('pachycephalosaurus','파키케팔로사우루스',23,19,5,'dome'),
+('parasaurolophus','파라사우롤로푸스',29,18,6,'tubecrest'),
+('corythosaurus','코리토사우루스',27,17,6,'helmet'),
+('lambeosaurus','람베오사우루스',27,18,7,'hatchet'),
+('tsintaosaurus','칭다오사우루스',26,17,7,'uprightcrest'),
+('edmontosaurus','에드몬토사우루스',30,16,12,'duckbill'),
+('iguanodon','이구아노돈',29,18,8,'thumbspike'),
+('ouranosaurus','오우라노사우루스',27,14,8,'herbivoresail'),
+('diplodocus','디플로도쿠스',35,12,6,'whiptail'),
+('brachiosaurus','브라키오사우루스',28,23,6,'highshoulder'),
+('apatosaurus','아파토사우루스',34,15,6,'thickneck'),
+('amargasaurus','아마르가사우루스',29,13,6,'neckspines'),
+('mamenchisaurus','마멘키사우루스',33,14,5,'longneck'),
+('argentinosaurus','아르헨티노사우루스',36,22,6,'titan'),
+('pteranodon','프테라노돈',18,6,14,'pterosaur'),
+('quetzalcoatlus','케찰코아틀루스',18,16,20,'azhdarchid'),
+('rhamphorhynchus','람포린쿠스',16,5,8,'diamondtail'),
+('dimorphodon','디모르포돈',16,6,8,'deepjaw'),
+('plesiosaurus','플레시오사우루스',29,7,4,'plesiosaur'),
+('elasmosaurus','엘라스모사우루스',29,7,4,'elasmosaur'),
+('mosasaurus','모사사우루스',35,8,11,'mosasaur'),
+('ichthyosaurus','이크티오사우루스',31,9,13,'ichthyosaur'),
+('dunkleosteus','둔클레오스테우스',29,12,8,'armoredfish'),
+('dimetrodon','디메트로돈',28,7,8,'synapsidsail'),
+('lystrosaurus','리스트로사우루스',20,8,5,'dicynodont'),
+('smilodon','스밀로돈',24,12,5,'sabretooth'),
+('mammoth','매머드',27,16,4,'mammoth'),
+('woolly_rhino','털코뿔소',28,10,6,'woollyrhino'),
+('megatherium','메가테리움',27,14,5,'groundsloth'),
+('glyptodon','글립토돈',25,6,4,'glyptodon'),
+('megaceros','큰뿔사슴',25,18,6,'giantantler'),
+('dodo','도도새',16,6,8,'dodo'),
+('moa','모아',19,25,4,'moa'),
+]
+
+_TABLES = ((MAMMALS,'mammal'),(BIRDS,'bird'),(FISH,'fish'),(BUGS,'bug'),
+           (REPTILES,'reptile'),(MARINE,'marine'),(FUNGI,'fungus'),(MINERALS,'mineral'),(PALEO,'paleo'))
+RECIPES = {row[0]:(family,row) for table,family in _TABLES for row in table}
+_COLORS={'mammal':'#B99A78','bird':'#C9BB92','fish':'#89B8BF','bug':'#819D85',
+         'reptile':'#A3B685','marine':'#91B5BA','fungus':'#D5B898','mineral':'#ABC7D6','paleo':'#B5AB89'}
+_NATURAL_COLORS={'elephant':'#89938E','rhinoceros':'#92978B','hippopotamus':'#9D8C8D',
+ 'bear':'#826D52','polar_bear':'#E2DCC6','panda':'#DDD9C8','gorilla':'#5F625D',
+ 'orangutan':'#AD7950','gibbon':'#AAA18A','koala':'#A0A69D','lion':'#C8A569',
+ 'tiger':'#C79956','zebra':'#D4D3BD','skunk':'#4B514C','wolf':'#979C90',
+ 'fox':'#B88353','bison':'#827058','muskox':'#7A7160','yak':'#746F62',
+ 'flamingo':'#D9A49C','penguin':'#525F61','raven':'#555E63','swan':'#DFDECD',
+ 'peacock':'#638D8A','parrot':'#B97E65','kingfisher':'#679DAD','owl':'#A99B7F',
+ 'ladybird':'#BF7860','bee':'#C8AB63','bumblebee':'#BEA45F','wasp':'#BEAC65',
+ 'fly_agaric':'#BA7764','morel':'#A4936D','wood_ear':'#8F7662','reishi':'#A27958',
+ 'quartz':'#C5D7D4','pyrite':'#B7AA69','fluorite':'#A9B7CC','calcite':'#D8D0B5',
+ 'gypsum':'#DAD8C8','aragonite':'#D5C5B3','halite':'#D6BEB4','bismuth':'#91AAA0',
+ 'stibnite':'#9AA6B0','kyanite':'#779FBB','tourmaline':'#718A7C','beryl':'#91BEAF',
+ 'garnet':'#A47670','magnetite':'#687575','malachite':'#699887','hematite':'#8D9091',
+ 'sulfur':'#D6C775','copper':'#B48666'}
+SUBJECTS={key:ObjectSpec(key,row[1],'특집','decade_nature_'+key,_NATURAL_COLORS.get(key,_COLORS[family]),1,1,25,35,
+                       '실루엣과 고유 부속 구조를 조형한 '+row[1])
+          for key,(family,row) in RECIPES.items()}
+
+
+class _Sculpt:
+    def __init__(self,color):
+        self.parts=[];self.color=tuple(color)
+    def add(self,mesh,tint=None,metal=0.,rough=.65):
+        self.parts.append((mesh,self.color if tint is None else tint,metal,rough))
+    def ell(self,pos,size,tint=None,angle=0):
+        self.add(_transformed(sphere_mesh(1,24,12),pos,size,angle),tint)
+    def rod(self,points,r=.8,tint=None):
+        self.add(surface_tube(points,r,sides=10),tint)
+    def cone(self,pos,r,h,tint=None,sides=12,angle=0):
+        self.add(_transformed(lathe([(0,0),(r,0),(r*.85,h*.65),(0,h)],sides),pos,angle=angle),tint)
+    def fin(self,points,thickness=.7,tint=None):
+        # A closed wedge retains depth when the sculpture rotates.
+        p=np.array(points,float);verts=[];ix=[]
+        for side in (-1,1):
+            for a in p:verts.append((*list(a+np.array([0,0,side*thickness])),0,0,side))
+        n=len(p)
+        for i in range(1,n-1):ix.extend((0,i+1,i,n,n+i,n+i+1))
+        for i in range(n):
+            j=(i+1)%n;ix.extend((i,j,n+j,i,n+j,n+i))
+        self.add((np.array(verts,'f4'),np.array(ix,'u4')),tint)
+    def eyes(self,x,y,z,r=1.1):
+        for s in (-1,1):self.ell((x,y,s*z),(r,r,r*.65),(.07,.085,.09))
+
+def _mammal(s,row):
+    key,name,L,leg,neck,ear,f=row;body_y=leg+8
+    dark=(.22,.19,.16);ivory=(.86,.82,.67)
+    if f in ('gorilla','orangutan','gibbon','sloth','baboon','meerkat','koala'):
+        # Separate shoulder, upright thorax, pelvis, face and long grasping arms.
+        height=25 if f!='meerkat' else 28
+        s.ell((0,height*.58,0),(7 if f!='gorilla' else 11,12,6))
+        s.ell((0,5,0),(7,6,6));s.ell((1,height+5,0),(6,6,5))
+        s.ell((6 if f=='baboon' else 4,height+3,0),(7 if f=='baboon' else 3,3.5,4),(.49,.40,.32))
+        s.eyes(5,height+6,4,.9)
+        for z in (-1,1):
+            s.ell((0,height+6,z*5),(1.5,ear*.65,2.5))
+            s.rod([(-1,5,z*4),(4,1,z*6),(9,1,z*6)],2)
+            reach=22 if f in ('orangutan','gibbon','sloth') else 15
+            s.rod([(1,height-1,z*6),(4,height-8,z*reach*.7),(8,2 if f!='koala' else 11,z*reach)],2.5)
+            for j in range(3):s.rod([(8,2,z*reach),(11+j,1,z*(reach+.8))],.5,ivory if f=='sloth' else None)
+        if f in ('baboon','meerkat'):s.rod([(-3,6,0),(-16,1,0),(-23,4,0)],1.2)
+        if f=='koala':
+            for z in (-5,5):s.ell((1,height+6,z),(4,4,3))
+            s.ell((7,height+4,0),(2,3,2),dark)
+        return
+    if f in ('rabbit','squirrel','kangaroo','wallaby'):
+        s.ell((-3,13,0),(8,12,7));s.ell((4,24,0),(5,5,4));s.eyes(6,25,3.4)
+        for z in (-1,1):
+            s.ell((3,29,z*3),(2,ear,2),angle=z*.12)
+            s.ell((-4,6,z*6),(6,7,4));s.ell((3,1,z*6),(8 if f!='squirrel' else 4,2,3))
+            s.rod([(4,18,z*4),(8,13,z*4),(11,14,z*4)],1.2)
+        if f=='squirrel':s.rod([(-8,8,0),(-18,13,0),(-20,29,0),(-12,35,0),(-7,30,0)],5)
+        elif f=='rabbit':s.ell((-12,10,0),(3,3,3),ivory)
+        else:s.rod([(-8,8,0),(-18,2,0),(-34,1,0)],3)
+        return
+    body=(L*.60,9,7)
+    if f in ('bear','polar','panda'):body=(L*.55,12,9)
+    if f in ('hippo','rhino','bison','muskox','yak'):body=(L*.65,12,10)
+    if f in ('anteater','aardvark','otter','bill','badger','armor','scales'):body=(L*.65,6,5)
+    if f in ('cheetah','wolf','gazelle','ibex'):body=(L*.60,7,5)
+    s.ell((0,body_y,0),body); hx=L*.79;hy=body_y+neck
+    s.rod([(L*.48,body_y,0),(hx,hy,0)],4)
+    head=(7,5.5,5)
+    if f in ('bear','polar','panda'):head=(7,7,6)
+    if f in ('hippo','rhino'):head=(9,7,7)
+    if f in ('anteater','aardvark','tapir'):head=(4,4,3)
+    s.ell((hx+3,hy,0),head);s.eyes(hx+5,hy+2,head[2]*.94)
+    for z in (-4,4):
+        if f=='trunk':s.ell((hx-2,hy,z*2),(3,9,6))
+        else:s.ell((hx,hy+5,z),(2.5 if f in ('bear','panda','polar') else 2,ear,2),angle=z*.07)
+    for x in (-L*.61,L*.55):
+        for z in (-5,5):
+            knee=(x+(2 if x<0 else -1),leg*.52,z)
+            s.rod([(x,body_y-3,z),knee,(x,1.5,z)],3.4 if f in ('bear','hippo','rhino','panda','trunk') else 2)
+            s.ell((x+1,1.5,z),(3,1.5,2.5),(.20,.19,.17))
+    if f not in ('bear','polar','panda','hippo','armor','spines','quills','paddle','bill','otter'):
+        s.rod([(-L*.6,body_y,0),(-L*.8-3,body_y+2,0),(-L*.8-5,body_y-4,0)],1)
+    ivory=(.86,.82,.67);dark=(.22,.19,.16)
+    if f=='trunk':
+        s.rod([(hx+7,hy,0),(hx+11,hy-8,0),(hx+12,hy-17,0),(hx+17,hy-19,0)],2.8)
+        for z in (-4,4):s.rod([(hx+5,hy-2,z),(hx+13,hy-3,z),(hx+17,hy+1,z)],1,ivory)
+    if f in ('rhino','tusk','boar'):
+        for z in ((0,) if f=='rhino' else (-4,4)):
+            s.cone((hx+7,hy+3,z),2.5,9,ivory,angle=-.35)
+        if f=='rhino':s.cone((hx+2,hy+4,0),1.7,5,ivory)
+    if f in ('camel','dromedary','bison'):
+        for x in ((-8,8) if f=='camel' else ((-4,) if f=='dromedary' else (8,))):
+            s.ell((x,body_y+8,0),(7,10 if f!='bison' else 7,7))
+    if f in ('antler','moose','gazelle','ibex','ram','buffalo','muskox','yak','ossicone'):
+        for z in (-4,4):
+            sign=z/4
+            if f in ('ram','ibex','buffalo','muskox','yak'):
+                pts=[(hx,hy+4,z),(hx-4,hy+11,z+sign*5),(hx-9,hy+10,z+sign*8),(hx-8,hy+4,z+sign*7)]
+                s.rod(pts,1.7,ivory)
+            else:
+                s.rod([(hx,hy+4,z),(hx-2,hy+12,z+sign*4),(hx-6,hy+18,z+sign*6)],1,ivory)
+                if f in ('antler','moose'):
+                    for t in range(3):s.rod([(hx-2-t,hy+11+t*2,z+sign*4),(hx+3,hy+16+t*2,z+sign*(6+t))],.7,ivory)
+                    if f=='moose':s.ell((hx-2,hy+14,z+sign*5),(6,4,1),ivory)
+    if f in ('mane','zebra','donkey','lion','hyena'):
+        if f=='lion':
+            s.ell((hx-3,hy,0),(6,10,8),dark)
+            s.ell((hx+8,hy-2,0),(4,3,3))
+        else:s.rod([(L*.5,body_y+7,0),(hx-3,hy+6,0),(hx+1,hy+7,0)],2,dark)
+    if f in ('anteater','aardvark','tapir','baboon','bill'):
+        s.ell((hx+10,hy-2,0),(12 if f=='anteater' else 8,2 if f=='bill' else 3,5 if f=='bill' else 2.5))
+    if f in ('wolf','fox','fennec','cheetah','leopard','hyena','donkey','mane','zebra'):
+        s.ell((hx+8,hy-2,0),(5,3,3));s.ell((hx+12,hy-1,0),(1.3,1.5,2),dark)
+    if f=='hippo':
+        s.ell((hx+7,hy-2,0),(8,4,7));s.ell((hx+10,hy+2,-4),(2,1.2,1.2),dark);s.ell((hx+10,hy+2,4),(2,1.2,1.2),dark)
+    if f=='bison':s.ell((L*.45,body_y-4,0),(7,10,8),dark)
+    if f=='muskox':
+        for x in range(-12,15,4):s.ell((x,body_y-4,0),(4,9,9))
+    if f=='yak':
+        for x in range(-12,15,4):s.rod([(x,body_y,-7),(x,3,-8)],1.5)
+    if f in ('armor','scales','spines','quills'):
+        for i in range(9):
+            x=-L*.55+i*L*.135
+            if f=='armor':s.rod([(x,body_y,-7),(x,body_y+9,0),(x,body_y,7)],1.2,dark)
+            else:
+                for z in (-4,0,4):s.cone((x,body_y+7,z),1.5,9 if f=='quills' else 4,dark,angle=.6)
+    if f in ('paddle','otter','squirrel','ringtail','raccoon','fox','fennec','leopard','skunk','kangaroo','wallaby'):
+        if f=='paddle':s.ell((-L-8,body_y-3,0),(10,1.5,5),dark)
+        elif f in ('squirrel','skunk'):s.rod([(-L*.8,body_y,0),(-L-6,body_y+7,0),(-L-5,body_y+18,0),(-L+3,body_y+20,0)],5)
+        else:s.rod([(-L*.7,body_y,0),(-L-10,body_y-4,0),(-L-18,body_y-2,0)],3 if f in ('fox','fennec','leopard') else 2)
+        if f in ('ringtail','raccoon'):
+            for i in range(5):s.ell((-L-2-i*3,body_y-3,0),(1.1,2.2,2.2),ivory if i%2 else dark)
+    if f in ('bill','otter'):
+        s.ell((-L*.7-7,body_y-1,0),(9,2 if f=='bill' else 3,4))
+    if f=='skunk':
+        for z in (-2.5,2.5):s.rod([(-12,body_y+7,z),(0,body_y+9,z),(L*.55,body_y+6,z)],1.1,ivory)
+    if f in ('gorilla','orangutan','gibbon','sloth'):
+        for z in (-6,6):s.rod([(L*.5,body_y,z),(L*.7,body_y-leg*.5,z*1.7),(L*.8,1,z*2)],3)
+    if f in ('kangaroo','wallaby','rabbit'):
+        for z in (-6,6):s.ell((-L*.55,leg*.55,z),(6,leg*.65,4));s.ell((-L*.3,1,z),(8,2,3))
+    if f in ('fleece','koala','bear','polar','panda','hippo','meerkat','cheetah','tiger','zebra','badger','raccoon'):
+        if f in ('fleece','koala'):
+            for i in range(9):s.ell((-L*.7+i*L*.17,body_y+8,(i%3-1)*4),(4,4,4))
+        if f in ('panda','raccoon','badger'):
+            for z in (-4.5,4.5):s.ell((hx+4,hy+2,z),(2.5,2,1),dark)
+        if f in ('zebra','tiger'):
+            for x in range(-int(L*.7),int(L*.7),4):s.rod([(x,body_y,-7.4),(x,body_y+8,0),(x,body_y,7.4)],.6,dark)
+        if f=='cheetah':
+            for i in range(18):s.ell((-L*.7+(i%6)*L*.25,body_y+(i//6-1)*4,7.4),(.8,.8,.4),dark)
+
+def _bird(s,row):
+    key,name,span,neck,beak,leg,f=row; y=leg+10
+    s.ell((0,y,0),(10,9,6));hx=12;hy=y+neck
+    if neck>6:
+        s.rod([(4,y+3,0),(10,y+neck*.38,0),(5,y+neck*.75,0),(hx,hy,0)],2.4)
+    s.ell((hx,hy,0),(4.5,4.5,4));s.eyes(hx+2,hy+1,3.5,.85)
+    s.cone((hx+3,hy,0),2,beak,(.73,.53,.29),angle=-math.pi/2)
+    for z in (-1,1):
+        # The raised shoulder and splayed primary feathers preserve the span in
+        # both side-facing contact sheets and complete azimuth rotations.
+        if span>5 and f not in ('penguin','ostrich','emu','casque','kiwi'):
+            s.fin([(5,y+3,z*4),(-1,y+span*.34,z*span*.55),(-15,y+span*.55,z*span),(-15,y+4,z*span*.65),(-8,y-2,z*4)],1.3)
+            for j in range(6):
+                s.rod([(-7-j,y+span*.28,z*span*.6),(-13-j*1.8,y+span*.52-j*.9,z*(span-j*.9))],.9)
+        s.rod([(0,y-7,z*3),(0,2,z*3),(5,1,z*3)],.8,(.58,.43,.28))
+    s.fin([(-8,y+1,0),(-23,y+4,-4),(-22,y+4,4)],1)
+    if f in ('owl','penguin','kiwi','ostrich','emu','casque'):
+        s.ell((0,y+3,0),(10,13 if f=='penguin' else 10,8))
+    if f in ('ostrich','emu','casque'):
+        # Short flightless wings hug the body rather than form flight feathers.
+        for z in (-6,6):s.ell((-3,y+2,z),(5,5,2.5))
+    if f=='kiwi':s.ell((2,y+2,0),(9,9,7))
+    if f in ('raptor','falcon','vulture','parrot','crest'):
+        s.rod([(hx+2,hy+1,0),(hx+beak+2,hy,0),(hx+beak,hy-3,0)],1.4,(.55,.48,.31))
+    if f=='owl':
+        for z in (-3,3):
+            s.ell((hx+3,hy+1,z),(2,3.5,3.2),(.78,.73,.6));s.ell((hx+4.6,hy+1,z),(1,1.5,1.5),(.12,.11,.08))
+            s.cone((hx-1,hy+3,z),2,7)
+    if f in ('crest','hoopoe','secretary','woodpecker','cape'):
+        for i in range(7):s.rod([(hx-1,hy+3,0),(hx-7-i,hy+5+math.sin(i/6*math.pi)*9,0)],1)
+    if f in ('comb','turkey'):
+        for i in range(4):s.ell((hx-3+i*2,hy+5,0),(1.5,3,1),(.7,.22,.18))
+    if f in ('casque','hornbill'):s.cone((hx,hy+4,0),3,9,(.55,.48,.31),angle=.25)
+    if f=='pouch':s.ell((hx+beak*.6,hy-3,0),(beak*.65,5,2),(.79,.65,.41))
+    if f=='flamingo':
+        s.rod([(hx+2,hy,0),(hx+6,hy-2,0),(hx+6,hy-6,0)],1.8,(.22,.25,.23))
+        # Bent supporting leg distinguishes its characteristic resting posture.
+        s.rod([(0,y-7,-3),(-7,leg*.55,-3),(1,leg*.25,-3)],.8,(.58,.43,.28))
+    if f in ('duck','goose','swan','sail'):
+        s.ell((hx+4,hy-1,0),(beak,1.4,3),(.69,.52,.31))
+    if f=='puffin':s.ell((hx+4,hy,0),(4.5,4,1.7),(.74,.51,.31))
+    if f=='toucan':
+        s.ell((hx+beak*.6,hy+1,0),(beak*.7,4.5,2.5),(.76,.64,.36))
+        s.ell((hx+beak,hy,0),(2,3,2.6),(.23,.30,.27))
+    if f=='hover':
+        s.rod([(hx+2,hy,0),(hx+beak+4,hy+.5,0)],.55,(.27,.35,.31))
+    if f in ('heron','crane','stork','secretary'):
+        for z in (-1,1):
+            for j in (-1,0,1):s.rod([(3,1,z*3),(8,1,z*3+j*2)],.4,(.32,.34,.27))
+    if f=='spoon':s.ell((hx+beak+2,hy,0),(3,1,3),(.23,.23,.22))
+    if f=='ibis':s.rod([(hx+3,hy,0),(hx+9,hy-2,0),(hx+13,hy-6,0)],1)
+    if f in ('peacock','turkey'):
+        for i in range(15):
+            a=-1.15+i*2.3/14
+            end=(-19-21*math.cos(a),y+7+22*math.sin(a),0)
+            s.rod([(-10,y,0),end],2 if f=='turkey' else 1.3)
+            if f=='peacock':s.ell(end,(3,4,1),(.25,.52,.51))
+    if f in ('pheasant','cape','magpie','parrot','forktail'):
+        for z in (-2,2):s.rod([(-9,y,0),(-30,y-3,z*2),(-44 if f=='pheasant' else -36,y-6,z*3)],1.6)
+    if f=='sail':
+        for z in (-5,5):s.fin([(-5,y+4,z),(-12,y+15,z),(-14,y+2,z)],.6,(.64,.40,.24))
+    if f=='penguin':s.ell((3,y,0),(7,11,7.6),(.85,.84,.76))
+    if f=='penguin':
+        for z in (-1,1):s.ell((-1,y-2,z*8),(3,9,2),angle=z*.2)
+
+def _fish(s,row):
+    key,name,L,H,snout,tail,f=row
+    if f=='horse':
+        s.rod([(0,-15,0),(-7,-10,0),(-9,-3,0),(-4,4,0),(0,15,0),(8,22,0)],3)
+        s.ell((9,21,0),(5,4,3));s.ell((15,19,0),(6,2,2));s.eyes(10,23,2.7,.7)
+        s.fin([(-4,6,0),(-13,14,0),(-10,0,0)])
+        return
+    if f in ('eel','moray','ribbon','pipe'):
+        pts=[(-L+i*L*.2,math.sin(i*.65)*6,0) for i in range(11)]
+        s.rod(pts,H*.7);s.ell((L,0,0),(snout+3,H,H));s.eyes(L+1,2,H*.8,.8)
+        for i in range(9):s.fin([pts[i],pts[i+1],(pts[i+1][0],pts[i+1][1]+H*2,0)],.4)
+        return
+    s.ell((0,0,0),(L,H,3 if f=='flat' else H*.55));s.eyes(L*.65,H*.35,H*.44)
+    s.ell((L*.8,0,0),(snout+2,H*.35,H*.35))
+    s.fin([(-L*.8,0,0),(-L-tail,H*.9,0),(-L-tail*.7,0,0),(-L-tail,-H*.9,0)],.8)
+    s.fin([(-L*.3,H*.7,0),(0,H*(2.7 if f in ('sail','lionfish') else 1.8),0),(L*.35,H*.6,0)],.6)
+    for z in (-1,1):s.fin([(L*.35,0,z*H*.3),(-L*.2,-H*.8,z*H*(2 if f=='fly' else 1.2)),(-L*.4,0,z*H*.3)],.5)
+    if f in ('ray','manta'):
+        for z in (-1,1):s.ell((-2,0,z*L*.7),(L*.8,2,L*.8));s.rod([(-L,0,0),(-L*2,0,0),(-L*2.8,2,0)],.7)
+    if f=='hammer':s.ell((L*.8,2,0),(4,3,15));s.eyes(L*.85,3,14)
+    if f in ('sword','saw','sail'):
+        s.cone((L*.8,0,0),2,snout,angle=-math.pi/2)
+        if f=='saw':
+            for i in range(8):
+                for z in (-1,1):s.cone((L*.8+i*2,0,z*2),.7,3,angle=z*math.pi/2)
+    if f in ('spiky','lionfish'):
+        for i in range(18):
+            a=i*2.399;s.cone((math.cos(a)*L*.7,math.sin(a)*H,0),1.2,7,angle=a-math.pi/2)
+    if f=='lure':s.rod([(L*.3,H,0),(L*.6,H+12,0),(L+3,H+10,0)],.65);s.ell((L+3,H+9,0),(2,2,2),(.9,.83,.48))
+    if f=='whisker':
+        for z in (-1,1):
+            for i in range(3):s.rod([(L,0,z*2),(L+7,-3-i*2,z*(5+i*3))],.4)
+    if f in ('betta','goldfish','angel','sun','discus'):
+        s.fin([(-L*.4,-H*.7,0),(0,-H*1.7,0),(L*.4,-H*.7,0)],.7)
+    if f=='scute':
+        for i in range(10):s.cone((-L*.7+i*L*.15,H*.8,0),1.5,3)
+    if f=='lobes':
+        for x in (-10,0,10):
+            for z in (-6,6):s.ell((x,-7,z),(4,3,2))
+    if f in ('salmon','trout'):
+        for i in range(22 if f=='trout' else 10):
+            x=-L*.55+(i%8)*L*.15;y=(i//8-1)*H*.3
+            s.ell((x,y,H*.52),(.55,.55,.35),(.29,.38,.36))
+        if f=='salmon':s.ell((L*.93,-H*.2,0),(5,1.5,2))
+    if f=='clown':
+        for x in (-L*.45,L*.1,L*.6):s.rod([(x,-H*.6,-H*.3),(x,H,0),(x,-H*.6,H*.3)],1.1,(.85,.84,.7))
+    if f in ('angel','trigger'):
+        s.rod([(L*.2,-H*.7,0),(L*.1,-H*2.3,0)],.7)
+    if f=='flat':s.ell((L*.65,H*.7,2),(1.1,1.1,.6),(.09,.12,.12))
+    if f=='beak':s.ell((L+1,0,0),(3,3,2),(.79,.73,.58))
+    if f=='puffer':
+        for i in range(14):
+            a=i*2.399;s.ell((math.cos(a)*L*.65,math.sin(a)*H*.65,H*.5),(.6,.6,.5),(.35,.43,.38))
+
+def _bug(s,row):
+    key,name,L,W,R,f=row
+    segments=15 if f in ('centipede','millipede') else 3
+    for i in range(segments):
+        x=(i/(segments-1)-.5)*L
+        s.ell((x,0,0),(L/(segments+1),4 if f not in ('ladybird','scarab','tick') else 8,4))
+    head=L*.6;s.eyes(head,2,3,.9)
+    legs=8 if f in ('spider','tarantula','tick') else (segments*2 if segments>3 else 6)
+    for i in range(legs//2):
+        x=(i/max(legs//2-1,1)-.5)*L*.6
+        for z in (-1,1):s.rod([(x,0,z*2),(x-3,2,z*R*.7),(x-6,-5,z*R)],1.2 if f=='tarantula' else .65)
+    for z in (-1,1):s.rod([(head,1,z*2),(head+4,4,z*5),(head+(L*.7 if f in ('antenna','cricket') else 7),7,z*8)],.45)
+    beetle=f in ('mandible','horn','ladybird','rostrum','antenna','lamp','scarab','jewel')
+    if beetle:
+        s.ell((-L*.19,1,0),(L*.47,6 if f!='ladybird' else 9,6 if f!='ladybird' else 9))
+        s.rod([(-L*.62,6,0),(-L*.2,7,0),(L*.25,5,0)],.5,(.24,.30,.22))
+    elif W:
+        pairs=2 if f in ('dragonfly','damselfly','swallowtail','moth','cicada') else 1
+        for i in range(pairs):
+            for z in (-1,1):
+                x=i*9-4
+                if f in ('swallowtail','moth'):
+                    poly=[(x+4,2,z*2),(x+13,14,z*W*.55),(x+5,W*.85,z*W),
+                          (x-10,W*.6,z*W*.85),(x-14,6,z*W*.35)]
+                else:poly=[(x+5,2,z*2),(x+5,W*.7,z*W*.8),(x-4,W*.9,z*W),(x-9,3,z*3)]
+                s.fin(poly,.8,(.72,.78,.69))
+                s.rod([poly[0],poly[2]],.35,(.35,.43,.35))
+        if f in ('swallowtail','moth'):
+            for z in (-1,1):
+                for j in range(4):s.ell(((-6+j*4),10+j*1.5,z*(W*.7)),(1.4,2,.8),(.34,.42,.26))
+    if f in ('mandible','forceps'):
+        for z in (-1,1):s.rod([(head,0,z*2),(head+9,0,z*6),(head+13,0,z*3)],1.2)
+    if f=='horn':s.rod([(head,2,0),(head+7,9,0),(head+11,8,0)],1.5)
+    if f=='rostrum':s.rod([(head,0,0),(head+13,-4,0)],1.4)
+    if f in ('hopper','cricket','flea'):
+        for z in (-1,1):s.rod([(-L*.2,0,z*3),(-L*.5,9,z*8),(-L,0,z*R)],1.6)
+    if f=='mantis':
+        for z in (-1,1):s.rod([(head-5,1,z*2),(head+6,12,z*6),(head+10,3,z*7),(head+4,5,z*7)],1)
+    if f=='scorpion':
+        s.rod([(-L*.5,0,0),(-L*.8,6,0),(-L*.7,17,0),(-L*.3,20,0),(0,16,0)],2)
+        for z in (-1,1):s.ell((head+7,0,z*10),(5,2,3))
+    if f in ('bee','bumble','wasp','lamp','ladybird'):
+        if f=='lamp':s.ell((-L*.4,0,0),(5,4,4.2),(.83,.85,.42))
+        elif f=='ladybird':
+            for x,z in ((-4,-3),(2,-4),(-4,3),(2,4)):s.ell((x,6,z),(1.5,1,1.5),(.12,.14,.12))
+        else:
+            s.ell((-L*.3,0,0),(L*.32,6 if f=='bumble' else 4.8,4.8))
+            for x in (-L*.45,-L*.23,-L*.05):s.rod([(x,-2,-4),(x,5,0),(x,-2,4)],1,(.17,.17,.12))
+    if f=='swallowtail':
+        for z in (-1,1):s.rod([(-8,2,z*W*.8),(-19,1,z*W)],1)
+    if f=='silverfish':
+        for z in (-1,0,1):s.rod([(-L*.5,0,0),(-L,0,z*8)],.4)
+
+def _reptile(s,row):
+    key,name,L,H,snout,f=row
+    if f in ('cobra','python','rattle','seasnake'):
+        pts=[(math.cos(i*.42)*L*.6,math.sin(i*.42)*4,math.sin(i*.42)*L*.4) for i in range(19)]
+        pts += [(L*.3,10,0),(L*.35,23,0),(L*.55,26,0)]
+        s.rod(pts,H*.6);s.ell(pts[-1],(snout+2,3,4));s.eyes(L*.55+2,27,3,.8)
+        if f=='cobra':s.ell((L*.35,20,0),(H*2,9,1.6))
+        if f=='rattle':
+            for i in range(5):s.ell((pts[0][0]+i*1.7,pts[0][1],pts[0][2]),(1.5,1.5,1.5))
+        if f=='seasnake':s.ell(pts[0],(5,4,.8))
+        return
+    turtle=f in ('tortoise','turtle','snapper','softshell')
+    s.ell((0,8,0),(L,H,12 if turtle else 5));s.ell((L*.75,9,0),(snout+2,4,4));s.eyes(L*.8,11,3.7)
+    for x in (-L*.5,L*.4):
+        for z in (-1,1):
+            if f=='turtle':s.ell((x,5,z*13),(8,1.7,9),angle=x*.03)
+            else:
+                s.rod([(x,8,z*4),(x-3,3,z*10),(x+3,1,z*13)],1.8)
+                if f in ('gecko','treefrog'):
+                    for i in range(4):s.ell((x+i,1,z*(13+i*.4)),(1,1,1))
+    if f not in ('frog','toad','treefrog'):
+        if turtle:s.rod([(-L*.75,8,0),(-L-3,6,0)],1)
+        else:s.rod([(-L*.7,8,0),(-L-12,7,0),(-L-24,9,0)],2)
+    if f in ('croc','gator','komodo'):s.ell((L*.9+6,8,0),(10,2,5 if f=='gator' else 3))
+    if f in ('croc','gator','iguana','newt','horned'):
+        for i in range(13):s.cone((-L*.9+i*L*.13,8+H*.8,0),1.5,5 if f=='iguana' else 2.5)
+    if f=='chameleon':
+        s.ell((L*.7,12,0),(5,7,4));s.rod([(-L*.7,8,0),(-L-8,10,0),(-L-9,18,0),(-L-3,21,0),(-L+1,17,0)],1.6)
+        for z in (-4,4):s.ell((L*.8,12,z),(2,2,2))
+    if f=='frill':s.ell((L*.5,10,0),(2,12,13))
+    if f=='axolotl':
+        for z in (-1,1):
+            for i in range(3):s.rod([(L*.6,10,z*3),(L*.5-i*2,15+i*2,z*10)],.8,(.67,.38,.39))
+    if f in ('frog','toad','treefrog'):
+        for z in (-1,1):s.ell((-L*.4,5,z*8),(8,5,5));s.ell((L*.5,13,z*3),(2.5,3,2.5))
+        if f=='toad':
+            for i in range(18):s.ell((-L*.5+(i%6)*3,14+(i//6), (i//6-1)*4),(1,1,1))
+    if turtle:
+        for i in range(5):s.rod([(-L*.6+i*L*.3,9,-10),(-L*.6+i*L*.3,8+H,0),(-L*.6+i*L*.3,9,10)],.5,(.30,.35,.24))
+
+def _marine(s,row):
+    key,name,L,H,f=row
+    if f in ('whale','humpback','sperm','orca','dolphin','narwhal','beluga','walrus','seal','sealion','manatee','dugong'):
+        s.ell((0,0,0),(L,H,H*.75));s.eyes(L*.6,H*.3,H*.63)
+        s.ell((L*.7,0,0),(L*.38,H*.85,H*.7))
+        for z in (-1,1):
+            s.ell((-L*.95,1,z*H),(H*.5,2,H*1.2));s.ell((L*.1,-H*.5,z*H),(H,1.8,H*(2 if f=='humpback' else .9)))
+        if f in ('orca','dolphin'):s.fin([(-5,H*.8,0),(0,H*2.6,0),(8,H*.7,0)],1)
+        if f in ('dolphin','narwhal'):s.cone((L,0,0),2,24 if f=='narwhal' else 9,angle=-math.pi/2)
+        if f=='sperm':s.ell((L*.5,2,0),(L*.5,H,H*.7))
+        if f=='walrus':
+            for z in (-4,4):s.cone((L*.8,-H*.5,z),1.5,15,(.85,.82,.68),angle=math.pi)
+        if f=='sealion':s.rod([(L*.5,0,0),(L*.7,17,0)],6);s.ell((L*.7,19,0),(7,6,5))
+        return
+    if f in ('octopus','squid','cuttle','jelly','anemone'):
+        s.ell((0,12,0),(L,H, L*.7));n=8 if f=='octopus' else (10 if f=='squid' else 16)
+        for i in range(n):
+            a=math.tau*i/n;r=L*.6
+            s.rod([(r*math.cos(a),6,r*math.sin(a)),((r+8)*math.cos(a),-8,(r+8)*math.sin(a)),((r+12)*math.cos(a+.3),-18 if f!='anemone' else 20,(r+12)*math.sin(a+.3))],1.3 if f!='jelly' else .55)
+        s.eyes(L*.6,11,L*.45)
+        if f=='cuttle':
+            for z in (-1,1):s.ell((0,12,z*L*.7),(L*.9,H*.8,1))
+        return
+    if f in ('star','brittle','dollar','urchin','cucumber','nudibranch'):
+        s.ell((0,0,0),(L if f in ('cucumber','nudibranch','dollar') else H, L if f=='dollar' else H, 2 if f=='dollar' else H))
+        n=60 if f=='urchin' else (5 if f in ('star','brittle','dollar') else 16)
+        for i in range(n):
+            a=math.tau*i/n
+            if f in ('star','brittle'):
+                s.rod([(0,0,0),(L*.6*math.cos(a),L*.6*math.sin(a),2),(L*math.cos(a+.15),L*math.sin(a+.15),0)],1.2 if f=='brittle' else 3)
+                if f=='star':
+                    for j in range(4):s.ell(((j+1)*L*.18*math.cos(a),(j+1)*L*.18*math.sin(a),3),(1,1,.7),(.67,.71,.56))
+            elif f=='urchin':
+                phi=math.acos(1-2*(i+.5)/n);a=i*2.399
+                p=np.array([math.sin(phi)*math.cos(a),math.cos(phi),math.sin(phi)*math.sin(a)])
+                s.rod([p*H,p*(H+7)],.55)
+            elif f=='nudibranch':s.cone((-L*.7+i*L*.09,7,(-1 if i%2 else 1)*3),1.5,6)
+            elif f=='dollar':
+                for j in range(5):
+                    a=j*math.tau/5;s.ell((L*.35*math.cos(a),L*.35*math.sin(a),2),(L*.28,1, .5),angle=a)
+        return
+    if f in ('crab','lobster','shrimp','hermit','horseshoe'):
+        s.ell((0,5,0),(L*.6,H,H));n=5
+        for i in range(n):
+            for z in (-1,1):s.rod([(-L*.4+i*L*.18,4,z*H*.5),(-L*.4+i*L*.18-4,4,z*(H+6)),(-L*.4+i*L*.18-7,0,z*(H+12))],.8)
+        for z in (-1,1):
+            s.rod([(L*.4,6,z*3),(L*.7,7,z*10)],1.4)
+            if f in ('crab','lobster','hermit'):s.ell((L*.8,7,z*11),(5,2,4));s.rod([(L*.8,7,z*11),(L+6,7,z*14)],1)
+        if f!='crab':
+            for i in range(7):s.ell((-L*.4-i*3,4-i*.3,0),(3,H*(1-i*.08),H*(1-i*.08)))
+        if f=='horseshoe':s.rod([(-L*.4,5,0),(-L*1.7,4,0)],1)
+        if f=='hermit':_shell(s,(-8,13,0),15,False)
+        return
+    if f in ('nautilus','conch','whelk'):
+        _shell(s,(0,0,0),L,f!='nautilus')
+        if f=='nautilus':
+            angle=89*.16;x=L*math.cos(angle);y=L*math.sin(angle)
+            s.ell((x,y,2),(5,4,3),(.71,.60,.43));s.eyes(x+2,y+2,3,.8)
+            for j in range(12):
+                a=-.9+j*.15
+                s.rod([(x,y,3),(x+7*math.cos(a),y+7*math.sin(a),3+j*.12),
+                       (x+13*math.cos(a),y+11*math.sin(a),5),(x+12*math.cos(a),y+14*math.sin(a),6)],.55,(.70,.60,.44))
+        elif f=='conch':
+            for j in range(8):
+                a=j*math.tau/8;r=L*.8
+                s.fin([(r*math.cos(a),20,r*.4*math.sin(a)),
+                       ((r+9)*math.cos(a),27,(r+9)*.4*math.sin(a)),
+                       (r*math.cos(a+.3),22,r*.4*math.sin(a+.3))],1)
+            s.ell((4,22,8),(10,16,2),(.77,.53,.39))
+        else:s.rod([(0,4,0),(0,-10,0),(3,-17,0)],2.2)
+        return
+    if f in ('scallop','clam','mussel','oyster','abalone'):
+        for z in (-1,1):s.ell((0,0,z*3),(L,H if f=='mussel' else L*.75,H*.45))
+        for i in range(15):
+            a=math.pi*i/14;s.rod([(0,-L*.4,5),(L*.95*math.cos(a),L*.75*math.sin(a),5)],.6)
+        if f=='abalone':
+            for i in range(6):s.ell((-L*.6+i*L*.2,5,7),(1.5,1.5,1),(.22,.32,.29))
+        return
+    if f in ('coral','fan','sponge','brain'):
+        if f=='brain':
+            s.ell((0,7,0),(L,H,L*.7))
+            for z in range(-12,13,4):s.rod([(x,15+math.sin(x*.3+z)*3,z) for x in range(-18,19,2)],1.2)
+        elif f=='sponge':
+            for i in range(7):s.add(_transformed(lathe([(3,0),(4,16+i*2),(2.4,17+i*2),(2.4,3),(0,2)],16),(math.cos(i)*9,0,math.sin(i)*9)))
+        else:
+            for i in range(11):
+                x=(i-5)*4;s.rod([(0,-12,0),(x*.5,0,0),(x,15+10*math.sin(i),0 if f=='fan' else (i%3-1)*10)],1.3)
+                s.rod([(x*.5,0,0),(x+5,8,(i%2)*6)],.8)
+
+def _shell(s,pos,r,tall):
+    pts=[]
+    for i in range(90):
+        a=i*.16;rr=r*(.08+.92*i/89)
+        pts.append((pos[0]+rr*math.cos(a),pos[1]+(i*.30 if tall else rr*math.sin(a)),pos[2]+(rr*math.sin(a)*.4 if tall else 0)))
+    s.rod(pts,r*.15);s.ell((pts[-1][0],pts[-1][1],r*.12),(r*.3,r*.4,r*.1),(.25,.23,.18))
+
+def _fungus(s,row):
+    key,name,R,H,N,f=row
+    if f in ('shelves','bracket','ear'):
+        for i in range(N):
+            y=i*H*.6;x=(i%2)*8;z=(i%3-1)*5
+            if f=='ear':
+                s.add(_transformed(lathe([(0,0),(R*.5,2),(R,H*.6),(R*.7,H),(R*.5,H*.3),(0,1)],28),(x,y,z),(.6,1,1),angle=i*.7))
+            else:
+                s.ell((x,y,z),(R,2,R*.7))
+                for j in range(4):
+                    rr=R*(.4+j*.18)
+                    pts=[(x+rr*math.cos(a),y+1.7,z+rr*.7*math.sin(a)) for a in np.linspace(0,math.tau,35)]
+                    s.rod(pts,.5,(.65+j*.04,.53+j*.04,.37+j*.04))
+        return
+    if f=='teeth':
+        s.ell((0,H*.6,0),(R,H*.6,R*.7))
+        for i in range(85):
+            a=i*2.399;rr=R*math.sqrt((i+.5)/85)
+            x=rr*math.cos(a);z=rr*.7*math.sin(a);y=H*.8*math.sqrt(max(0,1-(rr/R)**2))
+            s.rod([(x,y,z),(x,y-7-(i%6),z)],.65,(.83,.80,.66))
+        return
+    if f=='earthstar':
+        s.ell((0,11,0),(R*.65,8,R*.65));s.ell((0,19,0),(2,.6,2),(.3,.28,.2))
+        for i in range(7):
+            a=i*math.tau/7;s.fin([(0,8,0),(R*1.5*math.cos(a),0,R*1.5*math.sin(a)),(R*.5*math.cos(a+.4),6,R*.5*math.sin(a+.4))],1)
+        return
+    for i in range(N):
+        a=i*2.399;x=math.cos(a)*(0 if N==1 else 10);z=math.sin(a)*(0 if N==1 else 8);h=H*(1-.04*i)
+        if f=='branches':
+            for j in range(8):s.rod([(x,0,z),(x+math.cos(j)*8,h*.55,z+math.sin(j)*5),(x+math.cos(j)*12,h,z+math.sin(j)*9)],1.5)
+            continue
+        if f=='puff':s.ell((x,H*.5,z),(R,H*.8,R));continue
+        s.rod([(x,0,z),(x+2,h*.5,z),(x,h,z)],4 if f=='thick' else 2)
+        if f in ('funnel','cup','nest'):
+            profile=[(0,h-3),(R*.3,h-2),(R,h+8),(R*.9,h+8),(R*.2,h),(0,h)]
+        elif f in ('morel','shaggy','stinkhorn'):
+            profile=[(0,h*.6),(R,h*.65),(R*.8,h+8),(R*.4,h+14),(0,h+15)]
+        else:profile=[(0,h-2),(R,h),(R*.9,h+3),(R*.6,h+7),(0,h+9)]
+        s.add(_transformed(lathe(profile,32),(x,0,z)))
+        if f in ('spots','cracks','morel','shaggy'):
+            for j in range(24):
+                a=j*2.399;rr=R*math.sqrt((j+.5)/24)
+                if f=='morel':s.ell((x+R*.85*math.cos(a),h*.65+j*.65,z+R*.85*math.sin(a)),(1.8,2.5,1),(.31,.27,.20))
+                else:s.ell((x+rr*math.cos(a),h+8*(1-rr/R),z+rr*math.sin(a)),(1.2,.6,1.2),(.86,.81,.69))
+        if f=='nest':
+            for j in range(4):s.ell((x+math.cos(j*2)*4,h+2,z+math.sin(j*2)*4),(2,1,2),(.52,.47,.35))
+    if f=='earthstar':
+        for i in range(7):
+            a=i*math.tau/7;s.fin([(0,3,0),(R*1.5*math.cos(a),0,R*1.5*math.sin(a)),(R*.5*math.cos(a+.4),5,R*.5*math.sin(a+.4))],1)
+
+def _mineral(s,row):
+    key,name,sides,H,N,f=row
+    for i in range(N):
+        a=i*2.399;r=math.sqrt(i)*4;x=r*math.cos(a);z=r*math.sin(a);h=H*(.55+.45*((i*7%11)/10))
+        if f in ('cubes','steps','hopper'):
+            if f=='hopper':
+                for j in range(6):
+                    q=18-j*2.1
+                    for dx,dz,sx,sz in ((0,-q/2,q,1.5),(0,q/2,q,1.5),(-q/2,0,1.5,q),(q/2,0,1.5,q)):
+                        s.add(_transformed(box((sx,2,sz),.3,2),(x+dx,j*2,z+dz)),metal=.7,rough=.35)
+            else:s.add(_transformed(box((h*.7,h*.7,h*.7),.4,2),(x,h*.35,z),angle=i*.3),metal=.55 if f=='cubes' else 0,rough=.35)
+        elif f in ('botryoid','rosette','desert'):
+            s.ell((x,h*.3,z),(7,7 if f=='botryoid' else 2,7),angle=i*.5)
+            if f!='botryoid':
+                for j in range(5):s.ell((x,h*.3+j,z),(8,1,5),angle=j*.6+i)
+        elif f=='dendrite':
+            s.rod([(0,0,0),(x,h*.5,z),(x+6,h,z)],1.3)
+            s.rod([(x,h*.5,z),(x-7,h*.8,z+5)],.8)
+        else:
+            radius=2 if f in ('needles','spray') else (3 if f in ('blades','kyanite','selenite') else 5)
+            n=4 if f in ('octa','magnetite') else sides
+            profile=[(0,0),(radius,2),(radius,h*.7),(0,h)]
+            if f in ('beryl','columns'):profile=[(0,0),(radius,1),(radius,h),(0,h)]
+            if f in ('octa','magnetite','garnet','sulfur'):profile=[(0,0),(radius*1.7,h*.5),(0,h)]
+            mesh=lathe(profile,n,smooth=False)
+            if f=='rhombo':
+                v,ix=mesh;v[:,0]+=v[:,1]*.4;v[:,3]-=v[:,4]*.4
+                v[:,3:]/=np.linalg.norm(v[:,3:],axis=1)[:,None]
+            scale=(.35,1,1) if f in ('blades','kyanite','selenite') else (1,1,1)
+            s.add(_transformed(mesh,(x,0,z),scale,angle=(i%3-1)*(.32 if f in ('spray','needles') else .12)),metal=.35,rough=.3)
+
+def _paleo(s,row):
+    key,name,L,leg,snout,f=row
+    if f in ('sabretooth','mammoth','woollyrhino','groundsloth','glyptodon','giantantler'):
+        feature={'sabretooth':'lion','mammoth':'trunk','woollyrhino':'rhino','groundsloth':'sloth','glyptodon':'armor','giantantler':'moose'}[f]
+        _mammal(s,(key,name,L,leg,4,3,feature))
+        if f=='sabretooth':
+            for z in (-4,4):s.cone((L*.79+7,leg+9,z),1.1,9,(.86,.82,.69),angle=math.pi)
+        if f=='mammoth':
+            for z in (-5,5):s.rod([(L*.79+6,leg+9,z),(L+10,leg+2,z),(L+16,leg+6,z),(L+12,leg+13,z)],1.4,(.86,.82,.69))
+        if f=='glyptodon':s.ell((0,leg+8,0),(L,16,12))
+        return
+    if f in ('dodo','moa'):
+        _bird(s,(key,name,5 if f=='dodo' else 2,5 if f=='dodo' else 20,snout,leg,f));return
+    if f in ('pterosaur','azhdarchid','diamondtail','deepjaw'):
+        s.ell((0,3,0),(10,4,4));neck=18 if f=='azhdarchid' else 6
+        s.rod([(5,4,0),(11,neck,0)],2);s.ell((13,neck,0),(5,3 if f!='deepjaw' else 6,3));s.eyes(15,neck+1,2.5,.7)
+        s.cone((16,neck,0),2.5,snout,angle=-math.pi/2)
+        for z in (-1,1):
+            s.rod([(0,4,z*3),(-4,8,z*15),(5,4,z*35)],.9)
+            s.fin([(-9,0,z*2),(-4,8,z*15),(5,4,z*35),(-10,-1,z*13)],.45)
+            s.rod([(-5,0,z*2),(-10,-7,z*4)],1)
+        if f=='pterosaur':s.cone((11,neck+1,0),3,13,angle=math.pi/2+.3)
+        if f=='diamondtail':s.rod([(-8,3,0),(-33,4,0)],.65);s.fin([(-29,4,0),(-34,8,0),(-40,4,0),(-34,0,0)],.5)
+        return
+    if f in ('plesiosaur','elasmosaur','mosasaur','ichthyosaur','armoredfish'):
+        s.ell((0,0,0),(L,8,7))
+        if f in ('plesiosaur','elasmosaur'):
+            n=45 if f=='elasmosaur' else 27
+            s.rod([(L*.6,2,0),(L*.8,8,0),(L+n,15,0)],2.5);s.ell((L+n+3,15,0),(6,3,3));s.eyes(L+n+4,16,2.7,.7)
+        else:s.ell((L*.8,1,0),(snout+6,7 if f=='armoredfish' else 4,5));s.eyes(L,3,4)
+        for x in (-L*.5,L*.4):
+            for z in (-1,1):s.ell((x,-2,z*12),(11,1.5,9),angle=-.35 if x<0 else .35)
+        s.rod([(-L*.7,0,0),(-L-18,1,0),(-L-30,4,0)],2)
+        if f=='ichthyosaur':s.fin([(-5,7,0),(1,19,0),(9,5,0)],.7)
+        if f=='armoredfish':
+            for x in (L*.4,L*.65,L*.85):s.rod([(x,-5,-5),(x,8,0),(x,-5,5)],1,(.38,.42,.4))
+        return
+    sauropod=f in ('whiptail','highshoulder','thickneck','neckspines','longneck','titan')
+    quad=sauropod or f in ('threehorn','spikefrill','boss','smallfrill','plates','shoulderspike','club','sidearmor','synapsidsail','dicynodont')
+    y=leg+8; s.ell((0,y,0),(L,10,8))
+    if sauropod:
+        neck=45 if f=='longneck' else (37 if f in ('highshoulder','titan') else 29)
+        pts=[(L*.5,y+4,0),(L*.8,y+15,0),(L+neck*.5,y+neck,0)]
+        s.rod(pts,5 if f=='thickneck' else 3);hx=L+neck*.5;hy=y+neck
+    else:hx=L*.8;hy=y+(5 if quad else 10);s.rod([(L*.5,y+3,0),(hx,hy,0)],4)
+    s.ell((hx+3,hy,0),(snout+2,5,4.5));s.eyes(hx+5,hy+2,4,.9)
+    for z in (-1,1):
+        for x in ((-L*.55,L*.5) if quad else (-L*.4,)):
+            s.rod([(x,y-3,z*5),(x-3,leg*.55,z*7),(x+2,1,z*7)],2.3)
+            s.ell((x+5,1,z*7),(5,1.6,2.5))
+        if not quad:
+            arm=3 if f in ('tyrant','bullhorn') else (15 if f in ('longclaw','spoonbill') else 9)
+            s.rod([(L*.5,y,z*5),(L*.7,y-arm*.5,z*7),(L*.9,y-arm,z*6)],1.2)
+            claws=2 if f=='tyrant' else 3
+            for j in range(claws):s.rod([(L*.9,y-arm,z*(5+j)),(L*.9+ (12 if f=='longclaw' else 3),y-arm-3,z*(5+j))],.5)
+    tail=55 if f=='whiptail' else 30
+    s.rod([(-L*.7,y,0),(-L-10,y-3,0),(-L-tail,y-1,0)],3 if f!='whiptail' else 2)
+    if f in ('threehorn','spikefrill','boss','smallfrill'):
+        s.ell((hx-4,hy+3,0),(2,10 if f!='smallfrill' else 7,11))
+        if f=='threehorn':
+            for z in (-4,4):s.cone((hx+2,hy+4,z),1.5,11,angle=-.6)
+        if f in ('threehorn','spikefrill'):s.cone((hx+snout+1,hy+3,0),1.6,10,angle=-.3)
+        if f=='spikefrill':
+            for i in range(7):s.cone((hx-4,hy+8,(-3+i)*3),1.2,8,angle=(i-3)*.22)
+        if f=='boss':s.ell((hx+6,hy+5,0),(4,3,3))
+    if f in ('plates','shoulderspike','club','sidearmor'):
+        for i in range(11):
+            x=-L*.8+i*L*.15
+            for z in (-1,1):
+                if f=='plates':s.fin([(x-3,y+7,z*2),(x,y+19-(abs(i-5)),z*2),(x+3,y+7,z*2)],.7)
+                else:s.cone((x,y+7,z*5),2,6 if f!='sidearmor' else 4,angle=z*.65)
+        if f=='club':s.ell((-L-tail,y-1,0),(6,4,7))
+        if f in ('plates','shoulderspike'):
+            for z in (-1,1):s.rod([(-L-18,y-2,z),(-L-22,y+4,z*7)],1)
+    if f in ('sailback','herbivoresail','synapsidsail'):
+        for i in range(13):
+            x=-L*.7+i*L*.12;h=7+18*math.sin(math.pi*i/12)
+            s.fin([(x-2,y+7,0),(x,y+h,0),(x+3,y+7,0)],.8)
+    if f=='neckspines':
+        for i in range(9):
+            for z in (-2,2):s.rod([(L*.5+i*3,y+7+i*2,z),(L*.5+i*3-4,y+20+i*2,z)],.7)
+    if f in ('brow','bullhorn','nosehorn','doublecrest','crosscrest','dome','tubecrest','helmet','hatchet','uprightcrest','oviraptor','gigantoraptor'):
+        if f in ('tubecrest','uprightcrest'):s.rod([(hx,hy+4,0),(hx-7,hy+14,0),(hx-18 if f=='tubecrest' else hx-5,hy+18,0)],2)
+        elif f in ('helmet','hatchet','oviraptor','gigantoraptor'):s.ell((hx,hy+7,0),(5,7,1.5),angle=.4)
+        elif f=='dome':s.ell((hx,hy+5,0),(5,5,4))
+        elif f in ('doublecrest','brow','bullhorn'):
+            for z in (-3,3):s.cone((hx,hy+4,z),2,8 if f!='brow' else 4)
+        elif f=='crosscrest':s.ell((hx,hy+6,0),(2,4,6))
+        else:s.cone((hx+8,hy+4,0),2,7)
+    if f in ('sickle','deinonychus','fourwing','archaeopteryx'):
+        for z in (-1,1):
+            s.rod([(-L*.4+6,2,z*7),(-L*.4+10,6,z*7),(-L*.4+12,3,z*7)],.7)
+            s.fin([(L*.5,y,z*5),(0,y-8,z*16),(L*.9,y-8,z*7)],.6)
+            if f=='fourwing':s.fin([(-L*.4,leg,z*5),(-L*.9,leg*.5,z*16),(-L*.2,2,z*7)],.6)
+    if f=='thumbspike':
+        for z in (-1,1):s.cone((L*.9,y-9,z*7),1.2,7,angle=-1)
+    if f in ('spoonbill','duckbill'):s.ell((hx+snout+1,hy-1,0),(5,1.8,6))
+    if f=='dicynodont':
+        for z in (-3,3):s.cone((hx+5,hy-2,z),1,5,(.85,.81,.7),angle=math.pi)
+
+def geometry(spec,color):
+    """Return ordinary renderer mesh/material parts, centred and scale bounded."""
+    family,row=RECIPES[spec.key];s=_Sculpt(color)
+    {'mammal':_mammal,'bird':_bird,'fish':_fish,'bug':_bug,'reptile':_reptile,
+     'marine':_marine,'fungus':_fungus,'mineral':_mineral,'paleo':_paleo}[family](s,row)
+    if not s.parts:raise ValueError('Unimplemented natural subject: '+spec.key)
+    xyz=np.concatenate([p[0][0][:,:3] for p in s.parts]);lo=xyz.min(0);hi=xyz.max(0)
+    center=(lo+hi)*.5;scale=62/max(hi-lo)
+    for (v,ix),t,m,r in s.parts:v[:,:3]=(v[:,:3]-center)*scale
+    return s.parts
--- before/src/decade_nature_b02_46.py
+++ after/src/decade_nature_b02_46.py
@@ -0,0 +1,728 @@
+"""Second natural-history collection: explicit anatomy, no palette permutations.
+
+Each row records a recognizable real organism or mineral and a structural recipe.
+All sculptures retain full volume during rotation; display normalization is shared.
+"""
+import math
+import numpy as np
+from calendar_catalog import ObjectSpec
+from calendar_renderer import sphere_mesh, box, lathe, _transformed
+from fruit_surface import surface_tube
+from decade_nature46 import _Sculpt, _mammal, _bird, _fish, _bug, _reptile
+
+# key, Korean name, body half-length, leg length, neck, ears, diagnostic structure
+MAMMALS=[
+ ('red_panda','레서판다',16,7,2,3,'masked_tail'),
+ ('capybara','카피바라',24,7,1,2,'capybara'),
+ ('wombat','웜뱃',20,5,1,2,'wombat'),
+ ('tasmanian_devil','태즈메이니아데빌',18,7,1,3,'devil'),
+ ('numbat','주머니개미핥기',17,6,1,3,'numbat'),
+ ('echidna','가시두더지',16,3,1,1,'echidna'),
+ ('quokka','쿼카',13,8,2,4,'quokka'),
+ ('jerboa','뛰는쥐',9,15,1,5,'jerboa'),
+ ('springhare','뜀토끼',15,16,2,6,'springhare'),
+ ('mole','두더지',18,3,1,1,'mole'),
+ ('star_nosed_mole','별코두더지',16,3,1,1,'star_nose'),
+ ('shrew','땃쥐',13,3,1,1,'shrew'),
+ ('desman','데스만',17,3,1,1,'desman'),
+ ('microbat','관박쥐',11,4,1,6,'bat'),
+ ('flying_fox','큰박쥐',16,5,2,3,'fruit_bat'),
+ ('colugo','날원숭이',19,5,1,2,'colugo'),
+ ('flying_squirrel','하늘다람쥐',14,5,1,3,'glider'),
+ ('dormouse','겨울잠쥐',12,4,1,3,'dormouse'),
+ ('chinchilla','친칠라',15,7,1,6,'chinchilla'),
+ ('guinea_pig','기니피그',17,3,1,2,'cavy'),
+ ('agouti','아구티',20,11,1,2,'agouti'),
+ ('paca','파카',22,6,1,2,'paca'),
+ ('marmot','알프스마멋',19,6,2,2,'marmot'),
+ ('prairie_dog','프레리도그',14,7,3,1,'prairie'),
+ ('mountain_beaver','산비버',18,3,1,1,'mountain_beaver'),
+ ('hamster','골든햄스터',13,3,1,2,'cheek'),
+ ('gerbil','몽골저빌',13,7,1,3,'gerbil'),
+ ('muskrat','사향쥐',18,5,1,2,'muskrat'),
+ ('nutria','뉴트리아',23,5,2,2,'nutria'),
+ ('coati','코아티',18,8,3,3,'coati'),
+ ('caracal','카라칼',23,13,3,6,'ear_tuft'),
+ ('saiga','사이가산양',23,16,5,3,'saiga'),
+]
+
+# wing span, neck, bill, legs; landmark controls are sculpted below.
+BIRDS=[
+ ('shoebill','넓적부리황새',23,14,14,17,'shoe'),
+ ('marabou','아프리카대머리황새',26,14,12,20,'throat_sac'),
+ ('frigatebird','군함조',35,4,8,3,'gular'),
+ ('blue_footed_booby','푸른발부비새',25,5,8,5,'webbed'),
+ ('gannet','가넷',29,6,10,5,'dagger'),
+ ('cormorant','가마우지',25,10,7,5,'cormorant'),
+ ('anhinga','뱀목가마우지',26,21,9,4,'anhinga'),
+ ('great_crested_grebe','뿔논병아리',16,9,6,3,'ruff'),
+ ('loon','아비',20,7,8,3,'loon'),
+ ('avocet','뒷부리장다리물떼새',17,6,13,20,'upbill'),
+ ('curlew','마도요',18,6,18,14,'downbill'),
+ ('oystercatcher','검은머리물떼새',17,3,10,8,'chisel'),
+ ('jacana','물꿩',16,4,4,12,'longtoes'),
+ ('lapwing','댕기물떼새',19,3,3,9,'plume'),
+ ('ringed_plover','흰죽지꼬마물떼새',12,2,3,5,'collar'),
+ ('sandpiper','깝작도요',14,3,6,7,'sandpiper'),
+ ('snipe','꺅도요',14,2,14,6,'snipe'),
+ ('rail_bird','뜸부기',14,4,6,9,'rail'),
+ ('coot','물닭',15,3,4,5,'shield'),
+ ('moorhen','쇠물닭',15,4,4,7,'moorhen'),
+ ('bustard','느시',25,8,4,18,'bustard'),
+ ('kori_bustard','코리느시',29,10,5,21,'whiskers'),
+ ('lyrebird','금조',16,6,3,8,'lyre'),
+ ('paradise_bird','극락조',18,3,4,5,'streamers'),
+ ('quetzal','케찰',15,3,3,4,'quetzal'),
+ ('trogon','비단날개새',14,2,2,3,'trogon'),
+ ('bee_eater','벌잡이새',17,2,8,3,'bee_eater'),
+ ('roller_bird','파랑새',20,3,5,4,'roller'),
+ ('nightjar','쏙독새',20,1,2,2,'gape'),
+ ('swift','칼새',25,1,1,1,'scythe'),
+ ('barn_owl','가면올빼미',22,1,2,5,'heart_face'),
+ ('snowy_owl','흰올빼미',24,1,2,4,'round_face'),
+]
+
+FISH=[
+ ('whale_shark','고래상어',40,11,8,14,'whale_shark'),
+ ('basking_shark','돌묵상어',39,10,7,13,'gill_slits'),
+ ('thresher_shark','환도상어',29,7,5,31,'thresher'),
+ ('goblin_shark','마귀상어',30,7,14,12,'goblin'),
+ ('frilled_shark','주름상어',43,4,4,5,'frilled'),
+ ('zebra_shark','제브라상어',32,7,4,23,'ridged_shark'),
+ ('guitar_fish','가래상어',27,4,8,12,'guitar'),
+ ('electric_ray','전기가오리',22,4,3,7,'electric_ray'),
+ ('skate','홍어',22,3,4,10,'skate'),
+ ('chimaera','은상어',26,8,5,19,'chimaera'),
+ ('gar','가아',37,5,18,9,'gar'),
+ ('arapaima','피라루쿠',39,10,5,8,'arapaima'),
+ ('arowana','아로와나',32,8,6,9,'arowana'),
+ ('bichir','폴립테루스',37,5,4,8,'bichir'),
+ ('lungfish','폐어',37,6,5,7,'lungfish'),
+ ('mudskipper','말뚝망둥어',24,6,4,8,'mudskipper'),
+ ('archerfish','물총고기',23,12,5,8,'archer'),
+ ('hatchetfish','손도끼고기',14,17,3,7,'hatchet'),
+ ('elephantnose_fish','코끼리고기',24,11,12,8,'elephantnose'),
+ ('knifefish','칼고기',38,9,4,4,'knife'),
+ ('stonefish','쑤기미',22,13,6,8,'stone'),
+ ('frogfish','씬벵이',18,17,5,7,'frogfish'),
+ ('batfish','붉은입술부치',23,5,4,9,'batfish'),
+ ('boxfish','거북복',19,12,4,5,'box'),
+ ('trumpetfish','대롱치',42,3,11,5,'trumpet'),
+ ('cornetfish','홍대치',44,3,13,12,'cornet'),
+ ('razorfish','대치',9,27,7,5,'razor'),
+ ('snipefish','실비늘치',17,13,13,7,'snipefish'),
+ ('gurnard','성대',23,9,6,11,'gurnard'),
+ ('ribbon_eel','리본장어',44,3,4,3,'ribbon_eel'),
+ ('garden_eel','정원장어',35,2,2,2,'garden_eel'),
+ ('paddlefish','주걱철갑상어',30,8,23,12,'paddle'),
+]
+
+BUGS=[
+ ('orchid_mantis','난초사마귀',25,15,17,'orchid_mantis'),
+ ('devils_flower_mantis','악마꽃사마귀',29,17,20,'devil_mantis'),
+ ('mole_cricket','땅강아지',23,7,12,'mole_cricket'),
+ ('katydid','여치',27,16,20,'katydid'),
+ ('lubber_grasshopper','루버메뚜기',28,8,17,'lubber'),
+ ('velvet_ant','벨벳개미',23,0,11,'velvet_ant'),
+ ('praying_leafhopper','뿔매미',17,10,9,'treehopper'),
+ ('lanternfly','꽃매미',22,17,11,'lantern'),
+ ('peanut_bug','땅콩머리매미',26,16,11,'peanut'),
+ ('lacewing','풀잠자리',19,21,8,'lacewing'),
+ ('antlion','개미귀신',18,0,13,'antlion'),
+ ('dobsonfly','뱀잠자리',25,23,12,'dobson'),
+ ('mayfly','하루살이',20,21,8,'mayfly'),
+ ('stonefly','강도래',24,13,10,'stonefly'),
+ ('caddisfly','날도래',20,17,9,'caddis'),
+ ('mosquito','모기',20,15,20,'mosquito'),
+ ('horsefly','등에',24,17,11,'horsefly'),
+ ('hoverfly','꽃등에',19,16,9,'hoverfly'),
+ ('robber_fly','파리매',27,17,14,'robber'),
+ ('earless_moth','박각시',26,26,9,'hawk_moth'),
+ ('atlas_moth','아틀라스나방',22,32,10,'atlas'),
+ ('luna_moth','긴꼬리산누에나방',19,26,9,'luna'),
+ ('glasswing','유리나비',18,23,8,'glasswing'),
+ ('morpho','모르포나비',21,29,9,'morpho'),
+]
+
+REPTILES=[
+ ('bearded_dragon','턱수염도마뱀',23,7,6,'beard'),
+ ('basilisk','바실리스크도마뱀',27,8,5,'basilisk'),
+ ('sailfin_lizard','돛도마뱀',31,8,6,'sailfin'),
+ ('thorny_devil','가시도마뱀',17,5,4,'thorny'),
+ ('gila_monster','독도마뱀',25,5,6,'gila'),
+ ('skink','스킹크',26,3,4,'skink'),
+ ('glass_lizard','유리도마뱀',41,2,4,'glass'),
+ ('slowworm','느린도마뱀',35,2,3,'slowworm'),
+ ('tuatara','옛도마뱀',28,7,6,'tuatara'),
+ ('draco','날도마뱀',24,6,4,'draco'),
+ ('matamata','마타마타거북',26,6,10,'matamata'),
+ ('leatherback','장수거북',31,8,5,'leatherback'),
+ ('mata_river_terrapin','돼지코거북',25,5,8,'pig_nose'),
+ ('spiny_softshell','가시자라',27,4,11,'spiny_softshell'),
+ ('gaboon_viper','가분살모사',38,6,8,'gaboon'),
+ ('horned_viper','뿔살모사',30,5,5,'horned_viper'),
+ ('vine_snake','덩굴뱀',45,2,7,'vine'),
+ ('hognose','돼지코뱀',33,4,6,'hognose'),
+ ('caecilian','무족영원',38,3,2,'caecilian'),
+ ('surinam_toad','수리남두꺼비',22,4,5,'pipa'),
+]
+
+# Entirely new invertebrate body plans; each has an explicit diagnostic recipe.
+MARINE=[
+ ('basket_star','바구니거미불가사리',23,7,'basket'),
+ ('feather_star','바다나리',25,8,'feather'),
+ ('sea_pen','바다조름',13,30,'pen'),
+ ('sea_pansy','바다팬지',24,7,'pansy'),
+ ('sea_pork','군체멍게',24,12,'colony'),
+ ('sea_squirt','멍게',17,25,'squirt'),
+ ('salp','살파',16,27,'salp'),
+ ('pyrosome','불우렁쉥이',14,34,'pyrosome'),
+ ('comb_jelly','빗해파리',18,24,'comb'),
+ ('venus_girdle','띠빗해파리',37,8,'girdle'),
+ ('portuguese_manowar','고깔해파리',27,13,'manowar'),
+ ('sea_angel','클리오네',13,26,'angel'),
+ ('sea_butterfly','바다나비',17,19,'butterfly'),
+ ('blue_dragon','푸른갯민숭달팽이',27,7,'dragon'),
+ ('spanish_dancer','스페인무희갯민숭달팽이',28,9,'dancer'),
+ ('sea_hare','군소',29,12,'hare'),
+ ('chiton','군부',26,7,'chiton'),
+ ('limpet','삿갓조개',20,17,'limpet'),
+ ('razor_clam','맛조개',11,31,'razor_clam'),
+ ('shipworm','배좀벌레조개',37,4,'shipworm'),
+ ('goose_barnacle','거북손',15,27,'barnacle'),
+ ('acorn_barnacle','따개비',18,16,'acorn'),
+ ('mantis_shrimp','갯가재',32,9,'mantis_shrimp'),
+ ('isopod','큰바다등각류',28,11,'isopod'),
+]
+
+FUNGI=[
+ ('cauliflower_fungus','꽃송이버섯',25,20,'cauliflower'),
+ ('beefsteak_fungus','소혀버섯',27,12,'beefsteak'),
+ ('dryads_saddle','털구멍장이버섯',27,15,'saddle'),
+ ('chicken_of_woods','덕다리버섯',26,16,'chicken'),
+ ('artist_conk','잔나비불로초',25,17,'conk'),
+ ('birch_polypore','자작나무버섯',23,13,'birch'),
+ ('jelly_tooth','헛바늘목이',18,19,'jelly_tooth'),
+ ('hedgehog_mushroom','턱수염버섯',22,21,'hedgehog'),
+ ('black_trumpet','뿔나팔버섯',17,29,'trumpet'),
+ ('split_gill','치마버섯',20,13,'split_gill'),
+ ('saffron_milkcap','붉은젖버섯',24,17,'milkcap'),
+ ('shaggy_parasol','큰갓버섯',26,28,'parasol'),
+ ('amanita_caesarea','달걀버섯',21,25,'egg'),
+ ('destroying_angel','흰알광대버섯',20,29,'volva'),
+ ('inkcap','두엄먹물버섯',16,28,'ink'),
+ ('blewit','민자주방망이버섯',23,18,'blewit'),
+ ('cordyceps','동충하초',19,22,'cordyceps'),
+ ('slippery_jack','비단그물버섯',23,18,'bolete'),
+ ('porcini','그물버섯',25,23,'porcini'),
+ ('birch_bolete','껄껄이그물버섯',22,27,'scaber'),
+ ('lattice_stinkhorn','바구니버섯',21,28,'lattice'),
+ ('octopus_stinkhorn','오징어버섯',25,14,'octopus'),
+ ('candlesnuff','콩꼬투리버섯',17,29,'candles'),
+ ('dead_mans_fingers','다형콩꼬투리버섯',18,27,'fingers'),
+]
+
+# Distinct mineral species / native elements, not gemstone colour varieties.
+MINERALS=[
+ ('azurite','남동석',6,24,7,'bladed_ball'),
+ ('cuprite','적동석',4,18,5,'cuprite'),
+ ('chrysocolla','규공작석',12,12,13,'crust'),
+ ('goethite','침철석',5,29,11,'stalactite'),
+ ('lepidocrocite','인철석',4,21,9,'plates'),
+ ('rutile','금홍석',4,33,9,'rutile'),
+ ('anatase','예추석',4,23,5,'bipyramid'),
+ ('brookite','판티탄석',4,26,6,'tablets'),
+ ('cassiterite','석석',4,24,7,'twins'),
+ ('sphalerite','섬아연석',3,19,9,'tetra'),
+ ('galena','방연석',4,18,7,'galena'),
+ ('chalcopyrite','황동석',4,20,8,'wedge'),
+ ('bornite','반동석',4,15,8,'massive'),
+ ('molybdenite','휘수연석',6,19,7,'hexflakes'),
+ ('wulfenite','울페나이트',4,23,8,'squareplates'),
+ ('vanadinite','바나디나이트',6,18,11,'barrels'),
+ ('apatite','인회석',6,26,7,'apatite'),
+ ('scheelite','회중석',4,20,6,'scheelite'),
+ ('celestine','천청석',4,28,7,'celestine'),
+ ('barite','중정석',4,25,9,'barite'),
+ ('strontianite','스트론튬석',4,27,12,'sprigs'),
+ ('smithsonite','능아연석',12,12,13,'bubbles'),
+ ('rhodochrosite','능망간석',4,22,6,'rhombo'),
+ ('dioptase','취동석',6,24,9,'dioptase'),
+]
+
+_TABLES=((MAMMALS,'mammal'),(BIRDS,'bird'),(FISH,'fish'),(BUGS,'bug'),
+         (REPTILES,'reptile'),(MARINE,'marine'),(FUNGI,'fungus'),(MINERALS,'mineral'))
+RECIPES={r[0]:(family,r) for table,family in _TABLES for r in table}
+COLORS={'mammal':'#AE9877','bird':'#ACBBAA','fish':'#83B1BB','bug':'#94AC80',
+        'reptile':'#A4AC7C','marine':'#ADC2B4','fungus':'#C4AD8E','mineral':'#9FBAB9'}
+SUBJECTS={k:ObjectSpec(k,r[1],'특집','decade_nature_b02_'+k,COLORS[family],1,1,25,35,
+    '고유 구조를 입체로 조형한 '+r[1]) for k,(family,r) in RECIPES.items()}
+
+def _membrane(s,root,points,tint=None):
+    s.fin([root,*points],.75,tint)
+    for p in points:s.rod([root,p],.45,tint)
+
+def mammal(s,r):
+    key,name,L,leg,neck,ear,f=r;dark=(.24,.25,.20);ivory=(.84,.79,.66)
+    if f in ('bat','fruit_bat','colugo','glider'):
+        s.ell((0,5,0),(5,10,4));s.ell((0,18,0),(4,4,3))
+        s.eyes(2,19,2.8,.7)
+        for z in (-1,1):
+            s.ell((0,22,z*2),(1.5,ear,1.5))
+            spread=30 if f=='fruit_bat' else (24 if f=='bat' else 20)
+            root=(0,10,z*3)
+            points=[(6,21,z*spread*.5),(4,18,z*spread),(-3,4,z*spread*.8),(-5,-6,z*9)]
+            _membrane(s,root,points,(.44,.42,.32) if f in ('bat','fruit_bat') else None)
+            s.rod([(-3,0,z*2),(-6,-9,z*7)],1)
+        if f=='bat':s.ell((3,18,0),(1.5,2.5,1),dark)
+        if f=='fruit_bat':s.ell((4,17,0),(4,2,2))
+        if f=='glider':s.rod([(-5,-4,0),(-5,-18,0),(-1,-25,0)],2)
+        return
+    if f in ('jerboa','springhare','quokka','prairie','marmot','chinchilla'):
+        s.ell((-2,12,0),(7 if f!='marmot' else 10,11,6))
+        s.ell((4,25,0),(5,5,4));s.eyes(6,26,3.4,.8)
+        for z in (-1,1):
+            s.ell((3,29,z*3),(2,ear,1.7))
+            s.ell((-4,5,z*5),(5,6,3));s.ell((5,1,z*5),(9 if f in ('jerboa','springhare') else 5,1.5,2))
+            s.rod([(3,18,z*4),(8,13,z*4)],1)
+        tail=29 if f in ('jerboa','springhare') else 12
+        s.rod([(-7,7,0),(-tail,1,0),(-tail-5,4,0)],.9 if f=='jerboa' else 2)
+        if f=='jerboa':s.ell((-tail-5,4,0),(3,2,2),dark)
+        if f=='chinchilla':s.ell((-12,10,0),(6,5,4))
+        return
+    generic={'masked_tail':'raccoon','capybara':'hippo','wombat':'bear','devil':'hyena',
+      'numbat':'anteater','echidna':'spines','mole':'badger','star_nose':'badger','shrew':'aardvark',
+      'desman':'otter','dormouse':'raccoon','cavy':'hippo','agouti':'gazelle','paca':'hippo',
+      'mountain_beaver':'badger','cheek':'hippo','gerbil':'wolf','muskrat':'otter','nutria':'otter',
+      'coati':'raccoon','ear_tuft':'cheetah','saiga':'gazelle'}[f]
+    _mammal(s,(key,name,L,leg,neck,ear,generic))
+    hx=L*.79;hy=leg+8+neck
+    if f in ('mole','star_nose'):
+        for z in (-1,1):
+            s.ell((L*.4,3,z*9),(5,2,5))
+            for j in range(5):s.rod([(L*.4+j,3,z*10),(L*.4+j+3,2,z*14)],.55,ivory)
+        if f=='star_nose':
+            for i in range(22):
+                a=i*math.tau/22;s.rod([(hx+9,hy-2,0),(hx+10,hy-2+math.cos(a)*4,math.sin(a)*4)],.35,(.64,.46,.38))
+    if f=='echidna':
+        s.ell((hx+9,hy-2,0),(9,1.5,1.5));s.ell((hx+17,hy-2,0),(1,1,1),dark)
+    if f=='saiga':
+        s.ell((hx+10,hy-2,0),(6,5,4));s.ell((hx+12,hy-5,0),(3,2,3))
+        for z in (-3,3):s.rod([(hx,hy+4,z),(hx-1,hy+14,z)],1.2,ivory)
+    if f=='ear_tuft':
+        for z in (-4,4):s.rod([(hx,hy+10,z),(hx-2,hy+16,z)],.65,dark)
+    if f in ('coati','desman','shrew','numbat'):
+        s.rod([(hx+6,hy,0),(hx+13,hy-1,0),(hx+17,hy+1,0)],1.4)
+    if f in ('numbat','paca','devil','masked_tail'):
+        if f=='numbat':
+            for x in range(-10,10,3):s.rod([(x,leg+8,-5),(x,leg+15,0),(x,leg+8,5)],.8,ivory)
+        if f=='paca':
+            for i in range(18):s.ell((-10+(i%6)*4,leg+7+(i//6)*2,6),(1,.65,.5),ivory)
+        if f=='devil':s.rod([(L*.35,leg+10,-6),(L*.55,leg+7,0),(L*.35,leg+10,6)],1.7,ivory)
+    if f in ('capybara','cavy','wombat','mountain_beaver','cheek'):
+        s.ell((hx+4,hy-2,0),(7,5,5));s.ell((hx+9,hy,0),(1.5,1,2),dark)
+        if f=='cheek':
+            for z in (-5,5):s.ell((hx+4,hy-1,z),(4,4,3))
+        if f=='wombat':s.add(_transformed(box((11,9,10),2,4),(hx+2,hy,0)))
+    if f in ('nutria','muskrat','gerbil','dormouse'):
+        pts=[(-L*.6,leg+7,0),(-L-12,2,0),(-L-22,3,0)]
+        s.rod(pts,1 if f!='muskrat' else 1.5)
+        if f=='nutria':
+            for z in (-1,1):s.ell((hx+9,hy-3,z),(1,2,1),(.76,.49,.25))
+    if f=='agouti':
+        for z in (-5,5):s.ell((-L*.4,leg+3,z),(6,8,4))
+
+def bird(s,r):
+    key,name,span,neck,bill,leg,f=r
+    # All birds have raised, solid spread wings and six primary flight feathers.
+    base={'heart_face':'owl','round_face':'owl','anhinga':'heron','upbill':'heron',
+          'downbill':'heron','longtoes':'heron','scythe':'forktail','streamers':'magpie',
+          'quetzal':'parrot','lyre':'pheasant','gape':'falcon'}.get(f,'albatross')

```
