from PIL import Image,ImageDraw
import numpy as np,json
out=Image.new('RGB',(880,1288),'#2c2e37');p=ImageDraw.Draw(out);r={}
for i,d in enumerate([15,33,55,75]):
 A,B=(Image.open(f'{d}-{n}.png').convert('RGBA') for n in ('control','lobe'))
 for j,x in enumerate((A,B)):
  out.paste(x,(j*440,i*322+20),x);p.text((j*440+8,i*322+4),f'{d} deg  '+['gain 0: control','gain .36: grazing lobe'][j],fill='white')
 a,b=(np.asarray(x).astype(np.int16) for x in [A,B]);u=a[:,:,3];v=b[:,:,3];m=(u>=24)&(u<=231)&(v>=24)&(v<=231); delta=np.abs(a-b)
 assert m.sum()>100
 r[d]={'fractional_pixels':int(m.sum()),'RGB_mean_abs':round(float(delta[:,:,:3][m].mean()),3),'RGB_95':float(np.percentile(delta[:,:,:3][m],95)),'alpha_max':int(delta[:,:,3].max()),'exact_clear_membership_flips':int(((u==0)!=(v==0)).sum())}
out.resize((760,1112)).save('sweep-review.jpg',quality=87);print(json.dumps({'angles_elevation_deg_approx_scene_xy':r,'gains':[0,.36],'engine':'Cycles CPU','resolution':[440,300],'samples':24,'seed':17},indent=2))
