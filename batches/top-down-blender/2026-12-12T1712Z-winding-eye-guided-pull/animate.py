import bpy as b,math,json
from pathlib import Path
from mathutils import Vector,Quaternion
from mathutils.bvhtree import BVHTree
s=b.context.scene; s.frame_set(1)
p=b.data.objects['Captive eye pin (optional)']
moving=[p,*[x for x in p.children_recursive if x.type=='MESH']]
assert not p.parent and not p.animation_data and len(moving)==3
others=[x for x in s.objects if x not in moving]
M={x.name:x.matrix_world.copy() for x in others}
s.frame_start=1;s.frame_end=121;s.render.fps=24
pos=p.location.copy();ori=p.rotation_euler.to_quaternion()
def command(offset,travel,deg):
 p.rotation_mode='QUATERNION'
 p.location=pos+Vector((offset,0,travel))
 p.rotation_quaternion=Quaternion((0,1,0),math.radians(deg))@ori
# Zero derivatives at each intentional dwell; avoid Euler/Bezier overshoot.
keys=[(1,0,0,0),(13,0,0,0),(25,.010,.035,4.5),(48,.020,.46,4.5),(61,.020,.9,3.5),(72,.02,.9,3.5),(88,.020,.46,4.5),(109,.010,.035,4.5),(117,0,0,0),(121,0,0,0)]
for k in keys:
 t,x,z,r=k;command(x,z,r)
 p.keyframe_insert(data_path="location",frame=t,group="Guided pull")
 p.keyframe_insert(data_path="rotation_quaternion",frame=t,group="Guided pull")
a=p.animation_data.action;a.name="Winding Eye | settle, draw, inspect, reseat"
for fc in a.fcurves:
 for k in fc.keyframe_points:k.interpolation='SINE';k.easing='EASE_IN_OUT'
def tree(o):
 e=o.evaluated_get(b.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles()
 verts=[e.matrix_world@v.co for v in m.vertices];f=[tuple(x.vertices) for x in m.loop_triangles];e.to_mesh_clear()
 return BVHTree.FromPolygons(verts,f,all_triangles=True)
F=[(o.name,tree(o)) for o in others if o.type in ('MESH','CURVE')]
def hits():
 return [(q.name,n) for q in moving for T in [tree(q)] for n,U in F if T.overlap(U)]
bad=[]
for i in range(481):
 f=1+i*.25;t=int(f);s.frame_set(t,subframe=f-t)
 if i==0: initial=p.matrix_world.copy()
 found=hits()
 if found:bad.append([f,found])
 assert all(x.matrix_world==M[x.name] for x in others)
closed=max(abs(p.matrix_world[i][j]-initial[i][j]) for i in range(4) for j in range(4))<1e-6
s.frame_set(1);command(0,0,8);b.context.view_layer.update();control=hits()
s.frame_set(1)
assert max(abs(p.matrix_world[i][j]-initial[i][j]) for i in range(4) for j in range(4))<1e-6
m=dict(interval_frames=.25,poses=481,moving=len(moving),fixed=len(F),fixed_transforms=len(others),intersections=bad,reseat_exact_approx=closed,positive_overlap_control=control,keys=keys,fps=24)
Path('qc.json').write_text(json.dumps(m,indent=2)+'\n');print(json.dumps(m),flush=True)
assert closed and not bad and control
s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.cycles.samples=20;s.cycles.use_denoising=False
c=b.data.objects
for idx,n,cam in [(1,'nadir','Nadir native-reference'),(34,'tension','Three-quarter material inspection'),(61,'drawn','Three-quarter material inspection')]:
 s.frame_set(idx);s.camera=c[cam];s.render.filepath=str(Path(n+'.png').absolute());b.ops.render.render(write_still=True)
s.frame_set(1);s.camera=c['Nadir native-reference'];s.render.filepath="//nadir.png"
b.ops.wm.save_as_mainfile(filepath=str(Path('winding-eye-guided-pull.blend').absolute()),compress=True)
