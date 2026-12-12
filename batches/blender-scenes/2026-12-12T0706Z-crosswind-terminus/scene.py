import bpy as b, math as m, random, json
from mathutils import Vector, Matrix
from pathlib import Path
s=b.context.scene;R=random.Random(71)
def coll(n):
 c=b.data.collections.new(n);s.collection.children.link(c);return c
foil=coll('01 Foil skins');rig=coll('02 Service yoke and spars');dock=coll('03 Broken departure gantry');far=coll('04 Far limb and dust');studio=coll('05 Cameras and lights')
def move(o,c):
 for q in tuple(o.users_collection):q.objects.unlink(o)
 c.objects.link(o);return o
s.camera=None
s.frame_set(1)
sail_transform=Matrix.Translation(Vector((1.18,1.30,.52))) @ Matrix.Rotation(m.radians(12),4,'Z') @ Matrix.Rotation(m.radians(10),4,'X') @ Matrix.Diagonal((1.17,1.17,1.17,1))
for o in tuple(s.objects):
 if o.type in {'CAMERA','LIGHT'}: b.data.objects.remove(o,do_unlink=True);continue
 # Still at the inspected authored deployed pose; animation remains in donor.
 if o.animation_data:o.animation_data_clear()
 o.matrix_world=sail_transform@o.matrix_world
 move(o,foil if o.name.startswith('Independent ') else rig)
 o.visible_shadow=False
def mat(n,c,metal=0.65,r=.39,emi=0.0):
 a=b.data.materials.new(n);a.use_nodes=True
 p=a.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=r
 p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=emi
 return a
steel=mat('Oxidised gantry metal',(.075,.132,.151));rim=mat('Edges of heat-treated bronze',(.40,.21,.11),.81)
marker=mat('Rose departure beacons',(.93,.20,.115),.15,.45,2)
ground=mat('Far body aubergine stone',(.11,.047,.113),.02,.95)
noise=ground.node_tree.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=4.1;noise.inputs['Detail'].default_value=4.0
ramp=ground.node_tree.nodes.new('ShaderNodeValToRGB')
ramp.color_ramp.elements[0].color=(.022,.021,.058,1);ramp.color_ramp.elements[1].color=(.23,.12,.17,1)
ground.node_tree.links.new(noise.outputs['Fac'],ramp.inputs[0]);ground.node_tree.links.new(ramp.outputs[0],ground.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
def assign(o,n,c,mt):
 o.name=n;o.data.materials.append(mt);return move(o,c)
def cube(n,p,d,ma):
 b.ops.mesh.primitive_cube_add(size=1,location=p);o=b.context.object;o.dimensions=d
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 md=o.modifiers.new('Folded corners','BEVEL');md.width=.042;md.segments=2
 o.modifiers.new('Rolled normals','WEIGHTED_NORMAL');return assign(o,n,dock,ma)
def rod(n,p,q,r,ma,v=12):
 p,q=Vector(p),Vector(q);d=q-p
 b.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d.length,location=(p+q)/2)
 o=b.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return assign(o,n,dock,ma)
# Broken diagonal catwalk across lower left. Upper-right foil rides a separate tether.
for x,y,z in [(-6.1,-2.0,-.3),(-4.45,-2.62,-.25),(-2.70,-3.25,-.17),(-.98,-3.94,-.10)]:
 cube('Separated hollow platform',(x,y,z),(1.54,1.10,.25),steel).rotation_euler.z=-.32
 for sy in (-.39,.39):
  cube('Trim rail',(x,y+sy,z+.19),(1.50,.11,.12),rim).rotation_euler.z=-.32
 for i in range(7):
  xx=x+.20*i-.62
  cube('Tread rib',(xx,y-.067*i+.20,z+.17),(.07,.87,.073),rim).rotation_euler.z=-.32
for x,y,z,h in [(-5.4,-2.15,-.12,2.1),(-2.38,-3.08,-.11,1.25),(-.21,-3.94,-.02,.51)]:
 rod('Pylon',(x,y,z),(x,y,z+h),.13,steel,8)
 rod('Pylon tie',(x-.55,y-.34,z-.01),(x,y,z+h*.75),.055,rim)
 rod('Position lens',(x,y,z+h),(x,y,z+h+.09),.105,marker)
for j,(x,y) in enumerate(((2,-3.9),(3.5,-4.8),(5.15,-5),(6.52,-4.94))):
 z=-.75+.1*j
 rod('Floating alignment buoy',(x,y,z),(x+.19,y+.10,z+.15),.13,steel,8)
 rod('Partly faded beacon',(x+.19,y+.10,z+.15),(x+.22,y+.12,z+.184),.078,marker)
for j in range(27):
 x=R.uniform(-7,5);y=R.uniform(-6,-4.9);z=R.uniform(-2.4,-.7)
 if -1<x<2:continue
 rod('Loose insulation chip',(x,y,z),(x+.1,y+.06,z+.05),R.uniform(.018,.053),rim,5)
for ob in dock.objects:
 if ob.name.startswith('Loose insulation'):ob.location.y+=.36
 elif not ob.name.startswith(('Floating','Partly')):ob.location.y-=.64;ob.location.z-=.18
# Independent distant body lies well behind the real membrane.
b.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=12.9,location=(7,4,-30))
planet=assign(b.context.object,'Distant mineral crescent',far,ground)
for p in planet.data.polygons:p.use_smooth=True
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(n,p,t,w):
 d=b.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=w;o=b.data.objects.new(n,d);studio.objects.link(o);o.location=p;aim(o,t);return o
hero=cam('01 Crosswind broadside',(0,-11,18),(0,0,0),18.6)
rake=cam('02 Port watch oblique',(-7,-13,9),(0,0,0),18.6)
def light(n,p,t,w,c,k):
 d=b.data.lights.new(n,k);d.energy=w;d.color=c;o=b.data.objects.new(n,d);studio.objects.link(o);o.location=p;aim(o,t)
 if k=='AREA':d.shape='RECTANGLE';d.size=10;d.size_y=5
light('Hard copper directional',(-14,-3,13),(0,1,-5),2.6,(1,.73,.55),'SUN')
light('Silvery return',(3,-6,8),(0,1,0),1700,(.53,.73,1),'AREA')
light('Rim over foils',(2,6,6),(0,0,0),1200,(.68,.78,1),'AREA')
s.world=b.data.worlds.new('Deep violet vacuum');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.07,.08,.14,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.30
s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.use_denoising=False;s.render.resolution_x=1120;s.render.resolution_y=680;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGBA'
s.render.film_transparent=True;s.camera=hero;s.frame_end=1
Path('collections.json').write_text(json.dumps({c.name:len(c.objects) for c in (foil,rig,dock,far,studio)},indent=2)+'\n')
b.ops.wm.save_as_mainfile(filepath=str(Path('crosswind-terminus.blend').resolve()),compress=True)
for f,c,hide in [('crosswind',hero,False),('port-watch',rake,False),('near-layer',hero,True)]:
 s.camera=c;far.hide_render=hide;s.render.filepath=str(Path(f+'.png').resolve());b.ops.render.render(write_still=True)
