# Python Kursu, 04 Kolleksiyalar, Dərs 14

Lesson page: https://rufatmalikov.com/az/python/04-collections/index-and-slice/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 2:35 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: İndeks və dilim

**AZ:** Salam! Keçən dərsdə siyahı yaratdın və onu bütövlükdə çap etdin. Bu gün siyahıdan tək bir elementi və ya bir hissəni götürməyi öyrənəcəksən. Sıfırdan saymağa hazır ol!

Say: Salam! Keçən dərsdə siyahı yaratdın, və onu bütövlükdə çap etdin. Bu gün, siyahıdan tək bir elementi, və ya bir hissəni götürməyi öyrənəcəksən. Sıfırdan saymağa hazır ol!

RU: Привет! На прошлом уроке ты создал список и напечатал его целиком. Сегодня научишься брать из списка один элемент или его часть. Приготовься считать с нуля!

EN: Hi! Last lesson you made a list and printed the whole thing. Today you'll learn to take a single item, or a part, out of a list. Get ready to count from zero!

## s02  (~0:13)
Screen: Table: meyveler siyahısı

**AZ:** Siyahıdakı hər elementin öz nömrəsi var, buna indeks deyilir. Və bəli, range-dəki kimi: saymaq sıfırdan başlayır. Birinci element sıfırıncıdır.

Say: Siyahıdakı hər elementin öz nömrəsi var, buna indeks deyilir. Və bəli, reyncdəki kimi: saymaq sıfırdan başlayır. Birinci element, sıfırıncıdır.

RU: У каждого элемента списка свой номер, он называется индексом. И да, как в range: счёт начинается с нуля. Первый элемент имеет индекс ноль.

EN: Every item in a list has its own number, called an index. And yes, just like in range: counting starts at zero. The first item is number zero.

## s03  (~0:25)
Screen: Playground: indeks.py → outputs/indeks.txt (run)

**AZ:** Elementi götürmək üçün siyahının adından sonra kvadrat mötərizədə indeksi yazırıq. Səhifədəki kodu işə salaq.

Say: Elementi götürmək üçün, siyahının adından sonra kvadrat mötərizədə indeksi yazırıq. Səhifədəki kodu işə salaq.

RU: Чтобы взять элемент, после имени списка пишем индекс в квадратных скобках. Запустим код со страницы.

EN: To take an item, we write the index in square brackets after the list's name. Let's run the code from the page.

## s04  (~0:34)
Screen: Playground: indeks.py → outputs/indeks.txt (held)

**AZ:** meyveler sıfır birinci elementi verir: alma. meyveler iki isə üçüncü elementi: heyva. Sıfırdan saymağı unutma!

Say: Meyveler sıfır, birinci elementi verir: alma. Meyveler iki isə, üçüncü elementi: heyva. Sıfırdan saymağı unutma!

RU: meyveler[0] даёт первый элемент: «alma». А meyveler[2] — третий элемент: «heyva». Не забывай считать с нуля!

EN: meyveler[0] gives the first item: alma (apple). And meyveler[2] gives the third item: heyva (quince). Don't forget to count from zero!

## s05  (~0:43)
Screen: Playground: indeks.py → outputs/indeks.txt (held)

**AZ:** Mənfi indeks isə sondan sayır. meyveler mənfi bir sonuncu elementdir: nar. Çox işlək fənddir!

Say: Mənfi indeks isə, sondan sayır. Meyveler mənfi bir, sonuncu elementdir: nar. Çox işlək fənddir!

RU: А отрицательный индекс считает с конца. meyveler[-1] — последний элемент: «nar». Очень полезный приём!

EN: A negative index counts from the end. meyveler[-1] is the last item: nar (pomegranate). A very handy trick!

## s06  (~0:51)
Screen: Playground: dilim.py → outputs/dilim.txt (run)

**AZ:** Bəs bir neçə elementi birdən götürmək lazımdırsa? Bunun üçün dilim var: mötərizədə iki nöqtə ilə başlanğıc və son yazılır.

Say: Bəs bir neçə elementi birdən götürmək lazımdırsa? Bunun üçün dilim var: mötərizədə, iki nöqtə ilə, başlanğıc və son yazılır.

RU: А если нужно взять сразу несколько элементов? Для этого есть срез: в скобках через двоеточие пишутся начало и конец.

EN: What if you need several items at once? That's what a slice is for: inside the brackets you write a start and an end, separated by a colon.

## s07  (~1:01)
Screen: Playground: dilim.py → outputs/dilim.txt (held)

**AZ:** Bir iki nöqtə üç: indeks bir və iki. range-dəki kimi son indeks daxil deyil, ona görə üç götürülmür.

Say: Bir, iki nöqtə, üç: indeks bir və iki. reyncdəki kimi, son indeks daxil deyil, ona görə üç götürülmür.

RU: [1:3] — это индексы 1 и 2. Как в range, последний индекс не входит, поэтому индекс 3 не берётся.

EN: [1:3] means index 1 and 2. Like in range, the end index isn't included, so index 3 is left out.

## s08  (~1:10)
Screen: Playground: dilim.py → outputs/dilim.txt (held)

**AZ:** Başlanğıcı yazmasan, dilim əvvəldən başlayır. İki nöqtə iki: əvvəldən indeks ikiyə qədər, yəni alma və armud.

Say: Başlanğıcı yazmasan, dilim əvvəldən başlayır. İki nöqtə, iki: əvvəldən indeks ikiyə qədər, yəni alma və armud.

RU: Если не писать начало, срез начинается с самого начала. [:2] — от начала до индекса 2, то есть «alma» и «armud».

EN: If you leave out the start, the slice begins at the start of the list. [:2] means from the start up to index 2: alma and armud.

## s09  (~1:19)
Screen: Bullet list: meyveler[10] nə verər?

**AZ:** Siyahıda dörd element varsa, meyveler on nə verər? IndexError xətası, yəni belə indeks yoxdur. Bu xətanı indi missiyada özün görəcəksən və düzəldəcəksən.

Say: Siyahıda dörd element varsa, meyveler on, nə verər? indeks error xətası, yəni, belə indeks yoxdur. Bu xətanı indi missiyada özün görəcəksən, və düzəldəcəksən.

RU: Если в списке четыре элемента, что даст meyveler[10]? Ошибку IndexError, то есть «такого индекса нет». Эту ошибку ты сейчас сам увидишь в миссии и исправишь.

EN: If the list has four items, what does meyveler[10] give? An IndexError: there's no such index. You'll see this error yourself in a mission in a moment, and fix it.

## s10  (~1:31)
Screen: Playground: birinci_sonuncu.py → outputs/birinci_sonuncu.txt (typed, run)

**AZ:** Birinci missiya: reytinq cədvəlinin birinci və sonuncu komandasını çap et. Birinci üçün sıfır, sonuncu üçün mənfi indeks: mənfi bir.

Say: Birinci missiya: reytinq cədvəlinin birinci və sonuncu komandasını çap et. Birinci üçün sıfır, sonuncu üçün mənfi indeks: mənfi bir.

RU: Первая миссия: напечатай первую и последнюю команду турнирной таблицы. Для первой — ноль, для последней — отрицательный индекс: минус один.

EN: The first mission: print the first and the last team in the standings. Zero for the first, and a negative index, minus one, for the last.

## s11  (~1:42)
Screen: Playground: ortadakilar.py → outputs/ortadakilar.txt (run)

**AZ:** İkinci missiyada dilimlə yalnız ortadakı iki meyvəni çap et: armud və heyva. Alma və nar çıxmamalıdır, sərhədləri diqqətlə seç.

Say: İkinci missiyada, dilimlə yalnız ortadakı iki meyvəni çap et: armud və heyva. Alma və nar çıxmamalıdır, sərhədləri diqqətlə seç.

RU: Во второй миссии напечатай срезом только два средних фрукта: «armud» и «heyva». «alma» и «nar» выводиться не должны, выбирай границы внимательно.

EN: In the second mission, use a slice to print only the two middle fruits: armud and heyva. Alma and nar must not show up, so choose the boundaries carefully.

## s12  (~1:53)
Screen: Playground: xetani_tut.py → outputs/xetani_tut.txt (run)

**AZ:** Üçüncü missiya: bu proqram xəta verir. İşə salırıq və qırmızı IndexError görürük: ikinci sətirdə indeks siyahının hüdudundan kənardadır.

Say: Üçüncü missiya: bu proqram xəta verir. İşə salırıq, və qırmızı indeks error görürük: ikinci sətirdə, indeks siyahının hüdudundan kənardadır.

RU: Третья миссия: эта программа выдаёт ошибку. Запускаем и видим красную IndexError: во второй строке индекс выходит за пределы списка.

EN: The third mission: this program gives an error. We run it and see a red IndexError: on line two, the index is out of the list's range.

## s13  (~2:04)
Screen: Playground: xetani_tut.py → outputs/xetani_tut.txt (held)

**AZ:** Siyahıda cəmi üç oyun var, indeks on yoxdur. Xətanı oxu və mövcud indekslə düzəlt, məsələn, mənfi bir.

Say: Siyahıda cəmi üç oyun var, indeks on yoxdur. Xətanı oxu, və mövcud indekslə düzəlt, məsələn, mənfi bir.

RU: В списке всего три игры, индекса 10 нет. Прочитай ошибку и исправь её существующим индексом, например минус один.

EN: The list has only three games; there's no index 10. Read the error and fix it with an index that exists, for example minus one.

## s14  (~2:12)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: indeks sıfırdan başlayır. Mənfi bir sonuncu elementdir. Dilimdə son indeks daxil deyil. Olmayan indeks isə IndexError verir.

Say: Xülasə: indeks sıfırdan başlayır. Mənfi bir, sonuncu elementdir. Dilimdə, son indeks daxil deyil. Olmayan indeks isə, indeks error verir.

RU: Итог: индекс начинается с нуля. Минус один — последний элемент. В срезе последний индекс не входит. А несуществующий индекс даёт IndexError.

EN: Summary: the index starts at zero. Minus one is the last item. In a slice, the end index isn't included. And an index that doesn't exist gives an IndexError.

## s15  (~2:24)
Screen: Title card: Növbəti: Siyahını dəyiş

**AZ:** Saytda missiyaları tamamla. Növbəti dərsdə görəcəksən ki, siyahı donmuş deyil: element əlavə edəcək, siləcək və sıralayacaqsan. Görüşənədək!

Say: Saytda missiyaları tamamla. Növbəti dərsdə görəcəksən ki, siyahı donmuş deyil: element əlavə edəcək, siləcək, və sıralayacaqsan. Görüşənədək!

RU: Выполни миссии на сайте. На следующем уроке увидишь, что список не застывший: ты будешь добавлять, удалять и сортировать элементы. До встречи!

EN: Do the missions on the site. In the next lesson you'll see that a list isn't frozen: you'll add, remove and sort items. See you!
