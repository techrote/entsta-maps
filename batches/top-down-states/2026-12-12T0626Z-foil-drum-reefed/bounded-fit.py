from PIL import Image
import numpy as np
from scipy.ndimage import distance_transform_edt
P=Image.open('parent.png').convert('RGBA')
base=Image.open('crop.png').convert('RGBA')
D=Image.open('reefed-donor.png').convert('RGBA').resize(base.size,Image.Resampling.LANCZOS)
A,B=[np.array(i) for i in (base,D)]
Y,X=np.indices(A.shape[:2])
top=np.interp(X,[76,87,120,170,224,279,327,603],[211,209,237,264,307,343,351,351])
pinA=(X-86)**2+(Y-219)**2<=13**2
pinB=(X-224)**2+(Y-316)**2<=14**2
M=(X>=77)&(Y<top)&~pinA&~pinB
t=np.minimum(1,distance_transform_edt(M)/3.)[:,:,None]
# Mix alpha and premultiplied color inside the narrow allowed support, forcing exact identity elsewhere.
def premul(x):
 p=x.astype(np.float32)/255;p[:,:,:3]*=p[:,:,3:4];return p
C=premul(A)*(1-t)+premul(B)*t
C[:,:,:3]/=np.maximum(C[:,:,3:4],1e-6)
C=np.round(C*255).clip(0,255).astype(np.uint8)
C[~M]=A[~M]
I=np.array(P);J=I.copy();J[0:376,1170:]=C
Image.fromarray(J).save('drum-reefed.png')
F=np.any(J!=I,axis=2)
G=np.zeros(F.shape,bool);G[:376,1170:]=M
assert not (F&~G).any() and np.array_equal(C[pinA|pinB],A[pinA|pinB])
print('changed support outside pins unchanged; active alpha(>=16) before/after; clear before/after', int(F.sum()),int(M.sum()),int((F&~G).sum()),int((pinA|pinB).sum()),int(((A[:,:,3]>=16)&M).sum()),int(((C[:,:,3]>=16)&M).sum()),int(((A[:,:,3]==0)&M).sum()),int(((C[:,:,3]==0)&M).sum()))
s=Image.new('RGB',(1208,752))
for j,img in enumerate((base,Image.fromarray(C))):
 for row,color in enumerate(('#202533','#a4a7b0')):
  B=Image.new('RGBA',base.size,color);B.alpha_composite(img);s.paste(B.convert('RGB'),(j*604,row*376))
s.save('paired-mattes.jpg',quality=92)
