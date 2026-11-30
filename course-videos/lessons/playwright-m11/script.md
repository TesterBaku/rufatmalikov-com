# Playwright Kursu, Modul 11: Vizual, Mobil və Əlçatımlılıq testləri

Lesson page: https://rufatmalikov.com/az/course/module-11/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 6:46 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 11: Vizual testlər

**AZ:** Salam! Playwright kursunun on birinci moduluna xoş gəldin. Bu dərsdə test paketinə üç yeni imkan əlavə edəcəyik: vizual reqressiya, mobil cihaz emulyasiyası və avtomatik əlçatımlılıq auditi.

Say: Salam! Pleyrayt kursunun on birinci moduluna xoş gəldin. Bu dərsdə test paketinə üç yeni imkan əlavə edəcəyik: vizual reqressiya, mobil cihaz emulyasiyası, və avtomatik əlçatımlılıq auditi.

RU: Привет! Добро пожаловать в одиннадцатый модуль курса Playwright. В этом уроке добавим в набор тестов три новые возможности: визуальную регрессию, эмуляцию мобильных устройств и автоматический аудит доступности.

EN: Hi! Welcome to the eleventh module of the Playwright course. In this lesson we add three new capabilities to the suite: visual regression, mobile device emulation and automated accessibility audits.

## s02  (~0:15)
Screen: Bullet list: Bu dərsdə

**AZ:** UI-ı piksel səviyyəsində yoxlayacağıq, eyni testi telefon profilində işlədəcəyik və bir analyze çağırışı ilə WCAG pozuntularını tapacağıq.

Say: yu ay-ı piksel səviyyəsində yoxlayacağıq, eyni testi telefon profilində işlədəcəyik, və bir enəlayz çağırışı ilə vi-kaq pozuntularını tapacağıq.

RU: Проверим UI на уровне пикселей, запустим тот же тест в профиле телефона и одним вызовом analyze найдём нарушения WCAG.

EN: We'll check the UI pixel by pixel, run the same test on a phone profile, and find WCAG violations with a single analyze call.

## s03  (~0:26)
Screen: Code: tests/visual/product-card.spec.ts (typed)

**AZ:** Playwright ekran görüntüsü müqayisəsi ilə birlikdə gəlir, əlavə alət lazım deyil. Əvvəlcə kartın görünməsini gözləyirik, sonra ilk məhsul kartına toHaveScreenshot təkidini tətbiq edirik.

Say: Pleyrayt ekran görüntüsü müqayisəsi ilə birlikdə gəlir, əlavə alət lazım deyil. Əvvəlcə kartın görünməsini gözləyirik, sonra ilk məhsul kartına tu hev skrinşot təkidini tətbiq edirik.

RU: Playwright умеет сравнивать скриншоты из коробки, сторонний инструмент не нужен. Сначала ждём, пока карточка станет видимой, потом применяем к первой карточке товара проверку toHaveScreenshot.

EN: Playwright ships with screenshot comparison built in, no extra tool needed. First we wait for the card to be visible, then apply the toHaveScreenshot assertion to the first product card.

## s04  (~0:41)
Screen: Terminal: outputs/visual1.txt

**AZ:** İlk işlətmədə bazis faylı hələ yoxdur. Mesaj snapshot-un olmadığını deyir və Playwright faktiki şəkli həmin yerə yazır. Bizim versiyada bu ilk işlətmə uğursuz test kimi göstərilir, bu gözləniləndir.

Say: İlk işlətmədə bazis faylı hələ yoxdur. Mesaj snepşotun olmadığını deyir, və Pleyrayt faktiki şəkli həmin yerə yazır. Bizim versiyada bu ilk işlətmə uğursuz test kimi göstərilir, bu gözləniləndir.

RU: При первом запуске базового файла ещё нет. Сообщение говорит, что снапшота нет, и Playwright записывает фактическое изображение на его место. В нашей версии этот первый прогон показан как упавший тест, это ожидаемо.

EN: On the first run there is no baseline file yet. The message says the snapshot doesn't exist, and Playwright writes the actual image in its place. In our version this first run is shown as a failed test, which is expected.

## s05  (~0:57)
Screen: Terminal: outputs/snapls.txt

**AZ:** Bazis faylı spec faylının yanındakı snapshots qovluğundadır. Adına layihə adı və platforma əlavə olunur, çünki render əməliyyat sistemləri arasında fərqlənir.

Say: Bazis faylı spec faylının yanındakı snepşotlar qovluğundadır. Adına layihə adı və platforma əlavə olunur, çünki render əməliyyat sistemləri arasında fərqlənir.

RU: Базовый файл лежит в папке snapshots рядом со spec-файлом. К имени добавляются имя проекта и платформа, потому что рендеринг отличается между ОС.

EN: The baseline lives in the snapshots folder next to the spec file. The project name and platform are added to its name, because rendering differs between operating systems.

## s06  (~1:09)
Screen: Terminal: outputs/visual2.txt

**AZ:** İkinci işlətmə artıq bazis faylı ilə piksel-piksel müqayisə aparır, və test keçir.

Say: İkinci işlətmə artıq bazis faylı ilə piksel-piksel müqayisə aparır, və test keçir.

RU: Второй прогон уже сравнивает с базовым файлом пиксель за пикселем, и тест проходит.

EN: The second run compares against the baseline pixel by pixel, and the test passes.

## s07  (~1:16)
Screen: Terminal: outputs/put.txt

**AZ:** İndi UI-da bir dəyişiklik edək: API ilə ilk kartdakı məhsulun qiymətini doxsan doqquz dollar doxsan doqquz sentə dəyişirik.

Say: İndi yu ay-da bir dəyişiklik edək: ey pi ay ilə ilk kartdakı məhsulun qiymətini doxsan doqquz dollar, doxsan doqquz sentə dəyişirik.

RU: Теперь внесём изменение в UI: через API меняем цену товара из первой карточки на девяносто девять долларов девяносто девять центов.

EN: Now let's change the UI: through the API we set the price of the product in the first card to ninety-nine ninety-nine.

## s08  (~1:27)
Screen: Terminal: outputs/visual3.txt

**AZ:** Test uğursuz olur: iki yüz otuz yeddi piksel fərqlidir. Playwright gözlənilən, faktiki və diff şəkillərini test-results qovluğuna yazır.

Say: Test uğursuz olur: iki yüz otuz yeddi piksel fərqlidir. Pleyrayt gözlənilən, faktiki və dif şəkillərini test-results qovluğuna yazır.

RU: Тест падает: отличаются двести тридцать семь пикселей. Playwright записывает ожидаемое, фактическое и diff-изображения в папку test-results.

EN: The test fails: two hundred thirty-seven pixels differ. Playwright writes the expected, actual and diff images to the test-results folder.

## s09  (~1:38)
Screen: Screenshot: images/report-sbs.png

**AZ:** HTML reporter-da fərqi rahat görmək olur. Side by side görünüşündə solda gözlənilən on dörd doxsan doqquz, sağda faktiki doxsan doqquz doxsan doqquz var.

Say: eyç-ti-em-el riportərdə fərqi rahat görmək olur. sayd bay sayd görünüşündə, solda gözlənilən on dörd doxsan doqquz, sağda faktiki doxsan doqquz doxsan doqquz var.

RU: В HTML-отчёте разницу удобно увидеть. В режиме Side by side слева ожидаемые четырнадцать девяносто девять, справа фактические девяносто девять девяносто девять.

EN: The HTML reporter makes the difference easy to see. In the Side by side view, the expected fourteen ninety-nine is on the left and the actual ninety-nine ninety-nine on the right.

## s10  (~1:51)
Screen: Terminal: outputs/update.txt

**AZ:** Dəyişiklik qəsdəndirsə, bazis xəttini update-snapshots bayrağı və ya qısaca tire u ilə yeniləyirik. Amma bunu yalnız fərqi reporter-da gözdən keçirdikdən sonra et, yoxsa reqressiyalar xəbərsiz içəri sızır.

Say: Dəyişiklik qəsdəndirsə, bazis xəttini apdeyt snepşots bayrağı, və ya qısaca tire yu ilə yeniləyirik. Amma bunu yalnız fərqi reportda gözdən keçirdikdən sonra et, yoxsa reqressiyalar xəbərsiz içəri sızır.

RU: Если изменение намеренное, обновляем базовую линию флагом update-snapshots или коротко -u. Но только после просмотра разницы в отчёте, иначе регрессии проскользнут незаметно.

EN: If the change is intentional, we update the baseline with the update-snapshots flag, or -u for short. But only after reviewing the diff in the reporter, or regressions slip in unnoticed.

## s11  (~2:07)
Screen: Bullet list: Vizual testlər və CI

**AZ:** Vizual testlər mühitə həssasdır: şriftlər və kənar hamarlama OS-dan OS-a fərqlənir. Onları CI-da bir platformada, adətən Linux-da işlət, bazis xəttini də orada yarat və Windows ya macOS bazis xətlərini yanına qoyma.

Say: Vizual testlər mühitə həssasdır: şriftlər və kənar hamarlama, əməliyyat sistemindən asılı olaraq fərqlənir. Onları si ay-da bir platformada, adətən Linuksda işlət, bazis xəttini də orada yarat, və Vindouz ya mək o es bazis xətlərini yanına qoyma.

RU: Визуальные тесты чувствительны к окружению: шрифты и сглаживание отличаются между ОС. Запускай их в CI на одной платформе, обычно Linux, там же создавай базовую линию и не клади рядом базовые файлы Windows или macOS.

EN: Visual tests are environment-sensitive: fonts and anti-aliasing differ between operating systems. Run them in CI on one platform, usually Linux, create the baseline there, and never commit Windows or macOS baselines next to it.

## s12  (~2:27)
Screen: Code: snippets/mask.spec.ts (typed)

**AZ:** Bəzi sahələr hər yükləmədə dəyişir: vaxt damğaları, avatarlar, tövsiyə karuselləri. mask seçimi onları bərk düzbucaqlı ilə örtür, ətrafdakı düzən isə yenə müqayisə olunur.

Say: Bəzi sahələr hər yükləmədə dəyişir: vaxt damğaları, avatarlar, tövsiyə karuselləri. mask seçimi onları bərk düzbucaqlı ilə örtür, ətrafdakı düzən isə yenə müqayisə olunur.

RU: Некоторые области меняются при каждой загрузке: метки времени, аватары, карусели рекомендаций. Опция mask закрывает их сплошным прямоугольником, а остальная раскладка всё равно сравнивается.

EN: Some areas change on every load: timestamps, avatars, recommendation carousels. The mask option covers them with a solid box, while the layout around them is still compared.

## s13  (~2:40)
Screen: Code: snippets/tolerance.ts (typed)

**AZ:** maxDiffPixels uğursuzluqdan əvvəl fərqlənə biləcək piksellərin mütləq sayıdır, kiçik sabit ölçülü komponentlər üçün yaxşıdır. Onu bütün paket üçün konfiqurasiyada və ya bir təkiddə vermək olur. Piksel payı üçün maxDiffPixelRatio var, threshold isə piksellərin faizi deyil, piksel başına rəng tolerantlığıdır. fullPage isə bütün sürüşdürülə bilən sənədi çəkir.

Say: maks dif piksels, uğursuzluqdan əvvəl fərqlənə biləcək piksellərin mütləq sayıdır, kiçik sabit ölçülü komponentlər üçün yaxşıdır. Onu bütün paket üçün konfiqurasiyada, və ya bir təkiddə vermək olur. Piksel payı üçün maks dif piksel reyşio var, treşhold isə piksellərin faizi deyil, piksel başına rəng tolerantlığıdır. ful peyc isə bütün sürüşdürülə bilən sənədi çəkir.

RU: maxDiffPixels — абсолютное число пикселей, которые могут отличаться до падения теста; хорошо подходит для небольших компонентов фиксированного размера. Его можно задать в конфигурации для всего набора или в отдельной проверке. Для доли пикселей есть maxDiffPixelRatio, а threshold — это не процент пикселей, а допуск по цвету для каждого пикселя. А fullPage снимает весь прокручиваемый документ.

EN: maxDiffPixels is the absolute number of pixels that may differ before the test fails, good for small fixed-size components. You can set it in the config for the whole suite or on one assertion. For a share of pixels there is maxDiffPixelRatio, and threshold is not a percentage of pixels but a per-pixel colour tolerance. fullPage captures the whole scrollable document.

## s14  (~3:09)
Screen: Table: Hansı ekran görüntüsü?

**AZ:** Tək komponent üçün element ekran görüntüsü götür, səhifənin başqa yerindəki dəyişikliklər ona təsir etmir. Tam səhifə görüntüsü daha yavaşdır və daha böyük fayl yaradır. Hər halda əvvəlcə render-in bitməsini gözlə.

Say: Tək komponent üçün element ekran görüntüsü götür, səhifənin başqa yerindəki dəyişikliklər ona təsir etmir. Tam səhifə görüntüsü daha yavaşdır, və daha böyük fayl yaradır. Hər halda, əvvəlcə render-in bitməsini gözlə.

RU: Для одного компонента бери скриншот элемента: изменения в другом месте страницы на него не влияют. Полностраничный скриншот медленнее и даёт файлы больше. В любом случае сначала дождись окончания рендеринга.

EN: For a single component take an element screenshot, so changes elsewhere on the page don't affect it. A full-page screenshot is slower and creates bigger files. Either way, wait for rendering to finish first.

## s15  (~3:27)
Screen: Bullet list: Cihaz profili nə təyin edir?

**AZ:** Playwright devices xəritəsində hazır cihaz profilləri var. Profili yaymaq sadəcə ölçü dəyişmək deyil: klik əvəzinə toxunma hadisələri işləyir, meta viewport teqi nəzərə alınır və pointer coarse media sorğuları aktivləşir.

Say: Pleyrayt divaysız xəritəsində hazır cihaz profilləri var. Profili yaymaq sadəcə ölçü dəyişmək deyil: klik əvəzinə toxunma hadisələri işləyir, meta vyuport teqi nəzərə alınır, və pointer coarse media sorğuları aktivləşir.

RU: В карте devices у Playwright есть готовые профили устройств. Подставить профиль — не просто сменить размер: вместо кликов работают события касания, учитывается meta viewport и включаются медиазапросы pointer coarse.

EN: Playwright's devices map holds ready-made device profiles. Spreading a profile is more than a resize: touch events fire instead of clicks, the meta viewport tag is honored, and pointer coarse media queries kick in.

## s16  (~3:44)
Screen: Code: devices.js (typed)

**AZ:** Bu profillərin içində nə olduğunu görək. Kiçik skript devices xəritəsindən dörd cihazı oxuyub çap edir.

Say: Bu profillərin içində nə olduğunu görək. Kiçik skript divaysız xəritəsindən dörd cihazı oxuyub çap edir.

RU: Посмотрим, что внутри этих профилей. Небольшой скрипт читает из карты devices четыре устройства и печатает их.

EN: Let's see what's inside these profiles. A small script reads four devices from the devices map and prints them.

## s17  (~3:53)
Screen: Terminal: outputs/devices.txt

**AZ:** Bu versiyada iki yüz yeddi profil var. Diqqət et: iPhone 13 və iPad profilləri WebKit brauzerini, Pixel 5 isə Chromium-u tələb edir. Telefon profillərinin viewport hündürlüyü ekranın özündən kiçikdir.

Say: Bu versiyada iki yüz yeddi profil var. Diqqət et: ayfon on üç və iPad profilləri Vebkit brauzerini, piksel bey isə kromiumu tələb edir. Telefon profillərinin vyuport hündürlüyü ekranın özündən kiçikdir.

RU: В этой версии двести семь профилей. Обрати внимание: профили iPhone 13 и iPad требуют WebKit, а Pixel 5 — Chromium. Высота viewport у телефонных профилей меньше самого экрана.

EN: This version has two hundred seven profiles. Note: the iPhone 13 and iPad profiles need WebKit, while Pixel 5 needs Chromium. The viewport height of phone profiles is smaller than the screen itself.

## s18  (~4:09)
Screen: Code: playwright.config.ts (held)

**AZ:** Tövsiyə olunan yol cihazı ayrıca layihə kimi əlavə etməkdir. Belə ki, paketdəki hər test masaüstündə, Pixel 5-də və iPhone 13-də avtomatik işləyir.

Say: Tövsiyə olunan yol, cihazı ayrıca layihə kimi əlavə etməkdir. Belə ki, paketdəki hər test masaüstündə, piksel bey-də və ayfon on üç-də avtomatik işləyir.

RU: Рекомендуемый путь — добавить устройство отдельным проектом. Тогда каждый тест набора автоматически запускается на десктопе, на Pixel 5 и на iPhone 13.

EN: The recommended way is to add each device as its own project. Then every test in the suite runs automatically on desktop, Pixel 5 and iPhone 13.

## s19  (~4:21)
Screen: Code: tests/mobile/nav.spec.ts (held)

**AZ:** Telefonda TestMarket naviqasiyanı hamburger düyməsinin arxasında gizlədir. Test düymənin göründüyünü, linklərin isə menyu açılana qədər gizli qaldığını yoxlayır.

Say: Telefonda Test Market Ləb naviqasiyanı hamburger düyməsinin arxasında gizlədir. Test düymənin göründüyünü, linklərin isə menyu açılana qədər gizli qaldığını yoxlayır.

RU: На телефоне TestMarket прячет навигацию за кнопкой-гамбургером. Тест проверяет, что кнопка видна, а ссылки скрыты, пока меню не открыто.

EN: On a phone TestMarket hides the navigation behind a hamburger button. The test checks that the button is visible and the links stay hidden until the menu opens.

## s20  (~4:35)
Screen: Terminal: outputs/mobile.txt

**AZ:** Eyni test, layihəyə görə əks nəticə: mobile-chrome keçir, masaüstü chromium-da isə hamburger yoxdur. Responsiv reqressiya məhz belə görünür. mobile-safari WebKit tələb edir, bu mühitdə yalnız Chromium var, ona görə onu işlətmədik.

Say: Eyni test, layihəyə görə əks nəticə: mobayl krom keçir, masaüstü kromiumda isə hamburger yoxdur. Responsiv reqressiya məhz belə görünür. mobayl safari Vebkit tələb edir, bu mühitdə yalnız kromium var, ona görə onu işlətmədik.

RU: Один тест — противоположные результаты по проектам: mobile-chrome проходит, а на десктопном chromium гамбургера нет. Именно так выглядит регрессия адаптивной вёрстки. mobile-safari требует WebKit, а в этой среде есть только Chromium, поэтому его мы не запускали.

EN: Same test, opposite results per project: mobile-chrome passes, while desktop chromium has no hamburger. That's exactly what a responsive regression looks like. mobile-safari needs WebKit, and only Chromium is installed here, so we didn't run it.

## s21  (~4:53)
Screen: Code: snippets/context-options.ts (typed)

**AZ:** Context real istifadəçi şəraitini də simulyasiya edir. locale və timezoneId tarix, rəqəm formatı və saat qurşağına təsir edir. geolocation koordinatları geolocation icazəsi ilə birlikdə verilməlidir. Bütün bunlar cihaz profili ilə birləşir.

Say: Context real istifadəçi şəraitini də simulyasiya edir. lokal və taymzoun ay-di tarix, rəqəm formatı və saat qurşağına təsir edir. ciolokeyşın koordinatları, ciolokeyşın icazəsi ilə birlikdə verilməlidir. Bütün bunlar cihaz profili ilə birləşir.

RU: Контекст умеет симулировать и условия реального пользователя. locale и timezoneId влияют на формат дат, чисел и часовой пояс. Координаты geolocation нужно давать вместе с разрешением geolocation. Всё это сочетается с профилем устройства.

EN: A context can also simulate real user conditions. locale and timezoneId affect date and number formats and the time zone. geolocation coordinates must come together with the geolocation permission. All of this combines with a device profile.

## s22  (~5:12)
Screen: Terminal: outputs/npm-axe.txt

**AZ:** Əlçatımlılıq üçün axe-core mühərrikindən istifadə edirik. @axe-core/playwright paketini dev asılılığı kimi quraşdırırıq.

Say: Əlçatımlılıq üçün eks kor mühərrikindən istifadə edirik. eks kor pleyrayt paketini dev asılılığı kimi quraşdırırıq.

RU: Для доступности используем движок axe-core. Устанавливаем пакет @axe-core/playwright как dev-зависимость.

EN: For accessibility we use the axe-core engine. We install the @axe-core/playwright package as a dev dependency.

## s23  (~5:21)
Screen: Code: tests/a11y/a11y-scan.spec.ts (typed)

**AZ:** AxeBuilder səhifəyə qoşulur, brauzerin içində axe-core-u işlədir və nəticə qaytarır. violations qayda pozuntularının massividir, boş massiv sıfır pozuntu deməkdir.

Say: eks bildər səhifəyə qoşulur, brauzerin içində eks koru işlədir və nəticə qaytarır. vayoleyşınz qayda pozuntularının massividir, boş massiv sıfır pozuntu deməkdir.

RU: AxeBuilder подключается к странице, запускает axe-core внутри браузера и возвращает результат. violations — массив нарушений правил; пустой массив означает ноль нарушений.

EN: AxeBuilder attaches to the page, runs axe-core inside the browser and returns a result. violations is the array of rule failures; an empty array means zero violations.

## s24  (~5:34)
Screen: Terminal: outputs/a11y.txt

**AZ:** TestMarket Lab-ın ana səhifəsi skandan pozuntusuz keçir.

Say: Test Market Ləbın ana səhifəsi skandan pozuntusuz keçir.

RU: Главная страница TestMarket Lab проходит сканирование без нарушений.

EN: TestMarket Lab's home page passes the scan with no violations.

## s25  (~5:39)
Screen: Code: snippets/axe-options.ts (typed)

**AZ:** include ilə skanı bir komponentə daraldırıq, exclude ilə düzəldə bilmədiyin üçüncü tərəf widget-i çıxarırıq, disableRules ilə isə bir qaydanı söndürürük. İstisnaları az işlət və hər birinin səbəbini yaz.

Say: inklud ilə skanı bir komponentə daraldırıq, ikskulud ilə düzəldə bilmədiyin üçüncü tərəf vidceti çıxarırıq, disebl rulz ilə isə bir qaydanı söndürürük. İstisnaları az işlət, və hər birinin səbəbini yaz.

RU: Через include сужаем скан до одного компонента, через exclude убираем сторонний виджет, который не можем исправить, а disableRules отключает правило. Используй исключения редко и документируй причину каждого.

EN: include narrows the scan to one component, exclude drops a third-party widget you can't fix, and disableRules turns off a rule. Use exclusions sparingly and document the reason for each.

## s26  (~5:55)
Screen: Table: axe-in tez-tez tapdığı xətalar

**AZ:** Hər pozuntu qaydanın id-sini, impact səviyyəsini, kritikdən minora qədər, və uğursuz DOM elementlərini daşıyır. Ən çox rast gəlinənlər bunlardır: kontrast, alt mətni, etiketlər və düymə adları.

Say: Hər pozuntu qaydanın ay-di-sini, impakt səviyyəsini, kritikdən minora qədər, və uğursuz dom elementlərini daşıyır. Ən çox rast gəlinənlər bunlardır: kontrast, alt mətni, etiketlər və düymə adları.

RU: Каждое нарушение содержит id правила, уровень impact от critical до minor и упавшие DOM-элементы. Чаще всего встречаются: контраст, alt-текст, подписи полей и имена кнопок.

EN: Each violation carries the rule id, an impact level from critical to minor, and the failing DOM nodes. The most common ones are contrast, alt text, labels and button names.

## s27  (~6:11)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: ilk işlətmə uğursuz olur və bazis xəttini saxlayır, sonra hər işlətmə piksel-piksel müqayisə edir. Yeniləməni yalnız diff-ə baxdıqdan sonra et, vizual testləri bir OS-da saxla. Cihazları layihə kimi əlavə et, axe ilə isə violations boş olmalıdır.

Say: Xülasə: ilk işlətmə uğursuz olur və bazis xəttini saxlayır, sonra hər işlətmə piksel-piksel müqayisə edir. Yeniləməni yalnız difə baxdıqdan sonra et, vizual testləri bir əməliyyat sistemində saxla. Cihazları layihə kimi əlavə et, eks kor ilə isə vayoleyşınz boş olmalıdır.

RU: Итог: первый прогон падает, но сохраняет базовую линию, дальше каждый прогон сравнивает пиксели. Обновляй только после просмотра diff и держи визуальные тесты на одной ОС. Добавляй устройства как проекты, а в axe violations должен быть пустым.

EN: Summary: the first run fails but saves the baseline, then every run compares pixels. Update only after reviewing the diff, and keep visual tests on one OS. Add devices as projects, and with axe, violations must be empty.

## s28  (~6:33)
Screen: Title card: Növbəti: Modul 12

**AZ:** Saytdakı tapşırıqları və öz-özünü yoxlama suallarını həll et. Növbəti modulda testləri CI-da və Docker-də işlədəcək, hesabatları yayımlayacağıq. Görüşənədək!

Say: Saytdakı tapşırıqları və öz-özünü yoxlama suallarını həll et. Növbəti modulda testləri si ay-da və Docker-də işlədəcək, hesabatları yayımlayacağıq. Görüşənədək!

RU: Выполни задания и вопросы для самопроверки на сайте. В следующем модуле запустим тесты в CI и Docker и будем публиковать отчёты. До встречи!

EN: Do the exercises and self-check questions on the site. In the next module we'll run tests in CI and Docker and publish reports. See you!
