from PIL import Image, ImageDraw
from pathlib import Path
from scipy.ndimage import distance_transform_edt
import numpy as np, json, sys
source,donor,fg,out=map(Path,sys.argv[1:])
out.mkdir(exist_ok=True,parents=True)
src=Image.open(source).convert("RGB"); d=Image.open(donor).convert("RGB"); f=Image.open(fg).convert("RGBA")
box=(965,422,1396,666); w,h=431,244
a=np.asarray(src.crop(box)); b=np.asarray(d.resize((w,h),Image.Resampling.LANCZOS))
polygon=[(194,29),(283,32),(282,108),(287,157),(286,180),(282,228),(275,233),(194,233),(191,213),(193,182),(190,162),(198,132),(196,78)]
m=Image.new("L",(w,h)); ImageDraw.Draw(m).polygon(polygon,fill=255)
dist=distance_transform_edt(np.asarray(m)==0)
t=np.clip(1-dist/11,0,1); t=t*t*(3-2*t)
Y,X=np.indices((h,w))
t*=np.clip((Y-23)/6,0,1)*np.clip((243-Y)/16,0,1)
p=np.rint(a*(1-t[...,None])+b*t[...,None]).astype(np.uint8)
dry=Image.fromarray(p)
dry.save(out/"fall-off-crop.png",optimize=True)
rebuilt=src.copy();rebuilt.paste(dry,box[:2]);rebuilt.save(out/"fall-off.png",optimize=True)
ff=f.crop(box)
on=Image.alpha_composite(dry.convert("RGBA"),ff).convert("RGB")
delta=np.any(a!=p,axis=2)
assert not delta[t==0].any()
assert not delta[:,:170].any() and not delta[:,303:].any()
full=np.any(np.asarray(src)!=np.asarray(rebuilt),axis=2)
assert full.sum()==delta.sum()
# Witness contrast: residual vertical hot ridges relative to adjacent columns
def scratches(v):
 q=np.asarray(v).astype(float)[51:144,202:272,:].mean(axis=2)
 return round(float(np.percentile(np.abs(np.diff(q,axis=1)),95)),2)
edge=(dist>=8)&(dist<11)&(t>0)
stats=dict(crop_global_xyxy=box,donor_size=d.size,changed=int(delta.sum()),
 outside_mask=int(delta[t==0].sum()),protected_left_changes=int(delta[:,:170].sum()),protected_right_changes=int(delta[:,303:].sum()),
 wall_column_gradient_p95_rgb=dict(original=scratches(a),repaired=scratches(p),proxy_on=scratches(on)),
 outer_feather_rgb_abs_mean=float(np.abs(p.astype(float)-a)[edge].mean()),
 last_row_changes=int(delta[-1].sum()))
(out/"measurements.json").write_text(json.dumps(stats,indent=2)+"\n")
sheet=Image.new("RGB",(904,566),(20,24,28));d2=ImageDraw.Draw(sheet)
for i,(label,img) in enumerate([("Original",Image.fromarray(a)),("Unconstrained ImageGen donor",Image.fromarray(b)),
 ("Repaired off-state, locked neighbors",dry),("Optional fall overlay, no new reflection",on)]):
 xxx,yyy=i%2*452,i//2*283
 d2.text((xxx+8,yyy+8),label,fill="white");sheet.paste(img,(xxx+10,yyy+24))
sheet.save(out/"comparison.jpg",quality=95)
