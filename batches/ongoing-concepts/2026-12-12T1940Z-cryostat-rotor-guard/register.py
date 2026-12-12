"""Assemble two static Cryostat rotor poses without touching housing or flight plane."""
import json
import numpy as np
from PIL import Image
parent=Image.open('parent.png').convert('RGB')
old=Image.open('rotor.png').convert('RGBA')
off=Image.open('off.png').convert('RGB')
assert parent.size==(1774,887) and old.size==off.size==(72,74)
x0,y0=208,283
w,h=old.size
cx,cy=244.2,320.
origin=(cx-x0+.5,cy-y0+.5) # Pillow measures center in pixel-edge coordinates.
native=np.asarray(parent)
original=parent.crop((x0,y0,x0+w,y0+h))
p=np.asarray(original)
q=np.asarray(off)
y,x=np.indices((h,w),dtype=float)
distance=np.sqrt(((x+x0-cx)/29.4)**2+((y+y0-cy)/30.5)**2)
outside=distance>=1
assert np.array_equal(p[outside],q[outside])
guard=np.clip((.963-distance)/.070,0,1)
guard=guard*guard*(3-2*guard)
meta={'origin':[x0,y0],'patch_size':[w,h],'plate_size':parent.size,'angles_degrees':[0,27],
      'pivot_pixel_index':[cx,cy],'source_guard_pixels_inside_patch':int(outside.sum()),
      'flight_band_y_half_open':[421,507],'original_rotor_pixels_outside_bore':int(np.count_nonzero((np.asarray(old)[:,:,3]>0)&outside)),
      'mask_distance_fade':[.893,.963],'states':{}}
states=[]
for angle in meta['angles_degrees']:
    new=np.asarray(old.rotate(angle,Image.Resampling.BICUBIC,center=origin,expand=False)).copy()
    raw_alpha=new[:,:,3].copy()
    new[:,:,3]=np.rint(raw_alpha*guard).astype(np.uint8)
    new[new[:,:,3]==0,:3]=0
    assert np.count_nonzero(new[outside,3])==0
    rotor=Image.fromarray(new)
    out=Image.alpha_composite(off.convert('RGBA'),rotor).convert('RGB')
    a=np.asarray(out)
    assert np.array_equal(a[outside],p[outside])
    frame=parent.copy();frame.paste(out,(x0,y0));f=np.asarray(frame)
    assert np.array_equal(native[421:507],f[421:507])
    assert np.count_nonzero(np.any(f!=native,axis=2))==np.count_nonzero(np.any(a!=p,axis=2))
    hub=(x+x0-cx)**2+(y+y0-cy)**2<=3**2
    assert np.all(new[hub,3]>=240)
    name=f'pose-{angle:02d}'
    meta['states'][name]={'alpha_pixels':int(np.count_nonzero(new[:,:,3])),
       'suppressed_alpha_pixels':int(np.count_nonzero(raw_alpha!=new[:,:,3])),
       'changed_pixels_vs_original':int(np.count_nonzero(np.any(a!=p,axis=2))),
       'outside_bore_changed':0,'flight_band_changed':0,'hub_witness_pixels':int(hub.sum())}
    rotor.save(name+'.png')
    states.append(out)
meta['changed_pixels_between_poses']=int(np.count_nonzero(np.any(np.asarray(states[0])!=np.asarray(states[1]),axis=2)))
assert meta['changed_pixels_between_poses']>400
panel=Image.new('RGB',(w*4,h))
for i,im in enumerate((original,off,*states)): panel.paste(im,(w*i,0))
panel.resize((w*12,h*3),Image.Resampling.NEAREST).save('native-comparison.png')
open('qc.json','w').write(json.dumps(meta,indent=2)+'\n')
print(json.dumps(meta))
