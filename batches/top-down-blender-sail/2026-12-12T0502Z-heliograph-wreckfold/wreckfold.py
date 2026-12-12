"""Blender 4.3.2: blender -b -t 8 -P wreckfold.py
Model only the three-sail assembly from the Wreckfold plate; no image textures.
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
foil=group('01 • Three full-scale sail fans')
frame=group('02 • Three triangulated spars')
rig=group('03 • Stitching and rigging')
hub=group('04 • Central swivel and collar')
studio=group('05 • Cameras and lighting')
def rehome(o,g):
    for a in list(o.users_collection):a.objects.unlink(o)
    g.objects.link(o)
def xyz(x,y,z=0):return ((x-706)/100,(290-y)/100,z)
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
def shader(name,base,stops):
    matl,p=mat(name,base,.73,.37);n=matl.node_tree.nodes;l=matl.node_tree.links
    g=bpy.data.node_groups.new(name+' | foil coating','ShaderNodeTree')
    g.interface.new_socket(name='Tint',in_out='OUTPUT',socket_type='NodeSocketColor')
    g.interface.new_socket(name='Thickness',in_out='OUTPUT',socket_type='NodeSocketFloat')
    g.interface.new_socket(name='Roughness',in_out='OUTPUT',socket_type='NodeSocketFloat')
    gn=g.nodes; gl=g.links
    o=gn.new('NodeGroupOutput');o.location=(540,80)
    geom=gn.new('ShaderNodeTexCoord');geom.location=(-660,-60)
    wear=gn.new('ShaderNodeTexNoise');wear.location=(-470,-120);wear.inputs['Scale'].default_value=4.7
    wear.inputs['Detail'].default_value=3
    gl.new(geom.outputs['Object'],wear.inputs['Vector'])
    face=gn.new('ShaderNodeLayerWeight');face.location=(-660,230); face.inputs[0].default_value=.51
    ramp=gn.new('ShaderNodeValToRGB');ramp.location=(-445,240);ramp.color_ramp.interpolation='EASE'
    for i,(p0,c0) in enumerate(stops):
        e=ramp.color_ramp.elements[i] if i<2 else ramp.color_ramp.elements.new(p0)
        e.position=p0;e.color=(*c0,1)
    gl.new(face.outputs['Facing'],ramp.inputs[0])
    strength=gn.new('ShaderNodeMapRange');strength.location=(-250,-90);strength.label='Oxidised areas mute the colour shift'
    for s,v in [('From Min',.24),('From Max',.76),('To Min',.08),('To Max',.66)]:strength.inputs[s].default_value=v
    gl.new(wear.outputs['Fac'],strength.inputs['Value'])
    mix=gn.new('ShaderNodeMixRGB');mix.location=(260,235)
    mix.inputs[1].default_value=(*base,1)
    gl.new(strength.outputs[0],mix.inputs[0]);gl.new(ramp.outputs[0],mix.inputs[2]);gl.new(mix.outputs[0],o.inputs['Tint'])
    for y0,nm,lo,hi in [(-100,'Thickness',45,305),(-330,'Roughness',.29,.48)]:
        q=gn.new('ShaderNodeMapRange');q.location=(235,y0)
        q.inputs['To Min'].default_value=lo;q.inputs['To Max'].default_value=hi
        gl.new(wear.outputs['Fac'],q.inputs['Value']);gl.new(q.outputs[0],o.inputs[nm])
    gg=n.new('ShaderNodeGroup');gg.node_tree=g;gg.location=(-370,155)
    l.new(gg.outputs['Tint'],p.inputs['Base Color']);l.new(gg.outputs['Thickness'],p.inputs['Thin Film Thickness'])
    l.new(gg.outputs['Roughness'],p.inputs['Roughness']);p.inputs['Thin Film IOR'].default_value=1.38
    return matl
left=shader('Warm foil • champagne and pale lilac',(.46,.294,.117),[(0,(.57,.35,.13)),(.33,(.54,.35,.38)),(.68,(.50,.47,.26)),(1,(.23,.31,.54))])
middle=shader('Pink foil • copper-rose and lavender',(.43,.275,.29),[(0,(.48,.32,.36)),(.33,(.58,.29,.46)),(.68,(.32,.26,.51)),(1,(.28,.37,.50))])
right=shader('Green foil • pale jade and brass',(.39,.36,.19),[(0,(.51,.38,.19)),(.32,(.44,.29,.45)),(.69,(.20,.48,.38)),(1,(.195,.33,.49))])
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
for j in range(3):
    ring('Swivel race '+str(j),xyz(706,474,-.07+j*.10),.58+j*.16,.10,.12,48,(spar,brass,spar)[j])
bolts=[]
for i in range(16):
    a=i*m.tau/16
    bolts.append([Vector(xyz(706,474,.24))+Vector((.94*m.cos(a),.94*m.sin(a),z)) for z in (0,.07)])
rodset('Captive fasteners',bolts,.043,ceramic,hub)
masts=[((650,449),(42,215)),((694,446),(574,25)),((773,454),(1055,42))]
for i,(a,b) in enumerate(masts):
    s=Vector(xyz(*a,.03)); e=Vector(xyz(*b,.25)); u=e-s
    norm=Vector((-u.y,u.x,0)).normalized()
    zed=Vector((0,0,1)); nd=int(u.length/.245)
    points=[[s+u*(t/nd)+norm*(ss*(.109-.044*t/nd))+zed*h for t in range(nd+1)] for ss,h in ((1,.09),(-1,.09),(1,-.07),(-1,-.07))]
    rodset('Spar %s / chord' % i,points,.028,spar,frame)
    braces=[]; couplers=[]
    for t in range(nd):
        for j,k in ((0,1),(0,2),(1,3),(2,3)):
            braces.append((points[j][t],points[k][t+1]) if (t+j)%2 else (points[k][t],points[j][t+1]))
        if t%4==0:couplers.append(tuple(points[z][t] for z in (0,1,3,2,0)))
    rodset('Spar %s / cross braces' % i,braces,.016,spar,frame)
    rodset('Spar %s / bronze sleeves' % i,couplers,.041,brass,frame)
    for side,p0 in (('root',s),('tip',e)):
        ring('Spar %s / %s eye' % (i,side),p0+zed*.10,.12,.055,.075,20,brass)
    for t in range(3,nd-2,5):
        a0=points[0][t]+zed*.018;a1=points[1][t]+zed*.018
        rodset('Spar %s / lashing bar %s' % (i,t),[[a0,a1]],.021,ceramic,rig)
# Pinned large forms follow the reference's western, central and eastern fans.
forms=[
 ('West fan',[(44,216),(120,185),(259,112),(273,102),(302,133),(371,150),(428,183),(480,192),(529,233),(552,312),(620,398),(642,444),(526,408),(434,381),(370,372),(279,332),(225,329),(161,296),(105,326),(88,381),(69,418),(64,354),(78,303)],[(189,224,32,39,.38),(397,317,55,18,.36),(296,300,24,11,-.12),(508,253,22,31,.16)],(640,440),left),
 ('Crown fan',[(573,55),(624,39),(708,26),(767,9),(807,22),(875,23),(920,48),(923,78),(976,117),(940,140),(893,151),(853,176),(835,220),(800,263),(765,301),(747,385),(707,437),(682,425),(674,361),(650,287),(627,209),(605,150)],[(850,79,36,43,.2),(735,196,18,24,-.29),(814,217,23,60,-.62),(659,104,15,42,.15)],(701,437),middle),
 ('East fan',[(1050,58),(1093,69),(1134,86),(1214,102),(1247,112),(1314,126),(1378,159),(1329,156),(1285,157),(1245,150),(1217,158),(1255,197),(1222,195),(1196,187),(1207,225),(1171,206),(1153,241),(1153,287),(1131,302),(1128,345),(1090,315),(1055,345),(1014,334),(995,360),(932,394),(875,429),(788,465),(826,433),(881,369),(932,288),(990,183)],[(1045,208,31,22,-.45),(1113,271,23,36,-.40),(1182,171,32,15,.21),(986,300,16,27,-.3)],(801,463),right)]
def inside_poly(x,y,pts):
    hit=False
    for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1]):
        if (b>y)!=(d>y) and x < (c-a)*(y-b)/(d-b)+a:hit=not hit
    return hit
def sail(i,descr):
    name,pts,holes,root,material=descr
    rng=random.Random(4890+i)
    x0=min(x for x,y in pts)-4;y0=min(y for x,y in pts)-4
    xs=max(x for x,y in pts)+4;ys=max(y for x,y in pts)+4
    step=4
    nx=int((xs-x0)/step)+1;ny=int((ys-y0)/step)+1
    pos=[]; verts=[]
    def surface(x,y):
        dx=x-root[0];dy=y-root[1];r=m.hypot(dx,dy);theta=m.atan2(dy,dx)
        n=noise_vector(Vector((x*.038,y*.038,i*13.7)))[0]
        fall=min(r/125,1)
        billow=(.40*m.sin(r*.0052)+.135*m.sin(theta*28+r*.038)+.046*m.sin(theta*63+r*.081)+.076*n+.026*m.sin(theta*51+r*.145+n*4.2))*fall
        return xyz(x,y,.13+billow)
    def open_area(x,y):
        ridge=.055*m.sin(x*.21-y*.12)+.055*m.sin(y*.37+x*.15)
        if not inside_poly(x+1.5*m.sin(y*.4),y+1.7*m.sin(x*.37),pts):return True
        for cx,cy,rx,ry,a in holes:
            X=x-cx;Y=y-cy
            u=(m.cos(a)*X-m.sin(a)*Y)/rx;v=(m.sin(a)*X+m.cos(a)*Y)/ry
            if u*u+v*v < 1+ridge:return True
        return False
    for j in range(ny):
        for k in range(nx):
            x=x0+k*step+(.5 if j%2 else 0)*step+rng.uniform(-.95,.95);y=y0+j*step+rng.uniform(-.95,.95)
            pos.append((x,y));verts.append(surface(x,y))
    faces=[]
    for j in range(ny-1):
        for k in range(nx-1):
            a=j*nx+k;b=a+1;c=a+nx;d=c+1
            for ts in (((a,c,b),(c,d,b)) if j%2==0 else ((a,c,d),(a,d,b))):
                x=sum(pos[k][0] for k in ts)/3;y=sum(pos[k][1] for k in ts)/3
                if not open_area(x,y):faces.append(ts)
    used=sorted({k for t in faces for k in t}); index={k:n for n,k in enumerate(used)}
    q=bpy.data.meshes.new(name+' / perforated membrane');q.from_pydata([verts[k] for k in used],[],[tuple(index[k] for k in t) for t in faces]);q.update()
    o=bpy.data.objects.new(name,q);foil.objects.link(o);o.data.materials.append(material)
    for p in q.polygons:p.use_smooth=True
    so=o.modifiers.new('Two-sided folded foil','SOLIDIFY');so.thickness=.006;so.offset=0
    # Radial seam segments terminate wherever the film is absent.
    paths=[]
    for tx,ty in pts[1::3]:
        line=[]
        for k in range(96):
            t=(k+3)/100;x=root[0]*(1-t)+tx*t;y=root[1]*(1-t)+ty*t
            if open_area(x,y):
                if len(line)>1:paths.append(line)
                line=[];continue
            p0=Vector(surface(x,y));p0.z+=.012;line.append(p0)
        if len(line)>1:paths.append(line)
    rodset(name+' / interrupted stitch ribs',paths,.010,brass,rig)
    print('SAIL',name,len(used),len(faces),flush=True)
for i,descr in enumerate(forms):sail(i,descr)
rodset('Independent perimeter ties',[[xyz(42,215,.27),xyz(272,103,.53),xyz(575,25,.27)],[xyz(574,25,.27),xyz(767,10,.44),xyz(1055,42,.27)],[xyz(1055,42,.27),xyz(1378,159,.45)],[xyz(650,449,.1),xyz(680,534,.07),xyz(740,535,.07),xyz(773,454,.1)]],.016,cable,rig)
def cam(name,p,t,scale):
    bpy.ops.object.camera_add(location=p);o=bpy.context.object;o.name=name;rehome(o,studio)
    o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
    o.data.type='ORTHO';o.data.ortho_scale=scale;return o
def light(name,p,t,power,size,color):
    bpy.ops.object.light_add(type='AREA',location=p);o=bpy.context.object;o.name=name;rehome(o,studio)
    o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
    o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.data.color=color
top=cam('Nadir • full assembly',(0,.03,24),(0,.03,0),14.28)
angled=cam('Raking • full assembly',(8,-9,10),(0,.15,0),14.45)
light('Raking neutral sun',(-4,-4,8),(0,.4,0),1850,4.0,(1,.96,.90))
light('Cool foil edge',(4,5,5),(0,.6,0),1250,3.0,(.74,.83,1))
light('Wide weak fill',(0,0,11),(0,0,0),800,10,(1,1,1))
world=bpy.data.worlds.new('Dim neutral vacuum studio');world.use_nodes=True
world.node_tree.nodes['Background'].inputs['Color'].default_value=(.18,.21,.27,1)
world.node_tree.nodes['Background'].inputs['Strength'].default_value=.37;scene.world=world
scene.render.engine='CYCLES';scene.cycles.samples=48;scene.cycles.use_denoising=False
scene.render.resolution_x=1600;scene.render.resolution_y=820;scene.render.resolution_percentage=100
scene.render.film_transparent=True;scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA'
scene.camera=top
scene['Reference']='Wreckfold RGB+alpha concept; central assembly only; coordinate scale 100 px per scene metre.'
bpy.ops.wm.save_as_mainfile(filepath=str(out/'wreckfold-fans.blend'),compress=True)
for camera,name in [(top,'nadir'),(angled,'raking')]:
    scene.camera=camera;scene.render.filepath=str(out/(name+'.png'))
    bpy.ops.render.render(write_still=True)
