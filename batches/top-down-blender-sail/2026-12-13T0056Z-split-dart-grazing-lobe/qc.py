import json
import numpy as np
from PIL import Image
sheet=Image.new('RGB',(1020,930));stats={}
for j,k in enumerate(['upper','under','nadir']):
 a,b=[Image.open(s+'-'+k+'.png').convert('RGBA') for s in ['control','lobe']]
 for i,o in enumerate([a,b]):
  x=Image.new('RGBA',o.size,'#1d2736' if j<2 else '#dedfdf');x.alpha_composite(o);sheet.paste(x.convert('RGB'),(i*510,j*310))
 A,B=[np.asarray(x).astype('int16') for x in [a,b]]
 aa,ba=A[...,3],B[...,3]
 m=(aa>0)&(aa<255)&(ba>0)&(ba<255)
 D=np.abs(A[:,:,:3]-B[:,:,:3]);dd=np.abs(aa-ba)
 stats[k]=dict(fractional_pixels=int(m.sum()),fractional_mae=float(D[m].mean()),pixels_with_max_rgb_delta_above_8=int(((D.max(axis=2)>8)&m).sum()),clear_set_changed=int(((aa==0)!=(ba==0)).sum()),alpha_values_changed=int((dd>0).sum()),alpha_max=int(dd.max()))
sheet.save('review.jpg')
print(json.dumps(stats,indent=2))
