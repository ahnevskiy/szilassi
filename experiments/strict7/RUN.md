# Протокол контрольного запуска

[English](RUN.en.md) · **Русский** · [Все материалы](../../README.ru.md)

27 декабря 2026 года. Windows, Python 3.12.10, стандартная библиотека. Все команды запускались из каталога `strict7`. Первичный запуск `python -B verify.py --write` создал `certificates.json`. Повторный запуск без флага сравнил результат с сохранённым файлом. Источники и протокол проверки см. в [заметке](README.md).

~~~text
> python -B verify.py
Gluings {'labelled': 120, 'orbits': 1, 'fixed_cycle': ['124 135 136 145 235 246 256 346', '125 134 135 146 236 245 246 356']}
Counts {'gp': 27240, 'simple_faces': 2758, 'bound': 21}
Profiles {'0111122': 21, '1112223': 1764, '1122222': 945, '2222223': 28}
Witnesses 42

> python -B audit.py
Scalar checks passed for all 21 cases and 42 witnesses.

> python -B reference.py
Limits in units of pi: {'012': 0, '045': 0, '124': 2, '145': 2, '235': 2, '256': 2}

> python -B -m unittest -v
test_all_orders_of_a_bracket (test_strict7.StrictSeven.test_all_orders_of_a_bracket) ... ok
test_complete_recalculation (test_strict7.StrictSeven.test_complete_recalculation) ... ok
test_exact_embedding_and_stretch (test_strict7.StrictSeven.test_exact_embedding_and_stretch) ... ok
test_opposite_octant_is_not_necessary_for_a_saddle (test_strict7.StrictSeven.test_opposite_octant_is_not_necessary_for_a_saddle) ... ok
test_reject_corrupt_certificate (test_strict7.StrictSeven.test_reject_corrupt_certificate) ... ok
test_scalar_certificates (test_strict7.StrictSeven.test_scalar_certificates) ... ok
test_truth_table_layout (test_strict7.StrictSeven.test_truth_table_layout) ... ok

----------------------------------------------------------------------
Ran 7 tests in 7.678s

OK
~~~

Контрольная сумма SHA-256 файла `certificates.json` в UTF-8 с переводами строк LF

~~~text
d87b3d1772b77fa2faa2183de9f8177c90d97475635132784160e22e1e12b623
~~~

Проверяется, например, командой PowerShell `Get-FileHash -Algorithm SHA256 -LiteralPath .\certificates.json`. Время прогона зависит от компьютера. Содержимое JSON воспроизводимо, время в него не включено.

Статус проверки внутренний. Внешняя рецензия не проводилась.
