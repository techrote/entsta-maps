import bpy as b
from pathlib import Path
s=b.context.scene
names=[c.name for c in s.collection.children]
print(names)
F=next(c for c in s.collection.children if c.name.startswith('01 '))
assert 'foil' in F.name.lower() or 'membrane' in F.name.lower()
all_visibility={c.name:c.hide_render for c in s.collection.children}
for c in s.collection.children:
 if c!=F and 'camera' not in c.name.lower() and 'studio' not in c.name.lower() and 'light' not in c.name.lower():c.hide_render=True
s.render.film_transparent=True;s.cycles.samples=32;s.cycles.use_denoising=False
for f,n in [('broadside','01 Crosswind broadside'),('watch','02 Port watch oblique')]:
 s.camera=b.data.objects[n];s.render.filepath=str(Path(f+'-foil.png').resolve());b.ops.render.render(write_still=True)
for c in s.collection.children:c.hide_render=all_visibility[c.name]
