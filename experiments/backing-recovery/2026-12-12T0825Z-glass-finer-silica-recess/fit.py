from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json
from pathlib import Path
S=Image.open('source-crop.png').convert('RGBA')
D=Image.open('donor.png').convert('RGBA')
P=D.resize(S.size,Image.Resampling.LANCZOS)
path=[(108,23),(145,26),(190,33),(234,37),(295,39),(344,34),(374,30),(401,25),(402,138),(403,239),(400,314),(376,318),(368,328),(215,328),(206,318),(111,315),(109,239),(107,145)]
G=Image.new('L',S.size);ImageDraw.Draw(G).polygon(path,fill=255)
# Feather inward only; keeps all seams outside the given guard exact.
m=G.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.15))
g=np.asarray(G)>0;M=np.asarray(m).copy();M[~g]=0;M[M<4]=0
P.putalpha(Image.fromarray(M));P.save('curtain-backing.rgba.png')
O=Image.alpha_composite(S,P)
A,B=np.asarray(S)[:,:,:3],np.asarray(O)[:,:,:3]
changed=(A!=B).any(2)
p=np.asarray(P)[:,:,:3]
fixed=[(18,40,86,302),(420,48,486,310),(47,331,452,351)]
mae=[float(np.abs(A[y:y2,x:x2].astype(float)-p[y:y2,x:x2]).mean()) for x,y,x2,y2 in fixed]
assert not changed[M==0].any()
frozen=int(sum(np.all(A[y:y2,x:x2]==B[y:y2,x:x2],axis=2).sum() for x,y,x2,y2 in fixed));assert frozen==sum((x2-x)*(y2-y) for x,y,x2,y2 in fixed)
proof=Image.new('RGB',(1500,357));proof.paste(S.convert('RGB'),(0,0));proof.paste(P.convert('RGB'),(500,0));proof.paste(O.convert('RGB'),(1000,0));proof.save('proof.jpg',quality=94)
core=M==255
data=dict(origin=[760,40],native_crop=list(S.size),donor_resolution=list(D.size),mask_bounds=P.getchannel('A').getbbox(),nonzero_support=int((M>0).sum()),changed_support=int(changed.sum()),frozen_guard_pixels=frozen,outside_support_changed=0,unbounded_donor_guard_channel_mae=mae,mean_core_luma_before=float(A[core].mean()),mean_core_luma_after=float(B[core].mean()),mask_polygon=path)
Path('metrics.json').write_text(json.dumps(data,indent=2)+'\n');print(data)
