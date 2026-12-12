from PIL import Image
import numpy as np,json
S,B,F=[Image.open(f).convert('RGBA') for f in ('orig.png','clear.png','matte.png')]
assert S.size==B.size==F.size==(1774,887)
R=Image.alpha_composite(B,F)
a,b,c,d=[np.array(x).astype('int16') for x in (S,B,F,R)]
f=c[:,:,3];pr=f>0;op=f==255;part=(f>0)&(f<255)
err=np.abs(a[:,:,:3]-d[:,:,:3])
bound=(1043,204,1316,332); box=(990,175,1360,378)
orig=a[:,:,:3].astype('int16'); back=b[:,:,:3].astype('int16')
result=dict(size=S.size,alpha_zero=int((f==0).sum()),alpha_fractional=int(part.sum()),alpha_opaque=int(op.sum()),opaque_rgb_mismatches=int(np.any(err[op]!=0,axis=1).sum()),outside_mask_rgb_mismatches=int(np.any(err[~pr]!=0,axis=1).sum()),fractional_mean_abs_rgb=float(err[part].mean()),fractional_over_8_any=int(np.any(err[part]>8,axis=1).sum()),all_support_mean_abs_rgb_rest=float(err[pr].mean()),bound=bound)
print(result);open('swap-qc.json','w').write(json.dumps(result,indent=2)+'\n')
for n,size in [('near',(370,203)),('map',(887,444))]:
 p=Image.new('RGB',(size[0],size[1]*3))
 for i,im in enumerate((S,B,R)):
  if n=='near': im=im.crop(box)
  p.paste(im.convert('RGB').resize(size), (0,i*size[1]))
 p.save(n+'.jpg',quality=94)
R.save('rest-reconstruction.png')
