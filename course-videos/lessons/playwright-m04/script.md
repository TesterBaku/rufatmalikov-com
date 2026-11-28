# Playwright Kursu, Modul 4: İddialar

Lesson page: https://rufatmalikov.com/az/course/module-4/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 6:08 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 4: İddialar

**AZ:** Salam! Playwright kursunun dördüncü moduluna xoş gəldin. Səhifə ilə işləməyi artıq bilirsən, indi testin digər yarısına keçirik: nəticəni yoxlamağa.

Say: Salam! Pleyrayt kursunun dördüncü moduluna xoş gəldin. Səhifə ilə işləməyi artıq bilirsən, indi testin digər yarısına keçirik: nəticəni yoxlamağa.

RU: Привет! Добро пожаловать в четвёртый модуль курса Playwright. Работать со страницей ты уже умеешь, теперь переходим ко второй половине теста: проверке результата.

EN: Hi! Welcome to the fourth module of the Playwright course. You already know how to work with a page; now we move to the other half of a test: checking the result.

## s02  (~0:11)
Screen: Bullet list: Bu dərsdə

**AZ:** Playwright-in expect API-sini öyrənəcəyik. Assertion-ları düzgün yazmaq flaky testlərin bütöv bir növünü aradan qaldırır, bunun niyəsini də görəcəyik.

Say: Pleyraytın ekspekt ey pi ay-sini öyrənəcəyik. əsörşınları düzgün yazmaq, fleyki testlərin bütöv bir növünü aradan qaldırır. Bunun niyəsini də görəcəyik.

RU: Изучим API expect в Playwright. Правильные assertion убирают целый класс нестабильных тестов, и мы увидим почему.

EN: We'll learn Playwright's expect API. Writing assertions correctly removes a whole class of flaky tests, and we'll see why.

## s03  (~0:24)
Screen: Code: tests/starter/mod4/web-first.spec.js (held)

**AZ:** Kiçik bir təcrübə edək. Məhsullar səhifəsinə bir banner əlavə edirik, amma o yalnız bir saniyə sonra görünür, yavaş tətbiq kimi.

Say: Kiçik bir təcrübə edək. Məhsullar səhifəsinə bir banner əlavə edirik, amma o yalnız bir saniyə sonra görünür, yavaş tətbiq kimi.

RU: Проведём небольшой эксперимент. Добавляем на страницу товаров баннер, но он появляется только через секунду, как в медленном приложении.

EN: Let's run a small experiment. We add a banner to the products page, but it only appears after one second, like a slow app.

## s04  (~0:34)
Screen: Code: tests/starter/mod4/web-first.spec.js (held)

**AZ:** Birinci test expect-ə lokatoru verir. İkinci test isə əvvəlcə isVisible ilə hazır dəyəri alır, sonra onu yoxlayır.

Say: Birinci test, ekspekt-ə lokatoru verir. İkinci test isə, əvvəlcə iz vizibl ilə hazır dəyəri alır, sonra onu yoxlayır.

RU: Первый тест передаёт в expect локатор. Второй сначала получает готовое значение через isVisible, а потом проверяет его.

EN: The first test passes a locator to expect. The second one first grabs a ready value with isVisible, then checks it.

## s05  (~0:44)
Screen: Terminal: outputs/web-first.txt

**AZ:** Birinci test keçir: assertion DOM-u təxminən hər 50 millisaniyədən bir yoxlayır və banneri gözləyir. İkincisi isə bir dəfə baxır, false alır və dərhal uğursuz olur.

Say: Birinci test keçir: əsörşın, dom-u təxminən hər əlli millisaniyədən bir yoxlayır, və banneri gözləyir. İkincisi isə bir dəfə baxır, fols alır, və dərhal uğursuz olur.

RU: Первый тест проходит: assertion опрашивает DOM примерно каждые 50 мс и дожидается баннера. Второй смотрит один раз, получает false и сразу падает.

EN: The first test passes: the assertion polls the DOM roughly every 50 ms and waits for the banner. The second looks once, gets false, and fails immediately.

## s06  (~0:57)
Screen: Table: Yenidən cəhd edirmi?

**AZ:** Qızıl qayda budur: expect-ə həmişə Locator ver, artıq gözlənilmiş dəyər yox. Locator forması yenidən cəhd edir, hazır dəyər isə yalnız bir dəfə yoxlanılır.

Say: Qızıl qayda budur: ekspekt-ə həmişə lokeytor ver, artıq gözlənilmiş dəyər yox. lokeytor forması yenidən cəhd edir, hazır dəyər isə yalnız bir dəfə yoxlanılır.

RU: Золотое правило: всегда передавай в expect Locator, а не уже полученное значение. Форма с локатором повторяет попытки, а готовое значение проверяется один раз.

EN: The golden rule: always give expect a Locator, not an already-awaited value. The locator form retries; a ready value is checked only once.

## s07  (~1:10)
Screen: Table: Görünür, yoxsa sadəcə DOM-da?

**AZ:** toBeVisible element DOM-da olduqda və ekranda görünəndə keçir. toBeAttached isə yalnız DOM-da olmasını yoxlayır, element gizli olsa belə. İstifadəçinin görəcəyi hər şey üçün toBeVisible seç.

Say: tu bi vizibl, element dom-da olduqda, və ekranda görünəndə keçir. tu bi ətəçt isə, yalnız dom-da olmasını yoxlayır, element gizli olsa belə. İstifadəçinin görəcəyi hər şey üçün, tu bi vizibl seç.

RU: toBeVisible проходит, когда элемент есть в DOM и виден на экране. toBeAttached проверяет только наличие в DOM, даже если элемент скрыт. Для всего, что видит пользователь, выбирай toBeVisible.

EN: toBeVisible passes when the element is in the DOM and visible on screen. toBeAttached only checks it's in the DOM, even if hidden. For anything the user should see, pick toBeVisible.

## s08  (~1:25)
Screen: Code: tests/starter/mod4/text.spec.js (held)

**AZ:** Ən çox çaşdıran cüt budur. Məhsullar səhifəsinin başlığı All Products-dır. Üç test yazırıq: dəqiq mətn, alt string, və alt stringi dəqiq uyğunluqla yoxlamaq.

Say: Ən çox çaşdıran cüt budur. Məhsullar səhifəsinin başlığı, ol prodəkts-dır. Üç test yazırıq: dəqiq mətn, alt sətir, və alt sətri dəqiq uyğunluqla yoxlamaq.

RU: Это самая путающая пара. Заголовок страницы товаров — All Products. Пишем три теста: точный текст, подстрока и подстрока через точное совпадение.

EN: This is the most confusing pair. The products page heading is All Products. We write three tests: exact text, a substring, and a substring checked with an exact match.

## s09  (~1:38)
Screen: Terminal: outputs/text.txt

**AZ:** İlk ikisi keçir. Üçüncüsü uğursuz olur: toHaveText tam mətni gözləyir, Products alır All Products. Mətndə ID, tarix və ya ad kimi dinamik bir şey varsa, toContainText seç.

Say: İlk ikisi keçir. Üçüncüsü uğursuz olur: tu həv tekst tam mətni gözləyir, prodəkts alır ol prodəkts. Mətndə ay di, tarix və ya ad kimi dinamik bir şey varsa, tu kənteyn tekst seç.

RU: Первые два проходят. Третий падает: toHaveText ждёт полный текст, ожидает Products, а получает All Products. Если в тексте есть что-то динамическое — ID, дата или имя, — выбирай toContainText.

EN: The first two pass. The third fails: toHaveText wants the full text, expects Products and receives All Products. If the text has anything dynamic, like an ID, a date or a name, pick toContainText.

## s10  (~1:52)
Screen: Code: tests/starter/mod4/value-attribute.spec.js (held)

**AZ:** toHaveValue form sahəsinin hazırkı dəyərini yoxlayır. Ümumi şablon: doldur, sonra yoxla. Select üçün o, görünən etiketi yox, seçilmiş option-ın value atributunu oxuyur.

Say: tu həv velyu, form sahəsinin hazırkı dəyərini yoxlayır. Ümumi şablon: doldur, sonra yoxla. silekt üçün o, görünən etiketi yox, seçilmiş opşınun velyu atributunu oxuyur.

RU: toHaveValue проверяет текущее значение поля формы. Обычный шаблон: заполни, потом проверь. Для select он читает атрибут value выбранной опции, а не видимую подпись.

EN: toHaveValue checks a form field's current value. The common pattern: fill, then check. For a select it reads the chosen option's value attribute, not the visible label.

## s11  (~2:06)
Screen: Code: tests/starter/mod4/value-attribute.spec.js (held)

**AZ:** toHaveAttribute isə bir atributu yoxlayır: adı və gözlənilən dəyəri verirsən. Burada parol sahəsinin type atributunun password olduğunu yoxlayırıq.

Say: tu həv ətribyut isə bir atributu yoxlayır: adı və gözlənilən dəyəri verirsən. Burada parol sahəsinin tayp atributunun pasvörd olduğunu yoxlayırıq.

RU: toHaveAttribute проверяет атрибут: передаёшь имя и ожидаемое значение. Здесь проверяем, что атрибут type у поля пароля равен password.

EN: toHaveAttribute checks one attribute: you pass its name and the expected value. Here we check that the password field's type attribute is password.

## s12  (~2:17)
Screen: Terminal: outputs/value-attribute.txt

**AZ:** Hər iki test keçir. Qismən uyğunluq lazımdırsa, həm toHaveValue-ya, həm də toHaveAttribute-a regex də verə bilərsən.

Say: Hər iki test keçir. Qismən uyğunluq lazımdırsa, həm tu həv velyu-ya, həm də tu həv ətribyut-a recex də verə bilərsən.

RU: Оба теста проходят. Если нужно частичное совпадение, и в toHaveValue, и в toHaveAttribute можно передать регулярное выражение.

EN: Both tests pass. If you need a partial match, you can give both toHaveValue and toHaveAttribute a regex.

## s13  (~2:27)
Screen: Code: tests/starter/mod4/cart-assertions.spec.js (held)

**AZ:** İndi saytdakı birinci tapşırıq: səbət. toHaveCount uyğun elementlərin sayını yoxlayır və say tutana qədər yenidən cəhd edir. Boş səbətdə sətirlərin sayı sıfır olmalıdır.

Say: İndi saytdakı birinci tapşırıq: səbət. tu həv kaunt, uyğun elementlərin sayını yoxlayır, və say tutana qədər yenidən cəhd edir. Boş səbətdə sətirlərin sayı sıfır olmalıdır.

RU: Теперь первое задание с сайта: корзина. toHaveCount проверяет количество подходящих элементов и повторяет попытки, пока число не совпадёт. В пустой корзине строк должно быть ноль.

EN: Now the first exercise from the site: the cart. toHaveCount checks how many elements match and retries until the count fits. An empty cart must have zero rows.

## s14  (~2:41)
Screen: Code: tests/starter/mod4/cart-assertions.spec.js (held)

**AZ:** Dolu səbətdə isə not.toHaveCount(0) yazırıq: ən azı bir sətir var. toHaveCount(0) həm də silmə axınları üçün təmiz yoldur: hamısı yox olana qədər gözləyir.

Say: Dolu səbətdə isə, nat tu həv kaunt sıfır yazırıq: ən azı bir sətir var. tu həv kaunt sıfır, həm də silmə axınları üçün təmiz yoldur: hamısı yox olana qədər gözləyir.

RU: В полной корзине пишем not.toHaveCount(0): есть хотя бы одна строка. А toHaveCount(0) — чистый способ проверять удаление: ждёт, пока всё не исчезнет.

EN: For a full cart we write not.toHaveCount(0): there's at least one row. And toHaveCount(0) is the clean way to test deletions: it waits until everything is gone.

## s15  (~2:54)
Screen: Terminal: outputs/cart-assertions.txt

**AZ:** Hər iki səbət testi keçir. Diqqət et: manual count() bir dəfəlik anlıq görüntüdür, toHaveCount isə yenidən cəhd edir.

Say: Hər iki səbət testi keçir. Diqqət et: əl ilə kaunt bir dəfəlik anlıq görüntüdür, tu həv kaunt isə yenidən cəhd edir.

RU: Оба теста корзины проходят. Заметь: ручной count() — это разовый снимок, а toHaveCount повторяет попытки.

EN: Both cart tests pass. Note: a manual count() is a one-time snapshot, while toHaveCount retries.

## s16  (~3:04)
Screen: Bullet list: Kontrol interaktivdirmi?

**AZ:** toBeEnabled və toBeDisabled kontrolun aktiv olub-olmadığını yoxlayır və vəziyyət dəyişənə qədər gözləyir. Amma TestMarket-də Place Order düyməsi həmişə aktivdir, boş göndərməni HTML5 required bloklayır.

Say: tu bi ineybld və tu bi diseybld, kontrolun aktiv olub-olmadığını yoxlayır, və vəziyyət dəyişənə qədər gözləyir. Amma Test Market Ləb-da Pleys Ordər düyməsi həmişə aktivdir. Boş göndərməni eyç ti em el beş rikvayrd bloklayır.

RU: toBeEnabled и toBeDisabled проверяют, активен ли элемент управления, и ждут смены состояния. Но в TestMarket кнопка Place Order всегда активна, пустую отправку блокирует HTML5 required.

EN: toBeEnabled and toBeDisabled check whether a control is interactive and wait for the state to change. But in TestMarket the Place Order button is always enabled; HTML5 required blocks an empty submit.

## s17  (~3:22)
Screen: Code: tests/starter/mod4/checkout-assertions.spec.js (held)

**AZ:** Ona görə ikinci tapşırıqda düymənin deaktiv olmasını yox, bloklanmış naviqasiyanı yoxlayırıq: boş formada klikdən sonra URL hələ də checkout olmalıdır.

Say: Ona görə ikinci tapşırıqda, düymənin deaktiv olmasını yox, bloklanmış naviqasiyanı yoxlayırıq: boş formada klikdən sonra, yu ar el hələ də çekaut olmalıdır.

RU: Поэтому во втором задании проверяем не отключённую кнопку, а заблокированную навигацию: после клика по пустой форме URL всё ещё должен быть checkout.

EN: So in the second exercise we don't check for a disabled button but for blocked navigation: after clicking on an empty form, the URL must still be checkout.

## s18  (~3:34)
Screen: Screenshot: images/order.png

**AZ:** Dolu forma isə sifariş səhifəsinə aparır. URL-də dinamik ID var, ona görə regex ilə yoxlayırıq. Başlıq Order Confirmation-dır, toContainText('Order') bunu tutur.

Say: Dolu forma isə, sifariş səhifəsinə aparır. yu ar el-də dinamik ay di var, ona görə recex ilə yoxlayırıq. Başlıq ordər konfərmeyşın-dır, tu kənteyn tekst ordər, bunu tutur.

RU: А заполненная форма ведёт на страницу заказа. В URL динамический ID, поэтому проверяем регулярным выражением. Заголовок — Order Confirmation, и toContainText('Order') его ловит.

EN: A filled form leads to the order page. The URL has a dynamic ID, so we check it with a regex. The heading is Order Confirmation, and toContainText('Order') catches it.

## s19  (~3:48)
Screen: Terminal: outputs/checkout-assertions.txt

**AZ:** Hər iki ödəniş testi keçir. Bu testlərdə toBeDisabled yoxdur, çünki tətbiq düymənin vəziyyətini dəyişmir.

Say: Hər iki ödəniş testi keçir. Bu testlərdə tu bi diseybld yoxdur, çünki tətbiq düymənin vəziyyətini dəyişmir.

RU: Оба теста оформления проходят. toBeDisabled здесь нет, потому что приложение не меняет состояние кнопки.

EN: Both checkout tests pass. There's no toBeDisabled here, because the app never changes the button's state.

## s20  (~3:57)
Screen: Code: tests/starter/mod4/admin-assertions.spec.js (held)

**AZ:** İstənilən assertion-ı not ilə inkar edə bilərsən, və o da yenidən cəhd edir: şərt yanlış olana qədər gözləyir. Üçüncü tapşırıqda müştəri admin bölməsinə girə bilməməlidir.

Say: İstənilən əsörşınu nat ilə inkar edə bilərsən, və o da yenidən cəhd edir: şərt yanlış olana qədər gözləyir. Üçüncü tapşırıqda, müştəri admin bölməsinə girə bilməməlidir.

RU: Любой assertion можно инвертировать через not, и он тоже повторяет попытки: ждёт, пока условие станет ложным. В третьем задании покупатель не должен попасть в админку.

EN: Any assertion can be negated with not, and it retries too: it waits until the condition is false. In the third exercise, a customer must not get into the admin area.

## s21  (~4:10)
Screen: Screenshot: images/access-denied.png

**AZ:** Tətbiq admin olmayanı ana səhifəyə göndərir və bu xəta mesajını göstərir. Test həm URL-in admin olmadığını, həm də mesajda Access denied olduğunu yoxlayır.

Say: Tətbiq admin olmayanı ana səhifəyə göndərir, və bu xəta mesajını göstərir. Test həm yu ar el-in admin olmadığını, həm də mesajda ekses dinayd olduğunu yoxlayır.

RU: Приложение отправляет не-админа на главную и показывает это сообщение об ошибке. Тест проверяет и то, что URL не admin, и то, что в сообщении есть Access denied.

EN: The app sends a non-admin to the home page and shows this error message. The test checks both that the URL isn't admin and that the message contains Access denied.

## s22  (~4:23)
Screen: Terminal: outputs/admin-assertions.txt

**AZ:** Hər iki admin testi keçir. Admin əsl admin səhifəsini görür, müştəri isə yönləndirilir.

Say: Hər iki admin testi keçir. admin əsl admin səhifəsini görür, müştəri isə yönləndirilir.

RU: Оба админских теста проходят. Админ видит настоящую страницу, а покупателя перенаправляют.

EN: Both admin tests pass. The admin sees the real admin page, and the customer gets redirected.

## s23  (~4:31)
Screen: Code: tests/starter/mod4/soft-assertions.spec.js (held)

**AZ:** Adi assertion uğursuz olanda test dərhal dayanır. expect.soft isə uğursuzluğu qeyd edib davam edir. Bu test səhifəyə dörd vidgetli saxta panel əlavə edir və hər birini yoxlayır.

Say: Adi əsörşın uğursuz olanda, test dərhal dayanır. ekspekt soft isə uğursuzluğu qeyd edib davam edir. Bu test, səhifəyə dörd vidcetli saxta panel əlavə edir, və hər birini yoxlayır.

RU: Обычный assertion при падении сразу останавливает тест. А expect.soft записывает ошибку и идёт дальше. Этот тест добавляет на страницу фейковую панель с четырьмя виджетами и проверяет каждый.

EN: A normal assertion stops the test as soon as it fails. expect.soft records the failure and keeps going. This test injects a fake panel with four widgets and checks each one.

## s24  (~4:45)
Screen: Terminal: outputs/soft-missing.txt

**AZ:** Tapşırıqdakı kimi users vidgetini HTML-dən silib işlədək. Test dayanmır: dörd vidgetin hamısını yoxlayır və sonda bir uğursuzluq bildirir. Soft assertion-ları smoke yoxlamaları üçün saxla, kritik axınlar üçün yox.

Say: Tapşırıqdakı kimi, yuzərz vidcetini eyç ti em el-dən silib işlədək. Test dayanmır: dörd vidcetin hamısını yoxlayır, və sonda bir uğursuzluq bildirir. Soft əsörşınları smouk yoxlamaları üçün saxla, kritik axınlar üçün yox.

RU: Как в задании, удалим виджет users из HTML и запустим. Тест не останавливается: проверяет все четыре виджета и в конце сообщает об одной ошибке. Оставь soft assertion для smoke-проверок, не для критических сценариев.

EN: As in the exercise, let's remove the users widget from the HTML and run it. The test doesn't stop: it checks all four widgets and reports one failure at the end. Keep soft assertions for smoke checks, not for critical flows.

## s25  (~5:03)
Screen: Code: tests/starter/mod4/timeout.spec.js (typed)

**AZ:** Hər veb-first assertion standart olaraq beş saniyə gözləyir. Bir assertion üçün bunu timeout seçimi ilə dəyişə bilərsən, məsələn bir saniyə: element tez görünmürsə, tez uğursuz ol.

Say: Hər veb-first əsörşın, standart olaraq beş saniyə gözləyir. Bir əsörşın üçün bunu taymaut seçimi ilə dəyişə bilərsən, məsələn bir saniyə: element tez görünmürsə, tez uğursuz ol.

RU: Каждый web-first assertion по умолчанию ждёт пять секунд. Для одного assertion это можно изменить опцией timeout, например на секунду: если элемент не появился быстро, падай быстро.

EN: Every web-first assertion waits five seconds by default. For a single assertion you can change that with the timeout option, say one second: if the element doesn't show up fast, fail fast.

## s26  (~5:17)
Screen: Terminal: outputs/timeout.txt

**AZ:** Çıxışda Timeout: 1000ms görünür. Qlobal dəyəri playwright.config-də expect.timeout ilə dəyişirsən. Bunu həqiqətən yavaş əməliyyatlar üçün istifadə et, flaky tətbiqi gizlətmək üçün yox.

Say: Çıxışda, taymaut min millisaniyə görünür. Qlobal dəyəri pleyrayt konfiq-də, ekspekt taymaut ilə dəyişirsən. Bunu həqiqətən yavaş əməliyyatlar üçün istifadə et, fleyki tətbiqi gizlətmək üçün yox.

RU: В выводе видно Timeout: 1000ms. Глобальное значение меняется в playwright.config через expect.timeout. Используй это для действительно медленных операций, а не чтобы скрыть нестабильное приложение.

EN: The output shows Timeout: 1000ms. The global value is set in playwright.config with expect.timeout. Use it for truly slow operations, not to hide a flaky app.

## s27  (~5:32)
Screen: Table: Nəyi yoxlayırsan?

**AZ:** Bu, qısa yaddaş vərəqidir. Saytda tam cədvəl var: atributlar, kontrolun vəziyyəti, soft assertion-lar və vaxt aşımları ilə birlikdə.

Say: Bu, qısa yaddaş vərəqidir. Saytda tam cədvəl var: atributlar, kontrolun vəziyyəti, soft əsörşınlar, və vaxt aşımları ilə birlikdə.

RU: Это короткая шпаргалка. На сайте есть полная таблица: с атрибутами, состоянием элементов управления, soft assertion и таймаутами.

EN: This is a short cheat sheet. The site has the full table, with attributes, control state, soft assertions and timeouts.

## s28  (~5:43)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: expect-ə Locator ver. Dinamik mətn üçün toContainText, dəqiq mətn üçün toHaveText. toHaveCount yenidən cəhd edir. Smoke yoxlamaları üçün soft, axın testləri üçün adi assertion.

Say: Xülasə: ekspekt-ə lokeytor ver. Dinamik mətn üçün tu kənteyn tekst, dəqiq mətn üçün tu həv tekst. tu həv kaunt yenidən cəhd edir. smouk yoxlamaları üçün soft, axın testləri üçün adi əsörşın.

RU: Итог: передавай в expect Locator. Для динамического текста — toContainText, для точного — toHaveText. toHaveCount повторяет попытки. Для smoke-проверок — soft, для сценариев — обычный assertion.

EN: Summary: give expect a Locator. toContainText for dynamic text, toHaveText for exact text. toHaveCount retries. Soft for smoke checks, normal assertions for flow tests.

## s29  (~5:58)
Screen: Title card: Növbəti: Modul 5

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda avtomatik gözləməni və flaky testləri öyrənəcəyik. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda avtomatik gözləməni, və fleyki testləri öyrənəcəyik. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле разберём автоожидание и нестабильные тесты. До встречи!

EN: Do the exercises on the site. In the next module we'll cover auto-waiting and flaky tests. See you!
