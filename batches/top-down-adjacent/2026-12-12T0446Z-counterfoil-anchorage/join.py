from PIL import Image
import numpy as np
from scipy.ndimage import distance_transform_edt
import sys
p,n=map(Image.open,sys.argv[1:3])
assert p.size==(1672,941) and n.size==(1536,1024)
o=(1150,0)
c=Image.new('RGBA',(2686,1024))
c.alpha_composite(p,(0,0))
c.alpha_composite(n,o)
pa,na=np.array(p)[:,:,3],np.array(n)[:,:,3]
print('new alpha',*(int((na==i).sum()) for i in (0,255)), 'partial',int(((na>0)&(na<255)).sum()))
print('meaningful bounds',tuple((int(v.min()),int(v.max())) for v in np.where(na>=16)))
print('overlap pixels',np.sum((pa[:,1150:]>=16)&(na[:941,:522]>=16)))
a=np.array(c)[:,:,3]
for level in [1,16,64,128]:
 m=a>=level
 d=distance_transform_edt(~m)
 xs=np.arange(2601)
 ys=np.round(np.interp(xs,(0,400,800,1100,1450,1580,1680,1780,1900,2225,2450,2550,2600),(550,515,380,367,325,365,386,473,544,520,534,467,454))).astype(int)
 print('route',level,int(m[ys,xs].sum()),float(d[ys,xs].min()))
 seam=np.flatnonzero(m[:,1592:1752].any(axis=1))
 cy=385
 low=max(seam[seam<cy],default=-1)+1
 high=min(seam[seam>cy],default=1024)
 print('seam',level,low,high,int(m[cy,1592:1752].sum()))
for col in ['#111821','#c4cbd1']:
 q=Image.new('RGBA',c.size,col); q.alpha_composite(c)
 q.convert('RGB').resize((1074,410),Image.Resampling.LANCZOS).save(''+('dark' if col[1]=='1' else 'light')+'.jpg',quality=87,optimize=True)
