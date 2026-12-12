import bpy as b, math as m, json
from mathutils import Vector
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view
b.ops.object.select_all(action='SELECT');b.ops.object.delete(use_global=False)
s=b.context.scene
def color(n,c,metal=0,rough=.4):
 a=b.data.materials.new(n);a.diffuse_color=(*c,1);a.use_nodes=True;p=a.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough;return a
steel=color('Salt-pitted titanium',(.39,.34,.24),.68,.44)
shadow=color('Graphite-dark milled recesses',(.105,.083,.067),.62,.48)
metal=color('Polished bronze gear collars',(.24,.137,.058),.76,.31)
glint=color('Thickened abrasion plate',(.56,.47,.31),.65,.32)
foil=color('Silica nacre film',(.22,.59,.54),.43,.23)
def distress(mat,lo,hi):
 nt=mat.node_tree;n=nt.nodes;p=n.get('Principled BSDF'); noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=7.9;noise.inputs['Detail'].default_value=3.7
 tc=n.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],noise.inputs['Vector'])
 r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.22;r.color_ramp.elements[0].color=(*lo,1);r.color_ramp.elements[1].position=.81;r.color_ramp.elements[1].color=(*hi,1)
 nt.links.new(noise.outputs['Fac'],r.inputs['Fac']);nt.links.new(r.outputs['Color'],p.inputs['Base Color'])
 bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.25;bump.inputs['Distance'].default_value=.028;nt.links.new(noise.outputs['Fac'],bump.inputs['Height']);nt.links.new(bump.outputs['Normal'],p.inputs['Normal'])
distress(steel,(.095,.064,.042),(.42,.36,.27));distress(glint,(.16,.12,.083),(.56,.49,.36))
p=foil.node_tree.nodes.get('Principled BSDF');p.inputs['Transmission Weight'].default_value=.35;p.inputs['Alpha'].default_value=.69
def attach(o,n,mat):o.name=n;o.data.materials.append(mat);return o
def xyz(u,v,z=0):return Vector(((u-768)*.01,(512-v)*.01,z))
def bodymesh(n,vs,faces,mat,bev=.02):
 d=b.data.meshes.new(n);d.from_pydata(vs,[],faces);d.update();o=b.data.objects.new(n,d);s.collection.objects.link(o);attach(o,n,mat)
 if bev:
  x=o.modifiers.new('Cut-metal edge break','BEVEL');x.width=bev;x.segments=2;o.modifiers.new('Weighted panel normals','WEIGHTED_NORMAL')
 return o
def cyl(n,a,c,r,mat,nside=20):
 d=c-a;b.ops.mesh.primitive_cylinder_add(vertices=nside,radius=r,depth=d.length,location=(a+c)/2);o=attach(b.context.object,n,mat);o.rotation_euler=d.to_track_quat('Z','Y').to_euler();z=o.modifiers.new('Turned edge radius','BEVEL');z.width=min(.035,r*.17);z.segments=2;o.modifiers.new('Normals','WEIGHTED_NORMAL');return o
def rod(n,a,c,t,w,mat):
 d=c-a;b.ops.mesh.primitive_cube_add(size=1,location=(a+c)/2);o=attach(b.context.object,n,mat);o.dimensions=(w,t,d.length);b.ops.object.transform_apply(location=False,rotation=False,scale=True);o.rotation_euler=d.to_track_quat('Z','Y').to_euler();x=o.modifiers.new('Broken edges','BEVEL');x.width=.028;x.segments=2;o.modifiers.new('Weighted normals','WEIGHTED_NORMAL');return o
def ring(n,c,rad,tube,mat,normal=(0,0,1)):
 b.ops.mesh.primitive_torus_add(major_radius=rad,minor_radius=tube,major_segments=44,minor_segments=10,location=c);o=attach(b.context.object,n,mat);o.rotation_euler=Vector(normal).to_track_quat('Z','Y').to_euler();return o
def curve(n,points,mat,w):
 c=b.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=w;c.bevel_resolution=2;c.resolution_u=10
 l=c.splines.new('POLY');l.points.add(len(points)-1)
 for p,v in zip(l.points,points):p.co=(*v,1)
 o=b.data.objects.new(n,c);s.collection.objects.link(o);attach(o,n,mat);return o
def arch(theta,r,z=0):return xyz(585+346*r*m.cos(theta),511-355*r*m.sin(theta),z)
for ix,(l,h) in enumerate([(54,119),(119,183),(183,244),(244,303)]):
 for side,z in [(0,-.18),(1,.18)]:
  N=18;points=[m.radians(l+(h-l)*i/N) for i in range(N+1)]
  for rail,(i0,i1) in enumerate(((.90,.945),(1.022,1.064))):
   v=[];f=[]
   for a in points:
    v.extend([arch(a,i0,z-.073),arch(a,i1,z-.073),arch(a,i1,z+.073),arch(a,i0,z+.073)])
   f.append((3,2,1,0))
   for i in range(N):
    for j in range(4):f.append((i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j))
   f.append(tuple(N*4+j for j in range(4)))
   bodymesh('Open C guide %d shell %d rail %d'%(ix,side,rail),v,f,steel)
  for j in range(4):
   u=m.radians(l+(h-l)*(j+.15)/4); w=m.radians(l+(h-l)*(j+.31)/4)
   rod('Riveted lateral rail web',arch(u,.93,z),arch(w,1.05,z),.10,.16,steel)
 for j in range(2):
  a=m.radians(l+(h-l)*(j+.22)/2); c=m.radians(l+(h-l)*(j+1.0)/2)
  rod('Diagonal web',arch(a,.94,.22),arch(c,1.05,-.22),.105,.12,glint)
  ring('Recess bolt seat',arch(a,1,.285),.077,.019,shadow)
 for j in range(4):
  a=m.radians(l+(h-l)*(j+.57)/4)
  bodymesh('Worn ratchet tooth', [arch(a-.042,1.04,-.15),arch(a+.042,1.04,-.15),arch(a+.031,1.18,-.15),arch(a-.042,1.04,.15),arch(a+.042,1.04,.15),arch(a+.031,1.18,.15)],[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],glint)
pivot=xyz(808,530,.02); elbow1=xyz(1062,385,.12); elbow2=xyz(1066,632,-.09)
top=xyz(1285,224,.17); bot=xyz(1283,659,-.12)
cyl('Split capstan axial body',pivot+Vector((-.60,0,0)),pivot+Vector((.43,0,0)),.42,shadow)
for x,r in [(-.56,.45),(-.39,.41),(-.08,.48),(.21,.48),(.42,.41)]:
 q=pivot+Vector((x,0,0));cyl('Bronze bearing lamination',q,q+Vector((.10,0,0)),r,metal)
for end,elbow,i in [(top,elbow1,0),(bot,elbow2,1)]:
 for z in [-.145,.145]:
  a=pivot+Vector((.25,0,z));q=elbow+Vector((0,0,z));e=end+Vector((-.10,0,z));rod('Fork %s inner box beam'%i,a,q,.14,.19,steel);rod('Fork %s outer taper rail'%i,q,e,.105,.13,steel)
 for k in range(4):
  P=elbow.lerp(end,k*.22);Q=elbow.lerp(end,(k+1)*.22)
  rod('Brazed fork tension brace',P+Vector((0,0,.12)),Q+Vector((0,0,-.12)),.064,.074,metal)
 ring('Bolt-through eyelet %s'%i,end,.149,.057,glint)
 def socket(n,x):
  o=b.data.objects.new(n,None);s.collection.objects.link(o);o.location=x;o.empty_display_size=.2
 socket('Socket_%s'%i,end)
for k,(a,end) in enumerate([(2.03,elbow1),(4.41,elbow2),(3.18,pivot)]):
 a=arch(a,1,.07); pts=[]
 for j in range(17):
  v=j/16;pts.append(a.lerp(end,v)+Vector((0,-.053*m.sin(m.pi*v),.026*m.sin(m.pi*v))))
 curve('Tension cable %d'%k,pts,shadow,.026)
for j in range(7):
 ang=m.radians(57+3*j);a=arch(ang,1.015,.13)
 curve('Frayed strand %s'%j,[a,a+Vector((.10,.057, .02)),a+Vector((.18,.01+.028*j,.042-.012*j))],steel,.009)
points=[xyz(1150,325,.21),xyz(1190,291,.22),xyz(1212,330,.18),xyz(1245,419,.17),xyz(1204,398,.24),xyz(1178,367,.28),xyz(1192,349,.33)]
skin=bodymesh('Torn nacre foil, open triangle cove',points,[(0,1,6),(1,2,6),(2,3,6),(3,4,6),(4,5,6),(5,0,6)],foil,0)
th=skin.modifiers.new('Thin original foil gauge','SOLIDIFY');th.thickness=.009
def camera(n,pos,ortho):
 d=b.data.cameras.new(n);o=b.data.objects.new(n,d);s.collection.objects.link(o);o.location=pos;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler();d.type='ORTHO';d.ortho_scale=ortho;return o
C=camera('Nadir artwork registration',(0,0,21),15.36); C.rotation_euler=(0,0,0); D=camera('Material and underside inspection',(5,-7,10),13.8)
def light(n,c,e,size):
 b.ops.object.light_add(type='AREA',location=c);o=b.context.object;o.name=n;o.data.energy=e;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
light('Solar key',(-4,3,7),1800,5);light('Rim',(3,-5,5),1100,4);light('Return',(-2,-5,-2),650,4)
s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.use_denoising=False
s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.render.resolution_x=1536;s.render.resolution_y=1024;s.render.resolution_percentage=65
s.camera=C; b.context.view_layer.update()
bounds={}
for n in ['Socket_0','Socket_1']:
 a=world_to_camera_view(s,C,b.data.objects[n].location);bounds[n]=[round(a.x*1536,4),round((1-a.y)*1024,4)]
Path('sockets.json').write_text(json.dumps({'metric_units':True,'staged_anchor_pixels':bounds,'native_camera_reference':[1536,1024],'object_count':len(s.objects),'meshes':sum(o.type=='MESH' for o in s.objects),'curves':sum(o.type=='CURVE' for o in s.objects)},indent=2)+'\n')
b.ops.wm.save_as_mainfile(filepath=str(Path('split-ratchet.blend').resolve()),compress=True)
for c,n in [(C,'nadir'),(D,'inspection')]:
 s.camera=c;s.render.filepath=str(Path(n+'.png').resolve());b.ops.render.render(write_still=True)
