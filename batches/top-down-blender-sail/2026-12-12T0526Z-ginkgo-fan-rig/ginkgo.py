"""Articulated study, Blender 4.3.2. Run: blender -b -t 8 -P ginkgo.py -- /path/wreckfold-aurora.blend"""
import bpy, math as M, sys
from mathutils import Vector
from pathlib import Path
out=Path.cwd();bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
asset=sys.argv[sys.argv.index('--')+1]
want=['Aurora | West fan','Aurora | Crown fan','Aurora | East fan']
with bpy.data.libraries.load(asset, link=False) as (inputs,outputs):
    assert set(want)<=set(inputs.materials)
    outputs.materials=want
warm,pink,cool=outputs.materials
def material(name,col,metal,rough):
    m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True
    p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*col,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
    return m
dark=material('Carbon anodised support',(.106,.155,.213),.8,.31)
champ=material('Warm keyed bronze',(.40,.245,.10),.76,.33)
cer=material('Ceramic thermal bushing',(.51,.60,.57),.36,.43)
def group(n):
    c=bpy.data.collections.new(n);sc.collection.children.link(c);return c
fixed=group('01 • Fixed mast and drum')
links=group('02 • Articulated ribs and keyed struts')
cloth=group('03 • Six independently reefing films')
rig=group('04 • Deployment controls and pins')
stage=group('05 • Cameras and lights')
def rehome(o,c):
    for a in list(o.users_collection):a.objects.unlink(o)
    c.objects.link(o)
def empty(name,c,parent=None):
    o=bpy.data.objects.new(name,None);c.objects.link(o);o.parent=parent;o.empty_display_size=.21;return o
def tube(name,paths,r,mat,c,parent=None):
    v=bpy.data.curves.new(name,'CURVE');v.dimensions='3D';v.bevel_depth=r;v.bevel_resolution=2;v.use_fill_caps=True
    for a in paths:
        sp=v.splines.new('POLY');sp.points.add(len(a)-1)
        for point,p in zip(sp.points,a):point.co=(*p,1)
    o=bpy.data.objects.new(name,v);c.objects.link(o);o.parent=parent;v.materials.append(mat);return o
def cyl(n,r,d,pos,mat,c,parent=None,axis=(0,0,1)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=r,depth=d)
    o=bpy.context.object;o.name=n;rehome(o,c);o.parent=parent;o.location=pos
    o.rotation_euler=Vector(axis).to_track_quat('Z','Y').to_euler();o.data.materials.append(mat)
    b=o.modifiers.new('Beveled hardware','BEVEL');b.width=.017;b.segments=2
    return o
def ring(n,r,w,pos,mat,c,parent=None):
    v=[(pos[0]+r*M.cos(t*M.tau/40),pos[1]+r*M.sin(t*M.tau/40),pos[2]) for t in range(41)]
    return tube(n,[v],w,mat,c,parent)
def drive(entity,target,idx,expr):
    f=entity.driver_add(target,idx) if idx is not None else entity.driver_add(target)
    d=f.driver;d.expression=expr
    var=d.variables.new();var.name='u';var.targets[0].id=control;var.targets[0].data_path='["spread"]'
    return d
control=empty('SAIL_CTRL • spread and trim',rig)
control['spread']=.0;control.id_properties_ui('spread').update(min=0,max=1,soft_min=0,soft_max=1,description='Index drive opens the seven radial ribs; cloth folds pay out between them.')
control['trim_deg']=0.;control.id_properties_ui('trim_deg').update(min=-28,max=28,soft_min=-24,soft_max=24,description='Turns the entire panel/rib cage around its chord axis.')
trim=empty('Trim cradle • X hinge',rig,control)
d=trim.driver_add('rotation_euler',0).driver;d.expression='v*0.0174532925199433';q=d.variables.new();q.name='v';q.targets[0].id=control;q.targets[0].data_path='["trim_deg"]'
cyl('Stationary drive boss',.56,.16,(0,0,-.2),dark,fixed)
ring('Nonmoving bronze bearing race',.67,.045,(0,0,-.12),champ,fixed)
cyl('Indexer drum',.36,.25,(0,0,.025),dark,links,trim)
cyl('Upper round ceramic cap',.276,.09,(0,0,.21),cer,links,trim)
ring('Spiral cam witness',.45,.048,(0,0,.09),champ,links,trim)
for i in range(9):
    a=i*M.tau/9
    cyl('Static mounting bolt %02d'%i,.031,.032,(.61*M.cos(a),.61*M.sin(a),-.06),cer,fixed)
tube('Fixed two-stage power spine',[[(-1.45,-.08,-.17),(-.37,-.08,-.17)],[(-1.45,.08,-.17),(-.37,.08,-.17)]],.062,dark,fixed)
cyl('Roll-trim actuator case',.14,.65,(-.64,.0,.0),champ,fixed,axis=(1,0,0))
angles=[-1.22,-.81,-.41,0,.41,.81,1.22]
length=[4.85,5.80,6.57,7.12,6.87,6.15,5.13]
ribs=[]
for i,ang in enumerate(angles):
    ro=empty('Rib %02d • radial indexing pivot'%i,links,trim);ribs.append(ro)
    drive(ro,'rotation_euler',2,'u*%s+(1-u)*%s'%(ang,ang*.095))
    L=length[i]
    tube('Rib %02d primary spar'%i,[[(.18,0,.025),(L*.54,0,.052),(L,0,.02)]],.035,dark,links,ro)
    tube('Rib %02d thin seam tether'%i,[[(.46,0,.027),(L,0,.026)]],.011,champ,links,ro)
    cyl('Rib %02d traveling cam roller'%i,.066,.057,(.42,0,.05),champ,links,ro)
    cyl('Rib %02d tip ferrule'%i,.065,.12,(L-.02,0,.025),champ,links,ro,axis=(1,0,0))
    for t in (.1,.5,1):
        a=empty('PIN_%02d_%d'%(i,t*100),rig,ro);a.location=(max(.4,t*L),0,.024+M.sin(M.pi*t)*.027)
def position(i,u,v,s):
    theta=(angles[i]*(1-v)+angles[i+1]*v)*(.095+.905*s)
    edge=(length[i]*(1-v)+length[i+1]*v)+M.sin(M.pi*v)*(.31 if i in [1,3,4] else .16)
    r=.46 + (edge-.46)*u
    # Small tension folds between spars; edge pins remain in the rib plane.
    z=.024+M.sin(M.pi*u)*.027
    z+=M.sin(M.pi*v)*(.14-.075*s)*M.sin(u*18+v*8+i)
    z+=M.sin(M.pi*v)*(.032+.036*s)*M.sin(u*56+v*28+i*.6)
    return (r*M.cos(theta),r*M.sin(theta),z)
for i in range(6):
    U=36;V=14
    uv=[(j/U,k/V) for j in range(U+1) for k in range(V+1)]
    faces=[]
    for j in range(U):
        for k in range(V):
            u=(j+.5)/U;v=(k+.5)/V
            tear=(i in [1,4] and ((u-.71)/.077)**2+((v-.56)/.25)**2<1) or (i==5 and u>.86 and .53<v<.73)
            if tear:continue
            a=j*(V+1)+k;b=a+V+1
            faces.extend(((a,b,b+1),(a,b+1,a+1)))
    geom=bpy.data.meshes.new('Fold film %02d'%i);geom.from_pydata([position(i,u,v,0) for u,v in uv],[],faces);geom.update()
    o=bpy.data.objects.new('Film panel %02d'%i,geom);cloth.objects.link(o);o.parent=trim
    o.data.materials.append((warm,pink,pink,cool,cool,warm)[i])
    for p in geom.polygons:p.use_smooth=True
    o.shape_key_add(name='Folded')
    # Seventeen closely spaced hinge witness positions limit foil/rig chord error.
    for pose in range(1,17):
        key=o.shape_key_add(name='Payout %02d of 16'%pose)
        for k,(u,v) in enumerate(uv):
            key.data[k].co=position(i,u,v,pose/16)
        drive(key,'value',None,'max(0,1-abs(16*u-%d))'%pose)
    m=o.modifiers.new('Thin alpha membrane','SOLIDIFY');m.thickness=.0022
def camera(n,p,look,size):
    bpy.ops.object.camera_add(location=p);o=bpy.context.object;o.name=n;rehome(o,stage)
    o.rotation_euler=(Vector(look)-o.location).to_track_quat('-Z','Y').to_euler()
    o.data.type='ORTHO';o.data.ortho_scale=size;return o
top=camera('Plan witness',(3.3,0,20),(3.3,0,0),13.25)
ob=camera('Working 3D view',(10,-11,10),(2.7,0,0),14.2)
def light(n,p,watts,size,col):
    bpy.ops.object.light_add(type='AREA',location=p);o=bpy.context.object;o.name=n;rehome(o,stage)
    o.rotation_euler=(Vector((3,0,0))-o.location).to_track_quat('-Z','Y').to_euler()
    o.data.energy=watts;o.data.shape='DISK';o.data.size=size;o.data.color=col
light('Soft side key',(-1,-4,8),1450,6,(1,.83,.7))
light('Cool rim patches',(5,5,5),1550,3,(.64,.82,1))
light('Diffuse sky fill',(1,2,7),680,9,(.9,.94,1))
sc.world=bpy.data.worlds.new('Neutral blue void');sc.world.use_nodes=True
sc.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.44
sc.render.engine='CYCLES';sc.cycles.samples=28;sc.cycles.use_denoising=False
sc.render.resolution_x=1200;sc.render.resolution_y=920;sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA'
sc.frame_end=160
for frame,spread,deg,n in [(1,0,0,'Stowed'),(46,.5,0,'Reefed'),(96,1,0,'Deployed'),(136,1,27,'Trim +27°'),(160,1,-14,'Trim −14°')]:
    sc.timeline_markers.new(n,frame=frame)
    control['spread']=float(spread);control['trim_deg']=float(deg)
    control.keyframe_insert('["spread"]',frame=frame);control.keyframe_insert('["trim_deg"]',frame=frame)
sc.camera=ob;sc.frame_set(136)
sc['method']='Rigid indexed hinge and animated film shape keys. No mass/cloth dynamics in Blender rig.'
bpy.ops.wm.save_as_mainfile(filepath=str(out/'ginkgo-fan.blend'),compress=True)
for frame,cam,name in [(1,top,'stowed'),(46,top,'reefed'),(96,top,'deployed'),(136,ob,'trimmed')]:
    sc.camera=cam;sc.frame_set(frame);sc.render.filepath=str(out/(name+'.png'));bpy.ops.render.render(write_still=True)
