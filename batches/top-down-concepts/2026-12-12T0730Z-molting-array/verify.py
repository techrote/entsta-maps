from PIL import Image
import numpy as np
from scipy.ndimage import label,distance_transform_edt
im=Image.open('molting-array.png');print(im.mode,im.size,im.getbbox());assert im.mode=='RGBA'
a=np.array(im)[:,:,3];h,w=a.shape
for t in (1,8,16,128,245,255):
 y,x=np.where(a>=t);print(t,(x.min(),y.min(),x.max()+1,y.max()+1),len(x))
M=label(a==0)[0];N=np.bincount(M.ravel());edge=set(np.r_[M[0],M[-1],M[:,0],M[:,-1]])
print('clear enclosed >100',sum(k not in edge and n>100 for k,n in enumerate(N) if k))
x=np.arange(50,w-50);y=(.7*h-.44*h*(x-50)/(w-101)).astype(int)
dist=distance_transform_edt(a<16);print('diagonal',float(dist[y,x].min()),int((a[y,x]==0).sum()),len(x))
y=np.interp(x,[50,350,800,1200,1723],[770,630,485,295,105]).astype(int);print("bent",float(dist[y,x].min()),int((a[y,x]==0).sum()),len(x))
thumb=im.copy();thumb.thumbnail((750,420))
s=Image.new('RGB',(thumb.width,thumb.height*2))
for j,bg in enumerate(((23,29,44,255),(150,149,128,255))):
 s.paste(Image.alpha_composite(Image.new('RGBA',thumb.size,bg),thumb).convert('RGB'),(0,j*thumb.height))
s.save('preview.jpg',quality=91)
