from PIL import Image
import numpy as np
files=['parent.png','east.png']
ims=[Image.open(f).convert('RGBA') for f in files]
W,H=ims[0].size
assert ims[1].size==(W,H)
A,B=[np.array(i)[:,:,3] for i in ims]
def runs(test):
 x=np.diff(np.r_[False,test,False].astype(int))
 return [(int(a),int(b)) for a,b in zip(np.where(x==1)[0],np.where(x==-1)[0])]
for t in (0,16,64,150):
 m=(A[:,-1]==0)&(B[:,0]==0) if not t else (A[:,-1]<t)&(B[:,0]<t)
 print('join threshold',t,sorted(runs(m),key=lambda p:p[1]-p[0],reverse=True)[:3])
for name,X in [('old',A[:, -16:]),('new',B[:, :16])]:
 for lo,hi in [(275,395),(750,857)]:
  w=X[lo:hi].sum(axis=1)
  print(name,lo,round(np.average(np.arange(lo,hi),weights=w),1),int(X[lo:hi].max()))
print('all columns central route clear alpha=0 / <16:')
for j in [0,16]:
 for k,C in [('old',A[:,700:]), ('new',B)]:
  test=C==0 if not j else C<j
  print(k,j,[(a,b) for a,b in runs(test.all(axis=1)) if 340<=a and b<=650 and b-a>=5])
print('new alpha exact 0/255/partial',*[int(x.sum()) for x in ((B==0),(B==255),((B>0)&(B<255)))])
out=Image.new('RGB',(1200,776))
for j,m in enumerate(('#161c2b','#b9b8b0')):
 s=Image.new('RGBA',(W*2,H),m)
 for k,im in enumerate(ims): s.alpha_composite(im,(k*W,0))
 s.thumbnail((1200,300))
 out.paste(s.convert('RGB'),(0,j*300))
 crop=Image.new('RGBA',(576,400),m)
 crop.alpha_composite(ims[0].crop((W-288,280,W,680)),(0,0))
 crop.alpha_composite(ims[1].crop((0,280,288,680)),(288,0))
 crop.thumbnail((600,176))
 out.paste(crop.convert('RGB'),(j*600,600))
out.save('join.jpg',quality=91)
