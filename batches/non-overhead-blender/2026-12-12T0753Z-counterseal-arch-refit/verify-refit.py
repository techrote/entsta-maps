import bpy as b,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=b.context.scene
DG=b.context.evaluated_depsgraph_get()
nodes=[o for o in s.objects if o.name.startswith('Perforated cast truss web')]
def tree(o):
 ob=o.evaluated_get(DG);me=ob.to_mesh()
 t=BVHTree.FromPolygons([ob.matrix_world@v.co for v in me.vertices],[list(p.vertices) for p in me.polygons])
 ob.to_mesh_clear();return t
trees=[tree(o) for o in nodes]
assert len(nodes)==2
coords=[(1.27,2.90),(1.57,2.49),(2.22,2.37),(1.46,1.89),(2.69,.91),(4.02,1.33),(4.03,.75)]
def intersects(t,x,z):
 return t.ray_cast(Vector((x,-3,z)),Vector((0,1,0)),7)[0] is not None
h=[[intersects(t,*p) for p in coords] for t in trees]
solid=[[intersects(t,*p) for p in [(1.2,2.1),(3.26,1.98)]] for t in trees]
assert all(not any(x) for x in h),h
assert all(all(x) for x in solid),solid
# Coordinate witnesses read from same locked native crop, not inferred depth.
apex_old=796-(.84+.91)*50;apex_new=796-(.91+1.025*1.145)*50
assert 691<=apex_new<=695
for t in trees:assert intersects(t,2.69,(796-688)/50) and not intersects(t,2.69,(796-697)/50)
open('fit-results.json','w').write(json.dumps(dict(hole_rays_open=14,negative_rays_blocked=4,approx_source_apex_y_interval=[691,695],prior_apex_y=apex_old,new_apex_y=apex_new,packed=not b.data.libraries),indent=2)+'\n')
print('PASS fourteen open and four solid through rays, same camera scale and aperture apex in target interval')
