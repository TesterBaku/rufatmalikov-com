# Python Kursu, 03 Təkrarla, Dərs 10

Lesson page: https://rufatmalikov.com/az/python/03-repeat/for-loops/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 2:44 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: for dövrü

**AZ:** Salam! «Salam» sözünü yüz dəfə çap etmək lazımdırsa, yüz dənə print yazacaqsan? Yox! Bunun üçün dövr var. Bu gün kompüterin super-gücünü öyrənirik: eyni işi yorulmadan təkrarlamaq.

Say: Salam! Salam sözünü yüz dəfə çap etmək lazımdırsa, yüz dənə print yazacaqsan? Yox! Bunun üçün dövr var. Bu gün, kompüterin super-gücünü öyrənirik: eyni işi yorulmadan təkrarlamaq.

RU: Привет! Если нужно напечатать слово «Salam» сто раз, ты напишешь сто строк print? Нет! Для этого есть цикл. Сегодня изучаем суперсилу компьютера: повторять одну и ту же работу без устали.

EN: Hi! If you need to print the word "Salam" a hundred times, are you going to write a hundred print lines? No way! That's what a loop is for. Today we learn the computer's superpower: repeating the same work without getting tired.

## s02  (~0:14)
Screen: Bullet list: Modul 03: Təkrarla

**AZ:** Dövr, ingiliscə loop, eyni sətirləri təkrar-təkrar işə salır. Bu modulun üç dərsində proqramına təkrarlamağı öyrədəcəksən: for və range, dövrlə hesablamalar, sonra while.

Say: Dövr, ingiliscə lup, eyni sətirləri təkrar-təkrar işə salır. Bu modulun üç dərsində, proqramına təkrarlamağı öyrədəcəksən: for və reync, dövrlə hesablamalar, sonra vayl.

RU: Цикл, по-английски loop, запускает одни и те же строки снова и снова. За три урока этого модуля ты научишь программу повторять: for и range, вычисления в цикле, а потом while.

EN: A loop runs the same lines again and again. In this module's three lessons you'll teach your program to repeat: for and range, calculating with loops, and then while.

## s03  (~0:27)
Screen: Playground: for.py → outputs/for.txt (run)

**AZ:** Səhifədəki ilk nümunə cəmi iki sətirdir. İşə salaq və nəticəyə baxaq: «Salam!» beş dəfə çap edildi.

Say: Səhifədəki ilk nümunə, cəmi iki sətirdir. İşə salaq, və nəticəyə baxaq: Salam, beş dəfə çap edildi.

RU: Первый пример на странице — всего две строки. Запустим и посмотрим на результат: «Salam!» напечатано пять раз.

EN: The first example on the page is just two lines. Let's run it and look at the result: "Salam!" was printed five times.

## s04  (~0:36)
Screen: Playground: for.py → outputs/for.txt (held)

**AZ:** Belə oxunur: beş dəfə təkrarla, «Salam» çap et. Girinti qaydası burada da işləyir: dövrün içindəki sətirlər dörd boşluq içəridədir. Sonda iki nöqtəni də unutma.

Say: Belə oxunur: beş dəfə təkrarla, Salam çap et. Girinti qaydası burada da işləyir: dövrün içindəki sətirlər, dörd boşluq içəridədir. Sonda, iki nöqtəni də unutma.

RU: Читается так: повтори пять раз — напечатай «Salam». Правило отступа работает и здесь: строки внутри цикла сдвинуты на четыре пробела. И не забудь двоеточие в конце.

EN: It reads: repeat five times, print "Salam". The indentation rule works here too: the lines inside the loop are four spaces in. And don't forget the colon at the end.

## s05  (~0:49)
Screen: Playground: sayqac.py → outputs/sayqac.txt (typed, run)

**AZ:** Bəs i nədir? i adi dəyişəndir və hər təkrarda dəyəri dəyişir. Gəl onu da çap edək.

Say: Bəs, ay nədir? ay adi dəyişəndir, və hər təkrarda dəyəri dəyişir. Gəl onu da çap edək.

RU: А что такое i? i — обычная переменная, и на каждом повторе её значение меняется. Давай напечатаем и её.

EN: So what is i? i is an ordinary variable, and its value changes on every repeat. Let's print it too.

## s06  (~0:56)
Screen: Playground: sayqac.py → outputs/sayqac.txt (held)

**AZ:** Gözlədiyin kimi deyil, hə? Sıfırdan başladı və dörddə bitdi! Proqramçılar sıfırdan saymağı sevir. range(5) sıfır, bir, iki, üç, dörd deməkdir: cəmi beş ədəd, amma sıfırdan.

Say: Gözlədiyin kimi deyil, hə? Sıfırdan başladı, və dörddə bitdi! Proqramçılar sıfırdan saymağı sevir. reync beş, sıfır, bir, iki, üç, dörd deməkdir: cəmi beş ədəd, amma sıfırdan.

RU: Не то, что ты ожидал, да? Начал с нуля и закончил на четырёх! Программисты любят считать с нуля. range(5) — это ноль, один, два, три, четыре: всего пять чисел, но с нуля.

EN: Not what you expected, right? It started at zero and ended at four! Programmers love counting from zero. range(5) means zero, one, two, three, four: five numbers in total, but starting at zero.

## s07  (~1:10)
Screen: Table: range-in iki forması

**AZ:** range-in iki forması var. Bir ədəd yazsan, sıfırdan başlayır. İki ədəd yazsan, birincisi başlanğıcdır, ikincisi sondur. Amma diqqət: son ədəd daxil deyil!

Say: reyncin iki forması var. Bir ədəd yazsan, sıfırdan başlayır. İki ədəd yazsan, birincisi başlanğıcdır, ikincisi sondur. Amma diqqət: son ədəd, daxil deyil!

RU: У range две формы. Если написать одно число, счёт идёт с нуля. Если два, первое — начало, второе — конец. Но внимание: последнее число не входит!

EN: range has two forms. With one number, it starts at zero. With two numbers, the first is the start and the second is the end. But careful: the last number is not included!

## s08  (~1:22)
Screen: Playground: range.py → outputs/range.txt (typed, run)

**AZ:** Yoxlayaq: range(1, 6) yazırıq və işə salırıq. Bu dəfə addımlar birdən başlayır.

Say: Yoxlayaq: reync, bir, altı, yazırıq və işə salırıq. Bu dəfə, addımlar birdən başlayır.

RU: Проверим: пишем range(1, 6) и запускаем. На этот раз шаги начинаются с единицы.

EN: Let's check: we write range(1, 6) and run it. This time the steps start at one.

## s09  (~1:30)
Screen: Playground: range.py → outputs/range.txt (held)

**AZ:** Birdən beşə qədər çap edildi. Altı daxil deyil! Birdən ona qədər lazımdırsa, range(1, 11) yazmalısan.

Say: Birdən beşə qədər çap edildi. Altı, daxil deyil! Birdən ona qədər lazımdırsa, reync, bir, on bir, yazmalısan.

RU: Напечатано от одного до пяти. Шесть не входит! Если нужно от одного до десяти, пиши range(1, 11).

EN: It printed one to five. Six isn't included! If you need one to ten, you have to write range(1, 11).

## s10  (~1:39)
Screen: Code: tekrar_masini.py (held)

**AZ:** İndi missiyalar. Birincisi, təkrar maşını: «Python əladır!» cümləsini on dəfə çap et. Amma print kodda yalnız bir dəfə yazılsın!

Say: İndi missiyalar. Birincisi, təkrar maşını: Paytan əladır, cümləsini on dəfə çap et. Amma, print kodda yalnız bir dəfə yazılsın!

RU: Теперь миссии. Первая, «Машина повторов»: напечатай фразу «Python əladır!» («Python классный!») десять раз. Но print в коде должен быть написан только один раз!

EN: Now the missions. The first, The repeat machine: print the sentence "Python əladır!" ("Python is great!") ten times. But print should appear in your code only once!

## s11  (~1:49)
Screen: Code: bir_on.py (held)

**AZ:** İkinci missiya: birdən ona qədər ədədləri sıra ilə çap et, hər biri öz sətrində. Diqqət: range-də son ədəd daxil deyil!

Say: İkinci missiya: birdən ona qədər ədədləri sıra ilə çap et, hər biri öz sətrində. Diqqət: reyncdə son ədəd, daxil deyil!

RU: Вторая миссия: напечатай числа от одного до десяти по порядку, каждое на своей строке. Внимание: в range последнее число не входит!

EN: Second mission: print the numbers from one to ten in order, each on its own line. Careful: in range, the last number is not included!

## s12  (~1:59)
Screen: Code: vurma_cedveli.py (held)

**AZ:** Üçüncü missiya, vurma cədvəli: müəllim bunu lövhəyə yazana qədər sən proqramla həll et. Beşin vurma cədvəli, birdən ona qədər, «5 x 3 = 15» formasında.

Say: Üçüncü missiya, vurma cədvəli: müəllim bunu lövhəyə yazana qədər, sən proqramla həll et. Beşin vurma cədvəli, birdən ona qədər, beş vur üç, bərabərdir on beş, formasında.

RU: Третья миссия, «Таблица умножения»: реши её программой, пока учитель пишет на доске. Таблица умножения на пять, от одного до десяти, в виде «5 x 3 = 15».

EN: Third mission, Times table: solve it with code before the teacher finishes writing it on the board. The 5 times table, from one to ten, in the form "5 x 3 = 15".

## s13  (~2:12)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: for ilə eyni işi istədiyin qədər təkrarlayırsan. Dövrün içi dörd boşluq girintilidir. i hər təkrarda dəyişən sayğacdır. range(5) sıfırdan dördə qədər sayır, range(1, 6) isə birdən beşə: son ədəd daxil deyil.

Say: Xülasə: for ilə, eyni işi istədiyin qədər təkrarlayırsan. Dövrün içi, dörd boşluq girintilidir. ay, hər təkrarda dəyişən sayğacdır. reync beş, sıfırdan dördə qədər sayır. reync, bir, altı isə, birdən beşə: son ədəd daxil deyil.

RU: Итог: с for повторяешь одну работу сколько угодно раз. Тело цикла с отступом в четыре пробела. i — счётчик, который меняется на каждом повторе. range(5) считает от нуля до четырёх, а range(1, 6) — от одного до пяти: последнее число не входит.

EN: Summary: with for you repeat the same work as many times as you like. The loop body is indented four spaces. i is a counter that changes on every repeat. range(5) counts from zero to four, and range(1, 6) from one to five: the last number isn't included.

## s14  (~2:30)
Screen: Title card: Növbəti: Dövrlə hesabla

**AZ:** Saytda missiyaları tamamla. Növbəti dərsdə dövr və dəyişəni birləşdiririk: birdən yüzə qədər ədədlərin cəmini bir saniyəyə hesablayacağıq, balaca Qauss kimi. Görüşənədək!

Say: Saytda missiyaları tamamla. Növbəti dərsdə, dövr və dəyişəni birləşdiririk: birdən yüzə qədər ədədlərin cəmini, bir saniyəyə hesablayacağıq, balaca Qauss kimi. Görüşənədək!

RU: Выполни миссии на сайте. На следующем уроке объединим цикл и переменную: посчитаем сумму чисел от одного до ста за секунду, как маленький Гаусс. До встречи!

EN: Do the missions on the site. In the next lesson we combine a loop and a variable: we'll add up the numbers from one to a hundred in a second, like little Gauss. See you!
