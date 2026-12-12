from PIL import Image
import numpy as np,json
a,b,c=[np.asarray(Image.open(n+'.png').convert('RGBA')) for n in ['control','whole','foil-only']]
p=(a[:,:,3]>0)&(a[:,:,3]<255);opaque=a[:,:,3]==255;y,x=np.mgrid[:a.shape[0],:a.shape[1]]
q=p&(y<265);g=opaque&(y>=250)&(y<383)&(x<348)
def s(t,m):return float(abs(t[:,:,:3].astype(float)-a[:,:,:3])[m].mean())
out=dict(foil_fractional_roi_count=int(q.sum()),gantry_opaque_roi_count=int(g.sum()),gantry_delta=[s(b,g),s(c,g)],foil_delta=[s(b,q),s(c,q)],alpha_mismatch=[int((a[:,:,3]!=b[:,:,3]).sum()),int((a[:,:,3]!=c[:,:,3]).sum())])
print(json.dumps(out,indent=2))
p=Image.new('RGB',(a.shape[1]*3,a.shape[0]),'#253242')
for i,m in enumerate([a,b,c]):
 I=Image.fromarray(m);p.paste(I,(i*a.shape[1],0),I)
p.thumbnail((1050,450));p.save('comparison.jpg',quality=94)
