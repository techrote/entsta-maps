from PIL import Image, ImageDraw
import numpy as np,json
a,b=[Image.open(p).convert('RGBA') for p in ('west.png','east.png')]
assert a.size==b.size==(1774,887)
W,H=a.size
full=Image.new('RGBA',(W*2,H));full.paste(a,(0,0));full.paste(b,(W,0))
alpha=np.asarray(full.getchannel('A'))
# Native projected plan envelope, not a rendered connector.
poly=[(W-18,342),(W,342),(W+62,410),(W+84,412),
      (W+84,434),(W+57,431),(W-6,359),(W-18,358)]
mask=Image.new('1',full.size)
ImageDraw.Draw(mask).polygon(poly,fill=1)
support=np.asarray(mask)
groups=lambda p:np.where(np.diff(np.r_[False,p,False].astype(int)))[0].reshape(-1,2).tolist()
def bands(m):
 t=np.all(m[:,W-24:W+24],axis=1)
 return sorted(groups(t),key=lambda x:x[1]-x[0],reverse=True)[:3]
records={'bridge_envelope_absolute_px':poly,'planned_pixels':int(support.sum()),'empty':int((support&(alpha==0)).sum()),
         'overlap_metal_west':int((support[:,:W]&(alpha[:,:W]>=64)).sum()),
         'overlap_metal_east':int((support[:,W:]&(alpha[:,W:]>=64)).sum()),
         'strict_seam_bands_before':bands(alpha==0),'strict_seam_bands_after_envelope':bands((alpha==0)&~support),
         'alpha1_seam_bands_before':bands(alpha<=1),'alpha1_seam_bands_after_envelope':bands((alpha<=1)&~support)}
assert records['overlap_metal_west']>100 and records['overlap_metal_east']>100
p=Image.new('RGB',(460,570),(18,23,32))
for i,bg in enumerate(((18,23,32),(233,227,215))):
 im=Image.alpha_composite(Image.new('RGBA',full.size,(*bg,255)),full)
 d=ImageDraw.Draw(im);d.line(poly+[poly[0]],fill=(44,230,189,255),width=2)
 p.paste(im.crop((W-210,190,W+250,475)).convert('RGB'),(0,285*i))
p.save('connector-envelope.png')
open('qc.json','w').write(json.dumps(records,indent=2)+'\n'); print(json.dumps(records))
