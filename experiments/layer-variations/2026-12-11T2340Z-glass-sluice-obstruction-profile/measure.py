from PIL import Image, ImageDraw
import json
import numpy as np
from pathlib import Path
x0,y0,w,h=845,105,220,225
# Manually traced apparent material silhouette in each native crop; padded
# collision is not inferred from it. Same open-area analysis for both poses.
poly={
 'extended':[(0,0),(219,0),(219,37),(208,49),(188,52),(170,64),(158,77),(158,88),(168,111),(164,130),(160,144),(154,150),(153,163),(149,173),(79,174),(77,163),(66,159),(64,152),(65,141),(56,113),(43,93),(39,71),(23,62),(12,53),(0,52)],
 'retracted':[(0,0),(219,0),(219,37),(208,49),(188,52),(173,64),(155,81),(154,94),(164,103),(156,113),(152,124),(78,125),(73,118),(71,108),(62,104),(57,94),(38,79),(21,73),(13,63),(0,57)],
}
paths={'extended':'original.png','retracted':'retracted.png'}
result={'canvas':[1774,887],'crop':[x0,y0,w,h],'sweep_x_centres_inclusive':[880,1030],'probe_center_y':264,'profile_note':'Manual conservative art silhouette only. Box footprints are hypothetical native-pixel diagnostics.'}
panels=[]
for state,file in paths.items():
 im=Image.open(file).convert('RGB');assert im.size==(1774,887)
 crop=im.crop((x0,y0,x0+w,y0+h))
 mask=Image.new('L',(w,h),0);ImageDraw.Draw(mask).polygon(poly[state],fill=255)
 m=np.array(mask)>0
 bottom=np.where(m,np.indices(m.shape)[0]+y0,-1).max(axis=0)
 record={'trace_vertices_crop':poly[state],'peak_profile_y':int(bottom.max()),'footprints':{}}
 col=(255,139,87) if state=='extended' else (133,255,202)
 overlay=Image.blend(crop,Image.composite(Image.new('RGB',crop.size,col),crop,mask),.25)
 d=ImageDraw.Draw(overlay)
 d.line([(x,int(y-y0)) for x,y in enumerate(bottom)],fill=col,width=2)
 d.line((880-x0,264-y0,1030-x0,264-y0),fill=(238,234,184),width=1)
 d.rectangle((950-x0-16,264-y0-12,950-x0+15,264-y0+11),outline=(238,234,184))
 for bw,bh in [(16,16),(32,24),(48,32)]:
  heights=[]; blocked=0
  for cx in range(880,1031):
   a=cx-bw//2-x0;b=a+bw; y=264-bh//2-y0
   heights.append(int(bottom[a:b].max())+1+bh//2)
   blocked+=bool(m[y:y+bh,a:b].any())
  record['footprints'][f'{bw}x{bh}']={'minimum_clear_y_full_sweep_from_hopper_only':max(heights),'centres_contact_at_probe_y':blocked,'tested_centres':len(heights)}
 result[state]=record;panels.append(overlay)
preview=Image.new('RGB',(w*2+8,h),(16,17,19))
preview.paste(panels[0],(0,0));preview.paste(panels[1],(w+8,0));preview.save('obstruction-ab.png')
Path('measurements.json').write_text(json.dumps(result,indent=2)+'\n')
for k,v in result.items():
 if isinstance(v,dict): print(k,v['footprints'])
