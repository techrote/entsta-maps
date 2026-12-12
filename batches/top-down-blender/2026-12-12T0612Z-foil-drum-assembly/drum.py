import bpy as b, math as m
from mathutils import Vector
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True);S=b.context.scene
def coll(n):
 c=b.data.collections.new(n);S.collection.children.link(c);return c
frame=coll('01 Frame and clevises');drum=coll('02 Spool, walls and windings');locks=coll('03 Latching eye and hook hardware');sail=coll('04 Perforated foil');studio=coll('05 Studio');mating=coll('06 Mating witnesses')
def move(o,c):
 for old in list(o.users_collection):old.objects.unlink(o)
 c.objects.link(o)
def mat(n,c,metal,rough,bump):
 d=b.data.materials.new(n);d.use_nodes=True;t=d.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 N=t.nodes.new('ShaderNodeTexNoise');N.inputs['Detail'].default_value=4;N.inputs['Scale'].default_value=38
 U=t.nodes.new('ShaderNodeBump');U.inputs['Strength'].default_value=.22;U.inputs['Distance'].default_value=bump;t.links.new(N.outputs['Fac'],U.inputs['Height']);t.links.new(U.outputs[0],p.inputs['Normal']);return d
iron=mat('Weathered graphite iron',(.061,.070,.081),.79,.41,.012)
bronze=mat('Bronze catches',(.35,.155,.055),.81,.34,.014)
winding=mat('Helical foil cable',(.415,.222,.084),.72,.34,.009)
zinc=mat('Broken bare metal',(.27,.26,.23),.81,.36,.01)
foil=mat('Translucent mica foil',(.28,.37,.43),.69,.3,.012)
t=foil.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Thin Film Thickness'].default_value=345;p.inputs['Thin Film IOR'].default_value=1.44
mix=t.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.39;clear=t.nodes.new('ShaderNodeBsdfTransparent');t.links.new(p.outputs[0],mix.inputs[1]);t.links.new(clear.outputs[0],mix.inputs[2]);t.links.new(mix.outputs[0],t.nodes['Material Output'].inputs[0])
def add(o,name,c,ma,bevel=0):
 o.name=name;move(o,c);o.data.materials.append(ma)
 if bevel:
  d=o.modifiers.new('Soft machined edges','BEVEL');d.width=bevel;d.segments=3;o.modifiers.new('Weighted machining normals','WEIGHTED_NORMAL')
 return o
def box(n,p,d,ma,c,be=.03):
 b.ops.mesh.primitive_cube_add(size=1,location=p);o=b.context.object;o.dimensions=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True);return add(o,n,c,ma,be)
def rod(n,A,B,r,ma,c,verts=16):
 A,B=Vector(A),Vector(B); b.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=(B-A).length,location=(A+B)/2);o=b.context.object;o.rotation_euler=(B-A).to_track_quat('Z','Y').to_euler();return add(o,n,c,ma,.008)
def curve(n,pts,r,ma,col,closed=False):
 D=b.data.curves.new(n,'CURVE');D.dimensions='3D';D.bevel_depth=r;D.bevel_resolution=3;q=D.splines.new('POLY');q.points.add(len(pts)-1)
 for a,v in zip(q.points,pts):a.co=(*v,1)
 q.use_cyclic_u=closed;D.materials.append(ma);o=b.data.objects.new(n,D);col.objects.link(o);return o
def ring(n,x,y,z,R,r,ma,col):
 return curve(n,[(x+R*m.cos(k*m.tau/96),y+R*m.sin(k*m.tau/96),z) for k in range(96)],r,ma,col,True)
# Visual anchors: x=339 and x=1650 in the pinned art. This is an inferred 8.00 m spacing.
for n,x in [('A · bored fork center',-3.10),('B · fractured clevis center',4.90)]:
 o=b.data.objects.new(n,None);mating.objects.link(o);o.location=(x,0,0);o.empty_display_size=.15
ring('Iron anchor body',-3.10,0,0,.60,.15,iron,frame)
for z in (-.11,.11):ring('Bronze face sleeve',-3.10,0,z,.534,.059,bronze,frame)
for yy in (-.71,0,.71):
 box('Machined three-prong fork',(-3.9,yy,0),(1.15,.24,.29),iron,frame)
for s in (-1,1):
 rod('Fork gusset',(-3.64,s*.59,0),(-2.5,s*.50,0),.16,iron,frame,12)
 rod('Clevis tang',(4.24,s*.48,0),(5.03,s*.48,0),.145,iron,frame,12)
 rod('Fractured bare clevis tip',(5.03,s*.48,0),(5.1,s*.43,0),.099,zinc,frame,7)
 rod('Yoke root',(3.91,s*.69,0),(4.40,s*.47,0),.17,iron,frame,12)
 for z in (-.28,.28):
  pts=[(-2.64,s*.58,z),(-1.87,s*.76,z),(0,s*.94,z),(1.5,s*1.10,z),(2.7,s*1.25,z),(3.83,s*.85,z),(4.17,s*.55,z)]
  curve('Continuous load rail',pts,.092,iron,frame)
  for j in range(len(pts)-1):
   x,y,_=pts[j];nx,ny,_=pts[j+1]
   rod('Diagonal truss gusset',(x,y,z),(nx,s*(abs(ny)-.25),-z),.043,iron,frame)
  for j,(x,y,zz) in enumerate(pts):
   rod('Visible rail rivet pin',(x,y,zz-.08),(x,y,zz+.09),.043,bronze,locks,10)
for y in (-.47,.47):
 rod('Longitudinal underside tie',(-2.32,y,-.41),(3.87,y,-.41),.071,iron,frame)
rod('Exposed main axle',(-2.60,0,0),(4.12,0,0),.22,iron,drum,48)
rod('Winding cylinder',(-1.97,0,0),(3.36,0,0),.56,bronze,drum,96)
for x in (-2.13,-1.98,3.37,3.52):
 rod('Drum retaining flange',(x-.055,0,0),(x+.055,0,0),.665,bronze,drum,96)
q=[]
for k in range(2401):
 t=k/2400; a=t*45*m.tau
 rr=.566+.006*m.sin(a*1.61)
 q.append((-1.92+5.22*t,rr*m.cos(a),rr*m.sin(a)))
curve('Single winding helix',q,.011,winding,drum)
for x,y,sgn in [(-1.8,1.55,1),(1.6,-1.65,-1)]:
 ring('Open carabiner',x,y,0,.40,.075,bronze,locks)
 rod('Latch hinge',(x+.31,y-.21,.01),(x+.31,y-.21,.20),.092,zinc,locks)
 rod('Load path tie',(x,y-sgn*.35,0),(x+.24,y-sgn*.70,.12),.093,iron,locks)
# Thin foil, irregular quad domain with two actual perforations.
W,H=56,34
V=[]
for i in range(W+1):
 u=i/W
 for j in range(H+1):
  v=j/H
  span=(.27+u*.98); x=2.78+2.66*u;y=1.05+u*1.10+span*v
  z=.29+.09*m.sin(u*12+v*5)+.023*m.sin(u*37-v*20)
  V.append((x,y,z))
F=[]
for i in range(W):
 for j in range(H):
  x=(i+.5)/W;y=(j+.5)/H
  if ((x-.62)/.095)**2+((y-.55)/.19)**2<1 or ((x-.82)/.13)**2+((y-.29)/.2)**2<1:continue
  if x>.73 and (y> .94-.1*m.sin(x*31) or y< .05+.14*m.sin(x*24)):continue
  a=i*(H+1)+j;F.append((a,a+H+1,a+H+2,a+1))
me=b.data.meshes.new('Perforated membrane');me.from_pydata(V,[],F);me.update();o=b.data.objects.new('Torn tension film',me);S.collection.objects.link(o);add(o,o.name,sail,foil)
for q in me.polygons:q.use_smooth=True
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(n,p,look,w):
 b.ops.object.camera_add(location=p);o=b.context.object;move(o,studio);o.name=n;aim(o,look);o.data.type='ORTHO';o.data.ortho_scale=w;return o
cp=cam('Nadir',(.45,.62,18),(.45,.62,0),12.2)
cq=cam('Three-quarter front', (5,-8,8),(.45,.62,0),13.1)
def light(n,p,target,w,color,size):
 d=b.data.lights.new(n,'AREA');d.energy=w;d.color=color;d.size=size;o=b.data.objects.new(n,d);studio.objects.link(o);o.location=p;aim(o,target)
light('Cool soft key',(-4,-5,7),(0,0,0),830,(.68,.78,1),5.0)
light('Amber reflecting source',(3,2,6),(0,0,0),940,(1,.75,.5),4)
light('Foil camera-side glint',(6,5,3),(4,2,0),550,(.72,.60,1),2)
S.world=b.data.worlds.new('Deep neutral fill');S.world.use_nodes=True;S.world.node_tree.nodes['Background'].inputs[1].default_value=.24
S.unit_settings.system='METRIC';S.render.engine='CYCLES';S.cycles.samples=48;S.cycles.use_denoising=False;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';S.render.resolution_x=1160;S.render.resolution_y=600
S.camera=cp
b.ops.wm.save_as_mainfile(filepath=str(Path('foil-drum.blend').resolve()),compress=True)
for n,c in [('nadir',cp),('inspection',cq)]:
 S.camera=c;S.render.filepath=str(Path(n+'.png').resolve());b.ops.render.render(write_still=True)
