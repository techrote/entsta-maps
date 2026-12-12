from PIL import Image
import numpy as np
from scipy.ndimage import map_coordinates,label
D=Image.open('donor.png').convert('RGBA')
S=Image.open('crop.png').convert('RGBA')
a=np.array(D,dtype=float)/255; a[:,:,:3]*=a[:,:,3:4]
pts=np.array([[241,101],[141,205],[177,340],[475,236],[311,427]],float)*D.width/600
dst=np.array([[115,56],[81,110],[89,195],[256,135],[151,237]],float)
X=np.array([[x,-y,1,0] if j==0 else [y,x,0,1] for x,y in pts for j in (0,1)])
s,t,tx,ty=np.linalg.lstsq(X,dst.ravel(),rcond=None)[0]
M=np.array([[s,t],[-t,s],[tx,ty]])
q=np.c_[pts,np.ones(len(pts))]@M
print('fit residuals',np.linalg.norm(q-dst,axis=1))
print('linear',M)
y,x=np.indices((S.height,S.width))
src=(np.stack((x,y),axis=-1)-M[2])@np.linalg.inv(M[:2])
b=np.stack([map_coordinates(a[:,:,k],[src[:,:,1],src[:,:,0]],order=1,mode='constant') for k in range(4)],axis=-1)
b[:,:,:3]/=np.maximum(b[:,:,3:4],1e-10)
B=Image.fromarray(np.round(b*255).astype('uint8'));B.save('winch-fit.png')
A=np.array(B)[:,:,3];z,L=label(A==0); ext=np.unique(np.r_[z[0],z[-1],z[:,0],z[:,-1]])
N=np.bincount(z.ravel());print('0/255/large enclosed',int((A==0).sum()),int((A==255).sum()),sorted(int(v) for i,v in enumerate(N) if i and i not in ext and v>15))
P=Image.new('RGB',(S.width*3,S.height))
for j,fill in enumerate(('#242737','#b3aa9d')):
 bg=Image.new('RGBA',S.size,fill);bg.alpha_composite(B);P.paste(bg.convert('RGB'),((j+1)*S.width,0))
P.paste(S.convert('RGB'),(0,0));P.save('mattes.jpg',quality=93)
