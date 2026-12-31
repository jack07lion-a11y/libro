"""Ikonka ustiga sariq "1.0" nishoni (chegirma yorlig'iga o'xshab). Asl rasm git'dan olinadi, qayta yurgizsa ustma-ust tushmaydi.
python3 nishon.py <asl rasmlar turgan commit>"""
import io,math,os,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));ASL=sys.argv[1]
def nishon(yol,cx,cy,r):                       # cx,cy,r: rasm kengligiga nisbatan
    raw=subprocess.check_output(['git','show',f'{ASL}:films/borono/{yol}'],cwd=B)
    im=Image.open(io.BytesIO(raw)).convert('RGBA');W=im.width;K=4;R=int(r*W*K);n=R*3
    q=Image.new('RGBA',(n,n));d=ImageDraw.Draw(q);c=n/2
    P=lambda rr,dy=0:[(c+math.cos(i*math.pi/16)*(rr if i%2==0 else rr*.86),c+dy+math.sin(i*math.pi/16)*(rr if i%2==0 else rr*.86)) for i in range(32)]
    d.polygon(P(R*1.1,R*.09),fill=(20,8,16,150));d.polygon(P(R*1.12),fill=(28,16,24,255));d.polygon(P(R),fill=(255,208,26,255))
    d.ellipse([c-R*.74,c-R*.74,c+R*.74,c+R*.74],outline=(255,240,150,255),width=max(2,R//18))
    f=ImageFont.truetype(B+'/apk/font/inter800.ttf',int(R*.86));d.text((c,c),'1.0',font=f,fill=(150,20,24,255),anchor='mm',stroke_width=max(1,R//40),stroke_fill=(150,20,24,255))
    q=q.rotate(14,resample=Image.BICUBIC).resize((n//K,n//K),Image.LANCZOS)
    lay=Image.new('RGBA',im.size);lay.paste(q,(int(cx*W-n/K/2),int(cy*W-n/K/2)),q);out=Image.alpha_composite(im,lay)
    if yol.endswith('jpg'):out.convert('RGB').save(f'{B}/{yol}',quality=92)
    else:out.save(f'{B}/{yol}')
nishon('borono1/web/ikonka.jpg',.77,.21,.155)
nishon('apk/res/drawable-nodpi/ic_old.png',.66,.335,.10)
for m in('mdpi','hdpi','xhdpi','xxhdpi','xxxhdpi'):nishon(f'apk/res/mipmap-{m}/ic.png',.73,.25,.17)
