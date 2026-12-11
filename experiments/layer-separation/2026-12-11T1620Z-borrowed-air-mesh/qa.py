from PIL import Image,ImageDraw
from pathlib import Path
import numpy as np,json,sys
crop=Image.open(sys.argv[1]).convert('RGBA')
donor=Image.open(sys.argv[2])
assert donor.mode=='RGBA'
source=[(112,190),(689,8),(705,1720),(111,1590)]
target=[(50,79),(283,6),(294,708),(52,649)]
eq=[]; val=[]
for (x,y),(u,v) in zip(target,source):
    eq += [[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]
    val += [u,v]
coeff=np.linalg.solve(eq,val)
fit=donor.transform(crop.size,Image.Transform.PERSPECTIVE,coeff,Image.Resampling.BICUBIC)
fit.save('fitted-diagnostic.png',optimize=True)
a=np.asarray(fit)[:,:,3]
panels={'inside_mesh':(97,141,236,591),'solid_left_frame':(56,131,70,325),'outside_at_right':(325,225,353,497)}
result={}
for name,(x,y,x1,y1) in panels.items():
    z=a[y:y1,x:x1]
    result[name]={'N':z.size,'alpha0':int((z==0).sum()),'alpha_le16':int((z<=16).sum()),'alpha_ge250':int((z>=250).sum()),'mean_transmission_pct':round(float((1-z/255).mean()*100),2)}
raw_alpha=np.asarray(donor)[:,:,3]
z=a[141:591,97:236]
result['mesh_reduction']={}
for scale in [1,.5,.25]:
    probe=np.asarray(Image.fromarray(z).resize((round(z.shape[1]*scale), round(z.shape[0]*scale)),Image.Resampling.BOX),dtype=float)
    result['mesh_reduction'][str(scale)]={'mean_transmission_pct':round(float((1-probe/255).mean()*100),2),'alpha_std':round(float(probe.std()),2)}
result['raw_alpha_counts']={str(k):int((raw_alpha>=k).sum()) for k in [1,16,128,250,255]}
result['fit_corner_witnesses']={'donor_xy':source,'crop_xy':target}
result['donor_size']=donor.size
result['crop_size']=crop.size
result['location_on_source']=[1115,15]
result['fit_note']='Four hand-picked corners are constraints, not independent accuracy witnesses.'
Path('qa.json').write_text(json.dumps(result,indent=2)+'\n')
light=Image.alpha_composite(Image.new('RGBA',crop.size,'#e4d9c2'),fit)
dark=Image.alpha_composite(Image.new('RGBA',crop.size,'#1c3546'),fit)
over=Image.alpha_composite(crop,fit)
sheet=Image.new('RGB',(4*360,780),'#252223')
dr=ImageDraw.Draw(sheet)
for i,(im,name) in enumerate([(crop,'Pinned crop'),(light,'Light matte'),(dark,'Cool dark matte'),(over,'Overlay on baked original (not clean)')]):
    dr.text((i*360+8,8),name,fill='white');sheet.paste(im.convert('RGB'),(i*360,30))
sheet.save('comparison.jpg',quality=87,optimize=True)
