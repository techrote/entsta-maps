from PIL import Image
from scipy import ndimage
import numpy as np,json,hashlib
A,B=[np.asarray(Image.open(n+'.png').convert('RGBA')) for n in ['original','donor']]
assert A.shape==B.shape==(1199,1312,4)
xx,yy=np.meshgrid(np.arange(1312),np.arange(1199))
def bore(t):
 a,_,=ndimage.label(t[:,:,3]==0); k=a[596,639]; assert k
 u=a==k; y,x=np.where(u)
 return dict(centroid=[float(x.mean()),float(y.mean())],box=[int(x.min()),int(y.min()),int(x.max()),int(y.max())],area=len(x))
h=bore(A); g=bore(B); cx,cy=h['centroid']; ry=(h['box'][3]-h['box'][1]+1)/2;rx=(h['box'][2]-h['box'][0]+1)/2
r=np.hypot((xx-cx),(yy-cy)*rx/ry)
def ease(x):
 k=np.clip(x,0,1);return k*k*(3-2*k)
weight=ease((410-r)/22)
# A slanted bronze brace overlaps the race at southeast; keep its visible root unchanged.
left,right,top,bottom=(770,1015,822,997)
from PIL import ImageDraw
m=Image.new('L',(1312,1199),0)
ImageDraw.Draw(m).polygon([(1011,826),(1053,854),(983,936),(847,988),(706,1036),(690,1011),(831,968),(961,904)],fill=255)
guard=np.asarray(m)>0
weight[guard]=0
active=weight>0
result=A.copy()
w=weight[active,None]
p=A[active].astype(float);q=B[active].astype(float);pa=p[:,3:4]/255;qa=q[:,3:4]/255
alpha=pa*(1-w)+qa*w
rgb=np.divide(p[:,:3]*pa*(1-w)+q[:,:3]*qa*w,alpha,out=np.zeros_like(p[:,:3]),where=alpha>0)
result[active]=np.round(np.c_[rgb,alpha*255]).clip(0,255).astype(np.uint8)
assert np.array_equal(result[~active],A[~active]) and np.array_equal(result[guard],A[guard])
r2=bore(result)
diff=np.any(result!=A,axis=2); vis=(result[:,:,3]>5)|(A[:,:,3]>5)
fit=[]
for x,y in [(647,128),(1106,594),(647,1074),(174,593),(1218,125),(178,985)]:
 a1=A[y-20:y+20,x-20:x+20];b1=result[y-20:y+20,x-20:x+20]
 fit.append([x,y,int(np.any(a1!=b1,axis=2).sum())])
opaque=ndimage.binary_erosion(result[:,:,3]>=200,iterations=4)
qc=dict(publish='fixed-state candidate; legacy base opacity hold',full_dims=[1312,1199],source_bore=h,raw_donor_bore=g,result_bore=r2,ellipse_centre=[cx,cy],donor_full_radius=388,hard_original_radius=410,brace_guard_cells=int(guard.sum()),inside_support=int(active.sum()),rgba_changed=int(diff.sum()),visible_changed=int((diff&vis).sum()),outside_guard_rgba_changed=int((diff&~active).sum()),changed_alpha=int((result[:,:,3]!=A[:,:,3]).sum()),fixed_anchor_rect_changes=fit,solid_core=int(opaque.sum()),exact_opaque_in_solid_core=int((opaque&(result[:,:,3]==255)).sum()))
Image.fromarray(result,'RGBA').save('race-registered.png',optimize=True)
c=Image.new('RGB',(1200,732))
for i,src in enumerate((A,B,result)):
 for j,col in enumerate(('#263845','#eadcc8')):
  im=Image.fromarray(src,'RGBA');im.thumbnail((400,366),Image.Resampling.LANCZOS)
  bg=Image.new('RGB',im.size,col);bg.paste(im,mask=im.getchannel('A'));c.paste(bg,(i*400,j*366))
c.save('state-comparison.jpg',quality=91)
open('qc.json','w').write(json.dumps(qc,indent=2)+'\n');print(qc)
