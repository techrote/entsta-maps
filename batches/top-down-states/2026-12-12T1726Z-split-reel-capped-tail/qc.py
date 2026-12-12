from PIL import Image
from scipy.signal import correlate2d
import numpy as np,json
A=Image.open('/tmp/reel1703c.png').convert('RGBA')
B=Image.open('donor.png').convert('RGBA')
M,N=A.size
def flatten(im,bg):
 return Image.alpha_composite(Image.new('RGBA',im.size,(*bg,255)),im)
a=np.asarray(A);b=np.asarray(B.resize(A.size,Image.Resampling.LANCZOS))
a1=np.asarray(flatten(A,(23,29,43)).convert('L'),float)
b1=np.asarray(flatten(Image.fromarray(b),(23,29,43)).convert('L'),float)
def match(x,y):
 k=17; g=43
 t=a1[y-k:y+k+1,x-k:x+k+1]
 s=b1[y-k-g:y+k+g+1,x-k-g:x+k+g+1]
 k2=t.size
 raw=correlate2d(s,t-t.mean(),mode='valid')
 I=correlate2d(s,np.ones(t.shape),mode='valid')
 SS=correlate2d(s*s,np.ones(t.shape),mode='valid')-I*I/k2
 p=raw/np.sqrt(np.maximum(1e-6,SS)*((t-t.mean())**2).sum())
 i,j=np.unravel_index(p.argmax(),p.shape)
 return dict(in_xy=[x,y],offset_xy=[int(j-g),int(i-g)],score=round(float(p[i,j]),4))
coords=[(1341,480),(1288,474),(1027,278),(1020,674),(572,493),(1487,467)]
for x,y in coords:print(match(x,y))
def metrics(x,c):
 return dict(mode='RGBA',size=list(c.size),zero=int((x[:,:,3]==0).sum()),transparent_edge=[int((q>0).sum()) for q in (x[0,:,3],x[-1,:,3],x[:,0,3],x[:,-1,3])],strong_support=int((x[:,:,3]>=128).sum()),opaque=int((x[:,:,3]==255).sum()))
j={'reference':metrics(a,A),'new':metrics(np.asarray(B),B),'fit_on_resized_review_only':[match(x,y) for x,y in coords]}
for name,(x,y,r,z) in [('sealed_fixture',(0,0,1502,887)),('tail',(1502,415,1774,555))]:
 k=a[y:z,x:r,3]>=128;l=b[y:z,x:r,3]>=128
 j[name]={'alpha_support_xor':int((k!=l).sum()),'support_A':int(k.sum()),'support_B':int(l.sum())}
Image.fromarray(b).save('review-resized.png')
for key,bg in [('light',(238,231,216)),('dark',(23,29,43))]:
 p=Image.new('RGB',(900,2*(900*887//1774)+260))
 for i,im in enumerate([A,B.resize(A.size,Image.Resampling.LANCZOS)]):
  f=flatten(im,bg); p.paste(f.resize((900,900*887//1774)).convert('RGB'),(0,i*(900*887//1774)))
  p.paste(f.crop((1300,355,1750,615)).convert('RGB'),(i*450,2*(900*887//1774)))
 p.save(key+'.jpg',quality=94)
open('qc.json','w').write(json.dumps(j,indent=2)+'\n');print(json.dumps(j))
