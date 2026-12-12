from PIL import Image
import numpy as np,json
out={}
for q in ['upper','underside']:
 a,b=[np.asarray(Image.open(q+'-'+k+'.png').convert('RGBA')).astype(int) for k in ['shared','tinted']]
 x,y=a[:,:,3],b[:,:,3]; aa=abs(x-y); d=abs(a[:,:,:3]-b[:,:,:3]);m=(x>0)&(x<255)
 out[q]=dict(size=list(a.shape[1::-1]),alpha_difference_count=int((aa!=0).sum()),zero_alpha_pixels=int((x==0).sum()),partial=int(m.sum()),partial_rgb_mean=float(d[m].mean()),peak_delta=float(d.max()),alpha_max_error=int(aa.max()),alpha_mean_error=float(aa.mean()),alpha_error_over_8_count=int((aa>8).sum()),zero_membership_changes=int(((x==0)!=(y==0)).sum()))
print(json.dumps(out,indent=2))
