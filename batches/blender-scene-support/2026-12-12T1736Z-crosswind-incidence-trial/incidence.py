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
foils=set(b.data.collections['01 Foil skins'].all_objects)
fixed=[o for o in s.objects if o.type in ('MESH','CURVE') and o not in foils]
vis=[o.hide_render for o in fixed]
for yaw in [-18,0,18]:
 R=Matrix.Rotation(math.radians(yaw),3,'Z');cam.location=R@pos;cam.rotation_mode='QUATERNION';cam.rotation_quaternion=R.to_quaternion()@rot
 for o in fixed:o.hide_render=True
 m.inputs[0].default_value=0.;shot(str(yaw)+'-foil')
 for o,z in zip(fixed,vis):o.hide_render=z
 for n,f0 in [('control',0.),('lean',.18)]:
  m.inputs[0].default_value=f0;shot(str(yaw)+'-'+n)
