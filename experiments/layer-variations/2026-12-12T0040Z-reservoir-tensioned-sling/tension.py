"""Static alternate near-sling interpretation. Run from the checked-out repo root."""
import json, sys
from pathlib import Path
from PIL import Image, ImageChops
import numpy as np

root=Path.cwd()
sep=root/'experiments/layer-separation/2026-12-11T2220Z-inverted-reservoir-sling'
rec=root/'experiments/backing-recovery/2026-12-12T0025Z-reservoir-sling-reveal'
out=Path(__file__).parent
plate=Image.open(root/'batches/ongoing-concepts/2026-12-11T2200Z-inverted-reservoir/the-inverted-reservoir.png').convert('RGB')
source=Image.open(sep/'source.png').convert('RGB')
assert np.array_equal(np.asarray(source),np.asarray(plate.crop((0,650,180,870))))
sling=Image.open(sep/'sling-crop.rgba.png').convert('RGBA')
reveal=Image.open(rec/'reveal-patch.rgba.png').convert('RGBA')
back=Image.open(rec/'registered-backing-crop.png').convert('RGB')
assert source.size==sling.size==reveal.size==back.size==(180,220)
assert Image.alpha_composite(source.convert('RGBA'),reveal).convert('RGB').tobytes()==back.tobytes()
pivot=74
scale=.725
compressed=sling.convert('RGBa').transform(sling.size,Image.Transform.AFFINE,(1,0,0,0,1/scale,pivot*(1-1/scale)),Image.Resampling.BICUBIC).convert('RGBA')
compressed.paste(sling.crop((0,0,180,pivot)),(0,0))
assert sling.crop((0,0,180,pivot)).tobytes()==compressed.crop((0,0,180,pivot)).tobytes()
recrop=Image.alpha_composite(back.convert('RGBA'),compressed).convert('RGB')
# Upper hardware, including antialiased contact pixels, stays exactly original.
recrop.paste(source.crop((0,0,180,pivot)),(0,0))
patch=recrop.convert('RGBA')
coverage=ImageChops.lighter(reveal.getchannel('A'),compressed.getchannel('A')).point(lambda a: 255 if a else 0)
coverage.paste(0,(0,0,180,pivot))
patch.putalpha(coverage)
assert Image.alpha_composite(source.convert('RGBA'),patch).convert('RGB').tobytes()==recrop.tobytes()
preview=plate.copy();preview.paste(recrop,(0,650))
changed=np.any(np.asarray(preview)!=np.asarray(plate),axis=2)
allowed=np.zeros(changed.shape,dtype=bool);allowed[650:870,:180]=np.asarray(coverage)>0
assert not (changed&~allowed).any()
# Keep the direct replacement layer (transparent outside known support) and a
# true-alpha drawable for analysis as distinct assets. The latter alone is not
# an approved swap because its mounted contact strip is pinned in the composite.
patch.save(out/'tensioned-state-patch.rgba.png',optimize=True)
compressed.save(out/'tensioned-sling.rgba.png',optimize=True)
pair=Image.new('RGB',(366,220),(12,12,15));pair.paste(source,(0,0));pair.paste(recrop,(186,0));pair.save(out/'state-comparison.png',optimize=True)
preview.thumbnail((530,265));preview.save(out/'thumbnail.jpg',quality=88)
metric=lambda a: Image.fromarray(np.uint8(np.array(a)>127)*255).getbbox()
report=dict(origin=[0,650],native_plate=list(plate.size),patch=list(patch.size),fixed_upper_rows=pivot,compression=scale,original_alpha_bbox=metric(sling.getchannel('A')),alternate_alpha_bbox=metric(compressed.getchannel('A')),changed_pixels=int(changed.sum()),support_pixels=int(allowed.sum()),outside_support_changed=0,scale_note='Uncalibrated image pixels only; no action/collision/range advice')
(out/'qa.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
