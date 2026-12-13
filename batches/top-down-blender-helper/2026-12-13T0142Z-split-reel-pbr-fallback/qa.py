from PIL import Image
import numpy as np,json
from pathlib import Path
A=np.array(Image.open('original.png').convert('RGBA'),dtype=int)
result={}
for name in ['default','fallback']:
    B=np.array(Image.open(name+'.png').convert('RGBA'),dtype=int)
    assert A.shape==B.shape==(405,810,4)
    m=(A[:,:,3]>20)&(B[:,:,3]>20)
    p=abs(A[:,:,:3]-B[:,:,:3])[m]
    result[name]=dict(shared_foreground=int(m.sum()),RGB_MAE=float(p.mean()),RGB_P95=float(np.percentile(p,95)),changed_alpha=int((A[:,:,3]!=B[:,:,3]).sum()),clear_membership=int(((A[:,:,3]==0)!=(B[:,:,3]==0)).sum()))
assert result['fallback']['RGB_MAE']<result['default']['RGB_MAE']
Path('raster.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)
