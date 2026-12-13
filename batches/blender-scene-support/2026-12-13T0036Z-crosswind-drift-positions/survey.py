import bpy as b,itertools,json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
s=b.context.scene
C=[b.data.objects[n] for n in ('04 Service passage approach','05 Approach reverse witness')]
centers=[Vector((x,y,z)) for x,y,z in itertools.product(range(-7,8),range(-5,7),[-.5,0,.5,1.0,1.5,2.0])]
def uv(p,c):
 q=world_to_camera_view(s,c,p)
 return [float(q.x)*768,(1-float(q.y))*432,float(q.z)]
out=[]
for v in centers:
 bbox=[]
 for c in C:
  pts=[uv(v+Vector(p),c) for p in itertools.product([-.32,.32],repeat=3)]
  if any(p[2]<=0 for p in pts):break
  bbox.append([min(p[0] for p in pts),min(p[1] for p in pts),max(p[0] for p in pts),max(p[1] for p in pts)])
 if len(bbox)==2:out.append(dict(xyz=list(v),boxes=bbox))
open('projected.json','w').write(json.dumps(out))
