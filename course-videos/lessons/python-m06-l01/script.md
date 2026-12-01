# Python Kursu, 06 Layihə missiyaları, Dərs 20

Lesson page: https://rufatmalikov.com/az/python/06-projects/calculator/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 3:10 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Layihə 1: Kalkulyator

**AZ:** Salam! Bu gün ilk əsl proqramını yazacaqsan: kalkulyator. İki ədəd, bir əməl, hazır nəticə.

Say: Salam! Bu gün ilk əsl proqramını yazacaqsan: kalkulyator. İki ədəd, bir əməl, hazır nəticə.

RU: Привет! Сегодня ты напишешь свою первую настоящую программу: калькулятор. Два числа, одно действие, готовый результат.

EN: Hi! Today you'll write your first real program: a calculator. Two numbers, one operation, a ready result.

## s02  (~0:07)
Screen: Bullet list: Bu modul fərqlidir

**AZ:** Bu modul fərqlidir: dərs yoxdur, layihə var. Hər səhifə öyrəndiklərini birləşdirən bir əsl proqramdır. Hazır kodu heç kim verməyəcək: plan var, qalanı səndədir.

Say: Bu modul fərqlidir: dərs yoxdur, layihə var. Hər səhifə, öyrəndiklərini birləşdirən, bir əsl proqramdır. Hazır kodu heç kim verməyəcək: plan var, qalanı səndədir.

RU: Этот модуль другой: уроков нет, есть проекты. Каждая страница — настоящая программа, которая объединяет всё, что ты выучил. Готовый код никто не даст: есть план, остальное за тобой.

EN: This module is different: no lessons, only projects. Each page is a real program that ties together what you've learned. Nobody hands you finished code: there's a plan, the rest is on you.

## s03  (~0:20)
Screen: Bullet list: Bu layihədə işlədəcəksən

**AZ:** Bu layihədə tanış alətləri işlədəcəksən: Modul 01-dən input və int, Modul 02-dən if, elif, else, və nəticəni gözəl göstərmək üçün f-string.

Say: Bu layihədə tanış alətləri işlədəcəksən: Modul sıfır birdən, input və int, Modul sıfır ikidən, if, elif, els, və nəticəni gözəl göstərmək üçün, ef strinq.

RU: В этом проекте ты используешь знакомые инструменты: input и int из модуля 01, if, elif, else из модуля 02 и f-строку, чтобы красиво показать результат.

EN: In this project you'll use familiar tools: input and int from Module 01, if, elif, else from Module 02, and an f-string to show the result nicely.

## s04  (~0:33)
Screen: Bullet list: Plan: 5 addım

**AZ:** Plan beş addımdır. İstifadəçidən birinci ədədi al, sonra ikinci ədədi. Sonra əməli al: üstəgəl, çıx, vur və ya böl. if və elif ilə əməli yoxla, nəticəni hesabla. Sonda f-string ilə çap et: 8 vur 2 bərabərdir 16.

Say: Plan beş addımdır. İstifadəçidən birinci ədədi al, sonra ikinci ədədi. Sonra əməli al: üstəgəl, çıx, vur, və ya böl. if və elif ilə əməli yoxla, nəticəni hesabla. Sonda ef strinq ilə çap et: səkkiz vur iki, bərabərdir on altı.

RU: План из пяти шагов. Получи от пользователя первое число, потом второе. Потом действие: плюс, минус, умножить или разделить. Проверь действие через if и elif и посчитай результат. В конце выведи его f-строкой: 8 * 2 = 16.

EN: The plan has five steps. Get the first number from the user, then the second. Then get the operation: plus, minus, times or divide. Check the operation with if and elif and compute the result. Finally print it with an f-string: 8 * 2 = 16.

## s05  (~0:51)
Screen: Playground: kalkulyator_basla.py → outputs/basla.txt (run)

**AZ:** Missiyanın başlanğıc kodu hazırdır: üç input sətri. Daxiletmələrdə sınaq ssenarisi var: 8, 2 və vurma. İşə salırıq. Hələ yalnız suallar görünür, çünki hesablama hissəsi yoxdur.

Say: Missiyanın başlanğıc kodu hazırdır: üç input sətri. Daxiletmələrdə, sınaq ssenarisi var: səkkiz, iki, və vurma. İşə salırıq. Hələ yalnız suallar görünür, çünki hesablama hissəsi yoxdur.

RU: Стартовый код миссии готов: три строки с input. В полях ввода уже есть тестовый сценарий: 8, 2 и умножение. Запускаем. Пока видны только вопросы, потому что вычислений ещё нет.

EN: The mission's starter code is ready: three input lines. The inputs box holds a test scenario: 8, 2 and times. We run it. For now only the questions show, because there's no calculation part yet.

## s06  (~1:05)
Screen: Playground: kalkulyator_basla.py → outputs/basla.txt (held)

**AZ:** Diqqət: ədədləri int ilə çeviririk, əməli isə yox. Üstəgəl, vurma kimi işarələr mətndir, onları ədədə çevirmək olmaz. Daxiletmələrdəki dəyərlər isə ekranda görünmür, birbaşa input-a gedir.

Say: Diqqət: ədədləri int ilə çeviririk, əməli isə yox. Üstəgəl, vurma kimi işarələr, mətndir, onları ədədə çevirmək olmaz. Daxiletmələrdəki dəyərlər isə ekranda görünmür, birbaşa inputa gedir.

RU: Внимание: числа мы переводим через int, а действие — нет. Знаки вроде плюса и умножения — это текст, их нельзя превратить в число. А значения из полей ввода на экране не видны, они сразу идут в input.

EN: Note: we convert the numbers with int, but not the operation. Signs like plus and times are text, you can't turn them into a number. And the values from the inputs box don't show on screen, they go straight into input.

## s07  (~1:20)
Screen: Table: Hər əməl üçün bir qol

**AZ:** Dördüncü addım belə düşünülür: hər əməl üçün bir qol. Əməl üstəgəldirsə topla, çıxdırsa çıx, vurmadırsa vur, bölmədirsə böl. Birinci qol if olur, qalanları elif.

Say: Dördüncü addım belə düşünülür: hər əməl üçün, bir qol. Əməl üstəgəldirsə, topla, çıxdırsa, çıx, vurmadırsa, vur, bölmədirsə, böl. Birinci qol, if olur, qalanları, elif.

RU: Четвёртый шаг продумываем так: для каждого действия своя ветка. Если плюс — складываем, если минус — вычитаем, если умножить — умножаем, если разделить — делим. Первая ветка — if, остальные — elif.

EN: Think of step four like this: one branch per operation. If it's plus, add; minus, subtract; times, multiply; divide, divide. The first branch is if, the rest are elif.

## s08  (~1:34)
Screen: Playground: kalkulyator.py → outputs/vurma.txt (typed, run)

**AZ:** Gəl iki qolu yazaq: üstəgəl və vurma. Qalan ikisini sonra özün əlavə edəcəksən. Daxiletmələr eynidir: 8, 2 və vurma. İşə salırıq.

Say: Gəl iki qolu yazaq: üstəgəl, və vurma. Qalan ikisini sonra özün əlavə edəcəksən. Daxiletmələr eynidir: səkkiz, iki, və vurma. İşə salırıq.

RU: Давай напишем две ветки: плюс и умножение. Остальные две ты потом добавишь сам. Значения те же: 8, 2 и умножение. Запускаем.

EN: Let's write two branches: plus and times. You'll add the other two yourself later. The inputs are the same: 8, 2 and times. We run it.

## s09  (~1:45)
Screen: Playground: kalkulyator.py → outputs/vurma.txt (held)

**AZ:** Nəticə: 8 vur 2 bərabərdir 16. Əməl vurma olduğu üçün elif qolu işlədi, f-string isə ədədləri və cavabı bir sətirdə gözəl göstərdi. Yoxlayıcı da məhz 16 gözləyir.

Say: Nəticə: səkkiz vur iki, bərabərdir on altı. Əməl vurma olduğu üçün, elif qolu işlədi, ef strinq isə, ədədləri və cavabı bir sətirdə gözəl göstərdi. Yoxlayıcı da, məhz on altı gözləyir.

RU: Результат: 8 * 2 = 16. Действие — умножение, поэтому сработала ветка elif, а f-строка красиво показала числа и ответ в одной строке. Проверка ждёт именно 16.

EN: The result: 8 * 2 = 16. The operation was times, so the elif branch ran, and the f-string showed the numbers and the answer neatly on one line. The checker expects exactly 16.

## s10  (~2:00)
Screen: Playground: kalkulyator.py → outputs/toplama.txt (run)

**AZ:** İndi kodu yox, Daxiletmələri dəyişək: 15, 27 və üstəgəl. Yenidən işə salırıq: 15 üstəgəl 27 bərabərdir 42. Bu dəfə if qolu işlədi.

Say: İndi kodu yox, Daxiletmələri dəyişək: on beş, iyirmi yeddi, və üstəgəl. Yenidən işə salırıq: on beş üstəgəl iyirmi yeddi, bərabərdir qırx iki. Bu dəfə, if qolu işlədi.

RU: Теперь поменяем не код, а значения ввода: 15, 27 и плюс. Запускаем снова: 15 + 27 = 42. На этот раз сработала ветка if.

EN: Now let's change the inputs, not the code: 15, 27 and plus. We run it again: 15 + 27 = 42. This time the if branch ran.

## s11  (~2:13)
Screen: Playground: kalkulyator.py → outputs/cixma.txt (run)

**AZ:** Bəs çıxma yazsaq? 8, 2 və çıx. İşə salırıq və... cavab yoxdur. Xəta da yoxdur, sadəcə heç bir qol uyğun gəlmədi. Bu qolu sən əlavə edəcəksən.

Say: Bəs çıxma yazsaq? Səkkiz, iki, və çıx. İşə salırıq, və... cavab yoxdur. Xəta da yoxdur, sadəcə heç bir qol uyğun gəlmədi. Bu qolu, sən əlavə edəcəksən.

RU: А если написать минус? 8, 2 и минус. Запускаем и... ответа нет. Ошибки тоже нет, просто ни одна ветка не подошла. Эту ветку добавишь ты.

EN: And if we enter minus? 8, 2 and minus. We run it and... no answer. No error either, simply no branch matched. You'll add that branch.

## s12  (~2:26)
Screen: Bullet list: Özün tamamla

**AZ:** Saytda kalkulyatoru tamamla: çıxma və bölmə qollarını əlavə et. Bölmənin cavabı onluq kəsr olur: 8 bölünsün 2, 4.0. Bonus: tanımadığı əməl üçün else qolu «Belə əməl bilmirəm» desin.

Say: Saytda kalkulyatoru tamamla: çıxma və bölmə qollarını əlavə et. Bölmənin cavabı, onluq kəsr olur: səkkiz bölünsün iki, dörd tam, sıfır. Bonus: tanımadığı əməl üçün, els qolu desin: Belə əməl bilmirəm.

RU: Доделай калькулятор на сайте: добавь ветки для вычитания и деления. Деление даёт десятичную дробь: 8 / 2 = 4.0. Бонус: для незнакомого действия ветка else пусть скажет «Belə əməl bilmirəm» (не знаю такого действия).

EN: Finish the calculator on the site: add the minus and divide branches. Division gives a decimal: 8 / 2 = 4.0. Bonus: for an unknown operation, have the else branch say "Belə əməl bilmirəm" (I don't know that operation).

## s13  (~2:42)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: əsl proqram plan ilə başlayır. Ədədləri int(input()) ilə, əməli isə sadə input ilə al. Hər əməl üçün bir qol yaz, nəticəni f-string ilə göstər və Daxiletmələri dəyişib hər ssenarini yoxla.

Say: Xülasə: əsl proqram, plan ilə başlayır. Ədədləri, int, input ilə, əməli isə, sadə input ilə al. Hər əməl üçün bir qol yaz, nəticəni ef strinq ilə göstər, və Daxiletmələri dəyişib, hər ssenarini yoxla.

RU: Итог: настоящая программа начинается с плана. Числа получай через int(input()), а действие — простым input. Для каждого действия напиши ветку, покажи результат f-строкой и проверь каждый сценарий, меняя значения ввода.

EN: Summary: a real program starts with a plan. Get the numbers with int(input()), the operation with a plain input. Write one branch per operation, show the result with an f-string, and test every scenario by changing the inputs.

## s14  (~2:58)
Screen: Title card: Növbəti: Ədədi tap 2.0

**AZ:** Kalkulyatoru bitir və 25 XP qazan. Növbəti layihədə «Ədədi tap» oyununun peşəkar versiyasını yazacaqsan: proqram ipucu da verəcək. Görüşənədək!

Say: Kalkulyatoru bitir, və iyirmi beş eks pi qazan. Növbəti layihədə, Ədədi tap oyununun peşəkar versiyasını yazacaqsan: proqram ipucu da verəcək. Görüşənədək!

RU: Закончи калькулятор и получи 25 XP. В следующем проекте ты напишешь профессиональную версию игры «Угадай число»: программа будет ещё и подсказывать. До встречи!

EN: Finish the calculator and earn 25 XP. In the next project you'll write a pro version of the "Guess the number" game: the program will give hints too. See you!
