"""blender -b -t 6 --factory-startup --python-exit-code 1 -P build.py -- OUTPUT [full] [quick] [all]"""
import sys,os,bpy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import kit
from kit import *
from trainer import trainer
from runway import runway
from export import export
args=sys.argv[sys.argv.index('--')+1:]
out=Path(args[0]).resolve()
full='full' in args
init()
S=bpy.context.scene
trainer();runway()
if full:
 from field import field
 field()
bpy.context.view_layer.update()
export(out)
world=B.worlds.new('Dry summer | blue bounce')
S.world=world;world.use_nodes=True
bg=world.node_tree.nodes.get('Background')
bg.inputs['Color'].default_value=(.59,.783,1,1)
bg.inputs['Strength'].default_value=.82
if full:
 # Sky gradient for camera rays only. Lighting remains calibrated to the core edition.
 nt=world.node_tree;nodes=nt.nodes
 def wire(n,a,m,b):nt.links.new(n.outputs[a],m.inputs[b])
 ray=nodes.new('ShaderNodeLightPath');mix=nodes.new('ShaderNodeMixShader')
 worldout=nodes.get('World Output')
 sky=nodes.new('ShaderNodeBackground');sep=nodes.new('ShaderNodeSeparateXYZ')
 vec=nodes.new('ShaderNodeTexCoord');scale=nodes.new('ShaderNodeMapRange')
 scale.inputs[1].default_value=.621;scale.inputs[2].default_value=1
 ramp=nodes.new('ShaderNodeValToRGB')
 ramp.color_ramp.elements[0].color=(.966,1.17,1.101,1)
 ramp.color_ramp.elements[1].color=(.186,.622,1.154,1)
 wire(vec,'Window',sep,0);wire(sep,1,scale,0);wire(scale,0,ramp,0);wire(ramp,0,sky,0)
 wire(ray,0,mix,0);wire(bg,0,mix,1);wire(sky,0,mix,2);wire(mix,0,worldout,0)
sun=B.lights.new('Honey sun','SUN');sun.energy=3.45;sun.angle=radians(6);sun.color=(1,.853,.668)
lamp=B.objects.new('Sun • 16:20',sun);S.collection.objects.link(lamp)
lamp.location=xyz((-30,-18,45))
lamp.rotation_euler=xyz((30,18,-45)).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES'
S.cycles.samples=4 if 'quick' in args else (8 if full else 10)
S.cycles.max_bounces=3;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=1
S.cycles.use_denoising=True
S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGB'
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
S.view_settings.exposure=.35
S.render.resolution_percentage=100
S.render.resolution_x=960 if 'quick' in args else 1800
S.render.resolution_y=600 if 'quick' in args else 1125
S.render.film_transparent=False
def camera(name,p,t,lens,ortho=0):
 c=B.cameras.new(name);o=B.objects.new(name,c);S.collection.objects.link(o)
 o.location=xyz(p);o.rotation_euler=xyz(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
 c.lens=lens;c.clip_end=900;c.clip_start=.09
 if ortho:c.type='ORTHO';c.ortho_scale=ortho
 return o
cams=[camera('01   /   Dawn check',(-9,37.85,6.3),(-.39,48.7,1.56),51),camera('02   /   Turnaround',(7.6,60.9,7.55),(.36,48.64,1.52),47),camera('03   /   Threshold',(58,108,110),(0,-21,0),28)]
if full:
 from field import views
 cams=views(camera,cams)
S.camera=cams[0]
for sc in B.screens:
 for ar in sc.areas:
  if ar.type=='VIEW_3D':
   sp=ar.spaces.active
   sp.shading.color_type='MATERIAL';sp.overlay.show_overlays=False
   sp.region_3d.view_perspective='CAMERA';sp.clip_end=1000
S.render.filepath='//preview/'
bpy.ops.wm.save_as_mainfile(filepath=str(out/('Field.blend' if full else 'Core.blend')),compress=True)
(out/'preview').mkdir(exist_ok=True)
for j,c in enumerate(cams,1):
 if 'all' not in args and str(j) not in args:continue
 S.camera=c;S.render.filepath=str(out/'preview'/('%02d.png'%j));bpy.ops.render.render(write_still=True)

