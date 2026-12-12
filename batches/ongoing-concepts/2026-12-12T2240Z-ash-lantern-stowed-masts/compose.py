from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, label
from pathlib import Path
import numpy as np, json
d=Path(__file__).resolve().parent
p=Image.open(d/'parent.png').convert('RGB')
assert p.size==(1774,887)
ox,oy=899,549
patch=(ox,oy,ox+320,oy+240)
before=p.crop(patch)
generated=Image.open(d/'mast-donor.png').convert('RGB').resize((320,240),Image.Resampling.LANCZOS)
mask=Image.new('L',(320,240))
poly=[(137,5),(179,5),(180,85),(183,111),(181,147),(155,150),(139,129),(128,106),(135,83)]
ImageDraw.Draw(mask).polygon(poly,fill=255)
inside=np.asarray(mask)>0
distance=distance_transform_edt(inside)
blend=np.uint8(np.round(np.clip(distance/5,0,1)*255))
blend[:10]=0
blend[10:78,138:181]=255
m=Image.fromarray(blend)
after=Image.composite(generated,before,m)
altered=p.copy()
altered.paste(after,(ox,oy))
a,b=np.asarray(p),np.asarray(altered)
delta=np.any(a!=b,axis=-1)
support=np.full(delta.shape,False)
support[oy:oy+240,ox:ox+320]=blend>0
assert not np.any(delta & ~support)
assert not np.any(delta[361:559])
assert not np.any(delta[549:789,1084:1219])
def tip(x):
 z=x[oy:oy+132,ox+137:ox+179].max(axis=2)>20
 yy=np.where(z)[0]
 return int(oy+yy.min()) if len(yy) else None
q={'parent_size':list(p.size),'donor_native_size':list(Image.open(d/'mast-donor.png').size),'crop_xyxy':list(patch),'mask_polygon_in_crop':poly,'changed':int(delta.sum()),'outside_mask_changed':int((delta&~support).sum()),'flight_band_rows':[361,559],'flight_band_changed':int(delta[361:559].sum()),'flight_band_max_rgb':int(b[361:559].max()),'amber_lamp_guard_changed':int(delta[549:789,1084:1219].sum()),'highest_mast_native_y_before':tip(a),'highest_mast_native_y_after':tip(b)}
assert q['changed']>0
m.save(d/'mask.png');generated.save(d/'registered.png')
sheet=Image.new('RGB',(640,240));sheet.paste(before);sheet.paste(after,(320,0));sheet.save(d/'crop-compare.jpg',quality=92)
s=Image.new('RGB',(887,888));s.paste(p.resize((887,444)));s.paste(altered.resize((887,444)),(0,444));s.save(d/'map-compare.jpg',quality=91)
(d/'qa.json').write_text(json.dumps(q,indent=2)+'\n')

