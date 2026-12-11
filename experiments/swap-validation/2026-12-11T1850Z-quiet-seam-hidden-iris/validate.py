from PIL import Image
import hashlib,json
import numpy as np
import subprocess

expected={'recess.png':'60360a09ac015d705759146e57d7fcdb03c18115',
          'iris.png':'76539d5002358a89c50a2efca09c59be1d7c7bfe',
          'iris-mask.png':'9198d3f6facd2db4096b20502e7da9df9c195c5b',
          'leaf.png':'da4160cbaff923aa19ae13ba8d6bf2a6fd5e8f24'}
for p,h in expected.items():
    assert subprocess.check_output(['git','hash-object',p],text=True).strip()==h
base=[Image.open(p).convert('RGB') for p in ('recess.png','iris.png')]
leaf=Image.open('leaf.png'); assert leaf.mode=='RGBA' and leaf.size==(1672,941)
leaf=leaf.crop((882,323,1210,712))
assert base[0].size==base[1].size==leaf.size==(328,389)
a=np.asarray(leaf.getchannel('A'))
m=np.asarray(Image.open('iris-mask.png').convert('L'))
def state(i,p):
    b=base[i].convert('RGBA')
    if p: b=Image.alpha_composite(b,leaf)
    return b.convert('RGB')
def changed(x,y):
    return np.any(np.asarray(x)!=np.asarray(y),axis=2)
cases={(i,p):state(i,p) for i in [0,1] for p in [0,1]}
visible=changed(cases[0,0],cases[1,0])
covered=changed(cases[0,1],cases[1,1])
wrong=Image.composite(base[1],cases[0,1],Image.fromarray(m).point(lambda x:255 if x else 0))
negative=changed(wrong,cases[1,1])
assert int(visible.sum())==10175 and not visible[m==0].any()
assert np.all(a[visible]==255) and not covered.any() and negative.any()
assert all(np.array_equal(np.asarray(state(i,p)),np.asarray(cases[i,p])) for i,p in [(1,1),(0,1),(1,0),(0,0),(1,1),(0,0),(0,1)])
size=(164,195)
thumb={k:v.resize(size,Image.Resampling.LANCZOS) for k,v in cases.items()}
assert not changed(thumb[0,1],thumb[1,1]).any()
panel=Image.new('RGB',(656,778))
for i,p in [(0,0),(1,0),(0,1),(1,1)]:panel.paste(cases[i,p],(i*328,p*389))
panel.save('four-states.jpg',quality=91,optimize=True)
x=Image.new('RGB',(328,195));x.paste(thumb[1,0],(0,0));x.paste(wrong.resize(size,Image.Resampling.LANCZOS),(164,0));x.save('small-viewport-and-negative.jpg',quality=91,optimize=True)
d=(np.asarray(cases[1,0]).astype(float)-np.asarray(cases[0,0])).astype(float)
qa={'source_blob':expected,'origin':[882,323],'native_size':[328,389],'preview_size':list(size),
    'visible_iris_changes':int(visible.sum()),'visible_changes_outside_mask':int(visible[m==0].sum()),
    'coverage_over_changed_iris':{'minimum_alpha':int(a[visible].min()),'nonopaque_pixels':int((a[visible]<255).sum())},
    'covered_change_pixels':int(covered.sum()),'preview_covered_change_pixels':int(changed(thumb[0,1],thumb[1,1]).sum()),
    'preview_visible_change_pixels':int(changed(thumb[0,0],thumb[1,0]).sum()),
    'visible_iris_rgb_mae':float(np.abs(d[visible]).mean()),'wrong_order_change_pixels':int(negative.sum()),
    'repeat_states':7,'native_pixel_sha256':{str(k):hashlib.sha256(v.tobytes()).hexdigest() for k,v in cases.items()}}
open('qa.json','w').write(json.dumps(qa,indent=2)+'\n')
print(qa)
