from PIL import Image
import numpy as np,json
from scipy.ndimage import label
p=np.array(Image.open('parent.png').convert('RGBA'));A=p[:,:,3];x,y,X,Y=895,490,1312,700
m=np.zeros(A.shape,bool);m[y:Y,x:X]=A[y:Y,x:X]>0
g,_=label(A>64); J=g[575,1140]; assert J and (g==J).sum()==52119 and not np.any((g==J)&~m) and not np.any((A>64)&m&(g!=J))
o=p.copy();o[m]=0
f=p[y:Y,x:X].copy();f[~m[y:Y,x:X]]=0
Image.fromarray(o).save('key-absent.png',optimize=True);Image.fromarray(f).save('loose-key.png',optimize=True)
w=[(106,564),(213,929)]
for x0,y0 in w:
 assert np.array_equal(o[y0-5:y0+6,x0-5:x0+6],p[y0-5:y0+6,x0-5:x0+6])
z=o.copy();z[m]=p[m];assert np.array_equal(p,z)
for bg,n in [('#e9ddcd','light'),('#252940','dark')]:
 a=Image.new('RGB',(p.shape[1]*2,p.shape[0]),bg)
 for j,u in enumerate([p,o]):
  i=Image.fromarray(u);a.paste(i,(j*i.width,0),i)
 a.thumbnail((950,475));a.save(n+'.jpg',quality=94)
print(json.dumps(dict(origin=[x,y],size=[X-x,Y-y],canvas=[p.shape[1],p.shape[0]],removed_nonzero=int(m.sum()),removed_core=int(((A==255)&m).sum()),exact_rest=True,unchanged_fixed_witnesses=w,upper_slot_alpha_median=float(np.median(A[530:537,1039:1046])),outside_changed=int(((p!=o).any(2)&~m).sum())),indent=2))
