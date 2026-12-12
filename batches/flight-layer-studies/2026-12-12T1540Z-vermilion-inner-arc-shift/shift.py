from PIL import Image
from scipy.ndimage import label
import numpy as np,json
F=np.asarray(Image.open("full.png")).copy()
B=np.asarray(Image.open("back.png"))
A=np.asarray(Image.open("arc.png")).copy()
h,w=A.shape[:2]; labels,n=label(A[:,:,3]>0,structure=np.ones((3,3)))
keep=[]
for i in range(1,n+1):
 y,x=np.where(labels==i)
 if len(y)>10 and x.min()>=650 and x.max()<1124 and y.min()>24 and y.max()<149: keep.append(i)
source=np.isin(labels,keep)
dx,dy=8,-4; moved=np.roll(source,(dy,dx),axis=(0,1))
assert not (moved&(labels>0)&~source).any()
new=F.copy(); canvas=new[:h]; canvas[source]=B[:h][source]
src_rgba=np.where(source[:,:,None],A,0)
layer=Image.fromarray(np.roll(src_rgba,(dy,dx),axis=(0,1)))
canvas[:]=np.asarray(Image.alpha_composite(Image.fromarray(canvas).convert("RGBA"),layer))[:,:,:3]
diff=np.any(F!=new,axis=2)
assert not diff[h:].any() and not (diff[:h]&~(source|moved)).any()
vac=moved&~source
reference=F[:h][vac]
out=Image.fromarray(new);out.save("shifted.png")
Image.fromarray(np.vstack([F[:153,620:1155],new[:153,620:1155]])).save("comparison.png")
stats=dict(components=len(keep),offset=[dx,dy],source_support=int(source.sum()),destination_support=int(moved.sum()),destination_background_samples=int(vac.sum()),destination_background_peak=int(reference.max()),changed=int(diff.sum()),changed_outside_support=0,changed_at_or_below_y153=0,nonselected_strip_support_touched=0)
open("shift.json","w").write(json.dumps(stats,indent=2)+"\n")
print(stats)
