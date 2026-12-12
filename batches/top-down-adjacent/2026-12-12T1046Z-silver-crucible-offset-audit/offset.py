from PIL import Image
from scipy.ndimage import label,distance_transform_edt
import numpy as np,json
A,B=[np.asarray(Image.open(n).convert('RGBA'))[...,3] for n in ('west.png','east.png')]
results=[]
for dy in range(-96,97,8):
 # Unknown uncaptured rows do not count as vacuum. No source is shifted or rewritten.
 E=np.full_like(B,255)
 if dy<0:E[:dy]=B[-dy:]
 elif dy>0:E[dy:]=B[:-dy]
 else:E=B
 C=np.concatenate((A,E),axis=1)
 q,_=label(distance_transform_edt(C<16)>8)
 W=set(q[:,0])-{0};F=set(q[:,-1])-{0}; center=q[450,890]; seam=set(q[:,A.shape[1]-1])&set(q[:,A.shape[1]])
 results.append({'dy':dy,'outer_crossing':bool(W&F),'basin_reaches_seam':bool(center and center in seam),'basin_reaches_east_outer':bool(center and center in F),'mid_attachment_shift_px':dy})
open('offsets.json','w').write(json.dumps(results,indent=2)+'\n')
print(sum(r['outer_crossing'] for r in results),sum(r['basin_reaches_east_outer'] for r in results),sum(r['basin_reaches_seam'] for r in results))
