import os,sys,zipfile
B=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1] if len(sys.argv)>1 else '/tmp'
D=['2d-animatsiya-ikkinchi-versiya','2d-animatsiya-3-versiya']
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
