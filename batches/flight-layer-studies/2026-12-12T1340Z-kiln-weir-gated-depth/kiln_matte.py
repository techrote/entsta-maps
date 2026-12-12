from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json
A=Image.open('kiln.png').convert('RGB');D=Image.open('kiln-donor.png').convert('RGB');assert D.size==A.size
points=[(510,537),(526,497),(554,464),(609,451),(624,428),(657,399),(700,388),(1090,386),(1120,402),(1155,429),(1164,451),(1215,461),(1240,492),(1253,536)]
hard=Image.new('L',A.size);ImageDraw.Draw(hard).polygon(points,fill=255)
mask=hard.filter(ImageFilter.GaussianBlur(5))
v=np.array(mask);v[np.array(hard)==0]=0
# Feather strictly inside using the product of inward eroded soft gate and hard footprint.
soft=hard.filter(ImageFilter.MinFilter(15)).filter(ImageFilter.GaussianBlur(3))
v=np.array(soft);v[np.array(hard)==0]=0
m=Image.fromarray(v)
proxy=Image.blend(A,D,.68);out=Image.composite(proxy,A,m)
out.save('kiln-weir-matte.png');m.save('gate.png')
a,b,d=map(np.array,(A,out,D));change=np.any(a!=b,axis=2)
stats=dict(size=A.size,mask_bbox=m.getbbox(),changed=int(change.sum()),outside_delta=int(change[v==0].sum()),landing_543down_delta=int(change[543:].sum()),source_donor_MAE=float(np.abs(a.astype(float)-d)[v>220].mean()),source_candidate_MAE=float(np.abs(a.astype(float)-b)[v>220].mean()))
assert stats['outside_delta']==stats['landing_543down_delta']==0
open('kiln-qc.json','w').write(json.dumps(stats,indent=2)+'\n');print(stats)
crop=(476,362,1286,610);pair=Image.new('RGB',(810,496))
pair.paste(A.crop(crop),(0,0));pair.paste(out.crop(crop),(0,248));pair.save('kiln-detail.png')
