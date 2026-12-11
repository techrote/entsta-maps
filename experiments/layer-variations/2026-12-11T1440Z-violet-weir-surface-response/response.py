from PIL import Image, ImageDraw
import numpy as np, sys, json
from pathlib import Path
from scipy.ndimage import gaussian_filter
off, falling, raw, out = map(Path,sys.argv[1:])
out.mkdir(exist_ok=True,parents=True)
box=(965,422,1396,666)
back=Image.open(off).convert("RGBA")
fx=Image.open(falling).crop(box).convert("RGBA")
donor=Image.open(raw).convert("RGBA")
src=(260,607,535,752); span=(103,57); origin=(184,152)
d=donor.crop(src).resize(span,Image.Resampling.BOX)
a=np.array(d)
yy,xx=np.indices(a.shape[:2])
l=a[...,:3] @ [.22,.71,.07]
ridge=np.maximum(0,l-gaussian_filter(l,(1.65,2.9)))
edge=np.clip(np.minimum.reduce([xx,span[0]-1-xx,yy,span[1]-1-yy])/7,0,1)
coverage=np.clip((ridge-1.8)/38,0,1)*(a[...,3]/255)*edge
# Retain generated light ridges, strip broad opaque haze/flat imagined pool.
rgba=a.copy();rgba[...,3]=np.rint(155*coverage).astype('uint8')
rgba[rgba[...,3]==0]=0
layer=Image.new("RGBA",back.size)
layer.paste(Image.fromarray(rgba),origin)
native=Image.new("RGBA",(1672,941));native.paste(layer,box[:2])
native.save(out/"surface-response.rgba.png",optimize=True)
on=Image.alpha_composite(back,fx)
active=Image.alpha_composite(on,layer)
lm=np.asarray(layer)[...,3]
change=np.any(np.asarray(on)!=np.asarray(active),axis=2)
assert not change[lm==0].any() and not change[:origin[1]].any() and not change[:,:origin[0]].any()
assert change.any()
stats=dict(crop_xyxy=box,donor_size=donor.size,donor_crop_xyxy=src,
 response_origin_in_crop=origin,response_patch_dimensions=span,
 outside_support_changed=int(change[lm==0].sum()),retained_support=int((lm>0).sum()),changed_composite=int(change.sum()),
 max_alpha=int(lm.max()),alpha_ge_64=int((lm>=64).sum()))
(out/"measurements.json").write_text(json.dumps(stats,indent=2)+"\n")
sheet=Image.new("RGB",(904,566),(20,24,28));dr=ImageDraw.Draw(sheet)
matte=Image.alpha_composite(Image.new("RGBA",back.size,(55,48,62,255)),layer)
for i,(title,img) in enumerate([("Common repaired off-state",back),("Fall on (no active surface response)",on),
 ("Fall + contact foam and broken reflections",active),("Surface response alone on violet matte",matte)]):
 x,y=i%2*452,i//2*283
 dr.text((x+9,y+8),title,fill="white");sheet.paste(img.convert("RGB"),(x+10,y+24))
sheet.save(out/"comparison.jpg",quality=95)
