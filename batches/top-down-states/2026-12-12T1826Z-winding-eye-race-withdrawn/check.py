from PIL import Image
import numpy as np
from scipy import ndimage
import json,hashlib
a,b=[np.asarray(Image.open(p).convert('RGBA')) for p in ['source.png','race-withdrawn.png']]
assert a.shape==b.shape and a.shape[:2]==(1199,1312)
v16=a.astype(np.int16); w16=b.astype(np.int16)
same=(a==b).all(2); xx,yy=np.meshgrid(np.arange(a.shape[1]),np.arange(a.shape[0]))
center=(639,596)
rr=np.hypot(xx-center[0],yy-center[1]); active=rr<411
def core(v):
 labels,_=ndimage.label(v[:,:,3]==0); centerhole=labels[center[1],center[0]]
 return {'hole':int((labels==centerhole).sum()) if centerhole else 0,'clear':int((v[:,:,3]==0).sum()),'opaque':int((v[:,:,3]==255).sum()),'eroded_a200':int(ndimage.binary_erosion(v[:,:,3]>=200,iterations=4).sum()),'opaque_eroded_a200':int(((v[:,:,3]==255)&ndimage.binary_erosion(v[:,:,3]>=200,iterations=4)).sum())}
def anchor(x,y):
 r=20;t=v16[y-r:y+r,x-r:x+r]; mask=t[:,:,3]>45
 best=(1e6,0,0)
 for dy in range(-8,9):
  for dx in range(-8,9):
   q=w16[y-r+dy:y+r+dy,x-r+dx:x+r+dx]
   s=float(np.mean(abs(t[mask]-q[mask])))
   best=min(best,(s,dx,dy))
 return [x,y,*best]
j={'baseline':core(a),'alternate':core(b),'source_dims':[1312,1199], 'changed_pixels':int(np.sum(~same)), 'changed_alpha':int(np.sum(a[:,:,3]!=b[:,:,3])), 'changed_rgba_outside_r411':int(np.sum((~same)&~active)), 'changed_visible_outside_r411':int(np.sum((~same)&~active&((a[:,:,3]>10)|(b[:,:,3]>10)))), 'anchors_xy_mae_dx_dy':[anchor(x,y) for x,y in [(647,128),(1106,594),(647,1074),(174,593),(1218,125),(178,985)]]}
print(json.dumps(j,indent=2));open('qc.json','w').write(json.dumps(j,indent=2)+'\n')
plate=Image.new('RGB',(900,414))
for i,v in enumerate([a,b]):
 im=Image.fromarray(v,'RGBA').resize((450,411))
 bg=Image.new('RGB',im.size,('#ebdaca' if i==0 else '#ebdaca'));bg.paste(im,mask=im.getchannel('A'));plate.paste(bg,(450*i,0))
plate.save('comparison.jpg',quality=92)
