from PIL import Image
import numpy as np, json
rgb=lambda p: np.asarray(Image.open(p).convert('RGB'))
A,B,E,T,S=[rgb(x+'.png') for x in ('parent','once','expected','twice','offset')]
patch=np.asarray(Image.open('patch.png'))
assert patch.shape==(298,476,4)
m=np.zeros(A.shape[:2],bool);m[75:373,735:1211]=patch[:,:,3]>0
d=lambda a,b:np.any(a!=b,axis=-1)
assert not d(B,E).any() and not d(A,B)[~m].any()
px=patch[:,:,3]
r=dict(exact_published_rgb=True, changed=int(d(A,B).sum()), protected_changed=int(d(A,B)[~m].sum()), twice_mismatches=int(d(B,T).sum()), shifted_mismatches=int(d(B,S).sum()), shifted_outside_expected_support=int(d(A,S)[~m].sum()),alpha_zero=int((px==0).sum()),alpha_full=int((px==255).sum()),alpha_partial=int(((px>0)&(px<255)).sum()))
r["illustrative_32x24_boxes"]=[]
for x in (920,950,980):
    r["illustrative_32x24_boxes"].append(dict(center=[x,249],bright_rgb_mean_gt36=[int((a[237:261,x-16:x+16].mean(2)>36).sum()) for a in (A,B)]))
with open('qa.json','w') as f:json.dump(r,f,indent=2)
print(json.dumps(r))
