# Playwright Kursu, Modul 2: Lokatorların mənimsənilməsi

Lesson page: https://rufatmalikov.com/az/course/module-2/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 6:00 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Lokatorların mənimsənilməsi

**AZ:** Salam! Bu modulda Playwright-in ən vacib bacarığını öyrənirik: hər vəziyyət üçün düzgün lokator seçimini. Pis lokator testi qeyri-sabit edir, yaxşı lokator isə onu möhkəm saxlayır.

Say: Salam! Bu modulda, Pleyraytın ən vacib bacarığını öyrənirik: hər vəziyyət üçün düzgün lokator seçimini. Pis lokator testi qeyri-sabit edir, yaxşı lokator isə onu möhkəm saxlayır.

RU: Привет! В этом модуле изучаем самый важный навык Playwright: выбор правильного локатора для любой ситуации. Плохой локатор делает тест нестабильным, а хороший держит его крепко.

EN: Hi! In this module we learn Playwright's most important skill: choosing the right locator for every situation. A bad locator makes a test flaky; a good one keeps it solid.

## s02  (~0:14)
Screen: Bullet list: Bu dərsdə

**AZ:** Lokator prioritetini, getBy lokatorlarını və CSS-i görəcəyik. Sonra zəncir və filter ilə dəqiqləşdirməyi, cədvəl sıralarını və strict mode xətalarını TestMarket Lab üzərində işlədəcəyik.

Say: Lokator prioritetini, get bay lokatorlarını və si-es-esi görəcəyik. Sonra zəncir və filtır ilə dəqiqləşdirməyi, cədvəl sıralarını, və strikt moud xətalarını, Test Market Ləb üzərində işlədəcəyik.

RU: Посмотрим приоритет локаторов, локаторы getBy и CSS. Потом на TestMarket Lab разберём уточнение через цепочки и filter, строки таблиц и ошибки strict mode.

EN: We'll look at locator priority, the getBy locators and CSS. Then, on TestMarket Lab, we'll practice narrowing with chains and filter, table rows and strict mode errors.

## s03  (~0:29)
Screen: Bullet list: Lokator

**AZ:** Lokator Playwright-i səhifədəki elementə yönəldən ünvandır. O tənbəldir: elementi dərhal tutmur, hər əməliyyatda yenidən tapır və hazır olmasını gözləyir. click, fill, expect, hamısı lokatorla başlayır.

Say: Lokator, Pleyraytı səhifədəki elementə yönəldən ünvandır. O tənbəldir: elementi dərhal tutmur, hər əməliyyatda yenidən tapır, və hazır olmasını gözləyir. klik, fil, ekspekt, hamısı lokatorla başlayır.

RU: Локатор — это адрес, который направляет Playwright к элементу на странице. Он ленивый: не хватает элемент сразу, а находит его заново при каждом действии и ждёт готовности. click, fill, expect — всё начинается с локатора.

EN: A locator is the address that points Playwright at an element on the page. It's lazy: it doesn't grab the element right away, but finds it again on every action and waits until it's ready. click, fill, expect all start with a locator.

## s04  (~0:45)
Screen: Code: zerif-vs-davamli.js (typed)

**AZ:** Yuxarıda zərif lokatorlar: CSS sinifləri və DOM yolu, ilk dizayn dəyişikliyində sınır. Aşağıda davamlı lokatorlar: rol, label və test-id.

Say: Yuxarıda zərif lokatorlar: si-es-es sinifləri və dom yolu, ilk dizayn dəyişikliyində sınır. Aşağıda davamlı lokatorlar: rol, leybl və test ay-di.

RU: Сверху хрупкие локаторы: CSS-классы и путь по DOM ломаются при первом изменении дизайна. Снизу устойчивые: роль, label и test-id.

EN: At the top, fragile locators: CSS classes and a DOM path break at the first design change. Below, durable ones: role, label and test-id.

## s05  (~0:57)
Screen: Table: Tövsiyə olunan prioritet

**AZ:** Playwright-in tövsiyə etdiyi sıra belədir: əvvəlcə getByRole, formlar üçün getByLabel, label yoxdursa getByPlaceholder, linklər üçün getByText, sonra getByTestId, CSS və XPath isə son çıxış yoludur.

Say: Pleyraytın tövsiyə etdiyi sıra belədir: əvvəlcə get bay roul, formlar üçün get bay leybl, leybl yoxdursa get bay pleys-houldər, linklər üçün get bay tekst, sonra get bay test ay-di. si-es-es və eks-pas isə son çıxış yoludur.

RU: Рекомендуемый Playwright порядок: сначала getByRole, для форм getByLabel, без label — getByPlaceholder, для ссылок getByText, потом getByTestId, а CSS и XPath — последнее средство.

EN: Playwright's recommended order: getByRole first, getByLabel for forms, getByPlaceholder when there's no label, getByText for links, then getByTestId, and CSS and XPath as the last resort.

## s06  (~1:15)
Screen: Table: HTML → ARIA rolu

**AZ:** getByRole elementi ekran oxuyucunun gördüyü kimi tapır. Rol elementin nə olduğudur: düymə, link, başlıq. Əlçatan ad isə onun insan-oxunaqlı etiketidir, adətən görünən mətni.

Say: get bay roul, elementi ekran oxuyucunun gördüyü kimi tapır. Rol, elementin nə olduğudur: düymə, link, başlıq. Əlçatan ad isə, onun insan-oxunaqlı etiketidir, adətən görünən mətni.

RU: getByRole находит элемент так, как его видит скринридер. Роль — это то, чем элемент является: кнопка, ссылка, заголовок. А доступное имя — его понятная человеку метка, обычно видимый текст.

EN: getByRole finds an element the way a screen reader sees it. The role is what the element is: button, link, heading. The accessible name is its human-readable label, usually its visible text.

## s07  (~1:29)
Screen: Screenshot: images/login.png

**AZ:** Login səhifəsinə baxaq. Email sahəsinin görünən label-ı var, ona görə getByLabel ən yaxşı seçimdir. Log In düyməsi üçün isə rol button, ad Log In-dir. name olmadan getByRole bütün düymələrə uyğun gələrdi.

Say: Login səhifəsinə baxaq. imeyl sahəsinin görünən leyblı var, ona görə get bay leybl ən yaxşı seçimdir. Loq İn düyməsi üçün isə rol batın, ad Loq İndir. neym olmadan, get bay roul bütün düymələrə uyğun gələrdi.

RU: Посмотрим на страницу логина. У поля Email есть видимый label, поэтому getByLabel — лучший выбор. А для кнопки Log In роль button, имя Log In. Без name getByRole совпал бы со всеми кнопками.

EN: Let's look at the login page. The Email field has a visible label, so getByLabel is the best choice. For the Log In button the role is button and the name is Log In. Without name, getByRole would match every button.

## s08  (~1:46)
Screen: Code: tests/locators.spec.ts (held)

**AZ:** Bunu testə köçürək. Login köməkçisi Email və Password sahələrini getByLabel ilə doldurur, düyməni isə getByRole ilə, adı Log In olan düymə kimi klikləyir.

Say: Bunu testə köçürək. loqin köməkçisi, imeyl və Pasvörd sahələrini get bay leybl ilə doldurur. Düyməni isə get bay roul ilə, adı Loq İn olan düymə kimi klikləyir.

RU: Перенесём это в тест. Помощник login заполняет поля Email и Password через getByLabel, а кнопку нажимает через getByRole, как кнопку с именем Log In.

EN: Let's move this into a test. The login helper fills Email and Password with getByLabel, and clicks the button with getByRole, as the button named Log In.

## s09  (~1:59)
Screen: Table: Hansına müraciət etməli?

**AZ:** getByText linklər və müstəqil mətn üçündür, qismən uyğunluqdan qaçmaq üçün exact true əlavə et. getByPlaceholder yalnız həqiqətən label olmadıqda. getByTestId ən sabitidir, amma data-testid atributu markup-da olmalıdır.

Say: get bay tekst, linklər və müstəqil mətn üçündür. Qismən uyğunluqdan qaçmaq üçün, iqzekt tru əlavə et. get bay pleys-houldər, yalnız həqiqətən leybl olmadıqda. get bay test ay-di ən sabitidir, amma deyta test ay di atributu, səhifənin kodunda olmalıdır.

RU: getByText — для ссылок и отдельного текста; чтобы избежать частичного совпадения, добавь exact: true. getByPlaceholder — только когда label действительно нет. getByTestId самый стабильный, но атрибут data-testid должен быть в разметке.

EN: getByText is for links and standalone text; add exact: true to avoid partial matches. getByPlaceholder only when there's really no label. getByTestId is the most stable, but the data-testid attribute has to be in the markup.

## s10  (~2:19)
Screen: Code: tests/locators.spec.ts (held)

**AZ:** Məhsullar səhifəsində axtarış sahəsini placeholder ilə tapırıq. Apply Filters düyməsinin data-testid-i var, kartların da. Nəticədə bir kart qalmalıdır.

Say: Məhsullar səhifəsində axtarış sahəsini pleys-houldər ilə tapırıq. əplay filtərz düyməsinin deyta test ay dii var, kartların da. Nəticədə bir kart qalmalıdır.

RU: На странице товаров находим поле поиска по placeholder. У кнопки Apply Filters есть data-testid, и у карточек тоже. В итоге должна остаться одна карточка.

EN: On the products page we find the search box by its placeholder. The Apply Filters button has a data-testid, and so do the cards. In the end one card should remain.

## s11  (~2:32)
Screen: Code: css.js (typed)

**AZ:** CSS pis deyil, sadəcə daha az davamlıdır. ID və atribut seçiciləri sabitdir. Siniflər isə dizaynerlər stili dəyişəndə dəyişir.

Say: si-es-es pis deyil, sadəcə daha az davamlıdır. ay di və atribut seçiciləri sabitdir. Siniflər isə, dizaynerlər stili dəyişəndə dəyişir.

RU: CSS — это не плохо, просто менее устойчиво. Селекторы по ID и атрибутам стабильны, а классы меняются, когда дизайнеры меняют стили.

EN: CSS isn't bad, it's just less durable. ID and attribute selectors are stable; classes change when designers restyle.

## s12  (~2:42)
Screen: Bullet list: Lokatoru necə tapmaq

**AZ:** Lokatoru təxmin etmirsən, səhifədən oxuyursan. DevTools-da elementin rolunu, label-ını və test-id-sini görürsən. codegen sən klikləyəndə lokatorları özü yazır, page.pause isə Inspector-u Pick locator düyməsi ilə açır.

Say: Lokatoru təxmin etmirsən, səhifədən oxuyursan. Dev Tulzda elementin rolunu, leyblını və test ay-disini görürsən. koud cen, sən klikləyəndə lokatorları özü yazır. peyc poz isə, inspektoru Pik lokeytor düyməsi ilə açır.

RU: Локатор не угадывают, его читают со страницы. В DevTools видно роль, label и test-id элемента. codegen сам записывает локаторы, пока ты кликаешь, а page.pause открывает Inspector с кнопкой Pick locator.

EN: You don't guess a locator, you read it from the page. In DevTools you see the element's role, label and test-id. codegen writes locators for you as you click, and page.pause opens the Inspector with its Pick locator button.

## s13  (~3:00)
Screen: Code: zencir.js (typed)

**AZ:** Zəncir geniş başlayır və daralır: əvvəlcə konteyneri, sonra onun içindəki uşağı tapırsan. Uzun zəncir pulsuzdur, çünki o yalnız əməliyyat edəndə həll olunur.

Say: Zəncir geniş başlayır və daralır: əvvəlcə konteyneri, sonra onun içindəki uşağı tapırsan. Uzun zəncir pulsuzdur, çünki o, yalnız əməliyyat edəndə həll olunur.

RU: Цепочка начинается широко и сужается: сначала находишь контейнер, потом ребёнка внутри него. Длинная цепочка ничего не стоит, потому что она разрешается только при действии.

EN: A chain starts wide and narrows: first you find the container, then the child inside it. A long chain costs nothing, because it's resolved only when you act.

## s14  (~3:13)
Screen: Screenshot: images/products.png

**AZ:** Məhsullar səhifəsində on beş kart var və hamısında eyni Add to Cart düyməsi. Bizə məhz Wireless Mouse kartındakı düymə lazımdır.

Say: Məhsullar səhifəsində on beş kart var, və hamısında eyni Ed tu Kart düyməsi. Bizə məhz vayrləs maus kartındakı düymə lazımdır.

RU: На странице товаров пятнадцать карточек, и на всех одинаковая кнопка Add to Cart. Нам нужна именно кнопка в карточке Wireless Mouse.

EN: The products page has fifteen cards, all with the same Add to Cart button. We need the button in the Wireless Mouse card specifically.

## s15  (~3:23)
Screen: Code: tests/locators.spec.ts (held)

**AZ:** filter hasText bütün kartları mətnində Wireless Mouse olana daraldır, sonra həmin kartın içindəki düyməni getByRole ilə tapırıq. Sonda səbət sayğacı bir olmalıdır.

Say: filtır həz tekst, bütün kartları, mətnində vayrləs maus olana daraldır. Sonra, həmin kartın içindəki düyməni get bay roul ilə tapırıq. Sonda səbət sayğacı bir olmalıdır.

RU: filter с hasText сужает все карточки до той, где есть текст Wireless Mouse, а потом находим кнопку внутри неё через getByRole. В конце счётчик корзины должен быть равен одному.

EN: filter with hasText narrows all the cards down to the one containing Wireless Mouse, then we find the button inside it with getByRole. At the end, the cart counter should be one.

## s16  (~3:36)
Screen: Code: filter.js (held)

**AZ:** filter has isə uşaq elementə görə daraldır, məsələn pending badge-ı olan sıralar. Mətni bilirsənsə, nth əvəzinə filter işlət: indeks sıra dəyişəndə sınır, məzmun isə yox.

Say: filtır həz isə, uşaq elementə görə daraldır, məsələn, pendinq becı olan sıralar. Mətni bilirsənsə, ens əvəzinə filtır işlət: indeks, sıra dəyişəndə sınır, məzmun isə yox.

RU: filter с has сужает по дочернему элементу, например строки с бейджем pending. Если знаешь текст, используй filter вместо nth: индекс ломается при смене порядка, а содержимое — нет.

EN: filter with has narrows by a child element, for example rows with a pending badge. If you know the text, use filter instead of nth: an index breaks when the order changes, content doesn't.

## s17  (~3:50)
Screen: Code: tests/locators.spec.ts (held)

**AZ:** Admin dashboard-da bütün stat kartları eyni görünür. Kartı başlıq mətni ilə filtrləyib içindəki p elementini oxuyuruq: on beş məhsul.

Say: Admin deşbordda bütün stat kartları eyni görünür. Kartı başlıq mətni ilə filtrləyib, içindəki pi elementini oxuyuruq: on beş məhsul.

RU: На админ-дашборде все карточки статистики выглядят одинаково. Фильтруем карточку по тексту заголовка и читаем элемент p внутри: пятнадцать товаров.

EN: On the admin dashboard all the stat cards look the same. We filter the card by its heading text and read the p element inside: fifteen products.

## s18  (~4:01)
Screen: Screenshot: images/orders.png

**AZ:** Cədvəllər ən çətin lokator məsələsidir. Admin sifarişlər cədvəlində hər sırada müştəri, cəm, status badge-ı, select və Update düyməsi var.

Say: Cədvəllər, ən çətin lokator məsələsidir. Admin sifarişlər cədvəlində, hər sırada müştəri, cəm, status becı, silekt və Apdeyt düyməsi var.

RU: Таблицы — самая сложная задача для локаторов. В админской таблице заказов в каждой строке есть клиент, сумма, бейдж статуса, select и кнопка Update.

EN: Tables are the hardest locator challenge. In the admin orders table every row has a customer, a total, a status badge, a select and an Update button.

## s19  (~4:12)
Screen: Code: tests/locators.spec.ts (held)

**AZ:** Sıranı müştərinin adına görə filter hasText ilə tapırıq, sonra lazım olan xanaya zəncirləyirik. Burada badge delivered göstərməlidir.

Say: Sıranı müştərinin adına görə, filtır həz tekst ilə tapırıq, sonra lazım olan xanaya zəncirləyirik. Burada bec, dilivərd göstərməlidir.

RU: Находим строку по имени клиента через filter с hasText, а потом идём по цепочке к нужной ячейке. Здесь бейдж должен показывать delivered.

EN: We find the row by the customer's name with filter hasText, then chain to the cell we need. Here the badge should say delivered.

## s20  (~4:23)
Screen: Terminal: outputs/locators.txt

**AZ:** Beş testi işlədək. Bu videoda yalnız Chromium-da işlədirik və beşi də keçir.

Say: Beş testi işlədək. Bu videoda yalnız Kromiumda işlədirik, və beşi də keçir.

RU: Запустим пять тестов. В этом видео мы запускаем только в Chromium, и все пять проходят.

EN: Let's run the five tests. In this video we run only in Chromium, and all five pass.

## s21  (~4:29)
Screen: Code: tests/strict.spec.ts (typed)

**AZ:** İndi qəsdən səhv edək: məhsullar səhifəsində sadəcə button lokatoruna klikləyirik. Hansı düymə?

Say: İndi qəsdən səhv edək: məhsullar səhifəsində, sadəcə batın lokatoruna klikləyirik. Hansı düymə?

RU: Теперь ошибёмся нарочно: на странице товаров просто кликаем по локатору button. Какая именно кнопка?

EN: Now let's make a mistake on purpose: on the products page we just click the button locator. Which button?

## s22  (~4:37)
Screen: Terminal: outputs/strict.txt

**AZ:** Playwright əməliyyatdan imtina edir: lokator on yeddi elementə uyğun gəldi. Bu qəsdəndir, Playwright hansını nəzərdə tutduğunu təxmin etmir. Əsl çıxışda bu elementlərin siyahısı da var, hər biri üçün təklif olunan lokatorla, ekranda onu qısaltdım.

Say: Pleyrayt əməliyyatdan imtina edir: lokator on yeddi elementə uyğun gəldi. Bu qəsdəndir, Pleyrayt hansını nəzərdə tutduğunu təxmin etmir. Əsl çıxışda bu elementlərin siyahısı da var, hər biri üçün təklif olunan lokatorla, ekranda onu qısaltdım.

RU: Playwright отказывается выполнять действие: локатор совпал с семнадцатью элементами. Это сделано намеренно: Playwright не угадывает, какой ты имел в виду. В настоящем выводе есть и список этих элементов с предложенным локатором для каждого, на экране я его сократил.

EN: Playwright refuses the action: the locator matched seventeen elements. That's deliberate; Playwright won't guess which one you meant. The real output also lists those elements, each with a suggested locator; I shortened that list on screen.

## s23  (~4:56)
Screen: Code: strict-duzeltme.js (typed)

**AZ:** Düzəltməyin üç yolu var: rol və adla daha spesifik ol, konteynerə zəncirlə, və yalnız sıra zəmanətlidirsə first, last və ya nth işlət.

Say: Düzəltməyin üç yolu var: rol və adla daha spesifik ol, konteynerə zəncirlə, və yalnız sıra zəmanətlidirsə, först, last və ya ens işlət.

RU: Есть три способа исправить: уточнить ролью и именем, привязаться цепочкой к контейнеру и, только если порядок гарантирован, использовать first, last или nth.

EN: There are three ways to fix it: be more specific with role and name, chain to a container, and only if the order is guaranteed, use first, last or nth.

## s24  (~5:07)
Screen: Bullet list: Daha iki qayda

**AZ:** ID-də hash, UUID və ya zaman damğası varsa, onu lokator kimi işlətmə, məlumat yenilənəndə sınır. Əvəzinə sabit sinif, rol və ya test-id ilə filter işlət. Shadow DOM-dan narahat olma: getBy lokatorları onu avtomatik keçir.

Say: ay didə heş, yu-yu-ay-di və ya zaman damğası varsa, onu lokator kimi işlətmə, məlumat yenilənəndə sınır. Əvəzinə, sabit sinif, rol və ya test ay-di ilə filtır işlət. Şedou domdan narahat olma: get bay lokatorları onu avtomatik keçir.

RU: Если в ID есть хеш, UUID или метка времени, не используй его как локатор: он сломается при обновлении данных. Вместо этого используй стабильный класс, роль или test-id с filter. За shadow DOM не волнуйся: локаторы getBy проходят его автоматически.

EN: If an ID contains a hash, a UUID or a timestamp, don't use it as a locator; it breaks when the data changes. Use a stable class, role or test-id with filter instead. Don't worry about shadow DOM: getBy locators pierce it automatically.

## s25  (~5:26)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: əvvəlcə getByRole. Formlar üçün getByLabel, sabitlik üçün getByTestId. Bir nəhəng seçici əvəzinə kiçik lokatorları zəncirlə və filter ilə daralt. Strict mode xətasında first-ə qaçma, lokatoru daralt.

Say: Xülasə: əvvəlcə get bay roul. Formlar üçün get bay leybl, sabitlik üçün get bay test ay-di. Bir nəhəng seçici əvəzinə, kiçik lokatorları zəncirlə, və filtır ilə daralt. Strikt moud xətasında förstə qaçma, lokatoru daralt.

RU: Итог: сначала getByRole. Для форм getByLabel, для стабильности getByTestId. Вместо одного огромного селектора соединяй маленькие локаторы в цепочку и сужай через filter. При ошибке strict mode не беги к first, а уточни локатор.

EN: Summary: getByRole first. getByLabel for forms, getByTestId for stability. Instead of one giant selector, chain small locators and narrow with filter. On a strict mode error, don't run to first; narrow the locator.

## s26  (~5:44)
Screen: Title card: Növbəti: Modul 3

**AZ:** Saytda səkkiz tapşırıq səni gözləyir, aralarında admin cədvəli üzərində çətin tapşırıq da var. Növbəti modulda lokatorlarla əsl əməliyyatlar edəcəyik: klik, doldurma, dropdown, dialoq və daha çox. Görüşənədək!

Say: Saytda səkkiz tapşırıq səni gözləyir, aralarında admin cədvəli üzərində çətin tapşırıq da var. Növbəti modulda, lokatorlarla əsl əməliyyatlar edəcəyik: klik, doldurma, dropdaun, dialoq, və daha çox. Görüşənədək!

RU: На сайте тебя ждут восемь заданий, одно из них — сложное задание на админской таблице. В следующем модуле будем выполнять настоящие действия с локаторами: клики, заполнение, выпадающие списки, диалоги и многое другое. До встречи!

EN: Eight exercises are waiting on the site, including a challenge on the admin table. In the next module we'll do real actions with locators: clicks, filling, dropdowns, dialogs and more. See you!
