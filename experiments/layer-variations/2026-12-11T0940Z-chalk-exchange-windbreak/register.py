from PIL import Image, ImageDraw
import numpy as np, json,sys
from pathlib import Path
src,donor,out=sys.argv[1:]
out=Path(out)
orig=Image.open(src).convert('RGBA')
raw=Image.open(donor).convert('RGBA')
arr=np.asarray(raw).copy()
# Strong silhouette is inside this padded source crop; retain its unthresholded edge alpha.
crop=(434,535,910,789)
keep=np.zeros(arr.shape[:2],bool); x0,y0,x1,y1=crop; keep[y0:y1,x0:x1]=True
removed=int(np.count_nonzero(arr[:,:,3][~keep])); maxremoved=int(np.max(arr[:,:,3][~keep])); arr[~keep]=0
# x' = .885*(x-441)+463; y' = .64*(y - top(x)) + top(x)+2.
# top(x)=625-.091*x; Pillow consumes inverse coordinates.
k=.885;b=463-k*441
tf=(1/k,0,-b/k,.36*.091/(.64*k),1/.64,(-.36*.091*b/k-.36*625-2)/.64)
layer=Image.fromarray(arr).transform(orig.size,Image.Transform.AFFINE,tf,Image.Resampling.BICUBIC)
layer.save(out/'windbreak.rgba.png',optimize=True)
merged=Image.alpha_composite(orig,layer)
a=np.asarray(layer)[:,:,3]; delta=np.any(np.asarray(orig)!=np.asarray(merged),2)
def region(box,ar):
 x0,y0,x1,y1=box; return int(np.count_nonzero(ar[y0:y1,x0:x1]))
regions={'open lower mesh window':[510,716,834,743],'left foot':[418,804,524,859],'right foot':[849,780,949,829],'bowls':[906,685,1018,767]}
assert not np.any(delta & (a==0))
for box in regions.values(): assert region(box,delta)==0
q={'plate_dimensions':orig.size,'donor_dimensions':raw.size,'source_crop_half_open':crop,'raw_nonzero_samples_outside_crop':removed,'maximum_removed_alpha':maxremoved,'inverse_affine':tf,'registered_alpha':{str(t):{'count':int((a>=t).sum()),'bounds_half_open':Image.fromarray((a>=t).astype('uint8')).getbbox()} for t in [1,16,128,250,255]},'changed_pixels':int(delta.sum()),'changed_at_alpha_zero':0,'regions':{k:{'box_half_open':v,'changed':region(v,delta)} for k,v in regions.items()}}
(out/'measurements.json').write_text(json.dumps(q,indent=2)+'\n')
def matte(back):
 return Image.alpha_composite(Image.new('RGBA',orig.size,back),layer)
panels=[('Original / off',orig),('Registered / on',merged),('Insert / pale matte',matte('#e1d6c5')),('Insert / dark matte',matte('#272c30'))]
box=(405,520,1022,867); w=617; h=347
board=Image.new('RGB',(2*w,2*(h+23)), '#20232a'); d=ImageDraw.Draw(board)
for i,(title,img) in enumerate(panels):
 x=(i%2)*w; y=(i//2)*(h+23); d.text((x+8,y+6),title,fill='white'); board.paste(img.crop(box).convert('RGB'),(x,y+23))
board.save(out/'comparison.jpg',quality=87,optimize=True)
print(json.dumps(q))
