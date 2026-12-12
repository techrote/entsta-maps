import bpy as b
from pathlib import Path
from mathutils import Vector
s=b.context.scene
s.camera=b.data.objects['01 Crosswind broadside']
far=b.data.collections['04 Far limb and dust']
far.hide_render=True
s.cycles.samples=24;s.cycles.use_denoising=False
def render(n):
 s.render.filepath=str(Path(n+'.png').resolve());b.ops.render.render(write_still=True)
render('before')
names=('Separated hollow platform','Trim rail','Tread rib','Pylon','Position lens')
objs=[o for o in s.objects if o.name.startswith(names)]
assert len(objs)==49
d=Vector((0,-.58,-.50))
fixed={o.name:tuple(o.location) for o in s.objects if o not in objs}
for o in objs:o.location+=d
b.context.view_layer.update()
assert all(tuple(b.data.objects[n].location)==v for n,v in fixed.items())
render('after')
far.hide_render=False
b.ops.wm.save_as_mainfile(filepath=str(Path('crosswind-open-gantry.blend').resolve()),compress=True)
render('full')
s.camera=b.data.objects['02 Port watch oblique'];render('watch')
