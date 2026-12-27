# C:15634. Minimum symmetric range of integer tilt indices

**English** · [Русский](README.md) · [All notes](../../../../../../README.md)

The base occupies slot 63 in the control series with seed 2026122704. Vertex order is fixed. The coordinates are (0,11), (3,12), (15,19), (25,31), (27,34), (23,41). For scheme A with integer kᵢ ∈ [−N,N], **the least N is 83**. At this radius exactly two tuples exist

~~~text
k = (−73, −83, −43, 76, 69, −49) and −k.
~~~

This gives 167 levels. Keeping the range from −12 to 12 gives a step of 12/83. A common positive multiplier on the step is also allowed, since it merely rescales height. The conclusion applies specifically to this contour, the prescribed ordering of edges and a uniform symmetric grid of integer indices.

## Reproduction

Run from the repository root.

~~~sh
python -B experiments/generator/results-02/fixed-base-02/witness/grid-check/runner.py
~~~

[runner.py](runner.py) recovers the coefficients of all 23 linear forms from determinant values at the six unit vectors. It then runs [check.go](check.go) and verifies the certificates and geometry by exact rational computation. Only slot 63 is checked. The reproduction uses the geometric functions in this repository. The source hashes in the report refer to the first run. The file [report.json](report.json) contains the original rows, counters, maximizers, values of all sign constraints for the witnesses, verification results and file hashes. The file [model-83.json](model-83.json) contains the exact rational coordinates and face cycles at the minimum radius.

## Why four inequalities suffice for the lower bound

The base sign check admits cases 1, 2 and 9. In all three, r₁,…,r₆ equal −1 and u=1. Fix the sign of row 0 at +1. The other choice is obtained by reflection z → −z, that is, by replacing k with −k. The index box is symmetric.

For cases 1 and 9 we verified nonnegative certificates of linear dependence among the 15 forms for the signs of quadruples of side planes. Each certificate has four positive coefficients. If all forms are nonnegative then the four forms with positive weights must vanish. These four rows have rank 3. All fifteen rows together also have rank 3. Consequently, all fifteen determinants vanish. The six homogeneous rows for the side planes have a common nonzero vector in their kernel. If the required triples of normals are independent, each gives a finite intersection point. The common point is then finite and all eight vertices off the base coincide. If any required triple is degenerate, strict geometry is likewise impossible.

For case 2 we use four of the full 23 rows. Numbering starts at zero, with quadruples in lexicographic order followed by the vertices of scheme A off the base.

~~~text
A  [ 2]  −23040 k₁ + 58448 k₂ − 75308 k₃ + 1407 k₆
B  [14]  156 k₃ − 2496 k₄ + 2664 k₅ − 259 k₆
C  [18]  5 k₁ + 3 k₄ + 2 k₅
D  [19]  −22 k₂ + 28 k₃ − 9 k₅
~~~

The strict version requires A,B,C,D > 0. The relaxed version requires A,B ≥ 0 and C,D > 0. Here A and B correspond to the four-plane determinants [1236] and [3456]. These may vanish when passing to the limit. C and D correspond to the normals at vertices 145 and 235, which must remain independent.

## Completeness of the enumeration

Let t=1 for the strict version and 0 for the relaxed version. For each triple x=k₁, y=k₂, z=k₃ compute

~~~text
k₅ = min(N, floor((−22y + 28z − 1)/9))
k₄ = max(−N, ceil((1 − 5x − 2k₅)/3))
k₆ = max(−N, ceil((t + 23040x − 58448y + 75308z)/1407)).
~~~

We select the largest k₅ allowed by D. This increases B and lowers the bound on k₄ imposed by C. The bound on k₆ is independent and comes from A. The smallest admissible k₄ and k₆ maximize B. If these values lie outside their respective bounds, there is no admissible continuation. Otherwise this gives the exact maximum of B for the fixed triple. The four inequalities have a solution if and only if B ≥ t at least once. For the upper bound we separately check all 23 strict forms and the geometry itself.

In Go we correct floor division when the remainder is negative. We use ceil(n/d)=−floor(−n/d) for d>0. For each divisor 3, 9 and 1407 we checked numerators from −10,000 to 10,000. For N from 1 to 4 we compared both modes with a full six-dimensional enumeration.

| N | Constraints on A,B | Triples | max B under the remaining constraints | Admissible triples |
|---:|:---|---:|---:|---:|
| 60 | > 0 and ≥ 0 separately | 1,771,561 | −269 | 0 |
| 82 | > 0 and ≥ 0 separately | 4,492,125 | −21 | 0 |
| 83 | > 0 and ≥ 0 separately | 4,657,463 | 103 | 1 |
| 128 | > 0 | 16 974 593 | 934 | 648 |

On the original grid N=60 the shortfall is at least 270 units for the strict requirement B≥1 and 269 for the relaxed requirement B≥0. The maximum is attained at (−55,−54,−26,58,51,−49). At N=82 the maximum is still negative. Every smaller box is contained in this one, giving the lower bound N≥83 for a strict geometric solution even under the relaxed sign conditions.

At N=83 the maximum is attained at the tuple given at the beginning. The values of (A,B,C,D) are (37,103,1,1). Even with the relaxation there is a unique triple (k₁,k₂,k₃). Any other continuation of this triple would decrease k₅ or increase k₄ or k₆. This would lower B by at least 259, exceeding the slack of 103. Thus the tuple is unique in the chosen orientation.

All 23 forms are positive. At N=128 we also verified the maximizer (−122,−126,−62,127,115,−82). The count of 648 refers only to the triples passing four conditions. At both radii we checked the models and their reflections, all 35 quadruple signs, 14 normal signs and 98 vertex positions relative to the planes. Each surface is strictly embedded and has 14 vertices, 21 edges, 7 faces, genus 1 and one common edge for each of the 21 face pairs.
