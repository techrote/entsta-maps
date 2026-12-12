import bpy as b
from pathlib import Path
s=b.context.scene;s.frame_set(1)
s.render.film_transparent=True;s.render.resolution_percentage=65;s.cycles.samples=20
cameras=[('plan',b.data.objects['Nadir']),('grazing',b.data.objects['Low solar aspect'])]
foil=b.data.materials['Dart foil']
metal=b.data.materials.new('Foil control · bare nickel');metal.use_nodes=True
p=next(n for n in metal.node_tree.nodes if n.type=='BSDF_PRINCIPLED');p.inputs['Base Color'].default_value=(.42,.43,.44,1);p.inputs['Metallic'].default_value=.72;p.inputs['Roughness'].default_value=.31
slots=[slot for o in s.objects for slot in o.material_slots if slot.material==foil];assert slots
def shot(tag):
 for n,c in cameras:
  s.camera=c;s.render.filepath=str(Path(n+'-'+tag+'.png').resolve());b.ops.render.render(write_still=True)
shot('foil')
for slot in slots:slot.material=metal
shot('metal')
for slot in slots:slot.material=foil
s.camera=cameras[0][1]
b.ops.wm.save_as_mainfile(filepath=str(Path('split-dart-ab.blend').resolve()))
