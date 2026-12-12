import bpy as b,json
from bpy_extras.object_utils import world_to_camera_view as p
from mathutils import Vector
from pathlib import Path
s=b.context.scene
cam=b.data.objects['02 Port watch oblique']
s.camera=cam;s.render.film_transparent=True;s.render.resolution_percentage=65;s.cycles.samples=16;s.cycles.use_denoising=False
o=b.data.objects['Distant mineral crescent']
fix={e.name:e.matrix_world.copy() for e in s.objects if e!=o}
def emit(n):
 s.render.filepath=str(Path(n+'.png').resolve());b.ops.render.render(write_still=True)
emit('control')
a=cam.matrix_world.to_quaternion() @ Vector((0,1,0))
factor=p(s,cam,o.location+a).y-p(s,cam,o.location).y
def roof():
 return max(float(p(s,cam,o.matrix_world@v.co).y) for v in o.data.vertices)
before=roof()
delta=a*((.22-before)/factor)
o.location+=delta;b.context.view_layer.update()
assert abs(roof()-.22)<.0002
assert all(b.data.objects[n].matrix_world==m for n,m in fix.items())
emit('composed')
for x in s.objects:
 if x!=o and x.type in ('MESH','CURVE','VOLUME'):x.hide_render=True
emit('far-only')
Path('camera.json').write_text(json.dumps({'camera':cam.name,'old_max_y':before,'new_max_y':roof(),'world_delta':list(delta),'unchanged_objects':len(fix),'render_dimensions':[728,442]},indent=2)+'\n')
