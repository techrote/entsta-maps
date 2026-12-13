import bpy,math
from mathutils import Vector
from pathlib import Path
D=Path(__file__).resolve().parent
S=bpy.context.scene
T=bpy.data.materials['Dart foil'].node_tree
group=next(n for n in T.nodes if n.type=='GROUP' and n.node_tree.name=='Split Dart | selective grazing specular supplement')
inside=group.node_tree
gain=next(n.inputs[1] for n in inside.nodes if n.type=='MATH' and n.operation=='MULTIPLY' and abs(n.inputs[1].default_value-.36)<.002)
S.render.resolution_x=440;S.render.resolution_y=300;S.render.resolution_percentage=100;S.render.image_settings.color_mode='RGBA';S.render.film_transparent=True
S.cycles.samples=24;S.cycles.use_denoising=False;S.cycles.seed=17;S.cycles.use_animated_seed=False
fromcam=bpy.data.objects['Low solar aspect'];cam=fromcam.copy();cam.data=fromcam.data.copy()
S.collection.objects.link(cam);cam.data.type='ORTHO';cam.data.ortho_scale=fromcam.data.ortho_scale if fromcam.data.type=='ORTHO' else max(4,fromcam.location.length*.68)
target=(fromcam.location+fromcam.rotation_euler.to_matrix()@Vector((0,0,-1))*fromcam.location.length)
angle=math.atan2(fromcam.location.y-target.y,fromcam.location.x-target.x);R=fromcam.location.length
S.camera=cam
for deg in (15,33,55,75):
 e=math.radians(deg)
 for flag,g in [('control',0.0),('lobe',0.36)]:
  gain.default_value=g
  cam.location=target+Vector((R*math.cos(e)*math.cos(angle),R*math.cos(e)*math.sin(angle),R*math.sin(e)))
  cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
  S.render.filepath=str(D/f'{deg}-{flag}.png');bpy.ops.render.render(write_still=True)
