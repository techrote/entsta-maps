import bpy as b, json,struct
from pathlib import Path
s=b.context.scene;s.render.engine='CYCLES';s.cycles.samples=4;s.cycles.use_denoising=False
obj=[b.data.objects[n] for n in ('Free guide roller','Pinch roller')]
invariants={}
for i,o in enumerate(obj):
 invariants[o.name]=len(o.data.vertices)
 b.ops.object.select_all(action='DESELECT');o.select_set(True);b.context.view_layer.objects.active=o
 m=o.active_material.copy();m.name=f'Baked bronze roller {i}'
 o.active_material=m
 n=m.node_tree.nodes;l=m.node_tree.links
 p=n.get('Principled BSDF')
 im=b.data.images.new(f'Roughness roller {i}',128,128,alpha=False);im.colorspace_settings.name='Non-Color'
 tex=n.new('ShaderNodeTexImage');tex.image=im;n.active=tex
 b.ops.object.bake(type='ROUGHNESS',margin=4)
 im.filepath_raw=str(Path(f'roller-{i}-roughness.png').resolve());im.file_format='PNG';im.save()
 l.new(tex.outputs['Color'],p.inputs['Roughness'])
 # No portable tangent normal is attempted; keep base pigment and metalness for this fixture.
 for link in list(p.inputs['Normal'].links):l.remove(link)
 assert len(o.data.vertices)==invariants[o.name]
b.ops.object.select_all(action='DESELECT')
for o in obj:o.select_set(True)
b.context.view_layer.objects.active=obj[0]
b.ops.export_scene.gltf(filepath=str(Path('rollers-roughness-fixture.glb').resolve()),export_format='GLB',use_selection=True,export_animations=False)
x=Path('rollers-roughness-fixture.glb').read_bytes();j=json.loads(x[20:20+struct.unpack_from('<I',x,12)[0]])
assert len(j['meshes'])==2
mats=[m['pbrMetallicRoughness'] for m in j['materials']]
assert len(mats)==2 and all('metallicRoughnessTexture' in m for m in mats)
print('GLB embedded two independently baked metallic-roughness textures',len(x))
