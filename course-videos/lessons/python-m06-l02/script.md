# Python Kursu, 06 Layihə missiyaları, Dərs 21

Lesson page: https://rufatmalikov.com/az/python/06-projects/number-guessing-game/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 2:58 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Layihə 2: Ədədi tap 2.0

**AZ:** Salam! İkinci layihəyə xoş gəldin. Bu gün «Ədədi tap» oyununu əsl oyuna çevirəcəyik: proqram ipucu verəcək və cəhdləri sayacaq.

Say: Salam! İkinci layihəyə xoş gəldin. Bu gün, Ədədi tap oyununu, əsl oyuna çevirəcəyik: proqram ipucu verəcək, və cəhdləri sayacaq.

RU: Привет! Добро пожаловать во второй проект. Сегодня превратим игру «Угадай число» в настоящую игру: программа будет подсказывать и считать попытки.

EN: Hi! Welcome to the second project. Today we'll turn the "Guess the number" game into a real game: the program will give hints and count the tries.

## s02  (~0:10)
Screen: Bullet list: «Ədədi tap» əsl oyuna çevrilir

**AZ:** Modul 03-də «Ədədi tap» yazmışdın. İndi onu yeniləyirik: hər səhv cəhddə proqram ipucu versin, gizli ədəd daha böyükdür, ya da daha kiçikdir. Sonda isə neçə cəhd lazım olduğunu desin.

Say: Modul sıfır üçdə, Ədədi tap yazmışdın. İndi onu yeniləyirik: hər səhv cəhddə proqram ipucu versin, gizli ədəd daha böyükdür, ya da daha kiçikdir. Sonda isə, neçə cəhd lazım olduğunu desin.

RU: В модуле 03 у тебя уже была игра «Угадай число». Теперь обновим её: при каждой неверной попытке программа подсказывает — загаданное число больше или меньше. А в конце говорит, сколько понадобилось попыток.

EN: In Module 03 you wrote "Guess the number". Now we upgrade it: after every wrong guess the program gives a hint, the secret number is higher or lower. And at the end it says how many tries it took.

## s03  (~0:25)
Screen: Bullet list: Bu layihədə işlədəcəksən

**AZ:** Bu layihədə işlədəcəyin alətlər: Modul 03-dən while dövrü və sayğac dəyişən, Modul 02-dən if və elif, bir də f-string.

Say: Bu layihədə işlədəcəyin alətlər: Modul sıfır üçdən, vayl dövrü, və sayğac dəyişən, Modul sıfır ikidən, if və elif, bir də, ef strinq.

RU: Инструменты этого проекта: цикл while и переменная-счётчик из модуля 03, if и elif из модуля 02, и ещё f-строка.

EN: The tools for this project: the while loop and a counter variable from Module 03, if and elif from Module 02, and an f-string.

## s04  (~0:36)
Screen: Bullet list: Plan

**AZ:** Plan dörd addımdır. gizli bərabərdir 7, cehd bərabərdir 0 ilə başla. İlk cavabı oxu və cəhdi say. Cavab gizliyə bərabər olmayana qədər dövr fırlansın. Dövr bitəndə «Tapdın!» yaz və cəhdlərin sayını göstər.

Say: Plan dörd addımdır. Gizli bərabərdir yeddi, cəhd bərabərdir sıfır ilə başla. İlk cavabı oxu, və cəhdi say. Cavab, gizliyə bərabər olmayana qədər, dövr fırlansın. Dövr bitəndə, Tapdın, yaz, və cəhdlərin sayını göstər.

RU: План из четырёх шагов. Начни с gizli = 7 и cehd = 0. Прочитай первый ответ и посчитай попытку. Пока ответ не равен загаданному, цикл крутится. Когда цикл закончится, напиши «Tapdın!» (Угадал!) и покажи число попыток.

EN: The plan has four steps. Start with gizli = 7 and cehd = 0. Read the first guess and count the try. Loop while the guess isn't equal to the secret. When the loop ends, write "Tapdın!" (You found it!) and show the number of tries.

## s05  (~0:53)
Screen: Table: Dövrün içində ipucu

**AZ:** Dövrün içində iki hal var. Cavab gizlidən kiçikdirsə: gizli ədəd daha böyükdür. Böyükdürsə: gizli ədəd daha kiçikdir. Bərabər olanda isə dövr özü bitir.

Say: Dövrün içində iki hal var. Cavab gizlidən kiçikdirsə: gizli ədəd daha böyükdür. Böyükdürsə: gizli ədəd daha kiçikdir. Bərabər olanda isə, dövr özü bitir.

RU: Внутри цикла два случая. Если ответ меньше загаданного: загаданное число больше. Если больше: загаданное число меньше. А когда они равны, цикл заканчивается сам.

EN: Inside the loop there are two cases. If the guess is less than the secret: the secret number is higher. If it's greater: the secret number is lower. And when they're equal, the loop ends by itself.

## s06  (~1:05)
Screen: Playground: oyun_basla.py → outputs/basla.txt (run)

**AZ:** Missiyanın başlanğıc kodu: gizli ədəd, sayğac və ilk cavab. Daxiletmələrdə oyunçunun ssenarisi var: 3, 9, 6, 7. İşə salırıq: hələlik yalnız ilk sual çıxır.

Say: Missiyanın başlanğıc kodu: gizli ədəd, sayğac, və ilk cavab. Daxiletmələrdə, oyunçunun ssenarisi var: üç, doqquz, altı, yeddi. İşə salırıq: hələlik, yalnız ilk sual çıxır.

RU: Стартовый код миссии: загаданное число, счётчик и первый ответ. В полях ввода сценарий игрока: 3, 9, 6, 7. Запускаем: пока выводится только первый вопрос.

EN: The mission's starter code: the secret number, the counter and the first guess. The inputs box holds the player's scenario: 3, 9, 6, 7. We run it: for now only the first question shows.

## s07  (~1:19)
Screen: Playground: oyun_basla.py → outputs/basla.txt (held)

**AZ:** Bu sətrə diqqət et: cehd bərabərdir cehd üstəgəl 1. Hər cavabı oxuyandan sonra sayğacı bir artırırıq. Dövrün içində də yeni cavabdan sonra eyni sətir lazım olacaq.

Say: Bu sətrə diqqət et: cəhd bərabərdir, cəhd üstəgəl bir. Hər cavabı oxuyandan sonra, sayğacı bir artırırıq. Dövrün içində də, yeni cavabdan sonra, eyni sətir lazım olacaq.

RU: Обрати внимание на эту строку: cehd = cehd + 1. После каждого прочитанного ответа увеличиваем счётчик на один. Внутри цикла после нового ответа понадобится такая же строка.

EN: Pay attention to this line: cehd = cehd + 1. After reading each guess we increase the counter by one. Inside the loop you'll need the same line after each new guess.

## s08  (~1:33)
Screen: Playground: ipucu.py → outputs/ipucu_3.txt (typed, run)

**AZ:** Gəl əvvəlcə ipucu hissəsini ayrıca yoxlayaq: bir cavab, if və elif. Oyunçu 3 yazır. 3 yeddidən kiçikdir, ona görə proqram deyir: gizli ədəd daha böyükdür.

Say: Gəl əvvəlcə ipucu hissəsini ayrıca yoxlayaq: bir cavab, if və elif. Oyunçu üç yazır. Üç, yeddidən kiçikdir, ona görə proqram deyir: gizli ədəd daha böyükdür.

RU: Давай сначала проверим часть с подсказкой отдельно: один ответ, if и elif. Игрок пишет 3. 3 меньше семи, поэтому программа говорит: загаданное число больше.

EN: Let's first test the hint part on its own: one guess, if and elif. The player types 3. 3 is less than seven, so the program says: the secret number is higher.

## s09  (~1:45)
Screen: Playground: ipucu.py → outputs/ipucu_9.txt (run)

**AZ:** İndi Daxiletmələrdə 9 yazaq. 9 yeddidən böyükdür, bu dəfə elif qolu işləyir: gizli ədəd daha kiçikdir. İpucu hissəsi hazırdır.

Say: İndi Daxiletmələrdə doqquz yazaq. Doqquz, yeddidən böyükdür, bu dəfə elif qolu işləyir: gizli ədəd daha kiçikdir. İpucu hissəsi hazırdır.

RU: Теперь впишем в поле ввода 9. 9 больше семи, на этот раз срабатывает ветка elif: загаданное число меньше. Часть с подсказкой готова.

EN: Now let's put 9 in the inputs box. 9 is greater than seven, this time the elif branch runs: the secret number is lower. The hint part is ready.

## s10  (~1:57)
Screen: Code: dovr_plani.py (typed)

**AZ:** Amma oyun bir cavabla bitmir. Ona görə ipucu hissəsi while dövrünün içinə girir: cavab gizliyə bərabər olmayana qədər. Dövrün içində üç iş var: ipucu ver, yeni cavab oxu, cəhdi yenə say. Bu hissəni sən yazırsan.

Say: Amma oyun bir cavabla bitmir. Ona görə ipucu hissəsi, vayl dövrünün içinə girir: cavab gizliyə bərabər olmayana qədər. Dövrün içində üç iş var: ipucu ver, yeni cavab oxu, cəhdi yenə say. Bu hissəni, sən yazırsan.

RU: Но игра не заканчивается одним ответом. Поэтому подсказка уходит внутрь цикла while: пока ответ не равен загаданному. Внутри цикла три дела: дать подсказку, прочитать новый ответ, снова посчитать попытку. Эту часть пишешь ты.

EN: But the game doesn't end after one guess. So the hint part goes inside a while loop: until the guess equals the secret. Inside the loop there are three jobs: give a hint, read a new guess, count the try again. That part is yours to write.

## s11  (~2:14)
Screen: Table: Hazır oyun: 3, 9, 6, 7

**AZ:** Bitmiş oyun bu ssenaridə belə işləməlidir: 3, daha böyükdür. 9, daha kiçikdir. 6, yenə daha böyükdür. 7, tapdın! Sonda proqram «4 cəhdə» deməlidir. Yoxlayıcı məhz bunu gözləyir.

Say: Bitmiş oyun bu ssenaridə belə işləməlidir: üç, daha böyükdür. Doqquz, daha kiçikdir. Altı, yenə daha böyükdür. Yeddi, tapdın! Sonda proqram, dörd cəhdə, deməlidir. Yoxlayıcı, məhz bunu gözləyir.

RU: В этом сценарии готовая игра должна работать так: 3 — больше. 9 — меньше. 6 — снова больше. 7 — угадал! В конце программа должна сказать «4 cəhdə» (за 4 попытки). Проверка ждёт именно этого.

EN: In this scenario the finished game should go like this: 3, higher. 9, lower. 6, higher again. 7, found it! At the end the program should say "4 cəhdə" (in 4 tries). That's exactly what the checker expects.

## s12  (~2:29)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: while dövrü ədəd tapılmayana qədər təkrarlanır. if və elif ipucu verir. Dövrün içində yeni cavab oxumağı unutma, yoxsa dövr heç vaxt bitməz. Hər cavabdan sonra cəhdi say, sonda isə f-string ilə nəticəni göstər.

Say: Xülasə: vayl dövrü, ədəd tapılmayana qədər təkrarlanır. if və elif ipucu verir. Dövrün içində yeni cavab oxumağı unutma, yoxsa dövr heç vaxt bitməz. Hər cavabdan sonra cəhdi say, sonda isə, ef strinq ilə nəticəni göstər.

RU: Итог: цикл while повторяется, пока число не угадано. if и elif дают подсказку. Не забудь внутри цикла читать новый ответ, иначе цикл никогда не закончится. После каждого ответа считай попытку, а в конце покажи результат f-строкой.

EN: Summary: the while loop repeats until the number is found. if and elif give the hint. Don't forget to read a new guess inside the loop, or the loop never ends. Count the try after every guess, and show the result with an f-string at the end.

## s13  (~2:47)
Screen: Title card: Növbəti: Viktorina

**AZ:** Saytda oyunu bitir və 25 XP qazan. Növbəti layihədə öz viktorinanı yaradacaqsan: suallar siyahıda, xallar sayğacda. Görüşənədək!

Say: Saytda oyunu bitir, və iyirmi beş eks pi qazan. Növbəti layihədə, öz viktorinanı yaradacaqsan: suallar siyahıda, xallar sayğacda. Görüşənədək!

RU: Закончи игру на сайте и получи 25 XP. В следующем проекте ты создашь свою викторину: вопросы в списке, очки в счётчике. До встречи!

EN: Finish the game on the site and earn 25 XP. In the next project you'll build your own quiz: questions in a list, points on a counter. See you!
