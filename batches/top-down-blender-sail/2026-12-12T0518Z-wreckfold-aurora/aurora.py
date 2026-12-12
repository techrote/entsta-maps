"""Blender 4.3: blender -b wreckfold-veil.blend -t 8 -P aurora.py
No edits to geometry, coverage inputs, original studio or cameras.
"""
import bpy, os
from pathlib import Path
P=Path.cwd()
sc=bpy.context.scene
cams=['Nadir • full assembly','Raking • full assembly']
sm=bpy.data.collections['01 • Three full-scale sail fans'].objects
g=bpy.data.node_groups.new('Aurora | selective diffraction veining','ShaderNodeTree')
for name,typ in [('Color','NodeSocketColor'),('Strength','NodeSocketFloat')]:
    g.interface.new_socket(name=name,in_out='OUTPUT',socket_type=typ)
N=g.nodes;L=g.links
def m(op,a,b=None,loc=(0,0),label=''):
    n=N.new('ShaderNodeMath');n.operation=op;n.location=loc;n.label=label
    for i,v in enumerate((a,b)):
        if v is None:continue
        if isinstance(v,(float,int)):n.inputs[i].default_value=v
        else:L.new(v,n.inputs[i])
    return n.outputs[0]
def v(op,a,b,loc):
    n=N.new('ShaderNodeVectorMath');n.operation=op;n.location=loc
    L.new(a,n.inputs[0])
    if isinstance(b,tuple):n.inputs[1].default_value=b
    else:L.new(b,n.inputs[1])
    return n.outputs['Value' if op=='DOT_PRODUCT' else 'Vector']
def scale(a,k,loc):
    n=N.new('ShaderNodeVectorMath');n.operation='SCALE';n.location=loc
    L.new(a,n.inputs[0]);n.inputs['Scale'].default_value=k;return n.outputs[0]
def ramp(inp,keys,loc,label):
    r=N.new('ShaderNodeValToRGB');r.location=loc;r.label=label;r.color_ramp.interpolation='EASE'
    for i,(x,c) in enumerate(keys):
        e=r.color_ramp.elements[i] if i<2 else r.color_ramp.elements.new(x);e.position=x
        if isinstance(c,(float,int)):c=(c,c,c)
        e.color=(*c,1)
    L.new(inp,r.inputs[0]);return r.outputs['Color']
ge=N.new('ShaderNodeNewGeometry');ge.location=(-1050,440)
obj=N.new('ShaderNodeTexCoord');obj.location=(-1100,-260)
reflect=v('REFLECT',scale(ge.outputs['Incoming'],-1,(-880,520)),ge.outputs['Normal'],(-695,515))
key=m('ABSOLUTE',v('DOT_PRODUCT',reflect,(-.39,-.31,.865),(-510,580)),loc=(-330,580))
rim=m('ABSOLUTE',v('DOT_PRODUCT',reflect,(.57,.48,.66),(-510,360)),loc=(-330,360))
glint=ramp(m('MAXIMUM',key,rim,(-150,530)),[(.59,0),(.77,.045),(.90,.65),(1,1)],(20,620),'Only folds near the reflected lights flare')
nr=N.new('ShaderNodeTexNoise');nr.location=(-865,-65);nr.inputs['Scale'].default_value=5.8;nr.inputs['Detail'].default_value=3.6
L.new(obj.outputs['Object'],nr.inputs['Vector'])
wear=ramp(nr.outputs['Fac'],[(.27,.09),(.52,.66),(.75,.96)],(-605,-75),'Patchy surviving coating')
face=m('ABSOLUTE',v('DOT_PRODUCT',ge.outputs['Incoming'],ge.outputs['Normal'],(-860,198)),loc=(-675,180))
phase=m('FRACT',m('ADD',m('MULTIPLY',face,2.22,(-485,175)),m('MULTIPLY',nr.outputs['Fac'],.93,(-470,-40)),(-280,170)),loc=(-90,150))
tint=ramp(phase,[(0,(.075,.25,1)),(.2,(.033,.66,.94)),(.4,(.23,.83,.55)),(.61,(1,.57,.185)),(.81,(.98,.11,.53)),(1,(.20,.43,.89))],(80,170),'One continuous diffraction cycle')
micro=N.new('ShaderNodeTexNoise');micro.location=(-640,-390);micro.inputs['Scale'].default_value=135;micro.inputs['Detail'].default_value=1.2
L.new(obj.outputs['Object'],micro.inputs['Vector'])
spark=ramp(micro.outputs['Fac'],[(.61,0),(.79,1)],(-370,-395),'Sparse microglints in surviving coating')
crest=m('MULTIPLY',glint,wear,(310,550))
s0=m('MULTIPLY',crest,1.87,(490,550))
s1=m('MULTIPLY',spark,m('MULTIPLY',crest,2.60,(320,-140)),(505,-150))
s2=m('ADD',.04,m('ADD',s0,s1,(680,290)),(860,290))
o=N.new('NodeGroupOutput');o.location=(1060,280)
L.new(tint,o.inputs['Color']);L.new(s2,o.inputs['Strength'])
for ob in sm:
    orig=ob.active_material;orig.use_fake_user=True
    mat=orig.copy();mat.name='Aurora | '+ob.name;ob.data.materials[0]=mat
    nt=mat.node_tree;p=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    group=nt.nodes.new('ShaderNodeGroup');group.node_tree=g;group.location=(-410,-510)
    group.label='Selective diffraction veins; coverage untouched'
    nt.links.new(group.outputs['Color'],p.inputs['Emission Color'])
    nt.links.new(group.outputs['Strength'],p.inputs['Emission Strength'])
    p.inputs['Coat Weight'].default_value=.37
    p.inputs['Coat Roughness'].default_value=.10
sc.render.image_settings.color_mode='RGBA'
if os.getenv('DRAFT'):
    sc.cycles.samples=20;sc.render.resolution_percentage=58
else:
    sc.cycles.samples=80;sc.render.resolution_percentage=100
    sc.camera=bpy.data.objects[cams[0]]
    sc['Aurora note']='Artist-directed angular sheen, not calibrated spectra or literal light emission.'
    bpy.ops.wm.save_as_mainfile(filepath=str(P/'wreckfold-aurora.blend'),compress=True)
for c,n in zip(cams,('nadir','raking')):
    sc.camera=bpy.data.objects[c];sc.render.filepath=str(P/(n+'.png'))
    bpy.ops.render.render(write_still=True)
