# Playwright Kursu, Modul 8: Fixtures və test datası

Lesson page: https://rufatmalikov.com/az/course/module-8/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 7:40 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 8: Fixtures və test datası

**AZ:** Salam! Playwright kursunun səkkizinci moduluna xoş gəldin. Bu dərsdə fixture-larla tanış olacağıq və testlərdən təkrarlanan setup kodunu çıxaracağıq.

Say: Salam! Pleyrayt kursunun səkkizinci moduluna xoş gəldin. Bu dərsdə fiksçərlərlə tanış olacağıq, və testlərdən təkrarlanan setap kodunu çıxaracağıq.

RU: Привет! Добро пожаловать в восьмой модуль курса Playwright. В этом уроке познакомимся с фикстурами и уберём из тестов повторяющийся код подготовки.

EN: Hi! Welcome to the eighth module of the Playwright course. In this lesson we'll meet fixtures and remove repeated setup code from our tests.

## s02  (~0:11)
Screen: Bullet list: Bu dərsdə

**AZ:** Təsəvvür et: əllidən çox testin var və hər biri eyni səkkiz sətirlik login ilə başlayır. Fixture-lar Playwright-ın bu problemə cavabıdır: resursu yaradan, testə verən və sonra bağlayan bir sistem.

Say: Təsəvvür et: əllidən çox testin var, və hər biri eyni səkkiz sətirlik login ilə başlayır. fiksçərlər Pleyraytın bu problemə cavabıdır: resursu yaradan, testə verən, və sonra bağlayan bir sistem.

RU: Представь: у тебя больше пятидесяти тестов, и каждый начинается с одного и того же логина в восемь строк. Фикстуры — ответ Playwright на эту проблему: система, которая создаёт ресурс, отдаёт его тесту и потом закрывает.

EN: Picture this: you have over fifty tests and each one starts with the same eight-line login. Fixtures are Playwright's answer: a system that creates a resource, hands it to the test and closes it afterwards.

## s03  (~0:27)
Screen: Table: Pulsuz gələn beş fixture

**AZ:** Playwright hər testə beş fixture pulsuz verir. page, context və request hər test üçün yenidən yaradılır. browser və playwright isə worker səviyyəsindədir, yəni eyni worker-in testləri arasında paylaşılır.

Say: Pleyrayt hər testə beş fiksçər pulsuz verir. peyc, kontekst və rikvest, hər test üçün yenidən yaradılır. brauzer və pleyrayt isə vörkər səviyyəsindədir, yəni eyni vörkərin testləri arasında paylaşılır.

RU: Playwright бесплатно даёт каждому тесту пять фикстур. page, context и request создаются заново для каждого теста. А browser и playwright живут на уровне воркера, то есть общие для тестов одного воркера.

EN: Playwright gives every test five fixtures for free. page, context and request are created fresh for each test. browser and playwright are worker-level, shared by the tests of the same worker.

## s04  (~0:43)
Screen: Code: tests/builtin-fixtures.spec.ts (held)

**AZ:** Bu testdə iki fixture-ı birlikdə istifadə edirik. request ilə API-yə məhsul əlavə edirik, page ilə isə onun məhsullar səhifəsində göründüyünü yoxlayırıq.

Say: Bu testdə iki fiksçəru birlikdə istifadə edirik. rikvest ilə ey pi ay-yə məhsul əlavə edirik, peyc ilə isə onun məhsullar səhifəsində göründüyünü yoxlayırıq.

RU: В этом тесте мы используем две фикстуры вместе. Через request добавляем товар в API, а через page проверяем, что он виден на странице товаров.

EN: In this test we use two fixtures together. With request we add a product through the API, and with page we check it shows up on the products page.

## s05  (~0:56)
Screen: Terminal: outputs/builtin.txt

**AZ:** Test keçir. Biz sadəcə arqumentdə adlarını yazdıq, Playwright fixture-ları özü hazırladı və test bitəndə özü bağladı. Heç bir setup kodu yoxdur.

Say: Test keçir. Biz sadəcə arqumentdə adlarını yazdıq, Pleyrayt fiksçərləri özü hazırladı, və test bitəndə özü bağladı. Heç bir setap kodu yoxdur.

RU: Тест проходит. Мы просто написали их имена в аргументах, Playwright сам подготовил фикстуры и сам закрыл их после теста. Никакого кода подготовки.

EN: The test passes. We just wrote their names in the arguments; Playwright prepared the fixtures itself and closed them when the test ended. No setup code at all.

## s06  (~1:07)
Screen: Screenshot: images/products.png

**AZ:** Brauzerdə baxsaq, API ilə yaratdığımız Simsiz Siçan məhsullar siyahısında görünür. Data API ilə qurulur, brauzer isə nəticəni yoxlayır.

Say: Brauzerdə baxsaq, ey pi ay ilə yaratdığımız Simsiz Siçan, məhsullar siyahısında görünür. Data ey pi ay ilə qurulur, brauzer isə nəticəni yoxlayır.

RU: Если посмотреть в браузере, созданная через API «Simsiz Siçan» видна в списке товаров. Данные готовит API, а браузер проверяет результат.

EN: In the browser, the Simsiz Siçan product we created through the API shows up in the product list. The API sets up the data, the browser checks the result.

## s07  (~1:19)
Screen: Code: fixtures/auth.fixture.ts (held)

**AZ:** Öz fixture-ımızı extend ilə yazırıq. customerPage fixture-ı əvvəlcə saxlanmış sessiya faylını axtarır. Fayl yoxdursa, brauzerdə login edir və sessiyanı storageState ilə JSON faylına yazır.

Say: Öz fiksçərumuzu ikstend ilə yazırıq. kastəmər peyc fiksçəru, əvvəlcə saxlanmış sessiya faylını axtarır. Fayl yoxdursa, brauzerdə login edir, və sessiyanı storic steyt ilə Ceysən faylına yazır.

RU: Свою фикстуру пишем через extend. Фикстура customerPage сначала ищет сохранённый файл сессии. Если его нет, она логинится в браузере и записывает сессию в JSON через storageState.

EN: We write our own fixture with extend. The customerPage fixture first looks for a saved session file. If there is none, it logs in through the browser and writes the session to JSON with storageState.

## s08  (~1:34)
Screen: Code: fixtures/auth.fixture.ts (held)

**AZ:** Sonra həmin fayldan yeni kontekst açır və səhifəni await use ilə testə verir. use-dan əvvəlki hər şey setup-dır, sonrakı hər şey teardown: test bitəndə kontekst bağlanır.

Say: Sonra həmin fayldan yeni kontekst açır, və səhifəni əveyt yuz ilə testə verir. yuzdan əvvəlki hər şey setapdır, sonrakı hər şey tirdaun: test bitəndə kontekst bağlanır.

RU: Затем она открывает новый контекст из этого файла и отдаёт страницу тесту через await use. Всё до use — подготовка, всё после — очистка: после теста контекст закрывается.

EN: Then it opens a new context from that file and hands the page to the test with await use. Everything before use is setup, everything after is teardown: the context closes when the test ends.

## s09  (~1:48)
Screen: Code: tests/profile.spec.ts (typed)

**AZ:** Bu fayldan idxal edən test heç vaxt login kodu yazmır. Sadəcə customerPage istəyir və birbaşa qorunan profil səhifəsinə gedir.

Say: Bu fayldan idxal edən test, heç vaxt login kodu yazmır. Sadəcə kastəmər peyc istəyir, və birbaşa qorunan profil səhifəsinə gedir.

RU: Тест, который импортирует этот файл, никогда не пишет код логина. Он просто просит customerPage и сразу идёт на защищённую страницу профиля.

EN: A test that imports from this file never writes login code. It just asks for customerPage and goes straight to the protected profile page.

## s10  (~1:58)
Screen: Terminal: outputs/profile1.txt

**AZ:** Birinci işlətmədə fixture brauzerdə login etdi və sessiyanı keşlədi. Test 413 millisaniyə çəkdi.

Say: Birinci işlətmədə fiksçər brauzerdə login etdi, və sessiyanı keşlədi. Test dörd yüz on üç millisaniyə çəkdi.

RU: При первом запуске фикстура залогинилась в браузере и закешировала сессию. Тест занял 413 миллисекунд.

EN: On the first run the fixture logged in through the browser and cached the session. The test took 413 milliseconds.

## s11  (~2:07)
Screen: Terminal: outputs/profile2.txt

**AZ:** İkinci dəfə login yoxdur: sessiya keşlənmiş JSON faylından yüklənir və test təxminən iki dəfə sürətli bitir.

Say: İkinci dəfə login yoxdur: sessiya keşlənmiş Ceysən faylından yüklənir, və test təxminən iki dəfə sürətli bitir.

RU: Во второй раз логина нет: сессия загружается из закешированного JSON, и тест заканчивается примерно вдвое быстрее.

EN: The second time there's no login: the session loads from the cached JSON and the test finishes about twice as fast.

## s12  (~2:16)
Screen: Code: fixtures/pages.fixture.ts (held)

**AZ:** Fixture-lar Page Object Model ilə təbii birləşir. Hər page object-i fixture kimi elan edirik və testin page fixture-ı ilə qururuq. Sonda expect-i də ixrac edirik ki, test hər şeyi bir fayldan idxal etsin.

Say: fiksçərlər peyc obcekt madl ilə təbii birləşir. Hər peyc obcekti fiksçər kimi elan edirik, və testin peyc fiksçəru ilə qururuq. Sonda ekspekti də ixrac edirik ki, test hər şeyi bir fayldan idxal etsin.

RU: Фикстуры естественно сочетаются с Page Object Model. Объявляем каждый page object фикстурой и строим его из фикстуры page. В конце экспортируем и expect, чтобы тест импортировал всё из одного файла.

EN: Fixtures pair naturally with the Page Object Model. We declare each page object as a fixture and build it from the test's page fixture. At the end we also export expect, so the test imports everything from one file.

## s13  (~2:33)
Screen: Code: fixtures/pages.fixture.ts (held)

**AZ:** Bir fixture də əlavə edirik: freshCustomer. Modul yeddidə gördük ki, paralel testlər eyni müştəri ilə daxil olanda bir səbəti paylaşır və bir-birini pozur. Bu fixture hər test üçün qeydiyyat forması ilə tamamilə yeni müştəri yaradır. Qeydiyyat onu dərhal daxil edir, ona görə test boş səbətlə başlayır. E-poçtda UUID var, heç vaxt təkrarlanmır.

Say: Bir fiksçər də əlavə edirik: freş kastəmər. Modul yeddidə gördük ki, paralel testlər eyni müştəri ilə daxil olanda bir səbəti paylaşır, və bir-birini pozur. Bu fiksçər hər test üçün qeydiyyat forması ilə tamamilə yeni müştəri yaradır. Qeydiyyat onu dərhal daxil edir, ona görə test boş səbətlə başlayır. E-poçtda yu-yu-ay-di var, heç vaxt təkrarlanmır.

RU: Добавляем ещё одну фикстуру: freshCustomer. В седьмом модуле мы видели, что параллельные тесты под одним покупателем делят одну корзину и мешают друг другу. Эта фикстура для каждого теста регистрирует совершенно нового покупателя через форму. Регистрация сразу его авторизует, поэтому тест начинается с пустой корзиной. В email есть UUID, он никогда не повторяется.

EN: We add one more fixture: freshCustomer. In Module 7 we saw that parallel tests logged in as the same customer share one cart and break each other. This fixture registers a brand-new customer through the form for each test. Registration logs them straight in, so the test starts with an empty cart. The email has a UUID, so it never repeats.

## s14  (~3:00)
Screen: Code: tests/cart.spec.ts (typed)

**AZ:** Test əməliyyatların təmiz siyahısına çevrilir: freshCustomer istə, məhsul əlavə et, səbəti aç. Nə login kodu var, nə new LoginPage, Playwright hamısını özü inject edir. Hər testin öz müştərisi olduğu üçün paralel testlər bir-birinin səbətinə toxunmur.

Say: Test əməliyyatların təmiz siyahısına çevrilir: freş kastəmər istə, məhsul əlavə et, səbəti aç. Nə login kodu var, nə nyu loqin peyc, Pleyrayt hamısını özü incekt edir. Hər testin öz müştərisi olduğu üçün, paralel testlər bir-birinin səbətinə toxunmur.

RU: Тест превращается в чистый список действий: запросить freshCustomer, добавить товар, открыть корзину. Ни кода логина, ни new LoginPage — Playwright всё внедряет сам. У каждого теста свой покупатель, поэтому параллельные тесты не трогают чужую корзину.

EN: The test becomes a clean list of actions: ask for freshCustomer, add a product, open the cart. No login code and no new LoginPage; Playwright injects it all. Each test has its own customer, so parallel tests never touch each other's cart.

## s15  (~3:20)
Screen: Terminal: outputs/cart.txt

**AZ:** Səbətdə bir məhsul var və test keçir. Sıfır login və sıfır konstruksiya kodu.

Say: Səbətdə bir məhsul var, və test keçir. Sıfır login, və sıfır konstruksiya kodu.

RU: В корзине один товар, тест проходит. Ноль кода логина и конструирования.

EN: There's one item in the cart and the test passes. Zero login code, zero construction code.

## s16  (~3:27)
Screen: Table: scope seçimi

**AZ:** scope seçimi fixture-ın nə vaxt yaradılıb bağlandığını idarə edir. Test-scoped fixture hər test üçün yenidən yaradılır, worker-scoped isə hər worker prosesi üçün bir dəfə yaradılır və onun bütün testlərində istifadə olunur.

Say: skoup seçimi, fiksçərun nə vaxt yaradılıb bağlandığını idarə edir. Test skouplu fiksçər, hər test üçün yenidən yaradılır. vörkər skouplu isə, hər vörkər prosesi üçün bir dəfə yaradılır, və onun bütün testlərində istifadə olunur.

RU: Параметр scope управляет тем, когда фикстура создаётся и закрывается. Фикстура уровня теста создаётся заново для каждого теста, а уровня воркера — один раз на процесс воркера и используется всеми его тестами.

EN: The scope option controls when a fixture is created and torn down. A test-scoped fixture is rebuilt for every test; a worker-scoped one is created once per worker process and reused by all its tests.

## s17  (~3:45)
Screen: Code: fixtures/scopes.fixture.ts (held)

**AZ:** Worker fixture-ı massiv şəklində yazılır: funksiya və scope worker seçimi. Onu yalnız bahalı, vəziyyətsiz, yalnız oxunan resurslar üçün işlət. Şübhə olduqda test-scoped saxla, çünki paylaşılan vəziyyət testləri çirkləndirir.

Say: vörkər fiksçəru massiv şəklində yazılır: funksiya, və skoup vörkər seçimi. Onu yalnız bahalı, vəziyyətsiz, yalnız oxunan resurslar üçün işlət. Şübhə olduqda test skouplu saxla, çünki paylaşılan vəziyyət testləri çirkləndirir.

RU: Фикстура воркера пишется массивом: функция и опция scope: 'worker'. Используй её только для дорогих ресурсов без состояния, только для чтения. Если сомневаешься, оставляй уровень теста: общее состояние загрязняет тесты.

EN: A worker fixture is written as an array: the function plus the scope: 'worker' option. Use it only for expensive, stateless, read-only resources. When in doubt, keep it test-scoped, because shared state contaminates tests.

## s18  (~4:03)
Screen: Terminal: outputs/npm-faker.txt

**AZ:** Sabit kodlanmış stringlər testlər arasında görünməz asılılıq yaradır. Ona görə faker paketini quraşdırırıq: o, hər işlətmədə real görünüşlü təsadüfi data yaradır.

Say: Sabit kodlanmış stringlər, testlər arasında görünməz asılılıq yaradır. Ona görə feykər paketini quraşdırırıq: o, hər işlətmədə real görünüşlü təsadüfi data yaradır.

RU: Жёстко прописанные строки создают невидимую зависимость между тестами. Поэтому ставим пакет faker: при каждом запуске он генерирует реалистичные случайные данные.

EN: Hard-coded strings create invisible dependencies between tests. So we install faker: it generates realistic random data on every run.

## s19  (~4:16)
Screen: Code: fixtures/test-data.fixture.ts (held)

**AZ:** Test-data fixture-ı bütün data yaratmanı bir yerə toplayır. newUser və newProduct dəyər yox, factory funksiyası verir: hər çağırış təzə istifadəçi və ya məhsul qaytarır. E-poçta UUID qoyuruq, çünki istifadəçilər bazada qalır və e-poçt hər işlətmədə unikal olmalıdır.

Say: Test data fiksçəru, bütün data yaratmanı bir yerə toplayır. nyu yuzər və nyu prodakt dəyər yox, fabrik funksiyası verir: hər çağırış təzə istifadəçi, və ya məhsul qaytarır. E-poçta yu-yu-ay-di qoyuruq, çünki istifadəçilər bazada qalır, və e-poçt hər işlətmədə unikal olmalıdır.

RU: Фикстура тестовых данных собирает всю генерацию данных в одном месте. newUser и newProduct отдают не значение, а функцию-фабрику: каждый вызов возвращает нового пользователя или товар. В email добавляем UUID, потому что пользователи остаются в базе, и email должен быть уникальным при каждом запуске.

EN: The test-data fixture keeps all data generation in one place. newUser and newProduct hand out a factory function, not a value: every call returns a fresh user or product. We put a UUID in the email, because users stay in the database and the email must be unique on every run.

## s20  (~4:38)
Screen: Code: tests/register.spec.ts (typed)

**AZ:** Testdə newUser-i çağırırıq və qeydiyyat formasını təsadüfi ad, e-poçt və parolla doldururuq. Eyni testdə onu iki dəfə çağırsan, iki fərqli istifadəçi alırsan.

Say: Testdə nyu yuzəri çağırırıq, və qeydiyyat formasını təsadüfi ad, e-poçt və parolla doldururuq. Eyni testdə onu iki dəfə çağırsan, iki fərqli istifadəçi alırsan.

RU: В тесте вызываем newUser и заполняем форму регистрации случайным именем, почтой и паролем. Если вызвать дважды в одном тесте, получишь двух разных пользователей.

EN: In the test we call newUser and fill the registration form with a random name, email and password. Call it twice in one test and you get two different users.

## s21  (~4:51)
Screen: Terminal: outputs/register.txt

**AZ:** Qeydiyyat keçdi. Hər işlətmədə yeni e-poçt olduğu üçün testlər bir-biri ilə toqquşmur.

Say: Qeydiyyat keçdi. Hər işlətmədə yeni e-poçt olduğu üçün, testlər bir-biri ilə toqquşmur.

RU: Регистрация прошла. Почта каждый раз новая, поэтому тесты не конфликтуют друг с другом.

EN: Registration passed. Each run uses a new email, so tests don't collide with each other.

## s22  (~4:58)
Screen: Code: .env.example (typed)

**AZ:** Kimlik məlumatları və əsas URL test fayllarında sabit kodlanmamalıdır. Onları git-ə düşməyən .env faylında saxlayırıq, repoya isə yalnız dəyərsiz nümunə, .env.example düşür.

Say: Kimlik məlumatları və əsas yu ar el, test fayllarında sabit kodlanmamalıdır. Onları gitə düşməyən dot env faylında saxlayırıq. Repoya isə yalnız dəyərsiz nümunə, dot env iqzampl düşür.

RU: Учётные данные и базовый URL не должны быть зашиты в тестовых файлах. Храним их в файле .env, который не попадает в git, а в репозиторий кладём только пример без значений, .env.example.

EN: Credentials and the base URL should never be hard-coded in test files. We keep them in a .env file that stays out of git; only an example without real values, .env.example, goes into the repo.

## s23  (~5:13)
Screen: Code: playwright.config.ts (typed)

**AZ:** dotenv paketini quraşdırıb konfiqurasiyada dotenv.config çağırırıq. baseURL indi process.env-dən gəlir, fixture-larda da literal yerinə process.env oxuyuruq. CI-də eyni dəyişənləri pipeline sirləri kimi qoyursan.

Say: dot env paketini quraşdırıb, konfiqurasiyada dot env konfiq çağırırıq. beys yu-ar-el indi proses dot env-dən gəlir, fiksçərlərdə də literal yerinə proses dot env oxuyuruq. si ay-də eyni dəyişənləri, pipeline sirləri kimi qoyursan.

RU: Ставим пакет dotenv и вызываем dotenv.config в конфигурации. baseURL теперь берётся из process.env, и в фикстурах мы тоже читаем process.env вместо литералов. В CI те же переменные задаются как секреты пайплайна.

EN: We install dotenv and call dotenv.config in the config. baseURL now comes from process.env, and fixtures read process.env instead of literals too. In CI you set the same variables as pipeline secrets.

## s24  (~5:31)
Screen: Code: fixtures/clean-db.fixture.ts (typed)

**AZ:** Fixture-ın həyat dövrü sadədir: use-dan əvvəlki kod testdən əvvəl, sonrakı kod testdən sonra işləyir. Burada hər testdən əvvəl API ilə verilənlər bazasını sıfırlayırıq.

Say: fiksçərun həyat dövrü sadədir: yuzdan əvvəlki kod testdən əvvəl, sonrakı kod testdən sonra işləyir. Burada hər testdən əvvəl, ey pi ay ilə verilənlər bazasını sıfırlayırıq.

RU: Жизненный цикл фикстуры прост: код до use выполняется перед тестом, код после — после теста. Здесь мы перед каждым тестом сбрасываем базу данных через API.

EN: A fixture's lifecycle is simple: code before use runs before the test, code after it runs afterwards. Here we reset the database through the API before every test.

## s25  (~5:45)
Screen: Code: fixtures/clean-db.fixture.ts (held)

**AZ:** Sıfırlamanı test faylındakı beforeEach-də yox, fixture içində saxla. Belə olduqda test yarıda uğursuz olsa belə, sıfırlama zəmanətlidir.

Say: Sıfırlamanı test faylındakı bifor içdə yox, fiksçər içində saxla. Belə olduqda, test yarıda uğursuz olsa belə, sıfırlama zəmanətlidir.

RU: Держи сброс не в beforeEach тестового файла, а внутри фикстуры. Тогда он гарантирован, даже если тест упадёт на полпути.

EN: Keep the reset inside a fixture, not in a beforeEach in the test file. That way it's guaranteed even if a test fails halfway.

## s26  (~5:56)
Screen: Bullet list: Sıfırlama və paralel testlər

**AZ:** Bir xəbərdarlıq var. Sıfırlama yalnız bu testin datasını yox, bütün bazanı silir. Testlər paralel işləyəndə bir worker-dəki sıfırlama digər worker-lərin indicə yaratdığı istifadəçiləri, səbətləri və məhsulları da silir. Ona görə hər testdən əvvəl sıfırlamanı yalnız testlər bir-bir işləyəndə istifadə et.

Say: Bir xəbərdarlıq var. Sıfırlama yalnız bu testin datasını yox, bütün bazanı silir. Testlər paralel işləyəndə, bir vörkərdəki sıfırlama digər vörkərlərin indicə yaratdığı istifadəçiləri, səbətləri, və məhsulları da silir. Ona görə hər testdən əvvəl sıfırlamanı, yalnız testlər bir-bir işləyəndə istifadə et.

RU: Есть одно предупреждение. Сброс стирает не только данные этого теста, а всю базу. При параллельном запуске сброс в одном воркере удаляет пользователей, корзины и товары, которые только что создали тесты в других воркерах. Поэтому сброс перед каждым тестом используй только когда тесты идут по одному.

EN: One warning. A reset wipes the whole database, not just this test's data. In a parallel run, a reset in one worker also deletes the users, carts and products that tests in other workers have just created. So use a reset before every test only when tests run one at a time.

## s27  (~6:20)
Screen: Code: global-setup.ts (typed)

**AZ:** Paralel paket üçün bazanı bir dəfə, heç bir worker başlamadan əvvəl sıfırlayırıq. Bunu global setup faylı edir, konfiqurasiyada isə globalSetup sətri onu göstərir. Sonra hər test öz datasını özü gətirir, məsələn freshCustomer və newUser.

Say: Paralel paket üçün bazanı bir dəfə, heç bir vörkər başlamadan əvvəl sıfırlayırıq. Bunu qlobal setap faylı edir, konfiqurasiyada isə qlobal setap sətri onu göstərir. Sonra hər test öz datasını özü gətirir, məsələn freş kastəmər və nyu yuzər.

RU: Для параллельного набора сбрасываем базу один раз, до старта любого воркера. Это делает файл global setup, а строка globalSetup в конфигурации указывает на него. Дальше каждый тест приносит свои данные сам, например freshCustomer и newUser.

EN: For a parallel suite we reset the database once, before any worker starts. A global setup file does that, and the globalSetup line in the config points to it. Then every test brings its own data, like freshCustomer and newUser.

## s28  (~6:39)
Screen: Code: fixtures/index.ts (typed)

**AZ:** Bir neçə fixture faylını mergeTests ilə tək idxala birləşdiririk. Spec faylları artıq ayrı-ayrı fayllardan yox, yalnız fixtures qovluğundan idxal edir.

Say: Bir neçə fiksçər faylını mörc tests ilə tək idxala birləşdiririk. Spek faylları artıq ayrı-ayrı fayllardan yox, yalnız fiksçərs qovluğundan idxal edir.

RU: Несколько файлов фикстур объединяем в один импорт через mergeTests. Spec-файлы теперь импортируют только из папки fixtures, а не из отдельных файлов.

EN: We merge several fixture files into a single import with mergeTests. Spec files now import only from the fixtures folder, not from separate files.

## s29  (~6:51)
Screen: Code: tests/workflow.spec.ts (typed)

**AZ:** Bu test birləşdirilmiş faylı idxal edir və həm customerPage, həm də newUser alır. İki newUser çağırışının fərqli e-poçt verdiyini də yoxlayırıq.

Say: Bu test birləşdirilmiş faylı idxal edir, və həm kastəmər peyc, həm də nyu yuzər alır. İki nyu yuzər çağırışının fərqli e-poçt verdiyini də yoxlayırıq.

RU: Этот тест импортирует объединённый файл и получает и customerPage, и newUser. Заодно проверяем, что два вызова newUser дают разные почты.

EN: This test imports the merged file and gets both customerPage and newUser. We also check that two newUser calls give different emails.

## s30  (~7:03)
Screen: Terminal: outputs/all.txt

**AZ:** İndi bütün paketi işlədək. dotenv .env faylından beş dəyişən yükləyir və beş testin hamısı keçir.

Say: İndi bütün paketi işlədək. dot env, dot env faylından beş dəyişən yükləyir, və beş testin hamısı keçir.

RU: Теперь запустим весь набор. dotenv загружает пять переменных из .env, и все пять тестов проходят.

EN: Now let's run the whole suite. dotenv loads five variables from .env and all five tests pass.

## s31  (~7:12)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: use-dan əvvəl setup, sonra teardown. Auth-u storageState ilə keşlə, scope-u test səviyyəsində saxla. Səbəti dəyişən hər testə öz müştərisini ver. Data üçün faker, sirlər üçün .env, birləşdirmək üçün isə mergeTests.

Say: Xülasə: yuzdan əvvəl setap, sonra tirdaun. Auth-u storic steyt ilə keşlə, skoupu test səviyyəsində saxla. Səbəti dəyişən hər testə öz müştərisini ver. Data üçün feykər, sirlər üçün dot env, birləşdirmək üçün isə mörc tests.

RU: Итог: до use — подготовка, после — очистка. Кешируй авторизацию через storageState, держи scope на уровне теста. Каждому тесту, который меняет корзину, — своего покупателя. Данные — через faker, секреты — в .env, а объединяй через mergeTests.

EN: Summary: setup before use, teardown after. Cache auth with storageState and keep scope at test level. Give every test that changes a cart its own customer. Faker for data, .env for secrets, and mergeTests to combine.

## s32  (~7:30)
Screen: Title card: Növbəti: Modul 9

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda API testlərinə və şəbəkəni ələ keçirməyə keçəcəyik. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda ey pi ay testlərinə, və şəbəkəni ələ keçirməyə keçəcəyik. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле перейдём к API-тестам и перехвату сети. До встречи!

EN: Do the exercises on the site. In the next module we'll move on to API tests and intercepting the network. See you!
