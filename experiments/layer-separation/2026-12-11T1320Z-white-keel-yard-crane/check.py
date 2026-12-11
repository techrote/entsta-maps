from PIL import Image, ImageDraw
import numpy as np, sys, json
from pathlib import Path
s,d,o=map(Path,sys.argv[1:]);o.mkdir(exist_ok=True,parents=True)
src=Image.open(s).convert('RGB'); im=Image.open(d).convert('RGBA')
a=np.asarray(im)[...,3]
# Manually picked visual landmarks from native pixels; diagnostic, not calibrated registration.
names=['left shoe','near shoe','right shoe','boom pivot','hook centre','bar centre']
dp=np.array([[94,869],[325,899],[446,870],[439,549],[733,611],[729,715]])
sp=np.array([[131,878],[281,898],[366,884],[373,670],[568,711],[567,778]])
M=np.linalg.lstsq(np.c_[dp,np.ones(6)],sp,rcond=None)[0].T
e=np.linalg.norm(np.c_[dp,np.ones(6)]@M.T-sp,axis=1)
mat=np.linalg.inv(np.vstack([M,[0,0,1]]))[:2]
fit=im.transform(src.size,Image.Transform.AFFINE,mat.flatten(),Image.Resampling.BICUBIC)
crop=(0,623,640,941)
A=src.crop(crop)
def witness(box): 
 x0,y0,x1,y1=box; v=a[y0:y1,x0:x1]; return {'area':int(v.size),'zero':int((v==0).sum()),'min':int(v.min()),'median':float(np.median(v)),'max':int(v.max())}
sheet=Image.new('RGB',(960,510),(22,26,31));draw=ImageDraw.Draw(sheet)
views=[('Reference: native crane and baked shadow',A),('Estimated one-transform fit: dark matte',None),('Estimated one-transform fit: light matte',None),('Unregistered RGBA donor: larger pose',None)]
for i,(label,patch) in enumerate(views):
 if patch is None:
  fg=fit.crop(crop) if i<3 else im.crop((28,489,803,938))
  bg=(53,68,77,255) if i==1 else (218,210,194,255)
  patch=Image.alpha_composite(Image.new('RGBA',fg.size,bg),fg).convert('RGB')
 patch.thumbnail((460,224)); x=i%2*480;y=i//2*255
 sheet.paste(patch,(x+(480-patch.width)//2,y+26+(218-patch.height)//2));draw.text((x+10,y+10),label,fill='white')
sheet.save(o/'comparison.jpg',quality=94)
bbox={}
for k in (1,16,128,250,255):
 y,x=np.where(a>=k);bbox[str(k)]={'count':int(x.size),'bbox':[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)] if x.size else []}
result=dict(source_size=src.size,donor_size=im.size,alpha_thresholds=bbox,wire_triangle=witness((722,662,735,685)),background=witness((900,690,1140,880)),handpicked_fit={n:round(float(v),2) for n,v in zip(names,e)},rms_fit_px=round(float(np.sqrt(np.mean(e**2))),2),affine=M.tolist())
(o/'measurements.json').write_text(json.dumps(result,indent=2)+'\n')
