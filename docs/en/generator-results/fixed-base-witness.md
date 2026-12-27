# What can zero hits in a million attempts conceal?

**English** · [Русский](../../generator-results/fixed-base-witness.md) · [All notes](../../../README.md)

27 December 2026 · Branch 02 · Step 2.2 · Directed search after fixed-base-02

**For six missed bases we found solutions on the same grid of 121 values. For one more base the first feasible grid has 167 values.** All constructions were rechecked in rational coordinates. They are excluded from the random experiment statistics.

## Results for all 300 control bases

| Base | Random hits at 121 | Additional at 121 | First feasible at 167 | Excluded by scheme constraints | Total |
|---|---:|---:|---:|---:|---:|
| Convex | 37 | 5 | 1 | 57 | 100 |
| One reflex vertex | 5 | 1 | 0 | 94 | 100 |
| Two opposite reflex vertices | 3 | 0 | 0 | 97 | 100 |
| All | 45 | 6 | 1 | 248 | 300 |

We found solutions for 51 bases on the standard grid. Random search with a million draws per contour found 45 of them, about 88%. On the 167-level grid, 52 bases admit a solution. Every integer tuple from the 121-level grid still fits as the index range extends from $[-60,60]$ to $[-83,83]$. Changing the common step from $1/5$ to $12/83$ simply multiplies all heights by $83/60$. The result applies to these ordered contours, gluing A and the generator's criteria. The negative conclusions rely on the completeness of the computer-assisted analysis of 21 cases in [Note 05](../05-four-vertices.md). There has been no external review.

## Seven constructions missed by random search

The C number refers to the standard contour selection stream with seed 2026122704. The six indices follow the generator's order, with the first plane passing through the last and first vertices. For L levels the coefficient equals the index times 24/(L−1).

| Number | Levels | Indices |
|---|---:|---|
| C:6685 | 121 | −20, −17, 9, 39, 35, −22 |
| C:6876 | 121 | 0, 30, −6, 1, 30, 10 |
| C:10484 | 121 | 32, −1, −8, 32, 8, 13 |
| C:11905 | 121 | 6, 11, −12, −3, −22, −57 |
| C:21886 | 121 | 11, −9, −1, 46, 5, 6 |
| C:556 | 121 | 0, 60, 0, 0, 1, 2 |
| C:15634 | 167 | −73, −83, −43, 76, 69, −49 |

## Why a directed search for tilts is possible

With the points fixed, the rows of the side plane equations have the form (aᵢ, bᵢ, mᵢkᵢ, −dᵢ). Only one column changes. By linearity of the determinant, each required sign for a quadruple of side planes and each sign of a normal determinant at the eight vertices off the base imposes a linear inequality on the six indices.

1. Repeating the sign enumeration for scheme A gave 27,240 patterns, 2,758 after the simplicity check and 21 after bounding the number of reflex angles. For each contour we checked the 20 signs for triples of lines and the signs of vertex positions relative to the lines, allowing reorientation of the equations. We ignored zeros for exclusion. At this stage 178 contours were incompatible with all cases.
2. The remaining 122 contours yielded 322 systems of 15 + 8 strict linear inequalities. Here we used the generator's condition that no vertex lie on a fourth plane. Every quadruple contains at least one of the scheme's 14 triples.
3. For 269 systems we found exact nonnegative weights with nonzero sum giving a zero linear combination of the rows. The rows then cannot all take strictly positive values. This excluded 70 more bases.
4. We found integer directions for 53 systems on 52 bases. One base admits solutions in two cases. We scaled directions, tried rounding and applied linear transformations fixing the base plane pointwise. Every accepted model was independently checked across all faces. For 51 bases we managed to stay in the range from −60 to 60.

A second script constructed the rows by evaluating determinants at six unit vectors, verified all certificates and checked the signs of the 47,934 original hits. The random generator remained unchanged and no trial numbers were skipped.

## The special contour C:15634

The points in traversal order are (0,11), (3,12), (15,19), (25,31), (27,34), (23,41). For integer indices from −N to N the minimum is N = 83. There are **exactly two mirror-image solutions among 167⁶ tuples**. Negating all six indices gives the second tuple. No increase in the resolution of the original coordinates was necessary.

Exact linear dependencies exclude two of the three compatible cases. In the third case four necessary inequalities suffice for the lower bound. Two independent scans fixed different triples of indices and used monotonicity to optimize the other three exactly. At N = 82 the maximum of one form required to be nonnegative was −21 in Go, while the maximum of another was −230 in Python. Every smaller box of indices is contained in this one. At N = 83 a single triple remained, with a unique continuation up to reflection. We verified all 23 signs and the embedding itself at steps 12/83 and 3/32.

The figure of 167 applies to this contour with the side labeling fixed and a symmetric uniform grid containing zero. It gives no optimal setting for all bases.

## Reproduction

[All 300 bases](../../../experiments/generator/results-02/fixed-base-02/witness/comparison.csv) · [Seven models](../../../experiments/generator/results-02/fixed-base-02/witness/seven-models.json) · [Certificates](../../../experiments/generator/results-02/fixed-base-02/witness/witnesses.json) · [Certificate check](../../../experiments/generator/results-02/fixed-base-02/witness/check/report.json) · [Minimum of 167 levels](../../../experiments/generator/results-02/fixed-base-02/witness/grid-check/README.en.md) · [Interactive comparison](../../../experiments/generator/results-02/fixed-base-02/witness/compare.html)

The next check is to repeat the experiment on an independent sample and separately test the effects of traversal order and the choice of first side. Until then we retain full enumeration without additional pruning.

[Overview and verification commands](../../generator-results.md#verification)
