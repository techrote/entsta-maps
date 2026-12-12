from PIL import Image, ImageFilter
import numpy as np,json
a=Image.open('base.png').convert('RGBA'); layer=Image.open('glazing.png').convert('RGBA')
assert a.size==layer.size==(1774,887)
b=np.asarray(a);o=np.asarray(layer); alpha=o[:,:,3];m=alpha==255
assert np.all((alpha==0)|m) and m.sum()==53478 and np.array_equal(np.asarray(Image.alpha_composite(a,layer)),b)
# Deliberate fixed-view emissive gradient pulled inward from the existing glass edge.
core=Image.fromarray(alpha).filter(ImageFilter.MinFilter(11)).filter(ImageFilter.GaussianBlur(8))
weight=np.asarray(core).astype(np.float32)/255
y,x=np.ogrid[:a.height,:a.width];weight*=np.exp(-((x-945)**2/9800+(y-295)**2/7000));weight*=m
state=o.copy();state[:,:,:3]=np.rint(np.clip(o[:,:,:3]+weight[:,:,None]*np.array([19,33,21]),0,255)).astype(np.uint8)
t=Image.fromarray(state); t.save('warm-glazing.png')
alt=Image.alpha_composite(a,t); changed=np.any(np.asarray(alt)!=b,axis=2);assert not changed[~m].any() and (state[:,:,3]==alpha).all()
assert not changed[485:560,:].any()
def moved(dx,dy):
 q=np.roll(alpha,(dy,dx),(0,1))
 return int(np.any(np.asarray(Image.alpha_composite(a,Image.fromarray(np.roll(state,(dy,dx),(0,1)))))!=b,axis=2)[~m].sum()),int((m&(q==0)).sum())
q=dict(changed=int(changed.sum()),flight_band_changed=int(changed[485:560,:].sum()),shifts={f'{dx},{dy}':dict(rgb_leak=moved(dx,dy)[0],old_footprint=moved(dx,dy)[1]) for dx,dy in [(8,0),(-8,0),(0,6),(0,-6)]})
out=Image.new('RGB',(620,310));box=(775,111,1085,421)
out.paste(a.crop(box).convert('RGB'),(0,0));out.paste(alt.crop(box).convert('RGB'),(310,0));out.save('native-detail.jpg',quality=92)
out=Image.new('RGB',(720,360))
for i,img in enumerate([a,alt]):img=img.convert('RGB');img.thumbnail((360,360));out.paste(img,(360*i,0))
out=out.crop((0,0,720,180));out.save('map-pair.jpg',quality=92)
open('qc.json','w').write(json.dumps(q,indent=2)+'\n');print(q)
