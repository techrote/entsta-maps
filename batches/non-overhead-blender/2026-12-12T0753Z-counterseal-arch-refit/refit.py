import bpy as b, math as m, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
def collection(n):
 c=b.data.collections.new(n); s.collection.children.link(c); return c
F=collection("01 Fixed truss and bearings");D=collection("02 Rotating winding unit");C=collection("03 Suspended chain");S=collection("04 Cameras and lights");A=collection("05 Dimensional witnesses")
def put(o,n,c,ma=None):
 o.name=n
 for coll in tuple(o.users_collection): coll.objects.unlink(o)
 c.objects.link(o)
 if ma:o.data.materials.append(ma)
 return o
def mat(n,c,metal,r):
 a=b.data.materials.new(n);a.diffuse_color=(*c,1);a.use_nodes=True
 t=a.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Metallic'].default_value=metal
 q=t.nodes.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=37;q.inputs['Detail'].default_value=3.4
 ramp=t.nodes.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].color=tuple(x*.41 for x in c)+(1,);ramp.color_ramp.elements[1].color=tuple(min(1,x*1.38) for x in c)+(1,)
 bump=t.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.13;bump.inputs['Distance'].default_value=.021
 t.links.new(q.outputs['Fac'],ramp.inputs[0]);t.links.new(ramp.outputs[0],p.inputs['Base Color']);t.links.new(q.outputs['Fac'],bump.inputs['Height']);t.links.new(bump.outputs[0],p.inputs['Normal']);p.inputs['Roughness'].default_value=r
 return a
brass=mat('Amber oxide on worn bronze',(.46,.235,.085),.68,.32)
edge=mat('Exposed machined edges',(.62,.36,.16),.76,.25)
iron=mat('Indigo blackened cast iron',(.103,.112,.153),.70,.48)
wire=mat('Alternating polished cable',(.36,.225,.164),.83,.31)
def bevel(o,w=.024):
 mod=o.modifiers.new('Cast edge break','BEVEL');mod.width=w;mod.segments=3
 mod=o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 return o
def box(n,p,size,ma,c=F,w=.024):
 b.ops.mesh.primitive_cube_add(size=1,location=p);o=b.context.object;o.dimensions=size
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 return bevel(put(o,n,c,ma),w)
def cyl(n,a,z,r,ma,c=F,v=40,w=.018):
 a=Vector(a);z=Vector(z);d=z-a
 b.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d.length,location=(a+z)/2)
 o=b.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
 put(o,n,c,ma)
 return bevel(o,w) if w else o
def cord(n,pts,r,ma,c=F,cyclic=False):
 d=b.data.curves.new(n,'CURVE');d.dimensions='3D';d.bevel_depth=r;d.bevel_resolution=2;p=d.splines.new('POLY');p.points.add(len(pts)-1)
 for q,x in zip(p.points,pts):q.co=(*x,1)
 p.use_cyclic_u=cyclic;o=b.data.objects.new(n,d);c.objects.link(o);d.materials.append(ma);return o
def pos(x,y,d=0): return ((x-1527)*.02,d,(796-y)*.02)
marks=dict(A=(1488,755),B=(1579,754),C=(1519,628),D=(1575,623),E=(1527,796),F=(1706,702))
def empty(n,p,c):
 o=b.data.objects.new(n,None);c.objects.link(o);o.location=p;return o
M={n:empty('DATUM_'+n,pos(*xy),A) for n,xy in marks.items()}
rot=empty('DRUM_ROTATE_X',(-.78,0,.82),D)
def parent(o,parent):
 b.context.view_layer.update();w=o.matrix_world.copy();o.parent=parent;o.matrix_world=w
for x in (-.78,1.04):
 box('Cast bed flange',(x,0,.064),(.65,.94,.128),brass)
 box('Tapered pedestal blank',(x,.03,.39),(.34,.52,.58),brass)
 for y in (-.34,.34):
  for dx in (-.21,.21):cyl('Stud hex', (x+dx,y,.13),(x+dx,y,.184),.063,edge,v=6,w=.004)
 cyl('Fixed journal',(x-.095,0,.82),(x+.095,0,.82),.49,brass)
 cyl('Removable bushing cap',(x-.134,0,.82),(x+.134,0,.82),.28,iron)
 for a in range(0,360,60):
  y=.38*m.cos(m.radians(a));z=.82+.38*m.sin(m.radians(a))
  side=-1 if x<0 else 1
  cyl('Captive journal bolt',(x+side*.095,y,z),(x+side*.128,y,z),.055,edge,v=6,w=.004)
parent(cyl('Continuous axle',(-1.17,0,.82),(1.43,0,.82),.135,edge,D),rot)
parent(cyl('Winding core',(-.55,0,.82),(.83,0,.82),.335,iron,D,72),rot)
for x in (-.59,.87):
 parent(cyl('Cable drum rim',(x-.044,0,.82),(x+.044,0,.82),.468,edge,D,64),rot)
for x in (-1.11,1.38):
 parent(cyl('Axle locking nut',(x-.06,0,.82),(x+.06,0,.82),.189,brass,D,8),rot)
pts=[]
for i in range(2001):
 t=i/2000; a=18*m.tau*t; pts.append((-.54+1.37*t,.371*m.cos(a),.82+.371*m.sin(a)))
parent(cord('Continuous 18-turn cable winding',pts,.032,wire,D),rot)
for y in (.45,1.06):
 post=box('Rear braced upright',(.96,y,1.70),(.24,.18,3.39),iron)
 box('Upright gold seam',(.96,y-.112,1.70),(.09,.032,3.28),brass)
 # Cast plate with honest through holes, not dark painted circles.
 xy=[(.98,.24),(4.21,.25),(4.26,1.58),(.98,3.46)]
 v=[(x,y+q,z) for q in (-.075,.075) for x,z in xy]
 faces=[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]
 me=b.data.meshes.new('Web blank');me.from_pydata(v,[],faces);me.update()
 o=b.data.objects.new('Perforated cast truss web',me);F.objects.link(o);me.materials.append(iron)
 b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT')
 for x,z,r in [(1.27,2.90,.115),(1.57,2.49,.354),(2.22,2.37,.118),(1.46,1.89,.152),(2.69,.91,1.145),(4.02,1.33,.157),(4.03,.75,.122)]:
  X,Y,Z=((1.01,1,1.025) if r>1 else (1,1,1))
  cut=cyl('Boolean shop tool',(x,y-.25,z),(x,y+.25,z),r,None,F,64,0)
  cut.scale=(X,Z,Y)
  b.context.view_layer.objects.active=o
  mod=o.modifiers.new('Reamed window','BOOLEAN');mod.operation='DIFFERENCE';mod.object=cut
  b.ops.object.modifier_apply(modifier=mod.name);b.data.objects.remove(cut,do_unlink=True)
  if r<.5:
   cord('Window lip',[(x+r*m.cos(a*m.tau/64),y-.086,z+r*m.sin(a*m.tau/64)) for a in range(64)],.018,brass,F,True)
  else:
   # Arch opens through the bottom flange: no rod closing the bottom mouth.
   pts=[(x+X*r*m.cos(t*m.pi/96),y-.079,z+Z*r*m.sin(t*m.pi/96)) for t in range(97)]
   cord('Rolled exposed arch edge',pts,.025,brass,F)
 bevel(o,.026)
 cyl('Diagonal upper chord',(.89,y,3.49),(4.44,y,1.38),.105,brass,v=8)
 box('Gibbet upper flange',(.43,y,3.46),(1.49,.18,.13),iron)
 cord('Gibbet arch',[(-.24+1.19*t,y,3.40-.94*t*t) for t in [i/48 for i in range(49)]],.066,brass)
 for i in range(11):
  t=i/10;x=.96+3.28*t;z=3.47-1.90*t
  cyl('Diagonal rivet',(x,y-.114,z),(x,y-.158,z),.045,edge,v=8,w=.005)
for x,z in [(1,3.47),(-.22,3.42),(3.55,1.85),(1,.28)]:
 cyl('Rear cross spacer',(x,.35,z),(x,1.14,z),.092,iron)
box('Fixed hanging eye block',(-.16,.22,3.40),(.26,.46,.16),edge)
for i in range(6):
 x=-.16+.04*m.sin(i);z=3.20-i*.145
 pts=[(x+.055*m.cos(k*m.tau/32)*(1 if i%2==0 else .26),.14+.05*m.cos(k*m.tau/32)*(1 if i%2 else .22),z+.103*m.sin(k*m.tau/32)) for k in range(32)]
 cord('Interlinked oval',pts,.024,brass,C,True)
cord('Hanging closed eye',[(-.15+.169*m.cos(k*m.tau/48),.14,2.33+.196*m.sin(k*m.tau/48)) for k in range(48)],.036,edge,C,True)
for t,a in [(1,0),(36,m.pi/2),(72,m.pi),(108,2*m.pi)]:
 rot.rotation_euler.x=a;rot.keyframe_insert('rotation_euler',index=0,frame=t)
s.frame_end=108
for f in rot.animation_data.action.fcurves:
 for k in f.keyframe_points:k.interpolation='LINEAR'
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(n,p,t,w):
 d=b.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=w;o=b.data.objects.new(n,d);S.objects.link(o);o.location=p;aim(o,t);return o
# Full witness crop covers x=1390..1800 and y=553..853 in source space.
p=pos(1595,703);side=cam('01 Locked broadside',(p[0],-14,p[2]),p,8.2)
rake=cam('02 Alternate service view',(6,-9,5.4),(1.2,.25,1.63),7.8)
def light(n,p,q,w,c,a):
 d=b.data.lights.new(n,'AREA');d.energy=w;d.color=c;d.shape='DISK';d.size=a;o=b.data.objects.new(n,d);S.objects.link(o);o.location=p;aim(o,q)
light('Amber key',(-3,-5,6),(1,0,2),1300,(1,.74,.48),5)
light('Cold rim',(5,2,6),(1,0,2),1400,(.58,.67,1),4)
light('Readable fill',(4,-5,2),(1,0,2),510,(.72,.81,1),4)
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.film_transparent=True
s.render.resolution_x=984;s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG'
s.camera=side;s.frame_set(1);b.context.view_layer.update()
def report():
 ans={}
 for n,o in M.items():
  c=world_to_camera_view(s,side,o.matrix_world.translation)
  px=(1390+c.x*410,553+(1-c.y)*300)
  err=m.dist(px,marks[n]);assert err<.01;ans[n]=round(err,6)
 f=lambda: [tuple(o.matrix_world.translation) for o in M.values()]
 a=f();p=tuple(D.objects['Continuous 18-turn cable winding'].matrix_world.to_quaternion())
 s.frame_set(36);b.context.view_layer.update();q=tuple(D.objects['Continuous 18-turn cable winding'].matrix_world.to_quaternion())
 assert a==f() and p!=q
 s.frame_set(1)
 Path('witness.json').write_text(json.dumps(dict(anchor_pixel_residual=ans,fixed_datum_drift=0,rotation_frame_36_deg=90,objects=len(s.objects),mesh=sum(o.type=='MESH' for o in s.objects),curves=sum(o.type=='CURVE' for o in s.objects),web_faces=[len(o.data.polygons) for o in F.objects if o.name.startswith('Perforated cast truss web')]),indent=2)+'\n')
report()
b.ops.wm.save_as_mainfile(filepath=str(Path('counterseal-winch.blend').resolve()),compress=True)
for c,f in [(side,'broadside'),(rake,'service')]:
 s.camera=c;s.render.filepath=str(Path(f+'.png').resolve());b.ops.render.render(write_still=True)
