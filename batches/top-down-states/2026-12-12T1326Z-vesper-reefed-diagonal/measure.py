from PIL import Image
import numpy as np
import sys,json
A=Image.open(sys.argv[1]).convert('RGBA'); I=Image.open(sys.argv[2])
assert I.mode=='RGBA' and I.size==A.size
a,b=np.array(A),np.array(I); da=np.any(a!=b,axis=2)&((a[:,:,3]>0)|(b[:,:,3]>0));fixed=da.copy();fixed[:380,1100:]=False
def bg(c,z):
 x=Image.new('RGBA',z.size,(c,c,c,255));return np.asarray(Image.alpha_composite(x,z).convert('RGB'),dtype=np.float32)
x,y=bg(68,A),bg(68,I)
def anchor(cx,cy):
 aa=x[cy-9:cy+10,cx-9:cx+10];aa=aa-aa.mean();best=(-2,None)
 for dy in range(-25,26):
  for dx in range(-30,31):
   z=y[cy+dy-9:cy+dy+10,cx+dx-9:cx+dx+10]; z=z-z.mean()
   sc=float((aa*z).sum()/(np.linalg.norm(aa)*np.linalg.norm(z)+1e-6))
   if sc>best[0]:best=(sc,(dx,dy))
 return best
stats=dict(size=I.size,alpha_zero=int((b[:,:,3]==0).sum()),alpha_partial=int(((b[:,:,3]>0)&(b[:,:,3]<255)).sum()), alpha_opaque=int((b[:,:,3]==255).sum()),new_alpha_zero_target=int(((a[:380,1100:,3]>0)&(b[:380,1100:,3]==0)).sum()),other_fragments_changed=int(fixed.sum()),left_y_shoe_anchor_at_1154_38=anchor(1154,38),right_end_shoe_anchor_at_1725_48=anchor(1725,48))
print(stats);open('/tmp/v1326/qc.json','w').write(json.dumps(stats,indent=2)+'\n')
for c,n in [(19,'dark'),(229,'light')]:
 p=Image.new('RGBA',I.size,(c,c,c,255));Image.alpha_composite(p,I).convert('RGB').resize((887,444),Image.Resampling.LANCZOS).save('/tmp/v1326/'+n+'.jpg',quality=90)
