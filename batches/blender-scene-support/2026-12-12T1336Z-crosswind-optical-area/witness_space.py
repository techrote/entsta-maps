import numpy as np
from PIL import Image,ImageDraw
import json
imgs=[Image.open(n).convert('RGBA') for n in ('disk-off.png','disk-on.png','no-foil.png')]
off,on,ref=[np.array(i).astype('int16') for i in imgs]
y,x=np.ogrid[:off.shape[0],:off.shape[1]]
roi=(x-260)**2+(y-210)**2<=38**2
in_disk=roi&(ref[:,:,3]==255)&(ref[:,:,0]>100)
regions={'tear':in_disk&(off[:,:,3]==0),'veil':in_disk&(off[:,:,3]>160)&(off[:,:,3]<200),'dense':in_disk&(off[:,:,3]>245)}
delta=np.abs(on[:,:,:3]-ref[:,:,:3])
result=dict(roi=dict(x=260,y=210,radius=38,accepted=int(in_disk.sum())))
pal={'tear':(109,255,222),'veil':(184,104,248),'dense':(244,171,83)}
out=np.zeros((*off.shape[:2],3),dtype='uint8')
for k,s in regions.items():
 v=delta[s];out[s]=pal[k];result[k]=dict(count=int(s.sum()),equal=int(np.all(v==0,axis=1).sum()),mean_abs_channel=float(v.mean()) if len(v) else None,p50_pixel_mae=float(np.median(v.mean(axis=1))) if len(v) else None,p90_pixel_mae=float(np.percentile(v.mean(axis=1),90)) if len(v) else None)
Image.fromarray(out).crop((210,160,311,261)).resize((404,404),Image.Resampling.NEAREST).save('classification.png')
open('space.json','w').write(json.dumps(result,indent=2)+'\n');print(result)
