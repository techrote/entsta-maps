from PIL import Image
import numpy as np
P=Image.open('parent.png').convert('RGB')
E=Image.open('counterseal-east.png').convert('RGB')
A=np.array(P);B=np.array(E)
print('dims',P.size,E.size)
def runs(t):
 d=np.diff(np.r_[0,t,0].astype(int))
 return sorted(zip(np.where(d==1)[0],np.where(d==-1)[0]),key=lambda z:z[1]-z[0],reverse=True)
assert A.shape==B.shape
m0=(A[:,-16:,:].max(axis=2)<=22).all(axis=1)
m1=(B[:,:16,:].max(axis=2)<=22).all(axis=1)
print('parent,new,shared dark',runs(m0)[:3],runs(m1)[:3],runs(m0&m1)[:3])
for label,D in [('parent',A[:,-12:,:]),('new',B[:,:12,:])]:
 avg=D.mean(axis=(1,2));grad=np.abs(np.diff(avg))
 print(label,'strongest edge y, range 185–300',185+np.argmax(grad[185:300]),'range 760–860',760+np.argmax(grad[760:860]))
both=Image.new('RGB',(P.width*2,P.height))
for k,im in enumerate((P,E)):both.paste(im,(k*P.width,0))
both.thumbnail((1180,330))
crop=Image.new('RGB',(640,887));crop.paste(P.crop((P.width-320,0,P.width,887)),(0,0));crop.paste(E.crop((0,0,320,887)),(320,0));crop.thumbnail((450,520))
s=Image.new('RGB',(1180,850),'#13141b');s.paste(both,(0,0));s.paste(crop,((1180-crop.width)//2,330))
s.save('join.jpg',quality=92)
