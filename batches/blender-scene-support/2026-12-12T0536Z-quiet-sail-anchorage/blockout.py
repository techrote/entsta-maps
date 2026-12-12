"""Composition blockout, not a final environment.
blender -b -t 8 -P blockout.py -- wreckfold-veil.blend tension-boom.blend
"""
import bpy,math,sys
from mathutils import Vector
from pathlib import Path
D=Path.cwd();bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
A,B=sys.argv[sys.argv.index('--')+1:][:2]
def group(name):
    g=bpy.data.collections.new(name);S.collection.children.link(g);return g
stage=group('00 | Study cameras and lights')
parts=group('10 | Preliminary orbital bodies')
sky=group('20 | Scenic limb only')
void=group('90 | Nonrendering route and aim')
def inst(path,name,patterns,loc,angles,scale=1):
    with bpy.data.libraries.load(path,link=False) as (f,t):
        selected=[n for n in f.collections if any(n.startswith(x) for x in patterns)]
        if not selected:raise Exception('donor collections not found')
        t.collections=selected
    root=bpy.data.collections.new(name+' asset')
    for c in t.collections:root.children.link(c)
    o=bpy.data.objects.new(name,None);parts.objects.link(o);o.instance_type='COLLECTION';o.instance_collection=root
    o.location=loc;o.rotation_euler=tuple(math.radians(x) for x in angles);o.scale=(scale,)*3
    print('ASSET',name,len(root.all_objects),'collections',[c.name for c in t.collections],flush=True)
    return o
hero=inst(A,'01 • Dominant sail',('01','02','03','04'),(-7.5,3.1,.5),(14,-12,-17),.85)
boom=inst(B,'02 • Opposing service boom',('02','03','04'),(9.8,-3.7,-.25),(0,9,52),1.08)
def mat(name,c,metal,r):
    a=bpy.data.materials.new(name);a.use_nodes=True;p=a.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=r
    return a
m=mat('Witness shell • teal enamel',(.08,.143,.17),.55,.4)
n=mat('Witness flanges • warm brass',(.39,.20,.085),.7,.3)
p=mat('Distant limb • cold muted',(.069,.12,.17),0,.92)
def move(o,c):
    for x in list(o.users_collection):x.objects.unlink(o)
    c.objects.link(o)
def cylinder(name,loc,r,d,ma):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=r,depth=d,location=loc)
    o=bpy.context.object;move(o,parts);o.name=name;o.data.materials.append(ma)
    b=o.modifiers.new('Blockout edge','BEVEL');b.width=.07;b.segments=2
def ring(name,loc,R,r,ma):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=48,minor_segments=8,location=loc)
    o=bpy.context.object;move(o,parts);o.name=name;o.data.materials.append(ma)
cylinder('03 • Holdfast mass, deliberately simple',(7.7,-4.6,-.22),1.32,.55,m)
for d in (-.34,0,.34):ring('Uncoupled keep ring',(7.7,-4.6,d),1.13,.068,n)
for i,loc in enumerate([(6.2,-4.9,.17),(-3.7,3.3,.2),(12.9,-3.25,-.1)]):
    cylinder('Spare coupling %d'%i,loc,.33,.28,n)
bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=32,radius=23,location=(20.5,-21.8,-27))
planet=bpy.context.object;move(planet,sky);planet.name='Not a structure • optional deep planet limb';planet.data.materials.append(p)
for f in planet.data.polygons:f.use_smooth=True
for name,loc in [('Entry',(-16,-2.7,0)),('Mid-gate',(.8,0,0)),('Exit',(16,2.7,0))]:
    a=bpy.data.objects.new(name,None);void.objects.link(a);a.empty_display_type='PLAIN_AXES';a.empty_display_size=.5;a.location=loc
def cam(name,loc,look,size):
    bpy.ops.object.camera_add(location=loc);o=bpy.context.object;move(o,stage);o.name=name
    o.rotation_euler=(Vector(look)-o.location).to_track_quat('-Z','Y').to_euler()
    o.data.type='ORTHO';o.data.ortho_scale=size;return o
top=cam('A • plan, corridor witness',(0,0,45),(0,0,0),35)
ob=cam('B • quiet approach oblique',(4,-16,35),(0,0,0),31)
def light(name,loc,look,power,size,color):
    bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;move(o,stage);o.name=name
    o.rotation_euler=(Vector(look)-o.location).to_track_quat('-Z','Y').to_euler();o.data.energy=power;o.data.size=size;o.data.color=color
light('Broad soft warm key',(-7,-5,13),(-3,2,0),2900,11,(1,.87,.70))
light('Reserved violet-blue rim',(3,8,9),(-5,3,0),1800,7,(.66,.76,1))
light('Small warm holdfast key',(9,-4,8),(8,-4,0),620,5,(1,.79,.55))
w=bpy.data.worlds.new('Low cold fill');w.use_nodes=True
w.node_tree.nodes['Background'].inputs['Color'].default_value=(.25,.32,.42,1)
w.node_tree.nodes['Background'].inputs['Strength'].default_value=.45;S.world=w
S.render.resolution_x=1160;S.render.resolution_y=660;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
S.render.engine='CYCLES';S.cycles.samples=20;S.cycles.use_denoising=False;S.cycles.transparent_max_bounces=16
S.camera=ob;S['stage']='Support only: authored composition blockout, not shipped scene or geometry admission.'
bpy.ops.wm.save_as_mainfile(filepath=str(D/'anchorage-blockout.blend'),compress=True)
for cam,name,scenic in ((top,'plan',False),(ob,'approach',True)):
    planet.hide_render=not scenic;S.camera=cam;S.render.filepath=str(D/(name+'.png'))
    bpy.ops.render.render(write_still=True)
