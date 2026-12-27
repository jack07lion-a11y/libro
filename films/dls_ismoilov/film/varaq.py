# python3 film/varaq.py chiqish.jpg ustun kadr...  : kadrlardan varaq
import sys;from PIL import Image,ImageDraw
o,c=sys.argv[1],int(sys.argv[2]);F=sys.argv[3:];w=int(1960/c);h=w*16//9
W=Image.new('RGB',(w*c,h*-(-len(F)//c)))
for i,f in enumerate(F):
    im=Image.open(f'/tmp/kadr/{int(f):05d}.jpg').resize((w,h));ImageDraw.Draw(im).text((5,5),f,fill='red');W.paste(im,(i%c*w,i//c*h))
W.save(o,quality=88)
