import bpy as b
from mathutils import Vector
s=b.context.scene
assert not b.data.libraries and not [i for i in b.data.images if i.source=='FILE' and not i.packed_file]
F=b.data.collections['01 Fixed truss and bearings']
D=b.data.collections['02 Rotating winding unit']
dg=b.context.evaluated_depsgraph_get()
webs=sorted((o for o in F.objects if o.name.startswith('Perforated cast truss web')),key=lambda o:o.name)
assert len(webs)==2
for o,y in zip(webs,(.45,1.06)):
 obj=o.evaluated_get(dg)
 cast=lambda x,z:obj.ray_cast(Vector((x,y-.3,z)),Vector((0,1,0)),distance=.6)[0]
 assert all(not cast(x,z) for x,z in [(1.36,2.60),(1.74,2.17),(2.27,2.01),(1.44,1.46),(2.70,.84),(3.63,1.15),(3.74,.68)])
 assert cast(1.14,2.86)
for o in D.objects:
 if o.type!='EMPTY':assert o.parent and o.parent.name=='DRUM_ROTATE_X'
print('PASS: 14 through-hole center rays, 2 solid control rays; rotor parenting and no external dependencies.')
