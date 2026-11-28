# Playwright Kursu, Modul 5: Avtomatik gözləmə

Lesson page: https://rufatmalikov.com/az/course/module-5/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 6:02 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 5: Avtomatik gözləmə

**AZ:** Salam! Playwright kursunun beşinci moduluna xoş gəldin. Bu dərsdə Playwright-in hər əməliyyatdan əvvəl nə etdiyini və hər waitForTimeout-u necə əvəz edəcəyimizi öyrənəcəyik.

Say: Salam! Pleyrayt kursunun beşinci moduluna xoş gəldin. Bu dərsdə Pleyraytın hər əməliyyatdan əvvəl nə etdiyini, və hər veyt for taymautu necə əvəz edəcəyimizi öyrənəcəyik.

RU: Привет! Добро пожаловать в пятый модуль курса Playwright. В этом уроке узнаем, что Playwright делает перед каждым действием и чем заменить каждый waitForTimeout.

EN: Hi! Welcome to the fifth module of the Playwright course. In this lesson we'll see what Playwright does before every action and how to replace every waitForTimeout.

## s02  (~0:13)
Screen: Bullet list: Bu dərsdə

**AZ:** Avtomatik gözləmədən başlayırıq, sonra sabit yuxuları ağıllı gözləmələrlə əvəz edirik. Sonda flaky testin kök səbəbini necə tapacağını görəcəksən.

Say: Avtomatik gözləmədən başlayırıq, sonra sabit yuxuları ağıllı gözləmələrlə əvəz edirik. Sonda fleyki testin kök səbəbini necə tapacağını görəcəksən.

RU: Начнём с автоожидания, затем заменим фиксированные паузы умными ожиданиями. В конце увидишь, как найти первопричину нестабильного теста.

EN: We start with auto-waiting, then replace fixed sleeps with smart waits. At the end you'll see how to find the root cause of a flaky test.

## s03  (~0:25)
Screen: Table: Actionability yoxlamaları

**AZ:** click, fill, hover kimi hər əməliyyat icra olunmazdan əvvəl beş yoxlamadan keçir: attached, visible, stable, receives events və enabled. Bunları sən yazmırsan, Playwright özü edir.

Say: klik, fil, hovər kimi hər əməliyyat, icra olunmazdan əvvəl beş yoxlamadan keçir: ətəçt, vizibl, steybl, risivz ivents, və ineybld. Bunları sən yazmırsan, Pleyrayt özü edir.

RU: Каждое действие — click, fill, hover — перед выполнением проходит пять проверок: attached, visible, stable, receives events и enabled. Их пишешь не ты, Playwright делает это сам.

EN: Every action, like click, fill or hover, passes five checks before it runs: attached, visible, stable, receives events and enabled. You don't write them; Playwright does it for you.

## s04  (~0:39)
Screen: Code: tests/starter/mod5/actionability.spec.js (held)

**AZ:** Gəlin yoxlayaq. Səhifəyə deaktiv bir düymə əlavə edirik, o yalnız bir yarım saniyə sonra aktiv olur. Klikdən əvvəl heç bir gözləmə yazmırıq.

Say: Gəlin yoxlayaq. Səhifəyə deaktiv bir düymə əlavə edirik, o yalnız bir yarım saniyə sonra aktiv olur. Klikdən əvvəl heç bir gözləmə yazmırıq.

RU: Давай проверим. Добавляем на страницу отключённую кнопку, которая становится активной только через полторы секунды. Перед кликом не пишем никакого ожидания.

EN: Let's test it. We add a disabled button to the page that only becomes enabled after one and a half seconds. We write no wait before the click.

## s05  (~0:50)
Screen: Terminal: outputs/actionability.txt

**AZ:** Birinci test keçir. click düymə aktiv olana qədər özü gözlədi, ona görə test təxminən üç saniyə çəkdi.

Say: Birinci test keçir. klik, düymə aktiv olana qədər özü gözlədi. Ona görə test təxminən üç saniyə çəkdi.

RU: Первый тест проходит. click сам дождался, пока кнопка станет активной, поэтому тест занял около трёх секунд.

EN: The first test passes. click waited by itself until the button was enabled, which is why the test took about three seconds.

## s06  (~0:59)
Screen: Terminal: outputs/actionability.txt

**AZ:** İkinci testdə düymə heç vaxt aktiv olmur. Call log göstərir ki, Playwright təkrar-təkrar yoxlayıb: element is not enabled. Standart vaxt aşımı 30 saniyədir, burada iki saniyə vermişik.

Say: İkinci testdə düymə heç vaxt aktiv olmur. kol loq göstərir ki, Pleyrayt təkrar-təkrar yoxlayıb: element ineybld deyil. Standart vaxt aşımı otuz saniyədir, burada iki saniyə vermişik.

RU: Во втором тесте кнопка так и не становится активной. Call log показывает, что Playwright проверял снова и снова: element is not enabled. Стандартный таймаут — 30 секунд, здесь мы дали две.

EN: In the second test the button never becomes enabled. The call log shows Playwright checking again and again: element is not enabled. The default timeout is 30 seconds; here we gave it two.

## s07  (~1:13)
Screen: Code: snippets/sleep-vs-expect.js (typed)

**AZ:** waitForTimeout testi sadəcə N millisaniyə dayandırır. Heç bir şərti yoxlamır, tətbiqin hazır olduğunu bilmir. Düzgün yol faktiki şərti gözləməkdir.

Say: veyt for taymaut, testi sadəcə müəyyən millisaniyə dayandırır. Heç bir şərti yoxlamır, tətbiqin hazır olduğunu bilmir. Düzgün yol, faktiki şərti gözləməkdir.

RU: waitForTimeout просто останавливает тест на N миллисекунд. Он не проверяет никакого условия и не знает, готово ли приложение. Правильный путь — ждать реальное условие.

EN: waitForTimeout just pauses the test for N milliseconds. It checks no condition and doesn't know whether the app is ready. The right way is to wait for the actual condition.

## s08  (~1:26)
Screen: Bullet list: Yuxu testi niyə flaky edir?

**AZ:** Sənin maşınında üç saniyə bəs edə bilər, amma CI serveri dörd dəfə yavaşdır. Tətbiq sürətlənəndə isə yuxu hər icrada vaxt israf edir. Yuxu testi hardware sürətinə bağlayır; onu yalnız debug üçün işlət və commit-dən əvvəl sil.

Say: Sənin maşınında üç saniyə bəs edə bilər, amma si ay serveri dörd dəfə yavaşdır. Tətbiq sürətlənəndə isə, yuxu hər icrada vaxt israf edir. Yuxu testi hardver sürətinə bağlayır. Onu yalnız dibaq üçün işlət, və komitdən əvvəl sil.

RU: На твоей машине трёх секунд может хватить, но CI-сервер в четыре раза медленнее. А когда приложение ускоряется, пауза тратит время при каждом запуске. Пауза привязывает тест к скорости железа; используй её только для отладки и удаляй перед коммитом.

EN: Three seconds may be enough on your machine, but the CI server is four times slower. And when the app gets faster, the sleep wastes time on every run. A sleep ties the test to hardware speed; use it only for debugging and remove it before committing.

## s09  (~1:44)
Screen: Code: tests/starter/mod5/search-before.spec.js (held)

**AZ:** Saytdakı birinci tapşırıq: hər addımdan sonra sabit yuxusu olan axtarış testi. Sonda isə count və page.url, ikisi də yenidən cəhd etməyən yoxlamalardır.

Say: Saytdakı birinci tapşırıq: hər addımdan sonra sabit yuxusu olan axtarış testi. Sonda isə kaunt və peyc yu ar el, ikisi də yenidən cəhd etməyən yoxlamalardır.

RU: Первое задание с сайта: тест поиска с фиксированной паузой после каждого шага. А в конце count и page.url — обе проверки без повторных попыток.

EN: The first exercise from the site: a search test with a fixed sleep after every step. And at the end, count and page.url, both checks that never retry.

## s10  (~1:57)
Screen: Terminal: outputs/search-before.txt

**AZ:** Bu dəfə keçdi, amma 7.7 saniyə çəkdi. Onun çoxu boş yerə gözləmədir.

Say: Bu dəfə keçdi, amma yeddi tam onda yeddi saniyə çəkdi. Onun çoxu, boş yerə gözləmədir.

RU: На этот раз прошёл, но занял 7,7 секунды. Большая часть — пустое ожидание.

EN: It passed this time, but it took 7.7 seconds. Most of that is waiting for nothing.

## s11  (~2:04)
Screen: Code: tests/starter/mod5/search.spec.js (typed)

**AZ:** İndi yuxuları silirik: fill və click artıq özü gözləyir. count-u not.toHaveCount(0) ilə, page.url-u isə toHaveURL ilə əvəz edirik.

Say: İndi yuxuları silirik: fil və klik artıq özü gözləyir. kauntu, nat tu həv kaunt sıfır ilə, peyc yu ar el-u isə tu həv yu ar el ilə əvəz edirik.

RU: Теперь удаляем паузы: fill и click уже ждут сами. count заменяем на not.toHaveCount(0), а page.url — на toHaveURL.

EN: Now we remove the sleeps: fill and click already wait on their own. We replace count with not.toHaveCount(0), and page.url with toHaveURL.

## s12  (~2:16)
Screen: Terminal: outputs/search.txt

**AZ:** Eyni test indi 1.9 saniyədə keçir, və artıq hardware sürətindən asılı deyil. Əksər yuxular yenidən cəhd etməyən assertion səbəbindən yazılır; veb-first expect qoyan kimi yuxu lazım olmur.

Say: Eyni test indi bir tam onda doqquz saniyədə keçir, və artıq hardver sürətindən asılı deyil. Əksər yuxular, yenidən cəhd etməyən əsörşın səbəbindən yazılır. veb först ekspekt qoyan kimi, yuxu lazım olmur.

RU: Тот же тест теперь проходит за 1,9 секунды и больше не зависит от скорости железа. Большинство пауз пишут из-за assertion без повторов; поставь web-first expect, и пауза не нужна.

EN: The same test now passes in 1.9 seconds and no longer depends on hardware speed. Most sleeps exist because of a non-retrying assertion; put in a web-first expect and the sleep isn't needed.

## s13  (~2:32)
Screen: Table: Əvvəl tetiklə, sonra gözlə

**AZ:** waitForURL brauzerin URL-i uyğun gələnə qədər gözləyir: string, glob və ya regex qəbul edir. Onu naviqasiyanı tetikleyən əməliyyatdan sonra çağır. Testdə toHaveURL, köməkçi metodlarda və page object-lərdə waitForURL üstün tut.

Say: veyt for yu ar el, brauzerin yu ar el-i uyğun gələnə qədər gözləyir: strinq, qlob, və ya recex qəbul edir. Onu naviqasiyanı tetikleyən əməliyyatdan sonra çağır. Testdə tu həv yu ar el, köməkçi metodlarda və peyc obcektlərdə veyt for yu ar el üstün tut.

RU: waitForURL ждёт, пока URL браузера не совпадёт: принимает строку, glob или регулярное выражение. Вызывай его после действия, которое запускает навигацию. В тестах предпочитай toHaveURL, в хелперах и page object — waitForURL.

EN: waitForURL waits until the browser URL matches: it takes a string, a glob or a regex. Call it after the action that triggers the navigation. Prefer toHaveURL in tests, and waitForURL in helpers and page objects.

## s14  (~2:52)
Screen: Code: tests/starter/mod5/checkout-redirect.spec.js (held)

**AZ:** İkinci tapşırıqda köhnə test URL-i yuxudan sonra page.url ilə sinxron yoxlayırdı. Yeni versiya əvvəlcə daxil olur, səbətə məhsul qoyur, sonra sifariş verir və toHaveURL ilə yönləndirməni gözləyir.

Say: İkinci tapşırıqda, köhnə test yu ar el-i yuxudan sonra, peyc yu ar el ilə sinxron yoxlayırdı. Yeni versiya əvvəlcə daxil olur, səbətə məhsul qoyur, sonra sifariş verir, və tu həv yu ar el ilə yönləndirməni gözləyir.

RU: Во втором задании старый тест проверял URL синхронно через page.url после паузы. Новая версия сначала входит, кладёт товар в корзину, затем оформляет заказ и ждёт редиректа через toHaveURL.

EN: In the second exercise, the old test checked the URL synchronously with page.url after a sleep. The new version logs in, puts a product in the cart, places the order and waits for the redirect with toHaveURL.

## s15  (~3:09)
Screen: Terminal: outputs/checkout-redirect.txt

**AZ:** Test keçir. Klik avtomatik gözləyir, toHaveURL isə yönləndirmə gələnə qədər yenidən cəhd edir.

Say: Test keçir. Klik avtomatik gözləyir, tu həv yu ar el isə yönləndirmə gələnə qədər yenidən cəhd edir.

RU: Тест проходит. Клик ждёт автоматически, а toHaveURL повторяет попытки, пока не придёт редирект.

EN: The test passes. The click waits automatically, and toHaveURL retries until the redirect arrives.

## s16  (~3:17)
Screen: Code: snippets/promise-all.js (typed)

**AZ:** waitForResponse konkret bir HTTP cavabını gözləyir. Amma onu klikdən sonra çağırsan, cavab sən dinləməyə başlamazdan əvvəl gələ bilər. Ona görə dinləyicini Promise.all ilə əməliyyatdan əvvəl qeydiyyata al.

Say: veyt for rispons, konkret bir eyç ti ti pi cavabını gözləyir. Amma onu klikdən sonra çağırsan, cavab sən dinləməyə başlamazdan əvvəl gələ bilər. Ona görə, dinləyicini promis ol ilə, əməliyyatdan əvvəl qeydiyyata al.

RU: waitForResponse ждёт конкретный HTTP-ответ. Но если вызвать его после клика, ответ может прийти раньше, чем ты начнёшь слушать. Поэтому регистрируй слушателя до действия через Promise.all.

EN: waitForResponse waits for a specific HTTP response. But if you call it after the click, the response may arrive before you start listening. So register the listener before the action with Promise.all.

## s17  (~3:34)
Screen: Code: tests/starter/mod5/real-app.spec.js (held)

**AZ:** Üçüncü tapşırıq real tətbiqdədir. TestMarket delay parametri ilə səhifəni qəsdən yavaşladır. Birinci test iki saniyəlik gecikməni yuxusuz gözləyir, ikincisi isə cavabı Promise.all ilə tutur.

Say: Üçüncü tapşırıq real tətbiqdədir. Test Market Ləb, diley parametri ilə səhifəni qəsdən yavaşladır. Birinci test iki saniyəlik gecikməni yuxusuz gözləyir, ikincisi isə cavabı promis ol ilə tutur.

RU: Третье задание — на реальном приложении. TestMarket может намеренно замедлить страницу параметром delay. Первый тест ждёт двухсекундную задержку без пауз, второй ловит ответ через Promise.all.

EN: The third exercise runs on the real app. TestMarket can slow a page down on purpose with the delay parameter. The first test waits out a two-second delay without sleeping, the second catches the response with Promise.all.

## s18  (~3:50)
Screen: Terminal: outputs/real-app.txt

**AZ:** Hər iki test keçir. Gecikməni dörd saniyəyə qaldırsan da test keçəcək, Playwright sadəcə bir az çox gözləyəcək.

Say: Hər iki test keçir. Gecikməni dörd saniyəyə qaldırsan da test keçəcək, Pleyrayt sadəcə bir az çox gözləyəcək.

RU: Оба теста проходят. Даже если поднять задержку до четырёх секунд, тест пройдёт — Playwright просто подождёт подольше.

EN: Both tests pass. Even if you raise the delay to four seconds the test will pass; Playwright will simply wait a bit longer.

## s19  (~3:59)
Screen: Table: Yüklənmə vəziyyətləri

**AZ:** waitForLoadState səhifənin yüklənmə vəziyyətini gözləyir. Amma goto artıq standart olaraq load-u gözləyir, ona görə goto-dan sonra load gözləmək demək olar ki, həmişə artıqdır.

Say: veyt for loud steyt, səhifənin yüklənmə vəziyyətini gözləyir. Amma qou tu artıq standart olaraq loudu gözləyir. Ona görə, qou tudan sonra loud gözləmək, demək olar ki, həmişə artıqdır.

RU: waitForLoadState ждёт состояния загрузки страницы. Но goto по умолчанию уже ждёт load, поэтому ждать load после goto почти всегда лишнее.

EN: waitForLoadState waits for a page load state. But goto already waits for load by default, so waiting for load after goto is almost always redundant.

## s20  (~4:14)
Screen: Bullet list: networkidle niyə təhlükəlidir?

**AZ:** networkidle ən təhlükəsiz seçim kimi görünür, amma müasir SPA-lar arxa planda sorğu göndərməyə davam edir, ona görə o heç vaxt gəlməyə bilər. Həm yavaşdır, həm də yanlış şeyi gözləyir. Playwright-in öz sənədləri də onu tövsiyə etmir.

Say: netvörk aydl ən təhlükəsiz seçim kimi görünür, amma müasir es pi ey-lar arxa planda sorğu göndərməyə davam edir, ona görə o heç vaxt gəlməyə bilər. Həm yavaşdır, həm də yanlış şeyi gözləyir. Pleyraytın öz sənədləri də onu tövsiyə etmir.

RU: networkidle кажется самым безопасным вариантом, но современные SPA продолжают слать фоновые запросы, поэтому он может так и не наступить. Он медленный и ждёт не того. Собственная документация Playwright его не рекомендует.

EN: networkidle looks like the safest choice, but modern SPAs keep sending background requests, so it may never arrive. It's slow, and it waits for the wrong thing. Playwright's own docs don't recommend it.

## s21  (~4:32)
Screen: Table: Yoxlama siyahısı

**AZ:** Test kod dəyişmədən bəzən keçirsə, bəzən yox, o flaky-dir, və demək olar ki, həmişə kök səbəbi var. Bu siyahını keç: yuxular, yenidən cəhd etməyən yoxlamalar, sinxron URL, çatışmayan Promise.all və force true.

Say: Test, kod dəyişmədən bəzən keçirsə, bəzən yox, o fleykidir, və demək olar ki, həmişə kök səbəbi var. Bu siyahını keç: yuxular, yenidən cəhd etməyən yoxlamalar, sinxron yu ar el, çatışmayan promis ol, və fors tru.

RU: Если тест без изменений кода то проходит, то падает, он нестабилен, и почти всегда у этого есть первопричина. Пройди по списку: паузы, проверки без повторов, синхронный URL, отсутствующий Promise.all и force: true.

EN: If a test sometimes passes and sometimes fails with no code change, it's flaky, and there's almost always a root cause. Walk this list: sleeps, non-retrying checks, a synchronous URL, a missing Promise.all, and force: true.

## s22  (~4:49)
Screen: Bullet list: Simptom → səbəb

**AZ:** force true bütün beş yoxlamanı atlayır və real problemi gizlədir. Simptoma da bax: yalnız CI-də sınırsa, yəqin yuxudur; yalnız paralel işləyəndə sınırsa, paylaşılan datadır. Həmişə eyni addımda sınırsa, bu flakiness deyil, real bug-dır.

Say: fors tru, bütün beş yoxlamanı atlayır, və real problemi gizlədir. Simptoma da bax: yalnız si ay-də sınırsa, yəqin yuxudur. Yalnız paralel işləyəndə sınırsa, paylaşılan datadır. Həmişə eyni addımda sınırsa, bu fleykilik deyil, real baqdır.

RU: force: true пропускает все пять проверок и скрывает реальную проблему. Смотри и на симптом: падает только в CI — скорее всего пауза; только при параллельном запуске — общие данные. Если всегда падает на одном шаге, это не нестабильность, а настоящий баг.

EN: force: true skips all five checks and hides the real problem. Look at the symptom too: fails only in CI, probably a sleep; only in parallel, shared data. If it always fails at the same step, that's not flakiness, it's a real bug.

## s23  (~5:08)
Screen: Code: snippets/action-timeout.js (typed)

**AZ:** Hər əməliyyat actionability yoxlamaları üçün standart olaraq 30 saniyəyə qədər gözləyir. Bunu bir əməliyyat üçün timeout ilə, ya da config-də actionTimeout ilə qlobal dəyişə bilərsən.

Say: Hər əməliyyat, əkşınəbiliti yoxlamaları üçün standart olaraq otuz saniyəyə qədər gözləyir. Bunu bir əməliyyat üçün taymaut ilə, ya da pleyrayt konfiq-də əkşın taymaut ilə, qlobal dəyişə bilərsən.

RU: Каждое действие по умолчанию ждёт проверки actionability до 30 секунд. Это можно изменить для одного действия через timeout или глобально через actionTimeout в конфиге.

EN: Each action waits up to 30 seconds for its actionability checks by default. You can change that for one action with timeout, or globally with actionTimeout in the config.

## s24  (~5:24)
Screen: Table: Nəyi gözləyirsən?

**AZ:** Sürətli olmalı şeylərdə vaxt aşımını azalt ki, real reqressiya 30 saniyə asılı qalmadan tez uğursuz olsun. Və bu cədvəli yadda saxla: hər gözləmənin öz düzgün aləti var.

Say: Sürətli olmalı şeylərdə vaxt aşımını azalt ki, real reqressiya otuz saniyə asılı qalmadan, tez uğursuz olsun. Və bu cədvəli yadda saxla: hər gözləmənin öz düzgün aləti var.

RU: Для того, что должно быть быстрым, уменьшай таймаут, чтобы реальная регрессия падала сразу, а не висела 30 секунд. И запомни эту таблицу: у каждого ожидания свой правильный инструмент.

EN: For things that should be fast, lower the timeout so a real regression fails quickly instead of hanging for 30 seconds. And remember this table: every kind of wait has its own right tool.

## s25  (~5:38)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: hər əməliyyat özü gözləyir. waitForTimeout həmişə yanlışdır. waitForResponse üçün Promise.all. SPA-da networkidle-dan çəkin. Və flakiness-in həmişə kök səbəbi var, onu tap.

Say: Xülasə: hər əməliyyat özü gözləyir. veyt for taymaut həmişə yanlışdır. veyt for rispons üçün promis ol. es pi ey-da netvörk aydldan çəkin. Və fleykiliyin həmişə kök səbəbi var, onu tap.

RU: Итог: каждое действие ждёт само. waitForTimeout всегда ошибка. Для waitForResponse — Promise.all. В SPA избегай networkidle. И у нестабильности всегда есть первопричина — найди её.

EN: Summary: every action waits on its own. waitForTimeout is always wrong. Promise.all for waitForResponse. Avoid networkidle in SPAs. And flakiness always has a root cause: find it.

## s26  (~5:52)
Screen: Title card: Növbəti: Modul 6

**AZ:** Saytdakı tapşırıqları yerinə yetir. Növbəti modulda test runner-i və playwright.config faylını öyrənəcəyik. Görüşənədək!

Say: Saytdakı tapşırıqları yerinə yetir. Növbəti modulda test ranəri, və pleyrayt konfiq faylını öyrənəcəyik. Görüşənədək!

RU: Выполни задания на сайте. В следующем модуле изучим test runner и файл playwright.config. До встречи!

EN: Do the exercises on the site. In the next module we'll learn the test runner and the playwright.config file. See you!
