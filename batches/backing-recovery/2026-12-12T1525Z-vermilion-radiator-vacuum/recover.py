from PIL import Image
import numpy as np,json
from scipy.ndimage import binary_dilation
p=np.array(Image.open('source.png').convert('RGB'));f=np.array(Image.open('radiation-strip.png').convert('RGBA'))
h,w=f.shape[:2];a=f[:,:,3:]/255; m=a[:,:,0]>0
s=p[:h].copy();matte=np.median(s,axis=1)[:,None,:]
o=p.copy();o[:h][m]=np.uint8(np.rint(np.broadcast_to(matte,s.shape)[m]))
z=np.rint(f[:,:,:3]*a+o[:h]*(1-a));err=abs(z[m]-s[m]);g=np.zeros(p.shape[:2],bool);g[:h]=m
outside=int(np.count_nonzero(np.any(o!=p,2)&~g));assert outside==0
ring=binary_dilation(m,iterations=2)&~m
Image.fromarray(o).save('clean-shielding-backing.png',optimize=True)
panel=Image.fromarray(np.concatenate([p[:h],o[:h],np.uint8(z)],0));panel.thumbnail((935,330));panel.save('before-off-replay.jpg',quality=96)
print(json.dumps(dict(crop=[w,h],origin=[0,0],masked_cells=int(m.sum()),overwritten=int(np.any(o!=p,axis=2).sum()),changed_outside=outside,exact_replay_count=int(np.all(err==0,axis=1).sum()),replay_max_channel_error=int(err.max()),rim_2_px_max_channel=int(s[ring].max()),top_mask_edge=int(m[0].sum()),left_mask_edge=int(m[:,0].sum())),indent=2))
