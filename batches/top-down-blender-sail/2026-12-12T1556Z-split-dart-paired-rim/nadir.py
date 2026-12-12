import bpy as b
from pathlib import Path
s=b.context.scene;s.camera=b.data.objects['Nadir']
for enabled,key in [(False,'control'),(True,'rim')]:
 for n in ['Lower foil-only rim','Upper foil-only rim']:b.data.objects[n].hide_render=not enabled
 s.render.filepath=str(Path('nadir-'+key+'.png').absolute());b.ops.render.render(write_still=True)
