"""Blender 4.3.2: blender -b -t 8 -P wreckfold.py
Model only the detached tension boom; no image textures.
Coordinates first authored in reference plate pixels (100 px per scene metre).
"""
import math as m, random
from pathlib import Path
import bpy
from mathutils import Vector
from mathutils.noise import noise_vector
out=Path.cwd()
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
def group(name):
    g=bpy.data.collections.new(name);scene.collection.children.link(g);return g
foil=group('01 • reserved')
frame=group('02 • Twin-chord tension spar')
rig=group('03 • Stitching and rigging')
hub=group('04 • End eyes and mating witnesses')
studio=group('05 • Cameras and lighting')
def rehome(o,g):
    for a in list(o.users_collection):a.objects.unlink(o)
    g.objects.link(o)
def xyz(x,y,z=0):return ((x-1400)/100,(270-y)/100,z)
def mat(name,c,metal,rough):
    q=bpy.data.materials.new(name);q.diffuse_color=(*c,1);q.use_nodes=True
    p=q.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*c,1)
    p.inputs['Metallic'].default_value=metal
    p.inputs['Roughness'].default_value=rough
    return q,p
spar,_=mat('Blackened titanium • square-lattice spars',(.105,.139,.153),.79,.34)
brass,_=mat('Heat-stained anodized bronze',(.38,.23,.101),.75,.4)
cable,_=mat('Gunmetal tension wire',(.144,.124,.114),.89,.27)
ceramic,_=mat('Pale isolators',(.58,.55,.46),.29,.42)
def rodset(name,paths,r,matl,g):
    q=bpy.data.curves.new(name,'CURVE');q.dimensions='3D';q.bevel_resolution=2;q.bevel_depth=r
    q.use_fill_caps=True
    for verts in paths:
        sp=q.splines.new('POLY');sp.points.add(len(verts)-1)
        for p,v in zip(sp.points,verts):p.co=(*v,1)
    o=bpy.data.objects.new(name,q);g.objects.link(o);q.materials.append(matl);return o
def ring(name,pos,r,w,depth,sides,matl):
    vs=[(pos[0]+(r+w*d)*m.cos(2*m.pi*i/sides),pos[1]+(r+w*d)*m.sin(2*m.pi*i/sides),pos[2]+dep*depth) for dep in (-.5,.5) for d in (0,1) for i in range(sides)]
    faces=[]
    for i in range(sides):
        j=(i+1)%sides;s=sides
        faces.extend(((i,j,s+j,s+i),(2*s+i,3*s+i,3*s+j,2*s+j),(i,2*s+i,2*s+j,j),(s+i,s+j,3*s+j,3*s+i)))
    me=bpy.data.meshes.new(name);me.from_pydata(vs,[],faces);me.update()
    o=bpy.data.objects.new(name,me);hub.objects.link(o);o.data.materials.append(matl)
    b=o.modifiers.new('Soft machined edges','BEVEL');b.width=.012;b.segments=2
    return o
root=Vector(xyz(1181,399,.0))
tip=Vector(xyz(1634,146,.22))
u=tip-root;n=Vector((-u.y,u.x,0)).normalized();h=Vector((0,0,1))
rows=[[root+u*t+n*(side*(.082-.04*t))+h*z for t in [j/22 for j in range(23)]] for side,z in ((1,.085),(-1,.085),(1,-.07),(-1,-.07))]
rodset('Continuous titanium chords',rows,.020,spar,frame)
diag=[(rows[a][j],rows[b][j+1]) if j%2 else (rows[b][j],rows[a][j+1]) for j in range(22) for a,b in ((0,1),(0,2),(1,3),(2,3))]
diag.extend([(rows[0][j],rows[1][j]) for j in range(0,23,2)])
rodset('Open diagonal lattice and support ribs',diag,.013,spar,frame)
rodset('Six bronze tension bands',[[rows[k][j] for k in (0,1,3,2,0)] for j in (0,2,6,11,17,21)],.04,brass,frame)
ring('Distal tapered eye',tip+h*.16,.094,.032,.07,32,brass)
ring('Root guide',root+h*.13,.07,.028,.06,24,brass)
knots=[Vector(xyz(x,y,z)) for x,y,z in ((1216,401,.01),(1503,375,.02),(1557,284,.15),(1592,215,.16),(1634,146,.37))]
def wire(a,b,sag):
    return [a.lerp(b,j/24)-h*(4*sag*(j/24)*(1-j/24)) for j in range(25)]
paths=[wire(knots[a],knots[b],s) for a,b,s in ((0,1,.05),(1,2,.024),(2,3,.008),(3,4,.008),(0,2,.09),(0,3,.05),(1,4,.023))]
rodset('Seven tension spans',paths,.0085,cable,rig)
rodset('Terminal short straps',[[root,knots[0]],[rows[0][16],knots[2]],[rows[1][19],knots[3]]],.016,spar,rig)
for j,k in enumerate(knots[:-1]):ring('Tie clamp '+str(j),k,.023,.016,.044,16,brass)
for name,p in [('MATE • root (1181,399)',root),('MATE • distal (1634,146)',tip),('MATE • outboard (1503,375)',knots[1])]:
    ob=bpy.data.objects.new(name,None);hub.objects.link(ob);ob.location=p;ob.empty_display_size=.12
def cam(name,p,t,scale):
    bpy.ops.object.camera_add(location=p);o=bpy.context.object;o.name=name;rehome(o,studio)
    o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
    o.data.type='ORTHO';o.data.ortho_scale=scale;return o
def light(name,p,t,power,size,color):
    bpy.ops.object.light_add(type='AREA',location=p);o=bpy.context.object;o.name=name;rehome(o,studio)
    o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
    o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.data.color=color
top=cam('Exact nadir',(0,0,14),(0,0,0),5.65)
rake=cam('Oblique tie and end eye',(4,-5,5),(0,0,0),5.85)
light('Warm key',(-3,-2,4),(0,0,0),510,4,(1,.875,.73))
light('Cool rim',(2,2,4),(0,0,0),730,3,(.58,.74,1))
world=bpy.data.worlds.new('Neutral vacuum fill');world.use_nodes=True
world.node_tree.nodes['Background'].inputs['Strength'].default_value=.34;scene.world=world
scene.render.engine='CYCLES';scene.cycles.samples=48;scene.cycles.use_denoising=False
scene.render.resolution_x=1200;scene.render.resolution_y=780;scene.render.image_settings.color_mode='RGBA';scene.render.film_transparent=True
scene.camera=top
bpy.ops.wm.save_as_mainfile(filepath=str(out/'tension-boom.blend'),compress=True)
for camera,name in [(top,'nadir'),(rake,'inspection')]:
    scene.camera=camera;scene.render.filepath=str(out/(name+'.png'));bpy.ops.render.render(write_still=True)
