import bpy as b
from mathutils import Vector
from pathlib import Path
D=Path(__file__).resolve().parent
s=b.context.scene
s.render.resolution_x=810;s.render.resolution_y=405;s.render.resolution_percentage=100
s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
s.cycles.samples=16;s.cycles.seed=31;s.cycles.use_denoising=False
src=[o for o in s.objects if o.type in ('MESH','CURVE','SURFACE','META','FONT')]
cameras=[]
base=b.data.objects['Inspection | front three-quarter']
target=base.location + base.rotation_euler.to_matrix() @ Vector((0,0,-base.location.length))
for n,fac in [('underside',-0.80),('grazing',0.18)]:
 d=base.data.copy();o=b.data.objects.new(n,d);s.collection.objects.link(o)
 o.location=(base.location.x,base.location.y,base.location.z*fac)
 o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
 cameras.append(o)
def render(part):
 for camera in cameras:
  s.camera=camera;s.render.filepath=str(D/(camera.name+'-'+part+'.png'));b.ops.render.render(write_still=True)
render('native')
for o in src:o.hide_render=True
b.ops.import_scene.gltf(filepath=str(D/'fallback.glb'))
render('portable')
