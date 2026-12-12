from PIL import Image,ImageDraw
from scipy.ndimage import label
import numpy as np,json
p=np.array(Image.open('parent.png').convert('RGBA')); h,w=p.shape[:2]
origin=(1210,485)
outline=[(69,59),(91,51),(121,52),(155,53),(163,55),(164,65),(181,68),(190,65),(191,62),(212,68),(267,75),(314,77),(363,78),(410,77),(463,72),(510,62),(535,56),(553,59),(563,73),(555,158),(475,193),(203,181),(96,122)]
g=Image.new('1',(w,h));ImageDraw.Draw(g).polygon([(x+origin[0],y+origin[1]) for x,y in outline],1)
m=np.asarray(g)&(p[:,:,3]>0)
b=p.copy(); b[m]=0
lo,hi=(1210,485),(1820,700)
crop=p[lo[1]:hi[1],lo[0]:hi[0]].copy();crop[~m[lo[1]:hi[1],lo[0]:hi[0]]]=0
assert np.array_equal(b[~m],p[~m])
restored=b.copy();restored[m]=p[m];assert np.array_equal(restored,p)
for obj,name in [(b,'cleared.png'),(crop,'removed-foil.png')]:Image.fromarray(obj).save(name,optimize=True)
for bg,name in [('#d8d8da','light'),('#172032','dark')]:
 canvas=Image.new('RGB',(610,430),bg)
 for i,v in enumerate([p,b]):
  x=Image.fromarray(v[485:700,1210:1820]);canvas.paste(x,(0,215*i),x)
 canvas.save(name+'.jpg',quality=95)
anchors=[(1280,531),(1762,532)]
for x,y in anchors:assert np.array_equal(p[y-5:y+6,x-5:x+6],b[y-5:y+6,x-5:x+6])
print(json.dumps(dict(native=[w,h],removed=int(m.sum()),opaque_removed=int((m&(p[:,:,3]==255)).sum()),partial_removed=int((m&(p[:,:,3]<255)).sum()),foil_origin=list(lo),fixed_anchor_centres=anchors,exact_fixed_witness_patches=242,exact_rgba_replay=True,changed_outer_background=0),indent=2))
