from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from pathlib import Path
import sys,json,numpy as np
base,donor=[Image.open(p).convert('RGBA') for p in sys.argv[1:3]]; out=Path(sys.argv[3]); assert base.size==donor.size==(1536,1024)
a,b=map(np.asarray,(base,donor)); Y,X=np.indices(a.shape[:2]); sample=((a[:,:,3]>=100)&(b[:,:,3]>=100)&(Y<798)&(X<348)).astype(float)
den=gaussian_filter(sample,8); c=a.copy()
zone=(a[:,:,3]>=16)&(Y>=579)&(Y<798)&(X<348)
w=np.clip((798-Y)/40,0,1)*np.clip(den/.09,0,1)*.9
for i in range(3):
 raw=b[:,:,i].astype(float)-a[:,:,i]
 delta=gaussian_filter(raw*sample,8)/np.maximum(den,.005)
 c[:,:,i][zone]=np.rint(np.clip(a[:,:,i]+w*delta,0,255))[zone].astype(np.uint8)
assert np.array_equal(c[:,:,3],a[:,:,3])
diff=np.any(a!=c,2);assert not np.any(diff&~zone)
v=Image.fromarray(c);v.save(out/'frond-salt-frost.rgba.png',optimize=True)
q={'dimensions':base.size,'source_alpha_differences':int(np.count_nonzero(a[:,:,3]!=c[:,:,3])),'donor_alpha_differences_vs_source':int(np.count_nonzero(a[:,:,3]!=b[:,:,3])),'donor_vs_source_alpha_ge_128_IoU':float(np.count_nonzero((a[:,:,3]>=128)&(b[:,:,3]>=128))/np.count_nonzero((a[:,:,3]>=128)|(b[:,:,3]>=128))),'rgb_changed_total':int(diff.sum()),'rgb_changed_y_at_least_798':int(diff[798:].sum()),'rgb_changed_alpha_lt_16':int(diff[a[:,:,3]<16].sum()),'left_column_alpha_differences':int(np.count_nonzero(a[:,0,3]!=c[:,0,3]))}
(out/'measurements.json').write_text(json.dumps(q,indent=2)+'\n')
box=(0,566,381,937); w=381;h=371
z=Image.new('RGB',(w*3,(h+20)*2),'#25282b');d=ImageDraw.Draw(z)
for row,col in enumerate(('#dccfbe','#292532')):
 for j,(lab,img) in enumerate([('Original',base),('Raw frost donor',donor),('Fixed-alpha frost',v)]):
  x=j*w;y=row*(h+20);d.text((x+8,y+3),lab,fill='white')
  z.paste(Image.alpha_composite(Image.new('RGBA',base.size,col),img).crop(box).convert('RGB'),(x,y+20))
z.save(out/'comparison.jpg',quality=86,optimize=True);print(q)
