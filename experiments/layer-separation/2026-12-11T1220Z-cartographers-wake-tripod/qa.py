from PIL import Image,ImageDraw
import numpy as np,json,sys
S,F,B=[Image.open(x).convert('RGBA') for x in sys.argv[1:]]
sizes=[i.size for i in (S,F,B)]
def counts(a):
 return {str(t):[int((a>=t).sum()),Image.fromarray((a>=t).astype('uint8')).getbbox()] for t in (1,16,64,128,192,250,255)}
f=F.resize(S.size,Image.Resampling.LANCZOS) if F.size!=S.size else F;b=B.resize(S.size,Image.Resampling.LANCZOS) if B.size!=S.size else B
af=np.asarray(f)[:,:,3]; box=(1290,505,1640,897); w,h=350,392
q={'native_sizes':sizes,'resampled_as_preview':len(set(sizes))!=1,'native_alpha':counts(np.asarray(F)[:,:,3]), 'regions':{}}
for key,(x0,y0,x1,y1) in {'ring interior':[1422,548,1460,573],'filter interior':[1527,569,1560,597],'metal hub':[1434,634,1454,645]}.items():
 a=af[y0:y1,x0:x1];q['regions'][key]={'box':[x0,y0,x1,y1],'zero':int((a==0).sum()),'band_64_192':int(((a>=64)&(a<=192)).sum()),'ge_250':int((a>=250).sum()),'median':float(np.median(a))}
outside=np.ones(af.shape,bool);outside[555:878,1370:1620]=False
delta=np.abs(np.asarray(S,dtype=np.int16)[:,:,:3]-np.asarray(b,dtype=np.int16)[:,:,:3]);q['outside_window_xyxy']=[1370,555,1620,878];q['backing_pixels_changed_outside']=int(np.any(delta[outside],axis=1).sum());q['backing_MAE_outside']=float(delta[outside].mean())
def matte(c):return Image.alpha_composite(Image.new('RGBA',S.size,c),f)
z=Image.new('RGB',(3*w,2*(h+21)),'#22252b');d=ImageDraw.Draw(z)
for i,(lab,p) in enumerate([('Source',S),('Removal donor',b),('Recomposite',Image.alpha_composite(b,f)),('Pale matte',matte('#d8cbbb')),('Dark matte',matte('#292532')),('Alpha',f.getchannel('A'))]):
 x=i%3*w;y=i//3*(h+21);d.text((x+8,y+5),lab,fill='white');z.paste(p.crop(box).convert('RGB'),(x,y+20))
z.save('/tmp/tripod122/comparison.jpg',quality=87,optimize=True)
open('/tmp/tripod122/measurements.json','w').write(json.dumps(q,indent=2)+'\n');print(q)
