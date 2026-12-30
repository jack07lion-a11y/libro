---
name: elevenlabs-kredit
description: MAJBURIY. ElevenLabs konnektori bilan kredit sarflanadigan HAR QANDAY ishdan oldin ishlat (ovoz, musiqa, effekt, rasm, video, transkripsiya) - har qanday video yoki loyiha, Claude Code ham, oddiy chat ham, egasi aytmasa ham. Kimning krediti (Jasurbek yoki Jumanazar) ikki marta so'raladi va sarf Google Drive'ga yoziladi.
---

# ElevenLabs kredit qoidasi

Bitta ElevenLabs hisobidan ikki kishi foydalanadi: **Jasurbek** va **Jumanazar**. Kim yozayotganini o'zing bilmaysan, shuning uchun taxmin qilma: akkaunt nomi yoki emaildan ham xulosa chiqarma.

## 1. Birinchi generatsiyadan OLDIN (har yangi video/loyihada)
`AskUserQuestion` ni bitta chaqiruvda ikkita savol bilan chaqir (ekranda test kabi ikkita slayd bo'ladi):
1. header "Kredit 1/2": "Bu ish kimning kreditiga yozilsin?" - variantlar: `Jasurbek`, `Jumanazar`.
2. header "Tasdiqlash 2/2": "Tasdiqlang: kredit kimniki?" - variantlar: `Jasurbek`, `Jumanazar`.

- Ikkala javob bir xil bo'lsa, davom et.
- Har xil bo'lsa (qo'l tegib ketgan), yana bitta savol ber: "Javoblar har xil chiqdi. Aniq kimniki?" va shu javobni ol.
- Javob bo'lmasa yoki yopib yuborilsa, ElevenLabs'da hech narsa yaratma.
- Bunday savol oynasi yo'q joyda savolni matnda yoz, javobni kut; keyin yana bir marta tasdiqlat.
- Bitta loyiha ichida qayta so'rama. Yangi video boshlansa, qaytadan so'ra.
- Taxminiy narxni ham ayt.

## 2. Sarfni sanash
- Ish boshida `account_get_usage` qil va `character_count` ni yozib ol.
- Har generatsiya natijasidagi `price.credits` larni qo'shib bor (eng aniq son). Narx chiqmasa, oxirgi va boshidagi `character_count` farqini ol va "taxminan" deb yoz (hisob umumiy, boshqasi ham ishlatayotgan bo'lishi mumkin).

## 3. Video tayyor bo'lgach - so'ramasdan yozib qo'y
Google Drive papkasi **"ElevenLabs kreditlari"** (ID `1ldQipwn7YTTAibNfqyCrgX2iYxwitLIv`):
- Jasurbek hujjati: `1rd_RTNqgV7mcER9wlpmharx0nkbpzF_5NrLVtMR_-Q8`
- Jumanazar hujjati: `1_JiRiNPOkftTaX0ScygkSlKm0zTV4H0jYX6DX9M_jTI`

1. Tanlangan odamning "Joriy oy" jadvaliga qator qo'sh: Sana | Video nomi | Tafsilot (ovoz/musiqa/effekt soni va krediti) | Kredit. (Google Docs: `read_doc` bilan indekslarni ol, `insertTableRow`, keyin yana `read_doc` va `insertText`.)
2. O'sha hujjatdagi "... joriy oy jami" sonini yangila.
3. IKKALA hujjat tepasidagi "Umumiy hisob" va "Shundan" qatorlarini `account_get_usage` bo'yicha yangila (egasi aniqlanmagan = umumiy - Jasurbek - Jumanazar).
4. Oy almashgan bo'lsa (hisob nolga tushgan), eski "Joriy oy" ni oldingi oy deb qoldirib, yangi jadval och.
5. Egasiga bir qatorda ayt: kimga, qancha yozildi, qancha qoldi.

Ish yarmida to'xtasa ham, sarflangan kreditni yozib qo'y. ElevenLabs ishlatilmagan bo'lsa, hech narsa so'rama va yozma.
