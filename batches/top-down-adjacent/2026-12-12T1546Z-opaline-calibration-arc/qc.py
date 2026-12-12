from PIL import Image
import numpy as np,json
from scipy.ndimage import label,distance_transform_edt
A=Image.open("parent.png").convert('RGBA');B=Image.open("echo.png")
p=np.asarray(A)[:,:,3];c=np.asarray(B)[:,:,3]; h,w=p.shape
J=np.concatenate([p,c],axis=1); dist=distance_transform_edt(J==0)
ids,n=label(dist>=22); x0,y0=1620,827; end=(w+c.shape[1]-30,830)
found=ids[y0,x0]>0 and ids[y0,x0]==ids[end[1],end[0]]
def runs(v):
 ii=np.diff(np.r_[False,v,False].astype(int))
 return [[int(a),int(b-1)] for a,b in zip(np.flatnonzero(ii==1),np.flatnonzero(ii==-1))]
clear=runs(np.all(J[:,w-48:w+48]==0,axis=1))
W=[]
for (y1,y2),(u1,u2) in [((200,265),(186,283)),((280,350),(350,437))]:
 y,x=np.where(p[y1:y2,-120:]>=160); a=int(x.max()); ya=int(np.median(y[x==a])+y1);x1=a+w-120
 y,x=np.where(c[u1:u2,:240]>=160); b=int(x.min()); yb=int(np.median(y[x==b])+u1);x2=b+w
 W.append(dict(parent_tip=[x1,ya],child_tip=[x2,yb],horizontal_gap=x2-x1-1,vertical_shift=yb-ya))
s=dict(dims=list(B.size),alpha_zero=int((c==0).sum()),alpha_partial=int(((c>0)&(c<255)).sum()),alpha_opaque=int((c==255).sum()),clear_rows_for_96px_band=clear,route_radius_22=bool(found),route=[(x0,y0),end],witnesses=W,alpha_edge_counts=[int((r>0).sum()) for r in (c[0],c[:,-1],c[-1],c[:,0])])
open('qc.json','w').write(json.dumps(s,indent=2)+'\n')
print(s)
J=Image.new('RGBA',(w+B.width,h));J.paste(A,(0,0));J.paste(B,(w,0))
for mode,colour in [('dark',(12,14,22,255)),('light',(225,226,228,255))]:
 K=Image.alpha_composite(Image.new('RGBA',J.size,colour),J).convert('RGB')
 K.crop((w-200,0,w+400,500)).save('seam-'+mode+'.jpg',quality=94)
 K.thumbnail((1250,380));K.save('pair-'+mode+'.jpg',quality=92)
