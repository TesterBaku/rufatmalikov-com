# Python for SDETs, Modul 3: requests ilə API testi

Lesson page: https://rufatmalikov.com/az/python-sdet/module-3/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 5:32 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 3: requests ilə API testi

**AZ:** Salam! Python for SDETs kursunun üçüncü moduluna xoş gəldin. Bu dərsdə requests ilə real REST API-ni başdan-sona test edəcəyik.

Say: Salam! Paytan for Es-Di-İ-Tiz kursunun üçüncü moduluna xoş gəldin. Bu dərsdə rikvests ilə real rest ey pi ayni başdan-sona test edəcəyik.

RU: Привет! Добро пожаловать в третий модуль курса Python for SDETs. В этом уроке протестируем настоящий REST API от начала до конца с помощью requests.

EN: Hi! Welcome to the third module of Python for SDETs. In this lesson we'll test a real REST API end to end with requests.

## s02  (~0:11)
Screen: Bullet list: Bu dərsdə

**AZ:** İndiyə qədər əsasən GET ilə oxumuşuq. Əsl API testi bütün səthi işlədir: məhsul əlavə etmək, yeniləmək, silmək, sifariş vermək. Sonda bir testdə tam həyat dövrünü yazacağıq.

Say: İndiyə qədər əsasən get ilə oxumuşuq. Əsl ey pi ay testi bütün səthi işlədir: məhsul əlavə etmək, yeniləmək, silmək, sifariş vermək. Sonda bir testdə tam həyat dövrünü yazacağıq.

RU: До сих пор мы в основном читали через GET. Настоящее API-тестирование задействует всю поверхность: добавить товар, обновить, удалить, оформить заказ. В конце напишем полный жизненный цикл в одном тесте.

EN: So far we've mostly read with GET. Real API testing exercises the whole surface: adding a product, updating it, deleting it, placing an order. At the end we'll write the full lifecycle in one test.

## s03  (~0:25)
Screen: Screenshot: images/product-1.png

**AZ:** Brauzerdə /api/products/1 ünvanını açsaq, bir məhsulun JSON gövdəsini görürük: id, ad, qiymət, kateqoriya. Testlərimiz bunu kodla oxuyacaq.

Say: Brauzerdə ey pi ay prodakts bir ünvanını açsaq, bir məhsulun Ceysən gövdəsini görürük: ay-di, ad, qiymət, kateqoriya. Testlərimiz bunu kodla oxuyacaq.

RU: Если открыть в браузере /api/products/1, видим JSON-тело одного товара: id, имя, цену, категорию. Наши тесты будут читать это кодом.

EN: If we open /api/products/1 in the browser, we see one product's JSON body: id, name, price, category. Our tests will read this in code.

## s04  (~0:37)
Screen: Code: tests/test_response_anatomy.py (held)

**AZ:** Hər requests çağırışı Response obyekti qaytarır. Onun dörd atributu assert edəcəyin demək olar hər şeyi daşıyır.

Say: Hər rikvests çağırışı, rispons obyekti qaytarır. Onun dörd atributu, əsört edəcəyin demək olar hər şeyi daşıyır.

RU: Каждый вызов requests возвращает объект Response. Четыре его атрибута несут почти всё, что ты будешь проверять.

EN: Every requests call returns a Response object. Four of its attributes carry almost everything you'll assert on.

## s05  (~0:46)
Screen: Table: Response: dörd atribut

**AZ:** status_code tam statusdur. ok 400-dən aşağı istənilən status üçün True olur. headers cavab başlıqlarıdır, json isə gövdəni Python dict və ya list-ə çevirir.

Say: steytəs koud, tam statusdur. okey, dörd yüzdən aşağı istənilən status üçün tru olur. hedərz, cavab başlıqlarıdır, ceysən isə gövdəni Paytan dikt və ya listə çevirir.

RU: status_code — полный статус. ok равен True для любого статуса ниже 400. headers — заголовки ответа, а json превращает тело в Python dict или list.

EN: status_code is the full status. ok is True for any status below 400. headers are the response headers, and json turns the body into a Python dict or list.

## s06  (~1:00)
Screen: Terminal: outputs/anatomy.txt

**AZ:** Test keçir: birinci məhsul Wireless Mouse-dur. Əksər API assert-ləri iki şeydir: düzgün status və düzgün gövdə forması.

Say: Test keçir: birinci məhsul vayrləs mausdur. Əksər ey pi ay əsörtləri iki şeydir: düzgün status, və düzgün gövdə forması.

RU: Тест проходит: первый товар — Wireless Mouse. Большинство API-проверок — это две вещи: правильный статус и правильная форма тела.

EN: The test passes: the first product is Wireless Mouse. Most API asserts come down to two things: the right status and the right body shape.

## s07  (~1:09)
Screen: Code: tests/test_get.py (held)

**AZ:** GET oxuyur. Kolleksiya endpoint-i list, id ilə endpoint isə tək obyekt qaytarır. Filtrləri params ilə ötür, sorğu sətrini heç vaxt əllə qurma.

Say: get oxuyur. Kolleksiya endpoynti list, ay-di ilə endpoynt isə tək obyekt qaytarır. Filtrləri pərəmz ilə ötür, sorğu sətrini heç vaxt əllə qurma.

RU: GET читает. Эндпоинт коллекции возвращает список, а эндпоинт с id — один объект. Фильтры передавай через params, никогда не собирай строку запроса вручную.

EN: GET reads. A collection endpoint returns a list, an endpoint with an id returns a single object. Pass filters with params; never build the query string by hand.

## s08  (~1:21)
Screen: Terminal: outputs/get.txt

**AZ:** Üç GET testi keçir: kolleksiya, tək resurs və sorğu parametrləri ilə filtr.

Say: Üç get testi keçir: kolleksiya, tək resurs, və sorğu parametrləri ilə filtr.

RU: Три GET-теста проходят: коллекция, один ресурс и фильтр через параметры запроса.

EN: Three GET tests pass: the collection, a single resource, and a filter with query parameters.

## s09  (~1:28)
Screen: Code: tests/conftest.py (held)

**AZ:** Bundan sonra yazma nümunələri Modul 2-dəki conftest.py-dən reset_db, base_url və api istəyir. reset_db əvvəlcə yenidən səpir, ona görə təkrar icralar yaşıl qalır.

Say: Bundan sonra yazma nümunələri, ikinci moduldakı konftest nöqtə paydən riset di bi, beyz yu ar el və ey pi ay istəyir. riset di bi əvvəlcə yenidən səpir, ona görə təkrar icralar yaşıl qalır.

RU: Дальше примеры с записью запрашивают reset_db, base_url и api из conftest.py модуля 2. reset_db сначала заново наполняет данные, поэтому повторные запуски остаются зелёными.

EN: From here on, the write examples request reset_db, base_url and api from Module 2's conftest.py. reset_db reseeds first, so reruns stay green.

## s10  (~1:43)
Screen: Code: tests/test_post.py (typed)

**AZ:** POST yeni resurs yaratmaq üçün gövdə göndərir. Dict-i json= arqumentinə ötür: requests gövdəni serializasiya edir və Content-Type başlığını özü qoyur.

Say: poust, yeni resurs yaratmaq üçün gövdə göndərir. dikti ceysən arqumentinə ötür: rikvests gövdəni serializasiya edir, və kontent tayp başlığını özü qoyur.

RU: POST отправляет тело, чтобы создать новый ресурс. Передай dict в аргумент json=: requests сериализует тело и сам ставит заголовок Content-Type.

EN: POST sends a body to create a new resource. Pass a dict to json=: requests serializes the body and sets the Content-Type header for you.

## s11  (~1:55)
Screen: Code: tests/test_post.py (held)

**AZ:** Uğurlu POST 201 Created qaytarır, TestMarket Lab isə yeni qeydi server-təyinatlı id ilə geri əks etdirir. Statusu da, göndərdiyimizin geri gəldiyini də assert edirik.

Say: Uğurlu poust, iki yüz bir kriyeytid qaytarır, Test Market Ləb isə yeni qeydi, serverin verdiyi ay-di ilə geri əks etdirir. Statusu da, göndərdiyimizin geri gəldiyini də, əsört edirik.

RU: Успешный POST возвращает 201 Created, а TestMarket Lab отдаёт новую запись с id, назначенным сервером. Проверяем и статус, и то, что вернулось отправленное.

EN: A successful POST returns 201 Created, and TestMarket Lab echoes the new record with a server-assigned id. We assert the status and that what we sent comes back.

## s12  (~2:10)
Screen: Table: json= yoxsa data=?

**AZ:** json= JSON gövdəsi göndərir. data= isə form-kodlaşdırılmış gövdə göndərir, fərqli Content-Type ilə. Bu API JSON gözləyir, ona görə kurs boyunca json= işlət.

Say: ceysən bərabərdir, Ceysən gövdəsi göndərir. deyta bərabərdir isə, form-kodlaşdırılmış gövdə göndərir, fərqli kontent tayp ilə. Bu ey pi ay Ceysən gözləyir, ona görə kurs boyunca ceysən bərabərdir işlət.

RU: json= отправляет JSON-тело. А data= отправляет тело в виде формы, с другим Content-Type. Этот API ждёт JSON, поэтому на всём курсе используй json=.

EN: json= sends a JSON body. data= sends a form-encoded body instead, with a different Content-Type. This API expects JSON, so use json= throughout the course.

## s13  (~2:26)
Screen: Code: tests/test_orders.py (held)

**AZ:** Daha zəngin POST: sifariş vermək. Biz maddələri göndəririk, total-ı isə server hesablayır. Total float-dur, ona görə Modul 1-dəki kimi pytest.approx ilə müqayisə edirik.

Say: Daha zəngin poust: sifariş vermək. Biz maddələri göndəririk, toutlı isə server hesablayır. toutl floutdur, ona görə birinci moduldakı kimi, Paytest əproks ilə müqayisə edirik.

RU: POST посложнее: оформить заказ. Мы отправляем позиции, а total считает сервер. total — это float, поэтому, как в модуле 1, сравниваем через pytest.approx.

EN: A richer POST: placing an order. We send the items, and the server computes the total. The total is a float, so, as in Module 1, we compare with pytest.approx.

## s14  (~2:40)
Screen: Terminal: outputs/post.txt

**AZ:** Hər iki test keçir: məhsul yaradıldı, sifarişin total-ı da server tərəfində düzgün hesablandı.

Say: Hər iki test keçir: məhsul yaradıldı, sifarişin toutlı da, server tərəfində düzgün hesablandı.

RU: Оба теста проходят: товар создан, и total заказа правильно посчитан на сервере.

EN: Both tests pass: the product was created, and the order total was computed correctly on the server.

## s15  (~2:48)
Screen: Code: tests/test_put.py (held)

**AZ:** PUT mövcud resursu yeniləyir. Test əvvəlcə öz məhsulunu yaradır, id-sini tutur, sonra dəyişən sahələri göndərir. Uğur 200-dür və cavab yenilənmiş qeydi göstərir.

Say: put mövcud resursu yeniləyir. Test əvvəlcə öz məhsulunu yaradır, ay-disini tutur, sonra dəyişən sahələri göndərir. Uğur iki yüzdür, və cavab yenilənmiş qeydi göstərir.

RU: PUT обновляет существующий ресурс. Тест сначала создаёт свой товар, берёт его id, потом отправляет изменённые поля. Успех — 200, и в ответе обновлённая запись.

EN: PUT updates an existing resource. The test first creates its own product, grabs its id, then sends the changed fields. Success is 200, and the response shows the updated record.

## s16  (~3:01)
Screen: Code: tests/test_delete.py (held)

**AZ:** DELETE resursu silir və TestMarket Lab 200 qaytarır. Amma işlədiyinin əsl sübutu odur ki, sonrakı GET artıq 404 qaytarır.

Say: dilit resursu silir, və Test Market Ləb iki yüz qaytarır. Amma işlədiyinin əsl sübutu odur ki, sonrakı get artıq dörd yüz dörd qaytarır.

RU: DELETE удаляет ресурс, и TestMarket Lab возвращает 200. Но настоящее доказательство — последующий GET уже возвращает 404.

EN: DELETE removes the resource, and TestMarket Lab returns 200. But the real proof is that a follow-up GET now returns 404.

## s17  (~3:12)
Screen: Terminal: outputs/putdel.txt

**AZ:** Hər iki test keçir. Yadda saxla: yalnız silmə statusuna güvənmə, təsiri sonrakı GET ilə sübut et.

Say: Hər iki test keçir. Yadda saxla: yalnız silmə statusuna güvənmə, təsiri, sonrakı get ilə sübut et.

RU: Оба теста проходят. Запомни: не доверяй только статусу удаления, доказывай эффект последующим GET.

EN: Both tests pass. Remember: don't trust the delete status alone; prove the effect with a follow-up GET.

## s18  (~3:20)
Screen: Table: Hər felin uğur statusu

**AZ:** Hər felin yadda saxlamağa dəyər bir uğur statusu var: GET, PUT və DELETE 200 ilə, POST isə 201 ilə uğur qazanır.

Say: Hər felin yadda saxlamağa dəyər bir uğur statusu var: get, put və dilit iki yüz ilə, poust isə iki yüz bir ilə uğur qazanır.

RU: У каждого метода есть статус успеха, который стоит запомнить: GET, PUT и DELETE успешны с 200, а POST — с 201.

EN: Each verb has a success status worth remembering: GET, PUT and DELETE succeed with 200, POST with 201.

## s19  (~3:31)
Screen: Bullet list: requests 4xx-də xəta atmır

**AZ:** requests özü 4xx və ya 5xx-də heç vaxt xəta atmır: status_code sadəcə assert etdiyin verilədir. Uğursuzluqda sərt dayanmaq istəsən, raise_for_status çağır.

Say: rikvests özü, dörd yüzlük və ya beş yüzlük statuslarda heç vaxt xəta atmır: steytəs koud sadəcə əsört etdiyin verilədir. Uğursuzluqda sərt dayanmaq istəsən, reyz for steytəs çağır.

RU: Сам requests никогда не выбрасывает ошибку на 4xx или 5xx: status_code — это просто данные, которые ты проверяешь. Если нужна жёсткая остановка при ошибке, вызови raise_for_status.

EN: requests itself never raises on 4xx or 5xx: status_code is just data you assert on. If you want a hard stop on failure, call raise_for_status.

## s20  (~3:45)
Screen: Code: tests/test_headers.py (held)

**AZ:** Cavab başlıqlarını response.headers-dən oxu, öz başlıqlarını isə headers= ilə göndər. json= Content-Type-ı onsuz da qoyur, ona görə əllə yalnız Accept və ya sonralar auth token-ləri kimi şeyləri qoyursan.

Say: Cavab başlıqlarını rispons nöqtə hedərzdən oxu, öz başlıqlarını isə hedərz bərabərdir ilə göndər. ceysən bərabərdir, kontent taypı onsuz da qoyur, ona görə əllə yalnız əksept və ya sonralar os toukənləri kimi şeyləri qoyursan.

RU: Заголовки ответа читай из response.headers, а свои отправляй через headers=. json= и так ставит Content-Type, поэтому вручную ставишь только Accept или, позже, auth-токены.

EN: Read response headers from response.headers and send your own with headers=. json= already sets Content-Type, so you only set things like Accept, or auth tokens later, by hand.

## s21  (~4:03)
Screen: Terminal: outputs/headers.txt

**AZ:** Hər iki test keçir: cavabın Content-Type-ı JSON-dur, Accept başlığı ilə göndərdiyimiz sorğu da 200 qaytarır.

Say: Hər iki test keçir: cavabın kontent taypı Ceysəndur, əksept başlığı ilə göndərdiyimiz sorğu da, iki yüz qaytarır.

RU: Оба теста проходят: Content-Type ответа — JSON, а запрос с заголовком Accept возвращает 200.

EN: Both tests pass: the response Content-Type is JSON, and the request we sent with an Accept header returns 200.

## s22  (~4:12)
Screen: Code: tests/test_product_lifecycle.py (held)

**AZ:** İndi hamısını bir axında birləşdirək: yarat, oxu, yenilə, sil və getdiyini təsdiqlə. Yeni id-ni sabit kodlamırıq, POST cavabından tuturuq.

Say: İndi hamısını bir axında birləşdirək: yarat, oxu, yenilə, sil, və getdiyini təsdiqlə. Yeni ay-dini sabit kodlamırıq, poust cavabından tuturuq.

RU: Теперь соединим всё в один поток: создать, прочитать, обновить, удалить и убедиться, что ресурса нет. Новый id не хардкодим, а берём из ответа POST.

EN: Now let's combine it all in one flow: create, read, update, delete, and confirm it's gone. We don't hard-code the new id; we take it from the POST response.

## s23  (~4:24)
Screen: Code: tests/test_product_lifecycle.py (held)

**AZ:** Sonra eyni id ilə oxuyur, qiyməti yeniləyirik. Hər addımda həm statusu, həm də gövdəni yoxlayırıq.

Say: Sonra eyni ay-di ilə oxuyur, qiyməti yeniləyirik. Hər addımda həm statusu, həm də gövdəni yoxlayırıq.

RU: Затем читаем по тому же id и обновляем цену. На каждом шаге проверяем и статус, и тело.

EN: Then we read it by the same id and update the price. At every step we check both the status and the body.

## s24  (~4:32)
Screen: Code: tests/test_product_lifecycle.py (held)

**AZ:** Sonda silirik və GET-in 404 qaytardığını təsdiqləyirik. Test yaratdığını özü silir və sistemi tapdığı kimi qoyur.

Say: Sonda silirik, və getin dörd yüz dörd qaytardığını təsdiqləyirik. Test yaratdığını özü silir, və sistemi tapdığı kimi qoyur.

RU: В конце удаляем и убеждаемся, что GET возвращает 404. Тест сам удаляет то, что создал, и оставляет систему такой, какой нашёл.

EN: Finally we delete it and confirm that GET returns 404. The test cleans up what it created and leaves the system as it found it.

## s25  (~4:42)
Screen: Terminal: outputs/lifecycle.txt

**AZ:** Bir test, hər dörd fel, və keçir. Bu axın API test dəstlərinin onurğasıdır.

Say: Bir test, hər dörd fel, və keçir. Bu axın, ey pi ay test dəstlərinin onurğasıdır.

RU: Один тест, все четыре метода — и он проходит. Этот поток — позвоночник наборов API-тестов.

EN: One test, all four verbs, and it passes. This flow is the backbone of API test suites.

## s26  (~4:49)
Screen: Terminal: outputs/all.txt

**AZ:** Modulun bütün testlərini birlikdə işlədək: on bir test, hamısı yaşıl. reset_db sayəsində yenidən işlətsək də yaşıl qalacaq.

Say: Modulun bütün testlərini birlikdə işlədək: on bir test, hamısı yaşıl. riset di bi sayəsində, yenidən işlətsək də yaşıl qalacaq.

RU: Запустим все тесты модуля вместе: одиннадцать тестов, все зелёные. Благодаря reset_db они останутся зелёными и при повторном запуске.

EN: Let's run all the module's tests together: eleven tests, all green. Thanks to reset_db they'll stay green on a rerun too.

## s27  (~4:59)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: cavabda status, ok, başlıqlar və JSON gövdəsi var. POST 201, digərləri 200 ilə uğur qazanır. Gövdəni json= ilə, filtrləri params= ilə göndər, silməni isə sonrakı GET ilə sübut et.

Say: Xülasə: cavabda status, okey, başlıqlar və Ceysən gövdəsi var. poust iki yüz bir, digərləri iki yüz ilə uğur qazanır. Gövdəni ceysən bərabərdir ilə, filtrləri pərəmz ilə göndər, silməni isə sonrakı get ilə sübut et.

RU: Итог: в ответе есть статус, ok, заголовки и JSON-тело. POST успешен с 201, остальные — с 200. Тело отправляй через json=, фильтры — через params=, а удаление доказывай последующим GET.

EN: Summary: a response has the status, ok, headers and a JSON body. POST succeeds with 201, the others with 200. Send bodies with json=, filters with params=, and prove a delete with a follow-up GET.

## s28  (~5:17)
Screen: Title card: Növbəti: Modul 4

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda qəsdən 400, 401, 404 və 409 tətikləyib API-nin düzgün cür uğursuz olduğunu yoxlayacağıq. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda qəsdən dörd yüz, dörd yüz bir, dörd yüz dörd və dörd yüz doqquz tətikləyib, ey pi aynin düzgün cür uğursuz olduğunu yoxlayacağıq. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле нарочно вызовем 400, 401, 404 и 409 и проверим, что API падает правильно. До встречи!

EN: Do the exercises on the site. In the next module we'll trigger 400, 401, 404 and 409 on purpose and check that the API fails the right way. See you!
