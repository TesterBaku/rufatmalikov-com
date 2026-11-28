# Python for SDETs, Modul 6: Playwright ilə UI avtomatlaşdırma

Lesson page: https://rufatmalikov.com/az/python-sdet/module-6/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 4:29 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 6: Playwright ilə UI

**AZ:** Salam! Python for SDETs kursunun altıncı moduluna xoş gəldin. Beş modul API-ni test etdik, indi isə Playwright ilə brauzeri idarə edəcəyik.

Say: Salam! Paytan for Es-Di-İ-Tiz kursunun altıncı moduluna xoş gəldin. Beş modul ey pi ay-nı test etdik, indi isə Pleyrayt ilə brauzeri idarə edəcəyik.

RU: Привет! Добро пожаловать в шестой модуль курса Python for SDETs. Пять модулей мы тестировали API, а теперь будем управлять браузером через Playwright.

EN: Hi! Welcome to Module 6 of Python for SDETs. For five modules we tested the API; now we'll drive the browser with Playwright.

## s02  (~0:11)
Screen: Bullet list: Bu dərsdə

**AZ:** Klikləyəcək, yazacaq və real istifadəçinin gördüyünü assert edəcəyik. Sonda login axınını yazacağıq və UI testindən əvvəl veriləni API ilə səpəcəyik.

Say: Klikləyəcək, yazacaq, və real istifadəçinin gördüyünü əsört edəcəyik. Sonda loqin axınını yazacağıq, və yu ay testindən əvvəl veriləni ey pi ay ilə səpəcəyik.

RU: Будем кликать, вводить текст и проверять то, что видит реальный пользователь. В конце напишем сценарий входа и перед UI-тестом заполним данные через API.

EN: We'll click, type and assert what a real user sees. At the end we'll write a login flow and seed data through the API before a UI test.

## s03  (~0:24)
Screen: Table: Üç addım (venv aktiv)

**AZ:** Venv aktiv olarkən pytest-playwright plaginini quraşdır, sonra bir dəfə Chromium brauzerini endir. Sonda pip freeze ilə versiyaları requirements.txt-yə bərkit.

Say: vi env aktiv olarkən, paytest pleyrayt plaginini quraşdır, sonra bir dəfə Kromium brauzerini endir. Sonda pip friz ilə, versiyaları rikvayrmənts faylına bərkit.

RU: При активном venv установи плагин pytest-playwright, затем один раз скачай браузер Chromium. В конце зафиксируй версии через pip freeze в requirements.txt.

EN: With the venv active, install the pytest-playwright plugin, then download the Chromium browser once. Finally pin the versions with pip freeze into requirements.txt.

## s04  (~0:37)
Screen: Bullet list: page fixture-i

**AZ:** Plagin hər testə hazır page fixture-i verir: sənin üçün açılıb bağlanan təzə tab. Testlər standart olaraq headless işləyir, izləmək üçün --headed əlavə et.

Say: Plagin hər testə hazır peyc fiksçəri verir: sənin üçün açılıb bağlanan təzə tab. Testlər standart olaraq hedləs işləyir, izləmək üçün tire tire hedid əlavə et.

RU: Плагин даёт каждому тесту готовую фикстуру page: новую вкладку, которая открывается и закрывается за тебя. По умолчанию тесты идут в headless-режиме, чтобы смотреть, добавь --headed.

EN: The plugin gives every test a ready page fixture: a fresh tab opened and closed for you. Tests run headless by default; add --headed to watch.

## s05  (~0:50)
Screen: Code: tests/test_first_browser.py (typed)

**AZ:** İlk brauzer testi: page.goto ilə /products səhifəsinə gedirik, sonra expect ilə assert edirik. base_url Modul 2-dəki conftest-dən, page isə plagindən gəlir.

Say: İlk brauzer testi: peyc qou tu ilə prodəkts səhifəsinə gedirik, sonra ekspekt ilə əsört edirik. beyz yu ar el Modul ikidəki konftestdən, peyc isə plagindən gəlir.

RU: Первый браузерный тест: page.goto открывает /products, потом проверяем через expect. base_url берётся из conftest модуля 2, а page — из плагина.

EN: The first browser test: page.goto opens /products, then we assert with expect. base_url comes from your Module 2 conftest, and page comes from the plugin.

## s06  (~1:03)
Screen: Code: tests/test_first_browser.py (held)

**AZ:** Playwright-in expect-i web-first-dür: assert keçənə və ya vaxt bitənə qədər özü gözləyir və təkrar yoxlayır. Başlıqda TestMarket Lab olmalıdır.

Say: Pleyraytin ekspekti veb förstdür: əsört keçənə, və ya vaxt bitənə qədər, özü gözləyir və təkrar yoxlayır. Başlıqda Test Market Ləb olmalıdır.

RU: expect в Playwright — web-first: он сам ждёт и перепроверяет, пока утверждение не выполнится или не выйдет время. В заголовке должно быть TestMarket Lab.

EN: Playwright's expect is web-first: it waits and retries until the assertion passes or times out. The title must contain TestMarket Lab.

## s07  (~1:14)
Screen: Screenshot: images/products.png

**AZ:** Test bu səhifəni açır və ilk məhsul kartının görünən olduğunu yoxlayır. Brauzer quraşdırması da, söküş də yoxdur, fixture bunu idarə edir.

Say: Test bu səhifəni açır, və ilk məhsul kartının görünən olduğunu yoxlayır. Brauzer quraşdırması da, söküş də yoxdur, fiksçər bunu idarə edir.

RU: Тест открывает эту страницу и проверяет, что первая карточка товара видна. Ни настройки браузера, ни очистки, фикстура всё делает сама.

EN: The test opens this page and checks the first product card is visible. No browser setup, no teardown; the fixture handles it.

## s08  (~1:26)
Screen: Terminal: outputs/first.txt

**AZ:** Test keçir. Adının sonundakı chromium sözünə diqqət et: plagin testi bu brauzerdə işlətdi.

Say: Test keçir. Adının sonundakı Kromium sözünə diqqət et: plagin testi bu brauzerdə işlətdi.

RU: Тест проходит. Обрати внимание на слово chromium в конце имени: плагин запустил тест в этом браузере.

EN: The test passes. Notice the word chromium at the end of its name: the plugin ran the test in that browser.

## s09  (~1:33)
Screen: Table: Niyyətə görə tap

**AZ:** Lokator elementi təsvir edir. TestMarket Lab data-testid qarmaqları göndərir, get_by_test_id ən möhkəmidir. get_by_role və get_by_label həm də əlçatımlılığı yoxlayır, get_by_text isə ən kövrəkdir.

Say: Lokator elementi təsvir edir. Test Market Ləb deyta test ay di qarmaqları göndərir, get bay test ay di ən möhkəmidir. get bay roul və get bay leybl həm də əlçatımlılığı yoxlayır, get bay tekst isə ən kövrəkdir.

RU: Локатор описывает элемент. TestMarket Lab даёт атрибуты data-testid, get_by_test_id самый надёжный. get_by_role и get_by_label заодно проверяют доступность, а get_by_text самый хрупкий.

EN: A locator describes an element. TestMarket Lab ships data-testid hooks, and get_by_test_id is the sturdiest. get_by_role and get_by_label double as accessibility checks; get_by_text is the most brittle.

## s10  (~1:50)
Screen: Screenshot: images/login.png

**AZ:** Məsələn, get_by_label Email bu sahəni tapır. Lokatorlar tənbəldir: sən icra edəndə həll olunur, ona görə həmişə cari səhifəni hədəfləyir.

Say: Məsələn, get bay leybl imeyl bu sahəni tapır. Lokatorlar tənbəldir: sən icra edəndə həll olunur, ona görə həmişə cari səhifəni hədəfləyir.

RU: Например, get_by_label Email находит это поле. Локаторы ленивые: они разрешаются в момент действия, поэтому всегда указывают на текущую страницу.

EN: For example, get_by_label Email finds this field. Locators are lazy: they resolve when you act, so they always target the current page.

## s11  (~2:01)
Screen: Code: tests/test_login_ui.py (typed)

**AZ:** Əməliyyatlar istifadəçinin etdiyini edir: goto ilə get, fill ilə yaz, click ilə kliklə. Login testi məhz bu addımlardan başlayır.

Say: Əməliyyatlar istifadəçinin etdiyini edir: qou tu ilə get, fil ilə yaz, klik ilə kliklə. loqin testi məhz bu addımlardan başlayır.

RU: Действия делают то же, что пользователь: goto — перейти, fill — ввести, click — кликнуть. Тест входа начинается именно с этих шагов.

EN: Actions do what the user does: goto to navigate, fill to type, click to click. The login test starts with exactly these steps.

## s12  (~2:12)
Screen: Screenshot: images/login_filled.png

**AZ:** Hər əməliyyat icradan əvvəl elementin görünən və aktiv olmasını avtomatik gözləyir. Ona görə heç vaxt sleep səpmirsən. check, select_option, press və hover da belədir.

Say: Hər əməliyyat, icradan əvvəl elementin görünən və aktiv olmasını avtomatik gözləyir. Ona görə heç vaxt slip səpmirsən. çek, silekt opşın, pres və hovər da belədir.

RU: Каждое действие перед выполнением само ждёт, пока элемент станет видимым и активным. Поэтому никаких sleep. То же самое с check, select_option, press и hover.

EN: Every action automatically waits for the element to be visible and enabled first. So you never sprinkle sleep. check, select_option, press and hover work the same way.

## s13  (~2:25)
Screen: Code: tests/test_auto_wait.py (typed)

**AZ:** Flaky UI testlərinin bir nömrəli səbəbi səhifə ilə yarışmaqdır. Bu test bazanı reset edir, axtarışa keyboard yazır və Apply Filters-ə klikləyir.

Say: fleyki yu ay testlərinin bir nömrəli səbəbi, səhifə ilə yarışmaqdır. Bu test bazanı riset edir, axtarışa kibord yazır, və əplay filtərzə klikləyir.

RU: Главная причина нестабильных UI-тестов — гонка со страницей. Этот тест сбрасывает базу, вводит keyboard в поиск и нажимает Apply Filters.

EN: The number-one source of flaky UI tests is racing the page. This test resets the data, types keyboard into the search box and clicks Apply Filters.

## s14  (~2:37)
Screen: Code: tests/test_auto_wait.py (held)

**AZ:** Sleep yoxdur: expect siyahı sakitləşənə qədər təkrar cəhd edir. Biz sadəcə son vəziyyəti yazırıq: bir kart qalmalıdır və Mechanical Keyboard görünməlidir.

Say: slip yoxdur: ekspekt siyahı sakitləşənə qədər təkrar cəhd edir. Biz sadəcə son vəziyyəti yazırıq: bir kart qalmalıdır, və mekənikəl kibord görünməlidir.

RU: Никакого sleep: expect повторяет попытки, пока список не устоится. Мы просто описываем итоговое состояние: должна остаться одна карточка и быть видна Mechanical Keyboard.

EN: No sleep: expect retries until the list has settled. We just write the end state: one card should remain, and Mechanical Keyboard should be visible.

## s15  (~2:49)
Screen: Screenshot: images/search.png

**AZ:** Filtrdən sonra səhifə budur: tək kart, Mechanical Keyboard. Test məhz bu son vəziyyəti assert edir.

Say: Filtrdən sonra səhifə budur: tək kart, mekənikəl kibord. Test məhz bu son vəziyyəti əsört edir.

RU: Вот страница после фильтра: одна карточка, Mechanical Keyboard. Тест проверяет именно это итоговое состояние.

EN: Here's the page after filtering: a single card, Mechanical Keyboard. The test asserts exactly this end state.

## s16  (~2:57)
Screen: Terminal: outputs/autowait.txt

**AZ:** Test keçir, bir saniyə də gözləmə yazmadan.

Say: Test keçir, bir saniyə də gözləmə yazmadan.

RU: Тест проходит, без единой строчки ожидания.

EN: The test passes, without a single line of waiting.

## s17  (~3:01)
Screen: Table: Web-first assert-lər

**AZ:** Ən çox işlədilən web-first assert-lər bunlardır. Qayda sadədir: əməliyyatlar icra etmək üçün, expect isə assert etmək üçün avtomatik gözləyir.

Say: Ən çox işlədilən veb först əsörtlər bunlardır. Qayda sadədir: əməliyyatlar icra etmək üçün, ekspekt isə əsört etmək üçün avtomatik gözləyir.

RU: Вот самые частые web-first утверждения. Правило простое: действия автоматически ждут, чтобы выполниться, а expect — чтобы проверить.

EN: These are the most common web-first assertions. The rule is simple: actions auto-wait to act, and expect auto-retries to assert.

## s18  (~3:12)
Screen: Code: tests/test_login_ui.py (held)

**AZ:** İndi login axınının assert hissəsi. Valid login-dən sonra tətbiq əsas səhifəyə yönləndirir, uğur mesajı göstərir və başlıqda Login yerinə Logout çıxır.

Say: İndi loqin axınının əsört hissəsi. Valid loqindən sonra, tətbiq əsas səhifəyə yönləndirir, uğur mesajı göstərir, və başlıqda loqin yerinə loq aut çıxır.

RU: Теперь проверки сценария входа. После успешного входа приложение перенаправляет на главную, показывает сообщение об успехе, а в шапке вместо Login появляется Logout.

EN: Now the assert part of the login flow. After a valid login the app redirects home, shows a success flash, and the header swaps Login for Logout.

## s19  (~3:25)
Screen: Screenshot: images/home.png

**AZ:** Bu, login-dən sonrakı səhifədir: "Logged in" mesajı və sağ yuxarıda Logout. Daxili vəziyyəti yox, istifadəçinin gördüyünü assert edirik.

Say: Bu, loqindən sonrakı səhifədir: loqd in mesajı, və sağ yuxarıda loq aut. Daxili vəziyyəti yox, istifadəçinin gördüyünü əsört edirik.

RU: Это страница после входа: сообщение «Logged in» и Logout справа вверху. Мы проверяем не внутреннее состояние, а то, что видит пользователь.

EN: This is the page after login: the "Logged in" message and Logout at the top right. We assert what the user sees, not internal state.

## s20  (~3:35)
Screen: Terminal: outputs/login.txt

**AZ:** Login testi keçir. UI axını belədir: naviqasiya et, icra et, görünən nəticəni assert et.

Say: loqin testi keçir. yu ay axını belədir: naviqasiya et, icra et, görünən nəticəni əsört et.

RU: Тест входа проходит. UI-сценарий такой: перейди, выполни действие, проверь видимый результат.

EN: The login test passes. A UI flow is: navigate, act, assert the visible result.

## s21  (~3:43)
Screen: Code: tests/test_seed_then_ui.py (typed)

**AZ:** UI quraşdırması yavaş və kövrəkdir. Modul 5-in şablonu: requests ilə bazanı 15 məhsullu seed-ə reset et, sonra səhifənin 15 kart göstərdiyini yoxla.

Say: yu ay quraşdırması yavaş və kövrəkdir. Modul beşin şablonu: rikvests ilə bazanı on beş məhsullu sidə riset et, sonra səhifənin on beş kart göstərdiyini yoxla.

RU: Настройка через UI медленная и хрупкая. Шаблон модуля 5: через requests сбрось базу к исходным 15 товарам, затем проверь, что страница показывает 15 карточек.

EN: UI setup is slow and brittle. The Module 5 pattern: reset to the 15-product seed with requests, then check the page shows all 15 cards.

## s22  (~3:56)
Screen: Terminal: outputs/seed.txt

**AZ:** Keçir. Say etibarlıdır, çünki test əvvəlcə reset etdi. Onsuz başqa testlərin qoyduğu verilən səhifəni dəyişərdi.

Say: Keçir. Say etibarlıdır, çünki test əvvəlcə riset etdi. Onsuz, başqa testlərin qoyduğu verilən səhifəni dəyişərdi.

RU: Проходит. Счёт надёжен, потому что тест сначала сделал сброс. Без него данные других тестов изменили бы страницу.

EN: It passes. The count is reliable because the test reset first; without it, data from other tests would change what the page shows.

## s23  (~4:05)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: page fixture-i təzə tab verir. Elementləri niyyətə görə tap. Əməliyyatlar və expect özü gözləyir, sleep lazım deyil. Veriləni API ilə səp, UI ilə yoxla.

Say: Xülasə: peyc fiksçəri təzə tab verir. Elementləri niyyətə görə tap. Əməliyyatlar və ekspekt özü gözləyir, slip lazım deyil. Veriləni ey pi ay ilə səp, yu ay ilə yoxla.

RU: Итог: фикстура page даёт новую вкладку. Ищи элементы по смыслу. Действия и expect ждут сами, sleep не нужен. Данные заполняй через API, проверяй через UI.

EN: Summary: the page fixture gives a fresh tab. Find elements by intent. Actions and expect wait on their own, no sleep needed. Seed through the API, verify through the UI.

## s24  (~4:18)
Screen: Title card: Növbəti: Modul 7

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda böyüyən UI testlərini Page Object Model ilə səliqəyə salacağıq. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda böyüyən yu ay testlərini peyc obcekt madl ilə səliqəyə salacağıq. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле наведём порядок в растущих UI-тестах с помощью Page Object Model. До встречи!

EN: Do the exercises on the site. Next module we'll tame growing UI tests with the Page Object Model. See you!
