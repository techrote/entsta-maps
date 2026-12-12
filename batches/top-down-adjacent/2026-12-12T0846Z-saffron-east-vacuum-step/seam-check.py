from PIL import Image
import numpy as np,json
from scipy.ndimage import label
from pathlib import Path
P=np.asarray(Image.open('west.png'))[:,:,3]
E=np.asarray(Image.open('east.png'))[:,:,3]
assert P.shape==E.shape==(887,1774)
def intervals(test):
 q=np.where(test)[0];return [(int(z[0]),int(z[-1])+1) for z in np.split(q,np.where(np.diff(q)!=1)[0]+1) if len(z)]
r={}
for t in (0,15):
 good=~((P[:,-24:]>t).any(1)|(E[:,:24]>t).any(1))
 r[str(t)]=intervals(good)
anchors={}
for name,A in [('west',P),('east',E)]:
 ranges=[]
 for ly,hy in [(70,296),(510,810)]:
  Y,X=np.where(A[ly:hy]>15);ranges.append([int(X.min()),int(X.max())+1,int(Y.min())+ly,int(Y.max())+ly+1])
 anchors[name]=ranges
belt=(E[365:420]<16).all(0)
out=dict(proposed_east_origin=[1774,0],joint_rows_open_under_threshold=r,alpha_zero_east=int((E==0).sum()),alpha_255_east=int((E==255).sum()),native_horizontal_witness_y365_to420_fullwidth_east=bool(belt.all()),anchor_intervals_x0_x1_y0_y1=anchors)
s=E<16
lbl,_=label(E==0)
ids=np.unique(np.r_[lbl[0],lbl[-1],lbl[:,0],lbl[:,-1]])
counts=np.bincount(lbl.ravel())
out['east_enclosed_alpha0_holes_over_100px']=int(sum(v>100 for i,v in enumerate(counts) if i>0 and i not in ids))
Path('join.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
