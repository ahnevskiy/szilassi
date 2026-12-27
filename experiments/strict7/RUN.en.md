# Verification run log

**English** · [Русский](RUN.md) · [All notes](../../README.md)

27 December 2026. Windows, Python 3.12.10, standard library. All commands were run from the `strict7` directory. The initial run of `python -B verify.py --write` created `certificates.json`. A second run without the flag compared the result with the saved file. See the [note](README.en.md) for sources and the verification procedure.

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

SHA-256 checksum of `certificates.json` encoded in UTF-8 with LF line endings

~~~text
d87b3d1772b77fa2faa2183de9f8177c90d97475635132784160e22e1e12b623
~~~

For example, verify this in PowerShell with `Get-FileHash -Algorithm SHA256 -LiteralPath .\certificates.json`. Runtime depends on the computer. The JSON contents are reproducible and exclude timing information.

This is an internal check. There has been no external review.
