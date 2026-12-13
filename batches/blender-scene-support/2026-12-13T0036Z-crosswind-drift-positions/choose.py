import json,math
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt
files=['approach.png','reverse.png']
A=[Image.open(f).convert('RGBA') for f in files]
D=[distance_transform_edt(np.asarray(a)[...,3]<16) for a in A]
scored=[]
for r in json.load(open('projected.json')):
 boxes=[tuple((math.floor(v) if j<2 else math.ceil(v)) for j,v in enumerate(q)) for q in r['boxes']]
 if not all(40<=x<X<=728 and 45<=y<Y<=390 for x,y,X,Y in boxes):continue
 safe=[float(dd[y:Y,x:X].min()) for dd,(x,y,X,Y) in zip(D,boxes)]
 if min(safe)<18:continue
 r.update(boxes=boxes,nearest_alpha16_px=safe)
 scored.append(r)
choices=[]
for r in sorted(scored,key=lambda r:min(r['nearest_alpha16_px']),reverse=True):
 if all(math.dist(s['xyz'],r['xyz'])>=2 for s in choices):choices.append(r)
 if len(choices)==3:break
assert choices
out=Image.new('RGB',(768,864))
colors=['#7bf7df','#ffc975','#d084ff']
for i,a in enumerate(A):
 g=Image.new('RGBA',a.size,'#171e29');g.alpha_composite(a);draw=ImageDraw.Draw(g)
 for j,r in enumerate(choices):
  p=r['boxes'][i];draw.rectangle(p,outline=colors[j],width=2);draw.text((p[0]+3,p[1]+2),str(j+1),fill=colors[j])
 out.paste(g.convert('RGB'),(0,432*i))
out.save('placement.jpg')
print(json.dumps(dict(candidates_measured=len(scored),chosen=choices),indent=2))
