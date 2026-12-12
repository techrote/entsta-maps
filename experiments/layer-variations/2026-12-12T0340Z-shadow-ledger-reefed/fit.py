from PIL import Image
import numpy as np,sys,json
S=Image.open('shutter.png').convert('RGBA')
raw=Image.open(sys.argv[1]);assert raw.mode=='RGBA'
d=np.asarray(raw.resize(S.size,Image.Resampling.LANCZOS)).astype(float)/255
s=np.asarray(S).astype(float)/255
d[d[:,:,3]<10/255]=0
d[:,:22]=0;d[:,449:]=0
t=np.clip((np.arange(S.height)-89)/35,0,1)
t=(.5-.5*np.cos(np.pi*t))[:,None,None]
A=(1-t)*s[:,:,3:]+t*d[:,:,3:]
pm=(1-t)*s[:,:,:3]*s[:,:,3:]+t*d[:,:,:3]*d[:,:,3:]
RGB=np.divide(pm,A,out=np.zeros_like(pm),where=A!=0)
v=np.rint(np.concatenate([RGB,A],axis=2)*255).astype(np.uint8)
v[:90]=np.asarray(S)[:90]
V=Image.fromarray(v);V.save('reefed.rgba.png')
off=Image.new('RGBA',S.size,(7,10,19,255))
proof=Image.new('RGB',(S.width*3,S.height))
for i,j in enumerate([S,V]):
 m=off.copy();m.alpha_composite(j);proof.paste(m.convert('RGB'),(i*S.width,0))
light=Image.new('RGBA',S.size,(186,177,154,255));light.alpha_composite(V);proof.paste(light.convert('RGB'),(2*S.width,0));proof.save('proof.jpg',quality=91)
A=v[:,:,3];B=np.asarray(S)[:,:,3]
bbox=lambda a:(np.max(np.where(a>=16)[0])+1)
q=dict(native=S.size,raw_donor=raw.size,origin=[716,97],max_nontrivial_y_original=int(bbox(B)),max_nontrivial_y_reefed=int(bbox(A)),upper_rows_unchanged=90,alpha_removed_lower=int(((B[125:]>=16)&(A[125:]<16)).sum()),alpha_added_lower=int(((B[125:]<16)&(A[125:]>=16)).sum()),zero=int((A==0).sum()))
open('qa.json','w').write(json.dumps(q,indent=2)+'\n');print(q)
