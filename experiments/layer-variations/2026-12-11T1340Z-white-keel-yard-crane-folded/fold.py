from PIL import Image, ImageDraw
import numpy as np, json, sys
from pathlib import Path
extended,folded,backing,out=map(Path,sys.argv[1:])
out.mkdir(exist_ok=True,parents=True)
lo=Image.open(extended).convert("RGBA"); d=Image.open(folded).convert("RGBA")
a=np.asarray(lo); b=np.asarray(d).copy()
h,w=a.shape[:2]
assert b.shape[0]==h and b.shape[1]==w-1
b=np.pad(b,((0,0),(0,1),(0,0)))
Y,X=np.indices((h,w)); mix=np.clip((786-Y)/24,0,1); mix=mix*mix*(3-2*mix)
bb=b.copy(); bb[(X>557)|(Y<480)|(X<37)]=0
# Mix premultiplied colour across the flange; retain original bytes below the seam.
al=a[...,3]/255.; bl=bb[...,3]/255.; na=al*(1-mix)+bl*mix
rgb=(a[...,:3]*(al*(1-mix))[...,None]+bb[...,:3]*(bl*mix)[...,None])/np.maximum(na[...,None],1e-10)
c=np.dstack([np.rint(rgb),np.rint(na*255)]).astype("uint8")
c[mix==0]=a[mix==0]; c[mix==1]=bb[mix==1]
changed=np.any(c!=a,axis=2)
assert not changed[786:].any()
outimg=Image.fromarray(c)
outimg.save(out/"crane-folded.rgba.png",optimize=True)
M=np.array([[.6759032780295152,-.03588320846427556,96.3987421282726],[.003361697586241515,.658650060274728,306.20230374276827],[0,0,1]])
back=Image.open(backing).convert("RGBA"); assert back.size==(800,376)
witness=[]
sheet=Image.new("RGB",(1200,546),(20,23,27)); annotations=ImageDraw.Draw(sheet)
for i,(title,fg) in enumerate([("Common ceramic backing",None),("Extended (no cast shadow)",lo),("Folded (fixed shoes, no cast shadow)",outimg)]):
    if fg is not None:
        data=np.linalg.inv(M)[:2].copy();data[:,2]+=data[:,:2]@np.array([0,565])
        patch=fg.transform(back.size,Image.Transform.AFFINE,data.flatten(),Image.Resampling.BICUBIC)
        frame=Image.alpha_composite(back,patch)
        witness.append(np.asarray(frame))
    else:
        frame=back
    frame=frame.crop((40,55,635,365)).resize((396,206),Image.Resampling.LANCZOS)
    sheet.paste(frame.convert("RGB"),(400*i+2,35))
    annotations.text((400*i+8,14),title,fill="white")
for i,(title,fg) in enumerate([("Extended isolated",lo),("Folded isolated",outimg),("Raw folded donor",d)]):
    fg=fg.crop((35,480,808,932))
    matte=Image.new("RGBA",fg.size,(68,82,86,255))
    img=Image.alpha_composite(matte,fg).convert("RGB").resize((396,232),Image.Resampling.LANCZOS)
    sheet.paste(img,(400*i+2,290))
    annotations.text((400*i+8,266),title,fill="white")
sheet.save(out/"comparison.jpg",quality=94)
def support(v):
 y,x=np.where(v[...,3]>=128);return [int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)]
(out/"measurements.json").write_text(json.dumps(dict(sprite_size=lo.size,raw_size=d.size,base_begin_row=786,
  raw_base_changed_pixels=int(np.any(b[786:]!=a[786:],axis=2).sum()),candidate_base_changed_pixels=int(changed[786:].sum()),
  extended_support=support(a),folded_support=support(c),changed_sprite_pixels=int(changed.sum()),
  plate_base_witness_changed=int(np.any(witness[0][281:]!=witness[1][281:],axis=2).sum())),indent=2)+"\n")
