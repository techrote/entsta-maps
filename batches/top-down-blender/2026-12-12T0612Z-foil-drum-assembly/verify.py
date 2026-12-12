import bpy,json
from bpy_extras.object_utils import world_to_camera_view
s=bpy.context.scene
anchors=[o for o in s.objects if o.name.startswith(('A ·','B ·'))]
anchors.sort(key=lambda o:o.name)
assert (anchors[1].location-anchors[0].location).length==8
assert not bpy.data.libraries and not any(i.source=='FILE' and not i.packed_file for i in bpy.data.images)
print(json.dumps({'objects':len(s.objects),'meshes':sum(o.type=='MESH' for o in s.objects),'curves':sum(o.type=='CURVE' for o in s.objects),'anchors':[list(world_to_camera_view(s,bpy.data.objects['Nadir'],o.location))[:2] for o in anchors],'unit':'metre','spacing':8}))
