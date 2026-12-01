# Python Kursu, 06 Layihə missiyaları, Dərs 22

Lesson page: https://rufatmalikov.com/az/python/06-projects/quiz/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 3:15 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Layihə 3: Viktorina

**AZ:** Salam! Üçüncü layihədə öz bilik yarışını yazacaqsan: suallar siyahıda, cavablar yoxlanılır, xal toplanır.

Say: Salam! Üçüncü layihədə, öz bilik yarışını yazacaqsan: suallar siyahıda, cavablar yoxlanılır, xal toplanır.

RU: Привет! В третьем проекте ты напишешь свою викторину: вопросы в списке, ответы проверяются, очки копятся.

EN: Hi! In the third project you'll write your own knowledge contest: questions in a list, answers checked, points added up.

## s02  (~0:08)
Screen: Bullet list: Kahoot-u özün yaz

**AZ:** Müəllimlər Kahoot işlədir, sən isə özünkünü yazacaqsan. Suallar və cavablar siyahılarda saxlanılır, dövr onları bir-bir verir, hər düz cavab bir xal gətirir. Sonda proqram nəticəni deyir.

Say: Müəllimlər Kahut işlədir, sən isə özünkünü yazacaqsan. Suallar və cavablar siyahılarda saxlanılır, dövr onları bir-bir verir, hər düz cavab, bir xal gətirir. Sonda proqram, nəticəni deyir.

RU: Учителя пользуются Kahoot, а ты напишешь свой. Вопросы и ответы хранятся в списках, цикл задаёт их по одному, каждый верный ответ приносит очко. В конце программа сообщает результат.

EN: Teachers use Kahoot, and you'll write your own. Questions and answers are kept in lists, a loop asks them one by one, and every correct answer earns a point. At the end the program tells you the result.

## s03  (~0:23)
Screen: Bullet list: Bu layihədə işlədəcəksən

**AZ:** Bu layihədə dörd tanış alət var: Modul 04-dən siyahılar və indeks, Modul 03-dən for və range, Modul 02-dən if, bir də Modul 03-dən toplayıcı dəyişən.

Say: Bu layihədə dörd tanış alət var: Modul sıfır dörddən, siyahılar və indeks, Modul sıfır üçdən, for və reync, Modul sıfır ikidən, if, bir də, Modul sıfır üçdən, toplayıcı dəyişən.

RU: В этом проекте четыре знакомых инструмента: списки и индекс из модуля 04, for и range из модуля 03, if из модуля 02 и ещё переменная-накопитель из модуля 03.

EN: This project uses four familiar tools: lists and indexes from Module 04, for and range from Module 03, if from Module 02, and an accumulator variable from Module 03.

## s04  (~0:38)
Screen: Bullet list: Plan

**AZ:** Plan: iki paralel siyahı yarat, suallar və cavablar. xal sıfırdan başlasın. for i in range(len(suallar)) ilə hər sualı ver, cavabı yoxla, düzdürsə xal əlavə et. Sonda nəticəni çap et: xal, kəsr xətti, sualların sayı.

Say: Plan: iki paralel siyahı yarat, suallar və cavablar. Xal, sıfırdan başlasın. for, i, in, reync, len, suallar ilə, hər sualı ver, cavabı yoxla, düzdürsə, xal əlavə et. Sonda nəticəni çap et: xal, kəsr xətti, sualların sayı.

RU: План: создай два параллельных списка, вопросы и ответы. Очки начинаются с нуля. Через for i in range(len(suallar)) задай каждый вопрос, проверь ответ и, если он верный, добавь очко. В конце выведи результат: очки, дробная черта, число вопросов.

EN: The plan: make two parallel lists, questions and answers. The score starts at zero. With for i in range(len(suallar)), ask each question, check the answer, and add a point if it's right. At the end print the result: score, slash, number of questions.

## s05  (~0:55)
Screen: Playground: viktorina_basla.py → outputs/basla.txt (run)

**AZ:** Missiyanın başlanğıc kodu: üç sual, üç cavab və sıfır xal. Daxiletmələrdə oyunçunun cavabları var: Bakı, səkkiz, kvadrat. İşə salırıq: hələ nəticə yoxdur, çünki sual verən dövr yoxdur.

Say: Missiyanın başlanğıc kodu: üç sual, üç cavab, və sıfır xal. Daxiletmələrdə, oyunçunun cavabları var: Bakı, səkkiz, kvadrat. İşə salırıq: hələ nəticə yoxdur, çünki sual verən dövr yoxdur.

RU: Стартовый код миссии: три вопроса, три ответа и ноль очков. В полях ввода ответы игрока: Bakı, səkkiz, kvadrat. Запускаем: результата пока нет, потому что нет цикла, который задаёт вопросы.

EN: The mission's starter code: three questions, three answers and zero points. The inputs box holds the player's answers: Bakı, səkkiz (eight), kvadrat (square). We run it: no result yet, because there's no loop asking the questions.

## s06  (~1:10)
Screen: Playground: paralel.py → outputs/paralel.txt (typed, run)

**AZ:** Paralel siyahı nə deməkdir? Gəl yoxlayaq: for və range ilə hər indeksi, sualı və cavabı çap edək. Hər sətirdə sual və onun cavabı yan-yanadır.

Say: Paralel siyahı nə deməkdir? Gəl yoxlayaq: for və reync ilə, hər indeksi, sualı, və cavabı çap edək. Hər sətirdə, sual və onun cavabı, yan-yanadır.

RU: Что значат параллельные списки? Давай проверим: через for и range напечатаем каждый индекс, вопрос и ответ. В каждой строке вопрос и его ответ стоят рядом.

EN: What do parallel lists mean? Let's check: with for and range, print each index, question and answer. On every line the question and its answer sit side by side.

## s07  (~1:22)
Screen: Playground: paralel.py → outputs/paralel.txt (held)

**AZ:** Sirr indeksdədir. len(suallar) 3-dür, ona görə i 0, 1, 2 olur. suallar[i] və cavablar[i] eyni yerdən götürülür, yəni sual və onun cavabı həmişə cütdür.

Say: Sirr indeksdədir. len, suallar, üçdür, ona görə, i, sıfır, bir, iki olur. Suallar i, və cavablar i, eyni yerdən götürülür, yəni sual və onun cavabı, həmişə cütdür.

RU: Секрет в индексе. len(suallar) равно 3, поэтому i принимает значения 0, 1, 2. suallar[i] и cavablar[i] берутся с одного места, то есть вопрос и его ответ всегда в паре.

EN: The secret is the index. len(suallar) is 3, so i becomes 0, 1, 2. suallar[i] and cavablar[i] are taken from the same position, so a question and its answer always stay paired.

## s08  (~1:35)
Screen: Playground: bir_sual.py → outputs/sekkiz.txt (typed, run)

**AZ:** İndi bir sualın yoxlanmasına baxaq: input sualı verir, if cavabı müqayisə edir. Oyunçu «səkkiz» yazır. Nəticə: səhvdir! Çünki proqram 8 rəqəmini gözləyir, mətnlər hərfbəhərf müqayisə olunur.

Say: İndi bir sualın yoxlanmasına baxaq: input sualı verir, if cavabı müqayisə edir. Oyunçu, səkkiz, sözünü yazır. Nəticə: səhvdir! Çünki proqram, səkkiz rəqəmini gözləyir, mətnlər hərfbəhərf müqayisə olunur.

RU: Теперь посмотрим, как проверяется один вопрос: input задаёт вопрос, if сравнивает ответ. Игрок пишет «səkkiz» (восемь словом). Результат: неверно! Потому что программа ждёт цифру 8, тексты сравниваются буква в букву.

EN: Now let's see how one question is checked: input asks it, if compares the answer. The player types "səkkiz" (eight as a word). Result: wrong! Because the program expects the digit 8, texts are compared letter by letter.

## s09  (~1:51)
Screen: Playground: bir_sual.py → outputs/sekkiz_reqem.txt (run)

**AZ:** Daxiletmələrdə 8 yazıb yenidən işə salırıq. İndi cavab gözlənilən mətnə tam bərabərdir, ona görə if qolu işləyir: düzdür!

Say: Daxiletmələrdə səkkiz yazıb, yenidən işə salırıq. İndi cavab, gözlənilən mətnə tam bərabərdir, ona görə if qolu işləyir: düzdür!

RU: Пишем в поле ввода 8 и запускаем снова. Теперь ответ в точности равен ожидаемому тексту, поэтому срабатывает ветка if: верно!

EN: We type 8 in the inputs box and run it again. Now the answer exactly matches the expected text, so the if branch runs: correct!

## s10  (~2:02)
Screen: Code: dovr_plani.py (typed)

**AZ:** Hamısını birləşdir: yoxlama hissəsi for dövrünün içinə girir. Sual artıq suallar[i]-dən gəlir, düz cavab isə cavablar[i]-dən. Düz cavabda xalı bir artır. Sonda f-string ilə nəticəni çap et.

Say: Hamısını birləşdir: yoxlama hissəsi, for dövrünün içinə girir. Sual artıq, suallar i-dən gəlir, düz cavab isə, cavablar i-dən. Düz cavabda, xalı bir artır. Sonda, ef strinq ilə nəticəni çap et.

RU: Соедини всё вместе: проверка уходит внутрь цикла for. Вопрос теперь берётся из suallar[i], а правильный ответ — из cavablar[i]. За верный ответ увеличь очки на один. В конце выведи результат f-строкой.

EN: Put it all together: the check goes inside the for loop. The question now comes from suallar[i], and the right answer from cavablar[i]. Add one point for a correct answer. At the end print the result with an f-string.

## s11  (~2:17)
Screen: Table: Hazır viktorina: Bakı, səkkiz, kvadrat

**AZ:** Bitmiş viktorina bu cavablarla belə işləməlidir: Bakı, düzdür. Səkkiz, səhvdir, çünki 8 gözlənilir. Kvadrat, düzdür. Sonda: Nəticə 2/3. Yoxlayıcı məhz bu 2/3-ü axtarır.

Say: Bitmiş viktorina bu cavablarla belə işləməlidir: Bakı, düzdür. Səkkiz, səhvdir, çünki səkkiz rəqəmi gözlənilir. Kvadrat, düzdür. Sonda: Nəticə, iki, kəsr xətti, üç. Yoxlayıcı, məhz bunu axtarır.

RU: С этими ответами готовая викторина должна работать так: Bakı — верно. səkkiz — неверно, потому что ожидается 8. kvadrat — верно. В конце: «Nəticə: 2/3». Проверка ищет именно эти 2/3.

EN: With these answers the finished quiz should go like this: Bakı, correct. səkkiz, wrong, because 8 is expected. kvadrat, correct. At the end: "Nəticə: 2/3". The checker looks for exactly that 2/3.

## s12  (~2:33)
Screen: Bullet list: Sonra öz suallarını yaz

**AZ:** Viktorina işləyəndən sonra sualları öz fənnindən olanlarla əvəz et. Hər cavabı öz sualı ilə eyni yerə yaz. İstəsən sual əlavə et: len özü sayacaq, nəticə də avtomatik dəyişəcək.

Say: Viktorina işləyəndən sonra, sualları öz fənnindən olanlarla əvəz et. Hər cavabı, öz sualı ilə eyni yerə yaz. İstəsən sual əlavə et: len özü sayacaq, nəticə də avtomatik dəyişəcək.

RU: Когда викторина заработает, замени вопросы своими, из любимого предмета. Каждый ответ пиши на то же место, что и его вопрос. Можешь добавить вопросы: len посчитает сама, и результат изменится автоматически.

EN: Once the quiz works, swap in questions from your own subject. Put each answer in the same position as its question. Add more questions if you like: len counts them itself, and the result adjusts automatically.

## s13  (~2:47)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: paralel siyahılarda sual və cavab eyni indeksdədir. for və range hər indeksi gəzir, input sualı verir, if cavabı hərfbəhərf yoxlayır. Düz cavabda xalı artır, sonda xalı sualların sayı ilə göstər.

Say: Xülasə: paralel siyahılarda, sual və cavab eyni indeksdədir. for və reync hər indeksi gəzir, input sualı verir, if cavabı hərfbəhərf yoxlayır. Düz cavabda xalı artır, sonda xalı, sualların sayı ilə göstər.

RU: Итог: в параллельных списках вопрос и ответ стоят под одним индексом. for и range проходят по каждому индексу, input задаёт вопрос, if проверяет ответ буква в букву. За верный ответ добавляй очко, а в конце покажи очки вместе с числом вопросов.

EN: Summary: in parallel lists a question and its answer share an index. for and range walk every index, input asks the question, if checks the answer letter by letter. Add a point for a correct answer, and at the end show the score with the number of questions.

## s14  (~3:03)
Screen: Title card: Növbəti: Sezar şifrəsi

**AZ:** Saytda viktorinanı bitir və 25 XP qazan. Növbəti, sonuncu layihədə məxfi mesajlar yazacağıq: öz şifrələyicini quracaqsan. Görüşənədək!

Say: Saytda viktorinanı bitir, və iyirmi beş eks pi qazan. Növbəti, sonuncu layihədə, məxfi mesajlar yazacağıq: öz şifrələyicini quracaqsan. Görüşənədək!

RU: Закончи викторину на сайте и получи 25 XP. В следующем, последнем проекте будем писать секретные сообщения: ты соберёшь свой шифровальщик. До встречи!

EN: Finish the quiz on the site and earn 25 XP. In the next and last project we'll write secret messages: you'll build your own encoder. See you!
