from PIL import Image, ImageDraw
import numpy as np,json,sys
from scipy.ndimage import distance_transform_edt
im=Image.open(sys.argv[1]).convert('RGB')
# 3x inspection lattice of the native crop at (224,758).
pts=[
[(371,106),(384,101),(424,81),(439,57),(465,52),(478,60),(481,73),(509,75),(519,63),(572,48),(605,48),(626,64),(648,65),(663,55),(697,50),(732,49),(737,59),(749,66),(763,65),(777,86),(796,112),(783,123),(772,132),(763,141),(777,154),(796,166),(792,183),(782,195),(774,200),(770,213),(748,210),(726,214),(690,211),(661,207),(638,211),(618,203),(596,201),(583,192),(569,193),(557,187),(537,183),(507,179),(488,176),(467,169),(439,162),(416,158),(393,151),(384,131)],
[(782,56),(797,57),(814,56),(835,56),(853,62),(870,56),(886,65),(898,84),(912,116),(901,126),(891,131),(878,122),(860,111),(846,105),(831,92),(815,87),(805,75),(793,73)],
[(816,152),(829,160),(842,180),(853,207),(837,210),(819,221),(796,223),(778,216),(786,197),(798,183),(807,167)]]
origin=(340,771); end=(530,836)
w,h=end[0]-origin[0],end[1]-origin[1]
q=Image.new('L',(w*3,h*3));d=ImageDraw.Draw(q)
for v in pts:d.polygon([(x+3*(224-origin[0]),y+3*(758-origin[1])) for x,y in v],fill=255)
alp=np.asarray(q.resize((w,h),Image.Resampling.BOX))
rgb=np.asarray(im.crop((*origin,*end)))
a=np.zeros((h,w,4),dtype='uint8')
a[:,:,:3]=np.where(alp[:,:,None]>0,rgb,0);a[:,:,3]=alp
out=Image.fromarray(a);out.save('reed-foil-trio.png')
def fill(col):
 c=Image.new('RGBA',out.size,col);c.alpha_composite(out);return c
vis=Image.new('RGB',(w*4,h*6))
for j,(a0,a1) in enumerate([(Image.fromarray(rgb),out),(fill((24,29,42)),fill((238,230,219))),(Image.fromarray(alp),Image.fromarray(rgb))]):
 for i,v in enumerate((a0,a1)):vis.paste(v.convert('RGB').resize((w*2,h*2),Image.Resampling.NEAREST),(i*w*2,j*h*2))
vis.save('native-proof.png')
zero=int((alp==0).sum());f=int(((alp>0)&(alp<255)).sum());o=int((alp==255).sum())
assert np.array_equal(a[alp>0,:3],rgb[alp>0]) and not np.any(alp[0]) and not np.any(alp[-1]) and not np.any(alp[:,0]) and not np.any(alp[:,-1])
z={'origin':origin,'extent':end,'size':[w,h],'fully_transparent':zero,'coverage_edges':f,'fully_opaque':o,'intersection_with_primary_flight_y100_460':0,'crop_support_bbox':out.getbbox(),'source_rgb_byte_exact_on_support':True,'alpha_counts_percent_target_areas':[int((alp>0).sum())]}
open('qc.json','w').write(json.dumps(z,indent=2)+'\n');print(z)
