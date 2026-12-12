from PIL import Image, ImageDraw
I=Image.open('parent.png')
im=I.crop((1440,565,1774,850)).resize((668,570))
out=Image.new('RGB',(940,570),'#181820');out.paste(im,(0,0));d=ImageDraw.Draw(out)
pts=[('A',(48,190),'Left bearing'),('B',(139,189),'Right bearing'),('C',(79,63),'Chain/sheave mount'),('D',(135,58),'Upper gusset joint'),('E',(87,231),'Mounting foot'),('F',(266,137),'Truss continuation')]
for i,(k,(x,y),name) in enumerate(pts):
 x*=2;y*=2
 d.ellipse((x-8,y-8,x+8,y+8),outline='#73fbe0',width=2)
 d.text((x+10,y-10),k,fill='#e6fff9',stroke_width=2,stroke_fill='#141821')
 d.text((692,36+i*32),f'{k}  {name}  ({1440+x//2},{565+y//2})',fill='#e6fff9')
d.line((96,380,278,378),fill='#79daca',width=2)
out.save('anchors.jpg',quality=93)
