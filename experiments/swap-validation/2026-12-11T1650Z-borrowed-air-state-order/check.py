from PIL import Image,ImageDraw
import numpy as np,json
from pathlib import Path
rd=lambda f:Image.open(f+'.png').convert('RGBA')
lit,dim,screen=map(rd,['source','standby-backing','screen'])
m=np.asarray(Image.open('standby-mask.png'))>0
a=np.asarray(screen)[:,:,3]
data=lambda i:np.array(i,dtype=np.int16)[:,:,:3]
def render(power,mesh):
    behind=lit if power else dim
    return Image.alpha_composite(behind,screen) if mesh else behind
states={(p,s):render(p,s) for p in [False,True] for s in [False,True]}
def play(order):
    p=s=False
    for k in order:
        if k=='P':p=not p
        else:s=not s
    return data(render(p,s))
assert np.array_equal(play('PM'),play('MP'))
for order in ('PP','MM','PMPM','MPPM','PMMP','MMPP','PMPMPMPM'):
    assert np.array_equal(play(order),data(dim))
D=data(lit)-data(dim); V=data(render(True,True))-data(render(False,True))
assert not V[~m].any() and not (V-D)[a==0].any() and not V[a==255].any()
# Precompute emitted change with and without physical coverage.
pred=D*((255-a.astype(float))/255)[:,:,None]
e=float(np.max(np.abs(V-pred))); assert e <= 1.001
luma=lambda a:np.asarray(a,dtype=float)[245:455,204:217,:3]@np.array([.2126,.7152,.0722])
region=(slice(245,455),slice(204,217))
witness=np.abs(luma(lit)-luma(dim)); effect=np.abs(luma(states[True,True])-luma(states[False,True]))
# Incorrect order: copy lit-vs-standby change after drawing mesh.
bad_data=np.uint8(np.clip(data(states[False,True])+D,0,255))
bad=Image.fromarray(bad_data)
bad_diff=data(bad)-data(states[True,True])
bad_core=bad_diff[region]
q={'fixed_crop_size':lit.size,'power_and_cover_commute':True,'exact_reset_sequences':7,'outside_power_patch_changed':0,'intact_clear_alpha_pixels':int((a==0).sum()),'intact_opaque_alpha_pixels':int((a==255).sum()),'max_per_channel_error_vs_expected_8bit_alpha':round(e,4),'source_tube_state_delta_srgb_luma':round(float(witness.mean()),2),'through_mesh_tube_state_delta_srgb_luma':round(float(effect.mean()),2),'negative_control_tube_rgb_mae_levels':round(float(np.abs(bad_core).mean()),2)}
Path('qa.json').write_text(json.dumps(q,indent=2)+'\n')
rows=[(states[False,False],'Standby / screen off'),(states[True,False],'Lit / screen off'),(states[False,True],'Standby / screen on'),(states[True,True],'Lit / correct layer order'),(bad,'Rejected / lamp composited in front')]
sheet=Image.new('RGB',(5*240,530),'#1a191b')
dr=ImageDraw.Draw(sheet)
for i,(im,title) in enumerate(rows):
    sheet.paste(im.convert('RGB').resize((240,497),Image.Resampling.LANCZOS),(240*i,27));dr.text((240*i+7,7),title,fill='white')
sheet.save('comparison.jpg',quality=88,optimize=True)
