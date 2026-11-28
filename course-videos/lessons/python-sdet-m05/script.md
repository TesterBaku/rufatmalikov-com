# Python for SDETs, Modul 5: Test datası quraşdırma və söküş

Lesson page: https://rufatmalikov.com/az/python-sdet/module-5/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 4:55 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 5: Test datası

**AZ:** Salam! Python for SDETs kursunun beşinci moduluna xoş gəldin. Bu dərsdə test datasını necə quracağımızı və necə söküləcəyini öyrənəcəyik.

Say: Salam! Paytan for Es-Di-İ-Tiz kursunun beşinci moduluna xoş gəldin. Bu dərsdə test datasını necə quracağımızı, və necə söküləcəyini öyrənəcəyik.

RU: Привет! Добро пожаловать в пятый модуль курса Python for SDETs. В этом уроке разберём, как готовить и убирать тестовые данные.

EN: Hi! Welcome to Module 5 of Python for SDETs. In this lesson we'll learn how to set up and tear down test data.

## s02  (~0:11)
Screen: Bullet list: Bu dərsdə

**AZ:** Test yalnız işlədiyi veriləni idarə edəndə etibarlıdır. Gəlin bazanı reset edək və hər testin ehtiyacı olan veriləni fixture-lərlə, API vasitəsilə quraq.

Say: Test yalnız işlədiyi veriləni idarə edəndə etibarlıdır. Gəlin bazanı riset edək, və hər testin ehtiyacı olan veriləni fiksçərlərlə, ey pi ay vasitəsilə quraq.

RU: Тест надёжен, только когда он управляет своими данными. Давай сбросим базу и будем создавать нужные каждому тесту данные фикстурами, через API.

EN: A test is only reliable when it controls the data it works with. Let's reset to a known baseline and build each test's data with fixtures, through the API.

## s03  (~0:24)
Screen: Code: tests/test_isolation_demo.py (typed)

**AZ:** Tutaq ki, bir test məhsul əlavə edir, növbəti test isə "15 məhsul var" deyə assert edir.

Say: Tutaq ki, bir test məhsul əlavə edir, növbəti test isə, on beş məhsul var, deyə əsört edir.

RU: Допустим, один тест добавляет товар, а следующий утверждает, что товаров 15.

EN: Say one test adds a product, and the next one asserts "there are 15 products".

## s04  (~0:32)
Screen: Terminal: outputs/iso_bad.txt

**AZ:** Bu sıra ilə işlədəndə ikinci test uğursuz olur: 16 məhsul var. Səbəb baq deyil, birinci testin qoyduğu verilən. Belə testlər klassik flaky dəstdir.

Say: Bu sıra ilə işlədəndə, ikinci test uğursuz olur: on altı məhsul var. Səbəb baq deyil, birinci testin qoyduğu verilən. Belə testlər klassik fleyki dəstdir.

RU: При таком порядке второй тест падает: товаров 16. Причина не баг, а данные, оставленные первым тестом. Такие тесты — классический flaky-набор.

EN: Run in this order, the second test fails: there are 16 products. Not because of a bug, but because the first test left data behind. That's the classic flaky suite.

## s05  (~0:44)
Screen: Bullet list: Müalicə: təcrid

**AZ:** Müalicə təcriddir: hər test məlum vəziyyətdən başlayır və öz verilənini qurur. Başqa testin qalıqlarından asılı olan test kövrəkdir.

Say: Müalicə təcriddir: hər test məlum vəziyyətdən başlayır, və öz verilənini qurur. Başqa testin qalıqlarından asılı olan test kövrəkdir.

RU: Лекарство — изоляция: каждый тест начинает с известного состояния и сам создаёт свои данные. Тест, зависящий от остатков другого теста, хрупок.

EN: The cure is isolation: every test starts from a known state and builds its own data. A test that depends on another test's leftovers is fragile.

## s06  (~0:55)
Screen: Code: tests/conftest.py (held)

**AZ:** conftest.py-də Modul 2-dən tanış fixture-lər var: base_url tətbiqin ünvanını, api isə requests sessiyasını verir.

Say: konftest faylında Modul ikidən tanış fiksçərlər var: beyz yu ar el tətbiqin ünvanını, ey pi ay isə rikvests sessiyasını verir.

RU: В conftest.py знакомые по модулю 2 фикстуры: base_url даёт адрес приложения, а api — сессию requests.

EN: conftest.py has the fixtures you know from Module 2: base_url gives the app's address, and api gives a requests session.

## s07  (~1:05)
Screen: Code: tests/conftest.py (held)

**AZ:** reset_db isə /api/reset-ə POST edir və bazanı 15 məhsullu başlanğıc vəziyyətinə yenidən səpir. Təmiz vərəqə lazım olan test onu istəyir.

Say: riset di bi isə, ey pi ay riset ünvanına poust edir, və bazanı on beş məhsullu başlanğıc vəziyyətinə yenidən səpir. Təmiz vərəqə lazım olan test onu istəyir.

RU: А reset_db делает POST на /api/reset и заново наполняет базу исходными 15 товарами. Тест, которому нужен чистый лист, запрашивает её.

EN: reset_db POSTs to /api/reset and re-seeds the database to its 15-product starting state. A test that needs a clean slate requests it.

## s08  (~1:18)
Screen: Code: tests/test_isolated.py (typed)

**AZ:** Eyni iki test, bir fərqlə: sayan test indi reset_db istəyir. Beləcə o, həmişə 15 məhsullu seed-dən başlayır.

Say: Eyni iki test, bir fərqlə: sayan test indi riset di bi istəyir. Beləcə o, həmişə on beş məhsullu siddən başlayır.

RU: Те же два теста, с одним отличием: считающий тест теперь запрашивает reset_db. Так он всегда начинает с исходных 15 товаров.

EN: The same two tests, with one difference: the counting test now requests reset_db, so it always starts from the 15-product seed.

## s09  (~1:27)
Screen: Terminal: outputs/iso_ok.txt

**AZ:** İndi hər iki test keçir, sıra nə olursa olsun. Əlavə edən test nə qoysa da, reset onu silir.

Say: İndi hər iki test keçir, sıra nə olursa olsun. Əlavə edən test nə qoysa da, riset onu silir.

RU: Теперь оба теста проходят в любом порядке. Что бы ни добавил первый тест, сброс это стирает.

EN: Now both tests pass, whatever the order. Whatever the adding test leaves behind, the reset wipes it.

## s10  (~1:35)
Screen: Table: reset_db: opt-in və ya autouse

**AZ:** Hər testi təcrid etmək istəsən, fixture-i autouse=True et, pytest onu hər testdən əvvəl özü işlədəcək. Bir az sürət itirirsən, amma heç bir test başqasının verilənini görmür.

Say: Hər testi təcrid etmək istəsən, fiksçəri oto yuz bərabərdir tru et, Paytest onu hər testdən əvvəl özü işlədəcək. Bir az sürət itirirsən, amma heç bir test başqasının verilənini görmür.

RU: Если хочешь изолировать каждый тест, сделай фикстуру autouse=True, и pytest сам запустит её перед каждым тестом. Теряешь немного скорости, но ни один тест не видит чужих данных.

EN: To isolate every test, make the fixture autouse=True and pytest runs it before each test automatically. You trade a little speed, but no test can see another's data.

## s11  (~1:49)
Screen: Table: Hazırlıq: UI və ya API

**AZ:** Sifarişin totalını yoxlamaq üçün UI-dən klikləyə bilərsən, amma bu yavaşdır və UI dəyişəndə sınır. Peşəkar yol vəziyyəti birbaşa API ilə POST edib qurmaqdır.

Say: Sifarişin totalını yoxlamaq üçün yu ay-dan klikləyə bilərsən, amma bu yavaşdır, və yu ay dəyişəndə sınır. Peşəkar yol, vəziyyəti birbaşa ey pi ay ilə poust edib qurmaqdır.

RU: Чтобы проверить сумму заказа, можно прокликать UI, но это медленно и ломается, когда меняется интерфейс. Профессиональный путь — создать состояние напрямую через API POST-запросом.

EN: To test an order's total you could click through the UI, but that's slow and breaks when the UI changes. The professional pattern is to build the state directly with an API POST.

## s12  (~2:03)
Screen: Code: tests/test_arrange_via_api.py (held)

**AZ:** Hazırlıq hissəsi: klik yoxdur, sifarişi birbaşa /api/orders-ə POST edirik. Bir nömrəli məhsuldan, Wireless Mouse-dan, iki ədəd.

Say: Hazırlıq hissəsi: klik yoxdur, sifarişi birbaşa ey pi ay ordərz ünvanına poust edirik. Bir nömrəli məhsuldan, vayrləs mausdan, iki ədəd.

RU: Подготовка: никаких кликов, заказ сразу отправляем POST на /api/orders. Товар номер один, Wireless Mouse, две штуки.

EN: The arrange step: no clicking, we POST the order straight to /api/orders. Product number one, the Wireless Mouse, two of them.

## s13  (~2:14)
Screen: Code: tests/test_arrange_via_api.py (held)

**AZ:** Sonra sifarişləri oxuyuruq və totalı 29.99 vur 2 olan sifarişin olduğunu assert edirik. Total hesablanmış float-dır, ona görə pytest.approx.

Say: Sonra sifarişləri oxuyuruq, və totalı iyirmi doqquz doxsan doqquz vur iki olan sifarişin olduğunu əsört edirik. Total hesablanmış floutdur, ona görə Paytest əproks.

RU: Потом читаем заказы и утверждаем, что есть заказ с суммой 29.99 умножить на 2. Сумма — вычисленный float, поэтому pytest.approx.

EN: Then we read the orders and assert there's one with a total of 29.99 times 2. The total is a computed float, so pytest.approx.

## s14  (~2:28)
Screen: Terminal: outputs/arrange.txt

**AZ:** Test keçir. API quraşdırması sürətlidir və dəqiqdir: istədiyin vəziyyəti qurursan, artıq heç nə yox. UI-ni əslində test etdiyin şey üçün saxla.

Say: Test keçir. ey pi ay quraşdırması sürətlidir, və dəqiqdir: istədiyin vəziyyəti qurursan, artıq heç nə yox. yu ay-nı, əslində test etdiyin şey üçün saxla.

RU: Тест проходит. Настройка через API быстрая и точная: создаёшь ровно нужное состояние, ничего лишнего. UI оставь для того, что действительно тестируешь.

EN: The test passes. API setup is fast and exact: you build exactly the state you want, nothing more. Save the UI for what you're actually testing.

## s15  (~2:40)
Screen: Code: tests/conftest.py (held)

**AZ:** Bir neçə test "işləmək üçün bir məhsul" istəyəndə, o quraşdırmanı fixture-ə köçür. product fixture-i məhsul qurur və onun verilənini qaytarır.

Say: Bir neçə test, işləmək üçün bir məhsul istəyəndə, o quraşdırmanı fiksçərə köçür. prodəkt fiksçəri məhsul qurur, və onun verilənini qaytarır.

RU: Когда нескольким тестам нужен «товар для работы», вынеси эту настройку в фикстуру. Фикстура product создаёт товар и возвращает его данные.

EN: When several tests need "a product to work with", move that setup into a fixture. The product fixture creates one and returns its data.

## s16  (~2:51)
Screen: Code: tests/test_uses_product.py (typed)

**AZ:** Test yalnız product istəyir, reset_db-ni birbaşa istəmir. product ondan asılı olduğu üçün reset özü içəri çəkilir.

Say: Test yalnız prodəkt istəyir, riset di bini birbaşa istəmir. prodəkt ondan asılı olduğu üçün, riset özü içəri çəkilir.

RU: Тест запрашивает только product, а не reset_db напрямую. Так как product зависит от неё, сброс подтягивается сам.

EN: The test only requests product, never reset_db directly. Because product depends on it, the reset is pulled in automatically.

## s17  (~3:01)
Screen: Terminal: outputs/product.txt

**AZ:** --setup-show sıranı göstərir: əvvəlcə reset_db, sonra product. Asılılıq onları düzgün sıralayır, reset həmişə məhsuldan əvvəl işləyir.

Say: tire tire setap şou sıranı göstərir: əvvəlcə riset di bi, sonra prodəkt. Asılılıq onları düzgün sıralayır, riset həmişə məhsuldan əvvəl işləyir.

RU: --setup-show показывает порядок: сначала reset_db, потом product. Зависимость упорядочивает их правильно, сброс всегда идёт до товара.

EN: --setup-show shows the order: reset_db first, then product. The dependency orders them correctly; the reset always runs before the product.

## s18  (~3:13)
Screen: Code: tests/conftest.py (held)

**AZ:** Sadə fixture bir şey qurur. Test bir neçəsinə ehtiyac duyanda factory qaytar: testin istədiyi qədər çağırdığı kiçik funksiya.

Say: Sadə fiksçər bir şey qurur. Test bir neçəsinə ehtiyac duyanda, fektori qaytar: testin istədiyi qədər çağırdığı kiçik funksiya.

RU: Простая фикстура создаёт одну вещь. Когда тесту нужно несколько, верни фабрику: маленькую функцию, которую тест вызывает сколько угодно раз.

EN: A plain fixture builds one thing. When a test needs several, return a factory: a small function the test calls as many times as it likes.

## s19  (~3:23)
Screen: Code: tests/conftest.py (held)

**AZ:** Hər çağırışda sayğac artır, ona görə adlar Widget 1, Widget 2 olur və toqquşmur. overrides ilə çağıran istədiyi sahəni dəyişə bilər.

Say: Hər çağırışda sayğac artır, ona görə adlar vicit bir, vicit iki olur, və toqquşmur. ouvərraydz ilə, çağıran istədiyi sahəni dəyişə bilər.

RU: При каждом вызове счётчик растёт, поэтому имена Widget 1, Widget 2 и не конфликтуют. Через overrides вызывающий может изменить любое поле.

EN: The counter goes up on every call, so the names are Widget 1, Widget 2 and never collide. With overrides the caller can change any field.

## s20  (~3:34)
Screen: Code: tests/test_factory.py (typed)

**AZ:** Test factory-ni iki dəfə çağırır, ikincisində qiyməti dəyişir. Sonra id-lərin fərqli olduğunu və qiymətin 49.99 olduğunu assert edir.

Say: Test fektorini iki dəfə çağırır, ikincisində qiyməti dəyişir. Sonra ay-dilərin fərqli olduğunu, və qiymətin qırx doqquz doxsan doqquz olduğunu əsört edir.

RU: Тест вызывает фабрику дважды, во второй раз меняя цену. Потом утверждает, что id разные, а цена 49.99.

EN: The test calls the factory twice, changing the price the second time. Then it asserts the ids differ and the price is 49.99.

## s21  (~3:46)
Screen: Terminal: outputs/factory.txt

**AZ:** Keçir. make_product funksiya qaytardığı üçün neçə məhsulun olacağını və necə görünəcəyini test özü idarə edir.

Say: Keçir. meyk prodəkt funksiya qaytardığı üçün, neçə məhsulun olacağını və necə görünəcəyini test özü idarə edir.

RU: Проходит. Так как make_product возвращает функцию, тест сам решает, сколько товаров будет и какими они будут.

EN: It passes. Because make_product returns a function, the test controls how many products exist and what they look like.

## s22  (~3:56)
Screen: Bullet list: Söküş haqqında

**AZ:** reset_db hər testdən əvvəl səpdiyi üçün, əksər dəstlərə ayrıca söküş lazım deyil. Dəst reset etmirsə, qurduğunu yield-dən sonra DELETE ilə sil.

Say: riset di bi hər testdən əvvəl səpdiyi üçün, əksər dəstlərə ayrıca söküş lazım deyil. Dəst riset etmirsə, qurduğunu yilddən sonra dilit ilə sil.

RU: Поскольку reset_db наполняет базу перед каждым тестом, большинству наборов отдельная очистка не нужна. Если набор не сбрасывает, удаляй созданное через DELETE после yield.

EN: Because reset_db re-seeds before every test, most suites need no explicit teardown. If a suite doesn't reset, DELETE what you made after the yield.

## s23  (~4:07)
Screen: Code: tests/test_order_flow.py (held)

**AZ:** İndi hamısını birləşdirək: factory ilə 25 dollarlıq məhsul qururuq, ondan iki ədəd sifarişi API ilə veririk və totalın 50 olduğunu assert edirik.

Say: İndi hamısını birləşdirək: fektori ilə iyirmi beş dollarlıq məhsul qururuq, ondan iki ədəd sifarişi ey pi ay ilə veririk, və totalın əlli olduğunu əsört edirik.

RU: Теперь соберём всё вместе: фабрикой создаём товар за 25 долларов, через API заказываем две штуки и утверждаем, что сумма равна 50.

EN: Now let's put it all together: the factory makes a $25 product, we order two of them through the API, and we assert the total is 50.

## s24  (~4:20)
Screen: Terminal: outputs/flow.txt

**AZ:** Keçir. Bir test, tam idarədə: təmiz bazadan başlayır, öz məhsulunu və sifarişini qurur və yalnız API-yə toxunur.

Say: Keçir. Bir test, tam idarədə: təmiz bazadan başlayır, öz məhsulunu və sifarişini qurur, və yalnız ey pi ay-a toxunur.

RU: Проходит. Один тест, полный контроль: начинает с чистой базы, сам создаёт товар и заказ и касается только API.

EN: It passes. One test, fully in control: it starts from a clean database, builds its own product and order, and touches only the API.

## s25  (~4:30)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: hər test öz verilənini idarə edir. reset məlum baza verir. Datanı UI yox, API ilə hazırla. Fixture veriləni qurur, factory isə lazım olduğu qədər.

Say: Xülasə: hər test öz verilənini idarə edir. riset məlum baza verir. Datanı yu ay yox, ey pi ay ilə hazırla. fiksçər veriləni qurur, fektori isə lazım olduğu qədər.

RU: Итог: каждый тест управляет своими данными. Сброс даёт известную базу. Готовь данные через API, а не UI. Фикстура создаёт данные, а фабрика — сколько нужно.

EN: Summary: every test controls its own data. Reset gives a known baseline. Arrange data through the API, not the UI. A fixture builds data; a factory builds as much as you need.

## s26  (~4:43)
Screen: Title card: Növbəti: Modul 6

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda Playwright ilə brauzeri idarə edəcəyik və bu dərsin API fəndini orada da işlədəcəyik. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda Pleyrayt ilə brauzeri idarə edəcəyik, və bu dərsin ey pi ay fəndini orada da işlədəcəyik. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле будем управлять браузером через Playwright и применим там приём с API из этого урока. До встречи!

EN: Do the exercises on the site. Next module we'll drive the browser with Playwright and use this lesson's API trick there too. See you!
