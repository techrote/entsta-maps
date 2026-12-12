from PIL import Image
import numpy as np,json
from pathlib import Path
P=Image.open('plate.png').convert('RGBA')
B=Image.open('backing.png').convert('RGBA')
S=Image.open('sill.png').convert('RGBA')
F=Image.open('curtain.png').convert('RGBA')
assert P.size==F.size==(1774,887) and B.size==S.size==(500,357)
x,y=760,40; clip=(x,y,x+500,y+357)
C=P.crop(clip)
H=Image.open('cap.png').convert('RGBA')
T=Image.open('sides.png').convert('RGBA')
off=Image.alpha_composite(Image.alpha_composite(Image.alpha_composite(Image.alpha_composite(C,B),H),S),T)
bc=Image.alpha_composite(Image.alpha_composite(Image.alpha_composite(B,H),S),T)
assert np.array_equal(np.asarray(C)[:,:,:3][np.asarray(bc)[:,:,3]==0],
                      np.asarray(off)[:,:,:3][np.asarray(bc)[:,:,3]==0])
native=offs=P.copy(); offs.paste(off,(x,y))
on=Image.alpha_composite(offs,F)
Fh=F.crop(clip)
aa=np.asarray(P)[:,:,:3];bb=np.asarray(offs)[:,:,:3];cc=np.asarray(on)[:,:,:3]
support=np.zeros(aa.shape[:2],bool);support[y:y+357,x:x+500]=np.asarray(bc)[:,:,3]>0
fnon=np.asarray(F)[:,:,3]>0
d1=(aa!=bb).any(2);d2=(bb!=cc).any(2)
assert not (d1&~support).any() and not (d2&~fnon).any()
assert np.array_equal(aa[386:505],cc[386:505])
# Staggered 0/5/10 px parallax control: fraction of old layer support that
# can become uncovered when the new curtain moves relative to the backing.
O=np.asarray(C)[:,:,:3].mean(2);Q=np.asarray(off)[:,:,:3].mean(2)
M=np.asarray(Fh)[:,:,3]
g=[]
# Measure visually observed top-and-side seams, excluding the mapped sill.
roi=np.zeros((357,500),bool);roi[19:313,104:405]=1
for shift in (0,5,10,-5,-10):
 ss=Image.new('RGBA',C.size)
 ss.paste(Fh,(shift,0))
 t=np.asarray(ss)[:,:,3]
 suspect=(O>98)&(Q>98)&roi&(t==0)
 g.append(dict(x_shift_px=shift,bright_uncovered_pixels=int(suspect.sum()),uncovered_original_layer_footprint=int(((M>16)&(t<=16)).sum())))
v=Image.new('RGB',(1500,357));v.paste(C.convert('RGB'),(0,0));v.paste(off.convert('RGB'),(500,0));v.paste(on.crop(clip).convert('RGB'),(1000,0));v.save('proof.jpg',quality=95)
tops=Image.new('RGB',(1332,222))
for i,z in enumerate((P,offs,on)):tops.paste(z.convert('RGB').resize((444,222)),(i*444,0))
tops.save('map-compare.jpg',quality=92)
stats=dict(crop_origin=[x,y],crop_size=[500,357],off_rgb_modified=int(d1.sum()),on_rgb_modified_from_off=int(d2.sum()),same_flight_band_pixels=1774*119,changed_outside_authorized_support=0,full_alpha_zero=int((np.asarray(F)[:,:,3]==0).sum()),mostly_opaque=int((np.asarray(F)[:,:,3]>=250).sum()),parallax_witness=g)
Path('metrics.json').write_text(json.dumps(stats,indent=2)+'\n');print(stats)
