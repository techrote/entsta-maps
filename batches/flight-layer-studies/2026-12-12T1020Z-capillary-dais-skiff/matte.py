from PIL import Image,ImageDraw
import numpy as np,json
src=Image.open('source.png').convert('RGB'); w,h=src.size
# Native drawing coordinates are resolved from the 4x QC crop at origin (0,218).
outline=[(313,275),(341,269),(338,251),(361,251),(387,263),(410,261),(398,249),(409,244),(430,256),(450,260),(487,260),(492,271),(524,275),(552,284),(576,292),(558,301),(535,306),(515,309),(515,318),(497,319),(491,315),(463,320),(444,337),(431,344),(415,342),(414,332),(407,329),(377,331),(349,334),(332,330),(319,320),(311,312)]
a=Image.new('L',(w*4,h*4));ImageDraw.Draw(a).polygon([(x,y+218*4) for x,y in outline],fill=255)
a=a.resize(src.size,Image.Resampling.BOX); before=np.array(src); alpha=np.array(a); crop=a.getbbox(); cut=Image.fromarray(np.dstack((np.where((alpha>0)[:, :, None],before,0),alpha)));cut.save('dais-service-skiff.png')
out=np.array(cut)
assert np.array_equal(out[alpha>0,:3],before[alpha>0])
bg=Image.new('RGBA',src.size,(22,24,32,255));bg.alpha_composite(cut); bg.crop((65,270,154,314)).resize((712,352),Image.Resampling.NEAREST).save('skiff-detail.png')
light=Image.new('RGBA',src.size,(216,214,202,255));light.alpha_composite(cut);light.crop((65,270,154,314)).resize((712,352),Image.Resampling.NEAREST).save('light.png')
print(json.dumps(dict(source_size=[w,h],crop=crop,transparent=int((alpha==0).sum()),solid=int((alpha==255).sum()),partial=int(((alpha>0)&(alpha<255)).sum()),registration_xy=[0,0],nose_xy=[143,291]),indent=2))
