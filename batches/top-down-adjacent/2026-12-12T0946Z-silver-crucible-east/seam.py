from PIL import Image
from scipy.ndimage import label,distance_transform_edt
import numpy as np,json
from pathlib import Path
W=Image.open('crucible.png').convert('RGBA'); E=Image.open('crucible-east.png').convert('RGBA')
A=np.asarray(W)[:,:,3]; B=np.asarray(E)[:,:,3]
def runs(q):
 out=[]; start=None
 for i,b in enumerate(np.r_[q,False]):
  if b and start is None:start=i
  if not b and start is not None:out.append([start,i]);start=None
 return out
C=np.concatenate([A,B],axis=1)
d=distance_transform_edt(C<16)
labels,_=label(d>8)
west=set(labels[:,0])-{0};east=set(labels[:,-1])-{0}
common=west&east
center=int(labels[450,890])
result={'expected_origin':[1774,0],'sizes':[list(W.size),list(E.size)],'native_24px_edge_shared_open':runs(np.all(A[:,-24:]<16,1)&np.all(B[:,:24]<16,1)),
'last_west_column_opaque_runs':runs(A[:,-1]>=32),'first_east_column_opaque_runs':runs(B[:,0]>=32),
'east_clear':int((B==0).sum()),'east_partial':int(((B>0)&(B<255)).sum()),'east_opaque':int((B==255).sum()),
'radius8_outer_edges_connected':bool(common),'radius8_central_basin_in_outer_component':center in common}
Path('seam.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
for n,color in [('dark',(24,25,35,255)),('light',(215,206,190,255))]:
 p=Image.new('RGBA',(708,887),color)
 p.alpha_composite(W.crop((1420,0,1774,887)),(0,0)); p.alpha_composite(E.crop((0,0,354,887)),(354,0))
 p.convert('RGB').save('seam-'+n+'.jpg',quality=94)
