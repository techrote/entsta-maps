from pathlib import Path
from PIL import Image
from scipy.ndimage import label
import numpy as np,json
W,H=1774,887
d=Path(__file__).resolve().parent
west=Image.open(d/'west.png').convert('RGBA')
east=Image.open(d/'east.png').convert('RGBA')
cuff=Image.open(d/'cuff.png').convert('RGBA')
assert west.size==east.size==(W,H) and cuff.size==(320,190)
e=np.array(east); a=e.copy()
x0,x1,y0,y1=0,36,409,437
ix=np.arange(x0,x1)
f=np.clip((ix-28)/7,0,1)
a[y0:y1,x0:x1,3]=np.uint8(np.round(e[y0:y1,x0:x1,3]*f))
altered=Image.fromarray(a)
patch=altered.crop((x0,y0,x1,y1))
patch.save(d/'pipe-alpha-replace.png')
delta=np.any(a!=e,axis=2)
assert not np.any(delta[:y0]) and not np.any(delta[y1:]) and not np.any(delta[:,x1:])
def map_(east):
 p=Image.new('RGBA',(2*W,H));p.paste(west);p.paste(east,(W,0));p.alpha_composite(cuff,(1614,305));return p
before=map_(east);after=map_(altered)
r=np.asarray(after)[:,:,3]
assert not r[510:609,1750:1798].any()
oc=np.asarray(cuff)[:,:,3]>=64
el=a[305:495,0:160,3]>=64
wl=np.asarray(west)[305:495,1614:1774,3]>=64
l,_=label(oc)
westLabels=set(l[:,:160][oc[:,:160]&wl])-{0}
eastConn=int(np.count_nonzero(np.isin(l[:,160:],list(westLabels))&el))
q={'replacement_rect_east_xyxy':[x0,y0,x1,y1],'pixels_changed':int(delta.sum()),
'east_a64_original_left24':int(np.sum(e[305:495,:24,3]>=64)),
'east_a64_after_left24':int(np.sum(a[305:495,:24,3]>=64)),
'west_anchor_overlap_a64':int((oc[:,:160]&wl).sum()),'east_anchor_overlap_a64':int((oc[:,160:]&el).sum()),
'east_anchor_connected_to_west_through_cuff_a64':eastConn,'empty_aperture_full_strip_xyxy':[1750,510,1798,609],
'changed_outside_replacement':0,'parent_files_changed':0}
assert q['east_a64_after_left24']==0 and eastConn>200
view=Image.new('RGB',(640,380))
for j,clr in enumerate(((14,20,27,255),(234,224,204,255))):
 for k,layered in enumerate((before,after)):
  mip=layered.crop((1614,305,1934,495))
  matte=Image.new('RGBA',mip.size,clr);matte.alpha_composite(mip)
  view.paste(matte.convert('RGB'),(k*320,j*190))
view.save(d/'seam-check.jpg',quality=94)
matte=Image.new('RGBA',after.size,(14,20,27,255));matte.alpha_composite(after);matte.thumbnail((1200,400));matte.convert('RGB').save(d/'whole.jpg',quality=90)
(d/'qa.json').write_text(json.dumps(q,indent=2)+'\n')
print(q)

