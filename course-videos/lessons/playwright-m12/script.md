# Playwright Kursu, Modul 12: CI, Docker, hesabatlar

Lesson page: https://rufatmalikov.com/az/course/module-12/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 7:01 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 12: CI, Docker, hesabatlar

**AZ:** Salam! Playwright kursunun on ikinci moduluna xoş gəldin. Bu dərsdə testlərimizi avtomatik, təkrarlanan və tam görünən şəkildə işlədəcəyik.

Say: Salam! Pleyrayt kursunun on ikinci moduluna xoş gəldin. Bu dərsdə testlərimizi avtomatik, təkrarlanan və tam görünən şəkildə işlədəcəyik.

RU: Привет! Добро пожаловать в двенадцатый модуль курса Playwright. В этом уроке мы будем запускать тесты автоматически, воспроизводимо и полностью прозрачно.

EN: Hi! Welcome to module twelve of the Playwright course. In this lesson we'll run our tests automatically, repeatably and fully visibly.

## s02  (~0:11)
Screen: Bullet list: Bu dərsdə

**AZ:** Əvvəlcə workflow faylını oxuyacağıq, sonra konfiqurasiyanı CI-a uyğunlaşdıracağıq. Ardınca sharding, hesabatlar, trace və Docker gəlir.

Say: Əvvəlcə vörkflou faylını oxuyacağıq, sonra konfiqurasiyanı si ay-a uyğunlaşdıracağıq. Ardınca şardinq, hesabatlar, treys və Dokər gəlir.

RU: Сначала прочитаем файл workflow, потом адаптируем конфигурацию под CI. Затем шардинг, отчёты, trace и Docker.

EN: First we'll read the workflow file, then adapt the config for CI. After that come sharding, reports, traces and Docker.

## s03  (~0:22)
Screen: Code: .github/workflows/playwright-tests.yml (held)

**AZ:** CI o deməkdir ki, kod dəyişəndə testlər uzaq serverdə avtomatik işləyir. Bu fayl .github/workflows qovluğunda yaşayır və main-ə hər push-da və hər pull request-də işə düşür.

Say: si ay o deməkdir ki, kod dəyişəndə testlər uzaq serverdə avtomatik işləyir. Bu fayl vörkflouz qovluğunda yaşayır, və meynə hər puşda, və hər pul rikvestdə işə düşür.

RU: CI означает, что при изменении кода тесты автоматически запускаются на удалённом сервере. Этот файл лежит в папке .github/workflows и срабатывает на каждый push в main и на каждый pull request.

EN: CI means your tests run automatically on a remote server when the code changes. This file lives in .github/workflows and fires on every push to main and every pull request.

## s04  (~0:35)
Screen: Code: .github/workflows/playwright-tests.yml (held)

**AZ:** Hər işlətmə üçün təzə Linux virtual maşını qalxır, əvvəlkindən heç nə qalmır. checkout commit-i klonlayır, setup-node Node 20 quraşdırır, npm ci isə asılılıqları lockfile-dan dəqiq quraşdırır.

Say: Hər işlətmə üçün təzə Linuks virtual maşını qalxır, əvvəlkindən heç nə qalmır. çekaut komiti klonlayır, setap noud Noud iyirmini quraşdırır, en pi em si ay isə asılılıqları lokfayldan dəqiq quraşdırır.

RU: Для каждого запуска поднимается свежая виртуальная машина Linux, от прошлого ничего не остаётся. checkout клонирует коммит, setup-node ставит Node 20, а npm ci точно устанавливает зависимости из lockfile.

EN: Each run gets a fresh Linux virtual machine; nothing is left from the previous one. checkout clones the commit, setup-node installs Node 20, and npm ci installs dependencies exactly from the lockfile.

## s05  (~0:51)
Screen: Code: .github/workflows/playwright-tests.yml (held)

**AZ:** Bu addım brauzerləri və onların sistem kitabxanalarını quraşdırır. --with-deps-i unutmaq yeni layihələrin CI-da yıxılmasının ən çox rast gəlinən səbəbidir.

Say: Bu addım brauzerləri və onların sistem kitabxanalarını quraşdırır. tire tire viz depsi unutmaq, yeni layihələrin si ay-da yıxılmasının ən çox rast gəlinən səbəbidir.

RU: Этот шаг ставит браузеры и их системные библиотеки. Забытый --with-deps — самая частая причина падения новых проектов в CI.

EN: This step installs the browsers and their system libraries. Forgetting --with-deps is the most common reason new projects fail in CI.

## s06  (~1:04)
Screen: Code: .github/workflows/playwright-tests.yml (held)

**AZ:** Testlərə işləyən tətbiq lazımdır. Bu addım TestMarket Lab-ı qonşu qovluğa klonlayır, fonda başladır və localhost:3000 cavab verənə qədər gözləyir. 

Say: Testlərə işləyən tətbiq lazımdır. Bu addım Test Market Ləbı qonşu qovluğa klonlayır, fonda başladır, və lokalhost üç min cavab verənə qədər gözləyir.

RU: Тестам нужно работающее приложение. Этот шаг клонирует TestMarket Lab в соседнюю папку, запускает его в фоне и ждёт, пока localhost:3000 не ответит.

EN: The tests need a running app. This step clones TestMarket Lab into a sibling folder, starts it in the background and waits until localhost:3000 answers.

## s07  (~1:16)
Screen: Code: .github/workflows/playwright-tests.yml (held)

**AZ:** Sonda HTML hesabatı artefakt kimi yüklənir. if: always() çox vacibdir: onsuz testlər yıxılanda yükləmə atlanır və hesabatı ən lazım olan anda itirirsən.

Say: Sonda eyç ti em el hesabatı artefakt kimi yüklənir. if olveyz çox vacibdir: onsuz, testlər yıxılanda yükləmə atlanır, və hesabatı ən lazım olan anda itirirsən.

RU: В конце HTML-отчёт загружается как артефакт. if: always() очень важен: без него при падении тестов загрузка пропускается, и ты теряешь отчёт именно тогда, когда он нужен.

EN: Finally the HTML report is uploaded as an artifact. if: always() is crucial: without it a failing run skips the upload and you lose the report exactly when you need it.

## s08  (~1:29)
Screen: Code: playwright.config.js (held)

**AZ:** GitHub Actions CI mühit dəyişənini true edir və konfiqurasiya buna görə fərqli davrana bilər. CI-da forbidOnly açılır, bir dəfə yenidən sınaq edilir, worker isə tək olur.

Say: Githab Ekşınz si ay mühit dəyişənini tru edir, və konfiqurasiya buna görə fərqli davrana bilər. si ay-da forbid ounli açılır, bir dəfə yenidən sınaq edilir, vörkər isə tək olur.

RU: GitHub Actions выставляет переменную окружения CI в true, и конфигурация может вести себя по-разному. В CI включается forbidOnly, делается одна повторная попытка, а worker один.

EN: GitHub Actions sets the CI environment variable to true, so the config can behave differently. In CI, forbidOnly turns on, there is one retry, and there's a single worker.

## s09  (~1:43)
Screen: Terminal: outputs/only.txt

**AZ:** Yoxlayaq: bir testə test.only yazdım və CI=true ilə işlətdim. Run tək bir test belə işlətmədən dərhal xəta ilə çıxır. Bu, səhvən commit edilmiş .only-yə qarşı təhlükəsizlik şəbəkəsidir.

Say: Yoxlayaq: bir testə test ounli yazdım, və si ay bərabərdir tru ilə işlətdim. ran tək bir test belə işlətmədən, dərhal xəta ilə çıxır. Bu, səhvən komit edilmiş ounliyə qarşı təhlükəsizlik şəbəkəsidir.

RU: Проверим: я добавил test.only к одному тесту и запустил с CI=true. Запуск сразу завершается ошибкой, не выполнив ни одного теста. Это страховка от случайно закоммиченного .only.

EN: Let's check: I added test.only to a test and ran with CI=true. The run exits with an error at once, without running a single test. It's your safety net against an accidentally committed .only.

## s10  (~1:59)
Screen: Code: playwright.config.js (held)

**AZ:** webServer bloku tətbiqi qonşu qovluqdan özü başladır və qalxmasını gözləyir. Nida işarəsi dəyəri çevirir: lokalda işləyən server yenidən istifadə olunur, CI-da isə həmişə təzəsi başladılır.

Say: veb sörvər bloku tətbiqi qonşu qovluqdan özü başladır, və qalxmasını gözləyir. Nida işarəsi dəyəri çevirir: lokalda işləyən server yenidən istifadə olunur, si ay-da isə həmişə təzəsi başladılır.

RU: Блок webServer сам запускает приложение из соседней папки и ждёт его. Восклицательный знак инвертирует значение: локально работающий сервер переиспользуется, а в CI всегда запускается новый.

EN: The webServer block starts the app from the sibling folder itself and waits for it. The exclamation mark flips the value: locally a running server is reused, in CI a fresh one is always started.

## s11  (~2:15)
Screen: Terminal: outputs/run.txt

**AZ:** Lokalda tətbiq artıq işləyir, ona görə Playwright onu yenidən istifadə edir. Səkkiz testin hamısı keçir.

Say: Lokalda tətbiq artıq işləyir, ona görə Pleyrayt onu yenidən istifadə edir. Səkkiz testin hamısı keçir.

RU: Локально приложение уже работает, поэтому Playwright переиспользует его. Все восемь тестов проходят.

EN: Locally the app is already running, so Playwright reuses it. All eight tests pass.

## s12  (~2:23)
Screen: Terminal: outputs/conflict.txt

**AZ:** Amma tətbiq işləyərkən CI=true versən, Playwright öz serverini başlatmaq istəyir və 3000 portu artıq məşğuldur. Ona görə tətbiqi bir yerdə başlat: ya workflow addımında, ya da webServer ilə, ikisində birdən yox.

Say: Amma tətbiq işləyərkən si ay bərabərdir tru versən, Pleyrayt öz serverini başlatmaq istəyir, və üç min portu artıq məşğuldur. Ona görə tətbiqi bir yerdə başlat: ya vörkflou addımında, ya da veb sörvər ilə. İkisində birdən yox.

RU: Но если задать CI=true, когда приложение уже работает, Playwright хочет запустить свой сервер, а порт 3000 занят. Поэтому запускай приложение в одном месте: либо шагом workflow, либо через webServer, но не в обоих.

EN: But set CI=true while the app is running and Playwright wants to start its own server, and port 3000 is taken. So start the app in one place: either a workflow step or webServer, never both.

## s13  (~2:41)
Screen: Code: .github/workflows/playwright-shards.yml (held)

**AZ:** Böyük dəsti bir neçə maşına bölə bilərik. Matrix dörd paralel iş yaradır, hər biri --shard ilə testlərin dörddə birini işlədir. --reporter=blob isə sonradan birləşdirilə bilən hesabat yazır.

Say: Böyük dəsti bir neçə maşına bölə bilərik. meytriks dörd paralel iş yaradır, hər biri tire tire şard ilə testlərin dörddə birini işlədir. tire tire riportər bərabərdir blob isə sonradan birləşdirilə bilən hesabat yazır.

RU: Большой набор можно разделить между несколькими машинами. Matrix создаёт четыре параллельные задачи, каждая через --shard запускает четверть тестов. А --reporter=blob пишет отчёт, который потом можно объединить.

EN: We can split a big suite across several machines. The matrix creates four parallel jobs, each running a quarter of the tests with --shard. And --reporter=blob writes a report that can be merged later.

## s14  (~2:59)
Screen: Terminal: outputs/shard1.txt

**AZ:** Lokalda birinci shard-ı işlədək: səkkiz testdən yalnız ikisi bu shard-a düşür. Qalanlarını digər üç maşın işlədir.

Say: Lokalda birinci şardı işlədək: səkkiz testdən yalnız ikisi bu şarda düşür. Qalanlarını digər üç maşın işlədir.

RU: Запустим локально первый шард: из восьми тестов на него приходятся только два. Остальные выполняют другие три машины.

EN: Let's run the first shard locally: only two of the eight tests land in it. The other three machines run the rest.

## s15  (~3:08)
Screen: Code: .github/workflows/playwright-shards.yml (held)

**AZ:** Ayrıca merge-reports işi bütün blob hesabatlarını bir qovluğa endirir və onları tək HTML hesabatına tikir. Burada da if: always() var ki, bir shard yıxılsa belə hesabat alasan.

Say: Ayrıca mörc riports işi bütün blob hesabatlarını bir qovluğa endirir, və onları tək eyç ti em el hesabatına tikir. Burada da if olveyz var ki, bir şard yıxılsa belə hesabat alasan.

RU: Отдельная задача merge-reports скачивает все blob-отчёты в одну папку и сшивает их в единый HTML-отчёт. Здесь тоже есть if: always(), чтобы отчёт был, даже если один шард упал.

EN: A separate merge-reports job downloads all the blob reports into one folder and stitches them into a single HTML report. It also has if: always(), so you get a report even when a shard fails.

## s16  (~3:22)
Screen: Screenshot: images/merged-report.png

**AZ:** Dörd shard-ı lokalda blob ilə işlədib birləşdirdim: səkkiz testin hamısı bir hesabatdadır. CI-da bu qovluq artefakt olur; zip-i endir, bütün qovluğu aç, sonra index.html-i aç.

Say: Dörd şardı lokalda blob ilə işlədib birləşdirdim: səkkiz testin hamısı bir hesabatdadır. si ay-da bu qovluq artefakt olur; zipi endir, bütün qovluğu aç, sonra indeks nöqtə eyç ti em eli aç.

RU: Я запустил четыре шарда локально с blob и объединил их: все восемь тестов в одном отчёте. В CI эта папка становится артефактом: скачай zip, распакуй всю папку, затем открой index.html.

EN: I ran the four shards locally with blob and merged them: all eight tests are in one report. In CI this folder becomes an artifact: download the zip, extract the whole folder, then open index.html.

## s17  (~3:37)
Screen: Table: Daxili reporter-lər

**AZ:** Playwright-ın bir neçə daxili reporter-i var. list canlı log üçün, html gəzilə bilən hesabat üçün, json və junit isə maşınlar üçündür, məsələn Jenkins və ya Azure DevOps üçün.

Say: Pleyraytın bir neçə daxili riportəri var. list canlı log üçün, eyç ti em el gəzilə bilən hesabat üçün, ceysən və cey yunit isə maşınlar üçündür, məsələn Cenkins və ya Ejur dev ops üçün.

RU: У Playwright есть несколько встроенных репортеров. list — для живого лога, html — для удобного отчёта, а json и junit — для машин, например Jenkins или Azure DevOps.

EN: Playwright has several built-in reporters. list is for a live log, html for a browsable report, and json and junit are for machines, such as Jenkins or Azure DevOps.

## s18  (~3:52)
Screen: Code: playwright.config.js (held)

**AZ:** reporter massivi bir neçəsini eyni anda işlədir: list logda görünür, HTML artefakt olur, JUnit isə results.xml yazır. open: 'never' brauzerin özbaşına açılmasının qarşısını alır, ekransız CI-da bu vacibdir.

Say: riportər massivi bir neçəsini eyni anda işlədir: list logda görünür, eyç ti em el artefakt olur, cey yunit isə rizalts nöqtə eks em el yazır. oupən nevər, brauzerin özbaşına açılmasının qarşısını alır. Ekransız si ay-da bu vacibdir.

RU: Массив reporter запускает несколько сразу: list виден в логе, HTML становится артефактом, а JUnit пишет results.xml. open: 'never' не даёт браузеру открываться самому — это важно в CI без экрана.

EN: The reporter array runs several at once: list shows in the log, HTML becomes the artifact, and JUnit writes results.xml. open: 'never' stops the browser opening by itself, which matters on a screenless CI.

## s19  (~4:11)
Screen: Code: use-block.js (typed)

**AZ:** Uğursuzluq üçün diaqnostikanı use blokunda qururuq. Trace yalnız ilk yenidən sınaqda yazılır, ekran görüntüsü və video isə yalnız test yıxılanda saxlanır. Hər şey üçün 'on' qoysan, trace-lər gigabaytlarla yer tutar.

Say: Uğursuzluq üçün diaqnostikanı yuz blokunda qururuq. treys yalnız ilk yenidən sınaqda yazılır, ekran görüntüsü və video isə yalnız test yıxılanda saxlanır. Hər şey üçün on qoysan, treyslər gigabaytlarla yer tutar.

RU: Диагностику для падений настраиваем в блоке use. Trace пишется только на первом повторе, а скриншот и видео сохраняются только при падении. Если везде поставить 'on', трейсы займут гигабайты.

EN: We set up failure diagnostics in the use block. A trace is recorded only on the first retry, and screenshots and video are kept only when a test fails. Set everything to 'on' and traces eat gigabytes.

## s20  (~4:28)
Screen: Terminal: outputs/fail.txt

**AZ:** Bir testi qəsdən sındırdım və CI kimi bir yenidən sınaqla işlətdim. Test iki dəfə yıxıldı, trace isə yalnız retry-da yazıldı.

Say: Bir testi qəsdən sındırdım, və si ay kimi bir yenidən sınaqla işlətdim. Test iki dəfə yıxıldı, treys isə yalnız ritrayda yazıldı.

RU: Я намеренно сломал тест и запустил его с одним повтором, как в CI. Тест упал дважды, а trace записался только на повторе.

EN: I broke a test on purpose and ran it with one retry, like CI. The test failed twice, and the trace was recorded only on the retry.

## s21  (~4:38)
Screen: Terminal: outputs/files.txt

**AZ:** test-results qovluğuna baxaq: ilk cəhddə yalnız ekran görüntüsü var, retry-da isə trace.zip də var. Bu çəkilişdə video yazılmırdı, amma retain-on-failure ilə o da eyni qovluğa düşür.

Say: test rizalts qovluğuna baxaq: ilk cəhddə yalnız ekran görüntüsü var, ritrayda isə treys nöqtə zip də var. Bu çəkilişdə video yazılmırdı, amma riteyn on feylyər ilə, o da eyni qovluğa düşür.

RU: Посмотрим на папку test-results: в первой попытке только скриншот, а в повторе есть и trace.zip. В этой записи видео не писалось, но с retain-on-failure оно попадает в ту же папку.

EN: Look at test-results: the first attempt has only a screenshot, the retry also has trace.zip. Video wasn't recorded in this capture, but with retain-on-failure it lands in the same folder.

## s22  (~4:53)
Screen: Screenshot: images/trace-viewer.png

**AZ:** Trace-i show-trace əmri ilə və ya HTML hesabatındakı trace linki ilə açırsan. Solda hər hərəkət, ortada həmin anın DOM görüntüsü var. Uğursuz addım qırmızı görünür.

Say: treysi şou treys əmri ilə, və ya eyç ti em el hesabatındakı treys linki ilə açırsan. Solda hər hərəkət, ortada həmin anın dom görüntüsü var. Uğursuz addım qırmızı görünür.

RU: Trace открывается командой show-trace или по ссылке trace в HTML-отчёте. Слева каждое действие, в центре снимок DOM в тот момент. Упавший шаг выделен красным.

EN: You open a trace with the show-trace command or the trace link in the HTML report. On the left is every action, in the middle a DOM snapshot of that moment. The failed step is red.

## s23  (~5:07)
Screen: Code: docker-run.sh (typed)

**AZ:** Rəsmi Playwright Docker obrazında Node, brauzerlər və sistem asılılıqları hazırdır. noble Ubuntu 24.04 deməkdir; versiyanı öz @playwright/test versiyana sabitlə.

Say: Rəsmi Pleyrayt Dokər obrazında Noud, brauzerlər və sistem asılılıqları hazırdır. noubl, Ubuntu iyirmi dörd sıfır dörd deməkdir; versiyanı öz Pleyrayt test versiyana sabitlə.

RU: В официальном Docker-образе Playwright уже есть Node, браузеры и системные зависимости. noble означает Ubuntu 24.04; закрепи версию под свою версию @playwright/test.

EN: The official Playwright Docker image ships Node, the browsers and system dependencies. noble means Ubuntu 24.04; pin the version to your @playwright/test version.

## s24  (~5:21)
Screen: Code: Dockerfile.test (held)

**AZ:** Dockerfile-da package.json və lockfile-ı mənbə kodundan əvvəl kopyala. Onda npm ci layeri yalnız lockfile dəyişəndə yenidən qurulur. Brauzerlər isə obrazda artıq var.

Say: Dokərfaylda pekic ceysən və lokfaylı mənbə kodundan əvvəl kopyala. Onda en pi em si ay leyəri yalnız lokfayl dəyişəndə yenidən qurulur. Brauzerlər isə obrazda artıq var.

RU: В Dockerfile копируй package.json и lockfile до остального кода. Тогда слой npm ci пересобирается только при изменении lockfile. А браузеры уже есть в образе.

EN: In the Dockerfile, copy package.json and the lockfile before the rest of the source. Then the npm ci layer rebuilds only when the lockfile changes. The browsers are already in the image.

## s25  (~5:34)
Screen: Code: docker-compose.test.yml (held)

**AZ:** Compose-da app və tests iki servisdir. tests servisi app sağlam olana qədər gözləyir, sonra testləri http://app:3000-ə qarşı işlədir. Hesabat isə volume ilə sənin qovluğuna qayıdır.

Say: Kompouzda ep və tests iki servisdir. tests servisi, ep sağlam olana qədər gözləyir, sonra testləri ep üç min ünvanına qarşı işlədir. Hesabat isə volyum ilə sənin qovluğuna qayıdır.

RU: В Compose app и tests — два сервиса. Сервис tests ждёт, пока app станет здоровым, затем запускает тесты против http://app:3000. А отчёт возвращается в твою папку через volume.

EN: In Compose, app and tests are two services. tests waits until app is healthy, then runs the suite against http://app:3000. The report comes back to your folder through a volume.

## s26  (~5:49)
Screen: Table: Lokal və Docker

**AZ:** Gündəlik işdə lokalda, headed rejimdə işlə, çünki sürətlidir. Push etməzdən əvvəl Docker-da yoxla: mühit CI ilə eynidir və "mənim maşınımda işləyir" problemi aradan qalxır.

Say: Gündəlik işdə lokalda, hedid rejimdə işlə, çünki sürətlidir. puş etməzdən əvvəl Dokərda yoxla: mühit si ay ilə eynidir, və mənim maşınımda işləyir problemi aradan qalxır.

RU: В повседневной работе работай локально в режиме headed — это быстро. Перед push проверяй в Docker: среда та же, что в CI, и проблема «у меня работает» исчезает.

EN: Day to day, work locally in headed mode because it's fast. Before you push, check in Docker: the environment matches CI and "works on my machine" goes away.

## s27  (~6:03)
Screen: Code: .github/workflows/playwright-matrix.yml (held)

**AZ:** Matrix ilə eyni dəsti Chromium, Firefox və WebKit-də paralel işlədə bilərsən. fail-fast: false o deməkdir ki, biri yıxılsa da digərləri dayanmır. Bu çəkilişdə yalnız Chromium var, ona görə matrix-i kod kimi göstəririk.

Say: meytriks ilə eyni dəsti Kromium, Fayərfoks və Vebkitdə paralel işlədə bilərsən. feyl fast fols o deməkdir ki, biri yıxılsa da digərləri dayanmır. Bu çəkilişdə yalnız Kromium var, ona görə meytriksi kod kimi göstəririk.

RU: С matrix можно параллельно запускать тот же набор в Chromium, Firefox и WebKit. fail-fast: false значит, что падение одного не останавливает остальные. В этой записи есть только Chromium, поэтому matrix показываем как код.

EN: With a matrix you can run the same suite in Chromium, Firefox and WebKit in parallel. fail-fast: false means one failing doesn't stop the others. This recording only has Chromium, so we show the matrix as code.

## s28  (~6:20)
Screen: Table: Tez-tez rast gəlinən uğursuzluqlar

**AZ:** Qırmızı işlətmədə Details-ə kliklə və uğursuz addımı aç: xəta demək olar həmişə logun sonundadır. Sonra hesabatı endir və trace-dən keç.

Say: Qırmızı işlətmədə diteylzə kliklə, və uğursuz addımı aç: xəta demək olar həmişə logun sonundadır. Sonra hesabatı endir və treysdən keç.

RU: При красном запуске нажми Details и раскрой упавший шаг: ошибка почти всегда внизу лога. Потом скачай отчёт и пройди по trace.

EN: On a red run, click Details and expand the failed step: the error is almost always at the bottom of the log. Then download the report and step through the trace.

## s29  (~6:31)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: workflow-da npm ci, --with-deps və if: always(). Konfiqurasiya CI dəyişəninə görə tənzimlənir, tətbiq isə bir dəfə başladılır. Böyük dəsti shard-lara böl, trace-i ilk retry-da yaz, Docker ilə CI mühitini lokalda təkrarla.

Say: Xülasə: vörkflouda en pi em si ay, tire tire viz deps, və if olveyz. Konfiqurasiya si ay dəyişəninə görə tənzimlənir, tətbiq isə bir dəfə başladılır. Böyük dəsti şardlara böl, treysi ilk ritrayda yaz, Dokər ilə si ay mühitini lokalda təkrarla.

RU: Итог: в workflow — npm ci, --with-deps и if: always(). Конфигурация настраивается по переменной CI, а приложение запускается один раз. Большой набор дели на шарды, trace пиши на первом повторе, а Docker повторяет среду CI локально.

EN: Summary: npm ci, --with-deps and if: always() in the workflow. The config adapts to the CI variable, and the app is started once. Split a big suite into shards, record traces on the first retry, and use Docker to reproduce CI locally.

## s30  (~6:50)
Screen: Title card: Növbəti: Modul 13

**AZ:** Saytdakı tapşırıqları öz GitHub repozitoriyanda yerinə yetir. Növbəti modulda hər şeyi yekun layihədə bir araya gətirəcəyik. Görüşənədək!

Say: Saytdakı tapşırıqları öz Githab repozitoriyanda yerinə yetir. Növbəti modulda hər şeyi yekun layihədə bir araya gətirəcəyik. Görüşənədək!

RU: Выполни задания с сайта в своём GitHub-репозитории. В следующем модуле соберём всё вместе в итоговом проекте. До встречи!

EN: Do the exercises from the site in your own GitHub repository. In the next module we'll bring everything together in the capstone project. See you!
