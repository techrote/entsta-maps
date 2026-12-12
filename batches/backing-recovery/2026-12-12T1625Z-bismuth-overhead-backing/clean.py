from PIL import Image
from scipy.ndimage import binary_dilation
import numpy as np,json
P=Image.open('source.png').convert('RGB'); A=np.array(P); L=Image.open('layer.png').convert('RGBA')
X,Y=784,0;W,H=L.size;S=np.array(L)[:,:,3]>0
old=A[Y:Y+H,X:X+W]; med=np.median(A[:H,64:740],axis=1)
C=old.copy(); C[S]=np.broadcast_to(np.rint(med).astype(np.uint8)[:,None,:],C.shape)[S]
F=A.copy();F[Y:Y+H,X:X+W]=C
R=Image.fromarray(F);R.save('backing.png')
on=R.copy();on.paste(L,(X,Y),L)
M=np.array(on)[Y:Y+H,X:X+W];error=np.abs(M.astype('int16')-old)
rim=binary_dilation(S,iterations=3)&~S
diff=np.any(F!=A,axis=2); gate=np.zeros(F.shape[:2],bool);gate[Y:Y+H,X:X+W]=S
assert (diff&~gate).sum()==0
d=dict(crop=[X,Y,W,H],alpha_support=int(S.sum()),changed=int(diff.sum()),beyond_gate=0,row_background_min=med.min(0).tolist(),row_background_max=med.max(0).tolist(),replay_mae=float(error[S].mean()),replay_peak=int(error[S].max()),rim_peak=int(C[rim].max()),rim_over_45=int((C[rim].max(1)>45).sum()),support_at_top_right_bottom_left=[int(e.sum()) for e in(S[0],S[:,-1],S[-1],S[:,0])])
rgba=Image.new('RGB',(650,134*3))
for j,i in enumerate([P,R,on]):rgba.paste(i.crop((1124,0,1774,134)),(0,j*134))
rgba.save('gate-preview.jpg',quality=94)
open('qc.json','w').write(json.dumps(d,indent=2)+'\n');print(d)
