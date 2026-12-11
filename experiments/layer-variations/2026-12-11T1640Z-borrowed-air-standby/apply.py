from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json,sys
from pathlib import Path
base,raw,screen=map(Image.open,sys.argv[1:])
base=base.convert('RGB'); donor=raw.convert('RGB').resize(base.size,Image.Resampling.LANCZOS)
m=Image.new('L',base.size);ImageDraw.Draw(m).rounded_rectangle((124,188,263,515),radius=22,fill=255)
m=m.filter(ImageFilter.GaussianBlur(8)); a=np.asarray(m).copy()
# Keep the uncalibrated cyan spill separate from fixed hardware.
a[:206,185:239]=0; a[493:,185:239]=0; a[:,276:]=0
m=Image.fromarray(a)
target=Image.composite(donor,base,m)
target.save('standby-backing.png',optimize=True);m.save('standby-mask.png')
base_on=Image.alpha_composite(base.convert('RGBA'),screen)
stand_on=Image.alpha_composite(target.convert('RGBA'),screen)
o=np.asarray(base,dtype=int);r=np.asarray(target,dtype=int);d=np.abs(r-o)
diff=np.any(d!=0,axis=2); assert not diff[a==0].any()
box=lambda z:[int(np.where(z)[1].min()),int(np.where(z)[0].min()),int(np.where(z)[1].max()+1),int(np.where(z)[0].max()+1)]
luma=lambda im:round(float((np.asarray(im,dtype=float)[245:455,204:217,:3]@np.array([.2126,.7152,.0722])).mean()),2)
q={'size':base.size,'donor_size':raw.size,'changed_pixels':int(diff.sum()),'native_change_box_in_crop':box(diff),'outside_patch_changes':0,'screen_reused_unchanged':True,'outer_feather_rgb_mae':round(float(d[(a>0)&(a<=32)].mean()),3),'tube_luma_srgb_proxy_0_255':{'lit_screen_off':luma(base),'standby_screen_off':luma(target),'lit_screen_on':luma(base_on),'standby_screen_on':luma(stand_on)}}
Path('qa.json').write_text(json.dumps(q,indent=2)+'\n')
sheet=Image.new('RGB',(1440,780),'#1d1918'); draw=ImageDraw.Draw(sheet)
for i,(im,title) in enumerate([(base,'Lit / screen removed'),(target,'Standby / screen removed'),(base_on,'Lit / screen fitted'),(stand_on,'Standby / screen fitted')]):
    sheet.paste(im.convert('RGB'),(360*i,30));draw.text((360*i+8,6),title,fill='white')
sheet.save('comparison.jpg',quality=87,optimize=True)
