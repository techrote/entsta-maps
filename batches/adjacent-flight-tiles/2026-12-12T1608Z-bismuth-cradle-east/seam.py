from PIL import Image
import numpy as np,json
A=Image.open('/tmp/bismuth1600/the-bismuth-cradle.png').convert('RGB');B=Image.open('tile.png').convert('RGB')
a=np.array(A);b=np.array(B);H,W=a.shape[:2]
assert A.size==B.size
edge0=a[:,-1];edge1=b[:,0]
def spans(v):
 i=np.diff(np.r_[False,v,False].astype(int));return [[int(x),int(y)] for x,y in zip(np.where(i==1)[0],np.where(i==-1)[0])]
def meas(y0,y1):
 X=edge0[y0:y1].astype(float); Y=edge1[y0:y1].astype(float)
 return dict(contrast_edge_mae=float(abs(X-Y).mean()),hot_rows_disagree=int(((X.max(1)>45)!=(Y.max(1)>45)).sum()))
j=np.hstack([a[:,-48:],b[:,:48]]);clear=spans((j.max(2)<=45).all(1))
hot=spans((edge0.max(1)>45)&(np.arange(H)>360));hot1=spans((edge1.max(1)>45)&(np.arange(H)>360))
out=dict(dims=[W,H],registration_xy=[W,0],clear_rows_common_96px_join=max(clear,key=lambda e:e[1]-e[0]),near_seam_silhouette_top_y=[hot[0][0],hot1[0][0]],upper_spans_parent=spans((edge0.max(1)>70)&(np.arange(H)<135)),upper_spans_tile=spans((edge1.max(1)>70)&(np.arange(H)<135)),upper=meas(0,145),lower=meas(460,H),lane=meas(180,445))
open('qc.json','w').write(json.dumps(out,indent=2)+'\n');print(out)
C=Image.new('RGB',(W*2,H));C.paste(A);C.paste(B,(W,0))
C.crop((W-230,0,W+230,H)).save('native-seam.jpg',quality=94);C.thumbnail((1250,445));C.save('overview.jpg',quality=93)
