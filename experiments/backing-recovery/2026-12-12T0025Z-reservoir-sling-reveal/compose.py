from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import json
from pathlib import Path
x0,y0,w,h=0,650,180,220
src=Image.open('source.png').convert('RGB')
plate=Image.open('plate.png').convert('RGB')
donor0=Image.open('donor.png').convert('RGB')
donor=donor0.resize((w,h),Image.Resampling.LANCZOS)
assert np.array_equal(np.array(src),np.array(plate.crop((x0,y0,x0+w,y0+h))))
# Bound the painted reveal with the author's source outline, not the drifted
# replacement alpha. Keep the interior hole and fixed upper attachment original.
outer=[(9,69),(27,69),(30,104),(33,124),(37,140),(45,158),(56,173),(65,176),(75,169),(85,156),(93,136),(97,114),(99,87),(100,68),(122,68),(120,102),(116,132),(109,158),(99,181),(85,198),(72,207),(54,208),(39,201),(30,189),(20,172),(16,151),(11,128),(9,100)]
hole=[(27,75),(100,75),(97,113),(93,136),(84,153),(74,166),(64,173),(55,169),(45,157),(38,139),(33,120),(29,98)]
m=Image.new('L',(w,h));d=ImageDraw.Draw(m);d.polygon(outer,fill=255);d.polygon(hole,fill=0)
m=m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.35))
arr=np.array(m); arr[:71]=0; arr[105,60]=0
m=Image.fromarray(arr);patch=donor.convert('RGBA');patch.putalpha(m);patch.save('reveal-patch.rgba.png')
new=Image.alpha_composite(src.convert('RGBA'),patch).convert('RGB')
new.save('registered-backing-crop.png')
full=plate.copy();full.paste(new,(x0,y0))
a,b=np.array(plate),np.array(full)
support=np.zeros(a.shape[:2],bool);support[y0:y0+h,x0:x0+w]=arr>0
changed=np.any(a!=b,axis=2)
assert not np.any(changed&~support)
assert np.array_equal(np.array(src)[:71],np.array(new)[:71])
assert arr[105,60]==0 and np.array_equal(np.array(src)[105,60],np.array(new)[105,60])
sl=Image.open('sling.rgba.png').convert('RGBA')
preview=[src,new,Image.alpha_composite(new.convert('RGBA'),sl).convert('RGB')]
out=Image.new('RGB',(w*3+12,h),(8,8,8))
for i,img in enumerate(preview):out.paste(img,(i*(w+6),0))
out.save('source-reveal-fitted.png')
res={'canvas':[1774,887],'origin':[x0,y0],'crop':[w,h],'donor_size':donor0.size,
     'changed_pixels':int(changed.sum()),'outside_changes':int((changed&~support).sum()),'support_pixels':int(support.sum()),
     'protected_upper_rows_native_local':[0,71],'protected_hole_witness_local':[60,105],
     'outer_polygon':outer,'inner_polygon':hole,'mask_dilation_px':2,'mask_blur_sigma_px':1.35,'installation':'crop proof only, not transform or occlusion qualification'}
Path('qa.json').write_text(json.dumps(res,indent=2)+'\n')
print(res['changed_pixels'],res['support_pixels'])
