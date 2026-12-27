import os,re,json,glob,shutil,zipfile,cv2,subprocess,sys
B='/home/user/libro/skills'; S='/tmp'
D={'2d-animatsiya-ikkinchi-versiya':"2D animatsiya ikkinchi versiya: Jasurbek's how-it-works Reels, AK-47 and Colt style, colour-coded ink cutaways and name tags. Use when he says 2D animatsiya 2 or ikkinchi versiya.",
'2d-animatsiya-3-versiya':"2D animatsiya 3-versiya: Jasurbek's detailed how-it-works Reels, T-72 tank style, perspective ink drawing and flying camera. Use when he says 2D animatsiya 3 or 3-versiya."}
for n,d in D.items():
    assert len(d)<=200,len(d); K=f'{B}/{n}/skills/{n}'
    p=K+'/SKILL.md'; s=open(p).read(); s=re.sub(r'^description: .*$',lambda m:'description: '+json.dumps(d),s,count=1,flags=re.M); open(p,'w').write(s)
    p=f'{B}/{n}/.claude-plugin/plugin.json'; j=json.load(open(p)); j['description']=d; json.dump(j,open(p,'w'),indent=1,ensure_ascii=False)
    for f in glob.glob(K+'/references/*.jpg'): cv2.imwrite(f,cv2.imread(f),[1,62])
    for f in glob.glob(K+'/kit/films/ak47/fonts/*.ttf'):
        subprocess.run([sys.executable,'-m','fontTools.subset',f,'--unicodes=U+0020-024F,U+0300-036F,U+0400-052F,U+2000-206F,U+20AC,U+2116,U+2122,U+2190-2199,U+2212,U+00D7','--layout-features=*','--output-file='+f+'.t'],check=True); os.replace(f+'.t',f)
md='''# Buyruq: shu ikki skillni akkauntimga saqla

Salom, Claude. Men bu zip faylni o'zim yubordim. Ichida ikkita tayyor skill bor. Ularni mening akkauntimga ikkita alohida skill qilib saqla.

| Papka | Nomi |
|---|---|
| `2d-animatsiya-ikkinchi-versiya/` | 2D animatsiya ikkinchi versiya (AK-47 va Kolt uslubi) |
| `2d-animatsiya-3-versiya/` | 2D animatsiya 3-versiya (tank uslubi) |

## Nima qilish kerak
1. Zipni och. Har papka bitta to'liq skill: `SKILL.md`, `references/`, `kit/`.
2. Hech narsani o'zgartirma, qisqartirma, qayta yozma. Hamma fayl skill ichida qolsin.
3. Akkauntga skill saqlaydigan vositang bo'lsa, ikkalasini o'sha bilan saqla.
4. Bunday vosita bo'lmasa, har papkani alohida arxivla: `2d-animatsiya-ikkinchi-versiya.skill` va `2d-animatsiya-3-versiya.skill`. Bu oddiy zip, ichida eng yuqorida skill papkasi, uning ichida `SKILL.md` turadi. Ikkala faylni chatda menga ber, men saqlash tugmasini bosaman.
5. Bor skillarimga ("2D animatsiya", "kulgili 2D" va boshqalar) tegma.
6. Oxirida qisqa ayt: qaysi biri saqlandi, qaysi biriga tugma bosishim kerak. Saqlanmagan bo'lsa, saqlandi dema.
'''
def add(z,n):
    K=f'{B}/{n}/skills/{n}'
    for r,ds,fs in os.walk(K):
        ds.sort()
        for f in sorted(fs): z.write(os.path.join(r,f),n+'/'+os.path.relpath(os.path.join(r,f),K))
o=S+'/2D-animatsiya-2-va-3-skillar.zip'
with zipfile.ZipFile(o,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    z.writestr('BUYRUQ.md',md)
    for n in D: add(z,n)
print(os.path.getsize(o)/1e6,len(zipfile.ZipFile(o).namelist()))
