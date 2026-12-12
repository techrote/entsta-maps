from PIL import Image
import numpy as np,json
p,e=[np.asarray(Image.open(k+'.png').convert('RGB')) for k in ('parent','east')]
print('sizes',p.shape,e.shape)
assert p.shape==e.shape
w,h=p.shape[1],p.shape[0]
good=np.all(p[:,-36:].max(2)<=45,axis=1)&np.all(e[:,:36].max(2)<=45,axis=1)
idx=np.flatnonzero(good)
runs=[(int(x[0]),int(x[-1])+1) for x in np.split(idx,np.where(np.diff(idx)!=1)[0]+1) if len(x)]
d=abs(p[:,-1].astype(float)-e[:,0].astype(float))
witnesses=[]
for lo,hi in [(153,454),(485,512),(515,556)]:
 a=(p[lo:hi,-4:].max(2)>80).any(1); b=(e[lo:hi,:4].max(2)>80).any(1)
 witnesses.append(dict(rows=[lo,hi],absolute_channel_error=float(d[lo:hi].mean()),west_bright_rows=int(a.sum()),east_bright_rows=int(b.sum()),same_bright_rows=int((a&b).sum())))
Image.fromarray(np.concatenate([p[:,-230:],e[:,:230]],axis=1)).save('join.jpg',quality=95)
i=Image.fromarray(np.concatenate([p,e],axis=1));i.thumbnail((1100,460));i.save('pair.jpg',quality=93)
open('qc.json','w').write(json.dumps(dict(size=[w,h],east_origin=[w,0],grid=[[0,0],[1,0]],longest_vacuum_run=max(runs,key=lambda q:q[1]-q[0]),witnesses=witnesses),indent=2))
