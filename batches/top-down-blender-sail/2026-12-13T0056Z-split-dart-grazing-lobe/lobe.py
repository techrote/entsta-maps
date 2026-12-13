import bpy as b,hashlib,json
from pathlib import Path
s=b.context.scene;M=b.data.objects
m=b.data.materials['Dart foil'];T=m.node_tree;N=T.nodes;L=T.links;P=N['Principled BSDF'];out=N['Material Output']
cover=N['Mix Shader']
specslot=next(q for q in cover.inputs if q.links and q.links[0].from_node==P)
s.cycles.samples=24;s.cycles.use_denoising=False;s.cycles.seed=17;s.cycles.use_animated_seed=False
s.render.resolution_x=510;s.render.resolution_y=310;s.render.resolution_percentage=100;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
xyz={o.name:o.matrix_world.copy() for o in s.objects}
views=(('upper','Low solar aspect'),('under','Underside solar aspect'),('nadir','Nadir'))
def shot(k):
 for tag,cam in views:
  s.camera=M[cam];s.render.filepath=str(Path(f'{k}-{tag}.png').resolve());b.ops.render.render(write_still=True)
shot('control')
G=b.data.node_groups.new('Split Dart | selective grazing specular supplement','ShaderNodeTree')
G.interface.new_socket(name='Existing foil',in_out='INPUT',socket_type='NodeSocketShader')
G.interface.new_socket(name='Result',in_out='OUTPUT',socket_type='NodeSocketShader')
n=G.nodes;l=G.links
i=n.new('NodeGroupInput');o=n.new('NodeGroupOutput')
weight=n.new('ShaderNodeLayerWeight');weight.inputs['Blend'].default_value=.56
gate=n.new('ShaderNodeValToRGB');gate.color_ramp.elements[0].position=.25;gate.color_ramp.elements[1].position=.84
noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=7.5;noise.inputs['Detail'].default_value=2
choose=n.new('ShaderNodeMath');choose.operation='MULTIPLY'
l.new(noise.outputs['Fac'],choose.inputs[1]);l.new(gate.outputs[0],choose.inputs[0]);l.new(weight.outputs['Facing'],gate.inputs[0])
strength=n.new('ShaderNodeMath');strength.operation='MULTIPLY';strength.inputs[1].default_value=.36;l.new(choose.outputs[0],strength.inputs[0])
col=n.new('ShaderNodeValToRGB');col.color_ramp.elements[0].color=(.85,.59,.38,1);col.color_ramp.elements[1].color=(.52,.86,.99,1);col.color_ramp.elements.new(.55).color=(.91,.65,.92,1)
l.new(weight.outputs['Facing'],col.inputs[0])
gl=n.new('ShaderNodeBsdfAnisotropic');gl.inputs['Roughness'].default_value=.21
l.new(col.outputs[0],gl.inputs['Color'])
mix=n.new('ShaderNodeMixShader');l.new(strength.outputs[0],mix.inputs[0]);l.new(i.outputs[0],mix.inputs[1]);l.new(gl.outputs[0],mix.inputs[2]);l.new(mix.outputs[0],o.inputs[0])
g=N.new('ShaderNodeGroup');g.node_tree=G;L.new(P.outputs[0],g.inputs[0]);L.new(g.outputs[0],specslot)
b.context.view_layer.update();assert all(M[k].matrix_world==x for k,x in xyz.items())
s.camera=M['Low solar aspect'];b.ops.wm.save_as_mainfile(filepath=str(Path('split-dart-grazing-lobe.blend').resolve()),compress=True)
shot('lobe')
