import bpy as b, bmesh, json, math, os
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
s=b.context.scene
top=b.data.objects['Nadir | aligned to 900px concept']; side=b.data.objects['Inspection | front three-quarter']
names=['MATE_INBOUND','MATE_CENTRAL','DAMAGE_FORK_NOT_A_SOCKET']
s.camera=top; s.render.resolution_x=1350;s.render.resolution_y=675
W,H=1350,675
def anchors():
 out={}
 for n in names:
  p=world_to_camera_view(s,top,b.data.objects[n].matrix_world.translation)
  out[n]=[round(p.x*W,4),round((1-p.y)*H,4)]
 return out
before=anchors()
stats={}
for o in tuple(s.objects):
 if not o.name.startswith('Sheared fork | closed hollow tube wall'):continue
 d=o.data;old=[v.co.copy() for v in d.vertices]
 N=32;K=12
 def profile(t):
  # Smooth ease into the flare from the existing flange, then sharpen near the torn mouth.
  return t*t*(3-2*t)
 v=[]
 for i in range(K+1):
  t=i/K
  for j in range(N):
   a,e=old[j],old[N+j]
   xy=profile(t)
   v.append((a.x+(e.x-a.x)*t,a.y+(e.y-a.y)*xy,a.z+(e.z-a.z)*xy))
 for i in range(K,-1,-1):
  t=i/K
  for j in range(N):
   a,e=old[3*N+j],old[2*N+j]
   xy=profile(t)
   v.append((a.x+(e.x-a.x)*t,a.y+(e.y-a.y)*xy,a.z+(e.z-a.z)*xy))
 f=[]
 for i in range(2*(K+1)):
  for j in range(N):
   ni=(i+1)%(2*(K+1));k=(j+1)%N
   f.append((i*N+j,i*N+k,ni*N+k,ni*N+j))
 m=b.data.meshes.new(o.name+' | eased flare');m.from_pydata(v,[],f);m.update()
 for p in d.materials:m.materials.append(p)
 for poly in m.polygons:
  poly.material_index=int(K*N<=poly.index<(K+1)*N)
  poly.use_smooth=poly.material_index==0
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));assert all(e.is_manifold for e in bm.edges);bm.to_mesh(m);bm.free()
 new=[vv.co for vv in m.vertices]
 assert max((new[N*k+j]-old[N*i+j]).length for k,i in [(0,0),(K,1),(K+1,2),(2*K+1,3)] for j in range(N))<1e-6
 stats[o.name]=dict(before=len(old),after=len(new),faces=len(m.polygons),all_edges_manifold=True,original_end_rings_preserved=True)
 o.data=m;b.data.meshes.remove(d)
assert len(stats)==2 and before==anchors()
open('geometry.json','w').write(json.dumps(dict(nadir_px=before,mesh=stats,objects=len(s.objects)),indent=2)+'\n')
s.cycles.samples=20
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('split-reel-eased-fork.blend'),compress=True)
for n,c,w,h in [('nadir',top,1350,675),('three-quarter',side,1200,800)]:
 s.camera=c;s.render.resolution_x=w;s.render.resolution_y=h
 s.render.filepath=os.path.abspath(n+'.png')
 b.ops.render.render(write_still=True)
