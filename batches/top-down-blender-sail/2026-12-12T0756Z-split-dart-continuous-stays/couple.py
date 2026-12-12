import bpy as b, math as m, json
from pathlib import Path
from mathutils import Vector, Matrix
b.ops.wm.open_mainfile(filepath=str(Path('source.blend').resolve()))
s=b.context.scene;s.frame_set(1);b.context.view_layer.update()
slides=sorted([o for o in s.objects if o.name.startswith('Deployed inner spar')],key=lambda o:o.name)
stays=sorted([o for o in s.objects if o.name.startswith('Tip to cloth')],key=lambda o:o.name)
assert len(slides)==len(stays)==4
guide=b.data.collections.new('Editable attachment witnesses');s.collection.children.link(guide)
def empty(n):
 o=b.data.objects.new(n,None);guide.objects.link(o);o.empty_display_size=.04;return o
records=[]
for ob,sp in zip(stays,slides):
 L=max(v.co.z for v in sp.data.vertices)
 side=int(ob['side']);i=int(ob['vertex'])
 p=b.data.objects['Independent port' if side<0 else 'Independent starboard']
 start=empty('Spar clevis '+sp.name);start.parent=sp;start.location=(0,0,L)
 end=empty('Diaphragm clevis '+p.name+' '+str(i))
 basis,reef=[k.data[i].co.copy() for k in (p.data.shape_keys.key_blocks['Deployed'],p.data.shape_keys.key_blocks['Drawn in'])]
 for axis in range(3):
  fc=end.driver_add('location',axis);dr=fc.driver;var=dr.variables.new();var.name='reef';var.targets[0].id_type='KEY';var.targets[0].id=p.data.shape_keys;var.targets[0].data_path='key_blocks["Drawn in"].value'
  dr.expression=f'{basis[axis]:.12g}+({reef[axis]-basis[axis]:.12g})*reef'
 depth=max(v.co.z for v in ob.data.vertices)
 rig=empty('Continuous reef stay '+ob.name)
 ob.animation_data_clear();ob.parent=rig;ob.matrix_parent_inverse=Matrix.Identity(4);ob.location=(0,0,0);ob.rotation_euler=(0,0,0);ob.scale=(1,1,1)
 # True local /Y rod from start to end; geometry and foil materials unchanged.
 for v in ob.data.vertices:
  x,y,z=v.co;v.co=(x,z+depth,-y)
 ob.data.update()
 cl=rig.constraints.new('COPY_LOCATION');cl.target=start
 st=rig.constraints.new('STRETCH_TO');st.target=end;st.rest_length=depth*2;st.volume='NO_VOLUME'
 records.append((ob,sp,p,start,end,i,depth,L))
def check():
 maxima=[0.0,0.0];n=0
 for f in range(1,109):
  for dt in ((0,.25,.50,.75) if f<108 else (0,)):
   s.frame_set(f,subframe=dt)
   dg=b.context.evaluated_depsgraph_get()
   for ob,sp,p,start,end,i,depth,L in records:
    moving=ob.evaluated_get(dg);sp=sp.evaluated_get(dg);p=p.evaluated_get(dg)
    posA=sp.matrix_world@Vector((0,0,L));posB=p.matrix_world@p.data.vertices[i].co
    aa=(moving.matrix_world@Vector((0,0,0))-posA).length
    bb=(moving.matrix_world@Vector((0,depth*2,0))-posB).length
    maxima=[max(maxima[0],aa),max(maxima[1],bb)];n+=1
 assert max(maxima)<2e-5,maxima
 return n,maxima
n,mx=check()
s.frame_set(1)
b.ops.wm.save_as_mainfile(filepath=str(Path('coupled-split-dart.blend').resolve()),compress=True)
Path('coupling.json').write_text(json.dumps({'checks':n,'frames':108,'substeps':4,'max_spar_end_error_m':mx[0],'max_film_end_error_m':mx[1],'film_meshes':2,'stays':4},indent=2)+'\n')
s.camera=b.data.objects['Low solar aspect'];s.frame_set(29);s.render.filepath=str(Path('mid-reef.png').resolve());b.ops.render.render(write_still=True)
