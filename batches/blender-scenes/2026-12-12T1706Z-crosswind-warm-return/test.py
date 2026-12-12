import bpy as b, math, json
from mathutils import Matrix
from pathlib import Path
s=b.context.scene
s.render.resolution_x=520; s.render.resolution_y=315; s.render.resolution_percentage=100
s.cycles.samples=20; s.cycles.seed=25; s.cycles.use_denoising=False
s.render.threads_mode='FIXED'; s.render.threads=6
s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'
vio=b.data.objects['Violet wing']; ac=b.data.objects['Turquoise aperture']
cam=b.data.objects['01 Crosswind broadside']; pos=cam.location.copy(); rot=cam.rotation_euler.to_quaternion()
orig=ac.data.color[:]
print('LIGHT', orig,ac.data.energy,flush=True)
def shot(name):
 s.render.filepath=str(Path(name+'.png').absolute()); b.ops.render.render(write_still=True)
for tag, angle in [('yaw18',18),('port',None),('broadside',0)]:
 if angle is not None:
  R=Matrix.Rotation(math.radians(angle),3,'Z'); cam.location=R@pos; cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=R.to_quaternion()@rot; s.camera=cam
 else: s.camera=b.data.objects['02 Port watch oblique']
 for k,col in [('control',orig),('silver',(0.73,0.82,0.94)),('copper',(1.0,0.36,0.13)),('warm-return',(0.516,0.5415,0.6085))]:
  ac.data.color=col
  shot(tag+'-'+k)
 ac.data.color=orig
cam.location=pos; cam.rotation_quaternion=rot; s.camera=cam
ac.data.color=(0.516,0.5415,0.6085)
b.ops.wm.save_as_mainfile(filepath=str(Path('crosswind-warm-return.blend').absolute()))
