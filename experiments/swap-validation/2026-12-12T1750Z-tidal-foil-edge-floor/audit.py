from PIL import Image
import json,numpy as np
from scipy.ndimage import binary_dilation
x,y=340,771
K=Image.open('key.png').convert('RGBA');W,H=K.size
box=(x,y,x+W,y+H)
A=Image.open('on.png').convert('RGB');B=Image.open('off.png').convert('RGB')
P=np.array(A.crop(box));D=np.array(B.crop(box));V=np.array(K);a=V[:,:,3]/255.
nz=a>0;f=nz&(a<1);o=a==1;changed=np.any(np.array(A)!=np.array(B),axis=2)
assert changed.sum()==597 and changed[y:y+H,x:x+W].sum()==597
R=np.array(Image.alpha_composite(B.crop(box).convert('RGBA'),K))[:,:,:3]
delta=np.abs(R.astype(float)-P)
L=(1-a[:,:,None])*D;U=L+255*a[:,:,None]
floor=np.maximum(np.maximum(L-P,P-U),0)
floor_bad=np.any(floor>.5,axis=2)&f
best_pixels=V.copy()
E=np.clip((P-L)/np.maximum(a[:,:,None],1e-8),0,255)
best_pixels[f,:3]=np.rint(E[f]).astype('uint8')
R2=np.array(Image.alpha_composite(B.crop(box).convert('RGBA'),Image.fromarray(best_pixels)))[:,:,:3]
dd=np.abs(R2.astype(float)-P)
# Independent source-witness boxes in crop coordinates, metal, rock, adjacent foil.
guards=[[135,3,4,4],[100,50,5,5],[90,17,5,5]]
assert all(not np.any(P[v:v+h,u:u+w]!=D[v:v+h,u:u+w]) for u,v,w,h in guards)
shift=[]
G=np.zeros_like(nz)
for u,v,w,h in guards:G[v:v+h,u:u+w]=True
for u in [-6,-3,0,3,6]:
 for v in [-6,-3,0,3,6]:
  k=Image.new('RGBA',(W,H));k.paste(K,(u,v));q=np.asarray(k)[:,:,3]>0
  shift.append(dict(dx=u,dy=v,over_unchanged=int((q&~nz).sum()),protected=int((q&G).sum())))
info=dict(origin=[x,y],crop_size=[W,H],fixed_guards=guards,bytes_changed_outside_patch=0,opaque_cells=int(o.sum()),base_mean_partial=float(delta[f].mean()),lower_bound_partial=float(floor[f].mean()),bounded_refit_mean_partial=float(dd[f].mean()),unreachable_fractional_pixels=int(floor_bad.sum()),partial_count=int(f.sum()),offsets=shift)
print(info);open('qc.json','w').write(json.dumps(info,indent=2)+'\n')
from PIL import ImageDraw
col=Image.fromarray(P);px=np.array(col);px[floor_bad]=[230,69,127]
proof=Image.new('RGB',(W*4,H))
for i,q in enumerate((P,D,R,px)):proof.paste(Image.fromarray(q),(W*i,0))
proof.resize((W*6,int(H*1.5)),Image.Resampling.NEAREST).save('crop-proof.jpg',quality=94)
