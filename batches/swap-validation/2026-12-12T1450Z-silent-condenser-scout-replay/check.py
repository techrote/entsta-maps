from PIL import Image
import numpy as np,json
ims=[np.asarray(Image.open(f+'.png').convert('RGB')) for f in ['source','backing','expected-new']]
base,b,expected=ims
f=np.asarray(Image.open('scout.png').convert('RGBA')).astype(np.uint32)
h,w=f.shape[:2];a=f[:,:,3:];mask=a[:,:,0]!=0; orig=(1320,420);new=(862,397)
def composite(bg,xy):
 x,y=xy; out=bg.copy()
 d=out[y:y+h,x:x+w]
 d[:]=np.uint8((f[:,:,:3]*a+d.astype(np.uint32)*(255-a)+127)//255)
 return out
def region(xy,img):
 x,y=xy
 return img[y:y+h,x:x+w]
targets=[(orig,base),(new,expected)];out={};out['native']=[1774,887];out['zero_fractional_opaque']=[int((a==0).sum()),int(((a>0)&(a<255)).sum()),int((a==255).sum())]
for xy,truth in targets:
 ref=composite(b,xy); err=np.abs(ref.astype(int)-truth)
 checks={}
 for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
  shift=composite(b,(xy[0]+dx,xy[1]+dy))
  e=np.abs(shift.astype(int)-truth)
  checks[str((dx,dy))]=int(np.any(e,axis=2).sum())
 out[str(xy)]={'mismatches':int(np.any(err,axis=2).sum()),'max_channel_error':int(err.max()),'one_px_wrong_origin_changed':checks}
assert all(out[str(xy)]['mismatches']==0 for xy,_ in targets)
out['overscan']={'assumed_shift_px':[16,8],'needed_left_right':16,'needed_top_bottom':8,'already_present':0}
dark=np.zeros((h,w,3),np.uint32)+np.array([7,7,12],np.uint32);light=dark*0+np.array([220,213,198],np.uint32)
c=lambda g:np.uint8((f[:,:,:3]*a+g*(255-a)+127)//255)
pan=np.concatenate([region(orig,base),region(new,expected),c(dark),c(light)],axis=1)
Image.fromarray(pan).resize((1320,138),Image.Resampling.NEAREST).save('witness.png')
out['light_control_dark_fringe_fractional_count']=int(np.count_nonzero((a[:,:,0]>0)&(a[:,:,0]<255)&(c(light).max(2)<145)))
print(json.dumps(out,indent=2))
