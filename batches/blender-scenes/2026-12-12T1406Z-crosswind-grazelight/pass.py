import bpy as b, json
from pathlib import Path
from mathutils import Vector
s=b.context.scene
ref=b.data.objects['01 Crosswind broadside']; orig={ob.name:ob.matrix_world.copy() for ob in s.objects}
col=b.data.collections.new('07 Art light variant');s.collection.children.link(col)
# Phrase the change as a separate directional rim, not an emissive witness.
data=b.data.lights.new('Pearl grazelight','SUN');data.energy=.42;data.color=(.64,.72,1.0);data.angle=.10
o=b.data.objects.new('Pearl grazelight',data);col.objects.link(o)
o.rotation_euler=(Vector((-.75,.48,-.24))).to_track_quat('-Z','Y').to_euler()
s.camera=ref
s.render.resolution_x=728;s.render.resolution_y=442;s.render.resolution_percentage=100
s.render.film_transparent=True;s.render.threads_mode='FIXED';s.render.threads=6
s.render.image_settings.color_mode='RGBA';s.cycles.samples=16
b.context.view_layer.update()
assert all(s.objects[k].matrix_world==v for k,v in orig.items())
def render(name):
 s.render.filepath=str(Path(name+'.png').absolute());b.ops.render.render(write_still=True)
o.hide_render=True;render('base')
o.hide_render=False;render('rim')
second=next(x for x in s.objects if x.type=='CAMERA' and '02 ' in x.name)
s.camera=second;render('spatial')
s.camera=ref;o.hide_render=True
b.ops.wm.save_as_mainfile(filepath=str(Path('crosswind-rim.blend').absolute()),compress=True)
Path('scene-check.json').write_text(json.dumps(dict(original_world_matrices_exact=len(orig),base_camera=ref.name,alternate_camera=second.name,new_sun_energy=data.energy,foliage_or_limb_changed=False),indent=2))
