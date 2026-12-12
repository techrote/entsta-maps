from PIL import Image
import numpy as np
s=Image.new('RGB',(1440,640),'#222733')
f=Image.new('RGB',(1200,460),'#bac1c7')
for j,v in enumerate(('nadir','rake')):
 imgs=[Image.open(v+'-'+t+'.png') for t in ('control','film','tint')]
 for i,im in enumerate(imgs):
  a,b=map(np.array,(imgs[0],im))
  d=np.abs(a[:,:,:3].astype(int)-b[:,:,:3]);keep=a[:,:,3]>250
  assert np.array_equal(a[:,:,3],b[:,:,3])
  print(v,i,'alpha zero',int(np.sum(a[:,:,3]==0)),'RGB max',d[keep].max(),'pixels >=8',int(np.sum(d[keep].max(1)>=8)))
  fg=im.resize((480,320),Image.Resampling.LANCZOS)
  s.paste(fg,(i*480,j*320),fg)
  box=(175,244,610,511) if j==0 else (465,283,819,553)
  detail=im.crop(box);detail.thumbnail((400,228))
  f.paste(detail,(i*400+(400-detail.width)//2,j*230),detail)
s.save('comparison.jpg',quality=92,optimize=True)
f.save('foil-detail.jpg',quality=93,optimize=True)
