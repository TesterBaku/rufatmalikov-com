# Python Kursu, 02 Qərar ver, Dərs 8

Lesson page: https://rufatmalikov.com/az/python/02-make-decisions/comparisons-and-elif/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 2:54 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Müqayisə və elif

**AZ:** Salam! Keçən dərsdə «böyük və ya bərabər» və «bərabərdir» operatorlarını gördün. Bu gün bütün müqayisə operatorlarını tanıyacaqsan, sonra da elif ilə ikidən çox yol arasında seçim edəcəksən.

Say: Salam! Keçən dərsdə, böyük və ya bərabər, və, bərabərdir, operatorlarını gördün. Bu gün bütün müqayisə operatorlarını tanıyacaqsan, sonra da elif ilə, ikidən çox yol arasında seçim edəcəksən.

RU: Привет! На прошлом уроке ты видел операторы «больше или равно» и «равно». Сегодня познакомишься со всеми операторами сравнения, а потом с помощью elif будешь выбирать между больше чем двумя путями.

EN: Hi! Last lesson you saw the "greater than or equal" and "equal to" operators. Today you'll meet all the comparison operators, and then use elif to choose between more than two paths.

## s02  (~0:15)
Screen: Table: Müqayisə operatorları

**AZ:** Budur bütün dəst. İki bərabər işarəsi: bərabərdir. Nida və bərabər: bərabər deyil. Sonra böyükdür, kiçikdir, böyük və ya bərabər, kiçik və ya bərabər.

Say: Budur bütün dəst. İki bərabər işarəsi: bərabərdir. Nida və bərabər: bərabər deyil. Sonra, böyükdür, kiçikdir, böyük və ya bərabər, kiçik və ya bərabər.

RU: Вот весь набор. Два знака равенства: равно. Восклицательный знак и равно: не равно. Дальше больше, меньше, больше или равно, меньше или равно.

EN: Here's the whole set. Two equals signs: equal to. Exclamation mark and equals: not equal. Then greater than, less than, greater than or equal, less than or equal.

## s03  (~0:27)
Screen: Table: Nümunə və nəticə

**AZ:** Hər müqayisənin cavabı ya True, ya False olur. True doğru, False isə yanlış deməkdir. Məsələn, beş yeddidən böyükdürmü? Yox, False.

Say: Hər müqayisənin cavabı, ya tru, ya fols olur. tru doğru, fols isə yanlış deməkdir. Məsələn, beş yeddidən böyükdürmü? Yox, fols.

RU: Ответ любого сравнения — либо True, либо False. True значит «истина», False — «ложь». Например, пять больше семи? Нет, False.

EN: Every comparison answers either True or False. True means right, False means wrong. For example, is five greater than seven? No, False.

## s04  (~0:37)
Screen: Playground: muqayise.py → outputs/muqayise.txt (run)

**AZ:** True və False, Python-un «hə» və «yox»udur. Müqayisəni print-ə qoysan, cavabı birbaşa görərsən. İşə salaq.

Say: tru və fols, Paytanun, hə, və, yox, udur. Müqayisəni printə qoysan, cavabı birbaşa görərsən. İşə salaq.

RU: True и False — это «да» и «нет» Python. Если положить сравнение в print, сразу увидишь ответ. Запустим.

EN: True and False are Python's "yes" and "no". Put a comparison inside print and you'll see the answer directly. Let's run it.

## s05  (~0:46)
Screen: Playground: muqayise.py → outputs/muqayise.txt (held)

**AZ:** 10 > 5, on beşdən böyükdür: True. 3 == 7, üç yeddiyə bərabər deyil: False. Sonuncu sətrə bax: mətnləri də müqayisə etmək olar. «alma» «alma»ya bərabərdir, True.

Say: On, beşdən böyükdür: tru. Üç, yeddiyə bərabər deyil: fols. Sonuncu sətrə bax: mətnləri də müqayisə etmək olar. Alma, almaya bərabərdir, tru.

RU: Десять больше пяти: True. Три не равно семи: False. Посмотри на последнюю строку: тексты тоже можно сравнивать. «alma» равно «alma», True.

EN: Ten is greater than five: True. Three isn't equal to seven: False. Look at the last line: you can compare texts too. "alma" equals "alma", True.

## s06  (~0:57)
Screen: Bullet list: elif = else if

**AZ:** İki yol azlıq edəndə elif köməyə gəlir. Bu, else if-in qısasıdır: «yox, bəs belədirsə?». Python şərtləri yuxarıdan aşağı yoxlayır və ilk doğru şərtdə dayanır.

Say: İki yol azlıq edəndə, elif köməyə gəlir. Bu, els ifin qısasıdır: yox, bəs belədirsə? Paytan şərtləri yuxarıdan aşağı yoxlayır, və ilk doğru şərtdə dayanır.

RU: Когда двух путей мало, на помощь приходит elif. Это сокращение от else if: «нет, а если так?». Python проверяет условия сверху вниз и останавливается на первом истинном.

EN: When two paths aren't enough, elif comes to the rescue. It's short for else if: "no, but what about this?". Python checks the conditions top to bottom and stops at the first true one.

## s07  (~1:10)
Screen: Code: qiymet.py (held)

**AZ:** Səhifədəki nümunə: qiymət səksən beşdir. Doxsan və yuxarı «Əla», yetmiş və yuxarı «Yaxşı», əlli və yuxarı «Kafi», qalanı isə else-ə düşür. Bir if, iki elif və bir else: dörd yol.

Say: Səhifədəki nümunə: qiymət səksən beşdir. Doxsan və yuxarı, Əla. Yetmiş və yuxarı, Yaxşı. Əlli və yuxarı, Kafi. Qalanı isə, elsə düşür. Bir if, iki elif, və bir els: dörd yol.

RU: Пример со страницы: оценка восемьдесят пять. Девяносто и выше — «Əla» («Отлично»), семьдесят и выше — «Yaxşı» («Хорошо»), пятьдесят и выше — «Kafi» («Удовлетворительно»), остальное попадает в else. Один if, два elif и один else: четыре пути.

EN: The example on the page: the score is eighty-five. Ninety and up is "Əla" ("Excellent"), seventy and up "Yaxşı" ("Good"), fifty and up "Kafi" ("Pass"), and the rest falls to else. One if, two elifs and one else: four paths.

## s08  (~1:24)
Screen: Code: qiymet.py (held)

**AZ:** İşə salanda nə olur? Səksən beş doxsandan kiçikdir, birinci şərt yanlışdır. İkinci şərt doğrudur, ona görə «Yaxşı!» çap edilir. Python burada dayanır, qalan şərtlərə baxmır.

Say: İşə salanda nə olur? Səksən beş, doxsandan kiçikdir, birinci şərt yanlışdır. İkinci şərt doğrudur, ona görə, Yaxşı, çap edilir. Paytan burada dayanır, qalan şərtlərə baxmır.

RU: Что будет при запуске? Восемьдесят пять меньше девяноста, первое условие ложно. Второе истинно, поэтому печатается «Yaxşı!». Python останавливается здесь и остальные условия не смотрит.

EN: What happens when you run it? Eighty-five is less than ninety, so the first condition is false. The second one is true, so "Yaxşı!" is printed. Python stops there and doesn't look at the rest.

## s09  (~1:38)
Screen: Table: qiymet dəyişəndə

**AZ:** Qiyməti dəyişib dörd cavabın hamısını almağa çalış. Doxsan beş yazsan «Əla!», altmış yazsan «Kafi», otuz yazsan isə else işləyir. Səhifədə özün yoxla!

Say: Qiyməti dəyişib, dörd cavabın hamısını almağa çalış. Doxsan beş yazsan, Əla. Altmış yazsan, Kafi. Otuz yazsan isə, els işləyir. Səhifədə özün yoxla!

RU: Меняй оценку и попробуй получить все четыре ответа. Напишешь девяносто пять — «Əla!», шестьдесят — «Kafi», а тридцать — сработает else. Проверь сам на странице!

EN: Change the score and try to get all four answers. Write ninety-five and you get "Əla!", sixty gives "Kafi", and thirty makes else run. Try it yourself on the page!

## s10  (~1:50)
Screen: Code: dogru_yanlis.py (held)

**AZ:** İndi missiyalar. Birincisi: üç müqayisə yaz və print ilə nəticələrini çap et. Ən azı biri True, biri False olsun, üçüncüsü öz seçimindir.

Say: İndi missiyalar. Birincisi: üç müqayisə yaz, və print ilə nəticələrini çap et. Ən azı biri tru, biri fols olsun, üçüncüsü öz seçimindir.

RU: Теперь миссии. Первая: напиши три сравнения и выведи их результаты через print. Хотя бы одно True, одно False, третье — на твой выбор.

EN: Now the missions. The first: write three comparisons and print their results with print. At least one True, one False, and the third is your choice.

## s11  (~2:01)
Screen: Playground: hava.py → outputs/hava.txt (run)

**AZ:** İkinci missiya, hava məsləhətçisi: otuz dərəcə və yuxarı «isti», on beşdən iyirmi doqquza qədər «mülayim», on beşdən aşağı «soyuq». Daxiletmələrdə iyirmi iki var.

Say: İkinci missiya, hava məsləhətçisi: otuz dərəcə və yuxarı, isti. On beşdən iyirmi doqquza qədər, mülayim. On beşdən aşağı, soyuq. Daxiletmələrdə, iyirmi iki var.

RU: Вторая миссия, «Погодный советчик»: тридцать градусов и выше — «isti» («жарко»), от пятнадцати до двадцати девяти — «mülayim» («умеренно»), ниже пятнадцати — «soyuq» («холодно»). Во вводе двадцать два.

EN: Second mission, Weather advisor: thirty degrees and up is "isti" ("hot"), fifteen to twenty-nine is "mülayim" ("mild"), below fifteen is "soyuq" ("cold"). The input is twenty-two.

## s12  (~2:14)
Screen: Playground: tek_cut.py → outputs/tek_cut.txt (run)

**AZ:** Üçüncü missiyada köhnə dostumuz, qalıq operatoru qayıdır. Ədəd cütdürsə «cüt», təkdirsə «tək» çap et. İpucu: iki ilə bölünəndə qalıq sıfırdırsa, ədəd cütdür. Daxiletmələrdə yeddi var.

Say: Üçüncü missiyada, köhnə dostumuz, qalıq operatoru qayıdır. Ədəd cütdürsə, cüt. Təkdirsə, tək, çap et. İpucu: ikiyə bölünəndə qalıq sıfırdırsa, ədəd cütdür. Daxiletmələrdə, yeddi var.

RU: В третьей миссии возвращается наш старый друг, оператор остатка. Если число чётное, печатай «cüt», если нечётное — «tək». Подсказка: если остаток от деления на два равен нулю, число чётное. Во вводе семь.

EN: In the third mission our old friend, the remainder operator, is back. If the number is even print "cüt", if it's odd print "tək". Hint: if the remainder after dividing by two is zero, the number is even. The input is seven.

## s13  (~2:28)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: altı müqayisə operatoru var, hər birinin cavabı True və ya False olur. elif ilə ikidən çox yol qurursan. Python şərtləri yuxarıdan aşağı yoxlayır, ilk doğruda dayanır, heç biri doğru deyilsə else işləyir.

Say: Xülasə: altı müqayisə operatoru var, hər birinin cavabı tru və ya fols olur. elif ilə, ikidən çox yol qurursan. Paytan şərtləri yuxarıdan aşağı yoxlayır, ilk doğruda dayanır. Heç biri doğru deyilsə, els işləyir.

RU: Итог: есть шесть операторов сравнения, ответ каждого — True или False. С elif строишь больше двух путей. Python проверяет условия сверху вниз, останавливается на первом истинном, а если ни одно не истинно, срабатывает else.

EN: Summary: there are six comparison operators, and each answers True or False. With elif you build more than two paths. Python checks the conditions top to bottom and stops at the first true one; if none is true, else runs.

## s14  (~2:45)
Screen: Title card: Növbəti: və, və ya, deyil

**AZ:** Saytda missiyaları tamamla. Növbəti dərsdə bir neçə şərti birləşdirməyi öyrənəcəyik: and, or və not. Görüşənədək!

Say: Saytda missiyaları tamamla. Növbəti dərsdə, bir neçə şərti birləşdirməyi öyrənəcəyik: ənd, or və nat. Görüşənədək!

RU: Выполни миссии на сайте. На следующем уроке научимся объединять несколько условий: and, or и not. До встречи!

EN: Do the missions on the site. In the next lesson we'll learn to combine several conditions: and, or, and not. See you!
