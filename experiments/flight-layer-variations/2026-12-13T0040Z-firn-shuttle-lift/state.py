from PIL import Image
import numpy as np,json
S=Image.open('source.png').convert('RGB')
A=Image.open('cutout.png').convert('RGBA'); B=Image.open('backing.png').convert('RGB')
roi=(1620,317,1723,354); old=A.getchannel('A').getbbox()
# Move only the isolated artwork, parallel to the visible berth and slightly up.
dx,dy=16,-9
pos=(old[0]+dx, old[1]+dy)
out=S.copy()
out.paste(B,roi[:2]);out.paste(A.crop(old),pos,A.getchannel('A').crop(old))
delta=np.any(np.asarray(S)!=np.asarray(out),axis=2);allowed=np.zeros(delta.shape,bool)
allowed[roi[1]:roi[3],roi[0]:roi[2]]=True
shift=np.asarray(A.getchannel('A').crop(old))>0
allowed[pos[1]:pos[1]+shift.shape[0],pos[0]:pos[0]+shift.shape[1]]|=shift
assert not delta[~allowed].any() and not delta[400:610].any()
bb=(1615,310,1736,355);out.crop(bb).save('berth-state.png')
show=Image.new('RGB',(484,360))
for j,I in enumerate((S,out)):show.paste(I.crop(bb).resize((484,180)),(0,j*180))
show.save('review.jpg')
print(json.dumps(dict(delta=[dx,dy],bbox=bb,changed=int(delta.sum()),outside=0,clean_flight_band=[400,610]),indent=2))
