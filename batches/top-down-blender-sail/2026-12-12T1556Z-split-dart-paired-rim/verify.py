from PIL import Image
import numpy as np,json
report={}
def px(a):return np.asarray(a.convert('RGBA')).astype('int16')
grid=None
for j,view in enumerate(('upper','under')):
 A=Image.open(view+'-control.png'); B=Image.open(view+'-rim.png');F=Image.open(view+'-foilmask.png')
 if grid is None:grid=Image.new('RGB',(A.width*2,A.height*2))
 a=px(A);b=px(B);f=px(F)
 fo=(f[:,:,3]>32)&(a[:,:,3]>32)&(a[:,:,3]<250)
 opaque=(f[:,:,3]==0)&(a[:,:,3]==255)
 r=np.abs(a[:,:,:3]-b[:,:,:3])
 mu=lambda q:[round(float(z),3) for z in q.mean(0)]
 alpha=np.abs(a[:,:,3]-b[:,:,3])
 report[view]=dict(dims=A.size,foil_samples=int(fo.sum()),foil_rgb_before=mu(a[:,:,:3][fo]),foil_rgb_after=mu(b[:,:,:3][fo]),foil_abs_rgb=float(r[fo].mean()),opaque_non_foil_samples=int(opaque.sum()),opaque_non_foil_abs_rgb=float(r[opaque].mean()),alpha_membership_changes=int(((a[:,:,3]==0)!=(b[:,:,3]==0)).sum()),alpha_any_changes=int((alpha>0).sum()),alpha_max=int(alpha.max()))
 for i,img in enumerate((A,B)):
  base=Image.new('RGBA',A.size,(20,21,26,255) if j else (203,199,198,255));base.alpha_composite(img);grid.paste(base.convert('RGB'),(i*A.width,j*A.height))
grid.save('pair.jpg',quality=92)
open('qc.json','w').write(json.dumps(report,indent=2)+'\n')
print(report)
