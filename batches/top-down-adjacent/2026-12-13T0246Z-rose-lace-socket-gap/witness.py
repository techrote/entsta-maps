import json
from PIL import Image
from pathlib import Path
A=Image.open('west.png').convert('RGBA')
B=Image.open('parent.png').convert('RGBA')
W,H=A.size
def run(vec):
 out=[]; j=None
 for i,c in enumerate(vec+[False]):
  if c and j is None:j=i
  if not c and j is not None:out.append([j,i]);j=None
 return out
def row_ranges(mask, x0, x1, level):
 return run([any(mask.getpixel((x,y))>=level for x in range(x0,x1)) for y in range(H)])
a=A.getchannel('A');b=B.getchannel('A')
d={}
for t in [1,8,32,128,220]:
 d[str(t)]={"west_outer_12":row_ranges(a,W-12,W,t),"parent_outer_12":row_ranges(b,0,12,t)}
w=[]
for lo,hi in [(55,92),(99,136),(760,860)]:
 L=[(x,y) for y in range(lo,hi) for x in range(W-200,W) if a.getpixel((x,y))>=32]
 R=[(W+x,y) for y in range(lo,hi) for x in range(0,155) if b.getpixel((x,y))>=32]
 best=min(((q[0]-p[0])**2+(q[1]-p[1])**2,p,q) for p in L for q in R) if L and R else None
 w.append(dict(rows=[lo,hi],nearest_distance=None if best is None else best[0]**.5,west_xy=None if best is None else best[1],parent_pair_xy=None if best is None else best[2],west_count=len(L),parent_count=len(R)))
band=run([not any(a.getpixel((x,y)) for x in range(W-32,W)) and not any(b.getpixel((x,y)) for x in range(32)) for y in range(H)])
out=dict(native=[W,H],west_world_origin=[-W,0],parent_world_origin=[0,0],threshold_profiles=d,socket_witness=w,common_all_clear_32px=band)
Path("fit.json").write_text(json.dumps(out,indent=2)+"\n")
for name,col in [('dark','#171820'),('light','#e5e0d9')]:
 for yy,tag in [(0,'upper'),(687,'lower')]:
  m=Image.new('RGBA',(375,200),col);m.alpha_composite(A.crop((W-200,yy,W,yy+200)),(0,0));m.alpha_composite(B.crop((0,yy,175,yy+200)),(200,0));m.convert('RGB').save(f'{tag}-{name}.jpg',quality=92)
print(json.dumps(out))
