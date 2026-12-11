from PIL import Image,ImageDraw,ImageFilter
import numpy as np,sys,json
from pathlib import Path
src,raw,out=map(Path,sys.argv[1:])
box=(825,380,1205,780)
base=Image.open(src).convert('RGB')
crop=base.crop(box)
donor=Image.open(raw).convert('RGB')
d=donor.resize(crop.size,Image.Resampling.LANCZOS)
mask=Image.new('L',crop.size)
ImageDraw.Draw(mask).polygon([(119,115),(149,70),(169,49),(202,26),(251,17),(314,17),(331,29),(332,88),(328,91),(328,145),(332,148),(332,209),(327,212),(327,270),(336,275),(342,350),(315,373),(266,386),(208,380),(162,354),(123,317),(105,278),(103,222),(109,167)],fill=255)
mask=mask.filter(ImageFilter.GaussianBlur(5))
a=np.array(mask)
# Restore fully protected rectangles for stationary caps and left pipe/letterless floor witnesses.
protection=[(332,93,354,145),(331,213,356,271),(48,140,101,255),(0,0,106,64)]
protect=np.zeros(a.shape,dtype=bool)
for x,y,x1,y1 in protection: protect[y:y1,x:x1]=True
a[protect]=0
# Match donor warm floor to source via the visible top-right floor outside the target.
n=np.asarray(d,dtype=float)
o=np.asarray(crop,dtype=float)
floor=(slice(38,78),slice(342,373))
delta=np.median((o-n)[floor].reshape(-1,3),axis=0)
weight=np.clip((n.mean(axis=2)-45)/70,0,1)[:,:,None]
d=Image.fromarray(np.uint8(np.clip(n+weight*delta,0,255).round()))
m=Image.fromarray(a)
repair=Image.composite(d,crop,m)
full=base.copy()
full.paste(repair,box[:2])
repair.save(out/'backing-crop.png',optimize=True)
m.save(out/'patch-mask.png')
delta2=np.abs(np.asarray(repair,dtype=int)-o)
changed=np.any(delta2>0,axis=2)
full_changed=np.any(np.asarray(full)!=np.asarray(base),axis=2)
assert not changed[a==0].any() and not changed[protect].any() and int(changed.sum())==int(full_changed.sum())
qa={'crop_xyxy':box,'donor_dimensions':donor.size,'fixed_regions_xyxy_crop':protection,'changed_pixels':int(changed.sum()),'outside_mask_changed':int(changed[a==0].sum()),'protected_changed':int(changed[protect].sum()),'outer_feather_rgb_mae':round(float(delta2[(a>0)&(a<=32)].mean()),3),'floor_match_rgb_offset':delta.tolist()}
(out/'qa.json').write_text(json.dumps(qa,indent=2)+'\n')
lidp=out/'lid.png'
compare=Image.new('RGB',(380*4,428),'#1a1b21')
layout=[(crop,'Pinned crop'),(d,'Resampled donor'),(repair,'Masked lid-off backing'),(repair,'Re-overlay unavailable')]
if lidp.exists():
    lid=Image.open(lidp).convert('RGBA').crop(box)
    layout[-1]=(Image.alpha_composite(repair.convert('RGBA'),lid).convert('RGB'),'Fixed-view overlay / no restored shadow')
draw=ImageDraw.Draw(compare)
for i,(im,label) in enumerate(layout):
    compare.paste(im,(380*i,28))
    draw.text((380*i+8,7),label,fill='white')
compare.save(out/'comparison.jpg',quality=87,optimize=True)
