from PIL import Image
from scipy import ndimage
import numpy as np,json
q={}
for tag in ['plan','grazing']:
 F=Image.open(tag+'-foil.png').convert('RGBA'); M=Image.open(tag+'-metal.png').convert('RGBA')
 f,m=np.array(F),np.array(M);alpha=f[:,:,3];cover=(alpha>10)&(m[:,:,3]>10)
 ll,cc=ndimage.label((alpha==0)&(m[:,:,3]==0))
 edge=set(ll[0])|set(ll[-1])|set(ll[:,0])|set(ll[:,-1])|{0}
 bc=np.bincount(ll.ravel())
 q[tag]=dict(size=F.size,common=int(cover.sum()),mean_RGB_delta=float(np.abs(f[:,:,:3].astype('int16')-m[:,:,:3])[cover].mean()),lower_alpha_foil=int(np.count_nonzero(cover & (alpha<m[:,:,3]))),enclosed_shared_clear_sorted=sorted([int(bc[k]) for k in range(cc+1) if k not in edge],reverse=True)[:5])
 for C,label in [(21,'dark'),(228,'light')]:
  pair=Image.new('RGB',(F.width*2,F.height))
  for i,im in enumerate([F,M]):
   a=Image.new('RGBA',F.size,(C,C,C,255));a.alpha_composite(im);pair.paste(a.convert('RGB'),(F.width*i,0))
  pair.save(tag+'-'+label+'.jpg',quality=94)
print(q);open('comparison.json','w').write(json.dumps(q,indent=2)+'\n')
