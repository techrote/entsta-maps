from PIL import Image
import numpy as np,json
from scipy.ndimage import label
p=Image.open('parent.png').convert('RGBA'); e=Image.open('east.png')
assert p.size==e.size and e.mode=='RGBA'; w,h=p.size; a=np.asarray(p.getchannel('A')); b=np.asarray(e.getchannel('A'))
good=np.all(a[:,-24:]==0,axis=1)&np.all(b[:,:24]==0,axis=1)
runs=[(int(q[0]),int(q[-1])+1) for q in np.split(np.flatnonzero(good),np.where(np.diff(np.flatnonzero(good))!=1)[0]+1) if len(q)]
r=[]
for k,lo,hi in [('boom',250,327),('upper foil',480,585),('lower foil',610,806)]:
 wa=a[lo:hi,-3:].mean(axis=1); wb=b[lo:hi,:3].mean(axis=1);yy=np.arange(lo,hi)
 r.append(dict(part=k,west_support_rows=int((wa>20).sum()),east_support_rows=int((wb>20).sum()),joint_support_rows=int(((wa>20)&(wb>20)).sum()),west_alpha_centroid=float(np.dot(yy,wa)/wa.sum()) if wa.sum() else None,east_alpha_centroid=float(np.dot(yy,wb)/wb.sum()) if wb.sum() else None))
print(json.dumps(dict(grid=[1,0],east_origin=[w,0],size=[w,h],zero=int((b==0).sum()),partial=int(((b>0)&(b<255)).sum()),opaque=int((b==255).sum()),run_24_guards=runs,witnesses=r),indent=2))
for bg,n in [('#d6d5ca','light'),('#1e2830','dark')]:
 v=Image.new('RGB',(2*w,h),bg);v.paste(p,(0,0),p);v.paste(e,(w,0),e)
 v.crop((w-250,0,w+250,h)).save(n+'-join.jpg',quality=94);v.thumbnail((1060,450));v.save(n+'-pair.jpg',quality=91)
