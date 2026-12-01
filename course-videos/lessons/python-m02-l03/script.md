# Python Kursu, 02 Qərar ver, Dərs 9

Lesson page: https://rufatmalikov.com/az/python/02-make-decisions/and-or-not/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 2:47 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: və, və ya, deyil

**AZ:** Salam! Bəzən bir şərt azlıq edir. Məsələn: «yaşın on üçdən çoxdursa və biletin varsa, keç». Bu gün bir neçə şərti birləşdirməyi öyrənəcəksən.

Say: Salam! Bəzən bir şərt azlıq edir. Məsələn: yaşın on üçdən çoxdursa, və biletin varsa, keç. Bu gün, bir neçə şərti birləşdirməyi öyrənəcəksən.

RU: Привет! Иногда одного условия мало. Например: «если тебе больше тринадцати и у тебя есть билет — проходи». Сегодня ты научишься объединять несколько условий.

EN: Hi! Sometimes one condition isn't enough. For example: "if you're older than thirteen and you have a ticket, come in". Today you'll learn to combine several conditions.

## s02  (~0:11)
Screen: Table: and, or, not

**AZ:** Python-da bunun üçün üç açar söz var. and, yəni «və»: hər iki şərt doğru olmalıdır. or, yəni «və ya»: ən azı biri doğru olsun. not, yəni «deyil»: şərtin tərsi doğru olsun.

Say: Paytanda bunun üçün üç açar söz var. ənd, yəni, və: hər iki şərt doğru olmalıdır. or, yəni, və ya: ən azı biri doğru olsun. nat, yəni, deyil: şərtin tərsi doğru olsun.

RU: В Python для этого есть три ключевых слова. and, то есть «и»: оба условия должны быть истинны. or, то есть «или»: хотя бы одно истинно. not, то есть «не»: истинна противоположность условия.

EN: Python has three keywords for this. and: both conditions have to be true. or: at least one is true. not: the opposite of the condition is true.

## s03  (~0:24)
Screen: Playground: and.py → outputs/and.txt (run)

**AZ:** Kino nümunəsi: yaş on dörddür, bilet də var. Şərt belədir: yaş on üç və ya çoxdur və bilet var. İşə salaq.

Say: Kino nümunəsi: yaş on dörddür, bilet də var. Şərt belədir: yaş on üç və ya çoxdur, ənd, bilet var. İşə salaq.

RU: Пример с кино: возраст четырнадцать, билет есть. Условие: возраст тринадцать или больше и билет есть. Запустим.

EN: The cinema example: the age is fourteen, and there's a ticket. The condition: the age is thirteen or more and there's a ticket. Let's run it.

## s04  (~0:33)
Screen: Playground: and.py → outputs/and.txt (held)

**AZ:** Hər iki tərəf doğrudur: on dörd on üçdən böyükdür, bilet də «var»dır. Ona görə bütöv şərt doğrudur və «Kinoya buyur!» çap edildi.

Say: Hər iki tərəf doğrudur: on dörd, on üçdən böyükdür, bilet də, var, dır. Ona görə bütöv şərt doğrudur, və, Kinoya buyur, çap edildi.

RU: Обе стороны истинны: четырнадцать больше тринадцати, и билет «var» («есть»). Поэтому всё условие истинно, и напечаталось «Kinoya buyur!» («Добро пожаловать в кино!»).

EN: Both sides are true: fourteen is more than thirteen, and the ticket is "var" ("yes"). So the whole condition is true and "Kinoya buyur!" ("Come into the cinema!") was printed.

## s05  (~0:44)
Screen: Playground: and_yox.py → outputs/and_yox.txt (typed, run)

**AZ:** İndi bileti «yox» edib yenidən işə salaq. and iki tərəfdən birini doğru görməyəndə, bütöv şərt yanlış olur. Ona görə else işlədi.

Say: İndi bileti, yox, edib yenidən işə salaq. ənd, iki tərəfdən birini doğru görməyəndə, bütöv şərt yanlış olur. Ona görə, els işlədi.

RU: Теперь поменяем билет на «yox» («нет») и запустим снова. Если and видит, что одна из сторон ложна, всё условие становится ложным. Поэтому сработал else.

EN: Now let's change the ticket to "yox" ("no") and run it again. When and doesn't see both sides as true, the whole condition becomes false. That's why else ran.

## s06  (~0:55)
Screen: Playground: or.py → outputs/or.txt (run)

**AZ:** İndi or. Yağış yağırsa və ya külək varsa, çətiri götür. Burada yağış «bəli», külək isə «xeyr». İşə salaq.

Say: İndi or. Yağış yağırsa, və ya külək varsa, çətiri götür. Burada yağış, bəli, külək isə, xeyr. İşə salaq.

RU: Теперь or. Если идёт дождь или дует ветер, бери зонт. Здесь дождь «bəli» («да»), а ветер «xeyr» («нет»). Запустим.

EN: Now or. If it's raining or windy, take an umbrella. Here rain is "bəli" ("yes") and wind is "xeyr" ("no"). Let's run it.

## s07  (~1:03)
Screen: Playground: or.py → outputs/or.txt (held)

**AZ:** Külək yoxdur, amma yağış var. or üçün bir doğru tərəf bəsdir, ona görə «Çətiri götür!» çap edildi. Heç biri doğru olmasaydı, else işləyərdi.

Say: Külək yoxdur, amma yağış var. or üçün bir doğru tərəf bəsdir, ona görə, Çətiri götür, çap edildi. Heç biri doğru olmasaydı, els işləyərdi.

RU: Ветра нет, но идёт дождь. Для or достаточно одной истинной стороны, поэтому напечаталось «Çətiri götür!» («Возьми зонт!»). Если бы ни одна не была истинной, сработал бы else.

EN: There's no wind, but it's raining. For or, one true side is enough, so "Çətiri götür!" ("Take the umbrella!") was printed. If neither were true, else would run.

## s08  (~1:14)
Screen: Playground: not.py → outputs/not.txt (run)

**AZ:** Və not: şərti tərsinə çevirir. Burada «ev tapşırığı bitib» dəyişəni False-dur. Əgər tapşırıq bitməyibsə, xəbərdarlıq çap et. İşə salaq.

Say: Və nat: şərti tərsinə çevirir. Burada, ev tapşırığı bitib, dəyişəni folsdur. Əgər tapşırıq bitməyibsə, xəbərdarlıq çap et. İşə salaq.

RU: И not: он переворачивает условие. Здесь переменная «ev_tapsirigi_bitib» («домашка сделана») равна False. Если задание не сделано, печатаем предупреждение. Запустим.

EN: And not: it flips a condition around. Here the variable "ev_tapsirigi_bitib" ("homework done") is False. If the homework isn't done, print a warning. Let's run it.

## s09  (~1:25)
Screen: Playground: not.py → outputs/not.txt (held)

**AZ:** not False, True olur. Ona görə xəbərdarlıq çap edildi. Səhifədə False-u True ilə əvəz edib yoxla: bu dəfə heç nə çap olunmayacaq.

Say: nat fols, tru olur. Ona görə, xəbərdarlıq çap edildi. Səhifədə folsu, tru ilə əvəz edib yoxla: bu dəfə heç nə çap olunmayacaq.

RU: not False становится True. Поэтому предупреждение напечаталось. На странице замени False на True и проверь: на этот раз ничего не напечатается.

EN: not False becomes True. That's why the warning was printed. On the page, replace False with True and try it: this time nothing will be printed.

## s10  (~1:36)
Screen: Playground: attraksion.py → outputs/attraksion.txt (run)

**AZ:** İndi missiyalar. Birincisi, attraksion qaydası: yaş on və yuxarı, boy da yüz qırx santimetr və yuxarı olmalıdır, ikisi birdən! and ilə yoxla. Daxiletmələrdə on iki və yüz əlli var.

Say: İndi missiyalar. Birincisi, attraksion qaydası: yaş on və yuxarı, boy da yüz qırx santimetr və yuxarı olmalıdır, ikisi birdən! ənd ilə yoxla. Daxiletmələrdə, on iki və yüz əlli var.

RU: Теперь миссии. Первая, правило аттракциона: возраст от десяти и рост от ста сорока сантиметров, оба сразу! Проверь с помощью and. Во вводе двенадцать и сто пятьдесят.

EN: Now the missions. The first, a ride rule: age ten or more and height a hundred and forty centimetres or more, both at once! Check it with and. The inputs are twelve and a hundred and fifty.

## s11  (~1:50)
Screen: Playground: cetir.py → outputs/cetir.txt (run)

**AZ:** İkinci missiya: or ilə hava məsləhətçisi. Yağış və ya külək varsa «Çətiri götür!», heç biri yoxdursa «Hava əladır!» desin. Daxiletmələrdə yağış «bəli», külək «xeyr».

Say: İkinci missiya: or ilə hava məsləhətçisi. Yağış, və ya külək varsa, Çətiri götür. Heç biri yoxdursa, Hava əladır, desin. Daxiletmələrdə, yağış bəli, külək xeyr.

RU: Вторая миссия: погодный советчик с or. Если дождь или ветер — «Çətiri götür!», если ни того ни другого — «Hava əladır!» («Погода отличная!»). Во вводе дождь «bəli», ветер «xeyr».

EN: Second mission: a weather advisor with or. If there's rain or wind, say "Çətiri götür!", if neither, "Hava əladır!" ("The weather's great!"). In the inputs: rain "bəli", wind "xeyr".

## s12  (~2:03)
Screen: Playground: giris.py → outputs/giris.txt (run)

**AZ:** Üçüncü missiya, əsl saytlardakı kimi giriş sistemi: istifadəçi adı və parol, ikisi də düz olmalıdır. Onda «Xoş gəldin, admin!», yoxsa «Giriş rədd edildi.» Daxiletmələrdə düzgün cütlük hazırdır.

Say: Üçüncü missiya, əsl saytlardakı kimi giriş sistemi: istifadəçi adı, və parol, ikisi də düz olmalıdır. Onda, Xoş gəldin, admin. Yoxsa, Giriş rədd edildi. Daxiletmələrdə, düzgün cütlük hazırdır.

RU: Третья миссия, система входа, как на настоящих сайтах: и имя пользователя, и пароль должны быть верными. Тогда «Xoş gəldin, admin!» («Добро пожаловать, admin!»), иначе «Giriş rədd edildi.» («Вход отклонён.»). Верная пара уже есть во вводе.

EN: Third mission, a login system like on real sites: the username and the password both have to be correct. Then "Xoş gəldin, admin!" ("Welcome, admin!"), otherwise "Giriş rədd edildi." ("Login denied."). The correct pair is ready in the inputs.

## s13  (~2:18)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: and üçün hər iki şərt doğru olmalıdır. or üçün biri doğru olsa, bəsdir. not isə şərti tərsinə çevirir: not False, True olur.

Say: Xülasə: ənd üçün, hər iki şərt doğru olmalıdır. or üçün, biri doğru olsa, bəsdir. nat isə, şərti tərsinə çevirir: nat fols, tru olur.

RU: Итог: для and оба условия должны быть истинны. Для or достаточно одного истинного. А not переворачивает условие: not False становится True.

EN: Summary: with and, both conditions have to be true. With or, one true condition is enough. And not flips a condition: not False becomes True.

## s14  (~2:29)
Screen: Title card: Növbəti: for dövrü

**AZ:** Bu modulu bitirdin! Proqramın artıq qərar verir. Missiyaları tamamla və «Qərar ver» nişanını qazan. Növbəti modulda kompüterin ən böyük super-gücü gəlir: təkrarlamaq. for və while dövrləri ilə tanış olacaqsan. Görüşənədək!

Say: Bu modulu bitirdin! Proqramın artıq qərar verir. Missiyaları tamamla, və, Qərar ver, nişanını qazan. Növbəti modulda, kompüterin ən böyük super-gücü gəlir: təkrarlamaq. for və vayl dövrləri ilə tanış olacaqsan. Görüşənədək!

RU: Ты закончил этот модуль! Твоя программа уже принимает решения. Выполни миссии и получи значок «Qərar ver» («Принимай решения»). В следующем модуле — главная суперсила компьютера: повторение. Ты познакомишься с циклами for и while. До встречи!

EN: You finished this module! Your program makes decisions now. Do the missions and earn the "Qərar ver" ("Make decisions") badge. In the next module comes the computer's biggest superpower: repetition. You'll meet the for and while loops. See you!
