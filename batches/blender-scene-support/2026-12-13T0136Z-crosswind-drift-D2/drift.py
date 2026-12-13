import bpy as b
from pathlib import Path
from mathutils import Vector, Euler
from math import radians
s=b.context.scene
root=Path.cwd()
n="10 Drift vane support study"
assert n not in b.data.collections
c=b.data.collections.new(n);s.collection.children.link(c)
rig=b.data.objects.new("D2 drift stage anchor",None);c.objects.link(rig)
rig.location=(3,-5,2)
rig.rotation_euler=Euler(tuple(radians(v) for v in (12,18,-25)))
def mat(name,color,metal,rough):
    m=b.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF");p.inputs["Base Color"].default_value=(*color,1)
    p.inputs["Metallic"].default_value=metal;p.inputs["Roughness"].default_value=rough
    return m
dark=mat("D2 charcoal titanium",(.035,.052,.057),.65,.41)
brass=mat("D2 iridized rim",(.24,.135,.065),.63,.32)
ceramic=mat("D2 thermal ceramic",(.20,.25,.26),.21,.55)
def mesh(name,vs,fs,m):
    d=b.data.meshes.new(name);d.from_pydata(vs,[],fs);d.update()
    o=b.data.objects.new(name,d);c.objects.link(o);o.parent=rig;d.materials.append(m)
    bevel=o.modifiers.new('Minute fabrication edge','BEVEL');bevel.width=.003;bevel.segments=2
    return o
def plate(name,xy,z,t,m):
    v=[(x,y,z+zz) for zz in (-t,t) for x,y in xy]; k=len(xy)
    faces=[tuple(reversed(range(k))),tuple(range(k,2*k))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)]
    return mesh(name,v,faces,m)
plate('Fractured radiator leaf',[(-.26,-.16),(.25,-.10),(.22,.13),(.05,.19),(.095,.09),(-.02,.1),(-.12,.195),(-.255,.13)],0,.018,dark)
plate('Copper root lip',[(-.25,-.155),(.25,-.10),(.24,-.061),(-.244,-.116)],.025,.008,brass)
plate('Root socket stub',[(-.20,-.165),(-.055,-.147),(-.061,-.192),(-.15,-.21)],-.02,.042,ceramic)
for j in range(3):
    x=-.19+j*.12
    plate('Radiator spine %02d'%j,[(x,-.07),(x+.026,-.064),(x+.052,.079),(x+.025,.082)],.027,.009,ceramic)
b.context.view_layer.update()
extent=max(abs(v) for o in c.objects if o.type=='MESH' for p in o.bound_box for v in (o.matrix_world@Vector(p))-rig.location)
assert extent<=.32,extent
s.camera=b.data.objects["04 Service passage approach"]
b.ops.wm.save_as_mainfile(filepath=str(root/"crosswind-drift-D2.blend"),compress=True)
for key,n in (("approach","04 Service passage approach"),("reverse","05 Approach reverse witness")):
    s.camera=b.data.objects[n]
    s.render.filepath=str(root/(key+"-D2.png"))
    b.ops.render.render(write_still=True)
print("D2_GROUP",len(c.objects),extent)

