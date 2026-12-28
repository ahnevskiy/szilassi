"""Optional regeneration with python-sat 1.9.dev28 (Glucose4).
The checker and the proof itself do not require a SAT solver.
"""

import time

from formula import HERE, TYPES, blocked
from pysat.solvers import Glucose4

for key in TYPES:
    formula, assignments, counts = blocked(key)
    start = time.monotonic()
    with Glucose4(bootstrap_with=formula, with_proof=True) as solver:
        assert solver.solve() is False
        proof = solver.get_proof()
    added = [s.strip() for s in proof if not s.startswith("d ")]
    assert added[-1] == "0"
    (HERE / f"{key}.rup").write_text(
        "\n".join(added) + "\n", encoding="ascii", newline="\n"
    )
    print(
        key,
        len(formula),
        len(added),
        sum(len(s) for s in added),
        time.monotonic() - start,
        flush=True,
    )
