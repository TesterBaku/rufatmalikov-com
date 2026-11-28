# Playwright Kursu, Modul 13: Yekun layihə

Lesson page: https://rufatmalikov.com/az/course/module-13/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 5:21 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 13: Yekun layihə

**AZ:** Salam! Playwright kursunun yekun layihəsinə xoş gəldin. Bu dərsdə indiyə qədər öyrəndiyimiz hər şeyi bir peşəkar test çərçivəsində birləşdirəcəyik.

Say: Salam! Pleyrayt kursunun yekun layihəsinə xoş gəldin. Bu dərsdə indiyə qədər öyrəndiyimiz hər şeyi bir peşəkar test çərçivəsində birləşdirəcəyik.

RU: Привет! Добро пожаловать в итоговый проект курса Playwright. В этом уроке объединим всё, что мы изучили, в один профессиональный тестовый фреймворк.

EN: Hi! Welcome to the capstone of the Playwright course. In this lesson we'll combine everything we've learned into one professional test framework.

## s02  (~0:11)
Screen: Bullet list: Bu dərsdə

**AZ:** Əvvəlcə məqsədi və qovluq strukturunu görəcəyik, sonra nəyi əvvəl test edəcəyimizə qərar verəcəyik. Ardınca daşıyıcı faylları qurub kiçik, işlək bir yekun layihəni işlədəcəyik.

Say: Əvvəlcə məqsədi və qovluq strukturunu görəcəyik, sonra nəyi əvvəl test edəcəyimizə qərar verəcəyik. Ardınca daşıyıcı faylları qurub, kiçik, işlək bir yekun layihəni işlədəcəyik.

RU: Сначала посмотрим на цель и структуру папок, потом решим, что тестировать в первую очередь. Затем соберём несущие файлы и запустим небольшой рабочий итоговый проект.

EN: First we'll look at the goal and the folder structure, then decide what to test first. After that we'll build the core files and run a small, working capstone.

## s03  (~0:25)
Screen: Bullet list: Yekun layihədə nə var

**AZ:** Məqsəd TestMarket Lab üçün tam test çərçivəsi qurmaqdır. Nəticə sadəcə keçən testlər deyil: bu, avtomatlaşdırmanı peşəkar səviyyədə dizayn edib saxlaya bildiyinin sübutudur.

Say: Məqsəd Test Market Ləb üçün tam test çərçivəsi qurmaqdır. Nəticə sadəcə keçən testlər deyil: bu, avtomatlaşdırmanı peşəkar səviyyədə dizayn edib saxlaya bildiyinin sübutudur.

RU: Цель — построить полный тестовый фреймворк для TestMarket Lab. Результат — не просто проходящие тесты, а доказательство того, что ты умеешь проектировать и поддерживать автоматизацию на профессиональном уровне.

EN: The goal is a complete test framework for TestMarket Lab. The result isn't just passing tests: it proves you can design and maintain automation at a professional level.

## s04  (~0:39)
Screen: Code: struktur.txt (held)

**AZ:** Tövsiyə olunan struktur belədir. Hər qovluğun tək məsuliyyəti var: pages qovluğunda səhifə obyektləri, yəni locator-lar və hərəkətlər yaşayır.

Say: Tövsiyə olunan struktur belədir. Hər qovluğun tək məsuliyyəti var: peycəz qovluğunda səhifə obyektləri, yəni lokeytorlar və hərəkətlər yaşayır.

RU: Рекомендуемая структура выглядит так. У каждой папки одна ответственность: в pages живут page objects, то есть локаторы и действия.

EN: This is the recommended structure. Each folder has one job: pages holds the page objects, meaning locators and actions.

## s05  (~0:51)
Screen: Code: struktur.txt (held)

**AZ:** Fixtures quraşdırmanı və autentifikasiyanı daşıyır, utils isə API köməkçisini və test məlumatı fabriklərini. Testlər öz məlumatını qurmur, səhifə obyektləri isə iddia saxlamır.

Say: fiksçərz quraşdırmanı və autentifikasiyanı daşıyır, yutils isə ey pi ay köməkçisini və test məlumatı fabriklərini. Testlər öz məlumatını qurmur, səhifə obyektləri isə iddia saxlamır.

RU: Fixtures отвечают за подготовку и авторизацию, utils — за API-помощника и фабрики тестовых данных. Тесты не готовят свои данные, а page objects не содержат проверок.

EN: Fixtures carry setup and authentication, utils the API helper and test data factories. Tests don't build their own data, and page objects hold no assertions.

## s06  (~1:06)
Screen: Code: struktur.txt (held)

**AZ:** auth qovluğunda saxlanmış storageState faylları var. Onlarda sessiya kukiləri olur, ona görə bu qovluq gitignore-da olmalıdır. Bu ayrılıq uğursuzluqları diaqnostika etməyi asanlaşdırır.

Say: os qovluğunda saxlanmış storic steyt faylları var. Onlarda sessiya kukiləri olur, ona görə bu qovluq git iqnorda olmalıdır. Bu ayrılıq uğursuzluqları diaqnostika etməyi asanlaşdırır.

RU: В папке auth лежат сохранённые файлы storageState. В них сессионные куки, поэтому папка должна быть в gitignore. Такое разделение упрощает диагностику падений.

EN: The auth folder holds the saved storageState files. They contain session cookies, so this folder must be in gitignore. This separation makes failures easy to diagnose.

## s07  (~1:20)
Screen: Table: Nəyi əvvəl test etməli

**AZ:** Test yazmazdan əvvəl soruş: bu istehsalda qırılsa, təsiri nə olar? Qırılmış ödəniş fəlakətdir, qırılmış "haqqımızda" səhifəsi isə az təsirlidir. Ona görə əvvəlcə kritik axışları avtomatlaşdır.

Say: Test yazmazdan əvvəl soruş: bu istehsalda qırılsa, təsiri nə olar? Qırılmış ödəniş fəlakətdir, qırılmış haqqımızda səhifəsi isə az təsirlidir. Ona görə, əvvəlcə kritik axışları avtomatlaşdır.

RU: Прежде чем писать тесты, спроси: если это сломается в продакшене, каков ущерб? Сломанная оплата — катастрофа, сломанная страница «о нас» — мелочь. Поэтому сначала автоматизируй критические сценарии.

EN: Before writing tests, ask: if this breaks in production, what's the impact? A broken checkout is a disaster; a broken "about us" page is minor. So automate the critical flows first.

## s08  (~1:36)
Screen: Bullet list: Risk əsaslı bölgü

**AZ:** Testləri hər birinin ən yaxşı yoxladığı qata böl: UI kritik axışlar üçün, API məlumat və xəta halları üçün, auth isə hər rol üçün bir test. Cəmi qırx-əlli keyfiyyətli test kifayətdir.

Say: Testləri hər birinin ən yaxşı yoxladığı qata böl: yu ay kritik axışlar üçün, ey pi ay məlumat və xəta halları üçün, os isə hər rol üçün bir test. Cəmi qırx-əlli keyfiyyətli test kifayətdir.

RU: Распредели тесты по слою, который проверяет их лучше всего: UI — для критических сценариев, API — для данных и ошибок, auth — по одному тесту на роль. Всего сорока-пятидесяти качественных тестов достаточно.

EN: Split tests by the layer that checks them best: UI for critical flows, API for data and error cases, and one auth test per role. Forty to fifty quality tests in total is enough.

## s09  (~1:51)
Screen: Code: playwright.config.js (held)

**AZ:** İlk test yazmadan əvvəl daşıyıcı faylları qururuq. Konfiqurasiyada keçən moduldakı CI parametrləri və webServer var. Yeni hissə setup layihəsidir: o, .setup.js ilə bitən faylları işlədir.

Say: İlk test yazmadan əvvəl daşıyıcı faylları qururuq. Konfiqurasiyada keçən moduldakı si ay parametrləri və veb sörvər var. Yeni hissə setap layihəsidir: o, nöqtə setap nöqtə ceyes ilə bitən faylları işlədir.

RU: Прежде чем писать первый тест, собираем несущие файлы. В конфигурации есть CI-параметры из прошлого модуля и webServer. Новое — проект setup: он запускает файлы, оканчивающиеся на .setup.js.

EN: Before the first test, we build the core files. The config has the CI settings from the last module and webServer. The new part is the setup project: it runs files ending in .setup.js.

## s10  (~2:07)
Screen: Code: playwright.config.js (held)

**AZ:** Chromium və Firefox layihələri dependencies ilə setup-dan asılıdır. Deməli, əsas testlərdən əvvəl həmişə setup işləyir və girişi bir dəfə edir.

Say: Kromium və Fayərfoks layihələri dipendənsiz ilə setapdan asılıdır. Deməli, əsas testlərdən əvvəl həmişə setap işləyir, və girişi bir dəfə edir.

RU: Проекты chromium и firefox зависят от setup через dependencies. Значит, перед основными тестами всегда выполняется setup и делает вход один раз.

EN: The chromium and firefox projects depend on setup through dependencies. So setup always runs before the main tests and logs in once.

## s11  (~2:19)
Screen: Code: pages/BasePage.js (held)

**AZ:** Hər səhifə sinfi BasePage-i genişləndirir. Ortaq naviqasiya və flash mesajını gözləmək kimi köməkçilər burada bir dəfə yazılır.

Say: Hər səhifə sinfi beys peyci genişləndirir. Ortaq naviqasiya, və fleş mesajını gözləmək kimi köməkçilər burada bir dəfə yazılır.

RU: Каждый класс страницы расширяет BasePage. Общие помощники, например навигация и ожидание flash-сообщения, пишутся здесь один раз.

EN: Every page class extends BasePage. Shared helpers, like navigation and waiting for a flash message, are written here once.

## s12  (~2:29)
Screen: Code: fixtures/auth.fixture.js (held)

**AZ:** Auth fixture-i saxlanmış storageState faylı ilə yeni kontekst açır. Test customerPage və ya adminPage istəyir və artıq daxil olmuş səhifə alır. Testdən sonra kontekst bağlanır.

Say: os fiksçəri saxlanmış storic steyt faylı ilə yeni kontekst açır. Test kastəmər peyc və ya admin peyc istəyir, və artıq daxil olmuş səhifə alır. Testdən sonra kontekst bağlanır.

RU: Auth-фикстура открывает новый контекст с сохранённым файлом storageState. Тест запрашивает customerPage или adminPage и получает уже залогиненную страницу. После теста контекст закрывается.

EN: The auth fixture opens a new context with the saved storageState file. A test asks for customerPage or adminPage and gets a page that's already logged in. The context closes after the test.

## s13  (~2:43)
Screen: Table: Quruluş sırası

**AZ:** Çərçivəni bu sırayla qur. Hər addım əvvəlkinin üstündə dayanır və hər mərhələdə dəst işlək və yaşıl qalır. Smoke test etibarlı keçməyincə irəliləmə.

Say: Çərçivəni bu sırayla qur. Hər addım əvvəlkinin üstündə dayanır, və hər mərhələdə dəst işlək və yaşıl qalır. smouk test etibarlı keçməyincə irəliləmə.

RU: Строй фреймворк в таком порядке. Каждый шаг опирается на предыдущий, и на каждом этапе набор остаётся рабочим и зелёным. Не двигайся дальше, пока smoke-тест стабильно не проходит.

EN: Build the framework in this order. Each step builds on the last, and the suite stays working and green at every stage. Don't move on until the smoke test passes reliably.

## s14  (~2:55)
Screen: Terminal: outputs/tree.txt

**AZ:** Mən bu addımların kiçik bir versiyasını qurdum. Burada səhifə obyektləri, iki fixture, ApiHelper, setup faylı və üç test faylı var.

Say: Mən bu addımların kiçik bir versiyasını qurdum. Burada səhifə obyektləri, iki fiksçər, ey pi ay helpər, setap faylı, və üç test faylı var.

RU: Я собрал небольшую версию этих шагов. Здесь page objects, две фикстуры, ApiHelper, файл setup и три файла тестов.

EN: I built a small version of these steps. Here are the page objects, two fixtures, ApiHelper, the setup file and three test files.

## s15  (~3:06)
Screen: Code: tests/auth/auth.setup.js (held)

**AZ:** Saytda setup faylı təsvir olunur, mən onu belə yazdım: hər iki rol üçün forma ilə daxil olur və vəziyyəti auth qovluğuna saxlayır.

Say: Saytda setap faylı təsvir olunur, mən onu belə yazdım: hər iki rol üçün forma ilə daxil olur, və vəziyyəti os qovluğuna saxlayır.

RU: На сайте файл setup описан словами, я написал его так: для обеих ролей он входит через форму и сохраняет состояние в папку auth.

EN: The site describes the setup file; here's how I wrote it: for both roles it logs in through the form and saves the state into the auth folder.

## s16  (~3:17)
Screen: Code: pages/ProfilePage.js (held)

**AZ:** Birinci tapşırıq ProfilePage-dir. O, BasePage-i genişləndirir, üç locator müəyyən edir, updateName isə sahəni təmizləyir, doldurur və düyməni basır.

Say: Birinci tapşırıq proufayl peycdir. O, beys peyci genişləndirir, üç lokeytor müəyyən edir, apdeyt neym isə sahəni təmizləyir, doldurur, və düyməni basır.

RU: Первое задание — ProfilePage. Он расширяет BasePage, определяет три локатора, а updateName очищает поле, заполняет его и нажимает кнопку.

EN: Exercise one is ProfilePage. It extends BasePage, defines three locators, and updateName clears the field, fills it and clicks the button.

## s17  (~3:29)
Screen: Code: tests/shop/profile.spec.js (typed)

**AZ:** Test customerPage fixture-ini istəyir. Diqqət et: testdə giriş səhifəsinə getmək yoxdur, giriş artıq storageState-dədir.

Say: Test kastəmər peyc fiksçərini istəyir. Diqqət et: testdə giriş səhifəsinə getmək yoxdur, giriş artıq storic steytdədir.

RU: Тест запрашивает фикстуру customerPage. Обрати внимание: в тесте нет перехода на страницу входа — вход уже в storageState.

EN: The test asks for the customerPage fixture. Notice there's no trip to the login page; the login is already in storageState.

## s18  (~3:39)
Screen: Code: utils/ApiHelper.js (held)

**AZ:** İkinci tapşırıq ApiHelper-ə createOrder metodudur. Onunla üç API testi yazdım: sifariş yaradılır, GET siyahısında görünür, boş items isə 400 qaytarır.

Say: İkinci tapşırıq ey pi ay helpərə kriyeyt ordər metodudur. Onunla üç ey pi ay testi yazdım: sifariş yaradılır, get siyahısında görünür, boş aytəmz isə dörd yüz qaytarır.

RU: Второе задание — метод createOrder в ApiHelper. С ним я написал три API-теста: заказ создаётся, виден в списке GET, а пустой items возвращает 400.

EN: Exercise two is a createOrder method on ApiHelper. With it I wrote three API tests: an order is created, it shows up in the GET list, and empty items returns 400.

## s19  (~3:53)
Screen: Terminal: outputs/run.txt

**AZ:** İndi işlədək. Əvvəlcə setup layihəsi iki rol üçün girişi edir, sonra chromium testləri işləyir. Yeddi testin hamısı keçir. Firefox bu mühitdə quraşdırılmayıb, ona görə yalnız chromium-u seçdim.

Say: İndi işlədək. Əvvəlcə setap layihəsi iki rol üçün girişi edir, sonra Kromium testləri işləyir. Yeddi testin hamısı keçir. Fayərfoks bu mühitdə quraşdırılmayıb, ona görə yalnız Kromiumu seçdim.

RU: Запустим. Сначала проект setup выполняет вход для двух ролей, затем идут тесты chromium. Все семь тестов проходят. Firefox в этой среде не установлен, поэтому я выбрал только chromium.

EN: Let's run it. First the setup project logs in both roles, then the chromium tests run. All seven pass. Firefox isn't installed in this environment, so I picked chromium only.

## s20  (~4:08)
Screen: Terminal: outputs/auth.txt

**AZ:** Setup-dan sonra auth qovluğunda iki vəziyyət faylı var: müştəri və admin üçün.

Say: setapdan sonra os qovluğunda iki vəziyyət faylı var: müştəri və admin üçün.

RU: После setup в папке auth два файла состояния: для клиента и для админа.

EN: After setup, the auth folder holds two state files: one for the customer and one for the admin.

## s21  (~4:14)
Screen: Screenshot: images/profile.png

**AZ:** Profil testinin etdiyi budur: müştəri artıq daxil olub, ad yenilənir və uğur mesajı görünür. assertNameUpdated məhz bu flash mesajını gözləyir.

Say: Profil testinin etdiyi budur: müştəri artıq daxil olub, ad yenilənir, və uğur mesajı görünür. Son yoxlama məhz bu fleş mesajını gözləyir.

RU: Вот что делает тест профиля: клиент уже вошёл, имя обновляется, и появляется сообщение об успехе. assertNameUpdated ждёт именно это flash-сообщение.

EN: This is what the profile test does: the customer is already logged in, the name is updated and a success message appears. assertNameUpdated waits for exactly this flash message.

## s22  (~4:25)
Screen: Bullet list: Tamamlandı demək üçün

**AZ:** Layihəni bitmiş saymazdan əvvəl siyahını yoxla: struktur, əhatə, CI-a uyğun konfiqurasiya və işləyən pipeline. Trace-i açıb CI logunu oxuya bilməlisən.

Say: Layihəni bitmiş saymazdan əvvəl siyahını yoxla: struktur, əhatə, si ay-a uyğun konfiqurasiya, və işləyən payplayn. treysi açıb si ay logunu oxuya bilməlisən.

RU: Прежде чем считать проект готовым, пройди по списку: структура, покрытие, конфигурация под CI и работающий pipeline. Ты должен уметь открыть trace и прочитать CI-лог.

EN: Before calling the project done, go through the checklist: structure, coverage, CI-ready config and a working pipeline. You should be able to open a trace and read the CI log.

## s23  (~4:38)
Screen: Bullet list: Müsahibə məşqi

**AZ:** Bu, real portfolio layihəsidir. Bu üç sualı yüksək səslə cavablandırmağı məşq et və konkret rəqəmlər çək. Sonra repozitoriyanı açıq et və linki CV-yə və LinkedIn-ə əlavə et.

Say: Bu, real portfolio layihəsidir. Bu üç sualı yüksək səslə cavablandırmağı məşq et, və konkret rəqəmlər çək. Sonra repozitoriyanı açıq et, və linki si vi-yə və Linktinə əlavə et.

RU: Это настоящий проект для портфолио. Потренируйся отвечать на эти три вопроса вслух и называй конкретные цифры. Потом сделай репозиторий публичным и добавь ссылку в резюме и LinkedIn.

EN: This is a real portfolio project. Practice answering these three questions out loud with concrete numbers. Then make the repository public and add the link to your CV and LinkedIn.

## s24  (~4:52)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: hər qovluğa bir məsuliyyət, riskə görə prioritet, əvvəlcə daşıyıcı fayllar. Setup bir dəfə daxil olur, fixture-lər storageState-i yenidən istifadə edir, dəst isə hər addımda yaşıl qalır.

Say: Xülasə: hər qovluğa bir məsuliyyət, riskə görə prioritet, əvvəlcə daşıyıcı fayllar. setap bir dəfə daxil olur, fiksçərlər storic steyti yenidən istifadə edir, dəst isə hər addımda yaşıl qalır.

RU: Итог: у каждой папки одна ответственность, приоритет по риску, сначала несущие файлы. Setup входит один раз, фикстуры переиспользуют storageState, а набор зелёный на каждом шаге.

EN: Summary: one job per folder, prioritize by risk, core files first. Setup logs in once, fixtures reuse storageState, and the suite stays green at every step.

## s25  (~5:08)
Screen: Title card: Növbəti: Modul 14

**AZ:** Saytdakı tapşırıqları öz yekun layihəndə yerinə yetir. Bonus modulda verilənlər bazasını oxuyaraq sifarişin həqiqətən saxlandığını sübut edəcəyik. Görüşənədək!

Say: Saytdakı tapşırıqları öz yekun layihəndə yerinə yetir. Bonus modulda, verilənlər bazasını oxuyaraq, sifarişin həqiqətən saxlandığını sübut edəcəyik. Görüşənədək!

RU: Выполни задания с сайта в своём итоговом проекте. В бонусном модуле докажем, что заказ действительно сохранён, читая базу данных. До встречи!

EN: Do the exercises from the site in your own capstone. In the bonus module we'll prove an order was really saved by reading the database. See you!
