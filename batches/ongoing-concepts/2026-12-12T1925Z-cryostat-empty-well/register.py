from PIL import Image
import numpy as np,json
src=Image.open('parent.png').convert('RGB'); donor=Image.open('donor.png').convert('RGB'); rotor=Image.open('rotor.png').convert('RGBA')
cx,cy=244.2,320; x0,y0=208,283;w,h=72,74
native=np.asarray(src,dtype=np.uint8)
p=native[y0:y0+h,x0:x0+w].copy()
# Rescale to the source crop. Donor hub moves 2 px north; housing stays under the source guard.
res=donor.resize((160,190),Image.Resampling.LANCZOS)
q=np.asarray(res,dtype=np.uint8)[y0-225+2:y0-225+2+h,x0-173:x0-173+w].copy()
yy,xx=np.indices((h,w),dtype=float);xx+=x0;yy+=y0
dist=np.sqrt(((xx-cx)/29.4)**2+((yy-cy)/30.5)**2)
t=np.clip((1-dist)/.075,0,1);alpha=t*t*(3-2*t)
off=np.rint(p*(1-alpha[:,:,None])+q*alpha[:,:,None]).astype('uint8')
assert np.array_equal(off[dist>=1],p[dist>=1])
A=Image.fromarray(off);A.save('off-patch.png')
on=A.convert('RGBA');on.alpha_composite(rotor)
b=np.asarray(on)[:,:,:3]; fit=np.asarray(rotor)[:,:,3];comp_changed=np.any(b!=p,axis=2);guard=(dist>=1)&(fit==0)
assert np.array_equal(b[guard],p[guard])
meta=dict(native_parent=src.size,native_donor=donor.size,origin=[x0,y0],size=[w,h],donor_y_shift_native=-2,cavity=[cx,cy,29.4,30.5],support=int((dist<1).sum()),off_changed=int(np.any(off!=p,axis=2).sum()),off_exact_outside_cavity=True,on_guard_count=int(guard.sum()),on_guard_exact=True,on_changed=int(comp_changed.sum()),rotor_outside_cavity=int(((fit>0)&(dist>=1)).sum()),gap_mae_to_occupied=float(np.abs(off.astype('int16')-p.astype('int16'))[(dist<.8)&(fit==0)].mean()))
open('qc.json','w').write(json.dumps(meta,indent=2)+'\n'); print(meta)
P=Image.new('RGB',(w*3,h));P.paste(Image.fromarray(p),(0,0));P.paste(A,(w,0));P.paste(on.convert('RGB'),(w*2,0));P.resize((w*9,h*3),Image.Resampling.NEAREST).save('native-evidence.jpg',quality=95)
