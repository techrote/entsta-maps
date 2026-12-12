import bpy as b, json
from pathlib import Path
from mathutils import Vector
s=b.context.scene
far=b.data.objects['Distant mineral crescent']
start=far.location.copy()
cams=[b.data.objects[n] for n in ['01 Crosswind broadside','02 Port watch oblique']]
fixed={o.name:tuple(o.matrix_world) for o in s.objects if o!=far}
s.render.resolution_percentage=65
s.cycles.samples=12
s.cycles.use_denoising=False
def export(n,cam):
 s.camera=cam
 s.render.filepath=str(Path(n+'.png').resolve())
 b.ops.render.render(write_still=True)
export('watch-before',cams[1])
dx=cams[1].matrix_world.to_quaternion() @ Vector((0,-3.4,0))
far.location+=dx
b.context.view_layer.update()
assert all(tuple(b.data.objects[n].matrix_world)==m for n,m in fixed.items())
assert len(b.data.libraries)==0
export('watch-after',cams[1])
export('hero-after',cams[0])
s.render.resolution_percentage=100
s.cycles.samples=24
s.camera=cams[0]
b.ops.wm.save_as_mainfile(filepath=str(Path('crosswind-lower-limb.blend').resolve()),compress=True)
Path('pose.json').write_text(json.dumps({'before':list(start),'after':list(far.location),'delta':list(dx),'fixed_objects':len(fixed),'far_collection':far.users_collection[0].name},indent=2)+'\n')
