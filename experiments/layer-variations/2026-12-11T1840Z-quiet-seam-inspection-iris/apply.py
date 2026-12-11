import json
from PIL import Image
import numpy as np

base=Image.open('backing.png').convert('RGB')
base_mask=np.array(Image.open('parent-mask.png').convert('L'))
raw=Image.open('donor.png').convert('RGB')
donor=raw.resize(base.size,Image.Resampling.LANCZOS)
y,x=np.indices(base_mask.shape)
r=np.sqrt(((x-164)/57.)**2+((y-192)/60.)**2)
mask=np.uint8(np.clip((1-r)/.17,0,1)*255)
assert not np.any((mask>0)&(base_mask<255))
alpha=Image.fromarray(mask)
out=Image.composite(donor,base,alpha)
out.save('iris-on-backing.png',optimize=True)
alpha.save('iris-mask.png',optimize=True)
d=np.asarray(out).astype(int)-np.asarray(base).astype(int)
ch=np.any(d!=0,axis=2)
stats={'crop_origin':[882,323],'crop_dimensions':base.size,'donor_dimensions':raw.size,'patch_center':[164,192],'patch_ellipse_radii':[57,60],'changed_pixels':int(ch.sum()),'outside_patch_changes':int(np.sum(ch&(mask==0))),'outside_parent_aperture_changes':int(np.sum(ch&(base_mask!=255))),'changed_pixels_floor_y312_plus':int(ch[312:].sum()),'variant':'closed inspection iris, decorative alternate backing, no open iris or motion'}
assert stats['outside_patch_changes']==stats['outside_parent_aperture_changes']==stats['changed_pixels_floor_y312_plus']==0
proof=Image.new('RGB',(656,389));proof.paste(base,(0,0));proof.paste(out,(328,0));proof.save('before-after.jpg',quality=92,optimize=True)
open('qa.json','w').write(json.dumps(stats,indent=2)+'\n');print(stats)
