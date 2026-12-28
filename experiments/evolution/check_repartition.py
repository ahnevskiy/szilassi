"""Optional sensitivity check for the two covers of note 39.

Run python -B -m experiments.evolution.check_repartition. The partitions,
the precision of the first cover and the second volume checksum differ
from the primary run. The analytic inequalities are shared.
"""

from itertools import pairwise
from math import isqrt
from unittest.mock import patch

from . import check_middle as middle
from . import check_near as near

STRIPS = (
    ((5, 9, 16, 25), (10, 14, 19, 24, *range(29, 150, 10), 150)),
    ((25, 34, 47, 63, 79, 91, 100), (10, 14, 19, 24, 29, 39, 49, 59, 69, 70)),
)
CUTS = (5, 15, 25, 40, 60, 75, 90, 100)


def projection():
    n = 10**11
    pi = near.PI_DOWN * n // near.SCALE
    root3 = isqrt(3 * n * n) + 1
    assert (
        pi * near.SCALE <= near.PI_DOWN * n <= near.PI_UP * n <= (pi + 1) * near.SCALE
    )
    assert 8 * (pi + 1) * (10**12 - near.C) * 10000 < 516 * near.C * n
    assert 516 * root3 < 4 * 224 * n
    with patch.multiple(
        near,
        N=n,
        N2=n * n,
        E=n // 50,
        PI=pi,
        RT=isqrt(2 * n * n),
        RT3=root3,
        STRIPS=STRIPS,
    ):
        middle.check_join()
        for (sides, cuts), expected in zip(
            STRIPS, ((51, 190880, 23), (54, 270745, 24)), strict=True
        ):
            result = near.certify(sides, cuts)
            print("Projection", sides, result, flush=True)
            assert result == expected


def complementary():
    n = middle.N
    minimum = n // 21
    count = 0
    with patch.object(middle, "CUTS", CUTS):
        middle.check_join()
        for left, right in pairwise(CUTS):
            codes, depth, area = middle.cover(left, right)
            mass = 14 * n * (n - minimum)
            if left >= 25:
                mass += 8 * n * minimum
            assert area == mass * (3 * n // 8) * (94 * n // 100) ** 2 * (
                (right - left) * n // 1000
            )
            count += sum(codes.values())
            print("Complement", left, right, sum(codes.values()), depth, flush=True)
    assert count == 702312


if __name__ == "__main__":
    projection()
    complementary()
