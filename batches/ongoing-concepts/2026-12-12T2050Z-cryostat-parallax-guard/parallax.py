from PIL import Image
import numpy as np,json,hashlib
from pathlib import Path
pins={'parent.png':'a20e5be73a623d1452bb87ffc38cba168402c6c7','rotor.png':'0173b6db8c5a388cbafe2fb9afa80d4c59847b85','off.png':'044b58ef67796a279a7721524729f0a5d83a34a6'}
for n,s in pins.items():
 r=Path(n).read_bytes();assert hashlib.sha1(f'blob {len(r)}\0'.encode()+r).hexdigest()==s
p=Image.open('parent.png').convert('RGB');rotor=Image.open('rotor.png').convert('RGBA');off=Image.open('off.png').convert('RGB')
ox,oy=208,283;cx,cy=244.2,320.
yy,xx=np.mgrid[0:74,0:72]
d=np.hypot((xx+ox-cx)/29.4,(yy+oy-cy)/30.5)
g=np.clip((.963-d)/.070,0,1);g=g*g*(3-2*g)
native=np.asarray(p);ref=native[oy:oy+74,ox:ox+72];empty=np.asarray(off)
assert np.array_equal(empty[d>=1],ref[d>=1])
arr=np.array(rotor.rotate(25,Image.Resampling.BICUBIC,center=(36.7,37.5)))
arr[:,:,3]=np.rint(arr[:,:,3]*g).astype('uint8')
arr[arr[:,:,3]==0,:3]=0
patch=Image.alpha_composite(off.convert('RGBA'),Image.fromarray(arr)).convert('RGB')
orig_delta=(np.abs(ref.astype('int16')-empty)>4).any(axis=2)
assert orig_delta.any()
flight=(421,507)
def test(dx,dy):
 out=p.copy();out.paste(patch,(ox+dx,oy+dy))
 outa=np.asarray(out)
 # Mark the visually changed empty-receiver support not covered by the translated rectangular patch.
 outside=(xx<dx)|(xx>=dx+72)|(yy<dy)|(yy>=dy+74)
 # Rigid housing follows parent. Detect an authored receiver change pasted beyond its existing bore.
 yy2,xx2=np.mgrid[0:74,0:72];shifted_d=np.hypot((xx2+ox+dx-cx)/29.4,(yy2+oy+dy-cy)/30.5)
 outside_rotor=(arr[:,:,3]>0)&(shifted_d>=1)
 outside_receiver=orig_delta&(shifted_d>=1)
 h, w = flight
 assert np.array_equal(native[h:w],outa[h:w])
 return out,{'dx':dx,'dy':dy,'old_receiver_support_uncovered':int((orig_delta&outside).sum()),'rotor_pixels_pasted_over_housing':int(outside_rotor.sum()),'receiver_pixels_pasted_over_housing':int(outside_receiver.sum()),'minimum_overscan_sides_px':[max(dx,0),max(dy,0),max(-dx,0),max(-dy,0)]}
rows=[test(dx,dy)[1] for k in (0,1,2,4,8,12) for dx,dy in ([(0,0)] if k==0 else [(-k,0),(k,0),(0,-k),(0,k)])]
box=(188,263,300,377)
refp=p.crop(box)
offp=p.copy();offp.paste(off,(ox,oy))
grid=Image.new('RGB',(336,228))
for i,im in enumerate([p,offp,test(0,0)[0],test(4,0)[0],test(8,0)[0],test(12,0)[0]]):
 grid.paste(im.crop(box),(i%3*112,i//3*114))
grid.resize((1008,684),Image.Resampling.NEAREST).save('native-detail.jpg',quality=94)
thumbs=Image.new('RGB',(887,887))
for i,im in enumerate([offp,test(0,0)[0]]):
 im.thumbnail((887,444));thumbs.paste(im,(0,443*i))
thumbs.save('map-swap.jpg',quality=92)
print(rows);Path('qc.json').write_text(json.dumps({'input_git_blobs':pins,'origin':[ox,oy],'patch_size':[72,74],'flight_band':flight,'flight_band_changed_pixels':0,'overscan_sides_order':'left top right bottom','poses':rows},indent=2)+'\n')
