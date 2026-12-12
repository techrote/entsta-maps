from PIL import Image,ImageDraw
import numpy as np,json
from pathlib import Path
P=Image.open('plate.png').convert('RGBA'); B=Image.open('broadside.png').convert('RGBA')
X,Y,W,H=1650,730,124,71
crop=P.crop((X,Y,X+W,Y+H))
m=Image.new('L',(4*W,4*H));d=ImageDraw.Draw(m)
def pt(a):return [(int((x-X)*4),int((y-Y)*4)) for x,y in a]
def line(a,width):d.line(pt(a),fill=255,width=int(width*4),joint='curve')
def ell(box):d.ellipse(pt(box),fill=255)
line([(1669,765),(1773.8,765)],3.8)
line([(1668,794),(1773.8,795)],3.0)
line([(1668.6,756),(1668.6,793)],3.8)
ell([(1666.4,751.1),(1670.5,755.3)])
ell([(1667.2,749),(1669.5,751.1)])
ell([(1665.2,761.6),(1671.1,767.4)])
for x in [1706.5,1738,1771]:
 line([(x,795),(x,785),(x-.2,781)],2.5)
 line([(x,785),(x+3,776),(x+8,771),(x+14,768),(x+20,768),(x+27,775),(x+31,785)],2.1)
line([(1676,794),(1676,784),(1675,777),(1680,770),(1686.5,767.5),(1694,767.5),(1700,774),(1704,782),(1706.5,786)],2.0)
mask=m.resize((W,H),Image.Resampling.LANCZOS)
alpha=np.asarray(mask).copy();alpha[alpha<8]=0
mask=Image.fromarray(alpha);rgba=crop.copy();rgba.putalpha(mask);rgba.save('rail-core.rgba.png')
# Registration proof only: show a 48%-opacity model over the unchanged plate,
# then place only the measured absolute rail core back in front.
g=Image.new('RGBA',P.size);b=B.resize((410,300),Image.Resampling.LANCZOS)
b.putalpha(b.getchannel('A').point(lambda x:round(x*.48)));g.paste(b,(1390,553))
blend=Image.alpha_composite(P,g).crop((X,Y,X+W,Y+H))
res=Image.alpha_composite(blend,rgba)
R,F,O,C=[np.asarray(z)[:,:,:3] for z in (res,blend,crop,rgba)]
exact=int(((R==O).all(2)&(alpha==255)).sum());opaque=int((alpha==255).sum());assert exact==opaque
outside=int(((R!=F).any(2)&(alpha==0)).sum());assert outside==0
witnesses=[(1688,783),(1720,786),(1754,787)]
assert all(int(alpha[y-Y,x-X])==0 for x,y in witnesses)
stats=dict(origin=[X,Y],native_crop_dimensions=[W,H],opaque_pixels=opaque,zero_pixels=int((alpha==0).sum()),partial=int(((alpha>0)&(alpha<255)).sum()),changed_outside_mask=outside,restored_exact_core=exact,in_model_occlusion=int(((F!=O).any(2)&(alpha>=16)).sum()),three_clear_spans=witnesses)
Path('occlusion.json').write_text(json.dumps(stats,indent=2)+'\n')
preview=Image.new('RGB',(4*W,2*H),(20,24,35))
bg=Image.new('RGBA',(W,H),(20,24,35,255));bg.alpha_composite(rgba)
for i,z in enumerate((crop,bg,blend,res)):preview.paste(z.convert('RGB'),(i*W,0))
preview=preview.crop((0,0,4*W,H)).resize((4*W*2,H*2),Image.Resampling.NEAREST)
preview.save('proof.jpg',quality=96)
