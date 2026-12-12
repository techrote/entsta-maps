import bpy as b,json,math
from mathutils import Vector
from pathlib import Path
s=b.context.scene
rolls=[('Free guide roller',(2.55,.91,.168),(3,.91,.168),.044),('Pinch roller',(2.58,.79,.136),(2.97,.79,.136),.036)]
o=b.data.objects['Woven replacement leader']
V=[o.matrix_world@v.co for v in o.data.vertices]
assert len(V)==25*35
def signed_line(p,a,z,r):
 a,z=Vector(a),Vector(z);d=z-a
 t=(p-a).dot(d)/d.length_squared
 return (p-(a+max(0,min(1,t))*d)).length-r
data={}
for name,a,z,r in rolls:
 gaps=[signed_line(p,a,z,r) for p in V]
 i=min(range(len(gaps)),key=gaps.__getitem__)
 a0,z0=Vector(a),Vector(z)
 pose=None
 for d in range(1,36):
  for t in range(36):
   ang=t*math.tau/36
   if name=='Free guide roller' and math.sin(ang)<.2:continue
   if name=='Pinch roller' and math.sin(ang)>-.2:continue
   offset=Vector((0,d*.005*math.cos(ang),d*.005*math.sin(ang)))
   c=min(signed_line(p,a0+offset,z0+offset,r) for p in V)
   if c>=.007:
    pose=dict(offset=list(offset),min_gap_m=c);break
  if pose:break
 # A null search result is useful, too.
 data[name]=dict(min_vertex_signed_gap_m=gaps[i],sample_id=i,inside_vertices=sum(g<0 for g in gaps),proposed=pose)
spool=[math.hypot(p.y,p.z)-.56 for p in V]
assert min(spool)>-1e-6
data['Cylinder']={'min_sample_gap_m':min(spool),'first_interior_row_gap_m':min(spool[35:70])}
data['Centerline']={'sampled_arclength_m':sum((V[(i+1)*35+17]-V[i*35+17]).length for i in range(24))}
print(json.dumps(data,indent=2))
Path('fit.json').write_text(json.dumps(data,indent=2)+'\n')
