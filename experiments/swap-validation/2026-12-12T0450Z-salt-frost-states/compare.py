from PIL import Image, ImageOps
import numpy as np
from pathlib import Path

def build(plate, patch, long_arc, short_arc, out):
    parent = Image.open(plate).convert('RGBA')
    assert parent.size == (1774,887)
    x,y,w,h = 916,425,834,249
    src = parent.crop((x,y,x+w,y+h))
    a,b,c = [Image.open(f) for f in (patch,long_arc,short_arc)]
    assert all(im.mode=='RGBA' and im.size==(w,h) for im in (a,b,c))
    states = [Image.alpha_composite(src,a)]
    states += [Image.alpha_composite(states[0],d) for d in (b,c)]
    raw = lambda im: np.asarray(im)
    support = np.any(np.stack([raw(d)[:,:,3]>0 for d in (a,b,c)]),axis=0)
    print('union', int(np.sum(support)), 'zero-alpha', [int(np.sum(raw(d)[:,:,3]==0)) for d in (a,b,c)])
    print('overhang outside backing', [int(np.sum((raw(d)[:,:,3]>=16)&(raw(a)[:,:,3]==0))) for d in (b,c)])
    print('changes',[int(np.sum(np.any(raw(s)!=raw(src),axis=2))) for s in states])
    for s in states:
        assert not np.any(raw(s)[~support]!=raw(src)[~support])
    assert np.array_equal(raw(states[1])[:,:220],raw(states[2])[:,:220])
    print('native outside margin', min(x,y,parent.width-x-w,parent.height-y-h))
    full = []
    for s in states:
        target = parent.copy()
        target.paste(s,(x,y))
        full.append(target.convert('RGB').resize((710,355),Image.Resampling.LANCZOS))
    sheet=Image.new('RGB',(834,3*(355+249)),'#171923')
    for i,(f,s) in enumerate(zip(full,states)):
        sheet.paste(f,(62,i*604)); sheet.paste(s.convert('RGB'),(0,i*604+355))
    sheet.save(out,quality=91,subsampling=0)

if __name__=='__main__':
    import sys
    build(*sys.argv[1:])
