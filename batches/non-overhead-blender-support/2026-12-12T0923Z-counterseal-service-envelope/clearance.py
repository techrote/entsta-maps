import bpy as b, json, math
from collections import Counter
from pathlib import Path
from mathutils.bvhtree import BVHTree
from mathutils import Vector
s=b.context.scene; objs=b.data.objects
a=objs['Left removable annular cartridge']; nut=objs['Axle locking nut']
s.frame_set(1)
def tree(x,shift=Vector((0,0,0))):
 d=b.context.evaluated_depsgraph_get();o=x.evaluated_get(d);me=o.to_mesh()
 t=BVHTree.FromPolygons([o.matrix_world@v.co+shift for v in me.vertices],[tuple(f.vertices) for f in me.polygons],all_triangles=False);o.to_mesh_clear();return t
fixed=[o for o in s.objects if o.type=='MESH' and o not in (a,nut)]; trees={o.name:tree(o) for o in fixed}
out=[]
for f in range(1,109):
 s.frame_set(f); A,N=tree(a),tree(nut)
 out.append({'frame':f,'cartridge_x':float(a.location.x),'nut_x':float(nut.location.x),'between':len(A.overlap(N)),
     'cartridge_fixed':{k:len(q) for k,v in trees.items() if (q:=A.overlap(v))},
     'nut_fixed':{k:len(q) for k,v in trees.items() if (q:=N.overlap(v))}})
s.frame_set(52); accepted=len(tree(a).overlap(tree(nut)))
forced=len(tree(a).overlap(tree(a,Vector((.067,.11,0)))))
assert forced>0
literal={'accepted_between':accepted,'forced_overlap_triangle_pairs':forced}
result={'fixed_meshes':len(trees),'frames':out,'control':literal}
Path('clearance.json').write_text(json.dumps(result,indent=2)+'\n')
print('fixed',len(trees),'between',[(x['frame'],x['between']) for x in out if x['between']][:20])
for key in ['cartridge_fixed','nut_fixed']:
 print(key,Counter(k for a in out for k in a[key]))
print(literal)
