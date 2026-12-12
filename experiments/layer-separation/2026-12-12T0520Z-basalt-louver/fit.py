from PIL import Image
import numpy as np,sys
a=Image.open(sys.argv[1]).convert('RGBA')
# witnesses in normalized 900x436 donor coordinates, measured before fitting
src=np.array([(121,0),(795,0),(51,397),(702,401)],float)
dst=np.array([(125,0),(766,0),(48,376),(685,377)],float)
design=np.c_[dst,np.ones(len(dst))]
fit=np.linalg.lstsq(design,src,rcond=None)[0]; print('residual',np.linalg.norm(design@fit-src,axis=1))
s=tuple(fit[:,0]*a.width/900)+tuple(fit[:,1]*a.height/436)
im=a.convert('RGBa').transform((900,436),Image.Transform.AFFINE,s,Image.Resampling.BICUBIC).convert('RGBA')
im.save('louver.rgba.png')
b=np.asarray(im)[:,:,3];print(a.size,a.mode,'clear',np.sum(b==0),'opaque',np.sum(b==255),'gap',int(b[156,435]),int(b[280,400]))
out=Image.new('RGB',(900,872))
for i,col in enumerate(('#1c222c','#cbd1d9')):
 z=Image.new('RGBA',im.size,col);z.alpha_composite(im);out.paste(z.convert('RGB'),(0,i*436))
out.save('mattes.jpg',quality=92,optimize=True)
