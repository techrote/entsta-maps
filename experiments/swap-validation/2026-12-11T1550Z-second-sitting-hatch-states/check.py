from PIL import Image, ImageDraw
from pathlib import Path
import numpy as np
import json
box=(825,380,1205,780)
def read(n): return Image.open(n+'.png').convert('RGBA')
scene=read('scene')
base=scene.copy()
base.paste(read('backing'),box[:2])
lid,grip=read('lid'),read('grip')
a,b=np.array(lid),np.array(grip)
assert np.array_equal(a[:,:,3],b[:,:,3])
def render(state):
    if state=='off': return base.copy()
    return Image.alpha_composite(base,{'plain':lid,'grip':grip}[state])
frames={s:render(s) for s in ['off','plain','grip']}
off,plain,raised=map(lambda s:np.array(frames[s]),['off','plain','grip'])
d=np.any(plain!=raised,axis=2)
alpha=a[:,:,3]
def exclusive_bounds(v):
    y,x=np.where(v)
    return [int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)]
assert not np.any(d[alpha<250])
assert np.array_equal(off[alpha==0],raised[alpha==0])
sequence=['off','grip','plain','off','plain','grip','off']
assert all(np.array_equal(np.array(render(k)),np.array(frames[k])) for k in sequence)
w,h=scene.size
def hit(state,panel,x,y):
    W,H=panel
    s=min(W/w,H/h)
    ox,oy=(W-w*s)/2,(H-h*s)/2
    U,V=(x-ox)/s,(y-oy)/s
    if state not in ['plain','grip'] or not (0<=U<w and 0<=V<h): return False
    return bool(alpha[int(V),int(U)]>=128)
rows=[]
for W,H in [(480,320),(960,540),(1280,720),(1920,1080)]:
    s=min(W/w,H/h); ox,oy=(W-w*s)/2,(H-h*s)/2
    px,py=1070,562
    q=lambda x,y:(ox+(x+.5)*s,oy+(y+.5)*s)
    assert hit('grip',(W,H),*q(px,py)) and hit('plain',(W,H),*q(px,py))
    assert not hit('off',(W,H),*q(px,py))
    assert not hit('grip',(W,H),*q(900,580))
    assert not hit('grip',(W,H),0,0)
    def resized(k): return np.array(frames[k].resize((int(w*s),int(h*s)),Image.Resampling.LANCZOS),dtype=int)[:,:,:3]
    delta=np.max(np.abs(resized('grip')-resized('plain')),axis=2)
    rows.append({'viewport':[W,H],'scene_fit':[int(w*s),int(h*s)],'grip_width_height_approx':[round(60*s,1),round(44*s,1)],'changed_pixels_over_12_levels':int((delta>12).sum())})
qa={'native_dimensions':[w,h],'alpha_ge128':int((alpha>=128).sum()),'alpha_zero':int((alpha==0).sum()),'alpha_changed':0,'grip_swap_changed_pixels':int(d.sum()),'grip_change_bounds_xyxy':exclusive_bounds(d),'outside_lid_changed_pixels':0,'seven_state_outputs_repeat_exactly':True,'coordinate_checks':20,'viewport_checks':rows}
Path('qa.json').write_text(json.dumps(qa,indent=2)+'\n')
im=Image.new('RGB',(1140,750),'#211c20')
draw=ImageDraw.Draw(im)
for i,k in enumerate(['off','plain','grip']):
    frame=frames[k]
    draw.text((i*380+10,8),{'off':'Lid off / reconstructed well','plain':'Existing cutout','grip':'D-ring state'}[k],fill='white')
    im.paste(frame.crop(box).convert('RGB'),(i*380,26))
    im.paste(frame.resize((380,253),Image.Resampling.LANCZOS).convert('RGB'),(i*380,450))
draw.text((8,716),'Top: native crop. Bottom: full view at 380 px wide. No hotspots drawn into the plates.',fill='white')
im.save('comparison.jpg',quality=88,optimize=True)
