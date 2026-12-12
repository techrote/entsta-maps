import bpy as b,json,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
s=b.context.scene;d=b.context.evaluated_depsgraph_get()
names=['Datum main bore','Datum surviving lug']
centers={k:b.data.objects[k].matrix_world.translation.copy() for k in names}
verts=[];faces=[]
for o in s.objects:
 if o.type not in ('MESH','CURVE') or o.hide_render:continue
 e=o.evaluated_get(d);m=e.to_mesh();i=len(verts);verts.extend(e.matrix_world@v.co for v in m.vertices);faces.extend(tuple(i+k for k in f.vertices) for f in m.polygons);e.to_mesh_clear()
tree=BVHTree.FromPolygons(verts,faces);top=max(v.z for v in verts)+1;bottom=min(v.z for v in verts)-1
out={}
for k,c in centers.items():
 p={}
 for r in (0,.025,.05,.075,.1,.15,.2,.25,.26,.27,.28,.29,.30,.31,.32,.33,.34,.35,.5,.75,1,1.25,1.5,1.75,2.0,2.1,2.2,2.3,2.4,2.5,2.75,3.0,3.5,4.0):
  hits=0
  for i in range(128 if r else 1):
   t=math.tau*i/128;o=Vector((c.x+r*math.cos(t),c.y+r*math.sin(t),top))
   hits+=tree.ray_cast(o,Vector((0,0,-1)),top-bottom)[0] is not None
  p[r]=hits
 out[k]=dict(center=list(c),radii_hits=p,z=[bottom,top],subsamples_per_ring=128)
Path('eye-probe.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
