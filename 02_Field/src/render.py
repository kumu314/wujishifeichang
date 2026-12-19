"""Re-render selected cameras of a saved Blender file without rebuilding geometry."""
import bpy,sys
from pathlib import Path
S=bpy.context.scene
args=sys.argv[sys.argv.index('--')+1:]
out=Path(args[0]).resolve()
out.mkdir(exist_ok=True,parents=True)
S.render.resolution_x=1800
S.render.resolution_y=1125
S.render.resolution_percentage=100
S.cycles.samples=5
S.cycles.use_denoising=True
print('EDITABLE',[(c.name,len(c.objects)) for c in S.collection.children],flush=True)
cams=[ob for ob in S.objects if ob.type=='CAMERA']
if 'gallery' in bpy.data.collections: cams=[ob for ob in cams if '  /  ' in ob.name and '   /' not in ob.name]
for i,c in enumerate(sorted(cams,key=lambda ob:ob.name),1):
 if len(args)>1 and str(i) not in args[1:]:continue
 S.camera=c
 S.render.filepath=str(out/('%02d.png'%i))
 bpy.ops.render.render(write_still=True)
 print('RENDERED',c.name,S.render.filepath,flush=True)

