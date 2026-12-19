"""Batch evaluated Blender geometry by collection and batch tag, no external modules."""
import bpy,struct,json,sys
from mathutils import Vector,Matrix
from pathlib import Path
from collections import defaultdict
def export(out,vehicles=None):
 out=Path(out);(out/'assets').mkdir(exist_ok=True,parents=True);(out/'parts').mkdir(exist_ok=True)
 flip=Matrix.Rotation(-1.5707963267948966,4,'X')
 dg=bpy.context.evaluated_depsgraph_get()
 data={}
 for layer in bpy.context.scene.collection.children:
  if 'origin' not in layer or (vehicles and layer.name not in vehicles): continue
  batches={}
  off=Vector(layer['origin']) if vehicles or layer.name=='trainer' else Vector()
  for src in layer.objects:
   if src.type!='MESH' or src.hide_render:continue
   ob=src.evaluated_get(dg);me=ob.to_mesh();me.calc_loop_triangles()
   node=src.get('batch',layer.name)
   pivot=Vector(src.get('pivot',(0,0,0))) if vehicles or layer.name=='trainer' else Vector(layer['origin'])
   if node not in batches:batches[node]=(flip@pivot,defaultdict(list))
   world=flip@Matrix.Translation(-pivot-off)@ob.matrix_world
   norm=world.to_3x3().inverted().transposed()
   cache=[tuple(round(a,6) for a in world@v.co) for v in me.vertices]
   for tri in me.loop_triangles:
    if tri.area<1e-10:continue
    mat=me.materials[tri.material_index]
    batches[node][1][mat.name].append(([cache[i] for i in tri.vertices],tuple(round(a,6) for a in (norm@tri.normal).normalized())))
   ob.to_mesh_clear()
  data[layer.name]=batches
 def glb(name,ls):
  buf=bytearray();g=dict(asset={'version':'2.0','generator':'FiveFlight / Blender mesh packer'},scenes=[dict(name=name.stem,nodes=[])],scene=0,nodes=[],meshes=[],materials=[],buffers=[],bufferViews=[],accessors=[])
  def block(raw,target,kind,tp,count,bounds=None):
   while len(buf)%4:buf.append(0)
   a=dict(bufferView=len(g['bufferViews']),componentType=tp,count=count,type=kind)
   if bounds:a.update(min=bounds[0],max=bounds[1])
   g['bufferViews'].append(dict(buffer=0,byteLength=len(raw),byteOffset=len(buf),target=target))
   g['accessors'].append(a);buf.extend(raw)
   return len(g['accessors'])-1
  mats={}
  for k in ls:
   for tag,(pivot,parts) in data[k].items():
    mesh=dict(name=tag,primitives=[])
    for col,triangles in parts.items():
     if col not in mats:
      m=bpy.data.materials[col];bs=m.node_tree.nodes.get('Principled BSDF')
      def val(k):return bs.inputs[k].default_value
      mat=dict(name=col,pbrMetallicRoughness=dict(baseColorFactor=list(val('Base Color')),roughnessFactor=val('Roughness'),metallicFactor=val('Metallic')))
      if val('Emission Strength')>0:mat.update(emissiveFactor=list(val('Emission Color'))[:3])
      mats[col]=len(g['materials']);g['materials'].append(mat)
     idx=[];vs={};pos=bytearray();no=bytearray()
     for trio,normal in triangles:
      for v in trio:
       if (v,normal) not in vs:
        vs[v,normal]=len(vs);pos.extend(struct.pack('<3f',*v));no.extend(struct.pack('<3f',*normal))
       idx.append(vs[v,normal])
     coords=list(zip(*(v for v,n in vs)))
     p=block(pos,34962,'VEC3',5126,len(vs),([min(t) for t in coords],[max(t) for t in coords]))
     n=block(no,34962,'VEC3',5126,len(vs));short=len(vs)<65536
     i=block(struct.pack('<%d%s'%(len(idx),'H' if short else 'I'),*idx),34963,'SCALAR',5123 if short else 5125,len(idx))
     mesh['primitives'].append(dict(attributes={'POSITION':p,'NORMAL':n},indices=i,material=mats[col],mode=4))
    g['scenes'][0]['nodes'].append(len(g['nodes']))
    g['nodes'].append(dict(name=tag,mesh=len(g['meshes']),translation=list(pivot)))
    g['meshes'].append(mesh)
  while len(buf)%4:buf.append(0)
  g['buffers']=[dict(byteLength=len(buf))]
  j=json.dumps(g,separators=(',',':')).encode();j+=b' '*(-len(j)%4)
  name.write_bytes(struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(buf),len(j),0x4e4f534a)+j+struct.pack('<II',len(buf),0x004e4942)+buf)
  print('GLB',name,len(buf),flush=True)
 if vehicles:
  for key in vehicles:glb(out/'assets'/(key+'.glb'),[key])
  return
 glb(out/'assets/trainer.glb',['trainer'])
 field=[k for k in data if k!='trainer']
 glb(out/'assets/airfield.glb',field)
 for k in field:glb(out/'parts'/(k+'.glb'),[k])
if __name__=='__main__':export(sys.argv[sys.argv.index('--')+1])

