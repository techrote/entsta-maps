import bpy, math
from mathutils import Vector
s=bpy.context.scene;root=bpy.data.objects['SAIL_CTRL • spread and trim']
worst=0
for f in [1,10,22,33,46,62,75,86,96,118,136,160]:
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 e=root.evaluated_get(dg)
 trim=bpy.data.objects['Trim cradle • X hinge'].evaluated_get(dg)
 bound=0
 for i in range(6):
  cloth=bpy.data.objects['Film panel %02d'%i].evaluated_get(dg)
  for j,k in [(i,36*15),(i+1,36*15+14)]:
   vert=cloth.matrix_world@cloth.data.vertices[k].co
   pin=bpy.data.objects['PIN_%02d_100'%j].evaluated_get(dg).matrix_world.translation
   bound=max(bound,(vert-pin).length)
 print(f,float(e['spread']),float(trim.rotation_euler.x)*180/math.pi,bound)
 worst=max(worst,bound)
assert worst<.018,worst
print('WORST_PIN_M',worst, 'external', [i.filepath for i in bpy.data.images if i.source=='FILE' and not i.packed_file])
