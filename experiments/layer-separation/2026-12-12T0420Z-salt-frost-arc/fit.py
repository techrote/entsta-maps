from PIL import Image
import numpy as np,json
from scipy.ndimage import map_coordinates,label
s=Image.open('crop.png').convert('RGB')
d=np.asarray(Image.open('donor.png').convert('RGBA').resize((834,249),Image.Resampling.LANCZOS),dtype=np.float32)/255
xx=np.array([0,160,245,345,460,572,684,754,804,833])
shift=np.array([0,-.2,-4.4,-8.9,-10.3,-9.9,-10.4,-9.8,-8.8,-8.8])
y,x=np.indices(d.shape[:2],dtype=np.float32)
corr=np.interp(x,xx,shift)
w=[map_coordinates(layer,[y-corr,x],order=1,mode='constant',cval=0) for layer in [d[:,:,3],*[d[:,:,j]*d[:,:,3] for j in range(3)]]]
a=w[0]; rgb=np.stack([q/np.maximum(a,1/255) for q in w[1:]],axis=2)
a[np.rint(a*255)<8]=0; rgb[a==0]=0
aout=np.rint(np.dstack([rgb,a])*255).astype('uint8')
out=Image.fromarray(aout);out.save('frost-arc.rgba.png')
sheet=Image.new('RGB',(834,747));sheet.paste(s)
for n,c in [(1,(232,228,220,255)),(2,(11,16,24,255))]:
 sheet.paste(Image.alpha_composite(Image.new('RGBA',out.size,c),out).convert('RGB'),(0,249*n))
sheet.save('preview.jpg',quality=88,optimize=True)
al=aout[:,:,3]; mask=al==0;l,n=label(mask);edge=set(np.r_[l[0],l[-1],l[:,0],l[:,-1]])
counts=np.bincount(l.flat); holes=sorted([int(counts[q]) for q in range(1,n+1) if q not in edge and counts[q]>=4],reverse=True)
print(json.dumps(dict(zero=int(mask.sum()),partial=int(((al>0)&(al<255)).sum()),solid=int((al==255).sum()),max=int(al.max()),holes=holes[:8])))
