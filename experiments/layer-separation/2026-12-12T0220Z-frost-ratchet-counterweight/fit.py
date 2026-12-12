"""Known native crop, one affine five-hole fit; offline validation, never a final composite."""
from pathlib import Path
import json
from PIL import Image
import numpy as np
from scipy.ndimage import label,center_of_mass
src=Image.open('perforated-crop.png').convert('RGB')
gen=Image.open('donor.png');assert gen.mode=='RGBA'
native=np.array([[42.6,53.2],[78.5,48.4],[37.9,88.0],[64.6,86.0],[89.7,84.0]])
def holes(a,min_area):
 masks=np.asarray(a)<128
 lab,n=label(masks);outside=set(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]])
 counts=np.bincount(lab.ravel())
 h=np.array([center_of_mass(masks,lab,i)[::-1] for i in range(1,n+1) if i not in outside and counts[i]>=min_area])
 assert h.shape==(5,2),h
 h=h[h[:,1].argsort()]
 return np.vstack([h[:2][h[:2,0].argsort()],h[2:][h[2:,0].argsort()]])
g=holes(gen.getchannel('A'),500)
x=np.c_[native,np.ones(5)]
co,*_=np.linalg.lstsq(x,g,rcond=None)
fit=gen.convert('RGBa').transform(src.size,Image.Transform.AFFINE,co.T.reshape(-1),Image.Resampling.BICUBIC).convert('RGBA')
mask=np.asarray(fit.getchannel('A')).copy(); mask[mask>=248]=255; mask[mask<=2]=0; fit.putalpha(Image.fromarray(mask))
fit.save('counterweight-crop.rgba.png')
a=fit.getchannel('A')
out=Image.new('RGBA',(1774,887));out.paste(fit,(826,71));out.save('counterweight-native.rgba.png')
measured=holes(a,10)
errors=np.linalg.norm(measured-native,axis=1)
clear=[int(np.asarray(a)[round(y),round(x)]) for x,y in native]
assert all(t==0 for t in clear)
qa=dict(origin=[826,71],native=[1774,887],crop=src.size,donor=gen.size,source_hole_centres_estimate=native.tolist(),fitted_hole_centres=measured.tolist(),errors_px=errors.tolist(),zero_alpha_pixels=int((np.asarray(a)==0).sum()),fractional_alpha_pixels=int(((np.asarray(a)>0)&(np.asarray(a)<255)).sum()),opaque_pixels=int((np.asarray(a)==255).sum()),hole_centre_alpha=clear,fit_coefficients=co.T.reshape(-1).tolist())
Path('qa.json').write_text(json.dumps(qa,indent=2)+'\n')
dark,light=Image.new('RGBA',src.size,'#262b37'),Image.new('RGBA',src.size,'#e2dcd0')
for z in [dark,light]:z.alpha_composite(fit)
preview=Image.new('RGB',(src.width*3*2,src.height*2))
for i,im in enumerate([src,dark,light]):preview.paste(im.convert('RGB').resize((src.width*2,src.height*2),Image.Resampling.NEAREST),(src.width*2*i,0))
preview.save('matte-qa.jpg',quality=92)
print(qa)
