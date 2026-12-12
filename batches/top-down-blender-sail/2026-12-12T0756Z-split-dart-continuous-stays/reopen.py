import bpy as b
from mathutils import Vector
s=b.context.scene
assert not b.data.libraries and all(im.source!='FILE' or im.packed_file for im in b.data.images)
items=[o for o in s.objects if o.name.startswith('Tip to cloth')]
mx=0.0
for f in (1,14,29,42,54,73,101,108):
 s.frame_set(f,subframe=.25 if f<108 else 0)
 dg=b.context.evaluated_depsgraph_get()
 for o in items:
  e=o.evaluated_get(dg); p=b.data.objects['Independent port' if o['side']<0 else 'Independent starboard'].evaluated_get(dg)
  length=max(v.co.y for v in o.data.vertices)
  mx=max(mx,(e.matrix_world@Vector((0,length,0))-p.matrix_world@p.data.vertices[o['vertex']].co).length)
assert len(items)==4 and mx<2e-5
print('PASS',len(items), 'reopened attached stays, max distance',mx)
