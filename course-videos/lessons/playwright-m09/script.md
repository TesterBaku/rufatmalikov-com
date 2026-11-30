# Playwright Kursu, Modul 9: API testi və şəbəkə

Lesson page: https://rufatmalikov.com/az/course/module-9/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 5:43 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 9: API testi və şəbəkə

**AZ:** Salam! Playwright kursunun doqquzuncu moduluna xoş gəldin. Bu dərsdə brauzerdən uzaqlaşıb birbaşa backend-i test edəcəyik, sonra hər iki dünyanı birləşdirəcəyik.

Say: Salam! Pleyrayt kursunun doqquzuncu moduluna xoş gəldin. Bu dərsdə brauzerdən uzaqlaşıb, birbaşa bekendi test edəcəyik, sonra hər iki dünyanı birləşdirəcəyik.

RU: Привет! Добро пожаловать в девятый модуль курса Playwright. В этом уроке отойдём от браузера и будем тестировать бэкенд напрямую, а потом объединим оба мира.

EN: Hi! Welcome to the ninth module of the Playwright course. In this lesson we step away from the browser and test the backend directly, then combine both worlds.

## s02  (~0:12)
Screen: Bullet list: Bu dərsdə

**AZ:** Əvvəlcə request fixture-u ilə API sorğuları yazacağıq, sonra API ilə UI-ı bir testdə birləşdirəcəyik. Sonda testin içindən şəbəkəni ələ keçirməyi öyrənəcəyik.

Say: Əvvəlcə rikvest fiksçəru ilə ey pi ay sorğuları yazacağıq, sonra ey pi ay ilə yu ay-ı bir testdə birləşdirəcəyik. Sonda testin içindən şəbəkəni ələ keçirməyi öyrənəcəyik.

RU: Сначала напишем API-запросы через фикстуру request, потом объединим API и UI в одном тесте. В конце научимся перехватывать сеть прямо из теста.

EN: First we'll write API requests with the request fixture, then combine API and UI in one test. At the end we'll learn to intercept the network from inside a test.

## s03  (~0:26)
Screen: Bullet list: API testinin üstünlükləri

**AZ:** UI testləri dəyərlidir, amma yavaşdır: bir login və yaratma əməliyyatı bir neçə saniyə çəkə bilər. HTTP ilə eyni iş iki yüz millisaniyədən az çəkir. Peşəkar nümunə: datanı API ilə qur, brauzerdə yoxla.

Say: yu ay testləri dəyərlidir, amma yavaşdır: bir login və yaratma əməliyyatı bir neçə saniyə çəkə bilər. eyç ti ti pi ilə eyni iş iki yüz millisaniyədən az çəkir. Peşəkar nümunə: datanı ey pi ay ilə qur, brauzerdə yoxla.

RU: UI-тесты ценны, но медленны: один логин и создание могут занять несколько секунд. Через HTTP то же самое занимает меньше двухсот миллисекунд. Профессиональный подход: готовь данные через API, проверяй в браузере.

EN: UI tests are valuable but slow: a single login plus create can take several seconds. Over HTTP the same work takes under two hundred milliseconds. The professional pattern: set up data through the API, verify in the browser.

## s04  (~0:43)
Screen: Table: APIRequestContext metodları

**AZ:** İstənilən testdə request-i arqumentdə alırsan. Bu, Playwright-ın daxili HTTP müştərisidir və hər HTTP verb üçün bir metodu var. Konfiqurasiyada baseURL qursan, testdə yalnız /api/products yazmaq kifayətdir.

Say: İstənilən testdə rikvesti arqumentdə alırsan. Bu, Pleyraytın daxili eyç ti ti pi müştərisidir, və hər eyç ti ti pi vörb üçün bir metodu var. Konfiqurasiyada beys yu-ar-el qursan, testdə yalnız slaş ey-pi-ay slaş prodakts yazmaq kifayətdir.

RU: В любом тесте request получаешь из аргументов. Это встроенный HTTP-клиент Playwright, у него есть метод на каждый HTTP-глагол. Если в конфигурации задан baseURL, в тесте достаточно писать /api/products.

EN: In any test you get request from the arguments. It's Playwright's built-in HTTP client, with one method per HTTP verb. With baseURL set in the config, writing just /api/products in the test is enough.

## s05  (~1:02)
Screen: Code: tests/api/get.spec.ts (typed)

**AZ:** GET məlumatı oxuyur. Statusun 200 olduğunu, sonra cavabın JSON gövdəsinin boş olmayan massiv olduğunu yoxlayırıq.

Say: get məlumatı oxuyur. Statusun iki yüz olduğunu, sonra cavabın Ceysən gövdəsinin boş olmayan massiv olduğunu yoxlayırıq.

RU: GET читает данные. Проверяем, что статус 200, а затем что JSON-тело ответа — непустой массив.

EN: GET reads data. We check that the status is 200, then that the JSON body is a non-empty array.

## s06  (~1:12)
Screen: Code: tests/api/post.spec.ts (typed)

**AZ:** POST məlumat yaradır. Gövdəni data parametrində veririk, Playwright Content-Type başlığını JSON kimi özü qoyur. Status 201 olmalı və cavabda yeni id olmalıdır.

Say: poust məlumat yaradır. Gövdəni deyta parametrində veririk, Pleyrayt kontent tayp başlığını Ceysən kimi özü qoyur. Status iki yüz bir olmalı, və cavabda yeni ay-di olmalıdır.

RU: POST создаёт данные. Тело передаём в параметре data, а заголовок Content-Type JSON Playwright ставит сам. Статус должен быть 201, а в ответе — новый id.

EN: POST creates data. We pass the body in the data option and Playwright sets the JSON Content-Type header itself. The status should be 201 and the response should carry a new id.

## s07  (~1:26)
Screen: Code: tests/api/put.spec.ts (held)

**AZ:** PUT üçün əvvəlcə yeniləyəcəyimiz məhsulu yaradırıq və qaytarılan id-ni saxlayırıq. Sonra həmin id ilə adı və qiyməti yeniləyirik və yeni gövdəni yoxlayırıq.

Say: put üçün, əvvəlcə yeniləyəcəyimiz məhsulu yaradırıq, və qaytarılan ay-di-ni saxlayırıq. Sonra həmin ay-di ilə adı və qiyməti yeniləyirik, və yeni gövdəni yoxlayırıq.

RU: Для PUT сначала создаём товар, который будем обновлять, и сохраняем вернувшийся id. Затем по этому id обновляем имя и цену и проверяем новое тело.

EN: For PUT we first create the product we'll update and keep the returned id. Then we update the name and price by that id and check the new body.

## s08  (~1:39)
Screen: Code: tests/api/delete.spec.ts (typed)

**AZ:** DELETE də eyni zəncirdir: yarat, id-ni saxla, sil. Cavab təsdiq mesajı qaytarır. Yaratmadığın id-ni heç vaxt sabit kodlama.

Say: dilit də eyni zəncirdir: yarat, ay-di-ni saxla, sil. Cavab təsdiq mesajı qaytarır. Yaratmadığın ay-di-ni heç vaxt sabit kodlama.

RU: DELETE — та же цепочка: создать, сохранить id, удалить. Ответ возвращает сообщение-подтверждение. Никогда не прописывай id, который ты не создавал.

EN: DELETE is the same chain: create, keep the id, delete. The response returns a confirmation message. Never hard-code an id you didn't create.

## s09  (~1:50)
Screen: Terminal: outputs/api.txt

**AZ:** Dörd testin hamısı keçir və hər biri yetmiş millisaniyədən az çəkir. Brauzer açılmır, ona görə bu qədər sürətlidir.

Say: Dörd testin hamısı keçir, və hər biri yetmiş millisaniyədən az çəkir. Brauzer açılmır, ona görə bu qədər sürətlidir.

RU: Все четыре теста проходят, и каждый занимает меньше семидесяти миллисекунд. Браузер не открывается, поэтому так быстро.

EN: All four tests pass and each takes under seventy milliseconds. No browser opens, which is why it's so fast.

## s10  (~1:59)
Screen: Code: snippets/yoxlamalar.ts (typed)

**AZ:** Cavab obyektinin iki köməkçisi var: status və ok. ok istənilən 2xx statusu üçün doğrudur. JSON gövdədə isə sahələri yoxlayırıq.

Say: Cavab obyektinin iki köməkçisi var: steytəs və okey. okey, istənilən iki yüzlük status üçün doğrudur. Ceysən gövdədə isə sahələri yoxlayırıq.

RU: У объекта ответа два помощника: status и ok. ok истинен для любого статуса 2xx. А в JSON-теле проверяем поля.

EN: The response object has two helpers: status and ok. ok is true for any 2xx status. In the JSON body we check the fields.

## s11  (~2:11)
Screen: Code: snippets/yoxlamalar.ts (held)

**AZ:** Həmişə həm statusu, həm də gövdənin formasını test et: sınıq API 200 ilə içəridə xəta mesajı qaytara bilər. password sahəsinin olmamasını yoxlamaq isə ucuz təhlükəsizlik yoxlamasıdır.

Say: Həmişə həm statusu, həm də gövdənin formasını test et: sınıq ey pi ay iki yüz ilə, içəridə xəta mesajı qaytara bilər. pasvörd sahəsinin olmamasını yoxlamaq isə, ucuz təhlükəsizlik yoxlamasıdır.

RU: Всегда проверяй и статус, и форму тела: сломанный API может вернуть 200 с сообщением об ошибке внутри. А проверка отсутствия поля password — дешёвая проверка безопасности.

EN: Always test both the status and the shape of the body: a broken API can return 200 with an error message inside. Checking that password is absent is a cheap security check.

## s12  (~2:26)
Screen: Code: tests/hybrid.spec.ts (typed)

**AZ:** Ən güclü nümunə: vəziyyəti API ilə qururuq, brauzerdə yoxlayırıq. page və request eyni testdə işləyir və eyni kontekstdən gəlir, kukiləri və auth vəziyyətini paylaşır.

Say: Ən güclü nümunə: vəziyyəti ey pi ay ilə qururuq, brauzerdə yoxlayırıq. peyc və rikvest eyni testdə işləyir, eyni kontekstdən gəlir, kukiləri və auth vəziyyətini paylaşır.

RU: Самый сильный приём: готовим состояние через API, проверяем в браузере. page и request работают в одном тесте, приходят из одного контекста и делят куки и состояние авторизации.

EN: The most powerful pattern: set up state through the API, verify in the browser. page and request work in the same test, come from the same context and share cookies and auth state.

## s13  (~2:40)
Screen: Terminal: outputs/hybrid.txt

**AZ:** Test keçir: API ilə yaradılan E2E Vidget məhsullar səhifəsində görünür. API sürətlə quraşdırır, UI isə əsl yoxlamadır.

Say: Test keçir: ey pi ay ilə yaradılan i-tu-i vidcet, məhsullar səhifəsində görünür. ey pi ay sürətlə quraşdırır, yu ay isə əsl yoxlamadır.

RU: Тест проходит: созданный через API «E2E Vidget» виден на странице товаров. API быстро готовит данные, а UI — настоящая проверка.

EN: The test passes: the E2E Vidget created through the API shows up on the products page. The API sets things up fast; the UI is the real check.

## s14  (~2:51)
Screen: Code: snippets/block.spec.ts (typed)

**AZ:** page.route səhifənin sorğusunu serverə çatmadan ələ keçirir. Nümunə glob, tam URL və ya regex ola bilər. route.abort isə sorğunu atır: analytics, izləyiciləri və şəkilləri bloklamaq testləri sürətli və sabit edir.

Say: peyc raut, səhifənin sorğusunu serverə çatmadan ələ keçirir. Nümunə qlob, tam yu ar el, və ya recex ola bilər. raut əbort isə sorğunu atır: ənəlitiks, izləyiciləri və şəkilləri bloklamaq, testləri sürətli və sabit edir.

RU: page.route перехватывает запрос страницы до того, как он дойдёт до сервера. Шаблон может быть glob, полным URL или регулярным выражением. route.abort отбрасывает запрос: блокировка аналитики, трекеров и картинок делает тесты быстрыми и стабильными.

EN: page.route intercepts a page's request before it reaches the server. The pattern can be a glob, a full URL or a regex. route.abort drops the request: blocking analytics, trackers and images makes tests fast and stable.

## s15  (~3:08)
Screen: Code: snippets/mock.spec.ts (typed)

**AZ:** route.fulfill real cavabı saxta ilə əvəz edir. Statusu, contentType-ı, gövdəni və başlıqları özün idarə edirsən. Bu, UI-ı serverin heç vaxt qaytarmaya biləcəyi data ilə yoxlamaq üçün idealdır.

Say: raut fulfil, real cavabı saxta ilə əvəz edir. Statusu, kontent taypı, gövdəni və başlıqları özün idarə edirsən. Bu, yu ay-ı serverin heç vaxt qaytarmaya biləcəyi data ilə yoxlamaq üçün idealdır.

RU: route.fulfill подменяет настоящий ответ фальшивым. Ты сам управляешь статусом, contentType, телом и заголовками. Идеально, чтобы проверить UI на данных, которые сервер может никогда не вернуть.

EN: route.fulfill replaces the real response with a fake one. You control the status, contentType, body and headers. Ideal for driving the UI with data the server might never return.

## s16  (~3:24)
Screen: Code: snippets/modify.spec.ts (held)

**AZ:** Bəzən real sorğunun keçməsini, amma cavabın dəyişməsini istəyirsən. route.fetch ilə real cavabı alırıq, HTML mətnini oxuyub hər məhsul başlığına YENİ əlavə edirik və route.fulfill ilə brauzerə dəyişdirilmiş versiyanı veririk.

Say: Bəzən real sorğunun keçməsini, amma cavabın dəyişməsini istəyirsən. raut feç ilə real cavabı alırıq, eyç ti em el mətnini oxuyub hər məhsul başlığına YENİ əlavə edirik, və raut fulfil ilə brauzerə dəyişdirilmiş versiyanı veririk.

RU: Иногда нужно пропустить настоящий запрос, но изменить ответ. Через route.fetch получаем реальный ответ, читаем его HTML и добавляем к каждому заголовку товара пометку НОВОЕ, а через route.fulfill отдаём браузеру изменённую версию.

EN: Sometimes you want the real request to go through but change the response. We get the real response with route.fetch, read its HTML, add a NEW marker to every product title and give the browser the modified version with route.fulfill.

## s17  (~3:42)
Screen: Code: snippets/error-500.spec.ts (typed)

**AZ:** Server xətası üçün 500 statusunu fulfill edirik. Test mühitində real 500 xətasını etibarlı şəkildə yaratmaq mümkün deyil, ona görə xəta UI-ını belə yoxlayırıq.

Say: Server xətası üçün beş yüz statusunu raut fulfil ilə qaytarırıq. Test mühitində real beş yüz xətasını etibarlı şəkildə yaratmaq mümkün deyil, ona görə xəta yu ay-ını belə yoxlayırıq.

RU: Для ошибки сервера отдаём через fulfill статус 500. Надёжно вызвать настоящую ошибку 500 в тестовой среде нельзя, поэтому UI ошибки проверяем так.

EN: For a server error we fulfill a 500 status. You can't reliably trigger a real 500 in a test environment, so this is how we test the error UI.

## s18  (~3:56)
Screen: Code: snippets/slow.spec.ts (typed)

**AZ:** Yavaş şəbəkə üçün isə route.continue-dan əvvəl iki saniyə gözləyirik. TestMarket Lab-da yükləmə fırlanıcısı yoxdur, ona görə gecikmənin özünü ölçürük. Yükləmə vəziyyəti olan tətbiqdə həmin vəziyyəti yoxlayardın.

Say: Yavaş şəbəkə üçün isə, raut kəntinyu-dan əvvəl iki saniyə gözləyirik. Test Market Ləb-da yükləmə fırlanıcısı yoxdur, ona görə gecikmənin özünü ölçürük. Yükləmə vəziyyəti olan tətbiqdə, həmin vəziyyəti yoxlayardın.

RU: А для медленной сети ждём две секунды перед route.continue. В TestMarket Lab нет индикатора загрузки, поэтому измеряем саму задержку. В приложении с состоянием загрузки ты бы проверял это состояние.

EN: For a slow network we wait two seconds before route.continue. TestMarket Lab has no loading spinner, so we measure the delay itself. In an app with a loading state you would check that state.

## s19  (~4:13)
Screen: Code: tests/network/testmarket-mock.spec.ts (held)

**AZ:** İndi bunu TestMarket Lab-da sınayaq. Bu tətbiqdə məhsullar səhifəsi serverdə qurulur, brauzer API-ni ayrıca çağırmır. Brauzerin göndərdiyi yeganə sorğu HTML sənədi olan products-dır, ona görə məhz onu mock edirik.

Say: İndi bunu Test Market Ləb-da sınayaq. Bu tətbiqdə məhsullar səhifəsi serverdə qurulur, brauzer ey pi ay-ni ayrıca çağırmır. Brauzerin göndərdiyi yeganə sorğu, eyç ti em el sənədi olan prodəkts-dır, ona görə məhz onu mok edirik.

RU: Теперь попробуем это на TestMarket Lab. В этом приложении страница товаров собирается на сервере, браузер не вызывает API отдельно. Единственный запрос браузера — это HTML-документ products, поэтому мокаем именно его.

EN: Now let's try it on TestMarket Lab. In this app the products page is built on the server; the browser doesn't call the API separately. The only request the browser makes is the products HTML document, so that is the one we mock.

## s20  (~4:32)
Screen: Terminal: outputs/network.txt

**AZ:** Hər iki test keçir. Birincidə brauzer bizim mock cavabı gördü və real məhsullar yoxa çıxdı, ikincidə səhifə 500 statusu aldı. Hər iki sorğu serverə heç çatmadı.

Say: Hər iki test keçir. Birincidə brauzer bizim mok cavabı gördü, və real məhsullar yoxa çıxdı, ikincidə səhifə beş yüz statusu aldı. Hər iki sorğu serverə heç çatmadı.

RU: Оба теста проходят. В первом браузер увидел наш мок, и настоящие товары исчезли, во втором страница получила статус 500. Ни один из запросов так и не дошёл до сервера.

EN: Both tests pass. In the first the browser saw our mock response and the real products disappeared, in the second the page got a 500. Neither request ever reached the server.

## s21  (~4:45)
Screen: Screenshot: images/mock.png

**AZ:** Brauzerdə belə görünür: real məhsul siyahısının yerinə yalnız bizim Mock Məhsul.

Say: Brauzerdə belə görünür: real məhsul siyahısının yerinə, yalnız bizim mok məhsul.

RU: В браузере это выглядит так: вместо настоящего списка товаров — только наш «Mock Məhsul».

EN: In the browser it looks like this: instead of the real product list, only our Mock Məhsul.

## s22  (~4:51)
Screen: Code: snippets/wait-response.spec.ts (typed)

**AZ:** Müəyyən cavabın gəlməsini gözləmək üçün page.waitForResponse var. Predikat funksiyası ilə isə URL-i və statusu birlikdə uyğunlaşdıra bilərsən.

Say: Müəyyən cavabın gəlməsini gözləmək üçün, peyc veyt for rispons var. Predikat funksiyası ilə isə, yu ar el-i və statusu birlikdə uyğunlaşdıra bilərsən.

RU: Чтобы дождаться конкретного ответа, есть page.waitForResponse. А с функцией-предикатом можно сопоставлять URL и статус вместе.

EN: To wait for a specific response there's page.waitForResponse. With a predicate function you can match the URL and status together.

## s23  (~5:04)
Screen: Code: snippets/wait-response.spec.ts (held)

**AZ:** Vacib qayda: vədi sorğunu tətikləyən əməliyyatdan əvvəl qur. Sonra qursan, cavab artıq gəlib keçmiş ola bilər və test ilişib qalar.

Say: Vacib qayda: vədi, sorğunu tətikləyən əməliyyatdan əvvəl qur. Sonra qursan, cavab artıq gəlib keçmiş ola bilər, və test ilişib qalar.

RU: Важное правило: создавай промис до действия, которое вызывает запрос. Если создать его после, ответ может уже пройти, и тест зависнет.

EN: Key rule: set up the promise before the action that triggers the request. Set it up afterwards and the response may already be gone, leaving the test stuck.

## s24  (~5:14)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: datanı API ilə qur, brauzerdə yoxla. Yarat, id-ni saxla, sonra əməliyyat et. Həm statusu, həm gövdəni yoxla. Şəbəkə üçün abort, fulfill və fetch, cavab üçün isə əvvəlcə dinlə.

Say: Xülasə: datanı ey pi ay ilə qur, brauzerdə yoxla. Yarat, ay-di-ni saxla, sonra əməliyyat et. Həm statusu, həm gövdəni yoxla. Şəbəkə üçün raut əbort, raut fulfil və raut feç, cavab üçün isə əvvəlcə dinlə.

RU: Итог: готовь данные через API, проверяй в браузере. Создай, сохрани id, потом действуй. Проверяй и статус, и тело. Для сети — abort, fulfill и fetch, а ответ сначала начинай слушать.

EN: Summary: set up data through the API, verify in the browser. Create, keep the id, then act. Check both status and body. For the network use abort, fulfill and fetch, and for responses, start listening first.

## s25  (~5:31)
Screen: Title card: Növbəti: Modul 10

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda hər testdən əvvəl login etməyi dayandıracağıq və storageState ilə tanış olacağıq. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda hər testdən əvvəl login etməyi dayandıracağıq, və storic steyt ilə tanış olacağıq. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле перестанем логиниться перед каждым тестом и познакомимся со storageState. До встречи!

EN: Do the exercises on the site. In the next module we'll stop logging in before every test and meet storageState. See you!
