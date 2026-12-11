from PIL import Image, ImageDraw
import numpy as np, sys, json
from pathlib import Path
base, donor, out = map(Path, sys.argv[1:])
out.mkdir(parents=True,exist_ok=True)
src=Image.open(base).convert("RGB")
d=Image.open(donor).convert("RGBA")
da=np.asarray(d)[...,3]
region=(912,133,1253,755); offset=(1165,451); extent=(78,135)
q=np.array(d.crop(region))
alpha=q[...,3].astype(float)
# Remove sub-8-alpha fringe and restore the original value once alpha reaches 24.
t=np.clip((alpha-7)/17,0,1)
q[...,3]=np.rint(alpha*t).astype('uint8')
q[q[...,3]==0]=0
fx=Image.fromarray(q).resize(extent,Image.Resampling.BOX)
c=Image.new("RGBA",src.size);c.paste(fx,offset)
c.save(out/"condensate.rgba.png",optimize=True)
measure=np.asarray(fx)[...,3]
main=np.s_[14:112,7:70]
f=measure[main]
def bbox(a,k):
 y,x=np.where(a>=k)
 return {"count":int(x.size),"bbox_xyxy":[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)] if x.size else []}
assert (f>8).any() and (f==0).any() and not (measure>=250).any()
sheet=Image.new("RGB",(1050,438),(21,24,29));draw=ImageDraw.Draw(sheet)
ref=src.crop((965,422,1396,600))
sheet.paste(ref.resize((574,237),Image.Resampling.LANCZOS),(10,38))
draw.text((10,13),"Source crop (right-middle condensate, not a clean backing)",fill="white")
for i,(label,fill) in enumerate([("Aligned FX - dark matte",(32,24,42,255)),("Aligned FX - light matte",(195,185,174,255))]):
 tile=Image.new("RGBA",extent,fill)
 im=Image.alpha_composite(tile,fx).convert("RGB").resize((156,270),Image.Resampling.NEAREST)
 x=635+i*190
 draw.text((x,13),label,fill="white");sheet.paste(im,(x,38))
draw.text((10,344),"The raw donor was about four times larger; this is an endpoint fit, not matched strands.",fill="white")
draw.text((10,365),"The source waterfall, splash and reflection are still baked in. Do not overlay the replacement on them.",fill="white")
draw.text((10,386),"Tails are softly antialiased. On a bright backing, the tint remains visible without an opaque boundary.",fill="white")
sheet.save(out/"comparison.jpg",quality=94)
(out/"measurements.json").write_text(json.dumps(dict(source_size=src.size,donor_size=d.size,
 local_original_witness_crop=[965,422,1396,600],raw_donor_crop=region,aligned_offset=offset,aligned_extent=extent,
 alpha_raw={str(k):bbox(da,k) for k in [1,16,64,128,250]},alpha_selected={str(k):bbox(measure,k) for k in [1,16,64,128,250]},
 interior_area=int(f.size),interior_zero=int((f==0).sum()),interior_alpha_8_to_239=int(((f>=8)&(f<=239)).sum())),indent=2)+"\n")
