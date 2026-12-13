import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
D=Path(__file__).parent
W,H=810,405
board=Image.new('RGB',(W*2,H*2+80),(31,36,40))
ink=ImageDraw.Draw(board)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',18)
report={}
for i,n in enumerate(('underside','grazing')):
 a=[]
 for j,t in enumerate(('native','portable')):
  im=Image.open(D/(n+'-'+t+'.png')).convert('RGBA');assert im.size==(W,H)
  a.append(np.array(im))
  ink.text((W*j+10,(H+40)*i+10),n.upper()+' / '+t.upper(),fill='#dae3e4',font=f)
  board.paste(im,(W*j,(H+40)*i+36),im.getchannel('A'))
 x,y=a
 assert x.shape==y.shape
 v=(x[:,:,3]>20)&(y[:,:,3]>20)
 assert 1000<int(v.sum())<W*H*.7
 err=np.abs(x[:,:,:3].astype('int16')-y[:,:,:3].astype('int16'))[v]
 report[n]={'RGB_MAE_shared_foreground':float(err.mean()),'RGB_p95':float(np.percentile(err,95)),'changed_exact_clear_membership':int(((x[:,:,3]==0)!=(y[:,:,3]==0)).sum()),'shared_pixels':int(v.sum())}
board.save(D/'paired-witness.jpg',quality=91)
board.thumbnail((900,530));board.save(D/'preview.jpg')
(D/'angles-results.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
