from PIL import Image
from scipy.ndimage import binary_dilation
import numpy as np,json
P=Image.open('on.png').convert('RGB'); E=Image.open('off.png').convert('RGB'); B=Image.open('backing.png').convert('RGB')
a=np.asarray(P);e=np.asarray(E);b=np.asarray(B)
layers=[Image.open(n).convert('RGBA') for n in ('rib.png','torn.png')]
l,r=[np.asarray(X) for X in layers];x0=784; h,w=l.shape[:2]
g=(l[:,:,3]>0)&(r[:,:,3]==0)
diff=np.any(a!=e,axis=2)
gate=np.zeros(a.shape[:2],bool);gate[:h,x0:]=g
assert np.array_equal(gate,diff) and np.all(r[g]==0)
aa=l[:,:,3]>0;bb=r[:,:,3]>0
assert not (bb&~aa).any() and np.array_equal(l[~g],r[~g])
rema=binary_dilation(g,iterations=3)&~g&bb
R=[]
for i,L in enumerate(layers):
 S=B.copy();S.paste(L,(x0,0),L)
 ref=(a,e)[i];d=abs(np.array(S).astype('int16')-ref)
 R.append(dict(inside_selected_max=int(d[gate].max()),inside_selected_mae=float(d[gate].mean()),full_source_mean=float(d.mean()),in_flight_max=int(d[h:].max())))
z=np.any(g,axis=0);ys,xs=np.where(g)
fixed=[(1348,35),(1405,27),(1326,126),(1459,109)]
assert all(np.array_equal(a[y-2:y+3,x-2:x+3],e[y-2:y+3,x-2:x+3]) for x,y in fixed)
fields=dict(dims=P.size,removed_cells=int(g.sum()),outside_gate_changed=int((diff&~gate).sum()),held_exact_witnesses=fixed,added_cells=0,remaining_bright_adjacent=int(((r[:,:,3]>=128)&rema).sum()),odd_opaque_remnants_in_only_3px_rim=int(((r[:,:,3]==255)&rema).sum()),edited_world_bbox_xyxy=[int(xs.min())+x0,int(ys.min()),int(xs.max()+1)+x0,int(ys.max()+1)],all_rig_right_top_remains_frame_truncated=True,native_replays=R)
open('audit.json','w').write(json.dumps(fields,indent=2)+'\n');print(fields)
src=Image.new('RGB',(800,312));q=[P,E]
for i,Q in enumerate(q):
 src.paste(Q.crop((1118,0,1518,154)),(i*400,0))
 src.paste(Q.crop((494,370,894,528)),(i*400,154))
src.save('witness.jpg',quality=94)
