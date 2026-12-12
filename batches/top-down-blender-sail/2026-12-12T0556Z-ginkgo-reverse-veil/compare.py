from PIL import Image
import numpy as np
from collections import deque
P=Image.new('RGB',(1000,768),'#171d26')
for row,k in enumerate(('plan','back')):
 imgs=[Image.open(k+'-'+t+'.png').convert('RGBA') for t in ('control','veil')]
 aa,bb=[np.array(i).astype(np.int32) for i in imgs]; valid=(aa[:,:,3]>40)&(bb[:,:,3]>40); change=np.abs(aa-bb)
 both=(aa[:,:,3]==0)&(bb[:,:,3]==0)
 holes=[]
 visited=set()
 for y,x in zip(*np.where(both)):
  if (y,x) in visited:continue
  q=deque([(y,x)]);visited.add((y,x));n=0; exterior=False
  while q:
   Y,X=q.popleft();n+=1
   if Y in (0,both.shape[0]-1) or X in (0,both.shape[1]-1):exterior=True
   for i,j in ((Y-1,X),(Y+1,X),(Y,X-1),(Y,X+1)):
    if 0<=i<both.shape[0] and 0<=j<both.shape[1] and both[i,j] and (i,j) not in visited:
     q.append((i,j));visited.add((i,j))
  if n>=50 and not exterior:holes.append(n)
 print(k,'both clear',int(both.sum()),'shared enclosed clear',sorted(holes),'alpha changed',int((change[:,:,3]!=0).sum()),'alpha p95',np.quantile(change[:,:,3][valid],.95),'visible rgbmean',change[:,:,:3][valid].mean(), 'RGB>=10',int((change[:,:,:3].max(axis=2)[valid]>=10).sum()))
 for j,i in enumerate(imgs):
  i.thumbnail((500,384));bg=Image.new('RGBA',i.size,'#1a212f' if row==0 else '#89909b');bg.alpha_composite(i);P.paste(bg.convert('RGB'),(j*500,row*384))
P.save('comparison.jpg',quality=93)
