from PIL import Image
from scipy.ndimage import label,distance_transform_edt
import numpy as np
I=Image.open('palanquin-nets.png'); assert I.mode=='RGBA'
print('mode/size',I.mode,I.size)
a=np.asarray(I)[:,:,3]
print('zero, below 16, near opaque, opaque',*[int(v.sum()) for v in (a==0,a<16,a>=245,a==255)])
for th in (1,16):
 q=distance_transform_edt(a<th)
 for radius in (0,8,24,48):
  L,n=label(q>radius)
  common=(set(L[:,0])&set(L[:,-1]))-{0}
  print('alpha threshold, radius, connected labels, edge counts',th,radius,len(common),int(np.isin(L[:,0],list(common)).sum()),int(np.isin(L[:,-1],list(common)).sum()))
L,_=label(a==0); b=np.unique(np.r_[L[0],L[-1],L[:,0],L[:,-1]])
holes=sorted(int(v) for i,v in enumerate(np.bincount(L.ravel())) if i and i not in b and v>25)
print('largest enclosed zero-alpha regions',holes[-7:])
I.thumbnail((900,465)); s=Image.new('RGB',(900,I.height*2))
for j,c in enumerate(('#151c29','#a3a3ab')):
 k=Image.new('RGBA',I.size,c);k.alpha_composite(I);s.paste(k.convert('RGB'),(0,j*I.height))
s.save('mattes.jpg',quality=92)
