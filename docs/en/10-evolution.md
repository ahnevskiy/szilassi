# 10. Energy, shape and the boundary of degeneracy

**English** · [Русский](../10-evolution.md) · [All notes](../../README.md)

27 December 2026 · [First six trajectories](06-evolution.md) · [Conjecture 07.5](../research-map.html#7.5) · [Results](../../experiments/evolution/results.json)

**Whether there is a common degenerate limit as the numerical restrictions are relaxed remains open.** Refining the stopping step from $10^{-6}$ to $10^{-10}$ changed each of the six shapes by less than $4{,}73\cdot10^{-6}$ of its diameter in the chosen metric. The three final shapes without an edge length threshold still differ by 7.03 to 13.66% of the diameter. In all six experiments, translating one plane allowed energy descent to continue. Thus even a nearly stationary endpoint of a computed trajectory does not establish a minimum.

## Comparison method

For a shape $X$ with vertices $x_i$, take all 91 distances $r_{ij}(X)=\|x_i-x_j\|/D_X$ for $i<j$, where $D_X$ is the diameter of the vertex set. For two shapes we compute

$$
d(X,Y)=\min_{p\in G}\max_{i<j}|r_{ij}(X)-r_{p(i)p(j)}(Y)|.
$$

Of the $7!=5040$ face permutations, exactly 42 preserve the set of 14 triples of [gluing A](01-szilassi.md). They induce vertex permutations. Adjacency is determined by two shared face labels, so face cycles are preserved up to reversal. The full distance matrix determines the configuration up to rigid motion and reflection. Dividing by the diameter removes scale. We treat mirror images as equivalent in this experiment.

The initial step is 0.02 rad. After all 28 trial tilts fail, we halve it. At each stopping threshold we save the last state, then continue the same sequence. In the table, $R_\tau$ is the maximum distance from the state at threshold $\tau$ to **any** later accepted state up to the stop at $10^{-10}$. These finite observations provide no bound on the infinite tail. By default the normalized determinant margin must exceed $10^{-9}$. The energy improvement must exceed $10^{-12}\max(1,E)$.

| Label | $a$ | Threshold for $\ell/D$ | Steps at $10^{-6}$ → $10^{-10}$ | $R_{10^{-6}}$ | $R_{10^{-8}}$ | Final $E$, rad² | Final $\ell/D$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 1 | 0.02 | 142 → 154 | 6.50·10⁻⁷ | 1.34·10⁻⁸ | 101.47761 | 0.020000 |
| B | 1.5 | 0.02 | 220 → 252 | 1.49·10⁻⁶ | 2.47·10⁻⁸ | 102.91965 | 0.020000 |
| C | 2 | 0.02 | 111 → 127 | 1.31·10⁻⁶ | 2.11·10⁻⁸ | 99.33667 | 0.020000 |
| D | 1 | 0 | 319 → 363 | 1.88·10⁻⁶ | 5.48·10⁻⁸ | 92.96143 | 1.54·10⁻⁹ |
| E | 1.5 | 0 | 207 → 262 | 1.94·10⁻⁶ | 5.61·10⁻⁸ | 92.90706 | 1.48·10⁻⁹ |
| F | 2 | 0 | 163 → 217 | 4.72·10⁻⁶ | 8.98·10⁻⁸ | 92.51684 | 1.43·10⁻⁹ |

### Distances between endpoints at $10^{-10}$

| | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| A | 0 | 0.17677 | 0.16130 | 0.46548 | 0.44678 | 0.42511 |
| B | | 0 | 0.18376 | 0.43228 | 0.41874 | 0.41874 |
| C | | | 0 | 0.32528 | 0.29535 | 0.28888 |
| D | | | | 0 | 0.07032 | 0.13665 |
| E | | | | | 0 | 0.07056 |
| F | | | | | | 0 |

For D–E and D–F the best face permutation is 0456123. For E–F the identity works. Under those same permutations the largest differences in defects are 0.243, 0.376 and 0.133 rad respectively. The [data](../../experiments/evolution/results.json) contain matrices at all four thresholds, including $10^{-4}$, and defect changes along each individual trajectory with labels held fixed.

## Dependence on the algorithm

At $a=2$ we vary one condition at a time. In the $d$ columns we compare the endpoint with that of the original method at the same length threshold. Rotating the basis preserves the tilt amplitude. For paired moves we fix the base and obtain plane $i+3$ by rotating the new plane $i$ about $z$ by 180° for $i=1,2,3$. The intermediate single move must also pass the sign checks. Symmetry and the length threshold are required at accepted states of the pair.

| Change | $E$ at 2% | $d$ at 2% | $E$ without threshold | $d$ without threshold |
|---|---:|---:|---:|---:|
| Original method | 99.33667 | 0 | 92.51684 | 0 |
| Reverse order of all moves | 99.33667 | <10⁻¹⁴ | 92.51684 | 5.67·10⁻¹⁰ |
| Basis rotated by 45° | 111.79700 | 0.24459 | 108.80224 | 0.42304 |
| Initial step of 0.01 rad | 102.08509 | 0.17400 | 92.46973 | 0.04762 |
| Paired tilts | 103.08373 | 0.22220 | 98.81828 | 0.44681 |
| Margin $10^{-7}$ | 99.33667 | 3.47·10⁻⁶ | 92.51719 | 7.17·10⁻⁵ |
| Margin $10^{-11}$ | 99.33667 | 3.04·10⁻⁸ | 92.51684 | 1.80·10⁻⁷ |

To check the initial symmetry, we compared each shape with itself under the **fixed** permutation 0456123. For paired tilts the discrepancy is at most $2{,}3\cdot10^{-16}$. For unrestricted tilts it is 0.40569 and 0.64390. This result concerns that particular symmetry and these search paths. Symmetry of a global minimum remains an open question.

Without a length threshold, the numerical margins $10^{-7},10^{-9},10^{-11}$ give $\ell/D$ ratios of $1{,}41\cdot10^{-7},1{,}43\cdot10^{-9},1{,}49\cdot10^{-11}$ respectively. The dependence on the numerical constraint is apparent. All these edges still have positive length. As shown in [Note 06](06-evolution.md), a fixed margin bounds every relative edge length away from zero in exact arithmetic. Lowering only the stopping step cannot test the conjecture that an edge disappears.

### Two asymmetric starting points

We took the first success in B and the single success in C from the [generator data](../../experiments/generator/solutions.json). C:65952 has its own random base. Here B and C denote generator series. The cells show the final energy with the step count in parentheses.

| Record | Initial $E$ | At 2% | At 1% | No threshold | $d$ to F without threshold |
|---|---:|---:|---:|---:|---:|
| B:678 | 127.35485 | 99.65853 (175) | 96.57917 (186) | 97.75872 (132) | 0.63723 |
| C:65952 | 137.31434 | rejected at start | 117.35063 (204) | 112.24714 (117) | 0.66990 |

For C:65952 the initial ratio is $\ell/D=0{,}018614$. For B:678 the local search with a 1% threshold found a lower energy than the unrestricted search. Allowing extra moves changes the greedy choice and the entire subsequent trajectory.

## What stops a move

At the final scale $0{,}02/2^{27}$ we checked all 28 trials from each endpoint. We count a rejection by the geometry module first, then a failure of the length threshold, then insufficient improvement. Across the six rows none of these trials produced a zero determinant or sign reversal. In the “Margin” column, the geometry module rejects a point before actual degeneracy occurs.

| Endpoint | Margin | Length threshold | No improvement | Reduction in $E$ after translation and one tilt |
|---|---:|---:|---:|---:|
| A | 4 | 12 | 12 | 0.394431 |
| B | 7 | 13 | 8 | 0.172160 |
| C | 6 | 14 | 8 | 0.426372 |
| D | 21 | 0 | 7 | 0.001864 |
| E | 22 | 0 | 6 | 0.002099 |
| F | 20 | 0 | 8 | 0.000213 |

**Geometric continuation of a rejected trial.** To identify the obstruction beyond the numerical threshold, we separately try a large tilt of 0.02 rad. We linearly interpolate one equation row between the current plane and the trial position with parameter $t$ ranging from 0 to 1. Each of the 49 determinants is affine. The [check](../../experiments/evolution/boundary.js) converts the actual binary coefficients to integers with the common factor $2^{128}$, verifies integrality and compares the positive roots exactly as fractions. This verifies the specific binary equations. The tilts and the energy values themselves are approximate.

- Starting from F with $u=-0{,}02$ and $v=0$ for plane 0, the first determinant to vanish is 0156 at $t\approx5{,}14947\cdot10^{-7}$. Vertices 056 and 016 coincide. The projection of the directed edge onto the cross product of the common normals changes sign across the root.
- Starting from the same F with that tilt applied to plane 1, the first determinant to vanish is 1236 at $t\approx4{,}18291\cdot10^{-7}$. In face 3, vertex 136 lands **in the interior of segment** 023–235. Before contact, neither side issuing from 136 intersects this segment. After contact, both intersect its interior. This trial produces the same type of first contact at all six endpoints.

The contact check uses membership in the open segment and the signs of the endpoints relative to the line through the other side. For each type of event, the data record the trial, the faces and two control points on opposite sides of the root. These are extrapolations in the specified directions. No self-intersecting shape was accepted into a trajectory.

**Parallel translation.** For each plane we tried $h/D=\pm10^{-j}$ for $j=2,\ldots,9$. From each admissible position we resumed tilting from 0.02 down to the first scale yielding an improvement. The table shows the best such move. The winning translation of plane 0 was $+0{,}01D$ in A–C, $-0{,}0001D$ in D and E, and $-0{,}00001D$ in F. Translation preserved all defects. A control restart across all scales without translation gives an improvement below $5\cdot10^{-10}$ in every case.

## A lower bound with a margin on the normals

Let $m$ be the smallest absolute determinant of three **unit** normals over the 14 vertices. For a positive defect $K$, the three planar angles $\alpha,\beta,\gamma$ are convex by the [angle classification](05-four-vertices.md). Set $s=(\alpha+\beta+\gamma)/2=\pi-K/2$. Let $e_i$ denote the unit directions of the three edges leaving this vertex. Expanding the determinant of their Gram matrix gives

$$
|\det(e_1,e_2,e_3)|^2
=4\sin s\,\sin(s-\alpha)\sin(s-\beta)\sin(s-\gamma).
$$

Up to sign, the normals are the normalized pairwise cross products of the $e_i$. Hence the absolute value of their determinant equals the right-hand side divided by $\sin\alpha\sin\beta\sin\gamma$. For three independent directions $\gamma<\alpha+\beta$, and $s<\pi$ implies $\gamma<2\pi-\alpha-\beta$. Therefore

$$
2\sin(s-\alpha)\sin(s-\beta)
=\cos(\alpha-\beta)-\cos\gamma
\le 2\sin\alpha\sin\beta.
$$

Multiplying the three cyclic inequalities and taking the square root gives $m\le4\sin(K/2)\le2K$. The sum $T$ of the two positive defects away from the extreme points satisfies $T\ge m$. The [three-group bound](06-evolution.md) now gives

$$
E\ge6\pi^2+\pi m+\frac58 m^2.
$$

This strengthens the bound for a prescribed lower threshold on $m$. A uniform improvement over the entire class still requires an argument covering sequences with $m\to0$. A small determinant of **four** planes alone gives no such conclusion about $m$.

## A separate objective for the share of positive curvature

We maximized the [share $C$ of the four extreme vertices](05-four-vertices.md) using the same 28 tilts with tolerance $10^{-12}$ on $C$. We identified the extreme vertices from the tetrahedron containing all 14 points and kept their labels fixed along the admissible path. Let $A$ be the smallest face area and $V$ the volume of the solid, computed from oriented face triangles with signs. We checked three lower thresholds in the order $(\ell/D,A/D^2,V/D^3)$ at each accepted state. We compared a direct start at $a=2$ with a start from endpoint C of the first table after descent in $E$.

| Thresholds | Share from direct start | Share after descent in $E$ | Final $E$ of second search | Resulting ratios in second search |
|---|---:|---:|---:|---|
| 0.02 / 0.01 / 0.01 | 88.1684 % | 99.0263 % | 170.534 | 0.02000 / 0.03495 / 0.01000 |
| 0.02 / 0.02 / 0.005 | 91.5652 % | 99.1365 % | 168.528 | 0.02000 / 0.02099 / 0.00500 |
| 0.01 / 0.001 / 0.001 | 91.1833 % | 99.7437 % | 202.583 | 0.01000 / 0.00822 / 0.00100 |

The second search started at $C=88{,}8594$% and $E=99{,}337$. Concentration and energy both increased in all three cases. The optimum for each set of thresholds remains open. The search checked the thresholds in floating-point arithmetic. For all six final sets of planes we separately read the decimal coefficients from JSON as exact fractions. The embedding and size checks and the interval bounds on $C$ confirmed positive slack at every threshold and the rounding in the table. This verification covers these six models only. It does not certify the full trajectories.

For the first row [Note 13](13-curvature-gap.md) gives an example with a share of about 99.527676129%. In [Note 17](17-curvature-peak.md) a strict example exceeds 99.7954166954%, and a limiting configuration gives a slightly stronger lower bound on the supremum. The [upper bound in Note 24](24-curvature-bound.md) gives $\sup\mathcal C<99{,}955060\,\%$. These bounds concern the share of curvature. Conjecture 07.5 concerns trajectories of descent in $E$.

## What an intrinsic Ricci flow would look like

One option for comparison is to triangulate each original face with interior diagonals without adding vertices. On the fixed triangulation introduce weights $u_i$ and lengths

$$
L_{ij}(u)=L_{ij}(0)e^{(u_i+u_j)/2},\qquad \dot u_i=-K_i(u).
$$

The target defect on a torus is zero. As long as the strict triangle inequalities hold, the defects sum to zero, so $\sum_i u_i$ is conserved. Differentiating the law of cosines gives, for $L=\partial K/\partial u$, an off-diagonal entry $L_{ij}=-(\cot\alpha+\cot\beta)/2$ for an edge with two opposite angles. Each row sums to zero. The quadratic form of $L$ is the sum over triangles of the integrals of the squared gradient of the linear interpolant, hence $\dot E=-2K^\mathsf{T}LK\le0$. This calculation is local, valid up to triangle degeneracy.

Realizing such a metric with seven faces requires a simple planar development of the triangles of each face. The seven developments must then be positioned consistently in space, with shared edges coinciding and no extra intersections. The intrinsic equation does not ensure these conditions. The energy lower bound already rules out a strict realization with zero defects.

Our search preserves the gluing, planarity, signs of the determinants being checked and, up to numerical error, the zero sum of defects. In the energy minimization experiments, the acceptance rule ensures that energy decreases. No conformal law for length changes or intrinsic flow equation has been established for the plane tilts. The experiments establish neither attainment of the minimum nor uniqueness of the limit.

## Reproduction

From the project root, using Node.js 24.14.0 without additional packages

~~~powershell
node --test experiments/evolution/evolution.test.js
node experiments/evolution/run.js
~~~

The second command prints JSON. To update the [snapshot](../../experiments/evolution/results.json), add the `--write` flag. The [runner](../../experiments/evolution/run.js) uses the [lab](../../cmd/szilassi/lab.js) and checks the original sequences against the [browser algorithm](../../cmd/szilassi/flow.js). For the two alternative tolerances, only a constant in an in-memory copy of the module changes. The [tests](../../experiments/evolution/evolution.test.js) check permutations, face orientations, paired-move symmetry, geometric events and resubstitution of the final planes. The last digits and the number of small steps may depend on the environment’s math library.

The separate check of the six models in the table uses the Python standard library. The following snippet prints the share multiplied by a million and rounded to the nearest integer. For each row the direct start comes first, followed by the start after energy descent. The expected values are `881684 990263 915652 991365 911833 997437`.

~~~powershell
@'
import json
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from experiments.evolution.concentration import (
    MODELS, concentration, cross, intersect, load, pairs, require, square, sub,
)
base = load(MODELS / "szilassi.json")
faces = base["faces"]
data = json.loads(Path("experiments/evolution/results.json").read_text("utf-8-sig"), parse_float=Q)
for row in data["concentration"]:
    pts = {v: intersect(row["planes"], v) for v in base["vertices"]}
    (lo, hi), volume = concentration(pts, faces)
    d2 = max(square(sub(p, q)) for p, q in combinations(pts.values(), 2))
    loops = [[(pts[i], pts[j]) for i, j in pairs(f)] for f in faces.values()]
    e2 = min(square(sub(p, q)) for loop in loops for p, q in loop)
    a2 = min(square(tuple(map(sum, zip(*(cross(p, q) for p, q in loop))))) for loop in loops) / 4
    require(e2 > d2 * row["guard"]**2, "edge")
    require(a2 > d2**2 * row["area"]**2, "area")
    require(volume**2 > d2**3 * row["volume"]**2, "volume")
    require(round(lo * 10**6) == round(hi * 10**6), "rounding")
    print(round(lo * 10**6))
'@ | python -B -
~~~
