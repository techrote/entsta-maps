from PIL import Image
import numpy as np,json
i=Image.open('source.png').convert('RGBA'); a=np.array(i); y,x=np.indices(a.shape[:2])
u=(x>=77)&(x<91)&(y>=284)&(y<297)&(a[...,3]>0)
age=(np.clip((91-x)/12,0,1)*np.clip(1-abs(y-290)/8,0,1))[...,None]
b=a.copy(); target=(.47*a[...,:3]+np.array([22,19,17]))
b[...,:3][u]=np.clip(np.rint(a[...,:3]*(1-age)+target*age),0,255)[u]
assert np.array_equal(a[...,3],b[...,3]); changed=(a!=b).any(-1); assert not changed[~u].any()
j=Image.fromarray(b);j.save('skiff-cold.png')
base=Image.open('backing.png').convert('RGBA')
frames=[]
for s in [i,j]:
 m=base.copy();m.alpha_composite(s);frames.append(np.asarray(m)[270:311,62:155])
Image.fromarray(np.concatenate(frames,axis=1)).resize((930,205),Image.Resampling.NEAREST).save('states.png')
print(json.dumps(dict(edited_pixels=int(changed.sum()),alpha_exact=True,strong_root_before=int((u&(a[...,0]>209)).sum()),strong_root_after=int((u&(b[...,0]>209)).sum())),indent=2))
