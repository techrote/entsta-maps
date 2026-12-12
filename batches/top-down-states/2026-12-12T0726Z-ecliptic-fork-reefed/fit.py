from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json
S=Image.open('upper.png');I=Image.open('donor.png')
assert S.mode==I.mode=='RGBA' and S.size==(605,290)
f=lambda x,y:complex(x*I.width/605,y*I.height/290)
p0,p1=f(368,65),f(265,209)
q0,q1=355+78j,289+172j
a=(p1-p0)/(q1-q0);b=p0-a*q0
D=I.transform(S.size,Image.Transform.AFFINE,(a.real,-a.imag,b.real,a.imag,a.real,b.imag),Image.Resampling.BICUBIC)
mask=Image.new('L',S.size)
points=[(354,66),(521,21),(524,67),(514,102),(484,121),(478,152),(452,159),(303,164),(292,168),(314,131),(331,104)]
ImageDraw.Draw(mask).polygon(points,fill=255)
guard=Image.new('L',S.size)
for x,y in [(347,73),(276,178)]:
 ImageDraw.Draw(guard).ellipse((x-11,y-11,x+11,y+11),fill=255)
m=np.array(mask)>0;g=np.array(guard)>0;m&=~g
A=np.asarray(S).copy();B=np.asarray(D).copy()
B[~m]=0; B[B[:,:,3]<8]=0
Q=A.copy();Q[m]=0
Q=np.asarray(Image.alpha_composite(Image.fromarray(Q),Image.fromarray(B))).copy()
Q[~m]=A[~m]
assert (Q[~m]==A[~m]).all() and (Q[g]==A[g]).all()
Image.fromarray(Q).save('alternate-crop.rgba.png')
Image.fromarray(B).save('folded-film.rgba.png')
out=Image.new('RGB',(1210,580))
for j,bg in enumerate(((19,23,32,255),(156,148,131,255))):
 for k,img in enumerate((S,Image.fromarray(Q))):out.paste(Image.alpha_composite(Image.new('RGBA',S.size,bg),img).convert('RGB'),(k*605,j*290))
out.save('matched.jpg',quality=92)
z=dict(support=int(m.sum()),fixed_guard=int(g.sum()),changes=int(np.any(Q!=A,axis=2).sum()),visible_before=int((A[m,3]>=16).sum()),visible_after=int((Q[m,3]>=16).sum()),fully_clear_after=int((Q[m,3]==0).sum()),origin=[1110,70])
print(z);open('metrics.json','w').write(json.dumps(z,indent=2)+'\n')
