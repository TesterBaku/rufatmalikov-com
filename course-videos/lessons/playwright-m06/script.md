# Playwright Kursu, Modul 6: Test Runner və konfiqurasiya

Lesson page: https://rufatmalikov.com/az/course/module-6/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 6:23 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 6: Test Runner

**AZ:** Salam! Playwright kursunun altıncı moduluna xoş gəldin. Bu dərsdə hər testin arxasındakı mühərriki, yəni test runner-in özünü öyrənəcəyik.

Say: Salam! Pleyrayt kursunun altıncı moduluna xoş gəldin. Bu dərsdə hər testin arxasındakı mühərriki, yəni test ranərin özünü öyrənəcəyik.

RU: Привет! Добро пожаловать в шестой модуль курса Playwright. В этом уроке изучим движок за каждым тестом — сам test runner.

EN: Hi! Welcome to the sixth module of the Playwright course. In this lesson we'll learn the engine behind every test: the test runner itself.

## s02  (~0:10)
Screen: Bullet list: Bu dərsdə

**AZ:** İstədiyin testləri dəqiq necə işlədəcəyini, nəyin sındığını necə görəcəyini və layihəni CI üçün necə konfiqurasiya edəcəyini görəcəksən.

Say: İstədiyin testləri dəqiq necə işlədəcəyini, nəyin sındığını necə görəcəyini, və layihəni si ay üçün necə konfiqurasiya edəcəyini görəcəksən.

RU: Увидишь, как запускать именно нужные тесты, как понять, что сломалось, и как настроить проект для CI.

EN: You'll see how to run exactly the tests you want, how to see what broke, and how to configure the project for CI.

## s03  (~0:22)
Screen: Code: tests/home.spec.ts (typed)

**AZ:** Hər Playwright testi iki funksiyadan qurulur: test və expect. test bir test qeyd edir, callback isə fixture obyektini alır. Ən çox işlənən fixture page-dir: hər test üçün təzə brauzer səhifəsi.

Say: Hər Pleyrayt testi iki funksiyadan qurulur: test və ekspekt. test bir test qeyd edir, kolbek isə fiksçər obyektini alır. Ən çox işlənən fiksçər, peycdir: hər test üçün təzə brauzer səhifəsi.

RU: Каждый тест Playwright строится из двух функций: test и expect. test регистрирует тест, а callback получает объект фикстур. Самая используемая фикстура — page: свежая страница браузера для каждого теста.

EN: Every Playwright test is built from two functions: test and expect. test registers a test, and the callback receives the fixtures object. The most used fixture is page: a fresh browser page for each test.

## s04  (~0:37)
Screen: Terminal: outputs/home.txt

**AZ:** İşlədirik və test keçir: ana səhifənin başlığında TestMarket sözü var. Burada --project chromium yazırıq, səbəbini konfiqurasiya hissəsində görəcəksən.

Say: İşlədirik, və test keçir: ana səhifənin başlığında Test Market sözü var. Burada tire tire procekt kromium yazırıq, səbəbini konfiqurasiya hissəsində görəcəksən.

RU: Запускаем, тест проходит: в заголовке главной страницы есть слово TestMarket. Здесь пишем --project chromium — почему, увидишь в части про конфигурацию.

EN: We run it and it passes: the home page title contains TestMarket. We add --project chromium here; you'll see why in the configuration part.

## s05  (~0:50)
Screen: Table: İki forma

**AZ:** expect Node-un daxili assert-i deyil, Playwright-in assertion API-sidir. Lokator verəndə beş saniyəyə qədər yenidən cəhd edir, adi dəyər isə bir dəfə yoxlanılır. DOM üçün həmişə lokator formasını seç.

Say: ekspekt, Noudun daxili əsörtü deyil, Pleyraytın əsörşın ey pi ay-sidir. Lokator verəndə beş saniyəyə qədər yenidən cəhd edir, adi dəyər isə bir dəfə yoxlanılır. dom üçün, həmişə lokator formasını seç.

RU: expect — это не встроенный assert из Node, а API проверок Playwright. С локатором он повторяет попытки до пяти секунд, обычное значение проверяется один раз. Для DOM всегда выбирай форму с локатором.

EN: expect isn't Node's built-in assert; it's Playwright's assertion API. Given a locator it retries for up to five seconds; a plain value is checked once. For the DOM, always pick the locator form.

## s06  (~1:06)
Screen: Code: tests/products.spec.ts (held)

**AZ:** test.describe əlaqəli testləri adlı bir blokda qruplaşdırır. beforeEach hook-u bu blokdakı hər testdən əvvəl işləyir: burada hər test məhsullar səhifəsini açır, ona görə testlərin içində goto lazım deyil.

Say: test diskrayb, əlaqəli testləri adlı bir blokda qruplaşdırır. bifor iç huku, bu blokdakı hər testdən əvvəl işləyir: burada hər test məhsullar səhifəsini açır, ona görə testlərin içində qou tu lazım deyil.

RU: test.describe группирует связанные тесты в именованный блок. Хук beforeEach выполняется перед каждым тестом блока: здесь каждый тест открывает страницу товаров, поэтому goto внутри тестов не нужен.

EN: test.describe groups related tests under a named block. The beforeEach hook runs before every test in the block: here each test opens the products page, so the tests need no goto.

## s07  (~1:22)
Screen: Code: tests/products.spec.ts (held)

**AZ:** afterEach isə hər testdən sonra işləyir. İkinci arqument testInfo-dur: test uğursuz olubsa, burada əlavə məlumat yaza bilərsən.

Say: aftər iç isə hər testdən sonra işləyir. İkinci arqument test infodur: test uğursuz olubsa, burada əlavə məlumat yaza bilərsən.

RU: afterEach выполняется после каждого теста. Второй аргумент — testInfo: если тест упал, здесь можно записать дополнительную информацию.

EN: afterEach runs after every test. The second argument is testInfo: if the test failed, you can log extra information here.

## s08  (~1:32)
Screen: Terminal: outputs/products.txt

**AZ:** Çıxışda tam test adı qrup adı ilə başlayır: Məhsullar Səhifəsi, sonra testin adı. Uğursuzluq olanda bu, oxumağı çox asanlaşdırır.

Say: Çıxışda, tam test adı qrup adı ilə başlayır: Məhsullar Səhifəsi, sonra testin adı. Uğursuzluq olanda, bu, oxumağı çox asanlaşdırır.

RU: В выводе полное имя теста начинается с имени группы: «Məhsullar Səhifəsi», затем имя теста. Когда что-то падает, это сильно упрощает чтение.

EN: In the output, the full test name starts with the group name, Məhsullar Səhifəsi, then the test name. When something fails, that makes it much easier to read.

## s09  (~1:43)
Screen: Table: Hook-lar

**AZ:** beforeAll və afterAll bütün blok üçün bir dəfə işləyir. Onlar bahalı setup üçün faydalıdır, məsələn bir dəfə daxil olub storage state saxlamaq.

Say: bifor ol və aftər ol, bütün blok üçün bir dəfə işləyir. Onlar bahalı setap üçün faydalıdır, məsələn bir dəfə daxil olub, storic steyt saxlamaq.

RU: beforeAll и afterAll выполняются один раз на весь блок. Они полезны для дорогой подготовки, например один раз войти и сохранить storage state.

EN: beforeAll and afterAll run once for the whole block. They're useful for expensive setup, like logging in once and saving the storage state.

## s10  (~1:55)
Screen: Code: tests/smoke.spec.ts (held)

**AZ:** Teq sadəcə test adının içindəki @ ilə başlayan sözdür, xüsusi API yoxdur. Saytdakı ikinci tapşırıqda iki test @smoke, biri isə @regression ilə işarələnib.

Say: Teq, sadəcə test adının içindəki, et ilə başlayan sözdür, xüsusi ey pi ay yoxdur. Saytdakı ikinci tapşırıqda, iki test et smouk, biri isə et riqreşın ilə işarələnib.

RU: Тег — это просто слово с @ в имени теста, никакого специального API нет. Во втором задании на сайте два теста помечены @smoke, а один — @regression.

EN: A tag is just a word starting with @ in the test name; there's no special API. In the site's second exercise, two tests are tagged @smoke and one @regression.

## s11  (~2:08)
Screen: Terminal: outputs/smoke.txt

**AZ:** --grep @smoke ilə işlədirik: yalnız iki smoke testi icra olunur.

Say: tire tire qrep et smouk ilə işlədirik: yalnız iki smouk testi icra olunur.

RU: Запускаем с --grep @smoke: выполняются только два smoke-теста.

EN: We run with --grep @smoke: only the two smoke tests run.

## s12  (~2:14)
Screen: Terminal: outputs/regression.txt

**AZ:** --grep @regression isə yalnız bir testi seçir: daxil olmadan ödənişə girəndə login-ə yönləndirmə.

Say: tire tire qrep et riqreşın isə, yalnız bir testi seçir: daxil olmadan ödənişə girəndə, loqinə yönləndirmə.

RU: А --grep @regression выбирает только один тест: редирект на логин при входе в оформление без авторизации.

EN: And --grep @regression picks just one test: the redirect to login when opening checkout without signing in.

## s13  (~2:23)
Screen: Table: CLI-ni birləşdir

**AZ:** Əmri hissələrdən qurursan: fayl yolu, --grep, --project, --workers və --retries. Bunları birləşdirib dəqiq istədiyin alt çoxluğu işlədirsən.

Say: Əmri hissələrdən qurursan: fayl yolu, tire tire qrep, tire tire procekt, tire tire vörkərz, və tire tire ritrayz. Bunları birləşdirib, dəqiq istədiyin alt çoxluğu işlədirsən.

RU: Команду собираешь из частей: путь к файлу, --grep, --project, --workers и --retries. Комбинируя их, запускаешь ровно нужное подмножество.

EN: You build the command from parts: file path, --grep, --project, --workers and --retries. Combine them to run exactly the subset you want.

## s14  (~2:37)
Screen: Terminal: outputs/invert.txt

**AZ:** Məsələn, --grep-invert @smoke smoke testlərini xaric edir, --workers 1 isə testləri ardıcıl işlədir, bu debug üçün ən asanıdır. Mobil test burada atlanır, çünki chromium layihəsi mobil deyil.

Say: Məsələn, tire tire qrep invört et smouk, smouk testlərini xaric edir. tire tire vörkərz bir isə testləri ardıcıl işlədir, bu dibaq üçün ən asanıdır. Mobil test burada atlanır, çünki kromium layihəsi mobil deyil.

RU: Например, --grep-invert @smoke исключает smoke-тесты, а --workers 1 запускает тесты последовательно — так проще всего отлаживать. Мобильный тест здесь пропущен, потому что проект chromium не мобильный.

EN: For example, --grep-invert @smoke excludes the smoke tests, and --workers 1 runs tests one after another, the easiest way to debug. The mobile test is skipped here because the chromium project isn't mobile.

## s15  (~2:54)
Screen: Screenshot: images/ui.png

**AZ:** npx playwright test --ui brauzer əsaslı panel açır. Solda bütün test faylların var, bir kliklə istənilən testi işlədib canlı izləyirsən, hər addımın ekran görüntüsünü və kodunu görürsən. Yazmaq üçün əladır, CI üçün yox.

Say: en pi eks Pleyrayt test tire tire yu ay, brauzer əsaslı panel açır. Solda bütün test faylların var. Bir kliklə istənilən testi işlədib canlı izləyirsən, hər addımın ekran görüntüsünü və kodunu görürsən. Yazmaq üçün əladır, si ay üçün yox.

RU: npx playwright test --ui открывает панель в браузере. Слева все твои тестовые файлы; одним кликом запускаешь любой тест, смотришь вживую, видишь скриншот и код каждого шага. Отлично для написания, но не для CI.

EN: npx playwright test --ui opens a browser-based panel. Your test files are on the left; one click runs any test, you watch it live and see each step's screenshot and code. Great for writing tests, not for CI.

## s16  (~3:13)
Screen: Code: snippets/pause.ts (typed)

**AZ:** --debug isə Playwright Inspector-u açır: testi addım-addım keçirsən və lokatorları brauzerdə yoxlayırsan. Dəqiq bir sətirdə dayanmaq üçün page.pause() əlavə et, amma commit-dən əvvəl sil. Inspector görünən brauzer tələb edir, ona görə burada göstərmirik.

Say: tire tire dibaq isə Pleyrayt inspektoru açır: testi addım-addım keçirsən, və lokatorları brauzerdə yoxlayırsan. Dəqiq bir sətirdə dayanmaq üçün, peyc poz əlavə et, amma komitdən əvvəl sil. inspektor görünən brauzer tələb edir, ona görə burada göstərmirik.

RU: --debug открывает Playwright Inspector: проходишь тест по шагам и проверяешь локаторы в браузере. Чтобы остановиться на конкретной строке, добавь page.pause(), но удали перед коммитом. Inspector требует видимого браузера, поэтому здесь его не показываем.

EN: --debug opens the Playwright Inspector: you step through the test and try locators in the browser. To stop at an exact line, add page.pause(), but remove it before committing. The Inspector needs a visible browser, so we don't show it here.

## s17  (~3:33)
Screen: Code: snippets/artifacts.ts (typed)

**AZ:** Artefaktları config-in use blokunda təyin edirsən: trace, screenshot və video. Uğursuzluqda saxlanan rejimlər faylları yalnız test sınanda yaradır, hamısı test-results qovluğuna düşür.

Say: Artefaktları konfiqin yuz blokunda təyin edirsən: treys, skrinşot, və video. Uğursuzluqda saxlanan rejimlər, faylları yalnız test sınanda yaradır, hamısı test rizalts qovluğuna düşür.

RU: Артефакты задаются в блоке use конфига: trace, screenshot и video. Режимы «при падении» создают файлы только когда тест упал, и всё попадает в папку test-results.

EN: You set artifacts in the config's use block: trace, screenshot and video. The on-failure modes only create files when a test fails, and everything lands in the test-results folder.

## s18  (~3:48)
Screen: Terminal: outputs/trace.txt

**AZ:** Beşinci tapşırıqdakı kimi trace-i həmişə qeyd edək. Config-i dəyişmək əvəzinə burada --trace on bayrağını veririk.

Say: Beşinci tapşırıqdakı kimi, treysi həmişə qeyd edək. konfiqi dəyişmək əvəzinə, burada tire tire treys on bayrağını veririk.

RU: Как в пятом задании, запишем trace всегда. Вместо изменения конфига передаём здесь флаг --trace on.

EN: As in the fifth exercise, let's always record a trace. Instead of editing the config, we pass the --trace on flag here.

## s19  (~3:58)
Screen: Screenshot: images/report.png

**AZ:** npx playwright show-report HTML hesabatını açır: yuxarıda keçdi, uğursuz və atlandı sayları, aşağıda hər test müddəti, layihəsi və teqləri ilə. Hər testin yanında View Trace keçidi var.

Say: en pi eks Pleyrayt şou riport, eyç ti em el hesabatını açır: yuxarıda keçdi, uğursuz, və atlandı sayları. Aşağıda hər test, müddəti, layihəsi, və teqləri ilə. Hər testin yanında vyu treys keçidi var.

RU: npx playwright show-report открывает HTML-отчёт: сверху количество прошедших, упавших и пропущенных, ниже каждый тест с длительностью, проектом и тегами. Рядом с каждым тестом есть ссылка View Trace.

EN: npx playwright show-report opens the HTML report: passed, failed and skipped counts at the top, then each test with its duration, project and tags. Every test has a View Trace link.

## s20  (~4:14)
Screen: Screenshot: images/trace.png

**AZ:** Trace viewer testdə baş verən hər şeyi göstərir: hər əməliyyat, əvvəl və sonra DOM snapshot-u, şəbəkə və konsol. Ən güclü hissə yuxarıdakı timeline-dır: onu testin sındığı ana sürüklə.

Say: treys vyuər, testdə baş verən hər şeyi göstərir: hər əməliyyat, əvvəl və sonra dom snepşotu, şəbəkə, və konsol. Ən güclü hissə, yuxarıdakı taymlayndır: onu testin sındığı ana sürüklə.

RU: Trace viewer показывает всё, что произошло в тесте: каждое действие, снимок DOM до и после, сеть и консоль. Самая сильная часть — timeline сверху: перетащи его на момент, когда тест сломался.

EN: The trace viewer shows everything that happened in the test: every action, the DOM snapshot before and after, network and console. The most powerful part is the timeline at the top: drag it to the moment the test broke.

## s21  (~4:28)
Screen: Code: playwright.config.ts (held)

**AZ:** playwright.config.ts test suite-in necə işlədiyinin vahid mənbəyidir: testDir, timeout, retries, workers, reporter, use və projects hamısı buradadır. CI-də retries iki olur, yerli maşında sıfır.

Say: pleyrayt konfiq ti-es, test svitin necə işlədiyinin vahid mənbəyidir: test dir, taymaut, ritrayz, vörkərz, riportər, yuz, və procekts, hamısı buradadır. si ay-də ritrayz iki olur, yerli maşında sıfır.

RU: playwright.config.ts — единый источник того, как работает набор тестов: testDir, timeout, retries, workers, reporter, use и projects — всё здесь. В CI retries равен двум, локально — нулю.

EN: playwright.config.ts is the single source of truth for how the suite runs: testDir, timeout, retries, workers, reporter, use and projects all live here. On CI retries is two, locally zero.

## s22  (~4:44)
Screen: Code: playwright.config.ts (held)

**AZ:** use blokunda baseURL bir dəfə təyin olunur, testlərdə isə nisbi yol yazırsan. Mühiti dəyişmək bir sətirlik iş olur. Diqqət: bu mühitdə ffmpeg yoxdur, ona görə video off-dur; öz kompüterində retain-on-failure saxla.

Say: yuz blokunda beys yu-ar-el bir dəfə təyin olunur, testlərdə isə nisbi yol yazırsan. Mühiti dəyişmək, bir sətirlik iş olur. Diqqət: bu mühitdə ef em peq yoxdur, ona görə video ofdur. Öz kompüterində, riteyn on feylyər saxla.

RU: В блоке use baseURL задаётся один раз, а в тестах пишешь относительные пути. Смена окружения — правка одной строки. Внимание: в этой среде нет ffmpeg, поэтому video отключено; у себя оставь retain-on-failure.

EN: baseURL is set once in the use block, and tests use relative paths. Switching environments is a one-line change. Note: this environment has no ffmpeg, so video is off here; on your machine keep retain-on-failure.

## s23  (~5:02)
Screen: Code: playwright.config.ts (held)

**AZ:** Hər layihə adlı bir brauzer konfiqurasiyasıdır. --project olmadan hər test hər layihədə işləyir. Bu videoda yalnız Chromium quraşdırılıb, Firefox və WebKit yoxdur, ona görə əmrlərdə --project chromium yazırdıq.

Say: Hər layihə, adlı bir brauzer konfiqurasiyasıdır. tire tire procekt olmadan, hər test hər layihədə işləyir. Bu videoda yalnız kromium quraşdırılıb, Fayərfoks və Vebkit yoxdur, ona görə əmrlərdə tire tire procekt kromium yazırdıq.

RU: Каждый проект — именованная конфигурация браузера. Без --project каждый тест запускается в каждом проекте. В этом видео установлен только Chromium, без Firefox и WebKit, поэтому в командах мы писали --project chromium.

EN: Each project is a named browser configuration. Without --project, every test runs in every project. Only Chromium is installed for this video, no Firefox or WebKit, which is why our commands used --project chromium.

## s24  (~5:20)
Screen: Terminal: outputs/mobile.txt

**AZ:** Mobil Chrome layihəsi Pixel 7 cihaz deskriptorunu yayır: viewport, user agent və toxunma. testMatch onu mobil testlərlə məhdudlaşdırır. Kiçik ekranda TestMarket-in menyu düyməsi görünür, və test keçir.

Say: Moubayl Krom layihəsi, Piksel yeddi cihaz deskriptorunu yayır: vyuport, yuzər eycent, və toxunma. test meç onu mobil testlərlə məhdudlaşdırır. Kiçik ekranda, Test Marketin menyu düyməsi görünür, və test keçir.

RU: Проект Mobile Chrome разворачивает дескриптор устройства Pixel 7: viewport, user agent и касания. testMatch ограничивает его мобильными тестами. На маленьком экране у TestMarket видна кнопка меню, и тест проходит.

EN: The Mobile Chrome project spreads the Pixel 7 device descriptor: viewport, user agent and touch. testMatch limits it to mobile tests. On a small screen TestMarket shows its menu button, and the test passes.

## s25  (~5:37)
Screen: Table: Vaxt aşımı iyerarxiyası

**AZ:** retries uğursuz testi yenidən işlədir, workers paralelliyi təyin edir. Vaxt aşımları iyerarxiyadır: bütün test otuz saniyə, əməliyyat və naviqasiya otuz, expect isə beş saniyə. Bir test üçün test.setTimeout ilə uzada bilərsən.

Say: ritrayz uğursuz testi yenidən işlədir, vörkərz paralelliyi təyin edir. Vaxt aşımları iyerarxiyadır: bütün test otuz saniyə, əməliyyat və naviqasiya otuz, ekspekt isə beş saniyə. Bir test üçün, test set taymaut ilə uzada bilərsən.

RU: retries перезапускает упавший тест, workers задаёт параллельность. Таймауты образуют иерархию: весь тест — 30 секунд, действие и навигация — по 30, expect — 5 секунд. Для одного теста можно продлить через test.setTimeout.

EN: retries re-runs a failed test, workers sets the parallelism. Timeouts form a hierarchy: the whole test 30 seconds, an action or navigation 30, expect 5 seconds. For one test you can extend it with test.setTimeout.

## s26  (~5:55)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: expect lokatorla yenidən cəhd edir. Teq sadəcə adda yazılır, --grep ilə seçilir. Yazmaq üçün UI rejimi, sazlamaq üçün debug, CI uğursuzluqları üçün trace viewer. Və hər şey playwright.config-dədir.

Say: Xülasə: ekspekt, lokatorla yenidən cəhd edir. Teq sadəcə adda yazılır, tire tire qrep ilə seçilir. Yazmaq üçün yu ay rejimi, sazlamaq üçün dibaq, si ay uğursuzluqları üçün treys vyuər. Və hər şey pleyrayt konfiq-dədir.

RU: Итог: expect с локатором повторяет попытки. Тег пишется прямо в имени и выбирается через --grep. Для написания — UI-режим, для отладки — debug, для падений в CI — trace viewer. И всё живёт в playwright.config.

EN: Summary: expect with a locator retries. A tag lives in the name and is selected with --grep. UI mode for writing, debug for stepping, the trace viewer for CI failures. And everything lives in playwright.config.

## s27  (~6:12)
Screen: Title card: Növbəti: Modul 7

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda Page Object Model ilə testlərimizi səliqəli framework-ə çevirəcəyik. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda peyc obcekt madl ilə, testlərimizi səliqəli freymvörkə çevirəcəyik. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле с помощью Page Object Model превратим наши тесты в аккуратный фреймворк. До встречи!

EN: Do the exercises on the site. In the next module we'll use the Page Object Model to turn our tests into a tidy framework. See you!
