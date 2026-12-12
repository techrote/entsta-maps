import bpy,json
from pathlib import Path
s=bpy.context.scene; s.frame_set(1)
objs=[bpy.data.objects[n] for n in ('Independent port','Independent starboard')]
out={}
face={}
for o in s.objects:o.select_set(False)
for o in objs:
 o.select_set(True); k=o.data.shape_keys
 for f in list(k.animation_data.drivers):
  k.driver_remove(f.data_path if False else f.data_path)
 k.animation_data_clear()
 for v in list(k.key_blocks)[1:]:v.value=0
 out[o.name]={v.name:[list(x.co) for x in v.data] for v in k.key_blocks}
 o.data.calc_loop_triangles();face[o.name]=[list(t.vertices) for t in o.data.loop_triangles]
Path('source-points.json').write_text(json.dumps(out))
Path("source-faces.json").write_text(json.dumps(face))
bpy.context.view_layer.objects.active=objs[0]
bpy.ops.export_scene.gltf(filepath=str(Path('split-dart-flex-review.glb').absolute()),export_format='GLB',use_selection=True,export_animations=False,export_morph=True,export_morph_normal=False)
