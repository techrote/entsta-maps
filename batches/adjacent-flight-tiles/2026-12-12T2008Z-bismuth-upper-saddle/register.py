from PIL import Image
import numpy as np,json
w,e,g=[Image.open(x).convert('RGB') for x in ('west.png','east.png','donor.png')]
assert w.size==e.size==(1774,887)
W,H=w.size
a,b=np.array(w),np.array(e)
# Map donor into the inspected original 624x230 window. Blend only on the east upper seam.
native=np.asarray(g.resize((624,230),Image.Resampling.LANCZOS))
sel=native[:142,312:457]; y,x=np.indices(sel.shape[:2])
smooth=lambda q:np.clip(q,0,1)**2*(3-2*np.clip(q,0,1))
m=smooth((145-x)/46)*smooth((142-y)/21)
new=b.copy(); new[:142,:145]=np.rint(sel*m[:,:,None]+b[:142,:145]*(1-m[:,:,None])).astype('uint8')
assert np.array_equal(new[142:],b[142:])
assert np.array_equal(new[:142,145:],b[:142,145:])
q={'size':[W,H],'origins':{'west':[0,0],'east':[W,0]},'donor_size':g.size,'donor_registration_size':[624,230],
 'east_native_window':[0,0,145,142],'flight_band_unchanged':[143,264],'changed_pixels':int(np.count_nonzero(np.any(new!=b,axis=2))),'edge_mae':{}}
for key,y0,y1 in [('upper',0,142),('truss',0,100),('lower_spar',100,142),('flight',143,264)]:
 q['edge_mae'][key]=[float(np.abs(a[y0:y1,-1].astype('int16')-z[y0:y1,0].astype('int16')).mean()) for z in (b,new)]
def combined(z):
 return Image.fromarray(np.hstack((a,z)))
bb,nn=combined(b),combined(new)
panel=Image.new('RGB',(624,460))
for i,z in enumerate((bb,nn)):panel.paste(z.crop((1462,0,2086,230)),(0,i*230))
panel.save('native-upper-join.jpg',quality=95)
nn.resize((1182,296),Image.Resampling.LANCZOS).save('overview.jpg',quality=94)
Image.fromarray(new).save('east-upper-trial.png')
open('set.json','w').write(json.dumps(q,indent=2)+'\n');print(json.dumps(q))
