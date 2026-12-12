import bpy as b, math as m, json
from mathutils import Vector
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
def mat(n,c,metal,rough):
 a=b.data.materials.new(n);a.use_nodes=True;a.diffuse_color=(*c,1)
 p=a.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 return a
metal=mat('Blue-black titanium spars',(.075,.102,.139),.83,.26)
gold=mat('Warm sliding sleeves',(.51,.284,.128),.74,.26)
veil=mat('Dart foil',(.28,.32,.39),.74,.26)
t=veil.node_tree;P=t.nodes.get('Principled BSDF');out=t.nodes.get('Material Output')
G=b.data.node_groups.new('Dart · translucent film and broken interference','ShaderNodeTree')
G.interface.new_socket(name='Off-axis film',in_out='INPUT',socket_type='NodeSocketFloat')
G.interface.new_socket(name='Clear fraction',in_out='INPUT',socket_type='NodeSocketFloat')
G.interface.new_socket(name='Film thickness',in_out='OUTPUT',socket_type='NodeSocketFloat')
G.interface.new_socket(name='Transmission',in_out='OUTPUT',socket_type='NodeSocketFloat')
G.interface.new_socket(name='Foil color',in_out='OUTPUT',socket_type='NodeSocketColor')
inp=G.nodes.new('NodeGroupInput');outg=G.nodes.new('NodeGroupOutput')
noise=G.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=7;noise.inputs['Detail'].default_value=3
mr=G.nodes.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=195;mr.inputs['To Max'].default_value=475
th=G.nodes.new('ShaderNodeMath');th.operation='MULTIPLY'
G.links.new(noise.outputs['Fac'],mr.inputs['Value']);G.links.new(mr.outputs[0],th.inputs[0]);G.links.new(inp.outputs['Off-axis film'],th.inputs[1])
G.links.new(th.outputs[0],outg.inputs['Film thickness']);G.links.new(inp.outputs['Clear fraction'],outg.inputs['Transmission'])
# Stylized pigment response: real thin film plus a restrained broken angle tint.
lw=G.nodes.new('ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.36
phase=G.nodes.new('ShaderNodeMath');phase.operation='MULTIPLY_ADD';phase.inputs[1].default_value=.30;phase.inputs[2].default_value=-.07
G.links.new(noise.outputs['Fac'],phase.inputs[0])
add=G.nodes.new('ShaderNodeMath');add.operation='ADD';G.links.new(lw.outputs['Facing'],add.inputs[0]);G.links.new(phase.outputs[0],add.inputs[1])
ramp=G.nodes.new('ShaderNodeValToRGB');G.links.new(add.outputs[0],ramp.inputs[0])
for e,pos,col in zip(ramp.color_ramp.elements,(0,1),((.24,.51,.53,1),(.53,.41,.24,1))):e.position=pos;e.color=col
for pos,col in [(.30,(.29,.37,.52,1)),(.55,(.40,.27,.44,1)),(.76,(.28,.49,.46,1))]:ramp.color_ramp.elements.new(pos).color=col
amp=G.nodes.new('ShaderNodeMath');amp.operation='MULTIPLY';amp.inputs[1].default_value=.72;G.links.new(inp.outputs['Off-axis film'],amp.inputs[0])
pigment=G.nodes.new('ShaderNodeMixRGB');pigment.inputs[1].default_value=(.28,.32,.39,1);G.links.new(amp.outputs[0],pigment.inputs[0]);G.links.new(ramp.outputs[0],pigment.inputs[2]);G.links.new(pigment.outputs[0],outg.inputs['Foil color'])
grp=t.nodes.new('ShaderNodeGroup');grp.node_tree=G;grp.inputs[0].default_value=1;grp.inputs[1].default_value=.28
t.links.new(grp.outputs[2],P.inputs['Base Color']);t.links.new(grp.outputs[0],P.inputs['Thin Film Thickness']);P.inputs['Thin Film IOR'].default_value=1.42
mix=t.nodes.new('ShaderNodeMixShader');clear=t.nodes.new('ShaderNodeBsdfTransparent')
t.links.new(grp.outputs[1],mix.inputs[0]);t.links.new(P.outputs[0],mix.inputs[1]);t.links.new(clear.outputs[0],mix.inputs[2]);t.links.new(mix.outputs[0],out.inputs[0])
def rod(n,p,q,r,ma):
 p=Vector(p);q=Vector(q);v=q-p
 b.ops.mesh.primitive_cylinder_add(vertices=16,radius=r,depth=v.length,location=(p+q)/2)
 ob=b.context.object;ob.name=n;ob.rotation_euler=v.to_track_quat('Z','Y').to_euler();ob.data.materials.append(ma);return ob
def wire(n,pts,r,ma):
 d=b.data.curves.new(n,'CURVE');d.dimensions='3D';d.bevel_depth=r;d.bevel_resolution=2;l=d.splines.new('POLY');l.points.add(len(pts)-1)
 for a,p in zip(l.points,pts):a.co=(*p,1)
 ob=b.data.objects.new(n,d);ob.data.materials.append(ma);s.collection.objects.link(ob)
 return ob
def endpoint(side,sign,retract=1):
 return slot(side,sign).lerp(Vector((side*4.61,sign*2.52,.21)),.14+.86*retract)
def slot(side,sign):
 return Vector((side*.32,sign*.21,0))
rods=[]
rod('Spinal hinge body',(-1.25,0,0),(1.25,0,0),.14,metal)
for side in (-1,1):
 for sign in (-1,1):
  a=slot(side,sign);v=endpoint(side,sign)-a
  rod('Hinged yoke tie',(side*.29,0,0),a,.095,metal)
  rod('Fixed telescopic sleeve',a,a+.36*v,.079,metal)
  rod('Sleeve collar',a+.33*v,a+.37*v,.10,gold)
  slider=rod('Deployed inner spar',a+.32*v,a+v,.043,gold)
  rods.append((side,sign,slider))
n=49;h=29;panels=[]
def quad(side,u,v,s=1):
 x=side*(.96+u*3.65*s)
 w=.17+2.35*(1-abs(u-.96))**1.22
 y=(v*2-1)*(.30+(w-.30)*s)
 z=.18*sin(u,v)*s+.10*u
 return (x,y,z)
def sin(u,v):return m.sin(6.3*u+2.3*v)*m.sin(m.pi*v)+.15*m.sin(25*u+v*5)
for side in (-1,1):
 points=[quad(side,i/(n-1),j/(h-1)) for i in range(n) for j in range(h)]
 faces=[]
 for i in range(n-1):
  for j in range(h-1):
   u=(i+.5)/(n-1);v=(j+.5)/(h-1)
   if u>.78 and (v<.08+.11*m.sin(u*31+side) or v>.94-.08*m.sin(u*43)):continue
   if ((u-.65)/.059)**2+((v-(.62 if side>0 else .37))/.13)**2<1:continue
   if ((u-.86)/.04)**2+((v-.51)/.067)**2<1:continue
   k=i*h+j;face=(k,k+h,k+h+1,k+1);faces.append(face if side>0 else face[::-1])
 me=b.data.meshes.new('Perforated dart diaphragm');me.from_pydata(points,[],faces);me.update()
 o=b.data.objects.new('Independent '+'starboard' if side>0 else 'Independent port',me);s.collection.objects.link(o);me.materials.append(veil);panels.append(o)
 for f in me.polygons:f.use_smooth=True
 o.shape_key_add(name='Deployed');k=o.shape_key_add(name='Drawn in')
 for i,q in enumerate(k.data):q.co=quad(side,(i//h)/(n-1),(i%h)/(h-1),.55)
 for fr,nv in ((1,0),(54,1),(108,0)):k.value=nv;k.keyframe_insert('value',frame=fr)
for side,sign,o in rods:
 i,j=36,0 if sign<0 else h-1
 foil_tip=lambda value: Vector(quad(side,i/(n-1),j/(h-1),value))
 tether=rod("Tip to cloth · indexed reefing stay",endpoint(side,sign),foil_tip(1),.021,gold)
 tether["side"]=side;tether["sign"]=sign;tether["vertex"]=i*h+j
 nominal=(endpoint(side,sign)-foil_tip(1)).length
 a=slot(side,sign);d0=endpoint(side,sign)-a
 for fr,r in ((1,1),(54,.55),(108,1)):
  # Sleeve remains fixed. Slider overlaps its guide while retracted.
  e=endpoint(side,sign,r);d=e-a; root=a+.32*d0
  o.location=(root+e)/2;o.rotation_euler=(e-root).to_track_quat('Z','Y').to_euler();o.scale.z=(e-root).length/(.68*d0.length)
  f=foil_tip(r);tether.location=(f+e)/2;tether.rotation_euler=(f-e).to_track_quat('Z','Y').to_euler();tether.scale.z=(f-e).length/nominal
  for p in ('location','rotation_euler','scale'):
   o.keyframe_insert(p,frame=fr);tether.keyframe_insert(p,frame=fr)
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(n,p,k=10.7):
 d=b.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=k
 o=b.data.objects.new(n,d);s.collection.objects.link(o);o.location=p;aim(o,(0,0,0));return o
nadir=cam('Nadir',(0,0,15));rake=cam('Low solar aspect',(1,-8,5))
def light(n,p,energy,size,color):
 d=b.data.lights.new(n,'AREA');d.energy=energy;d.color=color;d.shape='RECTANGLE';d.size=size;d.size_y=size*.44
 o=b.data.objects.new(n,d);s.collection.objects.link(o);o.location=p;aim(o,(0,0,0))
light('Long cool source',(1,3,6),2000,8,(.7,.81,1))
light('Warm skimming source',(-3,-4,3),1550,5,(1,.77,.50))
s.frame_end=108;s.frame_set(1);s.camera=nadir
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.seed=209;s.cycles.use_denoising=False
s.render.film_transparent=True;s.render.resolution_x=880;s.render.resolution_y=536;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGBA'
b.ops.wm.save_as_mainfile(filepath=str(Path('split-dart.blend').resolve()),compress=True)
for n,cam,fr,coat in (('plan-control',nadir,1,0),('plan-film',nadir,1,1),('rake-control',rake,1,0),('rake-film',rake,1,1),('reefed-film',rake,54,1)):
 s.frame_set(fr);s.camera=cam;grp.inputs[0].default_value=coat;s.render.filepath=str(Path(n+'.png').resolve());b.ops.render.render(write_still=True)
