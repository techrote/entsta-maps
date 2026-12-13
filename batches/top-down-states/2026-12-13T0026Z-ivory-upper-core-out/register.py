from PIL import Image
import numpy as np
import json
a,b=[np.asarray(Image.open(p).convert('RGBA')) for p in ('/tmp/ivory0026.png','/tmp/ivory-alt0026.png')]
x,y,w,h=279,282,190,145
c=a.copy();c[y:y+h,x:x+w]=b[y:y+h,x:x+w]
diff=np.any(a!=c,axis=-1);outside=diff.copy();outside[y:y+h,x:x+w]=False;assert not outside.any()
save=Image.fromarray(c);save.save('registered.png');crop=(248,250,498,470)
out=Image.new('RGB',(500,440))
for i,col in enumerate(('#152033','#e4e5e6')):
 for j,m in enumerate((Image.fromarray(a),save)):
  bg=Image.new('RGBA',(250,220),col);bg.alpha_composite(m.crop(crop));out.paste(bg.convert('RGB'),(j*250,i*220))
out.save('review.jpg')
print(json.dumps(dict(roi=[x,y,x+w,y+h],changed_rgba=int(diff.sum()),outside=0,
  before_clear_inside=int((a[y:y+h,x:x+w,3]==0).sum()),after_clear_inside=int((c[y:y+h,x:x+w,3]==0).sum()),
  raw_outside_alpha_diff=int((a[...,3]!=b[...,3]).sum()-(a[y:y+h,x:x+w,3]!=b[y:y+h,x:x+w,3]).sum())),indent=2))
