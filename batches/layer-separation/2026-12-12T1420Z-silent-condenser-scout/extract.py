from PIL import Image
import numpy as np, json
from scipy.ndimage import binary_dilation, label
im=Image.open('source.png').convert('RGB');p=np.asarray(im)
x,y=1320,420;w,h=110,46
rgb=p[y:y+h,x:x+w].copy(); rs=rgb.astype(float)
# Estimate unobstructed vacuum from each row’s two far margins.
B=np.median(np.concatenate([rs[:,:12],rs[:,-10:]],axis=1),axis=1)
dev=np.max(np.abs(rs-B[:,None]),axis=2)
comp,n=label(dev>=5); a0=comp==comp[24,42];a0=binary_dilation(a0,iterations=1)&(dev>=2)
assert not (a0[0].any() or a0[-1].any() or a0[:,0].any() or a0[:,-1].any())
yy,xx=np.mgrid[:h,:w]
# Exact source RGB in core; estimate edge opacity from residual in dark vacuum.
a=np.clip(dev/28,0,1)
# Dim exhaust is deliberately fractional. Fit enough alpha to avoid clipping at RGB endpoints.
a[:,69:]=np.minimum(a[:,69:],np.clip(dev[:,69:]/146,0,1))
bg=B[:,None,:]
need=np.maximum((rs-bg)/np.maximum(255-bg,1),(bg-rs)/np.maximum(bg,1)).max(axis=2)
a=np.clip(np.maximum(a,need),0,1)*a0
u=np.uint8(np.ceil(a*255)); denom=np.maximum(u.astype(float)/255,1/255)
f=np.uint8(np.clip(np.rint(bg+(rs-bg)/denom[:,:,None]),0,255));f[u==0]=0
out=np.dstack([f,u]);Image.fromarray(out).save('scout.png')
replay=np.rint(f*denom[:,:,None]+bg*(1-denom[:,:,None])); mask=u>0
piv=(1375,444);mc=dict(origin=[x,y],dimensions=[w,h],body_reference_px=list(piv),plume_seam_x=x+69,nonzero=int(mask.sum()),opaque=int((u==255).sum()),partial=int(((u>0)&(u<255)).sum()),replay_mae_mask=float(abs(replay[mask]-rs[mask]).mean()),opaque_exact=bool((f[u==255]==rgb[u==255]).all()),coverage_box=Image.fromarray(u).getbbox())
open('qc.json','w').write(json.dumps(mc,indent=2)+'\n')
for color,n in [('#181828','dark'),('#d5cbba','light')]:
 base=Image.new('RGBA',(w,h),color);base.alpha_composite(Image.fromarray(out));base.resize((w*5,h*5),Image.Resampling.NEAREST).convert('RGB').save(n+'.jpg',quality=95)
