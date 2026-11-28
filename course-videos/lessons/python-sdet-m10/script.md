# Python for SDETs, Modul 10: GitHub Actions ilə CI

Lesson page: https://rufatmalikov.com/az/python-sdet/module-10/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 5:13 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 10: GitHub Actions ilə CI

**AZ:** Salam! Python for SDETs kursunun onuncu moduluna xoş gəldin. Bu dərsdə pytest dəstini GitHub Actions-a qoşacağıq.

Say: Salam! Paytan for Es-Di-İ-Tiz kursunun onuncu moduluna xoş gəldin. Bu dərsdə Paytest dəstini Githab Ekşınza qoşacağıq.

RU: Привет! Добро пожаловать в десятый модуль курса Python for SDETs. В этом уроке подключим набор pytest к GitHub Actions.

EN: Hi! Welcome to Module 10 of Python for SDETs. In this lesson we'll wire the pytest suite into GitHub Actions.

## s02  (~0:09)
Screen: Bullet list: CI nə edir?

**AZ:** İşlətməyi xatırlamalı olduğun testlər gec-tez işlədilmir. Fasiləsiz İnteqrasiya, yəni CI, bütün dəsti hər push və pull request-də avtomatik işlədir. Beləcə reqressiya birləşmədən əvvəl tutulur.

Say: İşlətməyi xatırlamalı olduğun testlər, gec-tez işlədilmir. Fasiləsiz İnteqrasiya, yəni si ay, bütün dəsti hər puş və pul rikvestdə avtomatik işlədir. Beləcə reqressiya birləşmədən əvvəl tutulur.

RU: Тесты, которые нужно не забыть запустить, рано или поздно не запускают. Непрерывная интеграция, CI, автоматически запускает весь набор на каждый push и pull request. Так регрессия ловится до слияния.

EN: Tests you have to remember to run eventually don't get run. Continuous Integration, CI, runs the whole suite on every push and pull request automatically. So a regression is caught before it merges.

## s03  (~0:25)
Screen: Bullet list: CI nə edir?

**AZ:** Uğursuz icra commit-i və ya PR-ı qırmızı işarələyir, hesabat isə icraya əlavə olunur. Əsas fayda tələb olunan yoxlamadır: dəst CI-nin təmiz maşınında keçənə qədər PR birləşə bilmir, sadəcə "mənim noutbukumda işləyir" kifayət etmir.

Say: Uğursuz icra komiti, və ya pi-arı qırmızı işarələyir, hesabat isə icraya əlavə olunur. Əsas fayda tələb olunan yoxlamadır: dəst si aynin təmiz maşınında keçənə qədər, pi-ar birləşə bilmir. Sadəcə, mənim noutbukumda işləyir, kifayət etmir.

RU: Упавший запуск помечает коммит или PR красным, а отчёт прикрепляется к запуску. Главная польза — обязательная проверка: PR не сольётся, пока набор не пройдёт на чистой машине CI, а не просто «у меня на ноутбуке работает».

EN: A failed run marks the commit or PR red, and the report is attached to the run. The real payoff is a required check: the PR can't merge until the suite passes on CI's clean machine, not just "works on my laptop".

## s04  (~0:44)
Screen: Code: .github/workflows/tests.yml (held)

**AZ:** GitHub Actions .github/workflows qovluğundakı YAML fayllarını oxuyur. Bu tam workflow-u tests.yml adı ilə saxla. Faylın bir adı, on tətikləyicisi və addımlardan ibarət bir işi var.

Say: Githab Ekşınz, githab vörkflouz qovluğundakı yeməl fayllarını oxuyur. Bu tam vörkflouu tests nöqtə yeməl adı ilə saxla. Faylın bir adı, on tətikləyicisi, və addımlardan ibarət bir işi var.

RU: GitHub Actions читает YAML-файлы из папки .github/workflows. Сохрани этот полный workflow как tests.yml. У файла есть имя, триггер on и задание из шагов.

EN: GitHub Actions reads YAML files from .github/workflows. Save this full workflow as tests.yml. The file has a name, an on trigger, and a job made of steps.

## s05  (~0:59)
Screen: Code: .github/workflows/tests.yml (held)

**AZ:** Workflow main-ə push-larda və hər pull request-də işləyir. Push-u main ilə məhdudlaşdırmaq eyni dəyişikliyin iki dəfə işləməsinin qarşısını alır: feature branch PR açan kimi onsuz da CI alır.

Say: vörkflou, meynə puşlarda və hər pul rikvestdə işləyir. puşu meyn ilə məhdudlaşdırmaq, eyni dəyişikliyin iki dəfə işləməsinin qarşısını alır: fiçər brenç, pi-ar açan kimi onsuz da si ay alır.

RU: Workflow срабатывает на push в main и на каждый pull request. Ограничение push веткой main не даёт одному изменению запуститься дважды: feature-ветка и так получает CI, как только открыт PR.

EN: The workflow runs on pushes to main and on every pull request. Scoping push to main avoids running the same change twice: a feature branch gets CI anyway as soon as its PR is open.

## s06  (~1:14)
Screen: Code: .github/workflows/tests.yml (held)

**AZ:** Addımlar ya uses ilə hazır action, ya da run ilə shell əmrləridir. İlk addım, checkout, sənin test repo-nu runner-a klonlayır.

Say: Addımlar, ya yuzız ilə hazır ekşın, ya da ran ilə şel əmrləridir. İlk addım, çekaut, sənin test reponu ranərə klonlayır.

RU: Шаги — это либо готовые action через uses, либо shell-команды через run. Первый шаг, checkout, клонирует твой тестовый репозиторий на runner.

EN: Steps are either ready-made actions with uses, or shell commands with run. The first step, checkout, clones your test repo onto the runner.

## s07  (~1:24)
Screen: Code: .github/workflows/tests.yml (held)

**AZ:** setup-python və setup-node iki runtime-ı quraşdırır. Node yalnız TestMarket Lab-ı işlətmək üçün lazımdır. cache pip isə endirilmiş paketləri icralar arasında yenidən işlədir.

Say: setap paytan və setap noud, iki rantaymı quraşdırır. Noud yalnız Test Market Ləb-ı işlətmək üçün lazımdır. keş pip isə, endirilmiş paketləri icralar arasında yenidən işlədir.

RU: setup-python и setup-node ставят два рантайма. Node нужен только для запуска TestMarket Lab. А cache: pip переиспользует скачанные пакеты между запусками.

EN: setup-python and setup-node install the two runtimes. Node is only there to run TestMarket Lab. And cache: pip reuses downloaded packages between runs.

## s08  (~1:38)
Screen: Code: .github/workflows/tests.yml (held)

**AZ:** Sonra bərkidilmiş asılılıqlar quraşdırılır. requirements.txt quraşdırdığın hər şeyi siyahılamalıdır: pytest-html çatışmırsa, --html addımı CI-də uğursuz olur.

Say: Sonra bərkidilmiş asılılıqlar quraşdırılır. rikvayrmənts tekst quraşdırdığın hər şeyi siyahılamalıdır: Paytest eyç-ti-em-el çatışmırsa, tire tire eyç-ti-em-el addımı si aydə uğursuz olur.

RU: Затем ставятся зафиксированные зависимости. requirements.txt должен перечислять всё, что ты установил: если нет pytest-html, шаг с --html в CI упадёт.

EN: Next, the pinned dependencies are installed. requirements.txt must list everything you've installed: if pytest-html is missing, the --html step fails in CI.

## s09  (~1:53)
Screen: Terminal: outputs/freeze.txt

**AZ:** Ona görə hər yeni quraşdırmadan sonra pip freeze-i yenidən işlət. Faylda pytest, requests, pytest-playwright və pytest-html var: CI-yə lazım olan hər şey.

Say: Ona görə, hər yeni quraşdırmadan sonra pip frizi yenidən işlət. Faylda Paytest, rikvests, paytest pleyrayt və Paytest eyç-ti-em-el var: si ayyə lazım olan hər şey.

RU: Поэтому после каждой новой установки заново запускай pip freeze. В файле есть pytest, requests, pytest-playwright и pytest-html — всё, что нужно CI.

EN: So after every new install, run pip freeze again. The file has pytest, requests, pytest-playwright and pytest-html: everything CI needs.

## s10  (~2:06)
Screen: Code: .github/workflows/tests.yml (held)

**AZ:** playwright install --with-deps chromium brauzeri və onun Linux sistem kitabxanalarını endirir. Headless runner-in onlara ehtiyacı var.

Say: pleyrayt instol tire tire viz deps kromium, brauzeri və onun Linuks sistem kitabxanalarını endirir. hedləs ranərin onlara ehtiyacı var.

RU: playwright install --with-deps chromium скачивает браузер и его системные библиотеки Linux. Они нужны headless-раннеру.

EN: playwright install --with-deps chromium downloads the browser and its Linux system libraries. The headless runner needs them.

## s11  (~2:17)
Screen: Code: .github/workflows/tests.yml (held)

**AZ:** Sonra TestMarket Lab-ı klonlayırıq, npm install edirik və npm start-ı ampersand ilə arxa planda başladırıq.

Say: Sonra Test Market Ləb-ı klonlayırıq, en-pi-em instol edirik, və en-pi-em startı ampersand ilə arxa planda başladırıq.

RU: Затем клонируем TestMarket Lab, делаем npm install и запускаем npm start в фоне через амперсанд.

EN: Then we clone TestMarket Lab, run npm install, and start npm start in the background with an ampersand.

## s12  (~2:26)
Screen: Code: wait_for_app.sh (typed)

**AZ:** npm start & dərhal qayıdır, server isə hələ açılır. Bu dövr /api/products cavab verənə qədər hər saniyə yoxlayır. curl-un -f bayrağı 4xx və 5xx cavablarında sıfırdan fərqli kod qaytarır.

Say: en-pi-em start ampersand dərhal qayıdır, server isə hələ açılır. Bu dövr, ey pi ay prodəkts cavab verənə qədər hər saniyə yoxlayır. körlun tire ef bayrağı, dörd yüzlük və beş yüzlük cavablarda sıfırdan fərqli kod qaytarır.

RU: npm start & возвращается сразу, а сервер ещё поднимается. Этот цикл каждую секунду проверяет /api/products, пока тот не ответит. Флаг -f у curl даёт ненулевой код на ответах 4xx и 5xx.

EN: npm start & returns immediately while the server is still booting. This loop checks /api/products every second until it answers. curl's -f flag returns non-zero on 4xx and 5xx responses.

## s13  (~2:44)
Screen: Terminal: outputs/waitok.txt

**AZ:** Eyni dövrü lokalda ayrıca faylda işlədək. Tətbiq işləyəndə curl ilk cəhddə məhsulların JSON-unu qaytarır və dövr sıfır kodu ilə çıxır: növbəti addım başlaya bilər.

Say: Eyni dövrü lokalda ayrıca faylda işlədək. Tətbiq işləyəndə, körl ilk cəhddə məhsulların Ceysənunu qaytarır, və dövr sıfır kodu ilə çıxır: növbəti addım başlaya bilər.

RU: Запустим тот же цикл локально, в отдельном файле. Когда приложение работает, curl с первой попытки возвращает JSON товаров, и цикл выходит с кодом 0: можно начинать следующий шаг.

EN: Let's run the same loop locally from its own file. With the app up, curl returns the products JSON on the first try and the loop exits with code 0: the next step can start.

## s14  (~2:57)
Screen: Terminal: outputs/noapp.txt

**AZ:** Tətbiq qalxmamış pytest işləsə nə olur? Hər API testi Connection refused ilə uğursuz olur. Hələ dinləməyən serverə qarşı testləri başlatmaq klassik CI flake-idir.

Say: Tətbiq qalxmamış Paytest işləsə nə olur? Hər ey pi ay testi, kənekşın rifyuzd ilə uğursuz olur. Hələ dinləməyən serverə qarşı testləri başlatmaq, klassik si ay fleykidir.

RU: А что, если pytest запустится до того, как поднимется приложение? Каждый API-тест падает с Connection refused. Запуск тестов против сервера, который ещё не слушает, — классический флейк в CI.

EN: What if pytest runs before the app is up? Every API test fails with Connection refused. Starting tests against a server that isn't listening yet is the classic CI flake.

## s15  (~3:11)
Screen: Terminal: outputs/waitfail.txt

**AZ:** Tətbiq heç qalxmasa, dövr otuz saniyədən sonra aydın mesajla addımı uğursuz edir. Problem test addımında bağlantı xətaları divarının arxasında gizlənmir.

Say: Tətbiq heç qalxmasa, dövr otuz saniyədən sonra, aydın mesajla addımı uğursuz edir. Problem test addımında, bağlantı xətaları divarının arxasında gizlənmir.

RU: Если приложение так и не поднимется, цикл через 30 секунд проваливает шаг с понятным сообщением. Проблема не прячется за стеной ошибок соединения в шаге тестов.

EN: If the app never comes up, the loop fails the step after 30 seconds with a clear message. The problem doesn't hide behind a wall of connection errors in the test step.

## s16  (~3:24)
Screen: Code: .github/workflows/tests.yml (held)

**AZ:** Sonra testlər Modul 9-dakı hesabat bayraqları ilə işləyir: -ra, --html və --self-contained-html.

Say: Sonra testlər, doqquzuncu moduldakı hesabat bayraqları ilə işləyir: tire ar ey, tire tire eyç-ti-em-el və tire tire self kənteynd eyç-ti-em-el.

RU: Затем тесты запускаются с флагами отчёта из модуля 9: -ra, --html и --self-contained-html.

EN: Then the tests run with the reporting flags from Module 9: -ra, --html and --self-contained-html.

## s17  (~3:35)
Screen: Terminal: outputs/run.txt

**AZ:** Bu əmri lokalda işlədək; CI-də runner da məhz bu əmri işlədəcək. Testlər keçir, buraxılan test xülasədə görünür və report.html yazılır.

Say: Bu əmri lokalda işlədək. si aydə ranər da məhz bu əmri işlədəcək. Testlər keçir, buraxılan test xülasədə görünür, və riport nöqtə eyç-ti-em-el yazılır.

RU: Запустим эту команду локально: в CI runner выполнит ровно её. Тесты проходят, пропущенный тест виден в сводке, и записывается report.html.

EN: Let's run this command locally; in CI the runner runs exactly this. The tests pass, the skipped test shows in the summary, and report.html is written.

## s18  (~3:47)
Screen: Code: .github/workflows/tests.yml (held)

**AZ:** upload-artifact report.html-i workflow icrasına əlavə edir. if: always() açardır: onsuz uğursuz pytest addımı işi bitirir və yükləmə buraxılır, yəni hesabatı məhz ən çox lazım olanda itirərdin.

Say: aploud artifekt, riport nöqtə eyç-ti-em-eli vörkflou icrasına əlavə edir. if olveyz açardır: onsuz, uğursuz Paytest addımı işi bitirir və yükləmə buraxılır. Yəni hesabatı məhz ən çox lazım olanda itirərdin.

RU: upload-artifact прикрепляет report.html к запуску workflow. Ключ — if: always(): без него упавший шаг pytest завершает задание и загрузка пропускается, то есть отчёт пропал бы именно тогда, когда он нужнее всего.

EN: upload-artifact attaches report.html to the workflow run. if: always() is the key: without it, a failing pytest step ends the job and the upload is skipped, so you'd lose the report exactly when you need it most.

## s19  (~4:04)
Screen: Bullet list: Branch qorunması

**AZ:** Workflow yaşıl işləyəndən sonra onu məcburi et: repo-nun Settings, Branches bölməsində main üçün qayda əlavə et və birləşmədən əvvəl test işinin keçməsini tələb et.

Say: vörkflou yaşıl işləyəndən sonra, onu məcburi et: reponun setinqz, brençiz bölməsində meyn üçün qayda əlavə et, və birləşmədən əvvəl test işinin keçməsini tələb et.

RU: Когда workflow заработает зелёным, сделай его обязательным: в Settings → Branches репозитория добавь правило для main, требующее прохождения задания test перед слиянием.

EN: Once the workflow runs green, make it mandatory: in the repo's Settings, Branches, add a rule for main that requires the test job to pass before merging.

## s20  (~4:17)
Screen: Bullet list: Branch qorunması

**AZ:** Bundan sonra heç bir qırmızı PR main-ə çata bilməz. Workflow sən onu tələb olunan status yoxlaması edənə qədər yalnız bildirir; bu addım CI-ni əsl birləşmə darvazasına çevirir.

Say: Bundan sonra, heç bir qırmızı pi-ar meynə çata bilməz. vörkflou, sən onu tələb olunan status yoxlaması edənə qədər, yalnız bildirir. Bu addım, si ayni əsl birləşmə darvazasına çevirir.

RU: После этого ни один красный PR не попадёт в main. Пока workflow не стал обязательной проверкой статуса, он только сообщает; этот шаг превращает CI в настоящий барьер слияния.

EN: From then on no red PR can reach main. Until you make it a required status check, the workflow only reports; this step turns CI into a real merge gate.

## s21  (~4:32)
Screen: Bullet list: Bonus: push-da smoke, PR-da tam

**AZ:** Bonus: işi ikiyə böl. Hər push-da yalnız -m smoke işlət, pull request-lərdə isə tam dəsti. Push-larda sürətli əks-əlaqə, birləşmədən əvvəl hərtərəfli yoxlama.

Say: Bonus: işi ikiyə böl. Hər puşda yalnız tire em smouk işlət, pul rikvestlərdə isə tam dəsti. puşlarda sürətli əks-əlaqə, birləşmədən əvvəl hərtərəfli yoxlama.

RU: Бонус: раздели задание на два. На каждый push запускай только -m smoke, а на pull request — полный набор. Быстрая обратная связь на push, тщательная проверка перед слиянием.

EN: Bonus: split the job in two. Run only -m smoke on every push, and the full suite on pull requests. Fast feedback on pushes, a thorough check before merging.

## s22  (~4:44)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: forma checkout, runtime-lar, asılılıqlar və brauzer, tətbiqi başlat və gözlə, pytest işlət, hesabatı yüklə. --with-deps və gözləmə dövrü yalnız CI-də rast gəlinən iki təfərrüatdır. Sonda yoxlamanı tələb olunan et.

Say: Xülasə: forma belədir: çekaut, rantaymlar, asılılıqlar və brauzer, tətbiqi başlat və gözlə, Paytest işlət, hesabatı yüklə. tire tire viz deps və gözləmə dövrü, yalnız si aydə rast gəlinən iki təfərrüatdır. Sonda yoxlamanı tələb olunan et.

RU: Итог: checkout, рантаймы, зависимости и браузер, запустить приложение и дождаться его, запустить pytest, загрузить отчёт. --with-deps и цикл ожидания — две детали, которые встречаются только в CI. И в конце сделай проверку обязательной.

EN: Summary: checkout, runtimes, dependencies and browser, start the app and wait for it, run pytest, upload the report. --with-deps and the wait loop are the two CI-only details. Finally, make the check required.

## s23  (~5:03)
Screen: Title card: Növbəti: Modul 11

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda hər şeyi bir capstone layihəsində birləşdirəcəyik. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda hər şeyi bir kəpstoun layihəsində birləşdirəcəyik. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле соберём всё в одном проекте capstone. До встречи!

EN: Do the exercises on the site. In the next module we'll bring everything together in one capstone project. See you!
