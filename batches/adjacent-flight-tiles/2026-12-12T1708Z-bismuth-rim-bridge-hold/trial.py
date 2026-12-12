import numpy as np
from PIL import Image
from pathlib import Path
import json
read=lambda p:np.asarray(Image.open(p).convert("RGB"))
west,east=read("west.png"),read("east.png")
donor=np.asarray(Image.open("donor.png").convert("RGB").resize((860,430),Image.Resampling.LANCZOS))
result=east.copy()
# Preserve the exact flight boundary y<457, feather only within the eastern lower structure.
D=donor[:,320:570].astype(float)
X=np.arange(250)[None,:]
Y=np.arange(430)[:,None]
wx=np.clip((250-X)/110,0,1)
wy=np.clip(Y/16,0,1)
f=wx*wy
f=f*f*(3-2*f)
# For a held test, retain the original y geometry instead of creating false alignment by a global warp.
result[457:,:250]=np.uint8(np.rint((1-f[...,None])*east[457:,:250]+f[...,None]*D))
Image.fromarray(result).save('trial-east.png')
def qc(v):
 dif=np.abs(v[457:,0].astype(float)-west[457:,-1]);band=np.abs(v[180:445,0].astype(float)-west[180:445,-1])
 return {"lower_edge_mae":float(dif.mean()),"flight_edge_mae":float(band.mean()),"lower_edge_strip_mae":[float(np.abs(v[a:b,0].astype(float)-west[a:b,-1]).mean()) for a,b in [(457,530),(530,690),(690,887)]]}
delta=np.any(result!=east,axis=2)
assert not delta[:457].any() and not delta[:,250:].any()
p=Image.new('RGB',(700,860));p.paste(Image.fromarray(np.hstack([west[457:,-250:],east[457:,:450]])),(0,0));p.paste(Image.fromarray(np.hstack([west[457:,-250:],result[457:,:450]])),(0,430));p.save('native-comparison.jpg',quality=96)
Image.fromarray(np.hstack([west,result])).resize((1064,266)).save('overview.jpg',quality=92)
info={"control":qc(east),"trial":qc(result),"changed_pixels":int(delta.sum()),"effective_gate_xyxy":[0,457,250,887],"unmodified_flight_band":True,"native_size":[1774,887],"grid_origin":[1774,0]}
Path('qc.json').write_text(json.dumps(info,indent=2)+'\n'); print(info)
