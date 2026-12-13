from PIL import Image
from pathlib import Path
from scipy.ndimage import distance_transform_edt
import numpy as np,json
D=Path(__file__).resolve().parent
stats={}
witness=Image.new('RGB',(768*2,432*2),(16,23,29))
for i,n in enumerate(('approach','reverse')):
 base=Image.open(D/(n+'.png')).convert('RGBA')
 plate=D/(n+'-D2-overlay.png')
 a=np.array(base);b=np.array(Image.open(plate).convert('RGBA'))
 assert a.shape==b.shape==(432,768,4)
 transparent=b[:,:,3]==0
 b[transparent,:3]=0
 Image.fromarray(b).save(plate,optimize=True)
 visible=b[:,:,3]>=16
 g=distance_transform_edt(a[:,:,3]<16)
 y,x=np.where(visible)
 c=np.array(Image.alpha_composite(base,Image.fromarray(b)))
 assertions=dict(native=[768,432],visible_pixels=int(visible.sum()),bounds=[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)],clearance_px=float(g[visible].min()),meaningful_overlap=int((visible&(a[:,:,3]>=16)).sum()),any_alpha_overlap=int(((b[:,:,3]>0)&(a[:,:,3]>0)).sum()),rgba_changes_outside_overlay=int((c[transparent]!=a[transparent]).any(axis=-1).sum()))
 assert assertions['meaningful_overlap']==assertions['any_alpha_overlap']==assertions['rgba_changes_outside_overlay']==0 and assertions['clearance_px']>=60
 stats[n]=assertions
 f=Image.fromarray(c)
 for j,matte in enumerate(((16,23,29),(179,185,189))):
  m=Image.new('RGB',(768,432),matte);m.paste(f,(0,0),f.getchannel('A'));witness.paste(m,(j*768,i*432))
witness.save(D/'matched-mattes.jpg',quality=90)
(D/'measurements.json').write_text(json.dumps(stats,indent=2)+'\n')
print(stats)
