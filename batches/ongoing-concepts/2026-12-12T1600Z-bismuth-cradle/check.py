from PIL import Image
import numpy as np,json
p=Image.open('the-bismuth-cradle.png');v=np.asarray(p).max(2)>45;u=v.copy()
# Flyer scale cue excluded from the scenic-lane threshold, not from the image.
u[400:450,500:602]=False
c=u.sum(1); v1=np.diff(np.r_[False,c<=5,False].astype(int)); spans=list(zip(np.flatnonzero(v1==1),np.flatnonzero(v1==-1)))
top,bot=map(int,max(spans,key=lambda r:r[1]-r[0]))
crop=[480,380,840,630]; p.crop(crop).save('flight-to-terrace.jpg',quality=94)
d=dict(dims=p.size,threshold='max RGB >45; row accepts 0–5 pixels',excluding_flyer_xyxy=[500,400,602,450],row_span=[top,bot],row_count=bot-top,unexcluded_sparse_points=int(u[top:bot].sum()),edge_hot_pixels=[int(v[top:bot,0].sum()),int(v[top:bot,-1].sum())],preview_crop_xyxy=crop)
open('qc.json','w').write(json.dumps(d,indent=2)+'\n');print(d)
