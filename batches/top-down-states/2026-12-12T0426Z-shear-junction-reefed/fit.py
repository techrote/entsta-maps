from PIL import Image
import numpy as np,json
from scipy.ndimage import label
s=Image.open('bay.png').convert('RGBA');d=Image.open('donor.png').convert('RGBA')
sc=290/1217
v=d.transform((364,238),Image.Transform.AFFINE,(1/sc,0,88-20/sc,0,1/sc,84-13/sc),resample=Image.Resampling.BICUBIC)
a=np.asarray(v).copy();a[a[:,:,3]<9]=0
v=Image.fromarray(a);v.save('reefed-foil.rgba.png')
sheet=Image.new('RGB',(728,476))
for row,c in enumerate([(229,218,196,255),(19,24,32,255)]):
 for col,q in enumerate([s,v]):
  m=Image.alpha_composite(Image.new('RGBA',q.size,c),q).convert('RGB')
  sheet.paste(m,(col*364,row*238))
sheet.save('paired-mattes.jpg',quality=91,optimize=True)
z=a[:,:,3];w,n=label(z==0);e=set(np.r_[w[0],w[-1],w[:,0],w[:,-1]])
f=np.bincount(w.flat);h=sorted([int(f[k]) for k in range(1,n+1) if k not in e and f[k]>=4],reverse=True)
print(json.dumps(dict(bounds=v.getbbox(),zero=int((z==0).sum()),partial=int(((z>0)&(z<255)).sum()),solid=int((z==255).sum()),holes=h[:6],bottom_clear=int((z[85:]==0).sum()),bottom_total=z[85:].size,anchors_alpha=[int(z[13,20]),int(z[17,310])])))
