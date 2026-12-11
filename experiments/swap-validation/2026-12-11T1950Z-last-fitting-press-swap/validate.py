"""Derive and verify a registered fixed-view replacement for The Last Fitting."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from PIL import Image,ImageDraw
src, dst=map(Path,sys.argv[1:3]); dst.mkdir(parents=True,exist_ok=True)
def blob(path):
    b=path.read_bytes()
    return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
pins={'source.png':'1644c94caeee51c40e76edd00ad586854de862fa',
      'released-crop.png':'1396b23ef88a4830d18ea9c40da48a73c414d586',
      'local-mask.png':'b45fc5ef3fea2ae352920b1606e87261473f31ff'}
assert all(blob(src/k)==v for k,v in pins.items())
p=Image.open(src/'source.png').convert('RGB')
x,y,w,h=730,275,385,328
assert p.size==(1536,1024)
base=p.crop((x,y,x+w,y+h))
released=Image.open(src/'released-crop.png').convert('RGB')
a,b=np.asarray(base),np.asarray(released)
mask=np.asarray(Image.open(src/'local-mask.png').convert('L'))
assert a.shape==b.shape==(h,w,3)
changed=np.any(a!=b,axis=-1)
assert np.any(changed) and not np.any(changed & (mask==0))
replacement=np.zeros((h,w,4),np.uint8)
replacement[changed,:3]=b[changed]; replacement[changed,3]=255
sprite=Image.fromarray(replacement)
sprite.save(dst/'released-replacement.png',optimize=True)
reloaded=Image.open(dst/'released-replacement.png')
assert reloaded.mode=='RGBA' and reloaded.size==(w,h)
composite=Image.alpha_composite(base.convert('RGBA'),reloaded).convert('RGB')
assert np.array_equal(np.asarray(composite),b)
# Using the previous feather as alpha again wrongly blends the already-bounded state.
control=Image.composite(released,base,Image.fromarray(mask))
bad=np.any(np.asarray(control)!=b,axis=-1)
full=p.copy();full.paste(composite,(x,y))
spatial=np.any(np.asarray(full)!=np.asarray(p),axis=-1)
assert int(spatial.sum())==int(changed.sum())
segments={'top_bolt':(124,4,209,63),'iron_upright':(291,83,337,256),
          'lower_textile':(19,270,223,304)}
stationary={}
for name,(l,t,r,d) in segments.items():
    stationary[name]=int(changed[t:d,l:r].sum())
    assert stationary[name]==0
sheet=Image.new('RGB',(w*2+20,h+38),'#171715')
sheet.paste(base,(5,31));sheet.paste(composite,(w+14,31))
d=ImageDraw.Draw(sheet)
d.text((9,9),'SOURCE / CONTACT',fill='#f1e8d6')
d.text((w+18,9),'SWAP / RELEASED',fill='#f1e8d6')
sheet.save(dst/'comparison.jpg',quality=87,subsampling=0,optimize=True)
indices=np.nonzero(changed)
report={'source_blobs':pins,'plate_dimensions_px':[1536,1024],'origin_px':[x,y],
        'replacement_dimensions_px':[w,h],'format':'RGBA, replace already-composited pixels',
        'opaque_pixels':int(changed.sum()),'transparent_pixels':int((~changed).sum()),
        'partial_alpha_pixels':0,'registered_comparison_errors':0,'outside_mask_changes':0,
        'full_plate_changed_pixels':int(spatial.sum()),
        'change_bbox_crop_half_open':[int(indices[1].min()),int(indices[0].min()),int(indices[1].max()+1),int(indices[0].max()+1)],
        'duplicate_feather_mismatch_pixels':int(bad.sum()),'fixed_witness_rectangles':segments,
        'changed_fixed_witness_pixels':stationary,'visual_review':'Fixed iron frame, shoe gap and clothing read consistently. Released bellows silhouette is narrower; not an interpolable physical animation.'}
(dst/'qa.json').write_text(json.dumps(report,indent=2)+'\n')
