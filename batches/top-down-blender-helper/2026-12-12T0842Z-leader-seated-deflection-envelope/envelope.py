import bpy as b,math,json
from mathutils.bvhtree import BVHTree
from pathlib import Path
from mathutils import Vector
s=b.context.scene;s.frame_set(1)
M=b.data.objects
leader=M['Woven replacement leader']
roll=[M['Free guide roller'],M['Pinch roller']]
V=leader.data.vertices
base=[v.co.copy() for v in V]
assert len(V)==25*35
def tree(o,dg):
 e=o.evaluated_get(dg);m=e.to_mesh()
 t=BVHTree.FromPolygons([e.matrix_world@v.co for v in m.vertices],[tuple(p.vertices) for p in m.polygons])
 e.to_mesh_clear();return t
rest=b.context.evaluated_depsgraph_get()
R=[tree(o,rest) for o in roll]
result=[]
for q in range(-40,51,2):
 for j,p in enumerate(base):
  i=j//35
  t=math.sin(math.pi*i/24) if i not in (0,24) else 0
  V[j].co=p+Vector((0,0,q/1000*t))
 leader.data.update();b.context.view_layer.update()
 assert max((V[j].co-base[j]).length for j in [*range(35),*range(24*35,25*35)])==0
 T=tree(leader,b.context.evaluated_depsgraph_get());result.append([q,*[len(T.overlap(r)) for r in R]])
assert next(a for a in result if a[0]==0)==[0,0,0]
assert any(any(z[1:]) for z in result)
Path('clearance.json').write_text(json.dumps(dict(deformation='sine in local +Z, fixed attachment rows',samples=result,rays='evaluated face pair overlap including shell thickness'),indent=2)+'\n')
print([z for z in result if any(z[1:])][:14]);print([z for z in result if any(z[1:])][-14:])
