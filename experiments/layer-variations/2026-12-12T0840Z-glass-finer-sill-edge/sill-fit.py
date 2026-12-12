from PIL import Image
from pathlib import Path
import numpy as np,json
S=Image.open('source-crop.png').convert('RGBA')
B=Image.open('curtain-backing.rgba.png').convert('RGBA')
off=Image.alpha_composite(S,B)
D=Image.open('donor.png').convert('RGBA').resize(S.size,Image.Resampling.LANCZOS)
X=np.arange(500);Y=np.arange(357)[:,None]
anchors=[(108,319),(201,319),(211,325),(218,328),(365,328),(376,321),(386,319),(401,319)]
ledge=np.floor(np.interp(X,*zip(*anchors))).astype('int16')
# Gate only the old bright bottom seam. Do not soften downward into the fixed sill.
inside=(X>=108)&(X<=401)&(Y>=308)&(Y<ledge)
w=np.clip((Y-307)/4,0,1)*inside
D.putalpha(Image.fromarray(np.rint(w*255).astype('uint8')));D.save('sill-edge-repair.rgba.png')
fixed=Image.alpha_composite(off,D)
a,b=[np.asarray(x)[:,:,:3] for x in (off,fixed)]
diff=(a!=b).any(2);core=inside&(Y>=312)
assert not (diff&~inside).any()
rgb=lambda z:z.astype(float).mean(2)
old=int((core&(rgb(a)>98)).sum());new=int((core&(rgb(b)>98)).sum())
assert old>0
stat=dict(known_fixed_rows_and_outside_preserved=int((~inside).sum()),changed_pixels=int(diff.sum()),witness_core=int(core.sum()),bright_before=old,bright_after=new,source_anchors=anchors,origin=[760,40],release=False)
Path('metrics.json').write_text(json.dumps(stat,indent=2)+'\n');print(stat)
proof=Image.new('RGB',(1000,357));proof.paste(off.convert('RGB'),(0,0));proof.paste(fixed.convert('RGB'),(500,0));proof.save('proof.jpg',quality=94)
