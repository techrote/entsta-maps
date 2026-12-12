from PIL import Image
from scipy.ndimage import label,binary_dilation
import numpy as np,json
full=np.array(Image.open('../full.png'))
back=np.array(Image.open('../back.png'))
orig=np.array(Image.open('../shifted.png'))
arc=np.array(Image.open('../arc.png'))
H,W=arc.shape[:2]
alpha=arc[:,:,3]; l,n=label(alpha>0,np.ones((3,3)))
chosen=[]
for i in range(1,n+1):
 y,x=np.nonzero(l==i)
 if len(y)>10 and x.min()>=650 and x.max()<1124 and y.min()>24 and y.max()<149:chosen.append(i)
mask=np.isin(l,chosen)
sel=arc.copy();sel[~mask]=0
G=full[:H].copy(); G[mask]=back[:H][mask]
ROW=[-16,-8,0,8,16]; COL=[-8,-4,0,4,8]
threshold=45
# Bright points here are scalar stress witnesses, not identified foreground stars.
sky=full[:H].max(2)>threshold
runs=[]
for dy in COL:
 for dx in ROW:
  roll=np.roll(sel,(dy,dx),(0,1)); m=roll[:,:,3]>0
  replay=np.asarray(Image.alpha_composite(Image.fromarray(G).convert('RGBA'),Image.fromarray(roll)))[:,:,:3]
  touched=m&~mask
  bright_touched=touched&sky
  report=dict(dx=dx,dy=dy,dest_pixels=int(m.sum()),hits_other_arc=int((touched&(alpha>0)).sum()),bright_untagged=int((bright_touched&(alpha==0)).sum()),outside_gate_deltas=int(np.any(replay!=full[:H],axis=2)[~(mask|m)].sum()))
  if (dx,dy)==(8,-4):
   report.update(native_exact=bool(np.array_equal(replay,orig[:H])),landing_bright_rgbmax=int(full[:H][touched].max()),opaque=int((roll[:,:,3]==255).sum()),partial=int(((roll[:,:,3]>0)&(roll[:,:,3]<255)).sum()))
  if (dx,dy)==(0,0):
   r=np.abs(replay.astype('int16')-full[:H].astype('int16'));report.update(rest_peak=int(r.max()),rest_mae=float(r[mask].mean()))
  runs.append(report)
s=np.where(mask); bounds=(int(s[1].min()),int(s[0].min()),int(s[1].max()+1),int(s[0].max()+1))
witness=full[348:415,1206:1302]
info=dict(source_xyxy=bounds,overscan_inward_only_for_full_strip=dict(left=16,right=16,top=8,bottom=8,frame_fails=['left','top']),requested_reveal_margin=[16,8],flyer_crop=[1206,348,1302,415],flyer_exact=bool(np.array_equal(witness,orig[348:415,1206:1302])),whole_below_strip_exact=bool(np.array_equal(full[H:],orig[H:])),runs=runs)
open('qc.json','w').write(json.dumps(info,indent=2)+'\n')
crop=(620,12,1160,163); P=Image.new('RGB',(540,151*2+67));P.paste(Image.fromarray(full).crop(crop),(0,0));P.paste(Image.fromarray(orig).crop(crop),(0,151));P.paste(Image.fromarray(witness),(0,302));P.save('registered.png')
print(bounds,[r for r in runs if (r['dx'],r['dy']) in [(0,0),(8,-4)]]);print('sweep adverse:',sum(r['hits_other_arc']>0 for r in runs),max(r['hits_other_arc'] for r in runs),sum(r['bright_untagged']>0 for r in runs))
