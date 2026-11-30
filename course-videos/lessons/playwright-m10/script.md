# Playwright Kursu, Modul 10: Autentifikasiya və Storage State

Lesson page: https://rufatmalikov.com/az/course/module-10/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 6:13 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 10: Autentifikasiya

**AZ:** Salam! Playwright kursunun onuncu moduluna xoş gəldin. Bu dərsdə real test paketindəki ən böyük darboğazı həll edəcəyik: hər testdən əvvəl login etməyi.

Say: Salam! Pleyrayt kursunun onuncu moduluna xoş gəldin. Bu dərsdə real test paketindəki ən böyük darboğazı həll edəcəyik: hər testdən əvvəl login etməyi.

RU: Привет! Добро пожаловать в десятый модуль курса Playwright. В этом уроке решим главное узкое место реального набора тестов: логин перед каждым тестом.

EN: Hi! Welcome to the tenth module of the Playwright course. In this lesson we'll fix the biggest bottleneck of a real test suite: logging in before every test.

## s02  (~0:12)
Screen: Bullet list: Bu dərsdə

**AZ:** Bir dəfə login edəcəyik, həmin vəziyyəti bütün paket boyu təkrar istifadə edəcəyik və hansı üsulun hansı vəziyyətə uyğun gəldiyini dəqiq görəcəyik.

Say: Bir dəfə login edəcəyik, həmin vəziyyəti bütün paket boyu təkrar istifadə edəcəyik, və hansı üsulun hansı vəziyyətə uyğun gəldiyini dəqiq görəcəyik.

RU: Залогинимся один раз, будем переиспользовать это состояние во всём наборе и точно разберёмся, какой способ какой ситуации подходит.

EN: We'll log in once, reuse that state across the whole suite, and see exactly which approach fits which situation.

## s03  (~0:24)
Screen: Bullet list: İki problem

**AZ:** UI login bir-üç saniyə çəkir. Bunu iki yüz testə vursan, əlavə yük on dəqiqəni keçir. Üstəlik hər login addımı ayrıca uğursuz ola bilər. Playwright iki yol verir: storageState və autentifikasiya fixture-u.

Say: yu ay login bir-üç saniyə çəkir. Bunu iki yüz testə vursan, əlavə yük on dəqiqəni keçir. Üstəlik, hər login addımı ayrıca uğursuz ola bilər. Pleyrayt iki yol verir: storic steyt, və autentifikasiya fiksçəru.

RU: UI-логин занимает одну-три секунды. Умножь на двести тестов — накладные расходы больше десяти минут. К тому же каждый шаг логина может упасть отдельно. Playwright даёт два пути: storageState и фикстуру авторизации.

EN: A UI login takes one to three seconds. Multiply by two hundred tests and the overhead passes ten minutes. And every login step can fail on its own. Playwright offers two ways out: storageState and an auth fixture.

## s04  (~0:40)
Screen: Code: snippets/storage-state.ts (typed)

**AZ:** Login olanda server kimlik sübutu göndərir: sessiya kukisi, token və ya ikisi birlikdə. storageState bu sübutu cookies və origins açarları olan bir JSON faylına yazır. Diqqət et: bu, page-in yox, kontekstin metodudur.

Say: Login olanda server kimlik sübutu göndərir: sessiya kukisi, touken, və ya ikisi birlikdə. storic steyt bu sübutu, kukiz və orijinz açarları olan bir Ceysən faylına yazır. Diqqət et: bu, peycin yox, kontekstin metodudur.

RU: При логине сервер присылает доказательство личности: сессионную куку, токен или и то и другое. storageState записывает это в JSON-файл с ключами cookies и origins. Обрати внимание: это метод контекста, а не page.

EN: When you log in, the server sends proof of identity: a session cookie, a token, or both. storageState writes that proof to a JSON file with cookies and origins keys. Note: it's a method of the context, not of page.

## s05  (~0:58)
Screen: Code: snippets/storage-state.ts (held)

**AZ:** Yükləmək üçün yeni kontekst yaradanda faylı göstəririk. Səhifə açılmazdan əvvəl Playwright kukiləri və localStorage-i fayldan doldurur, tətbiq artıq daxil olmuş brauzer görür.

Say: Yükləmək üçün, yeni kontekst yaradanda faylı göstəririk. Səhifə açılmazdan əvvəl, Pleyrayt kukiləri və lokal storici fayldan doldurur. Tətbiq artıq daxil olmuş brauzer görür.

RU: Чтобы загрузить, указываем файл при создании нового контекста. До загрузки страницы Playwright заполняет куки и localStorage из файла, и приложение видит уже залогиненный браузер.

EN: To load it, we point to the file when creating a new context. Before any page loads, Playwright fills cookies and localStorage from the file, so the app sees an already logged-in browser.

## s06  (~1:12)
Screen: Code: playwright.config.ts (held)

**AZ:** Ən təmiz yol setup layihəsidir. setup layihəsi auth.setup faylını işlədir, chromium layihəsi isə dependencies ilə onu gözləyir və saxlanmış faylı storageState kimi yükləyir.

Say: Ən təmiz yol setap layihəsidir. setap layihəsi os setap faylını işlədir, kromium layihəsi isə dipendənsiz ilə onu gözləyir, və saxlanmış faylı storic steyt kimi yükləyir.

RU: Самый чистый путь — setup-проект. Проект setup запускает файл auth.setup, а проект chromium ждёт его через dependencies и загружает сохранённый файл как storageState.

EN: The cleanest way is a setup project. The setup project runs the auth.setup file, and the chromium project waits for it through dependencies and loads the saved file as storageState.

## s07  (~1:25)
Screen: Code: tests/setup/auth.setup.ts (typed)

**AZ:** Setup testi UI ilə bir dəfə login edir, uğur mesajını gözləyir və sessiyanı auth qovluğundakı customer.json faylına yazır.

Say: setap testi yu ay ilə bir dəfə login edir, uğur mesajını gözləyir, və sessiyanı auth qovluğundakı kastəmər ceysən faylına yazır.

RU: Setup-тест один раз логинится через UI, ждёт сообщение об успехе и записывает сессию в файл customer.json в папке auth.

EN: The setup test logs in once through the UI, waits for the success message and writes the session to customer.json in the auth folder.

## s08  (~1:36)
Screen: Code: tests/profile.spec.ts (typed)

**AZ:** Bu test isə heç bir login kodu olmadan başlayır və profil linkinin görünməsini yoxlayır. chromium layihəsi saxlanmış vəziyyəti artıq yükləyib.

Say: Bu test isə heç bir login kodu olmadan başlayır, və profil linkinin görünməsini yoxlayır. kromium layihəsi saxlanmış vəziyyəti artıq yükləyib.

RU: А этот тест начинается без всякого кода логина и проверяет, что видна ссылка на профиль. Проект chromium уже загрузил сохранённое состояние.

EN: This test starts without any login code and checks that the profile link is visible. The chromium project has already loaded the saved state.

## s09  (~1:47)
Screen: Terminal: outputs/onerole.txt

**AZ:** Əvvəlcə setup layihəsi işləyir, sonra iki chromium testi. Login bütün işlətmə üçün yalnız bir dəfə oldu.

Say: Əvvəlcə setap layihəsi işləyir, sonra iki kromium testi. Login bütün işlətmə üçün yalnız bir dəfə oldu.

RU: Сначала выполняется проект setup, потом два теста chromium. Логин случился всего один раз на весь прогон.

EN: The setup project runs first, then the two chromium tests. Login happened only once for the whole run.

## s10  (~1:56)
Screen: Terminal: outputs/authjson.txt

**AZ:** Saxlanmış fayla baxaq. İçində TestMarket Lab-ın connect.sid sessiya kukisi var və httpOnly true-dur.

Say: Saxlanmış fayla baxaq. İçində Test Market Ləbın kənekt sid sessiya kukisi var, və eyç-ti-ti-pi ounli doğrudur.

RU: Посмотрим на сохранённый файл. В нём есть сессионная кука connect.sid от TestMarket Lab, и httpOnly равно true.

EN: Let's look at the saved file. It holds TestMarket Lab's connect.sid session cookie, with httpOnly set to true.

## s11  (~2:05)
Screen: Bullet list: storageState HttpOnly kukini tutur

**AZ:** Yayılmış mif deyir ki, storageState HttpOnly kukini tuta bilmir. Bu yanlışdır: o, document.cookie-ni yox, brauzerin kuki anbarını oxuyur. Əsl incəlik köhnəlmədir: server sessiyası bitəndə fayl heç nəyə yaramır, ona görə onu hər işlətmədə təzədən yarat.

Say: Yayılmış mif deyir ki, storic steyt eyç-ti-ti-pi ounli kukini tuta bilmir. Bu yanlışdır: o, dokyument kukini yox, brauzerin kuki anbarını oxuyur. Əsl incəlik köhnəlmədir: server sessiyası bitəndə fayl heç nəyə yaramır. Ona görə onu hər işlətmədə təzədən yarat.

RU: Распространённый миф: storageState не умеет сохранять HttpOnly-куки. Это неправда: он читает не document.cookie, а хранилище кук браузера. Настоящая тонкость — устаревание: когда серверная сессия заканчивается, файл бесполезен, поэтому создавай его заново при каждом прогоне.

EN: A common myth says storageState can't capture HttpOnly cookies. That's wrong: it reads the browser's cookie store, not document.cookie. The real catch is staleness: once the server session ends the file is useless, so regenerate it on every run.

## s12  (~2:25)
Screen: Code: fixtures/auth.fixture.ts (held)

**AZ:** İkinci yol autentifikasiya fixture-udur. Saxlanmış fayl yoxdur: fixture təzə kontekst açır, login edir və artıq daxil olmuş səhifəni testə verir. Hər rol sadəcə ayrıca bir fixture-dur.

Say: İkinci yol autentifikasiya fiksçərudur. Saxlanmış fayl yoxdur: fiksçər təzə kontekst açır, login edir, və artıq daxil olmuş səhifəni testə verir. Hər rol sadəcə ayrıca bir fiksçərdur.

RU: Второй путь — фикстура авторизации. Сохранённого файла нет: фикстура открывает новый контекст, логинится и отдаёт тесту уже залогиненную страницу. Каждая роль — просто отдельная фикстура.

EN: The second way is an auth fixture. There's no saved file: the fixture opens a fresh context, logs in and hands the test an already logged-in page. Each role is just another fixture.

## s13  (~2:40)
Screen: Code: tests/fixture-roles.spec.ts (held)

**AZ:** Testlər sadəcə lazım olan rolu istəyir. Admin admin panelinə çatır. Müştəri isə /admin-ə gedəndə flash xətası ilə ana səhifəyə yönləndirilir.

Say: Testlər sadəcə lazım olan rolu istəyir. Admin, admin panelinə çatır. Müştəri isə slaş admin-ə gedəndə, fleş xətası ilə ana səhifəyə yönləndirilir.

RU: Тесты просто просят нужную роль. Админ попадает в админ-панель, а клиента при переходе на /admin перенаправляет на главную с флеш-ошибкой.

EN: The tests just ask for the role they need. The admin reaches the admin panel, while a customer going to /admin is redirected home with a flash error.

## s14  (~2:52)
Screen: Terminal: outputs/fixture.txt

**AZ:** Beş testin hamısı keçir: əvvəlcə iki setup testi, sonra üç fixture testi. Fixture testlərinin hər biri öz təzə kontekstində ayrıca login edir.

Say: Beş testin hamısı keçir: əvvəlcə iki setap testi, sonra üç fiksçər testi. fiksçər testlərinin hər biri, öz təzə kontekstində ayrıca login edir.

RU: Все пять тестов проходят: сначала два setup-теста, потом три теста с фикстурами. Каждый из них логинится отдельно в своём свежем контексте.

EN: All five tests pass: two setup tests first, then three fixture tests. Each fixture test logs in separately in its own fresh context.

## s15  (~3:04)
Screen: Code: fixtures/worker-auth.fixture.ts (held)

**AZ:** Eyni rolu çoxlu test istəyirsə, login-i test başına yox, worker başına bir dəfə et. customerContext worker-scoped-dur, customerPage isə hər test üçün həmin kontekstdə təzə səhifə açır.

Say: Eyni rolu çoxlu test istəyirsə, login-i test başına yox, vörkər başına bir dəfə et. kastəmər kontekst vörkər skoupludur, kastəmər peyc isə hər test üçün həmin kontekstdə təzə səhifə açır.

RU: Если одну роль просят много тестов, логинься не на каждый тест, а один раз на воркер. customerContext имеет scope воркера, а customerPage для каждого теста открывает в нём новую страницу.

EN: If many tests need the same role, log in once per worker instead of once per test. customerContext is worker-scoped, and customerPage opens a fresh page in that context for each test.

## s16  (~3:19)
Screen: Code: rollar/tests/setup/auth.setup.ts (held)

**AZ:** Setup layihəsi ilə hər rol üçün bir setup testi yazırıq. Admin testi eyni addımları edir, amma vəziyyəti admin.json faylına yazır.

Say: setap layihəsi ilə, hər rol üçün bir setap testi yazırıq. Admin testi eyni addımları edir, amma vəziyyəti admin ceysən faylına yazır.

RU: С setup-проектом пишем по одному setup-тесту на роль. Тест админа делает те же шаги, но сохраняет состояние в admin.json.

EN: With a setup project we write one setup test per role. The admin test does the same steps but saves the state to admin.json.

## s17  (~3:29)
Screen: Code: rollar/playwright.config.ts (held)

**AZ:** Konfiqurasiyada hər rolun öz layihəsi və öz faylı var, ikisi də setup-dan asılıdır. testMatch və testIgnore ilə admin qovluğundakı testləri admin layihəsinə, qalanını müştəri layihəsinə veririk.

Say: Konfiqurasiyada hər rolun öz layihəsi və öz faylı var, ikisi də setapdan asılıdır. test meç və test iqnor ilə, admin qovluğundakı testləri admin layihəsinə, qalanını müştəri layihəsinə veririk.

RU: В конфигурации у каждой роли свой проект и свой файл, оба зависят от setup. Через testMatch и testIgnore отдаём тесты из папки admin проекту админа, а остальные — проекту клиента.

EN: In the config each role has its own project and file, and both depend on setup. With testMatch and testIgnore we send the tests in the admin folder to the admin project and the rest to the customer project.

## s18  (~3:45)
Screen: Terminal: outputs/multi.txt

**AZ:** Yalnız admin layihəsini işlətsək belə, Playwright əvvəlcə setup-ı işlədir. setup uğursuz olsaydı, asılı layihələr ötürülərdi və çatışmayan fayldan yanıldıcı xətalar görməzdik.

Say: Yalnız admin layihəsini işlətsək belə, Pleyrayt əvvəlcə setapı işlədir. setap uğursuz olsaydı, asılı layihələr ötürülərdi, və çatışmayan fayldan yanıldıcı xətalar görməzdik.

RU: Даже если запустить только проект админа, Playwright сначала выполняет setup. Если бы setup упал, зависимые проекты были бы пропущены, и мы не увидели бы путаных ошибок из-за отсутствующего файла.

EN: Even when we run only the admin project, Playwright runs setup first. Had setup failed, the dependent projects would be skipped, so no misleading errors from a missing file.

## s19  (~3:59)
Screen: Screenshot: images/report.png

**AZ:** Setup testləri HTML reporter-da da ayrıca görünür. Uğursuz olsa, onun trace-inə və skrinşotlarına baxa bilərsən.

Say: setap testləri eyç-ti-em-el riportərdə də ayrıca görünür. Uğursuz olsa, onun treysinə və skrinşotlarına baxa bilərsən.

RU: Setup-тесты отдельно видны и в HTML-отчёте. Если что-то упадёт, можно посмотреть их trace и скриншоты.

EN: The setup tests also show up separately in the HTML reporter. If one fails, you can look at its trace and screenshots.

## s20  (~4:08)
Screen: Table: Hansını seçmək?

**AZ:** Hər iki üsul TestMarket Lab üçün işləyir. Böyük CI paketində storageState və setup layihəsi adətən qalib gəlir, çünki bütün işlətmə üçün bir login olur. Rol dəyişdirmə və lokal iş üçün fixture daha rahatdır.

Say: Hər iki üsul Test Market Ləb üçün işləyir. Böyük si ay paketində storic steyt və setap layihəsi adətən qalib gəlir, çünki bütün işlətmə üçün bir login olur. Rol dəyişdirmə və lokal iş üçün fiksçər daha rahatdır.

RU: Для TestMarket Lab работают оба способа. В большом CI-наборе обычно выигрывают storageState и setup-проект: один логин на весь прогон. Для смены ролей и локальной работы удобнее фикстура.

EN: Both approaches work for TestMarket Lab. In a big CI suite storageState plus a setup project usually wins: one login for the whole run. For role switching and local work a fixture is handier.

## s21  (~4:25)
Screen: Terminal: outputs/apilogin.txt

**AZ:** Bəs API ilə login? login.json-dakı email və parolu göndəririk. TestMarket Lab-ın JSON login API-si yalnız istifadəçi məlumatını qaytarır, token yoxdur və daxil olmuş sessiya da yaratmır. Ona görə bu endpoint auth qura bilmir.

Say: Bəs ey pi ay ilə login? login ceysən-dakı email və parolu göndəririk. Test Market Ləbın Ceysən login ey pi ay-si yalnız istifadəçi məlumatını qaytarır, touken yoxdur, və daxil olmuş sessiya da yaratmır. Ona görə bu endpoint auth qura bilmir.

RU: А логин через API? Отправляем email и пароль из login.json. JSON-API логина TestMarket Lab возвращает только данные пользователя, токена нет, и залогиненную сессию он не создаёт. Поэтому этот эндпоинт не может подготовить авторизацию.

EN: What about logging in through the API? We send the email and password from login.json. TestMarket Lab's JSON login API returns only user data: no token, and it doesn't create a logged-in session. So this endpoint can't set up auth.

## s21b  (~4:44)
Screen: Code: tests/setup/api-login.setup.ts (held)

**AZ:** Amma login səhifəsinin göndərdiyi forma endpoint-i də sadə HTTP-dir və connect.sid sessiya kukisini təyin edir. Onu request ilə çağırırıq. Kuki request kontekstinin kuki qabında qalır, storageState isə onu fayla yazır.

Say: Amma login səhifəsinin göndərdiyi forma endpoint-i də, sadə eyç ti ti pi-dir, və kənekt sid sessiya kukisini təyin edir. Onu rikvest ilə çağırırıq. Kuki rikvest kontekstinin kuki qabında qalır, storic steyt isə onu fayla yazır.

RU: Но эндпоинт формы, на который отправляет страница логина, — тоже обычный HTTP, и он ставит сессионную куку connect.sid. Вызываем его через request. Кука остаётся в хранилище кук контекста request, а storageState записывает её в файл.

EN: But the form endpoint that the login page submits to is plain HTTP too, and it sets the connect.sid session cookie. We call it with request. The cookie stays in the request context's cookie jar, and storageState writes it to the file.

## s21c  (~5:02)
Screen: Terminal: outputs/apisetup.txt

**AZ:** Setup testi brauzer açmadan keçir, profil və admin testləri isə həmin fayldan daxil olmuş halda başlayır.

Say: setap testi brauzer açmadan keçir, profil və admin testləri isə həmin fayldan daxil olmuş halda başlayır.

RU: Setup-тест проходит без открытия браузера, а тесты профиля и админки стартуют уже залогиненными из этого файла.

EN: The setup test passes without opening a browser, and the profile and admin tests start logged in from that file.

## s22  (~5:11)
Screen: Bullet list: API girişi nə vaxt?

**AZ:** API girişi yalnız endpoint saxlaya biləcəyin bir token qaytaranda və ya kuki təyin edəndə kömək edir. SSO, OAuth və çoxfaktorlu axınlarda, eləcə də çağıra biləcəyin login endpoint-i olmayanda UI login-də qal.

Say: ey pi ay girişi, yalnız endpoint saxlaya biləcəyin bir touken qaytaranda, və ya kuki təyin edəndə kömək edir. es-es-ou, ou-os və çoxfaktorlu axınlarda, eləcə də çağıra biləcəyin login endpoint-i olmayanda, yu ay login-də qal.

RU: Логин через API помогает, только если эндпоинт возвращает токен, который можно сохранить, или ставит куку. В SSO, OAuth и многофакторных сценариях, а также когда нет эндпоинта логина, который можно вызвать, оставайся на UI-логине.

EN: API login only helps when the endpoint returns a token you can save or sets a cookie. For SSO, OAuth and multi-factor flows, and when there is no login endpoint you can call, stick with UI login.

## s23  (~5:29)
Screen: Code: .gitignore (typed)

**AZ:** Saxlanmış auth faylı canlı sessiyadır, parol qədər dəyərlidir. auth qovluğunu gitignore-a əlavə et, kimlik məlumatlarını .env və CI sirlərində saxla, faylı isə hər işlətmədə təzədən yarat.

Say: Saxlanmış auth faylı canlı sessiyadır, parol qədər dəyərlidir. Auth qovluğunu git iqnora əlavə et, kimlik məlumatlarını dot env və si ay sirlərində saxla, faylı isə hər işlətmədə təzədən yarat.

RU: Сохранённый файл авторизации — это живая сессия, ценная как пароль. Добавь папку auth в .gitignore, храни учётные данные в .env и секретах CI, а файл создавай заново при каждом прогоне.

EN: A saved auth file is a live session, as valuable as a password. Add the auth folder to .gitignore, keep credentials in .env and CI secrets, and regenerate the file on every run.

## s24  (~5:44)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: bir dəfə login et, hər yerdə istifadə et. storageState HttpOnly kukini də tutur, setup layihəsi isə onu hər işlətmədə təzələyir. Canlı kontekst və rollar üçün fixture. auth qovluğunu commit etmə.

Say: Xülasə: bir dəfə login et, hər yerdə istifadə et. storic steyt eyç-ti-ti-pi ounli kukini də tutur, setap layihəsi isə onu hər işlətmədə təzələyir. Canlı kontekst və rollar üçün fiksçər. Auth qovluğunu kommit etmə.

RU: Итог: логинься один раз, используй везде. storageState сохраняет и HttpOnly-куки, а setup-проект обновляет его при каждом прогоне. Для живого контекста и ролей — фикстура. Папку auth не коммить.

EN: Summary: log in once, use it everywhere. storageState captures HttpOnly cookies too, and a setup project refreshes it every run. A fixture for a live context and roles. Never commit the auth folder.

## s25  (~6:01)
Screen: Title card: Növbəti: Modul 11

**AZ:** Saytdakı tapşırıqları və öz-özünü yoxlama suallarını həll et. Növbəti modulda vizual, mobil və əlçatımlılıq testlərinə keçəcəyik. Görüşənədək!

Say: Saytdakı tapşırıqları və öz-özünü yoxlama suallarını həll et. Növbəti modulda vizual, mobil və əlçatımlılıq testlərinə keçəcəyik. Görüşənədək!

RU: Выполни задания и вопросы для самопроверки на сайте. В следующем модуле перейдём к визуальным, мобильным тестам и тестам доступности. До встречи!

EN: Do the exercises and self-check questions on the site. In the next module we'll move on to visual, mobile and accessibility tests. See you!
