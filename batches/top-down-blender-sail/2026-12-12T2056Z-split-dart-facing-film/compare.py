from PIL import Image
import numpy as np,json
out={}
grid=Image.new('RGB',(1020,930))
for j,n in enumerate(('upper','under','nadir')):
 P,Q=[Image.open(t+'-'+n+'.png').convert('RGBA') for t in ('base','film')]
 p,q=[np.array(x) for x in (P,Q)]
 a=p[:,:,3]
 f=(a>=24)&(a<=238)
 assert f.any() and np.any(a==0)
 delta=np.abs(p[:,:,:3].astype(np.int16)-q[:,:,:3])
 out[n]={'alpha_diff':int(np.count_nonzero(a!=q[:,:,3])),'clear_px':int(np.count_nonzero(a==0)),'partial_support':int(f.sum()),'partial_RGB_MAE':float(delta[f].mean()),'partial_RGB_peak':int(delta[f].max()),'partial_RGB_over4':int(np.any(delta[f]>4,axis=1).sum()),'partial_peak_channel_before_p95':float(np.percentile(p[:,:,:3].max(axis=2)[f],95)),'partial_peak_channel_after_p95':float(np.percentile(q[:,:,:3].max(axis=2)[f],95))}
 for i,im in enumerate((P,Q)):
  bg=(38,30,41) if j%2==0 else (223,217,202); grid.paste(Image.alpha_composite(Image.new('RGBA',im.size,(*bg,255)),im).convert('RGB'),(i*510,j*310))
grid.save('film-review.jpg',quality=92)
open('qc.json','w').write(json.dumps(out,indent=2)+'\n')
print(out)
