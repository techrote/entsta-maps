from PIL import Image
import numpy as np, json
a=np.array(Image.open('parent.png').convert('RGB')); b=np.array(Image.open('east.png').convert('RGB'))
assert a.shape==b.shape==(887,1774,3)
o=b.copy(); zones=[(337,376),(655,777)]; w=56
for y0,y1 in zones:
  y=np.arange(y0,y1); uy=np.minimum(np.minimum((y-y0)/7,(y1-1-y)/7),1)
  ux=.5+.5*np.cos(np.linspace(0,np.pi,w))
  # Extrapolate parent boundary hue; do not mirror machinery silhouettes into east.
  slab=b[y0:y1,:w].astype(float)
  bias=(a[y0:y1,-1].astype(float)-b[y0:y1,0].astype(float))
  o[y0:y1,:w]=np.uint8(np.clip(np.rint(slab+uy[:,None,None]*ux[None,:,None]*bias[:,None,:]),0,255))
def score(v,i,j):return float(abs(a[i:j,-1].astype(float)-v[i:j,0]).mean())
rows=np.maximum(a[:,-48:].max((1,2)),o[:,:48].max((1,2)))<=30
assert np.all(rows[376:575]) and np.array_equal(o[376:575],b[376:575]) and np.array_equal(o[:,w:],b[:,w:])
Image.fromarray(o).save('east-fit.png',optimize=True)
sheet=np.concatenate([np.concatenate([a[:,-128:],t[:,:128]],1) for t in (b,o)],1)
Image.fromarray(sheet).save('seam-review.jpg',quality=94)
print(json.dumps(dict(seam={k:[score(b,i,j),score(o,i,j)] for k,i,j in [('upper',345,376),('flight',376,575),('lower',675,755)]}, changed=int(np.any(o!=b,2).sum()),lane_unchanged=True,glass_guard_rows=[376,575]),indent=2))
