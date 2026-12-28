"""Reproduce the two-threshold enumeration and check the variations in note 27."""

import unittest
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt

from .check_angles import LABEL
from .check_limits import cross, dot, faces, pairs, sub
from .check_slices import EDGES, solve_rows
from .concentration import check_size, concentration
from .test_slide import measurements

DROP = {"PR", "QS", "PT", "UQ", "RC", "SD", "TX", "UY", "3", "6"}
RISE = {"AP", "BQ", "RU", "ST", "1", "2", "4", "5", "V"}
OTHER = {"0", "GX", "EY", "XY", "AB", "CD", "AE", "ED", "BG", "CG"}
CONSTRAINTS = DROP | RISE | OTHER

# These are possible blockers, not assertions about which derivatives are negative.
BLOCKERS = [
    set(row.split())
    for row in (
        "V 2 3 4 RC RU UY GX EY XY",
        "V 3 4 5 CG RU UY GX EY XY",
        "V 1 2 6 ED ST TX GX EY XY",
        "V 1 5 6 SD ST TX GX EY XY",
    )
]
INCREASE_U = {
    "AP",
    "PR",
    "PT",
    "TX",
    "ST",
    "GX",
    "BG",
    "XY",
    "0",
    "1",
    "2",
    "5",
    "6",
    "V",
}
DECREASE_V = {
    "BQ",
    "QS",
    "UQ",
    "UY",
    "RU",
    "EY",
    "AE",
    "XY",
    "0",
    "4",
    "5",
    "2",
    "3",
    "V",
}


def small_sets(size):
    """Successive necessary conditions, only for zero, one or two active constraints."""
    for subset in combinations(sorted(CONSTRAINTS), size):
        active = set(subset)
        if "0" not in active and not (active & DROP and active & RISE):
            continue
        if not all(active & row for row in BLOCKERS):
            continue
        if "0" in active and active & {"GX", "EY", "XY"}:
            continue
        if active == {"1", "3"} or active == {"4", "6"}:
            continue
        if "TX" in active and active & {"RU", "4"}:
            continue
        if "UY" in active and active & {"ST", "1"}:
            continue
        yield frozenset(active)


def examples():
    # The first three give all three signs of the coefficient of y in §5.
    for m in (Q(1, 10), Q(61, 240), Q(1)):
        k, g, d, u, v, ell, i, j = map(
            Q, ("1/10", 1, 1, "1/4", "3/4", "2/3", 4, "3/100")
        )
        yield (k, g, d, u, v, ell, m, i, j)
        yield (1 / k, d / k, g / k, 1 - v, 1 - u, j, i, m, ell)


def translated(params, h=0, x=0, y=0):
    """Use a,b,c as orthonormal coordinates in a sample tetrahedron."""
    k, g, d, u, v, ell, m, i, j = params
    if x < 0:
        # The new C lies outside the original tetrahedron. Solve in the
        # new hull, then return to the original Cartesian coordinates.
        assert not h and not y
        t = 1 - x
        moved = (
            k,
            t * g + x * d,
            d,
            (u - x) / t,
            (v - x) / t,
            (ell + x) / t,
            (m + x) / t,
            i / t,
            j / t,
        )
        return {name: (a, b, t * c) for name, (a, b, c) in translated(moved).items()}
    rows = (
        (1 + h, k + h, -g + h, -d + h),
        (0, 0, -u, 1 - u),
        (0, 1, 0, 0),
        (-ell - x, -m - x, -x, 1 - x),
        (0, 0, -v, 1 - v),
        (1, 0, 0, 0),
        (-i - y, -j - y, 1 - y, -y),
    )
    return {name: q[:3] for name, q in solve_rows(rows).items()}


def tilt_section(params, change, step):
    """Solve the moved planes in the new hull, then recover the old coordinates."""
    k, g, d, u, v, ell, m, i, j = params
    rows = [
        (1, k, -g, -d),
        (0, 0, -u, 1 - u),
        (0, 1, 0, 0),
        (-ell, -m, 0, 1),
        (0, 0, v, v - 1),
        (1, 0, 0, 0),
        (-i, -j, 1, 0),
    ]
    face, delta = {
        "4+a": (4, (1, 0, 0, 0)),
        "1+b": (1, (0, 1, 0, 0)),
        "4+a-1": (4, (0, -1, -1, -1)),
        "4+1": (4, (1, 1, 1, 1)),
    }[change]
    rows[face] = tuple(x + step * y for x, y in zip(rows[face], delta))
    center = (0, 0, 1 - u, u) if face == 4 else (0, 0, 1 - v, v)
    hull = [tuple(Q(j == index) for j in range(4)) for index in range(4)]
    for index in (0, 1):
        scale = dot(rows[face], center) / dot(rows[face], sub(center, hull[index]))
        hull[index] = tuple(x + scale * (y - x) for x, y in zip(center, hull[index]))
    return in_frame(rows, hull)


def in_frame(rows, hull):
    local = [tuple(dot(row, p) for p in hull) for row in rows]
    return {
        name: tuple(dot(weight, axis) for axis in zip(*hull))[:3]
        for name, weight in solve_rows(local).items()
    }


def s_shift(params, x, y):
    """Keep the 056 incidence well-conditioned along an S sequence."""
    k, g, d, u, v, ell, m, i, j = params
    h = g * y
    rows = (
        (1 + h, k + h, -g + h, -d + h),
        (0, 0, -u, 1 - u),
        (0, 1, 0, 0),
        (-ell - x, -m - x, -x, 1 - x),
        (0, 0, -v, 1 - v),
        (1, 0, 0, 0),
        (-i - y, -j - y, 1 - y, -y),
    )
    return in_frame(
        rows, ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1 - x, x), (0, 0, y, 1 - y))
    )


def near_s():
    for d in (Q(1, 100), Q(1, 10**12)):
        for i in (2 + d, Q(4)):
            yield (
                Q(1, 10),
                Q(1),
                d,
                Q(1, 4),
                Q(3, 4),
                Q(2, 3),
                Q(1),
                i,
                Q(1, 10) / (1 + d),
            )


class VariationTests(unittest.TestCase):
    def test_candidate_pairs(self):
        self.assertEqual(len(CONSTRAINTS), 29)
        self.assertEqual(list(small_sets(0)), [])
        self.assertEqual(list(small_sets(1)), [])
        candidates = set(small_sets(2))
        self.assertEqual(len(candidates), 13)
        self.assertEqual(
            candidates,
            {frozenset(("V", a)) for a in DROP | {"0"}}
            | {frozenset(("3", "ST")), frozenset(("6", "RU"))},
        )

    def test_tilts(self):
        for params in examples():
            pts = translated(params)
            before = measurements(pts)
            self.assertEqual(set(before), CONSTRAINTS)
            upper = concentration(pts, faces)[0][1]
            for idx, blocked in enumerate(BLOCKERS, 5):
                tilted = list(params)
                tilted[idx] += Q(1, 10**7)
                after = translated(tilted)
                self.assertGreater(concentration(after, faces)[0][0], upper)
                values = measurements(after)
                for key in CONSTRAINTS - blocked:
                    self.assertGreaterEqual(values[key], before[key], (idx, key))
                self.assertGreater(values["0"], before["0"])

    def test_tilts_about_ab(self):
        middle = tuple(map(Q, (1, 1, 1, "1/4", "3/4", "2/3", 4, 4, "1/3")))
        for params in (*examples(), middle):
            pts = translated(params)
            before = measurements(pts)
            upper = concentration(pts, faces)[0][1]
            for idx, sign, blockers in ((3, 1, INCREASE_U), (4, -1, DECREASE_V)):
                if sign * (params[0] - 1) > 0:
                    continue
                tilted = list(params)
                tilted[idx] += Q(sign, 10**7)
                after = translated(tilted)
                self.assertGreater(concentration(after, faces)[0][0], upper)
                values = measurements(after)
                for key in CONSTRAINTS - blockers:
                    self.assertGreaterEqual(values[key], before[key], (idx, key))
                for key in ("3", "CG") if idx == 3 else ("6", "ED"):
                    self.assertGreater(values[key], before[key])

    def test_near_s(self):
        self.assertEqual(BLOCKERS[1] & BLOCKERS[2] & INCREASE_U, {"V", "GX", "XY"})
        step = Q(1, 10**6)
        for delta in (Q(1, 100), Q(1, 10**8)):
            for i in (2 + delta, Q(4)):
                params = (
                    Q(1, 10),
                    Q(1),
                    delta,
                    Q(1, 4),
                    Q(3, 4),
                    Q(2, 3),
                    Q(1),
                    i,
                    Q(1, 10) / (1 + delta),
                )
                before = measurements(translated(params))
                outward = measurements(translated(params, x=-step))
                self.assertGreater(outward["V"], before["V"])
                if i == 4:
                    inward = measurements(translated(params, x=step))
                    for key in ("GX", "XY"):
                        self.assertGreater(inward[key], before[key])

    def test_section_tilts(self):
        # A fixed step, including sequences approaching both S and Si.
        step = Q(1, 10**5)
        for params in (*examples(), *near_s()):
            u, v = params[3:5]
            pts = translated(params)
            before = measurements(pts)
            (lo, hi), _ = concentration(pts, faces)
            for change in ("4+a", "1+b", "4+a-1", "4+1"):
                moved = tilt_section(params, change, step)
                values = measurements(moved)
                (low, high), _ = concentration(moved, faces)
                self.assertEqual(moved[LABEL["S"]], pts[LABEL["S"]])
                if change == "4+1":
                    self.assertLessEqual(max(lo, low), min(hi, high))
                    a, b, _ = pts[LABEL["X"]]
                    factor = 1 + step / ((v - u) * (1 - a - b))
                    self.assertGreater(factor, 1 + step / (v - u))
                    self.assertEqual(values["XY"], before["XY"] * factor**2)
                    self.assertEqual(
                        values["AB"], before["AB"] * (1 + step / (v - u)) ** 2
                    )
                    continue
                self.assertGreater(low, hi)
                if change == "4+a-1":
                    self.assertEqual(values["GX"], before["GX"])
                    self.assertEqual(moved[LABEL["A"]], pts[LABEL["A"]])
                    t = step / (v - u)
                    self.assertEqual(moved[LABEL["B"]], (0, 1 - t, t * (1 - u)))
                    continue
                self.assertGreater(values["V"], before["V"])
                fixed = "PR QS PT RC SD TX" if change == "4+a" else "PR QS UQ RC SD UY"
                for key in fixed.split():
                    self.assertEqual(values[key], before[key])
                for key in ("0", "3" if change == "4+a" else "6"):
                    self.assertGreater(values[key], before[key])

    def test_s_shift(self):
        step = Q(1, 10**5)
        for params in near_s():
            pts = translated(params)
            (lo, hi), volume = concentration(pts, faces)
            initial = pts[LABEL["S"]]
            g, d = params[1:3]

            def projected(face, pts=pts):
                return (
                    abs(sum(cross(pts[a], pts[b])[2] for a, b in pairs(faces[face])))
                    / 2
                )

            p = projected("3")
            q = projected("6") - g * projected("0") / (g - d)
            directions = [(-1, 0), (0, 1), (-1, 1)]
            if params[7] == 4:
                directions.extend(((0, -1), (1, -1)))
            for x, y in directions:
                values = []
                for k in (1, 2, 3):
                    delta = k * step
                    moved = s_shift(params, delta * x, delta * y)
                    expected = tuple(
                        (1 - delta * y) * s + delta * y * c
                        for s, c in zip(initial, pts[LABEL["C"]])
                    )
                    self.assertEqual(moved[LABEL["S"]], expected)
                    if k == 1:
                        (low, high), _ = concentration(moved, faces)
                        self.assertLessEqual(max(lo, low), min(hi, high))
                    values.append(measurements(moved)["V"])
                # The signed volume is cubic in the parallel offsets.
                a, b, c = values
                self.assertEqual(
                    (-11 * volume + 18 * a - 9 * b + 2 * c) / (6 * step), -x * p - y * q
                )

    def test_slide_s_at_volume_threshold(self):
        # Choose the fourth altitude separately for each model, so AB and AC
        # are diameters, V=1/100 exactly, and all 28 other tests have slack.
        for params in near_s():
            height = Q(1, 80) / measurements(translated(params))["V"]
            hull = (
                (0, 0, 0),
                (1, 0, 0),
                (Q(3, 5), Q(4, 5), 0),
                (Q(1, 2), Q(2, 5), height),
            )

            def physical(p, hull=hull):
                return {
                    name: tuple(dot((*w, 1 - sum(w)), axis) for axis in zip(*hull))
                    for name, w in translated(p).items()
                }

            def check(pts):
                _, volume = concentration(pts, faces)
                edge2, area2, vol2 = check_size(pts, faces, volume)
                self.assertGreater(edge2, Q(1, 50) ** 2)
                self.assertGreater(area2, Q(1, 100) ** 2)
                self.assertEqual(vol2, volume**2)
                return volume

            self.assertEqual(check(physical(params)), Q(1, 100))
            k, g, d = params[:3]
            for sigma in (Q(19, 40), Q(1, 2), Q(3, 5)):
                # The intermediate slide can lower the volume. The final
                # tilt uses L=a+(b-b_S)/10 and is checked against every bound.
                j = k * (1 - sigma) / (g * (1 - sigma) + d * sigma)
                slid = (*params[:-1], j)
                s_point = translated(slid)[LABEL["S"]]
                b = s_point[1]
                step = Q(1, 1000)
                normalizer = 1 + step * (1 - b / 10)
                tilted = (
                    (k + step * (1 - b) / 10) / normalizer,
                    (g + step * b / 10) / normalizer,
                    (d + step * b / 10) / normalizer,
                    *slid[3:],
                )
                self.assertEqual(translated(tilted)[LABEL["S"]], s_point)
                self.assertGreater(check(physical(tilted)), Q(1, 100))

            if d > Q(1, 10**10):
                continue
            # Approach each endpoint of the allowed slide interval, using
            # the limiting line D + b*(B-D + (k/g)*(C-D)) to choose sigma.
            u, v = params[3:5]
            j0 = k / g
            axis = tuple((b - d0) + j0 * (c - d0) for b, c, d0 in zip(*hull[1:]))
            length2 = dot(axis, axis)
            scale = 10**10
            length = Q(
                isqrt(length2.numerator * scale**2 // length2.denominator), scale
            )
            increment = Q(".020001") / length
            for edge, b in (
                ("QS", (1 - v) / (1 - v + j0) + increment),
                ("ST", (1 - u) / (1 - u + j0) - increment),
            ):
                sigma = 1 - j0 * b / (1 - b)
                self.assertTrue(u < sigma < v)
                j = k * (1 - sigma) / (g * (1 - sigma) + d * sigma)
                factor = 1 + Q(1, 10**5)
                model = physical((k / factor, g / factor, d / factor, *params[3:-1], j))
                self.assertGreater(check(model), Q(1, 100))
                self.assertLess(measurements(model)[edge], Q(".020002") ** 2)

    def test_first_variations(self):
        # Linearized vertex paths give polynomials of degree at most four
        # for squared lengths, squared areas and signed volume. The stencil
        # below extracts the linear coefficient exactly on each sign branch.
        step = Q(1, 10**7)
        for params in examples():
            pts = translated(params)
            moved = translated(params, h=step)
            velocity = {
                k: tuple(x / step for x in sub(moved[k], p)) for k, p in pts.items()
            }

            def first(field, velocity=velocity, pts=pts):
                def at(t):
                    return measurements(
                        {
                            k: tuple(
                                x + t * field[k] * y for x, y in zip(p, velocity[k])
                            )
                            for k, p in pts.items()
                        }
                    )

                a, b, c, d = (at(t * step) for t in (-2, -1, 1, 2))
                return {k: (a[k] - 8 * b[k] + 8 * c[k] - d[k]) / (12 * step) for k in a}

            one = first(dict.fromkeys(pts, 1))
            field = {k: dot((2, -3, 5), p) - 1 for k, p in pts.items()}
            var = first(field)
            # F0 has nonzero a coefficient, so projecting to b,c preserves
            # area ratios and the centroid of its planar triangle fan.
            origin = LABEL["P"]
            total = moment = 0
            for a, b in pairs(faces["0"]):
                weight = cross(sub(pts[a], pts[origin]), sub(pts[b], pts[origin]))[0]
                total += weight
                moment += weight * (field[origin] + field[a] + field[b]) / 3
            self.assertEqual(var["V"], one["V"] * moment / total)
            for key, names in (
                ("3", "RU"),
                ("6", "ST"),
                ("RC", "R"),
                ("SD", "S"),
                ("TX", "T"),
                ("UY", "U"),
            ):
                value = sum(field[LABEL[name]] for name in names) / len(names)
                self.assertEqual(var[key], one[key] * value)
            for edge in ("PR", "QS", "PT", "UQ", "RU", "ST"):
                a, b = map(LABEL.get, edge)
                length = sub(pts[a], pts[b])
                s, t = 2 * dot(length, velocity[a]), -2 * dot(length, velocity[b])
                self.assertNotEqual(s + t, 0)
                self.assertEqual(var[edge], s * field[a] + t * field[b])

    def test_translations(self):
        signs = set()
        step = Q(1, 10**7)
        for params in examples():
            k, g, d, u, v, ell, m, i, j = params
            pts = translated(params)
            before = measurements(pts)
            for x, y, edge in ((step, 0, "GX"), (0, step, "EY")):
                moved = translated(params, x=x, y=y)
                for a, b in EDGES:
                    r, s = sub(pts[a], pts[b]), sub(moved[a], moved[b])
                    self.assertFalse(any(cross(r, s)))
                    self.assertGreater(dot(r, s), 0)
                values = measurements(moved)
                for key in ("0", edge):
                    self.assertGreater(values[key], before[key])
                factor = 1 + ((i - j) * x + (m - ell) * y) / (m * i - j * ell)
                self.assertEqual(values["XY"], before["XY"] * factor**2)

            fu, fv = g * (1 - u) + d * u, g * (1 - v) + d * v
            sign = (ell + u) * (k + fu) - (m + u) * (1 + fu)
            signs.add((sign > 0) - (sign < 0))
            offsets = (
                {"y": step}
                if sign < 0
                else {"h": step * (1 + fv) / (v + ell), "x": step}
            )
            moved = translated(params, **offsets)
            values = measurements(moved)
            self.assertEqual(values["RU"], before["RU"])
            for key in ("TX", "4"):
                self.assertGreater(values[key], before[key])
            # Tilt F6 with RU still active after the translation.
            tilted = list(params)
            tilted[7] += step / 100
            after = translated(tilted, **offsets)
            changed = measurements(after)
            self.assertEqual(changed["RU"], before["RU"])
            self.assertGreater(changed["TX"], before["TX"])
            self.assertGreater(
                concentration(after, faces)[0][0], concentration(pts, faces)[0][1]
            )
            self.assertEqual(moved[LABEL["A"]], pts[LABEL["A"]])
            self.assertEqual(moved[LABEL["B"]], pts[LABEL["B"]])
        self.assertEqual(signs, {-1, 0, 1})
