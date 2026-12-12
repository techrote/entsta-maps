from pathlib import Path
from PIL import Image
import numpy as np
import json,sys
draft=Image.open(sys.argv[1]).convert('RGB')
donor=Image.open(sys.argv[2]).convert('RGB')
assert draft.size==(1774,887)
D=np.asarray(draft)
A=D.copy()
C=np.asarray(donor.resize((512,887),Image.Resampling.LANCZOS))
x,y=np.meshgrid(np.arange(512),np.arange(887))
def eased(v):return .5-.5*np.cos(np.pi*np.clip(v,0,1))
m=eased((x-28)/17)*eased((188-x)/20)*eased((y-373)/15)*eased((565-y)/16)
A[:,:512]=np.rint(D[:,:512]*(1-m[...,None])+C*m[...,None]).astype(np.uint8)
changes=np.any(A!=D,axis=2)
assert np.array_equal(A[:,188:],D[:,188:]) and np.array_equal(A[:373],D[:373]) and np.array_equal(A[565:],D[565:])
def stripe(F):
    rgb=F[397:520,:195]
    hi=rgb.max(2)
    return int(np.count_nonzero(hi>65)), int((hi.max(1)<=65).sum())
metrics=dict(native_donor=donor.size,bounds=[28,373,188,565],changed=int(changes.sum()),outside=0,edge_corridor_cutoff=65,old_crop_bright_and_dark_rows=stripe(D),new_crop_bright_and_dark_rows=stripe(A))
Image.fromarray(A).save('kiln-of-reeds.png')
Image.fromarray(np.concatenate([D[345:590,:242],A[345:590,:242]],axis=1)).save('gate-compare.jpg',quality=91)
Path('qa.json').write_text(json.dumps(metrics,indent=2)+'\n')
print(metrics)
