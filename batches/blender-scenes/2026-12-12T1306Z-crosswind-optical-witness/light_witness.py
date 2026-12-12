import bpy as b, math,json
from mathutils import Vector
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view
s=b.context.scene;M=b.data.objects
original=[(o,o.matrix_world.copy()) for o in list(s.objects)]
old=s.camera
c=b.data.collections.new('06 Optical witness only');s.collection.children.link(c)
ref=M['01 Crosswind broadside']; cam=ref.copy();cam.data=ref.data.copy();cam.name='03 Broadside optical witness';c.objects.link(cam)
s.camera=cam;b.context.view_layer.update()
v=cam.data.view_frame(scene=s); xmin=min(q.x for q in v);xmax=max(q.x for q in v);ymin=min(q.y for q in v);ymax=max(q.y for q in v)
def point(x,y):return cam.matrix_world@Vector((xmin+(xmax-xmin)*x/728,ymax-(ymax-ymin)*y/442,-38))
origin=point(260,210);pr=world_to_camera_view(s,cam,origin);assert abs(pr.x-260/728)<1e-5 and abs(pr.y-(1-210/442))<1e-5
n=96; p=[point(260+48*math.cos(i*math.tau/n),210+48*math.sin(i*math.tau/n)) for i in range(n)]
m=b.data.meshes.new('Independent diffuse witness disc');m.from_pydata(p,[],[tuple(reversed(range(n)))]);m.update()
o=b.data.objects.new('Emission witness behind port foil',m);c.objects.link(o)
o.visible_diffuse=False;o.visible_glossy=False;o.visible_shadow=False
mat=b.data.materials.new('Neutral reference luminance');mat.use_nodes=True;t=mat.node_tree;t.nodes.clear();out=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');e.inputs['Color'].default_value=(.55,.70,.88,1);e.inputs['Strength'].default_value=.95;t.links.new(e.outputs[0],out.inputs['Surface']);m.materials.append(mat)
assert all(x.matrix_world==v for x,v in original)
s.cycles.samples=24;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=4
s.render.resolution_x=728;s.render.resolution_y=442;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGBA';s.render.film_transparent=True
o.hide_render=True;s.camera=old
b.ops.wm.save_as_mainfile(filepath=str(Path('crosswind-optical-witness.blend').absolute()),compress=True)
s.camera=cam
def render(name):
 s.render.filepath=str(Path(name+'.png').absolute());b.ops.render.render(write_still=True)
o.hide_render=False;render('disk-on');o.hide_render=True;render('disk-off')
o.hide_render=False
for obj in b.data.collections['01 Foil skins'].objects:obj.hide_render=True
render('no-foil')
Path('projection.json').write_text(json.dumps({'camera_transform_exact':True,'cx':260,'cy':210,'radius':48,'resolution':[728,442],'world':list(origin),'original_object_count':len(original),'natively_stored_donor_camera_unchanged':True},indent=2)+'\n')
