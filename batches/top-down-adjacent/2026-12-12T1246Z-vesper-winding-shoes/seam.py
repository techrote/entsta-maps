from PIL import Image
import numpy as np, json
from scipy.ndimage import label,distance_transform_edt,binary_erosion
W,E=[Image.open(i+'.png').convert('RGBA') for i in ('west','east')];assert W.size==E.size==(1774,887)
a,b=[np.asarray(im)[:,:,3] for im in (W,E)];A=np.hstack((a,b))
def runs(y):
 return [list(map(int,(v[0],v[-1]+1))) for v in np.split(np.where(y)[0],np.where(np.diff(np.where(y)[0])!=1)[0]+1) if len(v)]
band=runs(np.all(A[:,1734:1814]==0,axis=1));safe=distance_transform_edt(A<=16)>8
L,_=label(safe); ids=[int(L[y,x]) for x,y in [(0,445),(1040,350),(1774,460),(3547,460)]]
aw=np.argwhere(a[:190,:][:,1650:]>127)
be=np.argwhere(b[:140,:250]>127)
ez=binary_erosion(b>=200,iterations=4)
receipt={'origin_east':[1774,0],'zero_alpha_seam_runs_half_open_y':band,'same_open_component_from_west_pocket_to_east_edge':len(set(ids[1:]))==1 and ids[1]!=0,'components':ids,'east_opaque':int(np.count_nonzero(b==255)),'east_eroded_core':int(ez.sum()),'east_opaque_eroded':int(np.count_nonzero(ez&(b==255))),'west_spar_rightmost_native_x':int(aw[:,1].max()+1650),'east_receiver_leftmost_world_x':int(be[:,1].min()+1774),'west_top_witness_box_xyxy':[int(aw[:,1].min()+1650),int(aw[:,0].min()),int(aw[:,1].max()+1650),int(aw[:,0].max())],'east_receiver_box_world_xyxy':[int(be[:,1].min()+1774),int(be[:,0].min()),int(be[:,1].max()+1774),int(be[:,0].max())]}
print(receipt);open('seam.json','w').write(json.dumps(receipt,indent=2)+'\n')
for tone,n in [(27,'dark'),(226,'light')]:
 out=Image.new('RGBA',(3548,887),(tone,tone,tone,255));out.alpha_composite(W);out.alpha_composite(E,(1774,0));out.thumbnail((1440,500));out.convert('RGB').save(n+'.jpg',quality=91)
