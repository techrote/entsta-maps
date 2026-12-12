from PIL import Image
import numpy as np,json
A=np.array(Image.open('ref.png').convert('RGB'))
E=np.array(Image.open('east.png').convert('RGB'))
assert np.array_equal(A[:,300:],E[:,:600])
s=E.copy()
ys=np.arange(126,313); xs=np.arange(28)
f=np.minimum(1,np.minimum((ys-125)/8,(313-ys)/8))[:,None,None]
v=(1-xs/28);v=v*v*(3-2*v)
west=np.median(A[ys,296:300],axis=1)
east=np.median(E[ys,0:3],axis=1)
d=np.clip(west-east,-64,64)
# Never import the western support silhouette or grade the dark air.
bright=E[ys[:,None],xs].max(2); w=west.max(1)[:,None]
confidence=(np.clip((bright.astype(float)-58)/44,0,1)*np.clip((w-58)/44,0,1))[:,:,None]
s[ys[:,None],xs]=np.rint(np.clip(E[ys[:,None],xs].astype(float)+f*v[None,:,None]*d[:,None]*confidence,0,255)).astype('uint8')
t=A.copy();t[:,300:]=s[:,:600]
changed=(s!=E).any(2)
assert int(changed[313:607].sum())==0 and not changed[:,28:].any() and not changed[:126].any()
def cmp(x,y):return np.abs(x.astype(int)-y.astype(int)).mean()
q=slice(126,313); v=slice(313,607)
print(json.dumps(dict(changed_pixels=int(changed.sum()),seam_rail=[cmp(A[q,299],A[q,300]),cmp(t[q,299],t[q,300])],aperture=[cmp(A[v,299],A[v,300]),cmp(t[v,299],t[v,300])],inner_join=[cmp(A[q,327],A[q,328]),cmp(t[q,327],t[q,328])],all_rows=[cmp(A[:,299],A[:,300]),cmp(t[:,299],t[:,300])]),indent=2))
Image.fromarray(s).save('east-rail-retouched.png')
before=A[85:330,188:480].copy();after=t[85:330,188:480].copy()
Image.fromarray(np.concatenate([before,after],axis=1)).save('rail-before-after.png')
