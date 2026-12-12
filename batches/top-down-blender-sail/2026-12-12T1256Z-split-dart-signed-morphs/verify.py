import json,math,numpy as np
from scipy.spatial import cKDTree
src=json.load(open('source-points.json')); eng=json.load(open('godot-arrays.json'))
assert set(src)==set(eng)
face=json.load(open("source-faces.json"))
q={}
def y_up(v):
 a=np.array(v);return a[:,[0,2,1]]*np.array([1,1,-1])
for name,s in src.items():
 g=eng[name]; names=['Drawn in','Secondary flex sine','Secondary flex cosine'];assert names==g['names'] and g['mode']==0
 a=np.array(g['rows']);b=y_up(s['Deployed']);ds,ii=cKDTree(b).query(a[:,0]);print(name,max(ds),len(a),len(set(ii)),len(b),ii[np.argmax(ds)]);assert max(ds)<1e-5
 used=set(np.array(face[name]).ravel()); assert set(ii)==used; sf={tuple(sorted(v)) for v in face[name]}; gf={tuple(sorted(ii[np.array(ids)])) for ids in np.array(g["indices"]).reshape(-1,3)}; assert sf==gf,(len(sf-gf),len(gf-sf))
 X=np.stack([b]+[y_up(s[x]) for x in names],axis=1)[ii];maximum=0.; mp=0.; il=np.isin(ii,[1044,1072])
 for t in range(215):
  frame=1+t*.5;w=np.array([t/214,math.cos(frame*.172),math.sin(frame*.172)])
  v=a[:,0]+np.einsum('j,njk->nk',w,(a[:,1:]-a[:,0,None])); s2=X[:,0]+np.einsum('j,njk->nk',w,(X[:,1:]-X[:,0,None]))
  maximum=max(maximum,float(np.linalg.norm(v-s2,axis=1).max()))
  mp=max(mp,float(np.linalg.norm((v-(a[:,0]+w[0]*(a[:,1]-a[:,0])))[il],axis=1).max()))
 assert maximum<1e-5 and mp<1e-6
 q[name]={'source_vertices':len(b),'godot_split_vertices':len(a),'unique_source_points_reached':len(set(ii)),'maximum_position_error_m':maximum,'largest_flex_pin_displacement_m':mp,'godot_frame29_weights':g['weights'],'frames':215,'identical_triangle_connectivity':len(sf)}
open('morph-receipt.json','w').write(json.dumps(q,indent=2)+'\n')
print(q)
