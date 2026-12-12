from PIL import Image
import numpy as np,json
table={}
grid=Image.new('RGB',(1144,522))
for j,k in enumerate(['top','under','nadir']):
 A=Image.open(k+'-0.png').convert('RGBA');a=np.asarray(A).astype(int)
 m=(a[:,:,3]>32)&(a[:,:,3]<250)
 def stats(v):
  t=np.asarray(v).astype(int);peak=t[:,:,:3].max(2)
  return dict(code_peak_p95=float(np.quantile(peak[m],.95)),near_white=int(((peak>=247)&m).sum()),rgb_mean=float(t[:,:,:3][m].mean()),alpha_changes=int(np.count_nonzero(t[:,:,3]!=a[:,:,3])),covered_rgb_mae=float(abs(t[:,:,:3]-a[:,:,:3])[a[:,:,3]>0].mean()))
 vals=[]
 for i,f in enumerate([1,.65,.4,0]):
  I=Image.open(f'{k}-{i}.png').convert('RGBA');r=stats(I);r['upper_factor']=f;vals.append(r)
  Q=Image.alpha_composite(Image.new('RGBA',I.size,(216,215,214,255) if j==0 else (20,23,28,255)),I);grid.paste(Q.resize((286,174)).convert('RGB'),(i*286,j*174))
 table[k]=vals
grid.save('paired.jpg',quality=94)
with open('qc.json','w') as f:json.dump(table,f,indent=2);f.write('\n')
print(table)
