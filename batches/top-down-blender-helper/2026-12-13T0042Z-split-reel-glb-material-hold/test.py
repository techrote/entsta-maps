import bpy as b, math, json, os
s=b.context.scene
names=['MATE_INBOUND','MATE_CENTRAL','DAMAGE_FORK_NOT_A_SOCKET']
def pose(obs):
 return {n:list(obs[n].matrix_world.translation) for n in names}
src=list(s.objects); a={o.name:o for o in src};p=pose(a)
s.cycles.samples=14;s.cycles.seed=31;s.render.resolution_x=810;s.render.resolution_y=405
s.render.filepath=os.path.abspath('original.png');b.ops.render.render(write_still=True)
b.ops.object.select_all(action='DESELECT')
for o in src:
 if o.type not in ('CAMERA','LIGHT'):o.select_set(True)
b.ops.export_scene.gltf(filepath=os.path.abspath('probe.glb'),export_format='GLB',use_selection=True,export_materials='EXPORT')
b.ops.object.select_all(action='DESELECT')
b.ops.import_scene.gltf(filepath=os.path.abspath('probe.glb'))
obs={o.name[:-4]:o for o in s.objects if o not in src and o.name.endswith('.001')}
q=pose(obs)
for o in src:
 if o.type not in ('CAMERA','LIGHT'):o.hide_render=True
s.render.filepath=os.path.abspath('glb.png');b.ops.render.render(write_still=True)
film=a['Sail | perforated warped film'];film1=obs[film.name]
m=film.data.materials[0];n=film1.data.materials[0]
stats=dict(anchors_source=p,anchors_return=q,max_anchor_drift=max(math.dist(p[k],q[k]) for k in p),renderable_src=sum(o.type in ('MESH','CURVE') for o in src),renderable_return=sum(o.type=='MESH' for o in s.objects if o not in src),source_foil_nodes=[v.bl_idname for v in m.node_tree.nodes],return_foil_nodes=[v.bl_idname for v in n.node_tree.nodes])
print('RESULT',stats)
open('test.json','w').write(json.dumps(stats,indent=2))
