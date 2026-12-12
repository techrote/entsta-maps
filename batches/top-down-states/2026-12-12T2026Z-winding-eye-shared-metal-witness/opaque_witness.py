from PIL import Image,ImageDraw
from scipy import ndimage as n
import numpy as np,json
A,B=(np.asarray(Image.open(x+'.png').convert('RGBA')) for x in ('closed','open'))
assert A.shape==B.shape==(1199,1312,4)
H,W=A.shape[:2]
polys=[[(699,108),(770,108),(834,139),(850,171),(813,178),(725,148)],
       [(1084,396),(1111,416),(1134,486),(1127,520),(1102,496),(1085,464)],
       [(672,1022),(714,1034),(769,1015),(817,1008),(815,1040),(767,1081),(708,1091)]]
guard=Image.new('1',(W,H)); gd=ImageDraw.Draw(guard)
anchors=[(647,128),(1106,594),(647,1074),(174,593),(1218,125),(178,985)]
for x,y in anchors:gd.rectangle((x-20,y-20,x+19,y+19),fill=1)
gd.polygon([(1011,826),(1053,854),(983,936),(847,988),(706,1036),(690,1011),(831,968),(961,904)],fill=1)
G=np.asarray(guard)
agreement=(np.all(A==B,axis=2)&(A[:,:,3]>=240)&~G)
interior=n.distance_transform_edt(agreement)>=5
weight=np.zeros((H,W),dtype=float)
meta=[]
for poly in polys:
 m=Image.new('1',(W,H));ImageDraw.Draw(m).polygon(poly,fill=1)
 island=np.asarray(m)&interior
 dist=n.distance_transform_edt(island)
 w=np.clip((dist-1)/5,0,1)
 weight=np.maximum(w,weight)
 meta.append({'polygon':poly,'eligible':int(island.sum()),'full_opaque_weight':int((w==1).sum())})
mask=np.rint(weight*255).astype('uint8')
active=mask>0
assert active.sum()>2000 and not np.any(active&G)
Image.fromarray(mask).save('shared-metal-alpha-mask.png',optimize=True)
output=[]
for state in (A,B):
 z=state.copy(); al=z[:,:,3]; old=al.copy()
 al[active]=np.rint(old[active]+(255.-old[active])*mask[active]/255.).astype('uint8')
 assert np.all(al[mask==255]==255)
 assert np.array_equal(z[:,:,:3],state[:,:,:3])
 assert np.array_equal(z[~active],state[~active]) and np.array_equal(z[G],state[G])
 assert np.array_equal(z[:,:,3]==0,old==0)
 output.append(z)
assert np.array_equal(np.any(A!=B,axis=2),np.any(output[0]!=output[1],axis=2))
q={'size':[W,H],'origin':[0,0],'active_pixels':int(active.sum()),'guard_pixels':int(G.sum()),
   'fully_opaque_pixels_before_after':[int(((A[:,:,3]==255)&active).sum()),int(((output[0][:,:,3]==255)&active).sum())],
   'changed_pixels':int((A[:,:,3]!=output[0][:,:,3]).sum()),'unchanged_state_difference_mask':True,
   'rgb_unchanged':True,'zero_alpha_unchanged':True,'islands':meta}
open('qc.json','w').write(json.dumps(q,indent=2)+'\n'); print(q)
def compose(s,bg):
 im=Image.fromarray(s); base=Image.new('RGBA',im.size,bg);base.alpha_composite(im);return base.convert('RGB')
c=Image.new('RGB',(1180,540))
for j,bg in enumerate(('#23293a','#eee4d5')):
 for i,z in enumerate(output):
  im=compose(z,bg);im.thumbnail((300,270),Image.Resampling.LANCZOS);c.paste(im,(i*300,j*270))
 tile=compose(output[j],bg).crop((675,90,860,190)).resize((555,270));c.paste(tile,(615,j*270))
c.save('matte-witness.jpg',quality=94)
