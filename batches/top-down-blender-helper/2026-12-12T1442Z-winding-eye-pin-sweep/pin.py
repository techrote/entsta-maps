import bpy as b, math,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
s=b.context.scene;M=b.data.objects;dg=b.context.evaluated_depsgraph_get()
F={}
for o in s.objects:
 if o.type not in ['MESH','CURVE']:continue
 v=o.evaluated_get(dg);me=v.to_mesh()
 F[o.name]=BVHTree.FromPolygons([v.matrix_world@p.co for p in me.vertices],[tuple(p.vertices) for p in me.polygons]);v.to_mesh_clear()
def test(datum,rad,ox,oy,tilt):
 c=M[datum].location; D=Vector((math.sin(tilt),0,math.cos(tilt))); a=Vector((0,1,0));q=D.cross(a);N=128
 disk=[(a*math.cos(math.tau*i/N)+q*math.sin(math.tau*i/N))*rad for i in range(N)]
 faces=[tuple(reversed(range(N))),tuple(range(N,2*N))]+[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)]
 contacts={}
 for i in range(81):
  z=-1+.025*i; C=Vector((c.x+ox,c.y+oy,z))
  T=BVHTree.FromPolygons([C+v+D*k for k in [-.36,.36] for v in disk],faces)
  for n,K in F.items():
   if T.overlap(K):contacts.setdefault(n,[]).append(i)
 return dict(datum=datum,radius=rad,offset=[ox,oy],tilt_deg=round(math.degrees(tilt),2),contacts={n:[len(v),min(v),max(v)] for n,v in contacts.items()})
runs=[]
for d,rads,off in [('Datum main bore',[3.0,3.3,3.45],.15),('Datum surviving lug',[.27,.30,.33],.03)]:
 for r in rads:
  for o in [0,off]:
   for deg in [0,5]:
    runs.append(test(d,r,o,0,math.radians(deg)))
Path('sweep.json').write_text(json.dumps(dict(geometry=len(F),positions=81,step_m=.025,polygon_sides=128,pin_length=.72,tests=runs),indent=2)+'\n')
