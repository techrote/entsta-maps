from PIL import Image,ImageDraw
import json,numpy as np,hashlib
from pathlib import Path
p=Image.open('ash-lantern-loom.png').convert('RGB')
# Picks along the foreground reel; visible upstream coupler remains fixed, behind the rim.
bounds=(253,146,438,330)
# Global native pixels; source preview at y offset 44 from the native canvas.
verts=[(281,165),(295,160),(310,163),(319,171),(326,182),(380,185),
 (385,176),(398,167),(408,172),(420,188),(428,205),(432,226),(434,248),(430,277),
 (422,299),(411,315),(398,319),(387,312),(380,305),(323,305),(317,312),(306,320),
 (293,327),(284,324),(275,314),(268,301),(261,283),(257,265),(262,252),(269,250),
 (274,242),(273,229),(264,221),(260,210),(263,198),(268,180)]
w,h=bounds[2]-bounds[0],bounds[3]-bounds[1]
S=8;m=Image.new('L',(w*S,h*S));ImageDraw.Draw(m).polygon([((x-bounds[0])*S,(y-bounds[1])*S) for x,y in verts],fill=255)
m=m.resize((w,h),Image.Resampling.BOX)
crop=p.crop(bounds);v=np.asarray(m); rgb=np.array(crop); rgb[v==0]=0
cut=Image.fromarray(np.dstack((rgb,v)),'RGBA');cut.save('reel-only.png')
q=np.asarray(crop)
assert np.array_equal(rgb[v==255],q[v==255]) and not np.any(rgb[v==0])
qa=Image.new('RGB',(w*3,h))
qa.paste(crop,(0,0))
for i,B in enumerate(((18,25,30),(224,217,206)),1):
 nz=Image.alpha_composite(Image.new('RGBA',(w,h),(*B,255)),cut);qa.paste(nz.convert('RGB'),(w*i,0))
qa.resize((w*6,h*2),Image.Resampling.NEAREST).save('layer-edge.jpg',quality=94)
Path('cutout.json').write_text(json.dumps({'native_plate':p.size,'origin':bounds[:2],'crop_size':[w,h],'vertices_source_xy':verts,'opaque_source_exact':int((v==255).sum()),'exact_zero':int((v==0).sum()),'partial':int(((v>0)&(v<255)).sum()),'opaque_near_black_witnesses':int(np.count_nonzero((v==255)&(q.max(2)<12)))},indent=2)+'\n')
