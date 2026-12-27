import json,textwrap
from PIL import Image,ImageDraw,ImageFont
m=json.load(open('story/meta.json'))['S']
F=lambda z,b=0:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),z)
W,H,fw,fh=1500,0,470,836;cw,ch=500,fh+250
for s in range(0,len(m),6):
    g=m[s:s+6];im=Image.new('RGB',(W,ch*2+20),'#15172a');d=ImageDraw.Draw(im)
    for j,q in enumerate(g):
        i=s+j;x=(j%3)*cw+15;y=(j//3)*ch+15
        im.paste(Image.open(f'story/k/{i+1:02d}.png').convert('RGB').resize((fw,fh),Image.LANCZOS),(x,y));yy=y+fh+8
        a,b=q['s'],q['s']+q['d'];d.text((x,yy),f"{i+1}.  {a//60}:{a%60:02d}–{b//60}:{b%60:02d}",font=F(23,1),fill='#ffd23f');yy+=31
        for txt,c,z,wd in((q['cam'],'#8fb6ff',17,46),(q['who']+': '+q['say'],'#ffffff',18,43),('Tovush: '+q['sfx'],'#7df0a8',17,46)):
            for l in textwrap.wrap(txt,wd): d.text((x,yy),l,font=F(z),fill=c);yy+=z+5
    im.save(f'story/storibord_{s//6+1}.jpg',quality=90)
