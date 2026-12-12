from PIL import Image
import numpy as np,json
I=np.array(Image.open('source.png').convert('RGB')); J=I.copy()
# A broad low-saturation exhaust halo is handled together with the tiny skiff, but the saltbrick arch and air lane cannot move.
yy,xx=np.mgrid[:I.shape[0],:I.shape[1]]
domain=(xx>=38)&(xx<165)&(yy>=270)&(yy<317)
mask=(((xx-102)/61)**2+((yy-290)/25)**2<1)&domain
# Extend left only with the faint plume, narrower than the skiff shadow.
halo=(((xx-73)/39)**2+((yy-291)/9)**2<1)&(xx>=38)
mask|=halo
fit=(xx>=49)&(xx<=184)&(yy>=266)&(yy<=320)&(~mask)
fit&=(I.max(2)-I.min(2)<27)&(I.max(2)<98)
def basis(x,y):
 x=(x-103)/80;y=(y-290)/45;return np.column_stack([np.ones_like(x),x,y,x*x,x*y,y*y])
X=basis(xx[fit],yy[fit]); B=I[fit].astype(float); beta=np.linalg.lstsq(X,B,rcond=None)[0]
b=basis(xx[mask],yy[mask])@beta
from scipy.ndimage import distance_transform_edt
weight=np.minimum(1,distance_transform_edt(mask)[mask]/7)[:,None]
b=b*weight+(1-weight)*I[mask]
J[mask]=np.clip(np.rint(b),0,255).astype('uint8')
changed=(I!=J).any(2); assert not changed[~mask].any() and not changed[325:562].any()
from scipy.ndimage import binary_erosion, distance_transform_edt
inside=mask & ~binary_erosion(mask,iterations=1)
print(json.dumps(dict(fit_cells=int(fit.sum()),changed=int(changed.sum()),changed_outside_mask=int(changed[~mask].sum()),unchanged_flight_band=237*1774,palette_mean_error=float(np.abs(X@beta-B).mean()),mask_edge_mean_change=float(np.abs(J[inside].astype(float)-I[inside]).mean())),indent=2))
Image.fromarray(J).save('dais-clear-berth.png')
a=Image.fromarray(np.concatenate([I[258:325,28:182],J[258:325,28:182]],axis=1));a.resize((924,201),Image.Resampling.NEAREST).save('berth-compare.png')
Image.fromarray((mask*255).astype('uint8')).save('edit-mask.png')
