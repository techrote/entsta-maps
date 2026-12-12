import hashlib,json
from pathlib import Path
import numpy as np
from PIL import Image
for row in Path('source.tsv').read_text().splitlines():
    f,_,__,oid=row.split()
    raw=Path(f).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==oid
base=Image.open('plate.png').convert('RGBA')
extent=base.size
def decal(f,xy):
    donor=Image.open(f+'.png')
    assert donor.mode=='RGBA'
    t=Image.new('RGBA',extent);t.paste(donor,xy)
    assert np.any(np.asarray(t)[:,:,3]==0)
    return t
B=decal('back',(916,425));U=decal('upper',(1386,463));D=decal('lower',(830,500))
none=Image.new('RGBA',extent)
variants=[none,decal('long',(916,425)),decal('short',(916,425))]
off=Image.alpha_composite(base,B)
prior=Image.alpha_composite(off,U)
both=Image.alpha_composite(prior,D)
mask=lambda i:np.asarray(i)[:,:,3]>0
assert not (mask(U)&mask(D)).any()
stats={}
for j,(label,variant) in enumerate(zip(('off','long','short'),variants)):
    a=Image.alpha_composite(prior,variant); b=Image.alpha_composite(both,variant)
    diff=np.any(np.asarray(a)!=np.asarray(b),axis=2)
    assert not (diff&~mask(D)).any()
    support=mask(D); bright=lambda v:int(((np.asarray(v)[:,:,:3].max(axis=2)>40)&support).sum())
    stats[label]={'changed':int(diff.sum()),'bright_before':bright(a),'bright_after':bright(b)}
    crop=(836,473,1476,680)
# Split to avoid obscuring crop comparisons; output separate complete native crops.
sheet=Image.new('RGB',(1288,1608),'#0d1018')
for j,variant in enumerate(variants):
    a=Image.alpha_composite(prior,variant).convert('RGB'); b=Image.alpha_composite(both,variant).convert('RGB')
    sheet.paste(a.crop(crop),(0,j*536)); sheet.paste(b.crop(crop),(648,j*536))
    sheet.paste(b.resize((640,320),Image.Resampling.LANCZOS),(648,j*536+210))
sheet.save('paired.jpg',quality=92,subsampling=0)
Path('results.json').write_text(json.dumps(stats,indent=2)+'\n')
print(stats)
