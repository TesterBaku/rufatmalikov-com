# Playwright Kursu, Modul 7: Page Object Model (POM)

Lesson page: https://rufatmalikov.com/az/course/module-7/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 6:14 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 7: Page Object Model

**AZ:** Salam! Playwright kursunun yeddinci moduluna xoş gəldin. Bu dərsdə xam, kövrək testlərdən hər selektorun tək bir yerdə yaşadığı strukturlu framework-ə keçəcəyik.

Say: Salam! Pleyrayt kursunun yeddinci moduluna xoş gəldin. Bu dərsdə xam, kövrək testlərdən, hər selektorun tək bir yerdə yaşadığı strukturlu freymvörkə keçəcəyik.

RU: Привет! Добро пожаловать в седьмой модуль курса Playwright. В этом уроке перейдём от сырых, хрупких тестов к структурированному фреймворку, где каждый селектор живёт в одном месте.

EN: Hi! Welcome to the seventh module of the Playwright course. In this lesson we move from raw, brittle tests to a structured framework where every selector lives in exactly one place.

## s02  (~0:12)
Screen: Bullet list: Bu dərsdə

**AZ:** Əvvəlcə problemi görəcəyik, sonra addım-addım page object-lər, ortaq BasePage və PageManager quracağıq. Sonda faker ilə tam ödəniş axınını işlədəcəyik.

Say: Əvvəlcə problemi görəcəyik, sonra addım-addım peyc obcektlər, ortaq beys peyc, və peyc menecər quracağıq. Sonda feykər ilə tam ödəniş axınını işlədəcəyik.

RU: Сначала увидим проблему, затем шаг за шагом построим page object, общий BasePage и PageManager. В конце запустим полный сценарий оплаты с faker.

EN: First we'll see the problem, then build page objects, a shared BasePage and a PageManager step by step. At the end we'll run the full checkout flow with faker.

## s03  (~0:25)
Screen: Code: tests/raw-login.spec.ts (typed)

**AZ:** Login üçün tipik xam test belə görünür. Bir test üçün yaxşıdır. İndi müştəri kimi daxil olan otuz test təsəvvür et: hamısı page.fill('#email') çağırır.

Say: loqin üçün tipik xam test belə görünür. Bir test üçün yaxşıdır. İndi müştəri kimi daxil olan otuz test təsəvvür et: hamısı imeyl sahəsini özü doldurur.

RU: Так выглядит типичный сырой тест входа. Для одного теста это нормально. Теперь представь тридцать тестов, входящих как покупатель: все вызывают page.fill('#email').

EN: This is what a typical raw login test looks like. Fine for one test. Now imagine thirty tests that log in as a customer: every one calls page.fill('#email').

## s04  (~0:37)
Screen: Bullet list: Miqyasda problemlər

**AZ:** Developer #email-i #login-email-ə dəyişəndə otuz fayl yeniləyirsən. Testlər də nə etdiyini yox, necə etdiyini deyir. POM hər selektora tək bir ev verir.

Say: Developer imeyl selektorunu dəyişəndə, otuz fayl yeniləyirsən. Testlər də nə etdiyini yox, necə etdiyini deyir. pi ou em, hər selektora tək bir ev verir.

RU: Когда разработчик меняет #email на #login-email, ты обновляешь тридцать файлов. А тесты говорят не что они делают, а как. POM даёт каждому селектору единственный дом.

EN: When a developer renames #email to #login-email, you update thirty files. And the tests say how, not what. POM gives every selector a single home.

## s05  (~0:49)
Screen: Code: v1/pages/LoginPage.ts (held)

**AZ:** Page object tətbiqin bir səhifəsini təmsil edən TypeScript sinfidir. Bu ilk LoginPage-dir: konstruktorda lokatorları bir dəfə təyin edir.

Say: peyc obcekt, tətbiqin bir səhifəsini təmsil edən Tayp-skript sinfidir. Bu ilk loqin peycdir: konstruktorda lokatorları bir dəfə təyin edir.

RU: Page object — это класс TypeScript, представляющий одну страницу приложения. Это первый LoginPage: он один раз задаёт локаторы в конструкторе.

EN: A page object is a TypeScript class that represents one page of the app. This is the first LoginPage: it defines the locators once in the constructor.

## s06  (~1:01)
Screen: Code: v1/pages/LoginPage.ts (held)

**AZ:** Sonra əməliyyat metodları gəlir: goto login səhifəsini açır, login isə formu doldurub göndərir.

Say: Sonra əməliyyat metodları gəlir: qou tu, loqin səhifəsini açır, loqin metodu isə formu doldurub göndərir.

RU: Дальше идут методы-действия: goto открывает страницу входа, а login заполняет и отправляет форму.

EN: Then come the action methods: goto opens the login page, and login fills in the form and submits it.

## s07  (~1:09)
Screen: Code: tests/login.spec.ts (typed)

**AZ:** Test indi belə oxunur: loginPage.goto, sonra loginPage.login. Test nə etdiyini deyir, necə etdiyini yox.

Say: Test indi belə oxunur: loqin peyc qou tu, sonra loqin peyc loqin. Test nə etdiyini deyir, necə etdiyini yox.

RU: Теперь тест читается так: loginPage.goto, затем loginPage.login. Тест говорит, что он делает, а не как.

EN: The test now reads: loginPage.goto, then loginPage.login. It says what it does, not how.

## s08  (~1:18)
Screen: Terminal: outputs/login.txt

**AZ:** İşlədirik və test keçir.

Say: İşlədirik, və test keçir.

RU: Запускаем, и тест проходит.

EN: We run it and the test passes.

## s09  (~1:21)
Screen: Screenshot: images/after-login.png

**AZ:** Girişdən sonra tətbiq bu yaşıl flash mesajını göstərir. Testin sonundakı assertion məhz bunu yoxlayır.

Say: Girişdən sonra, tətbiq bu yaşıl fleş mesajını göstərir. Testin sonundakı əsörşın, məhz bunu yoxlayır.

RU: После входа приложение показывает это зелёное flash-сообщение. Именно его проверяет assertion в конце теста.

EN: After logging in, the app shows this green flash message. That's exactly what the assertion at the end of the test checks.

## s10  (~1:29)
Screen: Bullet list: Lokator qaydaları

**AZ:** Lokatorları konstruktorda readonly xassələr kimi təyin et. Sabit selektorları seç: CSS sinifləri yox, data-testid, ARIA rolları və ID-lər. Və metodların içində yeni page.locator yaratma.

Say: Lokatorları konstruktorda, rid ounli xassələr kimi təyin et. Sabit selektorları seç: si-es-es sinifləri yox, deyta test ay di, aria rolları, və ay dilər. Və metodların içində, yeni peyc lokeytor yaratma.

RU: Определяй локаторы в конструкторе как readonly-свойства. Выбирай стабильные селекторы: не CSS-классы, а data-testid, ARIA-роли и ID. И не создавай новые page.locator внутри методов.

EN: Define locators in the constructor as readonly properties. Prefer stable selectors: data-testid, ARIA roles and IDs rather than CSS classes. And don't create new page.locator calls inside methods.

## s11  (~1:45)
Screen: Code: pages/ProductsPage.ts (held)

**AZ:** ProductsPage axtarış, kateqoriya və sıralama lokatorlarına sahibdir. searchFor axtarışı doldurub Apply Filters-ə basır. Ödəniş axını üçün səbətə əlavə edən kiçik bir metod da əlavə etdik.

Say: prodəkts peyc, axtarış, kateqoriya, və sıralama lokatorlarına sahibdir. sörç for, axtarışı doldurub əplay filtərzə basır. Ödəniş axını üçün, səbətə əlavə edən kiçik bir metod da əlavə etdik.

RU: ProductsPage владеет локаторами поиска, категории и сортировки. searchFor заполняет поиск и нажимает Apply Filters. Для сценария оплаты мы добавили и маленький метод добавления в корзину.

EN: ProductsPage owns the search, category and sort locators. searchFor fills the search box and clicks Apply Filters. For the checkout flow we also added a small add-to-cart method.

## s12  (~2:01)
Screen: Code: tests/products.spec.ts (typed)

**AZ:** Test Mouse axtarır və göstərilən adlardan ən azı birində mouse sözünün olduğunu yoxlayır. Axtarış sətri ingiliscə qalır, çünki məhsul adları ingiliscədir.

Say: Test maus axtarır, və göstərilən adlardan ən azı birində maus sözünün olduğunu yoxlayır. Axtarış sətri ingiliscə qalır, çünki məhsul adları ingiliscədir.

RU: Тест ищет Mouse и проверяет, что хотя бы в одном из показанных названий есть слово mouse. Строка поиска остаётся на английском, потому что названия товаров английские.

EN: The test searches for Mouse and checks that at least one displayed name contains mouse. The search string stays in English because the product names are English.

## s13  (~2:13)
Screen: Terminal: outputs/products.txt

**AZ:** Test keçir. Metod yalnız növbəti addıma lazım olanda dəyər qaytarır, burada adların siyahısını.

Say: Test keçir. Metod yalnız növbəti addıma lazım olanda dəyər qaytarır, burada adların siyahısını.

RU: Тест проходит. Метод возвращает значение, только когда оно нужно следующему шагу, здесь — список названий.

EN: The test passes. A method returns a value only when the next step needs it, here the list of names.

## s14  (~2:21)
Screen: Code: snippets/wrong-login.ts (typed)

**AZ:** Bu, POM dizaynının ən vacib qaydasıdır. Assertion-ı login metodunun içinə qoyma. Onda login çağıran hər test flash mesajını yoxlayacaq, hətta buna ehtiyacı olmasa belə.

Say: Bu, pi ou em dizaynının ən vacib qaydasıdır. əsörşınu loqin metodunun içinə qoyma. Onda loqin çağıran hər test, fleş mesajını yoxlayacaq, hətta buna ehtiyacı olmasa belə.

RU: Это самое важное правило дизайна POM. Не клади assertion внутрь метода login. Тогда каждый тест, вызывающий login, будет проверять flash-сообщение, даже если ему это не нужно.

EN: This is the most important POM rule. Don't put the assertion inside the login method. Then every test that calls login checks the flash message, even when it doesn't need to.

## s15  (~2:35)
Screen: Bullet list: Page object əməliyyat edir

**AZ:** Qayda sadədir: page object-lər əməliyyat edir, testlər assertion edir. Belə olanda login-i hər testdə istifadə edə bilirsən, uğursuzluq da testin özündə görünür və çaşdırmır.

Say: Qayda sadədir: peyc obcektlər əməliyyat edir, testlər əsörşın edir. Belə olanda loqini hər testdə istifadə edə bilirsən, uğursuzluq da testin özündə görünür, və çaşdırmır.

RU: Правило простое: page object выполняют действия, тесты делают проверки. Тогда login можно использовать в любом тесте, а падение видно в самом тесте и не сбивает с толку.

EN: The rule is simple: page objects act, tests assert. Then you can reuse login in any test, and a failure shows up in the test itself, without confusion.

## s16  (~2:48)
Screen: Code: pages/CheckoutPage.ts (held)

**AZ:** Eyni əməliyyat müxtəlif dəyərlərlə çağırılırsa, dəyərləri sərt yazma, parametr kimi ötür. Çox sahə varsa, bir obyekt parametri çağırışı oxunaqlı edir: name, address, city və zip.

Say: Eyni əməliyyat müxtəlif dəyərlərlə çağırılırsa, dəyərləri sərt yazma, parametr kimi ötür. Çox sahə varsa, bir obyekt parametri, çağırışı oxunaqlı edir: neym, ədres, siti, və zip.

RU: Если одно действие вызывается с разными значениями, не зашивай их, передавай параметрами. Когда полей много, один объект-параметр делает вызов читаемым: name, address, city и zip.

EN: If the same action is called with different values, don't hard-code them; pass them as parameters. With many fields, a single object parameter keeps the call readable: name, address, city and zip.

## s17  (~3:03)
Screen: Code: pages/BasePage.ts (held)

**AZ:** Bir neçə səhifə eyni selektorları paylaşırsa, məsələn flash mesajı və ya yükləmə spinner-i, onları BasePage-ə çıxar. Ortaq navigate və waitForFlashMessage köməkçiləri də burada yaşayır.

Say: Bir neçə səhifə eyni selektorları paylaşırsa, məsələn fleş mesajı və ya yükləmə spinəri, onları beys peycə çıxar. Ortaq nevigeyt və veyt for fleş mesic köməkçiləri də burada yaşayır.

RU: Если несколько страниц делят одни селекторы — flash-сообщение или спиннер загрузки, — вынеси их в BasePage. Общие помощники navigate и waitForFlashMessage тоже живут здесь.

EN: When several pages share selectors, like the flash message or a loading spinner, move them into a BasePage. The shared navigate and waitForFlashMessage helpers live here too.

## s18  (~3:17)
Screen: Code: pages/LoginPage.ts (held)

**AZ:** İndi LoginPage BasePage-i uzadır. super(page) page-i BasePage-ə ötürür, goto isə miras alınmış navigate-i çağırır.

Say: İndi loqin peyc, beys peyci uzadır. supər peyc, peyci beys peycə ötürür, qou tu isə miras alınmış nevigeyti çağırır.

RU: Теперь LoginPage расширяет BasePage. super(page) передаёт page в BasePage, а goto вызывает унаследованный navigate.

EN: Now LoginPage extends BasePage. super(page) passes page up to BasePage, and goto calls the inherited navigate.

## s19  (~3:27)
Screen: Code: tests/auth.spec.ts (typed)

**AZ:** Test də daha təmizdir: selektoru təkrarlamadan birbaşa loginPage.flashSuccess istifadə edir, o BasePage-dən gəlir.

Say: Test də daha təmizdir: selektoru təkrarlamadan, birbaşa loqin peyc fleş səkses istifadə edir. O, beys peycdən gəlir.

RU: И тест чище: без повтора селектора он использует loginPage.flashSuccess, который приходит из BasePage.

EN: The test is cleaner too: without repeating the selector it uses loginPage.flashSuccess, which comes from BasePage.

## s20  (~3:36)
Screen: Code: pages/NavPage.ts (held)

**AZ:** NavPage tətbiqin üst menyusunu bir dəfə sarır. Hər test link selektorlarını təkrarlamadan səbətə, məhsullara keçə və ya çıxış edə bilir.

Say: nev peyc, tətbiqin üst menyusunu bir dəfə sarır. Hər test, link selektorlarını təkrarlamadan, səbətə, məhsullara keçə, və ya çıxış edə bilir.

RU: NavPage один раз оборачивает верхнее меню приложения. Любой тест может перейти в корзину, к товарам или выйти, не повторяя селекторы ссылок.

EN: NavPage wraps the app's top menu once. Any test can go to the cart or products, or log out, without repeating link selectors.

## s21  (~3:48)
Screen: Code: pages/PageManager.ts (held)

**AZ:** Səhifə sinifləri çoxaldıqca, testlərin başı new LoginPage, new CartPage kimi sətirlərlə dolur. PageManager hamısını bir yerdə qurur: testdə tək bir sətir kifayətdir, new PageManager(page).

Say: Səhifə sinifləri çoxaldıqca, testlərin başı, yeni loqin peyc, yeni kart peyc kimi sətirlərlə dolur. peyc menecər hamısını bir yerdə qurur: testdə tək bir sətir kifayətdir.

RU: Когда классов страниц становится много, начало тестов забивается строками new LoginPage, new CartPage. PageManager создаёт все в одном месте: в тесте хватает одной строки — new PageManager(page).

EN: As page classes multiply, tests start with lines like new LoginPage, new CartPage. PageManager builds them all in one place: one line in the test is enough, new PageManager(page).

## s22  (~4:01)
Screen: Bullet list: Bir istifadəçi, bir səbət

**AZ:** Burada bir tələ var. TestMarket Lab hər istifadəçiyə bir səbət verir. Playwright testləri paralel işlədəndə, eyni müştəri ilə daxil olan iki test eyni səbəti paylaşır: biri sifariş verib səbəti boşaldır, digəri boş səbətlə qalır və sınır.

Say: Burada bir tələ var. Test Market Ləb, hər istifadəçiyə bir səbət verir. Pleyrayt testləri paralel işlədəndə, eyni müştəri ilə daxil olan iki test, eyni səbəti paylaşır: biri sifariş verib səbəti boşaldır, digəri boş səbətlə qalır, və sınır.

RU: Здесь есть ловушка. TestMarket Lab даёт каждому пользователю одну корзину. Когда Playwright запускает тесты параллельно, два теста под одним покупателем делят одну корзину: один оформляет заказ и опустошает её, другой остаётся с пустой корзиной и падает.

EN: There's a trap here. TestMarket Lab gives each user one cart. When Playwright runs tests in parallel, two tests logged in as the same customer share that cart: one places the order and empties it, the other is left with an empty cart and fails.

## s23  (~4:20)
Screen: Code: pages/RegisterPage.ts (held)

**AZ:** Standart həll: səbəti dəyişən hər test öz istifadəçisini alır. Qeydiyyat forması yeni istifadəçini dərhal daxil edir və ona boş səbət verir. Ona görə RegisterPage yazırıq və onu PageManager-ə də əlavə edirik.

Say: Standart həll: səbəti dəyişən hər test, öz istifadəçisini alır. Qeydiyyat forması, yeni istifadəçini dərhal daxil edir, və ona boş səbət verir. Ona görə recistər peyc yazırıq, və onu peyc menecərə də əlavə edirik.

RU: Стандартное решение: каждый тест, который меняет корзину, получает своего пользователя. Форма регистрации сразу выполняет вход нового пользователя и даёт ему пустую корзину. Поэтому пишем RegisterPage и добавляем его в PageManager.

EN: The standard fix: every test that changes the cart gets its own user. The registration form logs the new user straight in with an empty cart. So we write a RegisterPage and add it to PageManager too.

## s24  (~4:37)
Screen: Terminal: outputs/faker.txt

**AZ:** Sərt yazılmış adlar və ünvanlar testləri gizlicə sabit stringlərə bağlayır. @faker-js/faker hər icrada real görünüşlü təsadüfi data yaradır. Onu dev asılılığı kimi quraşdırırıq.

Say: Sərt yazılmış adlar və ünvanlar, testləri gizlicə sabit sətirlərə bağlayır. feykər kitabxanası, hər icrada real görünüşlü təsadüfi data yaradır. Onu dev asılılığı kimi quraşdırırıq.

RU: Зашитые имена и адреса незаметно привязывают тесты к фиксированным строкам. @faker-js/faker при каждом запуске создаёт реалистичные случайные данные. Устанавливаем его как dev-зависимость.

EN: Hard-coded names and addresses quietly tie tests to fixed strings. @faker-js/faker generates realistic random data on every run. We install it as a dev dependency.

## s25  (~4:52)
Screen: Code: tests/checkout.spec.ts (held)

**AZ:** Bu, saytdakı beşinci tapşırığın bonus testidir: faker ilə yeni müştəri yarat, səbətə məhsul əlavə et, ödənişə keç, formu doldur və sifariş ver. E-poçt UUID ilə qurulur ki, heç vaxt təkrarlanmasın. Sonda URL orders səhifəsi olmalıdır.

Say: Bu, saytdakı beşinci tapşırığın bonus testidir: feykər ilə yeni müştəri yarat, səbətə məhsul əlavə et, ödənişə keç, formu doldur, və sifariş ver. E-poçt yu-yu-ay-di ilə qurulur ki, heç vaxt təkrarlanmasın. Sonda yu ar el, ordərz səhifəsi olmalıdır.

RU: Это бонусный тест из пятого задания на сайте: создать нового покупателя через faker, добавить товар в корзину, перейти к оплате, заполнить форму и оформить заказ. Email строится из UUID, чтобы никогда не повторяться. В конце URL должен быть страницей orders.

EN: This is the bonus test from the site's fifth exercise: create a new customer with faker, add a product to the cart, go to checkout, fill in the form and place the order. The email is built from a UUID so it never repeats. At the end the URL must be the orders page.

## s26  (~5:12)
Screen: Terminal: outputs/checkout.txt

**AZ:** Test keçir. Hər icrada yeni müştəri, fərqli ad və ünvan istifadə olunur. Test öz səbəti ilə işləyir, ona görə paralel işləyəndə də toqquşmur.

Say: Test keçir. Hər icrada yeni müştəri, fərqli ad və ünvan istifadə olunur. Test öz səbəti ilə işləyir, ona görə paralel işləyəndə də toqquşmur.

RU: Тест проходит. При каждом запуске — новый покупатель, другие имя и адрес. Тест работает со своей корзиной, поэтому не конфликтует и при параллельном запуске.

EN: The test passes. Each run uses a new customer and a different name and address. The test works with its own cart, so it doesn't clash when run in parallel.

## s27  (~5:23)
Screen: Terminal: outputs/all.txt

**AZ:** İndi bütün testləri işlədək: xam test, page object-li testlər və tam axın. Altısı da keçir.

Say: İndi bütün testləri işlədək: xam test, peyc obcektli testlər, və tam axın. Altısı da keçir.

RU: Теперь запустим все тесты: сырой тест, тесты с page object и полный сценарий. Все шесть проходят.

EN: Now let's run all the tests: the raw test, the page-object tests and the full flow. All six pass.

## s28  (~5:31)
Screen: Bullet list: POM vasitədir, məqsəd yox

**AZ:** POM məqsəd deyil, vasitədir. Bir testdə görünən modal üçün ayrıca sinif lazım deyil, metodların içində yuxu gizlətmə. Yaxşı qayda: test page object-i açmadan cümlə kimi oxunursa, abstraksiya düzgündür.

Say: pi ou em məqsəd deyil, vasitədir. Bir testdə görünən modal üçün ayrıca sinif lazım deyil. Metodların içində yuxu gizlətmə. Yaxşı qayda: test, peyc obcekti açmadan cümlə kimi oxunursa, abstraksiya düzgündür.

RU: POM — средство, а не цель. Для модального окна из одного теста отдельный класс не нужен, и не прячь паузы внутри методов. Хорошее правило: если тест читается как предложение без открытия page object, уровень абстракции верный.

EN: POM is a means, not an end. A modal used in one test doesn't need its own class, and don't hide sleeps inside methods. A good rule: if the test reads like a sentence without opening the page object, the abstraction is right.

## s29  (~5:47)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: bir sinif, bir səhifə. Lokatorlar konstruktorda. Metodlar əməliyyat edir, testlər assertion. Ortaq şeylər BasePage-də, bütün page object-lər PageManager-də, data isə faker ilə. Səbəti dəyişən test isə öz müştərisini yaradır.

Say: Xülasə: bir sinif, bir səhifə. Lokatorlar konstruktorda. Metodlar əməliyyat edir, testlər əsörşın. Ortaq şeylər beys peycdə, bütün peyc obcektlər peyc menecərdə, data isə feykər ilə. Səbəti dəyişən test isə, öz müştərisini yaradır.

RU: Итог: один класс — одна страница. Локаторы в конструкторе. Методы действуют, тесты проверяют. Общее — в BasePage, все page object — в PageManager, данные — через faker. А тест, меняющий корзину, создаёт своего покупателя.

EN: Summary: one class, one page. Locators in the constructor. Methods act, tests assert. Shared things in BasePage, all page objects in PageManager, data from faker. And a test that changes the cart creates its own customer.

## s30  (~6:06)
Screen: Title card: Növbəti: Modul 8

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda fixture-ları və test datasını öyrənəcəyik. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda fiksçərləri, və test datasını öyrənəcəyik. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле изучим фикстуры и тестовые данные. До встречи!

EN: Do the exercises on the site. In the next module we'll learn fixtures and test data. See you!
