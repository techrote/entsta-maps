import bpy as b,math
from mathutils import Matrix,Vector
from pathlib import Path
s=b.context.scene;c=b.data.objects['01 Crosswind broadside'];s.camera=c
base=c.location.copy(); rot=c.rotation_euler.to_quaternion(); lamps=b.data.objects['Violet wing']; strength=lamps.data.energy
tr=[-36,-18,0,18,36]
foil=list(b.data.collections['01 Foil skins'].all_objects)
fixed=[o for o in s.objects if o.type in ('MESH','CURVE') and o not in foil];vis={o.name:o.hide_render for o in fixed}
s.render.resolution_x=520;s.render.resolution_y=315;s.cycles.samples=20;s.cycles.seed=25;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=6;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
def shot(n):
 s.render.filepath=str(Path(n+'.png').absolute());b.ops.render.render(write_still=True)
for i,z in enumerate(tr):
 R=Matrix.Rotation(math.radians(z),3,'Z');c.location=R@base;c.rotation_mode='QUATERNION';c.rotation_quaternion=R.to_quaternion()@rot
 lamps.data.energy=strength
 for o in fixed:o.hide_render=True
 shot(f'{i}-mask')
 for o in fixed:o.hide_render=vis[o.name]
 shot(f'{i}-as-is')
 lamps.data.energy=strength*.65
 shot(f'{i}-softer')
