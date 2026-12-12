from PIL import Image,ImageDraw
import numpy as np
import json
from pathlib import Path
src=Image.open('glass-finer.png').convert('RGB')
donor=Image.open('donor.png').convert('RGBA')
# Fit to four structural contacts at native scale. Hand trace is a conservative
# permission mask: keeps side posts and the shaped sill out of the moving layer.
orig=(760,40); limit=(500,357)
fit=(104,19,406,331)
a=donor.crop((250,36,1232,1037)).resize((302,312),Image.Resampling.LANCZOS)
layer=Image.new('RGBA',limit);layer.paste(a,fit[:2])
guard=Image.new('L',limit)
edge=[(107,20),(138,23),(177,31),(210,35),(248,35),(304,36),(371,29),(404,22),(402,124),(405,234),(402,313),(377,318),(369,328),(213,328),(207,318),(108,315),(110,257),(104,174),(107,85)]
ImageDraw.Draw(guard).polygon(edge,fill=255)
A=np.asarray(layer)[:,:,3].copy();G=np.asarray(guard);A[G==0]=0
layer.putalpha(Image.fromarray(A))
full=Image.new('RGBA',src.size);full.paste(layer,orig);full.save('silica-curtain-native.rgba.png')
assert not (A[G==0]>0).any()
A1=np.asarray(a)[:,:,3];solid=int((A>=250).sum());present=int((A>0).sum())
Path('fit.json').write_text(json.dumps(dict(native_canvas=list(src.size),input_crop_origin=orig,input_crop_xywh=[760,40,500,357],anchor_box_native=[864,59,1166,371],exclusion_polygon_crop=edge,donor_size=list(donor.size),fit_bounds_rgba=full.getchannel('A').getbbox(),alpha_nonzero=present,alpha_ge_250=solid,alpha_lt_250_nonzero=present-solid,alpha_zero_pixels=src.width*src.height-present,overlap_outside_guard=0),indent=2)+'\n')
def on(rgb):
 bg=Image.new('RGBA',limit,rgba:=(*rgb,255));bg.alpha_composite(layer)
 return bg.convert('RGB')
S=src.crop((760,40,1260,397))
proof=Image.new('RGB',(1500,357))
for i,x in enumerate((S,on((25,30,43)),on((197,191,174)))):proof.paste(x,(i*500,0))
proof.save('proof.jpg',quality=94)
