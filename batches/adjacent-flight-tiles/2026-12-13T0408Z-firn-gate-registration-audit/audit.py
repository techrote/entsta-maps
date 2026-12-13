import numpy as np
from pathlib import Path
from PIL import Image
import json
D=Path(__file__).resolve().parent
a,b=[np.array(Image.open(D/(n+'.png')).convert('RGB'),dtype=np.int16) for n in ('parent','east')]
assert a.shape==b.shape==(887,1774,3)
x=a[:,-200:]; y=b[:,:200]
bands={"top_radiator":[8,235],"flange":[238,296],"frontal_berth":[302,377],"open_route":[420,600],"lower_block":[607,810]}
out={}
for key,(p,q) in bands.items():
 f=x[p:q];g=y[p:q]
 err=np.abs(f-g)
 # Aligned-window similarity finds a repeated graphic; adjacent edge compares the actual touching columns.
 xx=float(err.mean())
 zx=float(np.abs(a[p:q,-1,:]-b[p:q,0,:]).mean())
 exact=float((f==g).all(axis=-1).mean())
 within3=float((err<=3).all(axis=-1).mean())
 corr=int((f.max(axis=-1)>30).sum())
 # Zero-mean structural gradient similarity, deliberately excludes the black flight band.
 af=np.diff(f.astype(np.float32).mean(axis=-1),axis=1).ravel(); bf=np.diff(g.astype(np.float32).mean(axis=-1),axis=1).ravel()
 n=float(np.dot(af-af.mean(),bf-bf.mean())/(np.linalg.norm(af-af.mean())*np.linalg.norm(bf-bf.mean())+1e-9))
 out[key]={"y":[p,q],"repetition_RGB_MAE":round(xx,4),"direct_seam_RGB_MAE":round(zx,4),"aligned_exact_pixel_fraction":round(exact,6),"aligned_pixels_within_3_fraction":round(within3,6),"reference_pixels_over30":corr,"aligned_horizontal_gradient_r":round(n,5)}
out['source_registration_px']=[1774,0]
out['same_coordinate_compare_width']=200
out['aperture_max_RGB']=[int(a[420:600].max()),int(b[420:600].max())]
# Whole-row registration search scored separately from duplicate-window probe.
# Range is bounded and recorded, and black rows do not dilute structural scores.
jitters={}
for k,pq in list(bands.items()):
 if k=='open_route':continue
 p,q=pq
 vals=[(float(np.abs(a[p:q,-1,:]-b[p+d:q+d,0,:]).mean()),d) for d in range(max(-42,-p),min(42,887-q)+1)]
 jitters[k]={"best_candidate_row_minus_parent_row":min(vals)[1],"best_direct_seam_RGB_MAE":round(min(vals)[0],4)}
out["independent_touch_column_y_shift_search"]=jitters
(D/'audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
