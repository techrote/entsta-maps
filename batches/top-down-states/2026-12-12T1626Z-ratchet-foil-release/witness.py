from PIL import Image
import numpy as np,json
P=Image.open('hook.png').convert('RGBA');D=Image.open('foil-off-donor.png').convert('RGBA')
a=np.asarray(P);b=np.asarray(D.resize(P.size,Image.Resampling.LANCZOS))
def wash(m,bg):return np.asarray(Image.alpha_composite(Image.new('RGBA',P.size,tuple(bg)+(255,)),Image.fromarray(m)))[:,:,:3].copy()
p,q=wash(a,(23,26,33)),wash(b,(23,26,33))
# Templates are native-scale patches in the source crop, constrained to a local search radius.
w=[]
for x,y,k in [(179,136,9),(224,145,8),(105,118,8)]:
 T=p[y-k:y+k+1,x-k:x+k+1]
 Q=q[y-k-20:y+k+21,x-k-20:x+k+21]
 T0=T.astype(float)-T.mean(); n=np.linalg.norm(T0); best=(-2,0,0)
 for j in range(41):
  for i in range(41):
   z=Q[j:j+2*k+1,i:i+2*k+1].astype(float);z-=z.mean(); den=np.linalg.norm(z)*n
   m=(z*T0).sum()/den if den else -1
   if m>best[0]:best=(m,i-20,j-20)
 v,dx,dy=best
 w.append(dict(named_source_crop_xy=[x,y],best_shift_dxdy=[dx,dy],match=float(v),raw_patch_mae=float(abs(T.astype(int)-q[y-k:y+k+1,x-k:x+k+1]).mean())))
u=np.array(D)[:,:,3];src=a[:,:,3];v=b[:,:,3];far=(np.arange(P.width)[None,:]>=360)
metrics=dict(source_crop=[550,0,1195,304],output_native=D.size,alpha_zero=int((u==0).sum()),alpha_partial=int(((u>0)&(u<255)).sum()),alpha_opaque=int((u==255).sum()),anchors=w,removed_alpha_support_far_right=int(((src>0)&(v==0)&far).sum()),remaining_far_right_support=int(((v>0)&far).sum()))
print(metrics)
open('qc.json','w').write(json.dumps(metrics,indent=2)+'\n')
Q=Image.new('RGB',(P.width*2,P.height*2))
for j,g in enumerate(((23,26,33),(222,223,226))):
 for i,z in enumerate((a,b)):Q.paste(Image.fromarray(wash(z,g)),(i*P.width,j*P.height))
Q.save('pair.jpg',quality=94)
