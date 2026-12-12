import bpy, math
from mathutils import Vector
from pathlib import Path
b=bpy
s=b.context.scene
g=b.data.node_groups.new('Reverse veil • optional backing tint','ShaderNodeTree')
def sock(name,io,t):return g.interface.new_socket(name=name,in_out=io,socket_type=t)
sock('Original Color','INPUT','NodeSocketColor')
sock('Original Glint','INPUT','NodeSocketFloat')
sock('Back Mix','INPUT','NodeSocketFloat').default_value=.62
sock('Color','OUTPUT','NodeSocketColor')
sock('Glint','OUTPUT','NodeSocketFloat')
n=g.nodes;l=g.links
inp=n.new('NodeGroupInput');out=n.new('NodeGroupOutput');geo=n.new('ShaderNodeNewGeometry')
def mul(x,y):
 t=n.new('ShaderNodeMath');t.operation='MULTIPLY'
 for j,i in enumerate((x,y)):
  if isinstance(i,(float,int)):t.inputs[j].default_value=i
  else:l.new(i,t.inputs[j])
 return t.outputs[0]
back=mul(geo.outputs['Backfacing'],inp.outputs['Back Mix'])
t=n.new('ShaderNodeMixRGB');t.inputs[2].default_value=(.11,.193,.24,1)
l.new(back,t.inputs[0]);l.new(inp.outputs['Original Color'],t.inputs[1]);l.new(t.outputs[0],out.inputs['Color'])
q=n.new('ShaderNodeMath');q.operation='SUBTRACT';q.inputs[0].default_value=1;l.new(back,q.inputs[1])
l.new(mul(q.outputs[0],inp.outputs['Original Glint']),out.inputs['Glint'])
for m in b.data.materials:
 if not m.name.startswith('Aurora |'):continue
 t=m.node_tree;k=t.nodes.new('ShaderNodeGroup');k.node_tree=g
 p=t.nodes.get('Principled BSDF')
 for i,o,nm in [('Original Color','Color','Base Color'),('Original Glint','Glint','Emission Strength')]:
  link=p.inputs[nm].links[0]; src=link.from_socket;t.links.remove(link);t.links.new(src,k.inputs[i]);t.links.new(k.outputs[o],p.inputs[nm])
top=b.data.objects['Plan witness'];ob=b.data.objects['Working 3D view']
def copycam(src,n,pos):
 o=src.copy();o.data=src.data.copy();s.collection.objects.link(o);o.name=n;o.location=pos;o.rotation_euler=(Vector((2.8,0,0))-o.location).to_track_quat('-Z','Y').to_euler();return o
rear=copycam(ob,'Reverse 3D witness',(10,-11,-10))
# Same static lighting in both A/B and all views. Additional low-energy reverse fill is intentionally common.
lda=b.data.lights.new('Common reverse soft bounce','AREA');lda.energy=340;lda.size=7;lda.color=(.72,.83,1)
lo=b.data.objects.new(lda.name,lda);s.collection.objects.link(lo);lo.location=(0,-3,-7);lo.rotation_euler=(Vector((3,0,0))-lo.location).to_track_quat('-Z','Y').to_euler()
ms=[m.node_tree.nodes for m in b.data.materials if m.name.startswith('Aurora |')]
groups=[next(k for k in nodes if k.type=='GROUP' and k.node_tree==g) for nodes in ms]
s.cycles.samples=40;s.cycles.use_adaptive_sampling=False;s.cycles.use_denoising=False;s.cycles.seed=12;s.render.resolution_x=790;s.render.resolution_y=606
s.frame_set(96);s.camera=ob
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(Path('ginkgo-reverse.blend').resolve()),compress=True)
for label,cam in [('plan',top),('back',rear)]:
 s.camera=cam
 for tag,mix in [('control',0.),('veil',.62)]:
  for q in groups:q.inputs['Back Mix'].default_value=mix
  s.render.filepath=str(Path(label+'-'+tag+'.png').resolve());b.ops.render.render(write_still=True)
