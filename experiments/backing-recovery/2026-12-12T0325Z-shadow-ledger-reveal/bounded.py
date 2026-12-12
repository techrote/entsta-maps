from PIL import Image,ImageDraw,ImageFilter
from pathlib import Path
import json, sys, numpy as np
src=Image.open('reference.png').convert('RGBA')
donor=Image.open(sys.argv[1]).convert('RGB')
assert src.size==(469,434)
arr=np.asarray(src)
# Analytic guard preserves the stationary spar and lug collars. Candidate
# paint support is the measured source brightness inside the traced envelope.
poly=[(25,51),(43,31),(269,27),(405,25),(451,36),(464,137),(456,263),(417,305),(334,347),(241,380),(147,426),(85,430),(75,311),(27,354),(26,222)]
env=Image.new('L',src.size)
ImageDraw.Draw(env).polygon(poly,fill=255)
cols=arr[:,:,:3].astype(int)
mask0=(cols.max(2)>17)&(np.asarray(env)!=0)
raw=Image.fromarray((mask0*255).astype(np.uint8))
mask=np.asarray(raw.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.65))).copy()
mask[:28]=0;mask[:83,48:82]=0;mask[:72,411:451]=0;mask[:137,:24]=0
donor_native=np.asarray(donor.resize(src.size,Image.Resampling.LANCZOS)).astype(int)
roi=np.s_[389:429,330:455,:]
offset=np.rint(np.median(cols[roi],axis=(0,1))-np.median(donor_native[roi],axis=(0,1))).astype(int)
patched=Image.fromarray(np.clip(donor_native+offset,0,255).astype(np.uint8)).convert('RGBA')
patched.putalpha(Image.fromarray(mask));patched.save('shutter-reveal.rgba.png')
back=Image.alpha_composite(src,patched)
comp=np.asarray(back)
diff=np.any(comp!=arr,axis=2)
assert not np.any(diff&(mask==0))
proof=Image.new('RGB',(469*3,434))
for i,p in enumerate((src,donor.resize(src.size),back)):proof.paste(p.convert('RGB'),(i*469,0))
proof.save('compare.jpg',quality=91)
full=Image.open('plate.png').convert('RGBA'); full.alpha_composite(patched,(716,97)); full.thumbnail((950,475));full.convert('RGB').save('full-preview.jpg')
q=dict(native_size=src.size,offset=[716,97],raw_donor=donor.size,modified=int(diff.sum()),support=int((mask>0).sum()),donor_rgb_offset=offset.tolist(),changed_outside_support=0,stamp_bright_before=int(((cols.max(2)>40)&(mask==255)).sum()),stamp_bright_after=int(((comp[:,:,:3].max(2)>40)&(mask==255)).sum()),polygon=poly)
Path('backing-qa.json').write_text(json.dumps(q,indent=2)+'\n');print(q)
