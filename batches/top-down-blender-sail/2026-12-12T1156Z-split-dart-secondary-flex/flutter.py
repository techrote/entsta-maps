import bpy,math,json,pathlib,numpy as np
from mathutils import Vector
p=pathlib.Path.cwd()
s=bpy.context.scene
objs=[bpy.data.objects[n] for n in ('Independent port','Independent starboard')]
pin_ids=[1044,1072]
amp=.002
def smooth(x):
 x=max(0,min(1,x));return x*x*(3-2*x)
def data(o):
 shape=o.data.shape_keys.key_blocks
 return np.array([list(x.co) for x in shape['Deployed'].data]), np.array([list(x.co) for x in shape['Drawn in'].data])
def freq(t,u,j):return 7.0*t+3.5*u+j*.4
controls={}
for j,o in enumerate(objs):
 plane,fold=data(o)
 x=np.abs(plane[:,0]); ymin=min(plane[:,1]); ymax=max(plane[:,1])
 xmin,xmax=float(x.min()),float(x.max())
 curves=[[],[]]
 for i,v in enumerate(plane):
  t=(abs(v[0])-xmin)/max(.01,xmax-xmin);u=(v[1]-ymin)/max(.01,ymax-ymin)
  root=smooth(t/.26)*smooth((1-t)/.12)
  anchor=smooth(min(np.linalg.norm(v-plane[k]) for k in pin_ids)/.55)
  env=root*anchor
  for k,fn in enumerate((math.sin,math.cos)):
   curves[k].append(amp*env*fn(freq(t,u,j)))
 for k,expr in enumerate(('cos(frame*.172)','sin(frame*.172)')):
  b=o.shape_key_add(name=['Secondary flex sine','Secondary flex cosine'][k],from_mix=False)
  b.relative_key=o.data.shape_keys.key_blocks['Deployed'];b.slider_min=-1;b.slider_max=1
  for i,delta in enumerate(curves[k]):b.data[i].co=Vector((*plane[i][:2],plane[i][2]+delta))
  drv=b.driver_add('value').driver
  drv.type='SCRIPTED';drv.expression=expr
 edges=np.array([list(e.vertices) for e in o.data.edges],int)
 controls[o.name]=(plane,fold,edges)
def evaluate(o):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get())
 me=e.to_mesh()
 ar=np.array([list(v.co) for v in me.vertices])
 e.to_mesh_clear()
 return ar
out={}
for o in objs:out[o.name]={'vertices':len(controls[o.name][0]),'edges':len(controls[o.name][2]),'max_edge_strain_fraction':0.,'max_pin_drift_m':0.,'max_displacement_m':0.,'max_strain_frame':None}
for t in range(215):
 f=1+t*.5;s.frame_set(math.floor(f),subframe=f%1);bpy.context.view_layer.update()
 for o in objs:
  plane,fold,e=controls[o.name]
  target=plane+(fold-plane)*o.data.shape_keys.key_blocks['Drawn in'].value
  a=evaluate(o);rec=out[o.name]
  rows=np.linalg.norm(a[e[:,0]]-a[e[:,1]],axis=1)
  zero=np.linalg.norm(target[e[:,0]]-target[e[:,1]],axis=1)
  strain=float(np.abs(rows-zero).__truediv__(np.maximum(zero,1e-12)).max())
  if strain>rec['max_edge_strain_fraction']:
   rec['max_edge_strain_fraction']=strain;rec['max_strain_frame']=f
  rec['max_pin_drift_m']=max(rec['max_pin_drift_m'],float(np.linalg.norm(a[pin_ids]-target[pin_ids],axis=1).max()))
  rec['max_displacement_m']=max(rec['max_displacement_m'],float(np.linalg.norm(a-target,axis=1).max()))
  assert np.isfinite(a).all()
receipt={'frames_evaluated_per_panel':215,'frame_span':[1,108],'pin_vertices':pin_ids,'amplitude_m':amp,'panels':out,'method':'Analytic two-key local-z flex about authored moving rest. All edge lengths compared against same-frame unmodified authored shape.'}
(p/'strain.json').write_text(json.dumps(receipt,indent=2)+'\n')
assert all(v['max_pin_drift_m']<.000005 and v['max_edge_strain_fraction']<.006 for v in out.values())
s.frame_set(29)
bpy.ops.wm.save_as_mainfile(filepath=str(p/'split-dart-secondary-flex.blend'),compress=True)
s.render.resolution_percentage=100
s.render.resolution_x=880;s.render.resolution_y=536
s.render.film_transparent=True
s.render.image_settings.color_mode='RGBA'
s.cycles.samples=24
s.render.threads_mode='FIXED';s.render.threads=4
for camera in ('Nadir','Low solar aspect'):
 s.camera=bpy.data.objects[camera]
 s.render.filepath=str(p/(('plan' if camera=='Nadir' else 'grazing')+'-flex.png'))
 bpy.ops.render.render(write_still=True)
