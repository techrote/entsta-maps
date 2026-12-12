import bpy as b,hashlib,json
from pathlib import Path
raw=Path('donor.blend').read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=="80949e9fc1329fb83ed1ced151a91d605ed984f1"
s=b.context.scene; M=b.data.objects; m=b.data.materials['Dart foil']; N=m.node_tree.nodes; L=m.node_tree.links
P=N['Principled BSDF']; port=P.inputs['Thin Film Thickness']; old=port.links[0].from_socket
assert M['Upper foil-only rim'].data.energy==460
before={o.name:o.matrix_world.copy() for o in s.objects}
s.cycles.samples=24;s.cycles.use_denoising=False;s.cycles.seed=17;s.cycles.use_animated_seed=False
s.render.threads_mode='FIXED';s.render.threads=5;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
s.render.resolution_x=510;s.render.resolution_y=310;s.render.resolution_percentage=100
views=(('upper','Low solar aspect'),('under','Underside solar aspect'),('nadir','Nadir'))
def shot(group):
 for k,n in views:
  s.camera=M[n];s.render.filepath=str(Path(f'{group}-{k}.png').resolve());b.ops.render.render(write_still=True)
shot('base')
# Localized tint only; leave opacity, transmission, film and all lights unchanged.
base=P.inputs['Base Color']; old=base.links[0].from_socket
w=N.new('ShaderNodeLayerWeight');w.name='Grazing crease gate';w.inputs['Blend'].default_value=.57
norm=N.new('ShaderNodeTexNoise');norm.name='Selective film weathering';norm.inputs['Scale'].default_value=8;norm.inputs['Detail'].default_value=2
tight=N.new('ShaderNodeValToRGB');tight.color_ramp.elements[0].position=.44;tight.color_ramp.elements[1].position=.8
L.new(norm.outputs['Fac'],tight.inputs[0])
f=N.new('ShaderNodeMath');f.operation='MULTIPLY';L.new(w.outputs['Facing'],f.inputs[0]);L.new(tight.outputs[0],f.inputs[1])
a=N.new('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=.48;L.new(f.outputs[0],a.inputs[0])
r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.70,.89,1,1);r.color_ramp.elements[1].color=(1,.50,.94,1);L.new(w.outputs['Facing'],r.inputs[0])
m=N.new('ShaderNodeMixRGB');m.name='Crease tint only';m.blend_type='MULTIPLY';L.new(a.outputs[0],m.inputs[0]);L.new(old,m.inputs[1]);L.new(r.outputs[0],m.inputs[2]);L.new(m.outputs[0],base)
b.context.view_layer.update();assert all(M[k].matrix_world==v for k,v in before.items())
s.camera=M['Low solar aspect']
b.ops.wm.save_as_mainfile(filepath=str(Path('dart-crease-tint.blend').resolve()),compress=True)
shot('film')

