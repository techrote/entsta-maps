from PIL import Image
import numpy as np,json
s=Image.open('source.png').convert('RGBA');d=Image.open('donor.png').convert('RGBA');m=Image.open('mask.png').convert('L');d.putalpha(m)
assembled=s.copy()
r=[]
for i,box in enumerate([(1228,620,1283,675),(1673,609,1728,664)],1):
 layer=d.crop(box)
 layer.save(f'beacon-{i}.png')
 assembled.alpha_composite(layer,box[:2])
 a=np.asarray(layer)[:,:,3]
 r.append({'origin':box[:2],'size':layer.size,'solid':int((a==255).sum()),'fractional':int(((a>0)&(a<255)).sum()),'clear':int((a==0).sum())})
a,b,c=[np.asarray(x.convert('RGB')).astype(int) for x in (s,assembled,Image.open('saltglass-cold-beacons.png'))]
delta=np.any(a!=b,axis=2);err=np.abs(b-c)
assert not np.any(delta&(np.asarray(m)==0))
out={'blocks':r,'changed':int(delta.sum()),'changed_in_flight_band':int(delta[381:575].sum()),'max_difference_from_original_float_variant':int(err.max()),'exact_pixel_agreement':int((err.max(axis=2)==0).sum())}
print(out);open('receipt.json','w').write(json.dumps(out,indent=2)+'\n')
pairs=Image.new('RGB',(630,656))
for i,x in enumerate((s,assembled)):
 t=x.convert('RGB');t.thumbnail((630,315));pairs.paste(t,(0,i*328))
pairs.save('matched-overview.jpg',quality=92)
