from PIL import Image,ImageDraw,ImageFilter
import numpy as np,sys,json
from pathlib import Path
src,donor,screen=map(Image.open,sys.argv[1:])
crop=src.convert('RGB')
donor=donor.convert('RGB')
d=donor.resize(crop.size,Image.Resampling.LANCZOS)
m=Image.new('L',crop.size)
pen=ImageDraw.Draw(m)
pen.polygon([(44,72),(289,2),(292,73),(291,216),(298,219),(298,507),(293,512),(292,647),(303,655),(303,715),(45,657),(42,446),(21,440),(20,374),(43,340)],fill=255)
m=m.filter(ImageFilter.GaussianBlur(5))
a=np.asarray(m).copy()
# Preserve fixed right hinge barrels, left cabinet edge and the lower seam.
rects=[(291,80,322,219),(291,510,324,651),(0,0,15,745),(0,730,360,745)]
prot=np.zeros(a.shape,dtype=bool)
for x,y,x1,y1 in rects: prot[y:y1,x:x1]=True
a[prot]=0
mask=Image.fromarray(a)
repair=Image.composite(d,crop,mask)
repair.save('backing-crop.png',optimize=True);mask.save('repair-mask.png')
fit=screen.convert('RGBA'); assert fit.size==crop.size
on=Image.alpha_composite(repair.convert('RGBA'),fit)
old=np.asarray(crop,dtype=int); off=np.asarray(repair,dtype=int); res=np.asarray(on,dtype=int)[:,:,:3]
changed=np.any(off!=old,axis=2); assert not changed[a==0].any() and not changed[prot].any()
alpha=np.asarray(fit)[:,:,3]
assert not np.any((res!=off)[alpha==0])
def rough(img):
    q=img[230:475,198:219,1].astype(float)
    return round(float(np.abs(np.diff(q,2,axis=0)).mean()),2)
q={'crop_in_scene_xyxy':[1115,15,1475,760],'donor_dimensions':donor.size,'protected_rects_xyxy':rects,'changed_pixels':int(changed.sum()),'outside_patch_changes':0,'fixed_witness_changes':0,'overlay_changes_where_screen_alpha_zero':0,'outer_feather_rgb_mae':round(float(np.abs(off-old)[(a>0)&(a<=32)].mean()),3),'tube_green_vertical_second_difference':{'source':rough(old),'off_clean':rough(off),'screen_fitted':rough(res)}}
Path('qa.json').write_text(json.dumps(q,indent=2)+'\n')
sheet=Image.new('RGB',(1080,783),'#201d1b');draw=ImageDraw.Draw(sheet)
for i,(im,title) in enumerate([(crop,'Pinned crop / baked mesh'),(repair,'Bounded recess / mesh off'),(on,'Re-overlay on the common recess')]):
    sheet.paste(im.convert('RGB'),(i*360,30))
    draw.text((i*360+7,7),title,fill='white')
sheet.save('comparison.jpg',quality=88,optimize=True)
