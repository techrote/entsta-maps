from PIL import Image
import numpy as np,json
im=Image.open('the-dolomite-lung.png');a=np.asarray(im)
hot=a.max(2)>45; h=hot.copy();h[423:462,1082:1190]=0
v=np.diff(np.r_[False,h.sum(1)<=5,False].astype(int));r=max(zip(np.where(v==1)[0],np.where(v==-1)[0]),key=lambda k:k[1]-k[0]); x,y=map(int,r)
crop=(1000,286,1397,588);im.crop(crop).save('ship-and-ribs.jpg',quality=95)
d=dict(dims=im.size,full_width_dark_rows=[x,y],count=y-x,threshold='maxRGB>45, <=5 pixels per row',flyer_mask=[1082,423,1190,462],nonscale_cue_hot=int(h[x:y].sum()),edge_hot=[int(h[x:y,0].sum()),int(h[x:y,-1].sum())],native_crop=crop)
open('qc.json','w').write(json.dumps(d,indent=2)+'\n');print(d)
