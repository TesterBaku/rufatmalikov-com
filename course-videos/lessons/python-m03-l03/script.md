# Python Kursu, 03 Təkrarla, Dərs 12

Lesson page: https://rufatmalikov.com/az/python/03-repeat/while-loops/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 2:48 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: while dövrü

**AZ:** Salam! for neçə dəfə təkrarlayacağını əvvəlcədən bilir. Bəs bilmirsənsə? Oyunda «düz cavab tapılana qədər soruş»: neçə dəfə olacaq, heç kim bilmir. Bunun üçün while var.

Say: Salam! for, neçə dəfə təkrarlayacağını əvvəlcədən bilir. Bəs, bilmirsənsə? Oyunda, düz cavab tapılana qədər soruş: neçə dəfə olacaq, heç kim bilmir. Bunun üçün, vayl var.

RU: Привет! for заранее знает, сколько раз повторять. А если ты не знаешь? В игре «спрашивай, пока не найдётся верный ответ» — сколько раз это будет, никто не знает. Для этого есть while.

EN: Hi! for knows in advance how many times it will repeat. But what if you don't know? In a game, "keep asking until the right answer is found": nobody knows how many times that will be. That's what while is for.

## s02  (~0:13)
Screen: Table: for və while

**AZ:** while belə oxunur: «nə qədər ki şərt doğrudur, təkrarla». Şərt yanlış olan kimi dövr dayanır və proqram növbəti sətrə keçir.

Say: vayl belə oxunur: nə qədər ki şərt doğrudur, təkrarla. Şərt yanlış olan kimi, dövr dayanır, və proqram növbəti sətrə keçir.

RU: while читается так: «пока условие истинно, повторяй». Как только условие становится ложным, цикл останавливается, и программа переходит к следующей строке.

EN: while reads like this: "as long as the condition is true, repeat". As soon as the condition becomes false, the loop stops and the program moves on to the next line.

## s03  (~0:23)
Screen: Playground: while.py → outputs/while.txt (typed, run)

**AZ:** Səhifədəki nümunə beşə qədər sayır. Biz bu dəfə dördə qədər sayaq və işə salaq. Sayğac birdən başlayır, hər təkrarda bir artır.

Say: Səhifədəki nümunə, beşə qədər sayır. Biz bu dəfə, dördə qədər sayaq, və işə salaq. Sayğac birdən başlayır, hər təkrarda, bir artır.

RU: Пример на странице считает до пяти. А мы на этот раз посчитаем до четырёх и запустим. Счётчик начинается с единицы и на каждом повторе растёт на один.

EN: The example on the page counts to five. This time let's count to four and run it. The counter starts at one and grows by one on every repeat.

## s04  (~0:34)
Screen: Playground: while.py → outputs/while.txt (held)

**AZ:** while-ın üç vacib hissəsi var. Birincisi, başlanğıc: i bərabərdir bir. Sayğac dövrdən əvvəl yaradılır.

Say: vaylın, üç vacib hissəsi var. Birincisi, başlanğıc: ay bərabərdir bir. Sayğac, dövrdən əvvəl yaradılır.

RU: У while три важные части. Первая — начало: i равно одному. Счётчик создаётся перед циклом.

EN: while has three essential parts. The first, the start: i equals one. The counter is created before the loop.

## s05  (~0:42)
Screen: Playground: while.py → outputs/while.txt (held)

**AZ:** İkincisi, şərt: i dörddən kiçik və ya bərabərdirmi? Bu sual hər təkrardan əvvəl yoxlanılır. i beş olanda cavab «yox» olur və dövr bitir.

Say: İkincisi, şərt: ay, dörddən kiçik və ya bərabərdirmi? Bu sual, hər təkrardan əvvəl yoxlanılır. ay beş olanda, cavab, yox, olur, və dövr bitir.

RU: Вторая — условие: i меньше или равно четырём? Этот вопрос проверяется перед каждым повтором. Когда i становится пять, ответ «нет», и цикл заканчивается.

EN: The second, the condition: is i less than or equal to four? This question is checked before every repeat. When i becomes five, the answer is "no" and the loop ends.

## s06  (~0:54)
Screen: Playground: while.py → outputs/while.txt (held)

**AZ:** Üçüncüsü, dəyişiklik: i bərabərdir i üstəgəl bir. Sayğac irəliləyir, yoxsa şərt heç vaxt yanlış olmaz! Dövr bitəndən sonra isə «Bitdi!» çap edildi.

Say: Üçüncüsü, dəyişiklik: ay bərabərdir, ay üstəgəl bir. Sayğac irəliləyir, yoxsa, şərt heç vaxt yanlış olmaz! Dövr bitəndən sonra isə, Bitdi, çap edildi.

RU: Третья — изменение: i равно i плюс один. Счётчик движется вперёд, иначе условие никогда не станет ложным! А после окончания цикла напечаталось «Bitdi!» («Готово!»).

EN: The third, the change: i equals i plus one. The counter moves forward, otherwise the condition would never become false! And after the loop ended, "Bitdi!" ("Done!") was printed.

## s07  (~1:06)
Screen: Code: sonsuz.py (typed)

**AZ:** Bəs üçüncü hissəni unutsan nə olar? Səhifədəki bu nümunədə i-ni artırmağı «unutmuşuq». Şərt həmişə doğru qalır və dövr heç vaxt bitmir.

Say: Bəs, üçüncü hissəni unutsan nə olar? Səhifədəki bu nümunədə, ayni artırmağı, unutmuşuq. Şərt həmişə doğru qalır, və dövr heç vaxt bitmir.

RU: А что будет, если забыть третью часть? В этом примере со страницы мы «забыли» увеличить i. Условие всегда остаётся истинным, и цикл никогда не заканчивается.

EN: And what happens if you forget the third part? In this example from the page, we "forgot" to increase i. The condition stays true forever and the loop never ends.

## s08  (~1:17)
Screen: Bullet list: Sonsuz dövr

**AZ:** Qorxma, səhifədə yoxlaya bilərsən: kod meydançası belə proqramı beş saniyədən sonra özü dayandırır. Amma öz kompüterində belə proqram əbədi işləyərdi.

Say: Qorxma, səhifədə yoxlaya bilərsən: kod meydançası, belə proqramı, beş saniyədən sonra özü dayandırır. Amma, öz kompüterində, belə proqram əbədi işləyərdi.

RU: Не бойся, можешь проверить на странице: площадка для кода сама останавливает такую программу через пять секунд. Но на твоём компьютере такая программа работала бы вечно.

EN: Don't worry, you can try it on the page: the code playground stops a program like this on its own after five seconds. But on your own computer it would run forever.

## s09  (~1:30)
Screen: Code: sonsuz.py (held)

**AZ:** i heç vaxt beşi keçmir, çünki onu artıran yoxdur. Ona görə while yazanda həmişə özündən soruş: bu dövr nə vaxtsa bitəcək?

Say: ay, heç vaxt beşi keçmir, çünki onu artıran yoxdur. Ona görə, vayl yazanda, həmişə özündən soruş: bu dövr, nə vaxtsa bitəcək?

RU: i никогда не превысит пять, потому что его никто не увеличивает. Поэтому, когда пишешь while, всегда спрашивай себя: закончится ли когда-нибудь этот цикл?

EN: i never gets past five, because nothing increases it. So whenever you write a while, always ask yourself: will this loop ever end?

## s10  (~1:40)
Screen: Code: geri_say.py (held)

**AZ:** İndi missiyalar. Birincisi, raket buraxılışı: while ilə beşdən birə geri say, dövr bitəndən sonra «Start!» çap et.

Say: İndi missiyalar. Birincisi, raket buraxılışı: vayl ilə, beşdən birə geri say. Dövr bitəndən sonra, start, çap et.

RU: Теперь миссии. Первая, запуск ракеты: с помощью while посчитай назад от пяти до одного, а после цикла напечатай «Start!».

EN: Now the missions. The first, a rocket launch: use while to count down from five to one, and after the loop, print "Start!".

## s11  (~1:49)
Screen: Code: ikiqat.py (held)

**AZ:** İkinci missiya: birdən başla, hər dəfə ikiyə vur: bir, iki, dörd, səkkiz... Mini keçən ilk ədədi tap. Tanış rəqəm çıxacaq!

Say: İkinci missiya: birdən başla, hər dəfə ikiyə vur: bir, iki, dörd, səkkiz... Mini keçən, ilk ədədi tap. Tanış rəqəm çıxacaq!

RU: Вторая миссия: начни с единицы и каждый раз умножай на два: один, два, четыре, восемь... Найди первое число больше тысячи. Получится знакомое число!

EN: Second mission: start at one and multiply by two each time: one, two, four, eight... Find the first number that passes a thousand. A familiar number will pop up!

## s12  (~1:59)
Screen: Playground: ededi_tap.py → outputs/ededi_tap.txt (run)

**AZ:** Üçüncü missiya, ilk əsl oyunun! Gizli ədəd yeddidir. Oyunçu tapana qədər while soruşmağa davam etsin, tapanda «Tapdın!» desin. Daxiletmələrdə oyunçunun üç cəhdi hazırdır: beş, doqquz, yeddi.

Say: Üçüncü missiya, ilk əsl oyunun! Gizli ədəd yeddidir. Oyunçu tapana qədər, vayl soruşmağa davam etsin. Tapanda, Tapdın, desin. Daxiletmələrdə, oyunçunun üç cəhdi hazırdır: beş, doqquz, yeddi.

RU: Третья миссия — твоя первая настоящая игра! Загаданное число — семь. Пусть while продолжает спрашивать, пока игрок не угадает, а потом скажет «Tapdın!» («Угадал!»). Во вводе уже есть три попытки игрока: пять, девять, семь.

EN: Third mission, your first real game! The secret number is seven. Keep asking with while until the player guesses it, then say "Tapdın!" ("You got it!"). Three of the player's tries are ready in the inputs: five, nine, seven.

## s13  (~2:14)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: while şərt doğru olduqca təkrarlayır. Üç hissəni unutma: dövrdən əvvəl başlanğıc, hər təkrardan əvvəl yoxlanan şərt, və sayğacı irəlilədən dəyişiklik. Yoxsa sonsuz dövrə düşəcəksən.

Say: Xülasə: vayl, şərt doğru olduqca təkrarlayır. Üç hissəni unutma: dövrdən əvvəl başlanğıc, hər təkrardan əvvəl yoxlanan şərt, və sayğacı irəlilədən dəyişiklik. Yoxsa, sonsuz dövrə düşəcəksən.

RU: Итог: while повторяет, пока условие истинно. Не забывай три части: начало перед циклом, условие, которое проверяется перед каждым повтором, и изменение, которое двигает счётчик. Иначе попадёшь в бесконечный цикл.

EN: Summary: while repeats as long as the condition is true. Don't forget the three parts: the start before the loop, the condition checked before every repeat, and the change that moves the counter. Otherwise you'll fall into an infinite loop.

## s14  (~2:30)
Screen: Title card: Növbəti: Siyahılar (list)

**AZ:** Bu modulu bitirdin və artıq əsl oyun da yazmısan! Missiyaları tamamla və «Təkrarla» nişanını qazan. Növbəti modulda proqramına bütöv siyahılar verəcəyik: list və dict ilə yüzlərlə məlumatı bir yerdə saxlamaq. Görüşənədək!

Say: Bu modulu bitirdin, və artıq əsl oyun da yazmısan! Missiyaları tamamla, və, Təkrarla, nişanını qazan. Növbəti modulda, proqramına bütöv siyahılar verəcəyik: list və dikt ilə, yüzlərlə məlumatı bir yerdə saxlamaq. Görüşənədək!

RU: Ты закончил этот модуль и уже написал настоящую игру! Выполни миссии и получи значок «Təkrarla» («Повторяй»). В следующем модуле дадим программе целые списки: с list и dict можно хранить сотни данных в одном месте. До встречи!

EN: You finished this module, and you've even written a real game! Do the missions and earn the "Təkrarla" ("Repeat") badge. In the next module we'll give your program whole lists: list and dict for keeping hundreds of pieces of data in one place. See you!
