import bpy as b,math,random,json
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
b.ops.object.select_all(action='SELECT'); b.ops.object.delete(use_global=False)
s=b.context.scene;s.unit_settings.system='METRIC';r=random.Random(18)
def mat(n,low,high,metal,rough,sc):
 m=b.data.materials.new(n);m.use_nodes=True;g=m.node_tree;p=g.nodes.get('Principled BSDF');p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 t=g.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=4
 c=g.nodes.new('ShaderNodeValToRGB');c.color_ramp.elements[0].position=.26;c.color_ramp.elements[0].color=(*low,1);c.color_ramp.elements[1].position=.74;c.color_ramp.elements[1].color=(*high,1)
 g.links.new(t.outputs['Fac'],c.inputs[0]);g.links.new(c.outputs[0],p.inputs['Base Color'])
 bo=g.nodes.new('ShaderNodeBump');bo.inputs['Strength'].default_value=.20;bo.inputs['Distance'].default_value=.027;g.links.new(t.outputs['Fac'],bo.inputs['Height']);g.links.new(bo.outputs[0],p.inputs['Normal']);return m
bl=mat('Graphite enamel with eroded pits',(.017,.021,.025),(.082,.11,.13),.72,.49,36)
br=mat('Weathered phosphor bronze',(.11,.047,.021),(.42,.235,.098),.82,.36,64)
st=mat('Exposed rolled rail',(.06,.045,.034),(.22,.18,.123),.82,.43,45)
def make(n,pts,faces,m,w=.035):
 mesh=b.data.meshes.new(n);mesh.from_pydata(pts,[],faces);mesh.update();o=b.data.objects.new(n,mesh);s.collection.objects.link(o);mesh.materials.append(m)
 if w:q=o.modifiers.new('Rounded exposed edges','BEVEL');q.width=w;q.segments=2
 return o
def arc(n,c,ri,ro,lo,hi,a,z,m):
 k=72 if z-a>=math.tau-.0001 else max(4,int((z-a)*13))
 full=z-a>=math.tau-.0001; N=k if full else k+1
 pts=[(c[0]+rad*math.cos(a+(z-a)*i/k),c[1]+rad*math.sin(a+(z-a)*i/k),zz) for zz,rad in [(lo,ri),(lo,ro),(hi,ri),(hi,ro)] for i in range(N)]
 faces=[]
 for i in range(k):
  j=(i+1)%N;faces.extend([(i,j,j+N,i+N),(i+2*N,i+3*N,j+3*N,j+2*N),(i,i+2*N,j+2*N,j),(i+N,j+N,j+3*N,i+3*N)])
 if not full:faces.extend([(0,N,3*N,2*N),(N-1,3*N-1,4*N-1,2*N-1)])
 return make(n,pts,faces,m)
arc('Stepped bearing lower housing',(0,0),3.48,5.03,-.46,-.12,0,math.tau,bl)
arc('Exposed bearing bronze race',(0,0),3.42,3.69,-.12,.31,0,math.tau,br)
arc('Upper alloy ring',(0,0),3.83,4.37,-.11,.23,0,math.tau,st)
for i in range(8):
 alpha=i*math.tau/8
 arc('Replaceable curved armour shoe %d'%i,(0,0),4.35,5.08+r.uniform(-.13,.19),-.1,.25,alpha+.04,alpha+.75,bl)
 pos=(4.68*math.cos(alpha+.36),4.68*math.sin(alpha+.36))
 arc('Captive bolt insert %d'%i,pos,.115,.213,.23,.31,0,math.tau,br)
for i in range(24):
 a=i*math.tau/24
 arc('Individual bearing roll %d'%i,(0,0),3.68,3.88,-.025,.15,a+.034,a+.215,st)
P=(5.184,4.654);arc('Separate surviving anchor eye',P,.325,.74,-.32,.34,0,math.tau,br)
def beam(n,a,c,w,d,m):
 a=Vector(a); c=Vector(c);q=(c-a).normalized()
 b.ops.mesh.primitive_cube_add(size=1,location=(a+c)/2);o=b.context.object;o.name=n;o.rotation_euler=q.to_track_quat('X','Z').to_euler()
 o.scale=((c-a).length,w,d);b.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
 v=o.modifiers.new('Tumbled rail edges','BEVEL');v.width=.062;v.segments=2
 return o
for j,(aa,bb) in enumerate([((2.8,4.0,-.05),(4.77,4.58,-.05)),((4.08,2.48,-.09),(5.16,4.08,-.09)),((4.24,3.29,-.31),(4.94,3.70,-.12)),((-3.55,-3.48,-.1),(-4.67,-5.0,-.26)),((-3.58,-3.81,-.29),(-4.28,-5.16,-.25))]):beam('Triangulated anchor web '+str(j),aa,bb,.43 if j<3 else .50,.31,st if j<3 else bl)
def cable(n,R,a0,a1,z,m):
 c=b.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=.082;c.bevel_resolution=3
 v=c.splines.new('POLY');v.points.add(62)
 for i,p in enumerate(v.points):
  t=i/62; a=a0+(a1-a0)*t;R2=R+.04*math.sin(t*16)
  p.co=(R2*math.cos(a),R2*math.sin(a),z+.05*math.sin(t*20),1)
 o=b.data.objects.new(n,c);s.collection.objects.link(o);c.materials.append(m)
cable('Stored tension return left',5.05,1.77,3.08,.25,br)
cable('Stored tension return right',5.22,1.77,3.06,.20,st)
for n,p in [('Datum main bore',(0,0,0)),('Datum surviving lug',(*P,0))]:
 o=b.data.objects.new(n,None);s.collection.objects.link(o);o.location=p;o.empty_display_size=.28
def cam(n,loc,target,ortho):
 c=b.data.cameras.new(n);c.type='ORTHO';c.ortho_scale=ortho;o=b.data.objects.new(n,c);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();return o
# West-source center normalized origins are kept as raster fitting witnesses.
ctr=(.156,-.034,0)
top=cam('Nadir native-reference',(.156,-.034,22),ctr,13.12)
hero=cam('Three-quarter material inspection',(14,-16,14),(0,0,0),17.3)
for n,p,pow,sz,col in [('Cool bounce',(-5,6,8),1550,7,(.72,.83,1)),('Key',(1,-6,9),2750,8,(1,.89,.75)),('Rake',(6,5,3),900,6,(1,.77,.61))]:
 l=b.data.lights.new(n,'AREA');l.energy=pow;l.shape='DISK';l.size=sz;l.color=col;o=b.data.objects.new(n,l);s.collection.objects.link(o);o.location=p;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=4;s.render.resolution_x=1312;s.render.resolution_y=1199;s.render.resolution_percentage=65;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
s.camera=top;b.context.view_layer.update()
w={}
for n in ('Datum main bore','Datum surviving lug'):
 p=world_to_camera_view(s,top,b.data.objects[n].location);w[n]=[p.x*1312,(1-p.y)*1199]
Path('anchors.json').write_text(json.dumps(w,indent=2)+'\n')
b.ops.wm.save_as_mainfile(filepath=str(Path('winding-eye.blend').absolute()),compress=True)
for name,c in [('nadir',top),('inspection',hero)]:
 s.camera=c;s.render.filepath=str(Path(name+'.png').absolute());b.ops.render.render(write_still=True)
