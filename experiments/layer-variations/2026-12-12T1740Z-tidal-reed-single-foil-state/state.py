from PIL import Image
import numpy as np,json
from scipy.ndimage import label
x,y=340,771
a=np.array(Image.open('matte.png').convert('RGBA'));h,w=a.shape[:2]
ref=Image.open('on.png').convert('RGB');B=Image.open('off.png').convert('RGB')
p=np.asarray(ref.crop((x,y,x+w,y+h))); n=np.asarray(B.crop((x,y,x+w,y+h)))
labs,k=label(a[:,:,3]>0)
C=np.isin(labs,[labs[12,166],labs[5,144]]);assert C.sum()==597
m=a.copy();m[~C]=0;M=Image.fromarray(m)
out=p.copy();out[C]=n[C]
full=ref.copy();full.paste(Image.fromarray(out),(x,y));full.save('one-foil-off.png');M.save('one-foil.png')
v=Image.fromarray(out).convert('RGBA')
z=Image.alpha_composite(v,M).convert('RGB')
delta=np.abs(np.asarray(z).astype(float)-p);partial=(m[:,:,3]>0)&(m[:,:,3]<255);opaque=m[:,:,3]==255
def strips():
 grid=Image.new('RGB',(w*6,h*2))
 for i,Q in enumerate([Image.fromarray(p),v,z]):grid.paste(Q.convert('RGB').resize((w*2,h*2),Image.Resampling.NEAREST),(i*w*2,0))
 grid.save('proof.jpg',quality=93)
strips(); j=dict(origin=[x,y],partial_count=int(partial.sum()),opaque_count=int(opaque.sum()),component_support=int(C.sum()),opaque_replay_mae=float(delta[opaque].mean()),partial_replay_mae=float(delta[partial].mean()),max_partial=int(delta[partial].max()),outside_changes=int(np.any(out[~C]!=p[~C],axis=1).sum()))
assert j['outside_changes']==0 and j['opaque_replay_mae']==0
print(j);open('qc.json','w').write(json.dumps(j,indent=2)+'\n')
