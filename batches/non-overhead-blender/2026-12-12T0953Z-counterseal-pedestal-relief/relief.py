import bpy as b,json
from pathlib import Path
from mathutils import Vector
s=b.context.scene;s.frame_set(1);M=b.data.objects
p=M['Tapered pedestal blank']; a=M['Left removable annular cartridge']
original={o.name:o.matrix_world.copy() for o in s.objects}
def render(f,n,cam):
 s.frame_set(f);s.camera=M[cam]
 s.cycles.samples=22;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.resolution_percentage=65;s.render.filepath=str(Path(n+'.png').resolve());b.ops.render.render(write_still=True)
render(1,'locked-before','01 Locked broadside')
c=a.matrix_world.translation
b.ops.mesh.primitive_cylinder_add(vertices=64,radius=.294,depth=.48,location=c,rotation=(0,1.5707963267948966,0))
tool=b.context.object;tool.name='Fixture-only pedestal scallop cutter'
b.context.view_layer.objects.active=p
v=p.modifiers.new('Axial cartridge clearance relief','BOOLEAN');v.operation='DIFFERENCE';v.solver='EXACT';v.object=tool
b.ops.object.modifier_apply(modifier=v.name)
b.data.objects.remove(tool,do_unlink=True)
b.context.view_layer.update()
assert all(M[n].matrix_world==m for n,m in original.items())
s.render.resolution_percentage=100;s.frame_set(1)
b.ops.wm.save_as_mainfile(filepath=str(Path('counterseal-pedestal-relief.blend').resolve()),compress=True)
render(1,'locked-after','01 Locked broadside');render(52,'service-after','02 Alternate service view')
