from PIL import Image, ImageDraw
from pathlib import Path
import numpy as np, json, sys
src,donor,out=map(Path,sys.argv[1:4])
base=Image.open(src).convert('RGBA')
crop_box=(825,380,1205,780)
crop=base.crop(crop_box)
raw=Image.open(donor)
assert raw.mode=='RGBA'
alpha=np.asarray(raw)[:,:,3]
ys,xs=np.where(alpha>=128)
box=(int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1)
# Source lid hull in native crop; preserve stationary barrels on the right.
target=(128,23,333,351)
fit=raw.crop(box).resize((target[2]-target[0],target[3]-target[1]),Image.Resampling.LANCZOS)
plate=Image.new('RGBA',base.size)
plate.paste(fit,(crop_box[0]+target[0],crop_box[1]+target[1]))
plate.save(out/'lid-registered.png',optimize=True)
donor_marks=np.array([[976,345],[976,432],[977,781],[978,873]])
scene_marks=np.array([[315,100],[315,123],[315,219],[315,245]])
p=(donor_marks-np.array(box[:2]))*np.array(fit.size)/np.array([box[2]-box[0],box[3]-box[1]])+target[:2]
errs=np.linalg.norm(p-scene_marks,axis=1)
rgb=np.asarray(crop)[:,:,:3].astype(float)
sil=plate.crop(crop_box)
reg=np.asarray(sil)
comp=Image.alpha_composite(crop,sil)
over=np.asarray(comp)
stat=np.max(abs(over[:,:,:3].astype(float)-rgb),axis=2)
metrics={'source_crop_xyxy':crop_box,'native_sprite_xyxy_in_crop':target,'donor_size':raw.size,'donor_alpha128_box':box,'alpha_pixels_ge':{str(v):int((reg[:,:,3]>=v).sum()) for v in (1,16,128,250,255)},'alpha0_crop':int((reg[:,:,3]==0).sum()),'hinge_screw_manual_residual_px':[round(float(x),2) for x in errs],'rgb_mae_on_opaque_overlap_0_255':round(float(abs(over[:,:,:3].astype(float)-rgb)[reg[:,:,3]>=250].mean()),2),'diff_pixels_outside_sprite':int(((stat>0)&(reg[:,:,3]==0)).sum())}
assert metrics['diff_pixels_outside_sprite']==0 and metrics['alpha0_crop']>0
(out/'qa.json').write_text(json.dumps(metrics,indent=2)+'\n')
thumb=Image.new('RGB',(4*380,426),'#191c22');draw=ImageDraw.Draw(thumb)
for i,(im,label) in enumerate([(crop,'Source crop'),(Image.alpha_composite(Image.new('RGBA',crop.size,'#25262c'),sil),'Lid / charcoal'),(Image.alpha_composite(Image.new('RGBA',crop.size,'#ebdfd0'),sil),'Lid / bone'),(comp,'Overlay on source (not clean backing)')]):
    thumb.paste(im.convert('RGB'),(i*380,26));draw.text((i*380+9,7),label,fill='#ffffff')
thumb.save(out/'comparison.jpg',quality=88,optimize=True)
