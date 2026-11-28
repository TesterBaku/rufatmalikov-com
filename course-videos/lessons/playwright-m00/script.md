# Playwright Kursu, Modul 0: Kurs xəritəsi və quraşdırma

Lesson page: https://rufatmalikov.com/az/course/module-0/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 5:41 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Kurs xəritəsi və quraşdırma

**AZ:** Salam! Playwright kursuna xoş gəldin. Bu modulun sonunda öz kompüterində işləyən ilk testin olacaq, heç bir əvvəlki Playwright təcrübəsi lazım deyil.

Say: Salam! Pleyrayt kursuna xoş gəldin. Bu modulun sonunda, öz kompüterində işləyən ilk testin olacaq. Heç bir əvvəlki Pleyrayt təcrübəsi lazım deyil.

RU: Привет! Добро пожаловать в курс Playwright. К концу этого модуля у тебя будет первый тест, работающий на твоём компьютере, и никакой опыт с Playwright не нужен.

EN: Hi! Welcome to the Playwright course. By the end of this module you'll have your first test running on your own computer, no prior Playwright experience needed.

## s02  (~0:11)
Screen: Bullet list: Bu dərsdə

**AZ:** Playwright-in nə olduğunu, kurs xəritəsini, lazım olan üç aləti görəcəksən. Sonra layihəni yaradıb ilk testi işlədəcəyik və TestMarket Lab tətbiqini quracağıq.

Say: Pleyraytın nə olduğunu, kurs xəritəsini, və lazım olan üç aləti görəcəksən. Sonra layihəni yaradıb, ilk testi işlədəcəyik, və Test Market Ləb tətbiqini quracağıq.

RU: Ты узнаешь, что такое Playwright, увидишь карту курса и три нужных инструмента. Потом создадим проект, запустим первый тест и поставим приложение TestMarket Lab.

EN: You'll see what Playwright is, the course map and the three tools you need. Then we'll create the project, run the first test and set up the TestMarket Lab app.

## s03  (~0:24)
Screen: Bullet list: Playwright

**AZ:** Playwright Microsoft tərəfindən hazırlanmış açıq mənbəli brauzer avtomatlaşdırma freymvorkudur. Chromium, Firefox və WebKit-i dəstəkləyir, yəni bir test bütün əsas brauzerlərdə işləyə bilər.

Say: Pleyrayt, Maykrosoft tərəfindən hazırlanmış, açıq mənbəli brauzer avtomatlaşdırma freymvorkudur. Kromium, Fayərfoks və Vebkiti dəstəkləyir. Yəni bir test, bütün əsas brauzerlərdə işləyə bilər.

RU: Playwright — это фреймворк автоматизации браузера с открытым кодом от Microsoft. Он поддерживает Chromium, Firefox и WebKit, то есть один тест может работать во всех основных браузерах.

EN: Playwright is an open-source browser automation framework made by Microsoft. It supports Chromium, Firefox and WebKit, so one test can run in all the major browsers.

## s04  (~0:40)
Screen: Table: Niyə Playwright?

**AZ:** Niyə məhz Playwright? Sürətlidir, çünki testlər paralel işləyir. Etibarlıdır, çünki avtomatik gözləyir və sleep yazmırsan. Güclüdür: API testi, şəbəkə müdaxiləsi, auth və mobil emulyasiya hamısı daxildir.

Say: Niyə məhz Pleyrayt? Sürətlidir, çünki testlər paralel işləyir. Etibarlıdır, çünki avtomatik gözləyir, və slip yazmırsan. Güclüdür: ey pi ay testi, şəbəkə müdaxiləsi, os, və mobil emulyasiya, hamısı daxildir.

RU: Почему именно Playwright? Он быстрый, потому что тесты идут параллельно. Надёжный, потому что сам ждёт, и sleep писать не нужно. Мощный: API-тесты, перехват сети, авторизация и мобильная эмуляция уже встроены.

EN: Why Playwright? It's fast, because tests run in parallel. It's reliable, because it waits automatically and you don't write sleep. It's powerful: API testing, network interception, auth and mobile emulation are all built in.

## s05  (~0:56)
Screen: Table: Kurs xəritəsi

**AZ:** Kurs boyu real bir avtomatlaşdırma layihəsi quracağıq və hər modul yeni bir qat əlavə edir: əsaslar, keyfiyyət, miqyas və peşəkar səviyyə. POM və ya CI kimi terminlər yenidirsə, narahat olma, hər birinə ayrıca modul var.

Say: Kurs boyu real bir avtomatlaşdırma layihəsi quracağıq, və hər modul yeni bir qat əlavə edir: əsaslar, keyfiyyət, miqyas, və peşəkar səviyyə. pi ou em və ya si ay kimi terminlər yenidirsə, narahat olma. Hər birinə ayrıca modul var.

RU: За курс мы построим настоящий проект автоматизации, и каждый модуль добавляет новый слой: основы, качество, масштаб и профессиональный уровень. Если POM или CI звучат незнакомо, не волнуйся: каждому посвящён отдельный модуль.

EN: Over the course we'll build a real automation project, and every module adds a layer: basics, quality, scale and the professional level. If terms like POM or CI are new, don't worry, each one gets its own module.

## s06  (~1:15)
Screen: Bullet list: Manual QA → avtomatlaşdırma

**AZ:** Manual QA-da hər addımı əllə edirsən, avtomatlaşdırmada isə həmin addımları kodla yazırsan. Manual test bir dəfədir, avtomatik test isə yüzlərlə dəfə, saniyələr içində işləyir. Test düşüncə tərzin artıq var, kod yazmaq isə öyrənilir.

Say: Manual kyu-ey-da hər addımı əllə edirsən, avtomatlaşdırmada isə həmin addımları kodla yazırsan. Manual test bir dəfədir, avtomatik test isə yüzlərlə dəfə, saniyələr içində işləyir. Test düşüncə tərzin artıq var, kod yazmaq isə öyrənilir.

RU: В ручном QA ты делаешь каждый шаг руками, а в автоматизации записываешь те же шаги кодом. Ручной тест — один раз, автотест работает сотни раз за секунды. Тестовое мышление у тебя уже есть, а писать код можно научиться.

EN: In manual QA you do every step by hand; in automation you write the same steps as code. A manual test runs once; an automated test runs hundreds of times in seconds. You already have the testing mindset, and coding can be learned.

## s07  (~1:33)
Screen: Table: Üç alət

**AZ:** İndi üç alət quraşdırırıq. Node.js-in Current yox, LTS versiyası. VS Code və iki əlavə: Playwright Test for VSCode və ESLint. Və Git, standart seçimlərlə.

Say: İndi üç alət quraşdırırıq. Noud Ci-esin Karent yox, el-ti-es versiyası. Vi-es koud, və iki əlavə: Pleyrayt test for Vi-es koud, və İ-es-lint. Və Git, standart seçimlərlə.

RU: Теперь ставим три инструмента. Node.js — версию LTS, а не Current. VS Code и два расширения: Playwright Test for VSCode и ESLint. И Git со стандартными настройками.

EN: Now we install three tools. Node.js, the LTS version, not Current. VS Code with two extensions: Playwright Test for VSCode and ESLint. And Git, with the default options.

## s08  (~1:47)
Screen: Terminal: outputs/versions.txt

**AZ:** Quraşdırandan sonra terminalda yoxla. Node 20 və ya daha yüksək, npm 10 və ya daha yüksək olmalıdır, git də versiyasını göstərir.

Say: Quraşdırandan sonra, terminalda yoxla. Noud iyirmi və ya daha yüksək, en-pi-em on və ya daha yüksək olmalıdır. git də versiyasını göstərir.

RU: После установки проверь в терминале. Node должен быть 20 или выше, npm — 10 или выше, и git тоже показывает свою версию.

EN: After installing, check in the terminal. Node should be 20 or higher, npm 10 or higher, and git shows its version too.

## s09  (~1:58)
Screen: Code: setup.sh (typed)

**AZ:** Yeni qovluq yaradırıq, içinə keçirik və npm init playwright@latest əmrini işlədirik. Bu, interaktiv quraşdırmadır.

Say: Yeni qovluq yaradırıq, içinə keçirik, və en-pi-em init pleyrayt et leytist əmrini işlədirik. Bu, interaktiv quraşdırmadır.

RU: Создаём новую папку, переходим в неё и запускаем npm init playwright@latest. Это интерактивная установка.

EN: We create a new folder, go into it and run npm init playwright@latest. It's an interactive setup.

## s10  (~2:08)
Screen: Table: Quraşdırma sualları

**AZ:** Suallara belə cavab ver: dil TypeScript, test qovluğu tests, GitHub Actions hələlik false, brauzerləri quraşdırmaq isə mütləq true. Brauzerlərin yüklənməsi bir neçə dəqiqə çəkə bilər.

Say: Suallara belə cavab ver: dil Tayp-skript, test qovluğu tests, Githab Ekşınz hələlik fols, brauzerləri quraşdırmaq isə mütləq tru. Brauzerlərin yüklənməsi bir neçə dəqiqə çəkə bilər.

RU: Отвечай на вопросы так: язык TypeScript, папка тестов tests, GitHub Actions пока false, а установка браузеров обязательно true. Загрузка браузеров может занять несколько минут.

EN: Answer the questions like this: language TypeScript, tests folder tests, GitHub Actions false for now, and installing browsers definitely true. Downloading the browsers can take a few minutes.

## s11  (~2:23)
Screen: Code: struktur.txt (typed)

**AZ:** Qovluğu VS Code-da aç və Explorer-ə bax. tests qovluğu, playwright.config.ts, package.json və node_modules görəcəksən.

Say: Qovluğu Vi-es koudda aç, və İksplorerə bax. tests qovluğu, pleyrayt konfiq ti-es, pekic ceysən, və noud modyuls görəcəksən.

RU: Открой папку в VS Code и посмотри в Explorer. Ты увидишь папку tests, playwright.config.ts, package.json и node_modules.

EN: Open the folder in VS Code and look at the Explorer. You'll see the tests folder, playwright.config.ts, package.json and node_modules.

## s12  (~2:33)
Screen: Code: package.json (held)

**AZ:** package.json layihənin identifikasiya kartıdır: asılılıqları və skriptləri saxlayır. Burada @playwright/test asılılığı var, scripts-ə də test skriptini əlavə etdik.

Say: pekic ceysən, layihənin identifikasiya kartıdır: asılılıqları və skriptləri saxlayır. Burada Pleyrayt test asılılığı var. skripts bölməsinə də test skriptini əlavə etdik.

RU: package.json — это удостоверение проекта: здесь зависимости и скрипты. Тут есть зависимость @playwright/test, а в scripts мы добавили скрипт test.

EN: package.json is the project's ID card: it holds dependencies and scripts. Here's the @playwright/test dependency, and we added a test script under scripts.

## s13  (~2:47)
Screen: Code: tests/example.spec.ts (held)

**AZ:** Bütün .spec.ts faylları tests qovluğunda yaşayır və Playwright onları avtomatik tapır. Hazır nümunədə iki test var: biri səhifə başlığını, digəri Get started linkini yoxlayır.

Say: Bütün spek ti-es faylları tests qovluğunda yaşayır, və Pleyrayt onları avtomatik tapır. Hazır nümunədə iki test var: biri səhifə başlığını, digəri Get startid linkini yoxlayır.

RU: Все файлы .spec.ts живут в папке tests, и Playwright находит их сам. В готовом примере два теста: один проверяет заголовок страницы, другой — ссылку Get started.

EN: All .spec.ts files live in the tests folder and Playwright finds them automatically. The ready-made example has two tests: one checks the page title, the other the Get started link.

## s14  (~3:01)
Screen: Code: playwright.config.ts (held)

**AZ:** playwright.config.ts əsas konfiqurasiya faylıdır. Hansı brauzerlərin işlədiləcəyini, baseURL-i, testlərin paralel işləyib-işləmədiyini və uğursuz testlərin yenidən cəhd edilməsini buradan tənzimləyirsən.

Say: pleyrayt konfiq ti-es, əsas konfiqurasiya faylıdır. Hansı brauzerlərin işlədiləcəyini, beys yu-ar-eli, testlərin paralel işləyib-işləmədiyini, və uğursuz testlərin yenidən cəhd edilməsini buradan tənzimləyirsən.

RU: playwright.config.ts — главный файл конфигурации. Здесь настраиваешь, какие браузеры запускать, baseURL, идут ли тесты параллельно и повторять ли упавшие тесты.

EN: playwright.config.ts is the main configuration file. Here you set which browsers run, the baseURL, whether tests run in parallel and whether failed tests are retried.

## s15  (~3:18)
Screen: Terminal: outputs/list.txt

**AZ:** Testlərin siyahısına baxaq. İki test üç brauzerdə: chromium, firefox və webkit. Cəmi altı işləmə alınır.

Say: Testlərin siyahısına baxaq. İki test, üç brauzerdə: kromium, fayərfoks və vebkit. Cəmi altı işləmə alınır.

RU: Посмотрим список тестов. Два теста в трёх браузерах: chromium, firefox и webkit. Всего получается шесть запусков.

EN: Let's list the tests. Two tests in three browsers: chromium, firefox and webkit. That's six runs in total.

## s16  (~3:26)
Screen: Bullet list: npx playwright test

**AZ:** npx playwright test hamısını işlədir, npm test də eyni şeyi edir. Öz kompüterində altı keçən test görəcəksən. Bu videonu yazdığımız mühitdə isə nümunənin açdığı playwright.dev saytına çıxış yoxdur və yalnız Chromium var, ona görə bir az sonra TestMarket Lab-a qarşı kiçik bir test işlədəcəyik.

Say: en-pi-eks pleyrayt test hamısını işlədir, en-pi-em test də eyni şeyi edir. Öz kompüterində altı keçən test görəcəksən. Bu videonu yazdığımız mühitdə isə, nümunənin açdığı pleyrayt dev saytına çıxış yoxdur, və yalnız Kromium var. Ona görə, bir az sonra Test Market Ləb-a qarşı kiçik bir test işlədəcəyik.

RU: npx playwright test запускает всё, npm test делает то же самое. На своём компьютере ты увидишь шесть пройденных тестов. А в среде, где записано это видео, нет доступа к playwright.dev, который открывает пример, и есть только Chromium, поэтому чуть позже запустим маленький тест против TestMarket Lab.

EN: npx playwright test runs everything, and npm test does the same. On your computer you'll see six passing tests. The environment this video was recorded in can't reach playwright.dev, which the example opens, and has only Chromium, so a bit later we'll run a small test against TestMarket Lab instead.

## s17  (~3:50)
Screen: Code: testmarket-lab.sh (typed)

**AZ:** Modul 2-dən etibarən tapşırıqlar TestMarket Lab-a qarşı yazılır. Bu, ayrı bir layihədir: klonla, npm install ilə quraşdır və npm start ilə işə sal.

Say: Modul ikidən etibarən, tapşırıqlar Test Market Ləb-a qarşı yazılır. Bu, ayrı bir layihədir: klonla, en pi em instol ilə quraşdır, və en-pi-em start ilə işə sal.

RU: Начиная с модуля 2, задания пишутся против TestMarket Lab. Это отдельный проект: клонируй, установи через npm install и запусти через npm start.

EN: From Module 2 on, the exercises are written against TestMarket Lab. It's a separate project: clone it, install with npm install and start it with npm start.

## s18  (~4:03)
Screen: Terminal: outputs/start.txt

**AZ:** Tətbiq işə düşür və demo hesabları göstərir: müştəri və admin. Onu bu terminalda işlək saxla, testləri isə başqa terminalda işlət.

Say: Tətbiq işə düşür, və demo hesabları göstərir: müştəri və admin. Onu bu terminalda işlək saxla, testləri isə başqa terminalda işlət.

RU: Приложение запускается и показывает демо-аккаунты: покупателя и админа. Держи его запущенным в этом терминале, а тесты запускай в другом.

EN: The app starts and shows the demo accounts: customer and admin. Keep it running in this terminal and run your tests in another one.

## s19  (~4:14)
Screen: Screenshot: images/home.png

**AZ:** Brauzerdə localhost:3000 ünvanını aç və TestMarket mağazasını görəcəksən. Məlumatları sıfırlamaq üçün tətbiqin qovluğunda npm run reset işlət.

Say: Brauzerdə lokalhost üç min ünvanını aç, və Test Market mağazasını görəcəksən. Məlumatları sıfırlamaq üçün, tətbiqin qovluğunda en-pi-em ran riset işlət.

RU: Открой в браузере localhost:3000, и увидишь магазин TestMarket. Чтобы сбросить данные, запусти npm run reset в папке приложения.

EN: Open localhost:3000 in the browser and you'll see the TestMarket shop. To reset the data, run npm run reset in the app's folder.

## s20  (~4:26)
Screen: Code: playwright.config.ts (held)

**AZ:** İndi test layihəni tətbiqə yönəlt: playwright.config.ts-də baseURL-i localhost:3000 et. Bundan sonra page.goto ilə nisbi yollar işlək tətbiqə bağlanır.

Say: İndi test layihəni tətbiqə yönəlt: pleyrayt konfiq ti-esdə beys yu-ar-eli lokalhost üç min et. Bundan sonra peyc qou tu ilə nisbi yollar, işlək tətbiqə bağlanır.

RU: Теперь направь тестовый проект на приложение: в playwright.config.ts задай baseURL localhost:3000. После этого относительные пути в page.goto ведут на запущенное приложение.

EN: Now point your test project at the app: in playwright.config.ts set baseURL to localhost:3000. From then on, relative paths in page.goto go to the running app.

## s21  (~4:39)
Screen: Code: tests/testmarket.spec.ts (typed)

**AZ:** Yoxlamaq üçün kiçik bir test yazaq: ana səhifəni açır və başlıqda TestMarket Lab olduğunu yoxlayır. Diqqət et, page.goto-ya sadəcə kəsr xətti veririk.

Say: Yoxlamaq üçün kiçik bir test yazaq: ana səhifəni açır, və başlıqda Test Market Ləb olduğunu yoxlayır. Diqqət et, peyc qou tu-ya sadəcə kəsr xətti veririk.

RU: Для проверки напишем маленький тест: он открывает главную страницу и проверяет, что в заголовке есть TestMarket Lab. Обрати внимание: в page.goto передаём просто слэш.

EN: To check, let's write a small test: it opens the home page and checks that the title contains TestMarket Lab. Notice we pass just a slash to page.goto.

## s22  (~4:52)
Screen: Terminal: outputs/first-run.txt

**AZ:** --project=chromium ilə yalnız Chromium-da işlədirik və test keçir. baseURL işləyir: kəsr xətti localhost:3000 oldu.

Say: tire tire prociekt bərabərdir kromium ilə yalnız Kromiumda işlədirik, və test keçir. beys yu-ar-el işləyir: kəsr xətti, lokalhost üç min oldu.

RU: С --project=chromium запускаем только в Chromium, и тест проходит. baseURL работает: слэш превратился в localhost:3000.

EN: With --project=chromium we run only in Chromium, and the test passes. The baseURL works: the slash became localhost:3000.

## s23  (~5:03)
Screen: Screenshot: images/report.png

**AZ:** npx playwright show-report HTML hesabatını brauzerdə açır. Hər testin statusunu və müddətini görürsən, uğursuzluqda isə skrinşot və izlər də burada olur.

Say: en-pi-eks pleyrayt şou riport, eyç ti em el hesabatını brauzerdə açır. Hər testin statusunu və müddətini görürsən. Uğursuzluqda isə, skrinşot və izlər də burada olur.

RU: npx playwright show-report открывает HTML-отчёт в браузере. Видно статус и длительность каждого теста, а при падении здесь же скриншоты и трейсы.

EN: npx playwright show-report opens the HTML report in the browser. You see each test's status and duration, and on failure the screenshots and traces are here too.

## s24  (~5:16)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: Playwright bir testi üç brauzerdə işlədir. Üç alət quraşdırdın, layihədə üç vacib fayl var. Testləri npx playwright test ilə işlət, nəticəni show-report ilə gör.

Say: Xülasə: Pleyrayt, bir testi üç brauzerdə işlədir. Üç alət quraşdırdın, layihədə üç vacib fayl var. Testləri en-pi-eks pleyrayt test ilə işlət, nəticəni şou riport ilə gör.

RU: Итог: Playwright запускает один тест в трёх браузерах. Ты поставил три инструмента, в проекте три важных файла. Запускай тесты через npx playwright test, а результат смотри через show-report.

EN: Summary: Playwright runs one test in three browsers. You installed three tools, and the project has three key files. Run tests with npx playwright test and see the results with show-report.

## s25  (~5:30)
Screen: Title card: Növbəti: Modul 1

**AZ:** Yoxlama siyahısını saytda tamamla. Növbəti modulda hər test faylında lazım olan JavaScript və TypeScript-i öyrənəcəyik. Görüşənədək!

Say: Yoxlama siyahısını saytda tamamla. Növbəti modulda, hər test faylında lazım olan Cava-skript və Tayp-skripti öyrənəcəyik. Görüşənədək!

RU: Пройди чек-лист на сайте. В следующем модуле изучим JavaScript и TypeScript, которые нужны в каждом тестовом файле. До встречи!

EN: Finish the checklist on the site. In the next module we'll learn the JavaScript and TypeScript you need in every test file. See you!
