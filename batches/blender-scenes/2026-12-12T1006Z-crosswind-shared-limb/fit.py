import bpy as b, json
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view as p
from pathlib import Path
s=b.context.scene
s.render.film_transparent=True
s.render.resolution_percentage=65
s.cycles.samples=16
s.cycles.use_denoising=False
s.cycles.seed=7
cams=[b.data.objects[n] for n in ('01 Crosswind broadside','02 Port watch oblique')]
o=b.data.objects['Distant mineral crescent']
fixed={e.name:e.matrix_world.copy() for e in s.objects if e!=o}
def heights():
    return [max(float(p(s,c,o.matrix_world@v.co).y) for v in o.data.vertices) for c in cams]
def emit(n):
    s.render.filepath=str(Path(n+'.png').resolve())
    b.ops.render.render(write_still=True)
orig=heights()
def proj(v):
    a,c=[p(s,c,v) for c in cams]
    return Vector((a.y,c.y,a.x))
prev=o.location.copy()
base=proj(prev)
M=Matrix([list(proj(prev+Vector(tuple(int(i==j) for i in range(3))))-base) for j in range(3)]).transposed()
delta=M.inverted()@Vector((0,.205-orig[1],0))
o.location+=delta;b.context.view_layer.update()
fitted=heights()
depth=[p(s,c,o.location).z for c in cams]
assert abs(fitted[0]-orig[0])<.0002 and abs(fitted[1]-.205)<.0002
assert all(b.data.objects[n].matrix_world==m for n,m in fixed.items())
assert all(d>max(o.dimensions)*0.5 for d in depth)
near=s.view_layers[0];near.name='Foils and gantry'
far=s.view_layers.new('Distant limb')
near.layer_collection.children['04 Far limb and dust'].exclude=True
for name in ('01 Foil skins','02 Service yoke and spars','03 Broken departure gantry'):
    far.layer_collection.children[name].exclude=True
s.use_nodes=True
nodes=s.node_tree.nodes;nodes.clear()
layers=[]
for idx,layer in enumerate((far,near)):
    n=nodes.new('CompositorNodeRLayers');n.layer=layer.name;n.location=(-300,240-210*idx);layers.append(n)
over=nodes.new('CompositorNodeAlphaOver');over.location=(-30,135)
for i,n in enumerate(layers):s.node_tree.links.new(n.outputs['Image'],over.inputs[i+1])
comp=nodes.new('CompositorNodeComposite');comp.location=(200,135)
s.node_tree.links.new(over.outputs['Image'],comp.inputs['Image'])
s.camera=cams[0];s.render.filepath='//hero.png'
b.ops.wm.save_as_mainfile(filepath=str(Path('crosswind-shared-limb.blend').resolve()))
for c,n in zip(cams,['hero','port-watch']):
    s.camera=c;emit(n)
    s.use_nodes=False;near.use=False;emit(n+'-limb');near.use=True;s.use_nodes=True
Path('fit.json').write_text(json.dumps(dict(old_top=orig,new_top=fitted,delta_m=list(delta),old_limb=list(prev),new_limb=list(o.location),fixed_transforms=len(fixed),depths=depth,dimensions=[728,442],separate_shadow_layers=True),indent=2)+'\n')
