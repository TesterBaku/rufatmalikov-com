# Python Kursu, 06 Layihə missiyaları, Dərs 23

Lesson page: https://rufatmalikov.com/az/python/06-projects/caesar-cipher/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 3:35 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Layihə 4: Sezar şifrəsi

**AZ:** Salam! Bu, kursun sonuncu layihəsidir. Bu gün məxfi mesajlar üçün öz şifrələyicini yazacaqsan: Yuli Sezarın iki min illik şifrəsini.

Say: Salam! Bu, kursun sonuncu layihəsidir. Bu gün, məxfi mesajlar üçün öz şifrələyicini yazacaqsan: Yuli Sezarın, iki min illik şifrəsini.

RU: Привет! Это последний проект курса. Сегодня ты напишешь свой шифровальщик для секретных сообщений: шифр Юлия Цезаря, которому две тысячи лет.

EN: Hi! This is the last project of the course. Today you'll write your own encoder for secret messages: Julius Caesar's two-thousand-year-old cipher.

## s02  (~0:10)
Screen: Bullet list: 2000 illik şifrə

**AZ:** Yuli Sezar məxfi məktublarında hər hərfi əlifbada bir neçə addım sürüşdürürdü: a b olur, b c olur. Düşmən məktubu oxuya bilmirdi, dostlar isə sirri bilirdi. Bu, tarixin ilk şifrələrindən biridir.

Say: Yuli Sezar, məxfi məktublarında, hər hərfi əlifbada bir neçə addım sürüşdürürdü: a, b olur, b, c olur. Düşmən məktubu oxuya bilmirdi, dostlar isə, sirri bilirdi. Bu, tarixin ilk şifrələrindən biridir.

RU: В своих секретных письмах Юлий Цезарь сдвигал каждую букву на несколько шагов по алфавиту: a становится b, b становится c. Враг не мог прочитать письмо, а друзья знали секрет. Это один из первых шифров в истории.

EN: In his secret letters, Julius Caesar shifted every letter a few steps along the alphabet: a becomes b, b becomes c. An enemy couldn't read the letter, but friends knew the secret. It's one of history's first ciphers.

## s03  (~0:26)
Screen: Bullet list: Bu layihədə işlədəcəksən

**AZ:** Bu layihədə işlədəcəyin alətlər: mətn üzərində for dövrü, hərfin yerini tapan index və indeks, mətnləri birləşdirən üstəgəl, bir də qalıq işarəsi. Sonuncusu burada qəhrəmana çevriləcək!

Say: Bu layihədə işlədəcəyin alətlər: mətn üzərində for dövrü, hərfin yerini tapan, indeks, və indeks, mətnləri birləşdirən üstəgəl, bir də, qalıq işarəsi. Sonuncusu, burada qəhrəmana çevriləcək!

RU: Инструменты этого проекта: цикл for по тексту, index и индекс, чтобы найти место буквы, плюс для склеивания текстов и ещё знак остатка. Последний здесь станет героем!

EN: The tools for this project: a for loop over text, index() and indexing to find a letter's position, plus to join texts, and the remainder sign. That last one becomes the hero here!

## s04  (~0:42)
Screen: Playground: index_demo.py → outputs/index_demo.txt (typed, run)

**AZ:** Necə işləyir? Əlifbanı mətn kimi saxlayırıq. index hərfin yerini tapır: s hərfinin yeri 18-dir. Sonra bir addım irəli gedirik və t hərfini alırıq.

Say: Necə işləyir? Əlifbanı mətn kimi saxlayırıq. indeks hərfin yerini tapır: es hərfinin yeri, on səkkizdir. Sonra bir addım irəli gedirik, və ti hərfini alırıq.

RU: Как это работает? Храним алфавит как текст. index находит место буквы: у буквы s место 18. Потом делаем шаг вперёд и получаем букву t.

EN: How does it work? We keep the alphabet as text. index() finds a letter's position: the letter s is at 18. Then we step one forward and get the letter t.

## s05  (~0:54)
Screen: Playground: index_demo.py → outputs/index_demo.txt (held)

**AZ:** Yəni s-in şifrəsi elifba[19]-dur, o da t hərfidir. Hər hərf üçün eyni iş: yerini tap, bir əlavə et, yeni yerdəki hərfi götür.

Say: Yəni, es hərfinin şifrəsi, elifba on doqquzdur, o da, ti hərfidir. Hər hərf üçün eyni iş: yerini tap, bir əlavə et, yeni yerdəki hərfi götür.

RU: То есть шифр буквы s — это elifba[19], а это буква t. Для каждой буквы одно и то же: найди место, прибавь один, возьми букву с нового места.

EN: So the cipher for s is elifba[19], which is the letter t. The same job for every letter: find its position, add one, take the letter at the new position.

## s06  (~1:06)
Screen: Playground: tele.py → outputs/tele.txt (typed, run)

**AZ:** Amma burada tələ var. z hərfinin yeri 25-dir, sonuncu hərfdir. Bir əlavə etsək 26 olur, belə indeks isə yoxdur. Python qırmızı IndexError verir.

Say: Amma burada tələ var. Zi hərfinin yeri, iyirmi beşdir, sonuncu hərfdir. Bir əlavə etsək, iyirmi altı olur, belə indeks isə yoxdur. Paytan qırmızı, indeks error verir.

RU: Но тут есть ловушка. У буквы z место 25, это последняя буква. Если прибавить один, получится 26, а такого индекса нет. Python выдаёт красную ошибку IndexError.

EN: But there's a trap here. The letter z is at 25, the last letter. Add one and you get 26, and there's no such index. Python gives a red IndexError.

## s07  (~1:19)
Screen: Playground: qaliq.py → outputs/qaliq.txt (typed, run)

**AZ:** Həll: faiz işarəsi ilə 26-ya bölmənin qalığı. 26-nın 26-ya bölünməsinin qalığı sıfırdır, sıfırıncı hərf isə a. Qalıq dairəni bağlayır: z-dən sonra yenə a gəlir.

Say: Həll: faiz işarəsi ilə, iyirmi altıya bölmənin qalığı. İyirmi altının, iyirmi altıya bölünməsinin qalığı, sıfırdır, sıfırıncı hərf isə, a. Qalıq dairəni bağlayır: zi hərfindən sonra, yenə a gəlir.

RU: Решение: остаток от деления на 26 через знак процента. Остаток от деления 26 на 26 равен нулю, а нулевая буква — a. Остаток замыкает круг: после z снова идёт a.

EN: The fix: the remainder of dividing by 26, with the percent sign. 26 divided by 26 leaves a remainder of zero, and letter zero is a. The remainder closes the circle: after z comes a again.

## s08  (~1:35)
Screen: Bullet list: Plan

**AZ:** Plan: əlifba mətnini yarat. Sözü input ilə al və boş şifrə mətni ilə başla. Sonra for ilə sözün hər hərfini gəz: yerini tap və sürüşmüş hərfi şifrənin sonuna əlavə et. Sonda şifrəni çap et.

Say: Plan: əlifba mətnini yarat. Sözü input ilə al, və boş şifrə mətni ilə başla. Sonra for ilə, sözün hər hərfini gəz: yerini tap, və sürüşmüş hərfi, şifrənin sonuna əlavə et. Sonda, şifrəni çap et.

RU: План: создай текст алфавита. Получи слово через input и начни с пустого текста шифра. Потом пройди for по каждой букве слова: найди её место и добавь сдвинутую букву в конец шифра. В конце выведи шифр.

EN: The plan: build the alphabet text. Get the word with input and start with an empty cipher text. Then use for to go through each letter of the word: find its position and add the shifted letter to the end of the cipher. Finally print the cipher.

## s09  (~1:50)
Screen: Playground: sezar_basla.py → outputs/basla.txt (run)

**AZ:** Missiyanın başlanğıc kodu: əlifba, söz və boş şifrə. Daxiletmələrdə salam sözü var. İşə salırıq: sual çıxır, amma şifrə hələ yoxdur. salam-ın şifrəsi tbmbn olmalıdır.

Say: Missiyanın başlanğıc kodu: əlifba, söz, və boş şifrə. Daxiletmələrdə, salam sözü var. İşə salırıq: sual çıxır, amma şifrə hələ yoxdur. Salam sözünün şifrəsi, ti, bi, em, bi, en, olmalıdır.

RU: Стартовый код миссии: алфавит, слово и пустой шифр. В поле ввода слово salam. Запускаем: вопрос появляется, но шифра пока нет. Шифр слова salam должен быть tbmbn.

EN: The mission's starter code: the alphabet, the word and an empty cipher. The inputs box holds the word salam. We run it: the question shows, but no cipher yet. The cipher for salam should be tbmbn.

## s10  (~2:05)
Screen: Playground: sezar.py → outputs/python.txt (typed, run)

**AZ:** Planın dörd addımını yazırıq: for dövrü, index və qalıq. Daxiletmələrdə başqa söz yoxlayaq: python. İşə salırıq: qzuipo. Heç kim oxuya bilməz!

Say: Planın dörd addımını yazırıq: for dövrü, indeks, və qalıq. Daxiletmələrdə başqa söz yoxlayaq: paytan. İşə salırıq: kyu, zi, yu, ay, pi, ou. Heç kim oxuya bilməz!

RU: Пишем четыре шага плана: цикл for, index и остаток. Проверим в поле ввода другое слово: python. Запускаем: qzuipo. Никто не прочитает!

EN: We write the plan's four steps: the for loop, index() and the remainder. Let's try another word in the inputs: python. We run it: qzuipo. Nobody can read that!

## s11  (~2:18)
Screen: Playground: sezar.py → outputs/python.txt (held)

**AZ:** Əsas sətir budur. Hər dövrdə sürüşmüş hərfi tapırıq və üstəgəl ilə şifrənin sonuna yapışdırırıq. Boş mətn hərf-hərf böyüyür: q, qz, qzu, və sonda bütöv şifrə.

Say: Əsas sətir budur. Hər dövrdə, sürüşmüş hərfi tapırıq, və üstəgəl ilə, şifrənin sonuna yapışdırırıq. Boş mətn, hərf-hərf böyüyür, və sonda bütöv şifrə alınır.

RU: Вот главная строка. На каждом шаге цикла находим сдвинутую букву и плюсом приклеиваем её в конец шифра. Пустой текст растёт буква за буквой: q, qz, qzu и в конце весь шифр.

EN: This is the key line. On each pass we find the shifted letter and glue it to the end of the cipher with plus. The empty text grows letter by letter: q, qz, qzu, and finally the whole cipher.

## s12  (~2:31)
Screen: Playground: sezar.py → outputs/baki.txt (run)

**AZ:** Bəs «bakı» yazsaq? Qırmızı ValueError! ı hərfi bizim əlifbada yoxdur, index onu tapa bilmir. Ona görə sual deyir: yalnız kiçik latın hərfləri.

Say: Bəs, bakı, yazsaq? Qırmızı, velyu error! Bu nöqtəsiz ı hərfi, bizim əlifbada yoxdur, indeks onu tapa bilmir. Ona görə sual deyir: yalnız kiçik latın hərfləri.

RU: А если написать «bakı»? Красная ValueError! Буквы ı нет в нашем алфавите, index не может её найти. Поэтому вопрос и говорит: только строчные латинские буквы.

EN: And if we type "bakı"? A red ValueError! The letter ı isn't in our alphabet, so index() can't find it. That's why the question says: lowercase Latin letters only.

## s13  (~2:44)
Screen: Bullet list: Missiyanı bitir, sonra oyna

**AZ:** Saytda öz kodunu yaz və salam sözünün tbmbn olduğunu yoxla. Sonra dostuna şifrəli mesaj göndər. Deşifrə qaydasını da fikirləş: əks istiqamətə sürüşdürmək kifayətdir.

Say: Saytda öz kodunu yaz, və salam sözünün, ti, bi, em, bi, en, olduğunu yoxla. Sonra, dostuna şifrəli mesaj göndər. Deşifrə qaydasını da fikirləş: əks istiqamətə sürüşdürmək kifayətdir.

RU: Напиши свой код на сайте и проверь, что salam превращается в tbmbn. Потом отправь другу зашифрованное сообщение. И подумай о правиле расшифровки: достаточно сдвигать в обратную сторону.

EN: Write your own code on the site and check that salam becomes tbmbn. Then send a friend a secret message. And think about the decoding rule: shifting the opposite way is enough.

## s14  (~2:58)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: index hərfin yerini tapır, bir əlavə edib növbəti hərfi götürürük. Qalıq, 26-ya bölüb dairəni bağlayır, z-dən sonra a gəlir. for sözün hər hərfini gəzir, şifrə isə üstəgəl ilə hərf-hərf böyüyür.

Say: Xülasə: indeks hərfin yerini tapır, bir əlavə edib, növbəti hərfi götürürük. Qalıq, iyirmi altıya bölüb, dairəni bağlayır: zi hərfindən sonra, a gəlir. for sözün hər hərfini gəzir, şifrə isə, üstəgəl ilə, hərf-hərf böyüyür.

RU: Итог: index находит место буквы, прибавляем один и берём следующую букву. Остаток от деления на 26 замыкает круг: после z идёт a. for проходит по каждой букве слова, а шифр растёт буква за буквой через плюс.

EN: Summary: index() finds a letter's position, we add one and take the next letter. The remainder of dividing by 26 closes the circle: after z comes a. for walks every letter of the word, and the cipher grows letter by letter with plus.

## s15  (~3:16)
Screen: Title card: Təbriklər, kurs bitdi!

**AZ:** Təbriklər, kursu bitirdin! Dörd əsl layihə yazdın və «Python Kəşfiyyatçısı» nişanını qazandın. Bundan sonra öz ideyanı yaz: ən yaxşı öyrənmə yolu budur. Bütün dərslər kursun səhifəsindədir, linki təsvirdə tapacaqsan. Uğurlar, proqramçı!

Say: Təbriklər, kursu bitirdin! Dörd əsl layihə yazdın, və, Paytan Kəşfiyyatçısı, nişanını qazandın. Bundan sonra, öz ideyanı yaz: ən yaxşı öyrənmə yolu budur. Bütün dərslər, kursun səhifəsindədir, linki təsvirdə tapacaqsan. Uğurlar, proqramçı!

RU: Поздравляю, курс пройден! Позади четыре настоящих проекта, и значок «Python Kəşfiyyatçısı» (Исследователь Python) теперь твой. Дальше пиши свои идеи: это лучший способ учиться. Все уроки — на странице курса, ссылка в описании. Удачи, программист!

EN: Congratulations, you've finished the course! You wrote four real projects and earned the "Python Explorer" badge. From here, write your own ideas: that's the best way to learn. All the lessons are on the course page, the link is in the description. Good luck, programmer!
