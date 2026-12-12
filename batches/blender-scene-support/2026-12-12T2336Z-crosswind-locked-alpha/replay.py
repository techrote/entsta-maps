from PIL import Image
import numpy as np, json
A,B,F=[np.array(Image.open(p).convert('RGBA')) for p in ['neutral.png','tinted.png','foil.png']]
assert A.shape==B.shape==F.shape==(400,640,4)
def lin(v):
 v=v.astype(np.float64)/255.
 return np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
def enc(v):
 v=np.clip(v,0,1)
 return np.rint(np.where(v<=.0031308,v*12.92,1.055*v**(1/2.4)-.055)*255).astype('uint8')
# Guard against filter spill and leave thin translucent edges unchanged.
gate=np.clip((F[:,:,3].astype(float)-18)/86,0,1)
gate[(A[:,:,3]<24)|(B[:,:,3]<24)]=0
O=A.copy()
m=gate>0
O[:,:,:3][m]=enc(lin(A[:,:,:3][m])+gate[m,None]*(lin(B[:,:,:3][m])-lin(A[:,:,:3][m])))
assert np.array_equal(O[:,:,3],A[:,:,3]) and np.array_equal(O[~m],A[~m])
Image.fromarray(O).save('registered-color.png')
d=np.abs(O.astype(int)-A.astype(int))
qc=dict(size=[640,400],altered=int(np.any(d,axis=2).sum()),alpha_mismatches=int(np.count_nonzero(d[:,:,3])),rgb_mae_on_gated=float(d[:,:,:3][m].mean()),unguarded_pixels=int(m.sum()),unchanged_outside=True)
open('qc.json','w').write(json.dumps(qc,indent=2)+'\n');print(qc)
for name,color in [('navy','#152332'),('pale','#dcd6c9')]:
 a=Image.new('RGBA',(640,400),color); a.alpha_composite(Image.fromarray(O));a.crop((130,30,560,265)).convert('RGB').save(f'{name}.jpg')
