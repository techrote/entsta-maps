from pathlib import Path
from PIL import Image
import numpy as np, json, hashlib, sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '.')
def obj(p):
 b=p.read_bytes()
 return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
refs={"cloth.png":"405934277b46bd81ff3e4a9e686da28792dcbbf0","repaired.png":"15fa0e88a5c6562da47791dd45896e4e855802fa","backing-crop.png":"2bc831beb7c629a19f3ea16d42f8b2d81e11469e","coverage.png":"d6b72c030e6bb3c2c4d0696f727003443583432b"}
for f,sha in refs.items(): assert obj(root/f)==sha
def load(f,mode):return Image.open(root/f).convert(mode)
base=load('backing-crop.png','RGBA')
cloth,repair=[np.array(load(x,'RGBA')) for x in ('cloth.png','repaired.png')]
allowed=np.array(load('coverage.png','L'))
assert np.array_equal(cloth[:,:,3],repair[:,:,3])
gate=lambda p: ((p.astype(np.uint16)*allowed.astype(np.uint16)+127)//255).astype(np.uint8)
a=gate(cloth[:,:,3]);assert np.count_nonzero(a==0)>0 and np.count_nonzero(a==255)>0
def gated(c):
 x=c.copy();x[:,:,3]=a;return Image.fromarray(x)
normal, stitch=gated(cloth),gated(repair)
normal.save(root/'mounted.rgba.png');stitch.save(root/'mounted-repaired.rgba.png')
composite=lambda x:Image.alpha_composite(base,x)
bad, ok, fix=[composite(x) for x in (Image.fromarray(cloth),normal,stitch)]
aa,bb,cc,dd=map(np.asarray,(base,bad,ok,fix))
changed=lambda x,y: np.any(x!=y,axis=2)
outside=allowed==0
edge=int((changed(bb,aa)&outside).sum())
assert edge>0 and not (changed(cc,aa)&outside).any() and not (changed(dd,aa)&outside).any()
assert not (changed(cc,dd)&(a!=255)).any()
oracle=[(64,94),(115,121),(165,142),(224,158),(21,157),(180,354),(354,55)]
assert all(np.array_equal(cc[y,x],aa[y,x]) and a[y,x]==0 for x,y in oracle)
# Compare fixed-view variants on the common backing plus edge against light/dark mattes.
sheet=Image.new('RGB',(408*3,454*2),(20,21,24))
panels=(base,bad,ok,fix,Image.alpha_composite(Image.new('RGBA',base.size,(14,16,23,255)),normal),Image.alpha_composite(Image.new('RGBA',base.size,(222,224,223,255)),normal))
for i,im in enumerate(panels):sheet.paste(im.convert('RGB'),(i%3*408,i//3*454))
sheet.save(root/'comparison.jpg',quality=92)
q=dict(inputs=refs,crop_size=[408,454],scene_origin=[86,382],unmasked_changes_outside_allowed=edge,guarded_changes_outside_allowed=0,guarded_CLIP_hole_alpha=int(a[152,342]),fixed_witness_coords=oracle,unguarded_vs_guarded_changed=int(changed(bb,cc).sum()),permitted_pixels=int((~outside).sum()),guard_removed_opaque_pixels=int(((cloth[:,:,3]==255)&(a<255)).sum()),rgb_changed_in_repair=int(changed(cc,dd).sum()),alpha_zero=int((a==0).sum()),alpha_partial=int(((a>0)&(a<255)).sum()),alpha_opaque=int((a==255).sum()),output_blobs={x:obj(root/x) for x in ('mounted.rgba.png','mounted-repaired.rgba.png','comparison.jpg','validate.py')})
(root/'qa.json').write_text(json.dumps(q,indent=2)+'\n')
print(json.dumps(q))
