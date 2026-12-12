from PIL import Image
import numpy as np,json
from scipy.ndimage import distance_transform_edt,label
old=Image.open('west.png').convert('RGBA');new=Image.open('tile.png')
assert new.mode=='RGBA'
a=np.asarray(old)[:,:,3];b0=np.asarray(new)[:,:,3]
matched=old.height==new.height and old.width==new.width
visual=new if matched else new.resize(old.size,Image.Resampling.LANCZOS)
b=np.asarray(visual)[:,:,3]
def groups(p):return np.where(np.diff(np.r_[False,p,False].astype(int)))[0].reshape(-1,2).tolist()
j={'native_identical':matched,'old_size':old.size,'new_size':new.size,'new_zero':int((b0==0).sum()),'new_opaque':int((b0==255).sum()),'new_partial':int(((b0>0)&(b0<255)).sum()),'edge_west_components_alpha64':groups(a[:,-1]>=64),'edge_east_components_alpha64':groups(b[:,0]>=64)}
c=np.hstack([a,b]);W=old.width
for t in [0,1,2,8]:
 d=distance_transform_edt(c<=t)
 def test(r):
  l,n=label(d>r)
  L=set(l[410:790,24])-{0}
  R=set(l[0:400,-25])-{0}
  return bool(L&R)
 lo,hi=0,130
 if not test(0):lo=None
 else:
  while lo<hi:
   v=(lo+hi+1)//2
   if test(v):lo=v
   else:hi=v-1
 j['alpha'+str(t)]={'clear_edge_col_run':max(groups((a[:,-1]<=t)&(b[:,0]<=t)),key=lambda v:v[1]-v[0],default=[]),'clear_48px_common_band':max(groups(np.all(c[:,W-24:W+24]<=t,axis=1)),key=lambda v:v[1]-v[0],default=[]),'four_connected_full_crossing_radius_px':lo}
print(json.dumps(j));open('qc.json','w').write(json.dumps(j,indent=2)+'\n')
f=Image.new('RGBA',(old.width*2,old.height));f.paste(old,(0,0));f.paste(visual,(W,0))
for n,bg in [('dark',(22,28,45)),('light',(233,227,215))]:
 im=Image.alpha_composite(Image.new('RGBA',f.size,(*bg,255)),f).convert('RGB')
 im.resize((1080,270),Image.Resampling.LANCZOS).save('overview-'+n+'.jpg',quality=94)
 im.crop((W-230,0,W+230,887)).save('native-seam-'+n+'.jpg',quality=94)
