import bpy as b, math, bmesh, json
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=b.context.scene;s.frame_set(1);b.context.view_layer.update()
nuts=[b.data.objects[n] for n in ('Axle locking nut','Axle locking nut.001')]
def boxes(obj):
 return [obj.matrix_world@Vector(x) for x in obj.bound_box]
def evalbvh(obj):
 me=obj.evaluated_get(b.context.evaluated_depsgraph_get());m=me.to_mesh()
 r=BVHTree.FromPolygons([me.matrix_world@x.co for x in m.vertices],[tuple(f.vertices) for f in m.polygons]);me.to_mesh_clear();return r
def rays(t,c,r,axis=0):
 n=1 if r==0 else 72
 return sum(t.ray_cast(c+Vector((-.31,r*math.cos(i*math.tau/n),r*math.sin(i*math.tau/n))),Vector((1,0,0)),.62)[0] is not None for i in range(n))
audit=[]
for obj in nuts:
 M=obj.matrix_world.copy(); V=boxes(obj); c=sum(V,Vector())/len(V)
 old=evalbvh(obj);assert rays(old,c,0)==1
 lo=min(v.x for v in V);hi=max(v.x for v in V);inv=M.inverted();pts=[];N=96
 for x,inner in ((lo,False),(hi,False),(lo,True),(hi,True)):
  for i in range(N):
   th=i*math.tau/N;u=Vector((0,math.cos(th),math.sin(th)))
   hit=old.ray_cast(c,u,.4)[0];assert hit is not None
   R=.144 if inner else (hit-c).length
   assert R>=.144
   p=c+R*u;p.x=x;pts.append(inv@p)
 faces=[]
 for i in range(N):
  j=(i+1)%N
  faces.extend([(i,j,j+N,i+N),(i,j,j+2*N,i+2*N),(i+N,j+N,j+3*N,i+3*N),(i+2*N,j+2*N,j+3*N,i+3*N)])
 new_mesh=b.data.meshes.new(obj.name+' · coaxial ring');new_mesh.from_pydata(pts,[],faces);new_mesh.update()
 for a in obj.data.materials:new_mesh.materials.append(a)
 obj.data=new_mesh
 for mod in list(obj.modifiers):obj.modifiers.remove(mod)
 bm=bmesh.new();bm.from_mesh(new_mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(new_mesh);bm.free();b.context.view_layer.update()
 assert M==obj.matrix_world
 mesh=bmesh.new();mesh.from_mesh(obj.data); bad=sum(not e.is_manifold for e in mesh.edges);mesh.free();assert not bad
 new=evalbvh(obj); open_ring=rays(new,c,.138); stop_ring=rays(new,c,.158)
 print(obj.name,open_ring,stop_ring,rays(new,c,0),list(c),flush=True)
 assert open_ring==0 and stop_ring==72 and rays(new,c,0)==0
 audit.append({'object':obj.name,'centre':list(c),'original_axis_hits':1,'new_axis_hits':0,'passes_radius_138mm':72-open_ring,'blocked_radius_158mm':stop_ring,'nonmanifold_edges':bad})
Path('bore.json').write_text(json.dumps(audit,indent=2)+'\n')
b.ops.wm.save_as_mainfile(filepath=str(Path('counterseal-coaxial-nuts.blend').resolve()),compress=True)
s.render.resolution_percentage=36;s.cycles.samples=20;s.render.threads_mode='FIXED';s.render.threads=4;s.cycles.use_denoising=False
for f in [1,52]:
 s.frame_set(f);s.render.filepath=str(Path(f'frame-{f}.png').resolve());b.ops.render.render(write_still=True)
