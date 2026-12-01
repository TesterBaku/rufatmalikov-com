# Python Kursu, 04 Kolleksiyalar, Dərs 16

Lesson page: https://rufatmalikov.com/az/python/04-collections/dictionaries/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 2:39 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Lüğətlər (dict)

**AZ:** Salam! Bu, Kolleksiyalar modulunun son dərsidir. Bu gün lüğətlərlə tanış olacaqsan: açar və dəyər cütlüklərini saxlayan kolleksiya.

Say: Salam! Bu, Kolleksiyalar modulunun son dərsidir. Bu gün lüğətlərlə tanış olacaqsan: açar və dəyər cütlüklərini saxlayan kolleksiya.

RU: Привет! Это последний урок модуля «Коллекции». Сегодня познакомишься со словарями: коллекцией, которая хранит пары «ключ — значение».

EN: Hi! This is the last lesson of the Collections module. Today you'll meet dictionaries: a collection that keeps key-value pairs.

## s02  (~0:10)
Screen: Bullet list: Telefon kitabçası kimi

**AZ:** Telefon kitabçasında nömrəni sıra nömrəsi ilə yox, adla axtarırsan. Python-da bunun üçün lüğət var: hər açara bir dəyər uyğun gəlir.

Say: Telefon kitabçasında, nömrəni sıra nömrəsi ilə yox, adla axtarırsan. Paytanda bunun üçün lüğət var: hər açara, bir dəyər uyğun gəlir.

RU: В телефонной книге номер ищут не по порядковому номеру, а по имени. В Python для этого есть словарь: каждому ключу соответствует одно значение.

EN: In a phone book you look up a number by name, not by its position. Python has the dictionary for this: each key matches one value.

## s03  (~0:21)
Screen: Table: Siyahı və lüğət

**AZ:** Siyahı kvadrat mötərizə ilə yazılır və elementə indekslə müraciət edirsən. Lüğət isə fiqurlu mötərizə ilə yazılır və dəyərə açarla müraciət edirsən.

Say: Siyahı, kvadrat mötərizə ilə yazılır, və elementə indekslə müraciət edirsən. Lüğət isə, fiqurlu mötərizə ilə yazılır, və dəyərə açarla müraciət edirsən.

RU: Список пишется в квадратных скобках, и к элементу обращаются по индексу. А словарь пишется в фигурных скобках, и к значению обращаются по ключу.

EN: A list is written with square brackets, and you reach an item by its index. A dictionary is written with curly braces, and you reach a value by its key.

## s04  (~0:33)
Screen: Playground: dict.py → outputs/dict.txt (run)

**AZ:** Lüğət necə yaranır? Fiqurlu mötərizə və içində açar, iki nöqtə, dəyər cütlükləri. Səhifədəki kodu işə salaq.

Say: Lüğət necə yaranır? Fiqurlu mötərizə, və içində, açar, iki nöqtə, dəyər cütlükləri. Səhifədəki kodu işə salaq.

RU: Как создаётся словарь? Фигурные скобки, а внутри пары «ключ: значение». Запустим код со страницы.

EN: How is a dictionary made? Curly braces with key: value pairs inside. Let's run the code from the page.

## s05  (~0:42)
Screen: Playground: dict.py → outputs/dict.txt (held)

**AZ:** oyuncu lüğətində üç cütlük var. ad açarının dəyəri Aysel, xal açarının dəyəri yüz iyirmi, səviyyə açarının dəyəri isə üçdür.

Say: Oyuncu lüğətində üç cütlük var. Ad açarının dəyəri Aysel, xal açarının dəyəri yüz iyirmi, səviyyə açarının dəyəri isə, üçdür.

RU: В словаре oyuncu три пары. Значение ключа «ad» — Aysel, ключа «xal» — 120, а ключа «səviyyə» — 3.

EN: The oyuncu dictionary has three pairs. The value of the ad (name) key is Aysel, the xal (score) key is 120, and the səviyyə (level) key is 3.

## s06  (~0:53)
Screen: Playground: dict.py → outputs/dict.txt (held)

**AZ:** oyuncu, kvadrat mötərizədə ad: burada indekslə yox, açarla müraciət edirik. Belə oxu: oyuncu lüğətində ad açarının dəyəri.

Say: Oyuncu, kvadrat mötərizədə, ad: burada indekslə yox, açarla müraciət edirik. Belə oxu: oyuncu lüğətində, ad açarının dəyəri.

RU: oyuncu["ad"]: здесь мы обращаемся не по индексу, а по ключу. Читай так: значение ключа «ad» в словаре oyuncu.

EN: oyuncu["ad"]: here we reach the value by key, not by index. Read it as: the value of the ad key in the oyuncu dictionary.

## s07  (~1:03)
Screen: Playground: dict_deyis.py → outputs/dict_deyis.txt (run)

**AZ:** Lüğət də siyahı kimi dəyişə bilər. Bu kodda bir dəyəri dəyişirik, bir cütlüyü isə əlavə edirik. İşə salaq.

Say: Lüğət də, siyahı kimi dəyişə bilər. Bu kodda bir dəyəri dəyişirik, bir cütlüyü isə əlavə edirik. İşə salaq.

RU: Словарь, как и список, можно изменять. В этом коде мы меняем одно значение и добавляем одну пару. Запустим.

EN: A dictionary can change, just like a list. In this code we change one value and add one pair. Let's run it.

## s08  (~1:12)
Screen: Playground: dict_deyis.py → outputs/dict_deyis.txt (held)

**AZ:** xal açarı artıq var. Ona mənimsətmə dəyəri yeniləyir: köhnə yüz iyirminin üstünə əlli gəldik, oldu yüz yetmiş.

Say: Xal açarı artıq var. Ona mənimsətmə, dəyəri yeniləyir: köhnə yüz iyirminin üstünə əlli gəldik, oldu yüz yetmiş.

RU: Ключ «xal» уже есть. Присваивание ему обновляет значение: к старым 120 прибавили 50, стало 170.

EN: The xal key already exists. Assigning to it updates the value: we added 50 to the old 120, and it became 170.

## s09  (~1:21)
Screen: Playground: dict_deyis.py → outputs/dict_deyis.txt (held)

**AZ:** komanda açarı isə yox idi. Yeni açara mənimsətmə yeni cütlük əlavə edir. Kompüter oyunlarındakı personaj məlumatları məhz belə saxlanılır.

Say: Komanda açarı isə, yox idi. Yeni açara mənimsətmə, yeni cütlük əlavə edir. Kompüter oyunlarındakı personaj məlumatları, məhz belə saxlanılır.

RU: А ключа «komanda» не было. Присваивание новому ключу добавляет новую пару. Именно так хранятся данные персонажей в компьютерных играх.

EN: The komanda (team) key didn't exist. Assigning to a new key adds a new pair. That's exactly how character data is stored in computer games.

## s10  (~1:32)
Screen: Playground: oyuncu_karti.py → outputs/oyuncu_karti.txt (run)

**AZ:** Birinci missiya: oyuncu lüğəti yarat, ad və xal açarları ilə, və məlumatı f-string ilə çap et: Aysel, tire, yüz iyirmi xal. İpucu: f-string içində açarı tək dırnaqla yaz.

Say: Birinci missiya: oyuncu lüğəti yarat, ad və xal açarları ilə, və məlumatı ef strinq ilə çap et: Aysel, tire, yüz iyirmi xal. İpucu: ef strinq içində, açarı tək dırnaqla yaz.

RU: Первая миссия: создай словарь oyuncu с ключами «ad» и «xal» и напечатай данные через f-строку: «Aysel — 120 xal». Подсказка: внутри f-строки пиши ключ в одинарных кавычках.

EN: The first mission: make an oyuncu dictionary with ad and xal keys, and print it with an f-string as "Aysel — 120 xal". Tip: inside an f-string, write the key in single quotes.

## s11  (~1:46)
Screen: Playground: xal_yagisi.py → outputs/xal_yagisi.txt (run)

**AZ:** İkinci missiya: oyunçu bonus qazandı. Xalını əlli artır, köhnə dəyərin üstünə gələrək, və yeni xalı çap et.

Say: İkinci missiya: oyunçu bonus qazandı. Xalını əlli artır, köhnə dəyərin üstünə gələrək, və yeni xalı çap et.

RU: Вторая миссия: игрок заработал бонус. Увеличь его очки на 50, прибавив к старому значению, и напечатай новые очки.

EN: The second mission: the player earned a bonus. Increase the score by 50, building on the old value, and print the new score.

## s12  (~1:55)
Screen: Bullet list: Telefon kitabçası

**AZ:** Üçüncü missiyada lüğətdə adlar və nömrələr var. Proqram input ilə kimin nömrəsi lazım olduğunu soruşur. Həmin adamın nömrəsini lüğətdən tapıb çap et. Daxiletmələrdə Aysel var.

Say: Üçüncü missiyada, lüğətdə adlar və nömrələr var. Proqram input ilə, kimin nömrəsi lazım olduğunu soruşur. Həmin adamın nömrəsini lüğətdən tapıb çap et. Daxiletmələrdə Aysel var.

RU: В третьей миссии в словаре есть имена и номера. Программа через input спрашивает, чей номер нужен. Найди номер этого человека в словаре и напечатай его. В поле ввода стоит Aysel.

EN: In the third mission the dictionary holds names and numbers. The program uses input to ask whose number you need. Find that person's number in the dictionary and print it. The inputs box has Aysel.

## s13  (~2:09)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: lüğət fiqurlu mötərizə və açar, dəyər cütlükləri ilə yazılır. Dəyərə açarla müraciət edirsən. Mövcud açara mənimsətmə dəyəri yeniləyir, yeni açara mənimsətmə isə cütlük əlavə edir.

Say: Xülasə: lüğət, fiqurlu mötərizə, və açar, dəyər cütlükləri ilə yazılır. Dəyərə açarla müraciət edirsən. Mövcud açara mənimsətmə, dəyəri yeniləyir, yeni açara mənimsətmə isə, cütlük əlavə edir.

RU: Итог: словарь пишется в фигурных скобках парами «ключ: значение». К значению обращаешься по ключу. Присваивание существующему ключу обновляет значение, а новому ключу — добавляет пару.

EN: Summary: a dictionary is written with curly braces and key: value pairs. You reach a value by its key. Assigning to an existing key updates the value; assigning to a new key adds a pair.

## s14  (~2:24)
Screen: Title card: Növbəti: İlk funksiyan

**AZ:** Bu modulu bitirdin! Siyahılar və lüğətlər proqramların yaddaş anbarıdır. Missiyaları tamamla və Kolleksiyalar nişanını qazan. Növbəti modulda öz funksiyalarını yazacaqsan. Görüşənədək!

Say: Bu modulu bitirdin! Siyahılar və lüğətlər, proqramların yaddaş anbarıdır. Missiyaları tamamla, və Kolleksiyalar nişanını qazan. Növbəti modulda, öz funksiyalarını yazacaqsan. Görüşənədək!

RU: Ты закончил этот модуль! Списки и словари — это кладовая памяти программ. Выполни миссии и получи значок «Коллекции». В следующем модуле ты будешь писать свои функции. До встречи!

EN: You've finished this module! Lists and dictionaries are a program's storeroom. Complete the missions and earn the Collections badge. In the next module you'll write your own functions. See you!
