from PIL import Image
from scipy.ndimage import distance_transform_edt,label
import json,numpy as np
I=Image.open('the-mica-causeway.png');a=np.asarray(I)[:,:,3];H,W=a.shape
s=(24,485),(W-25,486)
edge=distance_transform_edt(a==0)
result=0
for r in range(1,145):
 n,_=label(edge>=r)
 if n[s[0][1],s[0][0]]>0 and n[s[0][1],s[0][0]]==n[s[1][1],s[1][0]]:result=r
n,h=label(a==0); outer=set(np.unique(np.r_[n[0],n[-1],n[:,0],n[:,-1]])); hist=np.bincount(n.ravel())
holes=sorted([int(c) for i,c in enumerate(hist) if i not in outer and i>0],reverse=True)[:5]
p=[(700,197),(975,196),(1233,796),(1590,768)]
d=dict(dims=[W,H],true_zero=int((a==0).sum()),partial=int(((a>0)&(a<255)).sum()),opaque=int((a==255).sum()),support_edges=[int((z>0).sum()) for z in (a[0],a[:,-1],a[-1],a[:,0])],largest_bounded_holes=holes,route_sentinels=s,strict_alpha_route_radius_px=result,rigid_samples=[[x,y,int(a[y,x])] for x,y in p])
sensitivity={}
for threshold in (0,2,8,16):
 distance=distance_transform_edt(a<=threshold)
 lo,hi=0,int(min(distance[s[0][1],s[0][0]],distance[s[1][1],s[1][0]]))+1
 while hi-lo>1:
  r=(hi+lo)//2; ids,_=label(distance>=r)
  u,v=ids[s[0][1],s[0][0]],ids[s[1][1],s[1][0]]
  if u>0 and u==v:lo=r
  else:hi=r
 sensitivity[threshold]=lo
d['radius_sensitivity_alpha_at_most']=sensitivity
open('qc.json','w').write(json.dumps(d,indent=2)+'\n')
print(d)
P=Image.new('RGB',(880,448))
for j,bg in enumerate(((16,19,28,255),(224,224,220,255))):
 J=Image.alpha_composite(Image.new('RGBA',I.size,bg),I)
 J.crop((1192,0,1632,448)).convert('RGB').save(f'foil-{j}.jpg',quality=94)
 P.paste(J.crop((1192,0,1632,448)),(j*440,0))
P.save('foil-pair.jpg',quality=94)
