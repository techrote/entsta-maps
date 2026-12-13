import json
from pathlib import Path
from PIL import Image
import numpy as np
from scipy.ndimage import distance_transform_edt
out={}
for v in ['approach','reverse']:
    A,B=[np.asarray(Image.open(p).convert('RGBA')) for p in (v+'.png',v+'-D2.png')]
    assert A.shape==B.shape==(432,768,4)
    m=A[:,:,3]>=16
    newly=(B[:,:,3]>=16)&~m
    changed=(A!=B).any(2)
    y,x=np.nonzero(newly)
    assert len(x)>0
    gap=distance_transform_edt(~m)[newly]
    out[v]=dict(added_pixels=len(x),box=[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)],clearance_px=float(gap.min()),original_alpha_differences=int((A[m,3]!=B[m,3]).sum()),original_rgba_differences=int(changed[m].sum()),outside_total=int(changed[~newly].sum()))
    assert out[v]['clearance_px']>=18
Path('measurements.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
