"""Bounded fixed-view replacement. Run beside exact plate.png and donor.png."""
from pathlib import Path
import hashlib,json
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
origin=(72,9); size=(305,312)
source_blob='114efabea64150548087dc6d336d11d2ee3a8a1b'
b=Path('plate.png').read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()==source_blob
plate=Image.open('plate.png').convert('RGBA');assert plate.size==(1774,887)
source=plate.crop((72,9,377,321))
raw=Image.open('donor.png');gen=raw.convert('RGB').resize(size,Image.Resampling.LANCZOS)
outer=[(51,21),(67,42),(86,65),(111,91),(137,119),(162,137),(178,151),(205,161),(233,169),(234,198),(243,203),(251,214),(264,210),(265,221),(258,232),(248,238),(247,251),(233,258),(221,266),(216,274),(203,271),(198,288),(192,284),(198,268),(189,264),(176,267),(156,274),(154,285),(145,285),(144,274),(131,270),(115,268),(105,271),(99,277),(80,278),(65,277),(54,274),(49,257),(50,207),(50,63)]
# Witness centres from the original scene's large air holes, not the shifted fitted donor.
holes=[(87,190),(113,124),(175,194),(235,246)]
pa=Image.new('L',size);draw=ImageDraw.Draw(pa);draw.polygon(outer,fill=255)
pa=pa.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.10))
pa=Image.fromarray(np.asarray(pa).copy())
draw=ImageDraw.Draw(pa)
for x,y in holes:draw.ellipse((x-3,y-3,x+3,y+3),fill=0)
draw.rectangle((0,0,48,312),fill=0);draw.rectangle((0,0,304,16),fill=0)
patch=gen.convert('RGBA');patch.putalpha(pa);patch.save('silica-reveal.rgba.png')
final=Image.alpha_composite(source,patch);final.save('registered-silica-backing.png')
back=plate.copy();back.paste(final,origin)
changed=np.any(np.asarray(plate)!=np.asarray(back),axis=-1)
sup=np.zeros((887,1774),bool);sup[9:321,72:377]=np.asarray(pa)>0
assert not np.any(changed&~sup)
for x,y in holes:assert final.getpixel((x,y))==source.getpixel((x,y))
assert np.array_equal(np.asarray(final)[:17],np.asarray(source)[:17])
assert np.array_equal(np.asarray(final)[:,:49],np.asarray(source)[:,:49])
qa=dict(native=plate.size,crop=size,origin=origin,donor=raw.size,outer_polygon=outer,hole_witnesses=holes,protected_upper_rows=17,protected_left_columns=49,changed=int(changed.sum()),nonzero_alpha=int(sup.sum()),outside_changed=int((changed&~sup).sum()))
Path('qa.json').write_text(json.dumps(qa,indent=2)+'\n')
x=Image.new('RGB',(915,312))
for i,im in enumerate([source,gen,final]):x.paste(im.convert('RGB'),(i*305,0))
x.save('silica-reveal-compare.jpg',quality=89,optimize=True)
print(qa)
