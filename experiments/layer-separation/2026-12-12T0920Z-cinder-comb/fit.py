from PIL import Image
from scipy.ndimage import label
import numpy as np
# Native retained Cinder pixels: preserve a bounded left comb only; never move the tick plate.
src=np.asarray(Image.open('cinder.png').convert('RGB'))
x,y,w,h=1043,204,273,142
c=src[y:y+h,x:x+w]
# A dark matte excludes space and residual specks; lock the guide bbox to the original teeth group.
v=np.max(c,2).astype(float)
am=np.uint8(np.clip((v-16)*(255/26),0,255))
cc,n=label(am>0)
ct=np.bincount(cc.ravel());ct[0]=0
am[ct[cc]<4]=0
native=np.zeros((*src.shape[:2],4),np.uint8)
native[y:y+h,x:x+w,:3]=c;native[y:y+h,x:x+w,3]=am
Image.fromarray(native,'RGBA').save('comb-native.rgba.png')
Image.fromarray(native[y:y+h,x:x+w]).save('comb-fit-crop.png')
donor=Image.open('comb-donor.png')
assert donor.mode=='RGBA'
ad=np.asarray(donor)[:,:,3]
print('comb',int((am>0).sum()),int(((am>0)&(am<255)).sum()),int((am==255).sum()),'donor',int((ad==0).sum()),int(((ad>0)&(ad<255)).sum()),'fit',x,y,w,h)
