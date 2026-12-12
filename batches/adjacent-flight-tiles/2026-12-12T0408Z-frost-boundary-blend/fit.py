from PIL import Image
import numpy as np, json
w=np.asarray(Image.open('west.png').convert('RGB'))
e=np.asarray(Image.open('east.png').convert('RGB'))
d=np.asarray(Image.open('donor.png').convert('RGB').resize((768,887),Image.Resampling.LANCZOS)).astype(float)
ef=e.astype(float);w=w.astype(float); x=np.arange(192)
out=ef.copy()
boxes=[(0,66),(717,836)]
def smooth(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)
for lo,hi in boxes:
 yy=np.arange(lo,hi)
 a=smooth((yy-lo)/(6 if lo else 1))*smooth((hi-yy-1)/10)
 if lo==0:a[:6]=1
 wx=smooth((192-x)/145)
 q=d[lo:hi,384:384+192,:]
 # Bias the first few columns toward the exact west edge and fade quickly.
 delta=(w[lo:hi,-1,:]-q[:,0,:])
 corrected=q+delta[:,None,:]*smooth((38-x)/38)[None,:,None]
 fade=(a[:,None]*wx[None,:])[:,:,None]
 out[lo:hi,:192,:]=np.clip(np.rint(ef[lo:hi,:192,:]*(1-fade)+corrected*fade),0,255)
out=out.astype('uint8')
assert np.array_equal(out[330:555],e[330:555]) and np.array_equal(out[:,192:],e[:,192:])
left=w[:,-1,:]
me=lambda v,a,b:float(np.mean(np.abs(left[a:b]-v[a:b,0,:])))
data={'quality_windows':[[a,b,round(me(e,a,b),2),round(me(out,a,b),2)] for a,b in boxes],'guard_changed':int(np.count_nonzero(np.any(out[330:555]!=e[330:555],axis=2))),'changed_pixels':int(np.count_nonzero(np.any(out!=e,axis=2)))}
print(json.dumps(data))
Image.fromarray(out).save('frost-east-boundary.png')
rows=Image.new('RGB',(768,887))
rows.paste(Image.fromarray(w[:,-384:].astype('uint8')),(0,0));rows.paste(Image.fromarray(out[:,:384]),(384,0))
rows.save('after.jpg',quality=92,optimize=True)
