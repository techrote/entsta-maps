from PIL import Image, ImageDraw
import numpy as np,json,sys
W=1774
a,b=[Image.open(p).convert('RGBA') for p in ('west.png','east.png')]
assert a.size==b.size==(W,887)
raw=Image.open(sys.argv[1]); assert raw.mode=='RGBA'
raw_alpha=np.asarray(raw.getchannel('A'))
bbox=raw.getchannel('A').point(lambda p:255 if p>=16 else 0).getbbox()
assert bbox and np.mean(raw_alpha==0)>.15
crop=raw.crop(bbox)
west,east=[np.asarray(i.getchannel('A'))>=64 for i in (a,b)]
base=Image.new('RGBA',(320,190));base.paste(a.crop((W-160,305,W,495)),(0,0));base.paste(b.crop((0,305,160,495)),(160,0))
base_a=np.asarray(base.getchannel('A'))
Y,X=np.mgrid[:190,:320]
win_w=(X>=138)&(X<160)&(Y>=34)&(Y<61)
win_e=(X>=160)&(X<251)&(Y>=96)&(Y<134)
mask_top=(Y<33)
best=None
for ww in range(96,126,4):
 for hh in range(92,114,4):
  scaled=crop.resize((ww,hh),Image.Resampling.LANCZOS)
  alpha=np.asarray(scaled.getchannel('A'))
  for x in range(133,152,3):
   for y in range(34,53,3):
    check=np.zeros_like(base_a)
    check[y:y+hh,x:x+ww]=alpha
    mat=check>=64
    west_n=np.count_nonzero(mat&win_w&(base_a>=64));east_n=np.count_nonzero(mat&win_e&(base_a>=64))
    nuisance=np.count_nonzero(mat&(base_a>=64)&~(win_w|win_e))
    seam=np.count_nonzero(mat[:,159:161])
    if not seam:continue
    score=min(west_n,240)*2+min(east_n,430)-3*nuisance
    if best is None or score>best[0]:best=(score,x,y,scaled,west_n,east_n,nuisance,check)
assert best
_,x,y,frag,wn,en,bad,mask=best
assert not np.any(mask[mask_top])
overlay=Image.new('RGBA',base.size);overlay.paste(frag,(x,y))
overlay.save('connector-local.png')
def spans(a):
 v=np.all(a[:,136:184],axis=1)
 cuts=np.where(np.diff(np.r_[False,v,False].astype(np.int8)))[0].reshape(-1,2)
 return sorted([(int(a+305),int(b+305)) for a,b in cuts],key=lambda p:p[1]-p[0],reverse=True)
prev=Image.new('RGB',(640,380))
for k,bg in enumerate(((17,23,31),(232,225,211))):
 under=Image.alpha_composite(Image.new('RGBA',base.size,(*bg,255)),base)
 prev.paste(under.convert('RGB'),(0,190*k))
 prev.paste(Image.alpha_composite(under,overlay).convert('RGB'),(320,190*k))
prev.save('before-after.jpg',quality=93)
merged=Image.alpha_composite(base,overlay)
results={'donor_alpha_zero':float(np.mean(raw_alpha==0)),'donor_alpha_fractional':float(np.mean((raw_alpha>0)&(raw_alpha<255))),'donor_bbox_alpha_16_xyxy':bbox,
 'overlay_origin_map_xy':[W-160,305],'sprite_offset_in_overlay_xy':[x,y],'sprite_dimensions':frag.size,
 'west_anchor_overlap_a64':wn,'east_anchor_overlap_a64':en,'non_anchor_overlap_a64':bad,
 'seam_span_samples_crop_before':spans(base_a==0),'seam_span_samples_crop_after':spans(np.asarray(merged.getchannel('A'))==0),
 'source_changes':0,'pixels_placed_above_y338':0,'crop_qa_only':True}
from collections import deque
available=mask>=64
seed=available&win_w&(base_a>=64)
q=deque(map(tuple,np.argwhere(seed)));seen=seed.copy()
while q:
 y0,x0=q.popleft()
 for yy,xx in ((y0-1,x0),(y0+1,x0),(y0,x0-1),(y0,x0+1)):
  if 0<=yy<190 and 0<=xx<320 and available[yy,xx] and not seen[yy,xx]:
   seen[yy,xx]=True;q.append((yy,xx))
results['east_anchor_connected_to_west_in_overlay_only']=int(np.count_nonzero(seen&win_e&(base_a>=64)))
full=Image.new('RGBA',(W*2,887));full.paste(a,(0,0));full.paste(b,(W,0))
def full_spans(img):
 v=np.all(np.asarray(img.getchannel('A'))[:,W-24:W+24]==0,axis=1)
 cuts=np.where(np.diff(np.r_[False,v,False].astype(np.int8)))[0].reshape(-1,2)
 return sorted(cuts.tolist(),key=lambda p:p[1]-p[0],reverse=True)[:3]
results['full_strict_before']=full_spans(full)
full.alpha_composite(overlay,(W-160,305))
results['full_strict_after']=full_spans(full)
small=Image.alpha_composite(Image.new('RGBA',full.size,(17,23,31,255)),full)
small.thumbnail((1500,410));small.convert('RGB').save('whole-map-preview.jpg',quality=88)
open('qc.json','w').write(json.dumps(results,indent=2,default=int)+'\n')
