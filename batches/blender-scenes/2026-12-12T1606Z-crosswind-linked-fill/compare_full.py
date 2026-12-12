from PIL import Image
import json,numpy as np
report={}
grid=Image.new('RGB',(1092,663),'#202937')
for j in range(3):
 A,F,B,C=[Image.open(f'{j}-{n}.png').convert('RGBA') for n in ('control','mask','whole','linked')]
 a,f,b,c=[np.asarray(x).astype('int16') for x in (A,F,B,C)]
 q=(f[:,:,3]>32)&(a[:,:,3]>32)&(a[:,:,3]<250)
 g=(f[:,:,3]==0)&(a[:,:,3]==255)
 def dif(t,m):return round(float(abs(t[:,:,:3]-a[:,:,:3])[m].mean()),3)
 report[str(j)]=dict(foil_cells=int(q.sum()),structure_cells=int(g.sum()),foil_delta=[dif(b,q),dif(c,q)],other_solid_delta=[dif(b,g),dif(c,g)],alpha_changed=[int(np.count_nonzero(t[:,:,3]!=a[:,:,3])) for t in (b,c)])
 for i,image in enumerate((A,B,C)):
  img=image.resize((364,221),Image.Resampling.LANCZOS);grid.paste(img,(364*i,221*j),img.getchannel('A'))
open('qc.json','w').write(json.dumps(report,indent=2)+'\n')
grid.save('compare.jpg',quality=94)
print(report)
