import bpy as b, json, math, os, hashlib
from pathlib import Path
p=Path('donor.blend').read_bytes()
assert hashlib.sha1(('blob %d\0'%len(p)).encode()+p).hexdigest()=='0c4f7bd264931e513acd264435b96c77f288a9b3'
s=b.context.scene; s.cycles.samples=14;s.cycles.seed=31
s.render.resolution_x=810;s.render.resolution_y=405
anchors=['MATE_INBOUND','MATE_CENTRAL','DAMAGE_FORK_NOT_A_SOCKET']
def shot(n):
    s.render.filepath=os.path.abspath(n+'.png');b.ops.render.render(write_still=True)
src=list(s.objects)
names={o.name:o for o in src}
source_pos={n:list(names[n].matrix_world.translation) for n in anchors}
shot("original")
def emit(n):
    b.ops.object.select_all(action='DESELECT')
    for o in src:
        if o.type not in ('CAMERA','LIGHT'):o.select_set(True)
    b.ops.export_scene.gltf(filepath=os.path.abspath(n+'.glb'),export_format='GLB',use_selection=True,export_materials='EXPORT')
emit('default')
report={}
for m in [m for m in b.data.materials if m.use_nodes]:
    t=m.node_tree
    shader=next((n for n in t.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if not shader:continue
    ramp=next((n for n in t.nodes if n.type=='VALTORGB'),None)
    color=tuple(ramp.color_ramp.evaluate(.50)) if ramp else tuple(shader.inputs['Base Color'].default_value)
    foil=m.name.startswith('Opaline foil')
    if foil:color=(.36,.28,.38,1)
    bset={}
    for k in ['Metallic','Roughness','Alpha','IOR','Transmission Weight','Coat Weight','Specular IOR Level']:
        v=shader.inputs.get(k)
        if v:bset[k]=v.default_value
    # Keep explicit surface class and opacity; linked procedurals are not
    # exportable and are replaced only in this in-memory fallback.
    for k,value in {'Base Color':color,**bset}.items():
        for link in list(shader.inputs[k].links):t.links.remove(link)
        shader.inputs[k].default_value=value
    for link in list(shader.inputs['Normal'].links):t.links.remove(link)
    report[m.name]={'base_color_linear':color,**bset}
emit('fallback')
measure={}
for key in ['default','fallback']:
    for o in src:
        if o.type not in ('CAMERA','LIGHT'):o.hide_render=True
    old=set(s.objects)
    b.ops.import_scene.gltf(filepath=os.path.abspath(key+'.glb'))
    imported=[o for o in s.objects if o not in old]
    obs={o.name[:-4] if o.name.endswith('.001') else o.name:o for o in imported}
    positions={n:list(obs[n].matrix_world.translation) for n in anchors}
    gap=max(math.dist(source_pos[i],positions[i]) for i in anchors)
    count=sum(o.type=='MESH' for o in imported)
    assert count==324 and gap<1e-6,(gap,count,positions)
    measure[key]={'count':count,'max_anchor_drift':gap,'bytes':Path(key+'.glb').stat().st_size,
      'anchors':positions,'foil_nodes':[n.bl_idname for n in obs['Sail | perforated warped film'].data.materials[0].node_tree.nodes]}
    shot(key)
    for o in imported:b.data.objects.remove(o,do_unlink=True)
    for o in src:
        if o.type not in ('CAMERA','LIGHT'):o.hide_render=False
Path('transfer.json').write_text(json.dumps({'source_anchors':source_pos,'fallback_materials':report,'returns':measure},indent=2)+'\n')
print('RESULT',measure)

