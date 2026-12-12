import bpy as b
from pathlib import Path
from mathutils import Vector
s=b.context.scene
s.camera=b.data.objects['01 Crosswind broadside']
b.data.collections['04 Far limb and dust'].hide_render=True
s.cycles.samples=22;s.cycles.use_denoising=False
s.render.filepath=str(Path('before.png').resolve());b.ops.render.render(write_still=True)
o,t,l=[b.data.objects[n] for n in ['Pylon.001','Pylon tie.001','Position lens.001']]
objs=[o,t,l];b.context.view_layer.update()
anchors={x.name:tuple(x.location) for x in s.objects if x not in objs}
def endpoints(o):
 low=min(v.co.z for v in o.data.vertices);high=max(v.co.z for v in o.data.vertices)
 return [o.matrix_world@Vector((0,0,z)) for z in (low,high)]
def aim(o,p,q):
 length=max(v.co.z for v in o.data.vertices)-min(v.co.z for v in o.data.vertices)
 o.location=(p+q)/2;o.rotation_euler=(q-p).to_track_quat('Z','Y').to_euler()
 o.scale.z=(q-p).length/length
base,cap=endpoints(o);tie,tie_top=endpoints(t);lower=Vector((0,0,-.61))
aim(o,base,cap+lower);aim(t,tie,tie_top+lower*.75);l.location+=lower
b.context.view_layer.update()
assert (endpoints(o)[0]-base).length<1e-5 and (endpoints(t)[0]-tie).length<1e-5
assert all(tuple(b.data.objects[n].location)==v for n,v in anchors.items())
s.render.filepath=str(Path('after.png').resolve());b.ops.render.render(write_still=True)
print([o.name for o in objs])
