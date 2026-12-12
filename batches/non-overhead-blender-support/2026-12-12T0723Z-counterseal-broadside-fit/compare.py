from PIL import Image
import numpy as np,json
p=Image.open('plate.png').convert('RGBA')
r=Image.open('prop.png')
assert p.size==(1774,887) and r.mode=='RGBA' and r.size==(984,720)
a=Image.new('RGBA',p.size);a.paste(r.resize((410,300),Image.Resampling.LANCZOS),(1390,553))
box=(1440,565,1774,850)
d=np.asarray(a)[:,:,3]
out=Image.new('RGB',(1002,285),'#161925')
background=Image.new('RGBA',(334,285),(22,25,37,255))
m=a.crop(box)
out.paste(p.crop(box).convert('RGB'),(0,0))
out.paste(Image.alpha_composite(background,m).convert('RGB'),(334,0))
w=m.copy();w.putalpha(w.getchannel('A').point(lambda j:round(j*.48)))
out.paste(Image.alpha_composite(p.crop(box),w).convert('RGB'),(668,0))
out.save('registration.jpg',quality=94)
foot=(1527,796); y=cut=np.where(np.max(d[780:820,1440:1580],axis=1)>=128)[0]+780
print('alpha bounds',a.getbbox(),'foot slice last',int(y[-1]))
print('preserved substrate untouched',p.size)
