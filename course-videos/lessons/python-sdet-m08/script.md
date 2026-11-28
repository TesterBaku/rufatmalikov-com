# Python for SDETs, Modul 8: Data-driven testlər

Lesson page: https://rufatmalikov.com/az/python-sdet/module-8/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 4:00 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 8: Data-driven testlər

**AZ:** Salam! Python for SDETs kursunun səkkizinci moduluna xoş gəldin. Bu dərsdə test datasını test məntiqindən ayıracağıq.

Say: Salam! Paytan for Es-Di-İ-Tiz kursunun səkkizinci moduluna xoş gəldin. Bu dərsdə test datasını test məntiqindən ayıracağıq.

RU: Привет! Добро пожаловать в восьмой модуль курса Python for SDETs. В этом уроке отделим тестовые данные от логики теста.

EN: Hi! Welcome to Module 8 of Python for SDETs. In this lesson we'll separate test data from test logic.

## s02  (~0:10)
Screen: Bullet list: Bu dərsdə

**AZ:** parametrize bir testi çoxlu sətir üzərində işlədir. Data-driven test növbəti addımı atır: sətirləri JSON və CSV fayllarına köçürür ki, verilən və məntiq ayrı inkişaf etsin.

Say: pərəmətrayz bir testi çoxlu sətir üzərində işlədir. deyta drivn test növbəti addımı atır: sətirləri Ceysən və si es vi fayllarına köçürür ki, verilən və məntiq ayrı inkişaf etsin.

RU: parametrize прогоняет один тест по многим строкам. Data-driven тест идёт дальше: выносит строки в файлы JSON и CSV, чтобы данные и логика развивались отдельно.

EN: parametrize already runs one test over many rows. A data-driven test goes further: it moves the rows into JSON and CSV files so data and logic evolve separately.

## s03  (~0:24)
Screen: Code: tests/test_inline.py (held)

**AZ:** İnline formanı Modul 2-dən bilirsən: dekoratorda tuple-lar siyahısı. Hər sətir email, parol və gözlənilən status kodudur.

Say: inlayn formanı Modul ikidən bilirsən: dekoratorda tapllar siyahısı. Hər sətir imeyl, parol, və gözlənilən steytəs kouddur.

RU: Inline-форму ты знаешь по модулю 2: список кортежей в декораторе. Каждая строка — email, пароль и ожидаемый код статуса.

EN: You know the inline form from Module 2: a list of tuples in the decorator. Each row is an email, a password and the expected status code.

## s04  (~0:34)
Screen: Terminal: outputs/inline.txt

**AZ:** Üç hal, üç test, hamısı keçir. Bir neçə hal üçün bu mükəmməldir.

Say: Üç hal, üç test, hamısı keçir. Bir neçə hal üçün bu mükəmməldir.

RU: Три случая, три теста, все проходят. Для нескольких случаев это идеально.

EN: Three cases, three tests, all passing. For a handful of cases, this is perfect.

## s05  (~0:39)
Screen: Bullet list: Nə vaxt fayla köçür?

**AZ:** Cədvəl böyüyəndə, testlər arasında bölüşüləndə və ya koda toxunmadan redaktə edilməli olanda, onu xarici fayla köçür.

Say: Cədvəl böyüyəndə, testlər arasında bölüşüləndə, və ya koda toxunmadan redaktə edilməli olanda, onu xarici fayla köçür.

RU: Когда таблица растёт, делится между тестами или должна редактироваться без правки кода, вынеси её во внешний файл.

EN: When the table grows, is shared between tests, or must be editable without touching code, move it to an external file.

## s06  (~0:49)
Screen: Code: tests/data/login_cases.json (typed)

**AZ:** Hallar tests/data/login_cases.json faylındadır. Hər obyekt bir haldır. JSON-un şərhi yoxdur, ona görə fayl sadəcə massivdir.

Say: Hallar tests deyta qovluğundakı loqin keysiz Ceysən faylındadır. Hər obyekt bir haldır. Ceysənun şərhi yoxdur, ona görə fayl sadəcə massivdir.

RU: Случаи лежат в tests/data/login_cases.json. Каждый объект — один случай. В JSON нет комментариев, поэтому файл — просто массив.

EN: The cases live in tests/data/login_cases.json. Each object is one case. JSON has no comments, so the file is just an array.

## s07  (~1:01)
Screen: Code: tests/test_login_json.py (held)

**AZ:** Faylı modul səviyyəsində yükləyirik, çünki parametrize dekoratoru import zamanı işləyir. Path(__file__).parent yolu test faylına bağlayır, test istənilən qovluqdan işləyir.

Say: Faylı modul səviyyəsində yükləyirik, çünki pərəmətrayz dekoratoru import zamanı işləyir. pas fayl perənt yolu test faylına bağlayır, test istənilən qovluqdan işləyir.

RU: Файл загружаем на уровне модуля, потому что декоратор parametrize выполняется при импорте. Path(__file__).parent привязывает путь к файлу теста, и тест работает из любой папки.

EN: We load the file at module level, because the parametrize decorator runs at import time. Path(__file__).parent anchors the path to the test file, so the test runs from any folder.

## s08  (~1:14)
Screen: Code: tests/test_login_json.py (held)

**AZ:** Sonra siyahı üzərində parametrizə edirik. Fayla sətir əlavə edəndə test gövdəsi heç vaxt dəyişmir.

Say: Sonra siyahı üzərində pərəmətrayz edirik. Fayla sətir əlavə edəndə, test gövdəsi heç vaxt dəyişmir.

RU: Затем параметризуем по списку. Когда добавляешь строку в файл, тело теста никогда не меняется.

EN: Then we parametrize over the list. When you add a row to the file, the test body never changes.

## s09  (~1:22)
Screen: Code: tests/test_login_json.py (held)

**AZ:** Gövdə hər halın sahələrini oxuyur: email və parolu göndərir, status kodunu isə halın expected dəyəri ilə müqayisə edir.

Say: Gövdə hər halın sahələrini oxuyur: imeyl və parolu göndərir, steytəs koudu isə halın ikspektid dəyəri ilə müqayisə edir.

RU: Тело теста читает поля каждого случая: отправляет email и пароль, а код статуса сравнивает со значением expected.

EN: The body reads each case's fields: it sends the email and password, and compares the status code with the case's expected value.

## s10  (~1:32)
Screen: Terminal: outputs/json.txt

**AZ:** Dörd hal keçir. Amma adlara bax: pytest onları avtomatik case0, case1 deyə etiketləyir. Bunu bir az sonra düzəldəcəyik.

Say: Dörd hal keçir. Amma adlara bax: Paytest onları avtomatik keys sıfır, keys bir deyə etiketləyir. Bunu bir az sonra düzəldəcəyik.

RU: Четыре случая проходят. Но посмотри на имена: pytest автоматически помечает их case0, case1. Скоро это исправим.

EN: Four cases pass. But look at the names: pytest labels them case0, case1 automatically. We'll fix that shortly.

## s11  (~1:43)
Screen: Code: tests/data/categories.csv (typed)

**AZ:** CSV cədvəl tipli hallara uyğundur. Fayl sadəcə başlıq sətri və verilənlərdir: kateqoriya və o kateqoriyada məhsul olub-olmaması.

Say: si es vi cədvəl tipli hallara uyğundur. Fayl sadəcə başlıq sətri və verilənlərdir: kateqoriya, və o kateqoriyada məhsul olub-olmaması.

RU: CSV подходит для табличных случаев. В файле только строка заголовка и данные: категория и есть ли в ней товары.

EN: CSV suits table-shaped cases. The file is just a header row plus data: a category and whether it has products.

## s12  (~1:53)
Screen: Code: tests/test_categories_csv.py (held)

**AZ:** csv.DictReader hər sətir üçün bir dict verir. Amma diqqət: orada hər dəyər sətirdir, rəqəm də, true da.

Say: si es vi dikt ridər hər sətir üçün bir dikt verir. Amma diqqət: orada hər dəyər sətirdir, rəqəm də, tru da.

RU: csv.DictReader даёт по словарю на строку. Но внимание: каждое значение там — строка, и число, и true.

EN: csv.DictReader gives one dict per row. But careful: every value is a string, numbers and true included.

## s13  (~2:02)
Screen: Code: tests/test_categories_csv.py (held)

**AZ:** Ona görə tipi özümüz çeviririk: present bərabərdir "true" sətri. Xam dəyərə güvənsək, nə olar?

Say: Ona görə tipi özümüz çeviririk: prezənt, tru sətrinə bərabərdirmi. Xam dəyərə güvənsək, nə olar?

RU: Поэтому тип преобразуем сами: present сравниваем со строкой "true". А что будет, если довериться сырому значению?

EN: So we convert the type ourselves: present equals the string "true". What happens if we trust the raw value?

## s14  (~2:10)
Screen: Terminal: outputs/truthy.txt

**AZ:** "false" boş olmayan sətirdir, deməli truthy-dir: bool onu True edir. Tipi çevirməyi unutmaq bir nömrəli CSV baqıdır.

Say: fols sözü boş olmayan sətirdir, deməli trutidir: bul onu tru edir. Tipi çevirməyi unutmaq, bir nömrəli si es vi baqıdır.

RU: "false" — непустая строка, значит truthy: bool превращает её в True. Забыть преобразовать тип — баг CSV номер один.

EN: "false" is a non-empty string, so it's truthy: bool turns it into True. Forgetting to convert is the number-one CSV bug.

## s15  (~2:20)
Screen: Terminal: outputs/csv.txt

**AZ:** Dörd kateqoriya keçir, nonexistent də daxil. Burada ids kateqoriya adından gəlir, ona görə hər hal öz adı ilə görünür.

Say: Dörd kateqoriya keçir, nan-iqzistənt də daxil. Burada ay diz kateqoriya adından gəlir, ona görə hər hal öz adı ilə görünür.

RU: Все четыре категории проходят, включая nonexistent. Здесь ids берутся из имени категории, поэтому каждый случай виден под своим именем.

EN: All four categories pass, nonexistent included. Here ids come from the category name, so every case shows up under its own name.

## s16  (~2:30)
Screen: Code: tests/test_login_matrix_json.py (held)

**AZ:** JSON halları üçün də ids-i verilənin özündən qururuq: email, ox və gözlənilən kod. Email boşdursa, empty yazılır.

Say: Ceysən halları üçün də ay dizi verilənin özündən qururuq: imeyl, ox, və gözlənilən kod. imeyl boşdursa, empti yazılır.

RU: Для JSON-случаев тоже строим ids из самих данных: email, стрелка и ожидаемый код. Если email пустой, пишется empty.

EN: For the JSON cases we also build ids from the data itself: the email, an arrow and the expected code. If the email is empty, it says empty.

## s17  (~2:40)
Screen: Terminal: outputs/matrix.txt

**AZ:** İndi pytest -v mənalı adlar göstərir. Bir hal uğursuz olsa, hansı hal olduğunu bir baxışda görürsən, qapalı dict yox.

Say: İndi Paytest tire vi mənalı adlar göstərir. Bir hal uğursuz olsa, hansı hal olduğunu bir baxışda görürsən, qapalı dikt yox.

RU: Теперь pytest -v показывает осмысленные имена. Если случай упадёт, сразу видно, какой именно, а не непонятный словарь.

EN: Now pytest -v shows meaningful names. If a case fails, you see at a glance which one it was, not an opaque dict.

## s18  (~2:50)
Screen: Table: Veriləni məntiqdən ayır

**AZ:** Bu ayrılıq üç yolla haqqını verir: miqyas, sahiblik və təkrar işlətmə. Test nəyin yoxlandığını deyir, fayl isə hansı girişlərin olduğunu saxlayır.

Say: Bu ayrılıq üç yolla haqqını verir: miqyas, sahiblik, və təkrar işlətmə. Test nəyin yoxlandığını deyir, fayl isə hansı girişlərin olduğunu saxlayır.

RU: Такое разделение окупается трижды: масштаб, владение и повторное использование. Тест говорит, что проверяется, а файл хранит, какие есть входные данные.

EN: The split pays off three ways: scale, ownership and reuse. The test says what is checked; the file holds which inputs exist.

## s19  (~3:02)
Screen: Bullet list: Bir verilən dəsti, iki test

**AZ:** Təkrar işlətməyə misal: eyni login_cases.json həm API testini, həm də Modul 6 və 7-dəki UI login testini qidalandıra bilər.

Say: Təkrar işlətməyə misal: eyni loqin keysiz Ceysən faylı, həm ey pi ay testini, həm də Modul altı və yeddidəki yu ay loqin testini qidalandıra bilər.

RU: Пример повторного использования: один и тот же login_cases.json может питать и API-тест, и UI-тест входа из модулей 6 и 7.

EN: An example of reuse: the same login_cases.json can feed both the API test and the UI login test from Modules 6 and 7.

## s20  (~3:14)
Screen: Code: tests/test_login_matrix_json.py (held)

**AZ:** Bu, Modul 4-dəki login validasiya matrisidir, indi fayl-idarəli. Yeni kənar hal üçün login_cases.json-a bir sətir əlavə edirsən, başqa heç nə.

Say: Bu, Modul dörddəki loqin validasiya matrisidir, indi fayl idarəli. Yeni kənar hal üçün, loqin keysiz Ceysən faylına bir sətir əlavə edirsən, başqa heç nə.

RU: Это матрица валидации входа из модуля 4, теперь управляемая файлом. Для нового пограничного случая добавляешь одну строку в login_cases.json, и всё.

EN: This is Module 4's login validation matrix, now file-driven. For a new edge case you add one row to login_cases.json, nothing else.

## s21  (~3:26)
Screen: Terminal: outputs/all.txt

**AZ:** Bütün dəst: on beş hal, hamısı keçir. Eyni məntiq, hallar isə hər kəsin genişləndirə biləcəyi fayllarda.

Say: Bütün dəst: on beş hal, hamısı keçir. Eyni məntiq, hallar isə hər kəsin genişləndirə biləcəyi fayllarda.

RU: Весь набор: пятнадцать случаев, все проходят. Та же логика, а случаи лежат в файлах, которые может расширить любой.

EN: The whole suite: fifteen cases, all passing. The same logic, with the cases in files anyone can extend.

## s22  (~3:35)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: veriləni modul səviyyəsində yüklə, yolu Path(__file__).parent ilə bağla. CSV dəyərləri sətirdir, tipi çevir. ids ilə hər hal öz adını daşıyır.

Say: Xülasə: veriləni modul səviyyəsində yüklə, yolu pas fayl perənt ilə bağla. si es vi dəyərləri sətirdir, tipi çevir. ay diz ilə hər hal öz adını daşıyır.

RU: Итог: загружай данные на уровне модуля, привязывай путь через Path(__file__).parent. Значения CSV — строки, преобразуй тип. С ids каждый случай носит своё имя.

EN: Summary: load data at module level and anchor the path with Path(__file__).parent. CSV values are strings, so convert them. With ids, every case carries its own name.

## s23  (~3:47)
Screen: Title card: Növbəti: Modul 9

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda nəticələri oxunaqlı edəcəyik: pytest-html və Allure hesabatları, marker-lər və dəst quruluşu. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda nəticələri oxunaqlı edəcəyik: Paytest eyç-ti-em-el və əlür hesabatları, markərz və dəst quruluşu. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле сделаем результаты читаемыми: отчёты pytest-html и Allure, маркеры и структура набора. До встречи!

EN: Do the exercises on the site. Next module we'll make results readable: pytest-html and Allure reports, markers and suite structure. See you!
