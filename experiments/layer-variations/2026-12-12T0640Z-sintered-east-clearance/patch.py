from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt
import numpy as np
src=Image.open('rim.png').convert('RGBA'); img=Image.open('donor.png').convert('RGB').resize(src.size,Image.Resampling.LANCZOS)
S=np.array(src); D=np.array(img).astype(float); Y,X=np.indices(S.shape[:2])
poly=[(142,201),(150,163),(196,153),(214,131),(222,115),(269,115),(269,241),(142,241)]
m=Image.new('L',src.size); ImageDraw.Draw(m).polygon(poly,fill=255); M=np.array(m)>0
# Border extending off-screen is not a feather boundary. Fix the rail at y>=241.
domain=np.pad(M,((0,0),(0,8)),mode='edge')
a=np.minimum(1,distance_transform_edt(domain)[:,:src.width]/4)
a[Y>=241]=0;M=a>0
J=D[np.clip(Y,105,195),X]
J+=np.median(S[110:145,15:75,:3],axis=(0,1))-np.median(D[110:145,15:75,:3],axis=(0,1))
P=Image.fromarray(np.dstack((np.uint8(np.clip(np.rint(J),0,255)),np.uint8(np.rint(a*255)))))
P.save('east-clearance.rgba.png')
after=src.copy();after.alpha_composite(P); A=np.array(after)
delta=np.any(A!=S,axis=2)
assert not (delta&~M).any() and not delta[241:].any()
def opening(rgb):
 v=(rgb[:,-12:,:3].max(axis=2)<=45).all(axis=1)
 c=np.diff(np.r_[0,v,0].astype(int))
 return sorted(zip(np.where(c==1)[0],np.where(c==-1)[0]),key=lambda z:z[1]-z[0],reverse=True)[:2]
print('changes',int(delta.sum()),'outside',int((delta&~M).sum()),'floor',int(delta[241:].sum()))
print('east 12 px dark',opening(S),opening(A))
out=Image.new('RGB',(540,273));out.paste(src.convert('RGB'),(0,0));out.paste(after.convert('RGB'),(270,0));out.resize((1080,546)).save('portal-compare.jpg',quality=92)
