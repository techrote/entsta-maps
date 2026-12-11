from PIL import Image
import numpy as np
from pathlib import Path
import json, sys, hashlib
extended, folded, backing = map(Path,sys.argv[1:4])
out=Path(sys.argv[4]);out.mkdir(exist_ok=True)
def blob(p):
 b=p.read_bytes();return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
assert [blob(p) for p in (extended,folded,backing)]==[
 '4b92f15fa2d87e7a126b160bc39b52c58b39aed8','3b61a40ff5c337e651867bf81cfaa9cdca309bcc','c926dc615753a436196e359b59f1f59d69df0cb0']
aff=np.array([[.6759032780295152,-.03588320846427556,96.3987421282726],[.003361697586241515,.658650060274728,306.20230374276827],[0,0,1]])
inv=np.linalg.inv(aff)[:2].copy();inv[:,2]+=inv[:,:2]@np.array([0,565])
b=Image.open(backing).convert('RGBA')
e,f=[Image.open(p).convert('RGBA').transform(b.size,Image.Transform.AFFINE,inv.flatten(),Image.Resampling.BICUBIC) for p in (extended,folded)]
source_e,source_f=[np.array(Image.open(p).convert('RGBA')) for p in (extended,folded)]
assert np.array_equal(source_e[786:],source_f[786:])
ea,fa=[np.array(p)[:,:,3] for p in (e,f)]
bare=np.array(b)
a0=np.array(Image.alpha_composite(b,e));a1=np.array(Image.alpha_composite(b,f))
assert np.array_equal(a0[281:],a1[281:])
m=(ea==255)&(fa==255) & np.all(np.array(e)==np.array(f),axis=2)
layers=[]
for p in (e,f):
 p=p.copy();p.putalpha(p.getchannel('A').point(lambda a:int(round(a*.5))));layers.append(p)
double=np.array(Image.alpha_composite(Image.alpha_composite(b,layers[0]),layers[1]))
fixed=np.array(Image.blend(Image.fromarray(a0),Image.fromarray(a1),.5))
outside=(ea==0)&(fa==0)
qc=dict(size=b.size,outside_both_sprites=int(outside.sum()),changed_outside_both=int(np.any(a0[outside]!=a1[outside],axis=-1).sum()),unchanged_base_from_y=281,exact_shared_opaque=int(m.sum()),shared_opaque_wrong_double_alpha=int(np.any(double[m]!=a0[m],axis=-1).sum()),shared_opaque_wrong_baked_blend=int(np.any(fixed[m]!=a0[m],axis=-1).sum()),extended_only_solid=int(((ea>=240)&(fa<=15)).sum()),folded_only_solid=int(((fa>=240)&(ea<=15)).sum()))
assert qc['changed_outside_both']==0 and qc['shared_opaque_wrong_double_alpha']>0
sheet=Image.new('RGB',(1200,640))
for idx,x in enumerate((a0,a1,double,fixed)):
 im=Image.fromarray(x).crop((70,30,653,342)).resize((600,320)).convert('RGB')
 sheet.paste(im,((idx%2)*600,(idx//2)*320))
sheet.save(out/'comparison.jpg',quality=91)
qc['comparison_blob']=blob(out/'comparison.jpg');qc['script_blob']=blob(Path(__file__))
(out/'qa.json').write_text(json.dumps(qc,indent=2)+'\n')
print(json.dumps(qc))
