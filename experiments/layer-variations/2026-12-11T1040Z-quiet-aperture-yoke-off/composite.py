from PIL import Image,ImageDraw,ImageFilter,ImageChops
from pathlib import Path
import numpy as np,sys,json
from scipy.ndimage import distance_transform_edt
S,D,Y=map(Image.open,sys.argv[1:4]);out=Path(sys.argv[4]);assert S.size==D.size==Y.size==(1774,887)
S=S.convert('RGBA');D=D.convert('RGBA')
a=np.asarray(Y.convert('RGBA'))[:,:,3]
core=(a>=16)
shadow=Image.new('L',S.size)
ImageDraw.Draw(shadow).polygon([(309,766),(375,783),(624,790),(709,835),(727,872),(705,886),(208,886),(194,854),(180,840),(196,814),(279,787)],fill=255)
core |= np.asarray(shadow)>0
dist=distance_transform_edt(~core)
mask=np.rint(255*np.clip((24-dist)/14,0,1)).astype('uint8')
D.putalpha(Image.fromarray(mask)); arr=np.asarray(D).copy();arr[mask==0]=0
D=Image.fromarray(arr);D.save(out/'yoke-off.rgba.png',optimize=True)
C=Image.alpha_composite(S,D)
diff=np.any(np.asarray(C)!=np.asarray(S),2);assert not (diff & (mask==0)).any()
rn={'left lamp and ladder above lower deck':[78,317,344,580],'right hut':[1498,419,1774,600],'central main walkway':[773,558,1478,679],'planet':[1350,0,1774,208]}
q={'dimensions':S.size,'mask_bounds_half_open':D.getchannel('A').getbbox(),'mask_nonzero':int((mask>0).sum()),'rgb_changed':int(diff.sum()),'changed_outside_mask':int((diff&(mask==0)).sum()),'regions':{k:{'box_half_open':v,'changed':int(diff[v[1]:v[3],v[0]:v[2]].sum())} for k,v in rn.items()}}
assert not any(v['changed'] for v in q['regions'].values())
(out/'measurements.json').write_text(json.dumps(q,indent=2)+'\n')
box=(168,580,789,887);z=Image.new('RGB',(1242,658),'#22252b');d=ImageDraw.Draw(z)
for i,(label,img) in enumerate([('Original / yoke on',S),('Bounded swap / yoke off',C),('Generated donor / local crop',D.convert('RGB')),('Swap alpha / local crop',D.getchannel('A'))]):
 x=i%2*621; y=i//2*329; d.text((x+8,y+5),label,fill='white');z.paste(img.crop(box).convert('RGB'),(x,y+21))
z.save(out/'comparison.jpg',quality=84,optimize=True)
print(q)
