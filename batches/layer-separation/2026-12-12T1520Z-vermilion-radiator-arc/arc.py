from PIL import Image
import numpy as np,json
from scipy.ndimage import label,binary_dilation
a=np.asarray(Image.open('source.png').convert('RGB'))[:153].astype(float)
h,w=a.shape[:2]
B=np.median(a,axis=1)[:,None,:]
d=np.max(abs(a-B),axis=2)
cols,n=label(d>=14);ids,ns=np.unique(cols,return_counts=True)
chosen=ids[(ids>0)&(ns>=15)]
solid=np.isin(cols,chosen)
support=binary_dilation(solid,iterations=2)&(d>=2)
alpha=np.clip(d/65,0,1)
need=np.maximum((a-B)/np.maximum(255-B,1),(B-a)/np.maximum(B,1)).max(2)
A=np.uint8(np.ceil(np.minimum(1,np.maximum(alpha,need))*255))*support
t=np.maximum(A.astype(float)/255,1/255)
F=np.uint8(np.clip(np.rint(B+(a-B)/t[:,:,None]),0,255));F[A==0]=0
i=Image.fromarray(np.dstack([F,A]));i.save('radiation-strip.png')
for bg,n in [('#e6dcd3','light'),('#19242f','dark')]:
 mat=Image.new('RGBA',i.size,bg);mat.alpha_composite(i);mat.thumbnail((900,200));mat.convert('RGB').save(n+'.jpg',quality=94)
i.crop((48,0,440,153)).save('native.png')
rep=np.rint(F*t[:,:,None]+B*(1-t[:,:,None]));err=abs(rep[support]-a[support])
print(json.dumps(dict(native_mask_origin=[0,0],crop=[w,h],connected_sources=int(len(chosen)),zero=int((A==0).sum()),partial=int(((A>0)&(A<255)).sum()),opaque=int((A==255).sum()),top_cell_count=int((A[0]>0).sum()),left_cell_count=int((A[:,0]>0).sum()),right_cell_count=int((A[:,-1]>0).sum()),original_core_exact=bool((F[A==255]==a[A==255]).all()),replay_support_channel_mae=float(err.mean())),indent=2))
