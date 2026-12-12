from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json
S=Image.open('crop.png').convert('RGB');O=Image.open('donor.png');D=O.convert('RGB').resize(S.size,Image.Resampling.LANCZOS)
M=Image.new('L',S.size);w=ImageDraw.Draw(M)
w.polygon([(70,76),(145,67),(220,51),(353,55),(401,64),(496,73),(561,99),(566,132),(544,145),(520,167),(95,168),(72,149)],fill=255)
M=M.filter(ImageFilter.GaussianBlur(1.8))
a=np.array(M);h=np.zeros(a.shape,bool)
for i,j in [(143,147),(152,155),(164,169)]:h[i:j]=True
for x in [99,134,170,206,242,277,313,349,385,421,456,492,528,564]:
 h[143:169,x-1:x+2]=True
a[h]=0
P=D.convert('RGBA');P.putalpha(Image.fromarray(a));P.save('empty-aisle.rgba.png')
R=Image.alpha_composite(S.convert('RGBA'),P).convert('RGB');sv=np.asarray(S);rv=np.asarray(R);dif=np.any(sv!=rv,axis=2)
assert not (dif&(a==0)).any() and not (dif&h).any()
J=Image.new('RGB',(S.width,S.height*3));J.paste(S,(0,0));J.paste(D,(0,S.height));J.paste(R,(0,S.height*2));J.save('proof.jpg',quality=94)
z=dict(donor_dimensions=O.size,origin=[285,400],support=int((a>0).sum()),changed=int(dif.sum()),protected_rail_pixels=int(h.sum()),changed_outside_support=0)
print(z)
open('metrics.json','w').write(json.dumps(z,indent=2)+'\n')
