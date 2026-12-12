from PIL import Image
import numpy as np
def open_rgba(s): return Image.open(s+'.png').convert('RGBA')
def ar(x): return np.array(x)
def support(im, origin):
    x,y=origin; a=ar(im)[:,:,3]; h,w=a.shape
    m=np.zeros((887,1774),bool);m[y:y+h,x:x+w]=a>0
    return m
def with_layer(bg, layer, at):
    i=bg.copy();i.alpha_composite(layer,at);return i
def values(img,mask): return int(((ar(img)[:,:,:3].max(axis=2)>75)&mask).sum())
plate,backing,long,short,contact=[open_rgba(s) for s in ('plate','backing','long','short','contact')]
o=(916,425); c=(1386,463)
old=with_layer(plate,backing,o)
base=with_layer(old,contact,c)
M=support(contact,c); U=support(backing,o)|M|support(long,o)|support(short,o)
states=[base,with_layer(base,long,o),with_layer(base,short,o)]
for name,im,prev in zip(('off','long','short'),states,(old,with_layer(old,long,o),with_layer(old,short,o))):
    d=np.any(ar(im)!=ar(plate),axis=2)
    local=np.any(ar(im)!=ar(prev),axis=2)
    print(name,'full_diff',int(d.sum()),'outside_union',int((d&~U).sum()),'change_from_old',int(local.sum()),'outside_contact',int((local&~M).sum()),'bright_in_contact',values(prev,M),values(im,M))
    assert not (d&~U).any() and not (local&~M).any()
for n,im in [('backing',backing),('long',long),('short',short),('contact',contact)]:
    a=ar(im)[:,:,3];print(n,'bbox alpha1',im.getchannel('A').getbbox(),'zero',int((a==0).sum()),'partial',int(((a>0)&(a<255)).sum()))
print('left 220 exact',np.array_equal(ar(long)[:,:220],ar(short)[:,:220]))
# Whole plate and native crop, plus the right contact at 2x.
sheet=Image.new('RGB',(1230,3*350),'#151419')
for row,im in enumerate(states):
    g=im.convert('RGB');g.thumbnail((800,350)); y=row*350
    sheet.paste(g,(0,y+10))
    sheet.paste(im.crop((1338,450,1768,665)).convert('RGB'),(800,y))
    k=im.crop((1378,460,1552,522)).convert('RGB').resize((348,124),Image.Resampling.NEAREST)
    sheet.paste(k,(800,y+217))
sheet.save('comparison.jpg',quality=92)
