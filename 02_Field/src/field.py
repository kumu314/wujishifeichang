from kit import *
from architecture import apron,hangar,tower
from museum import museum
def lighting():
 L=Layer('lights');L.group('EdgeLights')
 for d in [-1,1]:
  for j in range(17):
   x=d*16.335;y=66-11*j
   if d==1 and -11<y<3:continue
   L.post('Light plinth',x,y,.078,.155,.364,'ink',8,.309)
   L.post('Light stem',x,y,.149,.452,.102,'honey',8)
   L.post('Light shade',x,y,.437,.536,.201,'teal',8)
   L.post('Light dome',x,y,.524,.732,.154,'lens' if j not in [0,16] else 'greenlamp',8,.106)
  for j in range(4):
   x=d*(5.7+j*2.177)
   for y,c in [(74.48,'greenlamp'),(-120.48,'beacon')]:
    L.post('Threshold rim',x,y,.08,.244,.234,'teal',8)
    L.post('Threshold lens',x,y,.244,.411,.161,c,8,.136)
 for x,y in [(21,-20),(59,11),(61,-13),(-24,14),(-24,-80)]:
  L.post('Standard',x,y,.077,6.7,.121,'teal',8,.073)
  L.box('LED hood',(x,y,6.761),(1.712,.483,.186),'ink')
  L.box('Lens',(x,y,6.659),(1.599,.454,.078),'lamp')
def trees():
 r=random.Random(4957)
 L=Layer('trees');L.group('Trees')
 def crown(x,y,z,w,h,col,detail):
  # Hand-jittered closed, triangulated rings avoid an identical canopy silhouette.
  n=6 if detail else 5
  a=r.random()*tau
  vs=[(x,y,z-h*.37)]
  for i,(height,rad) in enumerate([(-.231,.798),(.057,1),(.337,.677)]):
   for k in range(n):
    t=a+(k+i*.437)*tau/n;rr=rad*w*r.uniform(.85,1.152)
    vs.append((x+rr*cos(t),y+rr*sin(t),z+(height+r.uniform(-.08,.08))*h))
  vs.append((x+w*.14,y-w*.1,z+h*.511))
  f=[]
  for j in range(n):
   u=1+j;v=1+(j+1)%n
   f.extend([(0,v,u),(u,v,u+n),(v,v+n,u+n),(u+n,v+n,u+2*n),(v+n,v+2*n,u+2*n),(u+2*n,v+2*n,len(vs)-1)])
  L.obj('Crown',vs,f,col)
 def tree(x,y,h,detail=True):
  col=r.choice(['cedar','leaf','lightleaf','lime','lightleaf','grass','cedar','leaf','gold'])
  L.post('Trunk',x,y,0,h*.66,h*.047,'trunk',7,h*.026)
  if detail:
   a=r.random()*tau
   dx=h*.227*cos(a);dy=h*.227*sin(a)
   L.beam('Bough',(x,y,h*.265),(x+dx,y+dy,h*.558),h*.028,'trunk',6,h*.019)
   crown(x+dx,y+dy,h*.592,h*.212,h*.448,col,False)
   crown(x-dx*.655,y-dy*.655,h*.562,h*.266,h*.414,col,False)
  crown(x,y,h*.665,h*r.uniform(.234,.39),h*.712,col,detail)
 for x,y in [(-20,24),(-28,21),(-36,20),(-49,12),(-52,-1),(-52,-13),(-53,-23),(-52,-30),(-54,-48),(-51,-61),(-51,-72),(-50,-80),(-36,-84),(-27,-85),(23,16),(31,19),(45,18),(55,17),(64,12),(67,2),(68,-12),(67,-25),(66,-40),(60,-51),(46,-50),(36,-51),(33,-61),(24,-63),(35,-65)]:
  tree(x,y,r.uniform(4.2,8.7))
 for d in [-1,1]:
  for j in range(32):
   s=r.uniform(-122,57)
   x=d*r.uniform(73,83)
   tree(x,s,r.uniform(5.0,11.9),False)
  for j in range(11):
   x=d*r.uniform(22,49);y=r.uniform(-113,-89)
   tree(x,y,r.uniform(3.9,8.1),False)
  for j in range(9):
   x=d*r.uniform(22,54);y=r.uniform(29,65)
   tree(x,y,r.uniform(3.2,7.8),False)
  for x,y in [(57,-48),(44,17),(52,18),(69,-20),(55,-54),(52,-51),(52,-65),(42,-83)]:
   for j in range(5):crown(x*d+j*1.183,y+r.uniform(-.46,.46),.532,1.21,1.894,r.choice(['grass','leaf','lightleaf']),False)
 # Distant framing on the sides, clear of the prototype's northern hills and path.
 for d in [-1,1]:
  for j in range(6):
   x=d*r.uniform(124,139);y=-119+42*j
   crown(x,y,-4,36,r.uniform(28,57),r.choice(['grass','soil','moss']),False)
def signs():
 L=Layer('signs');L.group('FieldSigns')
 for d,y,text in [(1,29,'36'),(-1,18,'A'),(1,-17,'B'),(-1,-36,'05'),(1,-71,'18'),(-1,-92,'B')]:
  x=d*18.939
  for u in [-.64,.64]:L.post('Stake',x+u,y,0,.672,.081,'steel',6)
  L.box('Case',(x,y,.831),(2.38,.368,1.235),'ink',.065)
  L.box('Panel',(x,y+.193,.832),(2.18,.046,1.036),'honey' if len(text)==1 else 'red')
  L.label('Marker',text,(x,y+.233,.866),.702,'ink' if len(text)==1 else 'white','front')
 for y in [-10.5,-33.5,-56.5]:
  for x in [-43,-39,-35,-31]:
   L.box('Box hedge',(x,y,.361),(3.738,.786,.714),'leaf',.137)
   L.box('New growth',(x,y,.717),(3.386,.676,.214),'lightleaf',.076)
def service():
 L=Layer('ground_service',(50.67,-21.47,.101));L.group('GroundService')
 b=L.box;rod=L.beam
 # Low apron tractor and two matching baggage wagons. No moving or collision parts.
 for j,x in enumerate([0,3.52,6.716]):
  w=3.017 if not j else 2.588
  b('Chassis',(x,0,.472),(w,1.393,.343),'ink',.062)
  b('Brass body',(x,0,.745),(w+.041,1.436,.326),'honey',.067)
  for d in [-1,1]:
   for t in [-1,1]:
    u=x+t*(w/2-.486)
    rod('Tyre',(u,d*.591,.332),(u,d*.788,.332),.332,'rubber',10)
    rod('Hub',(u,d*.767,.332),(u,d*.799,.332),.173,'metal',10)
  if j:
   rod('Tow link',(x-2.196,0,.384),(x-1.237,0,.384),.063,'steel',6)
   b('Cargo box',(x,0,1.17),(2.54,1.362,.61),'jade',.08)
   b('Upper rail',(x,0,1.48),(2.576,1.431,.087),'pearl')
   for k in [-1,0,1]:b('Rib',(x+.848*k,0,1.154),(.067,1.394,.616),'mint')
  else:
   b('Bonnet',(-.84,0,.994),(1.267,1.37,.426),'honey',.084)
   b('Front grille',(-1.483,0,.979),(.028,.85,.253),'ink')
   for d in [-1,1]:b('Headlamp',(-1.486,d*.545,.964),(.056,.145,.126),'lamp')
   b('Cab',(.5,0,1.437),(1.287,1.27,1.106),'glass',.095)
   b('Canopy',(.5,0,2.041),(1.5,1.479,.18),'pearl',.071)
   for d in [-1,1]:b('Pillar',(.502+d*.609,0,1.421),(.091,1.304,1.116),'honey')
   L.post('Beacon',.511,0,2.133,2.334,.13,'lens',8)
def field():
 apron();hangar();tower();lighting();trees();signs();museum();service()
def views(cam,core):
 # Camera only. The active trainer always stays at the prototype spawn.
 return [cam('01  /  Departure',(-8.1,61.14,4.63),(-.26,48.823,3.19),42),
         cam('02  /  Five Flight',(115,43,146),(1,-23,.712),51,218),
         cam('03  /  West gallery',(23,5,47),(-36.36,-33.26,2.02),34,102),
         cam('04  /  Lantern', (8.2,9.154,15.48),(35.98,-33.56,7.644),36),
         cam('05  /  Transport',(-12,14,9.47),(-37.24,-.19,1.72),37),
         cam('06  /  Three profiles',(-10.14,-16.5,23.793),(-36.87,-45.165,1.842),45,57)]

