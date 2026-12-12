from PIL import Image
import numpy as np,json
checks={}
out=Image.new('RGB',(1040,945))
for i,y in enumerate((-18,0,18)):
 load=lambda t:np.asarray(Image.open(f'{y}-{t}.png').convert('RGBA'),dtype=np.int16)
 a,b,f=(load(t) for t in ('control','lean','foil'))
 l=(f[:,:,3]>=24)&(f[:,:,3]<=235)&(f[:,:,3]==a[:,:,3]);g=(f[:,:,3]==0)&(a[:,:,3]>=250)
 delta=np.abs(a[:,:,:3]-b[:,:,:3]);assert a.shape==b.shape
 checks[str(y)]={'foil_samples':int(l.sum()),'alpha_delta':int((a[:,:,3]!=b[:,:,3]).sum()),'fixed_mean_delta':float(delta[g].mean()),'foil_mean_delta':float(delta[l].mean()),'peak95_before':float(np.percentile(a[l,:3].max(1),95)),'peak95_after':float(np.percentile(b[l,:3].max(1),95)),'near_white_before':int((a[l,:3].min(1)>=235).sum()),'near_white_after':int((b[l,:3].min(1)>=235).sum())}
 for j,q in enumerate((a,b)):
  bg=Image.new('RGBA',(520,315),(22,27,38,255));bg.alpha_composite(Image.fromarray(q.astype(np.uint8)));out.paste(bg,(j*520,i*315))
out.resize((900,818),Image.Resampling.LANCZOS).save('comparison.jpg',quality=92)
open('qc.json','w').write(json.dumps(checks,indent=2)+'\n');print(checks)
