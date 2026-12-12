from PIL import Image
import numpy as np
from scipy.ndimage import label,distance_transform_edt
P=Image.open('source.png').convert('RGBA'); E=Image.open('east.png')
assert E.mode=='RGBA' and P.size==E.size
W,H=P.size
A,B=[np.array(i)[:,:,3] for i in (P,E)]
def runs(c):
 q=np.diff(np.r_[0,c,0].astype(int))
 return sorted(zip(np.flatnonzero(q==1),np.flatnonzero(q==-1)),key=lambda z:z[1]-z[0],reverse=True)
for k in (1,16):
 print('clear seam',k,runs((A[:,-1]<k)&(B[:,0]<k))[:2])
 whole=np.hstack((A,B)); D=distance_transform_edt(whole<k)
 for r in (0,24,48):
  L,_=label(D>r)
  print('clear path',k,r,len((set(L[:,0])&set(L[:,-1]))-{0}))
for label_,S in [('source',A[:,-12:]),('east',B[:,:12])]:
 for l,h in [(85,260),(520,705)]:
  weight=np.maximum(S[l:h].astype(float)-16,0).sum(axis=1)
  print(label_,(l,h),'centroid',float(np.average(np.arange(l,h),weights=weight)) if weight.sum() else None,'max alpha',int(S[l:h].max()))
print('alpha exact zero, partial, opaque',*[int(c.sum()) for c in (B==0,(B>0)&(B<255),B==255)])
out=Image.new('RGB',(1180,700),'#161824')
for j,color in enumerate(('#171d2e','#aaa9aa')):
 bg=Image.new('RGBA',(W*2,H),color); bg.alpha_composite(P);bg.alpha_composite(E,(W,0));bg.thumbnail((1180,295));out.paste(bg.convert('RGB'),(0,j*295))
out.save('seam.jpg',quality=92)
