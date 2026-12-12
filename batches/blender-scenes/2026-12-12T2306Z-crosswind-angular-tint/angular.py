import bpy as b,os
s=b.context.scene
default=s.camera; w=s.render.resolution_x;h=s.render.resolution_y
s.render.resolution_x=640;s.render.resolution_y=400;s.render.resolution_percentage=100
s.cycles.samples=20;s.cycles.use_denoising=False
s.cycles.seed=37;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
cameras=['01 Crosswind broadside','02 Port watch oblique']
def render(prefix):
 for i,k in enumerate(cameras):
  s.camera=b.data.objects[k];s.render.filepath=os.path.abspath(prefix+str(i)+'.png');b.ops.render.render(write_still=True)
render('control')
d=b.data.materials['Dart foil'].node_tree
g=d.nodes['Group'];p=d.nodes['Principled BSDF'];l=d.nodes.new('ShaderNodeLayerWeight');l.label='Optical tint only; leave transmission from the donor';
r=d.nodes.new('ShaderNodeValToRGB');r.label='Mint face / orchid glancing';r.color_ramp.elements[0].color=(.76,.47,.99,1);r.color_ramp.elements[1].color=(.45,.95,.90,1);r.color_ramp.elements.new(.48).color=(.8,.80,.94,1)
m=d.nodes.new('ShaderNodeMixRGB');m.blend_type='MULTIPLY';m.inputs[0].default_value=.23;m.label='0.23 tint; same film thickness and transparency'
d.links.new(l.outputs['Facing'],r.inputs[0]);d.links.new(g.outputs['Foil color'],m.inputs[1]);d.links.new(r.outputs[0],m.inputs[2]);d.links.new(m.outputs[0],p.inputs['Base Color'])
render('angular')
s.camera=default
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('crosswind-angular.blend'),compress=True)
for col in ['02 Service yoke and spars','03 Broken departure gantry','04 Far limb and dust']:
 for o in list(b.data.collections[col].all_objects):
  if o is not None:o.hide_render=True
s.camera=default;s.render.filepath=os.path.abspath('isolated-foil.png');b.ops.render.render(write_still=True)
