from PIL import Image
import numpy as np,json
p,e,d=[Image.open(n+'.png').convert('RGB') for n in ('parent','east','donor')]
assert p.size==e.size==(1774,887)
o=np.asarray(e).copy(); src=np.asarray(d.resize((590,420),Image.Resampling.LANCZOS))[:,280:]
band=o[455:875,:250]
x=np.arange(250)[None,:];y=np.arange(420)[:,None]
def easing(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
mask=(easing((250-x)/110)*easing((419-y)/55))[:,:,None]
band[:]=np.rint(band*(1-mask)+src[:,:250]*mask).astype('uint8')
a=np.asarray(p);b=np.asarray(e)
def err(v,y0,y1):return float(np.abs(a[y0:y1,-1].astype('int16')-v[y0:y1,0].astype('int16')).mean())
q={"parent_origin":[0,0],"east_origin":[1774,0],"source_shape":list(d.size),"intended_cut":[280,0,530,420],"native_window":[0,455,250,875],"lower_before":err(b,455,875),"lower_after":err(o,455,875),"rim_before":err(b,465,575),"rim_after":err(o,465,575),"flight_before":err(b,180,445),"flight_after":err(o,180,445),"changed_cells":int(np.any(o!=b,2).sum())}
assert np.array_equal(o[:455],b[:455]) and np.array_equal(o[:,250:],b[:,250:]) and np.array_equal(o[875:],b[875:])
Image.fromarray(o).save('east-joint-trial.png',optimize=True)
m=Image.new('RGB',(590,840))
for j,v in enumerate([e,Image.fromarray(o)]):
 m.paste(p.crop((1494,455,1774,875)),(0,420*j));m.paste(v.crop((0,455,310,875)),(280,420*j))
m.save('native-join.jpg',quality=93)
v=Image.new('RGB',(3548,887));v.paste(p,(0,0));v.paste(Image.fromarray(o),(1774,0));v.thumbnail((1200,400));v.save('overview.jpg',quality=91)
open('set.json','w').write(json.dumps(q,indent=2)+'\n');print(q)
