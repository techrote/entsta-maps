from PIL import Image
import numpy as np,json
from scipy.ndimage import binary_dilation,gaussian_filter
src=np.asarray(Image.open('crop.png').convert('RGB')).astype(float)
d=np.asarray(Image.open('reveal-donor.png').convert('RGB').resize((834,249),Image.Resampling.LANCZOS)).astype(float)
f=np.asarray(Image.open('frost-arc.rgba.png'))[:,:,3]
seed=binary_dilation(f>=12,iterations=12)
vac=binary_dilation(d.max(2)>31,iterations=4)
copper=(src[:,:,0]-src[:,:,2]>14)&(src[:,:,0]>40)
yy,xx=np.indices(f.shape)
edge=np.interp(xx,[0,65,160,245,345,460,520,572,684,754,833],[203,218,206,188,146,98,69,55,55,71,85])
clear_above=(yy<edge)&~vac
protect=vac|(copper&~clear_above)
mask=(gaussian_filter(seed.astype(float),2.0)*255).round().clip(0,255).astype('uint8')
mask[protect]=0
mask[mask<8]=0
delta=np.median((src[:22,95:560]-d[:22,95:560]).reshape(-1,3),axis=0)
rgba=np.dstack([np.rint((d+delta).clip(0,255)).astype('uint8'),mask])
im=Image.fromarray(rgba); im.save('frost-reveal.rgba.png')
o=Image.fromarray(src.astype('uint8')).convert('RGBA')
off=Image.alpha_composite(o,im)
p=np.asarray(off)[:,:,:3]; change=(p!=src).any(axis=2)
assert not change[mask==0].any() and not change[protect].any()
view=Image.new('RGB',(834,498));view.paste(o.convert('RGB'));view.paste(off.convert('RGB'),(0,249))
view.save('reveal-preview.jpg',quality=88,optimize=True)
print(json.dumps(dict(changed=int(change.sum()),mask=int((mask>0).sum()),guarded=int(protect.sum()),offset=delta.tolist(),touching_frost=int(((f>=12)&protect).sum()))))
