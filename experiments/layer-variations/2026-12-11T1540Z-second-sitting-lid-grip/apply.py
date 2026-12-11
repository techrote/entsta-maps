from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,sys,json
lid,back,raw,out=map(Path,sys.argv[1:])
plate=Image.open(lid).convert('RGBA')
background=Image.open(back).convert('RGBA')
donor=Image.open(raw).convert('RGB')
box=(825,380,1205,780)
sprite=plate.crop(box)
donor_rgb=np.asarray(donor.resize(sprite.size,Image.Resampling.LANCZOS),dtype=float)
src=np.asarray(sprite)
m=Image.new('L',sprite.size)
pen=ImageDraw.Draw(m)
pen.polygon([(210,186),(213,165),(228,154),(255,154),(269,160),(275,174),(273,185),(281,193),(281,207),(269,216),(217,215),(209,208)],fill=255)
m=m.filter(ImageFilter.GaussianBlur(3))
mask=np.asarray(m).copy()
mask[src[:,:,3]<250]=0
a=mask[:,:,None]/255
inside=(slice(177,184),slice(232,252))
# Match paint in the grip opening; keep the same alpha carrier.
delta=np.median((src[:,:,:3].astype(float)-donor_rgb)[inside].reshape(-1,3),axis=0)
blend=np.uint8(np.clip((1-a)*src[:,:,:3]+a*(donor_rgb+delta),0,255).round())
variant=np.dstack((blend,src[:,:,3]))
v=Image.fromarray(variant,'RGBA')
full=plate.copy()
full.paste(v,box[:2])
full.save(out/'lid-with-handle.png',optimize=True)
Image.fromarray(mask).save(out/'handle-mask.png')
old=Image.alpha_composite(background,sprite)
new=Image.alpha_composite(background,v)
diff=np.any(np.asarray(old)!=np.asarray(new),axis=2)
assert np.array_equal(np.asarray(plate)[:,:,3],np.asarray(full)[:,:,3])
assert not diff[mask==0].any()
support=np.where(diff)
stats={'source_crop_xyxy':box,'donor_dimensions':donor.size,'output_dimensions':full.size,'alpha_changes':0,'changed_composite_pixels':int(diff.sum()),'off_patch_changes':int(diff[mask==0].sum()),'composite_diff_xyxy_crop':[int(support[1].min()),int(support[0].min()),int(support[1].max()+1),int(support[0].max()+1)],'feather_rgb_mae':round(float(np.abs(np.asarray(old,dtype=float)-np.asarray(new,dtype=float))[(mask>0)&(mask<=32),:3].mean()),3),'paint_match_rgb_offset':delta.tolist()}
(out/'qa.json').write_text(json.dumps(stats,indent=2)+'\n')
cmp=Image.new('RGB',(1140,425),'#201a1d')
draw=ImageDraw.Draw(cmp)
for i,(im,title) in enumerate([(old,'Existing cutout'),(new,'Raised grip / same backing'),(new.crop((185,130,310,255)).resize((380,380),Image.Resampling.LANCZOS),'Detail / grip opening and contact')]):
    cmp.paste(im.convert('RGB'),(i*380,25))
    draw.text((i*380+9,6),title,fill='white')
cmp.save(out/'comparison.jpg',quality=89,optimize=True)
