from PIL import Image
import numpy as np
import json,sys
from pathlib import Path
left,right=(np.asarray(Image.open(p).convert('RGB')) for p in ('parent.png','east.png'))
assert left.shape==right.shape==(887,1774,3)
donor=Image.open(sys.argv[1]).convert('RGB')
native=donor.size
donor=np.asarray(donor.resize((740,887),Image.Resampling.LANCZOS))[:,370:].copy()
xx,yy=np.meshgrid(np.arange(370),np.arange(887))
def ramp(x):return .5+.5*np.cos(np.pi*np.clip(x,0,1))
alpha=ramp((xx-140)/120)*ramp((yy-327)/43)
target=right.copy()
target[:,:370]=np.rint(alpha[...,None]*donor+(1-alpha[...,None])*right[:,:370]).astype(np.uint8)
assert np.array_equal(target[:,260:],right[:,260:]) and np.array_equal(target[370:],right[370:])
def compare(a,b):
    ap=np.median(a[:,-32:].max(2),axis=1)
    bp=np.median(b[:,:32].max(2),axis=1)
    permitted=(ap<=30)&(bp<=30)
    assert permitted[425]
    lo=425
    hi=425
    while lo and permitted[lo-1]:lo-=1
    while hi<len(permitted) and permitted[hi]:hi+=1
    def tops(q):
        idx=np.flatnonzero(q[235:380]>54)
        return dict(ledge=int(idx[-1]+235) if len(idx) else None)
    return dict(common_vacuum=[lo,hi],left_edge=tops(ap),right_edge=tops(bp))
proof=dict(native_donor=list(native),bounded_support={'x':[0,260],'y':[0,370]},changed=int(np.any(target!=right,axis=2).sum()),old=compare(left,right),new=compare(left,target))
def clip(b):
    return np.concatenate([left[:,-260:],b[:,:260]],axis=1)
proof['boundary_mean_abs_rgb_upper_old']=float(np.abs(left[:340,-1,:].astype(int)-right[:340,0,:]).mean())
proof['boundary_mean_abs_rgb_upper_new']=float(np.abs(left[:340,-1,:].astype(int)-target[:340,0,:]).mean())
Image.fromarray(np.concatenate([clip(right),clip(target)],axis=1)).save('comparison.jpg',quality=90)
Image.fromarray(target).save('frost-ratchet-east-seam-pass.png')
Path('qa.json').write_text(json.dumps(proof,indent=2)+'\n')
print(json.dumps(proof))
