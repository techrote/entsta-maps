from PIL import Image
import numpy as np,json
from scipy.ndimage import binary_dilation
p=np.array(Image.open('source.png').convert('RGB')); fg=np.array(Image.open('scout.png').convert('RGBA'))
x,y,w,h=1320,420,110,46
t=p[y:y+h,x:x+w];land=fg[:,:,3]!=0
out=p.copy(); sub=out[y:y+h,x:x+w]
a=np.median(np.concatenate([t[:,:12],t[:,-10:]],axis=1),axis=1)
sub[land]=np.uint8(np.rint(np.broadcast_to(a[:,None,:],t.shape)[land]))
changes=np.any(out!=p,axis=2); gate=np.zeros(p.shape[:2],dtype=bool);gate[y:y+h,x:x+w]=land
assert not np.any(changes&~gate)
inmask=sub[land].astype(float); band=binary_dilation(land)&~land
blend=np.rint(fg[:,:,:3].astype(float)*(fg[:,:,3:]/255)+sub*(1-fg[:,:,3:]/255))
no=np.max(np.abs(blend[land]-t[land]),axis=1)
o=Image.fromarray(out);o.save('backing.png',optimize=True)
panel=Image.fromarray(np.concatenate([t,sub,np.uint8(blend)],axis=1)).resize((990,138),Image.Resampling.NEAREST);panel.save('before-off-replay.png')
dark=np.max(sub,axis=2);print(json.dumps(dict(origin=[x,y],native=[1774,887],alpha_support=int(land.sum()),actual_changed=int(changes.sum()),out_of_gate_changes=int((changes&~gate).sum()),max_radius_map=1,median_rgb=np.median(inmask,axis=0).tolist(),outer_rim_count=int(band.sum()),outer_rim_max=int(dark[band].max()),replaced_max=int(dark[land].max()),replay_exact=int((no==0).sum()),replay_max_delta=float(no.max())),indent=2))
