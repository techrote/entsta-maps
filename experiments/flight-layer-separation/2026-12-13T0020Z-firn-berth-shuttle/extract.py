from PIL import Image,ImageDraw
import json
s=Image.open('source.png').convert('RGB')
# Native outline, excludes the unattached work light and supporting berth.
path=[(1627,340),(1631,336),(1636,336),(1640,337),(1640,331),(1645,330),(1649,329),(1650,326),(1653,325),(1654,329),(1664,329),(1666,328),(1667,330),(1680,330),(1690,331),(1694,334),(1695,336),(1701,336),(1702,335),(1707,335),(1711,338),(1712,340),(1710,344),(1704,345),(1695,345),(1688,344),(1683,345),(1665,344),(1653,344),(1647,344),(1636,344),(1630,343)]
m=Image.new('L',(s.width*4,s.height*4));ImageDraw.Draw(m).polygon([(4*x,4*y) for x,y in path],fill=255)
m=m.resize(s.size,Image.Resampling.LANCZOS)
out=Image.new('RGBA',s.size);out.paste(s,mask=m.point(lambda x:255 if x else 0));out.putalpha(m);out.save('cutout.png')
h=m.histogram()
print(json.dumps(dict(bbox=m.getbbox(),opaque=h[255],clear=h[0],fractional=sum(h[1:255]),size=s.size,origin=[0,0])))
for color,name in [('#f0f2f3','light'),('#131820','dark')]:
 c=Image.new('RGBA',s.size,color);c.alpha_composite(out);c.crop((1618,317,1724,352)).resize((636,210)).convert('RGB').save(name+'.jpg')

