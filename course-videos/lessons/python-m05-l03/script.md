# Python Kursu, 05 Funksiyalar, Dərs 19

Lesson page: https://rufatmalikov.com/az/python/05-functions/return/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 3:13 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: return — nəticəni qaytar

**AZ:** Salam! Bu dərsdə funksiya nəticəni təkcə çap etməyəcək, onu qaytaracaq. Onda nəticə ilə istədiyin kimi işləyə biləcəksən.

Say: Salam! Bu dərsdə, funksiya nəticəni təkcə çap etməyəcək, onu qaytaracaq. Onda nəticə ilə, istədiyin kimi işləyə biləcəksən.

RU: Привет! На этом уроке функция не просто напечатает результат, а вернёт его. Тогда с результатом можно будет работать как угодно.

EN: Hi! In this lesson the function won't just print the result, it will give it back. Then you can work with the result however you like.

## s02  (~0:10)
Screen: Bullet list: print çap edir və... itir

**AZ:** Keçən dərsdə kvadrat(4) nəticəni çap edirdi. Bəs nəticəni başqa hesablamada işlətmək istəsək? print ekrana yazır və nəticə itir. return isə nəticəni qaytarır: onu dəyişəndə saxlamaq, toplamaq, müqayisə etmək olar.

Say: Keçən dərsdə, kvadrat dörd, nəticəni çap edirdi. Bəs nəticəni başqa hesablamada işlətmək istəsək? print ekrana yazır, və nəticə itir. ritörn isə nəticəni qaytarır: onu dəyişəndə saxlamaq, toplamaq, müqayisə etmək olar.

RU: На прошлом уроке kvadrat(4) печатала результат. А если мы хотим использовать результат в другом вычислении? print пишет на экран, и результат пропадает. А return возвращает результат: его можно сохранить в переменной, сложить, сравнить.

EN: In the last lesson kvadrat(4) printed the result. But what if we want to use the result in another calculation? print writes to the screen and the result is gone. return gives the result back: you can store it in a variable, add it, compare it.

## s03  (~0:27)
Screen: Playground: topla.py → outputs/topla.txt (run)

**AZ:** Budur, səhifədəki nümunə: topla funksiyası. Kod hazırdır, işə salırıq. Nəticədə 7 və 33 gördük.

Say: Budur, səhifədəki nümunə: topla funksiyası. Kod hazırdır, işə salırıq. Nəticədə yeddi, və otuz üç gördük.

RU: Вот пример со страницы: функция topla. Код готов, запускаем. В результате видим 7 и 33.

EN: Here's the example from the page: the topla (add) function. The code is ready, let's run it. In the result we see 7 and 33.

## s04  (~0:36)
Screen: Playground: topla.py → outputs/topla.txt (held)

**AZ:** İkinci sətrə bax: return a + b. Funksiya cəmi çap etmir, onu çağırışa geri verir. Çap edib-etməmək artıq bizim seçimimizdir.

Say: İkinci sətrə bax: ritörn, a, üstəgəl, b. Funksiya cəmi çap etmir, onu çağırışa geri verir. Çap edib-etməmək, artıq bizim seçimimizdir.

RU: Посмотри на вторую строку: return a + b. Функция не печатает сумму, а отдаёт её обратно вызову. Печатать или нет — теперь решаем мы.

EN: Look at the second line: return a + b. The function doesn't print the sum, it gives it back to the call. Whether to print it is now our choice.

## s05  (~0:47)
Screen: Playground: topla.py → outputs/topla.txt (held)

**AZ:** topla(3, 4) çağırışı 7 dəyərinə çevrilir, sanki yerində 7 yazılıb. Ona görə onu netice dəyişənində saxlaya bildik və sonra çap etdik.

Say: Topla, üç, dörd, çağırışı, yeddi dəyərinə çevrilir, sanki yerində yeddi yazılıb. Ona görə onu, nəticə dəyişənində saxlaya bildik, və sonra çap etdik.

RU: Вызов topla(3, 4) превращается в значение 7, как будто на его месте написано 7. Поэтому мы смогли сохранить его в переменной netice и потом напечатать.

EN: The call topla(3, 4) turns into the value 7, as if 7 were written right there. That's why we could store it in the netice variable and print it afterwards.

## s06  (~0:59)
Screen: Playground: topla.py → outputs/topla.txt (held)

**AZ:** Son sətirdə isə iki çağırışı topladıq. topla(10, 20) 30 qaytarır, topla(1, 2) isə 3. 30 üstəgəl 3, 33 edir.

Say: Son sətirdə isə, iki çağırışı topladıq. Topla, on, iyirmi, otuz qaytarır, topla, bir, iki, isə, üç. Otuz üstəgəl üç, otuz üç edir.

RU: А в последней строке мы сложили два вызова. topla(10, 20) возвращает 30, а topla(1, 2) — 3. 30 плюс 3 будет 33.

EN: And in the last line we added two calls together. topla(10, 20) returns 30, and topla(1, 2) returns 3. 30 plus 3 makes 33.

## s07  (~1:09)
Screen: Playground: print_li.py → outputs/print_li.txt (typed, run)

**AZ:** Gəl yoxlayaq: return əvəzinə print yazaq. 30 və 3 ekrana çıxdı, amma sonra qırmızı xəta. Funksiya heç nə qaytarmadı, Python isə None ilə None-u toplaya bilmir.

Say: Gəl yoxlayaq: ritörn əvəzinə print yazaq. Otuz və üç ekrana çıxdı, amma sonra, qırmızı xəta. Funksiya heç nə qaytarmadı, Paytan isə, nan ilə nanu toplaya bilmir.

RU: Давай проверим: вместо return напишем print. 30 и 3 появились на экране, но потом красная ошибка. Функция ничего не вернула, а Python не умеет складывать None с None.

EN: Let's test it: write print instead of return. 30 and 3 appeared on the screen, but then a red error. The function returned nothing, and Python can't add None to None.

## s08  (~1:22)
Screen: Table: print və return

**AZ:** Fərqi yadda saxla: print ekrana yazır və nəticə itir. return nəticəni çağırışa qaytarır. return-ü olmayan funksiya isə None qaytarır, yəni «heç nə».

Say: Fərqi yadda saxla: print ekrana yazır, və nəticə itir. ritörn nəticəni çağırışa qaytarır. ritörnü olmayan funksiya isə, nan qaytarır, yəni, heç nə.

RU: Запомни разницу: print пишет на экран, и результат пропадает. return возвращает результат вызову. А функция без return возвращает None, то есть «ничего».

EN: Remember the difference: print writes to the screen and the result is gone. return gives the result back to the call. A function without return gives back None, meaning "nothing".

## s09  (~1:34)
Screen: Playground: return_bitir.py → outputs/return_bitir.txt (typed, run)

**AZ:** Daha bir vacib qayda: return funksiyanı dərhal bitirir. Ondan sonrakı sətirlər icra olunmur. Bax: nəticədə yalnız 5 var, üçüncü sətirdəki mətn heç vaxt çap olunmadı.

Say: Daha bir vacib qayda: ritörn funksiyanı dərhal bitirir. Ondan sonrakı sətirlər, icra olunmur. Bax: nəticədə yalnız beş var, üçüncü sətirdəki mətn, heç vaxt çap olunmadı.

RU: Ещё одно важное правило: return сразу завершает функцию. Строки после него не выполняются. Смотри: в результате только 5, текст из третьей строки так и не напечатался.

EN: One more important rule: return ends the function immediately. The lines after it don't run. Look: the result shows only 5, the text on the third line was never printed.

## s10  (~1:48)
Screen: Playground: len_sirri.py → outputs/len_sirri.txt (typed, run)

**AZ:** İndi len() sirri açıldı: o da nəticəni qaytarır. Ona görə onu dəyişəndə saxlaya bilirik, print(len(siyahi)) da iç-içə işləyir: əvvəl len qaytarır, sonra print çap edir.

Say: İndi, len sirri açıldı: o da, nəticəni qaytarır. Ona görə onu dəyişəndə saxlaya bilirik, print, len, siyahı, da iç-içə işləyir: əvvəl len qaytarır, sonra print çap edir.

RU: Теперь секрет len() раскрыт: она тоже возвращает результат. Поэтому её можно сохранить в переменной, а print(len(siyahi)) работает вложенно: сначала len возвращает, потом print печатает.

EN: Now the secret of len() is out: it returns its result too. That's why we can store it in a variable, and print(len(siyahi)) works nested: first len returns, then print prints.

## s11  (~2:01)
Screen: Playground: toplama.py → outputs/toplama.txt (typed, run)

**AZ:** Missiyalara keçək. Birincisi: topla(a, b) yaz, cəmi return etsin. Yoxlayıcı funksiyanı özü çağırıb yoxlayacaq, ona görə print bəs etməz. Mütləq return lazımdır!

Say: Missiyalara keçək. Birincisi: topla, a, b, yaz, cəmi ritörn etsin. Yoxlayıcı funksiyanı özü çağırıb yoxlayacaq, ona görə print bəs etməz. Mütləq ritörn lazımdır!

RU: Перейдём к миссиям. Первая: напиши topla(a, b), пусть возвращает сумму через return. Проверка сама вызовет функцию, поэтому print не хватит. Нужен именно return!

EN: On to the missions. First: write topla(a, b) and have it return the sum. The checker will call the function itself, so print won't be enough. You really need return!

## s12  (~2:14)
Screen: Playground: kvadrat2_basla.py → outputs/kvadrat2_basla.txt (run)

**AZ:** İkinci missiya: kvadrat funksiyasını return ilə yenidən yaz. Sonra iki kvadratın cəmini çap et: kvadrat(5) üstəgəl kvadrat(3). Cavab 34 olmalıdır.

Say: İkinci missiya: kvadrat funksiyasını, ritörn ilə yenidən yaz. Sonra iki kvadratın cəmini çap et: kvadrat beş, üstəgəl kvadrat üç. Cavab, otuz dörd olmalıdır.

RU: Вторая миссия: перепиши функцию kvadrat с return. Потом напечатай сумму двух квадратов: kvadrat(5) плюс kvadrat(3). Ответ должен быть 34.

EN: Second mission: rewrite the kvadrat function with return. Then print the sum of two squares: kvadrat(5) plus kvadrat(3). The answer should be 34.

## s13  (~2:27)
Screen: Playground: orta_basla.py → outputs/orta_basla.txt (run)

**AZ:** Üçüncü missiya: orta(siyahi) funksiyası yaz, ədədlərin ortasını qaytarsın. Yeni dost: sum() siyahının cəmini qaytarır. Cəmi saya böl. Bu qiymətlər üçün cavab 4.2 olmalıdır.

Say: Üçüncü missiya: orta, siyahı, funksiyası yaz, ədədlərin ortasını qaytarsın. Yeni dost: sam siyahının cəmini qaytarır. Cəmi saya böl. Bu qiymətlər üçün, cavab dörd tam onda iki olmalıdır.

RU: Третья миссия: напиши функцию orta(siyahi), пусть возвращает среднее чисел. Новый друг: sum() возвращает сумму списка. Раздели сумму на количество. Для этих оценок ответ должен быть 4.2.

EN: Third mission: write an orta(siyahi) function that returns the average of the numbers. A new friend: sum() returns the total of a list. Divide the total by the count. For these grades the answer should be 4.2.

## s14  (~2:42)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: return nəticəni geri qaytarır və çağırış həmin dəyərə çevrilir. print isə yalnız ekrana yazır. return funksiyanı dərhal bitirir. len() və sum() da belə funksiyalardır.

Say: Xülasə: ritörn nəticəni geri qaytarır, və çağırış həmin dəyərə çevrilir. print isə, yalnız ekrana yazır. ritörn funksiyanı dərhal bitirir. len və sam da, belə funksiyalardır.

RU: Итог: return возвращает результат, и вызов превращается в это значение. А print только пишет на экран. return сразу завершает функцию. len() и sum() — тоже такие функции.

EN: Summary: return gives the result back, and the call turns into that value. print only writes to the screen. return ends the function immediately. len() and sum() are functions like that too.

## s15  (~2:56)
Screen: Title card: Növbəti: Kalkulyator

**AZ:** Təbriklər, bu modulu bitirdin! Dəyişənlər, şərtlər, dövrlər, kolleksiyalar, funksiyalar: bütün təməl alətlər artıq səndədir. Sonuncu modulda dörd əsl layihə səni gözləyir. Birincisi kalkulyatordur. Görüşənədək!

Say: Təbriklər, bu modulu bitirdin! Dəyişənlər, şərtlər, dövrlər, kolleksiyalar, funksiyalar: bütün təməl alətlər, artıq səndədir. Sonuncu modulda, dörd əsl layihə səni gözləyir. Birincisi, kalkulyatordur. Görüşənədək!

RU: Поздравляю, этот модуль пройден! Переменные, условия, циклы, коллекции, функции: все базовые инструменты уже у тебя. В последнем модуле тебя ждут четыре настоящих проекта. Первый — калькулятор. До встречи!

EN: Congratulations, you've finished this module! Variables, conditions, loops, collections, functions: all the basic tools are now yours. Four real projects await you in the last module. The first is a calculator. See you!
