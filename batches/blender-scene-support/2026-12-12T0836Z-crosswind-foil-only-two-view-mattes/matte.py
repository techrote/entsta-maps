from PIL import Image
from scipy.ndimage import label
import numpy as np,json
from pathlib import Path
S=Image.new('RGB',(1120,680),'#141d24');R={}
for y,k in enumerate(('broadside','watch')):
 im=Image.open(k+'-foil.png')
 a=np.asarray(im)[:,:,3]
 l,n=label(a==0);edges=np.unique(np.r_[l[0,:],l[-1,:],l[:,0],l[:,-1]])
 ct=np.bincount(l.ravel());holes=sorted([int(ct[i]) for i in range(1,len(ct)) if i not in edges and ct[i]>=100],reverse=True)
 R[k]={'size':im.size,'zero':int((a==0).sum()),'partial':int(((a>0)&(a<255)).sum()),'opaque':int((a==255).sum()),'holes_4_connected_gt100':holes}
 for x,c in enumerate(((19,27,44,255),(218,207,191,255))):
  b=Image.new('RGBA',im.size,c);b.alpha_composite(im);b=b.resize((560,340));S.paste(b.convert('RGB'),(x*560,y*340))
S.save('matte-proof.jpg',quality=94)
Path('matte.json').write_text(json.dumps(R,indent=2)+'\n');print(R)
