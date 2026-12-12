import bpy as b,json
from pathlib import Path
s=b.context.scene
l=[b.data.objects[n] for n in ('Violet wing','Turquoise aperture')]
foil=list(b.data.collections['01 Foil skins'].all_objects)
receivers=b.data.collections.new('Optical light receivers only')
for o in foil:receivers.objects.link(o)
cam=b.data.objects['01 Crosswind broadside'];s.camera=cam
s.render.film_transparent=True;s.render.resolution_x=728;s.render.resolution_y=442;s.cycles.samples=24;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=6;s.render.image_settings.color_mode='RGBA'
def shot(n):
 s.render.filepath=str(Path(n+'.png').absolute());b.ops.render.render(write_still=True)
for o in l:o.hide_render=True
shot('control')
for o in l:o.hide_render=False
shot('whole')
for o in l:o.light_linking.receiver_collection=receivers
shot('foil-only')
Path('setup.json').write_text(json.dumps(dict(camera=cam.name,receivers=[o.name for o in foil],samples=24,size=[728,442])))
