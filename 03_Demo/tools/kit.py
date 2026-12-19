"""Five Flight | geometry library. Author coords (east, aft, up), metres."""
import bpy, bmesh, random, sys, os, math
from math import sin,cos,pi,radians,sqrt,tau
from mathutils import Vector, Matrix
from pathlib import Path
B=bpy.data
S=bpy.context.scene
V=Vector
def xyz(p): return V((p[0],-p[1],p[2]))
def linear(c):return c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
colors=dict(
 pearl='f8eed5', bone='e3d6b7', white='fff7e3',shade='b8bab1', joint='827f74',
 red='dc412a', scarlet='f35830', deep='a63425', honey='ffb332', light='ffda79',
 ink='183743', black='182632', rubber='222831', seam='354957', steel='78939b', metal='bfcecb',
 glass='235273', sky='397b93', blue='5797ad', glint='9edadd',nav='16a996',
 jade='156e70',mint='62ad9d', teal='214c52', pine='225451',
 moss='89ad6d',hay='9eb86f',meadow='95b472',soil='77995e',edge='b7c577',
 asphalt='495662',track='4c5964',tar='46525d',verge='758380',patch='65716f',paint='fff5db',
 concrete='bbbbaa',slab='c8c6b2',dust='d6cdb3',path='ecd9b1', clay='bb7650',
 roof='385963',zinc='688586', trunk='815b43',grass='69965f',leaf='478161',
 lightleaf='7eac55',cedar='346d59',lime='a7bb53',gold='efaa42',sunleaf='ffc85a',ember='d67535')
gloss={'glass','sky','blue','glint','nav'}
metallic={'steel','metal','zinc'}
emit={'lens':'ffb840','beacon':'ff4634','lamp':'fff3be','greenlamp':'51f7a1'}
colors.update(emit)
colors['deck']='769598'
M={}
def init():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 global S
 S=bpy.context.scene
 S.unit_settings.system='METRIC'
 bpy.context.preferences.filepaths.save_version=0
 for k,hexcol in colors.items():
  m=B.materials.new(k)
  c=[linear(int(hexcol[i:i+2],16)/255.) for i in [0,2,4]]+[1]
  m.diffuse_color=c
  m.use_nodes=True
  bs=m.node_tree.nodes.get('Principled BSDF')
  bs.inputs['Base Color'].default_value=c
  bs.inputs['Roughness'].default_value=.23 if k in gloss else .4 if k in metallic else .75
  bs.inputs['Metallic'].default_value=.42 if k in metallic else .1 if k in gloss else 0
  if k in emit:
   bs.inputs['Emission Color'].default_value=c
   bs.inputs['Emission Strength'].default_value=1.35
  M[k]=m

class Layer:
 def __init__(self,key,pos=(0,0,0),yaw=0):
  self.c=B.collections.new(key)
  S.collection.children.link(self.c)
  self.a=Matrix.Translation(xyz(pos)) @ Matrix.Rotation(radians(yaw),4,'Z')
  self.c['origin']=list(xyz(pos))
  self.c['yaw']=yaw
  self.node=key
  self.pivot=(0,0,0)
 def group(self,node,pivot=(0,0,0)):
  self.node=node; self.pivot=pivot
 def obj(self,n,vs,faces,color,orient=True,smooth=False):
  me=B.meshes.new(n)
  cen=sum((xyz(p) for p in vs),V())/len(vs)
  me.from_pydata([xyz(p)-cen for p in vs],[],faces)
  cs=[color]*len(faces) if isinstance(color,str) else color
  keys=list(dict.fromkeys(cs))
  for k in keys:me.materials.append(M[k])
  for f,c in zip(me.polygons,cs):f.material_index=keys.index(c);f.use_smooth=smooth
  if orient:
   bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free()
  me.update()
  ob=B.objects.new(n,me);self.c.objects.link(ob)
  ob.matrix_world=self.a @ Matrix.Translation(cen)
  ob['batch']=self.node;ob['pivot']=list(xyz(self.pivot))
  return ob
 def loft(self,n,sections,c,ends=True,orient=True):
  N=len(sections[0]);L=len(sections)
  f=[];cols=[]
  for i in range(L-1):
   for j in range(N):
    a=i*N+j;b=i*N+(j+1)%N
    f.append([a,b,b+N,a+N])
    cols.append(c(i,j) if callable(c) else c)
  if ends:
   f.extend([list(reversed(range(N))),list(range((L-1)*N,L*N))])
   cols.extend([cols[0],cols[-1]])
  return self.obj(n,[p for r in sections for p in r],f,cols,orient)
 def box(self,n,o,size,c,bevel=0,ang=0):
  x,y,z=o; a,b,h=[u/2 for u in size];r=min(a*.95,b*.95,h*.95,bevel)
  def ring(i,k):
   a1=a-i;b1=b-i
   v=[(-a1,-b1),(a1,-b1),(a1,b1),(-a1,b1)] if not r else [(-a1+r,-b1),(a1-r,-b1),(a1,-b1+r),(a1,b1-r),(a1-r,b1),(-a1+r,b1),(-a1,b1-r),(-a1,-b1+r)]
   t=radians(ang);return [(x+u*cos(t)-v*sin(t),y+v*cos(t)+u*sin(t),z+k) for u,v in v]
  rings=[ring(0,-h),ring(0,h)] if not r else [ring(r*.62,-h),ring(0,-h+r),ring(0,h-r),ring(r*.62,h)]
  return self.loft(n,rings,c)
 def sheet(self,n,points,axis,c):
  return self.loft(n,[points,[tuple(V(p)+V(axis)) for p in points]],c)
 def beam(self,n,p,q,r,c,N=10,r2=None,phase=0):
  axis=(V(q)-V(p)).normalized()
  u=axis.cross(V((0,0,1)) if abs(axis.z)<.98 else V((0,1,0))).normalized()
  v=axis.cross(u)
  def loop(pt,rad):
   return [V(pt)+rad*(cos(t*tau/N+phase)*u+sin(t*tau/N+phase)*v) for t in range(N)]
  return self.loft(n,[loop(p,r),loop(q,r if r2 is None else r2)],c)
 def post(self,n,x,y,a,b,r,c,N=12,r2=None,phase=0):
  return self.beam(n,(x,y,a),(x,y,b),r,c,N,r2,phase)
 def body(self,n,stations,c,N=16,x=0):
  return self.loft(n,[[(x+w*sin(tau*j/N),s,h+d*cos(tau*j/N)) for j in range(N)] for s,w,d,h in stations],c)
 def fin(self,n,rows,c,cx=0):
  # height, leading/trailing positions, semithickness
  return self.loft(n,[[(cx+w*u,front+(aft-front)*v,h) for u,v in [(0,0),(.74,.04),(1,.29),(.52,.81),(.15,1),(-.15,1),(-.52,.81),(-1,.29),(-.74,.04)]] for h,front,aft,w in rows],c)
 def wing(self,n,side,stations,c):
  # Airfoil at each manually chosen transverse station.
  section=[(0,0),(.027,.56),(.104,.89),(.29,1),(.56,.77),(.77,.46),(1,.045),(1,-.095),(.68,-.4),(.29,-.64),(.08,-.57),(.018,-.31)]
  return self.loft(n,[[(side*x,a+(b-a)*v,z+h*u) for v,u in section] for x,a,b,z,h in stations],c)
 def label(self,n,string,center,height,c,face='front',depth=.008):
  # Convert the bundled Bfont immediately. No live font, image or shader dependency.
  cv=B.curves.new(n,'FONT');cv.body=string;cv.align_x='CENTER';cv.align_y='CENTER'
  cv.size=height*1.4;cv.extrude=depth/2;cv.resolution_u=3;cv.space_character=1.08
  ob=B.objects.new(n,cv);self.c.objects.link(ob)
  rot={'front':Matrix.Rotation(pi/2,4,'X'),'top':Matrix.Identity(4),'left':Matrix.Rotation(-pi/2,4,'Z')@Matrix.Rotation(pi/2,4,'X'),'right':Matrix.Rotation(pi/2,4,'Z')@Matrix.Rotation(pi/2,4,'X'),'back':Matrix.Rotation(pi,4,'Z')@Matrix.Rotation(pi/2,4,'X')}[face]
  ob.matrix_world=self.a@Matrix.Translation(xyz(center))@rot
  ob['batch']=self.node;ob['pivot']=list(xyz(self.pivot))
  bpy.context.view_layer.update()
  me=B.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
  me.materials.append(M[c]);new=B.objects.new(n+'.type',me);self.c.objects.link(new)
  new.matrix_world=ob.matrix_world;new['batch']=self.node;new['pivot']=list(xyz(self.pivot))
  bpy.data.objects.remove(ob,do_unlink=True)
  return new

