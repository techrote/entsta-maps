from PIL import Image
import numpy as np,json
from scipy.ndimage import label,distance_transform_edt
out={}
J=Image.new('RGB',(1120,340))
for j,n in enumerate(('before','after')):
 im=Image.open(n+'.png');a=np.array(im)[:,:,3]
 D=distance_transform_edt(a<16);x=np.arange(1120)
 wob=np.interp(x,[50,260,350,395,550,1070],[375,418,490,481,458,434])
 band=np.abs(np.arange(680)[:,None]-wob[None,:])<42
 score=0
 for r in range(1,51):
  L,k=label((D>=r)&band)
  tags=set(L[:,50])&set(L[:,1070]);tags.discard(0)
  if tags:score=r
 out[n]={'radius':score,'exact_clear':int((a==0).sum())}
 im=im.resize((560,340));J.paste(Image.alpha_composite(Image.new('RGBA',im.size,(20,24,36,255)),im).convert('RGB'),(j*560,0))
J.save('proof.jpg',quality=93)
Path=None
open('metrics.json','w').write(json.dumps(out,indent=2)+'\n')
print(out)
