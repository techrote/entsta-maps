import bpy as b,math,json
from mathutils import Quaternion,Vector,Matrix
from mathutils.bvhtree import BVHTree
from pathlib import Path
s=b.context.scene;s.frame_set(1);o=b.data.objects['Captive eye pin (optional)']
mov=[o,*[c for c in o.children_recursive if c.type=='MESH']]
dg=b.context.evaluated_depsgraph_get()
def geo(q):
 e=q.evaluated_get(dg);m=e.to_mesh();p=[e.matrix_world@v.co for v in m.vertices];f=[tuple(v.vertices) for v in m.polygons];e.to_mesh_clear()
 return p,f
fixed=[(c.name,BVHTree.FromPolygons(*geo(c))) for c in s.objects if c.type in ('MESH','CURVE') and c not in mov]
n=0;base=[]
for i in range(241):
 t=i*.5+1;s.frame_set(int(t),subframe=t-int(t))
 base.append((t,o.matrix_world.translation.copy(),[(q.name,*geo(q)) for q in mov]))
runs=[]
for d,x in [(0,0),(-1.5,0),(1.5,0),(-3,0),(3,0),(3,.020),(-3,-.020),(-8,0),(8,0)]:
 R=Matrix.Rotation(math.radians(d),3,'X');ofs=Vector((0,x,0))
 found={}
 for t,C,gs in base:
  for name,vs,polys in gs:
   U=BVHTree.FromPolygons([C+R@(v-C)+ofs for v in vs],polys)
   for f,V in fixed:
    if U.overlap(V):
     key=name+' / '+f
     found.setdefault(key,[]).append(t)
 runs.append(dict(roll_x_degrees=d,offset_y_m=x,unique_frames=sum(1 for t in set(v for p in found.values() for v in p)),pairs=found))
Path('qc.json').write_text(json.dumps(dict(fixed=len(fixed),per_case=len(base),runs=runs),indent=2)+'\n')
print([(r['roll_x_degrees'],r['offset_y_m'],r['unique_frames']) for r in runs])
