# Python for SDETs, Modul 11: Capstone — tam API + UI dəsti

Lesson page: https://rufatmalikov.com/az/python-sdet/module-11/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 5:12 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 11: Capstone

**AZ:** Salam! Python for SDETs kursunun on birinci moduluna xoş gəldin. Bu, hər şeyin bir araya gəldiyi yerdir: capstone layihəsi.

Say: Salam! Paytan for Es-Di-İ-Tiz kursunun on birinci moduluna xoş gəldin. Bu, hər şeyin bir araya gəldiyi yerdir: kəpstoun layihəsi.

RU: Привет! Добро пожаловать в одиннадцатый модуль курса Python for SDETs. Здесь всё сходится вместе: проект capstone.

EN: Hi! Welcome to Module 11 of Python for SDETs. This is where everything comes together: the capstone project.

## s02  (~0:10)
Screen: Bullet list: Missiya

**AZ:** TestMarket Lab-a qarşı sıfırdan onuncu modula qədər hər şeyi işlədən kiçik, amma tam bir dəst yığırıq: API uğurlu yol və neqativ testləri, UI axını, data-driven hallar, hesabat və CI.

Say: Test Market Ləb-a qarşı, sıfırdan onuncu modula qədər hər şeyi işlədən kiçik, amma tam bir dəst yığırıq: ey pi ay uğurlu yol və neqativ testləri, yu ay axını, deyta drivn hallar, hesabat və si ay.

RU: Против TestMarket Lab соберём маленький, но полный набор, который использует всё из модулей 0–10: позитивные и негативные API-тесты, UI-сценарий, data-driven случаи, отчёт и CI.

EN: Against TestMarket Lab we'll build a small but complete suite that uses everything from Modules 0 to 10: API happy-path and negative tests, a UI flow, data-driven cases, a report and CI.

## s03  (~0:26)
Screen: Bullet list: Peşəkar dəst nədir?

**AZ:** Peşəkar dəst bir ağıllı test deyil. O, qatlar boyunca əhatədir, üstəlik struktur və avtomatlaşdırma. Bunu müsahibəçiyə göstərəcəyin layihə kimi qəbul et.

Say: Peşəkar dəst bir ağıllı test deyil. O, qatlar boyunca əhatədir, üstəlik struktur və avtomatlaşdırma. Bunu müsahibəçiyə göstərəcəyin layihə kimi qəbul et.

RU: Профессиональный набор — это не один умный тест. Это покрытие по слоям, плюс структура и автоматизация. Относись к нему как к проекту, который покажешь на собеседовании.

EN: A professional suite isn't one clever test. It's coverage across layers, plus structure and automation. Treat it as the project you'd show an interviewer.

## s04  (~0:38)
Screen: Code: structure.txt (held)

**AZ:** Qurduğumuz hər şey bir düzülüşdə. Kökdə CI workflow-u, pytest.ini və requirements.txt var, pages qovluğunda isə page object yaşayır.

Say: Qurduğumuz hər şey bir düzülüşdə. Kökdə si ay vörkflouu, Paytest nöqtə ini və rikvayrmənts tekst var, peycəz qovluğunda isə peyc obcekt yaşayır.

RU: Всё, что мы построили, в одной структуре. В корне — CI-workflow, pytest.ini и requirements.txt, а в папке pages живёт page object.

EN: Everything we've built, in one layout. At the root are the CI workflow, pytest.ini and requirements.txt, and the page object lives in pages.

## s05  (~0:50)
Screen: Code: structure.txt (held)

**AZ:** tests içində bölüşülən conftest.py, verilənlər üçün data qovluğu və sahəyə görə api ilə ui qovluqları var. Reviewer bu ağacı oxuyub dəstin nə etdiyini başa düşə bilər.

Say: tests içində bölüşülən konftest faylı, verilənlər üçün deyta qovluğu, və sahəyə görə ey pi ay ilə yu ay qovluqları var. rivyuer bu ağacı oxuyub dəstin nə etdiyini başa düşə bilər.

RU: Внутри tests — общий conftest.py, папка data для данных и папки api и ui по областям. Ревьюер может прочитать это дерево и понять, что делает набор.

EN: Inside tests are the shared conftest.py, a data folder for test data, and api and ui folders by area. A reviewer can read this tree and know what the suite does.

## s06  (~1:04)
Screen: Code: tests/conftest.py (held)

**AZ:** Hər testin söykəndiyi fixture-lər Modul 2 və 5-dən gəlir: bütün sessiya üçün bir base_url, hər test üçün requests sessiyası verən api və bazanı yenidən səpən reset_db.

Say: Hər testin söykəndiyi fiksçərlər ikinci və beşinci modullardan gəlir: bütün sessiya üçün bir beyz yu ar el, hər test üçün rikvests sessiyası verən ey pi ay, və bazanı yenidən səpən riset di bi.

RU: Фикстуры, на которые опирается каждый тест, пришли из модулей 2 и 5: один base_url на всю сессию, api с сессией requests на каждый тест и reset_db, который заново заполняет базу.

EN: The fixtures every test leans on come from Modules 2 and 5: one base_url for the whole session, api with a requests session per test, and reset_db, which re-seeds the database.

## s07  (~1:20)
Screen: Code: tests/api/test_orders.py (held)

**AZ:** Uğurlu yol: API vasitəsilə sifariş veririk və hesablanmış total-ı yoxlayırıq. Status 201 olmalıdır, total isə pytest.approx ilə iki dəfə 29.99.

Say: Uğurlu yol: ey pi ay vasitəsilə sifariş veririk, və hesablanmış toutlı yoxlayırıq. Status iki yüz bir olmalıdır, toutl isə Paytest əproks ilə, iki dəfə iyirmi doqquz doxsan doqquz.

RU: Позитивный путь: оформляем заказ через API и проверяем вычисленный total. Статус должен быть 201, а total через pytest.approx — дважды 29.99.

EN: Happy path: we place an order through the API and check the computed total. The status must be 201, and the total, with pytest.approx, twice 29.99.

## s08  (~1:34)
Screen: Code: tests/api/test_negative.py (typed)

**AZ:** Neqativ test isə səhv parolla login edir və 401 gözləyir. Yalnız uğuru sübut edən dəst əsl baqların yaşadığı yeri qaçırır.

Say: Neqativ test isə səhv parolla loqin edir, və dörd yüz bir gözləyir. Yalnız uğuru sübut edən dəst, əsl baqların yaşadığı yeri qaçırır.

RU: А негативный тест логинится с неверным паролем и ждёт 401. Набор, который доказывает только успех, упускает место, где живут настоящие баги.

EN: The negative test logs in with a wrong password and expects 401. A suite that only proves success misses where the real bugs live.

## s09  (~1:45)
Screen: Terminal: outputs/api.txt

**AZ:** pytest -m api yalnız API qatını işlədir: səkkiz test, hamısı keçir. UI testi kənarda qalır.

Say: Paytest tire em ey pi ay, yalnız ey pi ay qatını işlədir: səkkiz test, hamısı keçir. yu ay testi kənarda qalır.

RU: pytest -m api запускает только слой API: восемь тестов, все проходят. UI-тест отсеивается.

EN: pytest -m api runs just the API layer: eight tests, all passing. The UI test is left out.

## s10  (~1:54)
Screen: Screenshot: images/login.png

**AZ:** UI tərəfdə TestMarket Lab-ın login səhifəsini Modul 7-dəki page object ilə idarə edirik.

Say: yu ay tərəfdə, Test Market Ləb-ın loqin səhifəsini, yeddinci moduldakı peyc obcekt ilə idarə edirik.

RU: На стороне UI управляем страницей логина TestMarket Lab через page object из модуля 7.

EN: On the UI side we drive TestMarket Lab's login page through the page object from Module 7.

## s11  (~2:02)
Screen: Code: pages/login_page.py (held)

**AZ:** LoginPage seçiciləri bir yerdə saxlayır: Email və Password sahələri label-ə görə, düymə isə test id ilə tapılır. goto səhifəni açır, login isə formu doldurub göndərir.

Say: loqin peyc seçiciləri bir yerdə saxlayır: imeyl və Pasvörd sahələri leyblə görə, düymə isə test ay-di ilə tapılır. qou tu səhifəni açır, loqin isə formu doldurub göndərir.

RU: LoginPage держит селекторы в одном месте: поля Email и Password ищутся по label, кнопка — по test id. goto открывает страницу, а login заполняет и отправляет форму.

EN: LoginPage keeps the selectors in one place: the Email and Password fields by label, the button by test id. goto opens the page, and login fills and submits the form.

## s12  (~2:16)
Screen: Code: tests/ui/test_login.py (typed)

**AZ:** Test isə ssenari kimi oxunur: login səhifəsinə get, daxil ol, sonra Logout linkinin göründüyünü yoxla.

Say: Test isə ssenari kimi oxunur: loqin səhifəsinə get, daxil ol, sonra loq aut linkinin göründüyünü yoxla.

RU: А тест читается как сценарий: открыть страницу логина, войти, затем проверить, что видна ссылка Logout.

EN: The test reads like a scenario: go to the login page, log in, then check that the Logout link is visible.

## s13  (~2:25)
Screen: Screenshot: images/logged-in.png

**AZ:** Daxil olandan sonra menyuda Logout linki görünür. Testin yoxladığı məhz budur.

Say: Daxil olandan sonra, menyuda loq aut linki görünür. Testin yoxladığı məhz budur.

RU: После входа в меню появляется ссылка Logout. Именно это и проверяет тест.

EN: After logging in, the Logout link appears in the menu. That's exactly what the test checks.

## s14  (~2:31)
Screen: Terminal: outputs/ui.txt

**AZ:** pytest -m ui yalnız brauzer testini işlədir və o da keçir. Page object seçiciləri gizlədir, test isə "daxil ol, sonra daxil olmuşam" kimi oxunur.

Say: Paytest tire em yu ay, yalnız brauzer testini işlədir, və o da keçir. peyc obcekt seçiciləri gizlədir, test isə, daxil ol, sonra daxil olmuşam, kimi oxunur.

RU: pytest -m ui запускает только браузерный тест, и он тоже проходит. Page object прячет селекторы, а тест читается как «войди, затем я вошёл».

EN: pytest -m ui runs only the browser test, and it passes too. The page object hides the selectors, and the test reads like "log in, then I'm logged in".

## s15  (~2:44)
Screen: Code: tests/data/login_cases.json (typed)

**AZ:** Login matrisi JSON faylında yaşayır: dörd hal, hər biri gözlənilən status kodu ilə. Düzgün parol 200, səhv parol və naməlum istifadəçi 401, boş parol isə 400.

Say: loqin matrisi Ceysən faylında yaşayır: dörd hal, hər biri gözlənilən steytəs koud ilə. Düzgün parol iki yüz, səhv parol və naməlum istifadəçi dörd yüz bir, boş parol isə dörd yüz.

RU: Матрица логина живёт в JSON-файле: четыре случая, у каждого ожидаемый статус-код. Верный пароль — 200, неверный пароль и неизвестный пользователь — 401, пустой пароль — 400.

EN: The login matrix lives in a JSON file: four cases, each with its expected status code. Correct password 200, wrong password and unknown user 401, empty password 400.

## s16  (~2:58)
Screen: Code: tests/api/test_login_matrix.py (held)

**AZ:** Test faylı oxuyur və parametrize ilə hər hal üçün ayrı test yaradır. Yola diqqət et: test tests/api-də yaşayır, ona görə data-ya çatmaq üçün iki səviyyə yuxarı, parent.parent qalxır.

Say: Test faylı oxuyur, və pərəmətrayz ilə hər hal üçün ayrı test yaradır. Yola diqqət et: test tests ey pi ay qovluğunda yaşayır, ona görə deytaya çatmaq üçün iki səviyyə yuxarı, perənt perənt qalxır.

RU: Тест читает файл и через parametrize создаёт отдельный тест на каждый случай. Обрати внимание на путь: тест живёт в tests/api, поэтому, чтобы дойти до data, поднимается на два уровня — parent.parent.

EN: The test reads the file and parametrize makes a separate test per case. Watch the path: the test lives in tests/api, so it climbs two levels, parent.parent, to reach data.

## s17  (~3:14)
Screen: Terminal: outputs/matrix.txt

**AZ:** Dörd hal, dörd test, hər birinin oxunaqlı id-si var: email və gözlənilən status. Yol Path(__file__) ilə lövbərlənib, ona görə istənilən qovluqdan işləyir.

Say: Dörd hal, dörd test, hər birinin oxunaqlı ay-disi var: imeyl və gözlənilən status. Yol, faylın öz yeri ilə lövbərlənib, ona görə istənilən qovluqdan işləyir.

RU: Четыре случая — четыре теста, у каждого читаемый id: email и ожидаемый статус. Путь привязан через Path(__file__), поэтому работает из любой папки.

EN: Four cases, four tests, each with a readable id: the email and the expected status. The path is anchored with Path(__file__), so it works from any folder.

## s18  (~3:27)
Screen: Code: pytest.ini (typed)

**AZ:** pytest.ini dəsti bir yerə bağlayır: testpaths, pages-in import olunması üçün pythonpath nöqtə və üç marker.

Say: Paytest nöqtə ini dəsti bir yerə bağlayır: test pass, peycəz qovluğunun import olunması üçün paytan pas nöqtə, və üç markər.

RU: pytest.ini связывает набор воедино: testpaths, pythonpath = . чтобы импортировался pages, и три маркера.

EN: pytest.ini ties the suite together: testpaths, pythonpath set to dot so pages can be imported, and three markers.

## s19  (~3:37)
Screen: Code: requirements.txt (typed)

**AZ:** requirements.txt quraşdırdığın hər şeyi siyahılayır. Onu istənilən vaxt pip freeze ilə yenidən yarat. Modul 10-dakı CI workflow-u isə dəyişmədən işləyir.

Say: rikvayrmənts tekst quraşdırdığın hər şeyi siyahılayır. Onu istənilən vaxt pip friz ilə yenidən yarat. Onuncu moduldakı si ay vörkflouu isə dəyişmədən işləyir.

RU: requirements.txt перечисляет всё, что ты установил. Пересоздавай его в любой момент через pip freeze. А CI-workflow из модуля 10 работает без изменений.

EN: requirements.txt lists everything you've installed. Regenerate it any time with pip freeze. The CI workflow from Module 10 runs unchanged.

## s20  (~3:50)
Screen: Terminal: outputs/full.txt

**AZ:** İnkişaf edərkən marker ilə bir hissəni işlət, push-dan əvvəl isə bütün dəsti hesabatla: doqquz test, hamısı yaşıl.

Say: İnkişaf edərkən markər ilə bir hissəni işlət, puşdan əvvəl isə bütün dəsti hesabatla: doqquz test, hamısı yaşıl.

RU: Во время разработки запускай часть через маркер, а перед push — весь набор с отчётом: девять тестов, все зелёные.

EN: While developing, run one part by marker; before you push, the whole suite with a report: nine tests, all green.

## s21  (~3:59)
Screen: Screenshot: images/report.png

**AZ:** Hesabatda login matrisi, neqativ test, sifariş və UI axını yan-yana görünür. Bu, komandaya, ya da işə götürən menecerə təhvil verə biləcəyin dəstdir.

Say: Hesabatda loqin matrisi, neqativ test, sifariş və yu ay axını yan-yana görünür. Bu, komandaya, ya da işə götürən menecerə təhvil verə biləcəyin dəstdir.

RU: В отчёте рядом видны матрица логина, негативный тест, заказ и UI-сценарий. Этот набор можно передать команде или нанимающему менеджеру.

EN: The report shows the login matrix, the negative test, the order and the UI flow side by side. This is a suite you can hand to a team, or to a hiring manager.

## s22  (~4:11)
Screen: Code: .github/workflows/tests.yml (held)

**AZ:** Sonra onu Modul 10 workflow-u ilə GitHub-a push et: hər pull request-də bütün dəst işləyir, hesabat da daxil. Lokalda sürətli əks-əlaqə, CI-də tam əhatə.

Say: Sonra onu onuncu modulun vörkflouu ilə Githaba puş et: hər pul rikvestdə bütün dəst işləyir, hesabat da daxil. Lokalda sürətli əks-əlaqə, si aydə tam əhatə.

RU: Затем запушь его на GitHub с workflow из модуля 10: на каждом pull request запускается весь набор, вместе с отчётом. Локально — быстрая обратная связь, в CI — полное покрытие.

EN: Then push it to GitHub with the Module 10 workflow: the whole suite runs on every pull request, report included. Fast feedback locally, full coverage in CI.

## s23  (~4:24)
Screen: Bullet list: Capstone çətinliyi

**AZ:** Çətinlik: məhsul üçün yarat, oxu, yenilə, sil həyat dövrü testi və səhv parolda xəta göstərən neqativ UI testi əlavə et. Sonra base_url-i və seçiciləri öz tətbiqinə yönəlt: struktur dəyişmədən keçir.

Say: Çətinlik: məhsul üçün, yarat, oxu, yenilə, sil, həyat dövrü testi, və səhv parolda xəta göstərən neqativ yu ay testi əlavə et. Sonra beyz yu ar eli və seçiciləri öz tətbiqinə yönəlt: struktur dəyişmədən keçir.

RU: Задание со звёздочкой: добавь тест жизненного цикла товара — создать, прочитать, обновить, удалить — и негативный UI-тест, где неверный пароль показывает ошибку. Затем направь base_url и селекторы на своё приложение: структура переходит без изменений.

EN: Challenge: add a create, read, update, delete lifecycle test for a product, and a negative UI test where a wrong password shows an error. Then point base_url and the selectors at your own app: the structure carries over unchanged.

## s24  (~4:40)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: dəst qatlar boyunca işləyir, API uğurlu və neqativ, üstəgəl UI. Struktur conftest, pages, data və sahə qovluqlarındadır. pytest.ini, requirements.txt və CI hər şeyi bağlayır.

Say: Xülasə: dəst qatlar boyunca işləyir, ey pi ay uğurlu və neqativ, üstəgəl yu ay. Struktur konftest, peycəz, deyta və sahə qovluqlarındadır. Paytest nöqtə ini, rikvayrmənts tekst və si ay hər şeyi bağlayır.

RU: Итог: набор покрывает слои — API позитивные и негативные, плюс UI. Структура — в conftest, pages, data и папках по областям. pytest.ini, requirements.txt и CI связывают всё вместе.

EN: Summary: the suite covers the layers, API happy and negative, plus UI. Structure lives in conftest, pages, data and the area folders. pytest.ini, requirements.txt and CI tie it all together.

## s25  (~4:57)
Screen: Title card: Növbəti: Modul 12

**AZ:** Təbriklər, Python for SDETs-i bitirdin! Bu capstone sənin portfolio parçandır. Daha bir senior bacarıq istəyirsənsə, Modul 12-də verilənlər bazasını yoxlayacağıq. Görüşənədək!

Say: Təbriklər, Paytan for Es-Di-İ-Tiz kursunu bitirdin! Bu kəpstoun sənin portfolio parçandır. Daha bir sinyor bacarıq istəyirsənsə, on ikinci modulda verilənlər bazasını yoxlayacağıq. Görüşənədək!

RU: Поздравляю, ты прошёл Python for SDETs! Этот capstone — твой проект для портфолио. Хочешь ещё один senior-навык — в модуле 12 будем проверять базу данных. До встречи!

EN: Congratulations, you've finished Python for SDETs! This capstone is your portfolio piece. Want one more senior skill? In Module 12 we'll verify the database. See you!
