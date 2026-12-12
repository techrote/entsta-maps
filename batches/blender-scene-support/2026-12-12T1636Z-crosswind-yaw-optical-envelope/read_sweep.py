from PIL import Image
import numpy as np,json
report=[]
tile=(312,189);board=Image.new('RGB',(tile[0]*5,tile[1]*2),'#202532')
for i,yaw in enumerate([-36,-18,0,18,36]):
 A,B,M=[Image.open(f'{i}-{n}.png').convert('RGBA') for n in ('as-is','softer','mask')]
 a,b,m=[np.array(x).astype('int16') for x in (A,B,M)]
 s=(m[:,:,3]>32)&(a[:,:,3]>32)&(a[:,:,3]<250)
 def peak(x):return dict(p95_rgb_peak=float(np.quantile(x[:,:,:3].max(2)[s],.95)),mean_rgb=float(x[:,:,:3][s].mean()),near_clip=int((x[:,:,:3].max(2)[s]>=250).sum()),foil_count=int(s.sum()))
 report.append(dict(yaw=yaw,as_is=peak(a),softer=peak(b),alpha_diff=int((a[:,:,3]!=b[:,:,3]).sum()),rgb_delta=float(abs(a[:,:,:3]-b[:,:,:3])[s].mean())))
 for j,img in enumerate((A,B)):
  img=img.resize(tile,Image.Resampling.LANCZOS);board.paste(img,(i*tile[0],j*tile[1]),img.getchannel('A'))
board.save('yaw-study.jpg',quality=94)
open('qc.json','w').write(json.dumps(report,indent=2)+'\n');print(report)
