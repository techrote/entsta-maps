from pathlib import Path
from PIL import Image
import numpy as np, json, subprocess
P=Path('.')
files={'plate':'102da43f6dc7519a4609047781e60466d259b1f4','backing':'7028a076f443a3adf5863c91769f65b045878199','deployed':'0066582551f70be0a33986fb28a598f79a65c140','reefed':'3f1b1d6a57513bd2217d162a8a96a450ef59d11b'}
for n,h in files.items(): assert subprocess.check_output(['git','hash-object',n+'.png'],text=True).strip()==h
src=Image.open('plate.png').convert('RGBA'); box=(716,97,1185,531)
orig=src.crop(box)
layers=[Image.open(f'{n}.png') for n in ('backing','deployed','reefed')]
assert src.size==(1774,887) and all(x.mode=='RGBA' and x.size==orig.size for x in layers)
b,d,r=layers
a=[np.asarray(i)[:,:,3] for i in layers]
off=Image.alpha_composite(orig,b)
states=[orig,off,Image.alpha_composite(off,d),Image.alpha_composite(off,r)]
px=np.array(states)[:,:,:,:3]
mask=np.logical_or.reduce([x>0 for x in a])
changes=np.any(px!=px[0],axis=3)
assert not changes[:,~mask].any()
assert np.array_equal(np.asarray(d)[:90],np.asarray(r)[:90])
assert np.array_equal(px[2,:90],px[3,:90])
assert all(np.array_equal(np.asarray(st)[a[i]==0],np.asarray(off)[a[i]==0]) for i,st in [(1,states[2]),(2,states[3])])
ov=np.array(src)
fulls=[]
for st in states:
 im=src.copy(); im.paste(st,box[:2]); fulls.append(im)
 assert np.count_nonzero(np.any(np.array(im)!=ov,axis=2))==np.count_nonzero(np.any(np.array(st)!=np.array(orig),axis=2))
sheet=Image.new('RGB',(1774,888))
for j,im in enumerate(fulls): sheet.paste(im.convert('RGB').resize((887,444)),((j%2)*887,(j//2)*444))
sheet.save('overview.jpg',quality=87,optimize=True)
sheet=Image.new('RGB',(938,868))
for j,im in enumerate(states): sheet.paste(im.convert('RGB'),((j%2)*469,(j//2)*434))
sheet.save('native.jpg',quality=90,optimize=True)
print(json.dumps(dict(mask=int(mask.sum()),outside=int((~mask).sum()),changed=changes.sum(axis=(1,2)).tolist(),alpha0=[int((x==0).sum()) for x in a],cleared_bottom=int(((a[1]>=16)&(a[2]<16))[125:].sum()),holes_exact=True,top90_exact=True,blobs=files)))
