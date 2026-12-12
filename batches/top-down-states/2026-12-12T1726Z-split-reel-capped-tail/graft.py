from PIL import Image
import numpy as np,json
p=np.asarray(Image.open('/tmp/reel1703c.png').convert('RGBA'))
d=np.asarray(Image.open('donor.png').convert('RGBA'))
box=(1380,416,1710,556);x,y,X,Y=box
o=p.copy();a=p[y:Y,x:X].astype(float)/255;b=d[y:Y,x:X].astype(float)/255
b[b[:,:,3]<=3/255]=0
# Match +1px near-conjunction translation without moving the original plate.
b=np.asarray(Image.open('donor.png').convert('RGBA'))[y:Y,x+1:X+1].astype(float)/255;b[b[:,:,3]<=3/255]=0
q=np.clip((np.arange(x,X)-x)[None,:]/42,0,1);q=q*q*(3-2*q)
def prem(arr): return arr[:,:,:3]*arr[:,:,3,None]
la=a[:,:,3]*(1-q)+b[:,:,3]*q
rgb=np.divide((1-q[...,None])*prem(a)+q[...,None]*prem(b),la[...,None],out=np.zeros_like(a[:,:,:3]),where=la[...,None]>0)
out=np.rint(np.dstack([rgb,la])*255).clip(0,255).astype('uint8');out[:,0]=p[y:Y,x]
o[y:Y,x:X]=out
changed=np.any(o!=p,axis=2);allowed=np.zeros(changed.shape,bool);allowed[y:Y,x:X]=True
assert not (changed&~allowed).any()
a0=(p[:,:,3]>=128);a1=(o[:,:,3]>=128);loss=int((a0&~a1).sum());gain=int((a1&~a0).sum())
for col in [1380,1422,1485,1502,1600,1698]:
 print(col,np.count_nonzero(o[416:556,col,3]>=128),np.count_nonzero(p[416:556,col,3]>=128))
Image.fromarray(o).save('registered.png')
B=Image.new('RGB',(850,456))
for i,qc in enumerate([p,o]):
 src=Image.fromarray(qc).crop((1270,345,1695,573));bg=Image.new('RGBA',src.size,(24,29,42,255));bg.alpha_composite(src);B.paste(bg,(i*425,0))
 bg=Image.new('RGBA',src.size,(235,230,218,255));bg.alpha_composite(src);B.paste(bg,(i*425,228))
B.save('registered-proof.jpg',quality=95)
info=dict(native=list(o.shape[:2][::-1]),gate=list(box),changed=int(changed.sum()),lost_support_ge128=loss,gained_support_ge128=gain,max_strong_x=int(np.where(a1)[1].max()),source_right_exact_zero=int((p[416:556,1502:1710,3]==0).sum()),registered_right_exact_zero=int((o[416:556,1502:1710,3]==0).sum()))
open('registered.json','w').write(json.dumps(info,indent=2)+'\n');print(info)
