from PIL import Image
import numpy as np,json
A=Image.open('parent.png');B=Image.open('candidate.png')
assert A.mode==B.mode=='RGBA'
W,H=A.size;w,h=B.size
if h!=H:print('dimensions mismatch',A.size,B.size);quit(3)
a=np.asarray(A.getchannel('A'));b=np.asarray(B.getchannel('A'))
def runs(q):
 z=np.where(q)[0];return [(int(r[0]),int(r[-1])+1) for r in np.split(z,np.where(np.diff(z)>1)[0]+1) if len(r)>4]
def traces(q,x0,x1):
 return runs((q[:,x0:x1]>=32).any(axis=1))
common=runs(np.all(np.concatenate((b[:,w-12:w],a[:,:12]),axis=1)==0,axis=1))
main=max(common,key=lambda r:r[1]-r[0])
data=dict(parent_size=A.size,candidate_size=B.size,alpha_exact_clear=int((b==0).sum()),alpha_opaque=int((b==255).sum()),alpha_bounds=B.getchannel('A').getbbox(),
     parent_strip_0_12=traces(a,0,12),candidate_strip_last12=traces(b,w-12,w),parent_inset_24_36=traces(a,24,36),candidate_inset_last36_last24=traces(b,w-36,w-24),
     shared_clear_runs=common,largest_shared_clear_interval=main)
print(json.dumps(data,indent=2))
pair=Image.new('RGBA',(w+W,H));pair.paste(B,(0,0));pair.paste(A,(w,0))
small=pair.copy();small.thumbnail((1220,490))
for c,n in [('#172132','dark'),('#e6e8e8','light')]:
 out=Image.new('RGBA',small.size,c);out.alpha_composite(small);out.convert('RGB').save('pair-'+n+'.jpg')
 seam=pair.crop((w-150,0,w+150,H))
 out=Image.new('RGBA',seam.size,c);out.alpha_composite(seam);out.convert('RGB').save('seam-'+n+'.jpg')
