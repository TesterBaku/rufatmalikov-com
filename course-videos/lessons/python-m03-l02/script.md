# Python Kursu, 03 Təkrarla, Dərs 11

Lesson page: https://rufatmalikov.com/az/python/03-repeat/counting-with-loops/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 2:58 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Dövrlə hesabla

**AZ:** Salam! Müəllim balaca Karl Qaussa tapşırıq verir: «birdən yüzə qədər bütün ədədləri topla», uşaq uzun müddət başını qatsın deyə. Qauss cavabı bir neçə saniyəyə tapır. Sənin isə Python-un var!

Say: Salam! Müəllim, balaca Karl Qaussa tapşırıq verir: birdən yüzə qədər bütün ədədləri topla, uşaq uzun müddət başını qatsın deyə. Qauss cavabı, bir neçə saniyəyə tapır. Sənin isə, Paytanun var!

RU: Привет! Учитель даёт маленькому Карлу Гауссу задание: «сложи все числа от одного до ста», чтобы занять его надолго. Гаусс находит ответ за несколько секунд. А у тебя есть Python!

EN: Hi! A teacher gives young Carl Gauss a task: "add up all the numbers from one to a hundred", to keep the kid busy for a long while. Gauss finds the answer in a few seconds. And you have Python!

## s02  (~0:15)
Screen: Bullet list: Fənd: toplayıcı dəyişən

**AZ:** Fənd belədir: dövrdən əvvəl toplayıcı dəyişən yarat, cem bərabərdir sıfır. Dövrün içində hər ədədi onun üstünə gəl. Dövr bitəndən sonra cavabı çap et.

Say: Fənd belədir: dövrdən əvvəl, toplayıcı dəyişən yarat, cem bərabərdir sıfır. Dövrün içində, hər ədədi onun üstünə gəl. Dövr bitəndən sonra, cavabı çap et.

RU: Приём такой: перед циклом создай переменную-накопитель, cem («сумма») равно нулю. Внутри цикла прибавляй к ней каждое число. Когда цикл закончится, выведи ответ.

EN: Here's the trick: before the loop, create an accumulator variable, cem ("sum") equals zero. Inside the loop, add each number to it. After the loop ends, print the answer.

## s03  (~0:27)
Screen: Playground: qauss.py → outputs/qauss.txt (run)

**AZ:** Səhifədəki kod budur: range(1, 101), çünki son ədəd daxil deyil. İşə salırıq və cavab bir anda gəlir: beş min əlli.

Say: Səhifədəki kod budur: reync, bir, yüz bir, çünki son ədəd daxil deyil. İşə salırıq, və cavab bir anda gəlir: beş min əlli.

RU: Вот код со страницы: range(1, 101), потому что последнее число не входит. Запускаем, и ответ приходит мгновенно: пять тысяч пятьдесят.

EN: Here's the code from the page: range(1, 101), because the last number isn't included. We run it, and the answer comes instantly: five thousand and fifty.

## s04  (~0:37)
Screen: Playground: qauss.py → outputs/qauss.txt (held)

**AZ:** Necə işlədi? Əvvəl cem sıfırdır. Sonra sıfır üstəgəl bir, bir olur. Bir üstəgəl iki, üç olur. Üç üstəgəl üç, altı. Və belə, yüzə qədər.

Say: Necə işlədi? Əvvəl, cem sıfırdır. Sonra, sıfır üstəgəl bir, bir olur. Bir üstəgəl iki, üç olur. Üç üstəgəl üç, altı. Və belə, yüzə qədər.

RU: Как это сработало? Сначала cem равно нулю. Потом ноль плюс один — один. Один плюс два — три. Три плюс три — шесть. И так до ста.

EN: How did it work? At first cem is zero. Then zero plus one makes one. One plus two makes three. Three plus three, six. And so on, up to a hundred.

## s05  (~0:48)
Screen: Bullet list: Toplayıcı (accumulator)

**AZ:** Bu üsulun adı toplayıcıdır, ingiliscə accumulator. Proqramlaşdırmada hər yerdə qarşına çıxacaq: xal toplamaq, pul saymaq, orta qiymət hesablamaq.

Say: Bu üsulun adı, toplayıcıdır, ingiliscə əkyumuleytər. Proqramlaşdırmada hər yerdə qarşına çıxacaq: xal toplamaq, pul saymaq, orta qiymət hesablamaq.

RU: Этот приём называется накопителем, по-английски accumulator. В программировании он будет встречаться везде: подсчёт очков, подсчёт денег, вычисление среднего.

EN: This technique is called the accumulator. You'll run into it everywhere in programming: tallying points, counting money, calculating an average.

## s06  (~1:00)
Screen: Playground: qauss_qisa.py → outputs/qauss_qisa.txt (typed, run)

**AZ:** Yeri gəlmişkən, cem = cem + i üçün qısayol var: cem += i. Eyni şeydir, sadəcə qısadır. Cavab yenə beş min əllidir.

Say: Yeri gəlmişkən, cem bərabərdir cem üstəgəl ay, üçün qısayol var: cem, üstəgəl bərabər, ay. Eyni şeydir, sadəcə qısadır. Cavab yenə, beş min əllidir.

RU: Кстати, для cem = cem + i есть сокращение: cem += i. Это то же самое, просто короче. Ответ снова пять тысяч пятьдесят.

EN: By the way, there's a shortcut for cem = cem + i: cem += i. Same thing, just shorter. The answer is still five thousand and fifty.

## s07  (~1:12)
Screen: Playground: cut.py → outputs/cut.txt (run)

**AZ:** Modul iki ilə Modul üç görüşür: dövrün içinə if qoymaq olar. Məsələn, birdən ona qədər yalnız cüt ədədləri çap edək. Qalıq sıfırdırsa, ədəd cütdür.

Say: Modul iki ilə, Modul üç görüşür: dövrün içinə if qoymaq olar. Məsələn, birdən ona qədər, yalnız cüt ədədləri çap edək. Qalıq sıfırdırsa, ədəd cütdür.

RU: Модуль два встречается с модулем три: внутрь цикла можно поставить if. Например, напечатаем только чётные числа от одного до десяти. Если остаток равен нулю, число чётное.

EN: Module two meets Module three: you can put an if inside a loop. For example, let's print only the even numbers from one to ten. If the remainder is zero, the number is even.

## s08  (~1:24)
Screen: Playground: cut.py → outputs/cut.txt (held)

**AZ:** İkiqat girintiyə bax: if dövrün içindədir, dörd boşluq. print isə if-in içindədir, səkkiz boşluq. Ona görə print yalnız şərt doğru olanda işləyir.

Say: İkiqat girintiyə bax: if, dövrün içindədir, dörd boşluq. print isə, ifin içindədir, səkkiz boşluq. Ona görə, print yalnız şərt doğru olanda işləyir.

RU: Посмотри на двойной отступ: if внутри цикла — четыре пробела. А print внутри if — восемь пробелов. Поэтому print срабатывает только когда условие истинно.

EN: Look at the double indentation: if is inside the loop, four spaces. And print is inside the if, eight spaces. That's why print only runs when the condition is true.

## s09  (~1:36)
Screen: Playground: herf.py → outputs/herf.txt (run)

**AZ:** for təkcə ədədlərlə işləmir. O, mətnin hərflərini də bir-bir gəzə bilir. «Salam» sözünü götürək və işə salaq.

Say: for, təkcə ədədlərlə işləmir. O, mətnin hərflərini də, bir-bir gəzə bilir. Salam sözünü götürək, və işə salaq.

RU: for работает не только с числами. Он может по одной перебирать и буквы текста. Возьмём слово «Salam» и запустим.

EN: for doesn't only work with numbers. It can also walk through the letters of a text one by one. Let's take the word "Salam" and run it.

## s10  (~1:45)
Screen: Playground: herf.py → outputs/herf.txt (held)

**AZ:** Hər təkrarda herf dəyişəni növbəti hərfi alır: S, a, l, a, m. Beş hərf, beş təkrar. Burada range lazım olmadı.

Say: Hər təkrarda, herf dəyişəni, növbəti hərfi alır: Es, a, el, a, em. Beş hərf, beş təkrar. Burada reync lazım olmadı.

RU: На каждом повторе переменная herf («буква») получает следующую букву: S, a, l, a, m. Пять букв — пять повторов. Здесь range не понадобился.

EN: On every repeat, the variable herf ("letter") gets the next letter: S, a, l, a, m. Five letters, five repeats. No range needed here.

## s11  (~1:55)
Screen: Code: qauss_ol.py (held)

**AZ:** İndi missiyalar. Birincisi, Qauss ol: birdən yüzə qədər bütün ədədlərin cəmini hesablat. Qaussun cavabı beş min əlli idi, sənin proqramınki də elə olmalıdır!

Say: İndi missiyalar. Birincisi, Qauss ol: birdən yüzə qədər bütün ədədlərin cəmini hesablat. Qaussun cavabı beş min əlli idi, sənin proqramınki də elə olmalıdır!

RU: Теперь миссии. Первая, «Будь Гауссом»: посчитай сумму всех чисел от одного до ста. У Гаусса вышло пять тысяч пятьдесят, у твоей программы должно выйти так же!

EN: Now the missions. The first, Be Gauss: calculate the sum of all the numbers from one to a hundred. Gauss's answer was five thousand and fifty, and your program's should be too!

## s12  (~2:07)
Screen: Code: cutlerin_cemi.py (held)

**AZ:** İkinci missiya: birdən əlliyə qədər yalnız cüt ədədlərin cəmini tap. Dövr, şərt və toplayıcı: üç silahın birləşməsi!

Say: İkinci missiya: birdən əlliyə qədər, yalnız cüt ədədlərin cəmini tap. Dövr, şərt, və toplayıcı: üç silahın birləşməsi!

RU: Вторая миссия: найди сумму только чётных чисел от одного до пятидесяти. Цикл, условие и накопитель: три оружия вместе!

EN: Second mission: find the sum of only the even numbers from one to fifty. Loop, condition and accumulator: three weapons combined!

## s13  (~2:17)
Screen: Code: piramida.py (held)

**AZ:** Üçüncü missiya, ulduz piramidası: Modul birdəki ulduz vur i fəndini dövrlə birləşdir. Bir ulduzdan beş ulduza qədər böyüyən piramida çap et.

Say: Üçüncü missiya, ulduz piramidası: Modul birdəki, ulduz vur ay, fəndini dövrlə birləşdir. Bir ulduzdan beş ulduza qədər böyüyən piramida çap et.

RU: Третья миссия, «Звёздная пирамида»: соедини приём «звёздочка умножить на i» из модуля один с циклом. Напечатай пирамиду, которая растёт от одной звезды до пяти.

EN: Third mission, Star pyramid: combine the "star times i" trick from Module one with a loop. Print a pyramid that grows from one star to five.

## s14  (~2:29)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: toplayıcı dəyişəni dövrdən əvvəl yarat, dövrün içində üstünə gəl. cem += i qısa yazılışdır. Dövrün içinə if qoya bilərsən, girinti ikiqat olur. for mətnin hərflərini də gəzir.

Say: Xülasə: toplayıcı dəyişəni dövrdən əvvəl yarat, dövrün içində üstünə gəl. Cem, üstəgəl bərabər, ay, qısa yazılışdır. Dövrün içinə if qoya bilərsən, girinti ikiqat olur. for, mətnin hərflərini də gəzir.

RU: Итог: накопитель создавай до цикла, внутри цикла прибавляй к нему. cem += i — короткая запись. Внутрь цикла можно поставить if, отступ тогда двойной. for перебирает и буквы текста.

EN: Summary: create the accumulator before the loop, and add to it inside the loop. cem += i is the short way to write it. You can put an if inside a loop, with a double indentation. for walks through the letters of a text too.

## s15  (~2:45)
Screen: Title card: Növbəti: while dövrü

**AZ:** Saytda missiyaları tamamla. Növbəti dərsdə while ilə tanış olacaqsan: «nə qədər ki belədir, təkrarla». Və məşhur sonsuz dövr tələsi ilə üz-üzə gələcəksən. Görüşənədək!

Say: Saytda missiyaları tamamla. Növbəti dərsdə, vayl ilə tanış olacaqsan: nə qədər ki belədir, təkrarla. Və məşhur, sonsuz dövr tələsi ilə üz-üzə gələcəksən. Görüşənədək!

RU: Выполни миссии на сайте. На следующем уроке познакомишься с while: «пока это так, повторяй». И столкнёшься с известной ловушкой бесконечного цикла. До встречи!

EN: Do the missions on the site. In the next lesson you'll meet while: "as long as this is true, repeat". And you'll come face to face with the famous infinite-loop trap. See you!
