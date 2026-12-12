from pathlib import Path
import hashlib, json, subprocess
import numpy as np
from PIL import Image
from collections import deque
files={
 'plate.png':('9d6b79286e2ebdf8005278d5fac7d4e8cdaf0558','batches/ongoing-concepts/2026-12-12T2100Z-ash-lantern-loom/ash-lantern-loom.png','4102790a2ee94d656ed1aef4d3de6647f1feb3db'),
 'reel.png':('a4777271de443f63d031e68aaab2834b3eac15ec','batches/ongoing-concepts/2026-12-12T2120Z-ash-lantern-reel-layer/reel-only.png','28d5672459de6c1911da9ce93e6d9632464753af'),
 'cutout.json':('a4777271de443f63d031e68aaab2834b3eac15ec','batches/ongoing-concepts/2026-12-12T2120Z-ash-lantern-reel-layer/cutout.json','c68d42a23a664ebb93a8ff806c566f832123deef')
}
def blob(body):
 return hashlib.sha1(f'blob {len(body)}\0'.encode()+body).hexdigest()
for n,(rev,p,h) in files.items():
 path=Path(n)
 if not path.exists():
  subprocess.run(['curl','-fLsS','--retry','2','-o',str(path),f'https://raw.githubusercontent.com/techrote/entsta-maps/{rev}/{p}'],check=True)
 assert blob(path.read_bytes())==h
p=Image.open('plate.png').convert('RGB')
sprite=Image.open('reel.png')
m=json.loads(Path('cutout.json').read_text())
ox,oy=m['origin'];a=np.asarray(sprite)
assert sprite.mode=='RGBA' and p.size==(1774,887) and sprite.size==(185,184)
rs=np.asarray(p);al=a[:,:,3];y0,y1=361,559
pre=np.zeros(rs.shape[:2],dtype=np.uint8)
pre[oy:oy+sprite.height,ox:ox+sprite.width]=al
srcrop=rs[oy:oy+sprite.height,ox:ox+sprite.width]
zeros=al==0; reached=np.zeros_like(zeros); q=deque()
for y in range(sprite.height):
 for x in range(sprite.width):
  if zeros[y,x] and (y in (0,sprite.height-1) or x in (0,sprite.width-1)) and not reached[y,x]:
   reached[y,x]=True;q.append((y,x))
while q:
 y,x=q.popleft()
 for yy,xx in ((y-1,x),(y+1,x),(y,x-1),(y,x+1)):
  if 0<=yy<sprite.height and 0<=xx<sprite.width and zeros[yy,xx] and not reached[yy,xx]:
   reached[yy,xx]=True;q.append((yy,xx))
def paste(dx,dy):
 im=p.convert('RGBA')
 im.alpha_composite(sprite,(ox+dx,oy+dy))
 im=im.convert('RGB')
 out=np.asarray(im); changed=np.any(out!=rs,axis=2)
 moved=np.zeros_like(pre)
 moved[oy+dy:oy+dy+sprite.height,ox+dx:ox+dx+sprite.width]=al
 old=(moved==0)&(pre==255)
 assert np.count_nonzero(changed & (moved==0))==0 and np.count_nonzero(changed[y0:y1])==0
 return im,dict(offset=[dx,dy],changed_source_pixels=int(changed.sum()),old_opaque_baked_pixels_outside_new_alpha=int(old.sum()),flight_band_changes=int(changed[y0:y1].sum()),outside_moved_alpha_changes=int(np.count_nonzero(changed&(moved==0))))
rest,stat=paste(0,0)
moved,move=paste(8,0)
cases=[paste(dx,dy)[1] for dy in (-6,0,6) for dx in (-12,-8,0,8,12)]
assert stat['changed_source_pixels']==0
assert np.array_equal(a[:,:,:3][al==255],srcrop[al==255])
def grid(images,w,h,nc,out):
 sheet=Image.new('RGB',(w*nc,h*((len(images)+nc-1)//nc)),(49,45,43))
 for i,im in enumerate(images):
  arr=im.copy();arr.thumbnail((w,h),Image.Resampling.LANCZOS)
  sheet.paste(arr,(w*(i%nc)+(w-arr.width)//2,h*(i//nc)+(h-arr.height)//2))
 sheet.save(out,quality=95,subsampling=0)
grid([rest,moved],960,480,1,'map-pair.jpg')
box=(165,93,605,525)
grid([rest.crop(box),moved.crop(box)],440,432,2,'ship-crop.jpg')
mattes=[]
for color in ((20,24,28,255),(236,233,226,255)):
 m2=Image.new('RGBA',sprite.size,color);m2.alpha_composite(sprite); mattes.append(m2.convert('RGB'))
grid(mattes,185,184,2,'edge-mattes.jpg')
out=dict(native_plate=list(p.size),crop_size=list(sprite.size),origin=m['origin'],flight_band_y=[y0,y1],
 opaque=int(np.count_nonzero(al==255)),transparent=int(zeros.sum()),partial=int(np.count_nonzero((al>0)&(al<255))),
 enclosed_exact_zero_cells=int(np.count_nonzero(zeros&~reached)),
 empty_backing_available=False,
 shift_cases=cases,registration=stat,selected_shift=move,representative_crop=list(box),
 required_shift_sweep_overscan_xy=[12,6],where_originals_are=files,preview_blobs={})
for n in ('map-pair.jpg','ship-crop.jpg','edge-mattes.jpg'):
 out['preview_blobs'][n]=blob(Path(n).read_bytes())
Path('qa.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('shift_cases','where_originals_are')},default=list))

