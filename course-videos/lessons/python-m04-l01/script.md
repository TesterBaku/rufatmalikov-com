# Python Kursu, 04 Kolleksiyalar, Dərs 13

Lesson page: https://rufatmalikov.com/az/python/04-collections/lists/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 2:27 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Siyahılar (list)

**AZ:** Salam! Yeni modula xoş gəldin: Kolleksiyalar. Bu dərsdə siyahılarla tanış olacaqsan: bir dəyişəndə çoxlu məlumat saxlamağın yolu.

Say: Salam! Yeni modula xoş gəldin: Kolleksiyalar. Bu dərsdə siyahılarla tanış olacaqsan: bir dəyişəndə, çoxlu məlumat saxlamağın yolu.

RU: Привет! Добро пожаловать в новый модуль: Коллекции. На этом уроке ты познакомишься со списками: способом хранить много данных в одной переменной.

EN: Hi! Welcome to a new module: Collections. In this lesson you'll meet lists: a way to keep lots of data in one variable.

## s02  (~0:10)
Screen: Bullet list: 30 şagird = 30 dəyişən?

**AZ:** Otuz şagirdin adını saxlamaq üçün otuz dəyişən yaradacaqsan? ad1, ad2, ad3? Yox! Bunun üçün siyahı var: çoxlu məlumatı bir dəyişəndə saxlayan sıralı qutu.

Say: Otuz şagirdin adını saxlamaq üçün, otuz dəyişən yaradacaqsan? Ad bir, ad iki, ad üç? Yox! Bunun üçün siyahı var: çoxlu məlumatı bir dəyişəndə saxlayan, sıralı qutu.

RU: Чтобы хранить имена тридцати учеников, создашь тридцать переменных? ad1, ad2, ad3? Нет! Для этого есть список: упорядоченная коробка, которая хранит много данных в одной переменной.

EN: To store the names of thirty students, will you make thirty variables? ad1, ad2, ad3? No! That's what a list is for: an ordered box that keeps lots of data in one variable.

## s03  (~0:23)
Screen: Bullet list: Bu modulda: 4 dərs

**AZ:** Bu modulun dörd dərsində kolleksiyaları öyrənəcəksən: siyahılar, indeks və dilim, siyahı metodları və lüğətlər.

Say: Bu modulun dörd dərsində kolleksiyaları öyrənəcəksən: siyahılar, indeks və dilim, siyahı metodları, və lüğətlər.

RU: В четырёх уроках этого модуля ты изучишь коллекции: списки, индексы и срезы, методы списков и словари.

EN: In this module's four lessons you'll learn collections: lists, index and slice, list methods, and dictionaries.

## s04  (~0:33)
Screen: Playground: siyahi.py → outputs/siyahi.txt (run)

**AZ:** Siyahı necə yaranır? Kvadrat mötərizə və içində vergüllə ayrılmış elementlər. Bu kod səhifədə hazırdır, işə salırıq.

Say: Siyahı necə yaranır? Kvadrat mötərizə, və içində vergüllə ayrılmış elementlər. Bu kod səhifədə hazırdır, işə salırıq.

RU: Как создаётся список? Квадратные скобки, а внутри элементы через запятую. Этот код уже есть на странице, запускаем.

EN: How is a list made? Square brackets, with items inside separated by commas. This code is ready on the page, so we run it.

## s05  (~0:42)
Screen: Playground: siyahi.py → outputs/siyahi.txt (held)

**AZ:** Birinci sətirdə dostlar adlı siyahı yaratdıq: üç ad, hamısı bir dəyişəndə. print isə bütün siyahını mötərizələri ilə birlikdə çap etdi.

Say: Birinci sətirdə, dostlar adlı siyahı yaratdıq: üç ad, hamısı bir dəyişəndə. print isə, bütün siyahını mötərizələri ilə birlikdə çap etdi.

RU: В первой строке мы создали список dostlar: три имени, все в одной переменной. А print напечатал весь список вместе со скобками.

EN: In the first line we made a list called dostlar: three names, all in one variable. And print showed the whole list, brackets and all.

## s06  (~0:53)
Screen: Playground: siyahi.py → outputs/siyahi.txt (held)

**AZ:** len siyahının uzunluğunu deyir, yəni içində neçə element olduğunu. Burada üç.

Say: len, siyahının uzunluğunu deyir, yəni içində neçə element olduğunu. Burada üç.

RU: len сообщает длину списка, то есть сколько в нём элементов. Здесь три.

EN: len tells you the length of the list, that is, how many items are in it. Here, three.

## s07  (~1:00)
Screen: Table: Siyahıda nə saxlamaq olar?

**AZ:** Siyahıda hər şey saxlamaq olar: mətnlər, ədədlər, hətta qarışıq.

Say: Siyahıda hər şey saxlamaq olar: mətnlər, ədədlər, hətta qarışıq.

RU: В списке можно хранить что угодно: тексты, числа, даже вперемешку.

EN: A list can hold anything: text, numbers, even a mix.

## s08  (~1:05)
Screen: Playground: siyahi_for.py → outputs/siyahi_for.txt (run)

**AZ:** Üçüncü modulda öyrəndiyin for siyahı ilə əla işləyir: hər elementi bir-bir gəzir. İşə salaq.

Say: Üçüncü modulda öyrəndiyin for, siyahı ilə əla işləyir: hər elementi bir-bir gəzir. İşə salaq.

RU: Цикл for из третьего модуля отлично работает со списком: он обходит каждый элемент по очереди. Запустим.

EN: The for loop from Module 03 works great with a list: it visits every item one by one. Let's run it.

## s09  (~1:13)
Screen: Playground: siyahi_for.py → outputs/siyahi_for.txt (held)

**AZ:** Bu sətri belə oxu: dostlar siyahısındakı hər dost üçün, onu salamla. Hər dövrdə dost dəyişəni növbəti adı alır.

Say: Bu sətri belə oxu: dostlar siyahısındakı hər dost üçün, onu salamla. Hər dövrdə, dost dəyişəni növbəti adı alır.

RU: Читай эту строку так: для каждого друга из списка dostlar поприветствуй его. На каждом шаге переменная dost получает следующее имя.

EN: Read this line like this: for each friend in the dostlar list, greet them. On every pass, the dost variable gets the next name.

## s10  (~1:22)
Screen: Bullet list: Supergüc budur

**AZ:** Siyahıda üç yox, üç yüz ad olsaydı da, kod eyni qalardı. Supergüc budur!

Say: Siyahıda üç yox, üç yüz ad olsaydı da, kod eyni qalardı. Supergüc budur!

RU: Даже если бы в списке было не три, а триста имён, код остался бы тем же. Вот она, суперсила!

EN: Even if the list had three hundred names instead of three, the code would stay the same. That's the superpower!

## s11  (~1:29)
Screen: Playground: yemekler.py → outputs/yemekler.txt (typed, run)

**AZ:** İndi missiyalar. Birincidə yemekler adlı siyahı yarat, içində ən azı üç sevimli yeməyin olsun, sonra onu çap et. Məsələn, plov, dolma, kabab.

Say: İndi missiyalar. Birincidə, yemekler adlı siyahı yarat, içində ən azı üç sevimli yeməyin olsun, sonra onu çap et. Məsələn, plov, dolma, kabab.

RU: Теперь миссии. В первой создай список yemekler, в нём должно быть хотя бы три любимых блюда, а потом напечатай его. Например, плов, долма, кебаб.

EN: Now the missions. In the first, make a list called yemekler with at least three of your favourite foods, then print it. For example, plov, dolma, kebab.

## s12  (~1:40)
Screen: Playground: hamini_salamla.py → outputs/hamini_salamla.txt (run)

**AZ:** İkinci missiyada siyahıda dörd dost var. for ilə hər dostu ayrıca sətirdə salamla: Salam, Aysel! və s. Hələlik işə salsan, heç nə çıxmır.

Say: İkinci missiyada siyahıda dörd dost var. for ilə hər dostu ayrıca sətirdə salamla: Salam, Aysel, və sairə. Hələlik işə salsan, heç nə çıxmır.

RU: Во второй миссии в списке четыре друга. С помощью for поприветствуй каждого на отдельной строке: «Salam, Aysel!» и так далее. Пока что при запуске ничего не выводится.

EN: In the second mission the list has four friends. Use for to greet each one on its own line: "Salam, Aysel!" and so on. For now, running it prints nothing.

## s13  (~1:51)
Screen: Playground: nece_nefer.py → outputs/nece_nefer.txt (run)

**AZ:** Üçüncü missiya: len ilə sinif siyahısının uzunluğunu tap və f-string ilə cümlə içində çap et: Sinifdə 5 şagird var.

Say: Üçüncü missiya: len ilə, sinif siyahısının uzunluğunu tap, və ef strinq ilə cümlə içində çap et: Sinifdə beş şagird var.

RU: Третья миссия: найди с помощью len длину списка класса и напечатай её в предложении через f-строку: «Sinifdə 5 şagird var».

EN: The third mission: use len to find the length of the class list and print it in a sentence with an f-string: "Sinifdə 5 şagird var" (there are 5 students in the class).

## s14  (~2:01)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: siyahı kvadrat mötərizə və vergüllərlə yazılır və çoxlu məlumatı bir dəyişəndə saxlayır. len elementlərin sayını deyir, for isə hər elementi bir-bir gəzir.

Say: Xülasə: siyahı, kvadrat mötərizə və vergüllərlə yazılır, və çoxlu məlumatı bir dəyişəndə saxlayır. len, elementlərin sayını deyir, for isə, hər elementi bir-bir gəzir.

RU: Итог: список пишется в квадратных скобках через запятую и хранит много данных в одной переменной. len сообщает число элементов, а for обходит каждый элемент по очереди.

EN: Summary: a list is written with square brackets and commas, and it keeps lots of data in one variable. len tells you the number of items, and for visits each item one by one.

## s15  (~2:15)
Screen: Title card: Növbəti: İndeks və dilim

**AZ:** Saytda missiyaları tamamla. Növbəti dərsdə siyahıdan tək bir elementi necə götürməyi öyrənəcəksən: indeks, və Python yenə sıfırdan sayır. Görüşənədək!

Say: Saytda missiyaları tamamla. Növbəti dərsdə, siyahıdan tək bir elementi necə götürməyi öyrənəcəksən: indeks, və Paytan yenə sıfırdan sayır. Görüşənədək!

RU: Выполни миссии на сайте. На следующем уроке узнаешь, как взять из списка один элемент: индекс, и Python снова считает с нуля. До встречи!

EN: Do the missions on the site. In the next lesson you'll learn how to take a single item from a list: the index, and Python counts from zero again. See you!
