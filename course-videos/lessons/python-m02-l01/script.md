# Python Kursu, 02 Qərar ver, Dərs 7

Lesson page: https://rufatmalikov.com/az/python/02-make-decisions/if-statements/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 3:18 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: if — əgər

**AZ:** Salam! İndiyə qədər proqramında hər sətir sıra ilə, sözsüz işləyirdi. Amma əsl proqramlar qərar verir: parol düzdürsə, qapını aç, səhvdirsə, buraxma. Bu gün proqramına qərar verməyi öyrədəcəksən.

Say: Salam! İndiyə qədər proqramında hər sətir sıra ilə, sözsüz işləyirdi. Amma əsl proqramlar qərar verir: parol düzdürsə, qapını aç. Səhvdirsə, buraxma. Bu gün, proqramına qərar verməyi öyrədəcəksən.

RU: Привет! До сих пор каждая строка твоей программы выполнялась по порядку, без вопросов. Но настоящие программы принимают решения: пароль верный — открой дверь, неверный — не пускай. Сегодня ты научишь свою программу принимать решения.

EN: Hi! Until now, every line of your program ran in order, no questions asked. But real programs make decisions: if the password is right, open the door; if it's wrong, keep it shut. Today you'll teach your program to make decisions.

## s02  (~0:15)
Screen: Bullet list: Modul 02: Qərar ver

**AZ:** Bu modulun üç dərsi var: if və else, müqayisə operatorları, sonra and, or, not. Oyunlardakı «düz cavab, səhv cavab» da məhz budur.

Say: Bu modulun üç dərsi var: if və els, müqayisə operatorları, sonra ənd, or, nat. Oyunlardakı, düz cavab, səhv cavab, da məhz budur.

RU: В этом модуле три урока: if и else, операторы сравнения, а потом and, or, not. «Правильный ответ, неправильный ответ» в играх — это как раз оно.

EN: This module has three lessons: if and else, comparison operators, then and, or, not. The "right answer, wrong answer" in games is exactly this.

## s03  (~0:26)
Screen: Playground: yas.py → outputs/yas.txt (run)

**AZ:** Səhifədəki ilk nümunə: yaş on dörddür, və əgər yaş on üç və ya çoxdursa, «Sən yeniyetməsən!» çap edilir. İşə salaq.

Say: Səhifədəki ilk nümunə: yaş on dörddür. Və əgər yaş on üç, və ya çoxdursa, Sən yeniyetməsən, çap edilir. İşə salaq.

RU: Первый пример на странице: возраст четырнадцать, и если возраст тринадцать или больше, печатается «Sən yeniyetməsən!» («Ты подросток!»). Запустим.

EN: The first example on the page: the age is fourteen, and if the age is thirteen or more, it prints "Sən yeniyetməsən!" ("You're a teenager!"). Let's run it.

## s04  (~0:35)
Screen: Playground: yas.py → outputs/yas.txt (held)

**AZ:** Sətir-sətir oxuyaq. if yas >= 13 deməkdir: əgər yaş on üçdən böyük və ya bərabərdirsə. Sətrin sonundakı iki nöqtə mütləqdir.

Say: Sətir-sətir oxuyaq. if yaş, böyük bərabər on üç, deməkdir: əgər yaş on üçdən böyük, və ya bərabərdirsə. Sətrin sonundakı iki nöqtə, mütləqdir.

RU: Читаем построчно. if yas >= 13 значит: если возраст больше или равен тринадцати. Двоеточие в конце строки обязательно.

EN: Let's read it line by line. if yas >= 13 means: if the age is greater than or equal to thirteen. The colon at the end of the line is required.

## s05  (~0:47)
Screen: Playground: yas.py → outputs/yas.txt (held)

**AZ:** Növbəti sətir, şərt doğru olanda işləyir. Diqqət et: sətrin əvvəlində dörd boşluq var!

Say: Növbəti sətir, şərt doğru olanda işləyir. Diqqət et: sətrin əvvəlində, dörd boşluq var!

RU: Следующая строка выполняется, когда условие истинно. Обрати внимание: в начале строки четыре пробела!

EN: The next line runs when the condition is true. Notice: there are four spaces at the start of the line!

## s06  (~0:54)
Screen: Playground: yas.py → outputs/yas.txt (held)

**AZ:** Sonuncu print isə girintisizdir. O, şərtdən asılı deyil, həmişə işləyir.

Say: Sonuncu print isə, girintisizdir. O, şərtdən asılı deyil, həmişə işləyir.

RU: А последний print без отступа. Он не зависит от условия и выполняется всегда.

EN: The last print has no indentation. It doesn't depend on the condition, so it always runs.

## s07  (~1:00)
Screen: Playground: yas_10.py → outputs/yas_10.txt (typed, run)

**AZ:** İndi yaşı on ilə əvəz edib yenidən işə salaq. Nə dəyişdi? Şərt yanlış oldu, ona görə yalnız «Proqram bitdi.» çap edildi.

Say: İndi yaşı, on ilə əvəz edib yenidən işə salaq. Nə dəyişdi? Şərt yanlış oldu, ona görə yalnız, Proqram bitdi, çap edildi.

RU: Теперь заменим возраст на десять и запустим снова. Что изменилось? Условие стало ложным, поэтому напечаталось только «Proqram bitdi.».

EN: Now let's change the age to ten and run it again. What changed? The condition became false, so only "Proqram bitdi." ("Program finished.") was printed.

## s08  (~1:10)
Screen: Bullet list: Girinti (indentation)

**AZ:** O dörd boşluq bəzək deyil. Python girinti ilə, ingiliscə indentation, bilir ki, hansı sətirlər şərtə aiddir: girintili sətirlər şərtin içində, girintisizlər çölündədir.

Say: O dörd boşluq, bəzək deyil. Paytan girinti ilə, ingiliscə indenteyşın, bilir ki, hansı sətirlər şərtə aiddir: girintili sətirlər şərtin içində, girintisizlər çölündədir.

RU: Эти четыре пробела не для красоты. По отступу, по-английски indentation, Python понимает, какие строки относятся к условию: строки с отступом внутри условия, без отступа — снаружи.

EN: Those four spaces aren't decoration. Python uses indentation to know which lines belong to the condition: indented lines are inside it, unindented ones are outside.

## s09  (~1:24)
Screen: Playground: girinti_xeta.py → outputs/girinti_xeta.txt (typed, run)

**AZ:** Girintini unutsan nə olar? Gəl yoxlayaq: print sətrini girintisiz yazırıq. Python dərhal xəta verir: if-dən sonra girintili sətir gözləyirdi.

Say: Girintini unutsan nə olar? Gəl yoxlayaq: print sətrini girintisiz yazırıq. Paytan dərhal xəta verir: ifdən sonra, girintili sətir gözləyirdi.

RU: Что будет, если забыть отступ? Давай проверим: пишем строку print без отступа. Python сразу выдаёт ошибку: после if он ждал строку с отступом.

EN: What happens if you forget the indentation? Let's check: we write the print line without it. Python gives an error right away: after if, it expected an indented line.

## s10  (~1:35)
Screen: Playground: girinti_xeta.py → outputs/girinti_xeta.txt (held)

**AZ:** Qayda sadədir: şərtin içindəki hər sətir dörd boşluq içəridə yazılır. Əyri-üyrü girinti də xəta verir.

Say: Qayda sadədir: şərtin içindəki hər sətir, dörd boşluq içəridə yazılır. Əyri-üyrü girinti də, xəta verir.

RU: Правило простое: каждая строка внутри условия пишется с отступом в четыре пробела. Кривой отступ тоже даёт ошибку.

EN: The rule is simple: every line inside a condition is indented four spaces. Uneven indentation gives an error too.

## s11  (~1:44)
Screen: Playground: parol.py → outputs/parol.txt (run)

**AZ:** Bəs şərt doğru olmayanda nə baş versin? Bunu else deyir. Parol «alma123»-dürsə, qapı açılır, yoxsa «Yanlış parol!» çap edilir.

Say: Bəs şərt doğru olmayanda nə baş versin? Bunu els deyir. Parol, alma bir iki üç, dürsə, qapı açılır. Yoxsa, Yanlış parol, çap edilir.

RU: А что должно происходить, когда условие не выполняется? Это говорит else. Если пароль «alma123», дверь открывается, иначе печатается «Yanlış parol!» («Неверный пароль!»).

EN: And what should happen when the condition isn't true? That's what else says. If the password is "alma123", the door opens; otherwise it prints "Yanlış parol!" ("Wrong password!").

## s12  (~1:54)
Screen: Table: = və == fərqi

**AZ:** Vacib detal: müqayisə üçün iki bərabər işarəsi yazılır. Tək bərabər işarəsi mənimsətmədir, yəni qutuya qoy. İki bərabər isə sualdır: bərabərdirmi? Bunları qarışdırmaq yeni başlayanların bir nömrəli səhvidir.

Say: Vacib detal: müqayisə üçün, iki bərabər işarəsi yazılır. Tək bərabər işarəsi mənimsətmədir, yəni, qutuya qoy. İki bərabər isə sualdır: bərabərdirmi? Bunları qarışdırmaq, yeni başlayanların bir nömrəli səhvidir.

RU: Важная деталь: для сравнения пишут два знака равенства. Один знак равенства — это присваивание, то есть «положи в коробку». Два — это вопрос: «равны ли?». Путать их — ошибка номер один у новичков.

EN: An important detail: to compare, you write two equals signs. A single equals sign is assignment, meaning "put it in the box". Two equals signs are a question: "are they equal?". Mixing them up is the number one beginner mistake.

## s13  (~2:11)
Screen: Playground: qapi_keshikcisi.py → outputs/qapi_keshikcisi.txt (run)

**AZ:** İndi missiyalar. Birincisi, qapı keşikçisi: parol yoxlayıcısı düzəlt. Parol «python123»-dürsə, «Qapı açıldı!», yoxsa «Yanlış parol!» desin. Daxiletmələrdə düzgün parol hazırdır.

Say: İndi missiyalar. Birincisi, qapı keşikçisi: parol yoxlayıcısı düzəlt. Parol, Paytan bir iki üç, dürsə, Qapı açıldı. Yoxsa, Yanlış parol, desin. Daxiletmələrdə, düzgün parol hazırdır.

RU: Теперь миссии. Первая, «Привратник»: сделай проверку пароля. Если пароль «python123», пусть пишет «Qapı açıldı!», иначе «Yanlış parol!». Правильный пароль уже есть во вводе.

EN: Now the missions. The first, Door guard: build a password checker. If the password is "python123", it says "Qapı açıldı!", otherwise "Yanlış parol!". The correct password is ready in the inputs.

## s14  (~2:26)
Screen: Playground: menfi_musbet.py → outputs/menfi_musbet.txt (run)

**AZ:** İkinci missiya: proqram bir ədəd oxusun. Sıfırdan kiçikdirsə «mənfi», əks halda «müsbət və ya sıfır» çap etsin. Daxiletmələrdə mənfi beş var.

Say: İkinci missiya: proqram bir ədəd oxusun. Sıfırdan kiçikdirsə, mənfi, əks halda, müsbət və ya sıfır, çap etsin. Daxiletmələrdə, mənfi beş var.

RU: Вторая миссия: программа читает число. Если оно меньше нуля, пусть печатает «mənfi» («отрицательное»), иначе «müsbət və ya sıfır» («положительное или ноль»). Во вводе минус пять.

EN: Second mission: the program reads a number. If it's less than zero, it prints "mənfi" ("negative"), otherwise "müsbət və ya sıfır" ("positive or zero"). The input is minus five.

## s15  (~2:37)
Screen: Playground: kino_bileti.py → outputs/kino_bileti.txt (run)

**AZ:** Üçüncü missiya, kino bileti: yaş on altı və yuxarıdırsa «Filmə buyur!», yoxsa «Bu film böyüklər üçündür.» desin. Daxiletmələrdə on dörd var. Səncə, hansı cavab çıxmalıdır?

Say: Üçüncü missiya, kino bileti: yaş on altı və yuxarıdırsa, Filmə buyur. Yoxsa, Bu film böyüklər üçündür, desin. Daxiletmələrdə on dörd var. Səncə, hansı cavab çıxmalıdır?

RU: Третья миссия, «Билет в кино»: если возраст шестнадцать и больше, пусть пишет «Filmə buyur!», иначе «Bu film böyüklər üçündür.». Во вводе четырнадцать. Какой ответ должен получиться?

EN: Third mission, Movie ticket: if the age is sixteen or more, it says "Filmə buyur!", otherwise "Bu film böyüklər üçündür." ("This film is for adults."). The input is fourteen. Which answer should come out?

## s16  (~2:51)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: if şərt doğru olanda işləyir, sonunda iki nöqtə olur. Şərtin içindəki sətirlər dörd boşluq içəridədir. else şərt yanlış olanda işləyir. Tək bərabər qutuya qoyur, iki bərabər isə soruşur.

Say: Xülasə: if, şərt doğru olanda işləyir, sonunda iki nöqtə olur. Şərtin içindəki sətirlər, dörd boşluq içəridədir. els, şərt yanlış olanda işləyir. Tək bərabər qutuya qoyur, iki bərabər isə, soruşur.

RU: Итог: if срабатывает, когда условие истинно, в конце ставится двоеточие. Строки внутри условия с отступом в четыре пробела. else срабатывает, когда условие ложно. Один знак равенства кладёт в коробку, два — спрашивают.

EN: Summary: if runs when the condition is true, with a colon at the end. Lines inside the condition are indented four spaces. else runs when the condition is false. A single equals sign puts into the box, two of them ask a question.

## s17  (~3:06)
Screen: Title card: Növbəti: Müqayisə və elif

**AZ:** Saytda missiyaları tamamla. Növbəti dərsdə bütün müqayisə operatorlarını və elif-i öyrənəcəyik: ikidən çox yol arasında seçim. Görüşənədək!

Say: Saytda missiyaları tamamla. Növbəti dərsdə, bütün müqayisə operatorlarını və elifi öyrənəcəyik: ikidən çox yol arasında seçim. Görüşənədək!

RU: Выполни миссии на сайте. На следующем уроке изучим все операторы сравнения и elif: выбор между больше чем двумя путями. До встречи!

EN: Do the missions on the site. In the next lesson we'll learn all the comparison operators and elif: choosing between more than two paths. See you!
