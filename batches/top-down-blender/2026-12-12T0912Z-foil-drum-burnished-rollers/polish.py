import bpy as b, json
from pathlib import Path
s=b.context.scene
objects=[b.data.objects[x] for x in ('Free guide roller','Pinch roller')]
C=b.data.objects['03 Leader contact inspection']
top=b.data.objects['Nadir']
geom={o.name:(tuple(tuple(v.co) for v in o.data.vertices) if o.type=='MESH' else None,tuple(o.matrix_world)) for o in s.objects}
settings=(s.render.resolution_percentage,s.cycles.samples,s.cycles.use_denoising,s.camera)
s.render.film_transparent=True;s.cycles.samples=12;s.cycles.use_denoising=False;s.render.resolution_percentage=75
def emit(name,c):
 s.camera=c;s.render.filepath=str(Path(name+'.png').resolve());b.ops.render.render(write_still=True)
emit('detail-before',C)
emit('nadir-before',top)
mat=b.data.materials['Bronze catches'].copy();mat.name='Burnished roller bronze · scoring belt'
for o in objects:o.data.materials[0]=mat
t=mat.node_tree;n=t.nodes; l=t.links; p=n.get('Principled BSDF'); c=n.new('ShaderNodeTexCoord')
w=n.new('ShaderNodeTexWave');w.wave_type='BANDS';w.bands_direction='Z';w.inputs['Scale'].default_value=19;w.inputs['Distortion'].default_value=1.1;w.inputs['Detail Scale'].default_value=3
l.new(c.outputs['Generated'],w.inputs['Vector'])
r=n.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=.24;r.inputs['To Max'].default_value=.46;l.new(w.outputs['Fac'],r.inputs[0]);l.new(r.outputs[0],p.inputs['Roughness'])
emit('detail',C);emit('nadir',top)
assert all((tuple(tuple(v.co) for v in o.data.vertices) if o.type=='MESH' else None,tuple(o.matrix_world))==geom[o.name] for o in s.objects)
assert len(b.data.libraries)==0
s.render.resolution_percentage,s.cycles.samples,s.cycles.use_denoising,s.camera=settings
b.ops.wm.save_as_mainfile(filepath=str(Path('burnished-rollers.blend').resolve()),compress=True)
