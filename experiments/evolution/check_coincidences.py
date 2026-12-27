"""Rational witnesses for all 76 labelled contact profiles in note 22."""

from collections import Counter
from fractions import Fraction as Q

from experiments.evolution.check_angles import families, path
from experiments.evolution.check_contacts import Limit, code, coincident_by_flags
from experiments.evolution.check_limits import metric_check, realize, replace, validate

if not __debug__:
    raise RuntimeError("Run without -O.")

# Relative to the parameter limits of note 18, set p, b_I, b_M and split.
# The special split is x_T/g_0 at T, y_U/g_1 at U.
HALF = Q(1, 2)
EXTRA = {
    "A": (Q(1, 10), Q(2, 285), Q(1, 4), HALF),
    "Am": (Q(1, 10), Q(1, 30), 0, HALF),
    "Ai": (Q(2, 19), 0, Q(1, 4), HALF),
    "Aim": (Q(1, 8), 0, 0, HALF),
    "AR": (HALF, Q(1, 3), 2, HALF),
    "ARm": (HALF, 1, 0, HALF),
    "ARTi": (HALF, 0, 2, Q(5, 6)),
    "ARTim": (HALF, 0, 0, Q(3, 4)),
    "C": (HALF, Q(8, 35), 2, HALF),
    "Cm": (HALF, Q(3, 7), 0, HALF),
    "CS": (HALF, 1, 2, HALF),
    "CSUm": (1, 1, 0, HALF),
}


def mirror(w):
    a, b, t, p, h, first, second, i, m = w
    return b, a, 1 - t, 1 - h, 1 - p, second, first, m, i


def reflected(flags, low_i, low_m):
    return flags.translate(str.maketrans("ABCDRSTU", "BADCSRUT")), low_m, low_i


def alternate(args, tau):
    flags, low_i, low_m = args
    p, bi, bm, split = EXTRA[code(*args)]
    w = path(flags, low_i, low_m, tau)
    if "U" not in flags:
        w = replace(w, p=p)
    if low_i:
        assert bi == 0
        if "T" in flags:
            w = replace(w, bI=w[7] * (1 - split) / split)
    else:
        assert bi > 0
        w = replace(w, bI=bi)
    if low_m:
        assert bm == 0
        if "U" in flags:
            w = replace(w, bM=w[8] * (1 - split) / split)
    else:
        assert bm > 0
        w = replace(w, bM=bm)
    return w, split


def inspect(args, w, split):
    pts = realize(w, split=split)
    metrics = metric_check(pts)
    model = Limit(pts)
    assert model.coincidences == coincident_by_flags(*args, w, split)
    profile = (
        tuple(sorted(model.contacts.items())),
        tuple(sorted(model.self_contacts.items())),
        tuple(model.coincidences),
    )
    return profile, metrics, pts


def audit():
    all_keys = list(families())
    original = {}
    stats = []
    for args in all_keys:
        profile, _, _ = inspect(args, path(*args, Q(0)), HALF)
        original[args] = profile
    assert len({orig[0] for orig in original.values()}) == 48
    assert len({orig[:2] for orig in original.values()}) == 52

    profiles = set(original.values())
    modified = set()
    for args in all_keys:
        if code(*args) not in EXTRA:
            continue
        w, split = alternate(args, Q(0))
        for key in (args, reflected(*args)):
            mirror_it = key != args
            current = mirror(w) if mirror_it else w
            profile, metrics, pts = inspect(key, current, split)
            pair = {"A": "GT", "B": "EU", "C": "UX", "D": "TY"}[key[0][0]]
            prev = original[key]
            assert prev[:2] == profile[:2]
            assert pair not in prev[2] and set(profile[2]) == set(prev[2]) | {pair}
            assert profile not in profiles
            modified.add(key)
            profiles.add(profile)
            stats.append(metrics)
            for tau in (Q(1, 100000), Q(1, 10000000)):
                wt, _ = alternate(args, tau)
                if mirror_it:
                    wt = mirror(wt)
                validate(wt)
                nearby = realize(wt)
                metric_check(nearby)
                assert max(abs(x - y) for v in pts for x, y in zip(nearby[v], pts[v])) < 50 * tau

    def eligible(key):
        flags, low_i, low_m = key
        return (
            ("A" in flags and "S" not in flags)
            or ("B" in flags and "R" not in flags)
            or ("C" in flags and not low_i)
            or ("D" in flags and not low_m)
        )

    assert modified == {key for key in all_keys if eligible(key)}
    assert len(modified) == 24 and len(profiles) == 76
    survivors = {key for key in all_keys if key[0] in ("", "R", "RT", "S", "SU", "C", "D")}
    assert len(survivors) == 20 and len(survivors & modified) == 4
    minima = tuple(map(min, zip(*stats)))
    assert minima == (Q(1, 1089), Q(32761, 32670000), Q(1, 1800))
    print("After the exclusions in notes 15 and 23:", len(survivors) + len(survivors & modified))
    print("Pairs only: 48. With self-contacts: 52. With coincidences:", len(profiles))
    print(
        "Additional profiles by projection:",
        dict(sorted(Counter(k[0][0] for k in modified).items())),
    )
    print("Worst squared ratios for the additional witnesses:", *minima)
    return len(profiles)


if __name__ == "__main__":
    audit()
