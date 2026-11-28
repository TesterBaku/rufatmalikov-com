# Python for SDETs, Modul 9: Hesabat və dəst quruluşu

Lesson page: https://rufatmalikov.com/az/python-sdet/module-9/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 5:08 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 9: Hesabat və dəst quruluşu

**AZ:** Salam! Python for SDETs kursunun doqquzuncu moduluna xoş gəldin. Bu dərsdə test dəstini komanda üçün oxunaqlı edəcəyik.

Say: Salam! Paytan for Es-Di-İ-Tiz kursunun doqquzuncu moduluna xoş gəldin. Bu dərsdə test dəstini komanda üçün oxunaqlı edəcəyik.

RU: Привет! Добро пожаловать в девятый модуль курса Python for SDETs. В этом уроке сделаем тестовый набор читаемым для команды.

EN: Hi! Welcome to Module 9 of Python for SDETs. In this lesson we'll make the test suite readable for a team.

## s02  (~0:10)
Screen: Bullet list: Bu dərsdə

**AZ:** Özün üçün yazdığın dəst sadəcə keçməlidir. Komandaya verdiyin dəst isə həm də oxunaqlı olmalıdır: bölüşülə bilən hesabat, yalnız smoke testlərini işlətmək yolu və böyüyə bilən qovluq quruluşu.

Say: Özün üçün yazdığın dəst sadəcə keçməlidir. Komandaya verdiyin dəst isə həm də oxunaqlı olmalıdır: bölüşülə bilən hesabat, yalnız smouk testlərini işlətmək yolu, və böyüyə bilən qovluq quruluşu.

RU: Набору для себя достаточно просто проходить. Набор, который ты отдаёшь команде, должен быть ещё и читаемым: отчёт, которым можно поделиться, способ запустить только smoke-тесты и структура папок, которая растёт.

EN: A suite you keep for yourself just has to pass. A suite you hand to a team must also be readable: a shareable report, a way to run only the smoke tests, and a folder layout that scales.

## s03  (~0:25)
Screen: Terminal: outputs/pipinstall.txt

**AZ:** Əvvəlcə pytest-html plaginini quraşdıraq. Sonra pip freeze ilə requirements.txt faylını yenilə ki, CI və komanda yoldaşların da bu plagini alsın.

Say: Əvvəlcə Paytest eyç-ti-em-el plaginini quraşdıraq. Sonra pip friz ilə rikvayrmənts tekst faylını yenilə ki, si ay və komanda yoldaşların da bu plagini alsın.

RU: Сначала установим плагин pytest-html. Потом обнови requirements.txt через pip freeze, чтобы CI и коллеги тоже получили этот плагин.

EN: First, let's install the pytest-html plugin. Then refresh requirements.txt with pip freeze so CI and your teammates get the plugin too.

## s04  (~0:38)
Screen: Terminal: outputs/html.txt

**AZ:** İndi pytest-i --html və --self-contained-html bayraqları ilə işlədirik. Sonda pytest hesabat faylının harada yazıldığını göstərir.

Say: İndi Paytesti tire tire eyç-ti-em-el və tire tire self kənteynd eyç-ti-em-el bayraqları ilə işlədirik. Sonda Paytest hesabat faylının harada yazıldığını göstərir.

RU: Теперь запускаем pytest с флагами --html и --self-contained-html. В конце pytest показывает, куда записан файл отчёта.

EN: Now we run pytest with --html and --self-contained-html. At the end pytest shows where the report file was written.

## s05  (~0:51)
Screen: Screenshot: images/report-results.png

**AZ:** report.html hər testi nəticəsi və müddəti ilə siyahılayır. Bir baxışda nəyin keçdiyini və nəyin buraxıldığını görürsən. Uğursuz testlərin traceback-ləri də elə burada görünür.

Say: riport nöqtə eyç-ti-em-el hər testi nəticəsi və müddəti ilə siyahılayır. Bir baxışda nəyin keçdiyini və nəyin buraxıldığını görürsən. Uğursuz testlərin treysbekləri də elə burada görünür.

RU: report.html перечисляет каждый тест с результатом и длительностью. С одного взгляда видно, что прошло и что пропущено. Трейсбеки упавших тестов тоже видны прямо здесь.

EN: report.html lists every test with its result and duration. At a glance you see what passed and what was skipped. Tracebacks of failing tests show up right here too.

## s06  (~1:06)
Screen: Screenshot: images/report-top.png

**AZ:** --self-contained-html CSS və JavaScript-i faylın içinə qoyur. Ona görə bu tək faylı email ilə göndərə və ya CI icrasına artefakt kimi əlavə edə bilərsən.

Say: tire tire self kənteynd eyç-ti-em-el, si-es-es və Cava-skripti faylın içinə qoyur. Ona görə bu tək faylı imeyl ilə göndərə, və ya si ay icrasına artefakt kimi əlavə edə bilərsən.

RU: --self-contained-html встраивает CSS и JavaScript прямо в файл. Поэтому этот один файл можно отправить по почте или прикрепить к запуску CI как артефакт.

EN: --self-contained-html inlines the CSS and JavaScript. So this single file can be emailed or attached to a CI run as an artifact.

## s07  (~1:20)
Screen: Code: pytest.ini (typed)

**AZ:** Marker-lər testləri etiketləyir ki, bir alt-dəst işlədə biləsən. Adlarını pytest.ini faylında qeydiyyatdan keçir. Şərhləri ayrı sətirdə yaz: pytest.ini sətir içi şərhləri dəstəkləmir.

Say: markərlər testləri etiketləyir ki, bir alt-dəst işlədə biləsən. Adlarını Paytest nöqtə ini faylında qeydiyyatdan keçir. Şərhləri ayrı sətirdə yaz: Paytest nöqtə ini sətir içi şərhləri dəstəkləmir.

RU: Маркеры помечают тесты, чтобы можно было запустить подмножество. Зарегистрируй их имена в pytest.ini. Комментарии пиши на отдельных строках: pytest.ini не поддерживает комментарии в строке.

EN: Markers tag tests so you can run a subset. Register their names in pytest.ini. Put comments on their own lines: pytest.ini doesn't support inline comments.

## s08  (~1:36)
Screen: Code: tests/api/test_products.py (held)

**AZ:** Sonra testi dekoratorla etiketlə. Bir testin bir neçə marker-i ola bilər: bu test həm smoke, həm də api-dir.

Say: Sonra testi dekoratorla etiketlə. Bir testin bir neçə markəri ola bilər: bu test həm smouk, həm də ey pi ay testidir.

RU: Затем помечаем тест декоратором. У теста может быть несколько маркеров: этот тест и smoke, и api.

EN: Then tag the test with a decorator. A test can have several markers: this one is both smoke and api.

## s09  (~1:45)
Screen: Terminal: outputs/smoke.txt

**AZ:** pytest -m smoke yalnız smoke etiketli iki testi işlədir, qalan üçü kənarda qalır.

Say: Paytest tire em smouk, yalnız smouk etiketli iki testi işlədir. Qalan üçü kənarda qalır.

RU: pytest -m smoke запускает только два теста с меткой smoke, остальные три отсеиваются.

EN: pytest -m smoke runs only the two tests tagged smoke; the other three are left out.

## s10  (~1:53)
Screen: Terminal: outputs/apinotsmoke.txt

**AZ:** -m and, or və not sözlərini də başa düşür. "api and not smoke" smoke olmayan API testlərini seçir.

Say: tire em, ənd, or və nat sözlərini də başa düşür. ey pi ay, ənd nat smouk, ifadəsi, smouk olmayan ey pi ay testlərini seçir.

RU: -m понимает и слова and, or и not. "api and not smoke" выбирает API-тесты, которые не smoke.

EN: -m also understands and, or and not. "api and not smoke" picks the API tests that aren't smoke.

## s11  (~2:03)
Screen: Terminal: outputs/ui.txt

**AZ:** -m ui isə yalnız brauzer testini işlədir. Saniyələr içində bitən smoke alt-dəsti gündəlik sağlamlıq darvazandır: onu hər push-da işlət, tam dəsti isə daha az.

Say: tire em yu ay isə yalnız brauzer testini işlədir. Saniyələr içində bitən smouk alt-dəsti gündəlik sağlamlıq darvazandır: onu hər puşda işlət, tam dəsti isə daha az.

RU: А -m ui запускает только браузерный тест. Smoke-набор, который проходит за секунды, — твой ежедневный барьер: запускай его на каждый push, полный набор — реже.

EN: And -m ui runs only the browser test. The smoke subset that finishes in seconds is your daily health gate: run it on every push, the full suite less often.

## s12  (~2:16)
Screen: Code: structure.txt (held)

**AZ:** Fayllar çoxaldıqca testləri sahəyə görə qruplaşdır: api və ui qovluqları, hər birinin öz conftest.py faylı ilə.

Say: Fayllar çoxaldıqca, testləri sahəyə görə qruplaşdır: ey pi ay və yu ay qovluqları, hər birinin öz konftest faylı ilə.

RU: Когда файлов становится больше, группируй тесты по областям: папки api и ui, у каждой свой conftest.py.

EN: As files pile up, group tests by area: api and ui folders, each with its own conftest.py.

## s13  (~2:26)
Screen: Code: tests/conftest.py (held)

**AZ:** Yuxarıdakı tests/conftest.py-də bölüşülən fixture-lər yaşayır: base_url, api və reset_db. Bunlar hər yerdə əlçatandır.

Say: Yuxarıdakı konftest faylında bölüşülən fiksçərlər yaşayır: beyz yu ar el, ey pi ay və riset di bi. Bunlar hər yerdə əlçatandır.

RU: В верхнем tests/conftest.py живут общие фикстуры: base_url, api и reset_db. Они доступны везде.

EN: The top tests/conftest.py holds the shared fixtures: base_url, api and reset_db. They're available everywhere.

## s14  (~2:36)
Screen: Code: tests/ui/conftest.py (typed)

**AZ:** tests/ui/conftest.py-dəki fixture isə yalnız UI testlərinə aiddir. pytest testə gedən yoldakı hər conftest.py-i özü yükləyir, import lazım deyil.

Say: yu ay qovluğundakı konftest faylının fiksçəri isə yalnız yu ay testlərinə aiddir. Paytest testə gedən yoldakı hər konftest faylını özü yükləyir, import lazım deyil.

RU: А фикстура из tests/ui/conftest.py относится только к UI-тестам. pytest сам загружает каждый conftest.py на пути к тесту, импорт не нужен.

EN: The fixture in tests/ui/conftest.py is scoped to the UI tests. pytest loads every conftest.py on the path to a test by itself; no import needed.

## s15  (~2:49)
Screen: Terminal: outputs/all.txt

**AZ:** Bütün dəsti işlədək. API testləri də, UI testi də yuxarıdakı base_url fixture-ini işlədir və hamısı keçir. Bir test isə qəsdən buraxılıb, onu bir azdan görəcəyik.

Say: Bütün dəsti işlədək. ey pi ay testləri də, yu ay testi də, yuxarıdakı beyz yu ar el fiksçərini işlədir, və hamısı keçir. Bir test isə qəsdən buraxılıb, onu bir azdan görəcəyik.

RU: Запустим весь набор. И API-тесты, и UI-тест используют верхнюю фикстуру base_url, и все проходят. Один тест пропущен специально, его мы скоро увидим.

EN: Let's run the whole suite. Both the API tests and the UI test use the top-level base_url fixture, and they all pass. One test is skipped on purpose; we'll see it in a moment.

## s16  (~3:03)
Screen: Table: Oxunaqlı icra üçün bayraqlar

**AZ:** Bir neçə bayraq icranı və CI loglarını xeyli oxunaqlı edir: -ra keçməyən nəticələri xülasələyir, --tb=short traceback-ləri qısaldır, --durations ən yavaş testləri göstərir, -q isə çıxışı yığcam edir.

Say: Bir neçə bayraq icranı və si ay loglarını xeyli oxunaqlı edir: tire ar ey keçməyən nəticələri xülasələyir, tire tire ti-bi şort treysbekləri qısaldır, tire tire dyureyşınz ən yavaş testləri göstərir, tire kyu isə çıxışı yığcam edir.

RU: Несколько флагов делают запуск и логи CI гораздо читаемее: -ra подводит итог по непрошедшим, --tb=short сокращает трейсбеки, --durations показывает самые медленные тесты, а -q делает вывод кратким.

EN: A few flags make runs and CI logs far more readable: -ra summarizes non-passing outcomes, --tb=short shortens tracebacks, --durations shows the slowest tests, and -q keeps output compact.

## s17  (~3:22)
Screen: Terminal: outputs/ra.txt

**AZ:** pytest -ra --durations=5 işlədək. Sondakı qısa xülasədə buraxılmış test səbəbi ilə görünür. Ona görə CI-də səssizcə buraxılmış test gizlənə bilmir.

Say: Paytest tire ar ey tire tire dyureyşınz beş işlədək. Sondakı qısa xülasədə buraxılmış test, səbəbi ilə görünür. Ona görə si aydə səssizcə buraxılmış test gizlənə bilmir.

RU: Запустим pytest -ra --durations=5. В итоговой сводке в конце пропущенный тест виден вместе с причиной. Поэтому в CI тихо пропущенный тест не спрячется.

EN: Let's run pytest -ra --durations=5. In the short summary at the end, the skipped test shows up with its reason. So in CI a silently skipped test can't hide.

## s18  (~3:35)
Screen: Terminal: outputs/ra.txt

**AZ:** Yuxarıda isə ən yavaş testlər var: brauzer testi açıq-aydın öndədir. --durations səni sürətləndirməyə dəyən testlərə yönəldir.

Say: Yuxarıda isə ən yavaş testlər var: brauzer testi açıq-aydın öndədir. tire tire dyureyşınz səni sürətləndirməyə dəyən testlərə yönəldir.

RU: А выше — самые медленные тесты: браузерный тест явно впереди. --durations указывает на тесты, которые стоит ускорить.

EN: Above that are the slowest tests: the browser test is clearly in front. --durations points you to the tests worth speeding up.

## s19  (~3:46)
Screen: Bullet list: Allure: dashboard və tarix

**AZ:** Cilalanmış dashboard, icralar arası trendlər və addımlar üçün Allure ümumi yüksəltmədir. allure-pytest quraşdır, pytest-i --alluredir ilə işlət, sonra nəticəni ayrı Allure komanda sətri aləti ilə render et.

Say: Cilalanmış deşbord, icralar arası trendlər və addımlar üçün, əlür ümumi yüksəltmədir. əlür paytest quraşdır, Paytesti tire tire əlür dir ilə işlət, sonra nəticəni ayrı əlür komanda sətri aləti ilə render et.

RU: Для отполированного дашборда, трендов между запусками и шагов обычно переходят на Allure. Установи allure-pytest, запусти pytest с --alluredir, а затем отрисуй результат отдельной CLI-утилитой Allure.

EN: For a polished dashboard, trends across runs and steps, Allure is the common upgrade. Install allure-pytest, run pytest with --alluredir, then render it with the separate Allure command-line tool.

## s20  (~4:03)
Screen: Terminal: outputs/allure.txt

**AZ:** pytest nəticələri allure-results qovluğuna JSON faylları kimi yazır. Onları render edən Allure aləti Java əsaslıdır, ona görə pytest-html-dən ağırdır. pytest-html ilə başla, komandaya tarix lazım olanda Allure-a keç.

Say: Paytest nəticələri əlür rizalts qovluğuna Ceysən faylları kimi yazır. Onları render edən əlür aləti Cava əsaslıdır, ona görə Paytest eyç-ti-em-eldən ağırdır. Paytest eyç-ti-em-el ilə başla, komandaya tarix lazım olanda əlüra keç.

RU: pytest пишет результаты в папку allure-results как JSON-файлы. Утилита Allure, которая их отрисовывает, работает на Java, поэтому тяжелее pytest-html. Начни с pytest-html, а когда команде понадобится история — переходи на Allure.

EN: pytest writes the results into allure-results as JSON files. The Allure tool that renders them is Java-based, so it's heavier than pytest-html. Start with pytest-html; move to Allure when the team needs history.

## s21  (~4:21)
Screen: Terminal: outputs/gate.txt

**AZ:** İndi hamısını bir sətirdə birləşdirək: yalnız smoke testləri, bölüşülə bilən hesabat və keçməyənlərin xülasəsi. Bu, real darvaza addımıdır və Modul 10-da məhz bunu GitHub Actions-a qoşacağıq.

Say: İndi hamısını bir sətirdə birləşdirək: yalnız smouk testləri, bölüşülə bilən hesabat, və keçməyənlərin xülasəsi. Bu, real darvaza addımıdır, və onuncu modulda məhz bunu Githab Ekşınza qoşacağıq.

RU: Теперь соединим всё в одну строку: только smoke-тесты, отчёт, которым можно поделиться, и сводка по непрошедшим. Это настоящий шаг-барьер, и в модуле 10 мы подключим именно его к GitHub Actions.

EN: Now let's combine it all in one line: only the smoke tests, a shareable report, and a summary of anything that didn't pass. That's a real gate step, and in Module 10 we wire exactly this into GitHub Actions.

## s22  (~4:37)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: tək fayllıq hesabat üçün --html və --self-contained-html. Marker-ləri pytest.ini-də qeydiyyatdan keçir və -m ilə seç. Bölüşülən fixture-lər yuxarı conftest.py-də. CI-də isə -ra, --tb=short və --durations.

Say: Xülasə: tək fayllıq hesabat üçün tire tire eyç-ti-em-el və tire tire self kənteynd eyç-ti-em-el. markərləri Paytest nöqtə inidə qeydiyyatdan keçir, və tire em ilə seç. Bölüşülən fiksçərlər yuxarı konftest faylında. si aydə isə tire ar ey, tire tire ti-bi şort və tire tire dyureyşınz.

RU: Итог: для отчёта в одном файле — --html и --self-contained-html. Регистрируй маркеры в pytest.ini и выбирай через -m. Общие фикстуры — в верхнем conftest.py. А в CI — -ra, --tb=short и --durations.

EN: Summary: --html and --self-contained-html for a single-file report. Register markers in pytest.ini and select with -m. Shared fixtures go in the top conftest.py. And in CI: -ra, --tb=short and --durations.

## s23  (~4:59)
Screen: Title card: Növbəti: Modul 10

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda dəsti GitHub Actions ilə CI-yə qoyacağıq. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda dəsti Githab Ekşınz ilə si ayyə qoyacağıq. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле поставим набор в CI с GitHub Actions. До встречи!

EN: Do the exercises on the site. In the next module we'll put the suite into CI with GitHub Actions. See you!
