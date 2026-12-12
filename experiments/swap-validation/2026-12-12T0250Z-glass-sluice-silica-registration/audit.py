from PIL import Image
import numpy as np
import json, hashlib
src=Image.open('plate.png').convert('RGBA')
glass=Image.open('glass.png')
reveal=Image.open('reveal.png')
assert src.size==(1774,887) and reveal.mode==glass.mode=='RGBA' and glass.size==src.size and reveal.size==(305,312)
pins={'plate.png':'114efabea64150548087dc6d336d11d2ee3a8a1b','reveal.png':'e2729cd4df7a4a3c97df73fc5dab9007c7a64a6f','glass.png':'d2b858a7ba1cd63f13c3600e4d6c7b1c2635eaf9'}
for name,sha in pins.items():
    data=open(name,'rb').read()
    assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==sha
back=src.copy()
back.alpha_composite(reveal,(72,9))
alt=Image.alpha_composite(back,glass)
ga=np.asarray(glass)[:,:,3]
ra=np.zeros((887,1774),dtype=np.uint8)
ra[9:321,72:377]=np.asarray(reveal)[:,:,3]
ss,ba,al=map(np.asarray,(src,back,alt))
changed=np.any(al!=ss,axis=2)
from_glass=np.any(al!=ba,axis=2)
nx=(ga>0)&(ra==0)
assert not np.any(changed&((ga|ra)==0)) and not np.any(from_glass&(ga==0))
target=json.load(open('reveal.json'))
r=dict(source_blobs=pins,native=src.size,overlay_origin=[72,9],glass_alpha={'clear':int(np.sum(ga==0)),'partial':int(np.sum((ga>0)&(ga<255))),'opaque':int(np.sum(ga==255)),'alpha_32_224':int(np.sum((ga>=32)&(ga<=224)))},glass_nonzero=int((ga>0).sum()),glass_pixels_outside_backing_support=int(nx.sum()),glass_pixels_changed_over_untouched_plate=int((nx&from_glass).sum()),backing_pixels_uncovered_by_glass=int(((ra>0)&(ga==0)).sum()),total_pixels_altered=int(changed.sum()),pixels_altered_outside_combined_support=0,near_crop_half_open=[72,9,377,321],same_pose_only=True)
open('qa.json','w').write(json.dumps(r,indent=2)+'\n')
boxes=[]
for i in [src,back,alt]:
    boxes.append(i.convert('RGB').resize((532,266),Image.Resampling.LANCZOS))
board=Image.new('RGB',(532*3,266+320),(15,16,17))
for n,i in enumerate([src,back,alt]):
    board.paste(boxes[n],(n*532,0))
    board.paste(i.crop((72,9,377,321)).convert('RGB'),(n*532+(532-305)//2,274))
board.save('compare.jpg',quality=89,optimize=True)
