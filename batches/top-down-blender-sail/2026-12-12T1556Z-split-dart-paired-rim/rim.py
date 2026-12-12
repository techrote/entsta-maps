import bpy as b,json
from pathlib import Path
from mathutils import Vector
s=b.context.scene; M=b.data.objects; old={o.name:o.matrix_world.copy() for o in s.objects}
meshes=[o for o in s.objects if o.type=='MESH']
foil=[o for o in meshes if any(m.material and m.material.name=='Dart foil' for m in o.material_slots)]
nt=b.data.materials['Dart foil'].node_tree
# Remove the rejected backface tint from both states; hold the same foil material for A/B.
nt.links.new(nt.nodes['Group'].outputs['Foil color'],nt.nodes['Principled BSDF'].inputs['Base Color'])
s.cycles.samples=28;s.cycles.seed=17;s.cycles.use_animated_seed=False
s.render.threads_mode='FIXED';s.render.threads=6
cams=[('upper',M['Low solar aspect']),('under',M['Underside solar aspect'])]
def passes(k):
 for n,c in cams:
  s.camera=c;s.render.filepath=str(Path(n+'-'+k+'.png').absolute());b.ops.render.render(write_still=True)
passes('control')
prev={o.name:o.hide_render for o in meshes}
for o in meshes:
 if o not in foil:o.hide_render=True
passes('foilmask')
for o in meshes:o.hide_render=prev[o.name]
rec=b.data.collections.new('Only the independent foil leaves receive the paired rim')
for o in foil:rec.objects.link(o)
lights=[]
for z in (-4.0,4.0):
 d=b.data.lights.new('Mirrored near-grazing foil key','AREA')
 d.energy=1150;d.shape='DISK';d.size=3.2;d.color=(.91,.96,1)
 o=b.data.objects.new('Lower foil-only rim' if z<0 else 'Upper foil-only rim',d)
 s.collection.objects.link(o);o.location=(0,7.0,z)
 o.rotation_euler=(Vector((0,0,0))-o.location).to_track_quat('-Z','Y').to_euler()
 o.light_linking.receiver_collection=rec
 lights.append(o.name)
b.context.view_layer.update();assert all(M[k].matrix_world==v for k,v in old.items())
s.camera=M['Underside solar aspect'];b.ops.wm.save_as_mainfile(filepath=str(Path('split-dart-paired-rim.blend').absolute()),compress=True)
passes('rim')
Path('scene.json').write_text(json.dumps(dict(control_world_matrices=len(old),receivers=[o.name for o in foil],light_objects=lights,exposure=s.view_settings.exposure,samples=s.cycles.samples,seed=s.cycles.seed),indent=2)+'\n')
