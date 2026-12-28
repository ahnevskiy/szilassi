# Как повторить расчёты

[English](en/reproduce.md) · **Русский** · [Все материалы](../README.ru.md)

[Оглавление](../README.ru.md) · [Карта исследований](research-map.html?lang=ru) · [История версий](history.md)

Все команды выполняются из корня репозитория. Для просмотра модели из архива достаточно браузера. Для генераторов нужен Go 1.22 или новее. Тесты Go и JavaScript используют стандартные библиотеки, устанавливать пакеты через npm не требуется.

## Аудит публичного среза · 28 декабря 2026 года

Перед сравнением численных результатов в распакованной копии можно запустить проверку без доступа к сети.

~~~sh
python -B tools/localization.py
~~~

[Проверка локализации](localization.ru.md) сопоставляет обе версии текстов, ссылки и карту исследований. Для расчётов ниже есть отдельные проверки. На CPU мы повторили три исходные серии по 100 000 попыток, пилот на семи плоскостях и 28 успешных попыток из [среза на восьми плоскостях за 582 400 000 попыток](blind-results.ru.md). Все 28 моделей совпали с сохранёнными вплоть до циклов граней. Из них 16 относятся к типу Мижаева V2, ещё 12 — к Röst–Vígh.

Мы также проверили индекс блоков отдельной серии из миллиарда семёрок и повторили проверку геометрии [31 внешней контрольной модели](../experiments/controls/README.md). Полностью длинные серии и замеры на GPU в ходе аудита не повторяли. Проверки внутренние. Они не доказывают полноту классификации восьмигранников или глобальную оптимальность в ветви 08.

## Повторить слепой поиск по случайным плоскостям

В [протоколе поиска](blind.md) приведены диапазоны и команды проверок для CPU. Для Windows x64 есть [инструкция по OpenCL](blind-gpu.md) со сверкой входов, отказов и моделей для семи и восьми плоскостей. Этот опыт относится к ветви 06, шагу 6.2.

Чтобы повторить замеры от начала поиска до записи проверенного блока в SQLite, используйте [протокол очереди](blind-pipeline.md). В нём также приведены команды паузы и продолжения серии.

Для [первых двух находок Мижаева V2](blind.md#eight-hits) можно повторить по одной попытке и проверить склейку. [Автономная фоновая очередь](../experiments/blind/background/README.md) воспроизводит продолжение серии. Индекс семёрок и тесты поиска проверяются из корня проекта.

~~~sh
python -B -m experiments.blind.seven_index
python -B -m unittest experiments.generator.test_base_shapes experiments.blind.test_verify experiments.blind.test_stream experiments.blind.test_pipeline experiments.blind.test_queue experiments.blind.background.test_prepare
python -B -m unittest experiments.blind.test_view_eight experiments.blind.background.test_breakdown experiments.blind.background.test_display
~~~

## Проверить концентрацию кривизны

В [заметке 13](13-curvature-gap.md) приведены обоснование оценки и пороги опыта. Первая команда проверяет каноническую разметку 21 таблицы, вторая вычисляет границы доли на целочисленных уравнениях семи плоскостей.

~~~sh
go test -count=1 -v -run 'TestFaceCycles|TestDeformation|TestCurvature' ./cmd/szilassi
python -B -m experiments.evolution.concentration
python -B -m unittest experiments.evolution.test_concentration
~~~

### Проверить уточнения ветви 08

Для [пороговых семейств](14-curvature-thresholds.md), [границы пространства форм](15-curvature-domain.md) и [таблицы контактов](22-curvature-contacts.md) достаточно стандартной библиотеки Python 3.12. Оставьте проверки Python включёнными. Ключ `-O` отключает часть проверок.

~~~sh
python -B -m experiments.evolution.flat
python -B -m experiments.evolution.short_edges
python -B -m experiments.evolution.check_limits
python -B -m experiments.evolution.check_angles
python -B -m experiments.evolution.check_contacts
python -B -m experiments.evolution.check_coincidences
~~~

Контрольные числа — 21 набор вырожденных углов из 42, 52 комбинации параметров и 76 размеченных наборов с учётом совпадений вершин. При всех трёх порогах рёбра не исчезают.

Для [строгого примера и локального максимума](17-curvature-peak.md), [кривой](20-curvature-curve.md), [исключённых случаев](23-curvature-exclusion.md) и [верхней оценки](24-curvature-bound.md) запустите

~~~sh
python -B -m experiments.evolution.projective
python -B -m experiments.evolution.local_peak
python -B -m experiments.evolution.curve
python -B -m experiments.evolution.check_slices
python -B -m experiments.evolution.exclude_dr
python -B -m experiments.evolution.slices_bound
python -B -m unittest experiments.evolution.test_flat experiments.evolution.test_short_edges experiments.evolution.test_angles experiments.evolution.test_contacts
python -B -m unittest experiments.evolution.test_peak experiments.evolution.test_decision experiments.evolution.test_slide
~~~

Два расчёта пика дают $C_*=0.99795416695418331804972925\ldots$ в пределе. Для исключения двух угловых случаев проверяются 455 и 23 649 узлов. На 764 прямоугольниках воспроизводится прежняя оценка 99,955060 % из заметки 24. В заметке 31 ниже она снижена до 99,87 %. [Экспорт полиномиальной системы](21-curvature-decision.md) и локальный оптимизатор для этих проверок не нужны.

### Проверить новые результаты ветви 08

Используйте Python 3.12 с включёнными проверками. Команды выполняются локально на CPU, достаточно стандартной библиотеки. В [отчёте по ветви](36-branch-08.md) разобраны математические аргументы и роль конечных проверок. Результаты ожидают внешней рецензии.

Для всех вычислительных проверок ветви 08, включая классификацию в Go и Python и повтор эксперимента в Node.js, запустите [единую проверку](../experiments/evolution/check_branch.py). Она читает сохранённые результаты без перезаписи. Большие покрытия могут занять несколько минут. Для повторения отдельных результатов ниже приведены команды.

~~~sh
python -B -m experiments.evolution.check_branch
~~~

**Заметки 26–29.** Начните с [коротких рёбер](26-curvature-orders.md), [необходимых условий локального максимума](27-curvature-variation.md) и [оставшихся угловых профилей](28-curvature-candidates.md). Затем проверьте [границы C и D](29-curvature-boundary.md). Здесь повторно используется расчёт кривой из заметки 20.

~~~sh
python -B -m experiments.evolution.check_orders
python -B -m unittest experiments.evolution.test_orders
python -B -m unittest -v experiments.evolution.test_variation
python -B -m experiments.evolution.check_candidates
python -B -m experiments.evolution.screen_d
python -B -m experiments.evolution.boundary_d
python -B -m experiments.evolution.curve
~~~

Если активны ровно два ограничения, ожидается 13 возможных пар. Остаётся не более пяти угловых профилей и не более 20 размеченных наборов контактов. Проверка границ проходит 43 351 узел в 13 покрытиях, подтверждает строгую отрицательность 13 производных и снова даёт $C_*$.

**Заметки 30–33.** Для [доказательства существования](30-curvature-scales.md) отдельной программы нет. Следующие команды проверяют [общую верхнюю оценку](31-curvature-global.md), примеры и константы для [двух предельных режимов](32-curvature-transition.md) и [полосу вблизи C и D](33-curvature-transfer.md).

~~~sh
python -B -m experiments.evolution.global_bound
python -B -m experiments.evolution.check_flat_orders
python -B -m unittest experiments.evolution.test_flat_orders
python -B -m experiments.evolution.check_transfer
python -B -m unittest -v experiments.evolution.test_boundary_d
~~~

- Для общей оценки проверяется 698 401 конечный параллелепипед, максимальная глубина разбиения равна 44. Без порога площади проверен интервал **99,7954166954 % < sup C < 99,87 %**. Точное значение и достижимость остаются открытыми.
- Когда все три порога стремятся к нулю, коэффициент при уплощении равен $35.726112423\ldots$. Коэффициент для коротких рёбер при равных порогах площади и объёма из заметки 26 равен $8.925418375\ldots$.
- Для полосы проверяются 300 рациональных входов и 311 305 узлов в 103 покрытиях. При разности параметров плоскостей $0<s\le0.005$ для каждой строгой модели получено $C<C_*$.

**Заметка 34.** В [оценках по сечениям](34-curvature-separation.md) используются 14 смежных интервалов разности параметров. При всех трёх исходных порогах получено **99,7954166954 % < sup C < 99,848 %**. Первая команда проверяет несколько миллионов параллелепипедов и может занять несколько минут.

~~~sh
python -B -m experiments.evolution.separation
python -B -m unittest -v experiments.evolution.test_global_bound
~~~

**Заметка 35.** Для [предела по объёму при фиксированном пороге длины](35-curvature-flat.md) запустите

~~~sh
python -B -m experiments.evolution.check_fixed_orders
python -B -m unittest experiments.evolution.test_fixed_orders
~~~

В четырёх интервальных проверках используются 16, 3, 4 и 354 части области. При исходных порогах длины и площади отношение $(1-\sup C)/w^2$ стремится к $40.0134377264\ldots$, когда порог объёма $w$ стремится к нулю. Для отдельного рационального примера зазор, делённый на квадрат объёма модели, равен примерно 40,0134377412.

**Заметки 37–39.** [Проекция](37-curvature-projection.md) и [оценки трёх рёбер](38-curvature-middle.md) исключают соответственно 369 170 и 737 511 конечных областей. [Заметка 39](39-curvature-supremum.md) объединяет диапазоны и доказывает недостижимость супремума. Первые три команды входят в единую проверку. Последняя отдельно повторяет расчёт с другими разрезами и более мелкой сеткой для проекции.

~~~sh
python -B -m experiments.evolution.check_near
python -B -m experiments.evolution.check_middle
python -B -m unittest -v experiments.evolution.test_near experiments.evolution.test_middle
python -B -m experiments.evolution.check_repartition
~~~

**Заметка 40.** [Проверка порога площади](40-curvature-area.md) вычисляет площади всех семи граней предельной модели и их производные в двух системах координат. Эта команда тоже входит в единую проверку.

~~~sh
python -B -m experiments.evolution.check_area
~~~

## Сверить эксперименты со случайными основаниями и другими склейками

Для новых запусков серии C используйте [три режима случайного поиска](search-profiles.md). Команды ниже воспроизводят архивные опыты со своими исходными параметрами.

Для проверки ускорения на видеокарте используйте [парные замеры CPU и GPU](gpu-search.md). Там же описана сверка каждого номера и независимая проверка сохранённых решений.

Для этих опытов использованы Go 1.24.13, Python 3.12 и Node.js 24. В распакованной копии запустите из корня проекта

~~~sh
go test -count=1 ./...
go vet ./...
go run ./cmd/szilassi -experiment main -trial C:65952
node --test cmd/szilassi/lab.test.js experiments/evolution/evolution.test.js
python -B -m unittest experiments.topology.test_topology experiments.hull.test_check experiments.surfaces.test_verify experiments.controls.test_witnesses
python -B -m experiments.topology.charts
python -B -m experiments.topology.audit
python -B -m experiments.topology.large
python -B -m experiments.hull.check
~~~

Проверки обходятся стандартными библиотеками и данными архива. Ожидаются 1 409 решений в трёх основных сериях, 447 различных списков плоскостей, 0 выживших вариантов из 330 496 в проверке шести граней и 59 различных склеек в каталоге для 12 граней. Для 15 граней ожидаются 16 классов в первых 60 результатах ограниченного генератора.

Два дополнительных опыта используют внешние исходные данные. Для новой загрузки [31 контрольной поверхности](../experiments/controls/README.md) нужна сеть, либо заранее скачанный каталог. Для сверки формулы № 1 нужен [отдельный выпуск Polyhedraproof](12-scope.md). Полная проверка опровержений 59 формул в этот набор не входит.

## Получить две формы Силашши

~~~sh
go run ./cmd/szilassi
go run ./cmd/szilassi -index 2 -html second.html
~~~

Обе команды проверяют 147 наборов и находят 2 решения. Первая сохраняет в `szilassi.html` форму с коэффициентами `(2, −1, −3)`, вторая — в `second.html` форму `(1, −1, −3)`. В терминал выводятся рациональные координаты 14 вершин. Готовый HTML можно перенести отдельно. Повторный запуск перезапишет выбранный файл.

Для проверки большей сетки используйте `-limit 12`. Ожидается 283 решения из 7 500 наборов. Параметры, порядок обхода и методика измерения времени описаны в [заметке 02](02-find-szilassi.md).

## Проверить склейку и выпуклую оболочку

~~~sh
go test -count=1 ./...
go vet ./...
go test -count=1 -v -run 'TestFaceCycles|TestDeformation|TestCurvature' ./cmd/szilassi
~~~

Первые две команды запускают тесты и статическую проверку. Последняя показывает ход проверок для семи граней. Контрольная строка `TestCurvatureSigns`

~~~text
brackets 27240, simple 2758, R <= 10: 21
~~~

После проверки соотношений между знаками остаётся 27 240 наборов. Простота граней сокращает их число до 2 758. Ограничение на число вогнутых углов оставляет 21 набор знаков. Каждому из них соответствует отдельная проверка кандидатов в крайние вершины. Число геометрических форм из этого подсчёта не следует.

- [Заметка 01](01-szilassi.md) содержит отдельный перебор склеек на Python 3. Ожидаются две строки троек, переходящие друг в друга при перенумерации.
- [Заметка 05](05-four-vertices.md) объясняет переход от геометрии к конечной проверке, включая особые положения плоскостей. Этот аргумент не требует симметрии моделей генератора.

### Повторить проверку строгого Силашши на Python

[Автономный комплект](../experiments/strict7/README.md) использует только стандартную библиотеку Python 3.12. Из корня репозитория выполните

~~~sh
python -B experiments/strict7/verify.py
python -B experiments/strict7/audit.py
python -B experiments/strict7/reference.py
python -B -m unittest discover -s experiments/strict7 -v
~~~

Первая команда заново перебирает склейки и знаки, затем сравнивает результат с [сертификатами](../experiments/strict7/certificates.json). Ожидаются 120 маркированных склеек в одной орбите и те же числа 27 240, 2 758 и 21, что в Go. Вторая команда проверяет 42 свидетельства некрайности в сохранённых таблицах. Чтобы проверить полноту списка, нужен первый запуск. Третья команда проверяет точную геометрию эталона и пределы дефектов при растяжении. Последняя запускает семь тестов. [Протокол и контрольная сумма](../experiments/strict7/RUN.md) позволяют сверить результат.

## Повторить шесть опытов с кривизной

Проверено в Node.js 24.14.0.

~~~sh
node --test cmd/szilassi/lab.test.js
node cmd/szilassi/flow.js
~~~

Вторая команда выводит шесть строк JSON. Сравните число шагов `steps`, конечную энергию `end` и отношение кратчайшего ребра к диаметру `edgeRatio` с [таблицей в заметке 06](06-evolution.md). Например, для `a = 2` и порога `guard = 0.02` в первой серии принято 111 шагов, конечная энергия составила около 99,337 рад². Это численный эксперимент.

## Повторить опыт с плоским контуром

~~~sh
go run . -v 6 -r 1000 -seed 42 -img map.png
~~~

В `map.png` получится шестиугольник на сетке 1000 × 1000. Без `-seed` программа сама выбирает и печатает начальное значение. Сохраните его вместе с параметрами и версией кода. В Windows тот же запуск можно выполнить через `.\make.bat -seed 42`.

- `-v` задаёт число вершин, начиная с трёх. Оно не может превышать число точек сетки.
- `-r` задаёт длину стороны изображения от 2 до 8192 пикселей. При верхней границе буфер RGBA занимает 256 МиБ.
- `-attempts` ограничивает число попыток построить весь контур. По умолчанию их 1000. На одну очередную вершину отводится до 64 случайных кандидатов, затем построение начинается заново. Исчерпание попыток не доказывает невозможность построения.

В серии C команда поиска по семи плоскостям вызывает генератор плоских контуров. Как воспроизвести случайное основание и все шесть наклонов, описано в [заметке 07](07-generator.md). Самостоятельная команда генератора сохраняет только контур.

## Где искать реализацию

| Задача | Файлы |
|---|---|
| Поиск в пространстве и экспорт HTML | [Команда и семейство плоскостей](../cmd/szilassi/main.go), [точная геометрия](../cmd/szilassi/geometry.go), [проверки](../cmd/szilassi/geometry_test.go), [замеры](../cmd/szilassi/search_test.go) |
| Проверка знаков и крайних точек | [curvature_test.go](../cmd/szilassi/curvature_test.go) |
| Интерактивная модель | [Страница](../cmd/szilassi/view.html?lang=ru), [геометрия](../cmd/szilassi/lab.js), [эволюция](../cmd/szilassi/flow.js), [управление и отрисовка](../cmd/szilassi/viewer.js), [тесты](../cmd/szilassi/lab.test.js) |
| Генератор 2020 года | [Команда](../main.go), [контуры](../internal/polygon/polygon.go), [отрезки](../internal/polygon/segment.go), [запись PNG](../internal/polygon/canvas.go), [тесты](../internal/polygon/polygon_test.go) |

В исходниках `view.html` загружает три соседних файла JavaScript. Команда Go встраивает эти файлы и координаты выбранной модели в одну страницу.
