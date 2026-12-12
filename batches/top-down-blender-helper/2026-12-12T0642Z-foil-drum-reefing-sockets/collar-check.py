import bpy, json, struct
from mathutils import Vector
from pathlib import Path
b=bpy; s=b.context.scene
foil=b.data.objects["Torn tension film"]
edges={}
for p in foil.data.polygons:
    for key in p.edge_keys:
        edges[key]=edges.get(key,0)+1
boundary={i for edge,count in edges.items() if count==1 for i in edge}
samples=[0,17,34]
assert all(i in boundary for i in samples)
markers={
    "frame_fork":b.data.objects["A · bored fork center"].location,
    "frame_clevis":b.data.objects["B · fractured clevis center"].location,
    "spool_left":Vector((-1.97,0,0)),
    "spool_right":Vector((3.36,0,0)),
}
for i,num in enumerate(samples):
    markers[f"foil_root_{i}"]=foil.matrix_world@foil.data.vertices[num].co
assert abs((markers["frame_clevis"]-markers["frame_fork"]).length-8)<1e-5
assert abs((markers["spool_right"]-markers["spool_left"]).length-5.33)<1e-5
b.ops.object.select_all(action='DESELECT')
for name,xyz in markers.items():
    o=b.data.objects.new('FD_'+name,None);s.collection.objects.link(o);o.location=xyz;o.select_set(True)
b.ops.export_scene.gltf(filepath=str(Path('anchors.glb').resolve()),use_selection=True,export_format='GLB')
raw=Path('anchors.glb').read_bytes()
n,t=struct.unpack_from('<I4s',raw,12)
assert t==b'JSON'
nodes={a["name"][3:]:a.get("translation",[0,0,0]) for a in json.loads(raw[20:20+n])["nodes"]}
assert nodes.keys()==markers.keys()
for name,(x,y,z) in markers.items():
    assert (Vector(nodes[name])-Vector((x,z,-y))).length<1e-6
r=markers['foil_root_1']
closest=Vector((max(-1.97,min(r.x,3.36)),0,0))
gap=(r-closest).length-.56
out=dict(blender={k:list(v) for k,v in markers.items()},glb=nodes,foil_boundary_indices=samples,midpoint_clearance_to_spool_m=gap,spool_radius_m=.56)
Path('anchors.json').write_text(json.dumps(out,indent=2)+'\n')
