# Python Kursu, 01 Python ilə danış, Dərs 5

Lesson page: https://rufatmalikov.com/az/python/01-talk-to-python/variables/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 3:01 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Dəyişənlər

**AZ:** Salam! Bu gün proqramlaşdırmanın ən vacib anlayışlarından birini öyrənəcəyik: dəyişənləri. Bir də f-string sehrini görəcəksən.

Say: Salam! Bu gün proqramlaşdırmanın ən vacib anlayışlarından birini öyrənəcəyik: dəyişənləri. Bir də, ef strinq sehrini görəcəksən.

RU: Привет! Сегодня изучим одно из самых важных понятий программирования — переменные. А ещё ты увидишь магию f-строк.

EN: Hi! Today we'll learn one of the most important ideas in programming: variables. And you'll see the magic of f-strings.

## s02  (~0:10)
Screen: Bullet list: Dəyişən nədir?

**AZ:** Dəyişən, üstündə ad yazılmış qutudur. İçinə məlumat qoyursan, sonra onu adı ilə çağırırsan.

Say: Dəyişən, üstündə ad yazılmış qutudur. İçinə məlumat qoyursan, sonra onu, adı ilə çağırırsan.

RU: Переменная — это коробка, на которой написано имя. Ты кладёшь в неё данные, а потом зовёшь их по имени.

EN: A variable is a box with a name written on it. You put information inside, then call it up by its name.

## s03  (~0:18)
Screen: Playground: qutu.py → outputs/qutu.txt (run)

**AZ:** Bax: «ad» qutusuna Aysel mətnini, «yas» qutusuna isə on iki ədədini qoyuruq. Sonra print ilə qutuları adları ilə çağırırıq. İşə salırıq.

Say: Bax: ad, qutusuna Aysel mətnini, yaş, qutusuna isə, on iki ədədini qoyuruq. Sonra print ilə qutuları adları ilə çağırırıq. İşə salırıq.

RU: Смотри: в коробку «ad» (имя) кладём текст Aysel, а в коробку «yas» (возраст) — число двенадцать. Потом с помощью print зовём коробки по именам. Запускаем.

EN: Look: we put the text Aysel into the box "ad" (name), and the number twelve into the box "yas" (age). Then we call the boxes by name with print. We run it.

## s04  (~0:29)
Screen: Playground: qutu.py → outputs/qutu.txt (held)

**AZ:** Birinci sətir belə oxunur: «ad» adlı qutu yarat, içinə Aysel mətnini qoy. Bərabər işarəsi burada «bərabərdir» yox, «mənimsət» deməkdir.

Say: Birinci sətir belə oxunur: ad, adlı qutu yarat, içinə Aysel mətnini qoy. Bərabər işarəsi burada, bərabərdir, yox, mənimsət, deməkdir.

RU: Первая строка читается так: создай коробку с именем «ad» и положи в неё текст Aysel. Знак равенства здесь означает не «равно», а «присвой».

EN: The first line reads like this: make a box called "ad" and put the text Aysel in it. Here the equals sign doesn't mean "equals", it means "assign".

## s05  (~0:39)
Screen: Playground: qutu.py → outputs/qutu.txt (held)

**AZ:** Diqqət: print-in içində «ad» dırnaqsız yazılıb. Ona görə ekranda «ad» sözü yox, qutunun içindəki Aysel çıxır.

Say: Diqqət: printin içində, ad, dırnaqsız yazılıb. Ona görə ekranda, ad, sözü yox, qutunun içindəki Aysel çıxır.

RU: Внимание: внутри print «ad» написано без кавычек. Поэтому на экране появляется не слово «ad», а то, что лежит в коробке, — Aysel.

EN: Note: inside print, "ad" is written without quotes. So the screen doesn't show the word "ad", it shows what's in the box: Aysel.

## s06  (~0:48)
Screen: Playground: fstring.py → outputs/fstring.txt (run)

**AZ:** Dəyişəni cümlənin içində işlətməyin ən rahat yolu f-string-dir. Dırnaqdan əvvəl f hərfi yaz, dəyişəni isə fiqurlu mötərizəyə al. İşə salırıq.

Say: Dəyişəni cümlənin içində işlətməyin ən rahat yolu, ef strinqdir. Dırnaqdan əvvəl, ef hərfi yaz, dəyişəni isə, fiqurlu mötərizəyə al. İşə salırıq.

RU: Самый удобный способ вставить переменную в предложение — f-строка. Перед кавычкой напиши букву f, а переменную возьми в фигурные скобки. Запускаем.

EN: The easiest way to use a variable inside a sentence is an f-string. Write the letter f before the quote, and put the variable in curly brackets. We run it.

## s07  (~1:00)
Screen: Playground: fstring.py → outputs/fstring.txt (held)

**AZ:** Python fiqurlu mötərizələrin içini dəyişənin dəyəri ilə əvəz edir: «ad» yerinə Tural, «yas» yerinə on üç. Sehr kimidir, amma əsl texnologiyadır.

Say: Paytan, fiqurlu mötərizələrin içini, dəyişənin dəyəri ilə əvəz edir: ad, yerinə Tural, yaş, yerinə on üç. Sehr kimidir, amma əsl texnologiyadır.

RU: Python заменяет содержимое фигурных скобок значением переменной: вместо «ad» — Tural, вместо «yas» — тринадцать. Похоже на магию, но это настоящая технология.

EN: Python replaces what's inside the curly brackets with the variable's value: Tural instead of "ad", thirteen instead of "yas". It looks like magic, but it's real technology.

## s08  (~1:12)
Screen: Playground: deyis.py → outputs/deyis.txt (run)

**AZ:** Qutunun içi dəyişə bilər. Adı da elə buradan gəlir: dəyişən. Oyun sıfır xalla başlayır, sonra iki dəfə qızıl tapırıq. İşə salırıq.

Say: Qutunun içi dəyişə bilər. Adı da elə buradan gəlir: dəyişən. Oyun sıfır xalla başlayır, sonra iki dəfə qızıl tapırıq. İşə salırıq.

RU: Содержимое коробки может меняться. Отсюда и название — переменная. Игра начинается с нуля очков, потом мы дважды находим золото. Запускаем.

EN: A box's contents can change. That's where the name comes from: a variable. The game starts at zero points, then we find gold twice. We run it.

## s09  (~1:22)
Screen: Playground: deyis.py → outputs/deyis.txt (held)

**AZ:** «xal = xal + 10» qəribə görünür, amma məntiqi sadədir: köhnə dəyəri götür, üstünə on gəl, nəticəni yenidən qutuya qoy. Oyunlardakı xal sayğacı məhz belə işləyir.

Say: Xal bərabərdir xal üstəgəl on, qəribə görünür, amma məntiqi sadədir: köhnə dəyəri götür, üstünə on gəl, nəticəni yenidən qutuya qoy. Oyunlardakı xal sayğacı, məhz belə işləyir.

RU: «xal = xal + 10» выглядит странно, но логика простая: возьми старое значение, прибавь десять и положи результат обратно в коробку. Именно так работает счётчик очков в играх.

EN: "xal = xal + 10" looks strange, but the logic is simple: take the old value, add ten, and put the result back in the box. That's exactly how score counters in games work.

## s10  (~1:37)
Screen: Table: Ad qoymaq qaydaları

**AZ:** Dəyişənə ad qoymağın üç qaydası var. Boşluq olmaz: boşluq əvəzinə alt xətt yaz. Rəqəmlə başlamaz: «1xal» yox, «xal1». Və böyük-kiçik hərf fərqlidir: «Ad» və «ad» iki ayrı qutudur.

Say: Dəyişənə ad qoymağın üç qaydası var. Boşluq olmaz: boşluq əvəzinə, alt xətt yaz. Rəqəmlə başlamaz: bir xal yox, xal bir. Və böyük-kiçik hərf fərqlidir: böyük hərflə Ad, və kiçik hərflə ad, iki ayrı qutudur.

RU: Для имени переменной есть три правила. Пробелов нельзя: вместо пробела пиши нижнее подчёркивание. Нельзя начинать с цифры: не «1xal», а «xal1». И заглавные и строчные буквы различаются: «Ad» и «ad» — две разные коробки.

EN: There are three rules for naming a variable. No spaces: write an underscore instead. It can't start with a digit: not "1xal" but "xal1". And upper and lower case are different: "Ad" and "ad" are two separate boxes.

## s11  (~1:53)
Screen: Playground: tanisliq.py → outputs/tanisliq.txt (typed, run)

**AZ:** İndi missiyalar. Birincisi: «ad» və «yas» dəyişənlərini öz məlumatınla yarat və bir f-string ilə hər ikisini cümlədə çap et. Burada nümunə üçün Nigar yazılıb.

Say: İndi missiyalar. Birincisi: ad, və, yaş, dəyişənlərini öz məlumatınla yarat, və bir ef strinq ilə, hər ikisini cümlədə çap et. Burada nümunə üçün Nigar yazılıb.

RU: Теперь миссии. Первая: создай переменные «ad» и «yas» со своими данными и выведи обе в предложении одной f-строкой. Здесь для примера написано Nigar.

EN: Now the missions. The first: create the variables "ad" and "yas" with your own details and print both in a sentence with one f-string. Here Nigar is just an example.

## s12  (~2:06)
Screen: Playground: yas_hesab.py → outputs/yas_hesab.txt (run)

**AZ:** İkinci missiya: üç nöqtənin yerinə öz doğum ilini yaz, dırnaqsız, çünki bu, ədəddir. Sonra «il» ilə «dogum_ili» fərqini hesablayıb çap et. Hələlik nəticə boşdur, çünki print yoxdur.

Say: İkinci missiya: üç nöqtənin yerinə öz doğum ilini yaz, dırnaqsız, çünki bu, ədəddir. Sonra, il, ilə, doğum ili, fərqini hesablayıb çap et. Hələlik nəticə boşdur, çünki print yoxdur.

RU: Вторая миссия: вместо трёх точек напиши свой год рождения, без кавычек, потому что это число. Потом посчитай и выведи разницу между «il» и «dogum_ili». Пока результат пустой, потому что print нет.

EN: The second mission: replace the three dots with your birth year, without quotes, because it's a number. Then calculate and print the difference between "il" and "dogum_ili". For now the result is empty, because there's no print.

## s13  (~2:20)
Screen: Playground: sayqac.py → outputs/sayqac.txt (run)

**AZ:** Üçüncü missiya: öz xal sayğacını düzəlt. Xal sıfırdan başlayır. Üç dəfə, hər dəfə ayrıca sətirdə, on xal əlavə et, sonda print ilə nəticəni göstər. Sonda otuz alınmalıdır.

Say: Üçüncü missiya: öz xal sayğacını düzəlt. Xal sıfırdan başlayır. Üç dəfə, hər dəfə ayrıca sətirdə, on xal əlavə et, sonda print ilə nəticəni göstər. Sonda, otuz alınmalıdır.

RU: Третья миссия: сделай свой счётчик очков. Очки начинаются с нуля. Три раза, каждый раз в отдельной строке, прибавь десять очков, а в конце покажи результат через print. В конце должно получиться тридцать.

EN: The third mission: build your own score counter. The score starts at zero. Add ten points three times, each on its own line, then show the result with print. You should end up with thirty.

## s14  (~2:34)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: dəyişən, adı olan qutudur. Bərabər işarəsi qutuya dəyər qoyur. F-string dəyişənin dəyərini cümləyə yerləşdirir. Qutunun dəyəri dəyişə bilər, ada isə boşluq və əvvəldə rəqəm olmaz.

Say: Xülasə: dəyişən, adı olan qutudur. Bərabər işarəsi, qutuya dəyər qoyur. ef strinq, dəyişənin dəyərini cümləyə yerləşdirir. Qutunun dəyəri dəyişə bilər, ada isə, boşluq, və əvvəldə rəqəm olmaz.

RU: Итог: переменная — это коробка с именем. Знак равенства кладёт в коробку значение. F-строка вставляет значение переменной в предложение. Значение может меняться, а в имени не бывает пробелов и цифры в начале.

EN: Summary: a variable is a box with a name. The equals sign puts a value in the box. An f-string puts the variable's value into a sentence. The value can change, and a name can't have spaces or start with a digit.

## s15  (~2:50)
Screen: Title card: Növbəti: input()

**AZ:** Missiyaları saytda tamamla. Növbəti dərsdə proqramın səninlə danışacaq: input ilə istifadəçidən məlumat almağı öyrənəcəyik. Görüşənədək!

Say: Missiyaları saytda tamamla. Növbəti dərsdə, proqramın səninlə danışacaq: input ilə, istifadəçidən məlumat almağı öyrənəcəyik. Görüşənədək!

RU: Выполни миссии на сайте. На следующем уроке твоя программа заговорит с тобой: научимся получать данные от пользователя с помощью input. До встречи!

EN: Do the missions on the site. In the next lesson your program will talk with you: we'll learn to get information from the user with input. See you!
