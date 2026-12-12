from PIL import Image
import numpy as np
from scipy.ndimage import distance_transform_edt,label
import json
P=Image.new('RGB',(1120,680),'#10121e')
out={}
for k,f in enumerate(('crosswind','port-watch','near-layer')):
 i=Image.open(f+'.png');a=np.array(i)[:,:,3]
 assert i.mode=='RGBA' and (a==0).any() and ((a>0)&(a<255)).any()
 out[f]={'bounds':i.getbbox(),'zero_alpha':int((a==0).sum()),'partial_alpha':int(((a>0)&(a<255)).sum())}
 if k==2:
  D=distance_transform_edt(a<16)
  x=np.arange(1120)
  line=np.interp(x,[50,260,350,395,550,1070],[375,418,490,481,458,434])
  band=np.abs(np.arange(680)[:,None]-line[None,:])<42
  caps=[]
  for r in range(1,51):
   g,n=label((D>=r)&band)
   ids=set(g[:,50])&set(g[:,1070]);ids.discard(0)
   if ids:caps.append(r)
  out['route_visual']=dict(x_range=[50,1070],minimum_radius_pixels=max(caps,default=0),alpha_threshold=16,band_half_height_pixels=42)
 i=i.resize((560,340)); P.paste(Image.alpha_composite(Image.new('RGBA',i.size,(13,14,25,255)),i).convert('RGB'),(k%2*560,k//2*340))
P.save('preview.jpg',quality=88)
open('visual.json','w').write(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
