from PIL import Image,ImageFilter
import numpy as np,json
S=Image.open('/tmp/firn-base.png').convert('RGB')
A=Image.open('/tmp/firn-0020/cutout.png').getchannel('A')
C=(1474,242,1774,442)
D=Image.open('/tmp/firn-back0025.png').convert('RGB').resize((300,200),Image.Resampling.LANCZOS)
mask=A.point(lambda k:255 if k>=12 else 0).filter(ImageFilter.MaxFilter(13))
m=mask.filter(ImageFilter.GaussianBlur(.75));B=S.copy();B.paste(D,C[:2],m.crop(C))
bbox=(1620,317,1723,354); patch=B.crop(bbox);patch.save('backing-patch.png');assert B.size==S.size
s=np.asarray(S);b=np.asarray(B);diff=np.any(s!=b,axis=2)
mx=np.asarray(m); assert not diff[mx==0].any()
out=diff.copy();out[bbox[1]:bbox[3],bbox[0]:bbox[2]]=False;assert not out.any()
proof=Image.new('RGB',(456,276))
for i,im in enumerate((S,B)):proof.paste(im.crop((1600,308,1752,354)).resize((456,138)),(0,i*138))
proof.save('review.jpg')
print(json.dumps(dict(full_size=S.size,patch_bbox=bbox,changed=int(diff.sum()),outside=0,touching_flight_band=int(diff[400:610].sum())),indent=2))
