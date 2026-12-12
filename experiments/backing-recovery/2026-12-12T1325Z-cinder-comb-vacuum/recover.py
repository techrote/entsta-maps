from PIL import Image
import numpy as np
import json,sys
from pathlib import Path
src,layer,output=sys.argv[1:]
out=Path(output)
s=np.array(Image.open(src).convert("RGB"))
m=np.array(Image.open(layer).convert("RGBA"))[:,:,3]>0
assert s.shape==(887,1774,3) and m.shape==s.shape[:2]
ys,xs=np.where(m)
assert tuple([xs.min(),ys.min(),xs.max(),ys.max()])==(xs.min(),ys.min(),xs.max(),ys.max()) and m.sum()==15627
# Deep black measured from the clear gap immediately below the retained tooth group.
w=s[355:375,1050:1300]
fill=np.median(w.reshape(-1,3),axis=0).round().astype(np.uint8)
other=s.copy();other[m]=fill
delta=np.any(s!=other,axis=2)
assert not delta[~m].any()
Image.fromarray(other).save(out/"cinder-vacuum-backing.png")
box=(990,175,1360,378)
a=Image.fromarray(s).crop(box);b=Image.fromarray(other).crop(box)
pair=Image.new("RGB",(a.width*2,a.height));pair.paste(a,(0,0));pair.paste(b,(a.width,0));pair.save(out/"before-after.png")
qc=dict(dimensions=[1774,887],retained_support=int(m.sum()),changed=int(delta.sum()),changed_outside=int(delta[~m].sum()),support_box=[int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1)],vacuum_sample_box=[1050,355,1300,375],vacuum_RGB=fill.tolist(),vacuum_p10=np.percentile(w.reshape(-1,3),10,axis=0).tolist(),vacuum_p90=np.percentile(w.reshape(-1,3),90,axis=0).tolist())
(out/"qc.json").write_text(json.dumps(qc,indent=2)+"\n")
