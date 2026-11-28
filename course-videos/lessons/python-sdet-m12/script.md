# Python for SDETs, Modul 12: Verilənlər bazasının yoxlanması

Lesson page: https://rufatmalikov.com/az/python-sdet/module-12/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 5:58 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 12: Bazanın yoxlanması

**AZ:** Salam! Python for SDETs kursunun on ikinci moduluna xoş gəldin. Bu, capstone-un üstündəki senior addımdır: tətbiqin nəyi saxladığını yoxlayacağıq.

Say: Salam! Paytan for Es-Di-İ-Tiz kursunun on ikinci moduluna xoş gəldin. Bu, kəpstounun üstündəki sinyor addımdır: tətbiqin nəyi saxladığını yoxlayacağıq.

RU: Привет! Добро пожаловать в двенадцатый модуль курса Python for SDETs. Это senior-шаг поверх capstone: проверим, что приложение на самом деле сохранило.

EN: Hi! Welcome to Module 12 of Python for SDETs. This is the senior step on top of the capstone: we'll check what the app actually stored.

## s02  (~0:12)
Screen: Bullet list: Bu dərsdə

**AZ:** İndiyə qədər hər test tətbiqin bildirdiyinə güvənirdi: 201, cavab gövdəsi, yaşıl səhifə. İndi sual başqadır: API uğur dedi, amma düzgün saxladımı?

Say: İndiyə qədər hər test tətbiqin bildirdiyinə güvənirdi: iki yüz bir, cavab gövdəsi, yaşıl səhifə. İndi sual başqadır: ey pi ay uğur dedi, amma düzgün saxladımı?

RU: До сих пор каждый тест верил тому, что сообщает приложение: 201, тело ответа, зелёная страница. Теперь вопрос другой: API сказал «успех», но сохранил ли он правильно?

EN: Until now every test trusted what the app reported: a 201, a response body, a green page. Now the question is different: the API said success, but did it save it correctly?

## s03  (~0:25)
Screen: Table: Söz və qeyd

**AZ:** POST /api/orders 201 qaytaranda bu, tətbiqin sorğunu qəbul etdiyini deyir. Düzgün cəmin hesablandığını və sətir maddələrinin saxlandığını demir. Cavab tətbiqin sözüdür, verilənlər bazası sətri isə qeyddir.

Say: poust ey pi ay ordərz, iki yüz bir qaytaranda, bu, tətbiqin sorğunu qəbul etdiyini deyir. Düzgün cəmin hesablandığını və sətir maddələrinin saxlandığını demir. Cavab tətbiqin sözüdür, verilənlər bazası sətri isə qeyddir.

RU: Когда POST /api/orders возвращает 201, это значит, что приложение приняло запрос. Это не говорит, что посчитана верная сумма и сохранены позиции. Ответ — это слово приложения, а строка в базе — запись.

EN: When POST /api/orders returns 201, it tells you the app accepted the request. It doesn't say the right total was computed and the line items were saved. The response is the app's word; the database row is the record.

## s04  (~0:42)
Screen: Bullet list: Nə vaxt DB-yə enmək?

**AZ:** Çox vaxt yoxlamaq üçün düzgün yer ictimai API-dir. Verilənlər bazasına isə API-nin demədiyi hallar üçün enirsən. DB oxumaq testi sxemə bağlayır, ona görə ona qəsdən müraciət et və yalnız-oxu saxla.

Say: Çox vaxt yoxlamaq üçün düzgün yer, ictimai ey pi aydir. Verilənlər bazasına isə, ey pi aynin demədiyi hallar üçün enirsən. Bazanı oxumaq testi sxemə bağlayır, ona görə ona qəsdən müraciət et, və yalnız-oxu saxla.

RU: Чаще всего правильное место для проверки — публичный API. В базу данных спускаешься ради того, чего API не говорит. Чтение базы привязывает тест к схеме, поэтому делай это осознанно и только на чтение.

EN: Most of the time the right place to verify is the public API. You go down to the database for what the API doesn't tell you. Reading the database couples the test to the schema, so do it deliberately, and keep it read-only.

## s05  (~0:59)
Screen: Code: check_db.py (held)

**AZ:** TestMarket Lab hər şeyi bir SQLite faylında, data/testmarket.db-də saxlayır. Python-un standart sqlite3 modulu onu birbaşa açır, quraşdırılacaq heç nə yoxdur. mode=ro URI-si bağlantını yalnız-oxu edir.

Say: Test Market Ləb hər şeyi bir es kyu layt faylında, test market nöqtə di-bi faylında saxlayır. Paytanun standart es-kyu-layt üç modulu onu birbaşa açır, quraşdırılacaq heç nə yoxdur. moud bərabərdir ar-o yu-ar-aysi bağlantını yalnız-oxu edir.

RU: TestMarket Lab хранит всё в одном файле SQLite — data/testmarket.db. Стандартный модуль Python sqlite3 открывает его напрямую, ничего ставить не нужно. URI с mode=ro делает подключение только для чтения.

EN: TestMarket Lab keeps everything in one SQLite file, data/testmarket.db. Python's standard sqlite3 module opens it directly; nothing to install. The mode=ro URI makes the connection read-only.

## s06  (~1:18)
Screen: Code: check_db.py (held)

**AZ:** row_factory ilə sütunları ada görə oxuyursan. Diqqət: dəyər SQL sətrinə yapışdırılmır, sual işarəsi yer-tutucusu ilə parametr kimi daxil olur. Bu, güzəştsiz vərdişdir.

Say: rou fektori ilə sütunları ada görə oxuyursan. Diqqət: dəyər es kyu el sətrinə yapışdırılmır, sual işarəsi yer-tutucusu ilə, parametr kimi daxil olur. Bu, güzəştsiz vərdişdir.

RU: С row_factory столбцы читаются по имени. Обрати внимание: значение не вклеивается в строку SQL, а передаётся параметром через плейсхолдер-вопрос. Это привычка без компромиссов.

EN: With row_factory you read columns by name. Note: the value isn't pasted into the SQL string; it goes in as a parameter through the question-mark placeholder. That's the non-negotiable habit.

## s07  (~1:32)
Screen: Terminal: outputs/checkdb.txt

**AZ:** Skripti işlədək: təzə səpilmiş bazada Wireless Mouse-un id-si 1, stoku isə 50-dir.

Say: Skripti işlədək: təzə səpilmiş bazada, vayrləs mausun ay-disi bir, stoku isə əllidir.

RU: Запустим скрипт: в свежезаполненной базе у Wireless Mouse id 1, а остаток — 50.

EN: Let's run the script: on a freshly seeded database, Wireless Mouse has id 1 and stock 50.

## s08  (~1:39)
Screen: Terminal: outputs/trywrite.txt

**AZ:** Yalnız-oxu bağlantı ilə yazmağa cəhd etsək, sqlite3 OperationalError atır. Beləcə səhvən yazılmış sorğu tətbiqin sahib olduğu verilənləri heç vaxt korlaya bilməz.

Say: Yalnız-oxu bağlantı ilə yazmağa cəhd etsək, es-kyu-layt üç opereyşınəl erər atır. Beləcə səhvən yazılmış sorğu, tətbiqin sahib olduğu verilənləri heç vaxt korlaya bilməz.

RU: Если попробовать записать через подключение только для чтения, sqlite3 выбрасывает OperationalError. Так ошибочный запрос никогда не испортит данные, которыми владеет приложение.

EN: If we try to write through the read-only connection, sqlite3 raises OperationalError. So a mistaken query can never corrupt the data the app owns.

## s09  (~1:53)
Screen: Code: tests/conftest.py (held)

**AZ:** Bu bağlantını fixture-ə bük: hər test təzə yalnız-oxu bağlantı alır, yield-dən sonra isə bağlantı bağlanır. DB_PATH-i öz TestMarket Lab klonunun faylına yönəlt.

Say: Bu bağlantını fiksçərə bük: hər test təzə yalnız-oxu bağlantı alır, yilddən sonra isə bağlantı bağlanır. di-bi passi öz Test Market Ləb klonunun faylına yönəlt.

RU: Оберни это подключение в фикстуру: каждый тест получает свежее подключение только для чтения, а после yield оно закрывается. Направь DB_PATH на файл своего клона TestMarket Lab.

EN: Wrap that connection in a fixture: each test gets a fresh read-only connection, closed after the yield. Point DB_PATH at your own TestMarket Lab clone's file.

## s10  (~2:06)
Screen: Code: tests/conftest.py (held)

**AZ:** Bu, api fixture-i ilə eyni quraşdırma və söküş formasıdır. Ona görə bazanı yoxlamaq istəyən test sadəcə db-ni istəyir, artıq tanıdığı api və reset_db ilə yanaşı.

Say: Bu, ey pi ay fiksçəri ilə eyni quraşdırma və söküş formasıdır. Ona görə bazanı yoxlamaq istəyən test, sadəcə di bini istəyir, artıq tanıdığı ey pi ay və riset di bi ilə yanaşı.

RU: Это та же форма setup и teardown, что у фикстуры api. Поэтому тест, которому нужна база, просто запрашивает db рядом с уже знакомыми api и reset_db.

EN: It's the same setup and teardown shape as the api fixture. So a test that wants the database simply asks for db, next to the api and reset_db it already knows.

## s11  (~2:20)
Screen: Code: tests/test_db_order.py (held)

**AZ:** Hər yerdə təkrar işlədəcəyin şablon: API vasitəsilə hazırla və icra et, sonra bazaya qarşı yoxla. Əvvəl api ilə sifariş veririk və cavabdan sifarişin id-sini götürürük.

Say: Hər yerdə təkrar işlədəcəyin şablon: ey pi ay vasitəsilə hazırla və icra et, sonra bazaya qarşı yoxla. Əvvəl ey pi ay ilə sifariş veririk, və cavabdan sifarişin ay-disini götürürük.

RU: Шаблон, который будешь повторять везде: подготовь и выполни через API, затем проверь по базе. Сначала оформляем заказ через api и берём id заказа из ответа.

EN: The pattern you'll reuse everywhere: arrange and act through the API, then verify against the database. First we place an order with api and take the order id from the response.

## s12  (~2:34)
Screen: Code: tests/test_db_order.py (held)

**AZ:** Sonra orders sətrini oxuyuruq: sətir ümumiyyətlə varmı, statusu pending-dirmi və total 59.98-dirmi. reset_db əvvəlcə bazanı yenidən səpir, ona görə test təcrid olunub.

Say: Sonra ordərz sətrini oxuyuruq: sətir ümumiyyətlə varmı, statusu pendinqdirmi, və toutl əlli doqquz doxsan səkkizdirmi. riset di bi əvvəlcə bazanı yenidən səpir, ona görə test təcrid olunub.

RU: Затем читаем строку orders: существует ли она вообще, статус ли pending и total ли 59.98. reset_db сначала заново заполняет базу, поэтому тест изолирован.

EN: Then we read the orders row: does it exist at all, is the status pending, and is the total 59.98. reset_db re-seeds first, so the test is isolated.

## s13  (~2:50)
Screen: Code: tests/test_db_order.py (held)

**AZ:** JOIN ilə sifarişin order_items övladlarını da yoxlayırıq: tam bir sətir, məhsul 1, miqdar 2. Yalnız valideyni yox, övladları da yoxlamaq yarımçıq yazılmış sifarişi tutur.

Say: coyn ilə sifarişin ordər aytəmz övladlarını da yoxlayırıq: tam bir sətir, məhsul bir, miqdar iki. Yalnız valideyni yox, övladları da yoxlamaq, yarımçıq yazılmış sifarişi tutur.

RU: Через JOIN проверяем и дочерние строки order_items: ровно одна строка, товар 1, количество 2. Проверка не только родителя, но и детей ловит наполовину записанный заказ.

EN: With a JOIN we also check the order's order_items children: exactly one row, product 1, quantity 2. Checking the children, not just the parent, is what catches a half-written order.

## s14  (~3:04)
Screen: Bullet list: total saxlanılmış dəyərdir

**AZ:** Diqqət: orders.total tətbiqin checkout-da yazdığı sütundur, order_items.price isə o anın qiymətidir. Onlar oxunuşda yenidən hesablanmır. Ona görə total-ı gözlədiyin dəyərlə, burada 29.99 vur 2 ilə müqayisə et.

Say: Diqqət: ordərz toutl, tətbiqin çekautda yazdığı sütundur, ordər aytəmz prays isə o anın qiymətidir. Onlar oxunuşda yenidən hesablanmır. Ona görə toutlı gözlədiyin dəyərlə, burada iyirmi doqquz doxsan doqquz vur iki ilə müqayisə et.

RU: Внимание: orders.total — это столбец, который приложение записывает при оформлении, а order_items.price — цена на тот момент. При чтении они не пересчитываются. Поэтому сравнивай total с ожидаемым значением, здесь 29.99 × 2.

EN: Note: orders.total is the column the app writes at checkout, and order_items.price is the price at that moment. They aren't recomputed on read. So check total against the value you expect, here 29.99 × 2.

## s15  (~3:22)
Screen: Code: tests/test_db_security.py (typed)

**AZ:** Verilənlər bazası heç bir endpoint-in göstərmədiyi şeyi göstərəndə haqqını verir. API parolu heç vaxt qaytarmır, deməli parolun hash-ləndiyini yoxlamağın yeganə yolu bazaya baxmaqdır.

Say: Verilənlər bazası, heç bir endpoyntin göstərmədiyi şeyi göstərəndə haqqını verir. ey pi ay parolu heç vaxt qaytarmır, deməli parolun heşləndiyini yoxlamağın yeganə yolu, bazaya baxmaqdır.

RU: База данных окупается, когда показывает то, чего не покажет ни один эндпоинт. API никогда не возвращает пароль, значит единственный способ проверить, что он захеширован, — заглянуть в базу.

EN: The database earns its keep when it shows something no endpoint will. The API never returns the password, so the only way to check it's hashed is to look.

## s16  (~3:37)
Screen: Code: tests/test_db_security.py (held)

**AZ:** Saxlanılan dəyər açıq mətn customer123 olmamalı, $2 ilə başlamalı və 60 simvol olmalıdır: bu, bcrypt hash-idir.

Say: Saxlanılan dəyər, açıq mətn kastəmər bir iki üç olmamalı, dollar iki ilə başlamalı, və altmış simvol olmalıdır: bu, bi kript heşidir.

RU: Сохранённое значение не должно быть открытым текстом customer123, должно начинаться с $2 и быть длиной 60 символов: это bcrypt-хеш.

EN: The stored value must not be the plain-text customer123, must start with $2, and must be 60 characters: that's a bcrypt hash.

## s17  (~3:48)
Screen: Terminal: outputs/dbtests.txt

**AZ:** İki DB testini işlədək. Hər ikisi keçir: sifariş düzgün saxlanılıb, parol isə hash-lənib. Bu, API vasitəsilə edə bilməyəcəyin real təhlükəsizlik yoxlamasıdır.

Say: İki baza testini işlədək. Hər ikisi keçir: sifariş düzgün saxlanılıb, parol isə heşlənib. Bu, ey pi ay vasitəsilə edə bilməyəcəyin real təhlükəsizlik yoxlamasıdır.

RU: Запустим два теста базы. Оба проходят: заказ сохранён правильно, а пароль захеширован. Это настоящая проверка безопасности, которую не сделать через API.

EN: Let's run the two database tests. Both pass: the order was saved correctly and the password is hashed. That's a real security check you can't do through the API.

## s18  (~4:01)
Screen: Bullet list: API ilə hazırla, DB ilə yoxla

**AZ:** Diqqət et: hər test API vasitəsilə hazırlayır, bazanı isə yalnız oxuyur. Yazılar tətbiqdən keçir ki, onun qaydaları və məhdudiyyətləri işləsin. Test verilənlərini birbaşa bazaya yazmaq tətbiqin məntiqini atlayır.

Say: Diqqət et: hər test ey pi ay vasitəsilə hazırlayır, bazanı isə yalnız oxuyur. Yazılar tətbiqdən keçir ki, onun qaydaları və məhdudiyyətləri işləsin. Test verilənlərini birbaşa bazaya yazmaq, tətbiqin məntiqini atlayır.

RU: Заметь: каждый тест готовит данные через API, а базу только читает. Записи идут через приложение, чтобы работали его правила и ограничения. Запись тестовых данных прямо в базу обходит логику приложения.

EN: Notice: every test arranges through the API and only reads the database. Writes go through the app so its rules and constraints all run. Writing test data straight into the database skips the app's logic.

## s19  (~4:18)
Screen: Table: Yalnız sürücü dəyişir

**AZ:** Real işlərdə Postgres, MySQL və ya SQL Server kimi klient-server bazaları olur. Şablon eynidir: qoşul, parametrləşdirilmiş sorğu, yoxla, bağla. Yalnız sürücü və bağlantı quraşdırması dəyişir.

Say: Real işlərdə Postqres, may es kyu el və ya es-kyu-el server kimi klient-server bazaları olur. Şablon eynidir: qoşul, parametrləşdirilmiş sorğu, yoxla, bağla. Yalnız sürücü və bağlantı quraşdırması dəyişir.

RU: В реальной работе — клиент-серверные базы: Postgres, MySQL или SQL Server. Шаблон тот же: подключиться, параметризованный запрос, проверить, закрыть. Меняются только драйвер и настройка подключения.

EN: Real jobs run client-server databases: Postgres, MySQL, SQL Server. The pattern is the same: connect, parameterized query, verify, close. Only the driver and the connection setup change.

## s20  (~4:35)
Screen: Code: tests/test_pg_order.py (held)

**AZ:** Budur eyni sifariş yoxlaması, psycopg ilə Postgres-ə qarşı. Bağlantı sətri mühit dəyişənindən gəlir, kodda yazılmır. Yer-tutucu isə sual işarəsi yox, faiz s-dir.

Say: Budur eyni sifariş yoxlaması, saykopq ilə Postqresə qarşı. Bağlantı sətri mühit dəyişənindən gəlir, kodda yazılmır. Yer-tutucu isə sual işarəsi yox, faiz esdir.

RU: Вот та же проверка заказа, но против Postgres через psycopg. Строка подключения берётся из переменной окружения, а не пишется в коде. А плейсхолдер — не вопрос, а %s.

EN: Here's the same order check against Postgres with psycopg. The connection string comes from an environment variable, never hard-coded. And the placeholder is %s, not a question mark.

## s21  (~4:48)
Screen: Terminal: outputs/pgtest.txt

**AZ:** Bunu lokal Postgres 16-ya qarşı işlətdik; onun orders cədvəlinə eyni sifariş sətrini qoymuşduq. Test keçir: SQL və məntiq dəyişmədən keçdi.

Say: Bunu lokal Postqres on altıya qarşı işlətdik. Onun ordərz cədvəlinə eyni sifariş sətrini qoymuşduq. Test keçir: es kyu el və məntiq dəyişmədən keçdi.

RU: Мы запустили это против локального Postgres 16, в таблицу orders которого положили ту же строку заказа. Тест проходит: SQL и логика перешли без изменений.

EN: We ran this against a local Postgres 16 whose orders table held the same order row. The test passes: the SQL and the logic carried over unchanged.

## s22  (~5:00)
Screen: Terminal: outputs/pgrow.txt

**AZ:** İkinci özəllik: NUMERIC sütunu Python-a Decimal kimi gəlir. Ona görə onu float-a çevirib approx ilə, ya da başqa bir Decimal ilə müqayisə et.

Say: İkinci özəllik: nyumerik sütunu Paytana desiməl kimi gəlir. Ona görə onu flouta çevirib əproks ilə, ya da başqa bir desiməl ilə müqayisə et.

RU: Вторая особенность: столбец NUMERIC приходит в Python как Decimal. Поэтому приводи его к float и сравнивай через approx или сравнивай с другим Decimal.

EN: The second quirk: a NUMERIC column comes back to Python as a Decimal. So convert it with float and compare with approx, or compare it to another Decimal.

## s23  (~5:11)
Screen: Bullet list: Postgres haradan gəlir?

**AZ:** Postgres adətən konteynerdən gəlir: lokalda bir docker run, CI-də isə servis konteyneri. Hər ikisi saytdakı Docker əsasları istinadında var. DATABASE_URL-i o konteynerə yönəlt, test dəyişmədən işləyir.

Say: Postqres adətən konteynerdən gəlir: lokalda bir dokər ran, si aydə isə servis konteyneri. Hər ikisi saytdakı Dokər əsasları istinadında var. deytəbeyz yu ar eli o konteynerə yönəlt, test dəyişmədən işləyir.

RU: Postgres обычно берётся из контейнера: локально — один docker run, в CI — сервис-контейнер. Оба варианта есть в справочнике «Основы Docker» на сайте. Направь DATABASE_URL на этот контейнер, и тест работает без изменений.

EN: Postgres usually comes from a container: one docker run locally, a service container in CI. Both are in the Docker basics reference on the site. Point DATABASE_URL at that container and the test runs unchanged.

## s24  (~5:28)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: 201 qəbul deməkdir, baza sətri isə qeyddir. sqlite3 ilə yalnız-oxu bağlantı aç və dəyərləri parametr kimi ötür. API ilə hazırla, DB ilə yoxla. Postgres-də isə psycopg, faiz s və Decimal.

Say: Xülasə: iki yüz bir, qəbul deməkdir, baza sətri isə qeyddir. es-kyu-layt üç ilə yalnız-oxu bağlantı aç, və dəyərləri parametr kimi ötür. ey pi ay ilə hazırla, baza ilə yoxla. Postqresdə isə saykopq, faiz es və desiməl.

RU: Итог: 201 — это «принято», а строка в базе — запись. Открывай подключение sqlite3 только для чтения и передавай значения параметрами. Готовь через API, проверяй по базе. А в Postgres — psycopg, %s и Decimal.

EN: Summary: 201 means accepted; the database row is the record. Open a read-only sqlite3 connection and pass values as parameters. Arrange with the API, verify with the database. In Postgres: psycopg, %s and Decimal.

## s25  (~5:45)
Screen: Title card: Növbəti: öz dəstin

**AZ:** Saytdakı tapşırıqları yerinə yetir və bu yoxlamaları capstone dəstinə bərkit. İndi testin bütün yığınını əhatə edirsən: cavab, UI və qeyd. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir, və bu yoxlamaları kəpstoun dəstinə bərkit. İndi testin bütün yığınını əhatə edirsən: cavab, yu ay və qeyd. Görüşənədək!

RU: Выполни задания на сайте и добавь эти проверки в свой capstone-набор. Теперь ты покрываешь весь стек: ответ, UI и запись. До встречи!

EN: Do the exercises on the site and bolt these checks onto your capstone suite. Now you cover the whole stack: the response, the UI and the record. See you!
