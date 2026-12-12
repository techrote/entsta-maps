"""Use: blender -b wreckfold-fans.blend -t 8 -P veil.py"""
import bpy
from pathlib import Path
O=Path.cwd()
sc=bpy.context.scene
G=bpy.data.collections['01 • Three full-scale sail fans']
POLY=[[(.13,(.34,.34,.69)),(.38,(.70,.29,.44)),(.66,(.55,.45,.26)),(.93,(.56,.48,.43))],
      [(.13,(.23,.39,.67)),(.38,(.73,.23,.55)),(.66,(.36,.43,.64)),(.93,(.54,.46,.55))],
      [(.13,(.22,.56,.79)),(.38,(.45,.26,.50)),(.66,(.36,.55,.40)),(.93,(.53,.52,.45))]]
for i,o in enumerate(G.objects):
    for v in o.data.vertices:v.co.z=.13+(v.co.z-.13)*.54
    solid=next(m for m in o.modifiers if m.type=='SOLIDIFY');solid.thickness=.0022
    initial=o.data.materials[0];initial.use_fake_user=True
    foil=initial.copy();foil.name='Veil | '+o.name
    o.data.materials[0]=foil
    nt=foil.node_tree;N=nt.nodes;L=nt.links
    p=next(n for n in N if n.type=='BSDF_PRINCIPLED')
    out=next(n for n in N if n.type=='OUTPUT_MATERIAL')
    old=next(n for n in N if n.type=='GROUP')
    old.label='Original thickness and weathering preserved'
    ge=N.new('ShaderNodeNewGeometry');ge.location=(-1020,130)
    dot=N.new('ShaderNodeVectorMath');dot.operation='DOT_PRODUCT';dot.location=(-815,150)
    L.new(ge.outputs['Incoming'],dot.inputs[0]);L.new(ge.outputs['Normal'],dot.inputs[1])
    cos=N.new('ShaderNodeMath');cos.operation='ABSOLUTE';cos.label='Normal-to-view cosine';cos.location=(-615,150)
    L.new(dot.outputs['Value'],cos.inputs[0])
    hues=N.new('ShaderNodeValToRGB');hues.location=(-420,460);hues.label='Cool grazing → warm head-on'
    hues.color_ramp.interpolation='EASE'
    for j,(x,c) in enumerate(POLY[i]):
        e=hues.color_ramp.elements[j] if j<2 else hues.color_ramp.elements.new(x);e.position=x;e.color=(*c,1)
    L.new(cos.outputs[0],hues.inputs[0])
    L.new(hues.outputs[0],p.inputs['Base Color'])
    p.inputs['Metallic'].default_value=.53
    p.inputs['IOR'].default_value=1.39
    p.inputs['Transmission Weight'].default_value=.24
    L.new(hues.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=.065
    p.inputs['Coat Weight'].default_value=.29
    p.inputs['Coat Roughness'].default_value=.13
    smooth=N.new('ShaderNodeMath');smooth.operation='MULTIPLY';smooth.inputs[1].default_value=.76
    L.new(old.outputs['Roughness'],smooth.inputs[0]);L.new(smooth.outputs[0],p.inputs['Roughness'])
    # Explicit straight-alpha preview through the intact two-sided skin:
    # cross two surfaces, therefore the map is per surface rather than total transmission.
    aperture=N.new('ShaderNodeMapRange');aperture.label='Thinner optical path head-on';aperture.location=(-360,-310)
    for k,v in [('From Min',.1),('From Max',.95),('To Min',.30),('To Max',.72)]:aperture.inputs[k].default_value=v
    L.new(cos.outputs[0],aperture.inputs['Value'])
    clear=N.new('ShaderNodeBsdfTransparent');clear.location=(40,-210)
    mix=N.new('ShaderNodeMixShader');mix.location=(300,90)
    L.new(aperture.outputs[0],mix.inputs[0]);L.new(p.outputs[0],mix.inputs[1]);L.new(clear.outputs[0],mix.inputs[2]);L.new(mix.outputs[0],out.inputs['Surface'])
for o in bpy.data.collections['03 • Stitching and rigging'].objects:
    if 'interrupted stitch' not in o.name:continue
    o.data.bevel_depth*=.55
    for sp in o.data.splines:
        for p in sp.points:
            p.co.z=.13+(p.co.z-.13)*.54
sc.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.37
sc.cycles.samples=80;sc.cycles.use_denoising=False;sc.cycles.transparent_max_bounces=16
sc.camera=bpy.data.objects['Nadir • full assembly']
sc['Presentation']='Hand-authored view tint and straight-alpha optical-film visualization. Not metrology.'
bpy.ops.wm.save_as_mainfile(filepath=str(O/'wreckfold-veil.blend'),compress=True)
for name,path in [('Nadir • full assembly','nadir'),('Raking • full assembly','raking')]:
    sc.camera=bpy.data.objects[name]
    sc.render.filepath=str(O/(path+'.png'))
    bpy.ops.render.render(write_still=True)
