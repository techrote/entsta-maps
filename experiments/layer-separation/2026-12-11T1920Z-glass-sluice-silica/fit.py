from PIL import Image
import numpy as np,json
from collections import deque
src=Image.open('source.png').convert('RGB')
raw=Image.open('native.png')
assert raw.mode=='RGBA'
a=np.array(raw)
a[:,:,3]=np.where(a[:,:,3]<12,0,a[:,:,3])
yy,xx=np.where(a[:,:,3]>0)
bb=(int(xx.min()),int(yy.min()),int(xx.max()+1),int(yy.max()+1))
crop=src.crop((72,9,377,321))
b=(49,19,242,278)
cl=Image.fromarray(a).crop(bb).resize((b[2]-b[0],b[3]-b[1]),Image.Resampling.LANCZOS)
l=Image.new('RGBA',crop.size);l.paste(cl,b[:2])
m=np.array(l)[:,:,3]
plate=Image.new('RGBA',src.size);plate.paste(l,(72,9));plate.save('silica-layer.png',optimize=True)
def M(bg):return Image.alpha_composite(bg.convert('RGBA'),l).convert('RGB')
dark=M(Image.new('RGB',crop.size,(20,28,30)))
light=M(Image.new('RGB',crop.size,(212,215,220)))
on=M(crop)
sheet=Image.new('RGB',(crop.width*4,crop.height))
for i,x in enumerate((crop,dark,light,on)):sheet.paste(x,(i*crop.width,0))
sheet.save('proof.jpg',quality=90,optimize=True)
z=(m==0);seen=set();hh,ww=z.shape;holes=[]
for y,x in zip(*np.where(z)):
 if (y,x) in seen:continue
 queue=deque([(y,x)]); seen.add((y,x)); p=[];edge=False
 while queue:
  j,k=queue.popleft();p.append((j,k));edge|=(j==0 or j==hh-1 or k==0 or k==ww-1)
  for v,u in [(j-1,k),(j+1,k),(j,k-1),(j,k+1)]:
   if 0<=v<hh and 0<=u<ww and z[v,u] and (v,u) not in seen:seen.add((v,u));queue.append((v,u))
 if not edge and len(p)>=40:
  centroid=np.asarray(p).mean(0).tolist()[::-1];holes.append([len(p),centroid])
witness=[[85,195],[114,127],[177,196]]
data={'layer_size':src.size,'source_crop':[72,9,377,321],'donor_size':raw.size,'donor_alpha_bounds':bb,'fit_box':b,
 'alpha_zero':int((m==0).sum()),'alpha_partial':int(((m>0)&(m<255)).sum()),'alpha_opaque':int((m==255).sum()),
 'transmitting_core_32to224':int(((m>=32)&(m<=224)).sum()),
 'isolated_clear_holes_over_40px':sorted(holes,reverse=True),
 'source_hole_witnesses_approx':witness,'nearest_clear_centroid_drift_px':[min((float(np.linalg.norm(np.subtract(w,p[1]))) for p in holes),default=None) for w in witness],
 'comparison_boundary':'Rightmost overlay on baked source is a diagnostic, not a clean reconstruction.'}
open('qa.json','w').write(json.dumps(data,indent=2)+'\n')
print(json.dumps(data))
