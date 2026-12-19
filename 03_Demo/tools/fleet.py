"""Generate alternate models for the separate five-seat arcade exhibit. Uses only this project's own source."""
import bpy,sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kit import *
import museum
from export import export
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
init()
museum.transport()
for code,y,name,col in museum.exhibits[1:]:museum.jet(code,y,name,col)
# Bodies point north in the local vehicle frame. Retain ground heights, remove the display stands.
fleet=['y12','q5','j7','j8']
for i,key in enumerate(fleet):
 c=B.collections[key]
 old=V(c['origin'])
 offset=V(((i-1.5)*17,0,0))
 c['origin']=list(offset);c['yaw']=0
 mat=Matrix.Translation(offset)@Matrix.Rotation(pi/2,4,'Z')@Matrix.Translation(-old)
 for ob in list(c.objects):
  if any(w in ob.name for w in ('plinth','collar','riser')):
   bpy.data.objects.remove(ob,do_unlink=True)
   continue
  ob.matrix_world=mat@ob.matrix_world
  ob['batch']='Hull'
  if 'static silhouette' in ob.name or 'Y • cap' in ob.name:
   d=1 if ob.matrix_world.translation.x>offset.x else -1
   ob['batch']='RotorR' if d==1 else 'RotorL'
   ob['pivot']=[2.792*d,4.5965,3.104]
 if not i:continue
 L=Layer(key+'_running');L.a=Matrix.Translation(offset)
 L.group('Gear')
 for d in [-1,0,1]:
  rad=.302 if d else .238
  x=d*[0,1.212,1.127,1.494][i]
  y=([0,.947,.932,1.212][i] if d else [0,-4.54,-3.88,-5.118][i])
  z=[0,2.169,2.116,2.296][i] if d else [0,1.78,1.746,1.836][i]
  L.beam('Fixed leg',(x*.84,y-.157,z),(x-.113,y,rad),.072,'steel',8)
  L.beam('Axle',(x-.147,y,rad),(x+.1,y,rad),rad,'rubber',16)
  L.beam('Disc',(x-.155,y,rad),(x+.112,y,rad),rad*.561,'metal',12)
  L.beam('Stud',(x-.16,y,rad),(x+.12,y,rad),rad*.259,'teal',8)
  L.beam('Diagonal',(x*.63,y+.199,z-.213),(x-.098,y,rad+.29),.039,'bone',6)
 for o in list(L.c.objects):
  c.objects.link(o);L.c.objects.unlink(o)
 B.collections.remove(L.c)
bpy.context.view_layer.update()
export(out/'project',fleet)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Fleet.blend'),compress=True)

