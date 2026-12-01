# Python Kursu, 05 Funksiyalar, Dərs 18

Lesson page: https://rufatmalikov.com/az/python/05-functions/parameters/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 2:45 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Parametrlər

**AZ:** Salam! Bu dərsdə funksiyaya məlumat ötürməyi öyrənəcəksən. Eyni funksiya, amma hər dəfə fərqli nəticə.

Say: Salam! Bu dərsdə funksiyaya məlumat ötürməyi öyrənəcəksən. Eyni funksiya, amma hər dəfə, fərqli nəticə.

RU: Привет! На этом уроке ты научишься передавать данные в функцию. Одна и та же функция, но каждый раз другой результат.

EN: Hi! In this lesson you'll learn to pass information into a function. The same function, but a different result every time.

## s02  (~0:08)
Screen: Bullet list: Eyni funksiya, fərqli nəticə

**AZ:** Keçən dərsdəki salamla funksiyası həmişə eyni şeyi deyirdi. Bəs print necə hər dəfə fərqli şey çap edir? Çünki mötərizədə ona məlumat veririk. Öz funksiyamıza da məlumat verə bilərik. Buna parametr deyilir.

Say: Keçən dərsdəki, salamla funksiyası, həmişə eyni şeyi deyirdi. Bəs print necə hər dəfə fərqli şey çap edir? Çünki mötərizədə ona məlumat veririk. Öz funksiyamıza da məlumat verə bilərik. Buna, parametr deyilir.

RU: Функция salamla из прошлого урока всегда говорила одно и то же. А как print каждый раз печатает разное? Потому что мы передаём ему данные в скобках. Своей функции тоже можно передать данные. Это называется параметром.

EN: The salamla function from the last lesson always said the same thing. So how does print print something different every time? Because we give it information in the brackets. We can give information to our own function too. That's called a parameter.

## s03  (~0:25)
Screen: Playground: salamla.py → outputs/salamla.txt (run)

**AZ:** Budur, parametrli funksiya. Kod səhifədə hazırdır. İşə sal düyməsinə basırıq: bir funksiya, üç çağırış, üç fərqli salam.

Say: Budur, parametrli funksiya. Kod səhifədə hazırdır. İşə sal düyməsinə basırıq: bir funksiya, üç çağırış, üç fərqli salam.

RU: Вот функция с параметром. Код на странице уже готов. Нажимаем «İşə sal»: одна функция, три вызова, три разных приветствия.

EN: Here's a function with a parameter. The code is already on the page. We press İşə sal (Run): one function, three calls, three different greetings.

## s04  (~0:35)
Screen: Playground: salamla.py → outputs/salamla.txt (held)

**AZ:** Birinci sətrə bax: def salamla, mötərizənin içində isə ad. Bu ad parametrdir. Funksiyanın içində adi dəyişən kimi işləyir: f-string onu salamın içinə qoyur.

Say: Birinci sətrə bax: def salamla, mötərizənin içində isə, ad. Bu ad, parametrdir. Funksiyanın içində adi dəyişən kimi işləyir: ef strinq onu salamın içinə qoyur.

RU: Посмотри на первую строку: def salamla, а в скобках ad. Этот ad и есть параметр. Внутри функции он работает как обычная переменная: f-строка вставляет его в приветствие.

EN: Look at the first line: def salamla, and inside the brackets, ad. This ad is the parameter. Inside the function it works like an ordinary variable: the f-string puts it into the greeting.

## s05  (~0:47)
Screen: Playground: salamla.py → outputs/salamla.txt (held)

**AZ:** Parametrin dəyərini isə çağırış verir. salamla Aysel yazanda, ad dəyişəni Aysel olur. Növbəti çağırışda Tural olur, sonra Nigar.

Say: Parametrin dəyərini isə, çağırış verir. salamla, Aysel, yazanda, ad dəyişəni Aysel olur. Növbəti çağırışda Tural olur, sonra Nigar.

RU: А значение параметра даёт вызов. Когда пишем salamla("Aysel"), переменная ad становится Aysel. В следующем вызове она Tural, потом Nigar.

EN: And the parameter's value comes from the call. When we write salamla("Aysel"), the variable ad becomes Aysel. In the next call it's Tural, then Nigar.

## s06  (~0:58)
Screen: Playground: teqdim_et.py → outputs/teqdim_et.txt (run)

**AZ:** Funksiyanın bir neçə parametri də ola bilər. Onları vergüllə ayırırıq: ad və yas. Bu kod da səhifədə hazırdır, işə salırıq.

Say: Funksiyanın bir neçə parametri də ola bilər. Onları vergüllə ayırırıq: ad, və yaş. Bu kod da səhifədə hazırdır, işə salırıq.

RU: У функции может быть и несколько параметров. Разделяем их запятой: ad и yas. Этот код тоже готов на странице, запускаем.

EN: A function can have several parameters too. We separate them with commas: ad (name) and yas (age). This code is ready on the page too, let's run it.

## s07  (~1:08)
Screen: Playground: teqdim_et.py → outputs/teqdim_et.txt (held)

**AZ:** Çağırışda dəyərlər də vergüllə ayrılır. Birinci dəyər birinci parametrə gedir, ikinci dəyər ikinciyə. Yəni Aysel ad olur, 14 isə yaş.

Say: Çağırışda dəyərlər də vergüllə ayrılır. Birinci dəyər, birinci parametrə gedir, ikinci dəyər, ikinciyə. Yəni Aysel ad olur, on dörd isə, yaş.

RU: В вызове значения тоже разделяются запятой. Первое значение идёт в первый параметр, второе — во второй. То есть Aysel становится именем, а 14 — возрастом.

EN: In the call, the values are separated by commas too. The first value goes to the first parameter, the second to the second. So Aysel becomes the name, and 14 the age.

## s08  (~1:20)
Screen: Playground: sira_qarisdi.py → outputs/sira_qarisdi.txt (typed, run)

**AZ:** Ona görə sıra vacibdir. Gəl dəyərlərin yerini dəyişək: əvvəl 14, sonra Aysel. Nəticə qəribə çıxdı: «14, Aysel yaş». Python sıraya baxır, mənaya yox.

Say: Ona görə, sıra vacibdir. Gəl dəyərlərin yerini dəyişək: əvvəl on dörd, sonra Aysel. Nəticə qəribə çıxdı: on dörd, Aysel yaş. Paytan sıraya baxır, mənaya yox.

RU: Поэтому порядок важен. Давай поменяем значения местами: сначала 14, потом Aysel. Результат получился странным: «14, Aysel yaş». Python смотрит на порядок, а не на смысл.

EN: That's why order matters. Let's swap the values: first 14, then Aysel. The result is weird: "14, Aysel yaş". Python looks at the order, not the meaning.

## s09  (~1:32)
Screen: Playground: sexsi_salam.py → outputs/sexsi_salam.txt (typed, run)

**AZ:** İndi missiyalar. Birincisi: ad parametrli salamla funksiyası yaz və onu iki fərqli adla çağır. Məsələn, Murad və Leyla. Yoxlayıcı iki fərqli salam sətri gözləyir.

Say: İndi missiyalar. Birincisi: ad parametrli, salamla funksiyası yaz, və onu iki fərqli adla çağır. Məsələn, Murad və Leyla. Yoxlayıcı, iki fərqli salam sətri gözləyir.

RU: Теперь миссии. Первая: напиши функцию salamla с параметром ad и вызови её с двумя разными именами. Например, Murad и Leyla. Проверка ждёт две разные строки приветствия.

EN: Now the missions. First: write a salamla function with an ad parameter and call it with two different names. For example, Murad and Leyla. The checker expects two different greeting lines.

## s10  (~1:46)
Screen: Playground: kvadrat_basla.py → outputs/kvadrat_basla.txt (run)

**AZ:** İkinci missiya: eded parametrli kvadrat funksiyası yaz, ədədin kvadratını çap etsin. Başlanğıc kodda yalnız şərhlər var, ona görə hələ nəticə yoxdur. kvadrat(4) 16, kvadrat(9) isə 81 verməlidir.

Say: İkinci missiya: eded parametrli, kvadrat funksiyası yaz, ədədin kvadratını çap etsin. Başlanğıc kodda yalnız şərhlər var, ona görə hələ nəticə yoxdur. Kvadrat dörd, on altı, kvadrat doqquz isə, səksən bir verməlidir.

RU: Вторая миссия: напиши функцию kvadrat с параметром eded, пусть печатает квадрат числа. В стартовом коде только комментарии, поэтому результата пока нет. kvadrat(4) должна дать 16, а kvadrat(9) — 81.

EN: Second mission: write a kvadrat (square) function with an eded parameter that prints the square of the number. The starter code is only comments, so there's no result yet. kvadrat(4) should give 16, and kvadrat(9) 81.

## s11  (~2:03)
Screen: Playground: cedvel_basla.py → outputs/cedvel_basla.txt (run)

**AZ:** Üçüncü missiya: Modul 03-dəki vurma cədvəlini funksiyaya çevir. cedvel(eded) istənilən ədədin cədvəlini 1-dən 10-a qədər çap etsin. cedvel(7) ilə yoxla. Dövr və funksiya birlikdə!

Say: Üçüncü missiya: Modul sıfır üçdəki vurma cədvəlini, funksiyaya çevir. Cedvel funksiyası, istənilən ədədin cədvəlini, birdən ona qədər çap etsin. Cedvel yeddi ilə yoxla. Dövr və funksiya, birlikdə!

RU: Третья миссия: преврати таблицу умножения из модуля 03 в функцию. cedvel(eded) пусть печатает таблицу любого числа от 1 до 10. Проверь с cedvel(7). Цикл и функция вместе!

EN: Third mission: turn the times table from Module 03 into a function. cedvel(eded) should print the table for any number, from 1 to 10. Test it with cedvel(7). A loop and a function together!

## s12  (~2:18)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: parametr funksiyaya verilən məlumatdır. Mötərizədə yazılır və funksiyanın içində dəyişən kimi işləyir. Dəyərini çağırış verir. Bir neçə parametri vergüllə ayır və unutma: sıra vacibdir.

Say: Xülasə: parametr, funksiyaya verilən məlumatdır. Mötərizədə yazılır, və funksiyanın içində dəyişən kimi işləyir. Dəyərini çağırış verir. Bir neçə parametri vergüllə ayır, və unutma: sıra vacibdir.

RU: Итог: параметр — это данные, которые передаются функции. Он пишется в скобках и внутри функции работает как переменная. Его значение даёт вызов. Несколько параметров разделяй запятой и помни: порядок важен.

EN: Summary: a parameter is information given to a function. It's written in the brackets and works like a variable inside the function. The call gives it its value. Separate several parameters with commas, and remember: order matters.

## s13  (~2:34)
Screen: Title card: Növbəti: return

**AZ:** Saytda missiyaları tamamla. Növbəti dərsdə funksiya nəticəni təkcə çap etməyəcək, onu qaytaracaq. Bunun adı return-dür. Görüşənədək!

Say: Saytda missiyaları tamamla. Növbəti dərsdə, funksiya nəticəni təkcə çap etməyəcək, onu qaytaracaq. Bunun adı, ritörndür. Görüşənədək!

RU: Выполни миссии на сайте. На следующем уроке функция не просто напечатает результат, а вернёт его. Это называется return. До встречи!

EN: Do the missions on the site. In the next lesson the function won't just print the result, it will give it back. That's called return. See you!
