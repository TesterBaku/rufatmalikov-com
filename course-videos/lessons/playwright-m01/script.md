# Playwright Kursu, Modul 1: QA üçün JavaScript və TypeScript

Lesson page: https://rufatmalikov.com/az/course/module-1/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 5:57 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: QA üçün JavaScript və TypeScript

**AZ:** Salam! Bu modulda Playwright testləri yazmaq üçün lazım olan JavaScript və TypeScript-i öyrənirik, nə çox, nə az.

Say: Salam! Bu modulda, Pleyrayt testləri yazmaq üçün lazım olan Cava-skript və Tayp-skripti öyrənirik. Nə çox, nə az.

RU: Привет! В этом модуле изучаем JavaScript и TypeScript, которые нужны для тестов Playwright, ни больше ни меньше.

EN: Hi! In this module we learn the JavaScript and TypeScript you need to write Playwright tests, no more and no less.

## s02  (~0:09)
Screen: Bullet list: Bu dərsdə

**AZ:** Dəyişənlərdən başlayıb funksiyalara, import və exporta, sonra ən vacib mövzuya, async və await-ə keçəcəyik. Sonda tipləri, stack trace oxumağı və mühit dəyişənlərini görəcəksən.

Say: Dəyişənlərdən başlayıb, funksiyalara, import və eksporta, sonra ən vacib mövzuya, eysink və əveytə keçəcəyik. Sonda tipləri, stek treys oxumağı, və mühit dəyişənlərini görəcəksən.

RU: Начнём с переменных, перейдём к функциям, import и export, потом к самой важной теме — async и await. В конце типы, чтение stack trace и переменные окружения.

EN: We start with variables, move on to functions, import and export, then the most important topic, async and await. At the end: types, reading stack traces, and environment variables.

## s03  (~0:23)
Screen: Code: const-let.ts (typed)

**AZ:** Standart olaraq const istifadə et, yeni dəyər mənimsətmək lazım olanda let-ə keç, var-ı isə heç vaxt. const dəyişməzlik demək deyil: obyektin xüsusiyyətini dəyişə bilərsən, amma referansı yox.

Say: Standart olaraq konst istifadə et. Yeni dəyər mənimsətmək lazım olanda letə keç, varı isə heç vaxt. konst, dəyişməzlik demək deyil: obyektin xüsusiyyətini dəyişə bilərsən, amma referansı yox.

RU: По умолчанию используй const, когда нужно переприсвоить значение, переходи на let, а var не используй никогда. const не значит неизменность: свойство объекта менять можно, а саму ссылку нельзя.

EN: Use const by default, switch to let when you need to reassign, and never use var. const doesn't mean immutable: you can change an object's property, but not the reference.

## s04  (~0:38)
Screen: Code: exercises/mod1/exercise-1.ts (held)

**AZ:** Tapşırıqları sadə Node ilə, brauzersiz işlədirik: faylı exercises/mod1 qovluğunda yaradıb npx tsx ilə işə salırıq. Birinci tapşırıqda bir neçə xəta var.

Say: Tapşırıqları sadə Noud ilə, brauzersiz işlədirik: faylı eksersayzız mod van qovluğunda yaradıb, en-pi-eks ti-es-eks ilə işə salırıq. Birinci tapşırıqda bir neçə xəta var.

RU: Задания запускаем обычным Node, без браузера: создаём файл в папке exercises/mod1 и запускаем через npx tsx. В первом задании несколько ошибок.

EN: We run the exercises with plain Node, no browser: create the file in exercises/mod1 and run it with npx tsx. The first exercise has several bugs.

## s05  (~0:52)
Screen: Terminal: outputs/ex1-broken.txt

**AZ:** İşlədəndə ilk xəta dərhal çıxır: TypeError, sabit dəyişənə mənimsətmə. Node bizə faylı və dördüncü sətri də göstərir.

Say: İşlədəndə, ilk xəta dərhal çıxır: Tayp error, sabit dəyişənə mənimsətmə. Noud bizə faylı və dördüncü sətri də göstərir.

RU: При запуске сразу вылетает первая ошибка: TypeError, присваивание константе. Node показывает и файл, и четвёртую строку.

EN: When we run it, the first error appears right away: TypeError, assignment to a constant. Node also shows us the file and line four.

## s06  (~1:02)
Screen: Code: exercises/mod1/exercise-1-fixed.ts (held)

**AZ:** Düzəldək: var əvəzinə const, TIMEOUT üçün yeni dəyişən, user üçün let. console.log-u isə blokun içinə köçürürük, çünki let yalnız elan edildiyi fiqurlu mötərizələrin içində yaşayır.

Say: Düzəldək: var əvəzinə konst, taym aut üçün yeni dəyişən, yuzər üçün let. konsol loqu isə blokun içinə köçürürük, çünki let, yalnız elan edildiyi fiqurlu mötərizələrin içində yaşayır.

RU: Исправим: const вместо var, новая переменная для TIMEOUT, let для user. А console.log переносим внутрь блока, потому что let живёт только внутри фигурных скобок, где объявлен.

EN: Let's fix it: const instead of var, a new variable for TIMEOUT, let for user. And we move console.log inside the block, because let lives only inside the curly braces where it's declared.

## s07  (~1:16)
Screen: Terminal: outputs/ex1-fixed.txt

**AZ:** İndi fayl xətasız işləyir və gözlənilən nəticəni verir.

Say: İndi fayl xətasız işləyir, və gözlənilən nəticəni verir.

RU: Теперь файл работает без ошибок и даёт ожидаемый результат.

EN: Now the file runs without errors and gives the expected result.

## s08  (~1:21)
Screen: Code: exercises/mod1/strings.ts (typed)

**AZ:** Template literal backtick ilə yazılır və dollar fiqurlu mötərizə ilə dəyər yerləşdirir. Səhifə mətni qarışıq olur, ona görə includes, trim və toLowerCase gündəlik QA işidir.

Say: Templeyt literal, bektik ilə yazılır, və dollar fiqurlu mötərizə ilə dəyər yerləşdirir. Səhifə mətni qarışıq olur, ona görə inkludz, trim və tu lou-ər keys gündəlik kyu-ey işidir.

RU: Template literal пишется в обратных кавычках и подставляет значение через доллар и фигурные скобки. Текст на странице бывает грязным, поэтому includes, trim и toLowerCase — ежедневная работа QA.

EN: A template literal is written with backticks and inserts a value with dollar and curly braces. Page text is messy, so includes, trim and toLowerCase are everyday QA work.

## s09  (~1:36)
Screen: Terminal: outputs/strings.txt

**AZ:** Backtick ilə url-in dəyəri yerləşdi, tək dırnaqla isə mətn olduğu kimi qaldı. Metodlar true, false və təmizlənmiş mətn qaytarır.

Say: Bektik ilə yu-ar-elin dəyəri yerləşdi, tək dırnaqla isə mətn olduğu kimi qaldı. Metodlar tru, fols, və təmizlənmiş mətn qaytarır.

RU: С обратными кавычками значение url подставилось, а с одинарными текст остался как есть. Методы возвращают true, false и очищенный текст.

EN: With backticks the url value was inserted; with single quotes the text stayed as is. The methods return true, false and cleaned-up text.

## s10  (~1:46)
Screen: Code: exercises/mod1/numbers.js (typed)

**AZ:** Bu xalis JavaScript nümunəsidir. Rəqəmlə string qarışanda JavaScript tipləri özü çevirir, və bu tələ ola bilər.

Say: Bu, xalis Cava-skript nümunəsidir. Rəqəmlə strinq qarışanda, Cava-skript tipləri özü çevirir, və bu tələ ola bilər.

RU: Это пример на чистом JavaScript. Когда число смешивается со строкой, JavaScript сам преобразует типы, и это может быть ловушкой.

EN: This is a plain JavaScript example. When a number mixes with a string, JavaScript converts the types by itself, and that can be a trap.

## s11  (~1:56)
Screen: Terminal: outputs/numbers.txt

**AZ:** Beş çıx üç iki edir, amma beş üstəgəl üç əlli üç olur. Ona görə Number ilə açıq çevir və həmişə üç bərabərlik işarəsi ilə müqayisə et.

Say: Beş çıx üç iki edir, amma beş üstəgəl üç, əlli üç olur. Ona görə, Nambər ilə açıq çevir, və həmişə üç bərabərlik işarəsi ilə müqayisə et.

RU: Пять минус три даёт два, а пять плюс три — пятьдесят три. Поэтому преобразуй явно через Number и всегда сравнивай тройным равно.

EN: Five minus three gives two, but five plus three becomes fifty-three. So convert explicitly with Number and always compare with triple equals.

## s12  (~2:07)
Screen: Code: exercises/mod1/exercise-2.ts (held)

**AZ:** İkinci tapşırıqda test data qururuq. Spread ilə validCustomer-i kopyalayıb email və role-u dəyişirik, filter və map ilə aksesuarların adlarını, destructuring ilə isə email və role-u çıxarırıq.

Say: İkinci tapşırıqda test datası qururuq. Spred ilə velid kastəməri kopyalayıb, imeyl və roulu dəyişirik. filtır və mep ilə aksesuarların adlarını, distrakçərinq ilə isə imeyl və roulu çıxarırıq.

RU: Во втором задании строим тестовые данные. Через spread копируем validCustomer и меняем email и role, через filter и map получаем названия аксессуаров, а деструктуризацией достаём email и role.

EN: In exercise two we build test data. With spread we copy validCustomer and change email and role, with filter and map we get the accessory names, and destructuring pulls out email and role.

## s13  (~2:22)
Screen: Terminal: outputs/ex2.txt

**AZ:** Nəticə gözləndiyi kimidir. Yadda saxla: filter və map yeni array qaytarır, push, sort və splice isə orijinalı dəyişir.

Say: Nəticə gözləndiyi kimidir. Yadda saxla: filtır və mep yeni erey qaytarır, puş, sort və splays isə orijinalı dəyişir.

RU: Результат как ожидалось. Запомни: filter и map возвращают новый массив, а push, sort и splice меняют оригинал.

EN: The result is as expected. Remember: filter and map return a new array, while push, sort and splice change the original.

## s14  (~2:32)
Screen: Code: exercises/mod1/arrow-trap.ts (typed)

**AZ:** Arrow funksiyalar Playwright-də hər yerdədir, hər test gövdəsi də arrow funksiyadır. Tək ifadəli arrow dəyəri gizli qaytarır, amma fiqurlu mötərizə yazsan, return lazımdır.

Say: Erou funksiyalar Pleyraytda hər yerdədir. Hər test gövdəsi də erou funksiyadır. Tək ifadəli erou, dəyəri gizli qaytarır. Amma fiqurlu mötərizə yazsan, ritörn lazımdır.

RU: Стрелочные функции в Playwright повсюду, и тело каждого теста — тоже стрелочная функция. Стрелка с одним выражением возвращает значение неявно, но если пишешь фигурные скобки, нужен return.

EN: Arrow functions are everywhere in Playwright; every test body is one too. A single-expression arrow returns its value implicitly, but if you write curly braces you need return.

## s15  (~2:45)
Screen: Terminal: outputs/arrow.txt

**AZ:** triple və makeUserBad undefined qaytardı, çünki fiqurlu mötərizə funksiya gövdəsi kimi oxundu. Obyekti mötərizəyə alanda isə makeUser düzgün obyekt qaytarır.

Say: tripl və meyk yuzər bed, andifaynd qaytardı, çünki fiqurlu mötərizə funksiya gövdəsi kimi oxundu. Obyekti mötərizəyə alanda isə, meyk yuzər düzgün obyekt qaytarır.

RU: triple и makeUserBad вернули undefined, потому что фигурные скобки прочитались как тело функции. А когда объект взят в круглые скобки, makeUser возвращает правильный объект.

EN: triple and makeUserBad returned undefined, because the curly braces were read as a function body. Wrap the object in parentheses and makeUser returns a proper object.

## s16  (~2:58)
Screen: Table: Mötərizə ⇔ adlandırılmış

**AZ:** Playwright ES modulları istifadə edir. Adlandırılmış exportu fiqurlu mötərizə ilə, default exportu mötərizəsiz import edirsən. Faylda yalnız bir default ola bilər, export-u unutsan isə import undefined qaytarır.

Say: Pleyrayt, i-es modulları istifadə edir. Adlandırılmış eksportu fiqurlu mötərizə ilə, difolt eksportu mötərizəsiz import edirsən. Faylda yalnız bir difolt ola bilər. eksportu unutsan isə, import andifaynd qaytarır.

RU: Playwright использует ES-модули. Именованный экспорт импортируешь в фигурных скобках, экспорт по умолчанию — без скобок. В файле может быть только один default, а если забыть export, импорт вернёт undefined.

EN: Playwright uses ES modules. You import a named export with curly braces and a default export without them. A file can have only one default, and if you forget export, the import gives undefined.

## s17  (~3:15)
Screen: Bullet list: Qəhvə sifarişi

**AZ:** Bu, ən vacib bölmədir. Qəhvə sifarişini təsəvvür et: çek dərhal əlindədir, bu Promise-dir. await isə qəhvə hazır olana qədər piştaxtanın yanında gözləməkdir. Playwright demək olar ki, hər əməliyyatda Promise qaytarır.

Say: Bu, ən vacib bölmədir. Qəhvə sifarişini təsəvvür et: çek dərhal əlindədir, bu Promisdir. əveyt isə, qəhvə hazır olana qədər piştaxtanın yanında gözləməkdir. Pleyrayt, demək olar ki, hər əməliyyatda Promis qaytarır.

RU: Это самый важный раздел. Представь заказ кофе: чек у тебя сразу, это Promise. А await — это ждать у стойки, пока кофе будет готов. Playwright возвращает Promise почти из каждого действия.

EN: This is the most important section. Picture ordering coffee: you get the receipt right away, that's the Promise. await is waiting at the counter until the coffee is ready. Playwright returns a Promise from almost every action.

## s18  (~3:32)
Screen: Code: exercises/mod1/async-demo.ts (typed)

**AZ:** Sıranın necə dəyişdiyini özümüz görək. first await edilmir, third isə await edilir.

Say: Sıranın necə dəyişdiyini özümüz görək. först əveyt edilmir, sörd isə əveyt edilir.

RU: Посмотрим сами, как меняется порядок. first не ожидается через await, а third ожидается.

EN: Let's see for ourselves how the order changes. first is not awaited, third is.

## s19  (~3:39)
Screen: Terminal: outputs/async.txt

**AZ:** Nəticədə second first-dən qabağa keçdi, çünki first gözlənilmədi. third isə await edildiyi üçün fourth-dan əvvəl gəldi.

Say: Nəticədə, sekınd, förstdən qabağa keçdi, çünki först gözlənilmədi. sörd isə, əveyt edildiyi üçün, forsdan əvvəl gəldi.

RU: В итоге second обогнал first, потому что first не ждали. А third пришёл раньше fourth, потому что его ждали через await.

EN: As a result, second jumped ahead of first, because first wasn't awaited. third came before fourth, because it was awaited.

## s20  (~3:49)
Screen: Code: exercises/mod1/exercise-4.ts (held)

**AZ:** Dördüncü tapşırıqda saxta bir page obyekti var, runTest-də isə altı await əksikdir. İşlətməzdən əvvəl çıxış sırasını təxmin et.

Say: Dördüncü tapşırıqda saxta bir peyc obyekti var, ran testdə isə altı əveyt əksikdir. İşlətməzdən əvvəl, çıxış sırasını təxmin et.

RU: В четвёртом задании есть поддельный объект page, а в runTest не хватает шести await. Перед запуском угадай порядок вывода.

EN: Exercise four has a fake page object, and runTest is missing six awaits. Before running it, predict the output order.

## s21  (~3:59)
Screen: Terminal: outputs/ex4-broken.txt

**AZ:** Test tamamlandı yazılır, amma hələ heç bir əməliyyat bitməyib. Əsl testdə bu, login olmadan işləyən iddia deməkdir.

Say: Test tamamlandı yazılır, amma hələ heç bir əməliyyat bitməyib. Əsl testdə, bu, login olmadan işləyən iddia deməkdir.

RU: Печатается «Тест завершён», но ещё ни одно действие не закончилось. В настоящем тесте это проверка, которая выполняется без логина.

EN: It prints that the test is complete, yet no action has finished. In a real test, that's an assertion running without being logged in.

## s22  (~4:09)
Screen: Terminal: outputs/ex4-fixed.txt

**AZ:** Altı await əlavə edəndən sonra hər addım növbəti addımdan əvvəl bitir və sıra düzgündür.

Say: Altı əveyt əlavə edəndən sonra, hər addım növbəti addımdan əvvəl bitir, və sıra düzgündür.

RU: После добавления шести await каждый шаг заканчивается до следующего, и порядок правильный.

EN: After adding the six awaits, each step finishes before the next one, and the order is correct.

## s23  (~4:16)
Screen: Code: exercises/mod1/tip.ts (typed)

**AZ:** Tiplər xətanı kodu işlətməzdən əvvəl tutur. formatPrice rəqəm gözləyir, biz isə ona string veririk.

Say: Tiplər, xətanı kodu işlətməzdən əvvəl tutur. format prays rəqəm gözləyir, biz isə ona strinq veririk.

RU: Типы ловят ошибку до запуска кода. formatPrice ждёт число, а мы передаём строку.

EN: Types catch the error before you run the code. formatPrice expects a number, and we pass it a string.

## s24  (~4:25)
Screen: Terminal: outputs/types.txt

**AZ:** TypeScript yoxlayıcısı xətanı göstərir: string tipli arqument number tipli parametrə uyğun deyil. VS Code-da bunu qırmızı dalğalı xətt kimi görürsən.

Say: Tayp-skript yoxlayıcısı xətanı göstərir: strinq tipli arqument, nambər tipli parametrə uyğun deyil. Vi-es koudda bunu qırmızı dalğalı xətt kimi görürsən.

RU: Проверка TypeScript показывает ошибку: аргумент типа string не подходит параметру типа number. В VS Code это красная волнистая линия.

EN: The TypeScript checker shows the error: a string argument isn't assignable to a number parameter. In VS Code you see it as a red squiggly line.

## s25  (~4:37)
Screen: Code: interfaces.ts (typed)

**AZ:** Interface obyektin formasını təsvir edir, test data üçün əladır. Union tip role-u iki dəyərlə məhdudlaşdırır, sual işarəsi isə xüsusiyyəti istəyə bağlı edir.

Say: İnterfeys, obyektin formasını təsvir edir, test datası üçün əladır. Yunion tip, roulu iki dəyərlə məhdudlaşdırır, sual işarəsi isə xüsusiyyəti istəyə bağlı edir.

RU: Interface описывает форму объекта и отлично подходит для тестовых данных. Union-тип ограничивает role двумя значениями, а вопросительный знак делает свойство необязательным.

EN: An interface describes the shape of an object, great for test data. The union type limits role to two values, and the question mark makes a property optional.

## s26  (~4:50)
Screen: Terminal: outputs/trace.txt

**AZ:** Real bir Playwright xətası: yuxarıdan aşağı oxu. Test başlığı, sonra xəta tipi, sonra ox işarəsi ilə uğursuz sətir: loginButton undefined-dir. Ən altda öz fayllarına işarə edən stack sətirləri var.

Say: Real bir Pleyrayt xətası. Yuxarıdan aşağı oxu: test başlığı, sonra xəta tipi, sonra ox işarəsi ilə uğursuz sətir: login batın, andifaynddir. Ən altda, öz fayllarına işarə edən stek sətirləri var.

RU: Настоящая ошибка Playwright: читай сверху вниз. Заголовок теста, затем тип ошибки, затем строка со стрелкой: loginButton равен undefined. Внизу строки stack, указывающие на твои файлы.

EN: A real Playwright error: read it top to bottom. The test title, then the error type, then the failing line with the arrow: loginButton is undefined. At the bottom are the stack lines pointing at your own files.

## s27  (~5:06)
Screen: Code: exercises/mod1/exercise-6.ts (held)

**AZ:** URL-ləri və parolları test fayllarına yazma, process.env-dən oxu. İki sual işarəsi standart dəyər verir, məcburi dəyişən yoxdursa Error atırıq, CI-ı isə string-dən boolean-a çeviririk.

Say: yu ar elləri və parolları test fayllarına yazma, proses dot envdən oxu. İki sual işarəsi standart dəyər verir. Məcburi dəyişən yoxdursa, Error atırıq. si ayı isə strinqdən bulina çeviririk.

RU: Не пиши URL и пароли в тестовых файлах, читай их из process.env. Два вопросительных знака дают значение по умолчанию, при отсутствии обязательной переменной бросаем Error, а CI превращаем из строки в boolean.

EN: Don't write URLs and passwords into test files; read them from process.env. The double question mark gives a default, a missing required variable throws an Error, and CI is converted from a string to a boolean.

## s28  (~5:21)
Screen: Terminal: outputs/ex6.txt

**AZ:** getConfig dörd dəyəri qaytarır, isCI artıq əsl true-dur. Real layihədə bu dəyərlər .env faylından gəlir, onu isə həmişə gitignore-a əlavə et.

Say: get konfiq dörd dəyəri qaytarır, iz si-ay artıq əsl trudur. Real layihədə bu dəyərlər dot env faylından gəlir, onu isə həmişə git iqnora əlavə et.

RU: getConfig возвращает четыре значения, isCI уже настоящий true. В реальном проекте эти значения приходят из файла .env, и его всегда добавляй в gitignore.

EN: getConfig returns four values, and isCI is now a real true. In a real project these values come from a .env file, which you always add to gitignore.

## s29  (~5:33)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: standart olaraq const, lazım olsa let, heç vaxt var. Hər Playwright əməliyyatını await et. Stack trace-i yuxarıdan aşağı oxu. Sirləri kodda yox, process.env-də saxla.

Say: Xülasə: standart olaraq konst, lazım olsa let, heç vaxt var. Hər Pleyrayt əməliyyatını əveyt et. Stek treysi yuxarıdan aşağı oxu. Sirləri kodda yox, proses dot envdə saxla.

RU: Итог: по умолчанию const, при необходимости let, никогда var. Каждое действие Playwright — через await. Stack trace читай сверху вниз. Секреты храни не в коде, а в process.env.

EN: Summary: const by default, let if needed, never var. Await every Playwright action. Read stack traces top to bottom. Keep secrets in process.env, not in code.

## s30  (~5:47)
Screen: Title card: Növbəti: Modul 2

**AZ:** Saytdakı altı tapşırığı yerinə yetir. Növbəti modulda Playwright-in ən vacib bacarığını, lokatorları öyrənəcəyik. Görüşənədək!

Say: Saytdakı altı tapşırığı yerinə yetir. Növbəti modulda, Pleyraytın ən vacib bacarığını, lokatorları öyrənəcəyik. Görüşənədək!

RU: Выполни шесть заданий на сайте. В следующем модуле изучим самый важный навык Playwright — локаторы. До встречи!

EN: Do the six exercises on the site. In the next module we'll learn Playwright's most important skill: locators. See you!
