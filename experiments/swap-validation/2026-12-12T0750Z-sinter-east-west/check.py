import numpy as np,json
from PIL import Image
from scipy.ndimage import label,distance_transform_edt
p=Image.open('plate.png').convert('RGBA');k=Image.open('patch.png');assert p.size==(1774,887) and k.size==(270,273) and k.mode=='RGBA'
K=Image.new('RGBA',p.size);K.paste(k,(1504,260));co=Image.alpha_composite(p,K)
support=np.asarray(K)[:,:,3]>0
assert not np.any(np.any(np.asarray(co)!=np.asarray(p),axis=2)&~support)
out={}
s=Image.new('RGB',(888,630))
for j,(n,I) in enumerate((('original',p),('replacement',co))):
 a=np.asarray(I)[:,:,:3].max(2)
 out[n]={}
 for t in (40,48,56):
  allowed=a<=t;allowed[:250]=False;allowed[502:]=False
  D=distance_transform_edt(allowed)
  both=0;east=0
  for r in range(1,71):
   L,k=label(D>=r)
   R=set(L[:,1747]);C=set(L[:,880]);W=set(L[:,27]);R.discard(0)
   if R&C:east=r
   if R&C&W:both=r
  out[n][t]=[east,both]
 s.paste(I.convert('RGB').resize((444,222)),(j*444,0))
 s.paste(I.convert('RGB').crop((1504,260,1774,533)),(j*444,226))
 s.paste(I.convert('RGB').crop((0,400,170,520)),(j*444,503))
s.save('crossing.jpg',quality=93)
open('test.json','w').write(json.dumps(out,indent=2)+'\n')
print(out)
