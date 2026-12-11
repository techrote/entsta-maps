from PIL import Image, ImageDraw
import numpy as np, sys, json
from pathlib import Path
from scipy.ndimage import distance_transform_edt
s,d,o=map(Path,sys.argv[1:]);o.mkdir(exist_ok=True,parents=True)
src=Image.open(s).convert('RGB'); donor=Image.open(d).convert('RGB')
bounds=(0,565,800,941); W,H=800,376
a=np.asarray(src.crop(bounds)); b=np.asarray(donor.resize((W,H),Image.Resampling.LANCZOS))
# Enclose stand, whole boom/wire assembly, all shoes, cast shadow and loose ground cable.
poly=[(0,331),(72,303),(39,260),(128,249),(167,211),(164,188),(204,164),(228,113),(354,71),(560,65),(595,74),(605,127),(617,228),(526,239),(607,274),(503,308),(403,329),(389,349),(202,360),(90,341),(0,360)]
mk=Image.new('L',(W,H)); ImageDraw.Draw(mk).polygon(poly,fill=255)
core=np.asarray(mk)>0
dist=distance_transform_edt(~core)
t=np.clip(1-dist/15,0,1);t=t*t*(3-2*t)
# A ceiling guard avoids the top walkway; right part of walkway reaches lower in the crop.
yy,xx=np.indices((H,W))
guard=np.interp(xx,[0,200,475,640,800],[52,49,59,81,127])
t*=np.clip((yy-guard)/7,0,1)
patch=np.rint(a.astype(float)*(1-t[...,None])+b*t[...,None]).astype('uint8')
result=src.copy(); result.paste(Image.fromarray(patch),bounds[:2])
result.save(o/'crane-off.png',optimize=True)
Image.fromarray(patch).save(o/'crane-off-crop.png',optimize=True)
support=Image.fromarray(np.rint(t*255).astype('uint8')); support.save(o/'patch-coverage.png',optimize=True)
change=np.any(patch!=a,axis=2)
fullchange=np.any(np.asarray(result)!=np.asarray(src),axis=2)
assert not change[t==0].any() and not fullchange[:565].any() and not fullchange[:,800:].any()
assert not change[yy<=guard].any()
sheet=Image.new('RGB',(1200,620),(22,27,30));dd=ImageDraw.Draw(sheet)
for j,(title,img) in enumerate([
 ('Before: source crop', Image.fromarray(a)),
 ('After: registered local reconstruction', Image.fromarray(patch)),
 ('ImageGen donor resampled to witnessed crop',Image.fromarray(b)),
 ('Coverage policy: white replaces, black preserves',support.convert('RGB'))]):
  x,y=(j%2)*600,(j//2)*310
  dd.text((x+12,y+12),title,fill='white')
  sheet.paste(img.resize((576,271),Image.Resampling.LANCZOS),(x+12,y+28))
sheet.save(o/'comparison.jpg',quality=94)
diff=np.asarray(patch).astype(float)-a
feather=(t>0)&(t<1)
edge=(dist>=11)&(dist<15)&feather
stats=dict(source_size=src.size,donor_size=donor.size,patch_coordinates_xyxy=bounds,polygon_local_xy=poly,
 changed_pixels=int(change.sum()),outside_support_changes=int(change[t==0].sum()),
 protected_walkway_changes=int(change[yy<=guard].sum()),feather_pixels=int(feather.sum()),
 outer_feather_rgb_mean_abs=float(np.abs(diff[edge]).mean()),
 outer_feather_rgb_p95=float(np.percentile(np.abs(diff[edge]),95)),
 donor_unconstrained_crop_rgb_mean_abs=float(np.abs(b.astype(float)-a)[t==0].mean()))
(o/'measurements.json').write_text(json.dumps(stats,indent=2)+'\n')
