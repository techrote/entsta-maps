import json
import numpy as np
from PIL import Image
load=lambda f:np.asarray(Image.open(f).convert('RGBA'),dtype=np.int16)
foil=load('foil.png')
out=Image.new('RGBA',(1040,630),(22,27,38,255));meta={}
for row,spp in enumerate((20,96)):
 a,b,c=(load(f'{spp}-{n}.png') for n in ('control','tint','noise'))
 mask=(foil[:,:,3]>=24)&(foil[:,:,3]<=235)&(a[:,:,3]>=24)&(a[:,:,3]<=235)
 clear=(foil[:,:,3]==0)&(a[:,:,3]>=250)
 def measure(other):
  delta=np.abs(a[:,:,3]-other[:,:,3])
  rgb=np.abs(a[:,:,:3]-other[:,:,:3])
  return {'alpha_delta_cells':int((delta!=0).sum()),'alpha_abs_mean_partial':float(delta[mask].mean()),'alpha_delta_max':int(delta.max()),
          'zero_alpha_changes':int(np.count_nonzero((a[:,:,3]==0)!=(other[:,:,3]==0))),
          'alpha128_crossings':int(np.count_nonzero((a[:,:,3]>=128)!=(other[:,:,3]>=128))),
          'rgb_abs_mean_partial':float(rgb[mask].mean()),'rgb_abs_mean_fixed':float(rgb[clear].mean())}
 meta[str(spp)]={'same_seed_tint':measure(b),'seed_only_control':measure(c),'partial_foil_samples':int(mask.sum()),'fixed_samples':int(clear.sum())}
 for i,x in enumerate((a,b)):out.alpha_composite(Image.fromarray(x.astype(np.uint8)),(i*520,row*315))
out.convert('RGB').save('preview.jpg',quality=94)
open('qc.json','w').write(json.dumps(meta,indent=2)+'\n');print(meta)
