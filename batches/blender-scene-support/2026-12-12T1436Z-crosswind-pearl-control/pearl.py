import bpy as b, json
from pathlib import Path
s=b.context.scene;m=b.data.materials['Dart foil']; t=m.node_tree; n=t.nodes; k=n['Principled BSDF']
assert not k.inputs['Emission Color'].is_linked and not k.inputs['Emission Strength'].is_linked
s.camera=b.data.objects['01 Crosswind broadside'];s.cycles.samples=24;s.cycles.use_denoising=False;s.render.resolution_x=728;s.render.resolution_y=442;s.render.resolution_percentage=100;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.render.threads_mode='FIXED';s.render.threads=6
def render(name):
 s.render.filepath=str(Path(name+'.png').absolute());b.ops.render.render(write_still=True)
render('baseline')
face=n.new('ShaderNodeLayerWeight');face.inputs['Blend'].default_value=.38
r=n.new('ShaderNodeValToRGB');pts=r.color_ramp.elements;pts[0].position=.08;pts[0].color=(.02,.045,.10,1);pts[1].position=.87;pts[1].color=(.31,.055,.22,1);pts.new(.49).color=(.035,.23,.21,1)
t.links.new(face.outputs['Facing'],r.inputs[0]);t.links.new(r.outputs['Color'],k.inputs['Emission Color']);k.inputs['Emission Strength'].default_value=.21
render('pearl')
