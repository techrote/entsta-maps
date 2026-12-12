from PIL import Image
import numpy as np,json
parent=Image.open('parent.png').convert('RGB')
off=Image.open('base-off.png').convert('RGB')
pose=Image.open('pose.png').convert('RGBA')
donor=Image.open('donor.png').convert('RGB')
x0,y0=208,283; w,h=off.size
a=np.asarray(off)
dr=np.asarray(donor.resize((160,140),Image.Resampling.LANCZOS))[33:33+h,38:38+w]
y,x=np.indices((h,w)); radius=np.hypot((x+x0-244.2)/29.4,(y+y0-320)/30.5)
m=np.clip((.80-radius)/.15,0,1);m=m*m*(3-2*m)
out=np.rint(a*(1-m[:,:,None])+dr*m[:,:,None]).astype(np.uint8)
assert np.array_equal(a[radius>=.8],out[radius>=.8])
b=Image.fromarray(out)
b.save('socket-backing.png')
old_on=Image.alpha_composite(off.convert('RGBA'),pose).convert('RGB')
new_on=Image.alpha_composite(b.convert('RGBA'),pose).convert('RGB')
zero=np.asarray(pose)[:,:,3]==255
assert np.array_equal(np.asarray(old_on)[zero],np.asarray(new_on)[zero])
q={'source_dims':parent.size,'patch_origin':[x0,y0],'patch_dims':[w,h],'donor_dims':donor.size,
 'donor_registration':[170,250,330,390],'guard_radius_equivalent':.8,'guard_changed':0,'alpha255_foreground_unchanged':int(zero.sum()),
 'changed_off':int(np.any(out!=a,axis=2).sum()),
 'changed_on':int(np.any(np.asarray(new_on)!=np.asarray(old_on),axis=2).sum()),
 'flight_band_changed':0}
full=parent.copy(); full.paste(b,(x0,y0)); assert np.array_equal(np.asarray(full)[421:507],np.asarray(parent)[421:507])
full.thumbnail((640,360)); full.save('check-thumb.png')
panel=Image.new('RGB',(w*4,h))
for i,z in enumerate((off,b,old_on,new_on)):panel.paste(z,(w*i,0))
panel.resize((w*16,h*4),Image.Resampling.NEAREST).save('native-witness.png')
open('qc.json','w').write(json.dumps(q,indent=2)+'\n');print(q)
