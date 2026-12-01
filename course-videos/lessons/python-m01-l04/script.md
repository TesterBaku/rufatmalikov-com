# Python Kursu, 01 Python ilə danış, Dərs 6

Lesson page: https://rufatmalikov.com/az/python/01-talk-to-python/input/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 2:49 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: input() — proqram səndən soruşur

**AZ:** Salam! Bu, «Python ilə danış» modulunun son dərsidir. İndiyə qədər proqramların yalnız danışırdı. Bu gün onlara dinləməyi öyrədəcəyik: input istifadəçidən məlumat alır.

Say: Salam! Bu, Paytan ilə danış, modulunun son dərsidir. İndiyə qədər proqramların yalnız danışırdı. Bu gün onlara dinləməyi öyrədəcəyik: input, istifadəçidən məlumat alır.

RU: Привет! Это последний урок модуля «Говори с Python». До сих пор твои программы только говорили. Сегодня научим их слушать: input получает данные от пользователя.

EN: Hi! This is the last lesson of the Talk to Python module. Until now your programs could only talk. Today we'll teach them to listen: input gets information from the user.

## s02  (~0:13)
Screen: Bullet list: «Daxiletmələr» qutusu

**AZ:** Adi kompüterdə input proqramı dayandırıb sənin yazmağını gözləyir. Bizim kod meydançasında isə cavabları əvvəlcədən «Daxiletmələr» qutusuna yazırsan, hər sətirdə bir cavab. Proqram input çağırdıqca cavabları sıra ilə oradan götürür.

Say: Adi kompüterdə, input proqramı dayandırıb, sənin yazmağını gözləyir. Bizim kod meydançasında isə, cavabları əvvəlcədən, Daxiletmələr qutusuna yazırsan, hər sətirdə bir cavab. Proqram input çağırdıqca, cavabları sıra ilə oradan götürür.

RU: На обычном компьютере input останавливает программу и ждёт, пока ты напишешь. А на нашей площадке ты заранее пишешь ответы в поле «Daxiletmələr» (Ввод), по одному в строке. Каждый раз, когда программа вызывает input, она берёт оттуда следующий ответ.

EN: On an ordinary computer, input pauses the program and waits for you to type. In our playground you write the answers in advance in the "Daxiletmələr" (Inputs) box, one per line. Each time the program calls input, it takes the next answer from there.

## s03  (~0:32)
Screen: Playground: ilk.py → outputs/ilk.txt (run)

**AZ:** İlk söhbət. Daxiletmələr qutusuna artıq Aysel yazılıb, onu düymənin yanında görürsən. İşə salırıq.

Say: İlk söhbət. Daxiletmələr qutusuna artıq Aysel yazılıb, onu düymənin yanında görürsən. İşə salırıq.

RU: Первый разговор. В поле «Daxiletmələr» уже написано Aysel, ты видишь это рядом с кнопкой. Запускаем.

EN: Our first conversation. Aysel is already written in the Inputs box, you can see it next to the button. We run it.

## s04  (~0:40)
Screen: Playground: ilk.py → outputs/ilk.txt (held)

**AZ:** input sualı ekranda göstərir, cavabı götürür və «ad» qutusuna qoyur. Sonra f-string ilə Aysel-i salamlayırıq.

Say: input, sualı ekranda göstərir, cavabı götürür, və, ad, qutusuna qoyur. Sonra ef strinq ilə, Ayseli salamlayırıq.

RU: input показывает вопрос на экране, берёт ответ и кладёт его в коробку «ad». Потом с помощью f-строки здороваемся с Aysel.

EN: input shows the question on the screen, takes the answer and puts it in the box "ad". Then we greet Aysel with an f-string.

## s05  (~0:49)
Screen: Playground: ilk.py → outputs/ilk_murad.txt (run)

**AZ:** İndi Daxiletmələr qutusundakı adı dəyişək: Aysel yerinə Murad. Kod eynidir, amma proqram artıq Muradla danışır.

Say: İndi Daxiletmələr qutusundakı adı dəyişək: Aysel yerinə, Murad. Kod eynidir, amma proqram artıq Muradla danışır.

RU: Теперь поменяем имя в поле ввода: вместо Aysel — Murad. Код тот же, но программа уже разговаривает с Murad.

EN: Now let's change the name in the Inputs box: Murad instead of Aysel. The code is the same, but now the program talks to Murad.

## s06  (~0:58)
Screen: Playground: tele.py → outputs/tele.txt (run)

**AZ:** Tələ buradadır. Proqram yaşı soruşur, daxiletmədə on iki var, sonra yaşa bir gəlmək istəyirik. İşə salırıq.

Say: Tələ buradadır. Proqram yaşı soruşur, daxiletmədə on iki var, sonra yaşa bir gəlmək istəyirik. İşə salırıq.

RU: А вот и ловушка. Программа спрашивает возраст, в поле ввода двенадцать, и мы хотим прибавить к возрасту один. Запускаем.

EN: Here's the trap. The program asks for your age, the Inputs box has twelve, and we want to add one to the age. We run it.

## s07  (~1:07)
Screen: Playground: tele.py → outputs/tele.txt (held)

**AZ:** Xəta! İstifadəçi on iki yazsa belə, input onu mətn kimi qaytarır, dırnaq içində on iki kimi. Python deyir: mətnlə ədədi toplaya bilmirəm.

Say: Xəta! İstifadəçi on iki yazsa belə, input onu mətn kimi qaytarır, dırnaq içində on iki kimi. Paytan deyir: mətnlə ədədi toplaya bilmirəm.

RU: Ошибка! Даже если пользователь написал двенадцать, input возвращает это как текст, как двенадцать в кавычках. Python говорит: не могу сложить текст с числом.

EN: An error! Even when the user types twelve, input returns it as text, like twelve in quotes. Python is saying: I can't add text and a number.

## s08  (~1:18)
Screen: Playground: int_ok.py → outputs/int_ok.txt (run)

**AZ:** Həll: int ilə mətni tam ədədə çevir. input-u int-in mötərizəsinə alırıq və işə salırıq. İndi on iki əsl ədəddir: gələn il on üç yaşın olacaq!

Say: Həll: int ilə, mətni tam ədədə çevir. inputu, intin mötərizəsinə alırıq, və işə salırıq. İndi on iki, əsl ədəddir: gələn il, on üç yaşın olacaq!

RU: Решение: преврати текст в целое число с помощью int. Берём input в скобки int и запускаем. Теперь двенадцать — настоящее число: в следующем году тебе будет тринадцать!

EN: The fix: turn the text into a whole number with int. We wrap input in int's brackets and run it. Now twelve is a real number: next year you'll be thirteen!

## s09  (~1:30)
Screen: Bullet list: Qayda sadədir

**AZ:** Qayda sadədir: input həmişə mətn qaytarır. Ad kimi mətn lazımdırsa, sadəcə input yaz. Ədədlə hesab lazımdırsa, int, mötərizədə input.

Say: Qayda sadədir: input həmişə mətn qaytarır. Ad kimi mətn lazımdırsa, sadəcə input yaz. Ədədlə hesab lazımdırsa, int, mötərizədə input.

RU: Правило простое: input всегда возвращает текст. Если нужен текст, например имя, просто пиши input. Если нужно считать с числом — int, а в скобках input.

EN: The rule is simple: input always returns text. If you need text, like a name, just write input. If you need to do math with a number, use int with input inside the brackets.

## s10  (~1:41)
Screen: Playground: salamlasan.py → outputs/salamlasan.txt (typed, run)

**AZ:** İndi missiyalar. Birincisi: input ilə istifadəçinin adını soruş və «Salam, ad!» formasında cavab ver. Yoxlama üçün daxiletmədə Tural hazır yazılıb.

Say: İndi missiyalar. Birincisi: input ilə istifadəçinin adını soruş, və, Salam, ad, formasında cavab ver. Yoxlama üçün, daxiletmədə Tural hazır yazılıb.

RU: Теперь миссии. Первая: спроси имя пользователя через input и ответь в форме «Salam, имя!». Для проверки в поле ввода уже написано Tural.

EN: Now the missions. The first: ask for the user's name with input and reply in the form "Salam, name!". For the check, Tural is already in the Inputs box.

## s11  (~1:53)
Screen: Playground: gelen_il.py → outputs/gelen_il.txt (run)

**AZ:** İkinci missiya: yaşı soruş, üstünə bir gəl və nəticəni çap et. Daxiletmədə on iki var, deməli cavabda on üç görünməlidir. int çevirməsini unutma!

Say: İkinci missiya: yaşı soruş, üstünə bir gəl, və nəticəni çap et. Daxiletmədə on iki var, deməli cavabda, on üç görünməlidir. int çevirməsini unutma!

RU: Вторая миссия: спроси возраст, прибавь один и выведи результат. В поле ввода двенадцать, значит, в ответе должно быть тринадцать. Не забудь про преобразование int!

EN: The second mission: ask for the age, add one and print the result. The Inputs box has twelve, so the answer should show thirteen. Don't forget the int conversion!

## s12  (~2:05)
Screen: Playground: toplama.py → outputs/toplama.txt (run)

**AZ:** Üçüncü missiya: ilk kalkulyatorunu düzəlt. Proqram iki ədəd soruşsun və cəmini çap etsin. Daxiletmələrdə yeddi və beş hazırdır, cavab on iki olmalıdır. İpucu: iki dəfə input lazımdır.

Say: Üçüncü missiya: ilk kalkulyatorunu düzəlt. Proqram iki ədəd soruşsun, və cəmini çap etsin. Daxiletmələrdə yeddi və beş hazırdır, cavab on iki olmalıdır. İpucu: iki dəfə input lazımdır.

RU: Третья миссия: сделай свой первый калькулятор. Пусть программа спросит два числа и выведет их сумму. В поле ввода уже семь и пять, ответ должен быть двенадцать. Подсказка: input нужен два раза.

EN: The third mission: build your first calculator. The program should ask for two numbers and print their sum. The Inputs box has seven and five, so the answer should be twelve. Hint: you need input twice.

## s13  (~2:19)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: input istifadəçidən məlumat alır, meydançada isə cavablar Daxiletmələr qutusundan gəlir. input həmişə mətn qaytarır, ədədlə hesab üçün int ilə çevir.

Say: Xülasə: input, istifadəçidən məlumat alır, meydançada isə, cavablar Daxiletmələr qutusundan gəlir. input həmişə mətn qaytarır, ədədlə hesab üçün, int ilə çevir.

RU: Итог: input получает данные от пользователя, а на площадке ответы берутся из поля «Daxiletmələr». input всегда возвращает текст, для вычислений с числом преобразуй его через int.

EN: Summary: input gets information from the user, and in the playground the answers come from the Inputs box. input always returns text; to do math with a number, convert it with int.

## s14  (~2:32)
Screen: Title card: Növbəti: if — əgər

**AZ:** Bu modulu bitirdin! Proqramın artıq danışır, hesablayır, yadda saxlayır və dinləyir. Missiyaları tamamla və modulun nişanını qazan. Növbəti dərsdə proqramın qərar verməyi öyrənəcək: if, yəni əgər. Görüşənədək!

Say: Bu modulu bitirdin! Proqramın artıq danışır, hesablayır, yadda saxlayır, və dinləyir. Missiyaları tamamla, və modulun nişanını qazan. Növbəti dərsdə, proqramın qərar verməyi öyrənəcək: if, yəni, əgər. Görüşənədək!

RU: Ты закончил этот модуль! Твоя программа уже говорит, считает, запоминает и слушает. Выполни миссии и получи значок модуля. На следующем уроке программа научится принимать решения: if, то есть «если». До встречи!

EN: You've finished this module! Your program can now talk, calculate, remember and listen. Complete the missions and earn the module badge. In the next lesson your program learns to make decisions: if. See you!
