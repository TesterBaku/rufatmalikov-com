# Playwright Kursu, Modul 14: Verilənlər bazasının yoxlanması

Lesson page: https://rufatmalikov.com/az/course/module-14/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 5:25 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Verilənlər bazasının yoxlanması

**AZ:** Salam! Playwright kursunun on dördüncü moduluna xoş gəldin. Bu, yekun layihənin üstündə duran senior addımdır: tətbiqin nəyi həqiqətən saxladığını yoxlayacağıq.

Say: Salam! Pleyrayt kursunun on dördüncü moduluna xoş gəldin. Bu, yekun layihənin üstündə duran sinyor addımdır: tətbiqin nəyi həqiqətən saxladığını yoxlayacağıq.

RU: Привет! Добро пожаловать в четырнадцатый модуль курса Playwright. Это сеньорный шаг поверх итогового проекта: проверим, что приложение действительно сохранило.

EN: Hi! Welcome to module fourteen of the Playwright course. This is the senior step on top of the capstone: we'll check what the app actually saved.

## s02  (~0:12)
Screen: Bullet list: Bu dərsdə

**AZ:** Yalnız-oxu bağlantı açacağıq, onu fixture-ə bükəcəyik və sifarişin həqiqətən yazıldığını JOIN ilə sübut edəcəyik. Sonda eyni şablonu Postgres üçün görəcəyik.

Say: Yalnız-oxu bağlantı açacağıq, onu fiksçərə bükəcəyik, və sifarişin həqiqətən yazıldığını coyn ilə sübut edəcəyik. Sonda eyni şablonu Postqres üçün görəcəyik.

RU: Откроем соединение только для чтения, обернём его в фикстуру и докажем через JOIN, что заказ действительно записан. В конце увидим тот же шаблон для Postgres.

EN: We'll open a read-only connection, wrap it in a fixture and prove with a JOIN that the order was really written. At the end we'll see the same pattern for Postgres.

## s03  (~0:25)
Screen: Bullet list: Cavab sözdür, sətir qeyddir

**AZ:** POST /api/orders 201 qaytaranda, bu tətbiqin sorğunu qəbul etdiyini deyir. Amma düzgün cəmin və düzgün sətirlərin yazıldığını demir. Cavab tətbiqin sözüdür, verilənlər bazası sətri isə qeyddir.

Say: poust ordərz iki yüz bir qaytaranda, bu tətbiqin sorğunu qəbul etdiyini deyir. Amma düzgün cəmin və düzgün sətirlərin yazıldığını demir. Cavab tətbiqin sözüdür, verilənlər bazası sətri isə qeyddir.

RU: Когда POST /api/orders возвращает 201, это значит, что приложение приняло запрос. Но это не говорит, что записаны правильная сумма и правильные строки. Ответ — слово приложения, а строка в базе — запись.

EN: When POST /api/orders returns 201, it says the app accepted the request. It doesn't say the right total and the right line items were written. The response is the app's word; the database row is the record.

## s04  (~0:41)
Screen: Bullet list: Nə vaxt DB-yə enmək

**AZ:** Çox vaxt yoxlamaq üçün düzgün yer ictimai API-dir. Verilənlər bazasına isə API-nin demədiyi hallar üçün enirsən. Bu testi sxemə bağlayır, ona görə qəsdən et və bağlantını yalnız-oxu saxla.

Say: Çox vaxt yoxlamaq üçün düzgün yer ictimai ey pi aydir. Verilənlər bazasına isə ey pi aynin demədiyi hallar üçün enirsən. Bu, testi sxemə bağlayır, ona görə qəsdən et, və bağlantını yalnız-oxu saxla.

RU: Чаще всего правильное место для проверки — публичный API. В базу спускаешься тогда, когда API этого не показывает. Это привязывает тест к схеме, поэтому делай это осознанно и держи соединение только для чтения.

EN: Most of the time the public API is the right place to check. You go down to the database for what the API doesn't tell you. It ties the test to the schema, so do it on purpose and keep the connection read-only.

## s05  (~0:57)
Screen: Terminal: outputs/install.txt

**AZ:** TestMarket Lab hər şeyi bir SQLite faylında saxlayır və onu better-sqlite3 ilə oxuyur. Test layihəmiz eyni sürücünü işlədir, ona görə onu bir dəfə quraşdırırıq.

Say: Test Market Ləb hər şeyi bir es kyu layt faylında saxlayır, və onu betər es kyu layt üç ilə oxuyur. Test layihəmiz eyni sürücünü işlədir, ona görə onu bir dəfə quraşdırırıq.

RU: TestMarket Lab хранит всё в одном файле SQLite и читает его через better-sqlite3. Наш тестовый проект использует тот же драйвер, поэтому ставим его один раз.

EN: TestMarket Lab keeps everything in one SQLite file and reads it with better-sqlite3. Our test project uses the same driver, so we install it once.

## s06  (~1:10)
Screen: Code: check-db.js (held)

**AZ:** Bağlantını readonly: true ilə açırıq: yoxlama bağlantısının tətbiqin bazasına yazmağa işi yoxdur. fileMustExist isə səhv yolda səssizcə boş baza yaratmaq əvəzinə xəta verir.

Say: Bağlantını redounli tru ilə açırıq: yoxlama bağlantısının tətbiqin bazasına yazmağa işi yoxdur. fayl mast iqzist isə, səhv yolda səssizcə boş baza yaratmaq əvəzinə xəta verir.

RU: Открываем соединение с readonly: true: проверочному соединению незачем писать в базу приложения. А fileMustExist при неверном пути даёт ошибку вместо того, чтобы молча создать пустую базу.

EN: We open the connection with readonly: true: a verification connection has no business writing to the app's database. fileMustExist makes a wrong path fail loudly instead of silently creating an empty database.

## s07  (~1:24)
Screen: Code: check-db.js (held)

**AZ:** better-sqlite3 sinxrondur: get və all sətirləri birbaşa qaytarır, await lazım deyil. Dəyər SQL sətrinə yapışdırılmır, sual işarəsi yer-tutucusu ilə parametr kimi ötürülür.

Say: betər es kyu layt üç sinxrondur: get və ol sətirləri birbaşa qaytarır, əveyt lazım deyil. Dəyər es kyu el sətrinə yapışdırılmır, sual işarəsi yer-tutucusu ilə, parametr kimi ötürülür.

RU: better-sqlite3 синхронный: get и all сразу возвращают строки, await не нужен. Значение не вклеивается в SQL-строку, а передаётся как параметр через плейсхолдер «?».

EN: better-sqlite3 is synchronous: get and all return rows directly, no await needed. The value isn't pasted into the SQL string; it goes in as a parameter through the question-mark placeholder.

## s08  (~1:39)
Screen: Terminal: outputs/node1.txt

**AZ:** Skripti işlədək: təzə səpilmiş bazada Wireless Mouse-un id-si bir, stoku əllidir.

Say: Skripti işlədək: təzə səpilmiş bazada vayrləs mausun ay-disi bir, stoku əllidir.

RU: Запустим скрипт: в свежезасеянной базе у Wireless Mouse id 1 и остаток 50.

EN: Let's run the script: in a freshly seeded database, Wireless Mouse has id 1 and stock 50.

## s09  (~1:46)
Screen: Code: fixtures/db.fixture.js (held)

**AZ:** Bağlantını fixture-ə bükürük, Modul 8-dəki eyni şablonla. Hər test təzə yalnız-oxu bağlantı alır.

Say: Bağlantını fiksçərə bükürük, Modul səkkizdəki eyni şablonla. Hər test təzə yalnız-oxu bağlantı alır.

RU: Оборачиваем соединение в фикстуру по тому же шаблону, что и в модуле 8. Каждый тест получает свежее соединение только для чтения.

EN: We wrap the connection in a fixture, the same pattern as in Module 8. Every test gets a fresh read-only connection.

## s10  (~1:54)
Screen: Code: fixtures/db.fixture.js (held)

**AZ:** use-dan sonra bağlantı avtomatik bağlanır. Bazanı yoxlamaq istəyən test sadəcə db-ni istəyir, daxili request fixture-i ilə yanaşı.

Say: yuzdan sonra bağlantı avtomatik bağlanır. Bazanı yoxlamaq istəyən test sadəcə di bini istəyir, daxili rikvest fiksçəri ilə yanaşı.

RU: После use соединение закрывается автоматически. Тесту, который хочет проверить базу, достаточно запросить db рядом со встроенной фикстурой request.

EN: After use, the connection closes automatically. A test that wants to check the database just asks for db, next to the built-in request fixture.

## s11  (~2:05)
Screen: Code: tests/db/order.spec.js (held)

**AZ:** Budur hər yerdə təkrarlayacağın şablon: API ilə hazırla və icra et, sonra bazaya qarşı yoxla. Əvvəlcə /api/reset bazanı yenidən səpir, ona görə test təcrid olunub.

Say: Budur hər yerdə təkrarlayacağın şablon: ey pi ay ilə hazırla və icra et, sonra bazaya qarşı yoxla. Əvvəlcə riset bazanı yenidən səpir, ona görə test təcrid olunub.

RU: Вот шаблон, который ты будешь повторять везде: подготовь и выполни через API, затем проверь по базе. Сначала /api/reset заново засевает базу, поэтому тест изолирован.

EN: Here's the pattern you'll repeat everywhere: arrange and act through the API, then assert against the database. First /api/reset re-seeds the database, so the test is isolated.

## s12  (~2:18)
Screen: Code: tests/db/order.spec.js (held)

**AZ:** Sonra API ilə sifariş veririk: birinci məhsuldan iki ədəd. Status 201 olmalıdır, sifarişin id-si isə düz cavabdan gəlir, onu heç vaxt təxmin etmirik.

Say: Sonra ey pi ay ilə sifariş veririk: birinci məhsuldan iki ədəd. Status iki yüz bir olmalıdır, sifarişin ay-disi isə düz cavabdan gəlir. Onu heç vaxt təxmin etmirik.

RU: Затем оформляем заказ через API: две штуки первого товара. Статус должен быть 201, а id заказа берём прямо из ответа и никогда не угадываем.

EN: Then we place an order through the API: two of product one. The status must be 201, and the order id comes straight from the response; we never guess it.

## s13  (~2:31)
Screen: Code: tests/db/order.spec.js (held)

**AZ:** İndi bazaya baxırıq: orders sətri var, statusu pending-dir, cəmi isə 29.99 vur iki, yəni 59.98. toBeCloseTo pul dəyərindəki float küyünü aradan qaldırır.

Say: İndi bazaya baxırıq: ordərz sətri var, statusu pendinqdir, cəmi isə iyirmi doqquz doxsan doqquz vur iki, yəni əlli doqquz doxsan səkkiz. tu bi klouz tu pul dəyərindəki flout küyünü aradan qaldırır.

RU: Теперь смотрим в базу: строка orders есть, статус pending, а сумма 29.99 умножить на два, то есть 59.98. toBeCloseTo убирает шум float в денежном значении.

EN: Now we look in the database: the orders row exists, its status is pending, and the total is 29.99 times two, so 59.98. toBeCloseTo removes float noise from the money value.

## s14  (~2:47)
Screen: Code: tests/db/order.spec.js (held)

**AZ:** Sonda JOIN ilə sifarişin order_items övladlarını oxuyuruq: tam olaraq bir sətir, birinci məhsuldan iki ədəd. Yalnız valideyni yox, övladları da yoxlamaq yarımçıq yazılmış sifarişi tutur.

Say: Sonda coyn ilə sifarişin ordər aytəmz övladlarını oxuyuruq: tam olaraq bir sətir, birinci məhsuldan iki ədəd. Yalnız valideyni yox, övladları da yoxlamaq, yarımçıq yazılmış sifarişi tutur.

RU: Наконец через JOIN читаем дочерние строки order_items: ровно одна строка, две штуки первого товара. Проверка не только родителя, но и детей ловит наполовину записанный заказ.

EN: Finally a JOIN reads the order's order_items children: exactly one row, two of product one. Checking the children, not just the parent, is what catches a half-written order.

## s15  (~3:02)
Screen: Bullet list: total saxlanılmış dəyərdir

**AZ:** Diqqət: orders.total tətbiqin checkout-da yazdığı sütundur, order_items.price isə o anın qiymətidir. Oxunanda yenidən hesablanmır, ona görə cəmi gözlədiyin dəyərə qarşı yoxla.

Say: Diqqət: sifarişin toutl sütununu tətbiq ödəniş anında yazır, sətir maddəsinin prays sütunu isə o anın qiymətidir. Oxunanda yenidən hesablanmır, ona görə cəmi gözlədiyin dəyərə qarşı yoxla.

RU: Внимание: orders.total — столбец, который приложение записывает при оформлении, а order_items.price — цена на тот момент. При чтении они не пересчитываются, поэтому сверяй сумму с ожидаемым значением.

EN: Note: orders.total is a column the app writes at checkout, and order_items.price is the price at that moment. They aren't recalculated on read, so check the total against the value you expect.

## s16  (~3:17)
Screen: Code: tests/db/security.spec.js (held)

**AZ:** Baza API-nin göstərmədiyi şeyi göstərəndə haqqını verir. API parolu heç vaxt qaytarmır, ona görə onun hash-lənmiş saxlandığını yalnız bazaya baxaraq yoxlaya bilərik: açıq mətn deyil, $2 ilə başlayan 60 simvolluq bcrypt hash.

Say: Baza, ey pi aynin göstərmədiyi şeyi göstərəndə haqqını verir. ey pi ay parolu heç vaxt qaytarmır, ona görə onun heşlənmiş saxlandığını yalnız bazaya baxaraq yoxlaya bilərik: açıq mətn deyil, dollar iki ilə başlayan, altmış simvolluq bi kript heş.

RU: База окупается, когда показывает то, чего не покажет API. API никогда не возвращает пароль, поэтому проверить, что он хранится хешированным, можно только в базе: не открытый текст, а bcrypt-хеш из 60 символов, начинающийся с $2.

EN: The database earns its keep when it shows what no endpoint will. The API never returns the password, so only the database can prove it's stored hashed: not plain text, but a 60-character bcrypt hash starting with $2.

## s17  (~3:37)
Screen: Terminal: outputs/run.txt

**AZ:** Hər iki testi işlədək: sifariş həqiqətən saxlanıb, parol isə hash-lənib. İkisi də keçir.

Say: Hər iki testi işlədək: sifariş həqiqətən saxlanıb, parol isə heşlənib. İkisi də keçir.

RU: Запустим оба теста: заказ действительно сохранён, а пароль захеширован. Оба проходят.

EN: Let's run both tests: the order really persisted, and the password is hashed. Both pass.

## s18  (~3:44)
Screen: Code: write-db.js (typed)

**AZ:** İndi yalnız-oxu bağlantının həqiqətən qoruduğunu sübut edək. Bu kiçik skript eyni bağlantı ilə products cədvəlinə INSERT etməyə çalışır.

Say: İndi yalnız-oxu bağlantının həqiqətən qoruduğunu sübut edək. Bu kiçik skript, eyni bağlantı ilə məhsullar cədvəlinə insört etməyə çalışır.

RU: Теперь докажем, что соединение только для чтения действительно защищает. Этот маленький скрипт пытается сделать INSERT в таблицу products через то же соединение.

EN: Now let's prove the read-only connection really protects us. This small script tries to INSERT into the products table through the same connection.

## s19  (~3:55)
Screen: Terminal: outputs/write.txt

**AZ:** better-sqlite3 SqliteError atır: attempt to write a readonly database. Yazılar tətbiq vasitəsilə gedir ki, onun qaydaları işləsin; baza isə yoxlama qatıdır, arxa qapı deyil.

Say: betər es kyu layt üç es kyu layt erər atır: ətempt tu rayt ə redounli deytəbeys. Yazılar tətbiq vasitəsilə gedir ki, onun qaydaları işləsin; baza isə yoxlama qatıdır, arxa qapı deyil.

RU: better-sqlite3 выбрасывает SqliteError: attempt to write a readonly database. Записи идут через приложение, чтобы работали его правила, а база — слой проверки, а не чёрный ход.

EN: better-sqlite3 throws SqliteError: attempt to write a readonly database. Writes go through the app so its rules apply; the database is your verification layer, not a back door.

## s20  (~4:10)
Screen: Table: SQLite və Postgres

**AZ:** Real işlərdə Postgres, MySQL və ya SQL Server olur. Şablon dəyişmir: qoşul, parametrləşdirilmiş sorğu, yoxla, bağla. Yalnız sürücü və bağlantı dəyişir.

Say: Real işlərdə Postqres, may es kyu el, və ya es kyu el Server olur. Şablon dəyişmir: qoşul, parametrləşdirilmiş sorğu, yoxla, bağla. Yalnız sürücü və bağlantı dəyişir.

RU: В реальной работе встречаются Postgres, MySQL или SQL Server. Шаблон не меняется: подключись, параметризованный запрос, проверь, закрой. Меняются только драйвер и подключение.

EN: Real jobs use Postgres, MySQL or SQL Server. The pattern stays the same: connect, parameterized query, assert, close. Only the driver and the connection change.

## s21  (~4:23)
Screen: Code: pg-order-check.js (held)

**AZ:** Budur eyni sifariş yoxlaması pg ilə. Kimlik məlumatları DATABASE_URL mühit dəyişənindən gəlir, yer-tutucu isə nömrələnmişdir: sual işarəsi yox, $1. Postgres-i Docker-də işlətmək lazımdır, ona görə bunu kod kimi göstəririk.

Say: Budur eyni sifariş yoxlaması pi ci ilə. Kimlik məlumatları deytəbeyz yu ar el mühit dəyişənindən gəlir, yer-tutucu isə nömrələnmişdir: sual işarəsi yox, dollar bir. Postqresi Dokərdə işlətmək lazımdır, ona görə bunu kod kimi göstəririk.

RU: Вот та же проверка заказа на pg. Учётные данные берутся из переменной окружения DATABASE_URL, а плейсхолдер нумерованный: не «?», а $1. Для Postgres нужен Docker, поэтому показываем это как код.

EN: Here's the same order check with pg. Credentials come from the DATABASE_URL environment variable, and the placeholder is numbered: $1 instead of a question mark. Postgres needs Docker, so we show this as code.

## s22  (~4:42)
Screen: Code: pg-order-check.js (held)

**AZ:** İkinci fərq: pg NUMERIC sütununu sətir kimi qaytarır ki, səssiz float yuvarlaqlaşması olmasın. Ona görə müqayisədən əvvəl onu parseFloat-a bükürük. SQL və məntiq isə toxunulmadan keçir.

Say: İkinci fərq: pi ci nyumerik sütununu sətir kimi qaytarır ki, səssiz flout yuvarlaqlaşması olmasın. Ona görə müqayisədən əvvəl onu pars flouta bükürük. es kyu el və məntiq isə toxunulmadan keçir.

RU: Второе отличие: pg возвращает столбец NUMERIC строкой, чтобы не было тихого округления float. Поэтому перед сравнением оборачиваем его в parseFloat. А SQL и логика переходят без изменений.

EN: The second difference: pg returns a NUMERIC column as a string to avoid silent float rounding. So we wrap it in parseFloat before comparing. The SQL and the logic carry over untouched.

## s23  (~4:57)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: 201 qəbul edildi deyir, baza sətri isə saxlandı deyir. Bağlantını yalnız-oxu aç, dəyərləri parametr kimi ötür, API ilə hazırla, bazaya qarşı yoxla. Postgres-də yalnız sürücü dəyişir.

Say: Xülasə: iki yüz bir, qəbul edildi deyir, baza sətri isə saxlandı deyir. Bağlantını yalnız-oxu aç, dəyərləri parametr kimi ötür, ey pi ay ilə hazırla, bazaya qarşı yoxla. Postqresdə yalnız sürücü dəyişir.

RU: Итог: 201 говорит «принято», а строка в базе — «сохранено». Открывай соединение только для чтения, передавай значения параметрами, готовь через API, проверяй по базе. В Postgres меняется только драйвер.

EN: Summary: 201 says accepted; the database row says saved. Open the connection read-only, pass values as parameters, arrange through the API, assert against the database. With Postgres only the driver changes.

## s24  (~5:14)
Screen: Title card: Növbəti: öz layihən

**AZ:** Saytdakı tapşırıqları yekun layihənə əlavə et. İndi testin bütün yığınını əhatə edirsən: cavab, UI və qeyd. Kursu bitirdin, təbriklər!

Say: Saytdakı tapşırıqları yekun layihənə əlavə et. İndi testin bütün yığınını əhatə edirsən: cavab, yu ay və qeyd. Kursu bitirdin, təbriklər!

RU: Добавь задания с сайта в свой итоговый проект. Теперь ты покрываешь весь стек тестирования: ответ, UI и запись. Курс пройден, поздравляю!

EN: Add the exercises from the site to your capstone. You now cover the whole testing stack: the response, the UI and the record. You've finished the course, congratulations!
