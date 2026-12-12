"""Run: blender -b shear-junction.blend -t 8 -P foil.py"""
import bpy
from pathlib import Path
O=Path.cwd()
sc=bpy.context.scene
foil=bpy.data.objects['Buckled sail foil with open tears']
control=foil.data.materials[0]
study=control.copy(); study.name='Counterfoil | weathered thin film'
nt=study.node_tree
bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
print('SOCKETS',list(bs.inputs.keys()), flush=True)
assert 'Thin Film Thickness' in bs.inputs and 'Thin Film IOR' in bs.inputs
g=bpy.data.node_groups.new('Counterfoil | coating wear and thickness','ShaderNodeTree')
g.interface.new_socket(name='Thickness (nm)',in_out='OUTPUT',socket_type='NodeSocketFloat')
g.interface.new_socket(name='Film IOR',in_out='OUTPUT',socket_type='NodeSocketFloat')
out=g.nodes.new('NodeGroupOutput');out.location=(520,0)
coord=g.nodes.new('ShaderNodeTexCoord');coord.location=(-560,0)
grain=g.nodes.new('ShaderNodeTexNoise');grain.location=(-340,0)
grain.inputs['Scale'].default_value=6.0
grain.inputs['Detail'].default_value=2.0
g.links.new(coord.outputs['Object'],grain.inputs['Vector'])
r=g.nodes.new('ShaderNodeValToRGB');r.label='Scuffed → surviving coating';r.location=(-100,0)
r.color_ramp.interpolation='EASE'
for e,p,v in ((r.color_ramp.elements[0],.29,0),(r.color_ramp.elements[1],.74,.73)):
    e.position=p;e.color=(v,v,v,1)
e=r.color_ramp.elements.new(.53);e.color=(.57,.57,.57,1)
g.links.new(grain.outputs['Fac'],r.inputs[0])
m=g.nodes.new('ShaderNodeMath');m.operation='MULTIPLY'; m.inputs[1].default_value=490;m.location=(180,0)
g.links.new(r.outputs['Color'],m.inputs[0]);g.links.new(m.outputs[0],out.inputs['Thickness (nm)'])
ior=g.nodes.new('ShaderNodeValue');ior.outputs[0].default_value=1.38;ior.location=(150,-190)
g.links.new(ior.outputs[0],out.inputs['Film IOR'])
node=nt.nodes.new('ShaderNodeGroup');node.node_tree=g;node.label='View dependence evaluated by Cycles';node.location=(-320,-190)
nt.links.new(node.outputs[0],bs.inputs['Thin Film Thickness'])
nt.links.new(node.outputs[1],bs.inputs['Thin Film IOR'])
art=study.copy();art.name='Counterfoil | thin film + restrained grazing tint'
an=art.node_tree; ap=next(n for n in an.nodes if n.type=='BSDF_PRINCIPLED')
lf=an.nodes.new('ShaderNodeLayerWeight');lf.location=(-730,275)
lf.inputs['Blend'].default_value=.5
ramp=an.nodes.new('ShaderNodeValToRGB');ramp.label='Vacuum gold • muted rose • jade glints';ramp.location=(-510,275)
ramp.color_ramp.interpolation='EASE'
stops=[(0,(.52,.30,.117,1)),(.28,(.47,.21,.32,1)),(.58,(.15,.32,.32,1)),(1,(.23,.23,.48,1))]
for k,(pos,col) in enumerate(stops):
    e=ramp.color_ramp.elements[k] if k<2 else ramp.color_ramp.elements.new(pos)
    e.position=pos;e.color=col
an.links.new(lf.outputs['Facing'],ramp.inputs[0])
mix=an.nodes.new('ShaderNodeMixRGB');mix.label='Coating only on surviving foil';mix.location=(-170,290)
mix.inputs[1].default_value=ap.inputs['Base Color'].default_value
gn=next(n for n in an.nodes if n.type=='GROUP' and n.node_tree==g)
norm=an.nodes.new('ShaderNodeMath');norm.operation='MULTIPLY';norm.inputs[1].default_value=.0017
an.links.new(gn.outputs[0],norm.inputs[0]);an.links.new(norm.outputs[0],mix.inputs[0])
an.links.new(ramp.outputs['Color'],mix.inputs[2]);an.links.new(mix.outputs[0],ap.inputs['Base Color'])
study.use_fake_user=True
def setup():
    sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=24
    sc.cycles.use_denoising=False;sc.cycles.use_adaptive_sampling=False;sc.cycles.seed=47
    sc.render.image_settings.color_mode='RGBA';sc.render.film_transparent=True
    sc.render.resolution_percentage=100
setup()
top=bpy.data.objects['90-degree nadir (source camera)']
rake=bpy.data.objects['Raking material inspection']
print('COUNTS',len(foil.data.vertices),len(foil.data.polygons),len(bpy.data.objects),sc.view_settings.view_transform,sc.view_settings.exposure,flush=True)
# A linked material override isn't needed: controls stay stored as distinct named materials.
control.use_fake_user=True
foil.data.materials[0]=art
sc.camera=top
sc['foil_study']='A/B uses original material; film changes only Principled film inputs; tint adds stylized angle-dependent base color.'
bpy.ops.wm.save_as_mainfile(filepath=str(O/'counterfoil.blend'),compress=True)
for cam,view in ((top,'nadir'),(rake,'rake')):
    sc.camera=cam
    for mat,state in ((control,'control'),(study,'film'),(art,'tint')):
        foil.data.materials[0]=mat
        sc.render.filepath=str(O/(view+'-'+state+'.png'))
        bpy.ops.render.render(write_still=True)
