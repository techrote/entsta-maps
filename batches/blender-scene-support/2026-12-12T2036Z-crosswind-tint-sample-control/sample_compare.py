import bpy as b,math
from mathutils import Matrix
from pathlib import Path
s=b.context.scene; cam=b.data.objects['01 Crosswind broadside'];s.camera=cam
pos=cam.location.copy(); rot=cam.rotation_euler.to_quaternion()
t=b.data.materials['Dart foil'].node_tree;N=t.nodes;L=t.links
base=N['Group'].outputs['Foil color'];bs=N['Principled BSDF']
f=N.new('ShaderNodeLayerWeight');f.inputs['Blend'].default_value=.5
r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.19;r.color_ramp.elements[0].color=(.26,.43,.60,1)
r.color_ramp.elements[1].position=.74;r.color_ramp.elements[1].color=(.57,.27,.43,1)
m=N.new('ShaderNodeMixRGB');m.blend_type='MIX';L.new(f.outputs['Facing'],r.inputs[0]);L.new(base,m.inputs[1]);L.new(r.outputs[0],m.inputs[2]);L.new(m.outputs[0],bs.inputs['Base Color'])
s.render.resolution_x=520;s.render.resolution_y=315;s.render.resolution_percentage=100
s.cycles.samples=20;s.cycles.seed=25;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
def shot(n):
 s.render.filepath=str(Path(n+'.png').absolute());b.ops.render.render(write_still=True)

s.cycles.use_adaptive_sampling=False
for samples in (20,96):
 s.cycles.samples=samples
 for label,seed,mix in (('control',25,0.),('tint',25,.18),('noise',26,0.)):
  s.cycles.seed=seed
  m.inputs[0].default_value=mix
  shot(f'{samples}-{label}')
