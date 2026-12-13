from PIL import Image, ImageDraw
from scipy.ndimage import label,binary_dilation
import numpy as np,json
p=Image.open('source.png').convert('RGB');s=np.asarray(p).astype(np.float32)
h,w=s.shape[:2]
x0,y0,x1,y1=495,690,1255,840
pbox=s[y0:y1,x0:x1]
# Independent vacuum strips left and right of this shelf; interpolate their per-row medians.
left=np.median(s[y0:y1,488:503],axis=1); right=np.median(s[y0:y1,1267:1299],axis=1)
r=np.linspace(0,1,x1-x0)[None,:,None]; bg=left[:,None]*(1-r)+right[:,None]*r
dist=np.max(np.abs(pbox-bg),axis=2)
L,n=label(dist>6.5,np.ones((3,3))); count=np.bincount(L.ravel());count[0]=0
primary=L==int(count.argmax())
# Admit low-signal pixels only where they touch the measured shelf, not across rail apertures.
support=primary | (binary_dilation(primary)&(dist>3.5))
a=np.clip((dist-3.5)/20,0,1)*support
a8=np.floor(255*a+.5).astype('uint8')
# Unmix the inferred backdrop only on the edge; do not touch opaque RGB.
af=np.maximum(a8.astype(np.float32)/255,.003)[:,:,None]
rgb=np.round(np.clip((pbox-bg*(1-af))/af,0,255)).astype(np.uint8);rgb[a8==0]=0
rgba=np.zeros((h,w,4),dtype='uint8');rgba[y0:y1,x0:x1]=np.dstack((rgb,a8))
layer=Image.fromarray(rgba)
layer.save('central-loading-shelf.rgba.png',optimize=True)
bgFull=p.copy(); bgFull.paste(Image.fromarray(np.clip(bg,0,255).astype('uint8')),(x0,y0))
replay=Image.alpha_composite(bgFull.convert('RGBA'),layer).convert('RGB')
crops=[]
for colour in ['#161322','#dbe4e2']:
 q=Image.new('RGBA',p.size,colour);q.alpha_composite(layer);crops.append(q.crop((x0,y0,x1,y1)).convert('RGB'))
v=Image.new('RGB',(760,683),'#202932');d=ImageDraw.Draw(v)
tiny=p.copy();tiny.thumbnail((760,363));v.paste(tiny,(0,0));b=ImageDraw.Draw(v)
bx=(x0*tiny.width/w,y0*tiny.height/h,x1*tiny.width/w,y1*tiny.height/h);b.rectangle(bx,outline='#f8df9d',width=2)
for i,(name,img) in enumerate(zip(('DARK MATTE','LIGHT MATTE'),crops)):
 yy=380+i*150; b.text((8,yy),name,fill='#ebf5ef');v.paste(img.resize((760,126)),(0,yy+19))
v.save('matte-witness.jpg',quality=89)
paint=a8==255; aa=np.asarray(replay)[y0:y1,x0:x1];err=np.abs(aa.astype('int16')-pbox)
rece={'size':[w,h],'origin':[0,0],'bounded_work':[x0,y0,x1,y1],'nonzero_bounds':layer.getchannel('A').getbbox(),'opaque_pixels':int(paint.sum()),'exact_opaque_RGB':int(np.all(rgb==pbox,axis=2)[paint].sum()),'fractional_pixels':int(((a8>0)&(a8<255)).sum()),'alpha_zero_in_crop':int((a8==0).sum()),'replay_mae_nonzero':round(float(err[a8>0].mean()),3),'rail_clear_probes':{str((x,y)):int(rgba[y,x,3]) for x,y in [(609,716),(751,716),(834,716),(984,716),(1114,710),(1200,751)]},'output_changed_outside_area':int((rgba[:y0,:,3]>0).sum()+(rgba[y1:,:,3]>0).sum()+(rgba[:,:x0,3]>0).sum()+(rgba[:,x1:,3]>0).sum())}
assert rece['opaque_pixels']==rece['exact_opaque_RGB'] and not rece['output_changed_outside_area']
print(json.dumps(rece,indent=2))
