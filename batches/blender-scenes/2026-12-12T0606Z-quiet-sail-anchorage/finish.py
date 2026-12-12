import bpy as b, math
from mathutils import Vector
from pathlib import Path
S=b.context.scene
def coll(n):
 c=b.data.collections.new(n);S.collection.children.link(c);return c
def move(o,c):
 for q in list(o.users_collection):q.objects.unlink(o)
 c.objects.link(o)
def mat(n,c,m,r):
 a=b.data.materials.new(n);a.use_nodes=True;t=a.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=m;p.inputs['Roughness'].default_value=r
 g=t.nodes.new('ShaderNodeTexNoise');g.inputs['Scale'].default_value=22;g.inputs['Detail'].default_value=4
 q=t.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=.22;q.inputs['Distance'].default_value=.025
 t.links.new(g.outputs['Fac'],q.inputs['Height']);t.links.new(q.outputs['Normal'],p.inputs['Normal'])
 return a
dock=coll('11 | Holdfast deck and cradle')
rig=coll('12 | Bracing, rails and spare fittings')
foil=coll('13 | Sail asset instance, independently editable')
metal=mat('Gunmetal castings',(.034,.071,.1),.78,.4)
brass=mat('Tarnished bronze edge',(.32,.142,.04),.81,.34)
cer=mat('Cracked enamel insert',(.13,.34,.39),.42,.35)
flat=mat('Hatch stripe, pale ivory',(.63,.51,.29),.45,.41)
cyan=mat('Glowing alignment pearls',(.12,.31,.27),.1,.45)
pr=cyan.node_tree.nodes['Principled BSDF'];pr.inputs['Emission Color'].default_value=(.17,.68,.47,1);pr.inputs['Emission Strength'].default_value=1.35
def obj(name,col,ma,r=.025):
 o=b.context.object;o.name=name;move(o,col);o.data.materials.append(ma)
 if r:
  w=o.modifiers.new('Worn arris','BEVEL');w.width=r;w.segments=2;o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 return o
def cub(n,pos,d,ma,col=dock,z=0):
 b.ops.mesh.primitive_cube_add(size=1,location=pos);o=b.context.object;o.dimensions=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True);o.rotation_euler.z=z;return obj(n,col,ma)
def cyl(n,pos,r,d,ma,col=dock,v=48):
 b.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d,location=pos);return obj(n,col,ma,.013)
def tube(n,pts,r,ma,col=rig):
 cu=b.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=3
 p=cu.splines.new('POLY');p.points.add(len(pts)-1)
 for a,q in zip(p.points,pts):a.co=(*q,1)
 o=b.data.objects.new(n,cu);col.objects.link(o);cu.materials.append(ma);return o
def arcs(cx,cy,start,end,r,z):
 return [(cx+r*math.cos(t),cy+r*math.sin(t),z) for t in [start+(end-start)*k/55 for k in range(56)]]
c=(7.7,-4.6)
hero=next(o for o in S.objects if 'Dominant sail' in o.name);move(hero,foil)
for o in S.objects:
 if o.name.startswith(('Uncoupled keep ring','03 • Holdfast mass')):
  o.hide_render=True;o.hide_set(True)
cyl('Cast holdfast · eight-sided base',(*c,-.21),1.51,.63,metal,v=12)
cyl('Ratchet separator',(*c,.118),1.27,.13,brass)
cyl('Cradle · enamel well',(*c,.19),1.13,.09,cer)
cyl('Socket bed',(*c,.244),.71,.094,metal)
cyl('Primary conveyor key',(*c,.302),.34,.09,brass,v=8)
for i in range(3):
 a=i*math.tau/3+.2
 tube('Three-part capture jaw',arcs(*c,a,a+1.70,1.125,.326),.064,brass,dock)
 for k in range(4):
  t=a+.2+k*.32
  cyl('Fitted bronze rivet',(c[0]+1.26*math.cos(t),c[1]+1.26*math.sin(t),.262),.053,.06,flat,v=10)
 for k in range(3):
  t=a+.18+k*.16
  cub('Enamel witness insert',(c[0]+.90*math.cos(t),c[1]+.90*math.sin(t),.246),(.18,.055,.024),flat,dock,t)
for i in range(5):
 x=8.6+i*.73
 cub('Service catwalk bay',(x,-5.85,-.31),(.67,.91,.28),metal,rig)
 for dy in (-.32,.32):
  cub('Enamel brace',(x,-5.85+dy,-.14),(.48,.09,.044),cer,rig)
 for j in range(4):
  cub('Ribbed service deck',(x-.25+j*.15,-5.85,-.147),(.035,.51,.04),brass,rig)
 if i%2==0:cyl('Alignment pearl',(x,-6.28,.025),.046,.045,cyan,rig,v=20)
tube('Outer protection bar',[(8.35,-6.28,.03),(8.35,-6.28,.32),(12.1,-6.28,.32),(12.1,-6.28,-.05)],.041,brass)
for j in range(5):
 tube('Railing stanchion',[(8.45+j*.81,-6.28,-.04),(8.45+j*.81,-6.28,.32)],.028,metal)
for i in range(8):
 a=i*math.tau/8;x,y=c[0]+1.38*math.cos(a),c[1]+1.38*math.sin(a)
 cub('Underbody heat sink',(x,y,-.32),(.45,.19,.34),metal,dock,a)
tube('Shielded power umbilical',[(6.32,-4.9,-.05),(6.4,-5.36,.12),(6.63,-5.59,.05),(7.0,-5.62,-.12)],.056,brass)
for cx,cy,z in [(12.92,-3.25,-.1),(-3.7,3.3,.20)]:
 for zz in (-.135,.135):
  tube('Spare coupler retaining ring',arcs(cx,cy,0,math.tau,.31,z+zz),.042,metal)
 for j in range(5):
  a=j*math.tau/5
  cyl('Coupler flush screw',(cx+.23*math.cos(a),cy+.23*math.sin(a),z+.16),.037,.036,flat,rig,v=12)
stage=next(c for c in S.collection.children if c.name.startswith('00'))
planet=next(o for o in S.objects if 'optional deep planet' in o.name)
planet.location=(16.5,-29.2,-29.5)
def aim(o,pt):o.rotation_euler=(Vector(pt)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,pos,target,w,size,color):
 e=b.data.lights.new(n,'AREA');e.energy=w;e.size=size;e.color=color
 o=b.data.objects.new(n,e);stage.objects.link(o);o.location=pos;aim(o,target)
light('Narrow rim for thin foil',(-11,8,8),(-7,3,0),2050,5,(.83,.69,1))
light('Fine amber highlights on service parts',(11,-9,7),(8,-5,0),1450,5,(1,.74,.42))
top=b.data.objects.get('A • plan, corridor witness')
ob=b.data.objects.get('B • quiet approach oblique')
ob.location=(1,-13,33);aim(ob,(-.15,.3,0));ob.data.ortho_scale=28.8
b.context.view_layer.update()
q=ob.matrix_world.to_quaternion()
planet.location=Vector((-.15,.3,0))+q@Vector((18.8,-19.6,-26))
planet.scale=(.73,.73,.73)
p=planet.active_material.node_tree.nodes.get('Principled BSDF')
p.inputs['Emission Color'].default_value=(.031,.11,.16,1)
p.inputs['Emission Strength'].default_value=.27
alt=ob.copy();alt.data=ob.data.copy();stage.objects.link(alt);alt.name='C • inspection from opposing elevation';alt.location=(-8,-17,13);aim(alt,(0,0,0));alt.data.ortho_scale=31.7
S.camera=ob;S['stage']='Composed sail anchorage art; positions and projections only, no game collision.'
S.cycles.samples=38; S.cycles.use_denoising=False;S.render.resolution_x=1160;S.render.resolution_y=700
b.context.preferences.filepaths.save_version=0
planet.hide_render=False
b.ops.wm.save_as_mainfile(filepath=str(Path('quiet-sail-anchorage.blend').resolve()),compress=True)
for cam,name,scenic in ((top,'plan-alpha',False),(ob,'approach',True),(alt,'alternate-alpha',False)):
 planet.hide_render=not scenic;S.camera=cam;S.render.filepath=str(Path(name+'.png').resolve());b.ops.render.render(write_still=True)
