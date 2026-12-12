from pathlib import Path
import json, hashlib
from PIL import Image
import numpy as np
p=Path('plate.png').read_bytes()
assert hashlib.sha1(b'blob '+str(len(p)).encode()+bytes([0])+p).hexdigest()=='e87d0bb43a4cba94b1fcb58db6c495d39118631d'
src=Image.open('plate.png').convert('RGBA')
box=(1200,310,1774,887);assert src.size==(1774,887)
crop=src.crop(box)
gen=Image.open('donor.png')
fit=gen.convert('RGB').resize(crop.size,Image.Resampling.LANCZOS).convert('RGBA')
w,h=crop.size
x=np.arange(w)[None,:];y=np.arange(h)[:,None]
ramp=lambda p:np.clip(p,0,1)
# All influence is inside the lower eastern shelf bounds. The upper radiator and antenna are fixed.
weight=ramp((x-325)/34)*ramp((y-110)/20)*ramp((295-y)/19)
a=np.rint(255*weight).astype('uint8')
fit.putalpha(Image.fromarray(a)); fit.save('east-lip.rgba.png')
new=Image.alpha_composite(crop,fit)
result=src.copy();result.paste(new,(1200,310))
changed=np.any(np.asarray(result)!=np.asarray(src),axis=-1)
support=np.zeros((887,1774),bool);support[310:887,1200:1774]=a>0
assert not (changed&~support).any()
def lip(im,xc):
 v=np.median(np.max(np.asarray(im)[...,:3][:,xc-3:xc+4,:],axis=-1),axis=1)
 for yy in range(120,340):
  if (v[yy:yy+5]>=76).all():return yy+310
 raise AssertionError('No five-row bright sill witness')
ref=[399,445,490,530,560]
rows=[dict(x=1200+i,old=lip(crop,i),new=lip(new,i)) for i in ref]
qa=dict(source_native=src.size,crop=crop.size,origin=[1200,310],donor_native=gen.size,
        exposed_support_box=a.nonzero()[1].min().item(),changed=int(changed.sum()),outside_changed=int((changed&~support).sum()),
        support_pixels=int(support.sum()),lip_rows=rows)
Path('qa.json').write_text(json.dumps(qa,indent=2)+'\n')
comp=Image.new('RGB',(1148,577));comp.paste(crop.convert('RGB'),(0,0));comp.paste(new.convert('RGB'),(574,0));comp.save('east-lip-compare.jpg',quality=91,optimize=True)
result.thumbnail((900,500));result.convert('RGB').save('east-lip-overview.jpg',quality=91,optimize=True)
print(qa)
