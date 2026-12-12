import bpy as b, json
from pathlib import Path
from math import radians
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
s=b.context.scene
pin=b.data.objects['Captive eye pin (optional)']
dg=b.context.evaluated_depsgraph_get()
def mesh(o):
 e=o.evaluated_get(dg);m=e.to_mesh();a=[e.matrix_world@v.co for v in m.vertices];p=[tuple(f.vertices) for f in m.polygons];e.to_mesh_clear();return a,p
def bv(a,p):return BVHTree.FromPolygons(a,p)
fixed=[(o.name,bv(*mesh(o))) for o in s.objects if o!=pin and o.type in ('MESH','CURVE')]
v,p=mesh(pin); c=pin.matrix_world.translation; runs=[]
for degrees in (0,2,5,8):
 for shift in (0,.01,.02,.03,.04):
  for axis in ('X','Y'):
   for sign in (-1,1):
    if axis=='Y' and not (degrees or shift) or sign<0 and not(degrees or shift): continue
    R=Matrix.Rotation(radians(degrees*sign),3,axis)
    δ=Vector((0,sign*shift,0) if axis=='X' else (sign*shift,0,0))
    v0=[c+R@(u-c)+δ for u in v]
    H={}
    for i in range(181):
     t=Vector((0,0,i*.005)); z=bv([x+t for x in v0],p)
     for nm,f in fixed:
      if z.overlap(f): H.setdefault(nm,[]).append(round(i*.005,3))
    runs.append(dict(axis=axis,angle_deg=degrees*sign,offset_m=shift*sign,overlaps={n:dict(count=len(k),first_m=k[0],last_m=k[-1]) for n,k in H.items()}))
Path('pin_checks.json').write_text(json.dumps(dict(sampling_m=.005,moving_object=pin.name,fixed_count=len(fixed),runs=runs),indent=2)+'\n')
