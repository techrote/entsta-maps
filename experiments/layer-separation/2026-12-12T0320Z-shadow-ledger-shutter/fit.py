from pathlib import Path
from PIL import Image
import numpy as np
from scipy.ndimage import label
import json,sys,math
src=Image.open('reference.png').convert('RGB')
donor=Image.open(sys.argv[1]); assert donor.mode=='RGBA' and src.size==(469,434)
local=donor.resize(src.size,Image.Resampling.LANCZOS)
A=np.asarray(local).copy()
# Discard isolated haze at alpha < 8. Do not threshold intentional partial edges.
A[A[:,:,3]<8,:]=0
local=Image.fromarray(A)
local.save('shutter.rgba.png')
def beads(p):
    a=np.asarray(p.convert('RGBA')).astype(int);r,g,b,t=a.transpose(2,0,1)
    l,n=label((r>90)&(r-g>7)&(b-g>12)&(r<230)&(b>r-12)&(t>=210))
    pts=[]
    for i in range(1,n+1):
        y,x=np.nonzero(l==i)
        if x.size>=7:pts.append((round(float(x.mean()),3),round(float(y.mean()),3)))
    return sorted(pts)
a,b=beads(src),beads(local)
assert len(a)==len(b)==5
alpha=A[:,:,3]
labels,n=label(alpha==0)
edge=set(np.r_[labels[0],labels[-1],labels[:,0],labels[:,-1]].tolist())
hole=[int((labels==i).sum()) for i in range(1,n+1) if i not in edge and (labels==i).sum()>=4]
views=[src]
for color in [(6,10,20,255),(191,184,165,255)]:
    mat=Image.new('RGBA',local.size,color);mat.alpha_composite(local);views.append(mat.convert('RGB'))
pre=Image.new('RGB',(469*3,434))
for i,x in enumerate(views):pre.paste(x,(i*469,0))
pre.save('proof.jpg',quality=91)
q=dict(donor=list(donor.size),crop=list(src.size),native_origin=[716,97],clear=int((alpha==0).sum()),partial=int(((alpha>0)&(alpha<255)).sum()),opaque=int((alpha==255).sum()),enclosed_zero_alpha_islands_4px=hole,purple_anchor_px=[dict(source=i,fitted=j,error=round(math.dist(i,j),3)) for i,j in zip(a,b)],bbox=local.getbbox(),clear_bottom_strip=int((alpha[-25:]==0).sum()),presentation='fixed-view fitted layer; no backing, shadow, outdoor parallax or runtime geometry')
Path('qa.json').write_text(json.dumps(q,indent=2)+'\n');print(json.dumps(q))
