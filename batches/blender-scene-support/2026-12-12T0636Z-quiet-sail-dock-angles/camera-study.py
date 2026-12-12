import bpy, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from pathlib import Path
s=bpy.context.scene
before=len(s.objects)
C=bpy.data.collections.new('21 | Dock camera studies');s.collection.children.link(C)
limb=next(o for o in s.objects if 'optional deep planet' in o.name)
def camera(name,xyz,target,lens):
 d=bpy.data.cameras.new(name);o=bpy.data.objects.new(name,d);C.objects.link(o)
 o.location=xyz;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();d.lens=lens
 return o
a=camera('D | Lower craft service approach',(15.7,-13.9,4.32),(8.7,-4.7,.20),61)
b=camera('E | Across the cradle into the sail',(11.0,-10.9,6.2),(4.1,-1.7,.2),28)
s.camera=a
s.render.resolution_x=1024;s.render.resolution_y=620;s.cycles.samples=36;s.cycles.use_denoising=False
bpy.context.view_layer.update()
pts=[(7.7,-4.6,.3),(11.5,-5.9,-.2),(-7.5,3.1,.5)]
for o in [a,b]:
 print('landmarks',o.name,json.dumps([list(world_to_camera_view(s,o,Vector(p))) for p in pts]),flush=True)
assert len(s.objects)==before+2 and not bpy.data.libraries
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(Path('camera-study.blend').resolve()),compress=True)
for o,n in [(a,'service-approach'),(b,'across-cradle')]:
 s.camera=o;s.render.filepath=str(Path(n+'.png').resolve());bpy.ops.render.render(write_still=True)
