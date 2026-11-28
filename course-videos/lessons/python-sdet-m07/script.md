# Python for SDETs, Modul 7: Python-da Page Object Model

Lesson page: https://rufatmalikov.com/az/python-sdet/module-7/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 4:11 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 7: Page Object Model

**AZ:** Salam! Python for SDETs kursunun yeddinci moduluna xoş gəldin. Bu dərsdə böyüyən UI testlərini Page Object Model ilə səliqəyə salacağıq.

Say: Salam! Paytan for Es-Di-İ-Tiz kursunun yeddinci moduluna xoş gəldin. Bu dərsdə böyüyən yu ay testlərini peyc obcekt madl ilə səliqəyə salacağıq.

RU: Привет! Добро пожаловать в седьмой модуль курса Python for SDETs. В этом уроке наведём порядок в растущих UI-тестах с помощью Page Object Model.

EN: Hi! Welcome to Module 7 of Python for SDETs. In this lesson we'll tame growing UI tests with the Page Object Model.

## s02  (~0:11)
Screen: Bullet list: Bu dərsdə

**AZ:** POM-da hər səhifə öz lokatorlarını və əməliyyatlarını saxlayan bir sinifə çevrilir. Beləcə seçicilər bir yerdə yaşayır, testlər isə ssenari kimi oxunur.

Say: pi ou em-da hər səhifə, öz lokatorlarını və əməliyyatlarını saxlayan bir sinifə çevrilir. Beləcə seçicilər bir yerdə yaşayır, testlər isə ssenari kimi oxunur.

RU: В POM каждая страница становится классом, который хранит её локаторы и действия. Так селекторы живут в одном месте, а тесты читаются как сценарий.

EN: In POM, every page becomes a class that holds its locators and actions. Selectors live in one place, and tests read like the scenario.

## s03  (~0:24)
Screen: Code: tests/test_duplicated.py (typed)

**AZ:** Modul 6-nın testləri işləyirdi, amma onlardan əllisini təsəvvür et. Burada daxil olan iki test eyni lokatorları və eyni addımları təkrarlayır.

Say: Modul altının testləri işləyirdi, amma onlardan əllisini təsəvvür et. Burada daxil olan iki test, eyni lokatorları və eyni addımları təkrarlayır.

RU: Тесты модуля 6 работали, но представь пятьдесят таких. Здесь два теста со входом повторяют одни и те же локаторы и шаги.

EN: Module 6's tests worked, but imagine fifty of them. Here two tests that log in repeat the same locators and the same steps.

## s04  (~0:36)
Screen: Code: tests/test_duplicated.py (held)

**AZ:** Login forması dəyişəndə hər nüsxəni ovlamalı olursan. POM bu lokatorları və addımları hər testin yenidən işlətdiyi bir LoginPage sinfinə köçürür.

Say: loqin forması dəyişəndə, hər nüsxəni ovlamalı olursan. pi ou em bu lokatorları və addımları, hər testin yenidən işlətdiyi bir loqin peyc sinfinə köçürür.

RU: Когда форма входа меняется, приходится выискивать каждую копию. POM переносит эти локаторы и шаги в класс LoginPage, который используют все тесты.

EN: When the login form changes, you hunt down every copy. POM moves those locators and steps into one LoginPage class that every test reuses.

## s05  (~0:48)
Screen: Terminal: outputs/layout.txt

**AZ:** Page object-lər tests qovluğunun yanındakı pages paketində yaşayır. __init__.py faylı onu paket edir.

Say: peyc obcektlər, tests qovluğunun yanındakı peycəz paketində yaşayır. init faylı onu paket edir.

RU: Page object-ы живут в пакете pages рядом с папкой tests. Файл __init__.py делает его пакетом.

EN: Page objects live in a pages package next to the tests folder. The __init__.py file makes it a package.

## s06  (~0:56)
Screen: Code: pytest.ini (typed)

**AZ:** pytest.ini-yə bir sətir əlavə edirik: pythonpath = nöqtə. O, layihə kökünü sys.path-a qoyur, beləcə testlər pages-i import edə bilir.

Say: Paytest nöqtə iniyə bir sətir əlavə edirik: paytan pas bərabərdir nöqtə. O, layihə kökünü sis pasa qoyur, beləcə testlər peycəzi import edə bilir.

RU: Добавляем в pytest.ini одну строку: pythonpath = точка. Она кладёт корень проекта в sys.path, и тесты могут импортировать pages.

EN: We add one line to pytest.ini: pythonpath = dot. It puts the project root on sys.path, so tests can import pages.

## s07  (~1:08)
Screen: Code: pytest.ini (held)

**AZ:** Mövcud markers-i saxla. Bir də dəyər sətirlərinin sonuna şərh qoyma: pytest-in ini parseri onları kəsmir və şərh dəyərin bir hissəsinə çevrilir.

Say: Mövcud markərzi saxla. Bir də, dəyər sətirlərinin sonuna şərh qoyma: Paytestin ini parseri onları kəsmir, və şərh dəyərin bir hissəsinə çevrilir.

RU: Сохрани существующие markers. И не ставь комментарии в конце строк со значениями: ini-парсер pytest их не отрезает, и комментарий становится частью значения.

EN: Keep your existing markers. And don't put comments at the end of value lines: pytest's ini parser doesn't strip them, so they become part of the value.

## s08  (~1:20)
Screen: Terminal: outputs/nopath.txt

**AZ:** pythonpath-ı söndürüb işlətsək, nə olur? Test toplanmır: No module named pages. Elə bu sətir onu düzəldir.

Say: paytan pası söndürüb işlətsək, nə olur? Test toplanmır: nou modyul neymd peycəz. Elə bu sətir onu düzəldir.

RU: Что будет, если отключить pythonpath? Тест не собирается: No module named pages. Именно эта строка это исправляет.

EN: What if we run with pythonpath switched off? The test isn't even collected: No module named pages. That one line fixes it.

## s09  (~1:28)
Screen: Screenshot: images/login.png

**AZ:** İlk page object bu login səhifəsi üçündür: iki sahə və bir düymə. Onların hamısı bir sinifdə toplanacaq.

Say: İlk peyc obcekt bu loqin səhifəsi üçündür: iki sahə və bir düymə. Onların hamısı bir sinifdə toplanacaq.

RU: Первый page object — для этой страницы входа: два поля и кнопка. Всё это соберётся в одном классе.

EN: The first page object is for this login page: two fields and a button. All of them will live in one class.

## s10  (~1:37)
Screen: Code: pages/login_page.py (held)

**AZ:** LoginPage Playwright-in page-ini götürür və lokatorları atribut kimi saxlayır. Lokatorlar tənbəldir, ona görə onları __init__-də qurmaq normaldır.

Say: loqin peyc, Pleyraytin peycini götürür, və lokatorları atribut kimi saxlayır. Lokatorlar tənbəldir, ona görə onları initdə qurmaq normaldır.

RU: LoginPage принимает page из Playwright и хранит локаторы как атрибуты. Локаторы ленивые, поэтому создавать их в __init__ нормально.

EN: LoginPage takes Playwright's page and stores the locators as attributes. Locators are lazy, so building them in __init__ is fine.

## s11  (~1:48)
Screen: Code: pages/login_page.py (held)

**AZ:** Əməliyyatlar metod olur. goto səni eyni səhifədə saxlayır, ona görə self qaytarır ki, çağırışlar zəncirlənə bilsin.

Say: Əməliyyatlar metod olur. qou tu səni eyni səhifədə saxlayır, ona görə self qaytarır ki, çağırışlar zəncirlənə bilsin.

RU: Действия становятся методами. goto оставляет тебя на той же странице, поэтому возвращает self, чтобы вызовы можно было сцепить.

EN: Actions become methods. goto keeps you on the same page, so it returns self and calls can chain.

## s12  (~1:58)
Screen: Code: pages/login_page.py (held)

**AZ:** login isə başqa yerə naviqasiya edir, ona görə heç nə qaytarmır. Seçicilər nə vaxtsa dəyişsə, onları burada redaktə edirsən, testlərdə yox.

Say: loqin isə başqa yerə naviqasiya edir, ona görə heç nə qaytarmır. Seçicilər nə vaxtsa dəyişsə, onları burada redaktə edirsən, testlərdə yox.

RU: А login уводит на другую страницу, поэтому ничего не возвращает. Если селекторы когда-нибудь изменятся, правишь их здесь, а не в тестах.

EN: login navigates elsewhere, so it returns nothing. If the selectors ever change, you edit them here, not in the tests.

## s13  (~2:09)
Screen: Code: tests/test_login_pom.py (typed)

**AZ:** Test indi xam seçicilər olmadan ssenari kimi oxunur: səhifəni aç, daxil ol. Bir sətir dörd sətirlik lokator kodunu əvəz edir.

Say: Test indi xam seçicilər olmadan, ssenari kimi oxunur: səhifəni aç, daxil ol. Bir sətir, dörd sətirlik lokator kodunu əvəz edir.

RU: Теперь тест читается как сценарий, без сырых селекторов: открой страницу, войди. Одна строка заменяет четыре строки локаторов.

EN: The test now reads like the scenario, with no raw selectors: open the page, log in. One line replaces four lines of locators.

## s14  (~2:20)
Screen: Terminal: outputs/loginpom.txt

**AZ:** Keçir. Assert-lər adətən testdə qalır, çünki yoxladığın şeydir. Page object isə elementləri necə tapmağa və idarə etməyə cavabdehdir.

Say: Keçir. əsörtlər adətən testdə qalır, çünki yoxladığın şeydir. peyc obcekt isə, elementləri necə tapmağa və idarə etməyə cavabdehdir.

RU: Проходит. Утверждения обычно остаются в тесте, ведь это то, что ты проверяешь. А page object отвечает за то, как находить элементы и работать с ними.

EN: It passes. Assertions usually stay in the test, since they're what you're checking. The page object owns how to find and drive the elements.

## s15  (~2:30)
Screen: Code: pages/products_page.py (held)

**AZ:** Eyni forma ilə ProductsPage: axtarış qutusu, filtr düyməsi və bütün kartlar üçün bir lokator, cards. Onu atribut kimi açırıq.

Say: Eyni forma ilə prodəkts peyc: axtarış qutusu, filtr düyməsi, və bütün kartlar üçün bir lokator, kardz. Onu atribut kimi açırıq.

RU: По той же схеме ProductsPage: поле поиска, кнопка фильтра и один локатор для всех карточек, cards. Мы открываем его как атрибут.

EN: Same shape for ProductsPage: the search box, the filter button and one locator for all cards, cards. We expose it as an attribute.

## s16  (~2:41)
Screen: Code: pages/products_page.py (held)

**AZ:** search yazır, klikləyir və self qaytarır, çünki səni yenə də məhsullar səhifəsində saxlayır. Beləcə goto və search zəncirlənir.

Say: sörç yazır, klikləyir, və self qaytarır, çünki səni yenə də məhsullar səhifəsində saxlayır. Beləcə qou tu və sörç zəncirlənir.

RU: search вводит текст, кликает и возвращает self, ведь ты остаёшься на странице товаров. Так goto и search сцепляются.

EN: search types, clicks and returns self, because you stay on the products page. That's how goto and search chain.

## s17  (~2:51)
Screen: Code: tests/test_products_pom.py (typed)

**AZ:** Test bazanı reset edir, keyboard axtarır və bir kart assert edir. Test cards-ı birbaşa assert edir, kartları necə tapmaq isə page object-də qalır.

Say: Test bazanı riset edir, kibord axtarır, və bir kart əsört edir. Test kardzı birbaşa əsört edir, kartları necə tapmaq isə peyc obcektdə qalır.

RU: Тест сбрасывает базу, ищет keyboard и утверждает одну карточку. Тест проверяет cards напрямую, а то, как найти карточки, остаётся в page object.

EN: The test resets the data, searches for keyboard and asserts one card. It asserts cards directly; how to find the cards stays in the page object.

## s18  (~3:02)
Screen: Terminal: outputs/productspom.txt

**AZ:** Keçir. Hər səhifə eyni forma ilə öz obyektini alır: lokatorlar və əməliyyat metodları.

Say: Keçir. Hər səhifə eyni forma ilə öz obyektini alır: lokatorlar, və əməliyyat metodları.

RU: Проходит. Каждая страница получает свой объект одной и той же формы: локаторы и методы-действия.

EN: It passes. Every page gets its own object with the same shape: locators plus action methods.

## s19  (~3:10)
Screen: Code: tests/test_login_then_browse.py (held)

**AZ:** Page object-lər birləşir. Bu test iki səhifəni əhatə edir: əvvəlcə LoginPage ilə daxil olur və Logout-un göründüyünü yoxlayır.

Say: peyc obcektlər birləşir. Bu test iki səhifəni əhatə edir: əvvəlcə loqin peyc ilə daxil olur, və loq autun göründüyünü yoxlayır.

RU: Page object-ы комбинируются. Этот тест охватывает две страницы: сначала входит через LoginPage и проверяет, что виден Logout.

EN: Page objects compose. This test spans two pages: first it logs in with LoginPage and checks that Logout is visible.

## s20  (~3:20)
Screen: Code: tests/test_login_then_browse.py (held)

**AZ:** Sonra ProductsPage-i açır və ilk kartın göründüyünü assert edir. İnline yazılan yeganə lokator nəticə yoxlaması olan nav-logout-dur.

Say: Sonra prodəkts peyci açır, və ilk kartın göründüyünü əsört edir. İnline yazılan yeganə lokator, nəticə yoxlaması olan nav loq autdur.

RU: Затем открывает ProductsPage и утверждает, что первая карточка видна. Единственный локатор, написанный прямо в тесте, — проверка результата nav-logout.

EN: Then it opens ProductsPage and asserts the first card is visible. The only inline locator is the outcome check, nav-logout.

## s21  (~3:31)
Screen: Terminal: outputs/browse.txt

**AZ:** Keçir. Böyük UI dəstini saxlanıla bilən edən məhz bu ayrılıqdır: UI dəyişəndə bir page object-i düzəldirsən, yeni testdə isə mövcudları birləşdirirsən.

Say: Keçir. Böyük yu ay dəstini saxlanıla bilən edən məhz bu ayrılıqdır: yu ay dəyişəndə bir peyc obcekti düzəldirsən, yeni testdə isə mövcudları birləşdirirsən.

RU: Проходит. Именно это разделение делает большой UI-набор поддерживаемым: при изменении UI правишь один page object, а в новом тесте комбинируешь существующие.

EN: It passes. That separation is what keeps a big UI suite maintainable: when the UI changes you fix one page object, and new tests combine existing ones.

## s22  (~3:44)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: page object səhifənin lokatorlarını və əməliyyatlarını bir sinifdə saxlayır. pages paketi və pythonpath. Eyni səhifədə qalan metod self qaytarır. Assert testdə qalır.

Say: Xülasə: peyc obcekt, səhifənin lokatorlarını və əməliyyatlarını bir sinifdə saxlayır. peycəz paketi, və paytan pas. Eyni səhifədə qalan metod self qaytarır. əsört testdə qalır.

RU: Итог: page object хранит локаторы и действия страницы в одном классе. Пакет pages и pythonpath. Метод, оставляющий на той же странице, возвращает self. Утверждения остаются в тесте.

EN: Summary: a page object keeps a page's locators and actions in one class. A pages package plus pythonpath. A method that stays on the page returns self. Assertions stay in the test.

## s23  (~3:58)
Screen: Title card: Növbəti: Modul 8

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda testləri data-driven edəcəyik: parametrize ilə cədvəllərdən və JSON, CSV fayllarından. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda testləri deyta drivn edəcəyik: pərəmətrayz ilə cədvəllərdən, və Ceysən, si es vi fayllarından. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле сделаем тесты data-driven: parametrize с таблицами и файлами JSON и CSV. До встречи!

EN: Do the exercises on the site. Next module we'll make tests data-driven: parametrize with tables and JSON and CSV files. See you!
