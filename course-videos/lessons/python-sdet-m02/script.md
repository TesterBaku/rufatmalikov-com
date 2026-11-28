# Python for SDETs, Modul 2: Fixtures və parametrize

Lesson page: https://rufatmalikov.com/az/python-sdet/module-2/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 5:29 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 2: Fixtures və parametrize

**AZ:** Salam! Python for SDETs kursunun ikinci moduluna xoş gəldin. Bu dərsdə quraşdırmanı təkrarlamağı dayandırırıq.

Say: Salam! Paytan for Es-Di-İ-Tiz kursunun ikinci moduluna xoş gəldin. Bu dərsdə quraşdırmanı təkrarlamağı dayandırırıq.

RU: Привет! Добро пожаловать во второй модуль курса Python for SDETs. В этом уроке перестаём повторять подготовку в каждом тесте.

EN: Hi! Welcome to the second module of Python for SDETs. In this lesson we stop repeating setup.

## s02  (~0:09)
Screen: Bullet list: Bu dərsdə

**AZ:** Quraşdırmanı fixture-lərə ayıracaq, onlara söküş və düzgün scope verəcək, conftest.py ilə bölüşəcək, bir testi çoxlu giriş üzərində işlədəcək və testləri marker-lərlə etiketləyəcəyik.

Say: Quraşdırmanı fiksçərlərə ayıracaq, onlara söküş və düzgün skoup verəcək, konftest nöqtə pay ilə bölüşəcək, bir testi çoxlu giriş üzərində işlədəcək, və testləri markərlərlə etiketləyəcəyik.

RU: Мы вынесем подготовку в фикстуры, дадим им очистку и правильный scope, поделимся ими через conftest.py, запустим один тест на многих входных данных и пометим тесты маркерами.

EN: We'll move setup into fixtures, give them teardown and the right scope, share them with conftest.py, run one test over many inputs, and tag tests with markers.

## s03  (~0:24)
Screen: Code: repeated_setup.py (typed)

**AZ:** Modul 1-dəki iki testə bax: hər biri eyni base URL-i yenidən qurur və eyni sorğunu təkrarlayır.

Say: Birinci moduldakı iki testə bax: hər biri eyni beyz yu ar eli yenidən qurur, və eyni sorğunu təkrarlayır.

RU: Посмотри на два теста из модуля 1: каждый заново собирает тот же базовый URL и повторяет тот же запрос.

EN: Look at two tests from Module 1: each rebuilds the same base URL and repeats the same request.

## s04  (~0:33)
Screen: Code: repeated_setup.py (held)

**AZ:** URL dəyişsə, ya da hər test təmiz bazadan başlamalı olsa, hər testi redaktə etməli olardın. Fixture-lər testlərin ehtiyac duyduğunu hazırlamaq üçün bir yer verir.

Say: yu ar el dəyişsə, ya da hər test təmiz bazadan başlamalı olsa, hər testi redaktə etməli olardın. fiksçərlər, testlərin ehtiyac duyduğunu hazırlamaq üçün bir yer verir.

RU: Если URL изменится или каждый тест должен начинаться с чистой базы, пришлось бы править каждый тест. Фикстуры дают одно место, где готовится всё, что нужно тестам.

EN: If the URL changes, or every test should start from a clean database, you'd have to edit every test. Fixtures give you one place to prepare what tests need.

## s05  (~0:46)
Screen: Code: tests/test_fixtures_intro.py (typed)

**AZ:** Fixture @pytest.fixture ilə dekorasiya edilmiş funksiyadır. Test onu istəmək üçün sadəcə adını öz parametr siyahısına yazır.

Say: fiksçər, Paytest fiksçər dekoratoru ilə işarələnmiş funksiyadır. Test onu istəmək üçün, sadəcə adını öz parametr siyahısına yazır.

RU: Фикстура — это функция с декоратором @pytest.fixture. Чтобы запросить её, тест просто пишет её имя в списке своих параметров.

EN: A fixture is a function decorated with @pytest.fixture. To request it, a test just puts its name in its parameter list.

## s06  (~0:57)
Screen: Code: tests/test_fixtures_intro.py (held)

**AZ:** pytest adı uyğunlaşdırır, fixture-i işlədir və qaytardığı dəyəri testə ötürür. Bu, dependency injection-dır: test nəyə ehtiyacı olduğunu deyir, pytest onu təmin edir.

Say: Paytest adı uyğunlaşdırır, fiksçəri işlədir, və qaytardığı dəyəri testə ötürür. Bu, dipendənsi incekşındır: test nəyə ehtiyacı olduğunu deyir, Paytest onu təmin edir.

RU: pytest сопоставляет имя, запускает фикстуру и передаёт тесту возвращённое значение. Это dependency injection: тест говорит, что ему нужно, а pytest это даёт.

EN: pytest matches the name, runs the fixture and passes its return value to the test. That's dependency injection: the test says what it needs, pytest provides it.

## s07  (~1:10)
Screen: Terminal: outputs/intro.txt

**AZ:** İşlədirik və test keçir. base_url artıq qlobal dəyişən deyil, fixture-dən gəlir, heç bir əllə çağırış yoxdur.

Say: İşlədirik, və test keçir. beyz yu ar el artıq qlobal dəyişən deyil, fiksçərdən gəlir, heç bir əllə çağırış yoxdur.

RU: Запускаем — тест проходит. base_url больше не глобальная переменная, он приходит из фикстуры, без ручного вызова.

EN: We run it and the test passes. base_url is no longer a global; it comes from the fixture, with no manual call.

## s08  (~1:20)
Screen: Code: tests/test_session_fixture.py (held)

**AZ:** Real quraşdırma çox vaxt sonradan təmizləmə tələb edir. yield edən fixture-də yield-dən əvvəlki kod quraşdırmadır, dəyər testə ötürülür, sonrakı kod isə söküşdür.

Say: Real quraşdırma çox vaxt sonradan təmizləmə tələb edir. yild edən fiksçərdə, yilddən əvvəlki kod quraşdırmadır, dəyər testə ötürülür, sonrakı kod isə söküşdür.

RU: Реальная подготовка часто требует очистки после. В фикстуре с yield код до yield — подготовка, значение уходит в тест, а код после — очистка.

EN: Real setup often needs cleanup afterwards. In a fixture that yields, the code before yield is setup, the value goes to the test, and the code after is teardown.

## s09  (~1:32)
Screen: Terminal: outputs/session.txt

**AZ:** Test sessiya ilə işləyir və keçir. Söküş test uğursuz olsa belə işləyir, ona görə try/finally lazım deyil, bunu pytest təmin edir.

Say: Test sessiya ilə işləyir, və keçir. Söküş, test uğursuz olsa belə işləyir, ona görə tray faynəli lazım deyil, bunu Paytest təmin edir.

RU: Тест работает через сессию и проходит. Очистка выполняется, даже если тест упал, поэтому try/finally не нужен — это гарантирует pytest.

EN: The test uses the session and passes. Teardown runs even if the test fails, so you don't need try/finally; pytest guarantees it.

## s10  (~1:43)
Screen: Code: tests/test_scope.py (held)

**AZ:** Standart olaraq fixture hər test üçün bir dəfə işləyir. Burada base_url bütün icra üçün bir dəfə qurulur, məhsul siyahısı isə fayl başına bir dəfə gətirilir.

Say: Standart olaraq, fiksçər hər test üçün bir dəfə işləyir. Burada beyz yu ar el bütün icra üçün bir dəfə qurulur, məhsul siyahısı isə, fayl başına bir dəfə gətirilir.

RU: По умолчанию фикстура выполняется один раз на тест. Здесь base_url создаётся один раз на весь прогон, а список товаров загружается один раз на файл.

EN: By default a fixture runs once per test. Here base_url is built once for the whole run, and the product list is fetched once per file.

## s11  (~1:57)
Screen: Table: Scope: nə qədər tez-tez işləyir

**AZ:** Dörd scope var: function, class, module və session. Daha geniş scope daha sürətlidir, amma testlər vəziyyəti bölüşür.

Say: Dörd skoup var: fankşın, klas, modyul və seşın. Daha geniş skoup daha sürətlidir, amma testlər vəziyyəti bölüşür.

RU: Есть четыре scope: function, class, module и session. Более широкий scope быстрее, но тесты делят общее состояние.

EN: There are four scopes: function, class, module and session. A wider scope is faster, but tests share state.

## s12  (~2:06)
Screen: Terminal: outputs/scope.txt

**AZ:** Hər iki test eyni məhsul siyahısını işlədir və keçir. Düzgün olan ən dar scope-u seç: base_url kimi yalnız oxunan verilən üçün geniş scope yaxşıdır, testin dəyişdirdiyi şey üçün risklidir.

Say: Hər iki test eyni məhsul siyahısını işlədir, və keçir. Düzgün olan ən dar skoupu seç: beyz yu ar el kimi yalnız oxunan verilən üçün geniş skoup yaxşıdır, testin dəyişdirdiyi şey üçün isə risklidir.

RU: Оба теста используют один список товаров и проходят. Выбирай самый узкий подходящий scope: широкий хорош для данных только для чтения, вроде base_url, и рискован для того, что тест меняет.

EN: Both tests use the same product list and pass. Pick the narrowest scope that's correct: a wide scope is fine for read-only data like base_url, risky for anything a test changes.

## s13  (~2:22)
Screen: Code: tests/conftest.py (held)

**AZ:** Hər test faylında lazım olan fixture-lər conftest.py adlı xüsusi fayla gedir. pytest onu avtomatik yükləyir, import lazım deyil. Burada base_url, api və reset_db var.

Say: Hər test faylında lazım olan fiksçərlər, konftest nöqtə pay adlı xüsusi fayla gedir. Paytest onu avtomatik yükləyir, import lazım deyil. Burada beyz yu ar el, ey pi ay və riset di bi var.

RU: Фикстуры, нужные в каждом тестовом файле, идут в особый файл conftest.py. pytest загружает его сам, импорт не нужен. Здесь base_url, api и reset_db.

EN: Fixtures you want in every test file go into a special file called conftest.py. pytest loads it automatically, no import needed. Here we have base_url, api and reset_db.

## s14  (~2:37)
Screen: Code: tests/conftest.py (held)

**AZ:** reset_db SDET super-gücüdür: testdən əvvəl tətbiqi yenidən səpir. Beləcə hər test məlum vəziyyətdən başlayır və testlər bir-birini korlaya bilmir.

Say: riset di bi, Es-Di-İ-Ti super-gücüdür: testdən əvvəl tətbiqi yenidən səpir. Beləcə hər test məlum vəziyyətdən başlayır, və testlər bir-birini korlaya bilmir.

RU: reset_db — суперсила SDET: перед тестом он заново наполняет приложение данными. Так каждый тест стартует из известного состояния, и тесты не портят друг другу данные.

EN: reset_db is an SDET superpower: it reseeds the app before the test. So every test starts from a known state and tests can't corrupt each other.

## s15  (~2:49)
Screen: Code: tests/test_uses_conftest.py (typed)

**AZ:** İndi tests qovluğundakı istənilən test bu fixture-ləri birbaşa istəyə bilər. Təmiz bazada həmişə 15 məhsul olur.

Say: İndi tests qovluğundakı istənilən test, bu fiksçərləri birbaşa istəyə bilər. Təmiz bazada həmişə on beş məhsul olur.

RU: Теперь любой тест в папке tests может напрямую запросить эти фикстуры. В чистой базе всегда 15 товаров.

EN: Now any test in the tests folder can request these fixtures directly. A clean database always has 15 products.

## s16  (~2:59)
Screen: Terminal: outputs/conftest.txt

**AZ:** Test keçir. Faylda heç bir import yoxdur, üç fixture-in hamısı conftest.py-dən gəlir.

Say: Test keçir. Faylda heç bir import yoxdur, üç fiksçərin hamısı konftest nöqtə paydən gəlir.

RU: Тест проходит. В файле нет ни одного импорта, все три фикстуры приходят из conftest.py.

EN: The test passes. There's no import in the file; all three fixtures come from conftest.py.

## s17  (~3:06)
Screen: Code: tests/test_parametrize.py (held)

**AZ:** Eyni məntiq bir neçə giriş üzərində işləməlidirsə, funksiyanı kopyalama, onu parametrizə et. pytest testi siyahıdakı hər dəyər üçün bir dəfə işlədir.

Say: Eyni məntiq bir neçə giriş üzərində işləməlidirsə, funksiyanı kopyalama, onu pərəmətrayz et. Paytest testi, siyahıdakı hər dəyər üçün bir dəfə işlədir.

RU: Если одна и та же логика должна работать на нескольких входах, не копируй функцию, а параметризуй её. pytest запускает тест по разу для каждого значения из списка.

EN: If the same logic must run over several inputs, don't copy the function; parametrize it. pytest runs the test once for each value in the list.

## s18  (~3:19)
Screen: Terminal: outputs/param.txt

**AZ:** Nəticədə üç müstəqil test görürük, hər birinin adında öz kateqoriyası var. Hər biri ayrıca bildirilir.

Say: Nəticədə üç müstəqil test görürük, hər birinin adında öz kateqoriyası var. Hər biri ayrıca bildirilir.

RU: В результате видим три независимых теста, у каждого в имени своя категория. Каждый отчитывается отдельно.

EN: We get three independent tests, each with its own category in the name. Each one is reported separately.

## s19  (~3:27)
Screen: Code: tests/test_login_states.py (held)

**AZ:** Sətir başına bir neçə arqument də ötürə bilərsən: email, parol və gözlənilən status. Giriş və gözlənilən çıxış cədvəlləri API testinin əsasıdır.

Say: Sətir başına bir neçə arqument də ötürə bilərsən: imeyl, parol və gözlənilən status. Giriş və gözlənilən çıxış cədvəlləri, ey pi ay testinin əsasıdır.

RU: В строке можно передать и несколько аргументов: email, пароль и ожидаемый статус. Таблицы «вход — ожидаемый выход» — основа API-тестирования.

EN: You can pass several arguments per row: email, password and the expected status. Input-and-expected-output tables are the backbone of API testing.

## s20  (~3:39)
Screen: Terminal: outputs/login.txt

**AZ:** Bir funksiya həm uğurlu girişi, həm də iki uğursuzluq halını əhatə edir: 200, 401 və 400. Dördüncü hal isə sadəcə bir sətirdir.

Say: Bir funksiya, həm uğurlu girişi, həm də iki uğursuzluq halını əhatə edir: iki yüz, dörd yüz bir və dörd yüz. Dördüncü hal isə, sadəcə bir sətirdir.

RU: Одна функция покрывает и успешный вход, и два случая ошибки: 200, 401 и 400. А четвёртый случай — всего одна строка.

EN: One function covers the happy login and two failure cases: 200, 401 and 400. A fourth case is just one more row.

## s21  (~3:51)
Screen: Code: tests/test_markers.py (typed)

**AZ:** Marker testi etiketləyir ki, alt-dəsti işlədə və ya necə işlədiyini dəyişə biləsən. Daxili skip testi buraxır, xfail isə uğursuzluğa dözür.

Say: markər testi etiketləyir ki, alt-dəsti işlədə, və ya necə işlədiyini dəyişə biləsən. Daxili skip testi buraxır, eks feyl isə uğursuzluğa dözür.

RU: Маркер помечает тест, чтобы можно было запустить подмножество или изменить, как он выполняется. Встроенный skip пропускает тест, а xfail терпит его падение.

EN: A marker tags a test so you can run a subset or change how it runs. The built-in skip skips a test, and xfail tolerates its failure.

## s22  (~4:03)
Screen: Terminal: outputs/markers.txt

**AZ:** Biri SKIPPED, digəri XFAIL olur, səbəbləri də yanında yazılır. Gözlənilən uğursuzluq dəsti sındırmır.

Say: Biri skipt, digəri eks feyl olur, səbəbləri də yanında yazılır. Gözlənilən uğursuzluq, dəsti sındırmır.

RU: Один тест SKIPPED, другой XFAIL, рядом указаны причины. Ожидаемое падение не ломает набор.

EN: One is SKIPPED, the other XFAIL, with the reasons shown next to them. An expected failure doesn't break the suite.

## s23  (~4:11)
Screen: Code: pytest.ini (typed)

**AZ:** Öz marker-lərini pytest.ini-də qeydiyyatdan keçir ki, pytest naməlum adlar barədə xəbərdarlıq etməsin. Burada smoke və api var.

Say: Öz markərlərini Paytest nöqtə inidə qeydiyyatdan keçir ki, Paytest naməlum adlar barədə xəbərdarlıq etməsin. Burada smouk və ey pi ay var.

RU: Свои маркеры регистрируй в pytest.ini, чтобы pytest не предупреждал о неизвестных именах. Здесь это smoke и api.

EN: Register your own markers in pytest.ini so pytest doesn't warn about unknown names. Here we have smoke and api.

## s24  (~4:22)
Screen: Code: tests/test_tagged.py (typed)

**AZ:** Testə bir neçə marker qoymaq olar: bu test həm smoke, həm də api ilə etiketlənib.

Say: Testə bir neçə markər qoymaq olar: bu test həm smouk, həm də ey pi ay ilə etiketlənib.

RU: На тест можно повесить несколько маркеров: этот помечен и smoke, и api.

EN: A test can carry several markers: this one is tagged both smoke and api.

## s25  (~4:30)
Screen: Terminal: outputs/smoke.txt

**AZ:** pytest -m smoke işlədirik: on doqquz testdən yalnız biri seçilir. Yadda saxla: -m marker-ə görə, -k isə ada görə seçir.

Say: Paytest tire em smouk işlədirik: on doqquz testdən yalnız biri seçilir. Yadda saxla: tire em markərə görə, tire key isə ada görə seçir.

RU: Запускаем pytest -m smoke: из девятнадцати тестов выбран только один. Запомни: -m выбирает по маркеру, а -k — по имени.

EN: We run pytest -m smoke: only one of nineteen tests is selected. Remember: -m selects by marker, -k by name.

## s26  (~4:41)
Screen: Code: tests/test_products_suite.py (held)

**AZ:** İndi hamısını birləşdirək. reset_db, base_url və api conftest.py-dən gəlir, category və present isə parametrize-dən.

Say: İndi hamısını birləşdirək. riset di bi, beyz yu ar el və ey pi ay, konftest nöqtə paydən gəlir, ketəqori və prezənt isə pərəmətrayzdən.

RU: Теперь соединим всё. reset_db, base_url и api приходят из conftest.py, а category и present — из parametrize.

EN: Now let's combine it all. reset_db, base_url and api come from conftest.py; category and present come from parametrize.

## s27  (~4:52)
Screen: Terminal: outputs/suite.txt

**AZ:** Beş test keçir. Heç nə tapmayan nonexistent filtri də təmiz keçir, çünki boş list üzərində all True qaytarır.

Say: Beş test keçir. Heç nə tapmayan nan-iqzistənt filtri də təmiz keçir, çünki boş list üzərində ol tru qaytarır.

RU: Пять тестов проходят. Фильтр nonexistent, который ничего не находит, тоже проходит чисто, потому что all на пустом списке даёт True.

EN: Five tests pass. The nonexistent filter that matches nothing passes cleanly too, because all on an empty list is True.

## s28  (~5:01)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: fixture-i parametr adı ilə istə. yield əvvəl quraşdırır, sonra söküş edir. Ən dar scope-u seç, ortaq fixture-ləri conftest.py-də saxla. parametrize giriş cədvəlləri üçündür, -m isə marker-ə görə seçir.

Say: Xülasə: fiksçəri parametr adı ilə istə. yild əvvəl quraşdırır, sonra söküş edir. Ən dar skoupu seç, ortaq fiksçərləri konftest nöqtə paydə saxla. pərəmətrayz giriş cədvəlləri üçündür, tire em isə markərə görə seçir.

RU: Итог: запрашивай фикстуру по имени параметра. yield сначала готовит, потом очищает. Выбирай самый узкий scope, общие фикстуры держи в conftest.py. parametrize — для таблиц входных данных, а -m выбирает по маркеру.

EN: Summary: request a fixture by parameter name. yield sets up, then tears down. Pick the narrowest scope and keep shared fixtures in conftest.py. parametrize is for input tables, and -m selects by marker.

## s29  (~5:18)
Screen: Title card: Növbəti: Modul 3

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda requests ilə API testinə tam girişirik: GET, POST, PUT və DELETE. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda rikvests ilə ey pi ay testinə tam girişirik: get, poust, put və dilit. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле полностью погружаемся в API-тестирование с requests: GET, POST, PUT и DELETE. До встречи!

EN: Do the exercises on the site. In the next module we dive fully into API testing with requests: GET, POST, PUT and DELETE. See you!
