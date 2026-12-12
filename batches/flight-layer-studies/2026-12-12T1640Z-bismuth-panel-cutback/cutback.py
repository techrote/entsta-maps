from PIL import Image,ImageDraw
import numpy as np,json
A=Image.open('source.png').convert('RGB');B=Image.open('back.png').convert('RGB'); L=Image.open('layer.png').convert('RGBA')
x0,y0=1130,0; w,h=370,152
a=np.asarray(A.crop((x0,y0,x0+w,y0+h)));b=np.asarray(B.crop((x0,y0,x0+w,y0+h)))
alpha=np.asarray(L)[:,x0-784:x0-784+w,3]
p=[(166,108),(184,88),(197,69),(207,50),(225,41),(260,35),(264,39),(253,60),(245,65),(237,88),(232,103),(227,102),(223,90),(213,89),(201,96),(189,100),(179,103)]
g=Image.new('L',(w,h));d=ImageDraw.Draw(g);d.polygon(p,fill=255)
for line in [[(216,33),(213,52),(207,73),(201,95),(195,118)],[(275,25),(269,38),(258,55),(251,67)],[(153,129),(168,111),(182,103)]]:d.line(line,fill=0,width=5)
visible=(np.asarray(g)>0)&(alpha>0)
c=a.copy();c[visible]=b[visible]
old=np.asarray(A);F=old.copy();F[:h,x0:x0+w]=c;delta=np.any(F!=old,axis=2)
known=np.zeros(F.shape[:2],bool);known[:h,x0:x0+w]=visible
assert not(delta&~known).any()
held=[(218,35),(275,27),(196,126),(329,109)]
assert all(np.array_equal(c[y,x],a[y,x]) for x,y in held)
off=Image.fromarray(F);off.save('foil-panel-cutback.png')
q=Image.new('RGB',(w,2*h));q.paste(Image.fromarray(a),(0,0));q.paste(Image.fromarray(c),(0,h));q.save('cutback-crop.jpg',quality=94)
window=(144,28,286,127);m=np.asarray(L).copy();K=m[:,x0-784:x0-784+w];K[visible]=0;Image.fromarray(m).save("sail-rib-cutback.png")
I=Image.fromarray(K).crop(window)
m=Image.new('RGB',(I.width*2,I.height))
for j,k in enumerate([(16,19,26,255),(225,224,221,255)]):m.paste(Image.alpha_composite(Image.new('RGBA',I.size,k),I).convert('RGB'),(j*I.width,0))
m.save('panel-mattes.jpg',quality=94)
N=dict(origin=[x0,y0],dims=[w,h],selected_gate=int(visible.sum()),changed=int(delta.sum()),changed_outside_gate=0,flight_band_exact=bool(np.array_equal(F[152:],old[152:])),anchor_crop_xy=held,old_alpha_opaque_removed=int(((alpha==255)&visible).sum()),old_alpha_partial_removed=int(((alpha>0)&(alpha<255)&visible).sum()),remaining_bright_gate_pixels=int((c[visible].max(1)>45).sum()))
open('qc.json','w').write(json.dumps(N,indent=2)+'\n');print(N)
