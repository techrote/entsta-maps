import bpy,json,pathlib
p=pathlib.Path.cwd()
s=bpy.context.scene
film=s.render.film_transparent
s.render.film_transparent=True
s.use_nodes=False
for v in s.view_layers:v.use=v.name=='Foils and gantry'
for c in s.collection.children:
 if c.name not in ('01 Foil skins','05 Cameras and lights'):
  for ob in list(c.all_objects):ob.hide_render=True
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGBA'
s.cycles.samples=16
s.render.threads_mode='FIXED'
s.render.threads=4
meta={'resolution':[s.render.resolution_x,s.render.resolution_y],'film_before':film,'samples':s.cycles.samples,'scene_camera_transforms':{}}
for short,name in [('hero','01 Crosswind broadside'),('watch','02 Port watch oblique')]:
 s.camera=bpy.data.objects[name]
 meta['scene_camera_transforms'][short]=[list(row) for row in s.camera.matrix_world]
 s.render.filepath=str(p/(short+'-foil.png'))
 bpy.ops.render.render(write_still=True)
(p/'render-meta.json').write_text(json.dumps(meta,indent=2)+'\n')
