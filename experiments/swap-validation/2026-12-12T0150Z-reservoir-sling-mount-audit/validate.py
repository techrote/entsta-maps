from pathlib import Path
import hashlib,json
from PIL import Image, ImageChops
import numpy as np
ids={'plate':'2f13655d2b162187318d86c19634a80ec0e6ee8a','slack':'c3bd53e3babca4d6ad1e027855989b18f69eb24d','reveal':'1d9d7cc7ea2e35a6a0ef29903068053ad4baa05a','taut':'56e034005d8d69ccb13e27122add2af0a6c41d70','patch':'1a8a1a7fce9b00d95c14640fcb52d18fb52e0c8c'}
origin=(0,650);bounds=(0,650,180,870);mount=74
ims={}
for k,v in ids.items():
 path=Path(k+'.png');b=path.read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==v
 im=Image.open(path);assert im.size==((1774,887) if k=='plate' else (180,220));assert k=='plate' or im.mode=='RGBA'
 ims[k]=im.convert('RGBA')
orig=ims['plate'].crop(bounds)
base=Image.alpha_composite(orig,ims['reveal'])
slack=Image.alpha_composite(base,ims['slack'])
taut=Image.alpha_composite(base,ims['taut'])
patched=Image.alpha_composite(orig,ims['patch'])
def rgb(i): return np.asarray(i)[...,:3]
def diff(a,b):return np.any(rgb(a)!=rgb(b),axis=-1)
def alpha(k):return np.asarray(ims[k])[...,3]
union=(alpha('slack')>0)|(alpha('taut')>0)
reveal=alpha('reveal')>0
through=(~union)&(~reveal)
qa=dict(native=[1774,887],crop=[180,220],origin=origin,
        shared_backing_outside_variant_union_changes=int((diff(taut,slack)&(~union)).sum()),
        approved_patch_changes=int(diff(patched,orig).sum()),
        approved_patch_upper_changes=int(diff(patched,orig)[:mount].sum()),
        fitted_slack_upper_delta=int(diff(slack,orig)[:mount].sum()),
        raw_taut_upper_delta=int(diff(taut,orig)[:mount].sum()),
        approved_patch_outside_rgba_support_changes=int((diff(patched,orig)&(alpha('patch')==0)).sum()),
        slack_alpha_counts=[int((alpha('slack')==v).sum()) for v in [0,255]],
        taut_alpha_counts=[int((alpha('taut')==v).sum()) for v in [0,255]],
        slack_taut_aperture_alpha_at_60_105=[int(alpha(k)[105,60]) for k in ['slack','taut']],
        recovery_support_touching_crop_left=int(reveal[:,0].sum()),
        jointly_transparent_outside_reveal_count=int(through.sum()),
        patch_rgb_identical_to_common_backing_plus_taut_outside_mount=not bool(diff(patched,taut)[mount:].any()))
assert qa['shared_backing_outside_variant_union_changes']==qa['approved_patch_upper_changes']==qa['approved_patch_outside_rgba_support_changes']==0
assert qa['fitted_slack_upper_delta']>0
assert qa['slack_taut_aperture_alpha_at_60_105']==[0,0]
def frame(crop):
 f=ims['plate'].copy();f.paste(crop,origin);return f
views=[ims['plate'],frame(base),frame(slack),frame(patched)]
out=Image.new('RGB',(800,592),(12,15,18))
for n,im in enumerate(views):
 x=(n%2)*400;y=(n//2)*296
 out.paste(im.convert('RGB').resize((400,200),Image.Resampling.LANCZOS),(x,y))
 out.paste(im.crop((0,632,390,875)).convert('RGB').resize((148,92),Image.Resampling.LANCZOS),(x+126,y+202))
out.save('swap-audit.jpg',quality=89,optimize=True)
Path('qa.json').write_text(json.dumps(qa,indent=2)+'\n')
print(json.dumps(qa))
