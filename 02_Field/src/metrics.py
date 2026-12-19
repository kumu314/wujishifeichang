"""Measure exported indexed triangles, not the pre-triangulation author's mesh."""
from pathlib import Path
import json,hashlib,struct,sys,csv
root=Path(sys.argv[1])
rows=[]
for sub in ['assets','parts']:
 for p in sorted((root/sub).glob('*.glb')):
  b=p.read_bytes()
  magic,v,length,n=struct.unpack_from('<4I',b)
  assert magic==0x46546C67 and v==2 and length==len(b)
  g=json.loads(b[20:20+n])
  assert not g.get('animations') and not g.get('skins') and not g.get('extensionsRequired')
  prim=[q for m in g['meshes'] for q in m['primitives']]
  values=[g['accessors'][q['indices']]['count'] for q in prim]
  assert all(i%3==0 for i in values) and all(q['mode']==4 for q in prim)
  rows.append([p.relative_to(root).as_posix(),sum(values)//3,len(b),len(g['nodes']),len(g['materials']),len(prim),hashlib.sha256(b).hexdigest()])
(root/'qa').mkdir(exist_ok=True)
with (root/'qa/metrics.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['file','triangles','bytes','nodes','materials','surfaces','sha256']);w.writerows(rows)
assert sum(r[1] for r in rows[2:])==rows[0][1]
print(*[r[:6] for r in rows],sep='\n')
table='| GLB | 三角面 | 字节 | 节点 | 材质 | 表面 |\n|---|---:|---:|---:|---:|---:|\n'
table+=''.join('| '+' | '.join(str(v) for v in r[:6])+' |\n' for r in rows)
print('Runtime',rows[0][1]+rows[1][1],rows[0][2]+rows[1][2])
readme=(root/'README.md')
if readme.exists():
 s=readme.read_text(encoding='utf-8').split('## 导出统计')[0].rstrip()
 readme.write_text(s+'\n\n## 导出统计\n\n'+table+'\n运行时只算 assets 两件，共 {:,} 三角面、{:,} 字节。parts 与场景合包内容重复，不叠加统计。\n'.format(rows[0][1]+rows[1][1],rows[0][2]+rows[1][2]),encoding='utf-8')

