import bpy as b,json
from pathlib import Path
s=b.context.scene;M=b.data.objects;upper=M['Upper foil-only rim'];e=upper.data.energy
before={o.name:o.matrix_world.copy() for o in s.objects}
s.cycles.samples=28;s.cycles.use_denoising=False;s.cycles.seed=17;s.cycles.use_animated_seed=False;s.render.threads_mode='FIXED';s.render.threads=6;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
for j,v in enumerate((1,.65,.40,0)):
 upper.data.energy=e*v
 for k,n in [('top','Low solar aspect'),('under','Underside solar aspect'),('nadir','Nadir')]:
  s.camera=M[n];s.render.filepath=str(Path(f'{k}-{j}.png').absolute());b.ops.render.render(write_still=True)
import os
selected=os.getenv('UPPER_SELECTION')
if selected:
 upper.data.energy=e*float(selected);s.camera=M['Underside solar aspect'];b.context.view_layer.update();assert all(M[k].matrix_world==v for k,v in before.items())
 b.ops.wm.save_as_mainfile(filepath=str(Path('split-dart-balanced-rim.blend').absolute()),compress=True)
