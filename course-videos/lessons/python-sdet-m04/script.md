# Python for SDETs, Modul 4: Neqativ və validasiya testi

Lesson page: https://rufatmalikov.com/az/python-sdet/module-4/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 4:59 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 4: Neqativ və validasiya testi

**AZ:** Salam! Python for SDETs kursunun dördüncü moduluna xoş gəldin. Bu dərsdə qəsdən şeyləri sındırırıq.

Say: Salam! Paytan for Es-Di-İ-Tiz kursunun dördüncü moduluna xoş gəldin. Bu dərsdə qəsdən şeyləri sındırırıq.

RU: Привет! Добро пожаловать в четвёртый модуль курса Python for SDETs. В этом уроке мы нарочно всё ломаем.

EN: Hi! Welcome to the fourth module of Python for SDETs. In this lesson we break things on purpose.

## s02  (~0:08)
Screen: Bullet list: Bu dərsdə

**AZ:** Birinci-üçüncü modullar uğurlu yolu test etdi. İndi əksini edəcəyik: qəsdən səhv giriş göndərib API-nin onu düzgün rədd etdiyini yoxlayacağıq, olmayanda isə baqı xfail ilə sənədləşdirəcəyik.

Say: Birincidən üçüncüyə qədər modullar uğurlu yolu test etdi. İndi əksini edəcəyik: qəsdən səhv giriş göndərib, ey pi aynin onu düzgün rədd etdiyini yoxlayacağıq, olmayanda isə baqı eks feyl ilə sənədləşdirəcəyik.

RU: Модули с первого по третий тестировали успешный путь. Теперь сделаем наоборот: нарочно отправим неверный ввод и проверим, что API правильно его отклоняет, а когда нет — задокументируем баг через xfail.

EN: Modules one to three tested the happy path. Now we do the opposite: send bad input on purpose and check that the API rejects it correctly, and when it doesn't, document the bug with xfail.

## s03  (~0:25)
Screen: Bullet list: Yaxşı neqativ test

**AZ:** Uğurlu-yol testləri hər şey düzgün olanda işlədiyini sübut edir. Neqativ testlər isə səhv olanda təhlükəsiz uğursuz olduğunu sübut edir, əsl baqlar da məhz orada gizlənir.

Say: Uğurlu-yol testləri, hər şey düzgün olanda işlədiyini sübut edir. Neqativ testlər isə, səhv olanda təhlükəsiz uğursuz olduğunu sübut edir, əsl baqlar da məhz orada gizlənir.

RU: Тесты успешного пути доказывают, что всё работает, когда всё правильно. Негативные тесты доказывают, что при ошибке система падает безопасно, и настоящие баги прячутся именно там.

EN: Happy-path tests prove things work when everything is right. Negative tests prove the system fails safely when something is wrong, and that's exactly where real bugs hide.

## s04  (~0:39)
Screen: Table: Bu modulun dörd kodu

**AZ:** Dörd kod: 400 səhv giriş, 401 səhv kimlik məlumatları, 404 çatışmayan resurs, 409 isə konflikt, yəni təkrar. requests 4xx-də xəta atmır, ona görə hamısını status_code ilə assert edirik.

Say: Dörd kod: dörd yüz, səhv giriş. Dörd yüz bir, səhv kimlik məlumatları. Dörd yüz dörd, çatışmayan resurs. Dörd yüz doqquz isə konflikt, yəni təkrar. rikvests dörd yüzlük statuslarda xəta atmır, ona görə hamısını steytəs koud ilə əsört edirik.

RU: Четыре кода: 400 — неверный ввод, 401 — неверные учётные данные, 404 — отсутствующий ресурс, 409 — конфликт, то есть дубликат. requests не выбрасывает ошибку на 4xx, поэтому всё проверяем через status_code.

EN: Four codes: 400 for bad input, 401 for wrong credentials, 404 for a missing resource, and 409 for a conflict, a duplicate. requests doesn't raise on 4xx, so we assert all of them with status_code.

## s05  (~0:58)
Screen: Code: tests/test_bad_input.py (held)

**AZ:** 400 sorğunun səhv formalaşdırıldığı deməkdir: tələb olunan sahə çatışmır və ya dəyər yararsızdır. Burada parolsuz login, qiymətsiz məhsul və çox qısa parolla qeydiyyat var.

Say: Dörd yüz, sorğunun səhv formalaşdırıldığı deməkdir: tələb olunan sahə çatışmır, və ya dəyər yararsızdır. Burada parolsuz loqin, qiymətsiz məhsul, və çox qısa parolla qeydiyyat var.

RU: 400 значит, что запрос сформирован неверно: не хватает обязательного поля или значение недопустимо. Здесь логин без пароля, товар без цены и регистрация со слишком коротким паролем.

EN: 400 means the request is malformed: a required field is missing or a value is invalid. Here we have a login without a password, a product without a price, and a registration with a too-short password.

## s06  (~1:12)
Screen: Terminal: outputs/bad.txt

**AZ:** Üç test keçir. Bu yazmaların hər biri rədd edilir və heç nə əlavə olunmur, ona görə reset_db lazım deyil, testləri təkrar işlətmək təhlükəsizdir.

Say: Üç test keçir. Bu yazmaların hər biri rədd edilir, və heç nə əlavə olunmur, ona görə riset di bi lazım deyil, testləri təkrar işlətmək təhlükəsizdir.

RU: Три теста проходят. Каждая из этих записей отклоняется, ничего не добавляется, поэтому reset_db не нужен, и тесты безопасно запускать повторно.

EN: Three tests pass. Each of these writes is rejected and nothing gets added, so no reset_db is needed and the tests are safe to rerun.

## s07  (~1:24)
Screen: Code: tests/test_auth_negative.py (held)

**AZ:** 401 “səni tanımıram” deməkdir: autentifikasiya uğursuz oldu. Səhv parol da, naməlum email də 401 qaytarır.

Say: Dörd yüz bir, “səni tanımıram” deməkdir: autentifikasiya uğursuz oldu. Səhv parol da, naməlum imeyl də, dörd yüz bir qaytarır.

RU: 401 значит «я тебя не знаю»: аутентификация не удалась. И неверный пароль, и неизвестный email возвращают 401.

EN: 401 means “I don't know you”: authentication failed. Both a wrong password and an unknown email return 401.

## s08  (~1:35)
Screen: Terminal: outputs/auth.txt

**AZ:** Hər iki test keçir. Eyni cavab qəsdəndir: beləcə hücumçu hansı email-lərin qeydiyyatlı olduğunu bilə bilmir.

Say: Hər iki test keçir. Eyni cavab qəsdəndir: beləcə hücumçu, hansı imeyllərin qeydiyyatlı olduğunu bilə bilmir.

RU: Оба теста проходят. Одинаковый ответ — намеренно: так атакующий не узнает, какие email зарегистрированы.

EN: Both tests pass. The identical answer is deliberate: that way an attacker can't tell which emails are registered.

## s09  (~1:44)
Screen: Code: tests/test_not_found.py (held)

**AZ:** 404 istədiyin şeyin mövcud olmadığı deməkdir. O, çatışmayan id-yə qarşı həm oxumaya, həm də yeniləmə və silməyə aiddir. Ona görə yəqin ki olmayan böyük bir id götürürük.

Say: Dörd yüz dörd, istədiyin şeyin mövcud olmadığı deməkdir. O, çatışmayan ay-diyə qarşı həm oxumaya, həm də yeniləmə və silməyə aiddir. Ona görə, yəqin ki olmayan böyük bir ay-di götürürük.

RU: 404 значит, что запрошенного нет. Это касается и чтения, и обновления, и удаления по отсутствующему id. Поэтому берём большой id, которого точно нет.

EN: 404 means what you asked for doesn't exist. It applies to reads as well as updates and deletes against a missing id. So we pick a large id that surely doesn't exist.

## s10  (~1:59)
Screen: Terminal: outputs/notfound.txt

**AZ:** GET, PUT və DELETE: üçü də 404 qaytarır və testlər keçir.

Say: get, put və dilit: üçü də dörd yüz dörd qaytarır, və testlər keçir.

RU: GET, PUT и DELETE: все три возвращают 404, и тесты проходят.

EN: GET, PUT and DELETE: all three return 404, and the tests pass.

## s11  (~2:04)
Screen: Code: tests/test_conflict.py (held)

**AZ:** 409 artıq mövcud olanla konflikt deməkdir. Klassik hal: artıq tutulmuş email-i yenidən qeydiyyatdan keçirmək. customer@test.io seed hesabıdır.

Say: Dörd yüz doqquz, artıq mövcud olanla konflikt deməkdir. Klassik hal: artıq tutulmuş imeyli yenidən qeydiyyatdan keçirmək. kastəmər et test nöqtə ay o, sid hesabıdır.

RU: 409 значит конфликт с тем, что уже есть. Классический случай — повторная регистрация уже занятого email. customer@test.io — это аккаунт из начальных данных.

EN: 409 means a conflict with something that already exists. The classic case is registering an email that's already taken. customer@test.io is a seeded account.

## s12  (~2:18)
Screen: Terminal: outputs/conflict.txt

**AZ:** Test keçir. 409 400-dən fərqlidir: sorğu düzgün formalaşdırılıb, sadəcə artıq mövcud olan resursla toqquşur.

Say: Test keçir. Dörd yüz doqquz, dörd yüzdən fərqlidir: sorğu düzgün formalaşdırılıb, sadəcə artıq mövcud olan resursla toqquşur.

RU: Тест проходит. 409 отличается от 400: запрос сформирован правильно, он просто сталкивается с уже существующим ресурсом.

EN: The test passes. 409 differs from 400: the request is well-formed, it just collides with a resource that already exists.

## s13  (~2:28)
Screen: Terminal: outputs/curl.txt

**AZ:** Status kodu başlıqdır, gövdə isə təfərrüat. Boş gövdə ilə login etsək, API error sahəsində nəyin səhv olduğunu yazır.

Say: Status kodu başlıqdır, gövdə isə təfərrüat. Boş gövdə ilə loqin etsək, ey pi ay erər sahəsində nəyin səhv olduğunu yazır.

RU: Код статуса — это заголовок, а тело — подробности. Если залогиниться с пустым телом, API пишет в поле error, что не так.

EN: The status code is the headline; the body is the detail. If we log in with an empty body, the API says what's wrong in an error field.

## s14  (~2:38)
Screen: Code: tests/test_error_body.py (typed)

**AZ:** Test həm statusu, həm də gövdəni yoxlayır: error sahəsi var və mesajda “required” sözü keçir.

Say: Test həm statusu, həm də gövdəni yoxlayır: erər sahəsi var, və mesajda rikvayrd sözü keçir.

RU: Тест проверяет и статус, и тело: поле error есть, и в сообщении встречается слово «required».

EN: The test checks both the status and the body: there's an error field, and the message contains the word “required”.

## s15  (~2:45)
Screen: Terminal: outputs/errbody.txt

**AZ:** Test keçir. Statusu dəqiq, mesajı isə sərbəst assert et: tam sətir yox, açar söz. Beləcə zərərsiz ifadə dəyişikliyi testi sındırmır.

Say: Test keçir. Statusu dəqiq, mesajı isə sərbəst əsört et: tam sətir yox, açar söz. Beləcə, zərərsiz ifadə dəyişikliyi testi sındırmır.

RU: Тест проходит. Статус проверяй точно, а сообщение — свободно: не всю строку, а ключевое слово. Тогда безобидная смена формулировки не сломает тест.

EN: The test passes. Assert the status exactly and the message loosely: a key word, not the whole string. That way a harmless wording change won't break the test.

## s16  (~2:56)
Screen: Code: tests/test_login_matrix.py (held)

**AZ:** Neqativ hallar parametrize üçün təbii uyğunluqdur: bir test, səhv giriş sətirləri cədvəli, hər birinin gözlənilən statusu ilə. ids hər sətrə oxunaqlı ad verir.

Say: Neqativ hallar pərəmətrayz üçün təbii uyğunluqdur: bir test, səhv giriş sətirləri cədvəli, hər birinin gözlənilən statusu ilə. ay diz hər sətrə oxunaqlı ad verir.

RU: Негативные случаи естественно ложатся на parametrize: один тест, таблица строк с неверным вводом, у каждой свой ожидаемый статус. ids даёт каждой строке читаемое имя.

EN: Negative cases are a natural fit for parametrize: one test, a table of bad-input rows, each with its expected status. ids gives every row a readable name.

## s17  (~3:09)
Screen: Code: tests/test_login_matrix.py (held)

**AZ:** Bir valid sətri kontrol kimi saxla. O, endpoint-in işlədiyini sübut edir, beləcə uğursuz neqativ sətir həqiqətən giriş haqqında olur, sınmış endpoint haqqında yox.

Say: Bir valid sətri kontrol kimi saxla. O, endpoyntin işlədiyini sübut edir, beləcə uğursuz neqativ sətir, həqiqətən giriş haqqında olur, sınmış endpoynt haqqında yox.

RU: Оставь одну валидную строку как контроль. Она доказывает, что эндпоинт работает, и тогда упавшая негативная строка действительно про ввод, а не про сломанный эндпоинт.

EN: Keep one valid row as a control. It proves the endpoint works, so a failing negative row is really about the input, not a broken endpoint.

## s18  (~3:22)
Screen: Terminal: outputs/matrix.txt

**AZ:** Beş hal, beş ayrı nəticə, hər biri oxunaqlı adla: valid, bad-password, unknown-email, missing-password və empty.

Say: Beş hal, beş ayrı nəticə, hər biri oxunaqlı adla: velid, bəd pasvörd, announ imeyl, misinq pasvörd, və empti.

RU: Пять случаев, пять отдельных результатов, у каждого читаемое имя: valid, bad-password, unknown-email, missing-password и empty.

EN: Five cases, five separate results, each with a readable name: valid, bad-password, unknown-email, missing-password and empty.

## s19  (~3:31)
Screen: Code: tests/test_known_bugs.py (held)

**AZ:** Bəzən neqativ test real baq tapır. TestMarket Lab-da biri var: mövcud adı təkrarlayan məhsul düzgün 409 əvəzinə 500 qaytarır. Tapıntını silmirik, istədiyimiz davranışı assert edən xfail testi yazırıq.

Say: Bəzən neqativ test real baq tapır. Test Market Ləbda biri var: mövcud adı təkrarlayan məhsul, düzgün dörd yüz doqquz əvəzinə, beş yüz qaytarır. Tapıntını silmirik, istədiyimiz davranışı əsört edən eks feyl testi yazırıq.

RU: Иногда негативный тест находит настоящий баг. В TestMarket Lab он есть: товар с повторяющимся именем возвращает 500 вместо правильного 409. Мы не удаляем находку, а пишем xfail-тест, проверяющий желаемое поведение.

EN: Sometimes a negative test finds a real bug. TestMarket Lab has one: a product that repeats an existing name returns 500 instead of the correct 409. We don't delete the finding; we write an xfail test that asserts the behavior we want.

## s20  (~3:49)
Screen: Code: tests/test_known_bugs.py (held)

**AZ:** strict=True vacibdir: baq düzələn gün test XPASS olur və icranı uğursuz edir. Beləcə köhnəlmiş marker-i silməyə məcbur olursan. Test yazdığı üçün reset_db də alır.

Say: strikt bərabərdir tru vacibdir: baq düzələn gün, test eks pas olur, və icranı uğursuz edir. Beləcə köhnəlmiş markəri silməyə məcbur olursan. Test yazdığı üçün, riset di bi də alır.

RU: strict=True важен: в день, когда баг исправят, тест станет XPASS и провалит прогон. Так ты будешь вынужден убрать устаревший маркер. Тест пишет данные, поэтому берёт и reset_db.

EN: strict=True matters: the day the bug is fixed, the test turns XPASS and fails the run. That forces you to remove the stale marker. Because the test writes, it also takes reset_db.

## s21  (~4:03)
Screen: Terminal: outputs/bugs.txt

**AZ:** Bu gün test XFAIL kimi yaşıl qalır, -rx isə xülasədə səbəbi göstərir. Diqqət: xfail bütün testi işarələyir, ona görə baq testlərini kiçik və bir defektə fokuslanmış saxla.

Say: Bu gün test eks feyl kimi yaşıl qalır, tire ar eks isə xülasədə səbəbi göstərir. Diqqət: eks feyl bütün testi işarələyir, ona görə baq testlərini kiçik, və bir defektə fokuslanmış saxla.

RU: Сегодня тест остаётся зелёным как XFAIL, а -rx показывает причину в сводке. Внимание: xfail помечает весь тест, поэтому держи тесты на баги маленькими и сфокусированными на одном дефекте.

EN: Today the test stays green as XFAIL, and -rx shows the reason in the summary. Careful: xfail marks the whole test, so keep bug tests small and focused on one defect.

## s22  (~4:18)
Screen: Terminal: outputs/all.txt

**AZ:** Bütün dəsti işlədək: on beş test keçir, məlum baq isə bir xfailed kimi sayılır. Dəst yaşıldır, defekt isə sənədləşdirilib.

Say: Bütün dəsti işlədək: on beş test keçir, məlum baq isə bir eks feyld kimi sayılır. Dəst yaşıldır, defekt isə sənədləşdirilib.

RU: Запустим весь набор: пятнадцать тестов проходят, а известный баг считается как один xfailed. Набор зелёный, а дефект задокументирован.

EN: Let's run the whole suite: fifteen tests pass, and the known bug counts as one xfailed. The suite is green and the defect is documented.

## s23  (~4:28)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: neqativ test düzgün 4xx statusunu və faydalı mesajı yoxlayır. Statusu dəqiq, mesajı sərbəst assert et. Səhv girişləri validasiya matrisinə yığ, kontrol sətri saxla, məlum baqı isə strict xfail ilə tut.

Say: Xülasə: neqativ test, düzgün dörd yüzlük statusu və faydalı mesajı yoxlayır. Statusu dəqiq, mesajı sərbəst əsört et. Səhv girişləri validasiya matrisinə yığ, kontrol sətri saxla, məlum baqı isə strikt eks feyl ilə tut.

RU: Итог: негативный тест проверяет правильный статус 4xx и полезное сообщение. Статус проверяй точно, сообщение — свободно. Собирай неверный ввод в матрицу валидации, держи контрольную строку, а известный баг фиксируй строгим xfail.

EN: Summary: a negative test checks the right 4xx status and a helpful message. Assert the status exactly and the message loosely. Gather bad inputs into a validation matrix with a control row, and pin a known bug with a strict xfail.

## s24  (~4:46)
Screen: Title card: Növbəti: Modul 5

**AZ:** Saytdakı tapşırıqları yerinə yetir, bonus tapşırıqda baqı özün təkrar yarat. Növbəti modulda test datasının quraşdırılması və söküşünə dərindən gedirik. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir, bonus tapşırıqda baqı özün təkrar yarat. Növbəti modulda, test datasının quraşdırılması və söküşünə dərindən gedirik. Görüşənədək!

RU: Выполни задания на сайте, а в бонусном задании воспроизведи баг сам. В следующем модуле глубоко разберём подготовку и очистку тестовых данных. До встречи!

EN: Do the exercises on the site, and reproduce the bug yourself in the bonus task. In the next module we dive deep into test data setup and teardown. See you!
