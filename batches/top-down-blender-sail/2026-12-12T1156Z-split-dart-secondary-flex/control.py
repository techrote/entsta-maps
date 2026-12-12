import bpy,pathlib
from mathutils import Vector
s=bpy.context.scene;p=pathlib.Path.cwd()
assert all(bpy.data.objects[n].data.shape_keys.key_blocks.get('Secondary flex sine') for n in ('Independent port','Independent starboard'))
assert not [im for im in bpy.data.images if im.source=='FILE' and not im.packed_file]
s.frame_set(29)
for n in ('Independent port','Independent starboard'):
 o=bpy.data.objects[n];sh=o.data.shape_keys
 for d in sh.animation_data.drivers:
  if 'Secondary flex' in d.data_path:d.mute=True
 for k in sh.key_blocks:
  if k.name.startswith('Secondary flex'):k.value=0
s.render.resolution_percentage=100;s.render.resolution_x=880;s.render.resolution_y=536
s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
s.cycles.samples=24
s.render.threads_mode='FIXED';s.render.threads=4
for camera in ('Nadir','Low solar aspect'):
 s.camera=bpy.data.objects[camera];s.render.filepath=str(p/(('plan' if camera=='Nadir' else 'grazing')+'-control.png'))
 bpy.ops.render.render(write_still=True)
print('REOPEN_CONTROL_OK')
