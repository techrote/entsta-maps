from PIL import Image,ImageDraw
import numpy as np,json
from scipy.ndimage import distance_transform_edt,label
P=Image.open('parent.png').convert('RGBA');C=Image.open('child.png').convert('RGBA')
p=np.asarray(P);c=np.array(C);a=c[:,:,3];H,W=a.shape
Y,X=np.mgrid[:H,:W]
band=(Y>=790)&(Y<900)
remote=distance_transform_edt(a<24)>=4
source_a=a.copy()
def route(q):
 g=np.hstack([p[:,:,3],q]);d=distance_transform_edt(g==0);s=(827,1620);e=(830,3314)
 lo,hi=0,int(min(d[s],d[e]))+1
 while hi-lo>1:
  r=(lo+hi)//2;l,_=label(d>=r)
  if l[s]>0 and l[s]==l[e]:lo=r
  else:hi=r
 return dict(radius=lo,source_dist=float(d[s]),destination_dist=float(d[e]))
def run(band):
 found=[]
 for n in [1,2,4,8,16,23]:
  f=(a>0)&(a<=n)&band&remote
  a1=np.where(f,0,a)
  found.append(dict(max_alpha=n,removed=int(f.sum()),**route(a1)))
 return found
base=route(a)
results=run(band)
sel=next((r for r in results if r['radius']>=22),None)
if not sel:
 band=(Y>=760)&(Y<920)
 results=run(band);sel=next((r for r in results if r['radius']>=22),results[-1])
stop=sel['max_alpha']
gate=(a>0)&(a<=stop)&band&remote
out=c.copy();out[gate]=0
assert not np.any(out[~gate]!=c[~gate])
I=Image.fromarray(out);I.save('opened-east.png')
D=np.hstack([p[:,:,3],out[:,:,3]])
open96=np.all(D[:,W-48:W+48]==0,axis=1)
ch=np.diff(np.r_[False,open96,False].astype(int));runs=[[int(l),int(r)] for l,r in zip(np.flatnonzero(ch==1),np.flatnonzero(ch==-1))]
meta=dict(width=W,height=H,native_registration_xy=[W,0],near_alpha_cutoff=24,safety_distance=4,allowed_y=[int(Y[band].min()),int(Y[band].max()+1)],baseline=base,threshold_trials=results,chosen=sel,exact_other_pixels=True,strict_seam_spans=runs)
J=Image.new('RGBA',(2*W,H));J.paste(P);J.paste(I,(W,0)); J0=Image.new('RGBA',J.size);J0.paste(P);J0.paste(C,(W,0))
for name,bg in [('dark',(21,23,29,255)),('light',(222,223,224,255))]:
 M=Image.alpha_composite(Image.new('RGBA',J.size,bg),J)
 M.thumbnail((1230,400));M.convert('RGB').save(f'pair-{name}.jpg',quality=94)
b=(2*W-276,745,2*W,920);S=Image.new('RGB',(552,175))
for i,D in enumerate([J0,J]):S.paste(Image.alpha_composite(Image.new('RGBA',(276,175),(210,212,220,255)),D.crop(b)).convert('RGB'),(276*i,0))
S.save('exit.jpg',quality=94)
open('measurements.json','w').write(json.dumps(meta,indent=2)+'\n');print(meta)
