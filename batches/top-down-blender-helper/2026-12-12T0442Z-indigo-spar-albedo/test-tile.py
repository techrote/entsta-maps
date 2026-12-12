import bpy,sys
from pathlib import Path
from mathutils import Vector
d=Path(sys.argv[-1]).resolve()
sc=bpy.context.scene
targets=[o for o in sc.objects if o.name.startswith('Bolted underside gusset plate')]
assert len(targets)==6
before=[o.data.materials[0] for o in targets]
cam=bpy.data.objects.get('Raking material inspection')
sc.camera=cam;cam.location=(1.5,-4.7,-4.8);focus=Vector((.2,-.63,-.05))
cam.rotation_euler=(focus-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO'; cam.data.ortho_scale=4.6
bpy.ops.object.light_add(type='AREA',location=(-3,-2,-4))
o=bpy.context.object
o.name='Helper underside raking softbox';o.data.energy=310;o.data.size=3.2
o.rotation_euler=(focus-o.location).to_track_quat('-Z','Y').to_euler()
sc.render.film_transparent=True;sc.render.resolution_x=900;sc.render.resolution_y=600;sc.cycles.use_denoising=False;sc.cycles.samples=24
def render(name):
 sc.render.filepath=str(d/(name+'.png'));bpy.ops.render.render(write_still=True)
render('before')
m=before[0].copy();m.name='Helper · periodic indigo spar albedo'
nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
src=nt.links.new
old=bs.inputs['Base Color'].links[0].from_socket
for link in list(bs.inputs['Base Color'].links): nt.links.remove(link)
i=bpy.data.images.load(str(d/'spar-albedo.png'),check_existing=False);i.colorspace_settings.name='sRGB';i.pack()
tx=nt.nodes.new('ShaderNodeTexImage');tx.image=i;tx.extension='REPEAT';tx.projection='BOX';tx.projection_blend=.22
coord=nt.nodes.new('ShaderNodeTexCoord');coord.object=bpy.data.objects.get('BAY_ORIGIN')
vec=nt.nodes.new('ShaderNodeVectorMath');vec.operation='SCALE';vec.inputs[3].default_value=2.25
src(coord.outputs['Object'],vec.inputs[0]);src(vec.outputs[0],tx.inputs[0]);mix=nt.nodes.new('ShaderNodeMixRGB');mix.blend_type='MIX';mix.inputs[0].default_value=.42
src(old,mix.inputs[1]);src(tx.outputs['Color'],mix.inputs[2]);src(mix.outputs[0],bs.inputs['Base Color'])
for t in targets:t.data.materials[0]=m
render('after')
bpy.ops.wm.save_as_mainfile(filepath=str(d/'underside-helper.blend'),compress=True)
print('ASSIGNED',len(targets),'PACKED',bool(i.packed_file))
