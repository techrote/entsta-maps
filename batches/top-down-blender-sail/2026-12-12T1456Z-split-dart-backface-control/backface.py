import bpy as b,json
from pathlib import Path
from mathutils import Vector
s=b.context.scene;M=b.data.objects
top=M['Low solar aspect']; old={o.name:o.matrix_world.copy() for o in s.objects}
c=top.copy();c.data=top.data.copy();c.location.z=-5;c.name='Underside solar aspect';s.collection.objects.link(c);c.rotation_euler=(-c.location).to_track_quat('-Z','Y').to_euler()
s.render.film_transparent=True;s.render.resolution_percentage=65;s.cycles.samples=28;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=6;s.render.image_settings.color_mode='RGBA'
mat=b.data.materials['Dart foil'];nt=mat.node_tree;n=nt.nodes;i=n['Principled BSDF'].inputs['Base Color'];base=n['Group'].outputs['Foil color']
def render(suffix):
 for name, cam in [('upper',top),('underside',c)]:
  s.camera=cam;s.render.filepath=str(Path(name+'-'+suffix+'.png').absolute());b.ops.render.render(write_still=True)
render('shared')
g=n.new('ShaderNodeNewGeometry');g.label='Separate front/back optical response'
m=n.new('ShaderNodeMixRGB');m.name='Backface patina control';m.label='Tint underside only, not transmission';m.blend_type='MULTIPLY';m.inputs[2].default_value=(.62,.91,1.0,1)
nt.links.new(g.outputs['Backfacing'],m.inputs[0]);nt.links.new(base,m.inputs[1]);nt.links.new(m.outputs[0],i)
b.context.view_layer.update();assert all(M[k].matrix_world==v for k,v in old.items())
s.camera=c;b.ops.wm.save_as_mainfile(filepath=str(Path('split-dart-underside.blend').absolute()),compress=True)
render('tinted')
Path('scene.json').write_text(json.dumps(dict(same_existing_world_matrices=len(old),thin_film_link_unchanged=True,transmission_link_unchanged=True,multiplier=[.62,.91,1.0],samples=28),indent=2))
