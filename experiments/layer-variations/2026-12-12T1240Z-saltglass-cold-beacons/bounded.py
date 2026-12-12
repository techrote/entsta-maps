from PIL import Image
import numpy as np,json
from scipy.ndimage import center_of_mass
a=np.asarray(Image.open('source.png').convert('RGB')).astype(int);d=np.asarray(Image.open('donor.png').convert('RGB')).astype(int)
yy,xx=np.indices(a.shape[:2]); m=np.zeros(a.shape[:2],float);r=[]
for cx,cy in [(1256,647),(1701,637)]:
 q=(abs(xx-cx)<18)&(abs(yy-cy)<18)
 warm=np.maximum(0,a[:,:,0]-a[:,:,2]-20)*q
 cold=np.maximum(0,d[:,:,2]-d[:,:,0]-20)*q
 y0,x0=center_of_mass(warm); y1,x1=center_of_mass(cold)
 dist=np.hypot(xx-x0,yy-y0);m=np.maximum(m,np.minimum(1,np.maximum(0,(22-dist)/7)))
 r.append({'source_xy':[x0,y0],'donor_xy':[x1,y1],'shift_px':float(np.hypot(y1-y0,x1-x0))})
b=np.uint8(np.clip(np.round(a*(1-m[:,:,None])+d*m[:,:,None]),0,255))
delta=np.any(a!=b,axis=2);assert not np.any(delta&(m==0))
Image.fromarray(b).save('saltglass-cold-beacons.png')
Image.fromarray(np.uint8(np.round(m*255))).save('mask.png')
for row,img in enumerate((a,b)):pass
z=Image.new('RGB',(156,112))
for row,img in enumerate((a,b)):
 for j,(x,y) in enumerate([(1256,647),(1701,637)]):
  z.paste(Image.fromarray(img[y-28:y+28,x-39:x+39].astype('uint8')),(78*j,56*row))
z.resize((624,448)).save('comparison.png')
receipt={'lamps':r,'changed':int(delta.sum()),'changed_outside_mask':int((delta&(m==0)).sum()),'changed_in_flight_band':int(delta[381:575].sum()),'unregistered_donor_changes':int(np.any(a!=d,axis=2).sum())}
print(receipt);open('receipt.json','w').write(json.dumps(receipt,indent=2)+'\n')
