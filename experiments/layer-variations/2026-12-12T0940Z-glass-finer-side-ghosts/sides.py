from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json
from pathlib import Path
cap=Image.open('cap.png').convert('RGBA')
sill=Image.open('sill.png').convert('RGBA')
before=Image.alpha_composite(cap,sill)
a=np.asarray(before)
d=np.asarray(Image.open('donor.png').convert('RGB').resize((500,357),Image.Resampling.LANCZOS))
y,x=np.indices((357,500))
side=(((x>=107)&(x<=122))|((x>=387)&(x<=403)))&(y>=54)&(y<=305)
brace=((y>=108)&(y<=128))|((y>=208)&(y<=227))
warm=a[:,:,0].astype(int)>a[:,:,2].astype(int)+12
mask=side&~brace&~warm
g=np.asarray(Image.fromarray(np.uint8(mask)*255).filter(ImageFilter.GaussianBlur(1.2))).copy()
g[~mask]=0
xs=np.clip(x+np.where(x<250,14,-14),0,499)
p=Image.fromarray(np.dstack([d[y,xs],g]),'RGBA')
p.save('side-halo.rgba.png')
result=Image.alpha_composite(before,p)
result.save('after.png')
b=np.asarray(result)
D=np.any(a!=b,2)
assert not np.any(D & ~mask)
assert not np.any(D & brace)
assert not np.any(D & (np.asarray(sill)[:,:,3]>0)), 'sill support overlap'
def cool(x):
 r=x.astype(int);return (r[:,:,2]>75)&(r[:,:,2]>r[:,:,0]+10)
meta={'dimensions':[500,357],'native_origin':[760,40],'before_cool':int((cool(a)&(g>127)).sum()),'after_cool':int((cool(b)&(g>127)).sum()),'changed':int(D.sum()),'exterior_changes':int((D&~mask).sum()),'brace_guard_pixels':int((brace & side).sum()),'sill_overlap':int((D&(np.asarray(sill)[:,:,3]>0)).sum())}
Path('metrics.json').write_text(json.dumps(meta,indent=2)+'\n');print(meta)
