# Python for SDETs, Modul 1: pytest əsasları (pilot video script)

Narration in Azerbaijani. One segment = one voice clip (`builder/voice/synthetic-piper/<id>.wav`).
`Say` is the spelling the synthetic voice reads (code words written the way they're pronounced). If you record your own voice, read the **AZ** line.

Total length: 3:51.1

## s01  (0:00.0 to 0:08.8)
Screen: Title card: Modul 1: pytest əsasları

**AZ:** Salam! Python for SDETs kursunun birinci moduluna xoş gəldin. Bu dərsdə pytest-in özünü öyrənəcəyik.

Say: Salam! Paytan for Es-Di-İ-Tiz kursunun birinci moduluna xoş gəldin. Bu dərsdə Paytestin özünü öyrənəcəyik.

RU: Привет! Добро пожаловать в первый модуль курса Python for SDETs. В этом уроке разберём сам pytest.

EN: Hi! Welcome to the first module of Python for SDETs. In this lesson we'll learn pytest itself.

## s02  (0:08.8 to 0:23.1)
Screen: Bullet list: Bu dərsdə

**AZ:** Testlərin necə tapıldığını, niyə sadə assert-in kifayət etdiyini, iki vacib köməkçini və istədiyin testləri necə işlədəcəyini görəcəksən. Sonda real tətbiqə qarşı API testləri yazacağıq.

Say: Testlərin necə tapıldığını, niyə sadə əsörtün kifayət etdiyini, iki vacib köməkçini və istədiyin testləri necə işlədəcəyini görəcəksən. Sonda real tətbiqə qarşı ey pi ay testləri yazacağıq.

RU: Ты увидишь, как находятся тесты, почему достаточно простого assert, два важных помощника и как запускать нужные тесты. В конце напишем API-тесты против настоящего приложения.

EN: You'll see how tests are found, why a plain assert is enough, two key helpers, and how to run the tests you want. At the end we'll write API tests against a real app.

## s03  (0:23.1 to 0:32.0)
Screen: Code typed in editor: tests/test_basics.py

**AZ:** pytest testi adı test_ ilə başlayan sadə bir Python funksiyasıdır. İçində assert ilə bir iddia edirsən.

Say: Paytest testi, adı test alt xətt ilə başlayan sadə bir Paytan funksiyasıdır. İçində əsört ilə bir iddia edirsən.

RU: Тест pytest — это обычная функция Python, имя которой начинается с test_. Внутри ты делаешь утверждение через assert.

EN: A pytest test is a plain Python function whose name starts with test_. Inside it, you make a claim with assert.

## s04  (0:32.0 to 0:41.5)
Screen: Code typed in editor: tests/test_basics.py  ·  note: Test = test_ adlı funksiya + assert

**AZ:** İddia doğrudursa, test keçir, yoxsa uğursuz olur. Nə xüsusi sinif lazımdır, nə də yadda saxlanacaq assert metodları.

Say: İddia doğrudursa, test keçir, yoxsa uğursuz olur. Nə xüsusi sinif lazımdır, nə də yadda saxlanacaq əsört metodları.

RU: Если утверждение верно, тест проходит, иначе падает. Не нужны ни специальные классы, ни особые методы assert.

EN: If the claim holds, the test passes; if not, it fails. No special classes, no assert methods to memorize.

## s05  (0:41.5 to 0:49.3)
Screen: Real terminal output: outputs/basics.txt

**AZ:** İndi işlədək: pytest, faylın yolu və -v. Hər test üçün bir sətir və PASSED sözü görürük.

Say: İndi işlədək: Paytest, faylın yolu və tire vi. Hər test üçün bir sətir və pəst sözü görürük.

RU: Запустим: pytest, путь к файлу и -v. Для каждого теста видим строку и слово PASSED.

EN: Let's run it: pytest, the file path and -v. We see one line per test with the word PASSED.

## s06  (0:49.3 to 1:04.7)
Screen: Table: Adlandırma qaydaları

**AZ:** pytest testləri adlarına görə tapır. Fayllar test_ ilə başlamalı və ya _test ilə bitməlidir, funksiyalar test_ ilə, siniflər isə Test ilə başlamalıdır.

Say: Paytest testləri adlarına görə tapır. Fayllar test alt xətt ilə başlamalı, və ya alt xətt test ilə bitməlidir. Funksiyalar test alt xətt ilə, siniflər isə böyük hərflə Test ilə başlamalıdır.

RU: pytest находит тесты по именам. Файлы должны начинаться с test_ или заканчиваться на _test, функции — с test_, а классы — с Test.

EN: pytest finds tests by their names. Files start with test_ or end with _test, functions start with test_, and classes start with Test.

## s07  (1:04.7 to 1:13.5)
Screen: Code typed in editor: tests/test_discovery_demo.py

**AZ:** Bu faylda üç şey var: test_this_runs funksiyası, helper_not_a_test adlı köməkçi funksiya və TestProducts sinfi.

Say: Bu faylda üç şey var: test dis rans funksiyası, helpər nat ə test adlı köməkçi funksiya, və test prodəkts sinfi.

RU: В этом файле три вещи: функция test_this_runs, вспомогательная функция helper_not_a_test и класс TestProducts.

EN: This file has three things: the test_this_runs function, a helper called helper_not_a_test, and the TestProducts class.

## s08  (1:13.5 to 1:23.8)
Screen: Real terminal output: outputs/discovery.txt  ·  note: Test işləmirsə, əvvəlcə adını yoxla

**AZ:** İşlədəndə yalnız iki test görünür. Köməkçi funksiya səssizcə buraxıldı. Ona görə test işləmirsə, əvvəlcə adını yoxla.

Say: İşlədəndə yalnız iki test görünür. Köməkçi funksiya səssizcə buraxıldı. Ona görə, test işləmirsə, əvvəlcə adını yoxla.

RU: При запуске видно только два теста. Вспомогательная функция молча пропущена. Поэтому, если тест не запускается, сначала проверь имя.

EN: When we run it, only two tests show up. The helper was silently skipped. So if a test doesn't run, check its name first.

## s09  (1:23.8 to 1:32.5)
Screen: Code typed in editor: tests/test_failure_demo.py

**AZ:** İndi qəsdən uğursuz olan bir test yazaq. Gözlənilən dəyər beşdir, amma iki üstəgəl iki dörd edir.

Say: İndi qəsdən uğursuz olan bir test yazaq. Gözlənilən dəyər beşdir, amma iki üstəgəl iki dörd edir.

RU: Теперь напишем тест, который нарочно падает. Ожидаемое значение пять, но два плюс два — четыре.

EN: Now let's write a test that fails on purpose. The expected value is five, but two plus two is four.

## s10  (1:32.5 to 1:42.1)
Screen: Real terminal output: outputs/failure.txt  ·  note: Uğursuzluqda hər iki tərəf görünür

**AZ:** pytest sadəcə "assertion failed" yazmır. Hər iki tərəfi göstərir: 4 == 5. Problemi dərhal görürsən.

Say: Paytest sadəcə əsörşın feyld yazmır. Hər iki tərəfi göstərir: dörd bərabərdir beş. Problemi dərhal görürsən.

RU: pytest не пишет просто «assertion failed». Он показывает обе стороны: 4 == 5. Проблему видно сразу.

EN: pytest doesn't just say "assertion failed". It shows both sides: 4 == 5. You see the problem instantly.

## s11  (1:42.1 to 1:55.2)
Screen: Code typed in editor: tests/test_exceptions.py

**AZ:** Bəzən düzgün davranış xəta atmaqdır. pytest.raises ilə blokun gözlənilən xətanı atdığını yoxlayırsan. as exc_info ilə xətanı tutub mesajını da yoxlaya bilərsən.

Say: Bəzən düzgün davranış xəta atmaqdır. Paytest reyziz ilə, blokun gözlənilən xətanı atdığını yoxlayırsan. əz eks info ilə xətanı tutub, mesajını da yoxlaya bilərsən.

RU: Иногда правильное поведение — это выбросить ошибку. С pytest.raises ты проверяешь, что блок выбрасывает ожидаемую ошибку. Через as exc_info можно поймать её и проверить сообщение.

EN: Sometimes the correct behavior is to raise an error. With pytest.raises you check that the block raises the expected error. With as exc_info you can catch it and check its message too.

## s12  (1:55.2 to 2:01.0)
Screen: Real terminal output: outputs/exceptions.txt  ·  note: Xəta yoxdursa = uğursuz test

**AZ:** Hər iki test keçir. Blok xəta atmasaydı, test uğursuz olardı.

Say: Hər iki test keçir. Blok xəta atmasaydı, test uğursuz olardı.

RU: Оба теста проходят. Если бы блок не выбросил ошибку, тест бы упал.

EN: Both tests pass. If the block didn't raise, the test would fail.

## s13  (2:01.0 to 2:10.6)
Screen: Real terminal output: outputs/floatprint.txt

**AZ:** Float riyaziyyatı dəqiq deyil. 0.1 + 0.2 tam olaraq 0.3 vermir.

Say: flout riyaziyyatı dəqiq deyil. Sıfır tam onda bir, üstəgəl sıfır tam onda iki, tam olaraq sıfır tam onda üç vermir.

RU: Арифметика с float неточна. 0.1 + 0.2 не даёт ровно 0.3.

EN: Float math is inexact. 0.1 + 0.2 doesn't give exactly 0.3.

## s14  (2:10.6 to 2:15.5)
Screen: Code typed in editor: tests/test_floats.py

**AZ:** Ona görə qiymətləri və cəmləri pytest.approx ilə müqayisə et.

Say: Ona görə, qiymətləri və cəmləri Paytest əproks ilə müqayisə et.

RU: Поэтому сравнивай цены и суммы через pytest.approx.

EN: So compare prices and totals with pytest.approx.

## s15  (2:15.5 to 2:24.5)
Screen: Real terminal output: outputs/floats.txt  ·  note: Float-ları == ilə müqayisə etmə

**AZ:** İndi hər iki test keçir. Yadda saxla: hesablanmış float-ları heç vaxt == ilə müqayisə etmə.

Say: İndi hər iki test keçir. Yadda saxla: hesablanmış floutları heç vaxt bərabərlik işarəsi ilə müqayisə etmə.

RU: Теперь оба теста проходят. Запомни: никогда не сравнивай вычисленные float через ==.

EN: Now both tests pass. Remember: never compare computed floats with ==.

## s16  (2:24.5 to 2:40.0)
Screen: Table: Gündəlik bayraqlar

**AZ:** pytest standart olaraq hər şeyi işlədir, amma çox vaxt daha az işlətmək istəyəcəksən. -v ətraflı, -q qısa çıxış verir, -x ilk uğursuzluqda dayanır, -k isə adlara görə seçir.

Say: Paytest standart olaraq hər şeyi işlədir, amma çox vaxt daha az işlətmək istəyəcəksən. tire vi ətraflı, tire kyu qısa çıxış verir. tire eks ilk uğursuzluqda dayanır, tire key isə adlara görə seçir.

RU: По умолчанию pytest запускает всё, но часто нужно запустить меньше. -v даёт подробный вывод, -q краткий, -x останавливается на первом падении, а -k выбирает тесты по именам.

EN: By default pytest runs everything, but you'll often want to run less. -v is verbose, -q is quiet, -x stops at the first failure, and -k selects tests by name.

## s17  (2:40.0 to 2:48.6)
Screen: Real terminal output: outputs/k.txt

**AZ:** Məsələn, -k product yalnız adında product olan dörd testi seçir, qalan səkkizi kənarda qalır.

Say: Məsələn, tire key prodəkt, yalnız adında prodəkt sözü olan dörd testi seçir. Qalan səkkizi kənarda qalır.

RU: Например, -k product выбирает только четыре теста с product в имени, остальные восемь отсеиваются.

EN: For example, -k product picks only the four tests with product in their name; the other eight are left out.

## s18  (2:48.6 to 2:57.5)
Screen: Real terminal output: outputs/x.txt  ·  note: Debaq dövrü: pytest -x -k "..."

**AZ:** -x ilə pytest ilk uğursuz testdə dayanır. Debaq zamanı -x ilə -k-nı birlikdə işlət.

Say: tire eks ilə, Paytest ilk uğursuz testdə dayanır. dibaq zamanı, tire eks ilə tire key-nı birlikdə işlət.

RU: С -x pytest останавливается на первом упавшем тесте. При отладке используй -x вместе с -k.

EN: With -x, pytest stops at the first failing test. When debugging, use -x together with -k.

## s19  (2:57.5 to 3:09.0)
Screen: Code typed in editor: tests/test_products_api.py

**AZ:** İndi hamısını TestMarket Lab-a qarşı birləşdirək. Bu testlər real API-yə sorğu göndərir: statusu, siyahını və hər məhsulun sahələrini yoxlayır.

Say: İndi hamısını Test Market Ləb-a qarşı birləşdirək. Bu testlər real ey pi ay-a sorğu göndərir: statusu, siyahını, və hər məhsulun sahələrini yoxlayır.

RU: Теперь соберём всё вместе против TestMarket Lab. Эти тесты обращаются к настоящему API: проверяют статус, список и поля каждого товара.

EN: Now let's put it together against TestMarket Lab. These tests call the real API: they check the status, the list, and each product's fields.

## s20  (3:09.0 to 3:17.9)
Screen: Code typed in editor: tests/test_products_api.py  ·  note: params → ?category=electronics

**AZ:** Diqqət et: params arqumenti sorğu sətrini, yəni ?category=electronics hissəsini sənin üçün qurur.

Say: Diqqət et: pərəmz arqumenti sorğu sətrini, yəni, ketəqori bərabərdir ilektroniks hissəsini, sənin üçün qurur.

RU: Обрати внимание: аргумент params сам собирает строку запроса, то есть часть ?category=electronics.

EN: Notice: the params argument builds the query string, the ?category=electronics part, for you.

## s21  (3:17.9 to 3:26.7)
Screen: Real terminal output: outputs/api.txt

**AZ:** Tətbiq işləyir və üç testin hamısı keçir. Əsl API testləri də sadəcə assert-li test funksiyalarıdır.

Say: Tətbiq işləyir, və üç testin hamısı keçir. Əsl ey pi ay testləri də, sadəcə əsörtlü test funksiyalarıdır.

RU: Приложение работает, и все три теста проходят. Настоящие API-тесты — это тоже просто тестовые функции с assert.

EN: The app is running and all three tests pass. Real API tests are still just test functions with asserts.

## s22  (3:26.7 to 3:41.8)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: test_ adlı funksiya və assert. Ad səhvdirsə, test səssizcə buraxılır. Xəta üçün pytest.raises, float üçün pytest.approx. Debaq üçün -x və -k.

Say: Xülasə: test alt xətt adlı funksiya, və əsört. Ad səhvdirsə, test səssizcə buraxılır. Xəta üçün Paytest reyziz, flout üçün Paytest əproks. dibaq üçün tire eks, və tire key.

RU: Итог: функция с именем test_ и assert. Если имя неверное, тест молча пропускается. Для ошибок — pytest.raises, для float — pytest.approx. Для отладки — -x и -k.

EN: Summary: a function named test_ plus assert. A wrong name means the test is silently skipped. pytest.raises for errors, pytest.approx for floats. -x and -k for debugging.

## s23  (3:41.8 to 3:51.1)
Screen: Title card: Növbəti: Modul 2

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda fixture-lar və parametrize ilə tanış olacağıq. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda fiksçərlər və pərəmətrayz ilə tanış olacağıq. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле познакомимся с фикстурами и parametrize. До встречи!

EN: Do the exercises on the site. In the next module we'll meet fixtures and parametrize. See you!
