import bpy as b,json,math
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=b.context.scene; names=['Fixed journal','Left removable annular cartridge','Continuous axle','Axle locking nut']
def calc(n):
 o=b.data.objects[n];d=o.evaluated_get(b.context.evaluated_depsgraph_get());me=d.to_mesh();p=[d.matrix_world@v.co for v in me.vertices];d.to_mesh_clear()
 r=[math.hypot(v.y,v.z-.82) for v in p]
 return {'x_minmax':[min(v.x for v in p),max(v.x for v in p)],'radial_minmax':[min(r),max(r)],'vertices':len(p)}
def profile(n,x,deg):
 o=b.data.objects[n]; d=o.evaluated_get(b.context.evaluated_depsgraph_get()); me=d.to_mesh()
 pts=[d.matrix_world@v.co for v in me.vertices]; t=BVHTree.FromPolygons(pts,[tuple(p.vertices) for p in me.polygons]); d.to_mesh_clear()
 a=math.radians(deg);axis=Vector((0,math.cos(a),math.sin(a)));center=Vector((x,0,.82));p=center+axis
 hits=[]
 for i in range(40):
  q,_,_,dist=t.ray_cast(p,-axis,3)
  if q is None:break
  hits.append(round((q-center).dot(axis),6));p=q-axis*.00005
 return hits
angles=(11,43,79,121)
pairs=[('Fixed journal','Left removable annular cartridge'),('Continuous axle','Axle locking nut')]
q={}
for f in (1,7,8,23,46,52,89,108):
 s.frame_set(f);q[f]={n:calc(n) for n in names}
 q[f]['section_witness']={}
 for a,b0 in pairs:
  one,two=q[f][a]['x_minmax'],q[f][b0]['x_minmax']
  lo=max(one[0],two[0]); hi=min(one[1],two[1]); x=(lo+hi)/2
  q[f]['section_witness'][a+' / '+b0]=dict(axial_overlap_m=hi-lo,cut_x=x,profiles={deg:{k:profile(k,x,deg) for k in (a,b0)} for deg in angles} if hi>lo else {})
raw=json.load(open('donor.json'))['frames']
for key,n in [('cartridge_fixed','Fixed journal'),('nut_fixed','Continuous axle')]:
 print(n,[a['frame'] for a in raw if n in a[key]])
Path('section.json').write_text(json.dumps(q,indent=2)+'\n')
print(q[1])
