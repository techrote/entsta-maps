from PIL import Image
import numpy as np,json
from scipy.ndimage import map_coordinates,gaussian_filter1d
a=np.asarray(Image.open('arc.png').convert('RGBA'),float)/255
b=np.asarray(Image.open('donor.png').convert('RGBA').resize((834,249),Image.Resampling.LANCZOS),float)/255
Y,X=np.indices(a.shape[:2],dtype=float)
def center(im):
 w=np.where(im[:,:,3]>.06,im[:,:,3],0); return (w*Y).sum(0)/np.maximum(w.sum(0),1e-5)
raw=center(a)-center(b);shr=gaussian_filter1d(raw,8)
cols=np.arange(a.shape[1]); shift=np.interp(cols,[220,280,360,440,520,570],[shr[q] for q in (220,280,360,440,520,570)])
shift=np.clip(shift,-20,20)
coords=[Y-shift[None,:],X]
v=np.dstack([*[map_coordinates(b[:,:,i]*b[:,:,3],coords,order=1,mode='constant') for i in range(3)],map_coordinates(b[:,:,3],coords,order=1,mode='constant')])
v[X>=620]=0
def sm(v):q=np.clip(v,0,1);return q*q*(3-2*q)
m=sm((X-219)/80)[:,:,None]
a[:,:,0:3]*=a[:,:,3:4];out=a*(1-m)+v*m
out[:,:,:3]/=np.maximum(1/255,out[:,:,3:4])
p=np.rint(out.clip(0,1)*255).astype('uint8')
p[p[:,:,3]<8]=0
source=np.asarray(Image.open('arc.png').convert('RGBA'))
p[:,:220]=source[:,:220]
u=Image.fromarray(p);u.save('short-frost.rgba.png')
q=(p[:,:,3]>=16); old=source[:,:,3]>=16
assert np.array_equal(p[:,:220],source[:,:220]) and not (p[:,620:,3]>0).any()
proof=Image.new('RGB',(834,498))
for i,img in enumerate((Image.fromarray(source),u)):
 proof.paste(Image.alpha_composite(Image.new('RGBA',u.size,(14,19,28,255)),img).convert('RGB'),(0,249*i))
proof.save('paired.jpg',quality=90,optimize=True)
print(json.dumps(dict(short_bbox=u.getbbox(),original_visible=int(old.sum()),short_visible=int(q.sum()),lost=int((old&~q).sum()),added=int((~old&q).sum()),upright_shift=shift[220:580:60].round(2).tolist(),clear=int((p[:,:,3]==0).sum()))))
