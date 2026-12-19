from kit import *
def runway():
 L=Layer('runway'); b=L.box
 L.group('Grass')
 b('Turf',(0,-28,-.22),(360,364,.44),'meadow')
 # Staggered mowing bands, kept clear of the aircraft and apron.
 for d in [-1,1]:
  for i in range(14):
   a=17+i*10
   b('Mown strips',(d*(a+5),-32,.002),(10,300,.004),['moss','meadow','hay','meadow','moss','meadow'][i%6])
 L.group('Runway')
 b('Shoulder',(0,-23,.026),(34,198,.108),'verge')
 b('30 x 192',(0,-23,.071),(30,192,.118),'asphalt')
 for d in [-1,1]:
  for i in range(3):
   b('Longitudinal pour',(d*(2.35+i*4.6),-23,.13),(4.57,191.98,.0006),['track','asphalt','tar'][i])
  b('Ivory edge',(d*13.87,-23,.135),(.265,191.6,.01),'paint')
  b('Gutter',(d*14.94,-23,.134),(.093,191.8,.009),'tar')
  for s in range(-113,71,6):
   b('Kerb inlay',(d*15.62,s,.083),(1.16,2.94,.006),'patch')
  for t in [-1,1]:
   y=-23+t*94.95
   b('Threshold',(0,y,.136),(27.61,.54,.012),'paint') if d==1 else None
   for j in range(5):
    b('Piano key',(d*(2.59+j*2.307),y-t*5.47,.136),(1.44,8.49,.012),'paint')
   for j in range(2):
    b('Touchdown marks',(d*(8.81+1.29*j),y-31*t,.136),(.81,5.68,.012),'paint')
   b('Aim',(d*8.7,y-48.5*t,.136),(2.67,7.91,.012),'paint')
  for s in range(-95,58,12):
   b('Reflector',(d*13.87,s,.15),(.259,.235,.027),'lamp')
 for j in range(-6,7):
  b('Dashes',(0,-23+j*11.45,.136),(.45,5.54,.012),'paint')
 # Bespoke stencil numbers, reciprocal runway 36 / 18
 for t,ds in [(1,'36'),(-1,'18')]:
  for a,char in enumerate(ds):
   for seg in {'3':'abgcd','6':'afgecd','1':'bc','8':'abcdefg'}[char]:
    u,v,w,l={'a':(0,-3.32,3.37,.74),'b':(1.313,-1.66,.74,2.46),'c':(1.313,1.66,.74,2.46),'d':(0,3.32,3.37,.74),'e':(-1.313,1.66,.74,2.46),'f':(-1.313,-1.66,.74,2.46),'g':(0,0,3.37,.74)}[seg]
    b('Designation '+char,(t*((a-.5)*4.75+u-(.84 if char=='1' else 0)),-23+t*(79.25+v),.136),(w,l,.012),'paint')

