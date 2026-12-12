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
# Layer Weight Facing is 0 near face-on and 1 near grazing. This is an art control, not polarization physics.
w=N.new('ShaderNodeLayerWeight');w.name='Facing Gate • presentation only';w.inputs['Blend'].default_value=.5
pow=N.new('ShaderNodeMath');pow.operation='POWER';pow.inputs[1].default_value=2;L.new(w.outputs['Facing'],pow.inputs[0])
mul=N.new('ShaderNodeMath');mul.operation='MULTIPLY';mul.name='Maximum artistic path shift (nm)';mul.inputs[1].default_value=18;L.new(pow.outputs[0],mul.inputs[0])
add=N.new('ShaderNodeMath');add.operation='ADD';L.new(old,add.inputs[0]);L.new(mul.outputs[0],add.inputs[1]);L.new(add.outputs[0],port)
b.context.view_layer.update();assert all(M[k].matrix_world==v for k,v in before.items())
s.camera=M['Low solar aspect']
b.ops.wm.save_as_mainfile(filepath=str(Path('dart-facing-film-18nm.blend').resolve()),compress=True)
shot('film')
