# Python for SDETs, Modul 0: Quraşdırma və ilk test

Lesson page: https://rufatmalikov.com/az/python-sdet/module-0/

Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads (English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line and save it as `voice/own/<id>.wav` in this folder.

Length: about 5:37 (estimated before voicing)

## s01  (~0:00)
Screen: Title card: Modul 0: Quraşdırma və ilk test

**AZ:** Salam! Python for SDETs kursuna xoş gəldin. Bu ilk modulda maşınını hazırlayırıq və real tətbiqə qarşı keçən ilk testlə bitiririk.

Say: Salam! Paytan for Es-Di-İ-Tiz kursuna xoş gəldin. Bu ilk modulda maşınını hazırlayırıq, və real tətbiqə qarşı keçən ilk testlə bitiririk.

RU: Привет! Добро пожаловать на курс Python for SDETs. В этом первом модуле мы подготовим твой компьютер и закончим первым проходящим тестом против настоящего приложения.

EN: Hi! Welcome to Python for SDETs. In this first module we set up your machine and finish with a first passing test against a real app.

## s02  (~0:11)
Screen: Bullet list: Bu dərsdə

**AZ:** Bu kurs brauzerdə yox, terminalda işləyir, əsl SDET işi kimi. Python-u yoxlayacaq, virtual mühit quracaq, pytest və requests quraşdıracaq, TestMarket Lab-ı işə salacaq və ilk testi yazacağıq.

Say: Bu kurs brauzerdə yox, terminalda işləyir, əsl Es-Di-İ-Ti işi kimi. Paytanu yoxlayacaq, virtual mühit quracaq, Paytest və rikvests quraşdıracaq, Test Market Ləbı işə salacaq, və ilk testi yazacağıq.

RU: Этот курс работает не в браузере, а в терминале, как настоящая работа SDET. Мы проверим Python, создадим виртуальное окружение, установим pytest и requests, запустим TestMarket Lab и напишем первый тест.

EN: This course runs in the terminal, not the browser, just like real SDET work. We'll check Python, create a virtual environment, install pytest and requests, start TestMarket Lab and write the first test.

## s03  (~0:26)
Screen: Table: Alət zənciri

**AZ:** Dörd şey quraşdırırıq, sıra ilə: Python dili, virtual mühit, test icraçısı pytest və API çağırışları üçün requests. Playwright sonra, Modul 6-da gələcək.

Say: Dörd şey quraşdırırıq, sıra ilə: Paytan dili, virtual mühit, test icraçısı Paytest, və ey pi ay çağırışları üçün rikvests. Pleyrayt sonra, altıncı modulda gələcək.

RU: Ставим четыре вещи по порядку: язык Python, виртуальное окружение, тест-раннер pytest и requests для вызовов API. Playwright появится позже, в модуле 6.

EN: We install four things in order: the Python language, a virtual environment, the pytest test runner, and requests for API calls. Playwright comes later, in Module 6.

## s04  (~0:40)
Screen: Terminal: outputs/pyversion.txt

**AZ:** Sənə Python 3.9 və ya daha yeni versiya lazımdır. Terminalda python --version yaz. Bizdə 3.13-dür, deməli hazırıq.

Say: Sənə Paytan üç nöqtə doqquz, və ya daha yeni versiya lazımdır. Terminalda Paytan tire tire vörşın yaz. Bizdə üç nöqtə on üçdür, deməli hazırıq.

RU: Тебе нужен Python 3.9 или новее. Набери в терминале python --version. У нас 3.13, значит, всё готово.

EN: You need Python 3.9 or newer. Type python --version in the terminal. We have 3.13, so we're ready.

## s05  (~0:51)
Screen: Table: python, yoxsa python3?

**AZ:** Bəzi sistemlərdə əmrin adı fərqlidir: macOS və Linux-da çox vaxt python3 və pip3, Windows-da isə python və pip. Sistemin tanıdığını işlət, kursun qalanı python və pip yazır.

Say: Bəzi sistemlərdə əmrin adı fərqlidir: mək o es və Linuksda çox vaxt Paytan üç, və pip üç, Vindouzda isə Paytan və pip. Sistemin tanıdığını işlət, kursun qalanı Paytan və pip yazır.

RU: На некоторых системах команды называются иначе: на macOS и Linux часто python3 и pip3, на Windows — python и pip. Используй то, что знает твоя система; дальше в курсе пишем python и pip.

EN: On some systems the commands differ: on macOS and Linux it's often python3 and pip3, on Windows python and pip. Use whichever your system knows; the rest of the course writes python and pip.

## s06  (~1:06)
Screen: Bullet list: Python yoxdursa

**AZ:** Python yoxdursa, quraşdırıcını python.org saytından endir. Windows-da ilk ekranda, Install-dan əvvəl “Add python.exe to PATH” qutusunu işarələ, yoxsa python əmri tapılmayacaq.

Say: Paytan yoxdursa, quraşdırıcını paytan nöqtə orq saytından endir. Vindouzda ilk ekranda, İnstoldan əvvəl, əd paytan eksi tu pas qutusunu işarələ, yoxsa Paytan əmri tapılmayacaq.

RU: Если Python нет, скачай установщик с python.org. На Windows на первом экране, до Install, отметь «Add python.exe to PATH», иначе команда python не найдётся.

EN: If you don't have Python, download the installer from python.org. On Windows, on the first screen and before Install, tick “Add python.exe to PATH”, or the python command won't be found.

## s07  (~1:20)
Screen: Terminal: outputs/pipversion.txt

**AZ:** Sonra pip --version ilə Python-un paket quraşdırıcısını yoxla, o Python ilə birlikdə gəlir. Davam etməzdən əvvəl bu iki yoxlamanı et: korlanmış quraşdırma ağrının bir nömrəli səbəbidir.

Say: Sonra pip tire tire vörşın ilə Paytanun paket quraşdırıcısını yoxla, o Paytan ilə birlikdə gəlir. Davam etməzdən əvvəl bu iki yoxlamanı et: korlanmış quraşdırma, ağrının bir nömrəli səbəbidir.

RU: Потом проверь pip --version — установщик пакетов Python, он идёт вместе с Python. Сделай эти две проверки, прежде чем идти дальше: сломанная установка — причина боли номер один.

EN: Then check pip --version, Python's package installer, which comes with Python. Do these two checks before moving on: a broken install is the number one source of pain.

## s08  (~1:35)
Screen: Bullet list: Virtual mühit nədir?

**AZ:** Virtual mühit bir layihənin şəxsi paket sahəsidir. Bu kursun paketlərini maşınındakı hər şeydən ayrı saxlayır: versiya toqquşması olmur, bir qovluğu silməklə hamısı gedir.

Say: Virtual mühit, bir layihənin şəxsi paket sahəsidir. Bu kursun paketlərini, maşınındakı hər şeydən ayrı saxlayır: versiya toqquşması olmur, bir qovluğu silməklə hamısı gedir.

RU: Виртуальное окружение — это личное пространство пакетов одного проекта. Оно держит пакеты курса отдельно от всего на компьютере: нет конфликтов версий, удалишь одну папку — и всё исчезнет.

EN: A virtual environment is one project's private package space. It keeps this course's packages apart from everything else on your machine: no version clashes, and deleting one folder removes it all.

## s09  (~1:49)
Screen: Code: venv.sh (typed)

**AZ:** Layihə qovluğunu yaradıb içinə keçirik, sonra python -m venv .venv ilə mühiti qururuq. İkinci .venv qovluğun adıdır, bu geniş yayılmış konvensiyadır.

Say: Layihə qovluğunu yaradıb içinə keçirik, sonra Paytan tire em vi env, nöqtə vi env ilə mühiti qururuq. İkinci nöqtə vi env, qovluğun adıdır, bu geniş yayılmış konvensiyadır.

RU: Создаём папку проекта и заходим в неё, затем создаём окружение командой python -m venv .venv. Второе .venv — это имя папки, так принято.

EN: We create the project folder and step into it, then build the environment with python -m venv .venv. The second .venv is the folder name, a common convention.

## s10  (~2:03)
Screen: Code: venv.sh (held)

**AZ:** İnsanların ən çox unutduğu addım: hər yeni terminalda mühiti aktivləşdir. Windows-da Scripts qovluğundakı skripti, macOS və Linux-da source əmrini işlət. Aktiv olanda prompt-un əvvəlində (.venv) görünür.

Say: İnsanların ən çox unutduğu addım: hər yeni terminalda mühiti aktivləşdir. Vindouzda skripts qovluğundakı skripti, mək o es və Linuksda sors əmrini işlət. Aktiv olanda, promptun əvvəlində, mötərizədə nöqtə vi env görünür.

RU: Шаг, который чаще всего забывают: активируй окружение в каждом новом терминале. На Windows — скрипт из папки Scripts, на macOS и Linux — команда source. Когда оно активно, в начале приглашения видно (.venv).

EN: The step people forget most: activate the environment in every new terminal. On Windows run the script in the Scripts folder, on macOS and Linux use source. When it's active, (.venv) shows at the start of the prompt.

## s11  (~2:20)
Screen: Bullet list: Bilmək yaxşıdır

**AZ:** Windows PowerShell aktivləşdirməni icra siyasəti xətası ilə rədd edirsə, Set-ExecutionPolicy ilə istifadəçin üçün lokal skriptlərə bir dəfə icazə ver. Mühitdən çıxmaq üçün deactivate yaz.

Say: Vindouz Pauər Şel aktivləşdirməni icra siyasəti xətası ilə rədd edirsə, set eksekyuşın polisi ilə, istifadəçin üçün lokal skriptlərə bir dəfə icazə ver. Mühitdən çıxmaq üçün diaktiveyt yaz.

RU: Если Windows PowerShell отказывает в активации с ошибкой политики выполнения, один раз разреши локальные скрипты для своего пользователя через Set-ExecutionPolicy. Чтобы выйти из окружения, набери deactivate.

EN: If Windows PowerShell refuses activation with an execution-policy error, allow local scripts for your user once with Set-ExecutionPolicy. To leave the environment, type deactivate.

## s12  (~2:36)
Screen: Terminal: outputs/install.txt

**AZ:** Mühit aktiv olarkən iki kitabxananı quraşdırırıq: pip install pytest requests. Sonda “Successfully installed” sətri görünür.

Say: Mühit aktiv olarkən, iki kitabxananı quraşdırırıq: pip instol Paytest rikvests. Sonda səksesfuli instold sətri görünür.

RU: Пока окружение активно, ставим две библиотеки: pip install pytest requests. В конце видна строка «Successfully installed».

EN: With the environment active, we install the two libraries: pip install pytest requests. At the end we see the “Successfully installed” line.

## s13  (~2:45)
Screen: Terminal: outputs/freeze.txt

**AZ:** Sonra pip freeze ilə quraşdırdığını requirements.txt faylına yazırıq. Faylda dəqiq versiyalar var: təzə maşında, ya da CI-də, pip install -r requirements.txt eyni mühiti qurur.

Say: Sonra pip friz ilə, quraşdırdığını rikvayrmənts tekst faylına yazırıq. Faylda dəqiq versiyalar var: təzə maşında, ya da si ayda, pip instol tire ar rikvayrmənts tekst eyni mühiti qurur.

RU: Затем через pip freeze записываем установленное в файл requirements.txt. В нём точные версии: на новой машине или в CI команда pip install -r requirements.txt соберёт то же окружение.

EN: Then pip freeze writes what we installed into requirements.txt. It lists the exact versions: on a fresh machine or in CI, pip install -r requirements.txt rebuilds the same environment.

## s14  (~3:00)
Screen: Terminal: outputs/pytestversion.txt

**AZ:** Tez bir yoxlama: pytest --version. Əmr tapılır və versiyanı göstərir, deməli pytest hazırdır.

Say: Tez bir yoxlama: Paytest tire tire vörşın. Əmr tapılır və versiyanı göstərir, deməli Paytest hazırdır.

RU: Быстрая проверка: pytest --version. Команда находится и показывает версию, значит, pytest готов.

EN: A quick check: pytest --version. The command is found and prints its version, so pytest is ready.

## s15  (~3:09)
Screen: Code: structure.txt (typed)

**AZ:** Təmiz test layihəsi kiçik başlayır: testlər tests qovluğunda, asılılıqlar requirements.txt-də. .venv qovluğunu isə heç vaxt commit etmirik.

Say: Təmiz test layihəsi kiçik başlayır: testlər tests qovluğunda, asılılıqlar rikvayrmənts tekstdə. Nöqtə vi env qovluğunu isə, heç vaxt komit etmirik.

RU: Чистый тестовый проект начинается с малого: тесты в папке tests, зависимости в requirements.txt. А папку .venv мы никогда не коммитим.

EN: A clean test project starts small: tests in the tests folder, dependencies in requirements.txt. And we never commit the .venv folder.

## s16  (~3:20)
Screen: Code: pytest.ini (typed)

**AZ:** Kiçik pytest.ini faylı layihə kökünü işarələyir və pytest-ə testləri tests qovluğunda axtarmağı deyir. Beləcə kökdən sadəcə pytest yazmaq kifayətdir.

Say: Kiçik Paytest nöqtə ini faylı layihə kökünü işarələyir, və Paytestə testləri tests qovluğunda axtarmağı deyir. Beləcə, kökdən sadəcə Paytest yazmaq kifayətdir.

RU: Маленький файл pytest.ini отмечает корень проекта и говорит pytest искать тесты в папке tests. Так из корня достаточно набрать просто pytest.

EN: A small pytest.ini marks the project root and tells pytest to look for tests in the tests folder. So from the root, plain pytest is enough.

## s17  (~3:33)
Screen: Code: testmarket-lab.sh (typed)

**AZ:** Hər test TestMarket Lab-a qarşı işləyir: REST API-si və veb UI-si olan kiçik, real mağaza. Onu python-sdet-dən kənar qovluğa klonla, npm install və npm start et. Bunun üçün Node.js lazımdır.

Say: Hər test Test Market Ləba qarşı işləyir: rest ey pi aysi və veb yu aysi olan kiçik, real mağaza. Onu paytan es-di-i-tidən kənar qovluğa klonla, en-pi-em instol və en-pi-em start et. Bunun üçün Noud Ci-es lazımdır.

RU: Каждый тест работает против TestMarket Lab — маленького настоящего магазина с REST API и веб-интерфейсом. Склонируй его в папку вне python-sdet, выполни npm install и npm start. Для этого нужен Node.js.

EN: Every test runs against TestMarket Lab, a small, real shop with a REST API and a web UI. Clone it into a folder outside python-sdet, then npm install and npm start. You need Node.js for this.

## s18  (~3:50)
Screen: Screenshot: images/testmarket-home.png

**AZ:** Tətbiqi öz terminalında işlək saxla və brauzerdə localhost:3000-i aç. TestMarket mağazası görünməlidir.

Say: Tətbiqi öz terminalında işlək saxla, və brauzerdə lokalhost üç min ünvanını aç. Test Market mağazası görünməlidir.

RU: Держи приложение запущенным в своём терминале и открой в браузере localhost:3000. Должен появиться магазин TestMarket.

EN: Keep the app running in its own terminal and open localhost:3000 in the browser. You should see the TestMarket shop.

## s19  (~4:00)
Screen: Terminal: outputs/curl.txt

**AZ:** API-nin də cavab verdiyini başqa terminalda curl ilə yoxla. Geriyə məhsulların JSON massivi gəlir.

Say: ey pi aynin də cavab verdiyini, başqa terminalda körl ilə yoxla. Geriyə məhsulların Ceysən massivi gəlir.

RU: Проверь в другом терминале через curl, что API тоже отвечает. Возвращается JSON-массив товаров.

EN: In another terminal, check with curl that the API answers too. You get back a JSON array of products.

## s20  (~4:08)
Screen: Table: Sıfırlama və demo hesablar

**AZ:** Tətbiq kiçik lokal verilənlər bazası işlədir. /api/reset-ə POST göndərsən, verilənlər başlanğıc vəziyyətə qayıdır. Bir də iki demo hesab var: müştəri və admin.

Say: Tətbiq kiçik lokal verilənlər bazası işlədir. ey pi ay riset ünvanına poust göndərsən, verilənlər başlanğıc vəziyyətə qayıdır. Bir də iki demo hesab var: müştəri və admin.

RU: Приложение использует маленькую локальную базу данных. Если отправить POST на /api/reset, данные вернутся в начальное состояние. Есть и два демо-аккаунта: покупатель и админ.

EN: The app uses a small local database. Send a POST to /api/reset and the data goes back to its starting state. There are also two demo accounts: a customer and an admin.

## s21  (~4:22)
Screen: Code: tests/test_smoke.py (held)

**AZ:** İndi bütün zəncirin işlədiyini sübut edək. tests/test_smoke.py faylında bir test var: məhsullar endpoint-inə GET sorğusu göndərir.

Say: İndi bütün zəncirin işlədiyini sübut edək. test smouk faylında bir test var: məhsullar endpoyntinə get sorğusu göndərir.

RU: Теперь докажем, что вся цепочка работает. В файле tests/test_smoke.py один тест: он отправляет GET-запрос на эндпоинт товаров.

EN: Now let's prove the whole chain works. The file tests/test_smoke.py has one test: it sends a GET request to the products endpoint.

## s22  (~4:32)
Screen: Code: tests/test_smoke.py (held)

**AZ:** Sonra iki şeyi yoxlayır: status kodu 200-dür, gövdə isə içində məhsullar olan JSON siyahısıdır.

Say: Sonra iki şeyi yoxlayır: steytəs koud iki yüzdür, gövdə isə, içində məhsullar olan Ceysən siyahısıdır.

RU: Затем он проверяет две вещи: код статуса 200, а тело — это JSON-список, в котором есть товары.

EN: Then it checks two things: the status code is 200, and the body is a JSON list with products in it.

## s23  (~4:40)
Screen: Terminal: outputs/smoke.txt

**AZ:** Layihə qovluğundan pytest yazırıq. Fayl adından sonrakı o tək nöqtə sənin keçən testindir. Python, venv, pytest, requests və tətbiq birlikdə işləyir.

Say: Layihə qovluğundan Paytest yazırıq. Fayl adından sonrakı o tək nöqtə, sənin keçən testindir. Paytan, vi env, Paytest, rikvests və tətbiq, birlikdə işləyir.

RU: Из папки проекта набираем pytest. Та единственная точка после имени файла — твой пройденный тест. Python, venv, pytest, requests и приложение работают вместе.

EN: From the project folder we type pytest. That single dot after the file name is your passing test. Python, venv, pytest, requests and the app all work together.

## s24  (~4:53)
Screen: Terminal: outputs/refused.txt

**AZ:** Connection refused görürsənsə, tətbiq işləmir: TestMarket Lab-ı öz terminalında işə sal və yenidən sına. “no tests ran” görsən, fayl və funksiya adlarının test_ ilə başladığını yoxla.

Say: kənekşın rifyuzd görürsənsə, tətbiq işləmir: Test Market Ləbı öz terminalında işə sal, və yenidən sına. nou tests rən görsən, fayl və funksiya adlarının, test alt xətt ilə başladığını yoxla.

RU: Если видишь Connection refused, приложение не запущено: запусти TestMarket Lab в своём терминале и попробуй снова. Если видишь «no tests ran», проверь, что имена файла и функции начинаются с test_.

EN: If you see Connection refused, the app isn't running: start TestMarket Lab in its own terminal and try again. If you see “no tests ran”, check that the file and function names start with test_.

## s25  (~5:08)
Screen: Bullet list: Yadda saxla

**AZ:** Xülasə: alət zənciri Python, venv, pytest və requests-dir. venv-i bir dəfə qur, hər terminalda aktivləşdir, versiyaları requirements.txt-də bərkit. Tətbiq öz terminalında işləyir, keçən smoke testi isə hamısının qoşulduğunu sübut edir.

Say: Xülasə: alət zənciri Paytan, vi env, Paytest və rikvestsdir. vi envi bir dəfə qur, hər terminalda aktivləşdir, versiyaları rikvayrmənts tekstdə bərkit. Tətbiq öz terminalında işləyir, keçən smouk testi isə hamısının qoşulduğunu sübut edir.

RU: Итог: цепочка инструментов — Python, venv, pytest и requests. venv создай один раз, активируй в каждом терминале, версии зафиксируй в requirements.txt. Приложение работает в своём терминале, а проходящий smoke-тест доказывает, что всё соединено.

EN: Summary: the toolchain is Python, venv, pytest and requests. Create the venv once, activate it in every terminal, pin versions in requirements.txt. The app runs in its own terminal, and a passing smoke test proves it's all wired up.

## s26  (~5:27)
Screen: Title card: Növbəti: Modul 1

**AZ:** Saytdakı yoxlama siyahısını keç və hər addımı özün təkrarla. Növbəti modulda pytest-in özünə dərindən gedirik. Görüşənədək!

Say: Saytdakı yoxlama siyahısını keç, və hər addımı özün təkrarla. Növbəti modulda Paytestin özünə dərindən gedirik. Görüşənədək!

RU: Пройди чек-лист на сайте и повтори каждый шаг сам. В следующем модуле глубоко разберём сам pytest. До встречи!

EN: Go through the checklist on the site and repeat each step yourself. In the next module we dive deep into pytest itself. See you!
