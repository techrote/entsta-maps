from PIL import Image, ImageDraw
from pathlib import Path
import sys,json,numpy as np
b,f,r,o=map(Path,sys.argv[1:])
o.mkdir(exist_ok=True,parents=True)
native=(965,422,1396,666)
back=Image.open(b).convert("RGBA")
assert back.size==(431,244)
fall,response=[Image.open(p).convert("RGBA").crop(native) for p in (f,r)]
base=np.asarray(back)
fa,ra=[np.asarray(q)[...,3] for q in (fall,response)]
support=(fa>0)|(ra>0)
def alpha(im,x):
    result=im.copy()
    result.putalpha(Image.fromarray(np.rint(np.asarray(im)[...,3]*x).astype(np.uint8)))
    return result
def frame(flow,pool):
    return Image.alpha_composite(Image.alpha_composite(back,alpha(fall,flow)),alpha(response,pool))
def envelope(flow,opening):
    # The response is delayed on start and disappears slightly before the fall.
    t=np.clip((flow-(.30 if opening else .15))/(.70 if opening else .85),0,1)
    return float(t*t*(3-2*t))
def diff(a,b):
    return np.any(np.asarray(a)!=np.asarray(b),axis=2)
samples=[(k/10,True) for k in range(11)]+[(k/10,False) for k in range(9,-1,-1)]
stills=[]; trace=[]
for flow,opening in samples:
    pool=envelope(flow,opening)
    variant=frame(flow,pool)
    d=diff(variant,back); q=diff(variant,frame(flow,0))
    assert not d[~support].any() and not d[:,:170].any() and not d[:,303:].any()
    assert not q[ra==0].any()
    if not flow: assert not d.any() and not q.any() and pool==0
    trace.append(dict(flow=flow,surface=pool,opening=opening,changed=int(d.sum()),response=int(q.sum())))
    stills.append(variant.convert("RGB"))
assert not diff(stills[0],stills[-1]).any()
assert not diff(stills[0],base[...,:3]).any()
negative=frame(0,1)
negative_pixels=int(diff(negative,back).sum())
assert negative_pixels>0
# Encode display-only animation on a narrow crop; validation above is against original RGB frames.
vp=(158,16,309,225)
animated=[im.crop(vp).resize((302,418),Image.Resampling.BICUBIC) for im in stills]
palette=animated[10].quantize(colors=128)
gif=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in animated]
dur=[72]*len(gif);dur[0]=430;dur[10]=560;dur[-1]=310
gif[0].save(o/"transition.gif",save_all=True,append_images=gif[1:],duration=dur,loop=0,optimize=True)
sheet=Image.new("RGB",(904,566),(20,24,28)); draw=ImageDraw.Draw(sheet)
for i,(label,img) in enumerate([("Off: both layers exactly invisible",stills[0]),("Opening test: 30% fall before response",stills[3]),("On: complete fall with pool response",stills[10]),("Rejected: orphan reflection, absent parent",negative)]):
 x=i%2*452;y=i//2*283
 draw.text((x+8,y+9),label,fill="white");sheet.paste(img.convert("RGB"),(x+10,y+24))
sheet.save(o/"comparison.jpg",quality=95)
(o/"measurements.json").write_text(json.dumps(dict(native_crop=native,rgb_samples=len(stills),
 outside_support_max_changes=0,protected_neighbour_max_changes=0,off_round_trip_changes=0,
 rejected_orphan_reflection_pixels=negative_pixels,trace=trace),indent=2)+"\n")
