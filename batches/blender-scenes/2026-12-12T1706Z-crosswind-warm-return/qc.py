from PIL import Image
import numpy as np, json
def load(x): return np.asarray(Image.open(x+'.png').convert('RGBA'), dtype=np.int16)
metrics={}
sheet=Image.new('RGB',(4*520,3*315))
for j,view in enumerate(['yaw18','broadside','port']):
 a=load(view+'-control');f=load(view+'-foil'); p=(f[:,:,3]>=24)&(f[:,:,3]<=235)&(a[:,:,3]==f[:,:,3]); q=(f[:,:,3]==0)&(a[:,:,3]>=250)
 for i,v in enumerate(['control','silver','copper','warm-return']):
  b=load(view+'-'+v);delta=np.abs(b[:,:,:3]-a[:,:,:3]); l=b[p,:3].max(1)
  metrics[view+'-'+v]={'foil_samples':int(p.sum()),'foil_p95_maxrgb':float(np.quantile(l,.95)),'foil_near_white':int((b[p,:3].min(1)>=235).sum()),'foil_peak':int(l.max()),'foil_mean_rgb':b[p,:3].mean(0).tolist(),'structure_delta_mean':float(delta[q].mean()),'alpha_differences':int((a[:,:,3]!=b[:,:,3]).sum())}
  im=Image.open(view+'-'+v+'.png').convert('RGBA')
  bg=Image.new('RGBA',im.size,(20,24,33,255));bg.alpha_composite(im);sheet.paste(bg.convert('RGB'),(i*520,j*315))
sheet.save('comparison.jpg',quality=92)
open('qc.json','w').write(json.dumps(metrics,indent=2)+'\n');print(metrics)
