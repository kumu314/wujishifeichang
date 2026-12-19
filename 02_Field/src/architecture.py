"""The east apron. Segmented bowstring roof and a twelve-sided lantern."""
from kit import *
def apron():
 L=Layer('apron');L.group('Apron');b=L.box
 b('Subgrade',(40.5,-17,.036),(47,60,.072),'verge')
 for i in range(8):
  for j in range(10):
   b('Concrete bay',(20.2+i*5.82,10-j*6,.083),(5.796,5.971,.036),'slab' if (i+j*2)%7 else 'concrete')
 for y in [-18.6,9.12]:
  b('Limit',(43,y,.111),(39,.173,.018),'paint')
 b('Taxiway',(17.17,-5,.091),(5,14,.04),'concrete')
 for i in range(3):
  x=29.54+i*12.96
  b('Lead in',(x,-6.93,.119),(.187,19,.021),'honey')
  b('Dock stop',(x,-12.412,.119),(3.349,.153,.019),'honey')
  for d in [-1,1]:
   b('Stand eye',(x+d*5.32,-5,.117),(.132,12,.015),'paint')
   b('Stand toe',(x+d*4.317,.94,.117),(2.112,.137,.015),'paint')
  b('Bay code',(x,5.009,.118),(4.619,2.664,.027),'teal')
  L.label('Bay','0'+str(i+1),(x,5.02,.151),1.538,'white','top')
 b('Connector',(38.591,2.34,.119),(34,.167,.019),'honey')
 for i in range(11):
  b('Service crossing',(59.757,-18.291+.562*i,.12),(4.38,.342,.019),'paint')
 for i in range(5):
  b('Stop line',(19.1+i*.441,-4.788,.118),(.202,10.286,.015),'honey')
 # Stripe windsock, gently falling toward the field.
 for x,y in [(20.22,-10.268),(19.72,-80.868)]:
  L.post('Mast foundation',x,y,0,.33,.543,'concrete',8)
  L.post('Mast',x,y,.33,6.34,.084,'steel',8,.058)
  L.post('Cap',x,y,6.34,6.621,.113,'lens',8)
  for d in [-1,1]:L.beam('Bridle',(x,y,5.9),(x+.553,y,5.9+d*.449),.023,'steel',6)
  # Five cloth panels.
  L.loft('Sock', [[(x+.553+i*.526,y+r*cos(j*tau/10),5.9+r*sin(j*tau/10)-.053*i**1.66) for j in range(10)] for i,r in enumerate([.454,.413,.363,.301,.244,.174])],lambda i,j: 'red' if i%2==0 else 'pearl')
def hangar():
 L=Layer('hangar',(43,-33,.101));L.group('Hangar')
 b=L.box;rod=L.beam
 b('Foundation',(0,0,.17),(24.4,17.26,.34),'concrete',.09)
 b('Apron sill',(0,8.737,.197),(19.11,1.412,.394),'steel',.039)
 b('Rear span',(0,-7.9,3.052),(23.4,.408,6.104),'pearl')
 for d in [-1,1]:
  b('Gable pier',(d*10.067,7.733,3.019),(3.26,.812,6.038),'pearl',.07)
  b('Aisle',(d*11.519,0,3.046),(.38,16.35,6.092),'bone')
  b('Wainscot',(d*11.715,0,.935),(.09,16.35,1.35),'jade')
  b('Wainscot lip',(d*11.739,0,1.69),(.13,16.41,.17),'honey')
  b('Red returns',(d*11.756,0,5.825),(.265,16.35,.377),'red')
  for i in range(6):
   s=-6.673+2.674*i
   b('Clerestory',(d*11.743,s,4.069),(.073,2.44,1.697),'teal')
   for j in [-1,1]:
    b('Side glass',(d*11.791,s+j*.571,4.068),(.05,1.084,1.465),'sky' if i%3 else 'glass')
   b('Column',(d*11.768,s-1.339,3.03),(.246,.203,5.49),'pearl')
  for x in [8.543,11.587]:
   b('Corner post',(d*x,8.197,3.059),(.314,.387,5.834),'red',.036)
  b('End stripe',(d*10.08,8.176,1.037),(2.845,.098,1.593),'jade')
  b('End pin',(d*10.08,8.201,1.859),(2.845,.106,.166),'honey')
  b('Door bar',(d*8.653,8.397,2.846),(.176,.24,5.41),'ink')
  # Sliding leaves in staggered tracks, a shaded reveal through the central opening.
  for i in range(3):
   x=d*(7.576-i*1.985)
   s=8.064-i*.121
   b('Teal door',(x,s,3.003),(2.163,.194,5.213),'teal',.042)
   b('Enamel panel',(x,s+.116,1.858),(1.906,.07,2.72),'jade')
   b('Kickplate',(x,s+.16,.723),(1.901,.033,.207),'mint')
   b('Door glass',(x,s+.107,4.264),(1.887,.084,1.18),'sky' if i!=1 else 'glass')
   for t in [-1,1]:b('Mullion',(x+t*.293,s+.16,4.264),(.042,.045,1.193),'bone')
   b('Fold seam',(x-d*.986,s+.152,3.033),(.116,.133,5.074),'steel')
  b('Handle',(d*2.949,7.996,2.17),(.062,.094,.614),'honey')
  b('Pallet',(d*3.558,-.495,.951),(1.963,2.683,1.35),'clay',.099)
  b('Glass strip',(d*10.089,8.176,4.283),(1.874,.116,1.198),'glass')
  b('Lintel lamp',(d*10.089,8.412,5.214),(1.066,.469,.14),'lamp')
  for i in range(3):
   y=9.411+i*1.157
   L.post('Cone foot',d*9.613,y,0,.093,.339,'ink',8)
   for k in range(3):L.post('Cones',d*9.613,y,.093+k*.22,.313+k*.22,.244-.066*k,'white' if k==1 else 'scarlet',8,.178-.066*k)
 b('Deep interior',(0,-7.595,2.938),(21,.121,5.289),'ink')
 b('Header',(0,8.344,5.873),(23.6,.649,.624),'red',.07)
 b('Brass lip',(0,8.672,5.71),(22.966,.085,.146),'honey')
 def crown(x):return 6.11+3.537*(1-(x/12.023)**2)
 xs=[-12.023+i*24.046/16 for i in range(17)]
 for d in [-1,1]:
  L.sheet('Gable vault',[(x,d*8.155,crown(x)) for x in xs],(0,-d*.212,0),'pearl')
  for i in range(9):
   x=4.361+i*.618
   b('Gable louvre',(d*x,8.277,6.848),(.313,.177,1.145-i*.098),'zinc')
  for i in range(2):
   pts=[(d*x,8.316,h-i*.474) for x,h in [(1.403,8.352),(3.689,8.352),(3.103,7.996),(1.662,7.996)]]
   L.sheet('Pair of wings',pts,(0,.091,0),'red')
 L.label('Bay 05','05',(0,8.352,7.89),1.522,'teal','front',.089)
 for i,(x,t) in enumerate(zip(xs,xs[1:])):
  L.sheet('Vault • zinc',[(x,-8.665,crown(x)),(x,8.665,crown(x)),(t,8.665,crown(t)),(t,-8.665,crown(t))],(0,0,.167),'roof' if i%4 else 'teal')
  for d in [-1,1]:
   rod('Fascia',(x,d*8.69,crown(x)+.096),(t,d*8.69,crown(t)+.096),.161,'red',8)
  for j in range(7):
   s=-8.09+j*2.694
   rod('Standing seam',(x,s,crown(x)+.163),(t,s,crown(t)+.163),.052,'zinc',5)
  if 4<=i<=11 and (i<6 or i>9):
   for s in [-4.041,1.347,4.041]:
    L.sheet('Roof light',[(x,s-1.07,crown(x)+.18),(x,s+1.07,crown(x)+.18),(t,s+1.07,crown(t)+.18),(t,s-1.07,crown(t)+.18)],(0,0,.065),'blue')
 # Side workshop + louvred utility pod
 b('Office wing',(14.627,2.277,1.622),(5.849,10.46,3.234),'bone',.136)
 b('Office brim',(14.631,2.289,3.284),(6.333,11.04,.31),'teal',.077)
 b('Office fascia',(14.631,7.923,3.26),(6.264,.23,.246),'honey')
 b('Personnel door',(13.278,7.568,1.301),(1.408,.187,2.518),'jade')
 b('Office glazing',(15.814,7.555,1.808),(2.517,.19,1.53),'glass')
 L.label('Office mark','05',(13.278,7.687,1.689),.444,'white','front')
 for i in range(3):b('Mullion',(14.995+i*.82,7.666,1.814),(.059,.071,1.546),'pearl')
def tower():
 L=Layer('tower',(25,-52,0));L.group('ControlTower')
 b=L.box;rod=L.beam
 def drum(n,a,z,r,c,t=None):L.post(n,0,0,a,z,r,c,12,t,pi/12)
 drum('Step',0,.317,4.986,'concrete')
 drum('Plinth',.317,.596,4.634,'bone')
 drum('Skirt',.596,1.355,3.403,'teal')
 drum('Flared shaft',1.355,3.07,3.403,'pearl',2.589)
 drum('Arrow shaft',3.07,10.906,2.589,'pearl',2.069)
 drum('Base band',3.014,3.44,2.632,'red',2.601)
 drum('Underside',10.716,11.833,2.197,'jade',4.207)
 drum('Gallery',11.823,12.069,4.398,'ink')
 drum('Apron lip',12.067,12.281,4.363,'bone')
 drum('Lantern sill',12.262,12.984,3.028,'red',3.211)
 drum('Gold sill',12.962,13.064,3.227,'honey')
 drum('Panoramic cab',13.049,15.491,3.213,lambda i,j:['glass','sky','glass','glass','sky','blue','glass','sky','sky','glass','glass','sky'][j],3.768)
 drum('Deep cornice',15.453,15.702,4.274,'ink')
 drum('Rain rim',15.696,16.044,4.346,'red',4.162)
 drum('Roof',16.035,16.481,4.175,'pearl',2.252)
 drum('Crown',16.469,16.719,2.265,'teal')
 for j in range(12):
  a=tau*j/12+pi/12
  def at(r,h,t=a):return (r*cos(t),r*sin(t),h)
  rod('Blue mullion',at(3.217,13.04),at(3.77,15.52),.088,'teal',6)
  rod('Railing post',at(4.207,12.237),at(4.207,13.163),.046,'ink',6)
  for z in [12.69,13.166]:rod('Railing',at(4.207,z),at(4.207,z,a+pi/6),.047,'ink',6)
  for j2 in [0,1]:
   x=a+j2*pi/12
   L.sheet('Signal check',[at(2.262,9.008,x),at(2.262,9.008,x+pi/12),at(2.227,9.586,x+pi/12),at(2.227,9.586,x)],at(.029,0,x+.12),'red' if j2 else 'white')
   L.sheet('Signal check',[at(2.228,9.592,x),at(2.228,9.592,x+pi/12),at(2.191,10.177,x+pi/12),at(2.191,10.177,x)],at(.029,0,x+.12),'white' if j2 else 'red')
 for d in [-1,1]:
  for i in range(4):
   z=4.36+i*1.19
   x=d*(2.43-i*.079)
   b('Stairwell glass',(x,0,z),(.109,.876,.817),'sky',.032)
  b('Red fin',(d*1.49,1.744,6.194),(.266,.585,5.473),'red',.045)
 b('Shield',(0,2.387,6.209),(2.179,.462,3.639),'teal',.104)
 L.label('Tower','05',(0,2.661,6.371),1.06,'white','front',.032)
 b('Shield stripe',(0,2.671,5.35),(1.614,.045,.162),'honey')
 b('Lobby door',(0,3.19,1.763),(1.973,.437,2.357),'glass',.047)
 b('Canopy',(0,3.43,3.009),(3.007,1.709,.184),'red',.041)
 for j in range(6):
  L.post('Signal mast',-.4,0,16.701+j*.666,17.369+j*.666,.148-j*.014,'red' if j%2 else 'pearl',8)
 L.post('Aviation red',-.4,0,20.71,21.074,.163,'beacon',10)
 L.post('Radome base',1.339,.34,16.707,17.37,.399,'ink')
 for i,(r,r2) in enumerate([(.389,.702),(.702,.706),(.706,.558),(.558,.159)]):
  L.post('Radome',1.339,.34,17.347+i*.338,17.685+i*.338,r,'pearl',10,r2)

