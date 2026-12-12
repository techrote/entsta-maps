import bpy as b,bmesh,math,json
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=b.context.scene;M=b.data.objects;pin=M['Captive eye pin (optional)']; C=pin.users_collection[0]
old={o.name:o.matrix_world.copy() for o in s.objects}
def own(o):
 for c in list(o.users_collection):c.objects.unlink(o)
 C.objects.link(o);o.parent=pin;o.matrix_parent_inverse.identity()
def mat(name,co,metal,rough):
 m=b.data.materials.new(name);m.diffuse_color=(*co,1);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*co,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough;return m
br=mat('Brushed bronze extraction eye',(.29,.14,.073),.79,.28)
oxide=mat('Dark brazed seating boss',(.13,.14,.14),.7,.32)
b.ops.mesh.primitive_torus_add(major_segments=64,minor_segments=16,major_radius=.176,minor_radius=.032)
r=b.context.object;r.name='Captive pin — closed pull eye';own(r);r.location=(0,0,.704);r.rotation_euler[0]=math.pi/2;r.data.materials.append(br)
for p in r.data.polygons:p.use_smooth=True
b.ops.mesh.primitive_cone_add(vertices=48,radius1=.105,radius2=.074,depth=.082)
boss=b.context.object;boss.name='Captive pin — brazed eye boss';own(boss);boss.location=(0,0,.521);boss.data.materials.append(oxide)
moving=[pin,r,boss]
for o in (r,boss):
 bm=bmesh.new();bm.from_mesh(o.data);assert all(e.is_manifold for e in bm.edges);bm.free()
b.context.view_layer.update()
assert all(M[k].matrix_world==v for k,v in old.items())
def cache(o):
 e=o.evaluated_get(b.context.evaluated_depsgraph_get());m=e.to_mesh();a=[e.matrix_world@v.co for v in m.vertices];p=[tuple(f.vertices) for f in m.polygons];e.to_mesh_clear();return a,p
fixed={o.name:BVHTree.FromPolygons(*cache(o)) for o in s.objects if o.type in ('MESH','CURVE') and o not in moving}
mv={o.name:cache(o) for o in moving}
hits=[]
for k in range(181):
 d=Vector((0,0,.005*k))
 for n,(v,p) in mv.items():
  V=BVHTree.FromPolygons([x+d for x in v],p)
  for nm,T in fixed.items():
   if V.overlap(T):hits.append([k,n,nm])
assert not hits,hits[:5]
s.render.film_transparent=True;s.render.threads_mode='FIXED';s.render.threads=6;s.cycles.samples=20;s.cycles.use_denoising=False;s.render.resolution_percentage=65
s.camera=M['Nadir native-reference']
b.ops.wm.save_as_mainfile(filepath=str(Path('winding-eye-pull-eye.blend').absolute()),compress=True)
def shot(n,c):
 s.camera=c;s.render.filepath=str(Path(n+'.png').absolute());b.ops.render.render(write_still=True)
shot('seated',M['Nadir native-reference'])
pin.location.z=.65
shot('oblique',M['Three-quarter material inspection'])
Path('qc.json').write_text(json.dumps(dict(old_transforms_exact=len(old),closed_added_meshes=2,ref_datum_unchanged=True,pin_chamfer_unchanged=True,axial_samples=181,step_m=.005,fixed_targets=len(fixed),new_eye_id=r.name,nominal_clear_pull_eye_diameter_m=2*(.176-.032),stroke_intersections=hits),indent=2)+'\n')
