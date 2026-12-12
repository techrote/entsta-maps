from PIL import Image,ImageDraw
from pathlib import Path
import numpy as np,math,json
D=Image.open('donor.png').convert('RGBA')
S=Image.open('input.png').convert('RGBA')
A=(215,64);B=(482,125)
L=(31,37,1918,500); scale=267/(L[2]-L[0])
# Aspect-preserving native footprint, deliberately no local warping to hide anchor errors.
O=D.crop(L).resize((267,round((L[3]-L[1])*scale)),Image.Resampling.LANCZOS)
proto=Image.new('RGBA',S.size); proto.paste(O,(A[0],59)); proto.save('adjacent-ribbon.rgba.png')
# Approximate observed strap centers in the donor, checked against imagegen outline.
strap=[(243,176),(800,325)]
pix=[(A[0]+(x-L[0])*scale,59+(y-L[1])*scale) for x,y in strap]
out=dict(reference_origin=[1095,185],native=[630,220],requested_brackets=[A,B],dropped_donor_extent=L,nominal_scale=scale,strap_centers_in_donor_approx=strap,strap_centers_fitted_approx=pix,residuals_px=[math.dist(a,b) for a,b in zip(pix,[A,B])],rgba_nonzero=int((np.asarray(proto)[:,:,3]>0).sum()),partially_transparent=int(((np.asarray(proto)[:,:,3]>0)&(np.asarray(proto)[:,:,3]<255)).sum()))
def view(i,col):
 a=Image.new('RGBA',i.size,(*col,255));a.alpha_composite(i);return a.convert('RGB')
q=Image.new('RGB',(630,660))
for j,im in enumerate((view(S,(20,34,48)),view(proto,(20,34,48)),view(proto,(208,205,192)))):
 dd=ImageDraw.Draw(im)
 for x,y in (A,B):dd.ellipse((x-3,y-3,x+3,y+3),outline='#edc856',width=1)
 if j: 
  for x,y in pix:dd.ellipse((x-3,y-3,x+3,y+3),outline='#f57153',width=1)
 q.paste(im,(0,220*j))
q.save('registration.jpg',quality=96)
Path('fit.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
