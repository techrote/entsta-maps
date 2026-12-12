import bpy as b,json
from pathlib import Path
from mathutils import Vector
s=b.context.scene;M=b.data.objects
old={o.name:o.matrix_world.copy() for o in s.objects}
col=b.data.collections.new('08 Optional coloured wing lights');s.collection.children.link(col)
def add(name,pos,target,power,radi,color):
 d=b.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=radi;d.color=color
 o=b.data.objects.new(name,d);col.objects.link(o);o.location=pos;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();return o
l=[add('Violet wing',(-4,-3,6),(-1.5,0,0),850,5,(.75,.21,1)),add('Turquoise aperture',(4,3,5),(1.5,0,0),700,4,(.12,.69,1))]
b.context.view_layer.update()
assert all(M[k].matrix_world==v for k,v in old.items())
s.render.film_transparent=True;s.render.resolution_x=728;s.render.resolution_y=442;s.cycles.samples=24;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=6;s.render.image_settings.color_mode='RGBA'
a=M['01 Crosswind broadside'];v=M['02 Port watch oblique']
def render(name,cam):
 s.camera=cam;s.render.filepath=str(Path(name+'.png').absolute());b.ops.render.render(write_still=True)
for o in l:o.hide_render=True
render('control',a)
for o in l:o.hide_render=False
render('broadside',a);render('oblique',v)
s.camera=a;b.ops.wm.save_as_mainfile(filepath=str(Path('crosswind-coloured-wings.blend').absolute()),compress=True)
Path('scene.json').write_text(json.dumps(dict(unchanged_world_matrices=len(old),lamps=[list(o.location) for o in l],unmodified_foil=True,views=[a.name,v.name]),indent=2))
