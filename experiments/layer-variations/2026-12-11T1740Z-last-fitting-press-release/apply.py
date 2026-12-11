from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json,sys
from pathlib import Path
base=Image.open(sys.argv[1]).convert('RGB')
raw=Image.open(sys.argv[2]).convert('RGB')
donor=raw.resize(base.size,Image.Resampling.LANCZOS)
m=Image.new('L',base.size)
ImageDraw.Draw(m).polygon([(105,99),(207,98),(225,105),(229,185),(218,230),(217,254),(210,259),(110,259),(105,250),(105,228),(95,195),(96,133)],fill=255)
m=m.filter(ImageFilter.GaussianBlur(4))
a=np.asarray(m).copy()
a[:98,:]=0; a[260:,:]=0; a[:,245:]=0; a[:,:91]=0
crop=Image.composite(donor,base,Image.fromarray(a))
crop.save('released-crop.png',optimize=True);Image.fromarray(a).save('local-mask.png')
delta=np.abs(np.array(crop,dtype=int)-np.array(base,dtype=int))
diff=np.any(delta>0,axis=2)
assert not diff[a==0].any() and not diff[260:,:].any() and not diff[:98,:].any() and not diff[:,245:].any()
z=np.where(diff)
q={'source_crop_xyxy':[730,275,1115,603],'source_crop_dimensions':base.size,'donor_dimensions':raw.size,'changed_pixels':int(diff.sum()),'changed_bounds_xyxy_local':[int(z[1].min()),int(z[0].min()),int(z[1].max()+1),int(z[0].max()+1)],'outside_mask_changed':0,'lower_sleeve_rows_260_onward_changed':0,'fixed_top_rows_below_98_changed':0,'fixed_right_column_245_onward_changed':0,'outer_feather_mean_rgb_error':round(float(delta[(a>0)&(a<=32)].mean()),3)}
Path('qa.json').write_text(json.dumps(q,indent=2)+'\n')
sheet=Image.new('RGB',(3*385,360),'#19171c');draw=ImageDraw.Draw(sheet)
for i,(im,t) in enumerate([(base,'Pinned near-contact pose'),(donor,'Raw released donor'),(crop,'Bounded released pose')]):
    sheet.paste(im,(i*385,28));draw.text((i*385+8,7),t,fill='white')
sheet.save('comparison.jpg',quality=89,optimize=True)
