from PIL import Image
import numpy as np,json
im=Image.open('donor.png').convert('RGB').resize((512,512),Image.Resampling.LANCZOS)
a=np.asarray(im,dtype=float);b=a.copy();N=len(a);w=48
# Symmetric edge reconciliation fades into unchanged interior over 48 pixels.
for axis in (1,0):
 t=np.moveaxis(b,axis,0);jump=(t[-1]-t[0]).copy()/2
 for i in range(w):
  f=(1+np.cos(np.pi*i/w))/2
  t[i]+=jump*f;t[-1-i]-=jump*f
out=np.rint(b).clip(0,255).astype('uint8')
def seam(q):return [float(np.abs(q[:,0]-q[:,-1]).mean()),float(np.abs(q[0]-q[-1]).mean())]
assert np.array_equal(out[:,0],out[:,-1]) and np.array_equal(out[0],out[-1])
assert np.array_equal(out[w:-w,w:-w],a[w:-w,w:-w])
Image.fromarray(out).save('spar-albedo.png')
s=Image.new('RGB',(768,768))
for i in range(3):
 for j in range(3):s.paste(Image.fromarray(out).resize((256,256),Image.Resampling.LANCZOS),(i*256,j*256))
s.save('seams.jpg',quality=91,optimize=True)
print(json.dumps(dict(edge_rgb_before=seam(a),edge_rgb_after=seam(out.astype(float)),bound=48,interior_exact=True,rgb_min=int(out.min()),rgb_max=int(out.max()))))
