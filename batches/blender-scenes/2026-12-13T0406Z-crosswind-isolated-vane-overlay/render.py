import bpy as b
from pathlib import Path
s=b.context.scene
D=Path(__file__).resolve().parent
clip=b.data.collections['10 Drift vane support study']
kept={x.name for x in clip.all_objects}
assert sum(o.type=='MESH' for o in clip.all_objects)==6
for obj in s.objects:
 if obj.type in ('MESH','CURVE','SURFACE','META','FONT','VOLUME','POINTCLOUD','GPENCIL') and obj.name not in kept:
  obj.hide_render=True
s.use_nodes=False
s.render.film_transparent=True
s.render.image_settings.color_mode='RGBA'
assert (s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage)==(768,432,100)
for file,camera in [('approach-D2-overlay','04 Service passage approach'),('reverse-D2-overlay','05 Approach reverse witness')]:
 s.camera=b.data.objects[camera]
 s.render.filepath=str(D/(file+'.png'))
 b.ops.render.render(write_still=True)
