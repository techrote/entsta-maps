import bpy, math, sys, json
from pathlib import Path
from mathutils import Vector
from mathutils import noise
O=Path(sys.argv[-1]).resolve()
O.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.unit_settings.system='METRIC'
def group(n):
 c=bpy.data.collections.new(n);sc.collection.children.link(c);return c
rails=group("01 · load-bearing spars"); fittings=group("02 · docks and fasteners")
cords=group("03 · tension braces"); foilc=group("04 · perforated sail remnant")
stage=group("05 · cameras and light"); anchors=group("06 · mating witnesses")
C=rails
def put(o,n,m=None):
 o.name=n
 for c in list(o.users_collection):c.objects.unlink(o)
 C.objects.link(o)
 if m:o.data.materials.append(m)
 return o
def material(n,col,metal,rough,scale=35,bump=.09):
 m=bpy.data.materials.new(n);m.diffuse_color=(*col,1);m.use_nodes=True
 t=m.node_tree; b=t.nodes.get("Principled BSDF"); b.inputs['Metallic'].default_value=metal
 b.inputs['Roughness'].default_value=rough
 ns=t.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=scale;ns.inputs['Detail'].default_value=4
 cx=t.nodes.new('ShaderNodeTexCoord');t.links.new(cx.outputs['Object'],ns.inputs['Vector'])
 r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.22
 r.color_ramp.elements[0].color=(*(x*.46 for x in col),1)
 r.color_ramp.elements[1].position=.77;r.color_ramp.elements[1].color=(*(x*1.5 for x in col),1)
 t.links.new(ns.outputs['Fac'],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color'])
 bn=t.nodes.new('ShaderNodeBump');bn.inputs['Strength'].default_value=bump;bn.inputs['Distance'].default_value=.016
 t.links.new(ns.outputs['Fac'],bn.inputs['Height']);t.links.new(bn.outputs['Normal'],b.inputs['Normal'])
 return m
steel=material("Indigo-black brushed titanium",(.105,.128,.172),.77,.36)
edge=material("Oxidized exposed alloy",(.265,.223,.177),.75,.46)
cer=material("Pale baked ceramic",(.56,.49,.34),.1,.54)
copper=material("Weathered bronze and copper",(.40,.19,.062),.83,.39)
gmat=material("Crumpled bronze-gold multilayer foil",(.59,.31,.073),.74,.33,80,.13)
dark=material("Charred dark fracture faces",(.065,.044,.037),.34,.58)
def xy(p,z=0):
 return Vector(((p[0]-669)/100,(391-p[1])/100,z))
def bevel(o,w,s=2):
 b=o.modifiers.new("Dressed edges","BEVEL");b.width=w;b.segments=s
 o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
def block(n,p,dim,m,w=.02):
 bpy.ops.mesh.primitive_cube_add(size=1,location=p);o=put(bpy.context.object,n,m)
 o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if w:bevel(o,w)
 return o
def rail(n,a,b,width=.145,depth=.28,z=.0,m=None):
 a,b=xy(a,z),xy(b,z);d=b-a
 o=block(n,(a+b)/2,(width,depth,d.length),m or steel,min(.027,width*.22))
 o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y')
 return o
def cyl(n,p,r,depth,m,vertices=12):
 bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=r,depth=depth,location=p)
 o=put(bpy.context.object,n,m);bevel(o,min(.014,r*.25));return o
def ring(n,p,ri,ro,h,m):
 N=64;vs=[(p.x+r*math.cos(i*math.tau/N),p.y+r*math.sin(i*math.tau/N),p.z+z) for r,z in ((ri,-h/2),(ro,-h/2),(ri,h/2),(ro,h/2)) for i in range(N)]
 f=[]
 for i in range(N):
  j=(i+1)%N
  f.extend([(i,j,N+j,N+i),(2*N+i,3*N+i,3*N+j,2*N+j),(i,2*N+i,2*N+j,j),(N+i,N+j,3*N+j,3*N+i)])
 me=bpy.data.meshes.new(n);me.from_pydata(vs,[],f);me.update();o=bpy.data.objects.new(n,me);C.objects.link(o);o.data.materials.append(m);bevel(o,.022,3)
 return o
def wire(n,pps,m,w=.022):
 d=bpy.data.curves.new(n,'CURVE');d.dimensions='3D';d.bevel_depth=w;d.bevel_resolution=2
 s=d.splines.new('POLY');s.points.add(len(pps)-1)
 for pt,(p,z) in zip(s.points,pps):pt.co=(*xy(p,z),1)
 o=bpy.data.objects.new(n,d);C.objects.link(o);d.materials.append(m)
def pin(n,p,s=.09):
 cyl(n,xy(p,.2),s,.085,copper,8)
top=[(181,271),(550,273),(786,269),(1346,267)]
bot=[(181,508),(550,507),(786,509),(1346,506)]
for li,side in enumerate((top,bot)):
 for j in range(3):
  a,b=side[j:j+2]
  rail(f'Chord {li}-{j}',a,b,.18,.31)
  off=6 if li==0 else -6
  rail(f'Wear lip {li}-{j}',(a[0],a[1]+off),(b[0],b[1]+off),.027,.043,.15,edge)
for j in range(4):rail('Bay upright '+str(j),top[j],bot[j],.183,.34)
for a,b in [((181,297),(218,335)),((185,487),(228,438)),((1346,336),(1297,267)),((1346,440),(1297,506)),((550,326),(597,273)),((786,326),(741,270)),((550,452),(596,507)),((786,451),(740,509)),((197,283),(490,506)),((198,490),(463,276))]:
 rail('Web or gusset',a,b,.083,.17,m=edge)
leg1=[(627,515),(738,603),(855,730),(1010,908)]
leg2=[(790,514),(878,600),(975,733),(1072,829)]
for k,pts in enumerate((leg1,leg2)):
 for j in range(3):rail(f'Sheared branch chord {k}.{j}',pts[j],pts[j+1],.17,.31)
 for p in pts[1:]:
  rail('Branch inner spine',(p[0]-14,p[1]-20),p,.033,.065,.149,edge)
for i in (1,2,3):
 a,b=leg1[i],leg2[i];rail('Branch web',a,b,.082,.17)
 if i<3:rail('Raking brace',a,leg2[i+1],.068,.17)
for a,b in [((1006,901),(1027,925)),((1068,824),(1096,844)),((1035,855),(1044,877))]:
 rail('Fractured rib end',a,b,.047,.14,m=dark)
C=fittings
for j,(p,up,down) in enumerate([((94,392),top[0],bot[0]),((1451,390),top[3],bot[3])]):
 for a in [up,down]:
  l=math.hypot(a[0]-p[0],a[1]-p[1]); tie=(p[0]+66*(a[0]-p[0])/l,p[1]+66*(a[1]-p[1])/l)
  rail('Dock buttress',tie,a,.20,.32,m=edge)
 base=xy(p)
 ring('Main dock collar',base,.47,.68,.36,steel)
 ring('Bronze lip at socket',base+Vector((0,0,.19)),.455,.51,.081,copper)
 ring('Collar stepped service track',base+Vector((0,0,-.182)),.47,.57,.065,edge)
 for i in range(12):
  t=i*math.tau/12
  cyl('Twelve captive socket fasteners',base+Vector((.591*math.cos(t),.591*math.sin(t),.22)),.046,.071,copper,8)
 for i in range(6):
  t=(i+.5)*math.tau/6
  o=block('Segmented receiver pad',base+Vector((.703*math.cos(t),.703*math.sin(t),-.035)),(.20,.134,.22),steel,.032)
  o.rotation_euler.z=t
for x,y in [(181,271),(550,273),(786,269),(1346,267),(550,507),(786,509)]:
 block('Bolted underside gusset plate',xy((x,y),-.168),(.37,.29,.087),edge,.023)
for j,(x,y) in enumerate(top+bot+[(551,389),(786,392),(667,278),(669,507),(855,730),(878,600),(975,733)]):
 block('Ceramic isolation saddle',xy((x,y),.157),(.245,.243,.112),cer,.025)
 for i in (-1,1):
  pin('Rivet', (x+i*7,y-6),.034);pin('Rivet',(x+i*7,y+6),.034)
for y in (271,507):
 for x in (303,452,924,1129,1236):block('Chord cable clip',xy((x,y),.17),(.113,.22,.071),copper,.014)
C=cords
mast=(665,110)
rail('Dorsal tension post',(624,273),mast,.115,.36,z=-.02)
for k,a in enumerate([(181,273),(550,273),(905,269),(1346,267)]):
 pts=[]
 for i in range(19):
  t=i/18; pt=(mast[0]+(a[0]-mast[0])*t,mast[1]+(a[1]-mast[1])*t+11*math.sin(math.pi*t))
  pts.append((pt,.07+.12*math.sin(math.pi*t)))
 wire('Dorsal tether '+str(k),pts,copper if k==0 else edge,.018)
for k,a in enumerate([(976,732),(1066,822),(1180,506)]):
 p=[((a[0]+i*3,a[1]+9*math.sin(i*.41)),.16+i*.002) for i in range(18)]
 wire('Broken foil lacing '+str(k),p,copper,.015)
C=foilc
# Structured triangular folds with two real holes and ragged perimeter.
vs=[];faces=[];idx={}
for j in range(49):
 v=j/48
 for i in range(65):
  u=i/64
  x=198+292*u+26*v + 12*math.sin(math.pi*v)*math.sin(3*u+1)
  y=283+201*v-19*math.sin(math.pi*u)+6*math.sin(u*6.6)*v
  n=noise.noise_vector(Vector((x*.046,y*.046,19.2)))[0]
  z=.036+.082*math.sin(.068*x+.091*y+4*n)+.034*math.sin(.17*x-.086*y+1.25*math.sin(.055*y))+.068*n
  idx[i,j]=len(vs);vs.append(xy((x,y),z))
for j in range(48):
 for i in range(64):
  verts=[idx[i,j],idx[i+1,j],idx[i+1,j+1],idx[i,j+1]]
  mid=sum((vs[k] for k in verts),Vector())/4
  x=mid.x*100+669;y=391-mid.y*100
  if ((x-302)/35)**2+((y-340)/26)**2<1+.12*math.sin(y*.22) or ((x-417)/18)**2+((y-418)/19)**2<1: continue
  if j>40 and i<10+4*math.sin(.7*j):continue
  if j<3 and i>20 and i<43+3*math.sin(i):continue
  if i>55 and j>38+3*math.sin(i):continue
  faces.extend([(verts[0],verts[3],verts[1]),(verts[1],verts[3],verts[2])])
me=bpy.data.meshes.new('Editable triangulated torn foil');me.from_pydata(vs,[],faces);me.update()
o=bpy.data.objects.new('Buckled sail foil with open tears',me);C.objects.link(o);me.materials.append(gmat)
sol=o.modifiers.new("Double-sided foil thickness","SOLIDIFY");sol.thickness=.007
for f in me.polygons:f.use_smooth=True
C=anchors
for n,p in [('DOCK_L',(94,392)),('DOCK_R',(1451,390)),('BAY_ORIGIN',(669,391))]:
 bpy.ops.object.empty_add(type='ARROWS',location=xy(p));put(bpy.context.object,n)
C=stage
def camera(n,pos,look,size):
 bpy.ops.object.camera_add(location=pos)
 o=put(bpy.context.object,n);o.rotation_euler=(Vector(look)-o.location).to_track_quat('-Z','Y').to_euler()
 o.data.type='ORTHO';o.data.ortho_scale=size
 return o
topcam=camera('90-degree nadir (source camera)',(.99,-1.21,20),(.99,-1.21,0),15.36)
obcam=camera('Raking material inspection',(14,-11,13),(.9,-1.32,0),16.8)
def light(n,p,energy,size,color):
 bpy.ops.object.light_add(type='AREA',location=p);o=put(bpy.context.object,n)
 o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler();o.data.energy=energy;o.data.shape='DISK';o.data.size=size;o.data.color=color
light('Broad warm softbox',(-4,-4,8),1400,9,(1,.82,.63))
light('Cool rim', (5,5,6),1550,7,(.57,.72,1))
light('Neutral bounce',(5,-6,4),450,8,(1,.95,.85))
sc.world=bpy.data.worlds.new('Baseline vacuum illumination');sc.world.use_nodes=True
sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.27,.30,.36,1)
sc.world.node_tree.nodes['Background'].inputs[1].default_value=.45
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=48;sc.cycles.use_denoising=False
sc.render.resolution_x=1536;sc.render.resolution_y=1024;sc.render.resolution_percentage=100
sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='AgX'
sc.camera=topcam
for o in bpy.context.selected_objects:o.select_set(False)
sc['source_origin_px']='669,391: +X image right; +Y image up; +Z thickness above plan'
sc['unit_assumption']='100 source pixels per modeled metre; relative scale, not measured world size'
bpy.ops.wm.save_as_mainfile(filepath=str(O/'shear-junction.blend'),compress=True)
for camera_,name in ((topcam,'nadir'),(obcam,'inspection')):
 sc.camera=camera_;sc.render.filepath=str(O/(name+'.png'));bpy.ops.render.render(write_still=True)
print('OBJECTS',len(bpy.data.objects),'MESHES',sum(o.type=='MESH' for o in bpy.data.objects),'CURVES',sum(o.type=='CURVE' for o in bpy.data.objects),'MATERIALS',len(bpy.data.materials))

