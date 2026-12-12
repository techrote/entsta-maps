import bpy as b, math, json
from mathutils import Vector
from pathlib import Path
s=b.context.scene
foil=b.data.objects['Torn tension film']
C=b.data.collections.new('07 Guided foil leader · deployment interface');s.collection.children.link(C)
def place(o,n,ma):
 o.name=n
 for c in tuple(o.users_collection):c.objects.unlink(o)
 C.objects.link(o);o.data.materials.append(ma)
 return o
bronze=b.data.materials['Bronze mechanical edges'] if 'Bronze mechanical edges' in b.data.materials else next(m for m in b.data.materials if 'bronze' in m.name.lower())
iron=next(m for m in b.data.materials if 'iron' in m.name.lower())
guide=foil.data.materials[0].copy();guide.name='Replacement foil leader · dark oxide'
p=guide.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(.20,.29,.25,1);p.inputs['Roughness'].default_value=.39
def rod(n,a,z,r,ma,v=32):
 a,z=Vector(a),Vector(z);d=z-a
 b.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d.length,location=(a+z)/2);o=b.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
 return place(o,n,ma)
# An inferred exit tangent y=.56, z=0 on the +Y winding-cylinder side.
def center(t,v):
 A=Vector((2.59+.38*v,.56,0))
 Z=foil.matrix_world@foil.data.vertices[round(34*v)].co
 G=Vector((2.66+.22*v,.845,.16))
 return (1-t)**2*A+2*(1-t)*t*G+t*t*Z
V=[center(i/24,j/34) for i in range(25) for j in range(35)]
Q=[]
for i in range(24):
 for j in range(34):
  a=i*35+j;Q.append((a,a+35,a+36,a+1))
m=b.data.meshes.new('Sealed leader strip surface');m.from_pydata(V,[],Q);m.update()
o=b.data.objects.new('Woven replacement leader',m);s.collection.objects.link(o);place(o,o.name,guide)
for f in m.polygons:f.use_smooth=True
g=o.modifiers.new('Foil edge thickness','SOLIDIFY');g.thickness=.012
rod('Free guide roller',(2.55,.91,.168),(3.00,.91,.168),.044,bronze)
for x in (2.55,3.0):rod('Fixed roller yoke',(x,.90,.17),(x,1.15,-.23),.032,iron,12)
rod('Pinch roller',(2.58,.79,.136),(2.97,.79,.136),.036,bronze)
for i in (0,17,34):
 a=V[-35+i]
 rod('Sewn root stay ferrule',a+Vector((0,0,-.023)),a+Vector((0,0,.024)),.030,bronze,16)
err=max((V[-35+j]-foil.matrix_world@foil.data.vertices[j].co).length for j in (0,17,34))
assert err<1e-7
for j in range(35):assert abs(math.hypot(V[j].y,V[j].z)-.56)<1e-7
# Close inspection is still the same fixed editable machine, not a new model.
d=b.data.cameras.new('03 Leader contact inspection');d.type='ORTHO';d.ortho_scale=3.8
x=b.data.objects.new(d.name,d);C.objects.link(x);x.location=(5.3,2.1,2.8);x.rotation_euler=(Vector((2.9,.65,.29))-x.location).to_track_quat('-Z','Y').to_euler()
s.camera=b.data.objects['Nadir'];s.cycles.samples=32;s.cycles.use_denoising=False
Path('verify.json').write_text(json.dumps(dict(root_error_m=err,tangent_coordinate_m=[.56,0],leader_vertices=len(V),leader_quads=len(Q),objects=len(s.objects)),indent=2)+'\n')
b.ops.wm.save_as_mainfile(filepath=str(Path('foil-drum-leader.blend').resolve()),compress=True)
for name,cam in [('nadir',s.camera),('leader-detail',x)]:
 s.camera=cam;s.render.filepath=str(Path(name+'.png').resolve());b.ops.render.render(write_still=True)
