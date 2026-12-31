// 3 TIL: o'zbek (asl matn), tojik, rus. F(), ora() va yozuv() har matnni shu yerdan o'tkazadi. Sonlar # bilan yoziladi.
const TILLAR={uz:"O'ZBEKCHA",tj:'ТОҶИКӢ',ru:'РУССКИЙ'};
const LUGAT=`
SARKARDA|САРКАРДА|ПОЛКОВОДЕЦ
MERGAN|МЕРГАН|СТРЕЛОК
CHAQQON|ЧОБУК|ЛОВКАЧКА
PAHLAVON|ПАҲЛАВОН|БОГАТЫРЬ
#-TO'LQIN|МАВҶИ #|ВОЛНА #
TO'LQIN QAYTARILDI|МАВҶ ЗАДА ШУД|ВОЛНА ОТБИТА
+# tanga. Himoyani kuchaytir!|+# танга. Мудофиаро қавӣ кун!|+# монет. Усиль оборону!
DO'KON|МАҒОЗА|МАГАЗИН
ZAXIRA|ЗАХИРА|ЗАПАС
ZAXIRA  #|ЗАХИРА  #|ЗАПАС  #
ZAXIRA YEMAYDI|ЗАХИРА НАМЕХӮРАД|БЕЗ РАСХОДА
ZAXIRA TUGADI!|ЗАХИРА ТАМОМ ШУД!|ЗАПАС КОНЧИЛСЯ!
HIMOYACHI|СИПАРДОР|ЩИТОНОСЕЦ
DAVOLASH|ТАБОБАТ|ЛЕЧИТЬ
YORDAMCHI|ЁРИРАСОН|ПОМОЩНИК
USTA|УСТО|МАСТЕР
USTA #|УСТО #|МАСТЕР #
TO'LIQ|ПУРРА|ПОЛНО
TANGA YETMAYDI|ТАНГА НАМЕРАСАД|НЕ ХВАТАЕТ МОНЕТ
DAVOLANDI|ШИФО ЁФТ|ВЫЛЕЧЕН
NAYZA TEZROQ KELADI|НАЙЗА ТЕЗТАР МЕРАСАД|КОПЬЯ ПОДАЮТ БЫСТРЕЕ
USTA TEZROQ YASAYDI|УСТО ТЕЗТАР МЕСОЗАД|МАСТЕР КУЁТ БЫСТРЕЕ
BOSHGA!|БА САР!|В ГОЛОВУ!
KO'ZGA!|БА ЧАШМ!|В ГЛАЗ!
QO'LGA!|БА ДАСТ!|В РУКУ!
OYOQQA!|БА ПОЙ!|В НОГУ!
QORINGA!|БА ШИКАМ!|В ЖИВОТ!
QANOTIGA!|БА БОЛ!|В КРЫЛО!
BOSHGA! -#|БА САР! -#|В ГОЛОВУ! -#
KO'ZGA! -#|БА ЧАШМ! -#|В ГЛАЗ! -#
QO'LGA! -#|БА ДАСТ! -#|В РУКУ! -#
OYOQQA! -#|БА ПОЙ! -#|В НОГУ! -#
QORINGA! -#|БА ШИКАМ! -#|В ЖИВОТ! -#
QANOTIGA! -#|БА БОЛ! -#|В КРЫЛО! -#
TIRNALDI|ХАРОШИД|ЦАРАПИНА
QO'LI UZILDI!|ДАСТАШ КАНДА ШУД!|РУКА ОТРУБЛЕНА!
BOSHI UZILDI!|САРАШ КАНДА ШУД!|ГОЛОВА ДОЛОЙ!
QALQON|СИПАР|ЩИТ
QALQON SINDI!|СИПАР ШИКАСТ!|ЩИТ СЛОМАН!
TEMIR!|ОҲАН!|ЖЕЛЕЗО!
DUBULG'A SINDI!|ХӮД ШИКАСТ!|ШЛЕМ РАЗБИТ!
CHAQIRDI!|ЁРӢ ХОНД!|ПОЗВАЛ ПОДМОГУ!
HAVODA URIB TUSHIRDING! +#|ДАР ҲАВО ЗАДӢ! +#|СБИЛ НА ЛЕТУ! +#
EGARDAN TUSHDI!|АЗ ЗИН АФТОД!|ВЫБИТ ИЗ СЕДЛА!
ZAIF JOY!|ҶОЙИ НОЗУК!|СЛАБОЕ МЕСТО!
OYOG'I UZILDI!|ПОЯШ КАНДА ШУД!|ЛАПА ОТОРВАНА!
YIQILDI!|АФТОД!|УПАЛ!
TIZ CHO'KDI! KO'ZIGA UR|ЗОНУ ЗАД! БА ЧАШМАШ ЗАН|НА КОЛЕНЯХ! БЕЙ В ГЛАЗ
QALIN DEVOR|ДЕВОРИ ҒАФС|ТОЛСТАЯ СТЕНА
DEVOR QULADI!|ДЕВОР ҒАЛТИД!|СТЕНА РУХНУЛА!
TO'RGA TUSHDI!|БА ТӮР АФТОД!|ПОПАЛИСЬ В СЕТЬ!
ZUG'UM QUTURDI|ЗУҒУМ ДЕВОНА ШУД|ЗУГУМ ОЗВЕРЕЛ
ZUG'UM G'AZABDA|ЗУҒУМ ДАР ҒАЗАБ|ЗУГУМ В ЯРОСТИ
Oxirgi kuching bilan ur!|Бо тамоми қувват зан!|Бей изо всех сил!
Yordamchilarini chaqirdi|Ёрдамчиёнашро хонд|Он позвал подручных
QO'LING JAROHATLANDI|ДАСТАТ ЗАХМӢ ШУД|РУКА РАНЕНА
OYOG'ING JAROHATLANDI|ПОЯТ ЗАХМӢ ШУД|НОГА РАНЕНА
BOSHINGDAN YARALANDING|АЗ САР ЗАХМӢ ШУДӢ|РАНЕН В ГОЛОВУ
CHAVANDOZ|САВОРА|ВСАДНИК
CHAVANDOZ!|САВОРА!|ВСАДНИК!
# s|# с|# с
BOSHLIQ|САРДОР|ВОЖАК
YIRTQICH|ДАРРАНДА|ХИЩНИК
QORA QANOT|БОЛИ СИЁҲ|ЧЁРНОЕ КРЫЛО
TEMIRBOSH|ОҲАНСАР|ЖЕЛЕЗНАЯ ГОЛОВА
BOSH SHAMAN|САРШАМАН|ВЕРХОВНЫЙ ШАМАН
ZUG'UM|ЗУҒУМ|ЗУГУМ
Boshi va ko'ziga ur|Ба сар ва чашмаш зан|Бей в голову и глаза
Ko'ziga ur|Ба чашмаш зан|Бей в глаз
Tosh tashlaydi, keyin sho'ng'iydi|Санг мепартояд, баъд ҳамла мекунад|Бросает камни, потом пикирует
Avval dubulg'asini sindir|Аввал хӯдашро шикан|Сначала разбей шлем
Yordamchi chaqiradi, tez o'ldir|Ёрдамчӣ мехонад, зуд куш|Зовёт подмогу, убей быстрее
Vatan uchun!|Барои Ватан!|За Родину!
TETIS SOHILI|СОҲИЛИ ТЕТИС|БЕРЕГ ТЕТИСА
Kemalar qirg'oqqa yetdi|Киштиҳо ба соҳил расиданд|Корабли достигли берега
BALIQCHILAR QISHLOG'I|ДЕҲАИ МОҲИГИРОН|РЫБАЦКАЯ ДЕРЕВНЯ
Sakrovchilar himoyadan oshib tushadi|Ҷаҳандаҳо аз болои мудофиа меҷаҳанд|Прыгуны перескакивают защиту
BUG'DOYZOR|ГАНДУМЗОР|ПШЕНИЧНОЕ ПОЛЕ
Chavandozlar va bochkachilar|Саворон ва бочкакашон|Всадники и бочконосцы
QORA O'RMON|ҶАНГАЛИ СИЁҲ|ЧЁРНЫЙ ЛЕС
Yer ostidan chiqishadi|Аз зери замин мебароянд|Лезут из-под земли
SUYAK VODIYSI|ВОДИИ УСТУХОН|ДОЛИНА КОСТЕЙ
Xo'jayin: Temirbosh|Сардор: Оҳансар|Босс: Железная Голова
BOTQOQ|БОТЛОҚ|БОЛОТО
Shamanlar yurti|Макони шаманҳо|Земля шаманов
QORLI DARA|ДАРАИ БАРФӢ|СНЕЖНОЕ УЩЕЛЬЕ
Sovuq va yirtqichlar|Сармо ва даррандаҳо|Мороз и хищники
VULQON ETAGI|ДОМАНИ ВУЛҚОН|ПОДНОЖИЕ ВУЛКАНА
Olov va portlash|Оташ ва таркиш|Огонь и взрывы
ADLAN DARVOZASI|ДАРВОЗАИ АДЛАН|ВРАТА АДЛАНА
Poytaxt ostonasida, tun|Шаб, дар остонаи пойтахт|Ночь у порога столицы
ZUG'UM QARORGOHI|ҚАРОРГОҲИ ЗУҒУМ|СТАВКА ЗУГУМА
Oxirgi jang|Ҷанги охирин|Последняя битва
Chopqirlar va itlar|Давандаҳо ва сагҳо|Бегуны и псы
ITLAR GALASI|ГАЛАИ САГОН|СТАЯ ПСОВ
Tez va past: oldinroqdan ot|Тезу паст: пештар парто|Быстрые и низкие: бей заранее
KEMA QIRG'OQDA|КИШТӢ ДАР СОҲИЛ|КОРАБЛЬ У БЕРЕГА
Kema yorilib, ichidan yopirilishadi|Киштӣ мекафад ва онҳо мерезанд|Корабль расколется — и они хлынут
DEVOR KELYAPTI|ДЕВОР МЕОЯД|ИДЁТ СТЕНА
Devorni teshib yoki tepasidan ur|Деворро сӯрох кун ё аз боло зан|Пробей стену или бей сверху
Boshi va ko'ziga ur. Fillar yordamga keladi|Ба сару чашм зан. Филҳо ба ёрӣ меоянд|Бей в голову. Слоны идут на помощь
Qishloqni berma|Деҳаро надеҳ|Не отдай деревню
SAKROVCHILAR|ҶАҲАНДАҲО|ПРЫГУНЫ
Havoda urib tushir|Дар ҳаво зада афтон|Сбивай в прыжке
O'RGIMCHAKLAR|ТОРТАНАКҲО|ПАУКИ
Oyog'ini yoki qizil belgisini ur|Ба пой ё нишони сурхаш зан|Бей по лапам или красной метке
HAVO HUJUMI|ҲУҶУМИ ҲАВОӢ|АТАКА С ВОЗДУХА
Qanotiga ursang, darrov yiqiladi|Ба болаш занӣ, дарҳол меафтад|Попади в крыло — рухнет сразу
DENGIZDAN DEV|ДЕВ АЗ БАҲР|ВЕЛИКАН ИЗ МОРЯ
Ko'zi zaif. Oyog'iga urib tiz cho'ktir|Чашмаш нозук. Ба пояш зада зону занон|Глаз — слабое место. Бей по ногам
Hosilni himoya qil|Ҳосилро ҳимоя кун|Защити урожай
BOCHKACHILAR|БОЧКАКАШОН|БОЧКОНОСЦЫ
Uzoqdan ur: yonidagilar ham portlaydi|Аз дур зан: паҳлӯиҳо ҳам метарканд|Бей издали: соседей тоже взорвёт
CHAVANDOZLAR|САВОРОН|ВСАДНИКИ
Avval ulovini, keyin o'zini|Аввал марказашро, баъд худашро|Сначала скакуна, потом всадника
O'RGIMCHAK INI|ЛОНАИ ТОРТАНАК|ПАУЧЬЕ ЛОГОВО
Chavandoz va o'rgimchaklar|Саворон ва тортанакҳо|Всадники и пауки
IKKI BOSHLIQ|ДУ САРДОР|ДВА ВОЖАКА
Bochkadan foydalan. Fillar tayyor|Аз бочка истифода бар. Филҳо омодаанд|Используй бочки. Слоны готовы
Zulmatdan kelishadi|Аз торикӣ меоянд|Идут из тьмы
YER OSTI|ЗЕРИ ЗАМИН|ПОДКОП
Tuproq qimirlasa, tayyor tur|Замин ҷунбад, омода бош|Земля дрожит — будь готов
SHAMAN|ШАМАН|ШАМАН
Avval shamanni o'ldir: u davolaydi|Аввал шаманро куш: ӯ шифо медиҳад|Сначала шамана: он лечит
O'RMON DEVI|ДЕВИ ҶАНГАЛ|ЛЕСНОЙ ВЕЛИКАН
Daraxtdek dev: tizzasiga ur|Деви дарахтқад: ба зонуяш зан|Великан с дерево: бей по коленям
Osmonga ot, tosh tashlaydi|Ба осмон парто, санг мепартояд|Бей вверх, он бросает камни
Issiq va changli|Гарм ва пурчанг|Жара и пыль
QALQONDORLAR|СИПАРДОРОН|ЩИТОНОСЦЫ
Qalqon tepasidan boshiga yoki pastdan oyog'iga ur|Аз болои сипар ба сар ё аз поён ба пой зан|Бей поверх щита или по ногам
QALQON DEVORI|ДЕВОРИ СИПАРҲО|СТЕНА ЩИТОВ
Bochka devorni buzadi|Бочка деворро вайрон мекунад|Бочка ломает стену
OTLIQ QAMAL|МУҲОСИРАИ САВОРОН|КОННАЯ ОСАДА
Manjaniqlar yordam beradi|Манҷаниқҳо ёрӣ медиҳанд|Катапульты помогут
Loyqadan ko'tarilishadi|Аз лой мехезанд|Поднимаются из тины
QANOTLILAR|БОЛДОРОН|КРЫЛАТЫЕ
Osmon qorayadi|Осмон сиёҳ мешавад|Небо темнеет
MAROSIM|МАРОСИМ|ОБРЯД
Ikki shaman bir-birini davolaydi|Ду шаман якдигарро шифо медиҳанд|Два шамана лечат друг друга
BOTQOQ DEVI|ДЕВИ БОТЛОҚ|БОЛОТНЫЙ ВЕЛИКАН
Shaman devni davolaydi: avval shaman|Шаман девро шифо медиҳад: аввал шаман|Шаман лечит великана: сначала его
Yordamchi chaqiradi. Tez o'ldir|Ёрдамчӣ мехонад. Зуд куш|Зовёт подмогу. Убей быстрее
Izlarga qara|Ба пайҳо нигар|Смотри на следы
OQ GALA|ГАЛАИ САФЕД|БЕЛАЯ СТАЯ
Yugurik galasi|Галаи давандаҳо|Стая бегунов
QOR DEVI|ДЕВИ БАРФӢ|СНЕЖНЫЙ ВЕЛИКАН
Sovuqda ham to'xtamaydi|Дар сармо ҳам намеистад|Его не остановит и мороз
MUZ DEVORI|ДЕВОРИ ЯХ|ЛЕДЯНАЯ СТЕНА
OQ YIRTQICHLAR|ДАРРАНДАҲОИ САФЕД|БЕЛЫЕ ХИЩНИКИ
Ikkalasi ham tashlanadi|Ҳарду ҳамла мекунанд|Оба бросаются
Yer issiq|Замин гарм аст|Земля горит
PORTLOVCHILAR|ТАРКАНДАҲО|ПОДРЫВНИКИ
Yaqin kelmasin|Наздик наоянд|Не подпускай близко
OLOV DEVORI|ДЕВОРИ ОТАШ|ОГНЕННАЯ СТЕНА
LAVA DEVLARI|ДЕВҲОИ ГУДОХТА|ЛАВОВЫЕ ВЕЛИКАНЫ
Ikkita dev birdan|Ду дев якбора|Два великана сразу
OLOV BOSHLIQLARI|САРДОРОНИ ОТАШ|ОГНЕННЫЕ ВОЖАКИ
Ikkita boshliq, bir qanotli|Ду сардор, як болдор|Два вожака и крылатый
Darvozani berma|Дарвозаро надеҳ|Удержи ворота
TUNGI QAMAL|МУҲОСИРАИ ШАБОНА|НОЧНАЯ ОСАДА
Fil va manjaniqlar yordamda|Филу манҷаниқ ба ёрӣ|Слоны и катапульты с нами
PISTIRMA|КАМИНГОҲ|ЗАСАДА
Devor tagidan qazishadi|Аз таги девор меканданд|Роют под стеной
UCH DEV|СЕ ДЕВ|ТРИ ВЕЛИКАНА
TEMIRBOSH VA SHAMAN|ОҲАНСАР ВА ШАМАН|ЖЕЛЕЗНАЯ ГОЛОВА И ШАМАН
Shaman uni davolaydi: avval shaman|Шаман ӯро шифо медиҳад: аввал шаман|Шаман лечит его: сначала шаман
Ular sizni kutgan|Онҳо шуморо интизор буданд|Они вас ждали
TEMIR SAF|САФИ ОҲАНИН|ЖЕЛЕЗНЫЙ СТРОЙ
QORA GALA|ГАЛАИ СИЁҲ|ЧЁРНАЯ СТАЯ
UCH BOSHLIQ|СЕ САРДОР|ТРИ ВОЖАКА
Uch marta kuchayadi. Vatan uchun!|Се бор пурзӯр мешавад. Барои Ватан!|Трижды набирает силу. За Родину!
DEV KO'TARILDI|ДЕВ БАРХОСТ|ВЕЛИКАН ПОДНЯЛСЯ
FILLAR KELDI!|ФИЛҲО РАСИДАНД!|СЛОНЫ ПРИШЛИ!
Borono yordamga yetib keldi|Борон ба ёрӣ расид|Борон пришёл на помощь
MANJANIQLAR!|МАНҶАНИҚҲО!|КАТАПУЛЬТЫ!
Ulkan toshlar dushman ustiga|Сангҳои азим бар сари душман|Глыбы на головы врагов
KEMA YORILDI!|КИШТӢ КАФИД!|КОРАБЛЬ РАСКОЛОЛСЯ!
NAYZA|НАЙЗА|КОПЬЁ
Tort va qo'yvor|Каш ва сар деҳ|Натяни и отпусти
Ishonchli uzun nayza. Ketma-ket tortsang, ketma-ket uchadi|Найзаи дарози боэътимод. Пай дар пай кашӣ, пай дар пай мепарад|Надёжное длинное копьё. Тяни раз за разом — летят одно за другим
ZAHARLI NAYZA|НАЙЗАИ ЗАҲРНОК|ЯДОВИТОЕ КОПЬЁ
Uchi zaharlangan: tekkanidan keyin ham jonini oladi|Нӯгаш заҳрнок: баъди расидан ҳам ҷон мегирад|Отравлен: продолжает отнимать жизнь
KAMON|КАМОН|ЛУК
Tortib ushlab tur|Кашида нигоҳ дор|Натяни и держи
Ushlab tursang, o'qlar o'zi ketma-ket ketadi|Нигоҳ дорӣ, тирҳо худ аз паси ҳам мераванд|Держи — стрелы летят очередью
BOLTA|ТАБАР|ТОПОР
Qaytib keladi|Бармегардад|Возвращается
Aylanib borib qaytadi, qo'l va bosh uzadi. Zaxira yemaydi|Давр зада бармегардад, дасту сар мебурад. Захира намехӯрад|Летит по кругу и рубит. Запас не тратит
UCHTA PICHOQ|СЕ КОРД|ТРИ НОЖА
Ketma-ket uchta|Се тои пайиҳам|Три подряд
Bir tortishda uch pichoq ketma-ket. Boshga juda xavfli|Бо як кашидан се корд. Ба сар хеле хатарнок|Три ножа за один замах. Опасны для головы
TO'R|ТӮР|СЕТЬ
To'dani bog'laydi|Тӯдаро мебандад|Опутывает толпу
Tushgan joyidagilar o'ralib, qimirlay olmay qoladi|Ҳар кӣ дар ҷои афтиданаш бошад, мепечад ва намеҷунбад|Все под сетью запутаются и замрут
UCH O'QLI KAMON|КАМОНИ СЕТИРА|ТРОЙНОЙ ЛУК
Uchtasi yelpig'ich bo'lib|Се тир мисли бодбезак|Три стрелы веером
To'daga qarshi: uch o'q birdan|Зидди тӯда: се тир якбора|Против толпы: сразу три стрелы
ARBALET|АРБАЛЕТ|АРБАЛЕТ
Tekis uchadi|Рост мепарад|Летит прямо
Bir qatordagi hammani va qalqonni teshib o'tadi|Тамоми қатор ва сипарро сӯрох мекунад|Пробивает весь ряд вместе со щитами
OLOV KO'ZACHA|КӮЗАИ ОТАШ|ОГНЕННЫЙ КУВШИН
Ko'p tortsang, uzoq tushadi|Сахт кашӣ, дур меафтад|Тяни сильнее — улетит дальше
Portlaydi va yer yonib turadi|Метаркад ва замин месӯзад|Взрывается, и земля горит
TEMIR GARDISH|ЧАРХИ ОҲАНИН|СТАЛЬНОЙ ДИСК
Sakrab yuradi|Ҷаҳида мегардад|Рикошетит
Bir dushmandan ikkinchisiga sakraydi: oltitagacha|Аз як душман ба дигаре меҷаҳад: то шаш|Скачет от врага к врагу: до шести
O'Q YOMG'IRI|БОРОНИ ТИР|ДОЖДЬ СТРЕЛ
Yuqoriga ot|Ба боло парто|Стреляй вверх
Tepada yorilib, o'n to'rtta o'q bo'lib yog'iladi|Дар боло мекафад ва чордаҳ тир меборад|Раскрывается в небе: четырнадцать стрел
ZANJIRLI GURZI|ГУРЗИ ЗАНҶИРДОР|ЦЕПНЫЕ ЯДРА
Aylanib uchadi|Чарх зада мепарад|Летит вращаясь
Ikki temir shar: keng supuradi, oyoqdan yiqitadi|Ду кураи оҳан: васеъ мерӯбад, аз по меафтонад|Два ядра: сметают и валят с ног
POROX BOCHKASI|БОЧКАИ БОРУТ|ПОРОХОВАЯ БОЧКА
Dumalab boradi|Ғелида меравад|Катится
Sakrab dumalaydi, yo'lidagini bosadi, keyin portlaydi|Ҷаҳида меғелад, пахш мекунад, баъд метаркад|Катится, давит всех и взрывается
ZARB BOLG'ASI|БОЛҒАИ ЗАРБ|МОЛОТ ГРОМА
Yer silkinadi|Замин меларзад|Трясёт землю
Urilgan joyda zarb to'lqini atrofdagilarni osmonga otadi|Мавҷи зарба атрофиёнро ба ҳаво мепартояд|Ударная волна подбрасывает всех вокруг
BALLISTA|БАЛЛИСТА|БАЛЛИСТА
Og'ir, lekin dahshatli|Вазнин, вале даҳшатнок|Тяжёлая, но страшная
Yo'g'on o'q: devorni ham, safni ham uchirib yuboradi|Тири ғафс: деворро ҳам, сафро ҳам мепаронад|Огромный болт сносит и стену, и строй
YETTI NAYZALI SANDIQ|САНДУҚИ ҲАФТНАЙЗА|ЛАРЕЦ СЕМИ КОПИЙ
Yettitasi birdan|Ҳафтто якбора|Семь разом
Nayzalar yomg'iri: butun to'daga yog'iladi|Борони найза бар тамоми тӯда|Дождь копий на всю толпу
POROX RAKETA|РАКЕТАИ БОРУТӢ|ПОРОХОВАЯ РАКЕТА
Tezlashib boradi|Суръат мегирад|Разгоняется
Tutun tortib uchadi, tekkan joyida katta portlash|Дуд кашида мепарад, таркиши калон|Летит с дымом и мощно взрывается
BAHODIR NAYZASI|НАЙЗАИ БАҲОДУР|КОПЬЁ ИСПОЛИНА
Hammasini olib ketadi|Ҳамаро бурда мебарад|Уносит всех
Ulkan nayza: yo'lidagilarni ilib, o'zi bilan sudrab ketadi|Найзаи азим: ҳамаро ба худ овехта мекашад|Нанизывает врагов и тащит с собой
ODDIY|ОДДӢ|ОБЫЧНОЕ
NODIR|НОДИР|РЕДКОЕ
KUCHLI|ПУРЗӮР|МОЩНОЕ
AFSONA|АФСОНАВӢ|ЛЕГЕНДАРНОЕ
QUROLLAR|СИЛОҲҲО|ОРУЖИЕ
QAHRAMONLAR|ҚАҲРАМОНОН|ГЕРОИ
KUCHAYTIRISH|ТАҚВИЯТ|УСИЛЕНИЯ
QO'LDA|ДАР ДАСТ|В РУКАХ
QO'LINGDA|ДАР ДАСТАТ|В РУКАХ
✓ OLINGAN|✓ ХАРИДА|✓ КУПЛЕНО
TANLASH|ИНТИХОБ|ВЫБРАТЬ
TANLANGAN|ИНТИХОБШУДА|ВЫБРАН
SOTIB OLISH  #|ХАРИДАН  #|КУПИТЬ  #
KUCHAYTIR  #|ПУРЗӮР КУН  #|УЛУЧШИТЬ  #
KUCH|ҚУВВАТ|СИЛА
TEZLIK|СУРЪАТ|СКОРОСТЬ
ZARBA|ЗАРБА|УРОН
ZARBA  #|ЗАРБА  #|УРОН  #
JON|ҶОН|ЗДОРОВЬЕ
ENG YUQORI DARAJA|ДАРАҶАИ БАЛАНДТАРИН|МАКСИМУМ
‹ ORQAGA|‹ БА ҚАФО|‹ НАЗАД
ORQAGA|БА ҚАФО|НАЗАД
Muvozanatli jangchi: hamma qurolni bir xil yaxshi otadi.|Ҷанговари мутавозин: ҳама силоҳро яксон нағз меандозад.|Уравновешенный боец: хорош с любым оружием.
Ozg'in va chaqqon. Boshga zarbasi ancha kuchli, tez otadi, lekin joni kam.|Лоғар ва чобук. Зарбаи сараш сахт, тез меандозад, вале ҷонаш кам.|Худой и ловкий. Силён в голову, бьёт быстро, но здоровья мало.
Har uchinchi otishda ikkita uchadi. Zaxirasi katta.|Дар ҳар партоби сеюм ду то мепарад. Захираи калон.|Каждый третий бросок — двойной. Большой запас.
Yirik va baquvvat. Zarbasi og'ir, dushmanni uloqtirib yuboradi, lekin sekin.|Танӯманд ва зӯр. Зарбааш вазнин, душманро мепаронад, вале суст.|Крупный и сильный. Тяжёлый удар отбрасывает, но он медлителен.
OTISH KUCHI|ҚУВВАТИ ПАРТОБ|СИЛА БРОСКА
Har daraja: zarba 10% kuchliroq, o'q tezroq va uzoqroq uchadi. Hamma qurolga ta'sir qiladi.|Ҳар дараҷа: зарба 10% пурзӯр, тир тезтар ва дуртар мепарад. Барои ҳама силоҳ.|Каждый уровень: урон +10%, снаряд летит быстрее и дальше. Для всего оружия.
Tugmani bossang, ot choptirib kiradi: kichiklarning boshini uzadi, kattalarni yaralaydi. Kuchaytirsang, tezroq to'ladi.|Тугмаро пахш кунӣ, савора метозад: хурдҳоро сар мебурад, калонҳоро захмӣ мекунад. Пурзӯр кунӣ, тезтар пур мешавад.|Нажми кнопку — влетит всадник: мелких обезглавит, крупных ранит. Улучшишь — заряжается быстрее.
HIMOYACHI ZIRHI|ЗИРЕҲИ СИПАРДОР|БРОНЯ ЩИТОНОСЦЕВ
Ikki qalqonli himoyachining joni ko'payadi.|Ҷони ду сипардор зиёд мешавад.|У двух щитоносцев больше здоровья.
SARKARDA ZIRHI|ЗИРЕҲИ САРКАРДА|БРОНЯ ГЕРОЯ
Sarkardaga zarba kamroq o'tadi.|Зарба ба саркарда камтар мегузарад.|Герой получает меньше урона.
ADLAN|АДЛАН|АДЛАН
Poytaxt: adolat shahri|Пойтахт: шаҳри адолат|Столица: город правды
Urush shu yerda!|Ҷанг дар ҳамин ҷост!|Война идёт здесь!
QORLI TOG'LAR|КӮҲҲОИ БАРФӢ|СНЕЖНЫЕ ГОРЫ
Hozircha tinch|Ҳоло ором|Пока спокойно
BUG'DOY VODIYSI|ВОДИИ ГАНДУМ|ПШЕНИЧНАЯ ДОЛИНА
BOTQOQ YERLAR|ЗАМИНҲОИ БОТЛОҚ|ТОПИ
O'RMON O'LKASI|САРЗАМИНИ ҶАНГАЛ|ЛЕСНОЙ КРАЙ
ISHGOL ETILGAN|ИШҒОЛШУДА|ЗАХВАЧЕНО
Jirkanchlar egallagan|Дар дасти палидҳо|Во власти мерзостей
JIRKANCH QIT'ASI|ҚИТЪАИ ПАЛИДҲО|МАТЕРИК МЕРЗОСТЕЙ
Dushman yurti|Диёри душман|Вражья земля
URUSH! #/# jang yutildi|ҶАНГ! # аз # ғалаба|ВОЙНА! побед: # из #
BORONO XARITASI|ХАРИТАИ БОРОН|КАРТА БОРОНА
YORDAM|ЁРӢ|ПОМОЩЬ
Urush ketayotgan o'lkani bos|Сарзамини ҷангро пахш кун|Нажми на край, где идёт война
TETIS SOHILI: # JANG|СОҲИЛИ ТЕТИС: # ҶАНГ|БЕРЕГ ТЕТИСА: # БИТВ
XO'JAYIN|САРДОР|БОСС
Yopiq|Баста|Закрыто
Yulduz: sarkarda qancha kam yaralansa, shuncha ko'p.|Ситора: саркарда ҳар қадар кам захмӣ шавад, ҳамон қадар бисёр.|Звёзды: чем меньше ран у героя, тем их больше.
Avval oldingi jangni yut.|Аввал ҷанги пештараро бур.|Сначала выиграй предыдущую битву.
Adlan: poytaxt. Urush hali darvozaga yetmagan.|Адлан: пойтахт. Ҷанг ҳанӯз ба дарвоза нарасидааст.|Адлан: столица. Война ещё не у ворот.
Qorli tog'lar: hozircha tinch.|Кӯҳҳои барфӣ: ҳоло ором.|Снежные горы: пока спокойно.
Bug'doy vodiysi: hozircha tinch.|Водии гандум: ҳоло ором.|Пшеничная долина: пока спокойно.
Botqoq yerlar: hozircha tinch.|Ботлоқзор: ҳоло ором.|Топи: пока спокойно.
O'rmon o'lkasi: hozircha tinch.|Ҷангал: ҳоло ором.|Лесной край: пока спокойно.
Bu yerni jirkanchlar egallagan. Avval Tetis sohilini himoya qil.|Ин ҷо дар дасти палидҳост. Аввал соҳили Тетисро ҳимоя кун.|Эти земли захвачены. Сначала отстои берег Тетиса.
Jirkanchlar qit'asi: hali vaqti kelmagan.|Қитъаи палидҳо: ҳанӯз вақташ нарасидааст.|Материк мерзостей: ещё не время.
#-UROVEN|ЗИНАИ #|УРОВЕНЬ #
PAUZA|ТАВАҚҚУФ|ПАУЗА
DAVOM ETISH|ДАВОМ ДОДАН|ПРОДОЛЖИТЬ
BOSHIDAN|АЗ АВВАЛ|ЗАНОВО
XARITA|ХАРИТА|КАРТА
XARITAGA|БА ХАРИТА|НА КАРТУ
G'ALABA!|ҒАЛАБА!|ПОБЕДА!
SARKARDA YIQILDI|САРКАРДА АФТОД|ГЕРОЙ ПАЛ
1-bob tugadi. Borono tirik!|Боби 1 тамом. Борон зинда аст!|Глава 1 пройдена. Борон жив!
+# tanga. Yangi uroven ochildi!|+# танга. Зинаи нав кушода шуд!|+# монет. Открыт новый уровень!
O'ldirildi|Кушта шуд|Убито
Boshga|Ба сар|В голову
Aniqlik|Дақиқӣ|Меткость
KEYINGI UROVEN|ЗИНАИ НАВБАТӢ|СЛЕДУЮЩИЙ УРОВЕНЬ
SHU TO'LQINDAN|АЗ ҲАМИН МАВҶ|С ЭТОЙ ВОЛНЫ
Barmoqni ORQAGA tort va qo'yvor: nayza oldinga uchadi|Ангуштро БА ҚАФО каш ва сар деҳ: найза ба пеш мепарад|Потяни палец НАЗАД и отпусти: копьё полетит вперёд
Kemadan tosh|Санг аз киштӣ|Камни с кораблей
Kemalar tosh otadi: havoda urib tushir|Киштиҳо санг мепартоянд: дар ҳаво зан|Корабли мечут камни: сбивай на лету
Dengiz to'lqini|Мавҷи баҳр|Морская волна
To'lqin kelib dushmanni orqaga suradi|Мавҷ омада душманро ақиб мезанад|Волна отбрасывает врагов
Kuchli shamol|Боди сахт|Сильный ветер
Shamol nayzani buradi: mo'ljalni to'g'rila|Бод найзаро мегардонад: нишонро рост кун|Ветер сносит копьё: целься точнее
Qorong'i o'rmon|Ҷангали торик|Тёмный лес
Faqat mash'ala yorug'ida ko'rasan|Танҳо дар нури машъал мебинӣ|Видно лишь у факелов
Qum bo'roni|Тӯфони рег|Песчаная буря
Bo'ronda dushman tezlashadi|Дар тӯфон душман тезтар мешавад|В бурю враги быстрее
Botqoq gazi|Гази ботлоқ|Болотный газ
Gaz pufagini ur: atrofidagilar portlaydi|Ҳубоби газро зан: атрофиён метарканд|Пробей пузырь газа — рванёт
Qor ko'chkisi|Тармаи барф|Снежная лавина
Ulkan qor sharini parchala, bo'lmasa bosib ketadi|Гулӯлаи барфро пора кун, вагарна пахш мекунад|Разбей снежный ком, иначе раздавит
Vulqon bombalari|Бомбаҳои вулқон|Вулканические бомбы
Osmondan olov toshlar: hammaga tegadi|Аз осмон сангҳои оташ: ба ҳама мерасад|Огненные камни бьют по всем
Devor kamonchilari|Камонварони девор|Лучники стены
Adlan kamonchilari vaqti-vaqti bilan yordam beradi|Камонварони Адлан гоҳ-гоҳ ёрӣ медиҳанд|Лучники Адлана помогают залпами
Zug'um la'nati|Нафрини Зуғум|Проклятие Зугума
Zulmat, shamol va olov birdan|Торикӣ, бод ва оташ якбора|Тьма, ветер и огонь разом
KEMADAN TOSH|САНГ АЗ КИШТӢ|КАМНИ С КОРАБЛЕЙ
TO'LQIN!|МАВҶ!|ВОЛНА!
SHAMOL ORQADAN  >>>|БОД АЗ ҚАФО  >>>|ВЕТЕР В СПИНУ  >>>
<<<  SHAMOL QARSHIDAN|<<<  БОД АЗ РӮ БА РӮ|<<<  ВЕТЕР В ЛИЦО
QUM BO'RONI!|ТӮФОНИ РЕГ!|ПЕСЧАНАЯ БУРЯ!
KO'CHKI! SHARNI UR|ТАРМА! ГУЛӮЛАРО ЗАН|ЛАВИНА! БЕЙ ПО КОМУ
KAMONCHILAR!|КАМОНВАРОН!|ЛУЧНИКИ!
PARCHALANDI! +#|ПОРА ШУД! +#|РАЗБИТ! +#
O'YINNI KIMLAR YARATDI|БОЗИРО КӢҲО СОХТАНД|КТО СОЗДАЛ ИГРУ
QANDAY O'YNALADI|ЧӢ ТАВР БОЗӢ МЕКУНАНД|КАК ИГРАТЬ
g'oya, syujet, dunyo, o'yin qoidalari, rejissura, tasdiq|ғоя, сюжет, ҷаҳон, қоидаҳо, коргардонӣ, тасдиқ|идея, сюжет, мир, правила, режиссура
chizmalar, animatsiya, dastur kodi, sinov|расмҳо, аниматсия, барномасозӣ, санҷиш|рисунки, анимация, код, проверка
qahramonlar ovozi, musiqa va ayrim tovushlar|овози қаҳрамонон, мусиқӣ ва садоҳо|голоса, музыка и звуки
o'yin studiyasi|студияи бозӣ|игровая студия
Otish|Партоб|Бросок
barmoqni orqaga tort va qo'yvor: nayza oldinga uchadi|ангуштро ба қафо кашида сар деҳ: найза ба пеш мепарад|потяни палец назад и отпусти — копьё летит вперёд
Zaif joy|Ҷойи нозук|Слабое место
ko'z va bosh: eng kuchli zarba|чашм ва сар: зарбаи сахттарин|глаза и голова: самый сильный удар
O'rgimchak|Тортанак|Паук
oyoqlarini yoki qizil belgisini ur|ба поҳо ё нишони сурхаш зан|бей по лапам или красной метке
Dev|Дев|Великан
oyog'iga urib tiz cho'ktir, keyin ko'ziga ur|ба пояш зада зону занон, баъд ба чашм зан|бей по ногам, поставь на колени, затем в глаз
Devor|Девор|Стена
boshlariga tepadan ot yoki portlat|аз боло ба сарҳо парто ё тарконда сароз кун|кидай сверху по головам или взрывай
Chavandoz|Савора|Всадник
do'kondan olinadi, to'lganda tugmasini bos|аз мағоза харида мешавад, пур шавад тугмаро пахш кун|покупается в магазине, жми, когда зарядится
Do'kon|Мағоза|Магазин
Yordam|Ёрӣ|Помощь
himoyachi, yordamchi va usta: pastdagi tugmalar|сипардор, ёрирасон ва усто: тугмаҳои поён|щитоносец, помощник и мастер: кнопки внизу
ekran 10 marta bosilsa: o'tkazish|экранро 10 бор пахш кунӣ: гузаронидан|10 касаний по экрану: пропустить
O'tkazish ›|Гузаронидан ›|Пропустить ›
Davom etish uchun bosing|Барои давом пахш кунед|Нажмите, чтобы продолжить
Internet sust. Qaytadan bos.|Интернет суст. Боз пахш кун.|Слабый интернет. Нажми ещё раз.
`;
const DIC={},DICL={};for(const q of LUGAT.trim().split('\n')){const[u,t,r]=q.split('|');DIC[u]={tj:t,ru:r};DICL[u.toLowerCase()]=DIC[u]}
const TRC=new Map(),TRMISS=new Set();
function tr(s){const L=typeof SV!=='undefined'&&SV.lang;if(!L||L==='uz'||typeof s!=='string')return s;const key=L+s;let v=TRC.get(key);if(v!==undefined)return v;
  const one=s=>{if(DIC[s])return DIC[s][L];const l=DICL[s.toLowerCase()];if(l)return s===s.toUpperCase()?l[L].toUpperCase():l[L];
    const n=[];const k=s.replace(/\d+/g,m=>(n.push(m),'#'));if(n.length){const e=DIC[k]||DICL[k.toLowerCase()];if(e){let i=0;return e[L].replace(/#/g,()=>n[i++])}}return null};
  v=one(s);
  if(v===null){let m;if(m=s.match(/^(\d+)\. (.+)$/))v=m[1]+'. '+tr(m[2]);else if(m=s.match(/^(.+), (\d+)-to'lqin$/))v=tr(m[1])+', '+tr(m[2]+"-TO'LQIN").toLowerCase();else{v=s;if(/[a-z]{3}/i.test(s)&&!/^(Jasurbek|Claude|ElevenLabs|Z Projects|Borono|BORONO)/.test(s))TRMISS.add(s)}}
  if(TRC.size>900)TRC.clear();TRC.set(key,v);return v}
