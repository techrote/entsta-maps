import bpy as b, json
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=b.context.scene
o=b.data.objects['Woven replacement leader']
offsets={'Free guide roller':(0,-.0643,.1086),'Pinch roller':(0,.0139,-.0788)}
def tree(o,dg):
 ev=o.evaluated_get(dg);m=ev.to_mesh()
 T=BVHTree.FromPolygons([ev.matrix_world@v.co for v in m.vertices],[tuple(f.vertices) for f in m.polygons],epsilon=1e-6)
 ev.to_mesh_clear()
 return T
def probe():
 dg=b.context.evaluated_depsgraph_get();T=tree(o,dg)
 return {n:len(T.overlap(tree(b.data.objects[n],dg))) for n in offsets}
s.frame_set(1);b.context.view_layer.update();before=probe()
assert all(before.values()),before
unchanged={x.name:tuple(x.location) for x in s.objects if x.name not in offsets and not x.name.startswith('Fixed roller yoke')}
for n,v in offsets.items():b.data.objects[n].location+=Vector(v)
for support in [x for x in s.objects if x.name.startswith('Fixed roller yoke')]:
  # Preserve lower anchor, refit upper bearing location to the shifted roller.
  a=Vector((support.location.x,1.15,-.23))
  z=Vector((support.location.x,.90,.17))+Vector(offsets['Free guide roller'])
  length=max(v.co.z for v in support.data.vertices)-min(v.co.z for v in support.data.vertices)
  support.location=(a+z)/2
  support.rotation_euler=(z-a).to_track_quat('Z','Y').to_euler()
  support.scale.z=(z-a).length/length
after={}
for f in range(1,109):
 s.frame_set(f);b.context.view_layer.update();after[f]=probe()
assert all(not any(v.values()) for v in after.values()),[(f,x) for f,x in after.items() if any(x.values())][:3]
s.frame_set(1)
assert all(tuple(b.data.objects[n].location)==v for n,v in unchanged.items())
s.cycles.samples=36;s.cycles.use_denoising=False
Path('clearance.json').write_text(json.dumps(dict(surface_overlaps_before=before,maximum_by_roller={n:max(d[n] for d in after.values()) for n in offsets},frames=len(after),offset_xyz_m=offsets,untouched_objects=len(unchanged)),indent=2)+'\n')
b.ops.wm.save_as_mainfile(filepath=str(Path('guide-clearance.blend').resolve()),compress=True)
for c,f in [('Nadir','nadir'),('03 Leader contact inspection','inspection')]:
 s.camera=b.data.objects[c];s.render.filepath=str(Path(f+'.png').resolve());b.ops.render.render(write_still=True)
