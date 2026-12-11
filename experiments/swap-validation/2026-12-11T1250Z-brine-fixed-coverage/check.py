from pathlib import Path
import json, sys
import numpy as np
from PIL import Image, ImageDraw

src, frost, out = map(Path, sys.argv[1:])
out.mkdir(parents=True, exist_ok=True)
a, b = [np.asarray(Image.open(p).convert("RGBA")).copy() for p in (src,frost)]
assert a.shape == b.shape == (1024,1536,4)
assert np.array_equal(a[...,3], b[...,3])
alpha = a[...,3]/255.
def linear(x):
    x=x/255.
    return np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
def byte(x):
    x=np.clip(x,0,1)
    return np.rint(255*np.where(x<=.0031308,x*12.92,1.055*x**(1/2.4)-.055)).astype("uint8")
lo, hi = linear(a[...,:3]),linear(b[...,:3])
middle=0.5*(lo+hi)
def on(rgb, cover, bg):
    return byte(rgb*cover[...,None]+linear(np.array(bg))*(1-cover[...,None]))
# After two sequential 50% opacity source-over draws, coverage is lower than the pinned carrier.
half=alpha*.5
stack_alpha=half+half*(1-half)
stack_rgb=(hi*half[...,None]+lo*(half*(1-half))[...,None])/np.maximum(stack_alpha[...,None],1e-10)
delta=np.any(a[...,:3]!=b[...,:3],axis=2)
assert not delta[798:].any() and not delta[alpha<16/255].any()
mid=byte(middle)
assert np.array_equal(byte(lo),a[...,:3]) and np.array_equal(byte(hi),b[...,:3])
assert np.all(mid>=np.minimum(a[...,:3],b[...,:3])) and np.all(mid<=np.maximum(a[...,:3],b[...,:3]))
ys,xs=np.nonzero(alpha>=16/255)
bbox=(max(int(xs.min())-6,0),max(int(ys.min())-6,0),min(int(xs.max())+7,1536),min(int(ys.max())+7,1024))
mattes=[(19,31,38),(224,220,204)]
labels=["Dry","Frost 50%, one layer","Frosted","Rejected: two half sprites"]
sheet=Image.new("RGB",(1000,600),(18,23,26))
label=ImageDraw.Draw(sheet)
err=[]
for j,bg in enumerate(mattes):
    row=[on(lo,alpha,bg),on(middle,alpha,bg),on(hi,alpha,bg),on(stack_rgb,stack_alpha,bg)]
    d=np.abs(row[1].astype(int)-row[3].astype(int))
    err.append(dict(matte=list(bg),pixels_differ=int(np.any(d,axis=2).sum()),max_channel_error=int(d.max())))
    for i,img in enumerate(row):
        frame=Image.fromarray(img).crop(bbox)
        frame.thumbnail((240,268))
        left=i*250
        label.text((left+10,j*300+8),labels[i],fill="white")
        sheet.paste(frame,(left+(250-frame.width)//2,j*300+25+(268-frame.height)//2))
sheet.save(out/"comparison.jpg",quality=95)
(out/"measurements.json").write_text(json.dumps(dict(canvas=[1536,1024],clip_box=bbox,alpha_difference_pixels=0,rgb_changes=int(delta.sum()),protected_rows_rgb_changes=int(delta[798:].sum()),coverage_drop_max=float((alpha-stack_alpha).max()),alpha_sample_253_correct=253/255,alpha_sample_253_stacked=1-(1-253/510)**2,matte_test=err),indent=2)+"\n")
