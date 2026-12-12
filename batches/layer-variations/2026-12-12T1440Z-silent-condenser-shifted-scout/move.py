from PIL import Image
import numpy as np,json
p=np.array(Image.open('source.png').convert('RGB')); b=np.array(Image.open('backing.png').convert('RGB')); f=np.array(Image.open('scout.png').convert('RGBA'))
assert p.shape==b.shape==(887,1774,3);h,w=f.shape[:2]; m=f[:,:,3]>0
s=(1320,420); dest=(862,397)
def patch(x,y,img):return img[y:y+h,x:x+w]
def gate(k):
 g=np.zeros(p.shape[:2],dtype=bool);patch(*k,g)[:]=m;return g
a=f[:,:,3:].astype(float)/255;out=b.copy();t=patch(*dest,out)
t[m]=np.uint8(np.rint((f[:,:,:3]*a+t*(1-a))[m]))
allowed=gate(s)|gate(dest)
err=np.any(out!=p,axis=2)
outside=int((err&~allowed).sum());assert outside==0
dark=np.max(b[301:541],axis=2)
seam=patch(*dest,b)
print(json.dumps(dict(native=[1774,887],original_origin=list(s),new_origin=list(dest),delta=[dest[0]-s[0],dest[1]-s[1]],new_support_cells=int(m.sum()),destination_backing_max_rgb=int(seam[m].max()),untouched_px=int((~allowed).sum()),changed_outside_old_or_new=outside,flight_bright_count_excluding_shifted=int((np.max(out[301:541],axis=2)[~gate(dest)[301:541]]>45).sum()),old_to_new_residual_difference_mean=float(abs(patch(*s,b)[m].astype(float)-seam[m]).mean())),indent=2))
I=Image.fromarray(out);I.save('scout-new-origin.png',optimize=True);I.thumbnail((887,444));I.save('preview.jpg',quality=95)
Image.fromarray(np.concatenate([patch(*s,p),patch(*s,b),patch(*dest,out)],axis=1)).resize((990,138),Image.Resampling.NEAREST).save('roving-proof.png')
