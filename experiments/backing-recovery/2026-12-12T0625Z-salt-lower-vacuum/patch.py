from PIL import Image,ImageDraw
import numpy as np
from scipy.ndimage import distance_transform_edt
S=Image.open('root.png').convert('RGBA')
D=Image.open('donor.png').convert('RGB').resize(S.size,Image.Resampling.LANCZOS)
R=np.asarray(S)[:,:,:3].astype(float); Q=np.asarray(D).astype(float)
hard=Image.new('L',S.size)
ImageDraw.Draw(hard).polygon([(151,112),(275,104),(275,124),(251,128),(226,134),(200,138),(177,139),(151,139)],fill=255)
M=np.asarray(hard)>0
a=np.minimum(1,distance_transform_edt(M)/3.5)*np.minimum(1,np.maximum(0,275-np.indices(M.shape)[1])/13)
# In the donor use only a strip known to contain empty sky. Offset shared black-field luminance.
J=Q[np.clip(np.indices(M.shape)[0]-60,20,85),np.indices(M.shape)[1]]
off=np.median(R[45:83,151:276],axis=(0,1))-np.median(J[109:134,151:276],axis=(0,1))
D=np.clip(np.rint(J+off),0,255).astype('uint8')
P=Image.fromarray(np.dstack([D,np.rint(a*255).astype('uint8')]))
P.save('lower-vacuum.rgba.png')
A=S.copy();A.alpha_composite(P)
Z=np.asarray(A)[:,:,:3]
C=np.any(R!=Z,axis=2)
print('supported changes outside before-after>40 offset',int(M.sum()),int(C.sum()),int((C&~M).sum()),int(((R.max(axis=2)>40)&M).sum()),int(((Z.max(axis=2)>40)&M).sum()),off)
assert not (C&~M).any()
q=Image.new('RGB',(1120,348))
for j,im in enumerate((S,A)):q.paste(im.convert('RGB').resize((560,348)),(j*560,0))
q.save('compare.jpg',quality=93)