import bpy, json
from bpy_extras.object_utils import world_to_camera_view
s=bpy.context.scene; objs=s.objects
assert not bpy.data.libraries and not any(i.source=='FILE' and not i.packed_file for i in bpy.data.images)
assert sum(o.type=='CAMERA' for o in objs)==3 and sum(o.instance_type=='COLLECTION' for o in objs)==2
cam=next(o for o in objs if o.name.startswith('A • plan'))
pts=[list(world_to_camera_view(s,cam,objs[k].matrix_world.translation))[:2] for k in ('Entry','Mid-gate','Exit')]
assert all(0<x<1 and 0<y<1 for x,y in pts)
print(json.dumps(dict(points=pts,instanced_objects=sum(len(o.instance_collection.all_objects) for o in objs if o.instance_collection),objects=len(objs),collections=[c.name for c in s.collection.children]),ensure_ascii=False))
