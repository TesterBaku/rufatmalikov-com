# Playwright Kursu, Modul 3: Əməliyyatlar və istifadəçi qarşılıqlı əlaqəsi

Lesson page: https://rufatmalikov.com/az/course/module-3/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 6:42 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Əməliyyatlar və qarşılıqlı əlaqə

**AZ:** Salam! Lokatorları öyrəndik, indi onlarla iş görmək vaxtıdır. Bu modulda real testdəki hər istifadəçi əməliyyatını keçirik: klikdən tutmuş dialoqlara və iframe-lərə qədər.

Say: Salam! Lokatorları öyrəndik, indi onlarla iş görmək vaxtıdır. Bu modulda, real testdəki hər istifadəçi əməliyyatını keçirik: klikdən tutmuş dialoqlara və ay-freymlərə qədər.

RU: Привет! Локаторы мы изучили, теперь пора с ними работать. В этом модуле проходим каждое действие пользователя в реальном тесте: от клика до диалогов и iframe.

EN: Hi! We've learned locators; now it's time to do things with them. In this module we cover every user action in a real test, from a click to dialogs and iframes.

## s02  (~0:13)
Screen: Bullet list: Bu dərsdə

**AZ:** Hər əməliyyatı TestMarket Lab üzərində real testlə işlədəcəyik. Yolda bir sürpriz də var: paralel işləyən testlərin bir-birinə mane olması.

Say: Hər əməliyyatı, Test Market Ləb üzərində real testlə işlədəcəyik. Yolda bir sürpriz də var: paralel işləyən testlərin bir-birinə mane olması.

RU: Каждое действие запустим реальным тестом на TestMarket Lab. По пути будет и сюрприз: параллельные тесты, которые мешают друг другу.

EN: We'll run every action as a real test against TestMarket Lab. There's a surprise along the way too: parallel tests getting in each other's way.

## s03  (~0:25)
Screen: Code: click.js (typed)

**AZ:** click ən çox işlətdiyin əməliyyatdır. dblclick sətirdə redaktə üçün, button right kontekst menyusu üçün. force true isə yoxlamaları atlayır: real istifadəçinin edə bilmədiyi kliki səssizcə keçirə bilər.

Say: klik ən çox işlətdiyin əməliyyatdır. dabl klik sətirdə redaktə üçün, batın rayt kontekst menyusu üçün. fors tru isə yoxlamaları atlayır: real istifadəçinin edə bilmədiyi kliki səssizcə keçirə bilər.

RU: click — самое частое действие. dblclick — для редактирования в строке, button right — для контекстного меню. А force: true пропускает проверки и может молча пропустить клик, который реальный пользователь сделать не смог бы.

EN: click is the action you'll use most. dblclick is for inline editing, button right for a context menu. force true skips the checks and can silently let through a click a real user could never make.

## s04  (~0:41)
Screen: Bullet list: Klikdən əvvəl Playwright gözləyir

**AZ:** Klikdən əvvəl Playwright özü yoxlayır: element görünürmü, aktivdirmi, sabitdirmi və üstünü başqa element örtmürmü. Ona görə testlərin böyük əksəriyyətində əl ilə gözləmə yazmağa ehtiyac yoxdur.

Say: Klikdən əvvəl Pleyrayt özü yoxlayır: element görünürmü, aktivdirmi, sabitdirmi, və üstünü başqa element örtmürmü. Ona görə, testlərin böyük əksəriyyətində əl ilə gözləmə yazmağa ehtiyac yoxdur.

RU: Перед кликом Playwright сам проверяет: виден ли элемент, активен ли, стабилен ли и не перекрыт ли другим элементом. Поэтому в подавляющем большинстве тестов ручные ожидания не нужны.

EN: Before a click Playwright checks on its own: is the element visible, enabled, stable, and not covered by another element. That's why most tests need no manual waits.

## s05  (~0:56)
Screen: Table: Sahəyə mətn yazmaq

**AZ:** fill sahəni təmizləyir və dəyəri bir hadisə ilə yazır, formların doxsan beş faizi üçün budur. pressSequentially isə hər klaviş üçün ayrıca hadisə göndərir, autocomplete kimi sahələr üçün. Köhnə kodda gördüyün type eyni şeydir, amma köhnəlib.

Say: fil, sahəni təmizləyir və dəyəri bir hadisə ilə yazır, formların doxsan beş faizi üçün budur. pres sikvenşəli isə, hər klaviş üçün ayrıca hadisə göndərir, otokompliyt kimi sahələr üçün. Köhnə kodda gördüyün tayp, eyni şeydir, amma köhnəlib.

RU: fill очищает поле и записывает значение одним событием — это для 95 процентов форм. pressSequentially отправляет отдельное событие на каждую клавишу — для полей вроде autocomplete. type из старого кода — то же самое, но устарело.

EN: fill clears the field and writes the value in one event; that's for 95 percent of forms. pressSequentially sends a separate event for every key, for fields like autocomplete. The type you see in old code is the same thing, but deprecated.

## s06  (~1:15)
Screen: Code: tests/actions/login-actions.spec.ts (held)

**AZ:** Saytdakı birinci tapşırıq: eyni login üç yolla. fill ilə, delay otuz millisaniyə ilə pressSequentially ilə, və şifrə sahəsində Enter basaraq.

Say: Saytdakı birinci tapşırıq: eyni loqin üç yolla. fil ilə, diley otuz millisaniyə ilə pres sikvenşəli ilə, və şifrə sahəsində Entər basaraq.

RU: Первое задание с сайта: один и тот же логин тремя способами. Через fill, через pressSequentially с delay 30 миллисекунд и нажатием Enter в поле пароля.

EN: The first exercise from the site: the same login three ways. With fill, with pressSequentially and a 30 millisecond delay, and by pressing Enter in the password field.

## s07  (~1:26)
Screen: Code: tests/actions/append.spec.ts (typed)

**AZ:** Tələni öz testimizlə yoxlayaq. Sahədə old value var. pressSequentially onu silmir, sonuna əlavə edir. fill isə həmişə əvvəlcə təmizləyir.

Say: Tələni öz testimizlə yoxlayaq. Sahədə ould velyu var. pres sikvenşəli onu silmir, sonuna əlavə edir. fil isə, həmişə əvvəlcə təmizləyir.

RU: Проверим ловушку своим тестом. В поле уже есть old value. pressSequentially его не стирает, а дописывает в конец. А fill всегда сначала очищает.

EN: Let's check the trap with our own test. The field already holds old value. pressSequentially doesn't erase it, it appends. fill always clears first.

## s08  (~1:37)
Screen: Terminal: outputs/login-actions.txt

**AZ:** Dörd test keçir. Bu videoda yalnız Chromium işlədirik və brauzeri ekranda açmırıq, amma fərq vaxtda görünür: fill testi təxminən 0.4 saniyə, pressSequentially 1.2 saniyə.

Say: Dörd test keçir. Bu videoda yalnız Kromium işlədirik, və brauzeri ekranda açmırıq, amma fərq vaxtda görünür: fil testi təxminən sıfır tam onda dörd saniyə, pres sikvenşəli isə bir tam onda iki saniyə.

RU: Четыре теста проходят. В этом видео мы запускаем только Chromium и не открываем браузер на экране, но разница видна по времени: тест с fill около 0,4 секунды, с pressSequentially — 1,2 секунды.

EN: Four tests pass. In this video we run only Chromium and don't open the browser on screen, but the difference shows in the timings: the fill test takes about 0.4 seconds, pressSequentially 1.2.

## s09  (~1:53)
Screen: Code: tests/actions/keyboard-actions.spec.ts (held)

**AZ:** locator press fokuslanmış elementə bir düymə göndərir, page keyboard press isə qlobaldır. Kombinasiyalar artı ilə yazılır: Control artı A hamısını seçir, Control artı C kopyalayır, Control artı V yapışdırır.

Say: lokeytor pres, fokuslanmış elementə bir düymə göndərir, peyc kibord pres isə qlobaldır. Kombinasiyalar artı ilə yazılır: Kontrol artı ey hamısını seçir, Kontrol artı si kopyalayır, Kontrol artı vi yapışdırır.

RU: locator.press отправляет одну клавишу в элемент с фокусом, а page.keyboard.press — глобально. Комбинации пишутся через плюс: Control+A выделяет всё, Control+C копирует, Control+V вставляет.

EN: locator.press sends one key to the focused element, while page.keyboard.press is global. Combinations are joined with a plus: Control+A selects all, Control+C copies, Control+V pastes.

## s10  (~2:10)
Screen: Terminal: outputs/keyboard.txt

**AZ:** Üç test keçir, kopyala-yapışdır da daxil. Düymə adlarında hərf böyüklüyü vacibdir: Control, Shift, Alt, Meta. Kiçik hərflə ctrl yazsan işləməyəcək.

Say: Üç test keçir, kopyala-yapışdır da daxil. Düymə adlarında hərf böyüklüyü vacibdir: Kontrol, Şift, Alt, Meta. Kiçik hərflə si-ti-ar-el yazsan, işləməyəcək.

RU: Три теста проходят, включая копирование и вставку. В именах клавиш важен регистр: Control, Shift, Alt, Meta. Если написать ctrl маленькими буквами, работать не будет.

EN: Three tests pass, copy and paste included. Case matters in key names: Control, Shift, Alt, Meta. Write ctrl in lowercase and it won't work.

## s11  (~2:23)
Screen: Code: checkbox.js (typed)

**AZ:** Checkbox üçün click əvəzinə check və uncheck işlət, niyyət koddan oxunur. setChecked true və ya false isə cari vəziyyətdən asılı olmayaraq konkret dəyəri qoyur. Radio düymələri də check ilə seçilir.

Say: Çekboks üçün klik əvəzinə çek və ançek işlət, niyyət koddan oxunur. set çekt tru və ya fols isə, cari vəziyyətdən asılı olmayaraq konkret dəyəri qoyur. Reydiou düymələri də çek ilə seçilir.

RU: Для checkbox вместо click используй check и uncheck — намерение читается из кода. setChecked с true или false ставит конкретное значение независимо от текущего состояния. Radio-кнопки тоже выбираются через check.

EN: For a checkbox, use check and uncheck instead of click; the intent reads straight from the code. setChecked true or false sets a specific state regardless of the current one. Radio buttons are picked with check too.

## s12  (~2:38)
Screen: Screenshot: images/filters.png

**AZ:** Məhsullar səhifəsində Category və Sort By həqiqi select elementləridir. Belə native dropdown-lar üçün selectOption işlədirik.

Say: Məhsullar səhifəsində Ketəqori və Sort Bay, həqiqi silekt elementləridir. Belə neytiv dropdaunlar üçün silekt opşın işlədirik.

RU: На странице товаров Category и Sort By — настоящие элементы select. Для таких нативных выпадающих списков используем selectOption.

EN: On the products page, Category and Sort By are real select elements. For native dropdowns like these we use selectOption.

## s13  (~2:48)
Screen: Code: tests/actions/product-filter-actions.spec.ts (held)

**AZ:** selectOption option-un value atributu ilə seçir, burada kiçik hərflə electronics. Görünən mətnlə seçmək üçün label ver. Value hərfə həssasdır: böyük E ilə Electronics value kimi uyğun gəlməz.

Say: silekt opşın, opşınun velyu atributu ilə seçir, burada kiçik hərflə ilektroniks. Görünən mətnlə seçmək üçün leybl ver. Velyu hərfə həssasdır: böyük E ilə İlektroniks, velyu kimi uyğun gəlməz.

RU: selectOption выбирает по атрибуту value у option, здесь electronics с маленькой буквы. Чтобы выбрать по видимому тексту, передай label. Value чувствителен к регистру: Electronics с большой E как value не совпадёт.

EN: selectOption picks by the option's value attribute, here lowercase electronics. To pick by visible text, pass label. Value is case-sensitive: Electronics with a capital E won't match as a value.

## s14  (~3:03)
Screen: Terminal: outputs/filter.txt

**AZ:** Üç filter testi keçir: value ilə, label ilə, və axtarış, kateqoriya, sıralama birlikdə.

Say: Üç filtır testi keçir: velyu ilə, leybl ilə, və axtarış, kateqoriya, sıralama birlikdə.

RU: Три теста фильтра проходят: по value, по label и поиск, категория и сортировка вместе.

EN: Three filter tests pass: by value, by label, and search, category and sort together.

## s15  (~3:11)
Screen: Code: custom-dropdown.js (typed)

**AZ:** Hər dropdown select deyil. DevTools-da div, ul, li görürsənsə, bu custom dropdown-dır və selectOption işləmir. Şablon həmişə eynidir: aç, menyunu waitFor ilə gözlə, seçimə klik et. Heç vaxt sabit waitForTimeout yox.

Say: Hər dropdaun, silekt deyil. Dev Tulzda div, yu-el, el-ay görürsənsə, bu kastəm dropdaundur, və silekt opşın işləmir. Şablon həmişə eynidir: aç, menyunu veyt for ilə gözlə, seçimə klik et. Heç vaxt sabit veyt for taymaut yox.

RU: Не каждый выпадающий список — select. Если в DevTools видишь div, ul, li — это кастомный dropdown, и selectOption не работает. Шаблон всегда один: открыть, дождаться меню через waitFor, кликнуть по варианту. Никогда не фиксированный waitForTimeout.

EN: Not every dropdown is a select. If DevTools shows div, ul and li, it's a custom dropdown and selectOption won't work. The pattern is always the same: open it, wait for the menu with waitFor, click the option. Never a fixed waitForTimeout.

## s16  (~3:28)
Screen: Table: TestMarket-də olmayan vidjetlər

**AZ:** TestMarket-də hover menyusu, təqvim və drag and drop yoxdur, ona görə bunları burada işlətmirik. Qısa: hover-dən sonra açılan elementi gözlə. Native tarix sahəsinə ISO formatda fill. Drag üçün əvvəl dragTo, işləməsə mouse down, move, up. Bunları saytdakı BrauzerLab missiyalarında məşq edə bilərsən.

Say: Test Marketdə hovər menyusu, təqvim və dreq end drop yoxdur, ona görə bunları burada işlətmirik. Qısa: hovərdən sonra açılan elementi gözlə. Native tarix sahəsinə ay-es-o formatda fil. Dreq üçün əvvəl dreq tu, işləməsə maus daun, muv, ap. Bunları saytdakı Brauzer Ləb missiyalarında məşq edə bilərsən.

RU: В TestMarket нет hover-меню, календаря и drag and drop, поэтому здесь мы их не запускаем. Коротко: после hover жди появившийся элемент. В нативное поле даты — fill в формате ISO. Для перетаскивания сначала dragTo, если не работает — mouse down, move, up. Всё это можно потренировать в миссиях BrauzerLab на сайте.

EN: TestMarket has no hover menu, date picker or drag and drop, so we don't run those here. In short: after hover, wait for the revealed element. Fill a native date field in ISO format. For dragging, try dragTo first, and if that fails, mouse down, move, up. You can practice these in the BrauzerLab missions on the site.

## s17  (~3:52)
Screen: Screenshot: images/checkout.png

**AZ:** İndi checkout formasına keçək. Dörd çatdırılma sahəsi və Place Order düyməsi. Testdən əvvəl beforeEach daxil olur, səbətə bir məhsul əlavə edir və bu səhifəni açır.

Say: İndi çekaut formasına keçək. Dörd çatdırılma sahəsi, və Pleys Ordər düyməsi. Testdən əvvəl bifor iç daxil olur, səbətə bir məhsul əlavə edir, və bu səhifəni açır.

RU: Теперь перейдём к форме checkout. Четыре поля доставки и кнопка Place Order. Перед тестом beforeEach входит в систему, добавляет товар в корзину и открывает эту страницу.

EN: Now on to the checkout form. Four shipping fields and a Place Order button. Before each test, beforeEach logs in, adds a product to the cart and opens this page.

## s18  (~4:05)
Screen: Code: tests/actions/checkout-actions.spec.ts (held)

**AZ:** Üç test var: formu fill ilə doldurub sifariş vermək, sahələri Tab ilə keçərək yazmaq, və boş formun göndərilmədiyini yoxlamaq.

Say: Üç test var: formu fil ilə doldurub sifariş vermək, sahələri Teb ilə keçərək yazmaq, və boş formun göndərilmədiyini yoxlamaq.

RU: Здесь три теста: заполнить форму через fill и оформить заказ, пройти поля через Tab, печатая значения, и проверить, что пустая форма не отправляется.

EN: There are three tests: fill the form and place the order, tab through the fields typing each value, and check that an empty form isn't submitted.

## s19  (~4:15)
Screen: Terminal: outputs/checkout-race.txt

**AZ:** Sürpriz: Tab testi çökdü, sifariş əvəzinə cart səhifəsinə qayıtdı. Səbəb: konfiqda fullyParallel true-dur, testlər iki worker-də eyni anda gedir. TestMarket-də səbət istifadəçiyə bağlıdır, birinci test sifariş verəndə ortaq səbəti boşaldır.

Say: Sürpriz: Teb testi çökdü, sifariş əvəzinə kart səhifəsinə qayıtdı. Səbəb: konfiqda fuli perəlel trudur, testlər iki vörkərdə eyni anda gedir. Test Marketdə səbət istifadəçiyə bağlıdır, birinci test sifariş verəndə, ortaq səbəti boşaldır.

RU: Сюрприз: тест с Tab упал и вместо заказа вернулся на страницу cart. Причина: в конфиге fullyParallel: true, тесты идут одновременно в двух worker. В TestMarket корзина привязана к пользователю, и первый тест, оформив заказ, опустошает общую корзину.

EN: Surprise: the Tab test failed and landed back on the cart page instead of an order. The reason: the config has fullyParallel true, so tests run at once in two workers. In TestMarket the cart belongs to the user, so when the first test places its order, it empties the shared cart.

## s20  (~4:34)
Screen: Code: fresh-user-fix.ts (typed)

**AZ:** Testlər eyni hesabı paylaşdığı üçün mane olurlar. Həll: hər test öz təzə istifadəçisini qeydiyyatdan keçirir və beləcə öz boş səbətini alır. Onda testlər paralel də işləsə, bir-birinə toxunmur.

Say: Testlər eyni hesabı paylaşdığı üçün, mane olurlar. Həll: hər test, öz təzə istifadəçisini qeydiyyatdan keçirir, və beləcə öz boş səbətini alır. Onda testlər paralel də işləsə, bir-birinə toxunmur.

RU: Тесты мешают друг другу, потому что делят один аккаунт. Решение: каждый тест регистрирует собственного нового пользователя и получает свою пустую корзину. Тогда даже при параллельном запуске тесты не задевают друг друга.

EN: The tests get in each other's way because they share one account. The fix: every test registers its own fresh user and so gets its own empty cart. Then even when the tests run in parallel, they don't touch each other.

## s21  (~4:50)
Screen: Terminal: outputs/checkout-fixed.txt

**AZ:** İndi yenə iki worker, amma üç test də keçir. Dərs: təsadüfi çökən test çox vaxt paylaşılan məlumatdan xəbər verir.

Say: İndi yenə iki vörkər, amma üç test də keçir. Dərs: təsadüfi çökən test, çox vaxt paylaşılan məlumatdan xəbər verir.

RU: Теперь снова два worker, но все три теста проходят. Урок: тест, который падает случайно, часто указывает на общие данные.

EN: Now it's two workers again, and all three tests pass. The lesson: a test that fails at random often points to shared data.

## s22  (~4:59)
Screen: Code: tests/actions/file-upload-actions.spec.ts (held)

**AZ:** setInputFiles əməliyyat sisteminin fayl dialoqunu tamamilə əvəz edir. Fayl yolu, yolların massivi və ya yaddaşdakı Buffer verə bilərsən. Playwright test fayllarını CommonJS kimi yüklədiyi üçün import.meta.dirname işləmir, ona görə burada və saytda __dirname yazırıq.

Say: set input faylz, əməliyyat sisteminin fayl dialoqunu tamamilə əvəz edir. Fayl yolu, yolların massivi, və ya yaddaşdakı Bafər verə bilərsən. Pleyrayt test fayllarını CommonJS kimi yüklədiyi üçün, import meta dirneym işləmir. Ona görə burada və saytda, dirneym yazırıq.

RU: setInputFiles полностью заменяет файловый диалог операционной системы. Можно передать путь, массив путей или Buffer в памяти. Playwright по умолчанию загружает тесты как CommonJS, поэтому import.meta.dirname не работает, и здесь и на сайте мы пишем __dirname.

EN: setInputFiles completely replaces the operating system's file dialog. You can pass a path, an array of paths or an in-memory Buffer. Playwright loads test files as CommonJS by default, so import.meta.dirname doesn't work; here and on the site we write __dirname.

## s23  (~5:20)
Screen: Code: tests/actions/dialog-actions.spec.ts (held)

**AZ:** Brauzer dialoqları üçün page on dialog dinləyicisini dialoqu açan klikdən əvvəl qeyd et. Sonra qeyd etsən, dialoq artıq açılıb avtomatik rədd olunub. accept qəbul edir, dismiss rədd edir, prompt-a isə accept mətnlə cavab verir.

Say: Brauzer dialoqları üçün, peyc on dayəloq dinləyicisini, dialoqu açan klikdən əvvəl qeyd et. Sonra qeyd etsən, dialoq artıq açılıb, avtomatik rədd olunub. əksept qəbul edir, dismis rədd edir, prompta isə əksept mətnlə cavab verir.

RU: Для диалогов браузера регистрируй слушатель page.on('dialog') до клика, который открывает диалог. Если зарегистрировать после, диалог уже открылся и автоматически отклонён. accept принимает, dismiss отклоняет, а на prompt accept отвечает текстом.

EN: For browser dialogs, register the page.on dialog listener before the click that opens the dialog. Register it afterwards and the dialog has already opened and been auto-dismissed. accept confirms, dismiss cancels, and for a prompt, accept answers with text.

## s24  (~5:39)
Screen: Code: tests/actions/iframe-actions.spec.ts (held)

**AZ:** iframe içindəki elementləri page lokatoru görmür. frameLocator iframe-ə girir və orada bütün adi lokator metodları işləyir. Ödəniş formaları çox vaxt məhz iframe içindədir.

Say: ay-freym içindəki elementləri, peyc lokatoru görmür. freym lokeytor, ay-freymə girir, və orada bütün adi lokator metodları işləyir. Ödəniş formaları, çox vaxt məhz ay-freym içindədir.

RU: Элементы внутри iframe не видны обычному локатору page. frameLocator заходит в iframe, и там работают все обычные методы локаторов. Платёжные формы чаще всего как раз внутри iframe.

EN: A page locator can't see elements inside an iframe. frameLocator steps into the iframe, and all the usual locator methods work there. Payment forms very often live inside an iframe.

## s25  (~5:53)
Screen: Terminal: outputs/upload.txt

**AZ:** Fayl yükləmə, üç dialoq və iki iframe testi: yeddisi də keçir.

Say: Fayl yükləmə, üç dialoq, və iki ay-freym testi: yeddisi də keçir.

RU: Загрузка файлов, три диалога и два теста с iframe: все семь проходят.

EN: File upload, three dialogs and two iframe tests: all seven pass.

## s26  (~5:59)
Screen: Table: Yaddaş vərəqi

**AZ:** Bütün modul bir cədvəldə: fill, press, check, selectOption, setInputFiles və frameLocator. Bunu yaddaş vərəqi kimi saxla.

Say: Bütün modul bir cədvəldə: fil, pres, çek, silekt opşın, set input faylz, və freym lokeytor. Bunu yaddaş vərəqi kimi saxla.

RU: Весь модуль в одной таблице: fill, press, check, selectOption, setInputFiles и frameLocator. Сохрани её как шпаргалку.

EN: The whole module in one table: fill, press, check, selectOption, setInputFiles and frameLocator. Keep it as a cheat sheet.

## s27  (~6:09)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: formlar üçün fill, xüsusi hallar üçün pressSequentially. Native select üçün selectOption, custom dropdown üçün klik, gözlə, klik. Dialoq dinləyicisi həmişə tetikdən əvvəl. Və paylaşılan məlumatla paralel test flaky testin hazır reseptidir.

Say: Xülasə: formlar üçün fil, xüsusi hallar üçün pres sikvenşəli. Neytiv silekt üçün silekt opşın, kastəm dropdaun üçün klik, gözlə, klik. Dialoq dinləyicisi həmişə tetikdən əvvəl. Və paylaşılan məlumatla paralel test, fleyki testin hazır reseptidir.

RU: Итог: fill для форм, pressSequentially для особых случаев. selectOption для нативного select, для кастомного dropdown — клик, ожидание, клик. Слушатель диалога всегда до триггера. А параллельные тесты с общими данными — готовый рецепт flaky-теста.

EN: Summary: fill for forms, pressSequentially for special cases. selectOption for a native select; click, wait, click for a custom dropdown. The dialog listener always goes before the trigger. And parallel tests on shared data are a ready-made recipe for a flaky test.

## s28  (~6:28)
Screen: Title card: Növbəti: Modul 4

**AZ:** Saytda yeddi tapşırıq və doqquz BrauzerLab missiyası səni gözləyir. Növbəti modulda expect-i tam öyrənirik: həm dəqiq, həm də zamanlamaya davamlı iddialar. Görüşənədək!

Say: Saytda yeddi tapşırıq, və doqquz Brauzer Ləb missiyası səni gözləyir. Növbəti modulda, ekspekti tam öyrənirik: həm dəqiq, həm də zamanlamaya davamlı iddialar. Görüşənədək!

RU: На сайте тебя ждут семь заданий и девять миссий BrauzerLab. В следующем модуле полностью разберём expect: точные и устойчивые ко времени проверки. До встречи!

EN: Seven exercises and nine BrauzerLab missions are waiting on the site. In the next module we learn expect in full: assertions that are both precise and robust to timing. See you!
