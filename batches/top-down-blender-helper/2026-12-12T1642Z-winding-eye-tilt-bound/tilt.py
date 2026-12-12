import bpy as b,math,json,itertools
from mathutils import Matrix,Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
s=b.context.scene;pin=b.data.objects['Captive eye pin (optional)']
mov=[pin,*[q for q in pin.children_recursive if q.type=='MESH']]
def vertices(o):
 e=o.evaluated_get(b.context.evaluated_depsgraph_get());m=e.to_mesh();q=[e.matrix_world@v.co for v in m.vertices];p=[tuple(f.vertices) for f in m.polygons];e.to_mesh_clear();return q,p
fixed=[(o.name,BVHTree.FromPolygons(*vertices(o))) for o in s.objects if o.type in ('MESH','CURVE') and o not in mov]
moving=[(o.name,*vertices(o)) for o in mov]
c=pin.matrix_world.translation
runs=[]
for axis,degree,off in itertools.product(('X','Y'),(-8,-7,-6,-5,0,5,6,7,8),(-.04,-.02,0,.02,.04)):
 if off==degree==0 and axis=='Y':continue
 R=Matrix.Rotation(math.radians(degree),3,axis)
 O=Vector((0,off,0) if axis=='X' else (off,0,0))
 poses=[(n,[c+R@(q-c)+O for q in p],f) for n,p,f in moving]
 hits={}
 for k in range(181):
  v=Vector((0,0,k*.005))
  for n,p,f in poses:
   T=BVHTree.FromPolygons([q+v for q in p],f)
   for f_name,U in fixed:
    if T.overlap(U):
     key=n+' / '+f_name
     if key not in hits:hits[key]=[k,k,1]
     else:hits[key][1]=k;hits[key][2]+=1
 runs.append(dict(axis=axis,degrees=degree,off=off,intersections=hits))
Path('tilt-results.json').write_text(json.dumps(dict(fixed=len(fixed),step_m=.005,poses_per_run=181,results=runs),separators=(',',':'))+'\n')
for d in (0,5,6,7,8):
 t=[q for q in runs if abs(q['degrees'])==d];print(d,len(t),sum(not k['intersections'] for k in t))
print('Witness',set(x for r in runs for x in r['intersections']))
