import bpy as b, math as m,json
from pathlib import Path
from mathutils import Vector
s=b.context.scene;s.frame_set(1);M=b.data.objects
cap=M['Removable bushing cap'];mate=M['Removable bushing cap.001'];nut=M['Axle locking nut'];shaft=M['Continuous axle'];anchor=M['DATUM_E'];parent0=shaft.parent
fixed_before={n:Tuple.matrix_world.copy() for n,Tuple in [(o.name,o) for o in s.objects] if n not in (cap.name,nut.name)}
coll=cap.users_collection[0]
p=cap.location.copy();old=cap.data;mat=old.materials[0]
# True axial bore in the left bushing, retained outside envelope matches the authored dark cylinder.
n=48;depth=.268;inner=.155;outer=.280
V=[(x,r*m.cos(k*m.tau/n),r*m.sin(k*m.tau/n)) for x,r in [(-depth/2,inner),(-depth/2,outer),(depth/2,outer),(depth/2,inner)] for k in range(n)]
F=[(i*n+k,i*n+(k+1)%n,((i+1)%4)*n+(k+1)%n,((i+1)%4)*n+k) for i in range(4) for k in range(n)]
mesh=b.data.meshes.new('Bored removable left bushing');mesh.from_pydata(V,[],F);mesh.update();mesh.materials.append(mat)
cap.data=mesh;cap.rotation_euler=(0,0,0);cap.location=p;cap.name='Left removable annular cartridge'
b.context.view_layer.update()
base=cap.location.copy();nut0=nut.location.copy()
for f,dx,nx in [(1,0,0),(24,0,-1.05),(52,-.73,-1.05),(84,-.73,-1.05),(102,0,-1.05),(108,0,0)]:
 cap.location=base+Vector((dx,0,0));cap.keyframe_insert('location',frame=f)
 nut.location=nut0+Vector((nx,0,0));nut.keyframe_insert('location',frame=f)
cap.animation_data.action.name='left_cartridge_service';nut.animation_data.action.name='left_locknut_first'
stat={}
for f in (1,24,52,84,102,108):
 s.frame_set(f);b.context.view_layer.update()
 loc=cap.matrix_world.translation;d=loc-base;assert abs(d.y)<1e-6 and abs(d.z)<1e-6
 assert (anchor.matrix_world-fixed_before['DATUM_E']).translation.length<1e-7 and shaft.parent==parent0
 stat[str(f)]={'cartridge_axis_shift_m':round(d.x,5),'locknut_axis_shift_m':round(nut.location.x-nut0.x,5)}
assert abs(stat['52']['cartridge_axis_shift_m']+.73)<1e-6 and stat['108']['cartridge_axis_shift_m']==0
# Axis probe: evaluate actual watertight model and treat the bore itself as transparent.
from mathutils.bvhtree import BVHTree
s.frame_set(52);dg=b.context.evaluated_depsgraph_get();o=cap.evaluated_get(dg);me=o.to_mesh();t=BVHTree.FromPolygons([o.matrix_world@v.co for v in me.vertices],[tuple(f.vertices) for f in me.polygons]);pc=cap.matrix_world.translation
r0=t.ray_cast(pc+Vector((-1,0,0)),Vector((1,0,0)),2)[0]
r1=t.ray_cast(pc+Vector((-1,.21,0)),Vector((1,0,0)),2)[0]
assert r0 is None and r1 is not None
o.to_mesh_clear()
Path('service.json').write_text(json.dumps(dict(pose_samples=stat,axis='+X',bore_m=inner,nominal_axle_radius_m=.135,unobstructed_axial_ray=True,annulus_negative_control_blocked=True),indent=2)+'\n')
s.frame_set(1);b.ops.wm.save_as_mainfile(filepath=str(Path('counterseal-service.blend').resolve()),compress=True)
s.cycles.samples=30;s.cycles.use_denoising=False;s.render.film_transparent=True
for n,f,cn in [('seated',1,'01 Locked broadside'),('service',52,'02 Alternate service view')]:
 s.frame_set(f);s.camera=M[cn];s.render.filepath=str(Path(n+'.png').resolve());b.ops.render.render(write_still=True)
