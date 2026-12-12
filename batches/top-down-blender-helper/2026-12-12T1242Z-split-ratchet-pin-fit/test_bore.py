import bpy as b, json, math
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=b.context.scene; dep=b.context.evaluated_depsgraph_get()
def build(x):
 m=x.evaluated_get(dep); e=m.to_mesh(); q=BVHTree.FromPolygons([m.matrix_world@v.co for v in e.vertices],[tuple(f.vertices) for f in e.polygons]); m.to_mesh_clear();return q
obstacles=[(x.name,build(x)) for x in s.objects if x.type in ('MESH','CURVE') and not x.hide_render]
out=[]
for i in range(2):
 c=s.objects[f'Socket_{i}'].matrix_world.translation
 rows=[]
 for r in (0,.025,.04,.06,.075,.085,.09,.10,.12):
  q=[]
  for j in range(1 if not r else 72):
   t=j*math.pi/36; p=c+Vector((r*math.cos(t),r*math.sin(t),-.5))
   hits=[name for name,tree in obstacles if tree.ray_cast(p,Vector((0,0,1)),1.0)[0] is not None]
   if hits:q.append(hits)
  rows.append({'radius_m':r,'hit_samples':len(q),'hit_objects':sorted(set(h for l in q for h in l))})
 assert rows[-1]['hit_samples']>0
 out.append({'socket':i,'axis':[0,0,1],'origin_m':list(c),'ring_rays':rows})
Path('bore-receipt.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
