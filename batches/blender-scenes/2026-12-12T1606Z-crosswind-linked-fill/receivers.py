import bpy as b,json
from pathlib import Path
s=b.context.scene; before={o.name:o.matrix_world.copy() for o in s.objects}
lights=[b.data.objects[n] for n in ('Violet wing','Turquoise aperture')]
foil=list(b.data.collections['01 Foil skins'].all_objects)
R=b.data.collections.new('Crosswind optical fills — foil leaves only')
for o in foil:R.objects.link(o)
cams=[q for q in s.objects if q.type=='CAMERA']
print('CAMERAS',[q.name for q in cams])
s.render.film_transparent=True;s.render.resolution_x=728;s.render.resolution_y=442;s.cycles.samples=24;s.cycles.seed=25;s.cycles.use_animated_seed=False;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=6;s.render.image_settings.color_mode='RGBA'
def shot(n):
 s.render.filepath=str(Path(n+'.png').absolute());b.ops.render.render(write_still=True)
fixed=[o for o in s.objects if o.type in ('MESH','CURVE') and o not in foil]; visibility={o.name:o.hide_render for o in fixed}
for j,c in enumerate(cams):
 s.camera=c
 for o in lights:o.light_linking.receiver_collection=None;o.hide_render=True
 shot(f'{j}-control')
 for o in fixed:o.hide_render=True
 shot(f'{j}-mask')
 for o in fixed:o.hide_render=visibility[o.name]
 for o in lights:o.hide_render=False
 shot(f'{j}-whole')
 for o in lights:o.light_linking.receiver_collection=R
 shot(f'{j}-linked')
s.camera=b.data.objects['01 Crosswind broadside'];b.context.view_layer.update()
assert all(b.data.objects[k].matrix_world==v for k,v in before.items())
b.ops.wm.save_as_mainfile(filepath=str(Path('crosswind-linked.blend').absolute()),compress=True)
Path('scene.json').write_text(json.dumps(dict(transforms_preserved=len(before),cameras=[q.name for q in cams],light_receiver=[q.name for q in foil],lamps=[o.name for o in lights],samples=s.cycles.samples,seed=s.cycles.seed),indent=2)+'\n')
