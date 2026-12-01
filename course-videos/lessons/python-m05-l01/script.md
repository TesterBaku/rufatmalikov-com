# Python Kursu, 05 Funksiyalar, Dərs 17

Lesson page: https://rufatmalikov.com/az/python/05-functions/your-first-function/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 2:29 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: İlk funksiyan

**AZ:** Salam! Yeni modula xoş gəldin: Funksiyalar. Bu dərsdə def ilə öz əmrini yaradacaq və onu istədiyin qədər çağıracaqsan. Kodun daha səliqəli olacaq.

Say: Salam! Yeni modula xoş gəldin: Funksiyalar. Bu dərsdə, def ilə öz əmrini yaradacaq, və onu istədiyin qədər çağıracaqsan. Kodun daha səliqəli olacaq.

RU: Привет! Добро пожаловать в новый модуль: Функции. На этом уроке ты создашь с помощью def свою команду и будешь вызывать её сколько захочешь. Твой код станет аккуратнее.

EN: Hi! Welcome to a new module: Functions. In this lesson you'll use def to create your own command and call it as many times as you like. Your code will get tidier.

## s02  (~0:11)
Screen: Bullet list: Bunlar hamısı funksiyadır

**AZ:** print, len, input. Bunların hamısı funksiyadır: adı olan və çağırılan kod parçaları. İndi ən maraqlısı: özün funksiya yaradacaqsan.

Say: print, len, input. Bunların hamısı funksiyadır: adı olan, və çağırılan kod parçaları. İndi ən maraqlısı: özün funksiya yaradacaqsan.

RU: print, len, input. Всё это функции: фрагменты кода, у которых есть имя и которые вызываются. А теперь самое интересное: ты сам создашь функцию.

EN: print, len, input. These are all functions: named pieces of code that you call. Now for the most fun part: you'll create a function yourself.

## s03  (~0:22)
Screen: Bullet list: Bu modulda: 3 dərs

**AZ:** Bu modulun üç dərsində öz funksiyalarını yazacaqsan: def, parametrlər və return.

Say: Bu modulun üç dərsində, öz funksiyalarını yazacaqsan: def, parametrlər, və ritörn.

RU: В трёх уроках этого модуля ты будешь писать свои функции: def, параметры и return.

EN: In this module's three lessons you'll write your own functions: def, parameters, and return.

## s04  (~0:29)
Screen: Playground: salamla.py → outputs/salamla.txt (run)

**AZ:** Budur, ilk funksiya: salamla. İşə salaq və nə çap olunduğuna baxaq.

Say: Budur, ilk funksiya: salamla. İşə salaq, və nə çap olunduğuna baxaq.

RU: Вот первая функция: salamla. Запустим и посмотрим, что напечатается.

EN: Here's a first function: salamla (greet). Let's run it and see what gets printed.

## s05  (~0:35)
Screen: Playground: salamla.py → outputs/salamla.txt (held)

**AZ:** Birinci mərhələ: tərif. def salamla deməkdir: salamla adlı funksiya yaradıram. Bu hissə hələ heç nə etmir, sadəcə resepti yazır.

Say: Birinci mərhələ: tərif. def salamla deməkdir: salamla adlı funksiya yaradıram. Bu hissə hələ heç nə etmir, sadəcə resepti yazır.

RU: Первый этап: определение. def salamla означает: создаю функцию с именем salamla. Эта часть пока ничего не делает, она просто записывает рецепт.

EN: Stage one: the definition. def salamla means: I'm creating a function called salamla. This part doesn't do anything yet; it just writes down the recipe.

## s06  (~0:45)
Screen: Playground: salamla.py → outputs/salamla.txt (held)

**AZ:** Funksiyanın içindəki sətirlər girintilidir. Tanış qaydadır, if və for-da da belə idi. Adından sonra mötərizə və iki nöqtəni unutma.

Say: Funksiyanın içindəki sətirlər girintilidir. Tanış qaydadır, if və forda da belə idi. Adından sonra, mötərizə və iki nöqtəni unutma.

RU: Строки внутри функции идут с отступом. Знакомое правило, так было и в if, и в for. Не забудь скобки и двоеточие после имени.

EN: The lines inside the function are indented. A familiar rule: it was the same with if and for. Don't forget the brackets and the colon after the name.

## s07  (~0:56)
Screen: Table: İki mərhələ

**AZ:** İkinci mərhələ: çağırış. salamla, mötərizə, deməkdir: indi onu işə sal! Hər çağırışda funksiyanın içi bir dəfə icra olunur. İki dəfə çağırdıq, iki dəfə salamladı.

Say: İkinci mərhələ: çağırış. Salamla, mötərizə, deməkdir: indi onu işə sal! Hər çağırışda, funksiyanın içi bir dəfə icra olunur. İki dəfə çağırdıq, iki dəfə salamladı.

RU: Второй этап: вызов. salamla() означает: а теперь запусти её! При каждом вызове содержимое функции выполняется один раз. Вызвали два раза — поприветствовала два раза.

EN: Stage two: the call. salamla() means: now run it! Each call runs the inside of the function once. We called it twice, so it greeted twice.

## s08  (~1:09)
Screen: Bullet list: Özünü təkrarlama!

**AZ:** Niyə lazımdır? Eyni iki sətri dəfələrlə yazmaq əvəzinə bir dəfə yazdıq və istədiyimiz qədər çağırırıq. Proqramçıların qızıl qaydası budur: özünü təkrarlama!

Say: Niyə lazımdır? Eyni iki sətri dəfələrlə yazmaq əvəzinə, bir dəfə yazdıq, və istədiyimiz qədər çağırırıq. Proqramçıların qızıl qaydası budur: özünü təkrarlama!

RU: Зачем это нужно? Вместо того чтобы много раз писать одни и те же две строки, мы написали их один раз и вызываем сколько хотим. Золотое правило программистов: не повторяйся!

EN: Why bother? Instead of writing the same two lines over and over, we wrote them once and call them as often as we like. The programmers' golden rule: don't repeat yourself!

## s09  (~1:22)
Screen: Playground: salamla_deyis.py → outputs/salamla_deyis.txt (typed, run)

**AZ:** Kodda nəyisə dəyişmək lazım olanda da bir yerdə dəyişirsən. Funksiyanın içində ikinci sətri dəyişək və yenidən işə salaq: hər iki çağırış yeni mətni çap edir.

Say: Kodda nəyisə dəyişmək lazım olanda da, bir yerdə dəyişirsən. Funksiyanın içində ikinci sətri dəyişək, və yenidən işə salaq: hər iki çağırış, yeni mətni çap edir.

RU: Когда что-то нужно поменять в коде, ты тоже меняешь это в одном месте. Изменим вторую строку внутри функции и запустим снова: оба вызова печатают новый текст.

EN: When you need to change something, you change it in one place too. Let's change the second line inside the function and run it again: both calls print the new text.

## s10  (~1:35)
Screen: Playground: oz_emrin.py → outputs/oz_emrin.txt (run)

**AZ:** Birinci missiya: salamla adlı funksiya yarat, o, Salam, dünya! çap etsin. Sonra onu iki dəfə çağır. def ilə başla, adından sonra mötərizə və iki nöqtə.

Say: Birinci missiya: salamla adlı funksiya yarat, o, Salam, dünya, çap etsin. Sonra onu iki dəfə çağır. def ilə başla, adından sonra mötərizə və iki nöqtə.

RU: Первая миссия: создай функцию salamla, пусть она печатает «Salam, dünya!». Потом вызови её два раза. Начни с def, после имени — скобки и двоеточие.

EN: The first mission: make a function called salamla that prints "Salam, dünya!" (Hello, world!). Then call it twice. Start with def, with brackets and a colon after the name.

## s11  (~1:47)
Screen: Playground: banner.py → outputs/banner.txt (run)

**AZ:** İkinci missiya: Modul 01-dəki çərçivə fəndini funksiyaya çevir. banner çağırılanda üç sətirlik başlıq çap etsin. Xətlər üçün bərabərlik işarəsini iyirmiyə vur, və çağırmağı unutma!

Say: İkinci missiya: Modul sıfır birdəki çərçivə fəndini funksiyaya çevir. bennər çağırılanda, üç sətirlik başlıq çap etsin. Xətlər üçün, bərabərlik işarəsini iyirmiyə vur, və çağırmağı unutma!

RU: Вторая миссия: преврати приём с рамкой из модуля 01 в функцию. Когда вызывают banner, пусть печатается заголовок из трёх строк. Для линий умножь знак равенства на двадцать, и не забудь вызвать функцию!

EN: The second mission: turn the frame trick from Module 01 into a function. When banner is called, it should print a three-line header. For the lines, multiply the equals sign by twenty, and don't forget to call it!

## s12  (~2:02)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: def ilə funksiyanı tərif edirsən, içi girintili yazılır. Tərif hələ heç nə etmir, funksiya yalnız çağırılanda işləyir. Və qızıl qaydanı unutma: özünü təkrarlama!

Say: Xülasə: def ilə funksiyanı tərif edirsən, içi girintili yazılır. Tərif hələ heç nə etmir, funksiya yalnız çağırılanda işləyir. Və qızıl qaydanı unutma: özünü təkrarlama!

RU: Итог: с помощью def ты определяешь функцию, её содержимое пишется с отступом. Определение само ничего не делает, функция работает только при вызове. И не забывай золотое правило: не повторяйся!

EN: Summary: you define a function with def, and its inside is indented. The definition does nothing by itself; the function only runs when it's called. And remember the golden rule: don't repeat yourself!

## s13  (~2:16)
Screen: Title card: Növbəti: Parametrlər

**AZ:** Saytda missiyaları tamamla. Növbəti dərsdə funksiyaya məlumat ötürməyi öyrənəcəksən: parametrlər. salamla, mötərizədə Aysel, yazanda nə baş verir? Görüşənədək!

Say: Saytda missiyaları tamamla. Növbəti dərsdə, funksiyaya məlumat ötürməyi öyrənəcəksən: parametrlər. Salamla, mötərizədə Aysel, yazanda nə baş verir? Görüşənədək!

RU: Выполни миссии на сайте. На следующем уроке научишься передавать в функцию данные: параметры. Что происходит, когда пишешь salamla("Aysel")? До встречи!

EN: Do the missions on the site. In the next lesson you'll learn to pass information into a function: parameters. What happens when you write salamla("Aysel")? See you!
