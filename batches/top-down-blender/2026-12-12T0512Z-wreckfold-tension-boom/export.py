import bpy
from pathlib import Path
O=Path.cwd()
bpy.ops.object.select_all(action='DESELECT')
for o in bpy.data.objects:
    if o.type in ('MESH','CURVE','EMPTY'):o.select_set(True)
for o in list(bpy.context.selected_objects):
    if o.type=='CURVE':
        bpy.context.view_layer.objects.active=o
        for ob in bpy.context.selected_objects:ob.select_set(False)
        o.select_set(True)
        bpy.ops.object.convert(target='MESH')
for o in bpy.data.objects:
    o.select_set(o.type in ('MESH','EMPTY'))
bpy.ops.export_scene.gltf(filepath=str(O/'tension-boom.glb'),use_selection=True,export_format='GLB')
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(O/'tension-boom.glb'))
objs=[o for o in bpy.data.objects if o.type=='MESH']
print('GLB REIMPORT',len(objs),sum(len(o.data.vertices) for o in objs),len(bpy.data.materials),[o.name for o in bpy.data.objects if o.type=='EMPTY'])
assert len(objs)==11 and len(bpy.data.materials)==3
