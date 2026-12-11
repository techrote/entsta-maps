from PIL import Image, ImageFilter
import numpy as np
import json
from pathlib import Path
p=Path('.')
box=(882,323,1210,712)
src=Image.open('source.png').convert('RGB').crop(box)
leaf=Image.open('door-layer.png').convert('RGBA').crop(box)
raw=Image.open('donor.png').convert('RGB')
# Register to the exact source crop; tone donor only within the aperture.
donor=raw.resize(src.size,Image.Resampling.LANCZOS)
support=leaf.getchannel('A').point(lambda x: 255 if x>=16 else 0)
wide=support.filter(ImageFilter.MaxFilter(5))
mask=wide.filter(ImageFilter.GaussianBlur(.6))
m=np.array(mask)
# Clip to the leaf footprint plus a 2px seam allowance; never touch frame hardware.
y,x=np.indices(m.shape)
m[(np.asarray(wide)==0)|(x<55)|(x>=281)|(y<33)|(y>=367)]=0
mask=Image.fromarray(m)
back=Image.composite(donor,src,mask)
back.save('recess-crop.png',optimize=True)
mask.save('recess-mask.png',optimize=True)
orig=np.array(src).astype(np.int16); out=np.array(back).astype(np.int16)
diff=np.abs(out-orig)
diffim=Image.fromarray(np.clip(diff.max(2)*2,0,255).astype(np.uint8))
diffim.save('difference.png',optimize=True)
def over(bg,shift):
 l=Image.new('RGBA',src.size);l.paste(leaf,(0,-shift)); return Image.alpha_composite(bg.convert('RGBA'),l).convert('RGB')
ims=(src,back,over(back,0),over(back,26),over(Image.new('RGB',src.size,(15,21,31)),26),over(Image.new('RGB',src.size,(213,210,200)),26))
proof=Image.new('RGB',(src.width*3,src.height*2))
for i,im in enumerate(ims): proof.paste(im,((i%3)*src.width,(i//3)*src.height))
proof.save('proof.jpg',quality=90,optimize=True)
yy,xx=np.nonzero(m)
low=out[328:360,95:237].mean((0,1));high=out[96:138,95:237].mean((0,1))
stats={'crop':box,'crop_size':src.size,'raw_donor_size':raw.size,'support_bounds':[int(xx.min()),int(yy.min()),int(xx.max()+1),int(yy.max()+1)],'changed_pixels':int(np.any(diff,axis=2).sum()),'outside_pixels':int((m==0).sum()),'outside_changes':int(np.any(diff,axis=2)[m==0].sum()),'feather_pixels':int(((m>0)&(m<255)).sum()),'core_pixels':int((m==255).sum()),'floor_rgb':low.round(2).tolist(),'upper_recess_rgb':high.round(2).tolist(),'inspection_shift':26,'caveat':'The shift is a diagnostic, not a motion/occlusion model. Same-pose previous donor leaf still has grip mismatch.'}
assert not stats['outside_changes']
Path('qa.json').write_text(json.dumps(stats,indent=2)+'\n')
print(json.dumps(stats))
