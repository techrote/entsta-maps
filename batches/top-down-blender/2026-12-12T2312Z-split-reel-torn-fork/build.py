import bpy, math, random, os, json
from mathutils import Vector
from math import sin,cos,pi
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b=bpy; b.ops.wm.read_factory_settings(use_empty=True)
rng=random.Random(1812)
def mat(name,base,metal,rough):
 m=b.data.materials.new(name);m.diffuse_color=(*base,1);m.use_nodes=True
 n=m.node_tree.nodes;p=n.get('Principled BSDF');p.inputs['Base Color'].default_value=(*base,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=74;t.inputs['Detail'].default_value=3
 q=n.new('ShaderNodeBump');q.inputs['Strength'].default_value=.22;q.inputs['Distance'].default_value=.018
 if name.startswith(('Graphite','Ceramic','Honey')):
  r=n.new('ShaderNodeValToRGB')
  r.color_ramp.elements[0].position=.21;r.color_ramp.elements[0].color=(*(v*.42 for v in base),1)
  r.color_ramp.elements[1].position=.8;r.color_ramp.elements[1].color=(*(v*1.19 for v in base),1)
  m.node_tree.links.new(t.outputs['Fac'],r.inputs[0]);m.node_tree.links.new(r.outputs[0],p.inputs['Base Color'])
 m.node_tree.links.new(t.outputs['Fac'],q.inputs['Height']);m.node_tree.links.new(q.outputs[0],p.inputs['Normal'])
 return m
dark=mat('Graphite | oxide pitting',(.082,.098,.105),.72,.49)
steel=mat('Ceramic-steel | pale blasted facing',(.48,.47,.42),.55,.4)
brass=mat('Honey bronze | load collars',(.49,.22,.066),.78,.36)
black=mat('Braided dark tensile core',(.042,.046,.053),.33,.55)
foil=mat('Opaline foil | translucent holographic film',(.41,.23,.32),.35,.29)
n=foil.node_tree.nodes;p=n.get('Principled BSDF');g=n.new('ShaderNodeLayerWeight');c=n.new('ShaderNodeValToRGB')
e=c.color_ramp.elements;e.remove(e[1]);e[0].color=(.5,.35,.19,1)
for k,col in [(.22,(.67,.43,.18,1)),(.46,(.47,.24,.5,1)),(.72,(.24,.41,.51,1)),(1,(.78,.61,.38,1))]: e.new(k).color=col
tex=n.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=4.6;tex.inputs['Detail'].default_value=4
blend=n.new('ShaderNodeMixRGB');blend.inputs[0].default_value=.73
foil.node_tree.links.new(g.outputs['Facing'],blend.inputs[1]);foil.node_tree.links.new(tex.outputs['Fac'],blend.inputs[2]);foil.node_tree.links.new(blend.outputs[0],c.inputs[0]);foil.node_tree.links.new(c.outputs[0],p.inputs['Base Color']);p.inputs['Alpha'].default_value=.67;p.inputs['Coat Weight'].default_value=.25;p.inputs['Thin Film Thickness'].default_value=265; p.inputs['Roughness'].default_value=.38
def use(o,name,m):
 o.name=name;o.data.materials.append(m);return o
def box(name,loc,sz,m,bev=.025,rz=0):
 b.ops.mesh.primitive_cube_add(size=1,location=loc);o=use(b.context.object,name,m);o.scale=sz;b.ops.object.transform_apply(location=False,rotation=False,scale=True);o.rotation_euler.z=rz
 if bev:
  mod=o.modifiers.new('Forged radii','BEVEL');mod.width=bev;mod.segments=2;o.modifiers.new('Weighted facing normals','WEIGHTED_NORMAL')
 return o
def path(name,pts,r,m):
 d=b.data.curves.new(name,'CURVE');d.dimensions='3D';d.bevel_depth=r;d.bevel_resolution=2
 s=d.splines.new('POLY');s.points.add(len(pts)-1)
 for q,x in zip(s.points,pts):q.co=(*x,1)
 o=b.data.objects.new(name,d);b.context.collection.objects.link(o);d.materials.append(m);return o
def mesh(name,vs,fs,m):
 d=b.data.meshes.new(name);d.from_pydata(vs,[],fs);d.update();o=b.data.objects.new(name,d);b.context.collection.objects.link(o);d.materials.append(m);return o
def pix(x,y,z=0):return ((x-380)/100,(246-y)/100,z)
def torc(name,cx,cy,r,a0,a1,z,w,h,m):
 v=[];f=[];count=max(3,int((a1-a0)*25))
 for i in range(count+1):
  a=a0+(a1-a0)*i/count
  for dr,dz in [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]:v.append((cx+(r+dr)*cos(a),cy+(r+dr)*sin(a),z+dz))
 for i in range(count):
  for j in range(4):
   k=(j+1)%4;f.append((4*i+j,4*i+k,4*i+4+k,4*i+4+j))
 f.extend([(3,2,1,0),tuple(range(count*4,count*4+4))])
 o=mesh(name,v,f,m);m=o.modifiers.new('Machined edge breaks','BEVEL');m.width=.008;m.segments=2;o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
for label,c,r,angles in [('Main reel',(1.49,.02),1.00,[(pi/2+.13,3*pi/2-.13),(3*pi/2+.13,5*pi/2-.13)]),('Aux reel',(-.62,-.85),.56,[(-pi/2+.32,3*pi/2-.32)])]:
 for ia,(a0,a1) in enumerate(angles):
  torc(label+' | hollow-section structural arc',*c,r,a0,a1,.02,.235,.225,dark)
  for j in range(round((a1-a0)*3)):
   count=round((a1-a0)*3);d=(a1-a0)/count;aa=a0+j*d
   torc(label+' | individually seated wear shoe',*c,r,aa+.014,aa+d-.014,.145,.165,.043,steel)
   for a in [aa+.045,aa+d-.045]:
    for rr in [r-.071,r+.071]:
     x,y=c[0]+rr*cos(a),c[1]+rr*sin(a)
     b.ops.mesh.primitive_cylinder_add(vertices=8,radius=.012,depth=.012,location=(x,y,.173));use(b.context.object,label+' | shoe fastener',dark)
  for a in [a0+.025,a1-.025,(a0+a1)/2]:
   box(label+' | bronze collar',(c[0]+r*cos(a),c[1]+r*sin(a),.042),(.282,.115,.29),brass,.022,a)
# Separate structural spans leave the main aperture physically open.
for label,x0,x1 in [('Inbound',-3.03,.48),('Sheared fork',2.46,4.13)]:
 for yy in [-.12,.12]:
  for zz in [-.09,.105]: path(label+' | longitudinal flange',[(x0,yy,zz),(x1,yy,zz)],.028,steel)
 cnt=round((x1-x0)/.24)
 for i in range(cnt):
  l=x0+(x1-x0)*i/cnt;r=x0+(x1-x0)*(i+1)/cnt
  path(label+' | bay diagonal',[(l,-.12,.10),(r,.12,.10)],.016,dark)
  path(label+' | reverse bay brace',[(l,.12,-.09),(r,-.12,-.09)],.019,dark)
  for y in [-.12,.12]:path(label+' | web tie',[(l,y,-.09),(l,y,.105)],.014,dark)
 for x in [x0+.08,x1-.12]:box(label+' | flange collar',(x,0,0),(.15,.33,.29),brass)
box('Split-reel | central block',(0,0,0),(.74,.52,.42),dark)
box('Root | removable ceramic hatch',(0,0,.24),(.43,.29,.06),steel)
for zy in [-.065,.13]:
 for yy in [-.08,.08]:
  path('Cracked branch | pulled copper and steel',[(4.09,yy,zy),(4.24,yy*1.5,zy+.02),(rng.uniform(4.39,4.59),yy*2+rng.uniform(-.12,.12),zy+rng.uniform(-.12,.12))],.019,brass if zy<0 else steel)
# Replace the four loose endpoint strands with two torn closed tube walls.
for k,o in enumerate(list(b.data.objects)):
 if o.name.startswith('Cracked branch | pulled'): b.data.objects.remove(o,do_unlink=True)
for side in (-1,1):
 N=32; vv=[]; faces=[]
 for ring in range(4):
  for i in range(N):
   a=2*pi*i/N; end=ring in (1,2); inner=ring>=2
   x=(4.32+.124*sin(3*a+.8*side)+.052*cos(7*a)+.025*sin(13*a)) if end else 3.97
   y=side*(.12+(.11 if end else 0)) + (.104 if not inner else .075)*cos(a)*(1+.10*sin(5*a) if end else 1)
   z=(.032+(.04 if end else 0))+(.109 if not inner else .079)*sin(a)*(1+.13*cos(4*a) if end else 1)
   vv.append((x,y,z))
 for ring in range(4):
  for i in range(N):
   r=(ring+1)%4;j=(i+1)%N
   faces.append((ring*N+i,ring*N+j,r*N+j,r*N+i))
 o=mesh('Sheared fork | closed hollow tube wall '+str(side),vv,faces,dark)
 o.data.materials.append(steel)
 for i,p in enumerate(o.data.polygons):
  p.material_index=int(N<=i<2*N)
 for i in range(2):
  yy=side*(.15+.031*i)
  path('Sheared fork | captured copper braid',[(3.93,yy,.03),(4.11,yy,.03),(4.35,yy*1.3,-.07+.06*i),(4.49,yy*1.45,-.08+.12*i)],.011,brass)

pts=[pix(74,234,.14),pix(385,53,.26),pix(357,208,.17)]
for i,(s,t) in enumerate([(pts[1],pts[2]),(pts[1],pix(510,148,.17)),(pts[2],pix(428,207,.17)),(pix(212,268,.05),pix(268,291,.08)),(pix(374,346,.06),pix(452,307,.14))]):
 if i==0:
  path('Foil upper strut', [s,t],.035,steel)
  for u in [s,t]:box('Pylon | foil restraint',u,(.14,.15,.12),brass)
 else:path('Tension cable | independent', [s,tuple((a+b)/2-.018*(j==2) for j,(a,b) in enumerate(zip(s,t))),t],.009,black)
def pv(u,v):
 a,k,c=pts;w=1-u-v
 x=w*a[0]+u*k[0]+v*c[0];y=w*a[1]+u*k[1]+v*c[1]
 h=4*u*w;k2=4*v*w
 y-=.17*h+.05*k2
 x-=.08*k2
 z=w*a[2]+u*k[2]+v*c[2]+.029*sin(u*17+v*9+sin(v*20))*sin(pi*(u+v))+.006*sin(u*43-v*28)
 return (x,y,z)
def hole(p):
 x,y,_=p
 for xo,yo,rx,ry in [(*pix(311,106)[:2],.175,.102),(*pix(264,178)[:2],.088,.076)]:
  dx=x-xo;dy=y-yo
  if ((dx*.86+dy*.51)/rx)**2+((dy*.86-dx*.51)/ry)**2<1:return True
 return False
for x in [-2.6,-.55,3.02,3.88]:
 for j in range(3):
  path('Field repair | annealed strap',[(x+j*.018-.04,-.16,.103),(x+j*.018+.03,-.13,.15),(x+j*.018+.10,.11,.15),(x+j*.018+.08,.16,-.08),(x+j*.018-.025,-.12,-.13)],.012,steel)
for sidewall in [-1,1]:
 for j in range(3):
  box('Central case | perimeter bolt lug',(-.24+j*.20,.28*sidewall,.04),(.09,.066,.13),brass,.01)
N=72;vs=[];ix={};fs=[]
for i in range(N+1):
 for j in range(N-i+1):ix[i,j]=len(vs);vs.append(pv(i/N,j/N))
for i in range(N):
 for j in range(N-i):
  cand=[((i,j),(i+1,j),(i,j+1))]
  if i+j+2<=N:cand.append(((i+1,j),(i+1,j+1),(i,j+1)))
  for t in cand:
   f=tuple(ix[a] for a in t)
   if not hole(tuple(sum(vs[k][s] for k in f)/3 for s in range(3))):fs.append(f)
o=mesh('Sail | perforated warped film',vs,fs,foil)
for p in o.data.polygons:p.use_smooth=True
for k,P in enumerate([[(i/72,0) for i in range(73)],[(i/72,1-i/72) for i in range(73)],[(0,i/72) for i in range(73)]]):path('Foil bead / reinforced selvage '+str(k),[pv(*uv) for uv in P],.009,brass)
for n,x in [('MATE_INBOUND',pix(74,243)),('MATE_CENTRAL',pix(380,245)),('DAMAGE_FORK_NOT_A_SOCKET',pix(819,244))]:
 o=b.data.objects.new(n,None);o.location=x;o.empty_display_size=.10;b.context.collection.objects.link(o)
s=b.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.samples=22;s.cycles.use_denoising=False;s.render.resolution_percentage=100;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='AgX'
s.world=b.data.worlds.new('Neutral indirect');s.world.use_nodes=True;s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.33,.40,.51,1)
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
for n,pos,power,col,sz in [('Gold broadside',(-3,4,6),975,(1,.83,.67),5),('Blue inspection',(4,-3,4),725,(.69,.83,1),4),('Backlight',(0,2,-3),700,(.88,.72,1),3)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.name=n;o.data.energy=power;o.data.color=col;o.data.shape='DISK';o.data.size=sz;aim(o,(0,0,0))
def cam(name,loc,target,scale):
 b.ops.object.camera_add(location=loc);o=b.context.object;o.name=name;o.data.type='ORTHO';o.data.ortho_scale=scale;aim(o,target);return o
top=cam('Nadir | aligned to 900px concept',(.7,.21,12),(.7,.21,0),9)
side=cam('Inspection | front three-quarter',(5,-8,6),(.65,.2,0),9)
s.camera=top;s.render.resolution_x=1350;s.render.resolution_y=675;s.render.filepath=os.path.abspath('nadir.png')
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('split-reel-torn-tube.blend'),compress=True)
b.ops.render.render(write_still=True)
s.camera=side;s.render.resolution_x=1200;s.render.resolution_y=800;s.render.filepath=os.path.abspath('three-quarter.png')
b.ops.render.render(write_still=True)

