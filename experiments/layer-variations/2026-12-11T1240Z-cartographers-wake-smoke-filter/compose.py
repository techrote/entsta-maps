from PIL import Image, ImageDraw
import numpy as np
import json, sys
from pathlib import Path
src, edit, out = sys.argv[1:]
out = Path(out); out.mkdir(exist_ok=True, parents=True)
base = np.array(Image.open(src).convert("RGBA"))
donor = np.array(Image.open(edit).convert("RGBA"))
# Pixel coordinates in the published tripod donor, not in the original concept.
# Keep the gasket, frame and all other hardware byte-identical.
x0,y0,x1,y1 = 1520,564,1568,606
h,w = y1-y0,x1-x0
Y,X = np.indices((h,w))
edge = np.minimum.reduce([X,w-1-X,Y,h-1-Y])
t = np.clip(edge/6,0,1); t=t*t*(3-2*t)
b=base[y0:y1,x0:x1].astype(float)
d=donor[y0:y1,x0:x1].astype(float)
# Use the generated smoke detail; author a separate, explicitly nonphysical coverage.
# Preserve brighter donor flecks with slightly greater coverage.
coverage = np.clip(94 + (d[:,:,:3] @ [0.28,0.59,0.13])*0.37,100,179)
a=base.copy()
a[y0:y1,x0:x1,:3] = np.rint(b[:,:,:3]+t[:,:,None]*(d[:,:,:3]-b[:,:,:3])).astype(np.uint8)
a[y0:y1,x0:x1,3] = np.rint(b[:,:,3]+t*(coverage-b[:,:,3])).astype(np.uint8)
changed=np.any(a!=base,axis=2)
outside=changed.copy(); outside[y0:y1,x0:x1]=False
core=np.s_[574:597,1531:1560,3]; ring=np.s_[550:582,1430:1457,3]; hub=np.s_[634:645,1434:1454,3]
assert not outside.any() and (a[ring]==0).all() and (a[hub]>=250).all() and ((a[core]>0)&(a[core]<200)).all()
def stats(v):return dict(min=int(v.min()),median=float(np.median(v)),max=int(v.max()))
rgba=Image.fromarray(a)
rgba.save(out/"tripod-smoke.rgba.png",optimize=True)
crop=(1310,505,1600,895)
def sample(arr, color, bars):
 im=Image.fromarray(arr).crop(crop)
 m=Image.new("RGBA",im.size,color)
 if bars:
  dr=ImageDraw.Draw(m)
  for x in range(0,m.width,18):
   dr.rectangle((x,0,x+8,m.height),fill=(154,182,180,255))
 return Image.alpha_composite(m,im).convert("RGB")
sheet=Image.new("RGB",(1160,424),(20,25,28))
for i,(label,pix,col,bars) in enumerate([
 ("Opaque original insert",base,(38,52,57,255),True),
 ("ImageGen donor: still opaque",donor,(38,52,57,255),True),
 ("Registered smoke: stripe reveal",a,(38,52,57,255),True),
 ("Registered smoke: light matte",a,(196,190,177,255),False)]):
 sheet.paste(sample(pix,col,bars),(290*i,29)); ImageDraw.Draw(sheet).text((290*i+7,8),label,fill=(235,235,230))
sheet.save(out/"comparison.jpg",quality=94)
(out/"measurements.json").write_text(json.dumps(dict(canvas=list(rgba.size),donor_canvas=list(donor.shape[1::-1]),patch=[x0,y0,x1,y1],unchanged_outside=int(np.count_nonzero(~changed)),changed=int(changed.sum()),changed_outside=int(outside.sum()),source_core_alpha=stats(base[core]),raw_donor_core_alpha=stats(donor[core]),variant_core_alpha=stats(a[core]),ring_clear_samples=a[ring].size,hub_opaque_samples=a[hub].size),indent=2)+"\n")
