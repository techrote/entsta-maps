from PIL import Image
from scipy.ndimage import label
import numpy as np,json
I=Image.open('verdigris-ratchet.png');a=np.asarray(I)[:,:,3]
y,x=np.where(a>0); box=[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)]
z,n=label(a==0);outside=z[0,0];p=[(552,257),(359,473),(443,676)]
print([(x,y,int(a[y,x]),int(z[y,x])) for x,y in p])
f={}
for i in np.unique(z):
 if i in [0,outside]:continue
 y,x=np.where(z==i);f[int(i)]=(len(y),int(x[len(x)//2]),int(y[len(y)//2]))
best=sorted(f.values(),reverse=True)[:5]
d=dict(dims=I.size,bbox=box,zero=int((a==0).sum()),partial=int(((a>0)&(a<255)).sum()),opaque=int((a==255).sum()),holes_top_area_center_sample=best,solid_samples={str((x,y)):int(a[y,x]) for x,y in [(476,517),(924,456),(1210,457),(462,711)]},detected_edges=[int((r>0).sum()) for r in (a[0],a[:,-1],a[-1],a[:,0])])
print(d); open('qc.json','w').write(json.dumps(d,indent=2)+'\n')
P=Image.new('RGB',(900,372))
for j,c in enumerate([(20,23,32,255),(222,222,219,255)]):
 q=Image.alpha_composite(Image.new('RGBA',I.size,c),I);q.crop((250,50,750,470)).resize((450,372),Image.Resampling.LANCZOS).convert('RGB').save(f'crop-{j}.jpg',quality=94);P.paste(q.crop((250,50,750,470)).resize((450,372)),(j*450,0))
P.save('alpha-witness.jpg',quality=94)
