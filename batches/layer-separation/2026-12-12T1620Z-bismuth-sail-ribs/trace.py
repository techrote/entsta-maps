from PIL import Image
from scipy.ndimage import label,binary_dilation
import numpy as np,json
A=np.array(Image.open('source.png').convert('RGB')); H,W=A.shape[:2]
X,Y=784,0
C=A[Y:152,X:];peak=C.max(2)
L,n=label(peak>34,structure=np.ones((3,3),int)); sizes=np.bincount(L.ravel()); keep=sizes>25; keep[0]=False
solid=keep[L];support=binary_dilation(solid,iterations=2)&(peak>10)
plain=A[172:192,900:1700]
bg=np.median(plain.reshape(-1,3),axis=0)
alpha=np.clip((peak.astype(float)-10)/94,0,1)
alpha[~support]=0; alpha[support]=np.maximum(alpha[support],.02)
unit=np.clip(np.rint(alpha*255),0,255).astype('uint8'); alpha=unit.astype(float)/255
rgb=bg+(C.astype(float)-bg)/np.maximum(alpha[:,:,None],1/255)
cut=np.concatenate([np.clip(np.rint(rgb),0,255).astype('uint8'),unit[:,:,None]],axis=2)
cut[unit==0]=0
I=Image.fromarray(cut);I.save('sail-rib.png')
Z=Image.new('RGBA',(W,152));Z.paste(I,(X,Y))
for j,b in enumerate([(14,18,27,255),(226,225,222,255)]):
 full=Image.alpha_composite(Image.new('RGBA',(W,152),b),Z);full.resize((887,76),Image.Resampling.LANCZOS).convert('RGB').save(f'full-{j}.jpg',quality=94)
 WIT=Image.alpha_composite(Image.new('RGBA',I.size,b),I);WIT.crop((480,0,947,137)).convert('RGB').save(f'crop-{j}.jpg',quality=94)
N,n=label(unit==0); area=np.bincount(N.ravel()); area[0]=0
out={*np.unique(np.r_[N[0],N[-1],N[:,0],N[:,-1]])}; inner=sorted([int(v) for i,v in enumerate(area) if i not in out and v>0],reverse=True)[:8]
rem=np.abs(cut[:,:,:3]*alpha[:,:,None]+bg*(1-alpha[:,:,None])-C)
receipt=dict(origin=[X,Y],crop_box=[X,Y,W,152],source_size=[W,H],rgb_background=bg.tolist(),alpha_opaque=int((unit==255).sum()),alpha_partial=int(((unit>0)&(unit<255)).sum()),alpha_zero=int((unit==0).sum()),edge_support=[int((r>0).sum()) for r in (unit[0],unit[:,-1],unit[-1],unit[:,0])],holes_alpha0_interior_areas=inner,component_seed_count=int(keep.sum()),source_support_mae=float(rem[unit>0].mean()),native_partial_only_mae=float(rem[(unit>0)&(unit<255)].mean()))
open('qc.json','w').write(json.dumps(receipt,indent=2)+'\n');print(receipt)
