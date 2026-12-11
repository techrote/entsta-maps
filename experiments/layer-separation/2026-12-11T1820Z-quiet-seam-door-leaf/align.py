from PIL import Image
import json
import numpy as np
import sys
from pathlib import Path

p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
src=Image.open(p/'source.png').convert('RGB')
crop_box=(882,323,1210,712)
fit_box=(56,34,280,365)
crop=src.crop(crop_box)
donor=Image.open(p/'leaf-native.png')
assert donor.mode=='RGBA'
a=np.array(donor)
raw=a[:,:,3].copy()
ys,xs=np.nonzero(raw>16)
bbox=tuple(int(v) for v in (xs.min(),ys.min(),xs.max()+1,ys.max()+1))
a[:,:,3]=np.where(raw<=16,0,np.where(raw>=240,255,raw))
im=Image.fromarray(a).crop(bbox).resize((fit_box[2]-fit_box[0],fit_box[3]-fit_box[1]),Image.Resampling.LANCZOS)
frag=np.array(im)
frag[:,:,3]=np.where(frag[:,:,3]<=8,0,np.where(frag[:,:,3]>=245,255,frag[:,:,3]))
im=Image.fromarray(frag)
layer=Image.new('RGBA',src.size); layer.paste(im,(crop_box[0]+fit_box[0],crop_box[1]+fit_box[1]))
layer.save(p/'door-layer.png',optimize=True)
acrop=layer.crop(crop_box)
overlay=Image.alpha_composite(crop.convert('RGBA'),acrop).convert('RGB')
checker=np.full((crop.height,crop.width,3),0,np.uint8)
yy,xx=np.indices(checker.shape[:2]); checker[:]=np.where(((xx//16+yy//16)%2)[:,:,None],100,170)
on_check=Image.alpha_composite(Image.fromarray(checker).convert('RGBA'),acrop).convert('RGB')
proof=Image.new('RGB',(crop.width*3,crop.height))
for i,m in enumerate((crop,on_check,overlay)):proof.paste(m,(crop.width*i,0))
proof.save(p/'comparison.jpg',quality=92)
r=np.asarray(crop).astype(np.int16)
v=np.asarray(overlay).astype(np.int16)
aa=np.asarray(acrop)[:,:,3]
mask=aa>0
# Weighted centre of brass patches around independently selected joint witness windows.
witness=[]
for x0,y0,x1,y1 in [(223,100,275,145),(223,235,275,283)]:
 def centroid(m):
  q=m[y0:y1,x0:x1]; red,green,blue=q.transpose(2,0,1)
  weight=np.maximum(0,red-blue-34)*np.maximum(0,red-120)
  yy,xx=np.indices(weight.shape)
  assert weight.sum()>0
  return (float((weight*xx).sum()/weight.sum()+x0),float((weight*yy).sum()/weight.sum()+y0))
 a0,a1=centroid(r),centroid(v)
 witness.append({'source':a0,'overlaid':a1,'shift_px':float(np.linalg.norm(np.subtract(a0,a1)))})
def stats(data):
 return {key:int(value) for key,value in [('transparent',np.sum(data==0)),('partial',np.sum((data>0)&(data<255))),('opaque',np.sum(data==255))]}
qa={'plate_size':src.size,'crop_box':crop_box,'fit_box_crop_coordinates':fit_box,'donor_size':donor.size,'donor_bbox_alpha_gt16':bbox,'donor_alpha':stats(raw),'layer_alpha':stats(np.asarray(layer)[:,:,3]),'handle_witnesses':witness,'interior_rgb_mae':float(np.abs(v-r)[aa==255].mean()),'changed_pixels_outside_mask':int(np.any(v!=r,axis=2)[~mask].sum()),'comparison':'Overlay over original baked door only; no separate clean backing or seal claim.'}
(p/'qa.json').write_text(json.dumps(qa,indent=2)+'\n')
print(json.dumps(qa))
