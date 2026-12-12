from PIL import Image,ImageDraw
import hashlib,json,sys
source=Image.open(sys.argv[1]).convert('RGB')
assert source.size==(1774,887)
# Interior-only trace at native centres. Keep the curved bronze ring and
# its contact shadow in the original plate; do not assert a clean backing.
pts=[(923,137),(959,138),(991,148),(1022,167),(1043,191),(1058,220),(1065,253),(1063,286),(1052,316),(1033,346),(1009,369),(978,383),(944,388),(908,386),(877,377),(849,362),(828,340),(809,314),(798,281),(795,248),(802,218),(817,190),(840,167),(868,151),(897,141)]
a=Image.new('L',source.size);ImageDraw.Draw(a).polygon(pts,fill=255)
assert a.getpixel((930,260))==255 and a.getpixel((922,106))==0 and a.getpixel((770,270))==0 and a.getpixel((1085,270))==0
out=Image.new('RGBA',source.size); layer=source.copy().convert('RGBA');layer.putalpha(a);out.paste(layer,(0,0),a);out.save('central-glass-static.png')
rest=Image.alpha_composite(source.convert('RGBA'),out).convert('RGB')
assert rest.tobytes()==source.tobytes()
box=a.getbbox()
for bg,tag in [('#141e2b','dark'),('#e4ddcf','light')]:
 m=Image.new('RGBA',source.size,bg);m.alpha_composite(out);m.crop((775,110,1085,415)).convert('RGB').save('guide-'+tag+'.jpg',quality=91)
print(json.dumps(dict(size=source.size,bounds_exclusive=box,moved=False,fully_opaque=a.histogram()[255],wholly_clear=a.histogram()[0],source_sha256=hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())))
