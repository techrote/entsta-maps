from PIL import Image
import hashlib,json
import numpy as np
def verify(path,expect):
 d=open(path,'rb').read();o=hashlib.sha1(f'blob {len(d)}\0'.encode()+d).hexdigest()
 assert o==expect,(path,o)
verify('source.png','08326d4b2a9a954e2f118ffb6e7fb0cdfd6b34f3')
verify('cutout.png','7a37f55b1921e7d3ec50fd8dec0ed7b0bf0f352f')
verify('backing.png','5648ae11ffa8c9f061d3af8d09f7bf35987118e5')
S=Image.open('source.png').convert('RGB');P=Image.open('cutout.png').convert('RGBA');B=Image.open('backing.png').convert('RGB')
ax=P.getchannel('A'); box=ax.getbbox();p=P.crop(box);pa=p.getchannel('A');f=(1620,317)
cleared=S.copy();cleared.paste(B,f)
def compose(d,back):
 im=cleared.copy() if back else S.copy(); im.paste(p,(box[0]+d[0],box[1]+d[1]),pa);return im
rest=compose((0,0),True);lift=compose((16,-9),True);bad=compose((16,-9),False)
data={}
for n,I in [('rest',rest),('lift',lift),('no_backing',bad)]:
 D=np.any(np.asarray(I)!=np.asarray(S),axis=2); data[n]=dict(changed=int(D.sum()),changed_in_flight_band=int(D[400:610].sum()),changed_in_opaque_rest=int(D[np.asarray(ax)==255].sum()),warm_lamp_unchanged=I.getpixel((1639,327))==S.getpixel((1639,327)))
 assert data[n]['changed_in_flight_band']==0
 if n=='rest': assert data[n]['changed_in_opaque_rest']==0
old=np.asarray(ax)>=256
old_tile=np.zeros_like(old); old_tile[box[1]:box[3],box[0]:box[2]]=np.asarray(pa)>=220
new=np.zeros_like(old); new[box[1]-9:box[3]-9,box[0]+16:box[2]+16]=np.asarray(pa)>0
off=old_tile&~new
data['old_footprint_outside_new']={'count':int(off.sum()),'cleans_exact_to_backing':int(np.all(np.asarray(lift)==np.asarray(cleared),axis=2)[off].sum()),'wrong_control_repeats_source':int(np.all(np.asarray(bad)==np.asarray(S),axis=2)[off].sum())}
data['five_repeat_passes']=all(compose((16,-9),True).tobytes()==lift.tobytes() and compose((0,0),True).tobytes()==rest.tobytes() for _ in range(5))
crop=(1612,310,1739,358); out=Image.new('RGB',(508,576))
for j,A in enumerate([rest,lift,bad]):out.paste(A.crop(crop).resize((508,192)),(0,j*192))
out.save('replay.jpg')
print(json.dumps(data,indent=2))
