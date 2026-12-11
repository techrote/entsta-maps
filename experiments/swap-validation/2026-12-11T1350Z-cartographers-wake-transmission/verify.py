from PIL import Image, ImageDraw
from pathlib import Path
import numpy as np, sys, json
base,raw,chosen,out=map(Path,sys.argv[1:])
out.mkdir(exist_ok=True,parents=True)
states=[np.asarray(Image.open(p).convert("RGBA")) for p in (base,raw,chosen)]
a,b,c=states
assert a.shape==c.shape==(897,1754,4) and b.shape==(896,1754,4)
change=np.any(a!=c,axis=2)
assert not change[:564].any() and not change[606:].any()
assert not change[:,:1520].any() and not change[:,1568:].any()
x0,y0,x1,y1=1363,505,1597,675
def tolin(x):
    x=np.asarray(x,dtype=float)/255
    return np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
def to8(x):
    return np.rint(255*np.where(x<=.0031308,12.92*x,1.055*x**(1/2.4)-.055)).astype("uint8")
stripe=np.broadcast_to((np.arange(x0,x1)%18<9)[None,:,None],(y1-y0,x1-x0,1))
lo,hi=tolin([26,223])
refs={"ring":(1430,550,1457,582),"insert":(1531,574,1560,597),"hub":(1434,634,1454,645)}
report={}
sheet=Image.new("RGB",(744,579),(21,26,31)); td=ImageDraw.Draw(sheet)
for k,(name,arr) in enumerate(zip(["Original amber insert","ImageGen smoke donor","Registered smoke insert"],states)):
    view=arr[y0:y1,x0:x1]
    alpha=view[...,3:]/255.
    rgb=tolin(view[...,:3])
    dark=rgb*alpha+lo*(1-alpha)
    light=rgb*alpha+hi*(1-alpha)
    slope=(light-dark)/(hi-lo)
    f=np.max(np.abs(slope-(1-alpha)))
    assert f<1e-12
    td.text((248*k+7,8),name,fill="white")
    for i,pix in enumerate([np.where(stripe,light,dark),np.where(stripe,dark,light),slope]):
        im=Image.fromarray(to8(pix))
        sheet.paste(im,(248*k+7,27+179*i))
    report[name]={}
    for key,(x,y,X,Y) in refs.items():
        v=slope[y-y0:Y-y0,x-x0:X-x0]
        report[name][key]={"pixels":v.shape[0]*v.shape[1],"min":float(v.min()),"median":float(np.median(v)),"max":float(v.max())}
r=report["Registered smoke insert"]
assert r["ring"]["min"]>.99999 and r["hub"]["max"]<=.02 and .49<r["insert"]["min"]<=r["insert"]["max"]<.55
assert report["ImageGen smoke donor"]["insert"]["max"]<.02
td.text((8,554),"Rows: stripe phase 0; phase shifted 9 px; linear backdrop response (white = full reveal).",fill="white")
sheet.save(out/"comparison.jpg",quality=95)
(out/"measurements.json").write_text(json.dumps({"roi_xyxy":refs,"linearity":"linear RGB source-over, one reveal per texel not calibrated optics","outside_inset_changes":0,"region_backdrop_response":report},indent=2)+"\n")
