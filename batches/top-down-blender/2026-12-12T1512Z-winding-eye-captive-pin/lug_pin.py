import bpy as b,bmesh,json,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
s=b.context.scene; M=b.data.objects
old={o.name:o.matrix_world.copy() for o in s.objects}
q=M['Datum surviving lug'].location;c=b.data.collections.new('Optional captive auger pin');s.collection.children.link(c)
N=96; prof=[(.225,-.39),(.245,-.36),(.245,.35),(.26,.375),(.36,.385),(.36,.438),(.29,.466),(.18,.49)]
P=[(r*math.cos(i*math.tau/N),r*math.sin(i*math.tau/N),z) for r,z in prof for i in range(N)]
F=[tuple(reversed(range(N))),tuple((len(prof)-1)*N+i for i in range(N))]+[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(len(prof)-1) for i in range(N)]
m=b.data.meshes.new('Closed chamfered pin');m.from_pydata(P,[],F);m.update();o=b.data.objects.new('Captive eye pin (optional)',m);c.objects.link(o);o.location=(q.x,q.y,0)
bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));assert all(e.is_manifold for e in bm.edges);bm.to_mesh(m);bm.free()
new=b.data.materials.new('Dark captured pin alloy');new.use_nodes=True;pp=new.node_tree.nodes['Principled BSDF'];pp.inputs['Base Color'].default_value=(.16,.21,.23,1);pp.inputs['Metallic'].default_value=.7;pp.inputs['Roughness'].default_value=.28;m.materials.append(new)
dg=b.context.evaluated_depsgraph_get(); b.context.view_layer.update()
targets={}
for obj in s.objects:
 if obj==o or obj.type not in ('MESH','CURVE'):continue
 e=obj.evaluated_get(dg);me=e.to_mesh();targets[obj.name]=BVHTree.FromPolygons([e.matrix_world@v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons]);e.to_mesh_clear()
hits={}
for i in range(181):
 dz=i*.005;vv=[o.matrix_world@Vector(v)+Vector((0,0,dz)) for v in P];B=BVHTree.FromPolygons(vv,F)
 H=[k for k,T in targets.items() if B.overlap(T)]
 if H:hits[i]=H
assert all(M[k].matrix_world==v for k,v in old.items())
s.render.film_transparent=True;s.render.threads_mode='FIXED';s.render.threads=6;s.render.resolution_percentage=65;s.cycles.samples=24;s.cycles.use_denoising=False
s.camera=M['Nadir native-reference']
b.ops.wm.save_as_mainfile(filepath=str(Path('winding-eye-captive-pin.blend').absolute()),compress=True)
def render(n,cam):
 s.camera=cam;s.render.filepath=str(Path(n+'.png').absolute());b.ops.render.render(write_still=True)
render('seated',M['Nadir native-reference']);o.location.z=.65;render('lifted',M['Three-quarter material inspection'])
Path('sweep.json').write_text(json.dumps(dict(samples=181,step_m=.005,axis=[q.x,q.y],pin_radius_m=.245,collar_radius_m=.36,old_transform_count=len(old),intersections=hits),indent=2))
