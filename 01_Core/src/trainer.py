"""Lin Cheng · 06   /   a fictional school livery, not a surveyed aircraft."""
from kit import *
def trainer():
 L=Layer('trainer',(0,49,1.73))
 b=L.box; rod=L.beam
 L.group('Body')
 # A flared circular cowl leading to a slim, rising rear fuselage.
 fs=[(-2.55,.544,.544,-.005),(-2.29,.522,.554,-.018),(-1.79,.519,.574,-.027),(-.94,.534,.586,-.031),(.08,.513,.563,-.016),(.83,.47,.498,.024),(1.36,.414,.439,.054),(2.20,.31,.339,.087),(2.97,.226,.262,.112),(3.64,.169,.214,.134),(4.21,.113,.151,.147),(4.48,.078,.101,.186),(4.64,.022,.041,.23)]
 N=24
 L.body('01 • hand loft / keel',fs,lambda i,j: 'bone' if 9<=j<=14 else 'pearl',N)
 L.body('02 • enamel barrel',[(-3.398,.457,.457,0),(-3.34,.531,.531,0),(-3.19,.573,.573,0),(-2.71,.574,.574,0),(-2.61,.547,.547,0),(-2.54,.544,.544,-.005)],lambda i,j: ['scarlet','red','red','deep','pearl'][i],N)
 L.body('03 • rolled lip',[(-3.413,.458,.458,0),(-3.37,.511,.511,0),(-3.331,.535,.535,0)],'scarlet',N)
 rod('04 • recessed face',(0,-3.435,0),(0,-3.407,0),.428,'black',24)
 for j in range(14):
  a=j*tau/14
  rod('05 • inset vane',(.205*cos(a),-3.442,.205*sin(a)),(.397*cos(a+.11),-3.442,.397*sin(a+.11)),.027,'seam',5,.012)
 rod('06 • spindle',(0,-3.455,0),(0,-3.56,0),.15,'steel',16)
 L.body('07 • barrel pinstripe',[(-2.782,.577,.577,0),(-2.719,.577,.577,0)],'honey',N)
 L.body('08 • clasp',[(-2.598,.552,.552,0),(-2.56,.552,.552,0)],'steel',N)
 # Ribbon follows the faceted hull exactly. Two fine gaps read at a distance.
 for side in [-1,1]:
  def wrap(st,hi):
   s,w,d,h=st;t=(hi-h)/d
   k=math.acos(t)*N/tau;j=int(k)
   a1=j*tau/N;a2=(j+1)*tau/N
   m=(t-cos(a1))/(cos(a2)-cos(a1))
   return (side*((sin(a1)*(1-m)+m*sin(a2))*w+.012),s,hi)
  for ix in range(10):
   for low,high,col in [(0,.14,'red'),(-.070,-.029,'honey')]:
    rings=[]
    for i in [ix,ix+1]:
     z=[.001,-.008,-.018,-.012,.0,.026,.046,.092,.132,.153,.16][i]
     k=[1,1,1,1,1,1,.94,.85,.68,.53,.24][i]
     p=wrap(fs[i],z+low*k);q=wrap(fs[i],z+high*k)
     rings.append([p,q,(q[0]-side*.015,q[1],q[2]),(p[0]-side*.015,p[1],p[2])])
    L.loft('09 • swallow stripe',rings,col)
  for j in range(5):
   x=side*(.514+.014*j/4)
   b('10 • gill',(x,-2.35+j*.093,-.109),(.024,.038,.154),'teal',.008,0)
  for y in [-3.16,-2.833]:
   for z in [-.24,0,.24]:
    x=side*(.57**2-z**2)**.5
    rod('11 • catch',(x,y,z),(x+side*.012,y,z),.019,'metal',8)
  rod('12 • sill',(side*.38,-1.73,.36),(side*.38,.7,.33),.035,'bone',8)
  b('13 • step',(side*.63,.69,-.455),(.26,.135,.038),'steel',.015)
  rod('13 • step stay',(side*.36,.61,-.262),(side*.61,.68,-.46),.021,'steel')
  L.body('14 • fairing',[(-2.97,.079,.081,-.522),(-2.78,.12,.108,-.539),(-2.49,.075,.056,-.521)],'deep',10,side*.135)
 L.group('Wing')
 sections=[(.32,-1.81,.48,-.292,.21),(.64,-1.794,.443,-.29,.208),(1.31,-1.764,.376,-.29,.19),(1.36,-1.756,.369,-.286,.188),(3.72,-1.486,-.024,-.017,.124),(4.08,-1.439,-.089,.024,.112),(4.17,-1.428,-.106,.034,.109),(4.31,-1.41,-.131,.05,.107),(4.42,-1.398,-.151,.063,.104),(4.91,-1.333,-.24,.119,.093),(5.028,-1.278,-.32,.132,.076),(5.09,-1.12,-.536,.14,.044)]
 for d in [-1,1]:
  L.wing('20 • cranked mainplane',d,sections,lambda i,j: ('pearl' if j<7 else 'bone') if i in [0,1,3,4,6] else {2:'shade',5:'honey',7:'red',8:'red',9:'red',10:'scarlet'}[i])
  L.wing('21 • root fillet',d,[(.31,-1.85,.87,-.278,.31),(.6,-1.76,.529,-.29,.218),(.83,-1.53,.35,-.29,.2)],'pearl')
  for x0,x1 in [(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,9)]:
   def seam(i,pct):
    x,a,e,z,h=sections[i];return (d*x,a+(e-a)*pct,z+h*(.46+(pct-.77)*(-.415/.23))+.005)
   rod('22 • trailing seam',seam(x0,.78),seam(x1,.78),.009,'joint' if x0<7 else 'deep',5)
  rod('23 • tip lens',(d*5.066,-1.097,.149),(d*5.066,-.92,.149),.023,'beacon' if d<0 else 'greenlamp',8)
  # Stepped anti-slip boards on each inner wing.
  for i in range(11):
   t=.31+i*.059
   h=(-.288+.202*(1-.23*(t-.29)/.27) if t<.56 else -.288+.202*(.77-1.51*(t-.56)))+.009
   b('24 • tread',(d*.94,-1.783+2.19*t,h),(.265,.094,.017),'seam' if i!=10 else 'honey',.004)
  # Sunburst wing insignia drawn in the plane of the dihedral.
  x=3.216
  for r,h,col in [(.371,.012,'teal'),(.308,.016,'white'),(.238,.020,'red'),(.144,.024,'honey')]:
   # Map each vertex to the loft rather than floating a horizontal decal.
   def on_wing(a):
    xx=x+r*cos(a);y=-.928+r*sin(a);t=(xx-1.36)/(3.72-1.36)
    u=(y+1.756-.27*t)/(2.125-.663*t)
    v=(.89+(u-.104)*.11/.186 if u<.29 else 1-(u-.29)*.23/.27 if u<.56 else .77-(u-.56)*.31/.21)
    return (d*xx,y,-.286+.269*t+(.188-.064*t)*v+h)
   # a central fan keeps the decal inside the foil curvature
   ring=[on_wing(j*tau/24) for j in range(24)]
   ctr=(d*x,-.928,.048+h)
   for j in range(24):
    L.sheet('25 • academy disc',[ctr,ring[j],ring[(j+1)%24]],(0,0,-.004),col)
 L.group('Canopy')
 # Sloped windscreen, two distinct cockpits, raised after hood.
 hood=[(-1.97,.277,.373,.43),(-1.84,.352,.367,.592),(-1.496,.397,.368,.92),(-1.32,.401,.365,.969),(-.85,.41,.36,.992),(-.672,.413,.355,.989),(-.575,.414,.355,.988),(-.23,.414,.351,.998),(.023,.409,.349,1.007),(.128,.407,.347,1.003),(.59,.381,.342,.976),(.766,.365,.341,.947),(1.05,.328,.337,.79),(1.425,.233,.33,.544),(1.65,.119,.359,.415)]
 def arc(st,extra=0):
  s,w,base,top=st
  return [((w+extra)*x,s,base+(top-base+extra)*z) for x,z in [(-1,0),(-.951,.48),(-.81,.76),(-.55,.935),(-.26,.998),(0,1),(.26,.998),(.55,.935),(.81,.76),(.951,.48),(1,0),(0,-.1)]]
 L.loft('30 • tandem blue',list(map(arc,hood)),lambda i,j:'ink' if j>=10 else ('glint' if (i in [1,3,9] and j==2) or (i==11 and j==7) else ['glass','glass','sky','blue','sky','sky','blue','sky','glass','glass'][j]))
 for i in [2,5,8,11,13]:
  s,w,u,h=hood[i];a=arc((s-.027,w,u,h),.012);aa=arc((s+.027,w,u,h),.012)
  for j in range(10):rod('31 • hood bow',a[j],a[j+1],.025,'pearl' if i not in [5,11] else 'metal',7)
 for side in [-1,1]:
  for i in range(len(hood)-1):
   rod('32 • silver rail',arc(hood[i])[0 if side<0 else 10],arc(hood[i+1])[0 if side<0 else 10],.028,'bone',7)
 for i in range(1,len(hood)-1):
  rod('33 • crown',arc(hood[i])[5],arc(hood[i+1])[5],.014,'metal',6)
 L.group('Tail')
 for d in [-1,1]:
  L.wing('40 • horizontal tail',d,[(.055,3.027,4.172,.18,.091),(.36,3.09,4.183,.184,.086),(1.27,3.28,4.063,.203,.062),(1.33,3.291,4.054,.204,.061),(1.565,3.345,4.02,.209,.051),(1.65,3.437,3.933,.214,.038)],lambda i,j:['pearl','pearl','honey','red','red'][i])
  rod('41 • stabilizer line',(d*.29,3.92,.232),(d*1.578,3.849,.239),.008,'joint',6)
 fin=[(.229,1.81,4.56,.105),(.391,2.38,4.548,.106),(.52,3.10,4.523,.101),(.665,3.302,4.494,.095),(.734,3.34,4.479,.091),(1.107,3.56,4.393,.076),(1.234,3.62,4.36,.07),(1.304,3.692,4.314,.056),(1.34,3.77,4.246,.038)]
 L.fin('42 • swept pennant',fin,lambda i,j:['pearl','pearl','pearl','honey','red','red','red','scarlet'][i])
 for d in [-1,1]:
  # white twin chevron on the red fin
  for i in range(2):
   z=.824+i*.143
   L.sheet('43 • winglet graphic',[(d*.083,y,h) for y,h in [(3.665,z+.045),(4.16,z+.045),(4.065,z-.044),(3.811,z-.044)]],(d*.005,0,0),'white')
  rod('44 • rudder line',(d*.048,4.23,.41),(d*.042,4.14,1.244),.009,'deep',6)
 rod('45 • aerial',(0,1.684,.37),(0,1.885,.866),.029,'seam',8,.012)
 rod('46 • tail lamp',(0,4.585,.24),(0,4.631,.24),.027,'lamp',8)
 L.group('Gear')
 def wheel(x,s,r,w):
  z=-1.6+r
  def ring(t,rad):return [(x+t,s+rad*cos(j*tau/20),z+rad*sin(j*tau/20)) for j in range(20)]
  L.loft('50 • balloon tyre',[ring(t*w,k*r) for t,k in [(-.5,.71),(-.42,.9),(-.25,1),(.25,1),(.42,.9),(.5,.71)]],'rubber')
  for side in [-1,1]:
   for rad,ext,col in [(.62,.53,'metal'),(.486,.55,'teal'),(.268,.57,'steel'),(.139,.6,'honey')]:
    rod('51 • recessed hub',(x,s,z),(x+side*ext*w,s,z),r*rad,col,14)
  return z
 for d in [-1,1]:
  x=d*1.435;y=.088;z=wheel(x,y,.296,.172)
  rod('52 • leg',(x-d*.14,y,z),(x-d*.18,-.125,-.338),.061,'steel',10)
  rod('53 • spring',(x-d*.153,.016,-.927),(x-d*.191,-.125,-.355),.081,'bone',10)
  rod('54 • axle',(x-d*.174,y,z),(x,y,z),.059,'metal')
  rod('55 • diagonal',(x-d*.155,.0,-.955),(x-d*.65,-.35,-.379),.031,'steel')
  L.sheet('56 • spat',[(x-d*.22,s,h) for s,h in [(-.36,-.35),(.049,-.36),(.124,-1.022),(-.106,-1.106)]],(.026*d,0,0),'pearl')
 z=wheel(0,-2.34,.228,.134)
 rod('57 • front oleo',(0,-2.163,-.446),(0,-2.425,-1.14),.064,'metal')
 rod('58 • nose brace',(0,-1.834,-.461),(0,-2.385,-1.043),.038,'steel')
 for d in [-1,1]:
  rod('59 • fork',(d*.087,-2.34,z),(d*.077,-2.426,-1.101),.033,'steel')
  rod('59 • fork bridge',(d*.086,-2.427,-1.11),(0,-2.427,-1.11),.04,'steel')
 L.group('Prop',(0,-3.566,0))
 L.body('60 • spinner',[(-3.82,.029,.029,0),(-3.797,.1,.1,0),(-3.697,.185,.185,0),(-3.622,.202,.202,0),(-3.566,.207,.207,0),(-3.5,.199,.199,0)],lambda i,j:['scarlet','red','red','pearl','red'][i],20)
 for t in [radians(28),radians(208)]:
  def section(r,width,sweep,twist):
   return [((sweep+width*a)*cos(t)+r*sin(t),-3.555+twist*a+.024*b,-(sweep+width*a)*sin(t)+r*cos(t)) for a,b in [(-1,0),(-.29,1),(.65,.72),(1,0),(.48,-.47),(-.56,-.56)]]
  L.loft('61 • scimitar blade',[section(*row) for row in [(.12,.042,0,.027),(.295,.072,0,.038),(.59,.108,-.006,.042),(.945,.095,-.038,.024),(1.012,.089,-.054,.018),(1.06,.081,-.068,.015),(1.164,.068,-.085,.013),(1.197,.04,-.096,.011)]],lambda i,j:['steel','black','black','pearl','black','honey','honey'][i])

