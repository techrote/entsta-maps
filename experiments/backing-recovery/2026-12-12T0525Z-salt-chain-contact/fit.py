from PIL import Image,ImageDraw,ImageFilter
import numpy as np,sys
o=Image.open('off.png').convert('RGBA')
r=o.crop((470,38,639,178)).convert('RGB')
d=Image.open(sys.argv[1]).convert('RGB').resize(r.size,Image.Resampling.LANCZOS)
m=Image.new('L',r.size)
ImageDraw.Draw(m).polygon([(54,29),(78,19),(102,14),(110,16),(109,23),(83,30),(59,34),(54,34)],fill=255)
a=np.asarray(m)>0
sm=m.filter(ImageFilter.GaussianBlur(.80)); ap=np.array(sm);ap[ap<4]=0
mask=Image.fromarray(ap)
rd=np.asarray(r)
dd=np.asarray(d).astype('int16')
med=lambda x:np.median(x[5:14,24:55],axis=(0,1))
delta=np.rint(med(rd)-med(dd)).astype('int16')
d=Image.fromarray(np.clip(dd+delta,0,255).astype('uint8')).convert('RGBA');d.putalpha(mask)
d.save('contact-vacuum.rgba.png')
w=Image.new('RGBA',o.size);w.paste(d,(470,38));f=Image.alpha_composite(o,w)
changed=np.any(np.array(f)!=np.array(o),axis=2);support=np.array(w)[:,:,3]>0
assert not changed[~support].any()
z=f.crop((470,38,639,178));zl=np.array(z)[:,:,:3].max(axis=2)
print('counts',int(np.sum(changed)),int(np.sum(support)),int(np.sum(a&(rd.max(axis=2)>75))),int(np.sum(a&(zl>75))),'delta',delta.tolist())
q=Image.new('RGB',(338,140));q.paste(r,(0,0));q.paste(z.convert('RGB'),(169,0));q.resize((676,280)).save('comparison.jpg',quality=94)
