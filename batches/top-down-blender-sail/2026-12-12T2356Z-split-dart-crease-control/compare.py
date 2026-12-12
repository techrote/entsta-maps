from PIL import Image
import numpy as np,json
result={}
sheet=Image.new("RGB",(1020,930))
for i,v in enumerate(["upper","under","nadir"]):
 rows=[Image.open(f"{m}-{v}.png").convert("RGBA") for m in ["base","film"]]
 a,b=[np.array(j).astype(int) for j in rows]
 d=np.abs(a-b); f=(a[:,:,3]>0)&(a[:,:,3]<255)
 result[v]=dict(coverage_xor=int(np.count_nonzero((a[:,:,3]==0)!=(b[:,:,3]==0))),neutral_clear=int(np.count_nonzero(a[:,:,3]==0)),alpha_changed=int(np.count_nonzero(d[:,:,3])),alpha_max=int(d[:,:,3].max()),mean_fractional_rgb=float(d[:,:,:3][f].mean()))
 for j,r in enumerate(rows):
  back=Image.new("RGBA",r.size,"#151f2d" if v!="nadir" else "#d8d0c3");back.alpha_composite(r);sheet.paste(back,(510*j,310*i))
sheet.save("review.jpg",quality=90)
open("qc.json","w").write(json.dumps(result,indent=2)+"\n");print(result)
