from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import label
import numpy as np,json
s=np.asarray(Image.open('glass-active.png').convert('RGB'))
d=np.asarray(Image.open('top-donor.png').convert('RGB').resize((500,357),Image.Resampling.LANCZOS))
M=Image.new('L',(500,357))
ImageDraw.Draw(M).polygon([(113,30),(150,31),(179,34),(218,39),(270,39),(317,39),(355,37),(388,31),(396,30),(394,50),(114,50)],fill=255)
m=np.asarray(M.filter(ImageFilter.GaussianBlur(1.0))).copy()
m[:27]=0;m[53:]=0;m[:,:109]=0;m[:,400:]=0
# Donor still has a silver ridge: sample below that ridge on the same rib.
delta=18
copy=np.roll(d,-delta,axis=0)
patch=np.dstack([copy,m]); Image.fromarray(patch,'RGBA').save('cap-halo-repair.rgba.png')
r=Image.alpha_composite(Image.fromarray(s).convert('RGBA'),Image.fromarray(patch,'RGBA')).convert('RGB');r.save('glass-qc.png')
r=np.asarray(r)
def bright(a):
 p=a.astype(int)
 return (p[:,:,2]>72)&(p[:,:,2]>p[:,:,0]+12)
changed=np.any(s!=r,2)
print('glass',int(changed.sum()),int((changed&(m==0)).sum()),int((bright(s)&(m>127)).sum()),int((bright(r)&(m>127)).sum()))
