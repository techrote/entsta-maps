from PIL import Image
import numpy as np,json
parent=Image.open('parent.png').convert('RGB')
rotor=Image.open('rotor.png').convert('RGBA')
off=Image.open('off.png').convert('RGB')
x0,y0=208,283;w,h=off.size;cx,cy=244.2,320.
y,x=np.indices((h,w),dtype=float)
d=np.hypot((x+x0-cx)/29.4,(y+y0-cy)/30.5)
g=np.clip((.963-d)/.070,0,1);g=g*g*(3-2*g)
original=np.asarray(parent.crop((x0,y0,x0+w,y0+h)))
assert np.array_equal(np.asarray(off)[d>=1],original[d>=1])
rgb=[]
poses=[]
for angle in range(0,360,5):
 a=np.asarray(rotor.rotate(angle,Image.Resampling.BICUBIC,center=(36.7,37.5))).copy()
 raw=a[:,:,3].copy()
 a[:,:,3]=np.rint(raw*g).astype('uint8');a[a[:,:,3]==0,:3]=0
 im=Image.alpha_composite(off.convert('RGBA'),Image.fromarray(a)).convert('RGB')
 data=np.asarray(im)
 assert np.array_equal(data[d>=1],original[d>=1])
 rgb.append(data)
 h0=(x+x0-cx)**2+(y+y0-cy)**2<=9
 poses.append({'angle':angle,'alpha_pixels':int((a[:,:,3]>0).sum()),'guard_clipped_nonzero':int(((raw>0)&(a[:,:,3]==0)).sum()),
               'support_outside':int(np.count_nonzero(a[d>=1,3])),'hub_min_alpha':int(a[h0,3].min())})
assert all(p['support_outside']==0 and p['hub_min_alpha']>=240 for p in poses)
def stats(step):
 arr=[]
 M=d<1
 for i in range(0,len(rgb),step):
  delta=np.abs(rgb[i].astype('int16')-rgb[(i+step)%len(rgb)])
  arr.append(float(delta[M].mean()))
 return {'median_mae':float(np.median(arr)), 'max_mae':max(arr),'samples':len(arr)}
grid=Image.new('RGB',(w*6,h*2))
for j,i in enumerate(range(0,72,6)):grid.paste(Image.fromarray(rgb[i]),((j%6)*w,(j//6)*h))
grid.resize((w*12,h*4),Image.Resampling.NEAREST).save('rotor-samples.png')
sample=parent.copy();sample.paste(Image.fromarray(rgb[5]),(x0,y0));assert np.array_equal(np.asarray(sample)[421:507],np.asarray(parent)[421:507])
sample.thumbnail((624,312));sample.save('flight-review.jpg',quality=91)
q={'fixture_size':[w,h],'origin':[x0,y0],'reference_size':parent.size,'poses':poses,'pose_5deg_delta':stats(1),'pose_15deg_delta':stats(3),
   'flight_band_changed':0}
open('qc.json','w').write(json.dumps(q,indent=2)+'\n');print({k:v for k,v in q.items() if k!='poses'},{k:[min(x[k] for x in poses),max(x[k] for x in poses)] for k in ('guard_clipped_nonzero','alpha_pixels','hub_min_alpha')})
