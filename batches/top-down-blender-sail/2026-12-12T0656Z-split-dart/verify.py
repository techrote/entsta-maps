import bpy as b,json
from mathutils import Vector
s=b.context.scene
assert not b.data.libraries and not [i for i in b.data.images if i.source=='FILE' and not i.packed_file]
stays=[o for o in s.objects if o.name.startswith('Tip to cloth')]
assert len(stays)==4
errors=[]
for fr in (1,14,28,41,54,67,81,95,108):
 s.frame_set(fr);b.context.view_layer.update()
 dg=b.context.evaluated_depsgraph_get()
 for t in stays:
  side=t['side'];sign=t['sign'];mesh=b.data.objects['Independent starboard' if side>0 else 'Independent port'].evaluated_get(dg)
  point=mesh.matrix_world@mesh.data.vertices[t['vertex']].co
  z=max(v.co.z for v in t.data.vertices)
  tip=t.matrix_world@Vector((0,0,z))
  errors.append((fr,(point-tip).length))
print(json.dumps(dict(frame_key_max_error=max(v for f,v in errors if f in (1,54,108)),inbetween_max_error=max(v for f,v in errors if f not in (1,54,108)),objects=len(s.objects)),indent=2))
assert max(v for f,v in errors if f in (1,54,108))<.00001
